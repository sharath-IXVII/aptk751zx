"""The diode: a crystal with two halves and a wall between them, a battery both ways, a cycle pump with a flap, a wave, four diodes round a phone, an LED, a street light."""
from kit import *

Y, Z = -7.5, 1.82; HW, HH = .92, .30               # the crystal over the bench: half width, half height
TOP, SIDE = 2.92, 1.30; FR = Y - .315              # front of the crystal
RX, RZ, CZ = 1.02, .86, 2.18                       # the ring of four: half width, half height, middle


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "spark")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, blue, red, orange, copper = (c[k] for k in "iron dark steel light brass white blue red orange copper".split()); S["bench"] = self.bench((0, Y), 1.4); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        si, atom, bond = mat(["#5d6f84", "#71869c", "#8aa0b5"], "metal"), mat("#c3d0dc"), mat("#465768"); nm, pm, wl = mat(["#2f78b8", "#3d8fd3", "#58a6e4"]), mat(["#c9583f", "#e0694c", "#ee8060"]), mat(["#d9dde0", "#e9ecee", "#f7f8f8"]); S["on"], S["off"] = mat("#fff0a0", glow=1.35), mat("#b9c4c6")
        def lattice(q, x0, w):
            n = max(2, round(w / .17)); xs = [x0 - w / 2 + w * (i + .5) / n for i in range(n)]; zs = [-.19, 0, .19]; b, g = bmesh.new(), bmesh.new()
            for z in zs: rod((xs[0], -.275, z), (xs[-1], -.275, z), .011, 6, bm=g)
            for x in xs: rod((x, -.275, zs[0]), (x, -.275, zs[-1]), .011, 6, bm=g); [ball(.028, (x, -.28, z), bm=b, sub=2) for z in zs]
            q.add(g, bond); q.add(b, atom, smooth=True)
        # the crystal: plain, then two halves; the wall in the middle
        q = P_("plain", (0, Y, Z)); q.add(box(2 * HW, .54, 2 * HH, .02), si); lattice(q, 0, 2 * HW - .08)
        for k, m, s in (("n", nm, -1), ("p", pm, 1)): q = P_(k, (s * HW / 2, Y, Z)); q.add(box(HW, .54, 2 * HH, .015), m); lattice(q, 0, HW - .06)
        q = P_("wall", (0, Y, Z)); S["wb"] = q.add(box(1, .575, 2 * HH + .03, 0), wl); q = P_("stand", (0, Y, 0)); [q.add(box(.10, .40, Z - HH - 1.175, .01, at=(x, 0, 1.175 + (Z - HH - 1.175) / 2)), c["wood2"]) for x in (-.7, .7)]
        self.SEAT = [(.13 + .155 * i, z) for i in range(5) for z in (-.17 + .03 * (i % 2), .02 - .03 * (i % 2), .20)]; q = P_("seats", (0, Y, Z)); [q.add(ringm(.050, .031, .02, "y", 22), mat("#ffffff", glow=1.1), at=(x, -.315, z)) for x, z in self.SEAT]
        # battery, bulb, wires
        V_ = lambda *p: [Vector((x, Y, z)) for x, z in p]; q = P_("wires"); [q.add(tube(p, .026, 10), red if i else blue, smooth=True) for i, p in enumerate((V_((-HW, Z), (-SIDE, Z), (-SIDE, TOP), (-.75, TOP)), V_((.0, TOP), (.32, TOP)), V_((.68, TOP), (SIDE, TOP), (SIDE, Z), (HW, Z))))]
        q = P_("bat", (-.38, Y, TOP)); q.add(cyl(.17, .46, "x", 32, at=(-.08, 0, 0)), dark); q.add(cyl(.172, .16, "x", 32, at=(.22, 0, 0)), orange); q.add(cyl(.06, .06, "x", 20, at=(.32, 0, 0)), light); q.add(cyl(.10, .03, "x", 20, at=(-.32, 0, 0)), light)
        for s in (-1, 1): [q.add(box(*d, 0), white, at=(.22, s * .175, 0)) for d in ((.10, .01, .025), (.025, .01, .10))]; q.add(box(.10, .01, .025, 0), white, at=(-.20, s * .175, 0))
        q = P_("bulb", (.50, Y, TOP)); q.add(cyl(.10, .20, "z", 24, at=(0, 0, .02)), brass); q.add(box(.40, .30, .06, .01, at=(0, 0, -.10)), c["wood2"]); [q.add(ringm(.108, .09, .02, "z", 24, at=(0, 0, z)), iron) for z in (-.02, .04, .10)]; S["glass"] = q.add(lathe([(.07, .12), (.09, .18), (.18, .32), (.195, .42), (.16, .53), (.08, .59), (0, .60)], "z", 32), S["off"], smooth=True)
        q = P_("rays", (.50, Y - .02, TOP + .40)); [q.add(rod((.27 * math.cos(a), 0, .27 * math.sin(a)), (.40 * math.cos(a), 0, .40 * math.sin(a)), .022, 8), mat("#ffe14a", glow=1.3)) for a in np.arange(9) * TAU / 11 - .45]
        # a cycle pump, a pipe with a flap, a tyre
        q = P_("pipe", (0, Y, 1.62)); [q.add(ringm(.24, .21, 1.24, "x", 40, at=(-.10, 0, 0), a0=.05, a1=P - .05), steel)]; [q.add(ringm(.26, .20, .05, "x", 40, at=(x, 0, 0), a0=.05, a1=P - .05), brass) for x in (-.70, .50)]; q.add(box(.05, .22, .12, 0, at=(-.10, .06, .16)), dark); q.add(box(.05, .22, .07, 0, at=(-.12, .06, -.18)), dark); S["flap"] = empty("flap", q.e, (-.10, 0, .115)); q.add(box(.035, .30, .27, .01, at=(.02, 0, -.13)), red, parent=S["flap"]); q.add(cyl(.03, .32, "y", 14), brass, parent=S["flap"])
        q = P_("pump", (-.92, Y, 1.175)); q.add(cyl(.13, 1.05, "z", 32, at=(0, 0, .55)), c["orange"]); q.add(box(.42, .30, .05, .01, at=(0, 0, .025)), dark); q.add(rod((.10, 0, .445), (.24, 0, .445), .07, 16), dark); q.add(cyl(.15, .06, "z", 32, at=(0, 0, 1.08)), dark); S["han"] = empty("han", q.e); q.add(cyl(.025, .80, "z", 12, at=(0, 0, 1.30)), light, parent=S["han"]); q.add(cyl(.045, .46, "x", 18, at=(0, 0, 1.70)), c["wood2"], parent=S["han"])
        q = P_("tyre", (1.02, Y, 1.85)); q.add(ringm(.60, .44, .24, "y", 64), c["tyre"]); q.add(ringm(.45, .40, .16, "y", 64), light); q.add(cyl(.07, .26, "y", 20), brass); [q.add(rod((.07 * math.cos(a), 0, .07 * math.sin(a)), (.42 * math.cos(a + .25), 0, .42 * math.sin(a + .25)), .010, 6), light) for a in np.arange(18) * TAU / 18]
        # the board with the wave
        q = P_("board", (0, Y, 2.10)); q.add(box(2.30, .08, 1.42, .03), mat("#1c2733")); q.add(box(2.40, .06, 1.52, .04, at=(0, .03, 0)), c["wood3"]); q.add(box(2.10, .012, .016, 0, at=(0, -.05, 0)), mat("#6f8496")); [q.add(box(.10, .12, .32, .01, at=(x, .05, -.88)), c["wood2"]) for x in (-.8, .8)]
        def part(q, k=1.0): q.add(cyl(.115 * k, .36 * k, "x", 30), dark); q.add(cyl(.118 * k, .055 * k, "x", 30, at=(.11 * k, 0, 0)), white); q.add(cyl(.022 * k, .74 * k, "x", 12), light)
        q = P_("comp", (0, Y - .02, 3.02)); part(q, 1.25); q.add(rod((-1.15, 0, 0), (-.40, 0, 0), .024, 10), copper); q.add(rod((.40, 0, 0), (1.15, 0, 0), .024, 10), copper)
        # four in a ring round a phone
        q = P_("ring", (0, Y, CZ)); L_, R_, T_, B_ = Vector((-RX, 0, 0)), Vector((RX, 0, 0)), Vector((0, 0, RZ)), Vector((0, 0, -RZ)); self.C4 = (L_, R_, T_, B_)
        for a, b in ((L_, T_), (R_, T_), (B_, L_), (B_, R_)): q.add(rod(a, b, .022, 10), copper, smooth=True)
        q.add(rod(T_, T_ * .45, .026, 10), red, smooth=True); q.add(rod(B_, B_ * .45, .026, 10), blue, smooth=True); [q.add(rod(p, p * 1.45, .026, 10), c["orange"], smooth=True) for p in (L_, R_)]; [q.add(ball(.05, p, sub=2), brass, smooth=True) for p in self.C4]
        for i, (a, b) in enumerate(((L_, T_), (R_, T_), (B_, L_), (B_, R_))): q = P_("d%d" % i); part(q, .92); d = b - a; q.e.location = Vector((0, Y, CZ)) + (a + b) / 2; q.e.rotation_euler.y = -math.atan2(d.z, d.x)
        q = P_("phone", (0, Y - .02, CZ)); q.add(box(.46, .07, .80, .05), dark); q.add(box(.40, .02, .72, .02, at=(0, -.035, 0)), mat("#10202c")); q.add(box(.20, .015, .30, .01, at=(0, -.047, 0)), white); q.add(box(.08, .015, .035, 0, at=(0, -.047, .17)), white); q.add(box(.165, .015, .265, 0, at=(0, -.052, 0)), mat("#16303f")); S["lev"] = q.add(box(.15, .015, 1, 0, at=(0, 0, .5)), mat("#47d86a", glow=1.15), parent=empty("lv", q.e, (0, -.058, -.125)))
        # an LED, cut open
        q = P_("led", (0, Y, 1.55)); shell = mat(["#e9b9b4", "#f3cdc8", "#fae0dc"]); q.add(lathe([(.62, 0), (.62, .85), (.57, 1.10), (.42, 1.32), (.20, 1.45), (0, 1.48), (0, 1.44), (.19, 1.41), (.39, 1.29), (.53, 1.08), (.58, .85), (.58, 0)], "z", 40, a0=0, a1=P), shell, smooth=False); q.add(cyl(.70, .10, "z", 56, at=(0, 0, .0)), shell); q.add(box(.08, .08, .85, .01, at=(-.30, 0, .12)), light); q.add(box(.08, .08, 1.10, .01, at=(.34, 0, .24)), light); q.add(box(.46, .30, .10, .01, at=(-.12, 0, .55)), steel); q.add(tube([Vector(p) for p in ((.06, -.06, .98), (.14, -.06, 1.08), (.26, -.04, 1.02), (.34, 0, .80))], .014, 8), brass, smooth=True)
        S["chn"] = q.add(box(.40, .28, .18, .008, at=(-.10, 0, .89)), nm); S["chp"] = q.add(box(.40, .28, .18, .008, at=(-.10, 0, .69)), pm); S["jn"] = q.add(box(.42, .30, .05, 0, at=(-.10, 0, .79)), wl); S["glow"] = [mat(k, glow=1.35) for k in ("#ff4a3a", "#4fe06a", "#4aa0ff", "#fff2c0")]; S["wl"] = wl
        q = P_("lrays", (-.10, Y - .05, 2.34)); S["lr"] = [q.add(rod((r0 * math.cos(a), 0, r0 * math.sin(a)), (r1 * math.cos(a), 0, r1 * math.sin(a)), .026, 8), S["glow"][0]) for a in np.linspace(.12, P - .12, 9) for r0, r1 in ((.86, 1.10),)]
        # a street light, and a charger with a phone on the bench
        q = P_("lamp", (1.02, -5.5, 0)); q.add(cyl(.10, .5, "z", 20, at=(0, 0, .25)), iron); q.add(tube([Vector(p) for p in ((0, 0, 0), (0, 0, 3.7), (-.10, 0, 4.0), (-.35, 0, 4.18), (-.80, 0, 4.22))], .07, 14), iron, smooth=True); q.add(box(.90, .34, .12, .04, at=(-1.10, 0, 4.20)), steel); q.add(box(.78, .26, .04, 0, at=(-1.10, 0, 4.13)), S["on"]); [q.add(rod((-1.10 + .28 * k, -.1, 4.0), (-1.10 + .52 * k, -.1, 3.45), .045, 10), mat("#ffe14a", glow=1.3)) for k in (-1.3, -.65, 0, .65, 1.3)]
        q = P_("charge", (-.35, Y - .2, 1.175)); q.add(box(.40, .36, .46, .05, at=(-.55, 0, .23)), white); q.add(box(.16, .02, .06, 0, at=(-.55, -.185, .16)), dark); q.add(tube([Vector(p) for p in ((-.55, -.19, .16), (-.55, -.34, .10), (-.30, -.42, .03), (.20, -.40, .03), (.50, -.25, .06), (.55, -.10, .16))], .022, 10), dark, smooth=True); q.add(box(.52, .07, .92, .05, at=(.55, .02, .58), ), dark); q.add(box(.46, .02, .84, .02, at=(.55, -.02, .58)), mat("#16303f")); q.add(box(.16, .02, .30, 0, at=(.55, -.035, .52)), mat("#47d86a", glow=1.15)); q.add(box(.40, .30, .06, .01, at=(.55, .02, .06)), c["wood2"])
        self.mechanic((-1.75, Y + .95, 1.0))

    def motion(self): pass

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, do, ho, fo, le, en, fin = w("half") - .15, w("door") - .1, w("home") - .1, w("four") - .1, w("led") - .1, w("end") - .1, w("end2", "just") - .15; tease = t < b0; A = tease or b0 <= t < do; door = do <= t < ho; wave = ho <= t < fo; four = fo <= t < le; led = le <= t < en; ends = en <= t < fin; done = t >= fin
        for a, z in ((b0, 2.1), (do, 2.0), (ho, 2.1), (fo, 2.2), (le, 2.1), (fin, 1.9)): self.puff((0, Y - .8, z), a, 1.7, 16)
        # the crystal
        ex, em = w("half", "extra") - .15, w("half", "empty") - .15; pl = b0 <= t < em or done; S["stand"].show(1 if A or done else 0)
        S["plain"].pop(t, w("half", "crystal") - .5 if not done else fin + .05) if pl else S["plain"].show(0); S["n"].show(1 if A and t >= ex or tease else 0) if A else S["n"].show(0); S["p"].show(1 if A and t >= em or tease else 0) if A else S["p"].show(0)
        if A and ex <= t < em: S["plain"].e.location.x = .012; S["plain"].e.scale = (.985, .985, .985)
        else: S["plain"].e.location.x = 0
        S["seats"].show(1 if tease else 0) if not A or tease else S["seats"].pop(t, em + .15); ju, wa = w("wall", "jump") - .1, w("wall", "wall") - .3; pu, bu, tu, pb, tk = w("push", "pushes") - .15, w("push", "bulb") - .1, w("turn", "turn") - .05, w("turn", "pulls") - .15, w("turn", "thick") - .4
        fw = 1 if tease else ramp(t, pu, pu + .4) * (1 - ramp(t, tu, tu + .3)) if A else 0; bk = ramp(t, pb, tk + .5) if A and not tease else 0; W = .04 if tease else .24 * ramp(t, wa, wa + .5) - .20 * fw + .46 * bk if A else 0
        S["wall"].show(1 if A and W > .012 else 0); S["wb"].scale.x = max(.01, W)
        for k, d in (("wires", .3), ("bat", 0), ("bulb", .15)): S[k].show(1 if tease else 0) if not A or tease else S[k].pop(t, w("push", "battery") - .45 + d)
        S["bat"].e.rotation_euler.z = P * ramp(t, tu, tu + .6) if A and not tease else 0; lit = tease or bu <= t < tu + .1; S["glass"].data.materials[0] = S["on"] if lit else S["off"]; S["rays"].show(.9 + .1 * math.sin(t * 9) if lit and A else 0)
        if A:
            r = random.Random(4); E = [(-.86 + .115 * (i % 7) + .02 * r.uniform(-1, 1), -.20 + .10 * (i // 7) + .02 * r.uniform(-1, 1)) for i in range(35)]
            if tease or t > ex + .1:
                if fw < .5:
                    for i, (x, z) in enumerate(E):
                        k = ramp(t, ex + .1 + .012 * i, ex + .4 + .012 * i); x2 = x + .012 * math.sin(t * 5 + i); lim = -.05 - W / 2; x2 = -HW + (x2 + HW) * (lim + HW) / (HW - .05)
                        F["dot"].append(((x2, FR, Z + z + .5 * (1 - k)), .95 * k * (1 - fw * 2), (0, 0, 0)))
                    for j in range(3):   # the few that jump over
                        a = ju + .28 * j; x, z = self.SEAT[j]; k = ramp(t, a, a + .35)
                        if t > a and not tease: F["dot"].append(((lerp(-.12, x, k), FR - .05 * math.sin(P * k), Z + lerp(z, z, k) + .12 * math.sin(P * k)), .95 * (1 - fw * 2), (0, 0, 0)))
                if fw >= .5:
                    F["dot"] += [((-HW + 2 * HW * u, FR, Z - .20 + .10 * (i % 5)), 1.0, (0, 0, 0)) for i in range(34) for u in [(t * .55 + i * .618) % 1]]
                    F["dot"] += along([(-.75, Y - .05, TOP), (-SIDE, Y - .05, TOP), (-SIDE, Y - .05, Z), (-HW, Y - .05, Z)], 11, t, .8, 1.0) + along([(HW, Y - .05, Z), (SIDE, Y - .05, Z), (SIDE, Y - .05, TOP), (.68, Y - .05, TOP)], 11, t, .8, 1.0) + along([(.32, Y - .05, TOP), (0, Y - .05, TOP)], 2, t, .8, 1.0)
        # the valve
        for k in ("pipe", "pump", "tyre"): S[k].pop(t, do + .05) if door else S[k].show(0)
        if door:
            i0, o0 = w("door", "goes") - .7, w("door", "out") - .55; inn = ramp(t, i0, i0 + .2) * (1 - ramp(t, o0 - .25, o0 - .05)); ph = max(0, t - do - .4); down = .5 - .5 * math.cos(6 * ph) if t < o0 - .1 else 0; S["han"].location.z = -.45 * down; pr = ramp(t, do + .4, do + .6) * (1 - ramp(t, o0 - .25, o0 - .05)); S["flap"].rotation_euler.y = -.95 * pr * (.75 + .25 * math.sin(6 * ph)); u0 = (t - o0) / .5
            if pr > .3: F["cool"] += [((-.80 + 1.32 * u, Y - .10 - .05 * math.sin(i * 2), 1.62 + .13 * math.sin(i * i * 1.3)), 1.5, (0, 0, 0)) for i in range(18) for u in [(t * .9 + i * .618) % 1]]
            F["cool"] += [((1.02 + .52 * math.cos(a), Y - .16, 1.85 + .52 * math.sin(a)), 1.25, (0, 0, 0)) for i in range(26) for a in [TAU * i / 26 + .3 * t]]
            if t > o0: F["cool"] += [((.48 - (.42 * min(1, u) - .10 * math.sin(P * max(0, min(1, u - 1)))) + .02 * (i % 3), Y - .10, 1.62 + .15 * math.sin(i * i * 1.3)), 1.5, (0, 0, 0)) for i in range(12) for u in [u0 * 1.4 - i * .06] if u > 0]
        # the wave on the board
        S["board"].pop(t, ho + .02) if wave else S["board"].show(0); S["comp"].pop(t, w("one", "stops") - .75) if wave else S["comp"].show(0)
        if wave:
            st = w("one", "stops") - .1; cut = ramp(t, st, st + .4); k0 = ramp(t, w("home", "forward") - .4, w("home", "forward") + .3) ; pv = w("home", "fifty") if t < w("one") else w("one")
            for i in range(84):
                x = -1.05 + 2.10 * i / 83
                if i / 83 > k0 and t < w("one"): continue
                s = math.sin(5.2 * x - 4.2 * t); z = .50 * s * (1 if s > 0 else 1 - cut); F["cool" if s > 0 else "warm"].append(((x, Y - .07, 2.10 + z), 1.05 if s > 0 or cut < .9 else .55, (0, 0, 0)))
            if t > w("one", "stops") - .5: s = math.sin(-4.2 * t); on = s > 0; F["cool" if on else "warm"] += along([(-1.12, Y - .06, 3.02), (-.25, Y - .06, 3.02)] if on or cut < .5 else [(-.90, Y - .06, 3.02), (-.32, Y - .06, 3.02)], 6, t if on else -t * .0, 1.0, 1.1); F["cool"] += along([(.25, Y - .06, 3.02), (1.12, Y - .06, 3.02)], 6, t, 1.0, 1.1) if on else []
        # four diodes
        S["ring"].pop(t, w("four", "ring") - .25) if four else S["ring"].show(0); [S["d%d" % i].pop(t, w("four", "four") - .25 + .10 * i) if four else S["d%d" % i].show(0) for i in range(4)]; S["phone"].pop(t, fo + .02) if four else S["phone"].show(0); S["phone"].e.rotation_euler.x = 0
        if four:
            fl = w("four", "ring") + .5; ph = w("four", "phone"); S["lev"].parent.scale.z = .02 + .22 * ramp(t, ph, le + .2); half = int((t - fl) / 1.0) % 2 if t > fl else 0; o = Vector((0, Y - .07, CZ)); L_, R_, T_, B_ = self.C4; I, O = (L_, R_) if half == 0 else (R_, L_)
            if t > fl: F["cool" if half == 0 else "warm"] += along([o + I * 1.42, o + I, o + T_, o + T_ * .48], 18, t, 1.1, 1.15) + along([o + B_ * .48, o + B_, o + O, o + O * 1.42], 18, t, 1.1, 1.15)
        # the LED
        S["led"].pop(t, le + .02) if led else S["led"].show(0); li = w("led", "light") - .1; dr = w("led", "drops") - .5
        if led:
            j = 0 if t < w("led", "led") else int((t - w("led", "led")) / .45) % 4; on = t > li; S["jn"].data.materials[0] = S["glow"][j] if on else S["wl"]; S["lrays"].show(.94 + .06 * math.sin(t * 10) if on else 0); [o.data.materials.__setitem__(0, S["glow"][j]) for o in S["lr"]]
            F["dot"] += along([(.34, Y - .07, 1.30), (.34, Y - .07, 2.36), (.26, Y - .10, 2.57), (.14, Y - .12, 2.63), (.05, Y - .12, 2.54)], 13, t, .5, 1.0)
            if t > dr: F["dot"] += [((-.25 + .10 * (i % 4), Y - .17, 2.48 - .25 * ramp(u, .3, .75)), 1.0 * (1 - ramp(u, .8, 1)), (0, 0, 0)) for i in range(12) for u in [(t * .7 + i * .618) % 1]]
        else: S["lrays"].show(0)
        # street light and charger
        S["lamp"].show(1 if ends else 0); S["charge"].pop(t, en + .05) if ends else S["charge"].show(0); S["bench"].show(1); S["man"].show(1)
        self.moods(t, (.3, w("push", "bulb"), w("four", "phone"), w("led", "light")), (w("turn", "nothing") - .1, w("one", "wasted") - .2))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, do, ho, fo, le, en, fin = w("half") - .15, w("door") - .1, w("home") - .1, w("four") - .1, w("led") - .1, w("end") - .1, w("end2", "just") - .15
        return [(-1, g(.8, -7.8, 2.9), g(0, 0, 2.28), 44), (b0, g(.7, -7.4, 2.8), g(0, 0, 2.28), 44), (b0 + .04, g(.6, -6.2, 2.5), g(0, 0, 1.86), 45), (w("half", "extra"), g(.4, -5.2, 2.2), g(0, 0, 1.86), 45), (w("wall"), g(.3, -5.0, 2.1), g(0, 0, 1.86), 45), (w("wall", "jump") + .3, g(.2, -4.4, 2.0), g(0, 0, 1.86), 46), (w("push") - .1, g(.3, -4.9, 2.1), g(0, 0, 1.88), 46), (w("push", "battery"), g(.5, -7.0, 2.6), g(0, 0, 2.30), 45), (w("turn"), g(.3, -6.8, 2.5), g(0, 0, 2.30), 45), (do, g(.2, -6.4, 2.4), g(0, 0, 2.26), 45),
                (do + .04, g(.4, -7.0, 2.6), g(.08, 0, 1.98), 45), (w("door", "goes") - .4, g(.2, -5.8, 2.2), g(.05, 0, 1.82), 45), (ho, g(.0, -5.4, 2.0), g(.05, 0, 1.78), 45), (ho + .04, g(.4, -7.0, 2.5), g(0, 0, 2.20), 45), (w("one"), g(.2, -6.6, 2.4), g(0, 0, 2.20), 45), (w("one", "stops"), g(.1, -6.7, 2.5), g(0, 0, 2.34), 45), (fo, g(.0, -6.5, 2.5), g(0, 0, 2.34), 45),
                (fo + .04, g(.4, -7.4, 2.5), g(0, 0, 2.22), 45), (w("four", "phone"), g(.2, -6.6, 2.4), g(0, 0, 2.18), 45), (le, g(0, -6.2, 2.3), g(0, 0, 2.18), 45), (le + .04, g(.5, -6.6, 2.7), g(0, 0, 2.20), 45), (w("led", "drops"), g(.3, -4.8, 2.5), g(-.05, 0, 2.24), 46), (w("led", "light") + .3, g(.3, -6.0, 2.5), g(-.04, 0, 2.34), 45), (en, g(.1, -5.8, 2.4), g(-.04, 0, 2.34), 45),
                (en + .04, g(.4, -9.0, 2.3), g(.05, 0, 2.62), 40), (fin, g(.2, -8.4, 2.2), g(.05, 0, 2.62), 40), (fin + .04, g(.4, -5.8, 2.4), g(0, 0, 1.84), 45), (self.end + 2, g(.1, -4.6, 2.1), g(0, 0, 1.84), 45)]
