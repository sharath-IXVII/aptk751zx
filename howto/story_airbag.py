"""The airbag: Raju wants to keep an egg safe in his toy car."""
from topic import *
import math
EN = """
come| Come, let's build an *airbag!
egg| Raju puts an *egg in his toy car. A little push, a wall, and *crack! Oh no. ~.5
why| The car stops at once. But the egg does *not! It flies on, and hits the hard *glass.
pillow| Now he puts a *pillow in front. Same push, same wall, and the egg is *safe! It stops slowly, and softly.
fold| But who can drive behind a pillow? So he hides it, *folded, inside the steering wheel.
sensor| A small *sensor feels the crash, and a *spark makes a lot of *gas, in a moment.
fill| The bag is full before you can *blink!
holes| Then the gas leaves through small *holes, so you sink in softly. But only with your seat *belt on!
again| Same car, same wall, *bang! And the egg? Not even a *crack. ~.45
end| So always wear your belt, the airbag is only its helper. And what is it, really? ~.1
end2| Just a *pillow, that waits.
"""
HI = """
[excited] आओ, आज *एयरबैग|airbag बनाते हैं!
राजू अपनी खिलौना गाड़ी में एक *अंडा|egg रखता है। हल्का सा धक्का,|push सामने दीवार, और *फट|crack गया! अरे नहीं।
गाड़ी एकदम रुक|stops जाती है। पर अंडा *नहीं|not रुकता! वो आगे उड़ता है, और सख़्त *काँच|glass से टकराता है।
अब वो आगे एक *तकिया|pillow रखता है। वही धक्का,|push वही दीवार, और अंडा *सुरक्षित|safe है! वो धीरे से, आराम से रुकता है।
[curious] पर तकिये के पीछे बैठकर गाड़ी कौन चलाएगा? तो वो उसे *मोड़कर|folded स्टीयरिंग के अंदर छिपा देता है।
एक छोटा *सेंसर|sensor टक्कर को महसूस करता है, और एक *चिंगारी|spark पल भर में बहुत सारी *गैस|gas बना देती है।
[excited] पलक *झपकने|blink से पहले थैला भर जाता है!
फिर गैस छोटे *छेदों|holes से निकलती है, तो टक्कर नरम हो जाती है। पर तभी, जब सीट *बेल्ट|belt लगी हो!
[excited] वही गाड़ी, वही दीवार, *धड़ाम!|bang और अंडा? एक *दरार|crack भी नहीं।
तो बेल्ट हमेशा लगाओ, एयरबैग बस उसका मददगार है। और असल में ये है क्या?
बस एक *तकिया,|pillow जो इंतज़ार करता है!
"""
TE = """
రండి, ఈరోజు *ఎయిర్‌బ్యాగ్|airbag తయారు చేద్దాం!
రాజు తన బొమ్మ కారులో ఒక *గుడ్డు|egg పెట్టాడు. చిన్న తోపు,|push ఎదురుగా గోడ, *పగిలిపోయింది!|crack అయ్యో.
కారు ఒక్కసారిగా ఆగిపోతుంది.|stops కానీ గుడ్డు *ఆగదు!|not అది ముందుకి ఎగిరి, గట్టి *అద్దానికి|glass తగులుతుంది.
ఇప్పుడు ముందు ఒక *దిండు|pillow పెట్టాడు. అదే తోపు,|push అదే గోడ, గుడ్డు *క్షేమం!|safe అది నెమ్మదిగా, మెత్తగా ఆగుతుంది.
కానీ దిండు వెనక కూర్చుని కారు ఎవరు నడుపుతారు? అందుకే దాన్ని *మడిచి,|folded స్టీరింగ్ లోపల దాచాడు.
ఒక చిన్న *సెన్సార్|sensor గుద్దుకోవడాన్ని గుర్తిస్తుంది, ఒక *నిప్పురవ్వ|spark క్షణంలో బోలెడు *గ్యాస్|gas తయారు చేస్తుంది.
కనురెప్ప *వేసేలోపే|blink సంచి నిండిపోతుంది!
తర్వాత గ్యాస్ చిన్న *రంధ్రాల|holes నుంచి వెళ్ళిపోతుంది, అందుకే మెత్తగా ఆగుతారు. కానీ సీట్ *బెల్ట్|belt పెట్టుకుంటేనే!
అదే కారు, అదే గోడ, *ధడేల్!|bang మరి గుడ్డు? ఒక్క *పగులు|crack కూడా లేదు.
అందుకే బెల్ట్ ఎప్పుడూ పెట్టుకోండి, ఎయిర్‌బ్యాగ్ దానికి సహాయకుడే. అసలు ఇది ఏంటి?
కేవలం ఎదురుచూసే ఒక *దిండు!|pillow
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಏರ್‌ಬ್ಯಾಗ್|airbag ಮಾಡೋಣ!
ರಾಜು ತನ್ನ ಆಟಿಕೆ ಕಾರಿನಲ್ಲಿ ಒಂದು *ಮೊಟ್ಟೆ|egg ಇಡ್ತಾನೆ. ಸ್ವಲ್ಪ ತಳ್ಳಿದ,|push ಎದುರಿಗೆ ಗೋಡೆ, *ಒಡೆದುಹೋಯ್ತು!|crack ಅಯ್ಯೋ.
ಕಾರು ತಕ್ಷಣ ನಿಲ್ಲುತ್ತೆ.|stops ಆದರೆ ಮೊಟ್ಟೆ *ನಿಲ್ಲಲ್ಲ!|not ಅದು ಮುಂದೆ ಹಾರಿ, ಗಟ್ಟಿ *ಗಾಜಿಗೆ|glass ಬಡಿಯುತ್ತೆ.
ಈಗ ಮುಂದೆ ಒಂದು *ದಿಂಬು|pillow ಇಡ್ತಾನೆ. ಅದೇ ತಳ್ಳು,|push ಅದೇ ಗೋಡೆ, ಮೊಟ್ಟೆ *ಸುರಕ್ಷಿತ!|safe ಅದು ನಿಧಾನವಾಗಿ, ಮೃದುವಾಗಿ ನಿಲ್ಲುತ್ತೆ.
ಆದರೆ ದಿಂಬಿನ ಹಿಂದೆ ಕೂತು ಕಾರು ಓಡಿಸೋದು ಯಾರು? ಹಾಗಾಗಿ ಅದನ್ನು *ಮಡಚಿ,|folded ಸ್ಟೀರಿಂಗ್ ಒಳಗೆ ಬಚ್ಚಿಡ್ತಾನೆ.
ಒಂದು ಚಿಕ್ಕ *ಸೆನ್ಸರ್|sensor ಡಿಕ್ಕಿಯನ್ನು ಗುರುತಿಸುತ್ತೆ, ಒಂದು *ಕಿಡಿ|spark ಕ್ಷಣದಲ್ಲಿ ತುಂಬಾ *ಗ್ಯಾಸ್|gas ಮಾಡುತ್ತೆ.
ಕಣ್ಣು *ಮಿಟುಕಿಸುವ|blink ಮೊದಲೇ ಚೀಲ ತುಂಬುತ್ತೆ!
ಆಮೇಲೆ ಗ್ಯಾಸ್ ಚಿಕ್ಕ *ರಂಧ್ರಗಳಿಂದ|holes ಹೋಗುತ್ತೆ, ಹಾಗಾಗಿ ಮೃದುವಾಗಿ ನಿಲ್ತೀರಿ. ಆದರೆ ಸೀಟ್ *ಬೆಲ್ಟ್|belt ಹಾಕಿದ್ದರೆ ಮಾತ್ರ!
ಅದೇ ಕಾರು, ಅದೇ ಗೋಡೆ, *ಢಂ!|bang ಮೊಟ್ಟೆ? ಒಂದು *ಬಿರುಕೂ|crack ಇಲ್ಲ.
ಹಾಗಾಗಿ ಯಾವಾಗಲೂ ಬೆಲ್ಟ್ ಹಾಕಿ, ಏರ್‌ಬ್ಯಾಗ್ ಅದರ ಸಹಾಯಕ ಅಷ್ಟೇ. ನಿಜವಾಗಿ ಇದು ಏನು?
ಬರೀ ಕಾಯ್ತಾ ಇರೋ ಒಂದು *ದಿಂಬು!|pillow
"""
META = """
One egg, one wall, one airbag | Raju's egg breaks in the toy car, so he builds a pillow that waits inside the steering wheel. This is how an airbag saves you.
एक अंडा, एक दीवार, एक एयरबैग | राजू का अंडा गाड़ी में फूट जाता है, तो वो स्टीयरिंग में छिपा तकिया बनाता है। एयरबैग ऐसे ही जान बचाता है।
ఒక గుడ్డు, ఒక గోడ, ఒక ఎయిర్‌బ్యాగ్ | రాజు గుడ్డు బొమ్మ కారులో పగిలిపోయింది, అందుకే స్టీరింగ్‌లో దాగే దిండు చేశాడు. ఎయిర్‌బ్యాగ్ ఇలాగే కాపాడుతుంది.
ಒಂದು ಮೊಟ್ಟೆ, ಒಂದು ಗೋಡೆ, ಒಂದು ಏರ್‌ಬ್ಯಾಗ್ | ರಾಜುವಿನ ಮೊಟ್ಟೆ ಆಟಿಕೆ ಕಾರಿನಲ್ಲಿ ಒಡೆಯುತ್ತೆ, ಹಾಗಾಗಿ ಸ್ಟೀರಿಂಗ್‌ನಲ್ಲಿ ಅಡಗೋ ದಿಂಬು ಮಾಡ್ತಾನೆ. ಏರ್‌ಬ್ಯಾಗ್ ಹೀಗೇ ಕಾಪಾಡುತ್ತೆ.
#airbag #carsafety #physics #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "come.airbag:hiss*.6 egg.push:roll*.7 egg.crack:clank why.stops:thud why.glass:clank pillow.push:roll*.7 pillow.safe:thud*.7 sensor.spark:zap fill:hiss again.bang:thud*1.4 fill.blink:ding again.crack:ding"))


def scene(m, g):
    Y = -.2; Z = .08
    def egg(at, on=None, off=None): return m.thing(at, on=on, off=off).add(g.ball(.26, sq=(.85, .85, 1.15)), "#f7ecd2", (0, 0, .28)).add(g.ball(.034, sub=2), "#1d1a1c", (.20, -.10, .36)).add(g.ball(.034, sub=2), "#1d1a1c", (.20, .10, .36)).add(g.box(.02, .10, .02, 0), "#c0392b", (.215, 0, .24))
    def toy(at): q = m.thing(at); q.add(g.box(2.0, .95, .20, .05), "#d8452f", (0, 0, .34)).add(g.box(.10, .85, .60, .03), "#b53624", (-.75, 0, .70)).add(g.box(.55, .95, .22, .05), "#d8452f", (.80, 0, .52)).add(g.box(.05, .85, .62, .02), "#9fd8ea", (.58, 0, .92)).add(g.ringm(.20, .165, .04, "x", 28, at=(.40, 0, .74)), "#2f3136"); [q.add(g.cyl(.24, .14, "y", 28), "#2f3136", (x, y, .24)) for x in (-.62, .68) for y in (-.52, .52)]; [q.add(g.cyl(.12, .16, "y", 20), "#d3dade", (x, y, .24)) for x in (-.62, .68) for y in (-.52, .52)]; return q
    def wall(): q = m.thing((2.05, Y, Z)); [q.add(g.box(.42, .62, .24, .03), ("#b5583c", "#c46a4a", "#a84f36")[(i + j) % 3], (0, -.65 + .66 * j + .2 * (i % 2), .14 + .26 * i), smooth=False) for i in range(6) for j in range(3)]; return q
    def pil(at, on=None, k=1.0): return m.thing(at, on=on).add(g.ball(.40 * k, sq=(.62, 1.0, 1.0)), "#f4f4f0")
    def crash(ref, bag, hit):      # the car runs into the wall; hit = what the egg does
        c = toy((-1.15, Y, Z)).go(ref, (.82, Y, Z), 1.1, "IN"); e = egg((-1.5, Y, Z + .44)).go(ref, (.47, Y, Z + .44), 1.1, "IN"); wall(); return c, e
    cam = ((-.15, 0, 1.0), 10.4, 4, 5)
    m.cut("come", "road", ((0, 0, 1.0), 7.0, 8, 5)); toy((-.2, Y, Z)); egg((-.65, Y, Z + .44)); pil((.08, Y, .88), "come.airbag-.1").shake(.01); m.person("raju", (-1.55, .5, Z), -.5).cheer("come.airbag")
    m.cut("egg", "road", cam); p = "egg.push-.1"; c, e = crash(p, 0, 0); e.off("egg.crack-.1"); e.go("egg.crack-.25", (1.05, Y, Z + .5), .15, "LINE"); m.person("raju", (-2.5, .3, Z), 0).walk(p, (-1.2, .5, Z), 1.4).shrug("egg.no"); m.thing((1.28, Y - .05, Z + .92), on="egg.crack-.1").add(g.ball(.20, sq=(.35, 1.2, 1.1)), "#f7f3ea").add(g.ball(.12, (-.06, -.05, .02), (.7, 1, 1)), "#f5b52a"); m.burst("#f7ecd2", (1.25, Y - .2, 1.0), "egg.crack-.1", 34, 2.4, .8); m.cam("egg.no-.2", (.8, 0, .9), 6.0, 10, 5)
    m.cut("why", "road", ((.6, 0, .95), 6.4, 4, 5)); toy((-1.0, Y, Z)).go("why.stops-.7", (.82, Y, Z), .7, "IN"); egg((-1.35, Y, Z + .44)).go("why.stops-.7", (.47, Y, Z + .44), .7, "IN").go("why.flies-.2", (1.10, Y, Z + .52), 1.6, "LINE"); wall(); m.arrow("why.not", (.30, Y - .6, 1.0), (.8, 0, 0)); m.arrow("why.glass-.1", (1.95, Y - .7, 1.05), (-.55, 0, 0), "#ff5a3a")
    m.cut("pillow", "road", cam); p = "pillow.push-.1"; c, e = crash(p, 0, 0); e.go("pillow.safe-.3", (.66, Y, Z + .46), .5, "OUT").go("pillow.safe+.4", (.47, Y, Z + .44), .7); pil((-.79, Y, .86)).go(p, (1.18, Y, .86), 1.1, "IN").size("pillow.safe-.3", (.7, 1.05, 1.05), .4).size("pillow.safe+.4", 1, .6); m.person("raju", (-2.5, .3, Z), 0).walk(p, (-1.2, .5, Z), 1.4).cheer("pillow.safe"); m.cam("pillow.stops", (.8, 0, .9), 6.2, 10, 5)
    m.cut("fold", "bench", ((0, -7.5, 1.95), 4.8, 24, 6))
    def steer(on=None): q = m.thing((-.1, -7.4, 1.95), rot=(0, 0, .5), on=on); q.add(g.ringm(.62, .53, .09, "y", 56), "#2f3136"); [q.add(g.box(.40, .06, .10, .02), "#59626d", (.36 * math.cos(a), 0, .36 * math.sin(a)), rot=(0, -a, 0)) for a in (.0, math.pi, -math.pi / 2)]; q.add(g.cyl(.25, .16, "y", 40), "#33383f"); q.add(g.cyl(.06, .8, "y", 16, at=(0, .45, 0)), "#aab3ba", kind="metal"); q.add(g.box(.5, .3, .1, .01), "#c98a50", (0, .75, -.73), kind="wood"); return q

    steer(); f = m.thing((.05, -8.3, 2.6)).add(g.ball(.40, sq=(1, .6, .8)), "#f4f4f0").size("fold.folded-.5", (.45, .35, .45), .6).go("fold.inside-.4", (-.02, -7.62, 1.97), .6).off("fold.wheel"); m.thing((-.04, -7.56, 1.95), rot=(0, 0, .5), on="fold.wheel-.1").add(g.cyl(.24, .06, "y", 40), "#d8452f"); m.person("raju", (1.3, -6.6, 1.0), 3.7, stand=1.0).cheer("fold.folded")
    m.cut("sensor", "bench", ((-.1, -7.5, 1.85), 5.4, 6, 6)); s = m.thing((-.85, -7.6, 1.45)).add(g.box(.36, .30, .30, .03), "#3f7fa8", smooth=False).add(g.ball(.06, (0, -.17, .05), sub=2), "#59626d"); s.paint("sensor.sensor", g.mat("#ff3b2e", glow=1.3), 1); s.shake(.03, "sensor.feels", "sensor.crash+.4"); m.thing((0, 0, 0)).add(g.tube([g.Vector(p) for p in ((-.66, -7.6, 1.45), (-.4, -7.6, 1.40), (-.12, -7.6, 1.55), (.10, -7.6, 1.6))], .02, 8), "#d8452f"); c = m.thing((.35, -7.6, 1.6)).add(g.cyl(.30, .50, "z", 36, bev=.03), "#aab3ba", kind="metal").add(g.cyl(.10, .16, "z", 20, at=(0, 0, .32)), "#59626d", kind="metal").shake(.012, "sensor.spark"); m.flow("#ffe14a", [(-.66, -7.7, 1.45), (-.4, -7.7, 1.40), (-.12, -7.7, 1.55), (.12, -7.7, 1.6)], 9, "sensor.feels+.3", "sensor.gas", 1.0, .1, 2.4); m.burst("#ffb02a", (.35, -7.95, 1.62), "sensor.spark", 30, 1.8, .5, 0); m.flow("#e6fbff", [((.35, -7.7, 1.95), .05, 1.5), ((.35, -7.7, 2.3), .2, 1.5), ((.35, -7.7, 3.0), .6, 1.0)], 90, "sensor.gas-.4", None, 1.2)
    m.cut("fill", "bench", ((0, -7.5, 1.95), 4.9, 36, 5)); steer(); pil((-.02, -7.75, 1.95)).size("fill", (.2, .15, .2), 0).size("fill.full-.25", (1.9, 1.55, 1.75), .22); m.burst("#e6fbff", (0, -7.8, 1.95), "fill.full-.2", 40, 3.0, .6, 0)
    m.cut("holes", "bench", ((-.1, -7.5, 1.95), 5.4, 0, 5)); a = m.thing((.35, -7.4, 1.95)).add(g.ball(.62, sq=(.72, 1, 1)), "#f4f4f0").add(g.cyl(.05, .03, "y", 16, at=(.12, -.60, .10)), "#33383f").add(g.cyl(.05, .03, "y", 16, at=(.12, -.58, -.18)), "#33383f").size("holes.leaves", (.78, 1, 1), 1.6); m.thing((.86, -7.4, 1.95)).add(g.ringm(.5, .43, .08, "x", 48), "#2f3136").add(g.cyl(.2, .14, "x", 32), "#33383f"); e = egg((-1.05, -7.4, 1.62)).go("holes.leaves", (-.42, -7.4, 1.62), 1.6, "OUT"); [m.flow("#e6fbff", [((.47, -8.0, 1.95 + z), .03, 1.2), ((.60, -8.35, 1.98 + z * 2), .12, 1.0), ((.75, -8.7, 2.1 + 3 * z), .3, .7)], 22, "holes.leaves", None, 1.0) for z in (.10, -.18)]; b = m.thing((-1.05, -7.4, 1.62), on="holes.belt-.3").add(g.tube([g.Vector(p) for p in ((-.24, -.10, .52), (.10, -.24, .30), (.20, -.10, .10))], .035, 8), "#3f7fa8").go("holes.belt-.29", (-.42, -7.4, 1.62), 0)
    m.cut("again", "road", cam); p = "again.wall-.9"; c, e = crash(p, 0, 0); e.go("again.bang-.05", (.72, Y, Z + .46), .4, "OUT").go("again.egg", (.47, Y, Z + .44), .8); pil((1.10, Y, .88), "again.bang-.15"); m.person("raju", (-2.5, .3, Z), 0).walk(p, (-1.2, .5, Z), 1.4).cheer("again.even"); m.cam("again.egg", (.7, 0, .95), 5.4, 12, 5)
    m.cut("end", "road", ((0, 0, 1.1), 11.5, 10, 6)); m.jeep((-6, 0, 0)).go("end", (0, 0, 0), 3.0); 
    m.cut("end2", "bench", ((0, -7.5, 1.75), 4.4, 10, 6)); pil((0, -7.5, 1.55), "end2.pillow-.4", 1.3)
