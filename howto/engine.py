"""The car engine: tube, piston, crankshaft, valves, four cylinders, cooling, gearbox and the jeep it drives."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Vector
import world
from look import *
from train import Part, _cloud, along, ease, lerp, place, ramp

A, L = .30, .78                       # crank arm, connecting rod
HEAD = 1.40                           # underside of the lid; the crankshaft is at 0
HOME = Vector((0, -7.5, 1.78))        # where the engine stands
GAP = .95                             # distance between two cylinders
PH = (0, math.pi, -math.pi, 0)        # crank position of each cylinder
OFF = (0, math.pi, -math.pi, -2 * math.pi)   # its place in the four steps: they fire 1, 3, 4, 2
TAU = 2 * math.pi


def pin(th): return A * math.cos(th) + math.sqrt(L * L - (A * math.sin(th)) ** 2)   # height of the piston pin


def driver(par, at):
    """The little mechanic. -> part, head, arm"""
    P = Part(par, at); D = P.e; skin, blue, scarf = mat("#8a5636"), mat("#28406e"), mat("#e8543a"); d = lambda bm, m, at=(0, 0, 0), sm=True, p=None: P.add(bm, m, at, smooth=sm, parent=p)
    d(cyl(.26, .62, "z", 20, r2=.19, bev=.05), blue, (0, 0, .35)); d(ringm(.2, .1, .12, "z", 20), scarf, (0, 0, .68)); d(box(.3, .06, .1, .02, at=(-.24, .05, .64)), scarf)
    H = empty("head", D, (0, 0, .94)); h = lambda bm, m, at=(0, 0, 0): d(bm, m, at, True, H)
    h(ball(.27, sq=(1, .95, 1)), skin); h(cyl(.285, .16, "z", 24, bev=.05), mat("#f0b429"), (0, 0, .16)); h(cyl(.3, .03, "z", 24), blue, (.12, 0, .09))
    for s in (-1, 1): h(ball(.045, sq=(.6, 1, 1.25), sub=2), mat("#1d1a1c"), (.25, s * .1, .01)); h(ball(.05, sub=2), skin, (-.02, s * .26, -.02))
    h(ball(.035, sub=2), mat("#7a4a2e"), (.285, 0, -.05)); h(box(.02, .12, .025, .008), mat("#f7efe4"), (.243, 0, -.12)); arms = []
    for s in (-1, 1): a = empty("arm", D, (.05, s * .22, .58)); d(rod((0, 0, 0), (.42, s * .04, -.12), .065, 10), blue, (0, 0, 0), True, a); d(ball(.08, (.47, s * .045, -.13), sub=2), skin, (0, 0, 0), True, a); arms.append(a)
    return P, H, arms


def jeep(S):
    """The open car on the road, facing +x, with the mechanic driving. Fills S: car, hood, wh, man2, head2, arms2."""
    dark, steel, light, brass = mat("#33383f", "metal"), mat("#aab3ba", "metal"), mat("#d3dade", "metal"), mat("#e2b24a", "metal")
    # the jeep, on the road
    C = S["car"] = Part(None, (0, 0, 0)); body, body2, tyre = mat("#d8452f"), mat("#b53624"), mat("#2f3136"); W = .85
    c = lambda bm, m, at=(0, 0, 0), rot=(0, 0, 0), sm=False, p=None: C.add(bm, m, at, rot, sm, p)
    c(box(3.7, 1.1, .16, .02), dark, (0, 0, .62)); c(box(2.0, 2 * W, .5, .05), body, (-.95, 0, .92)); c(box(.09, 2 * W, .62, .02), body2, (.06, 0, .98))
    for s in (-1, 1): c(box(1.72, .07, .5, .02), body, (.92, s * (W - .1), .95)); c(box(.95, .34, .07, .03), body2, (1.2, s * (W + .08), 1.12)); c(box(.95, .34, .07, .03), body2, (-1.25, s * (W + .08), 1.12)); c(box(.9, .26, .05, .02), dark, (0, s * (W + .08), .64))
    c(box(.08, 1.66, .62, .02), body2, (1.8, 0, .97)); c(box(.16, 1.95, .14, .03), steel, (1.98, 0, .66)); c(box(.12, 1.9, .14, .03), steel, (-2.0, 0, .66))
    for i in range(7): c(box(.03, .07, .4, .01), dark, (1.845, -.3 + .1 * i, .98))
    for s in (-1, 1): c(cyl(.13, .07, "x", 24, at=(1.86, s * .56, 1.05)), mat("#fff0b8", glow=1)); c(ringm(.16, .13, .09, "x", 24, at=(1.86, s * .56, 1.05)), steel)
    H = S["hood"] = empty("hood", C.e, (.1, 0, 1.24)); c(box(1.74, 1.56, .06, .02, at=(.87, 0, 0)), body, p=H); c(box(1.3, .3, .05, .02, at=(.9, 0, .04)), body2, p=H)
    for s in (-1, 1): c(rod((.02, s * .74, 1.25), (-.12, s * .74, 1.95), .035), dark)
    c(rod((-.12, -.74, 1.95), (-.12, .74, 1.95), .035), dark); c(box(.02, 1.42, .60, .0), mat(["#9fd0df", "#c4e4ea", "#e2f3f4"], "paint", .8), (-.055, 0, 1.6), (0, -.197, 0))
    for y in (-.4, .4): c(box(.5, .55, .12, .04), mat("#7a4a30"), (-.85, y, 1.2)); c(box(.12, .55, .6, .04), mat("#7a4a30"), (-1.13, y, 1.48), (0, -.14, 0))
    c(ringm(.19, .16, .03, "x", 28), dark, (-.28, -.4, 1.5), (0, .5, 0)); c(rod((-.28, -.4, 1.5), (.02, -.4, 1.3), .02), dark)
    for x in (-1.5, -1.5): 
        for s in (-1, 1): c(rod((x, s * .74, 1.15), (x, s * .74, 2.05), .035), dark)
    c(rod((-1.5, -.74, 2.05), (-1.5, .74, 2.05), .035), dark); S["wh"] = []
    for x in (1.2, -1.25):
        for s in (-1, 1):
            e = empty("wh", C.e, (x, s * (W + .02), .46)); S["wh"].append(e); c(lathe([(.24, -.13), (.42, -.13), (.46, -.08), (.46, .08), (.42, .13), (.24, .13), (.24, -.13)], "y", 40), tyre, p=e); c(cyl(.25, .16, "y", 32), light, p=e); c(cyl(.09, .28, "y", 20), brass, p=e)
            for i in range(5): a = TAU * i / 5; c(cyl(.045, .19, "y", 12, at=(.165 * math.cos(a), 0, .165 * math.sin(a))), dark, p=e)
            for i in range(16): a = TAU * i / 16; c(box(.04, .27, .07, .005), dark, (.455 * math.cos(a), 0, -.455 * math.sin(a)), (0, a, 0), p=e)
    c(lathe([(.2, -.1), (.36, -.1), (.4, -.06), (.4, .06), (.36, .1), (.2, .1), (.2, -.1)], "x", 32), tyre, (-2.08, 0, 1.15)); c(cyl(.2, .12, "x", 24), light, (-2.08, 0, 1.15))
    S["man2"], S["head2"], S["arms2"] = driver(C.e, (-.8, -.4, 1.2))


def build():
    S = {}; world.build(rail=False); wood, wood2, wood3 = mat("#b5733f", "wood"), mat("#a4632f", "wood"), mat("#c98a50", "wood"); iron, dark, steel, light = mat("#59626d", "metal"), mat("#33383f", "metal"), mat("#aab3ba", "metal"), mat("#d3dade", "metal")
    orange, blue, red, brass, white = mat("#ee7a2b"), mat("#3f7fa8", "metal"), mat("#c04a35", "metal"), mat("#e2b24a", "metal"), mat("#f3ead6"); S["hotmat"], S["tubemat"] = mat("#e8622c", glow=.8), mat("#7d95a6", "metal")
    E = S["E"] = empty("engine", None, HOME)
    # bench, first for one cylinder, later longer
    B = S["bench"] = Part(None, (HOME.x, HOME.y, 0))
    for i in range(4): B.add(box(2.3, .36, .09, .012), [wood, wood3, wood2, wood][i], at=(0, -.55 + .37 * i, 1.13))
    for x in (-1, 1):
        for y in (-.55, .5): B.add(box(.13, .13, 1.1, .012), wood2, at=(x, y, .54))
    B.add(box(1.9, .07, .13, .01), wood3, at=(0, -.55, .7)); B = S["bench2"] = Part(None, (HOME.x, HOME.y, 0))
    for i in range(10): B.add(box(2.3, .36, .09, .012), [wood3, wood2, wood][i % 3], at=(0, .93 + .37 * i, 1.13))
    for x in (-1, 1):
        for y in (2.4, 4.2): B.add(box(.13, .13, 1.1, .012), wood2, at=(x, y, .54))
    # cylinders. Front half open, so that everything inside can be seen
    S["cyl"] = []
    for i in range(4):
        y = GAP * i; c = {}; S["cyl"].append(c); q = c["tube"] = Part(E, (0, y, 0)); q.add(lathe([(.36, .34), (.44, .34), (.44, HEAD), (.36, HEAD), (.36, .34)], "z", 40, a0=0, a1=math.pi), S["tubemat"]); c["wall"] = q.o[0]
        q.add(ringm(.50, .44, .07, "z", 40, at=(0, 0, .40), a0=0, a1=math.pi), iron); q.add(ringm(.50, .44, .07, "z", 40, at=(0, 0, 1.33), a0=0, a1=math.pi), iron)
        q = c["frame"] = Part(E, (0, y, 0))
        for s in (-1, 1): q.add(box(.1, .14, .98, .012), wood2, at=(s * .56, .22, -.12)); q.add(box(.2, .1, .08, .01), wood3, at=(s * .51, .22, .36))
        q = c["lid"] = Part(E, (0, y, 0)); q.add(lathe([(0, HEAD), (.50, HEAD), (.50, HEAD + .13), (0, HEAD + .13)], "z", 40, a0=0, a1=math.pi), iron)
        for x in (-.4, .4): q.add(cyl(.045, .07, "z", 6, at=(x, .12, HEAD + .16)), light)
        q = c["head"] = Part(E, (0, y, 0))   # lid with two doors and two pipes
        for a, b in ((-.52, -.30), (-.07, .07), (.30, .52)): q.add(box(b - a, .5, .07, .008), iron, at=((a + b) / 2, .25, HEAD + .035))
        q.add(box(1.04, .36, .42, .02), iron, at=(0, .32, HEAD + .23))
        for s, m in ((-1, blue), (1, red)):
            q.add(ringm(.14, .105, .74, "x", 24, at=(s * .56, .03, HEAD + .22), a0=0, a1=math.pi), m); q.add(ringm(.17, .105, .05, "x", 24, at=(s * .93, .03, HEAD + .22), a0=0, a1=math.pi), m)
        c["valve"] = []
        for s, m in ((-1, blue), (1, red)):
            v = empty("valve", q.e, (s * .185, .0, HEAD)); c["valve"].append(v); q.add(lathe([(0, -.012), (.115, -.012), (.115, .008), (.03, .05), (0, .05)], "z", 28), light, parent=v); q.add(cyl(.02, .56, "z", 12, at=(0, 0, .30)), light, parent=v); q.add(cyl(.06, .04, "z", 18, at=(0, 0, .58)), m, parent=v)
            for j in range(4): q.add(ringm(.055, .037, .016, "z", 18, at=(s * .185, 0, HEAD + .41 + .032 * j)), brass)
        q = c["plug"] = Part(E, (0, y - .02, HEAD)); q.add(cyl(.035, .16, "z", 14, at=(0, 0, .05)), light); q.add(cyl(.065, .07, "z", 6, at=(0, 0, .17)), brass); q.add(cyl(.045, .26, "z", 16, at=(0, 0, .33), r2=.032), white); q.add(cyl(.02, .06, "z", 10, at=(0, 0, .48)), dark); q.add(rod((.03, 0, -.03), (.0, 0, -.055), .009, 6), dark)
        P = c["piston"] = Part(E, (0, y, 0)); P.add(cyl(.35, .30, "z", 40, at=(0, 0, .02), bev=.015), light); 
        for z in (.08, .12): P.add(ringm(.357, .34, .018, "z", 40, at=(0, 0, z)), dark)
        P.add(ringm(.356, .34, .05, "z", 40, at=(0, 0, -.05)), orange); P.add(cyl(.055, .715, "y", 16), brass)
        R = c["rod"] = Part(E, (0, y, 0)); R.add(ringm(.115, .065, .13, "y", 28), blue); R.add(box(.10, .08, L - .19, .012, at=(0, 0, L / 2)), blue); R.add(ringm(.09, .05, .12, "y", 24, at=(0, 0, L)), blue)
        K = c["crank"] = Part(E, (0, y, 0)); K.add(cyl(.065, .26, "y", 20, at=(0, 0, A)), light)
        for s in (-1, 1): K.add(box(.17, .075, .52, .02, at=(0, s * .125, .12)), red); K.add(lathe([(0, s * .09), (.24, s * .09), (.24, s * .165), (0, s * .165), (0, s * .09)], "y", 24, a0=.25, a1=math.pi - .25), red)
        K.add(cyl(.07, GAP - .33, "y", 20, at=(0, GAP / 2, 0)), light)
    q = S["nose"] = Part(E); q.add(cyl(.07, .40, "y", 20, at=(0, -.36, 0)), light); q.add(cyl(.16, .06, "y", 28, at=(0, -.49, 0), bev=.01), iron); q.add(box(.05, .012, .05, 0, at=(0, -.526, .10)), orange)
    q = S["wheel"] = Part(E, (0, .52, 0)); q.add(gear(56, .46, .09, "y", depth=.03), iron); q.add(ringm(.36, .24, .11, "y", 40), steel); q.add(box(.08, .13, .05, 0, at=(0, 0, .40)), orange)
    # bicycle pedal with a shoe, and a syringe: two things everybody knows
    q = S["bike"] = Part(E, (1.18, -.1, .15)); q.add(gear(30, .27, .03, "y", hole=.17), brass); q.add(cyl(.05, .16, "y", 16), dark); S["arm"] = empty("arm", q.e); q.add(rod((0, -.05, 0), (0, -.05, .36), .028), light, parent=S["arm"]); q.add(rod((0, -.05, 0), (.0, .05, -.36), .028), light, parent=S["arm"])
    S["foot"] = empty("foot", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["foot"], smooth=sm); f(box(.20, .16, .045, .01, at=(0, -.14, 0)), dark); f(ball(.1, (.05, -.14, .075), (1.5, .75, .72)), red, True); f(box(.32, .15, .03, .01, at=(.03, -.14, .036)), white); S["leg"] = empty("leg", q.e); q.add(rod((0, 0, 0), (0, 0, .62), .07, 14), mat("#28406e"), parent=S["leg"], smooth=True); q.add(ball(.085, (0, 0, .64), sub=2), mat("#28406e"), parent=S["leg"], smooth=True); q.add(rod((0, 0, .64), (.40, .05, .84), .08, 14), mat("#28406e"), parent=S["leg"], smooth=True)
    q = S["syr"] = Part(E, (1.16, -.1, .62)); q.add(lathe([(.02, -.62), (.02, -.44), (.13, -.36), (.13, .22), (.2, .22), (.2, .25), (.11, .25), (.11, -.34), (.0, -.42)], "z", 32, a0=0, a1=math.pi), mat("#dfeef2")); q.add(cyl(.011, .26, "z", 8, at=(0, 0, -.72)), light)
    S["liq"] = empty("liq", q.e, (0, 0, -.36)); q.add(cyl(.105, 1, "z", 28, at=(0, 0, .5)), mat("#5fb6e8"), parent=S["liq"]); S["plg"] = empty("plg", q.e); q.add(cyl(.106, .06, "z", 28), dark, parent=S["plg"]); q.add(cyl(.03, .6, "z", 12, at=(0, 0, .32)), light, parent=S["plg"]); q.add(cyl(.12, .03, "z", 24, at=(0, 0, .63)), light, parent=S["plg"])
    # water jacket, radiator, fan
    J = S["jacket"] = Part(E)
    for i in range(4): J.add(ringm(.485, .445, .74, "z", 40, at=(0, GAP * i, .87), a0=0, a1=math.pi), mat(["#2f7fb8", "#4fa6d8", "#8fd0ec"], "paint", 1.5))
    q = S["rad"] = Part(E, (0, -1.35, .5)); q.add(box(1.25, .16, .16, .03), dark, at=(0, 0, .56)); q.add(box(1.25, .16, .16, .03), dark, at=(0, 0, -.56))
    for i in range(15): q.add(box(.03, .10, .98, 0), mat("#c98a4a", "metal"), at=(-.56 + .08 * i, 0, 0))
    for j in range(9): q.add(box(1.16, .12, .012, 0), steel, at=(0, 0, -.44 + .11 * j))
    q.add(cyl(.09, .1, "z", 18, at=(.3, 0, .68)), brass)
    for s in (-1, 1): q.add(box(.07, .2, 1.3, .01), iron, at=(s * .64, 0, -.02))
    hose = mat("#3a3f47"); S["hot"] = [(.42, -.0, 1.5), (.55, -.55, 1.5), (.5, -1.2, 1.08)]; S["cold"] = [(.5, -1.2, -.06), (.62, -.6, -.02), (.52, 0.05, .5)]
    for h in (S["hot"], S["cold"]):
        for a, b in zip(h, h[1:]): q.add(rod([a[0], a[1] + 1.35, a[2] - .5], [b[0], b[1] + 1.35, b[2] - .5], .05, 14), hose, smooth=True)
        q.add(ball(.05, (h[1][0], h[1][1] + 1.35, h[1][2] - .5), sub=2), hose, smooth=True)
    q = S["fan"] = Part(E, (0, -.95, .5)); q.add(cyl(.09, .1, "y", 20), orange)
    for i in range(5): a = TAU * i / 5; q.add(box(.34, .02, .17, .02, at=(.25, 0, 0)), white, rot=(.0, a, 0))
    # gearbox, cut open, with the shaft to the wheels
    G0 = GAP * 3 + 1.0; q = S["gbox"] = Part(E, (0, G0, 0)); q.add(lathe([(.62, -.42), (.68, -.42), (.52, .62), (.46, .62), (.62, -.42)], "y", 40, a0=math.pi * .5 + .1, a1=math.pi * 1.5 + .5), S["tubemat"]); q.add(ringm(.70, .62, .06, "y", 40, at=(0, -.42, 0), a0=math.pi * .5 + .1, a1=math.pi * 1.5 + .5), iron)
    S["g1"], S["g2"], S["g3"] = empty("g1", q.e, (0, 0, .0)), empty("g2", q.e, (0, 0, -.37)), empty("g3", q.e, (0, 0, 0)); g = lambda bm, m, p: q.add(bm, m, parent=p)
    g(cyl(.06, .55, "y", 16, at=(0, -.2, 0)), light, S["g1"]); g(gear(14, .14, .15, "y", at=(0, -.12, 0)), orange, S["g1"]); g(cyl(.045, .95, "y", 16, at=(0, .15, 0)), light, S["g2"]); g(gear(23, .23, .13, "y", at=(0, -.12, 0)), brass, S["g2"]); g(gear(13, .13, .15, "y", at=(0, .38, 0)), orange, S["g2"]); g(gear(24, .24, .13, "y", at=(0, .38, 0)), brass, S["g3"]); g(cyl(.06, 1.3, "y", 16, at=(0, .9, 0)), light, S["g3"]); g(box(.05, .5, .03, 0, at=(0, 1.0, .055)), orange, S["g3"])
    # the mechanic, standing on a box behind the bench
    S["man"], S["head"], S["arms"] = driver(None, (-1.75, HOME.y + 1.0, 1.25)); S["man"].e.rotation_euler.z = -.75; S["man"].add(box(.7, .7, 1.2, .02), wood3, at=(0, 0, -.62))
    jeep(S)
    # the tube again, for the ending
    q = S["again"] = Part(None, (0, -.4, .1)); q.add(lathe([(.36, 0), (.44, 0), (.44, 1.06), (.36, 1.06), (.36, 0)], "z", 40), S["tubemat"]); q.add(ringm(.50, .44, .07, "z", 40, at=(0, 0, .06)), iron); q.add(ringm(.50, .44, .07, "z", 40, at=(0, 0, 1.0)), iron)
    def pool(n, bm, m, sm=True, ink=False): me = bpy.data.meshes.new("d"); bm.to_mesh(me); bm.free(); sm and me.shade_smooth(); me.materials.append(m); return [put("d", me, idx=None if ink else 0) for _ in range(n)]
    S["puff"] = pool(60, _cloud(), mat("#fff3dc"), ink=True); S["smoke"] = pool(90, _cloud(), mat("#8d8790"), ink=True); S["air"] = pool(120, ball(.024, sub=2), mat("#8fe3ff", glow=1.05)); S["fuel"] = pool(60, ball(.027, sub=2), mat("#ff9a2e", glow=1.05))
    S["f1"], S["f2"], S["f3"] = pool(80, ball(.1, sub=3), mat("#ff6a1f", glow=1.1)), pool(80, ball(.1, sub=3), mat("#ffb02e", glow=1.15)), pool(40, ball(.1, sub=3), mat("#fff2a8", glow=1.2))
    S["spark"] = pool(40, box(.11, .012, .012, 0), mat("#fff6b0", glow=1.2), False); S["wind"] = pool(26, ball(.5, sq=(1, .035, .035), sub=2), mat("#e6fbff", glow=1)); S["cool"] = pool(40, ball(.045, sub=2), mat("#59c8ff", glow=1.1)); S["warm"] = pool(40, ball(.045, sub=2), mat("#ff5b3a", glow=1.1)); return S


class Movie:
    def __init__(self, tl): self.tl = {l["id"]: l for l in tl["lines"]}; self.end = tl["dur"]; self.S = build(); self.motion()
    def w(self, id, word=None, n=0):
        l = self.tl[id]
        if word is None: return l["t0"]
        return [x for x in l["words"] if x[3] == word][n][1]
    def last(self, id): return self.tl[id]["words"][-1][2]

    def motion(self):
        """How far the crankshaft has turned at every moment: first step by step with the words, then running."""
        w, P = self.w, math.pi; tp = w("piston", "plug"); k = [(tp, P)]
        def go(a, b, to): a = max(a, k[-1][0] + .02); k.append((a, k[-1][1])); k.append((max(b, a + .12), to))
        u, d = w("piston", "up"), w("piston", "down"); go(u - .15, u + .35, 2 * P); go(d - .05, d + .45, 3 * P); s, b = w("spark", "spark"), w("spark", "boom"); go(max(w("spray", "petrol") + .7, s - .8), s, 4 * P); go(b, b + .30, 5 * P)
        j = w("prob", "jumps"); go(j - .1, j + 1.5, 9 * P); r = w("crank", "leg"); go(r - .1, max(r + .8, w("crank", "round") - .25), 12 * P); go(w("crank", "round") - .15, w("crank", "round") + 1.0, 16 * P)
        go(w("suck", "down") - .15, max(w("suck", "down") + 1.3, self.last("suck") - .5), 17 * P); go(w("squeeze", "up") - .15, w("squeeze", "tight") + .2, 18 * P); go(w("bang", "boom"), w("bang", "boom") + .32, 19 * P); go(w("blow", "up") - .1, max(w("blow", "up") + 1.2, w("blow", "smoke") + .5), 20 * P)
        self.K, self.K0 = k, 16 * P; self.dt = 1 / 240; n = int(self.end / self.dt) + 2; t = np.arange(n) * self.dt; q = lambda a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1)); f, c = max(w("fast") - .1, k[-1][0]), w("four", "cylinders")
        v = TAU * (2.6 * q(f, f + 1.3) - 1.75 * q(w("four") - .1, w("four") + .9) + .35 * q(w("hot"), w("hot") + 1)); self.TH = 20 * P + np.cumsum(v) * self.dt
        g = w("end", "go") - .1; cv = 5.2 * q(g, g + 1.8); self.CX = np.cumsum(cv) * self.dt; self.CV = cv
    def at(self, A_, t): return float(np.interp(t, np.arange(len(A_)) * self.dt, A_))
    def theta(self, t):
        if t >= self.K[-1][0]: return self.at(self.TH, t)
        i = max((j for j in range(len(self.K)) if self.K[j][0] <= t), default=0); a, b = self.K[i], self.K[min(i + 1, len(self.K) - 1)]
        if t <= a[0]: return a[1]
        x = (t - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * (x * x * (3 - 2 * x))

    def pose(self, t):
        S, w, P = self.S, self.w, math.pi; th = self.theta(t); puffs, sparks, smoke, air, fuel, f1, f2, f3, wind = ([] for _ in range(9)); E = S["E"]
        def puff(c, t0, r=1.0, n=9, life=.6):
            k = (t - t0) / life
            if 0 < k < 1:
                q = random.Random(int(t0 * 100))
                for i in range(n): a = TAU * (i + q.random() * .6) / n; d = r * (.5 + .8 * (1 - (1 - k) ** 2)); puffs.append((Vector(c) + Vector((1.25 * d * math.cos(a), d * math.sin(a) * .8, .1 + .3 * k * q.random())), q.uniform(.6, 1.35) * r * (1 - k) ** .6 * min(1, k * 8) * .85, (0, 0, q.random() * 6)))
        fall = lambda t0, h: h * (1 - min(1, max(0, (t - t0) / .38)) ** 2) if t < t0 + .38 else .08 * abs(math.sin((t - t0 - .38) * 11)) * math.exp(-(t - t0 - .38) * 6)
        fin, load = w("end2", "just") - .15, w("end", "put") - .1; home = t < load; T4 = w("four", "cylinders"); tv = w("valves", "doors"); S["bench"].show(1); S["bench2"].pop(t, T4 - .45)
        # --- tube, lid, piston
        t0, t1, tk = w("tube", "tube") - .1, w("tube", "lid") - .1, w("crank", "join") - .1; hot = ramp(t, w("hot", "hot") - .3, w("hot", "hot") + .4) * (1 - ramp(t, w("hot", "radiator"), w("hot", "fan") + .8))
        for i, c in enumerate(S["cyl"]):
            on = T4 - .1 + .22 * (i - 1); a = th + PH[i]; y = GAP * i; cx = Vector((0, y, 0)); ph = (th - self.K0 + OFF[i]) % (4 * P)
            if i == 0:
                c["tube"].show(1 if t > t0 else 0); c["tube"].e.location.z = fall(t0, 3); c["frame"].show(1); c["lid"].pop(t, t1 - .3, tv - .25); c["lid"].e.location.z = fall(t1, 1.6); c["head"].pop(t, tv - .1); c["piston"].pop(t, w("piston", "plug") - .1); c["rod"].pop(t, tk + .15); c["crank"].pop(t, w("crank", "crankshaft") - .25); c["plug"].pop(t, w("spark", "spark") - .55)
            else: [c[k].pop(t, on) for k in ("tube", "frame", "head", "piston", "rod", "crank", "plug")]; c["lid"].show(0); puff(HOME + Vector((0, y - .3, .6)), on, 1.0)
            z = pin(a)
            if t < w("piston", "plug") + .4 and i == 0: z = lerp(-.05, z, ramp(t, w("piston", "plug") - .05, w("piston", "plug") + .4))
            c["piston"].e.location.z = z; q = Vector((A * math.sin(a), y, A * math.cos(a))); c["rod"].e.location = q; c["rod"].e.rotation_euler.y = math.asin(-A * math.sin(a) / L); c["crank"].e.rotation_euler.y = a
            lift = [.12 * math.sin(ph) if ph < P else 0, .12 * math.sin(ph - 3 * P) if ph > 3 * P else 0] if t > w("suck", "down") - .15 else [.12 * math.sin(P * min(1, max(0, (t - w("valves", "valves") - .32 * s) / .32))) for s in (0, 1)]
            for v, l in zip(c["valve"], lift): v.location.z = HEAD - l
            if not home or (i and t < on + .3): continue
            top = HOME.z + z + .17; roof = HOME.z + HEAD; room = max(.02, roof - top); r = random.Random(i + 5); C = HOME + cx
            def inside(u, v, s): return Vector((C.x + .30 * (2 * u - 1), C.y + .02 - .20 * v, top + .03 + (room - .05) * s))
            def gas(share, path, leave):   # share 0..1 of the stroke; every bubble enters or leaves at its own moment
                for j in range(30):
                    u, v, s = r.random(), r.random(), r.random(); e = .82 * j / 30; k = (share - e) / .18; p = inside(u, v, s); wob = Vector((.012 * math.sin(t * 9 + j), 0, .012 * math.cos(t * 8 + j * 2)))
                    if path is not None:
                        k = 1 - k if leave else k
                        if k <= 0: continue
                        if k < 1: k *= 3; g = [Vector(x) + C for x in path] + [p]; m = min(2, int(k)); p = g[m].lerp(g[m + 1], k - m)
                    if leave: smoke.append((p, .32 + .3 * (k > 0 and k < 3 and path is not None and (3 - k) / 3), (0, 0, j)))
                    else: (fuel if j % 3 == 0 else air).append((p + wob, 1, (0, 0, 0)))
            def fire(k):   # burning gas fills the space above the piston
                n = 70 if i == 0 or t < T4 else 34
                for j in range(n):
                    u, v, s = r.random(), r.random(), r.random(); g = min(1, k * 5); mid = Vector((C.x, C.y - .05, roof - .06)); p = mid.lerp(inside(.18 + .64 * u, v, s), g); size = (1.0 + 1.3 * r.random()) * (1 - k) ** .5 * (.75 + .25 * math.sin(t * 40 + j)) * min(1, .45 + room); (f3 if j % 5 == 0 else f2 if j % 2 else f1).append((p, max(.02, size), (0, 0, 0)))
            def flash(t9):
                if t9 - .02 < t < t9 + .28:
                    q9 = random.Random(int(t * 24))
                    for _ in range(12): an = q9.random() * TAU; sparks.append((C + Vector((.09 * math.cos(an), -.06, HEAD - .07 + .06 * math.sin(an))), q9.uniform(.5, 1.3), (0, an, 0)))
            IN, OUT = [(-1.15, -.0, HEAD + .22), (-.2, -.0, HEAD + .22), (-.2, -.05, HEAD - .03)], [(1.55, -.0, HEAD + .34), (.2, -.0, HEAD + .22), (.2, -.05, HEAD - .03)]
            if t < w("suck", "down") - .15:
                a0, a1, bm = w("spray", "air") - .1, w("spray", "petrol") - .05, w("spark", "boom")
                if i == 0 and a0 < t < bm:
                    for j in range(34): u, v, s = r.random(), r.random(), r.random(); st = (a1 if j % 3 == 0 else a0) + .5 * r.random(); k = ramp(t, st, st + .4); k and (fuel if j % 3 == 0 else air).append((inside(u, v, s) + Vector((.012 * math.sin(t * 9 + j), 0, (1 - k) * .1)), max(.01, k), (0, 0, 0)))
                if i == 0: flash(w("spark", "spark")); 
                if i == 0 and bm < t < bm + 1.0: fire((t - bm) / 1.0)
                b2 = w("crank", "round") - .15
                if i == 0 and b2 < t < b2 + .7: fire((t - b2) / .7)
            else:
                if t < self.K[-1][0]:
                    if i == 0: flash(w("bang", "spark")); bm = w("bang", "boom")
                    if ph < P - .001 and t < w("squeeze", "up") - .15: gas(ph / P * 1.02, IN, False)
                    elif t < bm: gas(1, None, False)
                    elif t < bm + .9: fire((t - bm) / .9)
                    elif t < w("blow", "up"): gas(1, None, True)
                    else: gas(max(0, ph / P - 3) if ph > P else 1.0, OUT, True)
                elif ph < P: gas(ph / P, IN, False)
                elif ph < 2 * P: gas(1, None, False)
                elif ph < 3 * P: fire(.12 + .85 * (ph / P - 2))
                else: gas(ph / P - 3, OUT, True)
        puff(HOME + Vector((0, -.3, .3)), t0 + .38, .9); puff(HOME + Vector((0, -.3, 1.4)), t1 + .38, .6); b = w("spark", "boom"); puff(HOME + Vector((0, -.2, .1)), b + .1, .8); S["nose"].pop(t, w("crank", "crankshaft") - .15); S["wheel"].pop(t, w("crank", "crankshaft") + .1, T4 - .3)
        if t > T4 + .3: S["wheel"].pop(t, T4 + .5); S["wheel"].e.location.y = GAP * 3 + .56 - .1
        for k in ("nose", "wheel"): S[k].e.rotation_euler.y = th
        # --- pedal and syringe
        q = S["bike"]; q.pop(t, w("crank", "leg") - .3, w("valves") - .1); ba = th; S["arm"].rotation_euler.y = ba; q.o[0].rotation_euler.y = ba; f = Vector((.36 * math.sin(ba), 0, .36 * math.cos(ba))); S["foot"].location = f; S["leg"].location = f + Vector((-.03, -.14, .14)); S["leg"].rotation_euler.y = -.22 - .25 * math.sin(ba)
        S["syr"].pop(t, w("suck", "syringe") - .45, w("squeeze") - .05); k = ramp(t, w("suck", "syringe") - .1, w("suck", "syringe") + .7); lv = .03 + .46 * k; S["liq"].scale.z = lv; S["plg"].location.z = -.36 + lv + .03
        # --- water
        tw = w("hot", "water") - .1; S["jacket"].pop(t, tw); S["rad"].pop(t, w("hot", "radiator") - .3); S["fan"].pop(t, w("hot", "fan") - .4); S["fan"].e.rotation_euler.y = 9 * max(0, t - w("hot", "fan")); cool, warm = [], []
        for c in S["cyl"]: c["wall"].data.materials[0] = S["hotmat" if hot > .5 else "tubemat"]
        if tw + .3 < t < load:
            r = random.Random(4)
            for i in range(4):
                for j in range(5): an = .15 + .6 * r.random(); warmth = r.random(); zz = (.52 + .8 * ((r.random() + t * .5) % 1)); (warm if zz > 1.0 else cool).append((HOME + Vector((.53 * math.cos(an), GAP * i + .53 * math.sin(an) * .6, zz)), .9, (0, 0, 0)))
            if t > w("hot", "radiator"): W = lambda ps: [HOME + Vector(p) + Vector((.06, -.02, .03)) for p in ps]; warm += along(W(S["hot"]), 8, t, .9, 1.3); cool += along(W(S["cold"]), 8, t, .9, 1.3)
        if w("hot", "fan") < t < load: wind += [(HOME + Vector((-.5 + .25 * (i % 5), -2.4 + ((i * .37 + t * 2.4) % 1.2), .1 + .2 * (i % 4))), (.35, .5, .5), (0, 0, P / 2)) for i in range(10)]
        # --- gearbox
        S["gbox"].pop(t, w("box", "gearbox") - .3); S["g1"].rotation_euler.y = th; S["g2"].rotation_euler.y = -th * 14 / 23 + .07; S["g3"].rotation_euler.y = th * 14 / 23 * 13 / 24
        # --- the engine flies into the jeep
        x = self.at(self.CX, t); k = ramp(t, load, load + .85); C = S["car"]; C.pop(t, w("box", "wheels") + .1, fin); C.e.location = (x, 0, .06 + .012 * math.sin(t * 34) * (t > load + .9)); p0, p1 = HOME, Vector((1.35 + x, 0, 1.0)); E.location = p0.lerp(p1, k) + Vector((0, 0, 2.6 * math.sin(P * k))); E.scale = (lerp(1, .27, k),) * 3; E.rotation_euler.z = k * P / 2
        if t > load + 1.6 or t >= fin:
            for c in S["cyl"]: [c[z].show(0) for z in ("tube", "frame", "lid", "head", "piston", "rod", "crank", "plug")]
            [S[z].show(0) for z in ("nose", "wheel", "jacket", "rad", "fan", "gbox")]
        elif t > load:
            for c in S["cyl"]: c["frame"].show(0)
        S["hood"].rotation_euler.y = -1.15 * (1 - ramp(t, load + .8, load + 1.25)); puff((1.2, -.5, 1.3), load + 1.1, .9)
        for e in S["wh"]: e.rotation_euler.y = x / .46
        v = self.at(self.CV, t)
        if v > .8 and t < fin: wind += [((x - 4 + ((i * 1.7 - t * 9) % 12), -1.6 - .4 * (i % 3), .7 + (i * .57) % 2.2), (.9, 1, 1), (0, 0, 0)) for i in range(12)]; smoke += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        puff((x, -.6, 1.0), fin, 2.0, 18); q = S["again"]; q.e.location = (x, -.4, .1); q.pop(t, fin + .05)
        # --- the mechanic
        S["man"].show(1 if t < load + .2 else 0); cheer = sum(ramp(t, a, a + .25) * (1 - ramp(t, a + 1.3, a + 1.7)) for a in (w("spark", "boom") + .1, w("crank", "round") + .5, w("four", "always"), w("end", "go"))); duck = ramp(t, w("spark", "spark"), w("spark", "boom")) * (1 - ramp(t, b + .1, b + .5))
        for H, As in ((S["head"], S["arms"]), (S["head2"], S["arms2"])): H.rotation_euler = (.05 * math.sin(t * 2.1), .08 * math.sin(t * 3.3) + .3 * duck, .12 * math.sin(t * .9)); H.location.z = .94 - .1 * duck + .015 * math.sin(t * 5); [setattr(a, "rotation_euler", (0, -1.6 * cheer * (H == S["head"] or i == 1) + .15 * cheer * math.sin(t * 16 + i), 0)) for i, a in enumerate(As)]
        for k, v in (("puff", puffs), ("smoke", smoke), ("air", air), ("fuel", fuel), ("f1", f1), ("f2", f2), ("f3", f3), ("spark", sparks), ("wind", wind), ("cool", cool), ("warm", warm)): place(S[k], v[:len(S[k])])
        self.camera(t, x); return self.horizon

    def camera(self, t, x):
        w, h = self.w, HOME; o = lambda *p: tuple(h + Vector(p)); sh = max(0, 1 - (t - w("spark", "boom")) / .5) * (t > w("spark", "boom")) + max(0, 1 - (t - w("bang", "boom")) / .5) * (t > w("bang", "boom"))
        K = [(-1, o(1.5, -8.6, 1.9), o(-.1, 0, .75), 44, 0), (w("tube", "lid") + .5, o(1.0, -7.4, 1.5), o(-.1, 0, .75), 46, 0), (w("piston", "plug"), o(.6, -6.0, 1.3), o(0, 0, .72), 50, 0), (w("spray"), o(.4, -5.0, 1.2), o(0, 0, .86), 52, 0), (w("spark", "spark") - .1, o(.3, -4.6, 1.2), o(0, 0, .92), 54, 0),
             (w("spark", "boom") + .7, o(.3, -4.9, 1.2), o(0, 0, .85), 54, 0), (w("prob", "jumps"), o(.5, -6.4, 1.3), o(0, 0, .65), 50, 0), (w("crank", "join"), o(.8, -6.6, 1.2), o(0, 0, .55), 50, 0), (w("crank", "crankshaft") + .3, o(1.1, -5.6, 1.0), o(0, 0, .42), 50, 0), (w("crank", "leg") + .3, o(1.2, -7.0, .9), o(.42, 0, .58), 48, 0), (w("crank", "round") + .8, o(1.0, -6.9, .9), o(.42, 0, .58), 48, 0),
             (w("valves", "doors") - .2, o(.4, -5.0, 1.9), o(0, 0, 1.25), 52, 0), (w("valves", "valves") + .7, o(.3, -4.9, 1.8), o(0, 0, 1.25), 52, 0), (w("suck", "down"), o(.4, -6.6, 1.3), o(0, 0, .85), 50, 0), (w("suck", "syringe"), o(.8, -6.9, 1.2), o(.32, 0, .82), 50, 0), (w("squeeze", "up"), o(.4, -6.0, 1.2), o(0, 0, .9), 50, 0), (w("bang", "spark"), o(.3, -5.4, 1.2), o(0, 0, .95), 50, 0), (w("blow"), o(.5, -6.4, 1.3), o(.1, 0, .92), 50, 0), (w("blow", "smoke") + .3, o(.8, -6.9, 1.4), o(.22, 0, .95), 50, 0),
             (w("fast") + .4, o(1.2, -6.6, 1.2), o(0, 0, .68), 50, 0), (w("four"), o(1.6, -6.4, 1.3), o(0, 0, .68), 50, 0), (w("four", "cylinders") + .5, o(7.6, -4.7, 1.5), o(0, 1.35, .75), 46, 0), (w("four", "always") + 1, o(7.4, -4.0, 1.3), o(0, 1.35, .75), 48, 0), (w("hot"), o(7.3, -4.2, 1.5), o(0, 1.2, .75), 48, 0),
             (w("hot", "water"), o(7.2, -4.7, 1.7), o(0, .9, .8), 48, 0), (w("hot", "radiator") + .4, o(6.6, -5.4, 1.6), o(0, .0, .72), 48, 0), (w("hot", "fan") + .5, o(5.8, -6.3, 1.4), o(0, -.5, .66), 48, 0), (w("box") - .1, o(6.0, -5.6, 1.4), o(0, -.2, .66), 48, 0), (w("box", "gearbox") + .3, o(6.6, 1.0, 1.5), o(0, 3.7, .15), 50, 0), (w("box", "wheels"), o(6.4, 1.3, 1.4), o(0, 3.8, .1), 50, 0),
             (w("end", "put") + .4, (5.0, -11.6, 3.6), (.2, -.8, 1.5), 40, 0), (w("end", "go") - .1, (5.6, -8.6, 2.5), (.2, 0, 1.25), 38, 1), (w("end", "go") + 1.8, (5.0, -9.4, 2.4), (.1, 0, 1.35), 36, 1), (w("end2", "just"), (1.4, -8.6, 2.3), (0, 0, 1.2), 38, 1), (w("end2", "just") + .9, (1.0, -6.0, 1.8), (0, -.4, .8), 40, 1), (self.end + 2, (1.0, -5.6, 1.7), (0, -.4, .8), 40, 1)]
        for j in range(1, len(K)): K[j] = (max(K[j][0], K[j - 1][0] + .05), *K[j][1:])
        view = lambda k: (Vector(k[1]) + Vector((x * k[4], 0, 0)), Vector(k[2]) + Vector((x * k[4], 0, 0)), k[3])
        i = min(max(j for j in range(len(K)) if K[j][0] <= t), len(K) - 2); k = ease((t - K[i][0]) / (K[i + 1][0] - K[i][0])); a, b = view(K[i]), view(K[i + 1]); q = a[1].lerp(b[1], k); p = a[0].lerp(b[0], k)
        if abs(a[0].x - b[0].x) > 5: ra, rb = a[0] - a[1], b[0] - b[1]; g0, g1 = math.atan2(ra.y, ra.x), math.atan2(rb.y, rb.x); g1 += TAU * round((g0 - g1) / TAU); g = lerp(g0, g1, k); d = lerp(ra.xy.length, rb.xy.length, k); p = Vector((q.x + d * math.cos(g), q.y + d * math.sin(g), q.z + lerp(ra.z, rb.z, k)))   # walk around, not through
        p += Vector((.04 * math.sin(t * .7) + .05 * sh * math.sin(t * 80), 0, .03 * math.sin(t * .9 + 1) + .05 * sh * math.sin(t * 67))); f = lerp(a[2], b[2], k); aim(p, q, f); d = q - p; self.horizon = .5 + math.tan(math.atan2(d.z, math.hypot(d.x, d.y))) * f / 36
