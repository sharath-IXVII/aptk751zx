"""How a gearbox works, built from two wheels with teeth. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a gearbox!", .3),
 ("two", "Take a small wheel with teeth, and a big one. Join them. Turn one, and the other turns too.", .35),
 ("slow", "The small one goes around three times, the big one just once. So the big one is slow, but three times stronger!", .35),
 ("cycle", "You know this from a cycle. On a hill, you pick the easy gear. Your legs go fast, but the climb feels light.", .35),
 ("car", "A car needs the same. To start, it needs strength. On the highway, it needs speed.", .35),
 ("box", "So put three pairs in one box. The engine turns the lower shaft, but the upper gears spin freely. The wheel stands still. That is neutral!", .35),
 ("first", "Now slide this ring. It locks one gear to the shaft. That is first gear. Slow, but strong!", .3),
 ("second", "Slide it the other way, and you get second. Then comes third. Fast, but with less force.", .35),
 ("lever", "And your gear lever? It only pushes these rings.", .3),
 ("rev", "And reverse? Put one small gear in between, and everything turns backwards!", .4),
 ("end", "Put it in the car, and off we go! And what did we start with?", .1),
 ("end2", "Just two wheels with teeth.", .9),
]
YELLOW = set("gearbox small big join turn other three once slow stronger cycle hill easy light strength speed pairs freely still neutral ring locks first strong second third fast force lever pushes reverse backwards go two teeth".split())
MODEL = "gearbox"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def teeth(s, r, g=.35):   # gear teeth clicking r times a second
        x = e.np.zeros(int(s * e.SR)); t = e.T(.03); c = e.bp(e.noise(.03), 1800, 6000) * e.np.exp(-t * 160)
        for k in range(int(s * r)): i = int(k / r * e.SR); m = min(len(c), len(x) - i); x[i:i + m] += c[:m]
        t = e.T(s); return g * x[:len(t)] * e.np.minimum(1, t * 8) * e.np.minimum(1, (s - t) * 8)
    span = lambda a, b: max(.6, b - a)
    def motor(s, f=55): return e.hum(s, f, f * 1.6)
    return [(w("come", "gearbox") - .3, e.ding(), .8), (w("come"), teeth(1.4, 14), .8), (w("two") - .15, e.whoosh(.5), .8), (w("two", "small") - .1, e.clank(), .8), (w("two", "big") - .1, e.clank(), 1), (w("two", "join") + .1, e.thud(), .9), (w("two", "turn") - .1, teeth(span(w("two", "turn"), w("slow") - .2), 12), 1),
         (w("slow", "three") - .3, teeth(span(w("slow", "three"), w("slow", "once") + .3), 18), 1), (w("slow", "once") + .1, e.ding(), .7), (w("slow", "stronger") - .9, teeth(1.9, 12), 1), (w("slow", "stronger") - .1, e.thud(), .6),
         (w("cycle") - .1, e.whoosh(.6), .8), (w("cycle", "cycle") - .1, e.pop(), 1), (w("cycle", "legs") - .2, teeth(span(w("cycle", "legs"), w("car") - .4), 16), .8), (w("car") - .1, e.whoosh(.6), .8), (w("car", "start") - .1, motor(span(w("car", "start"), w("car", "highway")), 45), 1.6), (w("car", "highway") - .1, motor(span(w("car", "highway"), w("box") - .1), 80), 1.8), (w("car", "highway"), e.whoosh(1.6), 1),
         (w("box") - .1, e.whoosh(.6), .8), *[(w("box", "pairs") - .3 + .22 * i, e.clank(), .7) for i in range(3)], (w("box", "engine") - .2, e.pop(), 1), (w("box", "engine"), teeth(span(w("box", "engine"), w("first")), 11, .25), 1), (w("box", "wheel") - .2, e.pop(), 1), (w("box", "neutral"), e.ding(), .6),
         (w("first", "ring") - .1, e.pop(), 1), (w("first", "locks"), e.clank(), 1.2), (w("first", "locks") + .1, teeth(span(w("first", "locks"), w("second", "way")), 8), 1), (w("second", "way") + .1, e.clank(), 1.1), (w("second", "third") + .1, e.clank(), 1.1), (w("second", "third") + .3, teeth(span(w("second", "third"), w("lever")), 22), .9),
         (w("lever", "lever") - .3, e.pop(), 1), (w("lever", "pushes"), e.clank(), 1), (w("lever", "pushes") + .7, e.clank(), 1), (w("rev", "small") - .1, e.pop(), 1), (w("rev", "small") + .5, e.clank(), 1), (w("rev", "backwards") - .2, teeth(1.7, 9), 1), (w("rev", "backwards"), e.ding(), .7),
         (w("end") - .1, e.whoosh(1.1), 1), (w("end") + 1.0, e.thud(), 1), (w("end", "go") - .1, motor(span(w("end", "go"), w("end2")), 60), 2), (w("end", "go"), e.horn(), .5), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "teeth"), e.clank(), .8)]
