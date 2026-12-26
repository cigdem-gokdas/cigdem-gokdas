"""Draws every picture in this README as an animated SVG.

    npm i --prefix /tmp/fonts @fontsource/jetbrains-mono @fontsource/unbounded
    pip install fonttools brotli cairocffi numpy
    python tools/draw.py /tmp/fonts/node_modules/@fontsource

Text is converted to outlines, so it looks the same on every device.
"""
import math, sys, random
from html import escape
from pathlib import Path
import cairocffi as cairo
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = Path(__file__).resolve().parent.parent / "art"
BG, PANEL, LINE, ART = "#0d1117", "#0d1117", "#3a3557", "#17142a"
TXT, DIM, NIGHT = "#f4f0ff", "#a8a0c6", "#17142a"
LILAC, VIOLET, SAFFRON, AMBER, LEAF, ROSE = "#c3a9ff", "#8f6be8", "#ffb02e", "#ffb02e", "#63c390", "#f08fb8"

FONTS = {}
def font(name, w):
    if (name, w) not in FONTS:
        d = Path(sys.argv[1]) / name / "files"
        FONTS[name, w] = [(f, f.getBestCmap(), f.getGlyphSet()) for f in
            (TTFont(d / f"{name}-{s}-{w}-normal.woff2") for s in ("latin", "latin-ext", "greek") if (d / f"{name}-{s}-{w}-normal.woff2").exists())]
    return FONTS[name, w]

def fmt(v): return f"{v:.1f}".rstrip("0").rstrip(".")

def outline(s, x, y, size, name="jetbrains-mono", w=400, anchor="start"):
    fs, adv, parts = font(name, w), 0, []
    for ch in s:
        for f, cmap, gs in fs:
            if ord(ch) in cmap: break
        else: raise SystemExit(f"no glyph for {ch!r}")
        k, g = size / f["head"].unitsPerEm, gs[cmap[ord(ch)]]
        parts.append((g, k, adv, gs)); adv += g.width * k
    x -= {"start": 0, "middle": adv / 2, "end": adv}[anchor]
    d = []
    for g, k, a, gs in parts:
        p = SVGPathPen(gs, ntos=fmt); g.draw(TransformPen(p, (k, 0, 0, -k, x + a, y))); d.append(p.getCommands())
    return "".join(d), adv

def text(s, x, y, size, fill=TXT, bold=False, anchor="start", big=False, extra=""):
    d, _ = outline(s, x, y, size, "unbounded" if big else "jetbrains-mono", 500 if big else 700 if bold else 400, anchor)
    return f'<path fill="{fill}" d="{d}" {extra}/>'

def arrow(x, y, col): return f'<path d="M{x-17} {y}H{x}M{x-7} {y-7}L{x} {y}L{x-7} {y+7}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'

def width(s, size, big=False): return outline(s, 0, 0, size, "unbounded" if big else "jetbrains-mono", 500 if big else 400)[1]

def save(name, w, h, body, css="", label=""):
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}"><style>{css}{still}</style>{body}</svg>', encoding="utf8")
    print(name, (OUT / name).stat().st_size // 1024, "KB")

# ---------------------------------------------------------------- the crocus
def rgb(h): return tuple(int(h[i:i+2], 16) / 255 for i in (1, 3, 5))

def crocus(b, W=560, H=660):
    """Side view of a crocus; b goes from 0 (bud) to 1 (open)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    cx, cy = W / 2, 385
    def leaf(x0, bend, h, w):
        w = math.copysign(w, bend)
        for f, col in ((1, "#3f9a6c"), (.2, "#8fe0b4")):
            c.move_to(x0 - w * f, 655)
            c.curve_to(x0 - w * f, 655 - h * .5, x0 + bend * .35, 655 - h * .85, x0 + bend, 655 - h)
            c.curve_to(x0 + bend * .35 + w * f, 655 - h * .75, x0 + w * f, 655 - h * .4, x0 + w * f, 655)
            c.set_source_rgb(*rgb(col)); c.fill()
    for a in ((-26, -190, 270, 15), (28, 200, 255, 15), (-14, -95, 190, 13), (16, 105, 175, 13)): leaf(cx + a[0], *a[1:])
    g = cairo.LinearGradient(0, 380, 0, 650); g.add_color_stop_rgb(0, *rgb("#8f6be8")); g.add_color_stop_rgb(1, *rgb("#efe6ff"))
    c.move_to(cx - 30, 385); c.curve_to(cx - 14, 460, cx - 12, 560, cx - 12, 655); c.line_to(cx + 12, 655)
    c.curve_to(cx + 12, 560, cx + 14, 460, cx + 30, 385); c.close_path(); c.set_source(g); c.fill()
    def petal(ang, L, w, tint):
        c.save(); c.translate(cx, cy + 8); c.rotate(math.radians(ang))
        def shape():
            c.move_to(0, 0); c.curve_to(-w * .55, -L * .2, -w * 1.15, -L * .62, -w * .5, -L * .88)
            c.curve_to(-w * .25, -L * .97, -w * .1, -L * .99, 0, -L)
            c.curve_to(w * .1, -L * .99, w * .25, -L * .97, w * .5, -L * .88)
            c.curve_to(w * 1.15, -L * .62, w * .55, -L * .2, 0, 0); c.close_path()
        shape(); g = cairo.LinearGradient(-w, 0, w, 0)
        for o, col in zip((0, .28, .6, 1), tint): g.add_color_stop_rgb(o, *rgb(col))
        c.set_source(g); c.fill_preserve(); c.set_source_rgba(.07, .05, .13, 1); c.set_line_width(17); c.stroke()
        shape(); c.clip(); c.set_line_width(4)
        for v in (-.5, 0, .5):
            c.move_to(0, 0); c.curve_to(v * w * .8, -L * .3, v * w * 1.3, -L * .6, v * w * .6, -L * .93)
            c.set_source_rgba(*rgb("#5b36b8"), .75); c.stroke()
        c.restore()
    back = ("#5f3fc0", "#7a55d8", "#6d49cc", "#4c2fa3"); front = ("#8f6be8", "#d9c8ff", "#b596ff", "#7a55d8")
    for k in (-1, 1): petal(k * (6 + 19 * b), 345, 58, back)
    if b > .25:
        t = (b - .25) / .75
        for a in (-13, 0, 13):
            c.save(); c.translate(cx, cy - 30); c.rotate(math.radians(a * t)); L = 120 + 150 * t
            c.move_to(0, 0); c.line_to(0, -L); c.set_source_rgb(*rgb(SAFFRON)); c.set_line_width(19); c.set_line_cap(1); c.stroke()
            c.arc(0, -L, 20, 0, 7); c.set_source_rgb(*rgb("#ff7a2e")); c.fill(); c.restore()
    for k in (-1, 1): petal(k * (4 + 41 * b), 335, 60 + 14 * b, front)
    petal(0, 335 - 120 * b, 62 + 10 * b, front)
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, 2::-1].copy() / 255, np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, 3].copy() / 255

INK = ["#f0e8ff", "#cdb8ff", "#a988f5", "#7f5bdd", "#6243b8", "#ffb02e", "#ff7a2e", "#63c390", "#d3f5df"]
SHOWN = ["#ffffff", "#f6f1ff", "#ddd0ff", "#b49bf0", "#8468cf", "#ffb02e", "#ff7a2e", "#63c390", "#a5e6c4"]
INKV = np.array([rgb(c) for c in INK])
def ascii_cells(b, cols, rows):
    img, al = crocus(b); H, W = al.shape; out = {}
    for r in range(rows):
        for q in range(cols):
            y, x = slice(r * H // rows, (r + 1) * H // rows), slice(q * W // cols, (q + 1) * W // cols)
            a = al[y, x].mean()
            if a < .3: continue
            m = img[y, x].reshape(-1, 3)[al[y, x].ravel() > .5]
            if not len(m): continue
            v = m.mean(0); lum = v @ (.3, .55, .15)
            if lum < .16: continue
            i = int(((INKV - v) ** 2).sum(1).argmin())
            out[r, q] = (min(7, int(max(0, lum - .16) / .72 * 8)) if a > .75 else 1, i)
    return out
RAMP = ":-=+*%#@"

def flower(x, y, cols, rows, cw, ch, frames=11, step=.15):
    size = cw / .6; defs = "".join(f'<path id="g{i}" d="{outline(c, 0, 0, size, w=700)[0]}"/>' for i, c in enumerate(RAMP))
    body, css = [], "@keyframes on{from{opacity:1}to{opacity:0}}@keyframes hid{from{opacity:0}to{opacity:1}}"
    for n in range(frames):
        t = n / (frames - 1); b = 1 - (1 - t) ** 2 if n else 0
        by = {}
        for (r, q), (g, i) in ascii_cells(b, cols, rows).items(): by.setdefault(i, []).append(f'<use href="#g{g}" x="{fmt(q*cw)}" y="{fmt(r*ch)}"/>')
        gs = "".join(f'<g fill="{SHOWN[i]}">{"".join(u)}</g>' for i, u in by.items())
        if n < frames - 1:
            hold = .9 if n == 0 else step; start = 0 if n == 0 else .9 + (n - 1) * step
            css += f".f{n}{{opacity:0;animation:on {fmt2(hold)}s step-end {fmt2(start)}s}}"
        else: css += f".f{n}{{animation:hid {fmt2(.9+(n-1)*step)}s step-end}}"
        body.append(f'<g class="f{n}">{gs}</g>')
    return f'<defs>{defs}</defs><g transform="translate({x} {y})">{"".join(body)}</g>', css
def fmt2(v): return f"{v:.2f}"

def pollen(x0, x1, y0, y1, n, seed=3):
    r = random.Random(seed); out = ""
    for _ in range(n):
        out += f'<circle class="p" cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(1.1,2.4):.1f}" style="animation-delay:{r.uniform(2.6,9):.1f}s;animation-duration:{r.uniform(5,9):.1f}s"/>'
    return out, f".p{{fill:{SAFFRON};opacity:0;animation:pl 7s ease-out infinite}}@keyframes pl{{0%{{opacity:0;transform:translate(0,0)}}20%{{opacity:.9}}100%{{opacity:0;transform:translate(26px,-120px)}}}}"

def window(w, h, title):
    return (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>'
            f'<path d="M1 38H{w-1}" stroke="{LINE}" stroke-width="1.5"/>'
            + "".join(f'<circle cx="{24+i*19}" cy="20" r="5.5" fill="{c}"/>' for i, c in enumerate((ROSE, SAFFRON, LEAF)))
            + text(title, w / 2 + (20 if w < 500 else 0), 25, 13.5, DIM, anchor="middle"))

ROWS = [("study", "Mathematics, Yıldız Technical Uni."), ("roots", "Computer Engineering"),
        ("builds", "AI agents, talking avatars, voices"), ("city", "İstanbul")]

def hero(mobile=False):
    W, H = (440, 582) if mobile else (860, 336)
    cols, rows, cw, ch = 54, 34, 5.3, 8.1
    fx, fy, px, py = (77, 46, 24, 368) if mobile else (44, 50, 372, 100)
    fl, css = flower(fx, fy, cols, rows, cw, ch); po, c2 = pollen(fx + 95, fx + 200, fy + 60, fy + 130, 14); css += c2
    b = window(W, H, "cigdem@github ~ $ ./bloom") + fl + po
    css += "@keyframes up{from{opacity:0;transform:translateY(8px)}}.u{animation:up .5s ease-out backwards}@keyframes bl{50%{opacity:0}}.c{animation:bl 1.1s step-end infinite}"
    def u(i, s): return f'<g class="u" style="animation-delay:{.2+i*.15:.2f}s">{s}</g>'
    b += u(0, text("Çiğdem Gökdaş", px, py, 34 if not mobile else 32, TXT, big=True))
    f = 14.5 if not mobile else 13.4
    b += u(1, text("çiğdem", px, py + 34, f, AMBER, bold=True) + text("[chee-dem] crocus, the snow flower", px + 62, py + 34, f, DIM))
    y = py + 74
    for i, (k, v) in enumerate(ROWS):
        f = 15.5 if not mobile else 14.4
        b += u(2 + i, text(k, px, y, f, LILAC, bold=True) + text(v, px + 76, y, f)); y += 29
    b += u(7, text("$", px, y + 10, 16, LEAF, bold=True) + f'<rect class="c" x="{px+18}" y="{y-3}" width="9" height="17" fill="{TXT}"/>')
    save("hero-mobile.svg" if mobile else "hero.svg", W, H, b, css, "A white crocus blooms in a terminal beside an introduction to Çiğdem Gökdaş")

# ---------------------------------------------------------------- toolkit rose
SKILLS = [("languages", "Python, TypeScript", "Go, Dart"), ("web", "React, Three.js", "Vite, Tailwind"), ("mobile", "Flutter", "React Native"),
          ("backend", "FastAPI, Supabase", "MongoDB, SQLite"), ("knowledge", "FalkorDB, ChromaDB", "RAG, graphs"), ("AI", "MCP, Ollama", "Gemini, agents")]
def rose(cx, cy, R):
    pts = []
    for i in range(721):
        t = math.radians(i / 2) ; r = R * abs(math.cos(3 * t)); pts.append((cx + r * math.sin(t), cy - r * math.cos(t)))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
def toolkit(mobile=False):
    W, H, cx, cy, R = (440, 760, 220, 225, 150) if mobile else (860, 440, 430, 240, 150)
    b = window(W, H, "toolkit: r = |cos 3θ|")
    css = f"@keyframes dr{{from{{stroke-dashoffset:1}}}}.d{{stroke-dasharray:1;animation:dr 3s ease-in-out}}@keyframes fi{{from{{opacity:0}}}}.w{{animation:fi 1s ease-out backwards}}.o{{offset-path:path('{rose(cx,cy,R)}');animation:go 18s linear infinite}}@keyframes go{{to{{offset-distance:100%}}}}"
    for r in (50, 100, 150): b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-dasharray="2 6"/>'
    b += f'<defs><radialGradient id="pg" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{R}"><stop stop-color="{SAFFRON}" stop-opacity=".75"/><stop offset=".25" stop-color="#5b36b8" stop-opacity=".75"/><stop offset="1" stop-color="{LILAC}" stop-opacity=".6"/></radialGradient></defs>'
    b += f'<path class="w" style="animation-delay:2.2s" d="{rose(cx,cy,R)}" fill="url(#pg)"/><path class="d" pathLength="1" d="{rose(cx,cy,R)}" fill="none" stroke="{LILAC}" stroke-width="2.5"/><circle class="o" r="5" fill="{SAFFRON}"/>'
    for i, (n, l1, l2) in enumerate(SKILLS):
        t = math.radians(60 * i); tx, ty = cx + R * math.sin(t), cy - R * math.cos(t); dl = f'style="animation-delay:{.3+i*.4:.1f}s"'
        if mobile:
            b += f'<g class="w" {dl}>' + f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="12" fill="{SAFFRON}"/>' + text(str(i + 1), tx, ty + 5, 14, NIGHT, bold=True, anchor="middle")
            x, y = 28 + (i % 2) * 200, 450 + (i // 2) * 98
            b += f'<circle cx="{x+10}" cy="{y-5}" r="11" fill="{SAFFRON}"/>' + text(str(i + 1), x + 10, y, 13, NIGHT, bold=True, anchor="middle") + text(n, x + 29, y, 16, LILAC, bold=True) + text(l1, x, y + 27, 14.5) + text(l2, x, y + 48, 14.5) + "</g>"
        else:
            if i == 0: x, y, a, ln = cx + 58, 74, "start", f"M{tx:.0f} {ty:.0f}L{cx+50} 70"
            elif i == 3: x, y, a, ln = cx - 58, 392, "end", f"M{tx:.0f} {ty:.0f}L{cx-50} 388"
            else:
                rt = i in (1, 2); x, y, a = (620 if rt else 240), (142 if i in (1, 5) else 306), ("start" if rt else "end")
                ln = f"M{tx:.0f} {ty:.0f}L{x+(-10 if rt else 10)} {y-5}"
            b += f'<g class="w" {dl}><path d="{ln}" stroke="{DIM}" stroke-width="1.5"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="5" fill="{SAFFRON}"/>' + text(n, x, y, 18, LILAC, bold=True, anchor=a) + (text(f"{l1}, {l2}", x, y + 24, 14.5, anchor=a) if i in (0, 3) else text(l1, x, y + 25, 15.5, anchor=a) + text(l2, x, y + 47, 15.5, anchor=a)) + "</g>"
    save("toolkit-mobile.svg" if mobile else "toolkit.svg", W, H, b, css, "Six-petal rose curve, one petal per skill: " + "; ".join(f"{n}: {a}, {c}" for n, a, c in SKILLS))

# ---------------------------------------------------------------- project cards
def card(name, title, line, art, css="", tag="", sky=ART):
    W, H, k = 280, 170, 280 / 420
    if tag: w = width(tag, 16) + 26; art += f'<rect x="{406-w:.0f}" y="12" width="{w:.0f}" height="30" rx="15" fill="{SAFFRON}"/>' + text(tag, 406 - w / 2, 33, 16, NIGHT, bold=True, anchor="middle")
    b = (f'<defs><clipPath id="k"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="12"/></clipPath></defs><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
         f'<g clip-path="url(#k)"><g transform="scale({k:.4f})"><rect width="420" height="166" fill="{sky}"/>{art}</g><rect x="2" y="110.7" width="{W-4}" height="58" fill="{PANEL}"/></g>')
    b += text(title, 14, 135, 15, TXT, big=True) + text(line, 14, 155, 12.2, DIM) + arrow(264, 130, VIOLET)
    save(name + ".svg", W, H, b, css, f"{title}: {line}")

def cards():
    head = "M0-46C27-46 36-24 34 0C32 24 16 42 0 42C-16 42-32 24-34 0C-36-24-27-46 0-46Z"
    hair = "M-36 6C-46-36-24-58 0-58C24-58 46-36 36 6C34-16 22-30 4-32C-12-30-30-22-36 6Z"
    mesh = "".join(f'<ellipse cx="0" cy="-2" rx="{r}" ry="44" fill="none"/>' for r in (11, 23, 34)) + "".join(f'<path d="M{-w} {y}Q0 {y+9} {w} {y}" fill="none"/>' for y, w in ((-30, 24), (-14, 33), (4, 33), (20, 26)))
    a = (f'<g transform="translate(105 84) rotate(-5)"><rect x="-54" y="-68" width="108" height="134" rx="5" fill="#fff" stroke="{LINE}" stroke-width="2"/><rect x="-46" y="-60" width="92" height="100" fill="#cdb8ff"/><g transform="translate(0 -2) scale(.78)"><path d="M-46 54Q0 28 46 54Z" fill="#6243b8"/><path d="{head}" fill="#ffd9bd"/><path d="{hair}" fill="#4a2c2a"/><circle cx="-13" cy="0" r="3.4" fill="{NIGHT}"/><circle cx="13" cy="0" r="3.4" fill="{NIGHT}"/><path d="M-9 20Q0 27 9 20" stroke="{NIGHT}" stroke-width="3" fill="none"/></g></g>'
         f'<path d="M180 84H232M220 72L234 84L220 96" stroke="{SAFFRON}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<g transform="translate(312 88)"><g class="n"><path d="M-60 80Q-52 50 0 48Q52 50 60 80Z" fill="#5b36b8"/><path d="{head}" fill="#8f6be8"/><g stroke="#d9c8ff" stroke-width="1.3" opacity=".75">{mesh}</g><path d="{hair}" fill="#3a2378" stroke="{LILAC}" stroke-width="1.3"/><g class="e"><circle cx="-13" cy="0" r="4.4" fill="#fff"/><circle cx="13" cy="0" r="4.4" fill="#fff"/></g><ellipse class="m" cx="0" cy="22" rx="9" ry="6" fill="{SAFFRON}"/></g></g>')
    card("photo2avatar", "photo2avatar", "a photo becomes a talking avatar", a,
         "@keyframes m{0%,100%{transform:scale(1,.3)}30%{transform:scale(.8,1.2)}60%{transform:scale(1.1,.6)}}.m{transform-origin:0 22px;animation:m .7s ease-in-out infinite}@keyframes e{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}.e{animation:e 4s infinite}@keyframes n{50%{transform:rotate(4deg) translateY(-2px)}}.n{animation:n 5s ease-in-out infinite}")
    a, r = "", random.Random(5)
    for i in range(33):
        env = math.exp(-((i - 16) / 9) ** 2); h = 14 + 104 * env * r.uniform(.45, 1); col = SAFFRON if i in (15, 16, 17) else SHOWN[1 + abs(i - 16) // 5 if abs(i - 16) < 15 else 4]
        a += f'<rect class="v" x="{27+i*11.2:.1f}" y="{83-h/2:.1f}" width="6.4" height="{h:.0f}" rx="3.2" fill="{col}" style="animation-delay:-{r.uniform(0,2):.2f}s;animation-duration:{r.uniform(.8,1.5):.2f}s"/>'
    card("voice2avatar", "voice2avatar", "AI that chats in your own voice", a, ".v{transform-box:fill-box;transform-origin:center;animation:v 1s ease-in-out infinite alternate}@keyframes v{from{transform:scaleY(.35)}}")
    rooms = [(210, 34), (150, 52), (272, 54), (96, 76), (206, 78), (326, 80), (58, 112), (142, 108), (276, 112), (364, 114)]
    a = "".join(f'<circle cx="{r.randint(5,415)}" cy="{r.randint(5,120)}" r="1.2" fill="#a99cce"/>' for _ in range(40))
    a += '<g stroke="#4b3560" fill="none" stroke-linecap="round"><path d="M210 170V50" stroke-width="17"/>' + "".join(f'<path d="M210 {min(160,y+44)}Q{(210+x)/2:.0f} {y+34} {x} {y+15}" stroke-width="7"/>' for x, y in rooms if abs(x - 210) > 8) + '</g>'
    for i, (x, y) in enumerate(rooms):
        a += f'<path d="M{x-21} {y}L{x} {y-19}L{x+21} {y}Z" fill="{INK[2+i%3]}"/><rect x="{x-15}" y="{y}" width="30" height="21" rx="3" fill="#33264f"/><circle class="l" cx="{x}" cy="{y+10}" r="6.5" fill="{SAFFRON}" style="animation-delay:-{i*.63:.2f}s"/>'
    wing = f'<g class="wg"><ellipse cx="-7" cy="-3" rx="8" ry="4" fill="#fff" opacity=".85" transform="rotate(28 -7 -3)"/><ellipse cx="7" cy="-3" rx="8" ry="4" fill="#fff" opacity=".85" transform="rotate(-28 7 -3)"/></g><circle r="4.2" fill="{ROSE}"/><circle r="10" fill="{ROSE}" opacity=".25"/>'
    a += f'<g class="fa">{wing}</g><g class="fb">{wing}</g>'
    card("agent-office", "AI Agent Office", "ten agents as ten fairies", a,
         "@keyframes l{0%,100%{opacity:1}50%{opacity:.35}}.l{animation:l 4s ease-in-out infinite}.wg{transform:scaleY(1);animation:wg .22s linear infinite alternate}@keyframes wg{to{transform:scaleY(.4)}}.fa{transform:translate(178px,30px);animation:fa 13s ease-in-out infinite}@keyframes fa{0%,100%{transform:translate(178px,30px)}25%{transform:translate(96px,42px)}50%{transform:translate(40px,82px)}75%{transform:translate(180px,90px)}}.fb{transform:translate(300px,36px);animation:fb 11s ease-in-out infinite}@keyframes fb{0%,100%{transform:translate(300px,36px)}33%{transform:translate(380px,84px)}66%{transform:translate(240px,98px)}}", sky=NIGHT)
    sky = "M0 166V126H26V112H50V122H72V104Q92 78 112 104V120H124V60L128 46L132 60V120H150V100Q190 52 230 100V120H244V60L248 46L252 60V120H276V108H300V118H322V84H330L340 62L350 84H358V118H384V108H420V166Z"
    wins = "".join(f'<rect x="{x}" y="{y}" width="5" height="8" fill="{SAFFRON}"/>' for x, y in ((34, 126), (86, 122), (182, 118), (200, 134), (284, 126), (338, 98), (396, 126), (308, 138)))
    dots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" transform="rotate({q} {x} {y})" fill="{ROSE}"/>' for x, y, q in ((60, 150, 70), (90, 142, 80), (122, 150, 75), (154, 142, 85), (186, 152, 75), (218, 143, 85), (250, 152, 80), (282, 146, 85), (314, 154, 75), (346, 147, 80)))
    rain = "".join(f'<path class="r" d="M{r.randint(0,430)} {r.randint(-10,110)}l-5 18" style="animation-delay:-{r.random():.2f}s"/>' for _ in range(34))
    a = (f'<circle cx="352" cy="38" r="15" fill="#e9defc" opacity=".8"/><path d="{sky}" fill="#33264f"/><g stroke="#a99cce" stroke-width="1.3" opacity=".6">{rain}</g><defs><clipPath id="z"><circle class="g" cx="0" cy="0" r="40"/></clipPath></defs>'
         f'<g clip-path="url(#z)"><rect width="420" height="166" fill="#3a2a1a"/><path d="{sky}" fill="#8f6be8"/>{wins}{dots}</g><g class="g"><circle r="40" fill="none" stroke="{SAFFRON}" stroke-width="6"/><path d="M29 29L58 58" stroke="{SAFFRON}" stroke-width="10" stroke-linecap="round"/></g>')
    card("sherlockai", "SherlockAi", "solve AI cases in old İstanbul", a,
         ".g{transform:translate(190px,92px);animation:g 12s ease-in-out infinite}@keyframes g{0%,100%{transform:translate(80px,112px)}30%{transform:translate(190px,92px)}60%{transform:translate(340px,96px)}80%{transform:translate(250px,116px)}}.r{animation:r .8s linear infinite}@keyframes r{from{transform:translate(8px,-28px)}to{transform:translate(-8px,28px)}}", sky=NIGHT)
    a = "".join(f'<circle class="q" cx="210" cy="84" r="{r0}" fill="none" stroke="{LILAC}" stroke-width="2.5" style="animation-delay:-{i*1.33:.2f}s"/>' for i, r0 in enumerate((44, 44, 44)))
    a += f'<rect x="176" y="24" width="68" height="120" rx="13" fill="{PANEL}" stroke="{LILAC}" stroke-width="3"/><path class="h" d="M210 104C184 86 188 64 201 64C207 64 210 70 210 73C210 70 213 64 219 64C232 64 236 86 210 104Z" fill="{ROSE}"/>'
    for i, (x, y, s) in enumerate(((22, 28, "Where was I?"), (268, 64, "Making tea."), (22, 100, "My pills?"), (268, 122, "Taken at 9."))):
        w = width(s, 13.5) + 22; c = "#33264f" if x < 200 else "#5b36b8"
        a += f'<g class="t{i}"><rect x="{x}" y="{y-20}" width="{w:.0f}" height="30" rx="15" fill="{c}"/>{text(s, x+11, y, 13.5)}</g>'
    card("myosa", "Myosa", "a voice companion for Alzheimer's", a,
         "@keyframes q{from{transform:scale(1);opacity:.7}to{transform:scale(3.4);opacity:0}}.q{transform-origin:210px 84px;animation:q 4s linear infinite}@keyframes h{0%,100%{transform:scale(1)}12%{transform:scale(1.14)}24%{transform:scale(1)}}.h{transform-origin:210px 84px;animation:h 1.4s infinite}" + "".join(f".t{i}{{animation:t{i} 9s infinite}}@keyframes t{i}{{0%,{4+i*14}%{{opacity:0}}{8+i*14}%,94%{{opacity:1}}100%{{opacity:0}}}}" for i in range(4)))
    curve = "M30 138C80 130 100 96 140 104S200 60 240 72S320 34 392 48"; twin = "M30 146C80 142 104 112 140 116S200 76 240 84S320 48 392 58"
    a = "".join(f'<path d="M30 {y}H392" stroke="{LINE}" stroke-dasharray="2 7"/>' for y in (40, 72, 104, 136))
    a += f'<path class="d" pathLength="1" d="{curve}" fill="none" stroke="{SAFFRON}" stroke-width="4.5" stroke-linecap="round"/><path class="d d2" pathLength="1" d="{twin}" fill="none" stroke="{LILAC}" stroke-width="4.5" stroke-linecap="round" opacity=".85"/>'
    a += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{SAFFRON}" stroke-width="3"/>' for x, y in ((140, 104), (240, 72)))
    a += text("student", 34, 34, 14, AMBER, bold=True) + text("digital twin", 110, 34, 14, LILAC, bold=True)
    card("isleyen", "İşleyen", "an exam twin for each student", a, ".d{stroke-dasharray:1;animation:d 7s ease-in-out infinite}.d2{animation-delay:.35s}@keyframes d{0%{stroke-dashoffset:1}45%,100%{stroke-dashoffset:0}}", "2nd place")
    a, y = "", 104
    for i in range(24):
        o = y; y = max(40, min(128, y + r.uniform(-19, 15))); up = y < o; t, h = min(o, y), max(5, abs(o - y))
        a += f'<g class="k" style="animation-delay:{i*.09:.2f}s"><path d="M{35+i*15} {t-9:.0f}V{t+h+9:.0f}" stroke="{LEAF if up else ROSE}" stroke-width="1.8"/><rect x="{30+i*15}" y="{t:.0f}" width="10" height="{h:.0f}" rx="1.5" fill="{LEAF if up else ROSE}"/></g>'
    a += f'<path d="M20 146H400" stroke="{SAFFRON}" stroke-width="2.5" stroke-dasharray="9 6"/>' + text("risk limit", 398, 160, 12.5, AMBER, bold=True, anchor="end")
    card("aura", "AURA", "AI proposes, fixed rules decide", a, ".k{animation:k .4s ease-out backwards}@keyframes k{from{opacity:0;transform:translateY(12px)}}")
    shirt = "M-24-22L-9-30Q0-20 9-30L24-22L34-4L22 3L20-4V32H-20V-4L-22 3L-34-4Z"
    trous = "M-17-30H17L21 32H5L0-6L-5 32H-21Z"; dress = "M-13-32L-6-22H6L13-32L15-8L28 32H-28L-15-8Z"
    a = f'<path d="M30 30H390" stroke="{DIM}" stroke-width="5" stroke-linecap="round"/>'
    for i, (sh, c) in enumerate(((shirt, LILAC), (trous, "#6243b8"), (dress, ROSE), (shirt, SAFFRON), (trous, LEAF))):
        x = 66 + i * 72; a += f'<g style="transform-origin:{x}px 30px;animation-delay:-{i*.7:.1f}s" class="b"><path d="M{x} 26V44L{x-20} 58H{x+20}L{x} 44" fill="none" stroke="{DIM}" stroke-width="2.5" stroke-linejoin="round"/><path transform="translate({x} 90)" d="{sh}" fill="{c}"/></g>'
    a += f'<rect class="x" x="28" y="44" width="76" height="92" rx="9" fill="none" stroke="{TXT}" stroke-width="3" stroke-dasharray="16 9"/>'
    card("ne-giysem", "Ne Giysem?", "an AI that picks your outfit", a, ".b{animation:b 4s ease-in-out infinite}@keyframes b{0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}}.x{animation:x 8s infinite}@keyframes x{0%,18%,100%{transform:translateX(0)}25%,43%{transform:translateX(216px)}50%,68%{transform:translateX(144px)}75%,93%{transform:translateX(288px)}}")

NOTES = [("Machines with a face", "I build avatars that talk,", "voices that sound like you", "and teams of AI agents."),
         ("Math underneath", "I study mathematics. The", "flower below is one line of", "it: r = |cos 3θ|"),
         ("Built in a weekend", "Hackathons: an Alzheimer's", "companion, a trading agent,", "an exam twin (2nd place)."),
         ("Open source", "I wrote Turkish lip-sync for", "TalkingHead, an open-source", "talking 3D head.")]
def about(mobile=False):
    W, H = (440, 706) if mobile else (860, 372); b = window(W, H, "cat about.txt")
    css = "@keyframes m{0%,100%{transform:scale(1,.3)}40%{transform:scale(1,1.2)}}.m{transform-box:fill-box;transform-origin:center;animation:m .8s ease-in-out infinite}@keyframes w{from{opacity:.15}}.w{animation:w .8s ease-in-out infinite alternate}@keyframes r{to{transform:rotate(360deg)}}.r{animation:r 24s linear infinite}@keyframes s{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.s{transform-origin:0 -44px;animation:s 3s ease-in-out infinite}@keyframes b{50%{transform:translateY(-5px)}}.b{animation:b 3s ease-in-out infinite}"
    head = f'<path d="M-30-6C-38-34-20-50 0-50C20-50 38-34 30-6Z" fill="#5a3fb0"/><path d="M0-40C22-40 28-20 27 0C25 18 13 32 0 32C-13 32-25 18-27 0C-28-20-22-40 0-40Z" fill="{VIOLET}"/><path d="M-28-6C-22-24-8-30 4-31C16-28 24-20 28-6C30-34 16-46 0-46C-16-46-30-34-28-6Z" fill="#5a3fb0"/><circle cx="-10" cy="0" r="3.6" fill="#fff"/><circle cx="10" cy="0" r="3.6" fill="#fff"/><ellipse class="m" cy="17" rx="7" ry="5" fill="{SAFFRON}"/>'
    waves = "".join(f'<path class="w" style="animation-delay:{i*.2}s" d="M{34+i*9} {-6-i*5}Q{40+i*11} 8 {34+i*9} {22+i*5}" fill="none" stroke="{SAFFRON}" stroke-width="4" stroke-linecap="round"/>' for i in range(2))
    ro = f'<g class="r"><path d="{rose(0,0,46)}" fill="{VIOLET}" fill-opacity=".35" stroke="{LILAC}" stroke-width="2.5"/><circle r="5" fill="{SAFFRON}"/></g>'
    medal = f'<g class="s"><path d="M-22-46L-6-4H8L-6-46ZM22-46L6-4H-8L6-46Z" fill="{VIOLET}"/><circle cy="14" r="26" fill="{SAFFRON}"/><circle cy="14" r="19" fill="none" stroke="#fff" stroke-width="2.5"/>' + text("2", 0, 23, 24, NIGHT, big=True, anchor="middle") + "</g>"
    bub = f'<g class="b"><path d="M-44-32H44Q52-32 52-24V12Q52 20 44 20H4L-14 40V20H-44Q-52 20-52 12V-24Q-52-32-44-32Z" fill="{VIOLET}"/>' + text("Merhaba!", 0, -1, 17.5, "#fff", bold=True, anchor="middle") + "</g>"
    for i, ((t, *ls), ic) in enumerate(zip(NOTES, (head + waves, ro, medal, bub))):
        x, y = (20, 56 + i * 160) if mobile else (22 + (i % 2) * 412, 58 + (i // 2) * 152); w = 400 if mobile else 402
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{146 if mobile else 140}" rx="12" fill="{ART}"/><g transform="translate({x+66} {y+74})">{ic}</g>' + text(t, x + 138, y + 36, 16, big=True)
        for k, l in enumerate(ls): b += text(l, x + 138, y + 64 + k * 23, 14.5, DIM)
    save("about-mobile.svg" if mobile else "about.svg", W, H, b, css, " ".join(" ".join(n) + "." for n in NOTES))

def talkinghead():
    h = f'<g class="n"><path d="M-66 92Q-58 52 0 50Q58 52 66 92Z" fill="#5b36b8"/><path d="M-44 6C-50-44-26-64 0-64C26-64 50-44 44 6L40 30H-40Z" fill="#5a3fb0"/><path d="M0-48C28-48 36-24 34 0C32 26 16 44 0 44C-16 44-32 26-34 0C-36-24-28-48 0-48Z" fill="#a988f5"/><path d="M-36-8C-30-32-8-38 6-40C22-36 32-26 36-8C38-42 20-56 0-56C-20-56-38-42-36-8Z" fill="#5a3fb0"/><circle cx="-13" cy="-2" r="4.6" fill="{NIGHT}"/><circle cx="13" cy="-2" r="4.6" fill="{NIGHT}"/><ellipse class="m" cy="22" rx="10" ry="7" fill="{NIGHT}"/></g>'
    a = f'<g transform="translate(120 78)">{h}</g>'
    for i, (w, x, y) in enumerate((("Merhaba!", 210, 34), ("Nasılsın?", 236, 78), ("Görüşürüz!", 210, 122))):
        ww = width(w, 19) + 30; a += f'<g class="t" style="animation-delay:{i*.9:.1f}s"><rect x="{x}" y="{y-22}" width="{ww:.0f}" height="36" rx="18" fill="{("#5b36b8", "#33264f", "#5b36b8")[i]}"/>{text(w, x+15, y+3, 19)}</g>'
    card("talkinghead", "TalkingHead", "Turkish lip-sync for a 3D head", a, "@keyframes m{0%,100%{transform:scale(1,.3)}35%{transform:scale(.75,1.2)}65%{transform:scale(1.1,.6)}}.m{transform-box:fill-box;transform-origin:center;animation:m .7s ease-in-out infinite}@keyframes n{50%{transform:rotate(3deg)}}.n{animation:n 4s ease-in-out infinite}@keyframes t{0%{opacity:0}8%,88%{opacity:1}100%{opacity:0}}.t{animation:t 7s infinite}")

def buttons():
    icons = {"portfolio": f'<path d="M20 34L34 20L48 34M25 31V48H43V31" fill="none" stroke="{SAFFRON}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>',
             "linkedin": f'<circle cx="34" cy="26" r="7" fill="{SAFFRON}"/><path d="M20 47Q21 36 34 36T48 47Z" fill="{SAFFRON}"/>',
             "email": f'<rect x="19" y="23" width="30" height="22" rx="3" fill="none" stroke="{SAFFRON}" stroke-width="3.5"/><path d="M20 25L34 36L48 25" fill="none" stroke="{SAFFRON}" stroke-width="3.5"/>'}
    for k, l in (("portfolio", "Portfolio"), ("linkedin", "LinkedIn"), ("email", "Email")):
        save(f"{k}.svg", 270, 68, f'<rect x="1.5" y="1.5" width="267" height="65" rx="32.5" fill="{PANEL}" stroke="{VIOLET}" stroke-width="2.5"/>{icons[k]}{text(l, 64, 41, 18, big=True)}' + arrow(246, 34, VIOLET), "", l)
    save("plant.svg", 420, 72, f'<rect class="z" x="3" y="3" width="414" height="66" rx="33" fill="{SAFFRON}"/><g transform="translate(46 52)"><path d="M0 4V-14" stroke="#2f7a54" stroke-width="4"/><path d="M0-10C-16-18-14-32-10-36C-6-32-3-30 0-36C3-30 6-32 10-36C14-32 16-18 0-10Z" fill="#6243b8"/></g>' + text("Plant a crocus here", 78, 43, 19, NIGHT, big=True) + arrow(394, 36, NIGHT), "@keyframes z{50%{opacity:.82}}.z{animation:z 2.4s ease-in-out infinite}", "Plant a crocus in the garden")

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero(); hero(True); about(); about(True); toolkit(); toolkit(True); cards(); talkinghead(); buttons()
