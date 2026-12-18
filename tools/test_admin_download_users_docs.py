from pathlib import Path
import unittest


class AdminDownloadUsersDocsTest(unittest.TestCase):
    def test_country_default_requires_an_address(self):
        page = Path(__file__).resolve().parents[1] / "gateway-api/admin/admin-download-users.md"
        section = page.read_text(encoding="utf-8").split("### Address Country", 1)[1]
        text = " ".join(section.split("## Examples", 1)[0].split())
        self.assertNotIn("Responses always carry it", text)
        self.assertIn("A user without an address has no `address.country`", text)
        self.assertIn("Omitting `address` leaves the stored address unchanged", text)
        self.assertIn("a missing or blank `country` defaults to `US`", text)
