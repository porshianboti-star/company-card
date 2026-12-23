#!/usr/bin/env python3
"""Improve virtual-background-for-video-calls.html for "virtual background with QR code" (2026-12-23). Idempotent.

Why: GSC 28 days (read 2026-12-23, baseline): page 204 impressions @ 28.8, 0
clicks. "vc background" 67 @ 33.3, "virtual background with qr code" 29 @ 34.1,
"zoom background with qr code" 29 @ 27.8, "are branded virtual backgrounds free
or usually part of a paid team plan" 9 @ 5.8. The page showed no picture of the
result and still described the tool from before e337a4d (8 rooms, own logo).

What: title / description lead with the QR code; a real sample and the 8 rooms;
a "what goes on it" table; 3 FAQs (visible + schema); two old answers made exact.

Facts, all read today from app/background.html + app/background.js: 8 rooms + 3
plain colours; 1920x1080 PNG; logo PNG/JPG/WebP/SVG, kept in the browser, never
uploaded; name and title from the card; QR opens the card, on the opposite side
from the name in a room, bottom right on a plain colour; both can be switched
off; the QR is left out when the card has no public link yet; no plan check
anywhere in the tool (needs an account with a card); plain colours show the
CompanyCard name until a logo is added. No competitor, no statistic. Not
presented as something other vendors lack.
"""
import json
import re

DATE = "2026-12-23"
F = "virtual-background-for-video-calls.html"
s = open(F, encoding="utf-8").read()
changed = []


def swap(old, new, count, tag):
    global s
    if new in s:
        return
    n = s.count(old)
    assert n == count, "%s: found %d" % (tag, n)
    s = s.replace(old, new)
    changed.append(tag)


swap("Branded Virtual Backgrounds for Zoom, Meet & Teams | CompanyCard",
     "Virtual Background With QR Code and Logo: Zoom, Meet, Teams | CompanyCard", 3, "title")
swap("Put your business card on every video call. Generate branded virtual backgrounds for Zoom, Google Meet "
     "and Microsoft Teams — with your name, role and QR code.",
     "Make a free virtual background with a QR code to your card, your logo, name and title. Eight rooms, "
     "1920×1080 PNG, for Zoom, Google Meet and Microsoft Teams.", 2, "description")
swap("<b>Generate from your card.</b> Your background is built from your card's details and brand colours — nothing to design.",
     "<b>Generate from your card.</b> Pick a room and add your logo. Your name, title and QR code come from your card.",
     1, "step 1")

CSS = """  .lp-table { max-width: 860px; margin: 0 auto 24px; overflow-x: auto; }
  .lp-table table { width: 100%; border-collapse: collapse; background: #fff; border: 1px solid var(--slate-200); border-radius: 14px; overflow: hidden; }
  .lp-table th, .lp-table td { padding: 14px 18px; text-align: left; vertical-align: top; border-bottom: 1px solid var(--slate-200); font-size: .98rem; line-height: 1.5; }
  .lp-table th { background: var(--slate-50); font-weight: 700; color: var(--ink); }
  .lp-table td { color: var(--slate-600); }
  .vb-shot { max-width: 860px; margin: 0 auto 36px; }
  .vb-shot img, .vb-rooms img { display: block; width: 100%; height: auto; border-radius: 14px; }
  .vb-shot figcaption, .vb-rooms figcaption { margin-top: 8px; font-size: .92rem; color: var(--slate-500); text-align: center; }
  .vb-rooms { max-width: 1040px; margin: 0 auto; display: grid; grid-template-columns: repeat(4,1fr); gap: 18px; }
  .vb-rooms figure { margin: 0; }
  @media (max-width: 860px) { .vb-rooms { grid-template-columns: repeat(2,1fr); gap: 12px; } }
  @media (max-width: 640px) { .lp-table thead { display: none; } .lp-table tr { display: block; padding: 14px 18px; border-bottom: 1px solid var(--slate-200); } .lp-table td { display: block; padding: 0 0 6px; border: 0; } }
</style>"""
if ".vb-rooms" not in s:
    assert s.count("</style>") == 1
    s = s.replace("</style>", CSS)
    changed.append("css")

ROOMS = [("courtyardglass", "Courtyard office"), ("parisboiserie", "Paris studio"),
         ("timberstudio", "Timber studio"), ("teakgreen", "Garden office"),
         ("olivestudio", "Olive studio"), ("partnerlounge", "Partner lounge"),
         ("vclounge", "Park view lounge"), ("archspa", "Arch reception")]
MARK = "<!-- VBG-QR-2026-12 -->"
ANCHOR = '<section class="section" style="background:var(--slate-50);">\n  <div class="container" style="max-width:820px;">\n    <div class="section-head" style="margin-bottom:32px;"><h2>Set up your video background</h2></div>'
SECTION = (
    MARK + '<section class="section">\n  <div class="container">\n'
    '    <div class="section-head" style="margin-bottom:28px;"><h2>A virtual background with a QR code: what goes on it</h2></div>\n'
    '    <figure class="vb-shot"><img src="assets/home/video-background.webp" width="1200" height="675" loading="lazy" '
    'alt="Sample video call: a room background with a company logo, name and title on the left wall and a Scan my card QR code at the top right">'
    '<figcaption>Sample person and company. Logo, name and title on one side, QR code on the other, you in the middle.</figcaption></figure>\n'
    '    <div class="lp-table"><table><thead><tr><th>On the background</th><th>Where it comes from</th><th>Good to know</th></tr></thead><tbody>\n'
    '<tr><td><b>QR code</b></td><td>Your digital business card</td><td>Labelled “Scan my card”. It opens your card in the phone’s browser, with a Save contact button and no app. '
    'Edit your phone number or links later and the same code opens the updated card.</td></tr>\n'
    '<tr><td><b>Logo</b></td><td>Your own PNG, JPG, WebP or SVG</td><td>Colours adjust so the logo stays readable on the wall, or you keep the original. Your logo is not uploaded to us. '
    'Without a logo, your company name is shown in the room.</td></tr>\n'
    '<tr><td><b>Name and title</b></td><td>Your card</td><td>These are part of the picture, so download a new one when your title changes. You can switch them off.</td></tr>\n'
    '<tr><td><b>Room</b></td><td>Eight rooms, or a plain dark, gold or light colour</td><td>The middle is kept clear for you.</td></tr>\n'
    '    </tbody></table></div>\n'
    '    <div class="section-head" style="margin:44px auto 24px;"><h3>The eight rooms</h3></div>\n'
    '    <div class="vb-rooms">\n' +
    "".join('<figure><img src="app/rooms/thumb-%s.webp?v=1" width="400" height="225" loading="lazy" alt="%s virtual background, empty room">'
            '<figcaption>%s</figcaption></figure>\n' % (i, n, n) for i, n in ROOMS) +
    '    </div>\n  </div>\n</section>\n\n'
)
if MARK not in s:
    assert s.count(ANCHOR) == 1, "anchor"
    s = s.replace(ANCHOR, SECTION + ANCHOR)
    changed.append("section")

# exact answers in place of two loose ones (sync_faq_schema.py copies them to the schema)
swap("Yes — modern phone cameras read QR codes off screens easily. Keep the code in a corner at the generated size and it scans from a typical laptop video tile.",
     "Yes, when your tile is shown large enough. The code is drawn with crisp edges on a white panel, away from your face. If it is small in a "
     "crowded gallery view, ask people to pin you, or paste your card link in the chat.",
     2, "scan answer")

NEW_FAQS = [
    ("How do I make a Zoom background with a QR code?",
     "Create a free CompanyCard, open Video background in your account, pick a room and add your logo. The QR code to your card is "
     "already on the picture. Download the PNG, then in Zoom go to Settings → Background & effects → + → Add image and choose that PNG."),
    ("Is the virtual background free, or part of a paid plan?",
     "On CompanyCard it is free. You need a free account with a card, because the name, title and QR code come from it. The rooms carry "
     "no CompanyCard mark; the plain colour styles show our name until you add your own logo. The free card itself has a small CompanyCard "
     "credit under it, which Pro removes."),
    ("Why does my background look mirrored?",
     "Your own preview can look mirrored, so the text and QR code seem to read backwards. Everyone else on the call sees them the right way round. "
     "Leave the picture as it is; flipping it would make it wrong for them."),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


i = s.find("<h2>Frequently asked questions</h2>")
assert i != -1
for q, a in NEW_FAQS:
    if "<summary>%s</summary>" % esc(q) in s:
        continue
    j = s.find("  </div>\n</section>", i)
    assert s[:j].endswith("</details>\n"), repr(s[j-60:j])
    s = s[:j] + '<details class="lp-faq"><summary>%s</summary><p>%s</p></details>\n' % (esc(q), esc(a)) + s[j:]
    changed.append("faq")

ld = re.search(r'<script type="application/ld\+json">(\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?)</script>', s, re.S)
assert ld, "FAQPage"
data = json.loads(ld.group(1))
names = {q["name"] for q in data["mainEntity"]}
new = [(q, a) for q, a in NEW_FAQS if q not in names]
if new:
    for q, a in new:
        data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    s = s.replace(ld.group(1), json.dumps(data, ensure_ascii=False))
    changed.append("faq-schema")

m = re.findall(r'"dateModified":"(\d{4}-\d{2}-\d{2})"', s)
assert len(m) == 1
if m[0] != DATE:
    s = s.replace('"dateModified":"%s"' % m[0], '"dateModified":"%s"' % DATE)
    changed.append("dateModified")
open(F, "w", encoding="utf-8").write(s)

sm = open("sitemap.xml", encoding="utf-8").read()
new_sm, n = re.subn(r'(/' + re.escape(F) + r'</loc><lastmod>)\d{4}-\d{2}-\d{2}', r'\g<1>' + DATE, sm)
assert n == 1
if new_sm != sm:
    open("sitemap.xml", "w", encoding="utf-8").write(new_sm)
    changed.append("sitemap")

ll = open("llms.txt", encoding="utf-8").read()
OLD_L = "- Virtual background for video calls: https://company-card.com/" + F
NEW_L = ("- Virtual background with a QR code, free (your logo, name, title and a QR code to your card in one of eight rooms; "
         "1920×1080 PNG for Zoom, Google Meet and Microsoft Teams; each person makes their own): https://company-card.com/" + F)
if OLD_L in ll:
    open("llms.txt", "w", encoding="utf-8").write(ll.replace(OLD_L, NEW_L))
    changed.append("llms")
print("changed:", ", ".join(changed) or "nothing (already applied)")
