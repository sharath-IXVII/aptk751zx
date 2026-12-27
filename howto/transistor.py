"""The transistor: sand, a silicon crystal, two pinches, a sandwich of three layers with a battery and a bulb, a water tap, a loud voice, a phone full of switches."""
from kit import *

Y, Z = -7.5, 1.78; HT = .27                       # the sandwich over the bench; half its height
XL, XM, XR = -.60, 0, .60; WN, WP = .86, .30      # middle of each layer, width of the outer and the thin one
TOP, SIDE = 2.86, 1.30


def tapwheel():
    b = ringm(.17, .135, .05, "z", 28); box(.30, .035, .035, 0, bm=b); box(.035, .30, .035, 0, bm=b); return b


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "wind", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, wood, blue, red, orange = (c[k] for k in "iron dark steel light brass white wood blue red orange".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        si, atom, bond = mat(["#5d6f84", "#71869c", "#8aa0b5"], "metal"), mat("#c3d0dc"), mat("#465768"); nm, pm = mat(["#2f78b8", "#3d8fd3", "#58a6e4"]), mat(["#c9583f", "#e0694c", "#ee8060"]); S["onm"], S["offm"] = mat("#fff0a0", glow=1.35), mat("#b9c4c6")
        def lattice(q, x0, w):   # atoms on the front, joined by bonds
            n = max(2, round(w / .17)); xs = [x0 - w / 2 + w * (i + .5) / n for i in range(n)]; zs = [-.17, 0, .17]; y = -.275; b, g = bmesh.new(), bmesh.new()
            for z in zs: rod((xs[0], y, z), (xs[-1], y, z), .011, 6, bm=g)
            for x in xs: rod((x, y, zs[0]), (x, y, zs[-1]), .011, 6, bm=g); [ball(.030, (x, y - .005, z), bm=b, sub=2) for z in zs]
            q.add(g, bond); q.add(b, atom, smooth=True)
        # sand and the crystal
        q = P_("sand", (0, Y, 1.175)); r = random.Random(2); b = lathe([(.72, 0), (.60, .10), (.40, .28), (.18, .43), (.05, .49), (0, .50)], "z", 40)
        for v in b.verts: v.co += Vector((r.gauss(0, .012), r.gauss(0, .012), r.gauss(0, .010) if v.co.z > .02 else 0))
        q.add(b, mat(["#c99a55", "#e0b46c", "#f0cb8a"], "ground", 14), smooth=True); g = [bmesh.new(), bmesh.new()]
        for i in range(150): a, d = r.random() * TAU, .92 * r.random() ** .5; h = max(0, .50 * (1 - d / .70)); ball(r.uniform(.010, .020), (d * math.cos(a), d * math.sin(a) * .8, h + .008), bm=g[i % 2], sub=1)
        q.add(g[0], mat("#fff2d0")); q.add(g[1], mat("#9a6d35"))
        q = P_("crystal", (0, Y, 1.17)); q.add(lathe([(0, 0), (.30, 0), (.33, .04), (.33, .72), (.27, .84), (.10, 1.0), (.06, 1.12), (.06, 1.24), (0, 1.24)], "z", 40), si, smooth=False); q.add(box(.035, .012, .52, 0), light, at=(-.15, -.300, .42))
        q = P_("block", (0, Y, Z)); q.add(box(1.30, .54, 2 * HT, .02), si); lattice(q, 0, 1.24)
        # the stand under it, two single pieces, the shakers
        q = P_("stand", (0, Y, 0)); [q.add(box(.10, .40, Z - HT - 1.175, .01, at=(x, 0, 1.175 + (Z - HT - 1.175) / 2)), c["wood2"]) for x in (-.62, .62)]
        for k, m, x in (("pn", nm, -.58), ("pp", pm, .58)): q = P_(k, (x, Y, Z)); q.add(box(.80, .54, 2 * HT, .02), m); lattice(q, 0, .74)
        def shaker(q, m): q.add(cyl(.13, .34, "z", 28), m); q.add(lathe([(.135, 0), (.135, .05), (.09, .13), (0, .15)], "z", 28, at=(0, 0, .17)), light); [q.add(ball(.014, (.05 * math.cos(a), .05 * math.sin(a), .315), sub=1), dark) for a in np.arange(5) * TAU / 5]; q.add(box(.16, .012, .16, .004, at=(0, -.13, 0)), white)
        shaker(P_("shn"), orange); shaker(P_("shp"), mat("#4f9b45")); hole = mat("#ffffff", glow=1.1); seat = lambda q, x, z: q.add(ringm(.056, .036, .02, "y", 24), hole, at=(x, -.315, z)); q = P_("seats1", (.58, Y, Z)); [seat(q, x, z) for x, z in ((-.25, .10), (-.02, -.09), (.22, .10), (.24, -.17), (-.24, -.18), (.03, .19))]
        # the sandwich
        S["sw"] = empty("sw", None, (0, Y, Z))
        for k, m, x, wd in (("L", nm, XL, WN), ("M", pm, XM, WP), ("R", nm, XR, WN)): q = P_(k, (x, 0, 0), S["sw"]); q.add(box(wd, .54, 2 * HT, .02), m); lattice(q, 0, wd - .06)
        q = P_("seats2", (0, 0, 0), S["sw"]); [seat(q, x, z) for x, z in ((-.06, .17), (.07, .06), (-.06, -.06), (.06, -.17))]; [P_(k, (x, 0, 0), S["sw"]).add(box(.05, .40, .40, .01), light) for k, x in (("cl", -1.055), ("cr", 1.055))]
        # battery, bulb, wires, and a button with a small cell for the middle layer
        V_ = lambda *p: [Vector((x, Y, z)) for x, z in p]; q = P_("wires"); [q.add(tube(p, .026, 10), red if i else blue, smooth=True) for i, p in enumerate((V_((-1.07, Z), (-SIDE, Z), (-SIDE, TOP), (-.72, TOP)), V_((-.02, TOP), (.32, TOP)), V_((.68, TOP), (SIDE, TOP), (SIDE, Z), (1.07, Z))))]
        q = P_("wiresB"); zz = 1.26; [q.add(tube(p, .026, 10), red if i else blue, smooth=True) for i, p in enumerate((V_((-.24, zz), (-SIDE, zz), (-SIDE, TOP), (-.72, TOP)), V_((-.02, TOP), (.32, TOP)), V_((.68, TOP), (SIDE, TOP), (SIDE, zz), (.24, zz))))]
        q = P_("battery", (-.37, Y, TOP)); q.add(cyl(.16, .46, "x", 32, at=(-.08, 0, 0)), dark); q.add(cyl(.162, .16, "x", 32, at=(.22, 0, 0)), orange); q.add(cyl(.06, .06, "x", 20, at=(.32, 0, 0)), light); q.add(cyl(.10, .03, "x", 20, at=(-.32, 0, 0)), light); [q.add(box(*s, 0), white, at=(.22, -.165, 0)) for s in ((.10, .01, .025), (.025, .01, .10))]; q.add(box(.10, .01, .025, 0), white, at=(-.20, -.165, 0))
        q = P_("bulb", (.50, Y, TOP)); q.add(cyl(.10, .20, "z", 24, at=(0, 0, .02)), brass); q.add(box(.40, .30, .06, .01, at=(0, 0, -.10)), c["wood2"]); [q.add(ringm(.108, .09, .02, "z", 24, at=(0, 0, z)), iron) for z in (-.02, .04, .10)]; S["glass"] = q.add(lathe([(.07, .12), (.09, .18), (.18, .32), (.195, .42), (.16, .53), (.08, .59), (0, .60)], "z", 32), S["offm"], smooth=True)
        q = P_("rays", (.50, Y - .02, TOP + .40)); [q.add(rod((.27 * math.cos(a), 0, .27 * math.sin(a)), (.40 * math.cos(a), 0, .40 * math.sin(a)), .022, 8), mat("#ffe14a", glow=1.3)) for a in np.arange(9) * TAU / 11 - .45]
        q = P_("base"); q.add(tube([Vector((0, Y - .30, Z - HT + .04)), Vector((0, Y - .36, Z - HT - .10)), Vector((0, Y - .42, 1.215)), Vector((.40, Y - .50, 1.215))], .018, 8), mat("#4fc36a"), smooth=True); q.add(box(.36, .22, .07, .01, at=(.58, Y - .50, 1.21)), dark); S["press"] = q.add(cyl(.075, .08, "z", 24), red, at=(.58, Y - .50, 1.27))
        # the finished thing: three legs, black coat
        q = P_("legs", (0, Y, 0)); [q.add(box(.055, .055, .80, .008), light, at=(x, 0, 1.58)) for x in (-.24, 0, .24)]; q = P_("coat", (0, Y, 2.12)); blk = mat("#2b2e35"); b = bmesh.new(); pts = [(.46 * math.cos(a), .46 * math.sin(a)) for a in np.linspace(-.55, P + .55, 30)]; lo, hi = ([b.verts.new((x, y, z)) for x, y in pts] for z in (-.36, .44)); b.faces.new(lo); b.faces.new(hi)
        for i in range(30): j = (i + 1) % 30; b.faces.new((lo[i], lo[j], hi[j], hi[i]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); q.add(b, blk); [q.add(box(*s, 0), white, at=(x, -.245, z)) for s, x, z in (((.34, .008, .035), 0, .20), ((.24, .008, .035), 0, .10), ((.30, .008, .035), 0, 0))]
        # a water tap over a bucket
        q = P_("tap", (-.10, Y - .5, 2.35)); q.add(rod((-1.3, 0, 0), (0, 0, 0), .085, 18), brass, smooth=True); q.add(ball(.15), brass, smooth=True); q.add(tube([Vector((0, 0, 0)), Vector((.24, 0, 0)), Vector((.36, 0, -.05)), Vector((.40, 0, -.16)), Vector((.40, 0, -.30))], .075, 16), brass, smooth=True); q.add(cyl(.05, .22, "z", 16, at=(0, 0, .20)), light); S["tw"] = empty("tw", q.e, (0, 0, .33)); q.add(tapwheel(), red, parent=S["tw"])
        q = P_("bucket", (.30, Y - .5, 1.175)); q.add(lathe([(0, .02), (.20, .02), (.27, .50), (.30, .50), (.225, 0), (0, 0)], "z", 36), blue); q.add(cyl(.255, .02, "z", 36, at=(0, 0, .42)), mat(["#2a8fd0", "#57bdf2"], glow=.9))
        q = P_("fing", (-.10, Y - .72, 2.70)); hand(q, 1, mat("#8a5636"), c["navy"]); q.e.scale = (.7,) * 3
        # a small voice in, a loud voice out
        q = P_("mic", (-1.02, Y - .2, 1.175)); q.add(cyl(.18, .05, "z", 28, at=(0, 0, .025)), dark); q.add(rod((0, 0, .04), (0, 0, .62), .022, 10), light); q.add(rod((-.03, 0, .60), (.06, 0, .82), .06, 18), iron, smooth=True); q.add(ball(.115, (.09, 0, .90), sub=3), steel, smooth=True); q.add(ringm(.122, .10, .035, "z", 28, at=(.09, 0, .88)), dark)
        q = P_("spk", (.86, Y, 1.175)); q.add(box(.92, .60, 1.42, .03, at=(0, 0, .71)), c["wood2"]); q.add(box(.84, .02, 1.34, .02, at=(0, -.31, .71)), dark); S["cone"] = empty("cone", q.e, (0, -.32, .50)); q.add(lathe([(.34, 0), (.30, -.03), (.12, .06), (.10, .04), (0, -.0)], "y", 40), iron, parent=S["cone"]); q.add(ball(.10, sq=(1, .5, 1)), light, parent=S["cone"], smooth=True); q.add(ringm(.37, .32, .04, "y", 44, at=(0, -.32, .50)), light); q.add(ringm(.17, .13, .04, "y", 32, at=(0, -.32, 1.14)), light); q.add(ball(.09, (0, -.32, 1.14), (1, .5, 1)), steel, smooth=True)
        S["rin"] = []
        for i in range(3): q = Part(None); S["rin"].append(q); q.add(ringm(.40, .365, .012, "y", 48), mat("#ffe14a", glow=1.2))
        # on and off, the phone, a hair
        q = P_("phone", (0, Y - 1.2, 1.95)); q.add(box(1.06, .10, 1.86, .05), dark); q.add(box(.96, .02, 1.72, .02, at=(0, -.05, 0)), mat("#10151f")); q.add(cyl(.03, .012, "y", 16, at=(0, -.062, .80)), iron); S["cell"] = []; on, of = mat("#ffe14a", glow=1.2), mat("#27506e", glow=.9)
        for j in range(13):
            for i in range(8): S["cell"].append([q.add(box(.088, .012, .088, .006), m, at=(-.40 + .1145 * i, -.066, -.76 + .1145 * j)) for m in (on, of)])
        for k, x in (("one", -.42), ("zero", .42)): q = P_(k, (x, Y - 1.2, 2.0)); q.add(box(.66, .10, .86, .04), mat("#27506e") if k == "zero" else mat("#ffc62e", glow=1.1)); q.add(*( (ringm(.17, .10, .05, "y", 36), white) if k == "zero" else (box(.09, .05, .46, .01), dark)), at=(0, -.07, 0)); k == "zero" and [setattr(q.o[-1], "scale", (1, 1, 1.45))]; k == "one" and q.add(box(.15, .05, .08, .01), dark, at=(-.06, -.07, .17), rot=(0, -.6, 0))
        q = P_("hair", (0, Y - 1.2, 1.75)); b = cyl(.36, 3.4, "x", 40); q.add(b, mat(["#2c1c14", "#3b261b", "#4a3022"]), smooth=True); [q.add(lathe([(.362, -.01), (.374, .05), (.362, .06)], "x", 40, at=(x, 0, 0), a0=0, a1=TAU), mat("#4a3022")) for x in np.arange(-1.6, 1.7, .32)]; g = [bmesh.new(), bmesh.new()]
        for i in range(40): a = -P * .46 + P * .92 * i / 39; [box(.030, .026, .022, 0, bm=g[i % 2], at=(x, -.385 * math.cos(a), .385 * math.sin(a))) for x in (-.05, 0, .05)]
        q.add(g[0], on); q.add(g[1], mat("#58a6e4", glow=1))
        self.mechanic((-1.72, Y + 1.0, 1.0))

    def motion(self): pass

    def wander(self, x0, w, n, t, seed, press=0):
        """Electrons walking about inside a layer; press pushes them against its right side."""
        r = random.Random(seed); out = []
        for i in range(n): a, b, f, g = r.uniform(1.2, 2.6), r.uniform(1.1, 2.4), r.random() * TAU, r.random() * TAU; u = .5 + .5 * math.sin(a * t + f); u = lerp(u, .80 + .20 * abs(math.sin(4.2 * t + f)), press); out.append(((x0 - w / 2 + .06 + (w - .12) * u, Y - .335, Z + (HT - .06) * math.sin(b * t + g)), 1.35, (0, 0, 0)))
        return out

    def light(self, t, k):
        S = self.S; S["glass"].data.materials[0] = S["onm"] if k > .5 else S["offm"]; S["rays"].show(k * (1 + .07 * math.sin(t * 23)) if k > .05 else 0)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, tap, use, ph, end, fin = w("sand") - .15, w("tap") - .05, w("use") - .05, w("phone") - .05, w("end") - .1, w("end2", "just") - .15; tease, done = t < b0, t >= fin; cry, si, wich, stop = w("sand", "crystal") - .35, w("sand", "silicon") - .25, w("wich") - .05, w("stop") - .05
        mix = w("mix") + .1; self.puff((0, Y - .7, 2.0), b0, 1.8, 18); self.puff((0, Y - .4, 1.6), cry, 1.1, 14); self.puff((0, Y - .4, 1.8), si, 1.2, 14); self.puff((0, Y - .4, 1.8), mix, 1.1, 12); self.puff((0, Y - .9, 2.0), fin, 1.8, 18)
        S["bench"].show(0 if ph <= t < end else 1); B = lambda k, *s: self.between(S[k], t, *s); on = lambda k, a, b: S[k].show(1) if tease else B(k, (a, b))
        B("sand", (w("sand", "sand") - .4, cry), (fin + .03, 1e9)); B("crystal", (cry + .05, si)); B("block", (si + .05, mix)); B("stand", (si, tap), (end, w("end", "legs") - .15)); n0 = w("mix", "another") - .3
        B("pn", (mix + .05, wich)); B("pp", (n0, wich)); a = w("mix", "phosphorus") - .3; b = w("mix", "boron") - .3; B("shn", (a, w("mix", "electrons") + .3)); B("shp", (b, w("mix", "seats") + .3)); B("seats1", (w("mix", "seats") - .3, wich))
        for k, x, u in (("shn", -.58, a), ("shp", .58, b)): tl = ramp(t, u + .15, u + .45); S[k].e.location = (x - .22 * tl, Y - .1, 2.62); S[k].e.rotation_euler.y = 2.3 * tl + .22 * tl * math.sin(t * 26)
        for x, u, v, c_ in ((-.58, a, w("mix", "electrons") + .2, "dot"), (.58, b, w("mix", "seats") + .2, "cool")):
            if u + .4 < t < v: F[c_] += along([(x - .02, Y - .20, 2.42), (x, Y - .22, Z + HT)], 9, t, 1.1, .8)
        # electricity that cannot get through
        p0 = w("pass") + .2
        if p0 < t < mix:
            for i in range(14): u = (t * .8 + i / 14) % 1; k = min(1, u / .6); F["dot"].append(((-1.45 + .75 * k - .25 * max(0, u - .6), Y - .30, Z + .20 * math.sin(i * 2.4) - .9 * max(0, u - .6) ** 2 * 4), 1.5 * math.sin(P * min(1, u * 1.02)) ** .4, (0, 0, 0)))
        if w("mix", "electrons") - .2 < t < wich: F["dot"] += [(q[0], q[1] * ramp(t, w("mix", "electrons") - .2, w("mix", "electrons") + .3), q[2]) for q in self.wander(-.58, .80, 10, t, 5)]
        # the sandwich comes together
        inn = wich <= t < tap; again = end <= t < w("end", "coat") + .1; bo, mi = w("wich", "both") - .3, w("wich", "middle") - .6; gap = .22 * (1 - ramp(t, w("wich", "middle") - .1, w("wich", "middle") + .25)) if inn else 0
        for k, u in (("L", bo), ("R", bo + .12), ("M", mi), ("seats2", mi + .1)): S[k].pop(t, u) if inn else S[k].show(1 if again else 0)
        S["L"].e.location.x, S["R"].e.location.x = XL - gap, XR + gap; k = ramp(t, end + .1, w("end", "legs")) if again else 0; S["sw"].scale = (lerp(1, .40, k),) * 3; S["sw"].location = (0, Y, lerp(Z, 2.10, k)); S["seats2"].show(0) if again and k > .1 else None
        lit_ = w("gate", "opens") - .1; tn = w("gate", "tiny") - .1
        for k, u in (("battery", w("stop", "battery") - .3), ("bulb", w("stop", "bulb") - .3), ("wires", w("stop", "battery") - .1), ("cl", w("stop", "battery") - .2), ("cr", w("stop", "battery") - .2)): S[k].pop(t, u) if inn else S[k].show(1 if tease and k in ("battery", "bulb") else 0)
        S["wiresB"].show(1 if tease else 0); S["base"].pop(t, w("gate") - .1) if inn else S["base"].show(0); S["press"].location.z = 1.27 - .035 * ramp(t, tn, tn + .12)
        blink = 1 if tease else ramp(t, lit_, lit_ + .25) if inn else 0; self.light(t, blink)
        if inn and t > bo + .4:
            open_ = ramp(t, lit_, lit_ + .2); run = ramp(t, w("stop", "run") - .1, w("stop", "run") + .3) * (1 - open_); sq = [((x - gap * (1 if j == 0 else -1), y, z), s, r_) for j, (x0, sd) in enumerate(((XL, 3), (XR, 8))) for (x, y, z), s, r_ in self.wander(x0, WN, 11, t, sd, run if j == 0 else 0)]; F["dot"] += sq if open_ < .5 else sq[::3]
            if open_ >= .5: y = Y - .34; F["dot"] += along([(-SIDE, Y - .05, TOP), (-SIDE, Y - .05, Z), (-1.05, y, Z), (1.05, y, Z), (SIDE, Y - .05, Z), (SIDE, Y - .05, TOP), (.70, Y - .05, TOP)], 34, t, 1.5, 1.35); F["dot"] += along([(-1.0, y, Z + .13), (1.0, y, Z + .13)], 9, t, 1.5, 1.3); F["dot"] += along([(-1.0, y, Z - .13), (1.0, y, Z - .13)], 9, t + .2, 1.5, 1.3)
            if w("stop", "stops") - .2 < t < w("gate"): u = ((t - w("stop", "stops") + .2) * 2.2) % 1; F["spark"] += [((-.16 + .05 * u, Y - .40, Z + .20 * math.sin(i * 1.9)), (1.3 * (1 - u), 1, 1), (0, i, 0)) for i in range(7)]
            if t > tn: F["cool"] += along([(.40, Y - .52, 1.25), (0, Y - .46, 1.25), (0, Y - .39, Z - HT - .10), (0, Y - .35, Z - .05)], 6, t, .6, 1.0)
        # the tap
        ti = tap <= t < use; tu = w("tap", "turn") - .1; [S[k].pop(t, tap + .05 * i) if ti else S[k].show(0) for i, k in enumerate(("tap", "bucket"))]; self.between(S["fing"], t, (tu - .45, use)); fl = ramp(t, tu + .1, tu + .8) if ti else 0; S["tw"].rotation_euler.z = 1.9 * ramp(t, tu, tu + .8); S["fing"].e.location = (.17 * math.cos(-1.9 + 1.0 * fl) - .10, Y - .52 + .17 * math.sin(-1.9 + 1.0 * fl) - .10, 2.95); S["fing"].e.rotation_euler = (P * .93, 0, P / 2 + .5 * fl)
        if fl > .05: F["cool"] += [((.30 + .05 * math.sin(i * i * 1.7) * fl, Y - .52 + .05 * math.cos(i * i * 1.7) * fl, 2.04 - .46 * u ** 1.4), 1.9 * fl, (0, 0, 0)) for i in range(int(70 * fl) + 4) for u in [(t * 2.6 + i * .618) % 1]]; F["cool"] += [((.30 + .20 * math.cos(i * 2.1) * u, Y - .72, 1.62 + .30 * u - .5 * u * u), 1.2 * (1 - u) * fl, (0, 0, 0)) for i in range(12) for u in [(t * 2 + i / 12) % 1]]
        # microphone, transistor, speaker
        us = use <= t < ph; vo, lo = w("use", "voice") - .35, w("use", "loud") - .1; [S[k].pop(t, use + .05) if us else S[k].show(0) for k in ("mic", "spk")]; loud = ramp(t, lo, lo + .3) if us else 0; S["cone"].location.y = -.32 - .05 * loud * math.sin(t * 40)
        for i, q in enumerate(S["rin"]):
            u = (t * 1.5 + i / 3) % 1; k = loud * (.9 + .75 * u) * (1 if u < .9 else (1 - u) * 10); q.show(k); q.e.location = (.86 - .25 * u, Y - .40 - .8 * u, 1.675)
        if us and t > vo:
            F["dot"] += [((-.88 + .50 * u, Y - .42, 1.98 + .035 * math.sin(26 * u - t * 20)), .62, (0, 0, 0)) for i in range(14) for u in [i / 13]]
            if loud > .1: F["warm"] += [((.10 + .42 * u, Y - .42, 1.72 + .17 * loud * math.sin(20 * u - t * 20)), 1.2, (0, 0, 0)) for i in range(16) for u in [i / 15]]
        lg = w("end", "legs") - .15; co = w("end", "coat") - .2
        for k, u in (("legs", lg), ("coat", co)): S[k].show(1) if tease else S[k].pop(t, use + .1) if us else S[k].pop(t, u, fin) if end <= t < fin else S[k].show(0)
        for k in ("legs", "coat"):
            S[k].e.location.x = -.16 if us else 0; q = .62 if us else 1; S[k].e.scale = tuple(v * q for v in S[k].e.scale); S[k].e.location.z = (0 if k == "legs" else 2.12) if q == 1 else (.46 if k == "legs" else 1.175 + (2.12 - 1.175) * .62)
        # one, zero, the phone, the hair
        pi = ph <= t < end; p1, hr = w("phone", "phone") - .35, w("phone", "hair") - 1.1; self.between(S["one"], t, (w("phone", "one") - .5, p1)); self.between(S["zero"], t, (w("phone", "zero") - .35, p1)); self.between(S["phone"], t, (p1, hr)); self.between(S["hair"], t, (hr + .1, end)); self.puff((0, Y - 1.5, 1.95), p1, 1.1, 12)
        fast = t > w("phone", "billions") - .2
        for i, (a_, b_) in enumerate(S["cell"]): k = (math.sin(i * 12.9898 + (int(t * 7 + i * .37) if fast else int(t * 2)) * 78.233) * 43758.5453) % 1 > .5; vis = p1 + .05 < t < hr + .15; a_.hide_render = not (vis and k); b_.hide_render = not (vis and not k)
        S["man"].show(0 if pi else 1); self.moods(t, (.3, w("gate", "opens"), w("end", "ready")), (w("pass", "pass") - .2, w("stop", "stops") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, tap, use, ph, end, fin = w("sand") - .15, w("tap") - .05, w("use") - .05, w("phone") - .05, w("end") - .1, w("end2", "just") - .15; wide = (g(.9, -8.9, 2.7), g(-.02, 0, 2.18), 45)
        return [(-1, g(1.3, -8.9, 2.6), g(-.02, 0, 2.15), 45), (b0, *wide), (b0 + .04, g(.9, -7.0, 2.7), g(0, 0, 1.75), 45), (w("sand", "crystal"), g(.7, -6.2, 2.6), g(0, 0, 1.85), 45), (w("pass"), g(.6, -6.0, 2.5), g(-.10, 0, 1.92), 45), (w("mix"), g(.6, -6.2, 2.5), g(-.10, 0, 1.95), 45), (w("mix", "phosphorus"), g(.0, -6.4, 2.6), g(-.12, 0, 2.08), 45), (w("mix", "another"), g(.4, -6.6, 2.6), g(.05, 0, 2.08), 45), (w("wich"), g(.6, -7.0, 2.5), g(.02, 0, 2.05), 45),
                (w("wich", "middle") + .3, g(.5, -6.6, 2.4), g(0, 0, 1.95), 45), (w("stop", "battery"), *wide), (w("stop", "run"), g(.4, -7.4, 2.4), g(-.02, 0, 2.12), 45), (w("stop", "stops") + .3, g(.2, -6.4, 2.2), g(-.05, 0, 1.98), 46), (w("gate", "tiny"), g(.5, -6.4, 2.4), g(.05, 0, 1.92), 46), (w("gate", "opens") + .1, g(.7, -8.2, 2.6), g(0, 0, 2.18), 45), (tap, g(.4, -7.8, 2.5), g(0, 0, 2.18), 45),
                (tap + .04, g(1.0, -7.2, 2.6), g(-.05, -.5, 2.08), 45), (w("tap", "flow"), g(.8, -6.4, 2.4), g(.05, -.5, 2.02), 45), (use, g(.7, -6.2, 2.4), g(.05, -.5, 2.0), 45), (use + .04, g(.5, -8.4, 2.6), g(-.02, 0, 2.0), 45), (w("use", "loud"), g(.4, -7.8, 2.4), g(.05, 0, 2.0), 45), (ph, g(.2, -7.6, 2.3), g(.1, 0, 2.0), 45),
                (ph + .04, g(.4, -7.2, 2.3), g(0, -1.2, 2.15), 45), (w("phone", "phone"), g(.4, -7.0, 2.3), g(0, -1.2, 2.12), 45), (w("phone", "billions") + .4, g(.2, -5.8, 2.2), g(0, -1.2, 2.05), 46), (w("phone", "hair") - 1.1, g(.1, -5.6, 2.2), g(0, -1.2, 2.05), 46), (w("phone", "hair") - 1.05, g(.7, -6.6, 2.4), g(0, -1.2, 1.95), 46), (end, g(.4, -5.4, 2.2), g(0, -1.2, 1.88), 46),
                (end + .04, g(.7, -6.8, 2.5), g(0, 0, 2.02), 45), (w("end", "ready"), g(1.0, -6.0, 2.4), g(0, 0, 2.05), 45), (fin, g(1.1, -5.9, 2.4), g(0, 0, 2.05), 45), (fin + .04, g(.8, -6.6, 2.6), g(0, 0, 1.70), 45), (self.end + 2, g(.5, -5.2, 2.3), g(0, 0, 1.62), 45)]
