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

- Azerbaijan: [Azercosmos publishes a vulnerability disclosure policy](https://azercosmos.az/.well-known/security-policy.txt) with security@azercosmos.az, and its [contact file](https://azercosmos.az/.well-known/security.txt) validates. The [privacy policy](https://azercosmos.az/en/privacy-policy) identifies the space agency in Baku. [Azərlotereya's responsible disclosure policy](https://www.azerlotereya.com/mesuliyetli-aciqlama) invites reports to info@azerlotereya.com, and the [participation agreement](https://www.azerlotereya.com/ishtirak-muqavilesi) gives its Baku address. [Caspian Legal Center's contact file](https://www.caspianlegalcenter.az/.well-known/security.txt) validates, with the [legal notice](https://www.caspianlegalcenter.az/who-we-are/legal-notice) confirming the Baku firm. [Qarabug's security policy](https://qarabug.az/en/legal/security-policy) pays rewards to approved researchers for reports on the platform and offers hall-of-fame credit; its [terms](https://qarabug.az/en/legal/terms) identify Medusa Group MMC in Baku. The [Ministry of Science and Education programme](https://qarabug.az/en/programs) is listed on Qarabug; the [announcement](https://tr.linkedin.com/posts/qarabug_az%C9%99rbaycan%C4%B1n-kibert%C9%99hl%C3%BCk%C9%99sizlik-t%C9%99dqiqat%C3%A7%C4%B1lar%C4%B1-activity-7528080349520826368-ENuP) states cash rewards up to 2,133.70 AZN for critical findings and dates from November 2026. Qarabug was added as a platform in scripts/render.py. [Odlar Yurdu University's report page](https://bugbounty.oyu.edu.az/en/hesabat) now says the programme is paused, so the entry is paused. [Azercell's RFC 2350](https://www.azercell.com/en/about-us/rfc2350.html) covers incident reporting only, [CERT.AZ](https://cert.az/en) has no vulnerability route, Azar belongs to a South Korean operator, BUGemot published no reachable policy and partner domains on Qarabug had no valid contact file.
- Belarus: [ArtCloud's ZuBrIQ security page](https://zubriq.ai/security) invites vulnerability reports to info@artcloud.by and states that no bug bounty is offered; the [public offer](https://zubriq.ai/oferta) identifies ArtCloud LLC in Minsk. The contact files for [1000km.by](https://1000km.by/.well-known/security.txt), [Masterdom.by](https://masterdom.by/.well-known/security.txt), [QuadroMoto](https://quadromoto.by/.well-known/security.txt) and [Strike.by](https://strike.by/.well-known/security.txt) all validate with unexpired Expires values. Their first-party pages and the Belarus tax registry identify operators in Minsk; several shop pages returned HTTP 403 to plain automated requests and were read through the browser fetcher. Strike.by expires on 1 January 2027. The [devby.io contact file](https://devby.io/.well-known/security.txt) validates, but the Minsk operator was liquidated in 2022 and no current Belarus operator was established, so the lead stays open. The [ABCP Platform policy](https://www.abcp.ru/legalinfo) shows that the matching .by shop files belong to a Russian platform operator. Platio, Lexora and hoster.by pages were internal or outbound policies, inmind.ai has a Lebanese operator, svaboda.org points to USAGM, A1 Belarus is part of the Austrian group and cert.by covers incidents only.
