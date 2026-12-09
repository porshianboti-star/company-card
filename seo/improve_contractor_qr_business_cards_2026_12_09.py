#!/usr/bin/env python3
"""Improve digital-business-card-for-contractors.html for "QR code business card for contractors" (2026-12-09). Idempotent.

Why: GSC 28 days to ~2026-12-07 (baseline for the next read): "qr code business
card for contractors" 17 impressions @ 19.3, "digital business card for
contractors" 8 @ 25.1 (25 impressions, 0 clicks). The page never says "QR code
business card" or "contractor business cards" in its title or a heading and is
untouched since 2026-08-02.

What: same shape as seo/improve_consultant_business_cards_2026_12_07.py.
(1) title / og / twitter / WebPage name -> "QR Code Business Card for
Contractors: Digital Business Card for Contractors & Tradespeople" (H1
unchanged); description leads with the query; (2) one section "Contractor
business cards: printed, QR code and link" before the FAQ, with a by-format
table; (3) two FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py;
(4) dateModified + sitemap lastmod; llms.txt.

Facts: seo/facts.py PLANS only. Free = one card, QR code + link, unlimited
edits, no scan cap, small clickable CompanyCard credit; Pro $4.99 / $3.99
yearly removes it and adds lead capture (a contact form the owner switches on;
leads in the dashboard, CSV export) for the card owner's own account; Business
$4.99 / $3.99 per user, no seat minimum, central admin dashboard, brand and
template lock, bought by contacting us. No lead capture or counters claimed for
crew members on Business (D-134). CompanyCard does not print cards. No wallet,
no statistic, no competitor; licence rules stay "check your licensing board".
"""
import json
import re

DATE = "2026-12-09"
F = "digital-business-card-for-contractors.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Contractors &amp; Tradespeople | CompanyCard"
NEW_T = "QR Code Business Card for Contractors: Digital Business Card for Contractors &amp; Tradespeople | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)
# JSON-LD copies use a raw ampersand
OLD_TJ = "Digital Business Card for Contractors & Tradespeople | CompanyCard"
NEW_TJ = "QR Code Business Card for Contractors: Digital Business Card for Contractors & Tradespeople | CompanyCard"
if OLD_TJ in s and NEW_TJ not in s:
    n = s.count(OLD_TJ)
    s = s.replace(OLD_TJ, NEW_TJ)
    changed.append("title-jsonld x%d" % n)

OLD_D = ("A digital business card for contractors, builders and tradespeople — a QR code for your van and "
         "quotes, a tap to call, and details you can change without reprinting a thing.")
NEW_D = ("A QR code business card for contractors, builders and tradespeople: one free digital business card "
         "behind the code on your van, quotes and printed cards, with tap to call and details you edit without reprinting.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- CONTRACTOR-QR-BUSINESS-CARDS-2026-12 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Questions contractors ask</h2>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Contractor business cards: printed, QR code and link</h2></div>'
    "<p>A QR code business card for a contractor is one card reached three ways: the QR code a homeowner "
    "scans, the link you text after a site visit, and a Save contact button that downloads your details "
    "as a vCard into their phone. The code and the link never change, so you edit the card when your "
    "number, service area or licence details change, and everything already printed keeps opening the "
    "current version.</p>"
    "<table class=\"lp-table\"><thead><tr><th>Format</th><th>What it does for a contractor</th></tr></thead><tbody>"
    "<tr><td><b>Printed business card</b></td><td>CompanyCard does not print cards. If you hand out "
    "paper ones, put your card's QR code on the back, so a card left on a kitchen counter still opens "
    "your current number.</td></tr>"
    "<tr><td><b>QR code on the van, yard sign or job board</b></td><td>The same code, printed large "
    "enough to scan from the pavement. It opens the card in the phone's browser; no app is needed.</td></tr>"
    "<tr><td><b>Quotes, estimates and invoices</b></td><td>The QR code in the footer and the link in the "
    "covering email, so the person paying can save your details and find you for the next job.</td></tr>"
    "<tr><td><b>Text after a site visit</b></td><td>The link, so your photos, reviews and licence line "
    "sit in the same thread as the quote.</td></tr>"
    "<tr><td><b>Crew on site</b></td><td>On Business, each crew member gets a matching card under the "
    "company's logo and colours, managed from one admin dashboard.</td></tr>"
    "</tbody></table>"
    "<p>For a self-employed tradesperson the free plan covers this: one card, the QR code, the link and "
    "Save contact, unlimited edits and no scan cap. It carries a small clickable CompanyCard credit under "
    "the card; Pro, at $4.99 a month or $3.99 a month billed yearly, removes it and adds custom "
    "branding, lead capture and analytics. See <a href=\"pricing.html\">pricing</a>, or the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide for sizing the code on print.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Do contractors still need printed business cards?",
     "You need a way to hand over your details in one step; paper is optional. A QR code business card "
     "is a link and a QR code that open your card in any browser, with tap to call and a Save contact "
     "button. CompanyCard does not print cards, but if you print your own, put the card's QR code on the "
     "back so a printed card never goes out of date when your number or service area changes."),
    ("Can a contracting company give every crew member a matching card?",
     "Yes. CompanyCard Business is $4.99 per user a month, or $3.99 per user a month billed yearly, with "
     "no seat minimum, so a three-person crew pays for three seats. It adds a central admin dashboard and "
     "a brand and template lock, so every card uses the company's logo and colours. Business is set up by "
     "contacting us rather than self-serve."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Questions contractors ask</h2>")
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
OLD_L = "- Digital business card for contractors & trades: https://company-card.com/" + F
NEW_L = ("- QR code business card for contractors, free (contractors, builders and trades; where the QR code, "
         "link, printed card and crew cards each go): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
