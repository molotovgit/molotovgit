"""Hand-drawn style night forest banner for the GitHub profile (ink lines, wobble filter)."""
import math
import random
import sys
from pathlib import Path

out = Path(sys.argv[1])
rng = random.Random(23)
W, H = 1200, 300
BG = "#0e1813"
INK = "#a9c9b0"
DIM = "#5f8a6c"
WARM = "#f3c56b"


def j(v, a):
    return v + rng.uniform(-a, a)


def pine(x, base, h, ink, sw):
    """One continuous zigzag outline, like a quick pen sketch of a spruce."""
    levels = rng.randint(5, 7)
    top = base - h
    right, left = [], []
    for i in range(1, levels + 1):
        t = i / levels
        y = top + h * 0.85 * t
        w = h * 0.30 * t ** 0.9 + 3
        droop = h * 0.05
        right += [(j(x + w, 2), j(y + droop, 2)), (j(x + w * 0.38, 1.5), j(y, 1.5))]
        left += [(j(x - w * 0.38, 1.5), j(y, 1.5)), (j(x - w, 2), j(y + droop, 2))]
    # left side must be walked bottom-up
    left_up = []
    for i in range(levels, 0, -1):
        left_up += [left[(i - 1) * 2 + 1], left[(i - 1) * 2]]
    pts = [(j(x, 1), top)] + right + [(x + 2, base - h * 0.1), (x - 2, base - h * 0.1)] + left_up + [(j(x, 1), top)]
    d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    trunk = f'<path d="M{x + j(0, 0.5):.1f},{base - h * 0.12:.1f} L{x + j(0, 1):.1f},{base + 2:.1f}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>'
    return f'<path d="{d}" fill="{BG}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>' + trunk


def hill(y0, amp, ink, sw, seed_shift):
    pts = []
    for i in range(0, W + 41, 40):
        pts.append((i, y0 + amp * math.sin(i / 170 + seed_shift) + rng.uniform(-4, 4)))
    d = f"M-10,{H + 10} L" + " L".join(f"{x:.0f},{y:.1f}" for x, y in pts) + f" L{W + 10},{H + 10} Z"
    return f'<path d="{d}" fill="{BG}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'


def hatch(x0, x1, y, n, ink):
    out = []
    for _ in range(n):
        x = rng.uniform(x0, x1)
        yy = y + rng.uniform(0, 30)
        out.append(f'<path d="M{x:.0f},{yy:.0f} l{rng.uniform(4, 9):.0f},{-rng.uniform(3, 6):.0f}" stroke="{ink}" stroke-width="1.1" stroke-linecap="round" opacity="0.6"/>')
    return "".join(out)


s = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
    "<defs>",
    '<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4"/>'
    '<feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>',
    f'<radialGradient id="lamp"><stop offset="0" stop-color="{WARM}" stop-opacity="0.45"/><stop offset="1" stop-color="{WARM}" stop-opacity="0"/></radialGradient>',
    '<filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="2"/></filter>',
    f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="10"/></clipPath>',
    "</defs>",
    f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{BG}"/>',
    '<g filter="url(#rough)" fill="none" stroke-linecap="round">',
]
# a few hand-made star crosses
for _ in range(22):
    x, y, r = rng.uniform(20, W - 20), rng.uniform(15, 120), rng.uniform(1.5, 3)
    s.append(f'<path d="M{x - r:.0f},{y:.0f} h{2 * r:.0f} M{x:.0f},{y - r:.0f} v{2 * r:.0f}" stroke="{DIM}" stroke-width="1"/>')
# moon: two loose passes of the pen
for k in range(2):
    s.append(f'<circle cx="{j(1020, 1.5):.1f}" cy="{j(62, 1.5):.1f}" r="{24 + k * 1.5}" stroke="{INK}" stroke-width="{1.6 - k * 0.6}" opacity="{1 - k * 0.4}"/>')
for k in range(6):
    s.append(f'<path d="M{1026 + k * 3.2:.1f},{44 + k * 2.4:.1f} l{-6 + k * 0.4:.1f},{14 - k * 1.2:.1f}" stroke="{DIM}" stroke-width="0.9"/>')

s.append(hill(175, 12, DIM, 1.2, 0.3))
for x in range(-20, W + 30, 26):
    s.append(pine(j(x, 8), j(190, 6), rng.uniform(40, 62), DIM, 1.1))
s.append(hill(225, 9, INK, 1.4, 2.1))

# cabin on the near hill, right of centre
cx, cy = 770, 232
s.append(
    f'<path d="M{cx - 34},{cy} L{cx - 34},{cy - 30} L{cx},{cy - 56} L{cx + 34},{cy - 30} L{cx + 34},{cy} Z" fill="{BG}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/>'
    f'<path d="M{cx - 40},{cy - 26} L{cx},{cy - 60} L{cx + 40},{cy - 26}" stroke="{INK}" stroke-width="1.7"/>'
    f'<path d="M{cx + 14},{cy - 46} L{cx + 14},{cy - 62} L{cx + 23},{cy - 62} L{cx + 23},{cy - 39}" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>'
    f'<path d="M{cx - 24},{cy} L{cx - 24},{cy - 20} L{cx - 12},{cy - 20} L{cx - 12},{cy}" stroke="{INK}" stroke-width="1.3"/>'
)
for i in range(5):
    s.append(f'<path d="M{cx - 33},{cy - 6 - i * 5} h{rng.uniform(6, 12):.0f}" stroke="{DIM}" stroke-width="0.9"/>')

for x in list(range(-30, 690, 58)) + list(range(850, W + 40, 58)):
    s.append(pine(j(x, 14), j(H - 8, 6), rng.uniform(90, 150), INK, 1.6))
s.append(hatch(0, W, H - 34, 60, DIM))
s.append("</g>")

# lit window (outside the wobble filter so the light stays soft)
s.append(f'<circle cx="{cx + 16}" cy="{cy - 15}" r="34" fill="url(#lamp)"/>')
s.append(f'<rect x="{cx + 9}" y="{cy - 22}" width="15" height="13" fill="{WARM}" opacity="0.92"/>')
s.append(f'<path d="M{cx + 16.5},{cy - 22} v13 M{cx + 9},{cy - 15.5} h15" stroke="{BG}" stroke-width="1.4"/>')
# chimney smoke, drifting slowly
for k in range(3):
    s.append(
        f'<path d="M{cx + 18},{cy - 66} q-8,-14 2,-26 t0,-26" stroke="{DIM}" stroke-width="1.2" fill="none" stroke-linecap="round" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.8;0" dur="9s" begin="{k * 3}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0,0;-14,-22" dur="9s" begin="{k * 3}s" repeatCount="indefinite"/></path>'
    )
# a handful of fireflies near the cabin, not a swarm
for _ in range(7):
    x, y = rng.uniform(560, 1000), rng.uniform(170, 280)
    s.append(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="{WARM}" filter="url(#glow)" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.9;0" dur="{rng.uniform(3, 6):.1f}s" begin="{rng.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>'
    )
s.append("</g></svg>")
out.write_text("".join(s))
print("wrote", out)
