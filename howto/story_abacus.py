"""The abacus: counting mangoes without paper."""
from topic import *
EN = """
come| Come, let's build an *abacus!
shop| Meena sells *mangoes. Eight for him, seven for her, and her *fingers are full! How do you count past *ten? ~.3
beads| Take a wire with ten *beads. One mango, one *bead.
eight| Eight. Now seven *more. But after two, the wire is *empty!
trick| Now the big *trick. Ten beads here are just *one bead on the next wire.
carry| So push all ten *back, move one up, and go on. Five more. One and *five, that is *fifteen!
places| Next wire, *hundreds. Then *thousands. Four wires, and you count to nearly ten *thousand.
fast| Some children are *faster with it than with a calculator. In the end, they only *imagine the beads!
computer| And your computer? It does the *same, but with only *two signs. Full, and carry *one over.
again| So Meena calculates in *seconds. Nobody has to *wait! ~.45
end| So what is an abacus? ~.1
end2| *Fingers, that never run *out.
"""
HI = """
[excited] आओ, आज *अबेकस|abacus बनाते हैं!
मीना *आम|mangoes बेचती है। आठ इसके, सात उसके, और *उँगलियाँ|fingers ख़त्म! *दस|ten से आगे कैसे गिनें?
दस *मोतियों|beads वाला एक तार लो। एक आम, एक *मोती।|bead
आठ हुए। अब सात *और।|more पर दो के बाद तार *ख़ाली|empty हो जाता है!
[curious] अब आती है बड़ी *तरकीब।|trick यहाँ के दस मोती, अगले तार के बस *एक|one मोती के बराबर हैं।
तो दसों को *वापस|back धकेलो, ऊपर एक सरकाओ, और आगे गिनो। पाँच और। एक और *पाँच,|five यानी *पंद्रह!|fifteen
अगला तार, *सैकड़ा।|hundreds फिर *हज़ार।|thousands चार तार, और तुम लगभग दस *हज़ार|thousand तक गिन लेते हो।
कुछ बच्चे इससे कैलकुलेटर से भी *तेज़|faster हैं। आख़िर में वो मोतियों की बस *कल्पना|imagine करते हैं!
और तुम्हारा कंप्यूटर? वो भी *यही|same करता है, पर सिर्फ़ *दो|two निशानों से। भर गया, तो *एक|one आगे बढ़ाओ।
[excited] अब मीना *सेकंडों|seconds में हिसाब करती है। किसी को *रुकना|wait नहीं पड़ता!
तो अबेकस है क्या?
ऐसी *उँगलियाँ,|fingers जो कभी ख़त्म नहीं *होतीं!|out
"""
TE = """
రండి, ఈరోజు *అబాకస్|abacus తయారు చేద్దాం!
మీనా *మామిడిపళ్ళు|mangoes అమ్ముతుంది. ఇతనికి ఎనిమిది, ఆమెకి ఏడు, *వేళ్ళు|fingers అయిపోయాయి! *పది|ten దాటి ఎలా లెక్కించాలి?
పది *పూసలున్న|beads ఒక తీగ తీసుకోండి. ఒక మామిడి, ఒక *పూస.|bead
ఎనిమిది. ఇప్పుడు ఇంకో ఏడు *కావాలి.|more కానీ రెండు తర్వాత తీగ *ఖాళీ!|empty
ఇప్పుడు పెద్ద *ఉపాయం.|trick ఇక్కడ పది పూసలు, పక్క తీగ మీద *ఒక్క|one పూసకి సమానం.
అందుకే పదింటినీ *వెనక్కి|back తోసి, పైన ఒకటి జరిపి, ముందుకి వెళ్ళండి. ఇంకో ఐదు. ఒకటి, *ఐదు,|five అంటే *పదిహేను!|fifteen
తర్వాతి తీగ *వందలు.|hundreds తర్వాత *వేలు.|thousands నాలుగు తీగలతో దాదాపు పది *వేల|thousand దాకా లెక్కిస్తారు.
కొందరు పిల్లలు దీనితో కాలిక్యులేటర్ కన్నా *వేగం.|faster చివరికి పూసలని *ఊహించుకుంటారు|imagine అంతే!
మరి మీ కంప్యూటర్? అది కూడా *ఇదే|same చేస్తుంది, కానీ *రెండే|two గుర్తులతో. నిండితే, *ఒకటి|one ముందుకి.
ఇప్పుడు మీనా *సెకన్లలో|seconds లెక్కచేస్తుంది. ఎవరూ *ఆగక్కర్లేదు!|wait
మరి అబాకస్ అంటే ఏంటి?
ఎప్పటికీ *అయిపోని|fingers వేళ్ళు, అంతే!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ಅಬಾಕಸ್|abacus ಮಾಡೋಣ!
ಮೀನಾ *ಮಾವಿನಹಣ್ಣು|mangoes ಮಾರ್ತಾಳೆ. ಇವರಿಗೆ ಎಂಟು, ಅವರಿಗೆ ಏಳು, *ಬೆರಳುಗಳು|fingers ಮುಗಿದವು! *ಹತ್ತರ|ten ಆಚೆ ಎಣಿಸೋದು ಹೇಗೆ?
ಹತ್ತು *ಮಣಿಗಳಿರೋ|beads ಒಂದು ತಂತಿ ತಗೊಳ್ಳಿ. ಒಂದು ಮಾವು, ಒಂದು *ಮಣಿ.|bead
ಎಂಟು. ಈಗ ಇನ್ನೂ ಏಳು *ಬೇಕು.|more ಆದರೆ ಎರಡಾದ ಮೇಲೆ ತಂತಿ *ಖಾಲಿ!|empty
ಈಗ ದೊಡ್ಡ *ಉಪಾಯ.|trick ಇಲ್ಲಿನ ಹತ್ತು ಮಣಿ, ಮುಂದಿನ ತಂತಿಯ *ಒಂದೇ|one ಮಣಿಗೆ ಸಮ.
ಹಾಗಾಗಿ ಹತ್ತನ್ನೂ *ವಾಪಸ್|back ತಳ್ಳಿ, ಮೇಲೆ ಒಂದು ಸರಿಸಿ, ಮುಂದೆ ಹೋಗಿ. ಇನ್ನೂ ಐದು. ಒಂದು, *ಐದು,|five ಅಂದರೆ *ಹದಿನೈದು!|fifteen
ಮುಂದಿನ ತಂತಿ *ನೂರು.|hundreds ಆಮೇಲೆ *ಸಾವಿರ.|thousands ನಾಲ್ಕು ತಂತಿಯಿಂದ ಸುಮಾರು ಹತ್ತು *ಸಾವಿರದವರೆಗೆ|thousand ಎಣಿಸಬಹುದು.
ಕೆಲವು ಮಕ್ಕಳು ಇದರಿಂದ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ಗಿಂತ *ವೇಗ.|faster ಕೊನೆಗೆ ಮಣಿಗಳನ್ನು ಬರೀ *ಊಹಿಸ್ಕೊಳ್ತಾರೆ!|imagine
ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್? ಅದೂ *ಇದನ್ನೇ|same ಮಾಡುತ್ತೆ, ಆದರೆ *ಎರಡೇ|two ಗುರುತಿನಿಂದ. ತುಂಬಿದರೆ, *ಒಂದು|one ಮುಂದಕ್ಕೆ.
ಈಗ ಮೀನಾ *ಸೆಕೆಂಡುಗಳಲ್ಲಿ|seconds ಲೆಕ್ಕ ಮಾಡ್ತಾಳೆ. ಯಾರೂ *ಕಾಯಬೇಕಿಲ್ಲ!|wait
ಅಬಾಕಸ್ ಅಂದರೆ ಏನು?
ಎಂದೂ *ಮುಗಿಯದ|fingers ಬೆರಳುಗಳು, ಅಷ್ಟೇ!
"""
META = """
How to count when your fingers run out | Meena sells mangoes and runs out of fingers. Ten beads become one, and that same trick still works inside your computer.
उँगलियाँ ख़त्म हों तो कैसे गिनें | आम बेचती मीना की उँगलियाँ ख़त्म हो गईं। दस मोती बन जाते हैं एक, और यही तरकीब तुम्हारे कंप्यूटर में भी है।
వేళ్ళు అయిపోతే ఎలా లెక్కించాలి | మామిడిపళ్ళు అమ్మే మీనాకి వేళ్ళు సరిపోలేదు. పది పూసలు ఒకటి అవుతాయి, ఇదే ఉపాయం మీ కంప్యూటర్‌లో కూడా ఉంది.
ಬೆರಳು ಮುಗಿದರೆ ಎಣಿಸೋದು ಹೇಗೆ | ಮಾವು ಮಾರೋ ಮೀನಾಗೆ ಬೆರಳು ಸಾಲಲಿಲ್ಲ. ಹತ್ತು ಮಣಿ ಒಂದಾಗುತ್ತೆ, ಇದೇ ಉಪಾಯ ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲೂ ಇದೆ.
#abacus #maths #counting #computer
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "shop:crowd*.4 beads.bead:click eight.eight:roll*.5 eight.more:click trick.one:ding carry.push:roll*.6 carry.move:click carry.five:click carry.fifteen:ding places.hundreds:click places.thousands:click fast.faster:roll*.5 computer.carry:beep again:crowd*.3 again.seconds:ding"))


def scene(m, g):
    Y = -7.5; F = .34; E = lambda c, k=1.1: g.mat(c, glow=k); CS = ("#e8462f", "#f0b429", "#59a85a", "#4a8fc0")
    def mango(q, at, k=1.0): q.add(g.ball(.15 * k, at, (.9, .85, 1.15)), "#f5a52a").add(g.rod((at[0], at[1], at[2] + .15 * k), (at[0] + .03 * k, at[1], at[2] + .22 * k), .015 * k, 6), "#6b4a36")
    def frame(at=(0, Y, 2.05), rows=4, k=1.0, start=(0, 0, 0, 0), on=None):      # row 0 is the lowest wire; counted beads sit on the left
        q = m.thing(at, on=on); h = .42 * rows; q.zoom = (k,) * 3; [q.add(g.box(2.5, .16, .12, .02), "#8a5a34", (0, 0, s * (h / 2 + .06)), kind="wood") for s in (-1, 1)]; [q.add(g.box(.12, .16, h + .24, .02), "#8a5a34", (s * 1.25, 0, 0), kind="wood") for s in (-1, 1)]; q.b = []
        for r in range(rows):
            z = -h / 2 + .21 + .42 * r; q.add(g.rod((-1.2, 0, z), (1.2, 0, z), .016, 8), "#aab3ba", kind="metal"); row = []
            for i in range(10): b = q.sub((-1.12 + .152 * i if i < start[r] else 1.12 - .152 * (9 - i), 0, z)); b.add(g.lathe([(.02, -.066), (.10, -.05), (.155, 0), (.10, .05), (.021, .066)], "x", 20), CS[r]); row.append(b)
            q.b.append(row)
        return q
    def left(q, r, i, ref, d=.25): z = q.b[r][i].base.z; q.b[r][i].go(ref, (-1.12 + .152 * i, 0, z), d, "OUT")
    def right(q, r, i, ref, d=.35): z = q.b[r][i].base.z; q.b[r][i].go(ref, (1.12 - .152 * (9 - i), 0, z), d, "OUT")
    m.cut("come", "bench", ((.1, Y, 2.0), 6.4, 0, 6)); q = frame((.22, Y, 2.05), k=.82, start=(3, 1, 4, 2)); [left(q, 1, i, f"come.build+{.1 * i:.1f}") for i in range(1, 6)]; m.person("woman", (-1.3, -6.5, .95), -.6, stand=.95).cheer("come.abacus")
    vc = ((0, Y, 1.55), 7.8, 0, 9)
    def stall():
        m.prop("table", (0, Y - .3, .05), w=1.7, d=.8); q = m.thing((0, Y - .3, .84)); [mango(q, (-.62 + .25 * (i % 6), -.18 + .22 * (i // 6), .14)) for i in range(12)]; [mango(q, (-.38 + .25 * i, -.05, .34)) for i in range(4)]; [m.thing((s * 1.0, Y + .2, .05)).add(g.rod((0, 0, 0), (0, 0, 2.6), .04, 10), "#8a5a34") for s in (-1, 1)]; a = m.thing((0, Y - .1, 2.72), (.18, 0, 0)); [a.add(g.box(.37, 1.2, .05, 0), "#e8462f" if i % 2 else "#f4efe6", (-.93 + .37 * i, 0, 0), smooth=False) for i in range(6)]
    m.cut("shop", "yard", vc); stall(); w = m.person("woman", (0, Y + .45, .35), -1.4, size=1.25); w.shrug("shop.full", "shop.past"); m.person("farmer", (-1.4, Y - .1, .05), .1, size=1.25).cheer("shop.him"); m.person("grandma", (1.4, Y - .1, .05), -2.9, size=1.2).cheer("shop.her")
    bc = ((0, Y, 2.05), 6.2, 0, 4)
    m.cut("beads", "bench", bc); q = frame((0, Y, 2.1), 1); a = m.thing((-.9, Y - .3, 2.95), on="beads.one"); mango(a, (0, 0, 0), 1.5); left(q, 0, 0, "beads.bead-.3")
    def pile(n, ref, x0=-1.05, z=2.95, dt=.08, w=8, c=None): 
        for i in range(n): a = m.thing((x0 + .30 * (i % w), Y - .3, z - .36 * (i // w)), on=ref and f"{ref}+{dt * i:.2f}"); mango(a, (0, 0, 0), .9)
    m.cut("eight", "bench", bc); q = frame((0, Y, 1.85), 1); [left(q, 0, i, f"eight{-.2 + .07 * i:+.2f}") for i in range(8)]; pile(8, "eight"); pile(7, "eight.seven-.2", z=2.59); left(q, 0, 8, "eight.after-.1"); left(q, 0, 9, "eight.two-.1"); q.shake(.02, "eight.empty", "eight.empty+.6")
    m.cut("trick", "bench", bc); q = frame((0, Y, 2.05), 2, start=(10, 0)); [b.paint("trick.ten", E(CS[0], 1.2)) for b in q.b[0]]; q.b[1][0].paint("trick.one-.2", E("#ffe14a", 1.3)); left(q, 1, 0, "trick.one-.2"); m.arrow("trick.just", (-.70, Y - .4, 1.95), (-.25, 0, .22), "#59d06a")
    m.cut("carry", "bench", bc); q = frame((0, Y, 2.05), 2, start=(10, 0)); [right(q, 0, i, f"carry.back{-.3 + .02 * (9 - i):+.2f}") for i in range(10)]; left(q, 1, 0, "carry.move"); [left(q, 0, i, f"carry.five{-.2 + .08 * i:+.2f}") for i in range(5)]; q.b[1][0].paint("carry.fifteen-.2", E("#ffe14a", 1.3)); [q.b[0][i].paint("carry.fifteen-.2", E("#ff6a4a", 1.3)) for i in range(5)]
    m.cut("places", "bench", bc); q = frame(start=(5, 1, 0, 0)); [b.paint("places.hundreds-.2", E(CS[2], 1.3)).paint("places.then", CS[2]) for b in q.b[2]]; [b.paint("places.thousands-.2", E(CS[3], 1.3)).paint("places.four", CS[3]) for b in q.b[3]]
    for r in range(4): [left(q, r, i, f"places.count{-.3 + .12 * r + .03 * i:+.2f}") for i in range((5, 1, 0, 0)[r], 9)]
    rc = ((0, Y, 1.7), 6.8, 0, 6)
    m.cut("fast", "room", rc); m.prop("table", (.25, Y - .25, F), w=1.3, d=.6); q = frame((.35, Y - .3, F + 1.12), k=.42, start=(2, 5, 3, 1)); q.off("fast.end"); [left(q, 0, i, f"fast.children+{.08 * i:.2f}") for i in range(2, 9)]; [left(q, 2, i, f"fast.faster+{.08 * i:.2f}") for i in range(3, 8)]; p = m.person("girl", (-.80, Y - .1, F), -.1, size=1.3); p.arms("fast", "fast.end", -.15).cheer("fast.imagine"); h = frame((.35, Y + .1, 2.95), k=.55, start=(4, 2, 6, 3), on="fast.imagine-.4"); [left(h, 1, i, f"fast.beads+{.08 * i:.2f}") for i in range(2, 7)]; [m.thing((-.42 + .13 * i, Y - .1, 2.28 + .10 * i), on="fast.imagine-.4").add(g.ball(.05 + .02 * i), "#ffffff") for i in range(3)]
    m.cut("computer", "bench", ((0, Y, 2.05), 5.8, 0, 4)); m.sky("#1d2748", Y + .8); B = []
    for i in range(4): q = m.thing((-.93 + .62 * i, Y, 2.35)); q.add(g.box(.46, .14, .62, .05), "#3a4664").add(g.ball(.15, (0, -.08, 0), (1, .4, 1)), "#59626d"); B.append(q)
    on_ = lambda i, r: B[i].paint(r, E("#ffe14a", 1.4), 1); of = lambda i, r: B[i].paint(r, "#59626d", 1); on_(3, "computer.your"); of(3, "computer.does"); on_(2, "computer.does"); on_(3, "computer.same"); of(3, "computer.only"); of(2, "computer.only"); on_(1, "computer.only"); on_(3, "computer.two"); of(3, "computer.signs"); on_(2, "computer.signs"); on_(3, "computer.full-.2"); of(3, "computer.carry"); of(2, "computer.carry+.1"); of(1, "computer.carry+.2"); on_(0, "computer.one-.1"); m.arrow("computer.carry", (.7, Y - .5, 2.95), (-1.3, 0, 0), "#59d06a"); m.prop("chip", (0, Y, 1.45), (.6, 0, 0), k=.8)
    m.cut("again", "yard", vc); stall(); w = m.person("woman", (0, Y + .45, .35), -1.4, size=1.25); w.cheer("again.seconds"); q = frame((.0, Y - .75, 1.42), k=.33, start=(5, 1, 0, 0)); [left(q, 0, i, f"again.calculates+{.06 * i:.2f}") for i in range(5, 9)]; m.person("farmer", (-1.4, Y - .1, .05), .1, size=1.25).cheer("again.nobody"); m.person("grandma", (1.4, Y - .1, .05), -2.9, size=1.2).cheer("again.nobody+.2")
    m.cut("end", "bench", bc); q = frame(start=(3, 7, 2, 5)); [left(q, 0, i, f"end+{.1 * i:.1f}") for i in range(3, 9)]
    m.cut("end2", "bench", bc); q = frame(start=(0, 0, 0, 0)); [left(q, r, i, f"end2.fingers{-.4 + .15 * r + .05 * i:+.2f}") for r in range(4) for i in range(9)]
