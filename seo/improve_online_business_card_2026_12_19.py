#!/usr/bin/env python3
"""Improve digital-business-card-maker.html for "online business card" (2026-12-19). Idempotent.

Why: GSC 28 days (read 2026-12-19). Queries containing "online" = 227
impressions @ 52.4 on this page, 0 clicks. Baseline rows: "online business
card" 156 @ 59.7, "business card online" 27 @ 34.7, "digital business card
online" 23 @ 47.6, "design business cards online" 12 @ 38.3, "free business
cards online" 10 @ 29.8. The page says "online business card maker" but never
answers what an online business card is or where it is shared.

What: (1) title / og / WebPage name -> "Online Business Card: Free Maker With QR
Code & Link" (H1 unchanged); description leads with "online business card";
(2) one section "What an online business card is, and where to share it" before
the FAQ, with a where-to-share table; (3) two FAQs, visible + FAQPage JSON-LD;
(4) FAQ "Can I make cards for my whole team?" said "CSV, Google Workspace or
Microsoft 365" - seo/facts.py (owner, 2026-12-08) says team import from CSV or
Google Workspace; aligned to facts.py; (5) dateModified + sitemap lastmod;
llms.txt line.

Facts read from the product today: the on-page maker (assets/mini-builder.js)
draws a vCard QR and offers Download QR (PNG) and Download .vcf without an
account; a saved card has a permanent link and QR code; the app copies the link
(app/builder.html, app/dashboard.html); Save contact downloads a vCard; the card
opens in any browser. Free = one card with a small clickable CompanyCard
credit (seo/facts.py). No competitor, statistic or wallet text.
"""
import json
import re

DATE = "2026-12-19"
F = "digital-business-card-maker.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Free Online Business Card Maker — Digital Card, QR &amp; Link | CompanyCard"
NEW_T = "Online Business Card: Free Maker With QR Code &amp; Link | CompanyCard"
if NEW_T not in s:
    n = s.count(OLD_T)
    assert n == 2, "title count %d" % n
    s = s.replace(OLD_T, NEW_T)
    old_raw, new_raw = OLD_T.replace("&amp;", "&"), NEW_T.replace("&amp;", "&")
    assert s.count('"name":"' + old_raw + '"') == 1, "WebPage name"
    s = s.replace('"name":"' + old_raw + '"', '"name":"' + new_raw + '"')
    changed.append("title x3")

OLD_D = ("Free online business card maker: type your details, watch the live preview and QR code update, "
         "download the QR or .vcf, or save it as a digital card with a permanent link. No signup to try.")
NEW_D = ("Make an online business card free: type your details, watch the card and QR code build, then share "
         "it by link or QR code. Download the QR or .vcf with no signup.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n == 2, "description count %d" % n
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x2")

OLD_M = "imports employees from CSV, Google Workspace or Microsoft 365 and issues"
NEW_M = "imports employees from CSV or Google Workspace and issues"
if OLD_M in s:
    assert s.count(OLD_M) == 2, "m365 count"
    s = s.replace(OLD_M, NEW_M)
    changed.append("m365->facts")

MARK = "<!-- ONLINE-BUSINESS-CARD-2026-12 -->"
ANCHOR = ('<section class="section" style="background:var(--slate-50);">\n  <div class="container">\n'
          '    <div class="section-head" style="margin-bottom:32px;"><h2>Frequently asked questions</h2></div>')
SECTION = (
    MARK +
    '<section class="section">\n  <div class="container">\n'
    '    <div class="section-head" style="margin-bottom:32px;"><h2>What an online business card is, and where '
    "to share it</h2></div>\n"
    '    <div class="lp-prose"><p>An online business card is a web page with your contact details that opens '
    "from a link or a QR code. Nobody needs an app to read it: it opens in any phone browser, and Save contact "
    "puts your details into their contacts as a vCard. Because it lives online, you edit it once and every "
    "link and QR code you have already handed out opens the new version.</p></div>\n"
    '    <div class="lp-table">\n      <table>\n'
    "        <thead><tr><th>Where</th><th>How to share your online business card</th></tr></thead>\n        <tbody>\n"
    "          <tr><td><b>In person</b></td><td>Show the QR code on your phone; they scan it with the camera.</td></tr>\n"
    "          <tr><td><b>Text and chat apps</b></td><td>Copy the card link from the app and paste it into the "
    "message.</td></tr>\n"
    "          <tr><td><b>Email</b></td><td>Add the link to your email signature so every email carries "
    "it.</td></tr>\n"
    "          <tr><td><b>Social profiles and your website</b></td><td>Put the link in your bio or on your "
    "contact page.</td></tr>\n"
    "          <tr><td><b>Print</b></td><td>Download the QR code and place it on a printed card, flyer or sign. "
    "CompanyCard does not print cards.</td></tr>\n"
    "        </tbody>\n      </table>\n    </div>\n"
    '    <div class="lp-prose"><p style="margin-top:22px;">The maker above lets you try it without an account: '
    "download the QR code or a .vcf file straight away. Saving it as a CompanyCard gives you the permanent link "
    "and QR code on the free plan, which is one card with a small clickable CompanyCard credit under it; Pro "
    "removes the credit. See <a href=\"pricing.html\">pricing</a>, the "
    "<a href=\"free-digital-business-card.html\">free plan</a> in detail, or how to put the code on paper in the "
    "<a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p></div>\n"
    "  </div>\n</section>\n\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "FAQ anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("What is an online business card?",
     "A web page with your contact details that opens from a link or a QR code. It opens in any browser "
     "with no app, the other person can save your details to their contacts with one tap, and you can edit "
     "it at any time without changing the link or the QR code."),
    ("How do I share my online business card?",
     "Show the QR code to be scanned in person, paste the link into texts, chats and your email signature, "
     "put it in your social bios or on your website, and download the QR code to print on a card or flyer."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions</h2>")
assert i != -1
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    j = s.find("</section>", i)
    tail = "</details>\n  </div>\n"
    assert s[j - len(tail):j] == tail, "unexpected FAQ ending: " + repr(s[j-60:j])
    k = j - len("  </div>\n")
    s = s[:k] + f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n' + s[k:]
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?)</script>', s, re.S)
assert ld, "FAQPage JSON-LD not found"
data = json.loads(ld.group(1))
for e in data["mainEntity"]:
    e["acceptedAnswer"]["text"] = e["acceptedAnswer"]["text"].replace(
        "CSV, Google Workspace or Microsoft 365", "CSV or Google Workspace")
names = {q["name"] for q in data["mainEntity"]}
for q, a in NEW_FAQS:
    if q not in names:
        data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
new_ld = json.dumps(data, ensure_ascii=False)
if new_ld != ld.group(1):
    s = s.replace(ld.group(1), new_ld, 1)
    changed.append("faq-schema")

CSS = ("  .lp-table { max-width: 860px; margin: 0 auto; overflow-x: auto; }\n"
       "  .lp-table table { width: 100%; border-collapse: collapse; background: #fff; border: 1px solid var(--slate-200); border-radius: 14px; overflow: hidden; }\n"
       "  .lp-table th, .lp-table td { padding: 14px 18px; text-align: left; border-bottom: 1px solid var(--slate-200); font-size: .98rem; line-height: 1.5; }\n"
       "  .lp-table th { background: var(--slate-50); font-weight: 700; color: var(--ink); }\n"
       "  .lp-table td { color: var(--slate-600); }\n")
CSS_ANCHOR = "  @media (max-width: 860px) { .grid-3 { grid-template-columns: 1fr; } }\n"
if ".lp-table {" not in s:
    assert s.count(CSS_ANCHOR) == 1, "css anchor"
    s = s.replace(CSS_ANCHOR, CSS + CSS_ANCHOR, 1)
    changed.append("table-css")

m = re.search(r'("dateModified":\s*")(\d{4}-\d{2}-\d{2})(")', s)
assert m and len(re.findall(r'"dateModified"', s)) == 1
if m.group(2) != DATE:
    s = s[:m.start(2)] + DATE + s[m.end(2):]
    changed.append("dateModified")
open(F, "w", encoding="utf-8").write(s)

sm = open("sitemap.xml", encoding="utf-8").read()
pat = re.compile(r'(<loc>https://company-card\.com/' + re.escape(F) + r'</loc><lastmod>)(\d{4}-\d{2}-\d{2})')
mm = pat.search(sm)
assert mm
if mm.group(2) != DATE:
    sm = pat.sub(r'\g<1>' + DATE, sm, count=1)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    changed.append("sitemap-lastmod")

ll = open("llms.txt", encoding="utf-8").read()
OLD_L = "- Free online business card maker (digital card, QR, .vcf, no signup to try): https://company-card.com/" + F + "\n"
NEW_L = ("- Online business card: free maker (what an online business card is, where to share it, QR, .vcf, "
         "no signup to try): https://company-card.com/" + F + "\n")
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")
print("changed:", ", ".join(changed) or "nothing (already applied)")
