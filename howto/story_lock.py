"""The fingerprint lock: the key is lost again."""
from topic import *
EN = """
come| Come, let's build a lock with no *key!
lost| Meena comes home in the rain. And her key is *lost, again! She stands there, all *wet.
idea| But there is one key she can never *forget. Her own *finger!
skin| Look closely. The skin has tiny *hills and valleys. And nobody in the world has the *same ones as you!
plate| So she builds a small *plate, with thousands of electric points. Where a hill touches, the point *feels it.
points| But the lock keeps no photo. It only remembers where lines *end, and where they *split. Like stars in the *sky!
match| New finger? It compares the stars. All *match? *Click, the motor pulls the bolt back!
thief| And her brother? Different stars. *No entry! ~.4
again| Rain again, and no key. One touch, and she is *inside, and dry! ~.45
end| Your phone does the same, a hundred times a *day. And what is the key? ~.1
end2| Just the little *hills on your finger.
"""
HI = """
[excited] आओ, आज *बिना|no चाबी का ताला बनाते हैं!
मीना बारिश में घर आती है। और चाबी फिर से *खो|lost गई! वो वहीं खड़ी है, पूरी *भीगी|wet हुई।
पर एक चाबी ऐसी है जो वो कभी *भूल|forget नहीं सकती। उसकी अपनी *उँगली!|finger
[curious] ध्यान से देखो। चमड़ी पर नन्ही *पहाड़ियाँ|hills और घाटियाँ हैं। और दुनिया में किसी की भी तुम्हारे *जैसी|same नहीं हैं!
तो वो एक छोटी *प्लेट|plate बनाती है, जिसमें हज़ारों बिजली के बिंदु हैं। जहाँ पहाड़ी छूती है, बिंदु उसे *महसूस|feels करता है।
पर ताला फ़ोटो नहीं रखता। वो बस याद रखता है कि लकीरें कहाँ *ख़त्म|end होती हैं, और कहाँ *बँटती|split हैं। जैसे *आसमान|sky के तारे!
नई उँगली? वो तारे मिलाता है। सब *मिल|match गए? *क्लिक,|click और मोटर कुंडी खींच लेती है!
और उसका भाई? उसके तारे अलग हैं। अंदर आना *मना|no है!
[excited] फिर बारिश, और चाबी नहीं। एक बार छुआ, और वो *अंदर,|inside बिल्कुल सूखी!
तुम्हारा फ़ोन भी *दिन|day में सौ बार यही करता है। और चाबी क्या है?
बस तुम्हारी उँगली की नन्ही *पहाड़ियाँ!|hills
"""
TE = """
రండి, ఈరోజు తాళంచెవి *లేని|no తాళం తయారు చేద్దాం!
మీనా వానలో ఇంటికి వచ్చింది. తాళంచెవి మళ్ళీ *పోయింది!|lost అక్కడే నిలబడింది, పూర్తిగా *తడిసి.|wet
కానీ తను ఎప్పటికీ *మర్చిపోలేని|forget తాళంచెవి ఒకటి ఉంది. తన సొంత *వేలు!|finger
దగ్గరగా చూడండి. చర్మం మీద చిన్న *కొండలు,|hills లోయలు ఉంటాయి. ప్రపంచంలో ఎవరికీ మీ *లాంటివి|same ఉండవు!
అందుకే ఒక చిన్న *పలక|plate తయారు చేసింది, దానిలో వేల కరెంటు చుక్కలు. కొండ తాకిన చోట, చుక్కకి *తెలుస్తుంది.|feels
కానీ తాళం ఫోటో దాచుకోదు. గీతలు ఎక్కడ *ఆగాయో,|end ఎక్కడ *చీలాయో|split మాత్రమే గుర్తుంచుకుంటుంది. *ఆకాశంలో|sky నక్షత్రాల్లా!
కొత్త వేలు? నక్షత్రాలని పోల్చి చూస్తుంది. అన్నీ *కలిశాయా?|match *క్లిక్,|click మోటారు గడియని లాగేస్తుంది!
మరి తమ్ముడు? వేరే నక్షత్రాలు. లోపలికి *రావద్దు!|no
మళ్ళీ వాన, తాళంచెవి లేదు. ఒక్కసారి తాకింది, *లోపలికి|inside వెళ్ళిపోయింది, పొడిగా!
మీ ఫోన్ కూడా *రోజుకి|day వంద సార్లు ఇదే చేస్తుంది. మరి తాళంచెవి ఏంటి?
మీ వేలి మీది చిన్న *కొండలే!|hills
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ಕೀಲಿ *ಇಲ್ಲದ|no ಬೀಗ ಮಾಡೋಣ!
ಮೀನಾ ಮಳೆಯಲ್ಲಿ ಮನೆಗೆ ಬರ್ತಾಳೆ. ಕೀಲಿ ಮತ್ತೆ *ಕಳೆದುಹೋಯ್ತು!|lost ಅಲ್ಲೇ ನಿಂತಿದ್ದಾಳೆ, ಪೂರ್ತಿ *ಒದ್ದೆಯಾಗಿ.|wet
ಆದರೆ ಅವಳು ಎಂದೂ *ಮರೆಯಲಾಗದ|forget ಕೀಲಿ ಒಂದಿದೆ. ಅವಳ ಸ್ವಂತ *ಬೆರಳು!|finger
ಹತ್ತಿರದಿಂದ ನೋಡಿ. ಚರ್ಮದ ಮೇಲೆ ಚಿಕ್ಕ *ಬೆಟ್ಟಗಳು,|hills ಕಣಿವೆಗಳಿವೆ. ಜಗತ್ತಿನಲ್ಲಿ ಯಾರಿಗೂ ನಿಮ್ಮ *ತರದ್ದು|same ಇಲ್ಲ!
ಹಾಗಾಗಿ ಒಂದು ಚಿಕ್ಕ *ತಟ್ಟೆ|plate ಮಾಡ್ತಾಳೆ, ಅದರಲ್ಲಿ ಸಾವಿರಾರು ಕರೆಂಟ್ ಚುಕ್ಕೆಗಳು. ಬೆಟ್ಟ ತಾಗಿದ ಜಾಗ, ಚುಕ್ಕೆಗೆ *ಗೊತ್ತಾಗುತ್ತೆ.|feels
ಆದರೆ ಬೀಗ ಫೋಟೋ ಇಟ್ಟುಕೊಳ್ಳಲ್ಲ. ಗೆರೆಗಳು ಎಲ್ಲಿ *ಮುಗೀತವೆ,|end ಎಲ್ಲಿ *ಕವಲಾಗ್ತವೆ|split ಅಂತ ಮಾತ್ರ ನೆನಪಿಡುತ್ತೆ. *ಆಕಾಶದ|sky ನಕ್ಷತ್ರಗಳ ತರ!
ಹೊಸ ಬೆರಳು? ನಕ್ಷತ್ರಗಳನ್ನು ಹೋಲಿಸುತ್ತೆ. ಎಲ್ಲಾ *ಹೊಂದಿದವಾ?|match *ಕ್ಲಿಕ್,|click ಮೋಟಾರ್ ಚಿಲಕ ಎಳೆಯುತ್ತೆ!
ಅವಳ ತಮ್ಮ? ಬೇರೆ ನಕ್ಷತ್ರಗಳು. ಒಳಗೆ ಬರೋ ಹಾಗೆ *ಇಲ್ಲ!|no
ಮತ್ತೆ ಮಳೆ, ಕೀಲಿ ಇಲ್ಲ. ಒಂದು ಸಲ ಮುಟ್ಟಿದಳು, *ಒಳಗೆ|inside ಹೋದಳು, ಒದ್ದೆಯಾಗದೆ!
ನಿಮ್ಮ ಫೋನ್ ಕೂಡ *ದಿನಕ್ಕೆ|day ನೂರು ಸಲ ಇದನ್ನೇ ಮಾಡುತ್ತೆ. ಕೀಲಿ ಯಾವುದು?
ಬರೀ ನಿಮ್ಮ ಬೆರಳಿನ ಚಿಕ್ಕ *ಬೆಟ್ಟಗಳು!|hills
"""
META = """
The key you can never lose | Meena stands in the rain without her key. So she builds a lock that opens with the tiny hills on her own finger.
वो चाबी जो कभी नहीं खोती | मीना बारिश में बिना चाबी के खड़ी है। तो वो ऐसा ताला बनाती है जो उसकी उँगली की नन्ही पहाड़ियों से खुलता है।
ఎప్పటికీ పోని తాళంచెవి | మీనా వానలో తాళంచెవి లేక నిలబడింది. అందుకే తన వేలి మీది చిన్న కొండలతో తెరుచుకునే తాళం తయారు చేసింది.
ಎಂದೂ ಕಳೆದುಹೋಗದ ಕೀಲಿ | ಮೀನಾ ಮಳೆಯಲ್ಲಿ ಕೀಲಿ ಇಲ್ಲದೆ ನಿಂತಿದ್ದಾಳೆ. ಹಾಗಾಗಿ ತನ್ನ ಬೆರಳಿನ ಚಿಕ್ಕ ಬೆಟ್ಟಗಳಿಂದ ತೆರೆಯೋ ಬೀಗ ಮಾಡ್ತಾಳೆ.
#fingerprint #lock #technology #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "lost:rain match.click:clank*1.3 match.motor:motor*.6 thief.no:horn*.4 again:rain again.touch:click*3 again.inside:squeal*.4"))


def scene(m, g):
    Y = -7.5; Z = .08; E = lambda c, k=1.1: g.mat(c, glow=k)
    def home(pad=True):       # house front with a door that opens
        w = m.thing((0, 1.0, Z)); b = g.bmesh.new(); vs = [b.verts.new((x, -.1, z)) for x, z in ((-2.6, 0), (-.6, 0), (-.6, 2.2), (.6, 2.2), (.6, 0), (2.6, 0), (2.6, 3.2), (-2.6, 3.2))]; b.faces.new(vs); w.add(b, "#e6d0a0", smooth=False); w.add(g.box(6, .8, .14, .02), "#c04a35", (0, -.3, 3.3), smooth=False).add(g.box(1.2, .1, 2.2, 0), "#33261c", (0, .5, 1.1), smooth=False); d = m.prop("door", (0, .92, Z)); pad and w.add(g.box(.24, .06, .34, .03), "#33383f", (.85, -.13, 1.15)).add(g.cyl(.07, .04, "y", 24, at=(.85, -.17, 1.15)), E("#59c8ff")); return d
    def print_(at=(0, Y, 2.0), k=1.0, c="#f3d0b4", on=None, seed=0):      # the lines of a finger, big
        q = m.thing(at, on=on); ls = []
        for i in range(8):
            r = .12 + .115 * i; a0, a1 = (0, 6.283) if i < 4 else (-.5 + .06 * i, 3.64 - .06 * i); pts = [g.Vector((r * .78 * math.cos(a) * (1 + .04 * math.sin(3 * a + i + seed)), 0, r * math.sin(a) * (1.05 if math.sin(a) > 0 else 1.2) + .05)) for a in [a0 + (a1 - a0) * j / 40 for j in range(41)]]; q.add(g.tube(pts, .034, 7), c)
        for i in range(3): q.add(g.tube([g.Vector((-.75 + .2 * i, 0, -.62 - .16 * i)), g.Vector((0, 0, -.72 - .17 * i)), g.Vector((.75 - .2 * i, 0, -.60 - .16 * i))], .034, 7), c)
        q.zoom = (k,) * 3; return q
    STARS = [(-.30, .52), (.42, .30), (.05, -.35), (-.52, -.10), (.30, -.62), (-.18, .12), (.55, -.20)]
    def stars(k=1.0, on=None, c="#ffe14a", at=(0, Y - .10, 2.0), pts=STARS): return [m.thing((at[0] + x * k, at[1], at[2] + z * k), on=on and f"{on}+{.1 * i:.1f}").add(g.ball(.065 * k, sub=2), E(c, 1.2)) for i, (x, z) in enumerate(pts)]
    m.cut("come", "road", ((0, 0, 1.4), 7.4, 6, 5)); home(); m.person("girl", (-.75, -.3, Z), .3, size=1.3).cheer("come.no")
    m.cut("lost", "road", ((0, 0, 1.4), 8.0, 4, 5)); home(False); m.rain(None, None, 0, 0); m.person("woman", (-2.4, -.4, Z), 0, size=1.4).walk("lost", (-.2, -.4, Z), 1.6).shrug("lost.lost", "lost.wet-.4"); m.cloud("#59c8ff", (-.2, -.9, 1.3), (.35, .05, .6), 24, "lost.stands", None, .9, .05)
    m.cut("idea", "bench", ((0, Y, 1.95), 5.6, 4, 4)); m.person("woman", (-1.05, -6.7, .95), -.5, stand=.95).cheer("idea.finger"); k = m.thing((.35, Y, 1.95), off="idea.finger-.3").add(g.ringm(.24, .15, .07, "y", 32, at=(0, 0, .42)), "#e2b24a", kind="metal").add(g.box(.09, .07, .8, .01), "#e2b24a", (0, 0, -.18), smooth=False, kind="metal").add(g.box(.22, .07, .09, .01), "#e2b24a", (.12, 0, -.50), smooth=False, kind="metal").add(g.box(.16, .07, .09, .01), "#e2b24a", (.10, 0, -.32), smooth=False, kind="metal").sway("z", .6, .5); m.prop("hand", (.05, Y, 2.75), (0, 2.75, 0), on="idea.finger-.3").rot0 = g.Vector((0, 2.9, 0))
    m.cut("skin", "bench", ((0, Y, 2.0), 5.2, 20, 8)); m.thing((0, Y + .13, 2.0)).add(g.ball(1.15, sq=(.85, .10, 1.12)), "#b07850"); print_(); m.arrow("skin.hills-.2", (.75, Y - .6, 2.9), (-.35, .2, -.3)); m.cam("skin.nobody", (0, Y, 2.0), 4.4, -14, 4)
    m.cut("plate", "bench", ((0, Y, 1.7), 5.2, 14, 20)); m.thing((0, Y, 1.25)).add(g.box(2.0, 1.0, .14, .03), "#33383f", smooth=False)
    for i in range(12):
        for j in range(5): h = math.sin(i * 1.55) > .1; q = m.thing((-.88 + .16 * i, Y - .36 + .18 * j, 1.34)).add(g.ball(.045, sub=2), "#59626d"); h and q.paint("plate.feels-.2", E("#59d06a", 1.2))
    f = m.thing((0, Y, 2.6)); b = g.box(1.9, .9, .35, .1); f.add(b, "#b07850", (0, 0, .28)); [f.add(g.rod((-.88 + .16 * i, -.42, .10 if math.sin(i * 1.55) > .1 else .20), (-.88 + .16 * i, .42, .10 if math.sin(i * 1.55) > .1 else .20), .085, 10), "#c98a62") for i in range(12)]; f.go("plate.touches-.3", (0, Y, 1.36), .5)
    m.cut("points", "bench", ((0, Y, 2.0), 5.0, 0, 3)); m.sky("#1d2748", Y + .5); p = print_(c="#8fa8c9"); p.off("points.stars-.1"); m.arrow("points.end-.2", (-.95, Y - .4, 2.95), (.45, 0, -.33), off="points.split"); m.arrow("points.split-.2", (1.0, Y - .4, 2.75), (-.45, 0, -.33), off="points.stars"); stars(on="points.stars-.2")
    m.cut("match", "bench", ((0, Y, 2.0), 5.4, 0, 3)); m.sky("#1d2748", Y + .5); stars(.62, at=(-.60, Y - .1, 2.35)); q = stars(.62, at=(.60, Y - .1, 2.35), c="#59c8ff"); [s.go("match.compares-.1", (s.base.x - 1.2, Y - .14, s.base.z), .8).paint("match.match-.1", E("#59d06a", 1.3)) for s in q]
    bo = m.thing((-.45, Y - .1, 1.30)); bo.add(g.box(1.2, .2, .18, .03), "#c3ccd2", smooth=False, kind="metal").go("match.click-.1", (-1.0, Y - .1, 1.30), .35); m.thing((.62, Y, 1.30)).add(g.box(.6, .3, .60, .02), "#8a5a34", smooth=False, kind="wood").add(g.box(.10, .32, .24, 0), "#1d1a1c", (-.28, 0, 0), smooth=False); m.thing((-.55, Y, 1.30)).add(g.box(.6, .34, .42, .03), "#3f7fa8", smooth=False)
    m.cut("thief", "road", ((0, 0, 1.4), 7.4, 4, 5)); home(); m.person("boy", (.15, -.2, Z), .7, size=1.35).arms("thief", "thief.no", -.4).shrug("thief.no"); m.burst("#ff4a3c", (.85, .5, 1.25), "thief.no-.1", 30, 1.5, .8, 0)
    m.cut("again", "road", ((0, 0, 1.4), 8.0, 4, 5)); d = home(); d.leaf.turn("again.touch+.4", (0, 0, 1.75), .7); m.rain(None, None, 0, 0); m.person("woman", (.1, -.3, Z), .6, size=1.4).arms("again", "again.touch+.3", -.4).walk("again.she", (-.05, 1.1, Z), .9).turn("again.inside", (0, 0, -1.2), .5).cheer("again.dry")
    m.cut("end", "bench", ((0, Y, 1.95), 5.6, 8, 4)); p = m.prop("phone", (0, Y, 1.18), c="#7fd2ff", k=2.2); p.paint("end.same", E("#ffe27a", 1.0), 1); print_((0, Y - .08, 1.85), .30, "#2f5f7a")
    m.cut("end2", "bench", ((0, Y, 2.0), 5.0, 16, 8)); m.thing((0, Y + .13, 2.0)).add(g.ball(1.15, sq=(.85, .10, 1.12)), "#b07850"); print_()
