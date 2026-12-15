# Data review and handoff · 2026-12-15

**Status: first pass, incomplete.** New here? Read [AGENTS.md](AGENTS.md) first. 884 entries in 15 data files, all valid. Research stopped twice on usage limits, so several countries are only partly covered and 43 have no entries yet. A dash in the README's country table means *not researched yet*, not *no programs exist*. This file says what is done, what is not, and how to continue.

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
| [Belgium and Luxembourg](docs/research-logs/be-lu.md) | be (78) | **lu**; EURid and SWIFT. |
| [UK, Ireland and dependencies](docs/research-logs/uk-ie.md) | gb (120, stopped mid-append) | **ie, im, je, gg, gi**. Kape VPN brands on YesWeHack go in im. |
| [France, Monaco, Andorra](docs/research-logs/fr-mc-ad.md) | fr (105) | **mc, ad** |
| [Austria, Switzerland, Liechtenstein](docs/research-logs/at-ch-li.md) | ch (124) | **at, li** |
| Germany | none | **de**: not started. YesWeHack lists 4 DE programs. |
| [Nordics and Baltics](docs/research-logs/nordic-baltic.md) | dk (30), se (73) | se `security.txt` sweep; **fi, is, fo, ee, lv, lt** |
| [Southern Europe](docs/research-logs/south.md) | es (19), pt (8) | **it, mt, sm, va, gr, cy** |
| [Central and Eastern Europe](docs/research-logs/cee.md) | pl (33), cz (29) | **sk, hu, si, hr, ro, bg** |
| [East, Balkans, transcontinental](docs/research-logs/east.md) | ua (14) | **md, by, ru, rs, ba, me, mk, al, xk, tr, ge, am, az, kz** |

The research log for `at-ch-li` was not written before the limit. The Austrian and Swiss work is in `ch.yaml` only.

## Known limitations

- **Links not checked in bulk yet.** Agents checked each entry as they added it, but `scripts/check_links.py` has not been run on the merged data. Run it before relying on the list. It also runs weekly in CI.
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
