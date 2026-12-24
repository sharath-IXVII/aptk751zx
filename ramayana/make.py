"""Build one episode: python ramayana/make.py e01 [--fake] [--parts 1,2] [--shapes wide,tall] [--shots 3]
Result in build/: film.mp4 (long, 1920x1080), short1..5.mp4 (1080x1920), thumbnail.jpg, sheet_*.jpg"""
import argparse, json, multiprocessing as mp, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import soundfile as sf
import film, pictures, sound
from script import CH, load

def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)

def join(clips, wav, out):
    lst = out.with_suffix(".txt"); lst.write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    ff("-f", "concat", "-safe", 0, "-i", lst, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", 48000,
       "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out)

def seconds(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("ep"); a.add_argument("--fake", action="store_true"); a.add_argument("--parts", default="")
    a.add_argument("--shapes", default=""); a.add_argument("--shots", type=int, default=0); a.add_argument("--sound-only", action="store_true"); a = a.parse_args()
    B = Path("build"); B.mkdir(exist_ok=True); ep = load(a.ep); shapes = a.shapes.split(",") if a.shapes else ep["shapes"]; t0 = time.time()
    keep = [int(x) - 1 for x in a.parts.split(",")] if a.parts else range(len(ep["parts"]))
    ep["parts"] = [dict(ep["parts"][i], n=i + 1) for i in keep]
    if a.shots:
        for p in ep["parts"]: p["shots"] = p["shots"][:a.shots]
    if a.fake: pictures.make(ep, B / "pictures", shapes)
    for sh in shapes:   # Shorts are watched alone, so they introduce people again in every part; the film does it once
        met = set()
        for p in ep["parts"]:
            if sh == "tall": met = set()
            for s in p["shots"]:
                new = [n for n in dict.fromkeys(s["names"]) if n in CH["titles"] and CH["titles"][n][0] not in met][:2]
                if not s["place"]: s["intro_" + sh] = [CH["titles"][n] for n in new]; met |= {CH["titles"][n][0] for n in new}
    jobs = []
    for p in ep["parts"]:
        wav, sec = sound.part(p, a.fake); sf.write(B / f"part{p['n']}.wav", wav, sound.SR); print(f"part {p['n']}: {sec:.1f} s", flush=True)
        if sec > 88: raise SystemExit(f"Part {p['n']} is {sec:.0f} s; a Reel must stay under 88 s. Trim the script.")
        for sh in shapes:
            for i, s in enumerate(p["shots"]):
                name = f"{p['n']}_{i:02d}_{sh}"
                if not a.fake:
                    s[sh] = str(B / f"pictures/{name}.jpg")
                    if not a.sound_only: s["clip_" + sh] = str(B / f"clips/{name}.mp4")
                last = i == len(p["shots"]) - 1; tall = sh == "tall"
                jobs.append((s, sh, B / f"{sh}_{p['n']}_{i:02d}.mp4", p["n"] * 100 + i, i == 0, last,
                             ("RAMAYANA" if a.ep[0] == "r" else f"RAMAYANA  ·  EPISODE {ep['number']}  ·  PART {p['n']}") if tall else "", ("Follow for the next story" if a.ep[0] == "r" else "Follow for the next part" if p["n"] < 5 else "Next episode soon") if last and tall else ""))
    (B / "timeline.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
    if a.sound_only: sys.exit(0)
    missing = [x for j in jobs for x in [j[0].get("clip_" + j[1])] if x and not Path(x).exists()]
    if missing: raise SystemExit(f"missing clips: {missing}")
    with mp.get_context("spawn").Pool(os.cpu_count()) as pool:
        for i, _ in enumerate(pool.imap_unordered(film.render, jobs)): print("shot", i + 1, "/", len(jobs), round(time.time() - t0), flush=True)
    for sh in shapes:
        for p in ep["parts"]: join([B / f"{sh}_{p['n']}_{i:02d}.mp4" for i in range(len(p["shots"]))], B / f"part{p['n']}.wav", B / (f"short{p['n']}.mp4" if sh == "tall" else f"wide{p['n']}.mp4"))
    if "wide" in shapes:
        cream = (244, 234, 212); bg = ep["parts"][0]["shots"][-1]["wide"]
        film.card(B / "title.mp4", 7, [("रामायण", 330, 130, "tiro", film.GOLD), ("RAMAYANA", 520, 150, "cinzel", film.GOLD), (f"EPISODE {ep['number']}", 680, 44, "cinzel", cream), (ep["title"], 760, 62, "eb-garamond", cream)], bg)
        film.card(B / "end.mp4", 7, [("The story continues", 420, 84, "eb-garamond", cream), ("Subscribe for the next episode of the Ramayana", 560, 50, "eb-garamond", film.GOLD), ("Retold from the Ramayana of Valmiki. Dialogue is dramatised.", 700, 36, "eb-garamond", cream)], bg)
        film.thumbnail(ep["parts"][0]["shots"][min(1, len(ep["parts"][0]["shots"]) - 1)]["wide"], ep["title"], ep["number"], B / "thumbnail.jpg")
        sf.write(B / "title.wav", sound.title(7), sound.SR); join([B / "title.mp4"], B / "title.wav", B / "title_s.mp4"); join([B / "end.mp4"], B / "title.wav", B / "end_s.mp4")
        seq = [B / f"wide{p['n']}.mp4" for p in ep["parts"]]; seq = seq[:1] + [B / "title_s.mp4"] + seq[1:] + [B / "end_s.mp4"]
        ins = sum((["-i", s] for s in seq), []); n = len(seq)   # sound is re-joined sample by sample so it cannot drift
        ff(*ins, "-filter_complex", "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", 20, "-preset", "fast", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", B / "film.mp4")
    for f in [*B.glob("short?.mp4"), *([B / "film.mp4"] if "wide" in shapes else [])]:
        d = seconds(f); print(f.name, round(d, 1), "s"); ff("-i", f, "-vf", f"fps=20/{d},scale={'384' if 'film' in f.name else '216'}:-1,tile=5x4", "-frames:v", 1, B / f"sheet_{f.stem}.jpg")
    print("total", round(time.time() - t0), "s")
