import unittest
import xml.etree.ElementTree as ET
from datetime import date
from profile_pulse import FOCI, PROJECTS, render, select

class StudioPulseTests(unittest.TestCase):
    def test_deterministic_and_valid_svg(self):
        day = date(2026, 12, 17)
        self.assertEqual(render(day), render(day))
        root = ET.fromstring(render(day))
        self.assertTrue(root.tag.endswith("svg"))
        self.assertIn("2026-12-17", render(day))
    def test_rotation(self):
        topics = {select(date.fromordinal(739000 + x))[0] for x in range(len(FOCI))}
        self.assertEqual(len(topics), len(FOCI))
        self.assertGreater(len(PROJECTS), 3)
    def test_no_fake_promises(self):
        svg = render(date(2026, 12, 17))
        self.assertIn("Editorial rotation", svg)
        self.assertNotIn("revenue", svg.lower())
        self.assertNotIn("clients served", svg.lower())

if __name__ == "__main__":
    unittest.main()
