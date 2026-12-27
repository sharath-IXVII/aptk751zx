#!/bin/bash
# approve.sh TOPIC LANG : keeps a checked film on its own branch and adds it to state/films.json (commit and push state/films.json afterwards)
cd "$(dirname "$0")/../.." || exit 1; git push -q origin refs/preview/$1-$2:refs/heads/film-$1-$2 && python3 - $1 $2 <<'P'
import json, sys
t, l = sys.argv[1:]; p = "state/films.json"; s = json.load(open(p)); f = next((f for f in s["films"] if f["key"] == t), None)
if not f: f = dict(key=t, languages={}); s["films"].append(f)
f["languages"][l] = dict(url=f"https://raw.githubusercontent.com/sharath-ixvii/aptk751zx/film-{t}-{l}/reel.mp4", approved=True, posted=f["languages"].get(l, {}).get("posted", {})); open(p, "w").write(json.dumps(s, indent=1, ensure_ascii=False) + "\n"); print(t, l, "approved")
P
