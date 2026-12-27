"""The washing machine: a steel drum with holes, the tub around it, soap close up, the motor and belt, the fast spin, springs and a heavy block."""
from kit import *

Y, Z = -7.5, 1.42; R, RT = .60, .77                # the drum's middle over the ground; drum and tub radius
A = np.array(np.arange(12) * TAU / 12)


def panel(w, h, r, d, cz=0, n=48):
    """A flat front, w wide and h high, with a round hole."""
    b = bmesh.new(); rows = []
    for y in (-d / 2, d / 2):
        for s in range(2):
            row = []
            for i in range(n):
                a = TAU * i / n; c, q = math.cos(a), math.sin(a)
                if s: k = min((w / 2) / max(1e-6, abs(c)), ((h / 2 - cz) if q > 0 else (h / 2 + cz)) / max(1e-6, abs(q))); row.append(b.verts.new((k * c, y, cz + k * q)))
                else: row.append(b.verts.new((r * c, y, cz + r * q)))
            rows.append(row)
    for u, v in ((0, 1), (2, 3), (0, 2), (1, 3)):
        for i in range(n): j = (i + 1) % n; b.faces.new((rows[u][i], rows[u][j], rows[v][j], rows[v][i]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return b


def segment(r, h, y0, y1, n=28):
    """Water h deep in a lying round tub."""
    b = bmesh.new(); g = math.acos(max(-1, min(1, 1 - h / r))); f = [[b.verts.new((r * math.sin(a), y, -r * math.cos(a))) for a in np.linspace(-g, g, n)] for y in (y0, y1)]; b.faces.new(f[0]); b.faces.new(f[1])
    for i in range(n): j = (i + 1) % n; b.faces.new((f[0][i], f[0][j], f[1][j], f[1][i]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return b


def crumple(r, seed):
    b = ball(r, sq=(1.25, .8, .85), sub=5); q = random.Random(seed); v = [(Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized() * q.uniform(2.2, 5.5) / r, q.random() * TAU) for _ in range(6)]
    for p in b.verts: p.co *= 1 + .075 * sum(math.sin(p.co.dot(d) + f) for d, f in v)
    return b


def spring(n=6, r=.055, wire=.014):
    pts = [Vector((r * math.cos(TAU * n * i / 60), r * math.sin(TAU * n * i / 60), i / 60)) for i in range(61)]; return tube(pts, wire, 6)


class Movie(Film):
    USE = ("puff", "cool", "wind", "steam", "dot", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, wood, blue = (c[k] for k in "iron dark steel light brass white wood blue".split()); M = S["M"] = empty("machine", None, (0, Y, 0)); T = S["T"] = empty("tubs", M, (0, 0, Z)); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        shell, trim, hole = mat("#eef1f0"), mat("#9fb0b8", "metal"), mat("#20242b"); wat = S["wat"] = mat(["#2a8fd0", "#3aa6e4", "#57bdf2"], glow=.9); dirty = mat(["#7a6038", "#8f7446", "#a58a58"], glow=.75)
        q = P_("floor"); [q.add(box(2.7, .36, .12, .012), [wood, c["wood3"], c["wood2"]][i % 3], at=(0, Y - .80 + .38 * i, .06)) for i in range(5)]
        # the drum: rim, wall with holes, back with holes, three fins
        q = P_("drum", par=T); D = S["D"] = empty("D", q.e); add = lambda bm, m, sm=False, **k: q.add(bm, m, parent=D, smooth=sm, **k)
        add(ringm(R, R - .025, .78, "y", 64), steel); add(ringm(R + .015, R - .05, .05, "y", 64, at=(0, -.40, 0)), light); add(cyl(R - .01, .03, "y", 64, at=(0, .38, 0)), steel); add(cyl(.13, .06, "y", 32, at=(0, .35, 0)), light)
        b = bmesh.new()
        for r, n in ((.22, 8), (.32, 12), (.42, 16), (.52, 20)): [cyl(.021, .012, "y", 10, at=(r * math.cos(a), .362, r * math.sin(a)), bm=b) for a in np.arange(n) * TAU / n]
        for y in np.linspace(-.30, .30, 6):
            for a in np.arange(26) * TAU / 26 + (y * 3): p = Vector((math.cos(a), 0, math.sin(a))); [rod(tuple(p * (R - .031) + Vector((0, y, 0))), tuple(p * (R + .006) + Vector((0, y, 0))), .020, 8, bm=b)]
        add(b, hole)
        for a in np.arange(3) * TAU / 3 + .5: add(box(.15, .66, .10, .03), blue, at=((R - .09) * math.cos(a), 0, (R - .09) * math.sin(a)), rot=(0, -a, 0))
        # the tub: back, ring cut open at the front
        q = P_("tub", par=T); gray = mat("#6f8792"); q.add(ringm(RT + .035, RT, .92, "y", 64, at=(0, .04, 0)), gray); q.add(cyl(RT + .03, .04, "y", 64, at=(0, .48, 0)), gray); q.add(ringm(RT + .06, RT - .005, .06, "y", 64, at=(0, -.42, 0)), trim); [q.add(ringm(RT + .055, RT + .02, .03, "y", 64, at=(0, y, 0)), gray) for y in (-.1, .2)]
        self.N = 22; S["lev"] = [[], []]
        for j, m in enumerate((wat, dirty)):
            for i in range(self.N): S["lev"][j].append(obj("w", segment(RT - .004, .03 + .47 * i / (self.N - 1), .03, .33), m, T, idx=0))
        q = P_("cradle"); [q.add(box(.14, 1.0, .46, .015), c["wood2"], at=(x, Y + .04, .34)) for x in (-.42, .42)]; q.add(box(1.3, .9, .08, .012), wood, at=(0, Y + .04, .16))
        # clothes
        S["cl"] = []; cols = ("#e2574c", "#f0b63a", "#4f9bd8", "#69b56a", "#f3ead6", "#b06ac0")
        for i, k in enumerate(cols):
            q = Part(T); S["cl"].append(q); q.add(crumple(.19, i + 3), mat(k), smooth=True); rr = random.Random(i); q.dirt = [q.add(ball(.045, sq=(1, .5, 1), sub=2), mat("#5b3b20"), at=(rr.uniform(-.13, .13), -.135, rr.uniform(-.08, .08)), smooth=True) for _ in range(3)]
        def shirt(q, m): q.add(box(.46, .05, .62, .02), m); [q.add(box(.24, .05, .20, .02), m, at=(s * .30, 0, .20), rot=(0, s * .5, 0)) for s in (-1, 1)]; q.add(ringm(.10, .075, .056, "y", 24, at=(0, 0, .30), a0=P, a1=TAU), white)
        q = P_("shirt"); shirt(q, mat("#4f9bd8")); rr = random.Random(2); [q.add(ball(rr.uniform(.035, .065), sq=(1, .4, 1), sub=2), mat("#5b3b20"), at=(rr.uniform(-.18, .18), -.03, rr.uniform(-.25, .2)), smooth=True) for _ in range(8)]
        # water in, water out, soap
        q = P_("tap", (0, Y, 0)); q.add(tube([Vector(p) for p in ((-1.45, .10, 2.62), (-.62, .10, 2.62), (-.50, .10, 2.56), (-.46, .10, 2.44), (-.46, .10, 2.02))], .05, 14), c["copper"], smooth=True); q.add(cyl(.075, .10, "x", 20, at=(-1.0, .10, 2.62)), brass); q.add(cyl(.02, .16, "z", 10, at=(-1.0, .10, 2.73)), brass); q.add(box(.26, .05, .04, .01, at=(-1.0, .10, 2.81)), c["red"])
        q = P_("pump", (.80, Y - .10, .36)); q.add(cyl(.17, .20, "y", 32), dark); q.add(ringm(.185, .15, .05, "y", 32, at=(0, -.10, 0)), steel); S["imp"] = empty("imp", q.e, (0, -.12, 0)); [q.add(box(.26, .03, .04, .005), c["orange"], rot=(0, a, 0), parent=S["imp"]) for a in (0, P / 3, 2 * P / 3)]; q.add(tube([Vector(p) for p in ((-.78, .1, .30), (-.60, .1, .10), (-.17, 0, 0))], .05, 12), trim, smooth=True); q.add(tube([Vector(p) for p in ((.12, 0, .08), (.36, 0, .16), (.62, 0, .02), (.78, 0, -.18))], .05, 12), trim, smooth=True)
        q = P_("gel"); bottle(q, mat("#dff4ff", glow=.9), mat("#8a5cf0", glow=.95), c["orange"], 1.0)
        # soap close up: cloth, a ball of dirt, soap with a yellow tail (likes oil) and a blue head (likes water)
        q = P_("cloth", (0, Y - 2.0, 1.0)); b1, b2 = mat("#4f9bd8"), mat("#3f86c2"); [q.add(rod((-1.25, y, .035 * ((i + j) % 2)), (1.25, y, .035 * ((i + j) % 2)), .055, 10), [b1, b2][i % 2], smooth=True) for j in (0,) for i, y in enumerate(np.arange(-.42, .43, .12))]; [q.add(rod((x, -.45, .03), (x, .45, .03), .05, 10), b2, smooth=True) for x in np.arange(-1.2, 1.25, .16)]
        q = P_("dirt", (0, Y - 2.0, 1.34)); q.add(crumple(.27, 9), mat("#5b3b20"), smooth=True); S["pin"] = []; tail, head, skin2 = mat("#ffd24a"), mat("#3aa6e4"), None
        for i in range(18):
            z = 1 - 2 * (i + .5) / 18; a = i * 2.399963; d = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))
            if d.z < -.12: continue
            e = Part(None); e.d = d; e.add(rod((0, 0, 0), (0, 0, .24), .022, 8), tail, smooth=True); e.add(ball(.062, (0, 0, .28), sub=2), head, smooth=True); e.e.rotation_mode = "QUATERNION"; e.e.rotation_quaternion = d.to_track_quat("Z", "Y"); S["pin"].append(e)
        # motor, belt and wheel behind the tub
        q = P_("shaft", par=T); q.add(cyl(.05, .40, "y", 20, at=(0, .66, 0)), light); S["PW"] = empty("pw", q.e, (0, .80, 0)); q.add(ringm(.52, .44, .10, "y", 48), iron, parent=S["PW"]); q.add(cyl(.12, .12, "y", 24), iron, parent=S["PW"]); [q.add(box(.07, .05, .92, .01), steel, rot=(0, a, 0), parent=S["PW"]) for a in (0, P / 3, 2 * P / 3)]
        q = P_("motor", (0, 0, -1.02), T); q.add(cyl(.17, .46, "y", 32, at=(0, .40, 0)), c["orange"]); [q.add(ringm(.185, .16, .03, "y", 32, at=(0, y, 0)), dark) for y in (.24, .34, .44, .54)]; q.add(box(.40, .34, .05, .01, at=(0, .40, -.18)), iron); q.add(cyl(.09, .11, "y", 24, at=(0, .80, 0)), light); q.add(cyl(.03, .30, "y", 12, at=(0, .70, 0)), light)
        q = P_("belt", par=T); s = math.asin((.535 - .10) / 1.02); cs, sn = math.cos(s), math.sin(s); [q.add(rod((x * .535 * cs, .80, -.535 * sn * -1 * -1), (x * .10 * cs, .80, -1.02 - .10 * sn), .028, 8), dark, smooth=True) for x in (-1, 1)]; q.add(ringm(.56, .52, .07, "y", 48, at=(0, .80, 0), a0=-s, a1=P + s), dark); q.add(ringm(.115, .09, .07, "y", 24, at=(0, .80, -1.02), a0=P - s, a1=TAU + s), dark)
        # clothes beaten on a stone
        q = P_("stone", (1.45, Y - 1.55, 0)); b = ball(.5, sq=(1.15, .8, .62), sub=4); rr = [(Vector((random.Random(i).gauss(0, 1), random.Random(i + 9).gauss(0, 1), random.Random(i + 5).gauss(0, 1))) * 3, i) for i in range(5)]
        for v in b.verts: v.co *= 1 + .03 * sum(math.sin(v.co.dot(d) + f) for d, f in rr); v.co.z = min(v.co.z, .24)
        q.add(b, mat(["#6f6a68", "#8b8581", "#a39c96"], "ground", 3), at=(0, 0, .18)); q = P_("slap", (.52, Y - 1.55, .72)); S["sl"] = empty("sl", q.e); b = bmesh.new(); n = 14
        rows = [[b.verts.new((.10 + 1.02 * i / n, s * (.05 + .17 * min(1, i / 5)), .035 * math.sin(i * 1.1 + s))) for s in (-1, -.33, .33, 1)] for i in range(n + 1)]; [b.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1])) for i in range(n) for j in range(3)]; bmesh.ops.solidify(b, geom=b.faces[:], thickness=.06); q.add(b, mat("#e2574c"), parent=S["sl"], smooth=True)
        q.add(rod((-.42, 0, -.02), (.0, 0, 0), .085, 16), c["navy"], smooth=True, parent=S["sl"]); q.add(ball(.10, (.06, 0, 0), sub=3), mat("#8a5636"), smooth=True, parent=S["sl"])
        # a wet umbrella
        q = P_("umb", (0, Y - 2.0, 1.55)); U = S["U"] = empty("U", q.e); cc = [mat(k) for k in ("#e2574c", "#f3ead6")]
        for i in range(8): q.add(lathe([(.02, .34), (.28, .29), (.52, .17), (.70, 0), (.68, 0), (.50, .15), (.27, .265), (.02, .315), (.02, .34)], "z", 4, a0=TAU * i / 8, a1=TAU * (i + 1) / 8), cc[i % 2], parent=U)
        q.add(cyl(.02, 1.15, "z", 12, at=(0, 0, -.16)), dark, parent=U); q.add(ball(.035, (0, 0, .42), sub=2), brass, parent=U); q.add(cyl(.04, .26, "z", 14, at=(0, 0, -.80)), c["wood2"], parent=U)
        # the frame, springs, heavy block, front with door
        q = P_("frame", par=M); [q.add(box(.05, 1.24, 2.28, .015), shell, at=(x, .14, 1.27)) for x in (-.97, .97)]; q.add(box(1.99, 1.24, .06, .015), shell, at=(0, .14, 2.41)); q.add(box(1.90, .04, 2.2, .01), trim, at=(0, .74, 1.27)); q.add(box(1.94, 1.2, .05, .01), dark, at=(0, .14, .15))
        S["spr"] = []
        for x in (-.52, .52): q = P_("sp%d" % (x > 0)); o = q.add(spring(), mat("#ffd24a", "metal"), smooth=True); S["spr"].append((q, x)); T_ = P_("eye%d" % (x > 0), par=T); T_.add(box(.10, .16, .16, .015, at=(x, -.10, .60)), iron)
        S["dam"] = [P_("dam%d" % i) for i in (0, 1)]; [q.add(cyl(.045, .55, "z", 16, at=(0, 0, .28)), iron) for q in S["dam"]]; [q.add(cyl(.02, .9, "z", 10, at=(0, 0, .45)), light) for q in S["dam"]]
        q = P_("block", par=T); q.add(ringm(.98, .81, .34, "y", 40, at=(0, -.05, 0), a0=P * 1.28, a1=P * 1.72), mat(["#77736e", "#8f8a84", "#a29c95"], "ground", 5))
        q = P_("front", par=M); q.add(panel(1.99, 2.28, .57, .05, Z - 1.27), shell, at=(0, -.50, 1.27)); q.add(box(1.86, .03, .24, .02), trim, at=(0, -.535, 2.27)); q.add(box(.50, .05, .15, .015), shell, at=(-.62, -.55, 2.27)); q.add(cyl(.085, .08, "y", 28), light, at=(.0, -.58, 2.27)); q.add(box(.02, .09, .10, 0), c["orange"], at=(.0, -.59, 2.30)); q.add(box(.34, .02, .13, .005), dark, at=(.40, -.555, 2.27)); q.add(box(.24, .012, .05, 0), mat("#3ce06a", glow=1.2), at=(.40, -.57, 2.27)); S["btn"] = q.add(cyl(.05, .06, "y", 20), c["red"], at=(.75, -.57, 2.27)); q.add(box(1.86, .03, .16, .01), trim, at=(0, -.53, .24))
        q = P_("door", (-.62, -.56, Z), M); q.add(ringm(.62, .50, .09, "y", 64, at=(.62, 0, 0)), light); q.add(ringm(.52, .47, .07, "y", 64, at=(.62, -.02, 0)), dark); q.add(box(.10, .09, .22, .03, at=(1.17, -.06, 0)), dark); q.add(box(.12, .08, .26, .02, at=(.02, 0, 0)), trim)
        self.mechanic((-1.62, Y + .75, 1.0))

    def motion(self):
        w, q = self.w, self.q; m, r0, r1 = w("turn", "motor") + .3, w("rinse") - .1, w("rinse", "round") - .1; f, s1 = w("spin", "fast") - .1, w("end") - .1; b = w("end", "button") + .1
        self.V = 2.4 * q(m, m + .8) * (1 - q(r0, r0 + .5)) + 2.6 * q(r1, r1 + .5) * (1 - q(w("spin") - .1, w("spin") + .5)) + 15 * q(f, f + 2.0) * (1 - q(s1 - .9, s1)) + 2.4 * q(b, b + .8); self.TH = self.turned(self.V);
        o, cl = w("rinse", "out") - .5, w("rinse", "clean") - .1; ad = w("tub", "add") - .1; dr = w("spin", "wet") - .6
        self.LV = q(ad, ad + 1.5) - q(o, o + 1.4) + .9 * q(cl, cl + 1.3) - .9 * q(dr, dr + 1.0) + .8 * q(b, b + 1.2); self.FAST = q(f + .3, f + 1.9) * (1 - q(s1 - .8, s1)); self.o, self.cl, self.f, self.ad, self.dr = o, cl, f, ad, dr

    def garment(self, i, t, th, fast, going):
        """Where cloth i is (x, z): in a heap, tumbling, or pressed to the wall."""
        heap = [(-.24, -.30), (.02, -.37), (.27, -.29), (-.12, -.13), (.15, -.12), (.02, .02)][i]; u = (th / TAU * .92 + i / 6) % 1; r = .40; up = lambda k: (r * math.cos(-P / 2 - k * 2.35), r * math.sin(-P / 2 - k * 2.35))
        if u < .62: p = up(u / .62)
        else: k = (u - .62) / .38; a, b = up(1), up(0); p = (lerp(a[0], b[0], k) + .22 * math.sin(P * k), lerp(a[1], b[1], k * k) + .10 * math.sin(P * k))
        a = TAU * i / 6 - th; q = (.445 * math.cos(a), .445 * math.sin(a)); p = tuple(lerp(x, y, going) for x, y in zip(heap, p)); return tuple(lerp(x, y, fast) for x, y in zip(p, q)), a

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, tub, soap, turn, umb, sh, end, fin = w("drum") - .15, w("tub") - .1, w("soap") - .05, w("turn") - .05, w("umb") - .05, w("shake") - .05, w("end") - .1, w("end2", "just") - .15; tease = t < b0; done = t >= fin; micro = soap <= t < turn; stone = w("turn", "stone") - .75; beat = stone <= t < w("rinse") - .05; ub = umb <= t < sh; off = done
        self.puff((0, Y - .9, 1.4), b0, 1.9, 18); self.puff((0, Y - .9, 1.4), fin, 1.9, 18)
        th = 2.4 * t if tease else 0 if done else self.at(self.TH, t); fast = 0 if tease or done else self.at(self.FAST, t); v = 2.4 if tease else 0 if done else self.at(self.V, t); lv = .8 if tease else 0 if done else self.at(self.LV, t); hang = w("shake", "springs") - .3
        S["floor"].show(1); pop = lambda k, on, till=1e9: S[k].show(0) if off or t >= till else S[k].show(1) if tease else S[k].pop(t, on)
        drum_on = w("drum", "drum") - .3; S["drum"].pop(t, fin + .05) if done else pop("drum", drum_on); pop("tub", w("tub", "bigger") - .25); pop("cradle", drum_on - .05, hang)
        if tease: S["cradle"].show(0)
        if done: S["cradle"].pop(t, fin + .02)
        pop("shaft", w("turn", "motor") - .35); pop("motor", w("turn", "motor") - .3); pop("belt", w("turn", "belt") - .3); pop("tap", w("tub", "add") - .4, w("shake") - .1); pop("pump", w("rinse", "out") - .8, w("shake") - .1)
        if tease: S["tap"].show(0); S["pump"].show(0)
        for k in ("frame", "sp0", "sp1", "eye0", "eye1", "dam0", "dam1"): pop(k, hang + (.25 if k[0] in "se" else .4 if k[0] == "d" else 0))
        pop("block", w("shake", "heavy") - .2); pop("front", end + .1); pop("door", end + .1)
        # shaking: wild before the springs, a small wobble after them
        j = w("shake", "shakes") - .4; wild = ramp(t, j, j + .3) * (1 - ramp(t, hang - .1, hang + .1)) if not done else 0; wob = fast * (.35 if t < hang else .9 * (1 - .8 * ramp(t, w("shake", "heavy"), w("shake", "calm"))))
        S["M"].location = (0, Y, 0); S["T"].location = (.075 * wild * math.sin(t * 41) + .014 * wob * math.sin(t * 33), .03 * wild * math.sin(t * 37), Z + .055 * wild * abs(math.sin(t * 36)) + .012 * wob * math.cos(t * 33)); S["T"].rotation_euler.y = .07 * wild * math.sin(t * 29); S["cradle"].e.location.x = .05 * wild * math.sin(t * 41)
        S["D"].rotation_euler.y = th; S["PW"].rotation_euler.y = th; tp = S["T"].location
        for q, x in S["spr"]: q.e.location = (x, Y - .10, 0); lo, hi = tp.z + .66, 2.38; q.e.location.z = lo; S["k"] = q.e.scale; q.e.scale = (q.e.scale.x, q.e.scale.y, q.e.scale.z * (hi - lo))
        for q, x in zip(S["dam"], (-.55, .55)): q.e.location = (x * 1.25, Y - .25, .18); q.e.rotation_euler.y = -.32 * (1 if x > 0 else -1)
        # water in the tub
        n = int(round(lv * (self.N - 1))); murk = 0 if tease or done else self.ad + 2 < t and turn + 1 < t < self.cl
        for j_, L in enumerate(S["lev"]):
            for i, o in enumerate(L): o.hide_render = not (lv > .03 and i == n and j_ == int(murk))
        top = Z - RT + .03 + .47 * lv
        if self.ad + .1 < t < self.ad + 1.6 or self.cl < t < self.cl + 1.4: F["cool"] += along([(-.46, Y + .10, 2.02), (-.46, Y + .05, 1.6), (-.44, Y, top)], 26, t, 2.6, 1.3)
        if self.o < t < self.o + 1.7: F["dot"] += []; self.mud = 1; F["cool"] += along([(.80 - .78, Y - .08, .66), (.20, Y - .10, .46), (.62, Y - .16, .36)], 8, t, 1.6, 1.0); F["cool"] += along([(1.58, Y - .12, .18), (1.75, Y - .3, .10), (2.2, Y - .7, .13)], 22, t, 1.8, 1.4)
        S["imp"].rotation_euler.y = t * 16 if self.o < t < self.o + 1.9 else 0
        if lv > .2 and (tease or t > w("tub", "soap") + .3) and not (self.o + .5 < t < w("end", "button")): r = random.Random(4); hw = math.sqrt(max(.01, RT ** 2 - (RT - .03 - .47 * lv) ** 2)) - .08; F["steam"] += [((hw * (2 * r.random() - 1), Y - .02 + .02 * r.random(), top + .02 + .03 * math.sin(t * 3 + i)), r.uniform(.35, .8), (0, 0, i)) for i in range(16)]
        # clothes
        inn = w("drum", "clothes") - .35; going = 1 if tease else ramp(t, w("turn", "motor") + .3, w("turn", "motor") + 1.2) * (1 - ramp(t, w("rinse") - .1, w("rinse") + .5)) if t < w("rinse", "round") - .1 else ramp(t, w("rinse", "round") - .1, w("rinse", "round") + .5) if t < end else ramp(t, w("end", "button"), w("end", "button") + .8); dirt = 0 if tease or t > self.cl else 1 - .4 * ramp(t, w("turn", "drop"), w("turn", "stone")) - .6 * ramp(t, self.o, self.o + 1)
        for i, q in enumerate(S["cl"]):
            if done or (not tease and t < inn + .13 * i): q.show(0); continue
            (x, z), a = self.garment(i, t, th, fast, going); k = 0 if tease else 1 - ramp(t, inn + .13 * i, inn + .13 * i + .45); q.e.location = (lerp(x, .1 * (i - 2.5), k), -.16 - .06 * (i % 3) - 1.0 * math.sin(P * k) * .5, z + 1.35 * k * (2 - k)); q.show(1); q.e.rotation_euler = (0, lerp(th * .8 * going + i, -a + P / 2, fast), 0); q.e.scale = (lerp(1, 1.25, fast), 1, lerp(1, .55, fast)); [setattr(o, "scale", (dirt,) * 3) or setattr(o, "hide_render", dirt < .02) for o in q.dirt]
        if (tease or going > .9) and fast < .1 and lv > .3 and not micro: r = random.Random(int(t * 2.2)); u = (t * 2.2) % 1; F["cool"] += [((-.05 + (r.random() - .5) * .9 * u, Y - .34, top + .5 * r.random() * math.sin(P * u)), r.uniform(.7, 1.3) * math.sin(P * u) ** .5, (0, 0, 0)) for _ in range(14)]
        sp = w("turn", "splash") - .05; u = (t - sp) / .7
        if 0 < u < 1: r = random.Random(1); F["cool"] += [(((r.random() - .5) * 2.0 * u, Y - .4 - 1.2 * u * r.random(), top + 1.7 * r.random() * u - 1.2 * u * u + .1), 1.6 * (1 - u) ** .4, (0, 0, 0)) for _ in range(46)]
        # the first shirt, and the soap bottle
        self.between(S["shirt"], t, (w("drum", "dirty") - .5, inn + .1)); S["shirt"].e.location = (1.02, Y - .75, 1.95); S["shirt"].e.rotation_euler = (0, .08 * math.sin(t * 4), -.15)
        g = w("tub", "soap") - .35; self.between(S["gel"], t, (g, soap)); S["gel"].e.location = (.98, Y - .55, 2.35); S["gel"].e.rotation_euler.y = -2.1 * ramp(t, g + .15, g + .5); 
        if g + .5 < t < soap: F["dot"] += along([(.45, Y - .5, 2.1), (.34, Y - .35, 1.7), (.30, Y - .2, top)], 9, t, 1.8, 1.3)
        # soap close up
        for k in ("cloth", "dirt"): S[k].pop(t, soap + .02) if micro else S[k].show(0)
        oil, wa, of, fl = w("soap", "oil") - .35, w("soap", "water") - .3, w("soap", "off") - .1, w("soap", "floats") - .1; lift = Vector((.10 * ramp(t, fl, turn), 0, .20 * ramp(t, of, of + .5) + .75 * ramp(t, fl, turn + .4))) if micro else Vector(); c0 = Vector((0, Y - 2.0, 1.34)) + lift; S["dirt"].e.location = c0; S["dirt"].e.rotation_euler.y = .5 * lift.z; rr = random.Random(7)
        for i, q in enumerate(S["pin"]):
            if not micro: q.show(0); continue
            k = ramp(t, oil + .04 * i, oil + .04 * i + .5); far = c0 + q.d * .95 + Vector((.3 * math.sin(i * 3.1), 0, .12 * math.sin(t * 2 + i))); q.show(ramp(t, soap + .2 + .02 * i, soap + .5 + .02 * i)); q.e.location = far.lerp(c0 + q.d * .235, k)
            if t > wa + .03 * i: a = TAU * i / len(S["pin"]); F["cool"] += [(tuple(c0 + q.d * (.62 + .02 * math.sin(t * 5 + i)) + Vector((.07 * math.cos(b_ + t * 2), 0, .07 * math.sin(b_ + t * 2)))), 1.35 * ramp(t, wa + .03 * i, wa + .03 * i + .3), (0, 0, 0)) for b_ in (0, 2.1, 4.2)]
        # clothes on a stone
        S["stone"].show(1) if beat else S["stone"].show(0); S["slap"].show(1 if beat else 0); hit = w("turn", "stone") - .05; ph = ((t - hit) / .75) % 1; S["sl"].rotation_euler.y = -1.75 * math.sin(P * min(1, ph / .82)) ** 1.0 if ph < .82 else 0
        if beat: self.puff((1.2, Y - 1.6, .7), stone, .8, 9)
        if beat and ph < .5 and t > hit: r = random.Random(int((t - hit) / .75) + 20); u = ph / .5; F["cool"] += [((1.35 + (r.random() - .5) * 1.7 * u, Y - 1.75 - .5 * u * r.random(), .52 + 1.1 * r.random() * u - .8 * u * u), 1.5 * (1 - u) ** .5, (0, 0, 0)) for _ in range(34)]
        # water thrown out by the fast drum, and by the umbrella
        if fast > .5 and self.f < t < w("shake", "shakes") + 1 and not ub:
            fr = max(ramp(t, w("spin", "flies") - .5, w("spin", "flies")), .35); F["cool"] += [((r0 * math.cos(a), Y - .30, Z + r0 * math.sin(a)), 1.25 * math.sin(P * min(1, .15 + u)) , (0, 0, 0)) for i in range(int(90 * fr)) for u in [(t * 3.1 + i * .618) % 1] for r0 in [R - .02 + (RT - R) * u] for a in [i * 2.4 - th * .15 - 1.0 * u]]
            if t < umb: F["cool"] += along([(.15, Y - .42, .70), (.30, Y - .46, .55), (.62, Y - .30, .36)], 8, t, 1.6, 1.1)
        S["umb"].pop(t, umb + .02) if ub else S["umb"].show(0); us = w("umb", "spin") - .2; S["umb"].e.rotation_euler = (.75, .12, 0); S["U"].rotation_euler.z = 9 * max(0, t - us) if ub else 0
        if ub and t > us + .15:
            Q = S["umb"].e.rotation_euler.to_matrix(); F["cool"] += [(tuple(Vector((0, Y - 2.0, 1.55)) + Q @ Vector(((.70 + 1.05 * u) * math.cos(a), (.70 + 1.05 * u) * math.sin(a), 0)) - Vector((0, 0, .5 * u * u))), 1.5 * (1 - u) ** .5, (0, 0, 0)) for i in range(110) for u in [(t * 1.5 + i * .618) % 1] for a in [i * 2.4 + 9 * (t - us) * .25 - .5 * u]]
        # the door closes, the button is pressed
        d = w("end", "door") - .1; S["door"].e.rotation_euler.z = 0 if tease else -1.9 * (1 - ramp(t, d, d + .45)); S["btn"].location.y = -.57 + .03 * (ramp(t, w("end", "button") - .05, w("end", "button") + .05) * (1 - ramp(t, w("end", "button") + .15, w("end", "button") + .3)))
        S["man"].show(1); self.moods(t, (.3, w("turn", "splash"), w("shake", "calm"), w("end", "relax")), (w("spin", "wet") - .3, w("shake", "shakes")))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, soap, turn, umb, sh, end, fin = w("drum") - .15, w("soap") - .05, w("turn") - .05, w("umb") - .05, w("shake") - .05, w("end") - .1, w("end2", "just") - .15; st = w("turn", "stone") - .75; belt = w("turn", "motor") - .45; fins = w("turn", "fins") - .25
        return [(-1, g(1.5, -8.3, 2.5), g(-.10, 0, 1.55), 44), (b0, g(1.3, -7.9, 2.4), g(-.10, 0, 1.55), 44), (b0 + .04, g(1.2, -6.4, 2.1), g(.08, 0, 1.62), 45), (w("drum", "holes"), g(.8, -5.0, 1.9), g(.05, 0, 1.52), 46), (w("drum", "dirty") - .3, g(.7, -6.6, 2.2), g(.18, 0, 1.72), 45), (w("tub"), g(.8, -6.6, 2.2), g(.10, 0, 1.70), 45), (w("tub", "add"), g(.7, -7.2, 2.3), g(-.12, 0, 1.75), 45), (soap, g(.6, -6.4, 2.1), g(.05, 0, 1.70), 45),
                (soap + .04, g(.4, -7.2, 2.2), g(0, -2.0, 1.58), 47), (w("soap", "oil") + .3, g(.3, -6.3, 2.0), g(0, -2.0, 1.52), 48), (w("soap", "off"), g(-.2, -6.3, 2.0), g(0, -2.0, 1.56), 48), (turn, g(-.3, -6.9, 2.0), g(.02, -2.0, 1.78), 48),
                (turn + .04, g(4.0, -4.2, 2.5), g(0, .15, 1.30), 43), (belt + .1, g(5.6, -1.4, 2.2), g(0, .35, 1.10), 43), (fins - .05, g(5.8, -1.0, 2.1), g(0, .35, 1.10), 43), (fins, g(.8, -5.6, 1.9), g(0, 0, 1.52), 46), (st, g(.5, -5.0, 1.8), g(0, 0, 1.50), 46), (st + .04, g(1.6, -6.8, 1.6), g(1.05, -1.5, .92), 46), (w("rinse") - .06, g(1.5, -6.5, 1.6), g(1.05, -1.5, .92), 46),
                (w("rinse") - .02, g(1.2, -7.0, 2.0), g(.18, 0, 1.40), 45), (w("rinse", "clean") - .1, g(.9, -7.0, 2.2), g(.0, 0, 1.62), 45), (w("spin"), g(.6, -6.2, 2.0), g(0, 0, 1.55), 45), (w("spin", "wall") - .2, g(.4, -4.7, 1.7), g(0, 0, 1.50), 46), (umb, g(.3, -4.6, 1.7), g(0, 0, 1.50), 46), (umb + .04, g(.4, -7.0, 2.0), g(0, -2.0, 1.60), 45), (sh, g(.2, -6.6, 1.9), g(0, -2.0, 1.60), 45),
                (sh + .04, g(1.0, -7.0, 2.1), g(0, 0, 1.55), 45), (w("shake", "springs"), g(1.0, -7.2, 2.2), g(0, 0, 1.60), 45), (w("shake", "springs") + .9, g(.8, -6.0, 2.3), g(0, 0, 1.72), 45), (w("shake", "heavy") + .2, g(.6, -5.8, 1.7), g(0, 0, 1.38), 45), (end, g(.9, -7.0, 2.0), g(0, 0, 1.52), 45), (w("end", "button"), g(1.3, -7.4, 2.3), g(-.05, 0, 1.58), 45), (fin, g(1.4, -7.9, 2.4), g(-.10, 0, 1.55), 44), (fin + .04, g(1.2, -6.4, 2.1), g(.05, 0, 1.55), 45), (self.end + 2, g(.8, -5.2, 1.9), g(.05, 0, 1.5), 45)]
