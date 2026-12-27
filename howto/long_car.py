"""Long film: how a car really moves. Engine, clutch, gearbox, differential, then everything together."""
def clutch_shots(f):
    w, Y = f.w, -7.5; g = lambda x, y, z: (x, Y + y, z)
    return [(w("free") + 2.0, g(1.2, -5.6, 2.8), g(.2, 0, 2.02), 36), (w("years") + 1.5, g(-1.0, -5.2, 2.8), g(0, 0, 2.12), 36)]


def gearbox_shots(f):
    w, Y = f.w, -7.5; g = lambda x, y, z: (x, Y + y, z)
    return [(w("trade") + 1.5, g(-.2, -6.2, 2.7), g(.6, 0, 1.95), 36), (w("pull") + 1.5, g(-1.6, -5.4, 3.3), g(-.2, 0, 2.15), 36), (w("six") + 1.8, g(1.0, -5.2, 3.4), g(.35, 0, 2.15), 37), (w("sync") + 1.2, g(.6, -4.4, 3.4), g(-.35, 0, 2.3), 38), (w("sync", "cone"), g(.2, -4.2, 3.3), g(-.45, 0, 2.3), 39)]


CHAPTERS = [
 dict(base="carintro", zoom=1.35),
 dict(base="engine", zoom=1.35, change=dict(tube="First, let's build the engine! Take a strong metal tube, and close the top with a lid.", end="Put it in the car, turn the key, and off we go! And what did we start with?"),
      add=dict(squeeze=[("ten", "A petrol engine squeezes this mix to about one tenth of its size. The tighter the squeeze, the stronger the push.", .3)],
               fast=[("names", "Suck, squeeze, bang, blow. Four steps. That is why it is called a four stroke engine. Bikes, cars and autos, they all work like this.", .4)],
               four=[("order", "And they do not fire from left to right. The order is one, three, four, two. This keeps the shaking small.", .4)],
               hot=[("degrees", "The burning gas can cross two thousand degrees! Without this water, the piston would swell, and get stuck.", .4)]), yellow="tenth stronger four stroke order shaking two thousand degrees stuck"),
 dict(base="clutch", zoom=1.35, change=dict(come="Next, let's build a clutch!"), shots=clutch_shots,
      add=dict(why=[("stall", "If they were always joined, the engine would die every time you stop the car.", .35)],
               change=[("free", "For a moment, nothing pushes the wheels. So the gears can slide into place without a fight.", .35)],
               slow=[("bite", "There is one point where the plates just begin to grip. Drivers call it the biting point. Feel it with your left foot, and the car moves like butter.", .35)],
               jerk=[("new", "This is called stalling. Every new driver has done it, so don't worry!", .35)],
               hot=[("years", "A careful driver can use one clutch for years. A careless foot can finish it much sooner.", .4)]), yellow="always die nothing slide biting point butter stalling years careless"),
 dict(base="gearbox", zoom=1.35, change=dict(come="Now, let's build a gearbox!"), shots=gearbox_shots,
      add=dict(slow=[("trade", "It is like a trade. You give away some speed, and you get back strength. Nothing comes free!", .35)],
               cycle=[("wrong", "Pick the wrong gear here, and your legs can hardly push the pedal.", .35)],
               first=[("pull", "Three turns of the engine shaft give one turn here. That is how a car can start on a hill, with five people inside.", .35)],
               second=[("six", "Most cars today have five or six gears. So the engine can stay at a comfortable speed, slow in the city, or fast on the highway.", .35)],
               lever=[("sync", "But a gear that spins and a shaft that is slower cannot just lock. So inside, small cone rings rub first, and match their speed. No more grinding noise!", .35)]), yellow="trade wrong hardly three one hill five six comfortable cone match"),
 dict(base="wheels"),
]
META = dict(en=("How a Car Really Moves | Engine, Clutch, Gearbox and Differential in 3D", "From one metal tube to a moving car. We build the engine, the clutch, the gearbox and the differential piece by piece, and then put everything together.", "#howitworks #car #engine #gearbox #clutch #engineering"))
