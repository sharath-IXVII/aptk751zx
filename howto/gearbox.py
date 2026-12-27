"""The gearbox: two toothed wheels, a cycle on a hill, the jeep, then three pairs in a box with sliding rings, the lever and reverse."""
from kit import *

Y = -7.5; LOW, TOP = 1.72, 2.34; D = TOP - LOW          # bench line, lower and upper shaft
GEARS = dict(g1=(-.95, 12, 36), g2=(-.25, 19, 29), g3=(.40, 28, 20), gr=(1.10, 10, 23)); R = D / 48   # x, teeth below, teeth above
RA, RB, SL = -.60, .75, .17                             # the two rings and how far they slide
BIG, SMALL = Vector((1.05, Y, 2.12)), Vector((.25, Y, 2.12)); RISE, FOOT = .24, -5.5; SLOPE = math.atan(RISE)   # the hill


class Movie(Film):
    USE = ("puff", "dot", "wind", "smoke")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, blue, white = (c[k] for k in "iron dark steel light brass orange blue white".split()); S["bench"] = self.bench((0, Y), 1.15); S["bench2"] = self.bench((.1, Y), 1.55); S["locked"] = mat("#ffb52e", glow=.95)
        # two wheels with teeth, a handle, a drum with a heavy weight
        q = S["small"] = Part(None, SMALL); q.add(gear(12, .20, .16, "y", depth=.055), orange); q.add(cyl(.05, .75, "y", 18, at=(0, .15, 0)), light); q.add(box(.07, .05, .34, .015, at=(0, -.16, .15)), steel); q.add(cyl(.035, .22, "y", 16, at=(0, -.28, .30)), c["wood2"]); q.add(ball(.05, (0, -.39, .30), sub=2), c["wood2"], smooth=True)
        q = S["big"] = Part(None, BIG); q.add(gear(36, .60, .14, "y", depth=.055, hole=.47), brass); q.add(cyl(.12, .20, "y", 28), brass); [q.add(box(.40, .09, .09, .01, at=(.30 * math.cos(a), 0, .30 * math.sin(a))), brass, rot=(0, 0, 0)) for a in (0, P)]; [q.add(rod((0, 0, .1 * s), (0, 0, .5 * s), .05, 8), brass) for s in (-1, 1)]
        q.add(box(.10, .02, .07, 0, at=(0, -.08, .53)), white); q.add(cyl(.05, .75, "y", 18, at=(0, .15, 0)), light); q.add(cyl(.32, .16, "y", 36, at=(0, .24, 0)), c["wood"]); [q.add(cyl(.36, .025, "y", 36, at=(0, y, 0)), c["wood3"]) for y in (.15, .33)]
        q = S["stand"] = Part(None, (0, Y, 0))
        for x in (SMALL.x, BIG.x): q.add(box(.13, .10, .98, .012, at=(x, .46, 1.66)), c["wood2"]); q.add(box(.36, .30, .07, .012, at=(x, .46, 1.21)), c["wood3"])
        q = S["weight"] = Part(None, (BIG.x + .33, Y + .24, .4)); q.add(lathe([(0, 0), (.19, 0), (.22, .05), (.22, .34), (.12, .42), (0, .42)], "z", 28), iron); q.add(ringm(.07, .04, .03, "y", 20, at=(0, 0, .46)), light); q.add(box(.20, .02, .13, 0, at=(0, -.215, .19)), white); [q.add(box(.03, .02, .09, 0, at=(x, -.226, .19)), dark) for x in (-.05, 0, .05)]; S["rope"] = self.stick(.014, c["wood3"])
        off, on = mat("#6a4a35"), mat("#ffe14a", glow=1.2); S["on"], S["off"] = on, off; S["lamp"] = []   # one lamp for every full turn
        for i, x in enumerate((SMALL.x - .24, SMALL.x, SMALL.x + .24, BIG.x)): q = Part(None, (x, Y - .1, 2.78 if i < 3 else 3.0)); q.add(ball(.085, sub=3), off, smooth=True); S["lamp"].append(q)
        # the cycle on the hill
        q = S["hill"] = Part(None, (0, Y, 0)); b = bmesh.new(); v = [b.verts.new((x, y, z)) for y in (-1.0, 1.0) for x, z in ((FOOT, 0), (FOOT + 12, 12 * RISE), (FOOT + 14, 12 * RISE), (FOOT + 15, 0))]; [b.faces.new(f) for f in ((v[0], v[1], v[2], v[3]), (v[7], v[6], v[5], v[4]), (v[0], v[4], v[5], v[1]), (v[1], v[5], v[6], v[2]), (v[2], v[6], v[7], v[3]))]; bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); q.add(b, mat(["#a0562f", "#b9683a", "#cc7d4a"], "ground", 1.2))
        q = S["bike"] = Part(None); red, L = mat("#d8432f"), 1.18; S["bw"] = []
        for x in (0, L):
            e = empty("bw", q.e, (x, 0, .42)); S["bw"].append(e); q.add(ringm(.42, .365, .06, "y", 40), c["tyre"], parent=e); q.add(ringm(.365, .335, .045, "y", 40), light, parent=e); q.add(cyl(.05, .14, "y", 16), dark, parent=e); [q.add(rod((0, 0, 0), (.34 * math.cos(a), 0, .34 * math.sin(a)), .007, 5), light, parent=e) for a in np.arange(8) * TAU / 8]
        BB = S["BB"] = Vector((.48, 0, .40)); seat, bar, r0 = Vector((.30, 0, 1.0)), Vector((1.02, 0, 1.12)), Vector((0, 0, .42)); [q.add(rod(a, b, .028, 10), red, smooth=True) for a, b in ((BB, seat), (BB, bar - Vector((0, 0, .15))), (seat - Vector((-.02, 0, .10)), bar - Vector((.01, 0, .06))), (r0, BB), (r0, seat - Vector((-.02, 0, .10))), (bar, Vector((L, 0, .42))))]
        q.add(box(.30, .16, .06, .025, at=(.28, 0, 1.03)), dark); q.add(rod(bar + Vector((0, -.22, .03)), bar + Vector((0, .22, .03)), .022, 10), dark); S["crk"] = empty("crk", q.e, BB); q.add(gear(16, .11, .03, "y", at=(0, -.09, 0)), brass, parent=S["crk"]); [q.add(rod((0, s * .11, 0), (0, s * .11, -s * .17), .018, 8), light, parent=S["crk"]) for s in (-1, 1)]
        S["cog"] = empty("cog", q.e, r0); q.add(gear(28, .20, .03, "y", at=(0, -.09, 0), hole=.12), orange, parent=S["cog"]); [q.add(rod(r0 + Vector((0, -.09, s * .195)), BB + Vector((0, -.09, s * .105)), .010, 6), dark) for s in (-1, 1)]
        S["man3"], S["head3"], S["arms3"] = driver(q.e, (.28, 0, 1.02)); S["leg"] = [self.stick(.06, c["navy"]) for _ in range(4)]; S["shoe"] = [Part(None) for _ in range(2)]; [z.add(ball(.07, sq=(1.5, .8, .7), sub=2), c["white"], smooth=True) for z in S["shoe"]]
        # the jeep
        jeep(S)
        # the gearbox
        E = S["E"] = empty("gearbox"); g = lambda k, at=(0, 0, 0): S.setdefault(k, Part(E, at)); q = g("case"); shell = mat("#7d95a6", "metal")
        q.add(box(2.62, .07, 1.62, .02, at=(.10, Y + .56, 2.06)), shell); q.add(box(2.62, 1.12, .07, .02, at=(.10, Y + .04, 1.225)), shell); [q.add(box(.07, 1.0, 1.62, .02, at=(x, Y + .06, 2.06)), shell) for x in (-1.21, 1.41)]; [q.add(box(.05, .05, 1.62, .01, at=(x, Y + .50, 2.06)), iron) for x in (-.42, .58)]
        for x in (-1.21, 1.41): [q.add(ringm(.13, .06, .12, "x", 28, at=(x, Y, z)), iron) for z in (LOW, TOP)]
        q = g("low", (0, Y, LOW)); q.add(cyl(.05, 2.95, "x", 20, at=(-.08, 0, 0)), light); q = g("out", (0, Y, TOP)); q.add(cyl(.055, 3.05, "x", 20, at=(.33, 0, 0)), light); q.add(box(.30, .03, .02, 0, at=(1.53, 0, .055)), orange)
        for k, (x, a, b) in GEARS.items():
            m = blue if k != "gr" else c["red"]; q = g(k + "a", (x, Y, LOW)); q.add(gear(a, a * R, .15, "x", depth=.05), m); q.add(box(.03, .03, .05, 0, at=(-.085, 0, a * R - .06)), white)
            q = g(k + "b", (x, Y, TOP)); q.add(gear(b, b * R, .13, "x", depth=.05), brass); q.add(box(.04, .05, .06, 0, at=(.05, 0, b * R - .07)), white); q.add(box(.04, .05, .06, 0, at=(-.05, 0, b * R - .07)), white)
            s = 1 if k in ("g1", "g3") else -1; q.add(cyl(.105, .10, "x", 24, at=(s * .11, 0, 0)), steel); [q.add(box(.10, .035, .035, 0, at=(s * .11, .11 * math.cos(z), .11 * math.sin(z))), steel) for z in np.arange(8) * TAU / 8]
        i, t = GEARS["gr"][1] * R, GEARS["gr"][2] * R; r = 9 * R; da, db = i + r, t + r; z = (da * da - db * db + D * D) / (2 * D); q = g("idler", (GEARS["gr"][0], Y - math.sqrt(max(.001, da * da - z * z)), LOW + z)); q.add(gear(9, r, .15, "x", depth=.05), orange); q.add(cyl(.03, .5, "x", 14, at=(.08, 0, 0)), light); q.add(box(.03, .03, .04, 0, at=(-.085, 0, r - .05)), white)
        for k, x in (("ringA", RA), ("ringB", RB)): q = g(k, (x, Y, TOP)); [q.add(ringm(.175, .11, .035, "x", 32, at=(s * .045, 0, 0)), orange) for s in (-1, 1)]; q.add(ringm(.145, .055, .07, "x", 32), orange); q.add(box(.13, .03, .04, 0, at=(0, 0, .172)), white)
        for k, x, x2 in (("forkA", RA, .0), ("forkB", RB, .16)): q = g(k, (0, Y, 0)); q.add(ringm(.20, .15, .035, "x", 24, at=(x, 0, TOP), a0=P / 2, a1=1.5 * P), steel); q.add(rod((x, 0, TOP + .17), (x, 0, TOP + .52), .03, 10), steel); q.add(rod((x, 0, TOP + .52), (x2, 0, TOP + .52), .03, 10), steel); q.add(box(.05, .12, .14, .01, at=(x2, 0, TOP + .55)), steel)
        q = g("lever", (.08, Y, TOP + .95)); q.add(rod((0, 0, -.42), (0, 0, .78), .032, 14), light); q.add(ball(.115, (0, 0, .84)), dark, smooth=True); q.add(ball(.075), iron, smooth=True); q = g("lid", (.10, Y, TOP + .95)); q.add(box(1.0, .5, .05, .015), shell)
        q = g("motor", (-1.72, Y, LOW)); q.add(box(.55, .74, .74, .05), c["red"]); [q.add(box(.05, .80, .80, .01, at=(-.18 + .12 * i, 0, 0)), iron) for i in range(4)]; q.add(cyl(.11, .10, "x", 24, at=(.30, 0, 0)), dark); q.add(cyl(.06, .30, "z", 16, at=(-.1, 0, .5)), iron)
        q = g("tyre", (1.78, Y, TOP)); q.add(lathe([(.26, -.12), (.46, -.12), (.50, -.08), (.50, .08), (.46, .12), (.26, .12), (.26, -.12)], "x", 40), c["tyre"]); q.add(cyl(.27, .15, "x", 32), light); q.add(cyl(.09, .27, "x", 20), brass); [q.add(cyl(.045, .18, "x", 12, at=(0, .17 * math.cos(a), .17 * math.sin(a))), dark) for a in np.arange(5) * TAU / 5]; q.add(box(.20, .05, .16, 0, at=(0, 0, .40)), orange); [q.add(box(.25, .045, .07, .005, at=(0, .495 * math.cos(a), .495 * math.sin(a)), ), dark) for a in np.arange(12) * TAU / 12]
        # two wheels again, for the ending
        q = S["again"] = Part(None, (0, -.6, 1.05)); q.add(gear(36, .60, .16, "y", depth=.055, hole=.45), brass, at=(.24, 0, 0)); q.add(cyl(.12, .20, "y", 28), brass, at=(.24, 0, 0)); [q.add(rod((.24 + .1 * math.cos(a), 0, .1 * math.sin(a)), (.24 + .5 * math.cos(a), 0, .5 * math.sin(a)), .05, 8), brass) for a in np.arange(4) * TAU / 4]; q.add(gear(12, .20, .16, "y", depth=.055), orange, at=(-.56, 0, 0), rot=(0, P / 12, 0))
        self.mechanic((-1.62, Y + 1.0, 1.0))

    def motion(self):
        w, q, hold = self.w, self.q, self.hold; self.turn0 = w("two", "turn") - .1; s0, s1 = w("slow", "three") - .4, w("slow", "once") + .25; self.lift = max(s1 + .5, w("slow", "stronger") - .9)
        a = 3.4 * hold(self.turn0, w("slow") - .35, .25); A = self.turned(a); A = A * 1.0; full = A[-1]; self.A = A + (TAU * math.ceil(full / TAU) - full) * q(w("slow") - .4, w("slow") + .05); self.s0, self.s1 = s0, s1; self.A += 3 * TAU * q(s0, s1) + 1.35 * TAU * q(self.lift, self.lift + 1.7)
        # the cycle climbs, the jeep starts slowly and then runs
        h0, h1 = w("cycle") - .1, w("car") + .1; self.PED = self.turned(min(6.0, 9.0 / (.55 * .42) / (h1 - h0)) * (.45 + .55 * q(w("cycle", "legs") - .3, w("cycle", "legs") + .2)) * hold(h0, h1, .3)); v = 1.0 * hold(w("car", "start") - .1, w("car", "highway") - .2, .5) + 5.0 * hold(w("car", "highway") - .1, w("box") + .4, .8); self.CV = v; X = self.turned(v); self.CX = X - X[-1] + 2.5
        g = w("end", "go") - .1; self.EV = 5.2 * q(g, g + 1.8); self.EX = self.turned(self.EV)
        # the gearbox: lower shaft, rings, wheel
        self.LOW = self.turned(4.6 * q(w("box", "engine") - .1, w("box", "engine") + .5)); L, W2, W3 = w("first", "locks") - .1, w("second", "way") - .05, w("second", "third") - .15; pu, r = w("lever", "pushes") - .15, w("rev", "small"); n1 = w("rev") - .05
        step = lambda t0: q(t0, t0 + .3)
        self.XA = SL * (-step(L) + 2 * step(W2) - step(W3 - .25) - step(pu + .3) + 2 * step(pu + .85) - step(n1)); self.XB = SL * (-step(W3) + step(pu) + step(r + .45)); f = lambda k: GEARS[k][1] / GEARS[k][2]
        v = 4.6 * (-f("g1") * (step(L + .15) - step(W2)) - f("g2") * (step(W2 + .2) - step(W3 - .2)) - f("g3") * (step(W3 + .15) - step(pu)) - f("g1") * (step(pu + .45) - step(pu + .85)) - f("g2") * (step(pu + 1.05) - step(n1)) + f("gr") * step(r + .65)); self.OUT = self.turned(v); self.VO = v
        self.on = [(L, W2, "g1"), (W2 + .2, W3 - .2, "g2"), (W3 + .1, pu, "g3"), (pu + .45, pu + .85, "g1"), (pu + 1.05, n1, "g2"), (r + .65, 1e9, "gr")]; self.idle = r - .15

    def act(self, t):
        S, w, F = self.S, self.w, self.F; two, cyc, car, bx, load, fin = w("two") - .15, w("cycle") - .1, w("car") - .1, w("box") - .1, w("end") - .05, w("end2", "just") - .15; tease = t < two
        self.between(S["bench"], t, (two + .02, cyc)); self.between(S["bench2"], t, (-9, two), (bx, load + .5)); self.puff((0, Y - .4, 1.9), two, 1.7, 16); self.puff((0, Y - .3, 1.6), cyc, 1.6, 14)
        self.puff((0, Y - .3, 1.4), bx, 1.6, 14)
        # --- two wheels
        a = self.at(self.A, t); ts, tb, tj = w("two", "small") - .15, w("two", "big") - .15, w("two", "join") - .05; kj = ramp(t, tj, tj + .4); S["small"].pop(t, ts, cyc); S["big"].pop(t, tb, cyc); S["small"].e.location = SMALL + Vector((-.35 * (1 - kj), 0, 0)); S["small"].e.rotation_euler.y = a; S["big"].e.rotation_euler.y = -a / 3 + P / 36; self.between(S["stand"], t, (tj - .1, cyc)); self.puff(SMALL + Vector((.2, -.2, 0)), tj + .35, .4, 7)
        up = self.at(self.A, t) - self.at(self.A, self.lift) if t > self.lift else 0; tw = self.lift - .55; S["weight"].pop(t, tw, cyc); z = .30 + .32 * up / 3; S["weight"].e.location.z = z
        if tw + .1 < t < cyc: self.span(S["rope"], (BIG.x + .33, Y + .24, z + .48), (BIG.x + .33, Y + .24, BIG.z))
        else: S["rope"].show(0)
        for i, q in enumerate(S["lamp"]):
            self.between(q, t, (w("slow") + .05 * i, self.lift - .5)); done = (a - self.at(self.A, self.s0)) / TAU if t > self.s0 else 0; lit = done > (i + .93 if i < 3 else 2.93); q.o[0].data.materials[0] = S["on"] if lit else S["off"]
        # --- the cycle climbs the hill
        ped = self.at(self.PED, t); d = ped * .55 * .42 + .7; S["hill"].pop(t, cyc + .03, car); S["bike"].pop(t, cyc + .2, car); c0 = Vector((FOOT + d * math.cos(SLOPE), Y - .1, d * math.sin(SLOPE))); B = S["bike"].e; B.location = c0; B.rotation_euler.y = -SLOPE; M = Matrix.Translation(c0) @ Matrix.Rotation(-SLOPE, 4, "Y"); S["crk"].rotation_euler.y = ped
        S["cog"].rotation_euler.y = ped * .55
        for e in S["bw"]: e.rotation_euler.y = ped * .55
        for i, s in enumerate((-1, 1)):
            foot = S["BB"] + Vector((s * .17 * math.sin(ped) * -1, s * .17, -s * .17 * math.cos(ped))); hip = Vector((.30, s * .12, 1.06)); dd = foot - hip; half = .42; h = math.sqrt(max(.0004, half * half - dd.length_squared / 4)); nrm = Vector((-dd.z, 0, dd.x)).normalized(); knee = (hip + foot) / 2 + nrm * h * (1 if nrm.x > 0 else -1)
            if cyc + .35 < t < car: self.span(S["leg"][2 * i], M @ hip, M @ knee); self.span(S["leg"][2 * i + 1], M @ knee, M @ foot); S["shoe"][i].show(1); S["shoe"][i].e.location = M @ (foot + Vector((.05, 0, .03))); S["shoe"][i].e.rotation_euler.y = -SLOPE
            else: S["leg"][2 * i].show(0); S["leg"][2 * i + 1].show(0); S["shoe"][i].show(0)
        S["man3"].show(1 if cyc + .2 < t < car else 0); S["head3"].rotation_euler = (0, .10 * math.sin(t * 4), .1 * math.sin(t)); [setattr(q, "rotation_euler", (0, .35, 0)) for q in S["arms3"]]
        # --- the jeep
        J = S["car"]; run = t < bx + .1
        if car < t < bx + .1: x, v = self.at(self.CX, t), self.at(self.CV, t); J.show(1); self.drive(t, x, v)
        elif t > load - .6: x, v = self.at(self.EX, min(t, fin)), self.at(self.EV, t); J.pop(t, load - .5, fin); self.drive(t, x, v, load + .9 < t < fin)
        else: J.show(0); x = v = 0
        self.fx, self.fz = (c0.x + .6, c0.z + .1) if cyc < t < car else (x, 0)
        if v > .15 and J.o[0].hide_render is False and t < fin: F["smoke"] += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        S["man2"].show(0 if J.o[0].hide_render else 1)
        # --- the gearbox: shown finished for a moment, then built
        low, out = (t * 4.6, -t * 4.6 / 3) if tease else (self.at(self.LOW, t), self.at(self.OUT, t)); E = S["E"]; tp = w("box", "pairs") - .4; gone = load + 1.15; g = lambda k, on: S[k].show(1) if tease else S[k].pop(t, on) if t < gone else S[k].show(0)
        g("case", bx + .15); g("low", tp - .1); g("out", tp - .05); g("motor", w("box", "engine") - .3); g("tyre", w("box", "wheel") - .35); g("ringA", w("first", "ring") - .25); g("ringB", w("first", "ring") - .1); lv = w("lever", "lever") - .35; [g(k, lv) for k in ("forkA", "forkB", "lever", "lid")]; g("idler", self.idle)
        for i, k in enumerate(GEARS):
            g(k + "a", tp + .22 * min(i, 2) + .3 * (i == 3)); g(k + "b", tp + .06 + .22 * min(i, 2) + .3 * (i == 3)); x0, a0, b0 = GEARS[k]; S[k + "a"].e.rotation_euler.x = low; S[k + "b"].e.rotation_euler.x = low * a0 / b0 if k == "gr" and (tease or t > self.idle) else 0 if k == "gr" else -low * a0 / b0 + (P / b0 if a0 % 2 == 0 else 0)
        S["low"].e.rotation_euler.x = low; S["idler"].e.rotation_euler.x = -low * GEARS["gr"][1] / 9; xa, xb = (-SL, 0) if tease else (self.at(self.XA, t), self.at(self.XB, t))
        for k in ("out", "tyre", "ringA", "ringB"): S[k].e.rotation_euler.x = out
        S["ringA"].e.location.x = RA + xa; S["ringB"].e.location.x = RB + xb; S["forkA"].e.location.x, S["forkB"].e.location.x = xa, xb; S["lever"].e.rotation_euler.y = math.asin(max(-1, min(1, (xa + xb) / .42)))
        hot = next((k for a1, b1, k in self.on if a1 < t < b1), None) if not tease else "g1"
        for k in GEARS: S[k + "b"].o[0].data.materials[0] = S["locked"] if k == hot else self.c["brass"]
        if w("box", "engine") + .3 < t < load:   # where the push goes
            x1 = GEARS[hot][0] if hot else 1.3; pt = lambda x, z: Vector((x, Y - .20, z)); F["dot"] += along([pt(-1.45, LOW), pt(x1, LOW)], 9, t, .9, 1.2)
            if hot: F["dot"] += along([pt(x1, LOW), pt(x1, TOP), pt(1.62, TOP)], 9, t, .9, 1.2)
        # --- into the jeep
        k = ramp(t, load, load + .85); s = lerp(1, .27, k); goal = Vector((.95 + self.at(self.EX, t), 0, 1.0)); mid = Vector((.1, Y, 2.0)); E.scale = (s,) * 3; E.location = mid.lerp(goal, k) - mid * s + Vector((0, 0, 2.2 * math.sin(P * k))); self.puff((1.2, -.5, 1.3), load + .95, .9)
        S["hood"].rotation_euler.y = -1.15 * (ramp(t, load - .3, load) - ramp(t, load + .75, load + 1.15)) if t > bx else 0
        self.puff((self.fx, -.6, 1.0), fin, 2.0, 18); q = S["again"]; q.e.location.x = self.at(self.EX, fin); q.pop(t, fin + .05); q.o[0].rotation_euler.y = -(t - fin) * .5 + P / 36; q.o[-1].rotation_euler.y = (t - fin) * 1.5
        self.between(S["man"], t, (-9, cyc), (bx + .1, load + .3)); self.moods(t, (w("come") + .3, w("two", "other"), w("slow", "stronger"), w("first", "strong"), w("rev", "backwards"), w("end", "go")), (w("box", "wheel"),))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); cyc, car, bx, load = w("cycle") - .1, w("car") - .1, w("box") - .1, w("end") - .05; two = w("two") - .15
        return [(-1, g(3.6, -7.6, 3.3), g(.05, 0, 2.15), 41), (two, g(3.2, -7.4, 3.1), g(.05, 0, 2.1), 42), (w("two", "small") + .1, g(1.2, -7.4, 2.7), g(.25, 0, 2.0), 45), (w("two", "join") + .3, g(1.1, -5.9, 2.6), g(.55, 0, 2.1), 46), (w("slow", "three"), g(1.0, -5.6, 2.6), g(.62, 0, 2.22), 46), (w("slow", "once") + .3, g(1.0, -5.6, 2.6), g(.62, 0, 2.22), 46), (self.lift + .3, g(1.7, -7.0, 2.3), g(.62, 0, 1.75), 46), (cyc, g(1.8, -7.0, 2.2), g(.62, 0, 1.75), 46),
                (cyc + .04, (.8, Y - 8.4, 1.7), (.1, Y, 1.05), 44, 1), (w("cycle", "easy"), (.3, Y - 7.0, 1.5), (0, Y, .98), 46, 1), (w("cycle", "legs") + .2, (-.2, Y - 5.4, 1.1), (-.2, Y, .88), 48, 1), (w("cycle", "climb") + .2, (.6, Y - 7.8, 1.7), (0, Y, 1.0), 45, 1), (car, (.8, Y - 8.2, 1.8), (0, Y, 1.0), 45, 1),
                (car + .04, (5.0, -8.4, 2.1), (.1, 0, 1.2), 42, 1), (w("car", "highway"), (4.6, -8.8, 1.9), (.2, 0, 1.2), 40, 1), (bx, (4.8, -10.0, 2.2), (0, 0, 1.35), 38, 1),
                (bx + .04, g(2.6, -9.6, 3.6), g(.05, 0, 2.0), 45), (w("box", "engine"), g(2.3, -8.0, 3.4), g(-.05, 0, 2.02), 45), (w("box", "upper"), g(2.2, -7.4, 3.5), g(0, 0, 2.1), 45), (w("box", "wheel"), g(3.6, -7.6, 3.2), g(.25, 0, 2.15), 45), (w("box", "neutral") + .3, g(3.4, -7.4, 3.2), g(.25, 0, 2.15), 45),
                (w("first", "ring"), g(1.2, -4.6, 3.5), g(-.55, 0, 2.25), 47), (w("first", "locks") + .4, g(1.0, -4.5, 3.4), g(-.6, 0, 2.2), 47), (w("first", "first") + .3, g(3.2, -7.4, 3.4), g(.2, 0, 2.12), 45), (w("second", "second"), g(2.8, -7.0, 3.5), g(.2, 0, 2.12), 45), (w("second", "third") + .4, g(3.4, -7.2, 3.3), g(.3, 0, 2.12), 45), (w("lever") - .1, g(3.2, -8.0, 3.3), g(.2, 0, 2.55), 45),
                (w("lever", "pushes"), g(1.9, -7.2, 3.5), g(.1, 0, 2.6), 45), (w("rev") + .1, g(2.0, -6.6, 3.3), g(.2, 0, 2.4), 45), (w("rev", "small") + .3, g(-.6, -4.6, 2.9), g(.95, 0, 2.1), 47), (w("rev", "backwards") - .2, g(.2, -5.4, 2.9), g(1.0, 0, 2.15), 46), (load - .1, g(1.2, -7.0, 3.0), g(.6, 0, 2.1), 45),
                (load + .6, (5.0, -11.8, 3.6), (.2, -.8, 1.7), 40), (w("end", "go") - .1, (5.4, -8.6, 2.5), (.2, 0, 1.35), 38, 1), (w("end", "go") + 1.8, (5.0, -9.4, 2.4), (.1, 0, 1.45), 36, 1), (w("end2", "just"), (1.4, -8.6, 2.3), (0, 0, 1.3), 38, 1), (w("end2", "just") + .9, (1.0, -5.9, 1.8), (0, -.5, 1.18), 42, 1), (self.end + 2, (.9, -5.5, 1.7), (0, -.5, 1.18), 42, 1)]
