#!/usr/bin/env python3
"""Connect the CompanyCard YouTube channel and its first two videos (2026-12-25). Idempotent.

Why: the channel https://www.youtube.com/@company-card (UCXNOE1vAoJZJ4FRmHyd1SVg) went public on
2026-12-24 with two videos. It is the first social profile of the brand, so it goes into
Organization.sameAs, llms.txt and about.html, and each video goes on the page about its topic with
VideoObject JSON-LD. Titles, dates and durations below were read from the public watch pages today.

GSC 28 days to 12-23 (baseline): vs-paper page 75 impressions @ 22.7; events page 72 @ 30.2
("digital business card at events" 20 @ 37.6, "digital business card at trade show" 18 @ 32.8).

Also fixed on the paper page: "most are discarded within a week" and "billions are printed" had no
source (removed, visible + schema), and views/saves counts are now stated as a Pro feature.
"""
import html
import json
import re

DATE = "2026-12-25"
CH = "https://www.youtube.com/@company-card"
PAPER = "digital-business-card-vs-paper.html"
EVENTS = "digital-business-card-for-events.html"
MARK = "<!-- YOUTUBE-2026-12-25 -->"
CSS = ("<style>.cc-yt{max-width:760px;margin:0 auto}.cc-yt iframe{display:block;width:100%;"
       "aspect-ratio:16/9;border:0;border-radius:16px;background:#0f172a}</style>")


def rd(f):
    return open(f, encoding="utf-8").read()


def wr(f, s):
    open(f, "w", encoding="utf-8").write(s)


def once(s, old, new):
    if new in s:
        return s
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)


def player(vid, title):
    return (f'<div class="cc-yt"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" '
            f'title="{html.escape(title)}" loading="lazy" '
            'referrerpolicy="strict-origin-when-cross-origin" '
            'allow="encrypted-media; picture-in-picture; web-share" allowfullscreen></iframe></div>')


def video_ld(vid, title, desc, up, dur):
    return '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": desc,
        "thumbnailUrl": [f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"],
        "uploadDate": up, "duration": dur, "inLanguage": "en",
        "embedUrl": f"https://www.youtube.com/embed/{vid}",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "publisher": {"@id": "https://company-card.com/#organization"}},
        ensure_ascii=False, separators=(",", ":")) + "</script>\n"


def stamp(s):
    assert len(re.findall(r'"dateModified"', s)) == 1
    return re.sub(r'("dateModified":\s*")\d{4}-\d{2}-\d{2}', r"\g<1>" + DATE, s)


def add_faqs(s, faqs):
    m = re.search(r'<script type="application/ld\+json">(\{"@context":\s*"https://schema.org",\s*"@type":\s*"FAQPage".*?)</script>', s, re.S)
    assert m, "FAQPage not found"
    data = json.loads(m.group(1))
    names = {q["name"] for q in data["mainEntity"]}
    for q, a in faqs:
        if q in names:
            continue
        i = s.rfind("</details>") + len("</details>")
        e = lambda t: t.replace("&", "&amp;")
        s = s[:i] + f'<details class="lp-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' + s[i:]
        data["mainEntity"].append({"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}})
    return s.replace(m.group(1), json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)


# 1. Entity: the channel is the organisation's profile, so Organization only.
s = rd("index.html")
g2 = '"@id": "https://company-card.com/#organization"'
if CH not in s:
    assert s.count(g2) >= 1
    i = s.index('"@type": "Organization", ' + g2)
    j = s.index('"sameAs": [', i) + len('"sameAs": [')
    assert j < s.index("</script>", i)
    s = s[:j] + f'"{CH}", ' + s[j:]
    wr("index.html", s)

s = rd("llms.txt")
s = once(s, "- Chrome Web Store listing: ", f"- YouTube channel (official, short how-to guides): {CH}\n- Chrome Web Store listing: ")
wr("llms.txt", s)

s = rd("about.html")
s = once(s, "If you use CompanyCard and would write an honest review, including the parts that annoy you, we would rather have that than a flattering one.</p>",
         "If you use CompanyCard and would write an honest review, including the parts that annoy you, we would rather have that than a flattering one.</p>"
         f'<p>Short how-to guides are on the <a href="{CH}" target="_blank" rel="noopener">CompanyCard YouTube channel</a>. '
         "The voices in the recordings are AI generated, and the people and companies shown are examples.</p>")
wr("about.html", stamp(s))

# 2. Paper vs digital: the conversation video.
s = rd(PAPER)
T1 = "Digital Business Card vs Paper: What Is in Your Drawer?"
if MARK not in s:
    sec = (MARK + CSS + '<section class="section"><div class="container"><div class="section-head"><h2>Watch: digital business card vs paper in five minutes</h2>'
           '<p style="max-width:640px;margin:10px auto 0;color:var(--slate-500,#64748b)">Two people, one desk drawer full of old paper cards, and an honest look at what each kind does well.</p></div>'
           + player("pilBZZa5ODs", T1) +
           '<div class="lp-prose" style="margin-top:28px;"><p>The short version: a paper card feels official, but the person who takes it has to keep it, find it again and type your details into a phone. '
           "A digital card is a link or a QR code that opens your card in a browser with a Save contact button. A picture of a card, made in a design tool, sits in between: it looks good, "
           "but nobody can tap the phone number on it, and a new number means a new picture for everyone.</p>"
           "<p>The two work well together. Print a simple paper card with your QR code on it, dark on a light background so it scans easily. You still have something to hand over, and the code keeps opening your "
           "current details. The voices in this recording are AI generated.</p></div></div></section>\n\n")
    a = '<section class="section">\n<div class="container">\n<div class="section-head">\n<h2>Where digital pulls ahead</h2>'
    assert s.count(a) == 1
    s = s.replace(a, sec + a)
    s = s.replace("</head>", video_ld("pilBZZa5ODs", T1,
        "Two friends compare paper business cards, a card made as a picture, and a digital business card with a QR code, then cover what to put on the card and three steps before a conference.",
        "2026-12-24T01:24:54-08:00", "PT4M58S") + "</head>", 1)
s = once(s, "<td>Printed, mostly discarded within a week</td>", "<td>Printed again whenever a detail changes</td>")
OLD_A = "Yes. Billions of paper business cards are printed each year and most are discarded within a week. A digital card produces no printing waste and never needs reprinting when your details change, so switching removes a recurring source of paper waste."
NEW_A = "They save paper. A digital card needs no printing and no reprint when your details change, so there is no box of outdated cards to throw away. If you still want something to hand over, print a small run with your QR code on it: the code keeps opening your current details, so the paper stays useful for longer."
assert OLD_A not in s or s.count(OLD_A) == 2, s.count(OLD_A)
s = s.replace(OLD_A, NEW_A)
s = once(s, "A digital card shows views and saves, so you know it landed. Paper gives you no signal at all once it leaves your hand.",
         "On Pro, your card counts its views and contact saves, so you know it is being used. Paper gives you no signal at all once it leaves your hand.")
s = once(s, "<td>See views and saves</td>", "<td>View and save counts, on Pro</td>")
wr(PAPER, stamp(s))

# 3. Events: the conference video and the list as text.
s = rd(EVENTS)
T2 = "What to Bring to a Conference: 5 Things (and What to Do After)"
if MARK not in s:
    sec = (MARK + CSS + '<section class="section" style="background:var(--slate-50);"><div class="container"><div class="section-head"><h2>What to bring to a conference: five things</h2>'
           '<p style="max-width:640px;margin:10px auto 0;color:var(--slate-500,#64748b)">Besides the laptop and the charger. A minute and a half, with the list written out below.</p></div>'
           + player("d0SBdHlJvfQ", T2) +
           '<div class="lp-prose" style="margin-top:28px;"><ol>'
           "<li><b>A power bank.</b> By mid-afternoon it charges your phone, and it starts conversations with everyone who forgot theirs.</li>"
           "<li><b>Comfortable shoes.</b> The stand you want to see is always in the other hall.</li>"
           "<li><b>One sentence about what you do.</b> Simple enough for a stranger to repeat: &ldquo;We plan conferences for two hundred people.&rdquo;</li>"
           "<li><b>A business card you can&rsquo;t leave at home.</b> Keep the QR code of your digital card on your phone. Save it as a picture before you go and test it on someone else&rsquo;s phone. You can also print it on your badge or put it on your last slide.</li>"
           "<li><b>A pen.</b> Somebody will still hand you a paper card. Write on the back where you met and what you promised.</li></ol>"
           "<h3>The same evening: three short messages</h3><p>Say where you met, add one useful thing, and include the link to your card. For example: &ldquo;Hi Samira, we met in the coffee line. Here&rsquo;s the link I promised.&rdquo; "
           "The voice in this recording is AI generated and the names are examples.</p></div></div></section>\n")
    a = '<section class="section"><div class="container lp-prose"><div class="section-head" style="margin-bottom:24px;"><h2>How an exhibitor or event planner'
    assert s.count(a) == 1
    s = s.replace(a, sec + a)
    s = s.replace("</head>", video_ld("d0SBdHlJvfQ", T2,
        "Five things to bring to a conference that help you meet people, including a business card as a QR code on your phone, and the short messages to send the same evening.",
        "2026-12-24T04:18:46-08:00", "PT1M37S") + "</head>", 1)
s = add_faqs(s, [
    ("What should I bring to a conference to network?",
     "A power bank, comfortable shoes, one sentence about what you do that a stranger can repeat, a digital business card as a QR code on your phone, and a pen for writing on the paper cards you are given. Save the QR code as a picture before you go, so it is ready to show."),
    ("What should I write to someone after a conference?",
     "Keep it to two lines and send it the same evening: where you met, one useful thing you promised, and the link to your card. For example: Hi Samira, we met in the coffee line. Here's the link I promised."),
])
wr(EVENTS, stamp(s))

# Same unsourced figure on the hub page.
s = rd("digital-business-card.html")
s = once(s, "<td>Most cards are discarded within a week</td>", "<td>Printed again whenever a detail changes</td>")
wr("digital-business-card.html", stamp(s))

sm = rd("sitemap.xml")
for loc in ["", "about.html", PAPER, EVENTS, "digital-business-card.html"]:
    sm, n = re.subn(r"(<loc>https://company-card\.com/" + re.escape(loc) + r"</loc>\s*<lastmod>)\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
    assert n == 1, (loc, n)
wr("sitemap.xml", sm)
print("ok")
