"""How a washing machine works, built from a drum with holes. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a washing machine!", .3),
 ("drum", "Take a steel drum, full of small holes. Put your dirty clothes inside.", .35),
 ("tub", "Put the drum in a bigger tub, so the water stays in. Now add water, and some soap.", .35),
 ("soap", "Soap is clever! One end grabs the oil, the other end grabs the water. So the dirt comes off, and floats away.", .35),
 ("turn", "Now a motor turns the drum slowly, with a belt. These fins lift the clothes, and drop them. Splash! Just like beating clothes on a stone.", .35),
 ("rinse", "The dirty water goes out, and clean water comes in. Round and round again!", .35),
 ("spin", "But the clothes are still wet. So now, spin it fast! The clothes stick to the wall, and the water flies out through the holes.", .3),
 ("umb", "Just like when you spin a wet umbrella!", .35),
 ("shake", "But a fast drum shakes everything! So hang the tub on springs, and add a heavy block. Now it stays calm.", .4),
 ("end", "Close the door, press the button, and relax! And what did we start with?", .1),
 ("end2", "Just a drum, with small holes.", .9),
]
YELLOW = set("washing machine drum holes dirty clothes bigger tub water soap oil dirt floats motor belt fins lift drop splash stone clean round wet fast wall flies umbrella shakes springs heavy calm door button relax".split())
MODEL = "washer"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a); soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4)
    def pour(s): return soft(e.bp(e.noise(s), 500, 3500), s) * .35 * (.8 + .2 * e.np.sin(2 * e.np.pi * 9 * e.T(s)))
    def slosh(s, r=.62): return soft(e.bp(e.noise(s), 180, 1500), s) * .55 * (.25 + .75 * e.np.sin(e.np.pi * r * e.T(s)) ** 4)
    def whirl(s, f0=60, f1=190): return soft(e.hum(s, f0, f1), s) * 1.2 + soft(e.bp(e.noise(s), 400, 2200), s) * .12
    return [(w("come"), slosh(1.8, 1.2), .9), (w("come", "machine") - .1, e.ding(), .8), (w("drum") - .15, e.whoosh(.5), .8), (w("drum", "drum") - .2, e.clank(), 1), (w("drum", "clothes") - .1, e.pop(), 1), (w("drum", "clothes") + .5, e.thud(), .6), (w("tub", "bigger") - .1, e.clank(), 1), (w("tub", "add") - .1, pour(span(w("tub", "add"), w("tub", "soap") + .2)), 1), (w("tub", "soap") - .2, e.pop(), 1),
         (w("soap") - .1, e.whoosh(.5), .8), (w("soap", "oil") - .2, e.pop(), 1), (w("soap", "water") - .2, e.pop(), 1), (w("soap", "off"), e.pop(), .9), (w("soap", "floats") - .1, e.whoosh(.8), .7), (w("turn", "motor") - .2, e.clank(), .9), (w("turn", "belt") - .1, e.pop(), .8), (w("turn", "motor"), e.hum(span(w("turn", "motor"), w("turn", "drop")), 45, 60), 1.4),
         (w("turn", "fins"), slosh(span(w("turn", "fins"), w("turn", "stone") - .3)), 1), (w("turn", "splash"), pour(.7), 1.4), *[(w("turn", "stone") - .1 + .75 * i, e.thud(), 1.1) for i in range(2)], *[(w("turn", "stone") - .05 + .75 * i, pour(.35), 1) for i in range(2)],
         (w("rinse", "out") - .4, pour(span(w("rinse", "out"), w("rinse", "clean"))), 1), (w("rinse", "clean") - .1, pour(span(w("rinse", "clean"), w("rinse", "round"))), 1), (w("rinse", "round") - .1, slosh(span(w("rinse", "round"), w("spin")), .9), 1),
         (w("spin", "fast") - .1, whirl(span(w("spin", "fast"), w("umb") - .1)), 1.4), (w("spin", "flies") - .1, pour(span(w("spin", "flies"), w("umb"))), 1), (w("umb") - .1, e.whoosh(.5), .8), (w("umb", "spin"), pour(span(w("umb", "spin"), w("shake") - .1)), 1),
         (w("shake", "shakes") - .3, e.grind(1.5), 1), *[(w("shake", "shakes") - .1 + .22 * i, e.thud(), .7) for i in range(6)], (w("shake", "springs") - .2, e.pop(), 1), (w("shake", "springs"), e.squeal(.25), .4), (w("shake", "heavy"), e.thud(), 1.1), (w("shake", "calm"), e.ding(), .7), (w("shake", "calm") - .3, whirl(span(w("shake", "calm") - .3, w("end")), 150, 150), .7),
         (w("end", "door"), e.clank(), 1), (w("end", "button"), e.pop(), 1), (w("end", "button") + .15, e.ding(), .7), (w("end", "relax") - .1, slosh(span(w("end", "relax"), w("end2") - .2), 1), .9), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "drum"), e.clank(), .8)]
