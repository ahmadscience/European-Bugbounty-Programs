# Contributing

Know of a European bug bounty, vulnerability disclosure (VDP) or responsible disclosure program that is missing, or is something in the list wrong? Great!

## How to do it

1. Edit the file for the country in [`programs/`](programs), for example [`programs/de.yaml`](programs/de.yaml) for Germany. Create the file if the country has none yet: its name is the country's lowercase [ISO 3166-1 alpha-2](https://www.iso.org/iso-3166-country-codes.html) code. **Do not** edit `README.md`, `countries/`, `llms.txt` or `data/`; they are generated from the data once the change lands on `main`.
2. Send a pull request. The fields are described [below](#fields).
3. A check runs on the pull request and flags anything missing or invalid.

Don't want to open a pull request? [Open an issue](../../issues/new/choose) with a link to the program, and someone will take it from there.

Example entry:

```yaml
- name: Swiss Post
  url: https://www.post.ch
  platform: yeswehack
  visibility: public
  type: bug-bounty
  program_url: https://yeswehack.com/programs/swiss-post
  rewards: [money, hall-of-fame]
  security_txt: https://www.post.ch/.well-known/security.txt
```

Use `status: paused` when the platform lists a pause. Is a program closed? Set `status: closed` instead of removing the entry.

## What belongs in the list?

- Programs run by organizations based in Europe: every state wholly or partly in Europe, including Türkiye, the Caucasus, Kazakhstan and Russia, and the Crown Dependencies, Gibraltar and the Faroe Islands. EU institutions and agencies go in `programs/eu.yaml`; other international organizations based in Europe, such as CERN, go in `programs/int.yaml`.
- An organization is filed under the country where the entity running the program is based. A European subsidiary or brand of a foreign group belongs in the subsidiary's country if it runs its own program or policy: list the owner as `name` and the subsidiary or brand as `unit`. A program of a group based outside Europe does not belong here just because it covers European customers.
- Both paid bug bounty programs and disclosure programs without cash rewards (`type: rdp` or `type: vdp`).
- Organizations with no formal policy page that at least accept reports through a published `security.txt` or a stated security contact (`type: contact-only`).
- Private programs only if their existence is publicly known (`visibility: private-known`) and you can cite a source. If a program is secret, omit `name` and set `visibility: undisclosed`.
- Don't add an organization just because you think it *should* have a program. It needs an actual published reporting channel.

## Sources and status

Give at least one public reference in `program_url`, `security_txt` or `source` for every named entry. Prefer the organization's own policy or its page on the platform. Check that the reference supports the stated brand, reward and launch date. Use `status: unknown` when the reporting channel is uncertain, for example a `security.txt` whose `Expires` date has passed. Leave out identifying details and links for unnamed entries.

Write notes (`comment`) in English, as one or two short sentences. Text fields may not contain `| [ ] < > ( )` or backticks, and no em or en dashes.

## Fields

| Field | Required | Values |
|---|---|---|
| `name` | yes (except undisclosed) | Organization name. |
| `url` | yes (except undisclosed) | Organization's website. |
| `unit` | no | Subsidiary or brand, e.g. a national subsidiary of a group. |
| `unit_url` | no | Website of the unit. Requires `unit`. |
| `platform` | yes | `hackerone` · `intigriti` · `bugcrowd` · `yeswehack` · `synack` · `zerocopter` · `hackrate` · `hackenproof` · `bugbountych` · `immunefi` · `standoff365` · `bizone` · `bugbountyru` · `huntr` · `openbugbounty` · `qarabug` · `tumar` · `none` (self-hosted). Use the platform that runs the reporting portal, including custom `vdp.` domains; for example, use `yeswehack` for a VDP portal that displays YesWeHack infrastructure. Missing a platform? Add it to `PLATFORMS` in [`scripts/render.py`](scripts/render.py). |
| `visibility` | yes | `public` · `private-known` (private, but publicly known to exist) · `undisclosed` |
| `type` | yes | `bug-bounty` · `vdp` (vulnerability disclosure policy) · `rdp` (responsible disclosure page) · `contact-only` (only a `security.txt` or a security contact) |
| `program_url` | no | Link to the program or policy. |
| `rewards` | yes | List of `money` · `hall-of-fame` · `swag`. An empty list means no reward is listed. `money` requires `type: bug-bounty`. Add `hall-of-fame` when the policy offers public recognition or credit, even if optional or at its discretion. |
| `security_txt` | no | Link to the organization's `security.txt`. |
| `launched` | no | `YYYY`, `YYYY-MM`, or `"<= YYYY"` if only an upper bound is known. |
| `source` | no | Link documenting the program. Required for `private-known` without a `program_url`. |
| `source_name` | no | Display name for the source. Requires `source`. |
| `comment` | no | Short English note, e.g. a caveat or context. |
| `status` | no | `active` (default) · `unknown` · `paused` · `closed` |

## Preview locally

```sh
python3 -m pip install pyyaml
python3 -m unittest discover -s tests
python3 scripts/render.py
```

Run `python3 scripts/render.py --check` to see whether the generated files are in sync with `programs/` without writing anything.

`python3 scripts/check_links.py` checks that every link in `programs/` works, and parses every listed `security.txt` against [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116). It also runs automatically every week.

`python3 scripts/discover.py` looks for organizations that are not listed yet. It sweeps the most popular domains under every European country-code TLD in the [Tranco list](https://tranco-list.eu) for a `security.txt`, reads YesWeHack's program list (which states each program's country) and the HackerOne, Intigriti, Bugcrowd and YesWeHack scopes in [bounty-targets-data](https://github.com/arkadiyt/bounty-targets-data), and compares against [disclose.io's list](https://github.com/disclose/diodb). The output is leads to verify by hand, not finished entries. It runs automatically every month, and the report is attached to the run under Actions.

## License

By contributing you agree that your contribution is published under [CC BY 4.0](LICENSE). Anyone who shares the list must credit [Ahmad](https://ahmad.science/) and link to his website and this repository, as the [credit terms](README.md#credit-is-required) set out. Keep the credit line at the top of each file in `programs/`, and add it to new files.
