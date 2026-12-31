"""A film that failed gets one more try by itself. Starts the next film of howto/line.txt when no film is being rendered, so that the machines are never full when a film has to be posted.
python howto/line.py         -> starts it        python howto/line.py show -> only says what it would do"""
import json, os, subprocess, sys
from pathlib import Path
REPO = "repos/" + os.getenv("GITHUB_REPOSITORY", "sharath-ixvii/aptk751zx") + "/actions"


def api(*a): r = subprocess.run(["gh", "api", *a], capture_output=True, text=True, check=True).stdout; return json.loads(r) if r.strip() else {}
def runs(flow): return [r for p in (1, 2, 3) for r in api(f"{REPO}/workflows/{flow}/runs?per_page=100&page={p}")["workflow_runs"]]


def failed(q): r = max(q, key=lambda r: r["id"]); return r["id"] if r["run_attempt"] == 1 and r["conclusion"] != "success" and r["created_at"] > "2026-12-31" else 0   # its missing parts are made once more by themselves


def pick(lines, films, longs):
    """The next line to start, or None."""
    if any(r["status"] != "completed" for r in films + longs): return None
    for l in sorted(lines, key=lambda l: "long" in l.split()):   # shorts first
        a = l.split()
        if a[0] == "again":
            if any(str(r["id"]) == a[1] and r["run_attempt"] == 1 and r["conclusion"] != "success" for r in films + longs): return a
        elif a[0] == "new":   # once more from the beginning, as long as RUN is still the newest render of this film
            q = [r for r in films if r["display_title"] == f"Film {a[2]} ({a[3]})"]
            if q and str(max(r["id"] for r in q)) == a[1]: return a
            if q and failed(q): return ["again", str(failed(q)), *a[2:]]
        else:
            q = [r for r in films if r["display_title"] == f"Film {a[0]} ({a[1]})"]
            if not q: return a
            if failed(q): return ["again", str(failed(q)), *a]
    return None


if __name__ == "__main__":
    lines = [l for l in (Path(__file__).parent / "line.txt").read_text().splitlines() if l.strip() and l[0] != "#"]; a = pick(lines, runs("howto.yml"), runs("long.yml"))
    print("next:", " ".join(a) if a else "nothing (a film is being rendered, or the line is empty)")
    if a and "show" not in sys.argv:
        if a[0] == "again": api("-X", "POST", f"{REPO}/runs/{a[1]}/rerun-failed-jobs")
        else: a = a[-2:]; api("-X", "POST", f"{REPO}/workflows/howto.yml/dispatches", "-f", "ref=main", "-f", f"inputs[story]={a[0]}", "-f", f"inputs[lang]={a[1]}")
