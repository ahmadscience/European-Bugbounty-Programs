# CEE research log (pl, cz, sk, hu, si, hr, ro, bg)

Common sources swept: leads/platform_all.tsv (all 927 rows scanned by name), yeswehack_api.tsv (no CEE-country programs), platform_diodb_leads.md, raw/diodb.json (name and domain grep), Intigriti public program API (201 programs incl. paused), Atlassian Marketplace vendor pages for every Bugcrowd marketplace engagement (98 vendors resolved to a country address), security.txt sweep of ~330 hand-picked CEE domains, web search.
Rule used for security.txt: set `security_txt` only when the file has Contact and a future Expires. Files without Expires are cited as `source` with a comment; expired files give status unknown.

## Poland (pl.yaml): 33 entries (17 bug-bounty, 3 vdp, 1 rdp, 12 contact-only)
- New find: CERT Polska runs its own bug bounty platform hack.cert.pl (public JSON API /api/v1/public/programs/editions). Monthly editions since 2026-11, prizes in PLN: CERT Polska, NASK, COI (www.gov.pl), mSzyfr (Ministry of Digital Affairs), Gmina Władysławowo. Filed as platform none. program_url is the current edition page and will change monthly.
- Platform: Allegro (Intigriti BB), Żabka (Intigriti VDP), 10 Atlassian Marketplace vendors on Bugcrowd with a Polish vendor address (Almarise, AppLiger, Appsvio, Deviniti, HeroCoders, Magic Apps, Release Management/Y2 ENGR, SaaSJet, SolDevelo, Xopero).
- Status unknown: Brainly (policy page 403 to curl; security.txt valid until 2030), Shoper (/bug-bounty/ 403 Cloudflare; known from a search result on shoper.pl), Ceneo (security.txt expired 2023-01).
- Rejected: inFakt (security.txt delegates to Visma's Intigriti RD, Visma is NO); OANDA (US, .pl domain is only in scope); Railsware (Marketplace vendor address Pasadena US); ING Bank Śląski, Santander PL (WAF blocks security.txt; no policy found); Orange PL, Play, Booksy, LiveChat/Text (no security.txt and no policy page found); Asseco, Pekao (no channel found); Revolut (LT/UK).
- Unverified: InPost VDP portal is JS-only, so its reward terms were not read. Onet's security.txt names Ringier Axel Springer Polska.
