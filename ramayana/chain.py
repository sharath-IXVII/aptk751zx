"""One unbroken action, not separate pictures. The key poses of a movement are drawn one from another
(same hero, same place), then the video model fills in the movement from each pose to the next.
Every segment starts on the exact picture the last one ended on, so the joined result has no cuts.
python ramayana/chain.py key NAME K | move NAME K | join NAME      (NAME: ramayana/chains/NAME.json)"""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
from script import CH

what, name = sys.argv[1:3]; k = int(sys.argv[3]) if len(sys.argv) > 3 else 0
C = json.loads((HERE / f"chains/{name}.json").read_text()); W, H = C["size"]; K = Path("build/keys"); V = Path("build/segments")
look = CH.get("looks_" + C["style"], {}).get(C["who"], CH["looks"][C["who"]]); style = CH["styles"][C["style"]]
if what == "key":
    from draw import draw, jpg
    out = K / f"{k}.png"; pose = C["keys"][k]["pose"]
    text = f"{look}. {pose}. {C['place']}. {style}" if k == 0 else f"The same character from the reference image, same face, same costume, same drawing style. {look}. Now {pose}. {C['place']}. {style}"
    draw(text, W * 16 // 15 // 16 * 16, H * 16 // 15 // 16 * 16, out, C["seed"] + k, [K / "0.jpg"] if k else []); jpg(out)
elif what == "move":
    import torch
    from diffusers import AutoencoderKLLTXVideo, FlowMatchEulerDiscreteScheduler, LTXConditionPipeline, LTXVideoTransformer3DModel
    from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
    from diffusers.utils import export_to_video
    from PIL import Image
    from transformers import AutoTokenizer, T5EncoderModel
    R = "Lightricks/LTX-Video"; F = f"https://huggingface.co/{R}/blob/main/ltxv-2b-0.9.8-distilled.safetensors"
    tok = AutoTokenizer.from_pretrained(R, subfolder="tokenizer"); te = T5EncoderModel.from_pretrained("city96/t5-v1_1-xxl-encoder-bf16", torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
    x = tok(f"Hand-drawn 2D anime action scene, one continuous shot, the camera follows the hero. {C['keys'][k]['action']}. {C['place']}. Fast fluid full-body movement.", padding="max_length", max_length=192, truncation=True, return_tensors="pt")
    with torch.no_grad(): e = te(x.input_ids, attention_mask=x.attention_mask)[0].float()
    del te
    pipe = LTXConditionPipeline(scheduler=FlowMatchEulerDiscreteScheduler(shift=1.0, use_dynamic_shifting=False), vae=AutoencoderKLLTXVideo.from_single_file(F, torch_dtype=torch.float32), text_encoder=None, tokenizer=tok,
                                transformer=LTXVideoTransformer3DModel.from_single_file(F, torch_dtype=torch.float32)); pipe.vae.enable_tiling()
    n = C["keys"][k]["frames"]; im = [Image.open(K / f"{i}.jpg").convert("RGB").resize((W, H), Image.LANCZOS) for i in (k, k + 1)]
    v = pipe(conditions=[LTXVideoCondition(image=im[0], frame_index=0), LTXVideoCondition(image=im[1], frame_index=n - 1)], prompt_embeds=e, prompt_attention_mask=x.attention_mask, width=W, height=H, num_frames=n, frame_rate=24,
             timesteps=[1000, 993, 987, 981, 975, 909, 725, 0.03], guidance_scale=1.0, image_cond_noise_scale=.025, decode_timestep=.05, decode_noise_scale=.025, generator=torch.Generator().manual_seed(C["seed"] + k)).frames[0]
    V.mkdir(parents=True, exist_ok=True); export_to_video(v, str(V / f"{k}.mp4"), fps=24, quality=9)
else:
    n = len(C["keys"]) - 1; ins = sum((["-i", str(V / f"{i}.mp4")] for i in range(n)), [])   # drop each later segment's first frame: it repeats the last one
    f = "".join(f"[{i}:v]trim=start_frame={min(i, 1)},setpts=PTS-STARTPTS[v{i}];" for i in range(n)) + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", f, "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "build/chain.mp4"], check=True)
