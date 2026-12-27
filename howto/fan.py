"""The ceiling fan: copper wire on an iron ring, the outer ring, the capacitor, blades, the wind, the regulator and a rest on the cot."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix
import world
from look import *
from train import Part, _cloud, along, ease, lerp, place, ramp
from engine import driver

TAU, P = 2 * math.pi, math.pi
HOME = Vector((0, -7.5, 1.98))        # the motor on the bench, facing us
UP = Vector((0, -7.5, 2.78))          # the fan under the roof
ROOF = 3.62                           # underside of the roof beam
N = 12                                # teeth with copper around them
SWITCH = Vector((-1.12, -7.75, 1.30)); CAP = Vector((1.12, -7.75, 1.32)); REG = Vector((1.78, -7.72, 1.62)); GLASS = Vector((.62, -8.35, .74)); SMALL = .62   # the motor is drawn big on the bench, in its real size under the roof


def build():
    S = {}; world.build(rail=False); wood, wood2, wood3 = mat("#b5733f", "wood"), mat("#a4632f", "wood"), mat("#c98a50", "wood"); iron, dark, steel, light = mat("#59626d", "metal"), mat("#33383f", "metal"), mat("#aab3ba", "metal"), mat("#d3dade", "metal")
    orange, brass, white, cream, copper, copper2 = mat("#ee7a2b"), mat("#e2b24a", "metal"), mat("#f3ead6"), mat("#efe0bd"), mat("#c96a35", "metal"), mat("#a94f25", "metal"); S["grey"], S["north"], S["south"], S["late"] = steel, mat("#ff5a44", glow=1.05), mat("#4aa8ff", glow=1.05), mat("#ffd24a", glow=1.05); S["cu"], S["cu2"] = copper, copper2
    # bench
    B = S["bench"] = Part(None, (HOME.x, HOME.y, 0))
    for i in range(4): B.add(box(2.9, .36, .09, .012), [wood, wood3, wood2, wood][i], at=(0, -.55 + .37 * i, 1.13))
    for x in (-1.25, 1.25):
        for y in (-.55, .5): B.add(box(.13, .13, 1.1, .012), wood2, at=(x, y, .54))
    B.add(box(2.4, .07, .13, .01), wood3, at=(0, -.55, .7))
    # two posts, a beam and a small tiled roof
    F = S["frame"] = Part(None, (HOME.x, HOME.y, 0))
    for s in (-1, 1): F.add(box(.17, .17, ROOF, .015), wood2, at=(s * 1.78, 0, ROOF / 2)); F.add(rod((s * 1.75, 0, ROOF - .55), (s * 1.28, 0, ROOF + .02), .05, 8), wood3); F.add(box(.34, .34, .16, .02), mat("#a08872", "metal"), at=(s * 1.78, 0, .06)); F.add(box(.12, 1.5, .12, .01), wood3, at=(s * 1.5, 0, ROOF + .24))
    F.add(box(4.1, .2, .2, .015), wood, at=(0, 0, ROOF + .1)); tile = [mat("#c4573a"), mat("#b34b31"), mat("#d06a48")]
    for s in (-1, 1):
        for r in range(4):
            for i in range(15): F.add(cyl(.145, .26, "y", 12, r2=.125), tile[(i * 5 + r * 3) % 3], at=(-1.96 + .28 * i, s * (.12 + .21 * r), ROOF + .60 - .095 * r), rot=(-s * .42 if s > 0 else .42, 0, 0))
    F.add(box(4.3, .2, .1, .04), tile[1], at=(0, 0, ROOF + .74))
    for x, y, k in ((-1.25, -10.1, 1.0), (-.55, -10.5, .8), (1.35, -10.3, 1.1)):
        F.add(lathe([(0, 0), (.15 * k, 0), (.22 * k, .30 * k), (.25 * k, .30 * k), (.25 * k, .36 * k), (0, .36 * k)], "z", 28), tile[0], at=(x, y - HOME.y, 0)); b = bmesh.new(); r = random.Random(int(x * 10))
        for i in range(8): ball(.12 * k, (r.gauss(0, .10) * k, r.gauss(0, .08) * k, (.44 + .30 * r.random()) * k), bm=b, sub=2)
        F.add(b, mat(["#2d6a35", "#458a40", "#6da84a"], "ground", 1.1), at=(x, y - HOME.y, 0)); [F.add(ball(.034 * k, (r.uniform(-.12, .12) * k, -.13 * k, (.46 + .22 * r.random()) * k), sub=2), mat(["#ffd24a", "#f4f1e6", "#ff8a5a"][i % 3]), at=(x, y - HOME.y, 0), smooth=True) for i in range(5)]
    # the motor. Its axis is y while it stands on the bench; hanging, that axis points up
    E = S["E"] = empty("motor", None, HOME); q = S["core"] = Part(E); q.add(ringm(.33, .17, .30, "y", 48), iron); S["tooth"], S["coil"] = [], []
    for i in range(N):
        a = TAU * i / N; q = Part(E); q.e.rotation_euler.y = -a; q.add(box(.20, .28, .075, .006, at=(.40, 0, 0)), iron); o = q.add(ringm(.545, .49, .30, "y", 8, a0=-.18, a1=.18), steel); S["tooth"].append((q, o))
        c = Part(E); c.e.rotation_euler.y = -a; S["coil"].append(c)
        for j in range(4): c.add(box(.030, .42 - .03 * abs(j - 1.5), .165 - .012 * j * (j < 2) + .012 * j, .012, at=(.352 + .034 * j, 0, 0)), copper if j % 2 else copper2)
    q = S["shaft"] = Part(E); q.add(cyl(.085, .95, "y", 24, at=(0, .12, 0)), light); q.add(ringm(.17, .08, .2, "y", 24), dark)
    st = S["stand"] = Part(E); st.add(box(.34, .16, .95, .015, at=(0, .52, -.42)), wood2); st.add(box(.7, .34, .10, .015, at=(0, .52, -.80)), wood3)
    S["spin"] = empty("spin", E); q = S["ring"] = Part(S["spin"]); q.add(ringm(.70, .56, .32, "y", 64), iron)
    for i in range(24): a = TAU * (i + .5) / 24; q.add(box(.075, .35, .035, .004), light, at=(.60 * math.cos(a), 0, -.60 * math.sin(a)), rot=(0, a, 0))
    for i in range(3): a = TAU * i / 3 + P / 6; q.add(box(.40, .035, .075, .008), iron, at=(.42 * math.cos(a), -.245, -.42 * math.sin(a)), rot=(0, a, 0)); q.add(box(.06, .10, .075, .008), iron, at=(.605 * math.cos(a), -.20, -.605 * math.sin(a)), rot=(0, a, 0))
    q.add(box(.10, .02, .07, 0, at=(.63, -.17, 0)), orange); q.add(ringm(.235, .19, .09, "y", 36, at=(0, -.245, 0)), iron); q = S["race"] = Part(E); q.add(ringm(.135, .08, .09, "y", 32, at=(0, -.245, 0)), light); S["balls"] = Part(S["spin"])
    for i in range(9): a = TAU * i / 9; S["balls"].add(ball(.030, (.163 * math.cos(a), -.262, .163 * math.sin(a)), sub=2), light, smooth=True)
    q = S["shell"] = Part(S["spin"]); body = mat("#f1e6cf"); q.add(lathe([(0, -.36), (.20, -.36), (.52, -.30), (.70, -.20), (.735, -.12), (.735, .16), (.60, .27), (.12, .31), (0, .31)], "y", 56), body); q.add(ringm(.745, .72, .06, "y", 56, at=(0, .02, 0)), brass); q.add(ringm(.21, .16, .02, "y", 36, at=(0, -.362, 0)), brass); q.add(cyl(.05, .05, "y", 20, at=(0, -.38, 0)), brass)
    S["blade"] = []; bl = mat("#8a4f2c", "wood")
    for i in range(3):
        h = empty("bh", S["spin"]); h.rotation_euler.y = TAU * i / 3; b = Part(h); S["blade"].append(b); b.add(box(.50, .045, .16, .01, at=(.92, 0, 0)), brass); b.add(box(1.42, .036, .44, .012, at=(1.72, 0, 0)), bl); b.add(box(.07, .044, .44, .006, at=(2.38, 0, 0)), brass)
        for x in (1.05, 1.12): b.add(cyl(.024, .075, "y", 10, at=(x, 0, .04 if x < 1.1 else -.04)), light)
    q = S["rod"] = Part(E); L = (ROOF - UP.z) / SMALL; q.add(cyl(.045, L - .30, "y", 18, at=(0, (L + .30) / 2, 0)), light); q.add(cyl(.11, .16, "y", 28, at=(0, .39, 0), r2=.07), body); q.add(cyl(.09, .16, "y", 28, at=(0, L - .08, 0), r2=.17), body)
    # switch, capacitor, cables, regulator
    q = S["switch"] = Part(None, SWITCH); q.add(box(.34, .10, .42, .03), white); q.add(box(.40, .06, .48, .03, at=(0, .06, 0)), dark); S["knob"] = empty("knob", q.e, (0, -.05, .04)); q.add(box(.10, .10, .18, .02), orange, parent=S["knob"])
    hose = mat("#3a3f47"); S["w1"] = [SWITCH + Vector((0, .08, -.10)), Vector((-.80, -7.35, 1.215)), Vector((-.25, -7.00, 1.24)), HOME + Vector((-.05, .60, -.02))]; S["w2"] = [CAP + Vector((-.06, .08, -.12)), Vector((.80, -7.35, 1.215)), Vector((.25, -7.00, 1.24)), HOME + Vector((.05, .60, -.02))]
    for k, m in (("w1", mat("#c43d2f")), ("w2", mat("#e0a62e"))):
        q = S["c" + k] = Part(None)
        for a, b in zip(S[k], S[k][1:]): q.add(rod(a, b, .022, 10), m, smooth=True); q.add(ball(.022, tuple(b), sub=2), m, smooth=True)
    def capacitor(par, at): q = Part(par, at); q.add(box(.34, .20, .40, .05), mat("#3f7f8f")); q.add(box(.24, .012, .20, 0, at=(0, -.103, .02)), white); [q.add(box(.15, .014, .02, 0, at=(0, -.106, .06 - .04 * i)), dark) for i in range(3)]; [q.add(cyl(.014, .12, "z", 8, at=(s * .06, 0, .25)), brass) for s in (-1, 1)]; return q
    S["cap"], S["cap2"], S["cap3"] = capacitor(None, CAP), capacitor(None, (1.12, -8.35, 2.42)), capacitor(None, (1.12, -8.35, 2.42))
    q = S["reg"] = Part(None, REG); q.add(box(.50, .10, .66, .04), white); S["dial"] = empty("dial", q.e, (0, -.10, .06)); q.add(cyl(.17, .12, "y", 32, bev=.02), dark, parent=S["dial"]); q.add(box(.05, .03, .16, 0, at=(0, -.070, .07)), orange, parent=S["dial"]); [q.add(box(.02, .012, .05, 0), dark, at=(.215 * math.sin(a), -.055, .06 + .215 * math.cos(a)), rot=(0, a, 0)) for a in (-2.1, -1.4, -.7, 0, .7, 1.4, 2.1)]
    # a magnet that pulls a pin, a hand fan, the cot, a stool with a glass of tea
    q = S["mag"] = Part(None, HOME + Vector((1.10, -.25, .42))); S["mg"] = empty("mg", q.e); red = mat("#d8432f"); q.add(ringm(.17, .085, .08, "y", 28, a0=P, a1=TAU), red, parent=S["mg"])
    for s in (-1, 1): q.add(box(.085, .08, .10, 0, at=(s * .1275, 0, -.05)), red, parent=S["mg"]); q.add(box(.085, .08, .07, 0, at=(s * .1275, 0, -.135)), light, parent=S["mg"])
    S["pin"] = empty("pin", q.e); q.add(rod((-.13, 0, 0), (.13, 0, 0), .012, 8), light, parent=S["pin"]); q.add(ball(.035, (.14, 0, 0), sub=2), mat("#ffd24a"), parent=S["pin"], smooth=True)
    q = S["leaf"] = Part(None, (1.05, -8.6, 1.35)); S["lf"] = empty("lf", q.e); q.add(rod((0, 0, -.30), (0, 0, .14), .026, 12), wood2, parent=S["lf"]); q.add(cyl(.27, .022, "y", 40, at=(0, 0, .38)), cream, parent=S["lf"]); q.add(ringm(.285, .262, .04, "y", 40, at=(0, 0, .38)), mat("#c04a35"), parent=S["lf"]); [q.add(rod((0, -.014, .12), (.25 * math.sin(a), -.014, .38 + .25 * math.cos(a) - .02), .006, 6), wood3, parent=S["lf"]) for a in (-1.2, -.7, -.25, .25, .7, 1.2)]
    q = S["cot"] = Part(None, (0, HOME.y, 0))
    for s in (-1, 1): q.add(cyl(.05, 2.5, "x", 14, at=(0, s * .46, .55)), wood2); q.add(cyl(.05, .92, "y", 14, at=(s * 1.2, 0, .55)), wood2); [q.add(cyl(.06, .72, "z", 14, at=(s * 1.2, y * .46, .36), r2=.075), wood) for y in (-1, 1)]
    for i in range(22): q.add(box(.075, .84, .018, 0), [cream, mat("#e6cf9c"), cream, mat("#c9573d")][i % 4], at=(-1.1 + .105 * i, 0, .575 + .006 * (i % 2)))
    q.add(box(.42, .62, .13, .05), mat("#6fb0c9"), at=(-.93, 0, .66))
    q = S["stool"] = Part(None, (GLASS.x, GLASS.y, 0)); q.add(cyl(.27, .06, "z", 32, at=(0, 0, .60)), wood); [q.add(rod((.18 * math.cos(a), .18 * math.sin(a), .58), (.24 * math.cos(a), .24 * math.sin(a), .02), .03, 10), wood2) for a in (.6, 2.7, 4.8)]
    q = S["glass"] = Part(None, (GLASS.x, GLASS.y, .63)); q.add(lathe([(0, 0), (.075, 0), (.105, .24), (0, .24)], "z", 28), mat("#b8713a")); q.add(ringm(.115, .10, .05, "z", 28, at=(0, 0, .255)), mat("#e8f3f4")); q.add(cyl(.082, .025, "z", 28, at=(0, 0, .008)), mat("#e8f3f4"))
    # people
    S["man"], S["head"], S["arms"] = driver(None, (-1.52, HOME.y + 1.0, 1.0)); S["man"].e.rotation_euler.z = -.75; S["man"].add(box(.6, .6, 1.0, .02), wood3, at=(0, 0, -.50)); S["man2"], S["head2"], S["arms2"] = driver(None, (-.22, HOME.y - .05, .58))
    # copper wire: the loose end while winding, and the spool
    S["loose"] = Part(None); S["loose"].add(cyl(.016, 1, "z", 8), copper); q = S["reel"] = Part(None, (1.02, -7.55, 1.42)); q.e.rotation_euler.z = -.95; S["rl"] = empty("rl", q.e)
    for y in (-.13, .13): q.add(cyl(.24, .03, "y", 36, at=(0, y, 0)), wood3, parent=S["rl"]); q.add(box(.05, .036, .30, 0, at=(0, y, 0)), wood2, parent=S["rl"])
    [q.add(ringm(.19, .05, .038, "y", 32, at=(0, -.095 + .038 * i, 0)), copper if i % 2 else copper2, parent=S["rl"]) for i in range(6)]
    q = S["again"] = Part(None, (0, -7.7, 1.62)); q.e.rotation_euler.z = -.95; [q.add(cyl(.44, .06, "y", 44, at=(0, y, 0)), wood3) for y in (-.26, .26)]; [q.add(cyl(.09, .07, "y", 24, at=(0, y, 0)), dark) for y in (-.27, .27)]; [q.add(ringm(.35, .08, .046, "y", 44, at=(0, -.207 + .046 * i, 0)), copper if i % 2 else copper2) for i in range(10)]; q.add(rod((.33, -.05, .1), (.62, -.10, -.40), .02, 10), copper, smooth=True)
    def pool(n, bm, m, sm=True, ink=False): me = bpy.data.meshes.new("d"); bm.to_mesh(me); bm.free(); sm and me.shade_smooth(); me.materials.append(m); return [put("d", me, idx=None if ink else 0) for _ in range(n)]
    S["puff"] = pool(70, _cloud(), mat("#fff3dc"), ink=True); S["steam"] = pool(16, _cloud(), mat("#f4f7f7", glow=.95)); S["dot"] = pool(40, ball(.034, sub=2), mat("#ffe14a", glow=1.2)); S["dot2"] = pool(40, ball(.034, sub=2), mat("#9fe6ff", glow=1.1)); S["air"] = pool(90, ball(.5, sq=(1, .030, .030), sub=2), mat("#e6fbff", glow=1)); S["drop"] = pool(24, ball(.022, sq=(1, 1, 1.5), sub=2), mat("#59c8ff", glow=1.05)); S["warm"] = pool(24, ball(.034, sub=2), mat("#ff7a4a", glow=1.05)); return S


class Movie:
    def __init__(self, tl): self.tl = {l["id"]: l for l in tl["lines"]}; self.end = tl["dur"]; self.S = build(); self.motion()
    def w(self, id, word=None, n=0):
        l = self.tl[id]
        if word is None: return l["t0"]
        return [x for x in l["words"] if x[3] == word][n][1]
    def last(self, id): return self.tl[id]["words"][-1][2]

    def motion(self):
        """How far the ring and the magnet have turned at every moment."""
        w = self.w; self.dt = 1 / 240; n = int(self.end / self.dt) + 2; t = np.arange(n) * self.dt
        def q(a, b): x = np.clip((t - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
        hold = lambda a, b, r=.4: q(a, a + r) * (1 - q(b, b + r)); self.lift = max(w("hang", "hang") - .1, w("hang") + .35); tb = w("hang", "blades") + .45
        v = 4.5 * hold(w("ring", "spin") - .1, w("ring", "spin") + .8) + 4.2 * hold(w("spin", "drags") - .1, w("hang") - .5, .7) + 9.5 * q(max(tb, w("flat") - .1), w("flat") + 1.0) * (1 - q(w("tilt") - .25, w("tilt") + .15)) + 1.1 * hold(w("tilt") + .1, w("tilt", "pushes") - .45, .3) + 9.5 * q(w("tilt", "pushes") - .35, w("tilt", "pushes") + .6) * (1 - .78 * q(w("reg", "less"), w("reg", "slowly") + .2)) * (1 - q(w("end", "new") + .1, w("end", "new") + .2)) + q(w("end", "new") + .1, w("end", "new") + .2) * (2.1 + 7.4 * q(w("end", "new") + .2, w("end", "new") + 1.2)); self.V, self.TH = v, np.cumsum(v) * self.dt
        m = 5.6 * q(w("spin", "runs") - .15, w("spin", "runs") + .3); self.FI = np.cumsum(m) * self.dt
    def at(self, A_, t): return float(np.interp(t, np.arange(len(A_)) * self.dt, A_))

    def pose(self, t):
        S, w = self.S, self.w; th, v = self.at(self.TH, t), self.at(self.V, t); puffs, steam, dot, dot2, air, drop, warm = ([] for _ in range(7)); E = S["E"]
        def puff(c, t0, r=1.0, n=9, life=.6):
            k = (t - t0) / life
            if 0 < k < 1:
                q = random.Random(int(t0 * 100))
                for i in range(n): a = TAU * (i + q.random() * .6) / n; d = r * (.5 + .8 * (1 - (1 - k) ** 2)); puffs.append((Vector(c) + Vector((1.25 * d * math.cos(a), d * math.sin(a) * .8, .1 + .3 * k * q.random())), q.uniform(.6, 1.35) * r * (1 - k) ** .6 * min(1, k * 8) * .85, (0, 0, q.random() * 6)))
        fin = w("end2", "just") - .15; tw, tr, cur, tc, run, close, up = w("wire", "wind") - .1, w("ring", "bigger") - .15, w("on", "current"), w("cap", "box") - .2, w("spin", "runs") - .15, w("hang") - .05, self.lift; before = t < fin; bench = up - .1
        S["bench"].show(1) if t < bench + .2 else S["bench"].pop(t, fin + .02)
        if bench < t < bench + .2: S["bench"].show(max(.001, 1 - (t - bench) / .2))
        S["frame"].show(1)
        # --- winding: coil after coil, the wire runs from the reel
        done = max(tw + 1.5, w("wire", "fan") - .6); k = (t - tw) / (done - tw) * N; order = [(3 - i) % N for i in range(N)]; S["core"].show(before); S["shaft"].show(before); S["stand"].show(before and t < up + .05)
        for i, j in enumerate(order): S["tooth"][j][0].show(before); S["coil"][j].show(0 if k < i or not before else min(1, .55 + .45 * (k - i)))
        S["reel"].pop(t, .02 - .5, tr - .3); S["rl"].rotation_euler.y = -1.6 * min(N, max(0, k))
        if -.6 < k < N and t < tr - .35:
            j = min(N - .001, max(0, k)); a = lerp(P / 2, P / 2 - TAU * (N - 1) / N, max(0, min(1, (j - .0) / (N - 1)))); turn = 9 * TAU * (j / N) * 1.0; p = HOME + Vector((.42 * math.cos(a) - .10 * math.sin(a) * math.sin(turn), -.24 + .06 * math.cos(turn), .42 * math.sin(a) + .10 * math.cos(a) * math.sin(turn))); r = Vector((1.02 - .08, -7.60, 1.42 + .19)); d = p - r; e = S["loose"].e; e.location = (p + r) / 2; e.rotation_mode = "QUATERNION"; e.rotation_quaternion = d.to_track_quat("Z", "Y"); S["loose"].show(1); e.scale = (1, 1, d.length)
        else: S["loose"].show(0)
        # --- the outer ring slides on; balls
        kr = ramp(t, tr, tr + .75); on = t > tr and before; S["ring"].show(on); S["ring"].e.location.y = -2.2 * (1 - kr); S["race"].show(on); S["race"].e.location.y = -2.2 * (1 - kr); S["balls"].pop(t, w("ring", "balls") - .35, close + .3 if t < fin else 0)
        # --- the magnet
        hum = ramp(t, w("on", "hums") - .15, w("on", "hums") + .1) * (1 - ramp(t, run, run + .4)); shake = .045 * math.sin(t * 46) * hum; fi = self.at(self.FI, t); S["spin"].rotation_euler.y = -(th + shake) if t < up else th   # on the bench we see it from below, so it turns the other way
        flip = 1 if t < w("why") else (1 if math.sin(TAU * .8 * (t - w("why", "this")) + .3) > 0 else -1) if t < tc + .2 else 1
        lit = cur + .15 < t < close + .1; half = w("cap", "half") - .1 < t < run
        for j, (q, o) in enumerate(S["tooth"]):
            a = TAU * j / N; x = math.cos(a - fi) if t > run else flip * math.cos(a) * (1 if abs(math.cos(a)) > .3 else 0); o.data.materials[0] = S["grey"] if not lit or abs(x) < .3 else S["north"] if x > 0 else S["south"]
            aux = half and abs(math.sin(a)) > .75
            if not S["coil"][j].keep:
                for i, z in enumerate(S["coil"][j].o): z.data.materials[0] = S["late"] if aux and math.sin(t * 14) > -.4 else S["cu"] if i % 2 else S["cu2"]
        # --- switch, capacitor, moving current
        S["switch"].pop(t, w("on") - .25, close + .1); S["cw1"].pop(t, w("on") - .15, close + .1); S["knob"].rotation_euler.x = lerp(-.35, .35, ramp(t, cur - .1, cur + .05)); S["cap"].pop(t, tc, close + .15); S["cw2"].pop(t, w("cap", "capacitor") - .2, close + .1)
        if cur < t < close + .1:
            sw = t if t > run or t < w("why") else .35 * math.sin(TAU * .8 * (t - w("why", "this")) + .3 - P / 2) + 50; dot += along(S["w1"], 7, sw, .8, 1.0)
            if t > w("cap", "capacitor") + .25: dot2 += along(S["w2"], 7, t, .8, 1.0)
        puff(CAP + Vector((0, -.15, 0)), tc + .15, .45)
        # --- magnet and pin
        S["mag"].pop(t, w("spin", "pin") - .75, close - .05); q = S["mag"].e; q.scale = [1.6 * x for x in q.scale]; a = 3.0 * (t - w("spin", "pin")); S["mg"].location = (.17 * math.cos(a), 0, .16 + .10 * math.sin(a)); b = a - .55; S["pin"].location = (.19 * math.cos(b), 0, -.10 + .10 * math.sin(b)); S["pin"].rotation_euler.y = .5 * math.sin(b)
        # --- close it, turn it over, hang it
        S["shell"].pop(t, close + .02) if before else S["shell"].show(0)
        if t > close + .5:
            S["ring"].show(0); S["race"].show(0); S["core"].show(0); [q.show(0) for q, _ in S["tooth"]]; [c.show(0) for c in S["coil"]]
        ku = ramp(t, up, up + .85); E.location = HOME.lerp(UP, ku) + Vector((0, -.9 * math.sin(P * ku), 0)); E.rotation_euler.x = P / 2 * ku; E.scale = (lerp(1, SMALL, ku),) * 3; S["shaft"].show(before and t < up + .4); S["rod"].pop(t, up + .45) if before else S["rod"].show(0); puff((0, -7.5, ROOF - .1), up + .85, .5, 7)
        tl = w("tilt", "tilt") - .1; tilt = .50 * ramp(t, tl, tl + .6)
        for i, b in enumerate(S["blade"]): b.pop(t, w("hang", "blades") - .35 + .2 * i) if before else b.show(0); b.e.rotation_euler.x = tilt; b.e.location = (0, .02, 0)
        # --- wind: flat blades only cut; tilted blades push it down
        r = random.Random(7)
        if w("flat") + .6 < t < w("tilt") - .1:
            for i in range(9): a = th * .55 + TAU * i / 9; rr = .85 + .65 * r.random(); air.append((UP + Vector((rr * math.cos(a), rr * math.sin(a), .10 * (r.random() - .5))), (.30, .6, .6), (0, 0, a + P / 2)))
        blow = ramp(t, w("tilt", "pushes") - .1, w("tilt", "pushes") + .5) * before; slow = min(1, max(.25, v / 9.5))
        if blow > .01:
            for i in range(42):
                a, rr, s = TAU * r.random(), .35 + 1.05 * r.random() ** .7, r.random(); z = (s + self.at(self.TH, t) * .085) % 1; zz = UP.z - .25 - 2.0 * z; fl = 1 + .35 * z
                if slow < .5 and i % 2: continue
                air.append((Vector((rr * fl * math.cos(a), HOME.y + rr * fl * math.sin(a), zz)), (.34 * blow * (.5 + .5 * slow) * min(1, 6 * (1 - z)) * min(1, z * 8 + .2), .55, .55), (0, P / 2, 0)))
        S["leaf"].pop(t, w("tilt", "hand") - .35, w("cool") - .05); S["lf"].rotation_euler = (.55 * math.sin(t * 8), 0, .15)
        # --- on the cot
        sit, rest = w("cool") - .1, w("end", "lie") - .15; S["cot"].pop(t, sit) if before else S["cot"].show(0); S["man"].show(1 if t < sit or not before else 0); S["man2"].pop(t, sit + .15) if before else S["man2"].show(0); puff((-1.5, -6.6, 1.5), sit, .7); puff((-.1, -7.9, .9), sit + .2, .8)
        kl = ramp(t, rest, rest + .7); M = S["man2"].e; M.rotation_mode = "XYZ"; M.rotation_euler = (0, -P / 2 * kl, -.85 * (1 - kl)); M.location = (lerp(-.22, .42, kl), HOME.y - .05, .60 + .27 * kl + .35 * math.sin(P * kl)); R = Matrix.Rotation(-.85, 3, "Z"); hd = Vector((-.22, HOME.y - .05, .60 + .94)); hl = lambda x, y, z: hd + R @ Vector((x, y, z))
        if sit + .5 < t < w("tea") + .1:   # drops on the face dry up and carry the heat away
            ts, thot = w("cool", "sweat") - .2, w("cool", "heat") - .2
            for i in range(12):
                a = -1.15 + 2.3 * r.random(); z0 = -.14 + .22 * r.random(); st = sit + .5 + .8 * r.random(); dry = ts + .6 + 2.0 * r.random(); p = hl(.285 * math.cos(a), .285 * math.sin(a), z0 - .05 * min(1.5, max(0, t - st))); g = min(1, max(0, (t - st) * 4)) * (1 - ramp(t, dry, dry + .8)); g > .02 and drop.append((p, g, (0, 0, 0)))
            if t > ts + .6: warm += [(hl(.30 * math.cos(a), .30 * math.sin(a), .0) + Vector((.25 * z, -.10 * z, .75 * z)), .9 * math.sin(P * z) ** .6 * (1.25 if t > thot else .7), (0, 0, 0)) for i in range(9) for a in [-1.3 + 2.6 * i / 8] for z in [(t * .75 + i * .37) % 1]]
        S["stool"].pop(t, w("tea") - .15, w("reg") - .1); S["glass"].pop(t, w("tea") - .05, w("reg") - .1); tb = w("tea", "blow") - .1
        if w("tea") + .2 < t < w("reg") - .1:
            kb = ramp(t, tb, tb + .5) * (1 - ramp(t, w("tea", "tea") + .9, w("tea", "tea") + 1.2)); steam += [(GLASS + Vector((.04 * math.sin(i * 2 + t * 2) + .75 * z * kb, -.35 * z * kb, .20 + .62 * z * (1 - .6 * kb))), .75 * math.sin(P * min(1, z + .05)) ** .7, (0, 0, i)) for i in range(7) for z in [(t * .7 + i / 7) % 1]]
            if kb > .05: m = hl(.34, 0, -.12); air += [(m.lerp(GLASS + Vector((.12, -.06, .26)), z) + Vector((0, 0, .05 * math.sin(i * 3))), (.20 * kb, .5, .5), ((GLASS + Vector((0, 0, .26)) - m).to_track_quat("X", "Z").to_euler())) for i in range(9) for z in [(t * 1.9 + i / 9) % 1]]
        # --- regulator and the weak capacitor
        S["reg"].pop(t, w("reg") - .1) if before else S["reg"].show(0); S["dial"].rotation_euler.y = lerp(1.9, -1.3, ramp(t, w("reg", "less") - .1, w("reg", "less") + .7)) + 3.2 * ramp(t, w("weak") - .1, w("weak") + .5); new = w("end", "new") - .15; S["cap2"].pop(t, w("weak", "capacitor") - .45, new - .05); S["cap2"].e.rotation_euler.y = .10 * math.sin(t * 22) * (math.sin(t * 5) > -.2); S["cap3"].pop(t, new + .12, rest + .25) if t > new else S["cap3"].show(0)
        if w("weak", "capacitor") < t < new: steam += [(Vector((1.12, -8.4, 2.70)) + Vector((.05 * math.sin(i * 2), 0, .4 * z)), .6 * math.sin(P * z), (0, 0, i)) for i in range(4) for z in [(t * .8 + i / 4) % 1]]
        puff((1.12, -8.4, 2.4), new + .15, .5)
        # --- back to the copper wire
        puff((0, -7.9, 1.6), fin, 1.7, 18); S["again"].pop(t, fin + .05)
        # --- the mechanic
        cheer = sum(ramp(t, a, a + .25) * (1 - ramp(t, a + 1.3, a + 1.7)) for a in (w("spin", "drags"), w("tilt", "pushes") + .2, w("end", "new") + .2)); shrug = ramp(t, w("flat", "wind") - .3, w("flat", "wind")) * (1 - ramp(t, w("tilt") - .2, w("tilt") + .1))
        for H, As, k in ((S["head"], S["arms"], 1), (S["head2"], S["arms2"], 1 - kl)): H.rotation_euler = (.05 * math.sin(t * 2.1) + .22 * shrug * math.sin(t * 5), .08 * math.sin(t * 3.3) * k - .25 * shrug, .12 * math.sin(t * .9) * k); H.location.z = .94 + .015 * math.sin(t * 5) * k; [setattr(a, "rotation_euler", (0, (-1.6 * cheer - .7 * shrug + .15 * cheer * math.sin(t * 16 + i)) * k, (.5 if i else -.5) * shrug)) for i, a in enumerate(As)]
        for k, x in (("puff", puffs), ("steam", steam), ("dot", dot), ("dot2", dot2), ("air", air), ("drop", drop), ("warm", warm)): place(S[k], x[:len(S[k])])
        self.camera(t); return self.horizon

    def camera(self, t):
        w, h = self.w, HOME; o = lambda x, y, z: tuple(h + Vector((x, y, z))); g = lambda x, y, z: (x, HOME.y + y, z)
        K = [(-1, o(1.4, -8.4, 1.0), o(.05, 0, -.10), 46), (w("wire", "wind") + .3, o(.7, -6.2, .5), o(.22, 0, -.05), 47), (w("wire", "fan"), o(.3, -5.4, .4), o(.12, 0, .02), 48), (w("ring", "bigger") - .1, o(1.9, -6.0, .7), o(0, 0, .02), 48), (w("ring", "still"), o(.9, -5.6, .4), o(0, 0, .04), 50), (w("ring", "balls") + .2, o(.5, -3.9, .3), o(0, 0, .06), 52), (w("on") - .1, o(.2, -6.2, .4), o(-.12, 0, -.10), 46),
             (w("on", "hums"), o(.2, -5.2, .3), o(-.05, 0, .02), 50), (w("why"), o(.1, -4.9, .3), o(0, 0, .08), 50), (w("cap") - .1, o(.4, -5.4, .4), o(.05, 0, .0), 48), (w("cap", "capacitor"), o(.7, -6.4, .5), o(.14, 0, -.12), 46), (w("cap", "half") + .2, o(.4, -5.2, .3), o(0, 0, .05), 50), (w("spin", "runs") + .2, o(.2, -4.9, .3), o(0, 0, .08), 50), (w("spin", "pin") - .5, o(.7, -7.2, .4), o(.42, 0, .06), 46), (w("hang") - .1, o(.7, -7.3, .5), o(.36, 0, .05), 46),
             (self.lift + .7, g(1.0, -10.2, 2.1), g(0, 0, 2.45), 46), (w("hang", "blades"), g(1.4, -10.4, 1.6), g(0, 0, 2.45), 46), (w("flat", "wind"), g(.9, -9.4, 1.2), g(0, 0, 2.5), 46), (w("tilt") - .1, g(1.5, -7.0, 1.7), g(.0, 0, 2.62), 45), (w("tilt", "tilt") + .5, g(1.8, -6.6, 1.8), g(.0, 0, 2.62), 45), (w("tilt", "pushes") + .5, g(1.0, -10.0, 1.7), g(0, 0, 2.0), 46), (w("tilt", "hand") + .3, g(.6, -10.0, 1.6), g(.1, 0, 1.95), 46),
             (w("cool") + .3, g(.9, -9.0, 1.7), g(0, 0, 1.85), 42), (w("cool", "sweat") - .4, g(1.5, -4.6, 1.75), g(-.10, 0, 1.52), 48), (w("cool", "heat") + .8, g(1.6, -4.7, 1.8), g(-.06, 0, 1.62), 47), (w("tea", "blow") - .3, g(1.4, -5.8, 1.5), g(.22, -.2, 1.22), 47), (w("reg") - .2, g(1.3, -6.0, 1.5), g(.25, -.2, 1.25), 47), (w("reg", "regulator") + .4, g(1.0, -10.4, 1.9), g(.28, 0, 2.15), 46), (w("reg", "slowly") + .3, g(1.2, -10.0, 1.9), g(.28, 0, 2.15), 46),
             (w("weak", "capacitor") - .2, g(1.2, -8.8, 2.1), g(.40, -.2, 2.4), 46), (w("end", "new") + .6, g(1.0, -9.6, 1.9), g(.25, 0, 2.1), 46), (w("end", "lie") + .7, g(.7, -10.2, 1.9), g(0, 0, 1.75), 46), (w("end2") - .3, g(.3, -10.0, 1.8), g(0, 0, 1.75), 46), (w("end2", "just") + .7, g(1.0, -4.9, 2.1), g(0, -.2, 1.62), 44), (self.end + 2, g(.9, -4.6, 2.0), g(0, -.2, 1.62), 44)]
        for j in range(1, len(K)): K[j] = (max(K[j][0], K[j - 1][0] + .05), *K[j][1:])
        i = min(max(j for j in range(len(K)) if K[j][0] <= t), len(K) - 2); k = ease((t - K[i][0]) / (K[i + 1][0] - K[i][0])); a, b = K[i], K[i + 1]; q = Vector(a[2]).lerp(Vector(b[2]), k); p = Vector(a[1]).lerp(Vector(b[1]), k)
        p += Vector((.04 * math.sin(t * .7), 0, .03 * math.sin(t * .9 + 1))); f = lerp(a[3], b[3], k); aim(p, q, f); d = q - p; self.horizon = .5 + math.tan(math.atan2(d.z, math.hypot(d.x, d.y))) * f / 36
