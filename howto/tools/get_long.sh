#!/bin/bash
# get_long.sh KEY RUN : waits for a long film, fetches it to $W/KEY_long and prints the checks
R=$(cd "$(dirname "$0")/../.." && pwd); W=${W:-/tmp/films}; D=$W/$1_long; A=repos/sharath-ixvii/aptk751zx/actions; mkdir -p $D
for i in $(seq 235); do s=$(gh api $A/runs/$2 --jq '.status+" "+(.conclusion//"")'); [[ $s == completed* ]] && break; sleep 30; done; echo "$1 $s"; [[ $s == *success ]] || exit 1
cd $R; git fetch -q origin +long-preview-$1:refs/preview/$1-long; git archive refs/preview/$1-long | tar x -C $D; cd $D; T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 preview.mp4); echo "length $T"
ffmpeg -hide_banner -i preview.mp4 -vf "fps=5,scale=320:-1,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=2" -af silencedetect=n=-45dB:d=1.2,volumedetect -f null - 2>&1 | grep -E "black_start|freeze_|silence_|mean_|max_v" &
for i in 0 1 2 3; do ffmpeg -v error -y -ss $(awk "BEGIN{print $i*$T/4}") -t $(awk "BEGIN{print $T/4}") -i preview.mp4 -vf "fps=80/$T,scale=640:-1,tile=4x5" -frames:v 1 big$i.jpg & done; wait; ls -la
