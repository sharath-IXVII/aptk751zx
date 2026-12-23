
import gc, os, time, torch
from diffusers import AutoencoderKLLTXVideo, FlowMatchEulerDiscreteScheduler, LTXConditionPipeline, LTXVideoTransformer3DModel
from diffusers.utils import export_to_video
from transformers import AutoTokenizer, T5EncoderModel
os.makedirs("out", exist_ok=True); t = time.time(); log = lambda *a: print("MOTION", *a, round(time.time() - t), "s", flush=True)
R = "Lightricks/LTX-Video"; F = f"https://huggingface.co/{R}/blob/main/ltxv-2b-0.9.8-distilled.safetensors"
P = ["Cinematic film shot. An old Indian king with a silver beard, golden crown and ivory silk robes slowly turns his head on a palace balcony at dusk, his eyes wet, robes moving in the wind, city lamps glowing far below. Slow camera push-in, realistic, dramatic light.",
     "Cinematic film shot. A great sacred fire on a stone altar at night suddenly rises high, sparks flying, white-robed priests around it raise their arms and step back. Realistic, dramatic light."]
tok = AutoTokenizer.from_pretrained(R, subfolder="tokenizer"); te = T5EncoderModel.from_pretrained("city96/t5-v1_1-xxl-encoder-bf16", torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
emb = []
for p in P:
    x = tok(p, padding="max_length", max_length=192, truncation=True, return_tensors="pt")
    with torch.no_grad(): emb.append((te(x.input_ids, attention_mask=x.attention_mask)[0].float(), x.attention_mask))
del te; gc.collect(); log("prompts read")
tr = LTXVideoTransformer3DModel.from_single_file(F, torch_dtype=torch.float32); vae = AutoencoderKLLTXVideo.from_single_file(F, torch_dtype=torch.float32); vae.enable_tiling()
pipe = LTXConditionPipeline(scheduler=FlowMatchEulerDiscreteScheduler(shift=1.0, use_dynamic_shifting=False), vae=vae, text_encoder=None, tokenizer=tok, transformer=tr); log("model loaded")
for i, (e, m) in enumerate(emb):
    v = pipe(prompt_embeds=e, prompt_attention_mask=m, width=[832, 480][i], height=[480, 832][i], num_frames=97, frame_rate=24, timesteps=[1000, 993, 987, 981, 975, 909, 725, 0.03], guidance_scale=1.0,
             decode_timestep=.05, decode_noise_scale=.025, generator=torch.Generator().manual_seed(3), callback_on_step_end=lambda p, k, tt, kw: (log("step", k), kw)[1]).frames[0]
    export_to_video(v, f"out/m{i}.mp4", fps=24, quality=9); log("clip", i)
