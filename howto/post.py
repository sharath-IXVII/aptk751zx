"""Posts two topics a day in four languages, all on the GetYr ENT accounts (YouTube, Instagram, Facebook), each language at its own time.
python howto/post.py due      -> prints the film and language that is due now (nothing if none); needs no keys
python howto/post.py post     -> posts it        python howto/post.py plan -> shows the day's times and what is waiting

state/films.json: {"live": true, "films": [{"key": "train", "languages": {"en": {"url": "...", "approved": true, "posted": {}}}}]}
Only a film with approved: true is posted, one per run, and nothing at all while "live" is false.
Keys (GitHub secrets): YT_REFRESH_TOKEN, IG_USER_ID, META_PAGE_ID, META_PAGE_TOKEN. The same names with _HI, _TE, _KN move that language to its own channel."""
import datetime as dt, importlib, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).parent.parent; sys.path[:0] = [str(ROOT), str(ROOT / "howto")]
STATE = ROOT / "state/films.json"; IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); SLOTS = [(dt.time(h, 30), l) for h, l in ((8, "te"), (10, "kn"), (12, "hi"), (14, "en"), (16, "te"), (18, "kn"), (20, "hi"), (22, "en"))]; PLACES = ("yt", "ig", "fb")
load = lambda: json.loads(STATE.read_text())
key = lambda name, lang: (os.getenv(f"{name}_{lang.upper()}") or os.getenv(name) or "").strip()   # a language uses the ENT accounts until it has its own


def save(s): STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")


def started(f, lang): return f["languages"][lang].get("started") or (f.get("started", "") if lang == "en" else "")
def finished(f, lang): r = f["languages"][lang]; return r.get("done") or all(p in r.get("posted", {}) for p in PLACES)


def due(s, now=None):
    """(film, language) for a slot of today that has not been used, or None. Between the times, a film that was only partly posted is finished."""
    if not s.get("live"): return None
    now = (now or dt.datetime.now(dt.timezone.utc)).astimezone(IST); ok = lambda f, l: f["languages"].get(l, {}).get("approved") and not finished(f, l)
    for t, l in SLOTS:   # a time stays open for four hours, in case the machines were busy; after that it is skipped, so posts never bunch up
        t0 = dt.datetime.combine(now.date(), t, IST)
        if t0 <= now < t0 + dt.timedelta(hours=4) and not any(l in f["languages"] and started(f, l) and dt.datetime.fromisoformat(started(f, l)) >= t0 for f in s["films"]):
            for f in s["films"]:
                if ok(f, l) and not started(f, l): return f, l
    for f in s["films"]:
        for l in f["languages"]:
            if ok(f, l) and started(f, l) and f["languages"][l].get("tries", 0) < 4 and now.isoformat() > f["languages"][l].get("busy", ""): return f, l
    return None


def youtube(path, lang, meta):
    from google.oauth2.credentials import Credentials; from googleapiclient.discovery import build; from googleapiclient.http import MediaFileUpload
    c = Credentials(token=None, refresh_token=key("YT_REFRESH_TOKEN", lang), client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token")
    r = build("youtube", "v3", credentials=c, cache_discovery=False).videos().insert(part="snippet,status", media_body=MediaFileUpload(str(path), mimetype="video/mp4", resumable=True, chunksize=8 << 20),
        body={"snippet": {"title": meta[0][:100], "description": f"{meta[1]}\n\n{meta[2]}", "tags": re.findall(r"#(\w+)", meta[2]), "categoryId": "27", "defaultLanguage": lang, "defaultAudioLanguage": lang}, "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}})
    a = None
    while a is None: _, a = r.next_chunk(num_retries=5)
    return a["id"]


def ig_copy(path):
    """The copy Instagram accepts: H.264 level 4.1, normal video colours (the films use full range), index at the front."""
    import subprocess
    out = path.with_name(path.stem + "-ig.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf", "scale=1080:1920:in_range=pc:out_range=tv,setsar=1,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-level", "4.1", "-crf", "20", "-g", "60", "-bf", "2",
        "-maxrate", "8M", "-bufsize", "16M", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "128k", "-movflags", "+faststart", str(out)], check=True)
    return out


def instagram(path, lang, meta):
    import httpx
    path = ig_copy(path)
    ig, tok = key("IG_USER_ID", lang), os.environ["IG_ACCESS_TOKEN"].strip(); g = "https://graph.facebook.com/v21.0" if tok.startswith("EAA") else "https://graph.instagram.com/v21.0"
    def ok(r, step):
        if r.status_code >= 400: raise RuntimeError(f"Instagram {step}: {r.status_code} {r.text[:300]}".replace(tok, "***"))
        return r.json()
    box = ok(httpx.post(f"{g}/{ig}/media", timeout=60, data={"media_type": "REELS", "upload_type": "resumable", "caption": f"{meta[0]}\n\n{meta[1]}\n\n{meta[2]}", "share_to_feed": "true", "access_token": tok}), "start"); data = path.read_bytes()
    ok(httpx.post(box["uri"], timeout=600, content=data, headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(len(data))}), "upload")
    for _ in range(60):
        time.sleep(10); st = httpx.get(f"{g}/{box['id']}", timeout=30, params={"fields": "status_code,status", "access_token": tok}).json()
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") == "ERROR": raise RuntimeError(f"Instagram could not read the film: {st.get('status')}")
    else: raise RuntimeError("Instagram is still reading the film")
    return ok(httpx.post(f"{g}/{ig}/media_publish", timeout=60, data={"creation_id": box["id"], "access_token": tok}), "publish")["id"]


def seconds(path):
    """Length of an mp4, from its header."""
    d = path.read_bytes(); i = d.find(b"mvhd"); v = d[i + 4]; o = i + (24 if v else 16); return int.from_bytes(d[o + 4:o + (12 if v else 8)], "big") / int.from_bytes(d[o:o + 4], "big")


def facebook(path, lang, meta, rec, keep):
    from pipeline import facebook as fb
    fb.page, fb.key = key("META_PAGE_ID", lang), key("META_PAGE_TOKEN", lang); r = rec.setdefault("fb_state", {}); text = f"{meta[0]}\n\n{meta[1]}\n\n{meta[2]}"
    if seconds(path) < 90: fb.post(path, meta[0], text, r, keep); return r["fb"]
    import httpx   # the Reels door takes 90 seconds at most; longer films go in as an ordinary page video
    with open(path, "rb") as f: j = fb.ok(httpx.post(f"https://graph-video.facebook.com/v21.0/{fb.page}/videos", timeout=900, data={"title": meta[0], "description": text, "access_token": fb.key}, files={"source": ("film.mp4", f, "video/mp4")}), "video")
    r["fb"] = j["id"]; return j["id"]


def has(place, lang): return bool({"yt": key("YT_REFRESH_TOKEN", lang), "ig": key("IG_USER_ID", lang) and os.getenv("IG_ACCESS_TOKEN"), "fb": key("META_PAGE_ID", lang) and key("META_PAGE_TOKEN", lang)}[place])


def git(*a): import subprocess; return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).returncode == 0


def keep(key_, lang, r, claim=False):
    """Writes this one film's record on top of the newest state on GitHub, so other changes and late runs can never undo it. False if the film was claimed by another run."""
    for i in range(6):
        if not (git("fetch", "-q", "origin", "main") and git("reset", "-q", "--hard", "origin/main")): time.sleep(4); continue
        s = load()
        if claim and (lambda d: not d or (d[0]["key"], d[1]) != (key_, lang))(due(s)): return False
        next(f for f in s["films"] if f["key"] == key_)["languages"][lang] = r; save(s); git("add", "state/films.json")
        if git("diff", "--cached", "--quiet") or (git("commit", "-qm", f"Posting {key_} {lang}") and git("push", "-q", "origin", "HEAD:main")): return True
        time.sleep(3 + 2 * i)
    raise RuntimeError("GitHub did not take the record")


def post():
    """Claims the film on GitHub first and posts only after that; the record is saved again after every place."""
    if not git("fetch", "-q", "origin", "main") or not git("reset", "-q", "--hard", "origin/main"): raise RuntimeError("no newest state")
    s = load(); d = due(s)
    if not d: print("nothing is due"); return 0
    import httpx
    f, lang = d; r = f["languages"][lang]; k = f["key"]; r["started"] = started(f, lang) or dt.datetime.now(IST).isoformat(timespec="minutes"); r["tries"] = r.get("tries", 0) + 1; r["busy"] = (dt.datetime.now(IST) + dt.timedelta(minutes=58)).isoformat(timespec="minutes")
    if not keep(k, lang, r, claim=True): print("another run has this film"); return 0
    meta = importlib.import_module("words_" + k).META[lang]; bad = 0; done = r.setdefault("posted", {}); todo = [p for p in PLACES if p not in done and has(p, lang)]
    path = Path(f"/tmp/{k}-{lang}.mp4"); x = httpx.get(r["url"], follow_redirects=True, timeout=300); x.raise_for_status(); path.write_bytes(x.content)
    for p in todo:
        try: done[p] = facebook(path, lang, meta, r, lambda: keep(k, lang, r)) if p == "fb" else {"yt": youtube, "ig": instagram}[p](path, lang, meta)
        except Exception as e: bad += 1; print(f"{k} {lang} {p}: failed:", str(e)[:400]); continue
        print(f"{k} {lang} {p}: posted", done[p]); keep(k, lang, r)
    r.pop("busy"); r.update(done=True) if not bad else None; keep(k, lang, r)
    return bad


if __name__ == "__main__":
    s = load(); what = sys.argv[1]
    if what == "due": d = due(s); print(f"{d[0]['key']} {d[1]}" if d else "")
    elif what == "plan":
        for t, l in SLOTS: print(f"{t:%H:%M}", l, "| waiting:", ", ".join(f["key"] for f in s["films"] if f["languages"].get(l, {}).get("approved") and not started(f, l) and not finished(f, l)) or "nothing")
    else: sys.exit(1 if post() else 0)
