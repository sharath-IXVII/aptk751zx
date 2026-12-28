"""What every film shares: the place, the mechanic, puffs and streams of dots, turning things, and the camera.
A film is a class Movie(Film) with build() (makes the parts), motion() (how far things have turned), act(t) (where everything is at time t) and shots() (the camera)."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix
import world
from look import *
from train import Part, _cloud, along, ease, lerp, place, ramp
from engine import driver, jeep

TAU, P = 2 * math.pi, math.pi


def pool(n, bm, m, sm=True, ink=False):
    me = bpy.data.meshes.new("d"); bm.to_mesh(me); bm.free(); sm and me.shade_smooth(); me.materials.append(m); return [put("d", me, idx=None if ink else 0) for _ in range(n)]


POOLS = dict(dust=lambda: pool(170, ball(.024, sq=(1.3, .9, .8), sub=1), mat("#8f6b42")), puff=lambda: pool(90, _cloud(), mat("#fff3dc"), ink=True), steam=lambda: pool(24, _cloud(), mat("#f4f7f7", glow=.95)), smoke=lambda: pool(40, _cloud(), mat("#8d8790"), ink=True), dot=lambda: pool(70, ball(.034, sub=2), mat("#ffe14a", glow=1.2)), cool=lambda: pool(120, ball(.034, sub=2), mat("#59c8ff", glow=1.1)),
             drop=lambda: pool(130, ball(.034, sub=2), mat("#7fd2ff", glow=1.05)), warm=lambda: pool(70, ball(.034, sub=2), mat("#ff5b3a", glow=1.1)), wind=lambda: pool(60, ball(.5, sq=(1, .035, .035), sub=2), mat("#e6fbff", glow=1)), spark=lambda: pool(40, box(.11, .012, .012, 0), mat("#fff6b0", glow=1.2), False))


class Film:
    USE = ("puff", "dot", "wind")      # which pools the film needs
    def __init__(self, tl):
        self.tl = {l["id"]: l for l in tl["lines"]}; self.end = tl["dur"]; self.dt = 1 / 240; self.T = np.arange(int(self.end / self.dt) + 2) * self.dt; self.S = {}; world.build(rail=False); self.fx = self.fz = 0
        self.pools = {k: POOLS[k]() for k in dict.fromkeys(("puff", *self.USE))}; self.colours(); self.build(); self.motion()
    def w(self, id, word=None, n=0):
        l = self.tl[id]
        if word is None: return l["t0"]
        return [x for x in l["words"] if x[3] == word][n][1]
    def last(self, id): return self.tl[id]["words"][-1][2]
    # --- movement over time
    def q(self, a, b): x = np.clip((self.T - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)                    # 0 -> 1 between two moments
    def hold(self, a, b, r=.4): return self.q(a, a + r) * (1 - self.q(b, b + r))                                 # on from a to b
    def turned(self, v): return np.cumsum(v) * self.dt                                                           # speed -> how far
    def at(self, A, t): return float(np.interp(t, np.arange(len(A)) * self.dt, A))
    # --- things to build with
    def colours(self):
        c = self.c = {k: mat(v, "metal") for k, v in dict(iron="#59626d", dark="#33383f", steel="#aab3ba", light="#d3dade", brass="#e2b24a", copper="#c96a35", blue="#3f7fa8", red="#c04a35").items()}
        c.update({k: mat(v, "wood") for k, v in dict(wood="#b5733f", wood2="#a4632f", wood3="#c98a50").items()}); c.update({k: mat(v) for k, v in dict(orange="#ee7a2b", white="#f3ead6", tyre="#2f3136", navy="#28406e").items()})
    def bench(self, at=(0, -7.5), half=1.25):
        c = self.c; B = Part(None, (*at, 0))
        for i in range(4): B.add(box(2 * half + .4, .36, .09, .012), [c["wood"], c["wood3"], c["wood2"], c["wood"]][i], at=(0, -.55 + .37 * i, 1.13))
        for x in (-half, half):
            for y in (-.55, .5): B.add(box(.13, .13, 1.1, .012), c["wood2"], at=(x, y, .54))
        B.add(box(2 * half - .1, .07, .13, .01), c["wood3"], at=(0, -.55, .7)); return B
    def mechanic(self, at, turn=-.75, stand=1.0, par=None):
        """The mechanic on a wooden box; at = where the feet are."""
        S = self.S; S["man"], S["head"], S["arms"] = driver(par, at); S["man"].e.rotation_euler.z = turn
        if stand: S["man"].add(box(.6, .6, stand, .02), self.c["wood3"], at=(0, 0, -stand / 2))
    def stick(self, r, m, seg=10):
        o = Part(None); o.add(cyl(r, 1, "z", seg), m, smooth=True); return o
    def span(self, s, a, b):
        """Puts a stick between two points."""
        a, b = Vector(a), Vector(b); d = b - a; s.show(1); e = s.e; e.location = (a + b) / 2; e.rotation_mode = "QUATERNION"; e.rotation_quaternion = d.to_track_quat("Z", "Y"); e.scale = (1, 1, max(.001, d.length))
    # --- one moment
    def puff(self, c, t0, r=1.0, n=9, life=.6):
        k = (self.t - t0) / life
        if 0 < k < 1:
            q = random.Random(int(t0 * 100))
            for i in range(n): a = TAU * (i + q.random() * .6) / n; d = r * (.5 + .8 * (1 - (1 - k) ** 2)); self.F["puff"].append((Vector(c) + Vector((1.25 * d * math.cos(a), d * math.sin(a) * .8, .1 + .3 * k * q.random())), q.uniform(.6, 1.35) * r * (1 - k) ** .6 * min(1, k * 8) * .85, (0, 0, q.random() * 6)))
    def between(self, part, t, *spans):
        """Pops a part in and out for several spans of time."""
        for a, b in spans:
            if t < b + .35: return part.pop(t, a, b)
        part.show(0)
    def moods(self, t, cheer=(), shrug=()):
        """The mechanic (and the driver) breathe, look around, cheer and shrug at the given moments."""
        S = self.S; up = max([0] + [ramp(t, a, a + .25) * (1 - ramp(t, a + 1.2, a + 1.6)) for a in cheer]); no = max([0] + [ramp(t, a, a + .3) * (1 - ramp(t, a + 1.2, a + 1.5)) for a in shrug])
        for h, a in (("head", "arms"), ("head2", "arms2")):
            if h in S: S[h].rotation_euler = (.05 * math.sin(t * 2.1) + .22 * no * math.sin(t * 5), .08 * math.sin(t * 3.3) - .25 * no, .12 * math.sin(t * .9)); S[h].location.z = .94 + .015 * math.sin(t * 5); [setattr(o, "rotation_euler", (0, -1.6 * up - .7 * no + .15 * up * math.sin(t * 16 + i), (.5 if i else -.5) * no)) for i, o in enumerate(S[a])]
    def drive(self, t, x, v, on=True):
        """The jeep at x with speed v: wheels, shaking, wind."""
        S = self.S; S["car"].e.location = (x, 0, .06 + .012 * math.sin(t * 34) * on)
        for e in S["wh"]: e.rotation_euler.y = x / .46
        if v > 2 and on: self.F["wind"] += [((x - 4 + ((i * 1.7 - t * 9) % 12), -1.6 - .4 * (i % 3), .7 + (i * .57) % 2.2), (.9 * min(1, v / 5), 1, 1), (0, 0, 0)) for i in range(12)]
    def pose(self, t):
        self.t = t; self.F = {k: [] for k in self.pools}; self.act(t)
        for k, o in self.pools.items(): place(o, self.F[k][:len(o)])
        self.camera(t); return self.horizon
    def camera(self, t):
        """shots(): (time, where the camera is, what it looks at, lens, 1 if it travels with self.fx, self.fz). Two shots .05 s apart make a cut."""
        if not hasattr(self, "K"):
            self.K = [(*k, 0)[:5] if len(k) < 5 else k for k in self.shots()]
            for j in range(1, len(self.K)): self.K[j] = (max(self.K[j][0], self.K[j - 1][0] + .04), *self.K[j][1:])
        K = self.K; view = lambda k: (Vector(k[1]) + Vector((self.fx * k[4], 0, self.fz * k[4])), Vector(k[2]) + Vector((self.fx * k[4], 0, self.fz * k[4])), k[3])
        i = min(max(j for j in range(len(K)) if K[j][0] <= t), len(K) - 2); gap = K[i + 1][0] - K[i][0]; k = ease((t - K[i][0]) / gap) if gap > .06 else 1;   # a cut shows the new view at once, together with the new things
        a, b = view(K[i]), view(K[i + 1]); q = a[1].lerp(b[1], k); p = a[0].lerp(b[0], k)
        if abs(a[0].x - b[0].x) > 4 and gap > .06: ra, rb = a[0] - a[1], b[0] - b[1]; g0, g1 = math.atan2(ra.y, ra.x), math.atan2(rb.y, rb.x); g1 += TAU * round((g0 - g1) / TAU); g = lerp(g0, g1, k); d = lerp(ra.xy.length, rb.xy.length, k); p = Vector((q.x + d * math.cos(g), q.y + d * math.sin(g), q.z + lerp(ra.z, rb.z, k)))   # walk around, not through
        p += Vector((.04 * math.sin(t * .7), 0, .03 * math.sin(t * .9 + 1))); f = lerp(a[2], b[2], k); aim(p, q, f); d = q - p; self.horizon = .5 + math.tan(math.atan2(d.z, math.hypot(d.x, d.y))) * f / 36


# --- more things films share
def serp(x0, x1, z0, z1, rows, n=7):
    """A snake of pipe in the x-z plane: starts at (x0, z0), runs to x1 and back, ends in the row at z1. Gives the points."""
    dz = (z1 - z0) / (rows - 1); r = abs(dz) / 2; s = 1 if x1 > x0 else -1; pts = []
    for i in range(rows):
        d = s if i % 2 == 0 else -s; a, b = (x0, x1) if i % 2 == 0 else (x1, x0); z = z0 + dz * i; pts += [Vector((a + (0 if i == 0 else d * r), 0, z)), Vector((b - (0 if i == rows - 1 else d * r), 0, z))]
        if i < rows - 1: pts += [Vector((b - d * r + d * r * math.sin(P * k / n), 0, z + dz / 2 * (1 - math.cos(P * k / n)))) for k in range(1, n)]
    return pts


def tube(pts, r, seg=10):
    b = bmesh.new()
    for u, v in zip(pts, pts[1:]): rod(tuple(u), tuple(v), r, seg, bm=b)
    return b


def hand(q, s, skin, sleeve):
    """An open hand with its sleeve; fingers up, palm at x = 0 looking to -s."""
    q.add(box(.13, .44, .46, .045, at=(s * .065, 0, 0)), skin, smooth=True); q.add(rod((s * .065, 0, -.20), (s * .20, .02, -.62), .12, 18), skin, smooth=True); q.add(rod((s * .15, .015, -.48), (s * .30, .03, -.95), .17, 20), sleeve, smooth=True)
    for i in range(4): a, b = Vector((s * .06, -.165 + .11 * i, .18)), Vector((s * .06, -.185 + .123 * i, .18 + (.36, .44, .42, .30)[i])); q.add(rod(a, b, .054, 12), skin, smooth=True); q.add(ball(.054, tuple(b), sub=2), skin, smooth=True)
    a, b = Vector((s * .07, -.20, -.06)), Vector((s * .08, -.42, .16)); q.add(rod(a, b, .056, 12), skin, smooth=True); q.add(ball(.056, tuple(b), sub=2), skin, smooth=True)


def bottle(q, glass, liquid, cap, k=1.0, full=.6):
    """A bottle standing on z = 0, about .62 k high."""
    q.add(lathe([(0, 0), (.13 * k, 0), (.145 * k, .02 * k), (.145 * k, .62 * k * full), (0, .62 * k * full)], "z", 28), liquid, smooth=False); q.add(lathe([(.135 * k, .62 * k * full), (.14 * k, .40 * k), (.05 * k, .52 * k), (.05 * k, .60 * k), (0, .60 * k)], "z", 28), glass); q.add(cyl(.058 * k, .06 * k, "z", 20, at=(0, 0, .62 * k)), cap); q.add(box(.20 * k, .02, .13 * k, .004, at=(0, -.142 * k, .20 * k)), mat("#f3ead6"))


def seated(film, at, turn, chair):
    """The mechanic sitting in an armchair; at = the seat."""
    S, c = film.S, film.c; S["man"], S["head"], S["arms"] = driver(None, at); m = S["man"]; m.e.rotation_euler.z = turn
    for s in (-1, 1): a, b, f = (0, s * .12, .08), (.44, s * .13, .10), (.48, s * .13, -.40); [m.add(rod(u, v, .075, 14), c["navy"], smooth=True) for u, v in ((a, b), (b, f))]; m.add(ball(.075, b, sub=2), c["navy"], smooth=True); m.add(ball(.085, (.54, s * .13, -.44), (1.5, .8, .7), sub=2), c["white"], smooth=True)
    for g, p in ((box(.56, .66, .16, .05), (.08, 0, -.06)), (box(.16, .70, .95, .06), (-.26, 0, .28)), (box(.60, .14, .40, .05), (.06, -.38, .06)), (box(.60, .14, .40, .05), (.06, .38, .06))): m.add(g, chair, at=p)
    [m.add(box(.07, .07, .34, .01), c["wood2"], at=(x, y, -.30)) for x in (-.22, .28) for y in (-.33, .33)]
