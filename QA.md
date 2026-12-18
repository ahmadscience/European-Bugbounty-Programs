# Data review and handoff · 2026-12-18

**Status: first pass, incomplete.** New here? Read [AGENTS.md](AGENTS.md) first. 1097 entries in 57 validated data files. The first coverage pass reviewed every country and territory in the directory. Vatican City remains the only jurisdiction without a verified reporting channel. A dash in the README's country table means no active entry is listed.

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
| [Belgium and Luxembourg](docs/research-logs/be-lu.md) | be (82), lu (4) | Further Luxembourg sources. SWIFT's policy was readable through web search and direct checks still return 403. |
| [UK, Ireland and dependencies](docs/research-logs/uk-ie.md) | gb (121), ie (6), im (3), je (4), gg (3), gi (2) | Broader platform and industry coverage and a recheck of Jersey's contact. |
| [France, Monaco, Andorra](docs/research-logs/fr-mc-ad.md) | fr (106), mc (1), ad (3) | Further Monaco and Andorra sources. |
| Austria, Switzerland, Liechtenstein | at (6), ch (125), li (3) | Austrian and Liechtenstein industry and platform coverage. |
| [Germany](docs/research-logs/de.md) | de (16) | First pass. Additional platform programs, sector coverage and broader `security.txt` discovery are still open. |
| [Nordics and Baltics](docs/research-logs/nordic-baltic.md) | dk (32), se (73), fi (9), is (3), fo (4), ee (6), lv (32), lt (5) | Sector coverage in the new countries and the Swedish `security.txt` sweep. |
| [Southern Europe](docs/research-logs/south.md) | es (20), pt (8), it (5), mt (5), sm (1), gr (4), cy (4) | **va**. Further Italy, Malta, Greece, Cyprus and San Marino sources. |
| [Central and Eastern Europe](docs/research-logs/cee.md) | pl (34), cz (30), sk (4), si (4), hr (4), ro (4), bg (5), hu (3) | Sector coverage in the new countries. |
| [East, Balkans, transcontinental](docs/research-logs/east.md) | ua (15), md (4), by (2), ru (3), rs (3), ba (2), me (2), mk (3), al (3), xk (2), tr (6), ge (4), am (4), az (3), kz (4) | Further reporting sources and platform coverage. |

The [European coverage pass](docs/research-logs/coverage-2026-12.md) and [follow-up](docs/research-logs/follow-up-2026-12.md) record earlier source checks. The [undercovered country review](docs/research-logs/undercovered-2026-12.md) covers the latest pass through all jurisdictions that started with three or fewer active entries.

The [registry-led follow-up](docs/research-logs/registry-led.md) records operator lists, source verification and group-programme decisions.

## Known limitations

- **Link health.** The [baseline link check](https://github.com/ahmadscience/European-Bugbounty-Programs/actions/runs/49761139835) recorded zero dead URLs and flagged 105 security.txt files. Direct rechecks validated 15. The [six-jurisdiction follow-up](docs/research-logs/undercovered-2026-12.md#targeted-follow-up--vatican-city-belarus-kosovo-monaco-san-marino-and-serbia) records the source checks and remaining publisher issues.
- **Bot protection.** Many large organizations return 403 to automated requests. Their entries are `status: unknown`, or were left out and noted in the logs.
- **Rewards.** `money` was set only when the platform data or policy shows a payout. Gift cards count as money; T-shirts count as `swag`.
- **Country of filing** is the headquarters of the entity running the program. Borderline cases (Airbus, Stellantis, groups with Dutch holding companies) are explained in the logs.

## How to continue

For a person or an agent:

1. Pick a country in the *Not done yet* column. Read [`docs/agent-brief.md`](docs/agent-brief.md) and [CONTRIBUTING.md](CONTRIBUTING.md), and use `programs/no.yaml` as the style reference.
2. Regenerate leads for it: `python3 scripts/discover.py --only de --per-tld 300`. This writes `discovery.md` and `discovery.csv`. Also scan the platform rosters for companies on `.com` domains.
3. Write `programs/<cc>.yaml`, run `python3 scripts/render.py --validate` and the tests, then `python3 scripts/render.py`. Add a log to `docs/research-logs/`.
4. Run `python3 scripts/check_links.py` on the result and update this file.

Countries are independent files, so several people or agents can work in parallel without conflicts.
