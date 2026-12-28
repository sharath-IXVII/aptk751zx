"""Who and what plays in the stories from real life: the cow, the haystack, the rain, arrows. Used by abs.py and later films."""
from kit import *
from gravity import arrow


def cow(S, at=(0, 0, 0)):
    """The cow, head to -x. Fills S: cow, ch (head), tail."""
    q = S["cow"] = Part(None, at); hide, spot, horn, dark, red, brass = mat("#f1e6d2"), mat("#8a5230"), mat("#e9d9a8"), mat("#33383f", "metal"), mat("#c04a35"), mat("#e2b24a", "metal"); q.add(ball(.5, sq=(1.15, .62, .68), sub=4), hide, at=(0, 0, 1.02), smooth=True)
    for x, y, z, r in ((.12, -.27, 1.14, .17), (-.30, -.24, .98, .13), (.36, -.20, .90, .10)): q.add(ball(r, sq=(1.1, .30, .9)), spot, at=(x, y, z), smooth=True)
    [q.add(rod((x, y, .75), (x, y, .08), .075, 14), hide, smooth=True) for x in (-.36, .34) for y in (-.17, .17)]; [q.add(cyl(.085, .10, "z", 14, at=(x, y, .05)), dark) for x in (-.36, .34) for y in (-.17, .17)]; H = S["ch"] = empty("ch", q.e, (-.55, -.10, 1.35)); f = lambda bm, m, **k: q.add(bm, m, parent=H, smooth=True, **k)
    f(rod((.22, .06, -.18), (-.02, 0, .04), .15, 16), hide); f(ball(.20, sq=(1.1, .85, .95)), hide, at=(-.06, 0, .08)); f(ball(.13, sq=(1.1, 1.0, .75)), mat("#e3a58c"), at=(-.24, -.02, .0)); [f(ball(.022, sub=2), dark, at=(-.33, s * .05 - .04, .02)) for s in (-1, 1)]; [f(ball(.034, sub=2), dark, at=(-.15, s * .135 - .01, .13)) for s in (-1, 1)]; [f(ball(.09, sq=(.5, 1.3, .55), sub=2), spot, at=(.02, s * .24, .12)) for s in (-1, 1)]; [f(tube([Vector((0, s * .10, .22)), Vector((-.02, s * .17, .32)), Vector((-.06, s * .15, .42))], .028, 8), horn) for s in (-1, 1)]; f(ringm(.17, .145, .05, "x", 24, at=(.13, .03, -.09)), red); f(ball(.045, sub=2), brass, at=(.05, -.02, -.27))
    S["tail"] = empty("tl", q.e, (.56, 0, 1.15)); q.add(rod((0, 0, 0), (.10, 0, -.55), .025, 8), hide, parent=S["tail"], smooth=True); q.add(ball(.06, (.11, 0, -.60), (1, 1, 1.5), sub=2), spot, parent=S["tail"], smooth=True)


def cow_lives(S, t): S["ch"].rotation_euler = (0, .10 * math.sin(t * 2.4), -.5 + .15 * math.sin(t * 1.3)); S["tail"].rotation_euler.x = .4 * math.sin(t * 4)


def hay(S, at, r=1.35, h=2.0):
    """A big haystack: a round heap with straws that stick out."""
    q = S["hay"] = Part(None, at); m = mat(["#c99a35", "#ddb14a", "#efc967"], "ground", 7); st = mat(["#d2a53e", "#f3d47a", "#fbe59a"]); q.add(lathe([(r, 0), (r * 1.04, h * .18), (r * .93, h * .45), (r * .66, h * .74), (r * .30, h * .94), (0, h)], "z", 40), m, smooth=True); R = random.Random(5); b = bmesh.new()
    for i in range(170):
        a, u = R.uniform(0, TAU), R.uniform(.03, .95); k = r * 1.03 * (1 - u ** 2.2) ** .75; p = Vector((k * math.cos(a), k * math.sin(a), h * u)); d = Vector((math.cos(a) + R.uniform(-.8, .8), math.sin(a) + R.uniform(-.8, .8), R.uniform(-.2, .9))).normalized() * R.uniform(.12, .26); rod(p - d * .4, p + d, .014, 5, bm=b)
    q.add(b, st).pass_index = 0; return q


def rain(film, t, x, k=1, y0=-2.2, n=60):
    """Falling rain around x, and it is all in the pool "wind"."""
    film.F["wind"] = [((x - 3.2 + 6.4 * ((i * .618) % 1), y0 + 3.0 * ((i * .37) % 1), 4.6 * (1 - ((t * 1.9 + i * .271) % 1))), (.32 * k, .7, .7), (0, P / 2 - .12, 0)) for i in range(n)]


class Arrows:
    """Mix-in: self.arrows(colours) in build, self.point(i, from, vector, on) in act."""
    def arrows(self, cols=("#ffcf3a", "#ff5a3a"), r=.055):
        self.S["ar"] = []
        for m in cols: q = Part(None); arrow(q, mat(m, glow=1.05), r); q.e.rotation_mode = "QUATERNION"; self.S["ar"].append(q)
    def point(self, i, a, d, on):
        q = self.S["ar"][i]; L = Vector(d).length * on; q.show(1 if on > .03 and L > .02 else 0); q.e.location = a; q.e.rotation_quaternion = Vector(d).to_track_quat("Z", "Y"); k = max(.5, min(1.3, L * 1.6)); q.e.scale = (k, k, max(.001, L))
