"""The clutch: two plates, one turned by the engine, one going to the wheels; the spring, the pedal, a red light, and what a careless foot does."""
from kit import *

Y, Z = -7.5, 2.12                       # the shaft over the bench
XA = -.34; XB = XA + .06 + .045 + .045  # the engine's plate, and the other one when they touch
WIDE, OPEN = .50, .20                   # how far apart: at the beginning, and with the pedal pressed
PIV = Vector((1.18, Y - .86, 1.95)); COLLAR = .80


class Movie(Film):
    USE = ("puff", "dot", "wind", "smoke", "warm", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, blue, white, red = (c[k] for k in "iron dark steel light brass orange blue white red".split()); S["bench"] = self.bench((.05, Y), 1.55); E = S["E"] = empty("clutch"); g = lambda k, at=(0, 0, 0): S.setdefault(k, Part(E, at))
        S["liningmat"], S["hotmat"] = mat("#8a4b2a", "ground", 9), mat("#ff5a2a", glow=1.0)
        q = g("motor", (-1.62, Y, Z)); q.add(box(.60, .84, .84, .05), red); [q.add(box(.05, .90, .90, .01, at=(-.20 + .13 * i, 0, 0)), iron) for i in range(4)]; q.add(cyl(.13, .10, "x", 24, at=(.33, 0, 0)), dark); q.add(cyl(.07, .32, "z", 16, at=(-.1, .1, .56)), iron); q.add(box(.44, .5, .52, .02, at=(0, 0, -.66)), c["wood2"])
        q = g("A", (XA, Y, Z)); q.add(cyl(.58, .12, "x", 56, bev=.02), iron); q.add(ringm(.60, .52, .05, "x", 56), steel); q.add(cyl(.07, 1.05, "x", 24, at=(-.52, 0, 0)), light); [q.add(cyl(.05, .03, "x", 14, at=(-.07, .30 * math.cos(a), .30 * math.sin(a))), light) for a in np.arange(6) * TAU / 6]; q.add(box(.135, .10, .15, 0, at=(0, 0, .50)), orange); q.add(ringm(.50, .22, .012, "x", 56, at=(.062, 0, 0)), light)
        q = g("B", (XB, Y, Z)); q.add(cyl(.54, .09, "x", 56, bev=.015), blue); q.add(cyl(.15, .14, "x", 32, at=(.10, 0, 0)), steel); [q.add(ringm(.21, .10, .035, "x", 32, at=(x, 0, 0)), steel) for x in (.15, .24)]; q.add(box(.105, .10, .15, 0, at=(0, 0, .46)), white); [q.add(cyl(.045, .10, "x", 14, at=(0, .30 * math.cos(a), .30 * math.sin(a))), dark) for a in np.arange(4) * TAU / 4 + .6]
        q = g("lining", (XB, Y, Z)); S["lin"] = q.add(ringm(.52, .27, .045, "x", 56, at=(-.067, 0, 0)), S["liningmat"]); [q.add(box(.012, .02, .24, 0, at=(-.092, .395 * math.sin(a), .395 * math.cos(a)), ), dark, rot=(0, 0, 0)) for a in (0, P)]; [q.add(box(.012, .24, .02, 0, at=(-.092, .395 * s, 0)), dark) for s in (-1, 1)]
        q = g("shaft", (0, Y, Z)); q.add(cyl(.06, 1.95, "x", 24, at=(XB + .90, 0, 0)), light); [q.add(box(.6, .025, .02, 0, at=(1.12, .058 * math.cos(a), .058 * math.sin(a))), orange) for a in (0, P)]
        for k, x in (("st1", -1.02), ("st2", 1.10)): q = g(k, (x, Y, 0)); q.add(box(.12, .20, Z - 1.18, .012, at=(0, 0, 1.18 + (Z - 1.18) / 2 - .06)), c["wood2"]); q.add(ringm(.15, .065, .14, "x", 28, at=(0, 0, Z)), iron); q.add(box(.30, .46, .07, .012, at=(0, 0, 1.21)), c["wood3"])
        q = g("spring", (0, Y, Z)); S["coil"] = empty("coil", q.e); n = 72; pts = [Vector((i / n, .15 * math.cos(TAU * 6 * i / n), .15 * math.sin(TAU * 6 * i / n))) for i in range(n + 1)]; b = bmesh.new(); [rod(u, v, .024, 7, bm=b) for u, v in zip(pts, pts[1:])]; q.add(b, mat("#ffd24a", "metal"), parent=S["coil"], smooth=True); q.add(cyl(.20, .06, "x", 32, at=(COLLAR + .03, 0, 0)), iron)
        q = g("tyre", (1.62, Y, Z)); q.add(lathe([(.26, -.12), (.46, -.12), (.50, -.08), (.50, .08), (.46, .12), (.26, .12), (.26, -.12)], "x", 40), c["tyre"]); q.add(cyl(.27, .15, "x", 32), light); q.add(cyl(.09, .27, "x", 20), brass); [q.add(cyl(.045, .18, "x", 12, at=(0, .17 * math.cos(a), .17 * math.sin(a))), dark) for a in np.arange(5) * TAU / 5]; q.add(box(.25, .05, .16, 0, at=(0, 0, .40)), orange); [q.add(box(.25, .045, .07, .005, at=(0, .495 * math.cos(a), .495 * math.sin(a))), dark) for a in np.arange(12) * TAU / 12]
        # the fork that pulls the plate back, its cable and the pedal
        q = g("fork", (XB + .195, Y, 1.24)); S["fk"] = empty("fk", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["fk"], smooth=sm); f(rod((0, -.30, 0), (0, -.30, 1.30), .035, 12), steel); f(rod((0, -.30, .88), (0, -.17, .88), .03, 10), steel); f(ball(.055, (0, -.30, 1.30), sub=2), orange, True); q.add(box(.20, .16, .10, .01, at=(0, -.30, -.02)), iron)
        q = g("pedal", PIV); S["pd"] = empty("pd", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["pd"], smooth=sm); f(rod((0, 0, -.52), (0, 0, .60), .035, 12), dark); f(box(.06, .30, .24, .02, at=(.02, 0, -.55)), orange); [f(box(.03, .26, .025, 0, at=(.06, 0, -.62 + .07 * i)), dark) for i in range(3)]; f(ball(.05, (0, 0, .60), sub=2), orange, True); q.add(cyl(.055, .30, "y", 18, at=(0, .06, 0)), iron); q.add(box(.10, .10, .80, .01, at=(0, .20, -.38)), c["wood2"]); S["cable"] = self.stick(.014, mat("#ffd24a", "metal")); S["cable"].e.parent = E
        q = g("shoe", PIV); S["sh"] = empty("sh", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["sh"], smooth=sm); f(box(.05, .19, .40, .02, at=(.10, 0, -.50)), white); f(ball(.12, (.20, 0, -.52), (.95, .80, 1.65)), red, True); f(rod((.24, 0, -.40), (.52, -.04, .10), .085, 16), c["navy"], True); f(ball(.10, (.235, 0, -.40), sub=2), c["navy"], True)
        q = g("stick", (.62, Y - .86, 1.22)); q.add(cyl(.16, .06, "z", 28), iron); S["gl"] = empty("gl", q.e); q.add(rod((0, 0, 0), (0, 0, .62), .025, 12), light, parent=S["gl"]); q.add(ball(.095, (0, 0, .66)), dark, parent=S["gl"], smooth=True); q.add(ball(.10, (0, 0, .03), (1, 1, .7)), c["tyre"], parent=S["gl"], smooth=True)
        # two hands
        skin = mat("#8a5636"); S["hand"] = []
        for s in (-1, 1):
            q = Part(None, (0, 0, 0)); S["hand"].append(q); q.add(box(.13, .44, .46, .045, at=(s * .065, 0, 0)), skin, smooth=True); q.add(rod((s * .065, 0, -.20), (s * .20, .02, -.62), .12, 18), skin, smooth=True); q.add(rod((s * .15, .015, -.48), (s * .30, .03, -.95), .17, 20), c["navy"], smooth=True)
            for i in range(4): a, b_ = Vector((s * .06, -.165 + .11 * i, .18)), Vector((s * .06, -.185 + .123 * i, .18 + (.36, .44, .42, .30)[i])); q.add(rod(a, b_, .054, 12), skin, smooth=True); q.add(ball(.054, tuple(b_), sub=2), skin, smooth=True)
            a, b_ = Vector((s * .07, -.20, -.06)), Vector((s * .08, -.42, .16)); q.add(rod(a, b_, .056, 12), skin, smooth=True); q.add(ball(.056, tuple(b_), sub=2), skin, smooth=True)
        # the jeep and a traffic light
        jeep(S); q = S["light"] = Part(None, (2.75, 1.75, 0)); q.add(cyl(.07, 2.6, "z", 18, at=(0, 0, 1.3)), iron); q.add(cyl(.2, .08, "z", 24, at=(0, 0, .04)), dark); q.add(box(.44, .34, 1.20, .04, at=(0, 0, 3.05)), dark); S["lamp"] = []; S["off"] = mat("#4a4f57"); S["lit"] = [mat("#ff3b2e", glow=1.25), mat("#ffc62e", glow=1.2), mat("#3ce06a", glow=1.2)]
        for i in range(3): S["lamp"].append(q.add(cyl(.13, .05, "y", 28, at=(-.0, -.18, 3.42 - .37 * i)), S["off"])); q.add(ringm(.16, .13, .16, "y", 28, at=(0, -.22, 3.42 - .37 * i), a0=P, a1=TAU), dark)
        q = S["again"] = Part(None, (0, -.6, 1.05)); q.add(cyl(.50, .10, "y", 56, bev=.015), iron, at=(-.36, .22, .12)); q.add(ringm(.44, .20, .012, "y", 56), light, at=(-.36, .16, .12)); q.add(cyl(.47, .09, "y", 56, bev=.015), blue, at=(.36, 0, -.06)); q.add(ringm(.46, .24, .045, "y", 56), S["liningmat"], at=(.36, -.06, -.06)); [q.add(cyl(.09, .14, "y", 28), steel, at=(x, y, z)) for x, y, z in ((-.36, .19, .12), (.36, -.02, -.06))]
        self.mechanic((-1.55, Y + 1.15, 1.0))

    def motion(self):
        w, q, hold = self.w, self.q, self.hold; n = np.ones_like(self.T); st = lambda a, d=.3: q(a, a + d)
        ga, gb = w("press", "rub") - .1, w("press", "grip") + .1; rb = w("rough") - .1; pu = w("rough", "push") - .1; pr = w("pedal", "press") - .05; sl = w("slow", "slowly") - .05; ft = w("hot", "foot") - .1; self.back = w("hot") - .05
        # gap between the plates
        self.GAP = WIDE * (1 - st(w("press", "together") - .15, .45)) + WIDE * st(rb, .01) - (WIDE - OPEN) * st(pu - .5, .3) - OPEN * st(pu, .25) + OPEN * st(pr, .4) - OPEN * q(sl, sl + 1.5) + .03 * st(ft, .3); self.FOOT = st(pr, .4) - q(sl, sl + 1.5) + .28 * st(ft, .3)
        va = 5.0 * st(w("two", "engine") - .05, .6) * (1 - st(rb, .01)) + 5.0 * st(pu + .25, .5); vb = 5.0 * q(ga, gb) * (1 - st(rb, .01)) + 5.0 * q(pu + .3, pu + .9) - 5.0 * q(pr + .15, w("pedal", "apart") + .7) + 5.0 * q(sl + .4, sl + 2.0) - 3.1 * st(ft + .2, .5); self.A, self.B = self.turned(va), self.turned(vb); self.VA, self.VB = va, vb
        c, j = w("slow", "car") - .15, w("jerk", "jerk") - .05; v = 2.3 * hold(c, w("jerk") - .35, .6) + 3.4 * q(j, j + .08) * (1 - q(j + .22, j + .36)); self.CV, self.CX = v, self.turned(v); self.j, self.cut = j, c
        g = w("end", "go") - .1; self.EV = 5.2 * q(g, g + 1.8); self.EX = self.turned(self.EV)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; two, palm, why, rb, load, fin = w("two") - .15, w("palm") - .05, w("why") - .05, w("rough") - .1, w("end") - .05, w("end2", "just") - .15; tease = t < two; road1, road2 = why < t < rb, self.cut < t < self.back; bench = not road1 and not road2 and t < load + .5
        S["bench"].show(1 if bench else 0); self.puff((0, Y - .4, 1.9), two, 1.7, 16); gone = load + 1.15
        gap = (OPEN if 0 < t < 0 else 0) if tease else self.at(self.GAP, t); foot = 0 if tease else self.at(self.FOOT, t); a, b = (5 * t, 5 * t) if tease else (self.at(self.A, t), self.at(self.B, t)); vis = lambda k, on: S[k].show(0) if road1 or road2 or t >= gone else S[k].show(1) if tease else S[k].pop(t, on) if t < why else S[k].show(1) if t > on else S[k].show(0)
        plate = w("two", "plates") - .25; vis("A", plate); vis("st1", plate + .05); vis("B", plate + .2); vis("shaft", plate + .2); vis("st2", plate + .25); vis("motor", w("two", "engine") - .3); vis("tyre", w("two", "wheels") - .3)
        late = lambda k, on: S[k].show(0) if road1 or road2 or t >= gone else S[k].show(1) if tease else S[k].pop(t, on); late("lining", w("rough", "rough") - .2); late("spring", w("rough", "spring") - .2); pd = w("pedal", "pedal") - .25; [late(k, pd) for k in ("fork", "pedal")]; S["shoe"].show(0) if road2 or tease else self.between(S["shoe"], t, (pd + .3, self.cut), (self.back, load - .1)); S["stick"].show(0) if road2 else self.between(S["stick"], t, (w("change") - .1, self.cut))
        S["A"].e.rotation_euler.x = a; S["motor"].e.location.z = Z + .006 * math.sin(t * 60) * (tease or self.at(self.VA, t) > 1)
        for k in ("B", "lining"): S[k].e.rotation_euler.x = b; S[k].e.location.x = XB + gap
        for k in ("shaft", "tyre"): S[k].e.rotation_euler.x = b
        S["coil"].location.x = XB + gap + .27; S["coil"].scale.x = COLLAR - (XB + gap + .27); an = math.atan2(gap, .88); S["fk"].rotation_euler.y = an; pa = math.asin(min(.9, 1.30 * math.sin(an) / .60)); S["pd"].rotation_euler.y = pa; S["sh"].rotation_euler.y = pa
        if S["fork"].o[0].hide_render is False: self.span(S["cable"], Vector((XB + .195, Y - .30, 1.24)) + Vector((1.30 * math.sin(an), 0, 1.30 * math.cos(an))), PIV + Vector((.60 * math.sin(pa), 0, .60 * math.cos(pa))))
        else: S["cable"].show(0)
        x = w("change", "gear"); S["gl"].rotation_euler = (.45 * (ramp(t, x - .1, x + .1) - 2 * ramp(t, x + .4, x + .65)), .30 * ramp(t, x + .25, x + .4), 0)
        # where the push goes; rubbing sparks, heat and smoke
        va, vb = (5, 5) if tease else (self.at(self.VA, t), self.at(self.VB, t)); pt = lambda x: Vector((x, Y - .16, Z + .02)); slip = max(0, va - vb) / 5; touch = gap < .06 and not tease
        if bench and va > 1 and two < t < load and t > w("two", "engine"): F["dot"] += along([pt(-1.25), pt(XA - .08)], 5, t, .9, 1.1)
        if bench and vb > 1 and two < t < load: F["dot"] += along([pt(XB + .30), pt(1.45)], 7, t, .9 * vb / 5, 1.1)
        hot = ramp(t, w("hot", "hot") - .5, w("hot", "hot") + .1) if t < load - .02 else 0; S["lin"].data.materials[0] = S["hotmat"] if hot > .5 else S["liningmat"]
        if touch and slip > .08 and bench:
            r = random.Random(int(t * 15)); n = 14
            for _ in range(n): q = r.random() * TAU; d = .56 + .25 * r.random(); F["spark"].append((Vector((XA + .08, Y + d * math.cos(q), Z + d * math.sin(q))), r.uniform(.5, 1.2) * (.5 + .5 * slip), (q, 0, P / 2)))
        if hot > 0: F["smoke"] += [((XB + .12 * math.sin(i * 2.3) + .1 * u, Y - .05 + .15 * math.cos(i * 1.7), Z + .52 + 1.0 * u), hot * (.6 + 1.1 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(11) for u in [(t * .8 + i / 11) % 1]]; F["warm"] += [((XB + .02, Y + .66 * math.cos(q), Z + .66 * math.sin(q)), hot * 1.1, (0, 0, 0)) for i in range(12) for q in [TAU * i / 12 + t * 2]]
        # two hands: pressed together, one takes the other along
        pw = w("palm", "palms") - .3; k = 1 - ramp(t, w("palm", "palms") + .35, w("palm", "palms") + .7); mv = ramp(t, w("palm", "move") - .1, w("palm", "move") + .15) * math.sin((t - w("palm", "move")) * 4.2)
        for q, s in zip(S["hand"], (-1, 1)): self.between(q, t, (pw, why)) if t < why else q.show(0); q.e.location = (.35 + s * .34 * k, Y - 2.6 - .20 * mv, 2.12 + .16 * mv)
        # the road: red light, and later a smooth start and a jerk
        J = S["car"]; tl = w("why", "light") - .2; S["light"].show(1 if road1 or road2 else 0); on = 0 if road1 else 2
        for i, o in enumerate(S["lamp"]): o.data.materials[0] = S["lit"][i] if i == on else S["off"]
        if road1:
            u = ramp(t, why - .8, w("why", "stop") - .1); x = -4.6 * (1 - u) - .2; v = 0; J.show(1); self.drive(t, x, 0); F["smoke"] += [((x - 2.1 - 1.2 * z, -.55, .55 + .5 * z), (.4 + .9 * z) * (1 - z) ** .5, (0, 0, i)) for i in range(8) for z in [(t * 1.1 + i / 8) % 1]]
        elif road2:
            x, v = self.at(self.CX, t) - .2, self.at(self.CV, t); dead = t > self.j + .3; J.show(1); self.drive(t, x, v, not dead); z = t - self.j; J.e.rotation_euler.y = (.10 * math.exp(-z * 3.2) * math.sin(z * 13) if z > 0 else 0)
            if dead: F["smoke"] += [((x + 1.1 + .3 * math.sin(i * 2), -.5, 1.4 + 1.1 * u), (.7 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(9) for u in [(t * .7 + i / 9) % 1]]
            else: F["smoke"] += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        elif t > load - .6: J.e.rotation_euler.y = 0; x, v = self.at(self.EX, min(t, fin)), self.at(self.EV, t); J.pop(t, load - .5, fin); self.drive(t, x, v, load + .9 < t < fin)
        else: J.show(0); x = 0
        if t > load and v > .15 and t < fin: F["smoke"] += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        S["man2"].show(0 if J.o[0].hide_render else 1); self.fx = x
        # into the jeep
        k = ramp(t, load, load + .85); s = lerp(1, .27, k); goal = Vector((.95 + self.at(self.EX, t), 0, 1.0)); mid = Vector((.0, Y, 2.0)); S["E"].scale = (s,) * 3; S["E"].location = mid.lerp(goal, k) - mid * s + Vector((0, 0, 2.2 * math.sin(P * k))); self.puff((1.2, -.5, 1.3), load + .95, .9); S["hood"].rotation_euler.y = -1.15 * (ramp(t, load - .3, load) - ramp(t, load + .75, load + 1.15)) if t > self.back else 0
        self.puff((self.fx, -.6, 1.0), fin, 2.0, 18); q = S["again"]; q.e.location.x = self.at(self.EX, fin); q.pop(t, fin + .05); q.e.rotation_euler.z = .12 * math.sin((t - fin) * 1.5)
        S["man"].show(0 if road1 or road2 or t > load + .3 else 1); self.moods(t, (w("come") + .3, w("press", "one"), w("end", "go")), (w("jerk", "stops"), w("hot", "wear")))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); why, rb, load = w("why") - .05, w("rough") - .1, w("end") - .05; two = w("two") - .15; f = self.w("hot") - .05
        return [(-1, g(3.4, -8.0, 3.3), g(0, 0, 2.05), 42), (two, g(3.1, -7.8, 3.1), g(0, 0, 2.05), 42), (w("two", "plates") + .2, g(2.0, -5.6, 2.9), g(-.05, 0, 2.02), 45), (w("two", "engine") + .2, g(1.6, -6.8, 3.0), g(-.45, 0, 2.0), 44), (w("two", "wheels") + .2, g(3.4, -7.6, 3.1), g(.10, 0, 2.02), 43), (w("press", "together"), g(1.9, -4.8, 2.9), g(-.10, 0, 2.08), 46), (w("press", "grip"), g(1.7, -4.6, 2.8), g(-.12, 0, 2.08), 46), (w("press", "one") + .2, g(3.2, -7.4, 3.0), g(.10, 0, 2.02), 44),
                (w("palm", "palms"), g(1.4, -7.6, 2.55), g(.35, -2.6, 1.98), 46), (w("palm", "along"), g(1.0, -7.2, 2.5), g(.35, -2.6, 2.0), 46), (why, g(1.0, -7.2, 2.5), g(.35, -2.6, 2.0), 46),
                (why + .04, (3.6, -10.6, 2.1), (.0, 0, 1.75), 35), (w("why", "stop"), (3.2, -10.2, 2.0), (.50, 0, 1.75), 35), (rb, (2.9, -9.7, 1.9), (.50, 0, 1.75), 35),
                (rb + .04, g(2.2, -5.8, 3.0), g(-.05, 0, 2.05), 45), (w("rough", "rough") + .4, g(-1.9, -4.8, 2.8), g(-.02, 0, 2.1), 46), (w("rough", "spring") - .2, g(1.8, -4.8, 2.9), g(.25, 0, 2.08), 46), (w("rough", "push") + .5, g(2.4, -5.8, 2.9), g(.15, 0, 2.05), 45), (w("pedal", "pedal") + .1, g(1.8, -7.2, 2.9), g(.38, 0, 1.98), 44), (w("pedal", "apart"), g(1.1, -5.8, 2.9), g(.30, 0, 2.0), 44), (w("pedal", "still"), g(3.0, -7.0, 3.0), g(.30, 0, 2.0), 44),
                (w("change", "gear"), g(1.7, -6.6, 2.7), g(.50, 0, 1.92), 44), (w("slow") + .1, g(1.4, -6.6, 2.8), g(.35, 0, 1.98), 44), (w("slow", "rub") + .1, g(1.4, -5.2, 2.8), g(.05, 0, 2.06), 45), (self.cut, g(1.4, -5.2, 2.8), g(.05, 0, 2.06), 45),
                (self.cut + .04, (4.6, -9.4, 2.1), (.3, 0, 1.45), 39, 1), (w("jerk") + .1, (4.4, -8.8, 2.0), (.3, 0, 1.4), 39, 1), (f, (3.8, -8.0, 1.9), (.4, 0, 1.4), 39, 1),
                (f + .04, g(1.9, -7.0, 2.9), g(.38, 0, 1.98), 44), (w("hot", "foot") + .5, g(1.5, -6.0, 2.7), g(.42, 0, 1.95), 45), (w("hot", "hot"), g(1.7, -5.0, 2.9), g(.05, 0, 2.18), 45), (load - .1, g(1.8, -6.0, 3.0), g(.10, 0, 2.2), 45),
                (load + .6, (5.0, -11.8, 3.6), (.2, -.8, 1.7), 40), (w("end", "go") - .1, (5.4, -8.6, 2.5), (.2, 0, 1.35), 38, 1), (w("end", "go") + 1.8, (5.0, -9.4, 2.4), (.1, 0, 1.45), 36, 1), (w("end2", "just"), (1.4, -8.6, 2.3), (0, 0, 1.3), 38, 1), (w("end2", "just") + .9, (1.0, -5.9, 1.8), (0, -.5, 1.18), 42, 1), (self.end + 2, (.9, -5.5, 1.7), (0, -.5, 1.18), 42, 1)]
