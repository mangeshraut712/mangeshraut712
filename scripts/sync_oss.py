"""Refresh the public merge inventory and the profile sections derived from it."""
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
IST = timezone(timedelta(hours=5, minutes=30))

# The user connection can page past the 1,000-result search limit.
QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    pullRequests(states: [MERGED, OPEN], first: 100, after: $cursor, orderBy: {field: CREATED_AT, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        databaseId number url title state merged mergedAt author { login }
        repository { nameWithOwner visibility owner { __typename } }
        mergeCommit { oid }
      }
    }
  }
}
"""


class InventoryChangedError(ValueError):
    """The live connection changed while it was being paginated."""


def collect_stable(gql, login, search_url, attempts=3):
    for attempt in range(attempts):
        try:
            return collect(gql, login, search_url)
        except InventoryChangedError:
            if attempt == attempts - 1:
                raise
    raise ValueError("At least one inventory attempt is required")


def collect(gql, login, search_url):
    scope = parse_qs(urlparse(search_url).query)["q"][0]
    excluded = {login.lower(), *re.findall(r"-(?:user|org):([\w-]+)", scope.lower())}
    seen, cursors = set(), set()
    expected = cursor = None
    records, types, opened = {}, {}, set()
    while True:
        page = gql(QUERY, {"login": login, "cursor": cursor})["user"]["pullRequests"]
        if expected is None:
            expected = page["totalCount"]
        if page["totalCount"] != expected:
            raise InventoryChangedError("PR inventory changed during pagination")
        for pr in page["nodes"]:
            key = pr["databaseId"]
            if not key or key in seen:
                raise ValueError("Missing or repeated pull request ID")
            seen.add(key)
            repo = pr["repository"]
            name = repo["nameWithOwner"]
            owner = name.split("/")[0]
            if repo["visibility"] != "PUBLIC" or owner.lower() == login.lower():
                continue
            if (pr["author"]["login"].lower() != login.lower()
                    or pr["url"] != f"https://github.com/{name}/pull/{pr['number']}"):
                raise ValueError("Unexpected public PR author or URL")
            if pr["state"] == "OPEN":
                opened.add(pr["url"])
                continue
            if owner.lower() in excluded:
                continue
            if (pr["state"] != "MERGED" or not pr["merged"]
                    or not pr["mergedAt"] or not pr["mergeCommit"]):
                raise ValueError("Incomplete public merge evidence")
            types[owner] = repo["owner"]["__typename"]
            records[key] = dict(repo=name, owner=owner, number=pr["number"], url=pr["url"],
                                author=login, merged=True, merged_at=pr["mergedAt"],
                                title=pr["title"], id=key, merge_commit=pr["mergeCommit"]["oid"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
        if not cursor or cursor in cursors:
            raise ValueError("Invalid merge inventory cursor")
        cursors.add(cursor)
    if len(seen) != expected:
        raise ValueError("Incomplete PR inventory")
    return records, types, opened


def reconcile(data, records, types, today, opened):
    if any(r["url"] in opened for r in records.values()):
        raise ValueError("A pull request cannot be both open and merged")
    old = {r["id"]: r for r in data["external_merge_evidence"]}
    if old.keys() - records.keys():
        raise ValueError("Previously verified PRs missing. Review the inventory before publishing.")
    # Preserve the target list even when an owner has no merges yet.
    targets = {g["owner"].lower(): g for g in data["organizations"]}
    if len(targets) != len(data["organizations"]):
        raise ValueError("Duplicate target owner")
    for name in types:
        if name.lower() in targets:
            targets[name.lower()]["owner"] = name
    companies = {group["owner"]: group["company"] for group in targets.values()}
    grouped = defaultdict(list)
    # Retain existing ordering so that a new merge adds a small, reviewable diff.
    external = []
    for key in [*old, *sorted(records.keys() - old.keys())]:
        row = {**old.get(key, {}), **records[key]}
        owner = row["owner"]
        if owner in companies and (key not in old or "company" in old[key]):
            row["company"] = companies[owner]
        grouped[owner].append(row)
        external.append(row)
    for group in data["organizations"]:
        urls = [r["url"] for r in grouped.get(group["owner"], [])]
        if set(urls) != set(group["prs"]):
            group["prs"] = urls
        group["count"] = len(group["prs"])
    previous = {r["id"]: r for r in data["merge_evidence"]}
    eligible = {r["id"] for r in external if r["owner"] in companies}
    company_rows = []
    keys = [k for k in previous if k in eligible] + sorted(eligible.difference(previous))
    for key in keys:
        row = {**previous.get(key, {}), **records[key]}
        row["company"] = companies[row["owner"]]
        company_rows.append(row)
    merged_groups = {r["company"] for r in company_rows}
    watched = {name for name, g in targets.items() if g["company"] not in merged_groups}
    data["public_open_total"] = len(opened)
    data["target_open_prs"] = sorted(
        url for url in opened if urlparse(url).path.split("/")[1].lower() in targets
    )
    data["first_merge_open_prs"] = sorted(
        url for url in opened if urlparse(url).path.split("/")[1].lower() in watched
    )
    owners = [dict(owner=name, type=types[name], repository=items[0]["repo"], count=len(items))
              for name, items in sorted(grouped.items(), key=lambda pair: pair[0].lower())]
    data.update(checked_on=today.isoformat(), total=len(external), external_merged_total=len(external),
                source="GitHub public pull requests by mangeshraut712, reconciled by author, base repository and PR. Merge evidence includes timestamps and commits.",
                external_merge_evidence=external, external_owner_evidence=owners,
                organization_owned_merged_total=sum(o["count"] for o in owners if o["type"] == "Organization"),
                merge_evidence=company_rows, company_total=len(company_rows))


def replace_block(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError(f"Missing or ambiguous README section: {name}")
    return text.split(start)[0] + start + "\n" + body + "\n" + end + text.split(end)[1]


def target_table(data):
    """Link each target to its latest verified merge, grouping ties together."""
    by_company = defaultdict(list)
    for pr in data["merge_evidence"]:
        by_company[pr["company"]].append(pr)
    by_count = defaultdict(list)
    for company, rows in sorted(by_company.items()):
        latest = max(rows, key=lambda r: (r["merged_at"], r["id"]))
        by_count[len(rows)].append(f"[{company}]({latest['url']})")
    lines = ["| Merged PRs per group | Target organizations · latest merge |", "| ---: | :--- |"]
    for count, links in sorted(by_count.items(), reverse=True):
        lines.append(f"| {count} | {' · '.join(links)} |")
    return "\n".join(lines)


def watchlist(data):
    targets = defaultdict(list)
    for group in data["organizations"]:
        targets[group["company"]].append(group)
    pending = {name: groups for name, groups in targets.items() if not any(g["count"] for g in groups)}
    opened = defaultdict(list)
    for url in data["first_merge_open_prs"]:
        opened[urlparse(url).path.split("/")[1].lower()].append(url)
    lines = ["#### First-merge watchlist", "",
             f"**{len(data['first_merge_open_prs'])} open PRs** across groups awaiting their first merge. "
             "Select a count to see the live list.", "",
             "| Target group | Merged PRs | Open PRs | Selected open PRs |",
             "| :--- | ---: | ---: | :--- |"]
    if not pending:
        return "#### First-merge watchlist\n\nEvery target group has a verified merge."

    def count(groups):
        return sum(len(opened[g["owner"].lower()]) for g in groups)

    for name, groups in sorted(pending.items(), key=lambda pair: (-count(pair[1]), pair[0])):
        owners = [g["owner"] for g in groups]
        query = "is:pr is:open is:public author:mangeshraut712 " + " ".join(f"org:{o}" for o in owners)
        search = "https://github.com/search?" + urlencode({"q": query, "type": "pullrequests"})
        examples = []
        for g in groups:
            urls = opened[g["owner"].lower()]
            if urls:
                url = g["featured_pr"] if g.get("featured_pr") in urls else urls[0]
                _, owner, repo, _, number = urlparse(url).path.split("/")
                examples.append(f"[{repo} #{number}]({url})")
        evidence = " · ".join(examples) or f"Tracking [{owners[0]}](https://github.com/{owners[0]})"
        lines.append(f"| **{name}** | 0 | [{count(groups)}]({search}) | {evidence} |")
    return "\n".join(lines)


def update_banner(root, data):
    """Use the same verified ledger as the README, including above-goal totals."""
    target, goal = data["company_total"], data["goal"]
    repos = len({pr["repo"] for pr in data["merge_evidence"]})
    root.find(".//*[@id='oss_summary']").text = (
        f"{target:,} merged PRs · {repos:,} repos · {len(data['target_open_prs']):,} open PRs"
    )
    root.find(".//*[@id='oss_goal']").text = f"{target:,} / {goal:,}  ·  {target / goal:.1%}"
    bar = root.find(".//*[@id='oss_progress']")
    bar.set("width", f"{265 * min(target / goal, 1):.2f}")


def monthly_counts(rows):
    return Counter(datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00"))
                   .astimezone(IST).strftime("%Y-%m") for r in rows)


def merge_chart(rows, today, dark):
    """Six calendar months including empty months and the partial current month."""
    counts = monthly_counts(rows)
    bg, edge, ink, blue, green = (
        ("#0d1117", "#30363d", "#e6edf3", "#58a6ff", "#56d364") if dark else
        ("#ffffff", "#d0d7de", "#1f2328", "#0969da", "#157f3b"))
    first = today.replace(day=1)
    dates = [first]
    for _ in range(5):
        dates.insert(0, (dates[0] - timedelta(days=1)).replace(day=1))
    values = [counts[d.strftime("%Y-%m")] for d in dates]
    peak = max(values) or 1
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 226" width="820" height="226">',
        '<title>Target pull requests merged by month</title>',
        f'<rect x="1" y="1" width="818" height="224" rx="16" fill="{bg}" stroke="{edge}"/>',
        f'<g font-family="system-ui,sans-serif" font-size="17" fill="{ink}">',
        '<text x="28" y="35" font-weight="700">Target PRs merged per month</text>',
        f'<text x="792" y="35" text-anchor="end" fill="{green}">Through {today:%d %b %Y} IST</text>',
        f'<path d="M32 174H788 M32 124H788 M32 74H788" stroke="{edge}" fill="none"/>',
        '<g text-anchor="middle">']
    for i, (month, count) in enumerate(zip(dates, values)):
        x = 95 + 126 * i
        h = round(100 * count / peak, 2)
        color = green if month == first else blue
        lines.extend([
            f'<rect x="{x-34}" y="{174-h}" width="68" height="{h}" rx="2" fill="{color}"/>',
            f'<text x="{x}" y="{165-h}" font-weight="700">{count}</text>',
            f'<text x="{x}" y="204">{month:%b}</text>'])
    return "\n".join(lines + ["</g></g></svg>", ""])


def render(text, data, today):
    rows = data["merge_evidence"]
    summary = (f"PRs have landed in **{len({r['company'] for r in rows})} of "
               f"{len({g['company'] for g in data['organizations']})} target groups**. "
               f"Each organization links to its latest merge as of {today:%d %B %Y} (IST).")
    snapshot = json.loads((ROOT / "data/github-snapshot.json").read_text())
    yearly = snapshot["ytd"]
    merged, goal = data["company_total"], data["goal"]
    contributions = yearly["contributions"]
    summary += (
        "\n\n| Progress | Achieved | Goal | Remaining |\n"
        "| :--- | ---: | ---: | ---: |\n"
        f"| Target organizations · merged PRs | {merged:,} | {goal:,} | {max(0, goal - merged):,} |\n"
        f"| {yearly['year']} GitHub contributions | {contributions:,} | 13,000 | {max(0, 13000 - contributions):,} |\n\n"
        f"GitHub contributions are calendar activity, not merged PRs. "
        f"[Contribution snapshot](data/github-snapshot.json) ({snapshot['synced_at'][:10]} UTC) · "
        "[Merge evidence](data/oss-scoreboard.json)."
    )
    text = replace_block(text, "merges", summary)
    text = replace_block(text, "targets", target_table(data))
    return replace_block(text, "watchlist", watchlist(data))


def goal_chart(merged, goal, yearly, year, dark):
    bg, edge, ink, blue = ("#0d1117", "#30363d", "#e6edf3", "#58A9FF") if dark else ("#ffffff", "#d0d7de", "#1D1D1F", "#0066CC")
    rows = []
    for y, label, done, total in ((34, "Target organizations · merged PRs", merged, goal), (126, f"{year} GitHub contributions", yearly, 13000)):
        rows.append(f'<text x="24" y="{y}" font-size="19" font-weight="700">{label}</text>')
        rows.append(f'<text x="796" y="{y}" text-anchor="end" fill="{blue}">{done/total:.1%}</text>')
        rows.append(f'<rect x="24" y="{y+16}" width="772" height="8" rx="4" fill="{edge}"/>')
        rows.append(f'<rect x="24" y="{y+16}" width="{772*min(done/total,1):.2f}" height="8" rx="4" fill="{blue}"/>')
        rows.append(f'<text x="24" y="{y+52}" font-size="17">Achieved · {done:,} / {total:,}</text>')
        rows.append(f'<text x="796" y="{y+52}" font-size="17" text-anchor="end">Remaining · {max(0,total-done):,}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="820" height="200" viewBox="0 0 820 200" font-family="system-ui,sans-serif" fill="{ink}"><title>Merge and contribution goals</title><rect x="1" y="1" width="818" height="198" rx="16" fill="{bg}" stroke="{edge}"/>' + "".join(rows) + "</svg>"

def main():
    from update_neofetch import SVG_PATHS, USER, gql
    scoreboard = ROOT / "data/oss-scoreboard.json"
    readme = ROOT / "README.md"
    data = json.loads(scoreboard.read_text())
    records, types, opened = collect_stable(gql, USER, data["search_url"])
    today = datetime.now(IST).date()
    reconcile(data, records, types, today, opened)
    updated = render(readme.read_text(), data, today)
    scoreboard.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    for theme in ("light", "dark"):
        (ROOT / f"merges-{theme}.svg").write_text(
            merge_chart(data["merge_evidence"], today, theme == "dark"))
    readme.write_text(updated)
    for path in SVG_PATHS:
        tree = ET.parse(path)
        update_banner(tree.getroot(), data)
        tree.write(path, encoding="utf-8", xml_declaration=True)
    print(f"Verified {len(records)} upstream merges across {len(types)} owners")


if __name__ == "__main__":
    main()
