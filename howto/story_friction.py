"""How friction works, built from a box on the floor. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build friction!", .3),
 ("box", "Push a heavy box. It does not move! Something is holding it from below.", .35),
 ("zoom", "Look closely. Even a smooth floor has tiny hills, and so does the box. The hills lock into each other.", .35),
 ("slide", "Push harder, and the hills break free. Now the box slides, and it is a little easier to push.", .35),
 ("match", "But rubbing makes heat. Strike a match, and it gets so hot that it burns!", .35),
 ("oil", "Pour oil in between, and the hills float apart. That is why a machine needs oil.", .35),
 ("wheel", "Or put the box on wheels. A wheel does not rub, it rolls. Now one finger is enough!", .35),
 ("ice", "So is friction bad? Try to walk on ice! Your foot slips back, and down you go.", .4),
 ("walk", "To walk, your foot pushes the ground back, and friction pushes you forward.", .35),
 ("tyre", "A tyre moves a car the same way. In the rain, these grooves throw the water out, so the rubber can still grip the road.", .35),
 ("end", "So friction stops you, and friction moves you. And what did we start with?", .1),
 ("end2", "Just a box, on the floor.", .9),
]
YELLOW = set("friction heavy box holding tiny hills lock harder slides easier rubbing heat match burns oil float machine wheels rolls finger ice slips walk back forward tyre rain grooves water grip stops moves floor".split())
MODEL = "friction"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 6) * e.np.minimum(1, (s - e.T(s)) * 6); span = lambda a, b: max(.6, b - a)
    def scrape(s): return soft(e.bp(e.noise(s), 150, 1100), s) * .5 * (.75 + .25 * e.np.sin(2 * e.np.pi * 9 * e.T(s)))
    def rain(s): return soft(e.bp(e.noise(s), 1500, 7000), s) * .22
    def pour(s): return soft(e.bp(e.noise(s), 300, 1800), s) * .4
    return [(w("come"), scrape(1.2), .8), (w("box") - .1, e.whoosh(.5), .7), (w("box") + .05, e.thud(), 1), (w("box", "not") - .1, scrape(.6), .5), (w("zoom") - .1, e.whoosh(.6), .8), (w("zoom", "lock") - .1, e.clank(), .7),
            (w("slide", "harder") - .1, scrape(.7), .6), (w("slide", "free") - .1, e.pop(), 1), (w("slide", "slides") - .3, scrape(span(w("slide", "slides"), w("match") - .1)), .9), (w("match") - .1, e.whoosh(.4), .6), (w("match", "strike") - .1, scrape(.6), 1.1), (w("match", "burns") - .7, e.hiss(1.6), 1.2),
            (w("oil") - .1, e.whoosh(.5), .8), (w("oil", "oil") - .1, pour(1.4), 1), (w("oil", "machine") - .4, e.whoosh(.5), .7), (w("oil", "machine"), e.hum(1.6, 60, 90), 1.6),
            (w("wheel") - .1, e.whoosh(.5), .8), (w("wheel", "wheels") - .2, e.pop(), 1), (w("wheel", "rolls") - .2, e.lp(e.noise(2.0), 300) * .3, 1), (w("wheel", "finger") - .1, e.pop(), .8),
            (w("ice") - .1, e.whoosh(.5), .8), (w("ice", "slips") - .1, e.sweep(700, 250, .5, 5) * .4, .8), (w("ice", "down") - .05, e.thud(), 1.2), (w("walk") - .1, e.whoosh(.5), .8), (w("walk", "back") - .1, scrape(.5), .8), (w("walk", "forward") - .1, e.pop(), .9),
            (w("tyre") - .1, e.whoosh(.5), .8), (w("tyre"), e.hum(span(w("tyre"), w("tyre", "rain") - .2), 70, 110), 1.6), (w("tyre", "rain") - .3, rain(span(w("tyre", "rain") - .3, w("end") - .1)), 1), (w("tyre", "throw") - .1, pour(1.4), .9),
            (w("end") - .1, e.whoosh(.5), .8), (w("end", "stops") - .1, e.squeal(.8), 1), (w("end", "moves") - .1, e.hum(1.6, 70, 110), 1.6), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "box") - .1, e.thud(), 1)]
