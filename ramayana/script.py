"""Read an episode script (see episodes/e01.txt) into plain data."""
import json, re
from pathlib import Path

HERE = Path(__file__).parent
CH = json.loads((HERE / "characters.json").read_text())


def load(ep: str) -> dict:
    out = {"key": ep, "number": int(ep[1:]), "style": "film", "shapes": ["wide", "tall"], "parts": []}
    for raw in (HERE / f"episodes/{ep}.txt").read_text().splitlines():
        l = raw.strip()
        if not l or l.startswith("#"):
            continue
        if l.startswith("TITLE "): out["title"] = l[6:]
        elif l.startswith("STYLE "): out["style"] = l[6:]   # a key of "styles" in characters.json
        elif l.startswith("SHAPES "): out["shapes"] = l[7:].split()
        elif l.startswith("END "): out["parts"][-1]["shots"][-1]["end"] = re.sub(r"\{(\w+)\}", lambda m: CH.get("looks_" + out["style"], {}).get(m[1], CH["looks"][m[1]]), l[4:]); out["parts"][-1]["shots"][-1]["end_names"] = re.findall(r"\{(\w+)\}", l[4:])     # the pose this shot moves to
        elif l.startswith("CLIP "): out["parts"][-1]["shots"][-1]["clip"] = l[5:]    # an unbroken shot made by chain.py
        elif l.startswith("HOOK "): out["hook"] = l[5:]
        elif l.startswith("PART "): out["parts"].append({"title": l[5:], "shots": []})
        elif l.startswith("SHOT "):
            mood, cam, fx, secs, prompt, action = [x.strip() for x in l[5:].split("|", 5)]
            names = re.findall(r"\{(\w+)\}", prompt)
            full = re.sub(r"\{(\w+)\}", lambda m: CH.get("looks_" + out["style"], {}).get(m[1], CH["looks"][m[1]]), prompt)
            out["parts"][-1]["shots"].append({"mood": mood, "cam": cam, "fx": "embers" if fx in ("impact", "action") else fx, "impact": fx == "impact", "action_cam": fx == "action", "prompt": full,
                                              "names": names, "lines": [], "secs": float(secs), "action": action, "place": ""})
        elif l.startswith("PLACE "): out["parts"][-1]["shots"][-1]["place"] = l[6:]
        else:
            who, text = l.split(": ", 1)
            if who not in CH["voices"]: raise ValueError(f"unknown speaker: {l}")
            out["parts"][-1]["shots"][-1]["lines"].append({"who": who, "text": text})
    for p in out["parts"]: p["fast"] = out["style"] == "anime"
    return out
