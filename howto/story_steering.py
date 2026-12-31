"""Car steering: a cow on the road."""
from topic import *
EN = """
come| Come, let's build a car *steering!
cow| Meena drives home. Suddenly, a *cow! She turns the wheel, just a little, and the heavy car goes *around it. ~.3
pull| Try to turn a car wheel by *hand. The car weighs a *thousand kilos. You cannot do it!
pinion| So at the end of the steering rod sits a *small gear.
rack| It bites into a long bar with teeth, the *rack. Turn the gear, and the bar slides *left and right.
arms| The bar pushes two *arms, and the arms turn both *wheels.
ratio| Your hands make a big *circle, the wheels turn only a *bit. So a small push becomes a *strong one.
help| When you park, that is still *hard. So a little motor feels your hands, and *helps!
inner| In a curve, the inner wheel must turn *more than the outer one. Else the tyres *scream.
again| So Meena parks with *one finger. And the cow? Still *there! ~.45
end| So how does a hand move a car? ~.1
end2| It turns a circle into a *push.
"""
HI = """
[excited] आओ, आज गाड़ी का *स्टीयरिंग|steering बनाते हैं!
मीना गाड़ी से घर जा रही है। अचानक, एक *गाय!|cow वो पहिया ज़रा सा घुमाती है, और भारी गाड़ी *बगल|around से निकल जाती है।
गाड़ी का पहिया *हाथ|hand से घुमाकर देखो। गाड़ी *हज़ार|thousand किलो की है। नहीं घूमेगा!
तो स्टीयरिंग की छड़ के आख़िर में एक *छोटा|small गियर बैठा है।
वो दाँतों वाली एक लंबी पट्टी में फँसता है, उसे *रैक|rack कहते हैं। गियर घुमाओ, तो पट्टी *दाएँ-बाएँ|left सरकती है।
पट्टी दो *बाँहों|arms को धकेलती है, और बाँहें दोनों *पहियों|wheels को मोड़ती हैं।
[curious] हाथ बड़ा *चक्कर|circle लगाते हैं, पहिये बस *ज़रा|bit सा मुड़ते हैं। इसलिए छोटा सा धक्का *मज़बूत|strong बन जाता है।
गाड़ी खड़ी करते समय फिर भी *भारी|hard लगता है। तो एक छोटी मोटर तुम्हारे हाथ को समझकर *मदद|helps करती है!
मोड़ पर अंदर वाला पहिया बाहर वाले से *ज़्यादा|more मुड़ना चाहिए। नहीं तो टायर *चीख़ते|scream हैं।
[excited] अब मीना *एक|one उँगली से गाड़ी लगाती है। और गाय? अब भी *वहीं|there है!
तो एक हाथ गाड़ी को कैसे मोड़ता है?
वो चक्कर को *धक्के|push में बदल देता है!
"""
TE = """
రండి, ఈరోజు కారు *స్టీరింగ్|steering తయారు చేద్దాం!
మీనా కారులో ఇంటికి వెళ్తోంది. అకస్మాత్తుగా ఒక *ఆవు!|cow తను చక్రం కొంచెం తిప్పింది, బరువైన కారు *పక్కనుంచి|around వెళ్ళిపోయింది.
కారు చక్రాన్ని *చేత్తో|hand తిప్పి చూడండి. కారు *వెయ్యి|thousand కిలోలు. తిరగదు!
అందుకే స్టీరింగ్ కడ్డీ చివర ఒక *చిన్న|small గేర్ ఉంటుంది.
అది పళ్ళున్న పొడవైన కడ్డీని పట్టుకుంటుంది, దాని పేరు *ర్యాక్.|rack గేర్ తిప్పితే, కడ్డీ *ఎడమ|left కుడికి జరుగుతుంది.
కడ్డీ రెండు *చేతులని|arms తోస్తుంది, అవి రెండు *చక్రాలని|wheels తిప్పుతాయి.
మీ చేతులు పెద్ద *చుట్టు|circle తిరుగుతాయి, చక్రాలు *కొంచెమే|bit తిరుగుతాయి. అందుకే చిన్న తోపు *బలంగా|strong మారుతుంది.
పార్క్ చేసేటప్పుడు ఇంకా *కష్టం.|hard అందుకే ఒక చిన్న మోటార్ మీ చేతుల్ని గమనించి *సాయం|helps చేస్తుంది!
మలుపులో లోపలి చక్రం బయటి దానికన్నా *ఎక్కువ|more తిరగాలి. లేకపోతే టైర్లు *కీచుమంటాయి.|scream
ఇప్పుడు మీనా *ఒక్క|one వేలితో పార్క్ చేస్తుంది. మరి ఆవు? ఇంకా *అక్కడే|there ఉంది!
మరి ఒక చెయ్యి కారుని ఎలా తిప్పుతుంది?
చుట్టుని *తోపుగా|push మారుస్తుంది!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ಕಾರಿನ *ಸ್ಟೀರಿಂಗ್|steering ಮಾಡೋಣ!
ಮೀನಾ ಕಾರಿನಲ್ಲಿ ಮನೆಗೆ ಹೋಗ್ತಿದ್ದಾಳೆ. ಇದ್ದಕ್ಕಿದ್ದಂತೆ ಒಂದು *ಹಸು!|cow ಅವಳು ಚಕ್ರ ಸ್ವಲ್ಪ ತಿರುಗಿಸ್ತಾಳೆ, ಭಾರವಾದ ಕಾರು *ಪಕ್ಕದಿಂದ|around ಹೋಗುತ್ತೆ.
ಕಾರಿನ ಚಕ್ರವನ್ನು *ಕೈಯಿಂದ|hand ತಿರುಗಿಸಿ ನೋಡಿ. ಕಾರು *ಸಾವಿರ|thousand ಕಿಲೋ. ಆಗಲ್ಲ!
ಹಾಗಾಗಿ ಸ್ಟೀರಿಂಗ್ ಕಂಬಿಯ ತುದಿಯಲ್ಲಿ ಒಂದು *ಚಿಕ್ಕ|small ಗೇರ್ ಇದೆ.
ಅದು ಹಲ್ಲಿರೋ ಉದ್ದ ಪಟ್ಟಿಯನ್ನು ಹಿಡಿಯುತ್ತೆ, ಅದರ ಹೆಸರು *ರ್ಯಾಕ್.|rack ಗೇರ್ ತಿರುಗಿಸಿದರೆ, ಪಟ್ಟಿ *ಎಡ|left ಬಲಕ್ಕೆ ಜಾರುತ್ತೆ.
ಪಟ್ಟಿ ಎರಡು *ತೋಳುಗಳನ್ನು|arms ತಳ್ಳುತ್ತೆ, ಅವು ಎರಡೂ *ಚಕ್ರಗಳನ್ನು|wheels ತಿರುಗಿಸ್ತವೆ.
ನಿಮ್ಮ ಕೈ ದೊಡ್ಡ *ಸುತ್ತು|circle ಹಾಕುತ್ತೆ, ಚಕ್ರ *ಸ್ವಲ್ಪವೇ|bit ತಿರುಗುತ್ತೆ. ಹಾಗಾಗಿ ಚಿಕ್ಕ ತಳ್ಳು *ಬಲವಾಗುತ್ತೆ.|strong
ಪಾರ್ಕ್ ಮಾಡುವಾಗ ಇನ್ನೂ *ಕಷ್ಟ.|hard ಹಾಗಾಗಿ ಒಂದು ಚಿಕ್ಕ ಮೋಟಾರ್ ನಿಮ್ಮ ಕೈ ಗಮನಿಸಿ *ಸಹಾಯ|helps ಮಾಡುತ್ತೆ!
ತಿರುವಿನಲ್ಲಿ ಒಳಗಿನ ಚಕ್ರ ಹೊರಗಿನದಕ್ಕಿಂತ *ಹೆಚ್ಚು|more ತಿರುಗಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ ಟೈರ್ *ಕಿರುಚುತ್ತವೆ.|scream
ಈಗ ಮೀನಾ *ಒಂದೇ|one ಬೆರಳಿನಿಂದ ಪಾರ್ಕ್ ಮಾಡ್ತಾಳೆ. ಹಸು? ಇನ್ನೂ *ಅಲ್ಲೇ|there ಇದೆ!
ಒಂದು ಕೈ ಕಾರನ್ನು ಹೇಗೆ ತಿರುಗಿಸುತ್ತೆ?
ಸುತ್ತನ್ನು *ತಳ್ಳಾಗಿ|push ಬದಲಾಯಿಸುತ್ತೆ!
"""
META = """
How one hand turns a thousand kilos | A cow stands on the road, and Meena turns the heavy car with a small push. Look under the car: a gear, a bar and two arms.
एक हाथ हज़ार किलो कैसे मोड़ता है | सड़क पर गाय खड़ी है, और मीना हल्के से भारी गाड़ी मोड़ देती है। गाड़ी के नीचे देखो: एक गियर, एक पट्टी और दो बाँहें।
ఒక చెయ్యి వెయ్యి కిలోలని ఎలా తిప్పుతుంది | రోడ్డు మీద ఆవు, మీనా చిన్న తోపుతో బరువైన కారుని తిప్పింది. కారు కింద చూడండి: ఒక గేర్, ఒక కడ్డీ, రెండు చేతులు.
ಒಂದು ಕೈ ಸಾವಿರ ಕಿಲೋ ಹೇಗೆ ತಿರುಗಿಸುತ್ತೆ | ರಸ್ತೆಯಲ್ಲಿ ಹಸು, ಮೀನಾ ಚಿಕ್ಕ ತಳ್ಳಿನಿಂದ ಭಾರವಾದ ಕಾರು ತಿರುಗಿಸ್ತಾಳೆ. ಕಾರಿನ ಕೆಳಗೆ ನೋಡಿ: ಒಂದು ಗೇರ್, ಒಂದು ಪಟ್ಟಿ, ಎರಡು ತೋಳು.
#steering #car #gears #howitworks
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "cow:motor*.5 cow.cow:horn cow.turns:squeal*.5 pinion.small:clank rack.slides:grind*.5 arms.pushes:clank*.6 help.motor:motor*.6 inner.scream:squeal again:motor*.4 again.finger:ding"))


def scene(m, g):
    Y = -7.5; E = lambda c, k=1.1: g.mat(c, glow=k); ST = "#aab3ba"; pi = math.pi
    def cow(at, turn=0.0, k=1.0, on=None):
        q = m.thing(at, (0, 0, turn), on=on); W = "#f4efe6"; q.add(g.ball(.42, (0, 0, .78), (1.45, .8, .85)), W).add(g.ball(.18, (.18, -.24, .86), (1.2, .5, 1)), "#6b4a36").add(g.ball(.16, (-.30, -.24, .74), (1.1, .5, 1)), "#6b4a36"); [q.add(g.rod((x, y, 0), (x, y, .62), .075, 12), W).add(g.cyl(.085, .10, "z", 14, at=(x, y, .05)), "#33383f") for x in (-.38, .36) for y in (-.18, .18)]
        h = q.sub((.62, 0, 1.08)); h.add(g.ball(.21, sq=(1.1, .85, 1)), W).add(g.ball(.14, (.20, 0, -.08), (1, 1, .8)), "#efb3a4"); [h.add(g.ball(.035, (.13, s * .15, .06), sub=2), "#1d1a1c").add(g.rod((-.02, s * .10, .16), (-.02, s * .20, .34), .03, 8), "#d8c08a").add(g.ball(.09, (-.08, s * .24, .08), (.5, 1.3, .7)), "#6b4a36") for s in (-1, 1)]; h.sway("y", .10, .4); t = q.sub((-.60, 0, .95)); t.add(g.rod((0, 0, 0), (-.10, 0, -.45), .025, 8), W).add(g.ball(.06, (-.11, 0, -.5)), "#6b4a36"); t.sway("x", .35, .7); q.zoom = (k,) * 3; return q
    def swheel(at, rot, k=1.0): q = m.thing(at, rot); q.add(g.ringm(.52, .43, .10, "y", 48), "#2b2f36").add(g.cyl(.14, .12, "y", 28), "#59626d"); [q.add(g.rod((0, 0, 0), (.46 * math.cos(a), 0, .46 * math.sin(a)), .045, 10), "#59626d") for a in (-pi / 2, .35, pi - .35)]; q.add(g.ball(.05, (0, -.06, .47), sub=2), "#e8462f"); q.zoom = (k,) * 3; return q
    rc = ((0, -.8, 1.5), 9.4, 0, 10)
    m.cut("come", "bench", ((0, Y, 1.95), 5.6, 0, 6)); w = swheel((.3, Y, 1.9), (0, 0, 0), 1.25); w.sway("y", .8, .35); m.person("woman", (-1.2, -6.6, .95), -.6, stand=.95).cheer("come.steering")
    m.cut("cow", "road", ((0, -.6, 1.5), 9.6, 0, 16)); cow((.75, .55, .08), 2.4, 1.0); c = m.prop("car", (-3.4, .55, .10)); c.go("cow", (-1.45, .55, .10), 1.5, "OUT").go("cow.around-1.0", (.75, -1.15, .10), 1.4).go("cow.around+.4", (3.6, -.9, .10), 1.4, "IN").turn("cow.around-1.0", (0, 0, -.45), .6).turn("cow.around+.1", (0, 0, 0), .6)
    # the front of a car from above: the rack lies along x, the wheels stand at its ends and point away from us
    top = ((0, Y, 1.65), 6.9, 0, 34)
    def tyre(x, on=None): q = m.thing((x, Y, 1.55)); q.add(g.ringm(.42, .25, .26, "x", 44), "#2b2d31").add(g.cyl(.26, .20, "x", 32), "#cfd6da", kind="metal").add(g.cyl(.08, .30, "x", 16), "#59626d"); return q
    m.cut("pull", "road", ((.1, -.8, 1.3), 6.6, 0, 8)); c = m.prop("car", (.75, 0, .10)); c.shake(.012, "pull.hand", "pull.weighs"); r = m.person("raju", (-1.05, -.75, .08), -.1, size=1.25); r.arms("pull", "pull.you", .35).shrug("pull.cannot").bob("x", .04, 3, "pull.hand", "pull.weighs"); w = m.prop("weight", (.75, -.2, 3.3), k=1.9, c="#d8452f", on="pull.weighs"); w.go("pull.thousand-.3", (.75, -.2, 1.72), .35, "IN")
    def column(turns=()):            # steering wheel towards us, rod, small gear on the rack
        s = swheel((0, Y - .55, 2.75), (-.35, 0, 0), .95); p = m.thing((0, Y, 1.62)); p.add(g.gear(9, .27, .24, "y", hole=.05), "#f0b429", smooth=False, kind="metal").add(g.ball(.04, (.17, -.14, 0), sub=2), "#e8462f"); m.thing((0, Y, 1.62)).add(g.rod((0, 0, 0), (0, -.50, 1.05), .045, 12), "#59626d", kind="metal"); return s, p
    def rack(on=None): q = m.thing((0, Y, 1.27), on=on); q.add(g.box(1.5, .22, .12, .01), ST, smooth=False, kind="metal"); [q.add(g.box(.075, .22, .09, .005), ST, (-.63 + .14 * i, 0, .10), smooth=False, kind="metal") for i in range(10)]; return q
    fr = ((.08, Y, 2.05), 6.3, 0, 8)
    m.cut("pinion", "bench", fr); s, p = column(); s.sway("y", .7, .4); p.sway("y", .7, .4); m.arrow("pinion.small-.2", (.95, Y - .4, 1.95), (-.48, 0, -.20))
    def steer(line, refs, big=1.7, sl=.30):          # both turn together; the rack slides
        s, p = column(); r = rack(); return s, p, r
    m.cut("rack", "bench", fr); s, p, r = steer("rack", 0); seq = (("rack.turn-.1", 1), ("rack.slides", 0), ("rack.left", -1), ("rack.right-.1", 1)); [(s.turn(a, (-.35, k * 1.2, 0), .5), p.turn(a, (0, k * 1.2, 0), .5), r.go(a, (k * .30, Y, 1.27), .5)) for a, k in seq]; [m.arrow(a, (k * .25, Y - .4, .98 + .06), (k * .55, 0, 0), "#ffe14a", off=o) for a, k, o in (("rack.left-.1", -1, "rack.and"), ("rack.right-.2", 1, None))]
    def axle(seq, tie=True, diff=0, wheel=True):             # from above: rack, two arms, two wheels
        r = m.thing((0, Y, 1.42)); r.add(g.box(1.0, .14, .12, .01), ST, smooth=False, kind="metal"); [r.add(g.box(.05, .10, .12, 0), ST, (-.42 + .093 * i, -.11, 0), smooth=False, kind="metal") for i in range(10)]
        p = m.thing((0, Y - .27, 1.44)); p.add(g.gear(9, .15, .16, "z", hole=.03), "#f0b429", smooth=False, kind="metal").add(g.ball(.03, (.09, 0, .09), sub=2), "#e8462f")
        T = []
        for sx in (-1, 1):
            t = m.thing((sx * 1.05, Y + .30, 1.55)); t.add(g.ringm(.42, .25, .26, "x", 44), "#2b2d31").add(g.cyl(.26, .20, "x", 32), "#cfd6da", kind="metal").add(g.rod((0, 0, 0), (-sx * .12, -.34, -.10), .05, 10), "#e8462f"); b = r.sub((sx * .50, 0, 0)); b.add(g.rod((0, 0, 0), (sx * .42, -.03, .03), .045, 10), "#59b0ff").add(g.ball(.07, (0, 0, 0), sub=2), "#59b0ff"); T.append(t)
        for a, k in seq:
            r.go(a, (k * .13, Y, 1.42), .6); p.turn(a, (0, 0, k * 1.4), .6); [t.turn(a, (0, 0, -k * (.42 + (diff if sx == (1 if k > 0 else -1) else 0))), .6) for t, sx in zip(T, (-1, 1))]
        return r, p, T
    m.cut("arms", "bench", top); axle((("arms.pushes-.1", 1), ("arms.and-.1", -1), ("arms.turn", 1))); [m.arrow("arms.arms-.3", (x, Y - 1.0, 1.45), (0, .55, 0), off="arms.and") for x in (-.72, .72)]
    m.cut("ratio", "bench", ((0, Y, 2.15), 6.4, 0, 12)); s = swheel((-.55, Y - .1, 2.55), (0, 0, 0), 1.0); s.turn("ratio", (0, 3.0, 0), 1.6); m.flow("#ffe14a", [((-.55 + .68 * math.sin(a), Y - .2, 2.55 + .68 * math.cos(a)), .01, 1) for a in [6.0 * i / 30 for i in range(31)]], 22, "ratio.circle-.4", "ratio.so", 1.1, speed=1.5); t = m.thing((.75, Y - .1, 1.62)); t.add(g.ringm(.42, .25, .26, "x", 44), "#2b2d31").add(g.cyl(.26, .20, "x", 32), "#cfd6da", kind="metal"); t.turn("ratio.wheels", (0, 0, .35), 1.0)
    m.arrow("ratio.small-.2", (-.55, Y - .6, 1.55), (.26, 0, 0), "#59b0ff"); m.arrow("ratio.strong-.3", (.35, Y - .8, 1.25), (.95, 0, 0), "#e8462f")
    m.cut("help", "bench", fr); s, p, r = steer("help", 0); mo = m.prop("motor", (.95, Y, 1.75), (0, 0, pi), on="help.motor-.3"); mo.zoom = (.85,) * 3; m.thing((.42, Y, 1.75), on="help.motor-.3").add(g.gear(9, .18, .12, "x", hole=.03), "#59d06a", smooth=False, kind="metal").spin("x", 1.5, "help.helps"); [(s.turn(a, (-.35, k, 0), d), p.turn(a, (0, k, 0), d), r.go(a, (k * .25, Y, 1.27), d)) for a, k, d in (("help.still", .2, .4), ("help.helps-.1", 1.4, .7))]; s.shake(.015, "help.still", "help.motor"); m.flow("#59d06a", [((.9, Y - .4, 2.0), .02, 1), ((.45, Y - .5, 2.45), .02, 1), ((.1, Y - .6, 2.7), .02, 1)], 12, "help.feels", None, 1.2)
    m.cut("inner", "bench", top); r, p, T = axle((("inner.inner-.2", 1),), diff=.30); [m.flow(c, [((x0 + R * (math.cos(a) - 1), Y + .85 + R * math.sin(a), 1.6), .02, 1) for a in [.12 * i for i in range(10)]] if False else [((x0 + d * u * u, Y - .4 - 0 + 1.2 * u + .5, 1.62), .02, 1) for u in (.2, .4, .6, .8, 1.0, 1.2)], 14, "inner.must", None, 1.3, speed=1.5) for c, x0, d in (("#59d06a", 1.05, .75), ("#ffe14a", -1.05, .45))]; [t.shake(.02, "inner.else") for t in T]; m.arrow("inner.more-.2", (1.05, Y - .95, 1.75), (0, .5, 0), "#59d06a")
    m.cut("again", "road", ((0, -.6, 1.5), 9.6, 0, 16)); cow((1.35, .75, .08), 2.6, 1.0).go("again.there", (1.05, .60, .08), .8); c = m.prop("car", (2.9, -1.2, .10), (0, 0, 0)); c.go("again", (-.55, -.75, .10), 2.4, "OUT").turn("again.parks", (0, 0, .25), .7).turn("again.one", (0, 0, 0), .7); w = m.person("woman", (-1.75, -1.5, .08), 0, size=1.3, on="again.and"); w.shrug("again.still")
    m.cut("end", "bench", ((0, Y, 2.0), 5.8, 0, 8)); s, p, r = steer("end", 0); [(s.turn(a, (-.35, k * 1.2, 0), .7), p.turn(a, (0, k * 1.2, 0), .7), r.go(a, (k * .30, Y, 1.27), .7)) for a, k in (("end", 1), ("end.hand", -1))]
    m.cut("end2", "bench", ((0, Y, 2.0), 5.8, 0, 8)); s, p, r = steer("end2", 0); [(s.turn(a, (-.35, k * 1.2, 0), .7), p.turn(a, (0, k * 1.2, 0), .7), r.go(a, (k * .30, Y, 1.27), .7)) for a, k in (("end2", -1), ("end2.into", 1))]; m.flow("#ffe14a", [((.62 * math.sin(a), Y - .75, 2.75 + .62 * math.cos(a)), .01, 1) for a in [5.6 * i / 30 for i in range(31)]], 22, "end2.circle-.4", None, 1.1, speed=1.5); m.arrow("end2.push-.3", (.55, Y - .5, 1.02), (.55, 0, 0), "#e8462f")
