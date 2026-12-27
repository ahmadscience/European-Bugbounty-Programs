import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import discover  # noqa: E402


class ProgramKeyTest(unittest.TestCase):
    def test_url_variants_match(self):
        a = discover.program_key("https://www.intigriti.com/programs/visma/VismaResponsibleDisclosure/detail")
        b = discover.program_key("https://app.intigriti.com/researcher/programs/visma/vismaresponsibledisclosure")
        self.assertEqual(a, b)
        self.assertEqual(discover.program_key("https://bugcrowd.com/engagements/k15t"),
                         discover.program_key("https://bugcrowd.com/k15t"))

    def test_other_sites_have_no_key(self):
        self.assertIsNone(discover.program_key("https://example.com/security"))
        self.assertIsNone(discover.program_key("https://hackerone.com/"))


class PlatformLeadsTest(unittest.TestCase):
    def test_company_on_a_com_domain_is_reported(self):
        rosters = {"hackerone": [{"name": "Nextcloud", "url": "https://hackerone.com/nextcloud",
                                  "targets": {"in_scope": [{"asset_identifier": "apps.nextcloud.com"}]}}]}

        def fake_get(url, timeout=120):
            if url == discover.INTIGRITI_API:
                return b"[]"
            if url.startswith("https://api.yeswehack.com"):
                return json.dumps({"items": [], "pagination": {"nb_pages": 1}}).encode()
            return json.dumps(next((v for k, v in rosters.items() if k in url), [])).encode()

        with mock.patch.object(discover, "get", fake_get):
            leads = discover.platform_leads({"de"})
        self.assertEqual([("?", "Nextcloud")], [(l[0], l[2]) for l in leads])


if __name__ == "__main__":
    unittest.main()
