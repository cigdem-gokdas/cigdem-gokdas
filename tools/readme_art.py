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


def glass(t=1):
    s = Scene((-1, -1, 1, 1), gap=.03)
    s.put(segment(.2, -.16, .62, -.78, .1), 2, .1); s.put(circle(.56, -.12, .28), 1, .1); s.put(circle(.42, -.12, .28), 6, shade=1, gap=.02)
    for i, r in enumerate((.34, .26, .18, .1)): s.put(ellipse(r * .8, r, -.12, .28).shell(.026) - box(.2, .12, -.12 + (.2 if i % 2 else -.2), .28 - r, 0), 5, shade=.9, gap=0)
    return s


def fairy(t=1):
    s = Scene((-1, -1, 1, 1), gap=.03)
    for k in (-1, 1):
        s.put(petal(.78, .2).turn(k * 58).move(0, -.02), 0, .14); s.put(petal(.56, .16).turn(k * 112).move(0, -.06), 2, .12)
    s.put(polygon([(-.09, .08), (.09, .08), (.36, -.66), (.16, -.6), (0, -.7), (-.16, -.6), (-.36, -.66)], .03), 1, .14)
    s.put(segment(-.09, -.66, -.11, -.92, .03), 4, .05); s.put(segment(.09, -.66, .11, -.92, .03), 4, .05)
    s.put(bezier((.08, .02), (.34, -.06), (.52, .2), .035), 4, .05); s.put(circle(.25, 0, .4), 2, .1); s.put(circle(.11, 0, .7), 2, .08); s.put(ellipse(.19, .2, 0, .3), 4, .14); s.put(circle(.028, .075, .3).mirror(), 5, shade=1, gap=0); s.put(bezier((-.06, .2), (0, .165), (.06, .2), .014), 5, shade=1, gap=0)
    s.put(segment(.5, .14, .62, .42, .018), 6, shade=1, gap=.01); s.put(polygon([(.66 + (.15 if i % 2 == 0 else .06) * math.sin(i * math.pi / 5), .55 + (.15 if i % 2 == 0 else .06) * math.cos(i * math.pi / 5)) for i in range(10)], .01), 1, shade=1, gap=.015)
    return s


def film(t=1):
    s = Scene((-1, -1, 1, 1), gap=.025)
    s.put(box(1.36, .86, 0, -.34, .05), 2, .3)
    s.put(polygon([(-.14, -.1), (-.14, -.58), (.3, -.34)], .03), 1, shade=1)
    for tilt, y in ((0, .19), (17, .44)):
        bar = lambda sh: sh.turn(tilt).move(-.1 * (tilt > 0) , y)
        s.put(bar(box(1.36, .2, 0, 0, .02)), 6, shade=1, gap=.02)
        for i in range(4): x = -.5 + i * .34; s.put(bar(polygon([(x - .1, -.1), (x + .04, -.1), (x + .14, .1), (x, .1)])), 5, shade=.95, gap=0)
    return s


def palette(t=1):
    s = Scene((-1, -1, 1, 1), gap=.03)
    s.put(ellipse(.78, .58, 0, -.2) - circle(.13, .34, -.42), 4, .24)
    for x, y, c in ((-.46, -.2, 1), (-.26, .06, 0), (.06, .14, 3), (.38, .02, 6), (-.3, -.46, 2)): s.put(circle(.115, x, y), c, .07, gap=.02)
    s.put(segment(.02, -.3, .62, .66, .035), 2, .05); s.put(leaf(.32, .17).turn(-32).move(.6, .62), 1, .07)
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


def loves(s):
    night(s)
    for i, (make, name) in enumerate(((glass, "detective stories"), (fairy, "fairy tales"), (film, "film"), (palette, "art"))):
        b = (14 + (i % 2) * 210, 6 + (i // 2) * 226, 202, 190) if s.mobile else (22 + i * 206, 8, 198, 196)
        c, floor = b[0] + b[2] / 2, b[1] + b[3] - 12
        s.path([(c + b[2] * .42 * math.cos(j * math.pi / 20), floor + 8 * math.sin(j * math.pi / 20)) for j in range(40)], LAMP, close=True, opacity=.16)
        with s.group(**s.rise(i * 2)): M.draw_halftone(s, make(), (b[0] + 12, b[1] + 6, b[2] - 24, b[3] - 18), cell=3.9, colors=INKS, paper=NIGHT)
        s.text(name, c, b[1] + b[3] + 20, 15, CREAM, "body", "middle", on=NIGHT)


P = {}
P["hero"] = save(hero("Çiğdem Gökdaş", "I study mathematics and build AI agents and mobile apps.", crocus, "çiğdem is Turkish for crocus", frames=5), "hero", (860, 300), (440, 506),
                 "Çiğdem Gökdaş. I study mathematics and build AI agents and mobile apps. Çiğdem is Turkish for crocus, and a violet crocus opens on a stage under a spotlight.")
P["path"] = save(path, "path", (860, 312), (440, 706), "My path, as a crocus that grows. 2024: computer engineering at İstinye University. 2025: 42 İstanbul, four weeks of C. Summer 2026: software internship at İşler Teknoloji. Now: mathematics at Yıldız Technical University.")
P["loves"] = save(loves, "loves", (860, 246), (440, 462), "Four small stages: a magnifying glass over a fingerprint for detective stories, a fairy with a star wand for fairy tales, a clapperboard for film, a painter's palette for art.")

Path("README.md").write_text(f"""{P["hero"]}

I spent two years in computer engineering, then moved to mathematics. AI is the reason: mathematics is its language.

{P["path"]}

**Now** I study mathematics in İstanbul and I am on the mobile team of SKY LAB, my university's computer science club.

**On the way** I came second at a Google Developer Group campus hackathon, got a health app into a pre-incubation programme, and gave an open-source 3D avatar library [its Turkish lip-sync](https://github.com/met4citizen/TalkingHead/pull/179).

{P["loves"]}

**Away from work** I love detective stories, fairy tales, film, flowers and anything made with imagination. Every picture on this page is drawn with code and mathematics.

**I am looking for** a place where I can make things, learn and grow: an internship, a job or a hackathon team. Write to me on [LinkedIn](https://www.linkedin.com/in/cigdemgokdas) in Turkish or English. There is more in my [portfolio](https://cigdem-gokdas.github.io/cigdem-portfolyo/).
""", encoding="utf-8")
