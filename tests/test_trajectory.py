"""Check the rendered contribution chart against the data in both themes."""
import json
import unittest
from collections import defaultdict
from unittest.mock import patch
from xml.etree import ElementTree as ET

from scripts import update_neofetch as sync


class TrajectoryTests(unittest.TestCase):
    def check_chart(self, root, yearly):
        chart = root.find("./{*}g[@id='years']")
        self.assertIsNotNone(chart)
        bars = chart.findall("{*}rect")
        labels = chart.findall("{*}text")
        self.assertEqual(len(bars), len(yearly))
        self.assertEqual(len(labels), 2 * len(yearly))
        peak = max(yearly.values()) or 1
        for i, year in enumerate(sorted(yearly)):
            bar = bars[i]
            count, caption = labels[2 * i:2 * i + 2]
            height = float(bar.get("height"))
            self.assertAlmostEqual(height, 64 * yearly[year] / peak, places=3)
            self.assertAlmostEqual(float(bar.get("y")) + height, 160)
            self.assertAlmostEqual(float(count.get("y")), float(bar.get("y")) - 8)
            self.assertEqual(count.text, f"{yearly[year]:,}")
            self.assertEqual(caption.text, year + (" YTD" if year == max(yearly) else ""))
            self.assertEqual(count.get("x"), caption.get("x"))
            self.assertAlmostEqual(float(count.get("x")),
                                   float(bar.get("x")) + float(bar.get("width")) / 2,
                                   delta=0.002)

    def test_published_charts_match_snapshot(self):
        yearly = json.loads(sync.SNAPSHOT_PATH.read_text())["contributions_by_year"]
        for path in sync.TRAJECTORY_PATHS:
            with self.subTest(theme=path.name):
                self.check_chart(ET.parse(path).getroot(), yearly)

    def test_year_rollover_rescales_all_bars_without_duplicates(self):
        yearly = {"2027": 100, "2026": 200, "2025": 400, "2024": 0,
                  "2023": 10, "2022": 1, "2021": 5}
        for path in sync.TRAJECTORY_PATHS:
            with self.subTest(theme=path.name):
                root = ET.parse(path).getroot()
                for values in (yearly, yearly, {"2021": 0, "2022": 0}):
                    sync.update_trajectory(root, values, light=path.stem.endswith("-light"))
                    self.check_chart(root, values)

    def test_banner_and_chart_use_same_new_year(self):
        yearly = {"2026": 400, "2027": 12}
        stats = defaultdict(str, year=2027, yearly_contributions=yearly)
        with patch.object(ET.ElementTree, "write", autospec=True) as write:
            sync.update_svgs(stats=stats)
        rendered = {call.args[1]: call.args[0].getroot() for call in write.call_args_list}
        for path in sync.SVG_PATHS:
            self.assertEqual(rendered[path].find(".//*[@id='ytd_label']").text, "2027 YTD")
        for path in sync.TRAJECTORY_PATHS:
            self.check_chart(rendered[path], yearly)
