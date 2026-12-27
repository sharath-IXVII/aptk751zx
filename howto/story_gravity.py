"""How gravity works, built from a stretched cloth and a ball. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build gravity!", .3),
 ("cloth", "Take a big stretched cloth, and roll a small ball on it. It goes straight.", .35),
 ("heavy", "Now put a heavy ball in the middle. The cloth bends! Roll the small one again, and it falls in.", .35),
 ("space", "A big thing like the Earth bends space in a similar way. We call it gravity.", .4),
 ("apple", "So an apple falls down. But the apple pulls the Earth too! The Earth is just too heavy to notice.", .35),
 ("race", "Now drop a stone and a feather. The feather is slow, but only because of the air!", .3),
 ("vac", "Take the air away, and drop them again. Look, they land together!", .4),
 ("moon", "Then why does the Moon not fall on us? It is falling, all the time!", .3),
 ("throw", "Throw a ball, and it lands here. Throw it faster, and it lands far away.", .3),
 ("orbit", "Throw it so fast that the ground curves away under it, and it never lands. That is an orbit!", .4),
 ("tide", "The Moon pulls us too. It lifts the sea, and we get tides.", .35),
 ("jump", "The Moon is small, so its pull is weak. If you jump one step here, there you jump six!", .8),
 ("end", "So gravity holds your feet, the sea, and the Moon. And what did we start with?", .1),
 ("end2", "Just a cloth, and a ball.", .9),
]
YELLOW = set("gravity cloth ball straight heavy bends falls earth space apple down pulls stone feather slow air together moon falling faster far curves never orbit lifts sea tides small weak jump six feet".split())
MODEL = "gravity"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4)
    def rolling(s): return soft(e.lp(e.noise(s), 420), s) * .5
    air = lambda s: soft(e.bp(e.noise(s), 300, 1400), s) * .5
    def sea(s): return soft(e.bp(e.noise(s), 200, 1500), s) * .35 * (.6 + .4 * e.np.sin(2 * e.np.pi * .5 * e.T(s)))
    whoop = lambda: e.sweep(300, 760, .5, 5) * .35
    return [(w("come"), e.whoosh(.8), .6), (w("come", "gravity"), e.ding(), .7), (w("cloth", "cloth") - .2, e.pop(), 1), (w("cloth", "roll") - .1, rolling(1.8), 1),
            (w("heavy", "heavy") - .1, e.pop(), 1), (w("heavy", "middle") - .05, e.thud(), 1.1), (w("heavy", "roll") - .1, rolling(max(.8, w("heavy", "falls") - w("heavy", "roll") + .4)), 1), (w("heavy", "falls") + .4, e.clank(), .5),
            (w("space") - .1, e.whoosh(.6), .8), (w("space", "bends") - .2, whoop(), .8), (w("space", "gravity"), e.ding(), .7), (w("apple") - .1, e.whoosh(.5), .8), (w("apple", "falls") + .45, e.thud(), .8), (w("apple", "pulls") - .1, whoop(), .7),
            (w("race") - .1, e.whoosh(.5), .8), (w("race", "stone") - .2, e.pop(), 1), (w("race", "feather") - .2, e.pop(), 1), (w("race", "slow") - .05, e.thud(), 1), (w("race", "air") - .2, air(1.3), 1),
            (w("vac", "air") - .3, air(1.4), 1.2), (w("vac", "together") - .02, e.thud(), 1.1), (w("vac", "together") + .3, e.ding(), .7),
            (w("moon") - .1, e.whoosh(.6), .8), (w("moon", "falling") - .1, whoop(), .7), (w("throw") - .1, e.whoosh(.4), .7), (w("throw", "throw") - .05, e.whoosh(.5), .8), (w("throw", "lands") - .1, e.thud(), .7), (w("throw", "faster") - .1, e.whoosh(.6), .9), (w("throw", "far"), e.thud(), .7),
            (w("orbit", "fast") - .1, e.whoosh(1.1), 1.1), (w("orbit", "orbit") - .05, e.ding(), .9), (w("tide") - .1, e.whoosh(.5), .7), (w("tide", "lifts") - .3, sea(max(1.5, w("jump") - w("tide", "lifts"))), 1.2),
            (w("jump") - .1, e.whoosh(.5), .8), (w("jump", "one") - .1, e.pop(), .9), (w("jump", "six") - .3, whoop(), .9), (w("end") - .1, e.whoosh(.5), .8), (w("end", "feet") - .1, e.pop(), .8), (w("end", "sea") - .1, e.pop(), .8), (w("end", "moon") - .1, e.pop(), .8), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "ball") - .05, e.thud(), .8)]
