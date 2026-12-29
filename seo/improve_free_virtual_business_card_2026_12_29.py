#!/usr/bin/env python3
"""Virtual business card page: free, two ways to make one (2026-12-29). Idempotent.

Why: GSC 28 days to 2026-12-27 (baseline): page 557 impressions @ 34.7, 2 clicks
(previous 28 days 156 @ 37.8). "free digital business card" 83 @ 30.0, "free
virtual business card" 80 @ 29.1, "virtual business card free" 59 @ 28.0, "create
a virtual business card" 25 @ 26.3, "virtual contact card" 16 @ 28.8. The page has
a working maker but never says what the no-account download is and how it differs
from a saved card.

What: (1) section + table "two ways to make one here"; (2) two FAQs, visible +
JSON-LD, and a corrected offline FAQ; (3) title / og / twitter lead with "Free
Virtual Business Card" (H1 unchanged); (4) removed two statistics with no source
and a line that said the owner sees when someone opens the card (the product
counts views and saves, on Pro); (5) dateModified, sitemap, llms.txt.

Facts read today: assets/mini-builder.js (six fields, QR carries the vCard itself,
Download QR (PNG), Download .vcf, nothing stored), app/builder.html, seo/facts.py.
"""
import json
import re

DATE = "2026-12-29"
F = "virtual-business-card.html"
s = open(F, encoding="utf-8").read()
changed = []


def sub(old, new, count, label):
    global s
    if new in s:
        return
    assert s.count(old) == count, (label, s.count(old))
    s = s.replace(old, new)
    changed.append(label)


T = "Free Virtual Business Card: Maker With QR Code & Link | CompanyCard"
TH = T.replace("&", "&amp;")
OLD = "Virtual Business Card — Free Maker, No App Needed | CompanyCard"
sub("<title>Virtual Business Card Maker — Free, Live Preview, No App Needed | CompanyCard</title>", f"<title>{TH}</title>", 1, "title")
sub(f'<meta property="og:title" content="{OLD}">', f'<meta property="og:title" content="{TH}">', 1, "og")
sub(f'<meta name="twitter:title" content="{OLD}">', f'<meta name="twitter:title" content="{TH}">', 1, "twitter")
sub(f'"name":"{OLD}"', f'"name":"{T}"', 1, "WebPage name")
D = "Make a free virtual business card on this page: download the QR code or contact file with no account, or save it and share one link you can update anytime."
sub('<meta name="description" content="Make a virtual business card free. One link and QR code with all your details — share it anywhere, update it anytime. No app required.">',
    f'<meta name="description" content="{D}">', 1, "description")

sub("<p>The average paper business card is thrown away within a week — and the details on it start expiring the day it's printed. A virtual business card flips that: it costs nothing to \"reprint\", it can't be lost, and it gets smarter over time as you add links, offers and content.</p>",
    "<p>The details on a paper card are fixed the day it is printed. A virtual business card can change: edit it once, and the link and QR code you have already shared show the new version. There is nothing to reprint, and you can add a link or an offer whenever you have one.</p>", 1, "paper stat")
sub("<p>Virtual cards also close the loop. When someone opens your card, you can see it. When they save your contact or leave their details through lead capture, that's a warm follow-up you would never get from paper.</p>",
    "<p>Paper still has its place: it works when nobody has a phone out, and some people like to be handed something. Many owners print the QR code on a paper card and get both.</p>", 1, "tracking line")
sub("<b>On video calls.</b> Half of professional first impressions now happen on Zoom, Meet or Teams — where a paper card is useless. Paste",
    "<b>On video calls.</b> You can't hand a paper card through a screen. Paste", 1, "calls stat")
sub("<p>A saved image of your QR code displays offline on your phone; the receiver needs a connection to open the card — which they nearly always have, since they just scanned it with a smartphone.</p>",
    "<p>It depends on the QR code. The one you download from the maker on this page carries the contact details inside the code, so a phone can read them with no connection. The QR code of a saved card opens a web page, so the person scanning it needs to be online; a saved image of the code still shows on your own phone offline.</p>", 1, "offline FAQ")

CSS = """  .lp-table { max-width: 860px; margin: 0 auto 22px; overflow-x: auto; }
  .lp-table table { width: 100%; border-collapse: collapse; background: #fff; border: 1px solid var(--slate-200); }
  .lp-table th, .lp-table td { padding: 13px 16px; text-align: left; vertical-align: top; border-bottom: 1px solid var(--slate-200); font-size: .98rem; line-height: 1.5; }
  .lp-table th { background: var(--slate-50); font-weight: 700; color: var(--ink); }
  .lp-table td { color: var(--slate-600); }
  @media (max-width: 640px) { .lp-table th, .lp-table td { padding: 10px 9px; font-size: .86rem; } }
"""
if ".lp-table {" not in s:
    a = "  .lp-related { text-align:center;"
    assert s.count(a) == 1
    s = s.replace(a, CSS + a)
    changed.append("css")

MARK = "<!-- VIRTUAL-FREE-TWO-WAYS-2026-12 -->"
ROWS = [
    ("Account", "None", "A free account, no credit card"),
    ("What it holds", "Name, job title, company, phone, email and website", "The same, plus your photo, links and social profiles"),
    ("What the QR code does", "Offers to add you to the phone's contacts. The details are inside the code",
     "Opens your card page, with a Save contact button"),
    ("When your number changes", "Make a new one and share it again", "Edit the card. The link and QR code stay the same"),
    ("CompanyCard credit", "None on the QR image or the contact file", "A small credit under the free card. Pro removes it"),
    ("Good for", "Sending your details to someone today", "Anything you print, and everyday sharing"),
]
SECTION = (
    MARK + '\n<section class="section" id="free">\n  <div class="container lp-prose">\n'
    '    <div class="section-head" style="margin-bottom:24px;"><h2>Free virtual business card: two ways to make one here</h2></div>\n'
    "<p>Both are free, and both start with the six fields above. You can download the result straight away, "
    "or save it as a card with its own link. The difference shows up later, when something on the card changes.</p>\n"
    '<div class="lp-table"><table><thead><tr><th></th><th>Download it from this page</th><th>Save it as a card</th></tr></thead><tbody>'
    + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in ROWS)
    + "</tbody></table></div>\n"
    "<p><b>Which to pick:</b> if the QR code is going on a van, a sign or a printed card, save the card first and "
    "use that QR code. A code with the details inside it cannot be corrected once it is printed. The free plan "
    "covers one card with unlimited edits; the <a href=\"pricing.html\">pricing page</a> lists what Pro adds.</p>\n"
    "  </div>\n</section>\n\n")
if MARK not in s:
    a = "<h2>What a virtual business card does better</h2>"
    assert s.count(a) == 1
    i = s.rfind("<section", 0, s.find(a))
    s = s[:i] + SECTION + s[i:]
    changed.append("section")

NEW_FAQS = [
    ("Can I get a free virtual business card without signing up?",
     "Yes. Fill in the maker on this page, then download the QR code as a PNG or your details as a .vcf contact "
     "file. No account is needed. You need a free account only when you want a card page with its own link, which "
     "you can edit after sharing."),
    ("What is a virtual contact card?",
     "Usually a vCard (.vcf): your name, phone, email and company in a format that a phone or email app can add to "
     "its contacts. A virtual business card is a web page with the same details plus your photo and links. Its Save "
     "contact button gives the visitor a vCard."),
]
i = s.find("<h2>Frequently asked questions</h2>")
assert i != -1
for q, a in NEW_FAQS:
    if f"<summary>{q}</summary>" in s:
        continue
    j = s.find("</section>", i)
    k = s.rfind("</details>", i, j) + len("</details>")
    s = s[:k] + f'\n<details class="lp-faq"><summary>{q}</summary><p>{a}</p></details>' + s[k:]
    changed.append("faq")
ld = [m for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
      if json.loads(m.group(1)).get("@type") == "FAQPage"]
assert len(ld) == 1
data = json.loads(ld[0].group(1))
names = {q["name"] for q in data["mainEntity"]}
new = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in NEW_FAQS if q not in names]
if new:
    data["mainEntity"] += new
    s = s[:ld[0].start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + s[ld[0].end(1):]
    changed.append("faq-schema")

s2, n = re.subn(r'("dateModified":\s*")\d{4}-\d{2}-\d{2}"', r"\g<1>" + DATE + '"', s)
assert n == 1
if s2 != s:
    s = s2
    changed.append("dateModified")
open(F, "w", encoding="utf-8").write(s)

for fn, pat, rep in (
    ("sitemap.xml", r"(<loc>https://company-card\.com/" + re.escape(F) + r"</loc><lastmod>)\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE),
    ("llms.txt", r"- Virtual business card(?: \([^\n]*\))?: (https://company-card\.com/" + re.escape(F) + ")",
     r"- Virtual business card (free maker on the page: download a QR code or .vcf with no account, or save a card "
     r"with its own link and edit it later): \g<1>"),
):
    t = open(fn, encoding="utf-8").read()
    t2, n = re.subn(pat, rep, t)
    assert n == 1, (fn, n)
    if t2 != t:
        open(fn, "w", encoding="utf-8").write(t2)
        changed.append(fn)
print("changed:", ", ".join(changed) or "nothing (already applied)")
