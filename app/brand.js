/* CompanyCard — "Build it for me" (2026-12-22).
   Asks the cc-brand server function to read a business website, then turns the
   answer into card values: name, tagline, links, brand colour, the logo in the
   photo's place and a photo from the site as the cover.
   - Text from a website is only ever put into card fields / .value / textContent.
   - Pictures arrive as bytes through our own function, are drawn on a canvas and
     kept as JPEG/PNG data URLs: nothing on a card points at somebody's server.
   - Only what the site states is used. A missing phone or profile stays empty. */
(function () {
  "use strict";
  var B = (window.CCBrand = {});
  var cfg = window.CC_CONFIG || {};
  B.base = (cfg.supabaseUrl || "").replace(/\/+$/, "") + "/functions/v1/cc-brand";

  /* mailbox providers: there is no business website behind these domains */
  var WEBMAIL = ("gmail.com googlemail.com outlook.com hotmail.com live.com msn.com passport.com yahoo.com ymail.com rocketmail.com icloud.com me.com mac.com aol.com aim.com " +
    "proton.me protonmail.com pm.me gmx.com gmx.net gmx.de gmx.at web.de mail.com email.com zoho.com zohomail.com yandex.com yandex.ru mail.ru inbox.ru list.ru bk.ru " +
    "fastmail.com hey.com tutanota.com tuta.com hushmail.com duck.com comcast.net xfinity.com verizon.net att.net sbcglobal.net bellsouth.net cox.net charter.net spectrum.net earthlink.net optonline.net " +
    "btinternet.com sky.com virginmedia.com talktalk.net ntlworld.com orange.fr wanadoo.fr free.fr laposte.net sfr.fr t-online.de freenet.de libero.it virgilio.it tiscali.it " +
    "telenet.be skynet.be ziggo.nl kpnmail.nl planet.nl bigpond.com optusnet.com.au rogers.com shaw.ca sympatico.ca telus.net uol.com.br bol.com.br terra.com.br " +
    "qq.com 163.com 126.com sina.com naver.com daum.net hanmail.net rediffmail.com walla.co.il walla.com netvision.net.il bezeqint.net 012.net.il zahav.net.il mailinator.com").split(" ");
  var PROVIDER = /^(yahoo|hotmail|outlook|live|gmx|yandex|aol)\.(com?\.)?[a-z]{2,3}$/;
  var PLATFORM = /(^|\.)(facebook|instagram|linkedin|x|twitter|tiktok|youtube|pinterest|linktr|google|wa|whatsapp|t|etsy|amazon|yelp)\.(com|me|ee|co|be)$/;
  B.isWebmail = function (host) { host = String(host || "").toLowerCase(); return WEBMAIL.indexOf(host) >= 0 || PROVIDER.test(host); };

  /* "https://www.Acme.com/about", "acme.com" or "me@acme.com" -> { host } or { error } */
  B.parse = function (raw) {
    var s = String(raw || "").trim().toLowerCase().slice(0, 300);
    if (!s) return { error: "Type your website address, like acme.com" };
    if (s.indexOf("@") > 0 && s.indexOf("/") < 0) s = s.split("@").pop();
    s = s.replace(/^[a-z]+:\/\//, "").split(/[\/?#]/)[0].split("@").pop().replace(/:\d+$/, "").replace(/\.+$/, "");
    try { s = new URL("https://" + s).hostname; } catch (e) { s = ""; }
    if (!/^([a-z0-9-]+\.)+([a-z]{2,24}|xn--[a-z0-9-]+)$/.test(s)) return { error: "That doesn't look like a website address. Try acme.com" };
    var bare = s.replace(/^www\./, "");
    if (B.isWebmail(bare)) return { error: "That's an email provider. Type your business website instead." };
    if (PLATFORM.test(bare)) return { error: "Type your own website. You can add social profiles to the card after." };
    return { host: bare };
  };
  B.hostFromEmail = function (email) { var p = String(email || "").indexOf("@") > 0 ? B.parse(email) : {}; return p.host || ""; };

  /* ---------- network ---------- */
  function get(url, ms) {
    var c = window.AbortController ? new AbortController() : null, t = c && setTimeout(function () { c.abort(); }, ms);
    return fetch(url, { headers: { apikey: cfg.supabaseAnonKey || "" }, signal: c ? c.signal : undefined, credentials: "omit", referrerPolicy: "no-referrer" })
      .then(function (r) { return r; }, function () { return null; })
      .then(function (r) { if (!r) { clearTimeout(t); return null; }
        var done = function (v) { clearTimeout(t); return { status: r.status, body: v }; };
        return (/json/.test(r.headers.get("content-type") || "") ? r.json() : r.blob()).then(done, function () { return done(null); }); });
  }
  B.read = function (host) {
    return get(B.base + "?host=" + encodeURIComponent(host), 14000).then(function (r) {
      if (r && r.status === 200 && r.body && r.body.ok) return r.body;
      throw new Error(r && r.status === 429 ? "busy" : "unreachable");
    });
  };

  /* ---------- pictures ---------- */
  function load(src) {
    return new Promise(function (res) {
      var i = new Image(), t = setTimeout(function () { res(null); }, 6000);
      i.onload = function () { clearTimeout(t); res(i.naturalWidth * i.naturalHeight > 4e7 ? null : i); }; i.onerror = function () { clearTimeout(t); res(null); };
      i.src = src;
    });
  }
  /* An SVG is only ever shown through <img> (no script runs, nothing external
     loads) and leaves the canvas as PNG. Without a size Firefox draws nothing. */
  function svgUrl(txt) {
    var d; try { d = new DOMParser().parseFromString(txt, "image/svg+xml"); } catch (e) { return ""; }
    var s = d && d.documentElement; if (!s || s.nodeName.toLowerCase() !== "svg") return "";
    var vb = (s.getAttribute("viewBox") || "").trim().split(/[\s,]+/).map(Number), w = parseFloat(s.getAttribute("width")), h = parseFloat(s.getAttribute("height"));
    if (vb.length === 4 && vb[2] > 0 && vb[3] > 0) { w = vb[2]; h = vb[3]; }
    if (!(w > 0 && h > 0)) return "";
    var k = 800 / Math.max(w, h); s.setAttribute("width", Math.round(w * k)); s.setAttribute("height", Math.round(h * k));
    s.removeAttribute("class"); s.removeAttribute("style");
    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(new XMLSerializer().serializeToString(s));
  }
  B.svgImage = function (txt) {
    if (!/\sxmlns\s*=/.test(txt.slice(0, 2000).split(">")[0])) txt = txt.replace(/^<svg/i, '<svg xmlns="http://www.w3.org/2000/svg"');
    var u = svgUrl(txt); return u ? load(u) : Promise.resolve(null);
  };
  B.picture = function (p) {
    if (!p || !p.u) return Promise.resolve(null);
    return get(B.base + "?img=" + encodeURIComponent(p.u) + "&e=" + encodeURIComponent(p.e) + "&t=" + encodeURIComponent(p.t), 9000).then(function (r) {
      if (!r || r.status !== 200 || !r.body || !r.body.size) return null;
      return r.body.slice(0, 400).text().then(function (head) {
        if (/^\s*(\ufeff)?\s*<(\?xml|svg|!--|!doctype svg)/i.test(head)) return r.body.text().then(B.svgImage);
        var u = URL.createObjectURL(r.body);
        return load(u).then(function (i) { setTimeout(function () { URL.revokeObjectURL(u); }, 60000); return i; });
      });
    }).then(null, function () { return null; });
  };
  function canvas(w, h) { var c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
  function dims(i) { return { w: i.naturalWidth || i.width, h: i.naturalHeight || i.height }; }
  function pixels(img, n) { var c = canvas(n, n), x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0, n, n); return x.getImageData(0, 0, n, n).data; }

  function toHex(r, g, b) { return "#" + [r, g, b].map(function (v) { return Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, "0"); }).join("").toUpperCase(); }
  function rgb(h) { var n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
  function lum(h) { var a = rgb(h).map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * a[0] + .7152 * a[1] + .0722 * a[2]; }
  function contrastWhite(h) { return 1.05 / (lum(h) + .05); }
  function sat(h) { var c = rgb(h), a = Math.max.apply(0, c), b = Math.min.apply(0, c); return a ? (a - b) / a : 0; }
  function dist(a, b) { var p = rgb(a), q = rgb(b); return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) + Math.abs(p[2] - q[2]); }

  /* what a logo looks like: transparent or not, its own colours, light or dark ink */
  function look(img) {
    var N = 72, d = pixels(img, N), m = {}, solid = 0, light = 0, k, edge = 0, i;
    for (i = 0; i < d.length; i += 4) {
      var a = d[i + 3], px = (i / 4) % N, py = Math.floor(i / 4 / N);
      if (a > 200 && (px < 2 || py < 2 || px > N - 3 || py > N - 3)) edge++;
      if (a < 160) continue;
      solid++; if (d[i] > 225 && d[i + 1] > 225 && d[i + 2] > 225) { light++; continue; }
      k = (d[i] >> 5) + "." + (d[i + 1] >> 5) + "." + (d[i + 2] >> 5);
      var o = m[k] || (m[k] = { n: 0, r: 0, g: 0, b: 0 }); o.n++; o.r += d[i]; o.g += d[i + 1]; o.b += d[i + 2];
    }
    var min = solid * .02, cols = Object.keys(m).map(function (q) { var o = m[q]; return { n: o.n, h: toHex(o.r / o.n, o.g / o.n, o.b / o.n) }; })
      .filter(function (o) { return o.n > min; }).sort(function (x, y) { return y.n * (.35 + sat(y.h)) - x.n * (.35 + sat(x.h)); });
    var s = dims(img);
    return { colors: cols.map(function (o) { return o.h; }), ratio: s.w / s.h, size: Math.min(s.w, s.h), max: Math.max(s.w, s.h),
      opaque: edge > (8 * N - 16) * .9, white: solid > 0 && light / solid > .8, empty: solid < 12 };
  }
  /* a real photo: many colours, not mostly blank or white, and wide enough */
  function photoScore(img) {
    var s = dims(img), r = s.w / s.h;
    if (s.w < 560 || s.h < 240 || r < 1.15 || r > 4.2) return 0;
    var d = pixels(img, 40), set = {}, white = 0, clear = 0, i;
    for (i = 0; i < d.length; i += 4) {
      if (d[i + 3] < 200) { clear++; continue; }
      if (d[i] > 240 && d[i + 1] > 240 && d[i + 2] > 240) white++;
      set[(d[i] >> 4) + "." + (d[i + 1] >> 4) + "." + (d[i + 2] >> 4)] = 1;
    }
    var n = Object.keys(set).length;
    if (clear > 60 || white > 640 || n < 70) return 0;
    return 1 + Math.min(1, n / 400) + (r > 1.4 && r < 2.6 ? .5 : 0);
  }
  function out(c, q) { var u = c.toDataURL("image/jpeg", q || .84); return /^data:image\/jpeg/.test(u) ? u : c.toDataURL("image/png"); }

  function coverFrom(img) {
    var W = 880, H = 364, s = dims(img), k = Math.max(W / s.w, H / s.h), c = canvas(W, H), x = c.getContext("2d");
    x.fillStyle = "#fff"; x.fillRect(0, 0, W, H);
    x.drawImage(img, (W - s.w * k) / 2, (H - s.h * k) * .42, s.w * k, s.h * k);
    return out(c, .8);
  }
  /* the logo in the photo's place: a square tile that suits the logo's ink */
  function tile(img, l, color) {
    var N = 400, c = canvas(N, N), x = c.getContext("2d"), s = dims(img);
    var fill = l.opaque && l.ratio > .8 && l.ratio < 1.25;                       /* an app icon fills the tile */
    x.fillStyle = l.white && !l.opaque ? color : "#fff"; x.fillRect(0, 0, N, N);
    var box = fill ? N : l.ratio > 1.6 ? N * .86 : N * .7, k = box / Math.max(s.w, s.h);
    x.imageSmoothingQuality = "high"; x.drawImage(img, (N - s.w * k) / 2, (N - s.h * k) / 2, s.w * k, s.h * k);
    return out(c, .92);
  }
  /* the logo as the background: brand colour behind, logo above the photo */
  function logoCover(img, l, color) {
    var W = 880, H = 364, c = canvas(W, H), x = c.getContext("2d"), s = dims(img);
    var bg = l.white ? color : (l.opaque ? "#ffffff" : "#ffffff"), g = x.createLinearGradient(0, 0, W, H);
    g.addColorStop(0, l.white ? CC.shade(bg, .12) : "#ffffff"); g.addColorStop(1, l.white ? CC.shade(bg, -.2) : CC.shade(color, .86));
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    var k = Math.min(W * .56 / s.w, H * .36 / s.h);
    x.imageSmoothingQuality = "high"; x.drawImage(img, (W - s.w * k) / 2, H * .32 - s.h * k / 2, s.w * k, s.h * k);
    return out(c, .9);
  }

  /* brand colour: the logo's own ink first, then the site's declared colour */
  function palette(looks, declared) {
    var all = [];
    looks.forEach(function (l) { all = all.concat(l.colors.slice(0, 4)); });
    var vivid = all.filter(function (h) { return sat(h) > .2 && lum(h) < .75 && lum(h) > .008; });
    var decl = (declared || []).filter(function (h) { return CC.safeColor(h) && lum(h) < .8; });
    var dark = all.filter(function (h) { return lum(h) < .2; });
    var list = vivid.concat(decl, dark), pick = [];
    list.forEach(function (h) { if (pick.length < 4 && pick.every(function (p) { return dist(p, h) > 70; })) pick.push(h); });
    /* the name is printed in this colour on white, so it must be readable there */
    var i = pick.findIndex(function (h) { return contrastWhite(h) >= 3; }), main = i >= 0 ? pick[i] : pick[0];
    for (var g = 0; main && contrastWhite(main) < 3 && g < 12; g++) main = CC.shade(main, -.12);
    if (main) main = String(main).toUpperCase();
    return main ? [main].concat(pick.filter(function (h) { return h !== main; })).slice(0, 4) : [];
  }
  B._test = { palette: palette, look: look, photoScore: photoScore };

  /* CC.shade returns rgb() or hex depending on version; cards need hex */
  function hexShade(h, a) { var c = rgb(h).map(function (v) { return a < 0 ? v * (1 + a) : v + (255 - v) * a; }); return toHex(c[0], c[1], c[2]); }
  B.hexShade = hexShade;

  function within(p, ms) { return Promise.race([p, new Promise(function (r) { setTimeout(function () { r(null); }, ms); })]); }

  /* Build. onStep(key, found) with key: logo | colors | photos | contact | social */
  B.build = function (host, onStep) {
    var step = function (k, ok) { try { onStep && onStep(k, ok, R); } catch (e) {} }, R = null;
    return B.read(host).then(function (d) {
      R = { host: host, solo: d.solo === true, person: d.person || "", company: d.name || "", tagline: d.tagline || "", covers: [], palette: [], avatar: "", avatarKind: "", logoTile: "", cover: "", coverKind: "", fields: [] };
      var logosP = Promise.all([d.logo_svg && !((d.logos || [])[0] && d.logos[0].s >= 9) /* a stated logo beats an inline drawing */ ? B.svgImage(String(d.logo_svg)) : null].concat((d.logos || []).slice(0, 4).map(B.picture)));
      var coversP = Promise.all((d.covers || []).slice(0, 6).map(B.picture));
      var faceP = d.solo && d.portrait ? B.picture(d.portrait) : Promise.resolve(null);
      return within(logosP, 9500).then(function (imgs) {
        var L = (imgs || []).map(function (im, i) {
          if (!im) return null; var l; try { l = look(im); } catch (e) { return null; }
          if (l.empty || l.max < 40) return null;
          var src = i === 0 ? { s: 7, k: "svg" } : (d.logos[i - 1] || {}); l.img = im; l.s = src.s || 0; l.k = src.k; return l;
        }).filter(Boolean);
        var word = L.filter(function (l) { return l.k !== "icon" && l.max >= 100; }).sort(function (a, b) { return b.s - a.s; })[0];
        /* a square image further down is often a product's or a partner's logo: it must score like the main one */
        var top = L.reduce(function (m, l) { return l.k === "img" ? Math.max(m, l.s) : m; }, 0);
        var square = L.filter(function (l) { return l.ratio > .72 && l.ratio < 1.4 && l.size >= 96 && (l.k !== "img" || l.s >= top - 1); }).sort(function (a, b) { return b.s - a.s; })[0];
        R.palette = palette((word && !word.white ? [word] : []).concat(square ? [square] : [], L.filter(function (l) { return l !== word && l !== square && !l.white; })), d.colors);
        var main = R.palette[0] || "#334155", mark = square || word || L.filter(function (l) { return l.size >= 48; })[0];
        if (mark) { R.logoTile = tile(mark.img, mark, main); }
        R._logo = word || mark || null; R._main = main;
        step("logo", !!mark); step("colors", R.palette.length > 0);
        return Promise.all([within(coversP, 9500), within(faceP, 9500)]);
      }).then(function (r) {
        R.covers = (r[0] || []).map(function (im, i) { var s = 0; try { s = im ? photoScore(im) : 0; } catch (e) {} return { im: im, s: s ? s * 2 - i * .25 : 0 }; })
          .filter(function (o) { return o.s > 0; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 3).map(function (o) { return coverFrom(o.im); });
        var face = r[1], fd = face && dims(face);
        if (face && fd.w >= 160 && fd.h >= 160 && fd.w / fd.h > .5 && fd.w / fd.h < 1.7) {
          var c = canvas(480, 480), k = Math.max(480 / fd.w, 480 / fd.h); c.getContext("2d").drawImage(face, (480 - fd.w * k) / 2, Math.min(0, (480 - fd.h * k) * .2), fd.w * k, fd.h * k);
          R.avatar = out(c, .86); R.avatarKind = "portrait";
        }
        /* Where the logo goes (owner, 2026-12-22): in the photo's place; and as the
           background when the site has no usable photo and belongs to one person. */
        if (R.covers.length) { R.cover = R.covers[0]; R.coverKind = "photo"; }
        else if (R.solo && R._logo) { R.cover = logoCover(R._logo.img, R._logo, R._main); R.coverKind = "logo"; R.covers = [R.cover]; }
        if (!R.avatar && R.logoTile && R.coverKind !== "logo") { R.avatar = R.logoTile; R.avatarKind = "logo"; }
        step("photos", !!R.covers.length);
        var F = function (type, value, label) { if (value) R.fields.push({ type: type, value: String(value).slice(0, 200), label: label || "" }); };
        F("phone", d.phone, d.solo ? "" : "Office"); F("email", d.email); F("website", host); F("address", d.address);
        var soc = d.social && typeof d.social === "object" ? d.social : {}, n = 0;
        step("contact", !!(d.phone || d.email || d.address));
        ["whatsapp", "calendar", "linkedin", "instagram", "facebook", "youtube", "twitter", "tiktok", "pinterest"].forEach(function (k) { if (typeof soc[k] === "string") { F(k, soc[k]); n++; } });
        step("social", n > 0); R.socials = n;
        delete R._logo; delete R._main;
        return R;
      });
    });
  };

  /* Put a build onto a card. Things the person already typed are kept. */
  B.apply = function (card, R, user) {
    if (!card.name && R.person) card.name = R.person;
    if (R.company) card.company = R.company === R.person ? "" : R.company;
    card.tagline = R.tagline || card.tagline || "";
    if (R.avatar) { card.photo = R.avatar; if (R.avatarKind === "logo") card.shape = "rounded"; }
    card.cover = R.cover || "";
    if (R.palette[0]) { card.theme = "custom"; card.customColor = R.palette[0]; card.bg = "custom"; card.bgCustomColor = R.palette[0]; card.saveColor = R.palette[0]; }
    var kept = {}; (card.fields || []).forEach(function (f) { if ((f.value || "").trim()) kept[f.type] = f; });
    var mail = user && B.hostFromEmail(user) === R.host ? user : "";
    card.fields = R.fields.map(function (f) { var k = kept[f.type]; delete kept[f.type]; return k || (f.type === "email" && mail ? { type: "email", value: mail, label: "" } : f); });
    if (mail && !card.fields.some(function (f) { return f.type === "email"; })) card.fields.unshift({ type: "email", value: mail, label: "" });
    Object.keys(kept).forEach(function (k) { card.fields.push(kept[k]); });
    ["phone", "email"].reverse().forEach(function (t) { if (!card.fields.some(function (f) { return f.type === t; })) card.fields.unshift({ type: t, value: "", label: "" }); });
    if (!R.socials) card.fields.push({ type: "linkedin", value: "", label: "" }, { type: "instagram", value: "", label: "" });
    return card;
  };

  /* ---------- the free version of a card ----------
     Exactly the features CC.cardProFeatures counts are taken out, so the result
     always saves without a payment. Exact brand colour -> nearest free colour. */
  var PRESET = { indigo: "#6366F1", violet: "#8B5CF6", teal: "#0EA5E9", rose: "#F43F5E", amber: "#F59E0B", green: "#16A34A", ink: "#0B0A1F" };
  function hue(h) { var c = rgb(h), M = Math.max.apply(0, c), m = Math.min.apply(0, c), d = M - m; if (!d) return -1; var x = M === c[0] ? ((c[1] - c[2]) / d) % 6 : M === c[1] ? (c[2] - c[0]) / d + 2 : (c[0] - c[1]) / d + 4; return (x * 60 + 360) % 360; }
  B.nearest = function (hex) {
    if (!CC.safeColor(hex) || hex.length !== 7) return "indigo";
    if (sat(hex) < .22 || lum(hex) < .05) return "ink";
    var H = hue(hex), best = "indigo", bd = 999;
    Object.keys(PRESET).forEach(function (k) { if (k === "ink") return; var d = Math.abs(hue(PRESET[k]) - H); d = Math.min(d, 360 - d); if (d < bd) { bd = d; best = k; } });
    return best;
  };
  B.toFree = function (card, logoTile) {
    var c = JSON.parse(JSON.stringify(card)), left = CC.FREE_FIELD_LIMIT;
    if (c.theme === "custom") c.theme = B.nearest(c.customColor);
    if (c.bg === "custom") c.bg = B.nearest(c.bgCustomColor);
    if (card.theme === "custom" && c.saveColor && c.saveColor === card.customColor) c.saveColor = "";
    if (c.cover && !c.bg) c.bg = c.theme;
    c.customColor = ""; c.bgCustomColor = ""; c.cover = "";
    if (!c.photo && logoTile) c.photo = logoTile;
    c.iconStyle = ""; if (c.iconColor === "brand") c.iconColor = "original";
    c.brandedQR = false; c.leadForm = false;
    c.fields = (c.fields || []).filter(function (f) { return (f.value || "").trim() && left-- > 0; });
    return c;
  };
})();
