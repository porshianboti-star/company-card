#!/usr/bin/env python3
"""Improve electronic-business-card.html for "electronic business card free" (2026-12-03). Idempotent.

Why: GSC 28 days 11-04..12-01: "electronic business card free" 49 impressions
@ 28.6, "electronic business cards" 68 @ 57.5, "best electronic business
card(s)" 6 @ 48.5 + 5 @ 37.4, "free electronic business card" 4 @ 39.0,
"create electronic business card" 4 @ 35.8, "electronic business card app"
4 @ 64.0 (~145 impressions, 0 clicks; baseline for the next read). The title
never says "free" and the page never says what the free electronic card
includes or where it stops. Page untouched since 2026-08-02.

What: same shape as seo/improve_chiropractic_business_cards_2026_11_29.py.
(1) title / og / twitter -> "Free Electronic Business Card (vCard + QR Code)
| CompanyCard" (H1 unchanged); description leads with "free electronic
business card"; (2) one new section "What the free electronic business card
includes, and where it stops" before the FAQ, with an included / not-included
table; (3) two FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py;
(4) dateModified + sitemap lastmod; llms.txt.

Facts: seo/facts.py PLANS only (Free = one card, QR + link, profile, links and
socials, unlimited edits, no scan cap, no credit card, small clickable
CompanyCard credit; Pro $4.99 / $3.99 yearly adds unlimited links and files,
custom branding, lead capture, analytics, removes the credit; Business per
user, no seat minimum). Save-contact = vCard download, app/card-view.js
(CC.downloadVcard). New text does NOT mention the Wallet pass (owner decision
pending since 2026-10-29). No statistic, no competitor.
"""
import json
import re

DATE = "2026-12-03"
F = "electronic-business-card.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Electronic Business Card — Modern vCard for Professionals | CompanyCard"
NEW_T = "Free Electronic Business Card (vCard + QR Code) | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 3, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_D = "Create an electronic business card that saves straight to any phone's contacts. QR, link and vCard included — free to start, built for individuals and teams."
NEW_D = ("Create a free electronic business card that saves straight to any phone's contacts: "
         "vCard, QR code and link on the $0 plan, one card, unlimited edits. Pro removes the small credit.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- FREE-ELECTRONIC-BUSINESS-CARD-2026-12 -->"
ANCHOR = ('<section class="section" style="background:var(--slate-50);">\n  <div class="container">\n'
          '    <div class="section-head" style="margin-bottom:32px;"><h2>Frequently asked questions</h2></div>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>What the free electronic business card includes, and where it stops</h2></div>'
    "<p>The free plan is a complete electronic business card, not a trial: it costs $0, needs no "
    "credit card and does not expire. The person you share it with needs no app either; the card "
    "opens in any phone browser, and the Save contact button downloads your details as a vCard "
    "file their contacts app reads.</p>"
    "<table class=\"lp-table\"><thead><tr><th></th><th>Free ($0)</th><th>Pro ($4.99 a month, or $3.99 a month billed yearly)</th></tr></thead><tbody>"
    "<tr><td><b>Cards</b></td><td>One electronic business card</td><td>One card, for one person</td></tr>"
    "<tr><td><b>Sharing</b></td><td>QR code, sharing link and Save contact (vCard)</td><td>The same</td></tr>"
    "<tr><td><b>On the card</b></td><td>Your profile, links and socials; edit as often as you like, "
    "and the QR code you already printed keeps working</td><td>Adds unlimited links and files, "
    "custom branding and themes</td></tr>"
    "<tr><td><b>Scans and views</b></td><td>No scan cap</td><td>Adds lead capture and analytics</td></tr>"
    "<tr><td><b>Credit</b></td><td>A small clickable CompanyCard credit under the card</td><td>Removed</td></tr>"
    "</tbody></table>"
    "<p>The two limits of the free plan are the ones in the table: one card per person, and the "
    "small CompanyCard credit under it. If you need several cards for one person, your own "
    "colours and branding, or to see who opened your card, that is Pro. A team buys Business at "
    "$4.99 per user a month, or $3.99 billed yearly, with no seat minimum; see "
    "<a href=\"pricing.html\">pricing</a>. To make the card, follow "
    "<a href=\"how-to-make-a-digital-business-card.html\">how to make a digital business card</a>, "
    "or put the card's QR code on anything you print with the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p>"
    "</div></section>\n\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Is there a free electronic business card?",
     "Yes. CompanyCard's free plan is $0 with no credit card and no end date, and it includes one "
     "electronic business card with a QR code, a sharing link, a Save contact button that downloads "
     "your details as a vCard, your profile, links and socials, and unlimited edits, with no scan cap. "
     "The free card carries a small clickable CompanyCard credit under it; Pro, at $4.99 a month or "
     "$3.99 a month billed yearly, removes it."),
    ("Do the people I send my electronic business card to need an app?",
     "No. Your card opens in any phone or computer browser from the link or the QR code, and the "
     "Save contact button hands their contacts app a vCard file with your name, numbers, email and "
     "links. Nobody has to install anything or sign up to receive or save your card."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions</h2>")
assert i != -1, "FAQ section not found"
j = s.find("</section>", i)
tail = "</details>\n  </div>\n"
assert s[j - len(tail):j] == tail, "unexpected FAQ section ending: " + repr(s[j-60:j])
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    blk = f'\n<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
    k = j - len("\n  </div>\n")
    s = s[:k] + blk + s[k:]
    j = s.find("</section>", i)
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', s, re.S)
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
    s = s.replace(ld.group(1), json.dumps(data, ensure_ascii=False), 1)

m = re.search(r'("dateModified":")(\d{4}-\d{2}-\d{2})(")', s)
assert m and s.count('"dateModified"') == 1, "WebPage dateModified not found once"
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
OLD_L = "- Electronic business card (vCard): https://company-card.com/" + F
NEW_L = ("- Free electronic business card (vCard + QR code; what the $0 plan includes and its two "
         "limits: one card, small CompanyCard credit): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
