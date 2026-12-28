"""Raju, the rain and the cow: why wheels lock, and the ABS brake that he builds. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build an ABS brake!", .3),
 ("rain", "It is raining. Raju is driving home, and he is fast.", .25),
 ("cow", "Suddenly, a cow on the road! He presses the brake hard. The wheels lock, and the jeep slides straight on, even when he turns!", .3),
 ("hay", "The cow jumps away, and Raju lands in the hay. He is safe. But why did his jeep not listen?", .45),
 ("why", "Look at the tyre. A rolling tyre holds the road. A locked tyre only slides on the water, and it cannot steer.", .35),
 ("foot", "So press, leave, press, leave? Right idea! But a foot is too slow.", .35),
 ("ring", "So Raju builds a helper. A ring with teeth turns with the wheel, and a sensor counts every tooth.", .35),
 ("stop", "If the teeth suddenly stop, a small computer knows, the wheel is locked!", .35),
 ("valve", "It closes a valve, the brake lets go, and the wheel rolls again. Then it squeezes again. Up to fifteen times a second!", .4),
 ("again", "Next week, same rain, same road, same cow! Raju presses hard, and turns. This time the tyres hold, and he goes around her!", .45),
 ("end", "So if your brake pedal shakes one day, do not be afraid. That is ABS, saving you. And what does it start with?", .1),
 ("end2", "Just a ring, with teeth.", .9),
]
YELLOW = set("abs raining fast cow lock slides straight turns jumps hay safe why rolling holds locked water steer press leave slow ring teeth sensor counts stop computer valve go rolls squeezes fifteen same hold around shakes saving".split())
MODEL = "abs"
LOOK = "rain"      # the film look of real.py: evening, wet road, street lamps


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a)
    rain = lambda s: soft(e.bp(e.noise(s), 1500, 7000), s) * .20; motor = lambda s: e.hum(s, 60, 95); skid = lambda s: soft(e.bp(e.noise(s), 300, 1600), s) * .4
    r0, ho, a0, en = w("rain") - .1, w("why") - .1, w("again") - .1, w("end") - .1; p, h = w("cow", "presses"), w("hay", "hay") - .3
    return [(w("come"), e.ding(), .7), (r0, rain(span(r0, ho)), 1), (r0, motor(span(r0, p)), 1.7), (w("cow", "cow") - .15, moo(e), .9), (p - .05, e.squeal(.7), .7), (w("cow", "lock") - .2, e.clank(), 1), (p + .3, skid(span(p + .3, h)), 1),
            (w("hay", "jumps") - .1, e.whoosh(.5), 1), (w("hay", "jumps") + .1, moo(e), .7), (h, e.thud(), 1.4), (h + .05, e.whoosh(.7), 1), (w("why") - .1, e.whoosh(.5), .8), (w("why", "holds") - .1, e.pop(), .8), (w("why", "locked") - .15, e.clank(), 1), (w("why", "slides") - .1, skid(1.4), .9),
            (w("foot") - .1, e.whoosh(.5), .8), *[(w("foot", x, n) - .02, e.thud(), .7) for x, n in (("press", 0), ("leave", 0), ("press", 1), ("leave", 1))], (w("foot", "idea") - .1, e.ding(), .7),
            (w("ring") - .1, e.whoosh(.5), .8), (w("ring", "ring") - .2, e.pop(), 1), (w("ring", "wheel") - .2, e.pop(), 1), (w("ring", "sensor") - .2, e.pop(), 1), *[(w("ring", "counts") + .11 * k, e.pop(), .35) for k in range(12)],
            (w("stop", "stop") - .2, e.squeal(.5), .8), (w("stop", "computer") - .1, e.zap(), .6), (w("stop", "locked") - .1, e.ding(), .8), (w("valve", "valve") - .1, e.clank(), 1), (w("valve", "go") - .1, e.hiss(.5), .8), *[(w("valve", "squeezes") + .5 * k, e.thud(), .7) for k in range(6)],
            (a0, rain(span(a0, en)), 1), (a0, motor(span(a0, en)), 1.6), (w("again", "cow") - .15, moo(e), .9), *[(w("again", "presses") + .16 * k, e.thud(), .45) for k in range(9)], (w("again", "around") + .3, e.ding(), .9),
            (w("end") - .1, e.whoosh(.5), .8), *[(w("end", "shakes") - .1 + .13 * k, e.thud(), .5) for k in range(8)], (w("end", "saving") - .1, e.ding(), .7), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "ring") - .1, e.pop(), .8)]


def moo(e):
    import math
    s = 1.0; t = e.T(s); f = 150 + 45 * e.np.sin(math.pi * t / s); ph = 2 * math.pi * e.np.cumsum(f) / 48000
    x = sum(e.np.sin(k * ph) / k ** 1.1 for k in range(1, 9)); return .16 * e.lp(x, 900) * e.np.minimum(1, t * 8) * e.np.minimum(1, (s - t) * 4)
