#!/usr/bin/env python3
"""Remove the Apple/Google Wallet pass claim from the whole site (owner decision 2026-12-07).

Why: the site said the free plan includes an Apple and Google Wallet pass. The product has no
wallet pass (card-view.js shares by QR, link and vCard only). Found 2026-10-29, owner chose
"remove" on 2026-12-07 (~/ceo/DECISIONS.md D-131/D-132).

What it does (idempotent; run from the repo root):
  1. structural removals (footer link, feature card, pricing bullets, homepage tile, table rows)
  2. phrase rules for the repeated list forms ("QR code, link or wallet pass" -> "QR code or link")
  3. exact sentence replacements for everything else (same string fixes the visible text and
     its FAQPage JSON-LD twin, so sync_faq_schema.py stays green)
  4. deletes digital-business-card-apple-wallet.html, 301s it to the hub, drops it from the sitemap
  5. seo/facts.py + llms.txt; then run seo/build_llms_full.py yourself

True statements about OTHER vendors' wallet features stay (see ALLOW). `--check` exits 1 if any
other "wallet" text is left - run it before every commit (seo/check_no_wallet_claim.py wraps it).
"""
import re, glob, os, sys

PAGE = "digital-business-card-apple-wallet.html"
CHECK = "--check" in sys.argv
REPORT = "--report" in sys.argv

# ---- 1. structural (regex, DOTALL) -------------------------------------------------------
STRUCT = [
    # footer + "Related:" links to the removed page
    (r'<li><a href="digital-business-card-apple-wallet\.html">[^<]*</a></li>', ''),
    (r'<a href="digital-business-card-apple-wallet\.html">[^<]*</a> &middot; ', ''),
    (r' &middot; <a href="digital-business-card-apple-wallet\.html">[^<]*</a>', ''),
    # features.html card
    (r'\s*<div class="card reveal"><div class="feature-ico"><svg[^>]*>(?:(?!</svg>).)*</svg></div><h3>Wallet pass</h3><p>[^<]*</p></div>', ''),
    # pricing / homepage plan bullets
    (r'\s*<li>(?:<span class="tick">)?<svg[^>]*>(?:(?!</svg>).)*</svg>(?:</span>)? Add to Apple &amp; Google Wallet</li>', ''),
    # homepage showcase tile and the demo chip
    (r'\s*<!-- Wallet -->\s*<a class="gtile reveal" href="features\.html">(?:(?!</a>).)*</a>', ''),
    (r'<span class="save-tag" style="padding:9px 12px;"> Wallet</span>', ''),
    # hub page paragraph
    (r'\s*<p><b>Wallet pass\.</b>(?:(?!</p>).)*</p>', ''),
    # our own plan table row
    (r'\s*<tr><td><b>Apple &amp; Google Wallet pass</b></td><td>✓</td><td>✓</td></tr>', ''),
    # comparison tables: keep the row/column, tell the truth in our cell
    (r'(<tr><td><b>Wallet on free plan</b></td><td>Google and Apple Wallet</td><td>Apple and Google Wallet</td><td>Not published</td><td>)Apple and Google Wallet(</td></tr>)', r'\1No wallet pass\2'),
    (r'(<tr><td><b>CompanyCard</b></td><td>1</td><td>)Apple &amp; Google(</td><td>None</td>)', r'\1No\2'),
    # llms.txt entry of the removed page
    (r'(?m)^- [^\n]*digital-business-card-apple-wallet\.html[^\n]*\n', ''),
]

# ---- 2. phrase rules ---------------------------------------------------------------------
W = r'(?:(?:an? )?(?:Apple(?:/| or | and | &amp; )Google )?[Ww]allet(?: pass(?:es)?)?)'
def conj(m):  # "QR, link or wallet pass" -> "QR or link"
    return f"{m.group(1)} {m.group(2)} {m.group(3)}"
RULES = [
    (r', an Apple and Google Wallet pass,? and unlimited', ', and unlimited'),
    (r', Apple and Google Wallet pass and unlimited', ' and unlimited'),
    (r', Apple and Google Wallet pass, unlimited edits', ', unlimited edits'),
    (r', an Apple or Google Wallet pass and unlimited edits', ' and unlimited edits'),
    (r',? and an Apple or Google Wallet pass(?=[,.])', ''),
    (r', ' + W + r'(?= or email signature)', ''),
    (r', ' + W + r' and email signature', ' and email signature'),
    (r'\b(QR(?: code)?|a QR code|QR code), ((?:a )?(?:sharing |personal |short )?link),? (or|and) ' + W + r'(?! support)',
     lambda m: f"{m.group(1)} {m.group(3)} {m.group(2)}"),
]

# ---- 3. exact replacements: (old, new). Applied after RULES. ------------------------------
EXACT = [
    # site-wide descriptions / metas
    ("by QR code, link, Apple or Google Wallet with no app", "by QR code or link, with no app"),
    ("QR code, sharing link, Apple and Google Wallet pass, email signature and virtual background — no app",
     "QR code, sharing link, email signature and virtual background — no app"),
    ("QR, Wallet, Signatures", "QR, Signatures"),
    ("CRM sync, wallet passes, email signatures", "CRM sync, email signatures"),
    ("QR, link, email signature or wallet.", "QR, link or email signature."),
    ("then share by link, QR or wallet — no app", "then share by link or QR code — no app"),
    ("Branded QR, wallet passes and tracking included.", "Branded QR and tracking included."),
    ('"Apple Wallet and Google Wallet pass", ', ''),
    # comparison-table cells (our column)
    ("QR &amp; link sharing, Apple and Google Wallet — carries", "QR &amp; link sharing — carries"),
    ("1 card, wallet pass, unlimited edits", "1 card, QR and link sharing, unlimited edits"),
    ("$0 — 1 card, wallet pass, small CompanyCard credit", "$0 — 1 card, small CompanyCard credit"),
    ("1 card, QR + link, Apple/Google Wallet, unlimited edits (carries", "1 card, QR + link, unlimited edits (carries"),
    ("1 card, QR + link, Wallet pass; carries a small credit", "1 card, QR + link; carries a small credit"),
    ("Card, QR + link, wallet, unlimited edits", "Card, QR + link, unlimited edits"),
    ("Digital business card, QR/link/wallet, branding, team admin", "Digital business card, QR/link sharing, branding, team admin"),
    ("None — pure QR, link, wallet pass and signature", "None — pure QR, link and signature"),
    ("Software card (QR, link, wallet)", "Software card (QR, link)"),
    ("Scan a code, open a link, show a wallet pass", "Scan a code or open a link"),
    ("Badge or lanyard QR, phone lock screen, Wallet pass", "Badge or lanyard QR, or the card open on your phone"),
    ("<td>Card added to Apple or Google Wallet</td><td>A code on your lock screen instead of a card in a pocket</td>",
     "<td>The card's QR code, shown on your phone</td><td>A code on your screen instead of a card in a pocket</td>"),
    ("QR code on your stand or saved to Apple or Google Wallet", "QR code on your stand or on your phone screen"),
    ("A wallet pass plus an uncapped free plan; consider NFC", "A QR code on your phone and an uncapped free plan; consider NFC"),
    ("CompanyCard's free plan — wallet pass included, no scan cap", "CompanyCard's free plan — no scan cap, unlimited edits"),
    # pricing / features / about / hub
    (" Apple and Google Wallet passes are not on that list — those are included on the free plan.", ""),
    ("with QR and link sharing and an Apple and Google Wallet pass, no credit card required.",
     "with QR and link sharing, no credit card required."),
    ("Yes. You can add your CompanyCard to Apple Wallet and Google Wallet so it's always one tap away on your phone.",
     "No. CompanyCard does not offer an Apple Wallet or Google Wallet pass. You share your card by QR code or link, and you can add the card page to your phone's home screen to keep it one tap away."),
    ("One card, wallet pass included, no credit card.", "One card, no scan cap, no credit card."),
    ("no seat minimum, published flat pricing, and an Apple and Google Wallet pass included at $0.",
     "no seat minimum and published flat pricing."),
    ("QR code, sharing link, Apple and Google Wallet pass and a small CompanyCard credit;",
     "QR code, a sharing link and a small CompanyCard credit;"),
    ("the Apple and Google Wallet pass is on the $0 plan rather than behind a paid tier; there is no seat minimum, so two people can be a team; and every price",
     "there is no seat minimum, so two people can be a team, and every price"),
    # homepage
    ("QR, wallet, email signatures, virtual backgrounds and more — explore", "QR, email signatures, virtual backgrounds and more — explore"),
    ("show your QR code, send your link, add it to Apple or Google Wallet, drop it into", "show your QR code, send your link, drop it into"),
    ("Tap your phone, show a QR, drop a link or add it to your wallet.", "Show a QR, send a link or add it to your email signature."),
    ("QR, link, wallet, signature.", "QR, link, signature."),
    # guides and comparison prose
    ("want an Apple/Google Wallet pass on the free plan, published flat pricing and no team seat minimum",
     "want published flat pricing and no team seat minimum"),
    ("a card that stays free, includes a wallet pass, and won", "a card that stays free and won"),
    ("sharing is pure QR, link, wallet and ", "sharing is pure QR, link and "),
    ("QR + link + wallet options.", "QR and link sharing."),
    ("prioritise offline sharing (wallet pass on the lock screen) and analytics",
     "prioritise a QR code you can show quickly in person and analytics"),
    ("its free plan includes one card with an Apple and Google Wallet pass, QR and link sharing, and unlimited edits",
     "its free plan includes one card with QR and link sharing and unlimited edits"),
    ("but it includes an Apple and Google Wallet pass and unlimited edits.", "but it includes unlimited edits and has no scan cap."),
    ("but includes an Apple and Google Wallet pass and unlimited edits.", "but includes unlimited edits and has no scan cap."),
    ("how a free plan with a wallet pass and unlimited edits gets paid for", "how a free plan with unlimited edits and no scan cap gets paid for"),
    ("Two things, stated plainly. It is one card, where Blinq and HiHello give two each. And free cards carry",
     "Three things, stated plainly. It is one card, where Blinq and HiHello give two each. It has no Apple or Google Wallet pass, which both of them include free. And free cards carry"),
    ("What you get in exchange is an Apple and Google Wallet pass, unlimited edits,", "What you get in exchange is unlimited edits,"),
    ("Our free plan is one card with a wallet pass and no scan cap.", "Our free plan is one card with unlimited edits and no scan cap."),
    ("Nor is a wallet pass on the free plan — Blinq", "And a wallet pass is something both of them have and we do not — Blinq"),
    ("and Apple and Google Wallet — so those are not points of difference, and we won't pretend they are.",
     "and Apple and Google Wallet — so the signature and background are not points of difference, and the wallet pass is one Blinq has that CompanyCard does not."),
    ("CompanyCard covers the same core sharing (QR, link, wallet, no app for the receiver).",
     "CompanyCard covers the same core sharing (QR, link, no app for the receiver)."),
    ("or ours if one card with a wallet pass is enough", "or ours if one card is enough"),
    ("QR code, sharing link, profile and socials, Apple and Google Wallet pass — rather than",
     "QR code, sharing link, profile and socials — rather than"),
    # QR / virtual / electronic / how-to / maker / e-name pages
    ("</a>, wallet passes for offline sharing, and analytics that show", "</a> and analytics that show"),
    ("plus a short link and wallet pass.", "plus a short link."),
    ("along with a short link and an Apple and Google Wallet pass.", "along with a short link."),
    ("<b>On your lock screen and wallet pass.</b> The fastest in-person share — no unlocking, no app hunting. Add your card to Apple Wallet or Google Wallet and it's two seconds from pocket to scanned.",
     "<b>On your phone screen.</b> The fastest in-person share — nothing to carry and nothing to run out of. Keep your card open in the browser, or save a screenshot of the QR code to your photos, and it's a few seconds from pocket to scanned."),
    ("high-res download, wallet pass and live tracking included.", "high-res download and live tracking included."),
    ("</a>, wallet passes, an <a", "</a>, an <a"),
    ("Show your QR code from your lock-screen wallet pass, and their phone does the rest.",
     "Show your QR code from your phone, and their phone does the rest."),
    ("You can also add it to Apple Wallet or Google Wallet for one-tap sharing.",
     "You can also add the card page to your home screen to keep it one tap away."),
    ("Your wallet pass and QR code display offline on your phone; the receiver",
     "A saved image of your QR code displays offline on your phone; the receiver"),
    ("Add your card to Apple or Google Wallet and share with a QR even without signal at the venue.",
     "Save a screenshot of your QR code and you can still show it without signal at the venue; the other person only needs a connection to open it."),
    ("Build your card in CompanyCard's web builder (no app needed), then add it to Apple Wallet. Sharing is one tap or one QR scan from your lock screen.",
     "Build your card in CompanyCard's web builder in Safari or any browser (no app needed). Sharing is one link or one QR scan from your phone."),
    ('your electronic business card, <a href="qr-code-business-card.html">QR code</a> and wallet passes from one profile',
     'your electronic business card and <a href="qr-code-business-card.html">QR code</a> from one profile'),
    ("A wallet pass makes this faster still, because you can bring the code up from a locked screen.",
     "Keep the card open in your phone's browser, or save a screenshot of the QR code to your photos, so the code is ready the moment someone asks."),
    ("Build the card in your browser, then open it on your iPhone and tap Add to Apple Wallet. You can then display your QR code by double-tapping the side button, without unlocking into an app.",
     "Build the card in Safari or any browser on your iPhone — there is no app to install. Open your card to show its QR code, and add the page to your Home Screen from the Share menu to keep it one tap away."),
    ("The process is the same in any mobile browser, and on Android you can tap Add to Google Wallet to keep the pass on your phone for instant access.",
     "The process is the same in any mobile browser. On Android you can add the card page to your home screen from the browser menu to keep it one tap away."),
    ("each a real card you can share by link, QR or wallet.", "each a real card you can share by link or QR code."),
    ("you get a permanent link, a scannable QR code and an Apple Wallet or Google Wallet pass, all on the free plan.",
     "you get a permanent link and a scannable QR code, both on the free plan."),
    ("The 'export' is a live link, QR code and wallet pass.", "The 'export' is a live link and a QR code."),
    ("Or you add the card to Apple Wallet or Google Wallet and pull it up the way you pull up a boarding pass.",
     "Or you put the link in your email signature and it goes out with every message you send."),
    ("Free forever — and a wallet pass so your code opens without unlocking an app.",
     "Free forever — with a QR code and link that stay the same when your details change."),
    # audience pages
    ("every link, QR code and wallet pass that was ever shared shows", "every link and QR code that was ever shared shows"),
    ("links and socials, and an Apple or Google Wallet pass so the code is on your lock screen when a customer asks for your number.",
     "links and socials."),
    ("Add the card to Apple Wallet or Google Wallet as well, which the free plan includes, and the code is on your lock screen when a visitor asks",
     "Keep the card open on your phone as well, and the code is ready when a visitor asks"),
    ("Add the card to Apple or Google Wallet and print the QR code for your fair stand or badge.",
     "Print the QR code for your fair stand or badge."),
    ("and add the card to Apple or Google Wallet so it is one swipe away at the door.",
     "and keep the card open on your phone so the QR code is ready at the door."),
    ("into your email signature, add the card to Apple or Google Wallet, and send the link to",
     "into your email signature and send the link to"),
    ("and add the card to Apple or Google Wallet for the jobs where someone asks in person.",
     "and keep the card open on your phone for the jobs where someone asks in person."),
    ("then add the card to Apple or Google Wallet so the QR code is on the lock screen at the next show.",
     "then keep the card open on your phone so the QR code is ready at the next show."),
    # llms.txt
    ("(Popl does not publish pricing); Apple and Google Wallet included on the free plan.", "(Popl does not publish pricing)."),
    ("never change; works with Apple Wallet and Google Wallet; includes QR code", "never change; includes QR code"),
    ("via QR code, sharing link, Apple/Google Wallet pass, or email signature", "via QR code, sharing link or email signature"),
    ("CompanyCard's free plan includes a Wallet pass but no card scanner — lead capture",
     "CompanyCard's free plan has no Wallet pass (Blinq's and HiHello's free plans include one) and no card scanner — lead capture"),
]

# Sentences that are TRUE and stay. Substring match.
ALLOW = [
    # our own honest "we do not have it" statements
    "CompanyCard does not offer an Apple Wallet or Google Wallet pass",
    "Does it work with Apple Wallet and Google Wallet?",
    "It has no Apple or Google Wallet pass, which both of them include free",
    "a wallet pass is something both of them have and we do not",
    "the wallet pass is one Blinq has that CompanyCard does not",
    "has no Wallet pass (Blinq's and HiHello's free plans include one)",
    # other vendors' features, as verified on their own pricing pages
    "2 cards, email signature, virtual background, Apple &amp; Google Wallet",
    "2 cards, email signature, virtual background, wallet — its paper-card",
    "2 cards, signature, backgrounds, Wallet",
    "with Apple and Google Wallet, an email signature and virtual backgrounds included and card and badge scanning capped",
    "As of November 2026 it gives two cards, an email signature, virtual backgrounds and wallet support",
    "Wave's free tier lists a digital business card",
    "Blinq has a strong free tier",
    "two each, both with signature, background and wallet",
    "Both free plans include a personal email signature, virtual backgrounds, Apple and Google Wallet",
    "Both vendors list a personal email signature and virtual backgrounds on their free plans",
    "Card, email signature, wallet, unlimited contacts, lead capture form",
    "Digital card, Apple &amp; Google Wallet, lead capture form, unlimited sharing",
    "Individuals who want two free cards with signature, background and wallet included",
    "Its free plan is ahead of ours on card count",
    "Personal email signature, virtual backgrounds, Apple &amp; Google",
    "Two free cards, forever, with Google and Apple Wallet",
    "HiHello's Personal plan is free and includes two cards",
    "unlimited sharing, Google and Apple Wallet, personal email signature",
    "and includes two cards, wallet passes for Apple and Google",
    # buyer advice that names no vendor
    "whether a wallet pass is included at $0",
    "whether a wallet pass is included",
    "Is a wallet pass included at $0?",
    "cards, wallet passes, scan caps, branding and seat minimums",
    # the leather kind
    "a few in the wallet for the chamber breakfast",
    "replaces the paper card in your wallet",
]
# Whole table cells / headers that stay. Exact match -> files where they may appear.
ALLOW_EXACT = {
    "Wallet on free plan": {"blinq-alternative.html"},
    "Google and Apple Wallet": {"blinq-alternative.html"},
    "Apple and Google Wallet": {"blinq-alternative.html"},
    "No wallet pass": {"blinq-alternative.html"},
    "Wallet pass on free": {"free-digital-business-card-comparison.html"},
}

def variants(s):
    out = {s}
    out.add(s.replace("'", "&#x27;"))
    out.add(s.replace("&", "&amp;").replace("&amp;amp;", "&amp;"))
    out.add(s.replace('"', '\\"'))
    out.add(s.replace("'", "&#39;"))
    return out

def units(t):
    res = []
    for m in re.finditer(r'wallet', t, re.I):
        a, b = m.start(), m.end()
        while a > 0 and t[a-1] not in '<>"\n' and not (t[a-1] in '.?!' and t[a:a+1] == ' '): a -= 1
        while b < len(t) and t[b] not in '<>"\n' and not (t[b] in '.?!' and (b+1 >= len(t) or t[b+1] in ' <"\\')): b += 1
        res.append(t[a:b+1 if b < len(t) and t[b] in '.?!' else b].strip())
    return res

def allowed(u, f):
    return f in ALLOW_EXACT.get(u, ()) or any(a in u for a in ALLOW)

def fix(t):
    for pat, rep in STRUCT:
        t = re.sub(pat, rep, t, flags=re.S)
    for pat, rep in RULES:
        t = re.sub(pat, rep, t)
    for old, new in EXACT:
        for v in variants(old):
            if v in t:
                nv = new
                if v != old:
                    if "&#x27;" in v and "'" in old: nv = new.replace("'", "&#x27;")
                    elif "&#39;" in v: nv = new.replace("'", "&#39;")
                    elif '\\"' in v: nv = new.replace('"', '\\"')
                    elif "&amp;" in v and "&amp;" not in old: nv = new.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
                t = t.replace(v, nv)
    return t

def main():
    files = sorted(f for f in glob.glob("*.html") if f != PAGE) + ["llms.txt", "app/builder.html"]
    left, changed, stale = {}, 0, []
    for f in files:
        if not os.path.exists(f): continue
        src = open(f, encoding="utf-8").read()
        out = fix(src)
        if out != src:
            if CHECK: stale.append(f); out = src
            elif not REPORT:
                open(f, "w", encoding="utf-8").write(out); changed += 1
        for u in units(out):
            if not allowed(u, f):
                left.setdefault(u, set()).add(f)
    if not CHECK and not REPORT:
        if os.path.exists(PAGE): os.remove(PAGE)
        sm = open("sitemap.xml", encoding="utf-8").read()
        sm2 = re.sub(r'[ \t]*<url>\s*<loc>https://company-card\.com/' + re.escape(PAGE) + r'</loc>.*?</url>\n?', '', sm, flags=re.S)
        if sm2 != sm: open("sitemap.xml", "w", encoding="utf-8").write(sm2)
        rd = open("_redirects", encoding="utf-8").read()
        old = "/digital-business-card-apple-wallet  /digital-business-card-apple-wallet.html  301!"
        new = ("/digital-business-card-apple-wallet  /digital-business-card.html  301!\n"
               "/digital-business-card-apple-wallet.html  /digital-business-card.html  301!")
        if old in rd: open("_redirects", "w", encoding="utf-8").write(rd.replace(old, new))
    problems = []
    if CHECK:
        # the generated twin and the one-voice facts must be clean too
        for f in ("llms-full.txt",):
            if os.path.exists(f):
                for u in units(open(f, encoding="utf-8").read()):
                    if not allowed(u.replace("&", "&amp;"), f) and not allowed(u, f):
                        left.setdefault(u, set()).add(f)
        if re.search(r"wallet", open("seo/facts.py", encoding="utf-8").read(), re.I):
            problems.append("seo/facts.py mentions a wallet pass")
        if os.path.exists(PAGE): problems.append(PAGE + " exists again")
        if PAGE in open("sitemap.xml", encoding="utf-8").read(): problems.append("sitemap.xml lists " + PAGE)
        for f in stale: problems.append(f + " carries a wallet claim this script would rewrite")
    print(f"files changed: {changed}; wallet sentences left outside ALLOW: {len(left)}; other problems: {len(problems)}")
    for u, fs in sorted(left.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f"--[{len(fs)}] {','.join(sorted(fs))[:90]}\n  {u}")
    for p in problems: print("!! " + p)
    if CHECK and (left or problems): sys.exit(1)

if __name__ == "__main__":
    main()
