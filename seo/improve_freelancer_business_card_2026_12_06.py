#!/usr/bin/env python3
"""Improve digital-business-card-for-freelancers.html for "freelancer business card" (2026-12-06). Idempotent.

Why: GSC 28 days 11-07..12-04 (baseline for the next read): "freelancer business
card" 16 impressions @ 47.8, "digital business card for freelancer" 5 @ 31.6,
"virtual cards for freelancers..." 3 @ 30.3, "freelance card" 2 @ 35.5,
"digital business card freelancer" 2 @ 41.5, five more single rows
(32 impressions, 0 clicks, avg 42.3). The page never says "freelancer
business card" as a phrase in its title or a heading and is untouched since
2026-08-02.

What: same shape as seo/improve_free_electronic_business_card_2026_12_03.py.
(1) title / og / twitter / WebPage name -> "Freelancer Business Card: Free
Digital Business Card for the Self-Employed" (H1 unchanged); description leads
with "freelancer business card"; (2) one section "Freelancer business cards:
where each version goes" before the FAQ, with a by-situation table; (3) two
FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py; (4) dateModified +
sitemap lastmod; llms.txt.

Facts: seo/facts.py PLANS only (Free = one card, QR + link, profile, links and
socials, unlimited edits, no scan cap, no credit card, small clickable
CompanyCard credit; Pro $4.99 / $3.99 yearly removes it). Free link cap of 5 =
app/product.js ("More than 5 links on a card" is the Pro gate). Save contact =
vCard download (app/card-view.js). CompanyCard does not print cards. No Wallet
text (owner decision pending since 2026-10-29). No statistic, no competitor;
marketplaces are named generically with "read the platform's terms".
"""
import json
import re

DATE = "2026-12-06"
F = "digital-business-card-for-freelancers.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Freelancers &amp; Self-Employed | CompanyCard"
NEW_T = "Freelancer Business Card: Free Digital Business Card for the Self-Employed | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_N = '"name":"Digital Business Card for Freelancers & Self-Employed"'
NEW_N = '"name":"Freelancer Business Card: Free Digital Business Card for the Self-Employed"'
if NEW_N not in s and OLD_N in s:
    s = s.replace(OLD_N, NEW_N, 1)
    changed.append("webpage-name")

OLD_D = ("A free digital business card for freelancers, self-employed professionals and solopreneurs. "
         "Share by QR code or link, update it any time, and look established without a design budget.")
NEW_D = ("A free freelancer business card for the self-employed and solopreneurs: QR code, link and "
         "Save contact on the $0 plan, unlimited edits. Where to use it, printed and digital.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- FREELANCER-BUSINESS-CARD-2026-12 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Frequently asked questions from freelancers</h2>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Freelancer business cards: where each version goes</h2></div>'
    "<p>A freelancer business card is one set of details, the card, reached three ways: a link you "
    "paste, a QR code someone scans, and a Save contact button that downloads your details as a vCard "
    "into their phone. Which one you use depends on where you are when someone asks how to reach you.</p>"
    "<table class=\"lp-table\"><thead><tr><th>Where you are</th><th>What to hand over</th></tr></thead><tbody>"
    "<tr><td><b>In person</b> (a client's office, a co-working space, a meetup)</td><td>Open your card "
    "on your phone and let them scan the QR code, then tap Save contact. No app is needed on their side.</td></tr>"
    "<tr><td><b>Proposals, quotes and invoices</b></td><td>The link in the footer and the QR code next "
    "to it, so whoever pays the invoice can save your details in one step.</td></tr>"
    "<tr><td><b>Email</b></td><td>The link in your <a href=\"email-signature-generator.html\">email "
    "signature</a> and in the hand-over email at the end of a project.</td></tr>"
    "<tr><td><b>Freelance marketplaces</b></td><td>Some marketplaces restrict sharing contact details "
    "before a contract starts. Read the platform's terms before putting your card link in a profile "
    "or a proposal there.</td></tr>"
    "<tr><td><b>Printed business cards</b></td><td>CompanyCard does not print cards. If you print "
    "them, put your card's QR code on the back; when your rates, niche or availability change you "
    "edit the card, and the printed code keeps opening the current version.</td></tr>"
    "</tbody></table>"
    "<p>The free plan covers all of this for one person: one card, the QR code, the link and Save "
    "contact, up to five links and unlimited edits, with no scan cap. It carries a small clickable "
    "CompanyCard credit under the card; Pro, at $4.99 a month or $3.99 a month billed yearly, removes "
    "it and adds unlimited links and files, your own branding, lead capture and analytics. See "
    "<a href=\"pricing.html\">pricing</a>, or put the code on anything you print with the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Do freelancers still need business cards?",
     "You need a way to hand over your details in one step; paper is optional. A digital freelancer "
     "business card is a link and a QR code that open your card in any browser, with a Save contact "
     "button that puts you in the other person's phone. If you also print cards, put the card's QR "
     "code on them, so a printed card never goes out of date when your rates or availability change."),
    ("Is the freelancer business card free?",
     "Yes. CompanyCard's free plan is $0 with no credit card and no end date: one card with a QR code, "
     "a sharing link, a Save contact button, up to five links and unlimited edits, with no scan cap. "
     "The free card carries a small clickable CompanyCard credit under it; Pro, at $4.99 a month or "
     "$3.99 a month billed yearly, removes it."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions from freelancers</h2>")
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
OLD_L = ("- Digital business card for freelancers & the self-employed (also solopreneurs and sole "
         "traders): https://company-card.com/" + F)
NEW_L = ("- Freelancer business card, free (freelancers, the self-employed, solopreneurs and sole "
         "traders; where the link, QR code and printed card each go): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
