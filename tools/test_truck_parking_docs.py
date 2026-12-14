from pathlib import Path
import re
import unittest


class TruckParkingDocsTest(unittest.TestCase):
    def test_road_distance_does_not_depend_on_pending_merge(self):
        # Gateway #603 has merged. Deployment can still vary by server.
        page = Path(__file__).resolve().parents[1] / "gateway-api/truck-parking-reports.md"
        section = page.read_text(encoding="utf-8").split("### Road distance mode", 1)[1]
        guidance = re.sub(r"\s+", " ", section.split("### ", 1)[0].replace(">", " "))
        self.assertNotRegex(
            guidance,
            r"(?i)(?:when|until) (?:that pull request|gateway #603|#603) (?:is )?merge[ds]",
            "Gateway #603 has merged. Describe support by deployed version.",
        )
