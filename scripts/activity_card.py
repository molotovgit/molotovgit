"""Render assets/activity-{light,dark}.svg: weekly contributions (last year) + language split.

Run by .github/workflows/activity.yml with GITHUB_TOKEN; data comes from the GraphQL API.
"""
import json
import os
import sys
import urllib.request
from collections import defaultdict
from datetime import date
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "molotovgit")
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "assets"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100) {
      nodes { languages(first: 8, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
    headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json", "User-Agent": "activity-card"},
)
data = json.load(urllib.request.urlopen(req, timeout=30))
if "errors" in data:
    sys.exit(f"GraphQL error: {data['errors']}")
user = data["data"]["user"]
cal = user["contributionsCollection"]["contributionCalendar"]

weeks = []
for w in cal["weeks"]:
    days = w["contributionDays"]
    weeks.append((date.fromisoformat(days[0]["date"]), sum(d["contributionCount"] for d in days)))
weeks = weeks[-52:]
total = cal["totalContributions"]
peak_i = max(range(len(weeks)), key=lambda i: weeks[i][1])

# Each public repo counts once, so one large codebase does not drown the others.
share = defaultdict(float)
for r in user["repositories"]["nodes"]:
    edges = r["languages"]["edges"]
    size = sum(e["size"] for e in edges) or 1
    for e in edges:
        share[e["node"]["name"]] += e["size"] / size
lang_total = sum(share.values()) or 1
langs = [(n, v / lang_total) for n, v in sorted(share.items(), key=lambda kv: -kv[1]) if v / lang_total >= 0.03][:5]

THEMES = {
    "light": dict(bg="#f6f8f7", border="#dde4e0", grid="#e3e9e6", text="#1f2f28", muted="#5d6f66", mark="#2f8a62", track="#e3e9e6"),
    "dark": dict(bg="#0f1915", border="#22302a", grid="#1d2a24", text="#dbe5df", muted="#8fa198", mark="#4fa77a", track="#1d2a24"),
}
FONT = "-apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
W, H = 1200, 290

# chart geometry
CX0, CX1, CY0, CY1 = 370, 790, 78, 220


def render(t):
    n = len(weeks)
    top = max(v for _, v in weeks) or 1
    xs = [CX0 + i * (CX1 - CX0) / (n - 1) for i in range(n)]
    ys = [CY1 - v / top * (CY1 - CY0) for _, v in weeks]
    line = " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    area = f"M{CX0},{CY1} L{line} L{CX1},{CY1} Z"

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">']
    s.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>')

    # headline
    s.append(f'<text x="40" y="118" font-size="56" font-weight="600" fill="{t["text"]}">{total:,}</text>')
    s.append(f'<text x="40" y="150" font-size="18" fill="{t["muted"]}">contributions in the last year</text>')
    s.append(f'<text x="40" y="200" font-size="18" fill="{t["muted"]}">busiest week</text>')
    s.append(f'<text x="40" y="226" font-size="20" fill="{t["text"]}">{weeks[peak_i][1]:,} · week of {weeks[peak_i][0]:%b %-d}</text>')

    # area chart: one series, so no legend; recessive grid, baseline anchored
    s.append(f'<text x="{CX0}" y="44" font-size="17" fill="{t["muted"]}">per week</text>')
    s.append(f'<line x1="{CX0}" y1="{CY0}" x2="{CX1}" y2="{CY0}" stroke="{t["grid"]}" stroke-dasharray="2 4"/>')
    s.append(f'<text x="{CX1}" y="{CY0 - 6}" text-anchor="end" font-size="15" fill="{t["muted"]}">{top:,}</text>')
    s.append(f'<path d="{area}" fill="{t["mark"]}" fill-opacity="0.16"/>')
    s.append(f'<path d="M{line}" fill="none" stroke="{t["mark"]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    s.append(f'<line x1="{CX0}" y1="{CY1}" x2="{CX1}" y2="{CY1}" stroke="{t["border"]}"/>')
    s.append(f'<circle cx="{xs[peak_i]:.1f}" cy="{ys[peak_i]:.1f}" r="4" fill="{t["mark"]}" stroke="{t["bg"]}" stroke-width="2"/>')
    last_month = None
    for i, (d, _) in enumerate(weeks):
        if d.month != last_month and d.month % 3 == 1 and i < n - 3:
            s.append(f'<text x="{xs[i]:.1f}" y="{CY1 + 20}" font-size="15" fill="{t["muted"]}">{d:%b}</text>')
        last_month = d.month
    for i, (d, v) in enumerate(weeks):
        s.append(f'<rect x="{xs[i] - 4.5:.1f}" y="{CY0}" width="9" height="{CY1 - CY0}" fill="transparent"><title>week of {d:%b %-d}: {v}</title></rect>')

    # languages: one hue, identity carried by the text label
    LX0, LX1 = 900, 1110
    s.append(f'<text x="{LX0 - 30}" y="44" font-size="17" fill="{t["muted"]}">languages in public repos</text>')
    for i, (name, pct) in enumerate(langs):
        y = 78 + i * 34
        w = max(4, (LX1 - LX0 - 70) * pct / langs[0][1])
        s.append(f'<text x="{LX0 - 30}" y="{y + 11}" font-size="17" fill="{t["text"]}">{escape(name)}</text>')
        s.append(f'<rect x="{LX0 + 70}" y="{y}" width="{LX1 - LX0 - 70}" height="12" rx="4" fill="{t["track"]}"/>')
        s.append(f'<rect x="{LX0 + 70}" y="{y}" width="{w:.1f}" height="12" rx="4" fill="{t["mark"]}"/>')
        s.append(f'<text x="{LX1 + 52}" y="{y + 11}" text-anchor="end" font-size="16" fill="{t["muted"]}">{pct * 100:.0f}%</text>')
    s.append("</svg>")
    return "".join(s)


os.makedirs(OUT_DIR, exist_ok=True)
for name, theme in THEMES.items():
    with open(os.path.join(OUT_DIR, f"activity-{name}.svg"), "w") as f:
        f.write(render(theme))
print("total", total, "peak", weeks[peak_i], "langs", [(n, round(p, 3)) for n, p in langs])
