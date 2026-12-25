# Data review and handoff · 2026-12-24

**Status: first pass, incomplete.** New here? Read [AGENTS.md](AGENTS.md) first. 1371 entries in 57 validated data files. The first coverage pass reviewed every country and territory in the directory. Vatican City remains the only jurisdiction without a verified reporting channel. A dash in the README's country table means no active entry is listed.

## Handoff checkpoint

- **Last data milestone.** [PR #84](https://github.com/ahmadscience/European-Bugbounty-Programs/pull/84) through [PR #97](https://github.com/ahmadscience/European-Bugbounty-Programs/pull/97) added verified follow-up findings for Andorra, Liechtenstein, Kosovo, Albania, Bulgaria, Cyprus, the Faroe Islands, Georgia, Jersey, Kazakhstan, Luxembourg, Montenegro, North Macedonia and Slovakia: 122 new entries, including 16 Tumar.One programmes and the new Tumar.One platform, plus updated entries for AKSK, Bereke Bank, SiteGround, Trading.com Markets EU and CSIRT.SK. San Marino had no new entries. The directory now contains 1,371 entries, of which 1,255 are active named entries, and GitHub lists `ahmadscience` as the sole contributor. The new source checks, decisions, rejected leads and blocked pages are in the [fifteen-jurisdiction follow-up log](docs/research-logs/undercovered-2026-12.md#fifteen-jurisdiction-follow-up--andorra-liechtenstein-san-marino-kosovo-albania-bulgaria-cyprus-faroe-islands-georgia-jersey-kazakhstan-luxembourg-montenegro-north-macedonia-and-slovakia--2026-12-24).
- **Where to resume.** Vatican City has zero active entries. Monaco has one active entry and San Marino has three. Active entries in the latest follow-up: Andorra 8, Liechtenstein 8, Kosovo 6, Albania 9, Bulgaria 14, Cyprus 17, the Faroe Islands 10, Georgia 13, Jersey 9, Kazakhstan 27, Luxembourg 14, Montenegro 5, North Macedonia 7 and Slovakia 22. Active entries in the earlier twelve follow-up jurisdictions: Armenia 9, Croatia 11, Greece 14, Guernsey 6, Hungary 11, Isle of Man 7, Lithuania 18, Malta 7, Moldova 9, Romania 18, Russia 24 and Serbia 11. Check the README for newer counts and the [undercovered-country log](docs/research-logs/undercovered-2026-12.md) and [registry-led log](docs/research-logs/registry-led.md) for sources already reviewed. Open leads include T-Bank, Positive Technologies, Tochka Bank, Alfa-Bank and MOEX in Russia, which publish programmes but fail the link checker's TLS verification on their official sites; Banca Transilvania in Romania, whose policy and contact file return HTTP 403; and Moldova's national disclosure platform, which had not been published. Leads from the latest pass left for later: FAKTUM, whose new statement takes effect on 18 January 2027; Kerbax, pending incorporation; CERT Bulgaria, which publishes no finder procedure; SkyDelay, with no verified Kosovo operator; and cross-country operators Paysera, Eleving, Mogo, Payhawk and Netcetera.
- **Jersey.** The 21 December recheck verified both reporting routes. The Jersey Cyber Security Centre page still returns HTTP 429 to automated requests, but its live Microsoft Forms intake and the Government of Jersey CERT page publish incidentreports@jcsc.je for vulnerability disclosure. The Government of Jersey policy page now loads a full disclosure policy from the government open-data feed, while the separate contact file still has a malformed Expires value. All nine Jersey entries are active, five of them added in the 24 December pass; their links are in the [Jersey source data](programs/je.yaml).
- **Vatican City and Monaco.** The 21 December local-language pass verified no additional public vulnerability intake. Vatican City stays at zero entries and has no data file; Monaco keeps the single CERT-MC entry. The checks are in the [undercovered-country log](docs/research-logs/undercovered-2026-12.md#local-language-microstate-follow-up--2026-12-21).
- **Link checks.** In the fifteen-jurisdiction follow-up, direct checks of all 204 saved research URLs found zero dead links; 10 responses were blocked or timed out, and all listed contact files validated except Becser's, which expired on 2026-10-26. For PRs #70 to #81, the link jobs finished with failure and their public check-run summaries are empty; the job logs need admin access. Direct checks of all 357 newly added or changed URLs found zero dead links; the 20 non-OK responses were bot blocks, timeouts or redirects. All newly listed contact files passed the shared parser, and DNSC's contact file validated even though its policy page returns HTTP 403 to plain automated requests. The audit-fix pass checked its 10 added or changed URLs with zero dead links; the Skroutz corporate page returned HTTP 403 and was verified separately. Earlier runs: the [latest completed weekly report](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/50390379811) checked 2,619 URLs with zero dead links, 282 blocked checks and 95 findings across 555 contact files; the six newly flagged files validated on direct recheck. The PR #56 link job passed. PRs #57 and #60 to #67 failed on the pre-existing certificate-chain error for be/Isabel Group at www.isabel.eu and its contact file, and on the Strike.by source, which now points to the live contact page; the other non-200 responses were bot blocks. IT.mk keeps `unknown` status because its pages return HTTP 403 to automated requests.

## How this edition was built

1. **Norway** was imported from [the Norwegian directory](https://github.com/ahmadscience/norwegian-bug-bounty-disclosure-programs) (CC BY 4.0). The English half of each note was kept. Four entries for organizations based elsewhere were moved to their home country: Danske Bank and Tryg (Denmark), Klarna and Swedbank (Sweden).
2. **Leads came from primary data** (see [`scripts/discover.py`](scripts/discover.py)):
   - YesWeHack's public API, which states each program's country;
   - the HackerOne, Intigriti, Bugcrowd and YesWeHack rosters in [bounty-targets-data](https://github.com/arkadiyt/bounty-targets-data): 927 public programs, matched by ccTLD and by hand for European companies on `.com`;
   - disclose.io's diodb;
   - an RFC 9116 sweep of the top 300 Tranco domains per European ccTLD: 14,235 domains.
3. **Eleven research agents**, one per region, followed [`docs/agent-brief.md`](docs/agent-brief.md), which sets the evidence standard. Every entry was checked against the program page, the platform roster or a fetched `security.txt`. Pages that blocked automated access are marked `status: unknown` with a comment. Each agent's log of rejected leads, unverified items and reasoning is in [`docs/research-logs/`](docs/research-logs).
4. **Merge.** Cross-country duplicates were resolved by headquarters:
   - DPG Media is filed under Belgium, not the Netherlands.
   - RIPE NCC is under international organizations, not the Netherlands.
   - Swiss Post's e-voting program and Ericsson's two policies were split into units.
   - NOS (Portugal) was renamed NOS Comunicações to separate it from the Dutch NOS.

## Coverage by region

| Region (log) | Done | Not done yet |
|---|---|---|
| [EU and international](docs/research-logs/eu-int.md) | eu (8), int (15) | Complete. Leads for other countries are in the log: EURid and SWIFT for be, FAIR GmbH for de. |
| [Netherlands](docs/research-logs/nl.md) | nl (126) | Partial: the sweep leads were not fully worked through. |
| [Belgium and Luxembourg](docs/research-logs/be-lu.md) | be (82), lu (14) | Further Luxembourg sources. SWIFT's policy was readable through web search and direct checks still return 403. |
| [UK, Ireland and dependencies](docs/research-logs/uk-ie.md) | gb (121), ie (6), im (7), je (9), gg (6), gi (6) | Broader platform and industry coverage. |
| [France, Monaco, Andorra](docs/research-logs/fr-mc-ad.md) | fr (107), mc (1), ad (9) | Further Monaco and Andorra sources. |
| Austria, Switzerland, Liechtenstein | at (6), ch (125), li (10) | Austrian and Liechtenstein industry and platform coverage. |
| [Germany](docs/research-logs/de.md) | de (16) | First pass. Additional platform programs, sector coverage and broader `security.txt` discovery are still open. |
| [Nordics and Baltics](docs/research-logs/nordic-baltic.md) | dk (32), se (73), fi (9), is (13), fo (10), ee (8), lv (32), lt (20) | Sector coverage in the new countries and the Swedish `security.txt` sweep. |
| [Southern Europe](docs/research-logs/south.md) | es (20), pt (8), it (5), mt (10), sm (3), gr (15), cy (17) | **va**. Further Italy, Malta, Greece and Cyprus sources. |
| [Central and Eastern Europe](docs/research-logs/cee.md) | pl (34), cz (30), sk (24), si (6), hr (11), ro (19), bg (15), hu (11) | Sector coverage in the new countries. |
| [East, Balkans, transcontinental](docs/research-logs/east.md) | ua (15), md (10), by (7), ru (24), rs (11), ba (6), me (5), mk (9), al (9), xk (7), tr (6), ge (14), am (10), az (8), kz (27) | Further reporting sources and platform coverage. |

The [European coverage pass](docs/research-logs/coverage-2026-12.md) and [follow-up](docs/research-logs/follow-up-2026-12.md) record earlier source checks. The [undercovered country review](docs/research-logs/undercovered-2026-12.md) covers the latest pass through all jurisdictions that started with three or fewer active entries.

The [registry-led follow-up](docs/research-logs/registry-led.md) records operator lists, source verification and group-programme decisions.

## Known limitations

- **Link health.** The [baseline link check](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49761139835) recorded zero dead URLs and flagged 105 security.txt files. Direct rechecks validated 15. The [six-jurisdiction follow-up](docs/research-logs/undercovered-2026-12.md#targeted-follow-up--vatican-city-belarus-kosovo-monaco-san-marino-and-serbia) records the source checks and remaining publisher issues. The twelve-jurisdiction follow-up found zero dead links among 357 newly added or changed URLs. The fifteen-jurisdiction follow-up checked 204 saved research URLs with zero dead links and 10 blocked or timed-out responses; its checks and rejected leads are in the [undercovered-country log](docs/research-logs/undercovered-2026-12.md#fifteen-jurisdiction-follow-up--andorra-liechtenstein-san-marino-kosovo-albania-bulgaria-cyprus-faroe-islands-georgia-jersey-kazakhstan-luxembourg-montenegro-north-macedonia-and-slovakia--2026-12-24).
- **Bot protection.** Many large organizations return 403 to automated requests. Their entries are `status: unknown`, or were left out and noted in the logs.
- **Rewards.** `money` was set only when the platform data or policy shows a payout. Gift cards count as money; T-shirts count as `swag`.
- **Country of filing** is the headquarters of the entity running the program. Borderline cases (Airbus, Stellantis, groups with Dutch holding companies) are explained in the logs.

## How to continue

Follow the [milestone checklist](AGENTS.md#one-milestone-at-a-time) and use the [research brief](docs/agent-brief.md) for each country. The [parallel research instructions](AGENTS.md#parallel-research) include a prompt for Codex or Claude Code.
