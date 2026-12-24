"""Turn each still into a moving clip with an open video model on the CPU (LTX-Video, distilled).
python ramayana/move.py e01 0/20 [parts]   reads build/pictures and build/timeline.json, writes build/clips"""
import gc, json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from draw import picked, share, shots
from script import load

R = "Lightricks/LTX-Video"; F = f"https://huggingface.co/{R}/blob/main/ltxv-2b-0.9.8-distilled.safetensors"
SIZE = {"wide": (832, 480), "tall": (480, 832)}
CAM = {"push": "slow camera push-in", "pull": "slow camera pull-back", "left": "slow camera pan left", "right": "slow camera pan right", "rise": "camera slowly rising"}
parts = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else []
ONLY, SKIP = os.getenv("ONLY", ""), os.getenv("SKIP", "")
ep = load(sys.argv[1]); LOOK = {"film": "Cinematic film shot", "anime": "Hand-drawn 2D anime action scene, cel shading"}[ep["style"]]
todo = [w for w in shots(ep, parts) if (not ONLY or picked(w, ONLY)) and not (SKIP and picked(w, SKIP))]
work = [w for w in share(todo, sys.argv[2]) if not Path(f"build/clips/{w[0]}_{w[1]:02d}_{w[2]}.mp4").exists()]
durs = {(p["n"], i): s["dur"] for p in json.loads(Path("build/timeline.json").read_text())["parts"] for i, s in enumerate(p["shots"])}
Path("build/clips").mkdir(parents=True, exist_ok=True)
if not work: raise SystemExit("nothing to move")
if "--check" in sys.argv: raise SystemExit(0)
import torch
from diffusers import AutoencoderKLLTXVideo, FlowMatchEulerDiscreteScheduler, LTXConditionPipeline, LTXVideoTransformer3DModel
from diffusers.utils import export_to_video
from PIL import Image
from transformers import AutoTokenizer, T5EncoderModel
from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
t = time.time()
tok = AutoTokenizer.from_pretrained(R, subfolder="tokenizer")
te = T5EncoderModel.from_pretrained("city96/t5-v1_1-xxl-encoder-bf16", torch_dtype=torch.bfloat16, low_cpu_mem_usage=True); emb = []
for pi, si, sh, s in work:
    text = f"{LOOK}, {CAM[s['cam']]}. {s['prompt']}. {s['action']}. {'Natural realistic movement, dramatic light, film grain' if ep['style'] == 'film' else 'Fast dynamic movement, flying sparks, dramatic light'}."
    x = tok(text, padding="max_length", max_length=192, truncation=True, return_tensors="pt")
    with torch.no_grad(): emb.append((te(x.input_ids, attention_mask=x.attention_mask)[0].float(), x.attention_mask))
del te; gc.collect(); print("MOVE prompts", round(time.time() - t), "s", flush=True)
tr = LTXVideoTransformer3DModel.from_single_file(F, torch_dtype=torch.float32); vae = AutoencoderKLLTXVideo.from_single_file(F, torch_dtype=torch.float32); vae.enable_tiling()
pipe = LTXConditionPipeline(scheduler=FlowMatchEulerDiscreteScheduler(shift=1.0, use_dynamic_shifting=False), vae=vae, text_encoder=None, tokenizer=tok, transformer=tr)
def still(name, w, h):
    im = Image.open(f"build/pictures/{name}.jpg").convert("RGB"); k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


for (pi, si, sh, s), (e, m) in zip(work, emb):
    t = time.time(); w, h = SIZE[sh]; name = f"{pi}_{si:02d}_{sh}"; im = still(name, w, h)
    n = min(73 if s.get("end") else 121, int(-(-durs[pi, si] * 24 // 8)) * 8 + 1)
    conds = [LTXVideoCondition(image=im, frame_index=0)] + ([LTXVideoCondition(image=still(f"{name}_b", w, h), frame_index=n - 1)] if s.get("end") else [])
    # fewer frames for pose to pose: long ones run a free machine out of memory, and film.py spreads the movement anyway
    v = pipe(conditions=conds, prompt_embeds=e, prompt_attention_mask=m, width=w, height=h, num_frames=n, frame_rate=24, timesteps=[1000, 993, 987, 981, 975, 909, 725, 0.03],
             guidance_scale=1.0, image_cond_noise_scale=.025, decode_timestep=.05, decode_noise_scale=.025, generator=torch.Generator().manual_seed(1000 * pi + si)).frames[0]
    export_to_video(v, f"build/clips/{name}.mp4", fps=24, quality=9); print("MOVED", name, n, "frames", round(time.time() - t), "s", flush=True)
