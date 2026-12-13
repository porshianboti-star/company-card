#!/usr/bin/env python3
"""Improve digital-business-card-for-tutors.html for "tutoring business cards" (2026-12-13). Idempotent.

Why: GSC 28 days to 2026-12-11 (baseline for the next read): "tutoring business
cards" 8 impressions @ 26.5, 0 clicks; it has been the named next candidate in
growth/geo-log.md since 2026-11-29. The page never says "tutoring business
card(s)" in its title or a heading and is untouched since 2026-08-02.

What: same shape as seo/improve_consultant_business_cards_2026_12_07.py.
(1) title / og / twitter / WebPage name -> "Tutoring Business Cards: Digital
Business Card for Tutors & Private Teachers" (H1 unchanged); description leads
with "tutoring business cards"; (2) one section "Tutoring business cards: which
version goes where" before the FAQ, with a by-situation table; (3) two FAQs,
visible + FAQPage JSON-LD, then sync_faq_schema.py; (4) dateModified + sitemap
lastmod; llms.txt.

Facts: seo/facts.py PLANS only (Free = one card, QR + link, profile, links and
socials, unlimited edits, no scan cap, small clickable CompanyCard credit; Pro
$4.99 / $3.99 yearly removes it and adds branding, lead capture and analytics;
Business $4.99 / $3.99 per user, no seat minimum, set up by contacting us, with
a central admin dashboard and brand/template lock). Save contact = vCard
download. The Book a call link and WhatsApp are already described on this page.
CompanyCard does not print cards. No wallet text, no statistic, no competitor;
safeguarding rules stay "check the rules where you work" as the page already says.
"""
import json
import re

DATE = "2026-12-13"
F = "digital-business-card-for-tutors.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Tutors &amp; Private Teachers | CompanyCard"
NEW_T = "Tutoring Business Cards: Digital Business Card for Tutors &amp; Private Teachers | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_D = ("A digital business card for tutors — one link that forwards through parent group chats, shows "
         "your subjects and safeguarding checks, and lets a parent book a trial lesson.")
NEW_D = ("Tutoring business cards that parents can forward: a free digital business card for tutors with "
         "QR code, link, Save contact and a Book a call link for a trial lesson.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- TUTORING-BUSINESS-CARDS-2026-12 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Frequently asked questions from tutors</h2>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Tutoring business cards: which version goes where</h2></div>'
    "<p>A tutoring business card is one set of details, the card, reached three ways: a link you "
    "paste, a QR code someone scans, and a Save contact button that downloads your details as a vCard "
    "into their phone. Most tutoring work comes from one parent recommending you to another, so the card "
    "has to be easy to forward and has to stay current when your subjects, rates or free slots change.</p>"
    "<table class=\"lp-table\"><thead><tr><th>Where you are</th><th>What to hand over</th></tr></thead><tbody>"
    "<tr><td><b>Parent group chats and recommendations</b></td><td>The link, in one line a parent can "
    "forward as it is; the Book a call link on the card lets the next parent ask for a trial lesson "
    "without a round of messages.</td></tr>"
    "<tr><td><b>At the door or after a lesson</b></td><td>Open your card on your phone and let the "
    "parent scan the QR code, then tap Save contact. No app is needed on their side.</td></tr>"
    "<tr><td><b>Flyers and noticeboards</b></td><td>The QR code, printed large enough to scan from a "
    "step away, next to one line saying what you teach.</td></tr>"
    "<tr><td><b>Online lessons</b></td><td>The link in your video-call profile, lesson notes and email "
    "signature, so a parent can save your number between sessions.</td></tr>"
    "<tr><td><b>Printed business cards</b></td><td>CompanyCard does not print cards. If you print them, "
    "put your card's QR code on the back; when your availability or rates change you edit the card, "
    "and the printed code keeps opening the current version.</td></tr>"
    "</tbody></table>"
    "<p>For a self-employed tutor the free plan covers all of this: one card, the QR code, the link and "
    "Save contact, unlimited edits and no scan cap. It carries a small clickable CompanyCard credit under "
    "the card; Pro, at $4.99 a month or $3.99 a month billed yearly, removes it and adds your own "
    "branding, lead capture and analytics. A tutoring business that wants matching cards for every tutor "
    "can use Business at $4.99 per user a month, or $3.99 billed yearly, with no seat minimum. See "
    "<a href=\"pricing.html\">pricing</a>, or put the code on anything you print with the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("Do tutors still need printed business cards?",
     "You need a way to hand over your details in one step; paper is optional. A digital tutoring "
     "business card is a link and a QR code that open your card in any browser, with a Save contact "
     "button and a Book a call link. If you also print cards or flyers, put the card's QR code on them, "
     "so a printed card never goes out of date when your rates or free slots change."),
    ("Can a tutoring business give every tutor a matching card?",
     "Yes. CompanyCard Business is $4.99 per user a month, or $3.99 per user a month billed yearly, with "
     "no seat minimum, so a two-tutor business pays for two seats. It adds a central admin dashboard and "
     "a brand and template lock, so every tutor's card uses the business's logo and colours. Business "
     "is set up by contacting us rather than self-serve."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions from tutors</h2>")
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
OLD_L = "- Digital business card for tutors & private teachers: https://company-card.com/" + F
NEW_L = ("- Tutoring business cards, free (tutors, private teachers and tutoring businesses; where the link, "
         "QR code, Book a call link and printed card each go): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
