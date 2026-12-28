"""The film look (a second look beside ink()): real materials, soft shadows, light from the sky and from lamps, wet reflections, mist, glow, colour grading.
Use: after the Movie is built, stage(scene, mood); then render to EXR as usual and finish(layers, mood)."""
import math
import bpy
import numpy as np
from mathutils import Vector
import look
from look import lin

MOODS = {
 "rain": dict(top=(.030, .050, .105), low=(.17, .20, .27), power=1.35, sun=(.62, .72, .95), sun_e=.8, sun_soft=25, mist=(.115, .15, .225), near=12, far=130, lift=(1.10, 1.0, .93), wet=True, lamps=True),
 "day": dict(top=(.12, .30, .68), low=(.70, .80, .92), power=.85, sun=(1.0, .86, .66), sun_e=4.2, sun_soft=2.5, mist=(.55, .66, .78), near=35, far=420, lift=(.96, 1.0, 1.05), wet=False, lamps=False)}


def _pbr(m, key, wet):
    """Turns a painted material into a physical one, with the same colours."""
    cols, kind, scale, glow = key[:-3], key[-3], key[-2], key[-1]; t = m.node_tree; n, l = t.nodes, t.links; rp = next(x for x in n if x.type == "VALTORGB"); no = next(x for x in n if x.type == "TEX_NOISE"); out = next(x for x in n if x.type == "OUTPUT_MATERIAL")
    if glow and glow >= .7:
        e = next(x for x in n if x.type == "EMISSION"); e.inputs["Strength"].default_value = 1.6 * glow; return
    b = n.new("ShaderNodeBsdfPrincipled"); l.new(rp.outputs[0], b.inputs["Base Color"]); single = len(cols) == 1; c = np.array(lin(cols[0])[:3]); grey = c.max() - c.min() < .12
    if kind == "metal" and single: b.inputs["Metallic"].default_value = .92 if c.max() > .12 or not grey else .5; b.inputs["Roughness"].default_value = .28 if c.max() > .3 else .38
    elif kind == "paint" and single and c.max() > .35 and not grey: b.inputs["Roughness"].default_value = .38; b.inputs["Coat Weight"].default_value = 1; b.inputs["Coat Roughness"].default_value = .06
    elif kind == "wood": b.inputs["Roughness"].default_value = .55
    else: b.inputs["Roughness"].default_value = .78
    if kind in ("ground", "wood") or not single:
        bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .35; bp.inputs["Distance"].default_value = .05; l.new(no.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
        if wet and kind == "ground": b.inputs["Roughness"].default_value = .45; b.inputs["Coat Weight"].default_value = .35; b.inputs["Coat Roughness"].default_value = .2
    l.new(b.outputs[0], out.inputs[0])


def water():
    """A wet road: dark asphalt under a thin film of water with small ripples."""
    m = bpy.data.materials.new("wet road"); m.use_nodes = True; t = m.node_tree; n, l = t.nodes, t.links; b = next(x for x in n if x.type == "BSDF_PRINCIPLED"); tc = n.new("ShaderNodeTexCoord"); no = n.new("ShaderNodeTexNoise"); big = n.new("ShaderNodeTexNoise"); rp = n.new("ShaderNodeValToRGB"); bp = n.new("ShaderNodeBump"); geo = n.new("ShaderNodeNewGeometry")
    l.new(geo.outputs["Position"], no.inputs[0]); l.new(geo.outputs["Position"], big.inputs[0]); no.inputs["Scale"].default_value = 9; no.inputs["Detail"].default_value = 3; big.inputs["Scale"].default_value = .55; l.new(big.outputs[0], rp.inputs[0]); rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .40, .62; rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (.02,) * 3 + (1,), (.26,) * 3 + (1,)
    l.new(rp.outputs[0], b.inputs["Roughness"]); b.inputs["Base Color"].default_value = (.018, .020, .024, 1); b.inputs["Specular IOR Level"].default_value = .8; bp.inputs["Strength"].default_value = .10; bp.inputs["Distance"].default_value = .02; l.new(no.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"]); return m


def drops():
    m = bpy.data.materials.new("water drops"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (.75, .85, .95, 1); b.inputs["Roughness"].default_value = .08; b.inputs["Alpha"].default_value = .55; return m


def streak():
    m = bpy.data.materials.new("rain streak"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (.8, .88, 1, 1); b.inputs["Alpha"].default_value = .28; b.inputs["Emission Color"].default_value = (.6, .72, .9, 1); b.inputs["Emission Strength"].default_value = .25; return m


def stage(film, mood, spp=24):
    M = MOODS[mood]; s = bpy.context.scene; c = s.cycles; c.samples = spp; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transparent_max_bounces = 8; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; s.render.film_transparent = False
    for key, m in list(look._m.items()): _pbr(m, key, M["wet"])
    for o in film.pools.get("dot", [])[:1]:   # flying straw and marks shine less
        m = o.data.materials[0]; next(x for x in m.node_tree.nodes if x.type == "EMISSION").inputs["Strength"].default_value = 1.1
    # the sky as a light
    w = bpy.data.worlds.new("sky"); s.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; bg = next(x for x in n if x.type == "BACKGROUND"); tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ"); rp = n.new("ShaderNodeValToRGB"); cl = n.new("ShaderNodeTexNoise"); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "SOFT_LIGHT"
    l.new(tc.outputs["Generated"], sep.inputs[0]); l.new(sep.outputs["Z"], rp.inputs[0]); rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .0, .55; rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*M["low"], 1), (*M["top"], 1); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.6, 1.6, 6); l.new(tc.outputs["Generated"], mp.inputs[0]); l.new(mp.outputs[0], cl.inputs[0]); cl.inputs["Detail"].default_value = 6
    mx.inputs["Factor"].default_value = .75; l.new(rp.outputs[0], mx.inputs[6]); l.new(cl.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = M["power"]
    sun = next(o for o in s.objects if o.type == "LIGHT" and o.data.type == "SUN"); sun.data.energy = M["sun_e"]; sun.data.color = M["sun"]; sun.data.angle = math.radians(M["sun_soft"])
    if M["wet"]:
        wm = water()
        for o in film.S["wet"].o if "wet" in film.S else (): o.data.materials.clear(); o.data.materials.append(wm)
        dm, sm = drops(), streak()
        for k, m, q in (("drop", dm, (.55, .55, .55)), ("wind", sm, (1.25, .30, .30))):
            for me in {o.data for o in film.pools.get(k, [])}: me.materials.clear(); me.materials.append(m); me.transform(__import__("mathutils").Matrix.Diagonal((*q, 1)))
    for o in s.objects:   # softer leaves
        if o.type == "MESH" and o.name.startswith("crown") and not o.get("soft"): o.data.shade_smooth(); o["soft"] = 1
    if M["lamps"]:   # street lamps along the wall, a warm light on the faces that travels with the picture
        iron = look.mat("#2b3036", "metal"); _pbr(iron, ("#2b3036", "metal", None, 0), True) if not any(x.type == "BSDF_PRINCIPLED" for x in iron.node_tree.nodes) else None; bulb = bpy.data.materials.new("bulb"); bulb.use_nodes = True; q = bulb.node_tree.nodes; e = q.new("ShaderNodeEmission"); e.inputs[0].default_value = (1, .62, .26, 1); e.inputs[1].default_value = 26; bulb.node_tree.links.new(e.outputs[0], next(x for x in q if x.type == "OUTPUT_MATERIAL").inputs[0])
        for i in range(-8, 9):
            x = 5.6 * i + 1.6; look.obj("lamp", look.cyl(.055, 4.0, "z", 14, at=(0, 0, 2.0)), iron, at=(x, 3.5, 0)); look.obj("lamp", look.rod((0, 0, 3.95), (0, -.9, 4.15), .04, 10), iron, at=(x, 3.5, 0)); look.obj("lamp", look.box(.22, .46, .09, .02, at=(0, -1.0, 4.18)), iron, at=(x, 3.5, 0)); look.obj("bulb", look.box(.17, .38, .03, 0, at=(0, -1.0, 4.12)), bulb, at=(x, 3.5, 0))
            L = bpy.data.lights.new("street", "SPOT"); L.energy = 900; L.color = (1, .60, .27); L.spot_size = math.radians(125); L.spot_blend = .8; L.shadow_soft_size = .2; o = bpy.data.objects.new("street", L); s.collection.objects.link(o); o.location = (x, 2.5, 4.05)
        L = bpy.data.lights.new("face", "AREA"); L.energy = 230; L.color = (1, .80, .58); L.size = 3; o = bpy.data.objects.new("face", L); s.collection.objects.link(o); o.parent = s.camera; o.location = (-2.6, 2.2, -1.0); o.rotation_euler = (math.radians(-22), math.radians(-24), 0)
    if M["lamps"] and "car" in film.S:   # head lamps and tail lamps that really shine
        for sd in (-1, 1):
            L = bpy.data.lights.new("head", "SPOT"); L.energy = 420; L.color = (1, .82, .55); L.spot_size = math.radians(62); L.spot_blend = .7; L.shadow_soft_size = .08; o = bpy.data.objects.new("head", L); s.collection.objects.link(o); o.parent = film.S["car"].e; o.location = (1.95, sd * .56, 1.05); o.rotation_euler = (0, math.radians(-90 + 9), 0)
            q = bpy.data.lights.new("tail", "POINT"); q.energy = 16; q.color = (1, .08, .04); q.shadow_soft_size = .06; o = bpy.data.objects.new("tail", q); s.collection.objects.link(o); o.parent = film.S["car"].e; o.location = (-2.1, sd * .66, .95)
            me = look.obj("tl", look.box(.05, .22, .12, .01), look.mat("#ff2a18", glow=1.31), parent=film.S["car"].e, at=(-2.0, sd * .66, .95)); me.data.materials[0].node_tree.nodes["Emission"].inputs["Strength"].default_value = 5


def read(path):
    import OpenEXR
    with OpenEXR.File(str(path), separate_channels=True) as f: ch = {k: v.pixels for k, v in f.channels().items()}
    g = lambda q: np.stack([next(v for k, v in ch.items() if q(k) and k.endswith("." + x)) for x in "RGB"], -1).astype(np.float32); z = next(v for k, v in ch.items() if k.endswith("Depth.Z") or k.endswith("Depth.V") or k.endswith(".Z.V")).astype(np.float32); return g(lambda k: "Combined" in k), z


def finish(img, z, mood, t=0):
    """Mist, glow round the lights, film curve, colour grading, a little grain. -> float BGR 0..255"""
    import cv2
    M = MOODS[mood]; H, W = z.shape; f = np.clip((np.where(z > 1e5, 1e4, z) - M["near"]) / (M["far"] - M["near"]), 0, 1); f = 1 - np.exp(-3.0 * f); sky = z > 1e5; f = np.where(sky, .30, f * .92)[..., None]; x = img * (1 - f) + np.array(M["mist"], np.float32) * f
    hot = np.clip(x - 1.0, 0, 12); glow = sum(cv2.GaussianBlur(hot, (0, 0), H * k) * a for k, a in ((.004, .35), (.014, .30), (.045, .28))); x = x + glow
    a, b, c, d, e = 2.51, .03, 2.43, .59, .14; y = x * 1.15; y = np.clip(y * (a * y + b) / (y * (c * y + d) + e), 0, 1); y = np.where(y <= .0031308, y * 12.92, 1.055 * np.maximum(y, 1e-6) ** (1 / 2.4) - .055)
    lum = y.mean(-1, keepdims=True); cool, warm = np.array([.92, 1.0, 1.10], np.float32), np.array(M["lift"], np.float32); y = y * (cool * (1 - lum) + warm * lum); y = lum + (y - lum) * 1.12; y = np.clip(y, 0, 1); y = y + .10 * (y * y * (3 - 2 * y) - y)
    u, v = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); y = y * (1 - .20 * np.clip(u * u * .5 + v * v * .6 - .25, 0, 1))[..., None]; g = np.random.default_rng(int(t * 30)).normal(0, .010, (H, W, 1)); return np.clip((y + g)[..., ::-1] * 255, 0, 255).astype(np.float32)
