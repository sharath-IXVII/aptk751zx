"""The hand-painted look. Blender gives the raw layers (paint colour, sunlight, normals, depth, part numbers);
ink() turns them into flat painted shading, soft distance haze and drawn outlines."""
import math
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector

_m, _id = {}, [0]


def reset(w, h, spp=8):
    bpy.ops.wm.read_factory_settings(use_empty=True); import addon_utils; addon_utils.enable("cycles"); _m.clear(); _id[0] = 0
    s = bpy.context.scene; s.render.engine = "CYCLES"; c = s.cycles; c.samples = spp; c.use_denoising = False; c.max_bounces = 4; c.diffuse_bounces = 0; c.glossy_bounces = 0; c.transparent_max_bounces = 4
    c.use_adaptive_sampling = False; c.pixel_filter_type = "BLACKMAN_HARRIS"; c.filter_width = 1.2; s.render.use_persistent_data = True
    s.render.film_transparent = True; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    v = s.view_layers[0]; v.use_pass_diffuse_color = v.use_pass_diffuse_direct = v.use_pass_normal = v.use_pass_z = v.use_pass_object_index = v.use_pass_emit = True
    s.render.image_settings.media_type = "MULTI_LAYER_IMAGE"; s.render.image_settings.file_format = "OPEN_EXR_MULTILAYER"; s.render.image_settings.color_depth = "32"; s.render.image_settings.use_exr_interleave = True; s.render.image_settings.exr_codec = "ZIPS"
    sun = bpy.data.lights.new("sun", "SUN"); sun.energy = math.pi; sun.angle = 0; o = bpy.data.objects.new("sun", sun); s.collection.objects.link(o); o.rotation_euler = (math.radians(42), math.radians(-28), 0)
    cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); s.collection.objects.link(co); s.camera = co; cam.clip_end = 900; cam.clip_start = .02; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36
    return s


def lin(h):
    h = h.lstrip("#"); return tuple((lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)


def mat(col, kind="paint", scale=None, glow=0):
    """A painted material. col: '#hex' or several from dark to light. kind: paint, wood, metal, ground (world-sized brush marks)."""
    cols = [col] if isinstance(col, str) else list(col); key = (*cols, kind, scale, glow)
    if key in _m: return _m[key]
    m = bpy.data.materials.new(str(key)[:60]); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new("ShaderNodeOutputMaterial")
    if len(cols) == 1:
        c = np.array(lin(cols[0])[:3]); k = {"paint": .10, "wood": .24, "metal": .12, "ground": .2}[kind]; cols = [tuple(c * (1 - k)) + (1,), tuple(c) + (1,), tuple(np.minimum(1, c * (1 + k * .8))) + (1,)]
    else: cols = [lin(c) for c in cols]
    tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); no = n.new("ShaderNodeTexNoise"); rp = n.new("ShaderNodeValToRGB")
    l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], no.inputs[0]); l.new(no.outputs[0], rp.inputs[0])
    sc = scale or {"paint": 1.6, "wood": 3, "metal": 2, "ground": .5}[kind]; mp.inputs["Scale"].default_value = (sc * .12, sc * 5, sc * 5) if kind == "wood" else (sc, sc, sc)
    no.inputs["Detail"].default_value = 5; no.inputs["Roughness"].default_value = .62
    e = rp.color_ramp.elements; k = len(cols); rp.color_ramp.interpolation = "EASE"
    while len(e) < k: e.new(.5)
    for i, c in enumerate(cols): e[i].position = .5 if k == 1 else .33 + .34 * i / (k - 1); e[i].color = c
    if glow: b = n.new("ShaderNodeEmission"); b.inputs["Strength"].default_value = glow
    else: b = n.new("ShaderNodeBsdfDiffuse")
    l.new(rp.outputs[0], b.inputs[0]); l.new(b.outputs[0], out.inputs[0]); _m[key] = m; return m


def obj(name, bm, m, parent=None, at=(0, 0, 0), rot=(0, 0, 0), smooth=False, idx=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth()
    return put(name, me, m, parent, at, rot, idx)


def put(name, me, m=None, parent=None, at=(0, 0, 0), rot=(0, 0, 0), idx=None, scale=1):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location, o.rotation_euler = at, rot; o.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    if m and not me.materials: me.materials.append(m)
    _id[0] += 1; o.pass_index = _id[0] % 4000 + 1 if idx is None else idx
    if parent: o.parent = parent
    return o


def empty(name, parent=None, at=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.location = at
    if parent: o.parent = parent
    return o


def box(sx, sy, sz, bev=.02, bm=None, at=(0, 0, 0)):
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1, matrix=Matrix.Translation(at) @ Matrix.Diagonal((sx, sy, sz, 1)))
    if bev: bmesh.ops.bevel(b, geom=b.edges[:], offset=bev, segments=1, affect="EDGES")
    return _into(bm, b)


def _into(bm, b):
    if bm is None: return b
    me = bpy.data.meshes.new("t"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me); return bm


AX = {"x": Matrix.Rotation(math.pi / 2, 4, "Y"), "y": Matrix.Rotation(-math.pi / 2, 4, "X"), "z": Matrix.Identity(4)}


def lathe(prof, axis="z", seg=48, bm=None, at=(0, 0, 0), a0=0, a1=2 * math.pi):
    """Spin a list of (radius, height) into a solid. Closed profile: repeat the first point."""
    b = bmesh.new(); full = abs(a1 - a0 - 2 * math.pi) < 1e-6; n = seg if full else seg + 1; M = Matrix.Translation(at) @ AX[axis]; ring = []
    for i in range(n):
        a = a0 + (a1 - a0) * i / seg; ring.append([b.verts.new(M @ Vector((r * math.cos(a), r * math.sin(a), h))) for r, h in prof])
    for i in range(seg):
        A, B = ring[i], ring[(i + 1) % n]
        for j in range(len(prof) - 1): b.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
    if not full:
        for q in (ring[0], ring[-1]): b.faces.new(q[:-1] if prof[0] == prof[-1] else q)
    bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return _into(bm, b)


def cyl(r, h, axis="z", seg=32, bm=None, at=(0, 0, 0), bev=.0, r2=None):
    r2 = r if r2 is None else r2; p = [(0, -h / 2), (r - bev, -h / 2), (r, -h / 2 + bev), (r2, h / 2 - bev), (r2 - bev, h / 2), (0, h / 2)]
    return lathe([q for i, q in enumerate(p) if i == 0 or q != p[i - 1]], axis, seg, bm, at)


def ringm(ro, ri, h, axis="z", seg=48, bm=None, at=(0, 0, 0), **k):
    return lathe([(ri, -h / 2), (ro, -h / 2), (ro, h / 2), (ri, h / 2), (ri, -h / 2)], axis, seg, bm, at, **k)


def rod(p, q, r, seg=12, bm=None):
    p, q = Vector(p), Vector(q); d = q - p; b = bmesh.new(); M = Matrix.Translation((p + q) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    bmesh.ops.create_cone(b, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=d.length, matrix=M); return _into(bm, b)


def ball(r, at=(0, 0, 0), sq=(1, 1, 1), bm=None, sub=3):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r, matrix=Matrix.Translation(at) @ Matrix.Diagonal((*sq, 1))); return _into(bm, b)


def gear(teeth, r, h, axis="y", depth=None, hole=0, bm=None, at=(0, 0, 0)):
    d = depth or 2.2 * r / teeth; b = bmesh.new(); M = Matrix.Translation(at) @ AX[axis]; pts = []
    for i in range(teeth):
        for f, rr in ((-.27, r - d / 2), (-.14, r + d / 2), (.14, r + d / 2), (.27, r - d / 2)):
            a = 2 * math.pi * (i + f) / teeth; pts.append((rr * math.cos(a), rr * math.sin(a)))
    lo, hi = ([b.verts.new(M @ Vector((x, y, z))) for x, y in pts] for z in (-h / 2, h / 2)); n = len(pts)
    if hole:
        il, ih = ([b.verts.new(M @ Vector((hole * math.cos(math.atan2(y, x)), hole * math.sin(math.atan2(y, x)), z))) for x, y in pts] for z in (-h / 2, h / 2))
        for i in range(n):
            j = (i + 1) % n; b.faces.new((lo[i], lo[j], il[j], il[i])); b.faces.new((hi[i], hi[j], ih[j], ih[i])); b.faces.new((il[i], il[j], ih[j], ih[i]))
    else: b.faces.new(lo); b.faces.new(hi)
    for i in range(n): j = (i + 1) % n; b.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return _into(bm, b)


def aim(at, look, mm=50, roll=0):
    o = bpy.context.scene.camera; o.location = at; o.data.lens = mm; o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = (Vector(look) - Vector(at)).to_track_quat("-Z", "Y") @ Matrix.Rotation(roll, 3, "Z").to_quaternion()


def read(path):
    import OpenEXR
    with OpenEXR.File(str(path), separate_channels=True) as f: ch = {k: v.pixels for k, v in f.channels().items()}
    g = lambda n, c: np.stack([next(v for k, v in ch.items() if k.endswith(f".{n}.{x}")) for x in c], -1).astype(np.float32)
    names = {k.split(".")[-2] for k in ch}; pick = lambda *o: next(x for x in o if x in names)
    return dict(col=g(pick("DiffCol", "Diffuse Color"), "RGB"), sun=g(pick("DiffDir", "Diffuse Direct"), "RGB")[..., 0], nor=g("Normal", "XYZ"), z=g(pick("Depth", "Z"), "Z")[..., 0] if any(k.endswith("Depth.Z") for k in ch) else g(pick("Depth", "Z"), "V")[..., 0],
                idx=next(v for k, v in ch.items() if ".IndexOB." in k or "Object Index" in k).astype(np.float32), emit=g(pick("Emit", "Emission"), "RGB"), a=next(v for k, v in ch.items() if k.endswith("Combined.A")).astype(np.float32))


def ink(L, sky, haze=(.62, .74, .80), far=(45, 420), line=1.0):
    """Layers -> painted picture (float BGR 0..255). sky: BGR float image of the same size."""
    import cv2
    a = np.clip(L["a"], 0, 1)[..., None]; col = L["col"] / np.maximum(a, 1e-3); z = np.where(L["z"] > 1e5, 1e4, L["z"]); s = L["sun"] / np.maximum(a[..., 0], 1e-3)
    step = lambda x, lo, hi: (lambda q: q * q * (3 - 2 * q))(np.clip((x - lo) / (hi - lo), 0, 1))
    lit = .62 * step(s, .10, .20) + .38 * step(s, .52, .66); shade = np.array([.60, .66, .86], np.float32); up = (.5 + .5 * L["nor"][..., 2:3])
    x = col * (shade * (.62 + .30 * up) * (1 - lit[..., None]) + np.array([1.22, 1.15, 1.03], np.float32) * lit[..., None]) + L["emit"] / np.maximum(a, 1e-3)
    f = step(z, *far)[..., None] * .72; x = x * (1 - f) + np.array(haze, np.float32) ** 2.2 * f
    x = np.clip(x, 0, 1.2); x = np.where(x <= .0031308, x * 12.92, 1.055 * np.maximum(x, 1e-6) ** (1 / 2.4) - .055)[..., ::-1] * 255
    # outlines: where the part, the direction or the distance changes suddenly
    H = z.shape[0]; e = np.zeros_like(z); n = L["nor"]
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        sh = lambda q: np.roll(np.roll(q, -dy, 0), -dx, 1); z2 = sh(z); zm = np.minimum(z, z2)
        part = (np.abs(L["idx"] - sh(L["idx"])) > .5) * .9; turn = step(1 - (n * sh(n)).sum(-1), .22, .55) * .8; gap = step(np.abs(z - z2) / zm, .035, .09)
        q = np.maximum(np.maximum(part, turn), gap) * np.clip(1.15 - zm / 170, .0, 1); e = np.maximum(e, np.maximum(q, 0))
    soft = (L["idx"] < .5) & (a[..., 0] > .5); e = np.where(soft, e * .12, e)   # grass is painted, not outlined
    e[:2] = e[-2:] = 0; e[:, :2] = e[:, -2:] = 0
    w = line * H / 1920; near = np.clip(1 - z / 60, 0, 1); thick = cv2.dilate(e.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    e = np.maximum(e, thick * near * min(1, w)); e = cv2.GaussianBlur(e.astype(np.float32), (0, 0), .7 * max(w, .6)); e = np.clip(e * 1.25, 0, 1)[..., None]
    x = x * (1 - .86 * e) + np.array([34, 26, 30], np.float32) * .86 * e; x = sky * (1 - a) + x * a
    return np.clip(x, 0, 255).astype(np.float32)
