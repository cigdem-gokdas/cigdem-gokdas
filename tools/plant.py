"""Adds a visitor's crocus to garden/visitors.json and redraws assets/garden.svg.

    PLANTER=some-login python tools/plant.py     (no PLANTER: only redraw)

To remove a flower, delete the name from garden/visitors.json and run it again.
"""
import json, os, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, SVG, SHOWN = ROOT / "garden/visitors.json", ROOT / "assets/garden.svg", 24
COLORS = [("#8f6be8", "#cdb8ff"), ("#6243b8", "#a988f5"), ("#d9c8ff", "#f7f2ff"), ("#e0a11f", "#ffd27a"), ("#c96a9a", "#f5b3d0")]

def flower(x, y, s, seed, name=""):
    r = random.Random(seed); d, l = r.choice(COLORS); e = "#b9a0ee" if l == "#f7f2ff" else "none"; h = r.randint(34, 58)
    lab = f'<text x="0" y="17" text-anchor="middle">{name}</text>' if name else ""
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})">{lab}<g class="w" style="animation-delay:-{r.uniform(0,5):.1f}s">'
            f'<path d="M-3 0Q-7 -26 -20 -36Q-12 -14 3 0ZM3 0Q7 -24 21 -31Q12 -12 -3 0Z" fill="#63c390"/><path d="M0 0V-{h}" stroke="#b9a0ee" stroke-width="5"/>'
            f'<g transform="translate(0 {-h+4})"><path d="M0 0C-11 -8 -13 -28 0 -40C13 -28 11 -8 0 0Z" fill="{d}"/><path d="M0 -4V-34M0 -6L-6 -31M0 -6L6 -31" stroke="#ffb02e" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M0 0C-20 -4 -27 -22 -22 -37C-10 -30 -3 -16 0 0ZM0 0C20 -4 27 -22 22 -37C10 -30 3 -16 0 0Z" fill="{l}" stroke="{e}" stroke-width="1.5"/><path d="M0 0C-10 -4 -12 -17 -6 -25C-1 -20 1 -20 6 -25C12 -17 10 -4 0 0Z" fill="{d}"/></g></g></g>')

def draw(names):
    r = random.Random(11); rows = max(1, -(-min(len(names), SHOWN) // 8)); W, H = 860, 330 + 112 * (rows - 1)
    snow = "".join(f'<circle class="s" cx="{r.randint(0,W)}" cy="-6" r="{r.uniform(1.2,3):.1f}" style="animation-delay:-{r.uniform(0,14):.1f}s;animation-duration:{r.uniform(9,16):.1f}s"/>' for _ in range(46))
    b = (f'<clipPath id="c"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14"/></clipPath><linearGradient id="n" x2="0" y2="1"><stop stop-color="#0d1117"/><stop offset="1" stop-color="#2e2654"/></linearGradient>'
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="url(#n)" stroke="#3a3557" stroke-width="2"/><g clip-path="url(#c)"><circle cx="742" cy="58" r="24" fill="#f4f0ff"/>'
         f'<path d="M0 170L110 96L190 146L300 70L420 160L540 92L660 158L770 104L860 160V{H}H0Z" fill="#221c3d"/><path d="M300 70L262 97L286 92L302 106L322 95L338 99ZM110 96L78 118L104 112L122 122L136 112ZM540 92L506 111L534 108L552 119L574 110Z" fill="#a99cce"/>'
         f'{snow}<path d="M0 182Q200 150 430 180T860 172V{H}H0Z" fill="#352c5c"/><path d="M0 232Q240 206 470 232T860 226V{H}H0Z" fill="#463b75"/>')
    for i in range(16): b += flower(25 + i * 54 + r.randint(-14, 14), 196 + r.randint(-6, 12), .42, i)
    shown = names[-SHOWN:]; rows = [shown[i:i + 8] for i in range(0, len(shown), 8)]
    for k, row in enumerate(rows):
        y = 294 + 112 * k
        for i, n in enumerate(row):
            x = W * (i + 1) / (len(row) + 1) if len(row) < 8 else 55 + i * 107
            b += flower(x, y, .92, n, n if len(n) < 15 else n[:13] + "…")
    b += "</g>"
    css = "text{font:700 12px ui-monospace,Menlo,Consolas,monospace;fill:#f4f0ff}.w{animation:w 5s ease-in-out infinite}@keyframes w{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}.s{fill:#fff;opacity:.85;animation:s 12s linear infinite}@keyframes s{to{transform:translate(30px,600px)}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    SVG.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A snowy garden of crocuses planted by visitors"><style>{css}</style>{b}</svg>', encoding="utf8")

if __name__ == "__main__":
    names, who = json.loads(DATA.read_text()), os.environ.get("PLANTER", "")
    if who:
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", who): raise SystemExit("not a GitHub user name")
        if who.lower() not in (n.lower() for n in names): names.append(who)
        DATA.write_text(json.dumps(names, indent=1) + "\n")
    draw(names)
