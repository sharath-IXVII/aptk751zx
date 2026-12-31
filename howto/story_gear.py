"""Gears: a hill, a bicycle, and big and small wheels."""
from topic import *
EN = """
come| Come, let's build *gears!
hill| Raju rides to school. Then comes the *hill. He pushes with all his weight, and the bicycle *stops! ~.3
teeth| Two wheels that touch can *slip. So we cut *teeth into them. Now one must take the *other along.
way| Look, they turn in *opposite ways. Put a *third one between, and the last turns like the first.
big| Now a small one with ten teeth turns a big one with *twenty. Two turns here, only *one turn there.
strong| The big one is slower, but twice as *strong! You pay with *turns, and you get *force.
fast| And the other way round, big turns small. That is *weaker, but twice as *fast.
chain| On a bicycle a *chain joins the two. For the hill, the chain jumps to the *biggest wheel at the back.
again| Now his legs spin *quickly, the bicycle goes *slowly, and up he *goes! ~.45
end| Clocks, cars, drills, they all do it. So what are gears? ~.1
end2| *Levers, that go round and *round.
"""
HI = """
[excited] आओ, आज *गियर|gears बनाते हैं!
राजू साइकिल से स्कूल जा रहा है। फिर आती है *चढ़ाई।|hill वो पूरा ज़ोर लगाता है, और साइकिल *रुक|stops जाती है!
छूते हुए दो पहिये *फिसल|slip सकते हैं। तो हम उनमें *दाँत|teeth काटते हैं। अब एक को दूसरे को *साथ|other घुमाना ही पड़ेगा।
देखो, दोनों *उल्टी|opposite दिशा में घूमते हैं। बीच में *तीसरा|third रखो, तो आख़िरी पहले जैसा घूमता है।
अब दस दाँत वाला छोटा गियर, *बीस|twenty दाँत वाले बड़े को घुमाता है। इधर दो चक्कर, उधर सिर्फ़ *एक।|one
बड़ा धीमा है, पर दुगना *ताक़तवर!|strong तुम *चक्कर|turns देते हो, और *ज़ोर|force पाते हो।
[curious] और उल्टा करो, बड़ा छोटे को घुमाए। तो ज़ोर *कम,|weaker पर रफ़्तार *दुगनी।|fast
साइकिल में एक *चेन|chain दोनों को जोड़ती है। चढ़ाई के लिए चेन पीछे के *सबसे|biggest बड़े पहिये पर चढ़ जाती है।
[excited] अब पैर *तेज़|quickly घूमते हैं, साइकिल *धीरे|slowly चलती है, और वो ऊपर *पहुँच|goes जाता है!
घड़ी, गाड़ी, ड्रिल, सब यही करते हैं। तो गियर हैं क्या?
ऐसे *लीवर,|levers जो गोल-गोल *घूमते|round रहते हैं!
"""
TE = """
రండి, ఈరోజు *గేర్లు|gears తయారు చేద్దాం!
రాజు సైకిల్ మీద స్కూల్‌కి వెళ్తున్నాడు. అప్పుడు *కొండ|hill వచ్చింది. బలమంతా పెట్టి తొక్కినా, సైకిల్ *ఆగిపోయింది!|stops
తాకే రెండు చక్రాలు *జారొచ్చు.|slip అందుకే వాటికి *పళ్ళు|teeth పెడతాం. ఇప్పుడు ఒకటి తిరిగితే *రెండోది|other తిరగాల్సిందే.
చూడండి, అవి *వ్యతిరేక|opposite దిశల్లో తిరుగుతాయి. మధ్యలో *మూడోది|third పెడితే, చివరిది మొదటిదానిలా తిరుగుతుంది.
ఇప్పుడు పది పళ్ళ చిన్నది, *ఇరవై|twenty పళ్ళ పెద్దదాన్ని తిప్పుతుంది. ఇక్కడ రెండు చుట్లు, అక్కడ *ఒక్కటే.|one
పెద్దది నెమ్మది, కానీ రెండింతలు *బలం!|strong మీరు *చుట్లు|turns ఇచ్చి, *బలం|force పొందుతారు.
తిరగేస్తే, పెద్దది చిన్నదాన్ని తిప్పుతుంది. బలం *తక్కువ,|weaker కానీ రెండింతలు *వేగం.|fast
సైకిల్‌లో ఒక *చైన్|chain రెండింటినీ కలుపుతుంది. కొండ కోసం, చైన్ వెనక *అతి|biggest పెద్ద చక్రం మీదికి దూకుతుంది.
ఇప్పుడు కాళ్ళు *వేగంగా|quickly తిరుగుతాయి, సైకిల్ *నెమ్మదిగా|slowly వెళ్తుంది, రాజు పైకి *చేరాడు!|goes
గడియారాలు, కార్లు, డ్రిల్లులు, అన్నీ ఇదే చేస్తాయి. మరి గేర్లు అంటే ఏంటి?
గుండ్రంగా తిరిగే *మీటలు,|levers తిరుగుతూనే *ఉంటాయి!|round
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಗೇರ್|gears ಮಾಡೋಣ!
ರಾಜು ಸೈಕಲ್‌ನಲ್ಲಿ ಶಾಲೆಗೆ ಹೋಗ್ತಿದ್ದಾನೆ. ಆಗ *ಬೆಟ್ಟ|hill ಬಂತು. ಪೂರ್ತಿ ಬಲ ಹಾಕಿ ತುಳಿದರೂ, ಸೈಕಲ್ *ನಿಂತುಹೋಯ್ತು!|stops
ಮುಟ್ಟೋ ಎರಡು ಚಕ್ರ *ಜಾರಬಹುದು.|slip ಹಾಗಾಗಿ ಅವಕ್ಕೆ *ಹಲ್ಲು|teeth ಮಾಡ್ತೀವಿ. ಈಗ ಒಂದು ತಿರುಗಿದರೆ *ಇನ್ನೊಂದು|other ತಿರುಗಲೇಬೇಕು.
ನೋಡಿ, ಅವು *ವಿರುದ್ಧ|opposite ದಿಕ್ಕಿನಲ್ಲಿ ತಿರುಗ್ತವೆ. ಮಧ್ಯೆ *ಮೂರನೆಯದು|third ಇಟ್ಟರೆ, ಕೊನೆಯದು ಮೊದಲನೆಯದರ ತರ ತಿರುಗುತ್ತೆ.
ಈಗ ಹತ್ತು ಹಲ್ಲಿನ ಚಿಕ್ಕದು, *ಇಪ್ಪತ್ತು|twenty ಹಲ್ಲಿನ ದೊಡ್ಡದನ್ನು ತಿರುಗಿಸುತ್ತೆ. ಇಲ್ಲಿ ಎರಡು ಸುತ್ತು, ಅಲ್ಲಿ *ಒಂದೇ.|one
ದೊಡ್ಡದು ನಿಧಾನ, ಆದರೆ ಎರಡು ಪಟ್ಟು *ಬಲ!|strong ನೀವು *ಸುತ್ತು|turns ಕೊಟ್ಟು, *ಬಲ|force ಪಡೀತೀರಿ.
ತಿರುಗಾ ಮಾಡಿದರೆ, ದೊಡ್ಡದು ಚಿಕ್ಕದನ್ನು ತಿರುಗಿಸುತ್ತೆ. ಬಲ *ಕಡಿಮೆ,|weaker ಆದರೆ ಎರಡು ಪಟ್ಟು *ವೇಗ.|fast
ಸೈಕಲ್‌ನಲ್ಲಿ ಒಂದು *ಚೈನ್|chain ಎರಡನ್ನೂ ಸೇರಿಸುತ್ತೆ. ಬೆಟ್ಟಕ್ಕೆ, ಚೈನ್ ಹಿಂದಿನ *ಅತಿ|biggest ದೊಡ್ಡ ಚಕ್ರಕ್ಕೆ ಹಾರುತ್ತೆ.
ಈಗ ಕಾಲು *ಬೇಗ|quickly ತಿರುಗುತ್ತೆ, ಸೈಕಲ್ *ನಿಧಾನ|slowly ಹೋಗುತ್ತೆ, ರಾಜು ಮೇಲೆ *ತಲುಪಿದ!|goes
ಗಡಿಯಾರ, ಕಾರು, ಡ್ರಿಲ್, ಎಲ್ಲವೂ ಇದನ್ನೇ ಮಾಡ್ತವೆ. ಗೇರ್ ಅಂದರೆ ಏನು?
ಸುತ್ತ ತಿರುಗೋ *ಸನ್ನೆಕೋಲು,|levers ತಿರುಗ್ತಾನೇ *ಇರುತ್ತೆ!|round
"""
META = """
Why gears make a hill easy | Raju's bicycle stops on the hill. Cut teeth into two wheels, and see how turns become force.
गियर से चढ़ाई आसान क्यों होती है | चढ़ाई पर राजू की साइकिल रुक जाती है। दो पहियों में दाँत काटो, और देखो चक्कर कैसे ज़ोर बन जाते हैं।
గేర్లు కొండని ఎలా తేలిక చేస్తాయి | కొండ మీద రాజు సైకిల్ ఆగిపోయింది. రెండు చక్రాలకి పళ్ళు పెట్టి, చుట్లు బలంగా ఎలా మారతాయో చూడండి.
ಗೇರ್ ಬೆಟ್ಟವನ್ನು ಹೇಗೆ ಸುಲಭ ಮಾಡುತ್ತೆ | ಬೆಟ್ಟದಲ್ಲಿ ರಾಜುವಿನ ಸೈಕಲ್ ನಿಂತುಹೋಯ್ತು. ಎರಡು ಚಕ್ರಕ್ಕೆ ಹಲ್ಲು ಮಾಡಿ, ಸುತ್ತು ಹೇಗೆ ಬಲ ಆಗುತ್ತೆ ನೋಡಿ.
#gears #bicycle #machines #physics
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "hill:roll*.4 hill.stops:squeal*.5 teeth.teeth:clank way:grind*.3 big:grind*.3 strong.strong:thud fast.fast:whoosh chain.jumps:clank again:roll*.5 again.goes:ding"))


def scene(m, g):
    Y = -7.5; E = lambda c, k=1.1: g.mat(c, glow=k); GR = "#6aa84f"
    def cg(at, n, c, k=.052, on=None, w=.16, phase=0):          # a gear whose size follows its teeth
        r = n * k; q = m.thing(at, (0, phase, 0), on=on); q.add(g.gear(n, r, w, "y", hole=r * .2), c, smooth=False, kind="metal").add(g.ringm(r * .36, r * .2, w * 1.3, "y", 28), "#33383f", kind="metal").add(g.cyl(.055, w * 1.5, "y", 18, at=(r * .62, 0, 0)), "#ffffff"); q.r = r; return q
    m.cut("come", "bench", ((.05, Y, 2.0), 6.4, 0, 6)); a = cg((.0, Y, 1.85), 12, "#d8452f"); b = cg((.99, Y, 2.05), 8, "#f0b429", phase=.2); a.spin("y", .2); b.spin("y", -.3); m.person("raju", (-1.2, -6.6, .95), -.6, stand=.95).cheer("come.gears")
    T = .42                                             # the slope of the hill
    def hill(): 
        m.sky("#a9d8ee", Y + 3.5); b = g.bmesh.new(); P = [(-3.6, .05), (-.9, .05), (2.9, .05 + 3.8 * math.tan(T)), (4.5, .05 + 3.8 * math.tan(T)), (4.5, -.3), (-3.6, -.3)]
        f = [b.verts.new((x, -1.1, z)) for x, z in P]; h = [b.verts.new((x, 1.3, z)) for x, z in P]; b.faces.new(f); b.faces.new(h[::-1]); [b.faces.new((f[i], f[i - 1], h[i - 1], h[i])) for i in range(6)]; g.bmesh.ops.recalc_face_normals(b, faces=b.faces); m.thing((0, Y, 0)).add(b, GR, smooth=False)
    def rider(at, rot=0.0):
        q = m.thing(at, (0, rot, 0)); b = m.prop("bicycle", (0, 0, 0)); b.e.parent = q.e; p = m.person("raju", (-.12, 0, .72), 0, size=.95); p.e.parent = q.e; q.b = b; q.p = p; b.wheels = [x for x in (getattr(b, "a", None), getattr(b, "b", None), getattr(b, "k", None)) if x]; return q
    hc = ((0, Y, 1.75), 8.6, 0, 5)
    m.cut("hill", "yard", hc); hill(); q = rider((-2.4, Y, .08)); q.go("hill", (-1.05, Y, .10), 1.9, "LINE").turn("hill.hill-.2", (0, -T, 0), .5).go("hill.hill-.1", (-.35, Y, .33), 1.2, "OUT").shake(.018, "hill.pushes", "hill.stops").go("hill.stops", (-.50, Y, .27), .4); [w.spin("y", 1.0, "hill", "hill.hill+.6") for w in q.b.wheels]; q.p.shrug("hill.stops")
    c0 = ((0, Y, 2.05), 5.6, 0, 4)
    m.cut("teeth", "bench", c0); [m.thing((x, Y, 2.05), off="teeth.teeth-.1").add(g.cyl(.5, .16, "y", 48), c, kind="metal").add(g.cyl(.06, .22, "y", 18, at=(.3, 0, 0)), "#ffffff").spin("y", hz, "teeth", "teeth.we") for x, c, hz in ((-.5, "#d8452f", .5), (.5, "#4a8fc0", 0))]
    a = cg((-.5, Y, 2.05), 10, "#d8452f", on="teeth.teeth-.1"); b = cg((.525, Y, 2.05), 10, "#4a8fc0", on="teeth.teeth-.1", phase=.314); a.spin("y", .35, "teeth.now"); b.spin("y", -.35, "teeth.now")
    m.cut("way", "bench", ((0, Y, 2.05), 6.0, 0, 4)); a = cg((-.86, Y, 2.05), 8, "#d8452f"); b = cg((-.02, Y, 2.05), 8, "#4a8fc0", phase=.393); a.spin("y", .35); b.spin("y", -.35); c = cg((.82, Y, 2.05), 8, "#59a85a", on="way.third-.3"); c.spin("y", .35)
    for x, s, r in ((-.86, 1, "way.opposite-.3"), (-.02, -1, "way.opposite"), (.82, 1, "way.last-.2")): m.arrow(r, (x - s * .24, Y - .4, 2.78), (s * .48, 0, 0), "#ffe14a")
    def pair(line, sm=.5, crank=1): a = cg((-.80, Y, 2.0), 10, "#d8452f", k=.043); b = cg((.52, Y, 2.0), 20, "#4a8fc0", k=.0435, phase=.157); a.spin("y", sm); b.spin("y", -sm / 2); return a, b
    bc = ((.08, Y, 2.1), 6.9, 0, 4)
    def count(x, n, ref, dt, c): [m.thing((x + .24 * i, Y - .3, 3.18), on=f"{ref}+{dt * i:.2f}").add(g.ball(.09), E(c, 1.15)) for i in range(n)]
    m.cut("big", "bench", bc); pair("big"); count(-.92, 2, "big.two-.1", .35, "#ff5a3a"); count(.52, 1, "big.only", 0, "#59b0ff")
    m.cut("strong", "bench", bc); pair("strong"); rp = m.thing((1.42, Y - .2, 2.0)).add(g.rod((0, 0, 0), (0, 0, -.25), .022, 8), "#e9d9a8"); w = m.prop("weight", (1.18, Y - .45, 1.2), k=1.0, c="#4a8fc0"); w.go("strong.strong-.2", (1.18, Y - .45, 1.75), 1.4); rp.off("strong+.05"); s = m.prop("weight", (-.95, Y - .45, 1.2), k=.6, c="#d8452f"); s.go("strong.strong-.2", (-.95, Y - .45, 1.48), 1.4)
    [m.arrow(r, (x, Y - .5, 2.78), (0, 0, h), c) for r, x, h, c in (("strong.turns-.2", -.80, .28, "#ff5a3a"), ("strong.force-.2", .52, .55, "#59b0ff"))]
    m.cut("fast", "bench", bc); a = cg((-.52, Y, 2.0), 20, "#4a8fc0", k=.0435); b = cg((.80, Y, 2.0), 10, "#d8452f", k=.043, phase=.0); a.spin("y", .4); b.spin("y", -.8); m.flow("#ffe14a", [((.80 + .62 * math.cos(t), Y - .2, 2.0 + .62 * math.sin(t)), .01, 1) for t in [2.4 - 6.0 * i / 24 for i in range(25)]], 16, "fast.fast-.2", None, 1.0, speed=3)
    # the bicycle's chain: front wheel left, a stack of three at the back
    cx = lambda x0, r0, x1, r1, y: [(x0, y, 2.0 + r0), (x1, y, 2.0 + r1)] + [(x1 + r1 * math.sin(a), y, 2.0 + r1 * math.cos(a)) for a in [.4 * i for i in range(1, 8)]] + [(x1, y, 2.0 - r1), (x0, y, 2.0 - r0)] + [(x0 - r0 * math.sin(a), y, 2.0 - r0 * math.cos(a)) for a in [.4 * i for i in range(1, 8)]] + [(x0, y, 2.0 + r0)]
    m.cut("chain", "bench", ((.12, Y, 2.0), 6.6, 22, 9)); f = cg((-.78, Y, 2.0), 12, "#8f979d", k=.033, w=.08); f.spin("y", .4); S = [cg((.72, Y - .16 + .14 * i, 2.0), n, c, k=.033, w=.06) for i, (n, c) in enumerate(((8, "#f0b429"), (12, "#d88a3a"), (17, "#d8452f")))]; [s.spin("y", .4 * 12 / 8, off="chain.jumps") for s in S]; [s.spin("y", .4 * 12 / 17, "chain.jumps") for s in S]
    m.flow("#2b2f36", cx(-.78, .42, .72, .29, Y - .17), 60, None, "chain.jumps", 1.1, lanes=0, speed=.6); m.flow("#2b2f36", cx(-.78, .42, .72, .60, Y - .02), 70, "chain.jumps", None, 1.1, lanes=0, speed=.6); m.arrow("chain.biggest-.3", (1.35, Y - .3, 2.75), (-.28, 0, -.24))
    m.cut("again", "yard", hc); hill(); q = rider((-1.05, Y, .10), -T); q.go("again", (1.0, Y, .10 + 2.05 * math.tan(T)), 4.2, "LINE"); [w.spin("y", .35) for w in q.b.wheels]; k = getattr(q.b, "k", None); k and k.spin("y", 1.2); q.p.cheer("again.goes")
    m.cut("end", "bench", ((0, Y, 2.05), 6.0, 0, 4)); c = m.prop("clock", (-.68, Y, 2.15), on="end", r=.45); c.min.spin("y", .4); c.hour.spin("y", .035); d = m.prop("motor", (.45, Y, 2.35), on="end.drills-.3"); t = d.sub((.5, 0, 0)); t.add(g.cyl(.05, .55, "x", 6, r2=.02, at=(.2, 0, 0)), "#cfd6da", kind="metal"); t.spin("x", 2); m.thing((.35, Y, 1.75), on="end.drills-.3").add(g.box(.2, .2, .8, .04), "#33383f")
    m.cut("end2", "bench", c0); a = cg((-.42, Y, 2.05), 12, "#d8452f"); b = cg((.71, Y, 2.05), 10, "#4a8fc0", phase=.0); a.spin("y", .25); b.spin("y", -.3); l = a.sub((0, -.14, 0), on="end2.levers-.2"); [l.add(g.box(1.2, .05, .10, .02), E("#ffe14a", 1.0), (0, 0, 0), (0, t, 0), smooth=False) for t in (0, 1.047, 2.094)]
