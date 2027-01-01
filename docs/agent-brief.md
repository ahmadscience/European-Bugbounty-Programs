# Research brief for one country

Read [AGENTS.md](../AGENTS.md), [QA.md](../QA.md#handoff-checkpoint), and [CONTRIBUTING.md](../CONTRIBUTING.md). Start with the existing YAML for your assigned country and its [research logs](research-logs/).

## Find and verify a candidate

1. **Find leads in the local language.** Search for the local terms for reporting a security flaw, responsible disclosure, and product security. Look in official business registers, national CERT pages, product manuals, and vendor support pages. Public platform rosters and `python3 scripts/discover.py --only <cc>` can also supply leads. Substitute the lowercase country code. GitHub, X, and Reddit can supply leads when relevant. Confirm each lead with the publisher or platform. For a small country, list its hosts from Common Crawl instead of relying on search: download `cluster.idx` for a recent crawl from `data.commoncrawl.org`, then range-request the index blocks for the ccTLD. The [host-inventory pass](research-logs/undercovered-2026-12.md#host-inventory-pass--vatican-city-monaco-and-san-marino--2026-12-25) shows the method and its results. The [TF-CSIRT](https://www.tf-csirt.org/trusted-introducer/directory/) and [FIRST](https://api.first.org/data/v1/teams) team directories list security teams by country.
2. **Open the reporting page.** It must explicitly accept vulnerability reports or be a published security contact. An incident-only form, fraud hotline, privacy complaint route, or generic support inbox needs separate evidence that it accepts security flaws.
3. **Open the operator source.** Use the imprint, terms, registry, or company contact page. File the program where its operator is headquartered. A local office or translation alone does not establish a local program. Search all `programs/` for the operator, brand, and URL before proposing an entry.
4. **Look beyond the home page.** Many companies do not link their policy from the home page. Also try `vdp.DOMAIN`, which YesWeHack uses for disclosure portals, and search for the company name with "vulnerability disclosure" in the local language.
5. **Check the contact file when present.** Use only the public reporting page or file. A valid `security.txt` must be readable, provide a Contact, and have a parseable, unexpired Expires value. Follow a published Canonical field or a verified same-publisher replacement if needed. Limit this work to published records. Never submit reports, probe systems, or reproduce a vulnerability.
6. **Choose the smallest supported claim.** An explicit paid reward supports `bug-bounty` with `rewards: [money]`. A published disclosure policy supports `vdp` or `rdp`. A published contact on its own supports `contact-only`. Leave rewards empty when the source does not state them. Add `hall-of-fame` when the policy offers public recognition, even if optional or at its discretion. Use the platform that runs the reporting portal, including custom `vdp.` domains. Record known closed programs as `closed`.

## Decide what to record

| Evidence | Decision |
|---|---|
| Current reporting channel and local operator are both verified | Propose an active entry. |
| Only a first-party indexed copy of the channel is readable, or the only known contact file has expired | Propose `status: unknown` and say what was blocked or when the file expired. |
| The policy is blocked but a separate valid contact file is reachable | Use the verified contact file for a contact-only entry. Record the blocked page in the log. |
| Operator location is unclear, or no first-party reporting channel can be established | Record the lead and what is missing in the research log. Leave the country count unchanged. |
| A CI flag disagrees with a successful direct recheck of the same URL | Record both results. Leave the URL unchanged unless a persistent issue or valid canonical replacement is confirmed. |
| An incomplete contact file points to a current first-party reporting policy | Verify the policy and use it as the reporting route if the existing file adds no needed reporting information. |

## Return findings to the lead

If delegated, keep the checkout read-only and return short records. The lead applies changes, runs validation, and handles Git.

```text
Country code and operator:
Suggested type and status:
Reporting URL and what it accepts:
Operator URL and location shown:
Contact-file URL and result, if any:
Rewards with evidence, if any:
Rejected or blocked leads and why:
```

If working as the lead, add verified findings to `programs/<cc>.yaml`, follow the existing YAML style, and append the source checks to the relevant [research log](research-logs/). For a country with no verified entries, record the gap without creating an empty data file. Run the commands in [AGENTS.md](../AGENTS.md#commands) and check that the generated pages match the YAML before merging.
