"""Guard the public profile against drift between themes and refreshes."""

import json
import re
import unittest
from urllib.parse import parse_qs, urlparse
from xml.etree import ElementTree as ET

from scripts.sync_oss import ROOT, update_banner


class PresentationTests(unittest.TestCase):
    def test_published_banner_matches_ledger(self):
        data = json.loads((ROOT / "data/oss-scoreboard.json").read_text())
        repos = {row["repo"] for row in data["external_merge_evidence"]}
        for theme in ("dark", "light"):
            root = ET.parse(ROOT / f"banner-{theme}.svg").getroot()
            summary = root.find(".//*[@id='oss_summary']").text
            self.assertEqual(
                summary,
                f"{data['total']:,} merged PRs · {len(repos):,} repos · "
                f"{data['public_open_total']:,} open PRs",
            )
            before = ET.tostring(root)
            update_banner(root, data)
            self.assertEqual(ET.tostring(root), before)

    def test_progress_caps_the_bar_but_keeps_the_actual_count(self):
        root = ET.parse(ROOT / "banner-light.svg").getroot()
        for target, width in [(0, 0), (100, 132.5), (135, 178.88), (200, 265), (201, 265)]:
            # Wider-community merges must not advance the target-only goal.
            data = dict(total=1000 + target, company_total=target, goal=200, public_open_total=3,
                        external_merge_evidence=[{"repo": "org/repo"}])
            update_banner(root, data)
            self.assertEqual(float(root.find(".//*[@id='oss_progress']").get("width")), width)
            goal = root.find(".//*[@id='oss_goal']").text
            self.assertIn(f"{target} / 200", goal)
            self.assertIn(f"{target / 200:.1%}", goal)

    def test_readme_theme_pairs_have_the_same_text(self):
        readme = (ROOT / "README.md").read_text()
        for name in ("banner", "metrics", "projects", "stack", "trajectory"):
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
        self.assertEqual(readme.count("https://img.shields.io/badge/"), 10)
        self.assertEqual(readme.count("<details>"), readme.count("</details>"))

    def test_owner_rows_link_to_group_history(self):
        text = (ROOT / "README.md").read_text()
        owners = text.split("<!-- owners:start -->")[1].split("<!-- owners:end -->")[0]
        rows = [line for line in owners.splitlines() if line.startswith("| [")]
        self.assertTrue(rows)
        for row in rows:
            first, names, *_ = row.split(" | ")
            url = urlparse(first.split("](")[1].removesuffix(")"))
            self.assertEqual(url.path, "/search")
            query = parse_qs(url.query)["q"][0]
            self.assertIn("is:merged", query)
            self.assertIn("author:mangeshraut712", query)
            self.assertEqual(set(re.findall(r"(?:org|user):([\w-]+)", query)),
                             set(re.findall(r"`([^`]+)`", names)))

    def test_profile_has_one_entry_per_contact_and_project(self):
        text = (ROOT / "README.md").read_text()
        links = re.findall(r'(?:href="|\]\()([^")]+)', text)
        unique = [url.split("#")[0] for url in links if url.startswith("mailto:")
                  or url.startswith("https://mangeshraut712.github.io/")
                  or re.fullmatch(r"https://github.com/mangeshraut712/[^/#]+(?:#.*)?", url)]
        self.assertEqual(len(unique), len(set(unique)))
