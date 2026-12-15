# be-lu research log (Belgium, Luxembourg)

## Belgium (programs/be.yaml)
Count: 78 entries (bug-bounty 42, vdp 20, rdp 12, contact-only 4). Written and validated; LU and discovery.csv pass pending.

Sources swept:
- platform_all.tsv (all 927 rows), raw hackerone/bugcrowd/yeswehack/intigriti JSON grepped for .be/.lu scope domains, platform_diodb_leads.md (be/lu sections), yeswehack_api.tsv (no BE/LU programs).
- Intigriti public API https://app.intigriti.com/api/core/public/programs (201 programs, incl. suspended and application-only ones not in bounty-targets data). Status 4 there = suspended -> status paused; confidentialityLevel 2 = application-only -> visibility private-known.
- security.txt sweep of ~270 BE/LU org domains (banks, telcos, government, universities, utilities, media, large firms).
- Web search for responsible-disclosure pages: CCB, Proximus, KBC, Belfius, BNP Paribas Fortis, Telenet, Orange Belgium, itsme, Argenta, UGent, eHealth, SWIFT.

Status unknown and why:
- CCB: ccb.belgium.be and cert.be return 403 (Akamai) to every request; entry rests on CCB pages in search results.
- Proximus: proximus.com policy page timed out (curl 000, WebFetch 503); found via search on proximus.com.
- VOO, CM (cm.be), Stad Gent, SWIFT: policy pages block automated clients (403 / bot challenge); found via search on own domains.
- UCB: security.txt expired 2025-03-19; its Intigriti VDP is not in the Intigriti public listing.
- Roularta: security.txt expired 2024-07-01.

Choices to review:
- DPG Media (HQ Antwerp) runs all its Intigriti programs under one company handle "dpgm"; all 11, including the Dutch titles (AD, Volkskrant, Parool, Libelle, Trouw, Tweakers), are filed under BE as units. The NL agent should not duplicate them.
- EURid filed under BE (Belgian non-profit, Diegem), per the EU/int handoff. Its own disclosure page is blocked by its WAF (HTTP 473), so only the Intigriti program is listed.
- RGF Staffing Belgium listed with owner Recruit Holdings as name (it runs its own BE VDP).
- KBC: policy says reports go via KBC's Intigriti program, which is not in the public API (likely registered-only); type bug-bounty with rewards [] because the reward form is unstated.
- security_txt omitted where Expires is expired or malformed even though a file exists: Fluvius (Expires 2024-31-12), Dstny (2026-31-12, invalid date), KU Leuven (malformed "2027-10-28T:00:00:00z"), UZ Leuven (expired 2026-11-01), Doccle (expired 2025-12-31).
- security_txt kept but noted where the file has no Expires field: Odoo, VRT, RIZIV-INAMI, Isabel, itsme.
- launched omitted everywhere: Intigriti createdAt values look like record-creation dates, not launch dates.

Rejected leads:
- Superbet (H1; scope incl. Napoleon Games .be): Superbet group is Romanian.
- ABN AMRO VDP, Intergamma, Kruidvat/ICI Paris XL (AS Watson, HK), Social Deal, Storebrand, Coca-Cola/innocent, Essity, Henkel, Adevinta/2dehands, Clarivate, CBRE, Zooplus, Visa, Dyson, MediaMarktSaturn, HARMAN, iRobot: scope only touches .be; groups based elsewhere.
- DIGI Responsible Disclosure (Intigriti; digi-belgium.be): DIGI Communications is Romanian.
- Mateco VDP (Intigriti; tvh.com in scope): mateco is German (owned by Belgian TVH); left for DE.
- Salto (gantner.be, recreatex.be in scope): Salto Systems is Spanish.
- Brussels Airlines policy: points to the Lufthansa Group policy; kept only as contact-only unit of Lufthansa Group because brusselsairlines.com serves its own security.txt.
- Ferrero (H1 VDP): group HQ ambiguous (Ferrero International S.A. is in Luxembourg, but the company presents itself as from Alba, Italy); left for IT, flag for coordinator.
- OST Consulting SRL (Bugcrowd Atlassian marketplace; ost-consulting.be in scope): not verified as Belgian-HQ, too minor; skipped.
- Uitgeverij Deviant (Intigriti, suspended): could not confirm country (deviant.be is a parked domain); skipped.
- Ideals (Intigriti): virtual data room vendor, not Belgian.
- Intigriti "Capture Our Flag": a CTF-style challenge, not a disclosure program; skipped.
- Coolblue (coolblue.be security.txt): Dutch.
- ING Belgium / ING Luxembourg (security.txt -> ING group Intigriti program): ING is Dutch; left for NL.
- 2dehands.be (Adevinta), idealis.be/deviant.be (parked, Nameshift): skipped.
- Belfius self-hosted, BNP Paribas Fortis, Argenta, Orange Belgium, UGent, eHealth platform, BOSA: no policy or security.txt found.
- Flemish government (vlaanderen.be) responsible-disclosure pages: 403 to all requests and only an agency-specific page (VEKA) surfaced; skipped.
