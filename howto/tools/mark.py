"""Puts the name into the corner of finished reels that were rendered before the name was drawn in every frame.
python howto/tools/mark.py gearbox:en clutch:hi ...    needs git with push rights; adds one commit to the branch film-TOPIC-LANG, and never touches a film twice or one that is already being posted."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).parent.parent; sys.path[:0] = [str(H)]
import studio
R = H.parent; run = lambda *a, **k: subprocess.run(a, check=True, **k); studio.brand_image((1080, 1920)).save("/tmp/name.png"); bad = 0
for f in sys.argv[1:]:
    t, l = f.split(":"); b = f"film-{t}-{l}"; d = Path("/tmp") / b
    try:
        films = json.loads((R / "state/films.json").read_text())["films"]; rec = next(x for x in films if x["key"] == t)["languages"][l]
        if rec["posted"] or rec.get("started"): print(f, "is already posted, left alone"); continue
        run("git", "-C", str(R), "fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}"); run("git", "-C", str(R), "worktree", "add", "-q", "--detach", str(d), f"origin/{b}")
        if (d / "name.txt").exists(): print(f, "has the name already"); continue
        o = d / "new.mp4"; run("ffmpeg", "-v", "error", "-y", "-i", str(d / "reel.mp4"), "-i", "/tmp/name.png", "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", str(o))
        q = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)])); a, z, mb = q(d / "reel.mp4"), q(o), o.stat().st_size / 1e6
        if abs(a - z) > .1 or mb > 95: raise RuntimeError(f"length {a} -> {z}, {mb:.0f} MB")
        o.replace(d / "reel.mp4"); (d / "name.txt").write_text(studio.NAME + "\n"); run("git", "-C", str(d), "add", "reel.mp4", "name.txt"); run("git", "-C", str(d), "commit", "-qm", f"{t} {l}: the name in the corner"); run("git", "-C", str(d), "push", "-q", "origin", f"HEAD:refs/heads/{b}"); print(f, "done", round(mb), "MB", flush=True)
    except Exception as e: bad += 1; print(f, "FAILED", str(e)[:200], flush=True)
sys.exit(bool(bad))
