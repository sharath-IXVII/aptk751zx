"""Rain: a farmer who waits, and the journey of one drop."""
from topic import *
EN = """
come| Come, let's build some *rain!
dry| Ravi's field is *dry, and every day he looks up. When will it *come?
sun| Far away, the *sun warms the sea. The water breaks into tiny bits, too small to *see, and they fly *up.
cold| High up it is *cold. So the bits come close, and hold on to little grains of *dust.
cloud| Now they are drops, but so small that the wind can *carry them. Millions together, that is a *cloud!
wind| The wind brings the cloud over the *land, to the mountains, and pushes it even *higher.
join| There, small drops bump and *join, and join again. Until they are too *heavy for the wind.
fall| And then? They *fall!
again| First drop, second drop, and the whole sky opens! Ravi *dances in his field. ~.45
end| That water runs to the river, and back to the *sea. And who drives all this? ~.1
end2| Only the *sun!
"""
HI = """
[excited] आओ, आज *बारिश|rain बनाते हैं!
रवि का खेत *सूखा|dry है, और वो रोज़ ऊपर देखता है। बारिश कब *आएगी?|come
बहुत दूर, *सूरज|sun समंदर को गरम करता है। पानी इतने छोटे टुकड़ों में टूटता है कि *दिखता|see भी नहीं, और वो *ऊपर|up उड़ जाते हैं।
[curious] ऊपर बहुत *ठंड|cold है। तो वो पास आते हैं, और *धूल|dust के नन्हे कणों को पकड़ लेते हैं।
अब वो बूँदें हैं, पर इतनी छोटी कि हवा उन्हें *उठा|carry सकती है। लाखों बूँदें साथ, यही तो *बादल|cloud है!
हवा बादल को *ज़मीन|land के ऊपर, पहाड़ों तक लाती है, और उसे और भी *ऊपर|higher धकेलती है।
वहाँ छोटी बूँदें टकराती हैं, *जुड़ती|join हैं, फिर जुड़ती हैं। जब तक वो हवा के लिए बहुत *भारी|heavy न हो जाएँ।
और फिर? वो *गिरती|fall हैं!
[excited] पहली बूँद, दूसरी बूँद, और पूरा आसमान बरस पड़ता है! रवि अपने खेत में *नाचता|dances है।
वो पानी नदी में जाता है, और वापस *समंदर|sea में। और ये सब चलाता कौन है?
बस *सूरज!|sun
"""
TE = """
రండి, ఈరోజు *వర్షం|rain తయారు చేద్దాం!
రవి పొలం *ఎండిపోయింది,|dry రోజూ పైకి చూస్తున్నాడు. వాన ఎప్పుడు *వస్తుంది?|come
చాలా దూరంలో, *సూర్యుడు|sun సముద్రాన్ని వేడి చేస్తాడు. నీరు కంటికి *కనిపించనంత|see చిన్న ముక్కలై, *పైకి|up ఎగిరిపోతుంది.
పైన చాలా *చలి.|cold అందుకే అవి దగ్గరికి వచ్చి, చిన్న *దుమ్ము|dust రేణువుల్ని పట్టుకుంటాయి.
ఇప్పుడు అవి చుక్కలు, కానీ గాలి *మోయగలిగేంత|carry చిన్నవి. లక్షల చుక్కలు కలిస్తే, అదే *మేఘం!|cloud
గాలి మేఘాన్ని *నేల|land మీదికి, కొండల దగ్గరికి తెచ్చి, ఇంకా *పైకి|higher తోస్తుంది.
అక్కడ చిన్న చుక్కలు ఢీకొని *కలుస్తాయి,|join మళ్ళీ కలుస్తాయి. గాలికి మోయలేనంత *బరువు|heavy అయ్యేదాకా.
అప్పుడు? *కింద పడతాయి!|fall
మొదటి చుక్క, రెండో చుక్క, ఆకాశమంతా కురిసింది! రవి పొలంలో *నాట్యం|dances చేస్తున్నాడు.
ఆ నీరు నదిలోకి, మళ్ళీ *సముద్రంలోకి|sea వెళ్తుంది. మరి ఇదంతా నడిపేది ఎవరు?
కేవలం *సూర్యుడు!|sun
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಮಳೆ|rain ಮಾಡೋಣ!
ರವಿಯ ಹೊಲ *ಒಣಗಿದೆ,|dry ದಿನಾ ಮೇಲೆ ನೋಡ್ತಾನೆ. ಮಳೆ ಯಾವಾಗ *ಬರುತ್ತೆ?|come
ತುಂಬಾ ದೂರದಲ್ಲಿ, *ಸೂರ್ಯ|sun ಸಮುದ್ರವನ್ನು ಬಿಸಿ ಮಾಡ್ತಾನೆ. ನೀರು ಕಣ್ಣಿಗೆ *ಕಾಣದಷ್ಟು|see ಚಿಕ್ಕ ಚೂರಾಗಿ, *ಮೇಲೆ|up ಹಾರುತ್ತೆ.
ಮೇಲೆ ತುಂಬಾ *ಚಳಿ.|cold ಹಾಗಾಗಿ ಅವು ಹತ್ತಿರ ಬಂದು, ಚಿಕ್ಕ *ಧೂಳಿನ|dust ಕಣಗಳನ್ನು ಹಿಡಿದುಕೊಳ್ತವೆ.
ಈಗ ಅವು ಹನಿಗಳು, ಆದರೆ ಗಾಳಿ *ಹೊರಬಲ್ಲಷ್ಟು|carry ಚಿಕ್ಕವು. ಲಕ್ಷಾಂತರ ಹನಿ ಸೇರಿದರೆ, ಅದೇ *ಮೋಡ!|cloud
ಗಾಳಿ ಮೋಡವನ್ನು *ಭೂಮಿ|land ಮೇಲೆ, ಬೆಟ್ಟಗಳ ಹತ್ತಿರ ತಂದು, ಇನ್ನೂ *ಎತ್ತರಕ್ಕೆ|higher ತಳ್ಳುತ್ತೆ.
ಅಲ್ಲಿ ಚಿಕ್ಕ ಹನಿಗಳು ಡಿಕ್ಕಿ ಹೊಡೆದು *ಸೇರ್ತವೆ,|join ಮತ್ತೆ ಸೇರ್ತವೆ. ಗಾಳಿಗೆ ಹೊರಲಾರದಷ್ಟು *ಭಾರ|heavy ಆಗೋವರೆಗೆ.
ಆಮೇಲೆ? *ಬೀಳ್ತವೆ!|fall
ಮೊದಲ ಹನಿ, ಎರಡನೇ ಹನಿ, ಇಡೀ ಆಕಾಶ ಸುರಿಯಿತು! ರವಿ ತನ್ನ ಹೊಲದಲ್ಲಿ *ಕುಣೀತಾನೆ.|dances
ಆ ನೀರು ನದಿಗೆ, ಮತ್ತೆ *ಸಮುದ್ರಕ್ಕೆ|sea ಹೋಗುತ್ತೆ. ಇದನ್ನೆಲ್ಲಾ ನಡೆಸೋದು ಯಾರು?
ಬರೀ *ಸೂರ್ಯ!|sun
"""
META = """
How rain is made | Ravi waits for rain in his dry field. Follow the water from the warm sea, up into a cloud, over the mountains, and down on his crops.
बारिश कैसे बनती है | रवि सूखे खेत में बारिश का इंतज़ार करता है। समंदर से बादल, बादल से पहाड़, और फिर खेत तक पानी का सफ़र देखो।
వర్షం ఎలా తయారవుతుంది | రవి ఎండిన పొలంలో వాన కోసం చూస్తున్నాడు. సముద్రం నుంచి మేఘం, మేఘం నుంచి కొండలు, చివరికి పొలం దాకా నీటి ప్రయాణం.
ಮಳೆ ಹೇಗೆ ಆಗುತ್ತೆ | ರವಿ ಒಣಗಿದ ಹೊಲದಲ್ಲಿ ಮಳೆಗೆ ಕಾಯ್ತಿದ್ದಾನೆ. ಸಮುದ್ರದಿಂದ ಮೋಡ, ಮೋಡದಿಂದ ಬೆಟ್ಟ, ಕೊನೆಗೆ ಹೊಲದವರೆಗೆ ನೀರಿನ ಪ್ರಯಾಣ ನೋಡಿ.
#rain #watercycle #nature #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "come.rain:rain*.6 sun.sea:water wind:wind join.join:splash*.3 again.drop#0:pop again.drop#1:pop again.whole:rain*1.3 again.dances:boom*.5 end.sea:water"))


def scene(m, g):
    Y = -7.5
    def field(wet=False):
        q = m.thing((0, Y, .10)); [q.add(g.rod((-4, -1.5 + .55 * i, 0), (4, -1.5 + .55 * i, 0), .16, 10), "#7a4d30" if wet else "#c98a5a", kind="ground") for i in range(6)]
        for i in range(6):
            for j in range(9): x = -3 + .72 * j + .3 * (i % 2); y = -1.5 + .55 * i; [q.add(g.rod((x, y, .12), (x + s * .13, y, .42 if wet else .26), .025, 6), "#4a9a45" if wet else "#b09a50") for s in (-1, 0, 1)] if (i + j) % 2 == 0 else None
        return q
    def sea(at=(0, Y, 0)): q = m.thing(at); q.add(g.box(7, 3.6, 1.25, .02), "#2f86b8", (0, .2, .62), smooth=False); w = q.sub((0, 0, 0)).bob("x", .25, .25); [w.add(g.rod((-4, -1.5 + .5 * j, 1.24), (4, -1.5 + .5 * j, 1.24), .07, 8), "#7fc8e4" if j % 2 else "#4fa3cc") for j in range(7)]; return q
    def sky(): m.sky()
    m.cut("come", "yard", ((0, Y, 1.9), 8.0, 4, 5)); field(); m.prop("cloud", (.1, Y, 3.0), k=1.0, c="#8a96a6").bob("x", .08, .3); m.rain("come.some", None, 0, Y); m.person("raju", (-1.1, Y - .3, .25), -.5, size=1.2).cheer("come.rain")
    m.cut("dry", "yard", ((0, Y, 1.6), 7.8, 4, 4)); field(); m.prop("sun", (1.1, Y + 3, 4.0), r=.5); q = m.person("farmer", (-.4, Y - .3, .25), -.4, size=1.35).shrug("dry.when"); m.cam("dry.come", (0, Y, 2.3), 8.2, 4, -2)
    m.cut("sun", "yard", ((0, Y, 2.3), 7.6, 0, 7)); sky(); sea(); m.prop("sun", (1.0, Y + 1.2, 4.0), r=.5); m.flow("#ffb52e", [((.7, Y, 3.6), .12, 1), ((.2, Y - .3, 1.35), .4, 1)], 26, "sun.sun", "sun.tiny", 1.0); m.flow("#e8f8ff", [((0, Y - .5, 1.35), 1.5, .8), ((0, Y - .4, 2.6), 1.4, 1), ((-.2, Y - .3, 4.6), 1.1, 1.1)], 90, "sun.breaks", None, 1.0)
    def far(): sky()
    R = g.random.Random(5); P = [(R.uniform(-1.0, 1.0), R.uniform(-.75, .75)) for _ in range(26)]; D = [(-.55, .35), (.45, .45), (-.1, -.35), (.65, -.4), (-.7, -.45)]
    m.cut("cold", "yard", ((0, Y, 2.3), 5.6, 0, 3)); far(); [m.thing((x, Y - .1, 2.3 + z)).add(g.ball(.10, sub=2), "#a5764a", smooth=False).sway("y", .5, .3) for x, z in D]
    for i, (x, z) in enumerate(P): d = D[i % 5]; a = i * 2.4; m.thing((x * 1.2, Y - .3, 2.3 + z * 1.4)).add(g.ball(.05, sub=2), "#eafaff").go("cold.close", (d[0] + .13 * math.cos(a), Y - .1 - .1 * (i % 3), 2.3 + d[1] + .13 * math.sin(a)), 1.4)
    m.cut("cloud", "yard", ((0, Y, 2.3), 5.6, 0, 3)); far(); [m.thing((x * 1.1, Y - .1, 2.3 + z * 1.3)).add(g.ball(.12, sub=2), "#59b8ec").bob("z", .05, .5 + .1 * (i % 5)).go("cloud.millions", (x * .5, Y, 2.35 + z * .4), 1.0).off("cloud.that") for i, (x, z) in enumerate(P)]; m.prop("cloud", (0, Y, 2.3), k=1.15, on="cloud.that-.2").bob("z", .05, .4); m.flow("#ffffff", [((-1.6, Y - .4, 1.5), .4, 1), ((-.4, Y - .4, 1.7), .4, 1), ((0, Y - .4, 2.2), .5, 1)], 24, "cloud.wind", "cloud.millions", .8)
    m.cut("wind", "yard", ((0, Y, 2.6), 8.6, 0, 4)); sky(); [m.thing((x, Y + 1.0, 0)).add(g.cyl(1.5 * h / 3, h, "z", 9, r2=.05, at=(0, 0, h / 2)), "#6f8f6a", smooth=False).add(g.cyl(.40, h * .22, "z", 9, r2=.03, at=(0, 0, h * .90)), "#f4f4f0", smooth=False) for x, h in ((1.3, 3.0), (2.2, 2.4), (.5, 1.9))]; m.prop("cloud", (-1.7, Y, 2.5), k=.8).go("wind.over", (-.3, Y, 2.7), 1.8).go("wind.higher-.5", (.8, Y, 4.0), 1.2); m.flow("#ffffff", [((-2.2, Y - .3, 1.6), .4, 1), ((-.4, Y - .3, 1.9), .4, 1), ((.9, Y - .3, 3.8), .5, 1)], 40, "wind", None, .9)
    m.cut("join", "yard", ((0, Y, 2.3), 5.2, 0, 3)); m.sky("#7d8ba0")
    for x in (-.55, .55):
        for i in range(6): a = i * 1.047; r = "join.join" if i % 2 else "join.join#1"; m.thing((x + .42 * math.cos(a), Y - .1, 2.45 + .55 * math.sin(a)), off=r + "+.25").add(g.ball(.10, sub=3), "#59b8ec").go(r, (x, Y - .1, 2.45), .3, "IN")
        b = m.thing((x, Y, 2.45)).add(g.ball(.10, sub=3), "#59b8ec"); b.size("join.join+.2", 1.7, .3).size("join.join#1+.2", 2.6, .3).go("join.heavy-.1", (x, Y, .2), 1.4, "IN")
    m.cut("fall", "yard", ((0, Y, 2.0), 8.0, 0, 3)); m.sky("#7d8ba0"); m.prop("cloud", (0, Y, 3.7), k=1.3, c="#77839a"); m.rain("fall.fall-.2", None, 0, Y)
    m.cut("again", "yard", ((0, Y, 1.8), 8.0, 4, 5)); field(True); m.prop("cloud", (.2, Y, 3.7), k=1.2, c="#77839a").bob("x", .08, .3); m.rain("again.whole-.1", None, 0, Y); m.person("farmer", (-.2, Y - .3, .25), -.7, size=1.35).cheer("again.whole", "again.dances", "again.dances+1").bob("z", .12, 2, "again.dances-.2").sway("z", .5, 1, "again.dances-.2"); [m.burst("#59c8ff", (x, Y - .6, 1.9), r, 14, 1.2, .5) for x, r in ((-.2, "again.drop"), (.1, "again.drop#1"))]
    m.cut("end", "yard", ((0, Y, 2.0), 8.2, 0, 14)); field(True); m.thing((0, Y - .4, .32)).add(g.box(8, .8, .10, .02), "#3f9fd8", smooth=False); m.flow("#bfeaff", [((-2.4, Y - .7, .42), .2, 1), ((2.4, Y - .7, .42), .2, 1)], 40, "end", None, 1.0); m.prop("sun", (.9, Y + 3, 4.6), r=.5)
    m.cut("end2", "yard", ((0, Y, 2.6), 6.4, 0, 0)); m.prop("sun", (0, Y + .5, 2.6), r=.75).spin("y", .05)
