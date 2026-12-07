#!/usr/bin/env python3
"""Guard: CompanyCard has no Apple/Google Wallet pass, no Apple Watch app and no lock-screen
widget, so no page or app screen may say it does.

Owner decisions 2026-12-07 (remove the claims). Run from the repo root before every commit:
    python3 seo/check_no_wallet_claim.py        (exit 0 = clean)
It fails when any page, llms.txt, llms-full.txt or seo/facts.py carries wallet text that is
not on the allow-list in seo/remove_wallet_claim_2026_12_07.py (true statements about other
vendors, buyer advice, our own "we do not have it" lines), or when a page or app screen names
an Apple Watch app, a lock-screen widget or a Wallet button again. Do not add to the allow-list
to make a new CompanyCard claim pass - the product has to ship the feature first.
"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
rc = 0
for script in ("remove_wallet_claim_2026_12_07.py", "remove_watch_and_demo_wallet_2026_12_07.py"):
    rc |= subprocess.call([sys.executable, os.path.join(here, script), "--check"])
sys.exit(1 if rc else 0)
