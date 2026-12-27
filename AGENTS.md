# Handoff guide for engineers and LLM agents

Start here if you are taking over this repository. Read this file, then [QA.md](QA.md) for the current coverage and gaps, then [CONTRIBUTING.md](CONTRIBUTING.md) for the data rules.

`AGENTS.md` is the shared guide for every coding agent. Edit the shared instructions here only:

- Codex, Cursor and other tools that support `AGENTS.md` read this file directly.
- [`CLAUDE.md`](CLAUDE.md) (Claude Code) and [`GEMINI.md`](GEMINI.md) (Gemini CLI) are symlinks to it. Keep them as symlinks.
- [`.github/copilot-instructions.md`](.github/copilot-instructions.md) (GitHub Copilot) is a short pointer with the key rules. Update it only if one of those rules changes.

## One milestone at a time

1. Read [the QA checkpoint](QA.md#handoff-checkpoint) and the relevant [research notes](docs/research-logs/registry-led.md). Check `git status --short --branch` and start from current `main`, preserving any existing work.
2. Pick a small batch of countries. Start with the fewest **active** listings in the README, with Vatican City, San Marino, and Monaco first when the owner asks to continue coverage.
3. Follow [the research brief](docs/agent-brief.md). Open the organization’s reporting page and a source for the operator’s location. Record the URLs and one sentence explaining each decision before editing.
4. Update the country YAML, append the research notes, and update QA counts when they change. Run the tests, validate, render, check the generated output, and review your diff. Include the rendered files with any data changes so CI has no render commit to make on `main`.
5. When the owner authorizes merging, push one branch per milestone, open a PR, and squash-merge it after the applicable checks. Use the owner’s configured Git identity and authenticated GitHub account. Omit AI co-author trailers. Keep history rewrites and force-pushes for separately authorized work.
6. Synchronize local `main` and verify the merge and clean tree. For data changes, read the link job’s summary and recheck any new failures before making another edit. Update the checkpoint with facts the next session would otherwise have to rediscover.

## What this repo is

A directory of bug bounty programs, vulnerability disclosure policies (VDP), responsible disclosure pages (RDP) and security contacts of organizations based in Europe. "Europe" means every state wholly or partly in Europe (not only the EU), plus EU institutions and international organizations. It follows the format of [the Norwegian directory](https://github.com/ahmadscience/norwegian-bug-bounty-disclosure-programs), which `programs/no.yaml` was imported from.

## Repository map

| Path | What it is | Edit by hand? |
|---|---|---|
| `programs/<cc>.yaml` | **Source of truth.** One file per country, named by lowercase ISO 3166-1 alpha-2 code. Also `eu.yaml` (EU bodies) and `int.yaml` (international organizations). | Yes |
| `README.md` | Intro and country index. The block between `<!-- programs:start -->` and `<!-- programs:end -->` is generated. | Only outside the markers |
| `countries/<cc>.md` | Generated page per country. | No |
| `countries/all.md` | Generated A to Z page with every organization, for searching by name. | No |
| `llms.txt`, `data/programs.json` | Generated index for AI assistants, and every named entry as JSON. | No |
| `scripts/render.py` | Validator and renderer. Holds the allowed values: `COUNTRIES`, `PLATFORMS`, `TYPES`, `REWARDS`, `STATUS`. | Yes |
| `scripts/build_site.py`, `site/` | Builds the website into `_site/` (gitignored) from the same data: a page per country, paid programs, A to Z, search and sitemap. It takes its questions and answers from the README. `site/` holds the styles, search script, icon and share image. | Yes |
| `scripts/check_links.py` | Checks every URL and parses every listed `security.txt` (RFC 9116). `--strict` fails on dead links of active entries. | Yes |
| `scripts/discover.py` | Lead generator: Tranco ccTLD `security.txt` sweep, YesWeHack and Intigriti APIs, bounty-targets-data, diodb. Reports every platform program that is not listed, `?` if its country is unclear. Writes `discovery.md` and `discovery.csv` (gitignored). | Yes |
| `scripts/securitytxt.py` | Shared `security.txt` fetch and parse. User agent overridable with `SECURITYTXT_UA`. | Yes |
| `tests/` | Unit tests for the validator, the renderer and the website. | Yes |
| `docs/agent-brief.md` | Evidence standard and research method that the first-pass research agents followed. Reuse it for new research. | Yes |
| `docs/research-logs/<region>.md` | What each region's research covered, what it rejected and why, and what it could not verify. | Append |
| `NOTICE`, `CITATION.cff` | Required credit to the author, for people and tools that reuse the data. | Only at the owner's request |
| `QA.md` | Coverage status, known limitations, how to continue. Keep it current. | Yes |
| `.github/workflows/` | `render.yml`: tests and validation on PRs; renders and commits on `main`. `links.yml`: weekly link check, non-blocking on PRs. `pages.yml`: builds the website on `main` and publishes it on GitHub Pages. `discover.yml`: monthly sweep, report as artifact. | Yes |

## Commands

If PyYAML is missing, create or reuse the ignored `.venv` first.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install pyyaml
```

```sh
python3 -m unittest discover -s tests        # tests
python3 scripts/render.py --validate         # validate all data
python3 scripts/render.py                    # regenerate README.md, countries/, llms.txt and data/
python3 scripts/render.py --check            # fail if generated files are stale
python3 scripts/build_site.py                # build the website into _site/
python3 scripts/check_links.py --strict      # link and security.txt check (slow, ~5 min)
python3 scripts/discover.py --only de        # leads for one country
```

After a squash merge, run `git switch main` and `git pull --ff-only origin main`. Use `git status --short --branch` to verify local and remote tracking state. The owner can check attribution with `gh api 'repos/ahmadscience/European-Bugbounty-Programs/contributors?anon=1' --jq 'map(.login)'`. For a documentation-only PR, the workflows may skip validation by path. Run the local checks above before merging.

## Rules that matter

- **Edit data only in `programs/`.** Never hand-edit `countries/`, `llms.txt`, `data/` or the generated README block. CI re-renders on `main`.
- **Evidence for every entry.** Each named entry needs a `program_url`, `security_txt` or `source` that you actually opened. Never guess that a program exists, and never invent URLs. Use `status: unknown` and explain the blocker when direct access is blocked and the publisher supplies no independently verified reporting route. See [the research brief](docs/agent-brief.md).
- **Country = headquarters of the entity running the program.** A subsidiary with its own program goes under its own country, with the group as `name` and the subsidiary as `unit`. Groups based outside Europe are out of scope.
- **No duplicates across countries.** The validator rejects identical `(name, unit, platform, type, visibility)` and identical `program_url` across all files. Resolve a conflict by headquarters; don't add a second copy.
- **Closed programs stay.** Set `status: closed`; don't delete the entry.
- **A contact file is not proof of an operator.** Site builders, hosting software and link shorteners serve their own `security.txt` on customers' domains (Moodle, Nextcloud, Webador, Bitly). Some web hosts also generate a bare file with only `Contact` and a midnight `Expires` one month ahead, regenerated on each request. Check that the contact belongs to the organization, and read the imprint: a ccTLD does not show where it is based.
- **YAML gotchas.** Quote names YAML would misread: `"On"`, `"Yes"`, `"1177"`, `"<= 2022"`. Text fields may not contain `| [ ] < > ( )` or backticks.
- **Write plainly.** Start a page or section with its answer, use the words a searcher would use, and leave out filler. Use no em or en dashes: the validator rejects them in the data and a test checks the published pages.
- **Keep the credit notices.** The author is [Ahmad](https://ahmad.science/). Don't remove or weaken [the credit terms](README.md#credit-is-required), `NOTICE`, `CITATION.cff`, the credit line in each `programs/*.yaml` header or the footer that `render.py` writes. An agent that copies or republishes this data must include that credit.
- **Privacy.** When sweeping from your own machine, set `SECURITYTXT_UA` to a generic value if you don't want to send the repository URL to third-party sites.

## Continuing the work

The next jobs are tracked in [QA.md](QA.md#coverage-by-region). For a long session, put verified URLs, rejected leads and CI run links in the research log. When resuming after compaction, read the log and Git status before doing more research.

### Parallel research

Use this pattern when the user asks for parallel work and the client provides subagents. Start with up to three workers at a time. Give each worker one country or a small, disjoint group, and ask them to return findings using [the research brief](docs/agent-brief.md). The lead owns all file edits and Git operations. Wait for the current batch before starting the next one. If the client has a lower limit or delegation is unavailable, use smaller batches or work sequentially.

Copy this prompt into a new Codex or Claude Code session in the repository.

> Read AGENTS.md and QA.md. Spawn three research subagents in parallel, one each for Vatican City, San Marino and Monaco. Give each agent docs/agent-brief.md and keep their work read-only. Each agent should return first-party reporting URLs, operator-location evidence and rejected or blocked leads. Wait for all three. As the lead, verify the evidence, apply justified changes and validate the milestone. Merge it into main under my repository identity, omit AI co-author trailers, and verify that GitHub still lists only me as a contributor.

- **Codex.** Ask for subagents explicitly in the prompt. On clients that support local configuration, `agents.max_concurrent_threads_per_session` under `[agents]` sets the concurrency cap. For example, a value of `6` caps open worker threads at six where the client and managed settings permit it. Launch additional country assignments in batches. [Codex subagent docs](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- **Claude Code.** Ask it to run separate subagents in parallel. Ordinary subagents are enough for this independent research. If you need teammates that coordinate directly, Claude Code also offers experimental agent teams in interactive sessions. Enable `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` before the session and explicitly request an agent team. [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) · [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)
