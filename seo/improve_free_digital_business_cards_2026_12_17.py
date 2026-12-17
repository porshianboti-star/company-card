#!/usr/bin/env python3
"""Improve free-digital-business-card.html for "free digital business cards" (2026-12-17). Idempotent.

Why: GSC 28 days to 2026-12-15 (baseline for the next read). The "free" query
family is 609 impressions, 1 click, and this page - the one built for it - takes
6 of them at position 66.2; the rest land on the maker page (145 @ 23.4),
virtual-business-card (119 @ 22.1) and the homepage (97 @ 19.5). Property rows:
"digital business cards free" 67 @ 27.1, "free digital business card" 55 @ 29.2,
"free digital business cards" 36 @ 15.1, "digital business card free" 35 @ 18.7.
The page's content is untouched since 2026-09-29 and says "free digital business
cards" (plural) only inside two FAQ questions.

What: same shape as seo/improve_tutoring_business_cards_2026_12_13.py.
(1) title / og / twitter / WebPage name -> "Free Digital Business Cards: Make
Yours With a QR Code, No Credit Card" (H1 unchanged); description leads with
"free digital business cards"; (2) one section "Free digital business cards:
what $0 covers, and where it stops" before the FAQ, with a plain limits table;
(3) two FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py; (4)
dateModified + sitemap lastmod; llms.txt; (5) "Most "free" cards in this market
are trials" -> "Some" (the "Most" was never verified; rule 1).

Facts: seo/facts.py PLANS only (Free = one card, QR code and sharing link,
profile, links and socials, unlimited edits, no scan cap, no credit card, small
clickable CompanyCard credit; Pro $4.99 / $3.99 yearly removes it and adds
custom branding, lead capture and analytics; Business $4.99 / $3.99 per user, no
seat minimum, bought by contacting us). Read from the app today: Share window
button "Download QR code (PNG)" in app/builder.html and app/dashboard.html;
CC.downloadQR in app/product.js = 1024 px code + 64 px white margin, made in the
browser; a brand-colour QR is a Pro card feature. Save contact = vCard download.
CompanyCard does not print cards.

Deliberately NOT stated: how many cards Pro allows (pricing.html does not say),
any wallet pass, any competitor's plan, any statistic.
"""
import json
import re

DATE = "2026-12-17"
F = "free-digital-business-card.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Free Digital Business Card — No Credit Card, No Catch | CompanyCard"
NEW_T = "Free Digital Business Cards: Make Yours With a QR Code, No Credit Card | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 4, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    changed.append("title x%d" % n)

OLD_D1 = ("Get a free digital business card with QR code, sharing link and unlimited updates. No credit "
          "card, no trial clock. Upgrade only when your team grows.")
OLD_D2 = ("Get a free digital business card with QR code, sharing link and unlimited updates. No credit "
          "card, no trial clock.")
NEW_D = ("Free digital business cards from CompanyCard: one card with a QR code, sharing link, Save contact "
         "and unlimited edits. $0 forever, no credit card, no trial clock.")
if NEW_D not in s:
    n1 = s.count(OLD_D1)
    assert n1 == 2, "description count %d" % n1
    s = s.replace(OLD_D1, NEW_D)
    n2 = s.count('content="' + OLD_D2 + '"')
    assert n2 == 1, "twitter description count %d" % n2
    s = s.replace('content="' + OLD_D2 + '"', 'content="' + NEW_D + '"')
    changed.append("description x%d" % (n1 + n2))

OLD_M = "<p>Most \"free\" cards in this market are trials with a countdown, or cards you can build but not really use."
NEW_M = "<p>Some \"free\" cards are trials with a countdown, or cards you can build but not really use."
if OLD_M in s:
    assert s.count(OLD_M) == 1
    s = s.replace(OLD_M, NEW_M)
    changed.append("most->some")

MARK = "<!-- FREE-DIGITAL-BUSINESS-CARDS-2026-12 -->"
ANCHOR = ('<section class="section" style="background:var(--slate-50);">\n  <div class="container">\n'
          '    <div class="section-head" style="margin-bottom:32px;"><h2>Frequently asked questions</h2></div>')
SECTION = (
    MARK +
    '<section class="section">\n  <div class="container">\n'
    '    <div class="section-head" style="margin-bottom:32px;"><h2>Free digital business cards: what $0 covers, '
    "and where it stops</h2></div>\n"
    '    <div class="lp-prose"><p>Free digital business cards differ mostly in their limits, so here are '
    "ours in one table. Nothing in the left column needs a credit card, and none of it runs out.</p></div>\n"
    '    <div class="lp-table">\n      <table>\n'
    "        <thead><tr><th>Question</th><th>On the CompanyCard free plan</th></tr></thead>\n        <tbody>\n"
    "          <tr><td><b>How many cards?</b></td><td>One card per account.</td></tr>\n"
    "          <tr><td><b>How do I share it?</b></td><td>A QR code and a sharing link, both made for you. "
    "There is no scan cap.</td></tr>\n"
    "          <tr><td><b>What does the other person need?</b></td><td>Nothing. The card opens in any browser, "
    "and Save contact downloads your details as a vCard into their phone.</td></tr>\n"
    "          <tr><td><b>Can I change it later?</b></td><td>Yes, as often as you like. The link and the QR "
    "code stay the same and open the current version.</td></tr>\n"
    "          <tr><td><b>Can I print the QR code?</b></td><td>Yes. Download QR code (PNG) in the Share window "
    "saves a 1024-pixel code with a white margin. CompanyCard does not print cards.</td></tr>\n"
    "          <tr><td><b>Is there a time limit?</b></td><td>No. $0 forever, with no trial clock.</td></tr>\n"
    "          <tr><td><b>What is the catch?</b></td><td>A small clickable CompanyCard credit sits under a "
    "free card.</td></tr>\n"
    "          <tr><td><b>What is not included?</b></td><td>Custom branding, a QR code in your brand colour, "
    "lead capture and analytics. Those are Pro.</td></tr>\n"
    "        </tbody>\n      </table>\n    </div>\n"
    '    <div class="lp-prose"><p style="margin-top:22px;">So the free plan suits one person who wants one card: a '
    "freelancer, a sole trader, a small business owner. If the credit under the card matters to you, Pro "
    "removes it for $4.99 a month, or $3.99 a month billed yearly. If you need matching cards for several "
    "people, each person can make a free card of their own, or the company can use Business at $4.99 per "
    "user a month, or $3.99 billed yearly, with no seat minimum. See <a href=\"pricing.html\">pricing</a>, "
    "how the QR code goes on print in the <a href=\"qr-code-business-card.html\">QR code business card</a> "
    "guide, or <a href=\"free-digital-business-card-comparison.html\">free plans compared, with sources</a>.</p></div>\n"
    "  </div>\n</section>\n\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("How many free digital business cards can I make?",
     "One per account. The free plan gives one person one digital business card, with a QR code, a "
     "sharing link, a Save contact button and unlimited edits. If several people need cards, each can "
     "make a free card of their own, or the company can use Business at $4.99 per user a month, or $3.99 "
     "per user a month billed yearly, with no seat minimum."),
    ("Can I print the QR code from a free digital business card?",
     "Yes. Open the Share window and choose Download QR code (PNG) to save a 1024-pixel code with a white "
     "margin, then place it on a printed card, flyer or sign. CompanyCard does not print cards. The "
     "printed code keeps opening the current version of your card after you edit it."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions</h2>")
assert i != -1, "FAQ section not found"
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    j = s.find("</section>", i)
    tail = "</details>\n  </div>\n"
    assert s[j - len(tail):j] == tail, "unexpected FAQ ending: " + repr(s[j-60:j])
    k = j - len("  </div>\n")
    s = s[:k] + f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n' + s[k:]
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
OLD_L = "- Free digital business card: https://company-card.com/" + F + "\n"
NEW_L = ("- Free digital business cards (what $0 covers and where it stops: one card per account, QR code, link, "
         "Save contact, unlimited edits, a small CompanyCard credit): https://company-card.com/" + F + "\n")
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
