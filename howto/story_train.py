"""How a train works, built from an empty box. LINES: id, spoken text, silence after it."""
LINES = [
 ("box", "Put a box on four steel wheels, set it on two rails. Train ready!", .35),
 ("curve", "But how does it turn? There is no steering. And both wheels are fixed to one axle.", .15),
 ("cone", "So make each wheel a little sloped, like a paper cup. On a curve, the axle slides outward.", .1),
 ("cone2", "Now the outer wheel rolls on its fat side, and the inner wheel on its thin side. So it turns by itself!", .4),
 ("motor", "But who will turn the wheels? A motor.", .1),
 ("coil", "Electricity in these outer coils makes a magnet that runs round and round. The rotor inside keeps chasing it. So it spins.", .4),
 ("gear", "Hang it next to the axle. But the motor is fast, and not strong enough. So put a small gear on the motor, and a big gear on the axle.", .1),
 ("gear2", "Now it is slower, but much stronger.", .4),
 ("wire", "And where does the electricity come from? From a wire above. Twenty five thousand volts!", .1),
 ("panto", "So put a springy arm on the roof, that always touches the wire. This is the pantograph.", .25),
 ("trafo", "But that is too much for the motor. So a transformer brings it down. And the current goes back through the wheels and the rails.", .4),
 ("slip", "Now, go! Oh no. Steel on steel is slippery. The wheels just spin.", .15),
 ("sand", "So drop a little sand in front of the wheels. Grip! And you are moving.", .5),
 ("regen", "How do you slow down? Use the motor in reverse. Now the wheels turn the motor, and it sends electricity back to the wire.", .35),
 ("air", "And if the power fails? Air brakes. Air pressure holds the brakes open.", .1),
 ("air2", "If the pipe breaks, the air escapes, and the brakes close by themselves.", .5),
 ("end", "Now your train can run, turn, and stop, even when something breaks. And what did we start with?", .1),
 ("end2", "Just a box.", .9),
]
YELLOW = set("box wheels rails ready steering fixed sloped cup outward fat thin itself motor coils magnet chasing spins fast strong small big slower stronger wire volts springy pantograph transformer back slippery spin sand grip moving reverse electricity air open breaks close run turn stop themselves".split())
MODEL = "train"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[0].strip(".,!?").lower() == x][n][1]
    s = [(.13, e.clank(), .8), (.43, e.clank(), .8), (w("box", "wheels") + .33, e.thud(), 1.1), (w("box", "ready"), e.ding(), .8), (w("curve") - .1, e.whoosh(.8), .8), (w("cone", "sloped"), e.pop(), 1), (w("cone", "paper"), e.pop(), .8), (w("cone", "slides"), e.grind(.8), .5),
         (w("cone2"), e.roll(w("motor") - w("cone2")), .8), (w("cone2", "fat"), e.pop(), 1), (w("cone2", "thin"), e.pop(), 1), (w("cone2", "itself"), e.ding(), .7), (w("motor") - .2, e.whoosh(.8), .8), (w("motor", "motor") - .1, e.pop(), 1), (w("motor", "motor"), e.thud(), .6),
         (w("coil", "electricity"), e.zap(), 1), (w("coil", "electricity") + .4, e.hum(w("gear") - w("coil", "electricity") + .2, 90, 210), .9), (w("coil", "spins"), e.ding(), .7), (w("gear", "hang") + .1, e.whoosh(.7), .9), (w("gear", "hang") + .85, e.clank(), 1), (w("gear", "fast"), e.hum(2.2, 300, 520), .7), (w("gear", "small"), e.pop(), 1), (w("gear", "big"), e.pop(), 1), (w("gear", "big") + .1, e.clank(), .7), (w("gear2"), e.hum(w("wire") - w("gear2") - .2, 120, 130), .8), (w("gear2", "stronger"), e.ding(), .7),
         (w("wire") + .4, e.thud(), 1.1), (w("wire", "wire"), e.whoosh(.5), .8), (w("wire", "twenty"), e.zap(), 1), (w("wire", "volts"), e.zap(), 1), (w("panto", "arm"), e.pop(), 1), (w("panto", "always") + .45, e.clank(), .6), (w("panto", "always") + .5, e.zap(), 1), (w("trafo", "transformer"), e.pop(), 1), (w("trafo", "transformer") + .05, e.thud(), .7), (w("trafo", "transformer") + .2, e.hum(2.4, 100, 100), .6), (w("trafo", "back"), e.whoosh(.8), .5),
         (w("slip", "go"), e.squeal(max(1, w("sand", "grip") - w("slip", "go"))), .8), (w("sand", "drop"), e.pop(), .8), (w("sand", "sand"), e.hiss(1.2), .5), (w("sand", "grip"), e.clank(), .8), (w("sand", "grip"), e.roll(w("air2", "close") + .9 - w("sand", "grip")), 1), (w("sand", "moving"), e.ding(), .8),
         (w("regen", "reverse"), e.hum(w("air") - w("regen", "reverse"), 260, 110), .7), (w("regen", "sends"), e.zap(), .9), (w("air", "air"), e.pop(), 1), (w("air", "pressure"), e.hiss(.7), .5), (w("air2", "breaks"), e.clank(), 1), (w("air2", "breaks") + .05, e.hiss(2.2), 1.1), (w("air2", "close"), e.clank(), 1), (w("air2", "close") + .05, e.squeal(1.0), .8),
         (w("end", "run") - .25, e.pop(), 1), (w("end", "run") - .2, e.horn(), 1), (w("end", "run"), e.roll(max(1.2, w("end", "stop") - w("end", "run") + .6)), .9), (w("end2", "just") - .1, e.whoosh(.5), 1), (w("end2", "box"), e.thud(), .9)]
    return s
