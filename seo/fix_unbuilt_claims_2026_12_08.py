#!/usr/bin/env python3
"""Align the site's feature claims with the product (owner decision 2026-12-08).

Why: the marketing pages claimed features with no code behind them. The owner decided on
2026-12-08 that the site may only claim what exists. Three features are being built in the same
release (credit removal on Pro, a lead-capture contact form with CSV export, per-card view / save /
lead counts) - their wording is narrowed to exactly what ships. Everything else goes:

  1. file / video attachments            -> "unlimited links" (a link can point anywhere; we host no files)
  2. CRM sync, Salesforce, HubSpot, Zapier -> CSV export of leads only
  3. SSO, SAML, SCIM, audit logs, data residency, SLA, success manager, invoicing -> removed;
     Enterprise stays only as a contact point ("Everything in Business", terms agreed with you)
  4. team analytics                       -> removed
  5. lead capture / analytics overclaims  -> a contact form on the card (name, email, phone, company,
     note; leads listed in the dashboard, CSV export) and counts per card (views, contact saves,
     leads; total and last 30 days). Not: who viewed, taps, per-event/per-source, scan-vs-link,
     real-time, custom forms, notifications, follow-ups, scanners.

What it does (idempotent; run from the repo root):
  STRUCT  regex structural removals / swaps (cards, bullets, table cells, one section)
  RULES   phrase regexes for the repeated list forms
  EXACT   old sentence -> new sentence; the same string fixes the visible text and its JSON-LD twin
          (FAQPage, HowTo, Offer), so seo/sync_faq_schema.py stays green
  ALLOW   true text that stays (see below)
then run seo/sync_faq_schema.py and seo/build_llms_full.py yourself. seo/facts.py is edited by hand
and --check verifies the pages still embed it byte for byte.

  --report  print every sentence that still carries a watched term outside ALLOW (nothing is written)
  --check   exit 1 if any such sentence is left, if this script would still change a file, or if
            seo/facts.py / llms-full.txt disagree with the pages (seo/check_unbuilt_claims.py wraps it)

True statements about OTHER vendors (their CRM integrations, SSO, scanners, analytics) stay - they
are in ALLOW, sentence by sentence. Do not add a CompanyCard claim to ALLOW to make it pass: the
product has to ship the feature first.
"""
import re, glob, os, sys, json

CHECK = "--check" in sys.argv
REPORT = "--report" in sys.argv

SVG = r'<svg[^>]*>(?:(?!</svg>).)*</svg>'

# ---- 1. structural (regex, DOTALL) -------------------------------------------------------
STRUCT = [
    # features.html: the "CRM sync" card
    (r'\s*<div class="card reveal"><div class="feature-ico">' + SVG + r'</div><h3>CRM sync</h3><p>[^<]*</p></div>', ''),
    # pricing.html: Enterprise keeps "Everything in Business" + one honest line, no technical list
    (r'(<li>' + SVG + r') SCIM provisioning &amp; SAML</li>', r'\1 Pricing and terms agreed with you</li>'),
    (r'\s*<li>' + SVG + r' (?:Audit logs &amp; data residency|Dedicated success manager|SLA &amp; invoicing)</li>', ''),
    # index.html: the builder mock offered a "+ File" chip; the card hosts no files
    (r'<span class="save-tag">＋ File</span>', ''),
    # index.html: the team mock showed team-wide totals and a per-person leads board (team analytics)
    (r'<div class="dash-tile"><div class="k gradient-text">12\.4k</div><div class="l">Views</div></div>',
     '<div class="dash-tile"><div class="k gradient-text">24</div><div class="l">Members</div></div>'),
    (r'<div class="dash-tile"><div class="k gradient-text">3\.1k</div><div class="l">Contacts</div></div>',
     '<div class="dash-tile"><div class="k gradient-text">24</div><div class="l">Cards</div></div>'),
    (r'<div class="dash-tile"><div class="k gradient-text">742</div><div class="l">Leads</div></div>',
     '<div class="dash-tile"><div class="k gradient-text">1</div><div class="l">Locked template</div></div>'),
    (r'(<b style="color:var\(--ink\);font-size:\.9rem;">(?:Rachel Kim|Diego Martín)</b><span class="save-tag" style="margin-left:auto;">)\+1[28] leads(</span>)', r'\1Active\2'),
    (r'(<b style="color:var\(--ink\);font-size:\.9rem;">Amara Okafor</b><span class="save-tag" style="margin-left:auto;">)\+9 leads(</span>)', r'\1Invited\2'),
    # business.html: stat tile, three bento cards, the Integrations section, the security list and tags
    (r'<div class="num gradient-text">SSO</div><div class="lbl">On the Business plan</div>',
     '<div class="num gradient-text">CSV</div><div class="lbl">Or Google Workspace team import</div>'),
    (r'<h3>SSO &amp; provisioning</h3>(\s*)<p>SAML/SSO, SCIM and bulk import\. Onboard hundreds in minutes\.</p>',
     r'<h3>Team import</h3>\1<p>Import your team from a CSV file or your Google Workspace directory instead of adding people one by one.</p>'),
    (r'<path d="M3 3v18h18"/><path d="M7 14l3-3 3 3 5-6"/></svg></div>(\s*)<h3>Team-wide analytics</h3>(\s*)<p>Track views, taps, saves and leads by person, team or region\. Export to your BI tools and prove the ROI of every event and meeting\.</p>',
     r'<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg></div>\1<h3>Each employee finishes their own card</h3>\2<p>People add their own name, title, photo and contact details. The company design and shared details stay locked.</p>'),
    (r'<h3>CRM sync</h3>(\s*)<p>Two-way sync with Salesforce, HubSpot, Pipedrive and more\.</p>',
     r'<h3>No seat minimum</h3>\1<p>Priced per user, so a team of two pays for two.</p>'),
    (r'<!-- INTEGRATIONS -->\s*<section class="section" style="background:var\(--slate-50\);">(?:(?!</section>).)*<span class="eyebrow"><span class="dot"></span> Integrations</span>(?:(?!</section>).)*</section>\s*', ''),
    (r'\s*<li><span class="tick">' + SVG + r'</span> SSO on Business; SAML, SCIM provisioning, audit logs and data residency on Enterprise</li>', ''),
    (r'(<span class="save-tag" style="padding:10px;">)Audit logs(</span>)', r'\1Hashed passwords\2'),
    (r'(<span class="save-tag" style="padding:10px;">)SSO / SAML(</span>)', r'\1Access-controlled storage\2'),
    (r'(<span class="save-tag" style="padding:10px;">)SCIM(</span>)', r'\1Account deletion\2'),
    # index.html: homepage showcase tile
    (r'<!-- Live analytics -->', '<!-- Card analytics -->'),
    (r'<b>Live Analytics</b><p>See who viewed and saved your card</p>',
     '<b>Card Analytics</b><p>See how many times your card was viewed and saved</p>'),
    # qr-code-business-card.html: our column of the static-vs-dynamic table
    (r'(<td><b>Scan analytics</b></td><td>None</td><td>)Views and saves tracked(</td>)',
     r'\1View and save counts for the card, on Pro; scans are not counted separately\2'),
    (r'(<td><b>Lead capture</b></td><td>No</td><td>)Yes — their details flow back to you(</td>)',
     r'\1Yes, on Pro — a contact form on the card\2'),
    # best-digital-business-card.html: "How CompanyCard answers it"
    (r'(Views, saves and lead capture visible to you\?</td><td>)Yes, per card and per team(</td>)', r'\1Yes, per card, on Pro\2'),
    # digital-business-cards-for-teams.html: the Enterprise row of the team-size table
    (r'(<td[^>]*><b>)Large teams with IT requirements(</b></td>)', r'\1Large teams\2'),
]

# ---- 2. phrase rules ---------------------------------------------------------------------
RULES = [
    (r'\b([Uu])nlimited links and files\b', r'\1nlimited links'),
    (r'Unlimited links &amp; files', 'Unlimited links'),
    (r'adds central admin, brand and template lock and CRM sync\.', 'adds central admin and brand and template lock.'),
    (r'for admin controls, brand lock, CRM sync and SSO', 'for admin controls and brand lock'),
]

# ---- 3. exact replacements: (old, new). Applied after RULES, so "old" is the text RULES leave. ----
BIZ = ("Everything in Pro, plus central admin dashboard, brand and template lock, "
       "team import from CSV or Google Workspace, and priority support.")
ENT = "Everything in Business. Pricing and terms agreed with you."
EXACT = [
    # --- pricing.html: plan cards, facts table, Offer JSON-LD, FAQ
    ("CRM sync &amp; team analytics</li>", "Team import from CSV or Google Workspace</li>"),
    ("SSO &amp; priority support</li>", "Priority support</li>"),
    ("For large orgs with advanced needs.", "For large organisations."),
    ("Everything in Pro, plus central admin dashboard, brand and template lock, CRM sync and team analytics, SSO and priority support.", BIZ),
    ("Everything in Pro, plus central admin dashboard, brand and template lock, CRM sync and team analytics, and SSO.", BIZ),
    ("Everything in Business, plus SCIM provisioning and SAML, audit logs and data residency, a dedicated success manager, SLA and invoicing.", ENT),
    ("Absolutely. Business and Enterprise plans support bulk import and SSO so you can onboard hundreds of people in minutes.",
     "Yes. On the Business plan an admin imports the team from a CSV file or a Google Workspace directory, so nobody has to be added one by one."),
    ("Export every captured contact to CSV or your CRM at any time.", "Export every captured contact to CSV at any time."),
    ("Team plans add a central admin dashboard, brand and template lock, CRM sync, team analytics and SSO.",
     "Team plans add a central admin dashboard, brand and template lock, team import from CSV or Google Workspace, and priority support."),
    ("CompanyCard for Teams bills per employee and adds shared branding, roles and analytics across the whole company.",
     "CompanyCard for Teams bills per employee and adds a central admin dashboard and locked, shared branding across the whole company."),
    # --- features.html
    ("lead capture, CRM sync, email signatures and analytics.", "lead capture, email signatures and analytics."),
    ("Collect details back from people you meet, saved automatically.",
     "A contact form on your card: people you meet send their details back to your dashboard."),
    ("Views, taps, saves and leads — see what's working.", "Views, saves and leads — see what's working."),
    ("Unlimited links, socials, files &amp; videos", "Unlimited links &amp; socials"),
    ("Every card has built-in lead capture, so the people you meet can send their details back to you. Contacts flow into your CRM and the analytics show you what's working.",
     "On Pro, your card has a built-in contact form, so the people you meet can send their details back to you. Leads land in your dashboard, and the view, save and lead counts show you what's working."),
    ("Customisable lead-capture forms", "A contact form on your card"),
    ("Real-time view, tap &amp; save analytics", "View, save and lead counts per card"),
    ("Export anywhere — CRM, CSV or Zapier", "Export your leads to CSV"),
    ("Yes. Live analytics show views and saves over time, so you know which events, links and placements actually generate contacts.",
     "You see how many, not who. On Pro, card analytics count how many times your card was viewed and how many times your contact was saved — in total and over the last 30 days — plus the number of leads. They do not show the names of the people who viewed it."),
    # --- index.html
    ("Unlimited links, files, socials &amp; video", "Unlimited links &amp; socials"),
    ("Unlimited links, socials and files", "Unlimited links and socials"),
    ("Capture contacts back, sync to your CRM and follow up while top of mind.",
     "Capture contacts back with a form on your card and follow up while top of mind."),
    ("Roll out branded digital cards across the whole company, manage them from one dashboard and see the relationships your team is building.",
     "Roll out branded digital cards across the whole company and manage them from one dashboard."),
    ("Bulk-create cards &amp; SSO provisioning", "Team import from CSV or Google Workspace"),
    ("CRM sync: Salesforce, HubSpot &amp; more", "Priced per user, with no seat minimum"),
    ("gives every employee a branded, centrally managed card with shared analytics.", "gives every employee a branded, centrally managed card."),
    ("works contactlessly by QR or link, and tells you who viewed and saved your details.",
     "works contactlessly by QR or link, and on Pro shows you how many times it was viewed and saved."),
    # --- business.html
    ("Central admin, brand lock, SSO, CRM sync and analytics, with no seat minimum.",
     "Central admin, brand lock and team import from CSV or Google Workspace, with no seat minimum."),
    ("Deploy branded digital business cards across your whole organisation, manage them from one dashboard, and turn every conversation your team has into clean, trackable pipeline.",
     "Deploy branded digital business cards across your whole organisation and manage them from one dashboard."),
    ("See how CompanyCard for Teams rolls out across your company in minutes — import your directory and provision everyone in a few clicks.",
     "See how CompanyCard for Teams rolls out across your company — import your team from a CSV file or your Google Workspace directory."),
    ("Yes. Team plans show views and saves across employees, so you can see how your team's networking translates into captured contacts.",
     "No. CompanyCard has no team-wide analytics. On Pro, the owner of a card sees view, save and lead counts for that card; they are not combined into a report across employees."),
    # --- about.html
    ("adds central admin, brand and template lock, CRM sync, team analytics and SSO, with no seat minimum.",
     "adds central admin, brand and template lock and team import from CSV or Google Workspace, with no seat minimum."),
    ("adds admin controls, brand lock, CRM sync and SSO.", "adds admin controls, brand lock and team import from CSV or Google Workspace."),
    # --- audience pages
    ("brand and template lock so the firm design stays the same on every card, CRM sync and team analytics, with SSO and priority support.",
     "brand and template lock so the firm design stays the same on every card, and priority support."),
    ("It adds a central admin dashboard, brand and template lock so every recruiter's card shows the same agency name and logo, and CRM sync.",
     "It adds a central admin dashboard and brand and template lock, so every recruiter's card shows the same agency name and logo."),
    ("and includes a central admin dashboard, brand and template lock and team analytics. The custom-priced Enterprise plan is only for needs such as SCIM provisioning, SAML, audit logs or data residency.",
     "and includes a central admin dashboard and brand and template lock. The custom-priced Enterprise plan has the same features, with pricing and terms agreed with you."),
    ("(central admin dashboard, brand and template lock, team analytics)", "(central admin dashboard, brand and template lock)"),
    ("so you can see how often the card an accountant forwarded was actually opened.", "so you can see how often your card was actually opened."),
    ("so you can see whether the link you gave a referral partner is being opened.", "so you can see how often your card is being opened."),
    ("so you can see whether the link you gave a referrer is being opened.", "so you can see how often your card is being opened."),
    ("so a PDF lookbook can sit on the card too.", "so a link to a PDF lookbook can sit on the card too."),
    ("so a PDF lookbook or a project sheet can sit on the card as well.", "so a link to a PDF lookbook or a project sheet can sit on the card as well."),
    ("so a before-and-after sheet can sit on the card itself.", "so a link to a before-and-after sheet can sit on the card itself."),
    # --- digital-business-cards-for-teams.html
    ("The central admin dashboard, team analytics, CRM sync and SSO are part of Business, so cards for many employees are managed in one place.",
     "The central admin dashboard and team import from CSV or Google Workspace are part of Business, so cards for many employees are managed in one place."),
    ("Adds SCIM provisioning and SAML, audit logs, data residency, a dedicated success manager, an SLA and invoicing.",
     "Everything in Business, with pricing and terms agreed with you."),
    ("and Enterprise, for large teams that need SCIM, SAML or invoicing, is priced on request.", "and Enterprise, for large teams, is priced on request."),
    # --- digital-business-card-for-sales-teams.html
    ("On Pro the card carries files and unlimited links, so the brochure travels with the card instead of in a bag.",
     "On Pro the card carries unlimited links, so the brochure travels with the card as a link instead of in a bag."),
    ("a central admin dashboard, brand and template lock, CRM sync with CSV and Zapier export, team analytics, SSO and priority support.",
     "a central admin dashboard, brand and template lock, team import from CSV or Google Workspace, and priority support."),
    ("Larger organisations that need SCIM and SAML provisioning, audit logs, data residency or an SLA have an Enterprise plan.",
     "Larger organisations can agree pricing and terms with us on an Enterprise plan."),
    ("Add one link to what you sell, and on Pro attach the product sheet or demo video as a file so it travels with the card.",
     "Add one link to what you sell, and on Pro add more links — to the product sheet or a demo video — so they travel with the card."),
    ("the admin sets the locked template and brand once, each rep gets a card on it, and captured leads sync to the CRM.",
     "the admin sets the locked template and brand once, and each rep gets a card on it."),
    ("On the Business plan, yes. CRM sync is part of the plan, and captured contacts can also be exported as CSV or through Zapier. Team analytics show how each card is performing. Pro includes lead capture with view-and-save analytics but not CRM sync.",
     "Not automatically. CompanyCard does not sync with a CRM. On Pro, captured leads are listed in your dashboard and can be exported to CSV."),
    # lead capture and counts belong to the card owner's own Pro account; cards an admin creates for a team have no lead inbox
    ("and on Pro and Business the prospect can send their own details back from the same card.",
     "and on Pro the prospect can send their own details back from the same card."),
    ("Business is everything in Pro for every rep, plus the things a sales manager needs:",
     "Business adds the things a sales manager needs:"),
    ("Yes, on Pro or Business. Lead capture lets the person who scans the card send their own name and contact details back,",
     "Yes, on Pro. Lead capture lets the person who scans the card send their own name and contact details back,"),
    ("prospect saves the rep in one tap, lead capture on Pro and Business, brand and template lock",
     "prospect saves the rep in one tap, lead capture on Pro, brand and template lock"),
    # --- digital-business-card.html
    ("See when your card is viewed and saved, capture leads back, and sync new contacts to your CRM.",
     "See how many times your card is viewed and saved, and capture leads back with a contact form."),
    ("and lead capture sends their details straight back to your pipeline instead of a pocketful of paper.",
     "and lead capture sends their details straight back to your dashboard instead of a pocketful of paper."),
    ("and can see afterwards which conversations actually looked them up.", "and can see afterwards how many times their card was viewed."),
    # --- other guides
    ("is saved with one tap, and lets you see who viewed it.", "is saved with one tap, and can show you how many times it was viewed."),
    ("Send it anywhere and see when it's viewed and saved.", "Send it anywhere and, on Pro, see how many times it's viewed and saved."),
    ("or to see who opened your card, that is Pro.", "or to see how many times your card was opened, that is Pro."),
    ("share it anywhere, update it anytime, track every view. No app required.", "share it anywhere, update it anytime. No app required."),
    ("Add your photo, company video, booking calendar, social profiles and payment links",
     "Add your photo, a link to your company video, booking calendar, social profiles and payment links"),
    ("you can add a booking calendar, video, payment links and social profiles", "you can add a booking calendar, a video link, payment links and social profiles"),
    ("a booking link, a portfolio, a company video, or a payment link.", "a booking link, a portfolio, a link to a company video, or a payment link."),
    ("When you want one locked brand template, central administration and analytics across everyone, that's the team plan.",
     "When you want one locked brand template and central administration for everyone, that's the team plan."),
    ("Capture contacts and see views, taps and saves in real time.", "Capture contacts and see how many times your card was viewed and saved."),
    ("and you can export the contacts you capture, so you are never locked to us by your own data.",
     "and on Pro you can export the leads you capture to CSV, so you are never locked to us by your own data."),
    # --- qr-code-business-card.html
    ("Branded QR and tracking included.", "Branded QR and view counts on Pro."),
    ("and analytics that show you when and how often your code is scanned.", "and, on Pro, analytics that show you how many times your card was viewed."),
    ("Yes. Because your QR opens your live card, CompanyCard shows you views and saves — so you know which events and placements actually generate contacts.",
     "Not scans specifically. On Pro, CompanyCard shows how many times your card was viewed and how many times your contact was saved, in total and over the last 30 days. It does not separate QR scans from link opens, or show which event or placement a view came from."),
    ("Generate your QR code business card free — high-res download and live tracking included.",
     "Generate your QR code business card free — high-res download included, and view counts on Pro."),
    # --- llms.txt
    ("CompanyCard also provides team/branded cards, live view-and-save analytics, and a branded virtual background for video calls.",
     "CompanyCard also provides team/branded cards, card analytics that count views and saves, and a branded virtual background for video calls."),
    ("team plans add branding, admin controls and analytics.", "team plans add locked branding and admin controls."),
    ("unlimited links, custom branding and themes, lead capture and analytics, removes the CompanyCard credit.",
     "unlimited links, custom branding and themes, lead capture (a contact form on the card; leads are listed in the dashboard and export to CSV) and card analytics (view, save and lead counts per card), removes the CompanyCard credit."),
    ("central admin dashboard, brand and template lock, CRM sync and team analytics, SSO. No seat minimum.",
     "everything in Pro, plus central admin dashboard, brand and template lock, team import from CSV or Google Workspace, priority support. No seat minimum."),
    ("- Enterprise — custom: SCIM/SAML, audit logs, data residency, SLA.", "- Enterprise — custom: everything in Business, with pricing and terms agreed with you."),
    ("brand and template lock, CRM sync and no seat minimum on Business)", "brand and template lock and no seat minimum on Business)"),
    ("saved to a client's phone without typing, PDF lookbook on Pro, stays current", "saved to a client's phone without typing, unlimited links on Pro, stays current"),
    # --- growth/off-site-listing-kit.md
    ("adds a central admin dashboard, brand and template lock, CRM sync, team analytics and SSO — with no minimum number of seats",
     "adds a central admin dashboard, brand and template lock, and team import from CSV or Google Workspace — with no minimum number of seats"),
]

# ---- 4. what is watched -------------------------------------------------------------------
WATCH = {
    "files": r"(?<!vCard )(?<!VCF )(?<!vcf )(?<!contact )(?<!print )(?<!CSV )(?<!-)\b[Ff]iles?\b(?![-.]\w)|[Aa]ttach(?:ed|ment|ments|es|ing)?\b"
             r"|\b[Vv]ideos?\b(?![- ](?:[Cc]alls?|background|meeting|interview|tile|settings))|\bPDFs?\b",
    "crm": r"\bCRMs?\b|Salesforce|HubSpot|Zapier|Pipedrive|Marketo|BI tools|\b[Ss]ync(?:s|ed|ing)?\b|[Ii]ntegrat\w+|\bOkta\b|[Ww]ebhooks?|\bAPI\b",
    "enterprise": r"\bSSO\b|\bSAML\b|\bSCIM\b|[Aa]udit logs?|[Dd]ata residency|\bSLAs?\b|[Ss]uccess manager|\b[Ii]nvoicing\b|[Pp]rovision\w*|\bEnterprise\b|[Oo]nboard hundreds|hundreds of people",
    "team-analytics": r"[Tt]eam[- ]wide|[Tt]eam analytics|[Ss]hared analytics|analytics across|\bper team\b|\bROI\b|relationships your team",
    "leads-analytics": r"[Ll]ead[- ](?:capture|gen|sync|form|list|scor)\w*|\b[Ll]eads\b|\bnew lead\b|[Cc]aptur\w+|[Aa]nalytics|[Rr]eal[- ]time|[Tt]rack\w*"
                       r"|[Vv]iews?, taps?\b|\b[Tt]aps? (?:and|&amp;|&) saves?\b"
                       r"|\b[Ww]ho (?:viewed|opened)\b|\b(?:see|know|tells? you|shows? you) who (?:viewed|opened|saved|scanned|looked|has)\b|which (?:events?|conversations|links|placements?)\b"
                       r"|[Ff]ollow[- ]?ups?\b|[Nn]otif\w+|[Cc]ustomi[sz]able|[Cc]ustom (?:fields?|forms?)\b|[Ss]canners?\b|[Bb]adge scan\w*"
                       r"|[Hh]igh-res\w*|[Ee]xport\w*|[Pp]ipeline|[Ss]aved automatically|[Ee]nrich\w*|how often your code"
                       r"|when (?:it's|it&#x27;s|it is|your card is|your card was) (?:viewed|saved|opened|scanned)|flows? (?:back to you|into your)",
}
WATCH_ALL = re.compile("|".join(f"(?P<g{i}>{p})" for i, p in enumerate(WATCH.values())))
GROUPS = list(WATCH)
# a page that is about contact files and their exports itself (the .vcf opener) is not scanned for those words
SKIP_GROUP = {"open-vcf-file.html": {"files"}}
# only the listing copy of the off-site kit is public text; the rest is the owner's working log
SLICE = {"growth/off-site-listing-kit.md": ("## Canonical description", "## 1. G2")}

# ---- 5. ALLOW ------------------------------------------------------------------------------
# 5a. True wording about CompanyCard, or neutral wording. A watched term passes only when it sits
#     INSIDE one of these phrases, so a false claim elsewhere in the same sentence is still reported.
ALLOW_PHRASE = [
    # lead capture = a contact form on the card, on Pro (and so on Business)
    "lead capture and analytics", "Lead capture and analytics", "Lead capture &amp; analytics", "Lead capture + analytics",
    "Lead capture, analytics, custom branding and unlimited links are part of Pro",
    "lead capture with view-and-save analytics", "lead capture with analytics", "lead capture, analytics and custom branding",
    "lead capture, email signatures and analytics", "lead capture and the credit removed",
    "and lead capture, is what the $4.99 per month Pro plan is for",
    "lead capture is a Pro feature", "lead capture on Pro", "Lead capture is on Pro", "that is lead capture, part of Pro",
    "lead capture lets", "Lead capture lets", "lead capture, so", "lead capture so a prospect can leave their name and email from your card",
    "lead capture for open-house sign-ins and analytics", "lead capture for open-house sign-ins", "Switch on lead capture", "Lead capture switched on", "with lead capture enabled",
    "through lead capture", "you use lead capture", "has no lead capture", "gate lead capture behind Pro", "lead capture forms",
    "lead capture sends their details straight back to your dashboard",
    "lead capture (a contact form on the card; leads are listed in the dashboard and export to CSV)",
    "captures leads", "capture leads back with a contact form", "captures the prospect's details back",
    "captured leads are listed in your dashboard and can be exported to CSV",
    "Export every captured contact to CSV at any time", "export the leads you capture to CSV", "Export your leads to CSV",
    "Capture contacts back with a form on your card", "Capture contacts and see how many times your card was viewed and saved",
    "capture the other person's details back", "Can a rep capture leads at a trade show", "Can captured leads go into our CRM?",
    "sharing, capturing, branding and measuring", "a contact form that collects leads, view, save and lead counts",
    "Leads land in your dashboard", "plus the number of leads", "views, contact saves and leads", "Views, saves and leads",
    "views, saves and new leads", "+1 new lead",
    # analytics = counts per card, on Pro
    "view-and-save analytics", "view/save analytics", "analytics on views and saves", "analytics shows how often it was opened",
    "card analytics count how many times your card was viewed", "card analytics that count views and saves",
    "card analytics (view, save and lead counts per card)", "analytics that show you how many times your card was viewed",
    "shows analytics", "Pro also adds analytics", "and analytics, and removes the credit", "branding, analytics and team features",
    "custom branding and analytics", "brand locking, admin controls and analytics", "central administration and analytics",
    "virtual backgrounds, analytics, and role separation", "cost, updates, analytics and sustainability",
    "cost, updates, tracking, sustainability and etiquette", "cost, updates, tracking and sustainability compared",
    "Share and track.", "Can I track how many people scanned my QR code?", "Can I see who viewed and saved my card?",
    "which event or placement a view came from", "the names of the people who viewed it",
    # what we say we do NOT have
    "does not sync with a CRM", "not a substitute for a CRM", "CompanyCard has no team-wide analytics",
    "they are not combined into a report across employees",
    "we do not record who opened the card", "Can we see analytics across the team?",
    "no scanner", "No scanner on free", "no card scanner", "not a badge scanner", "no scanner app needed",
    # Enterprise: a contact point only
    "Enterprise is custom", "Enterprise custom", "Enterprise — custom: everything in Business, with pricing and terms agreed with you",
    "Enterprise for large teams", "Enterprise, for large teams, is priced on request", "Enterprise, custom pricing",
    "on an Enterprise plan", "Team or Enterprise pricing", "Team / Enterprise pricing", "Business and Enterprise start with a conversation",
    "The custom-priced Enterprise plan has the same features, with pricing and terms agreed with you",
    "Enterprise: Custom billed monthly; Custom billed yearly; seats: Custom",   # the plan line of llms-full.txt
    # links can point anywhere; the card hosts no files
    "a one-page PDF", "a link to a PDF lookbook", "a demo video", "demo video", "a link to your company video",
    "a link to a company video", "a video link", "static image or PDF", "a PDF buried in an old thread", "PDF one-pager",
    # the high-resolution QR download ships in this release
    "High-resolution QR generated instantly", "A high-resolution QR code is generated instantly", "high-res download included",
    # the card has a "Custom link" field type (app/product.js)
    "in a custom field", "or a custom field",
    # ordinary words
    "follow up while top of mind", "Booking a follow-up", "for the follow-up", "Follow-up email", "follow-up emails",
    "follow up with people", "warm follow-up", "want to follow up", "cut the follow-up gap",
    "becomes pipeline", "Turn conversations into pipeline", "if you track referrals", "tight tracking",
    "costs you leads", "leads with", "collect leads at events",
    "export of your data", "export or delete your personal data", "exports a standards-compliant vCard",
    "The 'export' is a live link and a QR code", "locked exports", "Can I export my contacts and keep my link?",
    "export the contacts you capture", "can I take my captured contacts with me",
    "exports from", "address-book export", "The export puts each contact", "decode old vCard 2.1 exports", "Outlook versions exported",
    "account, team-management, analytics, email-signature", "used to provide analytics", "Usage &amp; analytics",
    "by video or both", "(video)", "the landlord's file", "File →", "hosted (not attached)", "Attached images trigger",
    "don't attach it", "this message has an attachment", "attach the vCard", "attached to emails",
    "attached to your email signature", "comes attached to a full digital business card", "Attach it to the business name",
    "it files your name", "(.vcf) files attached to emails", "(.vcf) file", "that file encoded", "standard file format", ".vcf contact files",
    "Team-wide managed signatures",
]
# 5b. Sentences that were read whole and stay: true statements about OTHER vendors (as verified on
#     their own pages by the comparison scripts), our own "they are ahead of us here" lines, and
#     buyer advice that names no vendor. Substring match on the sentence.
ALLOW = [
    # Popl
    "Popl's plan card lists unlimited events and conferences", "The plan card sells unlimited events, a universal badge scanner",
    "The product: unlimited events, universal badge scanner", "its pricing page sells unlimited events and conferences",
    "For a team whose job is capturing leads at trade shows and conferences, Popl", "what decides your quarter is how fast a scanned badge",
    "the thing that decides your quarter is how fast a scanned badge", "Pick Popl if your work is capturing leads at trade shows",
    "Event lead capture and badge scanning at conferences", "If badge scanning at conferences is the job, that is Popl's home ground",
    "If you need event lead capture with badge scanning and CRM enrichment", "If you run event booths and need badge scanning wired into your CRM",
    "If your job is running trade-show booths", "Its headline products are event lead capture", "Event lead capture and GTM",
    "Popl has moved upmarket", "Popl now positions itself as an AI event lead-capture platform",
    "describes itself as the market leader in event lead capture", "its headline products are event lead capture, badge scanning",
    "it presents itself as an AI platform for in-person event lead capture", "Popl is different: it leads with AI event lead capture",
    "Popl if you're a team focused on event lead capture", "Event and lead-capture teams comfortable with demo-quoted pricing",
    "sells itself as an AI platform for in-person event lead capture", "it loses to Popl on event lead capture outright",
    "The dollar figures on the page belong to customer case studies",
    # HiHello and Blinq
    "card and badge scanning capped at five a month", "Business includes event lead capture and 50 paper-card or badge scans",
    "HiHello's Business plan lists event lead capture too", "HiHello Professional: $8 a month billed monthly",
    "4 cards and 50 paper-card or badge scans per user a month, pooled across the team; email signatures deployed",
    "On CRM sync it is close, on paper", "Blinq's Business tier advertises native integrations",
    "Team cards and admin platform, admin-controlled email signatures, event lead capture with badge scanning",
    "20 scans/mo (unlimited add-on), contact enrichment, card analytics", "Advanced AI contact enrichment (adds phone numbers)",
    "Blinq is the better choice if you scan a lot of paper cards and badges", "Blinq publishes no monthly cap for the universal contact scanner",
    "Blinq's free plan is the other way round", "Blinq's gives 2 cards with unlimited sharing and lists a universal contact scanner",
    "with 4 cards and 50 paper-card and badge scans per user a month", "Collect: Blinq's free scanner has no published cap",
    "HiHello's free plan gives 2 cards, the same as Blinq's, but caps its paper-card scanner",
    "HiHello's Personal plan is free forever with 2 cards, 1 user and 5 paper-card and badge scans",
    "HiHello's free plan caps you at five card and badge scans a month", "caps its paper-card and badge scanner",
    "cap its paper-card and badge scanner", "If you collect other people's cards, Blinq publishes no limit on that scanner",
    "No monthly scan count published; the free plan lists a", "Pro, also for one person, is $22.49 a month",
    "That limit is on HiHello's scanner", "HiHello meters the thing you do with other people's cards",
    "Enterprise is custom pricing for 100+ users", "SOC 2 Type II &amp; GDPR, enforced SSO", "SAML/SCIM, SOC 2, verified cards",
    "A team of two, three or four cannot buy the team tier on either product", "Below that you are on a single-user plan each",
    "A card for individuals, with lead capture and CRM sync for teams", "Blinq's free plan also lists a universal contact scanner",
    "Its free plan already lists a universal contact scanner", "What it has against this pair is checkable",
    "Yes — Free, Premium $9.99/mo ($7.33 annual)", "HiHello is well known for digital cards plus a business-card scanner",
    "the free plan caps HiHello's paper-card and badge scanner", "Two free cards; scanner capped at 5 paper cards or badges/mo",
    "its paper-card &amp; badge scanner is capped at 5 scans per month", "5 paper-card &amp; badge scans / month (its scanner",
    "What HiHello does cap on its free tier", "the free tier caps HiHello's paper-card and badge scanner",
    "Card &amp; badge scanner on free", "Its paper-card and badge scanner — the feature that saves",
    "The free plan caps HiHello's paper-card and badge scanner", "Blinq also sells a Pro tier for one person",
    "its paper-card and badge scanner is capped at 5 scans a month", "its free plan caps HiHello's paper-card and badge scanner",
    "Blinq publishes no cap on the universal contact scanner its free plan lists",
    "(HiHello's free tier includes its scanner, capped at 5 paper-card and badge scans per month",
    "Uniqode's Business+ and the Enterprise tiers at Blinq, HiHello and Wave Connect",
    # V1CE, Mobilo, Wave Connect, Linq
    "hardware-and-CRM subscription", "Do you actually use the CRM half?", "If you need the CRM and the physical card",
    "card + CRM in one bill", "if it replaces a CRM you already pay for", "bundled hardware and CRM subscription",
    "Client Capture OS", "a full client capture system", "a CRM with follow-ups, booking and payments", "NFC card + CRM",
    "a full client-capture CRM", "pitches lead capture that pushes contacts straight to your CRM",
    "A single user wanting lead capture free", "Wave Connect's free plan includes a lead capture form",
    "Wave's free tier lists a digital business card", "Card, email signature, wallet, unlimited contacts, lead capture form",
    "If you are a single user who wants lead capture on a free plan", "Their free tier includes a lead capture form; ours doesn't",
    "Wave's free plan lists a lead capture form", "Digital card, Apple &amp; Google Wallet, lead capture form, unlimited sharing",
    "Small teams that want lead capture on the free plan",
    # other tools on the small-business toolkit page
    "HubSpot's Starter tier lists at $20/month per seat", "Scheduling, plus a simple CRM", "That is a real working CRM at $0",
    "pair it with HubSpot's free CRM", "an occasional-use business should export copies", "bills and invoicing, payroll",
    "scheduling, invoicing, boards, passwords, design", "scheduling meetings, invoicing, project tracking",
    "covers invoicing and basic accounting",
    # buyer advice that names no vendor
    "Sales team of 5–50: lead capture, CRM-bound contacts and brand-locked templates",
    "analytics that tell you which events produced saved contacts, not just scans",
    "Views, saves and lead capture visible to you?",
]
# 5c. Whole cells / labels that stay. Exact match -> files (None = anywhere).
ALLOW_EXACT = {
    "Analytics": None, "Card Analytics": {"index.html"}, "Lead capture": None, "Leads": None,
    "Scan analytics": {"qr-code-business-card.html"}, "Capture &amp; measure": {"features.html"},
    "Enterprise": {"pricing.html", "hihello-vs-blinq.html"},
    "CRM": {"small-business-toolkit-2027.html"}, "HubSpot CRM": {"small-business-toolkit-2027.html"},
    "Invoicing": {"small-business-toolkit-2027.html"}, "Invoicing & accounting": {"small-business-toolkit-2027.html"},
    "Invoicing &amp; accounting": {"small-business-toolkit-2027.html"}, "Invoicing and accounting": {"small-business-toolkit-2027.html"},
}

FILES_EXTRA = ["llms.txt", "growth/off-site-listing-kit.md"]


def variants(s):
    out = [s]
    for v in (s.replace("'", "&#x27;"), s.replace("'", "&#39;"), s.replace("’", "&#x27;"),
              s.replace("&", "&amp;").replace("&amp;amp;", "&amp;"), s.replace("&amp;", "&"),
              s.replace('"', '\\"'), s.replace("—", "&mdash;"),
              s.encode("ascii", "backslashreplace").decode("ascii").replace("\\x", "\\u00")):
        if v not in out: out.append(v)
    return out


def carry(old, v, new):
    """Give `new` the same encoding the matched variant `v` of `old` has."""
    if v == old: return new
    if v == old.replace("'", "&#x27;"): return new.replace("'", "&#x27;")
    if v == old.replace("'", "&#39;"): return new.replace("'", "&#39;")
    if v == old.replace("’", "&#x27;"): return new.replace("’", "&#x27;")
    if v == old.replace("&", "&amp;").replace("&amp;amp;", "&amp;"): return new.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
    if v == old.replace("&amp;", "&"): return new.replace("&amp;", "&")
    if v == old.replace('"', '\\"'): return new.replace('"', '\\"')
    if v == old.replace("—", "&mdash;"): return new.replace("—", "&mdash;")
    return new.encode("ascii", "backslashreplace").decode("ascii").replace("\\x", "\\u00")


def fix(t):
    for pat, rep in STRUCT:
        t = re.sub(pat, rep, t, flags=re.S)
    for pat, rep in RULES:
        t = re.sub(pat, rep, t)
    for old, new in EXACT:
        for v in variants(old):
            if v in t:
                t = t.replace(v, carry(old, v, new))
    return t


INLINE = r'</?(?:a|b|i|em|strong|span|u|small|code|sup|sub)\b[^>]*>'

def view(t):
    """The text a reader or a crawler gets: visible text, meta/alt/aria strings and JSON-LD."""
    t = re.sub(r'<!--.*?-->', '\n', t, flags=re.S)
    t = re.sub(r'<(style|svg)\b.*?</\1>', '\n', t, flags=re.S | re.I)
    t = re.sub(r'<script(?![^>]*application/ld\+json)\b.*?</script>', '\n', t, flags=re.S | re.I)
    def tag(m):
        vals = re.findall(r'\b(?:content|alt|title|aria-label|placeholder)="([^"]*)"', m.group(0))
        return "\n" + "\n".join(vals) + "\n"
    t = re.sub(INLINE, '', t)
    return re.sub(r'<[^>]+>', tag, t)


def unit_bounds(t, a, b):
    while a > 0 and t[a-1] not in '"\n' and not (t[a-1] in '.?!' and t[a:a+1] == ' '): a -= 1
    while b < len(t) and t[b] not in '"\n' and not (t[b] in '.?!' and (b+1 >= len(t) or t[b+1] in ' "\\\n')): b += 1
    if b < len(t) and t[b] in '.?!': b += 1
    while a < b and t[a] in ' \t': a += 1
    return a, b


_PHRASES = None
def phrases():
    global _PHRASES
    if _PHRASES is None:
        _PHRASES = sorted({v for p in ALLOW_PHRASE for v in variants(p)}, key=len, reverse=True)
    return _PHRASES

_ALLOW = None
def allow_subs():
    global _ALLOW
    if _ALLOW is None:
        _ALLOW = sorted({v for p in ALLOW for v in variants(p)})
    return _ALLOW


def covered(u, s, e):
    for p in phrases():
        i = u.find(p)
        while i != -1:
            if i <= s and e <= i + len(p): return True
            i = u.find(p, i + 1)
    return False


def leftovers(t, f):
    """{sentence: set(groups)} for every watched term outside ALLOW."""
    if f in SLICE:
        a, b = SLICE[f]
        t = t[t.index(a):t.index(b)] if a in t and b in t else t
    v = view(t)
    skip = SKIP_GROUP.get(f, ())
    out = {}
    for m in WATCH_ALL.finditer(v):
        g = GROUPS[int(m.lastgroup[1:])]
        if g in skip: continue
        a, b = unit_bounds(v, m.start(), m.end())
        u = v[a:b].strip()
        fs = ALLOW_EXACT.get(u, ())
        if u in ALLOW_EXACT and (fs is None or f in fs): continue
        if any(s in u for s in allow_subs()): continue
        if covered(v[a:b], m.start() - a, m.end() - a): continue
        out.setdefault(u, set()).add(g)
    return out


def main():
    files = sorted(glob.glob("*.html")) + FILES_EXTRA
    left, changed, stale = {}, [], []
    for f in files:
        if not os.path.exists(f): continue
        src = open(f, encoding="utf-8").read()
        out = fix(src)
        if out != src:
            if CHECK: stale.append(f); out = src
            elif REPORT: changed.append(f)
            else:
                open(f, "w", encoding="utf-8").write(out); changed.append(f)
        again = fix(out)
        if again != out and not CHECK: stale.append(f)   # a rule that feeds itself
        for u, gs in leftovers(out, f).items():
            d = left.setdefault(u, {"files": set(), "groups": set()})
            d["files"].add(f); d["groups"] |= gs
    problems = []
    for f in stale:
        problems.append(f + (" carries a claim this script would rewrite" if CHECK else " is not stable: a second pass changes it again"))
    if CHECK:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import facts
        blob = " ".join([facts.FACTS_PARAGRAPH, facts.FACTS_PLAIN, facts.LEAD_PRICING, facts.LEAD_QR, facts.LEAD_DBC] + [p[4] for p in facts.PLANS])
        for u, gs in leftovers(blob, "seo/facts.py").items():
            problems.append("seo/facts.py: " + u)
        para = f"<!-- FACTS:BEGIN --><p"
        for f in files:
            if not f.endswith(".html") or not os.path.exists(f): continue
            h = open(f, encoding="utf-8").read()
            if "CompanyCard facts, verified" in h and facts.FACTS_PARAGRAPH not in h:
                problems.append(f + ": the facts paragraph no longer matches seo/facts.py byte for byte")
        if os.path.exists("pricing.html") and facts.facts_table_html() not in open("pricing.html", encoding="utf-8").read():
            problems.append("pricing.html: the plan table no longer matches seo/facts.py byte for byte")
        if os.path.exists("llms-full.txt"):
            full = open("llms-full.txt", encoding="utf-8").read()
            if facts.FACTS_PLAIN not in full or facts.facts_table_plain() not in full:
                problems.append("llms-full.txt is stale: run python3 seo/build_llms_full.py")
            # each "### page" section is read under its own page name, so SKIP_GROUP applies to it
            for sec in re.split(r'\n(?=### )', full):
                m = re.search(r'^URL: https://company-card\.com/(\S+)$', sec, flags=re.M) if sec.startswith("### ") else None
                for u, gs in leftovers(sec, m.group(1) if m else "llms-full.txt").items():
                    d = left.setdefault(u, {"files": set(), "groups": set()})
                    d["files"].add("llms-full.txt"); d["groups"] |= gs
    verb = "would change" if (CHECK or REPORT) else "changed"
    n = len(stale) if CHECK else len(changed)
    print(f"files {verb}: {n}; sentences left outside ALLOW: {len(left)}; other problems: {len(problems)}")
    for u, d in sorted(left.items(), key=lambda x: (sorted(x[1]["groups"]), -len(x[1]["files"]), x[0])):
        print(f"--[{len(d['files'])}] ({','.join(sorted(d['groups']))}) {','.join(sorted(d['files']))[:100]}\n  {u}")
    for p in problems: print("!! " + p)
    if CHECK and (left or problems): sys.exit(1)


if __name__ == "__main__":
    main()
