// cc-brand/http.ts — CORS + JSON for company-card.com only.
const ORIGINS = ["https://company-card.com", "https://www.company-card.com", "http://localhost:8787"];
export function cors(req: Request): Record<string, string> {
  const o = req.headers.get("origin") ?? "";
  const h: Record<string, string> = { "Access-Control-Allow-Methods": "GET, OPTIONS", "Access-Control-Allow-Headers": "apikey, authorization", "Access-Control-Max-Age": "86400", "Vary": "Origin" };
  if (ORIGINS.includes(o)) h["Access-Control-Allow-Origin"] = o;
  return h;
}
// the body is data for our own script, never a document on this origin
export const SAFE = { "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; sandbox", "Referrer-Policy": "no-referrer", "Content-Disposition": "attachment" };
export const json = (req: Request, status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors(req), ...SAFE, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });
export const bytes = (req: Request, b: Uint8Array) =>
  new Response(b as BodyInit, { status: 200, headers: { ...cors(req), ...SAFE, "Content-Type": "application/octet-stream", "Cache-Control": "private, max-age=600" } });
