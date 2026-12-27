#!/usr/bin/env python3
"""Comparison tables written as <table class="lp-table"> had no scroll wrapper. Idempotent.

The .lp-table CSS (overflow-x, border, cell padding) is written for a wrapper
div, so on 15 pages the table widened the whole page on a phone (realtors:
425 px on a 375 px screen, measured live 2026-12-27). Markup only: no text
changes, so dateModified and sitemap lastmod are left alone.
"""
import glob
import re

n = 0
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8").read()
    t, k = re.subn(r'<table class="lp-table">(.*?)</table>', r'<div class="lp-table"><table>\1</table></div>', s, flags=re.S)
    if k:
        if not re.search(r"\.lp-table\s*\{[^}]*overflow-x", s):   # electronic-business-card.html
            src = open("digital-business-card-for-realtors.html", encoding="utf-8").read()
            css = "\n".join(re.findall(r"^\s*(\.lp-table[^{]*\{[^}]*\})", src, re.M))
            assert css.count("{") == 6 and "</head>" in t, f
            t = t.replace("</head>", "<style>" + css + "</style>\n</head>", 1)
        open(f, "w", encoding="utf-8").write(t)
        n += k
print("tables wrapped:", n)
