"""Draws the last year of contributions as a field of crocuses: art/contributions.svg.

    GH_TOKEN=... python tools/contributions.py      (asks GitHub, saves garden/year.json)
    python tools/contributions.py                   (redraws from garden/year.json)
"""
import json, os, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, SVG, USER = ROOT / "garden/year.json", ROOT / "art/contributions.svg", "cigdem-gokdas"
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
QUERY = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionLevel}}}}}}"

def fetch(token):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
                                 {"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {"total": cal["totalContributions"], "days": [[d["date"], w, d["weekday"], LEVELS.index(d["contributionLevel"])]
            for w, week in enumerate(cal["weeks"]) for d in week["contributionDays"]]}

def draw(year):
    W, H, X, Y, P = 860, 186, 34, 64, 15.1
    petal = "M0 0C-3.4 -2 -3 -6 0 -7.4C3 -6 3.4 -2 0 0Z"
    fills = {1: ("#6a4fc4", .62), 2: ("#9a7bf0", .78), 3: ("#cdb9ff", .92), 4: ("#ffffff", 1.06)}
    b = "".join(f'<g id="f{k}" transform="scale({s})">' + "".join(f'<path d="{petal}" fill="{c}" transform="rotate({a})"/>' for a in range(0, 360, 60)) + '<circle r="1.9" fill="#ffb02e"/></g>' for k, (c, s) in fills.items())
    b = f'<defs>{b}</defs><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="#0d1117" stroke="#3a3557" stroke-width="2"/>'
    b += f'<text class="t" x="28" y="30">{year["total"]} contributions in bloom</text><text x="{W-28}" y="30" text-anchor="end">the last 12 months</text>'
    seen, last = None, -9
    for d, w, wd, lv in year["days"]:
        x, y = X + w * P, Y + wd * P
        m = d[:7]
        if m != seen:
            if seen and w - last > 2 and w < 51: b += f'<text x="{x-6:.0f}" y="{H-13}">{date.fromisoformat(d):%b}</text>'; last = w
            seen = m
        b += (f'<g transform="translate({x:.1f} {y:.1f})"><use class="b" href="#f{lv}" style="animation-delay:{w*.03+wd*.02:.2f}s"/></g>' if lv
              else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="#3a3557"/>')
    css = ("text{font:12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#a8a0c6}.t{font-size:15px;font-weight:700;fill:#f4f0ff}"
           ".b{animation:b .7s ease-out backwards}@keyframes b{from{transform:scale(0) rotate(-90deg)}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    SVG.parent.mkdir(exist_ok=True)
    SVG.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{year["total"]} contributions in the last 12 months"><style>{css}</style>{b}</svg>', encoding="utf8")

if __name__ == "__main__":
    if os.environ.get("GH_TOKEN"): DATA.write_text(json.dumps(fetch(os.environ["GH_TOKEN"]), separators=(",", ":")) + "\n")
    draw(json.loads(DATA.read_text()))
