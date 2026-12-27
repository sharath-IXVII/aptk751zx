"""Voice test: the motor and gear part, told the way a friend would tell it. friendly.py Jahnavi+ kn -> out/kn_Jahnavi+_1.wav ("+" = with feeling)"""
import re, sys, time
import numpy as np, soundfile as sf
import voices as V
TEXT = ("[curious] अच्छा, एक बात बताओ। इन पहियों को घुमाएगा कौन? [excited] एक छोटी सी मोटर! "
        "देखो, मोटर घूमती तो बहुत तेज़ है, पर उसमें उतना दम नहीं होता। [curious] तो हम क्या करेंगे? "
        "[cheerful] बस, एक छोटा गियर और एक बड़ा गियर लगा देंगे। लो, अब स्पीड कम, और ताकत ज़्यादा! मज़ेदार है ना?")
KN = ("[curious] ಸರಿ, ಈ ಚಕ್ರಗಳನ್ನು ತಿರುಗಿಸೋದು ಯಾರು? [excited] ಒಂದು ಚಿಕ್ಕ ಮೋಟಾರ್! "
      "ನೋಡಿ, ಮೋಟಾರ್ ತುಂಬಾ ವೇಗವಾಗಿ ತಿರುಗುತ್ತೆ, ಆದರೆ ಅದಕ್ಕೆ ಅಷ್ಟು ಶಕ್ತಿ ಇರಲ್ಲ. [curious] ಹಾಗಾದರೆ ಏನು ಮಾಡೋಣ? "
      "[cheerful] ಒಂದು ಚಿಕ್ಕ ಗೇರ್, ಒಂದು ದೊಡ್ಡ ಗೇರ್ ಹಾಕೋಣ. ಈಗ ವೇಗ ಕಡಿಮೆ, ಆದರೆ ಶಕ್ತಿ ಜಾಸ್ತಿ! ಸೂಪರ್ ಅಲ್ವಾ?")


if __name__ == "__main__":
    v, lang = sys.argv[1], sys.argv[2]; TEXT = KN if lang == "kn" else TEXT; plain = re.sub(r"\[\w+\] ", "", TEXT); best = None
    for seed in (1, 2, 3):
        t = time.time(); a, ok = V.say(TEXT if v.endswith("+") else plain, lang, v.rstrip("+"), seed); c, got = V.heard(a, plain, lang); print(f"{v} take {seed}: {len(a) / V.SR:.1f} s, clear {c:.2f}, ended {ok}, pitch/lively {V.lively(a)}, took {time.time() - t:.0f} s | {got}", flush=True)
        sf.write(f"out/{lang}_{v}_{seed}.wav", a, V.SR)
