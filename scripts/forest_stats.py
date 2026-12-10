"""Render assets/forest-stats.svg from the GitHub GraphQL API (run by .github/workflows/forest.yml)."""
import json
import os
import random
import sys
import urllib.request
from collections import defaultdict
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "molotovgit")
TOKEN = os.environ["GITHUB_TOKEN"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/forest-stats.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestContributions
      contributionCalendar { totalContributions }
    }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
    headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "forest-stats"},
)
data = json.load(urllib.request.urlopen(req, timeout=30))
if "errors" in data:
    sys.exit(f"GraphQL error: {data['errors']}")
u = data["data"]["user"]
cc = u["contributionsCollection"]
repos = u["repositories"]

# Each repo counts equally, so one huge vendored codebase does not drown the rest.
share = defaultdict(float)
for r in repos["nodes"]:
    edges = r["languages"]["edges"]
    total = sum(e["size"] for e in edges) or 1
    for e in edges:
        name = e["node"]["name"]
        share[name] += e["size"] / total
lang_total = sum(share.values()) or 1
langs = [kv for kv in sorted(share.items(), key=lambda kv: -kv[1]) if kv[1] / lang_total >= 0.02][:6]
LEAVES = ["#95d5b2", "#74c69d", "#52b788", "#40916c", "#fde68a", "#f4a261"]

stats = [
    ("contributions this year", cc["contributionCalendar"]["totalContributions"]),
    ("commits this year", cc["totalCommitContributions"] + cc["restrictedContributionsCount"]),
    ("pull requests", cc["totalPullRequestContributions"]),
    ("public repos", repos["totalCount"]),
    ("stars earned", sum(r["stargazerCount"] for r in repos["nodes"])),
    ("followers", u["followers"]["totalCount"]),
]

FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"
W, H = 1200, 270
rng = random.Random(42)


def pine(x, base, h, color):
    w = h * 0.5
    out = [f'<rect x="{x - 3:.0f}" y="{base - h * 0.12:.0f}" width="6" height="{h * 0.14:.0f}" fill="{color}"/>']
    for i in range(4):
        top, bot, half = base - h + i * h * 0.17, base - h + h * (0.32 + i * 0.19), w * (0.22 + i * 0.1)
        out.append(f'<polygon points="{x:.0f},{top:.0f} {x - half:.0f},{bot:.0f} {x + half:.0f},{bot:.0f}" fill="{color}"/>')
    return "".join(out)


s = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
    '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#06140d"/>'
    '<stop offset="1" stop-color="#0c2a1c"/></linearGradient>'
    '<filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2.2" result="b"/>'
    '<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    f'<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>',
    f'<g clip-path="url(#c)" font-family="{FONT}"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
    '<g opacity="0.5">' + "".join(pine(x, H + 8, rng.uniform(80, 150), "#0f3322") for x in range(-10, W + 40, 55)) + "</g>",
]
for _ in range(12):
    x, y = rng.uniform(30, W - 30), rng.uniform(30, H - 30)
    s.append(
        f'<g filter="url(#glow)"><circle r="2" fill="#fde68a"><animateMotion dur="{rng.uniform(7, 12):.1f}s" repeatCount="indefinite" '
        f'path="M{x:.0f},{y:.0f} q30,-20 60,0 t-60,0"/><animate attributeName="opacity" values="0;1;0.3;1;0" '
        f'dur="{rng.uniform(3, 6):.1f}s" repeatCount="indefinite"/></circle></g>'
    )
s.append(f'<text x="36" y="48" font-size="20" font-weight="700" fill="#d8f3dc" letter-spacing="2">TRAIL LOG</text>')
s.append(f'<text x="640" y="48" font-size="20" font-weight="700" fill="#d8f3dc" letter-spacing="2">WHAT GROWS HERE</text>')
for i, (label, value) in enumerate(stats):
    col, row = i % 2, i // 2
    x, y = 36 + col * 280, 100 + row * 58
    s.append(f'<text x="{x}" y="{y}" font-size="30" font-weight="700" fill="#95d5b2">{value:,}</text>')
    s.append(f'<text x="{x}" y="{y + 20}" font-family="{MONO}" font-size="12" letter-spacing="1" fill="#74c69d">{escape(label.upper())}</text>')
s.append('<line x1="610" y1="36" x2="610" y2="236" stroke="#2d6a4f" stroke-width="1.5" stroke-dasharray="4 6"/>')
for i, (name, val) in enumerate(langs):
    y = 82 + i * 28
    pct = val / lang_total
    bar = 360 * pct / (langs[0][1] / lang_total)
    s.append(f'<text x="640" y="{y + 12}" font-size="14" fill="#d8f3dc">{escape(name)}</text>')
    s.append(f'<rect x="770" y="{y}" width="360" height="14" rx="7" fill="#1b4332"/>')
    s.append(f'<rect x="770" y="{y}" width="{bar:.0f}" height="14" rx="7" fill="{LEAVES[i]}"/>')
    s.append(f'<text x="1142" y="{y + 12}" font-family="{MONO}" font-size="12" fill="#95d5b2">{pct * 100:.0f}%</text>')
s.append("</g>")
s.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="#2d6a4f" stroke-width="2"/></svg>')

os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w") as f:
    f.write("".join(s))
print("wrote", OUT, dict(stats), [n for n, _ in langs])
