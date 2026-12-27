"""How a transistor works, built from sand. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a transistor!", .3),
 ("sand", "Take some clean sand, and make a pure crystal from it. This is silicon.", .3),
 ("pass", "On its own, it hardly lets any electricity pass.", .35),
 ("mix", "So add a pinch of phosphorus, and it gets extra electrons. In another piece add boron, and it gets empty seats.", .35),
 ("wich", "Now make a sandwich! Electrons on both sides, and a thin layer of empty seats in the middle.", .35),
 ("stop", "Join a battery and a bulb. The electrons want to run, but the middle layer stops them.", .35),
 ("gate", "Now give the middle a tiny current. The gate opens, and a big current rushes through!", .4),
 ("tap", "It is just like a water tap. You turn it gently, and a big flow comes out.", .35),
 ("use", "So a small signal controls a big one. That is how your soft voice becomes loud in a speaker!", .35),
 ("phone", "And on and off become one and zero. Your phone has billions of them! Over a thousand fit across one hair.", .4),
 ("end", "Give it three legs and a black coat, and it is ready! And what did we start with?", .1),
 ("end2", "Just some sand.", .9),
]
YELLOW = set("transistor sand crystal silicon electricity phosphorus electrons boron empty seats sandwich middle battery bulb stops tiny opens big rushes tap gently flow small voice loud speaker one zero phone billions thousand hair legs black coat ready".split())
MODEL = "transistor"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a); soft = lambda x, s: x * e.np.minimum(1, e.T(s) * 4) * e.np.minimum(1, (s - e.T(s)) * 4)
    def pour(s): return soft(e.bp(e.noise(s), 500, 3500), s) * .35
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * e.np.exp(-t * 90)
    def buzz(s, f=100): return soft(e.hum(s, f, f), s)
    def tone(s, g): t = e.T(s); return soft(g * (e.np.sin(2 * e.np.pi * 440 * t) + .5 * e.np.sin(2 * e.np.pi * 660 * t)) * (.6 + .4 * e.np.sin(2 * e.np.pi * 4 * t)), s)
    return [(w("come"), buzz(1.6), .8), (w("come", "transistor") - .1, e.ding(), .8), (w("sand") - .15, e.whoosh(.5), .8), (w("sand", "sand") - .5, e.hiss(1.0), .7), (w("sand", "crystal") - .2, e.ding(), .8), (w("sand", "silicon") - .1, e.pop(), 1), (w("pass", "pass") - .9, e.zap(), .6), (w("pass", "pass"), e.thud(), .8),
         (w("mix", "phosphorus") - .2, e.pop(), 1), (w("mix", "phosphorus") + .1, e.hiss(.7), .5), (w("mix", "electrons") - .1, e.zap(), .5), (w("mix", "another") - .1, e.pop(), 1), (w("mix", "boron") - .1, e.hiss(.7), .5), (w("mix", "seats") - .1, e.pop(), .8), (w("wich") - .1, e.whoosh(.5), .8), (w("wich", "sandwich"), e.clank(), 1), (w("wich", "both") - .1, e.pop(), .9), (w("wich", "middle") - .1, e.pop(), 1),
         (w("stop", "battery") - .1, e.clank(), .9), (w("stop", "bulb") - .1, e.pop(), 1), (w("stop", "run"), e.zap(), .6), *[(w("stop", "stops") - .1 + .25 * i, e.thud(), .6) for i in range(3)], (w("gate", "tiny") - .1, tick(), 1), (w("gate", "opens") - .1, e.ding(), .8), (w("gate", "opens"), e.whoosh(.8), .8), (w("gate", "opens"), buzz(span(w("gate", "opens"), w("tap") - .1)), 1.4),
         (w("tap") - .1, e.whoosh(.5), .8), (w("tap", "tap") - .2, e.pop(), 1), (w("tap", "turn"), e.squeal(.35), .4), (w("tap", "turn") + .2, pour(span(w("tap", "turn") + .2, w("use") - .1)), 1.6), (w("use") - .1, e.whoosh(.5), .8), (w("use", "voice") - .3, tone(1.0, .03), 1), (w("use", "loud") - .1, tone(span(w("use", "loud"), w("phone") - .1), .16), 1),
         (w("phone") - .1, e.whoosh(.5), .8), (w("phone", "one") - .1, tick(), 1), (w("phone", "zero") - .1, tick(), 1), (w("phone", "phone") - .2, e.pop(), 1), *[(w("phone", "billions") - .1 + .09 * i, tick(), .5) for i in range(12)], (w("phone", "hair") - .4, e.pop(), 1),
         (w("end") - .1, e.whoosh(.5), .8), (w("end", "legs") - .1, e.clank(), .9), (w("end", "coat") - .1, e.thud(), .9), (w("end", "ready") - .1, e.ding(), .8), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "sand") - .1, e.hiss(1.0), .7)]
