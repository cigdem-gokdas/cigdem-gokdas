"""Draws the pictures of my profile: python3 tools/readme_art.py"""
import math, os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
from readme_style import *
from readmath.maths import Scene, bezier, box, circle, ellipse, leaf, polygon, segment


def petal(L, w): return (leaf(L, w * 2) | leaf(L * .8, w * 2.1).move(0, L * .16)).blend(ellipse(w * .92, L * .25, 0, L * .6), .06)


def crocus(t=1, h=1):
    """Cigdem is the Turkish word for crocus. t: bud to open. h: how far the stem has grown."""
    s = Scene((-1, -1.02, 1, .98), gap=.045); by = -1.0 + .7 * h; b = (0, by); k0 = .45 + .55 * h
    for x, bend, top in ((-.1, -.84, -.12), (.1, .86, -.18), (-.07, -.5, -.36), (.07, .54, -.42)):
        top = -1 + (top + 1) * h; s.put(bezier((x, -1.08), (x + bend * .15, -1.08 + .48 * h), (bend * k0, top), .055, .025), 3, .05, gap=.02)
    s.put(bezier((0, -1.08), (0, by - .3), (0, by + .1), .055, .09), 3, .08)
    size = lambda p: p.scale(k0)
    for k in (-1, 1): s.put(size(petal(1.2, .19)).turn(k * (3 + 15 * t)).move(*b), 2, .16)
    if t > .3:
        q = (t - .3) / .7
        for a, L in ((-9, .98), (9, .98), (0, 1.08)):
            L = (.5 + (L - .5) * q) * k0; x, y = -math.sin(math.radians(a * q)) * L, by + math.cos(math.radians(a * q)) * L
            s.put(segment(0, by + .3 * k0, x, y, .03), 1, .05, gap=.015); s.put(ellipse(.05, .085, x, y), 1, .07, gap=.015)
    for k in (-1, 1): s.put(size(petal(1.2, .23)).turn(k * (3 + 37 * t)).move(*b), 0, .2)
    s.put(size(petal(1.12 - .3 * t, .21)).move(*b), 0, .18)
    return s


def path(s):
    """My path, as one flower that keeps growing."""
    night(s); step = [("2024", "Computer engineering", "İstinye University", .0, .12), ("2025", "42 İstanbul", "four weeks of C", 0, .45), ("Summer 2026", "Software internship", "İşler Teknoloji", .4, .75), ("Now", "Mathematics", "Yıldız Technical", 1, 1)]
    for i, (when, what, where, t, h) in enumerate(step):
        if s.mobile: b = (20, 14 + i * 172, 170, 164); tx, ty_, a, lim = 206, b[1] + 74, "start", 214
        else: b = (22 + i * 206, 14, 198, 200); tx, ty_, a, lim = b[0] + 99, 246, "middle", 196
        c, floor = b[0] + b[2] / 2, b[1] + b[3] - 12
        s.path([(c - b[2] * .12, b[1] - 14), (c + b[2] * .12, b[1] - 14), (c + b[2] * .42, floor), (c - b[2] * .42, floor)], LAMP, close=True, opacity=.1)
        s.path([(c + b[2] * .44 * math.cos(j * math.pi / 20), floor + 7 * math.sin(j * math.pi / 20)) for j in range(40)], LAMP, close=True, opacity=.16)
        with s.group(**s.rise(i * 3)): M.draw_halftone(s, crocus(t, h), (b[0] + 14, b[1] + 4, b[2] - 28, b[3] - 12), cell=3.9, colors=INKS, paper=NIGHT)
        s.text(when, tx, ty_, 14, SAFFRON[0], "bold", a, on=NIGHT); s.text(what, tx, ty_ + 25, 17, CREAM, "bold", a, limit=lim, on=NIGHT); s.text(where, tx, ty_ + 48, 14, LILAC, "body", a, limit=lim, on=NIGHT)


STACK = {"Languages": ["Python", "TypeScript", "JavaScript", "Dart", "Go", "C", "C++"],
         "Mobile": ["Flutter", "React Native", "Expo"],
         "Web and backend": ["Node.js", "Express", "FastAPI", "Tailwind CSS"],
         "AI": ["AI agents", "MCP", "Claude Agent SDK", "Gemini API", "Ollama", "RAG"],
         "Data": ["PostgreSQL", "Prisma", "Supabase", "MongoDB", "SQLite", "FalkorDB"],
         "Tools": ["Git", "Docker", "Firebase", "Vercel", "Playwright"]}


def stack(s):
    """What I build with, grouped by job."""
    night(s); s.text("Tech stack", 28, 50, 26, CREAM, "display", on=NIGHT)
    cols = 1 if s.mobile else 2; w = (s.w - 56 - 36 * (cols - 1)) / cols; ys = [84] * cols
    for i, (group, names) in enumerate(STACK.items()):
        c = i % cols; x0 = 28 + c * (w + 36); y = ys[c]
        with s.group(**s.rise(i)):
            s.text(group, x0, y + 12, 14, SAFFRON[0], "bold", on=NIGHT); x, y = x0, y + 24
            for n in names:
                pw = s.width(n, 15) + 24
                if x + pw > x0 + w: x, y = x0, y + 38
                s.rect(x, y, pw, 30, "#2a1c50", 15, "#6d5aa8", 1); s.text(n, x + 12, y + 20, 15, CREAM, on="#2a1c50"); x += pw + 8
        ys[c] = y + 30 + 24
        if c == cols - 1: ys = [max(ys)] * cols
    s.bottom = max(ys)


ABOUT = (("Now", "I moved from computer engineering to mathematics for AI. On the mobile team of SKY LAB, my university's computer science club."),
         ("On the way", "Second place at a Google Developer Group campus hackathon. A health app accepted for pre-incubation. Turkish lip-sync for an open-source 3D avatar library."),
         ("Looking for", "A place to make things, learn and grow: an internship, a job or a hackathon team."))


def about(s):
    night(s); n = 1 if s.mobile else 3; w = (s.w - 56 - 32 * (n - 1)) / n; low = y = 40
    for i, (head, line) in enumerate(ABOUT):
        x = 28 + (i % n) * (w + 32)
        if i and n == 1: y = low + 22
        s.text(head, x, y, 18, SAFFRON[0], "bold", on=NIGHT); yy = y + 28
        for ln in ty.wrap(line, 15, s.face("body"), w): s.text(ln, x, yy, 15, CREAM, on=NIGHT); yy += 23
        low = max(low, yy)
    for ln in ty.wrap("Away from the screen: yoga and anything creative.", 14, s.face("body"), s.w - 56): s.text(ln, 28, low + 18, 14, LILAC, on=NIGHT); low += 20
    s.bottom = low + 14


def link(name, url):
    def draw(s):
        s.rect(0, 0, s.w, s.h, NIGHT, 22); s.text(name, s.w / 2, 28, 16, CREAM, "bold", "middle", on=NIGHT)
    return f'<a href="{url}">{save(draw, name.lower(), (160, 44), None, name)}</a>'


P = [save(hero("Çiğdem Gökdaş", "I study mathematics and build AI agents and mobile apps.", crocus, "çiğdem is Turkish for crocus", frames=5), "hero", (860, 300), (440, 506),
          "Çiğdem Gökdaş. I study mathematics and build AI agents and mobile apps. Çiğdem is Turkish for crocus, and a violet crocus opens on a stage under a spotlight."),
     save(stack, "stack", (860, 436), (440, 698), "Tech stack. " + " ".join(f"{k}: {', '.join(v)}." for k, v in STACK.items())),
     save(path, "path", (860, 312), (440, 706), "My path, as a crocus that grows. 2024: computer engineering at İstinye University. 2025: 42 İstanbul, four weeks of C. Summer 2026: software internship at İşler Teknoloji. Now: mathematics at Yıldız Technical University."),
     save(about, "about", (860, 248), (440, 450), " ".join(f"{k}: {v}" for k, v in ABOUT) + " Away from the screen: yoga and anything creative."),
     link("LinkedIn", "https://www.linkedin.com/in/cigdemgokdas") + " " + link("Portfolio", "https://cigdem-gokdas.github.io/cigdem-portfolyo/")]
Path("README.md").write_text("\n\n".join(P) + "\n", encoding="utf-8")
