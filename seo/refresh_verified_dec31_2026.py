#!/usr/bin/env python3
"""Monthly vendor re-verify, 31 December 2026 (batch 62). Idempotent.

Read on 2026-12-31 (served HTML; Mobilo also in a real browser). No price or free
card count changed since 1 December:
  blinq.me/pricing        Free 2 cards, Wallet, signature, backgrounds; Premium $9.99 / $7.33
                          annual ("Remove Blinq branding"); Business $6.99 / $4.99 per card, from 5
  hihello.com/pricing     Personal 2 cards, 5 scans; Professional $8 / $6 yearly; Business $6 / $5
                          per user, 5-100 users, "5 users minimum"
  wavecnct.com/pricing    Pro $9 / $7 annual; Teams $7 / $5, min 3. FAQ: "The free plan includes 1
                          digital card" (our table said "count not stated")
  popl.co/pages/pricing   "Request Pricing"; no price and no free plan on that page. It links to a
                          separate "Popl for Individuals" sign-up, so we say "lists no free plan"
  mobilocard.com/pricing-2 Pro $3; Teams $4 and Business $5 "Billed Annually"
  uniqode.com             pricing page: cards only on Business+ (custom); card page: first card free,
                          Team "starting at $6 per user per month"

best-virtual-business-card.html still carried September stamps. Baseline (GSC 28d to 12-29):
635 impressions @ 27.7, 1 click (previous 28d 134 @ 30.4); "virtual business card" 244 @ 26.5,
"virtual business cards" 123 @ 21.9, "best virtual business card" 52 @ 21.8.
Corrected there: the free card does not include an exact brand colour (app/product.js
PRO_FEATURES.customColor); the missing wallet pass is now stated.
"""
import json
import re

DATE = "2026-12-31"
changed = []


class Page:
    def __init__(self, fn):
        self.fn, self.s = fn, open(fn, encoding="utf-8").read()

    def sub(self, old, new, count, label):
        if new in self.s:
            return
        assert self.s.count(old) == count, (self.fn, label, self.s.count(old))
        self.s = self.s.replace(old, new)
        changed.append(f"{self.fn}: {label}")

    def save(self):
        s2, n = re.subn(r'("dateModified":\s*")\d{4}-\d{2}-\d{2}"', r"\g<1>" + DATE + '"', self.s)
        assert n == 1, (self.fn, "dateModified", n)
        open(self.fn, "w", encoding="utf-8").write(s2)
        t = open("sitemap.xml", encoding="utf-8").read()
        t, n = re.subn(r"(<loc>https://company-card\.com/" + re.escape(self.fn) + r"</loc><lastmod>)\d{4}-\d{2}-\d{2}",
                       r"\g<1>" + DATE, t)
        assert n == 1, (self.fn, "sitemap", n)
        open("sitemap.xml", "w", encoding="utf-8").write(t)


# ---- the two comparison pages: stamps, Wave's card count, Popl wording
p = Page("best-digital-business-card.html")
p.sub("Last updated: 1 December 2026", "Last updated: 31 December 2026", 1, "stamp")
p.save()

p = Page("free-digital-business-card-comparison.html")
p.sub("Last updated: 1 December 2026", "Last updated: 31 December 2026", 1, "stamp")
p.sub("as of 1 December 2026 its pricing page lists", "as of 31 December 2026 its pricing page lists", 1, "uniqode date")
p.sub('<td>Card included; count <span style="color:var(--slate-500)">not stated</span></td>', "<td>1 (per its pricing FAQ)</td>", 1, "wave free card count")
p.sub("Popl has no free plan at all.", "Popl's pricing page lists no free plan.", 2, "popl wording")
p.save()

# ---- best-virtual-business-card.html
p = Page("best-virtual-business-card.html")
p.sub("an honest look at the free plans. Verified September 2026.", "an honest look at the free plans. Verified December 2026.", 1, "description")
p.sub("and whether a wallet pass is included at $0.</span>",
      "and whether a wallet pass is included at $0. CompanyCard does not offer an Apple Wallet or Google Wallet pass; Blinq, HiHello and Wave Connect do.</span>",
      1, "criterion: wallet")
p.sub("As of September 2026, Blinq's Business plan bills a minimum of five team cards and HiHello's starts at five users — so a two-person business pays for five.",
      "As of December 2026, Blinq's Business plan bills a minimum of five team cards and HiHello's starts at five users, so a two-person business pays for five. Ours has a floor too: 10 users at $2 each, so $20 a month is the smallest bill.",
      1, "criterion: team")
p.sub("Your logo and brand colour are what make it read as professional. Check what the free tier shows and what removing it costs.",
      "Check what the free card shows and what removing it costs. On CompanyCard the free card takes your logo, photo and a ready-made colour; your exact brand colour and removing our credit are part of Pro.",
      1, "criterion: branding")
p.sub("<td>Your own logo and colour, a booking link, and a card that stays free</td>",
      "<td>Your own logo, a booking link, and a card that stays free</td>", 1, "row: one person")
p.sub("HiHello or Blinq (2 free each) beat us here as of November 2026", "HiHello or Blinq (2 free each) beat us here as of December 2026", 1, "row: cards")
p.sub("Competitor details verified September 2026 from their own pricing pages (HiHello and Blinq free-card counts re-checked 14 November 2026) and linked on our",
      "Competitor details verified 31 December 2026 from their own pricing pages, which are linked on our", 1, "note")
p.sub("If you do want the side-by-side numbers — free plan contents, seat minimums and published prices across six vendors — that lives on our",
      "The short version of the numbers is in the table below. The full side by side, with free plan contents, seat minimums and published prices for more vendors, is on our", 1, "intro")
p.sub("So this page is organised around those, not around a spec sheet.", "So this page is organised around those questions.", 1, "intro 2")
p.sub("HiHello's free plan caps its paper-card and badge scanner at five scans a month; scans of your own HiHello card are not limited. See our full",
      "And a wallet pass is something both of them have and we do not. HiHello's free plan caps its paper-card and badge scanner at five scans a month; scans of your own HiHello card are not limited. See our full",
      2, "FAQ: free")
p.sub("A free card with your own logo, brand colour and a booking link already looks established. Paying mainly buys removing the vendor's credit line, custom branding and analytics",
      "A free card with your own logo, a good photo and a booking link already looks established. On CompanyCard, paying mainly buys removing the credit line, adding more than five links, and custom branding and analytics",
      2, "FAQ: pay")

MARK = "<!-- BEST-VIRTUAL-SIDE-BY-SIDE-2026-12 -->"
ROWS = [
    ("CompanyCard", "1 card with a link and QR code, up to five links, small CompanyCard credit. CompanyCard does not offer an Apple Wallet or Google Wallet pass",
     "$4.99 ($3.99 billed yearly)", "$20, covers up to 10 users"),
    ("Blinq", "2 cards, email signature, virtual background, Apple &amp; Google Wallet. Removing Blinq branding is a paid feature",
     "$9.99 ($7.33 billed yearly)", "$34.95 for 5 cards ($24.95 billed yearly)"),
    ("HiHello", "2 cards, email signature, virtual background, Apple &amp; Google Wallet",
     "$8 ($6 billed yearly)", "$30 for 5 users ($25 billed yearly)"),
    ("Wave Connect", "Digital card, Apple &amp; Google Wallet, lead capture form, unlimited sharing. One card. Removing Wave branding is a paid feature",
     "$9 ($7 billed yearly)", "$21 for 3 users ($15 billed yearly)"),
]
SECTION = (
    MARK + '\n<section class="section" id="compare"><div class="container"><div class="section-head" style="margin-bottom:32px;">'
    "<h2>Four virtual business cards side by side</h2></div>\n"
    '<div class="lp-table lp-stack"><table><thead><tr><th>Virtual card</th><th>Free plan</th><th>Paid plan for one person, per month</th>'
    "<th>Smallest team bill, per month</th></tr></thead><tbody>"
    + "".join(f'<tr><td><b>{a}</b></td><td data-l="Free plan">{b}</td><td data-l="One person, per month">{c}</td>'
              f'<td data-l="Smallest team bill, per month">{d}</td></tr>' for a, b, c, d in ROWS)
    + '</tbody></table></div><p class="lp-note">Read from each vendor\'s own pricing page on 31 December 2026: '
    + " &middot; ".join(f'<a href="https://{u}" target="_blank" rel="noopener nofollow">{u}</a>'
                        for u in ("blinq.me/pricing", "www.hihello.com/pricing", "wavecnct.com/pricing"))
    + '. CompanyCard: our <a href="pricing.html">pricing page</a>. Team bills are the list price times the smallest number of '
    "seats each plan sells.</p></div></section>\n")
CSS = """@media (max-width: 640px) {
  .lp-stack thead { display: none; }
  .lp-stack tr { display: block; padding: 12px 0; border-bottom: 1px solid var(--slate-200); }
  .lp-stack tr:last-child { border-bottom: none; }
  .lp-stack td { display: block; padding: 5px 16px; border-bottom: none; }
  .lp-stack td[data-l]::before { content: attr(data-l) ": "; font-weight: 700; color: var(--ink); }
}
"""
if MARK not in p.s:
    a = "<h2>Which one fits your situation</h2>"
    assert p.s.count(a) == 1
    i = p.s.rfind("<section", 0, p.s.find(a))
    p.s = p.s[:i] + SECTION + p.s[i:]
    a = ".lp-table tr:last-child td { border-bottom: none; }\n"
    assert p.s.count(a) == 1
    p.s = p.s.replace(a, a + CSS)
    changed.append(p.fn + ": table")

FAQS = [
    ("Which virtual business card costs least for a small team?",
     "It depends on headcount. On the prices published on 31 December 2026, Wave Connect is the cheapest of the four "
     "above for three people if you pay yearly: $15 a month. For four people it and CompanyCard both come to $20. From "
     "five people up to 10, CompanyCard is the lowest of the four at a flat $20 a month. Mobilo, which is not in the "
     "table, lists its Teams plan at $4 a month billed annually with no stated minimum, so check it too."),
    ("Is a virtual business card the same as a virtual credit card?",
     "No. A virtual business card shares your contact details by link or QR code. A virtual credit card is a card number "
     "issued by a bank or an expense platform for paying online. CompanyCard makes the first kind and does not issue "
     "payment cards."),
]
i = p.s.find("<h2>Frequently asked questions</h2>")
assert i != -1
for q, a in FAQS:
    if f"<summary>{q}</summary>" not in p.s:
        j = p.s.find("</section>", i)
        k = p.s.rfind("</details>", i, j) + len("</details>")
        p.s = p.s[:k] + f'<details class="lp-faq"><summary>{q}</summary><p>{a}</p></details>' + p.s[k:]
        changed.append(p.fn + ": faq")
ld = [m for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', p.s, re.S)
      if json.loads(m.group(1)).get("@type") == "FAQPage"]
assert len(ld) == 1
data = json.loads(ld[0].group(1))
have = {q["name"] for q in data["mainEntity"]}
new = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS if q not in have]
if new:
    data["mainEntity"] += new
    p.s = p.s[:ld[0].start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + p.s[ld[0].end(1):]
    changed.append(p.fn + ": faq schema")
p.save()

t = open("llms.txt", encoding="utf-8").read()
old = "- Best virtual business card for small business & professionals (2026): https://"
new = ("- Best virtual business card for small business & professionals (free plan, one-person price and smallest team bill "
       "for CompanyCard, Blinq, HiHello and Wave Connect, read 31 December 2026): https://")
if new not in t:
    assert t.count(old) == 1
    open("llms.txt", "w", encoding="utf-8").write(t.replace(old, new))
    changed.append("llms.txt")
print("\n".join(changed) or "nothing (already applied)")
