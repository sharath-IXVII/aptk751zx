"""The heart: a race, and a machine that never stops."""
from topic import *
EN = """
come| Come, let's build a *heart!
race| Raju runs a race. Suddenly he stops, and his chest goes *boom, boom. What is *knocking in there?
need| His legs need *air, the good part of it. The *blood carries it to them, like a *delivery boy.
bag| But who pushes the blood? So let's take a soft *bag. Press it, and the blood jumps *out.
back| Let go, and it comes *back! That is no use.
valve| So we add small *doors, that open only one *way. Now it can only go *forward!
two| But the blood needs new air. So we build *two pumps, side by side. One sends it to the *lungs, for air. The other, to the whole *body.
beat| And the knocking? It is the *doors, closing!
again| When Raju runs, it beats *faster. When he sleeps, it goes *slow. But it never *stops! ~.45
end| A hundred thousand times, every single day. And what is it? ~.1
end2| Just two bags, and four little *doors.
"""
HI = """
[excited] आओ, आज *दिल|heart बनाते हैं!
राजू दौड़ लगा रहा है। अचानक वो रुकता है, और सीने में होती है *धक|boom धक। अंदर कौन *खटखटा|knocking रहा है?
उसके पैरों को *हवा|air चाहिए, हवा का अच्छा वाला हिस्सा। *ख़ून|blood उसे पहुँचाता है, बिल्कुल *डिलीवरी|delivery बॉय की तरह।
[curious] पर ख़ून को धक्का कौन देता है? चलो, एक नरम *थैली|bag लेते हैं। दबाओ, तो ख़ून *बाहर|out निकलता है।
छोड़ो, तो वो *वापस|back आ जाता है! इसका क्या फ़ायदा।
तो हम छोटे छोटे *दरवाज़े|doors लगाते हैं, जो एक ही *तरफ़|way खुलते हैं। अब ख़ून सिर्फ़ *आगे|forward जा सकता है!
पर ख़ून को ताज़ी हवा भी चाहिए। तो हम साथ साथ *दो|two पंप बनाते हैं। एक उसे हवा के लिए *फेफड़ों|lungs में भेजता है। दूसरा, पूरे *शरीर|body में।
और वो खटखट? वो इन *दरवाज़ों|doors के बंद होने की आवाज़ है!
राजू दौड़ता है, तो ये *तेज़|faster धड़कता है। सोता है, तो *धीरे।|slow पर ये कभी *रुकता|stops नहीं!
एक लाख बार, हर एक दिन। और ये है क्या?
बस दो थैलियाँ, और चार छोटे *दरवाज़े!|doors
"""
TE = """
రండి, ఈరోజు *గుండె|heart తయారు చేద్దాం!
రాజు పరుగు పందెంలో ఉన్నాడు. ఒక్కసారిగా ఆగాడు, గుండెలో *దడ|boom దడ. లోపల ఎవరు *తడుతున్నారు?|knocking
తన కాళ్ళకి *గాలి|air కావాలి, గాలిలోని మంచి భాగం. *రక్తం|blood దాన్ని మోసుకెళ్తుంది, అచ్చం *డెలివరీ|delivery బాయ్ లాగా.
కానీ రక్తాన్ని ఎవరు తోస్తారు? ఒక మెత్తటి *సంచి|bag తీసుకుందాం. నొక్కితే, రక్తం *బయటికి|out దూకుతుంది.
వదిలితే, మళ్ళీ *వెనక్కి|back వస్తుంది! ఏం లాభం.
అందుకే చిన్న చిన్న *తలుపులు|doors పెడదాం, అవి ఒకే *వైపు|way తెరుచుకుంటాయి. ఇప్పుడు రక్తం *ముందుకే|forward వెళ్తుంది!
కానీ రక్తానికి తాజా గాలి కావాలి. అందుకే పక్కపక్కనే *రెండు|two పంపులు. ఒకటి గాలి కోసం *ఊపిరితిత్తులకి|lungs పంపుతుంది. ఇంకొకటి, మొత్తం *శరీరానికి.|body
మరి ఆ చప్పుడు? అది ఈ *తలుపులు|doors మూసుకునే శబ్దం!
రాజు పరిగెడితే *వేగంగా|faster కొట్టుకుంటుంది. నిద్రపోతే *నెమ్మదిగా.|slow కానీ ఎప్పుడూ *ఆగదు!|stops
రోజుకి లక్ష సార్లు, ప్రతి రోజూ. అసలు ఇది ఏంటి?
కేవలం రెండు సంచులు, నాలుగు చిన్న *తలుపులు!|doors
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಹೃದಯ|heart ಮಾಡೋಣ!
ರಾಜು ಓಟದ ಸ್ಪರ್ಧೆಯಲ್ಲಿ ಓಡ್ತಿದ್ದಾನೆ. ತಕ್ಷಣ ನಿಂತ, ಎದೆಯಲ್ಲಿ *ಢವ|boom ಢವ. ಒಳಗೆ ಯಾರು *ಬಡೀತಿದ್ದಾರೆ?|knocking
ಅವನ ಕಾಲುಗಳಿಗೆ *ಗಾಳಿ|air ಬೇಕು, ಗಾಳಿಯ ಒಳ್ಳೆ ಭಾಗ. *ರಕ್ತ|blood ಅದನ್ನು ತಲುಪಿಸುತ್ತೆ, ಥೇಟ್ *ಡೆಲಿವರಿ|delivery ಬಾಯ್ ತರ.
ಆದರೆ ರಕ್ತವನ್ನು ತಳ್ಳೋದು ಯಾರು? ಒಂದು ಮೃದುವಾದ *ಚೀಲ|bag ತಗೊಳ್ಳೋಣ. ಒತ್ತಿದರೆ, ರಕ್ತ *ಹೊರಗೆ|out ಹಾರುತ್ತೆ.
ಬಿಟ್ಟರೆ, ಅದು *ವಾಪಸ್|back ಬರುತ್ತೆ! ಏನು ಪ್ರಯೋಜನ.
ಹಾಗಾಗಿ ಚಿಕ್ಕ ಚಿಕ್ಕ *ಬಾಗಿಲು|doors ಹಾಕೋಣ, ಅವು ಒಂದೇ *ಕಡೆ|way ತೆರೆಯುತ್ತವೆ. ಈಗ ರಕ್ತ *ಮುಂದೆ|forward ಮಾತ್ರ ಹೋಗುತ್ತೆ!
ಆದರೆ ರಕ್ತಕ್ಕೆ ಹೊಸ ಗಾಳಿ ಬೇಕು. ಹಾಗಾಗಿ ಪಕ್ಕ ಪಕ್ಕ *ಎರಡು|two ಪಂಪ್. ಒಂದು ಗಾಳಿಗಾಗಿ *ಶ್ವಾಸಕೋಶಕ್ಕೆ|lungs ಕಳಿಸುತ್ತೆ. ಇನ್ನೊಂದು, ಇಡೀ *ದೇಹಕ್ಕೆ.|body
ಆ ಬಡಿತ? ಅದು ಈ *ಬಾಗಿಲುಗಳು|doors ಮುಚ್ಚೋ ಶಬ್ದ!
ರಾಜು ಓಡಿದರೆ *ಜೋರಾಗಿ|faster ಬಡಿಯುತ್ತೆ. ಮಲಗಿದರೆ *ನಿಧಾನ.|slow ಆದರೆ ಎಂದೂ *ನಿಲ್ಲಲ್ಲ!|stops
ದಿನಕ್ಕೆ ಒಂದು ಲಕ್ಷ ಸಲ, ಪ್ರತಿ ದಿನ. ಇದು ನಿಜವಾಗಿ ಏನು?
ಬರೀ ಎರಡು ಚೀಲ, ಮತ್ತು ನಾಲ್ಕು ಚಿಕ್ಕ *ಬಾಗಿಲು!|doors
"""
META = """
What is knocking in your chest? | Raju stops running and hears boom, boom. Two soft pumps and four little doors move your blood, a hundred thousand times a day.
सीने में कौन खटखटा रहा है? | राजू दौड़कर रुकता है और सुनता है धक धक। दो नरम पंप और चार छोटे दरवाज़े, दिन में एक लाख बार ख़ून को चलाते हैं।
గుండెలో ఎవరు తడుతున్నారు? | రాజు పరిగెత్తి ఆగితే దడ దడ. రెండు మెత్తటి పంపులు, నాలుగు చిన్న తలుపులు, రోజుకి లక్ష సార్లు రక్తాన్ని నడిపిస్తాయి.
ಎದೆಯಲ್ಲಿ ಯಾರು ಬಡೀತಿದ್ದಾರೆ? | ರಾಜು ಓಡಿ ನಿಂತಾಗ ಢವ ಢವ. ಎರಡು ಮೃದು ಪಂಪ್, ನಾಲ್ಕು ಚಿಕ್ಕ ಬಾಗಿಲು, ದಿನಕ್ಕೆ ಲಕ್ಷ ಸಲ ರಕ್ತವನ್ನು ಓಡಿಸುತ್ತವೆ.
#heart #humanbody #biology #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "race.boom:beat*1.3 race.knocking:beat bag.jumps:splash*.5 back.back:splash*.5 valve.forward:beat two.two:beat beat:beat*1.3 beat.doors:beat*1.3 again.faster:beat again.slow:beat*.7 end2:beat"))


def scene(m, g):
    Y = -7.5; Z = .08; RED, BLU = "#ff4a3c", "#5a8cff"
    def bag(at, k=1.0, c="#c8323c"): q = m.thing(at); q.add(g.ball(.55 * k, sq=(1, .8, 1.05)), c); return q
    def beat(q, r0="", hz=1.1): return q.live.append(("beat", 0, (.10, hz), None, None, len(m.cuts) - 1)) or q
    def tubes(z=1.9, c="#e0685e"): return m.thing((0, Y, z)).add(g.lathe([(.17, -1.5), (.21, -1.5), (.21, -.35), (.17, -.35), (.17, -1.5)], "x", 28), c).add(g.lathe([(.17, .35), (.21, .35), (.21, 1.5), (.17, 1.5), (.17, .35)], "x", 28), c)
    m.cut("come", "bench", ((0, Y, 1.85), 5.4, 6, 5)); beat(m.prop("heart", (.15, Y, 1.75), k=1.15)); m.person("raju", (-1.15, -6.6, .95), -.6, stand=.95).cheer("come.heart")
    m.cut("race", "road", ((-.4, 0, 1.0), 9.0, 4, 5)); m.person("raju", (-3.4, -.3, Z), 0, size=1.35).walk("race", (.0, -.3, Z), 2.6); [m.person(k, (-3.0 + d, y, Z), 0, size=1.2).walk("race", (4.4 + d, y, Z), 3.8) for k, y, d in (("girl", .5, 0), ("boy", 1.1, -.7))]; m.cam("race.stops", (0, -.3, 1.05), 5.6, 4, 5); h = beat(m.prop("heart", (.06, -1.1, .72), k=.42, on="race.chest-.3"), hz=1.9)
    m.cut("need", "road", ((0, 0, 1.0), 6.8, 4, 5)); m.person("raju", (-.1, 0, Z), -.3, size=1.6); beat(m.prop("heart", (0, -.8, .95), k=.38)); m.flow(RED, [((0, -.9, .9), .03, 1), ((-.05, -.9, .5), .12, 1), ((-.05, -.9, .15), .28, 1)], 34, "need.blood-.2", None, 1.2); m.cloud("#59c8ff", (.75, -.9, 1.55), (.35, .1, .25), 24, "need.air-.3", "need.blood+.6", 1.1, .08)
    m.cut("bag", "bench", ((0, Y, 1.9), 5.0, 0, 5)); tubes(); b = bag((0, Y, 1.9)); b.size("bag.press-.1", (1.0, .7, .55), .4); [m.flow(RED, [((s * .4, Y - .35, 1.9), .10, 1.3), ((s * 1.5, Y - .35, 1.9), .10, 1.3)], 26, "bag.press", None, 1.3) for s in (-1, 1)]; [m.arrow("bag.press-.2", (0, Y - .5, 1.9 + s * .95), (0, 0, -s * .42)) for s in (-1, 1)]
    m.cut("back", "bench", ((0, Y, 1.9), 5.0, 0, 5)); tubes(); bag((0, Y, 1.9)).size("back", (1.0, .7, .55), 0).size("back.go", 1.05, .5); [m.flow(RED, [((s * 1.5, Y - .35, 1.9), .10, 1.3), ((s * .3, Y - .35, 1.9), .10, 1.3)], 26, "back.go", None, 1.3) for s in (-1, 1)]
    def pump(x=0, z=1.9, k=1.0, on=None, c="#c8323c", dots=RED, ref=None, hz=.8):
        """A pump cut open: two pairs of doors that swing with the beat."""
        q = m.thing((x, Y, z), on=on); q.zoom = (k,) * 3; b = q.sub((0, 0, 0)); b.add(g.lathe([(.17, -.62), (.45, -.42), (.60, 0), (.45, .42), (.17, .62), (.24, .66), (.54, .46), (.70, 0), (.54, -.46), (.24, -.66), (.17, -.62)], "x", 36, a0=0, a1=math.pi), c); q.add(g.lathe([(.17, -1.5), (.24, -1.5), (.24, -.6), (.17, -.6), (.17, -1.5)], "x", 28, a0=0, a1=math.pi), "#e0685e").add(g.lathe([(.17, .6), (.24, .6), (.24, 1.5), (.17, 1.5), (.17, .6)], "x", 28, a0=0, a1=math.pi), "#e0685e"); beat(b, hz=hz)
        for xx, ph in ((-.62, 0), (.62, .5)):
            for s in (-1, 1): d = q.sub((xx, -.02, s * .17)); d.add(g.box(.21, .10, .035, .01), "#f3d9a0", (.09, 0, -s * .02)); d.live.append(("door", 1, (s * 1.0, hz, ph), ref, None, len(m.cuts) - 1)); d.rot0 = g.Vector((0, s * 1.05, 0))
        return q
    m.cut("valve", "bench", ((0, Y, 1.9), 4.9, 0, 5)); pump(ref="valve.doors", hz=.9); m.flow(RED, [((-1.4, Y - .2, 1.9), .10, 1), ((-.62, Y - .2, 1.9), .08, 1), ((0, Y - .2, 1.9), .34, .7), ((.62, Y - .2, 1.9), .08, 1), ((1.4, Y - .2, 1.9), .10, 1)], 60, "valve.open-.2", None, 1.3); m.arrow("valve.forward-.3", (-.45, Y - .6, 2.85), (.9, 0, 0), "#59d06a")
    m.cut("two", "bench", ((0, Y, 2.05), 6.4, 0, 4)); pump(0, 2.60, .62, c="#4f6fb5"); pump(0, 1.62, .62, on="two.two-.3"); m.flow(BLU, [((-.9, Y - .2, 2.60), .06, 1), ((0, Y - .2, 2.60), .18, .7), ((.95, Y - .2, 2.60), .06, 1), ((1.3, Y - .2, 2.95), .06, 1)], 44, "two.one-.2", None, 1.1); m.flow(RED, [((-.9, Y - .2, 1.62), .06, 1), ((0, Y - .2, 1.62), .18, .7), ((.95, Y - .2, 1.62), .06, 1), ((1.3, Y - .2, 1.30), .06, 1)], 44, "two.other-.2", None, 1.1); lu = m.thing((1.05, Y - .1, 3.25), on="two.lungs-.4"); [lu.add(g.ball(.24, (s * .20, 0, 0), (.72, .6, 1.25)), "#ef9a9a") for s in (-1, 1)]; lu.add(g.rod((0, 0, .1), (0, 0, .45), .04, 10), "#f3d9a0"); lu.live.append(("beat", 0, (.07, .4), None, None, len(m.cuts) - 1)); m.person("raju", (-.95, Y - .3, 1.18), -.5, on="two.body-.4", size=.62)
    m.cut("beat", "bench", ((0, Y, 1.9), 3.6, 0, 5)); pump(ref="beat", hz=1.1); m.arrow("beat.doors-.2", (.62, Y - .5, 2.75), (0, 0, -.4)); m.arrow("beat.doors-.2", (-.62, Y - .5, 2.75), (0, 0, -.4))
    m.cut("again", "road", ((0, 0, 1.0), 8.0, 4, 5)); m.person("raju", (-1.6, .1, Z), 0, size=1.4, off="again.sleeps-.3").walk("again", (.6, .1, Z), 3.2); h = m.prop("heart", (0, -1.2, 2.3), k=.55); h.live.append(("beat", 0, (.14, 2.6), None, "again.sleeps", len(m.cuts) - 1)); h.live.append(("beat", 0, (.09, .8), "again.sleeps", None, len(m.cuts) - 1)); m.prop("bed", (.1, .3, Z), on="again.sleeps-.3"); q = m.person("raju", (.55, .3, Z + .84), 0, size=1.0, on="again.sleeps-.3"); q.rot0 = g.Vector((0, -math.pi / 2, 0)); m.thing((.35, .3, Z + .80), on="again.sleeps-.3").add(g.ball(.36, sq=(1.5, 1.3, .9)), "#7fb3c8")
    m.cut("end", "bench", ((0, Y, 1.85), 4.8, 10, 5)); beat(m.prop("heart", (0, Y, 1.75), k=1.2), hz=1.2)
    m.cut("end2", "bench", ((0, Y, 2.0), 5.4, 0, 4)); pump(0, 2.50, .66, c="#4f6fb5"); pump(0, 1.58, .66)
