// cc-brand/extract.ts — reads a business website's HTML into the facts a card needs. Pure functions, no network.
// One linear pass over the markup (indexOf, bounded tag length): no regex ever runs across the whole document, so a hostile
// page cannot buy CPU time. Only what the site itself states is returned; nothing is guessed (owner rule: no invented links).
import { regDomain } from "./net.ts";

export interface Pic { src: string; score: number; kind: string }
export interface Facts {
  name: string | null;
  tagline: string | null;
  colors: string[];
  logos: Pic[];
  covers: Pic[];
  portrait: string | null;
  person: string | null;
  solo: boolean;
  phone: string | null;
  email: string | null;
  address: string | null;
  social: Record<string, string>;
  contactPage: string | null;
  logoSvg: string | null; // an inline <svg> logo inside the home link; the client only ever draws it through <img>
}

const MAX_TEXT = 1_500_000, MAX_TAG = 8000, MAX_TAGS = 60_000;

const ENT: Record<string, string> = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", ndash: "-", mdash: "-", rsquo: "'", lsquo: "'", ldquo: '"', rdquo: '"', middot: "·", bull: "•", copy: "", reg: "", trade: "", hellip: "..." };
export function clean(s: unknown, max: number): string {
  if (typeof s !== "string" && typeof s !== "number") return ""; // JSON-LD puts objects where text belongs
  return String(s).slice(0, max * 8)
    .replace(/&(#x[0-9a-f]{1,6}|#\d{1,7}|[a-z]{2,8});/gi, (m, e: string) => {
      if (e[0] === "#") { const n = /^#x/i.test(e) ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); return n > 31 && n < 0x110000 && !(n >= 0xd800 && n <= 0xdfff) ? String.fromCodePoint(n) : " "; }
      return Object.prototype.hasOwnProperty.call(ENT, e.toLowerCase()) ? ENT[e.toLowerCase()] : m;
    })
    // control, bidi-override and zero-width characters never reach a card
    .replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]/g, " ")
    .replace(/[<>]/g, " ").replace(/\s+/g, " ").trim().slice(0, max).trim();
}

function attrs(body: string): Record<string, string> {
  const out: Record<string, string> = Object.create(null);
  const re = /([^\s"'<>\/=]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>`]+)))?/g;
  let m: RegExpExecArray | null, n = 0;
  while ((m = re.exec(body)) && n++ < 80) { const k = m[1].toLowerCase(); if (!(k in out)) out[k] = (m[2] ?? m[3] ?? m[4] ?? "").trim(); }
  return out;
}

export function abs(u: string | undefined | null, base: URL): string | null {
  if (!u) return null;
  const t = u.replace(/&amp;/gi, "&").trim();
  if (!t || t.length > 1500 || /^(data|javascript|blob|about):/i.test(t)) return null;
  try {
    const r = new URL(t, base);
    if (r.protocol !== "https:" && r.protocol !== "http:") return null;
    r.protocol = "https:"; r.hash = "";
    return r.username || r.password ? null : r.href;
  } catch { return null; }
}

/** The largest candidate of a srcset, with its width when stated. */
function biggest(set: string): { src: string; w: number } | null {
  let best: { src: string; w: number } | null = null;
  for (const part of set.slice(0, 6000).split(/,\s+/).slice(0, 30)) {
    const [src, d] = part.trim().split(/\s+/);
    if (!src) continue;
    const w = /^\d+w$/.test(d || "") ? parseInt(d, 10) : 0;
    if (!best || (w > best.w && w <= 2600)) best = { src, w };
  }
  return best;
}

const hex = (s: string): string | null => {
  const t = s.trim();
  let m = /^#([0-9a-f]{6})$/i.exec(t); if (m) return "#" + m[1].toUpperCase();
  m = /^#([0-9a-f])([0-9a-f])([0-9a-f])$/i.exec(t); if (m) return ("#" + m[1] + m[1] + m[2] + m[2] + m[3] + m[3]).toUpperCase();
  const r = /^rgba?\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})/i.exec(t);
  return r ? "#" + [r[1], r[2], r[3]].map((x) => Math.min(255, +x).toString(16).padStart(2, "0")).join("").toUpperCase() : null;
};

// accounts of site builders, themes and platforms that sit in template footers — never the customer's
const NOT_THEIRS = new Set(["wix", "wixcom", "squarespace", "wordpress", "wordpressdotcom", "shopify", "godaddy", "elementor", "elemntor", "webflow", "weebly", "duda", "duda.co", "envato", "themeforest", "facebook", "instagram", "twitter", "x", "youtube", "linkedin", "tiktok", "pinterest", "google", "home", "share", "sharer", "sharer.php", "intent", "login", "signup", "search", "hashtag", "explore", "about", "privacy", "policies", "help", "tr", "plugins", "dialog", "watch", "embed", "results", "feed", "p", "reel", "reels", "stories", "pin", "i", "username", "yourusername", "yourpage", "your-page", "example", "#"]);

/** A profile link → [field type, value for the card] or null. The value is always rebuilt from vetted parts. */
export function socialOf(u: string): [string, string] | null {
  let r: URL; try { r = new URL(u); } catch { return null; }
  const h = r.hostname.toLowerCase().replace(/^(www|m|mobile|web|[a-z]{2})\./, "");
  const seg = r.pathname.split("/").filter(Boolean).map((s) => { try { return decodeURIComponent(s); } catch { return s; } });
  const ok = (s: string | undefined, re = /^[\p{L}\p{N}_.\-]{2,100}$/u) => !!s && re.test(s) && !NOT_THEIRS.has(s.toLowerCase());
  const a = seg[0], b = seg[1];
  if (h === "linkedin.com" && /^(company|in|school|showcase)$/.test(a || "") && ok(b)) return ["linkedin", a + "/" + b];
  if (h === "instagram.com" && ok(a, /^[A-Za-z0-9_.]{2,30}$/)) return ["instagram", "@" + a];
  if ((h === "twitter.com" || h === "x.com") && ok(a, /^[A-Za-z0-9_]{2,15}$/)) return ["twitter", "@" + a];
  if (h === "tiktok.com" && /^@/.test(a || "") && ok(a.slice(1))) return ["tiktok", a];
  if (h === "youtube.com" && /^@/.test(a || "") && ok(a.slice(1))) return ["youtube", "youtube.com/" + a];
  if (h === "youtube.com" && /^(channel|c|user)$/.test(a || "") && ok(b)) return ["youtube", "youtube.com/" + a + "/" + b];
  if (h === "pinterest.com" && ok(a)) return ["pinterest", "pinterest.com/" + a];
  if (h === "facebook.com" || h === "fb.com") {
    if (a === "profile.php") { const id = r.searchParams.get("id") || ""; return /^\d{5,20}$/.test(id) ? ["facebook", "facebook.com/profile.php?id=" + id] : null; }
    if ((a === "pages" || a === "p") && ok(b)) return ["facebook", "facebook.com/" + [a, b, seg[2]].filter((s) => s && /^[\p{L}\p{N}_.\-]{1,100}$/u.test(s)).join("/")];
    if (ok(a)) return ["facebook", "facebook.com/" + a];
  }
  if (h === "wa.me" && /^\d{7,15}$/.test(a || "")) return ["whatsapp", "+" + a];
  if ((h === "whatsapp.com" || h === "api.whatsapp.com") && a === "send") { const p = (r.searchParams.get("phone") || "").replace(/\D/g, ""); return p.length >= 7 && p.length <= 15 ? ["whatsapp", "+" + p] : null; }
  if (h === "calendly.com" && ok(a)) return ["calendar", "calendly.com/" + a + (ok(b) ? "/" + b : "")];
  return null;
}

export function phoneOf(raw: string): string | null {
  let s = raw; try { s = decodeURIComponent(raw); } catch { /* as is */ }
  s = clean(s, 40).replace(/^(tel:|\/\/)+/i, "").split(/[;,x]/i)[0].trim();
  if (!/^\+?[\d\s().\-\/]+$/.test(s)) return null;
  const d = s.replace(/\D/g, "");
  if (d.length < 7 || d.length > 15 || /^(\d)\1+$/.test(d) || /^(1?234567|0?123456)/.test(d)) return null;
  // a bare run of ten North American digits is unreadable on a card
  if (/^\+?1?\d{10}$/.test(s) && (d.length === 10 || (d.length === 11 && d[0] === "1")) && !/^0/.test(d)) { const t = d.slice(-10); return (d.length === 11 ? "+1 " : "") + "(" + t.slice(0, 3) + ") " + t.slice(3, 6) + "-" + t.slice(6); }
  return s;
}

/** The first whole sentence, or null: a tagline cut in the middle is worse than none. */
export function firstSentence(s: string): string | null {
  const t = clean(s, 400);
  if (t.length < 12) return null;
  const m = /^(.{12,125}?[\p{L}\p{N})]{3}[.!?])(\s|$)/u.exec(t); // three letters before the stop: "S. Horowitz" and "Dr. Lee" are not sentence ends
  return m ? m[1] : t.length <= 110 && !/(\.\.\.|…)$/.test(t) ? t : null;
}
/** The descriptive part of a page title: "Acme | Family dentist in Austin" → "Family dentist in Austin". */
export function titleLine(title: string | null, name: string): string | null {
  const flat = (x: string) => x.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ""), n = flat(name);
  const seg = clean(title, 200).split(/\s*[|–—•·]\s*|\s-\s|:\s/).filter((x) => x.length >= 14 && x.length <= 90 && x.split(" ").length >= 3 && !/^(home|welcome)\b|\.\.\.$/i.test(x) && !(n && flat(x).includes(n)));
  return seg[0] || null;
}

export function nameFrom(site: string | null, org: string | null, title: string | null, host: string): string {
  const root = regDomain(host).split(".")[0].replace(/^xn--.*/, "");
  const flat = (s: string) => s.toLowerCase().normalize("NFKD").replace(/[^\p{L}\p{N}]/gu, "");
  const generic = /^(home|homepage|welcome|index|website|my site|my website|untitled|main|start)$/i;
  for (const c of [org, site]) { const v = c && clean(c, 60).split(/\s[|–—]\s|\s-\s/)[0].trim(); if (v && v.length > 1 && !generic.test(v) && !/^(www\.|https?:)/i.test(v) && !/\.(com|net|org|co)$/i.test(v)) return v; }
  if (title) {
    const seg = clean(title, 200).split(/\s*[|–—•·:]\s*|\s-\s/).map((x) => x.trim()).filter((x) => x.length > 1 && x.length <= 50 && !generic.test(x) && !/^(www\.|https?)|^\S+\.(com|net|org|co|io)$/i.test(x));
    const hit = seg.find((x) => root && (flat(x).includes(flat(root)) || (flat(x).length > 3 && flat(root).includes(flat(x)))));
    if (hit) return hit;
  }
  return root ? root.split("-").map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join(" ") : host;
}

function addressOf(a: unknown): string | null {
  if (typeof a === "string") { const s = clean(a, 140); return s.length > 7 ? s : null; }
  if (Array.isArray(a)) return a.length ? addressOf(a[0]) : null;
  if (!a || typeof a !== "object") return null;
  const o = a as Record<string, unknown>, t = (k: string) => (typeof o[k] === "string" || typeof o[k] === "number" ? clean(o[k], 80) : "");
  if (!t("streetAddress")) return null;
  const tail = [t("addressRegion"), t("postalCode")].filter(Boolean).join(" ");
  return [t("streetAddress"), t("addressLocality"), tail].filter(Boolean).join(", ").slice(0, 140) || null;
}

const BAD_PIC = /sprite|placeholder|pixel|spacer|blank|badge|award|client|partner|trusted|payment|flag|rating|stars?[-_.]|qr[-_]?code|loading|loader|arrow|captcha|map[-_.]|emoji/;
const FACE = /head-?shot|portrait|profile-?(photo|pic|image)|about-?me|my-?photo/;

export function extract(htmlIn: string, base: URL): Facts {
  const html = htmlIn.slice(0, MAX_TEXT).replace(/\u0130/g, "I"), lower = html.toLowerCase();
  const logos = new Map<string, Pic>(), covers = new Map<string, Pic>();
  const add = (m: Map<string, Pic>, src: string | null, score: number, kind: string) => { if (!src || m.size > 200) return; if (m === covers && (BAD_PIC.test(src.toLowerCase()) || /logo|favicon/i.test(src))) return; const c = m.get(src); if (!c || c.score < score) m.set(src, { src, score, kind }); };
  const social: Record<string, string> = {}, colors: string[] = [], people: string[] = [];
  let title: string | null = null, site: string | null = null, org: string | null = null, desc = "", phone: string | null = null, phoneLd: string | null = null, email: string | null = null, address: string | null = null, contactPage: string | null = null, portrait: string | null = null, logoSvg: string | null = null;
  const own = regDomain(base.hostname);
  const takeSocial = (u: string | null) => { const s = u && socialOf(u); if (s && !social[s[0]]) social[s[0]] = s[1]; };

  const ld = (txt: string) => {
    let j: unknown; try { j = JSON.parse(txt.trim()); } catch { return; }
    let n = 0;
    const walk = (x: unknown, d: number, key: string) => {
      if (!x || typeof x !== "object" || d > 6 || n++ > 400) return;
      if (Array.isArray(x)) { for (const y of x.slice(0, 60)) walk(y, d + 1, key); return; }
      const o = x as Record<string, unknown>, t = ([] as unknown[]).concat(o["@type"] ?? "").join(" ");
      const img = (v: unknown): string | null => typeof v === "string" ? abs(v, base) : Array.isArray(v) ? img(v[0]) : v && typeof v === "object" ? ((u) => typeof u === "string" ? abs(u, base) : null)((v as Record<string, unknown>).url || (v as Record<string, unknown>).contentUrl) : null;
      if (/^Person$/.test(t) && !/author|creator|review|editor|contributor/i.test(key)) {
        const nm = clean(o.name, 60); if (nm && /^\S+(\s\S+){1,3}$/.test(nm)) people.push(nm);
        portrait = portrait || img(o.image);
      } else if (o.logo || o.telephone || /Organization|Corporation|Brand$|LocalBusiness|Store|Company|Agent|Service$|Attorney|Dentist|Physician|Restaurant|Agency|Salon|Contractor|Plumber|Electrician/i.test(t)) {
        if (!/review|author|publisher|memberOf|provider|subOrganization|parentOrganization|sponsor/i.test(key) || !org) org = org || clean(o.name, 60) || null;
        add(logos, img(o.logo), 10, "jsonld");
        if (typeof o.telephone === "string") phoneLd = phoneLd || phoneOf(o.telephone);
        address = address || addressOf(o.address);
        for (const s of ([] as unknown[]).concat(o.sameAs ?? []).slice(0, 30)) if (typeof s === "string") takeSocial(abs(s, base));
      }
      if (/WebSite/i.test(t)) site = site || clean(o.name, 60) || null;
      for (const k of Object.keys(o).slice(0, 80)) if (typeof o[k] === "object") walk(o[k], d + 1, k);
    };
    try { walk(j, 0, ""); } catch { /* odd JSON-LD: the rest of the page still counts */ }
  };

  // a closing tag that is missing once is missing for the rest of the page: never search for it again (each search is O(page))
  const gone: Record<string, boolean> = {};
  const closing = (t: string, from: number): number => { if (gone[t]) return -1; const c = lower.indexOf("</" + t, from); if (c < 0) gone[t] = true; return c; };
  const started = Date.now();
  let words = ""; // visible text, gathered in the same pass
  let head = 0, nav = 0, pos = 0, tags = 0, nImg = 0, homeLink = 0;
  while (tags++ < MAX_TAGS) {
    if ((tags & 255) === 0 && Date.now() - started > 700) break; // a hard budget: what was read so far is used
    const i = lower.indexOf("<", pos); if (i < 0) break;
    if (i > pos && words.length < 60_000) words += " " + html.slice(pos, Math.min(i, pos + 4000));
    if (lower.startsWith("<!--", i)) { const e = lower.indexOf("-->", i + 4); if (e < 0) break; pos = e + 3; continue; }
    const window = lower.slice(i, i + MAX_TAG); let e = window.indexOf(">");
    if (e < 0) { pos = i + 1; continue; }
    e += i; pos = e + 1;
    const nm = /^<(\/?)([a-z][a-z0-9]*)/.exec(lower.slice(i, i + 24)); if (!nm) continue;
    const tag = nm[2];
    if (nm[1]) { if (tag === "header") head = Math.max(0, head - 1); else if (tag === "nav") nav = Math.max(0, nav - 1); else if (tag === "a") homeLink = 0; continue; }
    if (tag === "script" || tag === "style" || tag === "title" || tag === "address") {
      const c = closing(tag, e); if (c < 0) { if (tag === "script" || tag === "style") break; continue; }
      const inner = html.slice(e + 1, Math.min(c, e + 1 + 300_000));
      if (tag === "title") title = title || clean(inner, 200);
      else if (tag === "address") { const t = clean(inner.slice(0, 1200).replace(/<[^<>]{0,400}>/g, " , ").replace(/(\s*,\s*)+/g, ", ").replace(/^[,\s]+|[,\s]+$/g, ""), 140); if (!address && /\d/.test(t) && t.length > 10 && t.length < 120 && !/@|\d{3}[-.)\s]+\d{3}[-.\s]+\d{4}/.test(t)) address = t; }
      else if (tag === "script" && /ld\+json/.test(lower.slice(i, e))) ld(inner);
      if (tag !== "address") pos = c + 2;
      continue;
    }
    if (tag === "header") { head++; continue; }
    if (tag === "nav") { nav++; continue; }
    if (tag === "svg") {
      const c = closing("svg", e); if (c < 0) continue;
      const svg = html.slice(i, c) + "</svg>";
      if (!logoSvg && homeLink && !/search|menu|hamburger|close|cart|arrow|chevron|user|login/i.test(svg.slice(0, 300)) && svg.length > 300 && svg.length < 60_000 && !/<use\b|<image\b|<script|<foreignobject/i.test(svg)) logoSvg = svg;
      pos = c + 6; continue;
    }
    if (!/^(meta|link|img|source|a|div|section|figure|span|video)$/.test(tag)) continue;
    const a = attrs(html.slice(i + 1 + tag.length, e));
    if (tag === "meta") {
      const k = (a.property || a.name || a.itemprop || "").toLowerCase(), c = a.content;
      if (!c) continue;
      if (k === "theme-color" || k === "msapplication-tilecolor") { const h = hex(c); if (h && !colors.includes(h) && colors.length < 3) colors.push(h); }
      else if (k === "og:site_name" || k === "application-name") site = site || clean(c, 60);
      else if (k === "description" || (k === "og:description" && !desc)) desc = c;
      else if (k === "og:title") title = title || clean(c, 200);
      else if (k === "og:logo") add(logos, abs(c, base), 9, "og:logo");
      else if (/^(og:image|og:image:url|og:image:secure_url|twitter:image)$/.test(k)) { if (/logo|icon/i.test(c)) add(logos, abs(c, base), 4, "og:image"); else add(covers, abs(c, base), 4, "og"); }
      continue;
    }
    if (tag === "link") {
      const rel = (a.rel || "").toLowerCase(), href = abs(a.href, base);
      if (!href) continue;
      const size = Math.max(0, ...(a.sizes || "").split(/\s+/).map((s) => parseInt(s, 10) || 0));
      if (rel.includes("apple-touch-icon")) add(logos, href, 6, "icon");
      else if (/(^|\s)icon(\s|$)/.test(rel)) add(logos, href, /\.svg(\?|$)/i.test(href) ? 5 : size >= 120 ? 5 : 2, "icon");
      else if (rel === "preload" && (a.as || "") === "image") add(covers, a.imagesrcset ? abs(biggest(a.imagesrcset)?.src, base) : href, 7, "preload");
      continue;
    }
    if (tag === "a") {
      const href = (a.href || "").trim();
      if (/^tel:/i.test(href)) phone = phone || phoneOf(href);
      else if (/^mailto:/i.test(href)) { let m = clean(href.slice(7).split("?")[0], 80).toLowerCase(); try { m = decodeURIComponent(m); } catch { /* as is */ } if (!email && /^[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]{2,}$/.test(m) && regDomain(m.split("@")[1]) === own) email = m; }
      else {
        const u = abs(href, base); if (!u) continue;
        const p = new URL(u); homeLink = !href.startsWith("#") && regDomain(p.hostname) === own && p.pathname.length <= 1 ? 1 : 0;
        takeSocial(u);
        if (!contactPage && regDomain(p.hostname) === own && /contact|kontakt|get-in-touch|find-us/.test(p.pathname.toLowerCase()) && p.pathname.length < 80) { p.search = ""; contactPage = p.href; }
      }
      continue;
    }
    // pictures: <img>, <source srcset>, inline background-image
    const bg = a.style && /background(?:-image)?\s*:[^;]{0,200}url\(\s*(?:&quot;|["'])?([^"')&]+(?:&amp;[^"')&]+)*)/i.exec(a.style.slice(0, 2000));
    if (bg) add(covers, abs(bg[1], base), BAD_PIC.test(bg[1].toLowerCase()) ? 0 : 7, "background");
    const dbg = a["data-bg"] || a["data-background-image"] || a["data-background"]; if (dbg && /\.(jpe?g|png|webp|avif)/i.test(dbg)) add(covers, abs(dbg, base), 6, "background");
    if (tag === "video") { add(covers, abs(a.poster, base), 7, "poster"); continue; }
    if (tag !== "img" && tag !== "source") continue;
    const set = biggest(a.srcset || a["data-srcset"] || a["data-lazy-srcset"] || "");
    const lazy = a["data-src"] || a["data-lazy-src"] || a["data-original"] || a["data-image"] || "";
    let src = a.src || ""; if (!src || /^data:/i.test(src) || /placeholder|spacer|blank\.|1x1/i.test(src)) src = lazy;
    const url = abs(src || set?.src, base), big = set && set.w >= 700 ? abs(set.src, base) : url;
    if (!url && !big) continue;
    nImg++; if (nImg > 160) continue;
    const alt = clean(a.alt, 100), meta = (alt + " " + (a.class || "") + " " + (a.id || "") + " " + (url || big)).toLowerCase();
    const w = parseInt(a.width || "0", 10) || 0, h = parseInt(a.height || "0", 10) || 0;
    if (tag === "img") {
      let s = 0;
      if (/logo|brand-?mark|wordmark/.test(meta)) s += 4;
      if (homeLink) s += 3;
      if (head || nav) s += 2;
      if (/\.(svg|png)(\?|$)/i.test(url || "")) s += 1;
      if (nImg <= 3) s += 1;
      if (/logo/.test(meta) ? /client|partner|trusted|customer|award|payment|footer-logos|carousel|slider/.test(meta) : BAD_PIC.test(meta)) s -= 5;
      if (own.split(".")[0].length > 3 && alt.toLowerCase().replace(/[^a-z0-9]/g, "").includes(own.split(".")[0].replace(/-/g, ""))) s += 2;
      if (s >= 5 && (homeLink || /logo|brand-?mark|wordmark/.test(meta))) { add(logos, url, s, "img"); continue; }
      if (!portrait && FACE.test(meta) && !BAD_PIC.test(meta)) { portrait = big || url; continue; }
    }
    if (/\.(svg|gif)(\?|$)/i.test(big || "") || /logo|icon|avatar/.test(meta) || BAD_PIC.test(meta) || (w && w < 380) || (h && h < 180)) continue;
    let s = 4 - Math.min(3, nImg / 8);
    if (/hero|banner|cover|slide|header|background|main-image|bg[-_]/.test(meta)) s += 3;
    if (Math.max(w, set?.w || 0) >= 1000) s += 2;
    if (w && h && w / h > 1.25 && w / h < 2.6) s += 1;
    add(covers, big, s, "img");
  }
  const who = people.length && new Set(people).size === 1 ? people[0] : null;
  const text = clean(words, 60_000).toLowerCase();
  const first = (text.match(/\b(i am|i'm|i’m|my name is|about me|work with me|hire me|my approach|my services|my clients|contact me|call me|book me)\b/g) || []).length;
  const many = /\b(our team|meet the team|our staff|our agents|our attorneys|our doctors|our people)\b/.test(text);
  const solo = !many && (first >= 3 || (!!who && first >= 1) || (!!who && !!portrait));
  const sort = (m: Map<string, Pic>, n: number) => Array.from(m.values()).filter((p) => p.score > 0).sort((x, y) => y.score - x.score).slice(0, n);
  const name = nameFrom(site, org, title, base.hostname);
  return {
    name, tagline: (desc && firstSentence(desc)) || titleLine(title, name), colors,
    logos: sort(logos, 8), covers: sort(covers, 10), portrait, person: solo ? who : null, solo,
    phone: phone || phoneLd, email, address, social, contactPage, logoSvg,
  };
}

/** Fill the gaps of the home page's facts from the contact page. */
export function merge(a: Facts, b: Facts): Facts {
  return { ...a, phone: a.phone || b.phone, email: a.email || b.email, address: a.address || b.address, social: { ...b.social, ...a.social } };
}

/** What the bytes ARE (never what the upstream header claims). null = not an image we pass on. */
export function sniffImage(b: Uint8Array): string | null {
  const s = (i: number, n: number) => String.fromCharCode(...b.subarray(i, i + n));
  if (b.length < 24) return null;
  if (b[0] === 0x89 && s(1, 3) === "PNG") return "png";
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "jpeg";
  if (s(0, 4) === "GIF8") return "gif";
  if (s(0, 4) === "RIFF" && s(8, 4) === "WEBP") return "webp";
  if (s(4, 4) === "ftyp" && /avi[fs]/.test(s(8, 4))) return "avif";
  if (b[0] === 0 && b[1] === 0 && b[2] === 1 && b[3] === 0) return "ico";
  const t = new TextDecoder("utf-8", { fatal: false }).decode(b.subarray(0, 1500)).replace(/^\ufeff/, "").trimStart().toLowerCase();
  if (/^(<\?xml|<!--|<!doctype svg|<svg)/.test(t) && t.includes("<svg")) return "svg";
  return null;
}
