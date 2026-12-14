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
    pullRequests(states: [MERGED, OPEN], first: 50, after: $cursor, orderBy: {field: CREATED_AT, direction: ASC}) {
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
            raise ValueError("PR inventory changed during pagination")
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
    # Preserve curated descriptions and links, but always derive groups and counts
    # from the evidence. An owner's first merge moves the whole group off the watchlist.
    previous = {}
    for line in text.splitlines():
        if line.startswith("| ["):
            cells = line.split(" | ")
            names = re.findall(r"`([^`]+)`", cells[1])
            if not names or len(cells) != 5:
                raise ValueError("Invalid owner row")
            for name in names:
                previous[name.lower()] = cells
    targets = {g["owner"]: g["company"] for g in data["organizations"]}
    types = {o["owner"]: o["type"] for o in data["external_owner_evidence"]}
    grouped = defaultdict(list)
    for pr in data["external_merge_evidence"]:
        name = pr["owner"]
        if name in targets:
            key = ("Target Company", targets[name])
        else:
            key = ("External Org" if types[name] == "Organization" else "External OSS", name)
        grouped[key].append(pr)
    lines = ["| Organization / Company | GitHub Owner | Merged | Scope | Repositories & Focus |",
             "| :--- | :--- | ---: | :---: | :--- |"]

    def ordering(item):
        (scope, label), rows = item
        return (scope != "Target Company", -len(rows), label.lower())

    for (scope, label), rows in sorted(grouped.items(), key=ordering):
        names = sorted({r["owner"] for r in rows}, key=str.lower)
        owners = " · ".join(f"`{name}`" for name in names)
        recent = max(rows, key=lambda r: (r["merged_at"], r["id"]))
        old = next((previous[n.lower()] for n in names if n.lower() in previous), None)
        # The compact table links to the latest PR. Here link to the full
        # list of merged work, retaining curated labels and descriptions.
        last = f"{recent['repo']} |"
        if old and (old[3] == scope or scope == "Target Company"):
            last = old[4]
            if scope != "Target Company":
                label = old[0].removeprefix("| [").partition("](")[0]
        filters = " ".join(
            f"org:{name}" if types[name] == "Organization" else f"user:{name}"
            for name in names
        )
        query = f"is:pr is:merged is:public author:mangeshraut712 {filters}"
        search = "https://github.com/search?" + urlencode({"q": query, "type": "pullrequests"})
        first = f"| [{label}]({search})"
        lines.append(" | ".join([first, owners, str(len(rows)), scope, last]))
    total, target = data["total"], data["company_total"]
    lines.append(f"| **Total** | **{len(types)} owners** | **{total}** | "
                 f"**{target} target · {total-target} other** | **{repos} repositories** |")
    return "\n".join(lines)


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
    active = sum(any(opened[g["owner"].lower()] for g in groups) for groups in pending.values())
    lines = ["#### First-merge watchlist", "",
             f"**{len(pending)} target groups with 0 merged PRs** · "
             f"**{len(data['first_merge_open_prs'])} open PRs** across {active} of them. "
             "Each count links to a live GitHub search.", "",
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
    total, target, goal = data["total"], data["company_total"], data["goal"]
    repos = len({pr["repo"] for pr in data["external_merge_evidence"]})
    root.find(".//*[@id='oss_summary']").text = (
        f"{total:,} merged PRs · {repos:,} repos · {data['public_open_total']:,} open PRs"
    )
    root.find(".//*[@id='oss_goal']").text = f"{target:,} / {goal:,}  ·  {target / goal:.1%}"
    bar = root.find(".//*[@id='oss_progress']")
    bar.set("width", f"{265 * min(target / goal, 1):.2f}")


def render(text, data, stats, today):
    rows = data["external_merge_evidence"]
    total, goal = data["total"], data["goal"]
    repos = len({r["repo"] for r in rows})
    organizations = sum(o["type"] == "Organization" for o in data["external_owner_evidence"])
    org_total = data["organization_owned_merged_total"]
    summary = (f"**{total}** upstream PRs merged across **{repos} repositories** "
               f"as of {today:%B %d, %Y} (IST). "
               f"Repositories owned by **{organizations} GitHub organizations** account for {org_total} merges. "
               f"The other {total-org_total} are in individually owned repositories.")
    text = replace_block(text, "merges", summary + "\n\n" + recent_table(block(text, "merges"), rows))
    months = Counter(datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")).astimezone(IST)
                     .strftime("%Y-%m") for r in rows)
    companies = {g["company"] for g in data["organizations"]}
    landed = {r["company"] for r in data["merge_evidence"]}
    status = (f"**Target merge goal: {data['company_total']} / {goal} ({data['company_total']/goal:.1%})**. "
              f"Merged PRs across **{len(landed)} of {len(companies)} target groups**. "
              f"The other {total-data['company_total']} merges are in the wider open-source community.\n\n"
              f"[{data['public_open_total']} open upstream PRs](https://github.com/search?"
              "q=author%3Amangeshraut712+is%3Apr+is%3Aopen+is%3Apublic+-user%3Amangeshraut712&type=pullrequests)"
              " · [Merge evidence and scope](data/oss-scoreboard.json)")
    text = replace_block(text, "targets", status + "\n\n" + target_table(data))
    text = replace_block(text, "watchlist", watchlist(data))
    progress = ["| Month (IST) | Merged PRs |", "| --- | ---: |"]
    progress.extend(f"| {month} | {months[month]} |" for month in sorted(months, reverse=True))
    top = Counter(r["repo"] for r in rows)
    progress += ["", "| Top five upstream repositories | Merged PRs |", "| --- | ---: |"]
    for repo, count in sorted(top.items(), key=lambda item: (-item[1], item[0].lower()))[:5]:
        progress.append(f"| [{repo}](https://github.com/{repo}/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | {count} |")
    text = replace_block(text, "progress", "\n".join(progress))
    text = replace_block(text, "owners", owner_table(block(text, "owners"), data, repos))
    public, original = stats["public_repos"], stats["owned_non_fork"]
    inventory = (f"**{public:,} public repositories** · "
                 f"[{original:,} non-forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Afalse&type=repositories) · "
                 f"[{public-original:,} forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Aonly&type=repositories)")
    text = replace_block(text, "inventory", inventory)
    return re.sub(r"issues cover \d{4} to date", f"issues cover {stats['ytd']['year']} to date", text)


def main():
    from update_neofetch import SVG_PATHS, USER, gql
    scoreboard = ROOT / "data/oss-scoreboard.json"
    readme = ROOT / "README.md"
    stats = json.loads((ROOT / "data/github-snapshot.json").read_text())
    data = json.loads(scoreboard.read_text())
    records, types, opened = collect(gql, USER, data["search_url"])
    today = datetime.now(IST).date()
    reconcile(data, records, types, today, opened)
    updated = render(readme.read_text(), data, stats, today)
    scoreboard.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    readme.write_text(updated)
    for path in SVG_PATHS:
        tree = ET.parse(path)
        update_banner(tree.getroot(), data)
        tree.write(path, encoding="utf-8", xml_declaration=True)
    print(f"Verified {len(records)} upstream merges across {len(types)} owners")


if __name__ == "__main__":
    main()
