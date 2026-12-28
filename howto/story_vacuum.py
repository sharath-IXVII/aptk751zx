"""Raju, his grandmother and the dust: why a broom is not enough, and the vacuum cleaner that he builds. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a vacuum cleaner!", .3),
 ("room", "It is Sunday. Raju is sweeping the room, and grandmother is resting.", .25),
 ("dust", "But look! The broom throws the dust up into the air. Grandmother breathes it in, and she sneezes!", .7),
 ("back", "Slowly, the dust comes down again. On the floor, on the sofa. Why does it never leave?", .45),
 ("why", "A broom only pushes. And dust is so light, even a little wind lifts it. So, can the wind carry it away?", .4),
 ("fan", "Raju takes a fan, and puts it in a tube. The fan throws the air out at the back. Now inside, there is less air.", .35),
 ("rush", "So the air outside rushes in, to fill the empty place. And it brings the dust along!", .4),
 ("bag", "Oh no, the dust flies out again! So he puts a cloth bag in the way. Air goes through the tiny holes, but dust stays inside.", .4),
 ("nozzle", "One more trick, a narrow mouth. The same air must squeeze through, so it goes much faster, and lifts even the dust in a carpet!", .4),
 ("again", "Next Sunday, same room, same dust. One long pull, and the floor is clean! And grandmother? No sneeze, only a smile!", .45),
 ("end", "Your face mask works just like this bag. Air comes in, dust stays out. And what does a vacuum cleaner start with?", .1),
 ("end2", "Just a fan, in a tube.", .9),
]
YELLOW = set("vacuum sweeping dust up sneezes down never pushes light wind carry fan tube throws less rushes brings out bag holes stays narrow squeeze faster carpet pull clean smile mask".split())
MODEL = "vacuum"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a); motor = lambda s: e.hum(s, 120, 210) + soft(e.bp(e.noise(s), 500, 3500), s) * .10; sweep = lambda: e.bp(e.noise(.32), 1800, 7000) * e.np.sin(e.np.pi * e.T(.32) / .32) * .30
    r0, d0, b0, y0, f0, u0, g0, n0, a0, en = (w(k) - .1 for k in ("room", "dust", "back", "why", "fan", "rush", "bag", "nozzle", "again", "end")); up, sn, cl = w("dust", "up"), w("dust", "sneezes"), w("again", "clean")
    return [(w("come") - .1, motor(span(w("come"), r0)), .8), (r0, e.whoosh(.5), .8), *[(r0 + .2 + .785 * k, sweep(), .9) for k in range(int((up + .6 - r0) / .785))], (up - .2, e.whoosh(.9), .9), (sn - .1, sneeze(e), 1), (sn + .9, sneeze(e), .7),
            (b0, e.whoosh(.5), .7), (w("back", "never") - .1, e.pop(), .7), (y0, e.whoosh(.5), .8), (w("why", "pushes") - .2, sweep(), 1), (w("why", "wind") - .1, e.whoosh(1.2), .9), (w("why", "carry") - .1, e.whoosh(1.0), 1),
            (f0, e.whoosh(.5), .8), (w("fan", "fan") - .2, e.pop(), 1), (w("fan", "tube") - .2, e.clank(), .9), (w("fan", "throws") - .3, motor(span(w("fan", "throws") - .3, n0)), .8), (w("rush", "rushes") - .1, e.whoosh(1.0), .9), (w("rush", "brings") - .1, e.whoosh(.8), .7),
            (w("bag", "out") - .1, e.thud(), .7), (w("bag", "bag") - .2, e.pop(), 1), (w("bag", "stays") - .1, e.ding(), .7), (n0, motor(span(n0, a0)), .9), (w("nozzle", "narrow") - .1, e.clank(), .9), (w("nozzle", "faster") - .2, e.whoosh(1.0), 1), (w("nozzle", "carpet") - .1, e.pop(), .8),
            (a0, e.whoosh(.5), .8), (w("again", "pull") - .5, motor(span(w("again", "pull") - .5, cl + .4)), 1.1), (cl - .1, e.ding(), .9), (w("again", "smile") - .1, e.ding(), .7), (en, e.whoosh(.5), .8), (w("end", "mask") - .1, e.pop(), .8), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "fan") - .1, e.pop(), .8), (w("end2", "tube") - .1, e.pop(), .8)]


def sneeze(e):
    s = .75; t = e.T(s); a = e.bp(e.noise(s), 700, 2600) * .5 * e.np.exp(-((t - .12) / .07) ** 2) * .5; b = e.bp(e.noise(s), 1200, 6500) * .55 * (t > .26) * e.np.exp(-e.np.maximum(0, t - .26) * 9); return a + b
