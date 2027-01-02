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

### Vatican City and remaining zero- or one-entry jurisdictions

- Vatican City: The [Vatican Library IT office](https://www.vaticanlibrary.va/en/the-library/coordination-of-it-services.html) describes its service remit and publishes general contact information. The [Pope's Worldwide Prayer Network legal notice](https://www.popesprayer.va/legal-notice-and-conditions-of-use/) identifies the Vatican City operator and describes privacy contacts. Its well-known file returned 404. Click To Pray's well-known route returned the app's HTML shell. No source expressly accepted vulnerability reports.
- Andorra: The [financial regulator's register](https://www.afa.ad/en/entitats-supervisades/entitats-financeres/entitats-bancaries/registre-dentitats-autoritzades) identified the local banks. Bank and telecom searches did not substantiate an additional published channel.
- Belarus: The targeted search for Belarus-operated disclosure and bounty programs yielded generic or foreign policies and did not establish another local operator.
- Bosnia and Herzegovina: [BH Telecom's material](https://www.bhtelecom.ba/wp-content/uploads/2024/03/Vulnerability-management-RFI.pdf) describes procurement for managing vulnerabilities. Syncode remained the verified public channel.
- Bulgaria: The indexed Psychology 101 policy lists a reporting channel, but its policy and operator pages blocked direct checks. Its operating location could not be independently established.
- Isle of Man: [Nema](https://nema.im/about) identifies a Cologne operator, [BELA](https://www.bela.im/privacy) identifies an Indian company and [Accountable](https://accountable.im/legal/privacy) identifies a US operation. The public-sector material describes incident or general concerns intake.
- Jersey: The Government of Jersey's well-known file still contains a malformed expiration. Its referenced policy route still had no substantive disclosure text. The [Jersey Cyber Security Centre newsletter](https://news.jcsc.je/p/cyberuk-special-edition) links a separate [vulnerability-reporting form](https://jcsc.je/report-a-vulnerability/). The newsletter loaded directly. The main site and form returned HTTP 429, so the centre is recorded with unknown status.
- Kosovo: Kosovo-company and government searches did not establish a distinct public vulnerability policy beyond the listed GovCERT contact.
- Monaco: CERT-MC remains the verified channel. [Telecom Design's legal notice](https://telecomdesign.com/legal-mentions/) identifies a French operator.
- Montenegro: [IRIS Technology](https://www.iristechnology.me/jordan) and [HexaPrime](https://www.hexaprime.me/contact) identify operations in Jordan and the UAE. The local leads did not establish an independent public reporting channel beyond ABIIS.
- San Marino: [Strategic's cybersecurity page](https://strategic.sm/en/cybersecurity/) describes services for clients. Its already listed contact file remains the verified reporting channel.
- Serbia: [Ras-IT's research page](https://www.ras-it.rs/research) describes the team's disclosures to other vendors. It does not publish a vulnerability intake for Ras-IT. The national CERT's incident form did not establish a distinct vulnerability reporting policy.

### Security.txt follow-up

The [baseline CI run](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49669470927) recorded zero dead links and flagged 110 files. A direct recheck found 16 files valid. The other 94 still failed the file checks or could not be fetched. The Swedish Tax Agency file redirects to a download but expressly declares the currently listed URL as canonical.

- The [Michelin CERT disclosure policy](https://cert.michelin.com/vulnerability-disclosure-policy) now links readers directly to the official reporting instructions. The [hall of fame](https://cert.michelin.com/hall-of-fame) remains linked. Michelin's former file lacked Expires and provided a bare email address instead of a Contact URI.
- [The Co-operative Bank's official form](https://www.co-operativebank.co.uk/help-and-support/fraud-and-security/responsible-security-disclosure/) remains the reporting link. The bank's duplicate contact file lacked Expires and both of its fields pointed to that same form.
- The candidate alternatives for La Poste and Manchester Airports Group still returned the contact file served as text/html. Thales's product-specific contact file did not establish a replacement for the group-wide file.

## Second pass on the single-entry jurisdictions

- Andorra: The [Tributs developer documentation](https://tributs.ad/developers/authentication) publishes an address for vulnerability reports. The [terms](https://tributs.ad/legal/terms?lang=en) identify Alastia SLU in Andorra la Vella as the operator.
- Armenia: [STP's trust centre](https://stp.am/trust/) and [canonical contact file](https://stp.am/.well-known/security.txt) explain how to report vulnerabilities. Its [contact page](https://stp.am/contact/) identifies the Yerevan office.
- Jersey: The [Jersey Cyber Security Centre announcement](https://news.jcsc.je/p/cyberuk-special-edition) returned HTTP 200 again. The [form](https://jcsc.je/report-a-vulnerability/) returned HTTP 429 on both the published hostname and its www variant. Status is unchanged.

- Bulgaria: [Geovision BG's disclosure policy](https://www.geovision.bg/bg/main/security-policy) publishes a report channel and offers public credit with permission. Its [published contact file](https://www.geovision.bg/.well-known/security.txt) passed a direct check. The [terms](https://www.geovision.bg/bg/main/terms-of-us) identify Veliko Tarnovo as the company's headquarters.
- Vatican City: The Holy See and Governorate well-known routes did not serve contact files. The [Auditor General's reporting procedure](https://press.vatican.va/content/salastampa/it/bollettino/pubblico/2024/01/24/0080/00155.html) concerns financial or administrative irregularities. It did not establish a public vulnerability-reporting channel.
- The other one-entry jurisdictions checked in this pass were Belarus, Bosnia and Herzegovina, the Isle of Man, Kosovo, Monaco, Montenegro, San Marino and Serbia. ChatBox.by publishes an internal security policy. The Ozon Belarus policy is part of the wider Ozon program, and local operation was not established. The Sarajevo public-sector material covers internal security measures. Taps.im's imprint names an Austrian operator, the Monaco-branded software lead names a US operator, and the local-language searches did not yield an independent qualified reporting channel for Kosovo, Montenegro, San Marino or Serbia. Strategic's existing San Marino file validated directly.

The [latest baseline link check](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49672762065) found zero dead links and flagged 107 contact files. Direct rechecks validated 15. No valid alternative was verified for the other 92. [Tryg's policy](https://tryg.com/en/responsible-disclosure/) gives the same contact as its file, and [The National Archives' policy](https://www.nationalarchives.gov.uk/.well-known/disclosure-policy.txt) links the same submission form as its file. Both files have malformed expiration dates, so the catalog points to the official policies. The LUMC and Groningen files are signed and still publish encryption information. The expiry metadata remains a publisher issue.

## Local-language policy sweep

Searches used terms for vulnerability reporting and coordinated disclosure in the languages of the operators. The intake and organisation were verified on first-party sites or directly on a national disclosure platform.

- Slovakia: [VNET's Slovak disclosure policy](https://www.vnet.sk/sk/spolocne/koordinovane-zverejnovanie-zranitelnosti/) and [contact page](https://www.vnet.sk/sk/kontakt/) identify its Bratislava operator and reporting channel.
- Italy: [RTA's product security page](https://www.rta.it/pages/product-security) publishes a dedicated channel for its products. The [Cold Car 3Cars EVO disclosure policy](https://www.3carsevocoldcar.it/vulnerability-disclosure-policy) and [security.txt](https://www.3carsevocoldcar.it/.well-known/security.txt) provide the service's reporting channel.
- Latvia: The national platform publishes separate current policies for the [State Revenue Service](https://cvd.cert.lv/programs/view/74), [Central Election Commission](https://cvd.cert.lv/programs/view/103) and [Latvia State Radio and Television Centre](https://cvd.cert.lv/programs/view/87). Its own CERT.LV program already has an entry.
- Greece: [Design Chama's Greek policy](https://www.chama.gr/security) and [security.txt](https://www.chama.gr/.well-known/security.txt) give the reporting address. The [legal notice](https://www.chama.gr/legal) identifies the Greek company in Keratea.
- Hungary: [RSOE's Hungarian reporting form](https://www.rsoe.hu/serulekenyseg) describes its handling of vulnerability reports.
- Serbian, Bosnian, Russian, Montenegrin, Albanian, Italian and French searches also covered Serbia, Bosnia and Herzegovina, Belarus, Montenegro, Kosovo, San Marino, Vatican City and Monaco. The strongest additional leads were localised international-group policies with unverified local operation, or government materials about internal security. No additional local intake was verified in those jurisdictions in this batch.

### Additional local-language policies

- Austria: The [National Bank's signed contact file](https://www.oenb.at/.well-known/security.txt) led to its [current German disclosure policy](https://www.oenb.at/serviceportal/responsible-disclosure). [Erste Bank und Sparkasse](https://www.sparkasse.at/sicherheitscenter/melden-von-sicherheitsluecken-und-schwachstellen) publishes a German vulnerability reporting page for the Austrian banking network.
- Estonia: [Tehisabiline](https://tehisabiline.ee/avalikustamine/) publishes coordinated disclosure instructions and names its Estonian legal entity in its [company facts](https://tehisabiline.ee/ai_info/). Aqqo's Estonian contact page names a Dutch operator.
- Armenia: [BookMap Services](https://bookmap.am/security-policy) publishes vulnerability reporting instructions in Armenian. Its [terms](https://bookmap.am/en/terms) identify Armenia as its governing jurisdiction, and it presents itself as an Armenian service based in Yerevan.
- Bulgaria: The [Actio security page](https://actio.bg/security) gives a reporting channel. Its [terms](https://actio.bg/terms) identify KarlovoTech EOOD in Plovdiv as the operator.
- Lithuania: The [Klaipėda State Seaport Authority's disclosure page](https://portofklaipeda.lt/pranesti-apie-spraga/) was readable through web search and described its reporting form. The site returned HTTP 403 on direct checks, so its status is recorded as unknown.

### Bosnian and Montenegrin reporting contacts

- Bosnia and Herzegovina: The [Doma.ba security page](https://doma.ba/en/security) asks readers to report security flaws. Its [terms](https://doma.ba/en/terms) identify ASKEM d.o.o. Sarajevo. XPay has a localised reporting policy, but it names a UAE operator.
- Montenegro: [Vidjovo's terms](https://vidjovo.me/terms) and [valid contact file](https://vidjovo.me/.well-known/security.txt) publish a security reporting address. The terms and [privacy policy](https://vidjovo.me/privacy) identify the service as Montenegrin.
- Serbia: The Cyrillic search found a reporting policy for a Belgrade personal portfolio. No organisational or service program was established from that lead.

## Country-wide local-language search

The first search pass covered all 56 country and territory headings, prioritising Vatican City and the seven jurisdictions with one active entry at the start. Results were checked against first-party policy, company and registry information.

- Isle of Man: [ConnexOS](https://www.connexos.com/about) publishes a direct security contact and its registered office. The [well-known file](https://connexos.com/.well-known/security.txt) validated.
- Jersey: [iTrackAML's acceptable use policy](https://itrackaml.com/acceptable-use) explicitly accepts reports of vulnerabilities. Its [terms](https://itrackaml.com/terms-of-service) identify iTrack Ventures Limited as a Jersey company.
- Luxembourg: [Otem](https://otem.lu/security/) accepts reports and identifies Emily Schmit Solutions SARL-S. Its [contact file](https://otem.lu/.well-known/security.txt) validated.
- Georgia: [ProAuto](https://proauto.ge/en/security) publishes its Tbilisi address and a vulnerability reporting contact in its information security policy.
- Cyprus: [EstateRadar's Greek security policy](https://estateradar.cy/el/legal/security) directs reports to its contact form. The [contact page](https://estateradar.cy/en/contact) identifies InHome Development LTD in Limassol.
- Czechia: [CypherOn's Czech policy](https://cypheron.cz/hlaseni-zranitelnosti) and [contact file](https://cypheron.cz/.well-known/security.txt) specify the reporting channel. Its [company contact page](https://cypheron.cz/kontakt) identifies its Prague address.
- United Kingdom: The [Consumer Council for Water policy](https://www.ccw.org.uk/vulnerability-reporting/) opens a dedicated HackerOne reporting form.

### Further first-party programmes and contact checks

- Belgium, Spain and France: [DIJIWEB](https://www.dijiweb.be/nl/responsible-disclosure), [ERPiA](https://erpia.es/seguridad) and [CyberHealth](https://cyberhealth.fr/securite) publish vulnerability reporting instructions in their local languages.
- Germany, Ukraine and Norway: [Axel Semrau](https://www.axelsemrau.de/security-policy), [Sterling](https://sterling.ua/security/) and [Gadder](https://gadder.no/sikkerhet) publish policies and valid security.txt files. The operator sources put them in Germany, Kyiv and Kristiansand respectively.
- Poland, Türkiye and Russia: [Komputronik](https://www.komputronik.pl/bezpieczenstwo-produktow), [DiesWeb](https://diesweb.com.tr/sorumlu-aciklama-politikasi) and [SelSup](https://selsup.ru/bug-bounty/) publish their own contact or submission channels. SelSup's policy specifies cash rewards.
- Bulgaria: [AI Fortis's Albanian disclosure policy](https://aifortis.com/sq/zbulimi-pergjegjshem/) accepts reports. Its [imprint](https://aifortis.com/en/imprint/) identifies a Bulgarian operator headquartered in Sofia.
- United Kingdom: Monzo's contact file still points to Intigriti. Its former private-known entry now links the [public program](https://app.intigriti.com/programs/monzobank/monzopublicbugbountyprogram/detail), which is marked suspended and displays monetary award terms. The publisher file still supplies a security email and encryption keys.

### Sparse jurisdictions and social-source checks

- Vatican City: Italian searches for reporting a vulnerability and enquiries about technical security yielded general contacts and unrelated reporting policies. The Reddit lead about a reported Click To Pray issue did not establish an operator-published vulnerability intake. No public channel was verified.
- Belarus, Serbia, Kosovo, Monaco and San Marino: Additional local-language searches did not substantiate another eligible local organisational reporting channel. Several apparent matches were localisation pages from foreign operators. Wavor's imprint identifies Germany, Steadnode's company information identifies South Korea, and the Albanian AI Fortis policy belongs to the Bulgarian operator above.
- X, Reddit and GitHub were checked as lead sources. Direct access to the X profile and Reddit search page was blocked. Indexed Reddit results surfaced a Vatican incident report, and GitHub made the disclose.io and bounty-targets-data repositories available. Entries were based on the reporting channel published by the organisation or its named platform.

The [baseline link report](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49751903511) recorded zero dead links and 105 file findings. On direct recheck, 15 files validated. No valid alternate was found among the remaining 90 on the publisher-declared or standard same-site paths checked.

## Targeted follow-up · Vatican City, Belarus, Kosovo, Monaco, San Marino and Serbia

The targeted pass combined Italian, Russian, Albanian, French and Serbian searches with direct reads of 55 selected public security.txt locations. It looked for operator-published reporting instructions and verified the existing listings separately.

- Vatican City: The [Governorate's IT directorate](https://www.vaticanstate.va/en/directorates/directorate-of-telecommunications-and-information-systems.html) and [digital library portal](https://digi.vatlib.it/) were reachable. Neither provided a verified public vulnerability intake. An [indexed Reddit thread about Click To Pray](https://www.reddit.com/r/pwnhub/comments/1v91ou0/vatican_click_to_pray_app_exposed_700000_users/) was an incident lead. A [public GitHub issue about the digital library](https://github.com/DDMAL/diva.js/issues/489) belonged to a third-party viewer project. X searches yielded no substantiated first-party lead and direct search access was blocked.
- Belarus: [Semeistvo.by's file](https://semeistvo.by/.well-known/security.txt) validated. [CERT.BY](https://cert.by/) publishes incident-reporting routes. The Russian-language sweep identified no verified additional Belarus-based operator with an independently published vulnerability intake. WeRent's programme identifies the operator as a Russian-accredited company.
- Kosovo: [GovCERT's file](https://govcert.rks-gov.net/.well-known/security.txt) validated. The catalogue now links the [official contact page](https://govcert.rks-gov.net/contact.php), which publishes the matching address and current encryption information. The separate [KOS-CERT form](https://kos-cert.org/kontakt?lloji=incident#formulari) describes incident reporting. It did not establish a distinct vulnerability intake.
- Monaco: The [CERT-MC site](https://amsn.gouv.mc/cert-mc) and the listed version 2.1 of its RFC 2350 remained reachable. Additional French-language company searches did not establish a second Monaco-operated programme.
- San Marino: [Strategic's file](https://strategic.sm/.well-known/security.txt) validated. Its [security services page](https://strategic.sm/en/cybersecurity/) describes services for clients. Government and university searches did not establish another public vulnerability intake.
- Serbia: The [RNIDS disclosure policy](https://www.rnids.rs/en/security-policy) remained reachable. Its separate machine-readable file reports an expiration of 1 January 2026. The listed policy remains the verified route. The [national CERT form](https://www.cert.rs/en/prijava.html) covers incidents and near misses. The Svikablovi policy directs security reports to its Dutch operator, Allekabels B.V.

The [baseline link check](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49761139835) recorded zero dead URLs and flagged 105 security.txt files. Direct rechecks validated 15, including the Swiss NCSC file after a hostname variant redirected to the existing listed address. No valid replacement URL was verified for the other 90.

### Follow-up to the targeted link check

The [targeted milestone link job](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49768472413) could not retrieve Cyberunity's contact file after a TLS alert. Both addresses worked on direct recheck. The [bare-host file](https://cyberunity.io/.well-known/security.txt) explicitly declares that address as canonical and passed a direct check. The catalogue now uses it. Eleven of the 13 newly flagged file results validated directly. ClearBank still published no expiration field, and no current group-wide replacement was verified for Thales.

## Local-language microstate follow-up · 2026-12-21

Italian searches covered Vatican City and San Marino, and French searches covered Monaco. The same pass rechecked the two uncertain Jersey entries. Checks used live HTTP responses with a browser user agent and the shared contact-file parser.

- San Marino: [Strategic's contact file](https://strategic.sm/.well-known/security.txt) still validated. The [San Marino Innovation high-tech register](https://www.sanmarinoinnovation.com/high-tech-enterprises) supplied two new operators. [Infinit AI's contact file](https://infinitai.it/.well-known/security.txt) validated, and [its site](https://infinitai.it/) identifies Infinit AI S.r.l. in Dogana. [Methody's contact file](https://www.methody.io/.well-known/security.txt) validated, and [its terms](https://www.methody.io/termini) identify Methody SRL in Domagnano with a separate UK branch. Both are listed as contact-only. [TIM San Marino's vulnerability credits page](https://www.telecomitalia.sm/corporate/vulnerability/) gives no submission address. Other bank, telecom, government and university leads had no verified intake.
- Jersey: The [Jersey Cyber Security Centre reporting page](https://jcsc.je/report-a-vulnerability/) still returned HTTP 429 to automated requests, but its readable content links a live [Microsoft Forms intake](https://forms.office.com/Pages/ResponsePage.aspx?id=Lp-rY-CPSUSrLG2YfceNakwtBEvVqvRHq-01jYWwazdUNVFVOFZRSjQ3VVVFWURIMUdOSUs2SFBMSy4u&embed=false) that returned HTTP 200 and names incidentreports@jcsc.je for Jersey. The [Government of Jersey CERT page](https://www.gov.je/StayingSafe/BeSafeOnline/ProtectYourBusinessOnline/Pages/CyberEmergencyResponseTeam.aspx) also lists that address for vulnerability disclosure. The centre's entry is now active and links the live form. The [Government of Jersey contact file](https://www.gov.je/.well-known/security.txt) is readable with Contact security@gov.je, but its Expires value of 2027-01-31T23:59:59:000z is not valid RFC 3339. Its [policy page](https://www.gov.je/Pages/DisclosurePolicy.aspx) now loads a full vulnerability disclosure policy from the [government open-data feed](https://www.gov.je/Datasets/ListOpenData?ListName=DisclosurePolicy&type=json), and the policy links the [one.gov.je report form](https://one.gov.je/service/Report_a_security_fault_on_the_website). The government entry is now active and links the policy page. The form also names incidentreports@gcsc.gg in Guernsey, so a future Guernsey centre entry should not reuse the same program_url. BDO and iTrack Ventures links still responded and needed no change.
- Vatican City: The [Vatican internet directory](https://www.vatican.va/siti_va/index_va_it.htm) lists 81 hosts. The standard well-known contact-file path returned HTTP 404 on the main sites and soft-404 HTML on the Sant'Anna and Synod sites. The [Governorate directorate page](https://vaticanstate.va/it/le-direzioni/direzione-delle-telecomunicazioni-e-dei-sistemi-informatici.html) names an internal CERT and security operations centre but publishes no reporting address. Gendarmeria addresses are emergency and command lines, ASIF and the Vatican Library give general contacts, and the external Vatican Cyber Volunteers group [announced it ceased operations](https://www.prlog.org/13161089-vatican-cyber-volunteers-cease-all-pro-bono-operations.html) on 28 July 2026. Platform rosters, disclose.io and the FIRST team directory list no Vatican programme. Direct checks on www.ior.va, www.vaticannews.va and www.osservatoreromano.va returned HTTP 403. No public vulnerability intake was verified, so the country count stays at zero and no va data file is created.
- Monaco: The [CERT-MC page](https://amsn.gouv.mc/cert-mc) and its [RFC 2350 version 2.1](https://amsn.gouv.mc/content/download/06457a597ebb9d5c854d5655ed003e54/file/20261210%20RFC%202350%20v2.1.pdf?inLanguage=fre-FR&version=12) remained the only verified channel; repeat automated requests later returned HTTP 403. [Arrêté Ministériel n° 2024-51](https://legimonaco.mc/tnc/arrete-ministeriel/2024/01-25-2024-51) assigns coordinated vulnerability disclosure to ISAC-MC within CERT-MC, with no separate public intake. A live [monaco.com disclosure policy](https://monaco.com/security) belongs to a company whose [careers page](https://www.monaco.com/careers) gives a San Francisco address. [Monaco Cyber Sécurité](https://www.monacocyber.mc/fr/mentions-legales-17) provides commercial incident response without a public vulnerability intake. No French-language search or [MonacoTech](https://monacotech.mc/communaute/) contact-file probe established another Monaco-operated channel.

## Local-language follow-up · Azerbaijan, Belarus, Bosnia and Herzegovina, Gibraltar, Iceland, Kosovo, Montenegro and North Macedonia · 2026-12-21

Local-language searches and direct public checks covered the eight undercovered jurisdictions. Checks used live HTTP responses with a browser user agent and the shared contact-file parser.

- Azerbaijan: [Azercosmos publishes a vulnerability disclosure policy](https://azercosmos.az/.well-known/security-policy.txt) with security@azercosmos.az, and its [contact file](https://azercosmos.az/.well-known/security.txt) validates. The [privacy policy](https://azercosmos.az/en/privacy-policy) identifies the space agency in Baku. [Azərlotereya's responsible disclosure policy](https://www.azerlotereya.com/mesuliyetli-aciqlama) invites reports to info@azerlotereya.com, and the [participation agreement](https://www.azerlotereya.com/ishtirak-muqavilesi) gives its Baku address. [Caspian Legal Center's contact file](https://www.caspianlegalcenter.az/.well-known/security.txt) validates, with the [legal notice](https://www.caspianlegalcenter.az/who-we-are/legal-notice) confirming the Baku firm. [Qarabug's security policy](https://qarabug.az/en/legal/security-policy) pays rewards to approved researchers for reports on the platform and offers hall-of-fame credit; its [terms](https://qarabug.az/en/legal/terms) identify Medusa Group MMC in Baku. The [Ministry of Science and Education programme](https://qarabug.az/en/programs) is listed on Qarabug; the [announcement](https://tr.linkedin.com/posts/qarabug_az%C9%99rbaycan%C4%B1n-kibert%C9%99hl%C3%BCk%C9%99sizlik-t%C9%99dqiqat%C3%A7%C4%B1lar%C4%B1-activity-7528080349520826368-ENuP) states cash rewards up to 2,133.70 AZN for critical findings and dates from November 2026. Qarabug was added as a platform in scripts/render.py. [Odlar Yurdu University's report page](https://bugbounty.oyu.edu.az/en/hesabat) now says the programme is paused, so the entry is paused. [Azercell's RFC 2350](https://www.azercell.com/en/about-us/rfc2350.html) covers incident reporting only, [CERT.AZ](https://cert.az/) has no vulnerability route, Azar belongs to a South Korean operator, BUGemot published no reachable policy and partner domains on Qarabug had no valid contact file.
- Belarus: [ArtCloud's ZuBrIQ security page](https://zubriq.ai/security) invites vulnerability reports to info@artcloud.by and states that no bug bounty is offered; the [public offer](https://zubriq.ai/oferta) identifies ArtCloud LLC in Minsk. The contact files for [1000km.by](https://1000km.by/.well-known/security.txt), [Masterdom.by](https://masterdom.by/.well-known/security.txt), [QuadroMoto](https://quadromoto.by/.well-known/security.txt) and [Strike.by](https://strike.by/.well-known/security.txt) all validate with unexpired Expires values. Their first-party pages and the Belarus tax registry identify operators in Minsk; several shop pages returned HTTP 403 to plain automated requests and were read through the browser fetcher. Strike.by expires on 1 January 2027, and its source now links the live contact page after the previously recorded URL returned HTTP 404. The [devby.io contact file](https://devby.io/.well-known/security.txt) validates, but the Minsk operator was liquidated in 2022 and no current Belarus operator was established, so the lead stays open. The [ABCP Platform policy](https://www.abcp.ru/legalinfo) shows that the matching .by shop files belong to a Russian platform operator. Platio, Lexora and hoster.by pages were internal or outbound policies, inmind.ai has a Lebanese operator, svaboda.org points to USAGM, A1 Belarus is part of the Austrian group and cert.by covers incidents only.
- Bosnia and Herzegovina: [ITO's 2026 vulnerability disclosure policy](https://ito.dev/assets/downloads/ITO_Vulnerability_Disclosure_Policy_2026.pdf) gives security@ito.dev, offers public recognition with consent and states that it is not a bug bounty; [ITO's company page](https://renata.ba/en/about-ito/) identifies IT Odjel Mostar d.o.o. in Mostar. Section 11 of [Inovado's security policy](https://www.inovado.ba/en/sigurnosna-politika) invites vulnerability reports to odoo@inovado.ba, and its [imprint](https://www.inovado.ba/en/impressum) gives the Gračanica headquarters. The [AiMED contact file](https://aimed.ba/.well-known/security.txt) validates, with the [privacy policy](https://aimed.ba/politika-privatnosti) naming CEE-MED d.o.o. in Sarajevo. [Hayat.ba's contact file](https://www.hayat.ba/.well-known/security.txt) validates, and the [publisher imprint](https://www.hayat.ba/impressum) identifies HAYAT d.o.o. Sarajevo. The [International University of Sarajevo's contact file](https://www.ius.edu.ba/.well-known/security.txt) expired on 2026-06-25 and was left out. XSEVERITY's linked policies returned 404, CSEC and CERT RS publish incident routes only, Protocore belongs to a Cyprus operator, Delta.school to a Dutch operator, HotelSync to an Estonian operator, OLX to its group programme and Lulu Gold's file lacks Expires.
- Gibraltar: [BetVictor's contact file](https://www.betvictor.com/.well-known/security.txt) publishes infosec@betvictor.com with a PGP key, and the [BVGroup statement](https://www.bv-group.com/modernslaverystatement/) says the group is headquartered and incorporated in Gibraltar. [DarkProtect's trust centre](https://trust.csfaas.com/#disclosure) invites reports to support@csfaas.com, and [Darkprotect GIB Limited](https://darkprotect.com/) is registered in Gibraltar as company 125185; its [contact file](https://www.csfaas.com/.well-known/security.txt) validates. [Damex's contact file](https://damex.io/.well-known/security.txt) validates, and the [regulatory disclosures](https://damex.io/regulatory-disclosures) identify Digital Asset Management Ltd in Gibraltar. [Gexiro Global Enterprises' ChimeraScope policy](https://chimerascope.com/en/vulnerability-disclosure-policy) acknowledges researchers and states that it runs no paid bounty, and the [imprint](https://chimerascope.com/en/imprint) places the operator in Gibraltar. GIBP's operator is registered in England and Wales, Evoke, 888, William Hill, Lottoland and Gibtelecom published no verified Gibraltar intake, licensed banks had no contact files, Kindred's programme belongs to Malta, Sky Bet's to the United Kingdom, tombola and Gibraltar Messenger use expired files and LMAX's file lacks Expires.
- Iceland: [Íslandsbanki's contact file](https://www.islandsbanki.is/.well-known/security.txt) publishes secops@islandsbanki.is, links [Defend Iceland's report page](https://defendiceland.is/en/report-a-vulnerability/) and an [acknowledgement page](https://www.islandsbanki.is/en/article/thanks). [indó's responsible disclosure policy](https://indo.is/en/documents/responsible-disclosure) gives pwned@indo.is and offers a hall-of-fame place and merchandise. [GRID's security page](https://grid.is/security) and [contact file](https://grid.is/.well-known/security.txt) give security@grid.is. [Controlant's contact file](https://www.controlant.com/.well-known/security.txt) validates, and its [terms](https://www.controlant.com/terms-of-use) identify the Icelandic company. [Prod's security page](https://prod.is/oryggi) and [contact file](https://prod.is/.well-known/security.txt) give hjalp@prod.is. [Atlas Cloud's trust centre](https://trust.atlascloud.is/) links its [disclosure policy on Defend Iceland](https://vdp.defendiceland.is/disclosure-policy/atlas), [Fenris Creations' site](https://fenris.com/faq) links its [VDP](https://vdp.fenris.com/) and its [EVE Online contact file](https://www.eveonline.com/.well-known/security.txt), [Heilbrigðisstofnun Suðurlands](https://island.is/s/hsu) links its [disclosure policy](https://vdp.defendiceland.is/disclosure-policy/heilbrigdisstofnun-sudurlands) and [Innnes's policy index](https://innnes.is/fyrirtaekid/stefnur) links its [Hackpod VDP page](https://vdp.hackpod.com/is/disclosure-policy/innnes). [Smart Guess](https://bugcrowd.com/engagements/envision-ehf) runs a paid Bugcrowd Atlassian Marketplace programme with 48 rewarded reports and an average payout of $242.85. Síminn's contact file now validates with an expiry in 2030, so its unknown status was removed. JBT Marel's programme belongs to a US-headquartered group, Panascais names a New York operator and lacks Expires, cfg.is publishes no legal entity, DID.is, xox.is and elysian.is belong to US operators, Clipperz to Italy and Delta.school to the Netherlands; Alvotech lists a registered head office in Luxembourg and Landsbankinn published only an agreement announcement.
- Kosovo: [IPKO's IT security officer page](https://www.ipko.com/en/private/contact-of-the-it-security-officer/) asks readers to report discovered vulnerabilities to itsecurity@ipko.com and gives its main office in Pristina. [Telekom Slovenije's notice](https://www.telekom.si/en/about-us/investor-relations/public-releases/merger-of-the-subsidiary-siol-prishtina-llc-into-the-subsidiary-ipko-telecommunications-llc) identifies IPKO Telecommunications LLC as its Kosovo subsidiary. KOS-CERT publishes incident intake only, Vala, KEDS and KESCO had no contact file, the banks, IT firms and public bodies checked had no verified intake, and Kodvalley's policy belongs to a Lithuanian operator.
- Montenegro: [CdM's contact file](https://www.cdm.me/.well-known/security.txt) publishes webmaster@cdm.me and expires in 2031, and the [imprint](https://www.cdm.me/impressum) identifies CDM d.o.o. in Podgorica. [MNTech's contact file](https://mntech.me/.well-known/security.txt) publishes kontakt@mntech.me and expires on 2027-08-10, and its [operator page](https://obveznik.me/kontakt) names MNTech d.o.o. in Montenegro. payed.me belongs to a UK operator, secuur.me to a US operator, axians.me to a French group, one.me to a Danish operator, doMEn published no intake, CIRT.ME and ASB publish incident routes only, and CyHub lists no legal entity or address.
- North Macedonia: [MKD-CIRT's national CVD portal](https://cvd.mkd-cirt.mk/mk/report) accepts vulnerability reports directly, so MKD-CIRT's program link now points there. [SONK's contact file](https://sonk.org.mk/.well-known/security.txt) publishes websec@sonk.org.mk and links its [security policy](https://sonk.org.mk/en/security-policy/), and the [contact page](https://sonk.org.mk/kontakt/) places its office in Skopje. [Finelevate's contact file](https://finelevate360.com/.well-known/security.txt) publishes info@finelevate360.com and expires on 2027-11-04, with the [privacy policy](https://finelevate360.com/en/privacy) naming FINELEVATE DOOEL in Skopje. [IT.mk's reporting page](https://it.mk/prijavi-bug/) accepts bug and vulnerability reports for IT.mk and IWM Network services, and the [terms](https://it.mk/uslovi-za-koristenje/) identify IWM Network DOOEL in Skopje; direct automated checks get HTTP 403, so the entry stays unknown. zeroday.mk belongs to a private individual, Wavor to a German operator, Wizia to a Bulgarian operator, Nexus to a UK operator, Epiroc to Sweden, Xylem to the United States, Anthura to the Netherlands, Zero Science Lab's policy is outbound only, MCSU published no intake and MASIT member sites belong to foreign operators.

## Local-language follow-up · Armenia, Croatia, Greece, Guernsey, Hungary, Isle of Man, Lithuania, Malta, Moldova, Romania, Russia and Serbia · 2026-12-24

Local-language searches and direct public checks covered the twelve undercovered jurisdictions. Checks used live HTTP responses with a browser user agent and the shared contact-file parser.

- Armenia: [AM-CERT's RFC 2350](https://am-cert.am/files/AM-CERT_RFC2350_EN.pdf) accepts vulnerability reports and its [contact details](https://am-cert.am/en/contact-details) publish cert@am-cert.am; the published contact file is expired. [KERI.AM's security page](https://keri.am/en/security) and [contact file](https://keri.am/.well-known/security.txt) give security@keri.am, and its [terms](https://keri.am/en/terms) identify AREVIAN TECHNOLOGIES LLC in Tsaghkadzor. [CarFix.am's security page](https://carfix.am/security) gives security@carfix.am, and [WORX](https://worx.am/) identifies the Yerevan operator. [AREVIA AI's trust centre](https://areviaai.net/en/trust) and [contact file](https://areviaai.net/.well-known/security.txt) give security@areviaai.net, with the [contact page](https://areviaai.net/en/contact) naming AREVIA AI LLC in Yerevan.
  - The contact files for [CySec LLC](https://cysec.am/.well-known/security.txt) and [Prom-Test](https://promtest.am/.well-known/security.txt) validate, with the [company page](https://cysec.am/en/pages/about.html) and [laboratory contacts](https://www.promtest.am/contact) placing them in Yerevan.
  - Masi.am has a policy but its domain is NXDOMAIN, Huntflow's pages also name a US entity, InlineShield's legal details are pending, AgentID Registry's legal page is marked draft, TOR Software lists a Finnish group headquarters, and BugBounty.am had no public programs.
- Croatia: [BUBA Usluge's Aegis policy](https://aegis.hr/security) and [contact file](https://aegis.hr/.well-known/security.txt) give noc@bu.hr and identify BUBA Usluge d.o.o. in Križ. [Ctrl Alt Grow's policy](https://ctrlaltgrow.hr/security) and [contact file](https://ctrlaltgrow.hr/.well-known/security.txt) give security@ctrlaltgrow.hr, offer a Hall of Fame and identify the Split company. [Norvexis Technologies' APROVEX policy](https://www.aprovex.ai/responsible-disclosure/) and [contact file](https://www.aprovex.ai/.well-known/security.txt) identify the Rijeka operator and state that no bug bounty is offered. [NCSC-HR's reporting page](https://ncsc.hr/hr/prijava-ranjivosti) accepts anonymous vulnerability reports by email.
  - The contact files for [Kompare online](https://kompare.hr/.well-known/security.txt), [MagMe Media](https://magme.hr/.well-known/security.txt) and [ZOOCITY](https://www.zoocity.hr/.well-known/security.txt) validate, with their [company details](https://kompare.hr/o-nama/poslovni-podaci/), [terms](https://magme.hr/uvjeti-koristenja/) and [operator terms](https://www.zoocity.hr/opci-uvjeti/) placing them in Rijeka and Zagreb.
  - Infobip's parent is registered in the United Kingdom and its group policy is a UK lead, Microblink's parent is in the United States, MediaLive's contact file is expired, GRAWE Hrvatska uses an Austrian group policy and the other Croatian banks, telcos and public bodies checked had no verified vulnerability intake.
- Greece: [Skroutz runs a public managed Bugcrowd bounty](https://bugcrowd.com/engagements/skroutz), with the [corporate page](https://corporate.skroutz.gr/en) placing Skroutz S.A. in Athens.
  - [Aegean Airlines' HackerOne VDP](https://hackerone.com/aegean_airlines_vdp) offers public thanks and no cash, and the [imprint](https://en.aegeanair.com/imprint) identifies the Athens company.
  - [Elvictor's security policy](https://www.elvictor.com/site/legal/security.html) accepts reports at security@elvictorgroup.com, and the [legal notice](https://www.elvictor.com/site/legal/legal-notice.html) places the operational Greek subsidiary in Vari.
  - [AegisCyber's policy](https://aegiscyber.gr/en/security) and [contact file](https://aegiscyber.gr/.well-known/security.txt) give security@aegiscyber.gr, with its [about page](https://aegiscyber.gr/en/about) placing the company in Crete.
  - [Novus Digital's Kiros policy](https://kiros.gr/security/) gives contact@kiros.gr, and its [terms](https://novusdigital.gr/en/terms/) place NOVUS DIGITAL in Volos.
  - [Rythmisis's policy](https://rythmisis.gr/%CF%80%CE%BF%CE%BB%CE%B9%CF%84%CE%B9%CE%BA%CE%B7/%CE%B1%CF%83%CF%86%CE%B1%CE%BB%CE%B5%CE%B9%CE%B1%CF%82-%CE%B9%CF%83%CF%84%CE%BF%CF%80%CE%BF%CF%85/) and [contact file](https://rythmisis.gr/.well-known/security.txt) give security@privacytechnologies.co for the Athens non-profit.
  - The contact files for [Ergobyte](https://www.galinos.gr/.well-known/security.txt), [Hellenic Railways](https://www.hellenicrailways.gr/.well-known/security.txt), [Phaistos Networks](https://www.bestprice.gr/.well-known/security.txt), the [City of Athens](https://www.cityofathens.gr/.well-known/security.txt) and [EWORX](https://www.eworx.gr/.well-known/security.txt) validate, with their terms, company pages or privacy notices placing them in Thessaloniki, Athens, Moires, Athens and Chalandri.
  - Vendora's policy belongs to a Dutch operator, Masoutis's contact file expired in 2025, Taxheaven's file was not readable by the shared parser, Orfium is US-headquartered with an expired file, the Bank of Greece and Alpha Bank HackerOne pages are unaffiliated directory stubs, and the other Greek banks, telcos and public bodies checked had no verified intake.
- Guernsey: The [Guernsey Cyber Security Centre's reporting page](https://gcsc.gg/report-a-vulnerability/) links the live [Microsoft Forms intake](https://forms.office.com/Pages/ResponsePage.aspx?id=Lp-rY-CPSUSrLG2YfceNakwtBEvVqvRHq-01jYWwazdUNVFVOFZRSjQ3VVVFWURIMUdOSUs2SFBMSy4u&embed=false) shared with Jersey, and the [Government of Guernsey page](https://www.gov.gg/gcsc) confirms the Bailiwick team; direct requests to the centre's site return HTTP 429.
  - [The Chain Limited's security policy](https://chainci.com/security-policy.txt) and [contact file](https://chainci.com/.well-known/security.txt) give tclsecurity@chainci.com, and its [privacy notice](https://chainci.com/privacy) identifies the Guernsey company. The [ODPA security policy](https://www.odpa.gg/security-policy) and [contact file](https://www.odpa.gg/.well-known/security.txt) give securityalerts@odpa.gg, with the [about page](https://www.odpa.gg/about-odpa) placing the authority in St Peter Port.
  - BDO Guernsey uses the existing Jersey BDO policy, NatWest International is a Jersey entity under the UK group programme, JT Global is Jersey-based, UK Cyber Defence is registered in England, and Specsavers, Sure, Guernsey Post and the other local operators checked had no verified vulnerability intake.
- Hungary: [Airmatic Kft.'s reporting page](https://airmatic.hu/security-vulnerability-reporting/) publishes a dedicated vulnerability reporting form and response targets, and the [home page](https://airmatic.hu/) places the company in Kecskemét.
  - [Makay Kiberbiztonsági Kft.'s policy](https://makay.net/vdp-vulnerability-disclosure-policy) and [about page](https://makay.net/rolunk) give info@makay.net and place the company in Budapest.
  - [TOPiN-HUB Kft.'s disclosure policy](https://topin.cloud/legal/TOPiN_Responsible_Disclosure_Policy_v1.pdf) and [terms](https://topin.cloud/legal/TOPiN-Cloud_ASZF_v2.pdf) identify the Csomád operator and state that no formal bug bounty is offered.
  - [Imagináció Mérnökiroda's policy](https://www.imagmernok.hu/biztonsag), [contact file](https://www.imagmernok.hu/.well-known/security.txt) and [company page](https://www.imagmernok.hu/cegunkrol) give security@imagmernok.hu and place the company in Székesfehérvár.
  - [Avenir Facility Management's policy](https://www.afm.hu/en/responsible-disclosure), [contact file](https://www.afm.hu/.well-known/security.txt) and [imprint](https://www.afm.hu/en/impresszum) place the company in Budapest and give security@afm.hu.
  - The contact files for [SkyLine-Computer](https://skylc.hu/.well-known/security.txt) and [QuoteForge](https://gridex.ai/quoteforge/en/legal/vulnerability-disclosure) validate, with the [imprint](https://skylc.hu/impresszum/) and [privacy notice](https://gridex.ai/quoteforge/hu/legal/privacy) placing their operators in Kecskemét and Pécs. The [National Cyber Security Institute's intake page](https://nki.gov.hu/intezet/tartalom/incidens-bejelentes/) invites incident and vulnerability reports.
  - KDB Bank's reporting page covers fraud and abuse, OTP Bank's HackerOne page is an unaffiliated stub, Antavo states that it does not accept external reports, Tresorit belongs to Switzerland, and the other Hungarian banks and localized foreign policies checked did not establish local vulnerability intake.
- Isle of Man: [GGPoker's self-hosted bug bounty](https://ggpoker.com/ggpoker-bug-bounty-program/) pays USD 100 to USD 50,000 and offers public recognition, and the [operator terms](https://ggpoker.com/terms-conditions/) identify GG International Limited in Douglas.
  - [EnjoyGaming's security policy](https://enjoygaming.com/.well-known/security-policy.txt) and [contact file](https://enjoygaming.com/.well-known/security.txt) give security@enjoygaming.com, and its [privacy policy](https://enjoygaming.com/privacy-policy) identifies the Douglas company.
  - [locked.im's policy](https://locked.im/security-policy) and [contact file](https://locked.im/.well-known/security.txt) give security@locked.im, and the [terms](https://locked.im/terms.html) identify Aspen Meridian Limited in Castletown.
  - The [Omega IT contact file](https://omegait.im/.well-known/security.txt) validates, and its [terms](https://omegait.im/terms) place the company in Douglas.
  - Playtech's group is headquartered in the UK and has no published vulnerability policy, PokerStars published no intake, Kape is listed under the UK, the government cyber forms cover incidents and outbound scanning, and Manx Telecom, Continent 8, CoinCorner and the other local operators checked had no verified vulnerability intake.
- Lithuania: [Bitė Group's disclosure policy](https://www.bite.lt/atsakingas-atskleidimas) and [contact file](https://www.bite.lt/security.txt) cover Bitė Lietuva and Bite Latvia with rewards in euro or shop vouchers, and the [group page](https://www.bitegroup.net/group/about) places its headquarters in Vilnius.
  - [SEB bankas's policy](https://www.seb.lt/en/vulnerability-reporting) accepts reports at vulnerability.reporting@seb.lt, with the [contacts](https://www.seb.lt/en/contacts) identifying AB SEB bankas in Vilnius.
  - [Litgrid's policy](https://www.litgrid.eu/en/responsible-disclosure-of-vulnerabilities-in-information-systems) gives incidentai@litgrid.eu for the Vilnius operator.
  - [Teltonika Telematics' cybersecurity centre](https://www.teltonika-gps.com/support/cybersecurity-center) gives telematics.security@teltonika.lt, with [contacts](https://www.teltonika-gps.com/about-us/contacts) placing UAB Teltonika Telematics in Vilnius.
  - [Oxylabs's policy](https://oxylabs.io/legal/vulnerability-disclosure-policy) pauses full-scope reports and accepts critical issues at security@oxylabs.io; its [general conditions](https://oxylabs.io/legal/oxylabs-general-conditions) identify the Vilnius company.
  - [Komerza's policy](https://komerza.com/legal/security) offers discretionary bounties and public credit, with [legal information](https://komerza.com/legal) naming UAB Komerza in Vilnius. [CYBORA's bounty policy](https://cybora.tech/resources/bug-bounty-program) and [contact file](https://cybora.tech/.well-known/security.txt) pay EUR 10 to EUR 1,000, and [contacts](https://cybora.tech/contacts) place the company in Vilnius.
  - [NOD Baltic's policy](https://nodbaltic.com/bug-bounty-bug-bounty-programa/) offers discretionary payouts, and its [privacy policy](https://nodbaltic.com/privatumo-politika/) identifies the Vilnius company.
  - [RelyShield's policy](https://relyshield.com/vulnerability-disclosure/), [contact file](https://relyshield.com/.well-known/security.txt) and [legal notice](https://relyshield.com/lt/impressum/) give security@relyshield.com and place Relyshield UAB in Klaipėda. [Aldarna's policy](https://www.aldarna.lt/en/security.html) and [contact file](https://www.aldarna.lt/.well-known/security.txt) identify Aldarna MB in Kaunas district.
  - [CyberMind's policy](https://cybermind.lt/security/disclosure-policy.html) and [contact file](https://cybermind.lt/.well-known/security.txt) offer public recognition for the Kaunas company. [Edukamentas's policy](https://edukamentas.lt/saugumas) gives labas@edukamentas.lt, and its [terms](https://edukamentas.lt/en/tos) identify MB Uncascade in Vilnius.
  - The contact files for [IThink](https://ithink.lt/.well-known/security.txt), [MAXIMA LT](https://www.maxima.lt/.well-known/security.txt) and [Ignitis](https://ignitis.lt/security.txt) validate, with the trust page, [company contacts](https://www.maxima.lt/en/contacts-and-details) and [group contacts](https://ignitisgrupe.lt/kontaktai) placing them in Vilnius. PDVS's version 3 policy now offers rewards up to EUR 2,000, so its entry is now a bug bounty and its [contact file](https://pdvs.lt/.well-known/security.txt) validates.
  - Bankera's website agent is Era Finance Ltd in Malta and is listed there; Surfshark belongs to the Netherlands, TV3 Group lists its headquarters in Riga, Azora Lab is an individual activity, Swedbank and Tele2 use Swedish group policies, Luminor belongs to Estonia, and NKSC and the Klaipėda port policy pages still return HTTP 403.
- Malta: The [FDJ United YesWeHack programme](https://yeswehack.com/programs/fdj-united-online-betting-gaming-bug-bounty-program) covers former Kindred brands including Unibet, Maria Casino, Vlad Cazino and 32Red; it is filed under France because the programme is branded FDJ United and the [FDJ United legal notice](https://www.fdjunited.com/legal-notice/) places the publisher in Boulogne-Billancourt.
  - [Aloaha Limited's CodeB policy](https://www.codeb.io/security.html) and [contact file](https://www.codeb.io/.well-known/security.txt) give info@codeb.io, and the [imprint](https://aloaha.com/imprint.html) places the company in Pembroke.
  - [Kalit AI's policy](https://kalit.ai/security) gives security@kalit.ai and offers swag and a public thank-you, with its [about page](https://kalit.ai/about) naming Merkle Tech Labs LTD in Naxxar.
  - [Bookify Malta's policy](https://bookify.mt/legal/vulnerability-disclosure/) gives legal@bookify.mt, and its [terms](https://bookify.mt/terms/) identify Christian Azzopardi trading as Bookify Malta in Gozo.
  - [Bankera's bug bounty](https://bankera.com/bug-bounty/) and [contact file](https://bankera.com/.well-known/security.txt) pay up to USD 15,000, with the [Trust Center](https://bankera.com/trust-center) saying Era Finance Ltd manages Bankera services as a registered agent of Pervesk UAB and points to the bug bounty, and the [terms](https://bankera.com/terms-and-conditions/) placing Era Finance Ltd in Gzira, Malta.
  - [LeoVegas's disclosure policy](https://help.leovegas.com/hc/en-gb/articles/360011126240--What-should-I-do-if-I-discover-a-security-flaw-on-your-site) gives security.disclosure@leovegas.com and no rewards; direct requests return HTTP 403, so its status stays unknown, and the [terms](https://www.leovegas.com/en-row/terms) identify LeoVegas Gaming Plc in Sliema. Aftermath's [contact file](https://aftermath.mt/.well-known/security.txt) now validates and is linked.
  - CSIRTMalta and MITA keep unknown status because their policy PDFs still return HTTP 403.
  - Betsson publishes only a closed programme summary, GO describes an internal ISMS, Times of Malta's bug form is technical support, and the other Maltese banks, telcos and localized foreign policies checked did not establish local vulnerability intake.
- Moldova: [Moldtelecom's reporting page](https://www.moldtelecom.md/ro/infractiune/) invites vulnerability and security incident reports and gives soc@moldtelecom.md, with the [state company register](https://app.gov.md/companies/moldtelecom/) placing SA Moldtelecom in Chișinău.
  - [ASSI's policy](https://assi.md/en/legal/disclosure/) accepts reports for assi.md and IRIS and offers credit after a fix, and its [contacts](https://assi.md/en/contact/) place the student association at the Technical University of Moldova.
  - The contact files for [Invitro Diagnostics](https://www.invitro.md/.well-known/security.txt), [NewsMaker](https://newsmaker.md/.well-known/security.txt), [NeoComputer](https://neocomputer.md/.well-known/security.txt) and [WebSupport](https://websupport.md/.well-known/security.txt) validate, with the [accreditation register](https://acreditare.md/register/lm-invitro-diagnostics-srl/), [editorial contacts](https://newsmaker.md/ro/contacte), [terms](https://neocomputer.md/terms-conditions) and [privacy policy](https://websupport.md/en/privacy-policy) placing their operators in Chișinău.
  - Moldova's new national vulnerability disclosure platform had not been published, CERT-GOV-MD and STISC publish incident routes only, md-5.com and instruction.md do not identify a legal operator and address, and the remaining generic or personal contact files and foreign localized policies were left out.
- Romania: [Superbet's HackerOne programme](https://hackerone.com/superbet) is a public paid bounty covering superbet.ro, maxbet.ro and napoleongames.ro, and its [operator file](https://superbet.ro/llms.txt) gives the Bucharest branch details and the Malta-registered licence holder.
  - [DIGI Communications' Intigriti VDP](https://app.intigriti.com/programs/digi/digi-vdp/detail) is public and covers the group's Romanian, Portuguese, Italian, Belgian and Spanish brands, with the [Romanian policy page](https://www.digi.ro/responsible-disclosure) at the Bucharest operator.
  - [DNSC's coordinated vulnerability disclosure page](https://www.dnsc.ro/pagini/CVD) accepts reports at cvd@dnsc.ro; its valid [contact file](https://www.dnsc.ro/.well-known/security.txt) is listed because the policy page returned HTTP 403 to plain automated requests. [Loteria Română's policy PDF](https://www.loto.ro/storage/2025/07/Politica-de-divulgare-vulnerabilitati.pdf) gives security@loto.ro. [Bucharest city hall's policy](https://www.pmb.ro/interes-public/menu-page/cvd) and [contact file](https://www.pmb.ro/.well-known/security.txt) give site.security@pmb.ro.
  - The [VITAL S.A. policy](https://vitalmm.ro/ro/informatii-publice/divulgare-vulnerabilitati) and [contact file](https://vitalmm.ro/.well-known/security.txt) give securitate@vitalmm.ro for the Baia Mare operator.
  - [CAI Technology's Auditope policy](https://auditope.com/legal/vdp) and [contact file](https://auditope.com/.well-known/security.txt) give a Hall of Fame and swag, with its [privacy notice](https://auditope.com/legal/privacy) identifying the Bucharest company; its [Sport365 policy](https://sport365.app/en/vdp) has the same rewards and a [legal notice](https://sport365.app/legal-notice) naming CAI Technology.
  - [certSIGN's cyberTENANT policy](https://cybertenant.ro/en/security/) and [contact file](https://cybertenant.ro/.well-known/security.txt) give cybertenant@certsign.ro, with [contacts](https://www.certsign.ro/ro/contact/) placing certSIGN in Bucharest.
  - [Zero Day Technologies' policy](https://zer0day.ro/security) and [contact file](https://zer0day.ro/.well-known/security.txt) give security@zer0day.ro, and its [terms](https://zer0day.ro/en/terms-and-conditions) identify the Bucharest company. [DeBuget's policy](https://debuget.ro/security) and [contact file](https://debuget.ro/.well-known/security.txt) give security@debuget.ro for FAINTECH SOLUTIONS.
  - The contact files for [eJobs](https://ejobs.ro/.well-known/security.txt), [Imobiliare.ro](https://www.imobiliare.ro/.well-known/security.txt), [LIBRIS](https://www.libris.ro/.well-known/security.txt) and [Romgaz](https://romgaz.ro/.well-known/security.txt) validate, with their [terms](https://www.ejobs.ro/termeni), [terms](https://www.imobiliare.ro/termeni-si-conditii), [contacts](https://www.libris.ro/contact) and [contacts](https://www.romgaz.ro/en/contact-us) placing their operators in Bucharest, Timișoara, Brașov and Mediaș.
  - Banca Transilvania keeps unknown status because its policy and contact file return HTTP 403, tbi bank belongs to Bulgaria, Mogo belongs to Latvia, Lumos Studio is an unregistered individual, and the remaining foreign group policies and unregistered developer leads were left out.
- Russia: Public platform programmes verified on [Standoff 365](https://bugbounty.standoff365.com/en-US/programs/ozon) cover [Ozon](https://bugbounty.standoff365.com/en-US/programs/ozon) up to RUB 1,000,000, [Wildberries](https://bugbounty.standoff365.com/en-US/programs/wildberries) up to 500,000, [Cloud.ru](https://bugbounty.standoff365.com/en-US/programs/cloud_ru) up to 400,000, [Magnit](https://bugbounty.standoff365.com/en-US/programs/magnit) up to 250,000, [hh.ru](https://bugbounty.standoff365.com/en-US/programs/hh) up to 500,000, [Innostage](https://bugbounty.standoff365.com/en-US/programs/innostage), [Jet Infosystems](https://bugbounty.standoff365.com/en-US/programs/jetinfosystems) up to 500,000, [ATI.SU](https://bugbounty.standoff365.com/en-US/programs/ati_su) up to 250,000, [YooMoney](https://bugbounty.standoff365.com/en-US/programs/yoomoney) up to 400,000 and [BCS Bank](https://bugbounty.standoff365.com/en-US/programs/bcs-bank) up to 250,000.
  - [BI.ZONE Bug Bounty](https://bugbounty.bi.zone/companies/avito/main) lists [Avito](https://bugbounty.bi.zone/companies/avito/main) up to RUB 1,000,000, [Sberbank Online](https://bugbounty.bi.zone/companies/sberbank-online/main) up to 500,000, [Beget](https://bugbounty.bi.zone/companies/beget/main) up to 400,000, [TIMEWEB](https://bugbounty.bi.zone/companies/timeweb/main) up to 500,000, [CloudPayments](https://bugbounty.bi.zone/companies/cloudpayments/main) up to 600,000 and the [Gosuslugi programme](https://bugbounty.bi.zone/companies/fgis-epgu/main) up to 1,000,000.
  - Operator details were verified on the [Ozon help page](https://docs.ozon.ru/common/my-settings/bezopasnost/bugbounty/), [Wildberries agreement](https://digital.wildberries.ru/info/agreement), [Cloud.ru contacts](https://cloud.ru/contacts), [Magnit contacts](https://www.magnit.com/ru/contacts), [hh.ru terms](https://hh.ru/terms), [Innostage details](https://innostage-group.ru/company/requisites), [Jet about page](https://jet.su/about), [ATI.SU details](https://ati.su/policies/requisites), [BCS details](https://bcs-bank.ru/about-requisites), [YooMoney legal details](https://yoomoney.ru/document/rekviziti-ooo-nko-yoomoney?lang=ru), [Avito contacts](https://www.avito.ru/legal/contacts), [Sber group list](https://bugbounty.bi.zone/companies/sberbank/group), [Beget details](https://beget.com/ru/details), [TIMEWEB contacts](https://timeweb.com/ru/contacts), [CloudPayments contacts](https://cloudpayments.ru/contacts), the [Ozon bug bounty help](https://docs.ozon.ru/common/my-settings/bezopasnost/bugbounty/) and the [Ministry page](https://digital.gov.ru/activity/kiberbezopasnost/bagbaunti-minczifry).
  - [Kaspersky's policy](https://support.kaspersky.com/vulnerability/report-a-vulnerability/12429) gives Vulnerability@kaspersky.com and a paid Yogosha programme, while its HackerOne page is closed; the [legal page](https://www.kaspersky.ru/legal) places AO Kaspersky Lab in Moscow and the support article can redirect to the regional support home.
  - [RuDesktop's policy](https://rudesktop.ru/security/disclosure) and [contact file](https://rudesktop.ru/.well-known/security.txt), [Domodedovo's policy](https://dme.ru/security/disclosure-policy/) and [contact file](https://dme.ru/.well-known/security.txt), [MTS Link's self-hosted bounty](https://bugbounty.mts-link.ru/) pays RUB 1,000 to RUB 100,000 at security@webinar.ru, and [TeamHero's policy](https://teamhero.ru/vulnerability-disclosure-policy) and [contact file](https://teamhero.ru/.well-known/security.txt) were also verified, with their operator pages placing them in Moscow, Moscow Oblast and Saint Petersburg.
  - T-Bank, Positive Technologies, Tochka Bank and Alfa-Bank publish public programmes, but their official sites fail the repository link checker's TLS verification and were left out pending a reachable official URL; MOEX's policy also failed TLS verification. esimka.ru names conflicting Kyrgyz and Russian operators, RIOPASS and Netgap give no legal entity, MTS, MegaFon, Beeline, VTB and Gazprombank published no verified vulnerability intake, and Sber, T-Bank and VK subprogrammes were left under their group entries.
- Serbia: [ALTA banka's contact file](https://altabanka.rs/.well-known/security.txt) validates and publishes infosec@altabanka.rs, with the [business conditions](https://altabanka.rs/static/uploads/2026/03/General-business-conditions-for-the-payment-services-provision.pdf) identifying the Belgrade bank.
  - [B4B's policy](https://www.b4b.rs/sr/security/) gives security@b4b.rs, and its [company page](https://www.b4b.rs/who-we-are/) places the operator in Serbia.
  - [BSC IT Solutions' security policy](https://bscsolutions.rs/information-security-policy) asks for reports at office@bscsolutions.rs, with [contacts](https://bscsolutions.rs/contact/) identifying the Zrenjanin company.
  - [BrzNet's reporting page](https://brznet.rs/prijavljivanje-propusta) gives info@brznet.rs, and its [privacy policy](https://brznet.rs/privatnost) places the operator in Belgrade.
  - [Centar za sigurniji internet's policy PDF](https://csi.org.rs/wp-content/uploads/2026/04/Politika-sigornosti-i-prijave-ranjivosti.pdf) gives kontakt@csi.org.rs, and its [about page](https://csi.org.rs/o-nama) places the association in Belgrade.
  - [mBrainTrain's policy](https://mbraintrain.com/security-policy) and [contact file](https://mbraintrain.com/.well-known/security.txt) give support@mbraintrain.com, with its [privacy policy](https://mbraintrain.com/company-privacy-policy) placing the company in Belgrade.
  - [MeteorIT's security page](https://meteorit.rs/security) gives ai@meteorit.rs, and its [imprint](https://meteorit.rs/imprint) identifies the Belgrade company.
  - [Privredna.rs's policy](https://www.privredna.rs/pravni/bezbednost) gives office@privredna.rs, and its [contacts](https://www.privredna.rs/kontakt) identify PRAVNA DOO in Pančevo.
  - Astrospoj's valid contact file names no operator, Market Parket was left out because its site appears compromised, RAF's contact file expired, A1, Schrack and Daikin use group policies already listed elsewhere, CERT.rs publishes incident routes only, and the other Serbian banks, telcos, insurers, universities and public bodies checked had no verified vulnerability intake.

## Fifteen-jurisdiction follow-up · Andorra, Liechtenstein, San Marino, Kosovo, Albania, Bulgaria, Cyprus, Faroe Islands, Georgia, Jersey, Kazakhstan, Luxembourg, Montenegro, North Macedonia and Slovakia · 2026-12-24

Live checks covered the fifteen undercovered jurisdictions. Checks used live HTTP responses with a browser user agent and the shared contact-file parser. Of 204 saved research URLs, 194 returned HTTP 200 and 10 were blocked or timed out; none were dead. All listed contact files validated except Becser's, which expired on 2026-10-26. Entries whose main page or policy is blocked to automated requests keep `status: unknown` with a comment.

- Andorra: [AndCompta's security page](https://andcompta.ad/en/seguretat) gives security@andcompta.ad, and the [contact page](https://andcompta.ad/en/contacte) places the software company in Andorra. The validated contact files for [Qubit Technologies](https://qbt.ad/.well-known/security.txt), [Naturland](https://naturland.ad/.well-known/security.txt), [Nexe Labs](https://nexe.ad/.well-known/security.txt) and [Emindset Law](https://www.emindsetlaw.com/.well-known/security.txt) expire on 2027-05-29, 2027-10-22, 2027-05-01 and 2027-10-27. Their [site](https://qbt.ad/en/), [legal notice](https://web.naturland.ad/en/legal-notice), [legal notice](https://nexe.ad/en/legal-notice/) and [legal notice](https://www.emindsetlaw.com/aviso-legal) identify the operators. [Becser's contact file](https://becser.ad/.well-known/security.txt) expired on 2026-10-26, so its entry is unknown. Kerbax was left out because its incorporation was not complete.
- Liechtenstein: [LLB's public GObugfree VDP](https://app.gobugfree.com/public/engagements/llb/llb-vdp) offers platform recognition only, and its [invitation-only GObugfree programme](https://app.gobugfree.com/public/engagements/llb/llb-bb) pays cash rewards; the [imprint](https://llb.li/de/impressum) identifies the bank. The validated contact files for [LGT](https://www.lgt.com/.well-known/security.txt), [Liechtensteinische Kraftwerke](https://www.lkw.li/.well-known/security.txt) and [FL1](https://fl1.li/.well-known/security.txt) publish vulnerability-disclosure@lgt.com, vulnerability@lkw.li and security@telecom.li, with expiries on 2027-01-23, 2027-12-31 and 2030-12-31; their [imprints](https://www.lgt.com/li-de/impressum), [imprint](https://www.lkw.li/impressum.html) and [imprint](https://www.fl1.li/rechtliches/impressum/) identify the operators. [Floin's policy](https://floin.com/vulnerability-disclosure-policy) offers public credit and gives security@floin.com; plain checks return HTTP 403 and the site banner reports an October 2026 cyberattack, so the entry is unknown. [Hilti's product cybersecurity article](https://help.ontrack3.hilti.com/hc/en-us/articles/41729256645393-Product-Cybersecurity) gives product-cybersecurity@hilti.com and links the [policy PDF](https://help.ontrack3.hilti.com/hc/article_attachments/50731113458577); plain checks return HTTP 403 while the article and PDF load in a browser, so the entry is unknown.
- San Marino: the three existing entries were rechecked and remain valid. TIM San Marino publishes no intake, and no additional public vulnerability intake was verified. The country count does not change.
- Kosovo: [CREA-KO's reporting page](https://crea-ko.com/security/reporting) gives security@crea-ko.com, the [contact file](https://crea-ko.com/.well-known/security.txt) lists info@crea-ko.com and expires on 2027-07-23, and the [legal notices](https://crea-ko.com/legal-notices) place the company in Pristina. [FaturaPRO's security page](https://faturapro-ks.org/security-info) accepts reports at info@faturapro-ks.org, its [contact file](https://faturapro-ks.org/.well-known/security.txt) expires on 2027-08-07, and the [company page](https://faturapro-ks.org/imprint) places StarPRO L.L.C in Gjilan. [Horizon Plus's contact file](https://horizonplus.eu/.well-known/security.txt) expires on 2027-12-25 and its [contact page](https://horizonplus.eu/contact/) identifies the operator. [UBT CERT's reporting page](https://csp.ubt-uni.net/cert/en/report-an-incident) gives cert.incident@ubt-uni.net and lists a Pristina address, but direct checks return HTTP 503, so its entry is unknown; the [about page](https://csp.ubt-uni.net/en/about) identifies the centre. SkyDelay was not added because it publishes no Kosovo operator evidence and its security page cites Albanian law. Findbug has no public programme, KOS-CERT publishes incident routes only and Reconnize belongs to Italy.
- Albania: the validated contact files for [Host.al](https://host.al/.well-known/security.txt), the [Academy of Sciences](https://akad.gov.al/security.txt) and [eSigurime](https://esigurime.amf.gov.al/.well-known/security.txt) expire on 2027-11-16, 2030-05-20 and 2027-11-30, with the [about page](https://host.al/en/about-us/), [contact page](https://akad.gov.al/contact/) and [AMF site](https://amf.gov.al/) identifying them. [AlbTech Agents' security page](https://agents.albtechsolutions.com/security) and [contact file](https://agents.albtechsolutions.com/.well-known/security.txt) give ledian@albtechsolutions.com, the file expires on 2027-10-07, and its [privacy policy](https://albtechagents.com/privacy) places the operator in Tirana. [World Business Passport Online's policy](https://aitheory.ai/legal/vulnerability-disclosure-policy) offers acknowledgement with consent and no paid bounty, and the [impressum](https://aitheory.ai/legal/impressum/) names the joint Albanian and Austrian operators; it is filed under Albania. AKSK's program link now points to the [public reporting form](https://aksk.gov.al/raporto-cenueshmeri/) and its [national policy PDF](https://aksk.gov.al/wp-content/uploads/2026/01/Evidence_19_no.-317-dated-03.11.2025_English.pdf#page=6) is the source.
- Bulgaria: [SiteGround's policy](https://www.siteground.com/term/92.htm) now returns HTTP 200, so its unknown status was removed, rewards are now public credit, and the [company information page](https://www.siteground.com/llm-info) places its headquarters in Sofia. New entries are [FalcoSoft ITS Super Intelligence](https://siexpo.bg/en/security) with a [contact file](https://siexpo.bg/.well-known/security.txt) to 2027-09-30, [Mag Vision DentaFlow](https://dentaflow.bg/en/security), [DNT Corporate Services SAFT1](https://saft1.com/en/vulnerability-disclosure) with a [contact file](https://saft1.com/.well-known/security.txt) to 2027-08-31, [Archway Finance](https://archway.finance/security) with a [contact file](https://archway.finance/.well-known/security.txt) to 2027-07-08, [Tech Art OfSec](https://ofsec.org/en/vulnerability-disclosure) with a [contact file](https://ofsec.org/.well-known/security.txt) to 2027-12-25, [CSF.BG](https://csf.bg/.well-known/security.txt) to 2027-08-03, [Paypercut](https://paypercut.com/security/vulnerability-disclosure-policy) with a [contact file](https://paypercut.com/.well-known/security.txt) to 2029-08-19, the public paid [Nemetschek Bulgaria Bugcrowd programme](https://bugcrowd.com/engagements/nemetschek), [tbi bank's self-hosted bounty](https://tbibank.bg/bug-bounty-program) and [University of Economics - Varna](https://bugbounty.ue-varna.bg/?lang=en). UE Varna offers swag and is unknown because direct checks return HTTP 403. CERT Bulgaria was left out because it describes incident and vulnerability management without a finder procedure.
- Cyprus: added [ACK3](https://ack3.ai/security/) with a [contact file](https://ack3.ai/.well-known/security.txt) to 2027-11-30, [Monitoreal](https://monitoreal.com/security/) with public credit and a [contact file](https://monitoreal.com/.well-known/security.txt) to 2027-10-21, [AMYNA](https://amyna.cy/disclosure), [Cloud Shelter](https://www.cloud-shelter.com/security/vulnerability-disclosure) with public credit in fix notes and a [contact file](https://www.cloud-shelter.com/.well-known/security.txt) to 2027-10-31, [Varinomics](https://varinomics.com/security/) with a [contact file](https://varinomics.com/.well-known/security.txt) to 2027-03-18, [A & C Christofi](https://acccyp.com/vulnerability-disclosure-policy-checked/), [RevealTrace](https://revealtrace.com/security) with a [contact file](https://revealtrace.com/.well-known/security.txt) to 2027-10-26, [Key to Trading](https://keytotrading.com/wp-content/uploads/2025/01/Vulnerability-Disclosure-Policy.pdf), the Intigriti [Quadcode VDP](https://www.intigriti.com/programs/quadcode/qcvdp/detail), [Site.pro's paid bounty](https://site.pro/bounty/), the public paid [CS.MONEY HackerOne programme](https://hackerone.com/cs_money) with a [contact file](https://cs.money/.well-known/security.txt) to 2027-03-01, the public paid [Exness HackerOne programme](https://hackerone.com/exness) and the public paid [Capital.com Intigriti programme](https://app.intigriti.com/programs/capitalcom/capitalcom/detail). [Trading.com Markets EU](https://www.trading.com/eu/) now links the current [policy PDF](https://www.trading.com/eu/media/56_V2_20260623120838.pdf). XM was left out because the operator is unclear: the policy names Trading Point Group, the contact address is @xmglobal.com and the footer names a Belize entity.
- Faroe Islands: six contact-only entries were added for sites that publish the shared Sansir contact file with security@sansir.fo and an expiry on 2027-10-01: [Sansir](https://sansir.fo/.well-known/security.txt), [SEV](https://sev.fo/.well-known/security.txt), [Froðskaparsetur Føroya](https://setur.fo/.well-known/security.txt), the [hospital service](https://ls.fo/.well-known/security.txt), [TAKS](https://taks.fo/.well-known/security.txt) and [Havsbrun](https://havsbrun.fo/.well-known/security.txt), with about or contact pages at [Sansir](https://sansir.fo/samband), [SEV](https://www.sev.fo/um-okkum), [the university](https://setur.fo/fo/setrid/um-setrid), [the hospital service](https://ls.fo/um-okkum), [TAKS](https://www.taks.fo/en/individuals/contact-taks/contact-taks) and [Havsbrun](https://havsbrun.fo/en/about/about-us). Other domains using the same shared file were verified but not added: Vinnustovnurin, Heilsustyrið, Vinnuhusið, Vaga Kommuna and Betri Banki.
- Georgia: added [Bitsec](https://bitsec.ge/responsible-disclosure), [ZeroLink Studio](https://www.zerolink.ge/security), [Craftwebstudio](https://craftwebstudio.ge/en/security-policy) with public credit and a [contact file](https://craftwebstudio.ge/.well-known/security.txt) to 2027-05-01, [Verify.ge](https://verify.ge/en/security), [Wox Studio](https://wox.ge/en/security) with a [contact file](https://wox.ge/.well-known/security.txt) to 2027-08-01, [Netstat](https://netstat.ge/.well-known/security.txt) to 2026-12-31, [CorX](https://corx.ge/.well-known/security.txt) to 2027-12-13, [Diallo](https://diallo.ge/en/legal/security), [findjobs.ge](https://findjobs.ge/.well-known/security.txt) to 2027-10-01 and [Nutrio](https://nutrio.ge/.well-known/security.txt) to 2030-01-01. Diallo is unknown because direct checks time out; its page gives a Gmail address and names Individual Entrepreneur Aleksandra Ilina in Georgia. Nutrio publishes a developer address at vweb.digital and the contact page places the shop in Tbilisi. mogo.ge and paysera.ge were left out because their operators are Latvian and Lithuanian.
- Jersey: added the [JT Group responsible disclosure page](https://www.jtglobal.com/global/responsible-disclosure/), [Helix Technologies VibeSafe](https://vibesafe.net/security) with public credit, [C5 Alliance](https://www.c5alliance.com/vulnerability-disclosure-policy) with public credit, [Defence Logic](https://defencelogic.io/information-security/) and [Cyber Tec Security](https://cybertecsecurity.com/vulnerability-disclosure-policy) with public credit. The existing four entries remain unchanged and the JCSC reporting page still returns HTTP 429 to plain checks.
- Kazakhstan: added the Tumar.One platform to `PLATFORMS` in `scripts/render.py` and to the platform list in CONTRIBUTING.md. [Bereke Bank](https://tumar.one/programs/72) now links its Tumar.One programme, pays cash rewards and launched in May 2025. Sixteen new Tumar.One programmes were added for WebTotem, TSARKA Cybersec, TSARKA CERT.kz, National Information Technologies NITEC, Tumar.One, Kaspi.kz, Information and Accounting Center, Ministry of Internal Affairs, Akimat of Astana city, Kcell, Damumed DMed, Halyk Bank online banking, Akimat of the Ulytau District, Freedom Holding Corp, the Department of Digital Technologies of the Aktobe Region and Bilim Land BilimClass. Monetary programmes publish high-severity awards from 200,000 to 500,000 KZT or about 900 KZT per point, with maximum payouts between USD 180 and USD 1,000. Seven self-hosted entries were added: [Dalaway](https://dalaway.kz/en/legal/security) with public credit, [Finovation](https://finovation.kz/pdf/vdp.pdf) with an [AFSA register listing](https://register.k8s.myafsa.com/details/260340900307), [IZI](https://content.izi.me/binaries/content/assets/docs/responsible-disclosure-policy.pdf) with public credit and a [contact file](https://izi.me/.well-known/security.txt) to 2026-12-31, [Bybit Kazakhstan](https://www.bybit.kz/en-KAZ/help-center/article/Bybit-Bug-Bounty-Program-T-C) with cash rewards and an [AFSA register listing](https://publicreg.myafsa.com/details/211140900046), [BugSpotter](https://bugspotter.io/ru/security), [Arzan Hub](https://hub.arzan.cloud/ru/security) with public credit and [KazAgroFinance](https://kaf.kz/.well-known/security.txt) to 2027-12-31. Official operator URLs use the bare tumar.one host, gov.kz entity pages and iuc.kz because the www variant, legacy government domains and iac.kz failed checks. Arbuz, KAZINSYS, QazNet, IT-TRY and ForteBank produced no usable operator page or roster.
- Luxembourg: added the [LIST policy](https://www.list.lu/vulnerability-and-disclosure), [CTI Systems](https://www.ctisystems.com/documents/security/) with a [contact file](https://www.ctisystems.com/.well-known/security.txt) to 2028-01-05, [AcceLUX](https://accelux.ai/security) with public credit and a [contact file](https://accelux.ai/.well-known/security.txt) to 2027-10-23, [Gcore's self-hosted paid bounty](https://gcore.com/bug-bounty-program/), [Proximus Luxembourg's CSIRT page](https://www.proximusnxt.lu/en/csirt), [Banque Transatlantique Luxembourg's policy](https://www.banquetransatlantique.lu/en/vulnerability-disclosure-policy.html), the [CSSF contact file](https://www.cssf.lu/.well-known/security.txt) expiring in 2030, [MONARC](https://www.monarc.lu/community/vulnerability-disclosure) with public credit, the public [Ferrero HackerOne VDP](https://hackerone.com/ferrero) with public thanks and no cash, and the [Cegecom contact file](https://cegecom.lu/.well-known/security.txt) to 2028-03-31. The Ferrero entry is filed under Luxembourg because its [Binding Corporate Rules](https://www.ferrero.com/int/sites/ferrero_int/files/2026-09/ferrero-bcr-website-version.pdf) place Ferrero International S.A. in Senningerberg. The Government of Luxembourg and CTIE were left out because they overlap GOVCERT.LU.
- Montenegro: added [PrecisionHosting's contact file](https://precisionhosting.net/.well-known/security.txt) to 2027-01-25 as a contact-only entry for VEMA HN; its [contact page](https://izradawebsajta.me/en/kontakt) identifies VEMA HN DOO in Bijela, Herceg Novi. Cloudpmsbed was skipped because its data conflicted.
- North Macedonia: added validated contact-only entries for [Diverto Informaciska Sigurnost](https://diverto.mk/.well-known/security.txt) to 2027-10-22, [Kajgana](https://kajgana.com/.well-known/security.txt) to 2027-11-11 and [Rezerv](https://rezerv.mk/en/security), whose security page gives contact@processin.mk and identifies PROCES IN DOOEL in Skopje. FAKTUM was deferred because its new statement takes effect on 18 January 2027. Netcetera belongs to a Swiss and German group policy, and SkyDelay belongs to Kosovo.
- Slovakia: [CSIRT.SK](https://csirt.sk/nahlasit-zranitelnost.html) now uses https://csirt.sk, the new reporting URL and its [contact file](https://csirt.sk/.well-known/security.txt); direct checks passed, so the unknown status was removed. Nineteen new entries were added: ANTIK Telecom, ESET, WebSupport, Codium, VONSCH, IstroSec, KOMENSKY Zborovna, Slovenský vodohospodársky podnik, Sociálna poisťovňa, MH Teplárenský holding, InterWay, SWIDA Innovative, the National Security Authority, 365.bank, Slovak Telekom, PosAm, TUKE Formuláre, CSIRT MFSR and the Industrial Property Office. [ESET](https://www.eset.com/int/security-vulnerability-reporting/) offers swag and public credit but direct checks return HTTP 429 or 403, and [CSIRT MFSR](https://www.mfsr.sk/sk/verejnost/csirt-mfsr/nahlasit-zranitelnost/) times out, so both are unknown; the [CSIRT MFSR RFC 2350 page](https://mfsr.sk/sk/verejnost/csirt-mfsr/rfc-2350/) gives incident@mfsr.sk and a Bratislava address. All other new policy and operator pages returned HTTP 200; the validated new contact files for VONSCH and Formuláre TUKE expire on 2027-09-01 and 2027-06-04. The rejected leads were VUB, Slovenská sporiteľňa, Martinus, Sygic and foreign localisations.

Cross-country leads verified but not added: Paysera in Lithuania, Eleving and Mogo in Latvia, Payhawk in the United Kingdom and Netcetera in Switzerland and Germany.

## Deep follow-up · Austria, Germany, Italy, Türkiye, Ireland, Portugal, Lithuania, Latvia and the United Kingdom · 2026-12-25

A `discover.py` sweep covered 900 domains across the it, de, tr, ie, at and pt ccTLDs. Security.txt leads were fetched with the shared parser, and policy and operator pages were checked live with a browser user agent. The pass added 116 entries: Austria 24, Germany 57, Italy 12, Türkiye 6, Ireland 5, Portugal 9, Lithuania 1, Latvia 1 and the United Kingdom 1. All 268 new URLs were checked directly: 256 returned HTTP 200, 11 were blocked by bot protection, one timed out after retry, and none were dead. All 98 listed contact files validated; Doka's file needed a retry because its first response was empty.

  - Austria: [willhaben's VDP portal](https://vdp.willhaben.at) runs on YesWeHack infrastructure and is listed with `platform: yeswehack`. [ORF's policy](https://der.orf.at/vdp100.html) offers a Hall of Fame and a token of appreciation but no paid bounty, and the [ORF contact file](https://orf.at/.well-known/security.txt) validates. [City of Vienna's Bugcrowd programme](https://bugcrowd.com/engagements/city-of-vienna-mbb-og) is a public managed bug bounty with a payment chart from USD 200 to USD 3,500, and the [city contact file](https://www.wien.gv.at/.well-known/security.txt) validates. [willhaben](https://vdp.willhaben.at), [Objective Development](https://obdev.at/cve/vulnerability-disclosure-policy.html) and [Frequentis](https://www.frequentis.com/security) publish disclosure policies; Frequentis states that it offers no rewards. [BMI's CVD policy](https://www.bmi.gv.at/security-policy/) states that it has no commercial bug bounty and pays no compensation.
  - Contact-only entries use validated files for the [University of Vienna](https://univie.ac.at/.well-known/security.txt), [TU Graz](https://www.tugraz.at/.well-known/security.txt), [University of Innsbruck](https://uibk.ac.at/.well-known/security.txt), [JKU Linz](https://www.jku.at/.well-known/security.txt), [Montanuniversität Leoben](https://unileoben.ac.at/.well-known/security.txt), [Austrian Post](https://www.post.at/.well-known/security.txt), [OMV](https://www.omv.com/.well-known/security.txt), [Wien Energie](https://www.wienenergie.at/.well-known/security.txt), [Wiener Stadtwerke](https://www.wienerstadtwerke.at/.well-known/security.txt), [Donau Versicherung](https://www.donauversicherung.at/.well-known/security.txt), [Swarovski](https://swarovski.com/.well-known/security.txt), [Doka](https://www.doka.com/.well-known/security.txt), [AdSimple](https://adsimple.at/.well-known/security.txt), [dm](https://www.dm.at/.well-known/security.txt), [Land Oberösterreich](https://www.land-oberoesterreich.gv.at/security.txt), [Land Tirol](https://tirol.gv.at/.well-known/security.txt), [Bundeskanzleramt](https://www.bundeskanzleramt.gv.at/.well-known/security.txt) and [TU Wien](https://tuwien.ac.at/.well-known/security.txt). The Donau policy link in its file returned HTTP 404. The Land Oberösterreich file uses the non-standard `/security.txt` path. The TU Wien file expires on 2026-12-31.
  - The [Austrian Post RFC 2350 page](https://www.post.at/en/p/c/csirt-rfc-2350) identifies Post CSIRT and gives csirt@post.at. [Wiener Linien's security page](https://www.wienerlinien.at/security) sits behind a Radware challenge, and no other first-party reporting route was verified for it.
- Germany: [zooplus](https://hackerone.com/zooplus) runs a public HackerOne bounty from USD 500 to USD 5,000, and [toom Baumarkt](https://yeswehack.com/programs/toom-baumarkt-gmbh-bug-bounty-program) pays EUR 50 to EUR 3,000. [Bitcoin.de's bug bounty](https://www.bitcoin.de/en/bug-bounty) rewards reports by relevance, and its [imprint](https://www.bitcoin.de/de/impressum) names futurum bank AG in Frankfurt. [Thalia](https://thalia.de/.well-known/security.txt) and [Scout24](https://www.immobilienscout24.de/.well-known/security.txt) publish private bug bounty invitations in their valid contact files, so both are listed as private-known. [AutoScout24's Intigriti VDP](https://app.intigriti.com/programs/autoscout/autoscout24-vdp/detail) is described as a responsible disclosure program without bounties, though another paragraph says bounties are not guaranteed and may be awarded at its discretion for exceptionally impactful findings. Its [23 December 2026 update](https://app.intigriti.com/programs/autoscout/autoscout24-vdp/updates) says new High, Critical and Exceptional findings are eligible for bounties; the entry keeps the VDP type and empty rewards because the programme page still lists no bounties.
  - Public VDPs and RDPs: [STIHL's VDP](https://vdp.stihl.com/p/Policy) runs on YesWeHack infrastructure and is listed with `platform: yeswehack`; [DHL Group](https://www.intigriti.com/programs/dhlgroup/dhlvdp/detail), [Daimler Truck](https://hackerone.com/daimler_truck) with no bounty, [Atolls](https://www.intigriti.com/programs/atolls/atollsvdp/detail), [Commerzbank](https://www.commerzbank.com/security-policy.html), [DENIC](https://www.denic.de/reporting-a-vulnerability/), [ADAC](https://app.intigriti.com/programs/adac/adacvulnerabilitydisclosureprogram/detail), [Heise](https://heise.de/-7513540), [NDR](https://www.ndr.de/vulnerability-disclosure-policy), [BerlinOnline](https://www.berlin.de/wir-ueber-uns/security), [Deutsche Bank](https://www.db.com/security-disclosure), [Mercedes-Benz](https://www.mercedes-benz.com/en/whitehat/), [Flix](https://global.flixbus.com/responsible-disclosure), [Beiersdorf](https://soc.beiersdorf.com/disclosurepolicy.html), [STIHL](https://vdp.stihl.com/p/Policy), [TeamViewer](https://vdp.teamviewer.com), [Net at Work NoSpamProxy](https://www.nospamproxy.de/en/cybersecurity-product-security-incident-response-team-psirt/) and [Giesecke+Devrient](https://hackerone.com/giesecke_devrient). Commerzbank, DENIC, Heise, NDR and G+D offer no cash; NDR covers MDR, Tagesschau and Sportschau, and G+D's HackerOne directory page gives security-alert@gi-de.com for G+D and Netcetera. The [G+D facts page](https://www.gi-de.com/en/about-us/company/facts) places G+D in Munich. TeamViewer's contact file links a YesWeHack bounty page that returned HTTP 404, so the live VDP portal is listed instead.
  - Contact-only entries use validated files for [Otto](https://www.otto.de/.well-known/security.txt), [SWR](https://www.swr.de/.well-known/security.txt), [ZDF](https://www.zdf.de/.well-known/security.txt), [Deutsche Bahn](https://www.deutschebahn.com/.well-known/security.txt), [HU Berlin](https://www.hu-berlin.de/.well-known/security.txt), [TUM](https://tum.de/.well-known/security.txt), [RWTH Aachen](https://rwth-aachen.de/.well-known/security.txt), [University of Bonn](https://www.uni-bonn.de/.well-known/security.txt), [Goethe University Frankfurt](https://uni-frankfurt.de/.well-known/security.txt), [University of Stuttgart](https://uni-stuttgart.de/.well-known/security.txt), [TU Dresden](https://tu-dresden.de/.well-known/security.txt), [FAU](https://www.fau.de/.well-known/security.txt), [KIT](https://www.kit.edu/.well-known/security.txt), [TU Braunschweig](https://www.tu-braunschweig.de/.well-known/security.txt), [Uni Mainz](https://www.uni-mainz.de/.well-known/security.txt), [Uni Jena](https://www.uni-jena.de/.well-known/security.txt), [TU Ilmenau](https://www.tu-ilmenau.de/.well-known/security.txt), [freenet](https://freenet.ag/.well-known/security.txt), [CTS Eventim](https://eventim.de/.well-known/security.txt), [Axel Springer](https://www.axelspringer.com/.well-known/security.txt), [Allianz](https://www.allianz.com/security.txt), [ZF](https://www.zf.com/.well-known/security.txt), [Hetzner](https://www.hetzner.com/.well-known/security.txt), [About You](https://aboutyou.com/.well-known/security.txt), [Scalable Capital](https://de.scalable.capital/.well-known/security.txt), [Techniker Krankenkasse](https://www.tk.de/.well-known/security.txt), [Vorwerk](https://www.vorwerk.com/.well-known/security.txt), [Festo](https://www.festo.com/.well-known/security.txt), [TRUMPF](https://www.trumpf.com/.well-known/security.txt), [DEUTZ](https://www.deutz.com/.well-known/security.txt), [Golem](https://www.golem.de/.well-known/security.txt), [Munich Re](https://www.munichre.com/.well-known/security.txt), [Continental](https://www.continental.com/.well-known/security.txt) and [Lufthansa Group](https://www.lufthansa.com/.well-known/security.txt). The Allianz and ZF policy pages return HTTP 403, HU Berlin's policy page blocks automated access, Otto's linked YesWeHack page returns HTTP 404, and Munich Re's file expires on 2026-12-31. University of Cologne returned no contact file.
  - [BerlinOnline's imprint](https://www.berlin.de/wir-ueber-uns/impressum/) states that BerlinOnline GmbH operates Berlin.de, and the [company site](https://www.berlinonline.net/) places it in Berlin. [DHL's Intigriti VDP](https://www.intigriti.com/programs/dhlgroup/dhlvdp/detail) lists DHL Group domains with no bounties. The [Lufthansa Group file](https://www.lufthansa.com/.well-known/security.txt) gives cert@dlh.de and sits alongside the existing Brussels Airlines unit entry in Belgium.
- Italy: added VDP or RDP pages for [Namirial](https://namirial.com/en/vulnerability-reporting/), [Fastweb](https://www.fastweb.it/corporate/responsible-disclosure/), [Nexim](https://nexim.it/bug-bounty), [IoTReady](https://www.iotready.it/politica-divulgazione-coordinata-vulnerabilita/), [E-project](https://e-projectsrl.it/responsible-disclosure.html), [AIMAG](https://www.aimag.it/vulnerability-disclosure-policy/), [Vivaldi](https://vivaldigroup.it/it/security-policy.html), [GVision](https://gvision.it/security-policy/) and [Sabiana](https://www.sabiana.it/it/node/3431). Fastweb, IoTReady, E-project and Vivaldi offer public credit; Namirial, Nexim, AIMAG, GVision and Sabiana list no rewards. Namirial's contact file expired in 2025. Vivaldi's contact file points to a 404 policy address, so the live security-policy page on the same site is linked. Contact-only entries use validated files for [Aruba](https://www.aruba.it/.well-known/security.txt), [TeamSystem](https://www.teamsystem.com/.well-known/security.txt) and the [University of Genoa](https://unige.it/.well-known/security.txt).
  - Rejected: Elco Elettronica and Omicron Sistemi closed connections or did not resolve; Ducati Energia's policy is a PDF whose text was not verified; Satispay's legal hub names the Luxembourg payment entity Satispay Europe S.A. and the operator of the security inbox was not established; Tuttocampo's contact file validates but its operator location was not confirmed; a General Insurance contact file lacked Expires.
- Türkiye: added the public paid [Trendyol HackerOne programme](https://hackerone.com/trendyol), run by DSM Grup for Trendyol, Dolap and Trendyol Go with rewards from USD 50 to USD 3,000; the [Puki VDP](https://www.puki.com.tr/guvenlik) offers public thanks and no bounty; the [TegmenSoft responsible disclosure page](https://www.tegmensoft.com.tr/en/responsible-disclosure) offers credit by name. Contact-only entries use validated files for [İhlas Haber Ajansı](https://iha.com.tr/.well-known/security.txt), [A101](https://a101.com.tr/.well-known/security.txt) and [BtcTurk](https://btcturk.com/.well-known/security.txt); the İhlas and BtcTurk policy pages returned HTTP 403, and BtcTurk's file expires in 2050.
  - NeoCore recheck: the [bounty page](https://www.neo-core.com.tr/bounty/) now returns HTTP 200 and confirms that the programme is invitation-only, with the 25 November 2026 update repeated. The existing unknown entry stays unchanged. Hepsiburada's CyberBounty page returned HTTP 403; Bitexen's contact file lacks Expires and its policy page is a script shell; Bitlo's file validates but no operator record was verified; Şişecam's file points to BugBounter, which is not a supported platform value; Emko's policy text was hidden behind its cookie layer.
- Ireland: [Distilled's responsible disclosure policy](https://security.distilled.ie/hc/en-us) is a paid bug bounty covering Daft.ie, DoneDeal.ie, Adverts.ie and other platforms, with PayPal payments at its discretion; the [contact page](https://www.distilled.ie/contact) places Distilled in Dublin and Wexford and gives Irish company number 564029. Other additions are [RTÉ](https://rte.ie/.well-known/security.txt) as contact-only with abuse@rte.ie, [Greencore's Trust Center](https://security.greencore.com/) with a responsible disclosure channel at disclosure@greencore.com, [Combilift's VDP](https://combilift.com/vulnerability-disclosure-policy/) for the Monaghan manufacturer, and [CORE Technology's VDP](https://coretechnology.ie/vulnerability-disclosure-policy/) for the Mitchelstown company, which pays no monetary rewards.
  - Rejected: Bank of Ireland had no verified first-party disclosure page; Workhuman is headquartered in Framingham, United States; the LearnRight programme PDF returned HTTP 404; Tunstall Ireland's host did not resolve.
- Portugal: contact-only entries use validated files for [Universidade de Évora](https://uevora.pt/.well-known/security.txt), [UTAD](https://www.utad.pt/.well-known/security.txt), [IPBeja](https://www.ipbeja.pt/security.txt), [Critical Software](https://criticalsoftware.com/.well-known/security.txt) and [Universidade de Leiria e Oeste](https://www.ipleiria.pt/.well-known/security.txt). The Leiria file gives csirt@ipleiria.pt and expires on 2026-12-31; its policy host does not resolve. Critical Software's file gives security@lavva.pt, a mailbox on the domain of Lavva, the agency that built its website. Added disclosure pages are [CyberS3c](https://www.cybers3c.pt/divulgacao-de-vulnerabilidades) in Loures, [RaiaWeb](https://raiaweb.pt/legal/vulnerability-disclosure) with public credit, [Arrow Global Portugal](https://www.arrowglobal.pt/seguranca-e-privacidade/) with recognition and no financial compensation, and [Atouch Winwel](https://atouch.com.pt/politica-de-divulgacao-coordenada-de-vulnerabilidades-2/), which offers public recognition with the reporter's authorization and no financial compensation. The [Arrow Global contacts](https://www.arrowglobal.pt/contactos/) place it in Lisbon.
  - Rejected: Wavecom's policy PDF was not text-verified; Motorline's reporting host failed TLS; IPV's contact file now points to support@mobinteg.com and its CSIRT page describes incident response, so no vulnerability channel was established.
- Cross-country: [Paysera's bug bounty](https://www.paysera.com/v2/en/safety/bug-bounty-program) pays discretionary cash rewards and is filed under Lithuania; [Eleving Group's policy](https://www.eleving.com/responsible-vulnerability-disclosure) gives no financial compensation and is filed under Latvia; [Payhawk's VDP](https://payhawk.com/security/disclosure) offers acknowledgments and no cash and is filed under the United Kingdom. The [Payhawk legal page](https://payhawk.com/legal) identifies Payhawk Limited in London. [Eleving's policy page](https://www.eleving.com/responsible-vulnerability-disclosure) gives 52 Skanstes, Riga. Giesecke+Devrient and its Netcetera unit are covered by one German entry, so Netcetera is not added separately under Switzerland. Mogo was not added as a separate entry.

## Host-inventory pass · Vatican City, Monaco and San Marino · 2026-12-25

Earlier passes started from searches, registers and hand-picked sites. This pass started from every host that the November and December 2026 Common Crawl indexes (CC-MAIN-2026-47 and CC-MAIN-2026-51) hold under .va, .mc and .sm. It added the matching Tranco, Umbrella and Majestic domains, the hosts linked from the Vatican internet directory, the San Marino Innovation register and the AMAF member list, and each host's parent domain. That gave 2,154 hosts. Each was asked for its well-known and root contact file, and responses were read with the shared parser. The homepages of the 1,870 hosts that answered were then requested, 1,677 were readable, and their links were searched for vulnerability, disclosure, security and CERT terms in English, French and Italian.

| Hosts | Contact file | None served | HTTP 403 or 429 | Unreachable or TLS failure |
|---|---|---|---|---|
| .va | 1 | 171 | 16 | 31 |
| .mc | 6 | 987 | 105 | 131 |
| .sm | 7 | 450 | 48 | 102 |
| Other domains from the registers | 4 | 71 | 4 | 20 |

- Monaco: added [NEWS.MC](https://news.mc/about/), whose footer names NEWS SARL at 17 Boulevard Princesse Charlotte with RCI number 20S08518. Its [contact file](https://news.mc/.well-known/security.txt) gives hello@news.mc and expires on 2027-11-12.
  - Rejected: [Monte-Carlo Polo Club's contact file](https://www.montecarlopoloclub.mc/.well-known/security.txt) validates, but its [privacy policy](https://www.montecarlopoloclub.mc/privacy-policy/) still has a placeholder where the company name belongs, so no operator was established. Recheck when the placeholder is filled in. The files on fpcm.mc and tmg.mc are Bitly's and lack Expires.
  - Rejected: Monaco Cyber Sécurité's [RFC 2350 document](https://www.monacocyber.mc/medias_upload/moxie/cert_monacocyber_V1.pdf) gives cert@monacocyber.mc for incident reports from its customers and does not accept vulnerability reports. Its body text is not extractable, so read the rendered pages. The [TF-CSIRT team directory](https://www.tf-csirt.org/trusted-introducer/directory/) lists CERT-MC and CERT-MCS for Monaco and no team for San Marino or Vatican City.
- San Marino: added [San Marino Automazioni](https://www.sanmarinoautomazioni.sm/contatti/), an S.r.l. in Serravalle with COE number SM06693. Its [contact file](https://sanmarinoautomazioni.sm/.well-known/security.txt) gives webmaster@sanmarinoautomazioni.sm and expires on 2027-01-25, so it needs a recheck in late January.
  - Rejected: iWebLab's [vulnerability management article](https://iweblab.sm/come-gestiamo-le-vulnerabilita/) describes an internal service, and its [contact page](https://iweblab.sm/contatti/) offers an abuse address only. Three Moodle sites, including the University of San Marino's, serve the stock file that points to Moodle's own security team. The google.sm file is Google's, and akrengroup.com serves its site builder Webador's file.
- Vatican City: still no verified channel. The only contact file found, on [Vatican Cloud](https://www.cloud.va/.well-known/security.txt), is the stock Nextcloud file and points to Nextcloud's HackerOne programme. Sixteen .va hosts returned HTTP 403 and remain unchecked, among them www.ior.va, www.vaticannews.va, www.osservatoreromano.va and the Vatican Museums ticketing hosts.
- Filed under other countries: [Nepotism's policy](https://nepoti.sm/security) uses a .sm domain, but its [terms](https://nepoti.sm/terms) name Nepotism Ltd, company number 13775591, in London, so it is under the United Kingdom. [BPS Suisse](https://www.bps-suisse.ch/chi-siamo.php) is a Lugano bank controlled by BPER Banca since July 2025, and its Monaco site serves the same [contact file](https://www.bps-suisse.ch/.well-known/security.txt), so it is under Switzerland.
- Correction: BPCE is active again as a VDP. The file on groupebpce.com is still expired, but [Banque Populaire](https://www.banquepopulaire.fr/.well-known/security.txt) and [Caisse d'Epargne](https://www.caisse-epargne.fr/.well-known/security.txt) serve the group CERT's file, valid to 2027-12-31, with a policy link to its [Yogosha disclosure form](https://app.yogosha.com/cvd/bpce-sa-cert/boYG4zQy7o72BFdpp1Gk1). The Banque Populaire Monaco site led to it.
- Correction: Ticked in Türkiye is now `unknown`. ticked.com.tr redirects to x99.com.tr, the site of x99 Creative, and the policy and company pages return HTTP 404.
- Correction: Altice Labs in Portugal moved its policy. The old /vdp/ address returns HTTP 404, and the homepage links to the [vulnerability report page](https://www.alticelabs.com/vulnerability-report), which offers the disclosure policy and a report form. The site returns HTTP 403 to some automated user agents, which hid the move from earlier checks.
- Canton of Jura: the GitHub runner gets a TLS EOF from www.jura.ch, and direct rechecks get HTTP 403 or a connection reset. The [previous PR's run](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/51707278479) shows the same failure. The entry is unchanged.
- Link check: a full local check of 3,753 URLs found 3,437 ok, 314 blocked and 2 dead. Both dead URLs belong to Ticked. All 16 URLs added or changed for the new entries and BPCE returned HTTP 200.

Method notes for the next pass: the Common Crawl index API timed out, but its static cluster.idx and range requests for the matching index blocks return a whole country domain in under a minute. crt.sh returned HTTP 502 throughout. A contact file found by a sweep still needs an operator check, because 12 of the 18 files here belonged to a software vendor, a site builder, a link shortener or an operator in another country.

## Host-inventory pass · Slovenia, Bosnia and Herzegovina and Montenegro · 2026-12-25

Same method as the previous pass, starting from every host that the December 2026 Common Crawl index (CC-MAIN-2026-51) holds under .si, .ba and .me. Hosts were reduced to registrable domains, and each was asked for its well-known and root contact file. Most .me sites are foreign, so only .me domains with local-language pages or a national suffix such as .gov.me and .co.me were asked. Paths in the index that looked like disclosure, vulnerability or security pages were opened and searched in English and the local language.

| Domain | Hosts in the index | Domains asked | Contact file | HTTP 403 or 429 | Unreachable or TLS failure |
|---|---|---|---|---|---|
| .si | 49,280 | 43,172 | 609 | 2,115 | 4,080 |
| .ba | 9,877 | 8,314 | 70 | 286 | 834 |
| .me | 115,910 | 5,164 | 81 | 176 | 637 |

The blocked and unreachable domains stay unchecked. So do the .me domains left out by the language filter. The sources cited for each entry are in the country files.

- Slovenia: 53 entries. The disclosure policies are [Register.si](https://www.register.si/en/responsible-disclosure-policy/), the .si registry run by Arnes, and [KombiGo](https://kombigo.si/varnost), run by KN MEDIA d.o.o. The others are contact files whose operator is named on the site, usually with a registration number. They include the transmission operator [ELES](https://www.eles.si/.well-known/security.txt), [Loterija Slovenije](https://www.loterija.si/files/loterija/security.txt), [Časnik Finance](https://www.finance.si/.well-known/security.txt), [MG-SOFT](https://mg-soft.si/.well-known/security.txt) and NIL, a unit of Conscia.
- Bosnia and Herzegovina: 14 contact-only entries, among them [Devoted](https://devoted.ba/.well-known/security.txt), [CITY Group](https://citygroup.ba/.well-known/security.txt), [TV Alfa](https://alfatv.ba/.well-known/security.txt) and [FETH](https://feth.ba/.well-known/security.txt).
- Montenegro: four contact-only entries, [B-ONE](https://b-one.me/.well-known/security.txt), [3E Travel](https://3etravel.me/.well-known/security.txt), [Mobileland](https://mobileland.me/.well-known/security.txt) and [Kupi.me](https://kupi.me/.well-known/security.txt). The Kupi.me file expires on 2027-01-01.
- Filed under other countries: [Livesport's bug bounty](https://bugbounty.livesport.eu/) in Prague, found through its Slovenian Flashscore site; [Conscia's policy](https://conscia.com/vulnerability-reporting-and-responsible-disclosure-policy/) in Copenhagen; [Roadwise Group's policy](https://elektronskavinjeta.si/en-GB/responsible-disclosure-policy) in Utrecht; [running.COACH's policy](https://runningcoach.me/.well-known/security-policy.txt), run by Quevita AG in Olten; and [Artronic's policy](https://www.artronic.net/chask/web/SECURITY.html) in Zagreb.

**Host-generated contact files.** 144 of the domains asked, 110 under .si, 33 under .me and one under .ba, serve a file with only a Contact and an Expires line, and every one expires at 2027-01-25T00:00:00Z, one month after the check. They share 55 or fewer mailboxes, mostly those of web agencies and hosting customers, and most of the servers sampled run LiteSpeed. No vendor documentation was found, so the generator is not identified, but the pattern shows the file is not evidence that the site owner set up a reporting channel. None was added.

- Correction: San Marino Automazioni in San Marino and VEMA HN's PrecisionHosting in Montenegro rest on the same file and are now `unknown`. Return them to active if the company publishes its own file or policy.

**Rejected**

- Foreign operators on .si, which is also marketed for AI products: 3AM, SourceX, Revana, URX, RouterHub, Liba, AploSec and Atlanta College's ACLAS (United States), GovernanceOS (Canada), Thinkhard (India), Horda (Brazilian law, AKA56 Management LLC), Quinta (Polish law, no company established) and Victor Studios (a private limited company outside Slovenia). IBAN.si is Bulgarian, IgračeShop Hungarian, Sinkaos a Czech sole trader. On .me: Reeva (Israel), Curriculo (United States), BroadNet (location not established), Delacco (Croatia, contact file only).
- No operator established: Ogrodje, BidPay, Klevo, Rekrutko, DomainHunter, AgentTwin, Kriptoban, Act Local, Mizarstvo Kovše, mojhost, Spiral Ink, Sejmi po Sloveniji, OD A-Ž, Studio 100 and Manufaktura Radovljica (HTTP 403 on recheck) in Slovenia; MM Real Estate, La Delicia, BORG and MojCazin in Bosnia and Herzegovina. MojCazin's [security page](https://mojcazin.ba/sigurnost) does accept vulnerability reports, so it qualifies once the portal names its publisher. Niah.si returned HTTP 403.
- Another party's file: shop platforms (Shoptet, Simplia, Binargon), Webador, Bitly, Moodle, a domain seller's 94 parked names, and web agencies serving their own mailbox on customers' sites, such as 28.si on 49 domains and slovenka.net on Emend's site.
- International groups' files on local domains, such as Henkel, L'Oréal, Bosch, Porsche Informatik, dm and Heidelberg Materials, belong to the group's own country.
- Expired or without Expires: [ACROS](https://www.acros.si) and Lexpera's Edusinfo in Slovenia, and International University of Sarajevo, Index.ba and iNeed.ba in Bosnia and Herzegovina. Recheck these.

**Security teams.** The TF-CSIRT and FIRST lists give SI-CERT, SIGOV-CERT, TSLO-CERT and Conscia MDR for Slovenia, CIRT.ME and MNE Gov CIRT for Montenegro, and CERT-RS for Bosnia and Herzegovina. SI-CERT is already listed. [SIGOV-CERT](https://www.gov.si/drzavna-uprava/vladne-sluzbe/urad-vlade-za-informacijsko-varnost/o-uradu/sigov-cert/), [CERT-RS](https://cert.aikt.rs/) and [CIRT.ME](https://www.gov.me/asb) publish incident reporting, and no vulnerability intake was found on the pages opened. No public page was found for TSLO-CERT or MNE Gov CIRT.

**Leads left for later.** [Didit's policy](https://didit.me/trust/vulnerability-disclosure/) offers discretionary rewards, but its [privacy policy](https://didit.me/terms/privacy-policy/) names both a Barcelona and a Delaware company, so its headquarters needs settling. Contact files of Footshop and Hyperia, niceshops, Line Media, Gomibo and Victron Energy surfaced here and have not been assessed for their own countries.

- Link check: a full local check of 3,984 URLs found 3,681 ok, 301 blocked and 2 dead, both belonging to Ticked. All 231 URLs in the new entries returned HTTP 200.

## Host-inventory pass · Azerbaijan, Gibraltar and Guernsey · 2026-12-26

Same method, starting from every host that CC-MAIN-2026-51 holds under .az, .gi and .gg. Paths that looked like security or disclosure pages were opened too. Another 147 domains were asked by name: licensees in the Alderney Gambling Control Commission's register, and banks, insurers, gaming firms and public bodies picked by hand for Gibraltar and Guernsey. They gave no new entry. The Gibraltar Financial Services Commission site returned HTTP 403 and the Gambling Division site was unreachable, so neither Gibraltar licence register was read.

| Domain | Hosts in the index | Domains asked | Contact file | HTTP 403 or 429 | Timeout, connection or TLS failure |
|---|---|---|---|---|---|
| .az | 9,657 | 8,463 | 85 | 676 | 958 |
| .gi | 535 | 483 | 14 | 9 | 184 |
| .gg | 9,355 | 7,114 | 251 | 344 | 889 |

The blocked and unreachable domains stay unchecked. Each entry cites the page that names or locates its operator.

- Azerbaijan: 20 contact-only entries, among them [PASHA Holding](https://pasha-holding.az/.well-known/security.txt), [Charge.AZ](https://charge.az/.well-known/security.txt), [Netspare](https://netspare.net/.well-known/security.txt) and [Prokon](https://prokon.az/.well-known/security.txt). No new disclosure policy was found. Odlar Yurdu University gained its [contact file](https://oyu.edu.az/.well-known/security.txt), valid to 2027-09-30. Its bounty portal returned HTTP 403 on this check, so the entry stays `paused`.
- Gibraltar: seven contact-only entries. [Specifix](https://specifix.gi/.well-known/rfc2350.txt) runs its own CERT mailbox. Asymmetric Intelligence, Ramparts and Resilience Group share one address and one mailbox.
- Guernsey: one entry, the [Employment and Equal Opportunities Service](https://eeos.gg/about-us). Its file gives the mailbox of its web agency, Buzz. Nearly all other .gg contact files belong to gaming sites run from elsewhere.
- Filed under other countries: disclosure policies of [Renewly](https://renewly.gg/security/disclosure) and [KORDU](https://changelog.gg/security) in the United Kingdom, [eclean Labs](https://eclean.gg/legal/security/) in Sweden, [Paralov](https://paralov.com/security-policy) in Norway and [DraftBot](https://www.draftbot.gg/legal/security) in France. [TopV](https://topv.gg/.well-known/security.txt) in France offers case-by-case payment in the contact file itself. Twelve contact-only entries went to Germany, the Netherlands, France, Austria, Spain, Belgium, Czechia, Switzerland and the United Kingdom.

**Host-generated contact files, confirmed.** Files that expired at 2027-01-25T00:00:00Z on 25 December gave 2027-01-26T00:00:00Z on 26 December. This was seen on all five sites rechecked: precisionhosting.net, sanmarinoautomazioni.sm, interlog.me, uzor.me and ria24.az. The date is generated on request, so nobody maintains the file. A generated Expires alone is not a reason to reject a file: Mobius and DraftBot also generate theirs, but with their own address and other fields.

**Rejected**

- No operator or location established: [comps.gg](https://comps.gg/security/), which pays £50 to £1,000 for valid reports and prices in pounds but names no company. It qualifies once the operator is known. Also Euronet, AzTEAM, Showmedia, İndiAl, WESA, Ehome, Invitation.az and İstiftaat in Azerbaijan, and Rewardly, Keylist, TopPlayer, DeckRoyale, Bumped, remo.gg and MEKASMITH's tav.gg.
- Operators outside Europe: [Eldorado.gg's bug bounty](https://www.eldorado.gg/bug-bounty) (GWD Processing FZCO, United Arab Emirates), Snipp (United States law), Spiced, Yapin, YourBot, Grit, exact.gg, Contrarian and PackLab (United States), Apollo Studio (Pte. Ltd.), Accord (Pty Ltd), ICC (Brazil), CS2 Tracker (Canada), and Offerwall and ReTarget (Costa Rica). Apollo Studio, Accord and exact.gg were placed by company form or footer only.
- Another party's file: Juniper Education's on more than ten Guernsey school sites, webto.dk's on bseen.gg, Mobius's on its customers' sites, the British Red Cross address on the Gibraltar Red Cross site, and Bitly, Google, Yandex, Moodle and Henkel files.
- Doctors' personal practice sites with a contact file were left out.
- Betway's file has an Expires that cannot be parsed and dates from 2022. Tombola's expired on 2026-09-30 and LMAX's has no Expires.

**Security teams.** TF-CSIRT and FIRST list AzScienceCERT, CERT.AZ, CERT.GOV.AZ, Cyberpoint CERT, FinCERT.AZ, the AzInTelecom transport team and Azercell's TelcoCERT.az for Azerbaijan, a joint team for Jersey and Guernsey, and none for Gibraltar. No public vulnerability intake was found on the CERT.AZ, CERT.GOV.AZ, Cyberpoint or AzInTelecom homepages. FinCERT.AZ and AzScienceCERT were unreachable.

**Recheck soon.** STP (security@stp.az) and French Community Agency (security@fca.gg) have valid files that expire on 2026-12-31 and were not added. Paralov's and Azercosmos's files expire on 2027-01-01. AzInTelecom, CERT.GOV.AZ and both Gibraltar registers need an ordinary browser.

- Link check: a full local check of 4,127 URLs found 3,820 ok, 304 blocked and 3 dead, all belonging to Ticked. None of the new entries' URLs was blocked or dead.

## Host-inventory pass · Belarus, Kosovo and the Isle of Man · 2026-12-26

Same method, starting from every host that CC-MAIN-2026-51 holds under .by and .im. Kosovo has no country domain. Its list came from the October to December 2026 Common Crawl web graph: domains whose name contains Kosovo, a Kosovan city or an ending such as -ks, plus the sites on the [STIKK member pages](https://stikk.org/en/members/) and a hand-picked set of banks, media and utilities. For the Isle of Man, 209 more domains were asked by name: gaming, finance, telecoms and public bodies. Domains that timed out on the first pass were asked again more slowly.

| List | Domains asked | Contact file | HTTP 403 or 429 | Timeout, connection or TLS failure |
|---|---|---|---|---|
| .by | 41,680 | 135 | 2,146 | 4,432 |
| .im | 4,459 | 86 | 299 | 705 |
| Kosovo | 4,403 | 27 | 166 | 1,868 |

The blocked and unreachable domains stay unchecked. Many unreachable names on the Kosovo list may no longer exist, because the web graph keeps names that other sites still link to.

- Belarus: 32 entries. Two publish reporting rules: [Defiant](https://defiant.by/security/policy), with safe harbour and an acknowledgements page, and [BelFarmManager](https://belfarmmanager.by/security). The others are contact files. Most operators were matched to the company name and tax number that Belarusian sites publish. Energy Retail serves files on at least nine shops and is listed once.
- Kosovo: seven contact-only entries: AutoScan, Brickos, LOG Group, Kosova Post, tre plus, wecan and Universum International College.
- Isle of Man: one entry, [Alex Scott](https://scott.co.im/privacy-policy/), an app developer on the island. Nearly all other .im contact files belong to foreign gambling sites, a link shortener or private individuals.
- Filed under other countries: [Nema's policy](https://nema.im/security) in Germany, [Planning Portal IoM](https://planningportal.im/about) in the United Kingdom, [GenTwo](https://gentwo.com/) in Switzerland, [Musicians Without Borders](https://www.musicianswithoutborders.org/contact/) in the Netherlands and [Vatra](https://www.vatra-ks.net/contact/) in Albania, whose Kosovo site gives a head office in Tirana.

**Rejected**

- No operator or location established: [Klar's security page](https://klar.im/security) accepts reports and offers credit but names only its developer. [Aegis](https://aegis.im/security) accepts reports and names two companies without a country. [Evolution CMS](https://evo.im/bugs-security.html) is a community project. Also dev.by, PurpleLabs, MeTravel, Web/Brand, Web/Admin, Zagranica.by, ZORNA and Digital Passport in Belarus. dev.by's file gives security@devby.io, so recheck its legal notice.
- Not checked further: Thunderpick's [bug bounty page](https://thunderpick.io/bug-bounty) returned HTTP 403, and SharkScope's site timed out in the browser.
- Operators outside Europe: Accountable (Circo, Inc.) and Reverie in the United States, Fibonacci Impact in the United Arab Emirates, Broadcast in South Korea and OASIS in Canada.
- Another party's file: the parts platform abcp.online on 13 .by car parts shops, Webador, site.pro, Bitly, Moodle, Volt Europa, mijndomein.nl, and the Henkel, Roche, Daikin, Ozon, Yandex, Dr.Web, Bitrix24, Dodo and VINCI group files. Isle of Man Bank uses NatWest's programme.
- Host-generated files that expire at midnight one month ahead: 18 .by sites and six .im sites, including Byron's restaurant in Port Erin.
- A named employee's mailbox only: Kliffort Group in Belarus and Sigma VIG's Kosovo branch.
- Expired or without Expires: Volt Kosovo, BDO Kosovo, Toyota Kosovo, byweb.by, fcfortuna.by and mygadjet.by.

**Security teams.** TF-CSIRT and FIRST list eight teams in Belarus and Kosovo and none on the Isle of Man. GovCERT Kosovo and UBT CERT are already in the directory. CERT.BY publishes incident reporting only, as earlier passes found, and the [KOS-CERT](https://kos-cert.org/) front page carries alerts but no vulnerability intake; neither serves a contact file. BC-CERT.BY and ICT Academy CERT could not be reached. The Kosovo Police and Kosovo Security Force teams have no website in either list.

**Recheck soon.** Augustovo-Company's file expires on 2026-12-31 and Baltinstrument's on 2027-01-01, so neither was added. Strike.by's listed file expires on 2027-01-01.

**Link check.** All 137 URLs in the new entries returned HTTP 200. The local check of 4,264 URLs found 3,947 responding, 314 blocked and 3 dead, all from the Ticked entry that is already `unknown`.

## Host-inventory pass · Estonia, North Macedonia and Moldova · 2026-12-27

Same method, starting from every host that CC-MAIN-2026-51 holds under .ee, .mk and .md. Domains that timed out were asked again more slowly. The HackerOne, Bugcrowd, Intigriti and YesWeHack program lists were searched for the three countries, and a [software directory's list of Estonian bounties](https://saasbrowser.com/en/bug-bounty-programs-in-ee) supplied leads that were then checked at each publisher.

| Domain | Domains asked | Contact file | HTTP 403 or 429 | Timeout, connection or TLS failure |
|---|---|---|---|---|
| .ee | 51,109 | 479 | 1,918 | 5,200 |
| .mk | 8,703 | 59 | 304 | 797 |
| .md | 10,969 | 246 | 478 | 975 |

The blocked and unreachable domains stay unchecked. Each entry cites the page that names or locates its operator.

- Estonia: 73 entries. Three pay: [TrustSig](https://trustsig.eu/vulnerabilities/) (EUR 250 and 500), [Capgo](https://capgo.app/bug-bounty/) (up to 150 USD) and [Patchstack's WordPress and npm bounty](https://patchstack.com/bug-bounty/). Another 18 publish disclosure rules or run a program, among them [Luminor](https://hackerone.com/luminor), [LHV Pank](https://www.lhv.ee/et/turvanorkustest-teatamine/), [SEB Pank](https://www.seb.ee/en/vulnerability-reporting), [Skeleton Technologies](https://www.skeletontech.com/security/vulnerability-disclosure-policy), [Plausible](https://plausible.io/vulnerability-disclosure-program), [Cryptee](https://github.com/cryptee/web-client/blob/v3/security.md) and [Salv](https://salv.com/bug-bounty/). The other 52 are contact files, from Coop Pank, Enefit, Elisa Eesti and the public broadcaster ERR down to small shops.
- Telia Eesti's [contact file](https://www.telia.ee/.well-known/security.txt) names a HackerOne program whose page returned HTTP 404 without signing in, so the entry is `private-known` and cites the file.
- North Macedonia: nine contact-only entries, among them the [Pension and Disability Insurance Fund](https://www.piom.com.mk/.well-known/security.txt), the Civil Aviation Agency's [drone portal](https://drone.gov.mk/.well-known/security.txt) and Credissimo. No new disclosure policy was found.
- Moldova: 19 entries. Four publish rules: [Mogo Moldova](https://www.mogo.md/responsible-vulnerability-disclosure), [mform](https://mform.md/security), [TECHPLANET](https://techplanet.md/informatii/securitate/) and [XCORE](https://xcore.md/.well-known/security.txt), whose rules are inside the contact file. The others are contact files.
- Filed under other countries: [Skrift](https://skrift.md/security) in Norway, [Kello](https://kello.md/kontakt) in Poland and [CarInfo](https://carinfo.ro/confidentialitate) in Romania.

**Rejected**

- No operator established: [0.mk](https://app.0.mk/security), [Billberry](https://billberry.ee/security/) and [Stacktree](https://stacktr.ee/security) accept reports but name no company. [RynIQ's terms](https://ryniqo.com/legal/terms.html) still have a placeholder for the registry code. Also CatCosta, a-z.md, UusKorter and Eestispordiennustus. Aventurine Tech gives no legal name.
- Operators outside Europe: iSchedule, Drape and s.ee (United States), HackenProof, Inc., and Glia, whose [bounty](https://www.glia.com/security-bounty) belongs to its New York head office.
- Shop platform file: Gomag shops all serve `Expires: 2027-07-01T00:00:00Z` with the languages ro and en, seen on ten .md shops. Treat that pair as generated.
- Another party's file: a domain seller's 49 parked .md names, Webador, Bitly, Shoptet, Moodle, Line Media, and web agencies' mailboxes on customers' sites, such as sols.mk on Alkaloid's site.
- International groups' files belong to the group's own country: Swedbank, Tele2, Saint-Gobain, Henkel, Daikin, KION, Danish Agro and Barbora.
- Host-generated files that expire at midnight one month ahead, here 2027-01-27.
- Private individuals' sites, and files that give only a named person's mailbox at another domain.
- Expired, without Expires or not parseable: Tallinna Sadam, Selver, Zone, CERT-EE, NCSC Moldova, Toyota Moldova and BDO Eesti.

**Security teams.** FIRST lists CERT-EE, MKD-CIRT, MKD-GOV-CSIRT, CERT-GOV-MD, Moldova's cybersecurity agency and FideLiR. MKD-CIRT is already listed. The [interior ministry](https://mvr.gov.mk/en-GB/ministerstvo/cybersecurity) and [MKD-GOV-CSIRT](https://mdt.gov.mk/mk-mk/mkd-gov-csirt) pages in North Macedonia describe the teams, and no vulnerability intake was found on them. CERT-EE publishes incident reporting. Moldova's agency, asc.gov.md, returned HTTP 403. The Trusted Introducer list could not be read this time.

**Leads left for later.** Bigbank announced a [disclosure program on Bugcrowd](https://www.bugcrowd.com/blog/bigbank-launches-vulnerability-disclosure-program/), but the program page was not found and bigbank.ee returned HTTP 403. Patchstack keeps a directory of disclosure programs it runs for software makers, which could give leads in every country. Delacco and Comistar have not been assessed further. The Apollo Kino, CreditBun and Metal Storm sites returned HTTP 403 and Estateguru's returned 520, so their operators could not be confirmed.

**Recheck soon.** Files that expire within days and were not used: Scoro, Eesti Raudtee, Estonian Air Navigation Services, Tigo.mk and gig.md on 2026-12-31, and Tallinn University of Applied Sciences, Elektrilevi, Popularno.mk and Rotmar on 2027-01-01. The listed file of Request expires on 2026-12-31, SONK's on 2027-01-16 and ERR's on 2027-02-01.

**Link check.** The 325 URLs in the new entries returned HTTP 200 except two: luminor.ee blocks automated access, and Cryptee's GitHub policy was blocked for the command-line check but opened in a browser. The local check of 4,589 URLs found 4,265 responding, 315 blocked and 9 dead, none of them in the new entries. Three belong to Ticked, already `unknown`. Three belong to Verify.ge in Georgia, whose whole site returned HTTP 404 and which moved to `unknown`. Three belong to GOVCERT.LU, whose TLS certificate has expired; it stays active, so recheck it.

## Host-inventory pass · Malta, Andorra and Liechtenstein · 2026-12-27

Same method, starting from the 11,193 hosts that CC-MAIN-2026-51 holds under .mt, .ad and .li. Two steps are new. Official websites on other domains came from Wikidata, for organizations located in or tied to the three countries. The home page of every reachable site was read for links to a disclosure policy or bounty, to find policies without a contact file.

| Source | Sites asked | Contact file | HTTP 403 | Timeout, connection or TLS failure |
|---|---|---|---|---|
| .mt | 3,314 | 49 | 338 | 390 |
| .ad | 1,102 | 27 | 49 | 181 |
| .li | 5,407 | 128 | 188 | 637 |
| Wikidata, other domains | 898 | 29 | 74 | 195 |

The first run asked too many sites at once and 2,606 timed out. A slower second run brought that down to 90 and found 67 of the contact files, so always repeat the timeouts slowly. Of 10,078 home pages, 8,102 loaded; 20 matches led to no local policy that was not already known. Wikidata's query service rejects a browser user agent and states the label that automated clients should send. The HackerOne, Bugcrowd, Intigriti and YesWeHack lists held no program run from the three countries that was not already listed.

- Malta: six entries. [Housing Authority Malta](https://housingauthority.gov.mt/wp-content/uploads/2025/04/MT_CVDPolicy-v1.0.pdf) publishes the government disclosure policy GMICT P 0122. The [Institute of Tourism Studies](https://its.edu.mt/security.txt), [Relax Gaming](https://www.relax-gaming.com/.well-known/security.txt), the Diocese of Gozo, the Malta Table Tennis Association and Dickens publish contact files. The [UK Gambling Commission register](https://www.gamblingcommission.gov.uk/public-register/business/detail/37462) gives Relax Gaming's head office in Sliema.
- Malta Information Technology Agency moved from `unknown` to active. Its own site still returns HTTP 403, but the same policy text is readable at the Housing Authority, and eleven government sites, such as [hpdp.gov.mt](https://hpdp.gov.mt/.well-known/security.txt), serve a valid contact file for govmtCSIRT. CSIRTMalta stays `unknown`, because mdia.gov.mt also returns HTTP 403.
- Andorra: three contact files, from [Xarxa Informàtica Andorrana](https://xarxa.ad/avis-legal), the athletics federation and Sonimag.
- Liechtenstein: six entries. [SMART VALOR's bounty](https://smartvalor.com/en/news/bug-bounty) pays in its own VALOR token, up to 10,000 for a critical finding; the page dates from March 2022 and the current contact file links to it. PrismaLife, Liechtenstein Life, 3A Fund Management, sl.one and NEONSTUDIO publish contact files.
- San Marino: [Cashmatic](https://cashmatic.it/contatti-cashmatic-e-richiesta-informazioni/), found through its .mt domain, is based in Dogana.
- Filed under other countries: [verdigado](https://security.verdigado.com/policy.txt) in Germany, which sets rewards by severity; [Massive Mind](https://massivemind.ch/en/security), [Energy Web](https://energyweb.org/security/), [VSHN](https://kb.vshn.ch/kb/security_vulnerability_process.html), Concordia and ANULUM in Switzerland; [Sanoma](https://www.sanoma.com/en/responsible-disclosure-statement/) in Finland and its [Clickedu](https://clickedu.net/ca/declaracio-divulgacio-responsable/) in Spain; [Afoli](https://afo.li/en/about/) in Estonia; WebOké in the Netherlands; and URLR in France.

**Rejected**

- An IT provider's or agency's mailbox: sistemes@seidor.ad on the sites of the Andorran Financial Authority, Grup Becier and others; support@dachcom.ch on the Liechtenstein Financial Market Authority's site; info@hanut.io on two Maltese shops; support@pomino.ch on vaterland.li. For the same reason Naturland, listed earlier with the Seidor mailbox, moved to `unknown`.
- No operator or location established: [anon.li](https://anon.li/docs/security), [Net:Zero](https://net0.li/security/), urltiger, AIsh.li, macher.li, Standard Labs, SUMO and ares.mt. The page of Verein Familienchronik sits behind a bot check, so its location was not read.
- Operators outside Europe: Cosma (BigBoost AI Private Limited), Coral (Dubai), Registrar.li, Utopia, Kikoff and Skolarli.
- Private individuals: t01.li, Collins, Mark Dagostino and felix.ad. Aphroconfuso gives only a personal mailbox.
- Another party's file: Bitly, Nameshift, Webador, Line Media, Moodle, GlobaLeaks, Nextcloud, and a set of betting sites whose files all expire on 2027-01-13.
- Expired, without Expires or not parseable: BDO, Teatru Manoel, Obelisk, WasteServ Malta, Gymnathlon and KCL Home Centre.

**Leads left for later.** Malta's [Planning Authority](https://pa.org.mt/.well-known/security.txt) publishes a valid file, but its site blocks visitors by location. Gamanza in Baden, Hedaco International and Elpumps publish valid files and were not assessed further.

**Recheck soon.** Belsimpel's and Gomibo's shared file expires on 2027-01-01 and was not used. The listed file of verdigado expires on 2027-01-25.

## Host-inventory pass · Finland, Armenia and Jersey · 2026-12-27

Same method, starting from the hosts that CC-MAIN-2026-51 holds under .fi, .am and .je, plus official websites on other domains from Wikidata. Home pages of about 7,200 Finnish organizations were read for policy links.

| Source | Sites asked | Contact file | HTTP 403 or 429 | Timeout, connection or TLS failure |
|---|---|---|---|---|
| .fi | 145,700 | 1,906 | 10,700 | 9,135 |
| .am | 7,873 | 84 | 371 | 1,048 |
| .je | 1,241 | 18 | 64 | 167 |

A slow repeat of 4,059 Finnish timeouts found files of only two more organizations, both foreign groups, so the Finnish count is close to complete for sites that answer.

**How operators were tied to Finland.** Finnish sites usually print a Y-tunnus, the national business ID. Its last digit is a check digit, so a real one can be told from any other number. The [register's open API](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=0112038-9) then gives the legal name and town without a key. Where a company's own site shows no ID, the entry links to its register record. Public bodies and associations are often missing from the API, so those entries rely on the body's own site.

**What was listed.** A program, a published policy, or a contact file with a dedicated security mailbox at the organization's own domain. Public bodies and large companies were listed with whatever mailbox they publish. About 70 small Finnish businesses whose file gives only a general address, such as info@, or a named person's address were left out.

- Finland, programs: [Wolt](https://hackerone.com/wolt), [S-Pankki](https://hackerone.com/s-pankki), [Finnair](https://hackerone.com/finnair_vdp), [Aiven](https://bugcrowd.com/engagements/aiven-mbb-og), [VR Group](https://bugcrowd.com/engagements/vr-group-mbb-og1), [Posti](https://www.intigriti.com/programs/posti/postibugbounty/detail), [OURA](https://www.intigriti.com/programs/ourahealthoy/ouravulnerabilitydisclosureprogram/detail), [Wärtsilä](https://www.intigriti.com/programs/wartsila/wartsila-vdp/detail) and Quanscient on platforms, and [Dude](https://handbook.dude.fi/security-policy) and [Tuonetti](https://oma.tuonetti.fi/knowledgebase/112/Bug-Bounty--ohjelma.html?language=english) on their own sites.
- Finland, `unknown`: LähiTapiola. Its [2016 news item](https://www.lahitapiola.fi/tietoa-lahitapiolasta/uutishuone/ajankohtaista/1310388874909/) describes the bounty, but the HackerOne page now asks for a login.
- Finland, policies: 43, among them the Tax Administration, Veikkaus, Aktia, KONE, Valmet, Normet, Mirka and Bluefors. Several manufacturers name the EU Cyber Resilience Act as the reason.
- Nordea moved from Norway to Finland. The register shows its parent, Nordea Bank Abp, as a Finnish company.
- Finago Oy in Finland and Finago in Norway publish separate pages in the same group, so both are listed.
- Armenia: nine entries. [Mogo](https://www.mogo.am/responsible-vulnerability-disclosure) and [Mibio](https://www.mibio.am/security) publish policies; the Universal Health Insurance Fund, the Armenia Securities Exchange, ABAPharm, Energovest, Element, AimZone and Webdesign.am publish contact files.
- Jersey: [CoinShares](https://coinshares.com/.well-known/security.txt), [Komainu](https://komainu.com/.well-known/security.txt), Berrys and Ikigai publish contact files. The Government of Jersey's file now shows 2027-01-31 but still has a malformed time, so its entry is unchanged.
- United Kingdom: [Tiquo](https://www.tiquo.co/fi/bug-bounty), found through its Finnish page, pays rewards and is based in London.

**Rejected**

- Another party's file: Webador (53 .fi sites), Generaxion (65) and managed.fi (42), Tuonetti's and Dude's customers, Moodle, a cinema ticketing service, Nameshift, and files generated by a web host that all expire on 2027-01-27.
- Foreign groups with a .fi site, such as Henkel, Bosch, NIBE, Lidl, IKEA, Vend, TV4 and Vipps MobilePay.
- Crypto projects that use .fi for "finance" and name no Finnish operator, such as Lido, Curve, Yearn, Kerne, Ophis and Ocelot.
- Not Finnish: autotools.fi (already listed in Estonia), brie.fi (Germany), QuotedPart (United States), live-agent.fi (Slovakia) and starmoto.ee.
- Armenia: online car parts shops that share the file of abcp.online, Bitly, Google, Yandex, neogr.am (Romania), nexor.am (Bahamas), and files with only a Gmail address. Acba Bank's and the Central Bank's bounty contests were events, not standing programs. Krisp, ServiceTitan and WebWork AI have their head office in the United States.
- Jersey: strik.je (Netherlands), pca.je (France), Glencore (Switzerland), mydepositsjersey (United Kingdom) and Victoria College, whose file names a supplier.
- Expired or missing: Outokumpu's file expired on 2024-09-30.

**Leads left for later.** M-Files is a CVE numbering authority, but its policy page returns HTTP 403. Konecranes returns HTTP 403 for both its policy and its contact file. The National Library's file at theseus.fi is valid, but its sites sit behind a bot check. VCR.AM in Armenia has a [security page](https://vcr.am/en/p/security/site) and a valid file, but no page names the operator. The same goes for workx.am, docx.am, hotelx.am, mell.am and mnx.fi, which offers a bounty. brie.fi and more small Finnish firms can be added with the method above. The Jersey Cyber Security Centre still returns HTTP 429.

**Recheck soon.** Supercell and Mint Security expire on 2026-12-30. Yle, HUS, Fortum, Fennia, Amer Sports and Verda expire on 2026-12-31, the University of Turku on 2027-01-01, Supermetrics on 2027-01-31 and Verkkokauppa.com on 2027-02-01.

## Host-inventory pass · Albania, Faroe Islands and Ireland · 2026-12-27

Same method, starting from the hosts that CC-MAIN-2026-51 holds under .al, .fo and .ie, plus 2,517 official websites on other domains from Wikidata and 245 well-known Irish organizations. Home pages of 5,369 organizations from Wikidata were read for policy links, and crawled paths were searched for policy pages.

| Source | Sites asked | Contact file | HTTP 403 or 429 | Timeout, connection or TLS failure |
|---|---|---|---|---|
| .al | 6,220 | 78 | 291 | 771 |
| .fo | 1,905 | 135 | 109 | 174 |
| .ie | 66,916 | 861 | 4,269 | 9,436 |
| Wikidata, other domains | 2,517 | 94 | 208 | 513 |

A slow repeat of 2,409 timeouts and server errors found five more files, none of them usable. The Irish count is therefore close to complete for sites that answer.

**How operators were tied to Ireland.** Many Irish sites print a company number. The [open data API of the Companies Registration Office](https://opendata.cro.ie/dataset/companies) then gives the legal name, status and town without a key. Entries link to that record where the site's own page is less clear.

**What was listed.** The same rule as for Finland: a program, a published policy, or a contact file with a dedicated security mailbox or form. Public bodies and large companies were listed with whatever mailbox they publish.

**Groups with a legal head office in Ireland.** Accenture, Allegion, Aon, Johnson Controls, Medtronic, STERIS and Trane Technologies give an Irish address as their head office in US securities filings or on their own site, although most of their business is in the United States. They were filed under Ireland because the rule is headquarters, and the comment says so where it applies. Seagate gives Singapore and was left out. Eaton gives Dublin, but its policy page returns HTTP 403. Jazz Pharmaceuticals and Perrigo give Dublin, and no policy was found.

- Ireland, paid: [Flipdish](https://www.flipdish.com/security) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A555703%7D)).
- Ireland, policies and platform programs: [Glen Dimplex](https://www.glendimplex.com/en-ie/responsible-vulnerability-policy) ([operator](https://www.glendimplex.com/en-ie/contact)); [National Broadband Ireland](https://nbi.ie/security-vulnerability-disclosure-program-and-guidelines/); [Irish Centre for High-End Computing](https://www.ichec.ie/itsecurity/responsible-disclosure) ([operator](https://www.ichec.ie/about)); [AxxonSoft](https://www.axxonsoft.com/legal/axxonsoft-vulnerability-disclosure-policy) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A703205%7D)); [STERIS](https://www.steris.com/about/product-cybersecurity/coordinated-vulnerability-disclosure-process-at-steris) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A595593%7D)); [Medtronic](https://www.medtronic.com/en-us/e/product-security/coordinated-disclosure-process.html) ([operator](https://data.sec.gov/submissions/CIK0001613103.json)); [Accenture](https://www.accenture.com/us-en/support/company/accenture-responsible-disclosure) ([operator](https://data.sec.gov/submissions/CIK0001467373.json)); [Trane Technologies](https://www.tranetechnologies.com/en/index/company/corporate-governance/policies-practices-disclosures/product-security.html) ([operator](https://data.sec.gov/submissions/CIK0001466258.json)); [Johnson Controls](https://www.johnsoncontrols.com/trust-center/cybersecurity/response) ([operator](https://data.sec.gov/submissions/CIK0000833444.json)); [Allegion](https://hackerone.com/allegion) ([operator](https://www.allegion.com/en/about)); [Aon](https://hackerone.com/aon) ([operator](https://data.sec.gov/submissions/CIK0000315293.json)); [Experian](https://hackerone.com/experian) ([operator](https://www.experianplc.com/about-us/)); [AXA (Laya Healthcare)](https://www.layahealthcare.ie/privacypolicy/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A242048%7D)); [Mercantile Entertainment Group](https://mercantilegroup.ie/security-policy/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A497340%7D)); [KSI Computer Services](https://ksi.ie/vdp.html) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A438926%7D)); [xTrace](https://www.xtrace.ie/security/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A690758%7D)); [Mersus Technologies](https://mersus.ie/security/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A624394%7D)); [FrontDesk.ie](https://frontdesk.ie/security-policy/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A798461%7D)); [FiorLab](https://www.fiorlab.com/security) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A813471%7D)); [A1RO Technologies](https://a1ro.ie/security) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A814764%7D)); [PlanningLeads](https://planningleads.ie/security) ([operator](https://planningleads.ie/privacy)); [Get2Drive](https://get2drive.ie/policies/vulnerability-disclosure-policy/) ([operator](https://get2drive.ie/about/)); [Eclyde](https://www.eclyde.com/security) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A810069%7D)); [Cortona3D](https://cortona3d.com/en/support) ([operator](https://cortona3d.com/en/contacts)); [Phorest](https://www.phorest.com/security/) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A369210%7D)).
- Ireland, contact files: [LetsGetChecked](https://letsgetchecked.ie/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A531029%7D)); [Ryanair](https://www.ryanair.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A249885%7D)); [Grafton Group (Woodie's)](https://www.woodies.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A8149%7D)); [Teamwork.com](https://www.teamwork.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A313652%7D)); [Bon Secours Health System](https://www.bonsecours.ie/.well-known/security.txt) ([operator](https://www.bonsecours.ie/)); [Greenlink Interconnector](https://www.greenlink.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A536954%7D)); [VSware](https://vsware.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A492315%7D)); [NeoFertility](https://neofertility.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A833160%7D)); [O'Flaherty Funeral Directors](https://oflahertyfunerals.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A29284%7D)); [Vegvisir Systems](https://vegvisir.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A739905%7D)); [CallMeIE](https://callmeie.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A784516%7D)); [CourseCompass](https://coursecompass.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A810847%7D)); [Eirtight](https://chat.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A455988%7D)); [FourWinds Digital](https://fourwinds.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A831429%7D)); [Nomad AI](https://nomadai.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A796268%7D)); [Asbestos.ie](https://asbestos.ie/.well-known/security.txt) ([operator](https://asbestos.ie/about/)); [Artane Partners](https://artanepartners.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A795432%7D)); [KF.Social](https://kf.social/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A680584%7D)); [Aqta Technologies](https://testera.org/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A807530%7D)); [Evervault](https://evervault.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A633206%7D)); [Pragmatic Security](https://pragmaticsecurity.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A608450%7D)); [Rits Information Security](https://rits.ie/.well-known/security.txt) ([operator](https://www.ritsgroup.com/)); [Sorcery](https://sorcery.ie/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A674894%7D)); [WebSell](https://websell.io/.well-known/security.txt) ([operator](https://websell.io/about-us)); [TryBluff](https://www.trybluff.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A806006%7D)); [Stratavor](https://www.stratavor.com/.well-known/security.txt) ([operator](https://opendata.cro.ie/api/3/action/datastore_search?resource_id=3fef41bc-b8f4-4b10-8434-ce51c29b1bba&limit=1&filters=%7B%22company_num%22%3A790565%7D)); [EcoVision](https://ecovision.ie/.well-known/security.txt) ([operator](https://ecovision.ie/)); [SOLAS](https://www.solas.ie/.well-known/security.txt) ([operator](https://www.solas.ie/)).
- Albania: [Impact Studio](https://impactstudio.al/.well-known/security.txt) ([operator](https://impactstudio.al/)); [Square Software](https://square.al/.well-known/security.txt) ([operator](https://square.al/contact)); [CERT.AL](https://cert.al/.well-known/security.txt) ([operator](https://cert.al/privacy.html)); [Eleving Group (Kredo Finance)](https://www.kredo.al/.well-known/security.txt) ([operator](https://api.gleif.org/api/v1/lei-records/894500BZVSDPUEKGAB39)).
- Faroe Islands, all with the shared Sansir file: [Dátueftirlitið](https://www.dat.fo/.well-known/security.txt) ([operator](https://www.dat.fo/um-datueftirlitid)); [Heilsutrygd](https://www.heilsutrygd.fo/.well-known/security.txt) ([operator](https://www.heilsutrygd.fo/um-heilsutrygd)); [Heilsustýrið](https://www.heilsustyrid.fo/.well-known/security.txt) ([operator](https://www.heilsustyrid.fo/fo/um-okkum)); [Almannaverkið](https://www.av.fo/.well-known/security.txt) ([operator](https://www.av.fo/)); [Vinnustovnurin](https://www.vs.fo/.well-known/security.txt) ([operator](https://www.vs.fo/fo/um-vinnustovnin)); [Vørn](https://www.vorn.fo/.well-known/security.txt) ([operator](https://www.vorn.fo/um-okkum/samband)); [Veðurstova Føroya](https://www.vedur.fo/.well-known/security.txt) ([operator](https://www.vedur.fo/)); [Granskingarráðið](https://www.gransking.fo/.well-known/security.txt) ([operator](https://www.gransking.fo/fo/um-okkum)); [Samleikin](https://www.samleikin.fo/.well-known/security.txt) ([operator](https://www.samleikin.fo/fo/um-samleikan/um-samleikan)); [Strandferðslan](https://www.ssl.fo/.well-known/security.txt) ([operator](https://www.ssl.fo/)); [Tunnil](https://www.tunnil.fo/.well-known/security.txt) ([operator](https://www.tunnil.fo/um-tunnil)); [Port of Tórshavn](https://www.torshavnarhavn.fo/.well-known/security.txt) ([operator](https://www.torshavnarhavn.fo/)); [Framherji](https://www.framherji.fo/.well-known/security.txt) ([operator](https://www.framherji.fo/fo/um-okkum/virksemi)); [Reyði Krossur Føroya](https://www.redcross.fo/.well-known/security.txt) ([operator](https://www.redcross.fo/fo/um-reyda-kross/um-reyda-kross-foeroya)).
- United Kingdom, found on the way: [Cloudsmith](https://docs.cloudsmith.com/resources/bug-bounty-program) ([operator](https://cloudsmith.com/company/about)).

**Rejected**

- Another party's file: Happy Dealer (218 car dealer sites), Webador (82), OrderYOYO (62), Moodle, a chiropractor site builder, Shoptet, Bitly, and files generated by a web host that all expire on 2027-01-27.
- Foreign groups with an .ie or .al site, such as Allianz, Renault, Expedia, L'Oréal, Henkel, Flixbus, Statkraft, Ulster Bank and Deliveroo.
- Not Irish or Albanian: name.al and Jovie (United States), See Me Please (Australia), Find Service History (United Kingdom), Geneva Trading (Chicago), Intercom and Inscribe (head office not shown as Irish), Bitly customers under .al.
- Faroe Islands: about 90 more sites share the Sansir file. Only public bodies and larger organizations were added. Vinnustovnurin covers the telecoms, insurance, post and competition regulators, the company register and the immigration office, so those have no entry of their own.
- Small businesses with only a general or personal mailbox, private individuals, and sites that name no operator, such as onetime.ie, expense.ie, etf.ie, ephemer.al and one.ie.
- Expired: Atlantic Technological University, BDO Ireland, Glen Dimplex's and Grafton Group's own files. Glen Dimplex is listed for its policy and Grafton for the Woodie's file.

**Leads left for later.** Silver Gold Bull has a bug bounty page for its Irish shop, but returns HTTP 403 and looks Canadian. DiscoverJ has a full policy and names no operator or country. Eaton's policy needs an ordinary browser. OrderEasy in Albania asks for security reports on its security page and names no company. Bank of Ireland and Workhuman still publish no reporting route that could be verified.

**Recheck soon.** EcoVision, CourseCompass and Kredo Finance expire on 2026-12-31.

## Platform roster pass · all countries · 2026-12-27

This pass matched every public program on HackerOne, Bugcrowd, Intigriti and YesWeHack against `programs/`, in both directions. The owner asked whether the [bounty-targets-data](https://github.com/arkadiyt/bounty-targets-data) files were being used in full. They were not.

| Source | Programs | Listed before | Unmatched |
|---|---|---|---|
| HackerOne file | 424 | 78 | 346 |
| Bugcrowd file | 296 | 72 | 224 |
| Intigriti file | 122 | 87 | 35 |
| YesWeHack file | 47 | 32 | 15 |

**Cause of the gap.** `scripts/discover.py` reported a program only if a domain in its scope had a European ending, such as `.de`. Companies that only use `.com` were dropped without a message, and [the German log](de.md) had left the roster check open. The script now reports every program whose page is not in `programs/`, and marks it `?` when the scope gives no hint of a country. `tests/test_discover.py` covers this.

**Intigriti's own list is longer than the file.** Its [public program list](https://app.intigriti.com/api/core/public/programs) returned 202 programs against 122 in the mirrored file. It also includes suspended programs (status 4) and programs that researchers must apply to join (confidentiality level 2). The script now reads it too.

**How headquarters were settled.** For Atlassian app makers on Bugcrowd, the vendor page on the Atlassian Marketplace gives a postal address. Other operators were checked against the LEI register, their own imprint, terms or contact page. HackerOne program pages need a browser, so open status came from the roster and a sample was opened in Chromium.

**What was added.** 60 programs from the rosters and 17 from Intigriti's list. Telia Company moved to Sweden with TeliaCERT's contact address from the Trusted Introducer directory. Examples are Nextcloud, SoundCloud, Henkel, GetYourGuide, Fresenius, the German EUDI Wallet, InnoGames, Red Bull, Nord Security, vidaXL, VFS Global, Refined, META-INF and 30 app makers.

**What was corrected**

- Seventeen Intigriti programs that were listed as active are suspended, so they are now `paused`. Randstad's is suspended too, but its own policy page still works. Monzo has reopened. Klarna has paused reports until 2027-01-11.
- Nordea, Norsk Hydro, Telenor and Handelsbanken in Norway pointed to HackerOne pages that say "There are no known guidelines for reporting potential security vulnerabilities to this organization". Those are placeholders, not programs. The entries are kept as `unknown`.
- Gjensidige had the same placeholder and is now listed for its own contact file. Telia had it too.
- SAP's invitation-only program page on Bugcrowd can be read again.

**Rejected**

- Head office outside Europe: Intercom, Semrush, 3CX (head office in Tampa), Veeam, Spacelift, eToro, Elementor, inDrive, Playtika, Deribit, 1win, EPAM, ClickHouse, Business Insider, Assa Abloy Americas, Flywire, Grafana, Uphold and Daytona.
- ICI Paris XL, Kruidvat and Watsons run under AS Watson in Hong Kong. GRW Trading, which belongs with vidaXL's shops, is in the United Arab Emirates.
- Omarchy, Monero, Tor and similar projects have no head office in one European country.
- Dutch Beginners looks like a one-person business.
- The WHO COVID-19 app program has an empty page and no response history.

**Leads left for later.** Head office not settled: Nexo, Deriv, mateco, PornBox, Ideals and PeopleCert. OST Consulting has a Belgian domain but no address. Revive Adserver's site blocks automated reading. Pixabay, Pexels and remove.bg belong to Canva, and remove.bg closed its own site on 2026-12-01. 12Build's page gives no address. Randstad's Dutch and German units GULP, Yacht and BMC have suspended programs of their own.

**Recheck soon.** Gjensidige's contact file expires on 2026-12-31. Klarna says it reopens on 2027-01-11.

## Community list pass · all countries · 2026-12-27

The owner pointed to three public program lists. This pass matched all of them against `programs/`.

| List | Programs | Matched an entry | What was new |
|---|---|---|---|
| [lissy93/bug-bounties](https://github.com/lissy93/bug-bounties), platform and independent files | 3,201 | 523 | Main source of leads |
| [sean-lawless/disclose](https://github.com/sean-lawless/disclose), an old copy of the disclose.io list | 867 | 84 | 94 names in no other list, mostly closed HackerOne pages |
| [projectdiscovery/public-bugbounty-programs](https://github.com/projectdiscovery/public-bugbounty-programs) | 805 | 123 | 17 names in no other list |

2,156 of the 2,433 programs in the current disclose.io list, which `scripts/discover.py` already reads, are also in the lissy93 list. The script only reports entries from it with a European country domain, so European companies on `.com` had been missed there too.

**Method.** The three lists were merged and the four platforms from the roster pass removed. 325 names that could have a European head office were opened in Chromium at the organization's own page. Contact files were read for all their domains. Head office came from the LEI register, or from the organization's own imprint, terms or contact page. The lists themselves were used only as leads: many of their links are dead or point to a changed company.

**What was added.** 180 entries. The largest groups are in the Netherlands, Germany and the United Kingdom. Examples are BASF, Schneider Electric, N26, JetBrains, Port of Rotterdam, De Nederlandsche Bank, NXP, IKEA, Shell, Polestar, Blender, KDE, Ubuntu, MikroTik, GMX and WEB.DE.

**Location check.** All 73 LEI records used as a source were read again and their country matches the file each entry is in. That check also moved TYPO3 from Germany to Switzerland, where its association is registered.

**Listed as `unknown`.** Eight sites refuse automated reading and were only seen through a web search: Albert Heijn, PGGM, Port of Amsterdam, Volvo Cars, Jisc, GSMA, Barco, MONETA Money Bank. They need a check in an ordinary browser.

**Rejected**

- Group outside Europe: DRACOON, ownCloud and Zivver (Kiteworks), Currencycloud (Visa), Radiometer (Danaher), Ravelin (Worldpay), domainFactory, Avast, AVG and Avira (Gen Digital), CodinGame (CoderPad), Dentsu, Fountain, Prezi, Tidio, Screenly, Skylight and OllyGarden.
- Page gone, company closed or renamed: Viadeo, Pushfor, StarLeaf, Clocktimizer, Predica, Finleap Connect, PCextreme, Nixu, Intuo, Crashtest Security, Twizo, Signhost, Aproplan, British Gas Evolve, Magix and Monetha.
- No reporting route on the page: administrator.de, korukids, Splio, TVprofil, Gexsi, Caspar Health and Cosyfeet, whose contact file links to Magento.
- Private individuals and hobby sites, such as jamieweb.net and internetwache.org. The Effective Altruism Foundation is in liquidation.

**Leads left for later**

- Blocked or erroring here: Bynder, Catawiki, Channable, Air Miles, Make, Bigbank, Outpost24, Billogram, Partnerize, Contentful, Schuberg Philis, Z-CERT, National Lottery, Mt Pelerin, Garantibank and ilionx. Z-CERT and Make have reporting pages according to web search.
- Page works but head office not shown: Geckoboard, Surevine, Stremio, Web3 Foundation, The Things Network, vobeSoft, Pactum, Buddy, Superside, TradingView, SpectroCoin, Jumia, Lisk, Instant Gaming, MariaDB, Printful and Arduino.
- Policy moved and not found again: CCV, Dualog, Hex-Rays, CENTR, 3GPP, Easyname, PushPushGo, Fondy, Fontys, Ticketcounter, Zerocopter, Limawi and Mercedes-Benz's old page. Zabbix, Tuta and Pathé have pages that need a closer read.
- 94 HackenProof programs and the Immunefi programs in these lists are crypto projects that mostly name no operator.

**Recheck soon.** KNB expires on 2026-12-28. World4You, Billie, Agicap, Groningen Seaports and Flatpay expire on 2026-12-31. Greenbone and AFAS expire on 2027-01-01.

**Link check.** The local check of 6,174 URLs found 5,798 responding, 363 blocked and 13 dead. In the new entries only NXP's two pages answered 404 to the command-line check, and both open in a browser. The other dead links are older entries: Ticked, Verify.ge, S-Pankki's contact file, and GOVCERT.LU, whose certificate has expired. Worldline and the late source links were checked separately.

## Host-inventory pass · Greece, Croatia and Hungary · 2026-12-27

**Method.** Same as the earlier host-inventory passes. 235,635 domains were asked for a contact file.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .gr | 143,069 | 812 | 12,769 | 12,683 |
| .hu | 54,006 | 447 | 4,057 | 6,433 |
| .hr | 38,560 | 421 | 1,173 | 2,878 |

Most files belong to foreign groups or to web agencies that put their own address on customer sites. The rest were matched to the domain they sit on, and home pages were read for policy links. The operator was confirmed on the organization's own imprint, terms or contact page, or in the LEI register.

**What was added.** 54 entries: Hungary 22, Croatia 21, Greece 9, and one each in the United Kingdom and Sweden. Two are paid: ConfigCat, with 5 to 500 USD, and Infobip, at its discretion. MottaSec, Visto, PolyOS, Kühne, Pannónia Nyugdíjpénztár and Tresorit publish a policy or a security mailbox. Twelve of the Croatian entries are public bodies in and around Zadar County that use the same style of contact file.

**Rejected**

- Agency and vendor files on customer sites: lineweb.gr, wmd.hr, wpj.cz and shoptet.cz. The mailbox belongs to the agency.
- Foreign operators on local domains: evity.hr (Swedish text), flair.hr (Salesforce product), lizensa.gr (postal address in Warsaw), 123ink.gr, belenka, websupport.hu and the many brand sites. Colossyan is run by a United States company.
- General or personal mailboxes only: HAK, Zadar County, AAI@EduHr, Brod-Posavina County, Ludbreg, OPEKA, Arena Centar and SecNews.
- Test text or broken policy: britannicaschool.hu gives a sample address, and rubin.hu links to a PDF that does not open.
- Expired: Masoutis, AIME, Rossmann Hungary, Gottwald and Evion Radio.

**Leads left for later.** A security mailbox exists but the page does not name the operator: Vendora, 24ores, Krenos, Racket.gr, IWH, Qorect, CloudSchool, Buddy, ITSec, CryptoTools, Replyo, OMAG, Preds, vps4you.hu and Jófogás, whose site blocks automated reading. 3,053 organization websites outside the three country domains, taken from Wikidata, were not asked for a contact file.

**Also checked.** Bug Bounty Switzerland's own program is SignalFisher, which is already listed. Coop's page on that platform is no longer available.

**Recheck soon.** Inter Ambulance expires on 2026-12-31, Storeinn on 2027-01-01, the Rényi Institute on 2027-01-02 and Tresorit on 2027-02-01.

**Link check.** The local check of 6,349 URLs found 5,966 responding, 368 blocked and 15 dead. No new entry has a dead link. RomiX reset the connection during the check but opened in a browser earlier the same day. The University of Trás-os-Montes e Alto Douro's site answered 404 and should be rechecked.

## Host-inventory pass · Türkiye, Serbia, Bulgaria and Cyprus · 2026-12-27

**Method.** Same as the earlier host-inventory passes. 194,325 domains were asked for a contact file. The 22,978 that timed out or gave a server error were asked a second time at a slower pace, and the table shows the result after that.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .tr | 118,570 | 1,131 | 4,309 | 11,188 |
| .rs | 42,645 | 543 | 1,076 | 5,893 |
| .bg | 27,941 | 454 | 1,455 | 1,336 |
| .cy | 5,098 | 57 | 262 | 555 |
| .срб | 71 | 2 | 1 | 23 |

About 4,400 pages at common policy addresses were read on the same domains. 5,693 official websites from Wikidata on local domains were read for policy links, and 11,408 on other domains were asked for a contact file. That second group includes the websites left over from the Greece, Croatia and Hungary pass. The search for the organization's own mailbox now also covers Turkish, Serbian and Bulgarian words, such as guvenlik.

**What was added.** 75 entries: Türkiye 45, Bulgaria 12, Cyprus 5, Serbia 3, Germany 2, the United Kingdom 2, and one each in Croatia, Greece, Hungary, the Netherlands, Poland and Switzerland.

- Paid: Tothemoon in Cyprus, with 50 to 50,000 USD on HackenProof. Bitexen in Türkiye is on HackenProof too, but paused.
- Published disclosure policies: ePati, First Point, CarbonEmit, cdn.com.tr, Codeo, Evlek and hangel in Türkiye, Away.bg, Blueberry Software, eFellows and Industrial Software in Bulgaria, Keepnet Labs in London and Keenetic in Germany.
- Keenetic's own bounty is paused while it moves to a private Bugcrowd program, so it is listed as a disclosure policy.
- Credissimo has separate contact files in Bulgaria and North Macedonia. The North Macedonian entry is now a unit of the group.

**Rejected**

- Head office outside Europe: SOCRadar, Brandefense, CAKE.com, Invicti, Telerik, Jotform, GetBlock, Deep Pixel, FlyDeal and Seam Agency.
- Foreign operators on local domains: the many brand sites, çelikhalat24 (a German shop) and Vinetka24 (Utrecht). The contact files of ACO, adesso, Beiersdorf, BDO, Coface, IMCD, Jungheinrich, Renishaw, SMA and Tchibo belong to the parent company.
- Agency mailboxes on customer sites, among them Bom Ajans and Sahne Medya.
- Personal mailboxes and private individuals: Baro.com.tr, Heine docs and Vyarno.
- Expired: Boyner, Akçansa, UnikeyTerra, BeautyPro, sn.rs and Sirma.
- No reporting text on the page: Firlat, 361 Derece and Bidora, which has one sentence in its privacy policy.

**Leads left for later**

- The operator is not named or not located: G·SPACE, gdenapecanje.rs, bookmaker-ratings.rs, Viva Bend, foursoftware, takesushi, ucuzwebtasarim, ahost, staff.bg, Seda Elektronik, Estetik Rehberi, Türk Mühendis, SesLab and Vean Tattoo.
- Site blocked, down or not loading here: BtcTurk's reporting page, eSky, Kumru Group, Haviksan, billet.com.tr, underweb.rs and aide.tr.
- Head office not settled: Nexo, Playrix, Tickmill and myPOS.
- Policy page worth another look: Atabaş Global, Kasy.bg, Nullbyte.bg, DSET, Kantex and Empo.
- The incident teams of Hepsiburada, İşbank, Turkish Airlines, Türk Telekom, Turkcell, Yapı Kredi and SRB-CERT are members of FIRST, but no public route for vulnerability reports was found.

**Recheck soon.** Keenetic expires on 2026-12-30. İyikoyuncu, Çolakoğulları and PEB expire on 2026-12-31, and HyperLife on 2027-01-01.

**Link check.** The local check of 6,567 URLs found 6,188 responding, 363 blocked and 16 dead. One dead link was new, Bitexen's contact page, and it was replaced. All 237 new URLs, including the ones added after the full check, then answered. Older links to recheck: Johnson Controls' contact file (404), Verify.ge, S-Pankki's contact file, Ticked, and GOVCERT.LU, whose certificate has expired. NXP's two pages and Kühne's reporting page answer 404 to the command-line check but open in a browser.

## Host-inventory pass · Ukraine, Romania, Portugal and Italy · 2026-12-28

**Method.** Same as the earlier host-inventory passes. 448,744 domains were asked for a contact file, and the ones that timed out or gave a server error were asked a second time at a slower pace. For Ukraine, Romania and Portugal every domain in the December Common Crawl index and the top-site lists was asked.

**Italy is only partly covered.** It has 725,947 domains. The pass aimed at the 34,709 that matter most: 20,532 in top-site lists, 7,634 with a page address that looks like a policy, and 6,543 public, school and municipal domains. Of those, 22,034 answered, 4,429 names no longer exist, 4,329 sit at large hosting providers that were not reached, and 3,917 gave no answer. It also asked 47,678 of the most captured other domains, and 31,462 answered. Many small Italian sites sit on Aruba, and the network gateway limits how often one session may connect to one hosting provider. The pass stopped asking there once the gateway refused. About 650,000 other Italian domains have not been asked.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .ua | 124,751 | 476 | 7,285 | 10,755 |
| .ro | 161,356 | 5,466 | 6,033 | 7,538 |
| .pt | 86,489 | 918 | 4,526 | 6,655 |
| .it | 76,148 | 932 | 3,526 | 23,751 |

Pages at common policy addresses were read on the same domains.

**Two reader faults, both fixed.** The page reader sometimes stopped after the first part of a page, and the link filter skipped addresses ending in "disclosure" or holding "/product". Policy pages and home pages from the earlier host-inventory passes were read again with the fixed version. That second reading found one missed program, Duodecim in Finland.

**Parent groups were being missed.** Local sites often publish the contact file of a parent group. Earlier passes rejected those as foreign operators without checking whether the parent was listed. This time every contact or policy domain in all contact files collected so far was compared with the directory. 2,139 were not listed, and each was asked for its own contact file. That added more than 100 European groups, among them Lidl, Thomann, dm-drogerie markt, KION, HERMA, Coface, IMCD and Dürr. Head offices come from the legal entity register or the imprint.

**The Cyber Resilience Act shows up in the results.** Since 11 September 2026 makers of digital products must report exploited vulnerabilities, and small Italian manufacturers now publish disclosure pages. Coesia alone has 18 listed subsidiaries. MCZ, FAAC, IMA, Mecc Alte, Riello UPS, Zorzan, Frigotel, Nexo Labs and Metal Work are others. Product security pages are worth a search of their own in Germany and Spain.

**What was added.** 441 entries: Romania 89, Italy 87, Germany 64, Ukraine 39, Portugal 34, the Netherlands 19, the United Kingdom 18, France 18, Czechia 12, Sweden 10, Switzerland 9, Poland 7, Austria 5, Slovakia 4, Norway 4, Belgium 3, Denmark 2, Finland 2, Ireland 2, San Marino 2, Slovenia 2, Spain 2, and one each for the international organizations page, Albania, Cyprus, Malta, Latvia, Lithuania and Türkiye.

- Paid: SumUp, loveholidays and Holidu run private bounties on HackerOne. CoreTech in Milan pays 50 to 2,000 EUR but its program is paused. Jumpseller, Mintlayer, LiveAgent and Post Affiliate Pro have public bounty pages.
- State and public bodies: Ukraine's Central Election Commission, which publishes a bugbounty mailbox, its Ministry of Foreign Affairs, ARMA and the Deposit Guarantee Fund, Romania's CNPP and ISCIR, and ENAV in Italy.
- Published disclosure policies or reporting pages: PeaceLink, noze, Nexo Labs, Zorzan, Webmaster360 and Fantini Sud in Italy, Biotus, Pethouse, Top Rope and UGLA in Ukraine, Evaneos in France, and Dürr in Germany.
- G DATA was already listed with an expired file. Its current policy is now linked, and it mails gifts for confirmed reports.
- Found through Italian sites late in the pass: adidas, La Redoute, Leroy Merlin, Canon Europe, komoot, Open Fiber and Multiversity. Canon Europe is listed in the Netherlands as a unit of its Japanese parent, because it runs its own contact route there.


**Rejected**

- Head office outside Europe: SendPulse (its bounty is run by a US company), Radiometer, Sysmex Europe, Play Digital Signage, R.A Jones of Coesia, Just Flow It, SHUA Fitness and the ABCP car parts shops.
- Vendor or agency mailboxes on customer sites: Prevencia, the Bistrița-Năsăud agriculture office and the Verind form, which is Dürr's.
- Platform files served on customer domains: Jumpseller, Moodle and Cabanova.
- A policy link that no longer opens, with only a general mailbox: AFTECH, Pidval, Transart and Geoagiu.
- Not an organization's own route: montidaunimeridionali.it (now a casino page), UMD Group, Suppligator and knit.ro, which holds demo data.
- Small sites whose agency, ITKIN.studio, wrote the same file for each: ArtAqua, Klyova, Coffee Exclusive and IT Specialist.
- A general mailbox or a page about privacy only: Savee, Corrigo, Lizensa, Class Editori and Agrico.
- Sole traders, who are not listed by name: Fortier.IT and the Holtwick apps.
- AURA pays app credits to its own users for bug reports, and its operator is not named.

**Leads left for later**

- Page blocked or empty here: METRO AG, Weidmüller, Bensaude, Mont Blanc Romania, p2d.ro, Doctorul Zilei, Sistematica, ModulaCare, Bitlo, Şişecam, Port Invest and dentalmap.ro.
- Operator not named or not located: Calvi & Partners, MedTransfer, Team Duemila, Cartesiani, KabyNode, moment.ro, Recotech, Sfântul Constantin Hospital, Pizza Hut Romania, Booking Experts, Burzcast, Holland & Barrett, English-Online, vean-tattoo, merit.legal, volte.ro and insightlearn.cloud.
- Italian contact file seen, but the parent's own site blocks reading or its operator page is unread: Digitec Galaxus, ManoMano, idealo, Instapro, Wamiz, Yoopies, DNXcorp and RealAdvisor.
- Also open: DATEC pro in Hamburg, behind The White Knight Labs, has a vulnerability reporting page. Whistleblowing.it, italiamilitare.it, Sorelle Ronco and Osservatori.net need a second look.
- Head office not settled: Yalantis, tombola and JOOLA.
- Site blocked or down here: Greenweez, kg.ua, SoccerPlayer and Sport Paradise.
- Volunteer groups whose operator is not named: IT Army of Ukraine and DrukArmy.

**Recheck soon**

- 2026-12-30 and 2026-12-31: Keenetic, Vchasno, Ca' Foscari, ISGroup, GLS, INL, Jet Ski Adrenalin, Trusted Shops, Apelonemed, Porsche Informatik, HERMA, Holidu, KION, rackSPEED, RegioHelden, Storck, Galliker, Coface, IMCD, Forex and Frații Popeea School, Mirjan24, One AM, ARSENAL Insurance, Ukraine's Ministry of Foreign Affairs and its Central Election Commission.
- 2027-01-01 to 2027-01-04: Graphic Open Systems, Neoteck, Lifemed Art, dm, InstaVolt, Reclamaster, Neverhack and Lameco. KR. Laboratories follows on 2027-01-10.
- 2027-01-31: Instituto Hidrográfico and Intellias.
- Already expired: Imobox, PODUSHKA, Credipass, Raiffeisen Information Service, Rivne Regional Energy Supply Company and the Ukrainian Deposit Guarantee Fund.

**Link check.** On 2026-12-28 a full check of 7,765 URLs, run before the last batches were added, returned 7,387 ok, 363 blocked and 15 dead. The dead ones were GOVCERT.LU (expired certificate), Ticked, Verify.ge, NXP, the S-Pankki file, PODUSHKA and Andele Mandele, and the last two are fixed. The URLs added after that were checked separately: none returned 404, and about 35 block automated reading.

## Host-inventory pass · Spain, Czechia and Slovakia · 2026-12-28

**Method.** Same as the earlier host-inventory passes. 633,538 domains were asked for a contact file. Domains came from the December Common Crawl index and the top-site lists. Slovakia was asked in full. For Czechia and Spain the pass asked 250,000 domains each, starting with top sites, pages whose address looks like a policy, and public bodies, then the most captured others. Czechia has about 370,000 domains in the index and Spain about 334,000. The rest have not been asked.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .sk | 133,538 | 6,435 | 9,378 | 14,643 |
| .cz | 250,000 | 23,594 | 31,014 | 17,698 |
| .es | 250,000 | 2,299 | 9,428 | 23,949 |

Most contact files belong to site builders, hosts and shop platforms and were set aside. The rest were matched to an operator through the Czech business register, the legal entity register or the site's own legal page.

**New source: the CVE partner list.** Every [CVE numbering authority](https://www.cve.org/PartnerInformation/ListofPartners) must publish a disclosure policy, and the list gives its country. Of 586 partners, 165 are European and about 105 were not in the directory. Each policy page was opened and 67 organizations were added, plus Secomea and IDBS after a second look. Repeat this comparison every few months, because partners join often.

**What was added.** 293 entries: Czechia 115, Germany 41, Spain 38, Slovakia 36, the Netherlands 11, France 9, Denmark 7, the United Kingdom 5, Poland 5, Switzerland 4, Austria 4, Sweden 3, Norway 3, Italy 2, Lithuania 2, Türkiye 2, and one each for Finland, Ireland, Portugal, Belgium, Latvia and Romania.

**Rejected**

- Partners that only report flaws in other companies' products: SCHUTZWERK, OpenSource Security, SEC Consult, Toreon, HackRTU, VulNow, Grayback, Secur0, Security4Media and AppCheck.
- Head office outside Europe: Snyk, Neo4j, WPScan, Snow Software and Play Digital Signage. Qoria Spain uses the policy of its Australian parent.
- Agency or vendor mailboxes on customer sites: WPJ, BlueGhost and web-revolution customers in Czechia, and the plugin form of one Basque agency on about ten Spanish sites.
- Sole traders and private individuals, who are not listed by name.
- A general mailbox with no reporting section: several Czech and Spanish shops.

**Leads left for later**

- Partner policy page blocked or empty here: VulDB, SBA Research, upKeeper, OMICRON, Alias Robotics, DFINITY, systemd, Bareos, Collabora, NATO NCSC, CODRA, SafeSource Lab, Bull, Circutor, TR-CERT, Ribose, S21sec and Fsas Technologies.
- Contact file seen, but the operator page is blocked or does not say where it is based: idealo, Helloprint, Betway Spain, tombola, Yoopies, Wamiz, Superstruct, RealAdvisor, Lucca, Albastar, Alexphone, Litmind, Cool Tabs, MapUs, Pleh, Dredes and Zinn Digital.
- Czech and Slovak files whose operator was not located: Dimenso of the TTC group, IDEA Systems, e-gaming, 1url.cz, Regino, Brand Force, Dexa, Elnec and portalvs.sk.
- QuantumChat in Barcelona province has a security page and a support mailbox, but its reporting section was not read.
- SNYFT and Unlock Security answer GitHub's link checker with an error on some runs and open normally elsewhere. Do not remove them on one failed run.

**Recheck soon**

- Files that end on 2026-12-31: ComAp, STREICHER, DIGINEX Technology and SNYFT. Nux and LamaPoll follow on 2027-01-01, and Gomibo on the same day.
- Already expired: Písek Hospital, Rotom, RedSión, AI-Squads, easyname, FaceUp, Logic4, Triple and Ontinet.

**Link check.** On 2026-12-28 a full check of 8,826 URLs, run before the last Spanish batch was added, returned 8,227 ok, 585 blocked and 14 dead. Nine of the dead ones are older entries: GOVCERT.LU (expired certificate), Verify.ge and the Canton of Jura. The other five, SNYFT and Unlock Security, fail only on some runs and open normally from elsewhere. The URLs added after that were opened separately and none returned 404.

## Host-inventory pass · Poland · 2026-12-28

**Method.** Same as the pass over [Spain, Czechia and Slovakia](#host-inventory-pass--spain-czechia-and-slovakia--2026-12-28). Poland has about 531,000 domains in the December Common Crawl index and the top-site lists. The pass asked 250,000 of them for a contact file: top sites, pages whose address looks like a policy and public bodies first, then the most captured others. About 281,000 have not been asked. Operators were matched to the Polish court register, the legal entity register or the site's own legal page.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .pl | 250,000 | 5,123 | 8,758 | 18,717 |

17,765 Polish pages with a policy-like address were read, and 374 parent or contact domains named in the files were asked for their own file.

**The state bug bounty was already listed.** NASK and CERT Polska opened a paid program for public bodies on hack.cert.pl in 2026. Press reports name gov.pl, NASK, CERT Polska, the Władysławowo commune and the mSzyfr messenger as the first participants. Look there for new public bodies every month.

**The Cyber Resilience Act shows up again.** Polish makers now publish product security pages: AAT, Brager, Grenton, Lumel, Merrid, PESA, Kombud and Proline.

**What was added.** 96 entries: Poland 78, Germany 14, and one each for Switzerland, the Netherlands, Austria and Spain.

**Rejected**

- Head office outside Europe: Intel, Autodesk and the ABCP car parts shops. Roger follows the policy of its parent ASSA ABLOY.
- About fifteen IPTV sales sites that share one template, plus a game boosting site. None names an operator.
- Sole traders and private individuals, who are not listed by name.
- Agency or vendor mailboxes on customer sites: STAS Poland, Metalbit and MasterEdukacja.
- A general or personal mailbox only: Pietrowe, KKN, Końskowola, Skribly, Flydeal, eparagony.pl and UOKiK, which sends incidents to CSIRT GOV.
- Hosting files with one contact and a one-month expiry, made anew on each request.
- Local sites of groups already listed: Vilgain, Dasonele, Daikin Europe, Drahtseile24, inFakt of Visma and Paysera.

**Leads left for later**

- Site or operator page blocked here: Jakdojade, Bricoman Poland, Compit, Lux Perfumy and Prymus AGD.
- Operator not named or not located: Bookero, Niebezpiecznik, CLOAKED, Cyberowi, InfoMeteo, Kultura w Zasięgu, UMGI, Best of Five, Sockio, DPK System, e-Sobotka, iBizz and Find Service History.
- Netia publishes an incident response profile with a form, but it does not mention flaws in its own systems.
- BDO Poland uses the mailbox of BDO's global office. The Staromiejski Dom Kultury file has a broken contact address.

**Recheck soon**

- Rossmann ends on 2026-12-31 and Merrid Controls on 2027-01-01. The PESA file expired on 2026-07-02, but its policy page is current.

**Link check.** On 2026-12-28 a full check of 8,990 URLs, run on the first Polish batch, returned 8,474 ok, 508 blocked and 8 dead. All eight are older entries: SNYFT, which fails only on GitHub's checker, Verify.ge, which is marked unknown, and the Canton of Jura. The Polish URLs added after that were opened separately and none returned 404.

## Host-inventory pass · Lithuania, Latvia, Iceland, Luxembourg, Georgia and Kazakhstan · 2026-12-28

**Method.** Same as the pass over [Poland](#host-inventory-pass--poland--2026-12-28), but with no cap: every domain found for the six countries in the December Common Crawl index and the top-site lists was asked for a contact file, 173,833 in all. Latvian operators were matched to the official company register. The Lithuanian register refused automated access, so Lithuanian operators rest on each site's own legal details.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .lt | 62,003 | 557 | 2,634 | 8,009 |
| .lv | 28,786 | 337 | 2,046 | 2,758 |
| .is | 17,713 | 193 | 1,096 | 1,537 |
| .lu | 17,802 | 414 | 863 | 1,775 |
| .ge | 12,641 | 202 | 378 | 1,559 |
| .kz | 34,888 | 175 | 3,094 | 3,460 |

About 12,700 pages with a policy-like address were read, with search words in Lithuanian, Latvian, Icelandic, French, German, Georgian, Kazakh and Russian. Parent and contact domains named in the files were asked for their own file. That is how DNB, BIT, SMS group, UX and FERI were found.

**Vilnius pays for flaws.** The city runs a yearly contest with prizes from 70 to 3,000 EUR. The 2026 round opened on 29 July and closed on 6 August, when the prize fund ran out. The entry is marked paused. Check for a new round in summer 2027. The city site blocks automated reading, so the entry rests on press reports and search results that show the rules page.

**The Latvian national platform is fully covered.** cvd.cert.lv lists 32 programs and each one is in the directory.

**What was added.** 66 entries: Kazakhstan 19, Lithuania 13, Iceland 10, Latvia 8, Luxembourg 4, Georgia 3, Germany 3, the Netherlands 2, and one each for Russia, France, Belgium and Norway.

**Corrected**

- Request moved from Estonia to Latvia. Its policy names a company in Riga.
- Dead source links of DOLD, ICIG Business Services, Grenton and Wetrok now point to working legal pages.

**Rejected**

- Operator outside Europe: Olive, DonateTh.is, DID.is and bushido (United States), Vulnesis (Australia), SOTI (Canada), and the ABCP car parts shops.
- Casino names such as slots.lv and ignitioncasino.lv that advertise a bug bounty. They look like clones or belong to operators outside Europe.
- BG Baldai. A generator made its file, which still tells the owner to replace the placeholder address.
- A general mailbox only and no policy found: Merchbarinn, whose linked policy page is missing, energy.lv, Codify and similar small sites.
- Sole traders, private individuals and hobby sites.
- Already covered by the group: Paysera Georgia, MediaMarkt Luxembourg, DEEP of POST Luxembourg.

**Leads left for later**

- Operator not named or not found: Hybrid War Tracker, H1 Studio, e2.lu, IO Consulting, webo.ge, Yoopies, Straetus, Hubor and the auviras.lt and anjese.lt shops, which block automated reading.
- Garmur in Iceland has a full policy for several tools, but says its company registration is pending.
- Critical Security in Vilnius lists a policy page that came back almost empty.
- Third Light in Cambridge has a policy, but belongs to PhotoShelter in the United States.
- Kazakhstan and Georgia, operator not named or site blocked: Jet Finance, memleket.kz, UWork, nrg-max.kz, Dezsatu, Baq Stroy, Carguru, Kazinsys, Euromaster Georgia, OMO, Tether Georgia, AI IA Labs and the local 1xBet site.

**Recheck soon**

- Request, Allianz Luxembourg and Botzen.lu end on 2026-12-31 and Rocket assistance on 2027-01-01. The Reykjanes Tech file expired on 2024-12-16.

**Link check.** On 2026-12-28 a full check of 9,425 URLs, run before the last Kazakh and Georgian entries, returned 8,902 ok, 515 blocked and 8 dead. All eight are the older entries already known: SNYFT, Verify.ge and the Canton of Jura. The addresses added after that were opened separately and none returned 404.

## Host-inventory pass · Denmark, Austria and Belgium · 2026-12-29

**Method.** Same as the pass over [Poland](#host-inventory-pass--poland--2026-12-28). The December Common Crawl index and the top-site lists gave 297,110 Danish, 263,023 Austrian and 291,585 Belgian domains. Each country was capped at 100,000 domains, 300,000 in all, so about 197,000 Danish, 163,000 Austrian and 192,000 Belgian domains have not been asked.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .dk | 100,000 | 1,275 | 2,033 | 4,311 |
| .at | 100,000 | 1,796 | 5,750 | 6,170 |
| .be | 100,000 | 4,314 | 4,468 | 4,594 |

About 18,800 pages with a policy-like address were read: 5,383 Danish, 5,622 Austrian and 7,756 Belgian. Parent and contact domains named in the files were asked for their own file. That is how R+V, Zeppelin, sevDesk, WhiteAway and many Dutch and German groups were found. Belgian public sites under fgov.be, belgium.be, vlaanderen.be, wallonie.be and brussels.be count as one domain in the main search, so 708 of their host names were asked separately. The only new contact there was Digitaal Vlaanderen.

**Operators.** Each new entry rests on the site's imprint, terms, privacy page or footer, or on the contact file itself where the organization is plainly the owner.

**Programs with published amounts**

- Vanbreda pays EUR 50 to 5,000, Sentiq EUR 200 to 1,000, finanzen.net EUR 25 to 1,200, KNAPP up to EUR 1,000 and Poppy EUR 500 or 1,000 for its two top severities.
- Magenta Telekom pays a finder's fee. DELA Belgium gives vouchers up to EUR 300, Kaartje2go from EUR 50 and Dynamate from EUR 25.
- Berenschot, Mijn Partnergroep and Second Love mention a reward without amounts. They are listed without a reward.

**What was added.** 250 entries: Belgium 90, Austria 64, Denmark 53, the Netherlands 22, Germany 17, France 2, and one each for the United Kingdom and Sweden.

**Corrected**

- The Austrian Interior Ministry is now contact-only. Its policy page returned 404 on 2026-12-29, here and on GitHub. DSN links to the same missing page.

**Rejected**

- Web agencies' template policies on customer sites that name the agency's mailbox, and files that still hold the placeholder user@example.com.
- Moodle, Atlassian, Opendatasoft and Go Vocal files on public sites. They belong to the software supplier.
- Operator outside Europe: Getty Images, SmartNews, Recorded Future and Betway.
- Allianz Belgium. Its file names the Dutch unit's mailbox.
- Sole traders and private individuals: DSMK, imatrix, PartyPPL and several personal sites.
- A general or personal mailbox only and no policy found: sflow, ticketsystem.dk and similar.
- Expired files with no policy: renosyd.dk, kleinezeitung.at, bdo.dk, various.at, cloth.be, avocadostore.de and motatos.at.
- Visma Dinero is covered by Visma's program.

**Leads left for later**

- University of Salzburg. Its contact file points to a security page that shows no reporting instructions to an automated reader.
- Liantis. Its disclosure page returned 429 and its contact file expired on 2025-12-31.
- BAWAG has a Responsible Disclosure footer link whose address was not found. win2day and Austrian Lotteries return 403. alexandra.dk has an empty policy page. ltw.at needs a browser.
- Idealo and Galaxus return 403.
- Operator not named or not confirmed: comail.at, byggers.dk, anouk.be, BMaiKR, Pointon, Carvex, gigahost.dk, fewly.dk, instantcall.dk, dashcloud, rasok.at, hoster-check.at, minti.be, probex.be, aapnootmies.be, padelinsider, Raven Computers, stempla, info-patient.at, happyproto.at, nanoblue.at, companybelgium.be, Bookingmood, orientaeuro.be, 360sprint.dk, blooo.be, flowvi.be, imageplus.be and alinoa.be.
- Moetiknaardedokter belongs to a Dutch operator. onexillium links to a missing page.

**Recheck soon**

- DSN, Lolland Kommune, Secret Escapes, HomeServe France, Nexxwave, PS Cloud Services, Wemolo, DKNYT, the Interior Ministry and migration.gv.at end on 2026-12-31. Digitaal Vlaanderen and BizzAssist end on 2027-01-01, karriere.at and Schwarz Informatik in mid-January, and Tensor, Viborg, Wiener Städtische and myID.be at the end of January.

**Link check.** On 2026-12-29 a full check of 9,947 URLs, run before the last 27 entries, returned 9,401 ok, 538 blocked and 8 dead. All eight are the older entries already known: SNYFT, Verify.ge and the Canton of Jura. The addresses added after that were opened separately and none returned 404.

## Host-inventory pass · Switzerland, Norway and Sweden · 2026-12-29

**Method.** Same as the pass over [Denmark, Austria and Belgium](#host-inventory-pass--denmark-austria-and-belgium--2026-12-29). The December Common Crawl index and the top-site lists gave 425,184 Swiss, 143,958 Norwegian and 301,370 Swedish domains. Each country was capped at 100,000 domains, so about 325,000 Swiss, 44,000 Norwegian and 201,000 Swedish domains have not been asked. Policy pages were read with a generic link-checker user agent.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .ch | 100,000 | 3,307 | 3,717 | 3,578 |
| .no | 100,000 | 2,382 | 3,484 | 3,861 |
| .se | 100,000 | 2,446 | 3,284 | 13,296 |

About 26,600 pages with a policy-like address were read: 12,539 Swiss, 5,227 Norwegian and 8,831 Swedish. Parent and contact domains named in the files were asked for their own file.

**Operators.** Each new entry rests on the site's imprint, terms, privacy page or footer, or on the contact file itself where the organization is plainly the owner.

**Programs with published rewards**

- Flenio gives CHF 100 or a year of its Team plan. wservices, Liip and Bare Bitcoin pay without a fixed table. Republik lists CHF 200 to 3,000, and its program is paused.
- Tillitis decides each reward itself and pays for flaws that leak secrets from its TKey device. scip may pay money for highly critical flaws and gives VulDB accounts and books for others. SimpleSecurity gives a free six-month account.
- Coop takes reports through YesWeHack and has private bounty programs that researchers can apply to join.
- Aivie mentions voluntary rewards but says it is not a bug bounty. It is listed without a reward.
- Kantonsspital Aarau names an address for bug bounty reports. No terms were found, so it is contact-only.
- Norwegian takes reports through Bugcrowd. Its page blocks automated reading and its contact file has expired, so it is marked unknown.

**What was added.** 415 entries: Switzerland 195, Sweden 122, Norway 91, Germany 4, the United Kingdom 2 and the Netherlands 1.

**One mailbox for many banks.** Seventeen Swedish savings banks publish a contact file that names Swedbank's responsible-disclosure mailbox. They are noted in the Swedbank entry and not listed one by one. Svenska Ledargruppen, Vontobel and Ärztekasse also use one mailbox or form for several sites and are listed once.

**Rejected**

- Web agencies' template policies on customer sites that name the agency's mailbox, and files that still hold the placeholder user@example.com.
- Operator outside Europe: Getty Images, Autodesk, Solplanet, ResMed, Ancestry, Equipoi, Matthews and omarchy.
- Local sites of German, French and other European groups whose own country file is the right place, such as Prominent, Keller, Bürkert, Acatis, Thermokon, dashcloud, Aubi-plus, Bildkontakte, Yoopies, Vilgain and Paissan.
- Already listed under the parent or owner: KONE, vidaXL, Baloise and Swisscanto, which is Zürcher Kantonalbank.
- Sole traders, private individuals and hobby sites.
- A general or personal mailbox only and no policy found: Weared, minutvikling, curiosa, kapy, PocketPC and similar.
- Expired files with no policy: olavthon.no, strawberry.no, bdo.no, kid.no, sola.kommune.no, blick.ch, finstar.ch, sig-ge.ch, assura.ch, ubique.ch, bestsecret.ch and similar.

**Leads left for later**

- sbis.ch. Its reporting page returned 404.
- botwork.se could not be reached, and cloudoffice.se returns 403.
- Karolinska Institutet, the University of St. Gallen, Malmö University, Region Stockholm and Södertälje name only a general, web or abuse mailbox.
- Expired files at organizations worth a second look: LKAB, Avarn Security, Nokas, Strawberry, the Parliamentary Ombudsmen (jo.se), Nordiska museet, Jönköping, Luleå, Konsumentverket and ZHAW.
- Operator country not shown: cablesacier24.ch, fundraiso.ch and dmarketplace.ch.
- Operator not named or not confirmed: dosign.ch, churz.ch, epalero.ch, justement.ch, vivento.ch, discordia.ch, campone.ch, erplight.ch, iomedia.ch, arzneimittelinfo.ch, estada.ch, metikular.ch, oddte.ch, produktiv.ch, wowoni.ch, webforge.ch, deinlokal.ch, mawt.ch, sysinfra.ch, tokentimer.ch, webeo.ch, sweatstack.no, teoria.no, skjernoyposten.no, slconsultancy.no, smartok.no, heyroes.se, notely.se, fixco.se, mobill.se, addel.se, allavisum.se, docucommit.se, enit.se, hpi.se, senzai.se, dansresa.se, webperf.se and lizensa.se.

**Recheck soon**

- BVK, Spital Uster, BRACK.CH, Energie 360°, CHUV, Unisanté, the Canton of Zug, the Canton of Schwyz, BitHawk, the University of Lausanne, RomandIX, NTNU, Midlaier, CalWin, YourStore, Berg-Hansen, Centriq, Kommunalbanken, instride, AFA Försäkring, Solnet, Dinotronic, Kantonsspital Baselland, Vontobel, EKZ, RBS, Zünd, Riverty, Vogel and Förvaltaren end on 2026-12-30 or 2026-12-31. Bare Bitcoin, DealGuru and Garagehjälpen end on 2027-01-01. Vetlanda and Sävsjö end on 2027-01-22, and Fremtind, scip, Billerud and ewl by the end of January.

**Link check.** On 2026-12-29 a full check of 11,028 URLs, run before the last 44 entries, returned 10,491 ok, 529 blocked and 8 dead. All eight are the older entries already known: SNYFT, Verify.ge and the Canton of Jura. The addresses added after that were opened separately and none returned 404.

## Host-inventory pass · the Netherlands, the United Kingdom and Germany · 2026-12-30

**Method.** Same as the pass over [Switzerland, Norway and Sweden](#host-inventory-pass--switzerland-norway-and-sweden--2026-12-29). The December Common Crawl index gave 876,022 Dutch, 1,288,862 British and 2,595,014 German domains. The top-site lists of Tranco, Umbrella and Majestic were asked first, then policy addresses and public bodies, then the domains with the most captured pages, up to 100,000 per country. About 4.46 million domains of the three countries have not been asked. Policy pages were read with a generic link-checker user agent.

Two official lists were used for government sites: the [Dutch register of government organizations](https://organisaties.overheid.nl/archive/exportOO.xml) with 1,237 domains, and the [list of gov.uk domain names](https://www.gov.uk/government/publications/list-of-gov-uk-domain-names) with 5,547. Germany publishes no such list, so about 4,549 government hosts were picked by name from the crawl index and the state portals.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .nl | 100,000 | 10,749 | 4,480 | 8,590 |
| .uk | 100,000 | 2,107 | 31,629 | 7,559 |
| .de | 100,000 | 4,868 | 7,963 | 10,230 |

Almost half of the most visited British sites answered 403. They are counted as refused and were not asked another way, so large British companies are the clearest gap in this pass.

About 140,000 addresses that looked like policy pages were read: 27,070 Dutch, 58,455 British and 54,433 German. Parent and contact domains named in the files were asked for their own file.

**Operators.** Each new entry rests on the site's imprint, terms, privacy page or footer, or on the contact file itself where the organization is plainly the owner.

**Programs with published rewards**

- GR de Bevelanden pays up to EUR 300. AUNOVIS pays up to EUR 1,000, and Admijalo EUR 50 to 1,500. SoSci Survey pays EUR 25 to 250, Brain Payroll GBP 25 to 100, Transport Made Simple GBP 250, Gemeente Westland up to EUR 300 and Gemeente Goeree-Overflakkee up to EUR 250.
- Crisp, AIStudio, dogado, lise, eXtreme Hosting and Yellenge run bounty programs and decide the amount themselves or do not state it. eXtreme Hosting requires researchers to register before they test.
- WhiteHats, ONVZ and other Dutch organizations promise a reward that depends on severity but call it a disclosure policy. They are listed without a reward tag, and the comment says what they promise.
- Gift cards and small presents are tagged as swag.

**What was added.** 1,715 entries: Germany 772, the Netherlands 702, the United Kingdom 238, and one each for Sweden, Austria and Belgium.

**Shared mailboxes.** 214 government sites in Rhineland-Palatinate name security@cert.rlp.de, and 88 in Brandenburg name cert@zit-bb.brandenburg.de. Each is listed once, under the state body that runs the mailbox. Menzis, GGD Zuid-Limburg, GR de Bevelanden, Fashion Musthaves and Slash2 also use one address for several sites and are listed once.

**Rejected**

- Supplier mailboxes on customer sites, such as Advantic, OWL-IT, hennemannundspeck, roxit, Hitcom, nol-is, SIS Schwerin, ODAV, Yard, iWink, DotMove and inspire.scot.
- Dutch central government pages that send reporters to the NCSC. The NCSC is listed.
- Operator outside Europe: Emsisoft, Wayfair, Ancestry, Autodesk, Getty Images, Red Hat, Tanium, AOL, Miraheze, Play Digital Signage and Nextdoor.
- Already listed under the parent or owner: Conclusion, freenet, GMX, LogPulse, PHYTEC, Second Love, UX, Wortell, Honest Burgers, iwoca, the Ministry of Justice, Company.info, BerlinOnline, Daikin and Strama-MPS.
- Sole traders, private individuals and hobby sites. A Dutch VAT number that starts with NL00 marks a sole trader.
- NMMN. Its contact file names a reporting page that returns 404 and otherwise a data protection mailbox.
- A general mailbox only and no policy found: Bildkontakte and many small agencies.

**Leads left for later**

- Page refused: MoneyHelper, Oldenzaal, daliono.de, bounty.kloots.nl, trimbos.nl and Christleton parish council.
- Expired files with no readable policy: CACI UK, ANS, Greggs, the Natural History Museum, North York Moors, Utility Warehouse, Greenwheels, IJsselgemeenten, FITKO, renewableweb and slimverbruik. FITKO also names it-sicherheit@fitko.de on govdata.de.
- Operator not named or not confirmed: Kollestee, TCTG, lizensa, phenc.nl, IDM Group, StarSquare Designs, alarmpunkt.de, primeitler.de, motion-tm.de, nexvyra.de and agencyg.de.
- Large names seen without a security contact of their own: Mainline Menswear, Koru Kids, Vewin, Obvion, Spar Netherlands, BDO Germany, BIBB, eco, Motatos, Staatstheater Stuttgart, Greetz, Betway and tombola.

**Recheck soon**

These new entries rest on contact files that end within days. Open them again first, and add a note to the comment if a file was not renewed.

- 2026-12-30: Gemeente Coevorden, Northwave and SVHW.
- 2026-12-31, the Netherlands: Allianz Nederland, AllSolutions, Avres, CAK, DUWO, EDSN, FreeGoodies, Beverwijk, Bunnik, Eijsden-Margraten, Schagen, Súdwest-Fryslân, Voorne aan Zee, Gflex, HOIST IT, Infozorg, Infracom, Kompas Veiligheidsgroep, Lensing Media, Mediamens, Metafoor Vastgoed, Natuurmonumenten, OGD, Omgevingsdienst Flevoland, Gooi en Vechtstreek, Omroep Brabant, the provinces of Groningen, Overijssel and Zuid-Holland, Time-Team, Totaalnet, Veiligheidsregio IJsselland and the water authorities Hollandse Delta, Rijn en IJssel and Scheldestromen.
- 2026-12-31, the United Kingdom: Ai Solutions, Causeway Coast and Glens, Good Energy, New Forest National Park Authority, NHS Scotland, QL Security, Stephen George + Partners, SWGfL, UK Debt Management Office and VioVet.
- 2026-12-31, Germany: Bayerische Waagenbau Werkstätte, bott, DocMorris, ECOMMERCE ONE, Famedly, Helmholz, ISHD, iSYS Software, Jobflow, KKH, KKMU Solutions, KORN Recycling, Kassenärztliche Vereinigung Bayerns, Landkreis Miltenberg, LogiTel, Max Delbrück Center, Nash!Com, PathConnect, Playa Games, RESOL, Robert Bosch Krankenhaus, Spectra, Testberichte.de, UD Media, Universität Münster, usd, Wirtschaftsbetriebe Duisburg, WITRON and ÜSTRA.
- 2027-01-01: Afilio, All4Running, Apple Museum, British Red Cross, CertificateManager.nl, Conny Janssen Danst, de Alliantie, E-T-A, Gorinchem, Heemskerk, Leeuwarden, Groene Hart Ziekenhuis, Hochschule Kehl, Huis Marseille, IKNL, Invest Northern Ireland, muenchen.de, MyWheels, Northern Data Group, RedaktionsNetzwerk Deutschland, regiogate, Shock Media, TENT Rotterdam, Veiligheidsregio Utrecht, Vonovia and Warpnet.
- Later in January 2027: about 50 more, among them ONVZ, Zoetermeer, Den Haag, 's-Hertogenbosch, LMU München and OHB.

A few well-known organizations are listed although their contact file has expired, because it names a dedicated security mailbox: Zivver, 1&1, foodsharing, METRO and Universität Paderborn. The comment of each says so.

**Link check.** On 2026-12-30 a full check of 14,772 URLs, run before the last 285 entries, returned 14,128 ok, 633 blocked and 11 dead. Three were new: the Helion and Tresoar links were corrected and NMMN was removed. The other eight are the older entries already known: SNYFT, Verify.ge and the Canton of Jura. The addresses added after that were opened separately, and none was found dead.

## Host-inventory pass · France and Russia · 2026-12-31

**Method.** Two steps. First, every public program on the three Russian bug bounty platforms was compared with the directory: [Standoff 365](https://bugbounty.standoff365.com), [BI.ZONE Bug Bounty](https://bugbounty.bi.zone) and [BugBounty.ru](https://bugbounty.ru). The French programs on YesWeHack, Intigriti, HackerOne and Bugcrowd were already listed. Second, the same pass as for [the Netherlands, the United Kingdom and Germany](#host-inventory-pass--the-netherlands-the-united-kingdom-and-germany--2026-12-30): sites were asked for a contact file, and addresses that looked like policy pages were read with a generic link-checker user agent.

The December Common Crawl index gave 917,046 French, 984,448 Russian (.ru) and 66,669 Cyrillic (.рф) domains. Top-site lists were asked first, then public bodies and policy addresses, then the domains with the most captured pages: about 104,000 for .fr, 100,000 for .ru and 20,000 for .рф. About 1.75 million domains have not been asked.

The French public bodies come from the [official directory of public services](https://api-lannuaire.service-public.gouv.fr/), which lists 93,770 bodies on 22,413 .fr domains. Russia publishes no such list, so 339 government domains were picked by name.

| Country domain | Domains asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| .fr | 104,059 | 2,228 | 7,357 | 9,625 |
| .ru | 100,000 | 444 | 5,844 | 18,426 |
| .рф | 20,000 | 30 | 592 | 2,407 |

About 98,000 addresses that looked like policy pages were read: 40,665 French, 55,271 Russian and 2,090 Cyrillic. Parent and contact domains named in the files were asked for their own file.

**Operators.** Each new entry rests on the site's legal notice, terms, privacy page or footer, or on the contact file itself where the organization is plainly the owner. French law requires a legal notice, so most French operators could be confirmed there.

**Programs with published rewards**

- 102 of the new Russian platform programs pay money. The program page on the platform states the amounts.
- MoySklad pays up to RUB 900,000 on its own page. eSimka pays RUB 3,500 to 300,000.
- CaenHackYou accepts reports only from students of the University of Caen and thanks them in a hall of fame.

**What was added.** 311 entries: France 151, Russia 150, Germany 2, the Netherlands 2, Spain 2, and one each for Luxembourg, Austria, Belgium and Italy.

**Shared mailboxes.** Atol CD runs the sites of more than 250 French municipalities and names its own mailbox on them. It is listed once, as a company. The same applies to Digdeo, Groupe Cyllene, L'Oréal, Radio France and ABCP, whose contact file appears on many Russian auto parts shops.

**Corrections.** IdoSell was listed twice in Poland. The entry with less information was removed.

**Rejected**

- Supplier mailboxes on customer sites, such as net15, Kosmos, Nuxos, webqam, Be API, e-lixir, group DIS and FeelandClic.
- Operator outside Europe: Autodesk, Getty Images, Tanium, TechSmith, Teradata, Intel, Zendesk and Daikin.
- Sole traders, private individuals and hobby sites. In France these are marked EI, entrepreneur individuel or micro-entreprise, in Russia ИП or самозанятый. Examples are C.R.C. Pro, FranceServ, Fichier privé, ResaKing, GUJ and Veloseller.
- A group of Russian link sites that share one template and one security address pattern, such as impqvdx.ru and ntvk1.ru.
- Platform programs that are archived, finished or temporary, among them Chuvashia, Tatarstan, Megamarket, K2 Cloud and RED SOFT.
- A general mailbox only and no policy found: many small agencies and shops.

**Leads left for later**

- Page or file refused: Région Grand Est is listed from its contact file, but its policy page blocks automated reading.
- Expired files with no readable policy: France Télévisions, Deuxième Avis, Gecina, Les Restos du Coeur, Pôle Léonard de Vinci, Branchet and Taxsee (Maxim).
- Operator or head office not confirmed: Flowwow, Linemedia (Autoline), dMarketPlace, Voximplant, Debatify, AviaSeek and Oraxio.
- 3DNews links to a HackerOne page that returns 404. HSE University names a mailbox whose purpose is not stated.
- Chelyabinsk Oblast: its Standoff 365 program says it was valid until 2025-11-12.

**Recheck soon**

These new entries rest on contact files that end within days. Open them again first, and add a note to the comment if a file was not renewed.

- 2026-12-31: Blago, Burger King France, CTMS, Krassystem, Norauto, Registre numérique by Publilegal and Volgograd State University.
- 2027-01-01: AGIMA, Alphamosa, BuySellAny, ChapsVision, happn, UGift and Vroomly.
- 2027-01-30 and 2027-01-31: Monoprix and FarPost.

Three organizations are listed although their contact file has expired, because the site still shows a reporting route: Flus, CHU Brest and CHU de Toulouse. The comment of each says so.

**Link check.** On 2026-12-31 all 671 new addresses of the France and Russia pass were opened: 640 answered, 28 returned 403, av.ru answered 450, vkvideo.ru redirects to a sign-in check, and ingos.ru timed out in that run after answering earlier. None returned 404. The last full check, on 2026-12-30 after the Netherlands, United Kingdom and Germany pass, covered 15,536 URLs: 14,879 ok, 648 blocked and 9 dead. The dead ones are SNYFT, Verify.ge and the Canton of Jura, plus the home page of notebooksbilliger.de, which answers 404 to bots only.

**Full check after the pass.** The pull request check of 2026-12-31 covered 15,994 URLs: 15,267 ok, 708 blocked and 19 dead. None of the dead ones came from this pass. Each new failure was opened again:

- BoursoBank and Louis Vuitton: the YesWeHack pages return 404 and neither program is among the 45 on the public list. Both are now `unknown`.
- Calenso: the GObugfree policy page returns 404. Now `unknown`.
- iLabs: the contact file returns 404 while the site answers. Now `unknown`.
- Actief De Wolden and IT-Dock: the site certificates have expired. Both stay active until the January recheck.

## Wikidata and home-page pass · France and Russia · 2027-01-01

**Method.** The [pass of 2026-12-31](#host-inventory-pass--france-and-russia--2026-12-31) asked .fr, .ru and .рф domains only, so it could not see an organization that uses .com, .org or another ending. This pass starts from [Wikidata](https://www.wikidata.org): every item whose country or head office is in France or Russia and that has an official website. The query gave about 80,000 hosts for France and 24,000 for Russia.

1. Each site outside .fr, .ru and .рф was asked for a contact file.
2. The same was done for more .fr and .ru domains: first those on Wikidata, then the next ones by number of captured pages in the December Common Crawl index.
3. The home page of each site outside .fr and .ru, and of the better-known .fr and .ru sites, was read for links that mention vulnerabilities, security reports or a bug bounty. Each linked page was opened and read before an entry was written.
4. For the same sites, the address `vdp.DOMAIN` was looked up in DNS over HTTPS. YesWeHack hosts disclosure portals there, and each one points to zerodisclo.com. Names that also answer for a random label were ignored. Each portal was then opened and read.

| Sites asked for a contact file | Asked | Contact files found | Refused (403) | TLS, connection or timeout failures |
|---|---|---|---|---|
| France, outside .fr | 24,398 | 588 | 1,524 | 4,086 |
| Russia, outside .ru and .рф | 2,775 | 33 | 203 | 853 |
| .fr, not asked before | 60,000 | 636 | 2,694 | 6,139 |
| .ru, not asked before | 20,000 | 38 | 1,089 | 4,465 |

About 118,000 home pages were asked: 78,961 answered, 6,373 refused (403) and most of the rest have no working site. 410 linked pages mentioned vulnerability reports. The DNS lookup covered 117,934 sites without an error, and 54 of them point to zerodisclo.com.

**How complete is this?** The pass was tested on entries already in the directory. Of 34 listed French contact files on sites it asked again, it found 29. Of 36 listed policy pages on sites whose home page it read, it found only 12. Most of the missed companies do not link the policy from the home page, or build the page with JavaScript. So a missing home-page link does not show that a company has no policy.

**What this shows.** Sites outside .fr named in Wikidata publish a contact file more than twice as often as the long tail of .fr domains. Home pages gave fewer hits but better ones: published policies of large organizations that have no contact file, such as Amundi, bioMérieux, Chronopost, Groupe SEB and Malakoff Humanis. The DNS lookup was the cheapest step and gave the best-known names: CMA CGM, Allianz France, Cegid, Compagnie des Alpes, Coopérative U, Eurostar, Gecina, Groupe Rocher, Groupe Roullier, IG Group, L'Occitane, La France Mutualiste, Lifen, Radiance Mutuelle and the city of Marseille.

**Operators.** Each new entry rests on the site's legal notice, terms, privacy page or footer, or on the policy page itself. Wikidata served only to find sites, never as evidence for an entry.

**Programs with published rewards**

- Zama pays up to USD 250,000 through Immunefi.
- FirstByte pays USD 100 to 1,500, Cloud4U pays USD 30 to 1,000, and ISPsystem states amounts from RUB 15,000, each on its own page. LeaderTask gives Premium subscriptions.
- Kodik promises a reward, but its terms and form need an account. Leocare, PrestaShop and ispmanager have paused their programs. Shine and AssoConnect say that they may pay.

**What was added.** 185 entries: France 146, Russia 12, Germany 9, the United Kingdom 6, Switzerland 4, the Netherlands 3, Luxembourg 2, Belgium 2 and Denmark 1.

**Corrections.** Arturia, Criteo and Bel Group now point to their reporting page or hall of fame. Unibet France now points to its disclosure portal.

**One policy, many sites.** Crédit Mutuel, CIC and their subsidiaries publish the same policy of Euro-Information on separate sites. Euro-Information is listed once, and only subsidiaries found as separate publishers before it have their own entry. CIC Épargne Retraite Entreprises and Crédit Mutuel Real Estate Lease were left out for that reason. Kering's policy also covers Boucheron, Saint Laurent and Balenciaga.

**Rejected**

- Supplier mailboxes on customer sites, such as net15, group DIS, Be API, Nuxos, Cargo Services, Havas Digital Factory, e-lixir, webqam, Digdeo, Webador, Synopsis, Medialight, FeelandClic, Wishibam, Archimed and lautre.net.
- Operator outside Europe: Wix, Intel, HP, HCL, GE Vernova, Huawei, Perplexity, Binance, Crunchbase, Dow, Johnson & Johnson, Bruker, Qualcomm, Zimmer Biomet, DFS, Xerox, Honeywell, Baxter, Itron, Vercel, Webflow, Kayak, Tricentis, Hasbro and Amisgest.
- Sole traders: Styly, TinyLink, Fichier PDF and Tolstoy Comments.
- A general mailbox only and no policy found: many small agencies, shops and associations.

**Leads left for later**

- Head office or operator not confirmed: Kestra, Dataiku, LoliLand (own bug bounty at loliland.ru), TenderDozor, SERVER-PRICE, Gigoter, Kinorium and Tilda (bug bounty page, head office unclear).
- Expired files with no readable policy: Infologic, Lutte ouvrière, Grolleau, Keyyo and Celine. Porsolt names only a web administration mailbox.
- Policy on a page that needs more checking: Lyf (a PDF), Qanswer, Aircall (bug bounty, but its contact file has no contact line) and Saria.
- Mailbox on another domain: Elephant Games and Kosmos Éducation.
- A portal address exists but shows no policy: Skeepers, Solocal, Terrena (contact file expired), Smallable and Prévifrance. Bouygues Energies & Services now names the team of Equans, which is listed.
- Huntflow has a link for vulnerability reports in its footer that needs a browser. Tatnet mentions a disclosure program but gives no address. Neuflize OBC asks to be contacted about flaws but names no route.

**Recheck soon**

- 2027-02-08: Métropole de Lyon.

Listed although the contact file has expired, because the site still shows a reporting route: Expleo, intuitem and GEODIS. The comment of each says so.

**Link check.** On 2027-01-01 every new address of this pass was opened: none returned 404, and the few that refused the checker (403) are large sites such as Eurotunnel, IHG, CMA CGM, Air Austral and JCB. Four contact files had first been written down under the wrong path and were corrected. The 111 contact files were also read again: 109 have a contact line, and Eurotunnel and IHG refuse the checker.

## Disclosure portal lookup · all countries · 2027-01-02

**What was done.** YesWeHack hosts disclosure portals for its customers at vdp.DOMAIN. The address vdp.DOMAIN was looked up in DNS for 1,778,661 sites: the sites in this directory, the websites Wikidata gives for organizations in every European country, and the Tranco, Majestic and Umbrella lists of well-known sites. French and Russian sites were looked up on 2027-01-01 and were not asked again. A random name was looked up next to each hit, so domains that answer to every name were dropped. Certificate logs gave 130 more names. Every European portal found was then opened in a browser and its policy read.

**How complete is this?** One lookup failed. 64 of the 67 portals of this kind already listed were asked for and all 64 were found. That shows the lookup works, not that the site list is complete, because listed sites were part of it. The 311,697 extra Wikidata sites that were looked up last gave only two more portals, so little is left to find this way among known sites. Portals at NAME.vulnerability-disclosure.com cannot be found by DNS, because that domain answers to every name.

**What was added.** 25 entries: Germany 11, the United Kingdom 5, France 4, and one each for Austria, Denmark, Norway, Portugal and Switzerland. Among them are BRITA, DNV, Holland & Barrett, OBI, PALFINGER, PUMA, Schüco, Springer Nature, Stormshield, TAP Air Portugal, TDC NET and the Department for Education in England.

**What was corrected.** The city of Ghent had status unknown and now points to its portal. Rossmann, Lekkerland and sevDesk were listed with a mailbox only and now point to their policy.

**Operators.** Head offices come from the LEI register where the company has a record, otherwise from the policy page or the company's own site.

**One policy, many sites**

- TUI UK and Colas Rail Polska show the policy of their group, which is listed.
- Compagnie des Alpes covers Bellewaerde, Walibi Belgium, Chaplin's World, Familypark, Travelski, Evolution 2, Les Arcs, Méribel and Tignes.
- Kering covers Alexander McQueen, Bottega Veneta, Brioni, Dodo, Lindberg, Pomellato and Qeelin.
- Lotto.de and Bingo Umweltlotterie show the policy of Lotto Niedersachsen. Kindred shows that of FDJ United.
- The Icelandic portals at vdp.hackpod.com are already listed.

**Rejected**

- Operator outside Europe: AIA, AirAsia, Bolttech, Changi Airport, DBS, DP World, Entrust, Gong, Klook, Niantic, OCBC, Ooredoo, Petronas, Signet, Singapore Airlines, Singtel, StarHub, Tiffany, UOB, Zello and others.
- NielsenIQ, which also runs the GfK portal: the parent is registered in Dublin but managed from Chicago.
- The name vdp is also used for car pages, logins and test systems, for example at Inditex, Ippen Media, the canton of Zürich and Van Oord.

**Leads left for later**

- The DNS name exists but the portal did not open: Agence du Numérique en Santé, ForexTime, OSM, Repsol, Virgin Active and Yara.
- The portal was switched off: Beryl, Creative Fabrica, Echobox, OneDoc, Pass Culture and Vicat.
- Head office or operator not confirmed: Memento Blockchain, Feelunique and WCIS. Lokalise has a policy, but its LEI record gives a head office in the United States.
- The portal of Amadeus opens as an empty page.

**Link check.** On 2027-01-02 every new address of the portal lookup was opened. All policy pages opened. The home pages of TDC NET, flaconi and PUMA refuse the checker (403), and those of OBI and Springer Nature answer it with 404, so the link job will report these two as dead. obi-group.com is a parked domain and not an address of OBI.

## Wikidata and home-page pass · Germany, the United Kingdom, the Netherlands, Italy and Spain · 2027-01-02

**What was done.** Earlier passes mostly covered country domains such as .de and .co.uk. This pass started from the official websites that Wikidata gives for organizations in the five countries, so it also covers .com, .org and other endings. Sites that an earlier pass had asked were left out.

1. Each site was asked for `/.well-known/security.txt`.
2. Each home page was read for links to a page about vulnerability reports, and the linked page was opened.
3. Files that name a supplier or a general mailbox were set aside. The rest were read one by one, and the operator was checked on the legal page of the site or in the LEI register.
4. Policy pages were read for the reporting address, rewards and naming of reporters.

| Wikidata country | Sites asked | Contact file | No file (404) | Refused (403) | No connection or TLS error |
|---|---|---|---|---|---|
| Germany | 48,136 | 2,579 | 28,840 | 3,649 | 7,106 |
| United Kingdom | 51,707 | 6,514 | 26,005 | 3,453 | 10,862 |
| Netherlands | 17,777 | 3,214 | 9,230 | 700 | 2,859 |
| Italy | 28,356 | 156 | 8,854 | 893 | 11,074 |
| Spain | 20,814 | 221 | 11,718 | 1,499 | 5,033 |

Most of the other sites answered with an ordinary web page instead of a file. 5,104 Italian sites were not asked, because they share a few hosting servers, mainly Aruba and Register, that had already answered without a file many times. 207,249 home pages were read; 145,040 of them opened.

**What was added.** 727 entries: Germany 309, the Netherlands 215, the United Kingdom 128, Spain 40, Italy 16, Austria 4, Switzerland 4, Sweden 3, Belgium 2, Finland 2, and one each for Iceland, Malta, Norway and Slovakia. 248 have a contact file only, 465 publish a policy and 14 say that they pay. Among them are Deutsche Börse, Bayer, Miele, ZEISS, Krones, Voith, Siemens Healthineers, SUSE, RIVM, DigiD, Logius, Liander, Aegon, Fairphone, Unilever, Rolls-Royce, Kingfisher, ASOS, Arup, the Scottish Parliament, the Health and Safety Executive, Generali, Fendi, Smeg, the Italian cybersecurity agency ACN, TECNALIA and the city of Málaga.

**How complete is this?** The pass was tested on entries already in the directory. Of 138 listed contact files on sites it asked again, it found 128. Of 472 listed policy pages on sites whose home page it read, it found only 173. Most of the missed sites do not link the policy from the home page, or build the page with JavaScript. So many companies in these countries still have a policy that is not listed here, and a missing home-page link does not show that there is none.

**One supplier, many sites**

Most contact files in this pass belong to a supplier, not to the site. They were not listed for the customers.

- Juniper Education is named on 3,996 British school sites, Greenhouse School Websites on 1,493 and Futura Learning on 216.
- KidsKonnect is named on 590 Dutch childcare and school sites, Atruvia on 305 German cooperative banks and NOLIS on 204 German municipal sites.
- Nameshift, Plate, Mijndomein, Hirsch & Wölfl and Hostingsecure follow with 130 to 190 sites each.
- NOLIS, ODIN Groep, NC-Websites, Your-webhost and VerseOne were added themselves, because they publish a route on their own site.

**Rejected**

- Operator outside Europe, for example brands that an American or Asian parent answers for.
- Sole traders, hobby sites and domains for sale.
- Files that name only a general mailbox, when the site has no reporting section. Examples are Megger and the Institute of Administrative Management.
- BauWatch: its security page does not ask for vulnerability reports. Tesco Bank: the brand has changed owner and its page refuses the checker.

**Leads left for later**

- The contact file has expired and the site shows no policy: Blacklane, Organox, Sartorius, Jagex, DAZN, Stability AI, Priory Group, Telit, Finn, YouView, bestsecret, EOS, KASTO, Pix4D, cplace, Feyenoord, Stibbe, Nijkerk, EITB, Naga and the Staatstheater Stuttgart.
- RWE, VITRONIC and MULTIVAC have a contact file without a contact line.
- Juniper Education and KidsKonnect name a security mailbox on customers' sites, but have no file or policy on their own.
- Operator not confirmed: Tutorio, Triagen, Tobit, Hostingsecure, DevNomads and vrijescholen.net.

**Recheck soon**

- 2027-01-15: Free Software Foundation Europe.
- 2027-01-29 to 2027-02-04: INVERS, Weber Food Technology, eCosCentric, NOLIS and HAWE Hydraulik.
- 2027-02-14: Kowalah.

22 entries of this pass and VerseOne are listed although the contact file has expired, because the site still shows a policy. The comment of each says so.

**Link check.** On 2027-01-02 all 2,146 addresses of this pass were opened. 2,088 answered with 200 and 49 refused the checker (403), among them Bayer, Bürkert, ABUS, ifm, Miele, Unilever and Royal FloraHolland, whose pages had opened when they were read for the first time. Fendi and ASOS did not answer that round. No policy page returned 404.
