"""Refresh the merged pull request count and the latest merges in README.md."""

import json
import os
import re
import urllib.request
from pathlib import Path

AUTHOR = "dodoshell"
# Own repositories and client work are not open source contributions.
SKIP_OWNERS = {"dodoshell", "Velura-Agency"}
LATEST = 3
README = Path(__file__).resolve().parent.parent / "README.md"


def search(page):
    url = (
        "https://api.github.com/search/issues"
        f"?q=author:{AUTHOR}+type:pr+is:merged&per_page=100&page={page}"
    )
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as response:
        return json.load(response)["items"]


def merged_pulls():
    pulls, page = [], 1
    while True:
        items = search(page)
        for item in items:
            repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
            if repo.split("/")[0] in SKIP_OWNERS:
                continue
            pulls.append(
                {
                    "repo": repo,
                    "title": item["title"],
                    "url": item["html_url"],
                    "merged_at": item["pull_request"]["merged_at"],
                }
            )
        if len(items) < 100:
            return pulls
        page += 1


def replace(text, name, body):
    pattern = re.compile(rf"(<!-- {name}:start -->).*?(<!-- {name}:end -->)", re.S)
    return pattern.sub(lambda m: f"{m.group(1)}{body}{m.group(2)}", text)


def main():
    pulls = merged_pulls()
    projects = len({pull["repo"] for pull in pulls})
    latest = sorted(pulls, key=lambda pull: pull["merged_at"], reverse=True)[:LATEST]

    stats = f"**{len(pulls)}** pull requests merged in **{projects}** open source projects"
    lines = "".join(
        f"\n- {pull['merged_at'][:10]} · **{pull['repo']}** · [{pull['title']}]({pull['url']})"
        for pull in latest
    )

    text = README.read_text(encoding="utf-8")
    text = replace(text, "stats", stats)
    text = replace(text, "latest", lines + "\n")
    README.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
