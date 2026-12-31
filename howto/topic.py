"""One file per topic: story_KEY.py holds the words in four languages and the scene.
    from topic import *
    globals().update(topic(__file__, EN, HI, TE, KN, META))
    def scene(m, g): ...      (see quick.py)
EN: one row per line, "id| Come, let's build a *pulley! ~.4": *word is yellow, ~ is the silence after it.  HI, TE, KN: the same rows without id; word|tag = picture event (tag = the English word).
META: four rows "title | text", then a row of hashtags. SND (optional): "line.word:clank*1.2 ride>stop:motor". Every event that the scene uses gets a small sound by itself."""
import importlib, math, re
from pathlib import Path
REF = re.compile(r'"([a-z][a-z0-9]*)(?:\.([a-z0-9\']+))?(?:#(\d))?((?:[+-][\d.]+)*)"')
ENG = {}   # the English words of the film: a word without a tag gets its time from its place between tagged ones
bare = lambda w: w.strip(".,?!*").lower()


def rows(s): return [r.strip() for r in s.strip().splitlines() if r.strip()]


def topic(file, EN, HI, TE, KN, META, SND=""):
    lines, yellow = [], set()
    for r in rows(EN):
        i, x = r.split("|", 1); m = re.search(r"~([\d.]+)\s*$", x); x = re.sub(r"~[\d.]+\s*$", "", x).strip(); yellow |= {bare(w) for w in x.split() if w[0] == "*"}; lines.append((i.strip(), x.replace("*", ""), float(m[1]) if m else .35))
    lines[-1] = (*lines[-1][:2], .9); ENG.clear(); ENG.update({i: [bare(w) for w in x.split()] for i, x, _ in lines}); ids = [l[0] for l in lines]; words = {}
    for l, s in (("hi", HI), ("te", TE), ("kn", KN)):
        q = rows(s); assert len(q) == len(ids), f"{l}: {len(q)} rows, English has {len(ids)}"; words[l] = dict(zip(ids, q))
    q = rows(META); own = {"en": "#shorts", "hi": "#hindi", "te": "#telugu", "kn": "#kannada"}; meta = {l: (*[x.strip() for x in r.split("|")], f"{q[4]} {own[l]} #howitworks") for l, r in zip(("en", "hi", "te", "kn"), q)}
    return dict(LINES=lines, YELLOW=yellow, WORDS=words, META=meta, MODEL="quick", sounds=lambda tl: sounds(file, tl, SND))


def words(key):
    """The module that has WORDS and META of a topic."""
    try: return importlib.import_module("words_" + key)
    except ModuleNotFoundError: return importlib.import_module("story_" + key)


def when(tl, ref):
    """Time of "line", "line.word", "line.word#1" (the second one), "line.word-.3"."""
    m = REF.fullmatch(f'"{ref}"'); assert m, ref; l = tl[m[1]]; t = l["t0"]
    if m[2]:
        n = int(m[3] or 0); q = [w for w in l["words"] if w[3] == m[2]]; e = ENG.get(m[1], [])
        if len(q) > n: t = q[n][1]
        else:
            at = [i for i, x in enumerate(e) if x == m[2]][n]; known = [(-.01, l["words"][0][1])] + [(e.index(w[3]), w[1]) for w in l["words"] if w[3] in e] + [(len(e), l["words"][-1][2])]
            a = max((k for k in known if k[0] <= at), key=lambda k: k[0]); b = min((k for k in known if k[0] > at), key=lambda k: k[0]); t = a[1] + max(0, b[1] - a[1]) * (at - a[0]) / (b[0] - a[0])
    return t + sum(map(float, re.findall(r"[+-][\d.]+", m[4])))


def sounds(file, tl, snd):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; src = Path(file).read_text(); body = src[src.index("def scene"):]; out = []; said = set(); np = e.np
    soft = lambda x, s: x * np.minimum(1, e.T(s) * 4) * np.minimum(1, (s - e.T(s)) * 4)
    LONG = dict(bubble=lambda s: soft(e.bp(e.noise(s), 180, 900), s) * .35 * (.35 + np.abs(np.sin(2 * np.pi * 5.3 * e.T(s)) * np.sin(2 * np.pi * 8.7 * e.T(s)))), motor=lambda s: e.hum(s, 90, 150), rain=lambda s: soft(e.bp(e.noise(s), 1500, 7000), s) * .2, wind=lambda s: soft(e.bp(e.noise(s), 250, 1100), s) * .35, water=lambda s: soft(e.bp(e.noise(s), 500, 2600), s) * .22, fire=lambda s: soft(e.lp(e.noise(s), 700), s) * .5, grind=e.grind, roll=e.roll, hiss=e.hiss, squeal=e.squeal, buzz=lambda s: soft(np.sign(np.sin(2 * np.pi * 100 * e.T(s))), s) * .05, crowd=lambda s: soft(e.bp(e.noise(s), 300, 1800), s) * .16, beep=lambda s: .12 * np.sin(2 * np.pi * 1320 * e.T(s)) * (e.T(s) % .4 < .14))
    ONE = dict(pop=e.pop, thud=e.thud, clank=e.clank, whoosh=lambda: e.whoosh(.6), zap=e.zap, ding=e.ding, horn=e.horn, boom=lambda: 1.6 * e.thud() + 0, click=lambda: .5 * e.pop()[:2400], splash=lambda: e.hiss(.7), beat=lambda: np.r_[e.thud()[:9000], e.thud() * .7])
    for x in snd.split():
        r, k = x.split(":"); k, g = (k.split("*") + ["1"])[:2]; a, *b = r.split(">"); t = when(L, a); said.add(a)
        if k in LONG: s = max(.6, (when(L, b[0]) if b else L[a.split(".")[0]]["words"][-1][2]) - t); out.append((t, LONG[k](s), float(g)))
        elif k != "none": out.append((t - .05, ONE[k](), float(g)))
    for m in REF.finditer(body):
        r = m[0].strip('"'); key = r.split("+")[0].split("-")[0]
        if m[1] in L and m[2] and key not in said: said.add(key); out.append((when(L, key) - .15, e.pop(), .6))
    for m in re.finditer(r'm\.cut\("(\w+)"', body):
        if m[1] in L: out.append((L[m[1]]["t0"] - .1, e.whoosh(.5), .7))
    return out
