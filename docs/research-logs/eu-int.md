# eu-int research log

Files: programs/eu.yaml (EU institutions, bodies, agencies), programs/int.yaml (other international organisations based in Europe). Both validated with validate_one.py.

## Sources swept
- leads/platform_all.tsv (all 927 programs, grep for EU/international names and .int/europa.eu scopes), leads/yeswehack_api.tsv, leads/platform_diodb_leads.md (eu section), raw/intigriti.json, raw/bugcrowd.json, raw/diodb.json.
- security.txt sweep of ~180 EU and international-organisation domains (work/eu-int/st/), plus www variants for failures; homepage link scan for disclosure pages.
- Policy pages fetched and read: CERT-EU CVD and hall of fame, EC VDP, ECB/ESRB/Banking Supervision RD page, ENISA RD policy, CERN CVD and kudos, EMBL-EBI policy and HoF, ITER vulnerability report page, ICRC VDP, RIPE NCC RDP and HoF, EUROCONTROL Bugcrowd page (engagement props: VDP, no_reward, startsAt 2026-02-17), WHO Vulnerability Hall of Fame, csirtsnetwork.eu CVD.
- Web search for EC/EU-FOSSA/OSPO bounties, NATO/NCIA, Parliament, EIB, EUIPO, Europol, Frontex, eu-LISA, EPO, EUMETSAT, OECD, UN bodies.
- discovery.csv was not present when checked; not used.

## eu: 8 entries (2 vdp, 2 rdp, 3 bug-bounty closed, 1 contact-only)
- CERT-EU vdp; ECB rdp (also covers ESRB and Banking Supervision sites); European Commission vdp; EC bug bounties: EU-FOSSA 2 2019-2020 (Intigriti + HackerOne, closed), EC OSPO 2021/2022 on Intigriti (closed), EC OSPO 2025-26 on YesWeHack (Jenkins, OpenProject; both programs ended, YWH API returns 404; status closed); EEAS contact-only; ENISA rdp with HoF.
- status unknown: EEAS (security.txt expired 2026-04-18).
- Caveat: ECB/ESRB security.txt expires 2026-12-31, i.e. in ~2 weeks. Policy page is current.
- Caveat: EC YesWeHack framework contract (2025, 4 years) may spawn new programs; none visible publicly now.
- EC: code.europa.eu security.txt expired 2026-04-15, ec.europa.eu security.txt is empty; so no security_txt set for EC.
- euvd.enisa.europa.eu security.txt points to the CSIRTs network CVD policy (coordination role, not an own-systems policy); folded into ENISA comment.
- No policy or security.txt found (404 or bot-blocked 403): European Parliament, Council (403), Court of Justice, Court of Auditors, EIB, EIF, EUIPO (connection failed), Europol, Frontex, eu-LISA (403), EUSPA, EMA, EBA, ESMA, EIOPA, SRB, EDPS, Ombudsman, ECDC, EFSA, EEA, ECHA (403), EASA, EMSA, ERA, Eurojust, EPPO, Cedefop, Eurofound (429), EUAA (403), FRA, EIGE, OSHA (403), CdT, CPVO, ELA, ACER, EuroHPC, EIT, EDA, SatCen, ISS, ECCC, Publications Office, CoR, EESC, AMLA, EUDA (403), CEPOL, EFCA, ETF, BEREC (403), JRC, F4E.

## int: 15 entries (7 vdp, 2 rdp, 1 bug-bounty, 5 contact-only)
- CERN vdp HoF; EMBL/EMBL-EBI vdp HoF; EUROCONTROL Bugcrowd vdp (public page resolves, launched 2026-02; not in raw bugcrowd data); ESO contact-only; ESA Intigriti VDP (raw data, max bounty 0); ICRC YesWeHack-hosted VDP; IFRC contact-only; ILO vdp (rules inside security.txt, no Expires field so security_txt not set); ITER vdp (security.txt expired 2025-10-28, policy page current); Nordic Investment Bank contact-only; PCA contact-only (status unknown, security.txt expired 2026-05-12); RIPE NCC Intigriti bounty (max EUR 2000, leaderboard as HoF) + RIPE NCC rdp; UNOPS contact-only (status unknown: security.txt has no Expires and only a general contact form); WHO rdp HoF.
- Decision RIPE NCC: filed under int with a comment that it is a Dutch association in Amsterdam. Main agent: make sure nl.yaml does not duplicate it (or move it to nl if preferred).
- ICRC and IFRC: ICRC is formally a Swiss association, IFRC a federation; both have international legal personality and Geneva HQ agreements, so filed in int.
- No policy or security.txt found: NATO/NCIA (NCIA became a CVE CNA under the ENISA root in 2026, but no public reporting policy found), OECD, OSCE, Council of Europe (403), EUMETSAT (403), ECMWF (403), EPO (403), EFTA (403), ESM (403), BIS, EBRD, CEB, ITU, WIPO, IAEA, UNHCR (403), UNOG/UN Geneva (403), UNECE (403), UNIDO (403), IOM (403), WMO, UPU, WTO, CTBTO, OPCW, ICC, ICJ, Interpol (403), IIASA, ICMPD, ILL, ESRF (403), EMBO, EUMETNET, ETSI, EBU, ISO (403), Gavi, Global Fund, OPEC.
- 403s are bot-protection responses with the required survey user agent; these orgs may still serve security.txt to browsers.

## Rejected / for main agent
- EURid (.eu registry, Intigriti bounty max EUR 1500 + RDP): Belgian non-profit, belongs in be.
- SWIFT (diodb: swift.com/contact-us/security, security.alert@swift.com): Belgian cooperative, belongs in be; not added.
- FAIR (fair-center.eu, security.txt contact at gsi.de, expires 2026-12-01 i.e. expired): FAIR GmbH, Darmstadt; belongs in de (and its security.txt expired).
- European XFEL: GmbH in Germany (de); no security.txt found anyway.
- Other leads in the eu ccTLD file are companies on .eu domains: Bolt (ee), Recorded Future (US), T-Mobile (US), The Trade Desk (US), Bybit (non-EU), CBRE (US), HubSpot (US), Hyland (US), ION Group (IE/UK), Mateco VDP (de), Antavo (hu, Hacktify), Garantibank International (nl), JD Services, Livesport (cz), Summa (nl/be), Ticketcounter (nl), TransIP (nl), df.eu / domainFACTORY (de). Not EU bodies; re-file by HQ.
- UN Secretariat (infosec@un.org policy at unite.un.org): HQ New York, out of scope. Its page routes UNHCR domains to a UNHCR SOC mailbox, but no UNHCR-owned source found, so UNHCR not added.
- ICANN, Mozilla, Wikimedia: US, out of scope.
- EC "European Union Agency for Cybersecurity" EUVD/CNA role: no separate entry, mentioned in ENISA comment.
