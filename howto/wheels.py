"""Shaft, slanted gears, a turn seen from above, the differential, and the whole car without its body."""
from kit import *

Y, Z, WR = -7.5, 2.20, .62            # the axle over the bench, size of its wheels
ARC, RI, RO, A0, A1 = Vector((0, -10.6, 0)), 1.9, 3.7, math.radians(168), math.radians(14)   # the turn on the ground
CX = [1.62 + .33 * i for i in range(4)]; PH = (0, P, P, 0); CZ, OZ, CA, CL = .92, .56, .085, .30      # small engine: cylinders, shafts, crank, rod


def bevel(n, delta, R, face, bm=None, hole=.0, back=.06):
    """A gear with slanted teeth. The tip of its cone is at the origin, the gear sits up the z axis."""
    b = bmesh.new(); sd, cd = math.sin(delta), math.cos(delta); s1, s2 = R - face, R; m = 2 * R * sd / n
    f = lambda s, u: (s * sd + u * s / R * cd, s * cd - u * s / R * sd); p1, p2 = f(s1, -1.1 * m), f(s2, -1.1 * m)
    lathe([(hole, p1[1]), p1, p2, (p2[0] * .97, p2[1] + back), (hole, p2[1] + back), (hole, p1[1])], "z", 48, bm=b)
    for i in range(n):
        a = TAU * i / n; er, et = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0)); v = []
        for s in (s1, s2):
            for u, h in ((-1.2 * m, .95 * m), (1.0 * m, .42 * m)):
                r, z = f(s, u); v += [b.verts.new(er * r + Vector((0, 0, z)) + et * (g * h * s / R)) for g in (-1, 1)]
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): b.faces.new([v[k] for k in q])
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return b if bm is None else None


def tyre(q, c, r, x, par=None):
    """A wheel on the x axis."""
    k = r / .5; a = lambda bm, m, at=(x, 0, 0): q.add(bm, m, at=at, parent=par)
    a(lathe([(.26 * k, -.12), (.46 * k, -.12), (.50 * k, -.08), (.50 * k, .08), (.46 * k, .12), (.26 * k, .12), (.26 * k, -.12)], "x", 44), c["tyre"]); a(cyl(.27 * k, .15, "x", 32), c["light"]); a(cyl(.09 * k, .27, "x", 20), c["brass"]); [a(cyl(.045 * k, .18, "x", 12, at=(0, .17 * k * math.cos(g), .17 * k * math.sin(g))), c["dark"]) for g in np.arange(5) * TAU / 5]
    [a(box(.25, .045, .07, .005, at=(0, .495 * k * math.cos(g), .495 * k * math.sin(g))), c["dark"]) for g in np.arange(14) * TAU / 14]; a(box(.25, .06, .14 * k, 0, at=(0, 0, .43 * k)), c["orange"])


D1, D2 = math.atan(3), math.atan(1 / 3); TOX, TOY = (0, P / 2, 0), (-P / 2, 0, 0)


def axle(S, c, par, at, k, wheel, reach, turn=0):
    """Crown gear, pinion and the differential around `at`; local x = the axle, local y = the shaft. Keys start with k."""
    E = S[k] = empty(k, par, at); E.rotation_euler.z = turn; g = lambda n: S.setdefault(k + n, Part(E)); light, brass, blue, orange, steel = (c[z] for z in "light brass blue orange steel".split())
    q = g("pinion"); q.add(bevel(12, D2, .53, .20), orange, rot=TOY, smooth=False); q.add(cyl(.055, .5, "y", 18, at=(0, .78, 0)), light); q.add(cyl(.10, .07, "y", 20, at=(0, .62, 0)), steel)
    q = g("crown"); q.add(bevel(36, D1, .53, .16, hole=.33, back=.05), brass, rot=TOX)
    q = g("cage")
    for s in (-1, 1): q.add(box(.42, .12, .05, .01, at=(.03, 0, s * .385)), steel); q.add(cyl(.035, .30, "z", 14, at=(0, 0, s * .25)), light)
    q.add(ringm(.42, .36, .06, "x", 44, at=(-.20, 0, 0)), steel); S[k + "sp"] = []
    for s in (-1, 1): e = empty("sp", q.e); S[k + "sp"].append(e); q.add(bevel(12, P / 4, .30, .13, back=.04), blue, rot=(0 if s > 0 else P, 0, 0), parent=e)
    for n, s in (("L", -1), ("R", 1)):
        q = g(n); q.add(bevel(12, P / 4, .30, .13, back=.04), orange, rot=(0, s * P / 2, 0)); q.add(cyl(.055, reach - .22, "x", 18, at=(s * (reach + .22) / 2, 0, 0)), light); tyre(q, c, wheel, s * reach); q.add(box(.34, .025, .02, 0, at=(s * reach * .62, 0, .056)), c["dark"])


def spin(S, k, th, d):
    """th: how far the crown has turned, d: how far the right wheel is ahead."""
    S[k + "pinion"].e.rotation_euler.y = -3 * th + P / 12; S[k + "crown"].e.rotation_euler.x = th; S[k + "cage"].e.rotation_euler.x = th; S[k + "L"].e.rotation_euler.x = th - d + P / 12; S[k + "R"].e.rotation_euler.x = th + d + P / 12
    for e, s in zip(S[k + "sp"], (1, -1)): e.rotation_euler.z = -s * d


class Movie(Film):
    USE = ("puff", "dot", "wind", "smoke", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, blue, white, red = (c[k] for k in "iron dark steel light brass orange blue white red".split()); shell = mat("#7d95a6", "metal"); S["bench"] = self.bench((0, Y), 2.0)
        # the axle over the bench
        axle(S, c, None, (0, Y, Z), "a", WR, 1.75); E = S["a"]
        q = S["solid"] = Part(E); q.add(cyl(.055, 3.5, "x", 18), light); q.add(cyl(.34, .05, "x", 40, at=(.20, 0, 0)), steel); [tyre(q, c, WR, s * 1.75) for s in (-1, 1)]; [q.add(box(.34, .025, .02, 0, at=(s * 1.08, 0, .056)), dark) for s in (-1, 1)]
        for s in (-1, 1): q = S["st%d" % s] = Part(None, (s * 1.2, Y, 0)); q.add(box(.14, .18, Z - 1.26, .012, at=(0, 0, 1.18 + (Z - 1.26) / 2)), c["wood2"]); q.add(ringm(.13, .06, .14, "x", 28, at=(0, 0, Z)), iron); q.add(box(.34, .46, .07, .012, at=(0, 0, 1.21)), c["wood3"])
        q = S["gb"] = Part(E, (0, 2.55, 0)); q.add(box(.95, 1.0, 1.0, .10), shell); [q.add(box(1.01, .07, 1.06, .02, at=(0, y, 0)), iron) for y in (-.42, 0, .42)]; q.add(cyl(.16, .14, "y", 28, at=(0, -.55, 0)), iron); q.add(box(.6, .7, Z - .5, .02, at=(0, 0, -.5 - (Z - .5) / 2)), c["wood2"])
        q = S["long"] = Part(E, (0, 1.45, 0)); q.add(cyl(.065, 1.2, "y", 20), light); [q.add(cyl(.10, .12, "y", 20, at=(0, y, 0)), orange) for y in (-.52, .52)]; q.add(box(.03, .7, .02, 0, at=(0, 0, .066)), dark)
        # the turn, seen from above
        q = S["lanes"] = Part(None, ARC); arc = lambda r0, r1, m, z: q.add(ringm(r1, r0, .02, "z", 90, at=(0, 0, z), a0=A1 - .12, a1=A0 + .12), m); arc(RI - .62, RO + .62, mat(["#a34a34", "#b5563d", "#c4674a"], "ground", .8), .07); [arc(r - .025, r + .025, white, .085) for r in (RI - .60, (RI + RO) / 2, RO + .60)]
        q = S["roll"] = Part(None, ARC + Vector((0, 0, .08 + .46))); S["wi"], S["wo"] = empty("wi", q.e), empty("wo", q.e); tyre(q, c, .46, RI, S["wi"]); tyre(q, c, .46, RO, S["wo"]); q.add(cyl(.05, RO - RI, "x", 18, at=((RI + RO) / 2, 0, 0)), light); S["knot"] = Part(q.e, ((RI + RO) / 2, 0, 0)); S["knot"].add(cyl(.16, .5, "x", 28), red)
        S["tr"] = []; N = 44; col = (mat("#54d0ff", glow=1.0), mat("#ffc52e", glow=1.0), mat("#2a2426"))
        for r, m in ((RI, col[0]), (RO, col[1]), (RI, col[2])): S["tr"].append([Part(None, ARC) for _ in range(N)]); [p.add(ringm(r + .07, r - .07, .02, "z", 90 // N + 2, at=(0, 0, .10 if m is not col[2] else .115), a0=A0 - (A0 - A1) * (i + 1) / N, a1=A0 - (A0 - A1) * i / N), m) for i, p in enumerate(S["tr"][-1])]
        # the whole car without its body: engine in front (+x), wheels turning, everything open to the viewer
        C = S["C"] = empty("chassis"); g = lambda k, at=(0, 0, 0): S.setdefault(k, Part(C, at)); q = g("rails"); [q.add(box(5.1, .10, .14, .015, at=(.30, y, .38)), dark) for y in (-.46, .46)]; [q.add(box(.12, .92, .10, .015, at=(x, 0, .38)), dark) for x in (-2.2, -.9, .35, 1.3, 2.8)]
        axle(S, c, C, (-1.75, 0, OZ), "c", .50, .98, -P / 2)
        q = g("fw"); S["fwe"] = empty("fwe", q.e, (2.55, 0, .50)); S["fwe"].rotation_euler.z = -P / 2; S["fwr"] = empty("fwr", S["fwe"]); [tyre(q, c, .50, s * .98, S["fwr"]) for s in (-1, 1)]; q.add(cyl(.045, 1.9, "y", 16, at=(2.55, 0, .50)), light)
        q = g("eng"); q.add(box(1.36, .06, .95, .02, at=(2.115, .22, 1.15)), shell); q.add(box(1.36, .34, .05, .02, at=(2.115, .08, .66)), shell); q.add(box(1.40, .36, .14, .02, at=(2.115, .10, 1.62)), iron); S["pis"], S["thr"], S["con"] = [], [], []
        for x in CX: q.add(lathe([(.13, 1.12), (.155, 1.12), (.155, 1.56), (.13, 1.56), (.13, 1.12)], "z", 30, at=(x, 0, 0), a0=0, a1=P), steel); q.add(cyl(.022, .16, "z", 10, at=(x, 0, 1.74)), white); p = g("pis%d" % len(S["pis"]), (x, 0, 0)); p.add(cyl(.127, .12, "z", 28, bev=.01), orange); S["pis"].append(p)
        q = g("crk", (0, 0, CZ)); q.add(cyl(.045, .3, "x", 16, at=(CX[0] - .22, 0, 0)), light)
        for x, a in zip(CX, PH): y, z = -CA * math.sin(a), CA * math.cos(a); [q.add(box(.045, .10, .20, .01, at=(x + s * .06, 0, z / 2)), red) for s in (-1, 1)]; q.add(cyl(.032, .12, "x", 14, at=(x, 0, z)), light); q.add(cyl(.045, .19, "x", 14, at=(x + .165, 0, 0)), light); s = self.stick(.026, blue); s.e.parent = C; S["con"].append(s)
        q = g("fly", (1.20, 0, CZ)); q.add(cyl(.27, .09, "x", 48, bev=.015), iron); q.add(ringm(.285, .24, .04, "x", 48), steel); q.add(box(.10, .04, .10, 0, at=(0, 0, .22)), orange)
        q = g("dis", (1.08, 0, CZ)); q.add(cyl(.24, .06, "x", 48, bev=.012), blue); q.add(ringm(.23, .13, .03, "x", 48, at=(.04, 0, 0)), mat("#8a4b2a", "ground", 9)); q.add(cyl(.08, .16, "x", 24, at=(-.08, 0, 0)), steel); q.add(box(.07, .04, .09, 0, at=(0, 0, .19)), white)
        G = S["pairs"] = [(.66, .11, .25), (.42, .16, .20), (.18, .20, .16)]; q = g("case"); q.add(box(.86, .05, 1.0, .02, at=(.42, .34, .74)), shell); q.add(box(.86, .55, .05, .02, at=(.42, .08, .24)), shell); q = g("gin", (0, 0, CZ)); q.add(cyl(.032, .98, "x", 16, at=(.55, 0, 0)), light); [q.add(gear(int(r * 100), r, .10, "x", at=(x, 0, 0), depth=.04), blue) for x, r, _ in G]
        q = g("gou", (0, 0, OZ)); q.add(cyl(.036, .95, "x", 16, at=(.32, 0, 0)), light); S["og"] = [q.add(gear(int(r * 100), r, .09, "x", at=(x, 0, 0), depth=.04), brass) for x, _, r in G]
        q = g("pro", (0, 0, OZ)); q.add(cyl(.05, 1.02, "x", 18, at=(-.56, 0, 0)), light); [q.add(cyl(.08, .10, "x", 18, at=(x, 0, 0)), orange) for x in (-.10, -1.02)]; q.add(box(.7, .02, .02, 0, at=(-.56, 0, .05)), dark)
        q = g("lift"); [q.add(box(.26, .7, .20, .02, at=(x, 0, .20)), c["wood2"]) for x in (-1.1, 1.0)]
        jeep(S); q = S["again"] = Part(None); q.add(lathe([(.36, 0), (.44, 0), (.44, 1.06), (.36, 1.06), (.36, 0)], "z", 40), shell); [q.add(ringm(.50, .44, .07, "z", 40, at=(0, 0, z)), iron) for z in (.06, 1.0)]
        S["locked"] = mat("#ffb52e", glow=.95); self.mechanic((-2.2, Y + 1.25, 1.0))

    def motion(self):
        w, q, hold = self.w, self.q, self.hold; b0 = w("bevel", "big") + .15; ct = w("cut") - .1; sp = w("cut", "spin") - .1; s0, c0, nm, al = w("straight") - .1, w("corner", "turn") - .1, w("name") + .3, w("all") - .1
        self.TH = self.turned(2.6 * hold(b0, w("turn") - .3, .5) + 2.4 * q(s0, s0 + .8) * (1 - q(al - .5, al - .1))); self.DF = self.turned(1.5 * hold(sp, s0 - .25, .2) + 1.25 * q(c0, c0 + .7) * (1 - q(nm, nm + .8)))
        g0, g1 = w("turn", "watch") - .1, max(w("turn", "one") + .3, w("turn", "watch") + 4.0); k0, k1 = w("scrape", "scrape") - .7, w("scrape", "fights") + .9; self.run = lambda t: ((t - g0) / (g1 - g0) if t < w("scrape", "fixed") - .2 else (t - k0) / (k1 - k0))
        # the whole car: engine first, then clutch, gearbox and all behind it
        e, j, h, r = w("all", "push") - .25, w("all", "joins") - .1, w("all", "chooses") - .1, w("all", "roll") - .15; self.r = r; f = .11 / .25; self.CR = self.turned(5.5 * q(e, e + .6)); self.IN = self.turned(5.5 * q(j, j + .5)); self.OU = self.turned(5.5 * f * q(h, h + .5)); self.CV = 5.5 * f / 3 * .50 * 2.4 * q(r + .15, r + 1.4); self.X = self.turned(self.CV); self.h = h
        en = w("end") - .1; self.EV = 4.8 * q(en - .3, en + 1.2); self.EX = self.turned(self.EV)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; tu, ct, al, en, fin = w("turn") - .1, w("cut") - .1, w("all") - .1, w("end") - .1, w("end2") - .1; benchy = t < tu or ct < t < al; road = tu < t < ct; car = al < t < en
        S["bench"].show(1 if benchy else 0)
        # --- over the bench
        A = t < tu; at = lambda k, on, ok=True: S[k].pop(t, on) if ok and benchy else S[k].show(0); sh = w("shaft", "join") + .1; wh = w("across", "wheels") - .25; pi, cr = w("bevel", "small") - .25, w("bevel", "big") - .3; hf, sd = w("cut", "half") - .25, w("cut", "two", 1) - .25
        at("gb", w("shaft", "gearbox") - .3 if A else -9); at("long", sh if A else -9); at("apinion", pi if A else -9); at("acrown", cr if A else -9); cu = w("cut", "cut") + .05; at("solid", wh, A) if A else S["solid"].show(1 if ct < t < cu + .05 else 0); [at("st%d" % s, wh + .1 if A else -9) for s in (-1, 1)]
        at("aL", cu, not A); at("aR", cu, not A); at("acage", sd, not A); th, d = self.at(self.TH, t), self.at(self.DF, t); spin(S, "a", th, d); S["solid"].e.rotation_euler.x = th; S["long"].e.rotation_euler.y = -3 * th
        gap = .35 * ramp(t, cu, cu + .35) * (1 - ramp(t, sd + .5, sd + .9)); S["aL"].e.location.x, S["aR"].e.location.x = -gap, gap; self.puff((.2, Y - .3, Z), cu, .7, 10); self.puff((0, Y - .4, Z), sd, .6, 8)
        [self.puff((s * 1.75, Y - .4, Z), wh, .7, 8) for s in (-1, 1)]; self.puff((0, Y - .5, 2.0), al, 2.0, 18); self.puff((0, Y - .5, 2.0), tu, 2.0, 18)
        if A and t > w("shaft", "turning"): F["dot"] += along([Vector((-.0, Y + z, Z + .16)) for z in (1.95, .75)], 6, t if t > cr + .3 else t * .5, .9, 1.1) if t > sh + .3 else []
        if A and t > cr + .4: F["dot"] += [q for s in (-1, 1) for q in along([Vector((s * .35, Y - .10, Z + .08)), Vector((s * 1.55, Y - .10, Z + .08))], 5, t, .9, 1.1)]
        if t > w("straight") and benchy: x = self.at(self.DF, t + .05) - d; F["dot"] += along([Vector((-.45, Y - .10, Z + .08)), Vector((-1.55, Y - .10, Z + .08))], 5, self.L(t), .9, 1.1) + along([Vector((.45, Y - .10, Z + .08)), Vector((1.55, Y - .10, Z + .08))], 5, self.R(t), .9, 1.1)
        # --- the turn from above
        k = min(1, max(0, self.run(t))); k = k * k * (3 - 2 * k) * .3 + k * .7; an = A0 + (A1 - A0) * k; bad = t > w("scrape", "fixed") - .2; S["lanes"].show(1 if road else 0); S["roll"].show(1 if road else 0); S["knot"].pop(t, w("scrape", "fixed") - .15, ct) if road else S["knot"].show(0); S["roll"].e.rotation_euler.z = an; go = (A0 - an); mid = (RI + RO) / 2; S["wi"].rotation_euler.x = go * (mid * 1.5 if bad else RI) / .46; S["wo"].rotation_euler.x = go * (mid if bad else RO) / .46
        for tr, r, on in zip(S["tr"], (RI, RO, RI), (not bad, True, bad)):
            for i, p in enumerate(tr): p.show(1 if road and on and i < k * len(tr) else 0)
        if road and bad and 0 < k < 1: c = ARC + Vector((RI * math.cos(an), RI * math.sin(an), .15)); F["smoke"] += [(c + Vector((.3 * math.sin(i * 2.3) + .2 * u, .2 * math.cos(i * 1.7) + .5 * u, .8 * u)), (.5 + 1.1 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(14) for u in [(t * 1.3 + i / 14) % 1]]; r = random.Random(int(t * 15)); F["spark"] += [(c + Vector((r.uniform(-.3, .3), r.uniform(-.4, .1), r.uniform(-.05, .15))), r.uniform(.5, 1.2), (0, r.random() * 3, r.random() * 3)) for _ in range(8)]
        # --- the whole car
        x = self.at(self.X, min(t, en)); S["C"].location = (x, 0, .16 * (1 - ramp(t, self.r - .05, self.r + .2)) + .008 * math.sin(t * 50) * (car and t > w("all", "push"))); cth, ith, oth = self.at(self.CR, t), self.at(self.IN, t), self.at(self.OU, t); n0 = al + .1; seq = dict(rails=0, fw=.15, eng=.3, crk=.4, fly=.55, dis=.6, case=.7, gin=.75, gou=.8, pro=.95, cpinion=1.05, ccrown=1.1, ccage=1.1, cL=1.15, cR=1.15, **{f"pis{i}": .4 for i in range(4)})
        for k_, dl in seq.items(): S[k_].pop(t, n0 + dl) if car else S[k_].show(0)
        S["lift"].pop(t, n0, self.r) if car else S["lift"].show(0); S["crk"].e.rotation_euler.x = cth; S["fly"].e.rotation_euler.x = cth; S["dis"].e.rotation_euler.x = ith; S["dis"].e.location.x = 1.08 - .07 * (1 - ramp(t, w("all", "joins") - .2, w("all", "joins") + .05)); S["gin"].e.rotation_euler.x = ith; S["gou"].e.rotation_euler.x = -oth; S["pro"].e.rotation_euler.x = -oth
        for p, s, cx, a in zip(S["pis"], S["con"], CX, PH):
            a += cth; py, pz = -CA * math.sin(a), CZ + CA * math.cos(a); top = pz + math.sqrt(CL * CL - py * py); p.e.location.z = top
            if car and t > n0 + .7: self.span(s, (cx, py, pz), (cx, 0, top))
            else: s.show(0)
        spin(S, "c", oth / 3, 0); S["cpinion"].e.rotation_euler.y = -oth + P / 12; S["fwr"].rotation_euler.x = x / .50; S["og"][0].data.materials[0] = S["locked"] if car and t > self.h else self.c["brass"]
        wheel = x / .50 if t > self.r + .15 else 0
        if car and t > self.r: base = self.at(self.OU, self.r) / 3; spin(S, "c", base + x / .50, 0); S["cpinion"].e.rotation_euler.y = -3 * (base + x / .50) + P / 12
        if car and t > w("all", "push"):   # where the push has come to
            o = lambda a, y, z: Vector((x + a, y, z)); path = [o(2.75, -.22, CZ), o(1.15, -.30, CZ), o(.66, -.30, CZ), o(.66, -.30, OZ), o(-.1, -.14, OZ), o(-1.15, -.14, OZ), o(-1.65, -.14, OZ)]; far = 1 + sum(t > w("all", k_) - .05 for k_ in ("joins", "chooses")) + (t > w("all", "chooses") + .3) + sum(t > w("all", k_) - .05 for k_ in ("carries", "shares")); F["dot"] += along(path[:far + 1], 4 * far, t, 1.0, 1.2)
            if t > w("all", "shares"): F["dot"] += [q for s in (-1, 1) for q in along([o(-1.75, s * .25, OZ + .06), o(-1.75, s * .85, OZ + .06)], 4, t, .9, 1.2)]
        v = self.at(self.CV, t) if car else 0
        if v > 1.2: F["wind"] += [((x - 4 + ((i * 1.7 - t * 7) % 12), -1.7 - .4 * (i % 3), .9 + (i * .57) % 2.0), (.7, 1, 1), (0, 0, 0)) for i in range(9)]
        # --- the car on the road, and the tube
        J = S["car"]; ex = self.at(self.EX, min(t, fin)); y0 = self.at(self.X, en) - 1.0; J.show(1) if en < t < fin else J.show(0); S["man2"].show(1 if en < t < fin else 0)
        if t > en: self.drive(t, y0 + ex, self.at(self.EV, t), t < fin); self.fx = y0 + ex
        else: self.fx = x if car else 0
        if en < t < fin: F["smoke"] += [((self.fx - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        self.puff((self.at(self.X, en), -.7, 1.0), en, 2.2, 20); self.puff((self.fx, -.6, 1.0), fin, 2.0, 18); q = S["again"]; q.e.location = (self.fx, -.4, .1); q.pop(t, fin + .05)
        S["man"].show(1 if benchy else 0); self.moods(t, (w("bevel", "right"), w("name", "differential"), w("end", "off")), (w("across", "corner") - .4,))
    def L(self, t): return (self.at(self.TH, t) - self.at(self.DF, t)) * .42
    def R(self, t): return (self.at(self.TH, t) + self.at(self.DF, t)) * .42

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); tu, ct, al, en = w("turn") - .1, w("cut") - .1, w("all") - .1, w("end") - .1; c = lambda x, y, z: (ARC.x + x, ARC.y + y, z)
        return [(-1, g(3.0, -2.6, 3.7), g(-.1, 1.9, 2.1), 44), (w("shaft", "shaft") + .4, g(2.4, -2.8, 3.8), g(0, 1.4, 2.1), 46), (w("across", "wheels"), g(1.6, -5.6, 4.4), g(0, .4, 2.0), 46), (w("bevel"), g(1.0, -5.0, 4.5), g(0, .3, 2.05), 47), (w("bevel", "small"), g(-1.0, -2.8, 4.0), g(.05, .22, 2.15), 48), (w("bevel", "right"), g(-1.2, -2.9, 4.0), g(.08, .20, 2.15), 48), (tu, g(-.4, -6.0, 4.6), g(0, .3, 2.0), 42),
                (tu + .04, c(.5, -4.6, 7.4), c(0, 1.75, .1), 54), (w("track"), c(0, -4.0, 8.0), c(0, 1.8, .1), 54), (w("scrape"), c(-.6, -4.8, 7.0), c(0, 1.8, .1), 54), (w("scrape", "scrape") + .2, c(-1.4, -4.4, 4.2), c(-.8, 1.7, .2), 54), (ct, c(1.2, -4.4, 4.0), c(.6, 1.8, .2), 52),
                (ct + .04, g(-.6, -5.8, 3.6), g(0, 0, 2.1), 48), (w("cut", "half") + .3, g(-.7, -4.0, 3.4), g(0, 0, 2.12), 46), (w("cut", "two", 1), g(-.6, -2.7, 3.0), g(.0, 0, 2.18), 50), (w("cut", "spin") + .3, g(-.4, -2.5, 2.9), g(.0, 0, 2.19), 50), (w("straight", "spin"), g(-.8, -3.0, 3.1), g(0, 0, 2.18), 48), (w("straight", "together"), g(-.6, -5.6, 3.3), g(0, 0, 2.12), 50), (w("corner", "begin"), g(-.3, -3.4, 3.0), g(0, 0, 2.16), 47), (w("corner", "slows"), g(.2, -5.8, 3.2), g(0, 0, 2.12), 50), (w("name", "differential"), g(.6, -3.4, 3.2), g(0, 0, 2.16), 47), (al, g(.4, -5.8, 3.5), g(0, 0, 2.1), 47),
                (al + .04, (1.2, -8.4, 4.4), (.4, 0, .75), 42, 1), (w("all", "push") - .1, (2.7, -4.2, 2.5), (2.05, 0, 1.08), 44, 1), (w("all", "crankshaft") + .3, (2.5, -3.8, 2.2), (2.0, 0, 1.0), 44, 1), (w("all", "joins"), (1.6, -3.2, 2.2), (1.15, 0, .90), 46, 1), (w("all", "chooses"), (.9, -3.2, 2.2), (.45, 0, .74), 46, 1), (w("all", "carries"), (-.2, -3.8, 2.4), (-.55, 0, .58), 45, 1), (w("all", "shares"), (-3.3, -2.5, 2.7), (-1.6, .05, .52), 44, 1), (w("all", "roll") + .3, (2.2, -8.0, 3.6), (.4, 0, .75), 48, 1), (w("front", "front"), (3.6, -7.6, 3.0), (.5, 0, .75), 54, 1), (en, (3.4, -8.4, 2.8), (.3, 0, .8), 54, 1),
                (en + .04, (4.4, -8.4, 2.2), (.3, 0, 1.05), 54, 1), (w("end", "off"), (5.2, -9.4, 2.4), (.1, 0, 1.1), 52, 1), (w("end2", "just") - .3, (1.4, -7.6, 2.0), (0, 0, 1.0), 40, 1), (w("end2", "tube") + .3, (.9, -5.6, 1.7), (0, -.4, .72), 42, 1), (self.end + 2, (.7, -5.2, 1.6), (0, -.4, .72), 42, 1)]
