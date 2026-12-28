"""The ABS brake, told as a story: Raju drives in the rain, a cow, the haystack; the tyre close up; a foot that pumps; the ring with teeth, the sensor, the computer, the valve; the same cow again."""
from cast import *

Y = -7.5; CX, CZ = -.42, 2.03                      # the wheel over the bench
SEN = Vector((CX + .60, Y - .36, CZ + .26)); BOX = Vector((.92, Y - .05, 2.62)); VAL = Vector((.92, Y - .10, 1.66))
HX = 2.75                                          # the haystack; the first jeep ends at x = 0
N = 24                                             # teeth


class Movie(Film, Arrows):
    USE = ("puff", "dot", "cool", "drop", "warm", "wind", "smoke", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, white, red = (c[k] for k in "iron dark steel light brass orange white red".split()); P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); S["bench"] = self.bench((0, Y), 1.4); self.arrows()
        jeep(S); cow(S); hay(S, (HX, .1, 0)); S["wet"] = Part(None); S["wet"].add(box(70, 3.7, .012, 0, at=(0, 0, .082)), mat(["#5a86a0", "#6c9ab4", "#82b0c8"], "ground", 1.4))
        q = S["cap"] = Part(S["car"].e, (-.72, -.40, 2.27)); R = random.Random(2); b = bmesh.new(); [rod(p, p + Vector((R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(-.02, .16))), .016, 5, bm=b) for _ in range(38) for p in [Vector((R.uniform(-.24, .24), R.uniform(-.24, .24), R.uniform(-.04, .07)))]]; q.add(b, mat(["#d2a53e", "#f3d47a", "#fbe59a"])).pass_index = 0
        # the wheel with its disc, the ring with teeth
        q = P_("tyre", (CX, Y, CZ)); q.add(lathe([(.60, -.13), (.72, -.13), (.77, -.08), (.77, .08), (.72, .13), (.60, .13), (.60, -.13)], "y", 56), c["tyre"]); q.add(ringm(.61, .57, .22, "y", 56), light); [q.add(box(.10, .27, .07, .005, at=(.765 * math.cos(a), 0, .765 * math.sin(a)), ), dark) for a in ()]; [q.add(rod((.12 * math.cos(a), .04, .12 * math.sin(a)), (.59 * math.cos(a), .04, .59 * math.sin(a)), .045, 10), light) for a in np.arange(5) * TAU / 5]; [q.add(box(.05, .28, .09, .005), dark, at=(.765 * math.cos(a), 0, .765 * math.sin(a)), rot=(0, -a, 0)) for a in np.arange(20) * TAU / 20]
        q = P_("disc", (CX, Y - .20, CZ)); q.add(ringm(.54, .16, .04, "y", 64), steel); b = bmesh.new(); [cyl(.018, .046, "y", 10, bm=b, at=(.47 * math.cos(a), 0, .47 * math.sin(a))) for a in np.arange(20) * TAU / 20]; q.add(b, dark)
        q = P_("ring", (CX, Y - .30, CZ)); q.add(gear(N, .37, .09, "y", depth=.085, hole=.24), brass); q.add(cyl(.10, .16, "y", 28), dark); [q.add(rod((.08 * math.cos(a), .02, .08 * math.sin(a)), (.26 * math.cos(a), .02, .26 * math.sin(a)), .03, 8), brass) for a in np.arange(3) * TAU / 3]; q.add(cyl(.028, .10, "y", 14, at=(.29, 0, 0)), red)
        q = P_("post", (CX, Y + .10, 0)); q.add(box(.16, .14, CZ - 1.175, .012, at=(0, .16, 1.175 + (CZ - 1.175) / 2)), c["wood2"]); q.add(cyl(.055, .46, "y", 18, at=(0, -.10, CZ)), light); q.add(box(.70, .46, .06, .01, at=(0, .10, 1.205)), c["wood3"])
        q = P_("sensor", SEN); d = Vector((CX, Y - .30, CZ)) - SEN; d.normalize(); a = math.atan2(d.z, d.x); q.add(rod((0, 0, 0), d * .17, .05, 18), dark); q.add(rod(d * .15, d * .185, .032, 14), mat("#5fd0ff", glow=1.1)); q.add(box(.18, .10, .14, .015), c["blue"], rot=(0, -a, 0)); self.TIP = SEN + d * .19
        self.W1 = [SEN + Vector(p) for p in ((.05, 0, .06), (.14, 0, .20), (.22, .1, .36))] + [BOX + Vector((-.30, -.04, .02))]; P_("wire1").add(tube(self.W1, .020, 8), c["blue"], smooth=True)
        q = P_("comp", BOX); q.add(box(.72, .26, .56, .035), dark); q.add(box(.60, .02, .28, .01, at=(0, -.135, .07)), mat("#10202c")); S["lamp"] = q.add(ball(.055, (.18, -.14, -.17), sub=2), iron, smooth=True); [q.add(box(.05, .02, .05, .005, at=(-.24 + .09 * i, -.135, -.17)), light) for i in range(3)]; S["lm"] = [mat("#47d86a", glow=1.2), mat("#ff3b2e", glow=1.3)]
        self.W2 = [BOX + Vector((0, -.05, -.28)), VAL + Vector((0, .05, .22))]; P_("wire2").add(rod(*self.W2, .020, 10), c["blue"], smooth=True)
        # valve: an open box with a gate, the oil pipe, the clamp
        q = P_("valve", VAL); [q.add(box(.46, .20, .07, .01, at=(0, 0, s * .20)), iron) for s in (-1, 1)]; q.add(box(.46, .03, .36, 0, at=(0, .10, 0)), dark); q.add(cyl(.09, .10, "z", 24, at=(0, 0, .26)), c["copper"]); [q.add(ringm(.075, .05, .06, "x", 24, at=(s * .22, 0, -.07)), brass) for s in (-1, 1)]; S["gate"] = empty("gate", q.e); S["gm"] = [q.add(box(.09, .15, .26, .01, at=(0, -.01, 0)), S["lm"][0], parent=S["gate"])]
        self.CL = Vector((CX + .43 * math.cos(.62), Y - .22, CZ - .43 * math.sin(.62))); a = .62; q = P_("clamp", self.CL); q.add(box(.30, .22, .36, .04), red, rot=(0, a, 0)); q.add(box(.16, .02, .05, 0, at=(0, -.115, 0)), white, rot=(0, a, 0))
        self.PIPE = [self.CL + Vector((.12, -.02, -.02)), Vector((.36, Y - .12, 1.60)), VAL + Vector((-.24, 0, -.07)), VAL + Vector((.24, 0, -.07)), VAL + Vector((.62, 0, -.07))]; q = P_("pipe"); q.add(tube(self.PIPE[:3], .032, 12), c["copper"], smooth=True); q.add(rod(self.PIPE[3], self.PIPE[4], .032, 12), c["copper"], smooth=True)
        # pedal and shoe
        PV = (0, Y - .20, 2.05); q = P_("pedal", PV); S["pd"] = empty("pd", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["pd"], smooth=sm); f(rod((0, 0, -.55), (0, 0, .42), .035, 12), dark); f(box(.06, .30, .24, .02, at=(.02, 0, -.58)), orange); [f(box(.03, .26, .025, 0, at=(.06, 0, -.65 + .07 * i)), dark) for i in range(3)]; q.add(cyl(.055, .30, "y", 18, at=(0, .06, 0)), iron); q.add(box(.10, .10, .88, .01, at=(0, .22, -.42)), c["wood2"]); S["prod"] = q.add(rod((-.95, 0, .36), (-.02, 0, .36), .05, 14), light); q.add(cyl(.12, .40, "x", 28, at=(-.80, 0, .36)), iron); q.add(box(.10, .12, 1.12, .01, at=(-.80, .06, -.32)), c["wood2"]); q.add(ringm(.135, .10, .05, "x", 28, at=(-.62, 0, .36)), c["brass"])
        q = P_("shoe", PV); S["sh"] = empty("sh", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["sh"], smooth=sm); f(box(.05, .19, .40, .02, at=(.10, 0, -.53)), white); f(ball(.12, (.20, 0, -.55), (.95, .80, 1.65)), red, True); f(rod((.24, 0, -.43), (.62, -.04, .22), .085, 16), c["navy"], True); f(ball(.10, (.235, 0, -.43), sub=2), c["navy"], True)
        self.mechanic((-1.85, Y + 1.0, 1.0))

    def motion(self):
        w, q, T = self.w, self.q, self.T; rn = w("rain") - .15; bp = w("cow", "presses") - .05; hi = w("hay", "hay") - .35; self.rn, self.bp, self.hi = rn, bp, hi
        v = 6.0 * (1 - .42 * q(bp, bp + .5)) * (1 - q(hi, hi + .22)); X = self.turned(v * (T > rn)); self.V1 = v; self.X1 = X - float(np.interp(hi + .3, T, X)); self.R1 = self.turned(np.where(T < bp + .1, v, 0) * (T > rn)); self.cj = w("hay", "jumps") - .15; self.COW = self.at(self.X1, self.cj) + 5.0
        wy = w("why") - .1; lk = w("why", "locked") - .15; self.lk = lk; self.X2 = self.turned(3.0 * (T > wy)); self.R2 = self.turned(3.0 * (T > wy) * (1 - q(lk, lk + .15)))
        a, pr, ar = w("again") - .1, w("again", "presses") - .05, w("again", "around") + .25; self.pr, self.ar = pr, ar; v = (5.6 - 2.2 * q(pr, pr + .7)) * (T > a); X = self.turned(v); self.V3 = v; self.X3 = X - float(np.interp(ar, T, X)) + self.COW; y = -2.15 * q(ar - 1.35, ar - .45) * (1 - q(ar + .55, ar + 1.6)); self.Y3 = y; self.A3 = np.arctan2(np.gradient(y, self.dt), np.maximum(v, 1))
        # the wheel over the bench: brake pressure and turning
        st, lg, sq = w("stop", "stop") - .35, w("valve", "go") - .15, w("valve", "squeezes") - .1; self.st, self.lg, self.sq = st, lg, sq
        B = ((T > st) & (T < lg)) | ((T > sq) & ((T - sq) % .5 < .25) & (T < a)); self.B = B.astype(float); V = np.zeros(len(T)); x = 4.0
        for i in range(len(T)): x = max(0, x - 26 * self.dt) if B[i] else min(4.0, x + 15 * self.dt); V[i] = x
        self.VR = V; self.TH = self.turned(V)

    def rig(self, t, th, b, ring, wheel, sen, comp, val):
        """The wheel over the bench. The last five: when each thing appears (None = not here, 0 = already there)."""
        S, F = self.S, self.F; pop = lambda ks, t0: [S[k].show(0) if t0 is None else S[k].show(1) if t0 == 0 else S[k].pop(t, t0) for k in ks]; pop(("ring", "post"), ring); pop(("tyre", "disc"), wheel); pop(("sensor", "wire1"), sen); pop(("comp",), comp); pop(("valve", "pipe", "clamp", "wire2"), val)
        for k in ("ring", "tyre", "disc"): S[k].e.rotation_euler.y = th
        S["gate"].location.z = -.05 if b < .5 else .10; S["gm"][0].data.materials[0] = S["lm"][1 if b < .5 else 0]
        if b > .5: S["clamp"].e.scale = (.96, .96, .96)
        if val is not None and (val == 0 or t > val + .4):
            r = VAL + Vector((.60, -.05, -.07)); F["warm"] += along([r, VAL + Vector((.06, -.05, -.07))], 4, t if b > .5 else 0, 1.2, 1.1)
            if b > .5: F["warm"] += along([VAL + Vector((.02, -.05, -.07)), VAL + Vector((-.24, -.05, -.07)), Vector((.36, Y - .17, 1.60)), self.CL + Vector((.14, -.05, -.02))], 9, t, 1.6, 1.1)

    def screen(self, t, TH):
        """The teeth, one after another, on the screen of the computer."""
        for i in range(34): p = self.at(TH, max(0, t - .022 * i)) * N / TAU % 1 if TH is not None else (4 * (t - .022 * i)) * N / TAU % 1; self.F["cool"].append(((BOX.x + .27 - .0163 * i, BOX.y - .155, BOX.z + .07 + (.075 if p < .5 else -.075)), .42, (0, 0, 0)))

    def pedals(self, t, a):
        S = self.S; S["pedal"].show(1); S["shoe"].show(1); S["pd"].rotation_euler.y = .34 * a; S["prod"].location.x = .36 * math.sin(.34 * a); S["sh"].rotation_euler.y = .34 * a

    def act(self, t):
        S, w, F = self.S, self.w, self.F; rn, cw, hy, wy, ft, rg, sp, va, ag, en, fin = self.rn, w("cow", "cow") - .3, self.cj - .35, w("why") - .1, w("foot") - .1, w("ring") - .1, w("stop") - .1, w("valve") - .1, w("again") - .1, w("end") - .1, w("end2", "just") - .15
        for k in "tyre disc ring post sensor wire1 comp wire2 valve pipe clamp pedal shoe car cow hay wet cap bench man".split(): S[k].show(0)
        [q.show(0) for q in S["ar"]]; self.fx = 0; road = rn <= t < ft or ag <= t < en
        for a in (rg, fin): self.puff((0, Y - .8, 2.0), a, 1.7, 16)
        if not road: S["bench"].show(1); S["man"].show(1)
        if t < rn: b = 1 if t % .5 < .2 else 0; self.rig(t, 3 * t, b, 0, 0, 0, 0, 0); self.screen(t, None); S["lamp"].data.materials[0] = S["lm"][0]
        # the rain, the cow, the hay
        if rn <= t < wy:
            x, v = self.at(self.X1, t), self.at(self.V1, t); hi = self.hi; S["car"].show(1); S["wet"].show(1); S["cow"].show(1); S["hay"].show(1); self.fx = x; S["wet"].e.location.x = x; self.drive(t, x, v, v > .3); S["car"].e.location.y = 0; S["car"].e.rotation_euler.z = 0; tu = w("cow", "turns") - .4; stw = .5 * math.sin(3.2 * (t - tu)) * ramp(t, tu, tu + .3) * (1 - ramp(t, hi, hi + .4))
            for i, e in enumerate(S["wh"]): e.rotation_euler = (0, self.at(self.R1, t) / .46, stw if i < 2 else 0)
            z = t - hi; S["car"].e.rotation_euler.y = .03 * ramp(t, self.bp, self.bp + .3) * (1 - ramp(t, hi, hi + .3)) + (.10 * math.exp(-z * 3) * math.sin(z * 14) if z > 0 else 0)
            lp = ramp(t, self.cj, self.cj + .55); S["cow"].e.location = (self.COW, .15 + 2.5 * lp, .95 * math.sin(P * lp)); S["cow"].e.rotation_euler.z = -.5 * lp; cow_lives(S, t); cam = self.COW if cw <= t < self.bp - .1 else x; S["wet"].e.location.x = cam; rain(self, t, cam + 1)
            if t < hi + .3: F["drop"] += [((x + sx - .15 - 1.0 * u, -.95 - (.2 + .7 * ((i * .37) % 1)) * u, .12 + 1.3 * u * (1 - u) * (.4 + (i * .53) % 1)), 1.7 * (1 - u) ** .4 * min(1, v / 3), (0, 0, 0)) for i in range(90) for sx in [1.2 if i % 2 else -1.25] for u in [(t * 1.7 + i * .618) % 1]]
            S["hay"].e.location = (HX + .16 * ramp(t, hi, hi + .15), .1, 0); S["hay"].e.rotation_euler.y = .06 * ramp(t, hi, hi + .15); S["cap"].show(1 if t > hi + .15 else 0)
            if 0 < z < 1.6: F["dot"] += [((HX - 1.2 + 2.0 * math.cos(i * 2.4) * k * z, -.4 - 1.2 * abs(math.sin(i * 1.7)) * z, 1.4 + (2.6 + 1.6 * math.sin(i * i)) * z - 3.4 * z * z), 1.1 * max(0, 1 - z / 1.6), (0, 0, 0)) for i in range(60) for k in [.4 + (i * .37) % 1]]; self.puff((1.6, -.6, 1.2), hi, 1.3, 12)
            self.moods(t, (hi + .9,), (w("hay", "why") - .1,))
        # the tyre from close up
        if wy <= t < ft:
            x = self.at(self.X2, t); self.fx = x; S["car"].show(1); S["wet"].show(1); S["wet"].e.location.x = x; self.drive(t, x, 1.5); S["car"].e.location.y = 0; S["car"].e.rotation_euler.y = S["car"].e.rotation_euler.z = 0; sl = ramp(t, self.lk, self.lk + .2); s0 = w("why", "steer") - .5; sr = -.55 * ramp(t, s0, s0 + .4); X = x + 1.2
            for i, e in enumerate(S["wh"]): e.rotation_euler = (0, self.at(self.R2, t) / .46, sr if i < 2 else 0)
            ho = ramp(t, w("why", "holds") - .3, w("why", "holds")) * (1 - sl); F["dot"] += [((X - .20 + .10 * i, -1.06, .10), 1.5 * ho * (1 + .15 * math.sin(t * 8 + i)), (0, 0, 0)) for i in range(5)]
            F["drop"] += [((X + .45 - 1.5 * u, -1.08 - .12 * math.sin(i * 2.4), .10 + .05 * math.sin(i)), 1.5 * sl * math.sin(P * u) ** .5, (0, 0, 0)) for i in range(40) for u in [(t * 1.5 + i * .618) % 1]]; self.point(1, (X + .30, -1.35, .42), (.95, 0, 0), ramp(t, w("why", "slides") - .3, w("why", "slides"))); self.point(0, (X + .32, -1.10, .95), (.72, -.48, 0), ramp(t, s0 + .1, s0 + .5)); self.moods(t)
        # a foot that pumps
        if ft <= t < rg:
            ks = [w("foot", "press"), w("foot", "leave"), w("foot", "press", 1), w("foot", "leave", 1)]; a = ramp(t, ks[0] - .1, ks[0] + .1) * (1 - ramp(t, ks[1] - .1, ks[1] + .1)) + ramp(t, ks[2] - .1, ks[2] + .1) * (1 - ramp(t, ks[3] - .1, ks[3] + .1)); s0 = w("foot", "idea"); a += (.5 - .5 * math.cos(5 * (t - s0))) * (t > s0); self.pedals(t, a); self.moods(t, (w("foot", "idea") - .1,), (w("foot", "slow") - .2,))
        # the helper
        if rg <= t < ag:
            th, b = self.at(self.TH, t), self.at(self.B, t); c0 = w("stop", "computer") - .45; v0 = w("valve", "valve") - .5; self.rig(t, th, b, w("ring", "ring") - .3 if t < sp else 0, w("ring", "wheel") - .3 if t < sp else 0, w("ring", "sensor") - .3 if t < sp else 0, c0 if t < va else 0, None if t < v0 else v0)
            ct = w("ring", "counts") - .2; v = self.at(self.VR, t)
            if t > ct:
                p = th * N / TAU % 1; F["dot"].append((self.TIP + Vector((0, -.06, 0)), 1.7 * (p < .5) + .5, (0, 0, 0))); F["dot"] += along([p + Vector((0, -.03, 0)) for p in self.W1], 7, t if v > .3 else 0, 1.4, .9) if v > .3 else []
            if c0 + .3 < t: self.screen(t, self.TH); S["lamp"].data.materials[0] = S["lm"][1 if v < .4 else 0]
            if t > v0 + .3 and b < .5: F["dot"] += along([p + Vector((0, -.12, 0)) for p in self.W2], 5, t, 1.6, 1.0)
            if b > .5 and t < v0 + .4 or b > .5: r = random.Random(int(t * 30)); F["spark"] += [((self.CL.x + r.uniform(-.2, .2), Y - .38, self.CL.z + r.uniform(-.2, .2)), (r.uniform(.3, .7), 1, 1), (0, r.random() * 3, 0)) for _ in range(8 if v > .5 else 0)]
            self.moods(t, (w("ring", "helper") - .1, w("valve", "rolls") - .1), (w("stop", "locked") - .1,))
        # the same cow
        if ag <= t < en:
            x, y, v, a = (self.at(k, t) for k in (self.X3, self.Y3, self.V3, self.A3)); S["car"].show(1); S["wet"].show(1); S["cow"].show(1); self.fx = x; self.drive(t, x, v); S["wet"].e.location.x = x; S["car"].e.location.y = y; S["car"].e.rotation_euler = (0, .02 * math.sin(t * 40) * ramp(t, self.pr, self.pr + .2) * (1 - ramp(t, self.ar, self.ar + .5)), a); S["cow"].e.location = (self.COW, .15, 0); S["cow"].e.rotation_euler.z = 0; cow_lives(S, t)
            for i, e in enumerate(S["wh"]): e.rotation_euler = (0, x / .46, .9 * (self.at(self.A3, t + .2) - a) + .5 * a if i < 2 else 0)
            k = ramp(t, self.ar - .3, self.ar + .4); S["ch"].rotation_euler.z = lerp(-.5, .9, k) ; rain(self, t, (self.COW if t > self.pr else x) + .6, y0=-3.4)
            F["drop"] += [((x + sx - .15 - .9 * u, y - .95 - (.2 + .5 * ((i * .37) % 1)) * u, .12 + 1.0 * u * (1 - u) * (.4 + (i * .53) % 1)), 1.5 * (1 - u) ** .4, (0, 0, 0)) for i in range(70) for sx in [1.2 if i % 2 else -1.25] for u in [(t * 1.7 + i * .618) % 1]]; self.moods(t, (self.ar + .5,))
        if en <= t < fin: s0 = w("end", "shakes") - .2; k = ramp(t, s0, s0 + .2); self.pedals(t, .75 * ramp(t, en + .1, en + .5) + .10 * k * math.sin(t * 34)); self.moods(t, (w("end", "saving") - .1,))
        if t >= fin: S["ring"].pop(t, fin + .05); S["post"].show(1); S["ring"].e.rotation_euler.y = 1.2 * (t - fin); self.moods(t, (fin + .3,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); rn, cw, hy, wy, ft, rg, sp, va, ag, en, fin = self.rn, w("cow", "cow") - .3, self.cj - .35, w("why") - .1, w("foot") - .1, w("ring") - .1, w("stop") - .1, w("valve") - .1, w("again") - .1, w("end") - .1, w("end2", "just") - .15; C, bp, ar, pr = self.COW, self.bp, self.ar, self.pr
        return [(-1, g(.5, -7.6, 2.6), g(.05, 0, 2.12), 45), (rn, g(.3, -7.0, 2.5), g(.05, 0, 2.12), 45), (rn + .04, (2.6, -9.6, 2.2), (.2, 0, 1.45), 44, 1), (cw, (1.6, -8.0, 2.1), (0, 0, 1.5), 45, 1), (cw + .04, (C - 1.6, -5.4, 1.6), (C - .1, 0, 1.25), 45), (bp - .1, (C - 1.2, -4.2, 1.5), (C - .15, 0, 1.25), 45), (bp - .06, (2.4, -8.6, 2.0), (.3, 0, 1.3), 45, 1), (w("cow", "lock"), (2.4, -5.4, 1.3), (1.1, -.6, .75), 45, 1), (w("cow", "slides") + .3, (2.2, -5.6, 1.4), (1.05, -.6, .8), 45, 1), (hy, (2.6, -8.6, 2.0), (.5, 0, 1.3), 45, 1),
                (hy + .04, (C - .4, -11.4, 2.5), (C - .6, 0, 1.4), 40), (self.hi - .3, (.4, -10.6, 2.4), (.5, 0, 1.35), 42), (self.hi + .8, (1.0, -9.2, 2.3), (.5, 0, 1.45), 42), (w("hay", "why"), (1.2, -6.2, 2.3), (-.35, -.2, 1.75), 46), (wy, (1.0, -5.8, 2.2), (-.4, -.2, 1.8), 46), (wy + .04, (2.3, -5.6, 1.4), (1.25, -.6, .75), 45, 1), (self.lk, (2.0, -4.9, 1.2), (1.3, -.6, .66), 45, 1), (ft, (2.6, -5.4, 1.6), (1.45, -.6, .74), 45, 1),
                (ft + .04, g(.5, -5.8, 2.3), g(0, 0, 1.92), 45), (rg, g(.4, -5.2, 2.2), g(0, 0, 1.90), 45), (rg + .04, g(.3, -6.2, 2.5), g(-.25, 0, 2.05), 45), (w("ring", "counts"), g(.2, -4.6, 2.4), g(-.12, 0, 2.12), 45), (sp, g(.2, -4.8, 2.4), g(-.05, 0, 2.15), 45), (w("stop", "computer"), g(.4, -6.4, 2.6), g(.05, 0, 2.18), 45), (va, g(.4, -6.4, 2.6), g(.08, 0, 2.15), 45), (w("valve", "go"), g(.3, -6.0, 2.4), g(.12, 0, 2.08), 45), (ag, g(.2, -6.2, 2.4), g(.10, 0, 2.08), 45),
                (ag + .04, (2.6, -9.6, 2.2), (.2, 0, 1.45), 44, 1), (pr - .04, (1.8, -9.0, 2.1), (.1, 0, 1.45), 44, 1), (pr, (C - 1.0, -13.0, 2.8), (C - 1.2, -.6, 1.5), 40), (ar, (C + .2, -12.6, 2.8), (C, -.8, 1.4), 40), (en, (C + 1.6, -12.4, 2.6), (C + .8, -.6, 1.4), 40), (en + .04, g(.4, -5.4, 2.2), g(0, 0, 1.90), 45), (fin, g(.2, -4.8, 2.1), g(0, 0, 1.90), 45), (fin + .04, g(.0, -5.8, 2.3), g(CX, 0, 2.0), 45), (self.end + 2, g(-.2, -4.0, 2.2), g(CX, 0, 2.03), 45)]
