"""The train, its parts and what each of them does at every moment of the story."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Vector
import world
from look import *
from world import G, RAIL

WR, AZ = .5, RAIL + .5          # wheel radius, axle height
FX, RX = 1.6, -1.6              # front and rear axle
MX = FX - .53                   # motor shaft
LOOP = Vector((0, -27, 0)); LR = 9.0   # the curved test track


def ease(x): x = min(1, max(0, x)); return x * x * x * (x * (6 * x - 15) + 10)
def ramp(t, a, b): return ease((t - a) / max(1e-6, b - a))
def lerp(a, b, k): return a + (b - a) * k


class Part:
    """Something that can pop into the picture."""
    def __init__(self, parent=None, at=(0, 0, 0)): self.e = empty("part", parent, at); self.at = Vector(at); self.o = []; self.keep = {}
    def add(self, bm, m, at=(0, 0, 0), rot=(0, 0, 0), smooth=False, parent=None): o = obj("p", bm, m, parent or self.e, at, rot, smooth); self.o.append(o); return o
    def show(self, k, flash=False):
        for o in self.o: o.hide_render = k <= .001
        self.e.scale = (max(.001, k),) * 3
        if flash != bool(self.keep):
            if flash: self.keep = {o.name: o.data.materials[0] for o in self.o}
            for o in self.o: o.data.materials[0] = mat("#ffe9a8", glow=1) if flash else self.keep[o.name]
            if not flash: self.keep = {}
    def pop(self, t, on, off=1e9):
        x = (t - on) / .42
        if x <= 0 or t >= off + .2: self.show(0); return
        k = 1 if x >= 1 else 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
        self.show(max(.01, k * (1 - ramp(t, off, off + .2))), x < .33)


def wheel_prof(s, c=.012):
    p = [(.09, .74), (.17, .74), (.19, .83), (.36, .85), (.40, .785), (.563 + c, .785), (.563 + c, .82), (.5 + c, .838), (.5 - c, .965), (.41, .965), (.37, .895), (.19, .91), (.17, 1.0), (.09, 1.0), (.09, .74)]
    return [(r, s * y) for r, y in p]


def wheelset(par, at, c=.012, near=None):
    """Two wheels on one axle. -> the empty that spins"""
    P = Part(par, at); steel, rim, dark, orange = mat("#8d97a0", "metal"), mat("#c9d0d4", "metal"), mat("#3a3f47", "metal"), mat("#ee7a2b")
    A = P
    for s in (-1, 1):
        P = near if near and s < 0 else A   # the near wheel can be taken off to look behind it
        P.add(lathe(wheel_prof(s, c), "y", 56), steel)
        P.add(lathe([(.41, s * .967), (.5 - c, s * .967), (.5 - c, s * .975), (.41, s * .975), (.41, s * .967)], "y", 56), rim)
        for i in range(6): a = i * math.pi / 3; P.add(cyl(.062, .02, "y", 16, at=(.28 * math.cos(a), s * .915, .28 * math.sin(a))), dark)
        P.add(cyl(.12, .06, "y", 20, at=(0, s * 1.02, 0), bev=.01), dark); P.add(box(.2, .012, .055, 0, at=(.32, s * .972, 0)), orange)
    P = A; P.add(cyl(.085, 1.9, "y", 20), mat("#b4bcc2", "metal")); P.add(box(.05, .5, .03, 0, at=(0, 0, .083)), orange); return P


def build():
    S = {}; world.build(); r = random.Random(1); wood, wood2, wood3 = mat("#b5733f", "wood"), mat("#a4632f", "wood"), mat("#c98a50", "wood"); iron, dark, steel, orange, cream = mat("#59626d", "metal"), mat("#33383f", "metal"), mat("#aab3ba", "metal"), mat("#ee7a2b"), mat("#f2e4c2")
    T = S["train"] = empty("train"); B = S["body"] = empty("body", T)
    S["near"] = Part(T); S["ws"] = [wheelset(T, (FX, 0, AZ), near=S["near"]), wheelset(T, (RX, 0, AZ))]; S["near"].e.parent = S["ws"][0].e
    # the wooden box: near side low, like an open stage
    P = S["box"] = Part(B); X, Y, Z0, Z1 = 2.7, 1.25, 1.78, 3.85; screws = []
    for i in range(9): P.add(box(2 * X / 9 - .012, 2 * Y, .09, .008), [wood, wood2, wood3][i % 3], at=(-X + (i + .5) * 2 * X / 9, 0, Z0))
    for s in (-1, 1):
        P.add(box(2 * X, .14, .2, .012), iron, at=(0, s * 1.12, Z0 - .15))
        for x in (FX, RX):   # axle boxes and springs
            P.add(box(.34, .13, .3, .02), dark, at=(x, s * 1.12, AZ)); P.add(box(.09, .06, .5, .01), iron, at=(x - .24, s * 1.12, AZ + .22)); P.add(box(.09, .06, .5, .01), iron, at=(x + .24, s * 1.12, AZ + .22)); P.add(cyl(.05, .035, "y", 14, at=(x, s * 1.2, AZ)), orange)
            for j in range(4): P.add(box(1.0 - .2 * j, .09, .035, .004), steel, at=(x, s * 1.12, AZ + .2 + .038 * j))
        for x in (-X + .06, X - .06): P.add(box(.12, .12, Z1 - Z0, .012), steel, at=(x, s * (Y - .06), (Z0 + Z1) / 2)); screws += [(x, s * Y, Z0 + .2 + .33 * j) for j in range(6)]
        P.add(box(.1, .1, Z1 - Z0, .012), steel, at=(-.35, s * (Y - .05), (Z0 + Z1) / 2))
        for x in (-X - .16, X + .16): P.add(cyl(.05, .3, "x", 14, at=(x, s * .8, Z0 - .12)), iron); P.add(cyl(.17, .05, "x", 24, at=(x + math.copysign(.15, x), s * .8, Z0 - .12), bev=.012), steel)
    for j in range(5): P.add(box(2 * X - .2, .06, .4, .008), [wood, wood3, wood2][j % 3], at=(0, Y - .04, Z0 + .25 + .41 * j))
    P.add(box(2 * X - .2, .06, .3, .008), wood3, at=(0, -Y + .04, Z0 + .2))
    for s in (-1, 1):
        for j in range(2 if s > 0 else 5): P.add(box(.06, 2 * Y - .2, .4, .008), [wood2, wood][j % 2], at=(s * (X - .04), 0, Z0 + .25 + .41 * j))
    P.add(rod((-X + .12, -Y - .01, Z0 + .1), (-.4, -Y - .01, Z0 + .32), .04, 4), wood2)
    for i in range(9): P.add(box(2 * X / 9 + .02, 2 * Y + .3, .08, .008), [wood3, wood, wood2][i % 3], at=(-X + (i + .5) * 2 * X / 9, 0, Z1 + .05))
    for x, y, z in screws: P.add(cyl(.022, .02, "y", 8, at=(x, y, z)), dark)
    # the driver
    D = S["driver"] = empty("driver", P.e, (1.75, -.35, Z0 + .05)); skin, blue, scarf = mat("#8a5636"), mat("#28406e"), mat("#e8543a"); d = lambda bm, m, at=(0, 0, 0), sm=True: P.add(bm, m, at, smooth=sm, parent=D)
    d(cyl(.26, .62, "z", 20, r2=.19, bev=.05), blue, (0, 0, .75)); d(box(.5, .5, .42, .02), wood2, (-.05, 0, .21), False); d(ringm(.2, .1, .12, "z", 20), scarf, (0, 0, 1.08)); d(box(.3, .06, .1, .02, at=(-.24, .05, 1.04)), scarf)
    H = S["head"] = empty("head", D, (0, 0, 1.34)); h = lambda bm, m, at=(0, 0, 0): P.add(bm, m, at, smooth=True, parent=H)
    h(ball(.27, sq=(1, .95, 1)), skin); h(cyl(.285, .16, "z", 24, bev=.05), mat("#f0b429"), (0, 0, .16)); h(cyl(.3, .03, "z", 24), mat("#28406e"), (.12, 0, .09))
    for s in (-1, 1): h(ball(.045, sq=(.6, 1, 1.25), sub=2), mat("#1d1a1c"), (.25, s * .1, .01)); h(ball(.05, sub=2), skin, (-.02, s * .26, -.02))
    h(ball(.035, sub=2), mat("#7a4a2e"), (.285, 0, -.05)); h(box(.02, .12, .025, .008), mat("#f7efe4"), (.243, 0, -.12))
    A = S["arm"] = empty("arm", D, (.05, -.22, .98)); P.add(rod((0, 0, 0), (.42, -.04, -.12), .065, 10), blue, parent=A, smooth=True); P.add(ball(.08, (.47, -.045, -.13), sub=2), skin, parent=A, smooth=True)
    P.add(box(.3, .5, .75, .03), iron, at=(2.4, -.3, Z0 + .42)); P.add(rod((2.35, -.42, Z0 + .8), (2.24, -.42, Z0 + 1.08), .022), steel); P.add(ball(.055, (2.24, -.42, Z0 + 1.1), sub=2), orange, smooth=True)
    # loco clothes for the ending
    P = S["loco"] = Part(B); red, wht, glass = mat("#c5302c"), mat("#f3ead6"), mat(["#6fa8c2", "#9fd0df", "#d5eef2"], "paint", .8)
    P.add(box(2 * X + .16, 2 * Y + .12, 1.0, .05), red, at=(0, 0, Z0 + .5)); P.add(box(2 * X + .2, 2 * Y + .16, .13, .02), wht, at=(0, 0, Z0 + .98)); P.add(box(2 * X + .14, 2 * Y + .1, 1.0, .08), red, at=(0, 0, Z0 + 1.52)); P.add(box(2 * X + .3, 2 * Y + .3, .14, .05), mat("#59626d", "metal"), at=(0, 0, Z1 + .06))
    for x in (-1.9, -1.0, -.1, .8): P.add(box(.62, .04, .5, .03), glass, at=(x, -Y - .06, Z0 + 1.5))
    P.add(box(.6, .04, .55, .03), glass, at=(1.95, -Y - .06, Z0 + 1.48))
    for s in (-1, 1): P.add(box(.05, .95, .6, .04), glass, at=(X + .08, s * .56, Z0 + 1.45)); P.add(cyl(.13, .08, "x", 20, at=(X + .12, s * .85, Z0 + .55)), mat("#fff0b8", glow=1))
    for i in range(7): P.add(box(.5, .03, .03, 0), wht, at=(-1.4 + .01, -Y - .07, Z0 + .2 + .09 * i))
    # motor: on a stand first, then on the axle
    M = S["motor"] = Part(None); R0, R1 = .40, .345; a0, a1 = math.radians(-8), math.radians(248)
    M.add(ringm(R0, R1, .9, "y", 44, a0=a0, a1=a1), mat("#3f6f8f", "metal")); 
    for q in (-.45, .45): M.add(ringm(R0 + .03, R1 - .01, .05, "y", 44, at=(0, q, 0), a0=a0, a1=a1), mat("#2f5670", "metal"))
    for i in range(10): a = a0 + .1 + (a1 - a0 - .2) * i / 9; M.add(box(.05, .74, .035, .004), mat("#2f5670", "metal"), at=((R0 + .015) * math.cos(a), 0, -(R0 + .015) * math.sin(a)), rot=(0, a, 0))
    S["coils"] = []; cop = mat("#c06a32", "metal")
    for i in range(18):
        a = 2 * math.pi * i / 18; o = M.add(box(.085, .82, .07, .014), cop, at=(.29 * math.cos(a), 0, -.29 * math.sin(a)), rot=(0, a, 0)); S["coils"].append((o, a))
    Ro = S["rotor"] = empty("rotor", M.e); m = lambda bm, mm, at=(0, 0, 0), rot=(0, 0, 0): M.add(bm, mm, at, rot, parent=Ro)
    m(cyl(.215, .72, "y", 36, bev=.01), steel); m(cyl(.05, 1.42, "y", 16, at=(0, -.12, 0)), mat("#d9dfe2", "metal"))
    for i in range(10): a = 2 * math.pi * i / 10; m(box(.03, .74, .045, .004), dark if i else orange, at=(.212 * math.cos(a), 0, -.212 * math.sin(a)), rot=(0, a, 0))
    m(box(.03, .02, .03, 0), dark); St = S["stand"] = Part(None, (0, -4.3, 0))
    for x in (-.3, .3): St.add(box(.09, .8, 1.1, .01), wood2, at=(x, 0, .55))
    St.add(box(.95, .95, .08, .01), wood3, at=(0, 0, 1.13)); F = S["field"] = Part(M.e)   # the running magnet, drawn as an arc arrow
    F.add(ringm(.545, .485, .03, "y", 30, a0=-.95, a1=.62), mat("#7fe3ff", glow=1)); b = bmesh.new(); f = [b.verts.new((x, y, z)) for y in (-.015, .015) for x, z in ((.435, 0), (.595, 0), (.50, -.17))]
    b.faces.new(f[:3]); b.faces.new(f[3:]); [b.faces.new((f[i], f[(i + 1) % 3], f[3 + (i + 1) % 3], f[3 + i])) for i in range(3)]; F.add(b, mat("#7fe3ff", glow=1), rot=(0, .60, 0))
    # gears
    q = S["pinion"] = Part(M.e, (0, -.66, 0)); q.add(gear(13, .125, .13, "y"), orange); q.add(cyl(.05, .15, "y", 14), steel)
    q = S["bull"] = Part(T, (FX, -.66, AZ)); q.add(gear(42, .405, .11, "y", depth=.036, hole=.085), mat("#e2b24a", "metal")); q.add(ringm(.31, .2, .125, "y", 40), mat("#b98a32", "metal")); q.add(box(.1, .13, .035, 0, at=(.35, 0, 0)), orange)
    # wire and masts
    W = S["wire"] = Part(None); wz = 6.05; S["wz"] = wz; W.add(cyl(.022, 170, "x", 8), dark, at=(0, 0, wz))
    for x in range(-27, 82, 18):
        W.add(cyl(.12, 7.6, "z", 14, r2=.09), steel, at=(x, 3.1, 3.8)); W.add(rod((x, 3.1, 6.9), (x, .1, 6.62), .035), steel); W.add(rod((x, 3.1, 5.9), (x, .1, 6.62), .03), steel); W.add(rod((x, .1, 6.62), (x, 0, wz), .018), dark); W.add(box(.4, .4, .5, .03), mat("#b9ab98", "metal"), at=(x, 3.1, .3))
        for j in range(4): W.add(cyl(.09, .04, "y", 16, at=(x, 2.7 - .1 * j, 6.86 - .009 * j)), mat("#a5482f"))
    b = bmesh.new()
    for x0 in range(-27, 81, 18):
        p = [Vector((x0 + 18 * k / 12, 0, 6.62 - .38 * 4 * (k / 12) * (1 - k / 12))) for k in range(13)]
        for k in range(12): rod(p[k], p[k + 1], .016, 6, b); k % 2 and rod(p[k], (p[k].x, 0, wz), .009, 5, b)
    W.add(b, dark)
    # pantograph: two hinged arms and a contact strip
    q = S["panto"] = Part(B, (-1.0, 0, Z1 + .1)); q.add(box(1.0, .9, .05, .01), iron, at=(.25, 0, .16))
    for x in (-.15, .65):
        for s in (-1, 1): q.add(cyl(.06, .16, "z", 14), mat("#a5482f"), at=(x, s * .36, .07))
    S["lo"] = empty("lo", q.e, (0, 0, .2)); q.add(rod((0, 0, 0), (1.35, 0, 0), .045), orange, parent=S["lo"]); S["hi"] = empty("hi", S["lo"], (1.35, 0, 0)); q.add(rod((0, 0, 0), (1.5, 0, 0), .035), orange, parent=S["hi"]); q.add(ball(.07, sub=2), dark, parent=S["hi"]); S["tip"] = empty("tip", S["hi"], (1.5, 0, 0)); q.add(box(.22, 1.5, .06, .02), dark, parent=S["tip"]); q.add(box(.12, 1.3, .03, .005), steel, at=(0, 0, .04), parent=S["tip"])
    # transformer in the box
    q = S["trafo"] = Part(B, (-1.35, -.35, Z0 + .06)); q.add(box(1.25, .8, .95, .03), mat("#4f8a62", "metal"), at=(0, .3, .5))
    for i in range(3): q.add(box(.2, .3, .84, .01), mat("#6b7480", "metal"), at=(-.45 + .45 * i, -.27, .5))
    for z in (.12, .88): q.add(box(1.12, .3, .16, .01), mat("#6b7480", "metal"), at=(0, -.27, z))
    for i, (n, c, rr) in enumerate(((11, "#d2772f", .19), (4, "#e2b24a", .19))):
        for j in range(n): q.add(ringm(rr, .13, .5 / n, "z", 24), mat(c), at=(-.45 + .9 * i, -.27, .24 + .54 * (j + .5) / n))
    for x in (-.35, .35): q.add(cyl(.05, .28, "z", 12, r2=.035), mat("#a5482f"), at=(x, .3, 1.1))
    # sand pipe, air brake
    q = S["sander"] = Part(T, (FX + .78, -.88, 0)); q.add(box(.32, .3, .36, .03), mat("#d8a84e"), at=(0, 0, 1.52)); q.add(rod((0, 0, 1.36), (-.06, 0, 1.0), .04), dark); q.add(rod((-.06, 0, 1.02), (-.26, 0, .72), .04), dark)
    q = S["brake"] = Part(T); S["shoe"] = empty("shoe", q.e, (RX + .56, -.9, AZ)); sh = lambda bm, m, at=(0, 0, 0), rot=(0, 0, 0): q.add(bm, m, at, rot, parent=S["shoe"])
    sh(ringm(.62, .515, .15, "y", 20, at=(-.56, 0, 0), a0=-.42, a1=.42), mat("#d6452f")); sh(rod((.03, 0, 0), (.46, 0, 0), .035), steel); q.add(cyl(.16, .5, "x", 24, at=(RX + 1.28, -.9, AZ), bev=.02), mat("#3f8fb5")); sh(cyl(.145, .03, "x", 20, at=(.46, 0, 0)), steel)
    q.add(rod((RX + 1.28, -.9, AZ + .15), (RX + 1.28, -.9, AZ + .4), .035), mat("#3f8fb5")); q.add(rod((RX + 1.28, -.9, AZ + .4), (RX + 1.72, -.9, AZ + .4), .04), mat("#3f8fb5")); S["pipe"] = empty("pipe", q.e, (RX + 1.74, -.9, AZ + .4)); q.add(rod((0, 0, 0), (1.15, 0, 0), .04), mat("#3f8fb5"), parent=S["pipe"])
    # the curved test track
    C = S["loop"] = Part(None, LOOP); C.add(ringm(LR + 1.9, LR - 1.9, .5, "z", 120, a0=-.4, a1=3.6), mat(["#6c5d55", "#8c7c70", "#a89788"], "ground", 1.5), at=(0, 0, .06))
    for i in range(64): a = -.36 + i * .0615; C.add(box(2.7, .26, .2, .02), mat("#b9ab98", "metal"), at=(LR * math.cos(a), LR * math.sin(a), .36), rot=(0, 0, a))
    for s in (-1, 1):
        for w, z, hh, cc in ((.15, .47, .02, "#8f7a6c"), (.02, .535, .13, "#8f7a6c"), (.072, RAIL - .02, .04, "#cfd3d6")): R = LR + s * (G + .036); C.add(ringm(R + w / 2, R - w / 2, hh, "z", 160, a0=-.4, a1=3.6), mat(cc, "metal"), at=(0, 0, z))
    S["cw"] = empty("cw", C.e); S["cs"] = wheelset(S["cw"], (0, 0, AZ), c=.11); S["cs0"] = wheelset(S["cw"], (0, 0, AZ), c=0.0); S["rings"] = []
    for s, (r1, y1, r2, y2) in ((-1, (.625, .836, .53, .895)), (1, (.525, .895, .405, .967))): q = Part(S["cw"], (0, 0, AZ)); q.add(lathe([(r1, s * y1), (r2, s * y2), (r2 - .03, s * y2), (r1 - .03, s * y1), (r1, s * y1)], "y", 56), mat("#ffd23c" if s < 0 else "#7fe3ff", glow=1)); S["rings"].append(q)
    q = S["cup"] = Part(C.e, (0, 0, 0)); q.add(lathe([(0, -.45), (.27, -.45), (.40, .45), (.37, .45), (.25, -.4), (0, -.4)], "y", 40), mat("#f6efe0")); q.add(lathe([(.301, -.24), (.352, .12), (.358, .12), (.306, -.24), (.301, -.24)], "y", 40), orange)
    # small things: puffs, sparks, sand, current
    def pool(n, bm, m, sm=True, ink=False): me = bpy.data.meshes.new("d"); bm.to_mesh(me); bm.free(); sm and me.shade_smooth(); me.materials.append(m); return [put("d", me, idx=None if ink else 0) for _ in range(n)]
    S["puff"] = pool(70, _cloud(), mat("#fff3dc"), ink=True); S["dot"] = pool(60, ball(.06, sub=2), mat("#ffe14a", glow=1.1)); S["back"] = pool(60, ball(.06, sub=2), mat("#8dffa0", glow=1.1))
    S["grain"] = pool(90, ball(.024, sub=1), mat("#e9c676")); S["spark"] = pool(60, box(.14, .014, .014, 0), mat("#ffd45a", glow=1.1), False); S["wind"] = pool(26, ball(.5, sq=(1, .035, .035), sub=2), mat("#e6fbff", glow=1)); return S


def _cloud():
    b = None
    for x, y, z, r in ((0, 0, 0, .13), (.12, .02, -.02, .095), (-.12, -.03, -.03, .1), (.03, -.04, .1, .09), (-.02, .08, .03, .09)): b = ball(r, (x, y, z), bm=b)
    return b


def place(pool, items):
    for i, o in enumerate(pool):
        o.hide_render = i >= len(items)
        if i < len(items): p, s, rot = items[i]; o.location = p; o.scale = (s,) * 3 if isinstance(s, (int, float)) else s; o.rotation_euler = rot


def along(pts, n, t, speed, r=1.0):
    """Dots that travel along a line."""
    p = [Vector(q) for q in pts]; L = [(b - a).length for a, b in zip(p, p[1:])]; T = sum(L); out = []
    for i in range(n):
        d = (i * T / n + t * speed) % T
        for a, b, l in zip(p, p[1:], L):
            if d <= l: out.append((a.lerp(b, d / l), r, (0, 0, 0))); break
            d -= l
    return out


class Movie:
    def __init__(self, tl): self.tl = {l["id"]: l for l in tl["lines"]}; self.end = tl["dur"]; self.S = build(); self.motion()
    def w(self, id, word=None, n=0):
        l = self.tl[id]
        if word is None: return l["t0"]
        hit = [x for x in l["words"] if x[0].strip(".,!?").lower() == word]; return hit[n][1]

    def motion(self):
        """Speed of the train, added up once so distance and wheels always agree."""
        w = self.w; go, stop = w("sand", "grip"), w("air2", "close"); fin = w("end"); self.dt = 1 / 240; n = int(self.end / self.dt) + 2; t = np.arange(n) * self.dt; v = np.zeros(n)
        sm = lambda a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1)); s = w("regen", "reverse")
        v = 2.6 * sm(go, go + 1.6) * (1 - .62 * sm(s, s + 4)) * (1 - sm(stop, stop + 1.1)); v = v + 2.0 * sm(fin, fin + 1) * (1 - sm(w("end", "stop"), w("end", "stop") + .7)); self.X = np.cumsum(v) * self.dt; self.V = v
        slip = w("slip", "go"); sp = 15 * sm(slip, slip + .4) * (1 - sm(go - .1, go + .25)); self.SPIN = np.cumsum(sp) * self.dt; self.sp = sp
    def at(self, A, t): return float(np.interp(t, np.arange(len(A)) * self.dt, A))

    def pose(self, t):
        S, w = self.S, self.w; x = self.at(self.X, t); T = S["train"]; T.location = (x, 0, 0); roll = x / WR; spin = roll + self.at(self.SPIN, t); puffs, sparks, wind = [], [], []
        def puff(c, t0, r=1.0, n=9, life=.6):
            k = (t - t0) / life
            if 0 < k < 1:
                q = random.Random(int(t0 * 100))
                for i in range(n): a = 6.283 * (i + q.random() * .6) / n; d = r * (.5 + .8 * (1 - (1 - k) ** 2)); puffs.append((Vector(c) + Vector((1.25 * d * math.cos(a), d * math.sin(a) * .8, .1 + .3 * k * q.random())), q.uniform(.6, 1.35) * r * (1 - k) ** .6 * min(1, k * 8) * .85, (0, 0, q.random() * 6)))
        fall = lambda t0, h: h * (1 - min(1, max(0, (t - t0) / .38)) ** 2) if t < t0 + .38 else .10 * abs(math.sin((t - t0 - .38) * 11)) * math.exp(-(t - t0 - .38) * 6)
        # --- the box on wheels
        for i, q in enumerate(S["ws"]): t0 = -.25 + .3 * i; q.e.location.z = AZ + fall(t0, 3.2); q.e.rotation_euler.y = (spin if i == 0 else roll) - 2.5 * (1 - ramp(t, t0, t0 + .8)); q.show(1); puff((x + q.at.x, -.3, .5), t0 + .38, .7)
        th0 = w("gear", "hang"); nk = 1 - ramp(t, th0, th0 + .3) * (1 - ramp(t, w("wire") - .5, w("wire") - .15)); S["near"].show(nk)
        tb = w("box", "wheels") - .05; lift = w("motor", "motor") - .2; down = w("wire") - .15; up = 0.0
        if t > lift - .1: up = 5.2 * ramp(t, w("gear") - .5, w("gear") + .35) * (1 - ramp(t, down, down + .6))
        bump = .018 * math.sin(x * 9.7) * min(1, self.at(self.V, t)) + .02 * math.sin(t * 40) * min(1, self.at(self.sp, t) / 8); S["body"].location.z = max(0, fall(tb, 5)) + up + bump; S["box"].show(1 if t > tb - .1 else 0); puff((0, -.3, 1.3), tb + .38, 1.5, 14); puff((0, -.6, 1.3), down + .58, 1.4, 12)
        cheer = ramp(t, w("box", "train"), w("box", "train") + .3) * (1 - ramp(t, w("curve"), w("curve") + .4)) + ramp(t, w("sand", "grip"), w("sand", "grip") + .3) * (1 - ramp(t, w("regen"), w("regen") + .4)) + ramp(t, w("end", "now"), w("end", "now") + .3) * (1 - ramp(t, w("end", "and"), w("end", "and") + .3))
        S["arm"].rotation_euler = (0, -1.5 * cheer + .15 * cheer * math.sin(t * 16), 0); lookc = 1 - ramp(t, w("slip"), w("slip") + .5) * (1 - ramp(t, w("end", "and"), w("end", "and") + .4)); S["head"].rotation_euler = (.05 * math.sin(t * 2.1), .06 * math.sin(t * 3.3), -1.05 * lookc + .1 * math.sin(t * .9)); S["head"].location.z = 1.34 + .015 * math.sin(t * 5)
        # --- the curve
        on = w("curve") - .4 < t < w("motor") + 1.0; L = S["loop"]; L.show(1 if on else 0); cone = w("cone", "sloped"); S["cs0"].show(1 if on and t < cone else 0); S["cs"].pop(t, cone) if on else S["cs"].show(0); 
        if on:
            s = w("cone2") - .1; a = 1.25 + .02 * (t - w("curve")) + .155 * max(0, t - s) * ramp(t, s, s + 1.2); sl = ramp(t, w("cone", "slides"), w("cone", "slides") + .8); out = .045 * sl; rise = .047 * (t > cone); q = S["cw"]; q.location = ((LR + out) * math.cos(a), (LR + out) * math.sin(a), rise); q.rotation_euler = (-.074 * sl, 0, a + math.pi / 2)
            for k in ("cs", "cs0"): S[k].e.rotation_euler.y = -(a * LR) / WR * -1
            S["rings"][0].pop(t, w("cone2", "fat")); S["rings"][1].pop(t, w("cone2", "thin")); c = S["cup"]; c.pop(t, w("cone", "paper"), w("cone", "on")); c.e.location = q.location + Vector((0, 0, 1.75)); c.e.rotation_euler = (0, 0, a + math.pi / 2 + math.pi)
        else: [q.show(0) for q in (*S["rings"], S["cup"])]
        # --- the motor: stand, then axle
        tm, th = w("motor", "motor") - .1, w("gear", "hang") + .1; M = S["motor"]; S["stand"].pop(t, tm - .3, th + .1); M.pop(t, tm); k = ramp(t, th, th + .75); p0, p1 = Vector((0, -4.3, 1.72)), Vector((MX + x, 0, AZ)); M.e.location = p0.lerp(p1, k) + Vector((0, 0, 1.7 * math.sin(math.pi * k))); big = lerp(1.35, 1, k)
        if t > tm + .45: M.e.scale = (big,) * 3
        M.e.rotation_euler = (0, 0, lerp(-.22, 0, k)); puff((0, -4.5, 1.2), tm, .9); puff((MX, -.3, 1.0), th + .75, .8)
        tc = w("coil", "electricity"); fast = w("gear", "fast"); g2 = w("gear2"); field = 5.2 * max(0, t - tc - .5); lag = 4.55 * max(0, t - w("coil", "rotor")) + 1.2 * max(0, min(t, w("coil", "rotor")) - tc - .8) ** 2 * .1; ratio = .405 / .125
        if t < th + .7: S["rotor"].rotation_euler.y = lag
        else: free = 14 * max(0, min(t, w("gear", "big") + .4) - fast) * 1.0; own = -(4.6 * max(0, min(t, w("wire")) - g2)); S["rotor"].rotation_euler.y = lag + free + own * 1 + -(spin) * ratio
        turned = 4.6 / ratio * max(0, min(t, w("wire")) - g2); S["ws"][0].e.rotation_euler.y += turned; S["ws"][0].e.location.z += 0
        run = tc < t < th + .2; S["field"].show(1 if tc + .4 < t < th else 0); S["field"].e.rotation_euler.y = field; hot, cop = mat("#ffd84a", glow=1.05), mat("#c06a32", "metal"); live = run or t > w("slip", "go")
        for o, a in S["coils"]: ph = math.cos(a - (field if run else spin * ratio * 1.0 + t * 3)); o.data.materials[0] = hot if live and (ph > .72 or ph < -.93) and t < self.w("air") else cop
        S["pinion"].pop(t, w("gear", "small")); S["pinion"].e.rotation_euler.y = S["rotor"].rotation_euler.y; S["bull"].pop(t, w("gear", "big", 0)); S["bull"].e.rotation_euler.y = S["ws"][0].e.rotation_euler.y + .075
        # --- wire, arm, transformer
        W = S["wire"]; tw = w("wire", "wire"); W.show(1 if t > tw - .1 else 0, tw - .1 < t < tw + .06); W.e.scale = (1, 1, 1); W.e.location.z = 1.2 * (1 - ramp(t, tw - .1, tw + .25)); tp = w("panto", "arm"); S["panto"].pop(t, tp); r = ramp(t, w("panto", "always") - .2, w("panto", "always") + .5); zt = lerp(.35, S["wz"] - 3.95 - .2 - .07, r)
        l1, l2 = 1.35, 1.5; dx = .25; dd = min(l1 + l2 - .01, math.hypot(dx, zt)); a = math.acos(max(-1, min(1, (l1 * l1 + dd * dd - l2 * l2) / (2 * l1 * dd)))); base = math.atan2(zt, dx); lo = base - a; ex, ez = l1 * math.cos(lo), l1 * math.sin(lo); hi = math.atan2(zt - ez, dx - ex); S["lo"].rotation_euler.y = -lo; S["hi"].rotation_euler.y = -(hi - lo); S["tip"].rotation_euler.y = hi
        S["trafo"].pop(t, w("trafo", "transformer")); puff((-1.35 + x, -.9, 2.2), w("trafo", "transformer"), .8); touch = w("panto", "always") + .5
        bx = x + S["body"].location.x; top = [(bx + 24, -.05, 6.05), (bx - .75, -.05, 6.05), (bx - 1 + ex, -.08, 4.15 + ez), (bx - 1.0, -.08, 4.15), (bx - 1.0, -.1, 3.1)]; dots = []; back = []
        if touch < t < w("regen", "reverse"):
            dots += along(top[:2], 16, t, 5, 1.15) + along(top[1:], 5, t, 2.2)
            if t > w("trafo", "brings"): dots += along([(bx - 1.0, -.66, 2.9), (bx - .35, -.75, 2.35), (bx - .2, -.75, 1.95), (bx + MX - .1, -.45, AZ + .45)], 7, t, 1.8, .75)
            if w("trafo", "back") < t < w("slip", "steel"): dots += along([(bx + MX, -.5, AZ), (bx + FX, -.98, AZ), (bx + FX, -.98, RAIL + .06), (bx - 16, -.93, RAIL + .06)], 22, t, 4, .95)
        if w("regen", "sends") - .1 < t < w("air"): back += along([(bx + MX - .1, -.45, AZ + .45), (bx - .2, -.75, 1.95), (bx - .35, -.75, 2.35), (bx - 1.0, -.66, 2.9), (bx - .9, 0, 4.2), (bx - .75, 0, 6.05), (bx + 20, 0, 6.05)], 34, t, 5, 1.1)
        # --- slipping and sand
        sl = self.at(self.sp, t); q = random.Random(int(t * 12))
        if sl > 2: sparks += [((x + FX - .05 - q.random() * .9, -.93 + q.uniform(-.06, .06), RAIL + .03 + q.random() * .4), q.uniform(.5, 1.3), (0, q.uniform(.1, .6), 0)) for _ in range(22)]
        ts = w("sand", "sand"); S["sander"].pop(t, w("sand", "drop")); grains = []
        if ts - .1 < t < w("regen"):
            for i in range(90): u = ((t * 2.1 + i / 90 * 3.7) % 1); rr = random.Random(i); grains.append(((x + FX + .5 - .22 * u + rr.uniform(-.03, .03), -.88 + rr.uniform(-.04, .04), max(RAIL + .02, .74 - .5 * u * u)), 1, (0, 0, 0)))
        # --- brakes
        ta, tb2 = w("air", "air"), w("air2", "breaks"); S["brake"].pop(t, ta, w("end")); cl = ramp(t, w("air2", "close"), w("air2", "close") + .22); S["shoe"].location.x = RX + .56 + .13 * (1 - cl) - .06; S["pipe"].location = (RX + 1.74 + .35 * ramp(t, tb2, tb2 + .15), -.9, AZ + .4 - .1 * ramp(t, tb2, tb2 + .3)); S["pipe"].rotation_euler.y = .5 * ramp(t, tb2, tb2 + .25)
        if tb2 < t < w("end"):
            for i in range(14): u = (t * 2.4 + i / 14) % 1; f = 1 - ramp(t, tb2 + 1.0, tb2 + 2.4); rr = random.Random(i); f > .05 and puffs.append(((x + RX + 1.85 + 1.1 * u, -.95 + rr.uniform(-.25, .25) * u, AZ + .45 + rr.uniform(0, .6) * u), f * (.25 + 1.1 * u) * (1 - u) ** .5, (0, 0, 0)))
        if cl > .3 and self.at(self.V, t) > .12: sparks += [((x + RX + .32 + q.random() * .5, -.98, AZ - .3 - q.random() * .4), q.uniform(.5, 1.2), (0, q.uniform(.4, 1.1), 0)) for _ in range(18)]
        v = self.at(self.V, t)
        if v > 1.2 and not w("regen", "now") - 1.1 < t < w("regen", "back") + .3 and t < w("air") or t > w("end") and v > 1: wind = [((x - 4 + ((i * 1.7 - t * 9) % 12), -1.7 - .5 * (i % 3), 1.0 + (i * .77) % 3.6), (.9, 1, 1), (0, 0, 0)) for i in range(12)]
        # --- ending
        t1, t2 = w("end", "run") - .25, w("end2", "just") - .15; S["loco"].pop(t, t1, t2); puff((x, -.7, 1.6), t1, 2.2, 18); puff((x, -.7, 1.6), t2, 2.2, 18)
        if t > t2:
            for k in ("wire", "panto", "trafo", "sander", "motor", "pinion", "bull"): S[k].show(1 - ramp(t, t2, t2 + .25))
            W.e.scale = (1, 1, 1); W.e.location.z = 6 * ramp(t, t2, t2 + .4); dots = back = []
        if t > w("end"): dots = []
        place(S["puff"], puffs[:70]); place(S["dot"], dots[:60]); place(S["back"], back[:60]); place(S["grain"], grains); place(S["spark"], sparks[:60]); place(S["wind"], wind); self.camera(t, x); return self.horizon

    def camera(self, t, x):
        w = self.w; c = LOOP; up = Vector
        rel = lambda p: p   # every view: time it is reached, position, target, lens; "x" adds the train's position
        K = [(-1, (-5.0, -11.5, 3.9), (.1, 0, 2.7), 33, 1), (w("box", "train"), (-3.6, -11.2, 3.6), (.1, 0, 2.7), 35, 1), (w("curve") - .15, (-3.4, -11.1, 3.6), (.1, 0, 2.7), 35, 1),
             (w("curve") + .75, (c.x + 6.6, c.y + 2.6, 4.3), (c.x + 2.2, c.y + 8.6, 1.0), 42, 0), (w("cone") - .1, (c.x + 6.2, c.y + 3.2, 3.9), (c.x + 2.4, c.y + 8.6, 1.1), 44, 0),
             (w("cone") + 1.1, None, None, 52, 2), (w("cone2") + .01, None, None, 52, 2), (w("cone2", "so") - .2, None, None, 46, 2), (w("motor") - .3, None, None, 40, 2),
             (w("motor") + .75, (1.6, -10.4, 2.6), (0, -4.3, 1.8), 44, 0), (w("coil") + .4, (1.0, -9.3, 2.3), (0, -4.3, 1.82), 50, 0), (w("gear") - .1, (-.6, -9.2, 2.3), (0, -4.3, 1.82), 50, 0),
             (w("gear") + .9, (4.4, -3.7, 3.5), (1.2, -.2, 1.05), 44, 1), (w("gear", "small") - .1, (2.3, -4.2, 2.1), (1.3, -.45, 1.12), 50, 1), (w("gear2") + .3, (2.0, -4.0, 1.9), (1.32, -.5, 1.12), 50, 1), (w("wire") - .35, (2.4, -4.6, 2.2), (1.2, -.4, 1.15), 46, 1),
             (w("wire") + .8, (-5.2, -12.8, 3.0), (.2, 0, 3.7), 34, 1), (w("wire", "twenty"), (-5.0, -11.6, 3.1), (0, 0, 4.0), 36, 1), (w("panto") + .5, (-5.0, -7.6, 5.2), (-.6, 0, 4.7), 42, 1), (w("trafo") - .2, (-4.4, -7.2, 5.0), (-.6, 0, 4.7), 42, 1),
             (w("trafo", "transformer") - .1, (-2.6, -6.6, 3.2), (-.9, 0, 2.6), 44, 1), (w("trafo", "and") - .1, (-1.6, -6.8, 2.7), (-.2, 0, 2.0), 42, 1), (w("trafo", "back") + .5, (-2.2, -7.6, 2.2), (.4, 0, 1.6), 40, 1),
             (w("slip") + .3, (-2.0, -10.8, 2.6), (.3, 0, 2.7), 35, 1), (w("slip", "steel") - .1, (4.4, -5.0, 1.3), (1.5, -.8, 1.05), 46, 1), (w("sand", "grip") - .1, (4.0, -4.4, 1.25), (1.8, -.8, 1.0), 50, 1), (w("sand", "moving"), (4.8, -11.4, 2.5), (.4, 0, 3.0), 32, 1), (w("regen") - .1, (4.6, -11.6, 2.7), (.6, 0, 3.1), 32, 1),
             (w("regen", "now") + .2, (-1.0, -4.3, 1.2), (.98, -.3, 1.2), 50, 1), (w("regen", "sends") - .1, (-.7, -4.3, 1.25), (.98, -.3, 1.25), 48, 1), (w("regen", "back") + .5, (4.2, -11.0, 3.4), (0, 0, 3.6), 33, 1), (w("air") - .1, (4.0, -11.0, 3.2), (0, 0, 3.4), 33, 1),
             (w("air", "air") + .6, (.3, -4.7, 1.75), (-.85, -.9, 1.15), 44, 1), (w("air2", "close") + .5, (.0, -4.3, 1.6), (-.95, -.9, 1.12), 46, 1), (w("end") - .3, (-.2, -4.6, 1.7), (-.8, -.9, 1.2), 44, 1),
             (w("end") + .8, (5.2, -11.8, 2.9), (.3, 0, 3.0), 32, 1), (w("end", "and"), (4.8, -12, 3.0), (.2, 0, 2.9), 32, 1), (w("end2", "just"), (-5.0, -11.5, 3.9), (.1, 0, 2.7), 33, 1), (self.end + 2, (-5.0, -11.5, 3.9), (.1, 0, 2.7), 33, 1)]
        def view(k):
            _, p, q, l, m = k
            if m == 2:   # just behind the wheels on the curve, moving with them
                o = self.S["cw"]; a = o.rotation_euler.z - math.pi / 2; r = Vector((math.cos(a), math.sin(a), 0)); f = Vector((-r.y, r.x, 0)); b = o.location + LOOP; return b - f * 7.2 + r * .25 + Vector((0, 0, 1.9 + (50 - l) * .10)), b + Vector((0, 0, 1.35)), l
            o = Vector((x if m else 0, 0, 0)); return Vector(p) + o, Vector(q) + o, l
        i = max(j for j in range(len(K)) if K[j][0] <= t); i = min(i, len(K) - 2); k = ease((t - K[i][0]) / (K[i + 1][0] - K[i][0])); A, B = view(K[i]), view(K[i + 1]); p, q = A[0].lerp(B[0], k), A[1].lerp(B[1], k)
        if (A[0] - B[0]).length > 14: p.z += 3.2 * math.sin(math.pi * k)
        p += Vector((.05 * math.sin(t * .7), 0, .035 * math.sin(t * .9 + 1))); f = lerp(A[2], B[2], k); shake = min(1, self.at(self.sp, t) / 12) * .012; p += Vector((shake * math.sin(t * 90), 0, shake * math.sin(t * 77))); aim(p, q, f)
        d = q - p; pitch = math.atan2(d.z, math.hypot(d.x, d.y)); self.horizon = .5 + math.tan(pitch) * f / 36
