/* CompanyCard - video background tool (app/background.html).
   Draws a 1920x1080 picture on a canvas: a room, the person's own logo, name and
   title on the room's empty wall, and the QR of their card in the opposite corner.
   Everything happens in the browser. The logo is never uploaded: it is kept in this
   browser's storage, per account and per company name, so it is there next time. */
(function () {
  "use strict";
  var W = 1920, H = 1080, BLOCK_W = 476;
  /* The middle of the frame belongs to the person, so the wall block stays inside
     x 90-566 or x 1354-1830. ry: how far the wall turns away from the camera. */
  var ROOMS = [
    { id: "courtyardglass", name: "Courtyard office", side: "l", y: 186 },
    { id: "parisboiserie",  name: "Paris studio",     side: "r", y: 220 },
    { id: "timberstudio",   name: "Timber studio",    side: "r", y: 190, ry: -20 },
    { id: "teakgreen",      name: "Garden office",    side: "r", y: 200 },
    { id: "olivestudio",    name: "Olive studio",     side: "r", y: 180 },
    { id: "partnerlounge",  name: "Partner lounge",   side: "r", y: 180 },
    { id: "vclounge",       name: "Park view lounge", side: "l", y: 200 },
    { id: "archspa",        name: "Arch reception",   side: "l", y: 190, ry: 20 }
  ];
  var PLAIN = {
    ink:   { name: "Ink",   bg: ["#12100C", "#1A1814", "#2A2418"], text: "#F5F2EC", sub: "rgba(245,242,236,.78)", accent: "#C6A15B" },
    gold:  { name: "Gold",  bg: ["#8A6C33", "#C6A15B", "#D9BC82"], text: "#14120E", sub: "rgba(20,18,14,.8)", accent: "#14120E" },
    light: { name: "Light", bg: ["#FDFCF9", "#F5F2EC", "#EAE3D3"], text: "#1A1814", sub: "rgba(26,24,20,.74)", accent: "#C6A15B" }
  };
  var IMG_V = "?v=1";
  var $ = function (id) { return document.getElementById(id); };
  var cv = $("cv"), cards = [], key = "cc_vbg_v1", images = {}, logo = null, job = 0;
  var st = { scene: "courtyardglass", look: "auto", size: 100, qr: true, name: true, logos: {} };

  /* ---------- storage ---------- */
  function load() {
    try {
      var o = JSON.parse(localStorage.getItem(key) || "null");
      if (!o || typeof o !== "object") return;
      if (room(o.scene) || PLAIN[o.scene]) st.scene = o.scene;
      if (["auto", "original", "mono", "plate"].indexOf(o.look) >= 0) st.look = o.look;
      if (o.size >= 60 && o.size <= 120) st.size = +o.size;
      st.qr = o.qr !== false; st.name = o.name !== false;
      if (o.logos && typeof o.logos === "object") st.logos = o.logos;
    } catch (e) { /* storage blocked: the tool still works for this visit */ }
  }
  function save() {
    try { localStorage.setItem(key, JSON.stringify(st)); return true; } catch (e) { return false; }
  }

  function room(id) { return ROOMS.filter(function (r) { return r.id === id; })[0]; }
  function current() { return CC.cleanCard(cards[+($("pick").value || 0)] || cards[0]); }
  function logoKey() { return "k:" + (current().company || "").trim().toLowerCase(); }

  /* ---------- colour ---------- */
  function lin(v) { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }
  function lum(r, g, b) { return .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b); }
  function contrast(a, b) { return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); }
  function hexLum(h) { var n = parseInt(String(h).slice(1, 7), 16); return lum(n >> 16 & 255, n >> 8 & 255, n & 255); }
  /* the card's colour, moved towards white or ink until it shows on the wall */
  function accentOn(hex, wall) {
    var up = wall < .3;
    for (var i = 0; i < 9 && contrast(hexLum(hex), wall) < 3; i++) hex = CC.shade(hex, up ? .16 : -.16);
    return hex;
  }

  /* ---------- the logo file ---------- */
  function canvas(w, h) { var c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
  function crop(c, x, y, w, h) { var o = canvas(w, h); o.getContext("2d").drawImage(c, x, y, w, h, 0, 0, w, h); return o; }

  /* Reads the picture once and prepares what the looks need:
       art    - trimmed artwork as uploaded
       cut    - the same with a plain background removed (null when there is none to remove)
       flat   - that plain background colour, or null
       photo  - an opaque picture with no plain background: shown as it is */
  function analyse(img, isSvg) {
    var iw = img.naturalWidth || 800, ih = img.naturalHeight || 400;
    var k = 1000 / Math.max(iw, ih); if (!isSvg) k = Math.min(1, k);
    var c = canvas(iw * k, ih * k), w = c.width, h = c.height, x = c.getContext("2d", { willReadFrequently: true });
    x.imageSmoothingQuality = "high"; x.drawImage(img, 0, 0, w, h);
    var im = x.getImageData(0, 0, w, h), d = im.data, i, p, clear = 0;
    for (i = 3; i < d.length; i += 4) if (d[i] < 250) clear++;
    var opaque = clear < w * h * .005, flat = null, dist = null;
    if (opaque) {
      var rim = [], step = Math.max(1, Math.floor((w + h) / 200));
      for (i = 0; i < w; i += step) rim.push(i, (h - 1) * w + i);
      for (i = 0; i < h; i += step) rim.push(i * w, i * w + w - 1);
      var med = [0, 1, 2].map(function (ch) { var a = rim.map(function (q) { return d[q * 4 + ch]; }).sort(function (m, n) { return m - n; }); return a[a.length >> 1]; });
      var off = rim.filter(function (q) { return Math.max(Math.abs(d[q * 4] - med[0]), Math.abs(d[q * 4 + 1] - med[1]), Math.abs(d[q * 4 + 2] - med[2])) > 18; }).length;
      if (off < rim.length * .06) flat = med;
    }
    if (opaque && !flat) return { art: c, cut: null, flat: null, photo: true, px: iw };

    var x0 = w, y0 = h, x1 = -1, y1 = -1, on;
    if (flat) dist = new Uint8Array(w * h);
    for (p = 0; p < w * h; p++) {
      i = p * 4;
      if (flat) { dist[p] = Math.max(Math.abs(d[i] - flat[0]), Math.abs(d[i + 1] - flat[1]), Math.abs(d[i + 2] - flat[2])); on = dist[p] > 24; }
      else on = d[i + 3] > 12;
      if (on) { var px = p % w, py = (p - px) / w; if (px < x0) x0 = px; if (px > x1) x1 = px; if (py < y0) y0 = py; if (py > y1) y1 = py; }
    }
    if (x1 < 0) return null; /* an empty picture */
    var bw = x1 - x0 + 1, bh = y1 - y0 + 1, art = crop(c, x0, y0, bw, bh), cut = art;
    if (flat) {
      /* next to the background a pixel is a mix of ink and background: un-mix it,
         so no halo is left; away from it the pixel keeps its own colour */
      for (p = 0; p < w * h; p++) {
        i = p * 4;
        if (dist[p] < 14) { d[i + 3] = 0; continue; }
        var X = p % w, edge = false;
        for (var dy = -2 * w; dy <= 2 * w && !edge; dy += w) for (var dx = -2; dx <= 2; dx++) {
          var q = p + dy + dx;
          if (q >= 0 && q < w * h && X + dx >= 0 && X + dx < w && dist[q] < 14) { edge = true; break; }
        }
        if (!edge) continue;
        var a = 0;
        for (var ch = 0; ch < 3; ch++) { var df = d[i + ch] - flat[ch]; a = Math.max(a, df > 0 ? df / (255 - flat[ch]) : -df / flat[ch] || 0); }
        a = Math.min(1, Math.max(.02, a));
        for (ch = 0; ch < 3; ch++) d[i + ch] = (d[i + ch] - flat[ch] * (1 - a)) / a;
        d[i + 3] = Math.round(a * 255);
      }
      x.putImageData(im, 0, 0); cut = crop(c, x0, y0, bw, bh);
    }
    return { art: art, cut: cut, flat: flat, photo: false, px: isSvg ? 9999 : bw / k };
  }

  /* below this contrast an area is lost on the wall */
  function faint(wall) { return wall < .3 ? 2.2 : 1.7; }
  /* What "Automatic" does on this wall. The artwork is read on a coarse grid and
     split into areas: an area too close to the wall's brightness is lifted to white
     (or ink on a light wall) only when it touches the wall itself - a red leaf inside
     a white badge is fine as it is. If lifting would swallow white detail (letters
     inside a dark badge), the logo goes on a plate instead.
     -> { look: "original" | "plate" | "lift", mask, s, gw, gh } */
  function autoLook(cut, wall) {
    var w = cut.width, h = cut.height, d = cut.getContext("2d").getImageData(0, 0, w, h).data;
    var s = Math.max(1, Math.round(Math.sqrt(w * h / 60000))), gw = Math.ceil(w / s), gh = Math.ceil(h / s), n = gw * gh;
    var at = new Uint32Array(n), id = new Int32Array(n), areas = [null], groups = [], mask = new Uint8Array(n), min = faint(wall), p, i;
    for (p = 0; p < n; p++) { i = at[p] = ((p / gw | 0) * s * w + (p % gw) * s) * 4; id[p] = d[i + 3] < 128 ? 0 : -1; }
    function off(a, b) { return Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]); }
    function rgb(c) { return [d[at[c]], d[at[c] + 1], d[at[c] + 2]]; }
    /* the cell o steps away, or -1 past the edge */
    function step(c, o) { var e = c + o; return e < 0 || e >= n || (o === -1 && c % gw === 0) || (o === 1 && c % gw === gw - 1) ? -1 : e; }
    var SIDES = [-1, 1, -gw, gw];

    /* 1. areas of one connected colour */
    for (p = 0; p < n; p++) if (id[p] === -1) {
      var k = areas.length, list = [p], sum = [0, 0, 0]; id[p] = k;
      for (var q = 0; q < list.length; q++) {
        var c = list[q], v = rgb(c); sum[0] += v[0]; sum[1] += v[1]; sum[2] += v[2];
        var mean = [sum[0] / (q + 1), sum[1] / (q + 1), sum[2] / (q + 1)];
        SIDES.forEach(function (o) { var e = step(c, o); if (e >= 0 && id[e] === -1 && off(v, rgb(e)) < 90 && off(mean, rgb(e)) < 130) { id[e] = k; list.push(e); } });
      }
      areas.push({ list: list, rgb: sum.map(function (x) { return x / list.length; }), open: 0, edge: 0, lifted: 0 });
    }
    /* 2. how much of each area's edge meets the wall; a soft rim a cell or two wide counts as wall */
    areas.forEach(function (a, k) {
      if (a) a.list.forEach(function (c) {
        SIDES.forEach(function (o) {
          var e = step(c, o); if (e >= 0 && id[e] === k) return;
          a.edge++;
          for (var r = 0; r < 3 && e >= 0 && id[e]; r++) { e = step(e, o); if (e >= 0 && id[e] === k) return; }
          if (e < 0 || !id[e]) a.open++;
        });
      });
    });
    /* 3. areas of a like colour are lifted together, so a line of letters never splits */
    areas.forEach(function (a) {
      if (!a || a.open < a.edge * .3) return;
      var g = groups.filter(function (x) { return off(x.rgb, a.rgb) < 80; })[0];
      if (!g) groups.push(g = { rgb: a.rgb, size: 0, low: 0, areas: [] });
      g.areas.push(a); g.size += a.list.length;
      if (contrast(lum(a.rgb[0], a.rgb[1], a.rgb[2]), wall) < min) g.low += a.list.length;
    });
    groups = groups.filter(function (g) { return g.low > g.size / 2; });
    if (!groups.length) return { look: "original" };
    groups.forEach(function (g) { g.areas.forEach(function (a) { a.up = true; a.list.forEach(function (c) { mask[c] = 1; }); }); });
    /* 4. would lifting swallow something that is already that colour? */
    var to = wall < .3 ? 1 : .007, lost = areas.some(function (a) {
      if (!a || a.up || a.list.length < n * .0008 + 3 || contrast(lum(a.rgb[0], a.rgb[1], a.rgb[2]), to) > 1.9) return false;
      var hit = 0;
      a.list.forEach(function (c) { SIDES.forEach(function (o) { var e = c; for (var r = 0; r < 3; r++) { e = step(e, o); if (e < 0 || id[e] === id[c]) return; if (mask[e]) { hit++; return; } } }); });
      return hit > a.edge * .3;
    });
    return lost ? { look: "plate" } : { look: "lift", mask: mask, s: s, gw: gw, gh: gh };
  }
  /* m: the areas to lift (from autoLook), or null for the whole logo in one colour */
  function recolour(cut, wall, m) {
    var o = crop(cut, 0, 0, cut.width, cut.height), x = o.getContext("2d"), im = x.getImageData(0, 0, o.width, o.height), d = im.data, w = o.width;
    var to = wall < .3 ? [255, 255, 255] : [20, 18, 14];
    function near(p) {
      var gx = Math.min(m.gw - 1, Math.round((p % w) / m.s)), gy = Math.min(m.gh - 1, Math.round((p / w | 0) / m.s));
      for (var b = -1; b < 2; b++) for (var a = -1; a < 2; a++) if (gx + a >= 0 && gx + a < m.gw && gy + b >= 0 && gy + b < m.gh && m.mask[(gy + b) * m.gw + gx + a]) return true;
      return false;
    }
    for (var i = 0; i < d.length; i += 4) {
      if (!d[i + 3]) continue;
      var t = 1;
      if (m && !m.mask[Math.min(m.gh - 1, Math.round((i / 4 / w | 0) / m.s)) * m.gw + Math.min(m.gw - 1, Math.round((i / 4 % w) / m.s))]) { t = Math.min(1, Math.max(0, (faint(wall) + .5 - contrast(lum(d[i], d[i + 1], d[i + 2]), wall)) / .5)); if (!t || !near(i / 4)) continue; }
      for (var ch = 0; ch < 3; ch++) d[i + ch] += (to[ch] - d[i + ch]) * t;
    }
    x.putImageData(im, 0, 0); return o;
  }
  /* a logo that is mostly white or very light needs a dark plate behind it */
  function pale(cut) {
    var d = cut.getContext("2d").getImageData(0, 0, cut.width, cut.height).data, n = 0, k = 0;
    for (var i = 0; i < d.length; i += 28) if (d[i + 3] > 200) { n++; if (contrast(lum(d[i], d[i + 1], d[i + 2]), 1) < 1.7) k++; }
    return k > n / 2;
  }
  /* -> { img, plate } ready to draw on a wall of this brightness */
  function dressed(wall) {
    var look = st.look, tag = look + "|" + wall.toFixed(3), plan = null;
    if (logo.tag === tag) return logo.out;
    var out;
    if (logo.photo) out = { img: logo.art, plate: look === "plate" || look === "mono" ? "#ffffff" : null, round: true };
    else {
      if (look === "auto") { plan = autoLook(logo.cut, wall); look = plan.look; }
      if (look === "original") out = { img: logo.cut, plate: null };
      else if (look === "plate") {
        var fill = logo.flat ? "rgb(" + logo.flat.join(",") + ")" : pale(logo.cut) ? "#14161C" : "#ffffff";
        out = { img: logo.flat ? logo.art : logo.cut, plate: fill };
      } else out = { img: recolour(logo.cut, wall, look === "mono" ? null : plan), plate: null };
    }
    logo.tag = tag; logo.out = out; return out;
  }

  /* ---------- drawing ---------- */
  function rr(c, x, y, w, h, r) {
    c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath();
  }
  function shadow(c, k, on) { c.shadowColor = on ? "rgba(0,0,0,.5)" : "transparent"; c.shadowBlur = on ? 9 * k : 0; c.shadowOffsetX = on ? 2 * k : 0; c.shadowOffsetY = on ? 4 * k : 0; }

  /* Text that always fits: shrink a little, then wrap to two lines, then shrink on.
     Returns the lines and the size. */
  function fit(c, text, font, max, min, width) {
    text = String(text).replace(/\s+/g, " ").trim();
    function set(s) { c.font = font.replace("%", s); }
    function ok(t) { return c.measureText(t).width <= width; }
    var s, one = Math.max(min, Math.round(max * .78)), words = text.split(" "), i;
    for (s = max; s >= one; s -= 1) { set(s); if (ok(text)) return { lines: [text], size: s }; }
    if (words.length > 1) for (s = max; s >= min; s -= 1) {
      set(s); var best = null;
      for (i = 1; i < words.length; i++) {
        var a = words.slice(0, i).join(" "), b = words.slice(i).join(" ");
        if (ok(a) && ok(b)) { var wide = Math.max(c.measureText(a).width, c.measureText(b).width); if (!best || wide < best.wide) best = { wide: wide, lines: [a, b] }; }
      }
      if (best) return { lines: best.lines, size: s };
    }
    for (s = one; s >= min; s -= 1) { set(s); if (ok(text)) return { lines: [text], size: s }; }
    set(min); while (text.length > 1 && !ok(text + "\u2026")) text = text.slice(0, -1);
    return { lines: [text + "\u2026"], size: min };
  }
  function write(c, f, font, x, y, lead) {
    c.font = font.replace("%", f.size); c.textBaseline = "alphabetic"; c.textAlign = "left";
    f.lines.forEach(function (t) {
      c.direction = /^[^A-Za-z\u00C0-\u024F]*[\u0590-\u08FF]/.test(t) ? "rtl" : "ltr";
      y += f.size * lead; c.fillText(t, x, y - f.size * (lead - .8));
    });
    return y;
  }

  /* draws the logo with its left edge at x; returns the y under it */
  function drawLogo(c, k, x, y, wall, area, maxW, maxH) {
    var o = dressed(wall), r = o.img.width / o.img.height, pad = o.plate ? 26 : 0;
    maxW -= pad * 2; maxH -= pad * 2;
    /* at 100% the logo leaves room, so the size control works both ways */
    var w = Math.min(Math.sqrt(area * r), maxW * .84, maxH * .84 * r) * st.size / 100, h = w / r;
    c.imageSmoothingEnabled = true; c.imageSmoothingQuality = "high";
    shadow(c, k, true);
    if (o.plate) { c.fillStyle = o.plate; rr(c, x, y, w + pad * 2, h + pad * 2, 16); c.fill(); shadow(c, k, false); }
    else if (o.round) { c.fillStyle = "#fff"; rr(c, x, y, w, h, 14); c.fill(); shadow(c, k, false); rr(c, x, y, w, h, 14); c.save(); c.clip(); }
    /* step the size down in halves: one big reduction leaves jagged edges */
    var src = o.img; while (src.width > w * k * 2) { var half = canvas(src.width / 2, src.height / 2), hx = half.getContext("2d"); hx.imageSmoothingQuality = "high"; hx.drawImage(src, 0, 0, half.width, half.height); src = half; }
    c.drawImage(src, x + pad, y + pad, w, h);
    if (o.round && !o.plate) c.restore();
    shadow(c, k, false);
    logo.drawn = w;
    return y + h + pad * 2;
  }

  /* logo + name + title on the wall, drawn at 2x on its own layer */
  function wallBlock(card, R, x, wall) {
    var k = 2, L = canvas(W * k, H * k), c = L.getContext("2d"), y = R.y;
    c.scale(k, k);
    var top = wall < .3 ? "#ffffff" : "#14120E", sub = wall < .3 ? "rgba(255,255,255,.88)" : "rgba(20,18,14,.82)";
    if (logo) y = drawLogo(c, k, x, y, wall, 44000, BLOCK_W, 270) + 50;
    else if (card.company) {
      shadow(c, k, true); c.fillStyle = top;
      y = write(c, fit(c, card.company, "700 %px Poppins, Arial, sans-serif", 62, 30, BLOCK_W), "700 %px Poppins, Arial, sans-serif", x, y, 1.14) + 40;
    }
    if (st.name) {
      shadow(c, k, true); c.fillStyle = top;
      if (card.name) y = write(c, fit(c, card.name, "600 %px Poppins, Arial, sans-serif", 54, 28, BLOCK_W), "600 %px Poppins, Arial, sans-serif", x, y, 1.18) + 8;
      c.fillStyle = sub;
      if (card.title) y = write(c, fit(c, card.title, "500 %px Inter, Arial, sans-serif", 33, 24, BLOCK_W), "500 %px Inter, Arial, sans-serif", x, y, 1.3);
      shadow(c, k, false);
      if (card.name || card.title) { c.fillStyle = accentOn(CC.themeOf(card).solid, wall); rr(c, x, y + 24, 72, 6, 3); c.fill(); }
    }
    return L;
  }
  /* lays the layer on a wall that turns by `deg`: one column at a time */
  function onWall(ctx, L, x, deg) {
    if (!deg) { ctx.drawImage(L, 0, 0, W, H); return; }
    var P = 1500, a = deg * Math.PI / 180, cos = Math.cos(a), sin = Math.sin(a), cx = x + BLOCK_W / 2, cy = H / 2;
    function u(X) { return X * P / (P * cos - X * sin); }
    for (var X = -300; X < 300; X++) {
      var s = u(X), e = u(X + 1), f = P / (P + s * sin), sx = (cx + s) * 2, sw = (e - s) * 2;
      if (sx < 0 || sx + sw > L.width) continue;
      ctx.drawImage(L, sx, 0, sw, L.height, cx + X, cy - cy * f, 1, H * f);
    }
  }

  function qrCode(card) {
    try { return new QRCode(document.createElement("div"), { text: CC.shareUrl(card, true), width: 64, height: 64, correctLevel: QRCode.CorrectLevel.M })._oQRCode; } catch (e) { return null; }
  }
  /* whole pixels per module: a resized QR has soft edges and scans worse */
  function drawQR(ctx, qr, left, y, m) {
    var n = qr.getModuleCount(), cell = Math.max(3, Math.floor(244 / n)), size = n * cell, pad = Math.max(24, cell * 4), w = size + pad * 2, h = w + 26, x = left ? m : W - w - m;
    ctx.save(); ctx.shadowColor = "rgba(0,0,0,.28)"; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
    ctx.fillStyle = "#ffffff"; if (y === null) y = H - h - m; rr(ctx, x, y, w, h, 24); ctx.fill(); ctx.restore();
    ctx.fillStyle = "#0B0A1F";
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (qr.isDark(r, c)) ctx.fillRect(x + pad + c * cell, y + pad + r * cell, cell, cell);
    ctx.font = "600 24px Inter, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "alphabetic"; ctx.direction = "ltr";
    ctx.fillText("Scan my card", x + w / 2, y + h - 22); ctx.textAlign = "left";
  }

  function symbol(ctx, x, y, s, color) {
    /* CompanyCard mark: rounded card + two interlocking C arcs */
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = color; ctx.lineCap = "round";
    ctx.lineWidth = 2; rr(ctx, 9, 18, 74, 48, 9); ctx.stroke();
    ctx.globalAlpha *= .4; ctx.beginPath(); ctx.arc(50, 36, 13, Math.PI * .32, Math.PI * 1.68, false); ctx.stroke();
    ctx.globalAlpha /= .4; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(36, 46, 13, Math.PI * .32, Math.PI * 1.68, false); ctx.stroke();
    ctx.restore();
  }
  function drawPlain(ctx, S, card) {
    var g = ctx.createLinearGradient(0, 0, W, H);
    g.addColorStop(0, S.bg[0]); g.addColorStop(.55, S.bg[1]); g.addColorStop(1, S.bg[2]);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    if (logo) {
      var p = ctx.getImageData(300, 130, 1, 1).data;
      drawLogo(ctx, 1, 90, 76, lum(p[0], p[1], p[2]), 40000, 560, 220);
    } else {
      ctx.save(); ctx.globalAlpha = .10; symbol(ctx, W - 560, -60, 6, S.accent); ctx.restore();
      symbol(ctx, 70, 46, 1.05, S.accent);
      ctx.fillStyle = S.text; ctx.font = "500 34px Marcellus, Georgia, serif"; ctx.textBaseline = "middle"; ctx.textAlign = "left";
      ctx.fillText("CompanyCard", 175, 90);
    }
    if (!st.name) return;
    var nf = "700 %px Poppins, Arial, sans-serif", sf = "500 %px Inter, Arial, sans-serif";
    var n = fit(ctx, card.name || " ", nf, 76, 40, 1250), t = fit(ctx, [card.title, card.company].filter(Boolean).join("  \u00B7  ") || " ", sf, 40, 28, 1250);
    var hh = n.lines.length * n.size * 1.14 + t.lines.length * t.size * 1.3 + 10, y = H - 96 - hh;
    ctx.fillStyle = S.accent; ctx.fillRect(80, y + 4, 7, hh - 8);
    ctx.fillStyle = S.text; y = write(ctx, n, nf, 120, y, 1.14) + 10;
    ctx.fillStyle = S.sub; write(ctx, t, sf, 122, y, 1.3);
  }

  function image(id) {
    if (!images[id]) images[id] = new Promise(function (ok, no) {
      var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { delete images[id]; no(); }; i.src = "rooms/" + id + ".webp" + IMG_V;
    });
    return images[id];
  }
  function wallLum(ctx, x, y) {
    var d = ctx.getImageData(x, y, BLOCK_W, 420).data, r = 0, g = 0, b = 0, n = 0;
    for (var i = 0; i < d.length; i += 4 * 97) { r += d[i]; g += d[i + 1]; b += d[i + 2]; n++; }
    return lum(r / n, g / n, b / n);
  }

  function say(id, t) { var e = $(id); e.textContent = t || ""; e.hidden = !t; }
  function draw() {
    var me = ++job, R = room(st.scene), slow = setTimeout(function () { if (me === job) cv.classList.add("busy"); }, 150);
    $("dl").disabled = true;
    return (R ? image(R.id) : Promise.resolve(null)).then(function (img) {
      clearTimeout(slow); if (me !== job) return;
      var ctx = cv.getContext("2d", { willReadFrequently: true }), card = current(), qr = st.qr ? qrCode(card) : null;
      /* a card with no public page yet has its whole content in the link: far too
         dense to scan off a call, so it is left out and the note says why */
      if (qr && qr.getModuleCount() > 57) qr = null;
      ctx.setTransform(1, 0, 0, 1, 0, 0); shadow(ctx, 1, false);
      if (R) {
        var x = R.side === "l" ? 90 : W - 90 - BLOCK_W;
        ctx.imageSmoothingQuality = "high"; ctx.drawImage(img, 0, 0, W, H);
        onWall(ctx, wallBlock(card, R, x, wallLum(ctx, x, R.y)), x, R.ry);
        if (qr) drawQR(ctx, qr, R.side === "r", 70, 70);
      } else {
        drawPlain(ctx, PLAIN[st.scene], card);
        if (qr) drawQR(ctx, qr, false, null, 70);
      }
      cv.classList.remove("busy"); $("dl").disabled = false; say("err", "");
      say("qrnote", st.qr && !qr ? "This card has no public link yet, so its QR code would be too dense to scan on a call. Open the card, save it, and come back." : "");
      say("logonote", logo && logo.px < logo.drawn * .85 ? "This logo file is small, so it may look soft. A larger PNG or an SVG looks sharper." : "");
    }, function () {
      clearTimeout(slow); if (me !== job) return;
      cv.classList.remove("busy"); say("err", "This room did not load. Check your connection and choose it again.");
    });
  }

  /* ---------- the page ---------- */
  function paint() {
    [].forEach.call(document.querySelectorAll("[data-scene]"), function (b) { b.setAttribute("aria-pressed", String(b.dataset.scene === st.scene)); });
    [].forEach.call(document.querySelectorAll("[data-look]"), function (b) { b.setAttribute("aria-pressed", String(b.dataset.look === st.look)); });
    $("showqr").checked = st.qr; $("showname").checked = st.name; $("size").value = st.size;
    $("haslogo").hidden = !logo; $("nologo").hidden = !!logo;
    if (logo) { var t = $("lgthumb"), c = t.getContext("2d"), a = logo.art, m = Math.min(t.width / a.width, t.height / a.height, 1.5) * .84; c.clearRect(0, 0, t.width, t.height); c.imageSmoothingQuality = "high"; c.drawImage(a, (t.width - a.width * m) / 2, (t.height - a.height * m) / 2, a.width * m, a.height * m); t.classList.toggle("dark", !logo.photo && !logo.flat && pale(logo.cut)); }
  }
  function update() { save(); paint(); return draw(); }

  function readImage(url, isSvg) {
    return new Promise(function (ok, no) {
      var i = new Image(); i.onload = function () { try { var a = analyse(i, isSvg); a ? ok(a) : no("This picture is empty. Choose another file."); } catch (e) { no("This file could not be read. Try a PNG, JPG or SVG."); } };
      i.onerror = function () { no("This file could not be read. Try a PNG, JPG or SVG."); }; i.src = url;
    });
  }
  function takeFile(f) {
    if (!f) return;
    say("logoerr", "");
    var svg = f.type === "image/svg+xml" || /\.svg$/i.test(f.name);
    if (!svg && !/^image\/(png|jpe?g|webp)$/.test(f.type)) { say("logoerr", "Choose a PNG, JPG, WebP or SVG file."); return; }
    if (f.size > 12e6) { say("logoerr", "This file is over 12 MB. Choose a smaller one."); return; }
    var url = URL.createObjectURL(svg && !f.type ? new Blob([f], { type: "image/svg+xml" }) : f);
    readImage(url, svg).then(function (a) {
      URL.revokeObjectURL(url);
      logo = a; st.look = "auto"; st.size = 100;
      st.logos[logoKey()] = { src: a.photo || a.flat ? padded(a).toDataURL(a.photo ? "image/jpeg" : "image/png", .92) : a.art.toDataURL("image/png"), px: Math.round(a.px) };
      paint(); draw();
      if (!save()) say("logoerr", "Your logo is ready, but this browser has no room to remember it. Add it again next time.");
    }, function (m) { URL.revokeObjectURL(url); say("logoerr", m); });
  }
  /* a logo with a plain background is stored with a rim of it, so it reads the same way next time */
  function padded(a) {
    if (!a.flat) return a.art;
    var c = canvas(a.art.width + 16, a.art.height + 16), x = c.getContext("2d");
    x.fillStyle = "rgb(" + a.flat.join(",") + ")"; x.fillRect(0, 0, c.width, c.height); x.drawImage(a.art, 8, 8); return c;
  }
  function loadLogo() {
    var s = st.logos[logoKey()], src = s && CC.safeImg(s.src); logo = null;
    if (!src) return Promise.resolve();
    return readImage(src, false).then(function (a) { a.px = s.px || a.px; logo = a; }, function () {});
  }

  function build() {
    $("rooms").innerHTML = ROOMS.map(function (r) {
      return '<button type="button" class="scene" data-scene="' + r.id + '" aria-pressed="false"><img src="rooms/thumb-' + r.id + ".webp" + IMG_V + '" alt="" width="320" height="180"><span>' + r.name + "</span></button>";
    }).join("");
    $("plain").innerHTML = Object.keys(PLAIN).map(function (k) {
      return '<button type="button" class="scene" data-scene="' + k + '" aria-pressed="false"><i style="background:linear-gradient(120deg,' + PLAIN[k].bg.join(",") + ')"></i><span>' + PLAIN[k].name + "</span></button>";
    }).join("");
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("[data-scene],[data-look]"); if (!b) return;
      if (b.dataset.scene) st.scene = b.dataset.scene; else st.look = b.dataset.look;
      update();
    });
    $("showqr").addEventListener("change", function () { st.qr = this.checked; update(); });
    $("showname").addEventListener("change", function () { st.name = this.checked; update(); });
    $("size").addEventListener("input", function () { st.size = +this.value; draw(); });
    $("size").addEventListener("change", save);
    $("logofile").addEventListener("change", function () { takeFile(this.files[0]); this.value = ""; });
    [].forEach.call(document.querySelectorAll(".addlogo"), function (b) { b.addEventListener("click", function () { $("logofile").click(); }); });
    $("rmlogo").addEventListener("click", function () { delete st.logos[logoKey()]; logo = null; say("logoerr", ""); update(); $("addfirst").focus(); });
    var box = $("logobox");
    ["dragover", "dragleave", "drop"].forEach(function (t) { box.addEventListener(t, function (e) { e.preventDefault(); box.classList.toggle("over", t === "dragover"); if (t === "drop") takeFile(e.dataTransfer.files[0]); }); });
    $("dl").addEventListener("click", function () {
      cv.toBlob(function (b) {
        if (!b) { say("err", "The picture could not be saved. Try again."); return; }
        var a = document.createElement("a"), url = URL.createObjectURL(b);
        a.download = ((current().name || "").replace(/[\\\/:*?"<>|\s]+/g, "-").replace(/^-+|-+$/g, "") || "companycard") + "-video-background.png";
        a.href = url; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      }, "image/png");
    });
  }

  function boot() {
    if (!cards.length) { $("nocard").style.display = "block"; return; }
    $("tool").style.display = "block";
    cards.forEach(function (c, i) { var o = document.createElement("option"); o.value = i; o.textContent = c.name || ("Card " + (i + 1)); $("pick").appendChild(o); });
    $("pickwrap").hidden = cards.length < 2;
    $("pick").addEventListener("change", function () { loadLogo().then(function () { paint(); draw(); }); });
    load(); build();
    var fonts = document.fonts ? Promise.all(["700 54px Poppins", "600 54px Poppins", "500 33px Inter", "600 24px Inter", "500 34px Marcellus"].map(function (f) { return document.fonts.load(f); })).catch(function () {}) : Promise.resolve();
    loadLogo().then(function () { paint(); draw(); return fonts; }).then(draw);
    var p = $("rooms").querySelector('[aria-pressed="true"]');
    if (p && $("rooms").scrollWidth > $("rooms").clientWidth) $("rooms").scrollLeft = p.offsetLeft - 20;
  }

  /* the session decides the QR address (the public /c/ page), so wait for it; the
     cards arrive from the account a moment after the page opens */
  Promise.resolve(window.CC_GUARD).then(function (p) {
    if (window.CCAuth && CCAuth.mode !== "demo" && !p) return; /* on the way to sign in */
    if (p && p.id) key += ":" + p.id;
    var tries = 0;
    (function look() {
      cards = CC.all();
      if (cards.length || ++tries > 7) return boot();
      setTimeout(look, 500);
    })();
  });
})();
