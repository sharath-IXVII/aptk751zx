"""Gravity: a cloth that bends under a heavy ball, the Earth in its bent net, an apple, a stone and a feather in a glass tube, a ball thrown round the Earth, tides, and a jump on the Moon."""
from kit import *

Y = -7.5; CZ = 1.32; RC = 1.22; Q = Vector((0, 0, 300))      # the cloth; Q is the middle of the Earth in the space pictures, far above the village
TZ, TH = 1.175, 2.35                                          # glass tube on the bench
R0, TOPS = 1.47, .27                                          # where the ball is thrown (from the Earth's middle), height of one step
g_ = lambda r, a: 1 / math.sqrt(r * r + a * a)
def dip(r, R, a, d): return -d * max(0, g_(r, a) - g_(R, a)) / (g_(0, a) - g_(R, a))
bend = lambda r: dip(r, RC, .30, .62)
net = lambda r: dip(r, 3.6, 1.0, 1.5)


def flight(v, n=900):
    """Path (x, z) of a ball thrown sideways at R0 with v times the speed of a round orbit; ends on the ground."""
    x, z, vx, vz = 0, R0, v / math.sqrt(R0), 0; out = [(x, z)]; h = 2 * math.pi * R0 ** 1.5 / n
    for _ in range(n):
        for _ in range(4): r = math.hypot(x, z) ** 3; vx -= x / r * h / 4; vz -= z / r * h / 4; x += vx * h / 4; z += vz * h / 4
        out.append((x, z))
        if math.hypot(x, z) < 1.04: break
    return out


def bent(o, f):
    """A second shape for a flat net: every point sinks by f(distance from the middle)."""
    o.shape_key_add(name="flat"); k = o.shape_key_add(name="bent")
    for p in k.data: p.co.z += f(math.hypot(p.co.x, p.co.y))
    k.value = 0; return k


def plain(o): o.pass_index = 0; return o      # drawn without an outline


def lines(R, step, r, n, square=False):
    """Crossing lines, cut to a circle or a square."""
    b = bmesh.new()
    for u in np.arange(-R + step, R - step / 2, step) if not square else np.arange(-R, R + .01, step):
        m = R if square else math.sqrt(max(0, R * R - u * u)); p = np.linspace(-m, m, n)
        for a, c in zip(p, p[1:]): rod((u, a, 0), (u, c, 0), r, 6, bm=b); rod((a, u, 0), (c, u, 0), r, 6, bm=b)
    return b


LAND = [(8, 20, 24, 17), (-14, 25, 20, 11), (24, 5, 11, 20), (24, 45, 11, 10), (50, 15, 10, 20), (57, 60, 15, 40), (60, 105, 13, 38), (42, 95, 13, 28), (30, 105, 11, 15), (23, 79, 8, 8), (15, 77.5, 7, 4.5), (15, 101, 8, 6), (0, 113, 5, 7), (-25, 134, 11, 19), (64, 26, 8, 9), (50, -100, 15, 24), (62, -110, 9, 32), (37, -98, 9, 16), (22, -102, 7, 6), (73, -40, 10, 14), (-6, -60, 14, 16), (-24, -64, 14, 9), (-42, -70, 13, 4.5), (36, 137, 6, 3), (-20, 47, 6, 2.5)]


def earth(q, r):
    """A globe with the real continents in simple shapes."""
    q.add(ball(r, sub=5), mat(["#1f6fb5", "#2a85cc", "#3f9bdd"]), smooth=True); b = ball(r * 1.012, sub=6); ice = ball(r * 1.014, sub=5)
    def land(p):
        d = p.normalized(); la, lo = math.degrees(math.asin(d.z)), math.degrees(math.atan2(d.y, d.x)); w = .10 * math.sin(d.x * 17 + d.y * 9) + .08 * math.sin(d.z * 23 + d.x * 11); c = math.cos(math.radians(la))
        return any(((la - a) / u) ** 2 + (((lo - o + 180) % 360 - 180) * c / (v * max(.35, math.cos(math.radians(a))))) ** 2 < 1 + w for a, o, u, v in LAND)
    bmesh.ops.delete(b, geom=[f for f in b.faces if not land(f.calc_center_median())], context="FACES"); q.add(b, mat(["#3f8f3f", "#58a84a", "#86bd58"], "ground", 2.2), smooth=True)
    bmesh.ops.delete(ice, geom=[f for f in ice.faces if (lambda d: not (d.z > .95 + .02 * math.sin(8 * math.atan2(d.y, d.x)) or d.z < -.93 + .02 * math.sin(7 * math.atan2(d.y, d.x))))(f.calc_center_median().normalized())], context="FACES"); q.add(ice, mat("#f4f8fb"), smooth=True)


def moon(q, r):
    b = ball(r, sub=5); g = random.Random(5); C = [(Vector((g.gauss(0, 1), g.gauss(0, 1), g.gauss(0, 1))).normalized(), g.uniform(.12, .34)) for _ in range(26)]
    for v in b.verts:
        d = v.co.normalized(); k = 0
        for c, s in C: a = d.angle(c) / s; k += (-.05 * (1 - a * a) if a < 1 else .03 * math.exp(-((a - 1) / .18) ** 2)) * s * 3
        v.co = d * r * (1 + k)
    q.add(b, mat(["#a9a7a0", "#c6c3ba", "#dedbd1"]), smooth=True)


def arrow(q, m, r=.045):
    """An arrow of length 1 that points up."""
    q.add(cyl(r, .72, "z", 14, at=(0, 0, .36)), m, smooth=True); q.add(cyl(r * 2.6, .30, "z", 20, r2=.001, at=(0, 0, .85)), m)


def feather(q):
    b = bmesh.new(); n = 16; rows = []
    for i in range(n + 1): u = i / n; x = -.30 + .62 * u; w = .095 * math.sin(P * min(1, u * .93 + .07)) ** .6 * (1 if i % 4 else .80); z = .10 * (u - .5) ** 2 * 2; rows.append([b.verts.new((x, s * w, z + abs(s) * .02)) for s in (-1, 0, 1)])
    for u, v in zip(rows, rows[1:]): [b.faces.new((u[j], v[j], v[j + 1], u[j + 1])) for j in (0, 1)]
    bmesh.ops.solidify(b, geom=b.faces[:], thickness=.012); q.add(b, mat("#fff6e6")); q.add(tube([Vector((-.42 + .74 * i / 8, 0, .20 * (-.17 + 1.17 * i / 8 - .5) ** 2 + .014)) for i in range(9)], .009, 6), mat("#d98a3a"))


class Movie(Film):
    USE = ("puff", "dot", "cool", "wind")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, white, red = (c[k] for k in "iron dark steel light brass orange white red".split()); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); W2, W3 = c["wood2"], c["wood3"]
        # the cloth in its wooden ring
        q = P_("cloth", (0, Y, CZ)); q.add(ringm(RC + .10, RC - .01, .10, "z", 64), W3); [q.add(rod((1.24 * math.cos(a), 1.24 * math.sin(a), 0), (1.36 * math.cos(a), 1.36 * math.sin(a), -CZ), .055, 14), W2, smooth=True) for a in np.arange(5) * TAU / 5 + .3]
        b = bmesh.new(); rows = [[b.verts.new((r * math.cos(a), r * math.sin(a), .02)) for a in np.arange(72) * TAU / 72] for r in np.linspace(.02, RC, 34)]; b.faces.new(rows[0]); [b.faces.new((u[i], v[i], v[(i + 1) % 72], u[(i + 1) % 72])) for u, v in zip(rows, rows[1:]) for i in range(72)]
        S["k1"] = [bent(q.add(b, mat(["#2f6d9c", "#3b7fb2", "#4a92c6"]), smooth=True), bend), bent(plain(q.add(lines(RC, RC / 6, .0085, 30), mat("#d8ecf7"), at=(0, 0, .026))), bend)]
        P_("iron").add(ball(.25, sub=5), dark, smooth=True); P_("small").add(ball(.085, sub=4), orange, smooth=True)
        # space: a dark wall with stars, the Earth in a net, the Moon
        q = P_("space", Q); q.add(box(80, .1, 80, 0, at=(0, 14, 0)), mat(["#0b1026", "#101735", "#1a2250"], "ground", .12, glow=1)); r = random.Random(3); st = [bmesh.new(), bmesh.new()]
        for i in range(520): k = r.uniform(.012, .034) * (2.0 if i % 17 == 0 else 1); ball(k, (r.uniform(-16, 16), 13.6, r.uniform(-22, 16)), bm=st[i % 5 == 0], sub=1)
        for g, m in zip(st, ("#dfe8ff", "#ffe2a8")): b_ = bpy.data.meshes.new("st"); g.to_mesh(b_); g.free(); put("st", b_, mat(m, glow=1.3), q.e, idx=0)
        q = P_("net", Q); S["k2"] = [bent(plain(q.add(lines(3.6, .6, .016, 46, True), mat("#6fc3ff", glow=.95))), net)]
        q = P_("earth", Q); S["globe"] = empty("globe", q.e); sub = Part(S["globe"]); earth(sub, 1.0); q = P_("moon", Q); S["mg"] = empty("mg", q.e); moon(Part(S["mg"]), .27)
        sea = mat("#5bb8f0", glow=.9); q = P_("sea", Q); q.add(cyl(1.0, .05, "y", 96), sea, smooth=False)
        S["ar"] = [];
        for i, m in enumerate(("#ffcf3a", "#ff7a4a")): q = Part(None); arrow(q, mat(m, glow=1.05)); q.e.rotation_mode = "QUATERNION"; S["ar"].append(q)
        P_("ball", Q).add(ball(.06, sub=3), mat("#ff8a2a", glow=1.05), smooth=True); S["fl"] = [flight(v) for v in (.52, .80, 1.0)]; S["mark"] = [Part(None) for _ in (0, 1)]
        for q, f in zip(S["mark"], S["fl"]): v = Vector((f[-1][0], 0, f[-1][1])).normalized(); q.e.location = Q + v; q.e.rotation_mode = "QUATERNION"; q.e.rotation_quaternion = v.to_track_quat("Z", "Y"); q.add(ball(.075, sub=3), mat("#ff5a3a", glow=1), smooth=True)
        # an apple tree and its apple
        q = P_("tree", (-.35, -6.2, 0)); bark = mat(["#6b4226", "#855432", "#9c6a42"], "wood"); q.add(tube([Vector(p) for p in ((0, 0, -.1), (.03, 0, .7), (-.02, 0, 1.4), (.05, 0, 2.1))], .17, 14), bark, smooth=True); [q.add(rod(a, b, .075, 10), bark, smooth=True) for a, b in (((.02, 0, 1.75), (.85, -.35, 2.75)), ((0, 0, 1.6), (-.75, -.15, 2.5)), ((.04, 0, 2.0), (.1, 0, 3.0)))]
        r = random.Random(8); lf = [bmesh.new(), bmesh.new()]
        for i in range(46): a = r.random() * TAU; h = r.uniform(-1, 1); k = math.sqrt(1 - h * h); ball(r.uniform(.30, .46), (1.05 * k * math.cos(a) + .05, .72 * k * math.sin(a), 3.15 + .72 * h), bm=lf[i % 2], sub=3)
        q.add(lf[0], mat(["#2f7a3a", "#3f9446", "#5cae52"]), smooth=True); q.add(lf[1], mat(["#3a8a40", "#52a34c", "#74bd5c"]), smooth=True)
        def fruit(q, r=.10): q.add(lathe([(r * math.sin(a) * (1 + .07 * math.cos(a)), r * (-.90 * math.cos(a) - .28 * math.exp(-(a / .5) ** 2) * -1 - .38 * math.exp(-((P - a) / .5) ** 2))) for a in np.linspace(0, P, 24)], "z", 40), mat(["#c92f2b", "#e0443a", "#f0674c"]), smooth=True); q.add(rod((0, 0, .5 * r), (.12 * r, 0, 1.45 * r), .09 * r, 8), bark); q.add(ball(.40 * r, sq=(1, .35, .5), sub=3), mat("#5cae52"), at=(.48 * r, 0, 1.25 * r), rot=(0, -.4, 0), smooth=True)
        for p in ((-.95, -.62, 2.75), (-.35, -.86, 2.95), (.55, -.80, 3.25), (-.70, -.70, 3.45), (.95, -.50, 2.95)): t_ = Part(q.e, p); fruit(t_)
        fruit(P_("apple")); fruit(P_("apple2"), .27)
        # stone and feather in a glass tube, with a pump
        S["bench"] = self.bench((0, Y), 1.15); q = P_("tube", (0, Y, TZ)); q.add(ringm(.66, .635, TH, "z", 64, at=(0, 0, TH / 2 + .06), a0=.10, a1=P - .10), mat("#b8d6e2")); q.add(cyl(.74, .09, "z", 56, at=(0, 0, .045)), dark); q.add(cyl(.74, .10, "z", 56, at=(0, 0, TH + .10)), iron); [q.add(cyl(.02, TH, "z", 10, at=(s * .70, -.02, TH / 2 + .06)), light) for s in (-1, 1)]; q.add(cyl(.62, .02, "z", 48, at=(0, 0, .10)), mat("#e9d7a8"))
        q = P_("pump", (1.12, Y - .35, TZ)); q.add(cyl(.17, .36, "x", 32, at=(0, 0, .20)), orange); [q.add(ringm(.185, .16, .03, "x", 32, at=(x, 0, .20)), dark) for x in (-.12, 0, .12)]; q.add(box(.44, .30, .05, .01, at=(0, 0, .025)), iron); q.add(tube([Vector(p) for p in ((0, 0, .36), (0, 0, .55), (-.10, .06, .62), (-.42, .30, .62), (-.47, .33, .62))], .035, 12), brass, smooth=True); S["dial"] = empty("dial", q.e, (0, -.20, .20)); q.add(cyl(.12, .04, "y", 32, at=(0, -.17, .20)), white); q.add(box(.014, .012, .10, 0, at=(0, 0, .04)), red, parent=S["dial"])
        q = P_("stone"); b = ball(.13, sub=4); [setattr(v, "co", v.co * (1 + .10 * math.sin(v.co.x * 31 + 1) * math.sin(v.co.z * 27) + .07 * math.sin(v.co.y * 40))) for v in b.verts]; q.add(b, mat(["#6f6a68", "#8b8581", "#a39c96"], "ground", 6)); feather(P_("feather"))
        # two places to jump: the Earth and the Moon
        for k, x, top, mm in (("pE", -.62, ["#3f8f3f", "#58a84a", "#86bd58"], "#8a5a34"), ("pM", .62, ["#a9a7a0", "#c6c3ba", "#dedbd1"], "#8d8b85")):
            q = P_(k, Q + Vector((x, 0, -1.2))); q.add(cyl(.50, .10, "z", 48, at=(0, 0, -.05)), mat(top, "ground", 3)); q.add(lathe([(0, -.62), (.16, -.55), (.36, -.32), (.48, -.10), (0, -.10)], "z", 40), mat(mm, "ground", 4)); q.add(box(.05, .05, 6.6 * TOPS + .72, .005, at=(-.42, .22, (6.6 * TOPS + .72) / 2)), W3)
            for i in range(7): q.add(box(.20 if i % 6 else .30, .05, .035, .004, at=(-.36, .21, .70 + TOPS * i)), white if i else brass)
        for x, y, r_ in ((.20, -.28, .09), (-.05, -.38, .06), (.33, .02, .07)): S["pM"].add(ringm(r_, r_ * .7, .025, "z", 24, at=(x, y, .005)), mat("#8d8b85"))
        S["man2"], S["head2"], S["arms2"] = driver(None, (0, 0, 0)); S["man3"], S["head3"], S["arms3"] = driver(None, (0, 0, 0))
        self.mechanic((-1.62, Y + 1.35, 1.0))

    def motion(self): pass

    def point(self, q, a, d, on):
        """Arrow q from a along d, size on."""
        q.show(1 if on > .02 else 0); q.e.location = a; q.e.rotation_quaternion = Vector(d).to_track_quat("Z", "Y"); L = Vector(d).length * on; q.e.scale = (max(.4, min(1.6, L)), max(.4, min(1.6, L)), max(.001, L))

    def act(self, t):
        S, w, F = self.S, self.w, self.F; m = self.MARK = dict(b0=w("cloth") - .15, sp=w("space") - .05, ap=w("apple") - .05, a2=w("apple", "pulls") - .75, ra=w("race") - .05, mo=w("moon") - .05, th=w("throw") - .05, ti=w("tide") - .05, ju=w("jump") - .05, en=w("end") - .05, fin=w("end2", "just") - .15); b0, sp, ap, a2, ra, mo, th, ti, ju, en, fin = m.values()
        tease = t < b0; cl = b0 <= t < sp; bn = ra <= t < mo; tree = ap <= t < a2; pull = a2 <= t < ra; moo = mo <= t < th; thr = th <= t < ti; tide = ti <= t < ju; jum = ju <= t < en; en_ = en <= t < fin; done = t >= fin; space = tease or sp <= t < ap or pull or moo or thr or tide or jum or en_
        for k in ("cloth", "iron", "small", "space", "net", "earth", "moon", "sea", "ball", "tree", "apple", "apple2", "bench", "tube", "pump", "stone", "feather", "pE", "pM", "man", "man2", "man3"): S[k].show(0)
        for q in S["ar"] + S["mark"]: q.show(0)
        if space: S["space"].show(1)
        # the cloth and its balls
        if cl or done:
            S["cloth"].pop(t, w("cloth", "cloth") - .35 if cl else fin + .03); on = w("heavy", "middle") - .25; k = (ramp(t, on + .2, on + .55) + .10 * math.sin(26 * (t - on - .5)) * math.exp(-6 * max(0, t - on - .5)) * (t > on + .5)) if cl else 0
            for s in S["k1"]: s.value = max(0, k)
            if cl and t > w("heavy", "heavy") - .3: S["iron"].pop(t, w("heavy", "heavy") - .3); S["iron"].e.location = (0, Y, CZ + .02 + .27 + lerp(1.15, 0, ramp(t, on - .35, on + .22) ** 1.5) + bend(0) * max(0, k))
            r1, r2, fa = w("cloth", "roll") - .1, w("heavy", "roll") - .1, w("heavy", "falls") + .45
            if done: S["small"].pop(t, fin + .25); S["small"].e.location = (.55 * math.sin(1.2 * (t - fin)), Y - .35, CZ + .115)
            elif t < w("heavy") - .05:
                u = max(0, min(1, (t - r1) / max(1.0, w("heavy") - .2 - r1))); S["small"].pop(t, w("cloth", "roll") - .6); x = lerp(-1.02, 1.02, u); S["small"].e.location = (x, Y - .42, CZ + .115)
                if u > .02: F["dot"] += [((-1.02 + .11 * i, Y - .42, CZ + .045), .62, (0, 0, 0)) for i in range(19) if -1.02 + .11 * i < x - .10]
            elif t > r2 - .5:
                f = lambda u: (lerp(1.08, .335, u ** 1.35), 2.75 + 7.6 * u ** 1.6); u = max(0, min(1, (t - r2) / (fa - r2))); S["small"].pop(t, r2 - .5)
                def pos(u): r, a = f(u); return Vector((r * math.cos(a), Y + r * math.sin(a), CZ + bend(r)))
                S["small"].e.location = pos(u) + Vector((0, 0, .115)); F["dot"] += [(tuple(pos(v) + Vector((0, 0, .045))), .62, (0, 0, 0)) for v in np.arange(0, u - .03, .024)]
        self.puff((0, Y - .8, 1.5), b0, 1.6, 16); self.puff((0, Y - .8, 1.5), fin, 1.6, 16)
        # the Earth, its net and the Moon
        net_ = tease or sp <= t < ap; spin = .25 * t; face = -math.radians(78) - P / 2
        if net_ or pull or moo or thr or tide or en_:
            S["earth"].show(1); E = Vector(); turn = face + (.12 * math.sin(t * .6) if thr or tide or pull else .10 * (t - sp)); S["globe"].rotation_euler = (.35 if not thr else .20, 0, turn)
            if net_:
                k = 1 if tease else ramp(t, w("space", "bends") - .35, w("space", "bends") + .6); S["net"].show(1); S["k2"][0].value = k; E.z = 1.03 - 1.5 * k; S["moon"].show(1 if k > .5 else 0); a = 1.1 * t; r = 2.25; S["moon"].e.location = Q + Vector((r * math.cos(a), r * math.sin(a), net(r) + .29))
                if k > .9: F["dot"] += [(tuple(Q + Vector((r * math.cos(a - .10 * i), r * math.sin(a - .10 * i), net(r) + .06))), 1.5 * (1 - i / 26), (0, 0, 0)) for i in range(3, 26)]
            S["earth"].e.location = Q + E
        if pull:
            on = ramp(t, a2 + .15, a2 + .6); no = ramp(t, w("apple", "heavy") - .3, w("apple", "heavy")); S["apple2"].show(1); d = .28 * ramp(t, w("apple", "heavy") - .2, w("apple", "notice") + .5) ** 2; S["apple2"].e.location = Q + Vector((0, 0, 2.35 - d)); up = ramp(t, w("apple", "pulls") - .2, w("apple", "pulls") + .3)
            self.point(S["ar"][0], Q + Vector((-.55, -.1, 2.35 - d)), (0, 0, -.85), on); self.point(S["ar"][1], Q + Vector((.55, -.45, 1.02)), (0, 0, .85), up)
        orb = lambda a, r=2.0: Vector((r * math.cos(a), -.55 * r * math.sin(a) * .5, r * math.sin(a)))
        if moo or en_:
            a = 2.1 - .85 * (t - mo) if moo else 2.6 - .8 * (t - en); S["moon"].show(1); M = Q + orb(a); S["moon"].e.location = M; S["mg"].rotation_euler.y = a; F["dot"] += [(tuple(Q + orb(a + .075 * i)), 1.5 * (1 - i / 40), (0, 0, 0)) for i in range(5, 40)]
            on = ramp(t, w("moon", "falling") - .3, w("moon", "falling") + .1) if moo else ramp(t, w("end", "moon") - .2, w("end", "moon") + .2)
            if on > .02: d = (Q - M).normalized(); self.point(S["ar"][0], M + d * .32 + Vector((0, -.2, 0)), d * .62, on)
        if tide or en_:
            k = ramp(t, w("tide", "lifts") - .4, w("tide", "lifts") + .5) if tide else ramp(t, w("end", "sea") - .25, w("end", "sea") + .2); S["sea"].show(1); S["sea"].e.scale = (1.05 + .27 * k, 1, 1.05 - .015 * k)
            if tide: S["moon"].show(1.15); S["moon"].e.location = Q + Vector((.35, 0, 2.35)); S["sea"].e.rotation_euler.y = -(P / 2 - .15); on = ramp(t, w("tide", "pulls") - .3, w("tide", "pulls") + .1); self.point(S["ar"][0], Q + Vector((.19, -.25, 1.42)), Vector((.08, 0, .54)), on)
            else: S["sea"].e.rotation_euler.y = -a
        if thr or en_: S["man2"].show(.30); S["man2"].e.location = Q + Vector((0, 0, 1.0)); S["man2"].e.rotation_euler.z = -.5
        if thr:
            t0 = [w("throw", "throw") - .02, w("throw", "faster") - .1, w("orbit", "fast") - .1]; t1 = [max(t0[0] + .7, min(w("throw", "lands"), t0[1] - .3)), max(t0[1] + .8, w("throw", "far"))]
            j = 2 if t >= t0[2] else 1 if t >= t0[1] else 0; f = S["fl"][j]; S["ball"].show(1); base = 0
            u = max(0, t - t0[j]) / (t1[j] - t0[j] if j < 2 else 2.6); pos = lambda u: f[min(len(f) - 1, int(u * (len(f) - 1)))] if j < 2 else f[int(u * (len(f) - 1)) % (len(f) - 1)]; x, z = pos(u) if t > t0[j] else (0.0, R0); S["ball"].e.location = Q + Vector((x, -.02, z)); at = lambda p: tuple(Q + Vector((p[0], .02, p[1])))
            for i in range(j if j < 2 else 2):
                g = S["fl"][i]; S["mark"][i].show(1); n = 11 if i == 0 else 20; F["dot"] += [(at(g[int(len(g) * (k + .5) / n)]), .55, (0, 0, 0)) for k in range(n)]
            if j < 2 and u >= 1: S["mark"][j].show(1)
            F["dot"] += [(at(pos(v)), .85, (0, 0, 0)) for v in np.arange(max(0, u - .92), u - .02, 1 / 40 if j == 2 else 1 / 18) if v >= 0 and v < 1.0 + 9 * (j == 2)]
        # the apple falls
        if tree:
            S["tree"].show(1); S["apple"].show(1); T0 = w("apple", "falls") - .10; u = max(0, min(1, (t - T0) / .55)); hop = .10 * math.sin(P * min(1, max(0, (t - T0 - .55) / .28))); S["apple"].e.location = (.42, -7.02, lerp(2.42, .10, u * u) + hop); S["apple"].e.rotation_euler.y = 0 if u < 1 else .9 * ramp(t, T0 + .55, T0 + .9)
            S["man"].show(1); S["man"].e.location = (1.12, -7.0, -.07); S["man"].e.rotation_euler.z = -2.45
        # stone and feather
        if bn:
            [S[k].show(1) for k in ("bench", "tube", "pump", "stone", "feather", "man")]; S["man"].e.location = (-1.62, Y + .75, 1.0); S["man"].e.rotation_euler.z = -.75; hi, fl = TZ + 2.05, TZ + .125; v = w("vac") - .1; d1, d2 = w("race", "slow") - .50, w("vac", "together") - .47; fall = lambda t0, s: max(0, min(1, (t - t0) / s)) ** 2
            if t < v: S["stone"].pop(t, w("race", "stone") - .25); S["feather"].pop(t, w("race", "feather") - .25); zs = lerp(hi, fl + .12, fall(d1, .45)); k = max(0, t - d1); T_ = max(1.8, v - d1 - .1); u = min(1, k / T_); zf, xf, tl = lerp(hi, fl + .02, u), .24 + .10 * math.sin(k * 4.2) * (0 < u < 1), .42 * math.cos(k * 4.2) * (0 < u < 1)
            else:
                back = ramp(t, v, v + .55); u = fall(d2, .47); zs = lerp(lerp(fl + .12, hi, back), fl + .12, u); zf = lerp(lerp(fl + .02, hi - .10, back), fl + .02, u); xf, tl = .24, 0
            S["stone"].e.location = (-.36, Y - .10, zs); S["feather"].e.location = (xf, Y - .10, zf); S["feather"].e.rotation_euler = (1.05, tl, .12); S["feather"].e.scale = tuple(.86 * v for v in S["feather"].e.scale)
            out = ramp(t, w("vac", "air") - .4, w("vac", "air") + .8); S["dial"].rotation_euler.y = lerp(-1.1, 1.3, out) + .03 * math.sin(t * 30) * (0 < out < 1); r = random.Random(6); show = ramp(t, w("race", "air") - 1.2, w("race", "air") - .6)
            for i in range(80):
                a, d, h, s = r.random() * TAU, .55 * math.sqrt(r.random()), r.random(), r.random(); go = ramp(out, s * .7, s * .7 + .3); p = Vector((d * math.cos(a) + .04 * math.sin(t * 2 + i), Y + .3 * abs(math.sin(a)) * d - .05, TZ + .25 + 1.95 * h + .04 * math.sin(t * 1.7 + i * 2))).lerp(Vector((.62, Y - .03, TZ + .62)), go)
                if go < .98: F["cool"].append((tuple(p), .75 * show * (1 - .4 * go), (0, 0, 0)))
        if cl or done: S["man"].show(1); S["man"].e.location = (-1.62, Y + 1.35, 1.0); S["man"].e.rotation_euler.z = -.75
        # one step and six steps
        if jum:
            S["pE"].pop(t, ju + .02); S["pM"].pop(t, w("jump", "small") - .45); one, six = w("jump", "one") - .15, w("jump", "six") - 1.15; hop = lambda a, s, h: h * 4 * max(0, (t - a) / s) * max(0, 1 - (t - a) / s) if a < t < a + s else 0
            for k, x, z, sh in (("man2", -.62, hop(one, .42, TOPS) + hop(w("jump", "one") + .45, .42, TOPS), ju + .1), ("man3", .62, hop(six, 2.4, 6 * TOPS), w("jump", "small") - .35)): S[k].pop(t, sh); S[k].e.scale = tuple(.56 * v for v in S[k].e.scale); S[k].e.location = Q + Vector((x + .08, -.05, -1.2 + z)); S[k].e.rotation_euler.z = -1.15
            up = ramp(t, six, six + .3) * (1 - ramp(t, six + 1.9, six + 2.3)); S["head3"].rotation_euler.z = .12 * math.sin(t); F["cool"] += []
        self.moods(t, (w("cloth", "straight"), w("vac", "together") + .1, w("orbit", "orbit"), w("jump", "one") - .1, w("end", "feet")), (w("heavy", "bends"), w("race", "feather")))
        if jum: [setattr(o, "rotation_euler", (0, -1.6 * up, 0)) for o in S["arms3"]]

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s = lambda x, y, z: (x, y, 300 + z); b0, sp, ap, a2, ra, mo, th, ti, ju, en, fin = (w("cloth") - .15, w("space") - .05, w("apple") - .05, w("apple", "pulls") - .75, w("race") - .05, w("moon") - .05, w("throw") - .05, w("tide") - .05, w("jump") - .05, w("end") - .05, w("end2", "just") - .15)
        return [(-1, s(1.2, -11.6, 5.4), s(0, 0, -.1), 44), (b0, s(.6, -10.8, 5.0), s(0, 0, -.1), 44), (b0 + .04, g(.6, -7.6, 3.5), g(0, 0, 1.42), 45), (w("cloth", "roll") + .3, g(.3, -6.6, 3.5), g(0, 0, 1.36), 45), (w("heavy"), g(.2, -6.3, 3.6), g(0, 0, 1.36), 45), (w("heavy", "roll"), g(0, -6.0, 4.0), g(0, 0, 1.22), 45), (sp, g(-.2, -5.4, 4.2), g(0, 0, 1.18), 45),
                (sp + .04, s(-.6, -12.6, 4.4), s(0, 0, .15), 44), (ap, s(.8, -11.2, 5.4), s(0, 0, -.1), 44), (ap + .04, (1.0, -14.6, 1.9), (.12, -6.6, 1.95), 45), (w("apple", "falls") - .1, (.9, -13.8, 1.7), (.25, -6.8, 1.75), 45), (a2, (.8, -12.6, 1.3), (.45, -7.0, 1.35), 45), (a2 + .04, s(.5, -8.4, 1.6), s(0, 0, 1.05), 45), (ra, s(.3, -7.6, 1.5), s(0, 0, 1.0), 45),
                (ra + .04, g(1.2, -7.4, 2.9), g(.05, 0, 2.35), 45), (w("vac"), g(.8, -6.6, 2.7), g(.05, 0, 2.36), 45), (w("vac", "drop") - .2, g(.7, -6.4, 2.6), g(.05, 0, 2.32), 45), (mo, g(.5, -5.9, 2.4), g(0, 0, 2.28), 45), (mo + .04, s(.4, -11.6, 1.4), s(0, 0, .1), 44), (th, s(.1, -10.8, 1.2), s(0, 0, .1), 44),
                (th + .04, s(.6, -7.2, 2.2), s(.12, 0, .55), 45), (w("throw", "faster"), s(.5, -7.4, 1.9), s(.12, 0, .35), 45), (w("orbit", "fast"), s(.3, -8.0, 1.6), s(.0, 0, .12), 45), (ti, s(0, -8.4, 1.5), s(0, 0, .10), 45), (ti + .04, s(.4, -9.6, 1.4), s(.05, 0, .75), 45), (ju, s(.1, -9.0, 1.3), s(.05, 0, .75), 45),
                (ju + .04, s(.5, -7.6, .8), s(-.03, 0, -.35), 44), (w("jump", "six") - 1.2, s(.3, -7.2, .6), s(-.02, 0, -.12), 44), (en, s(.2, -7.0, .7), s(-.02, 0, -.08), 44), (en + .04, s(.5, -11.4, 1.6), s(0, 0, .1), 44), (fin, s(.2, -10.8, 1.4), s(0, 0, .1), 44), (fin + .04, g(.4, -7.0, 3.4), g(0, 0, 1.40), 45), (self.end + 2, g(0, -5.8, 3.6), g(0, 0, 1.34), 45)]
