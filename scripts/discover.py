#!/usr/bin/env python3
"""Look for European organisations with a vulnerability reporting channel that
programs/ does not list yet.

Sources, all primary data:
  1. The Tranco top-1M list (https://tranco-list.eu): the --per-tld most
     popular domains under every European country-code TLD. Each one is
     checked for a security.txt (RFC 9116).
  2. Bug bounty platforms: YesWeHack's public API, which states each program's
     country, and the HackerOne, Intigriti, Bugcrowd and YesWeHack scopes
     mirrored by arkadiyt/bounty-targets-data, plus Intigriti's own list. Every
     program not in programs/ is reported. Its country comes from European
     ccTLDs in scope, or is "?" when there are none.
  3. disclose.io's diodb program list: entries whose policy, security.txt or
     contact address is on a European ccTLD.

The output is a list of leads, not entries. Every lead still has to be checked
by a person and meet the criteria in CONTRIBUTING.md before it goes into
programs/. A ccTLD only hints at a country: check where the organization is
based.

Writes discovery.md (report) and discovery.csv (every swept domain).

Usage: discover.py [--per-tld N] [--only CODES] [--no-sweep] [--no-platforms] [--no-diodb]
"""

import argparse
import collections
import csv
import io
import json
import os
import sys
import urllib.parse
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import securitytxt  # noqa: E402
from render import COUNTRIES, load  # noqa: E402

TRANCO = "https://tranco-list.eu/top-1m.csv.zip"
DIODB = "https://raw.githubusercontent.com/disclose/diodb/master/program-list.json"
BOUNTY_TARGETS = "https://raw.githubusercontent.com/arkadiyt/bounty-targets-data/main/data/{}_data.json"
INTIGRITI_API = "https://app.intigriti.com/api/core/public/programs"
YWH_API = "https://api.yeswehack.com/programs?resultsPerPage=100&page={}"

# Country code -> ccTLDs. Most match the ISO code; these are the exceptions.
TLDS = {code: [code] for code in COUNTRIES if code not in ("int", "gb")}
TLDS.update(gb=["uk"], ru=["ru", "su", "xn--p1ai"], by=["by", "xn--90ais"], ua=["ua", "xn--j1amh"],
            rs=["rs", "xn--90a3ac"], mk=["mk", "xn--d1alf"], kz=["kz", "xn--80ao21a"], ge=["ge", "xn--node"],
            gr=["gr", "xn--qxam"], bg=["bg", "xn--90ae"], am=["am", "xn--y9a3aq"], eu=["eu"])
# Widely used as generic TLDs, so a hit says little about the country.
AMBIGUOUS = {"me", "gg", "im", "am", "md", "fm", "eu"}
TLD_TO_COUNTRY = {tld: code for code, tlds in TLDS.items() for tld in tlds}

PLATFORM_HOSTS = {"hackerone.com", "app.intigriti.com", "intigriti.com", "bugcrowd.com", "yeswehack.com",
                  "synack.com", "openbugbounty.org", "zerocopter.com", "hackenproof.com", "immunefi.com", "tumar.one"}


def get(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": securitytxt.UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def host_of(url):
    if "://" not in url:
        url = "https://" + url
    try:
        host = urllib.parse.urlsplit(url.strip()).netloc.lower().split(":")[0].lstrip("*.")
    except ValueError:  # malformed scope entries, e.g. "[app].example.com"
        return ""
    return host[4:] if host.startswith("www.") else host


def country_of(host):
    tld = host.rsplit(".", 1)[-1]
    return TLD_TO_COUNTRY.get(tld)


def known_hosts(programs):
    hosts = set()
    for p in programs:
        for key in ("url", "unit_url", "program_url", "security_txt", "source"):
            if key in p:
                hosts.add(host_of(p[key]))
    return hosts - PLATFORM_HOSTS


def is_known(host, known):
    """True if host, or a parent domain of it, is listed (info.nrk.no matches nrk.no)."""
    parts = host.split(".")
    return any(".".join(parts[i:]) in known for i in range(len(parts) - 1))


def program_key(url):
    """Platform and handle of a program page, so that variants of one URL compare equal."""
    host = host_of(url)
    platform = next((p for p in ("hackerone", "bugcrowd", "intigriti", "yeswehack") if host.endswith(p + ".com")), None)
    if not platform:
        return None
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path).lower()
    parts = [x for x in path.split("/") if x not in ("", "researcher", "programs", "engagements", "detail")]
    return (platform, "/".join(parts)) if parts else None


def tranco_domains(per_tld, codes):
    data = zipfile.ZipFile(io.BytesIO(get(TRANCO))).read("top-1m.csv").decode()
    picked = collections.defaultdict(list)
    for line in data.splitlines():
        rank, domain = line.split(",", 1)
        code = country_of(domain)
        if code in codes and len(picked[code]) < per_tld:
            picked[code].append((int(rank), domain))
    return picked


def platform_leads(codes):
    """(country, platform, name, url, evidence) for every platform program.

    The country is "?" when no scope host has a European ccTLD. Those rows still
    need a person to look at the headquarters: a company on .com has no signal.
    """
    leads = []
    try:
        page, ywh = 1, []
        while True:
            data = json.loads(get(YWH_API.format(page)))
            ywh += data["items"]
            if page >= data["pagination"]["nb_pages"]:
                break
            page += 1
        for p in ywh:
            code = (p.get("country") or "").lower()
            if code in codes:
                leads.append((code, "yeswehack", p["title"], f"https://yeswehack.com/programs/{p['slug']}",
                              "country field"))
    except OSError as e:
        print(f"YesWeHack API failed: {e}", file=sys.stderr)
    try:  # includes suspended and apply-to-join programs, which the mirrored data leaves out
        for p in json.loads(get(INTIGRITI_API)):
            url = f"https://www.intigriti.com/programs/{p['companyHandle']}/{p['handle']}/detail"
            leads.append(("?", "intigriti", p["name"].strip(), url,
                          "suspended" if p.get("status") == 4 else "Intigriti API"))
    except OSError as e:
        print(f"Intigriti API failed: {e}", file=sys.stderr)
    for platform in ("hackerone", "intigriti", "bugcrowd", "yeswehack"):
        try:
            programs = json.loads(get(BOUNTY_TARGETS.format(platform)))
        except OSError as e:
            print(f"{platform} data failed: {e}", file=sys.stderr)
            continue
        for p in programs:
            hosts = [host_of(p["website"])] if p.get("website") else []
            for t in (p.get("targets") or {}).get("in_scope", []):
                target = str(t.get("asset_identifier") or t.get("endpoint") or t.get("target") or "")
                if "." in target and " " not in target:
                    hosts.append(host_of(target))
            votes = collections.Counter(c for c in map(country_of, hosts) if c in codes)
            url = p.get("url") or f"https://yeswehack.com/programs/{p.get('id')}"
            code, n = votes.most_common(1)[0] if votes else ("?", 0)
            leads.append((code, platform, p.get("name", "").strip(), url, f"{n} of {len(hosts)} scope hosts"))
    return leads


def diodb_leads(codes):
    leads = []
    for p in json.loads(get(DIODB)):
        urls = [p.get("policy_url") or "", p.get("securitytxt_url") or ""]
        mail = str(p.get("contact_email") or "").lower()
        hosts = [host_of(u) for u in urls if "://" in u] + ([mail.split("@", 1)[1]] if "@" in mail else [])
        votes = collections.Counter(c for c in map(country_of, hosts) if c in codes)
        if votes:
            leads.append((votes.most_common(1)[0][0], p.get("program_name", ""), p.get("policy_url") or "",
                          p.get("offers_bounty") or "", hosts))
    return leads


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-tld", type=int, default=300, help="Tranco domains to sweep per ccTLD")
    ap.add_argument("--only", help="comma-separated country codes (default: all)")
    ap.add_argument("--no-sweep", action="store_true")
    ap.add_argument("--no-platforms", action="store_true")
    ap.add_argument("--no-diodb", action="store_true")
    args = ap.parse_args()
    codes = set(args.only.split(",")) if args.only else set(TLDS)

    programs = load()
    known = known_hosts(programs)
    listed = {program_key(p["program_url"]) for p in programs if p.get("program_url")}
    out = ["## Discovery sweep", ""]
    rows = []
    if not args.no_sweep:
        picked = tranco_domains(args.per_tld, codes)
        domains = [(code, rank, d) for code, items in picked.items() for rank, d in items]
        print(f"Sweeping {len(domains)} domains from Tranco ...", file=sys.stderr)
        with ThreadPoolExecutor(max_workers=48) as pool:
            hits = list(pool.map(lambda x: securitytxt.discover(x[2]), domains))
        for (code, rank, domain), hit in zip(domains, hits):
            row = {"country": code, "rank": rank, "domain": domain, "known": is_known(domain, known),
                   "security_txt": "", "contact": "", "policy": "", "acknowledgments": "", "expires": "",
                   "problems": ""}
            if hit:
                url, parsed = hit
                f = parsed["fields"]
                row.update(security_txt=url, contact=" ".join(f.get("contact", [])),
                           policy=" ".join(f.get("policy", [])),
                           acknowledgments=" ".join(f.get("acknowledgments", [])),
                           expires=(f.get("expires") or [""])[0], problems="; ".join(securitytxt.problems(parsed)))
            rows.append(row)
        with open(ROOT / "discovery.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["domain"])
            w.writeheader()
            w.writerows(rows)
        found = [r for r in rows if r["security_txt"]]
        new = [r for r in found if not r["known"]]
        out += [f"- Domains swept (Tranco, top {args.per_tld} per ccTLD): **{len(rows)}**",
                f"- With a security.txt: **{len(found)}** ({len(found) / max(len(rows), 1):.1%})",
                f"- New leads: **{len(new)}**", "", "### security.txt leads not in programs/", "",
                "| Country | Rank | Domain | security.txt | Policy | Problems |", "|---|---|---|---|---|---|"]
        for r in sorted(new, key=lambda r: (r["country"], r["rank"])):
            amb = " (ambiguous TLD)" if r["domain"].rsplit(".", 1)[-1] in AMBIGUOUS else ""
            out.append(f"| {r['country']}{amb} | {r['rank']} | {r['domain']} | {r['security_txt']} | "
                       f"{r['policy'] or '-'} | {r['problems'] or '-'} |")
    if not args.no_platforms:
        leads = {program_key(l[3]): l for l in reversed(platform_leads(codes)) if program_key(l[3]) not in listed}.values()
        if args.only:
            leads = [l for l in leads if l[0] != "?"]
        out += ["", "### Platform programs not in programs/", "",
                "`?` means no European domain in scope. Check the headquarters by hand.", "",
                "| Country | Platform | Program | Evidence |", "|---|---|---|---|"]
        out += [f"| {c} | {pf} | [{n}]({u}) | {e} |" for c, pf, n, u, e in sorted(leads)] or ["- none"]
    if not args.no_diodb:
        leads = [d for d in diodb_leads(codes) if not any(is_known(h, known) for h in d[4])]
        out += ["", "### disclose.io diodb leads not in programs/", ""]
        out += [f"- {c}: {n}: {u or '-'} (bounty: {b or '?'})" for c, n, u, b, _ in sorted(leads)] or ["- none"]

    report = "\n".join(out)
    (ROOT / "discovery.md").write_text(report + "\n", encoding="utf-8")
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(report + "\n")


if __name__ == "__main__":
    main()
