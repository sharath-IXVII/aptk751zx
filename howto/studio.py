"""Make a how-it-works film.  python howto/studio.py speak 0/6|voice|frames 3/20|join STORY [--fake]
voice  -> build/how/timeline.json, voice.wav     frames -> build/how/f/00001.jpg ...     join -> build/how/reel.mp4"""
import importlib, json, os, re, subprocess, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; sys.path[:0] = [str(HERE), str(HERE.parent / "ramayana")]
B = Path("build/how"); FPS, W, H = 30, 1080, 1920


LANG = os.environ.get("FILM_LANG", "en")
TEACHER = {"en": dict(voice="af_heart", speed=1.06), "hi": "Ritvik", "te": "Jahnavi", "kn": "Jahnavi"}


def script(story):
    """-> id, clean text, silence after, [(event word or "", yellow?)] for every spoken word"""
    if LANG == "en": return [(i, t, gap, [((k := w.strip(".,?!").lower()), k in story.YELLOW) for w in t.split()]) for i, t, gap in story.LINES]
    tr = __import__("topic").words(story.__name__[6:]).WORDS[LANG]; out = []
    for i, _, gap in story.LINES:
        ws = [(w.split("|")[0].lstrip("*"), w.split("|")[1] if "|" in w else "", w[0] == "*") for w in tr[i].split() if w[0] != "["]; out.append((i, " ".join(w[0] for w in ws), gap, [w[1:] for w in ws]))
    return out


def voice(story, fake):
    import soundfile as sf, sound
    from script import CH
    CH["voices"]["TEACHER"] = TEACHER["en"]; t = .25; out = []; bits = []
    for i, text, gap, keys in script(story):
        a, ws = sound.speak("TEACHER", text, fake) if fake or LANG == "en" else recorded(i, text); n = np.flatnonzero(np.abs(a) > .004); a = a[:min(len(a), n[-1] + 2400)]
        if len(ws) != len(keys): raise SystemExit(f"{i}: {len(ws)} spoken words, {len(keys)} written words")
        out.append(dict(id=i, t0=t, text=text, words=[(w, round(t + s, 3), round(t + e, 3), *k) for (w, s, e), k in zip(ws, keys)])); bits.append((t, a)); t += len(a) / sound.SR + gap
    v = np.zeros(int((t + .1) * sound.SR))
    for s, a in bits: k = int(s * sound.SR); v[k:k + len(a)] += a[:len(v) - k]
    B.mkdir(parents=True, exist_ok=True); sf.write(B / "voice.wav", v, sound.SR); (B / "timeline.json").write_text(json.dumps(dict(lines=out, dur=round(t + .1, 3)), ensure_ascii=False)); print("voice", LANG, round(t, 1), "s")


TEMPO = {"hi": 1.08, "te": 1.08, "kn": 1.10}   # feeling makes the voice slower; this brings back a lively talking speed


def speak(story, share):
    """Hindi, Telugu, Kannada: records this machine's share -> build/how/lines/ID.wav and ID.json. Lines that belong together are said in one breath."""
    import soundfile as sf, voices
    tr = __import__("topic").words(story.__name__[6:]).WORDS[LANG]; n, of = map(int, share.split("/")); (B / "lines").mkdir(parents=True, exist_ok=True); groups = [[]]
    for x in script(story):
        if len(groups[-1]) == 2 or (groups[-1] and groups[-1][-1][2] > .3): groups.append([])
        groups[-1].append(x)
    for g in groups[n::of]:
        feel = " ".join(w.split("|")[0].lstrip("*") for x in g for w in tr[x[0]].split()); text = " ".join(x[1] for x in g); print("==", *[x[0] for x in g], text, flush=True); a, c = voices.line(text, LANG, TEACHER[LANG], feel)
        for x, p in zip(g, voices.halves(a, voices.align(a, text, LANG), g[0][1], g[1][1], LANG) if len(g) == 2 else [a]): p = voices.tighten(p); sf.write(B / "lines" / f"{x[0]}.wav", p, voices.SR); (B / "lines" / f"{x[0]}.json").write_text(json.dumps(dict(words=voices.align(p, x[1], LANG), clear=c)))


def recorded(i, text):
    import soundfile as sf; from scipy.signal import resample_poly
    f = B / "lines" / f"{i}.wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-af", f"highpass=f=60,atempo={TEMPO[LANG]}", "-ar", "48000", str(f.with_suffix(".48.wav"))], check=True); a, _ = sf.read(f.with_suffix(".48.wav"))
    d = json.loads(f.with_suffix(".json").read_text()); return a * (.13 / np.sqrt(np.mean(a[np.abs(a) > .01 * np.abs(a).max()] ** 2))), [(w, s / TEMPO[LANG], e / TEMPO[LANG]) for w, (s, e) in zip(text.split(), d["words"])]


def tl(): return json.loads((B / "timeline.json").read_text())


def frames(story, share, size=(W, H), only=None):
    import bpy, cv2, look, world
    T = tl(); n = int(T["dur"] * FPS); a, b = map(int, share.split("/")); film = getattr(story, "LOOK", None); s = look.reset(*size, 6); m = importlib.import_module(story.MODEL).Movie(*(T, story)[:1 + hasattr(story, "scene")]); (B / "f").mkdir(parents=True, exist_ok=True); cap = Captions(T, story, size)
    if film: import real; real.stage(m, film, 10)
    todo = only or range(n * a // b, n * (a + 1) // b); g = np.random.default_rng(1).normal(0, 2.2, (size[1], size[0], 1)).astype(np.float32)   # paper grain
    for i in todo:
        p = B / "f" / f"{i:05d}.jpg"
        if p.exists() and not only: continue
        t0 = time.time(); hz = m.pose(i / FPS); s.render.filepath = str(B.resolve() / f"tmp{a}.exr"); bpy.ops.render.render(write_still=True)
        if film: x = real.finish(*real.read(s.render.filepath), film, i / FPS)
        else: L = look.read(s.render.filepath); x = look.ink(L, world.sky(*size, int(np.clip(hz, .02, 2) * size[1]), i / FPS)) + g; x = m.tone(x, L, i / FPS) if hasattr(m, "tone") else x
        x = brand(cap.lay(np.clip(x, 0, 255), i / FPS), size); cv2.imwrite(str(p), x.astype(np.uint8), [1, 95]); print("frame", i, round(time.time() - t0, 1), "s", flush=True)


class Font:
    """The script's own letters, with punctuation from the Latin font (the Indian fonts have none)."""
    def __init__(self, own, latin): self.f, self.p = own, latin
    def split(self, w): c = w.rstrip(".,?!"); return c, w[len(c):]
    def getlength(self, s): return sum(self.f.getlength(c) + self.p.getlength(p) for c, p in map(self.split, s.split(" "))) + self.f.getlength(" ") * s.count(" ")
    def text(self, d, xy, w, **k): c, p = self.split(w); d.text(xy, c, font=self.f, **k); p and d.text((xy[0] + self.f.getlength(c), xy[1]), p, font=self.p, **k)


NAME = "GetYr_ENT"      # stands at the top left of every reel, all the time (owner, 28 December 2026)


def brand_image(size):
    """The name as a see-through picture (RGBA) of the whole frame."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    k = size[1] / 1920; f = ImageFont.truetype(str(HERE / "fonts/poppins-700.ttf"), int(46 * k)); p = (48 * k, 150 * k); sh, im = Image.new("RGBA", size), Image.new("RGBA", size)
    ImageDraw.Draw(sh).text((p[0], p[1] + 3 * k), NAME, font=f, fill=(20, 14, 16, 170), anchor="ls", stroke_width=max(1, int(4 * k)), stroke_fill=(20, 14, 16, 170)); ImageDraw.Draw(im).text(p, NAME, font=f, fill=(255, 255, 255, 235), anchor="ls"); sh = sh.filter(ImageFilter.GaussianBlur(4 * k)); sh.alpha_composite(im); return sh


def brand(x, size, _c={}):
    if size not in _c: a = np.asarray(brand_image(size)).astype(np.float32); y1 = int(190 * size[1] / 1920); _c[size] = (y1, a[:y1, :, 2::-1], a[:y1, :, 3:] / 255)
    y1, rgb, al = _c[size]; x[:y1] = x[:y1] * (1 - al) + rgb * al; return x


class Captions:
    """Up to four words at a time near the top; the important word turns yellow as it is spoken."""
    def __init__(self, T, story, size):
        self.k = size[1] / 1920; self.size, self.story, self.g, self.c = size, story, [], {}
        for l in T["lines"]:   # each phrase is shared into even pieces of up to four words, so no lonely leftovers
            part = []
            for w in l["words"]:
                part.append(w)
                if w[0][-1] in ".,?!।": self.g += self.share(part); part = []
            if part: self.g += self.share(part)
    @staticmethod
    def share(p): n = -(-len(p) // 4); q = [round(i * len(p) / n) for i in range(n + 1)]; return [p[x:y] for x, y in zip(q, q[1:])]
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
    elif what == "speak": speak(story, r[1])
    elif what == "frames": frames(story, r[1])
    elif what == "look": frames(story, "0/1", (int(r[2]), int(r[2]) * 16 // 9), [int(float(q) * FPS) for q in r[1].split(",")])
    else: join(story)
