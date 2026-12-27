"""Every video on the channel, oldest first (read-only): id, date, seconds, views, privacy, title."""
import re, sys
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client
yt = _client(); ch = yt.channels().list(part="snippet,statistics,contentDetails", mine=True).execute()["items"][0]
print("CHANNEL", ch["snippet"]["title"], ch["statistics"]); up = ch["contentDetails"]["relatedPlaylists"]["uploads"]; ids, tok = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute(); ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
    if not tok: break
rows = []
for i in range(0, len(ids), 50):
    for v in yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i + 50])).execute()["items"]:
        sec = sum(int(n) * {"D": 86400, "H": 3600, "M": 60, "S": 1}[u] for n, u in re.findall(r"(\d+)([DHMS])", v["contentDetails"].get("duration", "")))
        rows.append((v["snippet"]["publishedAt"], v["id"], sec, v["statistics"].get("viewCount", "0"), v["status"]["privacyStatus"], v["status"].get("publishAt", "-"), v["snippet"]["title"]))
for r in sorted(rows): print("VIDEO", *r, sep="\t")
print("TOTAL", len(ids), "listed", len(rows))
