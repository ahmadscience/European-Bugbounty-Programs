# Handoff guide for engineers and LLM agents

Start here if you are taking over this repository. Read this file, then [QA.md](QA.md) for the current coverage and gaps, then [CONTRIBUTING.md](CONTRIBUTING.md) for the data rules.

`AGENTS.md` is the shared guide for Codex and Claude Code. Keep [`CLAUDE.md`](CLAUDE.md) linked to it and edit the shared instructions here.

## What this repo is

A directory of bug bounty programs, vulnerability disclosure policies (VDP), responsible disclosure pages (RDP) and security contacts of organizations based in Europe. "Europe" means every state wholly or partly in Europe (not only the EU), plus EU institutions and international organizations. It follows the format of [the Norwegian directory](https://github.com/ahmadscience/norwegian-bug-bounty-disclosure-programs), which `programs/no.yaml` was imported from.

## Repository map

| Path | What it is | Edit by hand? |
|---|---|---|
| `programs/<cc>.yaml` | **Source of truth.** One file per country, named by lowercase ISO 3166-1 alpha-2 code. Also `eu.yaml` (EU bodies) and `int.yaml` (international organizations). | Yes |
| `README.md` | Intro and country index. The block between `<!-- programs:start -->` and `<!-- programs:end -->` is generated. | Only outside the markers |
| `countries/<cc>.md` | Generated page per country. | No |
| `scripts/render.py` | Validator and renderer. Holds the allowed values: `COUNTRIES`, `PLATFORMS`, `TYPES`, `REWARDS`, `STATUS`. | Yes |
| `scripts/check_links.py` | Checks every URL and parses every listed `security.txt` (RFC 9116). `--strict` fails on dead links of active entries. | Yes |
| `scripts/discover.py` | Lead generator: Tranco ccTLD `security.txt` sweep, YesWeHack API, bounty-targets-data, diodb. Writes `discovery.md` and `discovery.csv` (gitignored). | Yes |
| `scripts/securitytxt.py` | Shared `security.txt` fetch and parse. User agent overridable with `SECURITYTXT_UA`. | Yes |
| `tests/test_render.py` | Unit tests for the validator and renderer. | Yes |
| `docs/agent-brief.md` | Evidence standard and research method that the first-pass research agents followed. Reuse it for new research. | Yes |
| `docs/research-logs/<region>.md` | What each region's research covered, what it rejected and why, and what it could not verify. | Append |
| `QA.md` | Coverage status, known limitations, how to continue. Keep it current. | Yes |
| `.github/workflows/` | `render.yml`: tests and validation on PRs; renders and commits on `main`. `links.yml`: weekly link check, non-blocking on PRs. `discover.yml`: monthly sweep, report as artifact. | Yes |

## Commands

```sh
python3 -m pip install pyyaml
python3 -m unittest discover -s tests        # tests
python3 scripts/render.py --validate         # validate all data
python3 scripts/render.py                    # regenerate README.md and countries/
python3 scripts/render.py --check            # fail if generated files are stale
python3 scripts/check_links.py --strict      # link and security.txt check (slow, ~5 min)
python3 scripts/discover.py --only de        # leads for one country
```

## Rules that matter

- **Edit data only in `programs/`.** Never hand-edit `countries/` or the generated README block. CI re-renders on `main`.
- **Evidence for every entry.** Each named entry needs a `program_url`, `security_txt` or `source` that you actually opened. Never guess that a program exists, and never invent URLs. If a page blocks automated access, use `status: unknown` with a comment saying so. See `docs/agent-brief.md`.
- **Country = headquarters of the entity running the program.** A subsidiary with its own program goes under its own country, with the group as `name` and the subsidiary as `unit`. Groups based outside Europe are out of scope.
- **No duplicates across countries.** The validator rejects identical `(name, unit, platform, type, visibility)` and identical `program_url` across all files. Resolve a conflict by headquarters; don't add a second copy.
- **Closed programs stay.** Set `status: closed`; don't delete the entry.
- **YAML gotchas.** Quote names YAML would misread: `"On"`, `"Yes"`, `"1177"`, `"<= 2022"`. Text fields may not contain `| [ ] < > ( )` or backticks.
- **Privacy.** When sweeping from your own machine, set `SECURITYTXT_UA` to a generic value if you don't want to send the repository URL to third-party sites.

## Continuing the work

The next jobs, in priority order, are tracked in [QA.md](QA.md#coverage-by-region). Each country has its own data file. For delegated research, give each agent `docs/agent-brief.md`, its assigned countries, and the location for its log in `docs/research-logs/`.

Validate and merge completed milestones into `main`. Use the repository owner's configured Git identity for AI-assisted commits on their behalf and omit AI co-author trailers.
