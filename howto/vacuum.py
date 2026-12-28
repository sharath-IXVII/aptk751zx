"""The vacuum cleaner, told as a story: Raju sweeps, the dust flies up, grandmother sneezes; the fan in the tube, the bag, the narrow mouth; the same room again; the face mask."""
from cast import *

Y = -7.5; Z = 2.0; FL = .34                       # the tube over the bench; the floor of the room
SEAT = Vector((1.02, Y + .80, FL + .50)); ST = -2.05   # the armchair and how it is turned
R0 = .34; X0, X1 = -.55, .55                      # the tube
A0, A1, AY = -1.42, 1.38, Y - .55                 # the dusty part of the floor


def flow(knots, n, t, lanes, seed=0, r=1.0):
    """Dots that run along knots (point, room to the sides, speed): in a narrow place they come together and run faster."""
    P_, W, V = zip(*knots); P_ = [Vector(p) for p in P_]; D = [2 * (b - a).length / (u + v) for a, b, u, v in zip(P_, P_[1:], V, V[1:])]; S = np.concatenate([[0], np.cumsum(D)]); out = []
    for i in range(n):
        x = (t + S[-1] * ((i * .6180 + seed * .37) % 1)) % S[-1]; j = min(int(np.searchsorted(S, x, "right")) - 1, len(D) - 1); k = (x - S[j]) / D[j]; a = TAU * ((i * .7549) % 1); q = lanes * ((i * .5698) % 1) ** .5; w = lerp(W[j], W[j + 1], k); d = P_[j + 1] - P_[j]; d.normalize(); side = Vector((-d.z, 0, d.x)); out.append((P_[j].lerp(P_[j + 1], k) + side * (w * q * math.cos(a)) + Vector((0, -.12 + .5 * w * q * math.sin(a), 0)), r, (0, 0, i)))
    return out


class Movie(Film, Arrows):
    USE = ("puff", "cool", "dust", "wind", "drop")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, orange, white, red, blue = (c[k] for k in "iron dark steel light brass orange white red blue".split()); P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); S["bench"] = self.bench((-.10, Y), 1.4)
        # the room
        q = P_("room", (0, Y, 0)); wall = mat(["#d9c08c", "#e6d0a0", "#efdfb8"], "ground", .8); q.add(box(9, 10, .12, 0), mat(["#96694f", "#a3775b", "#b08869"], "ground", 1.6), at=(0, -2.6, FL - .06)); q.add(box(9, .12, 9, 0), wall, at=(0, 2.3, 4.5)); q.add(box(9, .05, .18, .01), c["wood2"], at=(0, 2.22, FL + .09)); [q.add(box(9, .012, .004, 0), c["wood2"], at=(0, -7.5 + .7 * i, FL + .002)).__setattr__("pass_index", 0) for i in range(14)]; [q.add(box(.012, 9.8, .004, 0), c["wood2"], at=(-3.85 + .7 * i, -2.6, FL + .002)).__setattr__("pass_index", 0) for i in range(12)]
        q.add(box(1.5, .06, 1.7, 0), mat("#a9dcf2", glow=.95), at=(-.95, 2.23, 2.55)); [q.add(box(*s, .02), c["wood"], at=p) for s, p in (((1.7, .14, .12), (-.95, 2.2, 3.45)), ((1.8, .24, .12), (-.95, 2.16, 1.66)), ((.12, .14, 1.8), (-1.75, 2.2, 2.55)), ((.12, .14, 1.8), (-.15, 2.2, 2.55)), ((.07, .12, 1.7), (-.95, 2.2, 2.55)), ((1.5, .12, .07), (-.95, 2.2, 2.7)))]
        q.add(box(.80, .06, .95, .02), brass, at=(1.05, 2.21, 2.95)); q.add(box(.66, .03, .81, 0), mat("#4f8f9a"), at=(1.05, 2.17, 2.95)); q.add(ball(.16, (1.05, 2.15, 3.05), (1, .25, 1)), mat("#8a5636"), smooth=True); q.add(ball(.24, (1.05, 2.15, 2.72), (1, .2, .75)), mat("#f0b429"), smooth=True)
        q.add(cyl(.20, .36, "z", 24, r2=.26, at=(-1.75, 1.75, FL + .18)), mat("#c9653a"), smooth=True); b = bmesh.new()
        for i in range(9):
            a = i * 2.4; [rod(Vector((-1.75 + .5 * u * math.cos(a), 1.75 + .3 * u * math.sin(a), FL + .3 + 1.15 * u - .55 * u * u * (1 + .5 * math.sin(i)))), Vector((-1.75 + .5 * (u + .2) * math.cos(a), 1.75 + .3 * (u + .2) * math.sin(a), FL + .3 + 1.15 * (u + .2) - .55 * (u + .2) ** 2 * (1 + .5 * math.sin(i)))), .05 * math.sin(P * min(.97, u + .12)) + .012, 6, bm=b) for u in (0, .2, .4, .6, .8)]
        q.add(b, mat(["#2f7238", "#4a9043", "#79b04e"], "ground", 1.2)); granny(S, SEAT, ST, mat("#3f8f86"))
        q = P_("film"); q.add(box(1, .92, .004, 0, at=(.5, 0, 0)), mat(["#c04a2c", "#cf5a36", "#db6c44"], "ground", 1.0)).pass_index = 0
        S["man2"], S["head2"], S["arms2"] = driver(None, (0, 0, 0)); m = S["man2"]
        q = S["broom"] = Part(m.e, (.50, 0, .52)); S["bp"] = empty("bp", q.e); q.add(rod((0, 0, .50), (0, 0, -.30), .022, 10), c["wood"], parent=S["bp"], smooth=True); q.add(cyl(.10, .24, "z", 18, r2=.045, at=(0, 0, -.40)), mat(["#c99a35", "#e2bc5a"], "wood", 6), parent=S["bp"]); q.add(cyl(.05, .05, "z", 18, at=(0, 0, -.27)), red, parent=S["bp"])
        # the finished cleaner that he pulls through the room; its mouth is at x = 0
        q = P_("vac"); q.add(box(.20, .84, .08, .02), orange, at=(0, 0, .05)); q.add(box(.07, .60, .05, .01), dark, at=(-.02, 0, .10)); q.add(rod((-.02, 0, .09), (-.90, 0, .76), .032, 14), light, smooth=True); q.add(rod((-.62, 0, .55), (-.92, 0, .775), .045, 14), dark, smooth=True); H = [Vector((-.92 - .85 * u, .45 * u, .775 + .55 * u * (1 - u) * 2 - .38 * u)) for u in np.linspace(0, 1, 14)]; q.add(tube(H, .042, 12), blue, smooth=True)
        q.add(ball(.34, (-2.02, .47, .37), (1.35, .92, .80)), red, smooth=True); q.add(ringm(.30, .26, .10, "x", 32), light, at=(-2.06, .47, .37)); [q.add(cyl(.17, .09, "y", 28, at=(-2.18, .47 + s * .31, .17)), dark) for s in (-1, 1)]; q.add(cyl(.08, .07, "y", 20, at=(-1.72, .47, .08)), dark); q.add(ball(.05, (-2.02, .47, .66), sub=2), mat("#47d86a", glow=1.2), smooth=True)
        # over the bench: fan, tube cut open, bag, narrow mouth
        F_ = (.26, Y, Z); q = P_("fan", F_); q.add(cyl(.085, .16, "x", 28, bev=.02), orange, smooth=True); [q.add(box(.03, .10, .235, .008, at=(0, 0, .19)), light, rot=(TAU * i / 7, 0, 0)) for i in range(7)]; q.add(ball(.02, (.0, 0, .285), sub=2), red); [setattr(o, "rotation_mode", "XYZ") for o in q.o]
        q = P_("motor", F_); q.add(cyl(.13, .20, "x", 28, at=(.20, 0, 0), bev=.02), iron, smooth=True); q.add(box(.10, .05, .30, .01, at=(.20, .06, -.24)), dark); q = P_("stand", F_); q.add(box(.14, .16, Z - .30 - 1.175, .01, at=(.20, .02, -(.30 + (Z - .30 - 1.175) / 2))), c["wood2"]); q.add(box(.50, .50, .06, .01, at=(.20, .02, 1.205 - Z)), c["wood3"])
        half = dict(a0=0, a1=P); q = P_("tube", (0, Y, Z)); q.add(ringm(R0 + .025, R0, X1 - X0, "x", 56, **half), blue, smooth=False); [q.add(ringm(R0 + .05, R0 - .004, .06, "x", 56, at=(x, 0, 0), **half), brass) for x in (X0 + .03, X1 - .03)]; q.add(box(.10, .14, .46, .01, at=(-.42, .06, -.60)), c["wood2"])
        q = P_("bag", (0, Y, Z)); pr = [(R0 - .02, -.40), (R0 - .03, -.30), (.29, -.12), (.20, .03), (.09, .10), (0, .115)]; q.add(lathe(pr + [(0, .10), (.08, .085), (.185, .02), (.27, -.125), (R0 - .05, -.30), (R0 - .04, -.40), pr[0]], "x", 48, a0=0, a1=P), mat(["#e4d6b4", "#f1e6cb", "#f8f0dc"], "wood", 9)); q.add(ringm(R0, R0 - .06, .05, "x", 48, at=(-.40, 0, 0), **half), red)
        q = P_("cone", (0, Y, Z)); q.add(lathe([(R0 + .02, 0), (.13, -.26), (.10, -.26), (R0 - .01, 0), (R0 + .02, 0)], "x", 48, at=(X0, 0, 0), a0=0, a1=P), blue); q.add(tube([Vector((-.80, .02, 0)), Vector((-.95, .02, -.02)), Vector((-1.06, .02, -.12)), Vector((-1.12, .02, -.28)), Vector((-1.15, .02, -.52))], .10, 24), light, smooth=True); q.add(box(.50, .56, .10, .02, at=(-1.15, 0, -.565)), orange)
        q = P_("rug", (-1.15, Y - .05, 1.175)); q.add(box(.78, 1.10, .05, .01, at=(0, 0, .025)), mat("#a8323a")); q.add(box(.62, .92, .052, .0, at=(0, 0, .027)), mat("#d9a441")); q.add(box(.50, .78, .054, .0, at=(0, 0, .029)), mat("#a8323a")); b = bmesh.new(); R = random.Random(4); [rod((x, y, .05), (x + R.uniform(-.02, .02), y + R.uniform(-.02, .02), .10), .008, 5, bm=b) for _ in range(420) for x, y in [(R.uniform(-.38, .38), R.uniform(-.54, .54))]]; q.add(b, mat(["#8f2830", "#c04a4e"])).pass_index = 0
        self.mechanic((1.22, Y + .95, 1.0), turn=-2.15)
        q = S["mask"] = Part(S["head"], (0, 0, 0)); q.add(ball(.285, sq=(1.06, .98, 1)), white, smooth=True); o = q.o[0]; me = o.data; b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.x < .10 or v.co.z > -.005 or v.co.z < -.225], context="VERTS"); b.to_mesh(me); b.free(); [q.add(rod((.12, s * .245, z), (-.02, s * .285, -.02), .010, 6), white) for s in (-1, 1) for z in (-.03, -.19)]
        r = random.Random(11); self.G = [(A0 + .06 + (A1 - A0 - .12) * r.random(), AY + r.uniform(-.40, .40)) for _ in range(170)]; self.CL = [Vector((r.gauss(0, .55), r.gauss(0, .30), r.gauss(0, .38))) for _ in range(170)]; self.U = [r.random() for _ in range(170)]
        MX = Matrix.Translation(SEAT) @ Matrix.Rotation(ST, 4, "Z"); self.SF = [MX @ Vector(p) for p in [(r.uniform(-.2, .34), s * .42 + r.uniform(-.05, .05), .275) for s in (-1, 1) for _ in range(20)] + [(-.30 + r.uniform(-.06, .06), r.uniform(-.36, .36), .86) for _ in range(16)]]

    def motion(self):
        w, q, T = self.w, self.q, self.T; self.up, self.sn = w("dust", "up") - .15, w("dust", "sneezes") + .15; self.dn = w("back", "down") - .35; self.pl = w("again", "pull") - .35; self.cl = w("again", "clean")
        self.VX = A0 - .25 + (A1 + .10 - A0 + .25) * q(self.pl, self.cl + .15); on = w("fan", "throws") - .35; f0, fin = w("fan") - .1, w("end2", "just") - .15; self.on = on
        self.FA = self.turned(np.where(T < w("room"), 21, np.where((T > f0) & (T < fin), 21 * q(on, on + .7), 5)))

    # --- the machine over the bench
    def rig(self, t, fan, tube_, bag, cone):
        """When each thing appears (None = not here, 0 = already there)."""
        S = self.S; pop = lambda ks, t0: [S[k].show(0) if t0 is None else S[k].show(1) if t0 == 0 else S[k].pop(t, t0) for k in ks]; pop(("fan", "motor", "stand"), fan); pop(("tube",), tube_); pop(("bag",), bag); pop(("cone", "rug"), cone); S["fan"].e.rotation_euler.x = self.at(self.FA, t)
    WAY = lambda self: [((-1.42, Y, 1.32), .10, .5), ((-1.17, Y, 1.40), .10, 1.4), ((-1.12, Y, 1.72), .07, 2.6), ((-1.02, Y, 1.93), .07, 2.6), ((-.82, Y, 2.0), .07, 2.4), ((X0, Y, 2.0), .24, 1.0)]
    IN = lambda self: [((-1.75, Y, 1.95), .95, .5), ((-1.0, Y, 1.98), .48, .8), ((X0, Y, Z), .27, 1.1)]
    OUT = lambda self, v=1.1: [((X1, Y, Z), .27, v), ((1.05, Y + .1, Z + .02), .34, v), ((1.9, Y + .3, Z + .10), .55, v)]
    def heap(self, n, k=1.0):
        """Dust that lies in the bag."""
        for i in range(int(n)): a = i * 2.4; u = ((i * .618) % 1) ** .5; self.F["dust"].append(((-.16 + .19 * u * math.cos(a), Y - .03 + .10 * u * math.sin(a), Z - .24 + .10 * (1 - u) * ((i * .37) % 1) + .05 * abs(u * math.cos(a))), 1.25 * k, (i, i, 0)))
    def caught(self, way, n, t, r=1.1): self.F["dust"] += flow(way + [((-.25, Y, Z - .04), .22, 1.0), ((-.06, Y, Z - .16), .14, .5)], n, t, .9, 2, r)

    # --- the room
    def grains(self, t, L, cx=0, cz=1.35):
        """The dust: 0 = on the floor, 1 = in the air."""
        for i in range(170):
            x, y = self.G[i]; a = Vector((x, y, FL + .02)); u = self.U[i]; k = L(i); s = t * (.5 + .5 * u) + i
            p = a.lerp(Vector((cx, Y - .15, cz)) + self.CL[i] + Vector((.12 * math.sin(s), .06 * math.cos(1.3 * s), .10 * math.sin(.8 * s))), k); self.F["dust"].append((p, .85 + .45 * u, (i, s * (k > 0), 0)))
    def folk(self, t, x, y, sm=1e9, sneezes=()):
        """Raju on the floor and grandmother in her chair."""
        S = self.S; S["room"].show(1); S["gran"].show(1); S["man2"].show(1); S["man2"].e.location = (x, y, FL); granny_lives(S, t, sneezes, sm)
    def grip(self, a=0):
        for i, o in enumerate(self.S["arms2"]): o.rotation_euler = (0, .02 + a, .50 if i == 0 else -.50)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; rn, wy, fa, ru, bg, nz, ag, en, fin = w("room") - .1, w("why") - .1, w("fan") - .1, w("rush") - .1, w("bag") - .1, w("nozzle") - .1, w("again") - .1, w("end") - .1, w("end2", "just") - .15
        for k in "room gran man2 broom film vac fan motor stand tube bag cone rug bench man mask".split(): S[k].show(0)
        inside = rn <= t < fa or ag <= t < en; self.puff((-.1, Y - .8, 2.0), fa, 1.7, 16); self.puff((-.1, Y - .8, 2.0), fin, 1.7, 16)
        if not inside: S["bench"].show(1); S["man"].show(1); self.moods(t, (w("nozzle", "faster"), fin + .3), (w("bag", "out") - .1,))
        if t < rn: self.rig(t, 0, 0, 0, 0); F["cool"] += flow(self.WAY() + [((.1, Y, Z), .24, 1.1)] + self.OUT(), 60, t, 1); self.caught(self.WAY(), 34, t); self.heap(40)
        # sweeping, the sneeze, the dust comes back
        if rn <= t < wy:
            up, sn, dn = self.up, self.sn, self.dn; busy = 1 - ramp(t, sn - .1, sn + .3); x = -.95 + .10 * math.sin(4 * t) * busy; self.folk(t, x, Y - .35, 1e9, (sn, sn + .95)); S["man2"].e.rotation_euler.z = -.25; self.moods(t, (), (sn + .5, w("back", "never") - .2)); S["broom"].show(1); th = -(.18 + .50 * math.sin(8 * t - 1.2)) * busy - .15 * (1 - busy); S["bp"].rotation_euler.y = th; S["bp"].scale.z = min(1.18, 1 / math.cos(th)); 1 > busy or self.grip(); self.grip(.12 * math.sin(8 * t) * busy)
            cx = lerp(-.15, .62, ramp(t, up, sn)); L = lambda i: (.10 * max(0, math.sin(8 * t + i)) * (i % 5 == 0) * busy + (1 - .10 * (i % 5 == 0)) * ramp(t, up - .2 + .5 * self.U[i], up + .7 + .9 * self.U[i])) * (1 - ramp(t, dn + .9 * self.U[i], dn + 1.6 + 1.3 * self.U[i])); n0 = len(F["dust"]); self.grains(t, L, cx, 1.30)
            for i in range(len(self.SF)):   # some of it lands on the armchair
                j = n0 + 3 * i; k = ramp(t, dn + .9 * self.U[3 * i], dn + 1.6 + 1.3 * self.U[3 * i]); a = Vector((cx, Y - .15, 1.30)) + self.CL[3 * i]
                if k > 0: F["dust"][j] = (a.lerp(self.SF[i], k), F["dust"][j][1], F["dust"][j][2])
            for s in (sn, sn + .95):
                z = t - s
                if 0 < z < .8: MX = Matrix.Translation(SEAT) @ Matrix.Rotation(ST, 4, "Z"); F["drop"] += [(MX @ Vector((.36 + (.5 + .9 * ((i * .37) % 1)) * (1 - math.exp(-4 * z)), .30 * math.sin(i * 2.4) * z, .82 + .30 * math.cos(i * 1.7) * z - .5 * z * z)), .55 * (1 - z / .8), (0, 0, 0)) for i in range(36)]
        # a little wind lifts the dust
        if wy <= t < fa:
            wd, ca, ps = w("why", "wind") - .25, w("why", "carry") - .2, w("why", "pushes") - .35; self.folk(t, -1.15 + .22 * ramp(t, ps, ps + .5), Y - .35); S["man2"].e.rotation_euler.z = 0; self.moods(t, (ca + .2,)); th = -.10 - .45 * ramp(t, ps, ps + .5); S["broom"].show(1); S["bp"].rotation_euler.y = th; S["bp"].scale.z = 1 / math.cos(th); self.grip()
            F["wind"] = [((-1.6 + 3.8 * ((i * .618 + t * .9) % 1), Y - .9 + .8 * ((i * .37) % 1), FL + .15 + .9 * ((i * .53) % 1)), (.55 * math.sin(P * ((i * .618 + t * .9) % 1)) * ramp(t, wd, wd + .4), .5, .5), (0, -.15, 0)) for i in range(26)] if t > wd else []
            for i in range(110):
                u = self.U[i]; a = i * 2.4; r = .26 * ((i * .37) % 1) ** .5; p = Vector((-.02 + .34 * ramp(t, ps + .05, ps + .55) + r * math.cos(a), Y - .42 + .8 * r * math.sin(a), FL + .02 + .13 * (1 - r / .26) * u)); h = ramp(t, wd + .5 * u, wd + .9 + .5 * u); g = max(0, t - ca - .5 * u); p += Vector((.18 * h * math.sin(t * 3 + i) + 1.5 * g * g, .05 * h * math.cos(2 * t + i) - .5 * h, h * (.30 + .5 * self.U[-i - 1] + .06 * math.sin(4 * t + i)) + .3 * g)); F["dust"].append((p, 1.1, (i, h * t * 3, 0)))
        # the fan in the tube, the air, the dust, the bag, the narrow mouth
        if fa <= t < ag:
            tb, on, ls, rs, br, ou, bgp, nr = w("fan", "tube") - .3, self.on, w("fan", "less") - .3, w("rush", "rushes") - .35, w("rush", "brings") - .4, w("bag", "out") - .3, w("bag", "bag") - .3, w("nozzle", "narrow") - .3
            self.rig(t, w("fan", "fan") - .3 if t < ru else 0, tb if t < ru else 0, None if t < bgp else bgp if t < nz else 0, None if t < nr else nr)
            if tb + .3 < t < rs:   # the air inside is thrown out
                for i in range(40):
                    u = i / 39; x0 = X0 + .06 + .72 * u; a = i * 2.4; q = .26 * ((i * .37) % 1) ** .5; z = max(0, t - on - .5 - 1.3 * (1 - u)); x = x0 + .035 * math.sin(3 * t + i) + (.9 * z * z + .5 * z if i % 6 else 0)
                    if x < 2.0: F["cool"].append(((x, Y - .10 + .4 * q * math.sin(a), Z + (q + max(0, x - .6) * .25) * math.cos(a + .3 * math.sin(2 * t + i))), ramp(t, tb + .3, tb + .7), (0, 0, 0)))
            if on < t < br + .3 and t > ls - .5:   # and outside it waits, close together
                F["cool"] += [((-1.50 + .85 * ((i * .618) % 1) + .03 * math.sin(3 * t + i) , Y - .1, 1.30 + 1.35 * ((i * .37) % 1) + .03 * math.cos(2 * t + i)), ramp(t, ls - .5, ls) * (1 - ramp(t, rs, rs + .5)), (0, 0, 0)) for i in range(60)]
            if t > rs and t < nr + .3: F["cool"] += [(p, r * ramp(t, rs, rs + .5) * (1 - ramp(t, nr, nr + .3)), e) for p, r, e in flow(self.IN() + [((.1, Y, Z), .25, 1.1)] + self.OUT(), 78, t, 1)]
            if t < nr + .2 and t > ru - .05:       # a heap of dust on the bench gets smaller
                k = 1 - .8 * ramp(t, br, nr); [F["dust"].append(((-1.18 + .24 * u * math.cos(i * 2.4), Y - .25 + .2 * u * math.sin(i * 2.4), 1.19 + .14 * (1 - u) * ((i * .53) % 1)), 1.2, (i, 0, 0))) for i in range(int(70 * k)) for u in [((i * .37) % 1) ** .5]]
            lift = [((-1.15, Y, 1.22), .16, .5), ((-.95, Y, 1.62), .22, .8), ((X0, Y, Z - .03), .24, 1.1)]
            if br < t < bgp + .15: F["dust"] += [(p, r, e) for p, r, e in flow(lift + [((.1, Y, Z), .24, 1.1)] + self.OUT(), 62, t, 1, 2, 1.2) if t > br + max(0, (p.x + 1.15) / 1.1)]
            if bgp + .15 < t < nr + .1: self.caught(lift, 36, t); self.heap(46 * ramp(t, bgp, nr))
            if t > nr + .3: self.heap(46); F["cool"] += flow(self.WAY() + [((.1, Y, Z), .24, 1.1)] + self.OUT(), 70, t, 1)
            cp = w("nozzle", "carpet") - .5
            if t > cp: self.caught(self.WAY(), 48, t)
            if t > nr + .2: F["dust"] += [((-1.15 + .34 * math.sin(i * 1.7), Y - .05 - .46 * ((i * .37) % 1), 1.265), 1.0, (i, 0, 0)) for i in range(44) if t < cp + 2.2 * self.U[i]]
        # the same room
        if ag <= t < en:
            x = self.at(self.VX, t); mv = ramp(t, self.pl, self.pl + .3) * (1 - ramp(t, self.cl, self.cl + .3)); self.folk(t, x - 1.32, AY, w("again", "sneeze") - .1); S["man2"].e.location.z = FL + .03 * abs(math.sin(9 * t)) * mv; S["man2"].e.rotation_euler.z = 0; self.moods(t, (w("again", "smile"),)); t > self.cl + .3 or self.grip(); S["vac"].show(1); S["vac"].e.location = (x, AY, FL); S["film"].show(1); S["film"].e.location = (-4.4, AY, FL + .0015); S["film"].e.scale = (x + 4.4, 1, 1)
            for i, (gx, gy) in enumerate(self.G):
                d = (gx - x) / .28
                if d > 0: k = max(0, 1 - d) ** 2 * (t > self.pl); F["dust"].append(((lerp(gx, x + .08, k), gy, FL + .02 + .10 * math.sin(P * k)), (.85 + .45 * self.U[i]) * (1 - .5 * k), (i, 6 * k, 0)))
        # the mask
        if en <= t < fin:
            S["mask"].show(ramp(t, w("end", "mask") - .35, w("end", "mask"))); M = Vector((1.22, Y + .95, 1.94)); d = Vector((math.cos(-2.15), math.sin(-2.15), 0)); n = Vector((-d.y, d.x, 0)); s0 = w("end", "bag") - .3; k = ramp(t, s0, s0 + .5)
            for i in range(34):
                u = (t * .45 + i * .618) % 1; a = TAU * ((i * .7549) % 1); q = .34 * ((i * .5698) % 1) ** .5; q *= lerp(1, .45, u); o = M + d * lerp(1.25, .36, u) + n * (q * math.cos(a)) + Vector((0, 0, -.09 + q * math.sin(a))); F["cool"].append((o, .5 * k * math.sin(P * u) ** .4, (0, 0, 0)))
                if i < 26: v = min(1, u * 1.5); o = M + d * lerp(1.25, .37, v) + n * (q * math.cos(a + 1)) + Vector((0, 0, -.09 + q * math.sin(a + 1) - .5 * max(0, u - .67) ** 1.0)); F["dust"].append((o, .85 * k * (1 - ramp(u, .9, 1)), (i, 0, 0)))
        if t >= fin: self.rig(t, w("end2", "fan") - .3, w("end2", "tube") - .3, None, None)

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); rn, wy, fa, ru, bg, nz, ag, en, fin = w("room") - .1, w("why") - .1, w("fan") - .1, w("rush") - .1, w("bag") - .1, w("nozzle") - .1, w("again") - .1, w("end") - .1, w("end2", "just") - .15; sn, dn, up = self.sn, self.dn, self.up; M = g(1.18, .75, 1.88); g_ = g; g = lambda x, y, z: g_(x, y, z + FL - .12)
        return [(-1, g_(.1, -8.4, 2.6), g_(-.10, 0, 2.02), 45), (rn, g_(-.2, -7.8, 2.5), g_(-.10, 0, 2.02), 45), (rn + .04, g(.5, -9.6, 2.0), g(.05, 0, 1.75), 44), (up - .3, g(.2, -8.6, 1.8), g(.05, 0, 1.55), 45), (w("dust", "breathes") - .3, g(.4, -7.6, 1.8), g(.25, 0, 1.5), 45), (sn - .5, g(.35, -5.6, 1.6), g(.80, .4, 1.40), 45), (w("back") - .15, g(.3, -5.6, 1.6), g(.80, .4, 1.40), 45), (dn + .5, g(.4, -8.4, 1.9), g(.05, 0, 1.55), 45), (w("back", "never") - .1, g(.1, -7.6, 1.8), g(.05, 0, 1.45), 45), (wy, g(0, -7.2, 1.7), g(.05, 0, 1.4), 45),
                (wy + .04, g(.4, -5.4, 1.5), g(-.10, 0, .95), 45), (w("why", "carry"), g(.3, -5.4, 1.5), g(.05, 0, 1.0), 45), (fa, g(.6, -6.2, 1.6), g(.30, 0, 1.15), 45), (fa + .04, g_(-3.0, -5.0, 2.6), g_(.20, 0, 1.98), 45), (w("fan", "tube") + .3, g_(-2.4, -5.6, 2.6), g_(.14, 0, 2.0), 45), (w("fan", "throws") - .3, g_(.3, -6.4, 2.4), g_(.12, 0, 2.02), 45), (ru, g_(-.2, -7.6, 2.4), g_(-.10, 0, 2.02), 45), (w("rush", "brings"), g_(-.4, -7.6, 2.5), g_(-.12, 0, 2.02), 45), (bg, g_(.1, -7.6, 2.5), g_(.0, 0, 2.02), 45), (w("bag", "bag") - .5, g_(.2, -7.2, 2.5), g_(.0, 0, 2.02), 45), (w("bag", "holes") - .2, g_(-.35, -4.0, 2.3), g_(-.12, 0, 2.05), 45), (w("bag", "stays") + .4, g_(-.4, -3.8, 2.4), g_(-.14, 0, 2.05), 45),
                (nz + .1, g_(-.3, -7.8, 2.4), g_(-.10, 0, 2.02), 45), (w("nozzle", "squeeze") - .2, g_(-.7, -5.8, 2.2), g_(-.62, 0, 1.95), 45), (w("nozzle", "carpet") - .2, g_(-.8, -4.8, 2.1), g_(-.80, 0, 1.80), 45), (ag, g_(-.8, -4.6, 2.0), g_(-.80, 0, 1.78), 45), (ag + .04, g(-.2, -9.4, 2.0), g(.0, 0, 1.70), 44), (self.cl + .3, g(.5, -8.6, 1.9), g(.10, 0, 1.60), 45), (w("again", "sneeze") + .1, g(.35, -5.4, 1.6), g(.72, .4, 1.40), 45), (en, g(.3, -5.0, 1.6), g(.76, .4, 1.40), 45),
                (en + .04, g_(1.0, -3.2, 2.15), g_(1.02, .6, 1.84), 45), (fin, g_(1.1, -2.7, 2.1), g_(1.02, .6, 1.84), 45), (fin + .04, g_(.2, -6.0, 2.4), g_(.12, 0, 2.0), 45), (self.end + 2, g_(.0, -4.6, 2.3), g_(.08, 0, 2.0), 45)]
