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



def granny(S, at, turn, chair):
    """The grandmother in her armchair; at = the seat. Fills S: gran, gh (head), garms, gm (three mouths: calm, smile, sneeze)."""
    q = S["gran"] = Part(None, at); q.e.rotation_euler.z = turn; sari, edge, skin, hair, dark, wood = mat("#8c3f86"), mat("#f0b429"), mat("#8a5636"), mat("#e6e3de"), mat("#1d1a1c"), mat("#8a5a34", "wood"); d = lambda bm, m, at=(0, 0, 0), p=None, sm=True: q.add(bm, m, at, smooth=sm, parent=p)
    d(cyl(.27, .62, "z", 24, r2=.19, bev=.05), sari, (0, 0, .33)); d(ball(.29, (.20, 0, .10), (1.25, 1.0, .62)), sari); d(cyl(.24, .50, "z", 24, r2=.21, bev=.03), sari, (.42, 0, -.20)); d(ringm(.262, .20, .05, "z", 28), edge, (.42, 0, -.42)); d(rod((.02, -.20, .16), (.12, .15, .64), .05, 12), edge); d(ringm(.19, .11, .08, "z", 24), edge, (0, 0, .64)); [d(ball(.075, (.62, s * .11, -.46), (1.5, .8, .6), sub=2), dark) for s in (-1, 1)]
    H = S["gh"] = empty("gh", q.e, (0, 0, .92)); h = lambda bm, m, at=(0, 0, 0): d(bm, m, at, H); h(ball(.26, sq=(1, .95, 1)), skin); h(ball(.275, (-.045, 0, .055), (.98, 1.0, .98)), hair); h(ball(.13, (-.27, 0, .14)), hair)
    for s in (-1, 1): h(ball(.036, (.245, s * .10, .02), (.6, 1, 1.2), sub=2), dark); h(ringm(.082, .066, .02, "x", 24), edge, (.285, s * .10, .02)); h(ball(.05, (.02, s * .265, -.03), sub=2), skin); h(ball(.02, (.03, s * .30, -.09), sub=2), edge)
    h(rod((.29, -.03, .03), (.29, .03, .03), .010, 6), edge); h(ball(.035, (.285, 0, -.05), sub=2), mat("#7a4a2e")); h(ball(.018, (.262, 0, .115), (.5, 1, 1), sub=2), mat("#c0392b")); S["gm"] = []
    h(box(.02, .10, .022, .006), mat("#f7efe4"), (.243, 0, -.13)); S["gm"].append(q.o[-1]); h(tube([Vector((.245 - .012 * abs(i) / 3, .030 * i, -.150 + .0055 * i * i)) for i in range(-3, 4)], .013, 8), mat("#f7efe4")); S["gm"].append(q.o[-1]); h(ball(.05, (.225, 0, -.135), (.6, 1, 1.1), sub=2), dark); S["gm"].append(q.o[-1]); S["garms"] = []
    for s in (-1, 1): a = empty("ga", q.e, (.05, s * .22, .54)); S["garms"].append(a); d(rod((0, 0, 0), (.36, s * .06, -.20), .062, 10), sari, (0, 0, 0), a); d(ball(.07, (.40, s * .06, -.22), sub=2), skin, (0, 0, 0), a)
    for g, p in ((box(.60, .74, .16, .05), (.08, 0, -.06)), (box(.16, .78, 1.05, .06), (-.30, 0, .32)), (box(.62, .14, .40, .05), (.06, -.42, .06)), (box(.62, .14, .40, .05), (.06, .42, .06))): d(g, chair, p, None, False)
    [d(box(.07, .07, .36, .01), wood, (x, y, -.30), None, False) for x in (-.22, .30) for y in (-.36, .36)]


def granny_lives(S, t, sneezes=(), smile=1e9):
    """She breathes and nods; before a sneeze the head goes back, then forward at once."""
    b = max([0] + [ramp(t, a - .55, a - .06) * (1 - ramp(t, a - .02, a + .06)) for a in sneezes]); f = max([0] + [ramp(t, a - .02, a + .07) * (1 - ramp(t, a + .25, a + .8)) for a in sneezes]); hp = ramp(t, smile, smile + .3)
    S["gh"].rotation_euler = (.06 * hp * math.sin(t * 5), -.38 * b + .62 * f + .04 * math.sin(t * 1.6), .10 * math.sin(t * .8)); k = 2 if b > .3 or f > .2 else 1 if hp > .3 else 0
    for i, a in enumerate(S["garms"]): a.rotation_euler = (0, -1.0 * max(b, f) - 1.3 * hp + .1 * hp * math.sin(t * 14 + i), (.42 if i else -.42) * -max(b, f))
    if not S["gran"].o[0].hide_render:
        for i, o in enumerate(S["gm"]): o.hide_render = i != k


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
