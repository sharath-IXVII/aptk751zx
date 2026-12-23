"""Upload a finished episode to YouTube as PRIVATE, for the owner to review.
python ramayana/upload.py e01   (reads build/, writes state/ramayana.json)"""
import json, os, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parent.parent)]
os.environ["YT_PRIVACY"] = "private"
from pipeline.youtube_upload import upload
from script import load

ep = load(sys.argv[1]); B = Path("build"); S = Path("state/ramayana.json"); n = ep["number"]
st = json.loads(S.read_text()) if S.exists() else {}; mine = st.setdefault(ep["key"], {})
about = "Retold from the Ramayana of Valmiki. Dialogue is dramatised; pictures are digitally created."
tags = ["ramayana", "ramayan", "rama", "sita", "hanuman", "ravana", "hindu mythology", "indian epic", "ramayana in english", "ramayana full story"]
if "film" not in mine:
    mine["film"] = upload(B / "film.mp4", B / "thumbnail.jpg", {"title": f"Ramayana Episode {n}: {ep['title']}"[:100],
        "description": f"{ep['hook']}\n\nRamayana, Episode {n}: {ep['title']}.\n\n{about}\n\n#ramayana #rama #mythology", "tags": tags})
    S.write_text(json.dumps(st, indent=1))
for i, p in enumerate(ep["parts"], 1):
    if f"short{i}" in mine: continue
    mine[f"short{i}"] = upload(B / f"short{i}.mp4", None, {"title": f"{p['title']} | Ramayana Episode {n}, Part {i} #shorts"[:100], "short_hook": ep["hook"],
        "description": f"Ramayana, Episode {n}: {ep['title']}. Part {i} of {len(ep['parts'])}.\n\n{about}\n\n#ramayana #rama #mythology #shorts", "tags": tags})
    S.write_text(json.dumps(st, indent=1))
print(json.dumps(mine, indent=1))
