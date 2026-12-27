"""How a clutch works, built from two round plates. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a clutch!", .3),
 ("two", "Take two round plates. The engine turns the first one. The second one goes to the wheels.", .35),
 ("press", "Now press them together. They rub, they grip, and both turn as one!", .3),
 ("palm", "Like your two palms. Press them, move one hand, and the other goes along.", .35),
 ("why", "But why do we need it? At a red light, the wheels must stop. But the engine must keep running!", .35),
 ("rough", "So put a rough ring on one plate, for a better grip. And a strong spring, to push the plates together.", .35),
 ("pedal", "Now the pedal. Press it, and the plates move apart. The engine turns, but the wheels stand still.", .3),
 ("change", "This is when you change the gear.", .35),
 ("slow", "Leave the pedal slowly. The plates rub softly, and the car starts smoothly.", .3),
 ("jerk", "Leave it suddenly, and jerk! The engine stops.", .35),
 ("hot", "And do not rest your foot on the pedal. The plates keep slipping, get hot, and wear out.", .4),
 ("end", "Put it in the car, and off we go! And what did we start with?", .1),
 ("end2", "Just two round plates.", .9),
]
YELLOW = set("clutch two plates engine wheels together grip one palms along red light stop running rough spring pedal apart still gear slowly smoothly jerk stops slipping hot wear go".split())
MODEL = "clutch"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a)
    motor = lambda s, f=48: e.hum(s, f, f * 1.1)
    return [(w("come"), motor(1.8), 1.2), (w("come", "clutch") - .3, e.ding(), .8), (w("two") - .15, e.whoosh(.5), .8), (w("two", "plates") - .2, e.clank(), 1), (w("two", "engine") - .2, e.pop(), 1), (w("two", "engine"), motor(span(w("two", "engine"), w("palm"))), 1), (w("two", "wheels") - .2, e.pop(), 1),
         (w("press", "together") - .1, e.thud(), .8), (w("press", "rub") - .1, e.grind(span(w("press", "rub"), w("press", "grip"))), .7), (w("press", "grip"), e.clank(), .9), (w("press", "one"), e.ding(), .7), (w("palm", "palms") - .3, e.pop(), 1), (w("palm", "move") - .1, e.whoosh(1), .7),
         (w("why") + .1, e.whoosh(.6), .8), (w("why", "light") - .2, e.pop(), 1), (w("why", "stop") - .3, e.squeal(.5), .6), (w("why", "running") - .5, motor(span(w("why", "running"), w("rough") - .1) + .4, 60), 2),
         (w("rough", "rough") - .1, e.pop(), 1), (w("rough", "spring") - .1, e.pop(), 1), (w("rough", "push"), e.clank(), 1), (w("pedal", "pedal") - .2, e.pop(), 1), (w("pedal", "press"), e.thud(), .7), (w("pedal", "apart") - .1, e.whoosh(.5), .8), (w("change", "gear") - .1, e.clank(), 1), (w("change", "gear") + .5, e.clank(), .8),
         (w("slow", "slowly"), e.grind(1.3), .5), (w("slow", "car") - .1, motor(span(w("slow", "car"), w("jerk")), 42), 2), (w("jerk", "jerk") - .05, e.thud(), 1.4), (w("jerk", "jerk") + .1, e.squeal(.4), .6), (w("jerk", "stops"), e.hiss(.9), .8),
         (w("hot", "foot") - .1, e.thud(), .6), (w("hot", "slipping") - .1, e.squeal(span(w("hot", "slipping"), w("end") - .5)), .5), (w("hot", "hot"), e.hiss(1.4), .8), (w("end") - .1, e.whoosh(1.1), 1), (w("end") + 1.0, e.thud(), 1), (w("end", "go") - .1, motor(span(w("end", "go"), w("end2")), 60), 2), (w("end", "go"), e.horn(), .5), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "plates"), e.clank(), .8)]
