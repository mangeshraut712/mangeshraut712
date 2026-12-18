"""Guard the public profile against drift between themes and refreshes."""

from datetime import date
import json
import re
import unittest
from xml.etree import ElementTree as ET

from scripts.sync_oss import ROOT, merge_chart, update_banner


class PresentationTests(unittest.TestCase):
    def test_chart_uses_ist_and_keeps_empty_months(self):
        rows = [{"merged_at": "2025-12-31T19:00:00Z"}]
        for dark in (True, False):
            root = ET.fromstring(merge_chart(rows, date(2026, 2, 1), dark))
            labels = [node.text for node in root.findall(".//{*}text")]
            self.assertEqual(labels[-6:], ["0", "Dec", "1", "Jan", "0", "Feb"])
            self.assertEqual(len(labels), 14)

    def test_published_banner_matches_ledger(self):
        data = json.loads((ROOT / "data/oss-scoreboard.json").read_text())
        repos = {row["repo"] for row in data["merge_evidence"]}
        for theme in ("dark", "light"):
            root = ET.parse(ROOT / f"banner-{theme}.svg").getroot()
            summary = root.find(".//*[@id='oss_summary']").text
            self.assertEqual(
                summary,
                f"{len(repos):,} repos with merges · "
                f"{len(data['target_open_prs']):,} open PRs",
            )
            before = ET.tostring(root)
            update_banner(root, data)
            self.assertEqual(ET.tostring(root), before)

    def test_banner_refresh_keeps_progress_in_readme_only(self):
        for theme in ("light", "dark"):
            root = ET.parse(ROOT / f"banner-{theme}.svg").getroot()
            data = dict(company_total=201, goal=200,
                        merge_evidence=[{"repo": "org/repo"}], target_open_prs=["target/pr"])
            update_banner(root, data)
            self.assertEqual(root.find(".//*[@id='oss_summary']").text,
                             "1 repos with merges · 1 open PRs")
            for key in ("oss_goal", "oss_progress", "ytd_label", "ytd_data", "ytd_data_light"):
                self.assertIsNone(root.find(f".//*[@id='{key}']"))

    def test_readme_theme_pairs_have_the_same_text(self):
        readme = (ROOT / "README.md").read_text()
        for name in ("banner", "metrics", "sequence", "forge", "reviews", "scaling"):
            with self.subTest(name=name):
                labels = []
                for theme in ("dark", "light"):
                    filename = f"{name}-{theme}.svg"
                    self.assertIn(filename, readme)
                    root = ET.parse(ROOT / filename).getroot()
                    labels.append(["".join(node.itertext()) for node in root.findall(".//{*}text")])
                self.assertTrue(labels[0])
                self.assertEqual(*labels)

    def test_navigation_and_contact_rows(self):
        readme = (ROOT / "README.md").read_text()
        headings = re.findall(r"^#{2,4} (.+)$", readme, re.M)
        anchors = [heading.lower().replace(" ", "-") for heading in headings]
        links = re.findall(r'href="#([^"]+)"', readme)
        self.assertTrue(links)
        for target in links:
            self.assertEqual(anchors.count(target), 1, target)
        self.assertNotIn("https://img.shields.io/badge/", readme)
        self.assertIn("[Email](mailto:mbr63drexel@gmail.com)", readme)
        self.assertIn("<summary>Support my open-source work</summary>", readme)
        for duplicate in ("https://www.linkedin.com/", "https://www.instagram.com/", "https://x.com/"):
            self.assertNotIn(duplicate, readme)
        self.assertEqual(readme.count("<details>"), readme.count("</details>"))

    def test_contribution_showcase_excludes_external_merges_and_duplicate_tables(self):
        text = (ROOT / "README.md").read_text()
        data = json.loads((ROOT / "data/oss-scoreboard.json").read_text())
        target_urls = {r["url"] for r in data["merge_evidence"]}
        for row in data["external_merge_evidence"]:
            if row["url"] not in target_urls:
                self.assertNotIn(row["url"], text)
        self.assertNotIn("<!-- owners:start -->", text)
        self.assertNotIn("| Recent merge |", text)
        self.assertNotIn("Target merge goal:", text)
        self.assertEqual(text.count("| Merged PRs per group |"), 1)

    def test_profile_has_one_entry_per_contact_and_project(self):
        text = (ROOT / "README.md").read_text()
        links = re.findall(r'(?:href="|\]\()([^")]+)', text)
        unique = [url.split("#")[0] for url in links if url.startswith("mailto:")
                  or url.startswith("https://mangeshraut712.github.io/")
                  or re.fullmatch(r"https://github.com/mangeshraut712/[^/#]+(?:#.*)?", url)]
        self.assertEqual(len(unique), len(set(unique)))

    def test_profile_layout_and_target_aliases(self):
        text = (ROOT / "README.md").read_text()
        self.assertLess(text.index("banner-light.svg"), text.index("## Featured projects"))
        headings = re.findall(r"^## (.+)$", text, re.M)
        self.assertEqual(len(headings), len(set(headings)))
        for theme in ("dark", "light"):
            self.assertNotIn(f"projects-{theme}.svg", text)
        for name in ("Gravity-SaaS-Agent", "document-scanner-cv", "ai-rubiks-cube", "Hindai"):
            image = f"docs/homepages/{name}.jpg"
            self.assertTrue((ROOT / image).is_file(), image)
            self.assertEqual(text.count(image), 1)
            destination = f"https://mangeshraut712.github.io/{name}/"
            self.assertRegex(text, r"\[!\[[^\]\n]+\]" + re.escape(f"({image})]({destination})"))
        groups = json.loads((ROOT / "data/oss-scoreboard.json").read_text())["organizations"]
        mapping = {g["owner"].lower(): g["company"] for g in groups}
        self.assertEqual(mapping["google-deepmind"], "Google")
        self.assertEqual(mapping["webosose"], "LG")

    def test_chart_geometry_matches_published_values(self):
        for theme in ("light", "dark"):
            def card(name):
                return ET.parse(ROOT / f"{name}-{theme}.svg").getroot()

            metrics = card("metrics")
            for group in metrics.findall("./{*}g"):
                values = [float(t.text) for t in group.findall("./{*}text")
                          if re.fullmatch(r"\d+\.\d+", t.text or "")]
                widths = [float(r.get("width")) for r in group.findall("./{*}rect")]
                self.assertEqual(len(values), 2)
                for value, total, bar in zip(values, widths[::2], widths[1::2]):
                    self.assertAlmostEqual(bar, total * value, delta=0.001)
            self.assertEqual(len(card("scaling").findall(".//{*}circle")), 72 + 9)
            tiles = card("reviews").findall(".//{*}rect[@height='26']")
            self.assertEqual(len(tiles), 20 + 21)
            self.assertIn("200 messages", "".join(card("sequence").itertext()))
