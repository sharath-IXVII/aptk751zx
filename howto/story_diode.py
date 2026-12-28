"""How a diode works, built from one small crystal. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a diode!", .3),
 ("half", "Take a small silicon crystal. Fill this half with extra electrons, and that half with empty seats.", .35),
 ("wall", "In the middle, a few electrons jump into the seats. Then the jumping stops, and a thin wall is left.", .35),
 ("push", "Now connect a battery. It pushes the electrons over the wall, and the bulb lights up!", .35),
 ("turn", "Turn the battery around. It pulls the electrons back, the wall grows thick, and nothing flows!", .4),
 ("door", "So it is a one way door. Like the valve in a cycle tube. Air goes in, but it cannot come out.", .35),
 ("home", "But why do we need it? The current at home runs forward and back, fifty times a second!", .3),
 ("one", "Your phone wants only one direction. One diode stops the backward half. But then half is wasted.", .35),
 ("four", "So put four diodes in a ring. Now both halves reach the phone the same way. This sits in every charger!", .4),
 ("led", "And some diodes know one more trick. When an electron drops into a seat, it gives out light. That is an LED!", .35),
 ("end", "So your charger and the street light use the same little door. And what did we start with?", .1),
 ("end2", "Just a small crystal.", .9),
]
YELLOW = set("diode silicon crystal electrons empty seats jump wall battery bulb lights thick nothing one way door valve air forward back fifty phone backward half wasted four ring charger drops light led street".split())
MODEL = "diode"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a)
    def buzz(s): t = e.T(s); return soft(.13 * (e.np.sin(2 * e.np.pi * 100 * t) + .5 * e.np.sin(2 * e.np.pi * 200 * t)), s)
    air = lambda s: soft(e.bp(e.noise(s), 600, 3000), s) * .4
    return [(w("come"), e.ding(), .7), (w("half") - .1, e.whoosh(.5), .8), (w("half", "crystal") - .2, e.pop(), 1), (w("half", "extra") - .1, e.whoosh(.5), .6), (w("half", "empty") - .1, e.pop(), .9), (w("wall", "jump") - .1, e.pop(), .8), (w("wall", "jump") + .15, e.pop(), .7), (w("wall", "wall") - .2, e.thud(), .6),
            (w("push", "battery") - .3, e.clank(), .8), (w("push", "pushes") - .1, e.zap(), .6), (w("push", "bulb") - .1, e.ding(), .9), (w("turn", "turn") - .05, e.whoosh(.6), 1), (w("turn", "pulls") - .1, e.whoosh(.5), .7), (w("turn", "thick") - .1, e.thud(), .9),
            (w("door") - .1, e.whoosh(.5), .8), (w("door", "goes") - .7, air(1.0), 1), (w("door", "out") - .5, air(.6), .9), (w("door", "out") - .05, e.thud(), .7), (w("home") - .1, e.whoosh(.5), .8), (w("home", "forward") - .2, buzz(span(w("home", "forward") - .2, w("one") - .1)), .9),
            (w("one") - .1, e.whoosh(.4), .6), (w("one", "stops") - .1, e.thud(), .8), (w("four") - .1, e.whoosh(.5), .8), (w("four", "four") - .2, e.pop(), 1), (w("four", "ring") - .2, e.pop(), 1), (w("four", "phone") - .1, e.ding(), .8),
            (w("led") - .1, e.whoosh(.5), .8), (w("led", "drops"), e.sweep(900, 300, .4, 6) * .4, .8), (w("led", "light") - .1, e.ding(), .9), (w("end") - .1, e.whoosh(.5), .8), (w("end", "street") - .1, e.ding(), .6), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "crystal") - .1, e.pop(), .8)]
