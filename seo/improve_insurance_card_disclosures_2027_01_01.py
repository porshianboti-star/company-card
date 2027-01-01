#!/usr/bin/env python3
"""digital-business-card-for-insurance-agents.html: what a card must disclose, from the rules (2027-01-01). Idempotent.

Why: GSC 28 days (12-03 to 12-30, baseline): page 206 impressions @ 23.9, 1 click. "digital business cards for
insurance professionals" 53 @ 28.3, "insurance professionals digital business cards" 48 @ 27.9, "insurance sales
digital business cards" 33 @ 26.6, "what are typical insurance agent disclosures for business card" 4 @ 14.5. The
page answered the last one only with unsourced "most jurisdictions" / "many states expect" sentences.

Sources, all read 2027-01-01:
- California Insurance Code 1725.5 (leginfo.legislature.ca.gov; as amended by Stats. 2023 ch. 280, effective
  2024-01-01): licence number on business cards, type size, the word "Insurance", emails, fines 200/500/1000.
- Texas 28 TAC 21.104(a)(2) and 21.102 (law.cornell.edu copy, amended eff. 2021-11-07).
- 42 CFR 422.2260 and 422.2267(e)(41) (eCFR API, text as of 2026-12-01): TPMO definition and disclaimer.
Deliberately NOT stated: that a business card is an "advertisement" in Texas or "marketing" under Medicare rules
(neither text names business cards), anything about other states, and whether a given card layout meets
California's type sizes.

Product facts: app/product.js fieldTypes has no "custom field"; the row is called "Custom link" and takes a link
or text. Free card: FREE_FIELD_LIMIT = 5. Title, H1 and description wording unchanged apart from US spelling.
"""
import json
import re

DATE = "2027-01-01"
F = "digital-business-card-for-insurance-agents.html"
s = open(F, encoding="utf-8").read()
changed = []

# 1. US spelling (the page is about US licensing) in visible text, metadata and schema.
for a, b in [("licence", "license"), ("Licence", "License"), ("LICENCE", "LICENSE"), ("neighbouring", "neighboring"),
             ("colour", "color"), ("liability cover.", "liability coverage.")]:
    if a in s:
        s = s.replace(a, b)
        changed.append(a)


def sub(old, new, n):
    global s
    c = s.count(old)
    if c == 0 and new in s:
        return
    assert c == n, (c, old)
    s = s.replace(old, new)
    changed.append(old[:30])


# 2. The builder row is called "Custom link".
sub("Many states expect the number on marketing, so put it in a custom field that goes out with every share, "
    "non-resident states included.",
    "California requires the number on business cards, and other states have their own rules. Put it in the tagline, "
    "under your name, so it goes out with every share, non-resident states included.", 1)
sub("and your license number and licensed states in a custom field.",
    "and your license number and licensed states in the tagline.", 1)
sub("List the lines you write and the carriers you are appointed with in the tagline, plus",
    "Add the lines you write and the carriers you are appointed with after the license number in the tagline, plus", 1)
sub("Your license number, usually yes; many states expect it on marketing, so add it as a field.",
    "Your license number, yes; California requires it on business cards, so add it to the tagline.", 2)

# 3. Regulators section -> sourced table.
H_OLD = "<h2>State insurance regulators and what an agent's card may need to carry</h2></div>"
H_NEW = "<h2>What disclosures does an insurance agent's business card need?</h2></div>"
if H_NEW not in s:
    i = s.index(H_OLD)
    j = s.index("</div></section>", i + len(H_OLD))
    body = (
        "<p>It depends on the state that licensed you. The usual disclosures are your license number, the full "
        "licensed name of you or your agency, and a plain statement that you sell insurance. Here is what three "
        "rules say, read on 1 January 2027.</p>"
        '<div class="lp-table"><table><thead><tr><th>Rule</th><th>What it says</th></tr></thead><tbody>'
        "<tr><td><b>California</b><br>"
        '<a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=INS&amp;sectionNum=1725.5." '
        'rel="noopener">Insurance Code 1725.5</a></td><td>Names business cards directly. They must show your license '
        "number, in type at least as large as any phone number, address or fax number and no smaller than 8-point, and "
        "the word &ldquo;Insurance&rdquo;. Emails about licensed work need the license number too. Fines are $200 for a "
        "first offense, $500 for a second and $1,000 after that.</td></tr>"
        "<tr><td><b>Texas</b><br>"
        '<a href="https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-21-104" rel="noopener">28 TAC '
        "21.104</a></td><td>An advertisement must identify who is responsible for it. When it covers insurance in "
        "general and not one insurer&rsquo;s policy, one of these is enough: your full licensed name, your registered "
        "assumed name or your Texas license number. The rule does not name business cards.</td></tr>"
        "<tr><td><b>Medicare Advantage</b><br>"
        '<a href="https://www.ecfr.gov/current/title-42/section-422.2267" rel="noopener">42 CFR 422.2267</a></td>'
        "<td>Agents who sell plans for more than one Medicare Advantage organization must carry a standard disclaimer "
        "on marketing materials and on their website. Whether your card counts as marketing depends on what it says, "
        "so ask the plan&rsquo;s compliance team.</td></tr>"
        "</tbody></table></div>"
        "<p>Other states set their own rules, so check with your state department of insurance before you print or "
        "share. This is a summary, not legal advice.</p>"
        "<p>On a CompanyCard, the tagline under your name is the place for the license number, the states and the word "
        "insurance. If a rule changes, or your compliance contact flags a phrase, you correct the card once and every "
        "printed QR code opens the corrected version. Text printed on paper next to the QR code does not change, so "
        "get that part right before it goes to the printer.</p>")
    s = s[:i] + H_NEW + body + s[j:]
    changed.append("disclosures section")

# 4. FAQs.
FAQS = [
    ("What are typical insurance agent disclosures for a business card?",
     "Typically your license number, the full licensed name of you or your agency, and the word insurance. California "
     "requires the license number and the word Insurance on business cards under Insurance Code 1725.5. Rules differ by "
     "state, so check with your state department of insurance."),
    ("Does my insurance license number have to be on my business card?",
     "In California, yes: Insurance Code 1725.5 requires it on business cards, in type at least as large as your phone "
     "number or address and no smaller than 8-point. In other states, ask your department of insurance. Adding the "
     "number also lets a client look up your license."),
]
m = re.search(r'<script type="application/ld\+json">(\{"@context":\s*"https://schema.org",\s*"@type":\s*"FAQPage".*?)</script>', s, re.S)
assert m, "FAQPage"
data = json.loads(m.group(1))
names = {q["name"] for q in data["mainEntity"]}
new = [(q, a) for q, a in FAQS if q not in names]
if new:
    for q, a in new:
        data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    s = s.replace(m.group(1), json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)
    i = s.index("<h2>Frequently asked questions from insurance agents</h2>")
    j = s.index("</details></div></section>", i) + len("</details>")
    s = s[:j] + "".join(f'<details class="lp-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in new) + s[j:]
    changed.append("faqs")

s, n = re.subn(r'("dateModified":\s*")\d{4}-\d{2}-\d{2}"', r'\g<1>' + DATE + '"', s)
assert n == 1, n
open(F, "w", encoding="utf-8").write(s)

sm = open("sitemap.xml", encoding="utf-8").read()
sm, n = re.subn("(" + re.escape(F) + r"</loc><lastmod>)\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
assert n == 1
open("sitemap.xml", "w", encoding="utf-8").write(sm)

ll = open("llms.txt", encoding="utf-8").read()
ll2 = ll.replace("insurance professionals (licence details, one-tap quotes,",
                 "insurance professionals (what a card must disclose in California, Texas and for Medicare Advantage, "
                 "license number, quote link,")
assert ll2 != ll or "what a card must disclose" in ll
open("llms.txt", "w", encoding="utf-8").write(ll2)
print("changed:", changed or "nothing")
