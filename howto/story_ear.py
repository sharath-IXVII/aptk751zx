"""The ear: a whisper through the wall, and the smallest bones."""
from topic import *
EN = """
come| Come, let's build an *ear!
drum| Little Meena hits a *drum. In the next room, grandma *jumps! How did it get there?
air| The drum skin shakes, and pushes the *air. The air pushes the next air, and so a *wave runs through the room.
cup| So first we need a *funnel, to catch it. That is the part you can *see!
skin| Inside, a thin *skin shakes, just like the *drum did.
bones| Behind it, three tiny *bones pass the push on, and make it *stronger. They are the smallest in your *body!
snail| Then comes a tube, rolled up like a *snail, and full of *water.
hairs| In it stand thousands of tiny *hairs. High sounds bend the *first ones, deep sounds the *last ones. And each one tells your brain!
loud| But very loud *noise breaks them. And they *never grow again!
again| So Meena puts a cloth on her drum. Now grandma *dances! ~.45
end| So your ears do not really hear. And what do they do? ~.1
end2| They feel the air *shaking.
"""
HI = """
[excited] आओ, आज *कान|ear बनाते हैं!
नन्ही मीना *ढोल|drum बजाती है। दूसरे कमरे में दादी *उछल|jumps पड़ती हैं! आवाज़ वहाँ पहुँची कैसे?
ढोल की चमड़ी हिलती है, और *हवा|air को धक्का देती है। वो हवा अगली हवा को, और इस तरह एक *लहर|wave कमरे में दौड़ती है।
तो पहले उसे पकड़ने के लिए एक *कीप|funnel चाहिए। यही वो हिस्सा है जो तुम्हें *दिखता|see है!
अंदर एक पतली *झिल्ली|skin हिलती है, बिल्कुल *ढोल|drum की तरह।
[curious] उसके पीछे तीन नन्ही *हड्डियाँ|bones धक्का आगे देती हैं, और उसे *तेज़|stronger करती हैं। ये तुम्हारे *शरीर|body की सबसे छोटी हड्डियाँ हैं!
फिर आती है एक नली, *घोंघे|snail जैसी लिपटी हुई, और *पानी|water से भरी।
उसमें हज़ारों नन्हे *बाल|hairs खड़े हैं। पतली आवाज़ *पहले|first वालों को झुकाती है, मोटी आवाज़ *आख़िरी|last वालों को। और हर बाल दिमाग़ को बताता है!
पर बहुत तेज़ *शोर|noise उन्हें तोड़ देता है। और वो *कभी|never दोबारा नहीं उगते!
[excited] तो मीना ढोल पर कपड़ा रख देती है। अब दादी *नाचती|dances हैं!
तो तुम्हारे कान असल में सुनते नहीं। फिर क्या करते हैं?
वो हवा का *काँपना|shaking महसूस करते हैं!
"""
TE = """
రండి, ఈరోజు *చెవి|ear తయారు చేద్దాం!
చిన్నారి మీనా *డప్పు|drum కొట్టింది. పక్క గదిలో అమ్మమ్మ *ఉలిక్కిపడింది!|jumps శబ్దం అక్కడికి ఎలా వెళ్ళింది?
డప్పు చర్మం ఊగి, *గాలిని|air తోస్తుంది. ఆ గాలి పక్క గాలిని తోస్తుంది, అలా ఒక *అల|wave గదంతా పరిగెడుతుంది.
అందుకే ముందు దాన్ని పట్టుకోవడానికి ఒక *గరాటు|funnel కావాలి. మీకు *కనిపించే|see భాగం అదే!
లోపల ఒక పలచని *పొర|skin ఊగుతుంది, అచ్చం *డప్పు|drum లాగా.
దాని వెనక మూడు చిన్న *ఎముకలు|bones ఆ తోపుని ముందుకి పంపి, *బలంగా|stronger చేస్తాయి. మీ *శరీరంలో|body అతి చిన్న ఎముకలు ఇవే!
తర్వాత *నత్త|snail లాగా చుట్టుకున్న గొట్టం, నిండా *నీరు.|water
దానిలో వేల చిన్న *వెంట్రుకలు.|hairs సన్నని శబ్దం *ముందు|first వాటిని వంచుతుంది, లావు శబ్దం *చివరి|last వాటిని. ఒక్కోటీ మెదడుకి చెబుతుంది!
కానీ చాలా పెద్ద *శబ్దం|noise వాటిని విరిచేస్తుంది. అవి మళ్ళీ *ఎప్పటికీ|never పెరగవు!
అందుకే మీనా డప్పు మీద గుడ్డ వేసింది. ఇప్పుడు అమ్మమ్మ *నాట్యం|dances చేస్తోంది!
అంటే మీ చెవులు నిజంగా వినవు. మరి ఏం చేస్తాయి?
గాలి *వణకడాన్ని|shaking గుర్తిస్తాయి!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಕಿವಿ|ear ಮಾಡೋಣ!
ಪುಟ್ಟ ಮೀನಾ *ಡೋಲು|drum ಬಾರಿಸ್ತಾಳೆ. ಪಕ್ಕದ ಕೋಣೆಯಲ್ಲಿ ಅಜ್ಜಿ *ಬೆಚ್ಚಿಬಿದ್ದರು!|jumps ಶಬ್ದ ಅಲ್ಲಿಗೆ ಹೇಗೆ ಹೋಯ್ತು?
ಡೋಲಿನ ಚರ್ಮ ಅಲುಗಾಡಿ, *ಗಾಳಿಯನ್ನು|air ತಳ್ಳುತ್ತೆ. ಆ ಗಾಳಿ ಪಕ್ಕದ ಗಾಳಿಯನ್ನು, ಹೀಗೆ ಒಂದು *ಅಲೆ|wave ಕೋಣೆಯಲ್ಲಿ ಓಡುತ್ತೆ.
ಹಾಗಾಗಿ ಮೊದಲು ಅದನ್ನು ಹಿಡಿಯೋಕೆ ಒಂದು *ಆಲಿಕೆ|funnel ಬೇಕು. ನಿಮಗೆ *ಕಾಣೋ|see ಭಾಗ ಅದೇ!
ಒಳಗೆ ಒಂದು ತೆಳು *ಪೊರೆ|skin ಅಲುಗಾಡುತ್ತೆ, ಥೇಟ್ *ಡೋಲಿನ|drum ತರ.
ಅದರ ಹಿಂದೆ ಮೂರು ಪುಟ್ಟ *ಮೂಳೆಗಳು|bones ತಳ್ಳನ್ನು ಮುಂದೆ ಕಳಿಸಿ, *ಬಲವಾಗಿ|stronger ಮಾಡ್ತವೆ. ನಿಮ್ಮ *ದೇಹದ|body ಅತಿ ಚಿಕ್ಕ ಮೂಳೆಗಳು ಇವೇ!
ಆಮೇಲೆ *ಬಸವನಹುಳು|snail ತರ ಸುತ್ತಿದ ಕೊಳವೆ, ತುಂಬಾ *ನೀರು.|water
ಅದರಲ್ಲಿ ಸಾವಿರಾರು ಚಿಕ್ಕ *ಕೂದಲು.|hairs ತೆಳು ಶಬ್ದ *ಮೊದಲ|first ಕೂದಲನ್ನು ಬಾಗಿಸುತ್ತೆ, ದಪ್ಪ ಶಬ್ದ *ಕೊನೆಯದನ್ನು.|last ಒಂದೊಂದೂ ಮೆದುಳಿಗೆ ಹೇಳುತ್ತೆ!
ಆದರೆ ತುಂಬಾ ಜೋರು *ಶಬ್ದ|noise ಅವನ್ನು ಮುರಿಯುತ್ತೆ. ಅವು *ಎಂದೂ|never ಮತ್ತೆ ಬೆಳೆಯಲ್ಲ!
ಹಾಗಾಗಿ ಮೀನಾ ಡೋಲಿನ ಮೇಲೆ ಬಟ್ಟೆ ಹಾಕ್ತಾಳೆ. ಈಗ ಅಜ್ಜಿ *ಕುಣೀತಾರೆ!|dances
ಅಂದರೆ ನಿಮ್ಮ ಕಿವಿ ನಿಜವಾಗಿ ಕೇಳಲ್ಲ. ಹಾಗಾದರೆ ಏನು ಮಾಡುತ್ತೆ?
ಗಾಳಿಯ *ನಡುಕವನ್ನು|shaking ಗುರುತಿಸುತ್ತೆ!
"""
META = """
Your ears do not hear, they feel | Meena hits a drum and grandma jumps in the next room. Follow the sound through a funnel, a skin, three tiny bones and a snail full of water.
तुम्हारे कान सुनते नहीं, महसूस करते हैं | मीना ढोल बजाती है और दूसरे कमरे में दादी उछल पड़ती हैं। आवाज़ का सफ़र देखो: कीप, झिल्ली, तीन नन्ही हड्डियाँ, और पानी भरा घोंघा।
మీ చెవులు వినవు, గుర్తిస్తాయి | మీనా డప్పు కొడితే పక్క గదిలో అమ్మమ్మ ఉలిక్కిపడింది. శబ్దం ప్రయాణం చూడండి: గరాటు, పొర, మూడు చిన్న ఎముకలు, నీటితో నిండిన నత్త.
ನಿಮ್ಮ ಕಿವಿ ಕೇಳಲ್ಲ, ಗುರುತಿಸುತ್ತೆ | ಮೀನಾ ಡೋಲು ಬಾರಿಸಿದರೆ ಪಕ್ಕದ ಕೋಣೆಯಲ್ಲಿ ಅಜ್ಜಿ ಬೆಚ್ಚಿಬೀಳ್ತಾರೆ. ಶಬ್ದದ ಪ್ರಯಾಣ ನೋಡಿ: ಆಲಿಕೆ, ಪೊರೆ, ಮೂರು ಮೂಳೆ, ನೀರು ತುಂಬಿದ ಬಸವನಹುಳು.
#ear #sound #humanbody #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "drum.drum:boom drum.jumps:boom air.shakes:boom*.7 skin.shakes:boom*.5 skin.drum:boom*.5 loud.noise:horn*1.2 again.dances:boom*.5 again.cloth:thud*.6 end2.shaking:boom*.6"))


def scene(m, g):
    Y = -7.5; F = .34; E = lambda c, k=1.1: g.mat(c, glow=k); ZC = 2.0
    def drum(at, k=1.0, hit=()):
        q = m.thing(at); q.add(g.lathe([(0, 0), (.24, 0), (.36, .25), (.36, .38), (.30, .62), (0, .62)], "z", 36), "#b5532f", kind="wood").add(g.ringm(.33, .27, .06, "z", 36, at=(0, 0, .61)), "#f0b429"); s = q.sub((0, 0, .63)); s.add(g.cyl(.28, .02, "z", 36), "#f3ead6"); q.zoom = (k,) * 3; [s.shake(.03, h, f"{h}+.5") for h in hit]; return q
    def waves(ref, x0, x1, z, dur=1.2, n=4, c="#59c8ff", y=Y - .3):
        for i in range(n): t = f"{ref}+{.18 * i:.2f}"; q = m.thing((x0, y, z), on=t, off=f"{t}+{dur}"); q.add(g.tube([g.Vector((.40 * math.cos(a) - .40, 0, .40 * math.sin(a))) for a in [-.9 + 1.8 * j / 14 for j in range(15)]], .028, 8), E(c, 1.2)); q.go(t, (x1, y, z), dur, "LINE").size(t, 1.8, dur)
    m.cut("come", "bench", ((0, Y, 1.95), 5.6, 4, 4))
    def outer(at, k=1.0, on=None):
        q = m.thing(at, on=on); q.add(g.ball(.62, sq=(.72, .30, 1.05)), "#b07850"); pts = [(.10, -.62), (.42, -.30), (.50, .20), (.32, .62), (-.05, .72), (-.36, .50), (-.36, .12)]; q.add(g.tube([g.Vector((x, -.10, z)) for x, z in pts], .10, 12), "#c08a60").add(g.tube([g.Vector((x, -.16, z)) for x, z in ((.22, -.30), (.27, .10), (.10, .38), (-.12, .28))], .06, 10), "#a06a44").add(g.ball(.15, (-.06, -.12, -.05)), "#3a2a22").add(g.ball(.16, (.02, -.06, -.62)), "#c08a60"); q.zoom = (k,) * 3; return q
    outer((.25, Y, ZC), 1.0); m.person("girl", (-1.15, -6.6, .95), -.6, stand=.95).cheer("come.ear")
    def rooms(): m.thing((.05, Y + .6, F)).add(g.box(.16, 3.6, 4.2, 0), "#c9b480", (0, .2, 2.1), smooth=False)
    m.cut("drum", "room", ((0, Y, 1.6), 8.4, 0, 6), window=False); rooms(); drum((-.75, Y - .35, F), 1.0, ("drum.drum", "drum.jumps")); m.person("girl", (-1.45, Y, F), -.2, size=1.1).arms("drum.meena", "drum.how", .2).cheer("drum.hits"); q = m.person("grandma", (1.05, Y, F), -2.4, size=1.25).go("drum.jumps-.1", (1.05, Y, F + .45), .18, "OUT").go("drum.jumps+.1", (1.05, Y, F), .25, "IN").cheer("drum.jumps-.1").shrug("drum.how"); waves("drum.drum", -.5, 1.0, 1.35); waves("drum.jumps-.5", -.5, 1.0, 1.35, n=2)
    m.cut("air", "bench", ((0, Y, 1.9), 5.4, 0, 4)); m.sky("#1d2748", Y + .8); d = drum((-1.05, Y, 1.55), 1.0, ("air.shakes",)); d.rot0 = g.Vector((0, 1.571, 0))
    for i in range(14):
        for j in range(5): x = -.30 + .125 * i; p = m.thing((x, Y, 1.30 + .13 * j + .02 * (i % 2))).add(g.ball(.036, sub=2), E("#59c8ff", 1.1)); p.live.append(("wave", 0, (.055, 1.1, i * .17), "air.pushes", None, len(m.cuts) - 1))
    cam = ((0, Y, 2.0), 5.4, 0, 3)
    def inside(k=0, w=None):       # the way of the sound from left to right: funnel, tube, skin, bones, snail
        s = lambda i: None if k == 0 or i < k else w if i == k else "end.what+9"
        T = m.thing((-.85, Y, ZC)); T.add(g.lathe([(.70, -.42), (.36, -.12), (.17, .10), (.17, .85), (.22, .85), (.22, .14), (.41, -.10), (.75, -.42), (.70, -.42)], "x", 40, a0=0, a1=math.pi), "#c08a60")
        return T
    def skin(shake=None): q = m.thing((-.02, Y, ZC)); q.add(g.cyl(.24, .03, "x", 32), "#f3b9a8"); q.live.append(("bob", 0, (.035, 5), shake, None, len(m.cuts) - 1)); return q
    def bones(on=None, mv=None):
        for i, (x, pts, r) in enumerate(((.12, ((0, 0, -.05), (.05, 0, .30), (.18, 0, .36)), .05), (.32, ((0, 0, .36), (.06, 0, .10), (.02, 0, -.08)), .045), (.40, ((0, 0, -.08), (.10, 0, 0), (.20, 0, 0)), .04))): q = m.thing((x, Y, ZC), on=on and f"{on}+{.18 * i:.2f}"); q.add(g.tube([g.Vector(p) for p in pts], r, 10), "#f3ead6"); q.add(g.ball(r * 1.7, pts[0], sub=2), "#f3ead6").add(g.ball(r * 1.7, pts[-1], sub=2), "#f3ead6"); q.live.append(("bob", 0, (.03 + .012 * i, 5), mv, None, len(m.cuts) - 1))
    def snail(at, k=1.0, on=None): q = m.thing(at, on=on); q.add(g.tube([g.Vector(((.58 - .5 * a / 15.7) * math.cos(a + 2.7), 0, (.58 - .5 * a / 15.7) * math.sin(a + 2.7))) for a in [15.7 * i / 70 for i in range(71)]], .115, 12), "#7fb3d8"); q.zoom = (k,) * 3; return q
    m.cut("cup", "bench", cam); inside(); waves("cup.catch", -1.9, -.9, ZC, .7); waves("cup.see", -1.9, -.9, ZC, .7); m.arrow("cup.see-.2", (-.95, Y - .8, 3.05), (0, 0, -.40))
    m.cut("skin", "bench", cam); inside(); skin("skin.shakes-.2"); waves("skin.thin", -1.9, -.15, ZC, .8); waves("skin.drum-.3", -1.9, -.15, ZC, .8)
    m.cut("bones", "bench", ((.2, Y, 2.0), 3.9, 0, 3)); inside(); skin(); bones("bones.bones-.4", "bones.pass"); [m.arrow(r, (x, Y - .4, ZC + .75), (0, 0, -.28), off="bones.stronger") for r, x in (("bones.bones", .20), ("bones.bones+.2", .42), ("bones.bones+.4", .64))]
    m.cut("snail", "bench", ((.25, Y, 2.0), 5.0, 0, 3)); inside(); skin(); bones(mv="snail"); snail((1.02, Y, ZC), .75, on="snail.snail-.3"); m.flow("#bfeaff", [((1.02 + .75 * (.58 - .5 * a / 15.7) * math.cos(a + 2.7), Y - .16, ZC + .75 * (.58 - .5 * a / 15.7) * math.sin(a + 2.7)), .02, 1) for a in [15.7 * i / 50 for i in range(51)]], 50, "snail.water-.2", None, .8, speed=.6)
    def hairs(line, first=None, last=None, broken=None):
        m.sky("#17405a", Y + .8); m.thing((0, Y, 1.42)).add(g.box(2.6, .5, .16, .04), "#ef9a9a")
        for i in range(17):
            q = m.thing((-1.04 + .13 * i, Y - .1, 1.50)); q.add(g.rod((0, 0, 0), (0, 0, .62), .026, 8), "#f3d9a0").add(g.ball(.042, (0, 0, .62), sub=2), "#f3d9a0")
            for ref, lo, hi, c, off in ((first, 0, 4, "#59d06a", last), (last, 12, 16, "#ffb02a", None)):
                if ref and lo <= i <= hi: q.live.append(("sway", 1, (.42, 3), ref, off, len(m.cuts) - 1)); q.paint(ref, E(c, 1.2)); off and q.paint(off, "#f3d9a0")
            if not first and not broken: q.live.append(("sway", 1, (.22, 1.2), None, None, len(m.cuts) - 1))
            if broken and i % 3 != 1: q.turn(broken, (0, 1.75 if i % 2 else 1.5, 0), .4); q.paint(broken + "+.3", "#6b5a50")
    m.cut("hairs", "bench", ((0, Y, 1.95), 5.2, 0, 4)); hairs("hairs", "hairs.high", "hairs.deep"); m.flow("#59d06a", [((-1.4 + .1 * i, Y - .3, 2.55 + .10 * math.sin(i * 2.6)), .01, 1) for i in range(9)], 26, "hairs.high", "hairs.deep", .9); m.flow("#ffb02a", [((-1.4 + .1 * i, Y - .3, 2.55 + .22 * math.sin(i * .55)), .01, 1) for i in range(29)], 50, "hairs.deep", None, .9)
    m.cut("loud", "bench", ((0, Y, 1.95), 5.2, 0, 4)); hairs("loud", broken="loud.breaks-.2"); m.flow("#ff4a3c", [((-1.5 + .1 * i, Y - .3, 2.45 + .5 * math.sin(i * 1.3)), .01, 1) for i in range(31)], 90, "loud.very", "loud.never", 1.3, speed=2)
    m.cut("again", "room", ((0, Y, 1.6), 8.4, 0, 6), window=False); rooms(); drum((-.75, Y - .35, F), 1.0, ("again.dances",)); m.person("girl", (-1.45, Y, F), -.2, size=1.1).arms("again", None, .2); c = m.thing((-.75, Y - .35, F + 1.5), on="again.cloth-.3").add(g.ball(.40, sq=(1, 1, .28)), "#7fc3cf"); c.go("again.cloth", (-.75, Y - .35, F + .66), .35, "IN"); m.person("grandma", (1.05, Y, F), -2.0, size=1.25).cheer("again.dances-.1").bob("z", .10, 2, "again.now").sway("z", .5, 1, "again.now")
    m.cut("end", "bench", ((.1, Y, 2.0), 5.6, 0, 3)); inside(); skin(); bones(mv="end"); snail((1.02, Y, ZC), .75); waves("end", -1.9, -.15, ZC, .9); waves("end.what", -1.9, -.15, ZC, .9)
    m.cut("end2", "bench", ((0, Y, 1.95), 5.4, 4, 4)); outer((.3, Y, ZC), 1.0); waves("end2", -1.5, .1, ZC, .8, 6)
