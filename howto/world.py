"""An Indian hill valley: railway line, tea-green terraces, red earth, stone wall, station hut, palms and an arched bridge."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector, noise
from look import *

G = 1.676 / 2      # half of the Indian broad gauge
RAIL = .62         # height of the top of the rail


def height(x, y):
    n = lambda s, o=0: noise.fractal(Vector((x * s + o, y * s, o)), 1, 2, 4)
    if y < 6.5: return -.02 + .03 * n(.4)
    d = y - 6.5; h = 17 * (1 - math.exp(-d / 62)) * (1 + .75 * n(.016, 3)) + .5 * n(.12, 8) * min(1, d / 8)
    h = max(h, .02); st = 1.15; q = h / st; f = q - math.floor(q); h2 = st * (math.floor(q) + max(0, min(1, (f - .72) / .28))); return h2 * min(1, d / 5) + h * (1 - min(1, d / 5))


def build(seed=3, rail=True):
    r = random.Random(seed); C = bpy.context.scene.collection
    # ground and terraces
    b = bmesh.new(); xs = np.concatenate([np.linspace(-230, -40, 70)[:-1], np.linspace(-40, 40, 200)[:-1], np.linspace(40, 230, 70)]); ys = np.concatenate([np.linspace(-60, 6, 24)[:-1], np.linspace(6, 90, 230)[:-1], np.linspace(90, 240, 90)])
    g = [[b.verts.new((x, y, height(x, y))) for x in xs] for y in ys]
    for i in range(len(ys) - 1):
        for j in range(len(xs) - 1): b.faces.new((g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]))
    land = obj("land", b, None, smooth=True); me = land.data; me.materials.append(mat(["#7a4a30", "#a4623d", "#b97648", "#c58a58"], "ground", .35)); me.materials.append(mat(["#2f6b34", "#418043", "#59954a", "#7fae52"], "ground", .12)); me.materials.append(mat(["#4e8a3c", "#67a046", "#86b552"], "ground", .4))
    for p in me.polygons: y = p.center.y; p.material_index = 1 if y > 9 else 2 if y > 5.2 + .9 * noise.noise(Vector((p.center.x * .3, 0, 0))) or y < -9 else 0
    far = mat(["#4d8a72", "#5f9a80", "#78ab8d"], "ground", .03)
    for i in range(7):   # far mountains
        b = bmesh.new(); bmesh.ops.create_cone(b, segments=40, radius1=150, radius2=0, depth=1, cap_ends=False)
        bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=5, use_grid_fill=True)
        for v in b.verts: d = Vector((v.co.x, v.co.y)).length / 150; v.co.z = (75 + 22 * (i * 7 % 5)) * max(0, 1 - d) ** 1.25 * (1 + .5 * noise.fractal(v.co * .02 + Vector((i * 9, 0, 0)), 1, 2, 4))
        obj("far", b, far, at=(-390 + 130 * i, 330 + 40 * (i % 3), -4), smooth=True)
    # railway line
    if rail:
        b = bmesh.new(); prof = [(-2.5, 0), (-1.75, .34), (1.75, .34), (2.5, 0)]; L = 95; A, B = ([b.verts.new((x, y, z)) for y, z in prof] for x in (-L, L))
        for i in range(3): b.faces.new((A[i], B[i], B[i + 1], A[i + 1]))
        obj("bed", b, mat(["#6c5d55", "#8c7c70", "#a89788"], "ground", 1.5))
    else: road()
    st = []
    for k in range(5):
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=1, radius=.075)
        for v in q.verts: v.co *= r.uniform(.65, 1.25)
        me = bpy.data.meshes.new("stone"); q.to_mesh(me); q.free(); me.materials.append(mat(["#77706c", "#948a83", "#b0a498", "#87695a", "#a59a92"][k])); st.append(me)
    if rail:
        for i in range(9500):
            x, y = r.gauss(0, 7) if i % 3 == 0 else r.uniform(-24, 62), r.uniform(-2.45, 2.45); z = .34 if abs(y) < 1.75 else .34 * (2.5 - abs(y)) / .75
            put("s", st[i % 5], at=(x, y, z + .01), rot=(r.random() * 6, r.random() * 6, 0), scale=r.uniform(.5, 1.05), idx=5000 + i % 900)
        sl = box(.26, 2.7, .2, .02); me = bpy.data.meshes.new("sleeper"); sl.to_mesh(me); sl.free(); me.materials.append(mat("#b9ab98", "metal"))
        for i in range(-130, 131): put("sl", me, at=(i * .65, 0, .36), idx=6000 + i)
        for s in (-1, 1):
            for w, h, z in ((.15, .02, .47), (.02, .13, .535), (.072, .04, RAIL - .02)): obj("rail", box(190, w, h, 0), mat("#8f7a6c" if h > .1 or w > .1 else "#cfd3d6", "metal"), at=(0, s * (G + .036), z), idx=6900 + s)
    # pebbles and tufts on the red earth
    grass = []
    for k in range(3):
        q = bmesh.new()
        for i in range(9):
            a, l = r.random() * 6.28, r.uniform(.12, .34); c = Vector((r.gauss(0, .05), r.gauss(0, .05), 0)); d = Vector((math.cos(a), math.sin(a), 0)); w = Vector((-d.y, d.x, 0)) * .014
            q.faces.new([q.verts.new(p) for p in (c - w, c + w, c + d * l * .4 + Vector((0, 0, l)))])
        me = bpy.data.meshes.new("tuft"); q.to_mesh(me); q.free(); me.materials.append(mat(["#4f8f3a", "#6faa45", "#8dbd52"][k])); grass.append(me)
    for i in range(3200):
        x = r.uniform(-24, 62); y = r.choice([r.uniform(3.6, 8.5), r.uniform(-9, -3.2)]); put("t", grass[i % 3], at=(x, y, max(0, height(x, y))), rot=(0, 0, r.random() * 6), scale=r.uniform(.5, 1.5) * (1 if y > 4.6 else .6), idx=0)
    for i in range(900): put("p", st[i % 5], at=(r.uniform(-18, 60), r.choice([r.uniform(2.6, 5), r.uniform(-9, -2.7)]), .02), rot=(r.random() * 6, 0, 0), scale=r.uniform(.4, 1.3), idx=7100 + i)
    # stone wall
    sm = [mat(c, "metal") for c in ("#a08872", "#8d7765", "#b29a80", "#98826f")]
    for row in range(3):
        x = -40 + row * .3
        while x < 75:
            w = r.uniform(.45, .95); obj("w", box(w - .03, .42, .27, .05), sm[r.randrange(4)], at=(x + w / 2, 6.6 + r.uniform(-.03, .03), .12 + .28 * row), idx=7600 + r.randrange(300)); x += w
    # trees
    def tree(x, y, h, kind):
        z = height(x, y); tr = mat("#7a5a40", "wood")
        if kind:   # palm
            b = bmesh.new(); p = Vector((0, 0, 0))
            for i in range(9): q = Vector((.05 * h * math.sin(i * .28), 0, h * (i + 1) / 9)); rod(p, q, .15 - .008 * i, 8, b); p = q
            obj("trunk", b, tr, at=(x, y, z)); b = bmesh.new()
            for i in range(11):
                a = i * 2.4 + r.random(); d = Vector((math.cos(a), math.sin(a), 0)); w = Vector((-d.y, d.x, 0)); L = r.uniform(1.9, 2.6); pts = [p + d * L * t + Vector((0, 0, .75 * math.sin(2.6 * t) - 1.35 * t * t)) for t in np.linspace(0, 1, 9)]
                for j in range(8):
                    for sg in (-1, 1): b.faces.new([b.verts.new(q) for q in (pts[j], pts[j] * .4 + pts[j + 1] * .6, pts[j] * .5 + pts[j + 1] * .5 + sg * w * (.55 - .045 * j) + Vector((0, 0, -.22)))])
            obj("fronds", b, mat(["#2f7238", "#4a9043", "#79b04e"], "ground", 1.2), at=(x, y, z))
        else:
            b = bmesh.new(); rod((0, 0, 0), (.1, 0, h * .55), .11 * h / 4, 8, b); rod((.1, 0, h * .4), (.5, .1, h * .7), .06 * h / 4, 6, b); obj("trunk", b, tr, at=(x, y, z)); b = bmesh.new()
            for i in range(12): ball(h * r.uniform(.10, .2), (r.gauss(.1, h * .16), r.gauss(0, h * .13), h * r.uniform(.55, .98)), (1, 1, .75), b, 3 if y < 20 else 2)
            for v in b.verts: v.co += .05 * h * noise.noise_vector(v.co * 22 / h) + .03 * h * noise.noise_vector(v.co * 6 / h)
            obj("crown", b, mat(["#2d6a35", "#458a40", "#6da84a"], "ground", 1.1), at=(x, y, z))
    for x, y, h, k in ((-7.5, 8.6, 6.5, 1), (-5.4, 10, 5.2, 1), (9.4, 9, 6.8, 1), (4.5, 12, 4.2, 0), (-11, 12, 5, 0), (13, 13, 5, 0), (-2, 19, 4.5, 0), (18, 9, 5, 0), (-17, 9, 6, 1), (24, 10, 6, 1), (29, 8.8, 5.5, 1), (35, 12, 5, 0), (41, 9, 6.5, 1), (47, 11, 5, 0), (54, 9, 6, 1)): tree(x, y, h, k)
    for i in range(150): y = r.uniform(24, 120); tree(r.uniform(-1, 1) * (16 + y * .8), y, r.uniform(2.6, 4.5), 0)
    return land


def road():
    """A village road in place of the railway."""
    obj("road", box(190, 4.4, .08, 0), mat(["#5d5a5e", "#6d6a6d", "#7b7879"], "ground", 1.2), at=(0, 0, .03))
    for s in (-1, 1): obj("edge", box(190, .09, .01, 0), mat("#efe8d8"), at=(0, s * 2.0, .076))
    for i in range(-45, 46): obj("dash", box(1.1, .11, .01, 0), mat("#efe8d8"), at=(i * 2.1, 0, .076))


def sky(w, h, horizon, t=0):
    """Painted sky with soft clouds (BGR float)."""
    import cv2
    y = np.clip(np.arange(h, dtype=np.float32) / max(1, horizon), 0, 1)[:, None, None]; f = np.array([206, 152, 92], np.float32) * (1 - y) + np.array([232, 210, 176], np.float32) * y; f = np.repeat(f, w, 1)
    r = np.random.default_rng(4); m = np.zeros((h, w), np.float32)
    for i in range(7):
        cx, cy, s = r.random() * w * 1.4 - .2 * w + t * 6 * w / 1080, horizon * r.uniform(.12, .8), r.uniform(.05, .11) * w
        for j in range(9): cv2.ellipse(m, (int(cx + r.normal(0, s * 1.1)), int(cy + r.normal(0, s * .13))), (int(s * r.uniform(.35, .8)), int(s * r.uniform(.16, .32))), 0, 0, 360, 1, -1, cv2.LINE_AA)
    m2 = cv2.GaussianBlur(m, (0, 0), w / 400)[..., None]; low = np.roll(m2, -int(w * .012), 0); body = np.array([244, 246, 250], np.float32) * low + np.array([226, 208, 190], np.float32) * (1 - low)
    f = f * (1 - .92 * m2) + body * .92 * m2; b = cv2.resize(r.normal(0, 1, (h // 10, w // 60 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)[..., None]; return f + 2.2 * b
