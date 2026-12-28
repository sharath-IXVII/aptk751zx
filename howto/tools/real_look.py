"""Test pictures in the film look:  real_look.py TOPIC MOOD SIZE SPP t1,t2,...   (in the work folder, like look.sh)"""
import sys, json, time, importlib, cv2, numpy as np
sys.path[:0] = ["howto", "ramayana"]; topic, mood, W, spp, ts = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(","); sys.argv = ["x"]
import look, world, real, bpy, studio
st = importlib.import_module("story_" + topic); T = json.load(open("build/how/timeline.json")); H = W * 16 // 9 // 2 * 2; s = look.reset(W, H, spp); m = importlib.import_module(st.MODEL).Movie(T); real.stage(m, mood, spp); cap = studio.Captions(T, st, (W, H))
for t in ts:
    t0 = time.time(); m.pose(float(t)); s.render.filepath = f"/tmp/real_{topic}_{t}.exr"; bpy.ops.render.render(write_still=True); x = real.finish(*real.read(s.render.filepath), mood, float(t)); x = studio.brand(cap.lay(x, float(t)), (W, H)); cv2.imwrite(f"build/how/real_{t}.jpg", x.astype(np.uint8), [1, 95]); print("real", t, round(time.time() - t0, 1), "s", flush=True)
