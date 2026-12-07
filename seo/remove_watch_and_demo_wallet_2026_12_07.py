#!/usr/bin/env python3
"""Remove the Apple Watch tile and the demo Wallet / Watch / lock-screen-widget controls
(owner decision 2026-12-07, follow-up to remove_wallet_claim_2026_12_07.py).

Why: CompanyCard has no watch app, no lock-screen widget and no wallet pass. The homepage
showed an "Apple Watch - Share straight from your wrist" tile, and the mobile screen
(app/mobile.html) had Wallet buttons that only showed a "(demo)" toast plus three
settings switches for features that do not exist.

What it does (idempotent; run from the repo root):
  index.html       drops the Apple Watch tile; Live analytics becomes the wide tile
  assets/home.css  row two of the gallery = Live analytics + CTA, two columns each
  app/mobile.html  drops the Wallet button on My Cards, swaps the Share-grid Wallet button
                   for a real vCard download, drops the Wallet / widget / Watch switches
                   and their unused icons
  app/mobile.css   My Cards actions are three across
  app/sw.js        cache name bumped so installed apps pick the new shell up

`--check` exits 1 if any page or app screen names one of these features again.
"""
import glob, re, sys

CHECK = "--check" in sys.argv
BANNED = re.compile(r"Apple Watch|from your wrist|Lock-screen widget|wallet", re.I)
BANNED_PAGES = re.compile(r"Apple Watch|from your wrist|Lock-screen widget", re.I)

def edit(path, pairs, regex=False):
    s = open(path, encoding="utf-8").read(); out = s
    for old, new in pairs:
        out = re.sub(old, new, out, flags=re.S) if regex else out.replace(old, new)
    if out != s and not CHECK:
        open(path, "w", encoding="utf-8").write(out)
    return out != s

def main():
    stale = []
    if edit("index.html", [
        (r'\s*<!-- Apple Watch -->\s*<a class="gtile reveal" href="features\.html">(?:(?!</a>).)*</a>', ''),
        (r'(<!-- Live analytics -->\s*<a class="gtile) reveal"', r'\1 span2d reveal"'),
    ], regex=True): stale.append("index.html")
    if edit("assets/home.css", [(
        "/* 2026-12-07: the Wallet tile is gone, so the CTA tile closes the second row on the 4-column grid */\n"
        "@media (min-width: 981px) { .gallery .gtile.cta { grid-column: span 2; } }\n",
        "/* 2026-12-07: the Wallet and Apple Watch tiles are gone; row two is Live analytics + CTA, two columns each on desktop */\n"
        "@media (min-width: 981px) { .gallery .gtile.span2d { grid-column: span 2; } }\n"
        "@media (min-width: 621px) { .gallery .gtile.cta { grid-column: span 2; } }\n"),
    ]): stale.append("assets/home.css")
    if edit("app/mobile.html", [
        ("""        '<button class="ha" data-act="wallet"><span class="ic">' + I.wallet + '</span>Wallet</button>' +\n""", ""),
        ("""        else if (a === "wallet") toast("Added to Apple Wallet (demo)");\n""", ""),
        ("""'<button class="sg" data-s="wallet"><span class="ic">' + I.wallet + '</span>Wallet</button>' +""",
         """'<button class="sg" data-s="vcf"><span class="ic">' + I.save + '</span>vCard</button>' +"""),
        ("""else if (s === "wallet") toast("Added to Apple Wallet (demo)");""",
         """else if (s === "vcf") { CC.downloadVcard(card); toast("vCard file downloaded"); }"""),
        ("""tog("wallet", I.wallet, "Add card to Apple Wallet") + tog("widget", I.widget, "Lock-screen widget") + tog("watch", I.watch, "Apple Watch face") + tog("sign", I.sign, "Email signature") +""",
         """tog("sign", I.sign, "Email signature") +"""),
    ]): stale.append("app/mobile.html")
    if edit("app/mobile.html", [(r"\n    (?:wallet|watch|widget): '<svg[^\n]*</svg>',", "")], regex=True):
        if "app/mobile.html" not in stale: stale.append("app/mobile.html")
    if edit("app/mobile.css", [(".hero-actions { display: grid; grid-template-columns: repeat(4, 1fr);",
                                ".hero-actions { display: grid; grid-template-columns: repeat(3, 1fr);")]):
        stale.append("app/mobile.css")
    if edit("app/sw.js", [(r'const CACHE = "companycard-v10";[^\n]*',
        'const CACHE = "companycard-v11"; /* v11 (2026-12-07): mobile.html / mobile.css lost the demo Wallet, Watch and widget controls - purge cache-first copies */')],
        regex=True): stale.append("app/sw.js")

    problems = []
    if CHECK:
        problems += [f + " still carries a control or tile this script removes" for f in stale]
        m = open("app/mobile.html", encoding="utf-8").read()
        for hit in sorted(set(x.group(0) for x in BANNED.finditer(m))):
            problems.append("app/mobile.html mentions " + hit)
        for f in sorted(glob.glob("*.html") + glob.glob("app/*.html")) + ["llms.txt", "llms-full.txt"]:
            for hit in sorted(set(x.group(0) for x in BANNED_PAGES.finditer(open(f, encoding="utf-8").read()))):
                problems.append(f + " mentions " + hit)
    print(("files changed: %d" % len(stale)) if not CHECK else ("watch/widget/demo-wallet problems: %d" % len(problems)))
    for p in problems: print("!! " + p)
    if CHECK and problems: sys.exit(1)

if __name__ == "__main__":
    main()
