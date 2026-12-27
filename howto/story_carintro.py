"""The opening of the long car film."""
LINES = [
 ("move", "You turn a key, press a pedal, and more than a thousand kilos start to roll. But how?", .3),
 ("under", "What is really happening, under your feet?", .3),
 ("come", "Come, let's build a car, piece by piece, and find out!", .5),
]
YELLOW = set("key pedal thousand roll under build piece out".split())
MODEL = "carintro"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None): return L[i]["t0"] if x is None else next(q[1] for q in L[i]["words"] if q[3] == x)
    return [(.1, e.hum(1.2, 40, 55), 1.4), (w("move", "press"), e.hum(max(1, w("come") - w("move", "press")), 50, 85), 1.8), (w("move", "roll") - .2, e.whoosh(1.4), .9), (w("under", "under") - .1, e.clank(), .8), (w("come") - .1, e.whoosh(.8), .8), *[(w("come", "piece") + .28 * i, e.pop(), 1) for i in range(5)], (w("come", "out"), e.ding(), .8)]
