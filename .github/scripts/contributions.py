"""Add public GitHub activity without replacing edited descriptions or evidence links."""

import json
import re
import subprocess
import time
import unicodedata
from collections import defaultdict
from pathlib import Path

USER = "oatnayuy"
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"
SLUG = r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+"
THREAD = re.compile(rf"https://github\.com/({SLUG})/(?:pull|issues)/(\d+)")
HEADER = re.compile(rf"\| Reference \| .*?\(https://github\.com/({SLUG})\) \|")


def get(endpoint, **params):
    command = ["gh", "api", "--method", "GET", endpoint]
    for key, value in params.items():
        command.extend(["-f", f"{key}={value}"])
    for attempt in range(3):
        try:
            return json.loads(subprocess.check_output(command, timeout=45))
        except (subprocess.SubprocessError, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def pages(endpoint, **params):
    page = 1
    while True:
        data = get(endpoint, **params, page=page, per_page=100)
        if endpoint == "search/issues":
            if data["incomplete_results"] or data["total_count"] > 1000:
                raise RuntimeError("Incomplete GitHub search. Narrow the query before publishing.")
            items = data["items"]
            done = page * 100 >= data["total_count"]
        else:
            items = data
            done = len(items) < 100
        yield from items
        if done:
            return
        page += 1


def contributions():
    # A PR can also appear in review and comment searches. Prefer authorship.
    found = {}
    for kind, qualifier in [
        ("PR", "is:pr author"), ("Issue", "is:issue author"),
        ("Review", "is:pr reviewed-by"), ("Comment", "is:pr commenter"),
        ("Comment", "is:issue commenter"),
    ]:
        query = f"{qualifier}:{USER} is:public -user:{USER} -user:xuelvai"
        for item in pages("search/issues", q=query, sort="created", order="desc"):
            repo, number = THREAD.fullmatch(item["html_url"]).groups()
            if repo.split("/")[0].lower() in {USER, "xuelvai"}:
                continue
            found.setdefault((repo.lower(), number), (repo, kind, item))
    if not found:
        raise RuntimeError("No public activity returned. Check GitHub search access.")
    return found


def permalink(repo, kind, item):
    url = item["html_url"]
    number = item["number"]
    if kind == "Review":
        path = f"pulls/{number}/reviews"
    elif kind == "Comment":
        path = f"issues/{number}/comments"
    else:
        return url
    for entry in pages(f"repos/{repo}/{path}"):
        if (entry.get("user") or {}).get("login", "").lower() == USER:
            if entry["html_url"].startswith(url + "#"):
                return entry["html_url"]
    return url


def plain_title(title):
    # Treat issue titles as text, never as Markdown, HTML or mentions.
    title = " ".join(title.split())
    title = "".join(c for c in title if unicodedata.category(c) not in {"Cf", "Cc"})
    return re.sub(r"[&<>|\\`*_{}\[\]~@#!$:]", lambda m: f"&#{ord(m[0])};", title)


def row(repo, kind, item):
    label = "Comment on" if kind == "Comment" else kind
    ref = f"{label}&nbsp;#{item['number']}"
    return f"| [{ref}]({permalink(repo, kind, item)}) | {plain_title(item['title'])} |"


def new_table(repo):
    owner, name = repo.split("/")
    return f"""<details>
<summary><strong>{name}</strong> &nbsp; <code>0 contributions</code></summary>

<br />

| Reference | [{owner}/&#8203;{name}](https://github.com/{repo}) |
| :--- | :--- |

</details>"""


def insert(table, rows):
    divider = "| :--- | :--- |\n"
    head, body = table.split(divider)
    body = "\n".join(rows) + "\n" + body
    refs = [line for line in body.splitlines() if line.startswith("| [")]
    count = len(refs)
    if all(line.startswith("| [Issue&nbsp;#") for line in refs) and "patch" not in head:
        label = "issue" if count == 1 else "issues"
    else:
        label = "contribution" if count == 1 else "contributions"
    head, changed = re.subn(r"<code>\d+ [^<]+</code>", f"<code>{count} {label}</code>", head)
    if changed != 1:
        raise ValueError("Unexpected summary format")
    return head + divider + body


def update(readme, found):
    before, section = readme.split(START)
    section, after = section.split(END)
    tables = {}
    for table in re.findall(r"<details(?: open)?>.*?</details>", section, re.S):
        header = HEADER.search(table)
        if not header:
            raise ValueError("Missing project header")
        slug = header[1].lower()
        if slug in tables:
            raise ValueError("Duplicate project table")
        tables[slug] = table
    if not tables or "\n\n".join(tables.values()) != section.strip() or section.count("<details") != len(tables):
        raise ValueError("Unexpected contribution section. Leaving README unchanged.")

    # Secondary links may already document a review or a related issue.
    covered = {(repo.lower(), number) for repo, number in THREAD.findall(section)}
    additions = defaultdict(list)
    for key, (repo, kind, item) in found.items():
        if key not in covered:
            additions[repo].append(row(repo, kind, item))

    for repo, rows in sorted(additions.items()):
        key = repo.lower()
        tables[key] = insert(tables.get(key) or new_table(repo), rows)

    print(f"Found {len(found)} public threads. Added {sum(map(len, additions.values()))} rows.")
    block = "\n\n".join(tables.values())
    return f"{before}{START}\n\n{block}\n\n{END}{after}"


if __name__ == "__main__":
    path = Path("README.md")
    original = path.read_text(encoding="utf-8")
    result = update(original, contributions())
    if result != original:
        path.write_text(result, encoding="utf-8")
