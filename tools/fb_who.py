"""Which Facebook pages can this repo's token reach, and may it post there? Read-only: posts nothing, prints no token."""
import os, httpx
G = "https://graph.facebook.com/v21.0"
t = (os.getenv("IG_ACCESS_TOKEN") or "").strip()
print("token kind:", "Facebook / system user" if t.startswith("EAA") else "Instagram login" if t.startswith("IG") else "none or unknown")
def get(path, **p):
    r = httpx.get(f"{G}/{path}", params={**p, "access_token": t}, timeout=30)
    j = r.json() if r.headers.get("content-type", "").startswith(("application/json", "text/javascript")) else {}
    return r.status_code, j
def err(j): return str(j.get("error", {}).get("message", ""))[:160].replace(t, "***") if t else ""
if t.startswith("EAA"):
    c, j = get("me/permissions"); print("permissions:", ", ".join(sorted(x["permission"] for x in j.get("data", []) if x.get("status") == "granted")) or f"{c} {err(j)}")
    c, j = get("me/accounts", fields="id,name,tasks,followers_count,instagram_business_account{username}", limit=50)
    if c != 200: print("pages:", c, err(j))
    for p in j.get("data", []): print("page:", p["id"], "|", p["name"], "| linked Instagram:", p.get("instagram_business_account", {}).get("username", "-"), "| followers:", p.get("followers_count"), "| may post:", "CREATE_CONTENT" in p.get("tasks", []))
    if c == 200 and not j.get("data"): print("pages: none visible for this token")
print("META_PAGE_ID set:", bool(os.getenv("META_PAGE_ID")), "| META_PAGE_TOKEN set:", bool(os.getenv("META_PAGE_TOKEN")))
t = (os.getenv("META_PAGE_TOKEN") or "").strip(); pid = (os.getenv("META_PAGE_ID") or "").strip()
if t and pid:
    c, j = get(pid, fields="id,name,followers_count,instagram_business_account{username}"); print("page key ->", f"{j.get('id')} | {j.get('name')} | followers {j.get('followers_count')} | Instagram {j.get('instagram_business_account', {}).get('username', '-')}" if c == 200 else f"{c} {err(j)}")
    c, j = get("debug_token", input_token=t); d = j.get("data", {}); print("page key valid:", d.get("is_valid"), "| type:", d.get("type"), "| expires:", d.get("expires_at"), "| rights:", ", ".join(d.get("scopes", [])) or f"{c} {err(j)}", "|", str(d.get("error", {}).get("message", ""))[:160])
