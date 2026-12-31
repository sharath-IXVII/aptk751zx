"""The big LED screen: the whole village watches one match."""
from topic import *
EN = """
come| Come, let's build a giant *screen!
match| It is the final *match tonight! But the whole village has only one small *phone.
close| Now go close to a big screen. *Closer! There is no picture at all. Only little *lamps!
three| Each lamp is three in one: *red, *green, and *blue.
mix| Red and green together, and your eye sees *yellow! All three together, that is *white.
rows| So Raju puts thousands of them in *rows, side by side. Each one gets its own *order, how bright, which colour.
step| Up close, just dots. But step *back, and your eye *melts them together!
fast| Then the orders change, sixty times a *second. And the picture *moves!
again| Now the whole village watches. And it is a *six! ~.45
end| So there was never a *picture on that screen. And what was there? ~.1
end2| Only *lamps. The picture is in *your head!
"""
HI = """
[excited] आओ, आज एक बहुत बड़ी *स्क्रीन|screen बनाते हैं!
आज रात फ़ाइनल *मैच|match है! पर पूरे गाँव के पास बस एक छोटा सा *फ़ोन|phone है।
अब किसी बड़ी स्क्रीन के पास जाओ। और *पास!|closer कोई तस्वीर है ही नहीं। बस छोटी छोटी *बत्तियाँ!|lamps
[curious] हर बत्ती में तीन बत्तियाँ हैं: *लाल,|red *हरी,|green और *नीली।|blue
लाल और हरी साथ जलें, तो आँख को *पीला|yellow दिखता है! तीनों साथ, तो *सफ़ेद।|white
तो राजू हज़ारों बत्तियाँ *कतारों|rows में लगाता है। हर एक को अपना *हुक्म|order मिलता है: कितनी तेज़, कौन सा रंग।
पास से बस बिंदु हैं। पर *पीछे|back हटो, और तुम्हारी आँख उन्हें *घोल|melts देती है!
फिर हुक्म बदलते हैं, एक *सेकंड|second में साठ बार। और तस्वीर *चलने|moves लगती है!
[excited] अब पूरा गाँव देख रहा है। और ये लगा *छक्का!|six
तो उस स्क्रीन पर कभी कोई *तस्वीर|picture थी ही नहीं। फिर था क्या?
बस *बत्तियाँ।|lamps तस्वीर तो *तुम्हारे|your दिमाग़ में है!
"""
TE = """
రండి, ఈరోజు ఒక పెద్ద *స్క్రీన్|screen తయారు చేద్దాం!
ఈ రాత్రి ఫైనల్ *మ్యాచ్!|match కానీ ఊరందరికీ ఒకే ఒక్క చిన్న *ఫోన్|phone ఉంది.
ఇప్పుడు ఒక పెద్ద స్క్రీన్ దగ్గరికి వెళ్ళండి. ఇంకా *దగ్గరికి!|closer అక్కడ బొమ్మే లేదు. అన్నీ చిన్న చిన్న *దీపాలే!|lamps
ప్రతి దీపంలో మూడు ఉంటాయి: *ఎరుపు,|red *పచ్చ,|green *నీలం.|blue
ఎరుపు, పచ్చ కలిసి వెలిగితే, కంటికి *పసుపు|yellow కనిపిస్తుంది! మూడూ కలిస్తే *తెలుపు.|white
అందుకే రాజు వేల దీపాలని *వరుసల్లో|rows పెట్టాడు. ఒక్కోదానికి ఒక్కో *ఆర్డర్,|order ఎంత వెలుగు, ఏ రంగు.
దగ్గర నుంచి చుక్కలే. కానీ *వెనక్కి|back జరిగితే, మీ కన్ను వాటిని *కలిపేస్తుంది!|melts
తర్వాత ఆర్డర్లు మారతాయి, *సెకనుకి|second అరవై సార్లు. బొమ్మ *కదులుతుంది!|moves
ఇప్పుడు ఊరంతా చూస్తోంది. ఇది *సిక్స్!|six
అంటే ఆ స్క్రీన్ మీద *బొమ్మ|picture ఎప్పుడూ లేదు. మరి ఏముంది?
కేవలం *దీపాలు.|lamps బొమ్మ *మీ|your తలలో ఉంది!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ಒಂದು ದೊಡ್ಡ *ಸ್ಕ್ರೀನ್|screen ಮಾಡೋಣ!
ಇವತ್ತು ರಾತ್ರಿ ಫೈನಲ್ *ಮ್ಯಾಚ್!|match ಆದರೆ ಇಡೀ ಊರಿಗೆ ಒಂದೇ ಒಂದು ಚಿಕ್ಕ *ಫೋನ್|phone ಇದೆ.
ಈಗ ಒಂದು ದೊಡ್ಡ ಸ್ಕ್ರೀನ್ ಹತ್ತಿರ ಹೋಗಿ. ಇನ್ನೂ *ಹತ್ತಿರ!|closer ಅಲ್ಲಿ ಚಿತ್ರವೇ ಇಲ್ಲ. ಬರೀ ಚಿಕ್ಕ ಚಿಕ್ಕ *ದೀಪಗಳು!|lamps
ಪ್ರತಿ ದೀಪದಲ್ಲೂ ಮೂರು ಇವೆ: *ಕೆಂಪು,|red *ಹಸಿರು,|green *ನೀಲಿ.|blue
ಕೆಂಪು, ಹಸಿರು ಸೇರಿ ಉರಿದರೆ, ಕಣ್ಣಿಗೆ *ಹಳದಿ|yellow ಕಾಣುತ್ತೆ! ಮೂರೂ ಸೇರಿದರೆ *ಬಿಳಿ.|white
ಹಾಗಾಗಿ ರಾಜು ಸಾವಿರಾರು ದೀಪಗಳನ್ನು *ಸಾಲಾಗಿ|rows ಇಡ್ತಾನೆ. ಒಂದೊಂದಕ್ಕೂ ಅದರದೇ *ಆರ್ಡರ್,|order ಎಷ್ಟು ಬೆಳಕು, ಯಾವ ಬಣ್ಣ.
ಹತ್ತಿರದಿಂದ ಬರೀ ಚುಕ್ಕೆಗಳು. ಆದರೆ *ಹಿಂದೆ|back ಸರಿದರೆ, ನಿಮ್ಮ ಕಣ್ಣು ಅವನ್ನು *ಬೆರೆಸುತ್ತೆ!|melts
ಆಮೇಲೆ ಆರ್ಡರ್‌ಗಳು ಬದಲಾಗ್ತವೆ, *ಸೆಕೆಂಡಿಗೆ|second ಅರವತ್ತು ಸಲ. ಚಿತ್ರ *ಚಲಿಸುತ್ತೆ!|moves
ಈಗ ಇಡೀ ಊರು ನೋಡ್ತಿದೆ. ಇದು *ಸಿಕ್ಸ್!|six
ಅಂದರೆ ಆ ಸ್ಕ್ರೀನ್ ಮೇಲೆ *ಚಿತ್ರ|picture ಎಂದೂ ಇರಲಿಲ್ಲ. ಹಾಗಾದರೆ ಏನಿತ್ತು?
ಬರೀ *ದೀಪಗಳು.|lamps ಚಿತ್ರ ಇರೋದು *ನಿಮ್ಮ|your ತಲೆಯಲ್ಲಿ!
"""
META = """
There is no picture on this screen | The village wants to watch the final. Raju builds a giant screen from thousands of little lamps: red, green and blue. Your eye does the rest.
इस स्क्रीन पर कोई तस्वीर नहीं है | गाँव को फ़ाइनल देखना है। राजू हज़ारों छोटी बत्तियों से बड़ी स्क्रीन बनाता है: लाल, हरी, नीली। बाक़ी काम तुम्हारी आँख करती है।
ఈ స్క్రీన్ మీద బొమ్మే లేదు | ఊరంతా ఫైనల్ చూడాలి. రాజు వేల చిన్న దీపాలతో పెద్ద స్క్రీన్ చేశాడు: ఎరుపు, పచ్చ, నీలం. మిగతా పని మీ కన్ను చేస్తుంది.
ಈ ಸ್ಕ್ರೀನ್ ಮೇಲೆ ಚಿತ್ರವೇ ಇಲ್ಲ | ಊರಿಗೆಲ್ಲಾ ಫೈನಲ್ ನೋಡಬೇಕು. ರಾಜು ಸಾವಿರಾರು ಚಿಕ್ಕ ದೀಪಗಳಿಂದ ದೊಡ್ಡ ಸ್ಕ್ರೀನ್ ಮಾಡ್ತಾನೆ: ಕೆಂಪು, ಹಸಿರು, ನೀಲಿ. ಉಳಿದದ್ದು ನಿಮ್ಮ ಕಣ್ಣು ಮಾಡುತ್ತೆ.
#led #screen #cricket #technology
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "match:crowd*.5 rows.order:beep*.6 fast.moves:crowd again:crowd*1.6 again.six:boom*.6"))


def scene(m, g):
    Y = -7.5; Z = .08; E = lambda c, k=1.15: g.mat(c, glow=k); W, H = 18, 14
    PAL = {"k": "#152031", "g": "#2f8f45", "s": "#4a8fd0", "b": "#8a5a34", "w": "#f4f0e0", "r": "#ff4a3c", "y": "#ffd34a", "f": "#b07850", "u": "#2f55b0"}
    def pic(ball=0):            # a batsman, 18 x 14 lamps; ball = where the ball is
        a = [["g" if j < 4 else "s" for i in range(W)] for j in range(H)]
        for i, j, c in [(8, 1, "w"), (10, 1, "w"), (8, 2, "w"), (10, 2, "w"), (8, 3, "u"), (9, 3, "u"), (10, 3, "u"), *[(i, j, "u") for i in (8, 9, 10) for j in (4, 5, 6)], (9, 7, "f"), (9, 8, "f"), (10, 7, "f"), (10, 8, "f"), (9, 9, "u"), (10, 9, "u"), (11, 6, "f"), (12, 6, "f")]: a[j][i] = c
        for i, j in (((13, 6), (13, 5), (13, 4), (13, 3)) if ball == 0 else ((13, 7), (14, 8), (14, 9), (15, 10)) if ball < 3 else ((12, 7), (12, 8), (11, 9), (11, 10))): a[j][i] = "b"
        i, j = ((17, 5), (15, 6), (15, 9), (16, 12), (17, 13))[ball]; a[j][i] = "r"; return a
    BLK = {}
    def wall(at, s, frames, d=.42, on=None):     # frames: [(time, picture)]; lamps that change get a new colour
        q = m.thing(at, on=on); q.add(g.box(W * s + .2, .14, H * s + .2, .03), "#23262b", (0, .10, 0), smooth=False); cells = {}
        for j in range(H):
            for i in range(W): cells.setdefault(tuple(f[j][i] for _, f in frames), []).append((i, j))
        for key, cs in cells.items():
            b = g.bmesh.new(); [g.cyl(s * d, .06, "y", 10, at=((i - (W - 1) / 2) * s, 0, (j - (H - 1) / 2) * s), bm=b) for i, j in cs]; p = q.sub((0, 0, 0)); p.add(b, E(PAL[key[0]]), smooth=False, ink=d < .48)
            for (r, _), c, c0 in zip(frames[1:], key[1:], key): c != c0 and p.paint(r, E(PAL[c]))
        return q
    def crowd(y=-1.2, cheer=(), n=5): [m.person(k, (-1.9 + .95 * i, y - .25 * (i % 2), Z), 1.45, size=1.0).cheer(*cheer) for i, k in enumerate(("woman", "boy", "farmer", "girl", "man")[:n])]
    m.cut("come", "road", ((0, 0, 1.9), 9.0, 4, 3)); wall((.15, .4, 2.0), .165, [(None, pic(2))]); m.person("raju", (-1.45, -.8, Z), -.6, size=1.2).cheer("come.screen")
    m.cut("match", "road", ((0, 0, 1.25), 7.6, 4, 6)); m.night(); p = m.thing((0, -.35, Z)); p.add(g.cyl(.3, .9, "z", 20, at=(0, 0, .45)), "#a4632f", kind="wood"); m.prop("phone", (0, -.35, Z + .9), c="#59d06a", k=.6); [m.person(k, (x, y, Z), t, size=1.15).shrug("match.phone") if i % 2 else m.person(k, (x, y, Z), t, size=1.15) for i, (k, x, y, t) in enumerate((("woman", -1.35, 0, -.1), ("boy", -.8, .6, -.7), ("farmer", .1, .9, -1.5), ("girl", .9, .6, -2.4), ("man", 1.45, 0, -3.0)))]
    m.cut("close", "road", ((0, 0, 2.0), 8.6, 0, 2)); wall((0, .2, 2.0), .165, [(None, pic(2))]); m.cam("close.closer-.3", (.0, 0, 2.05), 2.0, 0, 0)
    def lamp3(x=0, z=2.0, k=1.0, on=("three.red-.2", "three.green-.2", "three.blue-.2")):
        m.thing((x, Y + .1, z)).add(g.box(1.5 * k, .2, 1.5 * k, .10), "#23262b"); return [m.thing((x + .38 * k * math.cos(a), Y - .05, z + .38 * k * math.sin(a)), on=r).add(g.ball(.27 * k, sq=(1, .6, 1)), E(c, 1.25)) for c, a, r in zip(("#ff3b30", "#3bd657", "#3f7dff"), (1.571, 3.665, 5.76), on)]
    m.cut("three", "bench", ((0, Y, 2.0), 4.6, 6, 3)); lamp3()
    m.cut("mix", "bench", ((0, Y, 2.05), 5.6, 0, 3)); m.sky("#1b2230", Y + 1.0)
    q = [m.thing((x, Y - .02 * i, z)).add(g.cyl(.62, .02, "y", 56), E(c, 1.0), smooth=False, ink=False) for i, (c, x, z) in enumerate((("#ff3b30", -1.1, 2.4), ("#3bd657", 1.1, 2.4), ("#3f7dff", 0, 1.0)))]; q[0].go("mix.together-.3", (-.36, Y, 2.3), .6); q[1].go("mix.together-.3", (.36, Y - .02, 2.3), .6); q[2].go("mix.three", (0, Y - .04, 1.68), .6)
    def lens_(c1, c2, r=.62):     # where two circles overlap
        (x1, z1), (x2, z2) = c1, c2; dx, dz = x2 - x1, z2 - z1; d = math.hypot(dx, dz); th = math.acos(d / 2 / r); a = math.atan2(dz, dx); pts = [(x1 + r * math.cos(a + t), z1 + r * math.sin(a + t)) for t in [-th + 2 * th * i / 20 for i in range(21)]] + [(x2 - r * math.cos(a + t), z2 - r * math.sin(a + t)) for t in [-th + 2 * th * i / 20 for i in range(1, 20)]]; b = g.bmesh.new(); b.faces.new([b.verts.new((x, 0, z)) for x, z in pts]); return b
    A, B_, C = (-.36, 2.3), (.36, 2.3), (0, 1.68); [m.thing((0, Y - .08 - .01 * i, 0), on=r).add(lens_(u, v), E(c, 1.05), smooth=False, ink=False) for i, (u, v, c, r) in enumerate(((A, B_, "#ffe14a", "mix.yellow-.2"), (A, C, "#ff5ad0", "mix.three+.5"), (B_, C, "#4ae8ff", "mix.three+.5")))]; m.thing((0, Y - .13, 2.09), on="mix.white-.3").add(g.ball(.21, sq=(1.15, .05, 1), sub=3), E("#ffffff", 1.2), ink=False)
    m.cut("rows", "bench", ((0, Y, 2.0), 5.4, 10, 5)); m.sky("#1b2230", Y + 1.2); cols = ("#ff3b30", "#3bd657", "#3f7dff", "#ffe14a", "#ffffff")
    for j in range(7): b = m.thing((0, Y, 1.35 + .23 * j), on=f"rows.rows{.10 * j - .3:+.2f}"); [b.sub((-.92 + .23 * i, 0, 0)).add(g.cyl(.09, .08, "y", 16), "#3a4250").paint(f"rows.order+{.04 * ((i * 5 + j * 3) % 17):.2f}", E(cols[(i * 7 + j * 5 + i * j) % 5])) for i in range(9)]
    m.cut("step", "road", ((-.05, 0, 2.05), 1.9, 0, 0)); wall((0, .2, 2.0), .165, [(None, pic(2))]).off("step.melts-.1"); m.cam("step.back-.2", (0, 0, 1.9), 9.6, 0, 2); wall((0, .2, 2.0), .165, [(None, pic(2))], d=.72).vis[-1][0] = "step.melts-.1"
    m.cut("fast", "road", ((0, 0, 1.95), 8.6, 0, 2)); wall((0, .2, 2.0), .165, [(None, pic(0)), ("fast.moves-.6", pic(1)), ("fast.moves-.3", pic(2)), ("fast.moves", pic(3)), ("fast.moves+.3", pic(4))], d=.72)
    m.cut("again", "road", ((0, 0, 1.75), 10.6, 0, 4)); m.night(); wall((0, 1.0, 2.35), .19, [(None, pic(0)), ("again.watches", pic(1)), ("again.six-.6", pic(2)), ("again.six-.3", pic(3)), ("again.six", pic(4))], d=.72); crowd(cheer=("again.six",)); m.burst("#ffe14a", (0, .4, 3.6), "again.six", 70, 3.0, 1.2, 2.0)
    m.cut("end", "road", ((0, 0, 2.0), 7.6, 0, 2)); wall((0, .2, 2.0), .165, [(None, pic(2))], d=.72); m.cam("end.what", (0, 0, 2.05), 2.2, 0, 0)
    m.cut("end2", "road", ((0, 0, 2.05), 2.2, 0, 0)); wall((0, .2, 2.0), .165, [(None, pic(2))]); m.cam("end2.picture-.2", (0, 0, 1.9), 9.4, 0, 2); m.person("raju", (-1.2, -.8, Z), -.6, size=1.2).cheer("end2.your")
