import { extract, firstSentence, nameFrom, phoneOf, sniffImage, socialOf } from "./extract.ts";
import { makeHandler, sign } from "./handler.ts";
import { MemLimiter } from "./ratelimit.ts";
const eq = (a: unknown, b: unknown, m = "") => { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error(m + " got " + JSON.stringify(a) + " want " + JSON.stringify(b)); };
const B = new URL("https://acme.com/");
Deno.test("facts from one page", () => {
  const f = extract(`<html><head><title>Home | Acme Roofing</title><meta name="description" content="Roofs &amp; gutters in Leeds. Call us."><meta name="theme-color" content="#0a5"><script type="application/ld+json">{"@type":"RoofingContractor","name":"Acme Roofing","telephone":"+44 113 496 0000","address":{"streetAddress":"1 High St","addressLocality":"Leeds"},"logo":"/l.png","sameAs":["https://www.facebook.com/acmeroof"]}</script></head><body><a href="/"><img src="/logo.svg" alt="Acme logo"></a><div style="background-image:url('/hero.jpg')"></div><a href="https://instagram.com/acme.roof/">i</a><a href="https://facebook.com/sharer/sharer.php?u=x">s</a><a href="mailto:hi@acme.com">m</a><a href="mailto:x@gmail.com">m</a></body></html>`, B);
  eq([f.name, f.tagline, f.colors, f.phone, f.email, f.address, f.social], ["Acme Roofing", "Roofs & gutters in Leeds.", ["#00AA55"], "+44 113 496 0000", "hi@acme.com", "1 High St, Leeds", { facebook: "facebook.com/acmeroof", instagram: "@acme.roof" }]);
  eq([f.logos[0].src, f.covers[0].src, f.solo], ["https://acme.com/logo.svg", "https://acme.com/hero.jpg", false]);
});
Deno.test("solo person", () => {
  const f = extract(`<title>Jane Roe</title><script type="application/ld+json">{"@type":"Person","name":"Jane Roe","image":"/jane.jpg"}</script><p>Hi, I am Jane</p>`, B);
  eq([f.solo, f.person, f.portrait], [true, "Jane Roe", "https://acme.com/jane.jpg"]);
});
Deno.test("no invented or platform links", () => {
  for (const u of ["https://facebook.com/wix", "https://facebook.com/sharer.php?u=a", "https://twitter.com/intent/tweet", "https://instagram.com/p/abc", "https://linkedin.com/shareArticle?x", "https://evil.com/facebook.com/a", "https://instagram.com/\"><img src=x>"]) eq(socialOf(u), null, u);
  eq(socialOf("https://uk.linkedin.com/company/acme/"), ["linkedin", "company/acme"]);
});
Deno.test("phones", () => { eq(phoneOf("tel:5125550142"), "(512) 555-0142"); eq(phoneOf("tel:+972-3-567-0700"), "+972-3-567-0700"); eq(phoneOf("tel:123"), null); eq(phoneOf("tel:0000000000"), null); eq(phoneOf("tel:javascript"), null); });
Deno.test("text", () => { eq(firstSentence("S. Horowitz is a law firm. More."), "S. Horowitz is a law firm."); eq(nameFrom(null, null, "Home", "oak-tree.co.uk"), "Oak Tree"); });
Deno.test("markup and direction characters are removed", () => { const f = extract(`<meta property="og:site_name" content="A&lt;img onerror=1&gt;\u202eB">`, B); if (/[<>\u202e]/.test(f.name || "")) throw new Error(f.name!); });
Deno.test("hostile markup is linear", () => {
  const t = Date.now();
  for (const x of ["<script ", "<img ", "<a href=", "<", "<svg>", "<title>", "<address>", "<!--", "<img srcset=\"" + "a 1w, ".repeat(900) + "\">", "&#", "<div style=\"background:url(" ]) { const t1 = Date.now(); extract(x.repeat(Math.ceil(1_500_000 / x.length)), B); const d = Date.now() - t1; if (d > 1500) throw new Error(JSON.stringify(x.slice(0, 20)) + " took " + d); }
  console.log("hostile total ms", Date.now() - t);
});
Deno.test("bytes decide the type", () => { eq(sniffImage(new TextEncoder().encode("<html><body>hello hello hello</body></html>")), null); eq(sniffImage(new TextEncoder().encode("<svg xmlns='x'><path d='M0 0'/></svg>")), "svg"); });
const env = { url: "", key: "k" };
Deno.test("picture route refuses what it did not sign", async () => {
  let dialed = 0; const h = makeHandler({ vet: () => { dialed++; throw new Error("no"); }, dial: () => { throw new Error("no"); } }, env, new MemLimiter());
  const u = "https://acme.com/a.png", e = Date.now() + 60_000, t = await sign("k", u, e);
  const go = async (a: string, b: number | string, c: string) => (await h(new Request("https://f/?img=" + encodeURIComponent(a) + "&e=" + b + "&t=" + c))).status;
  eq([await go(u, e, "0".repeat(40)), await go(u + "?x", e, t), await go(u, e + 1, t), await go(u, "NaN", t), await go(u, Date.now() - 5, await sign("k", u, Date.now() - 5)), await go(u, 9e15, await sign("k", u, 9e15)), dialed], [403, 403, 403, 403, 403, 403, 0]);
});
Deno.test("limits and hosts", async () => {
  const h = makeHandler({ vet: () => { throw new Error("no"); }, dial: () => { throw new Error("no"); } }, env, new MemLimiter());
  for (const x of ["127.0.0.1", "localhost", "a.internal", "0x7f.1", "[::1]", "acme.com/x", ""]) eq((await h(new Request("https://f/?host=" + encodeURIComponent(x)))).status, 400, x);
  const r = await h(new Request("https://f/?host=zz", { headers: { origin: "https://evil.com" } })); eq(r.headers.get("access-control-allow-origin"), null);
});
