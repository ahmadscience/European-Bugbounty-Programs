#!/usr/bin/env python3
"""Validate programs/*.yaml and render README.md, countries/*.md, llms.txt and data/programs.json.

countries/all.md lists every organization from every country on one page.
llms.txt is a short index for AI assistants (https://llmstxt.org), and
data/programs.json holds every named entry for scripts and search tools.

Each file in programs/ holds the entries for one country, named by its
lowercase ISO 3166-1 alpha-2 code (programs/de.yaml), plus programs/eu.yaml
for EU institutions and programs/int.yaml for other international bodies
based in Europe.

Usage: render.py [--validate | --check]
"""

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "programs"
PAGES = ROOT / "countries"
ALL = PAGES / "all.md"
README = ROOT / "README.md"
LLMS = ROOT / "llms.txt"
JSON = ROOT / "data" / "programs.json"
REPO = "https://github.com/ahmadscience/European-Bugbounty-Programs"
SITE = "https://ahmadscience.github.io/European-Bugbounty-Programs/"
RAW = "https://raw.githubusercontent.com/ahmadscience/European-Bugbounty-Programs/main"
START = "<!-- programs:start -->"
END = "<!-- programs:end -->"

# Every state wholly or partly in Europe, the dependencies with their own
# ccTLD, and two pseudo-codes. Keep alphabetical by name.
COUNTRIES = {
    "al": "Albania", "ad": "Andorra", "am": "Armenia", "at": "Austria", "az": "Azerbaijan",
    "by": "Belarus", "be": "Belgium", "ba": "Bosnia and Herzegovina", "bg": "Bulgaria",
    "hr": "Croatia", "cy": "Cyprus", "cz": "Czechia", "dk": "Denmark", "ee": "Estonia",
    "fo": "Faroe Islands", "fi": "Finland", "fr": "France", "ge": "Georgia", "de": "Germany",
    "gi": "Gibraltar", "gr": "Greece", "gg": "Guernsey", "hu": "Hungary", "is": "Iceland",
    "ie": "Ireland", "im": "Isle of Man", "it": "Italy", "je": "Jersey", "kz": "Kazakhstan",
    "xk": "Kosovo", "lv": "Latvia", "li": "Liechtenstein", "lt": "Lithuania", "lu": "Luxembourg",
    "mt": "Malta", "md": "Moldova", "mc": "Monaco", "me": "Montenegro", "nl": "Netherlands",
    "mk": "North Macedonia", "no": "Norway", "pl": "Poland", "pt": "Portugal", "ro": "Romania",
    "ru": "Russia", "sm": "San Marino", "rs": "Serbia", "sk": "Slovakia", "si": "Slovenia",
    "es": "Spain", "se": "Sweden", "ch": "Switzerland", "tr": "Türkiye", "ua": "Ukraine",
    "gb": "United Kingdom", "va": "Vatican City",
    "eu": "European Union institutions", "int": "International organisations",
}
PLATFORMS = {
    "hackerone": ("HackerOne", "https://hackerone.com"),
    "intigriti": ("Intigriti", "https://www.intigriti.com"),
    "bugcrowd": ("Bugcrowd", "https://bugcrowd.com"),
    "yeswehack": ("YesWeHack", "https://www.yeswehack.com"),
    "synack": ("Synack", "https://www.synack.com"),
    "zerocopter": ("Zerocopter", "https://www.zerocopter.com"),
    "hackrate": ("Hackrate", "https://hckrt.com"),
    "hackenproof": ("HackenProof", "https://hackenproof.com"),
    "bugbountych": ("Bug Bounty Switzerland", "https://www.bugbounty.ch"),
    "immunefi": ("Immunefi", "https://immunefi.com"),
    "standoff365": ("Standoff 365", "https://bugbounty.standoff365.com"),
    "bizone": ("BI.ZONE Bug Bounty", "https://bugbounty.bi.zone"),
    "bugbountyru": ("BugBounty.ru", "https://bugbounty.ru"),
    "qarabug": ("Qarabug", "https://qarabug.az"),
    "huntr": ("huntr", "https://huntr.com"),
    "openbugbounty": ("Open Bug Bounty", "https://www.openbugbounty.org"),
    "tumar": ("Tumar.One", "https://tumar.one"),
    "none": None,
}
VISIBILITY = ("public", "private-known", "undisclosed")
TYPES = ("bug-bounty", "rdp", "vdp", "contact-only")
REWARDS = {
    "money": ("💰", "Money"),
    "hall-of-fame": ("🏆", "Hall of Fame"),
    "swag": ("👕", "Swag"),
}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
STATUS = {
    "active": None,
    "unknown": ("⚠️", "Uncertain status"),
    "paused": ("⏸️", "Paused"),
    "closed": ("🔴", "Closed"),
}
SECTIONS = [
    ("Public bug bounties", None,
     lambda p: p["type"] == "bug-bounty" and p["visibility"] == "public"),
    ("Private bug bounties", "Participation requires an invitation from the organization or the platform.",
     lambda p: p["type"] == "bug-bounty" and p["visibility"] == "private-known"),
    ("Disclosure policies", "Published rules for reporting vulnerabilities (VDP and responsible disclosure).",
     lambda p: p["type"] in ("rdp", "vdp")),
    ("Contact only", "Only a reporting channel is documented, such as a `security.txt`.",
     lambda p: p["type"] == "contact-only"),
]
LAUNCHED_RE = re.compile(r"^(<= )?\d{4}(-(0[1-9]|1[0-2]))?$")
TEXT_FIELDS = ("name", "unit", "source_name", "comment")
URL_FIELDS = ("url", "unit_url", "program_url", "source", "security_txt")
UNSAFE_TEXT_RE = re.compile(r"[|\[\]<>()`\\\n\r]")
URL_RE = re.compile(r"^https://[^\s|<>()\[\]`\\]+$")
UPDATED_RE = re.compile(r" · Last updated \d{4}-\d{2}-\d{2}")
ALLOWED = TEXT_FIELDS + URL_FIELDS + ("platform", "visibility", "type", "rewards", "launched", "status")


def flag(code):
    if code == "int":
        return "🌐"
    return "".join(chr(0x1F1E6 + ord(c) - ord("a")) for c in code)


def fail(where, msg):
    sys.exit(f"{where}: {msg}")


class ProgramLoader(yaml.SafeLoader):
    """Reject repeated fields instead of silently keeping the last value."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            sys.exit(f"duplicate field in mapping at line {node.start_mark.line + 1}")
        return mapping


def where(p, i):
    return f"programs/{p.get('_country', '?')}.yaml entry {i + 1}" + (f" ({p['name']})" if "name" in p else "")


def validate(programs):
    """Validate a list of entries, each carrying a '_country' key added by load()."""
    if not isinstance(programs, list):
        sys.exit("programs must be a list")
    for i, p in enumerate(programs):
        w = where(p, p.get("_index", i))
        if not isinstance(p, dict):
            fail(w, "must be a mapping")
        if p.get("_country", "no") not in COUNTRIES:
            fail(w, f"unknown country file '{p.get('_country')}'")
        for key in p:
            if key not in ALLOWED and not key.startswith("_"):
                fail(w, f"unknown field '{key}'")
        for key in ("platform", "visibility", "type", "rewards"):
            if key not in p:
                fail(w, f"missing '{key}'")
        for key in TEXT_FIELDS:
            if key in p and (not isinstance(p[key], str) or not p[key].strip() or UNSAFE_TEXT_RE.search(p[key])):
                fail(w, f"'{key}' must be plain text without |[]<>()` characters")
        for key in URL_FIELDS:
            if key in p and (not isinstance(p[key], str) or not URL_RE.match(p[key])):
                fail(w, f"'{key}' must be a plain https:// URL")
        if not isinstance(p["rewards"], list):
            fail(w, "'rewards' must be a list (may be empty)")
        if not isinstance(p["platform"], str) or p["platform"] not in PLATFORMS:
            fail(w, f"unknown platform '{p['platform']}' (add it to PLATFORMS in scripts/render.py)")
        if p["visibility"] not in VISIBILITY:
            fail(w, f"unknown visibility '{p['visibility']}'")
        if p["type"] not in TYPES:
            fail(w, f"unknown type '{p['type']}'")
        for r in p["rewards"]:
            if not isinstance(r, str) or r not in REWARDS:
                fail(w, f"unknown reward '{r}'")
        if len(set(p["rewards"])) != len(p["rewards"]):
            fail(w, "duplicate reward")
        for field, required in (("unit_url", "unit"), ("source_name", "source")):
            if field in p and required not in p:
                fail(w, f"'{field}' requires '{required}'")
        if p["visibility"] == "undisclosed":
            if p["type"] != "bug-bounty" or any(k in p for k in TEXT_FIELDS + URL_FIELDS):
                fail(w, "undisclosed entries must be anonymous bug bounties without text or links")
        elif "name" not in p or "url" not in p:
            fail(w, "missing 'name' or 'url'")
        elif not any(k in p for k in ("program_url", "security_txt", "source")):
            fail(w, "provide a program_url, security_txt or source")
        if "launched" in p and not LAUNCHED_RE.match(str(p["launched"])):
            fail(w, f"bad 'launched' value '{p['launched']}' (use YYYY, YYYY-MM or '<= YYYY')")
        if not isinstance(p.get("status", "active"), str) or p.get("status", "active") not in STATUS:
            fail(w, f"unknown status '{p['status']}'")
        for field in TEXT_FIELDS:
            if re.search("[\u2013\u2014]", str(p.get(field, ""))):
                fail(w, f"'{field}' contains a long dash (use a hyphen, comma or colon)")
        if "money" in p["rewards"] and p["type"] != "bug-bounty":
            fail(w, "'money' reward requires type 'bug-bounty'")
        if p["type"] == "contact-only" and p["platform"] != "none":
            fail(w, "contact-only entries must have platform 'none' (use vdp/rdp for platform programs)")
        if p["visibility"] == "private-known" and "source" not in p and "program_url" not in p:
            fail(w, "private-known programs need a 'source' (or 'program_url') documenting them")
    seen, pages = {}, {}
    for i, p in enumerate(programs):
        if p["visibility"] == "undisclosed":
            continue
        key = (p["name"].lower(), p.get("unit", "").lower(), p["platform"], p["type"], p["visibility"])
        if key in seen:
            fail(where(p, p.get("_index", i)), f"duplicate of {seen[key]}")
        seen[key] = where(p, p.get("_index", i))
        # Two entries pointing at the same program page are almost always a duplicate.
        if "program_url" in p:
            page = re.sub(r"^https://(www\.)?", "", p["program_url"].lower()).rstrip("/")
            if page in pages:
                fail(where(p, p.get("_index", i)), f"same program_url as {pages[page]}")
            pages[page] = where(p, p.get("_index", i))


def load():
    """Read every programs/<code>.yaml and tag entries with their country code."""
    programs = []
    for path in sorted(DATA.glob("*.yaml")):
        code = path.stem
        if code not in COUNTRIES:
            sys.exit(f"{path.relative_to(ROOT)}: file name must be a country code from COUNTRIES")
        rows = yaml.load(path.read_text(encoding="utf-8"), Loader=ProgramLoader) or []
        if not isinstance(rows, list):
            sys.exit(f"{path.relative_to(ROOT)} must be a list")
        for i, p in enumerate(rows):
            if isinstance(p, dict):
                p["_country"], p["_index"] = code, i
            programs.append(p)
    return programs


def link(text, url):
    return f"[{text}]({url})" if url else text


def company(p):
    out = link(p["name"], p["url"])
    if "unit" in p:
        out += " - " + link(p["unit"], p.get("unit_url"))
    state = p.get("status", "active")
    if state == "closed":
        out = f"~~{out}~~"
    if state != "active":
        emoji, title = STATUS[state]
        out += f' <span title="{title}">{emoji}</span>'
    return out


def platform_program(p):
    """Link to the reporting page when known."""
    meta = PLATFORMS[p["platform"]]
    url = p.get("program_url")
    label = "Contact" if p["type"] == "contact-only" else "Policy"
    links = []
    if meta or url:
        links.append(link(meta[0] if meta else label, url))
    if p.get("security_txt") and p["security_txt"] != url:
        links.append(link("security.txt", p["security_txt"]))
    return "<br>".join(links) or "-"


def rewards(p):
    if not p["rewards"]:
        return "Unspecified" if p["type"] == "bug-bounty" else "-"
    icons = " ".join(f'<span title="{title}">{emoji}</span>' for emoji, title in (REWARDS[r] for r in p["rewards"]))
    return icons + " ?" if p.get("status") == "unknown" else icons


def month_year(value):
    prefix = ""
    if value.startswith("<= "):
        prefix, value = "no later than ", value[3:]
    if "-" in value:
        year, month = value.split("-")
        return f"{prefix}{MONTHS[int(month) - 1]} {year}"
    return prefix + value


def details(p):
    extra = []
    if "launched" in p:
        extra.append(f"Launched {month_year(str(p['launched']))}")
    if "source" in p and p["source"] not in (p.get("program_url"), p.get("security_txt")):
        extra.append(link(p.get("source_name", "Source"), p["source"]))
    return "<br>".join(filter(None, (p.get("comment", ""), " · ".join(extra)))) or "-"


def country_cell(p):
    code = p["_country"]
    return f"{flag(code)} [{COUNTRIES[code]}](countries/{code}.md)"


# Letters that Unicode does not decompose into a base letter and an accent.
FOLD = str.maketrans({"ø": "o", "ł": "l", "đ": "d", "ð": "d", "æ": "ae", "œ": "oe", "ß": "ss", "þ": "th", "ı": "i"})


def fold(text):
    """Lowercase without accents, so that Šiaulių sorts and files under S."""
    text = unicodedata.normalize("NFKD", text.lower().translate(FOLD))
    return "".join(c for c in text if not unicodedata.combining(c))


def sort_key(p):
    """Active entries first, then by name."""
    return (not is_active(p), fold(p.get("name", "")), fold(p.get("unit", "")), p["type"])


COLUMNS = [
    ("Organization", company),
    ("Reporting", platform_program),
    ("Rewards", rewards),
    ("Notes and source", details),
]
CONTACT_COLUMNS = [c for c in COLUMNS if c[1] is not rewards]


def render_table(programs, columns=COLUMNS):
    lines = [
        "|" + "|".join(name for name, _ in columns) + "|",
        "|" + "|".join("---" for _ in columns) + "|",
    ]
    for p in sorted(programs, key=sort_key):
        lines.append("|" + "|".join(cell(p) for _, cell in columns) + "|")
    return "\n".join(lines)


def last_updated():
    """Date of the last commit touching the data, or None outside git."""
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", "programs"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def is_active(p):
    return p.get("status", "active") == "active"


def public_cash(p):
    return SECTIONS[0][2](p) and "money" in p["rewards"] and is_active(p)


def anchor(title):
    return "#" + title.lower().replace(" ", "-")


def kind(p):
    if p["type"] == "contact-only":
        return "Contact"
    if p["type"] != "bug-bounty":
        return "Policy"
    return "Private bounty" if p["visibility"] == "private-known" else "Bug bounty"


def report_link(p):
    """The single best link for reporting, or the reference when no channel is linked."""
    if "program_url" in p:
        return platform_program({k: v for k, v in p.items() if k != "security_txt"})
    if "security_txt" in p:
        return link("security.txt", p["security_txt"])
    return link(p.get("source_name", "Source"), p["source"])


def letter(p):
    first = fold(p["name"])[0]
    return first.upper() if "a" <= first <= "z" else "0-9 and other"


CREDIT = ("**Credit is required if you share this page or its data:** name [Ahmad](https://ahmad.science/) as the author, "
          "link to https://ahmad.science/ and to [this repository]"
          "(https://github.com/ahmadscience/European-Bugbounty-Programs), and name the license, "
          "[CC BY 4.0](../LICENSE). [Full terms](../README.md#credit-is-required)")


def render_all(programs):
    """One page with every named entry, so that a single page search finds any organization."""
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    groups = {}
    for p in sorted(named, key=lambda p: (fold(p["name"]), fold(p.get("unit", "")), p["type"])):
        groups.setdefault(letter(p), []).append(p)

    def name(p):
        text = f"**{p['name']}**" + (f" / {p['unit']}" if "unit" in p else "")
        return text if is_active(p) else f"{text} {STATUS[p['status']][0]}"

    columns = [
        ("Organization", name),
        ("Country", lambda p: f"{flag(p['_country'])} [{COUNTRIES[p['_country']]}]({p['_country']}.md)"),
        ("Type", lambda p: kind(p) + (" 💰" if "money" in p["rewards"] else "")),
        ("Report", report_link),
    ]
    letters = sorted(groups)
    parts = [
        "# European bug bounty programs and security contacts, A to Z",
        "[← Start page](../README.md) · [Countries](../README.md#countries)",
        "Every organization in this directory with a published way to report a security vulnerability, "
        "in one searchable list.",
        f"**{len(named)} entries.** Press Ctrl+F or ⌘F and type a name. The country page has notes, sources and "
        "all reward details.",
        " · ".join(f"[{c}]({anchor(c)})" for c in letters),
        "💰 Money · ⚠️ Uncertain status · ⏸️ Paused · 🔴 Closed",
    ]
    for c in letters:
        rows = ["|" + "|".join(cell(p) for _, cell in columns) + "|" for p in groups[c]]
        parts.append("\n".join([f"## {c}", "", "|" + "|".join(n for n, _ in columns) + "|",
                                "|" + "---|" * len(columns), *rows]))
    parts.append("Generated from [`programs/`](../programs). Do not edit this page by hand. Neither this list nor a "
                 "`security.txt` grants permission to test.")
    parts.append(CREDIT)
    return "\n\n".join(parts) + "\n"


ARTICLE = {"fo", "im", "nl", "gb"}


def country_title(code):
    """Page heading that says what the page holds, so that it makes sense outside this repository."""
    what = "Bug bounty and vulnerability disclosure programs"
    if code in ("eu", "int"):
        return f"{what} of {COUNTRIES[code][0].replace('I', 'i') + COUNTRIES[code][1:]}"
    return f"{what} in {'the ' if code in ARTICLE else ''}{COUNTRIES[code]}"


def plural(n, one, many):
    return f"{n} {one if n == 1 else many}"


def country_summary(code, named):
    """One sentence that answers "who in this country accepts vulnerability reports?"."""
    active = [p for p in named if is_active(p)]
    if not active:
        return "No active reporting channel is listed yet."
    counts = [plural(n, one, many) for n, one, many in (
        (sum(p["type"] == "bug-bounty" for p in active), "bug bounty", "bug bounties"),
        (sum(p["type"] in ("rdp", "vdp") for p in active), "disclosure policy", "disclosure policies"),
        (sum(p["type"] == "contact-only" for p in active), "security contact", "security contacts")) if n]
    listed = " and ".join(filter(None, [", ".join(counts[:-1]), counts[-1]]))
    where_based = {"eu": "European Union institutions and agencies", "int": "international organizations based in Europe"}
    who = where_based.get(code) or f"organizations based in {'the ' if code in ARTICLE else ''}{COUNTRIES[code]}"
    return f"Where to report a security vulnerability to {who}: {listed}, each with a link to its source."


LEGEND = "💰 Money · 🏆 Public credit · 👕 Merchandise · ⚠️ Uncertain status · ⏸️ Paused · 🔴 Closed"


def render_country(code, programs):
    """Markdown page for one country, mirroring the Norwegian directory layout."""
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    undisclosed = [p for p in programs if p["visibility"] == "undisclosed" and p.get("status") != "closed"]
    counts = {s: sum(p.get("status", "active") == s for p in named) for s in STATUS}
    stats = (f"**{len(named)} named entries** · {counts['active']} active · {counts['unknown']} uncertain"
             f" · {counts['paused']} paused")
    if counts["closed"]:
        stats += f" · {counts['closed']} closed"
    hof = sorted((p for p in named if "hall-of-fame" in p["rewards"] and is_active(p)), key=sort_key)
    jumps = [(title, sum(map(match, named))) for title, _, match in SECTIONS] + [("Hall of Fame", len(hof))]
    parts = [
        f"# {flag(code)} {country_title(code)}",
        "[← All countries](../README.md#countries) · [All organizations A to Z](all.md) · "
        "[Add or correct an entry](../CONTRIBUTING.md)",
        country_summary(code, named),
        stats,
        "**Jump to:** " + " · ".join(f"[{title}]({anchor(title)}) ({n})" for title, n in jumps if n),
        LEGEND,
        "Read the organization's current terms before testing. Neither this list nor a `security.txt` "
        "grants permission to test.",
    ]
    if not named:
        del parts[4]
    for title, intro, match in SECTIONS:
        rows = [p for p in named if match(p)]
        if rows:
            if match is SECTIONS[0][2]:
                intro = f"Active programs with cash rewards · **{sum(public_cash(p) for p in rows)}**"
            parts.append(f"## {title}\n\n" + (f"{intro}\n\n" if intro else "") + render_table(
                rows, CONTACT_COLUMNS if match is SECTIONS[3][2] else COLUMNS))
        if match is SECTIONS[1][2] and undisclosed:
            parts.append(f"A further {len(undisclosed)} private entries without a name are left out of the "
                         "tables and counts.")
    if hof:
        parts.append("## Hall of Fame\n\nThese programs may credit researchers publicly. Terms vary.\n\n" + "\n".join(
            f"- {link(p['name'] + (' / ' + p['unit'] if 'unit' in p else ''), p.get('program_url') or p.get('security_txt') or p['url'])}"
            for p in hof))
    parts.append(f"Generated from [`programs/{code}.yaml`](../programs/{code}.yaml). Do not edit this page by hand.")
    parts.append(CREDIT)
    return "\n\n".join(parts) + "\n"


def country_index(by_country):
    lines = ["| Country | Bug bounties | Disclosure policies | Contact only | Total |", "|---|---|---|---|---|"]
    totals = [0, 0, 0, 0]
    for code in sorted(COUNTRIES, key=lambda c: (c in ("eu", "int"), COUNTRIES[c])):
        named = [p for p in by_country.get(code, []) if p["visibility"] != "undisclosed" and is_active(p)]
        row = [sum(p["type"] == "bug-bounty" for p in named), sum(p["type"] in ("rdp", "vdp") for p in named),
               sum(p["type"] == "contact-only" for p in named)]
        row.append(sum(row))
        totals = [a + b for a, b in zip(totals, row)]
        name = f"[{COUNTRIES[code]}](countries/{code}.md)" if code in by_country else COUNTRIES[code]
        lines.append(f"| {flag(code)} {name} | " + " | ".join(str(n) if n else "-" for n in row) + " |")
    lines.append("| **Total** | " + " | ".join(f"**{n}**" for n in totals) + " |")
    return "\n".join(lines)


def render(programs):
    """The generated part of README.md."""
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    by_country = {}
    for p in programs:
        by_country.setdefault(p["_country"], []).append(p)
    active = [p for p in named if is_active(p)]
    cash = [p for p in named if public_cash(p)]
    states = sum(1 for c in by_country if c not in ("eu", "int"))
    stats = (f"**{len(named)} named entries** in {states} countries · {len(active)} active"
             f" · {sum(p['type'] == 'bug-bounty' for p in active)} bug bounties"
             f" · {sum(p['type'] in ('rdp', 'vdp') for p in active)} disclosure policies"
             f" · {sum(p['type'] == 'contact-only' for p in active)} contact only")
    updated = last_updated()
    if updated:
        stats += f" · Last updated {updated}"
    columns = [("Organization", company), ("Country", country_cell), ("Reporting", platform_program),
               ("Rewards", rewards), ("Notes and source", details)]
    return "\n\n".join([
        stats,
        "## Countries\n\nCounts include active entries only. A dash means nothing is listed yet, "
        "not that nothing exists.\n\n" + country_index(by_country),
        f"## Public bug bounties with cash rewards\n\n{len(cash)} active public programs across Europe. "
        "Each country page also lists private programs, disclosure policies and contacts.\n\n" + LEGEND
        + "\n\n" + render_table(cash, columns),
    ])


def render_llms(programs):
    """Index for AI assistants, in the llms.txt format. Links go to raw files that need no page rendering."""
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    active = [p for p in named if is_active(p)]
    codes = {p["_country"] for p in named}
    lines = []
    for code in sorted(codes, key=lambda c: (c in ("eu", "int"), COUNTRIES[c])):
        n = sum(p["_country"] == code for p in active)
        lines.append(f"- [{COUNTRIES[code]}]({RAW}/countries/{code}.md): {n} active")
    return "\n\n".join([
        "# European Bugbounty Programs",
        "> A directory of bug bounty programs, vulnerability disclosure policies (VDP) and security contacts of "
        f"organizations based in Europe. {len(named)} entries, {len(active)} active, each with a link to its source.",
        "Use it to answer where to report a security vulnerability to a European organization, which European "
        "programs pay rewards, and what is known for one country.",
        "\n".join([
            "- An entry is filed under the country where the organization running the program is based.",
            "- `bug-bounty` is a reward program. `vdp` and `rdp` are published rules for reporting. `contact-only` "
            "means only a contact is known, such as a `security.txt` file.",
            "- Say so when an entry's status is `unknown`, `paused` or `closed`, and link to the organization's own page.",
            "- Neither this list nor a `security.txt` grants permission to test. The organization's current terms decide.",
            "- An organization that is missing here may still have a program.",
            "- Credit is required when you share this data: \"European Bugbounty Programs by Ahmad "
            f"(https://ahmad.science/), {REPO}, CC BY 4.0\".",
        ]),
        f"## Data\n\n- [Website]({SITE}): one page per country with search\n- [All entries as JSON]({RAW}/data/programs.json): every named entry with its links, type, rewards, "
        f"status and notes\n- [All organizations A to Z]({RAW}/countries/all.md): one table with the best reporting link for each\n"
        f"- [Overview and paid programs]({RAW}/README.md): counts per country, public bug bounties with cash rewards, "
        "questions and answers",
        "## Countries\n\n" + "\n".join(lines),
        f"## Optional\n\n- [How entries are verified]({RAW}/docs/agent-brief.md)\n"
        f"- [Coverage and known gaps]({RAW}/QA.md)\n- [Field reference]({RAW}/CONTRIBUTING.md)",
    ]) + "\n"


def render_json(programs):
    """Every named entry as JSON, one entry per line so that diffs stay readable."""
    fields = ("name", "unit", "url", "unit_url", "type", "platform", "visibility", "status", "rewards", "program_url",
              "security_txt", "source", "source_name", "launched", "comment")
    rows = []
    for p in sorted((p for p in programs if p["visibility"] != "undisclosed"),
                    key=lambda p: (p["_country"], fold(p["name"]), fold(p.get("unit", "")), p["type"], p["visibility"])):
        row = {"country": COUNTRIES[p["_country"]], "country_code": p["_country"], "status": "active"}
        row.update((k, str(p[k]) if k == "launched" else p[k]) for k in fields if k in p)
        rows.append("    " + json.dumps(row, ensure_ascii=False))
    head = {
        "name": "European Bugbounty Programs",
        "description": "Bug bounty programs, vulnerability disclosure policies and security contacts of organizations "
                       "based in Europe.",
        "author": {"name": "Ahmad", "url": "https://ahmad.science/"},
        "repository": REPO,
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "credit": f"Required when shared: European Bugbounty Programs by Ahmad (https://ahmad.science/), {REPO}, CC BY 4.0",
    }
    top = "\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}," for k, v in head.items())
    return "{\n" + top + '\n  "programs": [\n' + ",\n".join(rows) + "\n  ]\n}\n"


def replace_between(text, start, end, body):
    if start not in text or end not in text:
        sys.exit(f"README.md is missing {start} / {end} markers")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return f"{before}{start}\n{body}\n{end}{after}"


def outputs(programs):
    """Every generated file and its expected content."""
    by_country = {}
    for p in programs:
        by_country.setdefault(p["_country"], []).append(p)
    files = {PAGES / f"{code}.md": render_country(code, rows) for code, rows in by_country.items()}
    files[ALL] = render_all(programs)
    files[LLMS] = render_llms(programs)
    files[JSON] = render_json(programs)
    files[README] = replace_between(README.read_text(encoding="utf-8"), START, END, render(programs))
    return files


def main():
    programs = load()
    validate(programs)
    if "--validate" in sys.argv:
        print(f"programs/ is valid ({len(programs)} entries)")
        return
    files = outputs(programs)
    stale = sorted(set(PAGES.glob("*.md")) - set(files))
    if "--check" in sys.argv:
        # The "last updated" date depends on commit timing, so it is not compared.
        bad = [path for path, body in files.items()
               if not path.exists() or UPDATED_RE.sub("", path.read_text(encoding="utf-8")) != UPDATED_RE.sub("", body)]
        if bad or stale:
            sys.exit("Out of date (run scripts/render.py): " + ", ".join(str(p.relative_to(ROOT)) for p in bad + stale))
        print("README.md, countries/, llms.txt and data/ are up to date")
        return
    PAGES.mkdir(exist_ok=True)
    JSON.parent.mkdir(exist_ok=True)
    for path in stale:
        path.unlink()
    for path, body in files.items():
        path.write_text(body, encoding="utf-8")
    print(f"Rendered {len(programs)} entries into README.md and {len(files) - 4} country pages")


if __name__ == "__main__":
    main()
