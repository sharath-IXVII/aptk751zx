"""Ready-made places, people and things for quick films. Every function gets the thing q and adds its parts; z = 0 is where it stands. x is to the right, -y is towards the viewer."""
from kit import *
B = -7.5; FLOOR = .34
WOOD, WOOD2, WOOD3, IRON, DARK, STEEL, LIGHT, BRASS, COPPER, RED, BLUE, WHITE, ORANGE, GREEN, YEL, BLACK = "#b5733f #a4632f #c98a50 #59626d #33383f #aab3ba #d3dade #e2b24a #c96a35 #d8452f #3f7fa8 #f3ead6 #ee7a2b #4a9a55 #f0b429 #2f3136".split()
glow = lambda c, k=1.1: mat(c, glow=k)
V = Vector


# --- places
def place_bench(q, m, half=1.3):
    c = m.c
    for i in range(4): Part.add(q, box(2 * half + .4, .36, .09, .012), [c["wood"], c["wood3"], c["wood2"], c["wood"]][i], at=(0, B - .55 + .37 * i, 1.13))
    for x in (-half, half):
        for y in (-.55, .5): Part.add(q, box(.13, .13, 1.1, .012), c["wood2"], at=(x, B + y, .54))
    Part.add(q, box(2 * half - .1, .07, .13, .01), c["wood3"], at=(0, B - .55, .7))


def place_room(q, m, wall="#e6d0a0", floor="#b0563c", window=True, dark=False):
    w = V((0, B, 0)); f = lambda bm, c, at, k="paint", ink=True: q.add(bm, c, w + V(at), smooth=False, kind=k, ink=ink); f(box(9, 10, .12, 0), floor, (0, -2.6, FLOOR - .06), "ground"); f(box(9, .12, 9, 0), wall, (0, 2.3, 4.5), "ground"); f(box(9, .05, .18, .01), WOOD2, (0, 2.22, FLOOR + .09), "wood")
    b = bmesh.new(); [box(9, .012, .004, 0, b, (0, -7.5 + .7 * i, FLOOR + .002)) for i in range(14)]; [box(.012, 9.8, .004, 0, b, (-3.85 + .7 * i, -2.6, FLOOR + .002)) for i in range(12)]; f(b, WOOD2, (0, 0, 0), ink=False)
    if window: f(box(1.5, .06, 1.7, 0), glow("#22355c" if dark else "#a9dcf2", .95), (-.95, 2.23, 2.65)); [f(box(*s, .02), WOOD, p, "wood") for s, p in (((1.7, .14, .12), (-.95, 2.2, 3.55)), ((1.8, .24, .12), (-.95, 2.16, 1.76)), ((.12, .14, 1.8), (-1.75, 2.2, 2.65)), ((.12, .14, 1.8), (-.15, 2.2, 2.65)), ((.07, .12, 1.7), (-.95, 2.2, 2.65)), ((1.5, .12, .07), (-.95, 2.2, 2.8)))]


def place_yard(q, m): q.add(ball(.001), WOOD)


# --- people
KINDS = dict(woman=dict(shirt="#b5384f", hat="long", skin="#9a6240", sari="#f0b429"), girl=dict(shirt="#e58a2b", hat="tails", skin="#9a6240"), boy=dict(shirt="#3d8f6a", hat="short", skin="#9a6240"), man=dict(shirt="#5a7f9e", hat="short", skin="#8a5636"), farmer=dict(shirt="#efe6d2", hat="turban", skin="#7a4a2e"), doctor=dict(shirt="#f4f4f0", hat="short", skin="#9a6240", glasses=True), nurse=dict(shirt="#7fc3cf", hat="bun", skin="#9a6240"), grandpa=dict(shirt="#c9b48a", hat="grey", skin="#8a5636", glasses=True), oldman=dict(shirt="#c9b48a", hat="grey", skin="#8a5636"), grandma=dict(shirt="#8c3f86", hat="white", skin="#8a5636", sari="#f0b429", glasses=True), worker=dict(shirt="#e07b2a", hat="helmet", skin="#8a5636"), police=dict(shirt="#b99a62", hat="police", skin="#8a5636"), astronaut=dict(shirt="#f0f0ea", hat="bubble", skin="#9a6240"), pilot=dict(shirt="#28406e", hat="police", skin="#9a6240"))


def human(q, shirt, hat, skin, sari=None, glasses=False):
    d = lambda bm, c, at=(0, 0, 0), p=None: Part.add(q, bm, mat(c) if isinstance(c, str) else c, at, smooth=True, parent=p); d(cyl(.26, .62, "z", 20, r2=.19, bev=.05), shirt, (0, 0, .35)); d(ringm(.19, .1, .08, "z", 20), sari or "#f3ead6", (0, 0, .67)); sari and (d(rod((.10, -.21, .20), (.08, .16, .64), .045, 10), sari), d(ringm(.268, .2, .05, "z", 24), sari, (0, 0, .08)))
    H = empty("head", q.e, (0, 0, .94)); h = lambda bm, c, at=(0, 0, 0): d(bm, c, at, H); h(ball(.27, sq=(1, .95, 1)), skin); hair = "#1d1a1c" if hat not in ("grey", "white") else "#e6e3de"
    if hat in ("short", "long", "tails", "bun", "grey", "white", "bubble"): h(ball(.283, (-.05, 0, .06), (.98, 1.0, .98)), hair)
    if hat in ("bun", "white"): h(ball(.12, (-.28, 0, .13)), hair)
    if hat == "long": h(rod((-.24, 0, .0), (-.27, 0, -.50), .075, 12), hair); h(ball(.02, (.262, 0, .115), (.5, 1, 1), sub=2), "#c0392b")
    if hat == "tails": [(h(ball(.10, (-.10, s * .31, -.02), (1, .8, 1.5)), hair), h(ball(.05, (-.08, s * .28, .10), sub=2), "#d8452f")) for s in (-1, 1)]
    if hat == "turban": h(ball(.30, (-.02, 0, .13), (1, 1, .62)), "#d8602f"); h(ringm(.31, .2, .11, "z", 24), "#c04a35", (0, 0, .09)); h(ball(.07, (-.05, 0, .32), sub=2), "#d8602f")
    if hat == "helmet": h(ball(.30, (0, 0, .09), (1.02, 1.0, .82)), "#f0c229"); h(cyl(.33, .03, "z", 24), "#f0c229", (.04, 0, .07))
    if hat == "police": h(cyl(.27, .13, "z", 24, r2=.32, bev=.02), "#28406e", (0, 0, .20)); h(cyl(.25, .03, "z", 24), "#1d1a1c", (.11, 0, .13)); h(ball(.035, (.29, 0, .20), sub=2), "#f0b429")
    if hat == "bubble": h(ringm(.36, .30, .07, "z", 28), "#aab3ba", (0, 0, -.22)); h(ringm(.40, .355, .05, "x", 32), "#aab3ba", (.05, 0, .02)); d(box(.24, .5, .5, .06), "#d3dade", (-.26, 0, .42))
    for s in (-1, 1):
        h(ball(.042, sq=(.6, 1, 1.25), sub=2), "#1d1a1c", (.25, s * .1, .01)); h(ball(.05, sub=2), skin, (-.02, s * .26, -.02))
        if glasses: h(ringm(.082, .066, .02, "x", 24), "#33383f", (.285, s * .10, .01))
    h(ball(.034, sub=2), skin, (.285, 0, -.05)); h(box(.02, .11, .024, .008), "#f7efe4", (.243, 0, -.125)); hat == "grey" and h(ball(.05, (.262, 0, -.09), (.5, 1.9, .5), sub=2), hair); arms = []
    for s in (-1, 1): a = empty("arm", q.e, (.05, s * .22, .58)); d(rod((0, 0, 0), (.42, s * .04, -.12), .065, 10), shirt, (0, 0, 0), a); d(ball(.08, (.47, s * .045, -.13), sub=2), skin, (0, 0, 0), a); arms.append(a)
    return q, H, arms


# --- at home
def table(q, w=1.2, d=.7, h=.75, c=WOOD): q.add(box(w, d, .07, .01), c, (0, 0, h), smooth=False, kind="wood"); [q.add(box(.07, .07, h, .01), WOOD2, (x * (w / 2 - .06), y * (d / 2 - .06), h / 2), smooth=False, kind="wood") for x in (-1, 1) for y in (-1, 1)]
def bed(q, c="#7fb3c8"): q.add(box(2.0, 1.0, .22, .03), WOOD2, (0, 0, .30), kind="wood"); q.add(box(1.9, .95, .20, .06), WHITE, (0, 0, .48)); q.add(box(1.25, 1.02, .12, .05), c, (.32, 0, .57)); q.add(box(.42, .62, .16, .06), "#ffffff", (-.70, 0, .64)); q.add(box(.10, 1.05, .95, .03), WOOD, (-1.0, 0, .55), kind="wood")
def door(q, c="#8a5a34"):
    """q.leaf turns around z."""
    [q.add(box(.10, .16, 2.1, .01), WOOD2, (x, 0, 1.05), smooth=False, kind="wood") for x in (-.52, .52)]; q.add(box(1.14, .16, .12, .01), WOOD2, (0, 0, 2.12), smooth=False, kind="wood"); q.leaf = q.sub((-.47, 0, 0)); q.leaf.add(box(.93, .06, 2.04, .01), c, (.47, 0, 1.03), smooth=False, kind="wood"); [q.leaf.add(box(.62, .02, .72, .01), WOOD3, (.47, -.035, z), smooth=False, kind="wood") for z in (.58, 1.48)]; q.leaf.add(ball(.045, (.85, -.07, 1.02), sub=2), BRASS)
def bulb(q, on=False, k=1.0): q.gl = 0; q.add(ball(.15 * k, (0, 0, .30 * k)), glow("#ffe89a", 1.3) if on else "#dfe6e4"); q.add(cyl(.075 * k, .16 * k, "z", 20, at=(0, 0, .10 * k)), STEEL, kind="metal"); q.add(cyl(.03 * k, .04 * k, "z", 12, at=(0, 0, .0)), DARK)
def screen(q, w=1.3, h=.8, c="#7fd2ff", stand=True):
    """q.o[1] is the picture."""
    q.add(box(w + .10, .08, h + .10, .02), DARK, (0, 0, h / 2 + .2), smooth=False); q.add(box(w, .01, h, 0), glow(c, .95), (0, -.045, h / 2 + .2), smooth=False); stand and (q.add(box(.08, .06, .2, 0), DARK, (0, 0, .1)), q.add(box(.5, .3, .03, .01), DARK, (0, 0, .015)))
def phone(q, c="#7fd2ff", k=1.0): q.add(box(.42 * k, .05 * k, .84 * k, .04 * k), "#23262b", (0, 0, .42 * k)); q.add(box(.37 * k, .01, .74 * k, 0), glow(c, .95), (0, -.027 * k, .43 * k), smooth=False); q.add(ball(.012 * k, (0, -.03 * k, .82 * k), sub=2), "#5a6068")
def fridge(q, c="#cfe0e4"): q.add(box(.8, .7, 1.7, .04), c, (0, 0, .87)); q.add(box(.76, .03, .012, 0), DARK, (0, -.35, 1.15)); [q.add(box(.04, .05, .30, .01), STEEL, (.30, -.38, z), kind="metal") for z in (.95, 1.36)]
def stove(q, on=True):
    q.add(box(.9, .55, .12, .02), STEEL, (0, 0, .06), kind="metal"); q.add(cyl(.14, .06, "z", 24, at=(0, 0, .15)), DARK); [q.add(cyl(.05, .03, "y", 16, at=(x, -.285, .06)), RED) for x in (-.25, .25)]
    if on: q.fire = q.sub((0, 0, .18)); [q.fire.add(ball(.035, (.11 * math.cos(a), .11 * math.sin(a), .03), (1, 1, 2.0), sub=2), glow("#59a8ff", 1.2)) for a in np.arange(10) * TAU / 10]; q.fire.sway("z", .15, 5)
def pot(q, c=STEEL, r=.28, h=.34): q.add(lathe([(0, 0), (r * .9, 0), (r, .04), (r, h), (r + .03, h), (r + .03, h + .02), (r - .03, h + .02), (r - .03, .05), (0, .05)], "z", 36), c, kind="metal"); [q.add(tube([V((s * r, 0, h * .75)), V((s * (r + .10), 0, h * .78)), V((s * (r + .10), 0, h * .6)), V((s * r, 0, h * .57))], .018, 8), DARK) for s in (-1, 1)]
def bucket(q, c="#4f8f9a", water=False): q.add(lathe([(0, 0), (.15, 0), (.21, .32), (.225, .32), (.225, .34), (.195, .34), (.14, .02), (0, .02)], "z", 32), c, kind="metal"); q.add(tube([V((.21 * math.cos(a), 0, .33 + .22 * math.sin(a))) for a in np.linspace(0, P, 14)], .010, 6), DARK); water and q.add(cyl(.185, .02, "z", 28, at=(0, 0, .29)), "#59c8ff")
def crate(q, s=.6, c=WOOD3): q.add(box(s, s, s, .01), c, (0, 0, s / 2), smooth=False, kind="wood"); [q.add(box(s + .02, .02, .07, 0), WOOD2, (0, -s / 2 - .005, z), smooth=False, kind="wood") for z in (.05, s / 2, s - .05)]
def weight(q, k=1.0, c=IRON): q.add(cyl(.20 * k, .30 * k, "z", 28, r2=.16 * k, at=(0, 0, .15 * k), bev=.02), c, kind="metal"); q.add(ringm(.07 * k, .045 * k, .03 * k, "y", 20, at=(0, 0, .35 * k)), c, kind="metal")
def tap(q): q.add(rod((0, .35, .3), (0, 0, .3), .05, 14), STEEL, kind="metal"); q.add(rod((0, .02, .32), (0, -.02, .1), .045, 14), STEEL, kind="metal"); q.add(rod((0, .12, .3), (0, .12, .45), .02, 8), STEEL); q.add(box(.24, .05, .03, .01), RED, (0, .12, .46))


# --- machines
def wheel(q, r=.6, spokes=8, w=.09, c=WOOD, rim=IRON, axis="y"):
    f = (lambda a, s, y=0: (s * math.cos(a), y, s * math.sin(a))); q.add(ringm(r, r * .88, w, "y", 56), c, kind="wood"); rim and q.add(ringm(r + .025, r, w * 1.05, "y", 56), rim, kind="metal"); q.add(cyl(r * .16, w * 1.6, "y", 24), c, kind="wood"); [q.add(rod(f(a, r * .12), f(a, r * .9), .022 + r * .02, 10), WOOD3, kind="wood") for a in np.arange(spokes) * TAU / spokes]; q.add(cyl(.05, w * 2.0, "y", 16), IRON, kind="metal")
def grooved(q, r=.42, c="#c98a50"): q.add(lathe([(.05, -.07), (r, -.07), (r, -.05), (r * .86, -.012), (r * .86, .012), (r, .05), (r, .07), (.05, .07), (.05, -.07)], "y", 48), c, kind="wood"); q.add(cyl(.05, .24, "y", 16), IRON, kind="metal"); [q.add(cyl(r * .13, .15, "y", 16, at=(r * .5 * math.cos(a), 0, r * .5 * math.sin(a))), DARK) for a in np.arange(5) * TAU / 5]
def cog(q, n=16, r=.4, c=BRASS, w=.10): q.add(gear(n, r, w, "y", hole=r * .22), c, smooth=False, kind="metal"); q.add(ringm(r * .34, r * .2, w * 1.5, "y", 24), DARK, kind="metal"); q.add(cyl(.028, w * 1.4, "y", 12, at=(r * .66, 0, 0)), RED)
def motor(q, c=BLUE): q.add(cyl(.24, .55, "x", 32, bev=.03), c, kind="metal"); [q.add(box(.50, .02, .03, 0), DARK, (0, -.24 * math.cos(a), .24 * math.sin(a)), rot=(a, 0, 0)) for a in np.linspace(-1, 1, 7)]; q.add(box(.5, .4, .06, .01), DARK, (0, 0, -.26)); q.shaft = q.sub((.27, 0, 0)); q.shaft.add(cyl(.035, .24, "x", 14, at=(.12, 0, 0)), LIGHT, kind="metal")
def battery(q, k=1.0): q.add(cyl(.16 * k, .50 * k, "x", 28), "#2f3136"); q.add(cyl(.163 * k, .16 * k, "x", 28, at=(.17 * k, 0, 0)), COPPER); q.add(cyl(.05 * k, .06 * k, "x", 16, at=(.28 * k, 0, 0)), LIGHT)
def coil(q, n=9, r=.16, L=.7, c=COPPER, w=.024): q.add(tube([V((-L / 2 + L * i / (n * 14), r * math.cos(TAU * i / 14), r * math.sin(TAU * i / 14))) for i in range(n * 14 + 1)], w, 7), c, kind="metal")
def spring(q, n=6, r=.12, h=.5, c=STEEL): q.add(tube([V((r * math.cos(TAU * i / 14), r * math.sin(TAU * i / 14), h * i / (n * 14))) for i in range(n * 14 + 1)], .02, 7), c, kind="metal")
def magnet(q, k=1.0): q.add(box(.42 * k, .20 * k, .20 * k, .01), RED, (-.21 * k, 0, 0), smooth=False); q.add(box(.42 * k, .20 * k, .20 * k, .01), BLUE, (.21 * k, 0, 0), smooth=False)
def chip(q, k=1.0, c="#2f3136"): q.add(box(.7 * k, .7 * k, .09 * k, .01), c, smooth=False); [q.add(box(.05 * k, .12 * k, .025 * k, 0), LIGHT, ((-.27 + .09 * i) * k, s * .38 * k, -.02 * k), smooth=False, kind="metal") for i in range(7) for s in (-1, 1)]; q.add(box(.30 * k, .30 * k, .02 * k, 0), "#59626d", (0, 0, .05 * k), smooth=False); q.add(ball(.02 * k, (-.28 * k, -.28 * k, .05 * k), sub=2), WHITE)
def lens(q, r=.35, w=.10): q.add(ball(r, sq=(w / r, 1, 1)), glow("#c8f0ff", .8)); q.add(ringm(r + .035, r - .01, .07, "x", 40), BRASS, kind="metal")
def clock(q, r=.5):
    """q.hour and q.min turn around y."""
    q.add(cyl(r, .10, "y", 48), WHITE); q.add(ringm(r + .05, r - .01, .14, "y", 48), BRASS, kind="metal"); [q.add(box(.03, .02, .09 if i % 3 else .15, 0), DARK, (r * .82 * math.sin(a), -.055, r * .82 * math.cos(a)), rot=(0, a, 0)) for i in range(12) for a in [i * TAU / 12]]; q.hour, q.min = q.sub((0, -.075, 0)), q.sub((0, -.095, 0)); q.hour.add(box(.045, .015, r * .55, 0), DARK, (0, 0, r * .22)); q.min.add(box(.03, .015, r * .82, 0), RED, (0, 0, r * .34)); q.add(cyl(.035, .14, "y", 16, at=(0, -.05, 0)), DARK)
def pipe(q, pts, r=.07, c=STEEL): q.add(tube([V(p) for p in pts], r, 18), c, kind="metal"); [q.add(ball(r, tuple(p), sub=2), c, kind="metal") for p in pts[1:-1]]
def tank(q, w=.9, h=.8, d=.6, c="#59c8ff", full=.7): q.add(box(w, d, .05, 0), STEEL, (0, 0, .02), smooth=False); q.add(box(w, .04, h, 0), "#8fb4c4", (0, d / 2, h / 2), smooth=False); [q.add(box(.04, d, h, 0), "#a9c4cf", (s * w / 2, 0, h / 2), smooth=False) for s in (-1, 1)]; q.water = q.sub((0, 0, .05)); q.water.add(box(w - .05, d - .06, h * full, 0), c, (0, 0, h * full / 2), smooth=False)
def tower(q, h=3.2, c=RED): [q.add(rod((sx * .45, sy * .45, 0), (sx * .06, sy * .06, h), .03, 8), c if i % 2 else WHITE) for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))]; [q.add(rod((s * .45 * (1 - k * .87), -.45 * (1 - k * .87), h * k), (-s * .45 * (1 - (k + .16) * .87), -.45 * (1 - (k + .16) * .87), h * (k + .16)), .016, 6), LIGHT) for k in (0, .16, .32, .48, .64, .8) for s in (-1, 1)]; q.add(ball(.07, (0, 0, h + .1), sub=2), glow("#ff4a3a", 1.2))
def dish(q, r=.6, c=WHITE): q.add(lathe([(r * k, .55 * r * k * k) for k in np.linspace(0, 1, 10)] + [(r * k, .55 * r * k * k + .03) for k in np.linspace(1, 0, 10)], "z", 40), c); q.add(rod((0, 0, 0), (0, 0, r * .62), .015, 6), DARK); q.add(ball(.05, (0, 0, r * .64), sub=2), RED)


# --- on the move
def tyre(q, r=.3, w=.18): q.add(ringm(r, r * .58, w, "y", 40), BLACK); q.add(cyl(r * .6, w * .8, "y", 32), LIGHT, kind="metal"); q.add(cyl(r * .16, w * 1.05, "y", 16), DARK); [q.add(cyl(r * .07, w * .9, "y", 10, at=(r * .38 * math.cos(a), 0, r * .38 * math.sin(a))), DARK) for a in np.arange(5) * TAU / 5]
def car(q, c="#3f7fa8", glass="#bfe4ee"):
    """A small family car, length about 3.4, facing +x. Its wheels turn by themselves."""
    q.add(box(3.4, 1.44, .52, .14), c, (0, 0, .62)); q.add(box(1.85, 1.28, .52, .16), c, (-.20, 0, 1.10)); [q.add(box(.74, .02, .34, .04), glass, (x, -.645, 1.10)) for x in (-.62, .20)]; [q.add(box(.04, 1.08, .36, .04), glass, (x, 0, 1.10)) for x in (-1.12, .72)]; q.add(box(.10, 1.36, .14, .04), LIGHT, (1.70, 0, .46)); q.add(box(.10, 1.36, .14, .04), LIGHT, (-1.70, 0, .46)); [(q.add(ball(.12, (1.66, s * .50, .70), (.5, 1, 1)), glow("#fff0b8", 1)), q.add(box(.05, .22, .12, .02), glow("#ff5a3a", 1), (-1.69, s * .52, .74))) for s in (-1, 1)]; q.wh = []
    for x in (1.05, -1.05):
        for y in (-.68, .68): w = Part(q.e, (x, y, .33)); w.add = lambda bm, cc, at=(0, 0, 0), rot=(0, 0, 0), smooth=True, kind="paint", w=w: q.o.append(Part.add(w, bm, mat(cc, kind), at, rot, True)); tyre(w, .33, .20); w.e.scale = (1, 1, 1); q.wh.append(w.e)
def cart(q, c=WOOD):
    """A handcart; q.w is its wheel."""
    q.add(box(1.5, .8, .07, .01), c, (0, 0, .62), smooth=False, kind="wood"); [q.add(box(1.5, .05, .22, .01), WOOD2, (0, y, .74), smooth=False, kind="wood") for y in (-.4, .4)]; q.add(rod((-.7, -.3, .62), (-1.5, -.3, .80), .03, 10), WOOD2); q.add(rod((-.7, .3, .62), (-1.5, .3, .80), .03, 10), WOOD2); q.add(rod((-1.5, -.34, .80), (-1.5, .34, .80), .03, 10), WOOD2); q.w = q.sub((.1, -.48, .42)); wheel(q.w, .42, 8, .07)
def bicycle(q, c="#d8452f"):
    """Facing +x; q.a, q.b wheels, q.k pedals."""
    q.a, q.b, q.k = q.sub((.62, 0, .42)), q.sub((-.62, 0, .42)), q.sub((-.05, 0, .42)); [(w.add(ringm(.42, .37, .05, "y", 44), BLACK), w.add(ringm(.37, .35, .035, "y", 44), LIGHT), [w.add(rod((.03 * math.cos(a), 0, .03 * math.sin(a)), (.36 * math.cos(a), 0, .36 * math.sin(a)), .006, 5), STEEL) for a in np.arange(12) * TAU / 12]) for w in (q.a, q.b)]; q.k.add(gear(20, .12, .02, "y"), BRASS, smooth=False); [(q.k.add(rod((0, s * .05, 0), (s * .17, s * .07, 0), .014, 8), STEEL), q.k.add(box(.10, .10, .03, .005), DARK, (s * .17, s * .12, 0))) for s in (-1, 1)]
    r = lambda a, b, w=.028: q.add(rod(a, b, w, 12), c); r((-.05, 0, .42), (-.22, 0, .98)); r((-.05, 0, .42), (.45, 0, .92)); r((-.20, 0, .92), (.45, 0, .95)); r((-.62, 0, .42), (-.05, 0, .42), .018); r((-.62, 0, .42), (-.20, 0, .90), .016); r((.62, 0, .42), (.42, 0, 1.08)); q.add(box(.30, .14, .06, .025), DARK, (-.25, 0, 1.02)); q.add(rod((.42, -.25, 1.10), (.42, .25, 1.10), .018, 10), STEEL)
def plane(q, c=WHITE, tail=RED):
    """Facing +x, length about 4."""
    q.add(lathe([(0, -1.9), (.10, -1.85), (.26, -1.1), (.32, -.3), (.32, .9), (.26, 1.5), (.12, 1.85), (0, 1.92)], "x", 32), c); [q.add(box(.75, 1.9, .05, .02), LIGHT, (-.05 + .0, s * 1.15, -.05), rot=(0, 0, -s * .35)) for s in (-1, 1)]; [q.add(box(.36, .75, .04, .01), LIGHT, (-1.62, s * .42, .08), rot=(0, 0, -s * .35)) for s in (-1, 1)]; q.add(box(.55, .05, .75, .02), tail, (-1.62, 0, .48), rot=(0, -.45, 0)); [q.add(cyl(.12, .5, "x", 20, at=(.25, s * .85, -.22)), BLUE, kind="metal") for s in (-1, 1)]; [q.add(box(.09, .02, .10, .02), "#3f5f7a", (-1.0 + .24 * i, -.315, .08)) for i in range(9)]; q.add(box(.16, .34, .12, .03), "#3f5f7a", (1.52, 0, .16))
def rocket(q, c=WHITE): q.add(lathe([(0, 2.6), (.12, 2.35), (.26, 1.9), (.30, 1.5), (.30, .25), (.24, .15), (0, .15)], "z", 32), c); q.add(ringm(.31, .2, .16, "z", 32, at=(0, 0, 1.35)), RED); [q.add(box(.32, .04, .5, .01), RED, (.40 * math.cos(a), .40 * math.sin(a), .38), rot=(0, 0, a)) for a in np.arange(3) * TAU / 3 + .4]; q.add(cyl(.14, .22, "z", 20, r2=.09, at=(0, 0, .08)), DARK, kind="metal"); q.add(ball(.09, (0, -.27, 1.72), (1, .5, 1)), "#7fd2ff")
def boat(q, c=WOOD): q.add(lathe([(0, -.42), (.30, -.36), (.45, -.18), (.5, .02), (.44, .02), (.38, -.15), (.24, -.30), (0, -.34)], "z", 40), c, kind="wood"); q.o[-1].scale = (2.2, .85, 1)


# --- nature and the body
def sun(q, r=.6): q.add(ball(r), glow("#ffd34a", 1.25)); [q.add(cyl(.05 * r / .6, .28 * r / .6, "x", 8, r2=.005, at=(r * 1.32, 0, 0)), glow("#ffb52e", 1.2), rot=(0, a, 0)) for a in np.arange(12) * TAU / 12]
def globe(q, r=.6):
    q.add(ball(r, sub=4), "#3f8fc4"); R = random.Random(6); b = bmesh.new()
    for i in range(26): d = V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, .8))).normalized(); ball(r * R.uniform(.16, .34), tuple(d * r * .84), bm=b, sub=2)
    q.add(b, "#5a9a4a")
def moon(q, r=.4): q.add(ball(r, sub=4), "#cfc9b8"); R = random.Random(3); [q.add(ball(r * s, tuple(d * r * .93), (1, 1, 1), sub=2), "#aca695") for _ in range(12) for s in [R.uniform(.10, .2)] for d in [V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized()]]
def cloud(q, k=1.0, c="#f4f4f0"): [q.add(ball(r * k, (x * k, y * k, z * k)), c) for x, y, z, r in ((0, 0, 0, .42), (.45, .05, -.08, .32), (-.45, .02, -.08, .34), (.18, -.05, .22, .32), (-.22, .05, .20, .28), (.78, 0, -.16, .2), (-.78, 0, -.16, .2))]
def tree(q, h=2.4): q.add(cyl(.12, h * .6, "z", 12, r2=.08, at=(0, 0, h * .3)), "#7a5a40", kind="wood"); [q.add(ball(h * r, (h * x, h * y, h * z)), "#4a9043", kind="ground") for x, y, z, r in ((0, 0, .72, .24), (.18, 0, .62, .17), (-.18, .02, .64, .18), (.04, -.1, .88, .16))]
def heart(q, k=1.0, c="#c8323c"): q.add(ball(.34 * k, (0, 0, 0), (1, .8, 1.15)), c); q.add(ball(.24 * k, (-.20 * k, 0, .24 * k)), c); q.add(ball(.22 * k, (.18 * k, 0, .26 * k)), c); q.add(tube([V((.02, 0, .30)) * k, V((.03, 0, .58)) * k, V((.16, 0, .70)) * k, V((.30, 0, .62)) * k], .075 * k, 16), "#e0685e"); q.add(rod(V((-.24, 0, .3)) * k, V((-.28, 0, .72)) * k, .065 * k, 14), "#4f6fb5"); q.add(rod(V((-.10, -.02, .3)) * k, V((-.10, -.02, .62)) * k, .05 * k, 14), "#e0685e")
def house(q, c="#e6d0a0", roof="#c04a35"): q.add(box(1.8, 1.3, 1.3, .02), c, (0, 0, .65), smooth=False); b = bmesh.new(); p = [b.verts.new(v) for v in ((-1.1, -.85, 1.3), (1.1, -.85, 1.3), (1.1, .85, 1.3), (-1.1, .85, 1.3), (-1.1, 0, 2.05), (1.1, 0, 2.05))]; [b.faces.new([p[i] for i in f]) for f in ((0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0))]; q.add(b, roof, smooth=False); q.add(box(.42, .04, .85, .01), WOOD2, (-.45, -.66, .43), smooth=False, kind="wood"); q.add(box(.5, .04, .45, .01), glow("#ffe89a", .9), (.42, -.66, .75), smooth=False)
def flame(q, k=1.0): q.add(lathe([(0, 0), (.11 * k, .08 * k), (.13 * k, .18 * k), (.07 * k, .36 * k), (0, .52 * k)], "z", 20), glow("#ff8a2a", 1.2)); q.add(lathe([(0, .02 * k), (.06 * k, .08 * k), (.07 * k, .15 * k), (0, .30 * k)], "z", 16), glow("#ffe89a", 1.4), (0, -.08 * k, 0))
def hand(q, glove=False, tip=None, c="#b07850", sleeve="#3f7fa8"):
    """A pointing hand from above; the finger tip is at 0. Lean it with rot=(0, .7, 0)."""
    c = "#b5384f" if glove else c; r = lambda a, b, w: q.add(rod(a, b, w, 16), c); r((0, 0, .11), (0, 0, .78), .11); q.add(box(.66, .36, .52, .13), c, (.20, .04, 1.0)); [r((.20 + .19 * i, -.17, .80), (.20 + .19 * i, -.17, 1.04), .10) for i in range(3)]; r((-.10, -.18, 1.12), (.22, -.24, .92), .10); q.add(cyl(.20, .30, "z", 24, at=(.22, .04, 1.36)), c); q.add(cyl(.30, .75, "z", 28, r2=.36, at=(.24, .04, 1.80), bev=.03), "#f3ead6" if glove else sleeve)
    if not glove: q.add(ball(.075, (0, -.075, .16), (1, .5, 1.4), sub=2), "#f0cdb4")
    if tip: q.add(ball(.125, (0, 0, .11)), tip, kind="metal")
