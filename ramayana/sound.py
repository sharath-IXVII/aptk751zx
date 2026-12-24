"""Voices, music and effects. Each part gets one soundtrack and one timeline, used by both the
long film and the Short, so picture, captions and sound can never drift apart."""
import re
import numpy as np
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt
from script import CH

SR = 48000
rng = np.random.default_rng(11)
_pipes = {}


def _markup(text):
    for name in sorted(CH["say"], key=len, reverse=True):
        text = re.sub(rf"(?<![\w\[]){re.escape(name)}(?![\w'\]])", f"[{name}](/{CH['say'][name]}/)", text)
    return text


def speak(who, text, fake=False):
    """-> samples at 48 kHz, [(word, start, end)]"""
    c = CH["voices"][who]
    if fake:
        words = text.split(); n = len(words) * .36; t = np.arange(int(n * SR)) / SR
        return .2 * np.sin(2 * np.pi * 160 * t) * (np.sin(2 * np.pi * 2.7 * t) > 0), [(w, i * .36, i * .36 + .33) for i, w in enumerate(words)]
    from kokoro import KPipeline
    lang = c["voice"][0]
    if lang not in _pipes: _pipes[lang] = KPipeline(lang_code=lang, repo_id="hexgrad/Kokoro-82M")
    pitch = c.get("pitch", 1.0); audio, words, t0 = [], [], 0.0
    # a lower pitch is made by speaking faster and then slowing the recording down
    for r in _pipes[lang](_markup(text), voice=c["voice"], speed=c["speed"] / pitch):
        a = np.asarray(r.audio); glue = False
        for k in r.tokens or []:
            if k.start_ts is None or k.end_ts is None:
                if words and re.fullmatch(r"\W+", k.text): words[-1][0] += k.text
                glue = not k.whitespace; continue
            if (glue or re.fullmatch(r"\W+", k.text)) and words: words[-1][0] += k.text; words[-1][2] = t0 + k.end_ts
            else: words.append([k.text, t0 + k.start_ts, t0 + k.end_ts])
            glue = not k.whitespace
        audio.append(a); t0 += len(a) / 24000
    a = np.concatenate(audio); up = int(round(SR / 24000 / pitch * 100))
    a = resample_poly(a, up, 100); f = up / 200
    got = re.sub(r"\W", "", "".join(w[0] for w in words)).lower(); want = re.sub(r"\W", "", text).lower()
    words = [(w, s * f, e * f) for w, s, e in words]
    if got != want:  # keep the script's own words; borrow the timing
        real = text.split(); marks = np.interp(np.linspace(0, 1, len(real) + 1), np.linspace(0, 1, len(words) + 1), [w[1] for w in words] + [words[-1][2]])
        words = [(w, marks[i], marks[i + 1]) for i, w in enumerate(real)]; print("caption timing estimated:", text)
    if c.get("reverb"): a = np.concatenate([a, np.zeros(SR)]); a = a + c["reverb"] * fftconvolve(a, _ir(1.8))[:len(a)]
    return a * (.13 / max(1e-4, np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)))), words


def _ir(sec):
    n = int(sec * SR); h = np.random.default_rng(5).standard_normal(n) * np.exp(-np.arange(n) / SR * 6 / sec)
    return sosfilt(butter(2, [200, 5000], "band", fs=SR, output="sos"), h) / 22


def _lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def _bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def _add(buf, x, t, g=1.0):
    i = int(t * SR); m = min(len(x), len(buf) - i)
    if m > 0 and i >= 0: buf[i:i + m] += g * x[:m]


SA = 146.83
MOODS = {  # raga notes (semitones), chord, flute amount, drum pattern
    "serene": ([0, 2, 4, 6, 7, 9, 11, 12], [0, 7, 16], .55, None),
    "wonder": ([0, 2, 4, 7, 9, 12, 14], [0, 7, 14, 16], .40, "slow"),
    "grand": ([0, 2, 4, 7, 9, 12, 14], [-12, 0, 7, 12, 16], .25, "march"),
    "sorrow": ([0, 2, 3, 5, 7, 8, 10, 12], [0, 7, 15], .50, None),
    "dread": ([0, 1, 4, 5, 7, 8], [-12, -5, 0, 1], .0, "heart")}


def _pluck(f, dur=4.0):
    t = np.arange(int(dur * SR)) / SR
    return sum(np.sin(2 * np.pi * f * k * t * (1 + .0002 * k)) * np.exp(-t * (.9 + .35 * k)) / k ** .8 for k in range(1, 14)) * np.minimum(1, t * 200) * .12


def _drum(f=62):
    t = np.arange(int(1.4 * SR)) / SR
    return np.sin(2 * np.pi * (f * t + 9 * (1 - np.exp(-t * 28)) / 6)) * np.exp(-t * 4.2) + _lp(np.random.default_rng(2).standard_normal(len(t)), 900) * np.exp(-t * 30) * .5


def _bed(mood, n):
    scale, chord, flute, drums = MOODS[mood]; T = n / SR; t = np.arange(n) / SR; dry = np.zeros(n)
    pad = np.zeros(n)
    for s in chord:
        for det in (-.0035, 0, .0035):
            f = SA * 2 ** (s / 12) * (1 + det)
            pad += 2 * ((f * t + rng.random()) % 1) - 1
    pad = _lp(pad, 520 if mood == "dread" else 1000) * (.75 + .25 * np.sin(2 * np.pi * t / 9 + rng.random() * 6)) / len(chord)
    dry += pad * (.085 if mood != "dread" else .12)
    for i, x in enumerate(np.arange(0, T, 1.15)): _add(dry, _pluck(SA * [.75, 1, 1, .5][i % 4]), x, .5 if mood != "dread" else .28)
    if flute:
        x, idx = 1.0, len(scale) // 2
        while x < T - 2:
            for _ in range(rng.integers(3, 6)):
                idx = int(np.clip(idx + rng.integers(-2, 3), 0, len(scale) - 1)); d = float(rng.choice([.5, .75, 1.1, 1.8]))
                m = int(d * SR * 1.15); tt = np.arange(m) / SR; f = SA * 4 * 2 ** (scale[idx] / 12)
                ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt * 2))) / SR
                env = np.minimum(1, tt / .09) * np.minimum(1, (m / SR - tt) / .18)
                breath = _bp(rng.standard_normal(m), f * .8, f * 1.6) * .10
                _add(dry, (np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph) + breath) * env, x, .055 * flute / .5); x += d
            x += rng.uniform(1.5, 3.5)
    d = _drum()
    if drums == "heart":
        for x in np.arange(.4, T, 1.7): _add(dry, d, x, .32); _add(dry, d, x + .3, .2)
    if drums == "march":
        for i, x in enumerate(np.arange(0, T, .6)): _add(dry, d, x, [.42, .12, .22, .12][i % 4])
    if drums == "slow":
        for x in np.arange(0, T, 4.8): _add(dry, d, x, .25)
    return dry


def _thunder():
    t = np.arange(4 * SR) / SR; return _lp(rng.standard_normal(len(t)), 180) * np.exp(-t * 1.1) * np.minimum(1, t * 25) * 3


def _fx(kind, n):
    x = np.zeros(n); t = np.arange(n) / SR
    if kind == "embers":
        x += _lp(rng.standard_normal(n), 260) * .10
        for s in rng.uniform(0, n / SR, int(n / SR * 9)):
            m = int(rng.uniform(.002, .012) * SR); _add(x, rng.standard_normal(m) * np.exp(-np.arange(m) / m * 4), s, rng.uniform(.02, .10))
    elif kind == "birds":
        for s in rng.uniform(0, n / SR, int(n / SR * .8)):
            for j in range(rng.integers(2, 5)):
                tt = np.arange(int(.09 * SR)) / SR; f = rng.uniform(2600, 4200)
                _add(x, np.sin(2 * np.pi * (f * tt + 5000 * tt ** 2)) * np.sin(np.pi * tt / .09), s + j * .13, .018)
    if kind in ("dust", "birds", "motes", "petals"):
        x += _bp(rng.standard_normal(n), 150, 700) * .035 * (.6 + .4 * np.sin(2 * np.pi * t / 7))
    return x


def bell(sec=4.0, f=392):
    t = np.arange(int(sec * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, .9), (2.01, .6, 1.4), (2.76, .5, 2), (4.1, .3, 3), (5.4, .2, 4))) * .12


def finish(voice, music):
    """Duck the music under the voice, add space, make it stereo and safe to upload."""
    env = np.sqrt(_lp(voice ** 2, 3).clip(0)); duck = 1 / (1 + 14 * env)
    out = []
    for seed in (1, 2):
        ir = np.random.default_rng(seed).standard_normal(int(2.6 * SR)) * np.exp(-np.arange(int(2.6 * SR)) / SR * 2.4)
        ir = _lp(ir, 4500) / 40
        wet = fftconvolve(music, ir)[:len(music)]
        out.append(voice + duck * (music * .8 + wet * .55))
    mix = np.stack(out, 1); mix = np.tanh(mix * 1.15) ; return (mix / max(1, np.abs(mix).max() / .93)).astype(np.float32)


def part(p, fake=False):
    """-> stereo samples, and p['shots'][i] gets start, dur, words=[(word, start, end, who)]"""
    t = 0.0; vo = []
    for i, s in enumerate(p["shots"]):
        s["start"] = t; s["words"] = []; x = t + (.9 if s["secs"] >= 4.5 else .6)
        for l in s["lines"]:
            a, words = speak(l["who"], l["text"], fake); vo.append((x, a))
            s["words"] += [(w, x + b, x + e, l["who"]) for w, b, e in words]
            x = max(x + len(a) / SR - (1.0 if CH["voices"][l["who"]].get("reverb") and not fake else 0), s["words"][-1][2]) + .2
        s["dur"] = round(max(s["secs"], x - t + .3) * 24) / 24; t += s["dur"]
    n = int(t * SR); voice, music = np.zeros(n), np.zeros(n)
    for x, a in vo: _add(voice, a, x)
    i = 0
    while i < len(p["shots"]):  # neighbouring shots with the same mood share one piece of music
        j = i
        while j + 1 < len(p["shots"]) and p["shots"][j + 1]["mood"] == p["shots"][i]["mood"]: j += 1
        a, b = p["shots"][i]["start"], p["shots"][j]["start"] + p["shots"][j]["dur"]; pad = .9
        a0, b0 = max(0, a - pad), min(t, b + pad); m = int((b0 - a0) * SR); bed = _bed(p["shots"][i]["mood"], m)
        k = min(int(2 * pad * SR), m // 2); r = np.linspace(0, 1, k)
        if i: bed[:k] *= np.sin(r * np.pi / 2)
        bed[-k:] *= np.cos(r * np.pi / 2); _add(music, bed, a0); i = j + 1
    for s in p["shots"]:
        m = int(s["dur"] * SR); f = _fx(s["fx"], m); k = SR // 5; f[:k] *= np.linspace(0, 1, k); f[-k:] *= np.linspace(1, 0, k)
        _add(music, f, s["start"])
        if s.get("impact"): _add(music, _drum(38), s["start"], 1.5); _add(music, _thunder(), s["start"], .45)
        if "lightning" in s["prompt"]: _add(music, _thunder(), s["start"] + .3, .5)
    if p.get("fast"):   # driving war drums that grow through the part
        step = 60 / 138 / 2; hits = {0: (52, .55), 3: (74, .3), 4: (52, .4), 6: (74, .32), 7: (96, .2)}
        for q in range(int((t - .5) / step)):
            if q % 8 in hits: f, g = hits[q % 8]; _add(music, _drum(f), q * step, g * (.35 + .65 * q * step / t))
    return finish(voice, music), t


def title(sec):
    n = int(sec * SR); m = _bed("grand", n); _add(m, bell(sec), .5, 1.6); k = SR; m[-k:] *= np.linspace(1, 0, k)
    return finish(np.zeros(n), m)
