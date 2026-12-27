"""Posts two topics a day, each in every language that has its own channel, to YouTube, Instagram and Facebook.
python howto/post.py due      -> prints the topic that is due now (nothing if none); needs no keys
python howto/post.py post     -> posts it        python howto/post.py plan -> shows what would be posted

state/films.json: {"live": false, "films": [{"key": "train", "languages": {"en": {"url": "...", "approved": true, "posted": {}}}}]}
Only a film with approved: true is posted, and nothing at all while "live" is false.
Keys (GitHub secrets): English uses YT_REFRESH_TOKEN, IG_USER_ID, META_PAGE_ID, META_PAGE_TOKEN; the others use the same names with _HI, _TE, _KN."""
import datetime as dt, importlib, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).parent.parent; sys.path[:0] = [str(ROOT), str(ROOT / "howto")]
STATE = ROOT / "state/films.json"; IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); SLOTS = [dt.time(12, 30), dt.time(19, 0)]; PLACES = ("yt", "ig", "fb")
load = lambda: json.loads(STATE.read_text())
key = lambda name, lang: (os.getenv(name if lang == "en" else f"{name}_{lang.upper()}") or "").strip()


def save(s): STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")


def due(s, now=None):
    """The film for the latest slot of today that has not been used. A film that was only partly posted is finished first."""
    if not s.get("live"): return None
    now = (now or dt.datetime.now(dt.timezone.utc)).astimezone(IST); past = [t for t in SLOTS if now.time() >= t]
    for f in s["films"]:
        if f.get("started") and not f.get("done") and f.get("tries", 0) < 4: return f
    used = [f for f in s["films"] if f.get("started", "")[:10] == now.date().isoformat()]
    if len(used) >= len(past): return None
    return next((f for f in s["films"] if not f.get("started") and any(l.get("approved") for l in f["languages"].values())), None)


def youtube(path, lang, meta):
    from google.oauth2.credentials import Credentials; from googleapiclient.discovery import build; from googleapiclient.http import MediaFileUpload
    c = Credentials(token=None, refresh_token=key("YT_REFRESH_TOKEN", lang), client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token")
    r = build("youtube", "v3", credentials=c, cache_discovery=False).videos().insert(part="snippet,status", media_body=MediaFileUpload(str(path), mimetype="video/mp4", resumable=True, chunksize=8 << 20),
        body={"snippet": {"title": meta[0][:100], "description": f"{meta[1]}\n\n{meta[2]}", "tags": re.findall(r"#(\w+)", meta[2]), "categoryId": "27", "defaultLanguage": lang, "defaultAudioLanguage": lang}, "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}})
    a = None
    while a is None: _, a = r.next_chunk(num_retries=5)
    return a["id"]


def instagram(path, lang, meta):
    import httpx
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


def post(s):
    f = due(s)
    if not f: print("nothing is due"); return 0
    import httpx
    keep = lambda: save(s); f.setdefault("started", dt.datetime.now(IST).isoformat(timespec="minutes")); f["tries"] = f.get("tries", 0) + 1; keep(); meta = importlib.import_module("words_" + f["key"]).META; bad = 0
    for lang, r in f["languages"].items():
        if not r.get("approved"): continue
        done = r.setdefault("posted", {}); todo = [p for p in PLACES if p not in done and has(p, lang)]; [print(f"{lang} {p}: no channel connected") for p in PLACES if p not in done and not has(p, lang)]
        if not todo: continue
        path = Path(f"/tmp/{f['key']}-{lang}.mp4"); x = httpx.get(r["url"], follow_redirects=True, timeout=300); x.raise_for_status(); path.write_bytes(x.content)
        for p in todo:
            try: done[p] = facebook(path, lang, meta[lang], r, keep) if p == "fb" else {"yt": youtube, "ig": instagram}[p](path, lang, meta[lang]); keep(); print(f"{lang} {p}: posted", done[p])
            except Exception as e: bad += 1; print(f"{lang} {p}: failed:", str(e)[:400])
    if not bad: f["done"] = True
    keep(); return bad


if __name__ == "__main__":
    s = load(); what = sys.argv[1]
    if what == "due": print((due(s) or {}).get("key", ""))
    elif what == "plan": f = due({**s, "live": True}, dt.datetime.now(IST).replace(hour=23)); print("next:", f and f["key"], {l: [p for p in PLACES if has(p, l)] for l in ("en", "hi", "te", "kn")})
    else: sys.exit(bool(post(s)))
