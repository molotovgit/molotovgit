"""Generate the forest-themed SVG assets for the GitHub profile README."""
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"
P = {
    "night": "#03100a",
    "deep": "#06140d",
    "moss": "#0d2818",
    "pine": "#1b4332",
    "fern": "#2d6a4f",
    "leaf": "#40916c",
    "mint": "#74c69d",
    "sage": "#95d5b2",
    "mist": "#d8f3dc",
    "fire": "#fde68a",
    "ember": "#f4a261",
}


def pine(x, base, h, w, color, tiers=4):
    """A stylised pine: stacked triangles plus a trunk."""
    parts = [f'<rect x="{x - w * 0.06:.1f}" y="{base - h * 0.12:.1f}" width="{w * 0.12:.1f}" height="{h * 0.14:.1f}" fill="{color}"/>']
    top = base - h
    for i in range(tiers):
        t_top = top + i * h * 0.17
        t_bot = top + h * (0.32 + i * 0.19)
        half = w * (0.22 + i * 0.1)
        parts.append(
            f'<polygon points="{x:.1f},{t_top:.1f} {x - half:.1f},{t_bot:.1f} {x + half:.1f},{t_bot:.1f}" fill="{color}"/>'
        )
    return "".join(parts)


def tree_row(rng, y_base, count, hmin, hmax, color, width, jitter=40):
    out = []
    step = width / count
    for i in range(count + 2):
        x = (i - 1) * step + rng.uniform(-jitter, jitter) * 0.5
        h = rng.uniform(hmin, hmax)
        out.append(pine(x, y_base + rng.uniform(0, 8), h, h * 0.55, color, tiers=rng.choice([3, 4, 4, 5])))
    return "".join(out)


def stars(rng, n, w, hmax):
    out = []
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, hmax)
        r = rng.choice([0.6, 0.8, 1.0, 1.3])
        dur = rng.uniform(2.5, 6)
        out.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{P["mist"]}">'
            f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{dur:.1f}s" begin="{rng.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>'
        )
    return "".join(out)


def fireflies(rng, n, w, ymin, ymax):
    out = []
    for _ in range(n):
        x, y = rng.uniform(20, w - 20), rng.uniform(ymin, ymax)
        dx, dy = rng.uniform(-40, 40), rng.uniform(-25, 25)
        dur = rng.uniform(6, 12)
        color = rng.choice([P["fire"], P["fire"], "#e9ff9a"])
        out.append(
            f'<g filter="url(#glow)"><circle r="{rng.uniform(1.6, 2.6):.1f}" fill="{color}">'
            f'<animateMotion dur="{dur:.1f}s" repeatCount="indefinite" '
            f'path="M{x:.0f},{y:.0f} q{dx:.0f},{dy:.0f} {dx * 2:.0f},0 t{-dx * 2:.0f},0"/>'
            f'<animate attributeName="opacity" values="0;1;0.3;1;0" dur="{rng.uniform(3, 6):.1f}s" begin="{rng.uniform(0, 4):.1f}s" repeatCount="indefinite"/>'
            f"</circle></g>"
        )
    return "".join(out)


GLOW = (
    '<filter id="glow" x="-200%" y="-200%" width="500%" height="500%">'
    '<feGaussianBlur stdDeviation="2.2" result="b"/>'
    '<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
)


def header():
    rng = random.Random(7)
    W, H = 1200, 420
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        "<defs>",
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["night"]}"/>'
        f'<stop offset="0.55" stop-color="#0a2418"/><stop offset="1" stop-color="#123524"/></linearGradient>',
        f'<radialGradient id="moonGlow"><stop offset="0" stop-color="{P["mist"]}" stop-opacity="0.55"/>'
        f'<stop offset="1" stop-color="{P["mist"]}" stop-opacity="0"/></radialGradient>',
        f'<linearGradient id="fog" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P["sage"]}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{P["sage"]}" stop-opacity="0.16"/><stop offset="1" stop-color="{P["sage"]}" stop-opacity="0"/></linearGradient>',
        GLOW,
        '<filter id="softglow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feColorMatrix in="b" values="0 0 0 0 0.45  0 0 0 0 0.78  0 0 0 0 0.6  0 0 0 0.8 0"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
        f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
        "</defs>",
        '<g clip-path="url(#frame)">',
        f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
        stars(rng, 70, W, 220),
        # moon
        '<circle cx="985" cy="92" r="110" fill="url(#moonGlow)"/>',
        f'<circle cx="985" cy="92" r="40" fill="#eef7d8"/>',
        '<circle cx="972" cy="82" r="7" fill="#d9e8bf" opacity="0.7"/><circle cx="998" cy="104" r="5" fill="#d9e8bf" opacity="0.6"/>',
        # far ridge
        f'<path d="M0,300 C150,240 260,270 380,235 C520,195 640,260 780,225 C900,195 1040,250 1200,215 L1200,420 L0,420 Z" fill="#0e2c1e" opacity="0.9"/>',
        tree_row(rng, 318, 34, 60, 95, "#103322", W),
        # drifting fog 1
        f'<rect x="-600" y="270" width="900" height="60" fill="url(#fog)"><animate attributeName="x" values="-600;1200" dur="38s" repeatCount="indefinite"/></rect>',
        tree_row(rng, 360, 22, 95, 150, "#0a2618", W),
        f'<rect x="1200" y="320" width="800" height="70" fill="url(#fog)"><animate attributeName="x" values="1200;-800" dur="52s" repeatCount="indefinite"/></rect>',
        tree_row(rng, 430, 13, 170, 240, "#04140c", W, jitter=60),
        fireflies(rng, 26, W, 180, 400),
        # title
        f'<g font-family="{FONT}" text-anchor="middle">',
        f'<text x="600" y="150" font-size="64" font-weight="700" fill="{P["mist"]}" letter-spacing="4" filter="url(#softglow)">molotovgit</text>',
        f'<text x="600" y="192" font-size="21" fill="{P["sage"]}" letter-spacing="3">AGENTIC &amp; SYSTEMS ENGINEER</text>',
        f'<text x="600" y="224" font-family="{MONO}" font-size="15" fill="{P["mint"]}">~/forest $ agents --run-real-machines --human-in-the-loop</text>',
        "</g>",
        "</g>",
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{P["fern"]}" stroke-width="2"/>',
        "</svg>",
    ]
    (OUT / "forest-header.svg").write_text("".join(s))


def divider(name, seed):
    rng = random.Random(seed)
    W, H = 1200, 46
    grass = []
    x = 0
    while x < W:
        h = rng.uniform(6, 16)
        grass.append(f'<path d="M{x:.0f},{H - 6} q2,{-h / 2:.0f} {rng.uniform(-3, 3):.0f},{-h:.0f}" stroke="{rng.choice([P["fern"], P["leaf"], P["pine"]])}" stroke-width="2" fill="none" stroke-linecap="round"/>')
        x += rng.uniform(5, 11)
    trees = "".join(pine(rng.uniform(30, W - 30), H - 4, rng.uniform(22, 36), 18, rng.choice([P["pine"], P["fern"]]), 3) for _ in range(9))
    s = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{GLOW}'
        f'<linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="{P["fern"]}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{P["mint"]}"/><stop offset="1" stop-color="{P["fern"]}" stop-opacity="0"/></linearGradient></defs>'
        f'{trees}{"".join(grass)}<rect x="0" y="{H - 6}" width="{W}" height="2" fill="url(#line)"/>'
        f'{fireflies(rng, 6, W, 8, 30)}</svg>'
    )
    (OUT / name).write_text(s)


def footer():
    rng = random.Random(11)
    W, H = 1200, 220
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{GLOW}',
        f'<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2418" stop-opacity="0"/>'
        f'<stop offset="0.45" stop-color="#0a2418"/><stop offset="1" stop-color="{P["night"]}"/></linearGradient>',
        f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#frame)">',
        f'<rect width="{W}" height="{H}" fill="url(#ground)"/>',
        tree_row(rng, 190, 20, 80, 130, "#0e2c1e", W),
        tree_row(rng, 235, 12, 130, 190, "#04140c", W, jitter=60),
    ]
    # mushrooms
    for mx in (160, 420, 760, 1050):
        s.append(
            f'<g transform="translate({mx},200)"><rect x="-2.5" y="-10" width="5" height="12" rx="2" fill="#e9dcc3"/>'
            f'<path d="M-11,-9 a11,9 0 0 1 22,0 z" fill="#c0392b"/><circle cx="-4" cy="-13" r="1.6" fill="#fff"/>'
            f'<circle cx="4" cy="-12" r="1.3" fill="#fff"/></g>'
        )
    s.append(fireflies(rng, 18, W, 40, 190))
    s.append(
        f'<text x="600" y="70" text-anchor="middle" font-family="{FONT}" font-size="20" letter-spacing="4" fill="{P["sage"]}">'
        f'THANKS FOR WANDERING THROUGH<animate attributeName="opacity" values="0.55;1;0.55" dur="5s" repeatCount="indefinite"/></text>'
    )
    s.append(f'</g><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{P["fern"]}" stroke-width="2"/></svg>')
    (OUT / "forest-footer.svg").write_text("".join(s))


def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def card(slug, title, kind, desc, tags, seed):
    rng = random.Random(seed)
    W, H = 580, 200
    lines = wrap(desc, 70)[:3]
    body = "".join(
        f'<text x="28" y="{92 + i * 22}" font-size="14.5" fill="{P["mist"]}" opacity="0.88">{escape(l)}</text>' for i, l in enumerate(lines)
    )
    tx, chips = 28, []
    for t in tags:
        w = 14 + len(t) * 7.6
        chips.append(
            f'<rect x="{tx:.0f}" y="168" width="{w:.0f}" height="22" rx="11" fill="{P["pine"]}" stroke="{P["fern"]}"/>'
            f'<text x="{tx + w / 2:.0f}" y="183" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{P["sage"]}">{escape(t)}</text>'
        )
        tx += w + 8
    s = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{GLOW}'
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P["deep"]}"/><stop offset="1" stop-color="#0c2a1c"/></linearGradient>'
        f'<clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>'
        f'<g clip-path="url(#c)" font-family="{FONT}"><rect width="{W}" height="{H}" fill="url(#bg)"/>'
        f'<g opacity="0.55">{"".join(pine(W - 30 - i * 34 + rng.uniform(-6, 6), H + 6, rng.uniform(70, 120), 44, "#0f3322", 4) for i in range(5))}</g>'
        f'{fireflies(rng, 4, W, 20, 150)}'
        f'<text x="28" y="46" font-size="22" font-weight="700" fill="{P["mist"]}">{escape(title)}</text>'
        f'<text x="28" y="66" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{P["mint"]}">{escape(kind.upper())}</text>'
        f"{body}{''.join(chips)}</g>"
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="{P["fern"]}" stroke-width="1.5"/></svg>'
    )
    (OUT / f"card-{slug}.svg").write_text(s)


header()
divider("forest-divider.svg", 3)
footer()
CARDS = [
    ("minipekka", "minipekka-hermes-setup", "always-on agent",
     "One agent brain reachable over Telegram. Runs tools across a Mac and a Windows PC over SSH, keeps persistent memory and skills, and delegates code-writing to Claude.",
     ["python", "agents", "telegram", "claude"]),
    ("allowgram-agents", "allowgram · agent pipeline", "multi-phase dev agents",
     "The agent workflow that builds allowgram: inbox, perform-task, build and test loop, review, publish. Retry rules, build-lock recovery, computer-use UI testing.",
     ["claude", "grok", "skills", "review-loop"]),
    ("companion", "multiplex · companion", "human-in-the-loop",
     "Relays coding agents' permission requests to the phone for approval, syncs Claude, Codex and Gemini memory across machines through git. End-to-end tested against real Claude Code.",
     ["python", "hooks", "in progress"]),
    ("cluster", "windows-cluster", "infra as code + llm review",
     "One-command provisioning of a 30-node Hyper-V and MeshCentral Windows cluster in idempotent PowerShell stages. Every change reviewed by an LLM subagent with a JSON verdict.",
     ["powershell", "pester", "hyper-v"]),
    ("cnc", "CnC-Generals-ZeroHour-Android", "native port · ★ 17",
     "Native arm64 port of a 2003 D3D8 RTS. SDL3 plus DXVK translating D3D8 to Vulkan on Mali GPUs, touch controls, on-device rendering and audio fixes.",
     ["c++", "vulkan", "dxvk", "sdl3"]),
    ("multiplex", "multiplex", "ssh · sftp · port forwarding",
     "SSH, SFTP and port-forwarding client for phone and desktop. Rust core, Flutter UI, encrypted vault, signature-verified self-updates.",
     ["rust", "flutter", "security"]),
]
for i, c in enumerate(CARDS):
    card(*c, seed=100 + i)
print("ok", sorted(p.name for p in OUT.iterdir()))
