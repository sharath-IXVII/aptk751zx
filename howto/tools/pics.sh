# pics.sh TOPIC [SIZE] [2|1] : test pictures of every line of a film (at a third and at the end of the line) -> $W/TOPIC/sheet.jpg, 10 in a row
H=$(cd "$(dirname "$0")/.." && pwd); T=$1; Z=${2:-216}; K=${3:-2}; D=$W/$T; rm -rf $D/pics; mkdir -p $D/pics
G=$(python3 - $D $K <<'P'
import json, sys
L = json.load(open(sys.argv[1] + "/build/how/timeline.json"))["lines"]; ts = [round(l["t0"] + f * (l["words"][-1][2] - l["t0"]), 2) for l in L for f in ((.36, .97) if sys.argv[2] == "2" else (.8,))]
print(*[",".join(map(str, ts[i::3])) for i in range(3)])
P
)
i=0; for g in $G; do (i=$i; d=$D/q_$i; mkdir -p $d/build/how; cp $D/build/how/timeline.json $d/build/how/; ln -sfn $H $d/howto; ln -sfn $H/../ramayana $d/ramayana; cd $d; rm -rf build/how/f; timeout 170 ${PY:-python3} howto/studio.py look $T $g $Z 2>&1 | grep -E "Error|error|line " | tail -8; mv build/how/f/*.jpg $D/pics/) & i=$((i+1)); done; wait
ls $D/pics | wc -l; ffmpeg -v error -y -pattern_type glob -i "$D/pics/*.jpg" -vf "tile=$(( ($(ls $D/pics | wc -l) + K - 1) / K ))x$K:padding=3" -frames:v 1 $D/sheet.jpg
