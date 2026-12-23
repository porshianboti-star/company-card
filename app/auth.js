/* CompanyCard — authentication & multi-tenant data layer.
   ------------------------------------------------------------------
   Works in one of three modes, picked automatically:

     "local"    — DEFAULT. Talks to the built-in server (server/app-server.js)
                  over /api. Accounts, hashed passwords and cards are stored
                  on your own machine (server/data.json). Start it with:
                      node server/app-server.js
     "supabase" — if supabaseUrl/supabaseAnonKey are set in config.js
                  (optional cloud alternative, see supabase-setup.sql).
     "demo"     — when the site is opened as plain files (file://).
                  No real accounts; the old localStorage demo behaviour.

   Security model (enforced by the server, not by this file):
     admin    → sees every card/profile of their own company
     employee → sees only their own card
     tenants  → fully isolated from each other                       */
(function () {
  "use strict";

  var cfg = window.CC_CONFIG || {};
  var MODE =
    (cfg.supabaseUrl && cfg.supabaseAnonKey && window.supabase) ? "supabase" :
    (/^https?:$/.test(location.protocol)) ? "local" : "demo";

  var sb = MODE === "supabase" ? window.supabase.createClient(cfg.supabaseUrl, cfg.supabaseAnonKey) : null;

  var A = (window.CCAuth = {
    mode: MODE,
    enabled: MODE !== "demo",
    client: sb,
    session: null,
    profile: null,
    company: null
  });

  /* ---------- tiny fetch helper (local mode) ---------- */
  function call(method, path, body) {
    return fetch(path, {
      method: method,
      headers: body ? { "Content-Type": "application/json" } : undefined,
      body: body ? JSON.stringify(body) : undefined,
      credentials: "same-origin"
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) return { error: { message: (j && j.error) || ("Request failed (" + r.status + ")") } };
        return { data: j };
      });
    }).catch(function () {
      return { error: { message: "Can’t reach the CompanyCard server. Is it running? (node server/app-server.js)" } };
    });
  }

  function profileFromLocal(u) {
    return { id: u.id, company_id: u.companyId, role: u.role, full_name: u.fullName,
             email: u.email, companies: { name: u.companyName } };
  }

  /* ---------- session & profile ---------- */
  A.init = function () {
    if (MODE === "demo") return Promise.resolve(null);
    if (MODE === "local") {
      return call("GET", "/api/me").then(function (r) {
        if (r.error || !r.data.user) return null;
        A.session = { user: { id: r.data.user.id } };
        A.profile = profileFromLocal(r.data.user);
        A.company = A.profile.companies;
        return A.profile;
      });
    }
    return sb.auth.getSession().then(function (r) {
      A.session = (r.data && r.data.session) || null;
      if (!A.session) return null;
      return sb.from("profiles").select("id, company_id, role, full_name, email, plan, companies(name)")
        .eq("id", A.session.user.id).single()
        .then(function (p) {
          if (p.error || !p.data) return null;
          A.profile = p.data;
          A.company = p.data.companies || null;
          syncPlan(A.profile);
          brandHome(A.profile);
          return A.profile;
        });
    });
  };

  /* The logo goes Home: the app's own home for someone signed in, the site's
     homepage for a visitor (the href in the page). */
  function brandHome(p) {
    var links = document.querySelectorAll(".app-bar a.brand");
    for (var i = 0; i < links.length; i++) links[i].setAttribute("href", p.role && p.role !== "admin" ? "employee.html" : "dashboard.html");
  }

  /* The plan lives on the account (profiles.plan), but product.js reads it from
     this browser (cc_user_v1.pro), so a Pro account looked free on a second
     device. This copies Pro down to the browser. It never takes Pro away and
     never writes to the account — checkout is the only place that does. */
  function syncPlan(p) {
    try {
      if (!p || p.plan !== "pro" || !window.CC || !CC.user) return;
      var u = CC.user() || { email: p.email || "", name: p.full_name || "", via: "email", since: Date.now() };
      if (u.pro === true) return;
      u.pro = true; if (!u.plan) u.plan = "account";
      CC.saveUser(u);
    } catch (e) { /* storage blocked: the page still works as free */ }
  }
  A.isPro = function () { return !!(A.profile && A.profile.plan === "pro"); };

  /* keep the query (e.g. checkout.html?plan=pro&coupon=WELCOME30) so it survives the sign-in round trip; login.html validates it */
  function here() { return (location.pathname.split("/").pop() || "dashboard.html") + location.search; }
  function goLogin() { location.replace("login.html?next=" + encodeURIComponent(here())); }

  /* guard("admin") — admins only. guard("any") — any signed-in user. */
  A.guard = function (need) {
    if (MODE === "demo") return Promise.resolve(null);
    return A.init().then(function (p) {
      if (!p) { goLogin(); return null; }
      if (need === "admin" && p.role !== "admin") { location.replace("employee.html"); return null; }
      return p;
    });
  };

  /* ---------- auth actions (all return { error } / { data:{session} }) ---------- */
  function trackSignup(r) {
    if (!r || !r.error) { try { window.CCTrack && CCTrack("signup"); } catch (e) {} }
    return r;
  }
  /* Marketing-email consent (2026-09-29). The signup checkbox is unchecked by
     default and optional; only when it is ticked does the signup metadata carry
     marketing_opt_in + the wording version. The database trigger
     on_auth_user_created_marketing records it (supabase/cc-001-marketing-consent.sql)
     and accepts only a version listed in public.marketing_consent_texts. */
  A.CONSENT_VERSION = "cc-2026-09-29";
  A.CONSENT_TEXT = "Send me CompanyCard tips and occasional offers by email. Unsubscribe anytime.";
  /* Sign-up source (2026-12-22): the first touch assets/analytics.js keeps in
     localStorage cc_ft (utm tags, click-id flag, external referrer, landing). */
  function firstTouch() {
    try { var o = JSON.parse(localStorage.getItem("cc_ft") || "null"); return (o && typeof o === "object" && o.ts) ? o : null; }
    catch (e) { return null; }
  }
  function withConsent(data, marketing) {
    if (marketing === true) { data.marketing_opt_in = true; data.marketing_consent_version = A.CONSENT_VERSION; }
    var ft = firstTouch(); if (ft) data.first_touch = ft;
    return data;
  }

  A.signupAdmin = function (fullName, companyName, email, password, marketing) {
    if (MODE === "local")
      return call("POST", "/api/signup",
        { fullName: fullName, companyName: companyName, email: email, password: password })
        .then(function (r) { return r.error ? r : { data: { session: true } }; }).then(trackSignup);
    return sb.auth.signUp({ email: email, password: password,
      options: { data: withConsent({ full_name: fullName, company_name: companyName }, marketing) } }).then(trackSignup);
  };

  A.signupInvited = function (fullName, email, password, token, marketing) {
    if (MODE === "local")
      return call("POST", "/api/signup-invite",
        { fullName: fullName, email: email, password: password, token: token })
        .then(function (r) { return r.error ? r : { data: { session: true } }; }).then(trackSignup);
    return sb.auth.signUp({ email: email, password: password,
      options: { data: withConsent({ full_name: fullName, invite_token: token }, marketing) } }).then(trackSignup);
  };

  /* Email preferences (Settings). Reads the signed-in user's own row; writes go
     through the set_marketing_opt_in RPC only (a direct update of these columns
     is refused by the database). Resolve to true/false, or null when unknown. */
  A.marketingOptIn = function () {
    if (MODE !== "supabase" || !A.session) return Promise.resolve(null);
    return sb.from("profiles").select("marketing_opt_in").eq("id", A.session.user.id).single()
      .then(function (r) { return (r.error || !r.data) ? null : r.data.marketing_opt_in === true; },
            function () { return null; });
  };
  A.setMarketingOptIn = function (on) {
    if (MODE !== "supabase" || !A.session) return Promise.resolve(null);
    return sb.rpc("set_marketing_opt_in", { p_opt_in: on === true })
      .then(function (r) { return (r.error || typeof r.data !== "boolean") ? null : r.data; },
            function () { return null; });
  };

  A.login = function (email, password) {
    if (MODE === "local")
      return call("POST", "/api/login", { email: email, password: password });
    return sb.auth.signInWithPassword({ email: email, password: password });
  };

  /* ---------- password reset (app/reset.html) ----------
     The email links to reset.html#token_hash=...: the token sits after "#", so no
     server log or referrer sees it, and it is spent only when the new password is
     submitted (a mail scanner that opens the link does not use it up). */
  A.canReset = function () { return MODE === "supabase" && cfg.passwordReset === true; };
  A.RESET_URL = "https://company-card.com/app/reset.html";
  A.requestReset = function (email) { return sb.auth.resetPasswordForEmail(email, { redirectTo: A.RESET_URL }); };
  A.finishReset = function (tokenHash, password) {
    /* one link = one verify; a second try (say, a refused password) reuses the session it opened */
    var ready = A._resetHash === tokenHash ? Promise.resolve({}) : sb.auth.verifyOtp({ type: "recovery", token_hash: tokenHash });
    return ready.then(function (r) {
      if (r.error) { r.error.stage = "link"; return r; }
      A._resetHash = tokenHash;
      return sb.auth.updateUser({ password: password }).then(function (u) {
        if (u.error) return u;
        /* whoever knew the old password is signed out everywhere else */
        return sb.auth.signOut({ scope: "others" }).then(function () { return u; }, function () { return u; });
      });
    });
  };
  A.logout = function () {
    var done = function () { location.href = "login.html"; };
    if (MODE === "local") { call("POST", "/api/logout").then(done, done); return; }
    if (MODE === "supabase") { sb.auth.signOut().then(done, done); return; }
    done();
  };

  A.inviteInfo = function (token) {
    if (MODE === "local")
      return call("GET", "/api/invite/" + encodeURIComponent(token)).then(function (r) {
        if (r.error) return null;
        return { company_name: r.data.companyName, email: r.data.email, role: r.data.role };
      });
    return sb.rpc("invite_info", { p_token: token }).then(function (r) {
      return (r.data && r.data[0]) || null;
    });
  };

  A.homeFor = function (role) { return role === "admin" ? "dashboard.html" : "employee.html"; };

  /* ---------- invites (admin) ---------- */
  A.createInvite = function (email, role) {
    var base = location.href.replace(/[^/]*(\?.*)?$/, "");
    if (MODE === "local")
      return call("POST", "/api/invites", { email: email, role: role || "employee" })
        .then(function (r) {
          if (r.error) throw new Error(r.error.message);
          return base + "signup.html?invite=" + r.data.token;
        });
    return A.init().then(function (p) {
      if (!p || p.role !== "admin") throw new Error("Admins only");
      return sb.from("invites")
        .insert({ company_id: p.company_id, email: email || null, role: role || "employee", created_by: p.id })
        .select("token").single();
    }).then(function (r) {
      if (r.error) throw r.error;
      return base + "signup.html?invite=" + r.data.token;
    });
  };

  /* ---------- cards ---------- */
  A.pushCard = function (card) {
    if (!A.enabled || !A.session) return Promise.resolve(null);
    if (MODE === "local")
      return call("PUT", "/api/cards/" + encodeURIComponent(card.id),
        { data: card, isPublic: card.isPublic !== false });
    return sb.from("cards").upsert({
      company_id: A.profile.company_id, owner_id: A.session.user.id,
      slug: card.id, is_public: card.isPublic !== false, data: card
    }, { onConflict: "slug" }).then(function (r) {
      /* CC.shareUrl hands out the stable /c/<slug> link only while this push
         is not known to have failed (product.js CC.isSynced). */
      if (window.CC && CC.markSynced) CC.markSynced(card.id, !(r && r.error));
      return r;
    });
  };

  A.deleteCard = function (cardId) {
    if (!A.enabled || !A.session) return Promise.resolve(null);
    if (MODE === "local") return call("DELETE", "/api/cards/" + encodeURIComponent(cardId));
    return sb.from("cards").delete().eq("slug", cardId);
  };

  A.myCards = function () {
    if (MODE === "local")
      return call("GET", "/api/cards").then(function (r) {
        if (r.error) return { error: r.error, data: null };
        return { data: r.data.cards.map(function (c) { return { slug: c.slug, data: c.data, updated_at: c.updatedAt }; }) };
      });
    /* team cards are left out here (they belong to the Team page, and a roster
       of them with photos is heavy): syncLocal skips any that slip through */
    return sb.from("cards").select("slug, data, updated_at")
      .eq("owner_id", A.session.user.id)
      .or("data->>team.is.null,data->>team.neq.true")
      .order("updated_at", { ascending: false });
  };

  /* Mark the current user's plan (called when the fake payment completes). */
  A.setPlan = function (plan) {
    if (MODE !== "supabase" || !A.session) return Promise.resolve(null);
    return sb.from("profiles").update({ plan: plan || "pro" }).eq("id", A.session.user.id)
      .then(function (r) { if (r && !r.error && A.profile) A.profile.plan = plan || "pro"; return r; });
  };

  /* ---------- Pro: counters and leads (supabase/cc-003-leads-and-card-stats.sql) ----------
     Both resolve to { data: [...] } and never reject. cardStats is empty for a
     free account (the function answers Pro only). leads is the signed-in
     owner's own rows — the database enforces that, not this file — read in
     pages because PostgREST returns at most 1000 rows per request. */
  A.cardStats = function () {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ data: [] });
    return sb.rpc("cc_my_card_stats").then(
      function (r) { return { data: (r && !r.error && Array.isArray(r.data)) ? r.data : [], error: (r && r.error) || null }; },
      function () { return { data: [], error: { message: "network" } }; });
  };
  A.leads = function () {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ data: [] });
    var all = [], PAGE = 1000, MAX_PAGES = 6;
    function page(i) {
      return sb.from("card_leads").select("id, card_slug, name, email, phone, company, note, created_at")
        .order("created_at", { ascending: false }).order("id", { ascending: false })
        .range(i * PAGE, i * PAGE + PAGE - 1)
        .then(function (r) {
          if (!r || r.error || !Array.isArray(r.data)) return { data: all, error: (r && r.error) || { message: "failed" } };
          all = all.concat(r.data);
          return (r.data.length === PAGE && i + 1 < MAX_PAGES) ? page(i + 1) : { data: all, error: null };
        });
    }
    return page(0).then(null, function () { return { data: all, error: { message: "network" } }; });
  };
  A.deleteLead = function (id) {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ error: { message: "Not signed in" } });
    return sb.from("card_leads").delete().eq("id", id).then(null, function () { return { error: { message: "network" } }; });
  };

  /* Every lead of this account at once - the way out when a form was flooded. */
  A.deleteAllLeads = function () {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ error: { message: "Not signed in" } });
    return sb.from("card_leads").delete().eq("owner_id", A.session.user.id).then(null, function () { return { error: { message: "network" } }; });
  };

  /* ---------- Team cards on the account + the private leads inbox ----------
     (product.js "Team cards on the account"; supabase/cc-004-team-card-inbox.sql)
     Every function resolves and never rejects. The database decides who may do
     what - these are convenience wrappers, not the access control. */
  function teamReady() {
    return MODE === "supabase" && !!A.session && !!A.profile && A.profile.role === "admin" && A.isPro() && !!window.CC;
  }
  /* Save one roster member's card under its slug, owned by the signed-in admin.
     Resolves to { error, sig, gone }: sig is what to keep as member.pushed.
     A card is CREATED only the first time (member.pushed is empty). After that
     it is only ever UPDATED, and the update must find the row: when it does not
     - the card was removed from the account, from another browser - the answer
     is { gone: true } and nothing is written. A removed card never comes back
     because some browser still has it on its roster; the caller makes the
     member a local card again, and saving it to the account is the admin's
     explicit choice. */
  A.pushTeamCard = function (team, member) {
    if (!teamReady() || !member || !member.srv || !member.slug || member.restored)
      return Promise.resolve({ error: { message: "not_available" } });
    var data = CC.teamCardData(member, team), sig = CC.teamCardSig(data), uid = A.session.user.id;
    function fail() { return { error: { message: "network" } }; }
    function update(first) {
      return sb.from("cards").update({ is_public: true, data: data })
        .eq("slug", member.slug).eq("owner_id", uid).select("slug")
        .then(function (r) {
          if (!r || r.error) return { error: (r && r.error) || { message: "failed" } };
          if (!Array.isArray(r.data) || r.data.length === 0)
            return first ? { error: { message: "slug_taken" } } : { error: { message: "gone" }, gone: true };
          return { error: null, sig: sig };
        }, fail);
    }
    if (member.pushed) return update(false);
    return sb.from("cards").insert({
      company_id: A.profile.company_id, owner_id: uid,
      slug: member.slug, is_public: true, data: data
    }).then(function (r) {
      /* the slug is already there: a first save that reached the account but was
         never recorded here (the tab closed). The row exists, so finishing it is
         an update of my own row - it matches nothing if the row is not mine. */
      if (r && r.error && r.error.code === "23505") return update(true);
      return { error: (r && r.error) || null, sig: sig };
    }, fail);
  };
  /* Remove one of my team cards from the account. Resolves to { error, removed }:
     removed is how many rows really went. 0 with no error means the request ran
     but nothing matched - an expired sign-in looks exactly like that - so the
     caller must not report success on it. */
  A.deleteTeamCard = function (slug) {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ error: { message: "Not signed in" }, removed: 0 });
    return sb.from("cards").delete().eq("slug", slug).eq("owner_id", A.session.user.id).select("slug")
      .then(function (r) {
        if (!r || r.error) return { error: (r && r.error) || { message: "failed" }, removed: 0 };
        return { error: null, removed: Array.isArray(r.data) ? r.data.length : 0 };
      }, function () { return { error: { message: "network" }, removed: 0 }; });
  };
  /* The signed-in admin's team cards as the account has them, without the
     images: enough to list a card on a browser that did not create it. */
  A.teamCards = function () {
    /* an error, not an empty list: "could not ask" must never read as "the account has none" */
    if (!teamReady()) return Promise.resolve({ data: [], error: { message: "not_available" } });
    return sb.from("cards")
      .select("slug, updated_at, name:data->>name, title:data->>title, lead_form:data->leadForm")
      .eq("owner_id", A.session.user.id).eq("data->>team", "true")
      .order("updated_at", { ascending: false }).limit(1000)
      .then(function (r) { return { data: (r && !r.error && Array.isArray(r.data)) ? r.data : [], error: (r && r.error) || null }; },
            function () { return { data: [], error: { message: "network" } }; });
  };
  /* Make (or replace) the inbox link of one of my cards. Resolves to { key } -
     the only time the key exists outside the holder's link: the database keeps
     its SHA-256 - or to { error }. A replaced link stops working at once. */
  A.inboxKeyRotate = function (slug) {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ error: { message: "Not signed in" } });
    return sb.rpc("cc_inbox_key_rotate", { p_slug: slug }).then(function (r) {
      var d = r && r.data;
      if (!r || r.error || !d || d.ok !== true || !/^[0-9a-f]{64}$/.test(String(d.key || "")))
        return { error: { message: (d && d.error) || "failed" } };
      return { key: d.key };
    }, function () { return { error: { message: "network" } }; });
  };
  /* Which of my cards have an inbox link, and since when: [{ slug, created_at }]. */
  A.inboxKeys = function () {
    if (MODE !== "supabase" || !A.session) return Promise.resolve({ data: [] });
    return sb.rpc("cc_my_inbox_keys").then(
      function (r) { return { data: (r && !r.error && Array.isArray(r.data)) ? r.data : [], error: (r && r.error) || null }; },
      function () { return { data: [], error: { message: "network" } }; });
  };

  /* Every card + owner of my company (admin only — server enforces). */
  A.companyCards = function () {
    if (MODE === "local") return call("GET", "/api/cards").then(function (r) {
      return r.error ? { error: r.error, data: null } : { data: r.data.cards };
    });
    if (!A.profile) return Promise.resolve({ error: { message: "Not signed in" }, data: null });
    return sb.from("cards")
      .select("slug, data, updated_at, owner_id, profiles:owner_id (full_name, email, role)")
      .eq("company_id", A.profile.company_id)
      .order("updated_at", { ascending: false });
  };

  A.companyPeople = function () {
    if (MODE === "local") return call("GET", "/api/people").then(function (r) {
      return r.error ? { error: r.error, data: null } : { data: r.data.people };
    });
    return sb.from("profiles").select("id, full_name, email, role, created_at")
      .order("created_at", { ascending: true });
  };

  /* Public card by slug (anonymous visitors — QR / share link). */
  A.publicCard = function (slug) {
    if (MODE === "local")
      return call("GET", "/api/public/" + encodeURIComponent(slug)).then(function (r) {
        return r.error ? { error: r.error, data: null } : { data: { data: r.data.data } };
      });
    /* through cc_card_public (supabase/cc-004): one card for one slug. The table
       itself is not readable by a visitor - that would list every published card. */
    return sb.rpc("cc_card_public", { p_slug: slug }).then(function (r) {
      if (!r || r.error) return { error: (r && r.error) || { message: "failed" }, data: null };
      if (!r.data || typeof r.data !== "object" || !r.data.data) return { error: { message: "Card not found" }, data: null };
      return { data: { data: r.data.data }, error: null };
    }, function () { return { error: { message: "network" }, data: null }; });
  };

  /* ---------- keep local demo storage in sync ---------- */
  A.syncLocal = function () {
    if (!A.enabled || !A.session || !window.CC) return Promise.resolve();
    return A.myCards().then(function (r) {
      if (r.error || !r.data) return;
      /* Server rows are copied into this browser and never pushed back from here:
         the copy goes through the plain local save, under the row's own slug. A
         row whose data.id named a different card would otherwise be upserted
         over that card on every page load. */
      var put = A._localSave || window.CC.save;
      r.data.forEach(function (row) {
        if (!row || !row.slug || !row.data || typeof row.data !== "object" || Array.isArray(row.data)) return;
        /* a team card is an employee's card, kept on the Team page (data.team is
           set by CC.teamCardData): it is not one of "My cards" */
        if (row.data.team === true) return;
        var d = {}, k;
        for (k in row.data) if (Object.prototype.hasOwnProperty.call(row.data, k)) d[k] = row.data[k];
        d.id = row.slug;
        put(d);
        if (window.CC.markSynced) window.CC.markSynced(row.slug, true);
      });
    });
  };

  document.addEventListener("DOMContentLoaded", function () {
    if (!A.enabled || !window.CC) return;
    var save = window.CC.save, remove = window.CC.remove;
    A._localSave = save;
    window.CC.save = function (card) { save(card); return A.pushCard(card); };
    window.CC.remove = function (id) { remove(id); A.deleteCard(id); };
    A.init().then(function (p) { if (p) { syncPlan(p); A.syncLocal(); } });
  });

  /* ---------- sign-out buttons ---------- */
  document.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("[data-signout]");
    if (el) { e.preventDefault(); A.logout(); }
  });
})();
