"""Refresh the public merge inventory and the profile sections derived from it."""
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
IST = timezone(timedelta(hours=5, minutes=30))

# The user connection can page past the 1,000-result search limit.
QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    pullRequests(states: MERGED, first: 50, after: $cursor, orderBy: {field: CREATED_AT, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        databaseId number url title merged mergedAt author { login }
        repository { nameWithOwner visibility owner { __typename } }
        mergeCommit { oid }
      }
    }
  }
}
"""


def collect(gql, login, search_url):
    scope = parse_qs(urlparse(search_url).query)["q"][0]
    excluded = {login.lower(), *re.findall(r"-(?:user|org):([\w-]+)", scope.lower())}
    seen, cursors = set(), set()
    expected = cursor = None
    records, types = {}, {}
    while True:
        page = gql(QUERY, {"login": login, "cursor": cursor})["user"]["pullRequests"]
        if expected is None:
            expected = page["totalCount"]
        if page["totalCount"] != expected:
            raise ValueError("Merge inventory changed during pagination")
        for pr in page["nodes"]:
            key = pr["databaseId"]
            if not key or key in seen:
                raise ValueError("Missing or repeated pull request ID")
            seen.add(key)
            repo = pr["repository"]
            name = repo["nameWithOwner"]
            owner = name.split("/")[0]
            if repo["visibility"] != "PUBLIC" or owner.lower() in excluded:
                continue
            if (pr["author"]["login"].lower() != login.lower() or not pr["merged"]
                    or not pr["mergedAt"] or not pr["mergeCommit"]
                    or pr["url"] != f"https://github.com/{name}/pull/{pr['number']}"):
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
        raise ValueError("Incomplete merge inventory")
    return records, types


def reconcile(data, records, types, today):
    old = {r["id"]: r for r in data["external_merge_evidence"]}
    if old.keys() - records.keys():
        raise ValueError("Previously verified PRs missing. Review the inventory before publishing.")
    companies = {group["owner"]: group["company"] for group in data["organizations"]}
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
        urls = [r["url"] for r in grouped[group["owner"]]]
        if set(urls) != set(group["prs"]):
            group["prs"] = urls
        group["count"] = len(group["prs"])
    previous = {r["id"]: r for r in data["merge_evidence"]}
    eligible = {r["id"] for r in external if r["owner"] in companies}
    company_rows = []
    for key in [*previous, *sorted(eligible.difference(previous))]:
        row = {**previous.get(key, {}), **records[key]}
        row["company"] = companies[row["owner"]]
        company_rows.append(row)
    owners = [dict(owner=name, type=types[name], repository=items[0]["repo"], count=len(items))
              for name, items in sorted(grouped.items(), key=lambda pair: pair[0].lower())]
    data.update(checked_on=today.isoformat(), total=len(external), external_merged_total=len(external),
                source="GitHub GraphQL user.pullRequests, verified by PR ID, author, public base, merge time and commit.",
                external_merge_evidence=external, external_owner_evidence=owners,
                organization_owned_merged_total=sum(o["count"] for o in owners if o["type"] == "Organization"),
                merge_evidence=company_rows, company_total=len(company_rows))


def replace_block(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError(f"Missing or ambiguous README section: {name}")
    return text.split(start)[0] + start + "\n" + body + "\n" + end + text.split(end)[1]


def block(text, name):
    return text.partition(f"<!-- {name}:start -->")[2].partition(f"<!-- {name}:end -->")[0]


def recent_table(text, rows):
    # Retain hand-written explanations while the corresponding PR is in the top five.
    previous = {}
    for line in text.splitlines():
        match = re.match(r"^\| \[.*?\]\((https://github.com/[^)]+/pull/\d+)\) \| ", line)
        if match:
            previous[match[1]] = line
    lines = ["| Recent merge | What changed |", "| --- | --- |"]
    for row in sorted(rows, key=lambda r: (r["merged_at"], r["id"]), reverse=True)[:5]:
        url = row["url"]
        title = re.sub(r"[^\w .,!?-]", lambda m: f"&#{ord(m[0])};", " ".join(row["title"].split()))
        lines.append(previous.get(url, f"| [{row['repo']} #{row['number']}]({url}) | {title} |"))
    return "\n".join(lines)


def owner_table(text, data, repos):
    owners = {o["owner"]: o for o in data["external_owner_evidence"]}
    lines = ["| Organization / Company | GitHub Owner | Merged | Scope | Repositories & Focus |",
             "| :--- | :--- | ---: | :---: | :--- |"]
    for line in text.splitlines():
        if not line.startswith("| ["):
            continue
        cells = line.split(" | ")
        names = re.findall(r"`([^`]+)`", cells[1])
        if not names:
            raise ValueError("Missing GitHub owner in contribution table")
        cells[2] = str(sum(owners.pop(name)["count"] for name in names))
        lines.append(" | ".join(cells))
    for name, owner in owners.items():
        pr = next(r for r in data["external_merge_evidence"] if r["owner"] == name)
        scope = "External Org" if owner["type"] == "Organization" else "External OSS"
        lines.append(f"| [{name}]({pr['url']}) | `{name}` | {owner['count']} | {scope} | {pr['repo']} |")
    total, target = data["total"], data["company_total"]
    lines.append(f"| **Total** | **{len(data['external_owner_evidence'])} owners** | **{total}** | "
                 f"**{target} target · {total-target} other** | **{repos} repositories** |")
    return "\n".join(lines)


def render(text, data, stats, today):
    rows = data["external_merge_evidence"]
    total, goal = data["total"], data["goal"]
    repos = len({r["repo"] for r in rows})
    organizations = sum(o["type"] == "Organization" for o in data["external_owner_evidence"])
    org_total = data["organization_owned_merged_total"]
    summary = (f"**{total} merged pull requests across {repos} upstream repositories** "
               f"as of {today:%B %d, %Y} (IST). Of these, **{org_total}** landed in repositories "
               f"owned by **{organizations} GitHub organizations**. The other {total-org_total} "
               "landed in public repositories maintained by individual accounts.")
    text = replace_block(text, "merges", summary + "\n\n" + recent_table(block(text, "merges"), rows))
    months = Counter(datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")).astimezone(IST)
                     .strftime("%Y-%m") for r in rows)
    progress = [f"My goal is {goal} public upstream merges. Progress is **{total} / {goal} ({total/goal:.1%})**.",
                "", "| Month (IST) | Merged PRs |", "| --- | ---: |"]
    progress.extend(f"| {month} | {months[month]} |" for month in sorted(months, reverse=True))
    text = replace_block(text, "progress", "\n".join(progress))
    text = replace_block(text, "owners", owner_table(block(text, "owners"), data, repos))
    public, original = stats["public_repos"], stats["owned_non_fork"]
    inventory = (f"**{public:,} public repositories** · "
                 f"[{original:,} original projects](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Afalse&type=repositories) · "
                 f"[{public-original:,} forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Aonly&type=repositories)")
    text = replace_block(text, "inventory", inventory)
    return re.sub(r"issues cover \d{4} to date", f"issues cover {stats['ytd']['year']} to date", text)


def main():
    from update_neofetch import USER, gql
    scoreboard = ROOT / "data/oss-scoreboard.json"
    readme = ROOT / "README.md"
    stats = json.loads((ROOT / "data/github-snapshot.json").read_text())
    data = json.loads(scoreboard.read_text())
    records, types = collect(gql, USER, data["search_url"])
    today = datetime.now(IST).date()
    reconcile(data, records, types, today)
    updated = render(readme.read_text(), data, stats, today)
    scoreboard.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    readme.write_text(updated)
    print(f"Verified {len(records)} upstream merges across {len(types)} owners")


if __name__ == "__main__":
    main()
