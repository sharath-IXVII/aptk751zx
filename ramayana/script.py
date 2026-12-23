"""Read an episode script (see episodes/e01.txt) into plain data."""
import json, re
from pathlib import Path

HERE = Path(__file__).parent
CH = json.loads((HERE / "characters.json").read_text())


def load(ep: str) -> dict:
    out = {"key": ep, "number": int(ep[1:]), "parts": []}
    for raw in (HERE / f"episodes/{ep}.txt").read_text().splitlines():
        l = raw.strip()
        if not l or l.startswith("#"):
            continue
        if l.startswith("TITLE "): out["title"] = l[6:]
        elif l.startswith("HOOK "): out["hook"] = l[5:]
        elif l.startswith("PART "): out["parts"].append({"title": l[5:], "shots": []})
        elif l.startswith("SHOT "):
            mood, cam, fx, prompt = [x.strip() for x in l[5:].split("|", 3)]
            names = re.findall(r"\{(\w+)\}", prompt)
            full = re.sub(r"\{(\w+)\}", lambda m: CH["looks"][m[1]], prompt)
            out["parts"][-1]["shots"].append({"mood": mood, "cam": cam, "fx": fx, "prompt": full,
                                              "names": names, "lines": []})
        else:
            who, text = l.split(": ", 1)
            if who not in CH["voices"]: raise ValueError(f"unknown speaker: {l}")
            out["parts"][-1]["shots"][-1]["lines"].append({"who": who, "text": text})
    for p in out["parts"]:
        for s in p["shots"]:
            if not s["lines"]: raise ValueError(f"shot without a line: {s['prompt'][:60]}")
    return out
