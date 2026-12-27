# How the films are made

Two topics a day (12:30 and 19:00 India time), each in English, Hindi, Telugu and Kannada. Order: `calendar.md`.

## Rules from the owner
- Explain like a friendly human teacher: easy, detailed, 2 to 3 real-world examples. Correct physics.
- One continuous build: start from one simple thing, end by showing that thing again. Under 3 minutes.
- Must look professional. No year labels, no category labels, no AI model names in pushed files.
- Teachers: `TEACHER` in `studio.py` (all four chosen by the owner). Hindi uses feeling words like `[curious]`; Telugu and Kannada do not.
- Films that pass the checks go up directly. Never delete uploads without the owner's clear yes. Paid generation is off.

## One topic
1. `story_KEY.py` (lines, yellow words, sounds), `KEY.py` (`Movie`: everything is a function of time, tied to spoken words with `w(line, word)`), `words_KEY.py` (three translations with `word|event` tags in the English order, and `META` for the posts). Copy the shape of `fan`.
2. `python howto/check_words.py KEY`
3. In a work folder `$W/KEY` with links to `howto` and `ramayana`: `studio.py voice KEY --fake`, the same in `L_hi`, `L_te`, `L_kn` with `FILM_LANG`, then `tools/full.py`, `tools/caps.py`, and `tools/look.sh` pictures over the whole film. Needs Python with `bpy`.
4. Push, then start `howto.yml` once per language (inputs `story`, `lang`). About an hour each, they queue.
5. `tools/get.sh KEY LANG RUN`, look at the two picture sheets, the sound level (about -17 dB), black, frozen or silent parts, and `voice.txt` (clear under .75 needs a closer look).
6. `tools/approve.sh KEY LANG`, commit and push `state/films.json`.

## Posting
`daily.yml` starts every hour from cron-job.org and runs `post.py`. It posts the next approved topic of `state/films.json` when a slot is due and writes down what was posted, so nothing goes up twice. A language is posted once its keys exist as GitHub secrets: `YT_REFRESH_TOKEN_HI`, `IG_USER_ID_HI`, `META_PAGE_ID_HI`, `META_PAGE_TOKEN_HI` (also `_TE`, `_KN`). English uses the names without an ending.
