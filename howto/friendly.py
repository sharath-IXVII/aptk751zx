"""Voice test: the motor and gear part, told the way a friend would tell it. friendly.py Jahnavi+ -> out/hi_Jahnavi+.wav ("+" = with feeling)"""
import re, sys, time
import numpy as np, soundfile as sf
import voices as V
TEXT = ("[curious] अच्छा, एक बात बताओ। इन पहियों को घुमाएगा कौन? [excited] एक छोटी सी मोटर! "
        "देखो, मोटर घूमती तो बहुत तेज़ है, पर उसमें उतना दम नहीं होता। [curious] तो हम क्या करेंगे? "
        "[cheerful] बस, एक छोटा गियर और एक बड़ा गियर लगा देंगे। लो, अब स्पीड कम, और ताकत ज़्यादा! मज़ेदार है ना?")


def lively(a):
    """How much the voice goes up and down, in semitones. A flat reading is about 2 to 3."""
    f = []
    for i in range(0, len(a) - 1200, 240):
        x = a[i:i + 1200] * np.hanning(1200)
        if np.abs(x).max() < .03: continue
        c = np.fft.irfft(np.abs(np.fft.rfft(x, 4096)) ** 2); lo, hi = V.SR // 400, V.SR // 75; k = lo + int(c[lo:hi].argmax())
        if c[k] > .45 * c[0]: f.append(V.SR / k)
    s = 12 * np.log2(np.array(f) / np.median(f)); s = s[np.abs(s) < 11]; return round(float(np.median(f))), round(float(s.std()), 2)


if __name__ == "__main__":
    v = sys.argv[1]; plain = re.sub(r"\[\w+\] ", "", TEXT); best = None
    for seed in (1, 2, 3):
        t = time.time(); a, ok = V.say(TEXT if v.endswith("+") else plain, "hi", v.rstrip("+"), seed); c, got = V.heard(a, plain, "hi"); print(f"{v} take {seed}: {len(a) / V.SR:.1f} s, clear {c:.2f}, ended {ok}, pitch/lively {lively(a)}, took {time.time() - t:.0f} s | {got}", flush=True)
        sf.write(f"out/hi_{v}_{seed}.wav", a, V.SR)
