import json
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from scripts import build_site, render


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids, self.meta, self.title, self.h1 = [], [], {}, "", 0
        self._in = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self._in = tag
        self.h1 += tag == "h1"
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "meta" and "name" in d:
            self.meta[d["name"]] = d["content"]
        if tag == "link" and d.get("rel") == "canonical":
            self.meta["canonical"] = d["href"]
        for key in ("href", "src"):
            if key in d:
                self.links.append(d[key])

    def handle_data(self, data):
        if self._in == "title" and not self.title:
            self.title = data


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.out = Path(cls.tmp.name).resolve()
        cls.programs = render.load()
        build_site.build(cls.programs, cls.out)
        cls.pages = {f: Page(f.read_text(encoding="utf-8")) for f in cls.out.rglob("*.html")}

    def test_every_internal_link_and_anchor_resolves(self):
        for file, page in self.pages.items():
            for href in page.links:
                href = href.replace(build_site.BASE, "./", 1) if file.name == "404.html" else href
                if href.startswith("https://"):
                    continue
                path, _, anchor = href.partition("#")
                target = (file.parent / path).resolve() if path else file
                if target.is_dir():
                    target /= "index.html"
                self.assertTrue(target.is_file(), f"{file}: {href}")
                if anchor:
                    self.assertIn(anchor, self.pages[target].ids, f"{file}: {href}")

    def test_pages_have_unique_titles_descriptions_and_ids(self):
        indexed = [p for f, p in self.pages.items() if f.name != "404.html"]
        for values in ([p.title for p in indexed], [p.meta["description"] for p in indexed]):
            self.assertEqual(len(values), len(set(values)))
        for file, page in self.pages.items():
            self.assertEqual(page.h1, 1, file)
            self.assertEqual(len(page.ids), len(set(page.ids)), file)

    def test_sitemap_lists_each_canonical_page(self):
        urls = re.findall(r"<loc>(.*?)</loc>", (self.out / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertEqual(sorted(urls), sorted(p.meta["canonical"] for f, p in self.pages.items() if f.name != "404.html"))

    def test_search_covers_every_named_entry_and_points_at_it(self):
        data = json.loads((self.out / "search.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["entries"]), sum(p["visibility"] != "undisclosed" for p in self.programs))
        for name, _, code, _, _, _, anchor in data["entries"]:
            self.assertIn(anchor, self.pages[self.out / data["paths"][code] / "index.html"].ids, name)

    def test_published_text_has_no_long_dashes_and_keeps_the_credit(self):
        for file in self.pages:
            text = file.read_text(encoding="utf-8")
            self.assertNotRegex(text, "[\u2013\u2014]", file)
            self.assertIn(f'href="{build_site.AUTHOR}" rel="author"', text)

    def test_structured_data_is_valid_and_cannot_close_the_script(self):
        for file in self.pages:
            for block in re.findall(r'ld\+json">(.*?)</script>', file.read_text(encoding="utf-8"), re.S):
                self.assertEqual(json.loads(block)["@context"], "https://schema.org")
        self.assertNotIn("</script><b>", build_site.ld({"x": "</script><b>"}))

    def test_entry_text_is_escaped(self):
        row = dict(name='A & "B"', url="https://a.org/?x=1&y=2", platform="none", visibility="public", type="rdp",
                   rewards=[], program_url="https://a.org/p", comment="Tom & Co", _country="de", _index=0)
        html = build_site.entry(row)
        self.assertIn("A &amp; &quot;B&quot;", html)
        self.assertIn("x=1&amp;y=2", html)
        self.assertIn("Tom &amp; Co", html)


if __name__ == "__main__":
    unittest.main()
