"""How an air conditioner works, built from a pipe and some liquid. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build an air conditioner!", .3),
 ("pipe", "Take a copper pipe. Bend it like a snake, and fill it with a special liquid.", .35),
 ("wet", "Now, on your hand, put a little sanitizer. It dries, and your hand feels cold! When a liquid turns into gas, it takes heat with it.", .35),
 ("same", "Our liquid does the same. It turns into gas inside the pipe, and the pipe gets very cold.", .35),
 ("room", "Put it in a room, with a fan. Warm air goes in, and cool air comes out!", .35),
 ("out", "But now the gas is holding the heat of your room. So send it outside.", .3),
 ("press", "Here a pump presses it hard, and it gets very hot. Just like a cycle pump gets hot!", .35),
 ("blow", "A big fan blows that heat away. That is why the outside box throws hot air. And the gas becomes liquid again.", .35),
 ("hole", "Then it goes through a tiny hole. The pressure drops, and it turns cold again.", .3),
 ("round", "Round and round it goes. It picks up heat inside, and drops it outside.", .35),
 ("drip", "And the water that drips? It comes from the air, like the drops on a cold bottle.", .4),
 ("end", "Now switch it on, and sleep well! And what did we start with?", .1),
 ("end2", "Just a pipe, and some liquid.", .9),
]
YELLOW = set("air conditioner copper pipe snake liquid sanitizer cold gas heat fan warm cool outside pump presses hot away tiny hole pressure round inside drips drops bottle sleep".split())
MODEL = "ac"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a)
    def air(s): return e.bp(e.noise(s), 300, 1400) * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4) * .5
    motor = lambda s, f=48: e.hum(s, f, f * 1.1)
    return [(w("come"), air(1.9), .8), (w("come", "conditioner") - .2, e.ding(), .8), (w("pipe") - .15, e.whoosh(.5), .8), (w("pipe", "pipe") - .2, e.clank(), 1), (w("pipe", "bend"), e.squeal(.5), .5), (w("pipe", "snake") - .1, e.pop(), 1), (w("pipe", "fill") - .1, e.pop(), 1), (w("pipe", "liquid") - .5, e.hiss(1.2), .4),
         (w("wet", "hand") - .4, e.pop(), 1), (w("wet", "sanitizer"), e.pop(), .8), (w("wet", "dries") - .1, e.hiss(1.3), .5), (w("wet", "cold"), e.ding(), .6), (w("wet", "gas") - .1, e.hiss(1.5), .5), (w("same", "gas") - .2, e.hiss(1.6), .6), (w("same", "cold") - .2, e.ding(), .7),
         (w("room") - .1, e.whoosh(.6), .8), (w("room", "fan") - .2, e.pop(), 1), (w("room", "warm") - .3, air(span(w("room", "warm"), w("out"))), 1), (w("out", "outside") - .3, e.whoosh(.7), .8), (w("press", "pump") - .2, e.pop(), 1), (w("press", "presses") - .1, motor(span(w("press", "presses"), w("press", "cycle") - .3)), 2), (w("press", "cycle") - .2, e.pop(), 1), *[(w("press", "cycle") + .35 + .45 * i, e.hiss(.35), .7) for i in range(3)],
         (w("blow", "fan") - .2, e.pop(), 1), (w("blow", "away") - .3, air(span(w("blow", "away"), w("blow", "liquid"))), 1.2), (w("blow", "liquid"), e.ding(), .6), (w("hole", "hole") - .3, e.pop(), 1), (w("hole", "drops") - .2, e.hiss(1.3), .8), (w("round") - .1, e.whoosh(.7), .8), (w("round"), motor(span(w("round"), w("drip") - .1)), 1.4),
         *[(w("drip", "drips") - .2 + .5 * i, e.pop(), .5) for i in range(3)], (w("drip", "bottle") - .3, e.pop(), 1), (w("end") - .05, e.ding(), .6), (w("end", "on"), air(span(w("end", "on"), w("end2") - .2)), .8), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "pipe"), e.clank(), .8)]
