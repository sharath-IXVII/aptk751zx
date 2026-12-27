"""The geyser: a glowing coil, its metal coat, a steel tank with hot water on top and cold water below, foam, a strip of two metals, a safety valve, a bucket of warm water."""
from kit import *

Y = -7.5; B0, B1, R = 1.42, 3.02, .55             # tank: bottom, top, radius
N = 12; DZ = (B1 - B0 - .10) / N                   # slices of water
CZ = 1.86; CL = .62                                # the bare coil over the bench, half its length
WARM = ["#2a8fd0", "#4a90d8", "#7c8bd6", "#b07fc0", "#e0799a", "#fb7a62", "#ff7440"]


def coil(L, r, n, wire, seg=8, per=14):
    return tube([Vector((-L + 2 * L * i / (n * per), r * math.cos(TAU * i / per), r * math.sin(TAU * i / per))) for i in range(n * per + 1)], wire, seg)


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "steam", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, blue, red, orange, copper = (c[k] for k in "iron dark steel light brass white blue red orange copper".split()); S["bench"] = self.bench((0, Y), 1.4); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        S["heat"] = [mat("#a9927c", "metal"), mat("#b8603a", "metal"), mat("#e0502a", glow=.9), mat("#ff5a26", glow=1.1), mat("#ff8038", glow=1.25)]; S["wm"] = [mat([k, k], glow=.92) for k in WARM]
        # the bare coil on two holders, with its wires and a switch
        q = P_("coil", (0, Y, CZ)); S["wire"] = [q.add(coil(CL, .10, 9, .030, 10, 18), S["heat"][0], smooth=True)]; [q.add(rod((s * CL, .10, 0), (s * .86, 0, 0), .028, 10), light) for s in (-1, 1)]
        q = P_("hold", (0, Y, 1.175)); [q.add(box(.09, .16, CZ - 1.175 + .06, .012, at=(s * .90, 0, (CZ - 1.175 + .06) / 2)), c["wood2"]) for s in (-1, 1)]; [q.add(cyl(.05, .12, "x", 18, at=(s * .90, 0, CZ - 1.175)), brass) for s in (-1, 1)]
        q.add(tube([Vector(p) for p in ((-.95, 0, CZ - 1.175), (-1.10, 0, CZ - 1.175), (-1.12, -.1, .04), (-.40, -.42, .03), (-.17, -.42, .03))], .022, 8), red, smooth=True); q.add(tube([Vector(p) for p in ((.95, 0, CZ - 1.175), (1.10, 0, CZ - 1.175), (1.12, -.1, .04), (.40, -.42, .03), (.17, -.42, .03))], .022, 8), blue, smooth=True); q.add(box(.36, .24, .08, .015, at=(0, -.42, .04)), dark); S["lever"] = empty("lv", q.e, (-.08, -.42, .09)); q.add(box(.20, .07, .035, .008, at=(.09, 0, 0)), orange, parent=S["lever"])
        # its coat, cut open in front
        q = P_("powder", (0, Y, CZ)); q.add(ringm(.180, .140, 1.30, "x", 40, a0=.30, a1=P - .30), mat(["#e9e4d6", "#f6f2e8", "#fffdf6"], "ground", 9)); q = P_("sheath", (0, Y, CZ)); q.add(ringm(.210, .180, 1.36, "x", 40, a0=.05, a1=P - .05), steel); [q.add(ringm(.235, .17, .05, "x", 40, at=(s * .70, 0, 0), a0=.05, a1=P - .05), brass) for s in (-1, 1)]
        # a toaster
        q = P_("toast", (.92, Y - .42, 1.175)); q.add(box(.52, .32, .36, .06, at=(0, 0, .20)), mat("#d9543f")); [q.add(box(.40, .05, .02, 0, at=(0, y, .385)), dark) for y in (-.07, .07)]; q.add(box(.04, .10, .05, .01, at=(.28, 0, .26)), light); S["bread"] = empty("br", q.e); [q.add(box(.34, .045, .30, .05, at=(0, y, .28)), mat(["#c98b45", "#dba45c", "#e9bd7c"], "ground", 5), parent=S["bread"]) for y in (-.07, .07)]
        # the tank, open in front, and the water in slices
        q = P_("tank", (0, Y, 0)); q.add(ringm(R + .035, R, B1 - B0, "z", 72, at=(0, 0, (B0 + B1) / 2), a0=0, a1=P), steel); q.add(lathe([(0, B0 - .10), (.30, B0 - .09), (.52, B0 - .03), (R + .035, B0 + .04), (R + .035, B0 + .07), (0, B0 + .07)], "z", 64), steel); q.add(lathe([(R + .035, B1 - .02), (R + .035, B1 + .03), (.46, B1 + .13), (.20, B1 + .18), (0, B1 + .19), (0, B1 - .02)], "z", 64), steel); [q.add(box(.10, .10, B0 - 1.22, .01, at=(x, y, (B0 - .06 + 1.17) / 2)), dark) for x in (-.36, .36) for y in (-.2, .3)]; [q.add(box(.035, .03, B1 - B0, 0, at=(s * (R + .018), -.004, (B0 + B1) / 2)), light) for s in (-1, 1)]
        S["sl"] = [obj("w", ringm(R - .004, R - .03, DZ + .001, "z", 48, a0=0, a1=P), S["wm"][0], S["tank"].e, (0, 0, B0 + .07 + DZ * (i + .5)), idx=0) for i in range(N)]; S["bot"] = obj("w", cyl(R - .01, .012, "z", 56), S["wm"][0], S["tank"].e, (0, 0, B0 + .078), idx=0); S["top"] = obj("w", cyl(R - .01, .010, "z", 56), S["wm"][0], S["tank"].e, (0, 0, B0))
        # the heater in the tank: a tube bent like a U
        q = P_("elem", (0, Y - .06, B0 + .36)); S["wire"].append(q.add(tube([Vector((.60, 0, -.09)), Vector((-.24, 0, -.09))] + [Vector((-.24 - .09 * math.sin(a), 0, -.09 * math.cos(a))) for a in np.linspace(.2, P - .2, 8)] + [Vector((-.24, 0, .09)), Vector((.60, 0, .09))], .045, 14), S["heat"][0], smooth=True)); q.add(cyl(.17, .07, "x", 32, at=(.63, 0, 0)), brass); [q.add(cyl(.03, .14, "x", 12, at=(.72, 0, z)), copper) for z in (-.09, .09)]
        # pipes, tap, bucket
        q = P_("inp", (0, Y, 0)); q.add(tube([Vector(p) for p in ((-1.50, 0, B0 + .19), (-R + .03, 0, B0 + .19))], .06, 16), blue, smooth=True); q.add(cyl(.085, .08, "x", 24, at=(-R - .06, 0, B0 + .19)), brass); q.add(cyl(.085, .08, "x", 24, at=(-1.18, 0, B0 + .19)), brass)
        q = P_("out", (0, Y, 0)); q.add(tube([Vector(p) for p in ((R - .03, 0, B1 - .16), (.98, 0, B1 - .16), (1.05, 0, B1 - .19), (1.08, 0, B1 - .26), (1.08, 0, 2.30))], .06, 16), red, smooth=True); q.add(cyl(.085, .08, "x", 24, at=(R + .06, 0, B1 - .16)), brass); q.add(tube([Vector(p) for p in ((1.08, .02, 2.34), (1.08, -.20, 2.34), (1.08, -.30, 2.31), (1.08, -.34, 2.22), (1.08, -.34, 2.12))], .055, 16), brass, smooth=True); q.add(ball(.09, (1.08, 0, 2.34)), brass, smooth=True); S["tap"] = empty("tap", q.e, (1.08, -.12, 2.46)); q.add(cyl(.02, .12, "z", 10, at=(0, 0, -.04)), light, parent=S["tap"]); q.add(box(.24, .05, .04, .012), red, parent=S["tap"])
        q = P_("bucket", (1.08, Y - .34, 1.175)); q.add(lathe([(0, .02), (.19, .02), (.27, .46), (.30, .46), (.215, 0), (0, 0)], "z", 40), mat("#4f9b45")); S["bw"] = q.add(cyl(.24, .015, "z", 40), S["wm"][5], at=(0, 0, .1))
        # foam and shell, half and full, with lamp and knob
        fm = mat(["#e3b75c", "#f0cb78", "#f8dd9a"], "ground", 7); q = P_("foam", (0, Y, 0)); q.add(ringm(R + .20, R + .037, B1 - B0 + .20, "z", 72, at=(0, 0, (B0 + B1) / 2), a0=0, a1=P), fm); q.add(cyl(R + .20, .05, "z", 64, at=(0, 0, B1 + .215)), fm)
        q = P_("shell", (0, Y, 0)); wh = mat("#f1f3f1"); q.add(ringm(R + .24, R + .20, B1 - B0 + .34, "z", 72, at=(0, 0, (B0 + B1) / 2 + .05), a0=0, a1=P), wh); q.add(cyl(R + .24, .04, "z", 64, at=(0, 0, B1 + .26)), wh)
        q = P_("front", (0, Y, 0)); q.add(ringm(R + .24, R + .20, B1 - B0 + .34, "z", 72, at=(0, 0, (B0 + B1) / 2 + .05), a0=P, a1=TAU), wh); [q.add(ringm(R + .25, R + .235, .04, "z", 72, at=(0, 0, z), a0=P, a1=TAU), c["blue"]) for z in (B0 + .16, B1 - .02)]; q.add(cyl(.11, .06, "y", 32, at=(0, -R - .25, B0 + .42)), dark); q.add(box(.025, .03, .10, 0, at=(0, -R - .29, B0 + .46)), orange); S["lamp"] = q.add(ball(.045, sub=3), mat("#7a2a22"), at=(.24, -R - .20, B0 + .42), smooth=True); S["lon"], S["loff"] = mat("#ff4a2a", glow=1.4), mat("#7a2a22"); q.add(box(.34, .02, .10, .01, at=(0, -R - .24, B1 - .34)), mat("#ffcf3a"))
        # safety valve and a pressure cooker
        q = P_("valve", (-.24, Y, B1 + .12)); q.add(cyl(.06, .34, "z", 20, at=(0, 0, .15)), brass); q.add(ringm(.09, .05, .05, "z", 24, at=(0, 0, .32)), brass); S["cap"] = empty("cap", q.e, (0, 0, .36)); q.add(cyl(.085, .06, "z", 24, at=(0, 0, .01)), red, parent=S["cap"]); q.add(cyl(.018, .16, "z", 10, at=(0, 0, .10)), light, parent=S["cap"])
        q = P_("cook", (.98, Y - .40, 1.175)); q.add(lathe([(0, 0), (.28, 0), (.31, .04), (.31, .34), (0, .34)], "z", 48), light); q.add(lathe([(.325, .34), (.325, .39), (.22, .44), (0, .46)], "z", 48), steel); q.add(rod((-.30, 0, .37), (-.72, -.04, .38), .04, 12), dark, smooth=True); S["wt"] = empty("wt", q.e, (0, 0, .46)); q.add(cyl(.05, .13, "z", 20, at=(0, 0, .07)), dark, parent=S["wt"])
        # a strip of two metals between a clamp and a contact
        q = P_("rig", (0, Y, 1.175)); q.add(box(1.9, .36, .06, .01, at=(0, 0, .03)), c["wood2"]); q.add(box(.16, .22, .66, .015, at=(-.72, 0, .36)), dark); q.add(cyl(.035, .52, "z", 14, at=(.62, 0, .32)), copper); q.add(ball(.055, (.62, 0, .60), sub=3), copper, smooth=True); q.add(box(.22, .22, .10, .01, at=(.62, 0, .10)), dark)
        q.add(tube([Vector(p) for p in ((-.80, 0, .66), (-1.02, 0, .66), (-1.02, 0, 1.36), (-.16, 0, 1.36))], .024, 8), red, smooth=True); q.add(tube([Vector(p) for p in ((.16, 0, 1.36), (1.02, 0, 1.36), (1.02, 0, .12), (.62, 0, .12))], .024, 8), blue, smooth=True); q.add(coil(.17, .06, 6, .014), S["heat"][3], at=(0, 0, 1.36), smooth=True)
        S["st"] = []
        for m, z in ((brass, .672), (steel, .712)):
            b = bmesh.new(); n = 30; rows = [[b.verts.new((-.66 + 1.32 * i / n, y, z + h)) for y, h in ((-.085, -.02), (.085, -.02), (.085, .02), (-.085, .02))] for i in range(n + 1)]; b.faces.new(rows[0]); b.faces.new(rows[-1]); [b.faces.new((u[j], v[j], v[(j + 1) % 4], u[(j + 1) % 4])) for u, v in zip(rows, rows[1:]) for j in range(4)]; bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); q2 = P_("m%d" % len(S["st"]), (0, Y, 1.175)); o = q2.add(b, m); o.shape_key_add(name="a"); k = o.shape_key_add(name="b")
            for p in k.data: p.co.z += .20 * (p.co.x + .66) ** 2
            S["st"].append(k)
        self.mechanic((-1.68, Y + .95, 1.0))

    def motion(self):
        w, q = self.w, self.q; h0 = w("tank", "heats") - .2; o1 = w("pipes", "tap"); self.fill0 = w("tank", "fill") - .1
        self.LV = q(self.fill0, self.fill0 + 1.7); self.HOT = .70 * q(h0 + .3, w("pipes") + .3) - .30 * q(o1 + .3, w("foam") - .1) + .60 * q(w("foam"), w("foam", "sweater")) - .35 * q(w("end", "warm"), w("end2")); self.h0, self.o1 = h0, o1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, ta, st, va, en, fin = w("coil") - .15, w("tank") - .1, w("strip") - .1, w("valve") - .1, w("end") - .1, w("end2", "just") - .15; tease = t < b0; first = b0 <= t < ta; tank = tease or ta <= t < st or va <= t < fin; strip = st <= t < va; done = t >= fin
        for a, z in ((b0, 2.1), (ta, 2.0), (st, 2.1), (va, 2.1), (fin, 2.1)): self.puff((0, Y - .8, z), a, 1.7, 16)
        cur = w("coil", "current") - .1; swt = ramp(t, cur, cur + .15) if first else 0
        # the coil and its coat
        for k in ("coil", "hold"): S[k].pop(t, w("coil", "coil") - .3 if first else fin + .05) if first or (done and k == "coil") else S[k].show(0)
        if done: S["coil"].e.rotation_euler.z = .10 * math.sin(1.5 * t)
        hot = ramp(t, w("coil", "red") - .9, w("coil", "red") + .1) * (1 - ramp(t, w("coat"), w("coat", "dangerous"))) + ramp(t, w("coat", "passes") - .5, w("coat", "passes")) if first else 0; S["lever"].rotation_euler.y = -.55 * (1 - swt)
        tc, pw = w("coat", "tube") - .25, w("coat", "powder") - .45; [S[k].pop(t, a) if first else S[k].show(0) for k, a in (("sheath", tc), ("powder", pw))]; S["sheath"].e.location.x = 1.3 * (1 - ramp(t, tc + .1, tc + .6)); S["powder"].e.location.x = 0
        tw = w("coil", "toaster") - .45; self.between(S["toast"], t, (tw, w("coat") - .05)) if first else S["toast"].show(0); u = t - w("coil", "same"); S["bread"].location.z = 0 if u < 0 else .20 + .10 * math.exp(-5 * u) * math.cos(16 * u)
        if first and swt > .9:
            F["dot"] += along([(-1.10, Y - .03, CZ), (-CL, Y - .13, CZ)], 4, t, .8, 1.0) + along([(-CL, Y - .13, CZ + .02), (CL, Y - .13, CZ + .02)], 11, t, .30 if t < tc else .001, 1.0 if t < tc else 0) + along([(CL, Y - .13, CZ), (1.10, Y - .03, CZ)], 4, t, .8, 1.0)
        if hot > .3: tcl = t > tc; F["warm"] += [((CL * 1.2 * math.sin(i * i * 1.3), Y - .15 - .05 * math.sin(i), CZ + .16 + .75 * u), 1.3 * math.sin(P * u) * hot, (0, 0, 0)) for i in range(34) for u in [(t * .7 + i * .618) % 1]]
        dg = w("coat", "dangerous"); 
        if first and w("coat") < t < tc: u = (t - w("coat")) * 1.4; F["cool"] += [((.5 * math.sin(i * 2.7), Y - .12, CZ + 1.1 - 1.0 * ((u + i * .37) % 1)), 1.4, (0, 0, 0)) for i in range(14)]
        if first and dg - .3 < t < dg + .6: r = random.Random(int(t * 24)); F["spark"] += [((r.uniform(-.6, .6), Y - .25, CZ + r.uniform(-.25, .35)), (r.uniform(.8, 2.0), 1.6, 1.6), (0, r.random() * 3, r.random())) for _ in range(26)]
        # the tank
        S["tank"].show(1) if tease else S["tank"].pop(t, ta + .05 if t < st else va) if tank else S["tank"].show(0); pop = lambda k, on: S[k].show(0) if not tank else S[k].show(1) if tease or t >= va else S[k].pop(t, on)
        pop("elem", w("tank", "tank") + .1); pop("inp", w("pipes", "bottom") - .5); pop("out", w("pipes", "top") - .5); pop("bucket", w("pipes", "top") - .1); pop("foam", w("foam", "foam") - .35); pop("shell", w("foam", "foam") + .15)
        lv = .92 if tease or t >= st else .92 * self.at(self.LV, t); H = .75 if tease else self.at(self.HOT, t) if t < va else 1.0 if t < en else self.at(self.HOT, t); n = lv * N
        for i, o in enumerate(S["sl"]):
            o.hide_render = i >= n - .02; dep = 1 - (i + .5) / N; x = max(0, min(1, (H * 1.25 - dep) / .25 + 0)); o.data.materials[0] = S["wm"][int(round(x * (len(WARM) - 1)))]
        cb = max(0, min(1, (H * 1.25 - 1) / .25)); S["bot"].data.materials[0] = S["wm"][int(round(cb * 6))]; ct = max(0, min(1, (H * 1.25 - (1 - min(1, n / N))) / .25)); S["top"].data.materials[0] = S["wm"][int(round(ct * 6))]; ztop = B0 + .07 + DZ * math.ceil(n - .02); S["top"].location.z = ztop; S["top"].hide_render = S["bot"].hide_render = lv < .02
        el = hot if first else 1 if tease else ramp(t, self.h0 - .6, self.h0) if t < st else 1 if va <= t < en else ramp(t, w("end", "switch"), w("end", "switch") + .6) if t < fin else 0; m = S["heat"][min(4, int(el * 4.4))]; [o.data.materials.__setitem__(0, m) for o in S["wire"]]
        if tank and self.fill0 < t < self.fill0 + 1.7: F["cool"] += along([(-.30, Y - .12, B1 + .02), (-.30, Y - .12, ztop)], 20, t, 2.4, 1.4)
        front = ta <= t and tank and t < en + .4
        if (tease or front and t > self.h0) and lv > .5:
            loop = [(-.02, .50), (.02, 1.40), (.26, 1.44), (.42, 1.30), (.44, .55), (.28, .24)]; g = 1 if tease else ramp(t, self.h0, self.h0 + .6); sk = 1 if tease else ramp(t, w("tank", "sinks") - .5, w("tank", "sinks")) * (1 - ramp(H, .80, .95)); pts = [Vector(p) for p in loop]; d = [0]
            for a, b in zip(pts, pts[1:]): d.append(d[-1] + (b - a).length)
            for s in (-1, 1):
                for i in range(16):
                    x = ((i + .5 * (s > 0)) / 16 * d[-1] + t * .55) % d[-1]; j = max(k for k in range(len(d) - 1) if d[k] <= x); p = pts[j].lerp(pts[j + 1], (x - d[j]) / (d[j + 1] - d[j])); up = x < d[2] + .05; F["warm" if up else "cool"].append(((s * p.x, Y - .20, B0 + p.y), 1.5 * (g if up else sk * g), (0, 0, 0)))
        # tap open: cold in, hot out into the bucket
        oa = self.o1 - .05; run = 1 if tease else (ramp(t, oa, oa + .3) * (1 - ramp(t, w("foam") - .2, w("foam")))) if t < en else ramp(t, w("end", "warm") - .5, w("end", "warm") - .2) if t < fin else 0; S["tap"].rotation_euler.z = 1.5 * run
        fb = .30 if tease else .32 * ramp(t, oa + .3, w("foam")) if t < en else .32 + .08 * ramp(t, w("end", "warm"), fin); S["bw"].location.z = .04 + fb; S["bw"].hide_render = fb < .01; S["bw"].scale = (.80 + .5 * fb,) * 2 + (1,)
        if run > .5 and tank:
            F["warm"] += along([(1.08, Y - .34, 2.10), (1.08, Y - .34, 1.24 + fb)], 16, t, 2.0, 1.35); F["steam"] += [((1.08 + .14 * math.sin(i * 2.2), Y - .40, 1.62 + .7 * u), .8 * math.sin(P * u), (0, 0, i)) for i in range(9) for u in [(t * .45 + i / 9) % 1]]
            if not (en <= t): F["cool"] += along([(-1.48, Y - .075, B0 + .19), (-.35, Y - .15, B0 + .19)], 11, t, .9, 1.2)
            F["dot"] += along([(R, Y - .075, B1 - .16), (1.0, Y - .075, B1 - .16), (1.08, Y - .075, B1 - .26), (1.08, Y - .075, 2.40)], 9, t, .9, 1.1) if t < en else []
        # heat slips out, the foam keeps it in
        sl = w("foam", "slips") - .3
        if sl < t < w("foam", "sweater") + 1.2:
            k = ramp(t, sl, sl + .4); kp = ramp(t, w("foam", "foam") - .3, w("foam", "foam") + .1); F["warm"] += [((s * (R + .05 + (.62 * (1 - kp)) * u), Y - .06, B0 + .45 + 1.15 * ((i * .618) % 1)), 1.7 * math.sin(P * min(1, u + .1)) * k * (1 - kp), (0, 0, 0)) for i in range(18) for s in (-1, 1) for u in [(t * .8 + i * .37) % 1]] if kp < 1 else []
        # two metals
        S["rig"].pop(t, st + .02) if strip else S["rig"].show(0); [S[k].pop(t, w("strip", "two") - .25 + d) if strip else S[k].show(0) for k, d in (("m0", 0), ("m1", .25))]; co = w("strip", "cuts") - .15; h1 = w("strip", "hot") - .3; bd = .16 * ramp(t, h1 + .5, co) + .84 * ramp(t, co, co + .35)
        for k, d in zip(("m0", "m1"), (-.0, .0)): S[k].e.location.z = 1.175 + .55 * (1 - ramp(t, w("strip", "two") + (0 if k == "m0" else .3), w("strip", "two") + (.4 if k == "m0" else .7)))
        for k in S["st"]: k.value = max(0, (bd - .16) / .84) if strip else 0
        if strip:
            z = 1.175; on = w("strip", "two") + .8
            if on < t < co + .05: F["dot"] += along([(-.70, Y - .10, z + .69), (.60, Y - .10, z + .69), (.62, Y - .06, z + .14), (1.02, Y - .03, z + .14), (1.02, Y - .03, z + 1.36), (-1.02, Y - .03, z + 1.36), (-1.02, Y - .03, z + .66), (-.72, Y - .03, z + .68)], 44, t, .8, 1.05)
            if h1 < t < va: F["warm"] += [((.55 * math.sin(i * i * 1.7), Y - .12, z + .14 + .48 * u), 1.6 * math.sin(P * u) * ramp(t, h1, h1 + .5), (0, 0, 0)) for i in range(30) for u in [(t * .9 + i * .618) % 1]]
            if 0 < t - co < .3: r = random.Random(int(t * 24)); F["spark"] += [((.62 + r.uniform(-.12, .12), Y - .1, z + .66 + r.uniform(-.06, .14)), (r.uniform(.6, 1.4), 1.3, 1.3), (0, r.random() * 3, 0)) for _ in range(12)]
        # pressure: the cooker and the valve
        vv = va <= t < fin; S["valve"].pop(t, w("valve", "valve") - .5) if vv else S["valve"].show(1 if tease else 0); ck = w("valve", "cooker") - .55; self.between(S["cook"], t, (ck, en - .05)) if vv else S["cook"].show(0)
        if vv and ck - .1 < t < en: S["bucket"].show(0)
        op = ramp(t, w("valve", "opens") - .1, w("valve", "opens") + .15) * (1 - ramp(t, en - .2, en)) if vv else 0; S["cap"].location.z = .36 + .13 * op + .02 * op * math.sin(t * 40); S["wt"].location.z = .46 + (.03 * abs(math.sin(t * 30)) if t > ck + .4 else 0)
        if op > .3: F["steam"] += [((-.24 + s * (.10 + .55 * u), Y, B1 + .50 + .30 * u), 1.1 * (1 - u) ** .5, (0, 0, i)) for i in range(7) for s in (-1, 1) for u in [(t * 1.3 + i / 7) % 1]]
        if vv and ck + .5 < t < en: F["steam"] += [((.98 + .10 * math.sin(i), Y - .4, 1.80 + .60 * u), .9 * math.sin(P * u), (0, 0, i)) for i in range(9) for u in [(t * 1.1 + i / 9) % 1]]
        sw = w("valve", "swells"); k = (ramp(t, sw - .2, sw + .8) * (1 - op)) if vv else 0
        if k > .1: F["warm"] += [((s * (.10 + .42 * u), Y - .22, B0 + .4 + 1.05 * ((i * .618) % 1)), 1.7 * k * math.sin(P * min(1, u + .15)), (0, 0, 0)) for i in range(14) for s in (-1, 1) for u in [(t * 1.6 + i * .41) % 1]]; S["tank"].e.scale = tuple(v * (1 + .006 * k * math.sin(t * 38)) for v in S["tank"].e.scale)
        # closed and switched on
        cl = w("end", "close") - .05; S["front"].show(1 if cl <= t < fin else 0); S["front"].e.location.y = Y - 1.2 * (1 - ramp(t, cl, cl + .45)); S["lamp"].data.materials[0] = S["lon"] if t > w("end", "switch") - .05 else S["loff"]
        self.moods(t, (.3, w("coat", "passes"), w("strip", "cuts") + .3, w("end", "warm")), (w("coat", "dangerous") - .2, w("strip")))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, ta, st, va, en, fin = w("coil") - .15, w("tank") - .1, w("strip") - .1, w("valve") - .1, w("end") - .1, w("end2", "just") - .15
        return [(-1, g(.9, -8.0, 2.9), g(.10, 0, 2.18), 44), (b0, g(.7, -7.6, 2.8), g(.10, 0, 2.18), 44), (b0 + .04, g(.7, -6.4, 2.7), g(0, 0, 1.82), 45), (w("coil", "squeeze"), g(.4, -5.4, 2.4), g(0, 0, 1.86), 45), (w("coil", "toaster") - .6, g(.4, -5.4, 2.4), g(0, 0, 1.86), 45), (w("coil", "toaster"), g(.7, -6.0, 2.6), g(.12, 0, 1.76), 45), (w("coat"), g(.6, -6.2, 2.5), g(.05, 0, 1.85), 45), (w("coat", "tube") + .5, g(.5, -5.4, 2.4), g(0, 0, 1.86), 45), (ta, g(.2, -4.9, 2.3), g(0, 0, 1.88), 45),
                (ta + .04, g(.7, -6.8, 2.9), g(0, 0, 2.18), 45), (w("tank", "heats") - .3, g(.5, -5.8, 2.6), g(0, 0, 2.18), 45), (w("pipes") - .1, g(.3, -5.6, 2.5), g(0, 0, 2.18), 45), (w("pipes", "bottom"), g(.4, -7.4, 2.8), g(.02, 0, 2.16), 45), (w("foam"), g(.8, -7.4, 2.7), g(.05, 0, 2.16), 45), (st, g(.5, -7.0, 2.9), g(.0, 0, 2.22), 45),
                (st + .04, g(.5, -6.2, 2.6), g(0, 0, 1.90), 45), (w("strip", "hot"), g(.4, -5.4, 2.4), g(0, 0, 1.88), 45), (va, g(.2, -5.2, 2.3), g(0, 0, 1.88), 45), (va + .04, g(.4, -7.4, 2.8), g(.06, 0, 2.26), 45), (w("valve", "opens"), g(.2, -6.9, 2.9), g(.04, 0, 2.38), 45), (en, g(.3, -7.2, 2.9), g(.05, 0, 2.30), 45), (w("end", "warm"), g(.9, -7.6, 2.8), g(.12, 0, 2.14), 45), (fin, g(1.0, -7.2, 2.7), g(.14, 0, 2.10), 45), (fin + .04, g(.5, -5.8, 2.5), g(0, 0, 1.78), 45), (self.end + 2, g(.1, -4.6, 2.3), g(0, 0, 1.80), 45)]
