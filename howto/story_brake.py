"""How a disc brake works, built from a disc and two pads. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a disc brake!", .3),
 ("disc", "Take a wheel, and fix a steel disc to it. When the wheel turns, the disc turns too.", .35),
 ("pads", "Now put one rough pad on each side, and squeeze! They grab the disc, and the wheel stops.", .35),
 ("plate", "You can stop a spinning plate the same way, with your two hands.", .35),
 ("heavy", "But a car is very heavy. Your foot alone is not strong enough. So let us use oil!", .35),
 ("oil", "Push a thin piston here, and a wide piston rises there. Oil does not shrink. So a small push becomes ten times stronger!", .4),
 ("pedal", "So your foot pushes the pedal, the oil runs through this pipe, and it presses the pads.", .35),
 ("heat", "But where does the speed go? It becomes heat! Rub your hands fast, and you feel it. This disc can even glow red.", .35),
 ("holes", "So make the disc hollow, with small holes. Air blows through, and cools it down.", .35),
 ("end", "Put it in the car. A cow on the road? Press, and stop! And what did we start with?", .1),
 ("end2", "Just a disc, and two pads.", .9),
]
YELLOW = set("brake wheel steel disc rough pad squeeze grab stops plate hands heavy foot oil thin wide piston rises ten stronger pedal runs presses heat rub glow red hollow holes air cools cow press stop two pads".split())
MODEL = "brake"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a); soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4)
    def spin(s, r=5): return soft(e.bp(e.noise(s), 200, 1200), s) * .4 * (.5 + .5 * e.np.sin(2 * e.np.pi * r * e.T(s)))
    def pour(s): return soft(e.bp(e.noise(s), 300, 1800), s) * .4
    air = lambda s: soft(e.bp(e.noise(s), 300, 1400), s) * .5
    return [(w("come"), spin(1.5), .9), (w("come", "brake") - .1, e.squeal(.6), .7), (w("disc") - .15, e.whoosh(.5), .8), (w("disc", "wheel") - .2, e.pop(), 1), (w("disc", "disc") - .2, e.clank(), 1), (w("disc", "turns") - .1, spin(span(w("disc", "turns"), w("pads", "squeeze"))), 1),
         (w("pads", "pad") - .2, e.pop(), 1), (w("pads", "side") - .2, e.pop(), 1), (w("pads", "squeeze"), e.squeal(1.0), .9), (w("pads", "stops"), e.thud(), .8), (w("plate") - .1, e.whoosh(.5), .8), (w("plate", "spinning") - .3, spin(span(w("plate", "spinning") - .3, w("plate", "two")), 9), .7), (w("plate", "two") - .05, e.thud(), .9),
         (w("heavy") - .1, e.whoosh(.5), .8), (w("heavy", "heavy") - .2, e.hum(1.3, 55, 80), 2), (w("heavy", "foot") - .1, e.pop(), 1), (w("heavy", "oil") - .2, e.pop(), 1), (w("oil", "thin") - .3, e.pop(), 1), (w("oil", "rises") - .5, pour(1.5), 1), (w("oil", "ten") - .1, e.ding(), .8),
         (w("pedal") - .1, e.whoosh(.5), .8), (w("pedal", "pedal") - .2, e.clank(), .8), (w("pedal", "runs") - .1, pour(1.4), 1), (w("pedal", "presses"), e.squeal(1.0), .8), (w("heat") - .1, e.whoosh(.4), .7), (w("heat", "rub") - .1, e.grind(1.3), .8), (w("heat", "glow") - .4, e.hiss(1.6), .7),
         (w("holes", "hollow") - .2, e.pop(), 1), (w("holes", "holes") - .1, e.pop(), 1), (w("holes", "air") - .1, air(span(w("holes", "air"), w("end") - .1)), 1.2), (w("end") - .1, e.whoosh(.5), .8), (w("end"), e.hum(span(w("end"), w("end", "press")), 60, 95), 2), (w("end", "cow"), e.horn(), .5), (w("end", "press") - .1, e.squeal(1.1), 1.2), (w("end", "stop"), e.thud(), .9),
         (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "disc"), e.clank(), .8)]
