"""Keep the dated OSS evidence, README counts and featured cases consistent."""

from collections import Counter
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OssScoreboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/oss-scoreboard.json").read_text())
        cls.readme = (ROOT / "README.md").read_text()

    def test_all_records_are_unique_authored_merges(self):
        records = self.data["merge_evidence"]
        self.assertEqual(len(records), self.data["company_total"])
        self.assertEqual(len(self.data["external_merge_evidence"]), self.data["total"])
        self.assertEqual(len({record["id"] for record in records}), len(records))
        self.assertEqual(len({record["url"] for record in records}), len(records))
        for record in records:
            self.assertEqual(record["author"], "mangeshraut712")
            self.assertIs(record["merged"], True)
            self.assertRegex(record["merged_at"], r"^\d{4}-\d{2}-\d{2}T.+Z$")
            self.assertEqual(
                record["url"],
                f'https://github.com/{record["repo"]}/pull/{record["number"]}',
            )

    def test_owner_counts_and_urls_match_merge_evidence(self):
        records = self.data["merge_evidence"]
        owners = [group["owner"] for group in self.data["organizations"]]
        self.assertEqual(len(owners), len(set(owners)))
        self.assertEqual(
            {g["owner"] for g in self.data["organizations"] if g["count"]},
            {record["owner"] for record in records},
        )
        self.assertEqual(sum(group["count"] for group in self.data["organizations"]), self.data["company_total"])
        for group in self.data["organizations"]:
            expected = {record["url"] for record in records if record["owner"] == group["owner"]}
            self.assertEqual(set(group["prs"]), expected)
            self.assertEqual(group["count"], len(group["prs"]))
            self.assertEqual(group["count"], len(expected))
            self.assertTrue(all(record["company"] == group["company"] for record in records if record["owner"] == group["owner"]))

    def test_external_owner_totals_match_merge_evidence(self):
        records = self.data["external_merge_evidence"]
        owners = self.data["external_owner_evidence"]
        expected = Counter(record["owner"] for record in records)
        self.assertEqual(len({record["url"] for record in records}), len(records))
        self.assertEqual(len(owners), len({owner["owner"] for owner in owners}))
        self.assertEqual({owner["owner"]: owner["count"] for owner in owners}, dict(expected))
        self.assertEqual(
            self.data["organization_owned_merged_total"],
            sum(owner["count"] for owner in owners if owner["type"] == "Organization"),
        )

    def test_readme_company_table_matches_snapshot(self):
        sections = re.findall(
            r"^#### By company group[^\n]*\n(.*?)(?=^#{1,4} |\Z)",
            self.readme,
            re.MULTILINE | re.DOTALL,
        )
        self.assertEqual(len(sections), 1, "Expected one company scoreboard section")
        tables = re.findall(
            r"^\| Organization / Company \| GitHub Owner \| Merged \| Scope \| Repositories & Focus \|[ \t]*\n"
            r"\|(?:[ \t]*:?-+:?[ \t]*\|){5}[ \t]*\n"
            r"((?:^\|[^\n]*\|[ \t]*(?:\n|$))+)",
            sections[0],
            re.MULTILINE,
        )
        self.assertEqual(len(tables), 1, "Expected one contiguous company scoreboard table")
        matches = re.findall(
            r"^\| \[([^]]+)\]\([^)]+\) \| ([^|]+) \| (\d+) \| (Target Company|External Org|External OSS) \|",
            tables[0],
            re.MULTILINE,
        )
        target_dict = {m[0]: int(m[2]) for m in matches if m[3] == "Target Company"}
        expected = Counter(record["company"] for record in self.data["merge_evidence"])
        self.assertEqual(target_dict, dict(expected))
        self.assertEqual(sum(int(m[2]) for m in matches), self.data["external_merged_total"])

    def test_zero_merge_groups_and_open_links_match_their_owners(self):
        companies = {g["owner"].lower(): g["company"] for g in self.data["organizations"]}
        merged = Counter(r["company"] for r in self.data["merge_evidence"])
        pending = set(companies.values()) - set(merged)
        links = self.data["first_merge_open_prs"]
        self.assertEqual(len(links), len(set(links)))
        self.assertLessEqual(len(links), self.data["public_open_total"])
        self.assertTrue(set(links).isdisjoint(r["url"] for r in self.data["external_merge_evidence"]))
        totals = Counter(companies[url.split("/")[3].lower()] for url in links)
        self.assertTrue(set(totals) <= pending)
        section = self.readme.split("<!-- watchlist:start -->")[1].split("<!-- watchlist:end -->")[0]
        rows = re.findall(r"^\| \*\*(.+?)\*\* \| 0 \| \[(\d+)\].*? \| (.+) \|$", section, re.M)
        self.assertEqual(len(rows), len(pending))
        self.assertEqual({name for name, _, _ in rows}, pending)
        for name, count, examples in rows:
            self.assertEqual(int(count), totals[name])
            sample = re.findall(r"\((https://github.com/[^)]+/pull/\d+)\)", examples)
            self.assertEqual(bool(sample), bool(totals[name]))
            for url in sample:
                self.assertIn(url, links)
                self.assertEqual(companies[url.split("/")[3].lower()], name)

    def test_visible_targets_link_to_most_recent_merge(self):
        section = self.readme.split("<!-- targets:start -->")[1].split("<!-- targets:end -->")[0]
        expected = {}
        for row in self.data["merge_evidence"]:
            expected.setdefault(row["company"], []).append(row)
        visible = {}
        for count, cells in re.findall(r"^\| (\d+) \| (.*) \|$", section, re.M):
            for name, url in re.findall(r"\[([^]]+)\]\(([^)]+)\)", cells):
                self.assertNotIn(name, visible)
                visible[name] = int(count)
                latest = max(expected[name], key=lambda r: (r["merged_at"], r["id"]))
                self.assertEqual(url, latest["url"])
        self.assertEqual(visible, {name: len(rows) for name, rows in expected.items()})

    def test_readme_goal_matches_snapshot(self):
        total, target, goal = self.data["total"], self.data["company_total"], self.data["goal"]
        self.assertEqual(self.data["goal_scope"], "target_groups")
        self.assertIn(f"Target merge goal: {target} / {goal}", self.readme)
        self.assertIn(f"{100 * target / goal:.1f}%", self.readme)
        external_total = self.data["external_merged_total"]
        self.assertGreaterEqual(external_total, total)

    def test_five_cases_are_backed_by_merged_prs_and_tests(self):
        sections = re.findall(
            r"^<summary><b>Selected engineering impact</b></summary>[ \t]*\n(.*?)(?=^</details>)",
            self.readme,
            re.MULTILINE | re.DOTALL,
        )
        self.assertEqual(len(sections), 1, "Expected one selected engineering impact section")
        entries = re.split(r"^#### +[^\n]+$", sections[0], flags=re.MULTILINE)[1:]
        cases = self.data["selected_case_studies"]
        records = {record["url"]: record for record in self.data["merge_evidence"]}
        self.assertEqual(len(cases), 5)
        self.assertEqual(len(entries), len(cases))
        self.assertEqual(len({case["url"] for case in cases}), len(cases))

        for case in cases:
            with self.subTest(pr=case["url"]):
                url = case["url"]
                self.assertIn(url, records)
                self.assertTrue(records[url]["merged"])
                self.assertEqual(case["merge_commit"], records[url]["merge_commit"])
                self.assertRegex(case["merge_commit"], r"^[0-9a-f]{40}$")
                self.assertTrue(case["test_paths"])
                matches = [entry for entry in entries if f"]({url})" in entry]
                self.assertEqual(len(matches), 1)
                entry = matches[0]
                # One showcased merge per case; its immutable tests belong with it.
                self.assertEqual(
                    [item["url"] for item in cases if f"]({item['url']})" in entry],
                    [url],
                )
                for path in case["test_paths"]:
                    target = f"https://github.com/{records[url]['repo']}/blob/{case['merge_commit']}/{path}"
                    self.assertIn(f"]({target})", entry)


if __name__ == "__main__":
    unittest.main()
