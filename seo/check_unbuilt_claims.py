#!/usr/bin/env python3
"""Guard: the site may only claim features that exist (owner decision 2026-12-08).

Run from the repo root before every commit:
    python3 seo/check_unbuilt_claims.py        (exit 0 = clean)
It fails when any root page, llms.txt, llms-full.txt, the listing copy in
growth/off-site-listing-kit.md or seo/facts.py carries text about file or video attachments,
CRM sync, SSO / SAML / SCIM / audit logs / data residency / SLA / success manager / invoicing,
team analytics, or lead-capture and analytics detail the product does not have, unless that
text is on the allow-list in seo/fix_unbuilt_claims_2026_12_08.py (true statements about other
vendors, buyer advice that names no vendor, our own "we do not have it" lines, and the generic
true wording). It also fails when a page stops matching seo/facts.py byte for byte where it
embeds it. Do not add to the allow-list to make a new CompanyCard claim pass - the product has
to ship the feature first.
"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
rc = subprocess.call([sys.executable, os.path.join(here, "fix_unbuilt_claims_2026_12_08.py"), "--check"])
sys.exit(1 if rc else 0)
