"""How a geyser (electric water heater) works, built from a coil of wire. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a geyser!", .3),
 ("coil", "Take a coil of special wire, and give it current. The current has to squeeze through, so the wire gets red hot! Your toaster does the same.", .35),
 ("coat", "But water and current together are dangerous! So hide the wire in a metal tube, and pack it with white powder. Heat passes, current does not.", .35),
 ("tank", "Now put it in a steel tank, and fill it with water. The water near the tube heats up, and rises. The cold water sinks down.", .35),
 ("pipes", "So let cold water in at the bottom, and take hot water from the top. Open the tap, and the cold water pushes the hot water out!", .35),
 ("foam", "But the heat slips out through the wall. So wrap it in thick foam, like a sweater.", .35),
 ("strip", "And when does it stop? Join two different metals. When they get hot, one grows more, so the strip bends, and cuts the current!", .4),
 ("valve", "If that ever fails, the water swells, and the pressure goes up, like in a pressure cooker. So this small valve opens, and lets it out.", .35),
 ("end", "Close it, switch it on, and enjoy a warm bath! And what did we start with?", .1),
 ("end2", "Just a coil of wire.", .9),
]
YELLOW = set("geyser coil wire current squeeze red hot toaster dangerous metal tube powder heat tank rises cold sinks bottom top tap pushes foam sweater two metals bends cuts swells pressure cooker valve opens warm bath".split())
MODEL = "geyser"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a)
    def pour(s): return soft(e.bp(e.noise(s), 300, 2200), s) * .4
    def simmer(s): return soft(e.lp(e.noise(s), 500), s) * .5 * (.7 + .3 * e.np.sin(2 * e.np.pi * 7 * e.T(s)))
    return [(w("come"), pour(1.4), .8), (w("coil") - .1, e.whoosh(.5), .8), (w("coil", "coil") - .2, e.pop(), 1), (w("coil", "current") - .1, e.zap(), .7), (w("coil", "red") - .5, e.hiss(1.4), .6), (w("coil", "toaster") - .4, e.pop(), 1), (w("coil", "same") - .1, e.clank(), .6),
            (w("coat", "dangerous") - .3, e.zap(), 1), (w("coat", "tube") - .2, e.clank(), .9), (w("coat", "powder") - .5, e.whoosh(.7), .7), (w("coat", "passes") - .1, e.ding(), .6),
            (w("tank") - .1, e.whoosh(.5), .8), (w("tank", "tank") - .3, e.clank(), 1), (w("tank", "fill"), pour(1.6), 1.1), (w("tank", "heats") - .2, simmer(span(w("tank", "heats"), w("pipes"))), .9),
            (w("pipes", "bottom") - .4, e.pop(), 1), (w("pipes", "top") - .4, e.pop(), 1), (w("pipes", "tap") - .1, e.clank(), .7), (w("pipes", "tap") + .2, pour(span(w("pipes", "tap"), w("foam") - .3)), 1.1),
            (w("foam", "slips") - .1, e.hiss(1.2), .5), (w("foam", "foam") - .3, e.whoosh(.6), .8), (w("strip") - .1, e.whoosh(.5), .8), (w("strip", "two") - .2, e.pop(), 1), (w("strip", "hot") - .1, e.hiss(1.2), .5), (w("strip", "cuts") - .1, e.thud(), .8), (w("strip", "cuts") - .05, e.zap(), .6),
            (w("valve") - .1, e.whoosh(.5), .8), (w("valve", "swells") - .1, simmer(1.8), 1.1), (w("valve", "cooker") - .2, e.hiss(1.2), .9), (w("valve", "opens") - .1, e.pop(), 1), (w("valve", "opens"), e.hiss(1.8), 1),
            (w("end", "close") - .1, e.clank(), 1), (w("end", "switch") - .05, e.pop(), 1), (w("end", "warm") - .4, pour(span(w("end", "warm") - .4, w("end2") - .3)), 1), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "coil") - .1, e.pop(), .8)]
