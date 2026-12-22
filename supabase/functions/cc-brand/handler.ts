// cc-brand — "Build it for me": reads a business website for the CompanyCard builder.
//   GET ?host=<hostname>            → JSON: name, tagline, colors, phone, email, address, social, logos/covers/portrait (each a signed picture)
//   GET ?img=<url>&e=<exp>&t=<sig>  → the bytes of ONE picture that a ?host= answer listed (octet-stream; the client draws it on a canvas)
// ?img= only serves URLs this function signed in the last 15 minutes, so it is not an open image proxy.
// Fetching (net.ts): hostname only, every DNS answer vetted, the socket pinned to the vetted address, https/443, bounded hops, time and
// bytes. Pictures are identified by their bytes. Nothing of the caller is forwarded; nothing is stored; only the host is logged.
import { BrandError, decodeBody, type Deps, fetchUrl, normalizeHost, systemResolve, tlsDialer, vetHost } from "./net.ts";
import { extract, type Facts, merge, type Pic, sniffImage } from "./extract.ts";
import { callerKey, callerNet, clientIp, dbHit, MemLimiter } from "./ratelimit.ts";
import { bytes, cors, json } from "./http.ts";

const TOTAL_MS = 9000, CONNECT_MS = 3500, HTML_MAX = 2 * 1024 * 1024, IMG_MAX = 6 * 1024 * 1024, IMG_MS = 7000, SIGN_MS = 15 * 60_000;
const LIMITS = { hostPerMin: 10, imgPerMin: 90, all: 900 };
const ERROR_FLOOR_MS = 2600;

export interface Env { url: string; key: string }
const readEnv = (): Env => { const g = (n: string) => { try { return (Deno.env.get(n) || "").trim(); } catch { return ""; } }; return { url: g("SUPABASE_URL"), key: g("SUPABASE_SERVICE_ROLE_KEY") }; };
const SALT = crypto.randomUUID();
const MEM = new MemLimiter();

export async function sign(secret: string, url: string, exp: number): Promise<string> {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode("cc-brand-img:" + secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const b = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(exp + "|" + url)));
  return Array.from(b.subarray(0, 20)).map((x) => x.toString(16).padStart(2, "0")).join("");
}
function same(a: string, b: string): boolean { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }

function looksHtml(b: Uint8Array, ct: string | null): boolean {
  const c = (ct || "").split(";")[0].trim().toLowerCase();
  if (c && c !== "text/html" && c !== "application/xhtml+xml") return false;
  return /<(!doctype html|html|head|body|meta|title|link|div)[\s>]/i.test(new TextDecoder("latin1").decode(b.subarray(0, 4096)));
}
function decode(b: Uint8Array, ct: string | null): string {
  const m = /charset\s*=\s*["']?([\w-]+)/i.exec(ct || "") || /<meta[^<>]{0,200}charset\s*=\s*["']?\s*([\w-]+)/i.exec(new TextDecoder("latin1").decode(b.subarray(0, 4096)));
  try { return new TextDecoder(m ? m[1] : "utf-8", { fatal: false }).decode(b); } catch { return new TextDecoder().decode(b); }
}

async function page(u: URL, deps: Deps, deadline: number): Promise<{ html: string; url: URL }> {
  const { res, url } = await fetchUrl(u, deps, deadline, HTML_MAX, CONNECT_MS);
  if (res.status < 200 || res.status >= 300) throw new BrandError(502, "unreachable", "http " + res.status);
  const d = await decodeBody(res.body, res.headers.get("content-encoding"), HTML_MAX);
  if (!looksHtml(d.bytes, res.headers.get("content-type"))) throw new BrandError(415, "not_html", "not html");
  return { html: decode(d.bytes, res.headers.get("content-type")), url };
}

export function makeHandler(deps: Deps = { vet: (h) => vetHost(h, systemResolve), dial: tlsDialer }, env0: Env | null = null, mem = MEM) {
  return async (req: Request): Promise<Response> => {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(req) });
    if (req.method !== "GET") return json(req, 405, { error: "method_not_allowed" });
    const env = env0 ?? readEnv(), secret = env.key || SALT, t0 = Date.now(), q = new URL(req.url).searchParams;
    const who = "cc:" + await callerKey(callerNet(clientIp(req)), secret);
    try {
      // the shared counter is spent only by requests that passed their own caller's limit and check
      const all = () => { if (!mem.hit("all", LIMITS.all, 60_000)) throw new BrandError(429, "rate_limited", ""); };
      if (q.has("img")) {
        if (!mem.hit("i:" + who, LIMITS.imgPerMin, 60_000)) throw new BrandError(429, "rate_limited", "");
        const url = q.get("img") || "", exp = Number(q.get("e")), t = q.get("t") || "";
        if (url.length > 1600 || !Number.isFinite(exp) || exp < t0 || exp > t0 + SIGN_MS + 1000 || !same(t, await sign(secret, url, exp))) throw new BrandError(403, "bad_signature", "");
        all();
        const { res } = await fetchUrl(new URL(url), deps, t0 + IMG_MS, IMG_MAX, CONNECT_MS, "image/webp,image/png,image/jpeg,image/svg+xml,image/*;q=0.8");
        if (res.status !== 200 || res.truncated) throw new BrandError(502, "unreachable", "image http " + res.status);
        const d = await decodeBody(res.body, res.headers.get("content-encoding"), IMG_MAX);
        if (d.truncated || !sniffImage(d.bytes)) throw new BrandError(415, "not_image", "");
        return bytes(req, d.bytes);
      }
      const host = normalizeHost(q.get("host"));
      if (!host) throw new BrandError(400, "bad_host", "");
      if (!mem.hit("h:" + who, LIMITS.hostPerMin, 60_000)) throw new BrandError(429, "rate_limited", "");
      if (await dbHit(env.url && env.key ? { url: env.url, serviceRoleKey: env.key, schema: "mb" } : null, who, LIMITS.hostPerMin) === false) throw new BrandError(429, "rate_limited", "");
      all();
      const deadline = t0 + TOTAL_MS;
      let got: { html: string; url: URL } | null = null, last: BrandError | null = null;
      for (const h of host.startsWith("www.") ? [host, host.slice(4)] : [host, "www." + host]) {
        if (!normalizeHost(h) || deadline - Date.now() < 500) break;
        try { got = await page(new URL("https://" + h + "/"), deps, deadline); break; }
        catch (e) { last = e instanceof BrandError ? e : new BrandError(502, "unreachable", "error"); if (last.code === "blocked_host") break; }
      }
      if (!got) throw last ?? new BrandError(502, "unreachable", "");
      let f: Facts = extract(got.html, got.url);
      if (f.contactPage && (!f.phone || !f.address || !Object.keys(f.social).length) && deadline - Date.now() > 1500) {
        try { const c = await page(new URL(f.contactPage), deps, Math.min(deadline, Date.now() + 3000)); f = merge(f, extract(c.html, c.url)); } catch { /* the home page is enough */ }
      }
      const e = Date.now() + SIGN_MS, pic = async (p: Pic) => ({ u: p.src, k: p.kind, s: Math.round(p.score * 10) / 10, e, t: await sign(secret, p.src, e) });
      const out = {
        ok: true, host, name: f.name, tagline: f.tagline, colors: f.colors, phone: f.phone, email: f.email, address: f.address, social: f.social, solo: f.solo, person: f.person, logo_svg: f.logoSvg,
        logos: await Promise.all(f.logos.map(pic)), covers: await Promise.all(f.covers.map(pic)), portrait: f.portrait ? await pic({ src: f.portrait, score: 1, kind: "portrait" }) : null,
      };
      console.log(JSON.stringify({ fn: "cc-brand", host, ms: Date.now() - t0, logos: out.logos.length, covers: out.covers.length, social: Object.keys(f.social).length, phone: !!f.phone, address: !!f.address, solo: f.solo }));
      return json(req, 200, out);
    } catch (e) {
      const b = e instanceof BrandError ? e : null;
      console.warn(JSON.stringify({ fn: "cc-brand", refused: b ? b.code : "internal", detail: b ? b.detail : String((e as Error)?.message || e).slice(0, 120) }));
      if (b && [400, 403, 405, 415, 429].includes(b.status) && b.code !== "blocked_host") return json(req, b.status, { error: b.code });
      // a private, missing or dead host all answer the same, after the same wait: this is not a probe of internal names
      const left = t0 + ERROR_FLOOR_MS + Math.floor(Math.random() * 900) - Date.now(); if (left > 0) await new Promise((r) => setTimeout(r, left));
      return json(req, 502, { error: "unreachable" });
    }
  };
}
export const handler = makeHandler();
