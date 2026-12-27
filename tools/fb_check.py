"""Read only: which Facebook page the films go to, and whether each posted film is public there. Changes nothing."""
import json, os, httpx
P, K = os.environ["META_PAGE_ID"].strip(), os.environ["META_PAGE_TOKEN"].strip(); A = "https://graph.facebook.com/v21.0/"
def get(path, **q):
    try: return httpx.get(A + path, params={**q, "access_token": K}, timeout=40).json()
    except Exception as e: return {"error": type(e).__name__}
def show(name, j): print(name, json.dumps(j, ensure_ascii=False).replace(K, "***")[:1500])
for f in ("name,link", "is_published", "followers_count,fan_count", "instagram_business_account{username}", "country_restrictions,age_restrictions"): show("page", get(P, fields=f))
show("app", {k: v for k, v in get("app").items() if k in ("name", "link", "error")})
for f in json.load(open("state/films.json"))["films"]:
    for lang, r in f["languages"].items():
        v = r.get("posted", {}).get("fb")
        if not v: continue
        print("---", f["key"], lang, v)
        for q in ("permalink_url,published,privacy,created_time,length", "status", "views", "post_id"): show(" ", get(v, fields=q))
        try:
            x = httpx.get(f"https://www.facebook.com/watch/?v={v}", follow_redirects=True, timeout=40, headers={"User-Agent": "Mozilla/5.0"}); print("  logged out:", x.status_code, str(x.url)[:120], "og:title" in x.text, "og:video" in x.text)
        except Exception as e: print("  logged out:", type(e).__name__)
show("feed", get(f"{P}/published_posts", fields="id,created_time,is_published,privacy,permalink_url", limit="8"))
