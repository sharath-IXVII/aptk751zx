"""Films from short scene descriptions. A story_KEY.py has scene(m, g): it runs once and says what is there and what happens when. Times are words: "line", "line.word", "line.word-.3".
    m.cut("rain", "road")                    a new chapter from this line on; places: bench, road, room, yard. Things belong to the chapter they are made in (off = the next cut).
    m.cam("rain.stop", (x, y, z) or thing, dist, yaw, pitch)     the camera glides there (at a cut it jumps); yaw > 0 = from the right
    q = m.thing(at, on="line.word").add(mesh, colour, at)        pops in at the word; m.prop("bulb", at, ...) = ready-made things from props.py; q.sub(at) = a part that moves by itself
    q.go(ref, at, dur, "IN" for a hit, "OUT", "LINE")  q.rot(ref, (x, y, z), dur)  q.size(ref, k, dur)  q.spin(axis, turns per second, on, off)  q.sway(axis, amount, per second, on, off)  q.shake(amount, on, off)  q.paint(ref, colour)  q.off(ref)  q.again(line)
    m.flow(colour, points, n, on, off)  m.burst(colour, at, ref)  m.cloud(colour, at, size, n, on, off)  m.arrow(ref, at, way, colour)  m.rain(on, off)  m.night(on, off)
    p = m.person("raju", at, turn)  p.cheer(ref)  p.shrug(ref)  p.walk(ref, at, dur)  p.arms(on, off, angle)     g = the mesh tools (box, cyl, ball, rod, ringm, lathe, tube, gear)"""
from cast import *
from vacuum import flow as stream
from kit import _cloud
import topic, props
B = -7.5; FLOOR = .34; TOP = 1.175; X = dict(x=0, y=1, z=2)          # the bench is at y = B, its top at TOP
import sys; sys.modules.setdefault("quick", sys.modules[__name__])
col = lambda c, kind="paint": c if not isinstance(c, (str, list)) else mat(c, kind)


class Thing(Part):
    def setup(self, m, on=None, off=None, vis=None):
        self.m = m; self.base = Vector(self.e.location); self.rot0 = Vector(self.e.rotation_euler); self.vis = vis if vis is not None else [[on, off, len(m.cuts) - 1]]; self.L, self.Q, self.Z, self.live, self.pt = [], [], [], [], []; self.follow = None; m.things.append(self); return self
    def add(self, bm, c="#aab3ba", at=(0, 0, 0), rot=(0, 0, 0), smooth=None, kind="paint", ink=True):
        o = Part.add(self, bm, col(c, kind), at, rot, True if smooth is None else smooth)
        if smooth is None: o.data.set_sharp_from_angle(angle=.7) if hasattr(o.data, "set_sharp_from_angle") else None
        if not ink: o.pass_index = 0
        return self
    def sub(self, at=(0, 0, 0), rot=(0, 0, 0), on=None):
        q = Thing(self.e, at); q.e.rotation_euler = rot; return q.setup(self.m, vis=self.vis if on is None else None, on=on)
    def go(self, ref, at, dur=.7, how=""): self.L.append((ref, (*at, how), dur)); return self
    def turn(self, ref, r, dur=.6): self.Q.append((ref, r, dur)); return self
    rot = turn
    def size(self, ref, k, dur=.6): self.Z.append((ref, k, dur)); return self
    def noshade(self): [setattr(o, "visible_shadow", False) for o in self.o]; return self
    def spin(self, axis="y", hz=1, on=None, off=None): self.live.append(("spin", X[axis], hz * TAU, on, off, len(self.m.cuts) - 1)); return self
    def sway(self, axis="y", a=.1, hz=1, on=None, off=None): self.live.append(("sway", X[axis], (a, hz * TAU), on, off, len(self.m.cuts) - 1)); return self
    def bob(self, axis="z", a=.1, hz=1, on=None, off=None): self.live.append(("bob", X[axis], (a, hz * TAU), on, off, len(self.m.cuts) - 1)); return self
    def shake(self, a=.02, on=None, off=None): self.live.append(("shake", 0, a, on, off, len(self.m.cuts) - 1)); return self
    def paint(self, ref, c, i=None, kind="paint"): self.pt.append((ref, col(c, kind), i)); return self
    def off(self, ref): self.vis[-1][1] = ref; return self
    def again(self, line=None): self.vis.append([line, None, len(self.m.cuts) - 1]); return self
    def where(self, t):
        p = self.base.copy()
        for a, d, v in self.L_:
            if t < a: break
            u = min(1, (t - a) / d) if d else 1; p = p.lerp(Vector(v[:3]), dict(IN=u * u, OUT=1 - (1 - u) ** 2, LINE=u).get(v[3], ramp(t, a, a + d) if d else 1))
        return p
    def fix(self):
        R = self.m.R; order = lambda q: sorted(((R(r), d, v) for r, v, d in q), key=lambda x: x[0]); self.L_, self.Q_, self.Z_ = order(self.L), order(self.Q), order(self.Z); self.v_ = sorted((R(a, c), R(b, c + 1), a is not None) for a, b, c in self.vis); self.live_ = [(k, x, v, R(a, c), R(b, c + 1)) for k, x, v, a, b, c in self.live]; self.pt_ = sorted(((R(r), c, i) for r, c, i in self.pt), key=lambda x: x[0]); self.m0 = getattr(self, "m0", None) or [o.data.materials[0] for o in self.o]
    def play(self, t):
        v = next((v for v in self.v_ if v[0] <= t < v[1] + (.2 if v[2] else 0)), None)
        if not v: return self.show(0)
        self.pop(t, v[0], v[1] if v[2] else 1e9) if v[2] else self.show(1); e = self.e; p = self.where(t); q = self.rot0.copy(); z = Vector(getattr(self, "zoom", (1, 1, 1)))
        for a, d, r in self.Q_:
            if t >= a: q = q.lerp(Vector(r), ramp(t, a, a + d) if d else 1)
        for a, d, k in self.Z_:
            if t >= a: s = ramp(t, a, a + d) if d else 1; z = z.lerp(Vector(k if not isinstance(k, (int, float)) else (k,) * 3), s)
        for k, x, a, on, off in self.live_:
            if t < on: continue
            if k == "spin": u, r = min(t, off + .5) - on, .5; q[x] += a * (u * u / (2 * r) if u < r else u - r / 2) - (a * (min(t, off + .5) - off) ** 2 / (2 * .5) if t > off else 0)
            elif t < off + .3:
                g = ramp(t, on, on + .3) * (1 - ramp(t, off, off + .3))
                if k == "sway": q[x] += a[0] * math.sin(a[1] * (t - on)) * g
                elif k == "beat": u = (a[1] * (t - max(on, 0))) % 1; z = z * (1 - a[0] * g * math.exp(-((u - .15) / .08) ** 2) - .55 * a[0] * g * math.exp(-((u - .42) / .08) ** 2))   # beat = (how much, per second)
                elif k == "door": u = (a[1] * (t - max(on, 0)) + a[2]) % 1; q[x] += -a[0] * 1.0 * g * min(1, max(0, 1.6 * math.sin(TAU * u)))   # door = (open angle, per second, when)
                elif k == "breathe": z = z * (1 - a[0] * g * math.sin(TAU * a[1] * t))   # breathe = (how much, per second), big when a bob of the same speed is low
                elif k == "wave": p.x += a[0] * g * math.sin(TAU * (a[1] * (t - max(on, 0)) - a[2])) * (1 if t - on > a[2] / a[1] else 0)   # a wave that runs along: (how far, per second, how late)
                elif k == "bob": p[x] += a[0] * math.sin(a[1] * (t - on)) * g
                else: p += Vector((math.sin(t * 71), 0, math.sin(t * 83 + 1))) * a * g
        if self.m0 and not self.keep:
            for i, o in enumerate(self.o): o.data.materials[0] = next((c for a, c, j in reversed(self.pt_) if t >= a and j in (None, i)), self.m0[i]) if self.pt_ else self.m0[i]
        e.location = p; e.rotation_euler = q; f = z; e.scale = [max(.001, a * b) for a, b in zip(e.scale, f)]


def rope(m, a, on=None, off=None, L=1.0, c="#e9d9a8", w=.026):
    """Hangs down from a, L long; q.size(ref, (1, 1, length)) pulls it in or out."""
    q = m.thing(a, on=on, off=off).add(G.rod((0, 0, 0), (0, 0, -1), w, 8), c, ink=False); q.zoom = (1, 1, L); return q


class Person(Thing):
    """moves by itself: breathes, looks around; and cheers, shrugs, walks when told."""
    def cheer(self, *r): self.ch += r; return self
    def shrug(self, *r): self.sh += r; return self
    def arms(self, on=None, off=None, a=0, wide=0): self.hd.append((on, off, a, wide, len(self.m.cuts) - 1)); return self
    def walk(self, ref, at, dur=1.5): self.wk.append((ref, dur)); return self.go(ref, at, dur)
    def sneeze(self, *r): self.nod += r; return self
    def fix(self): super().fix(); R = self.m.R; self.ch_, self.sh_, self.nod_ = [[R(x) - .1 for x in q] for q in (self.ch, self.sh, self.nod)]; self.hd_ = [(R(a, c), R(b, c + 1), x, w) for a, b, x, w, c in self.hd]; self.wk_ = [(R(a), d) for a, d in self.wk]
    def play(self, t):
        super().play(t); s = self.id; up = max([0] + [ramp(t, a, a + .25) * (1 - ramp(t, a + 1.2, a + 1.6)) for a in self.ch_]); no = max([0] + [ramp(t, a, a + .3) * (1 - ramp(t, a + 1.2, a + 1.5)) for a in self.sh_]); nod = max([0] + [ramp(t, a, a + .12) * (1 - ramp(t, a + .3, a + .8)) for a in self.nod_])
        self.head.rotation_euler = (.05 * math.sin(t * 2.1 + s) + .22 * no * math.sin(t * 5), .06 * math.sin(t * 3.3 + s) - .25 * no + .6 * nod, .14 * math.sin(t * .9 + s)); wk = max([0] + [math.sin(P * min(1, max(0, (t - a) / d))) ** .4 for a, d in self.wk_ if a < t < a + d]); self.e.location.z += .05 * wk * abs(math.sin(t * 9))
        h = next(((x, w, ramp(t, a, a + .3) * (1 - ramp(t, b - .2, b + .1))) for a, b, x, w in self.hd_ if a <= t < b + .1), (0, 0, 0))
        for i, a in enumerate(self.arm): sg = .5 if i else -.5; a.rotation_euler = (0, -1.6 * up - .7 * no + .15 * up * math.sin(t * 16 + i) + h[0] * h[2] + .5 * wk * math.sin(t * 9 + P * i), sg * no - 2 * sg * h[1] * h[2])


class Quick(Film, Arrows):
    USE = ()
    def __init__(self, tl, story): self.story = story; self.cuts, self.things, self.cams, self.fl, self.nights, self.rains, self.ars, self.places = [], [], [], [], [], [], [], {}; Film.__init__(self, tl)
    def R(self, ref, cut=None):
        """When: a word reference, or (None) the beginning of a chapter."""
        if ref is None: return -1 if cut == 0 else self.end + 5 if cut >= len(self.cuts) else topic.when(self.tl, self.cuts[cut]) - .1
        return topic.when(self.tl, ref)
    # --- what a scene can say
    def cut(self, line, place="bench", cam=None, **k):
        self.cuts.append(line); key = (place, *sorted(k.items()))
        if key in self.places: self.places[key].vis.append([None, None, len(self.cuts) - 1])
        elif place in ("bench", "room", "yard"): q = Thing(None, (0, 0, 0)).setup(self); self.places[key] = q; getattr(props, "place_" + place)(q, self, **k)
        t, d, y, p = cam or dict(bench=((0, B, 1.95), 6.4, 4, 6), road=((0, 0, 1.4), 9.0, 6, 5), room=((0, B, 1.75), 8.6, 3, 5), yard=((0, B, 1.5), 8.0, 4, 6))[place]; self.cams.append((None, len(self.cuts) - 1, t, d, y, p)); return self
    def cam(self, ref, at, dist=5, yaw=0, pitch=6): self.cams.append((ref, 0, at, dist, yaw, pitch)); return self
    def thing(self, at=(0, 0, 0), rot=(0, 0, 0), on=None, off=None): q = Thing(None, at); q.e.rotation_euler = rot; return q.setup(self, on, off)
    def prop(self, name, at=(0, 0, 0), rot=(0, 0, 0), on=None, off=None, **k): q = self.thing(at, rot, on, off); r = getattr(props, name)(q, **k); return r or q
    def person(self, kind="raju", at=(0, B, 0), turn=-.6, on=None, off=None, size=1.0, stand=0):
        if kind == "raju": q, h, a = driver(None, at)
        else: q, h, a = props.human(Part(None, at), **props.KINDS[kind])
        q.__class__ = Person; q.e.rotation_euler.z = turn; q.head, q.arm = h, a; q.ch, q.sh, q.hd, q.wk, q.nod = [], [], [], [], []; q.id = len(self.things); stand and q.add(box(.6, .6, stand, .02), "#c98a50", at=(0, 0, -stand / 2), smooth=False, kind="wood"); q.setup(self, on, off); size != 1 and q.size(self.cuts[0], size, 0); return q
    def jeep(self, at=(0, 0, 0), on=None, off=None):
        S = {}; jeep(S); q = S["car"]; q.__class__ = Thing; q.e.location = at; q.setup(self, on, off); q.wh = S["wh"]; q.add(ball(.001), "#33383f"); return q
    def flow(self, c, pts, n=40, on=None, off=None, r=1.0, lanes=1.0, speed=1.0, spread=.06):
        k = [p if len(p) == 3 and not isinstance(p[0], (int, float)) else (p, spread, speed) for p in pts]; k = [(Vector(p) + Vector((0, .12, 0)), w, v) for p, w, v in k]; self.fl.append(("flow", c, (k, n, lanes, r), on, off, len(self.cuts) - 1)); return self
    def burst(self, c, at, ref, n=40, speed=2.0, life=1.0, fall=3.0, r=1.0): self.fl.append(("burst", c, (at, n, speed, life, fall, r), ref, None, len(self.cuts) - 1)); return self
    def cloud(self, c, at, size=(.4, .2, .4), n=40, on=None, off=None, r=1.0, wild=.04, hz=1.0): self.fl.append(("cloud", c, (at, size, n, r, wild, hz), on, off, len(self.cuts) - 1)); return self
    def arrow(self, ref, at, way, c="#ffcf3a", off=None): self.ars.append([ref, at, way, c, off, len(self.cuts) - 1]); return self
    def sky(self, c="#8fc4e6", y=-5.3, on=None, off=None):
        """A plain backdrop just behind the things (no shadows on it): high in the sky, inside a machine, space..."""
        return self.thing((0, y, 3), on=on, off=off).add(box(14, .05, 14, 0), mat(c, glow=.92), smooth=False, ink=False)
    def night(self, on=None, off=None): self.nights.append((on, off, len(self.cuts) - 1)); return self
    def rain(self, on=None, off=None, x=0, y=0): self.rains.append((on, off, x, y, len(self.cuts) - 1)); return self
    # --- the film
    def build(self):
        self.story.scene(self, G); self.S["ar"] = []; self.arrows(tuple(a[3] for a in self.ars)); self.dots = {}
        for k, c, a, *_, j in self.fl:   # dots of one colour share one pool, as big as the busiest moment can need
            d = self.dots.setdefault(c, {}); d[j] = d.get(j, 0) + (a[2] if k == "cloud" else a[1])
        for c, ns in self.dots.items(): self.pools[c] = pool(min(400, max(ns.values())), _cloud() if c in ("smoke", "steam") else ball(.034, sub=2), mat("#8d8790") if c == "smoke" else mat("#f4f7f7", glow=.95) if c == "steam" else mat(c, glow=1.1), ink=c == "smoke")
        if self.rains: self.pools["wind"] = POOLS["wind"]()
    def motion(self):
        [q.fix() for q in self.things]; R = self.R; self.fl_ = [(k, c, a, R(x, i), R(y, i + 1)) for k, c, a, x, y, i in self.fl]; self.cam_ = sorted(((R(r, c), r is None, a, d, math.radians(y), math.radians(p)) for r, c, a, d, y, p in self.cams), key=lambda x: x[0]); self.ar_ = [(R(r), a, v, R(o, i + 1)) for r, a, v, c, o, i in self.ars]; self.nt_ = [(R(a, c), R(b, c + 1)) for a, b, c in self.nights]; self.rn_ = [(R(a, c), R(b, c + 1), x, y) for a, b, x, y, c in self.rains]
    def spot(self, a, t):
        if isinstance(a, tuple) and isinstance(a[0], Thing): return a[0].where(t) + Vector(a[1])
        return a.where(t) if isinstance(a, Thing) else Vector(a)
    def act(self, t):
        F = self.F
        for q in self.things:
            q.play(t)
            if hasattr(q, "wh"): [setattr(e, "rotation_euler", (0, q.e.location.x / .46, 0)) for e in q.wh]
            if type(q) is Thing and q.v_ and q.vis[0][0] and not q.e.parent: [self.puff(q.where(a) + Vector((0, -.3, .1)), a, .5, 6, .45) for a, _, p in q.v_ if p and 0 < t - a < .5]
        for i, (a, at, v, off) in enumerate(self.ar_): self.point(i, self.spot(at, t), v, ramp(t, a, a + .3) * (1 - ramp(t, off - .15, off)))
        for k, c, a, on, off in self.fl_:
            if not on <= t < off + (a[3] if k == "burst" else .3): continue
            if k == "flow": F[c] += [(p, r * ramp(t, on, on + .4) * (1 - ramp(t, off, off + .3)), e) for p, r, e in stream(a[0], a[1], t, a[2], 0, a[3])]
            elif k == "cloud":
                at, sz, n, r, wild, hz = a; c0 = self.spot(at, t); g = ramp(t, on, on + .4) * (1 - ramp(t, off, off + .3))
                for i in range(n): q = random.Random(i); F[c].append((c0 + Vector([s * q.uniform(-1, 1) + wild * math.sin(TAU * hz * t * q.uniform(.6, 1.4) + 9 * q.random()) for s in sz]), r * g * q.uniform(.7, 1.2), (0, 0, i)))
            elif t < on + a[3]:
                at, n, sp, life, fall, r = a; z = t - on; c0 = self.spot(at, on)
                for i in range(n): q = random.Random(i); u = Vector((q.gauss(0, 1), q.gauss(0, .5), q.gauss(.4, 1))).normalized() * sp * q.uniform(.4, 1); p = c0 + u * z - Vector((0, 0, fall / 2 * z * z)); F[c].append((p, r * (1 - z / life) ** .5, (0, 0, i)))
        for a, b, x, y in self.rn_:
            if a <= t < b: rain(self, t, x, 1, y - 2.2)
    def camera(self, t):
        q = [c for c in self.cam_ if c[0] <= t] or self.cam_[:1]; i = len(q) - 1
        def view(j):
            a, cut, at, d, y, p = q[j]; z = max(0, t - a); v = [self.spot(at, t), d * (1 - .05 * min(1, z / 7)), y, p]
            if j == 0 or cut: return v
            k = ramp(t, a, a + 1.1)
            if k >= 1: return v
            o = view(j - 1); return [o[0].lerp(v[0], k), *[lerp(m, n, k) for m, n in zip(o[1:], v[1:])]]
        c, d, y, p = view(i); at = c + d * Vector((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p))); at += Vector((.03 * math.sin(t * .7), 0, .025 * math.sin(t * .9 + 1))); aim(at, c, 45); w = c - at; self.horizon = .5 + math.tan(math.atan2(w.z, math.hypot(w.x, w.y))) * 45 / 36
    def tone(self, x, L, t):
        """Night: everything turns blue and dark, only what shines stays bright and glows."""
        k = max([0] + [1 if a <= t < b else 0 for a, b in self.nt_])
        if not k: return x
        import cv2
        e = np.clip(L["emit"].max(-1) * 3, 0, 1)[..., None]; d = x * np.array([.60, .40, .32], np.float32); y = d * (1 - e) + x * e; h = cv2.GaussianBlur((x * e).astype(np.float32), (0, 0), x.shape[0] / 60); return np.clip(y + .7 * h, 0, 255)


import look as G0
class _G:
    """All mesh tools in one place."""
    def __getattr__(self, k): return globals()[k] if k in globals() else getattr(G0, k)
G = _G()


class Movie(Quick): pass
