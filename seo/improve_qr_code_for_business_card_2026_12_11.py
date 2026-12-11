#!/usr/bin/env python3
"""Improve qr-code-business-card.html for "QR code for a business card" how-to intent (2026-12-11). Idempotent.

Why: GSC 28 days to ~2026-12-09 (page filter *qr-code-business-card): 438 impressions,
0 clicks. Head terms sit at 48-67 ("qr code business card" 104 @ 52.7, "qr code business
card free" 43 @ 50.9, "business card qr code" 40 @ 48.1), but the how-to phrasings already
rank on page 1-2: "create qr code for business card" 10 @ 18.0, "qr code for business card"
3 @ 16.3, "business card qr code generator" 5 @ 6.8. The page has no section that answers
"how do I put a QR code on my printed business card". Page untouched since 2026-09-29
(apart from the 12-07 / 12-08 claim sweeps).

What: (1) <title> drops "No Signup" (downloading the QR PNG and sharing need a free account:
builder.html gatedDeploy -> openSignup) and names the how-to intent; og/twitter/WebPage
name follow; H1 unchanged. (2) One section "How to add a QR code to your business card"
before "Smart places to put your QR code": five steps + a print-check table. (3) Two FAQs,
visible + FAQPage JSON-LD. (4) dateModified + sitemap lastmod; llms.txt line.

Facts, all read from the product today: the Share window has "Download QR code (PNG)"
(app/builder.html, app/dashboard.html) - CC.downloadQR in app/product.js draws 1024 px of
code inside a 64 px white quiet zone, made in the browser; the QR points to the card link
(/c/<slug>), so editing the card never changes the code; a branded (brand-colour) QR is a Pro
card feature. CompanyCard does not print cards. No competitor, no statistic, no wallet.
"""
import json
import re

DATE = "2026-12-11"
F = "qr-code-business-card.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "<title>QR Code Business Card Generator — Free, Live QR, No Signup | CompanyCard</title>"
NEW_T = "<title>QR Code Business Card Generator: Free QR Code for Your Business Card | CompanyCard</title>"
if NEW_T not in s:
    assert s.count(OLD_T) == 1, "title"
    s = s.replace(OLD_T, NEW_T)
    changed.append("title")

OLD_N = "QR Code Business Card — Free Generator | CompanyCard"
NEW_N = "QR Code Business Card Generator: Free QR Code for Your Business Card | CompanyCard"
if OLD_N in s:
    n = s.count(OLD_N)
    assert n == 3, "og/twitter/WebPage name count %d" % n
    s = s.replace(OLD_N, NEW_N)
    changed.append("names x%d" % n)

OLD_D = ("Generate a QR code business card free. One scan shares your full contact details — no app for "
         "the receiver. Branded QR and view counts on Pro.")
NEW_D = ("Make a free QR code for your business card: one scan opens your full contact details, no app for "
         "the receiver. Download a print-ready PNG and add it to your printed card.")
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n == 2, "description count %d" % n
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)
OLD_DT = ("Generate a QR code business card free. One scan shares your full contact details — no app for "
          "the receiver.\"")
NEW_DT = ("Make a free QR code for your business card: one scan opens your full contact details, no app for "
          "the receiver.\"")
if OLD_DT in s:
    s = s.replace(OLD_DT, NEW_DT, 1)
    changed.append("twitter description")

MARK = "<!-- QR-FOR-BUSINESS-CARD-HOWTO-2026-12 -->"
ANCHOR = '<div class="section-head" style="margin-bottom:32px;"><h2>Smart places to put your QR code</h2></div>'
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>How to add a QR code to your business card</h2></div>'
    '<p>A QR code on a printed business card works best when it opens a card you can still edit. '
    'Here is the whole job, from a blank card to a printed one:</p>'
    '<ol>'
    '<li><b>Build your card.</b> Add your name, job title, company, phone, email, website and links '
    'in the free CompanyCard builder. The free plan is one card.</li>'
    '<li><b>Save it to a free account and open Share.</b> Your card gets a short link, and the QR '
    'code points to that link.</li>'
    '<li><b>Download the QR code.</b> "Download QR code (PNG)" in the Share window saves a print-ready '
    'image: 1024&nbsp;px of code inside a white border. It is made in your browser.</li>'
    '<li><b>Place it in your print design.</b> Put the PNG on the back of your card (or beside your '
    'name on the front) in whatever tool or print shop you already use. CompanyCard does not print cards.</li>'
    '<li><b>Test, then print.</b> Print one proof, scan it with an iPhone and an Android phone, and '
    'only then order the full run.</li>'
    '</ol>'
    '<p>Because the code opens your card link rather than storing your details, you can change your '
    'number, title or links later and every card you have already handed out still opens the current version.</p>'
    '<div class="lp-table"><table><thead><tr><th>Print check</th><th>What to do</th></tr></thead><tbody>'
    '<tr><td><b>Size</b></td><td>At least 2&nbsp;×&nbsp;2&nbsp;cm (0.8&nbsp;inch) on a business card</td></tr>'
    '<tr><td><b>Quiet zone</b></td><td>Keep the white border from the PNG; do not crop it or print over it</td></tr>'
    '<tr><td><b>Contrast</b></td><td>Dark code on a light background; avoid printing it on a photo or texture</td></tr>'
    '<tr><td><b>Finish</b></td><td>Matte scans more reliably than high gloss under bright light</td></tr>'
    '<tr><td><b>Colour</b></td><td>Black by default; a QR in your brand colour is a Pro card feature</td></tr>'
    '<tr><td><b>Label</b></td><td>A short line such as "Scan to save my contact" tells people what the code does</td></tr>'
    '</tbody></table></div>'
    '</div></section>\n\n<section class="section">\n  <div class="container lp-prose">\n    '
)
if MARK not in s:
    pre = '<section class="section">\n  <div class="container lp-prose">\n    ' + ANCHOR
    assert s.count(pre) == 1, "anchor"
    s = s.replace(pre, SECTION + ANCHOR, 1)
    changed.append("section")

NEW_FAQS = [
    ("How do I add a QR code to my printed business card?",
     "Build your card in CompanyCard, save it to a free account and use \"Download QR code (PNG)\" in the "
     "Share window. Place that image on your print design, keep its white border, make it at least 2×2 cm, "
     "and scan a printed proof before ordering the full run. CompanyCard does not print cards."),
    ("Will the QR code on my printed cards still work if I change my details?",
     "Yes. The code opens your card's link rather than storing your details, so when you edit your phone "
     "number, title or links, every card you have already printed opens the updated version. You only "
     "reprint if you delete the card."),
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
    assert s[j - len(tail):j] == tail, "FAQ ending: " + repr(s[j-60:j])
    k = j - len("  </div>\n")
    s = s[:k] + f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n' + s[k:]
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>', s, re.S)
assert ld
data = json.loads(ld.group(1))
names = {q["name"] for q in data["mainEntity"]}
added = False
for q, a in NEW_FAQS:
    if q not in names:
        data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
        added = True
if added:
    s = s.replace(ld.group(1), json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)
    changed.append("faq-schema")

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
    open("sitemap.xml", "w", encoding="utf-8").write(pat.sub(r'\g<1>' + DATE, sm, count=1))
    changed.append("sitemap-lastmod")

ll = open("llms.txt", encoding="utf-8").read()
OLD_L = "- QR code business card: https://company-card.com/" + F
NEW_L = ("- QR code business card, free (how to add the QR code to a printed business card: download, "
         "size, print checks): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")
print("changed:", ", ".join(changed) or "nothing (already applied)")
