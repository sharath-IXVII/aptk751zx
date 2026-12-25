"""Make a how-it-works film.  python howto/studio.py voice|frames 3/20|join STORY [--fake]
voice  -> build/how/timeline.json, voice.wav     frames -> build/how/f/00001.jpg ...     join -> build/how/reel.mp4"""
import importlib, json, subprocess, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; sys.path[:0] = [str(HERE), str(HERE.parent / "ramayana")]
B = Path("build/how"); FPS, W, H = 30, 1080, 1920


def voice(story, fake):
    import soundfile as sf, sound
    from script import CH
    CH["voices"]["TEACHER"] = {"voice": "af_heart", "speed": 1.06}; t = .25; out = []; bits = []
    for i, text, gap in story.LINES:
        a, ws = sound.speak("TEACHER", text, fake); n = np.flatnonzero(np.abs(a) > .004); a = a[:min(len(a), n[-1] + 2400)]
        out.append(dict(id=i, t0=t, text=text, words=[(w, round(t + s, 3), round(t + e, 3)) for w, s, e in ws])); bits.append((t, a)); t += len(a) / sound.SR + gap
    v = np.zeros(int((t + .1) * sound.SR))
    for s, a in bits: k = int(s * sound.SR); v[k:k + len(a)] += a[:len(v) - k]
    B.mkdir(parents=True, exist_ok=True); sf.write(B / "voice.wav", v, sound.SR); (B / "timeline.json").write_text(json.dumps(dict(lines=out, dur=round(t + .1, 3)))); print("voice", round(t, 1), "s")


def tl(): return json.loads((B / "timeline.json").read_text())


def frames(story, share, size=(W, H), only=None):
    import bpy, cv2, look, world
    T = tl(); n = int(T["dur"] * FPS); a, b = map(int, share.split("/")); s = look.reset(*size, 6); m = importlib.import_module(story.MODEL).Movie(T); (B / "f").mkdir(parents=True, exist_ok=True); cap = Captions(T, story, size)
    todo = only or range(n * a // b, n * (a + 1) // b); g = np.random.default_rng(1).normal(0, 2.2, (size[1], size[0], 1)).astype(np.float32)   # paper grain
    for i in todo:
        p = B / "f" / f"{i:05d}.jpg"
        if p.exists() and not only: continue
        t0 = time.time(); hz = m.pose(i / FPS); s.render.filepath = str(B.resolve() / f"tmp{a}.exr"); bpy.ops.render.render(write_still=True)
        x = look.ink(look.read(s.render.filepath), world.sky(*size, int(np.clip(hz, .02, 2) * size[1]), i / FPS)); x = cap.lay(np.clip(x + g, 0, 255), i / FPS); cv2.imwrite(str(p), x.astype(np.uint8), [1, 95]); print("frame", i, round(time.time() - t0, 1), "s", flush=True)


class Captions:
    """Up to four words at a time near the top; the important word turns yellow as it is spoken."""
    def __init__(self, T, story, size):
        self.k = size[1] / 1920; self.size, self.story, self.g, self.c = size, story, [], {}
        for l in T["lines"]:
            cur = []
            for w in l["words"]:
                cur.append(w)
                if len(cur) >= 4 or w[0][-1] in ".,?!": self.g.append(cur); cur = []
            if cur: self.g.append(cur)
        for i in range(len(self.g) - 1, 0, -1):   # no lonely word on screen, unless it is a whole sentence
            if len(self.g[i]) == 1 and len(self.g[i - 1]) <= 4 and self.g[i - 1][-1][0][-1] not in ".?!,": self.g[i - 1] += self.g.pop(i)
    def lay(self, x, t):
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        for i, g in enumerate(self.g):
            end = self.g[i + 1][0][1] if i + 1 < len(self.g) else g[-1][2] + .5
            if g[0][1] - .04 <= t < min(end - .04, g[-1][2] + .45): break
        else: return x
        k = max((j for j in range(len(g)) if t >= g[j][1] - .04), default=0)
        if (i, k) not in self.c:
            self.c.clear(); W, H = self.size; f = ImageFont.truetype(str(HERE / "fonts/poppins-700.ttf"), int(76 * self.k)); lines, cur = [], []
            for j, w in enumerate(g):
                if cur and f.getlength(" ".join(g[q][0] for q in cur) + " " + w[0]) > W * .8: lines.append(cur); cur = []
                cur.append(j)
            lines.append(cur); im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 330 * self.k
            for ln in lines:
                px = (W - f.getlength(" ".join(g[q][0] for q in ln))) / 2
                for q in ln:
                    w = g[q][0]; key = w.strip(".,?!").lower() in self.story.YELLOW and q <= k; e.text((px, y + 5 * self.k), w, font=f, fill=(20, 14, 16, 235), anchor="ls", stroke_width=int(7 * self.k), stroke_fill=(20, 14, 16, 235)); d.text((px, y), w, font=f, fill=(255, 226, 60, 255) if key else (255, 255, 255, 255 if q <= k else 150), anchor="ls"); px += f.getlength(w + " ")
                y += 94 * self.k
            sh = sh.filter(ImageFilter.GaussianBlur(5 * self.k)); sh.alpha_composite(im); a = np.asarray(sh).astype(np.float32); y0, y1 = int(200 * self.k), int(620 * self.k); self.c[i, k] = (y0, y1, a[y0:y1, :, 2::-1], a[y0:y1, :, 3:] / 255)
        y0, y1, rgb, al = self.c[i, k]; x[y0:y1] = x[y0:y1] * (1 - al) + rgb * al; return x


def join(story):
    import soundfile as sf, effects
    T = tl(); v, sr = sf.read(B / "voice.wav"); mix = effects.mix(v, story.sounds(T), T); sf.write(B / "mix.wav", mix, sr); n = len(list((B / "f").glob("*.jpg"))); want = int(T["dur"] * FPS)
    if n != want: raise SystemExit(f"{want - n} frames are missing")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(B / "f/%05d.jpg"), "-i", str(B / "mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(B / "reel.mp4")], check=True)


if __name__ == "__main__":
    what, *r = [a for a in sys.argv[1:] if a != "--fake"]; story = importlib.import_module("story_" + r[0])
    if what == "voice": voice(story, "--fake" in sys.argv)
    elif what == "frames": frames(story, r[1])
    elif what == "look": frames(story, "0/1", (int(r[2]), int(r[2]) * 16 // 9), [int(float(q) * FPS) for q in r[1].split(",")])
    else: join(story)
