# Research log: south (ES, PT, IT, MT, SM, VA, GR, CY)

Sources swept for all countries: leads/platform_all.tsv (all 927 rows scanned by name), raw hackerone/intigriti/bugcrowd/yeswehack json, yeswehack_api.tsv (no programs declared in these countries), platform_diodb_leads.md, security.txt probe of ~750 hand-picked domains (banks, telcos, government, CSIRTs, universities, media, large companies, fintech/gambling/forex), web searches in English and local languages.

## Spain (es.yaml)
Count: 19 (see validator output in final report).
Status unknown: Iberdrola (policy page 403 to curl and WebFetch, confirmed via search results on iberdrola.com); TravelPerk (security.txt Expires 2025-12-31); Typeform (help page 403/Cloudflare, confirmed via search snippet from typeform.com).
Paused: Cabify (bounty.txt says paused Nov 2026 to end Q1 2027).
Notes: Amadeus listed contact-only: security.txt valid until 2026-12-31 but vdp.amadeus.com and security-policy page are behind Incapsula, policy page fetched via WebFetch did not contain a VDP. BBVA and Telefónica VDP portals are JS apps on YesWeHack VDP infrastructure; content not readable by curl, BBVA confirmed via search snippet from vdp.bbva.com. Glovo security.txt has no Expires, used as source rather than security_txt.
Rejected:
- Digi Spain (digimobil.es): group-wide Intigriti VDP of Digi Communications (RO); left for RO.
- Carrefour Spain: security.txt redirects to carrefour.com (FR group).
- Creativas (Bugcrowd Atlassian marketplace): HQ not determinable.
- SIX Group (diodb es signal): Swiss.
- Adevinta (H1 VDP): Norway.
- Santander, CaixaBank, Sabadell, Correos, Renfe, Indra, Mercadona, Idealista, Wallapop, Factorial: no published channel found (no security.txt, nothing on own domain in searches).
- CCN-CERT: site returns 403 to curl; no policy page verified.
- Flywire (security.txt on flywire.com): US company.
- weekendesk.es (diodb): French company.

## Portugal (pt.yaml)
Count: 8.
Status unknown: none.
Notes: Feedzai security.txt has no Expires; used as source. Feedzai HQ Coimbra per Wikipedia/CB Insights. University of Aveiro security.txt redirects to www.ua.pt/security.txt.
Rejected:
- Digi Portugal (digi.pt): group-wide Intigriti VDP of Digi Communications (RO); left for RO.
- Vodafone Portugal: security.txt points to Vodafone Group HackerOne VDP (GB); no own program.
- OutSystems: own office directory lists HQ as Boston, US; security.txt also expired 2025-10-24.
- Talkdesk: HQ San Francisco; security.txt expired 2025-12-31.
- Sword Health, Unbabel, Farfetch: HQ outside PT (US/US/GB) and no channel found.
- Critical Software: security.txt contact is on another domain (lavva.pt); unclear, skipped.
- CNCS/CERT.PT: sites blocked by DiamWall (HTTP 517); no CVD policy page verified in searches.
- MEO/Altice Portugal: only csirtMEO RFC2350 PDF, no reporting policy for external researchers; Altice Labs VDP listed instead.
- Millennium bcp, CGD, Novo Banco, BPI, EDP, Galp, TAP, CTT, CP: no security.txt and no policy found.
- Uphold (security.txt): US company.
