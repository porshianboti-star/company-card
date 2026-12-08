-- ============================================================
-- CompanyCard — cc-003: Pro credit removal, lead capture, per-card counters (2026-12-08)
-- ------------------------------------------------------------
-- The site promised three Pro features that had no code behind them (audit
-- D-133 in ~/ceo/DECISIONS.md). This file is their database half:
--
--   1. public.card_stats_daily — one row per card per UTC day: views, saves.
--      Counts only. No visitor identity, IP address or user agent is stored.
--   2. public.card_leads — what a visitor chose to send the card owner through
--      the form on the public card: name, email and/or phone, company, a note.
--   3. Four functions the browser calls through PostgREST (/rest/v1/rpc/…):
--        cc_card_open(slug, count)   anon   → { pro, lead_form } + one view
--        cc_card_saved(slug)         anon   → one save
--        cc_submit_lead(slug, …)     anon   → { ok } / { ok:false, error }
--        cc_my_card_stats()          signed-in owner, Pro only → totals per card
--
-- Access model
--   * Both tables have RLS on. card_stats_daily has NO policy and no grant:
--     it is reachable only through the functions. card_leads can be read and
--     deleted by the lead's owner only; it is written only by cc_submit_lead.
--   * Every function is SECURITY DEFINER with a pinned search_path, takes the
--     public slug (never an id) and answers the same way for a missing and a
--     private card.
--   * "Pro" is profiles.plan = 'pro' on the card's owner, or on an admin of the
--     owner's company (a team bought by its admin). NOTE: profiles_update_self
--     still lets a signed-in user write their own plan, which is what the
--     checkout page does while no payment processor is wired. When one is,
--     plan must become writable by the server only.
--   * The view/save counters can be inflated by anyone who calls the function
--     in a loop; they are a count of page opens, not an audited metric.
--   * cc_submit_lead caps what one card and one owner can receive, with a daily
--     figure for the whole table as a circuit breaker, so the public form cannot
--     be used to fill a database this project shares with another product. The
--     form has no CAPTCHA and no per-visitor limit: someone who floods one card
--     makes that owner's form answer "busy" until the window passes or the owner
--     clears the list (dashboard: Delete all); enough Pro accounts flooding at
--     once would trip the daily breaker for everybody.
--   * Section 0 closes a hole this feature would otherwise inherit: the admin
--     update policy on cards let an admin hand a card to a user of another
--     company (security review, 2026-12-08).
--
-- Additive and idempotent. Never touches schema mb (MeetingBrand shares this
-- project). Run as postgres (SQL editor or the Management API).
-- ============================================================

-- ---------- 0. cards_admin_update gets a WITH CHECK ----------
-- The policy had none, so Postgres reused USING for the new row: same company
-- and admin role, with owner_id left free. Every sign-up is the admin of its
-- own company, so any account could set owner_id on one of its cards to a user
-- of another company. That user's app would then pull the card as its own, and
-- from this release the card's leads would land in that user's list. The new
-- row's owner must be a member of the card's company. (profiles is read under
-- the caller's own RLS: an admin sees the profiles of its company and no other.)
drop policy if exists cards_admin_update on public.cards;
create policy cards_admin_update on public.cards
  for update using (company_id = public.my_company() and public.my_role() = 'admin')
  with check (
    company_id = public.my_company() and public.my_role() = 'admin'
    and exists (select 1 from public.profiles p
                where p.id = cards.owner_id and p.company_id = cards.company_id)
  );

-- ---------- 1. Per-card daily counters ----------
create table if not exists public.card_stats_daily (
  card_id uuid   not null references public.cards(id) on delete cascade,
  day     date   not null,
  views   bigint not null default 0 check (views >= 0),
  saves   bigint not null default 0 check (saves >= 0),
  primary key (card_id, day)
);
alter table public.card_stats_daily enable row level security;
revoke all on table public.card_stats_daily from public, anon, authenticated;

-- ---------- 2. Leads ----------
-- card_id goes null when the card is deleted, so the owner keeps the people who
-- wrote to them; the rows go with the owner's account.
create table if not exists public.card_leads (
  id         bigint generated always as identity primary key,
  card_id    uuid references public.cards(id) on delete set null,
  card_slug  text not null,
  owner_id   uuid not null references auth.users(id) on delete cascade,
  name       text not null check (char_length(name) between 1 and 120),
  email      text check (email is null or char_length(email) <= 200),
  phone      text check (phone is null or char_length(phone) <= 40),
  company    text check (company is null or char_length(company) <= 120),
  note       text check (note is null or char_length(note) <= 1000),
  created_at timestamptz not null default now(),
  check (email is not null or phone is not null)
);
create index if not exists card_leads_owner_idx   on public.card_leads(owner_id, created_at desc);
create index if not exists card_leads_card_idx    on public.card_leads(card_id, created_at desc);
create index if not exists card_leads_created_idx on public.card_leads(created_at);

alter table public.card_leads enable row level security;
revoke all on table public.card_leads from public, anon, authenticated;
grant select, delete on table public.card_leads to authenticated;
-- the identity sequence keeps the schema's default grants unless told otherwise
revoke all on sequence public.card_leads_id_seq from public, anon, authenticated;

drop policy if exists card_leads_owner_select on public.card_leads;
create policy card_leads_owner_select on public.card_leads
  for select to authenticated using (owner_id = (select auth.uid()));
drop policy if exists card_leads_owner_delete on public.card_leads;
create policy card_leads_owner_delete on public.card_leads
  for delete to authenticated using (owner_id = (select auth.uid()));

-- ---------- 3. Functions ----------
-- Internal: is this card on Pro? Not callable from the browser.
create or replace function public.cc_card_is_pro(p_owner uuid, p_company uuid)
returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select exists (
    select 1 from public.profiles p
    where p.plan = 'pro'
      and (p.id = p_owner or (p.company_id = p_company and p.role = 'admin'))
  )
$$;
revoke all on function public.cc_card_is_pro(uuid, uuid) from public, anon, authenticated;

-- Public card page: what to draw around the card, and one view.
-- Returns null for an unknown or unpublished slug.
create or replace function public.cc_card_open(p_slug text, p_count boolean default true)
returns jsonb
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  c record;
  v_pro boolean;
begin
  if p_slug is null or char_length(p_slug) = 0 or char_length(p_slug) > 80 then
    return null;
  end if;
  select id, owner_id, company_id, data into c
    from public.cards where slug = p_slug and is_public limit 1;
  if not found then
    return null;
  end if;
  if coalesce(p_count, true) then
    insert into public.card_stats_daily as s (card_id, day, views)
    values (c.id, (now() at time zone 'utc')::date, 1)
    on conflict (card_id, day) do update set views = s.views + 1;
  end if;
  v_pro := public.cc_card_is_pro(c.owner_id, c.company_id);
  return jsonb_build_object(
    'pro', v_pro,
    'lead_form', v_pro and coalesce(c.data -> 'leadForm' = 'true'::jsonb, false)
                 and exists (select 1 from public.profiles o
                             where o.id = c.owner_id and o.company_id = c.company_id)
  );
end $$;
revoke all on function public.cc_card_open(text, boolean) from public, anon, authenticated;
grant execute on function public.cc_card_open(text, boolean) to anon, authenticated;

-- Public card page: the visitor pressed Save contact.
create or replace function public.cc_card_saved(p_slug text)
returns void
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  v_id uuid;
begin
  if p_slug is null or char_length(p_slug) = 0 or char_length(p_slug) > 80 then
    return;
  end if;
  select id into v_id from public.cards where slug = p_slug and is_public limit 1;
  if not found then
    return;
  end if;
  insert into public.card_stats_daily as s (card_id, day, saves)
  values (v_id, (now() at time zone 'utc')::date, 1)
  on conflict (card_id, day) do update set saves = s.saves + 1;
end $$;
revoke all on function public.cc_card_saved(text) from public, anon, authenticated;
grant execute on function public.cc_card_saved(text) to anon, authenticated;

-- Public card page: the visitor sent their details to the card owner.
-- Never raises for bad input: answers { ok:false, error:<code> } instead.
create or replace function public.cc_submit_lead(
  p_slug text, p_name text,
  p_email text default null, p_phone text default null,
  p_company text default null, p_note text default null)
returns jsonb
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  c record;
  v_name text; v_email text; v_phone text; v_company text; v_note text;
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
  if (select count(*) from public.card_leads
        where card_id = c.id and created_at > now() - interval '1 hour') >= 60
     or (select count(*) from public.card_leads
        where card_id = c.id and created_at > now() - interval '1 day') >= 300
     or (select count(*) from public.card_leads
        where owner_id = c.owner_id and created_at > now() - interval '1 day') >= 600
     or (select count(*) from public.card_leads
        where owner_id = c.owner_id and created_at > now() - interval '90 days') >= 5000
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

-- Dashboard: totals per card for the signed-in owner. Pro only (no rows otherwise).
create or replace function public.cc_my_card_stats()
returns table (slug text, views bigint, views_30d bigint, saves bigint, saves_30d bigint,
               leads bigint, leads_30d bigint)
language sql stable security definer set search_path = public, pg_temp as $$
  select c.slug,
         coalesce(s.views, 0), coalesce(s.views_30d, 0),
         coalesce(s.saves, 0), coalesce(s.saves_30d, 0),
         coalesce(l.leads, 0), coalesce(l.leads_30d, 0)
  from public.cards c
  left join lateral (
    select sum(d.views)::bigint as views,
           (sum(d.views) filter (where d.day > (now() at time zone 'utc')::date - 30))::bigint as views_30d,
           sum(d.saves)::bigint as saves,
           (sum(d.saves) filter (where d.day > (now() at time zone 'utc')::date - 30))::bigint as saves_30d
    from public.card_stats_daily d where d.card_id = c.id
  ) s on true
  left join lateral (
    select count(*) as leads,
           count(*) filter (where x.created_at > now() - interval '30 days') as leads_30d
    from public.card_leads x where x.card_id = c.id and x.owner_id = c.owner_id
  ) l on true
  where c.owner_id = auth.uid()
    and public.cc_card_is_pro(c.owner_id, c.company_id)
$$;
revoke all on function public.cc_my_card_stats() from public, anon, authenticated;
grant execute on function public.cc_my_card_stats() to authenticated;

notify pgrst, 'reload schema';
