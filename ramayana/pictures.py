"""One picture and one depth map per shot and shape. Pictures are cached by prompt, so an edit
to one shot only redraws that shot."""
import base64, hashlib, io, os, time
from pathlib import Path
import cv2, httpx, numpy as np
from PIL import Image
from script import CH

SIZES = {"wide": (1344, 768), "tall": (768, 1344)}
BASE = "https://ai.api.nvidia.com/v1/genai/"
MODELS = [("black-forest-labs/flux.1-dev", {"mode": "base", "cfg_scale": 3.5, "steps": 40}),
          ("black-forest-labs/flux.1-schnell", {"steps": 4})]
dead = set()


def _ask(prompt, shape, seed):
    w, h = SIZES[shape]; err = ""
    for name, extra in MODELS:
        if name in dead: continue
        for attempt in range(6):
            r = httpx.post(BASE + name, timeout=180, headers={"Accept": "application/json",
                "Authorization": f"Bearer {os.environ['NVIDIA_API_KEY']}"},
                json={"prompt": prompt, "width": w, "height": h, "seed": seed + attempt, **extra})
            if r.status_code == 200:
                a = r.json()["artifacts"][0]
                im = Image.open(io.BytesIO(base64.b64decode(a["base64"]))).convert("RGB")
                if np.asarray(im).std() > 8: return im
                err = f"{name}: blank picture ({a.get('finishReason')})"; continue
            err = f"{name}: {r.status_code} {r.text[:200]}"; print(err, flush=True)
            if r.status_code in (400, 401, 403, 404, 410, 422): dead.add(name); break
            time.sleep(15 * (attempt + 1))
    raise RuntimeError(err or "no picture model available")


def _fake(seed, shape):
    """Stand-in picture, only for testing the renderer without the picture service."""
    w, h = SIZES[shape]; r = np.random.default_rng(seed)
    y = np.linspace(0, 1, h)[:, None, None]
    im = (1 - y) * r.uniform(20, 120, 3) + y * r.uniform(60, 220, 3) + np.zeros((h, w, 1))
    im = im.astype(np.uint8).copy()
    for _ in range(7):
        cv2.circle(im, (int(r.uniform(0, w)), int(r.uniform(h * .4, h))), int(r.uniform(40, 200)), r.uniform(0, 255, 3).tolist(), -1)
    return Image.fromarray(im)


def path(cache: Path, shot, shape): 
    prompt = f"{shot['prompt']}. {CH['style']}"
    return prompt, cache / f"{hashlib.sha1((prompt + shape).encode()).hexdigest()[:16]}.jpg"


def make(ep, cache: Path, shapes, fake=False):
    cache.mkdir(parents=True, exist_ok=True); todo = []
    for pi, p in enumerate(ep["parts"]):
        for si, s in enumerate(p["shots"]):
            for shape in shapes:
                prompt, f = path(cache, s, shape); s[shape] = str(f)
                if not f.exists():
                    seed = 1000 * pi + 10 * si + 7
                    (_fake(seed, shape) if fake else _ask(prompt, shape, seed)).save(f, quality=95)
                    print("picture", pi + 1, si + 1, shape, flush=True)
                if not f.with_suffix(".png").exists(): todo.append(f)
    if not todo: return
    if fake:
        for f in todo:
            w, h = Image.open(f).size
            d = np.tile(np.linspace(0, 255, h)[:, None], (1, w)).astype(np.uint8); cv2.imwrite(str(f.with_suffix(".png")), d)
        return
    from transformers import pipeline
    est = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf")
    for f in todo:
        d = np.asarray(est(Image.open(f))["depth"]).astype(np.float32)
        d = (d - d.min()) / max(1e-6, d.max() - d.min()) * 255
        cv2.imwrite(str(f.with_suffix(".png")), d.astype(np.uint8))
