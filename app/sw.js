/* CompanyCard PWA service worker — cache the app shell for offline + installability.
   (Active only when the app is served over http(s)/localhost or wrapped natively.) */
const CACHE = "companycard-v22"; /* v22 (2026-12-27): password reset switched on (config.js) */
/* v21 (2026-12-24): password reset (auth.js, config.js, reset.html) */
/* v20 (2026-12-23): the builder creates a real account (auth.js, app.css) */
/* v19 (2026-12-22): Build it for me, Pro/Free sheet (app.css, builder, signup, login) */
/* v18 (2026-12-22): pricing-page events, Business price */ /* v17 (2026-12-22): the video background tool has rooms and the person's own logo (background.html, background.js, rooms/) */
/* v16 (2026-12-22): Home page, own-card analytics, the logo goes Home for signed-in people (auth.js, app.css) */
/* v15 (2026-12-22): sign-up source - analytics.js keeps the first touch, auth.js sends it at sign-up */
/* v14 (2026-12-09): review round on team cards - a removed card is never saved again, the inbox key is never stored, the card page reads through cc_card_public (product.js, auth.js, app.css) */
/* v13 (2026-12-08): team cards on the account + the private leads inbox (product.js, auth.js, app.css, team/employee/onboarding pages); the inbox page is never cached */
/* v12 (2026-12-08): leads, card counters, Pro credit removal; API calls are no longer cached (see fetch below) */
/* v11 (2026-12-07): mobile.html / mobile.css lost the demo Wallet, Watch and widget controls - purge cache-first copies */
/* v9 (2026-09-29): marketing-consent checkbox + email preferences in auth.js/app.css */
/* v8 (2026-09-29): new prices + CC.coupon in product.js, welcome-offer CSS in app.css — purge cache-first copies */
const SHELL = [
  /* the ?v= matches the tags in mobile.html: a page that changed together with
     a shared file asks for it under a new URL, so a cache-first copy of the old
     file can never be paired with the new page */
  "mobile.html", "mobile.css", "product.js?v=15", "app.css?v=15", "config.js", "auth.js?v=15",
  "../assets/styles.css", "../assets/logo-primary.svg", "../assets/logo-white.svg", "../assets/logo-icon.svg",
  "../assets/png/logo-icon-256.png", "../assets/png/favicon-512.png",
  "manifest.webmanifest"
];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(SHELL); }).catch(function () {}));
  self.skipWaiting();
});

self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }));
  self.clients.claim();
});

/* cache-first, falling back to network, then to the shell for navigations.
   The database and auth API is never touched: this handler used to cache every
   GET a page under /app/ made, so the first answer to "my cards", "my plan" or
   "my leads" was replayed until the next cache bump. Those go to the network. */
self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  var u; try { u = new URL(e.request.url); } catch (err) { return; }
  if (/(^|\.)supabase\.(co|in)$/.test(u.hostname) || /^\/(rest|auth|storage|functions|realtime)\/v1\//.test(u.pathname) || /^\/api\//.test(u.pathname)) return;
  /* nor the private leads inbox (inbox.html / inbox.js / inbox.css): it is served no-store and must never be replayed from a cache */
  if (/\/(inbox(\.html|\.js|\.css)?|reset(\.html)?)\/?$/i.test(u.pathname)) return;
  /* nor is anything fetched with a credential: the Google / Microsoft directory
     import sends a bearer token, and a cached staff list would outlive the sign-out */
  if (e.request.headers.has("authorization") || /^(admin\.googleapis\.com|graph\.microsoft\.com|login\.microsoftonline\.com|oauth2\.googleapis\.com|accounts\.google\.com)$/.test(u.hostname)) return;
  e.respondWith(
    caches.match(e.request).then(function (hit) {
      return hit || fetch(e.request).then(function (resp) {
        var copy = resp.clone();
        caches.open(CACHE).then(function (c) { c.put(e.request, copy); }).catch(function () {});
        return resp;
      }).catch(function () {
        if (e.request.mode === "navigate") return caches.match("mobile.html");
      });
    })
  );
});
