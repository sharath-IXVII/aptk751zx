# go.sh TOPIC... : check words, fake voices, whole film, pictures; one after another
export W=${S:-/tmp/claude-0/s/152846076910/scratchpad}/films PY=${S:-/tmp/claude-0/s/152846076910/scratchpad}/b/bin/python; cd /home/user/aptk751zx
for k in "$@"; do echo "== $k"; python3 howto/check_words.py $k | tail -12; bash howto/tools/prep.sh $k 2>&1 | grep -v "^voice" | grep -vE "margin \(np.int64\(1[0-9][0-9]\)" | tail -9 | cut -c1-200; bash howto/tools/pics.sh $k 2>&1 | grep -v "^mv" | tail -4 | cut -c1-200; done
