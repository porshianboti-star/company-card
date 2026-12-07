#!/usr/bin/env python3
"""Guard: CompanyCard has no Apple/Google Wallet pass, so no page may say it does.

Owner decision 2026-12-07 (remove the claim). Run from the repo root before every commit:
    python3 seo/check_no_wallet_claim.py        (exit 0 = clean)
It fails when any page, llms.txt, llms-full.txt or seo/facts.py carries wallet text that is
not on the allow-list in seo/remove_wallet_claim_2026_12_07.py (true statements about other
vendors, buyer advice, our own "we do not have it" lines). Do not add to that allow-list to
make a new CompanyCard claim pass - the product has to ship a wallet pass first.
"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.call([sys.executable, os.path.join(here, "remove_wallet_claim_2026_12_07.py"), "--check"]))
