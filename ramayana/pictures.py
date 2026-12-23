"""Stand-in pictures for testing the renderer without the picture model (make.py --fake)."""
from pathlib import Path
import cv2, numpy as np


def make(ep, cache: Path, shapes):
    cache.mkdir(parents=True, exist_ok=True)
    for pi, p in enumerate(ep["parts"]):
        for si, s in enumerate(p["shots"]):
            for sh in shapes:
                w, h = (1024, 576) if sh == "wide" else (576, 1024); r = np.random.default_rng(pi * 100 + si); y = np.linspace(0, 1, h)[:, None, None]
                im = ((1 - y) * r.uniform(20, 120, 3) + y * r.uniform(60, 220, 3) + np.zeros((h, w, 1))).astype(np.uint8).copy()
                for _ in range(6): cv2.circle(im, (int(r.uniform(0, w)), int(r.uniform(h * .4, h))), int(r.uniform(30, 160)), r.uniform(0, 255, 3).tolist(), -1)
                f = cache / f"fake{pi}_{si}_{sh}.jpg"; cv2.imwrite(str(f), im); s[sh] = str(f)
                cv2.imwrite(str(f.with_suffix(".png")), np.tile(np.linspace(0, 255, h)[:, None], (1, w)).astype(np.uint8))
