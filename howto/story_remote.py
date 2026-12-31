"""The remote control: a light that nobody sees."""
from topic import *
EN = """
come| Come, let's build a *remote control!
sofa| Raju is on the bed, and the TV is *loud. Click, it is *quiet! But no wire, and nothing flew. Or did *it?
phone| Look at the remote through a phone *camera. There, a light! Your eyes just *cannot see it.
light| It is *infrared, a kind of light below red. *Snakes can sense it, you cannot.
torch| But how does a light say, make it *quiet? Like this. On, *off, on, on, *off. A secret blinking!
code| Every button has its *own pattern. One for loud, one for quiet, one for *every channel.
chip| Press, and a small *chip blinks the pattern, so fast that it is over in a *blink of your eye.
eye| In the TV sits a tiny *eye. It reads the blinks, and does what they *say.
block| So if grandpa stands *between, nothing works! But light *bounces. Aim at the wall, and click! ~.45
end| So a remote is not magic. What is it? ~.1
end2| Just a *torch, that blinks a secret.
"""
HI = """
[excited] आओ, आज *रिमोट|remote बनाते हैं!
राजू बिस्तर पर है, और टीवी बहुत *तेज़|loud है। क्लिक, और टीवी *चुप!|quiet न कोई तार, न कुछ उड़ा। या उड़ा *था?|it
रिमोट को फ़ोन के *कैमरे|camera से देखो। वो रही रोशनी! बस तुम्हारी आँखें उसे देख *नहीं|cannot सकतीं।
[curious] ये *इन्फ्रारेड|infrared है, लाल से भी नीचे की रोशनी। *साँप|snakes इसे महसूस कर सकते हैं, तुम नहीं।
पर रोशनी कैसे कहे, आवाज़ *बंद|quiet करो? ऐसे। जलो, *बुझो,|off जलो, जलो, बुझो। एक गुप्त टिमटिमाहट!
हर बटन का *अपना|own इशारा है। एक तेज़ का, एक चुप का, और *हर|every चैनल का एक।
बटन दबाओ, और एक छोटी *चिप|chip वो इशारा टिमटिमाती है, इतनी तेज़ कि *पलक|blink झपकते ही ख़त्म।
टीवी में एक नन्ही *आँख|eye बैठी है। वो टिमटिमाहट पढ़ती है, और जो वो *कहे|say वही करती है।
तो दादाजी *बीच|between में खड़े हों, तो कुछ नहीं होता! पर रोशनी *उछलती|bounces है। दीवार पर निशाना लगाओ, और क्लिक!
तो रिमोट कोई जादू नहीं। फिर है क्या?
बस एक *टॉर्च,|torch जो गुप्त इशारे टिमटिमाती है!
"""
TE = """
రండి, ఈరోజు *రిమోట్|remote తయారు చేద్దాం!
రాజు మంచం మీద ఉన్నాడు, టీవీ చాలా *గట్టిగా|loud ఉంది. క్లిక్, టీవీ *నిశ్శబ్దం!|quiet వైరు లేదు, ఏదీ ఎగరలేదు. లేక *ఎగిరిందా?|it
రిమోట్‌ని ఫోన్ *కెమెరాతో|camera చూడండి. అదిగో వెలుగు! మీ కళ్ళకి మాత్రం అది *కనిపించదు.|cannot
ఇది *ఇన్‌ఫ్రారెడ్,|infrared ఎరుపు కన్నా కింది వెలుగు. *పాములు|snakes గుర్తించగలవు, మీరు కాదు.
మరి వెలుగు శబ్దం *ఆపు|quiet అని ఎలా చెబుతుంది? ఇలా. వెలుగు, *ఆరు,|off వెలుగు, వెలుగు, ఆరు. ఒక రహస్య మెరుపు!
ప్రతి బటన్‌కి *సొంత|own గుర్తు ఉంది. ఒకటి గట్టిగా, ఒకటి నిశ్శబ్దం, *ప్రతి|every ఛానెల్‌కి ఒకటి.
నొక్కగానే ఒక చిన్న *చిప్|chip ఆ గుర్తుని మెరిపిస్తుంది, మీరు *రెప్ప|blink వేసేలోపే అయిపోతుంది.
టీవీలో ఒక చిన్న *కన్ను|eye ఉంది. అది మెరుపులని చదివి, అవి *చెప్పింది|say చేస్తుంది.
అందుకే తాతయ్య *మధ్యలో|between నిలబడితే ఏమీ జరగదు! కానీ వెలుగు *ఎగురుతుంది.|bounces గోడ వైపు గురిపెట్టి, క్లిక్!
అంటే రిమోట్ మాయ కాదు. మరి ఏంటి?
కేవలం ఒక *టార్చ్,|torch రహస్యంగా మెరిసేది!
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು *ರಿಮೋಟ್|remote ಮಾಡೋಣ!
ರಾಜು ಮಂಚದ ಮೇಲಿದ್ದಾನೆ, ಟಿವಿ ತುಂಬಾ *ಜೋರು.|loud ಕ್ಲಿಕ್, ಟಿವಿ *ಸುಮ್ಮನಾಯ್ತು!|quiet ವೈರ್ ಇಲ್ಲ, ಏನೂ ಹಾರಲಿಲ್ಲ. ಅಥವಾ *ಹಾರಿತಾ?|it
ರಿಮೋಟ್ ಅನ್ನು ಫೋನ್ *ಕ್ಯಾಮೆರಾದಲ್ಲಿ|camera ನೋಡಿ. ಅಲ್ಲಿದೆ ಬೆಳಕು! ನಿಮ್ಮ ಕಣ್ಣಿಗೆ ಮಾತ್ರ ಅದು *ಕಾಣಲ್ಲ.|cannot
ಇದು *ಇನ್‌ಫ್ರಾರೆಡ್,|infrared ಕೆಂಪಿಗಿಂತ ಕೆಳಗಿನ ಬೆಳಕು. *ಹಾವುಗಳು|snakes ಗುರುತಿಸ್ತವೆ, ನೀವು ಅಲ್ಲ.
ಆದರೆ ಬೆಳಕು ಶಬ್ದ *ನಿಲ್ಲಿಸು|quiet ಅಂತ ಹೇಗೆ ಹೇಳುತ್ತೆ? ಹೀಗೆ. ಬೆಳಗು, *ಆರು,|off ಬೆಳಗು, ಬೆಳಗು, ಆರು. ಒಂದು ಗುಟ್ಟಿನ ಮಿನುಗು!
ಪ್ರತಿ ಬಟನ್‌ಗೂ *ತನ್ನದೇ|own ಗುರುತು ಇದೆ. ಒಂದು ಜೋರಿಗೆ, ಒಂದು ಸುಮ್ಮನಿರೋಕೆ, *ಪ್ರತಿ|every ಚಾನೆಲ್‌ಗೂ ಒಂದು.
ಒತ್ತಿದರೆ ಒಂದು ಚಿಕ್ಕ *ಚಿಪ್|chip ಆ ಗುರುತನ್ನು ಮಿನುಗಿಸುತ್ತೆ, ನೀವು *ರೆಪ್ಪೆ|blink ಮಿಟುಕಿಸೋದರಲ್ಲಿ ಮುಗಿಯುತ್ತೆ.
ಟಿವಿಯಲ್ಲಿ ಒಂದು ಪುಟ್ಟ *ಕಣ್ಣು|eye ಇದೆ. ಅದು ಮಿನುಗನ್ನು ಓದಿ, ಅದು *ಹೇಳಿದ್ದನ್ನು|say ಮಾಡುತ್ತೆ.
ಹಾಗಾಗಿ ಅಜ್ಜ *ಮಧ್ಯೆ|between ನಿಂತರೆ ಏನೂ ಆಗಲ್ಲ! ಆದರೆ ಬೆಳಕು *ಪುಟಿಯುತ್ತೆ.|bounces ಗೋಡೆಗೆ ಗುರಿಯಿಟ್ಟು, ಕ್ಲಿಕ್!
ಅಂದರೆ ರಿಮೋಟ್ ಮಾಯೆ ಅಲ್ಲ. ಮತ್ತೇನು?
ಬರೀ ಒಂದು *ಟಾರ್ಚ್,|torch ಗುಟ್ಟಾಗಿ ಮಿನುಗೋದು!
"""
META = """
The light your remote hides from you | Nothing flies from the remote, or does it? Look through a phone camera and see the secret blinking that tells the TV what to do.
रिमोट की छुपी हुई रोशनी | रिमोट से कुछ नहीं निकलता, या निकलता है? फ़ोन के कैमरे से देखो वो गुप्त टिमटिमाहट जो टीवी को बताती है क्या करना है।
రిమోట్ దాచిన వెలుగు | రిమోట్ నుంచి ఏదీ రాదు, లేక వస్తుందా? ఫోన్ కెమెరాతో చూడండి, టీవీకి ఏం చేయాలో చెప్పే రహస్య మెరుపు.
ರಿಮೋಟ್ ಬಚ್ಚಿಟ್ಟ ಬೆಳಕು | ರಿಮೋಟ್‌ನಿಂದ ಏನೂ ಬರಲ್ಲ, ಅಥವಾ ಬರುತ್ತಾ? ಫೋನ್ ಕ್ಯಾಮೆರಾದಲ್ಲಿ ನೋಡಿ, ಟಿವಿಗೆ ಏನು ಮಾಡಬೇಕು ಅಂತ ಹೇಳೋ ಗುಟ್ಟಿನ ಮಿನುಗು.
#remote #infrared #tv #science
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "sofa.loud:crowd*.6 sofa.click:click*1.2 phone.light:ding torch.on:click torch.off:click torch.on#1:click torch.on#2:click torch.off#1:click chip.press:click chip.blinks:buzz*.4 eye.reads:beep*.6 block.click:click*1.2 end2.blinks:beep*.4"))


def scene(m, g):
    Y = -7.5; F = .34; E = lambda c, k=1.1: g.mat(c, glow=k); IR = "#c87aff"
    def remote(at, rot=(0, 0, 0), k=1.0, on=None, c="#2b2f36"):      # lies along x, its light at the right end
        q = m.thing(at, rot, on=on); q.add(g.box(1.5, .50, .16, .05), c); [q.add(g.cyl(.055, .06, "z", 18, at=(-.52 + .17 * i, -.13 + .13 * j, .09)), ("#e8462f" if (i, j) == (5, 1) else "#59d06a" if i == 4 else "#cfd6da")) for i in range(6) for j in range(3)]; q.add(g.ball(.09, (.77, 0, 0), sq=(1.2, 1, 1)), "#6b5a80"); q.zoom = (k,) * 3; return q
    def tv(at=(1.0, Y + .8, F), loud=None, on=None):
        q = m.thing(at, (0, 0, -.35)); q.add(g.box(1.35, .5, .55, .02), "#8a5a34", (0, 0, .28), kind="wood").add(g.box(1.5, .10, .95, .03), "#23262b", (0, 0, 1.08)).add(g.box(1.38, .02, .80, 0), E("#7fd2ff", .95), (0, -.06, 1.10), smooth=False).add(g.ball(.17, (-.25, -.08, 1.15), (1, .2, 1)), E("#ffb02a", .95)).add(g.box(.34, .02, .30, 0), E("#d8452f", .95), (-.25, -.08, .86), smooth=False).add(g.ball(.03, (.55, -.07, .65), sub=2), E("#ff4a3c", 1.2)); return q
    def noise(on=None, off=None): [m.thing((.55 + .3 * i, Y + .2, F + 1.75), on=on, off=off).add(g.box(.16, .04, .05, 0), E("#ffe14a", 1.1), (0, 0, 0), (0, -.9 + .9 * i, 0), smooth=False).shake(.05) for i in range(3)]
    def bedroom(): m.prop("bed", (-1.15, Y + .3, F), (0, 0, 0)); tv()
    m.cut("come", "bench", ((0, Y, 1.95), 5.6, 0, 16)); r = remote((.25, Y, 1.75), (.9, -.25, .25), 1.15); r.turn("come.build", (1.1, -.1, -.1), .7); m.person("raju", (-1.2, -6.7, .95), -.6, stand=.95).cheer("come.remote")
    rc = ((.0, Y, 1.55), 7.6, 0, 6); hand = (-.52, Y - .35, F + 1.22)
    def raju(line): q = m.person("raju", (-1.15, Y - .05, F + .48), 0, size=1.1); q.arms(line, None, -.35); return q
    m.cut("sofa", "room", rc, window=False); bedroom(); raju("sofa").shrug("sofa.but"); remote(hand, (.9, 0, 0), k=.34, c="#5fa8e8"); noise(off="sofa.click"); m.arrow("sofa.flew", (-.2, Y - .6, F + 1.6), (.7, 0, 0), off="sofa.or")
    m.cut("phone", "bench", ((0, Y, 2.0), 5.0, 0, 6)); remote((-.55, Y + .35, 1.75), (.5, 0, 0), .75); ph = m.thing((1.4, Y - .4, 1.45), (0, 0, 0)); ph.add(g.box(.95, .07, 1.5, .06), "#23262b", (0, 0, .62)).add(g.box(.84, .01, 1.34, 0), E("#cfe6ea", .75), (0, -.04, .62), smooth=False); ph.go("phone.through-.3", (.42, Y - .4, 1.32), .7)
    s = m.thing((.30, Y - .5, 1.98), on="phone.camera"); s.add(g.box(.62, .02, .22, .02), "#2b2f36", (-.10, 0, 0)).add(g.ball(.05, (.24, -.01, 0), (1, .4, 1)), "#6b5a80"); [s.add(g.ball(.03, (-.3 + .1 * i, -.02, 0), (1, .4, 1), sub=2), "#cfd6da") for i in range(5)]
    for a, b in (("light-.2", "light+.25"), ("light+.45", "your"), ("eyes", None)): m.thing((.56, Y - .54, 1.98), on=f"phone.{a}", off=b and f"phone.{b}").add(g.ball(.13, sq=(1, .4, 1)), E(IR, 1.6)).add(g.ball(.06, (0, -.03, 0), (1, .4, 1)), E("#ffffff", 1.6))
    m.cut("light", "bench", ((0, Y, 2.0), 5.6, 0, 4)); m.sky("#1d2748", Y + .8); cs = ("#5a5ad8", "#3f9fe8", "#59d06a", "#ffe14a", "#ffa02a", "#ff4a3c"); [m.thing((1.05 - .30 * i, Y, 2.5)).add(g.box(.29, .1, .75, 0), E(c, 1.0), smooth=False) for i, c in enumerate(cs)]; b = m.thing((-.90, Y, 2.5), on="light.infrared-.3").add(g.box(.45, .1, .75, 0), E("#7a3aa8", .8), smooth=False); m.arrow("light.below-.2", (-.92, Y - .3, 1.62), (0, 0, .40))
    sn = m.thing((.55, Y - .1, 1.30), on="light.snakes-.3"); sn.add(g.tube([g.Vector((-.55 + .07 * i, 0, .10 + .09 * math.sin(i * .9))) for i in range(15)], .075, 12), "#4a9a45").add(g.ball(.13, (-.60, 0, .20), (1.3, 1, .8)), "#4a9a45").add(g.ball(.03, (-.66, -.10, .26), sub=2), "#ffe14a").add(g.rod((-.75, 0, .18), (-.92, 0, .16), .012, 6), "#ff4a3c"); sn.bob("x", .06, .7)
    m.cut("torch", "bench", ((0, Y, 1.95), 5.6, 0, 6)); m.night("torch.like-.3"); t = m.thing((-.75, Y, 1.75)); t.add(g.cyl(.13, .75, "x", 28), "#d8452f").add(g.cyl(.15, .25, "x", 32, r2=.26, at=(.48, 0, 0)), "#59626d").add(g.cyl(.24, .02, "x", 32, at=(.61, 0, 0)), "#dfe6e4")
    for i, (a, b) in enumerate((("on", "off"), ("on#1", "on#1+.22"), ("on#2", "off#1"))):
        c = m.thing((-.12, Y, 1.75), on=f"torch.{a}-.1", off=f"torch.{b}-.1"); c.add(g.cyl(.24, 1.6, "x", 36, r2=.55, at=(.8, 0, 0)), E("#fff3a0", 1.0), ink=False).add(g.ball(.2, (0, 0, 0), (.4, 1, 1)), E("#ffffff", 1.5))
        m.thing((-.5 + .5 * i, Y - .5, 2.75), on=f"torch.{a}-.1").add(g.box(.34 if i != 1 else .16, .05, .14, .02), E("#ffe14a", 1.2))
    pats = ((1, 0, 1, 1, 0, 1), (1, 1, 0, 0, 1, 0), (0, 1, 0, 1, 1, 1))
    m.cut("code", "bench", ((0.02, Y, 2.0), 6.4, 0, 4)); m.sky("#1d2748", Y + .8)
    for j, (p, c, w) in enumerate(zip(pats, ("#e8462f", "#59d06a", "#4a8fff"), ("loud-.3", "quiet-.3", "channel-.4"))): z = 2.75 - .55 * j; m.thing((-.98, Y, z)).add(g.cyl(.19, .12, "y", 32), c); [m.thing((-.52 + .32 * i, Y, z), on=f"code.{w}+{.07 * i:.2f}").add(g.box(.27, .08, .27 if b else .07, .02), E("#ffe14a", 1.15) if b else "#59626d", (0, 0, 0 if b else -.10)) for i, b in enumerate(p)]
    m.cut("chip", "bench", ((.05, Y, 1.85), 5.0, 0, 26)); q = m.thing((0, Y, 1.35)); q.add(g.box(2.1, 1.0, .10, .04), "#2b2f36").add(g.box(1.95, .86, .04, .01), "#2f7a4a", (0, 0, .06)); m.prop("chip", (-.05, Y, 1.48), k=.75); b = m.thing((-.75, Y, 1.47)); b.add(g.cyl(.18, .16, "z", 28), "#e8462f"); b.go("chip.press-.1", (-.75, Y, 1.41), .12).go("chip.press+.4", (-.75, Y, 1.47), .15);
    m.flow("#ffe14a", [((-.7, Y - .1, 1.52), .03, 1), ((.0, Y - .1, 1.56), .03, 1), ((.9, Y, 1.55), .03, 1)], 18, "chip.small", None, 1.1, speed=2); d = m.thing((1.02, Y, 1.50)); d.add(g.ball(.13, sq=(1.2, 1, 1)), "#6b5a80"); [d.paint(f"chip.blinks+{.12 * i:.2f}", E(IR, 1.6) if i % 2 == 0 else "#6b5a80") for i in range(22)]
    m.cut("eye", "bench", ((0, Y, 1.95), 5.2, 0, 4)); q = m.thing((.35, Y + .1, 2.1)); q.add(g.box(1.7, .16, 1.5, .04), "#23262b").add(g.box(1.55, .02, 1.05, 0), E("#7fd2ff", .9), (0, -.09, .15), smooth=False).add(g.cyl(.13, .06, "y", 28, at=(-.35, -.10, -.56)), "#5a2a2a"); m.arrow("eye.eye-.3", (-.55, Y - .4, 1.18), (.38, 0, .26)); m.flow(IR, [((-1.5, Y - .7, 1.55), .03, 1), ((.0, Y - .1, 1.54), .03, 1)], 9, "eye.reads-.3", None, 1.4, speed=2)
    for i in range(5): v = m.thing((.05 + .18 * i, Y - .1, 2.0)); v.add(g.box(.12, .03, .14 + .08 * i, 0), E("#ffe14a", 1.1), (0, 0, .07 + .04 * i), smooth=False); v.paint(f"eye.does+{.15 * (4 - i):.2f}", "#3f6f8a")
    m.cut("block", "room", rc, window=False); bedroom(); raju("block").shrug("block.nothing").cheer("block.click"); r = remote(hand, (.9, 0, 0), k=.34, c="#5fa8e8"); r.turn("block.aim-.1", (.9, -.75, 0), .4); w = m.person("grandpa", (.22, Y - .1, F), 2.6, size=1.35); noise(off="block.click+.1")
    m.flow(IR, [((-.32, Y - .4, F + 1.22), .02, 1), ((.12, Y - .4, F + 1.22), .02, 1)], 8, "block", "block.but", 1.4); m.flow(IR, [((-.35, Y - .4, F + 1.35), .02, 1), ((.3, Y + .1, 3.35), .02, 1), ((.9, Y + .3, F + 1.1), .02, 1)], 34, "block.bounces-.2", None, 1.4, speed=2)
    m.cut("end", "room", rc, window=False); bedroom(); raju("end"); remote(hand, (.9, 0, 0), k=.34, c="#5fa8e8"); m.flow(IR, [((-.32, Y - .4, F + 1.22), .02, 1), ((.85, Y + .3, F + 1.1), .02, 1)], 18, "end", None, 1.4, speed=2)
    m.cut("end2", "bench", ((.1, Y, 1.9), 5.4, 0, 14)); r = remote((-.35, Y, 1.75), (.7, 0, 0), 1.0); [m.thing((.55, Y, 1.75), on=f"end2.{a}", off=b and f"end2.{b}").add(g.ball(.17), E(IR, 1.6)) for a, b in (("torch-.2", "torch+.2"), ("that", "blinks"), ("blinks+.2", "secret"), ("secret+.2", None))]
