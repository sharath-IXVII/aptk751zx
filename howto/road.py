"""Raju's trip to the wedding: the story scenes between the chapters of the long car film. Which scene is played depends on the lines:
"stop" the jeep breaks down, "red" the red light, "smooth" the hill, "ready" the wedding."""
from kit import *

HX, HL, SL = 7.0, 11.0, .30           # the hill: where it starts, how long, how steep
LX, GX = 5.2, 9.0                      # the traffic light, the wedding gate


def ground(x): return max(0, min(x - HX, HL)) * SL


class Movie(Film):
    USE = ("puff", "wind", "smoke", "dot", "cool", "warm")
    def build(self):
        S, c = self.S, self.c; T = self.tl; self.scene = next(k for k in ("stop", "red", "smooth", "ready") if k in T); jeep(S); dark, iron = c["dark"], c["iron"]
        if self.scene == "stop":
            S["bits"] = []; b = lambda: S["bits"].append(Part(None)) or S["bits"][-1]
            q = b(); q.add(ringm(.40, .32, .95, "z", 44), mat("#7d95a6", "metal")); [q.add(ringm(.46, .40, .07, "z", 44, at=(0, 0, z)), iron) for z in (-.42, .42)]
            q = b(); q.add(cyl(.30, .30, "z", 40, at=(0, 0, .25), bev=.02), c["light"]); q.add(ringm(.307, .29, .04, "z", 40, at=(0, 0, .33)), dark); q.add(box(.10, .09, .55, .012, at=(0, 0, -.18)), c["blue"]); q.add(ringm(.13, .07, .13, "y", 28, at=(0, 0, -.48)), c["blue"])
            q = b(); q.add(cyl(.46, .09, "y", 56, bev=.015), c["blue"]); q.add(ringm(.45, .24, .05, "y", 56, at=(0, -.06, 0)), mat("#8a4b2a", "ground", 9)); q.add(cyl(.10, .18, "y", 28), c["steel"])
            q = b(); q.add(gear(36, .48, .14, "y", depth=.05, hole=.36), c["brass"]); q.add(cyl(.11, .18, "y", 28), c["brass"]); [q.add(rod((.1 * math.cos(a), 0, .1 * math.sin(a)), (.4 * math.cos(a), 0, .4 * math.sin(a)), .045, 8), c["brass"]) for a in np.arange(4) * TAU / 4]
            q = b(); q.add(lathe([(.26, -.12), (.46, -.12), (.50, -.08), (.50, .08), (.46, .12), (.26, .12), (.26, -.12)], "y", 40), c["tyre"]); q.add(cyl(.27, .15, "y", 32), c["light"]); q.add(cyl(.09, .27, "y", 20), c["brass"]); [q.add(cyl(.045, .19, "y", 12, at=(.17 * math.cos(a), 0, .17 * math.sin(a))), dark) for a in np.arange(5) * TAU / 5]
        if self.scene == "red":
            q = Part(None, (LX, 1.75, 0)); q.add(cyl(.07, 2.6, "z", 18, at=(0, 0, 1.3)), iron); q.add(cyl(.2, .08, "z", 24, at=(0, 0, .04)), dark); q.add(box(.44, .34, 1.20, .04, at=(0, 0, 3.05)), dark); S["lamp"] = []; S["off"] = mat("#4a4f57"); S["lit"] = [mat("#ff3b2e", glow=1.25), mat("#ffc62e", glow=1.2), mat("#3ce06a", glow=1.2)]
            for i in range(3): S["lamp"].append(q.add(cyl(.13, .05, "y", 28, at=(0, -.18, 3.42 - .37 * i)), S["off"])); q.add(ringm(.16, .13, .16, "y", 28, at=(0, -.22, 3.42 - .37 * i), a0=P, a1=TAU), dark)
        if self.scene == "smooth":
            def ramp_(y0, y1, up, m):
                b = bmesh.new(); pts = ((HX, -.3), (HX, up), (HX + HL, HL * SL + up), (HX + HL + 30, HL * SL + up), (HX + HL + 30, -.3)); a, z = ([b.verts.new((x, y, h)) for x, h in pts] for y in (y0, y1)); b.faces.new(a); b.faces.new(z)
                for i in range(5): b.faces.new((a[i], a[(i + 1) % 5], z[(i + 1) % 5], z[i]))
                bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); obj("hill", b, m)
            ramp_(-3.2, 3.2, -.02, mat(["#8a4a2b", "#a4623d", "#b97648"], "ground", .6)); ramp_(-2.0, 2.0, .02, mat(["#5a5a60", "#66666c", "#73737a"], "ground", .8)); w = mat("#e9e4d8"); k = math.atan(SL)
            for i in range(7): obj("dash", box(.8, .10, .02, 0), w, at=(HX + .9 + 1.5 * i, 0, (.9 + 1.5 * i) * SL + .04), rot=(0, -k, 0))
        if self.scene == "ready":
            gold, red, cream = mat("#e8b33c"), mat("#c22f3c"), mat("#f6e7c8"); fl = [mat("#ff8a1f"), mat("#ffc62e"), mat("#ff6a2a")]; q = Part(None, (GX, 3.2, 0))
            for s in (-1, 1): q.add(cyl(.16, 3.0, "z", 24, at=(s * 1.7, 0, 1.5)), red); [q.add(cyl(.20, .12, "z", 24, at=(s * 1.7, 0, z)), gold) for z in (.08, 1.5, 2.95)]
            q.add(lathe([(1.55, -.16), (1.85, -.16), (1.85, .16), (1.55, .16), (1.55, -.16)], "y", 40, a0=P, a1=TAU), gold, at=(0, 0, 3.0)); q.add(box(3.4, .10, .5, .02, at=(0, .1, 3.15)), red)
            for i in range(25): a = P * i / 24; q.add(ball(.13, (1.72 * math.cos(a), -.22, 3.0 + 1.72 * math.sin(a)), sub=2), fl[i % 3], smooth=True)
            for k in range(7):
                for j in range(4 + (k % 2) * 2): q.add(ball(.075, (-1.35 + .45 * k, -.12, 2.92 - .15 * j), sub=2), fl[(k + j) % 3], smooth=True)
            for s in (-1, 1): [q.add(ball(.085, (s * 1.7 + .19 * math.cos(z * 7), -.19 * abs(math.sin(z * 7)) - .05, z), sub=2), fl[int(z * 9) % 3], smooth=True) for z in np.arange(.3, 2.8, .16)]
            h = Part(None, (GX + 1.0, 8.6, 0)); h.add(box(7.4, 3.0, 3.6, .04, at=(0, 0, 2.0)), cream); h.add(box(7.9, 3.4, .22, .04, at=(0, 0, 3.9)), red); [h.add(box(.9, .1, 1.1, .02, at=(x, -1.52, 2.2)), mat("#ffd978", glow=.9)) for x in (-2.7, -1.2, 1.2, 2.7)]; h.add(box(1.1, .1, 2.0, .02, at=(0, -1.52, 1.3)), c["wood2"])
            S["bulb"] = [mat(k, glow=1.2) for k in ("#fff2a8", "#ff7b54", "#7be0ff")]; S["bulbs"] = [h.add(ball(.09, (-3.7 + .4 * i, -1.75, 3.55 - .28 * abs(math.sin(i * P / 5))), sub=2), S["bulb"][i % 3], smooth=True) for i in range(19)]
            S["guests"] = []
            for x, y, dress, cap in ((GX - .55, 2.4, "#c8244f", "#e8b33c"), (GX + .75, 2.6, "#2f8f6b", "#f3ead6"), (GX + 2.6, 3.3, "#7a4aa8", "#ffc62e"), (GX - 2.5, 3.4, "#e07a2b", "#c22f3c")):
                p, hd, arms = driver(None, (x, y, .75)); p.o[0].data.materials[0] = mat(dress); p.add(cyl(.42, .78, "z", 24, r2=.24), mat(dress), at=(0, 0, -.35)); p.e.rotation_euler.z = -P / 2 - .25; [o.children[0].data.materials.__setitem__(0, mat(dress)) for o in arms]
                m = [o for o in hd.children if o.type == "MESH"]; m[1].data.materials[0] = mat(cap); m[2].hide_render = True; S["guests"].append((p, hd, arms))

    def motion(self):
        w, q, T = self.w, self.q, self.T; s = self.scene
        if s == "stop": a = w("stop", "coughs") - .1; v = 5.0 * (1 - q(a, w("stop", "stops") + .2)); self.t1 = w("come", "piece") - .15
        elif s == "red":
            b = w("red", "stops") - .5; d0 = LX - 2.3; t0 = b + .9; v = 4.6 * (1 - q(b, b + 1.1)); X = self.turned(v); self.X0 = d0 - X[-1]; self.V = v; self.X = X + self.X0; self.dead = w("red", "dies") - .15; return
        elif s == "smooth":
            u = w("slow2", "engine") - .2; m = w("slow2", "slows"); r = w("slow2", "slides") - .1; e = max(r + 2.2, self.last("slow2")); v = 4.6 - 2.6 * q(u, m) - 2.0 * q(m, r - .1) - 1.5 * q(r, r + .5) + 1.5 * q(e, e + .6); X = self.turned(v); i = int(u / self.dt); self.X = X - X[i] + HX - .6; self.V = v; self.r, self.e = r, e; return
        else: b = w("reach", "wedding") - .6; v = 5.0 * (1 - q(b, b + 2.0)); X = self.turned(v); self.X = X - X[-1] + GX - 4.3; self.V = v; self.arr = b + 1.7; return
        self.V = v; self.X = self.turned(v)

    def act(self, t):
        S, w, F, s = self.S, self.w, self.F, self.scene; x, v = self.at(self.X, t), self.at(self.V, t); self.fx = x; run = True; hood = 0; J = S["car"]; J.show(1); cheer, shrug = (), ()
        if s == "stop":
            a, z = w("stop", "coughs") - .1, w("stop", "stops") + .2; run = t < z; self.drive(t, x, v, run); jerk = ramp(t, a, a + .2) * (1 - ramp(t, z, z + .3)); J.e.rotation_euler.y = .05 * jerk * math.sin(t * 17); J.e.location.z += .04 * jerk * abs(math.sin(t * 23)); hood = ramp(t, w("open", "opens") - .1, w("open", "opens") + .5)
            if t > a: k = ramp(t, a, z) * (1 - .6 * ramp(t, w("ask"), w("ask") + 2)); F["smoke"] += [((x + 1.1 + .35 * math.sin(i * 2.1), -.35 + .3 * math.cos(i * 1.3), 1.35 + 1.5 * u), k * (.8 + 1.3 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(16) for u in [(t * .55 + i / 16) % 1]]
            for i, p in enumerate(S["bits"]):
                t0 = self.t1 + .28 * i; p.pop(t, t0); k = ramp(t, t0, t0 + .7); a0 = Vector((x + 1.0, -.2, 1.3)); z0 = Vector((x - 2.7 + 1.35 * i, -1.5, 2.85 + (.12 if i % 2 else 0))); p.e.location = a0.lerp(z0, k) + Vector((0, 0, .9 * math.sin(P * k) + .05 * math.sin(t * 2 + i))); p.e.rotation_euler = (0, (t - t0) * (.7 if i > 1 else 0), .5 * math.sin(t * .9 + i) if i < 2 else .25 * math.sin(t + i)); self.puff((x + 1.0, -.3, 1.5), t0 + .02, .5, 7)
            cheer, shrug = (w("come") + .4, w("come", "out")), (w("what") - .1, w("open", "idea") - .4, w("ask", "really"))
        elif s == "red":
            run = t < self.dead; self.drive(t, x, v, run); z = t - self.dead; J.e.rotation_euler.y = .09 * math.exp(-z * 3) * math.sin(z * 13) if z > 0 else 0; near = t > w("red", "red") - .4
            for i, o in enumerate(S["lamp"]): o.data.materials[0] = S["lit"][i] if i == (0 if near else 2) else S["off"]
            if z > 0: F["smoke"] += [((x + 1.1 + .3 * math.sin(i * 2), -.5, 1.4 + 1.1 * u), min(1, z * 2) * (.7 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(9) for u in [(t * .7 + i / 9) % 1]]
            if t > w("ans1", "joined") - .1: F["dot"] += along([Vector((x + 1.1, -1.0, 1.15)), Vector((x + .2, -1.0, .75)), Vector((x - 1.25, -1.05, .5))], 10, t * .6, 1.3, .9)
            cheer, shrug = (w("yes") + .1, w("yes", "sister")), (w("why1") - .1, w("guess1", "guess"), w("guess1", "engine"))
        elif s == "smooth":
            h0, h1 = ground(x - 1.25), ground(x + 1.2); sh = ramp(t, w("slow2", "engine"), w("slow2", "slows")) * (1 - ramp(t, self.e, self.e + 1)); self.drive(t, x, v); J.e.location.z = (h0 + h1) / 2 + .04 + .06 + .02 * sh * math.sin(t * 40); J.e.rotation_euler.y = -math.atan2(h1 - h0, 2.45); self.fz = (h0 + h1) / 2
            if sh > 0: F["smoke"] += [((x - 1.9 - 1.5 * u + .2 * math.sin(i * 3), -.5 + .3 * math.cos(i * 2), .5 + h0 + .9 * u), sh * (.7 + 1.4 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(16) for u in [(t * .9 + i / 16) % 1]]
            if t > w("ans2", "strength") - .1: F["warm"] += [((x - .2 + .34 * i, -1.25, 2.6 + self.fz + .12 * math.sin(t * 5 + i) + .34 * i * SL), 2.2 * ramp(t, w("ans2", "strength") + .1 * i, w("ans2", "strength") + .1 * i + .3), (0, 0, 0)) for i in range(6)]
            cheer, shrug = (w("smooth", "problem"),), (w("climb"), w("climb", "weak"), w("guess2", "need"), w("guess2", "something"))
        else:
            self.drive(t, x, v, True); go = t > self.arr; cheer = (w("reach", "time"), w("sis") + .2, w("sis", "car"), w("ques", "comments"))
            for i, o in enumerate(S["bulbs"]): o.data.materials[0] = S["bulb"][(i + int(t * 3)) % 3]
            for i, (p, h, arms) in enumerate(S["guests"]): up = ramp(t, self.arr - .6 + .15 * i, self.arr + .1 + .15 * i) * (1 - .55 * ramp(t, w("last"), w("last") + 1)); p.e.location.z = .75 + .10 * up * abs(math.sin(t * 6 + i)); h.rotation_euler = (.08 * math.sin(t * 5 + i), .05 * math.sin(t * 3 + i), .2 * math.sin(t * 2.4 + i)); [setattr(a, "rotation_euler", (0, -1.7 * up + .25 * up * math.sin(t * 13 + i + j), 0)) for j, a in enumerate(arms)]
            if go:
                r = random.Random(3); k = min(1, (t - self.arr) * 1.5)
                for i in range(110): px, py, sp, ph = r.uniform(-5.5, 6), r.uniform(-2.2, 3), r.uniform(.10, .18), r.random(); u = (t * sp + ph) % 1; F[("dot", "cool", "warm")[i % 3]].append(((GX - 1 + px + .25 * math.sin(t * 2 + i), py, 6.0 * (1 - u)), k * 1.35, (0, 0, 0)))
        S["hood"].rotation_euler.y = -1.15 * hood
        if run and v > .1 and s != "smooth": F["smoke"] += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        self.moods(t, cheer, shrug)

    def shots(self):
        w, s = self.w, self.scene
        if s == "stop": return [(-1, (5.0, -7.2, 1.7), (.4, 0, 1.15), 52, 1), (w("stop"), (4.4, -7.6, 1.8), (.3, 0, 1.2), 52, 1), (w("stop", "stops") + .3, (3.4, -5.6, 2.0), (.3, 0, 1.35), 50, 1), (w("what") + .3, (2.2, -4.4, 2.1), (-.3, -.1, 1.65), 52, 1), (w("open", "opens"), (4.0, -5.0, 2.6), (.6, 0, 1.3), 48, 1), (w("open", "idea"), (3.0, -5.0, 2.4), (.2, 0, 1.45), 48, 1), (w("ask") + .5, (1.6, -4.6, 2.2), (-.2, 0, 1.6), 50, 1), (w("come"), (1.4, -7.8, 2.4), (0, -.3, 1.6), 48, 1), (w("come", "out"), (.4, -9.0, 2.5), (0, -.5, 1.75), 52, 1), (self.end + 2, (.1, -8.7, 2.5), (0, -.5, 1.75), 52, 1)]
        if s == "red": return [(-1, (4.8, -7.4, 1.8), (.3, 0, 1.2), 50, 1), (w("red"), (4.2, -8.6, 2.2), (.8, 0, 1.45), 48, 1), (w("red", "stops") + .5, (3.4, -9.6, 2.3), (1.2, 0, 1.7), 48, 1), (w("why1"), (2.6, -6.0, 2.1), (.75, 0, 1.7), 46, 1), (w("guess1") + .2, (1.8, -5.8, 2.0), (.8, 0, 1.7), 46, 1), (w("guess1", "engine"), (1.4, -6.6, 2.0), (.8, 0, 1.6), 48, 1), (w("ans1", "joined"), (1.0, -5.4, 1.6), (.1, 0, 1.0), 56, 1), (self.end + 2, (.4, -5.6, 1.7), (.1, 0, 1.0), 56, 1)]
        if s == "smooth": return [(-1, (5.0, -8.0, 1.9), (.5, 0, 1.2), 48, 1), (w("smooth", "hill"), (3.4, -10.6, 2.6), (1.6, 0, 1.6), 44, 1), (w("slow2", "slows"), (1.0, -8.6, 1.9), (.3, 0, 1.3), 46, 1), (w("climb"), (2.4, -5.4, 2.0), (-.2, 0, 1.6), 48, 1), (w("guess2") + .3, (1.0, -5.0, 2.0), (-.3, 0, 1.55), 48, 1), (w("guess2", "hill"), (.2, -8.8, 2.1), (.8, 0, 1.6), 46, 1), (w("ans2", "strength"), (-.4, -7.6, 2.0), (.3, 0, 1.6), 46, 1), (self.end + 2, (-.8, -7.4, 2.1), (.3, 0, 1.6), 46, 1)]
        return [(-1, (5.2, -7.6, 1.8), (.3, 0, 1.2), 50, 1), (w("reach") - .2, (4.6, -9.0, 2.2), (.6, 0, 1.4), 46, 1), (w("reach", "wedding") + .5, (GX - 2.6, -9.4, 2.5), (GX - .4, 2.0, 2.0), 40), (w("reach", "time") + .4, (GX - 2.0, -8.4, 2.4), (GX - .5, 1.8, 2.0), 40), (w("sis") + .3, (GX - 1.6, -5.4, 2.1), (GX - 3.0, .4, 1.7), 44), (w("last"), (GX - 3.6, -7.4, 2.3), (GX - 1.6, 1.2, 2.0), 45), (w("ques"), (GX - 1.8, -9.0, 2.6), (GX - 1.1, 1.8, 2.15), 48), (self.end + 2, (GX - 1.0, -9.6, 2.9), (GX - .9, 1.8, 2.2), 50)]


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def last(i): return L[i]["words"][-1][2]
    span = lambda a, b: max(.6, b - a); motor = lambda s, f=50: e.hum(s, f, f * 1.3); out = []
    def think(i): return [(last(i) + .15 + .4 * k, e.pop(), .6) for k in range(3)]   # three soft ticks while the viewer thinks
    if "stop" in L: out = [(.1, motor(span(.1, w("stop", "coughs")), 60), 1.8), *[(w("stop", "coughs") + .28 * k, e.thud(), 1) for k in range(4)], (w("stop", "stops"), e.hiss(1.4), 1), (w("open", "opens") + .1, e.clank(), 1), *think("ask"), (w("come") - .1, e.whoosh(.8), .8), *[(w("come", "piece") + .28 * i, e.pop(), 1) for i in range(5)], (w("come", "out"), e.ding(), .8)]
    elif "red" in L: out = [(.05, motor(span(.05, w("red", "dies")), 58), 1.8), (w("yes") + .3, e.horn(), .5), (w("red", "stops") - .2, e.squeal(.6), .6), (w("red", "dies") - .15, e.thud(), 1.4), (w("red", "dies") + .1, e.hiss(1), .8), *think("guess1"), (w("ans1", "joined") - .1, e.ding(), .8)]
    elif "smooth" in L: out = [(.05, motor(span(.05, w("slow2")), 58), 1.8), (w("slow2"), motor(span(w("slow2"), w("slow2", "slides")), 90), 2), (w("slow2", "slides"), e.squeal(1.2), .4), *think("guess2"), (w("ans2", "strength") - .1, e.ding(), .9)]
    else: out = [(.05, motor(span(.05, w("reach", "wedding") + .5), 60), 1.8), (w("reach", "time") - .1, e.horn(), .6), (w("reach", "time") + .5, e.ding(), .9), (w("sis") - .1, e.whoosh(.8), .7), *[(w("sis") + .5 * k, e.pop(), .8) for k in range(8)], *think("ques"), (last("ques") + .3, e.ding(), .8)]
    return out
