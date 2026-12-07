#!/usr/bin/env python3
"""Improve digital-business-card-for-consultants.html for "consultant business card(s)" (2026-12-07). Idempotent.

Why: GSC 28 days to 2026-12-05 (baseline for the next read): "consultant card"
5 impressions @ 30.6, "digital business card for consultants" 4 @ 41.0,
"consultant business cards" 3 @ 40.7, "consulting business card" 3 @ 43.3,
"consultant business card" 2 @ 63.5, "business cards for consultants" 1 @ 39,
"consulting business cards" 1 @ 46 (19 impressions, 0 clicks). The page never
says "consultant business card(s)" in its title or a heading and is untouched
since 2026-08-02.

What: same shape as seo/improve_freelancer_business_card_2026_12_06.py.
(1) title / og / twitter / WebPage name -> "Consultant Business Cards: Digital
Business Card for Consultants & Coaches" (H1 unchanged); description leads with
"consultant business cards"; (2) one section "Consultant business cards: which
version goes where" before the FAQ, with a by-situation table; (3) two FAQs,
visible + FAQPage JSON-LD, then sync_faq_schema.py; (4) dateModified + sitemap
lastmod; llms.txt.

Facts: seo/facts.py PLANS only (Free = one card, QR + link, profile, links and
socials, unlimited edits, no scan cap, small clickable CompanyCard credit; Pro
$4.99 / $3.99 yearly removes it; Business $4.99 / $3.99 per user, no seat
minimum, bought by contacting us). Save contact = vCard download. The Book a
call link is already described on this page. CompanyCard does not print cards.
No Wallet text added (owner decision pending since 2026-10-29). No statistic,
no competitor; credential and regulator rules stay "check that body's rules".
"""
import json
import re

DATE = "2026-12-07"
F = "digital-business-card-for-consultants.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Consultants &amp; Coaches | CompanyCard"
NEW_T = "Consultant Business Cards: Digital Business Card for Consultants &amp; Coaches | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_D = ("A digital business card for consultants and coaches — lead with your positioning, link to your "
         "work and let prospects book you from the same page. Free plan, no app for the recipient.")
NEW_D = ("Consultant business cards that keep up with your positioning: a free digital business card for "
         "consultants and coaches with QR code, link, Book a call and Save contact.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- CONSULTANT-BUSINESS-CARDS-2026-12 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Questions consultants ask about digital business cards</h2>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Consultant business cards: which version goes where</h2></div>'
    "<p>A consultant business card is one set of details, the card, reached three ways: a link you "
    "paste, a QR code someone scans, and a Save contact button that downloads your details as a vCard "
    "into their phone. Most consulting work is won through referrals and meetings, so the card has to "
    "be easy to forward and has to stay current when your positioning changes.</p>"
    "<table class=\"lp-table\"><thead><tr><th>Where you are</th><th>What to hand over</th></tr></thead><tbody>"
    "<tr><td><b>A first meeting or a workshop</b></td><td>Open your card on your phone and let them scan "
    "the QR code, then tap Save contact. No app is needed on their side.</td></tr>"
    "<tr><td><b>Referrals</b></td><td>The link, in one line the referrer can paste into an introduction "
    "email; the Book a call link on the card lets the prospect hold a slot without an email exchange.</td></tr>"
    "<tr><td><b>Proposals, statements of work and invoices</b></td><td>The link in the footer and the QR "
    "code on the last page, so the person who signs can save your details in one step.</td></tr>"
    "<tr><td><b>Talks, panels and slide decks</b></td><td>The QR code on your closing slide, large "
    "enough to scan from the back of the room.</td></tr>"
    "<tr><td><b>Printed business cards</b></td><td>CompanyCard does not print cards. If you print them, "
    "put your card's QR code on the back; when your niche, rates or availability change you edit the card, "
    "and the printed code keeps opening the current version.</td></tr>"
    "</tbody></table>"
    "<p>For a solo consultant the free plan covers all of this: one card, the QR code, the link and Save "
    "contact, unlimited edits and no scan cap. It carries a small clickable CompanyCard credit under the "
    "card; Pro, at $4.99 a month or $3.99 a month billed yearly, removes it and adds your own branding, "
    "lead capture and analytics. A consulting firm that wants matching cards for every consultant can use "
    "Business at $4.99 per user a month, or $3.99 billed yearly, with no seat minimum. See "
    "<a href=\"pricing.html\">pricing</a>, or put the code on anything you print with the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Do consultants still need printed business cards?",
     "You need a way to hand over your details in one step; paper is optional. A digital consultant "
     "business card is a link and a QR code that open your card in any browser, with a Save contact "
     "button and a Book a call link. If you also print cards, put the card's QR code on them, so a "
     "printed card never goes out of date when your positioning or rates change."),
    ("Can a consulting firm give every consultant a matching card?",
     "Yes. CompanyCard Business is $4.99 per user a month, or $3.99 per user a month billed yearly, with "
     "no seat minimum, so a two-person practice pays for two seats. It adds a central admin dashboard and "
     "a brand and template lock, so every consultant's card uses the firm's logo and colours. Business "
     "is set up by contacting us rather than self-serve."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Questions consultants ask about digital business cards</h2>")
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
OLD_L = "- Digital business card for consultants & coaches: https://company-card.com/" + F
NEW_L = ("- Consultant business cards, free (consultants, coaches and consulting firms; where the link, "
         "QR code, Book a call link and printed card each go): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
