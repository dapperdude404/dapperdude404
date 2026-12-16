import unittest
import xml.etree.ElementTree as ET
from datetime import date, datetime
import re
from pathlib import Path

from spotlight import CAMPAIGNS, campaign_for, render, EPOCH, SPOTLIGHT_PATH


class DailySpotlightTests(unittest.TestCase):
    def test_seven_distinct_campaigns_are_deterministic(self):
        self.assertEqual(len(CAMPAIGNS), 7)
        first = campaign_for(EPOCH)
        self.assertEqual(first, campaign_for(date(2026, 1, 8)))
        self.assertEqual(len({campaign_for(date(2026, 1, 1 + offset)) for offset in range(7)}), 7)

    def test_date_is_included_and_xml_is_well_formed(self):
        output = render(date(2026, 12, 17))
        root = ET.fromstring(output)
        self.assertEqual(root.attrib['viewBox'], '0 0 1200 170')
        self.assertIn('17 DEC 2026', output)
        self.assertIn('BUILD REAL AI.', output)
        self.assertNotIn('<script', output)
        self.assertNotIn('href="http', output)

    def test_asset_matches_the_date_it_declares(self):
        actual = SPOTLIGHT_PATH.read_text(encoding='utf-8')
        found = re.search(r'Daily studio spotlight for (\d{2} [A-Z]{3} \d{4})', actual)
        self.assertIsNotNone(found)
        reported_day = datetime.strptime(found.group(1), '%d %b %Y').date()
        self.assertEqual(actual, render(reported_day))

    def test_only_curated_editorial_copy(self):
        for campaign in CAMPAIGNS:
            self.assertEqual(len(campaign), 4)
            for value in campaign:
                self.assertTrue(value.strip())
                self.assertNotIn('\n', value)
                self.assertLess(len(value), 110)


if __name__ == '__main__':
    unittest.main()
