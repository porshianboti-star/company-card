# -*- coding: utf-8 -*-
"""Monthly competitor re-verification - December 2026.

All six sources cited on best-digital-business-card.html and
free-digital-business-card-comparison.html were re-read on 2026-12-01
(served HTML of each pricing page; uniqode.com also in a real browser):

  blinq.me/pricing        UNCHANGED since 14 November. Free "Two free digital
                          business cards", Universal contact scanner, Wallet,
                          signature, backgrounds; Premium $9.99 / $7.33 annual
                          ("Remove Blinq branding", up to five cards); Pro
                          $22.49 / $16.58; Business $6.99 / $4.99 "per card,
                          from 5 cards". Wording detail recorded this time: the
                          FREE list carries "AI contact enrichment" and Pro adds
                          "Advanced AI contact enrichment" ("adds phone numbers"
                          in the compare table) - so our "Pro adds AI contact
                          enrichment" is now written "advanced".
  hihello.com/pricing     UNCHANGED. Personal 2 cards, "Scan 5 paper business
                          cards or badges a month"; Professional $6 yearly / $8
                          monthly, 8 cards, 20 scans; Business $5 / $6 per user,
                          "5-100 users", "5 users minimum", 4 cards and 50 scans
                          per user pooled; Enterprise "100+ users". New wording
                          not used on our pages: "$60 per user/year (drops at
                          26 & 51 users)".
  wavecnct.com/pricing    UNCHANGED. Pro $9 monthly / $7 billed annually; Teams
                          $7 / $5 "/user/month (min 3)" (both billing periods
                          are in the page's Offer JSON-LD); "Remove Wave Connect
                          branding" on Pro; free plan "includes 1 digital card".
  popl.co/pages/pricing   UNCHANGED. "Request Pricing" / "Book a Demo"; no
                          dollar price; the only "free" is "Get the free mobile
                          app".
  mobilocard.com/pricing-2 UNCHANGED. Pro "$3 /month" "Start for Free"; Teams $4
                          and Business $5 "Billed Annually"; "* Requires 100
                          seats or more" on enterprise features. (A dated sale
                          banner on NFC cards, 23-30 November, is not quoted.)
  uniqode.com/pricing     CHANGED. The page is now titled "Uniqode Pricing -
                          Essential, Core, Plus, and Business+ Plans": Essential
                          $9, Core $49, Plus $99 "USD/month, billed yearly", and
                          Business+ "Custom pricing / Talk to sales". The compare
                          table reads "Digital business cards (Available only on
                          Business+)". GONE from the page: any Team plan or $6
                          figure, "No, we do not offer monthly plans...", and
                          "Digital business cards created on the Free plan will
                          remain free forever...". STILL on the page: "We offer
                          a 30-day money-back guarantee", a 14-day free trial.
  uniqode.com/digital-business-card  (the product page, read the same day) still
                          says in its FAQ: "You can create your first Digital
                          Business Card for free. For additional users, you can
                          upgrade to the Team plan starting at $6 per user per
                          month. The Business+ plan is also available with custom
                          pricing".

So Uniqode's two first-party pages now disagree, and every sentence of ours that
quoted the removed strings in the present tense was stale. This run rewrites
them to say exactly what each page shows on 1 December 2026 (two comparison
pages, digital-business-card-cost, uniqode-alternative, popl-vs-uniqode,
llms.txt) and restamps the two comparison pages. Quotations that are no longer on
the vendor's page are kept only as dated history ("On 5 September 2026 ... stated").
The thesis of uniqode-alternative / popl-vs-uniqode ("annual lock-in") is left to
the owner: only the factual sentences were corrected.

FAQPage JSON-LD is not edited here - run seo/sync_faq_schema.py afterwards (the
visible <details> answer is the source of truth). Generators that hold the old
strings (pages_data4/5/14/18) are annotated, not rebuilt: see NOTE_GENERATORS.

Idempotent: every edit asserts its old text on the first pass and is skipped
when the new text is already present. Run from repo root:
    python3 seo/refresh_verified_dec2026.py
"""
import os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
ISO, LONG = "2026-12-01", "1 December 2026"

FC, BD, CO = ("free-digital-business-card-comparison.html", "best-digital-business-card.html",
              "digital-business-card-cost.html")
UA, PU, HB, BP = ("uniqode-alternative.html", "popl-vs-uniqode.html", "hihello-vs-blinq.html",
                  "blinq-vs-popl.html")
NS = '<span style="color:var(--slate-500)">not stated</span>'

# (file, old, new)
EDITS = [
 # ---------------- free-digital-business-card-comparison.html
 (FC, "<td>1 (single user)</td><td>" + NS + "</td><td>" + NS + "</td><td>" + NS + "</td><td>Annual billing only; seat minimum " + NS + "</td><td>$6/user/mo (annual)</td></tr>",
      "<td>1 (per its digital-business-card page)</td><td>" + NS + "</td><td>" + NS + "</td><td>" + NS + "</td><td>" + NS + "</td><td>Not on its pricing page, which lists cards only under custom-priced Business+; its card page says Team “starting at $6 per user per month”</td></tr>"),
 (FC, "Uniqode does not publish a seat minimum, but it sells annual subscriptions only, so the commitment there is a year rather than a month.",
      "Uniqode does not publish a seat minimum; as of 1 December 2026 its pricing page lists digital business cards only under its custom-priced Business+ plan, so a team price there comes from a sales conversation."),
 (FC, "Uniqode's Team plan is $6 per user per month but is annual-only — it states plainly that it does not offer monthly plans.",
      "Uniqode's digital-business-card page says its Team plan starts at $6 per user per month, but its pricing page lists digital business cards only under the custom-priced Business+ plan."),
 (FC, "Uniqode publishes no seat minimum but sells annual subscriptions only.",
      "Uniqode publishes no seat minimum; its pricing page lists digital business cards only under a custom-priced Business+ plan."),
 (FC, '<a href="https://www.uniqode.com/pricing" target="_blank" rel="noopener nofollow">uniqode.com</a> ·',
      '<a href="https://www.uniqode.com/pricing" target="_blank" rel="noopener nofollow">uniqode.com</a> (pricing page and <a href="https://www.uniqode.com/digital-business-card" target="_blank" rel="noopener nofollow">digital-business-card page</a>) ·'),
 (FC, "Last updated: 14 November 2026", "Last updated: " + LONG),
 # ---------------- best-digital-business-card.html
 (BD, "Last updated: 1 November 2026", "Last updated: " + LONG),
 # ---------------- digital-business-card-cost.html
 (CO, "$6 per user (Uniqode), $4.99–$6.99 per card (Blinq).",
      "from $6 per user (Uniqode, as quoted on its digital-business-card page), $4.99–$6.99 per card (Blinq)."),
 (CO, "<td>Yes — your first digital business card</td><td>None — the first paid tier is the team plan</td><td>Team $6 per user/mo</td><td>“We do not offer monthly plans” — billing is annual only, and you cannot switch to monthly later</td>",
      "<td>Yes — your first digital business card, per its digital-business-card page (re-checked 1 December 2026)</td><td>None — the first paid tier it names for cards is the team plan</td><td>Team “starting at $6 per user per month”, quoted on its digital-business-card page only</td><td>Its pricing page no longer shows a Team price: digital business cards are “Available only on Business+”, which is custom-priced, and every plan it does price is “billed yearly”</td>"),
 (CO, "<b>Annual-only billing</b> Uniqode states plainly that it does not offer monthly plans and that you cannot move an annual subscription to monthly. Mobilo",
      "<b>Annual-only billing</b> Every plan Uniqode prices on its pricing page is quoted “billed yearly”, with no monthly price shown (read 1 December 2026). Mobilo"),
 (CO, "Uniqode states that it does not offer monthly plans and that an annual subscription cannot be switched to monthly. Mobilo prices",
      "Uniqode quotes every plan on its pricing page as billed yearly and shows no monthly price (read 1 December 2026). Mobilo prices"),
 (CO, "Blinq re-checked 14 November 2026.</p></details>", "Blinq re-checked 14 November 2026 and Uniqode 1 December 2026.</p></details>"),
 (CO, "were re-read on 29 September 2026. Prices change;",
      "were re-read on 29 September 2026. Uniqode was re-read on 1 December 2026, from uniqode.com/pricing and uniqode.com/digital-business-card. Prices change;"),
 (CO, "which adds AI contact enrichment, unlimited AI notes and CSV export",
      "which adds advanced AI contact enrichment (phone numbers), unlimited AI notes and CSV export"),
 # ---------------- hihello-vs-blinq.html / blinq-vs-popl.html (Blinq wording only)
 (HB, "“Remove Blinq branding”. AI contact enrichment, unlimited AI notes and CSV export are in a separate Pro tier",
      "“Remove Blinq branding”. Advanced AI contact enrichment (adds phone numbers), unlimited AI notes and CSV export are in a separate Pro tier"),
 (HB, "and adds AI contact enrichment, unlimited AI notes and CSV export",
      "and adds advanced AI contact enrichment (phone numbers), unlimited AI notes and CSV export"),
 (BP, "adds AI contact enrichment", "adds advanced AI contact enrichment"),
 # ---------------- uniqode-alternative.html
 (UA, "monthly billing rather than Uniqode&#x27;s annual-only subscriptions, and no seat minimum on our side. Compared from Uniqode&#x27;s own pricing page, verified September 2026.",
      "monthly billing, published per-user rates and no seat minimum on our side. Compared from Uniqode&#x27;s own pages, re-checked 1 December 2026."),
 (UA, "Uniqode alternative — monthly billing instead of annual-only, and no seat minimum on our side.",
      "Uniqode alternative — monthly billing, published per-user rates and no seat minimum on our side."),
 (UA, "Uniqode sells annual subscriptions only — it states plainly that it does not offer monthly plans. If you'd rather",
      "Uniqode quotes every plan on its pricing page billed yearly, and that page now lists digital business cards only under its custom-priced Business+ plan (read 1 December 2026). If you'd rather"),
 (UA, "its free tier — your first card, free forever, as of September 2026 — is a reasonable starting point.",
      "its free tier — your first digital business card is free, per its digital-business-card page on 1 December 2026 — is a reasonable starting point."),
 (UA, "Uniqode states plainly that it does not offer monthly plans: paid subscriptions are annual, and a second card means moving to the Team plan at $6 per user per month.",
      "Every plan Uniqode prices on its pricing page is quoted billed yearly, with no monthly price shown. For more than one person, its digital-business-card page points to a Team plan “starting at $6 per user per month”, while its pricing page lists digital business cards as “Available only on Business+”, a custom plan sold through its sales team."),
 (UA, "<th>Uniqode (verified September 2026)</th>", "<th>Uniqode (re-checked 1 December 2026)</th>"),
 (UA, "<td>Annual subscriptions only</td>", "<td>Published plans are quoted “billed yearly”; no monthly price shown</td>"),
 (UA, "<td>First card free, free forever</td>", "<td>First digital business card free</td>"),
 (UA, "<td>$6/user/mo (annual) Team</td>",
      "<td>Team “starting at $6 per user per month” on its card page; its pricing page lists cards under custom-priced Business+</td>"),
 (UA, '<a href="https://www.uniqode.com/pricing" target="_blank" rel="noopener nofollow">uniqode.com/pricing</a> in September 2026.',
      '<a href="https://www.uniqode.com/pricing" target="_blank" rel="noopener nofollow">uniqode.com/pricing</a> and <a href="https://www.uniqode.com/digital-business-card" target="_blank" rel="noopener nofollow">uniqode.com/digital-business-card</a> on 1 December 2026.'),
 (UA, "Billing terms. As of September 2026 Uniqode states it does not offer monthly plans — paid subscriptions are annual only — and a second card means upgrading to its Team plan at $6 per user per month.",
      "Billing terms. As of 1 December 2026 every plan Uniqode prices on its pricing page is quoted billed yearly, and digital business cards are listed there only under its custom-priced Business+ plan; its digital-business-card page says additional users need a Team plan starting at $6 per user per month."),
 (UA, "Yes. As of September 2026 Uniqode lets you create your first digital business card free, and states cards created on the free plan remain free forever with essential features. Check uniqode.com/pricing for current terms.",
      "Yes. As of 1 December 2026 Uniqode's digital-business-card page says you can create your first digital business card for free. Check uniqode.com/digital-business-card and uniqode.com/pricing for current terms."),
 (UA, "On the published rates, yes: Uniqode's Team plan is $6 per user per month and annual-only, against our Business at $4.99 per user a month, or $3.99 billed yearly.",
      "On the rates each side publishes, yes: Uniqode's digital-business-card page quotes its Team plan from $6 per user per month, against our Business at $4.99 per user a month, or $3.99 billed yearly. Uniqode's pricing page lists digital business cards under a custom-priced Business+ plan, so confirm the current price with them."),
 (UA, "Uniqode's advantages are elsewhere — a broader QR platform and a team plan you can buy online — so compare",
      "Uniqode's advantage is elsewhere — a broader QR platform — so compare"),
 # ---------------- popl-vs-uniqode.html
 (PU, "Both vendors re-checked 5 September 2026.", "Popl read 5 September 2026; Uniqode re-checked 1 December 2026."),
 (PU, "Both were re-read on 5 September 2026.", "Popl was read on 5 September 2026 and Uniqode re-read on 1 December 2026."),
 (PU, "<b>Choose Uniqode if you want to buy a card yourself, today.</b> It publishes its rates, the first card is free, and additional seats are $6 per user per month. The catch is commercial rather than functional: paid subscriptions are annual only.",
      "<b>Choose Uniqode if you want cards alongside a QR-code programme.</b> As of 1 December 2026 its digital-business-card page says the first card is free and a Team plan starts at $6 per user per month. The catch is commercial rather than functional: its pricing page now lists digital business cards only under the custom-priced Business+ plan, and every plan it does price is quoted billed yearly."),
 (PU, "and Uniqode will not bill you monthly.", "and Uniqode's pricing page shows no monthly price."),
 (PU, "<td>Yes — Team <b>$6 per user per month</b>; Business+ custom</td>",
      "<td>Partly — its card page says Team “starting at <b>$6 per user per month</b>”; its pricing page lists cards under custom-priced Business+</td>"),
 (PU, "<td>First card free, and free-plan cards “remain free forever with essential features”</td>",
      "<td>First digital business card free, per its digital-business-card page</td>"),
 (PU, "<td><b>No</b> — “we do not offer monthly plans”; annual only</td>",
      "<td>None shown — every plan priced on its pricing page is “billed yearly”</td>"),
 (PU, "<td>Sign up and buy online</td>", "<td>Sign up free; Business+ is “Talk to sales”</td>"),
 (PU, "<td>Free-plan cards stay; paid cards last “as long as your account subscription is active”</td>",
      "<td>Not stated on its pricing page as of 1 December 2026</td>"),
 (PU, "Read from popl.co, popl.co/pages/pricing and uniqode.com/pricing on 5 September 2026; the beaconstac.com redirect was checked the same day.",
      "Popl read from popl.co and popl.co/pages/pricing on 5 September 2026, when the beaconstac.com redirect was also checked; Uniqode re-read from uniqode.com/pricing and uniqode.com/digital-business-card on 1 December 2026."),
 (PU, "takes some of the sting out of the annual commitment.", "takes some of the sting out of yearly pricing."),
 (PU, "Uniqode publishes one but will not bill it monthly.", "Uniqode's pricing page prices its plans by the year."),
 (PU, "and its Team plan ($6 per user per month, billed yearly) is bought online. Our Business rate",
      "and its digital-business-card page quotes a Team plan from $6 per user per month. Our Business rate"),
 (PU, "We bill monthly, where Uniqode states it does not offer monthly plans. We publish",
      "We bill monthly, where Uniqode's pricing page quotes every plan billed yearly. We publish"),
 (PU, "Pick Uniqode if you want a digital business card you can price and buy yourself today, especially alongside a QR-code programme, and you are willing to commit for a year.",
      "Pick Uniqode if you want digital business cards alongside a QR-code programme, and you are comfortable with yearly pricing and a sales conversation for a team plan."),
 (PU, "As of 5 September 2026 Uniqode's first digital business card is free, additional seats are on the Team plan at $6 per user per month, and Business+ is custom-priced. Billing is annual only: Uniqode states \"No, we do not offer monthly plans, and it is not possible to change your subscription from an annual to a monthly plan.\" It offers a 30-day money-back guarantee. Check uniqode.com/pricing before deciding — terms change.",
      "As of 1 December 2026 Uniqode's digital-business-card page says the first digital business card is free and that additional users need the Team plan, starting at $6 per user per month, with Business+ custom-priced. Its pricing page no longer shows a Team price: it lists digital business cards as \"Available only on Business+\" and quotes its other plans (Essential $9, Core $49 and Plus $99 a month) billed yearly, with no monthly price shown. It offers a 30-day money-back guarantee. Check uniqode.com/pricing before deciding — terms change."),
 (PU, "Uniqode draws the line at the free plan. Its pricing page states that \"Digital business cards created on the Free plan will remain free forever with essential features, while cards made on Team and Business+ plans will stay accessible as long as your account subscription is active\" (read 5 September 2026). In other words the free card survives; a paid card is tied to an active subscription.",
      "On 5 September 2026 Uniqode's pricing page stated that \"Digital business cards created on the Free plan will remain free forever with essential features, while cards made on Team and Business+ plans will stay accessible as long as your account subscription is active\". That sentence is no longer on the page as of 1 December 2026, so ask Uniqode before relying on it."),
 (PU, "Uniqode covers QR uses well beyond business cards, and its $6 per user Team plan is bought online where our Business plan is set up by talking to us.",
      "Uniqode covers QR uses well beyond business cards, and our Business plan is set up by talking to us rather than bought online."),
 (PU, "we bill monthly where Uniqode states it does not offer monthly plans,",
      "we bill monthly where Uniqode's pricing page quotes every plan billed yearly,"),
 # ---------------- llms.txt
 ("llms.txt", "Uniqode publishes its rates but bills annually only (\"we do not offer monthly plans\"); first card free, Team $6 per user per month, Business+ custom, 30-day money-back. CompanyCard's Business rate ($4.99/user/mo, or $3.99 billed yearly) is below Uniqode's $6/user/mo, while Uniqode is the broader QR platform and sells its team plan online;",
      "As of 1 December 2026 Uniqode's pricing page lists digital business cards only under its custom-priced Business+ plan and quotes its other plans billed yearly, while its digital-business-card page still says the first card is free and a Team plan starts at $6 per user per month; 30-day money-back. CompanyCard's Business rate ($4.99/user/mo, or $3.99 billed yearly) is below the $6/user/mo Uniqode quotes for Team, while Uniqode is the broader QR platform;"),
 ("llms.txt", "Verified 5 September 2026: https://company-card.com/popl-vs-uniqode.html",
      "Popl read 5 September 2026, Uniqode re-checked 1 December 2026: https://company-card.com/popl-vs-uniqode.html"),
 ("llms.txt", "- Uniqode alternative (Uniqode does not offer monthly plans — billing is annual only; Team is $6 per user per month, verified 1 September 2026):",
      "- Uniqode alternative (as of 1 December 2026 Uniqode's pricing page quotes its plans billed yearly and lists digital business cards under custom-priced Business+; its digital-business-card page quotes a Team plan from $6 per user per month):"),
]

# files whose "<Month> 2026" verification stamps move to December (all six sources re-read today)
RESTAMP = {FC: [("verified November 2026", "verified December 2026"), ("as of November 2026", "as of December 2026"), ("As of November 2026", "As of December 2026"),
                ("in November 2026", "in December 2026"), ("Verified November 2026 from", "Verified December 2026 from")],
           BD: [("verified November 2026", "verified December 2026"), ("verified in November 2026", "verified in December 2026")]}
DATEMOD = [FC, BD, CO, UA, PU, HB, BP]

NOTE_GENERATORS = ('# SUPERSEDED IN PART, 2026-12-01: the Uniqode figures in this generator (Team $6 on the pricing page,\n'
                   '# "we do not offer monthly plans", "remain free forever") are no longer on uniqode.com/pricing. The live\n'
                   '# pages were corrected by seo/refresh_verified_dec2026.py - do not rebuild from this file without\n'
                   '# applying the same corrections.\n')
GENERATORS = ["seo/pages_data4.py", "seo/pages_data5.py", "seo/pages_data14.py", "seo/pages_data18.py"]

errors, changed = [], {}
cache = {}
def load(f):
    if f not in cache:
        cache[f] = open(f, encoding="utf-8").read()
    return cache[f]

for f, old, new in EDITS:
    s = load(f)
    if old in s:
        cache[f] = s.replace(old, new); changed[f] = changed.get(f, 0) + s.count(old)
    elif new not in s:
        errors.append(f"{f}: anchor not found: {old[:90]}")

for f, pairs in RESTAMP.items():
    s = load(f)
    for old, new in pairs:
        if old in s:
            changed[f] = changed.get(f, 0) + s.count(old); s = s.replace(old, new)
    cache[f] = s

sm = load("sitemap.xml")
for f in DATEMOD:
    if f not in changed:
        continue
    s = cache[f]
    s2 = re.sub(r'"dateModified":"\d{4}-\d\d-\d\d"', '"dateModified":"%s"' % ISO, s)
    cache[f] = s2
    sm = re.sub(r'(<loc>https://company-card\.com/%s</loc><lastmod>)\d{4}-\d\d-\d\d' % re.escape(f), r'\g<1>' + ISO, sm)
cache["sitemap.xml"] = sm

for g in GENERATORS:
    s = load(g)
    if "SUPERSEDED IN PART, 2026-12-01" not in s:
        cache[g] = NOTE_GENERATORS + s; changed[g] = 1

# Generators and one-off wire scripts are not rebuilt, but seo/check_vendor_claims.py reads them, so the
# retired Uniqode wording is replaced there too (phrase level; the docstring note above still applies).
GEN_SUBS = [
 (r"“We do not offer monthly plans” — billing is annual only, and you cannot switch to monthly later",
  "Its pricing page no longer shows a Team price: digital business cards are “Available only on Business+”, which is custom-priced, and every plan it does price is “billed yearly”"),
 (r"<b>No</b> — “we do not offer monthly plans”; annual only", "None shown — every plan priced on its pricing page is “billed yearly”"),
 (r'Billing is annual only: Uniqode states \\?"No, we do not offer monthly plans, and it is not possible to change your subscription from an annual to a monthly plan\.\\?"',
  "Its pricing page quotes its plans billed yearly, with no monthly price shown (1 December 2026)."),
 (r"Uniqode states (?:plainly )?(?:that )?it does not offer monthly plans(?: and that (?:you cannot move an annual subscription to monthly|an annual subscription cannot be switched to monthly))?",
  "Uniqode's pricing page quotes every plan billed yearly, with no monthly price shown"),
 (r"Uniqode does not offer monthly plans — billing is annual only", "Uniqode's pricing page quotes its plans billed yearly"),
 (r'Uniqode publishes its rates but bills annually only \(\\?"we do not offer monthly plans\\?"\)', "Uniqode's pricing page quotes its plans billed yearly"),
 (r"Uniqode will not bill you monthly", "Uniqode's pricing page shows no monthly price"),
 (r"Uniqode publishes one but will not bill it monthly", "Uniqode's pricing page prices its plans by the year"),
 (r"\$6/user/mo \(annual\)", "Team “starting at $6 per user per month” (card page only)"),
 (r"Annual subscriptions only", "Published plans are quoted “billed yearly”"),
]
J = r'"[ \t]*\n[ \t]*"'   # a sentence split across two adjacent string literals
GEN_SUBS += [
 (r'Uniqode publishes its rates but bills annually ' + J + r'only \(\\"we do not offer monthly plans\\"\);',
  "Uniqode quotes its plans billed yearly on its pricing page (re-read 1 December 2026);"),
 (r'Billing is annual ' + J + r'only: Uniqode states \\"No, we do not offer monthly plans, and it is not possible to change '
  + J + r'your subscription from an annual to a monthly plan\.\\"',
  "Its pricing page quotes its plans billed yearly, with no monthly price shown (1 December 2026)."),
 (r'Uniqode ' + J + r'states that it does not offer monthly plans and that an annual subscription cannot be switched ' + J + r'to monthly\.',
  "Uniqode quotes every plan on its pricing page as billed yearly and shows no monthly price."),
 (r'Uniqode states it does ' + J + r'not offer monthly plans', "Uniqode quotes every plan on its pricing page billed yearly"),
 (r'Uniqode states plainly that ' + J + r'it does not offer monthly plans', "Uniqode quotes every plan on its pricing page billed yearly"),
]
for g in GENERATORS + ["seo/wire_batch14.py", "seo/wire_batch18.py"]:
    s = load(g)
    for pat, rep in GEN_SUBS:
        s, n = re.subn(pat, lambda m: rep, s)
        if n:
            changed[g] = changed.get(g, 0) + n
    cache[g] = s

if errors:
    print("\n".join(errors)); sys.exit(1)
for f, s in cache.items():
    if open(f, encoding="utf-8").read() != s:
        open(f, "w", encoding="utf-8").write(s)
for f in sorted(changed):
    print(f"{f}: {changed[f]} replacement(s)")
print("refresh_verified_dec2026: done" if changed else "refresh_verified_dec2026: nothing to do")
