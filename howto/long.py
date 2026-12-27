"""Long wide films (16:9), made of chapters. A chapter is one of the short films with more detail added, or a film of its own.
python howto/long.py voice KEY [--fake] | check KEY | look KEY CHAPTER t1,t2 WIDTH | frames KEY 3/40 | join KEY        (KEY: howto/long_KEY.py)
Work folder: build/long/0, 1, 2 ... one for each chapter (timeline.json, voice.wav, f/), build/long/seg_*.mp4, build/long/film.mp4"""
import importlib, json, math, subprocess, sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
HERE = Path(__file__).parent; sys.path[:0] = [str(HERE), str(HERE.parent / "ramayana")]
import studio
studio.TEACHER["en"] = dict(voice="af_heart", speed=1.0)   # the same teacher, a little calmer than in the shorts
NAME = "GetYr_ent"      # stands in the corner of every long film (owner's wish)
ROOT, SIZE, FPS = Path("build/long"), (1920, 1080), studio.FPS


def chapters(key):
    """Each chapter as a story. base: a short film, changed: change {id: new text}, add {id: [(new id, text, silence)]} says more after that line, gap {id: silence}, zoom: a tall film needs a closer view here.
    Or scene: a film module (sounds in story_NAME.py), and lines. raju: ids spoken by the person in the story (voice in VOICES)."""
    out = []; F = importlib.import_module("long_" + key)
    for c in F.CHAPTERS:
        if "scene" in c: s = importlib.import_module("story_" + c["scene"]); lines = c["lines"]; yellow = set(); model = c["scene"]
        else:
            s = importlib.import_module("story_" + c["base"]); lines = []; yellow = s.YELLOW; model = s.MODEL
            for i, t, g in s.LINES: lines += [(i, c.get("change", {}).get(i, t), c.get("gap", {}).get(i, g)), *c.get("add", {}).get(i, [])]
        out.append(NS(__name__="story_" + model, LINES=lines, YELLOW=yellow | set(c.get("yellow", "").split()), MODEL=model, sounds=s.sounds, shots=c.get("shots"), zoom=c.get("zoom", 1), raju=set(c.get("raju", "").split()), voices=F.VOICES))
    return out


def speak(story, fake):
    """The teacher reads, except the lines of the person in the story."""
    import sound
    from script import CH
    CH["voices"].update(story.voices); own = {t for i, t, _ in story.LINES if i in story.raju}; base = sound.speak
    sound.speak = lambda who, text, fake=False: base("RAJU" if text in own else who, text, fake)
    try: studio.voice(story, fake)
    finally: sound.speak = base


def at(i): studio.B = ROOT / str(i); return studio.B


def movie(story, T):
    """The film of a chapter, with the extra camera places sorted in."""
    cls = importlib.import_module(story.MODEL).Movie
    if story.shots:
        base = cls.shots; cls = type("Movie", (cls,), {"shots": lambda f: sorted(base(f) + story.shots(f), key=lambda k: k[0])})
    return cls(T)


class Captions(studio.Captions):
    """Wide film: one line of up to seven words near the bottom, blue when the person in the story speaks, and the channel's name in the corner."""
    def __init__(self, T, story, size): super().__init__(T, story, size); self.own = {id(w) for l in T["lines"] if l["id"] in story.raju for w in l["words"]}; self.name = None
    def corner(self, x):
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        if self.name is None:
            W, H = self.size; z = H / 1080; f = ImageFont.truetype(str(HERE / "fonts/poppins-700.ttf"), int(44 * z)); im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); p = (W - 44 * z, 80 * z)
            ImageDraw.Draw(sh).text((p[0], p[1] + 2 * z), NAME, font=f, fill=(20, 14, 16, 220), anchor="rs", stroke_width=max(1, int(4 * z)), stroke_fill=(20, 14, 16, 220)); ImageDraw.Draw(im).text(p, NAME, font=f, fill=(255, 255, 255, 255), anchor="rs"); sh = sh.filter(ImageFilter.GaussianBlur(3 * z)); sh.alpha_composite(im); a = np.asarray(sh).astype(np.float32)[:int(120 * z)]; self.name = (a[..., 2::-1], a[..., 3:] / 255 * .88)
        rgb, al = self.name; n = len(rgb); x[:n] = x[:n] * (1 - al) + rgb * al; return x
    @staticmethod
    def share(p): n = -(-len(p) // 7); q = [round(i * len(p) / n) for i in range(n + 1)]; return [p[x:y] for x, y in zip(q, q[1:])]
    def lay(self, x, t):
        x = self.corner(x)
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        for i, g in enumerate(self.g):
            end = self.g[i + 1][0][1] if i + 1 < len(self.g) else g[-1][2] + .5
            if g[0][1] - .04 <= t < min(end - .04, g[-1][2] + .45): break
        else: return x
        k = max((j for j in range(len(g)) if t >= g[j][1] - .04), default=0); W, H = self.size; z = H / 1080
        if (i, k) not in self.c:
            self.c.clear(); L = ImageFont.truetype(str(HERE / "fonts/poppins-700.ttf"), int(54 * z)); f = studio.Font(L if studio.LANG == "en" else ImageFont.truetype(str(HERE / "fonts" / (studio.LANG + "-700.ttf")), int(54 * z)), L); im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 1000 * z; px = (W - f.getlength(" ".join(w[0] for w in g))) / 2
            for q, w in enumerate(g): f.text(e, (px, y + 3 * z), w[0], fill=(20, 14, 16, 235), anchor="ls", stroke_width=max(1, int(5 * z)), stroke_fill=(20, 14, 16, 235)); f.text(d, (px, y), w[0], fill=(255, 226, 60, 255) if w[4] and q <= k else (*((140, 222, 255) if id(w) in self.own else (255, 255, 255)), 255 if q <= k else 150), anchor="ls"); px += f.getlength(w[0] + " ")
            sh = sh.filter(ImageFilter.GaussianBlur(4 * z)); sh.alpha_composite(im); a = np.asarray(sh).astype(np.float32); y0, y1 = int(920 * z), int(1050 * z); self.c[i, k] = (y0, y1, a[y0:y1, :, 2::-1], a[y0:y1, :, 3:] / 255)
        y0, y1, rgb, al = self.c[i, k]; x[y0:y1] = x[y0:y1] * (1 - al) + rgb * al; return x


def draw(i, story, todo, size=SIZE):
    import bpy, cv2, look, world
    B = at(i); T = studio.tl(); s = look.reset(*size, 6); m = movie(story, T); s.camera.data.sensor_height = 36 / story.zoom; (B / "f").mkdir(parents=True, exist_ok=True); cap = Captions(T, story, size); g = np.random.default_rng(1).normal(0, 2.2, (size[1], size[0], 1)).astype(np.float32)
    for n in todo:
        hz = .5 + (m.pose(n / FPS) - .5) * story.zoom; talk(m, story, T, n / FPS); s.render.filepath = str(B.resolve() / f"tmp{todo[0]}.exr"); bpy.ops.render.render(write_still=True)
        x = look.ink(look.read(s.render.filepath), world.sky(*size, int(np.clip(hz, .02, 2) * size[1]), n / FPS)); x = cap.lay(np.clip(x + g, 0, 255), n / FPS); cv2.imwrite(str(B / "f" / f"{n:05d}.jpg"), x.astype(np.uint8), [1, 96]); print("frame", i, n, flush=True)


def talk(m, story, T, t):
    """Whoever speaks moves the head and an arm."""
    l = next((l for l in T["lines"] if l["id"] in story.raju and l["t0"] <= t <= l["words"][-1][2] + .1), None)
    if l:
        for h, a in (("head", "arms"), ("head2", "arms2")):
            if h in m.S: m.S[h].rotation_euler.y += .10 * math.sin(t * 19); m.S[h].rotation_euler.z += .14 * math.sin(t * 7); m.S[h].location.z += .02 * abs(math.sin(t * 19)); m.S[a][1].rotation_euler.y -= .5 + .25 * math.sin(t * 9)


def length(i): return int(json.loads((ROOT / str(i) / "timeline.json").read_text())["dur"] * FPS)


def frames(ss, share):
    """This machine's part of the whole film, packed into small video files so that nothing big has to be moved."""
    a, b = map(int, share.split("/")); L = [length(i) for i in range(len(ss))]; N = sum(L); lo, hi = N * a // b, N * (a + 1) // b; s0 = 0
    for i, n in enumerate(L):
        todo = list(range(max(0, lo - s0), min(n, hi - s0))); s0 += n
        if not todo: continue
        draw(i, ss[i], todo)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-start_number", str(todo[0]), "-i", str(ROOT / str(i) / "f/%05d.jpg"), "-frames:v", str(len(todo)), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(ROOT / f"seg_{a:03d}_{i}.mp4")], check=True)


def join(ss):
    import soundfile as sf, effects
    mixes = []
    for i, s in enumerate(ss):
        B = at(i); T = studio.tl(); v, sr = sf.read(B / "voice.wav"); m = effects.mix(v, s.sounds(T), T); n = int(length(i) / FPS * sr); mixes.append(m[:n] if len(m) >= n else np.pad(m, ((0, n - len(m)), (0, 0))))
    sf.write(ROOT / "mix.wav", np.concatenate(mixes), sr); seg = sorted(ROOT.glob("seg_*.mp4")); count = lambda p: int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip().strip(",")); got, want = sum(map(count, seg)), sum(length(i) for i in range(len(ss)))
    if got != want: raise SystemExit(f"{got} pictures, {want} needed")
    (ROOT / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in seg)); t = 0; marks = []
    for i in range(len(ss)): marks.append(round(t, 1)); t += length(i) / FPS
    (ROOT / "chapters.json").write_text(json.dumps(marks))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", str(ROOT / "list.txt"), "-i", str(ROOT / "mix.wav"), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(ROOT / "film.mp4")], check=True)


def check(ss, only):
    """Runs every moment of the chapters without drawing."""
    import bpy, look, math
    for i, s in enumerate(ss):
        if only and str(i) not in only: continue
        at(i); T = studio.tl(); look.reset(192, 108, 1); m = movie(s, T); old = None; fast = 0
        for n in range(0, int(T["dur"] * FPS), 3):
            m.pose(n / FPS); talk(m, s, T, n / FPS); c = bpy.context.scene.camera.location.copy(); assert all(map(math.isfinite, c)); fast = max(fast, (c - old).length if old else 0); old = c
        cap = Captions(T, s, SIZE); wide = 0
        for g in cap.g: cap.c.clear(); x = cap.lay(np.zeros((1080, 1920, 3), np.float32), g[-1][1]); q = np.flatnonzero((x[900:].max(2) > 60).any(0)); wide = max(wide, q[-1] - q[0])
        assert wide < 1800, wide; assert all(np.isfinite(a).all() for _, a, _ in s.sounds(T)); print("chapter", i, s.MODEL, round(T["dur"], 1), "s ok, widest caption", wide, flush=True)


if __name__ == "__main__":
    what, key, *r = [a for a in sys.argv[1:] if a != "--fake"]; ss = chapters(key)
    if what == "voice":
        for i, s in enumerate(ss): at(i); speak(s, "--fake" in sys.argv)
    elif what == "look": w = int(r[2]); draw(int(r[0]), ss[int(r[0])], [int(float(q) * FPS) for q in r[1].split(",")], (w, w * 9 // 16))
    elif what == "check": check(ss, r)
    elif what == "frames": frames(ss, r[0])
    else: join(ss)
