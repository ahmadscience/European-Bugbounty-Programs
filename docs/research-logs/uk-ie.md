# uk-ie research log (in progress)

## United Kingdom (programs/gb.yaml)
Sources swept: platform_all.tsv (all 927 rows scanned by name/scope), yeswehack_api.tsv, platform_diodb_leads.md (gb section), raw bugcrowd/hackerone/intigriti/ywh json, HackerOne public JSON endpoint (john_lewis, comparethemarket, dpdgroup_uk), security.txt sweep of ~550 UK org domains (gov, banks, telcos, retail, media, universities, utilities, fintech), policy pages fetched with curl.

Status unknown: Zoopla (security.txt expired 2026-02, policy page 403), Co-op (security.txt expired 2026-09, policy page bot-blocked), MONY Group (security.txt expired 2026-05; pointed to private Bugcrowd teasers).

Rejected:
- Hypixel Studios (Bugcrowd): hytale.com policy names Hypixel Studios Canada Inc.
- Intercom (Bugcrowd): HQ San Francisco (founded in Dublin).
- Stripe (HackerOne): Stripe, Inc. is US (co-HQ Dublin but parent is US).
- Capital.com (Intigriti): own investor page says HQ Limassol, Cyprus; London is UK HQ only.
- Nexo (Intigriti): HQ listed as Zug / Cayman entities.
- PeopleCert (Intigriti VDP): registered group address London but operating head office Athens; ambiguous, left out.
- R3 (HackerOne): HQ ambiguous New York/London; left out.
- Bumble/Badoo (HackerOne): Bumble Inc. is US.
- Dyson (HackerOne): global HQ moved to Singapore.
- FanDuel (HackerOne): US subsidiary of Flutter.
- Bullish (Bugcrowd): group HQ Cayman/US, exchange entity in Gibraltar; not a European group.
- eToro (Bugcrowd): Israel.  Uphold: US.  Flywire, Tekion, Coca-Cola, Capital One UK, Chipotle, ClassDojo, SimpliSafe, Under Armour, Credit Karma etc.: US groups with .co.uk scopes.
- Sky Italy / Sky DACH VDPs: belong to IT/DE; only Sky UK/ROI kept.
- Fing (Intigriti): run by Lansweeper (BE).
- APTIS (Bugcrowd): Atlassian Marketplace vendor (Epic Sum Up), not the British Council test.
- Atlassian Marketplace vendors not verified as UK (RadBee, Quirk Consulting, BOJA, Caelor etc.): HQ not verified, left out; AppFox (Automation Consultants) and The Plugin People included.
- Snyk: HQ Boston. Signal: US. ElevenLabs: HQ not verified. Bitstamp: Robinhood (US). Immediate Media (bbcgoodfood): owned by Burda (DE), security.txt expired. Lemonade, Globalstar, IONOS, Fasthosts (IONOS): non-UK groups.
- TSB (security.txt expired 2025-09, no policy page found), Accurx (expired 2026-01), Gambling Commission (expired 2025-01), LexisNexis UK (expired; RELX VDP on Bugcrowd not public), BT security.txt expired but policy page current (kept).
- Policy URLs from diodb that now 404/403 with no other current channel: RBS (403; NatWest covered via security.txt), Jisc (403 bot check), Ofwat (403), News UK old URL (replaced by /vulnerability-disclosure/), HSBC/Lloyds/Santander/Barclays guessed URLs 404.

Not verified / caveats:
- Kape brands (ExpressVPN, CyberGhost, PIA): YesWeHack says IM, kape.com says HQ London; filed under GB.
- News UK and Darktrace policy pages load body via JS; title and URL confirmed only.
- Monzo Intigriti and NatWest Bugcrowd VDP not in public platform data; listed private-known from security.txt.
