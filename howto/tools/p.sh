# p.sh SIZE TOPIC...: quick look, one picture per line, all in one sheet show/p.jpg
export W=${S:-/tmp/claude-0/s/152846076910/scratchpad}/films PY=${S:-/tmp/claude-0/s/152846076910/scratchpad}/b/bin/python; cd /home/user/aptk751zx; z=$1; shift; f=""; n=0
for k in "$@"; do bash howto/tools/pics.sh $k $z 1 2>&1 | grep -v "^mv" | tail -3 | cut -c1-200 & done; wait
for k in "$@"; do f="$f -i $W/$k/sheet.jpg"; v="$v[$n]pad=$((z*14)):ih[p$n];"; o="$o[p$n]"; n=$((n+1)); done
[ $n -gt 1 ] && ffmpeg -v error -y $f -filter_complex "$v${o}vstack=$n" $W/../show/p.jpg || cp $W/$k/sheet.jpg $W/../show/p.jpg
