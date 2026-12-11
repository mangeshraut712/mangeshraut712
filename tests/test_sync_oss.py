import json
import unittest
from datetime import date
from unittest.mock import Mock

from scripts.sync_oss import ROOT, collect, reconcile, render


def pr(key, owner="new-org", visibility="PUBLIC"):
    repo = owner + "/example"
    return dict(databaseId=key, number=key, title="new | fix <example>", merged=True,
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
        records, _ = self.collect(page([pr(1, "mangeshraut712"), pr(2, "Roojool")], 4, "next"),
                                  page([pr(3, visibility="PRIVATE"), pr(4)], 4))
        self.assertEqual(list(records), [4])

    def test_incomplete_or_repeated_pages_fail_closed(self):
        for pages in [[page([pr(1)], 2)], [page([pr(1), pr(1)], 2)],
                      [page([pr(1)], 2, "next"), page([pr(2)], 3)]]:
            with self.assertRaises(ValueError):
                self.collect(*pages)
        with self.assertRaises(ValueError):
            reconcile(self.data, {}, {}, date.today())

    def test_new_company_and_owner_then_replay(self):
        data = self.data
        records = {row["id"]: row for row in data["external_merge_evidence"]}
        types = {o["owner"]: o["type"] for o in data["external_owner_evidence"]}
        added, owners = self.collect(page([pr(1), pr(2, "google-gemini")], 2))
        records.update(added)
        types.update(owners)
        old = data["company_total"], data["total"], data["organization_owned_merged_total"]
        stats = {"public_repos": 11, "owned_non_fork": 7, "ytd": {"year": 2099}}
        text = (ROOT / "README.md").read_text()
        day = date(2099, 1, 1)
        reconcile(data, records, types, day)
        updated = render(text, data, stats, day)
        self.assertEqual(data["company_total"], old[0] + 1)
        self.assertEqual(data["total"], old[1] + 2)
        self.assertEqual(data["organization_owned_merged_total"], old[2] + 2)
        self.assertIn("| `new-org` | 1 | External Org |", updated)
        self.assertIn("[4 forks]", updated)
        self.assertIn("| 2099-01 | 2 |", updated)
        self.assertIn("new &#124; fix &#60;example&#62;", updated)
        reconcile(data, records, types, day)
        self.assertEqual(render(updated, data, stats, day), updated)
