"""Opening of the long car film: the jeep starts and drives, the hood opens, and its parts jump out one by one."""
from kit import *


class Movie(Film):
    USE = ("puff", "wind", "smoke")
    def build(self):
        S, c = self.S, self.c; jeep(S); S["bits"] = []; b = lambda: S["bits"].append(Part(None)) or S["bits"][-1]
        q = b(); q.add(ringm(.40, .32, .95, "z", 44), mat("#7d95a6", "metal")); [q.add(ringm(.46, .40, .07, "z", 44, at=(0, 0, z)), c["iron"]) for z in (-.42, .42)]
        q = b(); q.add(cyl(.30, .30, "z", 40, at=(0, 0, .25), bev=.02), c["light"]); q.add(ringm(.307, .29, .04, "z", 40, at=(0, 0, .33)), c["dark"]); q.add(box(.10, .09, .55, .012, at=(0, 0, -.18)), c["blue"]); q.add(ringm(.13, .07, .13, "y", 28, at=(0, 0, -.48)), c["blue"])
        q = b(); q.add(cyl(.46, .09, "y", 56, bev=.015), c["blue"]); q.add(ringm(.45, .24, .05, "y", 56, at=(0, -.06, 0)), mat("#8a4b2a", "ground", 9)); q.add(cyl(.10, .18, "y", 28), c["steel"])
        q = b(); q.add(gear(36, .48, .14, "y", depth=.05, hole=.36), c["brass"]); q.add(cyl(.11, .18, "y", 28), c["brass"]); [q.add(rod((.1 * math.cos(a), 0, .1 * math.sin(a)), (.4 * math.cos(a), 0, .4 * math.sin(a)), .045, 8), c["brass"]) for a in np.arange(4) * TAU / 4]
        q = b(); q.add(lathe([(.26, -.12), (.46, -.12), (.50, -.08), (.50, .08), (.46, .12), (.26, .12), (.26, -.12)], "y", 40), c["tyre"]); q.add(cyl(.27, .15, "y", 32), c["light"]); q.add(cyl(.09, .27, "y", 20), c["brass"]); [q.add(cyl(.045, .19, "y", 12, at=(.17 * math.cos(a), 0, .17 * math.sin(a))), c["dark"]) for a in np.arange(5) * TAU / 5]
    def motion(self):
        w, q = self.w, self.q; a = w("move", "press"); b = w("under"); self.V = 4.6 * q(a, a + 2.4) * (1 - q(b, w("come") + .2)); self.X = self.turned(self.V); self.t1 = w("come", "piece") - .15
    def act(self, t):
        S, w, F = self.S, self.w, self.F; x, v = self.at(self.X, t), self.at(self.V, t); self.fx = x; self.drive(t, x, v); S["hood"].rotation_euler.y = -1.15 * ramp(t, w("come") - .1, w("come") + .4)
        F["smoke"] += [((x - 2.1 - 1.4 * u, -.55, .55 + .5 * u), (.4 + 1.0 * u) * (1 - u) ** .5, (0, 0, i)) for i in range(8) for u in [(t * 1.1 + i / 8) % 1]]
        for i, p in enumerate(S["bits"]):
            t0 = self.t1 + .28 * i; p.pop(t, t0); k = ramp(t, t0, t0 + .7); a = Vector((x + 1.0, -.2, 1.3)); z = Vector((x - 2.7 + 1.35 * i, -1.5, 2.95 + (.12 if i % 2 else 0))); p.e.location = a.lerp(z, k) + Vector((0, 0, .9 * math.sin(P * k) + .05 * math.sin(t * 2 + i))); p.e.rotation_euler = (0, (t - t0) * (.7 if i > 1 else 0), .5 * math.sin(t * .9 + i) if i < 2 else .25 * math.sin(t + i)); self.puff((x + 1.0, -.3, 1.5), t0 + .02, .5, 7)
        self.moods(t, (w("come") + .5, w("come", "out")), (w("move", "how") - .2,))
    def shots(self):
        w = self.w; return [(-1, (5.2, -7.2, 1.6), (.5, 0, 1.15), 42, 1), (w("move", "press"), (4.6, -7.6, 1.7), (.4, 0, 1.15), 42, 1), (w("under"), (3.2, -8.6, 2.3), (0, 0, 1.25), 42, 1), (w("come") + .3, (1.6, -9.4, 2.4), (0, -.3, 1.75), 41, 1), (w("come", "out"), (.6, -9.6, 2.5), (0, -.5, 1.9), 41, 1), (self.end + 2, (.2, -9.4, 2.5), (0, -.5, 1.9), 41, 1)]
