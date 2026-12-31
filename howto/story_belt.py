"""The seat belt: soft when you move slowly, locked when it matters."""
from topic import *
EN = """
come| Come, let's build a seat *belt!
ride| Meena sits in the car. She bends *forward, slowly, and the belt comes *along. So what use is it?
crash| A dog runs onto the road! *Stop! And now the belt holds her like a *hand.
how| Slow, it lets go. Fast, it *locks! How does it know?
reel| The belt is rolled up on a *wheel, with a *spring that keeps it tight.
teeth| The wheel has *teeth. And next to it hangs a small metal *ball in a cup.
ball| When the car stops hard, the ball rolls *forward, like you do. It pushes a little *hook up.
lock| The hook goes between the teeth, and *click! The wheel cannot *turn.
again| Danger over, the ball rolls *back, and the belt is *soft again. And the dog? *Safe too! ~.45
end| So put it on, even for a *short ride. And what saves you? ~.1
end2| A little *ball, and a hook.
"""
HI = """
[excited] आओ, आज सीट *बेल्ट|belt बनाते हैं!
मीना गाड़ी में बैठी है। वो धीरे से *आगे|forward झुकती है, और बेल्ट भी *साथ|along आ जाती है। तो इसका फ़ायदा क्या?
सड़क पर एक कुत्ता आ गया! *रुको!|stop और अब बेल्ट उसे *हाथ|hand की तरह पकड़ लेती है।
[curious] धीरे खींचो, तो छोड़ती है। झटके से, तो *अटक|locks जाती है! इसे पता कैसे चलता है?
बेल्ट एक *पहिये|wheel पर लिपटी है, और एक *स्प्रिंग|spring उसे कसकर रखती है।
पहिये में *दाँत|teeth हैं। और पास में, एक कटोरी में, धातु की छोटी सी *गोली|ball है।
गाड़ी झटके से रुकती है, तो गोली *आगे|forward लुढ़कती है, बिल्कुल तुम्हारी तरह। वो एक छोटे *काँटे|hook को ऊपर धकेलती है।
काँटा दाँतों के बीच फँसता है, और *क्लिक!|click अब पहिया *घूम|turn नहीं सकता।
ख़तरा टला, तो गोली *वापस|back आती है, और बेल्ट फिर *नरम।|soft और कुत्ता? वो भी *सुरक्षित!|safe
तो बेल्ट लगाओ, *छोटी|short सी दूरी के लिए भी। और तुम्हें बचाता कौन है?
एक छोटी सी *गोली,|ball और एक काँटा!
"""
TE = """
రండి, ఈరోజు సీట్ *బెల్ట్|belt తయారు చేద్దాం!
మీనా కారులో కూర్చుంది. నెమ్మదిగా *ముందుకి|forward వంగితే, బెల్ట్ కూడా *వెంటే|along వస్తుంది. మరి దీని వల్ల లాభం ఏంటి?
రోడ్డు మీదికి కుక్క వచ్చింది! *ఆపు!|stop ఇప్పుడు బెల్ట్ తనని *చెయ్యి|hand లాగా పట్టుకుంది.
నెమ్మదిగా లాగితే వదులుతుంది. వేగంగా లాగితే *బిగుసుకుంటుంది!|locks దానికి ఎలా తెలుసు?
బెల్ట్ ఒక *చక్రం|wheel మీద చుట్టి ఉంటుంది, ఒక *స్ప్రింగ్|spring దాన్ని బిగుతుగా ఉంచుతుంది.
చక్రానికి *పళ్ళు|teeth ఉంటాయి. పక్కనే ఒక గిన్నెలో చిన్న లోహపు *గోళీ|ball ఉంటుంది.
కారు గట్టిగా ఆగితే, గోళీ *ముందుకి|forward దొర్లుతుంది, అచ్చం మీలాగే. అది ఒక చిన్న *కొక్కేన్ని|hook పైకి నెడుతుంది.
కొక్కెం పళ్ళ మధ్యలో పడి, *క్లిక్!|click ఇక చక్రం *తిరగలేదు.|turn
ప్రమాదం తప్పింది, గోళీ *వెనక్కి|back వస్తుంది, బెల్ట్ మళ్ళీ *మెత్తగా.|soft మరి కుక్క? అది కూడా *క్షేమం!|safe
అందుకే బెల్ట్ పెట్టుకోండి, *చిన్న|short ప్రయాణానికైనా. మరి మిమ్మల్ని కాపాడేది ఏంటి?
ఒక చిన్న *గోళీ,|ball ఒక కొక్కెం!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ಸೀಟ್ *ಬೆಲ್ಟ್|belt ಮಾಡೋಣ!
ಮೀನಾ ಕಾರಿನಲ್ಲಿ ಕೂತಿದ್ದಾಳೆ. ನಿಧಾನವಾಗಿ *ಮುಂದೆ|forward ಬಾಗಿದರೆ, ಬೆಲ್ಟ್ ಕೂಡ *ಜೊತೆಗೆ|along ಬರುತ್ತೆ. ಹಾಗಾದರೆ ಇದರಿಂದ ಏನು ಪ್ರಯೋಜನ?
ರಸ್ತೆಗೆ ಒಂದು ನಾಯಿ ಬಂತು! *ನಿಲ್ಲಿಸು!|stop ಈಗ ಬೆಲ್ಟ್ ಅವಳನ್ನು *ಕೈ|hand ತರ ಹಿಡಿಯುತ್ತೆ.
ನಿಧಾನವಾಗಿ ಎಳೆದರೆ ಬಿಡುತ್ತೆ. ಜೋರಾಗಿ ಎಳೆದರೆ *ಲಾಕ್|locks ಆಗುತ್ತೆ! ಅದಕ್ಕೆ ಹೇಗೆ ಗೊತ್ತು?
ಬೆಲ್ಟ್ ಒಂದು *ಚಕ್ರದ|wheel ಮೇಲೆ ಸುತ್ತಿದೆ, ಒಂದು *ಸ್ಪ್ರಿಂಗ್|spring ಅದನ್ನು ಬಿಗಿಯಾಗಿ ಇಡುತ್ತೆ.
ಚಕ್ರಕ್ಕೆ *ಹಲ್ಲುಗಳಿವೆ.|teeth ಪಕ್ಕದಲ್ಲಿ ಒಂದು ಬಟ್ಟಲಿನಲ್ಲಿ ಚಿಕ್ಕ ಲೋಹದ *ಗೋಲಿ|ball ಇದೆ.
ಕಾರು ಜೋರಾಗಿ ನಿಂತರೆ, ಗೋಲಿ *ಮುಂದೆ|forward ಉರುಳುತ್ತೆ, ಥೇಟ್ ನಿಮ್ಮ ತರ. ಅದು ಒಂದು ಚಿಕ್ಕ *ಕೊಕ್ಕೆಯನ್ನು|hook ಮೇಲೆ ತಳ್ಳುತ್ತೆ.
ಕೊಕ್ಕೆ ಹಲ್ಲುಗಳ ಮಧ್ಯೆ ಸಿಕ್ಕಿ, *ಕ್ಲಿಕ್!|click ಇನ್ನು ಚಕ್ರ *ತಿರುಗಲ್ಲ.|turn
ಅಪಾಯ ಮುಗೀತು, ಗೋಲಿ *ವಾಪಸ್|back ಬರುತ್ತೆ, ಬೆಲ್ಟ್ ಮತ್ತೆ *ಮೃದು.|soft ನಾಯಿ? ಅದೂ *ಕ್ಷೇಮ!|safe
ಹಾಗಾಗಿ ಬೆಲ್ಟ್ ಹಾಕಿ, *ಚಿಕ್ಕ|short ಪ್ರಯಾಣಕ್ಕೂ. ನಿಮ್ಮನ್ನು ಕಾಪಾಡೋದು ಏನು?
ಒಂದು ಚಿಕ್ಕ *ಗೋಲಿ,|ball ಮತ್ತು ಒಂದು ಕೊಕ್ಕೆ!
"""
META = """
How does a seat belt know when to lock? | Slow, it lets go. Fast, it locks. Inside every seat belt a little metal ball is waiting to save you.
सीट बेल्ट को कैसे पता कि कब अटकना है? | धीरे खींचो तो छोड़ती है, झटके से खींचो तो अटक जाती है। हर बेल्ट के अंदर एक छोटी गोली तुम्हें बचाने को तैयार है।
సీట్ బెల్ట్‌కి ఎప్పుడు బిగుసుకోవాలో ఎలా తెలుసు? | నెమ్మదిగా లాగితే వదులుతుంది, గట్టిగా లాగితే బిగుసుకుంటుంది. ప్రతి బెల్ట్ లోపల ఒక చిన్న గోళీ కాపాడటానికి సిద్ధంగా ఉంటుంది.
ಸೀಟ್ ಬೆಲ್ಟ್‌ಗೆ ಯಾವಾಗ ಲಾಕ್ ಆಗಬೇಕು ಅಂತ ಹೇಗೆ ಗೊತ್ತು? | ನಿಧಾನವಾಗಿ ಎಳೆದರೆ ಬಿಡುತ್ತೆ, ಜೋರಾಗಿ ಎಳೆದರೆ ಲಾಕ್. ಪ್ರತಿ ಬೆಲ್ಟ್ ಒಳಗೆ ಒಂದು ಚಿಕ್ಕ ಗೋಲಿ ಕಾಪಾಡೋಕೆ ಕಾಯ್ತಿದೆ.
#seatbelt #carsafety #engineering #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "ride:motor*.4 crash.stop:squeal crash.hand:thud reel:roll*.5 ball.stops:squeal*.6 lock.click:clank*1.3 again.back:roll*.4 again.safe:ding"))


def scene(m, g):
    Y = -7.5; Z = .08
    def seat(at=(0, 0, 0), run=None):       # the inside of a car, cut open: floor, seat, wheel, window
        q = m.thing(at); q.add(g.box(3.3, 1.5, .22, .06), "#3f7fa8", (.1, .1, .42)).add(g.box(.85, .9, .28, .10), "#59626d", (-.55, 0, .66)).add(g.box(.26, .9, 1.35, .10), "#59626d", (-1.02, 0, 1.25), rot=(0, -.16, 0)).add(g.box(.24, .6, .34, .09), "#59626d", (-1.15, 0, 2.08)).add(g.box(.10, 1.4, 1.1, .04), "#3f7fa8", (1.35, .1, .95)).add(g.box(.05, 1.4, 1.0, .02), "#a9dcf0", (1.12, .1, 1.95), rot=(0, -.45, 0)).add(g.box(.10, .10, 2.0, .03), "#3f7fa8", (-1.35, .55, 1.5)); [q.add(g.cyl(.38, .22, "y", 32), "#2f3136", (x, -.70, .40)).add(g.cyl(.2, .24, "y", 24), "#d3dade", (x, -.70, .40)) for x in (-1.25, 1.3)]; return q
    def belt(x=0, on=None, off=None, lean=0): return m.thing((0, 0, 0), on=on, off=off).add(g.tube([g.Vector(p) for p in ((-1.22, .22, 1.98), (-.62 + lean * .6, -.10, 1.62), (-.24 + lean, -.34, 1.30), (-.30 + lean * .5, -.42, .92))], .05, 8), "#33383f")
    def girl(): q = m.person("girl", (-.48, 0, .74), -.15, size=1.22); return q
    cam = ((-.05, 0, 1.35), 8.2, 4, 5)
    m.cut("come", "road", cam); seat(); girl().cheer("come.belt"); belt(on="come.belt-.2")
    m.cut("ride", "road", cam); s = seat(); q = girl().turn("ride.bends", (0, .35, -.15), 1.2).turn("ride.what", (0, 0, -.15), .8).shrug("ride.use"); belt(off="ride.bends+.4"); belt(on=None, off="ride.what+.3", lean=.32).vis[-1][0] = "ride.bends+.4"; belt().vis[-1][0] = "ride.what+.3"; m.flow("#ffffff", [((3, .9, 2.4), .5, 1), ((-3, .9, 2.4), .5, 1)], 20, "ride", None, .9, speed=2)
    def dog(at, turn=0): q = m.thing(at, (0, 0, turn)); q.add(g.ball(.28, (0, 0, .42), (1.5, .8, .85)), "#d9a35a").add(g.ball(.21, (.46, 0, .68)), "#d9a35a").add(g.ball(.10, (.66, 0, .63)), "#f3ead6").add(g.ball(.04, (.75, 0, .66), sub=2), "#1d1a1c"); [q.add(g.ball(.09, (.40, s * .17, .78), (.6, .5, 1.5), sub=2), "#8a5a34") for s in (-1, 1)]; [q.add(g.ball(.03, (.62, s * .10, .75), sub=2), "#1d1a1c") for s in (-1, 1)]; [q.add(g.rod((x, y, .35), (x, y, .02), .055, 8), "#d9a35a") for x in (-.25, .25) for y in (-.12, .12)]; t = q.sub((-.38, 0, .50)); t.add(g.rod((0, 0, 0), (-.25, 0, .25), .04, 8), "#8a5a34"); t.sway("z", .6, 4); return q
    m.cut("crash", "road", ((.45, 0, 1.3), 9.8, 4, 5)); seat().shake(.02, "crash.stop", "crash.now"); dog((3.6, -.4, Z), math.pi).go("crash.runs", (2.25, -.4, Z), .7); q = girl().turn("crash.stop-.1", (0, .30, -.15), .25).turn("crash.hand", (0, .05, -.15), .5); belt(off="crash.stop"); belt(lean=.22).vis[-1][0] = "crash.stop"; m.arrow("crash.hand-.2", (.75, -.8, 1.65), (-.6, 0, 0), "#59d06a")
    ZC = 2.0
    def reel(n=18, x=-.25): q = m.thing((x, Y, ZC)); q.add(g.gear(n, .52, .10, "y", hole=.08), "#e2b24a", smooth=False, kind="metal").add(g.cyl(.36, .34, "y", 44, at=(0, .22, 0)), "#33383f").add(g.ringm(.28, .22, .36, "y", 40, at=(0, .22, 0)), "#59626d").add(g.cyl(.07, .7, "y", 20), "#aab3ba", kind="metal").add(g.cyl(.04, .12, "y", 12, at=(.34, 0, 0)), "#d8452f"); return q
    def strap(x=-.25): return m.thing((x - .37, Y + .22, ZC)).add(g.box(.05, .32, 2.2, 0), "#33383f", (0, 0, 1.1), smooth=False)
    m.cut("how", "bench", ((-.1, Y, 1.95), 5.2, 14, 6)); r = reel(); strap(); r.turn("how.slow", (0, 1.4, 0), 1.3).turn("how.locks", (0, 1.55, 0), .12); m.arrow("how.slow", (-1.05, Y - .3, 2.2), (0, 0, .45), "#59d06a", off="how.fast"); m.arrow("how.fast", (-1.05, Y - .3, 2.0), (0, 0, .95), "#ff5a3a")
    m.cut("reel", "bench", ((-.1, Y, 1.95), 4.8, 22, 6)); r = reel(); strap(); r.sway("y", .9, .3); m.arrow("reel.wheel-.2", (-.25, Y - .5, 2.95), (0, 0, -.35), off="reel.spring-.2"); m.thing((-.25, Y - .16, ZC), on="reel.spring-.2").add(g.tube([g.Vector(((.06 + .022 * i / 2) * math.cos(i * .4), 0, (.06 + .022 * i / 2) * math.sin(i * .4))) for i in range(36)], .018, 6), "#59c8ff", kind="metal").sway("y", .5, .3)
    def cup(on=None): return m.thing((.62, Y, 1.42), on=on).add(g.lathe([(.05, 0), (.30, .09), (.32, .09), (.32, .04), (.06, -.06), (.05, 0)], "z", 36), "#59626d", kind="metal").add(g.cyl(.10, .16, "z", 20, at=(0, 0, -.14)), "#59626d")
    def ball(on=None): return m.thing((.62, Y, 1.58), on=on).add(g.ball(.15), "#c3ccd2", kind="metal")
    def hook(on=None): q = m.thing((1.02, Y, 1.76), (0, .0, 0), on=on); q.add(g.rod((0, 0, 0), (-.62, 0, .06), .035, 10), "#d8452f").add(g.rod((-.62, 0, .06), (-.72, 0, .22), .035, 10), "#d8452f").add(g.cyl(.06, .14, "y", 16), "#33383f"); return q
    cam2 = ((.15, Y, 1.9), 4.6, 6, 5)
    m.cut("teeth", "bench", cam2); reel(); strap(); m.arrow("teeth.teeth-.2", (-.25, Y - .4, 2.98), (0, 0, -.36), off="teeth.next"); cup("teeth.small-.3"); ball("teeth.ball-.3"); hook()
    m.cut("ball", "bench", cam2); reel().sway("y", .2, .5, None, "ball.stops"); strap(); cup(); ball().go("ball.rolls-.2", (.80, Y, 1.63), .35, "OUT"); hook().turn("ball.pushes", (0, .16, 0), .3); m.arrow("ball.forward-.3", (.35, Y - .4, 1.22), (.6, 0, 0)); m.arrow("ball.hook-.1", (.42, Y - .5, 1.45), (0, 0, .36), "#59d06a")
    m.cut("lock", "bench", ((0, Y, 1.92), 3.9, 6, 5)); r = reel().turn("lock.goes", (0, .18, 0), .4).shake(.02, "lock.click", "lock.wheel"); strap(); cup(); m.thing((.80, Y, 1.63)).add(g.ball(.15), "#c3ccd2", kind="metal"); h = hook(); h.rot0 = g.Vector((0, .10, 0)); h.turn("lock.click-.12", (0, .22, 0), .12); h.go("lock.goes", (.90, Y, 1.75), .3); m.burst("#ffe14a", (.28, Y - .3, 1.98), "lock.click", 26, 1.6, .5, 0)
    m.cut("again", "road", ((.45, 0, 1.3), 9.8, 4, 5)); seat(); girl().turn("again.soft", (0, .30, -.15), .8).cheer("again.safe"); belt(off="again.soft+.3"); belt(lean=.26).vis[-1][0] = "again.soft+.3"; dog((2.3, -.4, Z), math.pi).bob("z", .10, 2.2, "again.dog")
    m.cut("end", "road", ((0, 0, 1.0), 10.5, 4, 5)); m.prop("car", (-3.2, 0, .1)).go("end", (.4, 0, .1), 2.6)
    m.cut("end2", "bench", cam2); reel().sway("y", .3, .4); strap(); cup(); ball().bob("x", .10, .7); hook().sway("y", .06, .7)
