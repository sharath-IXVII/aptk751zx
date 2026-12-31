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


_w = {}
def _listener():
    if not _w: import stable_whisper; _w["m"] = stable_whisper.load_model(os.environ.get("ASR", "large-v3-turbo"))
    return _w["m"]


def _k16(a): from scipy.signal import resample_poly; return resample_poly(a, 2, 3).astype(np.float32)
def _bare(s): import re; return re.sub(r"[^\w\u0900-\u0D7F]|[\u200c\u200d]", "", s)


def pieces(a, most=9.0):
    """The recording cut at its pauses into parts of at most about `most` seconds. The listening program can only write about 120 letters of Telugu or Kannada at a time; a longer line would be cut off in the middle of a word."""
    q = [(s + t) // 2 for s, t in silences(a, .1) if s and t < len(a)]; out, i = [], 0
    while len(a) - i > most * SR:
        ok = [c for c in q if i + 2 * SR < c <= i + most * SR and len(a) - c > SR]
        if not ok: ok = [c for c in q if c > i + most * SR and len(a) - c > SR][:1]
        if not ok: break
        out.append(a[i:ok[-1]]); i = ok[-1]
    return out + [a[i:]]


def heard(a, text, lang):
    """0..1: how much of the sentence a listening program understands."""
    import difflib; t = " ".join(_listener().transcribe(_k16(x), language=lang, fp16=False, verbose=None, regroup=False).text for x in pieces(a)); return difflib.SequenceMatcher(None, _bare(t), _bare(text), autojunk=False).ratio(), t


def weight(w):
    """Roughly how many syllables a word has."""
    n = sum(1 for i, c in enumerate(w) if ("\u0900" <= c <= "\u0D7F" and c.isalpha()) and not (i + 1 < len(w) and w[i + 1] in "\u094d\u0c4d\u0ccd")); return max(1, n) + .4


def by_pauses(a, text):
    """Word times from the pauses: every comma and full stop is matched with a silence, words in between share the time."""
    ws = text.split(); e = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same")); loud = np.percentile(e, 90); on = np.flatnonzero(e > .06 * loud); a0, a1 = on[0] / SR, on[-1] / SR
    q = np.r_[0, (e < .06 * loud).astype(int), 0]; d = np.diff(q); gaps = [(s / SR, t / SR) for s, t in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if (t - s) / SR > .12 and s / SR > a0 and t / SR < a1]
    cuts = [i for i, w in enumerate(ws[:-1]) if w[-1] in ".,?!।"]; W = np.r_[0, np.cumsum([weight(w) for w in ws])]; K, G = len(cuts), len(gaps); talk = a1 - a0 - sum(t - s for s, t in gaps)
    spoken = lambda x: (x - a0) - sum(max(0, min(x, t) - s) for s, t in gaps)   # talking time before x
    cost = np.full((K + 1, G + 1), 1e9); cost[0] = 0; back = {}
    for i in range(1, K + 1):
        for j in range(G + 1):
            cost[i, j], back[i, j] = cost[i - 1, j] + 1.2, (i - 1, j, None)   # this mark has no pause
            if j and cost[i, j - 1] <= cost[i, j]: cost[i, j], back[i, j] = cost[i, j - 1], (i, j - 1, None)
            if j:
                s, t = gaps[j - 1]; c = cost[i - 1, j - 1] + abs(spoken(s) - talk * W[cuts[i - 1] + 1] / W[-1]) - .8 * min(.5, t - s)
                if c < cost[i, j]: cost[i, j], back[i, j] = c, (i - 1, j - 1, j - 1)
    at, i, j = {}, K, G
    while i: pi, pj, g = back[i, j]; at.update({cuts[i - 1]: gaps[g]} if g is not None else {}); i, j = pi, pj
    out, first, t0 = [], 0, a0
    for c in sorted(at) + [len(ws) - 1]:
        end = at[c][0] if c in at else a1; q = t0 + (end - t0) * (W[first:c + 2] - W[first]) / (W[c + 1] - W[first]); out += [(q[n], q[n + 1]) for n in range(c + 1 - first)]
        if c in at: first, t0 = c + 1, at[c][1]
    return out


def align(a, text, lang):
    """Word times: the pauses give the frame; the listening program may move a word by up to 0.35 s."""
    base = by_pauses(a, text); ws = text.split(); far = 0
    try:
        got = [w for s in _listener().align(_k16(a), text, language=lang, verbose=None).segments for w in s.words]; txt = "".join(w.word.replace(" ", "") for w in got)
        if txt != "".join(ws): raise ValueError("other words")
        c = np.r_[0, np.cumsum([len(w.word.replace(" ", "")) for w in got])]; start = np.interp(np.r_[0, np.cumsum([len(w) for w in ws])][:-1], c, [w.start for w in got] + [got[-1].end])
        keep = [abs(s - b[0]) <= .35 for s, b in zip(start, base)]; far = keep.count(False); st = [float(s) if k else b[0] for s, b, k in zip(start, base, keep)]
    except Exception as x: print("pauses only:", str(x)[:80]); st = [b[0] for b in base]
    st = np.maximum.accumulate(st); print(f"words {len(ws)}, moved back to the pauses: {far}"); return [(float(s), float(max(s + .06, min(b[1], n)))) for s, b, n in zip(st, base, [*st[1:], base[-1][1]])]


def lively(a):
    """(pitch in Hz, how much it goes up and down in semitones). A flat reading is about 2 to 3."""
    f = []
    for i in range(0, len(a) - 1200, 240):
        x = a[i:i + 1200] * np.hanning(1200)
        if np.abs(x).max() < .03: continue
        c = np.fft.irfft(np.abs(np.fft.rfft(x, 4096)) ** 2); lo, hi = SR // 400, SR // 75; k = lo + int(c[lo:hi].argmax())
        if c[k] > .45 * c[0]: f.append(SR / k)
    s = 12 * np.log2(np.array(f) / np.median(f)); s = s[np.abs(s) < 11]; return round(float(np.median(f))), round(float(s.std()), 2)


def silences(a, least):
    e = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same")); d = np.diff(np.r_[0, (e < .05 * np.percentile(e, 90)).astype(int), 0]); return [(int(s), int(t)) for s, t in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if t - s > least * SR]


def tighten(a, most=.45):
    """No pause inside longer than `most` seconds; no silence before and after."""
    keep = np.ones(len(a), bool)
    for s, t in silences(a, .1):
        if s == 0: keep[:max(0, t - 960)] = False
        elif t >= len(a): keep[s + 2400:] = False
        elif t - s > most * SR: m = int(most * SR / 2); keep[s + m:t - m] = False
    return a[keep]


def halves(a, ws, first, second, lang):
    """Two lines said in one breath -> two recordings. Every likely pause is tried; the cut where both halves are understood best wins."""
    k = len(first.split()); x = (ws[k - 1][1] + ws[k][0]) / 2; q = [(t - s - 6000 * abs((s + t) / 2 / SR - x), (s + t) // 2) for s, t in silences(a, .05) if abs((s + t) / 2 / SR - x) < 2.5]; best = None
    for _, c in sorted(q, reverse=True)[:4] or [(0, int(x * SR))]:
        l, r = heard(a[:c], first, lang)[0], heard(a[c:], second, lang)[0]; print(f"cut at {c / SR:.2f}: {l:.2f} {r:.2f}", flush=True)
        if best is None or l + r > best[0] + .01: best = (l + r, c)
    return a[:best[1]], a[best[1]:]


def extra(got, text):
    """How many letters were said after the text was finished."""
    import difflib; g, t = _bare(got), _bare(text); m = [b for b in difflib.SequenceMatcher(None, g, t, autojunk=False).get_matching_blocks() if b.size > 1]; return max(0, len(g) - (m[-1].a + m[-1].size) - (len(t) - (m[-1].b + m[-1].size))) if m else 99


def line(text, lang, voice, feel=None):
    """The best of three recordings: clear, complete, nothing added, lively. `feel` is the text with [curious] and so on."""
    best = None
    for seed in range(1, 7):
        if seed > 3 and best[2] >= .75: break   # three takes are enough when one of them is clear
        t = time.time(); a, ended = say(feel or text, lang, voice, seed); a = tighten(a); c, got = heard(a, text, lang); more, (hz, up) = extra(got, text), lively(a / np.abs(a).max()); score = c - (0 if ended else .5) - (.15 if more > 4 else 0) + .025 * min(up, 5)
        print(f"take {seed}: {len(a) / SR:.1f} s, clear {c:.2f}, ended {ended}, added {more}, pitch {hz}, lively {up}, score {score:.3f}, took {time.time() - t:.0f} s | {got}", flush=True)
        if best is None or score > best[0]: best = (score, a, c)
    return best[1], best[2]
