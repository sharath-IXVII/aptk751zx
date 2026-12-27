"""Deletes the old ENT videos the owner chose on 27 December 2026 (state/old_ent.json), and nothing else.
A video goes only if its id is on that list, it is on this channel and it was uploaded before the list ended. Run again to continue after YouTube's daily limit.
python tools/delete_old_ent.py check|delete [how many]"""
import json, sys
from pathlib import Path
sys.path.insert(0, ".")
from googleapiclient.errors import HttpError
from pipeline.youtube_upload import _client
F = Path("state/old_ent.json"); s = json.loads(F.read_text()); real = sys.argv[1] == "delete"; most = int(sys.argv[2]) if len(sys.argv) > 2 else 150   # leaves room in the daily limit for the uploads
yt = _client(); me = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]; todo = [i for i in s["ids"] if i not in s["deleted"]]; there = {}
for i in range(0, len(todo), 50):
    for v in yt.videos().list(part="snippet", id=",".join(todo[i:i + 50])).execute()["items"]: there[v["id"]] = v["snippet"]
n = 0
for i in todo:
    v = there.get(i)
    if not v: print("not on YouTube:", i); real and s["deleted"].append(i); continue
    if v["channelId"] != me or v["publishedAt"] > s["until"]: print("KEPT, does not match the list:", i); continue
    if not real: n += 1; continue
    if n >= most: break
    try: yt.videos().delete(id=i).execute()
    except HttpError as e: print("stopped:", e.resp.status, str(e)[:200]); break
    s["deleted"].append(i); n += 1; F.write_text(json.dumps(s, indent=1) + "\n")
if real: F.write_text(json.dumps(s, indent=1) + "\n")
print(("deleted" if real else "would delete"), n, "| left on the list:", len(s["ids"]) - len(s["deleted"]))
