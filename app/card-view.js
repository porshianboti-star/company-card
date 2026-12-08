/* CompanyCard — public card page composition, shared by app/card.html (the
   card travels in the URL: #c= or ?id=) and app/c.html (the card lives in
   Supabase and is served at /c/<slug>). The card itself is drawn by
   CC.renderCard in product.js; this file owns everything around it — the
   "Scan to open" QR panel, the "Make your own CompanyCard" credit (free plan
   only), the lead form (Pro), the Save-contact handler, the view/save counters
   and the GA4 signup_click — so the two pages cannot drift apart. Every href is root-absolute: c.html is served at /c/<slug>,
   where a relative "builder.html" would resolve to /c/builder.html. */
(function () {
  "use strict";

  var LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 84" width="388" height="84" role="img" aria-label="CompanyCard" class="logo-lockup" style="height:30px;margin:0 auto 18px"><rect x="9" y="18" width="74" height="48" rx="9" stroke="#1A1814" stroke-width="2" fill="none"/><path d="M 57.19,26.81 A 13,13 0 1 0 57.19,45.19" stroke="#1A1814" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.3"/><path d="M 43.19,36.81 A 13,13 0 1 0 43.19,55.19" stroke="#1A1814" stroke-width="6" stroke-linecap="round" fill="none"/><text x="104" y="56.5" font-family="Marcellus, Georgia, serif" font-size="42" letter-spacing="1" fill="#1A1814">CompanyCard</text></svg>';
  var PLUS = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M5 12h14"/></svg>';
  /* Absolute + tagged so the credit is the same crawlable link whether the card
     is opened from a share, embedded on someone else's site or served at
     /c/<slug>; _top so a click inside the 360x600 embed iframe opens the
     builder full-page rather than inside the frame. */
  var BUILDER = "https://company-card.com/app/builder.html?utm_source=shared_card";

  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function toast(m) {
    var t = document.getElementById("toast"); if (!t) return;
    t.textContent = m; t.classList.add("show"); clearTimeout(t._t);
    t._t = setTimeout(function () { t.classList.remove("show"); }, 2200);
  }

  var V = (window.CCView = {});
  V.toast = toast;

  /* ---------- Server calls (public card only) ----------
     Three functions in supabase/cc-003-leads-and-card-stats.sql, called with the
     publishable key like the card fetch itself. Every one of them resolves —
     to null on any failure — so a slow or broken call can never stop the card
     from being drawn or the contact from being saved. */
  var cfg = window.CC_CONFIG || {};
  function rpc(name, body) {
    if (!cfg.supabaseUrl || !cfg.supabaseAnonKey || !window.fetch) return Promise.resolve(null);
    return fetch(cfg.supabaseUrl + "/rest/v1/rpc/" + name, {
      method: "POST",
      headers: { apikey: cfg.supabaseAnonKey, Authorization: "Bearer " + cfg.supabaseAnonKey, "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body || {})
    }).then(function (r) { return r.ok ? r.json().catch(function () { return null; }) : null; },
            function () { return null; });
  }
  function once(key) {   /* true the first time a key is seen in this tab */
    try { if (sessionStorage.getItem(key) === "1") return false; sessionStorage.setItem(key, "1"); } catch (e) {}
    return true;
  }
  /* A view is a person opening someone else's card: not the owner looking at
     their own (the card, or the team roster it belongs to, is in this browser's
     storage), not a crawler rendering
     the page, and not the same tab reloading. */
  V.shouldCount = function (slug) {
    var own = false, seen = false;
    try { own = !!CC.get(slug) || !!(CC.teamMemberBySlug && CC.teamMemberBySlug(slug)); } catch (e) {}
    try { seen = sessionStorage.getItem("cc_v_" + slug) === "1"; } catch (e) {}
    var bot = !!navigator.webdriver || /bot|crawl|spider|slurp|preview|headless|lighthouse|monitor/i.test(navigator.userAgent || "");
    return !own && !seen && !bot;
  };
  /* Resolves to { pro, lead_form } or null. count=true also records one view. */
  V.cardFlags = function (slug, count) {
    return rpc("cc_card_open", { p_slug: slug, p_count: !!count }).then(function (j) {
      if (!j || typeof j !== "object") return null;
      if (count) once("cc_v_" + slug);
      return { pro: j.pro === true, lead_form: j.lead_form === true };
    });
  };

  var LEAD_ERR = {
    name_required: "Add your name.",
    contact_required: "Add an email or a phone number.",
    bad_email: "That email doesn\u2019t look right.",
    bad_phone: "Use digits only for the phone number.",
    too_long: "That\u2019s a bit long \u2014 shorten it and try again.",
    busy: "This card is getting a lot of messages right now. Please try again later.",
    preview: "This is your own preview. Share the card link and visitors can send you their details."
  };
  /* The lead form. Everything a visitor types goes to cc_submit_lead and nowhere
     else — not to analytics, not into the URL. The hidden "website" input is a
     trap for form-filling bots: a person never sees it, so a value in it means
     the submission is not sent. */
  function mountLead(slot, card, slug) {
    var name = card.name || "the card owner", first = String(name).trim().split(/\s+/)[0] || name;
    slot.innerHTML =
      '<div class="lead-card">' +
        '<button class="btn btn-ghost btn-block" type="button" id="lead-open" aria-expanded="false" aria-controls="lead-form">Send ' + esc(first) + ' your details</button>' +
        '<form class="lead-form" id="lead-form" hidden novalidate>' +
          '<h3>Send your details to ' + esc(name) + '</h3>' +
          '<label class="fl" for="lf-name">Your name</label>' +
          '<input class="inp" id="lf-name" type="text" autocomplete="name" maxlength="120">' +
          '<label class="fl" for="lf-email">Email</label>' +
          '<input class="inp" id="lf-email" type="email" inputmode="email" autocomplete="email" maxlength="200">' +
          '<label class="fl" for="lf-phone">Phone</label>' +
          '<input class="inp" id="lf-phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="40">' +
          '<label class="fl" for="lf-company">Company <span class="fl-sub">optional</span></label>' +
          '<input class="inp" id="lf-company" type="text" autocomplete="organization" maxlength="120">' +
          '<label class="fl" for="lf-note">Note <span class="fl-sub">optional</span></label>' +
          '<textarea class="inp" id="lf-note" rows="3" maxlength="1000"></textarea>' +
          '<div class="lead-hp" aria-hidden="true"><label>Leave this empty <input id="lf-hp" type="text" tabindex="-1" autocomplete="off"></label></div>' +
          '<p class="lead-err" id="lead-err" role="alert" hidden></p>' +
          '<button class="btn btn-primary btn-block" type="submit" id="lead-send">Send my details</button>' +
          /* a team card belongs to the company's account: the admin who rolled it out
             reads its leads, and so does the person once they have an inbox link */
          '<p class="lead-note">Your details go to ' + esc(name) + (card.team === true ? ' and ' + (card.company ? esc(card.company) : 'their company') : '') + ' and are kept by CompanyCard so they can get back to you. ' +
            '<a href="https://company-card.com/privacy-policy.html" target="_blank" rel="noopener">Privacy</a></p>' +
        '</form>' +
        '<p class="lead-done" id="lead-done" role="status" hidden></p>' +
      '</div>';
    var $ = function (id) { return slot.querySelector("#" + id); };
    var open = $("lead-open"), form = $("lead-form"), err = $("lead-err"), send = $("lead-send"), done = $("lead-done");
    function fail(code) { err.textContent = (Object.prototype.hasOwnProperty.call(LEAD_ERR, code) && LEAD_ERR[code]) || "Couldn\u2019t send right now. Please try again."; err.hidden = false; }
    function finish() {
      form.hidden = true; open.remove();   /* .btn sets display, which outranks [hidden] */
      done.textContent = "Sent \u2014 " + name + " has your details."; done.hidden = false;
    }
    open.addEventListener("click", function () {
      form.hidden = !form.hidden;
      open.setAttribute("aria-expanded", form.hidden ? "false" : "true");
      if (!form.hidden) { $("lf-name").focus(); if (form.scrollIntoView) form.scrollIntoView({ block: "nearest", behavior: "smooth" }); }
    });
    var busy = false;
    form.addEventListener("submit", function (e) {
      e.preventDefault(); if (busy) return;
      err.hidden = true;
      var v = function (id) { return $(id).value.trim(); };
      var nm = v("lf-name"), em = v("lf-email"), ph = v("lf-phone");
      if (!nm) { fail("name_required"); $("lf-name").focus(); return; }
      if (!em && !ph) { fail("contact_required"); $("lf-email").focus(); return; }
      if (em && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)) { fail("bad_email"); $("lf-email").focus(); return; }
      /* a filled trap is refused out loud and emptied: if a password manager wrote
         into it, the person sees an error and their second press goes through */
      if ($("lf-hp").value) { $("lf-hp").value = ""; fail(""); return; }
      if (!slug) { fail("preview"); return; }
      busy = true; send.disabled = true; send.textContent = "Sending\u2026";
      rpc("cc_submit_lead", { p_slug: slug, p_name: nm, p_email: em || null, p_phone: ph || null, p_company: v("lf-company") || null, p_note: v("lf-note") || null })
        .then(function (j) {
          busy = false; send.disabled = false; send.textContent = "Send my details";
          if (j && j.ok === true) {
            finish();
            try { if (typeof gtag === "function") gtag("event", "lead_submitted", { page_location: "/c" }); } catch (e2) {}
          } else { fail(j && j.error); }
        });
    });
  }

  /* Empty / not-public state. opts: { title, text, cta } */
  V.empty = function (view, opts) {
    opts = opts || {};
    view.innerHTML =
      '<div class="cc-shell" style="padding:40px 28px;text-align:center">' + LOGO +
      '<h2 style="margin-bottom:8px">' + esc(opts.title || "No card to show") + '</h2>' +
      '<p style="color:var(--slate-500);margin-bottom:22px">' + esc(opts.text || "This link doesn't contain a card yet.") + '</p>' +
      '<a class="btn btn-primary btn-lg" href="/app/builder.html">' + esc(opts.cta || "Create your free card") + '</a></div>';
  };

  /* The card. opts: { qrUrl, qrFallback, source, pageLocation,
       slug    — the public slug when the card lives on the server (c.html, or the
                 owner's own synced card); enables the counters and the lead form
       count   — record this visitor's Save contact (see V.shouldCount)
       flags   — { pro, lead_form } when already known
       pending — flags are on their way: hold the credit back until setFlags }
     Returns { setFlags(flags) }: Pro removes the credit, lead_form adds the form.
     With no flags the page is the free one — credit shown, no form — which is
     also what a failed lookup falls back to. */
  V.show = function (view, card, opts) {
    opts = opts || {};
    var qrCard = card.showQR ? "" :
      '<div class="qr-card"><h3>Scan to open</h3><p>Point a camera here to share this card.</p>' +
      '<div class="qrbox" id="qr" style="margin-top:14px"></div></div>';
    view.innerHTML =
      '<div class="cc-shell" id="cc">' + CC.renderCard(card) + '</div>' +
      '<div id="lead-slot"></div>' +
      qrCard +
      '<div class="made"' + (opts.pending ? ' style="visibility:hidden"' : '') + '><a class="btn btn-ghost" href="' + BUILDER + '" target="_top">' + PLUS + ' Make your own CompanyCard</a></div>';

    var ccEl = document.getElementById("cc");
    ccEl.addEventListener("click", function (e) {
      if (e.target.closest("[data-save]")) {
        e.preventDefault(); CC.downloadVcard(card); toast("Contact downloaded");
        if (opts.slug && opts.count && once("cc_s_" + opts.slug)) rpc("cc_card_saved", { p_slug: opts.slug });
      }
    });

    var leadOn = false;
    function setFlags(flags) {
      var made = view.querySelector(".made");
      if (made) { if (flags && flags.pro === true) made.remove(); else made.style.visibility = ""; }
      if (flags && flags.lead_form === true && !leadOn) {
        var slot = view.querySelector("#lead-slot");
        if (slot) { leadOn = true; mountLead(slot, card, opts.slug || ""); }
      }
    }
    if (!opts.pending) setFlags(opts.flags || null);

    /* A shared card is the one place we reach someone who is not looking for
       us — the product's only growth channel that owes nothing to domain
       authority. Reported as signup_click so it lands in the same funnel as
       the site's CTAs, with a source so the viral loop can be told apart:
       "shared_card" (card.html) or "public_card" (/c/<slug>). */
    var madeEl = view.querySelector(".made a");
    if (madeEl) {
      madeEl.addEventListener("click", function () {
        try {
          if (typeof gtag === "function") {
            gtag("event", "signup_click", { source: opts.source || "shared_card", page_location: opts.pageLocation || "/app/card" });
          }
        } catch (e) { /* never block the navigation on analytics */ }
      });
    }

    if (card.showQR) { CC.fillQR(ccEl, card); }
    else {
      var qel = document.getElementById("qr");
      if (!CC.qr(qel, opts.qrUrl || location.href, 168) && opts.qrFallback) CC.qr(qel, opts.qrFallback, 168);
    }
    return { setFlags: setFlags };
  };
})();
