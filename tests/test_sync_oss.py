import json
import unittest
from datetime import date
from unittest.mock import Mock

from scripts.sync_oss import ROOT, collect, collect_stable, InventoryChangedError, reconcile, render


def pr(key, owner="new-org", visibility="PUBLIC"):
    repo = owner + "/example"
    return dict(databaseId=key, number=key, title="new | fix <example>", state="MERGED", merged=True,
                mergedAt="2098-12-31T18:30:00Z", author={"login": "mangeshraut712"},
                url=f"https://github.com/{repo}/pull/{key}", mergeCommit={"oid": "a" * 40},
                repository=dict(nameWithOwner=repo, visibility=visibility,
                                owner={"__typename": "Organization"}))


def page(nodes, total, cursor=None):
    info = dict(hasNextPage=bool(cursor), endCursor=cursor)
    return {"user": {"pullRequests": dict(nodes=nodes, totalCount=total, pageInfo=info)}}


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/oss-scoreboard.json").read_text())

    def collect(self, *pages):
        return collect(Mock(side_effect=pages), "mangeshraut712", self.data["search_url"])

    def test_pagination_and_scope(self):
        records, _, opened = self.collect(page([pr(1, "mangeshraut712"), pr(2, "Roojool")], 4, "next"),
                                  page([pr(3, visibility="PRIVATE"), pr(4)], 4))
        self.assertEqual(list(records), [4])
        self.assertFalse(opened)

    def test_incomplete_or_repeated_pages_fail_closed(self):
        for pages in [[page([pr(1)], 2)], [page([pr(1), pr(1)], 2)],
                      [page([pr(1)], 2, "next"), page([pr(2)], 3)]]:
            with self.assertRaises(ValueError):
                self.collect(*pages)
        with self.assertRaises(ValueError):
            reconcile(self.data, {}, {}, date.today(), set())

    def test_missing_verified_prs_identify_exact_records_without_mutation(self):
        data = {"external_merge_evidence": [
            {"id": 3, "url": "https://github.com/example/project/pull/3"},
            {"id": 2, "url": "https://github.com/example/project/pull/2"},
            {"id": 1, "url": "https://github.com/example/project/pull/1"},
        ]}
        original = json.dumps(data)
        records = {2: data["external_merge_evidence"][1]}
        with self.assertRaisesRegex(ValueError, "Previously verified PRs missing") as caught:
            reconcile(data, records, {}, date.today(), set())
        message = str(caught.exception)
        self.assertIn("1: https://github.com/example/project/pull/1", message)
        self.assertIn("3: https://github.com/example/project/pull/3", message)
        self.assertNotIn("https://github.com/example/project/pull/2", message)
        self.assertEqual(json.dumps(data), original)

    def test_concurrent_inventory_change_restarts_from_first_page(self):
        api = Mock(side_effect=[page([pr(1)], 2, "next"), page([pr(2)], 3),
                                page([pr(1), pr(2), pr(3)], 3)])
        records, _, _ = collect_stable(api, "mangeshraut712", self.data["search_url"])
        self.assertEqual(set(records), {1, 2, 3})
        self.assertIsNone(api.call_args_list[2].args[1]["cursor"])

    def test_retries_are_bounded_and_other_integrity_errors_are_not_retried(self):
        api = Mock(side_effect=[page([pr(1)], 2, "next"), page([pr(2)], 3)] * 3)
        with self.assertRaises(InventoryChangedError):
            collect_stable(api, "mangeshraut712", self.data["search_url"])
        self.assertEqual(api.call_count, 6)
        api = Mock(return_value=page([pr(1), pr(1)], 2))
        with self.assertRaisesRegex(ValueError, "repeated"):
            collect_stable(api, "mangeshraut712", self.data["search_url"])
        self.assertEqual(api.call_count, 1)

    def test_new_company_and_owner_then_replay(self):
        data = self.data
        records = {row["id"]: row for row in data["external_merge_evidence"]}
        types = {o["owner"]: o["type"] for o in data["external_owner_evidence"]}
        added, owners, opened = self.collect(page([pr(1), pr(2, "google-gemini")], 2))
        target_open = "https://github.com/google-gemini/example/pull/101"
        opened = {target_open, "https://github.com/new-org/example/pull/100"}
        records.update(added)
        types.update(owners)
        old = data["company_total"], data["total"], data["organization_owned_merged_total"]
        text = (ROOT / "README.md").read_text()
        day = date(2099, 1, 1)
        reconcile(data, records, types, day, opened)
        updated = render(text, data, day)
        self.assertEqual(data["company_total"], old[0] + 1)
        self.assertEqual(data["total"], old[1] + 2)
        self.assertEqual(data["organization_owned_merged_total"], old[2] + 2)
        self.assertEqual(data["public_open_total"], 2)
        self.assertEqual(data["target_open_prs"], [target_open])
        self.assertIn("01 January 2099", updated)
        self.assertIn(f"[{old[1] + 2:,} verified upstream merges](data/oss-scoreboard.json)", updated)
        target_row = f"| Target organizations · merged PRs | {old[0] + 1:,} | {data['goal']:,} |"
        self.assertEqual(updated.count(target_row), 1)
        self.assertNotIn(f"**{old[0] + 1:,}** of those merges", updated)
        self.assertNotIn("new-org/example", updated)
        self.assertNotIn("| 2099-01 | 1 |", updated)
        self.assertIn("https://github.com/google-gemini/example/pull/2", updated)
        reconcile(data, records, types, day, opened)
        self.assertEqual(render(updated, data, day), updated)

    def test_open_prs_are_public_external_and_separate_from_merges(self):
        def opened(key, owner, visibility="PUBLIC"):
            return dict(pr(key, owner, visibility), state="OPEN", merged=False,
                        mergedAt=None, mergeCommit=None)

        public = opened(1, "example")
        pages = [page([public, opened(2, "example", "PRIVATE")], 4, "next"),
                 page([opened(3, "mangeshraut712"), pr(4)], 4)]
        records, types, links = self.collect(*pages)
        self.assertEqual(links, {public["url"]})
        self.assertEqual(list(records), [4])
        self.assertEqual(types, {"new-org": "Organization"})
        with self.assertRaisesRegex(ValueError, "both open and merged"):
            reconcile(self.data, records, types, date.today(), {records[4]["url"]})

    def test_first_merge_promotes_entire_group_and_preserves_other_owners(self):
        data = self.data
        records = {row["id"]: row for row in data["external_merge_evidence"]}
        types = {o["owner"]: o["type"] for o in data["external_owner_evidence"]}
        text = (ROOT / "README.md").read_text()
        day = date(2099, 1, 1)
        base = data["company_total"]
        for owner in ("Example-One", "Example-Two"):
            data["organizations"].append(dict(owner=owner, company="Example", count=0, prs=[]))
        links = {pr(1, "example-one")["url"], pr(2, "Example-Two")["url"]}
        reconcile(data, records, types, day, links)
        zero = render(text, data, day)
        self.assertIn("| **Example** | [2 open]", zero)
        self.assertIn("example-one/example/pull/1", zero)
        for i, owner in enumerate(("Example-Two", "example-one"), 1):
            added, owners, _ = self.collect(page([pr(3+i, owner)], 1))
            records.update(added)
            types.update(owners)
            reconcile(data, records, types, day, links)
            text = render(zero, data, day)
            self.assertNotIn("| **Example** | 0 |", text)
            self.assertEqual(text.count("[Example]("), 1)
            self.assertIn(f"| {i} |", next(
                line for line in text.splitlines() if "[Example](" in line))
            self.assertEqual(data["company_total"], base + i)
            self.assertFalse(data["first_merge_open_prs"])
            self.assertEqual(render(text, data, day), text)
            zero = text
        self.assertEqual(set(data["target_open_prs"]), links)

    def test_progress_uses_public_calendar_evidence(self):
        public = json.loads((ROOT / "data/github-public-calendar.json").read_text())
        text = (ROOT / "README.md").read_text()
        updated = render(text, self.data, date.fromisoformat(self.data["checked_on"]))
        self.assertIn(
            f"| {public['year']} GitHub contributions | {public['contributions']:,} | 13,000 |",
            updated,
        )
        self.assertIn(f"[GitHub contribution calendar]({public['source']})", updated)
        self.assertIn(f"({public['checked_at'][:10]} UTC)", updated)

    def test_refresh_keeps_the_watchlist_inside_collapsed_contributions(self):
        text = render((ROOT / "README.md").read_text(), self.data,
                      date.fromisoformat(self.data["checked_on"]))
        section = text.split("## Open-source contributions", 1)[1].split("\n## ", 1)[0]

        def depth(marker):
            before, _ = section.split(marker)
            return before.count("<details>") - before.count("</details>")

        self.assertEqual(depth("<!-- merges:start -->"), 1)
        self.assertEqual(depth("<!-- targets:start -->"), 1)
        self.assertEqual(depth("<!-- watchlist:start -->"), 2)
        self.assertEqual(section.count("First-merge watchlist"), 1)
        self.assertEqual(depth("<!-- watchlist:end -->"), 2)
        self.assertEqual(section.count("<details>"), section.count("</details>"))

    def test_generated_tables_match_evidence_and_survive_refresh(self):
        data = self.data
        text = (ROOT / "README.md").read_text()
        day = date.fromisoformat(data["checked_on"])
        refreshed = render(text, data, day)
        self.assertEqual(refreshed, text)
        for removed in (
            "<!-- progress:", "<!-- inventory:", "Monthly counts and cumulative totals",
            "GitHub activity", "trajectory-", "Contribution-calendar total (YTD)",
            "Contribution breakdown and data sources", "Counting method and merge evidence",
            "More tools and applications", "docs/projects.md", "rss.xml",
            "Dependencies by project", "stack-dark.svg", "stack-light.svg",
        ):
            self.assertNotIn(removed, refreshed)
        with self.assertRaisesRegex(ValueError, "watchlist"):
            render(text.replace("<!-- watchlist:start -->", ""), data, day)
