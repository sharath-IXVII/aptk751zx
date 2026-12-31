"""The air cooler: a hot afternoon, and grandpa's wet towel."""
from topic import *
EN = """
come| Come, let's build an air *cooler!
hot| It is a terribly *hot afternoon. Grandpa turns on the fan. But it only blows *hot air at him!
towel| Then he puts a wet *towel on his head. Ah, that feels *cold! But why?
water| Water is made of tiny drops that want to *fly away. To fly, each one needs *heat. So it takes the heat *with it!
box| So Raju takes a big *box, and fills its walls with dry *grass.
pump| A small *pump lifts water to the top, and it runs *down through the grass.
fan| Now a *fan pulls hot air through the wet grass. The water flies away, takes the heat, and the air comes out *cool! ~.4
open| But keep a *window open! Wet air must leave, or the water cannot *fly any more.
again| Same afternoon, same heat. But now grandpa is *sleeping! ~.45
end| Your *sweat cools you just like this. And what is the secret? ~.1
end2| Just *water, that takes the heat away.
"""
HI = """
[excited] आओ, आज एयर *कूलर|cooler बनाते हैं!
बहुत ही *गरम|hot दोपहर है। दादाजी पंखा चलाते हैं। पर वो तो बस *गरम हवा फेंकता है!
फिर वो सिर पर गीला *तौलिया|towel रखते हैं। आह, कितना *ठंडा|cold लगता है! पर क्यों?
[curious] पानी की नन्ही बूँदें *उड़ना|fly चाहती हैं। उड़ने के लिए हर एक को *गर्मी|heat चाहिए। तो वो गर्मी अपने *साथ|with ले जाती हैं!
तो राजू एक बड़ा *डिब्बा|box लेता है, और उसकी दीवारों में सूखी *घास|grass भरता है।
एक छोटा *पंप|pump पानी को ऊपर चढ़ाता है, और वो घास से होकर *नीचे|down बहता है।
[excited] अब *पंखा|fan गरम हवा को गीली घास से खींचता है। पानी उड़ता है, गर्मी ले जाता है, और हवा *ठंडी|cool निकलती है!
पर एक *खिड़की|window खुली रखना! नम हवा बाहर जानी चाहिए, वरना पानी और *उड़|fly नहीं पाएगा।
वही दोपहर, वही गर्मी। पर अब दादाजी *सो|sleeping रहे हैं!
तुम्हारा *पसीना|sweat भी तुम्हें ऐसे ही ठंडा करता है। और इसका राज़ क्या है?
बस *पानी,|water जो गर्मी को साथ ले जाता है!
"""
TE = """
రండి, ఈరోజు ఎయిర్ *కూలర్|cooler తయారు చేద్దాం!
చాలా *వేడి|hot మధ్యాహ్నం. తాతయ్య ఫ్యాన్ వేశారు. కానీ అది *వేడి గాలినే విసురుతోంది!
అప్పుడు తల మీద తడి *తువ్వాలు|towel వేసుకున్నారు. ఆహా, ఎంత *చల్లగా|cold ఉందో! కానీ ఎందుకు?
నీటిలోని చిన్న చుక్కలు *ఎగిరిపోవాలనుకుంటాయి.|fly ఎగరడానికి ఒక్కోదానికి *వేడి|heat కావాలి. అందుకే వేడిని *తమతో|with తీసుకెళ్తాయి!
అందుకే రాజు ఒక పెద్ద *పెట్టె|box తీసుకుని, గోడల్లో ఎండు *గడ్డి|grass నింపాడు.
ఒక చిన్న *పంపు|pump నీటిని పైకి ఎత్తుతుంది, అది గడ్డి గుండా *కిందికి|down పారుతుంది.
ఇప్పుడు *ఫ్యాన్|fan వేడి గాలిని తడి గడ్డి గుండా లాగుతుంది. నీరు ఎగిరిపోతూ వేడిని తీసుకెళ్తుంది, గాలి *చల్లగా|cool వస్తుంది!
కానీ ఒక *కిటికీ|window తెరిచి ఉంచండి! తడి గాలి బయటికి పోవాలి, లేదంటే నీరు ఇక *ఎగరలేదు.|fly
అదే మధ్యాహ్నం, అదే వేడి. కానీ ఇప్పుడు తాతయ్య *నిద్రపోతున్నారు!|sleeping
మీ *చెమట|sweat కూడా మిమ్మల్ని ఇలాగే చల్లబరుస్తుంది. మరి దీని రహస్యం ఏంటి?
కేవలం వేడిని తీసుకెళ్ళే *నీరు!|water
"""
KN = """
ಬನ್ನಿ, ಇವತ್ತು ಏರ್ *ಕೂಲರ್|cooler ಮಾಡೋಣ!
ತುಂಬಾ *ಬಿಸಿ|hot ಮಧ್ಯಾಹ್ನ. ಅಜ್ಜ ಫ್ಯಾನ್ ಹಾಕ್ತಾರೆ. ಆದರೆ ಅದು *ಬಿಸಿ ಗಾಳಿನೇ ಬೀಸುತ್ತೆ!
ಆಗ ತಲೆ ಮೇಲೆ ಒದ್ದೆ *ಟವೆಲ್|towel ಹಾಕೋತಾರೆ. ಆಹಾ, ಎಷ್ಟು *ತಂಪು!|cold ಆದರೆ ಯಾಕೆ?
ನೀರಿನ ಚಿಕ್ಕ ಹನಿಗಳು *ಹಾರಿಹೋಗೋಕೆ|fly ಬಯಸ್ತವೆ. ಹಾರೋಕೆ ಒಂದೊಂದಕ್ಕೂ *ಬಿಸಿ|heat ಬೇಕು. ಹಾಗಾಗಿ ಬಿಸಿಯನ್ನು *ಜೊತೆಗೆ|with ತಗೊಂಡು ಹೋಗ್ತವೆ!
ಹಾಗಾಗಿ ರಾಜು ಒಂದು ದೊಡ್ಡ *ಪೆಟ್ಟಿಗೆ|box ತಗೊಂಡು, ಗೋಡೆಗಳಲ್ಲಿ ಒಣ *ಹುಲ್ಲು|grass ತುಂಬ್ತಾನೆ.
ಒಂದು ಚಿಕ್ಕ *ಪಂಪ್|pump ನೀರನ್ನು ಮೇಲೆ ಎತ್ತುತ್ತೆ, ಅದು ಹುಲ್ಲಿನ ಮೂಲಕ *ಕೆಳಗೆ|down ಹರಿಯುತ್ತೆ.
ಈಗ *ಫ್ಯಾನ್|fan ಬಿಸಿ ಗಾಳಿಯನ್ನು ಒದ್ದೆ ಹುಲ್ಲಿನ ಮೂಲಕ ಎಳೆಯುತ್ತೆ. ನೀರು ಹಾರಿ ಬಿಸಿ ತಗೊಂಡು ಹೋಗುತ್ತೆ, ಗಾಳಿ *ತಂಪಾಗಿ|cool ಬರುತ್ತೆ!
ಆದರೆ ಒಂದು *ಕಿಟಕಿ|window ತೆರೆದಿಡಿ! ಒದ್ದೆ ಗಾಳಿ ಹೊರಗೆ ಹೋಗಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ ನೀರು ಇನ್ನು *ಹಾರಲ್ಲ.|fly
ಅದೇ ಮಧ್ಯಾಹ್ನ, ಅದೇ ಬಿಸಿಲು. ಆದರೆ ಈಗ ಅಜ್ಜ *ನಿದ್ದೆ|sleeping ಮಾಡ್ತಿದ್ದಾರೆ!
ನಿಮ್ಮ *ಬೆವರು|sweat ಕೂಡ ಹೀಗೇ ತಂಪು ಮಾಡುತ್ತೆ. ಇದರ ಗುಟ್ಟು ಏನು?
ಬರೀ ಬಿಸಿಯನ್ನು ತಗೊಂಡು ಹೋಗೋ *ನೀರು!|water
"""
META = """
Why does wet grass make cold air? | Grandpa cannot sleep in the heat. Raju builds an air cooler from a box, dry grass, water and a fan. Water flies away and takes the heat with it.
गीली घास से ठंडी हवा कैसे? | गर्मी में दादाजी सो नहीं पाते। राजू डिब्बे, घास, पानी और पंखे से कूलर बनाता है। पानी उड़ता है और गर्मी साथ ले जाता है।
తడి గడ్డితో చల్లటి గాలి ఎలా? | వేడికి తాతయ్యకి నిద్ర పట్టడం లేదు. రాజు పెట్టె, గడ్డి, నీరు, ఫ్యాన్‌తో కూలర్ చేశాడు. నీరు ఎగిరి వేడిని తీసుకెళ్తుంది.
ಒದ್ದೆ ಹುಲ್ಲಿನಿಂದ ತಂಪು ಗಾಳಿ ಹೇಗೆ? | ಬಿಸಿಲಿಗೆ ಅಜ್ಜನಿಗೆ ನಿದ್ದೆ ಬರಲ್ಲ. ರಾಜು ಪೆಟ್ಟಿಗೆ, ಹುಲ್ಲು, ನೀರು, ಫ್ಯಾನ್‌ನಿಂದ ಕೂಲರ್ ಮಾಡಿದ. ನೀರು ಹಾರಿ ಬಿಸಿ ತಗೊಂಡು ಹೋಗುತ್ತೆ.
#aircooler #summer #science #evaporation
"""
globals().update(topic(__file__, EN, HI, TE, KN, META, "hot.fan:wind pump.lifts:water fan:motor again:wind*.6 open.open:squeal*.4"))


def scene(m, g):
    Y = -7.5; F = .34; R = g.random.Random(2)
    def fan(at, hz=3, r=.38, stand=True, **k):
        q = m.thing(at, **k); b = q.sub((0, 0, 0)); [b.add(g.box(r * .95, .05, r * .55, .04), "#3f7fa8", (r * .5 * math.cos(a), 0, r * .5 * math.sin(a)), rot=(.35, -a, 0)) for a in (0, 1.571, 3.142, 4.712)]; b.add(g.cyl(.07, .12, "y", 20), "#33383f"); b.spin("y", hz); q.add(g.ringm(r * 1.12, r * 1.05, .10, "y", 48), "#aab3ba", kind="metal")
        if stand: q.add(g.rod((0, .1, -r * 1.1), (0, .1, F - at[2] + .04), .03, 10), "#59626d").add(g.cyl(.24, .05, "z", 28, at=(0, .1, F - at[2] + .03)), "#59626d")
        return q
    def cooler(at, on=None, k=1.0, front=False):
        """Seen from the side: grass wall at the left, fan at the right."""
        q = m.thing(at, on=on); W, H, D = 1.5 * k, 1.5 * k, .8 * k; [q.add(g.box(W, D, .07, .01), "#4f8f9a", (0, 0, z), smooth=False) for z in (.04, H)]; q.add(g.box(W, .05, H, .01), "#7fb3bd", (0, D / 2, H / 2), smooth=False); [q.add(g.box(.07, .07, H, .01), "#4f8f9a", (x, y, H / 2), smooth=False) for x in (-W / 2, W / 2) for y in (-D / 2, D / 2)]; return q
    def grass(at, on=None, wet=False, k=1.0):
        q = m.thing(at, on=on); b = g.bmesh.new()
        for i in range(150): z = R.uniform(.08, 1.4) * k; c = g.Vector((R.uniform(-.10, .10) * k, R.uniform(-.38, .3) * k, z)); d = g.Vector((R.gauss(0, .7), R.gauss(0, .4), R.gauss(0, 1))).normalized() * .12 * k; g.rod(tuple(c - d), tuple(c + d), .016 * k, 5, b)
        q.add(b, "#b99a45" if wet else "#e2b64c").add(g.box(.16 * k, .62 * k, 1.36 * k, .02), "#8f7a35" if wet else "#c9983a", (0, .06, .74 * k)); return q
    m.cut("come", "room", ((0, Y, 1.55), 7.4, 10, 6)); cooler((.25, Y, F)); grass((-.45, Y, F)); fan((.85, Y, F + .85), stand=False).rot0 = g.Vector((0, 0, 1.1)); m.person("raju", (-1.25, Y, F), -.5, size=1.2).cheer("come.cooler")
    m.cut("hot", "room", ((0, Y, 1.6), 7.6, 4, 5)); m.person("grandpa", (-.75, Y, F), -.3, size=1.35).shrug("hot.hot#1"); f = fan((1.0, Y, 1.35), on="hot.fan-.2"); f.rot0 = g.Vector((0, 0, 1.1)); m.flow("#ff8a3a", [((.85, Y - .1, 1.4), .3, 1.2), ((.1, Y - .1, 1.4), .4, 1.0), ((-.9, Y - .1, 1.4), .5, .9)], 50, "hot.blows-.2", None, 1.2)
    m.cloud("#ff8a3a", (0, Y + .3, 2.2), (1.6, .2, 1.0), 30, "hot", None, .8, .2, .4)
    m.cut("towel", "room", ((-.1, Y, 1.55), 5.6, 4, 5)); m.person("grandpa", (-.1, Y, F), -.5, size=1.5).cheer("towel.ah"); t = m.thing((-.12, Y, F + 1.80), rot=(0, 0, -.5), on="towel.towel-.3").add(g.ball(.44, (0, 0, -.02), (1.0, 1.0, .62)), "#7fc3cf"); [t.add(g.box(.34, .05, .55, .02), "#7fc3cf", (-.02, s * .42, -.28)) for s in (-1, 1)]; m.cloud("#59c8ff", (-.1, Y - .45, F + 1.6), (.4, .1, .4), 26, "towel.cold-.2", None, 1.0, .06)
    m.cut("water", "bench", ((0, Y, 1.9), 4.9, 4, 4)); m.thing((0, Y, 1.2)).add(g.box(2.0, .7, .30, .10), "#c98a6a", (0, 0, .13)).add(g.box(1.9, .6, .10, .04), "#3f9fd8", (0, -.05, .32))
    for i in range(12):
        x = -.85 + .155 * i; q = m.thing((x, Y - .30 + .08 * (i % 3), 1.60)); q.add(g.ball(.075, sub=3), "#59c8ff").bob("x", .02, 1.3 + .1 * (i % 4)); r = "water.fly" if i % 3 == 0 else "water.heat" if i % 3 == 1 else "water.with"; q.go(r + f"+{.1 * (i % 4):.1f}", (x + .1 * (i % 3 - 1), Y - .3, 3.6), 2.8, "IN")
        h = m.thing((x, Y - .42 + .08 * (i % 3), 1.42), on=r + "-.4").add(g.ball(.055, sub=2), g.mat("#ff7a2a", glow=1.2)); h.go(r + "-.3", (x, Y - .42, 1.60), .3).go(r + f"+{.1 * (i % 4):.1f}", (x + .1 * (i % 3 - 1), Y - .42, 3.6), 2.8, "IN")
    m.cut("box", "room", ((-.2, Y, 1.5), 7.4, 10, 6)); cooler((.1, Y, F), on="box.box-.3"); grass((-.62, Y - .02, F), on="box.grass-.3"); m.person("raju", (-1.25, Y - .2, F), -.4, size=1.2).arms("box.takes", "box.grass+.3", .1).cheer("box.grass")
    m.cut("pump", "room", ((0, Y, 1.35), 5.2, 10, 6)); cooler((.1, Y, F)); grass((-.62, Y - .02, F), wet=True); m.thing((.1, Y, F + .08)).add(g.box(1.36, .7, .22, 0), "#3f9fd8", (0, 0, .11), smooth=False); m.thing((.35, Y - .1, F + .22), on="pump.pump-.3").add(g.cyl(.14, .26, "z", 24, at=(0, 0, .12)), "#d8452f").add(g.tube([g.Vector(p) for p in ((0, 0, .25), (0, 0, 1.12), (-.95, -.12, 1.16))], .035, 10), "#d3dade"); m.flow("#59c8ff", [((.35, Y - .2, F + .3), .01, 1), ((.35, Y - .2, F + 1.35), .01, 1), ((-.6, Y - .35, F + 1.38), .03, 1)], 26, "pump.lifts", None, 1.0); m.flow("#59c8ff", [((-.62, Y - .5, F + 1.40), .10, 1), ((-.62, Y - .5, F + .25), .10, 1)], 44, "pump.down-.4", None, 1.0)
    m.cut("fan", "room", ((0, Y, 1.4), 6.2, 8, 5)); cooler((.05, Y, F)); grass((-.67, Y - .02, F), wet=True); f = fan((.62, Y, F + .80), stand=False, r=.42); f.rot0 = g.Vector((0, 0, 1.1)); P0 = [((-1.7, Y - .3, F + .8), .5, 1.0), ((-.75, Y - .35, F + .8), .45, 1.0)]; m.flow("#ff8a3a", P0, 46, "fan.hot-.2", None, 1.2); m.flow("#59c8ff", [((-.55, Y - .35, F + .8), .45, 1.0), ((.55, Y - .35, F + .8), .30, 1.3), ((1.7, Y - .35, F + .8), .35, 1.2)], 60, "fan.water", None, 1.2)
    m.cut("open", "room", ((-.35, Y + 1.4, 2.0), 6.6, 0, 3)); w = m.thing((-1.70, Y + 2.1, 2.65)).add(g.box(.74, .04, 1.55, .01), "#8a5a34", (.37, 0, 0), smooth=False, kind="wood").turn("open.open-.2", (0, 0, -1.9), .8); w2 = m.thing((-.20, Y + 2.1, 2.65)).add(g.box(.74, .04, 1.55, .01), "#8a5a34", (-.37, 0, 0), smooth=False, kind="wood").turn("open.open-.2", (0, 0, 1.9), .8); m.flow("#59c8ff", [((1.4, Y + .6, 1.0), .3, 1), ((0, Y + 1.0, 1.8), .4, 1), ((-.95, Y + 1.7, 2.7), .35, 1.1)], 50, "open.wet-.2", None, 1.1)
    m.cut("again", "room", ((.05, Y, 1.35), 7.6, 6, 7)); m.prop("bed", (.55, Y + .3, F), (0, 0, math.pi)); q = m.person("grandpa", (.12, Y + .28, F + .82), 0, size=1.0); q.rot0 = g.Vector((0, -math.pi / 2, math.pi)); m.thing((.35, Y + .28, F + .78)).add(g.ball(.36, sq=(1.35, 1.25, .9)), "#7fb3c8"); cooler((-1.15, Y - .1, F), k=.8); f = fan((-.80, Y - .1, F + .62), stand=False, r=.30); f.rot0 = g.Vector((0, 0, 1.1)); m.flow("#59c8ff", [((-.7, Y - .35, F + .7), .2, 1), ((.4, Y - .3, F + 1.15), .3, 1), ((1.7, Y - .3, F + 1.2), .4, 1)], 50, "again", None, 1.0)
    m.cut("end", "road", ((0, 0, 1.05), 6.4, 4, 5)); m.person("boy", (0, -.4, .08), -.5, size=1.45).walk("end", (.3, -.4, .08), 2.5); m.cloud("#59c8ff", (.1, -.9, 1.5), (.32, .05, .25), 22, "end.sweat-.3", None, .9, .04); m.flow("#59c8ff", [((.1, -.9, 1.6), .4, 1), ((.3, -.9, 2.8), .6, 1)], 26, "end.sweat", None, .8)
    m.cut("end2", "bench", ((0, Y, 1.75), 5.0, 6, 7)); m.prop("bucket", (0, Y, 1.175), water=True).zoom = (1.9,) * 3; m.flow("#ff8a3a", [((0, Y - .3, 1.8), .3, 1), ((0, Y - .3, 3.2), .7, 1)], 30, "end2.heat-.5", None, 1.0)
