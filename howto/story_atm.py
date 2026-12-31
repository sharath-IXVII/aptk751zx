"""The cash machine: money at midnight, and never one note too many."""
from topic import *
EN = """
come| Come, let's build a cash *machine!
night| Midnight. Ravi's son is sick, he needs *medicine. The shop is open, but the bank is *closed!
card| So he puts his *card into a machine in the wall, and types his secret *number.
ask| The machine asks the bank, far away: is it really *him? Is there enough *money? Yes, and yes!
box| Behind the wall stands a heavy steel *safe. Inside, boxes full of *notes, tightly pressed.
roll| A rubber *wheel turns, and pulls out one note. Only *one! But notes love to stick *together.
light| So every note runs past a little *light. Two notes let less light *through. Then both go into the *reject box!
count| One, two, *three, four. All correct, and the door *opens.
again| Ravi runs to the shop, and his son sleeps *well. ~.45
end| Never tell your secret number, to *anyone! And what counts so exactly? ~.1
end2| A rubber *wheel, and a little light.
"""
HI = """
[excited] आओ, आज पैसे देने वाली *मशीन|machine बनाते हैं!
आधी रात। रवि का बेटा बीमार है, उसे *दवाई|medicine चाहिए। दुकान खुली है, पर बैंक *बंद|closed है!
तो वो दीवार में लगी मशीन में *कार्ड|card डालता है, और अपना गुप्त *नंबर|number दबाता है।
[curious] मशीन दूर बैठे बैंक से पूछती है: क्या ये सच में *वही|him है? क्या इतने *पैसे|money हैं? हाँ, और हाँ!
दीवार के पीछे एक भारी लोहे की *तिजोरी|safe है। अंदर *नोटों|notes से भरे डिब्बे, कसकर दबे हुए।
रबर का एक *पहिया|wheel घूमता है, और एक नोट खींचता है। बस *एक!|one पर नोटों को *चिपकना|together बहुत पसंद है।
तो हर नोट एक छोटी सी *रोशनी|light के सामने से गुज़रता है। दो नोट हों, तो कम रोशनी *पार|through जाती है। फिर दोनों *रद्दी|reject के डिब्बे में!
एक, दो, *तीन,|three चार। सब सही, और दरवाज़ा *खुलता|opens है।
रवि दुकान की तरफ़ दौड़ता है, और उसका बेटा *चैन|well से सोता है।
अपना गुप्त नंबर कभी *किसी|anyone को मत बताना! और इतना सही गिनता कौन है?
रबर का एक *पहिया,|wheel और एक छोटी सी रोशनी!
"""
TE = """
రండి, ఈరోజు డబ్బులిచ్చే *మెషిన్|machine తయారు చేద్దాం!
అర్ధరాత్రి. రవి కొడుక్కి ఒంట్లో బాలేదు, *మందులు|medicine కావాలి. షాపు తెరిచే ఉంది, కానీ బ్యాంకు *మూసేశారు!|closed
అందుకే గోడలోని మెషిన్‌లో *కార్డు|card పెట్టి, తన రహస్య *నంబర్|number నొక్కాడు.
మెషిన్ దూరంగా ఉన్న బ్యాంకుని అడుగుతుంది: ఇది నిజంగా *ఇతనేనా?|him సరిపడా *డబ్బు|money ఉందా? ఉంది, అన్నీ సరే!
గోడ వెనక బరువైన ఉక్కు *బీరువా|safe ఉంది. లోపల *నోట్లతో|notes నిండిన పెట్టెలు, గట్టిగా నొక్కి ఉంటాయి.
ఒక రబ్బరు *చక్రం|wheel తిరిగి, ఒక నోటుని లాగుతుంది. *ఒక్కటే!|one కానీ నోట్లకి *అతుక్కోవడం|together ఇష్టం.
అందుకే ప్రతి నోటు ఒక చిన్న *లైటు|light ముందు నుంచి వెళ్తుంది. రెండు నోట్లుంటే వెలుగు తక్కువ *దాటుతుంది.|through అప్పుడు రెండూ *తిరస్కరణ|reject పెట్టెలోకి!
ఒకటి, రెండు, *మూడు,|three నాలుగు. అన్నీ సరిగ్గా ఉన్నాయి, తలుపు *తెరుచుకుంది.|opens
రవి షాపుకి పరిగెత్తాడు, కొడుకు *హాయిగా|well నిద్రపోయాడు.
మీ రహస్య నంబర్ *ఎవరికీ|anyone చెప్పకండి! మరి ఇంత కచ్చితంగా లెక్కపెట్టేది ఏంటి?
ఒక రబ్బరు *చక్రం,|wheel ఒక చిన్న లైటు!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ದುಡ್ಡು ಕೊಡೋ *ಮೆಷಿನ್|machine ಮಾಡೋಣ!
ಮಧ್ಯರಾತ್ರಿ. ರವಿ ಮಗನಿಗೆ ಹುಷಾರಿಲ್ಲ, *ಔಷಧಿ|medicine ಬೇಕು. ಅಂಗಡಿ ತೆರೆದಿದೆ, ಆದರೆ ಬ್ಯಾಂಕ್ *ಮುಚ್ಚಿದೆ!|closed
ಹಾಗಾಗಿ ಗೋಡೆಯಲ್ಲಿರೋ ಮೆಷಿನ್‌ಗೆ *ಕಾರ್ಡ್|card ಹಾಕಿ, ತನ್ನ ಗುಟ್ಟಿನ *ನಂಬರ್|number ಒತ್ತುತ್ತಾನೆ.
ಮೆಷಿನ್ ದೂರದ ಬ್ಯಾಂಕ್ ಅನ್ನು ಕೇಳುತ್ತೆ: ಇದು ನಿಜವಾಗಿ *ಇವನೇನಾ?|him ಸಾಕಷ್ಟು *ದುಡ್ಡು|money ಇದೆಯಾ? ಇದೆ, ಎಲ್ಲಾ ಸರಿ!
ಗೋಡೆ ಹಿಂದೆ ಭಾರವಾದ ಉಕ್ಕಿನ *ತಿಜೋರಿ|safe ಇದೆ. ಒಳಗೆ *ನೋಟುಗಳು|notes ತುಂಬಿದ ಪೆಟ್ಟಿಗೆಗಳು, ಬಿಗಿಯಾಗಿ ಒತ್ತಿವೆ.
ಒಂದು ರಬ್ಬರ್ *ಚಕ್ರ|wheel ತಿರುಗಿ, ಒಂದು ನೋಟನ್ನು ಎಳೆಯುತ್ತೆ. *ಒಂದೇ!|one ಆದರೆ ನೋಟುಗಳಿಗೆ *ಅಂಟಿಕೊಳ್ಳೋದು|together ಇಷ್ಟ.
ಹಾಗಾಗಿ ಪ್ರತಿ ನೋಟು ಒಂದು ಚಿಕ್ಕ *ಲೈಟ್|light ಮುಂದೆ ಹಾದುಹೋಗುತ್ತೆ. ಎರಡು ನೋಟಿದ್ದರೆ ಬೆಳಕು ಕಡಿಮೆ *ದಾಟುತ್ತೆ.|through ಆಗ ಎರಡೂ *ತಿರಸ್ಕಾರದ|reject ಪೆಟ್ಟಿಗೆಗೆ!
ಒಂದು, ಎರಡು, *ಮೂರು,|three ನಾಲ್ಕು. ಎಲ್ಲಾ ಸರಿ, ಬಾಗಿಲು *ತೆರೆಯುತ್ತೆ.|opens
ರವಿ ಅಂಗಡಿಗೆ ಓಡ್ತಾನೆ, ಮಗ *ಆರಾಮಾಗಿ|well ಮಲಗ್ತಾನೆ.
ನಿಮ್ಮ ಗುಟ್ಟಿನ ನಂಬರ್ *ಯಾರಿಗೂ|anyone ಹೇಳಬೇಡಿ! ಇಷ್ಟು ಸರಿಯಾಗಿ ಎಣಿಸೋದು ಯಾರು?
ಒಂದು ರಬ್ಬರ್ *ಚಕ್ರ,|wheel ಮತ್ತು ಒಂದು ಚಿಕ್ಕ ಲೈಟ್!
"""
META = """
Money at midnight: inside a cash machine | Ravi needs medicine at midnight. Look behind the wall: a rubber wheel pulls one note at a time, and a little light checks every one.
आधी रात को पैसे: एटीएम के अंदर | रवि को आधी रात दवाई चाहिए। दीवार के पीछे देखो: रबर का पहिया एक एक नोट खींचता है, और एक रोशनी हर नोट जाँचती है।
అర్ధరాత్రి డబ్బు: ఏటీఎం లోపల | రవికి అర్ధరాత్రి మందులు కావాలి. గోడ వెనక చూడండి: రబ్బరు చక్రం ఒక్కో నోటు లాగుతుంది, చిన్న లైటు ప్రతి నోటుని చూస్తుంది.
ಮಧ್ಯರಾತ್ರಿ ದುಡ್ಡು: ಎಟಿಎಂ ಒಳಗೆ | ರವಿಗೆ ಮಧ್ಯರಾತ್ರಿ ಔಷಧಿ ಬೇಕು. ಗೋಡೆ ಹಿಂದೆ ನೋಡಿ: ರಬ್ಬರ್ ಚಕ್ರ ಒಂದೊಂದೇ ನೋಟು ಎಳೆಯುತ್ತೆ, ಚಿಕ್ಕ ಲೈಟ್ ಪ್ರತಿ ನೋಟನ್ನೂ ನೋಡುತ್ತೆ.
#atm #money #technology #engineering
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "card.types>card.number:beep ask.yes:ding ask.yes#1:ding roll.wheel>roll.only:motor light.reject:clank count.one:click*2 count.two:click*2 count.three:click*2 count.four:click*2 count.opens:squeal*.4 again.sleeps:ding"))


def scene(m, g):
    Y = -7.5; Z = .08; E = lambda c, k=1.1: g.mat(c, glow=k)
    def machine(at, on=None):
        q = m.thing(at, on=on); q.add(g.box(1.3, .6, 2.3, .05), "#3f7fa8", (0, 0, 1.15)).add(g.box(.95, .04, .62, .02), "#23262b", (0, -.30, 1.72), smooth=False).add(g.box(.86, .03, .52, 0), E("#7fd2ff"), (0, -.32, 1.72), smooth=False).add(g.box(1.1, .32, .10, .03), "#59626d", (0, -.36, 1.22)).add(g.box(.42, .03, .06, 0), E("#59d06a"), (.32, -.31, 1.36), smooth=False).add(g.box(.8, .05, .16, .02), "#23262b", (0, -.30, .86), smooth=False); [q.add(g.box(.07, .07, .03, .01), "#f3ead6", (-.38 + .11 * (i % 3), -.42 + .085 * (i // 3), 1.285), smooth=False) for i in range(9)]; return q
    def note(at, rot=(0, 0, 0), on=None, off=None): return m.thing(at, rot, on=on, off=off).add(g.box(.62, .30, .012, 0), "#59a86a", smooth=False).add(g.cyl(.08, .016, "z", 24), "#cfe8c8").add(g.box(.10, .24, .015, 0), "#cfe8c8", (.23, 0, 0), smooth=False)
    m.cut("come", "bench", ((0, Y, 2.1), 6.4, 8, 5)); machine((.15, Y + .1, 1.18)).zoom = (.8,) * 3; m.person("raju", (-1.25, -6.6, .95), -.6, stand=.95).cheer("come.machine")
    m.cut("night", "road", ((0, 0, 1.4), 9.4, 4, 5)); m.night(); h = m.prop("house", (-.95, 1.0, Z)); m.thing((1.15, 1.0, Z)).add(g.box(1.6, 1.0, 1.9, .02), "#8f979d", (0, 0, .95), smooth=False).add(g.box(1.8, 1.2, .16, .02), "#d3dade", (0, 0, 1.98), smooth=False).add(g.box(.6, .05, 1.1, .01), "#33383f", (0, -.52, .55), smooth=False).add(g.box(.8, .05, .22, .01), E("#ff5a3a", .9), (0, -.54, 1.45), smooth=False); [m.thing((1.15, .45, Z)).add(g.cyl(.045, 1.3, "z", 12, at=(x, 0, .65)), "#d3dade") for x in (-.5, -.17, .17, .5)]; m.person("man", (-1.9, -.4, Z), 0, size=1.3).walk("night.needs", (.55, -.4, Z), 2.6).shrug("night.closed")
    m.cut("card", "road", ((.1, 0, 1.4), 8.2, 6, 5)); m.night(); machine((.65, .6, Z)); m.person("man", (-.35, -.1, Z), .2, size=1.35).arms("card.card-.3", None, -.25).cheer("card.number+.1"); m.thing((.3, -.5, 1.45), on="card.card-.3").add(g.box(.30, .02, .19, .01), E("#f0b429", .9), smooth=False).go("card.into-.1", (.97, .25, 1.45), .6).off("card.wall")
    m.cut("ask", "bench", ((0, Y, 2.05), 6.2, 0, 4)); machine((-.78, Y, 1.18)).zoom = (.55,) * 3; k = m.thing((.78, Y, 1.18)); k.add(g.box(1.0, .6, .12, .01), "#d3dade", (0, 0, .06), smooth=False).add(g.box(1.1, .7, .10, .01), "#d3dade", (0, 0, .92), smooth=False); [k.add(g.cyl(.06, .75, "z", 16, at=(x, -.22, .5)), "#f3ead6") for x in (-.38, -.13, .13, .38)]; b = g.bmesh.new(); vs = [b.verts.new(v) for v in ((-.6, -.36, .97), (.6, -.36, .97), (0, -.36, 1.30), (-.6, .36, .97), (.6, .36, .97), (0, .36, 1.30))]; [b.faces.new([vs[i] for i in f]) for f in ((0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (2, 1, 4, 5), (1, 0, 3, 4))]; k.add(b, "#d8602f", smooth=False); m.flow("#ffe14a", [((-.75, Y - .3, 2.5), .02, 1), ((0, Y - .3, 3.05), .04, 1), ((.75, Y - .3, 2.55), .02, 1)], 16, "ask.asks-.3", "ask.yes", 1.2); m.flow("#59d06a", [((.75, Y - .3, 2.55), .02, 1), ((0, Y - .3, 3.05), .04, 1), ((-.75, Y - .3, 2.5), .02, 1)], 22, "ask.yes", None, 1.4, speed=2)
    m.cut("box", "bench", ((0, Y, 2.0), 5.4, 14, 5)); s = m.thing((0, Y + .1, 1.18)); s.add(g.box(1.8, .9, .10, .01), "#59626d", (0, 0, .05), smooth=False).add(g.box(1.8, .9, .10, .01), "#59626d", (0, 0, 1.65), smooth=False).add(g.box(1.8, .06, 1.6, 0), "#454d55", (0, .42, .85), smooth=False); [s.add(g.box(.10, .9, 1.6, .01), "#59626d", (x, 0, .85), smooth=False) for x in (-.88, .88)]; s.add(g.box(1.65, .8, .04, 0), "#8f979d", (0, 0, .85), smooth=False); d = m.thing((-.90, Y - .42, 2.03)).add(g.box(1.78, .10, 1.7, .02), "#8f979d", (.89, 0, 0), smooth=False).add(g.ringm(.26, .20, .08, "y", 32, at=(.89, -.10, 0)), "#e2b24a", kind="metal").add(g.cyl(.05, .16, "y", 16, at=(.89, -.08, 0)), "#e2b24a"); [d.add(g.rod((.89, -.10, 0), (.89 + .23 * math.cos(a), -.10, .23 * math.sin(a)), .02, 8), "#e2b24a") for a in (.5, 2.6, 4.7)]; d.turn("box.inside-.3", (0, 0, -2.0), .8)
    for i in range(4): bx = m.thing((-.42 + .84 * (i % 2), Y - .05, 1.30 + .80 * (i // 2))); bx.add(g.box(.70, .60, .06, 0), "#33383f", (0, 0, 0), smooth=False); [bx.add(g.box(.60, .44, .05, .004), "#59a86a" if j % 2 else "#8fcf9a", (0, -.02, .055 + .055 * j), smooth=False) for j in range(9)]
    def feeder(turn=None):
        st = m.thing((-.70, Y, 1.30)); st.add(g.box(.80, .5, .06, 0), "#33383f", (0, 0, 0), smooth=False); [st.add(g.box(.62, .32, .035, .003), "#59a86a" if j % 2 else "#8fcf9a", (0, 0, .05 + .038 * j), smooth=False) for j in range(9)]; w = m.thing((-.55, Y, 1.93)); w.add(g.cyl(.22, .30, "y", 36), "#33383f").add(g.cyl(.10, .32, "y", 24), "#e2b24a", kind="metal"); [w.add(g.box(.03, .31, .05, 0), "#59626d", (.215 * math.cos(a), 0, .215 * math.sin(a)), rot=(0, -a, 0)) for a in [i * .6283 for i in range(10)]]; m.thing((.45, Y, 1.62)).add(g.box(1.35, .5, .05, 0), "#59626d", smooth=False); return w
    m.cut("roll", "bench", ((.05, Y, 1.75), 5.0, 14, 26)); feeder().spin("y", .7, "roll.wheel", "roll.only"); note((-.70, Y, 1.70)).go("roll.pulls-.2", (.35, Y, 1.67), .9); note((-.70, Y, 1.70), on="roll.but").go("roll.love-.1", (.70, Y - .02, 1.67), .9); note((-.70, Y, 1.70), on="roll.but").go("roll.love-.1", (.58, Y + .03, 1.695), .9); m.arrow("roll.together-.2", (.66, Y - .4, 2.25), (0, 0, -.38), "#ff5a3a")
    m.cut("light", "bench", ((.15, Y, 1.7), 5.4, 12, 24)); feeder(); L = m.thing((.55, Y, 2.35)).add(g.box(.26, .3, .24, .03), "#33383f").add(g.ball(.09, (0, 0, -.13)), E("#ffe89a", 1.3)); m.thing((.55, Y, 1.30)).add(g.box(.26, .3, .16, .02), "#3f7fa8", smooth=False); m.flow("#ffe89a", [((.55, Y - .2, 2.2), .02, 1), ((.55, Y - .2, 1.40), .06, 1)], 22, "light.light-.3", "light.two", 1.3); m.flow("#ffe89a", [((.55, Y - .2, 2.2), .02, 1), ((.55, Y - .2, 1.74), .06, 1)], 12, "light.two", None, 1.3); note((-.7, Y, 1.67)).go("light.note", (.55, Y, 1.67), .5, "LINE").go("light.note+.5", (2.0, Y, 1.67), .6, "LINE").off("light.two"); [note((-.7, Y, 1.67 + .03 * i), on="light.two-.1").go("light.two", (.55 + .08 * i, Y, 1.67 + .03 * i), .5).go("light.both", (1.02 + .06 * i, Y - .1, 1.67 + .03 * i), .3).go("light.reject-.2", (1.02 + .04 * i, Y - .35, 1.02 + .03 * i), .4, "IN").turn("light.reject-.2", (0, .4 * i + .2, .3), .4) for i in range(2)]; m.thing((1.02, Y - .35, .84), on="light.both-.3").add(g.box(.75, .5, .30, .01), "#d8452f", (0, 0, .05), smooth=False)
    m.cut("count", "bench", ((0, Y, 1.75), 4.9, 10, 20)); t = m.thing((0, Y, 1.22)); t.add(g.box(1.4, .9, .08, .02), "#59626d", smooth=False).add(g.box(1.4, .06, .8, .01), "#3f7fa8", (0, .42, .4), smooth=False); sh = m.thing((0, Y - .42, 1.62)); [sh.add(g.box(.04, .04, .75, 0), "#8fd0e8", (-.68 + .17 * i, 0, 0), smooth=False) for i in range(9)]; sh.add(g.box(1.42, .06, .06, .01), "#59626d", (0, 0, .38), smooth=False).go("count.opens-.2", (0, Y - .42, 2.55), .6)
    for i, r in enumerate(("one", "two", "three", "four")): note((-.42 + .28 * i, Y, 2.9), (0, 0, .12 * (i - 1.5)), on=f"count.{r}-.2").go(f"count.{r}-.2", (-.33 + .22 * i, Y - .02 * i, 1.30 + .03 * i), .35, "IN")
    m.cut("again", "road", ((0, 0, 1.2), 8.6, 4, 5)); m.night(); q = m.person("man", (-2.4, -.2, Z), 0, size=1.35).walk("again", (1.4, -.2, Z), 1.8); m.cut("again.son-.3", "room", ((.1, Y, 1.4), 7.0, 4, 6), dark=True); F = .34; m.prop("bed", (.1, Y + .3, F)); b = m.person("boy", (.45, Y + .3, F + .84), 0, size=1.0); b.rot0 = g.Vector((0, -math.pi / 2, 0)); m.thing((.35, Y + .3, F + .80)).add(g.ball(.36, sq=(1.5, 1.3, .9)), "#7fb3c8"); m.person("man", (1.35, Y - .2, F), -2.6, size=1.3).cheer("again.well")
    m.cut("end", "road", ((0, 0, 1.4), 7.6, 6, 5)); m.night(); machine((.55, .6, Z)); m.person("man", (-.65, -.3, Z), -.5, size=1.4).shrug("end.never", "end.anyone")
    m.cut("end2", "bench", ((.05, Y, 1.75), 5.0, 14, 26)); feeder().spin("y", .5); m.thing((.55, Y, 2.35)).add(g.box(.26, .3, .24, .03), "#33383f").add(g.ball(.09, (0, 0, -.13)), E("#ffe89a", 1.3)); m.flow("#ffe89a", [((.55, Y - .2, 2.2), .02, 1), ((.55, Y - .2, 1.70), .06, 1)], 18, "end2", None, 1.3)
