# Research log: nordic-baltic (DK, SE, FI, IS, FO, EE, LV, LT)

Global sources: leads/platform_all.tsv (all 927 programs scanned by name/scope), yeswehack_api.tsv, platform_diodb_leads.md, raw H1/Intigriti/Bugcrowd/YWH JSON; Atlassian Marketplace vendor pages (address field) for all ~95 Bugcrowd marketplace engagements; security.txt sweep of ~400 hand-picked national domains; web searches (EN + local language).

Cross-file notes (not edited, for the coordinator):
- no.yaml lists Nordea (HQ Helsinki, FI), PostNord (HQ Solna, SE) and SAS (HQ Stockholm, SE). I did NOT duplicate them in fi/se. Consider moving. Nordea's H1 program is not in the current public H1 data.
- Storebrand Intigriti VDP covers SPP (SE) but is a Norwegian group program; left in no.yaml.

## Denmark (dk.yaml): 30 entries (6 rdp, 5 vdp, 19 contact-only)
Sources: diodb dk leads (TV 2 only), security.txt sweep of ~95 DK domains, searches "responsible disclosure" site:.dk, "ansvarlig offentliggørelse".
- No public platform program of a DK-based org found in platform data.
- status unknown: LEGO and Ørsted (policy URLs from own-domain search results; pages 403/WAF to curl); Arbejdernes Landsbank (security.txt expired 2025-12-30, policy link redirects home); Danske Spil (security.txt expired 2026-12-01); Maersk (security.txt expired 2026-06-25).
- Notes: Spotify-style missing Expires also for Vestas, B&O, Too Good To Go, Saxo (kept, noted). DSB policy link 404 -> contact-only. TV 2 diodb PDF now redirects to tv2danmark.dk -> contact-only.
Rejected:
- Salto Vulnerability Disclosure (Intigriti, danalock.dk in scope): Salto Systems is Spanish.
- Dinero (security.txt points to Visma): Visma group program, Norway.
- Zendesk, Unity: US HQ despite Danish origin.
- MitID/Digitaliseringsstyrelsen, TDC/Nuuday, Lunar, CFCS/SAMSIK, Carlsberg, Novonesis, Pandora, Region H: no security.txt or policy found (several 403/WAF; Lunar security.txt 403).
