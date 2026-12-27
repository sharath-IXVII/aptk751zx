"""How a car engine works, built from a metal tube. LINES: id, spoken text, silence after it."""
LINES = [
 ("tube", "Take a strong metal tube, and close the top with a lid. We are going to turn this into a car engine!", .3),
 ("piston", "Now slide a plug inside, that can go up and down. This is the piston.", .3),
 ("spray", "Fill it with air, and a tiny spray of petrol.", .15),
 ("spark", "Now give it a spark. Boom! The hot gas pushes the piston down.", .4),
 ("prob", "But wait. This only jumps up and down. A car needs something that turns!", .15),
 ("crank", "So join the piston to a bent shaft, the crankshaft. It works like your leg on a bicycle pedal. Down becomes round!", .4),
 ("valves", "But one push is not enough. We need it again and again. So put two small doors in the lid, the valves.", .35),
 ("suck", "One. The piston goes down, and pulls in air and petrol, like a syringe.", .2),
 ("squeeze", "Two. It goes up, and squeezes them tight.", .2),
 ("bang", "Three. Spark, and boom! A strong push.", .2),
 ("blow", "Four. It goes up again, and pushes the smoke out.", .35),
 ("fast", "In a running car, this happens more than ten times every second!", .35),
 ("four", "But only one step in four gives a push. So use four cylinders. Now one of them is always pushing, and the car runs smoothly.", .4),
 ("hot", "All this fire makes the engine very hot. So water runs around it, and carries the heat to the radiator. There a fan cools it.", .4),
 ("box", "Then the gearbox takes this turning to the wheels.", .3),
 ("end", "Put it in a car, and off you go! And what did we start with?", .1),
 ("end2", "Just a metal tube.", .9),
]
YELLOW = set("tube lid plug piston petrol spark boom down jumps turns crankshaft pedal round push doors valves syringe squeezes tight strong smoke ten cylinders always smoothly hot water radiator fan gearbox wheels off".split())
MODEL = "engine"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def boom(): return e.np.concatenate([1.3 * e.thud() + .5 * e.lp(e.noise(.5), 1400) * e.np.exp(-e.T(.5) * 7), e.np.zeros(10)])
    def purr(s):   # a running engine: soft, even beats
        x = .05 * e.lp(e.noise(s), 300); b = e.sweep(105, 60, .1, 28)
        for t in e.np.arange(0, s - .12, .085): i = int(t * e.SR); x[i:i + len(b)] += .22 * b
        t = e.T(s); return x * e.np.minimum(1, t * 3) * e.np.minimum(1, (s - t) * 3)
    s = [(w("tube", "tube") + .28, e.clank(), 1), (w("tube", "lid") + .28, e.clank(), .9), (w("piston", "plug") + .1, e.pop(), 1), (w("piston", "up") - .1, e.grind(1.0), .5), (w("piston", "piston"), e.ding(), .7), (w("spray", "air"), e.hiss(1.0), .7), (w("spray", "petrol"), e.hiss(.8), .9),
         (w("spark", "spark"), e.zap(), 1.2), (w("spark", "boom"), boom(), 1.4), (w("prob", "jumps"), e.grind(1.3), .5), (w("crank", "join"), e.whoosh(.7), .8), (w("crank", "crankshaft"), e.clank(), 1), (w("crank", "leg"), e.pop(), 1), (w("crank", "round") - .2, boom(), 1), (w("crank", "round") + .5, e.ding(), .8),
         (w("valves", "doors"), e.pop(), 1), (w("valves", "doors") + .3, e.pop(), 1), (w("valves", "valves"), e.clank(), .7), (w("valves", "valves") + .35, e.clank(), .7), (w("suck", "down"), e.hiss(1.4), .8), (w("suck", "syringe"), e.pop(), 1), (w("squeeze", "up"), e.grind(1.0), .6), (w("squeeze", "tight"), e.clank(), .5),
         (w("bang", "spark"), e.zap(), 1.2), (w("bang", "boom"), boom(), 1.4), (w("blow", "up"), e.hiss(1.6), 1), (w("fast"), purr(w("four") - w("fast") + .3), 1), (w("four"), purr(max(1, w("end", "go") - w("four"))), .5), (w("four", "cylinders"), e.pop(), 1), (w("four", "cylinders") + .22, e.pop(), 1), (w("four", "cylinders") + .44, e.pop(), 1), (w("four", "always"), e.ding(), .8),
         (w("hot", "hot"), e.hiss(1.4), .8), (w("hot", "water"), e.pop(), 1), (w("hot", "radiator"), e.pop(), 1), (w("hot", "radiator") + .1, e.clank(), .7), (w("hot", "fan"), e.whoosh(1.2), 1), (w("box", "gearbox"), e.pop(), 1), (w("box", "gearbox") + .1, e.clank(), 1), (w("box", "wheels"), e.ding(), .7),
         (w("end", "put") - .1, e.whoosh(.9), 1), (w("end", "put") + .8, e.thud(), 1), (w("end", "car") + .6, e.clank(), .9), (w("end", "go"), purr(max(1, w("end2") - w("end", "go"))), 1), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "tube"), e.clank(), 1)]
    return s
