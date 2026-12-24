"""Turn one still into a moving film shot: depth camera, drifting mist, sparks, light, grain."""
import subprocess
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 24
FONTS = Path(__file__).parent / "fonts"
F = lambda name, size: ImageFont.truetype(str(next(FONTS.glob(name + "*"))), size)
OUT = {"wide": (1920, 1080), "tall": (1080, 1920)}
PIC = {"wide": (1920, 816), "tall": (1080, 1920)}   # wide films are letterboxed to 2.35:1
GOLD = (236, 190, 104)


def _noise(rng, w, h):
    x = np.zeros((h, w), np.float32)
    for k in (3, 6, 12): x += cv2.resize(rng.random((k, k * 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) / k * 3
    x -= x.min(); return x / x.max()


class Shot:
    def __init__(self, shot, shape, seed):
        self.s, self.shape = shot, shape; w, h = self.w, self.h = PIC[shape]
        im = cv2.imread(shot[shape]); d = cv2.imread(str(Path(shot[shape]).with_suffix(".png")), 0).astype(np.float32) / 255
        ih, iw = im.shape[:2]; k = max(w / iw, h / ih); size = (int(np.ceil(iw * k)), int(np.ceil(ih * k)))
        im = cv2.resize(im, size, interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -.35, 0)
        d = cv2.resize(d, size); x0 = (size[0] - w) // 2; y0 = int((size[1] - h) * .35)   # keep heads in frame
        self.im = im[y0:y0 + h, x0:x0 + w]; d = d[y0:y0 + h, x0:x0 + w]
        d = cv2.dilate(d, np.ones((9, 9))); self.d = cv2.GaussianBlur(d, (0, 0), 11)
        self.gx, self.gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        r = self.r = np.random.default_rng(seed); self.fog = np.tile(_noise(r, w, h), (1, 2)); self.fog = np.minimum(self.fog, self.fog[:, ::-1])
        self.far = (1 - self.d) ** 1.5
        yy, xx = (self.gy / h - .5), (self.gx / w - .5); self.vig = (1 - .75 * np.clip(xx ** 2 + yy ** 2 - .08, 0, 1))[..., None]
        g = self.im.astype(np.float32); self.warm = np.clip((g[..., 2] - g[..., 0]) / 120, 0, 1) * np.clip((g.max(2) - 110) / 110, 0, 1)
        self.warm = cv2.GaussianBlur(self.warm, (0, 0), 7)[..., None]
        self.grain = [r.normal(0, 1.8, (h, w, 1)).astype(np.float32) for _ in range(5)]
        n = {"embers": 90, "petals": 45, "motes": 70, "dust": 45, "birds": 25}[shot["fx"]]
        self.p = r.random((n, 5)); self.dur = shot["dur"]

    def camera(self, u):
        e = u * u * (3 - 2 * u) * .5 + u * .5   # gentle ease, never fully still
        a = min(1.0, .55 + self.dur / 14)
        z, tx, ty = {"push": (.02 + .11 * e, 0, 0), "pull": (.13 - .11 * e, 0, 0), "left": (.07, .5 - e, 0),
                     "right": (.07, e - .5, 0), "rise": (.05 + .04 * e, 0, .5 - e)}[self.s["cam"]]
        return z * a + .02 * (1 - a), tx * a, ty * a

    def frame(self, i):
        w, h, d = self.w, self.h, self.d; t = i / FPS; u = min(1, t / self.dur); z, tx, ty = self.camera(u)
        sx, sy = .0012 * w * np.sin(t * .9), .0012 * w * np.sin(t * 1.3 + 1)
        zoom = 1 / (1 + z * (.55 + .75 * d) + .012); q = .042 * w; par = d - .45
        mx = (self.gx - w / 2) * zoom + w / 2 + (tx * q + sx) * par + tx * .02 * w
        my = (self.gy - h / 2) * zoom + h / 2 + (ty * q + sy) * par + ty * .02 * w
        f = cv2.remap(self.im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        off = int(t * w * .018) % w; fog = self.fog[:, off:off + w] * self.far * {"dread": .20, "sorrow": .20}.get(self.s["mood"], .15)
        tint = np.array((120, 130, 150) if self.s["mood"] in ("dread", "sorrow") else (150, 195, 235), np.float32)
        f += (tint - f * .6) * fog[..., None]
        fl = 1 + (.10 if self.s["fx"] == "embers" else .035) * (np.sin(t * 9.1) * .5 + np.sin(t * 13.7 + 2) * .3 + np.sin(t * 2.1)) * self.warm
        f *= fl
        if "lightning" in self.s["prompt"]:
            for s0 in (.3, .48, 2.6): f *= 1 + 1.1 * np.exp(-((t - s0) / .05) ** 2) if t < s0 else 1 + 1.1 * np.exp(-(t - s0) * 9)
        self._sparks(f, t); f *= self.vig; f += self.grain[i % 5]
        x = np.clip(f / 255, 0, 1); x = x + .10 * (x - .5) * (1 - np.abs(2 * x - 1))
        return np.clip(x * 255, 0, 255).astype(np.uint8)

    def _sparks(self, f, t):
        w, h, kind = self.w, self.h, self.s["fx"]
        for a, b, c, s, ph in self.p:
            if kind == "embers": x, y = a + .03 * np.sin(t * 1.7 + ph * 9) + .02 * t, 1.05 - (b + t * (.06 + .12 * c)) % 1.1; col, r0 = (40, 130, 255), 1 + 3 * s
            elif kind == "petals": x, y = a + .05 * np.sin(t + ph * 9), (b + t * (.07 + .07 * c)) % 1.1 - .05; col, r0 = (110, 120, 245) if ph < .6 else (90, 190, 250), 4 + 7 * s
            else: x, y = a + .012 * np.sin(t * .6 + ph * 9) + .008 * t, b + .015 * np.sin(t * .5 + ph * 7) - .008 * t; col, r0 = (150, 205, 250), 1 + 2.5 * s
            blur = 1 + 4 * (c > .88); r = r0 * blur * w / 1500 + .6; R = int(r * 2.2) + 1; X, Y = int((x % 1) * w), int((y % 1) * h)
            if X - R < 0 or Y - R < 0 or X + R >= w or Y + R >= h: continue
            gy, gx = np.mgrid[-R:R + 1, -R:R + 1]
            if kind == "petals": an = t * 1.5 + ph * 6; gx, gy = gx * np.cos(an) + gy * np.sin(an), (gy * np.cos(an) - gx * np.sin(an)) * 2.0
            g = np.exp(-((gx ** 2 + gy ** 2) / r ** 2) ** (2 if kind == "petals" else 1))[..., None]
            al = (.5 + .5 * np.sin(t * (2 + 3 * c) + ph * 9)) * (.9 if kind == "embers" else .35) / blur ** .7
            if kind == "petals": al = .85 / blur ** .5; reg = f[Y - R:Y + R + 1, X - R:X + R + 1]; reg += (np.array(col, np.float32) - reg) * g * al
            else: f[Y - R:Y + R + 1, X - R:X + R + 1] += np.array(col, np.float32) * g * al


def groups(words, size):
    """Split into caption groups at natural pauses."""
    out, cur = [], []
    for w in words:
        if cur and w[3] != cur[-1][3]: out.append(cur); cur = []
        cur.append(w)
        if len(cur) >= size or (w[0][-1] in ".?!," and len(cur) >= (2 if size < 6 else 5)) or w[0][-1] in ".?!": out.append(cur); cur = []
    if cur: out.append(cur)
    if size > 6:  # never leave one or two words alone on screen
        for i in range(len(out) - 1, 0, -1):
            if len(out[i]) < 3 and out[i][0][3] == out[i - 1][0][3] and len(out[i - 1]) + len(out[i]) < 15: out[i - 1] += out.pop(i)
    return out


def _text(img, xy, s, font, fill, sh=3, anchor="ls"):
    d = ImageDraw.Draw(img)
    d.text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=sh, stroke_fill=(0, 0, 0, 120)); d.text(xy, s, font=font, fill=fill, anchor=anchor)


class Captions:
    def __init__(self, shot, shape):
        self.shape, self.g, self.cache = shape, groups(shot["words"], 4 if shape == "tall" else 11), {}

    def at(self, t):
        for i, g in enumerate(self.g):
            end = self.g[i + 1][0][1] if i + 1 < len(self.g) else g[-1][2] + .4
            if g[0][1] - .05 <= t < min(end - .05, g[-1][2] + .5):
                k = next((j for j in range(len(g) - 1, -1, -1) if t >= g[j][1] - .03), 0) if self.shape == "tall" else 0
                if (i, k) not in self.cache: self.cache[i, k] = self.draw(g, k)
                return self.cache[i, k]

    def draw(self, g, k):
        W, H = OUT[self.shape]; im = Image.new("RGBA", (W, H)); who = g[0][3]
        if self.shape == "wide":
            _text(im, (W / 2, 1022), " ".join(w[0] for w in g), F("eb-garamond", 46), (245, 240, 228) if who == "NARRATOR" else GOLD, 2, "mm")
        else:
            f = F("eb-garamond", 84); lines, cur = [], []
            for j, w in enumerate(g):
                if cur and f.getlength(" ".join(x[1] for x in cur) + " " + w[0]) > 900: lines.append(cur); cur = []
                cur.append((j, w[0]))
            lines.append(cur); y = 1395
            if who != "NARRATOR": _text(im, (W / 2, y - 105), who.rstrip("0123456789"), F("cinzel", 36), GOLD, 2, "mm")
            for ln in lines:
                x = (W - f.getlength(" ".join(q[1] for q in ln))) / 2
                for j, s in ln: _text(im, (x, y), s, f, GOLD if j == k else (255, 252, 244), 4); x += f.getlength(s + " ")
                y += 98
        return _split(im)


def _spread(f, n, step):
    """Where to be in the clip at each film frame, so that movement is shared evenly over the shot instead of freeze, burst, freeze."""
    g = [cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), (120, 208), interpolation=cv2.INTER_AREA).astype(np.float32) for x in f]
    d = np.array([np.abs(b - a).mean() for a, b in zip(g, g[1:])]); d = np.convolve(np.pad(d, 3, "edge"), np.ones(7) / 7, "valid"); last = min(len(f) - 1, step * (n - 1))
    w = np.clip(d / (d.mean() + 1e-6), .4, 2.2); c = np.concatenate([[0], np.cumsum(w)]); end = np.interp(last, range(len(c)), c)
    return np.interp(np.linspace(0, end, n), c, range(len(c)))


def _flows(a, b):
    m = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); a, b = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    return m.calc(a, b, None), m.calc(b, a, None)


def _between(a, b, k, ab, ba):
    """A true in-between drawing: both frames are moved toward each other, then mixed."""
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); go = lambda im, v, q: cv2.remap(im, xx - v[..., 0] * q, yy - v[..., 1] * q, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(go(a, ab, k), float(1 - k), go(b, ba, 1 - k), float(k), 0)


class Clip:
    """A moving clip from move.py, scaled up, graded, with sparks and grain laid over it."""
    def __init__(self, shot, shape, seed):
        self.s = shot; w, h = self.w, self.h = PIC[shape]; r = np.random.default_rng(seed); v = cv2.VideoCapture(shot["clip_" + shape]); self.f = []
        while True:
            ok, f = v.read()
            if not ok: break
            self.f.append(f)
        if len(self.f) < 24: raise RuntimeError("clip too short: " + shot["clip_" + shape])
        self.dur = shot["dur"]; self.step = min(1.5 if shot.get("clip") else 1.0, (len(self.f) - 1) / max(1, round(self.dur * FPS) - 1))   # a longer shot plays slightly slower
        self.at = _spread(self.f, max(2, round(self.dur * FPS)), self.step) if shot.get("end") or shot.get("clip") else None; self.flow = {}
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); self.vig = (1 - .6 * np.clip((yy / h - .5) ** 2 + (xx / w - .5) ** 2 - .1, 0, 1))[..., None]
        self.grain = [r.normal(0, 2.0, (h, w, 1)).astype(np.float32) for _ in range(5)]
        self.p = r.random(({"embers": 60, "petals": 35, "motes": 40, "dust": 25, "birds": 15}[shot["fx"]], 5))

    _sparks = Shot._sparks

    def frame(self, i):
        x = i * self.step if self.at is None else self.at[min(i, len(self.at) - 1)]; a = min(len(self.f) - 1, int(x)); b = min(len(self.f) - 1, a + 1); k = x - a
        if k < .02 or a == b: f = self.f[a]
        elif self.at is None: f = cv2.addWeighted(self.f[a], 1 - k, self.f[b], k, 0)
        else:
            if a not in self.flow: self.flow = {a: _flows(self.f[a], self.f[b])}
            f = _between(self.f[a], self.f[b], np.float32(k), *self.flow[a])
        ih, iw = f.shape[:2]; z = max(self.w / iw, self.h / ih); f = cv2.resize(f, (int(np.ceil(iw * z)), int(np.ceil(ih * z))), interpolation=cv2.INTER_LANCZOS4)
        y, x0 = int((f.shape[0] - self.h) * .4), (f.shape[1] - self.w) // 2; f = f[y:y + self.h, x0:x0 + self.w]
        if self.s.get("impact") or self.s.get("action_cam"):   # the camera is thrown at the action, shakes, then keeps pushing in
            t = i / FPS; hit = np.exp(-t * 5); z2 = 1.05 + .16 * hit + .05 * t; sh = (14 * hit + 2.5) * self.h / 1000
            M = cv2.getRotationMatrix2D((self.w / 2, self.h / 2), 1.2 * hit * np.sin(t * 61), z2); M[:, 2] += sh * np.sin([t * 73, t * 59 + 1])
            f = cv2.warpAffine(f, M, (self.w, self.h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        f = cv2.addWeighted(f, 1.45, cv2.GaussianBlur(f, (0, 0), 2.2), -.45, 0).astype(np.float32)
        self._sparks(f, i / FPS); f = f * self.vig + self.grain[i % 5]; q = np.clip(f / 255, 0, 1); q += .08 * (q - .5) * (1 - np.abs(2 * q - 1))
        q = np.clip(q * 255, 0, 255).astype(np.uint8)
        return self._ink(q, i) if self.s.get("impact") and i < 5 else q

    def _ink(self, f, i):
        """A hand-inked impact frame: white lines on black, with rays bursting from the middle."""
        g = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (0, 0), 1.6).astype(np.float32); h, w = g.shape
        ink = 1 / (1 + np.exp(-(g - cv2.GaussianBlur(g, (0, 0), 38) - 6) / 3)); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); dy, dx = yy - h * .5, xx - w * .5
        n = 220; r = np.random.default_rng(i // 2); ray = r.random(n)[((np.arctan2(dy, dx) / np.pi + 1) * n / 2).astype(int) % n]; far = np.hypot(dx, dy) / np.hypot(w, h) * 2
        ink = np.maximum(ink, (ray > .72) * (far > .45 + .4 * ray)); ink = 1 - ink if i >= 3 else ink
        return np.repeat((ink * 245 + 5).astype(np.uint8)[..., None], 3, 2)


def _split(im):
    box = im.getbbox(); a = np.asarray(im.crop(box)).astype(np.float32); return box, a[..., 2::-1], a[..., 3:] / 255


def lay(frame, layer, k=1.0):
    if layer is None or k <= 0: return
    (x0, y0, x1, y1), rgb, al = layer; reg = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (reg + (rgb - reg) * al * k).astype(np.uint8)


def label(shape, s, y, size, name="cinzel", fill=GOLD):
    im = Image.new("RGBA", OUT[shape]); _text(im, (OUT[shape][0] / 2, y), s, F(name, size), fill, 2, "mm"); return _split(im)


def names(shape, who):
    """Name and title of each character the first time we meet them: one on the left, a second on the right."""
    if not who: return None
    W, H = OUT[shape]; im = Image.new("RGBA", (W, H)); tall = shape == "tall"
    for k, (name, role) in enumerate(who[:2]):
        if tall: x, y, an = W / 2, 1060 - 150 * (len(who[:2]) - 1 - k), "ms"
        else: x, y, an = ((130, 800, "ls"), (W - 130, 800, "rs"))[k]
        mid = x if tall else x + (190 if an == "ls" else -190)   # soft dark shade so the gold reads on bright clothes
        sh = Image.new("L", (W, H)); ImageDraw.Draw(sh).ellipse((mid - 330, y - 85, mid + 330, y + 105), fill=190)
        shade = Image.new("RGBA", (W, H)); shade.putalpha(sh.filter(ImageFilter.GaussianBlur(45))); im.alpha_composite(shade)
        _text(im, (x, y), name, F("cinzel", 62 if tall else 54), GOLD, 3, an); _text(im, (x, y + 54), role, F("eb-garamond", 42 if tall else 38), (245, 240, 228), 2, an)
    return _split(im)


def _pipe(shape, out):
    w, h = OUT[shape]
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-threads", "1", str(out)], stdin=subprocess.PIPE)


def render(job):
    """job = shot, shape, output, seed, first?, last?, header text, closing text"""
    cv2.setNumThreads(1); shot, shape, out, seed, first, last, head, close = job
    s, cap, p = (Clip if shot.get("clip_" + shape) else Shot)(shot, shape, seed), Captions(shot, shape), _pipe(shape, out); n = round(shot["dur"] * FPS)
    W, H = OUT[shape]; top = (H - PIC[shape][1]) // 2
    pl = label(shape, shot["place"], 900 if shape == "wide" else 1250, 58 if shape == "wide" else 72) if shot["place"] else None
    nm = names(shape, shot.get("intro_" + shape) or [])
    hd = label(shape, head, 170, 32, fill=(240, 226, 196)) if head else None; cl = label(shape, close, 1660, 40) if close else None
    for i in range(n):
        c = np.zeros((H, W, 3), np.uint8); f = s.frame(i); t = i / FPS
        if first and shape == "wide": f = (f * min(1, t / .8)).astype(np.uint8)
        if last: f = (f * min(1, (n - 1 - i) / FPS / .6)).astype(np.uint8)
        c[top:top + f.shape[0]] = f; lay(c, hd, .85); lay(c, cap.at(shot["start"] + t)); lay(c, nm, min(1, max(0, (t - .5) / .5), max(0, (shot["dur"] - t - .2) / .5))); lay(c, pl, min(1, max(0, (t - .6) / .7), max(0, (shot["dur"] - t - .2) / .5))); lay(c, cl, min(1, max(0, (t - n / FPS + 2.0) / .4)))
        p.stdin.write(c.tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(f"ffmpeg failed on {out}")


def card(out, sec, rows, bg=None):
    """Gold title card over a dark, slowly moving picture. rows = (text, y, size, font)"""
    W, H = OUT["wide"]; p = _pipe("wide", out); ls = [label("wide", s, y, z, f, c) for s, y, z, f, c in rows]
    src = cv2.GaussianBlur(cv2.resize(cv2.imread(bg), (2112, 1188)), (0, 0), 9).astype(np.float32) * .28 if bg else np.zeros((1188, 2112, 3), np.float32)
    n = round(sec * FPS); r = np.random.default_rng(4); P = r.random((70, 4))
    for i in range(n):
        t = i / FPS; k = int(90 * i / n); f = src[k:k + H, k:k + W].copy()
        for a, b, c, s in P: cv2.circle(f, (int(((a + .02 * np.sin(t + 9 * c)) % 1) * W), int((1 - (b + t * (.04 + .06 * c)) % 1) * H)), int(1 + 2 * s), (60, 150, 235), -1, cv2.LINE_AA)
        f = np.clip(f, 0, 255).astype(np.uint8)
        for j, l in enumerate(ls): lay(f, l, min(1, max(0, (t - .3 - .5 * j) / .8)))
        p.stdin.write((f * min(1, t / .5, (n - 1 - i) / FPS / .6)).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


def thumbnail(src, title, number, out):
    W, H = 1280, 720; im = cv2.imread(src); h, w = im.shape[:2]; k = max(W / w, H / h); im = cv2.resize(im, (int(w * k + 1), int(h * k + 1)), interpolation=cv2.INTER_LANCZOS4)[:H, :W]
    a = im.astype(np.float32); a *= (1 - .8 * np.clip((np.arange(H) / H - .45) / .55, 0, 1))[:, None, None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)[..., ::-1]); words, lines, f = title.split(), [""], F("cinzel", 74)
    for w_ in words:
        if f.getlength(lines[-1] + " " + w_) > 1160: lines.append("")
        lines[-1] = (lines[-1] + " " + w_).strip()
    y = H - 50 - 84 * (len(lines) - 1); _text(img, (60, y - 92), f"RAMAYANA  ·  EPISODE {number}", F("cinzel", 38), GOLD, 3)
    for l in lines: _text(img, (60, y), l, f, (255, 250, 238), 4); y += 84
    img.save(out, quality=93)
