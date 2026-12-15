# Undercovered country review · 2026-12-15

This pass prioritised jurisdictions with three or fewer active entries at the start of the review and followed up on Malta. Checks used the organisations' own publications and platform listings.

## Northern, western and central Europe

- Austria: [Bitpanda's bounty policy](https://www.bitpanda.com/en/legal/bug-bounty) describes bitcoin payments. Its [legal notice](https://www.bitpanda.com/en/legal/legal-notice) identifies the Vienna headquarters.
- Finland: [Elisa's public disclosure instructions](https://elisa.fi/en/vulnerabilities/) identify its direct reporting channel and refer researchers separately to its HackerOne bounty. [Elisa headquarters](https://elisa.com/corporate/about-elisa/contacts/).
- Faroe Islands: [Viti's security page](https://www.viti.fo/en/security) publishes a dedicated reporting address. Its [privacy policy](https://viti.fo/en/privacy) identifies Tórshavn.
- Estonia: [Kuulu's disclosure policy](https://kuulu.ee/en/security) offers optional credit. Its [privacy notice](https://kuulu.ee/et/privacy) identifies Berryfoot Brewing Co. OÜ in Tallinn as operator.
- Latvia: [Latvijas Banka](https://www.bank.lv/en/vulnerability-disclosure-policy) accepts reports directly and through CERT.LV. Its own policy specifies no cash compensation.
- Lithuania: [Bugcrowd's public Vinted engagement](https://bugcrowd.com/engagements/vinted-uab-mbb) shows monetary awards. [Vinted's terms](https://legal-assets.vinted.com/legal/terms/pl/pl-PL/terms-and-conditions-v12.pdf#page=26) identify the operator in Vilnius.
- Iceland: [ISNIC's coordinated disclosure policy](https://www.isnic.is/en/about/disclosure) accepts reports and offers public credit.
- Italy: [Navigazione Libera del Golfo](https://www.nlg.it/en/security-policy/) publishes an address and conditions for responsible reports.
- Malta: [Aftermath's disclosure policy](https://aftermath.mt/trust) identifies its reporting form. The [company page](https://aftermath.mt/company) gives its registered office in Malta.
- Hungary: [Bizonylat's security page](https://bizonylat.hu/en/security) explains how to report vulnerabilities, and its [terms](https://bizonylat.hu/en/terms) identify Verde Holding Kft. in Balatonalmádi.

## Link audit baseline

The [baseline CI report](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49631547214) classified 2,310 URLs as 2,071 reachable, 239 blocked and zero dead. It flagged 111 listed security.txt files. A direct rerun found 17 valid, and 94 still returned parser findings or could not be fetched. Standard same-site hostname variants yielded no valid replacement for those 94.

## Central Europe, the Mediterranean and the east

- Jersey: [BDO's policy](https://www.bdoci.com/en-gb/vulnerability-disclosure-policy) accepts reports for the Jersey-incorporated BDO Limited. The Guernsey office links the same policy, so the program is listed once.
- Slovakia: [SEPS](https://www.sepsas.sk/en/contacts/vulnerability-disclosure/) publishes its own vulnerability-reporting form.
- Slovenia: [VitalIT](https://vitalit.si/en/vulnerability-disclosure) explains coordinated reporting. Its [legal notice](https://vitalit.si/en/legal-notice) identifies the Slovenian company.
- Cyprus: [Euronodes](https://kb.euronodes.com/bounties/security-bounty/) publishes cash eligibility, optional recognition and its Limassol registration. XM's indexed policy returned HTTP 403 directly, and the local operating entity for the program remained unclear.
- Greece: [GLP Law](https://glplaw.gr/vulnerability-disclosure-policy/) describes the reporting channel. Direct access returned a gateway error, so its status is unknown.
- Russia: [VKontakte's Standoff 365 engagement](https://bugbounty.standoff365.com/en-US/programs/vkontakte_vk) provides public reporting and monetary rewards.
- Albania: [Red Team Albania](https://www.rtacorp.co/disclosure) publishes coordinated reporting and offers optional credit. Its [privacy notice](https://www.rtacorp.co/privacy) identifies the Tirana entity.
- North Macedonia: [Vendor](https://vendorecommerce.com/en/security/disclosure) accepts reports and offers credit. Its [terms](https://vendorecommerce.com/en/terms) identify Vendor DOOEL Skopje as operator.
- Georgia: [PayProbe's security page](https://www.payprobe.io/security) publishes a contact, and its [company page](https://www.payprobe.io/about/) names LLC PayProbe in Tbilisi.
- Azerbaijan: [Odlar Yurdu University's program](https://bugbounty.oyu.edu.az/en) publishes monetary awards and a 31 December 2026 closing date for the round. The [university website](https://oyu.edu.az/en/rectory) confirms the parent organisation.
- Kazakhstan: [Bereke Bank](https://berekebank.kz/ru/about/press_center/articles/327) announced its public Tumar.One program in August 2026. The bank announcement was reachable. Individual platform terms and specific rewards could not be verified.

## Final coverage batch and verified repairs

- Bulgaria: [CyberGuardian's policy](https://www.cyberguardian.bg/security) describes how to report vulnerabilities. Its [declaration of conformity](https://www.cyberguardian.bg/declaration) identifies the Sofia operator.
- Guernsey: [inboxy's reporting page](https://inboxy.net/help/report-vulnerability) and [canonical security.txt](https://inboxy.net/.well-known/security.txt) both responded. The [terms](https://www.inboxy.net/terms) identify Polimimetic Limited in Guernsey.
- Ireland: The Irish operating company [Bord Gáis Energy](https://www.bordgaisenergy.ie/responsible-disclosure) publishes its own form. [Wilson Hartnell](https://www.wilsonhartnell.ie/responsible-disclosure-policy/) publishes reporting instructions and a Dublin address.
- Türkiye: [PONA Teknoloji's PSIRT policy](https://www.pona.com.tr/en/psirt/) accepts reports. The [contact page](https://www.pona.com.tr/en/contact/) identifies its Ankara location.
- Moldova: [SEBO Credit's policy](https://www.sebo.md/pagina/raporteaza-o-vulnerabilitate) was readable through web search. Direct requests returned HTTP 403, so its status remains unknown.
- Germany and Luxembourg: [ifm.lu](https://ifm.lu/security/) publishes a disclosure policy. Its operator's [legal notice](https://cetl.lu/en/legal_notices.html) identifies Germany as the headquarters. Luxembourg's LuxID preview documentation names the same POST CSIRT already listed for POST Luxembourg.
- Romania: Reclassified Bitdefender's existing disclosure entry after verifying the [official paid bounty and hall of fame](https://www.bitdefender.com/en-us/site/view/bug-bounty). Its disclosure guidelines remain linked.
- Monaco: Replaced the 404 for version 2.0 with the [current RFC 2350](https://amsn.gouv.mc/content/download/06457a597ebb9d5c854d5655ed003e54/file/20261210%20RFC%202350%20v2.1.pdf?inLanguage=fre-FR&version=12#page=14), which returned HTTP 200 and explicitly describes accepting vulnerability reports from third parties.
- Jersey: The [second milestone CI run](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49664512288) found BDO's generic locale URL returned 404. Its [official Jersey landing page](https://www.bdoci.com/en-gb/bdo-jersey) returned HTTP 200. The Government of Jersey file itself still has a malformed expiration timestamp. Its linked policy route loaded a page shell with no substantive policy text.
- PayProbe and Vendor publish valid [PayProbe security.txt](https://payprobe.io/.well-known/security.txt) and [Vendor security.txt](https://vendorecommerce.com/.well-known/security.txt) files. The catalog now points to their canonical URLs.

## Jurisdictions with no additional verified channel this pass

| Jurisdiction | What limited coverage |
|---|---|
| Andorra | Andorra Telecom's security-management publication did not give a public vulnerability intake. |
| Armenia | Local platform and incident-response material did not substantiate a new active named program. |
| Belarus | The additional bounty on a Belarusian domain did not establish a Belarus-based operator. |
| Bosnia and Herzegovina | The strongest first-party policy was Syncode's, which is listed. Other leads were general contact pages. |
| Croatia | Hive's terms identify a UK company. The local CARNET scanning pages describe a service, with no independent vulnerability intake verified. |
| Gibraltar | GIBP's legal disclosure identifies an England and Wales entity. |
| Isle of Man | The extra company leads did not establish an Isle of Man-based operator of an independent disclosure program. |
| Kosovo | Reconnize publishes a policy, but its own company materials did not establish headquarters in Kosovo. |
| Liechtenstein | The national administration's existing policy remains the verified channel. Additional .li-domain leads did not establish a local operator. |
| Luxembourg | POST's existing intake also handles LuxID reports. The ifm.lu operator belongs under Germany. |
| Montenegro | ABIIS remains listed. Government pages described incident reporting, and the additional private lead did not establish a local operator. |
| San Marino | Government and organisational sources did not identify an additional public vulnerability reporting channel. |
| Serbia | The national CERT form describes incidents and near misses. Additional domestic company leads did not substantiate a vulnerability program. |
| Vatican City | Library, financial oversight and IOR publications confirmed general contacts and other types of reporting. No organisation-published vulnerability intake was verified. |

## Canonical security.txt follow-up

The University of Aveiro's standard route redirected to the [published canonical security.txt address](https://www.ua.pt/security.txt). The canonical file returned HTTP 200 with a Contact and an Expires value of 11 November 2027. The catalog uses the canonical URL. Direct retries also validated the already-listed files for Boozt, the Scottish Government, Swiss Federal Railways and Schiphol, so their catalog links needed no change.

The [Aveiro follow-up CI run](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49666362541) reported zero dead URLs and 108 flagged files. Ylah and Česká televize both serve valid contact files after redirecting. Their files explicitly declare the [Ylah static host](https://static.ylah.ch/.well-known/security.txt) and the [Česká televize www host](https://www.ceskatelevize.cz/.well-known/security.txt), which are now listed. Skatteverket declares its existing standard URL as canonical even though it redirects to a versioned download. Crédit Mutuel Arkéa's contact file alternated between a response without an expiration and HTTP 404. Its CERT site was reachable, but no valid replacement file was verified.

The [next CI recheck](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49667455472) flagged ASN Bank's redirect. A sweep of the active listed files found 11 valid final destinations whose files explicitly declare the destination as canonical. Direct requests independently verified each destination. The catalog now uses those URLs for ASN Bank, Deliveroo, IAI, Kroo, Norkart, NOS, NPO, O2 Czech Republic, Shoptet, UWV and Wirtualna Polska. Telenor Sweden's published file was accessible and still lacked an Expires field.

## Temporary DNS failure in CI

The [canonical batch CI run](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49668527955) could not resolve Cegeka's host temporarily. All three affected URLs returned HTTP 200 on direct recheck. The checker now classifies temporary DNS failures as blocked and continues to classify a definitively unknown hostname as dead. NeoCore's old bounty page returned HTTP 404 again. Its existing historical entry is marked unknown and no published replacement was verified.

## Follow-up on jurisdictions with zero or one active entry · 2026-12-16

The follow-up reviewed Vatican City and the 16 other jurisdictions with zero or one active entry at the start.

- Armenia: [Remotely.am](https://remotely.am/security.php) publishes instructions for sending vulnerability reports. Its [terms](https://remotely.am/terms.php) identify Yerevan and Armenian jurisdiction. SESSION Vault's terms name a US operator.
- Azerbaijan: [CyberStar](https://cyberstar.az/en/security-txt) accepts vulnerability reports and offers optional credit. Its [contact page](https://cyberstar.az/en/contact) and [terms](https://cyberstar.az/az/sertler) identify Baku.
- Gibraltar: [FINBPM's disclosure policy](https://finbpm.tech/security.html) and [company information](https://www.finbpm.tech/company.html) identify the local company and a direct reporting channel.
- Liechtenstein: [LCX's public HackenProof program](https://hackenproof.com/programs/lcx) accepts reports, and its [Vaduz imprint](https://lcx.li/imprint) identifies LCX AG as operator.
- Moldova: [Web Direct's disclosure policy](https://webdirect.md/en/responsible-disclosure) and [contact file](https://webdirect.md/.well-known/security.txt) were reachable. Its [terms](https://webdirect.md/ro/terms) identify Web Direct SRL in Chișinău. The e-Vinietă policy names a Dutch operator.
