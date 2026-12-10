"""Refresh the generated parts of README.md: star counts and the "Recently updated" list.

Sections are delimited by HTML comments, e.g. <!-- recent:start --> ... <!-- recent:end -->,
and <!-- stars:REPO --> markers that hold a repo's current star count.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime

USER = os.environ.get("GH_USER", "molotovgit")
PATH = sys.argv[1] if len(sys.argv) > 1 else "README.md"
SKIP = {USER}  # the profile repo itself

req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?type=owner&sort=pushed&per_page=100",
    headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-readme", "Accept": "application/vnd.github+json"},
)
repos = [r for r in json.load(urllib.request.urlopen(req, timeout=30)) if not r["fork"] and not r["private"] and r["name"] not in SKIP]
by_name = {r["name"]: r for r in repos}

text = open(PATH).read()


def stars(m):
    r = by_name.get(m.group(1))
    count = r["stargazers_count"] if r else 0
    return f"<!-- stars:{m.group(1)} -->{f' · ★ {count}' if count >= 5 else ''}<!-- /stars -->"


text = re.sub(r"<!-- stars:([\w.-]+) -->.*?<!-- /stars -->", stars, text)

lines = []
for r in repos[:5]:
    when = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")).strftime("%b %-d, %Y")
    lines.append(f"- [{r['name']}]({r['html_url']}) · {when}")
recent = "\n".join(lines)
text, n = re.subn(r"<!-- recent:start -->.*?<!-- recent:end -->", lambda m: f"<!-- recent:start -->\n{recent}\n<!-- recent:end -->", text, flags=re.S)
if n != 1:
    sys.exit("recent markers not found in README")

open(PATH, "w").write(text)
print(recent)
