#!/usr/bin/env python3
"""Improve digital-business-card-for-cleaners.html for "cleaning business cards" (2026-12-21). Idempotent.

Why: GSC 28 days (read 2026-12-21, baseline for the next read): "cleaning
business cards" 28 impressions @ 32.8, "cleaning business card" 6 @ 22.7,
"business card cleaning services" 1 @ 22.0; 0 clicks. The page never says
"cleaning business card(s)" in its title or a heading and its content is
untouched since 2026-08-02. (The realtors cluster, 572 impressions @ 44.4, is
bigger but that page was changed 10-03 and 11-13 and is still climbing; left
alone so its read stays clean.)

What: same shape as seo/improve_tutoring_business_cards_2026_12_13.py.
(1) title / og / twitter -> "Cleaning Business Cards: Digital Business Card for
Cleaners & Cleaning Businesses" (H1 unchanged); description leads with
"cleaning business cards"; (2) one section "Cleaning business cards: printed
and digital, which goes where" before the FAQ, with a by-format table; (3) two
FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py; (4) dateModified +
sitemap lastmod; llms.txt.

Facts: seo/facts.py PLANS only (Free = one card, QR + link, profile, links and
socials, unlimited edits, no scan cap, small clickable CompanyCard credit; Pro
$4.99 / $3.99 yearly removes it and adds branding, lead capture and analytics;
Business $4.99 / $3.99 per user, no seat minimum, bought by contacting us, with
central admin dashboard and brand/template lock). Save contact = vCard
download. CompanyCard does not print cards. No wallet text, no statistic, no
competitor; insurance/licence wording stays "check your local rule" as the page
already says. Lead capture is described only as part of Pro for the card owner.
"""
import json
import re

DATE = "2026-12-21"
F = "digital-business-card-for-cleaners.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Cleaners &amp; Cleaning Businesses | CompanyCard"
NEW_T = "Cleaning Business Cards: Digital Business Card for Cleaners &amp; Cleaning Businesses | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_D = ("A digital business card for cleaners — a QR for the door hanger and van, insurance and services "
         "shown up front, and a quote link that turns a flyer into a booking.")
NEW_D = ("Cleaning business cards that stay current: a free digital business card for cleaners with a QR "
         "code for the van and door hangers, insurance and services up front, and a quote link.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n == 3, "description count %d" % n
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- CLEANING-BUSINESS-CARDS-2026-12 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Questions cleaners')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Cleaning business cards: printed and digital, which goes where</h2></div>'
    "<p>A cleaning business card is one set of details, the card, reached three ways: a link you paste, "
    "a QR code someone scans, and a Save contact button that downloads your details as a vCard into "
    "their phone. Paper still has a job on a cleaning round; the digital card is what the paper points "
    "at, so a hanger or card printed months ago opens today's areas, hours and quote route.</p>"
    "<div class=\"lp-table\"><table><thead><tr><th>Where it goes</th><th>What to use</th></tr></thead><tbody>"
    "<tr><td><b>Quote visit or first clean</b></td><td>Open your card on your phone and let the client "
    "scan the QR code, then tap Save contact. No app is needed on their side. If you also hand over a "
    "printed card, put the same QR code on the back.</td></tr>"
    "<tr><td><b>Door hangers and flyers</b></td><td>The QR code, large enough to scan from a step away, "
    "next to one line naming what you clean and the word insured, if that is true for you.</td></tr>"
    "<tr><td><b>Van or car</b></td><td>The QR code on the rear doors at reading height, with the business "
    "name. It keeps working after you change your number or your areas.</td></tr>"
    "<tr><td><b>Letting agents, landlords and holiday-let hosts</b></td><td>The link, sent once and in "
    "your email signature, so every booking confirmation and invoice carries it.</td></tr>"
    "<tr><td><b>Regular clients passing you on</b></td><td>The link in your first confirmation text, so "
    "a client forwards the card rather than reading a number out from memory.</td></tr>"
    "</tbody></table></div>"
    "<p>CompanyCard does not print cards, hangers or van signs; you print them wherever you like and "
    "use the QR code from your card. For an owner-operator the free plan covers all of the above: one "
    "card, the QR code, the link and Save contact, unlimited edits and no scan cap. It carries a small "
    "clickable CompanyCard credit under the card; Pro, at $4.99 a month or $3.99 a month billed yearly, "
    "removes it and adds your own branding, lead capture and analytics on your card. A cleaning company "
    "that wants matching cards for every cleaner can use Business at $4.99 per user a month, or $3.99 "
    "billed yearly, with no seat minimum. See <a href=\"pricing.html\">pricing</a>, or the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide for putting the code on "
    "anything you print.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Do cleaners still need printed business cards?",
     "You need a way to hand over your details in one step; paper is optional. A digital cleaning "
     "business card is a link and a QR code that open your card in any browser, with a Save contact "
     "button and your quote route. If you also print cards, door hangers or flyers, put the card's QR "
     "code on them, so nothing you have printed goes out of date when your number, areas or prices change."),
    ("Can a cleaning company give every cleaner a matching card?",
     "Yes. CompanyCard Business is $4.99 per user a month, or $3.99 per user a month billed yearly, with "
     "no seat minimum, so a company with two cleaners pays for two seats. It adds a central admin "
     "dashboard and a brand and template lock, so every cleaner's card uses the company's logo and "
     "colours. Business is set up by contacting us rather than self-serve."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Questions cleaners ask about a digital business card</h2>")
assert i != -1, "FAQ section not found"
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    j = s.find("</section>", i)
    tail = "</details></div>"
    assert s[j - len(tail):j] == tail, "unexpected FAQ ending: " + repr(s[j-60:j])
    k = j - len("</div>")
    s = s[:k] + f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' + s[k:]
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>', s, re.S)
assert ld, "FAQPage JSON-LD not found"
data = json.loads(ld.group(1))
names = {q["name"] for q in data["mainEntity"]}
added = False
for q, a in NEW_FAQS:
    if q not in names:
        data["mainEntity"].append({"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}})
        added = True
        changed.append("faq-schema")
if added:
    s = s.replace(ld.group(1), json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)

m = re.search(r'("dateModified":\s*")(\d{4}-\d{2}-\d{2})(")', s)
assert m and len(re.findall(r'"dateModified"', s)) == 1, "WebPage dateModified not found once"
if m.group(2) != DATE:
    s = s[:m.start(2)] + DATE + s[m.end(2):]
    changed.append("dateModified")

open(F, "w", encoding="utf-8").write(s)

sm = open("sitemap.xml", encoding="utf-8").read()
pat = re.compile(r'(<loc>https://company-card\.com/' + re.escape(F) + r'</loc><lastmod>)(\d{4}-\d{2}-\d{2})')
mm = pat.search(sm)
assert mm, "sitemap entry not found"
if mm.group(2) != DATE:
    sm = pat.sub(r'\g<1>' + DATE, sm, count=1)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    changed.append("sitemap-lastmod")

ll = open("llms.txt", encoding="utf-8").read()
OLD_L = "- Digital business card for cleaners & cleaning businesses: https://company-card.com/" + F
NEW_L = ("- Cleaning business cards, free (cleaners and cleaning companies; where the QR code, link, "
         "door hangers, van and printed card each go): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
