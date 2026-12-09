/* CompanyCard — private leads inbox (app/inbox.html).
   The address is  …/app/inbox.html#k=<64 hex>.  The key after "#" is sent to
   exactly one place: the cc_inbox function of the database, in the body of a
   POST. That function (supabase/cc-004-team-card-inbox.sql) looks the key up by
   its SHA-256 and answers with ONE card's counters and its newest leads, or
   with null - the same null for a wrong, malformed or replaced key.
   Read-only by construction: nothing on this page writes anything.
   Everything a visitor typed into a lead form is untrusted. It is put on the
   page with textContent only - never innerHTML, never an attribute built from
   it other than a mailto:/tel: href with a fixed scheme - and every CSV cell
   that a spreadsheet could run as a formula is neutralised.
   No other script runs here: no analytics, no supabase-js, nothing third-party. */
(function () {
  "use strict";

  /* never draw inside someone else's frame (the HTTP header says the same) */
  if (window.top !== window.self) { try { document.body.textContent = ""; } catch (e) {} return; }

  var cfg = window.CC_CONFIG || {};
  var root = document.getElementById("inbox");
  var CARD_BASE = "https://company-card.com/c/";

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = String(text);
    return n;
  }
  function clear(n) { while (n.firstChild) n.removeChild(n.firstChild); }
  function str(v) { return typeof v === "string" ? v : (v == null ? "" : String(v)); }
  function num(n) { n = Number(n); return isFinite(n) ? n.toLocaleString("en-US") : "0"; }
  function when(ts) {
    var d = new Date(ts);
    return isNaN(d) ? "" : d.toLocaleDateString(undefined, { year: "numeric", month: "short", day: "numeric" });
  }
  function state(title, text) {
    clear(root);
    var p = el("p", "ib-state");
    p.appendChild(el("b", null, title));
    p.appendChild(document.createTextNode(text));
    root.appendChild(p);
  }

  /* ---------- CSV ----------
     Every cell is quoted and its quotes doubled. A cell whose first visible
     character is = + - or @ (ASCII or full-width), or that starts with a tab or
     a carriage return, would be run as a formula by a spreadsheet: it gets a
     leading apostrophe, which makes it text. The BOM makes Excel read UTF-8. */
  function csvCell(v) {
    v = str(v);
    if (/^[\t\r]|^\s*[=+\-@\uFF1D\uFF0B\uFF0D\uFF20]/.test(v)) v = "'" + v;
    return '"' + v.replace(/"/g, '""') + '"';
  }
  function toCsv(leads) {
    var rows = [["Name", "Email", "Phone", "Company", "Note", "Received (UTC)"]];
    leads.forEach(function (l) {
      rows.push([l.name, l.email, l.phone, l.company, l.note,
        l.created_at ? str(l.created_at).slice(0, 19).replace("T", " ") : ""]);
    });
    return "\uFEFF" + rows.map(function (r) { return r.map(csvCell).join(","); }).join("\r\n") + "\r\n";
  }
  function download(text, filename) {
    var blob = new Blob([text], { type: "text/csv;charset=utf-8" });
    var url = URL.createObjectURL(blob), a = document.createElement("a");
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 1500);
  }

  /* ---------- drawing ---------- */
  function count(label, total, recent) {
    var d = el("div", "ib-count");
    d.appendChild(el("b", null, num(total)));
    d.appendChild(el("span", null, label));
    d.appendChild(el("i", null, num(recent) + " in the last 30 days"));
    return d;
  }
  function leadRow(l) {
    var li = el("li"), who = el("div"), contact = el("div"), a;
    who.appendChild(el("b", null, str(l.name)));
    if (l.company) who.appendChild(el("span", "ib-co", str(l.company)));
    var email = str(l.email), phone = str(l.phone);
    if (email) {
      if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        a = el("a", null, email);
        a.href = "mailto:" + encodeURIComponent(email).replace(/%40/g, "@");
        contact.appendChild(a);
      } else contact.appendChild(el("span", "ib-plain", email));
    }
    if (phone) {
      var dial = phone.replace(/[^0-9+]/g, "");
      if (/^\+?[0-9]{5,20}$/.test(dial)) {
        a = el("a", null, phone);
        a.href = "tel:" + dial;
        contact.appendChild(a);
      } else contact.appendChild(el("span", "ib-plain", phone));
    }
    li.appendChild(who);
    li.appendChild(contact);
    li.appendChild(el("div", "ib-note", str(l.note)));
    li.appendChild(el("div", "ib-when", when(l.created_at)));
    return li;
  }
  function draw(j) {
    var card = (j.card && typeof j.card === "object") ? j.card : {};
    var c = (j.counts && typeof j.counts === "object") ? j.counts : {};
    var leads = Array.isArray(j.leads) ? j.leads.filter(function (l) { return l && typeof l === "object"; }) : [];
    var slug = str(card.slug), name = str(card.name) || "Your card";
    document.title = "Leads inbox — " + name;
    clear(root);

    var head = el("div", "ib-head"), left = el("div");
    left.appendChild(el("h1", null, name));
    var sub = [str(card.title), str(card.company)].filter(Boolean).join(" · ");
    if (sub) left.appendChild(el("p", null, sub));
    head.appendChild(left);
    if (/^[A-Za-z0-9_-]{1,80}$/.test(slug)) {
      var open = el("a", null, "Open the card");
      open.href = CARD_BASE + encodeURIComponent(slug);
      open.target = "_blank"; open.rel = "noopener noreferrer";
      head.appendChild(open);
    }
    root.appendChild(head);

    var counts = el("div", "ib-counts");
    counts.appendChild(count("Views", c.views, c.views_30d));
    counts.appendChild(count("Contact saves", c.saves, c.saves_30d));
    counts.appendChild(count("Leads", c.leads, c.leads_30d));
    root.appendChild(counts);

    var tools = el("div", "ib-tools"), btns = el("div");
    tools.appendChild(el("h2", null, "Leads"));
    var refresh = el("button", "ib-btn", "Refresh"); refresh.type = "button";
    refresh.addEventListener("click", function () { refresh.disabled = true; load(); });
    var csv = el("button", "ib-btn primary", "Export CSV"); csv.type = "button";
    csv.disabled = !leads.length;
    csv.addEventListener("click", function () {
      download(toCsv(leads), "leads-" + new Date().toISOString().slice(0, 10) + ".csv");
    });
    btns.appendChild(refresh); btns.appendChild(csv);
    tools.appendChild(btns);
    root.appendChild(tools);

    if (!leads.length) {
      root.appendChild(el("p", "ib-empty", "No leads yet. When someone opens your card and sends their details, they appear here."));
    } else {
      var ul = el("ul", "ib-list");
      leads.forEach(function (l) { ul.appendChild(leadRow(l)); });
      root.appendChild(ul);
      if (j.more === true) root.appendChild(el("p", "ib-more", "This card has " + num(c.leads) + " leads. This list and the CSV export hold only the newest " + num(leads.length) + ". Ask your company admin for the older ones."));
    }
    root.appendChild(el("p", "ib-foot", "This page is read-only. Anyone who has this link can read these leads, so keep it to yourself. Your company admin can replace the link at any time."));
  }

  /* ---------- loading ---------- */
  var m = /^#k=([0-9a-f]{64})$/.exec(location.hash || "");
  function load() {
    if (!m) { state("This link is not complete", "Open the full link your company admin sent you."); return; }
    if (!cfg.supabaseUrl || !cfg.supabaseAnonKey || !window.fetch) { state("We couldn’t load your leads", "Please try again in a moment."); return; }
    fetch(cfg.supabaseUrl + "/rest/v1/rpc/cc_inbox", {
      method: "POST",
      headers: { apikey: cfg.supabaseAnonKey, Authorization: "Bearer " + cfg.supabaseAnonKey, "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ p_key: m[1] }),
      cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer"
    }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    }).then(function (j) {
      if (!j || typeof j !== "object" || Array.isArray(j) || !j.card) {
        state("This inbox link doesn’t work", "It may have been replaced. Ask your company admin for the current link.");
        return;
      }
      draw(j);
    }).catch(function () {
      state("We couldn’t load your leads", "Check your connection and reload the page.");
    });
  }
  window.addEventListener("hashchange", function () { location.reload(); });
  load();
})();
