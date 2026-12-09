-- ============================================================
-- CompanyCard — cc-004: a private leads inbox per card, for team cards (2026-12-08)
-- ------------------------------------------------------------
-- ROLLBACK (removes only what this file adds; cards, leads and counters stay):
--   drop function if exists public.cc_inbox(text);
--   drop function if exists public.cc_card_public(text);   -- only with cc-005 rolled back and the old card page live
--   (cc_submit_lead: run its definition from cc-003 again to restore the old caps)
--   drop function if exists public.cc_inbox_key_rotate(text);
--   drop function if exists public.cc_my_inbox_keys();
--   drop table    if exists public.card_inbox_keys;
--   notify pgrst, 'reload schema';
-- Every inbox link stops working at once; nothing else changes.
--
-- Why: on the Business plan an admin makes cards for employees (app/team.html).
-- Those cards used to live in the admin's browser and travel inside the link, so
-- they had no lead form and no counters. From this release team.html saves them
-- as ordinary rows of public.cards owned by the admin (the same upsert the
-- admin's own builder uses, under the existing policy cards_owner_all), so the
-- cc-003 features apply unchanged: /c/<slug>, no credit, the lead form, the
-- counters, and the leads in the admin's dashboard. NO change to public.cards,
-- its policies, public.card_leads or the cc-003 functions is needed for that.
--
-- What this file adds is the one missing piece: an employee has no account, so
-- they cannot open the dashboard. Each card can get ONE inbox key. Whoever holds
-- the key can read that one card's leads and counts, and nothing else.
--
--   public.card_inbox_keys   one row per card: the SHA-256 of the key, never the key
--   cc_inbox_key_rotate(slug)  signed-in card owner, Pro → { ok, key } (the only time
--                              the key exists outside the holder's link); a second
--                              call replaces the hash, so the old link is dead
--   cc_my_inbox_keys()         signed-in card owner → which of my cards have a key
--   cc_inbox(key)              anyone → that card's name, counts and newest leads
--   cc_card_public(slug)       anyone → one published card (the public card page)
--   cc_submit_lead(...)        cc-003's function with per-card caps for team cards
--
-- Access model
--   * card_inbox_keys has RLS on, NO policy and no grant: reachable only through
--     the three functions.
--   * The key is 64 hex characters from two gen_random_uuid() calls (244 random
--     bits). Only encode(sha256(key),'hex') is stored, with a unique index, so a
--     lookup is one index probe and a database dump does not open any inbox.
--   * cc_inbox takes the key and nothing else, and only from the body of a POST
--     (never from a URL). No function here returns leads by card id or by slug,
--     and an unknown, malformed or replaced key gets the same answer (null) as a
--     card whose owner is no longer on Pro.
--   * A key is honoured only while the user who made it still owns the card. If
--     an admin hands the card to a colleague (cards_admin_update), the old key
--     stops opening anything until the new owner makes their own.
--   * Only the card's OWNER can make a key. A company admin cannot make one for
--     a card an employee owns: that would let the admin read leads the cc-003
--     policies show to the employee alone.
--   * cc_inbox returns at most 500 leads, newest first, read-only. Deleting and
--     the full CSV stay with the owner's dashboard.
--   * "Pro" is cc_card_is_pro (cc-003): profiles.plan = 'pro' on the owner or on
--     an admin of the owner's company. profiles.plan is still writable by the
--     user themself (see the note in cc-003); nothing here changes that.
--
-- Additive and idempotent. Never touches schema mb (MeetingBrand shares this
-- project). Needs cc-003. Run as postgres (SQL editor or the Management API).
-- ============================================================

-- ---------- 1. One inbox key per card (hash only) ----------
create table if not exists public.card_inbox_keys (
  card_id    uuid primary key references public.cards(id) on delete cascade,
  key_hash   text not null unique check (key_hash ~ '^[0-9a-f]{64}$'),
  created_by uuid not null references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);
alter table public.card_inbox_keys enable row level security;
revoke all on table public.card_inbox_keys from public, anon, authenticated;

-- ---------- 2. Functions ----------
-- The card's owner makes (or replaces) the inbox key. The key is returned once
-- and is not stored anywhere on the server.
create or replace function public.cc_inbox_key_rotate(p_slug text)
returns jsonb
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := auth.uid();
  c record;
  v_key text;
begin
  if v_uid is null or p_slug is null or char_length(p_slug) = 0 or char_length(p_slug) > 80 then
    return jsonb_build_object('ok', false, 'error', 'not_available');
  end if;
  -- the caller's OWN card; a card of someone else answers like a missing one
  select id, owner_id, company_id into c
    from public.cards where slug = p_slug and owner_id = v_uid limit 1;
  if not found then
    return jsonb_build_object('ok', false, 'error', 'not_available');
  end if;
  if not public.cc_card_is_pro(c.owner_id, c.company_id) then
    return jsonb_build_object('ok', false, 'error', 'not_pro');
  end if;
  v_key := replace(gen_random_uuid()::text || gen_random_uuid()::text, '-', '');
  insert into public.card_inbox_keys as k (card_id, key_hash, created_by, created_at)
  values (c.id, encode(sha256(convert_to(v_key, 'UTF8')), 'hex'), v_uid, now())
  on conflict (card_id) do update
    set key_hash = excluded.key_hash, created_by = excluded.created_by, created_at = excluded.created_at;
  return jsonb_build_object('ok', true, 'key', v_key);
end $$;
revoke all on function public.cc_inbox_key_rotate(text) from public, anon, authenticated;
grant execute on function public.cc_inbox_key_rotate(text) to authenticated;

-- Which of my cards have an inbox key, and since when (never the key or its hash).
create or replace function public.cc_my_inbox_keys()
returns table (slug text, created_at timestamptz)
language sql stable security definer set search_path = public, pg_temp as $$
  select c.slug, k.created_at
  from public.card_inbox_keys k
  join public.cards c on c.id = k.card_id
  where c.owner_id = auth.uid() and k.created_by = c.owner_id
$$;
revoke all on function public.cc_my_inbox_keys() from public, anon, authenticated;
grant execute on function public.cc_my_inbox_keys() to authenticated;

-- The inbox: one card's name, counts and newest leads for whoever holds its key.
-- Returns null for anything else.
create or replace function public.cc_inbox(p_key text)
returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  c record;
  s record;
  v_total bigint;
  v_30d   bigint;
  v_leads jsonb;
  k_cap constant int := 500;
begin
  -- The key is accepted only in the body of a POST. PostgREST also serves a
  -- function over GET, with the arguments in the query string, and a URL ends up
  -- in logs: such a call gets the same null, so no client is ever built that way.
  -- (request.method is empty when the function is called from SQL directly.)
  if coalesce(nullif(current_setting('request.method', true), ''), 'POST') <> 'POST' then
    return null;
  end if;
  if p_key is null or p_key !~ '^[0-9a-f]{64}$' then
    return null;
  end if;
  select cd.id, cd.slug, cd.owner_id, cd.company_id, cd.data into c
    from public.card_inbox_keys k
    join public.cards cd on cd.id = k.card_id
   where k.key_hash = encode(sha256(convert_to(p_key, 'UTF8')), 'hex')
     and k.created_by = cd.owner_id
   limit 1;
  if not found or not public.cc_card_is_pro(c.owner_id, c.company_id) then
    return null;
  end if;

  select coalesce(sum(d.views), 0)::bigint as views,
         coalesce(sum(d.views) filter (where d.day > (now() at time zone 'utc')::date - 30), 0)::bigint as views_30d,
         coalesce(sum(d.saves), 0)::bigint as saves,
         coalesce(sum(d.saves) filter (where d.day > (now() at time zone 'utc')::date - 30), 0)::bigint as saves_30d
    into s
    from public.card_stats_daily d where d.card_id = c.id;

  select count(*), count(*) filter (where l.created_at > now() - interval '30 days')
    into v_total, v_30d
    from public.card_leads l where l.card_id = c.id and l.owner_id = c.owner_id;

  select coalesce(jsonb_agg(jsonb_build_object(
           'name', x.name, 'email', x.email, 'phone', x.phone,
           'company', x.company, 'note', x.note, 'created_at', x.created_at)
           order by x.created_at desc, x.id desc), '[]'::jsonb)
    into v_leads
    from (select l.id, l.name, l.email, l.phone, l.company, l.note, l.created_at
            from public.card_leads l
           where l.card_id = c.id and l.owner_id = c.owner_id
           order by l.created_at desc, l.id desc
           limit k_cap) x;

  return jsonb_build_object(
    'card', jsonb_build_object(
      'slug', c.slug,
      'name', left(coalesce(c.data ->> 'name', ''), 120),
      'title', left(coalesce(c.data ->> 'title', ''), 120),
      'company', left(coalesce(c.data ->> 'company', ''), 120)),
    'counts', jsonb_build_object(
      'views', s.views, 'views_30d', s.views_30d,
      'saves', s.saves, 'saves_30d', s.saves_30d,
      'leads', v_total, 'leads_30d', v_30d),
    'leads', v_leads,
    'cap', k_cap,
    'more', v_total > k_cap);
end $$;
revoke all on function public.cc_inbox(text) from public, anon, authenticated;
grant execute on function public.cc_inbox(text) to anon, authenticated;

-- ---------- 3. One published card by slug ----------
-- The public card page reads its card through this function. Until cc-005 the
-- page read public.cards directly under the policy cards_public_read, which
-- also let anyone LIST every published card; with team cards on the server that
-- list would be a staff directory per company. This returns one card for one
-- slug and nothing else. cc-005 then removes the policy.
create or replace function public.cc_card_public(p_slug text)
returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('data', c.data, 'updated_at', c.updated_at)
  from public.cards c
  where p_slug is not null and char_length(p_slug) between 1 and 80
    and c.slug = p_slug and c.is_public
  limit 1
$$;
revoke all on function public.cc_card_public(text) from public, anon, authenticated;
grant execute on function public.cc_card_public(text) to anon, authenticated;

-- ---------- 4. Lead caps: a team card answers for itself ----------
-- cc_submit_lead exactly as in cc-003, except for the block marked cc-004.
create or replace function public.cc_submit_lead(
  p_slug text, p_name text,
  p_email text default null, p_phone text default null,
  p_company text default null, p_note text default null)
returns jsonb
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  c record;
  v_name text; v_email text; v_phone text; v_company text; v_note text;
  v_team boolean;
  -- characters nobody can see: C1 controls, zero-width and bidi marks, line and
  -- paragraph separators, the byte-order mark
  k_hidden constant text := '[\u0080-\u009F\u200B-\u200F\u2028-\u202E\u2060-\u2069\uFEFF]+';
begin
  if p_slug is null or char_length(p_slug) = 0 or char_length(p_slug) > 80 then
    return jsonb_build_object('ok', false, 'error', 'not_available');
  end if;
  -- refuse oversized input before doing any work on it
  if char_length(coalesce(p_name, '')) > 400 or char_length(coalesce(p_email, '')) > 400
     or char_length(coalesce(p_phone, '')) > 200 or char_length(coalesce(p_company, '')) > 400
     or char_length(coalesce(p_note, '')) > 4000 then
    return jsonb_build_object('ok', false, 'error', 'too_long');
  end if;

  -- every field loses the invisible characters; single-line fields then lose every
  -- control character and no-break space; the note keeps tab and newline
  v_name    := nullif(btrim(regexp_replace(regexp_replace(coalesce(p_name, ''),    k_hidden, '', 'g'), '[[:cntrl:]\u00A0]+', ' ', 'g')), '');
  v_email   := nullif(lower(regexp_replace(regexp_replace(coalesce(p_email, ''),   k_hidden, '', 'g'), '[[:cntrl:][:space:]\u00A0]+', '', 'g')), '');
  v_phone   := nullif(btrim(regexp_replace(regexp_replace(coalesce(p_phone, ''),   k_hidden, '', 'g'), '[[:cntrl:]\u00A0]+', ' ', 'g')), '');
  v_company := nullif(btrim(regexp_replace(regexp_replace(coalesce(p_company, ''), k_hidden, '', 'g'), '[[:cntrl:]\u00A0]+', ' ', 'g')), '');
  v_note    := nullif(btrim(regexp_replace(regexp_replace(coalesce(p_note, ''),    k_hidden, '', 'g'),
                 '[\u0001-\u0008\u000B\u000C\u000E-\u001F\u007F]+', '', 'g'), E' \t\n\r'), '');

  if v_name is null then
    return jsonb_build_object('ok', false, 'error', 'name_required');
  end if;
  if v_email is null and v_phone is null then
    return jsonb_build_object('ok', false, 'error', 'contact_required');
  end if;
  if char_length(v_name) > 120 or char_length(coalesce(v_company, '')) > 120
     or char_length(coalesce(v_note, '')) > 1000 then
    return jsonb_build_object('ok', false, 'error', 'too_long');
  end if;
  -- an address, and nothing a mailto: link would read as headers (?bcc=…&body=…)
  if v_email is not null and (char_length(v_email) > 200
     or v_email !~ '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$'
     or v_email ~ '[?&#%<>",;\\]') then
    return jsonb_build_object('ok', false, 'error', 'bad_email');
  end if;
  if v_phone is not null and (char_length(v_phone) > 40
     or v_phone !~ '^[0-9+()./ #*-]+$'
     or char_length(regexp_replace(v_phone, '[^0-9]', '', 'g')) < 5) then
    return jsonb_build_object('ok', false, 'error', 'bad_phone');
  end if;

  select id, slug, owner_id, company_id, data into c
    from public.cards where slug = p_slug and is_public limit 1;
  if not found
     or not coalesce(c.data -> 'leadForm' = 'true'::jsonb, false)
     or not public.cc_card_is_pro(c.owner_id, c.company_id)
     -- a card delivers leads only to a member of its own company (see section 0)
     or not exists (select 1 from public.profiles o
                    where o.id = c.owner_id and o.company_id = c.company_id) then
    return jsonb_build_object('ok', false, 'error', 'not_available');
  end if;

  -- one submission at a time per owner, so the duplicate check and the caps
  -- below cannot be overshot by requests that arrive together
  perform pg_advisory_xact_lock(hashtextextended('cc_lead:' || c.owner_id::text, 0));

  -- the same person pressing Send twice is one lead
  if exists (
    select 1 from public.card_leads
    where card_id = c.id and created_at > now() - interval '10 minutes'
      and name = v_name
      and email is not distinct from v_email
      and phone is not distinct from v_phone
  ) then
    return jsonb_build_object('ok', true);
  end if;

  -- flood caps. Per card and per owner, all on rolling windows so a form that
  -- was flooded opens again by itself; the last line is a circuit breaker for
  -- the whole table, set far above what the owners' own caps let through in
  -- ordinary use.
  --
  -- cc-004: a team card answers for itself only. Every team card has the admin
  -- as its owner, so under the owner caps one flooded card would close the form
  -- on every colleague's card. A team card gets its own 90-day cap instead, and
  -- the owner caps count the leads of the owner's personal cards only.
  v_team := coalesce(c.data -> 'team' = 'true'::jsonb, false);
  if (select count(*) from public.card_leads
        where card_id = c.id and created_at > now() - interval '1 hour') >= 60
     or (select count(*) from public.card_leads
        where card_id = c.id and created_at > now() - interval '1 day') >= 300
     or (v_team and (select count(*) from public.card_leads
        where card_id = c.id and created_at > now() - interval '90 days') >= 2000)
     or (not v_team and (select count(*) from public.card_leads l
        where l.owner_id = c.owner_id and l.created_at > now() - interval '1 day'
          and not exists (select 1 from public.cards t
                          where t.id = l.card_id and coalesce(t.data -> 'team' = 'true'::jsonb, false))) >= 600)
     or (not v_team and (select count(*) from public.card_leads l
        where l.owner_id = c.owner_id and l.created_at > now() - interval '90 days'
          and not exists (select 1 from public.cards t
                          where t.id = l.card_id and coalesce(t.data -> 'team' = 'true'::jsonb, false))) >= 5000)
     or (select count(*) from public.card_leads
        where created_at > now() - interval '1 day') >= 5000 then
    return jsonb_build_object('ok', false, 'error', 'busy');
  end if;

  begin
    insert into public.card_leads (card_id, card_slug, owner_id, name, email, phone, company, note)
    values (c.id, c.slug, c.owner_id, v_name, v_email, v_phone, v_company, v_note);
  exception when foreign_key_violation then
    -- the card or the account was deleted between the lookup and the insert
    return jsonb_build_object('ok', false, 'error', 'not_available');
  end;
  return jsonb_build_object('ok', true);
end $$;
revoke all on function public.cc_submit_lead(text, text, text, text, text, text) from public, anon, authenticated;
grant execute on function public.cc_submit_lead(text, text, text, text, text, text) to anon, authenticated;

notify pgrst, 'reload schema';
