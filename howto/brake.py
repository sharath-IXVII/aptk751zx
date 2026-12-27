"""The disc brake: a wheel with a disc, two pads, a spinning plate, oil that makes a push stronger, the pedal, the glowing disc, holes that cool it, and a cow."""
from kit import *

Y, Z = -7.5, 2.02; XD, XW = -.12, -.86             # the disc and the wheel on one shaft over the bench
R = .56; TOPZ = Z + .40                            # the pads sit at the top of the disc
PIV = Vector((1.22, Y - .30, 2.02))                # the pedal
MC = Vector((.86, Y - .30, 2.40))                  # the small cylinder behind the pedal
OX, OW = -.52, .42                                 # thin and wide cylinder of the oil test


class Movie(Film):
    USE = ("puff", "dot", "wind", "warm", "cool", "spark", "smoke")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, blue, white, red = (c[k] for k in "iron dark steel light brass orange blue white red".split()); S["bench"] = self.bench((.05, Y), 1.45); g = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); oil = mat(["#d98a1e", "#eda22f", "#f7bb52"], glow=.92)
        S["hot"] = [mat("#b9c2c8", "metal"), mat("#a8705c", "metal"), mat("#c9502c", glow=.75), mat("#ff5a26", glow=1.0), mat("#ff8a3c", glow=1.15)]
        # wheel, shaft, stands
        q = g("tyre", (XW, Y, Z)); q.add(lathe([(.36, -.15), (.58, -.15), (.64, -.09), (.64, .09), (.58, .15), (.36, .15), (.36, -.15)], "x", 48), c["tyre"]); q.add(ringm(.38, .32, .24, "x", 40), light); q.add(cyl(.12, .28, "x", 24), brass); [q.add(box(.06, .09, .56, .01), light, rot=(a, 0, 0), at=(.02, 0, 0)) for a in np.arange(5) * P / 5]; [q.add(box(.31, .05, .10, .01, at=(0, .62 * math.cos(a), .62 * math.sin(a))), dark, rot=(0, 0, 0)) for a in np.arange(16) * TAU / 16]; q.add(box(.32, .07, .12, 0, at=(0, 0, .60)), orange)
        q = g("shaft", (0, Y, Z)); q.add(cyl(.06, 1.75, "x", 20, at=(-.42, 0, 0)), light)
        for k, x in (("st1", -1.24), ("st2", .40)): q = g(k, (x, Y, 0)); q.add(box(.10, .20, Z - 1.18, .012, at=(0, 0, 1.18 + (Z - 1.18) / 2 - .06)), c["wood2"]); q.add(ringm(.13, .065, .12, "x", 28, at=(0, 0, Z)), iron); q.add(box(.24, .46, .07, .012, at=(0, 0, 1.21)), c["wood3"])
        # the plain disc and the hollow one
        hub = lambda q: (q.add(cyl(.20, .20, "x", 32), iron), [q.add(cyl(.032, .25, "x", 12, at=(0, .13 * math.cos(a), .13 * math.sin(a))), brass) for a in np.arange(5) * TAU / 5], q.add(box(.012, .06, .15, 0, at=(.052, 0, .46)), orange))
        q = g("disc", (XD, Y, Z)); S["d1"] = q.add(ringm(R, .17, .09, "x", 64), S["hot"][0]); hub(q)
        q = g("disc2", (XD, Y, Z)); S["d2"] = [q.add(ringm(R, .17, .035, "x", 64, at=(x, 0, 0)), S["hot"][0]) for x in (-.055, .055)]; [q.add(box(.075, .33, .018, 0), iron, at=(0, .37 * math.cos(a), .37 * math.sin(a)), rot=(a + .35, 0, 0)) for a in np.arange(24) * TAU / 24]; b = bmesh.new(); [cyl(.026, .012, "x", 12, bm=b, at=(.072, r * math.cos(a + r * 5), r * math.sin(a + r * 5))) for r in (.27, .37, .47) for a in np.arange(12) * TAU / 12]; q.add(b, dark); hub(q)
        # pads with their pistons, and the clamp over them
        lin = mat("#8a4b2a", "ground", 9); S["pad"] = []
        for i, s in enumerate((-1, 1)): q = g("pad%d" % i); S["pad"].append(q); q.add(ringm(.54, .27, .055, "x", 24, at=(s * .028, 0, 0), a0=P - .52, a1=P + .52), lin); q.add(ringm(.54, .27, .025, "x", 24, at=(s * .068, 0, 0), a0=P - .52, a1=P + .52), dark); q.e.rotation_euler.x = 0
        for i, s in enumerate((-1, 1)): q = g("pis%d" % i); q.add(cyl(.105, .14, "x", 28), light, at=(s * .15, 0, .41)); q.add(cyl(.05, .20, "x", 16, at=(s * .24, 0, .41)), steel)
        q = g("cal", (XD, Y, Z)); [q.add(box(.13, .50, .34, .03, at=(s * .385, 0, .43)), red) for s in (-1, 1)]; q.add(box(.90, .50, .10, .03, at=(0, 0, .655)), red); [q.add(box(.40, .012, .05, 0, at=(0, -.256, .655)), white)]; q.add(cyl(.045, .09, "z", 16, at=(.30, 0, .74)), brass)
        # a plate on a stick, two hands
        q = g("stick", (0, Y - .4, 1.17)); q.add(cyl(.028, 1.0, "z", 12, at=(0, 0, .5)), c["wood3"]); q.add(cyl(.16, .05, "z", 24, at=(0, 0, .025)), c["wood2"]); q = g("plate", (0, Y - .4, 2.18)); q.add(lathe([(0, 0), (.22, 0), (.46, .07), (.46, .095), (.22, .03), (0, .03)], "z", 48), white); q.add(ringm(.40, .36, .012, "z", 48, at=(0, 0, .07)), blue); [q.add(ball(.05, sq=(1, 1, .3), sub=2), red if i % 2 else blue, at=(.28 * math.cos(a), .28 * math.sin(a), .045)) for i, a in enumerate(np.arange(8) * TAU / 8)]
        for i, s in enumerate((-1, 1)): q = g("hd%d" % i); hand(q, s, mat("#8a5636"), c["navy"])
        # the oil test: thin and wide cylinder cut open, joined below, a small and a big weight
        q = g("glass", (0, Y, 1.17)); shell = mat("#b7c9d2", "metal")
        for x, r in ((OX, .12), (OW, .36)): q.add(ringm(r + .03, r, 1.00, "z", 40, at=(x, 0, .62), a0=0, a1=P), shell); q.add(cyl(r + .03, .04, "z", 40, at=(x, 0, .10)), iron); [q.add(box(.035, .03, 1.0, 0, at=(x + s * (r + .015), -.005, .62)), shell) for s in (-1, 1)]
        q.add(rod((OX, 0, .17), (OW, 0, .17), .075, 18), oil, smooth=True); q.add(box(1.6, .34, .07, .01, at=(-.02, 0, .035)), c["wood2"]); S["ofl"] = []
        for x, r in ((OX, .118), (OW, .355)): o = empty("f", q.e, (x, 0, .12)); q.add(cyl(r, 1, "z", 36, at=(0, 0, .5)), oil, parent=o); S["ofl"].append(o)
        q = g("pisA", (OX, Y, 0)); q.add(cyl(.117, .07, "z", 28), light); q.add(cyl(.03, .62, "z", 12, at=(0, 0, .33)), light); q.add(cyl(.12, .04, "z", 24, at=(0, 0, .66)), orange); q = g("pisB", (OW, Y, 0)); q.add(cyl(.352, .09, "z", 40), light); q.add(cyl(.07, .40, "z", 20, at=(0, 0, .22)), light); q.add(cyl(.34, .05, "z", 40, at=(0, 0, .44)), steel)
        def weight(q, k): q.add(lathe([(0, 0), (.24 * k, 0), (.26 * k, .03 * k), (.20 * k, .34 * k), (.08 * k, .38 * k), (0, .38 * k)], "z", 32), iron); q.add(ringm(.09 * k, .055 * k, .045 * k, "y", 24, at=(0, 0, .44 * k)), iron)
        weight(g("wB"), 1.35); q = g("fingr"); hand(q, 1, mat("#8a5636"), c["navy"])
        # pedal, small cylinder, pipe
        q = g("pedal", PIV); S["pd"] = empty("pd", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["pd"], smooth=sm); f(rod((0, 0, -.55), (0, 0, .42), .035, 12), dark); f(box(.06, .30, .24, .02, at=(.02, 0, -.58)), orange); [f(box(.03, .26, .025, 0, at=(.06, 0, -.65 + .07 * i)), dark) for i in range(3)]; q.add(cyl(.055, .30, "y", 18, at=(0, .06, 0)), iron); q.add(box(.10, .10, .88, .01, at=(0, .22, -.42)), c["wood2"])
        q = g("shoe", PIV); S["sh"] = empty("sh", q.e); f = lambda bm, m, sm=False: q.add(bm, m, parent=S["sh"], smooth=sm); f(box(.05, .19, .40, .02, at=(.10, 0, -.53)), white); f(ball(.12, (.20, 0, -.55), (.95, .80, 1.65)), red, True); f(rod((.24, 0, -.43), (.52, -.04, .07), .085, 16), c["navy"], True); f(ball(.10, (.235, 0, -.43), sub=2), c["navy"], True)
        q = g("mc", MC); q.add(ringm(.11, .085, .42, "x", 32, a0=0, a1=P, at=(0, 0, 0)), iron); q.add(cyl(.11, .03, "x", 32, at=(-.215, 0, 0)), iron); [q.add(box(.42, .03, .03, 0, at=(0, 0 * s, s * .097)), iron) for s in (-1, 1)]; q.add(cyl(.08, .20, "x", 28, at=(-.10, 0, 0)), oil); q.add(cyl(.09, .20, "z", 24, at=(-.05, .10, .20)), white); S["mp"] = empty("mp", q.e); q.add(cyl(.082, .06, "x", 28, at=(.06, 0, 0)), light, parent=S["mp"]); q.add(cyl(.022, .30, "x", 12, at=(.22, 0, 0)), light, parent=S["mp"])
        self.PIPE = [MC + Vector((-.22, 0, 0)), MC + Vector((-.36, 0, 0)), MC + Vector((-.40, 0, .05)), MC + Vector((-.40, 0, .42)), Vector((.24, Y - .30, 2.88)), Vector((.18, Y - .2, 2.88)), Vector((.18, Y, 2.88)), Vector((.18, Y, 2.78))]; g("pipe").add(tube(self.PIPE, .03, 12), c["copper"], smooth=True)
        # the jeep, a cow, and what we began with
        jeep(S); q = S["cow"] = Part(None, (4.05, -.25, 0)); hide, spot, horn = mat("#f1e6d2"), mat("#8a5230"), mat("#e9d9a8"); q.add(ball(.5, sq=(1.15, .62, .68), sub=4), hide, at=(0, 0, 1.02), smooth=True)
        for x, y, z, r in ((.12, -.27, 1.14, .17), (-.30, -.24, .98, .13), (.36, -.20, .90, .10)): q.add(ball(r, sq=(1.1, .30, .9)), spot, at=(x, y, z), smooth=True)
        [q.add(rod((x, y, .75), (x, y, .08), .075, 14), hide, smooth=True) for x in (-.36, .34) for y in (-.17, .17)]; [q.add(cyl(.085, .10, "z", 14, at=(x, y, .05)), dark) for x in (-.36, .34) for y in (-.17, .17)]; H = S["ch"] = empty("ch", q.e, (-.55, -.10, 1.35)); f = lambda bm, m, **k: q.add(bm, m, parent=H, smooth=True, **k)
        f(rod((.22, .06, -.18), (-.02, 0, .04), .15, 16), hide); f(ball(.20, sq=(1.1, .85, .95)), hide, at=(-.06, 0, .08)); f(ball(.13, sq=(1.1, 1.0, .75)), mat("#e3a58c"), at=(-.24, -.02, .0)); [f(ball(.022, sub=2), dark, at=(-.33, s * .05 - .04, .02)) for s in (-1, 1)]; [f(ball(.034, sub=2), dark, at=(-.15, s * .135 - .01, .13)) for s in (-1, 1)]; [f(ball(.09, sq=(.5, 1.3, .55), sub=2), spot, at=(.02, s * .24, .12)) for s in (-1, 1)]; [f(tube([Vector((0, s * .10, .22)), Vector((-.02, s * .17, .32)), Vector((-.06, s * .15, .42))], .028, 8), horn) for s in (-1, 1)]; f(ringm(.17, .145, .05, "x", 24, at=(.13, .03, -.09)), red); f(ball(.045, sub=2), brass, at=(.05, -.02, -.27))
        S["tail"] = empty("tl", q.e, (.56, 0, 1.15)); q.add(rod((0, 0, 0), (.10, 0, -.55), .025, 8), hide, parent=S["tail"], smooth=True); q.add(ball(.06, (.11, 0, -.60), (1, 1, 1.5), sub=2), spot, parent=S["tail"], smooth=True)
        q = S["again"] = Part(None, (0, -.6, 1.25)); q.add(ringm(R, .17, .09, "y", 64), S["hot"][0], at=(0, .1, 0)); q.add(cyl(.20, .12, "y", 32), iron, at=(0, .1, 0)); [q.add(cyl(.032, .15, "y", 12), brass, at=(.13 * math.cos(a), .1, .13 * math.sin(a))) for a in np.arange(5) * TAU / 5]
        for s in (-1, 1): q.add(ringm(.54, .27, .06, "y", 24, a0=-.5 + (P if s < 0 else 0), a1=.5 + (P if s < 0 else 0)), lin, at=(s * .34, -.05, 0)); q.add(ringm(.54, .27, .03, "y", 24, a0=-.5 + (P if s < 0 else 0), a1=.5 + (P if s < 0 else 0)), dark, at=(s * .34, 0, 0))
        self.mechanic((-1.95, Y + 1.0, 1.0))

    def motion(self):
        w, q = self.w, self.q; a = w("disc", "turns") - .15; sq = w("pads", "squeeze") - .05; st = w("pads", "stops") + .1; p0 = w("pedal") - .3; pr = w("pedal", "presses") - .1; h0 = w("heat", "speed") - .3; gl = w("heat", "glow") - .5; ho = w("holes") - .1; en = w("end") - .1
        self.V = 6 * q(a, a + .8) * (1 - q(sq + .15, st)) + 6 * q(p0 - .6, p0) * (1 - q(pr + .15, pr + 1.1)) + 6 * q(h0 - .5, h0) * (1 - .45 * q(gl, gl + 1.5)) * (1 - q(ho - .02, ho)) + 5 * q(ho, ho + .5); self.TH = self.turned(self.V)
        self.SQ = q(sq, sq + .2) * (1 - q(w("plate"), w("plate") + .1)) + q(pr, pr + .2) * (1 - q(h0 - .7, h0 - .5)) + q(gl - .3, gl) * (1 - q(ho - .02, ho)); self.HEAT = q(w("heat", "heat") - .3, w("heat", "heat") + .8) * .45 * (1 - q(w("heat", "rub") - .5, w("heat", "rub"))) + q(gl, gl + 1.6) * (1 - q(ho + 1.6, w("holes", "cools") + .8)); self.FT = q(w("pedal", "pushes") - .1, w("pedal", "pushes") + .4) * (1 - q(h0 - .7, h0 - .5)) + q(gl - .4, gl) * (1 - q(ho - .02, ho)); self.gl, self.pr = gl, pr
        c, s = w("end", "press") - .1, w("end", "stop") + .25; v = 5.4 * (1 - q(c, s)); x = self.turned(v * (self.T > en)); self.CV = v; self.CX = x - float(np.interp(s + .3, self.T, x)) + 1.05; self.cs = (c, s)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, pl, hv, oi, pe, he, ho, end, fin = w("disc") - .15, w("plate") - .05, w("heavy") - .05, w("oil") - .1, w("pedal") - .1, w("heat") - .05, w("holes") - .1, w("end") - .1, w("end2", "just") - .15; tease = t < b0; road = hv <= t < oi or end <= t; rig = tease or b0 <= t < pl or pe <= t < end; rub_ = w("heat", "rub") - .5 <= t < w("heat", "this") - .15; rig = rig and not rub_; test = oi <= t < pe; plate = pl <= t < hv
        self.puff((-.1, Y - .8, 1.9), b0, 1.7, 16); self.puff((0, Y - .8, 1.9), pl, 1.5, 14); self.puff((0, Y - .6, 1.9), pe, 1.6, 14); S["bench"].show(0 if road else 1); S["man"].show(0 if road else 1)
        first = b0 <= t < pl; late = pe <= t < end; V = lambda k, on: S[k].show(0) if not rig else S[k].show(1) if tease or late else S[k].pop(t, on); wh = w("disc", "wheel") - .25; di = w("disc", "disc") - .3
        for k, on in (("tyre", wh), ("shaft", wh), ("st1", wh), ("st2", wh + .1)): V(k, on)
        hol = w("holes", "hollow") - .2; new = tease or t >= hol; self.puff((XD, Y - .4, Z), hol, .8, 10)
        S["disc2"].show(1 if rig and new else 0) if t < hol or not rig else S["disc2"].pop(t, hol); S["disc"].show(0) if new or not rig else V("disc", di)
        V("pad0", w("pads", "pad") - .25); V("pad1", w("pads", "side") - .25)
        for k in ("cal", "pis0", "pis1", "pedal", "mc", "pipe"): S[k].show(1 if tease or late and not rub_ else 0)
        if ho <= t < end: [S[k].show(0) for k in ("cal", "pis0", "pis1", "pad0", "pad1", "pedal", "mc", "pipe")]
        th = 5 * t if tease and t < w("come", "brake") - .1 else 5 * (w("come", "brake") - .1) + 1.0 * (1 - math.exp(-5 * (t - w("come", "brake") + .1))) if tease else self.at(self.TH, t); sq = ramp(t, w("come", "brake") - .2, w("come", "brake")) if tease else self.at(self.SQ, t); ft = sq if tease else self.at(self.FT, t); v = 0 if tease else self.at(self.V, t)
        for k in ("tyre", "disc", "disc2"): S[k].e.rotation_euler.x = th
        hw = .045 if not new else .073; gap = .16 * (1 - sq)
        if first and t < w("pads", "squeeze") - .05: gap = .30
        for i, s in enumerate((-1, 1)): S["pad%d" % i].e.location = (XD + s * (hw + gap * (.55 if late or tease else 1)), Y, Z); S["pis%d" % i].e.location = (XD + s * (hw + .02 + gap * .55), Y, Z)
        heat = 0 if tease else self.at(self.HEAT, t); m = S["hot"][min(4, int(heat * 4.6))]; S["d1"].data.materials[0] = m; [o.data.materials.__setitem__(0, m) for o in S["d2"]]
        if sq > .5 and rig and v > 1: r = random.Random(int(t * 30)); F["spark"] += [((XD + r.uniform(-.14, .14), Y - .1 - .8 * r.random(), Z + .56 - .5 * r.random()), (r.uniform(.4, 1.0), 1, 1), (r.random(), r.random(), r.random() * 3)) for _ in range(12)]
        if heat > .5 and rig and not new: F["warm"] += [((XD + .25 * math.sin(i * 2.1), Y - .2 + .5 * math.cos(i * 1.7), Z + .3 + 1.0 * u), 1.4 * math.sin(P * u) * heat, (0, 0, 0)) for i in range(26) for u in [(t * .8 + i * .618) % 1]]; F["smoke"] += [((XD + .12 * math.sin(i * 2), Y, Z + .7 + .8 * u), .55 * math.sin(P * u) * heat, (0, 0, i)) for i in range(7) for u in [(t * .5 + i / 7) % 1]]
        a0 = w("holes", "air") - .3
        if ho < t < end and t > a0: F["cool"] += [((XD + .02 * math.sin(i), Y + r_ * math.cos(a), Z + r_ * math.sin(a)), 1.25 * math.sin(P * min(1, .1 + u)), (0, 0, 0)) for i in range(90) for u in [(t * 1.0 + i * .618) % 1] for r_ in [.24 + .95 * u] for a in [i * i * 1.7 + th - 1.1 * u]]
        # the plate
        a, h = w("plate", "spinning"), w("plate", "two") - .05; [S[k].pop(t, pl + .03) if plate else S[k].show(0) for k in ("stick", "plate")]; S["plate"].e.rotation_euler = (0, .05 * math.sin(t * 9) * (t < h), 14 * min(t - pl, h - pl) if plate else 0)
        for i, s in enumerate((-1, 1)):
            if plate: S["hd%d" % i].pop(t, h - .7); k = ramp(t, h - .3, h + .05); S["hd%d" % i].e.location = (s * (.92 - .455 * k), Y - .45, 2.16)
            elif rub_: S["hd%d" % i].show(1.15); S["hd%d" % i].e.location = (s * .005, Y - .8 + .0, 2.05 + s * .17 * math.sin(t * 17))
            else: S["hd%d" % i].show(0)
        if rub_: F["warm"] += [((.34 * math.sin(i * i * 1.7), Y - 1.1, 2.0 + 1.1 * u), 1.6 * math.sin(P * u) * ramp(t, w("heat", "rub"), w("heat", "rub") + .6), (0, 0, 0)) for i in range(26) for u in [(t * .8 + i * .618) % 1]]
        # oil makes a push stronger
        t1 = w("oil", "thin") - .35; [S[k].pop(t, t1 + d) if test else S[k].show(0) for k, d in (("glass", -.25), ("pisA", 0), ("pisB", .1), ("wB", .3), ("fingr", .45))]; pu = ramp(t, w("oil", "rises") - .6, w("oil", "rises") + .5) if test else 0; pu = max(0, pu - .85 * ramp(t, w("oil", "shrink"), w("oil", "shrink") + .5) + .85 * ramp(t, w("oil", "ten") - .9, w("oil", "ten") + .1)) if test else 0
        hA, hB = .78 - .52 * pu, .42 + .17 * pu; S["ofl"][0].scale.z, S["ofl"][1].scale.z = hA, hB; S["pisA"].e.location.z = 1.29 + hA + .035; S["pisB"].e.location.z = 1.29 + hB + .045; S["wB"].e.location = (OW, Y, 1.29 + hB + .045 + .465); S["fingr"].e.location = (OX - .02, Y + .02, 1.29 + hA + .035 + .68 + .62); S["fingr"].e.rotation_euler = (P, 0, P / 2)
        if test and pu > .02: F["dot"] += along([(OX, Y - .13, 1.29 + hA - .05), (OX, Y - .13, 1.34), (OW, Y - .13, 1.34)], 12, t, .8, 1.1); F["dot"] += [((OW + .27 * math.sin(i * 2.4), Y - .37, 1.36 + (hB - .10) * u), 1.1 * math.sin(P * u), (0, 0, 0)) for i in range(12) for u in [(t * .9 + i / 12) % 1]]
        # pedal, oil in the pipe
        S["shoe"].show(1 if late and t < ho and rig else 0); pa = .30 * ft; S["pd"].rotation_euler.y = S["sh"].rotation_euler.y = pa; S["mp"].location.x = -.10 * ft
        if late and t < ho and not rub_ and ft > .1: F["dot"] += along([p + Vector((0, -.045, 0)) for p in self.PIPE], 18, t if t > w("pedal", "runs") - .3 else 0, .9, 1.15)
        # the road
        if hv <= t < oi: x = -2.6 + 1.5 * (t - hv); self.fx = x; self.drive(t, x, 1.5); S["car"].show(1)
        elif end <= t < fin: x = self.at(self.CX, t); v2 = self.at(self.CV, t); self.fx = x; self.drive(t, x, v2, v2 > .3); S["car"].show(1); cb = ramp(t, *self.cs) * (1 - ramp(t, self.cs[1], self.cs[1] + .4)); S["car"].e.rotation_euler.y = .05 * cb
        else: S["car"].show(0); self.fx = 0
        if end <= t < fin and self.cs[0] < t < self.cs[1] + .4: F["smoke"] += [((x + (1.25 if i % 2 else -1.25) - .8 * u, -.95, .12 + .35 * u), .8 * math.sin(P * u), (0, 0, i)) for i in range(16) for u in [(t * 1.6 + i / 16) % 1]]
        S["cow"].show(1 if end <= t < fin else 0); S["ch"].rotation_euler = (0, .10 * math.sin(t * 2.4), -.5 + .15 * math.sin(t * 1.3)); S["tail"].rotation_euler.x = .4 * math.sin(t * 4)
        self.puff((0, -.9, 1.25), fin, 1.6, 16); S["again"].pop(t, fin + .05) if t >= fin else S["again"].show(0); S["again"].e.rotation_euler.z = .10 * math.sin(t * 1.6)
        self.moods(t, (.3, w("pads", "stops"), w("end", "stop") + .3), (w("heavy", "alone") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, pl, hv, oi, pe, he, ho, end, fin = w("disc") - .15, w("plate") - .05, w("heavy") - .05, w("oil") - .1, w("pedal") - .1, w("heat") - .05, w("holes") - .1, w("end") - .1, w("end2", "just") - .15; r0, r1 = w("heat", "rub") - .5, w("heat", "this") - .15; near = (g(3.0, -5.4, 2.7), g(-.25, 0, 2.02), 45)
        return [(-1, g(2.4, -7.6, 2.7), g(.0, 0, 2.10), 44), (b0, g(2.2, -7.2, 2.7), g(.0, 0, 2.10), 44), (b0 + .04, g(2.0, -6.6, 2.7), g(-.45, 0, 2.0), 45), (w("disc", "disc"), g(2.8, -5.6, 2.7), g(-.35, 0, 2.0), 45), (w("pads"), *near), (w("pads", "squeeze"), g(2.5, -4.4, 2.8), g(-.15, 0, 2.12), 46), (pl, g(2.3, -4.6, 2.8), g(-.2, 0, 2.08), 46),
                (pl + .04, g(.5, -6.6, 2.9), g(0, -.4, 2.12), 45), (hv, g(.3, -5.6, 2.8), g(0, -.4, 2.12), 45), (hv + .04, (1.8, -10.0, 2.2), (.1, 0, 1.45), 44, 1), (w("heavy", "foot"), (1.3, -8.4, 2.2), (0, 0, 1.55), 44, 1), (oi, (1.0, -7.8, 2.2), (0, 0, 1.55), 44, 1), (oi + .04, g(.6, -7.4, 2.8), g(-.02, 0, 2.12), 45), (w("oil", "wide"), g(.5, -6.8, 2.7), g(-.02, 0, 2.08), 45), (pe, g(.3, -6.4, 2.6), g(-.02, 0, 2.05), 45),
                (pe + .04, g(1.9, -7.8, 2.7), g(.32, 0, 2.12), 44), (w("pedal", "runs"), g(1.6, -7.2, 2.8), g(.30, 0, 2.15), 44), (w("pedal", "presses") + .3, g(2.4, -5.0, 2.8), g(-.02, 0, 2.18), 45), (he, *near), (r0 - .02, g(2.8, -5.0, 2.7), g(-.2, 0, 2.05), 45), (r0 + .02, g(.4, -6.8, 2.6), g(0, -.8, 2.05), 46), (r1 - .02, g(.2, -6.2, 2.6), g(0, -.8, 2.08), 46), (r1 + .02, *near), (ho, g(2.6, -4.4, 2.8), g(-.12, 0, 2.10), 45), (ho + .04, g(2.7, -4.8, 2.6), g(-.15, 0, 2.05), 45), (end, g(3.4, -3.8, 2.6), g(-.15, 0, 2.05), 45),
                (end + .04, (1.0, -10.4, 2.3), (.25, 0, 1.5), 43, 1), (w("end", "cow"), (1.6, -11.6, 2.4), (.9, 0, 1.5), 43, 1), (w("end", "stop") + .3, (1.9, -11.4, 2.3), (1.35, 0, 1.45), 43, 1), (fin, (1.7, -10.4, 2.2), (1.4, 0, 1.42), 43, 1), (fin + .04, (.5, -7.4, 1.9), (0, -.6, 1.35), 45), (self.end + 2, (.3, -5.6, 1.7), (0, -.6, 1.28), 45)]
