"""Sounds of the story scenes in road.py. (The lines are in long_KEY.py. No Blender here: the voice machine reads this file too.)"""


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def last(i): return L[i]["words"][-1][2]
    span = lambda a, b: max(.6, b - a); motor = lambda s, f=50: e.hum(s, f, f * 1.3); out = []
    def think(i): return [(last(i) + .15 + .4 * k, e.pop(), .6) for k in range(3)]   # three soft ticks while the viewer thinks
    if "stop" in L: out = [(.1, motor(span(.1, w("stop", "coughs")), 60), 1.8), *[(w("stop", "coughs") + .28 * k, e.thud(), 1) for k in range(4)], (w("stop", "stops"), e.hiss(1.4), 1), (w("open", "opens") + .1, e.clank(), 1), *think("ask"), (w("come") - .1, e.whoosh(.8), .8), *[(w("come", "piece") + .28 * i, e.pop(), 1) for i in range(5)], (w("come", "out"), e.ding(), .8)]
    elif "red" in L: out = [(.05, motor(span(.05, w("red", "dies")), 58), 1.8), (w("yes") + .3, e.horn(), .5), (w("red", "stops") - .2, e.squeal(.6), .6), (w("red", "dies") - .15, e.thud(), 1.4), (w("red", "dies") + .1, e.hiss(1), .8), *think("guess1"), (w("ans1", "joined") - .1, e.ding(), .8)]
    elif "smooth" in L: out = [(.05, motor(span(.05, w("slow2")), 58), 1.8), (w("slow2"), motor(span(w("slow2"), w("slow2", "slides")), 90), 2), (w("slow2", "slides"), e.squeal(1.2), .4), *think("guess2"), (w("ans2", "strength") - .1, e.ding(), .9)]
    else: out = [(.05, motor(span(.05, w("reach", "wedding") + .5), 60), 1.8), (w("reach", "time") - .1, e.horn(), .6), (w("reach", "time") + .5, e.ding(), .9), (w("sis") - .1, e.whoosh(.8), .7), *[(w("sis") + .5 * k, e.pop(), .8) for k in range(8)], *think("ques"), (last("ques") + .3, e.ding(), .8)]
    return out
