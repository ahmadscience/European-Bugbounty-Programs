#!/usr/bin/env python3
"""Build the website in _site/ from programs/*.yaml.

Static HTML with one page per country, a page of paid programs, an A to Z page,
a search index and a sitemap. The questions and answers come from README.md, so
they are written once. Styles, the search script and the share image are in site/.
.github/workflows/pages.yml publishes the result on GitHub Pages.

Usage: build_site.py [output directory]
"""

import json
import re
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path

try:
    from scripts import render as r
except ImportError:
    import render as r

BASE = "https://ahmadscience.github.io/European-Bugbounty-Programs/"
SITE = "European Bugbounty Programs"
AUTHOR = "https://ahmad.science/"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
ASSETS = r.ROOT / "site"
KINDS = {"bug-bounty": "Bug bounty", "vdp": "Policy", "rdp": "Policy", "contact-only": "Contact"}
# Where links in the README's answers lead on the website.
README_LINKS = {
    "countries/all.md": "a-z/", "#public-bug-bounties-with-cash-rewards": "paid/",
    "#credit-is-required": "#credit", "data/programs.json": "data/programs.json", "programs": f"{r.REPO}/tree/main/programs",
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", r.fold(text)).strip("-")


def full_name(p):
    return p["name"] + (f" / {p['unit']}" if "unit" in p else "")


def tld(code):
    """The label shown beside a country: its top-level domain, or a short code where it has none."""
    return {"gb": ".uk", "xk": "xk", "int": "int"}.get(code, f".{code}")


def date_of(path):
    """Date of the last commit touching a path, or None outside git."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)],
                             cwd=r.ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return out or None


def a(text, url, **attrs):
    extra = "".join(f' {k.rstrip("_").replace("_", "-")}="{escape(v)}"' for k, v in attrs.items())
    return f'<a href="{escape(url)}"{extra}>{escape(text)}</a>'


def ld(data):
    """JSON-LD block. '<' is escaped so that no value can close the script element."""
    return ('<script type="application/ld+json">'
            + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>")


def assign_ids(entries):
    """Give every entry on one country page a stable, unique anchor."""
    seen, ids = set(), {}
    for p in sorted(entries, key=r.sort_key):
        base = slug(full_name(p)) or "entry"
        name, n = base, 2
        while name in seen:
            name, n = f"{base}-{n}", n + 1
        seen.add(name)
        ids[p["_index"]] = name
    return ids


def report_links(p):
    """Links to the reporting page and the contact file, or to the source when neither is known."""
    meta, out = r.PLATFORMS[p["platform"]], []
    name = full_name(p)
    if "program_url" in p:
        label = meta[0] if meta else ("Report page" if p["type"] == "contact-only" else "Read the policy")
        out.append(a(label, p["program_url"], class_="go", aria_label=f"{label}: {name}"))
    if p.get("security_txt") and p["security_txt"] != p.get("program_url"):
        out.append(a("security.txt", p["security_txt"], class_="go", aria_label=f"security.txt: {name}"))
    if not out:
        label = p.get("source_name", "Source")
        out.append(a(label, p.get("source") or p["url"], class_="go", aria_label=f"{label}: {name}"))
    return " ".join(out)


def tags(p):
    out = []
    if not r.is_active(p):
        out.append(f'<span class="tag warn">{r.STATUS[p["status"]][1]}</span>')
    if p["type"] == "bug-bounty" and p["visibility"] == "private-known":
        out.append('<span class="tag">Invite only</span>')
    names = {"money": "Pays", "hall-of-fame": "Public credit", "swag": "Merchandise"}
    out += [f'<span class="tag{" pay" if x == "money" else ""}">{names[x]}</span>' for x in p["rewards"]]
    return " ".join(out)


def entry(p, anchor=None, country=None):
    """One organization. `country` adds a link to its country page."""
    title = a(p["name"], p["url"])
    if "unit" in p:
        title += " / " + (a(p["unit"], p["unit_url"]) if "unit_url" in p else escape(p["unit"]))
    notes = [escape(p["comment"])] if "comment" in p else []
    meta = []
    if "launched" in p:
        meta.append(f"Launched {r.month_year(str(p['launched']))}")
    if "source" in p and p["source"] not in (p.get("program_url"), p.get("security_txt")):
        meta.append("Source: " + a(p.get("source_name", "reference"), p["source"]))
    where = f'<p class="where">{a(r.COUNTRIES[p["_country"]], country)}</p>' if country else ""
    return (f'<li class="entry"{f" id={chr(34)}{anchor}{chr(34)}" if anchor else ""}>'
            f'<div class="who"><h3>{title}</h3>{where}</div>'
            f'<div class="notes">{"".join(f"<p>{n}</p>" for n in notes)}'
            f'{f"<p class={chr(34)}meta{chr(34)}>{escape(chr(183)).join(f" {m} " for m in meta).strip()}</p>" if meta else ""}'
            f'<p class="tags">{tags(p)}</p></div>'
            f'<p class="act">{report_links(p)}</p></li>')


def answers():
    """The README's questions and answers as HTML."""
    text = r.README.read_text(encoding="utf-8").split("## Questions and answers", 1)[1].split("\n## ", 1)[0]

    def inline(s):
        s = escape(s, quote=False)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)

        def target(m):
            url = README_LINKS.get(m[2], m[2])
            if not re.match(r"https://|#|a-z/|paid/|data/", url):
                raise SystemExit(f"README.md: add '{m[2]}' to README_LINKS in build_site.py")
            return f'<a href="{escape(url)}">{m[1]}</a>'
        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", target, s)

    out = []
    for block in text.split("\n### ")[1:]:
        question, body = block.split("\n", 1)
        paragraphs = "".join(f"<p>{inline(x.strip())}</p>" for x in body.strip().split("\n\n"))
        out.append(f"<section><h3>{escape(question.strip())}</h3>{paragraphs}</section>")
    return "\n".join(out)


def page(path, title, description, body, updated, data=(), root=None, script=False, index=True):
    """Full document. `path` is relative to the site root and ends in '/' or is empty."""
    root = "../" * path.count("/") if root is None else root
    url = BASE + path
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{escape(title)}</title>",
        f'<meta name="description" content="{escape(description)}">',
        '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; img-src \'self\' data:; '
        'base-uri \'none\'; form-action \'none\'">',
        '<meta name="referrer" content="no-referrer">',
        '<meta name="color-scheme" content="light dark">',
        '<meta name="author" content="Ahmad">',
    ]
    if index:
        head += [
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:title" content="{escape(title)}">',
            f'<meta property="og:description" content="{escape(description)}">',
            f'<meta property="og:url" content="{url}">', '<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{SITE}">',
            f'<meta property="og:image" content="{BASE}share.png">', '<meta name="twitter:card" content="summary_large_image">',
        ]
    else:
        head.append('<meta name="robots" content="noindex">')
    head += [
        f'<link rel="icon" href="{root}icon.svg" type="image/svg+xml">',
        f'<link rel="stylesheet" href="{root}style.css">',
        f'<link rel="license" href="{LICENSE}">',
    ]
    if script:
        head.append(f'<script src="{root}search.js" defer></script>')
    head += [ld(d) for d in data]
    when = f" Updated {updated}." if updated else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{chr(10).join(head)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="{root or './'}">{SITE}</a>
<nav aria-label="Main"><a href="{root or './'}#countries">Countries</a> <a href="{root}paid/">Paid programs</a> <a href="{root}a-z/">A to Z</a> <a href="{r.REPO}">GitHub</a></nav></header>
<main id="main">
{body}
</main>
<footer>
<p>Neither this list nor a <code>security.txt</code> file grants permission to test. Read the organization's current terms first.</p>
<p>By <a href="{AUTHOR}" rel="author">Ahmad</a> and contributors, <a href="{LICENSE}" rel="license">CC BY 4.0</a>. <a href="{root or './'}#credit">Credit is required</a> if you share this list or its data.{when}</p>
<p><a href="{r.REPO}/issues/new/choose">Report a missing or wrong entry</a> · <a href="{root}data/programs.json">JSON</a> · <a href="{root}llms.txt">llms.txt</a></p>
</footer>
</body>
</html>
"""


def crumbs(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Start", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}


def collection(title, description, path, updated):
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": description,
            "url": BASE + path, "inLanguage": "en", "license": LICENSE,
            "author": {"@type": "Person", "name": "Ahmad", "url": AUTHOR},
            "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE}}
    if updated:
        data["dateModified"] = updated
    return data


def country_page(code, rows, ids, updated):
    title, description, path = r.country_title(code), r.country_summary(code, rows), slug(r.COUNTRIES[code]) + "/"
    parts = [f'<p class="crumb"><a href="../">All countries</a></p><h1>{escape(title)}</h1><p class="lead">{escape(description)}</p>']
    groups = [(name, intro, [p for p in rows if match(p)]) for name, intro, match in r.SECTIONS]
    groups = [g for g in groups if g[2]]
    if len(groups) > 1:
        parts.append('<p class="jump">' + " ".join(a(f"{n} ({len(x)})", "#section-" + slug(n)) for n, _, x in groups) + "</p>")
    for name, intro, found in groups:
        intro = f"<p>{escape(intro.replace('`', ''))}</p>" if intro else ""
        items = "\n".join(entry(p, ids[p["_index"]]) for p in sorted(found, key=r.sort_key))
        parts.append(f'<section id="section-{slug(name)}"><h2>{name}</h2>{intro}<ul class="entries">{items}</ul></section>')
    return page(path, title, description, "\n".join(parts), updated,
                [crumbs(r.COUNTRIES[code], path), collection(title, description, path, updated)])


def build(programs, out):
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    active = [p for p in named if r.is_active(p)]
    updated = r.last_updated()
    by_country = {}
    for p in named:
        by_country.setdefault(p["_country"], []).append(p)
    codes = sorted(by_country, key=lambda c: (c in ("eu", "int"), r.COUNTRIES[c]))
    ids = {c: assign_ids(by_country[c]) for c in codes}
    paths = {c: slug(r.COUNTRIES[c]) + "/" for c in codes}
    pages, modified = {}, {}

    for c in codes:
        modified[paths[c]] = date_of(f"programs/{c}.yaml")
        pages[paths[c]] = country_page(c, by_country[c], ids[c], modified[paths[c]])

    cash = sorted((p for p in named if r.public_cash(p)), key=r.sort_key)
    title = "European bug bounty programs that pay"
    text = (f"{len(cash)} public bug bounty programs run from Europe that pay cash for valid reports, "
            "each with its program page and country.")
    pages["paid/"] = page("paid/", title, text, f'<h1>{title}</h1><p class="lead">{text} Amounts and rules change, so check '
                          'the program page. Invite-only programs are on the country pages.</p><ul class="entries">'
                          + "\n".join(entry(p, country=f"../{paths[p['_country']]}") for p in cash) + "</ul>", updated,
                          [crumbs("Paid programs", "paid/"), collection(title, text, "paid/", updated)])

    letters = {}
    for p in sorted(named, key=lambda p: (r.fold(p["name"]), r.fold(p.get("unit", "")), p["type"])):
        letters.setdefault(r.letter(p), []).append(p)
    title = "European organizations with a security contact, A to Z"
    text = f"All {len(named)} entries in the directory: bug bounties, disclosure policies and security contacts in one list."
    lists = "\n".join(
        f'<section id="{slug(k)}"><h2>{k}</h2><ul class="names">' + "".join(
            f'<li>{a(full_name(p), "../" + paths[p["_country"]] + "#" + ids[p["_country"]][p["_index"]])} '
            f'<span>{r.COUNTRIES[p["_country"]]}, {KINDS[p["type"]].lower()}</span></li>' for p in v) + "</ul></section>"
        for k, v in sorted(letters.items()))
    pages["a-z/"] = page("a-z/", title, text, f'<h1>{title}</h1><p class="lead">{text}</p><p class="jump">'
                         + " ".join(a(k, "#" + slug(k)) for k in sorted(letters)) + f"</p>{lists}", updated,
                         [crumbs("A to Z", "a-z/"), collection(title, text, "a-z/", updated)])

    counts = {c: sum(r.is_active(p) for p in by_country[c]) for c in codes}
    states = sum(c not in ("eu", "int") for c in codes)
    organizations = len({(p["_country"], p["name"]) for p in active})  # some have more than one entry
    title = "European bug bounty programs and security contacts"
    text = (f"Find where to report a security vulnerability to {organizations:,} organizations in {states} European countries: "
            "bug bounties, disclosure policies (VDP) and security.txt contacts.")
    grid = "".join(f'<li><a href="{paths[c]}"><span class="tld">{tld(c)}</span> <span>{r.COUNTRIES[c]}</span> '
                   f'<b>{counts[c]}</b></a></li>' for c in codes)
    options = "".join(f'<option value="{c}">{r.COUNTRIES[c]}</option>' for c in codes)
    credit = f"Source: {SITE} ({r.REPO}) by Ahmad ({AUTHOR}) and contributors, licensed under CC BY 4.0 ({LICENSE})."
    dataset = {"@context": "https://schema.org", "@type": "Dataset", "name": SITE, "description": text, "url": BASE,
               "sameAs": r.REPO, "license": LICENSE, "isAccessibleForFree": True, "spatialCoverage": "Europe",
               "creator": {"@type": "Person", "name": "Ahmad", "url": AUTHOR}, "creditText": credit,
               "keywords": ["bug bounty", "vulnerability disclosure", "VDP", "security.txt", "Europe"],
               "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json",
                                 "contentUrl": BASE + "data/programs.json"}]}
    if updated:
        dataset["dateModified"] = updated
    pages[""] = page("", title, text, f"""<h1>Where to report a security vulnerability in Europe</h1>
<p class="lead">{organizations:,} organizations in {states} countries, each with a link to its bug bounty, disclosure policy or security contact.</p>
<div class="search" id="search" hidden role="search">
<label for="q">Organization</label><input id="q" type="search" autocomplete="off" spellcheck="false">
<label for="c">Country</label><select id="c"><option value="">All of Europe</option>{options}</select>
<label for="k">Type</label><select id="k"><option value="">Any type</option><option value="pay">Pays money</option><option value="bug-bounty">Bug bounty</option><option value="policy">Policy</option><option value="contact-only">Contact</option></select>
<p id="count" role="status"></p><ul id="hits" class="names"></ul>
</div>
<noscript><p>Search needs JavaScript. The <a href="a-z/">A to Z page</a> lists every organization.</p></noscript>
<section id="countries"><h2>Countries</h2><p>The number counts active entries. A country that is missing has none listed yet, which does not mean that none exist.</p><ul class="grid">{grid}</ul></section>
<section class="answers"><h2>Questions and answers</h2>
{answers()}</section>
<section id="credit"><h2>Credit is required</h2><p>The list and its data are free to use, also commercially, if you name <a href="{AUTHOR}">Ahmad</a> as the author with a link to {AUTHOR}, link to <a href="{r.REPO}">the repository</a>, name the license and say what you changed. <a href="{r.REPO}#credit-is-required">Full terms</a>.</p><p>Copy this line:</p><pre>{escape(credit)}</pre></section>""",
                     updated, [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE}, dataset], script=True)

    out.mkdir(parents=True, exist_ok=True)
    for path, text in pages.items():
        (out / path).mkdir(parents=True, exist_ok=True)
        (out / path / "index.html").write_text(text, encoding="utf-8")
        modified.setdefault(path, updated)
    # GitHub Pages serves 404.html at any depth, so its links must be absolute.
    (out / "404.html").write_text(page("404.html", "Page not found", "This page does not exist.",
                                       f'<h1>Page not found</h1><p>Try the <a href="{BASE}">start page</a> or the '
                                       f'<a href="{BASE}a-z/">A to Z list</a>.</p>', None, root=BASE, index=False), encoding="utf-8")
    urls = "\n".join(f"<url><loc>{BASE}{p}</loc>" + (f"<lastmod>{modified[p]}</lastmod>" if modified[p] else "") + "</url>"
                     for p in sorted(pages))
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/'
                                     f'sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
    index = [[full_name(p), r.fold(full_name(p)), p["_country"], "policy" if p["type"] in ("vdp", "rdp") else p["type"],
              int("money" in p["rewards"]), p.get("status", ""), ids[p["_country"]][p["_index"]]]
             for v in letters.values() for p in v]
    (out / "search.json").write_text(json.dumps({"paths": paths, "names": {c: r.COUNTRIES[c] for c in codes}, "entries": index},
                                                ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "data").mkdir(exist_ok=True)
    (out / "data" / "programs.json").write_text(r.render_json(programs), encoding="utf-8")
    (out / "llms.txt").write_text(r.render_llms(programs), encoding="utf-8")
    for f in ASSETS.iterdir():
        shutil.copy(f, out / f.name)
    return pages


def main(argv):
    out = Path(argv[0]) if argv else r.ROOT / "_site"
    programs = r.load()
    r.validate(programs)
    print(f"Built {len(build(programs, out))} pages in {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
