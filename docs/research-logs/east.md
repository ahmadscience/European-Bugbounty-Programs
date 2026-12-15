# Research log: east region

## Platform sweep (all countries)
- platform_all.tsv scanned in full. Hits for this region: Trendyol (H1, TR), Bloompeak (Bugcrowd, TR), BrizoIT (Bugcrowd, UA). Nothing in yeswehack_api.tsv for this region.
- HackenProof: all 333 program slugs listed on hackenproof.com/programs (pages 1-45) checked by name; candidate pages parsed from their embedded Nuxt data (company, status, dates, max bounty).
- Rejected platform leads (HQ outside region or unclear):
  - Picsart (H1): PicsArt, Inc., Delaware, Miami office.
  - Krisp (H1): Krisp Technologies, Inc., Delaware.
  - inDrive (H1): US HQ, not KZ.
  - Stripo (H1): "Stripo Inc", made in Ukraine but legal entity appears US; could not confirm, left out.
  - OWOX (H1): OWOX Inc.
  - CS Money (H1): Cyprus entities in Limassol, lead for CY.
  - Superhuman/Grammarly, Semrush, EPAM: US.
  - SaaSJet (Bugcrowd): data controller SaaSJet Sp. z o.o., Warsaw, lead for PL.
  - Stiltsoft (Bugcrowd): Tallinn, lead for EE.
  - Railsware (Bugcrowd): Kyiv/Krakow/Dubai entities, legal seat unresolved, left out.
  - Move Work Forward: Singapore. Broken Build: London LLP. AppLiger: Polish sp. z o.o. DevAcrobats: Sofia, lead for BG. Bytera: Berlin. Colined: Florida. Redmoon: Wellington NZ. ToolsPlus: Kuala Lumpur. Vectors: France. Inprowiser: New York. Almarise: Warsaw. AgilePulse: UK. StonikByte: Romanian SRL, lead for RO. Opus Guard: Inc.
  - Other Atlassian Marketplace vendors on Bugcrowd not individually checked (Creativas, Deview Studios, Vico, APTIS, BOJA, Raley Apps); none showed a sign of this region.
  - HackenProof: WhiteBIT, WhiteMarket, Whitechain (Ukrainian-founded, now Austrian/Lithuanian entities), Kuna (UAB KUNA PRO, Lithuania, shut down April 2025), Trustee Plus (Trustee Global UAB, Lithuania), AMLBot (Hong Kong/Lithuania), Hacken and HackenProof (Estonia), Tickets Travel Network (program run by TTN holding in Vienna, tickets.ua is its Ukrainian operating company; lead for AT), EXMO (UK), Fastex (ended), P2B (unclear entity).

## Ukraine (ua.yaml): 14 entries
- Sources: platform data, HackenProof, security.txt checks of about 65 Ukrainian domains, web search in Ukrainian for bug bounty news (DOU, KMU, bank sites).
- status unknown: Prozorro (program page is a JS app, unreadable), Rozetka (Cloudflare 403, only an own-domain search snippet), lifecell (security.txt without Expires, later 403), VKKSU (security.txt without Expires, policy 404).
- closed: Diia (Bugcrowd rounds 2020 and 2021), Raiffeisen Bank Ukraine (HackenProof, ended Feb 2024). Paused: Meest Poshta.
- MacPaw: HQ Kyiv per its own About page, but contracting entity MacPaw Way Ltd is registered in Cyprus; listed under UA with a comment.
- Rejected: monobank (one-off two-week hackathon-style bounty in Nov 2023, no standing channel); Kyivstar (Bugcrowd program in 2018, no current reference; parent listed outside UA); Nova Poshta, Ukrzaliznytsia, Ukrposhta, Oschadbank, Diia domain, Kyivstar: no security.txt or policy found; Grammarly, Preply: US companies; Readdle, Reface, Genesis, Ajax: no channel found.
- Not verified: Ministry of Digital Transformation's 2025 resolution No. 1580 enables government bug bounties, but no running public offer was found.
