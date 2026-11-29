#!/usr/bin/env python3
"""Improve digital-business-card-for-chiropractors.html for "chiropractic business cards" / "chiropractic referral cards" (2026-11-29). Idempotent.

Why: GSC 28 days to 11-27 shows "chiropractic referral cards" 15 impressions
@ 41.2, "chiropractic business card" 5 @ 37.8, "chiropractic business cards"
4 @ 39.8, "chiropractor business card" 1 @ 30.0 (25 impressions, the baseline
for the next read). The title says "Digital Business Card for Chiropractors"
and never "chiropractic business cards"; the page never covers the printed
card or the refer-a-friend card a clinic hands to patients. Page content
untouched since 2026-08-02.

What: same shape as seo/improve_mortgage_broker_business_cards_2026_11_25.py.
(1) title / og / twitter / WebPage name -> "Chiropractic Business Cards &
Referral Cards: Digital Business Card for Chiropractors" (H1 unchanged);
description leads with chiropractic business cards; (2) one new section
"Chiropractic business cards and referral cards, printed and digital" before
"Setting up a chiropractor's card in the builder", with a by-format table;
(3) two FAQs, visible + FAQPage JSON-LD, then sync_faq_schema.py;
(4) dateModified + sitemap lastmod; llms.txt.

Facts: plan facts from seo/facts.py only (Free = one card, small clickable
CompanyCard credit, QR + link, unlimited edits; Pro $4.99 / $3.99 yearly adds
custom branding, lead capture, analytics, removes the credit). CompanyCard
does not print cards. New text does NOT mention the Wallet pass (owner decision
pending since 2026-10-29). No new regulatory rule: whether a referral card may
carry an offer or reward is left as a "check your board and insurers" pointer
to the page's existing advertising-rules paragraph. No statistic, no outcome
claim, no competitor.
"""
import json
import re

DATE = "2026-11-29"
F = "digital-business-card-for-chiropractors.html"
s = open(F, encoding="utf-8").read()
changed = []

OLD_T = "Digital Business Card for Chiropractors | CompanyCard"
NEW_T = "Chiropractic Business Cards &amp; Referral Cards: Digital Business Card for Chiropractors | CompanyCard"
NEW_TJ = "Chiropractic Business Cards & Referral Cards: Digital Business Card for Chiropractors | CompanyCard"
if NEW_T not in s and NEW_TJ not in s:
    head, sep, rest = s.partition("</head>")
    assert sep, "no </head>"
    # JSON-LD blocks take the raw "&", HTML attributes / <title> the entity
    def fix(part):
        out, pos = [], 0
        for m in re.finditer(r'<script type="application/ld\+json">.*?</script>', part, re.S):
            out.append(part[pos:m.start()].replace(OLD_T, NEW_T))
            out.append(m.group(0).replace(OLD_T, NEW_TJ))
            pos = m.end()
        out.append(part[pos:].replace(OLD_T, NEW_T))
        return "".join(out)
    n = s.count(OLD_T)
    assert n >= 3, "title not found"
    s = fix(head) + sep + fix(rest)
    changed.append("title x%d" % n)

OLD_D = "A digital business card for chiropractors"
NEW_D = "Chiropractic business cards and referral cards that stay current: a digital business card for chiropractors"
if NEW_D not in s:
    n = s.count(OLD_D)
    assert n >= 1, "description start not found"
    s = s.replace(OLD_D, NEW_D)
    changed.append("description x%d" % n)

MARK = "<!-- CHIROPRACTIC-BUSINESS-CARDS-2026-11 -->"
ANCHOR = ('<section class="section"><div class="container"><div class="section-head" '
          'style="margin-bottom:32px;"><h2>Setting up a chiropractor&#x27;s card in the builder</h2></div>')
SECTION = (
    MARK +
    '<section class="section"><div class="container lp-prose"><div class="section-head" '
    'style="margin-bottom:24px;"><h2>Chiropractic business cards and referral cards, printed and digital</h2></div>'
    "<p>Most chiropractic clinics still print two kinds of card. The chiropractic business card sits in a "
    "holder at reception and goes into a pocket at a health fair. The chiropractic referral card, "
    "sometimes called a refer-a-friend card, is the one a happy patient is handed to pass on to a "
    "colleague with a bad back. Both carry the same weakness: fees, hours, the booking system and the "
    "new-patient line change, and a box of cards does not. A CompanyCard gives every printed card a QR "
    "code that opens your live digital card, so the paper can stay short and the details that change "
    "live in one place you can edit. CompanyCard does not print cards; you add the QR code from your "
    "card to whatever you have printed.</p>"
    "<table class=\"lp-table\"><thead><tr><th>Where it goes</th><th>What to put on it</th></tr></thead><tbody>"
    "<tr><td><b>Printed chiropractic business card</b></td><td>Your name with the title your board "
    "permits, the clinic, your licence or registration number, the front-desk phone and the QR code. "
    "Leave fees, hours, insurers and the booking link to the digital card the code opens.</td></tr>"
    "<tr><td><b>Chiropractic referral card handed to a patient</b></td><td>One line saying who it is "
    "for (a friend or colleague in pain), a space for the referring patient's name if you track "
    "referrals, and the QR code, so the friend lands on what you treat and the first-visit booking "
    "link.</td></tr>"
    "<tr><td><b>Referral card for a trainer, massage therapist or physio</b></td><td>The same QR code "
    "plus your scope in a line: what to send you and what not to. The digital card carries the direct "
    "line for professional questions.</td></tr>"
    "<tr><td><b>Reception sign, appointment card and email signature</b></td><td>The QR code on the "
    "desk sign and the back of the appointment card, and the card link under your name in every email, "
    "so existing patients save your current details and forward them.</td></tr>"
    "</tbody></table>"
    "<p>Printed cards are advertising, so the wording on them follows the same board rules as the rest "
    "of your marketing; see <a href=\"#chiro-rules\">keeping a chiropractic clinic's details current</a> "
    "above. Whether a referral card may carry a discount, a free first visit or a reward for the "
    "patient who refers differs by state, country and insurer, so check your board and your insurers "
    "before printing an offer. One card is all a solo chiropractor needs, and the free plan covers it; "
    "it carries a small CompanyCard credit under the card. Pro is $4.99 a month, or $3.99 a month "
    "billed yearly, adds custom branding, lead capture and analytics, and removes the credit. A clinic "
    "with associates can give each practitioner a card; see <a href=\"pricing.html\">pricing</a> or "
    "the <a href=\"qr-code-business-card.html\">QR code business card</a> guide.</p>"
    "</div></section>\n"
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "setting-up anchor not unique"
    s = s.replace(ANCHOR, SECTION + ANCHOR, 1)
    changed.append("section")

if 'id="chiro-rules"' not in s:
    s, n = re.subn(r"<h2>(Keeping a chiropractic clinic&#x27;s details current)",
                   r'<h2 id="chiro-rules">\1', s)
    assert n == 1, "details-current heading not found once"
    changed.append("anchor-id")

NEW_FAQS = [
    ("What should a chiropractic business card say?",
     "Your name with the title your board permits, the word chiropractor, your clinic, your licence or "
     "registration number, the front-desk phone and a QR code. Details that change, such as fees, "
     "hours, the insurers you work with and your booking link, are better kept on the digital card the "
     "QR code opens, so a card printed today is still right after you raise a fee or move clinic. Leave "
     "outcome claims off, and check your board's advertising rule before printing."),
    ("What is a chiropractic referral card, and can it be digital?",
     "It is a card a clinic gives to patients, or to trainers and massage therapists, to pass on to "
     "someone who needs a chiropractor. It can be printed, digital or both: have a short referral card "
     "printed with the QR code from your CompanyCard on it, or let the patient forward the card link by "
     "text. Either way the friend opens your current details and first-visit booking link. Whether the "
     "card may carry an offer or a reward for the referrer depends on your board and insurers, so check "
     "before printing one. CompanyCard does not print cards."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


FAQ_H2 = "<h2>Questions chiropractors ask about digital business cards</h2>"
i = s.find(FAQ_H2)
assert i != -1, "FAQ section not found"
j = s.find("</section>", i)
assert s[j - len("</details></div>"):j] == "</details></div>", "unexpected FAQ section ending: " + s[j-60:j]
for q, a in NEW_FAQS:
    if f"<summary>{esc(q)}</summary>" in s:
        continue
    blk = f'<details class="lp-faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
    s = s[:j - len("</div>")] + blk + s[j - len("</div>"):]
    j = s.find("</section>", i)
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>', s, re.S)
assert ld, "FAQPage JSON-LD not found"
data = json.loads(ld.group(1))
names = {q["name"] for q in data["mainEntity"]}
for q, a in NEW_FAQS:
    if q not in names:
        data["mainEntity"].append({"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}})
        changed.append("faq-schema")
s = s.replace(ld.group(1), json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)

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
OLD_L = "- Digital business card for chiropractors: https://company-card.com/" + F
NEW_L = ("- Chiropractic business cards and referral cards: digital business card for chiropractors "
         "(conditions treated, first-visit booking link, fees, referrers' line, QR code for printed "
         "chiropractic business cards and refer-a-friend cards): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L, 1))
    changed.append("llms")

print("changed:", ", ".join(changed) or "nothing (already applied)")
