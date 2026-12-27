"""The air conditioner: a bent pipe on the bench, a wet hand, then a room cut open with the cold coil inside and the hot coil outside."""
from kit import *

Y = -7.5; V = lambda x, z, y=0: Vector((x, Y + y, z))
EV = [V(p.x, p.z) for p in serp(-.50, -1.50, 2.64, 3.03, 4)]                            # cold coil in the room, bottom right to top right
CO = [V(p.x, p.z) for p in serp(1.12, .38, 1.96, 1.06, 7)]                              # hot coil outside, top right to bottom left
SUCK = [EV[-1], V(.0, 3.03), V(1.54, 3.03), V(1.54, 1.72)]                              # gas to the pump
PUSH = [V(1.34, 1.72), V(1.34, 1.96), CO[0]]; BACK = [CO[-1], V(.20, 1.06), V(.20, 2.64), EV[0]]
CB = [V(p.x, p.z, -.1) for p in serp(.62, -.62, 2.42, 1.62, 5)]                         # the first coil, on the bench


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "steam")
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, copper, white, wood = (c[k] for k in "iron dark steel light brass copper white wood".split()); S["bench"] = self.bench((0, Y), 1.15); P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); S["ice"], S["hotm"], S["cop"] = mat("#bdeaff", glow=.92), mat("#ff6a3a", glow=.95), copper
        plastic, trim = mat("#e9eef0"), mat("#8fa3ad"); glass, liquid = mat("#d8f3ff", glow=.9), mat("#2fa8e8", glow=.95)
        P_("straight").add(rod(V(-1.05, 2.0, -.1), V(1.05, 2.0, -.1), .05, 18), copper, smooth=True); q = P_("coilB"); S["cb"] = q.add(tube(CB, .05, 14), copper, smooth=True); [q.add(box(.05, .05, 1.0, .01), c["wood2"], at=(x, Y + .02, 1.68)) for x in (-.38, .38)]; q.add(lathe([(.03, 0), (.045, .02), (.17, .20), (.16, .21), (.03, .05)], "z", 24), light, at=tuple(CB[0] + Vector((.06, 0, .02))))
        q = P_("jar"); bottle(q, glass, liquid, c["red"], 1.0)
        q = P_("hand", (0, Y - 1.7, 1.95)); hand(q, 1, mat("#8a5636"), c["navy"]); q.e.rotation_euler.z = P / 2; q.e.scale = (1.25,) * 3
        q = P_("gel"); bottle(q, glass, mat("#7ed957", glow=.95), white, .85)
        # the room, cut open, and the wall between inside and outside
        q = P_("room", (0, Y, 0)); wall, brick = mat(["#e2cfa2", "#eddcb4", "#f3e6c4"], "ground", .8), mat("#b5583c"); q.add(box(2.06, .10, 3.45, .01), wall, at=(-1.03, .40, 1.80)); q.add(box(2.06, 1.75, .12, .01), c["wood3"], at=(-1.03, -.42, .06)); [q.add(box(2.06, .012, .012, 0), c["wood2"], at=(-1.03, -.42 + .29 * i, .125)) for i in range(-2, 3)]; q.add(box(2.06, .03, .12, .004), c["wood2"], at=(-1.03, .34, .18)); q.add(box(.10, .75, 3.45, .01), wall, at=(-2.06, .07, 1.80))
        for r in range(24):
            for j in range(3): y0 = -.20 + .22 * j + (.11 if r % 2 else 0); q.add(box(.15, .20 if y0 < .3 else .12, .125, .01), brick, at=(.0, min(y0, .36), .12 + .143 * r))
        q.add(box(.13, .60, 3.42, 0), white, at=(0, .08, 1.80)); q.add(box(2.30, .80, .10, .02), brick, at=(-.98, .05, 3.58))
        q.add(box(.62, .03, .50, .01), c["wood2"], at=(-1.35, .33, 1.72)); q.add(box(.52, .035, .40, 0), mat("#8fd0ee"), at=(-1.35, .325, 1.72)); q.add(ball(.12, (0, 0, 0), (1, .1, 1), sub=2), mat("#ffd24a", glow=1), at=(-1.24, .30, 1.78)); q.add(box(.52, .04, .13, 0), mat("#4f9b45"), at=(-1.35, .32, 1.585))
        q.add(box(.17, .03, .86, .02), white, at=(-.42, .32, 1.62)); q.add(ball(.062, sub=3), mat("#ff4a3a", glow=1), at=(-.42, .28, 1.28)); S["merc"] = empty("m", q.e, (-.42, .285, 1.30)); q.add(box(.045, .02, 1, 0, at=(0, 0, .5)), mat("#ff4a3a", glow=1), parent=S["merc"]); [q.add(box(.05, .02, .012, 0), dark, at=(-.37, .30, 1.38 + .08 * i)) for i in range(8)]
        # the unit in the room
        q = P_("inner", (0, Y, 0)); q.add(box(1.36, .04, .74, .02), trim, at=(-1.0, .32, 2.80)); [q.add(box(.05, .48, .74, .02), plastic, at=(x, .10, 2.80)) for x in (-1.68, -.32)]; [q.add(box(1.32, .03, .05, .005), plastic, at=(-1.0, -.10 + .10 * i, 3.16)) for i in range(5)]; q.add(box(1.36, .05, .10, .02), plastic, at=(-1.0, -.13, 3.14)); q.add(box(1.36, .05, .06, .015), plastic, at=(-1.0, -.13, 2.42)); q.add(box(.10, .012, .03, 0), mat("#3ce06a", glow=1.2), at=(-.45, -.16, 2.42))
        S["flap"] = empty("flap", q.e, (-1.0, -.12, 2.40)); q.add(box(1.26, .02, .13, .005, at=(0, -.02, -.06)), plastic, parent=S["flap"]); q = P_("evap"); S["ev"] = q.add(tube(EV, .034, 12), copper, smooth=True); [q.add(box(.012, .10, .52, 0), light, at=(-1.42 + .105 * i, Y + .02, 2.835)) for i in range(9)]
        q = P_("roller", (-1.0, Y + .02, 2.52)); q.add(cyl(.03, 1.26, "x", 12), dark); [q.add(box(1.22, .05, .012, 0), c["blue"], at=(0, .055 * math.cos(a), .055 * math.sin(a)), rot=(a, 0, 0)) for a in np.arange(8) * TAU / 8]
        # pipes and the unit outside
        P_("suck").add(tube(SUCK, .034, 12), copper, smooth=True); P_("push").add(tube(PUSH, .034, 12), copper, smooth=True); P_("back").add(tube(BACK, .028, 12), copper, smooth=True)
        q = P_("outer", (0, Y, 0)); q.add(box(1.56, .04, 1.36, .02), trim, at=(1.02, .42, 1.50)); [q.add(box(1.56, .66, .05, .02), plastic, at=(1.02, .12, z)) for z in (.84, 2.17)]; [q.add(box(.05, .66, 1.36, .02), plastic, at=(x, .12, 1.50)) for x in (.26, 1.79)]; q.add(box(.02, .5, 1.28, 0), trim, at=(1.20, .16, 1.50)); [q.add(box(.10, .60, .10, .01), iron, at=(x, .10, .77)) for x in (.45, 1.60)]; [q.add(box(.10, .10, .74, .01), iron, at=(x, y, .37)) for x in (.45, 1.60) for y in (-.12, .32)]
        q = P_("cond"); S["co"] = q.add(tube(CO, .034, 12), copper, smooth=True); q = P_("bigfan", (.75, Y + .30, 1.51)); q.add(cyl(.09, .10, "y", 24), dark)
        for a in np.arange(3) * TAU / 3: b = bmesh.new(); f = [b.verts.new((r * math.cos(a + g), .03 * h, r * math.sin(a + g))) for r, g, h in ((.07, -.25, -1), (.41, -.05, -1), (.41, .85, 1), (.24, .85, 1), (.07, .5, 1))]; b.faces.new(f); bmesh.ops.solidify(b, geom=b.faces[:], thickness=.018); q.add(b, c["blue"])
        q = P_("comp", (1.44, Y, 1.0)); q.add(ringm(.215, .185, .62, "z", 32, at=(0, 0, .34), a0=0, a1=P), dark); q.add(cyl(.225, .06, "z", 32), dark); q.add(cyl(.225, .06, "z", 32, at=(0, 0, .68)), dark); S["pis"] = empty("pis", q.e); q.add(cyl(.18, .09, "z", 32), steel, parent=S["pis"]); q.add(cyl(.03, .30, "z", 12, at=(0, 0, -.18)), light, parent=S["pis"])
        q = P_("valve", (.20, Y - .06, 2.41)); q.e.scale = (1.25,) * 3; q.add(lathe([(.030, -.16), (.085, -.13), (.085, -.05), (.018, 0), (.085, .05), (.085, .13), (.030, .16)], "z", 28), brass); q.add(cyl(.05, .06, "x", 16, at=(.09, 0, 0)), brass)
        q = P_("drain"); q.add(tube([V(-.50, 2.36, -.06), V(.16, 2.32, -.32), V(.24, 2.18, -.32)], .025, 12), white, smooth=True)
        # a cycle pump, and a cold bottle on a stool
        q = P_("pump", (.80, Y - 1.3, .95)); q.add(cyl(.085, .85, "z", 24, at=(0, 0, .42)), c["blue"]); S["pumphot"] = q.add(cyl(.10, .26, "z", 24, at=(0, 0, .13)), steel); q.add(box(.42, .16, .05, .01, at=(0, 0, 0)), iron); S["hd"] = empty("hd", q.e, (0, 0, .85)); q.add(cyl(.02, .7, "z", 12, at=(0, 0, -.05)), light, parent=S["hd"]); q.add(cyl(.04, .44, "x", 16, at=(0, 0, .32)), c["wood2"], parent=S["hd"]); q.add(tube([Vector((.08, 0, .06)), Vector((.26, 0, .10)), Vector((.36, 0, .30)), Vector((.34, 0, .5))], .02, 8), dark, smooth=True)
        q = P_("stool", (-.55, Y - .75, .12)); q.add(cyl(.20, .05, "z", 32, at=(0, 0, .48)), c["wood"]); [q.add(rod((.08 * math.cos(a), .08 * math.sin(a), .47), (.16 * math.cos(a), .16 * math.sin(a), 0), .022, 8), c["wood2"]) for a in np.arange(3) * TAU / 3 + .4]; q = P_("coldb", (-.55, Y - .75, .625)); bottle(q, glass, mat("#59b8e8", glow=.95), c["red"], .95, .55)
        seated(self, (-1.35, Y - .55, .58), -1.05, mat("#3f8f86", "ground", 6)); S["zz"] = []
        for i in range(3): q = P_("z%d" % i); S["zz"].append(q); [q.add(rod(a, b, .028, 8), mat("#ffffff", glow=1.1)) for a, b in (((-.1, 0, .12), (.1, 0, .12)), ((.1, 0, .12), (-.1, 0, -.12)), ((-.1, 0, -.12), (.1, 0, -.12)))]
        self.ROOM = "room inner evap roller".split(); self.ALL = self.ROOM + "suck push back outer cond bigfan comp valve drain".split()

    def motion(self): w, q = self.w, self.q; self.WARM = 1 - .75 * q(w("room", "cool"), w("room", "cool") + 2.5)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; b0, wet, same, room, fin = w("pipe") - .15, w("wet") - .05, w("same") - .05, w("room") - .1, w("end2", "just") - .15; tease = t < b0; T0, T1 = -9, fin; inside = room <= t < fin
        self.puff((-.2, Y - .9, 1.9), b0, 1.9, 18); self.puff((-.2, Y - .9, 1.8), room, 1.9, 18); self.puff((0, Y - .9, 1.9), fin, 1.9, 18)
        self.between(S["bench"], t, (b0 + .02, wet), (same, room), (fin + .02, 1e9)); bd = w("pipe", "bend") + .15; self.between(S["straight"], t, (w("pipe", "pipe") - .3, bd)); self.puff((0, Y - .3, 2.0), bd, 1.0, 12)
        if same <= t < room: S["coilB"].show(1)
        else: self.between(S["coilB"], t, (bd, wet), (fin + .05, 1e9))
        # liquid goes in, then turns to gas and takes the heat
        fl = w("pipe", "fill") - .15; j = S["jar"]; self.between(j, t, (fl, wet), (fin + .15, 1e9)); tip = ramp(t, fl + .3, fl + .7) * (1 - ramp(t, wet - .35, wet - .05)) if t < wet else 0; j.e.rotation_euler.y = -2.15 * tip; j.e.location = V(1.20 - .10 * tip, 1.17 + 1.55 * tip, -.1) if t < fin else V(.92, 1.17, -.15)
        if fl + .7 < t < wet: F["cool"] += along([V(.60, 2.88, -.12), CB[0] + Vector((.06, -.02, .1))], 4, t, .9, 1.3)
        fr = lambda pts, d=.055: [p + Vector((0, -d, 0)) for p in pts]; k = max(0, t - fl - .9) if t < wet else 99
        if fl + .9 < t < wet or same <= t < room: F["cool"] += along(fr(CB, .07), 34, t, .6, 1.25)[:max(0, int(k * 26))]
        g = w("same", "gas") - .2; chill = same <= t < room and t > w("same", "cold") - .5; S["cb"].data.materials[0] = S["ice"] if chill else S["cop"]
        if g < t < room: r = random.Random(3); F["steam"] += [((-.6 + 1.2 * r.random(), Y - .25, 1.6 + .85 * r.random() + .5 * u), .55 * math.sin(P * u), (0, 0, i)) for i in range(22) for u in [(t * .7 + i * .37) % 1]]; F["warm"] += [((x * (1.9 - .9 * u), Y - .3, 2.0 + z * (1.9 - .9 * u)), 1.3 * math.sin(P * u), (0, 0, 0)) for i in range(24) for u in [(t * .6 + i * .29) % 1] for x, z in [(.75 * math.cos(i * 2.4), .55 * math.sin(i * 2.4))]]
        # the wet hand
        h, s, dr = w("wet", "hand") - .4, w("wet", "sanitizer") - .1, w("wet", "dries") - .1; self.between(S["hand"], t, (h, same)); self.between(S["gel"], t, (s - .3, dr)); S["gel"].e.location = (.72, Y - 2.0, 2.45); S["gel"].e.rotation_euler.y = -2.0 * ramp(t, s - .25, s + .05)
        if s < t < dr: F["cool"] += along([Vector((.28, Y - 2.0, 2.34)), Vector((.02, Y - 1.86, 2.10))], 4, t, 1.0, 1.3)
        if s + .1 < t < same:
            wetk = min(1, (t - s - .1) * 1.5) * (1 - .55 * ramp(t, dr, w("wet", "gas"))) * (1 - ramp(t, w("wet", "heat"), same)); r = random.Random(5); F["cool"] += [((-.22 + .44 * r.random(), Y - 1.75, 1.76 + .5 * r.random()), wetk * r.uniform(1.0, 2.1), (0, 0, 0)) for _ in range(20)]
            if t > dr: F["steam"] += [((-.25 + .5 * r.random() + .1 * u, Y - 1.95, 2.0 + 1.0 * u), .6 * math.sin(P * u), (0, 0, i)) for i in range(14) for u in [(t * .55 + i * .37) % 1]]
            if t > w("wet", "gas") - .1: F["warm"] += [((-.3 + .6 * r.random(), Y - 1.98, 1.8 + 1.4 * u), 1.7 * math.sin(P * u), (0, 0, 0)) for i in range(20) for u in [(t * .6 + i * .31) % 1]]
        # --- the room
        on = {k: room for k in self.ROOM}; on["roller"] = w("room", "fan") - .3; o = w("out", "outside"); on.update(suck=w("out", "heat") - .1, outer=o - .35, comp=w("press", "pump") - .3, push=w("press", "hot") - .4, cond=w("blow") - .1, bigfan=w("blow", "fan") - .3, back=w("blow", "liquid") - .5, valve=w("hole", "tiny") - .2, drain=w("drip") - .1)
        for k in self.ALL: S[k].show(1) if tease or (inside and k in ("room", "inner", "evap")) else S[k].show(0) if not inside else S[k].pop(t, on[k])
        run = lambda k: tease or (inside and t > on[k]); warm = .25 if tease else self.at(self.WARM, t); S["merc"].scale.z = .10 + .55 * warm; S["flap"].rotation_euler.x = -.6 - .25 * math.sin(t * 1.5); S["roller"].e.rotation_euler.x = -t * 14; S["bigfan"].e.rotation_euler.y = t * 11
        cold = tease or inside; S["ev"].data.materials[0] = S["ice"] if cold else S["cop"]; S["co"].data.materials[0] = S["hotm"] if tease or (inside and t < w("blow", "liquid") + .3 or t > w("round")) else S["cop"]
        S["pis"].location.z = .36 + .20 * math.sin(t * 13) if run("comp") else .3; S["comp"].e.location.x = 1.44 + .004 * math.sin(t * 70)
        if run("evap"): F["cool"] += along(fr(EV), 20, t, .5, .95)
        if run("suck"): F["cool"] += along(fr(SUCK), 14, t, .5, .95)
        if run("push"): F["warm"] += along(fr(PUSH), 4, t, .5, 1.05)
        if run("cond"): F["warm"] += along(fr(CO), 26, t, .5, 1.0)
        if run("back"):
            cut = BACK[:2] + [V(.20, 2.39)]; F["dot"] += along(fr(cut), 7, t, .5, .95)
            F["cool" if run("valve") else "dot"] += along(fr([V(.20, 2.43)] + BACK[2:]), 8, t, .5, 1.05)
        if run("roller"):   # warm air in at the top, cool air down to the chair
            F["warm"] += [((-1.6 + 1.2 * ((i * .37) % 1), Y - .02, 3.50 - .42 * u), 1.0 * math.sin(P * u) * (.45 + .55 * warm), (0, 0, 0)) for i in range(14) for u in [(t * .9 + i * .43) % 1]]
            F["cool"] += [((-1.55 + 1.0 * ((i * .37) % 1) + .12 * math.sin(i) * u, Y - .20 - .55 * u, 2.34 - 1.35 * u ** 1.2), 1.15 * math.sin(P * min(1, u * 1.1)), (0, 0, 0)) for i in range(24) for u in [(t * .55 + i * .43) % 1]]
        if tease or (inside and t > w("blow", "away") - .3): F["warm"] += [((.75 + .38 * math.cos(i * 2.4) * (1 + .5 * u), Y - .15 - 1.5 * u, 1.51 + .38 * math.sin(i * 2.4) * (1 + .5 * u) + .5 * u * u), 1.5 * math.sin(P * u), (0, 0, 0)) for i in range(22) for u in [(t * .8 + i * .43) % 1]]
        # the hot cycle pump
        cy = w("press", "cycle") - .3; self.between(S["pump"], t, (cy, w("blow") - .1)); S["hd"].location.z = .85 + .22 * math.cos((t - cy) * 14 / 2.0); S["pumphot"].data.materials[0] = S["hotm"] if t > cy + .9 else self.c["steel"]
        if cy + .9 < t < w("blow") - .1: F["steam"] += [((.80 + .12 * math.sin(i * 2), Y - 1.45, 1.1 + .6 * u), .45 * math.sin(P * u), (0, 0, i)) for i in range(8) for u in [(t * .9 + i / 8) % 1]]
        # dripping water, and the cold bottle
        d = w("drip"); drip = tease or (inside and t > d + .1)
        if drip: F["cool"] += [((.24, Y - .32, 2.16 - 2.0 * u * u), 1.5, (0, 0, 0)) for i in range(3) for u in [(t * .9 + i / 3) % 1]]
        S["stool"].show(1 if inside else 0); bt = w("drip", "bottle") - .9; self.between(S["coldb"], t, (min(bt, w("drip", "air") - .1), fin))
        if inside and t > bt + .2: r = random.Random(8); F["cool"] += [((-.55 + .143 * math.sin(a), Y - .75 - .143 * math.cos(a), .66 + .33 * r.random() - .10 * ((t * .25 + i * .3) % 1)), min(1, (t - bt - .2)) * r.uniform(.6, 1.05), (0, 0, 0)) for i in range(20) for a in [r.uniform(-1.3, 1.3)]]
        # the mechanic in the chair, asleep at the end
        S["man"].show(1 if tease or inside else 0); sl = w("end", "sleep") - .1; self.moods(t, (w("come") + .3, w("room", "cool")), (w("room", "warm") - .7,)); z = ramp(t, sl, sl + .5) if inside else 0; S["head"].rotation_euler.y += .42 * z; S["head"].rotation_euler.x += .15 * z
        for i, q in enumerate(S["zz"]): u = (t * .45 + i / 3) % 1; q.show(max(.001, math.sin(P * u) * (.6 + .7 * u)) if z > .8 else 0); q.e.location = (-1.15 + .55 * u, Y - .9, 1.75 + .75 * u); q.e.rotation_euler.y = .3 * math.sin(t * 2 + i)

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); b0, wet, same, room, fin = w("pipe") - .15, w("wet") - .05, w("same") - .05, w("room") - .1, w("end2", "just") - .15; wide = (g(.7, -10.6, 2.3), g(-.12, 0, 2.02), 42)
        return [(-1, *wide), (b0, g(.5, -10.2, 2.3), g(-.12, 0, 2.02), 42), (b0 + .04, g(1.0, -7.6, 2.8), g(.05, 0, 1.95), 45), (w("pipe", "snake") + .3, g(.8, -6.6, 2.7), g(.05, 0, 1.98), 45), (w("pipe", "liquid") - .1, g(1.0, -6.8, 2.7), g(.18, 0, 2.05), 45), (wet, g(.8, -6.6, 2.6), g(.18, 0, 2.05), 45),
                (wet + .04, g(.6, -7.4, 2.5), g(.10, -1.7, 2.06), 46), (w("wet", "dries"), g(.3, -6.6, 2.4), g(.04, -1.7, 2.12), 46), (same, g(.2, -6.4, 2.4), g(.02, -1.7, 2.18), 46), (same + .04, g(.8, -6.8, 2.6), g(0, 0, 2.02), 45), (room, g(.5, -5.6, 2.5), g(0, 0, 2.06), 45),
                (room + .04, g(-.3, -8.8, 2.1), g(-1.0, 0, 1.95), 43), (w("room", "fan"), g(-.5, -7.6, 2.2), g(-1.0, 0, 2.15), 44), (w("room", "warm"), g(-.5, -7.2, 2.3), g(-1.0, 0, 2.25), 44), (w("room", "cool") + .6, g(-.4, -8.6, 2.0), g(-1.0, 0, 1.85), 43), (w("out", "heat") - .2, g(-.1, -6.4, 2.6), g(-.62, 0, 2.55), 44), (w("out", "outside"), g(1.2, -8.8, 2.4), g(.62, 0, 2.05), 43),
                (w("press", "pump") + .1, g(1.7, -5.2, 1.9), g(1.38, 0, 1.62), 45), (w("press", "hot"), g(1.6, -5.0, 1.9), g(1.34, 0, 1.62), 45), (w("press", "cycle"), g(1.3, -6.6, 1.9), g(.85, -.9, 1.55), 45), (w("blow"), g(1.4, -6.6, 1.9), g(.88, -.9, 1.55), 45), (w("blow", "fan") + .2, g(1.7, -6.6, 2.0), g(.98, 0, 1.62), 44), (w("blow", "box") + .3, g(2.2, -7.4, 2.0), g(.92, 0, 1.62), 44),
                (w("blow", "liquid"), g(.9, -5.6, 1.8), g(.50, 0, 1.50), 45), (w("hole", "tiny") + .1, g(1.0, -4.2, 2.1), g(.30, 0, 2.27), 47), (w("hole", "drops"), g(1.0, -4.2, 2.2), g(.26, 0, 2.30), 47), (w("round") + .5, *wide), (w("drip") - .1, *wide), (w("drip", "drips") + .1, g(.8, -6.0, 2.1), g(.22, 0, 1.75), 45), (w("drip", "air"), g(.7, -6.0, 2.0), g(.1, 0, 1.55), 45), (w("drip", "bottle") - .1, g(-.2, -4.7, 1.3), g(-.58, -.6, 1.12), 45), (w("end"), g(-.2, -4.7, 1.3), g(-.58, -.6, 1.12), 45),
                (w("end", "sleep") - .1, g(-.2, -7.8, 2.0), g(-1.0, 0, 1.85), 43), (fin, *wide), (fin + .04, g(.9, -7.6, 2.6), g(.12, 0, 1.9), 45), (fin + 1.0, g(.6, -6.6, 2.5), g(.14, 0, 1.95), 45), (self.end + 2, g(.5, -6.3, 2.5), g(.14, 0, 1.95), 45)]
