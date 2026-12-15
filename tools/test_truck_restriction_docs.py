from pathlib import Path
import unittest


class TruckRestrictionDocsTest(unittest.TestCase):
    def test_construction_overlap_depends_on_restriction_and_district(self):
        page = Path(__file__).resolve().parents[1] / "gateway-api/map-data.md"
        section = page.read_text(encoding="utf-8").split("## Truck Restrictions", 1)[1]
        text = " ".join(section.split())
        self.assertNotIn("also appears under Construction", text)
        self.assertIn("Size limits are not listed under [Construction]", text)
        self.assertIn("Permit closures can also appear there", text)
        self.assertIn("construction feed excludes District 1 by default", text)
