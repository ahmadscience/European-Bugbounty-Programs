import json
import subprocess
import unittest
from pathlib import Path

import yaml

from scripts import render


class DirectoryTests(unittest.TestCase):
    entry = dict(name="Example", url="https://example.org", platform="none",
                 visibility="public", type="bug-bounty", rewards=["money", "hall-of-fame"],
                 program_url="https://example.org/report", _country="de")

    def test_country_page_counts_exclude_inactive_entries(self):
        rows = [self.entry, dict(self.entry, name="Uncertain", status="unknown", program_url="https://a.org"),
                dict(self.entry, name="Paused", status="paused", program_url="https://b.org"),
                dict(self.entry, name="Former", status="closed", program_url="https://c.org")]
        page = render.render_country("de", rows)
        self.assertIn("# 🇩🇪 Bug bounty and vulnerability disclosure programs in Germany", page)
        self.assertIn("**4 named entries** · 1 active · 1 uncertain · 1 paused · 1 closed", page)
        self.assertIn("Active programs with cash rewards · **1**", page)
        self.assertIn("- [Example](https://example.org/report)", page)
        self.assertNotIn("- [Former]", page)

    def test_readme_lists_only_active_public_cash_bounties(self):
        rows = [self.entry, dict(self.entry, name="Paid privately", visibility="private-known",
                                 source="https://example.org/blog", program_url="https://d.org"),
                dict(self.entry, name="No cash", rewards=["swag"], program_url="https://e.org"),
                dict(self.entry, name="Closed", status="closed", program_url="https://f.org", _country="fr")]
        body = render.render(rows)
        self.assertIn("1 active public programs", body)
        self.assertIn("in 2 countries", body)
        table = body.split("## Public bug bounties with cash rewards")[1]
        self.assertIn("[Example]", table)
        for name in ("Paid privately", "No cash", "Closed"):
            self.assertNotIn(f"[{name}]", table)

    def test_all_page_lists_every_named_entry_with_a_reporting_link(self):
        rows = [self.entry, dict(self.entry, name="Šiaulių bankas", type="contact-only", rewards=[], _country="lt",
                                 security_txt="https://s.lt/security.txt", status="unknown"),
                dict(platform="none", visibility="undisclosed", type="bug-bounty", rewards=[], _country="de")]
        del rows[1]["program_url"]
        page = render.render_all(rows)
        self.assertIn("**2 entries.**", page)
        self.assertIn("|**Example**|🇩🇪 [Germany](de.md)|Bug bounty 💰|[Policy](https://example.org/report)|", page)
        self.assertIn("## S\n", page)
        self.assertIn("|**Šiaulių bankas** ⚠️|🇱🇹 [Lithuania](lt.md)|Contact|[security.txt](https://s.lt/security.txt)|", page)

    def test_country_page_jump_links_and_active_first(self):
        rows = [dict(self.entry, name="Aaa", status="closed", program_url="https://a.org"), self.entry]
        page = render.render_country("de", rows)
        self.assertIn("[Public bug bounties](#public-bug-bounties) (2)", page)
        self.assertNotIn("(#contact-only)", page)
        self.assertLess(page.index("|[Example]"), page.index("|~~[Aaa]"))

    def test_country_index_covers_every_country(self):
        index = render.country_index({"de": [self.entry]})
        for code, name in render.COUNTRIES.items():
            self.assertIn(name, index)
        self.assertIn("[Germany](countries/de.md) | 1 | - | - | 1 |", index)
        self.assertNotIn("](countries/fr.md)", index)

    def test_anonymous_entries_never_render_as_named(self):
        row = dict(platform="none", visibility="undisclosed", type="bug-bounty", rewards=["hall-of-fame"],
                   _country="de")
        render.validate([row])
        page = render.render_country("de", [row])
        self.assertIn("**0 named entries**", page)
        self.assertIn("A further 1 private entries", page)
        self.assertNotIn("Hall of Fame\n", page)
        for extra in (dict(type="rdp"), dict(comment="Name"), dict(url="https://example.org")):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                render.validate([dict(row, **extra)])

    def test_table_preserves_references_and_notes(self):
        row = dict(self.entry, comment="English note", launched="<= 2020",
                   security_txt="https://example.org/security.txt", source="https://example.org/news")
        table = render.render_table([row])
        self.assertTrue(all(line.count("|") == 5 for line in table.splitlines()))
        self.assertIn("English note", table)
        self.assertIn("Launched no later than 2020", table)
        self.assertIn("Launched Mar 2024", render.details(dict(row, launched="2024-03")))
        for field in ("url", "program_url", "security_txt", "source"):
            self.assertIn(f"({row[field]})", table)

    def test_same_link_appears_only_once_in_reporting_and_notes(self):
        row = dict(self.entry, source=self.entry["program_url"], comment="Note")
        table = render.render_table([row])
        self.assertEqual(table.count(row["program_url"]), 1)

    def test_invalid_fields(self):
        for extra in (dict(launched="2026-00"), dict(launched="2026-13"), dict(stauts="unknown"),
                      dict(rewards=["money", "money"]), dict(source_name="Missing"), dict(platform="h1"),
                      dict(_country="xx"), dict(url="http://example.org"), dict(comment="a | b")):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                render.validate([dict(self.entry, **extra)])

    def test_money_requires_bug_bounty(self):
        with self.assertRaises(SystemExit):
            render.validate([dict(self.entry, type="vdp")])

    def test_duplicates_across_countries(self):
        with self.assertRaisesRegex(SystemExit, "same program_url"):
            render.validate([self.entry, dict(self.entry, name="Other", _country="fr",
                                              program_url="https://www.example.org/report/")])

    def test_unspecified_bounty_does_not_imply_cash(self):
        row = dict(self.entry, rewards=[])
        render.validate([row])
        self.assertIn("Unspecified", render.rewards(row))
        self.assertIn("0 active public programs", render.render([row]))

    def test_missing_reference(self):
        row = self.entry.copy()
        del row["program_url"]
        with self.assertRaises(SystemExit):
            render.validate([row])

    def test_duplicate_yaml_field(self):
        with self.assertRaisesRegex(SystemExit, "duplicate field"):
            yaml.load("- status: unknown\n  status: active", Loader=render.ProgramLoader)

    def test_contact_only_has_no_implied_program(self):
        self.assertEqual(render.platform_program({"type": "contact-only", "platform": "none"}), "-")

    def test_credit_travels_with_data_and_pages(self):
        root = Path(render.__file__).resolve().parent.parent
        for path in (root / "programs").glob("*.yaml"):
            self.assertIn("https://ahmad.science/", path.read_text(encoding="utf-8")[:400], path.name)
        for page in (render.render_all([]), render.render_country("no", [])):
            self.assertIn("https://ahmad.science/", page)

    def test_country_summary_and_titles(self):
        rows = [self.entry, dict(self.entry, type="vdp"), dict(self.entry, type="rdp"), dict(self.entry, status="closed")]
        self.assertIn("organizations based in the Netherlands: 1 bug bounty and 2 disclosure policies, each",
                      render.country_summary("nl", rows))
        self.assertIn("No active", render.country_summary("nl", rows[3:]))
        self.assertTrue(render.country_title("eu").endswith("programs of European Union institutions"))

    def test_machine_readable_files(self):
        rows = [self.entry, dict(platform="none", visibility="undisclosed", type="bug-bounty", rewards=[], _country="de")]
        data = json.loads(render.render_json(rows))
        self.assertEqual([p["name"] for p in data["programs"]], ["Example"])
        self.assertEqual(data["programs"][0]["status"], "active")
        self.assertEqual(data["author"]["url"], "https://ahmad.science/")
        index = render.render_llms(rows)
        self.assertTrue(index.startswith("# European Bugbounty Programs\n\n> "))
        self.assertIn("/countries/de.md): 1 active", index)
        self.assertIn("https://ahmad.science/", index)

    def test_no_long_dashes(self):
        """Checks the data and every published text file, including generated pages."""
        with self.assertRaises(SystemExit):
            render.validate([dict(self.entry, comment="One \u2014 two.")])
        root = Path(render.__file__).resolve().parent.parent
        names = subprocess.run(["git", "ls-files", "*.md", "*.yaml", "*.txt", "*.cff", "NOTICE"], cwd=root,
                               capture_output=True, text=True, check=True).stdout.split("\n")
        for name in filter(None, names):
            self.assertNotRegex((root / name).read_text(encoding="utf-8"), "[\u2013\u2014]", name)

    def test_flags(self):
        self.assertEqual(render.flag("gb"), "🇬🇧")
        self.assertEqual(render.flag("eu"), "🇪🇺")
        self.assertEqual(render.flag("int"), "🌐")


if __name__ == "__main__":
    unittest.main()
