"""From the gearbox to the wheels: the slanted gears, the differential, and the whole car together."""
LINES = [
 ("shaft", "Our gearbox is ready. Now the turning must reach the wheels. So join a long shaft.", .3),
 ("across", "But look. The shaft points this way, and the wheels sit across. So the turning must go around a corner!", .35),
 ("bevel", "How? Cut the teeth at a slant. Now a small gear turns a big one, right around the corner.", .4),
 ("turn", "But what happens when the car takes a turn? Watch. The outer wheel has to travel much further than the inner one!", .3),
 ("track", "It is just like a running track. The outside lane is always longer.", .35),
 ("scrape", "So if both wheels are fixed to one rod, one of them must scrape the road. The tyre wears out, and the car fights the turn.", .4),
 ("cut", "So cut the rod in two, and give each half its own small gear. Between them, put two more gears, that can spin.", .35),
 ("straight", "On a straight road, these little gears do not spin. Everything goes around together.", .35),
 ("corner", "But in a turn, they begin to spin. One wheel slows down, and the other speeds up, by the same amount!", .35),
 ("name", "This is the differential. Almost every car with an engine has one, hidden between its wheels.", .45),
 ("all", "Now put everything together! The pistons push. The crankshaft turns. The clutch joins. The gearbox chooses. The long shaft carries. The differential shares. And the wheels roll!", .4),
 ("front", "In many small cars, all of this sits in the front, and turns the front wheels. But the idea is the same.", .4),
 ("end", "So the next time you press that pedal, you will know what is happening under your feet. Off we go!", .5),
 ("end2", "And it all started with just a metal tube.", 1.4),
]
YELLOW = set("shaft wheels across corner slant small big turn outer further inner track longer fixed scrape cut half two spin straight together slows speeds same differential pistons crankshaft clutch gearbox carries shares roll front pedal feet tube".split())
MODEL = "wheels"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a); motor = lambda s, f=48: e.hum(s, f, f * 1.15); out = [(w("all", k) - .1, e.ding(), .45) for k in ("push", "turns", "joins", "chooses", "carries", "shares", "roll")]
    return out + [(w("shaft", "gearbox") - .2, e.clank(), .8), (w("shaft", "join") - .1, e.whoosh(.7), .8), (w("shaft", "shaft"), e.clank(), 1), (w("across", "wheels") - .1, e.pop(), 1), (w("across", "wheels") + .15, e.thud(), .6), (w("bevel", "small") - .2, e.pop(), 1), (w("bevel", "big") - .2, e.clank(), 1), (w("bevel", "big") + .2, motor(span(w("bevel", "big"), w("turn")) - .2), 1.4), (w("bevel", "right"), e.ding(), .7),
        (w("turn") - .1, e.whoosh(.8), .9), (w("turn", "watch"), motor(span(w("turn", "watch"), w("track")), 55), 1.6), (w("turn", "further"), e.ding(), .7), (w("track", "track") - .1, e.pop(), 1), (w("scrape", "fixed") - .1, e.clank(), 1), (w("scrape", "scrape") - .2, e.squeal(1.6), .7), (w("scrape", "wears"), e.squeal(1.2), .5),
        (w("cut") - .1, e.whoosh(.7), .8), (w("cut", "cut"), e.zap(), .7), (w("cut", "half"), e.clank(), 1), (w("cut", "two", 1) - .1, e.pop(), 1), (w("cut", "spin"), e.grind(.7), .5), (w("straight"), motor(span(w("straight"), w("corner"))), 1.4), (w("corner"), motor(span(w("corner"), w("name")), 44), 1.4), (w("corner", "slows"), e.sweep(420, 220, .5), .25), (w("corner", "speeds"), e.sweep(260, 620, .5), .25), (w("name", "differential"), e.ding(), .9),
        (w("all") - .1, e.whoosh(1.1), 1), (w("all", "together"), e.clank(), 1), (w("all", "push") - .2, motor(span(w("all", "push"), w("all", "roll")), 50), 2), (w("all", "roll"), motor(span(w("all", "roll"), w("end")), 70), 2), (w("end") - .1, e.whoosh(.8), .9), (w("end"), motor(span(w("end"), w("end2")), 72), 2), (w("end", "off"), e.horn(), .5), (w("end2") - .1, e.whoosh(.6), 1), (w("end2", "tube"), e.clank(), 1)]
