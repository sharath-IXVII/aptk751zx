"""Read only: opens each posted film as a stranger (no login) in a real browser, to see if it can be watched. Known public video first, made-up number last, to compare."""
import json, re
from playwright.sync_api import sync_playwright
P = "https://www.facebook.com/61596364494112/videos/"; V = [("known public", "https://www.facebook.com/facebook/videos/10153231379946729/")]
for f in json.load(open("state/films.json"))["films"]:
    for l, r in f["languages"].items():
        if r.get("posted", {}).get("fb"): V.append((f["key"] + " " + l, P + r["posted"]["fb"] + "/"))
V += [("made up", P + "111111111111111/"), ("whole page", "https://www.facebook.com/profile.php?id=61596364494112")]
from urllib.parse import quote
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); c = b.new_context(locale="en-US")
    for i, (n, u) in enumerate(V):
        for kind, link in (("embed", "https://www.facebook.com/plugins/video.php?href=" + quote(u, safe="")), ("page", u)):
            g = c.new_page()
            try:
                g.goto(link, timeout=25000, wait_until="domcontentloaded"); g.wait_for_timeout(3500)
                t = re.sub(r"\s+", " ", g.inner_text("body"))[:700 if n == "whole page" else 220]; print(n, "|", kind, "| video tags", g.locator("video").count(), "|", g.url[:90], "|", t); g.screenshot(path=f"shot_{i}_{kind}.png")
            except Exception as e: print(n, kind, type(e).__name__)
            g.close()
