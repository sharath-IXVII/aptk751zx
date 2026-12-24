"""Draw stills with an open picture model on the CPU (stable-diffusion.cpp, FLUX.2 klein).
python ramayana/draw.py cast                    -> build/cast/<NAME>.jpg, one portrait per character
python ramayana/draw.py shots e01 0/20 [parts]  -> build/pictures/<part>_<shot>_<shape>.png for this share of the work
A character's approved portrait (ramayana/cast/NAME.jpg) is given to the model as a reference, so
the same face returns in every scene."""
import os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from script import CH, HERE, load

SD = os.getenv("SD", "/tmp/sd/sd-cli"); M = Path(os.getenv("MODELS", "/tmp/m"))
SIZE = {"wide": (896, 512), "tall": (512, 896)}


def draw(prompt, w, h, out, seed, refs=()):
    t = time.time(); out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [SD, "--diffusion-model", M / "model.gguf", "--vae", M / "vae.safetensors", "--llm", M / "llm.gguf", "-p", prompt, "--cfg-scale", "1.0",
           "--steps", "4", "-W", w, "-H", h, "--seed", seed, "--diffusion-fa", "--vae-tiling", "-t", os.cpu_count(), "-o", out]
    for r in refs: cmd += ["-r", r]
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if p.returncode or not out.exists(): raise RuntimeError((p.stdout + p.stderr)[-1500:])
    print("DREW", out.name, round(time.time() - t), "s", flush=True)


def shots(ep, parts=()):
    """Every (part number, shot number, shape, shot), in a fixed order."""
    return [(pi, si, sh, s) for pi, p in enumerate(ep["parts"], 1) if not parts or pi in parts
            for si, s in enumerate(p["shots"]) for sh in ep["shapes"] if not s.get("clip")]


def picked(w, spec):
    """spec: comma list like "2_06,1_08_wide,1_03b" (part_shot, part_shot_shape, or part_shot + b for only its end pose)."""
    k = f"{w[0]}_{w[1]:02d}"; return k in spec.split(",") or k + "b" in spec.split(",") or f"{k}_{w[2]}" in spec.split(",")


def share(items, spec):
    i, n = map(int, spec.split("/")); return items[i::n]


def jpg(png):
    from PIL import Image
    Image.open(png).convert("RGB").save(png.with_suffix(".jpg"), quality=95); png.unlink()


if __name__ == "__main__":
    if sys.argv[1] == "cast":   # only characters without an approved portrait
        todo = [(n, l) for n, l in CH["looks"].items() if not (HERE / f"cast/{n}.jpg").exists()]
        for name, look in share(todo, sys.argv[2]):
            out = Path(f"build/pictures/cast_{name}.png")
            draw(f"{look}, waist-up portrait facing the camera, calm expression, plain dark background. {CH['style']}", 640, 640, out, 33); jpg(out)
    else:
        parts = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] else []
        redo = os.getenv("REDO", "")   # draw these again with a new seed
        name = lambda w: Path(f"build/pictures/{w[0]}_{w[1]:02d}_{w[2]}.png")
        ep = load(sys.argv[2]); look = CH["styles"][ep["style"]]; cast = HERE / ("cast" if ep["style"] == "film" else f"cast/{ep['style']}")
        need = lambda w: [name(w).with_suffix(".jpg")] + ([name(w).with_name(name(w).stem + "_b.jpg")] if w[3].get("end") else [])
        ready = lambda s: ep["style"] != "film" or all((cast / f"{n}.jpg").exists() for n in s["names"])
        todo = [w for w in shots(ep, parts) if (picked(w, redo) if redo else not all(q.exists() for q in need(w))) and ready(w[3])]
        only = set(filter(None, os.getenv("ONLY", "").split(",")))   # e.g. RAMA15,VISHNU: just the scenes with them
        if only: todo = [w for w in todo if only & set(w[3]["names"])]
        print(len(todo), "pictures to draw in total", flush=True)
        for w in share(todo, sys.argv[3]):
            pi, si, sh, s = w; refs = [cast / f"{n}.jpg" for n in dict.fromkeys(s["names"]) if (cast / f"{n}.jpg").exists()][:2]
            style = look if s["names"] else look.replace("intricate handcrafted costumes, ", "")   # else every bare hand gets royal sleeves
            files = need(w); seed = 1000 * pi + 10 * si + 7 + (int(os.getenv("GITHUB_RUN_NUMBER", 1)) * 100000 if redo else 0)
            end_only = f"{pi}_{si:02d}b" in redo.split(",")
            if not end_only and (redo or not files[0].exists()): draw(f"{s['prompt']}. {style}", *SIZE[sh], name(w), seed, refs); jpg(name(w))
            if s.get("end"):   # drawn from the first pose, so the hero, the place and the light stay the same
                out = files[1].with_suffix(".png")
                draw(f"The same characters, same costume, same place and same drawing style as the first reference image. Now {s['end']}. {style}", *SIZE[sh], out, seed + 1, [files[0], *([cast / f"{n}.jpg" for n in dict.fromkeys(s["names"] + s["end_names"]) if (cast / f"{n}.jpg").exists()][:1])]); jpg(out)
