# prep.sh TOPIC : test voices for four languages, then the whole film moved without drawing, and the captions
S=${S:-/tmp/claude-0/s/152846076910/scratchpad}; PY=$S/b/bin/python; D=$S/films/$1; mkdir -p $D; cd $D; ln -sfn /home/user/aptk751zx/howto howto; ln -sfn /home/user/aptk751zx/ramayana ramayana
FILM_LANG=en $PY howto/studio.py voice $1 --fake 2>&1 | tail -1 &
for l in hi te kn; do (mkdir -p L_$l; cd L_$l; ln -sfn /home/user/aptk751zx/howto howto; ln -sfn /home/user/aptk751zx/ramayana ramayana; FILM_LANG=$l $PY howto/studio.py voice $1 --fake 2>&1 | tail -1) & done; wait
$PY howto/tools/full.py $1 en hi te kn 2>&1 | grep -vE "^$|Saved|Fra" | tail -8 & for l in hi te kn; do FILM_LANG=$l $PY howto/tools/caps.py $1 2>&1 | tail -1 & done; wait
