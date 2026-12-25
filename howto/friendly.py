"""Voice test: the motor and gear part, told the way a friend would tell it. friendly.py Jahnavi+ -> out/hi_Jahnavi+.wav ("+" = with feeling)"""
import re, sys, time
import numpy as np, soundfile as sf
import voices as V
TEXT = ("[curious] अच्छा, एक बात बताओ। इन पहियों को घुमाएगा कौन? [excited] एक छोटी सी मोटर! "
        "देखो, मोटर घूमती तो बहुत तेज़ है, पर उसमें उतना दम नहीं होता। [curious] तो हम क्या करेंगे? "
        "[cheerful] बस, एक छोटा गियर और एक बड़ा गियर लगा देंगे। लो, अब स्पीड कम, और ताकत ज़्यादा! मज़ेदार है ना?")


if __name__ == "__main__":
    v = sys.argv[1]; plain = re.sub(r"\[\w+\] ", "", TEXT); best = None
    for seed in (1, 2, 3):
        t = time.time(); a, ok = V.say(TEXT if v.endswith("+") else plain, "hi", v.rstrip("+"), seed); c, got = V.heard(a, plain, "hi"); print(f"{v} take {seed}: {len(a) / V.SR:.1f} s, clear {c:.2f}, ended {ok}, pitch/lively {V.lively(a)}, took {time.time() - t:.0f} s | {got}", flush=True)
        sf.write(f"out/hi_{v}_{seed}.wav", a, V.SR)
