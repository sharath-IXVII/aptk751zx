# look.sh TOPIC SIZE t1,t2 t3,t4 : quick test pictures, several at once (first: studio.py voice TOPIC --fake in $W/TOPIC). PY = a python with bpy
H=$(cd "$(dirname "$0")/.." && pwd); S=${W:-/tmp/films}; T=$1; W=$2; shift 2; mkdir -p $S/$T/build/how/f; cd $S/$T; rm -f build/how/f/*
for g in "$@"; do (n=${g//[^0-9]/}; d=$S/$T/p_$n; mkdir -p $d/build/how; cp build/how/timeline.json $d/build/how/; ln -sfn $H $d/howto; ln -sfn $H/../ramayana $d/ramayana; cd $d; rm -rf build/how/f; timeout 110 ${PY:-python3} howto/studio.py look $T $g $W 2>&1 | grep -E "Error|error|line |frame" | tail -8; cp build/how/f/*.jpg $S/$T/build/how/f/) & done; wait
cd build/how/f; ls | wc -l
montage -version >/dev/null 2>&1 && montage *.jpg -tile 6x -geometry +2+2 ../../../sheet.jpg || ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "tile=6x2" -frames:v 1 ../../../sheet.jpg
