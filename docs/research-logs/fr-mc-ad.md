# QA log: fr-mc-ad (France, Monaco, Andorra)

## France (programs/fr.yaml)
Count: 105 entries (bug-bounty 28, vdp 37, rdp 7, contact-only 33). Validated with validate_one.py.

Sources swept:
- platform_all.tsv (all 927 rows read by hand), yeswehack_api.tsv (17 FR rows), platform_diodb_leads.md (fr section), raw hackerone/intigriti/bugcrowd JSON (grep for .fr/.mc/.ad targets).
- YesWeHack API /programs/<slug> for every FR program (all public, active, status V) and for slugs found via search.
- security.txt sweep of ~450 French hosts (CAC40, banks, telcos, insurers, media, ministries, agencies, universities, hospitals, startups) with the brief's UA.
- YesWeHack-hosted VDP sites (vdp.<org> and <org>.vulnerability-disclosure.com): content read through /api/v2/content.json; also probed ~110 candidate vdp.* hosts, which found Assurance Maladie, Caisse des Dépôts, Colas, Mirakl, Pluxee, Société Générale, Sodexo.
- Web searches (FR/EN) for ANSSI, DINUM, ministries, SNCF, Orange, BNP Paribas, Scaleway, Airbus, Atlassian vendor HQs.

Decisions:
- Airbus filed under FR (operational HQ Toulouse; Airbus SE legal seat Leiden NL). Coordinate with NL to avoid a duplicate.
- Thales Bugcrowd engagement (slug imperva-mbb) filed under FR as Thales (French parent; Imperva is a US subsidiary).
- TheFork filed as Tripadvisor / unit TheFork (Paris-based subsidiary running its own Bugcrowd program).
- Marionnaud filed as A.S. Watson / unit Marionnaud (Paris subsidiary of HK group with its own Intigriti program). The NL/BE/UK agents may file the sibling AS Watson programs (Kruidvat, ICI PARIS XL, Superdrug, The Perfume Shop) elsewhere.
- YesWeHack-hosted VDP sites given platform yeswehack. Yogosha-hosted CVD forms (Accor, Bouygues Telecom, Veepee) given platform none with a comment, since Yogosha is not in PLATFORMS.
- Contentsquare: HQ Paris (it also has a large New York office). Listed as private-known YWH bounty from its own disclosure page.
- YesWeHack Dojo listed as vdp with hall-of-fame (YWH marks it bug-bounty but bounty=false).

status unknown:
- BPCE (security.txt expired 2025-12-31), LVMH (expired 2025-12-31), Matmut (expired 2024-05-05).
- DINUM bounty (Tchap/FranceConnect/ProConnect, 2025 YWH news): slugs now 404 on the YWH API.
- France Identité (2022 YWH news): public slug now 404.
- Ministry of the Armed Forces bounty (2019 YWH news): no current evidence.
- Legrand: signed security.txt valid, but the CVD policy and wall of thanks return 403.
- Veolia: report form URL found only via a search result on veolia.com; page returns 403.

Kept active despite expired security.txt (separate current policy page exists; security_txt field omitted): Deezer (expired 2023-07-30), GitGuardian (2025-12-31), Sodexo (2026-01-01), TotalEnergies (2025-01-01), CHU de Lyon (2026-09-01).
Not flagged: several security.txt files without an Expires field (Alan, Qonto, Orange, SFR, AXA, Thales, Sorare, Kering, Danone, Zecible, Bouygues Telecom, Michelin, Bpifrance, Vestiaire Collective, Qwant, M6, AG2R, Arkéa, Clever Cloud has one). They have a Contact, so they were listed.

Rejected leads:
- Dashlane (Intigriti VDP): HQ is New York, US.
- Front (H1): HQ San Francisco, US.
- Getaround: Getaround Inc., US.
- Datadog: US (per brief).
- Adevinta (H1 VDP, also covers Leboncoin): HQ Oslo, Norway, not FR. Leboncoin has no separate program found (security.txt 403).
- Stellantis: Stellantis N.V. registered in NL; security.txt 403; left to NL.
- Cappsule Sarl (Bugcrowd Atlassian vendor): based in Geneva, CH.
- PlanetHoster (Bugcrowd): Canadian company.
- Atolls VDP (radins.com): Atolls is German.
- Expedia (abritel.fr), KKR, Mars, Elastic, Aon, CBRE, Essity, Ferrero etc.: only some .fr scope hosts, non-French companies.
- SeLoger: security.txt contact is the AVIV Group (Germany).
- IONOS (ionos.fr): German company.
- Proton, Infomaniak: Swiss.
- ManoMano: security.txt Policy points to hackerone.com/manomano, which is 404; program type and status could not be confirmed, so not listed.
- Qwant, Deezer, Contentsquare YWH bounty slugs: 404 on YWH API (Qwant listed as contact-only, Deezer as VDP, Contentsquare as private-known).
- Scaleway: only a GitHub repo security note found; scaleway.com CSIRT page 403. Not listed.
- BNP Paribas, Crédit Agricole, LCL, Caisse d'Epargne, Banque Populaire, Crédit Mutuel/CIC: no security.txt (403/404) and no policy found.
- SNCF Connect security.txt has no Contact line (only a URL field) - listed via its help page instead.
- Air France security.txt Expires 2030, Contact Zerocopter RD form: listed.
- Monespacesante.fr and ameli.fr: security.txt not served (HTML/403).
- APHP: security.txt expired 2025-06-07 and the policy page is behind a bot wall (Radware); not listed.
- Cybermalveillance.gouv.fr bounty (2019 article): no current evidence; not listed.

Not verified / caveats:
- Platform programs of Sorare, Mergify (H1 offers_bounties true), Dust, lemlist (VDP) rely on the raw H1 data; HQs from general knowledge (all Paris).
- Elements (Toulouse) and Requirement Yogi (Sophia-Antipolis) HQ confirmed via Atlassian Marketplace vendor pages in search results.
- ANSSI page cyber.gouv.fr is behind a bot wall; the program_url is the URL cited in CERT-FR's RFC 2350, which was fetched.
- Airbus program_url is the general contact page that contains the Vulnerability disclosure guidelines section (fetched and read).
