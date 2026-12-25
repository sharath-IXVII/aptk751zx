"""Posts a finished vertical video as a Reel on this channel's Facebook page. Needs META_PAGE_ID and META_PAGE_TOKEN (GitHub secrets).
  post(path, title, text, rec, save)    rec is this video's entry in the state file; rec["fb"] is set when it is posted, so nothing is posted twice
  python -m pipeline.facebook           asks Facebook for an upload place and stops there: shows that the page accepts videos, publishes nothing"""
import os, time
from pathlib import Path

API = "https://graph.facebook.com/v21.0"
page, key = (os.getenv("META_PAGE_ID") or "").strip(), (os.getenv("META_PAGE_TOKEN") or "").strip()
enabled = lambda: bool(page and key)


def ok(r, step: str) -> dict:
    if r.status_code >= 400: raise RuntimeError(f"{step}: {r.status_code} {r.text[:300]}".replace(key, "***"))
    return r.json()


def start() -> dict:
    import httpx
    return ok(httpx.post(f"{API}/{page}/video_reels", timeout=60, data={"upload_phase": "start", "access_token": key}), "start")


def state(vid: str) -> tuple[str, str]:  # (done | error | busy, link or reason)
    import httpx
    j = httpx.get(f"{API}/{vid}", params={"fields": "status,permalink_url", "access_token": key}, timeout=30).json(); p = j.get("status", {})
    if p.get("video_status") == "ready" or p.get("publishing_phase", {}).get("status") == "complete": return "done", "https://www.facebook.com" + j.get("permalink_url", "")
    bad = [q for q in ("uploading_phase", "processing_phase", "publishing_phase") if p.get(q, {}).get("status") == "error"]
    return ("error", str({q: p[q] for q in bad})[:300]) if bad or p.get("video_status") == "error" else ("busy", "")


def post(path: Path, title: str, text: str, rec: dict, save) -> str:
    import httpx
    if rec.get("fb_vid") and state(rec["fb_vid"])[0] != "error": rec["fb"] = rec["fb_vid"]; save(); return "was there already"  # the last run ended too early: never post twice
    data = Path(path).read_bytes(); a = start(); vid = a["video_id"]
    ok(httpx.post(a["upload_url"], timeout=600, content=data, headers={"Authorization": f"OAuth {key}", "offset": "0", "file_size": str(len(data))}), "upload")
    rec["fb_vid"] = vid; save()
    ok(httpx.post(f"{API}/{page}/video_reels", timeout=60, data={"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "title": title, "description": text, "access_token": key}), "publish")
    for _ in range(40):
        w, note = state(vid)
        if w != "busy": break
        time.sleep(10)
    if w == "error": rec.pop("fb_vid"); save(); raise RuntimeError(note)
    rec["fb"] = vid; save(); return note or "posted, still being processed"


if __name__ == "__main__":
    print("upload place received:" if enabled() and start().get("video_id") else "no Facebook page keys:", "nothing was published")
