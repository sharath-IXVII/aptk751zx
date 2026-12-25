"""Hindi, Telugu and Kannada teacher voice on an ordinary computer (no graphics card), using the open maya2-native speech model (Apache-2.0).
say(text, lang) -> samples at 24 kHz"""
import os, sys, time
import numpy as np
SR = 24000; SRC = os.environ.get("VOICE_SRC", "/tmp/voice-src"); _m = {}


def _load():
    if _m: return _m
    sys.path.insert(0, SRC); import torch
    from maya3 import hub; from maya3.prompt import load_named_voices, VoiceRegistry
    from tts.model.load_s3 import load_model_for_eval; from tts.data.packing_v2 import PackerV2; from transformers import MimiModel; from scripts import s2_serve_controls as S
    torch.set_num_threads(os.cpu_count()); r = hub.resolve("maya-research/maya2-native"); t = time.time()
    m, _ = load_model_for_eval(r["ckpt"], device="cpu", dtype=torch.bfloat16, cfg={"model": {"backbone": r["backbone_dir"], "attn": "sdpa"}, "data": {"max_tokens": 8192}}, config=f"{SRC}/configs/s3_fresh_v1.yaml", amortize_frac=1.0, require_anchor=True, verbose=False)
    m = m.float().eval(); reg = VoiceRegistry(); load_named_voices(reg, r["voices_json"])
    _m.update(torch=torch, m=m, S=S, reg=reg, pack=PackerV2(m.backbone.tokenizer, m.backbone.token_ids, max_tokens=8192), prior=S.load_prior(f"{SRC}/configs/text_frames_prior.json"), mimi=MimiModel.from_pretrained(r["mimi_dir"]).eval()); print("voice model ready", round(time.time() - t), "s", flush=True); return _m


def say(text, lang, voice="Malini", seed=1):
    g = _load(); from tts.tokens import AEOS_CLASS
    torch, m, S = g["torch"], g["m"], g["S"]
    with torch.inference_mode():
        torch.manual_seed(seed); v = g["reg"].get(voice); v.spk_refs = np.zeros((1, 192), np.float32) if v.spk_refs is None else v.spk_refs
        mem = m.depth.spk_memory(torch.zeros(1, 1, 192), "ecapa", null_mask=torch.tensor([True])); mask = torch.ones(1, 1, dtype=torch.bool)
        prompt, _ = S.prompt_from_example(v.builder.example(g["pack"], v, text, lang), m, "cpu", torch.float32, 32); ef, er = S.expected_frames(g["prior"], lang, len(text)); cap, low = int(2 * (ef + er) + 40), max(4, int(.5 * ef))
        h, past = m.backbone(prompt, past_key_values=None, use_cache=True); h = h[:, -1]; out = []; H = 0.0
        for t in range(cap):
            lg = m.backbone.cb0_logits(h).float()[0]; last = [int(o[0]) for o in out[-12:]]
            if last: lg[list(set(last))] -= .8
            lg = lg / .9; lg[lg < lg.topk(64).values[-1]] = -float("inf"); p = lg.softmax(-1); pe = float(p[AEOS_CLASS])
            if t >= low:
                H = 1 - (1 - H) * (1 - pe)
                if int(p.argmax()) == AEOS_CLASS or pe >= .35 or H >= .6: break
            p[AEOS_CLASS] = 0; fr = m.depth.generate(h, torch.multinomial(p / p.sum(), 1), mem, q_serve=32, temp=.7, top_k=64, ref_mask=mask)[0]; out.append(fr)
            h, past = m.backbone(m.audio_in.frames(fr[None], 32)[None].float(), past_key_values=past, use_cache=True); h = h[:, -1]
        a = g["mimi"].decode(torch.stack(out, -1)[None].long())[0][0, 0].float().numpy(); return a, t < cap - 1
