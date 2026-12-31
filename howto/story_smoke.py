"""The smoke alarm: a nose made of light."""
from topic import *
import random
EN = """
come| Come, let's build a *smoke alarm!
night| It is night, and grandma *sleeps. In the kitchen, a cloth touches the *stove. Who will *wake her? ~.3
nose| Not her nose. When we sleep, the nose sleeps *too! So we need one that never gets *tired.
box| Take a small *dark box. Inside, a tiny lamp, and a little *eye that sees light.
corner| But between them there is a *corner. The light goes past, and the eye sees *nothing.
smoke| Now the *smoke comes in. Tiny black bits, floating in the *beam.
hit| Light hits the bits, and jumps *everywhere. And some of it lands in the *eye!
beep| The eye gives a small *current. And the horn *screams!
place| Smoke climbs *up. That is why the alarm sits on the *ceiling.
again| Grandma wakes up, and turns off the *stove. Everybody is *safe! ~.45
test| So press the *test button once a month. A dead *battery cannot shout.
end| So what is a smoke alarm? ~.1
end2| A nose made of *light, that never *sleeps!
"""
HI = """
[excited] आओ, आज *धुएँ|smoke का अलार्म बनाते हैं!
रात है, और दादी *सो|sleeps रही हैं। रसोई में एक कपड़ा *चूल्हे|stove को छू जाता है। उन्हें कौन *जगाएगा?|wake
उनकी नाक नहीं। जब हम सोते हैं, नाक *भी|too सो जाती है! तो हमें ऐसी नाक चाहिए, जो कभी *थके|tired नहीं।
एक छोटा *अँधेरा|dark डिब्बा लो। अंदर एक नन्हा दीया, और एक छोटी *आँख|eye जो रोशनी देखती है।
पर उनके बीच एक *मोड़|corner है। रोशनी बग़ल से निकल जाती है, और आँख को *कुछ|nothing नहीं दिखता।
[curious] अब *धुआँ|smoke अंदर आता है। नन्हे काले कण, जो *किरण|beam में तैरते हैं।
रोशनी उनसे टकराकर *हर|everywhere तरफ़ उछलती है। और थोड़ी सी *आँख|eye में जा गिरती है!
आँख हल्का सा *करंट|current देती है। और भोंपू *चिल्लाता|screams है!
धुआँ *ऊपर|up चढ़ता है। इसीलिए अलार्म *छत|ceiling पर लगता है।
[excited] दादी जागती हैं, और *चूल्हा|stove बंद करती हैं। सब *सुरक्षित|safe हैं!
तो महीने में एक बार *टेस्ट|test बटन दबाओ। मरी हुई *बैटरी|battery चिल्ला नहीं सकती।
तो धुएँ का अलार्म है क्या?
*रोशनी|light से बनी एक नाक, जो कभी *सोती|sleeps नहीं!
"""
TE = """
రండి, ఈరోజు *పొగ|smoke అలారం తయారు చేద్దాం!
రాత్రి అయింది, బామ్మ *నిద్రపోతోంది.|sleeps వంటగదిలో ఒక బట్ట *పొయ్యిని|stove తాకింది. ఆమెని ఎవరు *లేపుతారు?|wake
ఆమె ముక్కు కాదు. మనం నిద్రపోతే, ముక్కు *కూడా|too నిద్రపోతుంది! అందుకే ఎప్పుడూ *అలిసిపోని|tired ముక్కు కావాలి.
ఒక చిన్న *చీకటి|dark పెట్టె తీసుకోండి. లోపల ఒక బుల్లి దీపం, వెలుగుని చూసే ఒక చిన్న *కన్ను.|eye
కానీ వాటి మధ్య ఒక *మలుపు|corner ఉంది. వెలుగు పక్కనుంచి పోతుంది, కంటికి *ఏమీ|nothing కనిపించదు.
ఇప్పుడు *పొగ|smoke లోపలికి వస్తుంది. బుల్లి నల్లని కణాలు, *కిరణంలో|beam తేలుతూ.
వెలుగు వాటిని గుద్ది *అన్నివైపులా|everywhere ఎగురుతుంది. కొంచెం *కంట్లో|eye పడుతుంది!
కన్ను కొంచెం *కరెంట్|current ఇస్తుంది. హారన్ *అరుస్తుంది!|screams
పొగ *పైకి|up వెళ్తుంది. అందుకే అలారం *సీలింగ్|ceiling మీద ఉంటుంది.
బామ్మ లేచి, *పొయ్యి|stove ఆపేసింది. అందరూ *క్షేమం!|safe
అందుకే నెలకి ఒకసారి *టెస్ట్|test బటన్ నొక్కండి. చచ్చిపోయిన *బ్యాటరీ|battery అరవలేదు.
మరి పొగ అలారం అంటే ఏంటి?
*వెలుగుతో|light చేసిన, ఎప్పుడూ *నిద్రపోని|sleeps ముక్కు!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಹೊಗೆ|smoke ಅಲಾರಂ ಮಾಡೋಣ!
ರಾತ್ರಿ ಆಗಿದೆ, ಅಜ್ಜಿ *ಮಲಗಿದ್ದಾರೆ.|sleeps ಅಡುಗೆಮನೆಯಲ್ಲಿ ಒಂದು ಬಟ್ಟೆ *ಒಲೆಗೆ|stove ತಾಗಿದೆ. ಅವರನ್ನ ಯಾರು *ಎಬ್ಬಿಸ್ತಾರೆ?|wake
ಅವರ ಮೂಗಲ್ಲ. ನಾವು ಮಲಗಿದರೆ, ಮೂಗು *ಕೂಡ|too ಮಲಗುತ್ತೆ! ಹಾಗಾಗಿ ಎಂದೂ *ದಣಿಯದ|tired ಮೂಗು ಬೇಕು.
ಒಂದು ಚಿಕ್ಕ *ಕತ್ತಲೆ|dark ಪೆಟ್ಟಿಗೆ ತಗೊಳ್ಳಿ. ಒಳಗೆ ಒಂದು ಪುಟ್ಟ ದೀಪ, ಬೆಳಕು ನೋಡೋ ಒಂದು ಚಿಕ್ಕ *ಕಣ್ಣು.|eye
ಆದರೆ ಅವುಗಳ ಮಧ್ಯೆ ಒಂದು *ತಿರುವು|corner ಇದೆ. ಬೆಳಕು ಪಕ್ಕದಿಂದ ಹೋಗುತ್ತೆ, ಕಣ್ಣಿಗೆ *ಏನೂ|nothing ಕಾಣಲ್ಲ.
ಈಗ *ಹೊಗೆ|smoke ಒಳಗೆ ಬರುತ್ತೆ. ಪುಟ್ಟ ಕಪ್ಪು ಕಣಗಳು, *ಕಿರಣದಲ್ಲಿ|beam ತೇಲ್ತಾ.
ಬೆಳಕು ಅವಕ್ಕೆ ಬಡಿದು *ಎಲ್ಲಾಕಡೆ|everywhere ಪುಟಿಯುತ್ತೆ. ಸ್ವಲ್ಪ *ಕಣ್ಣಿಗೆ|eye ಬೀಳುತ್ತೆ!
ಕಣ್ಣು ಸ್ವಲ್ಪ *ಕರೆಂಟ್|current ಕೊಡುತ್ತೆ. ಹಾರನ್ *ಕಿರುಚುತ್ತೆ!|screams
ಹೊಗೆ *ಮೇಲೆ|up ಹೋಗುತ್ತೆ. ಅದಕ್ಕೇ ಅಲಾರಂ *ಚಾವಣಿ|ceiling ಮೇಲೆ ಇರುತ್ತೆ.
ಅಜ್ಜಿ ಎದ್ದು, *ಒಲೆ|stove ಆರಿಸ್ತಾರೆ. ಎಲ್ಲರೂ *ಕ್ಷೇಮ!|safe
ಹಾಗಾಗಿ ತಿಂಗಳಿಗೊಮ್ಮೆ *ಟೆಸ್ಟ್|test ಬಟನ್ ಒತ್ತಿ. ಸತ್ತ *ಬ್ಯಾಟರಿ|battery ಕಿರುಚಲ್ಲ.
ಹೊಗೆ ಅಲಾರಂ ಅಂದರೆ ಏನು?
*ಬೆಳಕಿನಿಂದ|light ಮಾಡಿದ, ಎಂದೂ *ಮಲಗದ|sleeps ಮೂಗು!
"""
META = """
How a smoke alarm smells with light | Grandma sleeps, and the kitchen starts to smoke. A dark box, a tiny lamp and one little eye wake her in time.
धुएँ का अलार्म रोशनी से कैसे सूँघता है | दादी सो रही हैं, और रसोई में धुआँ उठता है। एक अँधेरा डिब्बा, नन्हा दीया और एक छोटी आँख उन्हें समय पर जगाती है।
పొగ అలారం వెలుగుతో ఎలా వాసన చూస్తుంది | బామ్మ నిద్రలో ఉంది, వంటగదిలో పొగ. ఒక చీకటి పెట్టె, బుల్లి దీపం, ఒక చిన్న కన్ను ఆమెని సమయానికి లేపుతాయి.
ಹೊಗೆ ಅಲಾರಂ ಬೆಳಕಿನಿಂದ ಹೇಗೆ ವಾಸನೆ ನೋಡುತ್ತೆ | ಅಜ್ಜಿ ಮಲಗಿದ್ದಾರೆ, ಅಡುಗೆಮನೆಯಲ್ಲಿ ಹೊಗೆ. ಒಂದು ಕತ್ತಲೆ ಪೆಟ್ಟಿಗೆ, ಪುಟ್ಟ ದೀಪ, ಚಿಕ್ಕ ಕಣ್ಣು ಅವರನ್ನ ಸಮಯಕ್ಕೆ ಎಬ್ಬಿಸ್ತವೆ.
#smokealarm #safety #fire #howitworks
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "night.touches:hiss*.5 box.lamp:click box.eye:click smoke:hiss*.4 hit.lands:ding beep.screams:beep*1.3 again>again.turns:beep*.6 again.turns:click again.safe:ding test.press:click test.button:beep*.6"))


def scene(m, g):
    Y = -7.5; F = .34; E = lambda c, k=1.1: g.mat(c, glow=k); pi = math.pi; V = g.Vector; RD = "#ff5a4a"; LT = "#ffd34a"
    def alarm(at, k=1.0, rot=(0, 0, 0), on=None):          # hangs down from its flat side
        q = m.thing(at, rot, on=on); q.add(g.lathe([(0, 0), (.50, 0), (.52, -.05), (.50, -.14), (.36, -.24), (0, -.26)], "z", 44), "#f7f5ee"); [q.add(g.box(.05, .03, .09, .01), "#59626d", (.505 * math.cos(a), .505 * math.sin(a), -.09), (0, 0, a + pi / 2), smooth=False) for a in [i * pi / 12 for i in range(24)]]; q.l = q.sub((.18, -.12, -.255)); q.l.add(g.ball(.045), "#8a2a22"); q.add(g.cyl(.11, .04, "z", 24, at=(-.05, 0, -.265)), "#d9d4c4"); q.zoom = (k,) * 3; return q
    m.cut("come", "bench", ((.05, Y, 2.0), 5.8, 0, 2)); q = alarm((.35, Y, 2.35), 1.5, (-.55, 0, 0)); q.l.paint("come.alarm-.2", E("#ff3a2a", 1.6)); m.person("girl", (-1.2, -6.6, .95), -.6, stand=.95).cheer("come.alarm")
    rc = ((0, Y, 1.9), 7.6, 0, 4); T = F + .79
    def kitchen(fire=None, off=None):
        t = m.prop("table", (.78, Y - .1, F), w=1.05, d=.65); m.prop("stove", (.70, Y - .1, T)); m.prop("pot", (.70, Y - .1, T + .19), r=.2, h=.22); c = m.thing((1.12, Y - .25, T + .16)); c.add(g.box(.34, .04, .5, .02), "#4a8fc0", (0, 0, -.06), (0, .35, 0)).add(g.box(.35, .045, .06, .01), "#f4efe2", (0, 0, .05), (0, .35, 0))
        if fire: [m.prop("flame", (1.02 + .10 * i, Y - .34, T + .16), k=.42 - .06 * i, on=fire, off=off).sway("y", .15, 2.3 + i) for i in range(2)]; m.flow("smoke", [((1.05, Y - .3, T + .4), .05, .8), ((1.0, Y - .2, 2.6), .18, .8), ((.5, Y - .1, 3.25), .3, .8)], 40, fire, off, .75)
    def bed(): m.prop("bed", (-.72, Y + .5, F))
    m.cut("night", "room", rc, dark=True); m.night("night", None); kitchen("night.touches"); BD = m.prop("bed", (-.75, Y + .1, F)); BD.zoom = (.62,) * 3; h = m.thing((-1.12, Y - .02, F + .60)); h.add(g.ball(.20), "#9a6340").add(g.ball(.215, (-.03, .03, .03)), "#eceff0"); h.bob("z", .012, .3); m.thing((-.62, Y + .02, F + .50)).add(g.ball(.40, sq=(1.25, .75, .42)), "#8a4fa0"); [m.thing((-.95 + .16 * i, Y - .2, F + 1.0 + .2 * i)).add(g.box(.16 + .04 * i, .02, .03, 0), "#ffffff", (0, 0, .07 + .02 * i), smooth=False, ink=False).add(g.box(.16 + .04 * i, .02, .03, 0), "#ffffff", (0, 0, -.07 - .02 * i), smooth=False, ink=False).add(g.box(.21 + .05 * i, .02, .03, 0), "#ffffff", (0, 0, 0), (0, -.75, 0), smooth=False, ink=False).bob("z", .04, .4) for i in range(3)]
    m.cut("nose", "bench", ((0, Y, 2.05), 5.8, 0, 3)); q = m.thing((0, Y + .3, 1.95)); q.add(g.ball(.95, sq=(1, .7, 1.05), sub=4), "#9a6340").add(g.ball(1.0, (0, .16, .12), (1, .7, 1.05), sub=4), "#eceff0"); q.add(g.ball(.17, (0, -.70, -.10), (1, 1, 1.1)), "#8a5536"); [q.add(g.tube([V((s * .38 + .2 * t, -.66, .16 - .08 * (1 - t * t))) for t in (-1, -.5, 0, .5, 1)], .035, 8), "#241a16") for s in (-1, 1)]; q.add(g.tube([V((.2 * t, -.64, -.50 - .05 * (1 - t * t))) for t in (-1, -.5, 0, .5, 1)], .03, 8), "#6b2f28"); q.bob("z", .03, .3); m.flow("smoke", [((-1.2, Y - .7, 1.45), .08, .8), ((0, Y - .8, 1.62), .10, .8), ((1.3, Y - .7, 2.3), .2, .8)], 34, "nose.not", None, .65); x = m.thing((.0, Y - .85, 1.88), on="nose.too-.1", off="nose.need-.2"); [x.add(g.rod((-s * .25, 0, -.25), (s * .25, 0, .25), .05, 10), E("#e8462f", 1.2)) for s in (-1, 1)]
    # the chamber seen from the front: lamp low left shining right-up; the eye low right behind a wall
    bc = ((0, Y, 2.45), 7.4, 0, 4); L0, L1, EY, HUB = (-.88, 2.12), (.95, 3.30), (.72, 2.12), (-.02, 2.68)
    def chamber(beam=None, lamp=None, eye=None, smoke=None, lit=True):
        q = m.thing((0, Y + .35, 2.65)); q.add(g.cyl(1.36, .10, "y", 64), "#1c2026").add(g.ringm(1.42, 1.32, .55, "y", 64, at=(0, -.2, 0)), "#f7f5ee"); m.thing((.30, Y, 1.92)).add(g.box(.10, .4, .72, .02), "#4a5058", smooth=False)
        a = math.atan2(L1[1] - L0[1], L1[0] - L0[0]); l = m.thing((L0[0], Y, L0[1]), (0, -a, 0), on=lamp); l.add(g.cyl(.15, .30, "x", 24, at=(-.12, 0, 0)), "#e8862f").add(g.ball(.13, (.06, 0, 0)), E("#fff3a0", 1.6) if lit else "#dfe6e4"); e = m.thing((EY[0] + .15, Y, EY[1] - .02), (0, .65, 0), on=eye); e.add(g.ball(.24), "#ffffff").add(g.ball(.13, (-.14, -.12, 0)), "#4a8fc0").add(g.ball(.07, (-.20, -.17, 0)), "#14100e")
        if beam: d = math.hypot(L1[0] - L0[0], L1[1] - L0[1]); b = m.thing((L0[0], Y + .05, L0[1]), (0, -a, 0), on=beam); b.add(g.cyl(.085, d - .12, "x", 20, r2=.13, at=(d / 2 + .1, 0, 0)), E(LT, 1.2))
        if smoke: random.seed(4); [m.thing((HUB[0] + random.gauss(0, .42), Y - .22, HUB[1] + random.gauss(0, .30)), on=None).add(g.ball(random.uniform(.045, .075), sub=2), "#6b7078").bob("z", .05, random.uniform(.3, .8)) for _ in range(26)]
        return l, e
    m.cut("box", "bench", bc); l, e = chamber(None, "box.tiny-.2", "box.eye-.2")
    m.cut("corner", "bench", bc); chamber("corner.light-.2"); m.arrow("corner.there", (.30, Y - .5, 2.85), (0, 0, -.42), "#ffffff", off="corner.light"); x = m.thing((.88, Y - .5, 2.55), on="corner.nothing-.2"); [x.add(g.rod((-s * .14, 0, -.14), (s * .14, 0, .14), .035, 10), E("#e8462f", 1.2)) for s in (-1, 1)]
    m.cut("smoke", "bench", bc); chamber("smoke"); m.flow("smoke", [((-1.9, Y - .3, 3.4), .25, .8), ((-.6, Y - .3, 2.9), .3, .8), ((.2, Y - .3, 2.65), .35, .6), ((.9, Y - .3, 3.0), .3, .6)], 60, "smoke", None, .5)
    m.cut("hit", "bench", bc); chamber("hit", smoke=True); [m.thing((HUB[0], Y - .3, HUB[1]), (0, -a, 0), on=f"hit.everywhere{-.5 + .07 * i:+.2f}").add(g.rod((.12, 0, 0), (.70, 0, 0), .035, 8), E(LT, 1.4)) for i, a in enumerate((pi * .5, pi * .72, pi * .95, pi * 1.2, pi * 1.45, pi * .3))]; dx, dz = EY[0] - HUB[0], EY[1] - HUB[1]; m.thing((HUB[0], Y - .32, HUB[1]), (0, -math.atan2(dz, dx), 0), on="hit.lands-.2").add(g.rod((.1, 0, 0), (math.hypot(dx, dz) - .1, 0, 0), .045, 10), E("#fff3a0", 1.7)); m.burst("#ffe14a", (EY[0], Y - .4, EY[1]), "hit.lands", 24, 1.2)
    m.cut("beep", "bench", ((.12, Y, 2.1), 7.2, 0, 4)); m.thing((-.95, Y, 2.05), (0, 0, 0)).add(g.ball(.34), "#ffffff").add(g.ball(.18, (.06, -.22, 0)), "#4a8fc0").add(g.ball(.095, (.07, -.36, 0)), "#14100e"); m.thing((0, 0, 0)).add(g.tube([V((-.62, Y, 1.95)), V((-.2, Y, 1.6)), V((.3, Y, 1.7)), V((.5, Y, 2.0))], .035, 10), "#d8452f"); m.flow("#59b0ff", [((-.62, Y - .15, 1.95), .02, 1), ((-.2, Y - .15, 1.6), .02, 1), ((.3, Y - .15, 1.7), .02, 1), ((.5, Y - .15, 2.0), .02, 1)], 12, "beep.gives", None, 1.4, speed=1.6); h = m.thing((.55, Y, 2.05)); h.add(g.lathe([(.0, 0), (.12, 0), (.14, .22), (.24, .42), (.44, .58), (.40, .58), (.20, .44), (.0, .30)], "x", 40), "#e8462f"); h.shake(.025, "beep.screams"); [m.thing((1.12 + .11 * i, Y - .1, 2.05), on=f"beep.screams{-.1 + .12 * i:+.2f}").add(g.tube([V(((.05 + .07 * i) * math.cos(t), 0, (.26 + .13 * i) * math.sin(t))) for t in [-1 + .2 * j for j in range(11)]], .035, 6), E("#ffe14a", 1.3)) for i in range(3)]
    m.cut("place", "room", rc); kitchen("place"); m.thing((0, Y + .2, 3.62)).add(g.box(4, 1.6, .10, 0), "#f4efe2", smooth=False); a = alarm((-.10, Y - .1, 3.57), .62, on="place.why-.2"); m.arrow("place.climbs", (.45, Y - .5, 2.0), (0, 0, .7), "#59d06a", off="place.why")
    m.cut("again", "room", rc); kitchen("again", "again.turns"); m.thing((0, Y + .2, 3.62)).add(g.box(4, 1.6, .10, 0), "#f4efe2", smooth=False); a = alarm((-.10, Y - .1, 3.57), .62); a.l.paint("again", E("#ff3a2a", 1.8)).paint("again.turns", "#8a2a22"); a.shake(.012, "again", "again.turns"); p = m.person("grandma", (-1.5, Y - .3, F), 0, size=1.3); p.walk("again.wakes", (-.28, Y - .3, F), 1.1).cheer("again.safe")
    m.cut("test", "bench", ((0, Y, 2.05), 5.8, 0, 2)); q = alarm((0, Y, 2.45), 1.7, (-.75, 0, 0)); q.l.paint("test.button-.1", E("#ff3a2a", 1.8)).paint("test.once", "#8a2a22"); m.arrow("test.press-.2", (-.09, Y - 1.2, 1.35), (0, .15, .42), "#59d06a", off="test.month"); b = m.prop("battery", (.0, Y - .3, 1.42), k=1.6, on="test.dead-.2"); x = m.thing((0, Y - .75, 1.45), on="test.cannot-.1"); [x.add(g.rod((-s * .25, 0, -.2), (s * .25, 0, .2), .05, 10), E("#e8462f", 1.2)) for s in (-1, 1)]
    m.cut("end", "bench", bc); chamber("end")
    m.cut("end2", "bench", bc); l, e = chamber("end2", smoke=True); dx, dz = EY[0] - HUB[0], EY[1] - HUB[1]; m.thing((HUB[0], Y - .32, HUB[1]), (0, -math.atan2(dz, dx), 0), on="end2.light-.2").add(g.rod((.1, 0, 0), (math.hypot(dx, dz) - .1, 0, 0), .045, 10), E("#fff3a0", 1.7))
