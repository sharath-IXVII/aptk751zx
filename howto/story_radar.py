"""The radar: a lost ship in the fog, and an echo."""
from topic import *
EN = """
come| Come, let's build a *radar!
fog| Captain Meena sails in thick *fog. She sees nothing. Is there a rock? She *shouts, helloo! ~.3
echo| And *helloo, it comes back! So there is something *hard out there.
time| One second there and back, that is close. *Ten seconds, that is far. An echo is a *ruler!
radio| But a shout is weak and slow. So she sends a *radio pulse. It flies three hundred thousand kilometres in *one second!
dish| A *dish makes one narrow beam. It hits the rock, and a tiny bit comes *back.
turn| Then the dish *turns, pulse after pulse. And every echo becomes a *dot on the screen.
seen| There, a rock! Turn *left! The ship slips *past. ~.4
again| Now she sails through fog, rain, and *night, and sees everything. ~.45
end| Planes, storms, even fast cars are found like this. And what is it? ~.1
end2| Just a *shout, and its echo.
"""
HI = """
[excited] आओ, आज *रडार|radar बनाते हैं!
कप्तान मीना घने *कोहरे|fog में जहाज़ चला रही है। कुछ नहीं दिखता। आगे कोई चट्टान है क्या? वो *चिल्लाती|shouts है, हेलो!
और *हेलो|helloo वापस आती है! मतलब आगे कोई *सख़्त|hard चीज़ है।
[curious] एक सेकंड में लौटे, तो पास है। *दस|ten सेकंड में, तो दूर। गूँज तो एक *फ़ीता|ruler है!
पर आवाज़ कमज़ोर और धीमी है। तो वो *रेडियो|radio की तरंग भेजती है। वो एक *सेकंड|one में तीन लाख किलोमीटर उड़ती है!
एक *थाली|dish उसकी एक पतली किरण बनाती है। वो चट्टान से टकराती है, और थोड़ा सा हिस्सा *वापस|back आता है।
फिर थाली *घूमती|turns है, तरंग के बाद तरंग। और हर गूँज स्क्रीन पर एक *बिंदु|dot बन जाती है।
[excited] वो रही चट्टान! *बाएँ|left मोड़ो! जहाज़ बचकर *निकल|past गया।
अब वो कोहरे, बारिश और *रात|night में भी चलती है, और सब कुछ देखती है।
हवाई जहाज़, तूफ़ान, तेज़ गाड़ियाँ, सब ऐसे ही मिलते हैं। और ये है क्या?
बस एक *पुकार,|shout और उसकी गूँज!
"""
TE = """
రండి, ఈరోజు *రాడార్|radar తయారు చేద్దాం!
కెప్టెన్ మీనా దట్టమైన *పొగమంచులో|fog ఓడ నడుపుతోంది. ఏమీ కనిపించట్లేదు. ముందు బండ ఉందా? తను *అరిచింది,|shouts హలో!
*హలో|helloo అని తిరిగి వచ్చింది! అంటే ముందు ఏదో *గట్టిది|hard ఉంది.
ఒక్క సెకనులో తిరిగొస్తే దగ్గర. *పది|ten సెకన్లైతే దూరం. ప్రతిధ్వని ఒక *కొలబద్ద!|ruler
కానీ అరుపు బలహీనం, నెమ్మది. అందుకే *రేడియో|radio తరంగం పంపింది. అది *ఒక్క|one సెకనులో మూడు లక్షల కిలోమీటర్లు ఎగురుతుంది!
ఒక *పళ్ళెం|dish దాన్ని సన్నని కిరణంగా చేస్తుంది. అది బండకి తగిలి, కొంచెం *వెనక్కి|back వస్తుంది.
తర్వాత పళ్ళెం *తిరుగుతుంది,|turns తరంగం వెనక తరంగం. ప్రతి ప్రతిధ్వని స్క్రీన్ మీద ఒక *చుక్క|dot అవుతుంది.
అదిగో బండ! *ఎడమకి|left తిప్పు! ఓడ తప్పించుకుని *దాటిపోయింది.|past
ఇప్పుడు పొగమంచులో, వానలో, *రాత్రిలో|night కూడా తను అన్నీ చూస్తుంది.
విమానాలు, తుఫానులు, వేగంగా వెళ్ళే కార్లు కూడా ఇలాగే దొరుకుతాయి. మరి ఇది ఏంటి?
కేవలం ఒక *అరుపు,|shout దాని ప్రతిధ్వని!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ರೇಡಾರ್|radar ಮಾಡೋಣ!
ಕ್ಯಾಪ್ಟನ್ ಮೀನಾ ದಟ್ಟ *ಮಂಜಿನಲ್ಲಿ|fog ಹಡಗು ನಡೆಸ್ತಿದ್ದಾಳೆ. ಏನೂ ಕಾಣ್ತಿಲ್ಲ. ಮುಂದೆ ಬಂಡೆ ಇದೆಯಾ? ಅವಳು *ಕೂಗ್ತಾಳೆ,|shouts ಹಲೋ!
*ಹಲೋ|helloo ಅಂತ ವಾಪಸ್ ಬಂತು! ಅಂದರೆ ಮುಂದೆ ಏನೋ *ಗಟ್ಟಿ|hard ಇದೆ.
ಒಂದು ಸೆಕೆಂಡಿನಲ್ಲಿ ಬಂದರೆ ಹತ್ತಿರ. *ಹತ್ತು|ten ಸೆಕೆಂಡ್ ಆದರೆ ದೂರ. ಪ್ರತಿಧ್ವನಿ ಒಂದು *ಅಳತೆಪಟ್ಟಿ!|ruler
ಆದರೆ ಕೂಗು ದುರ್ಬಲ, ನಿಧಾನ. ಹಾಗಾಗಿ *ರೇಡಿಯೋ|radio ಅಲೆ ಕಳಿಸ್ತಾಳೆ. ಅದು *ಒಂದೇ|one ಸೆಕೆಂಡಿನಲ್ಲಿ ಮೂರು ಲಕ್ಷ ಕಿಲೋಮೀಟರ್ ಹಾರುತ್ತೆ!
ಒಂದು *ತಟ್ಟೆ|dish ಅದನ್ನು ತೆಳುವಾದ ಕಿರಣ ಮಾಡುತ್ತೆ. ಅದು ಬಂಡೆಗೆ ಬಡಿದು, ಸ್ವಲ್ಪ *ವಾಪಸ್|back ಬರುತ್ತೆ.
ಆಮೇಲೆ ತಟ್ಟೆ *ತಿರುಗುತ್ತೆ,|turns ಅಲೆಯ ಹಿಂದೆ ಅಲೆ. ಪ್ರತಿ ಪ್ರತಿಧ್ವನಿಯೂ ಸ್ಕ್ರೀನ್ ಮೇಲೆ ಒಂದು *ಚುಕ್ಕೆ|dot ಆಗುತ್ತೆ.
ಅಲ್ಲಿದೆ ಬಂಡೆ! *ಎಡಕ್ಕೆ|left ತಿರುಗಿಸು! ಹಡಗು ತಪ್ಪಿಸಿಕೊಂಡು *ದಾಟಿತು.|past
ಈಗ ಮಂಜು, ಮಳೆ, *ರಾತ್ರಿಯಲ್ಲೂ|night ಅವಳಿಗೆ ಎಲ್ಲಾ ಕಾಣುತ್ತೆ.
ವಿಮಾನ, ಬಿರುಗಾಳಿ, ವೇಗದ ಕಾರು ಕೂಡ ಹೀಗೇ ಸಿಗ್ತವೆ. ಇದು ನಿಜವಾಗಿ ಏನು?
ಬರೀ ಒಂದು *ಕೂಗು,|shout ಮತ್ತು ಅದರ ಪ್ರತಿಧ್ವನಿ!
"""
META = """
How a ship sees through fog | Captain Meena shouts into the fog, and an echo comes back. Turn that shout into radio, spin the dish, and you have a radar.
जहाज़ कोहरे में कैसे देखता है | कप्तान मीना कोहरे में चिल्लाती है और गूँज लौटती है। उसी पुकार को रेडियो बना दो, थाली घुमाओ, और रडार तैयार।
ఓడ పొగమంచులో ఎలా చూస్తుంది | కెప్టెన్ మీనా పొగమంచులో అరిస్తే ప్రతిధ్వని వచ్చింది. ఆ అరుపుని రేడియోగా మార్చి, పళ్ళెం తిప్పితే అదే రాడార్.
ಹಡಗು ಮಂಜಿನಲ್ಲಿ ಹೇಗೆ ನೋಡುತ್ತೆ | ಕ್ಯಾಪ್ಟನ್ ಮೀನಾ ಮಂಜಿನಲ್ಲಿ ಕೂಗಿದಾಗ ಪ್ರತಿಧ್ವನಿ ಬಂತು. ಆ ಕೂಗನ್ನು ರೇಡಿಯೋ ಮಾಡಿ, ತಟ್ಟೆ ತಿರುಗಿಸಿದರೆ ರೇಡಾರ್ ಸಿದ್ಧ.
#radar #ship #technology #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "fog:water*.7 fog.shouts:horn*.6 echo.helloo:horn*.3 radio.radio:zap*.6 dish.back:ding*.6 turn.dot:ding seen:water seen.left:horn*.6 again:water end2.shout:horn*.5 end2.echo:horn*.25"))


def scene(m, g):
    Y = -7.5; E = lambda c, k=1.1: g.mat(c, glow=k); S0 = 1.25
    def sea(c="#2f86b8"): q = m.thing((0, Y, 0)); q.add(g.box(9, 4.2, 1.25, .02), c, (0, .4, .62), smooth=False); w = q.sub((0, 0, 0)).bob("x", .25, .25); [w.add(g.rod((-5, -1.6 + .55 * j, 1.24), (5, -1.6 + .55 * j, 1.24), .07, 8), "#7fc8e4" if j % 2 else "#4fa3cc") for j in range(7)]
    def ship(at, dish=True, k=1.0, who=True):
        q = m.thing(at); b = g.bmesh.new(); P1 = [(-.95, -.10), (.85, -.10), (1.35, .55), (-1.10, .55)]; f = [b.verts.new((x, -.38 if x < 1.2 else -.06, z)) for x, z in P1]; r = [b.verts.new((x, .38 if x < 1.2 else .06, z)) for x, z in P1]; b.faces.new(f); b.faces.new(r[::-1]); [b.faces.new((f[i], f[i - 1], r[i - 1], r[i])) for i in range(4)]; g.bmesh.ops.recalc_face_normals(b, faces=b.faces); q.add(b, "#d8452f", smooth=False).add(g.box(2.2, .8, .06, .01), "#f3ead6", (.0, 0, .57), smooth=False).add(g.box(.75, .6, .62, .03), "#f3ead6", (-.5, 0, .88), smooth=False).add(g.box(.60, .02, .26, 0), E("#a9dcf0", .8), (-.5, -.31, .98), smooth=False).add(g.cyl(.10, .5, "z", 20, at=(-.95, 0, .85)), "#f0b429").add(g.rod((-.5, 0, 1.15), (-.5, 0, 1.75), .035, 10), "#59626d")
        if dish: d = q.sub((-.5, 0, 1.78)); d.add(g.lathe([(.36 * a, .16 * a * a) for a in (0, .25, .5, .75, 1)] + [(.36 * a, .16 * a * a + .03) for a in (1, .75, .5, .25, 0)], "x", 28), "#aab3ba", kind="metal").add(g.rod((0, 0, 0), (.24, 0, 0), .012, 6), "#33383f").add(g.ball(.035, (.25, 0, 0), sub=2), "#d8452f"); q.dish = d
        q.zoom = (k,) * 3; q.bob("z", .04, .4).sway("y", .03, .35)
        if who: p = m.person("woman", (.40, 0, .60), 0, size=.72); p.e.parent = q.e; q.who = p
        return q
    def rock(at, k=1.0, on=None): q = m.thing(at, on=on); b = g.ball(.75, sq=(1, .8, 1.35), sub=3); [setattr(v, "co", v.co * (1 + .13 * math.sin(v.co.x * 7) * math.cos(v.co.z * 5 + v.co.y * 4))) for v in b.verts]; q.add(b, "#6f777d", (0, 0, .3), smooth=False); q.zoom = (k,) * 3; return q
    def fog(n=26, x=0, on=None, off=None): m.cloud("steam", (x, Y - .9, 1.95), (1.9, .1, .75), n, on, off, 1.5, .10, .2)
    def wave(ref, x0, x1, c, r0=.15, dur=1.0, z=2.1, off="+1.0"):         # curved lines that fly
        for i in range(3): q = m.thing((x0, Y - .5, z), (0, 0 if x1 > x0 else math.pi, 0), on=f"{ref}+{.14 * i:.2f}", off=f"{ref}+{.14 * i + dur:.2f}"); q.add(g.tube([g.Vector((.42 * math.cos(a) - .42, 0, .42 * math.sin(a))) for a in [-.8 + 1.6 * j / 14 for j in range(15)]], .03, 8), E(c, 1.2)); q.go(f"{ref}+{.14 * i:.2f}", (x1, Y - .5, z), dur, "LINE").size(f"{ref}+{.14 * i:.2f}", 1.7, dur)
    m.cut("come", "bench", ((0, Y, 1.95), 5.6, 8, 5)); d = m.thing((.25, Y, 1.18)).add(g.cyl(.30, .14, "z", 28, at=(0, 0, .07)), "#59626d").add(g.rod((0, 0, 0), (0, 0, .75), .07, 14), "#59626d"); e = m.thing((.25, Y, 2.05)); e.add(g.lathe([(.68 * a, .32 * a * a) for a in (0, .25, .5, .75, 1)] + [(.68 * a, .32 * a * a + .05) for a in (1, .75, .5, .25, 0)], "x", 36), "#aab3ba", kind="metal").add(g.rod((0, 0, 0), (.45, 0, 0), .02, 8), "#33383f").add(g.ball(.06, (.46, 0, 0), sub=2), "#d8452f"); e.spin("z", .35); m.person("raju", (-1.15, -6.6, .95), -.6, stand=.95).cheer("come.radar")
    m.cut("fog", "yard", ((0, Y, 2.0), 7.8, 0, 6)); m.sky("#b9c4c9", Y + 2.2); sea("#5f8494"); s = ship((-.35, Y, S0), dish=False); s.who.shrug("fog.nothing").arms("fog.shouts-.2", None, -1.2); fog(); wave("fog.shouts", .4, 2.4, "#ffe14a")
    m.cut("echo", "yard", ((.2, Y, 2.0), 7.8, 0, 6)); m.sky("#b9c4c9", Y + 2.2); sea("#5f8494"); s = ship((-.75, Y, S0), dish=False); s.who.cheer("echo.something"); fog(20); wave("echo.helloo-.3", 2.2, .1, "#59d06a"); rock((1.55, Y + .4, 1.3), on="echo.hard-.3")
    m.cut("time", "bench", ((0, Y, 2.05), 6.0, 0, 4)); m.sky("#1d2748", Y + .6)
    for z, x1, r, d in ((2.65, -.05, "time.one-.2", .45), (1.75, .95, "time.ten-.2", 1.3)): b = m.thing((-1.05, Y, z)).add(g.ball(.13), "#d8452f"); m.thing((x1 + .2, Y, z)).add(g.box(.22, .3, .5, .05), "#8f979d", smooth=False); p = m.thing((-.9, Y - .1, z), on=r).add(g.ball(.09), E("#ffe14a", 1.3)); p.go(r, (x1, Y - .1, z), d, "LINE").go(f"{r}+{d}", (-.85, Y - .1, z), d, "LINE"); l = m.thing((-.95, Y + .1, z - .33), on=r).add(g.box(1, .05, .06, 0), E("#59d06a"), (.5, 0, 0), smooth=False); l.zoom = (.05, 1, 1); l.size(r, (x1 + 1.05, 1, 1), d)
    m.cut("radio", "yard", ((0, Y, 2.2), 7.8, 0, 4)); m.sky("#1d2748", Y + 1.2); gl = m.prop("globe", (0, Y, 2.1), r=.8).spin("z", .1); m.flow("#ffe14a", [((1.25 * math.cos(a), Y - .55 * (1 if math.sin(a) < 0 else .2) - .5, 2.1 + 1.25 * math.sin(a)), .02, 1) for a in [6.283 * i / 24 for i in range(25)]], 20, "radio.radio-.2", None, 1.5, speed=4)
    m.cut("dish", "yard", ((.0, Y, 2.1), 8.8, 0, 6)); sea(); ship((-1.0, Y, S0)); rock((1.6, Y + .3, 1.3)); z = 1.25 + 1.78; m.flow("#ffe14a", [((-1.2, Y - .4, z), .02, 1), ((1.35, Y - .4, 2.1), .16, 1)], 30, "dish.beam-.2", None, 1.2, speed=2); m.flow("#59d06a", [((1.3, Y - .5, 2.0), .3, 1), ((-1.2, Y - .5, z), .05, 1)], 9, "dish.back-.3", None, 1.2, speed=2)
    def scope(at=(0, Y, 2.05), r=1.0):
        q = m.thing(at); q.add(g.cyl(r + .1, .12, "y", 64), "#23262b"); q.add(g.cyl(r, .02, "y", 64, at=(0, -.065, 0)), E("#0f3d2a", .8)); [q.add(g.ringm(r * k, r * k - .015, .02, "y", 56, at=(0, -.08, 0)), E("#2f8f55", .9), ink=False) for k in (.34, .67, .98)]; [q.add(g.box(*s, 0), E("#2f8f55", .9), (0, -.08, 0), smooth=False, ink=False) for s in ((2 * r, .01, .012), (.012, .01, 2 * r))]; h = q.sub((0, -.10, 0)); h.add(g.box(.03, .01, r * .97, 0), E("#8fffb0", 1.3), (0, 0, r * .485), smooth=False, ink=False); h.spin("y", .4); return q
    def dot(x, z, ref, r=1.0, c="#d8ff8a", s=.07): return m.thing((x * r, Y - .11, 2.05 + z * r), on=ref).add(g.ball(s, sq=(1, .3, 1), sub=2), E(c, 1.3))
    m.cut("turn", "bench", ((0, Y, 2.05), 5.2, 0, 3)); scope(); [dot(x, z, f"turn.{w}") for x, z, w in ((.45, .55, "pulse"), (-.55, .3, "pulse#1"), (-.2, -.6, "echo"), (.6, -.25, "dot-.2"))]
    m.cut("seen", "yard", ((0, Y, 2.0), 8.2, 0, 8)); m.sky("#b9c4c9", Y + 2.4); sea("#5f8494"); s = ship((-1.7, Y - .1, S0)); s.dish.spin("z", .8); s.who.arms("seen.turn", "seen.slips", -1.0); s.go("seen.left", (.1, Y - .5, S0), 1.2).go("seen.slips-.2", (1.9, Y - .5, S0), 1.6); rock((.6, Y + .9, 1.3), 1.1); fog(16)
    m.cut("again", "yard", ((0, Y, 2.0), 8.0, 0, 6)); sea(); m.night(); s = ship((-1.0, Y, S0)); s.dish.spin("z", .8); s.go("again", (.6, Y, S0), 4.5); s.who.cheer("again.everything"); m.rain("again.rain-.3", None, 0, Y)
    m.cut("end", "bench", ((0, Y, 2.05), 5.4, 0, 3)); m.sky("#8fc4e6", Y + 1); p = m.prop("plane", (-2.2, Y, 2.7)); p.zoom = (.42,) * 3; p.go("end", (.5, Y, 2.7), 3.5); c = m.prop("cloud", (.5, Y + .2, 1.75), k=.65, c="#77839a"); m.thing((-.55, Y, 1.18)).add(g.cyl(.24, .12, "z", 24), "#59626d").add(g.rod((0, 0, 0), (0, 0, .5), .05, 10), "#59626d"); e = m.prop("dish", (-.55, Y, 1.75), (0, .8, 0), r=.40).sway("z", .6, .4)
    m.cut("end2", "yard", ((0, Y, 2.0), 7.6, 0, 6)); sea(); s = ship((-.75, Y, S0)); s.who.arms("end2", None, -1.2); rock((1.5, Y + .3, 1.3)); wave("end2.shout-.2", .1, 1.4, "#ffe14a", dur=.6); wave("end2.its", 1.3, .1, "#59d06a", dur=.8)
