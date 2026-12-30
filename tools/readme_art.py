"""Draws the pictures of my profile: python3 tools/readme_art.py"""
import math, os, re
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
    step = [("2024", "Computer engineering", "İstinye University", .0, .12), ("2025", "42 İstanbul", "four weeks of C", 0, .45), ("Summer 2026", "Software internship", "İşler Teknoloji", .4, .75), ("Now", "Mathematics", "Yıldız Technical", 1, 1)]
    for i, (when, what, where, t, h) in enumerate(step):
        if s.mobile: b = (4, 4 + i * 172, 170, 164); tx, y, a, lim = 196, b[1] + 74, "start", 240
        else: b = (8 + i * 215, 4, 198, 200); tx, y, a, lim = b[0] + 99, 232, "middle", 206
        dots(s, lambda _, t=t, h=h: crocus(t, h), (b[0] + 10, b[1], b[2] - 20, b[3]), FLOWER, cell=3.7)
        say(s, when, tx, y, 14, "glow", "bold", a); say(s, what, tx, y + 25, 17, "ink", "bold", a, limit=lim); say(s, where, tx, y + 48, 14, "dim", "body", a, limit=lim)


STACK = {"Languages": ["Python", "TypeScript", "JavaScript", "Dart", "Go", "C", "C++"],
         "Mobile": ["Flutter", "React Native", "Expo"],
         "Web and backend": ["Node.js", "Express", "FastAPI", "Tailwind CSS"],
         "AI": ["AI agents", "MCP", "Claude Agent SDK", "Gemini API", "Ollama", "RAG"],
         "Data": ["PostgreSQL", "Prisma", "Supabase", "MongoDB", "SQLite", "FalkorDB"],
         "Tools": ["Git", "Docker", "Firebase", "Vercel", "Playwright"]}


ICON = dict(zip(STACK, ("laptop", "phone", "browser", "spark", "data", "gear")))


def stack(s):
    """What I build with, grouped by job: a small drawing and plain words."""
    say(s, "Tech stack", 4, 34, 28, "ink", "display"); cols = 1 if s.mobile else 2; w = s.w / cols
    for i, (group, names) in enumerate(STACK.items()):
        x, y = (i % cols) * w, 62 + (i // cols) * 112
        thing(s, ICON[group], x + 40, y + 44, 1.1); say(s, group, x + 92, y + 22, 15, "glow", "bold")
        for j, ln in enumerate(ty.wrap(" · ".join(names), 17, s.face("body"), w - 104)): say(s, ln.strip(" ·"), x + 92, y + 48 + j * 25, 17)


ABOUT = (("Now", "I moved from computer engineering to mathematics for AI. On the mobile team of SKY LAB, my university's computer science club."),
         ("On the way", "Second place at a Google Developer Group campus hackathon. A health app accepted for pre-incubation. Turkish lip-sync for an open-source 3D avatar library."),
         ("Looking for", "A place to make things, learn and grow: an internship, a job or a hackathon team."))


def about(s):
    n = 1 if s.mobile else 3; w = (s.w - 8 - 36 * (n - 1)) / n; y = low = 4
    for i, ((head, line), icon) in enumerate(zip(ABOUT, ("book", "medal", "chat"))):
        x = 4 + (i % n) * (w + 36)
        if i and n == 1: y = low + 14
        thing(s, icon, x + 27, y + 32, .9); say(s, head, x + 68, y + 38, 19, "ink", "bold"); yy = y + 88
        for ln in ty.wrap(line, 16, s.face("body"), w): say(s, ln, x, yy, 16, "dim"); yy += 24
        low = max(low, yy)
    for ln in ty.wrap("Away from the screen: yoga and anything creative.", 14, s.face("body"), s.w - 8): say(s, ln, 4, low + 18, 14, "glow"); low += 20


G = "https://github.com/cigdem-gokdas/"
PROJECTS = (("AI", "statue", "photo2avatar", "One photo in, a talking 3D avatar out. It differs 1.1 to 3.2% from the photo."),
            ("AI", "sound", "voice2avatar", "Reads aloud and talks back, in my own voice. The first sound comes after 0.3 s."),
            ("Mobile", "phone", "MOBA-waffle", "A waffle game in Flutter. 187 tests pass."),
            ("Mobile", "chat", "Etkinlikler", "Campus events in Flutter and Supabase. 230 tests pass."),
            ("Tools", "scissors", "talk2reel", "Cuts talking videos on my Mac. 1 ms between picture and sound."),
            ("Tools", "ruler", "dieline", "New artwork on an old carton die. The die moves 0.0000 mm in my tests."))


def projects():
    """My projects by field, each with one measured result and a link to the page that shows how it was measured."""
    tags = []
    for group, icon, name, line in PROJECTS:
        def draw(s):
            thing(s, icon, 40, 56, 1.1); say(s, group, 92, 24, 15, "glow", "bold"); say(s, name, 92, 48, 18, "ink", "bold")
            for i, ln in enumerate(ty.wrap(line, 15, s.face("body"), 318)): say(s, ln, 92, 72 + i * 21, 15, "dim")
        tags.append(f'<a href="{G}{name}">' + re.sub(r"\s*\n\s*", "", save(draw, "project-" + name.lower(), (420, 130), None, f"{group}, {name}. {line}")) + "</a>")
    return " ".join(tags)


def link(name, icon, url):
    def draw(s): thing(s, icon, 24, 23, .62); say(s, name, 52, 29, 17, "ink", "bold")
    return f'<a href="{url}">' + re.sub(r"\s*\n\s*", "", save(draw, name.lower(), (150, 46), None, name)) + "</a>"


P = [save(hero("Çiğdem Gökdaş", "", crocus, "çiğdem is Turkish for crocus", frames=5, inks=FLOWER), "hero", (860, 300), (440, 480),
          "Çiğdem Gökdaş. Çiğdem is Turkish for crocus, and a violet crocus opens."),
     save(stack, "stack", (860, 400), (440, 740), "Tech stack. " + " ".join(f"{k}: {', '.join(v)}." for k, v in STACK.items())),
     save(lambda s: say(s, "Projects", 4, 34, 28, "ink", "display"), "projects", (860, 48), (440, 48), "Projects"),
     projects(),
     save(path, "path", (860, 290), (440, 690), "My path, as a crocus that grows. 2024: computer engineering at İstinye University. 2025: 42 İstanbul, four weeks of C. Summer 2026: software internship at İşler Teknoloji. Now: mathematics at Yıldız Technical University."),
     save(about, "about", (860, 270), (440, 530), " ".join(f"{k}: {v}" for k, v in ABOUT) + " Away from the screen: yoga and anything creative."),
     link("LinkedIn", "chat", "https://www.linkedin.com/in/cigdemgokdas") + " " + link("Portfolio", "house", "https://cigdem-gokdas.github.io/cigdem-portfolyo/")]
Path("README.md").write_text("\n\n".join(P) + "\n", encoding="utf-8")
