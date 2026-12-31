# How the films are made

Two topics a day, each in English, Hindi, Telugu and Kannada, all on the GetYr ENT accounts. India time: Telugu 8:30 and 16:30, Kannada 10:30 and 18:30, Hindi 12:30 and 20:30, English 14:30 and 22:30 (`SLOTS` in `post.py`). Order: `calendar.md`.

## Rules from the owner
- Explain like a friendly human teacher: easy, detailed, 2 to 3 real-world examples. Correct physics.
- The first line of every film (owner, 27 December 2026), one line only, in every language: "Come, let's build a gearbox!" The finished thing is shown working for that moment, then it puffs away and the build starts.
- **Every film is a story from real life** (owner, 28 December 2026: "target real world applications story make it a story"). A person (Raju, or his grandmother, a farmer, a nurse ...) has a real problem in a real place; it goes wrong; we ask why; the machine is built part by part to solve exactly that; the same place comes back and now it works; the end names where the viewer meets it today. The person is seen in the pictures, not only heard. A topic from far away (particle collider) is told through what it does for people (treating a tumour). `abs.py` and `vacuum.py` are the patterns; `cast.py` has the people and animals (grandmother in her chair, the cow).
- The name GetYr_ENT stands at the top left of every reel, all the time (owner, 28 December 2026; `brand` in `studio.py`). Reels finished before that got it with the workflow `mark.yml`.
- Two looks: the drawn one (`ink` in `look.py`) and the film look (`real.py`: real materials, soft shadows, lamps, wet road, mist, glow, colour grading; from the owner's reference video of 28 December 2026). A story uses it with `LOOK = "rain"` or `"day"` in `story_KEY.py`. The film look needs more than two hours for each of the 20 render parts (measured 30 December 2026: it hit the time limit), so it is not used until it is made about four times faster.
- One continuous build: start from one simple thing, end by showing that thing again. Under 3 minutes.
- Must look professional. No year labels, no category labels, no AI model names in pushed files.
- Teachers: `TEACHER` in `studio.py` (all four chosen by the owner). Hindi uses feeling words like `[curious]`; Telugu and Kannada do not.
- Films that pass the checks go up directly. Never delete uploads without the owner's clear yes. Paid generation is off.

## One topic
1. `story_KEY.py` (lines, yellow words, sounds), `KEY.py` (`Movie`: everything is a function of time, tied to spoken words with `w(line, word)`), `words_KEY.py` (three translations with `word|event` tags in the English order, and `META` for the posts). Copy the shape of `gearbox`: `kit.py` has the bench, the mechanic, the cycle of shots, puffs, streams of dots, the jeep.
2. `python howto/check_words.py KEY`
3. In a work folder `$W/KEY` with links to `howto` and `ramayana`: `studio.py voice KEY --fake`, the same in `L_hi`, `L_te`, `L_kn` with `FILM_LANG`, then `tools/full.py`, `tools/caps.py`, and `tools/look.sh` pictures over the whole film. Needs Python with `bpy`.
4. Add one line per language (`TOPIC LANG`) at the end of `howto/line.txt` and push. The hourly run starts them one after another. Never start several renders by hand: on 27 December 2026 nine at once filled every machine and a post had to wait. (To begin at once when nothing renders: `python howto/line.py`.) A cancelled or failed render goes on with `again RUN`.
5. Nothing more to do: every hour `auto.py` checks each finished film (length, black, frozen, silent parts, loudness, how clearly each line was understood) and puts the good ones into the posting line. A film that fails is written to `state/rejected.json` with the reason: repair it, take its number out of that file or render again. Because nobody has to look at the finished film, the test pictures of step 3 must cover every scene.
6. By hand, when a closer look is wanted: `tools/get.sh KEY LANG RUN` (two picture sheets, sound level, `voice.txt`), then `tools/approve.sh KEY LANG` and push `state/films.json`.

## A quick film (the normal way since 31 December 2026)
One file per topic, `story_KEY.py`: words in 4 languages, title and tags, sounds, and `scene(m, g)`. No other file is needed. Good patterns: `story_lightning.py` (outdoors), `story_battery.py` (room and cut-open things), `story_ear.py` (waves).
- `topic.py` reads the words (a star makes a word yellow; `word|tag` = the English word it stands for; comma or stop BEFORE the bar; `[curious]`, `[excited]` in Hindi only; only the first time a word is spoken can be a tag). `quick.py` says on top what a scene can do. `props.py` has people, places and ready-made things.
- Test: `bash howto/tools/go.sh KEY` (words, test voices, whole film in 4 languages, pictures in `$W/KEY/sheet.jpg`), at most two at the same time; after a small change `bash howto/tools/p.sh 200 KEY` (one picture per line). Look at every picture: things cut off at the edge, hidden behind the words, people looking away, a thing that is there too early.
- Bench: the visible width is about .45 x distance, so things 2.4 wide need a distance of 6.
- Push and line up: `bash howto/tools/add.sh KEY KEY` (adds the four languages above the long film).
- `line.py` gives a failed film one more try by itself; `new RUN KEY LANG` in `line.txt` makes one again after a repair.
- Goal: about 90 days (180 topics) in stock. Topics come from `calendar.md`; one is made when `story_KEY.py` exists.

## Posting
`daily.yml` starts every hour from cron-job.org and runs `post.py`. Each language has its own two times a day; the next approved film of that language goes up, and `state/films.json` records what was posted, so nothing goes up twice. A film that was only partly posted is tried again, four times at most. If a language ever gets its own channel, add the same keys with `_HI`, `_TE` or `_KN` as GitHub secrets.

## Long films (16:9, English first)
`long_KEY.py` lists chapters: a short film with extra lines, a zoom and extra camera places, or a film of its own (`wheels`, `road`). `long.py` does everything (voice, check, look, frames, join), `long.yml` renders it. The result goes to the branch `long-preview-KEY` (`preview.mp4`, and the full film in parts: `cat film.mp4.* > film.mp4`).
What a long film must have (owner, 27 December 2026): a real story with a person in it (Raju; his lines in `raju`, own voice, blue captions), a problem and a question to the viewer before every chapter with a short silence to think (`THINK`), and the name GetYr_ent in the corner all the time (`NAME` in `long.py`). `road.py` holds the story scenes.
Shorts have priority over long films (owner, 27 December 2026): a long film only renders when no short is waiting (`howto/line.txt`, a line with the word `long`).
Owner's rule: a long film stays private on YouTube until the owner has watched it.
