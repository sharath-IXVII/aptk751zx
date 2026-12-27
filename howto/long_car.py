"""Long film: Raju's jeep breaks down on the way to his sister's wedding, and he builds a car to find out what really moves it.
Every chapter starts with something that goes wrong and a question to the viewer; the build is the answer."""
def clutch_shots(f):
    w, Y = f.w, -7.5; g = lambda x, y, z: (x, Y + y, z)
    return [(w("free") + 2.0, g(1.2, -5.6, 2.8), g(.2, 0, 2.02), 36), (w("years") + 1.5, g(-1.0, -5.2, 2.8), g(0, 0, 2.12), 36)]


def gearbox_shots(f):
    w, Y = f.w, -7.5; g = lambda x, y, z: (x, Y + y, z)
    return [(w("trade") + 1.5, g(-.2, -6.2, 2.7), g(.6, 0, 1.95), 36), (w("pull") + 1.5, g(-1.6, -5.4, 3.3), g(-.2, 0, 2.15), 36), (w("six") + 1.8, g(1.0, -5.2, 3.4), g(.35, 0, 2.15), 37), (w("sync") + 1.2, g(.6, -4.4, 3.4), g(-.35, 0, 2.3), 38), (w("sync", "cone"), g(.2, -4.2, 3.3), g(-.45, 0, 2.3), 39)]


THINK = 1.6     # silence after a question, so that the viewer can answer
VOICES = {"RAJU": dict(voice="am_puck", speed=1.0)}
CHAPTERS = [
 dict(name="The jeep stops", scene="road", raju="what", lines=[
      ("meet", "This is Raju. Today is his sister's wedding, and he is already late!", .3),
      ("stop", "Suddenly, his old jeep coughs, shakes, and stops.", .35),
      ("what", "Oh no! Not today!", .35),
      ("open", "He opens the hood. So many parts! He presses the pedal every day, but he has no idea what happens inside.", .35),
      ("ask", "Do you know? What really makes a car move?", THINK),
      ("come", "Come, let's build a car with Raju, piece by piece, and find out!", .5)], yellow="raju wedding late stops parts idea move build piece out"),
 dict(name="The engine", base="engine", zoom=1.35, raju="how amazing", change=dict(tube="First question. Where does the push come from? Raju finds a strong metal tube, and he puts a lid on it.", end="Put it in the car, turn the key, and off we go! And what did we start with?"),
      add=dict(prob=[("how", "Hmm! So how do I make it turn?", .8)],
               squeeze=[("ten", "A petrol engine squeezes this mix to about one tenth of its size. The tighter the squeeze, the stronger the push.", .3)],
               fast=[("names", "Suck, squeeze, bang, blow. Four steps. That is why it is called a four stroke engine. Bikes, cars and autos, they all work like this.", .4)],
               four=[("order", "And they do not fire from left to right. The order is one, three, four, two. This keeps the shaking small.", .4)],
               hot=[("degrees", "The burning gas can cross two thousand degrees! Without this water, the piston would swell, and get stuck.", .4)]), yellow="where tenth stronger four stroke order shaking two thousand degrees stuck"),
 dict(name="The red light", scene="road", raju="yes why1", lines=[
      ("yes", "It works! It works! Sister, I am coming!", .35),
      ("red", "But at the first red light, Raju stops the wheels. And the engine dies!", .35),
      ("why1", "Hey! Why did the engine stop too?", .35),
      ("guess1", "Can you guess? He only stopped the wheels. So why did the engine stop?", THINK),
      ("ans1", "Because they are joined together! When one stops, the other must stop. So Raju needs a part that can join them, and separate them.", .5)], yellow="works red dies why guess joined together separate"),
 dict(name="The clutch", base="clutch", zoom=1.35, raju="oops", shots=clutch_shots, change=dict(come="So let's build a clutch!", why="Now, the red light again. The wheels must stop, but the engine must keep running!"),
      add=dict(change=[("free", "For a moment, nothing pushes the wheels. So the gears can slide into place without a fight.", .35)],
               slow=[("bite", "There is one point where the plates just begin to grip. Drivers call it the biting point. Feel it with your left foot, and the car moves like butter.", .35)],
               jerk=[("oops", "Oops! Sorry, that was me!", .3), ("new", "This is called stalling. Every new driver has done it, so don't worry!", .35)],
               hot=[("years", "A careful driver can use one clutch for years. A careless foot can finish it much sooner.", .4)]), yellow="nothing slide biting point butter stalling years careless"),
 dict(name="The hill", scene="road", raju="climb", lines=[
      ("smooth", "Red light, green light, no problem now! But then, comes a hill.", .3),
      ("slow2", "The engine screams, the jeep slows down, and it slides back!", .3),
      ("climb", "Come on, climb! Why are you so weak?", .35),
      ("guess2", "The same engine ran so well on the flat road. So what does it need on a hill? More petrol? Or something else?", THINK),
      ("ans2", "It needs more strength. And for that, there is a beautiful trick!", .5)], yellow="green problem hill screams back weak need petrol strength trick"),
 dict(name="The gearbox", base="gearbox", zoom=1.35, raju="hand", shots=gearbox_shots, change=dict(come="So let's build a gearbox!"),
      add=dict(slow=[("trade", "It is like a trade. You give away some speed, and you get back strength. Nothing comes free!", .35)],
               cycle=[("wrong", "Pick the wrong gear here, and your legs can hardly push the pedal.", .35)],
               first=[("pull", "Three turns of the engine shaft give one turn here. That is how a car can start on a hill, with five people inside.", .35)],
               second=[("six", "Most cars today have five or six gears. So the engine can stay at a comfortable speed, slow in the city, or fast on the highway.", .35)],
               lever=[("hand", "Oh! So that is what my hand was doing, all these years!", .35), ("sync", "But a gear that spins and a shaft that is slower cannot just lock. So inside, small cone rings rub first, and match their speed. No more grinding noise!", .35)]), yellow="trade wrong hardly three one hill five six comfortable cone match"),
 dict(name="The sharp turn: the differential", base="wheels", raju="noise", change=dict(
      shaft="The jeep climbs the hill! Now the turning must leave the gearbox, and reach the wheels. So join a long shaft.",
      turn="Then comes a sharp turn. Watch. Each wheel draws its own line. Which one goes further? The inner wheel, or the outer wheel?",
      track="The outer one! It is just like a running track. The outside lane is always longer.", end="Now put the body back on, and off we go! Only ten minutes to the wedding!"),
      add=dict(scrape=[("noise", "So that is why my tyres were screaming!", .4)]), gap=dict(turn=THINK), yellow="climbs sharp which screaming ten wedding"),
 dict(name="The wedding", scene="road", raju="sis", lines=[
      ("ready", "Red light? Clutch. Hill? First gear. Sharp turn? Differential. No problem!", .3),
      ("reach", "And Raju reaches the wedding, just in time!", .5),
      ("sis", "Sister! I built a car today!", .5),
      ("last", "So the next time you press that pedal, remember what is happening under your feet.", .35),
      ("ques", "Now, a question for you. What should Raju build next? Tell us in the comments!", 2.6)], yellow="clutch first differential problem wedding time built pedal feet next comments"),
]
META = dict(en=("Raju Builds a Car to Reach the Wedding | Engine, Clutch, Gearbox, Differential in 3D", "Raju's jeep breaks down on the way to his sister's wedding. To find out what really moves a car, he builds one from a metal tube: the engine, the clutch, the gearbox and the differential.", "#howitworks #car #engine #gearbox #clutch #engineering"))
