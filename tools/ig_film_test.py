"""Finds out which way Instagram accepts a finished film. Makes upload places only, NOTHING is published."""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path[:0] = [".", "howto"]
import httpx
from pipeline import social
ig, tok = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"]; G = social._ig_graph(); url = sys.argv[1]
src = Path("film.mp4"); src.write_bytes(httpx.get(url, follow_redirects=True, timeout=300).content)
sh = lambda *a: subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)
sh("-i", str(src), "-t", "20", "-c", "copy", "short_raw.mp4"); full = Path("full.mp4"); sh("-i", str(src), "-vf", "scale=1080:1920:in_range=pc:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-profile:v", "high", "-level", "4.1", "-crf", "20", "-c:a", "copy", "-movflags", "+faststart", str(full)); sh("-i", str(full), "-t", "20", "-c", "copy", "-movflags", "+faststart", "short.mp4")
sh("-i", str(full), "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-level", "4.1", "-crf", "27", "-maxrate", "4M", "-bufsize", "8M", "-c:a", "copy", "-movflags", "+faststart", "small.mp4")
clean = lambda t: t.replace(tok, "***")[:260]
def wait(c):
    for _ in range(50):
        time.sleep(6); st = httpx.get(f"{G}/{c}", params={"fields": "status_code,status", "access_token": tok}, timeout=30).json()
        if st.get("status_code") in ("FINISHED", "ERROR"): break
    return clean(str(st))
def direct(p):
    r = httpx.post(f"{G}/{ig}/media", timeout=60, data={"media_type": "REELS", "upload_type": "resumable", "caption": "test", "access_token": tok})
    if r.status_code != 200: return clean("no place " + r.text)
    d = Path(p).read_bytes(); u = httpx.post(r.json()["uri"], content=d, timeout=600, headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(len(d))})
    return f"{len(d) >> 20} MB {u.status_code} {clean(u.text)} " + (wait(r.json()["id"]) if u.status_code == 200 else "")
def link(u):
    r = httpx.post(f"{G}/{ig}/media", timeout=60, data={"media_type": "REELS", "video_url": u, "caption": "test", "access_token": tok})
    return clean("no place " + r.text) if r.status_code != 200 else wait(r.json()["id"])
jobs = {"direct full": (direct, full), "direct small": (direct, "small.mp4"), "direct 20 s": (direct, "short.mp4"), "direct 20 s unconverted": (direct, "short_raw.mp4"), "link raw": (link, url)}
with ThreadPoolExecutor(5) as ex:
    for n, f in [(n, ex.submit(a, b)) for n, (a, b) in jobs.items()]:
        try: print("RESULT", n, "|", f.result(), flush=True)
        except Exception as e: print("RESULT", n, "| error", clean(str(e)), flush=True)
