# Reporting channels and link repairs · 2026-12-15

## Link repairs

- **Kazakhstan.** The [official Adilet legacy portal](https://old.adilet.zan.kz/rus/docs/V2400034211) returned HTTP 200 and the document title matches the registered vulnerability reporting rules. The current portal hostname failed TLS verification in CI and on direct recheck.
- **Infront and Oslo Market Solutions.** The [OMS homepage](https://oms.no/) redirects to the [current Infront homepage](https://www.infront.co/global/en.html). The original disclosure page and the indexed Manamind copy both failed TLS verification. The reporting status remains uncertain.
- **Yara.** The former intake hostname failed TLS hostname verification. [FireBounty's historical listing](https://firebounty.com/9474-yaranl/) was reachable and links to that former hostname. The entry now links to the listing as historical evidence, with status unknown.
- **Holtålen and Trøndelag.** The listed contact files returned 404 on recheck, including the alternate host or slash form. The municipality's general contact page did not provide a substitute for security reports. Trøndelag's county IT regulations describe internal escalation for users of the county's IT services, which differs from the public contact this record represents.
- **Jobreg.** The official [homepage](https://www.jobreg.no/) and [disclosure policy](https://www.jobreg.no/security.php?lang=en) were readable through web search. Direct rechecks of both hosts and the policy timed out. The entry remains unknown.
