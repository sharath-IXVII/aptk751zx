"""Checks finished renders and puts the good ones into the posting line (state/films.json), so that nobody has to wait for them.
python howto/auto.py list   -> what is finished and not checked yet        python howto/auto.py   -> checks them; good: branch film-TOPIC-LANG and state/films.json, bad: state/rejected.json with the reason
Looked at: length, size, black, frozen and silent parts, loudness, and for Hindi, Telugu and Kannada how clearly every line was understood. The pictures are looked at before a film goes into line.txt."""
import json, os, re, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from line import REPO, api, runs
ROOT = Path(__file__).parent.parent; STATE, BAD = ROOT / "state/films.json", ROOT / "state/rejected.json"; TITLE = re.compile(r"Film (\w+) \((\w+)\)$")
sh = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, text=True, cwd=ROOT, **k)


def job_log(i):
    """What a job wrote. GitHub sometimes refuses for a moment, so it is asked several times."""
    for n in range(5):
        for more in (["--allow-escape-sequences"], []):   # newer gh refuses colour codes without this word, older gh does not know it
            r = subprocess.run(["gh", "api", *more, f"{REPO}/jobs/{i}/logs"], capture_output=True, cwd=ROOT)
            if r.returncode == 0: break
        if r.returncode == 0: return re.sub(r"(?m)^\S+Z ", "", r.stdout.decode("utf-8", "replace"))
        time.sleep(5 * (n + 1))
    raise RuntimeError(f"log of job {i}: " + r.stderr.decode("utf-8", "replace")[:200])


rejected = lambda: json.loads(BAD.read_text()) if BAD.exists() else {}


def waiting(state, films, bad):
    """[(topic, language, run)]: the newest render of each film that is finished, good so far, and not in the posting line."""
    have = {(f["key"], l) for f in state["films"] for l in f["languages"]}; seen, out = set(), []
    for r in sorted(films, key=lambda r: -r["id"]):
        m = TITLE.match(r["display_title"])
        if not m or m.groups() in seen: continue
        seen.add(m.groups())
        if m.groups() not in have and r["conclusion"] == "success" and str(r["id"]) not in bad and (ROOT / f"howto/story_{m[1]}.py").exists(): out.append((*m.groups(), r["id"]))
    return out[::-1]


def faults(text, info, lang):
    """What is wrong with the film, from what ffmpeg says."""
    w, h, d = info; out = []
    if (w, h) != (1080, 1920): out.append(f"size {w}x{h}")
    if not 35 < d < 178: out.append(f"length {d:.0f} s")
    out += ["black part"] * ("black_start" in text) + ["frozen part"] * ("freeze_start" in text) + ["silent part"] * ("silence_start" in text); v = float(re.search(r"mean_volume: (-?[\d.]+)", text)[1])
    return out + ([f"loudness {v}"] if not -21 < v < -13 else [])


def voice(log, need=.75):
    """Every spoken line must have a chosen take (the best score) that was understood well enough."""
    out = []
    for part in re.split(r"(?m)^== ", log)[1:]:
        t = [(float(s), float(c), e) for c, e, s in re.findall(r"clear ([\d.]+), ended (\w+),.*?score (-?[\d.]+)", part)]
        cut = [(float(l) + float(r), min(float(l), float(r))) for l, r in re.findall(r"cut at [\d.]+: ([\d.]+) ([\d.]+)", part)]   # two lines said in one breath: each half was also listened to by itself, and the best cut is the one in the film
        if not t or (max(cut)[1] if cut else max(t)[1]) < need or max(t)[2] != "True": out.append("voice of: " + part.split("\n")[0][:40])
    return out


def check(topic, lang, run):
    b = f"howto-preview-{topic}" + ("" if lang == "en" else f"-{lang}"); ref = f"refs/preview/{topic}-{lang}"; sh("git", "fetch", "-q", "--depth=1", "origin", f"+{b}:{ref}"); p = Path("/tmp") / f"{topic}_{lang}.mp4"
    with open(p, "wb") as f: subprocess.run(["git", "show", f"{ref}:reel.mp4"], check=True, stdout=f, cwd=ROOT)
    s = json.loads(sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", str(p)).stdout)
    t = sh("ffmpeg", "-hide_banner", "-i", str(p), "-vf", "fps=6,scale=270:-1,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=1.5", "-af", "silencedetect=n=-45dB:d=1.2,volumedetect", "-f", "null", "-").stderr; out = faults(t, (s["streams"][0]["width"], s["streams"][0]["height"], float(s["format"]["duration"])), lang)
    if lang != "en":
        jobs = {j["name"]: j["id"] for q in (1, 2) for j in api(f"{REPO}/runs/{run}/jobs?filter=all&per_page=100&page={q}")["jobs"] if j["name"].startswith("speak") and j["conclusion"] == "success"}
        logs = [job_log(i) for i in jobs.values()]; out += [x for l in logs for x in voice("\n" + l)] if any("== " in l for l in logs) else ["no voice report"]
    return out, ref


if __name__ == "__main__":
    todo = waiting(json.loads(STATE.read_text()), runs("howto.yml"), rejected()); print("to check:", ", ".join(f"{t} {l}" for t, l, _ in todo) or "nothing")
    if "list" in sys.argv: sys.exit()
    failed = 0
    for t, l, r in todo:
        try: bad, ref = check(t, l, r)
        except Exception as x: failed = 1; print(t, l, "could not be checked now, the next run tries again:", str(x)[:300], (getattr(x, "stderr", "") or "")[:300]); continue   # one film never stops the others
        print(t, l, "GOOD" if not bad else "BAD: " + "; ".join(bad))
        if "dry" in sys.argv: continue
        if not bad: sh("git", "push", "-q", "origin", f"+{ref}:refs/heads/film-{t}-{l}")
        for go in range(4):   # somebody else may push at the same moment
            sh("git", "fetch", "-q", "origin", "main"); sh("git", "reset", "-q", "--hard", "origin/main"); s, no = json.loads(STATE.read_text()), rejected()
            if bad: no[str(r)] = f"{t} {l}: " + "; ".join(bad); BAD.write_text(json.dumps(no, indent=1, ensure_ascii=False) + "\n")
            else:
                f = next((f for f in s["films"] if f["key"] == t), None)
                if not f: f = dict(key=t, languages={}); s["films"].append(f)
                f["languages"].setdefault(l, dict(url=f"https://raw.githubusercontent.com/{os.getenv('GITHUB_REPOSITORY', 'sharath-ixvii/aptk751zx')}/film-{t}-{l}/reel.mp4", approved=True, posted={})); STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
            sh("git", "add", "state"); sh("git", "commit", "-qm", f"Film {t} {l}: " + ("checked, goes into the posting line" if not bad else "did not pass the checks"))
            if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=ROOT).returncode == 0: break
        else: sys.exit("could not save the result")
    sys.exit(failed)
