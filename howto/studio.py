"""Make a how-it-works film.  python howto/studio.py voice|frames 3/20|join STORY [--fake]
voice  -> build/how/timeline.json, voice.wav     frames -> build/how/f/00001.jpg ...     join -> build/how/reel.mp4"""
import importlib, json, os, re, subprocess, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; sys.path[:0] = [str(HERE), str(HERE.parent / "ramayana")]
B = Path("build/how"); FPS, W, H = 30, 1080, 1920


LANG = os.environ.get("FILM_LANG", "en")
TEACHER = {"en": dict(voice="af_heart", speed=1.06), "hi": dict(voice="hf_alpha", speed=1.0)}


def script(story):
    """-> id, clean text, silence after, [(event word or "", yellow?)] for every spoken word"""
    if LANG == "en": return [(i, t, gap, [((k := w.strip(".,?!").lower()), k in story.YELLOW) for w in t.split()]) for i, t, gap in story.LINES]
    tr = importlib.import_module("words_" + story.__name__[6:]).WORDS[LANG]; out = []
    for i, _, gap in story.LINES:
        ws = [(w.split("|")[0].lstrip("*"), w.split("|")[1] if "|" in w else "", w[0] == "*") for w in tr[i].split()]; out.append((i, " ".join(w[0] for w in ws), gap, [w[1:] for w in ws]))
    return out


def voice(story, fake):
    import soundfile as sf, sound
    from script import CH
    CH["voices"]["TEACHER"] = TEACHER["en"]; t = .25; out = []; bits = []
    for i, text, gap, keys in script(story):
        a, ws = sound.speak("TEACHER", text, fake) if fake or LANG == "en" else indian(text); n = np.flatnonzero(np.abs(a) > .004); a = a[:min(len(a), n[-1] + 2400)]
        if len(ws) != len(keys): raise SystemExit(f"{i}: {len(ws)} spoken words, {len(keys)} written words")
        out.append(dict(id=i, t0=t, text=text, words=[(w, round(t + s, 3), round(t + e, 3), *k) for (w, s, e), k in zip(ws, keys)])); bits.append((t, a)); t += len(a) / sound.SR + gap
    v = np.zeros(int((t + .1) * sound.SR))
    for s, a in bits: k = int(s * sound.SR); v[k:k + len(a)] += a[:len(v) - k]
    B.mkdir(parents=True, exist_ok=True); sf.write(B / "voice.wav", v, sound.SR); (B / "timeline.json").write_text(json.dumps(dict(lines=out, dur=round(t + .1, 3)), ensure_ascii=False)); print("voice", LANG, round(t, 1), "s")


_k = {}
def indian(text):
    """Hindi: the voice tells how long every sound lasts, so word times are exact."""
    import sound; from kokoro import KPipeline; from scipy.signal import resample_poly
    c = TEACHER[LANG]
    if not _k: _k["p"] = KPipeline(lang_code=LANG[0], repo_id="hexgrad/Kokoro-82M")
    said, dur, audio = "", [], []
    for r in _k["p"](text.replace("।", "."), voice=c["voice"], speed=c["speed"]):
        ps = "".join(p for p in r.phonemes if p in _k["p"].model.vocab); d = np.asarray(r.output.pred_dur).ravel() / 40; assert len(d) == len(ps) + 2, "sound lengths"
        d[1] += d[0]; d[-2] += d[-1]; said += (" " if said else "") + ps; dur += ([0.0] if dur else []) + list(d[1:-1]); audio.append(np.asarray(r.audio))
    a = resample_poly(np.concatenate(audio), 2, 1); t = np.r_[0, np.cumsum(dur)]; spans, i = [], 0
    for w in said.split(" "): spans.append((t[i], t[i + len(w)], w)) if re.search(r"\w", w) else None; i += len(w) + 1
    ws = text.split()
    if len(spans) != len(ws):   # the speaker joined or split a word: share the time by length
        print("word times shared:", text, "|", said); n = np.r_[0, np.cumsum([len(w) + 1 for w in ws])]; m = np.interp(n / n[-1] * spans[-1][1], [0, spans[-1][1]], [spans[0][0], spans[-1][1]]); spans = [(m[j], m[j + 1], "") for j in range(len(ws))]
    return a * (.13 / np.sqrt(np.mean(a[np.abs(a) > .01] ** 2))), [(w, float(s), float(e)) for w, (s, e, _) in zip(ws, spans)]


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


class Font:
    """The script's own letters, with punctuation from the Latin font (the Indian fonts have none)."""
    def __init__(self, own, latin): self.f, self.p = own, latin
    def split(self, w): c = w.rstrip(".,?!"); return c, w[len(c):]
    def getlength(self, s): return sum(self.f.getlength(c) + self.p.getlength(p) for c, p in map(self.split, s.split(" "))) + self.f.getlength(" ") * s.count(" ")
    def text(self, d, xy, w, **k): c, p = self.split(w); d.text(xy, c, font=self.f, **k); p and d.text((xy[0] + self.f.getlength(c), xy[1]), p, font=self.p, **k)


class Captions:
    """Up to four words at a time near the top; the important word turns yellow as it is spoken."""
    def __init__(self, T, story, size):
        self.k = size[1] / 1920; self.size, self.story, self.g, self.c = size, story, [], {}
        for l in T["lines"]:
            cur = []
            for w in l["words"]:
                cur.append(w)
                if len(cur) >= 4 or w[0][-1] in ".,?!।": self.g.append(cur); cur = []
            if cur: self.g.append(cur)
        for i in range(len(self.g) - 1, 0, -1):   # no lonely word on screen, unless it is a whole sentence
            if len(self.g[i]) == 1 and len(self.g[i - 1]) <= 4 and self.g[i - 1][-1][0][-1] not in ".?!,।": self.g[i - 1] += self.g.pop(i)
    def lay(self, x, t):
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        for i, g in enumerate(self.g):
            end = self.g[i + 1][0][1] if i + 1 < len(self.g) else g[-1][2] + .5
            if g[0][1] - .04 <= t < min(end - .04, g[-1][2] + .45): break
        else: return x
        k = max((j for j in range(len(g)) if t >= g[j][1] - .04), default=0)
        if (i, k) not in self.c:
            self.c.clear(); W, H = self.size; f = ImageFont.truetype(str(HERE / "fonts" / {"en": "poppins-700.ttf"}.get(LANG, LANG + "-700.ttf")), int(76 * self.k)); f = Font(f, ImageFont.truetype(str(HERE / "fonts/poppins-700.ttf"), int(76 * self.k))); lines, cur = [], []
            for j, w in enumerate(g):
                if cur and f.getlength(" ".join(g[q][0] for q in cur) + " " + w[0]) > W * .8: lines.append(cur); cur = []
                cur.append(j)
            lines.append(cur); im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 330 * self.k
            for ln in lines:
                px = (W - f.getlength(" ".join(g[q][0] for q in ln))) / 2
                for q in ln:
                    w = g[q][0]; key = g[q][4] and q <= k; f.text(e, (px, y + 5 * self.k), w, fill=(20, 14, 16, 235), anchor="ls", stroke_width=int(7 * self.k), stroke_fill=(20, 14, 16, 235)); f.text(d, (px, y), w, fill=(255, 226, 60, 255) if key else (255, 255, 255, 255 if q <= k else 150), anchor="ls"); px += f.getlength(w + " ")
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
