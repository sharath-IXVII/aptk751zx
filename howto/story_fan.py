"""How a ceiling fan works, built from a copper wire. LINES: id, spoken text, silence after it."""
LINES = [
 ("wire", "Take a long copper wire, and wind it around an iron ring. We are going to turn this into a ceiling fan!", .3),
 ("ring", "Now slip a bigger ring around it. The inside stays still, and the outside can spin, on tiny steel balls.", .3),
 ("on", "Give it current. The wire becomes a magnet! But look, the ring only hums and shakes.", .35),
 ("why", "House current keeps changing direction. So the magnet pulls this way, then that way, and never goes around.", .35),
 ("cap", "So add this small box, the capacitor. It makes half the coils work a little late.", .15),
 ("spin", "Now the magnet runs around in a circle, and drags the ring with it. Like pulling a pin with a magnet!", .4),
 ("hang", "Close it, hang it from the roof, and fix three blades.", .2),
 ("flat", "But wait, where is the wind? Flat blades only cut the air.", .3),
 ("tilt", "So tilt them a little. Now every blade pushes the air down, like a hand fan that never gets tired!", .4),
 ("cool", "But here is a secret. A fan does not cool the air! The wind dries the sweat on your skin, and that takes the heat away.", .3),
 ("tea", "It is the same when you blow on hot tea.", .35),
 ("reg", "And the regulator? It gives the motor less power, so the fan turns slowly.", .3),
 ("weak", "Is your fan always slow? Often, it is just a weak capacitor.", .35),
 ("end", "Put in a new one, lie down, and enjoy the breeze! And what did we start with?", .1),
 ("end2", "Just a copper wire.", .9),
]
YELLOW = set("copper wire ring fan bigger still spin balls magnet shakes current direction around capacitor late circle drags pin roof three blades wind flat tilt down secret sweat heat tea regulator less slowly slow weak breeze".split())
MODEL = "fan"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def purr(s, f=70, g=.5):   # a turning fan: soft air in slow beats
        t = e.T(s); return g * (.22 * e.bp(e.noise(s), 180, 900) * (.7 + .3 * e.np.sin(2 * e.np.pi * 5 * t)) + .03 * e.np.sin(2 * e.np.pi * f * t)) * e.np.minimum(1, t * 2) * e.np.minimum(1, (s - t) * 2)
    def buzz(s): t = e.T(s); return .13 * (e.np.sin(2 * e.np.pi * 100 * t) + .5 * e.np.sin(2 * e.np.pi * 200 * t)) * e.np.minimum(1, t * 12) * e.np.minimum(1, (s - t) * 6)
    return [(w("wire", "wind") - .1, e.grind(1.4), .5), (w("wire", "fan"), e.ding(), .7), (w("ring", "bigger") + .3, e.clank(), 1), (w("ring", "still"), e.thud(), .5), (w("ring", "spin") - .1, e.grind(1.0), .4), (w("ring", "balls") - .2, e.pop(), 1),
         (w("on", "current") - .1, e.zap(), 1.1), (w("on", "magnet"), e.ding(), .7), (w("on", "hums") - .1, buzz(max(1, w("why") - w("on", "hums"))), 1), (w("why"), buzz(max(1, w("cap") - w("why"))), .4), (w("cap", "box"), e.pop(), 1), (w("cap", "capacitor"), e.clank(), .7), (w("cap", "half"), e.pop(), .8), (w("spin", "runs"), e.whoosh(1.2), .8), (w("spin", "drags"), e.hum(max(1, w("hang") - w("spin", "drags")), 60, 150), 1), (w("spin", "pin") - .2, e.pop(), 1),
         (w("hang"), e.clank(), 1), (w("hang", "hang"), e.whoosh(1), 1), (w("hang", "roof") + .2, e.thud(), 1), *[(w("hang", "blades") - .3 + .2 * i, e.pop(), 1) for i in range(3)], (w("flat"), purr(max(1, w("tilt") - w("flat")), 60, .3), 1), (w("tilt", "tilt"), e.grind(.7), .5), (w("tilt", "pushes") - .1, e.whoosh(1.4), 1.1), (w("tilt", "pushes"), purr(max(1, w("reg", "less") - w("tilt", "pushes")), 80, .5), 1), (w("tilt", "hand") - .1, e.pop(), 1),
         (w("cool", "secret"), e.ding(), .6), (w("cool", "sweat"), e.pop(), .8), (w("cool", "heat"), e.whoosh(.9), .7), (w("tea", "blow") - .1, e.whoosh(1.1), .9), (w("tea", "tea"), e.pop(), .7), (w("reg", "regulator") - .2, e.pop(), 1), (w("reg", "less"), e.clank(), .5), (w("reg", "less") + .3, purr(max(1, w("end", "new") - w("reg", "less")), 45, .25), 1),
         (w("weak", "capacitor") - .2, e.pop(), 1), (w("end", "new"), e.ding(), .8), (w("end", "new") + .2, purr(max(1, w("end2") - w("end", "new")), 80, .55), 1), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "wire"), e.clank(), .8)]
