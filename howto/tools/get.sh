#!/bin/bash
# get.sh TOPIC LANG RUN : waits for a render, fetches it to $W/TOPIC_LANG, makes a phone copy and picture sheets, prints the checks
R=$(cd "$(dirname "$0")/../.." && pwd); T=$1; L=$2; W=${W:-/tmp/films}; X=-$L; [ $L = en ] && X=; A=repos/sharath-ixvii/aptk751zx/actions; D=$W/${T}_$L; mkdir -p $D
for i in $(seq 230); do s=$(gh api $A/runs/$3 --jq '.status+" "+(.conclusion//"")'); [[ $s == completed* ]] && break; sleep 30; done; echo "$T $L $s"; [[ $s == *success ]] || exit 1
cd $R; git fetch -q origin +howto-preview-$T$X:refs/preview/$T-$L; git archive refs/preview/$T-$L | tar x -C $D; cd $D
ffmpeg -v error -y -i reel.mp4 -c:v libx264 -preset fast -crf 25 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart ${T}_$L.mp4 &
ffmpeg -hide_banner -i reel.mp4 -vf "fps=6,scale=270:-1,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=1.5" -af silencedetect=n=-45dB:d=1.2,volumedetect -f null - 2>&1 | grep -E "black_start|freeze_|silence_|mean_|max_v"
H=$(ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4 | awk '{print $1/2}'); for i in 0 1; do ffmpeg -v error -y -ss $(awk "BEGIN{print $i*$H}") -t $H -i reel.mp4 -vf "fps=20/$H,scale=360:-1,tile=5x4" -frames:v 1 big$i.jpg & done; wait
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv ${T}_$L.mp4
[ $L = en ] || gh api "$A/runs/$3/jobs?per_page=100" -q '.jobs[]|select(.name|test("speak"))|.id' | while read j; do gh api $A/jobs/$j/logs | cut -c30- | grep -E "^(==|take)" | cut -c1-200; done > voice.txt
