#!/usr/bin/env python3
"""Realtors page: what to write on the card, by type of agent (2026-12-27). Idempotent.

Why: GSC 28 days to 2026-12-25 (baseline): page 678 impressions @ 42.7, 0
clicks. "real estate digital business card" 94 @ 47.8, "digital business
card(s) for realtors" 196 @ 53, "best digital business card for realtors" 162
@ 27.5. The page explains what belongs on a card but gives nothing to copy, and
a page about US/Canadian licensing used British spelling ("licence").

What: (1) one section with copy-and-adapt title / tagline / links per type of
agent, before "Setting up a realtor's card"; (2) two FAQs, visible + JSON-LD;
(3) American spelling in the page text; (4) dateModified, sitemap, llms.txt.
Title, H1 and description wording unchanged, so the read stays on the content.

Facts: field names read today in app/builder.html (Full name, Job title,
Company, Tagline) and app/product.js fieldTypes (Phone, Website, Book a call,
Address). Plans from seo/facts.py. Taglines are examples in brackets, no
statistic, no competitor.
"""
import json
import re

DATE = "2026-12-27"
F = "digital-business-card-for-realtors.html"
s = open(F, encoding="utf-8").read()
changed = []

for a, b in (("licence", "license"), ("Licence", "License"), ("eighbourhood", "eighborhood"),
             ("eighbour", "eighbor"), ("recognise", "recognize"), ("theme colour", "theme color")):
    if a in s:
        s = s.replace(a, b)
        changed.append("spelling " + a)

MARK = "<!-- REALTORS-WHAT-TO-WRITE-2026-12 -->"
ROWS = [
    ("New agent, no listings yet", "Real Estate Agent",
     "First-time buyers in [neighborhood]. Ask me what your budget buys here.",
     "Phone, a Book a call link, your brokerage profile page"),
    ("Buyer&rsquo;s agent", "Buyer&rsquo;s Agent",
     "Helping buyers in [area 1], [area 2] and [area 3]. License no. [number].",
     "Phone, a Book a call link for showings, your home-search page"),
    ("Listing agent", "Listing Agent",
     "Selling homes in [neighborhood]. Ask me for a price opinion on yours.",
     "Phone, a Book a call link for seller visits, your listings page"),
    ("Relocation or referral work", "Relocation Specialist",
     "Moving to [city]? I work with incoming buyers and referring agents. I speak [languages].",
     "Phone, email, the areas you cover, LinkedIn"),
    ("Commercial agent", "Commercial Real Estate Agent",
     "Retail and office leasing in [district]. Tenant and landlord side.",
     "Phone, email, LinkedIn, your current availability page"),
]
SECTION = (
    MARK + '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2 id="what-to-write">Real estate digital business card: what to write, '
    "by type of agent</h2></div>"
    "<p>Most of a real estate card fills itself in: name, brokerage, mobile number. The two lines agents "
    "get stuck on are the job title and the tagline, because they tell a stranger whether you are the "
    "right agent for them. Pick the row closest to your work, replace the brackets with your own details "
    "and paste it into the builder.</p>"
    '<div class="lp-table"><table><thead><tr><th>Your work</th><th>Job title</th><th>Tagline to adapt</th>'
    "<th>What to put first</th></tr></thead><tbody>"
    + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in ROWS)
    + "</tbody></table></div>"
    "<p>Use only a title your license and your brokerage allow, and add the brokerage phone number or your "
    'license number if your state asks for them; the <a href="#commission-rules">commission rules '
    "section</a> covers what to check. Name real neighborhoods rather than &ldquo;the greater metro "
    "area&rdquo;: a referring agent is matching a client to a place. When your focus changes, edit the "
    "line, and the QR code already printed on your signs opens the new version.</p>"
    "</div></section>\n"
)
if MARK not in s:
    i = s.find("Setting up a realtor's card</h2>")
    assert i != -1 and s.count("Setting up a realtor's card</h2>") == 1, "anchor"
    i = s.rfind("<section", 0, i)
    s = s[:i] + SECTION + s[i:]
    changed.append("section")

NEW_FAQS = [
    ("Do realtors still need printed business cards?",
     "Some do, and the two work together. Paper is handy when a phone is not out, and a digital card keeps "
     "the details right after you print. Put your card's QR code on the back of the printed card, on sign "
     "riders and on open-house flyers: it opens your live card, so a new number or brokerage does not make "
     "it wrong. CompanyCard gives you the QR code; it does not print cards or signs."),
    ("What should a new real estate agent put on a card before having any listings?",
     "Put the people and the place first, not past sales: the neighborhoods you are learning "
     "street by street, the clients you want, such as first-time buyers, and a link to book a call. Link "
     "to your brokerage profile until you have a listings page, then swap the link. The free CompanyCard "
     "plan is one card with unlimited edits, so the card can change as your work does."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions from realtors</h2>")
assert i != -1, "FAQ section not found"
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    j = s.find("</section>", i)
    k = s.rfind("</details>", i, j) + len("</details>")
    s = s[:k] + f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' + s[k:]
    changed.append("faq")

ld = [m for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
      if json.loads(m.group(1)).get("@type") == "FAQPage"]
assert len(ld) == 1, "FAQPage JSON-LD count %d" % len(ld)
data = json.loads(ld[0].group(1))
names = {q["name"] for q in data["mainEntity"]}
new = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
       for q, a in NEW_FAQS if q not in names]
if new:
    data["mainEntity"] += new
    s = s[:ld[0].start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + s[ld[0].end(1):]
    changed.append("faq-schema")

s2, n = re.subn(r'("dateModified":\s*")\d{4}-\d{2}-\d{2}"', r"\g<1>" + DATE + '"', s)
assert n == 1, "dateModified count %d" % n
if s2 != s:
    s = s2
    changed.append("dateModified")
open(F, "w", encoding="utf-8").write(s)

for fn, pat, rep in (
    ("sitemap.xml", r"(<loc>https://company-card\.com/" + re.escape(F) + r"</loc><lastmod>)\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE),
    ("llms.txt", r"- Digital business card for realtors & real estate agents \([^\n]*\): (https://company-card\.com/" + re.escape(F) + ")",
     r"- Digital business card for realtors & real estate agents (what to write by type of agent, open houses, "
     r"brokerage and license details, a six-point checklist for choosing a card): \g<1>"),
):
    t = open(fn, encoding="utf-8").read()
    t2, n = re.subn(pat, rep, t)
    assert n == 1, fn
    if t2 != t:
        open(fn, "w", encoding="utf-8").write(t2)
        changed.append(fn)
print("changed:", ", ".join(changed) or "nothing (already applied)")
