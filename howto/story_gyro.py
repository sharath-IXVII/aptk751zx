"""The gyroscope: a wheel that refuses to fall."""
from topic import *
EN = """
come| Come, let's build a wheel that refuses to *fall!
top| Give a *top to your little sister. Standing still, it falls over at *once. But spin it, and it *dances! Why? ~.3
stubborn| Because everything that spins is *stubborn. Its axis wants to keep pointing the *same way.
wheel| Try it. Hold a spinning *bicycle wheel, and try to *tilt it. It pushes *back!
why| Every bit of the rim is running *straight on. To tilt it, you must bend the path of *all of them.
fast| So the faster it spins, and the *heavier the rim, the more *stubborn it is.
rings| Now put the wheel in *rings that can turn freely. Tip the frame, turn the *frame. The wheel does not *care!
plane| That is why it flies in a *plane. In thick clouds, the pilot cannot see the *ground. But the wheel still *knows what is level.
space| In space, there is nothing to *push against. So a satellite turns its *wheel one way, and itself turns the *other.
phone| Your phone has one, too. Not a wheel, but a tiny *comb, thinner than a *hair, that swings.
game| It feels every *turn. So the picture *turns with you, and your video does not *shake.
again| And the little sister? She spins her top, and it stands like a *king! ~.45
end| So why does it not fall? ~.1
end2| Because whoever is *moving, does not fall over so *easily!
"""
HI = """
[excited] आओ, ऐसा पहिया बनाते हैं जो *गिरने|fall से मना कर दे!
छोटी बहन को एक *लट्टू|top दो। खड़ा रखो, तो *तुरंत|once गिर जाता है। पर घुमाओ, तो वो *नाचता|dances है! क्यों?
क्योंकि हर घूमती चीज़ *ज़िद्दी|stubborn होती है। उसकी धुरी *एक|same ही ओर रहना चाहती है।
करके देखो। घूमता हुआ *साइकिल|bicycle का पहिया पकड़ो, और उसे *झुकाओ।|tilt वो *वापस|back धकेलता है!
[curious] किनारे का हर टुकड़ा *सीधा|straight दौड़ रहा है। झुकाने के लिए, तुम्हें *सबका|all रास्ता मोड़ना होगा।
तो जितना तेज़ घूमे, और किनारा जितना *भारी,|heavier वो उतना *ज़िद्दी।|stubborn
अब पहिये को ऐसे *छल्लों|rings में रखो जो आज़ाद घूमें। ढाँचा झुकाओ, *ढाँचा|frame घुमाओ। पहिये को *परवाह|care नहीं!
इसीलिए ये *विमान|plane में उड़ता है। घने बादलों में पायलट को *ज़मीन|ground नहीं दिखती। पर पहिया अब भी *जानता|knows है कि सीधा क्या है।
अंतरिक्ष में *धकेलने|push को कुछ नहीं। तो उपग्रह अपना *पहिया|wheel एक ओर घुमाता है, और ख़ुद *दूसरी|other ओर घूमता है।
तुम्हारे फ़ोन में भी है। पहिया नहीं, एक नन्ही *कंघी,|comb *बाल|hair से पतली, जो झूलती है।
वो हर *मोड़|turn महसूस करती है। तो तस्वीर तुम्हारे साथ *घूमती|turns है, और वीडियो *हिलता|shake नहीं।
[excited] और छोटी बहन? वो लट्टू घुमाती है, और वो *राजा|king की तरह खड़ा रहता है!
तो वो गिरता क्यों नहीं?
क्योंकि जो *चलता|moving रहता है, वो इतनी *आसानी|easily से नहीं गिरता!
"""
TE = """
రండి, *పడిపోని|fall చక్రం తయారు చేద్దాం!
చిన్న చెల్లికి ఒక *బొంగరం|top ఇవ్వండి. ఊరికే నిలబెడితే *వెంటనే|once పడిపోతుంది. తిప్పితే, *నాట్యం|dances చేస్తుంది! ఎందుకు?
ఎందుకంటే తిరిగే ప్రతిదీ *మొండిది.|stubborn దాని ఇరుసు ఎప్పుడూ *ఒకే|same వైపు ఉండాలనుకుంటుంది.
చేసి చూడండి. తిరుగుతున్న *సైకిల్|bicycle చక్రం పట్టుకుని, *వంచండి.|tilt అది *తిరిగి|back తోస్తుంది!
అంచులోని ప్రతి ముక్కా *నేరుగా|straight పరిగెడుతోంది. వంచాలంటే, *అన్నిటి|all దారినీ మార్చాలి.
అందుకే ఎంత వేగంగా తిరిగితే, అంచు ఎంత *బరువైతే,|heavier అంత *మొండిగా|stubborn ఉంటుంది.
ఇప్పుడు చక్రాన్ని స్వేచ్ఛగా తిరిగే *రింగుల్లో|rings పెట్టండి. చట్రాన్ని వంచండి, *చట్రాన్ని|frame తిప్పండి. చక్రానికి *పట్టదు!|care
అందుకే ఇది *విమానంలో|plane ఉంటుంది. దట్టమైన మేఘాల్లో పైలట్‌కి *నేల|ground కనపడదు. కానీ ఏది సమంగా ఉందో చక్రానికి *తెలుసు.|knows
అంతరిక్షంలో *తోయడానికి|push ఏమీ లేదు. అందుకే ఉపగ్రహం తన *చక్రాన్ని|wheel ఒకవైపు తిప్పి, తాను *ఇంకోవైపు|other తిరుగుతుంది.
మీ ఫోన్‌లో కూడా ఉంది. చక్రం కాదు, ఒక బుల్లి *దువ్వెన,|comb *వెంట్రుక|hair కంటే సన్నం, ఊగుతూ ఉంటుంది.
అది ప్రతి *మలుపునీ|turn పసిగడుతుంది. అందుకే బొమ్మ మీతో *తిరుగుతుంది,|turns వీడియో *వణకదు.|shake
మరి చిన్న చెల్లి? బొంగరం తిప్పింది, అది *రాజులా|king నిలబడింది!
మరి అది ఎందుకు పడదు?
ఎందుకంటే *కదిలేవాళ్ళు|moving అంత *సులువుగా|easily పడిపోరు!
"""
KN = """
ಬನ್ನಿ, *ಬೀಳದ|fall ಚಕ್ರ ಮಾಡೋಣ!
ಪುಟ್ಟ ತಂಗಿಗೆ ಒಂದು *ಬುಗುರಿ|top ಕೊಡಿ. ಸುಮ್ಮನೆ ನಿಲ್ಲಿಸಿದರೆ *ತಕ್ಷಣ|once ಬೀಳುತ್ತೆ. ತಿರುಗಿಸಿದರೆ, *ಕುಣಿಯುತ್ತೆ!|dances ಯಾಕೆ?
ಯಾಕಂದ್ರೆ ತಿರುಗೋದೆಲ್ಲಾ *ಹಠಮಾರಿ.|stubborn ಅದರ ಅಚ್ಚು ಯಾವಾಗಲೂ *ಒಂದೇ|same ಕಡೆ ಇರಬೇಕು ಅನ್ನುತ್ತೆ.
ಮಾಡಿ ನೋಡಿ. ತಿರುಗ್ತಿರೋ *ಸೈಕಲ್|bicycle ಚಕ್ರ ಹಿಡಿದು, *ಬಾಗಿಸಿ.|tilt ಅದು *ವಾಪಸ್|back ತಳ್ಳುತ್ತೆ!
ಅಂಚಿನ ಪ್ರತಿ ತುಂಡೂ *ನೇರವಾಗಿ|straight ಓಡ್ತಿದೆ. ಬಾಗಿಸೋಕೆ, *ಎಲ್ಲದರ|all ದಾರಿಯನ್ನೂ ಬದಲಿಸಬೇಕು.
ಹಾಗಾಗಿ ಎಷ್ಟು ವೇಗವಾಗಿ ತಿರುಗುತ್ತೋ, ಅಂಚು ಎಷ್ಟು *ಭಾರವೋ,|heavier ಅಷ್ಟು *ಹಠ.|stubborn
ಈಗ ಚಕ್ರವನ್ನ ಸ್ವತಂತ್ರವಾಗಿ ತಿರುಗೋ *ಉಂಗುರಗಳಲ್ಲಿ|rings ಇಡಿ. ಚೌಕಟ್ಟು ಬಾಗಿಸಿ, *ಚೌಕಟ್ಟು|frame ತಿರುಗಿಸಿ. ಚಕ್ರಕ್ಕೆ *ಚಿಂತೆಯಿಲ್ಲ!|care
ಅದಕ್ಕೇ ಇದು *ವಿಮಾನದಲ್ಲಿ|plane ಇರುತ್ತೆ. ದಟ್ಟ ಮೋಡದಲ್ಲಿ ಪೈಲಟ್‌ಗೆ *ನೆಲ|ground ಕಾಣಲ್ಲ. ಆದರೆ ಯಾವುದು ಸಮ ಅಂತ ಚಕ್ರಕ್ಕೆ *ಗೊತ್ತು.|knows
ಬಾಹ್ಯಾಕಾಶದಲ್ಲಿ *ತಳ್ಳೋಕೆ|push ಏನೂ ಇಲ್ಲ. ಹಾಗಾಗಿ ಉಪಗ್ರಹ ತನ್ನ *ಚಕ್ರವನ್ನ|wheel ಒಂದು ಕಡೆ ತಿರುಗಿಸಿ, ತಾನು *ಇನ್ನೊಂದು|other ಕಡೆ ತಿರುಗುತ್ತೆ.
ನಿಮ್ಮ ಫೋನಲ್ಲೂ ಇದೆ. ಚಕ್ರ ಅಲ್ಲ, ಒಂದು ಪುಟ್ಟ *ಬಾಚಣಿಗೆ,|comb *ಕೂದಲಿಗಿಂತ|hair ತೆಳು, ತೂಗ್ತಾ ಇರುತ್ತೆ.
ಅದಕ್ಕೆ ಪ್ರತಿ *ತಿರುವೂ|turn ಗೊತ್ತಾಗುತ್ತೆ. ಹಾಗಾಗಿ ಚಿತ್ರ ನಿಮ್ಮ ಜೊತೆ *ತಿರುಗುತ್ತೆ,|turns ವೀಡಿಯೋ *ಅಲುಗಾಡಲ್ಲ.|shake
ಪುಟ್ಟ ತಂಗಿ? ಬುಗುರಿ ತಿರುಗಿಸ್ತಾಳೆ, ಅದು *ರಾಜನ|king ತರ ನಿಲ್ಲುತ್ತೆ!
ಅದು ಯಾಕೆ ಬೀಳಲ್ಲ?
ಯಾಕಂದ್ರೆ *ಚಲಿಸ್ತಾ|moving ಇರೋರು ಅಷ್ಟು *ಸುಲಭವಾಗಿ|easily ಬೀಳಲ್ಲ!
"""
META = """
Why a spinning wheel never falls | A top falls when it stands still, and dances when it spins. The same trick guides planes, satellites and your phone.
घूमता पहिया क्यों नहीं गिरता | लट्टू खड़ा हो तो गिरता है, घूमे तो नाचता है। यही तरकीब विमान, उपग्रह और तुम्हारे फ़ोन को राह दिखाती है।
తిరిగే చక్రం ఎందుకు పడదు | బొంగరం ఊరికే ఉంటే పడుతుంది, తిరిగితే నాట్యం చేస్తుంది. అదే ఉపాయం విమానాలకి, ఉపగ్రహాలకి, మీ ఫోన్‌కి దారి చూపుతుంది.
ತಿರುಗೋ ಚಕ್ರ ಯಾಕೆ ಬೀಳಲ್ಲ | ಬುಗುರಿ ಸುಮ್ಮನಿದ್ದರೆ ಬೀಳುತ್ತೆ, ತಿರುಗಿದರೆ ಕುಣಿಯುತ್ತೆ. ಅದೇ ಉಪಾಯ ವಿಮಾನ, ಉಪಗ್ರಹ, ನಿಮ್ಮ ಫೋನ್‌ಗೆ ದಾರಿ ತೋರಿಸುತ್ತೆ.
#gyroscope #physics #spinningtop #howitworks
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "come:roll*.4 top.once:thud top.spin:whoosh top.dances:roll*.5 wheel:roll*.5 wheel.back:thud fast:roll*.6 rings:roll*.4 plane:wind space:beep*.3 phone.comb:ding game:whoosh again.spins:roll*.6 again.king:ding end:roll*.4"))


def scene(m, g):
    Y = -7.5; E = lambda c, k=1.1: g.mat(c, glow=k); pi = math.pi; V = g.Vector; BR, ST, DK, YL, GN, RD, BL = "#e0a04a", "#b9c2c8", "#33383f", "#ffe14a", "#59d06a", "#e8462f", "#3f7fd0"
    def gyro(at, k=1.0, tilt=0, frame=(0, 0, 0)):       # q = frame, q.i = inner wheel holder, q.w = wheel
        q = m.thing(at, frame); q.add(g.ringm(1.0, .92, .10, "y", 60), BL, kind="metal").add(g.ball(.06, (0, 0, 1.0)), DK).add(g.ball(.06, (0, 0, -1.0)), DK); q.i = m.thing(at, (0, tilt, 0)); q.i.add(g.ringm(.80, .73, .09, "y", 56), "#59b57a", kind="metal").add(g.rod((0, 0, -.76), (0, 0, .76), .035, 12), ST, kind="metal"); q.w = q.i.sub((0, 0, 0)); q.w.add(g.ringm(.56, .42, .17, "z", 52), BR, kind="metal").add(g.cyl(.12, .16, "z", 24), BR, kind="metal"); [q.w.add(g.rod((.1 * math.cos(a), .1 * math.sin(a), 0), (.44 * math.cos(a), .44 * math.sin(a), 0), .035, 8), RD if i == 0 else BR, kind="metal") for i, a in enumerate([j * pi / 2 for j in range(4)])]; q.w.add(g.box(.10, .02, .15, 0), RD, (0, -.565, 0), smooth=False); q.zoom = q.i.zoom = (k,) * 3; return q
    def stand(z=1.18, x=0, h=.12): m.thing((x, Y, z)).add(g.cyl(.40, .08, "z", 36, at=(0, 0, .04)), DK).add(g.cyl(.05, h, "z", 14, at=(0, 0, .08 + h / 2)), ST)
    bc = ((0, Y, 2.2), 6.0, 0, 4)
    m.cut("come", "bench", ((.05, Y, 2.1), 6.0, 0, 5)); q = gyro((.45, Y, 2.12), .80, .3); q.w.spin("z", 1.4, "come"); stand(x=.45); m.person("raju", (-1.2, -6.5, .95), -.6, stand=.95).cheer("come.fall")
    def top_(at, k=1.0, rot=(0, 0, 0), on=None, off=None): q = m.thing(at, rot, on=on, off=off); q.t = q.sub((0, 0, 0)); q.t.add(g.lathe([(0, 0), (.04, .10), (.10, .16), (.42, .48), (.46, .58), (.40, .68), (.12, .74), (.10, .94), (0, .96)], "z", 44), RD).add(g.ringm(.475, .42, .07, "z", 44, at=(0, 0, .58)), YL); [q.t.add(g.ball(.055, (.36 * math.cos(a), .36 * math.sin(a), .67), sub=2), "#ffffff" if i % 2 else BL) for i, a in enumerate([j * pi / 3 for j in range(6)])]; q.zoom = (k,) * 3; return q
    m.cut("top", "bench", ((0, Y, 2.05), 6.2, 0, 5)); q = top_((.45, Y, 1.18), 1.15); q.turn("top.falls-.1", (0, 1.15, 0), .4).go("top.falls-.1", (.45, Y, 1.26), .4).turn("top.spin-.3", (0, 0, 0), .3).go("top.spin-.3", (.45, Y, 1.18), .3).turn("top.dances-.3", (0, .16, 0), .4).turn("top.dances+.3", (0, -.12, 0), .6).turn("top.why", (0, .08, 0), .5); q.t.spin("z", 2.0, "top.spin"); p = m.person("girl", (-1.0, -6.7, .95), -.4, stand=.95, size=.95); p.arms("top.give-.1", "top.falls", -.3).shrug("top.falls").cheer("top.dances")
    m.cut("stubborn", "bench", bc); q = top_((0, Y, 1.18), 1.35); q.t.spin("z", 2.0); m.thing((0, Y, 1.2), on="stubborn.axis-.2").add(g.rod((0, -.0, 1.3), (0, 0, 1.85), .03, 8), E(YL, 1.4)); m.arrow("stubborn.pointing-.2", (0, Y - .1, 2.9), (0, 0, .5), YL)
    def bike(at, rot=(0, 0, 0), hz=1.0): q = m.thing(at, rot); q.w = q.sub((0, 0, 0)); q.w.add(g.ringm(.78, .66, .10, "x", 60), DK).add(g.ringm(.66, .62, .06, "x", 60), ST, kind="metal"); [q.w.add(g.rod((0, .05 * math.cos(a + .5), .05 * math.sin(a + .5)), (0, .64 * math.cos(a), .64 * math.sin(a)), .012, 5), ST) for a in [i * pi / 8 for i in range(16)]]; q.w.add(g.box(.12, .16, .10, .01), RD, (0, 0, .72), smooth=False); q.add(g.rod((-.42, 0, 0), (.42, 0, 0), .05, 12), RD); q.w.spin("x", hz); return q
    m.cut("wheel", "bench", ((0, Y, 2.1), 6.2, 0, 4)); q = bike((.35, Y - .2, 2.15), (0, 0, .5)); p = m.person("boy", (-.85, -6.9, .95), -.15, stand=.95, size=1.15); p.arms("wheel", None, .1); q.turn("wheel.tilt-.2", (0, .30, .5), .4).turn("wheel.pushes-.1", (0, 0, .5), .25).shake(.015, "wheel.tilt", "wheel.back+.3"); m.arrow("wheel.pushes-.2", (1.05, Y - .5, 2.95), (-.55, 0, 0), RD)
    def rim(hz, r=.80, w=.16, c=BR, at=(0, Y, 2.15)): q = m.thing(at); q.add(g.ringm(r, r - w, .16, "y", 60), c, kind="metal").add(g.cyl(.10, .2, "y", 20), DK); [q.add(g.rod((.1 * math.cos(a), 0, .1 * math.sin(a)), ((r - w) * math.cos(a), 0, (r - w) * math.sin(a)), .035, 8), c, kind="metal") for a in [i * pi / 3 for i in range(6)]]; q.spin("y", hz); return q
    m.cut("why", "bench", bc); q = rim(.25); [q.sub((.80 * math.cos(a), -.14, .80 * math.sin(a)), (0, -a, 0)).add(g.rod((0, 0, 0), (0, 0, -.36), .035, 8), E(YL, 1.3)).add(g.lathe([(0, -.56), (.10, -.36), (0, -.36)], "z", 16), E(YL, 1.3)) for a in [i * pi / 4 for i in range(8)]]
    m.cut("fast", "bench", bc); rim(.4, .52, .08, ST, (-.68, Y, 2.15)); rim(1.6, .62, .24, BR, (.66, Y, 2.15))
    m.cut("rings", "bench", bc); q = gyro((0, Y, 2.25), .88, .25); q.w.spin("z", 1.4); stand(h=.05); q.turn("rings.tip-.1", (0, .6, 0), .5).turn("rings.turn-.1", (0, -.5, .9), .7).turn("rings.wheel-.2", (0, .3, -.6), .8)
    m.cut("plane", "bench", ((0, Y, 2.25), 6.4, 0, 4)); m.sky("#b9cfdf", Y + 1.6); pl = m.thing((0, Y + .5, 2.75), (0, 0, 0)); pl.add(g.ball(.26, (0, 0, 0), (3.6, 1, 1)), "#f4f1ea").add(g.box(.42, 1.5, .05, .02), BL, (-.05, 0, -.02)).add(g.box(.22, .05, .36, .02), RD, (-.82, 0, .26)).add(g.box(.18, .6, .04, .02), BL, (-.82, 0, .06)); [pl.add(g.ball(.035, (-.35 + .16 * i, -.25, .07), sub=2), DK) for i in range(6)]; pl.sway("y", .20, .35); m.cloud("steam", (-.9, Y + .1, 2.9), (.25, .1, .10), 10, "plane.clouds-.3", None, .9, .02); m.cloud("steam", (.9, Y + .1, 2.55), (.25, .1, .10), 10, "plane.clouds-.3", None, .9, .02)
    d = m.thing((0, Y - .3, 1.72), on="plane.wheel-.3"); d.add(g.ringm(.50, .42, .12, "y", 52), DK); h = d.sub((0, .03, 0)); h.add(g.cyl(.42, .03, "y", 48), "#6fb4e0"); hb = d.sub((0, 0, 0)); hb.add(g.box(.80, .02, .05, 0), "#ffffff", smooth=False); hb.sway("y", .2, .35); d.add(g.rod((-.26, -.05, 0), (.26, -.05, 0), .025, 8), RD)
    m.cut("space", "bench", bc); m.sky("#0d1226", Y + .9); [m.thing((x, Y + .8, z)).add(g.ball(.02, sub=2), E("#ffffff", 1.5)) for x, z in ((-1.1, 3.2), (.9, 3.4), (.3, 1.5), (-.7, 1.6), (1.2, 2.3), (-1.25, 2.4), (0, 3.6), (.7, 2.9))]; q = m.thing((0, Y, 2.3)); q.add(g.box(.62, .55, .62, .03), "#dfe5e8", (0, .10, 0)).add(g.ringm(.27, .23, .04, "y", 36, at=(0, -.19, 0)), DK); [q.add(g.box(.72, .03, .42, .01), "#2f5fae", (s * .72, .1, 0), smooth=False) for s in (-1, 1)]; w = m.thing((0, Y - .24, 2.3)); w.add(g.ringm(.20, .13, .05, "y", 32), BR, kind="metal").add(g.box(.30, .04, .05, 0), RD); w.spin("y", 1.2, "space.turns-.1"); q.turn("space.itself-.1", (0, -.9, 0), 1.6); m.arrow("space.turns-.1", (-.25, Y - .8, 2.85), (.5, 0, 0), YL, off="space.itself-.2"); m.arrow("space.itself-.1", (.45, Y - .8, 3.1), (-.9, 0, 0), GN)
    m.cut("phone", "bench", bc); ph = m.thing((-.0, Y, 2.15), off="phone.comb-.3"); ph.add(g.box(.95, .10, 1.75, .10), DK).add(g.box(.85, .02, 1.55, .03), E("#59a8e8", .9), (0, -.055, 0))
    c = m.thing((0, Y, 2.15), on="phone.comb-.3"); c.add(g.box(2.3, .10, .10, .01), ST, (0, 0, .85), smooth=False).add(g.box(2.3, .10, .10, .01), ST, (0, 0, -.85), smooth=False); [c.add(g.box(.05, .10, .62, 0), ST, (-1.0 + .25 * i, 0, s * .52), smooth=False) for i in range(9) for s in (-1, 1)]; k = m.thing((0, Y, 2.15), on="phone.comb-.3"); k.add(g.box(2.2, .12, .22, .01), BR, smooth=False); [k.add(g.box(.05, .12, .55, 0), BR, (-.875 + .25 * i, 0, s * .36), smooth=False) for i in range(8) for s in (-1, 1)]; k.bob("x", .055, 2.0)
    m.cut("game", "bench", bc); m.sky("#e9dcc0", Y + .9); ph = m.thing((0, Y, 2.2)); ph.add(g.box(1.0, .10, 1.85, .10), DK).add(g.box(.90, .02, 1.65, .03), E("#59a8e8", .9), (0, -.055, 0)); s = m.thing((0, Y - .1, 2.2)); s.add(g.box(.72, .02, .22, .01), "#6fae4a", (0, 0, -.25), smooth=False).add(g.box(.28, .03, .26, .01), "#f5e2b0", (.12, -.01, -.02), smooth=False).add(g.ball(.10, (-.22, 0, .30), (1, .2, 1)), E(YL, 1.4)).add(g.box(.36, .03, .09, .01), RD, (.12, -.01, .15), smooth=False); [q.turn("game.turn-.1", (0, pi / 2, 0), .7) for q in (ph,)]; s.turn("game.turn-.1", (0, .35, 0), .3).turn("game.picture-.2", (0, 0, 0), .4)
    m.cut("again", "bench", ((0, Y, 2.05), 6.2, 0, 5)); q = top_((.45, Y, 1.18), 1.15); q.t.spin("z", 2.2, "again.spins-.2"); q.sway("y", .05, .5, "again.spins"); c = m.thing((.45, Y, 2.30), on="again.king-.2"); c.add(g.ringm(.17, .14, .10, "z", 28), "#f0b429", kind="metal"); [c.add(g.cyl(.04, .11, "z", 8, r2=.004, at=(.155 * math.cos(a), .155 * math.sin(a), .09)), "#f0b429") for a in [i * pi / 3 for i in range(6)]]; p = m.person("girl", (-1.0, -6.7, .95), -.4, stand=.95, size=.95); p.cheer("again.king")
    m.cut("end", "bench", bc); q = top_((0, Y, 1.18), 1.35); q.t.spin("z", 2.0); q.sway("y", .08, .5)
    m.cut("end2", "bench", bc); q = gyro((0, Y, 2.25), .88, .2); q.w.spin("z", 1.6); stand(h=.05); q.sway("y", .25, .4)
