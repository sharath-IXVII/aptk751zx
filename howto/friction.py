"""Friction: a box on a floor, the tiny hills under it, a match, oil, wheels, a walk on ice and on wood, a tyre in the rain."""
from kit import *
from gravity import arrow

Y = -7.5; FZ = .14; BX = .50                       # the wooden floor, half the box
MZ = 1.95                                          # middle of the close-up
_a = [(.150, 4.3, .3), (.060, 9.1, 1.9), (.022, 17.3, .8)]
def hills(x): return sum(a * np.sin(k * x + p) for a, k, p in _a)                      # the floor
def hills2(x): return .82 * hills(x) + .030 * np.sin(13.1 * x + 1.1) + .012 * np.sin(23 * x)   # the box: nearly the same, so they lock
_x = np.linspace(-1.7, 1.7, 700)
def lift(d): return float(np.max(hills(_x) - hills2(_x - d)))


def rough(w, zfar, dy, hills=hills, n=260):
    """A block whose one side has hills; the other side is flat at zfar."""
    b = bmesh.new(); xs = np.linspace(-w, w, n); R = [[b.verts.new((x, y, z)) for x, z in p] for y, p in ((-dy, [(x, zfar) for x in xs]), (-dy, [(x, float(hills(x))) for x in xs]), (dy, [(x, float(hills(x))) for x in xs]), (dy, [(x, zfar) for x in xs]))]
    for k in range(4): p, q = R[k], R[(k + 1) % 4]; [b.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(n - 1)]
    [b.faces.new([r[e] for r in R]) for e in (0, -1)]; bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return b


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "wind", "smoke", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, blue, red, orange, wood = (c[k] for k in "iron dark steel light brass white blue red orange wood".split()); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); W2, W3 = c["wood2"], c["wood3"]
        q = P_("floor", (0, Y, 0)); [q.add(box(4.6, .40, .12, .012), [wood, W3, W2][i % 3], at=(0, -.84 + .42 * i, .08)) for i in range(5)]
        q = P_("ice", (0, Y, 0)); q.add(box(4.6, 2.1, .12, .04, at=(0, 0, .08)), mat(["#a9dcf2", "#c6ebf8", "#e4f7fd"])); [q.add(box(l, .03, .008, 0), mat("#f6fdff", glow=.9), at=(x, y, .144), rot=(0, 0, .5)) for l, x, y in ((.7, -1.2, -.5), (.4, -.9, -.6), (.9, .5, -.3), (.5, 1.2, -.7), (.6, .1, .5))]
        # the box
        q = P_("box"); q.add(box(2 * BX - .04, .80, 2 * BX - .06, .01, at=(0, 0, BX)), mat(["#b97f42", "#cd9455", "#dcab6d"], "wood"))
        for s in (-1, 1): [q.add(box(2 * BX, .04, .13, .008, at=(0, s * .41, z)), W2) for z in (.07, 2 * BX - .09)]; [q.add(box(.13, .04, 2 * BX - .02, .008, at=(x, s * .41, BX)), W2) for x in (-.44, .44)]; q.add(box(1.02, .035, .11, .006, at=(0, s * .405, BX)), W2, rot=(0, 0, 0))
        q.add(box(.34, .012, .24, .004, at=(0, -.428, BX)), white); q.add(cyl(.05, .012, "y", 20, at=(-.05, -.436, BX - .01)), dark); q.add(box(.10, .012, .07, 0, at=(.05, -.436, BX - .01)), dark)
        S["cart"] = Part(None); S["cart"].add(box(1.16, .84, .08, .015, at=(0, 0, .30)), mat("#3f7fa8")); S["cw"] = []
        for x in (-.40, .40):
            e = empty("cw", S["cart"].e, (x, 0, .14)); S["cw"].append(e); [S["cart"].add(cyl(.14, .09, "y", 32, at=(0, s * .40, 0)), dark, parent=e) for s in (-1, 1)]; [S["cart"].add(cyl(.05, .11, "y", 20, at=(0, s * .40, 0)), brass, parent=e) for s in (-1, 1)]; [S["cart"].add(box(.03, .10, .22, 0, at=(0, s * .402, 0)), light, parent=e) for s in (-1, 1)]; S["cart"].add(cyl(.025, .80, "y", 12), steel, parent=e); [S["cart"].add(box(.10, .04, .20, .005, at=(x, s * .32, .22)), iron) for s in (-1, 1)]
        S["ar"] = []
        for m in ("#ffcf3a", "#ff5a3a"): q = Part(None); arrow(q, mat(m, glow=1.05), .055); q.e.rotation_mode = "QUATERNION"; S["ar"].append(q)
        # close up: floor below, box above, oil between
        q = P_("lo", (0, Y, MZ)); q.add(rough(1.95, -.80, .42), mat(["#c98d4f", "#dba566", "#e9bb80"], "wood", 5)); q = P_("up", (0, Y, MZ)); q.add(rough(3.2, .95, .42, hills2), mat(["#8a4a2c", "#a05a38", "#b56c47"], "wood", 5)); oil = mat(["#d98a1e", "#eda22f", "#f7bb52"], glow=.95); S["oil"] = empty("oil", None, (0, Y, MZ - .30)); obj("o", box(3.9, .74, 1, 0, at=(0, 0, .5)), oil, S["oil"])
        q = P_("oils", (0, 0, 0)); S["oc"] = q
        # oil can, two gears
        q = P_("can"); q.add(lathe([(0, 0), (.20, 0), (.22, .03), (.22, .26), (.06, .42), (.05, .48), (0, .48)], "z", 36), red); q.add(tube([Vector(p) for p in ((0, 0, .44), (.12, 0, .62), (.34, 0, .74), (.52, 0, .74))], .022, 12), light, smooth=True); q.add(tube([Vector(p) for p in ((-.21, 0, .24), (-.36, 0, .22), (-.36, 0, .06), (-.21, 0, .05))], .022, 10), dark, smooth=True)
        q = P_("rig", (0, Y, 1.175)); [q.add(box(.14, .20, 1.0, .012, at=(x, .26, .50)), W2) for x in (-.47, .47)]; q.add(box(1.5, .46, .06, .01, at=(0, .16, .03)), W3); S["g"] = []
        for x, m in ((-.47, steel), (.47, brass)): e = empty("g", q.e, (x, 0, .95)); S["g"].append(e); q.add(gear(16, .47, .20, "y"), m, parent=e); q.add(cyl(.10, .30, "y", 24), dark, parent=e); q.add(box(.05, .22, .30, 0, at=(0, 0, .22)), dark, parent=e)
        S["bench"] = self.bench((0, Y), 1.35)
        # matchbox and match
        q = P_("mbox", (0, Y, 1.175)); q.add(box(1.50, .42, .86, .02, at=(0, 0, .43)), mat("#d9543f")); q.add(box(1.46, .02, .34, 0, at=(0, -.215, .30)), mat(["#4b2f28", "#5c3a30", "#6d463a"], "ground", 14)); q.add(box(.60, .012, .20, 0, at=(0, -.215, .66)), c["orange"]); q.add(cyl(.07, .014, "y", 24, at=(0, -.222, .66)), white)
        q = P_("match"); q.add(box(.06, .06, 1.0, .006, at=(0, 0, .55)), mat(["#dcb67a", "#e9c890", "#f3daac"], "wood")); S["mh"] = q.add(ball(.065, sq=(1, 1, 1.35)), mat("#a8322a"), smooth=True); S["mm"] = (mat("#a8322a"), mat("#33252a")); f = S["fl"] = empty("fl", q.e, (0, 0, 0)); [q.add(lathe([(0, -.10 * k), (.10 * k, -.02 * k), (.135 * k, .10 * k), (.09 * k, .28 * k), (.03 * k, .46 * k), (0, .55 * k)], "z", 24), mat(m, glow=1.3), parent=f, smooth=True, at=(0, -.03 * i, 0)) for i, (k, m) in enumerate(((1.0, "#ff7a2a"), (.66, "#ffd24a"), (.34, "#fff4c0")))]
        # somebody who walks
        W = S["wk"] = empty("wk", None); q = S["man3"] = Part(W); S["legs"] = []; navy = c["navy"]
        for s in (-1, 1): e = empty("leg", W, (0, s * .11, .60)); S["legs"].append(e); q.add(rod((0, 0, .06), (0, 0, -.46), .085, 16), navy, smooth=True, parent=e); q.add(ball(.10, (.05, 0, -.53), (1.5, .85, .62)), red, smooth=True, parent=e); q.add(box(.27, .15, .035, .01, at=(.05, 0, -.585)), white, parent=e)
        S["bd"], S["hd"], S["am"] = driver(W, (0, 0, .56)); jeep(S); S["wet"] = Part(None, (0, 0, 0)); S["wet"].add(box(60, 3.6, .012, 0, at=(0, 0, .082)), mat(["#5a86a0", "#6c9ab4", "#82b0c8"], "ground", 1.4))
        self.mechanic((-1.15, Y, FZ), turn=0)

    def motion(self):
        w, q = self.w, self.q; self.fr = w("slide", "free") - .1; self.MX = self.turned(.42 * q(self.fr, self.fr + .3)); a = w("slide", "slides") - .55; b = w("match"); self.sa = a; self.BXA = self.turned(.42 * q(a, a + .3)); r = w("wheel", "rolls") - .3; self.WX = self.turned(.55 * q(r, r + .5))
        o = w("oil", "float") - .2; self.OX = self.turned(.55 * q(o, o + .4)); k = w("walk"); self.KX = self.turned(1.75 / (w("tyre") - k) * (self.T > k))
        en = w("end") - .1; s, m = w("end", "stops") - .1, w("end", "moves") - .1; v = 5.0 * (1 - q(s, s + 1.0)) + 5.0 * q(m, m + 1.4); self.CV = np.where(self.T < en, 4.2, v); self.CX = self.turned(self.CV)

    def point(self, i, a, d, on):
        q = self.S["ar"][i]; L = Vector(d).length * on; q.show(1 if on > .03 and L > .02 else 0); q.e.location = a; q.e.rotation_quaternion = Vector(d).to_track_quat("Z", "Y"); k = max(.5, min(1.3, L * 1.6)); q.e.scale = (k, k, max(.001, L))

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, zo, ma, oi, wh, ic, wa, ty, en, fin = w("box") - .15, w("zoom") - .1, w("match") - .1, w("oil") - .1, w("wheel") - .1, w("ice") - .1, w("walk") - .1, w("tyre") - .1, w("end") - .1, w("end2", "just") - .15; mc = w("oil", "machine") - .5; tease, done = t < b0, t >= fin
        push = tease or b0 <= t < zo or self.sa <= t < ma or wh <= t < ic; micro = zo <= t < self.sa or oi <= t < mc; match = ma <= t < oi; gears = mc <= t < wh; ice = ic <= t < wa; walk = wa <= t < ty; road = ty <= t < fin
        for a, z in ((b0, 1.0), (zo, 1.9), (ma, 1.9), (oi, 1.9), (mc, 1.9), (wh, 1.0), (ic, .9), (fin, .9)): self.puff((0, Y - .8, z), a, 1.7, 16)
        for k in ("floor", "ice", "box", "cart", "lo", "up", "oils", "can", "rig", "bench", "mbox", "match", "man3", "bd", "car", "wet", "man"): S[k].show(0)
        [q.show(0) for q in S["ar"]]; S["oil"].scale = (1, 1, .0001); S["oil"].location.z = -50; [setattr(o, "rotation_euler", (0, 0, 0)) for o in S["arms"]]
        # the box on the floor
        if push or done or walk: S["floor"].show(1)
        if push or done:
            rl = wh <= t < ic; sl = tease or self.sa <= t < ma; x = -.35 + .42 * t if tease else -.30 + self.at(self.BXA, t) if sl else -.25 + self.at(self.WX, t) if rl else .15; cx = w("wheel", "wheels") - .3; up = .34 * ramp(t, cx - .25, cx + .05) if rl else 0; S["box"].pop(t, b0 + .1 if not done else fin + .05) if (b0 <= t < zo or done) else S["box"].show(1)
            hv = w("box", "push") - .05; tr = .006 * math.sin(t * 45) * (b0 <= t < zo and t > hv + .3); S["box"].e.location = (x + tr, Y, FZ + up)
            if rl: S["cart"].pop(t, cx); S["cart"].e.location = (x, Y, FZ); [setattr(e, "rotation_euler", (0, (x + .25) / .14, 0)) for e in S["cw"]]
            if not done:
                r0 = w("wheel", "rolls") - .4; man_x = x - BX - .62 if not rl else -.25 - BX - .62 + min(.55, self.at(self.WX, t)); lean = 1 if tease or sl else ramp(t, hv, hv + .3) if b0 <= t < zo else 0; S["man"].show(1); S["man"].e.location = (man_x, Y - .05, FZ + .02); S["man"].e.rotation_euler = (0, .22 * lean + .02 * math.sin(t * 30) * lean, 0); [setattr(o, "rotation_euler", (0, -.28 - .02 * lean, -.10 * s)) for o, s in zip(S["arms"], (-1, 1))]
                pw = 1.0 if tease or sl else ramp(t, hv, hv + .4) if not rl else ramp(t, r0, r0 + .2) * (self.at(self.WX, t) < .55); L = .62 if sl else .85 if not rl else .22; ho = ramp(t, w("box", "holding") - .3, w("box", "holding")) if b0 <= t < zo else 1 if tease or sl else 0
                self.point(0, (x - BX - .10 - L, Y - .52, FZ + up + .42), (L, 0, 0), pw); self.point(1, (x + BX * .2 + .30, Y - .62, FZ + .10), (-(.55 if sl else .85), 0, 0), ho)
                if sl: F["puff"] += [((x - BX - .1 - .5 * u, Y - .3 + .3 * math.sin(i * 2), FZ + .06 + .18 * u), .22 * math.sin(P * u), (0, 0, i)) for i in range(7) for u in [(t * 1.2 + i / 7) % 1]]
        # the tiny hills
        if micro:
            S["lo"].show(1); S["up"].show(1); dn = w("zoom", "box") - .35; lk = w("zoom", "lock") - .1; ol = oi <= t < mc; fl = w("oil", "float") - .2
            if not ol: hd = ramp(t, w("slide", "harder") - .2, w("slide", "harder") + .2); d = self.at(self.MX, t); z = lift(d) + 1.15 * (1 - ramp(t, dn, dn + .6)) + .16 * (1 - ramp(t, lk - .1, lk + .15)) + .012; dx = d + .010 * hd * (d <= 0) + .006 * math.sin(t * 40) * hd * (d <= 0)
            else: k = ramp(t, fl, fl + .5); d = .37 + self.at(self.OX, t); po = ramp(t, w("oil", "oil") - .05, fl + .1); z = lift(.37) + .012; z = lerp(z, .52, k); dx = d; S["oil"].location.z = MZ - .30; S["oil"].scale = (1, 1, max(.001, (.30 + z + .22) * po))
            S["up"].e.location = (dx, Y, MZ + z)
            if not ol and t > lk:
                g = hills2(_x - dx) + z - hills(_x); tp = [i for i in range(4, len(_x) - 4) if g[i] < .05 and g[i] == g[i - 4:i + 5].min() and abs(_x[i]) < 1.5]
                F["warm" if t > self.fr or t > w("slide") else "dot"] += [((_x[i], Y - .46, MZ + float(hills(_x[i])) + .01), 1.5 + .4 * math.sin(t * 9), (0, 0, 0)) for i in tp]
                if t > self.fr: r = random.Random(int(t * 24)); F["spark"] += [((r.uniform(-1.2, 1.2), Y - .48, MZ + r.uniform(-.1, .2)), (r.uniform(.4, 1), 1, 1), (0, r.random() * 3, 0)) for _ in range(12)]
            pl = w("slide", "harder") - .2
            if not ol and t > pl: self.point(0, (-1.02, Y - .50, MZ + z + .58), (.80, 0, 0), ramp(t, pl, pl + .4))
            if ol and t > w("oil", "oil"): F["dot"] += [((-1.4 + 2.8 * ((i * .618 + t * .16) % 1), Y - .40, MZ + .22 + .05 * math.sin(i * i * 1.7)), .55 * ramp(t, fl, fl + .4), (0, 0, 0)) for i in range(26)]
            if ol: S["can"].show(1.25 if t < fl + .3 else 0); S["can"].e.location = (-1.02, Y - .75, MZ + .86); S["can"].e.rotation_euler = (0, .55 * ramp(t, w("oil") - .1, w("oil", "oil")), 0)
            if ol and w("oil", "oil") - .1 < t < fl: F["dot"] += along([(-.18, Y - .72, MZ + 1.26), (-.05, Y - .60, MZ + .2)], 10, t, 1.8, 1.5)
        # the match
        if match or gears: S["bench"].show(1); S["man"].show(1); S["man"].e.location = (-1.75, Y + .95, 1.0); S["man"].e.rotation_euler = (0, 0, -.75)
        if match:
            S["mbox"].show(1); st = w("match", "strike") - .05; bn = w("match", "burns") - .7; k = ramp(t, st, st + .5); u = ramp(t, st + .5, bn + .5); S["match"].pop(t, ma + .3); S["match"].e.location = (lerp(lerp(-.62, .62, k), .35, u), Y - .30 - .35 * u, lerp(1.175 + .30, 2.12, u)); S["match"].e.rotation_euler = (lerp(.25, .1, u), lerp(-.5 + 1.0 * k, 2.75, u), 0); on = ramp(t, bn - .25, bn + .3); S["fl"].scale = (on * (1 + .06 * math.sin(t * 21)), 1, max(.001, on * (1 + .12 * math.sin(t * 17)))); S["fl"].rotation_euler.y = -S["match"].e.rotation_euler.y; S["mh"].data.materials[0] = S["mm"][int(on > .5)]
            if st < t < st + .6: r = random.Random(int(t * 30)); F["spark"] += [((lerp(-.62, .62, k) + r.uniform(-.2, .1), Y - .36, 1.48 + r.uniform(-.08, .15)), (1, 1.2, 1.2), (0, r.random() * 3, 0)) for _ in range(18)]; F["warm"] += [((-.62 + 1.24 * k * i / 12, Y - .28, 1.48), 1.2, (0, 0, 0)) for i in range(12)]
            if on > .5: p = S["match"].e.location; F["smoke"] += [((p.x + .08 * math.sin(t * 3 + i), p.y, p.z + .55 + .6 * v), .45 * math.sin(P * v), (0, 0, i)) for i in range(6) for v in [(t * .6 + i / 6) % 1]]; F["warm"] += [((p.x + .30 * math.sin(i * i * 1.7), p.y - .05, p.z + .1 + .75 * v), .9 * math.sin(P * v), (0, 0, 0)) for i in range(18) for v in [(t * .8 + i * .618) % 1]]
        else: S["fl"].scale = (.001,) * 3
        if gears:
            S["rig"].show(1); S["can"].show(1); S["can"].e.location = (-.70, Y - .10, 2.62); S["can"].e.rotation_euler = (0, .45, 0); a = 2.2 * (t - mc); S["g"][0].rotation_euler.y = a; S["g"][1].rotation_euler.y = -a + P / 16; F["dot"] += along([(.02, Y - .10, 3.05), (.02, Y - .10, 2.24)], 7, t, 1.6, 1.4); F["dot"] += [((s * .47 + .47 * math.cos(b), Y - .13, 2.125 + .47 * math.sin(b)), .8, (0, 0, 0)) for i in range(14) for s in (-1, 1) for b in [TAU * i / 14 + s * -a]]
        # a walk on ice, then on wood
        if ice or walk:
            S["man3"].show(1); S["bd"].show(1); K = S["wk"]; [setattr(e, "rotation_euler", (0, 0, 0)) for e in S["am"]]; S["hd"].location.z = .94
            if ice:
                S["ice"].show(1); a, d = w("ice", "slips") - .1, w("ice", "down") - .45; wk = max(0, min(t, a) - w("ice", "walk") + .3); k = ramp(t, a, d + .1); f = ramp(t, d, d + .45); st_ = .28 * math.sin(4 * wk); x = -.75 + .30 * wk; sh = .05 * math.sin(16 * t) * k * (1 - f)
                S["legs"][0].rotation_euler.y = lerp(st_, .75 + sh, k); S["legs"][1].rotation_euler.y = lerp(lerp(-st_, -.65 - sh, k), .12, f); K.location = (x + .15 * k, Y, FZ + .02 - .10 * k * (1 - f) + .02 * f); K.rotation_euler = (0, -1.45 * f, 0); [setattr(e, "rotation_euler", (0, -1.5 * k + .5 * math.sin(13 * t) * k * (1 - f), 0)) for e in S["am"]]; self.point(1, (x - .25, Y - .45, FZ + .10), (-.62, 0, 0), k * (1 - f))
                if f > 0: self.puff((x - .7, Y - .3, .35), d + .4, .9, 9); K.location.z = FZ + .02 + .20 * f
            else:
                p = self.at(self.KX, t); s = .42 * math.sin(p * 6.2); x = -1.05 + p; S["legs"][0].rotation_euler.y = s; S["legs"][1].rotation_euler.y = -s; K.location = (x, Y, FZ + .02 - .05 * abs(math.sin(p * 6.2))); K.rotation_euler = (0, .06, 0); S["am"][0].rotation_euler.y = .9 - s; S["am"][1].rotation_euler.y = .9 + s
                self.point(1, (x - .10, Y - .50, FZ + .08), (-.60, 0, 0), ramp(t, w("walk", "back") - .45, w("walk", "back") - .1)); self.point(0, (x + .22, Y - .30, FZ + .95), (.66, 0, 0), ramp(t, w("walk", "forward") - .4, w("walk", "forward") - .05))
        # a tyre on the road, dry and wet
        if road:
            x = self.at(self.CX, t) - self.at(self.CX, ty) - 1.0; v = self.at(self.CV, t); self.fx = x; self.drive(t, x, v if t >= en else 1.5, v > .3); S["car"].show(1); rn = w("tyre", "rain") - .3; k = ramp(t, rn, rn + .5) * (1 if t < en else 0); X = x + 1.25
            if k > 0:
                S["wet"].show(1); S["wet"].e.location = (x, 0, -.02 * (1 - k)); F["wind"] = [((X - 3 + 6 * ((i * .618) % 1), -2.0 + 2.6 * ((i * .37) % 1), 4.2 * (1 - ((t * 1.9 + i * .271) % 1))), (.32, .7, .7), (0, P / 2 - .12, 0)) for i in range(60)]
                th = w("tyre", "throw") - .2; g = max(.25, ramp(t, th, th + .4)); F["cool"] += [((X - .15 - 1.1 * u + .1 * math.sin(i), -.95 - (.25 + .75 * ((i * .37) % 1)) * u * g, .12 + 1.5 * u * (1 - u) * (.5 + (i * .53) % 1) * g), 1.9 * (1 - u) ** .4, (0, 0, 0)) for i in range(int(110 * g)) for u in [(t * 1.7 + i * .618) % 1]]
            if ty <= t < rn: self.point(1, (X - .15, -1.30, .16), (-.75, 0, 0), ramp(t, ty + .4, ty + .8)); self.point(0, (X - .45, -1.10, 1.42), (.80, 0, 0), ramp(t, ty + .8, ty + 1.2))
            s = w("end", "stops")
            if s - .1 < t < s + 1.1: F["smoke"] += [((x + (1.25 if i % 2 else -1.25) - .8 * u, -.95, .12 + .35 * u), .8 * math.sin(P * u), (0, 0, i)) for i in range(16) for u in [(t * 1.6 + i / 16) % 1]]
        else: self.fx = 0
        H = [S["head"]]; S["head"].rotation_euler = (.05 * math.sin(t * 2.1), .08 * math.sin(t * 3.3), .12 * math.sin(t * .9))
        if match or gears: self.moods(t, (w("match", "burns"), w("oil", "needs")), ())

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, zo, ma, oi, wh, ic, wa, ty, en, fin = w("box") - .15, w("zoom") - .1, w("match") - .1, w("oil") - .1, w("wheel") - .1, w("ice") - .1, w("walk") - .1, w("tyre") - .1, w("end") - .1, w("end2", "just") - .15; mc = w("oil", "machine") - .5; sa = self.sa
        return [(-1, g(.6, -7.4, 1.8), g(-.10, 0, 1.0), 44), (b0, g(.4, -7.0, 1.7), g(-.05, 0, 1.0), 44), (b0 + .04, g(.6, -7.4, 1.8), g(-.15, 0, 1.0), 45), (w("box", "holding"), g(.6, -6.2, 1.5), g(-.12, 0, .85), 45), (zo, g(.6, -5.6, 1.3), g(-.05, 0, .72), 45),
                (zo + .04, g(.2, -6.6, 2.25), g(0, 0, 2.25), 45), (w("zoom", "lock"), g(.1, -4.7, 2.0), g(0, 0, 2.05), 45), (w("slide"), g(.1, -4.4, 1.98), g(0, 0, 2.05), 45), (sa, g(0, -5.0, 2.05), g(0, 0, 2.10), 45), (sa + .04, g(.6, -7.0, 1.7), g(-.05, 0, .95), 45), (ma, g(.7, -7.2, 1.7), g(.45, 0, .95), 45),
                (ma + .04, g(.4, -6.6, 2.4), g(0, 0, 1.85), 45), (w("match", "strike"), g(.3, -5.4, 2.1), g(0, -.1, 1.75), 45), (oi, g(.2, -5.6, 2.2), g(.12, -.1, 2.05), 45), (oi + .04, g(.2, -6.0, 2.25), g(-.05, 0, 2.30), 45), (w("oil", "float"), g(.1, -5.0, 2.12), g(0, 0, 2.18), 45), (mc, g(0, -4.9, 2.12), g(0, 0, 2.18), 45), (mc + .04, g(.4, -6.6, 2.5), g(0, 0, 2.12), 45), (wh, g(.3, -6.0, 2.4), g(0, 0, 2.12), 45),
                (wh + .04, g(.6, -7.4, 1.8), g(-.10, 0, 1.05), 45), (w("wheel", "rolls"), g(.5, -7.0, 1.6), g(0, 0, 1.0), 45), (ic, g(.6, -7.4, 1.6), g(.55, 0, 1.0), 45), (ic + .04, g(.4, -7.2, 1.7), g(-.35, 0, 1.0), 45), (wa, g(.2, -6.4, 1.5), g(-.35, 0, .90), 45), (wa + .04, g(.4, -7.0, 1.6), g(-.45, 0, .98), 45), (ty, g(.6, -6.2, 1.4), g(.80, 0, .90), 45),
                (ty + .04, (1.6, -8.4, 1.9), (.55, 0, 1.15), 45, 1), (w("tyre", "rain") - .3, (2.0, -6.0, 1.5), (1.0, -.4, .85), 45, 1), (w("tyre", "throw"), (2.4, -5.0, 1.4), (1.05, -.6, .72), 45, 1), (en, (2.5, -5.2, 1.4), (1.0, -.6, .75), 45, 1), (en + .04, (1.2, -10.2, 2.2), (.2, 0, 1.45), 44, 1), (fin, (.8, -9.6, 2.1), (.1, 0, 1.45), 44, 1), (fin + .04, g(.6, -6.6, 1.8), g(.15, 0, .80), 45), (self.end + 2, g(.4, -5.2, 1.6), g(.15, 0, .75), 45)]
