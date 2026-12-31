# add.sh TOPIC... : puts finished topics on the render line (all four languages), before the long film, and pushes
cd "$(dirname "$0")/../.." && python3 - "$@" <<'P'
import sys
p = "howto/line.txt"; q = open(p).read().rstrip("\n").split("\n"); i = next((i for i, l in enumerate(q) if l.startswith("again") and "long" in l), len(q))
new = [f"{t} {l}" for t in sys.argv[1:] for l in ("en", "hi", "te", "kn") if f"{t} {l}" not in q]; q[i:i] = new; open(p, "w").write("\n".join(q) + "\n")
P
git add howto && git commit -qm "New reels: $*

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GCfRSGMdApdjdFkpo7ixQ5" && git pull -q --rebase origin main && git push -q origin HEAD:main && git log --oneline -1
