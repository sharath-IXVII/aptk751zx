"""AVATAR MAX: mirror finished Higgsfield clips to the 'avatarmax' release, then post the next part.
avatarmax/jobs.json maps part -> clip URL (filled in as clips are generated).
avatarmax/posted.json lists parts already on YouTube. One part per run."""
import json, os, subprocess, sys, textwrap, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
D = Path(__file__).parent
eps = {e["part"]: e for e in json.load(open(D / "episodes.json"))}
jobs = json.load(open(D / "jobs.json"))
posted = json.load(open(D / "posted.json"))
REPO = os.environ.get("GITHUB_REPOSITORY", "")
def sh(*a, **k): return subprocess.run(a, check=True, **k)
assets = set(subprocess.run(["gh", "release", "view", "avatarmax", "--json", "assets", "-q", ".assets[].name"],
                            capture_output=True, text=True).stdout.split())
for part, url in sorted(jobs.items(), key=lambda x: int(x[0])):
    name = f"part{int(part):03d}.mp4"
    if name in assets: continue
    urllib.request.urlretrieve(url, name)
    sh("gh", "release", "upload", "avatarmax", name, "--clobber"); print("mirrored", name)
nxt = next((p for p in sorted(eps) if p not in posted), None)
if nxt is None or f"part{nxt:03d}.mp4" not in (assets | {f"part{int(p):03d}.mp4" for p in jobs}):
    print("nothing ready to post (next part:", nxt, ")"); sys.exit(0)
if os.getenv("POST", "1") != "1": sys.exit(0)
e = eps[nxt]; src = f"part{nxt:03d}.mp4"
if not Path(src).exists(): sh("gh", "release", "download", "avatarmax", "-p", src, "--clobber")
cap = "\n".join(textwrap.wrap(e["narration"], 30))
Path("cap.txt").write_text(cap); Path("top.txt").write_text(f"AVATAR MAX  ·  PART {nxt}")
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
vf = ("[0:v]" + f"drawtext=fontfile={F}:textfile=top.txt:fontcolor=white:fontsize=34:x=(w-tw)/2:y=70:box=1:boxcolor=black@0.45:boxborderw=14,"
      f"drawtext=fontfile={F}:textfile=cap.txt:fontcolor=white:fontsize=30:line_spacing=10:x=(w-tw)/2:y=h-th-170:box=1:boxcolor=black@0.5:boxborderw=18")
import asyncio, edge_tts
asyncio.run(edge_tts.Communicate(e["narration"], os.getenv("AM_VOICE", "en-IN-PrabhatNeural"), rate="+5%").save("voice.mp3"))
sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", "voice.mp3", "-filter_complex",
   vf.replace(",drawtext", ",drawtext") + "[v];[0:a]volume=0.30[bg];[1:a]adelay=600|600,volume=1.6[vo];[bg][vo]amix=inputs=2:duration=first:dropout_transition=0[a]",
   "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "out.mp4")
from pipeline.youtube_upload import upload, add_to_playlist
title = f"AVATAR MAX Part {nxt}: {e['title']} | Robots vs Humans 2050 #shorts"[:100]
desc = (f"AVATAR MAX — Part {nxt}: {e['title']}\n\n{e['narration']}\n\n"
        "A 200+ part sci-fi story. 2026: robots begin. 2050: an AI called Nexus rules the city — "
        "and one robot with blue eyes chooses humans. New parts every day.\n\n"
        "#AvatarMax #shorts #scifi #robots #AI #story #2050")
vid = upload(Path("out.mp4"), None, {"title": title, "description": desc,
             "tags": ["avatar max", "sci fi story", "robots vs humans", "AI story", "2050", "shorts"]})
try: add_to_playlist(vid, "AVATAR MAX — Robots vs Humans (in order)")
except Exception as x: print("playlist:", x)
posted.append(nxt); json.dump(posted, open(D / "posted.json", "w"))
print(f"posted part {nxt}: https://youtu.be/{vid}")
