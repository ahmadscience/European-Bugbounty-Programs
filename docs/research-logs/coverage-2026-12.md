# European first-pass coverage · 2026-12-15

## Milestone 1

Added 25 reporting channels across 17 previously empty country files. The search covered national coordinators and selected operators with public policies or contacts.

- **Austria** · [CERT.at](https://www.cert.at/en/services/report-vulnerability/).
- **Bulgaria** · [SiteGround](https://www.siteground.com/term/92.htm) (direct check blocked).
- **Estonia** · [Bolt](https://bolt.eu/en/security/public-vulnerability/), [Request](https://request.ee/turvalisus/avalikustamise-poliitika/).
- **Finland** · [Finnish Transport and Communications Agency](https://kyberturvallisuuskeskus.fi/en/our-services/tilannekuva-ja-verkostojohtaminen/vulnerability-coordination), [Nokia](https://www.nokia.com/we-are-nokia/security/products/cvd/).
- **Greece** · [f society](https://www.fsociety.gr/en/security/).
- **Croatia** · [RESILIX](https://www.resilix.hr/en/vulnerability-disclosure).
- **Ireland** · [AIB](https://www.aib.ie/security-centre/responsible-disclosure) (direct check blocked), [National Cyber Security Centre Ireland](https://www.ncsc.gov.ie/NCSC_CVD/), [National Cyber Security Centre Ireland National CVD coordination](https://ncsc.gov.ie/cvdcoord/).
- **Iceland** · [Defend Iceland](https://defendiceland.is/en/disclosure-policy/), [Síminn](https://static.siminn.is/Webflow/Skjol/skilmalar/S%C3%ADminn/vottad_stjornunarkerfi_upplysingaoryggis.pdf#page=1) (direct check blocked).
- **Italy** · [PagoPA](https://www.pagopa.it/responsible-disclosure-policy/).
- **Liechtenstein** · [Liechtenstein National Administration](https://www.llv.li/de/landesverwaltung/amt-fuer-informatik/wissenswertes/vulnerability-disclosure-policy-vdp-).
- **Lithuania** · [National Cyber Security Centre Lithuania](https://www.nksc.lt/pranesti-spraga.html) (direct check blocked).
- **Luxembourg** · [CIRCL](https://www.circl.lu/pub/coordinated-vulnerability-disclosure/).
- **Latvia** · [CERT.LV](https://cert.lv/en/about-us/responsible-disclosure-policy), [CERT.LV National CVD coordination](https://cvd.cert.lv/).
- **Malta** · [CSIRTMalta](https://mdia.gov.mt/app/uploads/2024/12/P-SPG-001-National-Coordinated-Vulnerability-Disclosure-Policy.pdf#page=12) (direct check blocked), [Malta Information Technology Agency](https://mita.gov.mt/wp-content/uploads/2025/10/GMICT_P_0122_Vulnerability_Disclosure.pdf) (direct check blocked).
- **Romania** · [Bitdefender](https://www.bitdefender.com/en-us/bitdefender_vulnerability_disclosure_program).
- **Slovenia** · [SI-CERT](https://www.cert.si/koordinirano-razkrivanje-ranljivosti/).
- **Slovakia** · [SK-CERT](https://www.sk-cert.sk/sk/rady-a-navody/oznamovanie-zranitelnosti/index.html), [CSIRT.SK](https://www.csirt.gov.sk/nahlasit-zranitelnost.html) (direct check blocked).

The direct checks returned 18 successful responses and seven blocks or resets. The seven affected records have status `unknown`, with their primary sources linked above. Added 13 unexpired `security.txt` URLs, used on 14 records.

Incident notifications alone did not qualify as vulnerability reporting evidence. This first pass leaves platform rosters and other sectors open.

## Milestone 2

Added 25 reporting records across 21 previously empty country and territory files. Closed events are retained as historical records.

- **Albania** · [National Cyber Security Authority Albania](https://aksk.gov.al/wp-content/uploads/2026/01/Evidence_19_no.-317-dated-03.11.2025_English.pdf#page=6).
- **Armenia** · [Ardshinbank](https://ardshinbank.am/News/sponsor-and-participant-of-bugbounty-2025?lang=en).
- **Azerbaijan** · [Special Communication and Information Security State Service](https://www.scis.gov.az/az/news/view/385/xususi-rabite-ve-informasiya-tehlukesizliyi-dovlet-xidmeti-quot-bug-bounty-quot-proqramina-start-verir).
- **Belarus** · [Semeistvo.by](https://semeistvo.by/.well-known/security.txt).
- **Bosnia and Herzegovina** · [Syncode](https://www.syncode.ba/security).
- **Cyprus** · [Cyprus Connect](https://cyprusconnect.net/legal/vulnerability-disclosure).
- **Faroe Islands** · [Digital Faroe Islands](https://talgildu.fo/.well-known/security.txt), [Government of the Faroe Islands](https://government.fo/.well-known/security.txt), [Vágar Airport](https://fae.fo/.well-known/security.txt).
- **Georgia** · [TBC Insurance](https://tbcinsurance.ge/static/file/202412185307-responsible-disclosure-policy.pdf#page=1).
- **Gibraltar** · [Xapo Bank](https://legal.xapobank.com/misc/responsible-disclosure-policy).
- **Guernsey** · [Guernsey Financial Services Commission](https://gfsc.gg/.well-known/security.txt).
- **Hungary** · [Hackrate](https://www.hckrt.com/vdp).
- **Isle of Man** · [Red5 Systems](https://www.red5.im/vulnerability-disclosure-policy).
- **Jersey** · [Government of Jersey](https://www.gov.je/.well-known/security.txt).
- **Kazakhstan** · [Government of Kazakhstan](https://adilet.zan.kz/rus/docs/V2400034211).
- **Kosovo** · [GovCERT Kosovo](https://govcert.rks-gov.net/.well-known/security.txt).
- **Moldova** · [Scio](https://scio.md/security).
- **Monaco** · [CERT-MC](https://amsn.gouv.mc/content/download/19623/file/RFC%202350.pdf?inLanguage=fre-FR&version=11#page=14).
- **North Macedonia** · [MKD-CIRT](https://mkd-cirt.mk/upatstvo-za-prijavuvanje/), [Municipality of Mogila](https://mogila.gov.mk/.well-known/security.txt).
- **Russia** · [Yandex](https://yandex.com/bugbounty/).
- **Serbia** · [Serbian National Internet Domain Registry](https://www.rnids.rs/en/security-policy).
- **Türkiye** · [Mühlet](https://muhlet.com.tr/security/policy), [NeoCore](https://www.neo-core.com.tr/bounty/).

Direct checks confirmed Syncode's policy and published security contact. The Kazakhstan policy had a TLS verification error. The indexed NeoCore policy and Monaco RFC 2350 returned 404 on direct recheck. NeoCore's indexed policy confirms its invitation-only status. Jersey's security.txt has a malformed expiry and Mogila's file is expired. Both contacts are marked unknown.

Kept the Faroe Islands contacts attributed to the site operators even where the same provider handles reports. Kept Xapo Bank in Gibraltar based on the bank's registration and policy. Excluded BELA from the Isle of Man because its operator is based in India. The `.im` domain and a parent company's address do not establish the program operator's headquarters.

The remaining first-pass gaps are Andorra, Montenegro, San Marino and Vatican City. The first searches found general reporting channels or institutional mandates. Further checks are recorded separately.
