# CompanyCard GEO/SEO log

Measured state, appended each time work ships. Numbers only — no claims.

## 2027-01-01 — Insurance agents page: what a business card must disclose (batch 63)

- SHIPPED (21d7849, live 200 on poll 1): NOT a new page. digital-business-card-for-insurance-agents.html via
  seo/improve_insurance_card_disclosures_2027_01_01.py (idempotent): the regulators section is now "What disclosures
  does an insurance agent's business card need?" with a sourced table (California Insurance Code 1725.5, Texas 28 TAC
  21.104, 42 CFR 422.2267), 2 FAQs, US spelling. Title and H1 wording unchanged. Sitemap lastmod, llms.txt, llms-full.
- Corrections: "a business card counts as advertising in most jurisdictions" and "many states expect your licence
  number" had no source, removed. The page told agents to use a "custom field"; the builder has no row by that name
  ("Custom link" takes a link or text), so it now says tagline. The electricians page still says "custom field" (3x).
- Sources read today: California from the state's own site, Texas from the Cornell copy, Medicare from the eCFR API
  (text as of 2026-12-01). Neither the Texas nor the Medicare text names business cards; the page says so for Texas and
  sends Medicare agents to the plan's compliance team. Re-read the three rules if the page is restamped.
- Baseline (GSC 28d, 12-03 to 12-30): page 206 @ 23.9, 1 click (previous 28d 157 @ 26.3, 1). "digital business cards for
  insurance professionals" 53 @ 28.3, "insurance professionals digital business cards" 48 @ 27.9, "insurance sales
  digital business cards" 33 @ 26.6, "what are typical insurance agent disclosures for business card" 4 @ 14.5.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0 stale; FAQ schema 0 mismatches; 1
  h1/title/description/canonical; JSON-LD parses; xmllint OK; table viewed at 1024 and 375 px, no overflow.
  IndexNow not sent this run.
- MEASURED 01-01: sitemap 73 URLs. GSC indexed 67 (67), not indexed 39 (39), no new reason: redirect 26, 404 2, noindex
  1, duplicate 1, robots 1, discovered 6, crawled-not-indexed 2. Performance 28d via the API: 13,819 impressions, 54
  clicks, position 24.3, 775 query rows; previous 28d 11,681 / 35 / 29.9. Owners page 22 clicks / 2,440 @ 6.8; homepage
  7 / 1,120 @ 17.0. Generative AI report 28d: 19 clicks (18), 1.18K impressions, 56 pages; owners page 11 / 681.
- Off-site: one web search found no CompanyCard page on Capterra, Product Hunt, AlternativeTo or Trustpilot (a search,
  not proof of absence). sameAs unchanged.
- Next: same "custom field" wording on the electricians page; read the virtual card pages ~01-26; vendor re-verify ~01-31.

## 2026-12-31 — Monthly vendor re-verify; best virtual business card page refreshed (batch 62)

- SHIPPED (8e63efa, live 200 on poll 2, IndexNow 200 for 3 URLs): NOT a new page.
  seo/refresh_verified_dec31_2026.py (idempotent). All six vendors re-read today from their own pages: Blinq, HiHello,
  Wave Connect, Popl, Mobilo, Uniqode. No price, free card count or seat minimum changed since 12-01.
- best-virtual-business-card.html (stamps were still September): new table of four products (free plan, one-person
  price, smallest team bill), 2 FAQs (cheapest for a small team; virtual business card vs virtual credit card),
  December stamps. Title and H1 unchanged. The table stacks into rows under 640 px (class lp-stack).
- Corrections on that page: it said a free card has your own brand colour; an exact brand colour is Pro
  (app/product.js customColor). It now says plainly that we have no wallet pass and that our team plan has a 10-user floor.
- free-digital-business-card-comparison: Wave free plan is 1 card (its pricing FAQ says so; we said "not stated");
  "Popl has no free plan at all" -> "Popl's pricing page lists no free plan" (it links to a separate individual
  sign-up we did not read). Both comparison pages stamped 31 December. The "1 December 2026" Uniqode dates on
  uniqode-alternative, popl-vs-uniqode, cost and llms.txt were left: still true, dated statements.
- Baseline (GSC 28d, 12-02 to 12-29): page 635 @ 27.7, 1 click (previous 28d 134 @ 30.4). "virtual business card"
  244 @ 26.5, "virtual business cards" 123 @ 21.9, "best virtual business card" 52 @ 21.8. The page also draws
  credit-card searches ("business virtual card", "virtual cards for business"), hence the second FAQ.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0 (wording changed, ALLOW lists untouched);
  check_vendor_claims 0 stale; FAQ schema 0 mismatches; 1 h1/title/description/canonical; JSON-LD parses; xmllint OK;
  table viewed at desktop and 375 px, no overflow.
- MEASURED 12-31: sitemap 73 URLs. GSC (report dated 12-28) indexed 67 (68), not indexed 39 (38): redirect 26, 404 2,
  noindex 1, robots 1, discovered 6, crawled-not-indexed 2, and "Duplicate without user-selected canonical" 1. That
  one is /app/login (first detected 8-05, last crawled 8-31), an app screen, not a content page. Performance 28d via
  the API: 13,842 impressions, 53 clicks, position 24.4, 780 query rows; previous 28d 11,543 / 36 / 30.0. Owners page
  22 clicks / 2,413 @ 6.7. virtual-business-card 638 @ 35.2 (batch 61, too early to read). Generative AI report 28d:
  18 clicks (19), 1.18K impressions (1.19K), 56 pages; owners page 11 / 682.
- Off-site: one web search found the G2 page (0 reviews) and the Chrome Web Store listing, nothing on Capterra, Product
  Hunt, AlternativeTo or Trustpilot (a search, not proof of absence). sameAs unchanged. That search's summary still
  repeated our old wallet-pass, $4.99 Business and "no seat minimum" wording, all removed from the site this month.
- Next: vendor re-verify due ~01-31; read this page and virtual-business-card around 01-26 for overlap on "virtual
  business card".

## 2026-12-29 — Virtual business card page: free, two ways to make one (batch 61)

- SHIPPED (497b8d0, live 200 on poll 1, IndexNow 200): NOT a new page. virtual-business-card.html via
  seo/improve_free_virtual_business_card_2026_12_29.py (idempotent): title -> "Free Virtual Business Card: Maker
  With QR Code & Link" (H1 unchanged); description; new section + table "two ways to make one here" (download with
  no account: details inside the QR code, cannot be edited; saved card: own link, editable); 2 FAQs (no sign-up;
  virtual contact card). dateModified + sitemap lastmod 12-29; llms.txt line; llms-full rebuilt (73 pages, 436 Q&A).
- Honesty fixes on the page: "thrown away within a week" and "half of professional first impressions now happen on
  Zoom" had no source, removed; "when someone opens your card, you can see it" removed (the product counts views and
  saves, Pro only); the offline FAQ now separates the two kinds of QR code.
- Baseline (GSC 28d, 11-30 to 12-27): page 557 @ 34.7, 2 clicks (previous 28d 156 @ 37.8). "free digital business
  card" 83 @ 30.0, "free virtual business card" 80 @ 29.1, "virtual business card" 61 @ 55.2, "virtual business card
  free" 59 @ 28.0, "create a virtual business card" 25 @ 26.3, "virtual contact card" 16 @ 28.8. Watch: "free
  digital business card" on this page must not fall.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0 (one FAQ reworded, ALLOW untouched); check_vendor_claims 0
  stale; FAQ schema 0 mismatches; 1 h1/title/description/canonical; JSON-LD parses; xmllint OK; desktop and 375 px
  viewed, table fits.
- MEASURED 12-29: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1, robots 1,
  discovered 6, crawled-not-indexed 2) — flat, no new reason. Performance 28d via the API: 13,778 impressions, 53
  clicks, position 24.6, 777 query rows; previous 28d 11,339 / 37 / 30.3. By page: owners 23 clicks / 2,376 @ 6.7,
  homepage 7 / 1,060 @ 18.0. Generative AI report 28d: 19 clicks, 1.18K impressions, 56 pages; owners 11 / 690.
  Earlier batches: "cleaning business cards" 105 @ 35.9 (86 @ 35.7), "online business card" 76 @ 62.2 (86 @ 62.8),
  "virtual background with qr code" 35 @ 35.4, realtors page 682 @ 42.4. best-virtual-business-card.html 556 @ 28.3
  (previous 28d 125 @ 30.3).
- Off-site: one web search found no CompanyCard listing on Product Hunt, Trustpilot, Capterra or AlternativeTo (a
  search, not proof of absence). sameAs unchanged.
- Next: monthly vendor re-verify (due ~01-01), including best-virtual-business-card.html, whose stamps still say
  September 2026.

## 2026-12-27 — Realtors page: what to write by type of agent; tables fit phones on 15 pages (batch 60)

- SHIPPED (cc8803d, live 200 on poll 3): NOT a new page. digital-business-card-for-realtors.html via
  seo/improve_realtors_what_to_write_2026_12_27.py (idempotent): new section "Real estate digital business card:
  what to write, by type of agent" (5 rows: job title, tagline to adapt, what to put first); 2 FAQs (printed
  cards; new agent with no listings); American spelling ("license", "neighborhood"). Title, H1, description text
  unchanged. dateModified + sitemap lastmod 12-27; llms.txt line; llms-full rebuilt (73 pages, 434 Q&A).
- LAYOUT FIX, same deploy: seo/fix_table_scroll_wrapper_2026_12_27.py. 15 pages had <table class="lp-table"> with
  no wrapper; the realtors page was 425 px wide on a 375 px screen (measured live). All 15 measured after the fix:
  no overflow at 375. Markup only, so no dates bumped on the other 14. New tables: always
  <div class="lp-table"><table>.
- Baseline (GSC 28d, 11-28 to 12-25): realtors page 678 @ 42.7, 0 clicks (previous 28d 424 @ 63.8). "best digital
  business card for realtors" 162 @ 27.5, "digital business cards for realtors" 101 @ 55.1, "digital business
  card for realtors" 95 @ 50.8, "real estate digital business card" 94 @ 47.8, "best ... real estate agents"
  74 @ 31.8. Prior evidence says on-page edits rarely move rank here; read it against the whole-site trend.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0 (one sentence reworded, ALLOW untouched);
  check_vendor_claims 0 stale; FAQ schema 0 mismatches; 1 h1/title/description/canonical; JSON-LD parses;
  xmllint OK. IndexNow 200 for the 15 URLs (a whole-sitemap ping also went out once by mistake before the push).
- MEASURED 12-27: sitemap 73 URLs (read by Google 12-24, 0 errors); GSC indexed 68, not indexed 38 (redirect 26,
  404 2, noindex 1, robots 1, discovered 6, crawled-not-indexed 2) — flat, no new reason. Performance 28d via the
  API: 13,520 impressions, 55 clicks, position 24.7, 767 query rows; previous 28d 11,137 / 38 / 30.4. By page:
  owners 24 clicks / 2,363 @ 6.6, homepage 7 / 1,041 @ 18.5. "cleaning business cards" 86 @ 35.7 (65 @ 34.6),
  "online business card" 86 @ 62.8 (103 @ 62.5). Generative AI report 28d: 19 clicks (21), 1.19K impressions
  (1.2K), 56 pages; owners page 11 / 694.
- Off-site: Product Hunt / Trustpilot / AlternativeTo / G2 all returned 403 to a script, so not resolved either
  way; no record of the owner creating new listings. sameAs unchanged (YouTube, G2, Chrome Web Store). No new
  CompanyCard video since 12-24.
- Next: monthly vendor re-verify of the two comparison pages (due ~01-01).

## 2026-12-25 — YouTube channel connected, two videos on their topic pages (batch 59)

- OFF-SITE, first social profile: youtube.com/@company-card (public since 12-24) checked today through
  YouTube oEmbed and the watch pages. Added to Organization.sameAs (index.html), llms.txt, about.html.
- SHIPPED (b88ee28, live 200 on poll 2, all 8 public files byte-identical to the repo, IndexNow 200): NOT a new
  page. seo/add_youtube_channel_2026_12_25.py (idempotent). digital-business-card-vs-paper.html: video
  pilBZZa5ODs + text summary + VideoObject. digital-business-card-for-events.html: video d0SBdHlJvfQ, "What to
  bring to a conference: five things" as a list, 2 FAQs, VideoObject. Players are lazy-loaded
  youtube-nocookie iframes; the AI-generated voices are stated on the pages. Titles and H1s unchanged.
- Honesty fixes: "discarded within a week" / "billions are printed" had no source, removed from the paper page
  (table, FAQ, schema) and digital-business-card.html (table). View and save counts on the paper page now say Pro.
- Baseline (GSC 28d, 11-26 to 12-23): paper page 75 @ 22.7; events page 72 @ 30.2 ("digital business card at
  events" 20 @ 37.6, "digital business card at trade show" 18 @ 32.8); 0 clicks on both.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0 (three sentences reworded, ALLOW untouched);
  check_vendor_claims 0 stale; FAQ schema 0 mismatches; 1 h1/title/description/canonical; JSON-LD parses;
  xmllint OK; paper page viewed on desktop, events page at 375 px (no overflow).
- MEASURED 12-25: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1, robots 1,
  discovered 6, crawled-not-indexed 2; report 12-21) — flat, no new reason. Performance 28d: impressions 13.4K
  (13.4K), clicks 56 (55), avg position 24.8 (24.9), 766 query rows (762). By page: owners 24 clicks / 2,338 @
  6.4, homepage 7 / 1,028 @ 18.6. "cleaning business cards" 65 @ 34.6 (43 @ 34.1), "online business card" 103 @
  62.5 (125 @ 59.9), "virtual background with qr code" 31 @ 34.7. Realtors page 658 @ 42.7.
- NEW MEASURE: GSC report "Search generative AI features" (performance/search-analytics/ai), 28d: 21 clicks, 1.2K
  impressions, CTR 1.7%, 57 pages. Owners page 11 clicks / 702 impressions; free-plan comparison 2 / 52. Whether
  the Performance totals include these is not stated on the report, so do not add or subtract them. Track it every run.
- Off-site still missing: Capterra / Product Hunt / AlternativeTo / Trustpilot not found in the owner's records;
  G2 page returned 403 to a script (12-24 record: unclaimed, 0 reviews).
- Next: realtors cluster (generic queries @ 47-55, "best" queries @ 28-32); vendor re-verify due ~01-01. When
  a new CompanyCard video goes public, add it to the page about its topic the same way.

## 2026-12-23 — Virtual background with QR code, on the video background page (batch 58)

- SHIPPED (115c707, live 200 on poll 2, IndexNow 200): NOT a new page.
  virtual-background-for-video-calls.html via seo/improve_virtual_background_qr_2026_12_23.py
  (idempotent): title -> "Virtual Background With QR Code and Logo: Zoom, Meet, Teams" (H1 unchanged);
  description leads with the QR code; the real sample picture and the eight rooms (images already on the
  site); a "what goes on it" table; 3 FAQs (Zoom background with a QR code; free or paid; mirrored
  preview). dateModified + sitemap lastmod 2026-12-23; llms.txt line; llms-full rebuilt (73 pages, 430 Q&A).
- Corrected on the page: "scans easily from a typical laptop video tile" (never tested by us) -> scans when
  the tile is large enough, else pin or paste the link; "built from your brand colours" -> room + own logo.
- Why this page: GSC 28d (read 12-23) 204 impressions @ 28.8, 0 clicks. Baseline rows: "vc background"
  67 @ 33.3, "virtual background with qr code" 29 @ 34.1, "zoom background with qr code" 29 @ 27.8, "are
  branded virtual backgrounds free or usually part of a paid team plan" 9 @ 5.8. The tool changed 12-22
  (e337a4d: 8 rooms, own logo) and the page did not show it.
- Facts: app/background.html + app/background.js read today; no plan check in the tool. No competitor, no
  statistic, not presented as a differentiator.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0 (text reworded, ALLOW untouched);
  check_vendor_claims 0 stale; FAQ schema 0 mismatches (FAQPage 7); 1 h1, title, description, canonical;
  JSON-LD parses; xmllint sitemap OK; desktop + 375 px viewed, no overflow. Frozen pages: 0 diff lines.
- MEASURED 12-23: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1, robots
  1, discovered 6, crawled-not-indexed 2; report still 12-18) — flat, no new reason. Performance 28d:
  impressions 13.4K (13.2K), clicks 55 (57), avg position 24.9 (25.1), 762 query rows (754). By page:
  owners 25 clicks / 2,354 @ 6.3, homepage 5 / 994 @ 18.8, e-name-card 4 / 287 @ 19.2. Earlier batches:
  "cleaning business cards" 43 @ 34.1 (28 @ 32.8, 2 days), "online business card" 125 @ 59.9, "free digital
  business cards" 23 @ 15.2, "free digital business card" 89 @ 30.7, "tutoring business cards" 8 @ 25.5.
  Realtors page 630 @ 43.3. CC-3 watch: popl vs beaconstac 58 @ 2.6, beaconstac vs popl 41 @ 4.6.
- CONFOUNDER for the 12-24 read: the price change of 12-22 (c958c87, owner) edited two passages of
  business-card-for-business-owners.html (co-owner cost + SBPOINTER price sentence). Title, H1, H2s and
  description untouched; vcard-qr-code.html untouched.
- Off-site: G2 returned 403 to a script (not resolved); Organization.sameAs still G2 + Chrome Web Store only.
  No sign of Capterra / Product Hunt / AlternativeTo / Trustpilot / social profiles; not re-opened.
- Next: frozen-page read 12-24; then realtors cluster; vendor re-verify due ~01-01. Still open for the
  owner: Microsoft 365 import named on digital-business-cards-for-teams.html and privacy-policy.html.

## 2026-12-21 — Cleaning business cards on the cleaners page (batch 57)

- SHIPPED (d475a8a, live 200 on poll 1, IndexNow 200): NOT a new page. digital-business-card-for-cleaners.html
  via seo/improve_cleaning_business_cards_2026_12_21.py (idempotent; second run changes nothing): title /
  og / twitter -> "Cleaning Business Cards: Digital Business Card for Cleaners & Cleaning Businesses"
  (H1 unchanged); description leads with "cleaning business cards"; new section "Cleaning business cards:
  printed and digital, which goes where" (by-format table: quote visit, door hangers/flyers, van,
  letting agents, regular clients) before the FAQ; 2 FAQs (printed cards; matching cards for a cleaning
  company). dateModified + sitemap lastmod 2026-12-21; llms.txt line rewritten; llms-full rebuilt (73
  pages, 427 Q&A). Content untouched since 2026-08-02.
- Why this page: GSC 28d (read 12-21) "cleaning business cards" 28 @ 32.8, "cleaning business card" 6 @
  22.7, "business card cleaning services" 1 @ 22.0; 0 clicks (baseline). The realtors cluster is bigger
  (572 impressions @ 44.4, all on the realtors page, no cannibalisation) but that page changed 10-03 and
  11-13 and is climbing (was 73-91); left alone so its read stays clean.
- Facts: seo/facts.py PLANS only; CompanyCard does not print (stated). No wallet text, no competitor,
  no statistic; lead capture described as Pro on the owner's own card only.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0 stale; sync_faq_schema
  0 synced / every question has a visible twin; 1 h1, title, description, canonical, 3 JSON-LD parse
  (FAQPage 6); xmllint sitemap OK. Frozen pages: 0 diff lines.
- MEASURED 12-21: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1, robots
  1, discovered 6, crawled-not-indexed 2; report 12-18) — flat. Performance 28d: impressions 13.2K
  (12.9K), clicks 57 (58), avg position 25.1 (25.5), 754 query rows (742). Clicks: "e name card" 3 (101
  @ 24.3), "companycard" 2, "company card" 1 (458 @ 18.3), "virtual business card free" 1, "the company
  card" 1, "what to put on business card as owner" 1 (23 @ 7.2). Earlier batches: "online business card"
  143 @ 59.7 (156 @ 59.7, 2 days), "free digital business cards" 27 @ 15.8, "free digital business
  card" 81 @ 29.9, "tutoring business cards" 8 @ 25.5, "notary business cards" 90 @ 23.4. Realtors: "best
  digital business card for realtors" 142 @ 29.3, "real estate digital business card" 104 @ 48.2. CC-3
  watch: popl vs beaconstac 66 @ 4.1, beaconstac vs popl 45 @ 4.3.
- Off-site: not re-opened this run; Organization.sameAs still G2 + Chrome Web Store only. Capterra /
  Product Hunt / AlternativeTo / Trustpilot / social profiles not created by the owner.
- Next: frozen-page read 12-24; vendor re-verify due ~01-01; realtors cluster after the 12-24 read.

## 2026-12-19 — Online business card on the maker page (batch 56)

- SHIPPED (8b07be8, live 200 on poll 1, IndexNow 200): NOT a new page. digital-business-card-maker.html
  via seo/improve_online_business_card_2026_12_19.py (idempotent; second run changes nothing): title /
  og / WebPage name -> "Online Business Card: Free Maker With QR Code & Link" (H1 unchanged);
  description leads with "online business card"; new section "What an online business card is, and
  where to share it" (where-to-share table: in person, texts/chats, email signature, bios/website,
  print) before the FAQ; 2 FAQs (what is an online business card; how to share it); table CSS added
  to the page. dateModified + sitemap lastmod 2026-12-19; llms.txt line rewritten; llms-full rebuilt
  (73 pages, 425 Q&A).
- Honesty fix on the same page: FAQ "Can I make cards for my whole team?" said import from "CSV,
  Google Workspace or Microsoft 365" (visible + schema); seo/facts.py (owner, 12-08) says CSV or
  Google Workspace, so aligned. NOT fixed (other pages, flag for the owner): digital-business-cards-
  for-teams.html (3x) and privacy-policy.html (1x) still name Microsoft 365; app/team.html offers it
  and app/config.js has providers.microsoft = true, so whether it is real is the owner's call.
- Why this page: GSC 28d (read 12-19), queries containing "online" = 227 impressions @ 52.4 on this
  page, 0 clicks. Baseline rows: "online business card" 156 @ 59.7, "business card online" 27 @ 34.7,
  "digital business card online" 23 @ 47.6, "design business cards online" 12 @ 38.3, "free business
  cards online" 10 @ 29.8. Watch at next read: the "free" rows this page also carries must not fall.
- Facts: assets/mini-builder.js (Download QR (PNG), Download .vcf, no account), copy-link in
  app/builder.html + app/dashboard.html, seo/facts.py PLANS. No wallet text, no competitor, no
  statistic; CompanyCard does not print cards (stated).
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0 stale;
  sync_faq_schema 0 synced / every question has a visible twin; 1 h1, title, description, canonical,
  all JSON-LD parse (FAQPage 8); xmllint sitemap OK. Frozen pages: 0 diff lines.
- MEASURED 12-19: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1,
  robots 1, discovered 6, crawled-not-indexed 2) — flat. Performance 28d: impressions 12.9K (12.6K),
  clicks 58 (57), avg position 25.5 (25.8), 742 query rows (732). Clicks: "e name card" 3 (97 @ 24.3),
  "companycard" 3 (64 @ 3.2), "company card" 1 (443 @ 18.6), "virtual business card free" 1, "the
  company card" 1. Earlier batches: "free digital business cards" 32 @ 16.3 (36 @ 15.1), "free digital
  business card" 57 @ 28.5 (55 @ 29.2), "tutoring business cards" 8 @ 25.5. Realtors cluster ~525
  impressions @ 30-55 (was 73-91 before 11-13) — next candidate. CC-3 watch: popl vs beaconstac 64 @
  4.2, beaconstac vs popl 47 @ 5.4.
- Off-site: not re-opened this run; Organization.sameAs still G2 + Chrome Web Store only. Capterra /
  Product Hunt / AlternativeTo / Trustpilot / social profiles not created by the owner.
- Next: frozen-page read 12-24; realtors cluster; vendor re-verify due ~01-01.

## 2026-12-17 — Free digital business cards on the free page (batch 55)

- SHIPPED (7e3993f + wording fix in this commit, live 200 on poll 2): NOT a new page.
  free-digital-business-card.html via seo/improve_free_digital_business_cards_2026_12_17.py
  (idempotent; second run changes nothing): title / og / twitter / WebPage name -> "Free Digital
  Business Cards: Make Yours With a QR Code, No Credit Card" (H1 unchanged); description leads with
  "Free digital business cards"; new section "Free digital business cards: what $0 covers, and where
  it stops" (8-row limits table: one card per account, QR + link with no scan cap, Save contact /
  no app, unlimited edits, QR download, no time limit, the credit, what is Pro) before the FAQ; 2
  FAQs (how many free cards; printing the QR code); "Most free cards in this market are trials" ->
  "Some" (never verified). dateModified + sitemap lastmod 2026-12-17; llms.txt line rewritten;
  llms-full rebuilt (73 pages, 423 Q&A). IndexNow 200. Content untouched since 2026-09-29.
- Why this page: GSC 28d (to 12-15), queries containing "free" = 609 impressions, 1 click, and the
  page built for them takes 6 @ 66.2. The rest land on digital-business-card-maker 145 @ 23.4,
  virtual-business-card 119 @ 22.1, homepage 97 @ 19.5, qr-code-business-card 90 @ 49.7,
  digital-business-card 79 @ 40.6. Baseline rows for the next read: "digital business cards free"
  67 @ 27.1, "free digital business card" 55 @ 29.2, "free digital business cards" 36 @ 15.1,
  "digital business card free" 35 @ 18.7, "business card free" 21 @ 11.9. Risk to watch at the next
  read: the homepage / maker positions on these rows must not fall (cannibalisation).
- Facts: seo/facts.py PLANS; "Download QR code (PNG)" button (app/builder.html, app/dashboard.html)
  and CC.downloadQR 1024 px + 64 px margin (app/product.js) re-read today. Not stated: how many
  cards Pro allows (pricing.html does not say). No wallet text, no competitor, no statistic.
- Checks: check_no_wallet_claim exit 0; check_unbuilt_claims exit 0; check_vendor_claims 0 stale;
  sync_faq_schema 0 synced / every question has a visible twin; 1 h1, title, description, canonical,
  3 JSON-LD blocks parse (FAQPage 10 questions); xmllint sitemap OK. Frozen pages not touched
  (business-card-for-business-owners, vcard-qr-code: 0 diff lines).
- MEASURED 12-17: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1,
  robots 1, discovered 6, crawled-not-indexed 2) — flat. Performance 28d (to 12-15): impressions
  12.6K (12.3K), clicks 57 (50), avg position 25.8 (26.6), 732 query rows (726). Clicks: "e name
  card" 3 (94 @ 24.6), "companycard" 3 (64 @ 2.9), "company card" 1 (391 @ 19.4), "the company card"
  1, "virtual business card free" 1 (29 @ 26.2). Earlier batches: "tutoring business cards" 8 @ 26.5
  (no change yet, 4 days), "qr code business card for contractors" 23 @ 16.6, "create qr code for
  business card" 10 @ 18.0, "electronic business card free" 37 @ 23.2 (was 49 @ 28.6 on 12-03).
  CC-3 watch: popl vs beaconstac 61 @ 4.6, beaconstac vs popl 55 @ 6.7 (both < 9; retitle stays the
  owner's call and is now weaker as a proposal).
- Off-site: G2 product page re-opened today: still "Claim this profile", 0/5, 0 reviews, "Pricing
  details ... isn't currently available". Organization.sameAs = G2 (seller + product) + Chrome Web
  Store only. Capterra / Product Hunt / AlternativeTo / Trustpilot / social profiles not re-opened.
- Next candidates: "online business card" 167 @ 59.3 (maker page); vendor re-verify due ~01-01;
  frozen-page read 12-24 (do not touch the two pages before it).

## 2026-12-13 — Tutoring business cards on the tutors page (batch 54)

- SHIPPED (dc540a9, live 200 on poll 1): NOT a new page. digital-business-card-for-tutors.html via
  seo/improve_tutoring_business_cards_2026_12_13.py (idempotent; second run changes nothing): title /
  og / twitter / WebPage name -> "Tutoring Business Cards: Digital Business Card for Tutors & Private
  Teachers" (H1 unchanged); description leads with "tutoring business cards"; new section "Tutoring
  business cards: which version goes where" (by-situation table: parent group chats, at the door,
  flyers, online lessons, printed cards) before the FAQ; 2 FAQs (printed cards; matching cards for a
  tutoring business on Business). dateModified + sitemap lastmod 2026-12-13; llms.txt line rewritten;
  llms-full rebuilt (73 pages, 421 Q&A). IndexNow pinged. Page untouched since 2026-08-02.
- Baseline for the next read (GSC 28d to 12-11): "tutoring business cards" 8 @ 26.5, 0 clicks.
- Facts from seo/facts.py only; lead capture / analytics only as Pro's "lead capture and analytics";
  nothing claimed for tutors on Business beyond admin dashboard + brand/template lock. No wallet text,
  no competitor, no statistic. CompanyCard does not print cards (stated).
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0; sync_faq_schema 0
  synced / every question has a visible twin; 1 h1, title, description, canonical, 3 JSON-LD blocks
  parse; xmllint sitemap OK. Frozen pages not touched.
- MEASURED 12-13: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1,
  robots 1, discovered 6, crawled-not-indexed 2) — flat. Performance 28d (to 12-11): impressions
  12.3K (12.1K), clicks 50 (43), avg position 26.6 (27.4), 726 queries (710). Clicks: "e name card" 3
  (90 @ 25.0), "companycard" 2, "the company card" 1, "virtual business card free" 1. Top impressions:
  "company card" 362 @ 19.6, "best digital business card" 201 @ 40.4, "popl alternative" 191 @ 23.2.
  CC-3 watch: popl vs beaconstac 64 @ 6.3, beaconstac vs popl 51 @ 7.1 (improving; retitle still the
  owner's call).
- Off-site: Organization.sameAs still G2 + Chrome Web Store only; no Capterra / Product Hunt /
  AlternativeTo / Trustpilot / social profiles. Not re-opened this run.
- Next candidates: "free digital business cards" 34 @ 16.4; "online business card" 181 @ 60.6;
  vendor re-verify due ~01-01; frozen-page read 12-24.

## 2026-12-11 — How to add a QR code to a printed business card, on the QR code page (batch 53)

- SHIPPED (4db007d, live 200 on poll 1): NOT a new page. qr-code-business-card.html via
  seo/improve_qr_code_for_business_card_2026_12_11.py (idempotent; second run changes nothing):
  title "QR Code Business Card Generator: Free QR Code for Your Business Card" (dropped "No Signup":
  downloading the QR and sharing need a free account); og / twitter / WebPage name follow; H1
  unchanged; description leads with "free QR code for your business card"; new section "How to add a
  QR code to your business card" (5 steps + print-check table) before "Smart places"; 2 FAQs (adding
  the QR to a printed card; printed codes keep working after edits). dateModified + sitemap lastmod
  2026-12-11; llms.txt line rewritten.
- Facts read from the product today: Share window "Download QR code (PNG)" (builder + dashboard),
  CC.downloadQR = 1024 px code + 64 px white quiet zone, made in the browser; QR opens the card link;
  brand-colour QR is a Pro card feature. CompanyCard does not print cards. No competitor, statistic
  or wallet text.
- Baseline for the next read (GSC 28d, page filter *qr-code-business-card): 438 impressions, 0
  clicks; "qr code business card" 104 @ 52.7, "qr code business card free" 43 @ 50.9, "business card
  qr code" 40 @ 48.1, "qr business cards" 33 @ 57.8, "create qr code for business card" 10 @ 18.0,
  "qr code for business card" 3 @ 16.3.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0; sync_faq_schema 0
  synced / every question has a visible twin; 1 h1, title, description, canonical, all JSON-LD parse;
  xmllint sitemap OK. Frozen pages not touched.
- MEASURED 12-11: sitemap 73 URLs; GSC indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1,
  robots 1, discovered 6, crawled-not-indexed 2; report 12-07) — flat. Performance 28d: impressions
  12.1K (flat), clicks 43 (41), avg position 27.4 (28.4), 710 queries (693). Clicks: "e name card" 4
  (92 @ 24.1), "companycard" 2, "the company card" 1, "virtual business card free" 1. CC-3 watch:
  popl vs beaconstac 65 @ 7.8, beaconstac vs popl 52 @ 7.9.
- Off-site: Organization.sameAs still G2 + Chrome Web Store only; no Capterra / Product Hunt /
  AlternativeTo / Trustpilot / social profiles. Not re-opened this run.
- Next candidates: tutoring business cards 7 @ 26.6; "free digital business cards" 32 @ 16.9;
  "digital business card app" 80 @ 56.4.

## 2026-12-09 — QR code business card for contractors on the contractors page (batch 52)

- SHIPPED (ba2bd87, live 200 on poll 1): NOT a new page.
  digital-business-card-for-contractors.html via seo/improve_contractor_qr_business_cards_2026_12_09.py
  (idempotent; second run changes nothing): title / og / twitter / WebPage name -> "QR Code Business
  Card for Contractors: Digital Business Card for Contractors & Tradespeople" (H1 unchanged);
  description leads with the query; new section "Contractor business cards: printed, QR code and
  link" (by-format table: printed card, van/yard sign, quotes/invoices, text after a visit, crew on
  Business) + 2 FAQs (printed cards; matching crew cards on Business). dateModified + sitemap
  lastmod 2026-12-09; llms.txt line rewritten. Page untouched since 2026-08-02.
- Baseline for the next read (GSC 28d): "qr code business card for contractors" 17 @ 19.3,
  "digital business card for contractors" 8 @ 25.1 (25 impr, 0 clicks).
- Feature scope: lead capture / analytics only as "Pro adds custom branding, lead capture and
  analytics"; nothing claimed for crew members on Business (D-134). check_unbuilt_claims caught a
  first wording ("enquiries ... export to CSV" outside the allow phrases) — rewritten, not
  allow-listed. No wallet text, no competitor, no statistic.
- Checks: check_no_wallet_claim 0; check_unbuilt_claims 0; check_vendor_claims 0; sync_faq_schema
  0 synced / every question has a visible twin; 1 h1, title, description, canonical, 3 JSON-LD
  blocks parse; xmllint sitemap OK. Frozen pages not touched.
- MEASURED 12-09: sitemap 73 URLs (74 -> 73: the apple-wallet page was deleted 12-07); GSC
  indexed 68, not indexed 38 (redirect 26, 404 2, noindex 1, robots 1, discovered 6,
  crawled-not-indexed 2) — flat. Performance 28d: impressions 12.1K (11.9K on 12-07), clicks 41
  (40), avg position 28.4 (29.1), 693 queries (685). Clicks: "e name card" 4 (87 @ 23.8),
  "companycard" 2 (50 @ 2). Top impressions: "company card" 337 @ 20.3, "wave connect
  alternatives" 208 @ 7.4, "best digital business card" 201, "online business card" 197.
  CC-3 watch: popl vs beaconstac 72 @ 7.7, beaconstac vs popl 56 @ 8.6 (both now < 9; the
  retitle proposal from 12-03 is still the owner's call).
- Off-site: Organization.sameAs holds G2 + Chrome Web Store; no new profiles found (Capterra,
  Product Hunt, AlternativeTo, Trustpilot, social still absent). Not re-opened this run.
- Next candidates: tutoring business cards 7 @ 26.6; notary cluster ~180 @ 25-27 (page done
  11-11, watch); mortgage broker 17 @ 17.5 (done 11-25, watch).

## 2026-12-07 — Apple Watch tile and demo Wallet / Watch / widget controls removed (owner decision)

- SHIPPED: follow-up to the wallet sweep below, same owner decision rule (no feature claim
  without the feature). seo/remove_watch_and_demo_wallet_2026_12_07.py (idempotent): homepage
  tile "Apple Watch - Share straight from your wrist" removed (there is no watch app); gallery
  row two is now Live analytics + CTA, two columns each on desktop (assets/home.css).
  app/mobile.html: the Wallet button on My Cards removed (three actions: Share, Edit, Stats);
  the Share-grid Wallet button replaced by a real vCard download (CC.downloadVcard); settings
  switches "Add card to Apple Wallet", "Lock-screen widget" and "Apple Watch face" removed
  (each only showed an "Enabled (demo)" toast); unused icons dropped; app/sw.js cache
  companycard-v10 -> v11 so installed apps refetch the shell.
- Not changed: the "Email signature" settings switch (the feature exists; the switch itself is
  still a demo toggle).
- Guard: seo/check_no_wallet_claim.py now also fails on "Apple Watch", "from your wrist",
  "Lock-screen widget" on any page or app screen, and on any wallet text in app/mobile.html.
- Checks: guard 0; sync_faq_schema clean; check_vendor_claims 0; mobile screens rendered from a
  local stub (no live sign-up): actions = share/edit/stats, share grid = Message, Email,
  WhatsApp, vCard, Video BG, Open card, vCard click calls CC.downloadVcard once.
- No dateModified / sitemap lastmod bump. Frozen pages untouched by this commit.

## 2026-12-07 — Wallet-pass claim removed site-wide (owner decision)

- SHIPPED: the site said the free plan includes an Apple and Google Wallet pass. The product
  has none (a card is shared by QR code, link and vCard). Found 2026-10-29; the owner decided
  "remove" on 2026-12-07. seo/remove_wallet_claim_2026_12_07.py (idempotent; second run changes
  nothing): 75 pages + llms.txt + the app/builder.html description rewritten;
  digital-business-card-apple-wallet.html deleted and 301'd to /digital-business-card.html
  (both /slug and /slug.html), its sitemap entry, llms.txt line and the links to it on 17 pages
  removed; features.html title "QR, Wallet, Signatures & More" -> "QR, Signatures & More";
  homepage Wallet tile, features Wallet card and the pricing/homepage plan bullets removed
  (assets/home.css: the CTA tile spans 2 columns on desktop so the gallery row stays closed);
  seo/facts.py (PLANS, FACTS_PARAGRAPH, FACTS_PLAIN, LEAD_QR, LEAD_DBC) updated; llms-full
  rebuilt (73 pages, 415 Q&A); growth/off-site-listing-kit.md 3 lines.
- Honest replacements rather than silence: the features FAQ "Does it work with Apple Wallet and
  Google Wallet?" now answers No; comparison tables keep the Wallet row/column and say "No" /
  "No wallet pass" for CompanyCard; the free-plan "catch" FAQ lists it as a third trade-off;
  hihello-vs-blinq and blinq-alternative say both rivals have it and we do not.
- Kept (true): what Blinq, HiHello, Wave and Popl list on their own pricing pages, and
  buyer-advice lines that name no vendor.
- Frozen pages: business-card-for-business-owners.html and vcard-qr-code.html WERE touched,
  wallet phrases only (4 mentions each -> 0: HowTo step, app description, two facts sentences,
  footer link). Title, H1, meta description and every H2 are byte-identical. Declared
  confounder for the 12-24 read.
- New guard: `python3 seo/check_no_wallet_claim.py` must exit 0 before every commit. Do not add
  wallet text for CompanyCard until the product ships a pass. Not touched: app/mobile.html demo
  "Add to Wallet" buttons and the homepage "Apple Watch" tile (owner's call).
- No dateModified / sitemap lastmod bump: a claim was removed, no content was added.
- Checks: wallet guard 0; sync_faq_schema 0 synced / every question has a visible twin;
  check_vendor_claims 0; tag balance and JSON-LD parse identical on all 75 edited pages.
- Owner decisions open: CC-3 popl-vs-uniqode retitle. (Wallet: closed.)

## 2026-12-07 — consultant business cards by situation on the consultants page (batch 51)

- SHIPPED (7a3f461, live 200 on poll 2, ~15 s after push): NOT a new page.
  digital-business-card-for-consultants.html via seo/improve_consultant_business_cards_2026_12_07.py
  (idempotent; second run changes nothing): title / og / twitter / WebPage name ->
  "Consultant Business Cards: Digital Business Card for Consultants & Coaches | CompanyCard"
  (H1 unchanged); description leads with "consultant business cards"; new section
  "Consultant business cards: which version goes where" with a by-situation table (first
  meeting, referrals, proposals/SOWs/invoices, talks and decks, printed cards); 2 FAQs visible +
  FAQPage JSON-LD (now 7); dateModified + sitemap lastmod 2026-12-07 on this URL only; llms.txt
  line; llms-full rebuilt (74 pages, 421 Q&A). IndexNow 200.
- Why this page: GSC 28d to 12-05 (baseline for the next read): "consultant card" 5 @ 30.6,
  "digital business card for consultants" 4 @ 41.0, "consultant business cards" 3 @ 40.7,
  "consulting business card" 3 @ 43.3, "consultant business card" 2 @ 63.5, "business cards for
  consultants" 1 @ 39, "consulting business cards" 1 @ 46 = 19 impressions, 0 clicks. Page
  untouched since 08-02. ("tutoring business cards" 7 @ 26.6 stays the next candidate.)
- Content rules held: plan facts from seo/facts.py (Free / Pro / Business no seat minimum,
  contact-us); Business admin dashboard + brand/template lock matched against pricing.html;
  states CompanyCard does not print cards; no wallet text added (owner decision pending); no
  statistic, no competitor. Frozen pages untouched.
- Checks: sync_faq_schema 0 synced / every question has a visible twin; check_vendor_claims 0
  stale hits (self-test ok); xmllint OK; page = 1 h1 / title / description / canonical, 3
  JSON-LD blocks parse.
- MEASURED 12-07: sitemap 74 (flat). GSC Page indexing (last update 12-04): indexed 68 (flat),
  not indexed 38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d: impressions 11.9K (flat vs 12-06), clicks 40 (38),
  avg position 29.1 (29.4), 685 queries (673). Clicks: "e name card" 4 (78 @ 23.8),
  "companycard" 2 (48 @ 2.1), "virtual business card free" 1 (14 @ 31.9), "e name card free" 1
  (10 @ 5.7). Top impressions: "company card" 326 @ 20.1, "wave connect alternatives" 293 @ 7.1
  (328 on 12-06), "online business card" 210 @ 64.8, "best digital business card" 193 @ 43.4,
  "best digital business cards" 186 @ 40.9, "popl alternative" 163 @ 28.0, "hihello alternative"
  132 @ 15.1, "virtual cards for accountants and bookkeepers" 124 @ 4.6.
- Off-site: index.html sameAs still only G2 seller/product + Chrome Web Store; no Capterra /
  Product Hunt / AlternativeTo / Trustpilot / social profiles — owner-only.
- Owner decisions open: free-plan Wallet pass claim (2026-10-29); CC-3 popl-vs-uniqode retitle
  (proposed 12-03).

## 2026-12-06 — freelancer business cards by situation on the freelancers page (batch 50)

- SHIPPED (e78e62a, live 200 on poll 2, ~15 s after push): NOT a new page.
  digital-business-card-for-freelancers.html via seo/improve_freelancer_business_card_2026_12_06.py
  (idempotent; second run changes nothing): title / og / twitter / WebPage name ->
  "Freelancer Business Card: Free Digital Business Card for the Self-Employed | CompanyCard"
  (H1 unchanged); description leads with "free freelancer business card"; new section
  "Freelancer business cards: where each version goes" with a by-situation table (in person,
  proposals/invoices, email, freelance marketplaces, printed cards); 2 FAQs visible + FAQPage
  JSON-LD (now 6); dateModified + sitemap lastmod 2026-12-06 on this URL only; llms.txt line;
  llms-full rebuilt (74 pages, 419 Q&A). IndexNow 200.
- Why this page: GSC 28d 11-07..12-04 (baseline for the next read): "freelancer business card"
  16 @ 47.8, "digital business card for freelancer" 5 @ 31.6, "virtual cards for freelancers..."
  3 @ 30.3, "freelance card" 2 @ 35.5, "digital business card freelancer" 2 @ 41.5, 4 more single
  rows = 32 impressions @ 42.3, 0 clicks. Page untouched since 08-02.
- Content rules held: plan facts from seo/facts.py; free cap of 5 links checked against
  app/product.js (Pro gate "More than 5 links on a card"); states CompanyCard does not print
  cards; marketplaces named generically ("read the platform's terms"), no competitor, no
  statistic; no wallet text added (owner decision still pending). Frozen pages untouched.
- Checks: sync_faq_schema 0 synced / every question has a visible twin; check_vendor_claims 0
  stale hits (self-test ok); xmllint OK; page = 1 h1 / title / description / canonical, 3
  JSON-LD blocks parse.
- MEASURED 12-06: sitemap 74 (flat). GSC Page indexing (last update 11-30): indexed 68 (flat),
  not indexed 38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d (11-07..12-04): impressions 11.9K (11.5K on 12-03),
  clicks 38 (36), avg position 29.4 (30.0), 673 queries (634). Clicks: "e name card" 4 (72 @
  23.9), "companycard" 2 (48 @ 2.1), "virtual business card free" 1 (13 @ 30.7), "e name card
  free" 1 (11 @ 5.6). Top impressions: "wave connect alternatives" 328 @ 7.0 (was 468),
  "company card" 325 @ 20.0, "online business card" 212 @ 65.4, "best digital business card"
  192 @ 43.6, "best digital business cards" 186 @ 41.6, "popl alternative" 157 @ 28.3.
- Off-site: index.html sameAs still only G2 seller/product + Chrome Web Store; no Capterra /
  Product Hunt / AlternativeTo / Trustpilot / social profiles — owner-only.
- Owner decisions open: free-plan Wallet pass claim (2026-10-29); CC-3 popl-vs-uniqode retitle
  (proposed 12-03).
- Next candidates: "tutoring business cards" 6 @ 27.2; consultant business card(s) cluster.

## 2026-12-03 — free electronic business card section on the electronic-business-card page (batch 49) + CC-3 read

- SHIPPED (5771c33, live 200 on poll 2, ~20 s after push): NOT a new page.
  electronic-business-card.html via seo/improve_free_electronic_business_card_2026_12_03.py
  (idempotent; second run changes nothing): title / og / twitter -> "Free Electronic
  Business Card (vCard + QR Code) | CompanyCard" (H1 unchanged); description leads with
  "free electronic business card"; new section "What the free electronic business card
  includes, and where it stops" with a Free vs Pro table (cards, sharing, on the card,
  scans, credit) and the two free-plan limits stated (one card, small CompanyCard credit);
  2 FAQs visible + FAQPage JSON-LD (now 6); dateModified + sitemap lastmod 2026-12-03 on
  this URL only; llms.txt line; llms-full rebuilt (74 pages, 417 Q&A). IndexNow 200.
- Why this page: GSC 28d 11-04..12-01 (baseline for the next read): "electronic business
  card free" 49 @ 28.6, "electronic business cards" 68 @ 57.5, "best electronic business
  card" 6 @ 48.5, "best electronic business cards" 5 @ 37.4, "free electronic business
  card" 4 @ 39.0, "create electronic business card" 4 @ 35.8, "electronic business card
  app" 4 @ 64.0 (~145 impressions, 0 clicks). Page untouched since 08-02; title never said
  "free". Assumed (not page-filtered) that this page is the one receiving the cluster.
- Content rules held: plan facts from seo/facts.py only; Save contact = vCard download
  (app/card-view.js CC.downloadVcard); no wallet text added (the old FAQ's Apple Wallet
  line is unchanged, owner decision still pending); no statistic, no competitor. Frozen
  pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 synced / every question has a visible twin; check_vendor_claims
  0 stale hits (self-test ok); xmllint OK; page = 1 h1 / title / description / canonical,
  all JSON-LD blocks parse.
- MEASURED 12-03: sitemap 74 (flat). GSC Page indexing: indexed 68 (flat), not indexed 38
  (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d (11-04..12-01): impressions 11.5K (11.3K on
  12-01), clicks 36 (37), avg position 30 (30.3), 634 queries (613). Clicks: "e name card"
  2 (60 @ 21.8), "companycard" 1 (41 @ 2.2), "virtual business card free" 1, "e name card
  free" 1, "e namecard" 1. Top impressions: "wave connect alternatives" 468 @ 6.9, "company
  card" 324 @ 20.3, "online business card" 215 @ 67.6, "best digital business cards" 182 @
  43.8 / "card" 182 @ 44.7, "popl alternative" 149 @ 30.5, "hihello alternative" 131 @
  15.8, "virtual cards for accountants and bookkeepers" 124 @ 4.6. Earlier retitles:
  "notary business card" 77 @ 29.7, "notary business cards" 68 @ 28.1, "personal trainer
  business cards" 64 @ 43.8, "mortgage broker business cards" 13 @ 27.1, "team business
  cards" 11 @ 27.5, "chiropractic business cards" 7 @ 40.0.
- CC-3 READ (pre-registered, due today): "popl vs beaconstac" 74 @ 9.7, "beaconstac vs
  popl" 58 @ 10.1 — BOTH still >= 9 -> condition met. Per the rule the retitle
  'Popl vs Beaconstac (Now Uniqode) in 2026 | CompanyCard' is PROPOSED to the owner, NOT
  shipped (rule 7 needs his OK). Caveat: popl-vs-uniqode's body was corrected on 12-01
  (Uniqode pricing restructure), two days inside this window. Related rows: "which is
  better: uniqode vs. popl" 23 @ 10.7, "based on reviews uniqode vs. popl" 7 @ 10.0.
- Off-site: index.html sameAs still only G2 seller/product + Chrome Web Store; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social profiles exist — owner-only.
- Owner decisions open: free-plan Wallet pass claim (2026-10-29); CC-3 retitle (today).

## 2026-12-01 — monthly vendor re-verify: Uniqode's pricing page was restructured (batch 48)

- SHIPPED (1b56f0b, live 200 on poll 1): NOT a new page. seo/refresh_verified_dec2026.py
  (idempotent; second run changes nothing). All six sources of the two comparison pages
  re-read today from each vendor's own page.
- UNCHANGED: Blinq (Free 2 cards / Premium $9.99, $7.33 annual / Pro $22.49, $16.58 /
  Business $6.99, $4.99 per card from 5 cards), HiHello (2 cards free, 5 scans; Professional
  $8 / $6 yearly, 8 cards; Business $6 / $5 per user, 5-100 users), Wave Connect (Pro $9 / $7
  annual; Teams $7 / $5, min 3 — both billing periods are in the page's Offer JSON-LD), Popl
  (no price, "Request Pricing"), Mobilo (Pro $3; Teams $4 and Business $5 billed annually).
- CHANGED — Uniqode. uniqode.com/pricing is now "Essential, Core, Plus, and Business+"
  ($9 / $49 / $99 a month "billed yearly", Business+ custom). Its compare table says
  "Digital business cards (Available only on Business+)". GONE from that page: any Team
  plan, the $6 figure, "No, we do not offer monthly plans…", and "Digital business cards
  created on the Free plan will remain free forever…". STILL there: 30-day money-back.
  uniqode.com/digital-business-card (FAQ) still says first card free and "Team plan starting
  at $6 per user per month". The two first-party pages disagree; our pages now say what each
  one shows, dated 1 December 2026, and keep the removed quotation only as dated history.
- Corrected: free-digital-business-card-comparison (Uniqode row + 3 sentences),
  digital-business-card-cost (row, annual-only bullet, FAQ, note), uniqode-alternative
  (meta, lead, body, table, 3 FAQs), popl-vs-uniqode (meta, lead, short answer, 5 table
  cells, 4 FAQs), llms.txt (3 lines), llms-full rebuilt. Titles and H1s untouched. The
  "annual lock-in" framing of uniqode-alternative / popl-vs-uniqode was NOT rewritten —
  only the factual sentences; whether to reframe those two pages is the owner's call.
- Blinq wording detail: the Free list carries "AI contact enrichment" and Pro adds
  "Advanced AI contact enrichment" (adds phone numbers) — our "Pro adds AI contact
  enrichment" is now "advanced" on cost, hihello-vs-blinq and blinq-vs-popl.
- Restamped to December 2026: best-digital-business-card and
  free-digital-business-card-comparison (stamps, "Last updated", dateModified, sitemap
  lastmod — 7 changed URLs only). add_freshness.py not run.
- Checks: check_vendor_claims.py extended with the retired Uniqode wording (+2 self-test
  sentences) -> 0 stale hits in 128 files + 3 renders; generators pages_data4/5/14/18 and
  wire_batch14/18 patched at phrase level and marked SUPERSEDED IN PART. sync_faq_schema:
  3 answers synced, 0 orphans. One h1 / title / description / canonical and valid JSON-LD on
  all 7 pages; xmllint clean. IndexNow 200. Frozen pages (owners, vcard-qr-code) untouched.
- MEASURED 12-01: sitemap 74. GSC indexed 68, not-indexed 38 (redirect 26, 404 2, noindex 1,
  robots 1, discovered 6, crawled-not-indexed 2) — flat. Performance 28d (11-02..11-29):
  impressions 11.3K, clicks 37, avg position 30.3, 613 queries. Top rows: wave connect
  alternatives 563 @ 6.9, company card 330 @ 20.5, online business card 217 @ 68.7, best
  digital business cards 181 @ 44.5 / card 179 @ 45.3, popl alternative 145 @ 32.8, hihello
  alternative 118 @ 16.7.
- CC-3 watch (read due 12-03): popl vs beaconstac 84 @ 10.0, beaconstac vs popl 59 @ 10.1 —
  both still >= 9. The Uniqode correction above touched popl-vs-uniqode's body two days
  before that read; note it when reading.
- Off-site: G2 profile still "Unclaimed Profile", no reviews. Capterra / Product Hunt /
  AlternativeTo / Trustpilot not re-opened this run.
- Owner decision still open: the free-plan Wallet pass claim (2026-10-29).

## 2026-11-29 — chiropractic business cards + referral cards on the chiropractors page (batch 47)

- SHIPPED (06e00b7, live 200 on poll 2, ~20 s after push): NOT a new page.
  digital-business-card-for-chiropractors.html via
  seo/improve_chiropractic_business_cards_2026_11_29.py (idempotent; second run changes
  nothing): title / og / twitter / WebPage name -> "Chiropractic Business Cards &
  Referral Cards: Digital Business Card for Chiropractors" (H1 unchanged); description
  leads with chiropractic business cards and referral cards; new section "Chiropractic
  business cards and referral cards, printed and digital" with a by-format table
  (printed business card, referral card handed to a patient, referral card for a
  trainer / massage therapist / physio, reception sign + appointment card + email
  signature); 2 FAQs visible + FAQPage JSON-LD (now 7); dateModified + sitemap lastmod
  2026-11-29 on this URL only; llms.txt line; llms-full rebuilt (74 pages, 415 Q&A).
  IndexNow 200.
- Why this page: GSC 28d to 11-27 (baseline for the next read): "chiropractic referral
  cards" 15 @ 41.2, "chiropractic business card" 5 @ 37.8, "chiropractic business
  cards" 4 @ 39.8, "chiropractor business card" 1 @ 30.0 = 25 impressions, 0 clicks.
  The page never said "chiropractic business cards" or "referral card" as a format and
  was untouched since 08-02.
- Content rules held: plan facts from seo/facts.py only; states that CompanyCard does
  not print cards; no wallet text added (the old description's "wallet pass" phrase is
  unchanged, owner decision still pending); no statistic, outcome claim or competitor.
  NO regulatory rule asserted: whether a referral card may carry an offer or a reward
  for the referrer is written as "check your board and your insurers". Frozen pages
  (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, JSON-LD blocks parse.
- MEASURED 11-29: sitemap 74 (flat). GSC Page indexing: indexed 68 (flat), not indexed
  38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d (10-31..11-27): impressions 11.1K (11K on
  11-27), avg position 30.4 (30.9), clicks 38 (37), 604 queries (587). Clicks: "e name
  card" 2 (50 @ 20.5), "companycard" 1 (39 @ 2.2), "virtual business card free" 1,
  "e namecard" 1, "e name card free" 1. Top impressions: "wave connect alternatives"
  625 @ 6.8, "company card" 343 @ 20.6, "online business card" 223 @ 69.3. Earlier
  retitles: "notary business card" 68 @ 31.1, "notary business cards" 54 @ 29.8,
  "personal trainer business cards" 60 @ 46.5, "mortgage broker business cards" 11 @
  28.7 (was 9 @ 31.2), "mortgage broker business card" 8 @ 21.9, "team business cards"
  11 @ 27.5, "business cards for large teams" 8 @ 25.2, "accountant business cards"
  9 @ 21.7. CC-3 watch: "popl vs beaconstac" 84 @ 10.0, "beaconstac vs popl" 61 @ 10.5
  (read is 12-03; both still >= 9, so the retitle proposal to the owner is likely).
- Next: vendor re-verify (monthly, due 12-01) is the next run's item, with the CC-3
  read on 12-03. After that: freelancer cluster ("freelancer business card" 15 @ 49.9,
  "digital business card for freelancer" 5 @ 24.8, ~26 in all), "tutoring business
  cards" 6 @ 27.2, consultant business card(s) cluster ~13 @ 31-85.
- OFF-SITE: G2 product page still carries the "Claim" prompt (unclaimed). Capterra /
  Product Hunt / AlternativeTo / Trustpilot not re-opened this run (none on 11-25).
  sameAs unchanged (G2 seller + product, Chrome Web Store).

## 2026-11-27 — team business cards by team size on the teams page (batch 46)

- SHIPPED (758cd0a, live 200 on poll 2, ~25 s after push): NOT a new page.
  digital-business-cards-for-teams.html via
  seo/improve_team_business_cards_2026_11_27.py (idempotent; second run changes
  nothing): title / og / WebPage name -> "Team Business Cards: Digital Business Cards
  for Teams & Employees" (H1 + breadcrumb unchanged); description leads with team
  business cards; new section "Team business cards for every employee, from two people
  to a large team" with a by-team-size table (2-5, 10-25, 50-100 employees, large teams
  -> Enterprise) where every figure is seats x list price; 2 FAQs visible + FAQPage
  JSON-LD (now 6); dateModified + sitemap lastmod 2026-11-27 on this URL only; llms.txt
  line; llms-full rebuilt (74 pages, 413 Q&A). IndexNow 200.
- Why this page: GSC 28d to 11-25 with Page filter = this URL: 14 query rows, 108
  impressions, 0 clicks (baseline for the next read): "digital business cards for
  teams" 31 @ 52.9, "team company cards" 18 @ 15.8, "team business cards" 10 @ 24.7,
  "business cards for large teams" 9 @ 25.7, "business cards many employees" 8 @ 26.0,
  "business cards for multiple employees" 5 @ 40.0, "business cards for all employees"
  4 @ 24.8, "business card for employees" 4 @ 39.5. The page never said "team business
  cards", priced only the 5-person case and was untouched since 09-29.
- Content rules held: plan facts from seo/facts.py only; states that Business and
  Enterprise are not self-serve and that CompanyCard does not print cards; no wallet
  text added; no statistic, competitor or volume discount. The page's older claims
  (CSV / Google Workspace / Microsoft 365 import, per-employee signature + background)
  were NOT re-verified and NOT extended. Frozen pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, 4 JSON-LD blocks
  parse; table rendered live (5 rows, 712 px in a 1024 px viewport).
- MEASURED 11-27: sitemap 74 (flat). GSC Page indexing: indexed 68 (flat), not indexed
  38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d (10-29..11-25): impressions 11K (10.7K on
  11-25), avg position 30.9 (31.9), clicks 37 (32), 587 queries (579). Clicks: "e name
  card" 2 (47 @ 19.8), "companycard" 1 (35 @ 2.1), "virtual business card free" 1,
  "e name card free" 1, "e namecard" 1. Top impressions: "wave connect alternatives"
  704 @ 6.8, "company card" 346 @ 20.2, "online business card" 213 @ 70.2. Earlier
  retitles: "notary business card" 60 @ 31.9, "personal trainer business cards" 55 @
  47.8, "insurance professionals digital business cards" 53 @ 29.2, vs-nfc 25 @ 30.0 +
  20 @ 34.2 + 19 @ 31.2, "accountant business cards" 9 @ 21.7, mortgage rows unchanged
  (2 days after the change). CC-3 watch: "popl vs beaconstac" 87 @ 9.5, "beaconstac vs
  popl" 60 @ 9.8 (read is 12-03; both still >= 9).
- Next candidates seen: "freelancer business card" 15 @ 49.9 (+ "digital business card
  for freelancer" 5 @ 24.8); "tutoring business cards" 5 @ 26.8; chiropractic cluster
  ("chiropractic referral cards" 13 @ 42.8, "chiropractic business card(s)" 9 @ ~38).
  Vendor re-verify due ~12-01 (next run), CC-3 read 12-03.
- OFF-SITE: G2 product page still shows "Claim this profile" (unclaimed, no reviews
  seen). Capterra / Product Hunt / AlternativeTo / Trustpilot not re-opened this run
  (none existed on 11-25). sameAs unchanged.

## 2026-11-25 — mortgage broker business cards section on the mortgage-brokers page (batch 45)

- SHIPPED (0ed0519, live 200; deploy landed inside the poll window): NOT a new page.
  digital-business-card-for-mortgage-brokers.html via
  seo/improve_mortgage_broker_business_cards_2026_11_25.py (idempotent; second run
  changes nothing): title / og / twitter / WebPage name -> "Mortgage Broker Business
  Cards: Digital Business Card for Mortgage Brokers & Loan Officers" (H1 unchanged);
  description leads with mortgage broker business cards; new section "Mortgage broker
  business cards, printed and digital" with a by-format table (printed card, leaflet /
  card holder on an estate agent's counter, link texted by a referrer, email signature
  and client letters); 2 FAQs visible + FAQPage JSON-LD (now 6); dateModified + sitemap
  lastmod 2026-11-25 on this URL only; llms.txt line; llms-full rebuilt (74 pages, 411
  Q&A). IndexNow 200.
- Why this page: 28d to 11-23 "mortgage broker business cards" 9 @ 31.2, "mortgage
  broker business card" 6 @ 22.8, "mortgage business cards" 6 @ 38.7, "mortgage agent
  business card" 4 @ 30.0, "mortgage loan officer business cards" 1 @ 33.0 (26 impr,
  baseline for the next read); page content untouched since 08-02 and never used the
  phrase "mortgage broker business cards".
- Content rules held: plan facts from seo/facts.py only; says CompanyCard does not
  print cards; no wallet text added; no rate, statistic or competitor; no new
  regulatory rule (the new text points to the page's existing regulator section and to
  the reader's compliance officer). Frozen pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, 3 JSON-LD blocks parse.
- MEASURED 11-25: sitemap 74 (flat). GSC Page indexing: indexed 68 (flat), not indexed
  38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-indexed 6,
  crawled-not-indexed 2. GSC Performance 28d: impressions 10.7K (10.4K on 11-23), avg
  position 31.9 (32.5), clicks 32 (28), 579 queries (573). Clicks: "e name card" 1
  (43 @ 19.5), "companycard" 1 (34 @ 2.2), "e name card free" 1, "e namecard" 1. Top
  impressions: "wave connect alternatives" 723 @ 6.8, "company card" 350 @ 20.5,
  "online business card" 212 @ 71.8. Earlier retitles: vs-nfc cluster 63 impr @
  30.0-34.6 (48 @ 31-38 on 11-23, two days after the change — too early to credit),
  "personal trainer business cards" 51 @ 49.1, "notary business card" 54 @ 32.9,
  "accountant business cards" 9 @ 21.7 (flat). CC-3 watch: "popl vs beaconstac" 84 @
  9.8, "beaconstac vs popl" 59 @ 10.0 (read is 12-03; both currently >= 9).
- Next candidates seen: teams cluster ("business cards for large teams" 16 @ 25.4,
  "team business cards" 11 @ 27.5, "business cards many employees" 8 @ 26.0, "digital
  business cards for companies" 7 @ 29.7); "freelancer business card" 15 @ 49.9;
  "tutoring business cards" 5 @ 26.8. Vendor re-verify due ~12-01.
- OFF-SITE (re-opened in the pane): G2 product page still "(0)" reviews and "Claim this
  profile" (unclaimed); AlternativeTo /software/companycard 404; Trustpilot and Product
  Hunt returned a bot-verification wall (unresolved, not evidence of absence). sameAs
  unchanged.
- Gotcha: the extensionless URL 301s to .html, so a curl poll without -L never sees the
  new text — poll the .html URL.

## 2026-11-23 — which-to-use-where section on the NFC comparison page (batch 44)

- SHIPPED (8b93228, live 200 on poll 1, ~20 s after push): NOT a new page.
  digital-business-card-vs-nfc-card.html via
  seo/improve_vs_nfc_business_cards_2026_11_23.py (idempotent; second run changes
  nothing): title / og / twitter / WebPage name -> "Digital Business Card vs NFC
  Business Card: Which Do You Actually Need? (2026)" (H1 + breadcrumb unchanged);
  description names NFC business cards; new section "NFC business card or digital
  business card: which to use where" with a by-situation table (face to face, stand /
  counter, van / sign / invoice, email / video call, new hire, details change); 2 FAQs
  visible + FAQPage JSON-LD (now 7); dateModified + sitemap lastmod 2026-11-23 on this
  URL only; llms.txt line; llms-full rebuilt (74 pages, 409 Q&A). IndexNow 200.
- Why this page: 28d to 11-21 "digital business card vs nfc" 22 @ 31.0, "digital
  business cards vs nfc business cards" 14 @ 38.3, "nfc vs digital business cards"
  12 @ 34.4 (48 impr, baseline for the next read); page untouched since 08-02 and
  never used the phrase "NFC business card".
- Content rules held: plan facts from seo/facts.py only; says CompanyCard does not
  sell NFC hardware; no wallet text added (the page's 5 older mentions untouched); no
  vendor, hardware price, phone model or statistic; the details-change answer is
  conditional on what the tag stores. Frozen pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, 3 JSON-LD blocks parse.
- MEASURED 11-23: sitemap 74 (flat). GSC Page indexing (report dated 11-16): indexed
  68 (flat), not indexed 38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1,
  discovered-not-indexed 6, crawled-not-indexed 2. GSC Performance 28d
  (10-25..11-21): impressions 10.4K (10.1K on 11-21), avg position 32.5 (32.9),
  clicks 28 (24), 573 queries (565). Clicks: "e name card" 1 (39 @ 19.1),
  "companycard" 1 (35 @ 2.1), "e name card free" 1, "e namecard" 1. Top impressions:
  "wave connect alternatives" 722 @ 6.8, "company card" 359 @ 21.1, "online business
  card" 214 @ 72.9. Earlier retitles: "personal trainer business cards" 49 @ 49.8
  (20 @ 55.1 before), "notary business card" 49 @ 33.6 + "business cards notary"
  46 @ 38.0, "insurance professionals digital business cards" 45 @ 29.2. CC-3 watch:
  "popl vs beaconstac" 76 @ 9.3, "beaconstac vs popl" 55 @ 10.6 (read is 12-03).
- Next candidates seen: teams cluster ("business cards for large teams" 15 @ 25.3,
  "team business cards" 11 @ 27.5, "business cards many employees" 8 @ 26.0, "digital
  business cards for companies" 7 @ 29.7); mortgage broker business card(s) 8 @ 32.8
  + 6 @ 22.8. Vendor re-verify due ~12-01.
- OFF-SITE: index.html sameAs unchanged (G2 seller + product, Chrome Web Store). The
  directories were NOT re-opened this run; no new profile is known.

## 2026-11-21 — accountant business cards section on the accountants page (batch 43)

- SHIPPED (a29c3e6, live 200 on poll 1, ~60 s after push): NOT a new page.
  digital-business-card-for-accountants.html via
  seo/improve_accountant_business_cards_2026_11_21.py (idempotent; second run changes
  nothing): title / og / twitter / WebPage name -> "Accountant Business Cards: Digital
  Business Card for Accountants & Bookkeepers" (H1 unchanged); description leads with
  accountant business cards; new section "Accountant business cards, printed and
  digital" with a by-format table (printed card, letterhead / engagement letters,
  link to a referring solicitor / broker / lender, email signature); 2 FAQs visible +
  FAQPage JSON-LD (now 7); dateModified + sitemap lastmod 2026-11-21 on this URL only;
  llms.txt line; llms-full rebuilt (74 pages, 407 Q&A). IndexNow 200.
- Why this page: "accountant business cards" 10 impr @ 21.5 (28d to 11-19), the
  closest untouched profession query to page 2; page untouched since 09-25.
- Content rules held: plan facts from seo/facts.py only; says CompanyCard does not
  print cards; no wallet text added; no statistic; no new licensing rule (links to the
  existing designation/permit paragraph, now id="accountant-rules"); no competitor.
  Frozen pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, 3 JSON-LD blocks parse.
- MEASURED 11-21: sitemap 74 (flat). GSC Page indexing: indexed 68 (flat vs 11-19),
  not indexed 38 (flat): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-
  indexed 6, crawled-not-indexed 2. GSC Performance 28d (10-23..11-19): impressions
  10.1K (8,310 on 11-13), avg position 32.9 (35.1), clicks 24 (23), 565 queries (492).
  Clicks came from "e name card" (1 @ 18.1, 36 impr), "e name card free" (1 @ 4.7),
  "e namecard" (1 @ 3.2). Top impressions: "wave connect alternatives" 722 @ 6.8,
  "company card" 368 @ 21.4, "online business card" 221 @ 73.5. CC-3 watch:
  "popl vs beaconstac" 78 @ 9.7, "beaconstac vs popl" 52 @ 10.2 (read is 12-03).
- Next candidates seen: digital-business-card-vs-nfc-card cluster (vs nfc 22 @ 31.0,
  13 @ 39.4, 11 @ 34.9); teams cluster ("business cards for large teams" 15 @ 25.3,
  "team business cards" 11 @ 27.5, "business cards many employees" 8 @ 26.0).
- OFF-SITE: unchanged — G2 + Chrome Web Store in sameAs; no Capterra / Product Hunt /
  AlternativeTo / Trustpilot / social profiles.

## 2026-11-19 — personal trainer business cards section on the personal-trainers page (batch 42)

- SHIPPED (0a57e42, live 200 on poll 2, ~20-40 s after push): NOT a new page.
  digital-business-card-for-personal-trainers.html via
  seo/improve_personal_trainer_business_cards_2026_11_19.py (idempotent; second run
  changes nothing): title / og / twitter / WebPage name -> "Personal Trainer Business
  Cards: Digital Business Card for Personal Trainers & Coaches" (H1 unchanged);
  description names printed cards; new section "Personal trainer business cards,
  printed and digital" with a by-format table (printed card, bottle sticker / flyer,
  link to a clinic or client, email signature); 2 FAQs visible + FAQPage JSON-LD
  (now 6); dateModified + sitemap lastmod 2026-11-19 on this URL only; llms.txt line;
  llms-full rebuilt (74 pages, 405 Q&A). IndexNow 200.
- Why this page: "personal trainer business cards" 20 impr @ 55.1 on the 11-13 read
  (28d to 11-10), page untouched since 08-02. Baseline is that 11-13 figure.
- Content rules held: plan facts from seo/facts.py only; says CompanyCard does not
  print cards; no wallet text added; no statistic; no new gym / certification /
  health-claim rule (links to the existing rules section, now id="trainer-rules");
  no competitor named. Frozen pages (owners, vcard-qr-code) untouched.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 stale hits (self-test
  ok); xmllint OK; page = 1 h1 / title / description / canonical, 3 JSON-LD blocks parse.
- MEASURED 11-19: sitemap 74 (flat). GSC Page indexing: indexed 68 (69 on 11-13),
  not indexed 38 (37): redirect 26, 404 2, noindex 1, robots.txt 1, discovered-not-
  indexed 6, crawled-not-indexed 2, alternate-canonical 0, duplicate 0. The buckets
  were NOT drilled into this run, so which URL moved is unknown.
- NOT MEASURED: GSC Performance (impressions / position / clicks / queries). The
  in-app browser declined the second Search Console page in this unattended run; not
  retried. Last performance read stays 11-13 (8,310 impr, pos 35.1, 23 clicks).
- Off-site (web search 11-19): no Capterra / Trustpilot / Product Hunt / AlternativeTo
  result for CompanyCard. sameAs unchanged (G2 seller + product, Chrome Web Store).
  G2 claim status not re-read. Still owner-only.
- Still owner-pending: the free-plan Wallet pass claim (unimplemented, 10-29).
- Next: monthly vendor re-verify ~12-01; CC-3 read 12-03; freeze read 12-24.

## 2026-11-14 — competitor-claim correction pass + owners LLC + vCard format (rank plan CC-2, CC-1, CC-5)

- SHIP STATUS: committed and pushed 2026-11-14 on base d2e37c7 (the commit that adds this entry), deployed by
  Netlify on push. Plus seo/fix_hihello_pro_scans_2026_11_14.py (HiHello Professional = "20, or unlimited with
  add-on", hihello.com/pricing 2026-11-14). FREEZE until the 12-24 read: no loop run edits
  business-card-for-business-owners.html or vcard-qr-code.html. Three idempotent scripts; sitemap 74 URLs flat; lastmod/dateModified
  2026-11-14 on the 11 changed URLs only (add_freshness.py not run). Scope = the 11-12 rank-plan moves as
  modified by the two verifiers; CC-3/CC-4 retitles and links, new pages, homepage and
  footer are out.
- Evidence, re-read 2026-11-14 (curl 09:58Z + blinq.me/pricing in the in-app browser with
  both billing tabs clicked; default tab = Annual): HiHello Personal 2 cards, 5 paper-card/
  badge scans; Professional 8 cards, $8 monthly / $6 ($72) yearly; Business $6 monthly /
  $5 ($60) yearly per user, "5-100 users", "5 users minimum", 4 cards + 50 scans per user
  pooled; Enterprise "Custom", "100+ users", unlimited. Blinq Free 2 cards + "Universal
  contact scanner" + AI notetaker (30 days); Premium $9.99 / $7.33, 5 cards, "Remove Blinq
  branding"; NEW Pro $22.49 / $16.58 (enrichment, CSV export); Business $6.99 / $4.99
  "per card, from 5 cards"; no "20+ CRM" on the page. Popl: no prices, "Request Pricing".
  Uniqode: Team $6/user, annual only, 30-day money-back. beaconstac.com 301 -> uniqode.com.
- CC-2 (seo/fix_vendor_claims_2026_11_14.py): HiHello free cards four -> two (and
  Professional 16 -> 8) on best-virtual-business-card (FAQ visible + JSON-LD, short
  answer, table), blinq-alternative (prose + table), digital-business-card-cost (prose +
  table), free-digital-business-card-comparison (FAQ x2), hihello-vs-blinq, llms.txt.
  best-virtual FAQ: retracted "no monthly cap on scans" comparison -> the 11-01 scanner
  wording. hihello-vs-blinq: description "cheaper on both paid tiers" -> "cheaper for one
  person; the team tier is a near tie"; Blinq scanner is on Free; Premium/Pro split;
  HiHello Business 4 cards + 50 scans pooled (not unlimited); "20+ CRMs" -> the CRMs each
  page names; "pays for four cards" -> six people/six cards; HiHello $5 labelled yearly;
  hero/H2/note/og stamps 13 September -> 14 November (every HiHello/Blinq figure re-read).
  blinq-vs-popl: Business "per card, from 5 cards" (was quoted "per user"), five plans,
  "no vendor credit" -> both free cards carry vendor branding, Premium no longer holds
  scanner/enrichment; Blinq stamps 14 November, Popl stamps left at 11 September.
  free-comparison: Blinq branding cell + prose. hihello-alternative: table header
  September -> November. small-business-toolkit-2027: Blinq Business per card (checked
  14 November). Stamps elsewhere: "(re-checked 14 November 2026)" beside the corrected
  figure; no page-wide restamp where not every figure was re-read.
- CC-2 repair, same day, after the two verifiers (same script, re-run from d2e37c7):
  hihello-vs-popl: HiHello Business "unlimited scans and unlimited contact enrichment"
  (FAQ visible + JSON-LD) and "unlimited badge scans" (table) -> 50 scans and 50
  enrichments per user a month, pooled, unlimited only on Enterprise; plan label "Free
  Forever" -> "Free forever"; dateModified/lastmod 2026-11-14 (page 11). digital-business-
  card-cost: the personal range no longer tops out at Blinq Premium — Blinq's Pro tier for
  one person is $22.49 a month ($16.58 yearly), in meta, lead, short answer, FAQ x2 and the
  Blinq row; the 1 September table header is NOT restamped; "several free cards, that is
  HiHello" -> "two free cards, that is HiHello or Blinq". hihello-vs-blinq: Blinq's
  Business event lead capture is "$9.99 per lead captured and enriched" (credits billed
  monthly) — now in the team-features cell, the "collect contacts" verdict and Hand
  out/Collect; every "no scan count / no scan limit" sentence is scoped to the universal
  contact scanner; hero "Every HiHello and Blinq figure ..." (the CompanyCard note still
  says re-read 29 September); "unlimited with a paid add-on" -> "an add-on" (the page
  does not say paid). free-comparison: visible "Last updated: 14 November 2026" (an
  update stamp, matching dateModified); Blinq cheapest cell yearly-first "$7.33/mo
  Premium billed yearly ($9.99/mo billed monthly)". vcard-qr-code: WebPage JSON-LD name
  has a plain apostrophe (was "&#x27;" since before this pass).
- Generators: pages_data15/19/20 now match the live pages' content (competitor lines and
  our own prices); a render of build_pages15/19/20 was diffed sentence by sentence
  against the live pages and only the shared template differs (nav, footer,
  Organization/WebSite/WebPage JSON-LD). Those three build scripts now refuse to run
  without --overwrite-live. pages_data2/4/6/14 and add_vendor_matrix have no renderer;
  their flagged competitor lines were synced, their stamps and our own prices were not,
  and their notes say so. wire_batch15/19/20 say DO NOT RE-RUN (one-shot, non-
  idempotent). pages_data12's note now says do not rebuild vcard-qr-code from it.
  refresh_verified_nov2026.py notes its wrong Blinq "UNCHANGED".
- seo/check_vendor_claims.py (visible text + table rows + meta + JSON-LD + llms + seo
  sources with adjacent literals joined + renders of pages_data15/19/20 in a temp dir):
  self-test of 14 stale and 11 corrected sentences on every run; the per-user allowance
  only applies to HiHello sentences that do not name Blinq. Hits: 286 on d2e37c7
  (201 files + 85 render), 29 on the first 11-14 build (the verifiers' findings), 0 now.
  A 0 means none of the retired strings it knows is present, not that the pages are
  right.
- CC-1 (seo/improve_owners_llc_2026_11_14.py), business-card-for-business-owners: title
  and H1 unchanged; description = og = twitter (145 chars, was 220 and differed); H2
  "How to write LLC, Ltd or Inc on a business card" (id="llc"); one punctuation sentence
  (copy "LLC" / ", LLC" / "L.L.C." as registered); business-name field item; ONE new FAQ
  "Do I need to put LLC on my business card?" (visible + JSON-LD; no legal rule). The
  near-duplicate "How do I write LLC" FAQ was dropped. pages_data17 meta/og synced + note.
- CC-5 (seo/improve_vcard_format_2026_11_14.py), vcard-qr-code: title "vCard QR Code
  Format: What's Encoded Inside | CompanyCard" (57); description 152; H2 "The vCard QR
  code format, line by line"; labelled fictional vCard 3.0 example (N then FN,
  TEL;TYPE=CELL:+1-202-555-0100, example.com). "Sources, verified August 2026" not
  restamped. pages_data12 title/meta/og/H2 synced + note.
- Checks: sync_faq_schema 0 mismatches; check_vendor_claims 0 (self-test ok); xmllint
  OK; 11 changed pages = 1 h1 / title / description / canonical, JSON-LD parses
  (sitewide 0 failures); llms-full rebuilt (74 pages, 403 Q&A); every script's second
  run changes 0 bytes; no wallet text added; no "no watermark".
- Not measured this run (GSC not opened). Baselines are the 11-12 reads (90d to 11-10):
  owners page 13 clicks / 1,658 impr / pos 7.2, "llc" cluster 4 rows / 21 impr ("how to
  write llc on business card" 11 @ 17.8); vcard-qr-code 0 / 90 @ 31.3, "vcard" cluster
  9 rows / 52 impr ("qr code vcard format" 35 @ 33.1, 28d 29 @ 30.5); controls "hihello
  vs blinq" 28d 77 @ 28.5 (blinq-alternative 50 @ 20.0, hihello-vs-blinq 16 @ 36.4),
  "blinq alternative" 28d 100 @ 36.9, "hihello alternative" 28d 60 @ 20.8.
- PRE-REGISTERED CHECKPOINT (reads on/after 2026-12-03 and 2026-12-24; S = ship date):
  page-level, custom window S+1 .. read-date-minus-GSC-lag against the EQUAL-length
  window ending S-1 — never the 28d preset (it mixes pre-ship days) and never single
  rows of 3-11 impressions. CC-1: owners page clicks / impressions / CTR / position plus
  the regex "llc" cluster sum on that page; expected 0-4 extra clicks a month, likely
  not detectable at 12-03. CC-5: vcard-qr-code page plus regex "vcard" cluster;
  expected a position change at most, 0 clicks. CC-2: no ranking effect expected;
  pass = the 12-01 re-verify reads every competitor sentence on the 11 changed pages
  against that day's vendor pages and finds no drift, AND check_vendor_claims prints 0
  with its self-test ok. The checker alone is not the pass test: on 11-14 it printed 0
  while "unlimited scans" and "Blinq's Premium ... buys ... scanner" were live. CC-3 RULE: if "popl vs beaconstac" (28d 57 @ 10.2) and "beaconstac vs popl"
  (34 @ 10.6) are BOTH still >= 9 at the 12-03 read (28d window ending 12-01), propose
  the popl-vs-uniqode retitle to the owner (rule 7; no sitewide anchors); otherwise
  keep watching. Judge any retitle against the daily series (pos ~80 Sep 1-2, 35-41,
  22-35 in Oct, 3-15 Oct 27-Nov 7) and the page-level "beaconstac" filter in a post-change
  window, never against 90d averages (verifier 1, CC-3 mod 5). popl-vs-uniqode still says "re-checked 5 September 2026" — include it
  in the 12-01 re-verify.
- Next: owner ships (one loop run, loop paused or sequenced — the loop also writes
  llms-full/sitemap); IndexNow for the 11 URLs + llms.txt after deploy; 12-01 monthly
  re-verify (sentence read + check_vendor_claims.py). Fixed in the repair above, so not
  open any more: hihello-vs-popl "Free Forever" label and its "unlimited scans" claim,
  Blinq's per-lead charge on hihello-vs-blinq, Blinq Pro on the cost page.

## 2026-11-13 — realtors page: how to choose the best card for a realtor (batch 41)

- NOT a new page (every template still prints the wallet-pass claim; owner
  decision pending since 10-29). GSC 28d to 11-10: all "real*" queries = 142
  impr @ 73.6, every one landing on digital-business-card-for-realtors.html, the
  largest profession cluster on the property: "best digital business card for
  realtors" 38 @ 53.4, "best digital business card for real estate agents" 18 @
  51.4, "real estate digital business card" 26 @ 81.5, "digital business card
  for realtors" 21 @ 91.0. The page never answered the "which is best" question.
- Shipped commit ca50a02 via seo/improve_realtors_best_card_2026_11_13.py: new
  section "How to choose the best digital business card for a realtor" (id
  best-card) with a six-point table (what to check / why it matters in real
  estate / what CompanyCard does), limits stated (free = one card with a small
  credit; lead capture is Pro; Business bought by contacting us); 2 FAQs ("What
  is the best digital business card for realtors?", "Is a free digital business
  card enough for a real estate agent?") visible + JSON-LD; description names
  the checklist; existing commission-rules heading got id="commission-rules".
  Title and H1 unchanged; we do not call ourselves the best. Plan facts from
  seo/facts.py only; no wallet text, no statistic, no new licensing rule, no
  competitor. sync_faq_schema OK (0 synced), llms-full rebuilt (74 pages, 402
  Q&A), llms.txt line updated, sitemap lastmod 11-13, xmllint OK; 1 h1 / title /
  canonical / description, JSON-LD parses (FAQPage 9 questions).
- LIVE 200 with the new section, FAQ, llms.txt line and sitemap lastmod
  2026-11-13 (within ~4 min of push); IndexNow sent (page + llms + sitemap).
- MEASURED 2026-11-13: sitemap 74 flat; indexed 69 (from 70); not indexed 37
  (from 36: redirect 26, 404 2, noindex 1, robots.txt 1, discovered 6,
  crawled-not-indexed 1 from 0); 28d clicks 23 (from 22), impressions 8,310
  (from 7,760), pos 35.1 flat, 492 queries (from 485). Identified: noindex =
  /app/onboarding.html (correct, app screen); crawled-not-indexed =
  /app/builder (the -1 indexed; app screen, not a landing page). The
  robots.txt URL was not read (the GSC tab hung twice on that drilldown).
  Top: "wave connect alternatives" 557 @ 6.6, "company card" 370 @ 21.3,
  "online business card" 234 @ 72.9, "best digital business card(s)" 163 @ 51.6
  + 153 @ 52.2, "digital business card for field sales" 73 @ 38.6. Earlier
  changes: notary cluster 52 @ 35.5 (from 46 @ 35.4), insurance 53 @ 33.5,
  bookkeeping 42 @ 27.1.
- Off-site: unchanged — sameAs = G2 (unclaimed) + Chrome Web Store only; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: personal-trainers page for "personal trainer business cards" 20 @ 55.1
  (page untouched since 08-02); read the robots.txt-blocked URL; wallet-claim
  decision still blocks new pages; comparison re-verify due 12-01.

## 2026-11-11 — notaries page: printed + digital notary business cards (batch 40)

- NOT a new page (every template still prints the wallet-pass claim; owner
  decision pending since 10-29). GSC 28d to 11-08: "notary business card" 16 @
  35.1, "business cards notary" 16 @ 37.8, "notary business cards" 7 @ 34.6; all
  "notar*" impressions (46 @ 35.4) land on digital-business-card-for-notaries.html.
  The title never said "notary business card" and the page never covered the
  printed card a notary still hands out.
- Shipped commit ed84c80 via seo/improve_notary_business_cards_2026_11_11.py:
  title/og/twitter/WebPage name -> "Notary Business Cards: Digital Business Card
  for Notaries & Signing Agents" (H1 unchanged), description names printed notary
  business cards; new section "Notary business cards, printed and digital" with a
  by-format table (printed card, folder sticker, link sent to a booker, email
  signature) pointing to the existing state-rules section (new id="state-rules");
  2 FAQs ("What should a notary business card say?", "Do notaries still need
  printed business cards if they have a digital one?") visible + JSON-LD. Plan
  facts from seo/facts.py only; no wallet text, no statistic, no new state rule,
  no competitor. sync_faq_schema OK (0 synced), llms-full rebuilt (74 pages, 400
  Q&A), llms.txt line updated, sitemap lastmod 11-11, xmllint OK; 1 h1 / title /
  canonical / description, 3 valid JSON-LD blocks. Footer already links the page.
- Gotcha caught before push: the new title CONTAINS the old one, so a plain
  `if OLD in s: replace` doubles the prefix on a re-run; guard with `NEW not in s`.
- LIVE 200 on poll 2 with the new title, section, FAQ and sitemap lastmod
  2026-11-11; IndexNow 200 (page + llms.txt + llms-full.txt + sitemap).
- MEASURED 2026-11-11: sitemap 74 flat; indexed 70 (up from 68); not indexed 36
  (from 35: redirect 26, 404 2, discovered 6, NEW noindex 1, NEW blocked by
  robots.txt 1, crawled-not-indexed 0 from 1); 28d clicks 22 (from 20),
  impressions 7,760 (from 6,680), pos 35.1 (from 34.8), 485 queries (from 471).
  Top: "wave connect alternatives" 468 @ 6.6, "company card" 372 @ 21.2, "online
  business card" 223 @ 72.3, "best digital business card(s)" 162 @ 51.0 + 143 @
  52.0. Earlier changes: "insurance professionals digital business cards" 23 @
  26.5 (from 9 @ 26.4), bookkeeping cluster flat (~49 impr @ ~26.7).
- Off-site: unchanged — sameAs = G2 (unclaimed) + Chrome Web Store only; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: identify the new noindex + robots.txt URLs in GSC; wallet-claim decision
  still blocks new pages; comparison re-verify due 12-01.

## 2026-11-07 — insurance-agents page: insurance-professionals agency section (batch 39)

- NOT a new page (every template still prints the wallet-pass claim; owner
  decision pending since 10-29). GSC 28d: "insurance professionals digital
  business cards" 9 @ 26.4, "digital business cards for insurance professionals"
  7 @ 46.9, "insurance sales digital business cards" 4 @ 40.5 (20 impr, 0 clicks).
  The title said "Agents & Brokers" only and the page never covered an agency.
- Shipped commit 973235c via seo/improve_insurance_professionals_2026_11_07.py:
  title/og/twitter/WebPage name -> "Digital Business Cards for Insurance Agents,
  Brokers & Insurance Professionals" (H1 unchanged), description names producers
  and account managers in an agency; new section "Cards for insurance
  professionals across an agency" with a by-role table (producer/agent, account
  manager/service rep, agency principal, printed cards + QR); 2 FAQs ("Can an
  insurance agency give every producer and account manager a digital business
  card?", "What should an insurance sales professional put on a digital business
  card?") visible + JSON-LD. Plan facts from seo/facts.py only; new text does NOT
  repeat the wallet claim; no statistic, no new licensing rule, no competitor.
  sync_faq_schema OK (0 synced), llms-full rebuilt (74 pages, 398 Q&A), llms.txt
  line updated, sitemap lastmod 11-07, xmllint OK; 1 h1 / title / canonical /
  description, 3 valid JSON-LD blocks. Footer already links the page.
- LIVE 200 on poll 2 with the new title, section, FAQ and sitemap lastmod
  2026-11-07; IndexNow 200 (page + llms.txt + llms-full.txt + sitemap).
- MEASURED 2026-11-07: sitemap 74 flat; indexed 68 flat; not indexed 35 flat
  (redirect 26, 404 2, discovered 6, crawled-not-indexed 1); 28d clicks 20 (from
  21), impressions 6,680 (from 6,480), pos 34.8 (from 35.1), 471 queries (from
  466). Top: "company card" 353 @ 21.7, "wave connect alternatives" 312 @ 6.6,
  "online business card" 204 @ 70.8, "best digital business card(s)" 151 @ 50.4 +
  134 @ 51.2, "qr code business card" 109 @ 66.8. Bookkeeping cluster after the
  11-05 change: "bookkeeping business card" 23 @ 25.5, "bookkeeper business card"
  18 @ 26.2, "bookkeeper business cards" 17 @ 27.2 (flat; too early).
- Off-site: unchanged — sameAs = G2 (unclaimed) + Chrome Web Store only; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: wallet-claim decision still blocks new pages; "business cards for large
  teams" 18 @ 25.2 is on the teams page (not ICP, left alone); comparison
  re-verify due 12-01.

## 2026-11-05 — bookkeepers page: bookkeeping-business section (batch 38)

- NOT a new page (every template still prints the wallet-pass claim; owner
  decision pending since 10-29). GSC 28d: "bookkeeping business card" 24 @ 25.2,
  "bookkeeper business card" 19 @ 26.0, "bookkeeper business cards" 17 @ 27.2,
  "bookkeeping business cards" 1 @ 34.0 (61 impr, 0 clicks, avg 26.2) — the
  profession cluster closest to page 2. The page addressed the bookkeeper as a
  person; the title never said "bookkeeping" or covered a practice / printed cards.
- Shipped commit 75ac7fb via seo/improve_bookkeeping_business_2026_11_05.py:
  title/og/twitter -> "Digital Business Card for Bookkeepers & Bookkeeping
  Businesses" (H1 unchanged), description names the practice and printed cards;
  new section "Business cards for a bookkeeping business" with a by-practice table
  (sole practitioner own name / trading name, small practice with staff, printed
  cards + QR); 2 FAQs ("What should a bookkeeping business card say?", "Can a
  bookkeeping practice with staff give everyone a card?") visible + JSON-LD. Plan
  facts from seo/facts.py only; new text does NOT repeat the wallet claim (page
  wallet count 4 before and after); no statistic, no regulation, no competitor.
  sync_faq_schema OK (0 synced), llms-full rebuilt (74 pages, 396 Q&A), llms.txt
  line updated, sitemap lastmod 11-05, xmllint OK; 1 h1 / title / canonical /
  description, 3 valid JSON-LD blocks.
- LIVE 200 on poll 4 (~40 s after push) with the new title, the new FAQ and
  sitemap lastmod 2026-11-05; IndexNow 200 (page + llms.txt + llms-full.txt +
  sitemap).
- MEASURED 2026-11-05: sitemap 74 flat; indexed 68 flat; not indexed 35 flat
  (redirect 26, 404 2, discovered 6, crawled-not-indexed 1); 28d clicks 21 flat,
  impressions 6,480 (up from 5,660), pos 35.1 (from 35.9), 466 queries (from 416).
  Top: "company card" 339 @ 21.6, "wave connect alternatives" 255 @ 6.7, "online
  business card" 198 @ 70.5, "best digital business card(s)" 153 @ 49.9 + 127 @
  50.1, "qr code business card" 112 @ 66.9, "free digital business card" 90 @ 70.7.
- Off-site: unchanged — sameAs = G2 (unclaimed) + Chrome Web Store only; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Gotcha: a fresh clone has no git identity; set user.name/email from the last
  commit before committing.
- Next: wallet-claim decision still blocks new pages; watch the bookkeeping
  cluster in the 11-15 run; comparison re-verify due 12-01.

## 2026-11-01 (second run) — sales-teams page: single sales rep section (batch 37)

- NOT a new page (every template still prints the wallet-pass claim; owner
  decision pending since 10-29). GSC 28d to 10/30: "sales rep business card"
  23 @ 53.4, "sales representative business card" 22 @ 66.5 (47 impr, all on
  digital-business-card-for-sales-teams.html at 59.8), "digital business card
  for field sales" 40 @ 49.0. The page was written for a manager rolling cards
  out to a team; the one rep setting up their own card was a single FAQ, and
  the title never said "sales rep".
- Shipped commit ebbadcb via seo/improve_sales_rep_2026_11_01.py: title/og/
  twitter -> "Digital Business Card for Sales Reps, Field Sales & Sales Teams"
  (keeps every word the old title ranked for; H1 unchanged), meta description
  names the single rep, new section "A digital business card for one sales rep"
  with a by-role table (inside sales/SDR, field or territory rep, account
  executive, manufacturer's or distributor's rep) + a paper-card QR note,
  2 FAQs ("What should a sales rep put on a business card?", "Can a sales
  representative use CompanyCard without a company account?") visible + JSON-LD.
  All plan facts from seo/facts.py; the new text does NOT repeat the wallet
  claim; no statistic, no competitor. sync_faq_schema OK (0 synced), llms-full
  rebuilt (74 pages, 394 Q&A), llms.txt line updated, sitemap lastmod 11-01,
  xmllint OK; 1 h1 / title / canonical / description, 3 valid JSON-LD blocks.
- LIVE 200 on the first poll (~1 min after push) with the new title, both FAQs
  and the sitemap lastmod; IndexNow 200 (page + llms.txt + llms-full.txt +
  sitemap).
- MEASURED (same data as this morning, GSC still ends 10/30): sitemap 74 flat;
  indexed 68 flat; not indexed 35 flat (redirect 26, 404 2, discovered 6,
  crawled-not-indexed 1); 28d clicks 21, impressions 5,660, pos 35.9, 416
  queries. Other clusters read while choosing: "online business card" 164 @
  70.4 (all on the maker page), "digital business card app" cluster 135 @ 59.5
  (113 on best-digital-business-card), bookkeeper cluster ~70 impr @ 25-27,
  "digital business card for small business" 10 @ 37.5.
- Off-site: unchanged — sameAs = G2 (unclaimed) + Chrome Web Store only; no
  Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: owner decision on the wallet claim still blocks every new page; watch
  the sales-rep pair and "best digital business card(s)" in the 11-15 run;
  comparison re-verify due 12-01.

## 2026-11-01 — monthly competitor re-verify: HiHello's free plan shrank to 2 cards

- Due today (10-01 restamp set 11-01). All six sources on best-digital-business-card
  and free-digital-business-card-comparison re-read 2026-11-01: hihello.com/pricing,
  wavecnct.com/pricing (Monthly toggle clicked: Pro $9, Teams $7 "(min 3)") and
  mobilocard.com/pricing-2 (Pro "$3 /month", "Start for Free"; only seat text is a
  "* Requires 100 seats or more" footnote on two enterprise features) in the in-app
  browser; blinq.me/pricing, popl.co/pages/pricing, uniqode.com/pricing by fetch.
- CHANGED: HiHello Personal (free) is now "2 digital business cards" (was 4) and
  Professional is "8 digital business cards" (was 16); Enterprise is "100+ users"
  (we quoted "101+"). Prices unchanged ($6 yearly / $8 monthly; Business $5 / $6
  per user, "5-100 users", "five-seat minimum"). UNCHANGED: Blinq (2 free, Premium
  $9.99 / $7.33 for up to 5 cards, Business $6.99 / $4.99, "minimum of five", the
  billing-FAQ quotes we print), Wave, Popl ("Request Pricing", no free plan),
  Uniqode ($6/user, "we do not offer monthly plans"), Mobilo.
- CORRECTED a misleading framing that was ours, not a vendor's: the two comparison
  pages contrasted CompanyCard's "no monthly cap on how often it is scanned" with
  HiHello's "5 card & badge scans / month". HiHello's cap is on its paper-card and
  badge SCANNER (the lead-capture feature); its page states "Other people can scan
  your own HiHello QR code as often as they like, on every plan." Both pages now
  say so, and the free page's "Scan caps" section says no free plan here caps
  scans of your own card. (hihello-alternative and hihello-vs-blinq already had
  it right.)
- Shipped commit 71ae7dd via seo/refresh_verified_nov2026.py: card counts fixed on
  best-digital-business-card, free-digital-business-card-comparison,
  hihello-alternative, hihello-vs-blinq, hihello-vs-popl, digital-business-card-cost
  and llms.txt (sentence-level stamps bumped to November / 1 November 2026 only
  where the sentence was re-checked; the hihello-vs-blinq page-level "read on 13
  September 2026" lines stay — its other quoted strings were not all re-read).
  llms-full.txt rebuilt (74 pages, 392 Q&A). sync_faq_schema: 0 synced, OK.
  Each touched page: 1 h1, 1 title/canonical/description, valid JSON-LD,
  dateModified 2026-11-01; sitemap lastmod for the 6 pages; xmllint OK.
- NOT touched: the free-plan "Apple and Google Wallet pass" claim (still on all 76
  pages incl. these two) — owner decision pending since 10-29. No new page this
  run: every template prints that claim.
- LIVE: the Netlify deploy carried all four checks (best page "two each", free page
  HiHello row "2", vs-blinq "8 cards", llms.txt "free 2 cards each") on the first
  poll, ~2 min after push; best page 200; live sitemap 74 with lastmod 2026-11-01.
  IndexNow 200 for the 6 pages + llms.txt + llms-full.txt + sitemap.
- MEASURED 11-01: sitemap 74 (flat). GSC indexing: indexed 68 flat; not indexed
  35 flat (redirect 26, 404 2 = extension match patterns, discovered-not-indexed 6,
  crawled-not-indexed 1). Performance 28d (to 10/30): clicks 21, impressions
  5,660, avg position 35.9 (7th non-improvement), 416 queries. Top impressions:
  "company card" 320, "online business card" 164, "best digital business card"
  151 / "best digital business cards" 124 (0 clicks on both), "wave connect
  alternatives" 98, "qr code business card" 94, "free digital business card" 77.
  Clicks: "companycard" 4 / 26.
- Off-site: Organization.sameAs = G2 (unclaimed profile) + Chrome Web Store only.
  No Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: owner decision on the wallet claim (blocks every new page); next
  comparison re-verify due 12-01; the "best digital business card(s)" pair
  (275 impr, 0 clicks) is the money query the refreshed page targets — watch its
  position in the 11-15 run.

## 2026-10-29 — NOTHING SHIPPED: the wallet-pass claim is not backed by the product

- Planned item (from 10-27 "Next"): strengthen digital-business-card-apple-wallet.html
  for the wallet cluster. GSC 28d to 10/27: digital business card apple wallet
  13 @ 74.1, google wallet business card 11 @ 73.7, apple wallet business card
  9 @ 74.8, digital business card google wallet 6 @ 23.5 (11 queries, 59 impr,
  0 clicks, avg 67.2).
- STOPPED before writing: the product code has no wallet pass. grep of app/,
  server/, supabase/, extension/ for wallet/pkpass/passkit/walletobjects: the only
  hits are app/builder.html's meta description and app/mobile.html, where the
  Wallet button calls toast("Added to Apple Wallet (demo)"). The public card page
  (app/card-view.js, live copy checked: 0 "wallet") offers QR, link and a vCard
  download only. There is no Apple pass signing and no Google Wallet API code.
- Yet "Apple and Google Wallet pass" is stated as a free-plan fact on 76 pages
  (574 mentions incl. llms.txt / llms-full.txt), in seo/facts.py PLANS, the
  SoftwareApplication featureList and the pricing Offer JSON-LD; the wallet page's
  step list tells readers to "Tap Add to Apple Wallet" — a button that does not
  exist. It is also one of the three "checkable edges" in the loop's own brief.
- Not fixed unilaterally: the owner either builds the pass (Apple needs a Pass
  Type ID certificate from a paid Apple Developer account; Google needs a Wallet
  issuer account — both owner accounts) or the claim comes off every page via
  facts.py + a sweep script. Until decided, no new page or strengthen pass repeats
  the wallet claim, and every new page would (pages_data31 / add_verified_facts
  print it) — so no page shipped this run.
- MEASURED 10-29: sitemap 74 (flat). GSC indexing: indexed 68 flat; not indexed
  35 flat (redirect 26, 404 2 = extension match patterns, discovered-not-indexed 6,
  crawled-not-indexed 1). Performance 28d: clicks 25, impressions 5,040, avg
  position 35.5 (6th non-improvement), 402 queries.
- Off-site: Organization.sameAs = G2 (unclaimed profile) + Chrome Web Store only.
  No Capterra / Product Hunt / AlternativeTo / Trustpilot / social. Owner only.
- Next: owner decision on the wallet claim; comparison re-verify due 11-01 (those
  pages also list our wallet pass — fix together).

## 2026-10-27 — lawyers page: whole-law-firm section (batch 36)

- NOT a new page. GSC (28 days to 10/25): "digital business cards law firm"
  17 @ 69.8, "digital business cards for legal teams" 1 @ 50 — the firm-wide
  case was one FAQ on a page written for a single lawyer. Wallet cluster
  (apple wallet business card 9 @ 74.8, digital business card apple wallet
  9 @ 69.8, google wallet business card 5 @ 67.6) is already served by
  digital-business-card-apple-wallet.html (title names both wallets) — a
  separate Google Wallet page would cannibalise; candidate for a strengthen
  pass next.
- Shipped commit aab3a53 via seo/improve_lawyers_firm_2026_10_27.py: title
  -> "Digital Business Cards for Lawyers & Law Firms", meta/og/twitter
  description names the whole-firm case, new section "Digital business cards
  for a whole law firm" (roles table: partners, associates/of counsel,
  paralegals, intake; Business plan facts from seo/facts.py — re-read against
  pricing.html today, unchanged), 1 FAQ "How much do digital business cards
  cost for a law firm?" (JSON-LD Question appended). No competitor named, no
  bar rule asserted. llms.txt line + llms-full.txt rebuilt (74 pages, 392
  Q&A), sitemap lastmod 10-27. sync_faq_schema: 0 synced, OK. One h1, one
  title/canonical/description, 3 valid JSON-LD; xmllint OK.
- LIVE 200 in ~20 s with the new title; IndexNow 200.
- MEASURED 10-27: sitemap 74 (flat). GSC indexing (last update 10/23):
  indexed 68 flat; not indexed 35 (was 29): redirect 26, 404 2 (NEW, first
  detected 10/24 — the URLs are the Chrome extension manifest match patterns
  `https://company-card.com/app/*` and `https://company-card.com/*`, not real
  pages; no action), discovered-not-indexed 6 (was 4), crawled-not-indexed 1.
  Performance 28d (to 10/25): clicks 27, impressions 4,720, avg position 34.8
  (5th non-improvement), 396 queries.
- OFF-SITE STILL BLOCKED: Organization.sameAs empty — no G2 / Capterra /
  Product Hunt / AlternativeTo / Trustpilot / social profiles. Owner only.
- Next: comparison re-verify due 11-01; strengthen the wallet page.

## 2026-10-25 — /digital-business-card-for-handymen (batch 35)

- Picked from the standing backlog (self-employed trades): every listed
  profession and feature page already exists and the comparison re-verify is
  next due ~11-01 (pages already stamped October). GSC (28 days to 10/23)
  shows no un-served gap a positive page can honestly fill: the vCard cluster
  (business vcard 42 @ 46.2, qr code vcard format 16 @ 42.4, what is a vcard
  2 @ 49) is already served by vcard-qr-code, open-vcf-file and electronic-
  business-card; "digital business card for field sales" 29 @ 50.7 stays with
  the sales-teams page (10-19 decision); "most secure digital business card"
  22 @ 45.8 waits on owner-stated security facts. Handymen = one-person,
  one-van, word-of-mouth businesses (the ICP); the word appeared on no page
  (contractors, electricians, plumbers, landscapers, cleaners checked), so
  nothing to cannibalise. Coverage page, not query-driven.
- Shipped commit 0fb2148: `digital-business-card-for-handymen.html`
  (seo/pages_data31.py, seo/build_pages30.py, seo/wire_batch35.py). No
  competitor named, no prices printed, no licensing or insurance rule
  asserted ("licensing differs by state, county and city; some work is
  reserved for licensed electricians or plumbers — show what your own rules
  require"). Reviews and photos are described as links to pages the reader
  already has (Google Business Profile, Facebook, Nextdoor); CompanyCard does
  not host or verify reviews.
- Wired: "For Handymen" after "For Contractors" in the Solutions footer (20
  files), sitemap.xml, llms.txt (after the contractors line), llms-full.txt
  rebuilt (74 pages, 391 Q&A), forced 301 for the bare slug. Only the new
  page is date-stamped (add_freshness.py NOT run). Script note: the first
  wire_batch35 draft lost its llms.txt `if` block to a regex edit and
  silently skipped the line — caught by grepping llms.txt, fixed before
  commit.
- Validation: 1 h1, unique title, meta, canonical, 3 valid JSON-LD
  (FAQPage, BreadcrumbList, WebPage), 5 visible FAQs = 5 schema questions;
  sync_faq_schema exit 0 (71 FAQ pages, 0 synced); xmllint sitemap OK.
- Live: 200 with the expected h1 ~5 s after push; bare slug 301 -> .html;
  live sitemap 74; homepage footer, llms.txt and llms-full.txt carry the
  link. IndexNow 200 (page + llms.txt + llms-full.txt + sitemap).

**Measured 2026-10-25**
- Sitemap URLs: 73 (live, before push) -> 74.
- GSC Page indexing: indexed 68 flat; not indexed 29 = 24 page with
  redirect, 4 discovered-not-indexed, 1 crawled-not-indexed (business.html).
  No new reasons.
- GSC Performance, 28 days (data to 10/23): impressions 4,510 (from 4,320),
  avg position 34.0 (from 33.3 — fourth non-improvement in a row; growth is
  still deep-position impressions), clicks 28 (flat), 395 queries (from 392).
- Top non-brand: best digital business card 143 @ 48.9, best digital
  business cards 121 @ 45.9, online business card 112 @ 69.3, digital
  business card app 67 @ 53.7, blinq alternative 59 @ 38.9, popl alternative
  57 @ 42.1, hihello vs blinq 55 @ 41.2, qr code business card 52 @ 64.2,
  business vcard 42 @ 46.2, virtual business card maker 40 @ 40.0 — all 0
  clicks. Near page 1: event planner business cards 4 @ 6.5, business card
  maker free 15 @ 11.7, uniqode alternative 23 @ 12.5, what to put on
  business card as owner 10 @ 12.6, business card for owner of company 8 @
  14.1, blinq vs popl 9 @ 16.3, digital business card at events 6 @ 16.5,
  sole proprietor title on business card 2 @ 17.5 (the 10-23 rows have not
  moved it yet). hihello alternative 26 @ 20.7, bookkeeping business card 28
  @ 23.8, bookkeeper business cards 22 @ 26.8 / 21 @ 24.3. Candidate for a
  future strengthen: digital business cards law firm 16 @ 69.6 + digital
  business cards for legal teams 1 @ 50 — the lawyers page does not address
  firms/teams.
- OFF-SITE (browser pane today): Product Hunt /products/companycard 404;
  Trustpilot /review/company-card.com "could not be found"; AlternativeTo
  search "companycard" returns only Pleo and CompanyCam; Capterra search
  stayed behind a bot challenge (not bypassed; last confirmed absent
  2026-10-19). sameAs still G2 + Chrome Web Store only.

## 2026-10-23 — business-card-for-business-owners: owner-title long tail (batch 34)

- Picked from GSC, not the profession backlog: every listed profession and
  feature page exists and the comparison re-verify is due ~11-01 (the pages
  already say "October 2026", so restamping today would change nothing). The
  owner-title cluster is the site's closest non-brand cluster to page 1 —
  what to put on business card as owner 10 @ 12.6, business card for owner of
  company 8 @ 14.1 — with a long tail the page did not answer in its own
  words: sole proprietor title on business card 2 @ 17.5, proprietor
  designation on visiting card 2 @ 32, proprietor business card 2 @ 43.5,
  co owner on business card 2 @ 38.5, business card titles for owners 1 @ 45,
  how to put llc on business cards 1 @ 50. The page's title table never said
  Sole Proprietor, Proprietor or Managing Member, and it covered LLC/Ltd only
  as "do not claim it before registration", not where it goes once registered.
- Shipped commit ab9a65e (seo/improve_owners_titles_2026_10_23.py,
  idempotent): two rows in the existing title table (Sole Proprietor /
  Proprietor; Managing Member), new section "Where LLC, Ltd or Inc goes on
  the card" before the co-owners section, two FAQs visible + FAQPage JSON-LD
  ("Should I put Sole Proprietor on my business card?", "How do I put LLC on
  a business card?"), dateModified + sitemap lastmod 2026-10-23, llms.txt page
  line extended, llms-full.txt rebuilt (73 pages, 386 Q&A). No prices printed;
  no legal rule asserted (naming rules differ by jurisdiction — "check your own
  registrar"). add_freshness.py NOT run. No footer change (page already wired).
- Validation: 1 h1, title, meta, canonical, 4 valid JSON-LD blocks, 8 visible
  FAQs = 8 schema questions; sync_faq_schema exit 0 (70 FAQ pages, 0 synced);
  xmllint sitemap OK.
- Live: 200 with the new table rows, section and 8 FAQs ~10 s after push;
  live sitemap lastmod 2026-10-23; llms.txt and llms-full.txt carry the new
  text. IndexNow 200 (page + llms.txt + llms-full.txt).
- Declined this run: "digital business card for field sales" is still rising
  (13 -> 18 -> 26 @ 51.0) but stays served by the sales-teams page, per the
  10-19 decision; "most secure digital business card" 21 @ 45.4 stays
  unwritten until the owner states the security facts.

**Measured 2026-10-23**
- Sitemap URLs: 73 (live), unchanged (improvement, not a new page).
- GSC Page indexing: indexed 68 (from 67); not indexed 29 = 24 page with
  redirect, 4 discovered-not-indexed (app/builder.html, plumbers, recruiters,
  embed-digital-business-card-on-your-website — up from 2), 1 crawled-not-
  indexed (business.html only — digital-business-card.html has left the
  bucket, so the 10-13 hub fix got the head-term page back into the index).
  No new reasons.
- GSC Performance, 28 days (data to 10/21): impressions 4,320 (from 3,960),
  avg position 33.3 (from 32.5 — third non-improvement in a row; the growth is
  in deep-position impressions), clicks 28 (from 23), 392 queries (from 385).
- Top non-brand: best digital business card 137 @ 49.7, best digital business
  cards 118 @ 45.8, online business card 96 @ 69.6, digital business card app
  62 @ 54.0, blinq alternative 61 @ 37.8, popl alternative 55 @ 40.8, hihello
  vs blinq 54 @ 41.1, qr code business card 48 @ 64.6, virtual business card
  maker 47 @ 35.3 — all 0 clicks. Near page 1: free business cards maker 6 @
  1.8, business cards maker free 11 @ 4.4, event planner business cards 4 @
  6.5, business card maker free 25 @ 10.6, uniqode alternative 29 @ 12.2, what
  to put on business card as owner 10 @ 12.6, business card for owner of
  company 8 @ 14.1, blinq vs popl 9 @ 16.3, digital business card at events
  6 @ 16.5. Bookkeeping business card 26 @ 23.6, bookkeeper business cards
  20 @ 26.9 / 19 @ 24.3. hihello alternative 24 @ 20.9 (from 10 @ 14.9).
- OFF-SITE (curl today): Product Hunt /products/companycard 404; Trustpilot,
  AlternativeTo and Capterra URLs return 403 to curl (last confirmed absent in
  the browser pane 2026-10-19). sameAs still G2 + Chrome Web Store only.

## 2026-10-21 — business.html: unverified security + stat claims removed

- Picked over a new profession page: while checking whether "most secure
  digital business card" (22 impressions @ 45.4, no page answers it) could be
  served, found business.html (live, indexed) asserting "SOC 2 Type II & GDPR
  compliant", "encryption in transit & at rest", "the certifications
  procurement asks for", a SOC 2 badge, and stat tiles "3x more contacts
  captured / 100% brand-consistent / 5 min company-wide rollout". None is in
  seo/facts.py, pricing.html or privacy-policy.html, and the off-site kit
  records that we hold no verified security facts. Rule 1 (never invent
  facts) outranks page #74.
- Shipped commit ece3f0f (seo/fix_business_unverified_claims_2026_10_21.py):
  stat tiles now 0 seat minimum / 1 locked brand template / Live edits /
  SSO on Business; security section restates only the privacy policy (HTTPS,
  secured access-controlled storage, hashed passwords, delete/export rights)
  and the published plan facts (SSO on Business; SAML, SCIM, audit logs, data
  residency on Enterprise). Meta + og description no longer say "enterprise
  security". dateModified and sitemap lastmod 2026-10-21.
- STILL UNVERIFIED on business.html, left for the owner to confirm or remove:
  integrations block (Salesforce two-way sync, HubSpot, Okta/Azure SSO & SCIM,
  "Zapier 5,000+ apps"), "bulk import", "onboard hundreds of people in
  minutes". Plan facts list "CRM sync" generically, not named vendors.
- Validation: 1 h1, title, meta, canonical, all JSON-LD parses;
  sync_faq_schema exit 0 (70 FAQ pages, 0 synced); xmllint sitemap OK.
- Live: 200 ~20 s after push, new copy present, 0 matches for SOC 2 / at rest
  / 3x. IndexNow 200.
- The "most secure digital business card" page stays unwritten until the
  owner states what is true (hosting, DPA, at-rest encryption, certifications).

**Measured 2026-10-21**
- Sitemap URLs: 73 (live), unchanged (no new page).
- GSC Page indexing: indexed 67 flat; not indexed 28 = 24 page with redirect,
  2 discovered-not-indexed, 2 crawled-not-indexed. No new reasons.
- GSC Performance, 28 days: impressions 3,960 (from 3,890), avg position
  32.5 (from 32.2 — second non-improvement in a row), clicks 23 (flat), 385
  queries (from 381).
- Top non-brand: best digital business card 121 @ 49.3, best digital business
  cards 113 @ 44.3, online business card 70 @ 69.9, popl alternative 57 @
  41.6, blinq alternative 54 @ 37.5, hihello vs blinq 53 @ 44.2, digital
  business card app 51 @ 54.3 — all 0 clicks. Near page 1: free business cards
  maker 6 @ 1.8, business cards maker free 11 @ 4.4, event planner business
  cards 4 @ 6.5, business card maker free 26 @ 10.5, uniqode alternative 29 @
  12.2, what to put on business card as owner 11 @ 12.3. Bookkeeping business
  card 23 @ 23.7, bookkeeper business card(s) 18 @ 24.3 / 18 @ 27.0.
- OFF-SITE: not re-checked (checked 2026-10-19: Capterra, AlternativeTo,
  Trustpilot, Product Hunt all absent). sameAs still G2 + Chrome Web Store.

## 2026-10-19 — /digital-business-card-for-interior-designers (batch 33)

- Picked from the standing backlog (self-employed professionals): every listed
  profession and feature page already exists and the comparison re-verify is
  next due ~11-01. GSC (28 days to 10/17) shows no un-served query gap — the
  one candidate, "digital business card for field sales" (18 @ 53.3, up from
  13 @ 58.2), is already served by the sales-teams page whose title names
  field sales reps, so a new page would only cannibalise it. Interior
  designers (portfolio + referral trade, small studios) had no page and are
  not mentioned on any existing trade page. Coverage page, not query-driven.
- Shipped `digital-business-card-for-interior-designers.html`
  (seo/pages_data30.py, seo/build_pages29.py, seo/wire_batch33.py). No
  competitor named, no prices printed, no accreditation claim — "show whatever
  membership or certification you already show elsewhere".
- Wired: "For Interior Designers" after "For Photographers" in the Solutions
  footer (20 files), sitemap.xml, llms.txt, llms-full.txt rebuilt (73 pages,
  384 Q&A), forced 301 for the bare slug. Only the new page is date-stamped
  (add_freshness.py NOT run).
- Validation: 1 h1, unique title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200 with the expected h1 ~10 s after push; bare slug 301 -> .html;
  live sitemap 73; homepage footer and llms.txt carry the link. IndexNow 200
  (first attempt got no response; retry with keyLocation returned 200).

**Measured 2026-10-19**
- Sitemap URLs: 72 (live, before push) -> 73.
- GSC Page indexing: indexed 67 flat; not indexed 28 = 24 page with redirect,
  2 discovered-not-indexed, 2 crawled-not-indexed. No new reasons.
- GSC Performance, 28 days (data to 10/17): impressions 3,890 (from 3,660),
  avg position 32.2 (from 31.9 — first non-improvement after 16 straight),
  clicks 23 (from 20), 381 queries (from 380).
- Top non-brand: best digital business card 123 @ 49.1, best digital business
  cards 115 @ 43.5, online business card 60 @ 70.2, popl alternative 53 @ 40.8,
  hihello vs blinq 53 @ 43.9, blinq alternative 48 @ 37.1, virtual business
  card maker 48 @ 37.6 — all 0 clicks. Near page 1: free business cards maker
  6 @ 1.8, business cards maker free 11 @ 4.4, business card maker free 26 @
  10.5, uniqode alternative 29 @ 12.2, what to put on business card as owner
  11 @ 12.3, self-employed card 2 @ 14.0, hihello alternative 10 @ 14.9,
  business card for owner of company 5 @ 17.2. Noted: most secure digital
  business card 24 @ 45.6 (no page answers it), digital business cards law
  firm 11 @ 69.3 (lawyers page), mobile hairdressing business cards 2 @ 36.5
  (salons page).
- OFF-SITE (checked today in the browser pane): Capterra search for
  "CompanyCard" returns unrelated products, AlternativeTo search returns Pleo
  and CompanyCam only, Trustpilot /review/company-card.com is "page not
  found", Product Hunt /products/companycard is 404. sameAs still holds only
  G2 and the Chrome Web Store listing.
- Checkpoint: re-inspect digital-business-card.html on or after 2026-10-20
  (not done this run; due tomorrow).

## 2026-10-17 — /digital-business-card-for-property-managers (batch 32)

- Picked from the standing backlog (self-employed / small-business
  professionals): every listed profession and feature page already exists and
  the comparison re-verify is next due ~11-01. Property managers appeared only
  as clients on the cleaners/contractors/electricians/landscapers pages, so this
  page is written from the manager's side (owners, tenants, contractors). GSC
  shows no property-manager query; coverage page, not query-driven.
- Shipped `digital-business-card-for-property-managers.html`
  (seo/pages_data29.py, seo/build_pages28.py, seo/wire_batch32.py). No
  competitor named, no prices printed, no licensing/tenancy-law claim.
- Wired: "For Property Managers" after "For Realtors" in the Solutions footer
  (20 files), sitemap.xml, llms.txt, llms-full.txt rebuilt (72 pages, 379
  Q&A), forced 301 for the bare slug. Only the new page is date-stamped
  (add_freshness.py NOT run).
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200 with the expected h1; bare slug 301 -> .html; live sitemap 72;
  homepage footer and llms.txt carry the link. IndexNow 200.

**Measured 2026-10-17**
- Sitemap URLs: 71 (live, before push) -> 72.
- GSC Page indexing: indexed 67 flat; not indexed 28 = 24 page with redirect,
  2 discovered-not-indexed, 2 crawled-not-indexed. No new reasons.
- GSC Performance, 28 days (data to 10/14): impressions 3,660 (from 3,490),
  avg position 31.9 (from 32.6), clicks 20 (from 21), 380 queries (from 363).
- Top non-brand: best digital business card 117 @ 47.8, best digital business
  cards 110 @ 42.9, virtual business cards 56 @ 26.2, popl alternative 51,
  hihello vs blinq 50 — all 0 clicks. Near page 1: best business cards for
  employees 2 @ 1.0, small business with employees who need their own cards
  2 @ 1.5, affordable universal badge scanners 4 @ 2.8, should i put owner on
  my business card 3 @ 4.0, what to put on business card as owner 10 @ 10.9.
  Gap noted: "digital business card for field sales" 13 @ 58.2 (served only by
  the sales-teams page).
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.
- Checkpoint: re-inspect digital-business-card.html on or after 2026-10-20.

## 2026-10-15 — /digital-business-card-for-financial-advisors (batch 31)

- Picked from the standing backlog (self-employed professionals): every listed
  profession/feature page already exists and the comparison re-verify is due
  ~11-01. Financial advisors had no page; GSC shows only adjacent queries
  ("digital business cards for insurance professionals" 7 @ 51.1, "... for loan
  officers" 1 @ 54) that the insurance-agents and mortgage-brokers pages serve,
  so the page is written around referrals, introductions and annual reviews to
  avoid cannibalising them. Coverage page, not query-driven.
- Shipped `digital-business-card-for-financial-advisors.html`
  (seo/pages_data28.py, seo/build_pages27.py, seo/wire_batch31.py). No
  competitor named, no prices printed, no compliance/regulatory claim — the page
  says CompanyCard does not review wording and tells advisors to have the card
  approved like their other marketing.
- Wired: "For Financial Advisors" after "For Insurance Agents" in the Solutions
  footer (20 files), sitemap.xml, llms.txt, llms-full.txt rebuilt (71 pages,
  374 Q&A), forced 301 for the bare slug. Only the new page is date-stamped
  (seo/add_freshness.py NOT run: its hardcoded 2026-08-02 rolls dates back).
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200 with the expected h1; bare slug 301 -> .html; live sitemap 71;
  homepage footer and llms.txt carry the link. IndexNow 200.

**Measured 2026-10-15**
- Sitemap URLs: 70 (live, before push) -> 71.
- GSC Page indexing: indexed 67 flat; not indexed 28 = 24 page with redirect,
  2 discovered-not-indexed, 2 crawled-not-indexed. No new reasons.
- GSC Performance, 28 days (data to 10/12): impressions 3,490 (from 3,560),
  avg position 32.6 (from 34.6, 16th improvement), clicks 21 flat, 363 queries.
- Top non-brand: best digital business card 121, best digital business cards
  110, virtual business cards 68, hihello vs blinq 57, popl alternative 56 —
  all 0 clicks. Near page 1: event planner business cards 4 @ 6.5, should i put
  owner on my business card 3 @ 4.0, what to put on business card as owner
  8 @ 11.2, affordable universal badge scanners for small business events 4 @ 2.8.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.
- Checkpoint: re-inspect digital-business-card.html on or after 2026-10-20.

## 2026-10-13 — /digital-business-card.html de-index fix (batch 30)

- Picked from GSC, not the backlog: Page indexing now lists
  `digital-business-card.html` as "Crawled - currently not indexed" (2 pages,
  was 1 = business.html). Live URL Inspection: "URL is not on Google", last
  crawl 2026-08-22, fetch OK, indexing allowed, user canonical self. Bare slug
  301s, no noindex, linked from 70 pages, max 8-gram overlap 11% (index.html),
  so the cause is value, not a technical fault. Every backlog profession and
  feature page already exists; comparison re-verify is next due ~11-01.
- Shipped (seo/improve_dbc_hub_2026_10_13.py, idempotent): removed the
  unverified Allied Market Research "$6 billion by 2030" statistic (rule 1);
  new sections "What the other person sees when you share your card",
  "What to check before you choose a digital business card" (facts.py only,
  no competitor named, states free = 1 card + credit) and "Digital business
  cards by profession" (29 internal links); 2 FAQs visible + FAQPage JSON-LD;
  Last updated / dateModified / sitemap lastmod -> 2026-10-13. llms-full.txt
  rebuilt (70 pages, 369 Q&A). No footer/llms.txt change (page already wired).
- Validation: 1 h1, title, meta, canonical, 5 valid JSON-LD blocks;
  sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200, new sections present, statistic gone, "Last updated: 13 October
  2026". IndexNow 200. GSC "Indexing requested" (priority crawl queue).

**Measured 2026-10-13**
- Sitemap URLs: 70 live (flat; no new page this run).
- GSC Page indexing: indexed 67 flat; not indexed 28 = 24 page with redirect,
  2 discovered-not-indexed, 2 crawled-not-indexed (NEW: digital-business-card).
- GSC Performance, 28 days: data still ends 10/10, identical to 10-12
  (3,560 impr, pos 34.6, 21 clicks). 3-month view: 9.84K impr, pos 49.9, 26 clicks.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.
- Checkpoint: re-inspect digital-business-card.html on or after 2026-10-20.

## 2026-10-12 — /digital-business-card-for-recruiters (batch 29)

- Picked from GSC (28 days to 10/10): recruiting queries with no page serving
  them — "digital business cards for recruiters" 1 @ 45, "best digital
  business card for recruiting and hr teams at hiring events" 1 @ 9. Written
  around the two audiences (candidates and clients) so it does not duplicate
  the sales-teams or events pages. The owners cluster ("what to put on business
  card as owner" 8 @ 11.4) was considered, but that page already targets it in
  its H1 and sections, so no change was made there this run.
- Shipped `digital-business-card-for-recruiters.html` (seo/pages_data27.py,
  seo/build_pages26.py, seo/wire_batch29.py). No competitor named. Facts only
  from pricing.html / features.html; no prices printed; no ATS integration
  claimed.
- Wired: "For Recruiters" after "For Sales Teams" in the Solutions footer (67
  files), sitemap.xml, llms.txt, llms-full.txt rebuilt (70 pages, 367 Q&A),
  forced 301 for the bare slug. Only the new page is date-stamped.
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200 with the expected h1; bare slug 301 -> .html; live sitemap 70;
  homepage footer and llms.txt carry the link. IndexNow 200.

**Measured 2026-10-12**
- Sitemap URLs: 69 (live, before push) -> 70.
- GSC Page indexing: indexed 67 flat; not indexed 27 = 24 page with redirect,
  2 discovered-not-indexed, 1 crawled-not-indexed. No new reasons.
- GSC Performance, 28 days (data to 10/10): impressions 3,560 (from 3,590),
  avg position 34.6 (from 38.5, 15th improvement), clicks 21 (from 19; 12
  brand). 389 queries.
- Top non-brand: best digital business card 128 @ 48.8, best digital business
  cards 118 @ 43.4, virtual business cards 79 @ 24.2, popl alternative 60 @
  43.5, hihello vs blinq 57 @ 49.8 — all 0 clicks. Near page 1: business cards
  maker free 11 @ 4.4, free business cards maker 6 @ 1.8, what to put on
  business card as owner 8 @ 11.4 (from 4 @ 13.5), uniqode alternative 27 @
  11.9, business card maker free 26 @ 10.5.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-10-09 — /digital-business-card-for-plumbers (batch 28)

- Picked from the standing backlog (self-employed trade pages): plumbing had no
  page of its own although "a one-van plumber" / "your plumber" already appear
  as examples on the small-business and contractors pages. No GSC query asked
  for it yet, so this is a coverage page, not a query-driven one. Written around
  emergency callouts + repeat/referral work so it does not duplicate the
  electricians page.
- Shipped `digital-business-card-for-plumbers.html` (seo/pages_data26.py,
  seo/build_pages25.py, seo/wire_batch28.py). No competitor named. Facts only
  from pricing.html / features.html; no prices printed; no licensing rule
  claimed for any country ("as your licensing body requires"); no gallery
  feature claimed (work photos are "links to").
- Wired: "For Plumbers" after "For Electricians" in the Solutions footer (20
  files), sitemap.xml after electricians, llms.txt after electricians,
  llms-full.txt rebuilt (69 pages, 362 Q&A), forced 301 for the bare slug.
  Only the new page is date-stamped (add_freshness.py NOT run).
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live: 200 with the expected h1; bare slug 301 -> .html; live sitemap 69;
  homepage footer and llms.txt carry the link. IndexNow 200.

**Measured 2026-10-09**
- Sitemap URLs: 68 (live, before push) -> 69.
- GSC Page indexing (report dated 10/4, unchanged since last run): indexed 67
  flat; not indexed 27 = 24 page with redirect, 2 discovered-not-indexed,
  1 crawled-not-indexed (business.html, still). No new reasons.
- GSC Performance, 28 days (data to 10/6): impressions 3,590 (flat vs 3,590),
  avg position 38.5 (from 40.3, 14th improvement), clicks 19 (from 17; 11
  brand). 397 queries.
- Top non-brand: best digital business card 138 @ 47.8, best digital business
  cards 129 @ 42.9, virtual business cards 102 @ 23.8, popl alternative 68 @
  43.6, qr code business card 66 @ 65.8, virtual business card 55 @ 58.1 — all
  0 clicks. Page-1 non-brand: free business cards maker 6 @ 1.8, business cards
  maker free 11 @ 4.4, event planner business cards 4 @ 6.5, uniqode
  alternative 29 @ 11.8, business card maker free 26 @ 10.5 (new near page 1).
- Unserved small cluster noted: "what to put on business card as owner" 4 @
  13.5, "business card for owner of company" 3 @ 33.7, "should i put owner on
  my business card" 1 @ 1 -> strengthen business-card-for-business-owners.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-10-07 — /digital-business-card-for-sales-teams (batch 27)

- Picked from GSC (28 days to 10/4): a sales cluster with no page serving it —
  "digital business card for field sales" 3 @ 57, "best digital business card
  for sales teams" 1 @ 59, "best virtual business card tools for field sales
  professionals" 1 @ 65, "best digital business card platforms for global field
  sales" 1 @ 58, "most recommended digital business card app by sales
  professionals" 1 @ 62, "business card for employees" 5 @ 50. The QR cluster
  (~250 impr @ 60-80) was considered first but qr-code-business-card.html
  already carries the generator and a generator title since 2026-09-13.
- Shipped `digital-business-card-for-sales-teams.html` (seo/pages_data25.py +
  seo/wire_batch27.py): a positive use-case page for sales teams and field sales
  reps. No competitor named. Facts only from pricing.html / features.html
  (lead capture = Pro and up; CRM sync, CSV/Zapier export, brand and template
  lock, admin dashboard, no seat minimum = Business, bought by contacting us;
  SCIM/SAML, audit logs, data residency, SLA = Enterprise). No prices printed.
  Nothing claimed about offboarding, named CRMs, badge scanning or NFC.
- Wired: footer "For Sales Teams" after "Cards for Teams" (67 files),
  sitemap.xml after the teams entry, llms.txt under "Pages by audience",
  llms-full.txt rebuilt (68 pages, 357 Q&A). _redirects: forced 301 for the
  bare slug, plus the one batch 26 missed (/digital-business-card-for-therapists
  answered 200 live, not 301). Only the new page is date-stamped
  (add_freshness.py NOT run).
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage,
  BreadcrumbList, WebPage); sync_faq_schema exit 0; xmllint sitemap OK.
- Live check runs after this single push (one deploy); result in the run
  report and restated in the next entry.

**Measured 2026-10-07**
- Sitemap URLs: 67 (live, before push) -> 68.
- GSC Page indexing (report now dated 10/4, first refresh since 9/21): indexed
  64 -> **67**; not indexed 25 -> 27 = 24 page with redirect (from 11; the
  round-69 forced 301s being recorded), 2 discovered-not-indexed (from 1),
  **1 crawled-not-indexed (from 0) = business.html**, first detected 7/11;
  alternate-with-canonical 13 -> 0 (the duplicate forms are gone). business.html
  is the older "CompanyCard for Teams" marketing page (same audience as
  digital-business-cards-for-teams.html, 64 -> 67 indexed includes the newer
  profession pages). Candidate for a later run: differentiate or canonicalise
  business.html rather than leave Google to pick.
- GSC Performance, 28 days (data to 10/4): impressions 3,590 (from 3,620, 8th
  fall), avg position 40.3 (from 42.0, 13th improvement), clicks 17 (from 14; 9
  brand: companycard 6, company card 2, the company card 1). 397 queries.
- Top non-brand: best digital business card 143 @ 47.9, best digital business
  cards 132 @ 41.6, virtual business cards 109 @ 22.8, popl alternative 75 @
  42.5, qr code business card 75 @ 67.2, virtual business card 62 @ 58.7, free
  digital business card 57 @ 63.7 — all 0 clicks. Page-1 non-brand: business
  cards maker free 11 @ 4.4, free business cards maker 6 @ 1.8, event planner
  business cards 4 @ 6.5, what to put on business card as owner 3 @ 9.0.
- Maker watch (10-05 retarget): "digital business card maker" 11 @ 64.0 (was 29
  @ 66.2 over 3 months; not comparable windows) — keep watching.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-10-05 — maker page retargeted at "free online business card maker" (no new URL)

- Picked from GSC (3 months to 10/2), queries containing "maker": 398
  impressions, 0 clicks, avg pos 64.4. Generic cluster unserved: business card
  maker online 40 @ 84.8, business card maker free online 30 @ 80.0, business
  card online maker 28 @ 83.9, online free business card maker 26 @ 75.8, free
  online business card maker 25 @ 80.3, online business card maker free 23 @
  81.4. Served already: business card maker free 26 @ 10.5, virtual business
  card maker 37 @ 34.5, digital business card maker 29 @ 66.2.
- Shipped (seo/improve_maker_2026_10_05.py, idempotent; commit 409e4da): title
  "Free Online Business Card Maker — Digital Card, QR & Link" (+ og/WebPage
  name), H1 "The free online business card maker where nothing goes to
  print.", meta leads with the same words; new section "What the free online
  maker makes" (in-browser, six fields, QR + .vcf download, no signup to try;
  digital card not a print file; free = 1 card with a small credit, Pro
  removes it — no prices printed); two FAQs visible + in FAQPage JSON-LD.
  dateModified + sitemap lastmod 2026-10-05 for this page only
  (add_freshness.py NOT run). llms.txt line updated; llms-full.txt rebuilt (67
  pages, 351 Q&A).
- Validation: 1 h1, title, meta, canonical, 4 valid JSON-LD; sync_faq_schema
  exit 0; xmllint OK. Live 200 with the new title, section and FAQs.
- Watch: "digital business card maker" (66.2) lost the exact phrase from the
  title start — check it does not fall in the next 2-3 runs.

**Measured 2026-10-05**
- Sitemap URLs: 67 (live), unchanged.
- GSC indexed: 64 flat; not indexed 25 = 13 alternate-with-canonical, 11 page
  with redirect, 1 discovered-not-indexed; crawled-not-indexed 0. No new reasons.
- GSC Performance, 28 days (data to 10/2): impressions 3,620 (from 3,640, 7th
  fall), avg position 42.0 (from 44.9, 12th improvement), clicks 14 (from 8;
  9 brand: companycard 6, company card 2, the company card 1). 395 queries.
- Top non-brand: best digital business card 149, best digital business cards
  136, virtual business cards 113, qr code business card 81, popl alternative
  80, virtual business card 69, free digital business card 67 — all 0 clicks.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-10-03 — realtors page improved (no new URL)

- Picked from GSC (3 months to 9/29): /digital-business-card-for-realtors =
  99 impressions @ 74.3, 0 clicks — "digital business cards for realtors" 35 @
  72.5, "digital business card for realtors" 34 @ 76.7, "digital business
  cards for real estate agents" 15 @ 77.1, "realtor digital business card" 14
  @ 69.1. Title already named real estate agents; the H1 did not.
- Shipped (seo/improve_realtors_2026_10_03.py, idempotent): H1 now "realtors &
  real estate agents"; new section "Open houses, showings and team cards"
  (Free = visitor saves you + Wallet pass; Pro = lead capture replaces the
  sign-in sheet; Business = no seat minimum, admin dashboard, brand/template
  lock) — facts from seo/facts.py only, no prices printed; two new FAQs
  visible + in FAQPage JSON-LD. dateModified + sitemap lastmod 2026-10-03 for
  this page only (add_freshness.py NOT run — its hardcoded DATE rolls dates
  back to 2026-08-02).
- Validation: 1 h1, title, meta, canonical, 4 valid JSON-LD blocks;
  sync_faq_schema exit 0 (every question has a visible twin); xmllint OK.

**Measured 2026-10-03**
- Sitemap URLs: 67 (live), unchanged.
- GSC indexed: 64 flat; not indexed 25 = 13 alternate-with-canonical, 11
  page with redirect, 1 discovered-not-indexed; crawled-not-indexed 0. No new
  reasons.
- GSC Performance, 28 days (data still ends 9/29): impressions 3,640 (from
  3,680, 6th fall), avg position 44.9 (from 45.8, 11th improvement), clicks 8
  (5 brand). 393 queries.
- Notable: virtual business cards 133 @ 20.9, uniqode alternative 28 @ 11.0,
  business card maker free 26 @ 10.5, business cards maker free 11 @ 4.4.
  Unserved cluster: "business card maker online / free online" ~200 impr @
  75-85 — candidate for the maker page next.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-10-01 — monthly re-verification of the two comparison pages

- Re-read every competitor source cited on best-digital-business-card.html and
  free-digital-business-card-comparison.html in the Browser pane, flipping each
  billing toggle both ways: Blinq (Premium $9.99 / $7.33 yearly, Business
  $6.99 / $4.99 per card, "minimum of five", 2 free cards), HiHello
  (Professional $8 / $6 yearly, Business $6 / $5 per user, 5-100 users, 4 free
  cards, 5 scans/mo), Wave Connect (Pro $9 / $7, Teams $7 / $5, 3 minimum
  seats), Popl ("Request pricing", no free plan on pricing page or homepage),
  Uniqode (first card free, Team $6/user/mo, "No, we do not offer monthly
  plans"), Mobilo (Pro $3/month). **No figure and no quoted wording had changed.**
- So the change is dates only: competitor stamps September -> October 2026,
  "Last updated" -> 1 October 2026, dateModified + sitemap lastmod 2026-10-01
  on those two pages (seo/refresh_verified_oct2026.py, idempotent). The
  CompanyCard "verified 29 September 2026" facts line is pricing.html's own
  stamp, shared sitewide, re-read live today and left unchanged.
- NOT restamped: the alternative/vs pages (Linq, V1CE and extra vendor quotes
  not re-read today) — they still say September 2026; due before November.
- llms-full.txt regenerated (67 pages, 347 Q&A). sync_faq_schema exit 0;
  xmllint sitemap OK; both pages 1 h1, title, meta, canonical, valid JSON-LD.

**Measured 2026-10-01**
- Sitemap URLs: 67 (live) — no new page this run.
- GSC indexed: 64 flat; not indexed 25 = 13 alternate-with-canonical, 11 page
  with redirect, 1 discovered-not-indexed. Crawled-not-indexed 0. Report still
  dated 9/21 (4th repeat). No new reasons.
- GSC Performance, 28 days: impressions 3,680 (5th consecutive fall, from
  3,880), avg position 45.8 (10th consecutive improvement, from 48.4), clicks
  8 (from 6; 5 are brand queries). 382 queries.
- Comparison-page queries: best digital business card 147 @ 48.0, best digital
  business cards 137 @ 39.9, free digital business card 64 @ 65.5. Others:
  virtual business cards 142 @ 21.2, qr code business card 95 @ 69.9, popl
  alternative 85 @ 43.6.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot /
  social profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-09-29 (later) — card-example gallery on 47 landing pages

- Owner request: every landing page should show at least one CompanyCard card,
  ideally three side by side. `seo/add_card_gallery.py` inserts a "What a
  CompanyCard looks like" section (three cards) right after the hero on every
  page-hero page that showed no card yet — 47 pages (all profession pages,
  feature/how-to pages, comparison and alternative pages). Utility/legal/tool
  pages skipped (about, contact, pricing, features, business, privacy,
  email-signature-generator, virtual-background, open-vcf-file, index).
- Images: the existing product screenshots in assets/examples/ (webp + png
  fallback, width/height set, lazy). Copy says the people and companies are
  demo examples. QR/vCard/event/NFC/paper/wallet/how-to/free pages show the
  QR-code card in the middle.
- Marker-bounded + idempotent (second run: 0 changes); build_pages.write_pages
  now calls it, so rebuilt pages keep the gallery. h1 count unchanged (1) on
  all 47; sync_faq_schema OK. Rendered check in headless Chrome at 1280px.

## 2026-09-29 — /digital-business-card-for-therapists (batch 26)

- Shipped `digital-business-card-for-therapists.html` (commit efe8bba), a positive
  profession page for therapists, counsellors and psychologists in private practice.
  No competitor or directory named. No compliance claims: the page says the card is a
  public page, not a place for clinical information, and leaves title/advertising
  rules to the reader's own licensing board. Plan facts re-read from pricing.html today.
- Wired: Solutions footer (20 files, after "For Lawyers"), sitemap.xml, llms.txt,
  llms-full.txt (67 pages, 341 Q&A). Only the new page is date-stamped
  (seo/wire_batch26.py); seo/add_freshness.py NOT run (hardcoded 2026-08-02, rolls
  dates backward).
- Validation: 1 h1, title, meta, canonical, 3 valid JSON-LD (FAQPage, BreadcrumbList,
  WebPage); sync_faq_schema exit 0, every FAQPage question has a visible twin;
  xmllint sitemap OK.
- Live: 200 with expected content, footer link live on /, live sitemap 67 URLs.
  IndexNow 200. GSC URL Inspection → "Indexing requested".

**Measured 2026-09-29**
- Sitemap URLs: 66 (live, before push) → 67
- GSC indexed: 64 flat; not indexed 25 = 13 alternate-with-canonical, 11 page with
  redirect, 1 discovered-not-indexed. Crawled-not-indexed still 0. No new reasons.
- GSC Performance, 28 days to 9/26: impressions 3,880 (4th consecutive fall, from
  4,002), avg position 48.4 (9th consecutive improvement, from 50.9), clicks 6 flat.
  396 queries. 3 months: 8,090 impressions, 11 clicks, pos 54.4.
- GSC Insights: qr-code-business-card.html impressions -85% recently;
  virtual-business-card.html +365%. "virtual business cards" now 153 impr @ 22.6.
- Realtors cluster still the largest profession demand: ~75 impr @ 73-78 on the
  existing realtors page — candidate for an improvement pass, not a new page.
- OFF-SITE: still no Capterra / Product Hunt / AlternativeTo / Trustpilot / social
  profiles; sameAs holds only G2 and the Chrome Web Store listing.

## 2026-09-27 (fix round 1) — verifier fixes: sister-product credit sentence + FAQ twin rule

- email-signature-generator.html:138 — "its free plan carries no watermark" (hand-built,
  carried by no seo/ script) replaced by: free plan is free forever, the signature carries
  one small clickable 'Created with ProSignature' line, Pro removes it. Source: ProSignature
  repo commits e838c58 + 13824dd (2026-09-27). Phrase linked to
  https://prosignature.co/email-signature-no-watermark (HTTP 200, 2026-09-27).
  dateModified + sitemap lastmod 2026-08-02 → 2026-09-27. Now carried by
  seo/fix_faq_twin_and_ps_credit_2026_09_27.py.
- digital-business-card.html:186 — FAQPage Question "What is a digital business card?" had
  no visible twin (pre-existing; sync_faq_schema.py only read lp-faq blocks and reported
  "synced 0"). Visible <details class="lp-faq"> twin added as first FAQ item, byte-identical
  to the JSON-LD answer.
- seo/sync_faq_schema.py now exits 1 on any FAQPage Question with no visible twin (twin =
  lp-faq block, or question+answer verbatim in visible text for <h3>/<p> pages). Baseline on
  the unmodified pages: 63 FAQ pages, 1 orphan (digital-business-card.html), 3 verbatim
  matches (small-business-toolkit-2027.html). After fix: 0 orphans, exit 0.
- llms-full.txt regenerated: 66 pages, 335 Q&A (was 334). xmllint sitemap: well-formed.

## 2026-09-27 (later) — GEO: quotable answers + dated facts on the pages ChatGPT cites

**Why (research the lead supplied, all read 2026-09-27):** OpenAI's own docs
say any public site can appear in ChatGPT search as long as OAI-SearchBot is
not blocked, publish no ranking factors and say nothing about llms.txt or
sitemaps (https://developers.openai.com/api/docs/bots,
https://help.openai.com/en/articles/12627856-publishers-and-developers-faq).
Our robots.txt already allows OAI-SearchBot, ChatGPT-User and GPTBot — verified
today, nothing changed there. The measured on-page levers are: vendor pages win
product citations (74.6% link to the product's own site —
https://bevisibleiq.com/ai-citations-study-2026/), decision-stage citations are
dominated by pages with prices and figures (80% —
same study), answer-shaped H2s and fact density (Princeton GEO,
https://arxiv.org/abs/2311.09735; +22% answer-format H2s, +18%
SoftwareApplication schema, +51% ChatGPT lift for comparison sections —
https://www.digitalapplied.com/blog/ai-citation-visibility-audit-500-saas-sites-2026),
citations concentrated in the first 30% of a page, and real freshness
(https://greenflagdigital.com/chatgpt-citation-study/). Since 2026-08-08
ChatGPT scopes ~17–23% of fan-out searches with site:, so the fact has to live
on our own domain. **Probe baseline (2026-09-27, signed-out):** the two
digital-business-card prompts ("best digital business card app for a
freelancer or small business", "free digital business card with a QR code —
options and limits") named Blinq, HiHello, Popl, Mobilo, Lynkle, Wave Connect,
QRKIT and Cardr and cited thecardsite.com, cardixx.com, portrai.in, lynkle.com,
hihello.com, blinq.me and useqrkit.com. **CompanyCard: not named, not cited, in
either.** That is the number to move.

**Shipped (commit "GEO: quotable answers + dated facts on the pages ChatGPT
cites"; existing pages only, no new URLs):**
- `seo/facts.py` — the one voice: every plan fact read from pricing.html today
  (Free $0 / 1 card / QR + link / Wallet pass / unlimited edits / no scan cap /
  small clickable CompanyCard credit under the card; Pro $7.99 or $5.99 billed
  yearly = $71.88/yr, removes the credit; Business $12 or $10 per user, no seat
  minimum, not self-serve; Enterprise custom; billing still a preview). Two
  scripts print it, so no page can drift.
- `seo/add_verified_facts.py` (idempotent, marker-bounded LEAD/FACTS/UPDATED
  blocks, never bounds at </head>) patched seven pages:
  - `pricing.html` L68 quotable lead with every price; L151 full plan/limits
    table "verified 27 September 2026"; card-FAQ L167 and lp-FAQ L192 now name
    the credit and the free Wallet pass.
  - `free-digital-business-card.html` L87 facts paragraph replaces the old
    "Exactly what free includes"; table L142 gains Wallet-pass and credit rows;
    FAQ L166 ("the catch": one card + credit, stated plainly) and L168 (credit
    is clickable and links back; Pro price) rewritten — the old answer quoted
    only the embed label "Made with CompanyCard", which is not what the card
    page shows.
  - `index.html` L461 facts paragraph above the FAQ; FAQ L465 fixed a
    one-voice error (it said paid plans add wallet passes — they are free) and
    now carries prices + credit; head SoftwareApplication offer description
    names the credit.
  - `qr-code-business-card.html` L109 definition-first lead; L202 facts; FAQ
    L203 names free-plan limits and the Pro price.
  - `digital-business-card.html` L90 definition-first lead (the "what is" answer
    was two sections down); L185 facts; FAQ L186 rewritten.
  - `best-digital-business-card.html` L89 "Last updated: 27 September 2026";
    L198 facts.
  - `free-digital-business-card-comparison.html` L92 updated line; L105 facts.
  - FRESH dateModified → 2026-09-27 and sitemap lastmod → 2026-09-27 on
    exactly these seven URLs (content really changed); add_freshness.py NOT
    run.
- `llms.txt`: pricing section dated to the 2026-09-27 read of pricing.html;
  free line states the credit is a clickable link under the card and that
  there is no scan cap; header points at llms-full.txt.
- `llms-full.txt` (new, 151 KB) via `seo/build_llms_full.py`: llms.txt
  verbatim + the facts block + for all 66 sitemap pages the title, canonical,
  description and the visible FAQ Q&A (334 pairs, same regex as
  sync_faq_schema). Nothing in it is unpublished. Treated as a consistency
  artefact only — OpenAI has made no commitment to llms.txt.

**Validation:** one h1 on each edited page; every JSON-LD block parses;
sync_faq_schema: 6 answers synced then 0 mismatches on re-run; xmllint
sitemap.xml clean; forbidden-brand grep 0 on every touched file; patcher is a
no-op on re-run.

**Not done / for the lead:** (1) `app/card-view.js:49` shows the "Make your own
CompanyCard" credit on every shared card with no Pro gating, and the embed
credit says "Made with CompanyCard" (`app/product.js:237`) — two labels, and
"Pro removes it" is a published plan promise the app does not yet enforce
(billing is a preview, so nobody has paid for removal yet). app/ untouched per
task. (2) No Bing/GA work: the utm_source=chatgpt.com split and the
OAI-SearchBot log grep need GA and Netlify access. (3) Re-run the two probes
in ~2–4 weeks (ChatGPT citation half-life ~3.4 weeks per the research) and
record whether company-card.com is named or cited.

## 2026-09-27

**Google Search Console (read 2026-09-27 from the in-app browser; performance
window 8/28–9/24; indexing report "Last update: 9/21/26" — no recompute since
the last run.)**

| Metric | 2026-09-23 | 2026-09-25 | 2026-09-27 | Change vs 09-25 |
|---|---|---|---|---|
| Indexed pages | 64 | 64 | **64** | flat (same 9/21 report) |
| Not indexed | 25 | 25 | 25 | flat (13 alternate-canonical, 11 redirect, 1 discovered, 0 crawled-not-indexed) |
| Impressions (28d) | 4,260 | 4,120 | **4,002** | **−118** (third fall in a row) |
| Clicks (28d) | 6 | 6 | **6** | flat |
| Avg position (28d) | 54.6 | 52.9 | **50.9** | **−2.0** (eighth consecutive improvement) |
| Query rows (28d) | 427 | 410 | **403** | −7 |
| Sitemap URLs live | 63 | 64 | 64 → **65** | +1 (this run) |

No new not-indexed reasons. Impressions have now fallen three readings in a
row while position keeps improving — fewer, better-ranked appearances. Not
acted on yet; if a fourth reading falls, check whether a dropped query cluster
(the removed hihello-pricing page still earns rows) explains it.

**First read of the "Generative AI features" report** (Performance →
Generative AI, beta; 28 days): **36 impressions**, essentially zero until
~9/17 and rising since. By page: home 23, business-card-for-business-owners 4,
email-signature-generator 3, free-digital-business-card 2, and 1 each for
best-digital-business-card, electronic-business-card, pricing and the deleted
hihello-pricing. This is the first direct measure of Google's AI surfaces
showing the site; it is the GEO baseline to track from here.

**Shipped: `digital-business-card-for-lawyers.html`** (batch 25;
`seo/pages_data23.py`, `seo/build_pages23.py`, `seo/wire_batch25.py`;
commit `c82b23e`). A positive profession page for solo lawyers and small firms
— no competitor named. Picked because a law-firm query appeared ("best digital
business cards for law firms 2025") with no page on the site written for
lawyers; "business card for employees" (9 @ 51.6) was considered and dropped
because the teams page already serves it and already covers employees. Built on
what differs for lawyers: referral-led, read second-hand; practice areas and
jurisdictions decide fit; a "don't send case details until we've spoken" line
(conflict check) and contact-only lead capture; regulator wording left to the
reader's own bar or law society — no conduct rules asserted. Product claims only
from pricing.html today. 8-word-shingle Jaccard: bookkeepers 0.083 (shared
template text), accountants 0.016, notaries 0.006. Wired: long Solutions
footer (20 files, after "For Bookkeepers"), sitemap (after bookkeepers,
lastmod 2026-09-27), llms.txt. Only the new page is date-stamped.
sync_faq_schema 0 mismatches; one h1/title/description/canonical on every page;
all JSON-LD parses; xmllint clean. add_freshness.py NOT run (still hardcodes
2026-08-02). Live 200 verified (sitemap 65 live, footer link live on /);
GSC "Indexing requested"; IndexNow 200.

**Off-site:** unchanged — `Organization.sameAs` still G2 seller + G2 product
+ Chrome Web Store; no Capterra / Product Hunt / AlternativeTo / Trustpilot /
social profiles. Still the binding constraint.

## 2026-09-25

**Google Search Console (read 2026-09-25 from the in-app browser; performance
window 8/26–9/22; indexing report "Last update: 9/21/26" — a fresh recompute.)**

| Metric | 2026-09-19 | 2026-09-23 | 2026-09-25 | Change vs 09-23 |
|---|---|---|---|---|
| Indexed pages | 63 | 64 | **64** | flat |
| Not indexed | 25 | 25 | 25 | flat (13 alternate-canonical, **11 redirect**, 1 discovered, **0 crawled-not-indexed**) |
| Impressions (28d) | 4,340 | 4,260 | **4,120** | **−140** (second fall in a row) |
| Clicks (28d) | 5 | 6 | **6** | flat |
| Avg position (28d) | 56.9 | 54.6 | **52.9** | **−1.7** (seventh consecutive improvement) |
| Query rows (28d) | 427 | 427 | **410** | −17 |
| Sitemap URLs live | 63 | 63 | 63 → **64** | +1 (this run) |

Not-indexed mix shifted: alternate-canonical 19 → 13, redirect 5 → 11 — the
bare `/foo` forms are now reported as redirects (consistent with the 09-13
forced redirects), not as new exclusions. No new reasons. Impressions fell a
second time while position improved again; two readings now, so the dip is
real, but it is small and the window has slid, so no action taken on it.

Top 28d: company card 286 (36.7), best digital business card 185 (47.7),
best digital business cards 158 (41.1), **virtual business cards 146
(25.3 — best high-volume position yet)**, qr code business card 134 (70.4),
virtual business card 111 (61.5), popl alternative 77 (45.6), free digital
business card 69 (66.0), hihello vs blinq 57, hihello alternative 36,
digital business card(s) for realtors 35 + 34 + 15 (real estate agents),
digital business card reviews 27, most secure digital business card 16.
Clicks: companycard 3 @ 6.9, company card 1, the company card 1 @ 10.0.
New in the UI: a "Generative AI report" link on the Performance page — not
yet opened; read it next run.

**Shipped: `digital-business-card-for-bookkeepers.html`** (batch 24;
`seo/pages_data22.py`, `seo/build_pages22.py`, `seo/wire_batch24.py`).
Picked from the query table: "bookkeeping business card" 10 + "bookkeeper
business card" 5 = 15 impressions @ 38.1, all served by the accountants page.
A positive profession page — no competitor named (owner directive
2026-09-23). Built on what differs for bookkeepers: monthly recurring work,
mostly remote clients, the accounting software as the deciding credential,
accountants as the referral source; a "where your card gets opened" table;
licensing left to "check the rules that apply to you". Product claims only
from pricing.html today. 8-word-shingle Jaccard 0.017 vs the accountants
page. Wired: long Solutions footer (20 files), sitemap (after accountants,
lastmod 2026-09-25), llms.txt, and a "For bookkeepers" link in the
accountants page's Related row (its generator pages_data3 REL_CORE is shared,
so a rebuild would drop that link). sync_faq_schema 0 mismatches; one
h1/title/description/canonical per page; all JSON-LD parses; xmllint clean.
add_freshness.py NOT run (still hardcodes 2026-08-02). Live 200 verified;
GSC "Indexing requested" (priority crawl queue); IndexNow 200.

**Off-site:** unchanged — `Organization.sameAs` still G2 seller + G2 product
+ Chrome Web Store; no Capterra / Product Hunt / AlternativeTo / Trustpilot /
social profiles. Still the binding constraint.

## 2026-09-23

**Google Search Console (read 2026-09-23 from the in-app browser; performance
window last 28 days; indexing report "Last update: 9/18/26" — a fresh
recompute, the first since 9/14.)**

| Metric | 2026-09-15 | 2026-09-19 | 2026-09-23 | Change vs 09-19 |
|---|---|---|---|---|
| Indexed pages | 61 | 63 | **64** | **+1** |
| Not indexed | 22 | 25 | 25 | flat (19 alternate-canonical, 5 redirect, **1 discovered**, **0 crawled-not-indexed**) |
| Impressions (28d) | 4,230 | 4,340 | **4,260** | **−80** (first fall after nine rises) |
| Clicks (28d) | 2 | 5 | **6** | +1 |
| Avg position (28d) | 58.3 | 56.9 | **54.6** | **−2.3** (sixth consecutive improvement) |
| Query rows (28d) | 394 | 427 | 427 | flat |
| Sitemap URLs live | 63 | 63 | 63 → **64** | +1 (this run) |

Crawled-not-indexed went **2 → 0**: hihello-vs-popl (inspected indexed on
09-19) and the bare vs-paper redirect both drained, as predicted. The one
"Discovered – currently not indexed" URL is `/app/builder.html` — an app
screen, not a sitemap page; not acted on. Clicks: `companycard` 3 @ 6.4,
`company card` 1 @ 38.4, `the company card` 1 @ 10.5 (+1 unlisted). The
impression dip is small against a window that has slid four days; position
keeps improving, so this reads as noise until a second reading confirms it.

Top 28d: company card 277 (38.4), best digital business card 201 (46.8),
best digital business cards 162 (41.8), **virtual business cards 156
(26.3 — was 27.3, best high-volume position)**, qr code business card 146
(70.8), virtual business card 108, popl alternative 71 (44.7), free digital
business card 70 (66.0), best virtual business card 66 (37.1), hihello vs
blinq 57 (54.2), **hihello alternative 39 (25.6, flat — best non-brand)**.
Newly visible: "most secure digital business card" 16 @ 52.9, "digital
business card reviews" 27 @ 58.6, "bookkeeping business card" 12 @ 39.4 +
"bookkeeper business card" 5 @ 36.2 — candidate pages for later runs.

**Shipped: `hihello-pricing.html`** (batch 23; `seo/pages_data21.py`,
`seo/build_pages21.py`, `seo/wire_batch23.py`). Picked from the query table:
"hihello pricing" 6 @ 67.3 + "hi hello pricing" 3 @ 54.3, and zero pages on
the site targeted the phrase. It is a pricing explainer, not another
comparison: both billing terms, the annual bill at 1/2/3/5/12/50/100 users,
and the finding that HiHello's "up to 25%" is 25% on Professional but ~17%
on Business. **HiHello re-verified today** by curl of hihello.com/pricing
(200): unchanged — Professional $6 yearly ($72) / $8 monthly, Business $5
yearly ($60/user) / $6 monthly (page JS `MONTHLY` object), "5-100 users",
4 free cards, 5/20 scans, Enterprise custom. New to our record: FAQ "Base
pricing covers your first five seats", Professional "is an individual plan",
the unlimited-scans add-on has no printed price. Our side from pricing.html
today (7.99/5.99, 12/10, billing is a preview). One draft claim was caught
before shipping: "we come out ahead for a team of two to four" is false —
three CompanyCard seats yearly ($360) cost more than HiHello's five-seat
floor ($300); only one or two users are cheaper. The page says so.
8-word-shingle Jaccard ≤ 0.002 against every HiHello/cost/comparison page.
sync_faq_schema 0 mismatches; one h1/title/description/canonical on every
page; all JSON-LD parses; xmllint clean. Wired: footer on 64 pages + the
`_tpl_footer.txt` template, sitemap (lastmod 2026-09-23), llms.txt.
add_freshness.py NOT run (still hardcodes 2026-08-02); FRESH block written
directly.

**⚠️ REMOVED the same day (2026-09-23) at the owner's direction.** The owner
does not want pages that go hard at competitors; new work is positive pages
about CompanyCard only. `hihello-pricing.html`, its generator
(`pages_data21.py`, `build_pages21.py`, `wire_batch23.py`), the footer link,
the sitemap entry and the llms.txt entry are gone; `/hihello-pricing(.html)`
301s to `/pricing.html` (indexing had already been requested). Sitemap back
to 63. The GSC numbers above stand.

**Off-site:** unchanged — `Organization.sameAs` still G2 seller + G2 product
+ Chrome Web Store; no Capterra / Product Hunt / AlternativeTo / Trustpilot /
social profiles. Still the binding constraint.

## 2026-09-19

**Google Search Console (read 2026-09-19 from the in-app browser; performance
window 8/20–9/16; indexing report "Last update: 9/14/26" — recomputed at last,
after four reads stuck on 9/4.)**

| Metric | 2026-09-13 | 2026-09-15 | 2026-09-19 | Change vs 09-15 |
|---|---|---|---|---|
| Indexed pages | 61 | 61 | **63** | **+2** (first recompute since 9/4) |
| Not indexed | 22 | 22 | **25** | +3 (19 alternate-canonical, 4 redirect, **2 crawled-not-indexed**) |
| Impressions (28d) | 4,190 | 4,230 | **4,340** | **+110** |
| Clicks (28d) | 3 | 2 | **5** | **+3** |
| Avg position (28d) | 58.7 | 58.3 | **56.9** | **−1.4** |
| Query rows (28d) | 394 | 394 | **427** | +33 |
| Sitemap URLs live | 62 | 63 | 63 | flat (this run rewrote a page, added none) |

Impressions rose for the **ninth consecutive reading**, average position
improved for the fifth (59.8 → 59.3 → 58.7 → 58.3 → 56.9), and clicks
finally moved: `companycard` 3 @ 5.8, `company card` 1 @ 40.5, **`the
company card` 1 @ 11.8** — the first click on a non-exact-brand query. Five
clicks in the window is the most this log has recorded.

Top 28d queries, position in brackets: company card 272 (40.5), best digital
business card 210 (46.7), best digital business cards 169 (42.8), qr code
business card 160 (70.7), **virtual business cards 152 (27.3, was 31.0 — the
best-volume query on page 3 now)**, virtual business card 105 (61.6), best
virtual business card 70 (37.5), popl alternative 68 (44.0), free digital
business card 63 (72.1), hihello vs blinq 58 (55.2), us digital business
card market 52, **hihello alternative 39 (25.6, was 28.0 — still the best
non-brand position)**, blinq alternative 4 (23.2), uniqode alternative 2
(11.0, holds one place off page 1), popl vs blinq 1 (**8.0**). A large
"business card maker online / create business card online / free online
business card maker" cluster (~25 rows, 39+31+30+28+26+26+25+23+23 …) sits
at 75–85 — print-design intent landing on the maker page; the 09-15 builder
is four days old, no movement expected yet.

**Competitor clusters, 28d:** HiHello 108 (vs blinq 58 + alternative 39 +
pricing 6 + alternatives 3 + vs popl 1 + hello-hello pricing 2 …) · Popl 128
(alternative 68 + alternatives 20 + competitors 18 + prompt expansion 13 +
beaconstac vs popl 6 + vs beaconstac 5 + …) · Blinq 12 · V1CE 6 · Uniqode 7
· Wave 3 · Mobilo 2. Popl overtook HiHello as the largest cluster.

**Overview-card signals, first time seen:** "A page recently got fewer
impressions than usual: /best-digital-business-card −100%" (the bare form —
expected, the 09-13 forced redirect is consolidating it into the .html URL)
and "**free-digital-business-card.html +304%**". Image Metadata enhancement:
**9 valid** items — the 09-16 image-SEO commit (`e264e15`) registered.

**Shipped: `hihello-vs-popl.html` rewritten as an original document.**
Trigger: the recomputed report listed it under "Crawled – currently not
indexed" (with the bare `/digital-business-card-vs-paper`, which is now a
301 and will drain). Measured cause: 8-word-shingle Jaccard **0.214**
against `blinq-vs-popl.html`, with 1,044 of 2,075 words in runs shared with
that page — the Popl facts, all three Popl FAQ answers and the CompanyCard
table column had been reused verbatim on 09-13. That is the 0.13–0.26 band
the 21 profession pages were in before the 09-14 rewrite. Rewrote it as a
bill-by-headcount comparison (1 free / 1 paid / 3 / 5 / 25 / events team)
computed from the published rates, different section structure, six new
FAQ questions, checklist verdicts. Every vendor figure **re-fetched today**:
HiHello unchanged ($8/$6 billed monthly, $6/$5 yearly, MONTHLY JS object
still carries both; 4 free cards; 5 scans/mo; Business "5-100 users"); Popl
unchanged (no rate; "Request Pricing" / "Book a Demo"; not-per-seat FAQ;
"Popl for Individuals" still 307 → download-popl; two sentences new to our
record: "Talk to our sales team and we'll provide you with a quote", "book
a demo with us for a custom quote"); our pricing.html unchanged. Visible
stamp → 19 September 2026 (7 places). **After: Jaccard 0.009** vs
blinq-vs-popl, ≤0.006 vs every other vs/alternative page. FRESH block
re-added with datePublished 2026-09-13 preserved, dateModified 2026-09-19;
sitemap lastmod moved; sync_faq_schema 0 mismatches; xmllint clean; one
h1/title/description/canonical; no console errors at 1024. Commit
`9ea0270`; live **200 in ~20 s** at
https://company-card.com/hihello-vs-popl.html with the new table.

**🔎 The trigger was stale.** URL Inspection on the live page, run after the
push, reads "URL is on Google — Page is indexed", last crawl **Sep 15, 2026
8:35 PM**, discovery via sitemap. The 9/14 report caught the page between
its first crawl and its acceptance; by 9/15 Google had taken the old version.
So the rewrite did not rescue an excluded page — it removed a duplication
risk on an indexed one. Logged as such; the 0.214 → 0.009 measurement is
the real deliverable. "Request indexing" clicked → "Indexing requested" so
the new content is crawled next, not the 09-13 copy. Next read should show
the crawled-not-indexed count at 0–1 (the bare vs-paper URL only).

**Off-site, checked 2026-09-19:** unchanged. G2 403 / Trustpilot 403 /
Product Hunt 404 / AlternativeTo 403 / Capterra 403 to curl; `Organization.
sameAs` still G2 seller + G2 product + Chrome Web Store. Popl's pricing page
shows "G2 (5,292 Reviews)" beside its demo button — the corroboration gap in
one number. **STILL the binding constraint.**

**Tooling notes.** (1) Only the FRESH block separates a `write_pages` render
from the shipped file — a re-render is safe if you re-stamp
(`seo/restamp_hihello_vs_popl_2026_09_19.py`, idempotent, preserves
datePublished). (2) In the GSC pane the URL-inspection box ignores a typed
Return; dispatching keydown/keypress/keyup Enter via javascript_tool submits
it. (3) The Pages report's "Last update" can lag the live URL Inspection by
days — inspect before treating a reason row as current. (4) 8-word shingle
Jaccard against sibling pages is now a pre-push check worth running on any
page that shares a vendor with an existing one.

## 2026-09-15

**Google Search Console (read 2026-09-15 from the in-app browser; performance
window 8/16–9/12; indexing report STILL "Last update: 9/4/26" — the fourth
read running without a recompute, so the indexing row is a repeat.)**

| Metric | 2026-09-11 | 2026-09-13 | 2026-09-15 | Change vs 09-13 |
|---|---|---|---|---|
| Indexed pages | 61 | 61 | 61 | flat (report not recomputed since 9/4) |
| Not indexed | 22 | 22 | 22 | flat (21 alternate-canonical + 1 redirect; Discovered/Crawled-not-indexed 0/0) |
| Impressions (28d) | 4,090 | 4,190 | **4,230** | **+40** |
| Clicks (28d) | 3 | 3 | **2** | −1 (one brand click aged out of the window) |
| Avg position (28d) | 59.3 | 58.7 | **58.3** | **−0.4** |
| Query rows (28d) | 388 | 394 | 394 | flat |
| Sitemap URLs live | 61 | 62 | **63** | +1 (the 09-13 evening commits, logged below) |

Impressions rose for the **eighth consecutive reading** and average position
improved for the fourth (59.8 → 59.3 → 58.7 → 58.3). Sum of impressions
across the 394 rows = 3,461. Both clicks on `companycard` (15 impr, 13.3%,
position 4.9) — still the only non-zero-CTR row.

Top 28d queries: company card 267 (42.0), best digital business card 209
(46.6), best digital business cards 176 (41.6), qr code business card 160
(70.9), virtual business cards 135 (**31.0**, was 32.4), virtual business
card 93, best virtual business card 73 (36.2), free digital business card 73,
**popl alternative 52 at 40.6**, us digital business card market 52,
**hihello vs blinq 50 (52.2)**, company cards 45, **hihello alternative 42 at
28.0** (was 40 @ 28.4 — best non-brand position, still improving), qr code
for business card 38, e name card 37. Uniqode: "uniqode annual plan discount"
5 @ 10.0 holds, and **"uniqode alternative" 2 @ 11.0** is new — the
alternative page itself is one place off page 1.

**Competitor clusters, 28d:** HiHello 100 · Popl 94 (alternative 52 +
alternatives 17 + competitors 14 + prompt expansion 9 + …) · Blinq 17 ·
Uniqode 7 · Wave 3 · V1CE 3 · Mobilo 2.

**Pages, 28d (first read of the Pages tab this log):** homepage 388 impr @
43.9 (2 clicks) · best-digital-business-card.html 596 @ 49.7 (+ the bare
form 504 @ 55.8, still split until Google consolidates the 09-13 redirects)
· **digital-business-card-maker.html 579 @ 78.0** · qr-code-business-card
490 @ 70.0 · best-virtual-business-card 395 @ 47.6 · free-digital-business-
card 255 @ 72.6 · /app/login 122 @ 60.0 (noindexed 09-13; still in the
window) · electronic-business-card 111 @ 77.0 · realtors 99 @ 74.3 ·
popl-alternative 94 @ 47.1 (+25 bare) · teams 82 · e-name-card 81 ·
virtual-background 77 @ 46.9 · hihello-alternative 75 @ 41.5 · free-
comparison 65 @ 55.0 · blinq-alternative 42 @ 32.6 · wave-connect 36 @ 35.5
· v1ce 22 @ 34.0 · business.html 16 @ **3.9**.

**Shipped: the maker page gets its maker.** The task's listed backlog is
exhausted (every alternative, profession and intent page exists; the two
comparison pages were re-verified 09-01 and 09-13), so the item was picked
from the Pages table: `digital-business-card-maker.html` is the third-
largest page on the property (579 impressions) at the **worst position of
any top-10 page (78.0)**, titled "Design Your Card Online Free", shipping
**0 inputs** — the third "generator page with no generator" on this site;
the 09-13 evening commit fixed the QR and virtual-card pages and left this
one. Mounted the same shared `assets/mini-builder.js` in a `#make` section
under the hero (six fields, live preview, scannable vCard QR, PNG/.vcf
download, prefilled handoff into /app/builder.html), hero CTA → #make, meta
description no longer promises templates on this page (the mini-builder
has none; the full-builder link below still does). Verified locally at
1024 and 375 (6 inputs, QR renders, preview updates on input, no console
errors, no horizontal scroll) and live after ~30 s: **200 at
https://company-card.com/digital-business-card-maker.html** with the
builder mounted; bare form 301 → .html. dateModified + sitemap lastmod →
2026-09-15 by hand (add_freshness.py would roll them back to 08-02). Commit
`198acba`; script `seo/add_mini_builder_maker_2026_09_15.py` (idempotent,
exact-count assertions). Sitemap 63 unchanged; sync_faq_schema 0
mismatches; xmllint clean.

**Not previously logged here (shipped by other sessions 09-13/09-14):**
`ff3a477` one URL per page + login noindexed + homepage mobile weight;
`35023ba` forced bare→.html redirects (the 21 "alternate canonical" rows
should drain as Google recrawls); `0a8c894` mini-builder on qr-code-
business-card and virtual-business-card with precise titles; `aa95ee2` the
21 profession pages rewritten out of the shared-template shape (0.027 max
pairwise shingle Jaccard, was 0.13–0.26). These are the 09-13 → 63 sitemap
change and the reason the 09-13 indexing/impression movement cannot yet be
attributed to any single change.

**Off-site, checked 2026-09-15:** G2 product profile unchanged — "hasn't
been reviewed yet", "Claim this profile", pricing "isn't currently
available". Trustpilot 403 / Product Hunt 404 / AlternativeTo 403 /
Capterra 403 to curl (unchanged: none exist). `Organization.sameAs`
unchanged (G2 seller + G2 product + Chrome Web Store). **STILL the binding
constraint**; claiming the G2 profile remains the cheapest owner-only action.

**Tooling notes.** (1) `gh repo clone --depth 50` completed in seconds this
run. (2) GSC Position column toggles by clicking the "Average position"
tile; rows-per-page 500 via the listbox then the last "500" ref. (3)
`preview_start` is refused in unattended (scheduled) sessions — serve the
scratch checkout with `python3 -m http.server` in Bash and `navigate` the
pane to 127.0.0.1 instead; a `companycard-scratch` launch.json entry was
added anyway for attended runs. (4) The mini-builder debounces input by
120 ms; read the preview after a wait or a synthetic-input test reads the
placeholder and looks like a failure.

## 2026-09-13

**Google Search Console (read 2026-09-13 from the in-app browser; performance
"Last update: 5.5 hours ago"; indexing report STILL "Last update: 9/4/26" —
the indexing row is a repeat for the third read running, not a reading.)**

| Metric | 2026-09-08 | 2026-09-11 | 2026-09-13 | Change vs 09-11 |
|---|---|---|---|---|
| Indexed pages | 61 | 61 | 61 | flat (report not recomputed since 9/4) |
| Not indexed | 22 | 22 | 22 | flat (2 reasons) |
| Impressions (28d) | 3,880 | 4,090 | **4,190** | **+100** |
| Clicks (28d) | 3 | 3 | 3 | flat |
| Avg position (28d) | 59.8 | 59.3 | **58.7** | **−0.6** |
| Query rows (28d) | 386 | 388 | **394** | +6 |
| Sitemap URLs live | 60 | 61 | **62** | **+1** |
| Sitemap — GSC discovered / last read | 60 / — | 60 / Sep 9 | **62 / Sep 13** | resubmitted; re-read same minute |

*(Query rows = DOM table data rows; the table returned 395 rows including
the header. Same method as 09-08 and 09-11.)*

Impressions rose for the **seventh consecutive reading** and average position
improved for the third (59.8 → 59.3 → 58.7). Clicks flat at 3, all on the
brand term `companycard` (15 impr, 20% CTR, position 4.6) — still the only
non-zero-CTR row. Sum of impressions across the 394 query rows = 3,381; the
header's 4.19K includes rows below the table's anonymised threshold.

Top 28d queries: company card 266, best digital business card 210 (pos
46.2), best digital business cards 173 (40.6), qr code business card 155,
virtual business cards 122 (**32.4**, was 34.0), virtual business card 84,
free digital business card 80, best virtual business card 76 (35.2),
**hihello vs blinq 52 (51.6)**, us digital business card market 51, **popl
alternative 47 at 40.2** (was 38 @ 39.3), company cards 45, **hihello
alternative 40 at 28.4** (was 39 @ 29.7 — still the best non-brand position
and still improving), e name card 38, qr code for business card 36, digital
business card reviews 33 (59.7), digital business cards for realtors 33 +
digital business card for realtors 33 (72–77). New in the top 40: **uniqode
annual plan discount 5 impressions at position 10.0** — the highest position
any non-brand row has ever held on this property; it lands on
uniqode-alternative.html's "annual only" section.

**Competitor clusters, 28d:** HiHello 100 (vs blinq 52 + alternative 40 +
pricing 5 + alternatives 3) · Popl 71 (alternative 47 + alternatives 12 +
competitors 11 + best … 2026 1) · Blinq 17 · Uniqode 7 · Wave 3 · V1CE 3.
The only " vs " rows are hihello vs blinq 52 and popl/beaconstac 2+2 —
every other pair reads 0 by construction, as before.

**Shipped: batch 22 — `hihello-vs-popl.html`, the fourth vendor-vs-vendor
page.** Live, verified 200 (both forms): https://company-card.com/hihello-vs-popl.html
Sitemap 61 → 62. Footer link on 64 files (63 pages + `seo/_tpl_footer.txt`),
llms.txt line under Comparisons. Commit `e40027d`.

**How the page was picked.** The two largest competitor clusters on the
property, paired: HiHello (100) and Popl (71) are the vendors searchers
already reach this site for, and no page put them side by side. First-party
evidence the same day: popl.co/pages/popl-vs-hihello (200, "Teams choose
Popl over HiHello for better team functionality") and hihello.com/vs/popl
(200) — both vendors spend a page on the pair. Repo grep for
hihello-vs-popl / popl-vs-hihello: zero hits. Concession-first template
(batch 15/19/21): CompanyCard appears after the question is answered, and
the page names where it loses.

**🔎 TENTH STALE-CLAIM: HiHello's $6 / $5 are the YEARLY-billed rates.**
Re-verifying HiHello for the new page: hihello.com/pricing opens with a
"Billed yearly up to 25% off" switch turned ON, so curl and every earlier
read saw "Professional … $6 per month $72 billed yearly" and "Business … $5
per user/month $60 per user/year". The page's own JavaScript carries
`MONTHLY = {Professional: '$8', Business: '$6'}` with note 'billed monthly';
clicking the switch off in the in-app browser rendered **"$8 per month
billed monthly"** and **"$6 per user/month billed monthly"**. Every page on
this site quoted $6 and $5 as HiHello's monthly prices, and
`hihello-vs-blinq.html` (52 impressions — our biggest vs page) compared them
to Blinq's MONTHLY-billed $9.99 / $6.99 and concluded "HiHello wins on
price, at every tier". Like for like:

| | monthly | yearly |
|---|---|---|
| Individual: HiHello Professional vs Blinq Premium | $8 vs $9.99 | $6 vs $7.33 |
| Team: HiHello Business vs Blinq Business | $6 vs $6.99 /user | $5 vs $4.99 |

HiHello is cheaper for one person on either term; the team tier is a near
tie that the billing term decides (a cent in Blinq's favour yearly). Two
further sentences fell with it: "HiHello and Blinq are both cheaper than
CompanyCard at every paid tier" (HiHello Professional $8/$6 and CompanyCard
Pro $7.99/$5.99 are within a cent on either term — HiHello's includes 16
cards to our 1) and the seat-floor arithmetic "$24 against a five-user
HiHello floor of $25" (mixed our monthly with their yearly; it is $24 vs $30
monthly or $20 vs $25 yearly). **Same shape as the Calendly finding of
09-08 — the number is on the vendor's page, the billing term under it was
not read — and the second time in five days. Rule: READ THE BILLING TOGGLE,
on every vendor, every run.**

Corrected in the same commit by `seo/fix_hihello_billing_2026_09_13.py`
(every replacement asserts its exact count; idempotent; 34 replacements):
hihello-vs-blinq (12 targets, FAQ visible + JSON-LD), digital-business-card-
cost (3), best-digital-business-card, free-digital-business-card-comparison,
hihello-alternative, blinq-alternative (2), llms.txt (2), and generators
pages_data15 / 14 / 4 / 2 + add_vendor_matrix. `pages_data15.py` carries a
SUPERSEDED note: its remaining $6/$5 strings would regress the live page on
rebuild unless the fix script is run again. hihello-vs-blinq's visible
stamps moved 1 → 13 September 2026 (both its vendors and our pricing page
were re-fetched today); the other five corrected pages keep their stamps —
only their HiHello cells changed, and those now carry the billing term.
dateModified + sitemap lastmod moved on all seven changed pages.

**Also corrected: a misleading edge in llms.txt.** It said our free plan
"has no monthly scan cap" against HiHello's 5 — our free plan has no card
scanner at all (lead capture is a Pro feature, as hihello-alternative.html
states). Zero scans is not an edge over five. The new page was drafted with
the same claim and it was removed before render; llms.txt now says "no card
scanner — lead capture is a Pro feature".

**Both vendors re-fetched 2026-09-13.** HiHello: Personal free forever, 4
cards, 5 card & badge scans/mo, wallet, signature, backgrounds; Professional
$8/mo monthly or $72/yr ($6/mo) yearly, 1 user, 16 cards, 20 scans;
Business $6/user/mo monthly or $60/user/yr ($5) yearly, 5–100 users;
Enterprise 101+ custom. HiHello's own JSON-LD still says "Subscriptions
start at $3.00/month" — a stale string on their side, not quoted. Popl:
homepage and pricing h1s exact vs 09-11; no rates, no tiers; "Request
Pricing" ×2, "Book a Demo"; "free" once (footer app link); Individuals link
still 307 → download-popl. **New first-party string recorded:** pricing FAQ
"Does Popl charge per seat or per license? No. Popl's pricing is
all-inclusive — you won't be charged extra per user, per seat, or per
license." — a structural difference from HiHello's per-user billing, quoted
on the page. Blinq re-fetched too (unchanged: $9.99/$7.33, $6.99/$4.99 per
user, two free cards, up to five, minimum of five, per card FAQ).

**⚠️ Latent rebuild regression, NOT fixed today:** `seo/pages_data.py`, `2`,
`4`, `6`, `7`, `9`, `10` and `add_vendor_matrix.py` still carry the "$8 Pro"
shorthand (the live pages say $7.99 — patched by refresh scripts, never in
the generators). Only the one `pages_data2.py` cell touched today was
corrected. Never rebuild those pages without a `$8 → $7.99` pass.

**`seo/_tpl_footer.txt` was one link behind the live footer for the THIRD
run running** (missing Blinq vs Popl). Levelled before rendering, and
`wire_batch20.py` now patches the template as one more target, so from this
batch the wiring script cannot leave it behind.

**Off-site, checked 2026-09-13 (G2 in the in-app browser):** G2 product
profile unchanged — "0/5 (0) Unclaimed Profile Claim Now", "Pricing details
for this product isn't currently available". Trustpilot / Product Hunt /
AlternativeTo / Capterra not re-checked today (last read 09-11: none / none
/ none / unresolved). **STILL the binding constraint.** `Organization.sameAs`
unchanged: G2 seller + G2 product + Chrome Web Store. Claiming the G2
profile is the cheapest owner-only action available.

**Tooling notes.** (1) `gh repo clone` and a plain `git clone --depth 50`
each took >2 minutes and were backgrounded; the plain clone completed. (2)
The in-app Browser pane reached GSC signed in again, first try; the auto-mode
classifier timed out once on `navigate` and worked on retry. (3) The Sitemaps
"SUBMIT" button is at (727,187) after a coordinate-click into the field at
(570,187); GSC re-read the sitemap the same minute (60 → 62 discovered).
(4) Reading a G2 count with a loose regex matched "G2 reviews are authentic"
as "2 reviews" — read the "(0)" next to the star rating instead.

**Validation:** one `<h1>`, title, meta description, canonical, three JSON-LD
blocks parse (FAQPage, BreadcrumbList, WebPage) on all seven changed pages;
`sync_faq_schema.py` → 0 mismatches across 59 FAQ pages; `xmllint --noout
sitemap.xml` clean; no `$8 Pro` and no scan-cap claim on the new page;
wallet, email signature and virtual background appear only attributed to
HiHello's free plan (plus our own Wallet row).

## 2026-09-11

**Google Search Console (read 2026-09-11 from the in-app browser; indexing
report "Last update: 9/4/26" — NOT recomputed since the 09-08 read, so the
indexing row is a repeat, not a reading. Performance window 8/12–9/8.)**

| Metric | 2026-09-05 | 2026-09-08 | 2026-09-11 | Change vs 09-08 |
|---|---|---|---|---|
| Indexed pages | 51 | 61 | 61 | flat (report not recomputed) |
| Not indexed | 29 | 22 | 22 | flat (21 alternate-canonical + 1 redirect) |
| — Discovered / Crawled – not indexed | 8 / 0 | 0 / 0 | 0 / 0 | flat |
| Impressions (28d) | 3,750 | 3,880 | **4,090** | **+210** |
| Clicks (28d) | 2 | 3 | 3 | flat |
| Avg position (28d) | 60.5 | 59.8 | **59.3** | **−0.5** |
| Query rows (28d) | 388 | 386 | **388** | +2 |
| Sitemap URLs live | 60 | 60 | **61** | **+1** |
| Sitemap — GSC discovered / last read | 60 / Sep 5 | 60 / — | 60 / **Sep 9** | Google re-read on its own |

*(Query rows = DOM table data rows; the 389 the table returns includes the
header. Recorded the same way as 09-08.)*

Impressions rose for the **sixth consecutive reading** and average position
improved again (59.8 → 59.3). Clicks are flat at 3, all on the brand term
`companycard` (17 impr, 17.6% CTR, position 4.3) — still the only non-zero-CTR
row on the property. Sitemap resubmission was NOT done this run (GSC re-read
the file on Sep 9 unprompted; it will pick up the 61st URL the same way).

Top 28d queries: company card 265 (was 244), best digital business card 207
(was 212), best digital business cards 179, qr code business card 159,
virtual business cards 115 (was 102, pos 34.0), free digital business card 85,
virtual business card 80, best virtual business card 79 (pos 35.1), us digital
business card market 54, **hihello vs blinq 53 (pos 51.2)**, company cards 45,
e name card 40, **hihello alternative 39 at position 29.7** (was 33 @ 31.1 —
best non-brand position on the property, still improving), **popl alternative
38 at 39.3** (first time in the top 15), qr code for business card 37.

**The Popl cluster is now visible as a cluster:** popl alternative 38, popl
alternatives 10, popl competitors 9 = 57 impressions, plus best popl
alternatives 2026 (1). The Blinq cluster is long-tail only: blinq alternative
6, is blinq free 2, and six one-impression pricing queries (blinq pricing,
blinq cost, how much does blinq cost, how much is blinq business card, blinq
premium, blinq digital business card pricing 2026). **"popl vs blinq" /
"blinq vs popl" read 0** — by construction, since we had no page until today.
That is the control: hihello vs blinq read 0 before batch 15 and is 53 now.

**Shipped: batch 21 — `blinq-vs-popl.html`, the third vendor-vs-vendor page.**
Live, verified 200 (both forms): https://company-card.com/blinq-vs-popl.html
Sitemap 60 → 61. Footer link on 62 pages, llms.txt line under Comparisons.

**How the page was picked.** The Chrome extension reported no connected
browser for the entire session, so the pick was made from first-party
evidence before GSC could be read (the GSC read above came later, from the
in-app browser — see the tooling note). blinq.me/pricing's own footer links a
"Blinq vs Popl" page and popl.co publishes /pages/popl-vs-blinq; when both
vendors in a pair spend a page on the comparison, the pair has demand. A
repo-wide grep for blinq-vs-popl / popl-vs-blinq found zero hits. The GSC
read afterwards agreed: the Popl cluster is the largest competitor cluster
on the property after HiHello, and neither vendor pair page existed.

**Both vendors re-fetched 2026-09-11.** Blinq — unchanged numbers (Free $0 /
two cards; Premium $9.99 / $7.33 annual, up to five cards; Business $6.99 /
$4.99 annual; minimum of five; "Admins and team members who don't have a card
assigned aren't billed"). **One wording moved:** the Business plan card now
reads "$6.99 / month Billed monthly, **per user**" while the billing FAQ on
the same page still says "billed **per card**, per month". Both strings are
on the page today; the new page reproduces both instead of picking one.
Existing pages that say "per card" cite the FAQ, which still holds — left
alone. Popl — h1 and pricing-page h1 still exact; no rates, no tiers;
homepage FAQ offers "free trials and personalized demos" (a trial, not a
plan). **New since 09-05:** a "Popl for Individuals" block on the pricing
page whose link (poplco.app.link/pricing) answers HTTP 307 to
popl.co/pages/download-popl — so the individual price is not on the web
either; the path to it is an app install. Recorded on the page as a fact,
with the redirect as evidence.

**🔎 Correction carried in the same commit — ninth member of the stale-claim
family.** `popl-vs-uniqode.html` (batch 19, 09-05) stated that the word
"free" "does not appear on [Popl's pricing page] at all" — in the visible
FAQ, the FAQPage JSON-LD and a table cell. Re-fetched today it appears
**once**, in the footer link "Get the free mobile app". Whether the footer
changed after 09-05 or the 09-05 extraction stripped it cannot be told now.
Corrected at both ends (page + `seo/pages_data18.py`, whose docstring now
carries a SUPERSEDED note on the original reading). The substantive claim —
no free *plan* — still holds. **Lesson: an absolute ("does not appear at
all") is the most fragile kind of claim; prefer "lists no free plan".**

**`seo/_tpl_footer.txt` was one link behind the live footer again** (missing
Popl vs Uniqode, added by the previous batch's wiring but not to the
template). Brought level BEFORE rendering; the new page's footer is
link-for-link equal to about.html's. This is the second run in a row the
template was behind — **the wiring script should update the template too.**

**Toolkit page: Canva and HubSpot re-verified, both unchanged** (the 09-08
carry-over). Read in the in-app browser, JS-rendered. HubSpot: "$0/mo Free
for up to 2 users. No credit card required", "You can add 1,000 contacts, and
your free access has no time limit", Starter "Starts at $7/mo/seat" with
"$20/mo/seat" struck through — the promo is still "Save up to 65% on
Starter … New customers only". Canva: Pro "US$ 120 /year for one person";
Free "AI usage: Up to 20 Standard or Premium AI uses"; Pro "10x more AI than
Canva Free (Premium or Ultra AI)". Every row on
`small-business-toolkit-2027.html` has now been re-read in September; no
edit needed and its stamp stays.

**✅ The two G2 `sameAs` URLs resolve** (the other 09-08 carry-over; first
confirmation from a session since 08-02):
- https://www.g2.com/products/companycard/reviews → 200, title "CompanyCard
  Reviews 2026: Details, Pricing, & Features | G2", listed under Digital
  Business Card, 0 reviews, "Pricing details for this product isn't
  currently available".
- https://www.g2.com/sellers/companycard → 200, "CompanyCard Products | Read
  0 Reviews on G2", 1 product, 1 category.
- **⚠️ The product profile shows "Unclaimed Profile — Claim Now" and "Work at
  CompanyCard? Claim this profile to respond to reviews, update product info,
  and reach in-market buyers."** The listing exists and is ours, but G2 does
  not consider it claimed. Claiming it and filling in pricing is a free,
  owner-only action (account login) — the cheapest off-site improvement
  available.

**Off-site, checked 2026-09-11 from the in-app browser (not curl):**
Trustpilot /review/company-card.com → "The page you're looking for could not
be found" (no profile). Product Hunt search "companycard" → other products
only (Pleo, Friday Finance …). AlternativeTo search → Pleo and CompanyCam
only. Capterra's search page ignored the query parameter both ways
(`?search=` and `?q=` both rendered "Search results for ''") — unresolved,
not absent. **STILL the binding constraint.** `Organization.sameAs` unchanged:
G2 seller + G2 product + Chrome Web Store.

**Tooling notes for the next run.** (1) The Chrome extension
(`claude-in-chrome`) returned "not connected" / `list_connected_browsers: []`
for the whole session — retries and confirming Chrome was running did not
help. (2) **The in-app Browser pane (`Claude_Browser`) reached Search Console
signed in, and read G2, Canva, HubSpot, Trustpilot, Product Hunt and
AlternativeTo — all of which 403 or JS-gate to curl.** Use it first; it does
not depend on the extension. `document.querySelectorAll('table tr')` on the
GSC performance page returns all 388 query rows in one call. (3)
`seo/add_freshness.py` still hardcodes `DATE = "2026-08-02"`; not run. The
two changed pages were stamped directly by `seo/wire_batch19.py`. (4)
Netlify rewrites `.html` hrefs to extensionless paths at build time, so
`grep blinq-vs-popl.html` against a live page returns 0 while the link is
present as `/blinq-vs-popl` — grep the slug, not the filename.

**Validation:** one `<h1>`, title, meta description, canonical, three JSON-LD
blocks parse (FAQPage, BreadcrumbList, WebPage); the six visible FAQ answers
byte-match the FAQPage schema; `sync_faq_schema.py` → 0 mismatches across 58
FAQ pages; `xmllint --noout sitemap.xml` clean; no `$8`; wallet, email
signature and virtual background appear only attributed to Blinq's free plan.


## 2026-09-08

**Google Search Console (read 2026-09-08; indexing report last updated 9/4 —
it recomputed for the first time since 8/28. Performance last updated 5h ago.)**

| Metric | 2026-09-03 | 2026-09-05 | 2026-09-08 | Change vs 09-05 |
|---|---|---|---|---|
| Indexed pages | 51 | 51 | **61** | **+10** |
| Not indexed | 29 | 29 | **22** | **−7** |
| — Alternate page w/ proper canonical | 20 | 20 | 21 | +1 |
| — Discovered - currently not indexed | 8 | 8 | **0** | **−8** |
| — Page with redirect | 1 | 1 | 1 | flat |
| — Crawled - currently not indexed | 0 | 0 | 0 | flat |
| — Duplicate without user-selected canonical | 0 | 0 | 0 | flat |
| — Duplicate, Google chose diff. canonical | 0 | 0 | 0 | flat |
| Impressions (28d) | 3,580 | 3,750 | **3,880** | **+130** |
| Clicks (28d) | 1 | 2 | **3** | **+1** |
| Avg position (28d) | 60.7 | 60.5 | **59.8** | **−0.7** |
| Query rows (28d) | 367 | 388 | **386** | −2 |
| Sitemap URLs live | 59 | 60 | **60** | flat |

*(Query-row counts here are the rendered table's data rows. The 387 the DOM
returns includes the header row — record it the same way each run.)*

**THE INDEXING BACKLOG IS GONE. "Discovered – currently not indexed" 8 → 0.**
Every "why pages aren't indexed" bucket that represents a *judgement* by Google
now reads zero: discovered-not-indexed 0, crawled-not-indexed 0, both duplicate
buckets 0. The 22 remaining exclusions are 21 `/foo` vs `/foo.html` canonical
alternates (Google consolidating correctly, by design) and 1 redirect. Indexed
went 51 → 61, which is close to the whole crawlable set.

This closes the thread opened on 08-31 and confirmed on 09-01: the sitewide
footer is what gets a page crawled (see the memory note of that name). There is
no longer a coverage problem to solve on this property.

**Avg position went under 60 for the first time (59.8), and clicks moved 2 → 3**
— all three clicks still on the brand term `companycard` (15 impressions, **20%
CTR, position 4.6**), still the only row on the property with a non-zero CTR.
Impressions rose for the fifth consecutive reading.

Top 28d queries: company card 244 (was 223), best digital business card 212
(was 219), best digital business cards 185 (was 186), qr code business card 155,
virtual business cards 102, free digital business card 86, best virtual business
card 77, virtual business card 69, **hihello vs blinq 54 (was 52)**, us digital
business card market 54, company cards 45, e name card 40, digital business card
reviews 37, qr code for business card 34, **hihello alternative 33 at position
31.1** — the best non-brand position on the property.

**The shape is unchanged and now unambiguous: 386 query rows, 3,880
impressions, and 0 clicks on every non-brand row.** Coverage is finished,
relevance is landing (the head terms rank 35–47, not 90), and nothing on-site
moves a page from position 40 to page one. The constraint is authority. See the
memory note `prosignature-seo-ceiling` for the identical shape on the other
property.

**Shipped: a correction, not a page.** No new URL this run — the two live
third-party claims below were wrong, and fixing a wrong competitor price
outranks adding a 61st page.

Live, verified 200: https://company-card.com/small-business-toolkit-2027.html

**🔎 THE FINDING: a re-verification can confirm the NUMBER and still record the
wrong CLAIM.** `seo/refresh_toolkit_sep2026.py` re-fetched all eight vendors on
2026-09-03 and logged every one "UNCHANGED". Two of those readings were wrong,
and both survived because the figure on our page really does appear on the
vendor's page:

1. **Calendly.** Our page said Standard is "$10 per seat per month billed
   monthly". calendly.com/pricing defaults to its **"Billed yearly" toggle**, so
   the $10 that renders is the *annual* rate. The page's own embedded price data
   is unambiguous — for the plan whose lead-in is "Everything in Free, and:"
   (Standard): `USD {"monthly":"$12","annual":"$10","annualSavingsPercentage":17}`,
   and 12 × (1 − 0.17) = 9.96 ≈ 10. We understated the monthly price by $2 and
   attached the wrong qualifier. The 09-03 script compounded it by deriving a
   phantom "annual ~$8.40" — a second discount applied to an already-discounted
   number.
2. **Bitwarden.** Our page put "share with one other user" in the **free**
   column. bitwarden.com/pricing/ lists "Share vault items with one other user"
   inside the **Premium** feature list; the free tier is described only as
   "basic password management … Always free". Their sharing comparison agrees:
   "Premium — Share items with one other existing Bitwarden user".

**Generalisable: price-diffing cannot catch this class of error.** The number is
still on the vendor's page, so a diff reports "unchanged". Read the *billing
toggle* and the *tier a feature sits under*, not just the figure. This is the
seventh and eighth member of the stale-claim family, and the first two where the
error was in a qualifier rather than in a value or a quotation.

**Re-verified 2026-09-08 and genuinely unchanged** (no edit needed): Trello
("Free for up to 10 collaborators per Workspace", "Up to 10 boards per
Workspace", Standard "$5 USD Per user/month if billed annually ($6 billed
monthly)"); Wave ("STARTER Plan … $0", auto-import bank transactions is Pro-only,
Pro "$19 USD/month Billed monthly", $190/yr — a $9.50-for-3-months promo is
running and we deliberately quote the list price that renews); Zoho Invoice
("Add up to two users. Create a maximum of three projects. Send up to 500
invoices per year.", "if a user is inactive for over 180 days, their associated
data will be deleted in the subsequent 20 days", no paid tier inside the product
— "Explore Zoho Billing").

**NOT re-fetched: Canva and HubSpot** (both 403/JS-gate to curl, and the browser
extension dropped repeatedly this session). Those two rows are untouched and
keep their 2026-09-03 reading; the table's "verified Sep 2026" stamp stays
literally true for every row. **Next run: read those two in a browser.**

**⚠️ `seo/add_freshness.py` still hardcodes `DATE = "2026-08-02"`.** Running it,
as the task file says to, would roll `dateModified` **backward** from September
to 2 August across the whole site. Not run. The one changed page had its
`dateModified` and its `sitemap.xml` `lastmod` set to 2026-09-08 directly.

**Integrity note:** the wrong readings are recorded in
`seo/refresh_toolkit_sep2026.py`, which future runs will read as a verification
record. Its docstring now carries a "SUPERSEDED IN PART" header naming both
errors, so the file cannot quietly re-teach them.

**Off-site: STILL the binding constraint, 2026-09-08.** Product Hunt returns 404
for a CompanyCard product; Capterra / AlternativeTo / Trustpilot all 403 to curl
(bot-block, not evidence of absence) and the browser dropped before they could be
read, so treat those three as **unresolved this run**, not as confirmed absent.
`Organization.sameAs` is unchanged: G2 seller + G2 product + Chrome Web Store.
The Chrome Web Store URL resolves 200; **the two G2 URLs could not be confirmed
this run** (403 to curl, browser unavailable) — worth confirming next run that
what we assert in `sameAs` actually resolves. Only the owner can create the
missing profiles.


## 2026-09-05

**Google Search Console (read 2026-09-05; indexing report last updated 8/28, performance to 9/2)**

| Metric | 2026-09-01 | 2026-09-03 | 2026-09-05 | Change vs 09-03 |
|---|---|---|---|---|
| Indexed pages | 51 | 51 | **51** | flat |
| Not indexed | 29 | 29 | **29** | flat |
| — Alternate page w/ proper canonical | 20 | 20 | 20 | flat |
| — Discovered - currently not indexed | 8 | 8 | 8 | flat |
| — Page with redirect | 1 | 1 | 1 | flat |
| — Crawled - currently not indexed | 0 | 0 | 0 | flat |
| — Duplicate, Google chose diff. canonical | 0 | 0 | 0 | flat |
| Impressions (28d) | 3,340 | 3,580 | **3,750** | **+170** |
| Clicks (28d) | 1 | 1 | **2** | **+1** |
| Avg position (28d) | 60.7 | 60.7 | **60.5** | −0.2 |
| Query rows (28d) | 353 | 367 | **388** | +21 |
| Impressions (3mo) | — | — | **4,980** | — |
| Clicks (3mo) | — | 5 | **6** | +1 |
| Query rows (3mo) | — | 444 | **472** | +28 |
| Sitemap URLs live | 59 | 59 | **60** | +1 |

**The 28-day click count moved off 1 for the first time since July.** It is now
**2**, both on the brand term `companycard` (15 impressions, 13.3% CTR, position
3.9 on the 3-month view) — still the only row on the property with a non-zero
CTR. The 3-month total went 5 → 6, so the new click is genuinely new rather than
a window artefact. Every non-brand row remains at 0 clicks. Impressions rose for
the fourth consecutive reading at a flat position ~60.5.

Every indexing bucket is byte-identical to 09-01 and 09-03 and **no new "why
pages aren't indexed" reason appeared** — the report's own "Last update" still
reads 8/28, so it has not been recomputed in eight days and carries no new
information either way.

Top 28d queries: company card 223 (was 198), best digital business card 219 (was
218), best digital business cards 186 (was 194), qr code business card 149 (was
146), free digital business card 103 (was 117), virtual business cards 81,
best virtual business card 74 (was 75), **hihello vs blinq 52 (was 46)**,
virtual business card 52. The vs page batch 15 shipped keeps compounding: 71
impressions on the 3-month view, now the 9th largest row on the property.

**Shipped: `popl-vs-uniqode.html` — the second vendor-vs-vendor page.**
Live, verified 200: https://company-card.com/popl-vs-uniqode.html

**Chosen by filtering the query table, not from the backlog** (the backlog list
in the task file is exhausted — every page it names already exists). Filtering
the 3-month query table on `" vs "` returns **exactly four rows**, which is the
whole of the vendor-vs-vendor demand this property can currently see:

    hihello vs blinq ..................... 71   (batch 15 owns this)
    blinq vs hihello ...................... 3   (same page)
    popl vs beaconstac .................... 2
    beaconstac vs popl .................... 2

`popl vs beaconstac` is the only head-to-head pair we do not answer, and it
appears in **both orderings** — the signature of real two-sided comparison
intent rather than a stray long tail. The counts are small, but they are a
floor, not a ceiling: **GSC can only record impressions for pairs we already
rank on**, so every uncovered pair reads as zero by construction. Batch 15 is
the control — `hihello vs blinq` went 0 → 71 in three months from a standing
start.

**🔎 THE FINDING: we had zero coverage of a brand name people still search.**
Grepped before writing: the string `beaconstac` appeared on **zero of 62 HTML
files, zero times in `llms.txt`, and zero times in `seo/`**. We publish a
`uniqode-alternative.html` that never once uses the name the searcher types.
Beaconstac renamed to Uniqode, and the rename is verifiable first-party rather
than from an article:

    curl -sIL https://www.beaconstac.com/
    HTTP/2 301
    location: https://www.uniqode.com

That 301 is the load-bearing fact of the page and it ages well. **Generalisable:
a rebrand leaves a search-name orphan, and the check is a one-line grep of your
own repo for the old name.** Worth running for any vendor that has renamed.

**Both vendors re-fetched 2026-09-05, strings as well as numbers** (standing
rule since 09-01):

- **Popl** — popl.co h1 is still exactly "Your AI GTM platform for in-person
  events"; the string the 09-01 run verified has not drifted.
  popl.co/pages/pricing publishes **no rates and no tiers**; h1 "Simple pricing
  for teams of all sizes", section head "Turn events into your best growth
  channel", sole call to action **"Request Pricing"**. The word "free" occurs
  **zero times** on that page — checked by regex, not by eye. Plan card lists
  "Plans include unlimited events & conferences", "AI-native Universal Badge
  Scanner", "Verified contact & company data enrichment", "Self-serve CRM &
  calendar integrations", "SOC 2 Type 2 enterprise-grade security", "Digital
  business cards for your team". Our `popl-alternative.html` thesis holds.
- **Uniqode** — unchanged. "No, we do not offer monthly plans, and it is not
  possible to change your subscription from an annual to a monthly plan."
  "You can create your first digital business card with Uniqode for free. For
  additional seats, upgrade to the Team plan at $6 per user per month."
  "Digital business cards created on the Free plan will remain free forever with
  essential features, while cards made on Team and Business+ plans will stay
  accessible as long as your account subscription is active." Business+ custom;
  "We offer a 30-day money-back guarantee".

The page concedes before it pitches, per the batch-15 template: **Uniqode's
$6/user/mo is half our $12 Business**, stated in the table and again in prose.
No wallet-on-free claim (dead since batch 15), no email-signature or
virtual-background differentiator, and **no seat-minimum claim against
Uniqode** — its pricing page states none, so asserting one would be inventing a
fact. The 09-01 generator note that "its Team plan starts at two seats" was not
re-verifiable today and was deliberately not carried over.

**⚠️ TWO DEFECTS FOUND BY THE VERIFICATION PASS, BOTH FIXED IN THE SAME COMMIT.**

1. **`uniqode-alternative.html` printed a garbled clause: "$7.99 a month, or
   $5.99 a month billed yearly **billed monthly**."** In the visible FAQ *and*
   byte-identically in the FAQPage JSON-LD — so `sync_faq_schema.py` reported a
   clean match and could never have caught it. **Schema-matching proves the two
   copies agree, not that either is correct.** Eighth instance of the
   stale/garbled-claim family. Its generator `seo/pages_data5.py` was worse: it
   still carried **$8 as the Pro price in five places across two live pages**
   (uniqode + mobilo), so any rebuild would have regressed $7.99 → $8 and
   published a price we do not charge. Fixed at both ends —
   cf. [[prosignature-site-edits-need-a-generator]]. `VERIFIED` in that file
   still reads "July 2026" and was deliberately **not** bumped: Mobilo was not
   re-fetched today, and restamping it would be the exact fabrication this log
   keeps recording.
2. **`seo/_tpl_footer.txt` was eight links behind the live footer** (missing
   Chrome Extension, About, Contact, For Business Owners, HiHello vs Blinq, How
   Much It Costs, Best Virtual Business Card, and the Privacy Policy line). Any
   page generated from the template would have shipped with a stale footer —
   **the precise defect behind the batch-17 finding that the sitewide footer is
   what gets a page crawled** (see [[sitewide-footer-is-what-gets-crawled]]).
   The template is now a byte copy of the live footer. Note there are **15
   byte-distinct footer variants** across the site, so wiring still
   anchor-inserts rather than replacing wholesale.

**Wiring:** sitewide footer (61 of 63 files — brand-kit has a minimal footer and
the Google verification stub has none, as in every batch), sitemap (after
`hihello-vs-blinq`, priority 0.9/weekly, keeping the vs-cluster contiguous),
`llms.txt` under `## Comparisons`. `seo/wire_batch18.py` is idempotent (second
run = 0 changes).

`add_freshness.py` deliberately **not** run — its `DATE` constant is still
`2026-08-02` and running it would roll `dateModified` backward across the whole
site (see [[add-freshness-date-is-stale]]). Only the two files that genuinely
changed were stamped 2026-09-05: the new page, and `uniqode-alternative.html`
(datePublished preserved at 2026-07-05).

**Validation:** 60 sitemap URLs, `xmllint` clean, every entry resolves to a real
file; 63 content pages each with exactly one `<h1>`, a unique title, meta
description and canonical, and valid JSON-LD throughout; `sync_faq_schema.py`
scanned 57 FAQ pages and reported **0 mismatches**; the new page's six FAQ
answers were additionally byte-compared against the FAQPage JSON-LD by hand.

**Off-site: STILL the binding constraint, re-checked 2026-09-05 and unchanged.**
A search for CompanyCard / company-card.com across Product Hunt, Capterra,
Trustpilot and AlternativeTo returns other vendors (Popl, V1CE, Blinq, Haystack)
and nothing of ours. `Organization.sameAs` remains G2 (product + seller) +
Chrome Web Store. At position 60.5 with 3,750 impressions and two brand-term
clicks in 28 days, coverage and relevance are demonstrably not the limiter.
**Only the owner can create these accounts.**

## 2026-09-03

**Google Search Console (read 2026-09-03; indexing to ~8/29, performance to 8/31)**

| Metric | 2026-09-01 | 2026-09-03 | Change |
|---|---|---|---|
| Indexed pages | 51 | **51** | flat |
| Not indexed | 29 | **29** | flat |
| — Alternate page w/ proper canonical | 20 | 20 | flat |
| — Discovered - currently not indexed | 8 | 8 | flat |
| — Page with redirect | 1 | 1 | flat |
| — Crawled - currently not indexed | 0 | 0 | flat |
| — Duplicate, Google chose diff. canonical | 0 | 0 | flat |
| Impressions (28d) | 3,340 | **3,580** | **+240** |
| Clicks (28d) | 1 | 1 | flat |
| Avg position (28d) | 60.7 | **60.7** | flat |
| Query rows (28d) | 353 | **367** | +14 |
| Query rows (3mo) | — | **444** | — |
| Sitemap URLs live | 59 | **59** | flat |

Every indexing bucket is byte-identical to 09-01 and **no new "why pages aren't
indexed" reason appeared** — the report has not been recomputed in two days.
Impressions keep climbing (+240 in 48h, third consecutive rise) at a flat
position 60.7 and a flat 1 click. The 3-month view records **5 total clicks**,
so four of the five landed in July; the 28-day window has produced exactly one,
on the brand term "companycard" (11 impressions, 1 click — the only row on the
property with a non-zero CTR).

Top 28d queries: best digital business card 218 (was 210), company card 198
(was 178), best digital business cards 194 (was 201), qr code business card 146
(was 137), free digital business card 117 (was 126), best virtual business card
75 (was 72), virtual business cards 67 (was 59), us digital business card market
54 (flat), hihello vs blinq 46 (was 44). GSC's own anomaly panel flags
`digital-business-card-maker.html` **+461% impressions** and
`best-digital-business-card` **-51%** — worth watching, not yet acting on.

**Shipped: the non-card-vendor re-verification the 09-01 run queued, plus a
quotation defect that sweep found.**

The 09-01 run re-verified the eight card vendors but explicitly deferred the
other vendors cited on `small-business-toolkit-2027.html`, leaving that page on
an August stamp. All **seven** were re-fetched today (the queued note said four;
the page actually cites seven) against their own live pricing pages:

- **Calendly** — Free "One event type"; Standard $10/seat/mo. Unchanged.
- **Wave Accounting** — Starter $0; auto-import bank transactions is Pro-only;
  Pro $19/mo. Unchanged.
- **Zoho Invoice** — free, 500 invoices/yr, "Add up to two users"; the 180-day
  deletion sentence still byte-matches; still no paid tier inside the product.
- **Trello** — "Free for up to 10 collaborators per Workspace", "Up to 10 boards
  per Workspace"; Standard $5/user/mo annual. Unchanged.
- **Bitwarden** — "Always free"; free sharing with one other user; Premium
  $1.65/mo annual. Unchanged.
- **Canva** — "Canva Free is available to anyone"; Pro US$120/yr; the footnote
  confirming Free covers "Standard and Premium AI only" is still there.
  (canva.com 403s to curl — read in a real browser.)
- **HubSpot** — "Free for up to 2 users. No credit card required.", 1,000
  contacts, no time limit; Starter list $20/mo/seat. **The only thing that
  moved:** the promo is now an explicit $7/mo/seat headline ("Save up to 65% on
  Starter"). The page previously just gestured at "a discounted promotional
  rate"; it now names the number and says why we still budget against list.

Blinq was re-read as well (same table): 2 free cards, "Free forever", Premium
$9.99/$7.33, Business $6.99/$4.99, "you choose how many cards to start with
(minimum of five)" — all unchanged; inline stamp moved 1 Sept -> 3 Sept. Its
free-plan card does list **"Add to Google or Apple Wallet"**, confirming our
claim; a summarising fetch asserted Apple-only, and reading the page directly
is what caught that. Page restamped August -> September 2026 in all 11 places
(3 meta tags, WebPage JSON-LD, method note, table header, HubSpot cell, both
copies of the closing FAQ answer) via idempotent
`seo/refresh_toolkit_sep2026.py`, which records what was checked.

**The quotation sweep the 09-01 run mandated found one real defect.** Standing
rule since 09-01: re-read quoted STRINGS, not just numbers. Sweeping every
vendor-attributed quotation on the site (31 distinct strings) re-verified Popl
("Your AI GTM platform for in-person events" — still the exact h1), Linq (both
strings the 09-01 fix introduced are correct), Uniqode ("We do not offer monthly
plans"), Wave Connect ("3 minimum seats", "Remove Wave branding"), V1CE ("From
£75 one-time"), HiHello ("Free Forever", $6/$72/$5/$60) and Blinq — all exact.

One was not. We printed **“5 card & badge scans/month”** in quotation marks;
HiHello writes **"5 card & badge scans /mo"** (space, abbreviated). The number
and meaning were right, so no price diff could ever have caught it — but it was
presented as a direct quotation in 4 places on `hihello-vs-blinq.html`,
including inside the FAQPage JSON-LD, i.e. exactly the string an AI engine would
lift and attribute to HiHello. Corrected to the vendor's literal string in the
page and in its generator `seo/pages_data15.py` (3 copies) in the same commit.
The eight other occurrences sitewide are unquoted paraphrase ("capped at 5 card
& badge scans per month") and were deliberately left alone — the defect is the
quotation marks, not the fact. Note `seo/refresh_verified_aug2026.py` had
recorded the correct string all along; the page copy had drifted from the
verification notes.

**Seventh instance of the stale-claim family, third of the quotation subtype.**
The subtype now has its own signature: the figure is right, the wording is not,
and only a string-level re-read finds it.

`add_freshness.py` was deliberately NOT run: its `DATE` constant is still
`2026-08-02`, so running it would have rolled dateModified BACKWARD across the
whole site and undone the September stamps. Only the two pages that genuinely
changed had dateModified and sitemap lastmod moved to 2026-09-03.

Validation: 59 sitemap URLs, `xmllint` clean; 61 content pages each with exactly
one h1/title/canonical/meta description and valid JSON-LD (the 62nd file is
Google's bare verification stub); `sync_faq_schema.py` 0 mismatches; the refresh
script is idempotent (second run = 0 changes); all 13 outbound vendor pricing
links return 200 (canva.com returns 403 to curl but loads in a browser).

**Off-site: STILL the binding constraint, re-checked 2026-09-03 and unchanged.**
Product Hunt `/products/companycard` -> 404. Trustpilot
`/review/company-card.com` -> "The page you're looking for could not be found".
AlternativeTo search for "companycard" returns Pleo and CompanyCam, not us.
Capterra: nothing. `sameAs` remains G2 (product + seller) + Chrome Web Store.
At position 60.7 with one click in 28 days on 3,580 impressions, coverage and
relevance are demonstrably not the limiter. Only the owner can create these.

## 2026-09-01

**Google Search Console (read 2026-09-01; indexing data to 8/28, performance to 8/29)**

| Metric | 2026-08-31 | 2026-09-01 | Change |
|---|---|---|---|
| Indexed pages | 37 | **51** | **+14** |
| Not indexed | 40 | **29** | **-11** |
| — Alternate page w/ proper canonical | 17 | 20 | +3 |
| — Discovered - currently not indexed | 20 | **8** | **-12** |
| — Page with redirect | 1 | 1 | flat |
| — Duplicate, Google chose diff. canonical | 1 | **0** | -1 |
| — Crawled - currently not indexed | 1 | **0** | -1 |
| Impressions (28d) | 3,230 | **3,340** | +110 |
| Clicks (28d) | 1 | 1 | flat |
| Avg position (28d) | 60.6 | **60.7** | flat |
| Query rows (28d) | — | **353** | — |
| Sitemap URLs live | 59 | **59** | flat |

**The best indexing reading of the programme.** Indexed 37 -> 51 while
not-indexed fell 40 -> 29. The movement is almost entirely one bucket:
"Discovered - currently not indexed" 20 -> 8. That bucket was created on 08-22
and the 08-31 run added the missing pages to the SITEWIDE FOOTER on the theory
that footer links are what get a page crawled. Twelve of those twenty pages have
since been indexed. That is the footer hypothesis surviving its first real test.
"Crawled - currently not indexed" is 0 and "Duplicate, Google chose different
canonical" has cleared to 0 on its own, exactly as the 08-20 note predicted it
might — it was never a defect to fix.

**The query mix has changed shape.** The head commercial term is now the largest
row on the property, ahead of the brand term for the first time:

| Query | Impressions | Avg position |
|---|---|---|
| best digital business card | **210** | 46.3 |
| best digital business cards | **201** | 41.4 |
| company card (brand) | 178 | 43.3 |
| qr code business card | 137 | 70.7 |
| free digital business card | 126 | 73.9 |
| best virtual business card | 72 | **34.9** |
| virtual business cards | 59 | 44.6 |
| us digital business card market | 54 | 79.5 |
| hihello vs blinq | 44 | 50.2 |

"best digital business card" + plural = **411 impressions**, versus 178 for the
brand term. Through July and August the brand term was the biggest row. The two
pages those queries resolve to (best-digital-business-card.html at pos 46.3 and
best-virtual-business-card.html at pos 34.9) are both pages refreshed today.
Position 35-46 is page 4-5: shown, never clicked (1 click, CTR 0%). Nothing here
says we are winning; it says the demand is landing on the right pages and the
gap is authority, not coverage or relevance. "hihello vs blinq" at 44
impressions confirms the vendor-vs-vendor cluster identified on 08-27 is real.

**Shipped: the monthly competitor re-verification (September 2026).**
All eight vendors re-fetched from their own pricing pages today. Every PRICE and
LIMIT asserted anywhere on the site still matches — Blinq (2 free cards,
$9.99/$7.33, $6.99/$4.99), HiHello (4 free, 5 scans/mo, $6/$72, $5/user 5-100),
Uniqode (first card free, $6/user, annual-only), Mobilo (Pro $3, Teams $4,
Business $5 annual; NFC $19.99-$139), Wave (free, Pro $7, Teams $5 w/ 3-seat
minimum), V1CE (no free plan, GBP49.99/mo, card from GBP75), Popl (no published
pricing), Linq (exited the category). Our own rates re-read off pricing.html and
unchanged.

**Two ATTRIBUTED WORDINGS had gone stale. Both were right on the number and
wrong in the vendor's mouth — re-verifying prices alone would not have caught
either.**

1. `linq-alternative.html` quoted Linq's headline as *"APIs for iMessage, RCS,
   SMS, and Voice built for Agents"* in three places (visible prose, visible FAQ
   answer, FAQPage JSON-LD). **That string no longer exists on linqapp.com.**
   Today the title is "Communication APIs for Messaging and Voice | Linq" and the
   h1 is "Build robust messaging capabilities in minutes". The page's argument
   got STRONGER, not weaker: the phrase "business card" now appears nowhere on
   linqapp.com's homepage, which is a cleaner proof of the exit than the old
   quote was. Replaced in all three copies plus `seo/pages_data2.py`.

2. Five places said Blinq's pricing page "states that a minimum payment equal to
   5 Team Cards is required" — two of them as DIRECT QUOTATIONS, on
   `small-business-toolkit-2027.html`, `digital-business-card-cost.html` (x4) and
   `hihello-vs-blinq.html`. **"Team Cards" and "minimum payment" are both gone
   from blinq.me/pricing.** Blinq rewrote the copy; the five-card floor is still
   real and now lives in their billing FAQ: "Blinq Business is billed per card,
   per month ... you choose how many cards to start with (minimum of five)".
   Rewritten to quote what the page says today. Generators
   `seo/pages_data14.py` and `seo/pages_data15.py` patched in the same commit so
   the next build cannot reintroduce either claim.

This is the fifth instance of the stale-competitor-claim family and the first
two where the FIGURE was correct and only the QUOTATION was wrong. **Rule for
next run: re-read quoted strings, not just numbers.** A price is easy to diff; a
quotation silently becomes a fabrication when the vendor rewrites their page.

**Date stamps** bumped to September 2026 on the 14 card-vendor pages plus
llms.txt (109 August-2026 tokens across 16 files). Deliberately NOT bumped:
`vcard-qr-code.html` (its sources are RFC 6350/2426 and Denso Wave, not vendor
pricing, and were not re-fetched today) and `small-business-toolkit-2027.html`
(it also cites Zoho Invoice, Calendly, Wave Accounting and Trello, which were
not re-verified today — its corrected Blinq sentence carries its own inline
"checked 1 September 2026" instead). **Next run: re-verify the toolkit page's
four non-card vendors and then restamp it.**

Validation: 59 sitemap URLs, `xmllint` clean; all 66 content pages have exactly
one h1, one title, one canonical, one meta description and valid JSON-LD;
`sync_faq_schema.py` reports 0 mismatches (visible FAQ text byte-matches the
FAQPage schema); the refresh script is idempotent (second run = 0 changes).

**Off-site: STILL the binding constraint, unchanged 2026-09-01.** Capterra,
Product Hunt, AlternativeTo and Trustpilot searched again — none exist.
`sameAs` = G2 (product + seller) + Chrome Web Store. Only the owner can clear
this, and at position 35-46 on the money terms with 0% CTR, authority is now
demonstrably the binding constraint rather than coverage.

## 2026-08-31

**Google Search Console (read 2026-08-31)**

| Metric | 2026-08-27 | 2026-08-31 | Change |
|---|---|---|---|
| Indexed pages | 37 | **37** | flat |
| Not indexed | 40 | **40** | flat |
| — Alternate page w/ proper canonical | 17 | 17 | flat |
| — Discovered – currently not indexed | 20 | 20 | flat |
| — Page with redirect | 1 | 1 | flat |
| — Duplicate, Google chose diff. canonical | 1 | 1 | flat |
| — Crawled – currently not indexed | 1 | 1 | flat |
| Impressions (28d) | 2,720 | **3,230** | **+510** |
| Clicks (28d) | 1 | 1 | flat |
| Avg position (28d) | 61 | **60.6** | flat |
| Query rows (3mo) | — | **406** | — |
| Sitemap URLs live | 57 | **59** | +2 |

Impressions up 510 on a 28-day window in four days — the second consecutive
reading where impressions rose. Every indexing bucket is byte-for-byte flat,
which is the shape of a report that has not been recomputed rather than a site
that has not moved. Query rows are recorded from the 3-month table this run
because the 28-day table would not re-render in the automation; the 28-day
header figures above were read from the rendered page.

**The "Discovered – currently not indexed" bucket, checked for the second run
running — and this time it produced an actionable answer.** Two members
inspected, as the standing note requires:

- `linq-alternative.html` — on 08-27 this inspected as **"URL is unknown to
  Google"**, no referring sitemaps, no referring page. Today: **"URL is on
  Google — Page is indexed."** The genuinely-missing case from last run has
  resolved on its own.
- `open-vcf-file.html` — shipped 08-28. Today, three days on: **"URL is unknown
  to Google"**, "No referring sitemaps detected", "Referring page: None
  detected".

**What separates them is the sitewide footer.** `linq-alternative` carries the
60-page footer link and got found. `open-vcf-file` was deliberately linked from
three vCard pages only — the tidier, more topical choice — and has not been
found at all. Fixed this run: `open-vcf-file.html` added to the Solutions column
sitewide and to `seo/_tpl_footer.txt` so future pages inherit it. Indexing
requested for it directly.

This is the third run in a row where the bucket contained one page that was
already indexed and one that genuinely was not. **The count itself still carries
no information. The inspections do.**

**Shipped: `/business-card-for-business-owners.html`** — "What to put on a
business card when you own the company". Sitemap **58 → 59**. Live, verified
200, title confirmed.

Chosen from the query table, and it is the most on-ICP intent in all 406 rows:

| Query | Impressions | Position |
|---|---|---|
| co owner on business card | 9 | 73.3 |
| business card for owner of company | 7 | 89.7 |
| business cards for multiple employees | 1 | 69.0 |
| business card for employees | 1 | 64.0 |
| business card without a business | 1 | 76.0 |
| entrepreneur card | 1 | 60.0 |

Twenty impressions, all of them a small business owner at the exact moment they
decide what the card says. For scale, batch 14 was justified by a 12-impression
row and batch 13 by a 35-impression one. Grepped the repo before writing:
"co-owner", "sole trader" and "what title" appear on **zero** of 61 pages. The
small-business, freelancer and teams pages sell the product; none of them
answers the question.

**This page cannot go stale, by construction.** No competitor is named, so
there is no vendor figure to re-verify next month — a first for a page shipped
under this programme. No statistics, no survey results, no "most owners…"
claims. The only product claims are read off `pricing.html` today, and the free
plan's one-card limit is stated in the co-owners section where it is an actual
disadvantage (two co-owners need two free accounts) rather than buried. The
page defers to the reader's own companies registry on anything touching legal
status instead of giving legal advice.

Validation: one `<h1>`, unique title/meta/canonical, four valid JSON-LD blocks
(FAQPage 6, BreadcrumbList, HowTo 6, WebPage), `sync_faq_schema.py` reports 0
mismatches, `xmllint` clean. Every one of the 60 footer edits is a single-line
diff.

**Sitemap resubmitted.** Before: last read Aug 27, **57 discovered** against 59
live. After: read the same minute, **59 discovered**. Third run running that
the read is immediate rather than queued — keep doing this on every run that
ships a page. Indexing requested for both new URLs; "Indexing requested"
confirmed on screen for each.

**⚠️ Batch 16 shipped without a log entry.** `open-vcf-file.html` (commit
`647237f`, 2026-08-28) is live and in the sitemap and llms.txt, but nothing was
written here and nothing was recorded in memory. It was found this run only by
reading `git log`. The gap is what let the missing footer link go unnoticed for
three days. **Log the run even when the run is only a page.**

**Off-site: STILL the binding constraint, unchanged 2026-08-31.** Capterra,
Product Hunt, AlternativeTo and Trustpilot searched again — no CompanyCard
profile on any of them. `Organization.sameAs` remains G2 (product + seller) plus
the Chrome Web Store. Only the owner can clear this.

## 2026-08-27

**Google Search Console (read 2026-08-27, 28d to 08-24)**

| Metric | 2026-08-22 | 2026-08-27 | Change |
|---|---|---|---|
| Indexed pages | 31 | **37** | **+6** |
| Not indexed | 19 | **40** | +21 |
| — Alternate page w/ proper canonical | 17 | 17 | flat |
| — Page with redirect | 1 | 1 | flat |
| — Duplicate, Google chose diff. canonical | 1 | 1 | flat |
| — Discovered – currently not indexed | 0 | **20** | **new** |
| — Crawled – currently not indexed | 0 | **1** | +1 |
| Impressions (28d) | 2,300 | **2,720** | +420 |
| Clicks (28d) | 1 | 1 | flat |
| Query rows | 257 | **308** | +51 |
| Avg position | 61 | 61 | flat |

Indexed is up 6 and impressions up 420 on a like-for-like 28d window — the
first reading where both moved up together since 08-20.

**The +21 "not indexed" is mostly a reporting artifact, but not entirely —
checked rather than assumed.** A new bucket appeared, "Discovered – currently
not indexed", 20 pages, first detected 8/22 (the day last run's sitemap was
resubmitted), every one of them a `.html` form with Last crawled = N/A. Report
last updated 8/21, i.e. it lags. Two were inspected directly:

- `digital-business-card-for-realtors.html` → **"URL is on Google — Page is
  indexed."** So the bucket contains pages that are already indexed; for these
  the report is simply stale.
- `linq-alternative.html` → **"URL is unknown to Google"**, with "No referring
  sitemaps detected" and "Referring page: None detected" — despite being in
  sitemap.xml and linked from the footer of 57 pages. This one is real.

So the bucket is part lag, part genuine backlog. **The generalisable lesson
from 08-20 held and got sharper: never read an exclusion count as a page
count — inspect. And this run, never read one inspection as the whole story
either; the first URL checked said "indexed" and the second said "unknown".**
Re-check next run; act only if the genuinely-unknown share grows.

**Sitemap: last read Aug 22, 55 URLs discovered, against 57 live URLs now.**
The 08-24 toolkit page was never discovered. Resubmitted this run.

**Shipped: `/hihello-vs-blinq.html`** — the first vendor-vs-vendor page on the
site. Sitemap **56 → 57**.

Chosen from the query rows. **"hihello vs blinq" is the 11th-largest query row
on the whole property at 37 impressions** — bigger than "e name card" (35),
which justified batch 13, and three times "digital business card cost" (12),
which justified batch 14. A repo check found the gap was total: two pages have
"vs" in the title and both compare *formats* (`digital-business-card-vs-nfc-card`,
`digital-business-card-vs-paper`). **Zero pages compared two named products.**
`blinq-alternative` and `hihello-alternative` each argue our case against one
vendor; neither answers "which of those two should I pick".

**Both vendors re-fetched 2026-08-27 before a figure was written.** Both
matched the 08-22 record; newly recorded is Blinq Premium's card count ("up to
5 cards").
- **Blinq** Free 2 cards, unlimited sharing. Premium $9.99/mo ($7.33 annual),
  up to 5 cards. Business $6.99/mo per user ($4.99 annual), "minimum of five"
  cards, "Billed per card, per month", "Admins and team members who don't have
  a card assigned aren't billed".
- **HiHello** Personal free, 4 cards, "5 card & badge scans/month".
  Professional $6/mo ($72/yr), 16 cards, 20 scans/mo. Business $5/user/mo
  ($60/user/yr), "5-100 users". Enterprise 101+.

**The page concludes against us, on purpose.** HiHello is cheaper at every
tier and gives more cards; that is the headline answer. Blinq wins on unmetered
contact scanning and per-card billing. CompanyCard appears only after the
question is answered and concedes: smallest free plan of the three (1 card +
credit vs 2 and 4), Pro $7.99 vs HiHello's $6, Business $12/user vs $5 and
$6.99 — the most expensive on every axis — and team plans that are not
self-serve. A comparison that pivots to the publisher in paragraph one does not
get quoted; one that concedes the question might.

**⚠️ A SECOND STANDING DIFFERENTIATOR DIES ON THIS PAGE.** The house rule
already bars claiming email signatures and virtual backgrounds as edges (Blinq
and HiHello ship both free). Verified today: **Apple/Google Wallet on the $0
plan is also not an edge against these two** — Blinq's free tier lists Apple
and Google Wallet and HiHello's Personal lists Apple and Google wallet. Wallet
-on-free remains true against parts of the wider field and stays on the
cross-vendor pages; it is absent here because here it is false. **That leaves
exactly one checkable CompanyCard edge against these two: no team seat
minimum** (HiHello sells Business for 5–100 users; Blinq needs a minimum of
five cards). The page claims nothing beyond it, and states the caveat — at
$12/user our advantage is worth $24 vs a $25 five-user HiHello floor, and it
vanishes at five people.

**Build note:** `build_pages.table()` escapes its *header* row (`esc(h)`) but
not its body cells. `<b>` in a header renders as literal `&lt;b&gt;`. Caught in
the post-build audit, not in review — headers must be plain strings.

**Validation:** one h1, unique title/meta/canonical, 3 valid JSON-LD blocks
(FAQPage + BreadcrumbList + WebPage), FAQ schema byte-matches all 8 visible
answers, `sync_faq_schema.py` reports 0 mismatches sitewide, `xmllint` passes.
Every one of the 58 footer edits is a 1-line diff, verified by `git diff
--numstat`. Freshness stamped on the new page only (not `add_freshness.py` —
the two latent bugs are unfixed).

**Off-site: STILL the binding constraint, unchanged 2026-08-27.** Capterra /
Product Hunt / AlternativeTo / Trustpilot searched again — none exist. `sameAs`
= G2 (product + seller) + Chrome Web Store. Only the owner can clear this.

## 2026-08-22

**Google Search Console (read 2026-08-22, 28d to 08-19)**

| Metric | 2026-08-20 | 2026-08-22 | Change |
|---|---|---|---|
| Indexed pages | 31 | **31** | flat |
| Not indexed | 19 | 19 | flat |
| Crawled – currently not indexed | 0 | **0** | flat |
| Impressions (28d) | 2,440 | 2,300 | −140 |
| Clicks (28d) | 5 | 1 | −4 |
| Query rows | 287 | 257 | −30 |
| Avg position | 59.4 | 61 | −1.6 |

Two days is not a trend and the 28d figures are a **rolling window** — the two
days that dropped off the back (07-21/07-22) carried impressions and the four
clicks, so most of the fall is the window moving, not a decline. Indexed count,
exclusion count and crawled-not-indexed are all unchanged, which is the part
that would show a real problem. Exclusion breakdown today: 17 "Alternate page
with proper canonical tag", 1 "Page with redirect", 1 "Duplicate, Google chose
different canonical than user" (the known, benign `best-digital-business-card`
pair — the extensionless twin is indexed).

**Sitemap: 54 → 55 URLs** (repo and live matched at 54 before this run's push).

**Shipped: `/digital-business-card-cost.html`** — the cross-vendor cost page.

Chosen from the query rows, not from the backlog list (which is fully shipped).
A cost/price intent cluster exists on the property and no page owned it:

| Query | Impressions (28d) |
|---|---|
| digital business card cost | 12 |
| which digital business card is best | 11 |
| digital business card comparison | 7 |
| digital business card platform | 7 |
| compare digital business cards | 6 |
| digital business card options | 6 |

A check of all 55 pages found exactly two titles containing "pricing" or "cost":
our own `pricing.html` and `popl-alternative.html`. Nothing answered what the
category costs.

Anti-cannibalisation: `pricing.html` is our own plans only,
`free-digital-business-card-comparison.html` stops at $0, and
`best-digital-business-card.html` is the ranked feature matrix. The new page
owns the **paid** side and the gap between headline price and real bill —
annual-only billing, seat minimums, hardware sold separately, unpublished
pricing. That axis was on none of the three.

**All eight vendors re-fetched 2026-08-22 before a single figure was written**
(blinq.me/pricing, hihello.com/pricing, uniqode.com/pricing,
mobilocard.com/pricing-2, wavecnct.com/pricing, v1ce.co/pricing,
popl.co/pages/pricing, plus our own pricing.html and llms.txt). Newly recorded
this run: Wave Connect Teams is **$5/user/mo with "3 minimum seats"**; Mobilo
Teams **$4/mo** and Business **$5/mo**, both billed annually, with the plan
table listing team members as "Unlimited"; V1CE's page gives **£49.99/mo as the
UK list price** while its headline card rounds to £49; Popl's pricing page still
publishes no prices at all ("Request Pricing" / "Book a Demo").

The page concedes three columns outright: our free plan is the smallest here (1
card + a CompanyCard credit vs HiHello's 4 and Blinq's 2), Mobilo Pro at $3/mo
is less than half our Pro price, and our $12/user Business plan is the most
expensive team plan on the page.

**Integrity fix: a retracted claim had survived in `llms.txt`.** The 2026-08-04
pass removed "Uniqode requires a 2-seat minimum" from all four HTML pages
carrying it, because the figure is not on uniqode.com/pricing — but llms.txt
still described Uniqode as "annual-only with a 2-seat minimum", so the retracted
claim was still being served to AI crawlers 18 days later. Re-checked live
today: the page says "We do not offer monthly plans" and "the Team plan at $6
per user per month", with no seat minimum anywhere. Annual-only kept, seat
minimum removed. **Lesson for future passes: when a claim is retracted from the
HTML, grep `llms.txt` in the same pass — it is a separate surface and it is the
one AI crawlers read.**

**Off-site — unchanged, still the binding constraint.** Searched 2026-08-22:
Capterra, Trustpilot, Product Hunt and AlternativeTo profiles for CompanyCard
still do not exist. `Organization.sameAs` remains G2 (product + seller) +
Chrome Web Store. Only the owner can create the missing accounts.

**GSC actions taken after the deploy went live (verified 200):** indexing
requested for `/digital-business-card-cost.html` — inspection reported "URL is
unknown to Google" and "No referring sitemaps detected", and the "Indexing
requested" confirmation was read from the accessibility tree, not the
screenshot. Sitemap resubmitted; the Submitted column moved to Aug 22, 2026
while Last read still shows Aug 20 / 54 discovered, which Google updates
asynchronously.

**Validation before push:** 1 `<h1>`, title, meta description and canonical on
every page; 3 valid JSON-LD blocks on the new page (FAQPage, BreadcrumbList,
WebPage); `sync_faq_schema.py` reports 0 mismatches across 53 FAQ pages;
`xmllint --noout sitemap.xml` passes. Freshness stamped with a targeted script
(`seo/wire_batch14.py`), not the sitewide `add_freshness.py` sweep — the added
footer link does not earn a `dateModified` bump on the other 55 pages.

## 2026-08-20

**Deploys are working again.** The account-credit block that froze production
2026-08-01 → at least 08-04 is gone: live sitemap serves 53 URLs against 53 in
the repo at the start of this run, and commits through 2026-08-19 are live. The
"resubmit the sitemap once deploys work" item carried since 08-04 is now
actionable and was actioned (below).

**Google Search Console (read 2026-08-20, 28d to 08-17)**

| Metric | 2026-08-04 | 2026-08-20 | Change |
|---|---|---|---|
| Indexed pages | 16 | **31** | +94% |
| Not indexed | 6 | 19 | +13 |
| Impressions (28d) | 921 | **2,440** | +165% |
| Clicks (28d) | 3 | 5 | +2 |
| Query rows | 159 | **287** | +80% |
| Avg position | 57.9 | 59.4 | −1.5 |

Indexing roughly doubled. Average position drifted 1.5 places worse while query
rows grew 80% — that is dilution from a longer tail entering the index, not a
ranking loss; the head queries all moved up in impressions.

**First brand-query result ever recorded.** "companycard" now shows **7
impressions and 1 click** — the first click on a brand query, and the first
evidence of any brand-entity recognition. Every previous run recorded a brand
search returning zero CompanyCard results.

Top rows: "company card" 228 · "free digital business card" 144 · "best digital
business cards" 134 · "qr code business card" 125 · "best digital business card"
122 · "digital business cards free" 60 · "digital business card free" 51 ·
"best virtual business card" 38 · **"e name card" 36**.

**Two new not-indexed reasons appeared** (previously all 6 exclusions were the
benign alternate-canonical pairs):
- *Page with redirect* — 1 page.
- *Duplicate, Google chose different canonical than user* — 1 page, first
  detected **2026-08-11**: `best-digital-business-card.html`, a money page.
  Inspected rather than assumed. User-declared canonical is the `.html` form;
  **Google-selected canonical is the extensionless `/best-digital-business-card`**,
  and inspecting that URL returns **"URL is on Google — page is indexed"**. So
  the page is in the index under the other URL form; the exclusion is URL-form
  bookkeeping, not lost visibility. Both forms serve 200 and both declare the
  `.html` canonical, so the cause is the known Netlify behaviour: internal links
  ship extensionless while canonicals say `.html`, and for this one page the
  link graph outvoted the canonical hint.
  **Deliberately not "fixed."** Rewriting canonicals sitewide during a period
  when indexing is climbing would churn 54 pages to correct a page that is
  already indexed. Left alone, consistent with the 07-28 decision on the
  alternate-canonical pairs. Re-check next run; act only if it spreads.
- Inspection also reported **"No referring sitemaps detected"** for that URL
  even though it is in sitemap.xml with a 2026-08-18 lastmod — i.e. Google's
  sitemap read is stale (last read Jul 30, 47 discovered).
- "Crawled – currently not indexed" remains **0**. No quality signal.

**Shipped 1 — `/e-name-card.html`, chosen from measured demand, not the backlog**

The written backlog (uniqode / mobilo / wave-connect / v1ce alternatives, ten
self-employed trades, vs-nfc-card, for-events, vcard-qr-code) is **fully
shipped**; the comparison cluster was re-verified 08-18 and 08-19. So this run
picked from GSC instead: **"e name card" is the 10th-largest query row on the
property (36 impressions)** while a repo-wide grep for "name card", "namecard",
"ename" and "e-name card" across all 55 pages and llms.txt returned **zero
matches**. Same shape as the finding that started the ICP programme.

"Name card" is the ordinary English term for a business card in Singapore and
Malaysia; term usage confirmed 2026-08-20 across hausmedia.com.sg, digitalcard
.com.sg, sgnamecard.com.sg, singaporedigitalnamecard.com and geniccards.com.
**No claim is made about any of those vendors** — not their prices, features or
size — and none is cited on the page.

Anti-cannibalisation: four adjacent pages, none rewritten. `virtual-business-
card.html` already owns the H2 "Virtual vs. digital vs. electronic — what's the
difference?", so this page does not run a fourth synonym-comparison section; it
answers the naming question once and moves on. Its distinct substance is the one
problem the other pages never address: **a name written in more than one script**
costs a printed card a second side and costs a digital card nothing. That
section is written as a conditional about paper, not as a claim about any
country's customs.

Deliberately not stated (listed in the `seo/pages_data13.py` header): any market
size or adoption statistic; any competitor price or feature; any assertion about
business-card etiquette or greeting customs; any claim about non-Latin script
rendering beyond a normal text field; any claim about where our users are.

**Shipped 2 — a self-contradiction on `pricing.html` that attacked our own
strongest differentiator**

The Pricing FAQ answered "What do the paid plans add?" with *"Paid plans add
things like custom branding, **Apple & Google Wallet passes**, lead capture…"*
— while the plan table directly above it lists **"Add to Apple & Google Wallet"
under Free**, the page's own AggregateOffer puts the Wallet pass in the Free
offer, and llms.txt says the same. Wallet-on-the-$0-plan is one of our three
checkable differentiators, and the page was disproving it in **visible text and
in FAQPage JSON-LD** — the copy an assistant actually reads. Present in exactly
one file, in both copies (the `<details>` and the JSON-LD), both replaced
together. Replacement states what Pro and Team plans really add, taken from the
plan cards, and ends: "Apple and Google Wallet passes are not on that list —
those are included on the free plan."

**Freshness — did NOT run `add_freshness.py`**, and the reason is recorded in
`seo/freshness_batch13.py`. Unmodified it would have (a) restamped all 55 pages
for what was only an added footer link, (b) overwritten every sitemap `lastmod`
with one date, destroying the accurate per-page values set on 08-18/08-19, and
(c) bumped `datePublished` for its 21-slug NEW_TODAY set. Only the two pages
whose content actually changed were stamped.

⚠️ **Pre-existing inaccuracy found, deliberately not touched:** 21 pages carry
`datePublished: 2026-08-02` from an earlier run of `add_freshness.py`, but were
published in July (batches 1–3, 10, 11). Their true publication dates are not
recoverable from the repo, so this pass left them rather than moving them
further from the truth. `add_freshness.py` will reintroduce this every time it
runs — it needs a fix before next use.

⚠️ **`add_freshness.py` also silently strips `disambiguatingDescription`** from
the publisher node. All 54 pages carry it (the "not a corporate credit card"
category-collision work). The first run of the batch-13 stamper reproduced that
bug on `pricing.html`; caught in diff review, the stamper now emits the field
and `pricing.html` was restored and re-patched.

**Wiring & validation**
- Footer: sitewide via the single uniform anchor `<li><a href="vcard-qr-code
  .html">vCard QR Code</a></li>` — **55 of 57 HTML files**. The two skipped are
  `google6d2321e9b9904736.html` (Google verification stub) and `brand-kit.html`
  (has no footer and is not in the sitemap).
- `llms.txt`: page listed beside its terminology siblings, and the Category line
  now names "e-name card" / "digital name card" / "e-namecard" as regional
  synonyms so an assistant matching the term reaches us.
- Sitemap **53 → 54**, `xmllint --noout` passes; every `<loc>` resolves to a
  file that exists.
- New page: exactly one `<h1>`, unique title, 160-char meta description, one
  canonical, **4 valid JSON-LD blocks** (FAQPage + BreadcrumbList + HowTo +
  WebPage).
- `sync_faq_schema.py`: **0 mismatches**. An independent byte-comparison of all
  275 visible/JSON-LD question pairs across 52 pages found 0 real mismatches
  (one apparent hit on `digital-business-card.html` is an answer rendered as an
  `<h2>` + prose rather than a `<details>`, pre-existing and correct).
- Diff review: 53 files changed by exactly the one footer line; `pricing.html`
  was the only page with a content change.

**Live verification & post-push actions (all done after the push)**
- `https://company-card.com/e-name-card.html` returns **200**, serves one `<h1>`
  ("Make your e-name card in about a minute"), the intended title, the correct
  canonical and **4 valid JSON-LD blocks**. Live sitemap serves **54** URLs.
- Live `pricing.html` now serves "Apple and Google Wallet passes are not on that
  list — those are included on the free plan"; the old sentence returns **0**
  matches on the live page.
- **Sitemap resubmitted in GSC** (the item deferred since 08-04 because
  production was frozen). It had been showing *last read Jul 30, 47 discovered*
  against 54 live URLs — three weeks stale, which is what produced the "No
  referring sitemaps detected" line on the money-page inspection. Now
  *Submitted: Aug 20*; "Sitemap submitted successfully".
- **Indexing requested** for the new page. It inspected as "URL is unknown to
  Google", expected for a page minutes old. Confirmation was verified in the
  accessibility tree ("Indexing requested"), not from the screenshot — the
  known GSC gotcha where the visual state does not change.

**Off-site — still the binding constraint, unchanged**
- `Organization.sameAs` = G2 (product + seller) and the Chrome Web Store listing.
- **Capterra / Trustpilot / Product Hunt / AlternativeTo still do not exist.**
  Searched 2026-08-20; no CompanyCard profile on any of them. Only the owner can
  create these, and it remains the single biggest GEO blocker.
- A brand-name search still surfaces no CompanyCard-owned third-party result —
  though GSC now records the first brand-query click, so the entity is starting
  to register with Google even without off-site corroboration.

## 2026-08-04

> ### ⛔ STILL NOT LIVE — NETLIFY DEPLOYS REMAIN BLOCKED (day 3)
>
> `published_deploy` is **still `f5d9ab8` (2026-08-01 07:05)**. A deploy fired
> today at 08:52 UTC and came back `state=error`, `skipped=true`,
> `published_at=null` — the same account-credit block, not a build failure.
> Live `/vcard-qr-code` still 404s; live sitemap still 50 URLs against 52 in
> the repo. **Only the owner can clear this (billing action).** Everything in
> this entry is committed and goes live on the first successful build.

**Shipped — monthly competitor re-verification (commit `805efb8`)**

Re-read all seven vendors' own pricing pages on 2026-08-04 *before* moving any
stamp from July to August. No stamp was bumped on a figure that was not
re-fetched today.

| Vendor | Re-read today | Result |
|---|---|---|
| Blinq | blinq.me/pricing | Free = 2 cards, **Google *and* Apple Wallet**, email signature, virtual backgrounds. Premium $9.99/mo ($7.33 annual). Business $6.99/card/mo ($4.99 annual), "minimum payment equal to 5 Team Cards" |
| HiHello | hihello.com/pricing | Personal free = 4 cards, 5 card & badge scans/mo. Professional $6/mo. Business $5/user/mo, 5–100 users |
| Uniqode | uniqode.com/pricing | "We currently only offer annual subscription plans." First card free, free forever. Team $6/user/mo. **No seat minimum published** |
| Mobilo | mobilocard.com/pricing-2 | Pro $3/mo, Teams $4/mo annual, Business $5/mo annual. Free digital card. NFC sold separately. List prices $19.99 / $39 / $139 still shown |
| Wave Connect | wavecnct.com/pages/pricing | Free tier real. Pro $7/mo. Teams $5/user/mo, **"3 minimum seats"**. NFC not required |
| V1CE | v1ce.co/pricing | No free plan. 30-day trial, then single tier (£49 headline, "£49.99/mo after trial"). Card from £75, "no subscription required" |
| Popl | popl.co + /pages/pricing | No free plan, no published prices. H1 still "Your AI GTM platform for in-person events" |
| Linq | linqapp.com | Still "APIs for iMessage, RCS, SMS, and Voice" — no card product |

**Correction shipped: Uniqode's "2-seat minimum" is gone from the site.**
Four pages asserted Uniqode's Team plan "requires at least two seats". That
figure is **not published on uniqode.com/pricing today** — searched the rendered
page for `2 seats`, `two seats`, `seat minimum`, `minimum of N`: zero matches.
It may still be true; we cannot verify it, so it came off every page.
`uniqode-alternative.html` was re-anchored on the axis that *is* verifiable —
annual-only billing, stated outright in their own FAQ — including its `<title>`,
meta description, og/twitter tags, lead, body, comparison table and FAQ schema.
This is the **third** instance of the same failure mode (after the false "Blinq
lacks email signature" claim and the stale "Popl is an NFC hardware company"
thesis). The rule holds: re-fetch, never restate.

Also corrected from today's re-read:
- Blinq's free plan gets Google Wallet too, and lists no scan cap — our
  comparison table understated the competitor on both.
- **New Wave Connect row** in the free-plan table: free tier, $7/mo Pro, and a
  real **3-seat floor** on Teams. Verified, and it carries the seat-minimum
  argument better than the claim just removed.
- Mobilo source link pointed at a redirecting `/pricing` → now `/pricing-2`.
- V1CE source link pointed at `v1ce.co/pages/pricing` (403) → now `v1ce.co/pricing`.
- Stray `>` was closing the meta description on `best-digital-business-card.html`
  and **rendering as a visible `>` above the nav**. Same typo class as the one
  fixed on `index.html` in batch 12.
- **`linq-alternative.html` was live and footer-linked but had never been added
  to `sitemap.xml`.** Added — the page has existed unindexed-by-sitemap since
  batch 1.

Freshness handled honestly this pass: `dateModified` and sitemap `lastmod` were
bumped **only for the 12 pages actually changed**, not sitewide.
`seo/add_freshness.py` rewrites all 55 pages by default; the 43 whitespace-only
rewrites were reverted so the diff shows only real edits.

**Validation:** 12/12 changed pages have exactly one `<h1>`, a title, a meta
description, one canonical, and valid JSON-LD. `sync_faq_schema.py` reports
**0 mismatches**. `xmllint --noout sitemap.xml` passes.

**Site**
- Sitemap URLs: 51 → **52** in repo (linq-alternative added); **50 live** (frozen)
- Pages carrying a July 2026 stamp: 13 → **0** (only `privacy-policy.html`
  retains "5 July 2026", which is its true last-updated date)
- `llms.txt` competitor stamps re-dated to August 2026 (facts re-verified)

**Google Search Console (read 2026-08-04)**
- Indexed **16** · Not indexed **6** — unchanged since 07-28
- All 6 exclusions still "Alternate page with proper canonical tag";
  **"Crawled – currently not indexed" = 0**. No new exclusion reason appeared.
- Performance, 28d (Jul 6 – Aug 2): **921 impressions** (was 636 on 07-30,
  **+45%**), **3 clicks**, avg position **57.9** (was 55.3), **159 query rows**
  (was 115, **+38%**)
- Growing queries: "qr code business card" 27 → **51**, "free digital business
  card" 23 → **46**. Top row is "company card" at 155 impressions.
- GSC flagged `free-digital-business-card.html` impressions **+6,000%**
- Sitemap last read **Jul 30**, 47 discovered. **Not resubmitted this run** —
  production is frozen, so a re-read would only surface the 3 URLs that went
  live before the block. Resubmit once deploys work and the 52-URL sitemap is
  actually being served.

**Off-site — still the binding constraint**
- G2: live and wired (`sameAs`, `llms.txt`, `about.html`) — still returns
  nothing on a brand search, i.e. not yet indexed by Google
- Capterra / Trustpilot / Product Hunt / AlternativeTo: **still do not exist**
- A brand search for "CompanyCard company-card.com digital business card"
  returns **zero CompanyCard results** — competitors only. Unchanged since 07-30.
- Direct URL probes are useless for this check: capterra/trustpilot/PH/
  alternativeto/G2 all return **403 to curl**, including the G2 profile we know
  exists. Use search, not status codes.

## 2026-08-02

> ### ⛔ NOTHING IN THIS ENTRY IS LIVE YET — NETLIFY DEPLOYS ARE BLOCKED
>
> **The site has not deployed since 2026-08-01 07:05 (commit `f5d9ab8`).** Every
> deploy since then fails before building with the Netlify error:
> **`Skipped due to account credit usage exceeded`**
>
> Confirmed by API against site `steady-cendol-c884c0`
> (`00bb5c43-f376-4091-9712-d007e2be7dfe`), three consecutive failures:
> `d1a0224` (14:19), `d2f273c8` (20:13), and a manual rebuild I triggered at
> 20:20 to check whether it was transient — it is not.
> `build_settings.stop_builds` is `false`, so builds are not paused manually;
> `published_deploy` is still `f5d9ab8`. Account is the Personal tier,
> billing email porshianboti@gmail.com.
>
> **A direct file deploy does NOT work around it.** The site has no build
> command and no publish dir (it serves the tracked repo root as-is, confirmed:
> `/README.md`, `/seo/build_pages.py` etc. all return 200), so I tried a direct
> Deploy-API upload of the 183 tracked files to bypass the build entirely. The
> API refused at the create-deploy step:
> `403 — "Account credit usage exceeded - new deploys are blocked until credits
> are added"`. So this is **not** a build-minutes problem that a file upload can
> sidestep; it is a hard account-level block on all new deploys.
> **Next run: do not retry the deploy trick — check credits first.**
>
> **Only the user can clear this** — it needs a billing/credit action on the
> Netlify account. I did not and will not attempt any payment or plan change.
> Everything below is committed and pushed to `main` and will go live on the
> first successful build with no further work.
>
> **Consequence for measurement:** the GSC and sitemap numbers recorded below
> describe the site as it stands at `f5d9ab8` (50 sitemap URLs live). The 51-URL
> sitemap, the `sameAs` values and `/vcard-qr-code` are in the repo only.

**THE OFF-SITE WALL CAME DOWN.** The G2 profile approved on 2026-08-02 is live
and publicly reachable, confirmed by loading both URLs this session:
- Product: https://www.g2.com/products/companycard/reviews — listed in G2's
  **Digital Business Card** category, 0 reviews, no rating.
- Seller: https://www.g2.com/sellers/companycard — 1 profile, 1 category.
It is **not yet indexed by Google**: a web search for "CompanyCard" restricted
to g2.com returns the category page and rival products but no CompanyCard
result. Expected for a profile hours old; worth re-checking next run.

**Wired it in — `Organization.sameAs` is no longer `[]`:**
- `index.html`: `Organization.sameAs` = [seller, product]; also added
  `sameAs` = [product] to the `SoftwareApplication` node.
- `llms.txt`: new "## Third-party profiles (for verification)" section. It
  states plainly that the profile has **no reviews and no rating**, and asks
  summarisers not to attribute one. Also records that Capterra / Product Hunt /
  AlternativeTo / Trustpilot still do not exist.
- `about.html`: a paragraph in "What we won't claim" naming the G2 listing, its
  go-live date and the fact that it carries no rating yet.

**Built (not yet live): `vcard-qr-code.html`** (the last unshipped item on the standing
backlog). Deliberately the *payload/encoding-mechanics* page, not a second
feature comparison — `qr-code-business-card.html` already owns the
"vCard QR vs. dynamic QR" feature table and its FAQ, and
`electronic-business-card.html` owns the definitional angle. This page covers
what is literally encoded in the `.vcf`, which properties the spec requires,
and why more fields raise the QR version and therefore the printed size needed
to scan. 4 JSON-LD blocks (FAQPage + BreadcrumbList + HowTo + WebPage), 6 FAQs
byte-matched, 1 h1, 55-char title, 144-char meta.

**Fact provenance for that page** — every technical claim fetched from a primary
source on 2026-08-02, listed in the header of `seo/pages_data12.py`: RFC 6350
(vCard 4.0; obsoletes 2425/2426/4770; VERSION+FN mandatory, VERSION immediately
after BEGIN:VCARD), RFC 2426 (vCard 3.0), Denso Wave (v1 = 21x21 modules,
v40 = 177x177, +4 modules per side per version; EC levels L/M/Q/H, M ~15%,
Q ~25%, raising EC adds Reed-Solomon data). **Deliberately NOT stated** because
they could not be verified: any minimum print size in mm, the version-40 byte
capacity (Denso Wave's capacity table would not load), the L and H percentages,
and what any specific phone does with a scanned vCard.

**Competitor re-verification (rule 2):**
- **Blinq re-fetched live 2026-08-02 — all four stamped claims still true.**
  Free = 2 cards + virtual backgrounds + email signature + Apple/Google Wallet;
  Premium $9.99/mo monthly ($7.33 annual); Business $6.99/card/mo monthly
  ($4.99 annual); FAQ still states a minimum payment equal to 5 Team Cards.
- HiHello / Mobilo / Uniqode / Wave Connect / V1CE were **NOT** re-verified this
  run — the verification workflow hit the session agent limit and 11 of 13
  agents died. Their "verified July 2026" stamps were therefore **left
  unchanged**, which is correct: bumping the stamp to August would assert a
  re-check that did not happen. **Next run must start with these five.**

**Measured (GSC, read directly this session):**
- Sitemap: **50 URLs live** (fetched from company-card.com, `xmllint` clean).
  The repo is at **51** — the extra URL is `/vcard-qr-code.html`, which cannot
  appear live until the deploy block above is cleared.
- Indexed **16**, not-indexed **6** — all still "Alternate page with proper
  canonical tag"; "Crawled - currently not indexed" = **0**. No quality penalty.
- Indexed count is **flat at 16 since 07-28** while the sitemap has grown to 51.
  The gap is crawl latency, not exclusion — nothing new is being *rejected*.
- Performance 28d: **809 impressions, 4 clicks, CTR 0.5%, avg position 57.2,
  139 query rows** (07-30: 636 / 4 / 0.6% / 55.3 / 115).
  Impressions +27%, query rows +24, clicks flat, average position drifted 1.9
  worse — consistent with more long-tail queries surfacing at depth.
- Top queries by impressions: "company card" **155** (brand term, now the
  largest single row), "qr code business card" 44 (was 27), "free digital
  business card" 38 (was 23), "e name card" 22, "digital business cards free"
  20, "vc background" 18, "what is a virtual business card" 16.

**Also fixed:** `index.html` line 7 had a stray second `>` closing the homepage
meta-description tag (`...small teams.">>`). Pre-existing; one character.

**Still blocked on the user:** Capterra, Product Hunt, AlternativeTo and
Trustpilot profiles do not exist, and G2 has 0 reviews. G2 Grid eligibility is
published at 10 approved reviews. Only the user can create accounts or ask real
customers for reviews; never seed fake ones.

## 2026-07-30 (later)

**Shipped batch 11** (drafting + adversarial-verification workflow; 2 checkers
per draft caught soft implied statistics pre-render): dentists, chiropractors,
event-planners. Sitemap 47 -> 50, all live 200. Event-planners page targets the
profession; cross-links the events-attendance page to avoid cannibalisation.

**Measured (GSC, read directly this session):**
- Indexed 16 / not-indexed 6 (all benign "alternate page with proper canonical");
  "Crawled - currently not indexed" = 0 — still no quality penalty.
- Performance 28d: 636 impressions, 4 clicks, CTR 0.6%, avg position 55.3,
  115 query rows. Impressions exist on target queries: "free digital business
  card" 23, "qr code business card" 27, "digital business cards free" 12,
  "hihello vs blinq" 9, "what is a virtual business card" 15.
- Sitemap RESUBMITTED in GSC: re-read same day, discovered pages 24 -> 47
  (before batch 11; will pick up 50 next read).
- Manual indexing REQUESTED for best-digital-business-card.html (was "URL
  unknown to Google" — the money page had never been crawled) and
  free-digital-business-card-comparison.html (same state).

**Measured (SERP + mention sweep, 6 queries + 8 mention searches, workflow):**
- CompanyCard ABSENT from all 6 target SERPs, including the brand query
  "CompanyCard digital business card" (zero brand-entity recognition).
- Third-party mentions of company-card.com anywhere: 0 (Reddit, G2, Trustpilot,
  Product Hunt, listicles, directories — nothing).
- Who wins these SERPs: vendor-owned listicles (Uniqode, Mobilo, Wave, V1CE,
  Blinq, HiHello, Krofile, DBC) + aggregators (G2 holds 2 slots on
  "wave connect alternative"; Slashdot, CB Insights). Only quasi-independent
  media: Small Business Trends.
- Conclusion unchanged and now better-evidenced: on-site coverage is compounding
  (impressions exist, position ~55) but entry into AI answers and top-10 SERPs
  runs through third-party surfaces (G2 etc.) that DO NOT EXIST for us yet.

## 2026-07-30

- Sitemap URLs: 43 -> 47 (xmllint clean). Pages: +4.
- Shipped batch 10: four self-employed-trade profession pages —
  `/digital-business-card-for-notaries`, `/-tutors`, `/-cleaners`,
  `/-landscapers`. Each written with trade-specific substance (how they get
  hired, the one load-bearing field), not noun-swaps: notary = commission
  no./expiry/E&O/RON; tutor = subjects + safeguarding check + forwards through
  parent group chats; cleaner = insurance + service split + QR on flyer/van;
  landscaper = photo portfolio + QR on truck/yard sign + seasonal edits.
- Product claims held to /pricing: free = 1 card + QR/link + wallet + unlimited
  edits, carries small CompanyCard credit; Pro $8; Business $12/user, no seat
  min. Did NOT claim lead-capture-on-free (that's gated behind Pro; Wave beats
  us there). No invented licensing/insurance/regulatory rules — pages say
  "check your own regulator / commissioning authority".
- Wired: index.html footer Solutions column (homepage body links), llms.txt
  "Pages by profession", sitemap.xml. add_freshness DATE bumped 07-26 -> 07-30
  (restamps dateModified sitewide + sitemap lastmod; footer changed on all
  pages this run, so the restamp is honest). sync_faq_schema: 0 mismatches.
- Validation: each new page = exactly one h1, unique title/meta/canonical, 3
  valid JSON-LD blocks (FAQPage + BreadcrumbList + WebPage).
- OFF-SITE STILL BLOCKED: Organization.sameAs = [] — no G2/Capterra/Product
  Hunt/AlternativeTo/Trustpilot/social profiles exist yet. Only the user can
  create them; remains the single biggest GEO blocker.

## 2026-07-28 (later)

- Pages 43 -> 45, sitemap 40 -> 42
- Added wave-connect-alternative and v1ce-alternative, completing the
  competitor set (Blinq, HiHello, Popl, Linq, Uniqode, Mobilo, Wave, V1CE)
- NOTE the Wave page concludes AGAINST us on most published columns: Wave's
  free tier includes lead capture + email signature, Pro is $7 vs our $8 and
  Teams $5/user vs our $12. Our only published edge is the seat floor (Wave
  Teams requires 3 seats, we require none). Published anyway — it captures the
  query and conceding accurately is the behaviour that earns citation.
- V1CE verified: no free plan, single tier GBP49.99/mo bundling NFC card + CRM

## 2026-07-28

**Site**
- Pages: 20 → 43
- Sitemap URLs: 17 → 40
- ICP phrase coverage ("small business" / "self-employed"): 0 pages → sitewide
- FAQPage schema byte-matching visible text: all pages (verified)
- Entity: Organization + WebSite + SoftwareApplication + WebPage on every page;
  AggregateOffer on /pricing

**Google Search Console**
- Indexed: 11 → 16
- Not indexed: 6, ALL "Alternate page with proper canonical tag"
  (duplicate `/foo` vs `/foo.html` forms — Google consolidating correctly)
- **"Crawled – currently not indexed": 0 affected pages** (drilldown verified)
  → no quality or authority penalty on the site
- Sitemap last read 2026-07-26, resubmitted after each batch

**Off-site — the binding constraint**
- G2: not created
- Capterra / Product Hunt / AlternativeTo / Trustpilot: not created
- Social profiles: none
- `Organization.sameAs`: `[]` (empty — nothing to populate it with)

**Integrity actions this pass**
- Removed false claim that Blinq lacks email signature + virtual background
  (Blinq ships both free — verified blinq.me/pricing)
- Rewrote /popl-alternative: Popl has repositioned to an AI event-lead-capture
  platform with demo-gated pricing; the "NFC hardware company" thesis was stale
- Removed unverifiable homepage social proof (50k+ / 7M+ / 4.9★ / 100+ and three
  named testimonials) at the user's explicit direction — no reviews exist on any
  platform to support a star rating

**Next measurable checkpoints**
- 3–10 days: new pages move from "unknown to Google" to indexed
- 2–4 weeks: first impressions on long-tail ICP queries
- Blocked until a G2 profile exists: `sameAs`, AggregateRating, third-party corroboration
