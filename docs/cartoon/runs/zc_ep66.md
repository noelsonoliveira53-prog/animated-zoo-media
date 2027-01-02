# zc_ep66 "How Do Parrots Learn to Talk?" (fact lesson + 3 Shorts, Jungle week: Mango, Milo and a young green parrot; built by FLOW)

Claimed and built Jan 2 2027, about 1:50 AM - 4:55 AM ET, by the scheduled 1:47 AM lesson build (https://claude.ai/code/session_014CFVfXkaZgeBhEPqnyobxe), claim commit d7c968d. Not uploaded: the daily run schedules it.

opening: hook shows a green parrot, fruit tree; the two shots after the intro show Mango the monkey, the same fruit tree; same: no (the place is the same, the animal is not; the parrot answers from the leaves in the third shot)

## Slots and titles
- `upload_guard.py --next lesson` had no title left ("write five new themes first"): six new lesson themes were written into docs/cartoon/build_plan.py (flamingos, parrots, desert tortoise, reindeer, sea otters, beaver teeth); five are free for the next builds. Their facts are ideas, not read yet.
- "unfinished_first" listed zc_ep65 (ducks): another session had pushed "4K renders started" for it about 25 minutes before, so it was left to that session.
- Lesson Jan 4 2027 9:30 AM; Shorts Jan 23, 24, 25 2027 at 7:30 AM: 1 "Can a Parrot Say Hello?", 2 "How Does a Parrot Hold a Nut?", 3 "Do Baby Parrots Have Names?".
- Setup: the container held a full checkout (not sparse) with 51 GB free; it was used as it was, not cloned again. setup.sh run, hyperframes 0.8.231 installed.

## FLOW
- Hook: the parrot, beak open, says hello. Part 1 (a name nobody tells): Mango calls hello, the leaves answer, a leaf "blinks"; she asks his name, he copies the question; listen, then copy (board); voice box and tongue (board); bananas in my tummy; the flock calls and he goes. Part 2 (too high, then too noisy): he climbs with beak and feet; the nut tree; the foot (board); a nut in one foot, crack; the noisy flock; Mango squawks, everybody stares; she decides to listen first. Part 3: the nest hole, Mama sings one call to one chick, the chick tries it (board); then she sings his: Kiki-roo; at sunset Mango calls it and just one parrot turns round; the answer; people are a house parrot's flock (board); he says hello again.
- Quiz (quiz.pick, 3 of 5): TONGUE (right sign on the right), LISTEN (left), FOOT (right).
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`. No tune shot.
- Voices: Milo af_heart, Mango af_bella (as in zc_ep62); new: the parrot, Mama and the chick are af_sky, pitched (5 / 1 / 7 semitones). "Kiki-roo" and "Tikki-tee" are made-up calls, spoken.

## Facts (read at the source Jan 2 2027 by the session's page reader; verbatim quotes in the episode docstring)
Audubon, NPR, Cornell Lab Bird Academy, Cornell Chronicle, San Diego Zoo Wildlife Alliance, Smithsonian Magazine, Indiana University (two pages), Racine Zoo, Discover Wildlife, Los Angeles Zoo, ABQ BioPark.
- The beak as "an extra foot" comes from a lovebird study (Discover Wildlife) and the Racine Zoo's Amazon page; the chicks' own calls from green-rumped parrotlets (said as "little green parrots").
- The story's own: a wild parrot that copies a monkey. Milo says at the end that wild parrots copy other parrots.

## Art (studio/cartoon/art_zc_ep66.py, new only)
Kinds kiki, kiki_nut, kiki_up, kiki_fly, parrot, parrot_fly, chick; places climbtree, nuttree, nesthole; props bush, rim, nut; five boards (copy, voice, foot, name, home). No older drawing changed, no engine change.

## Checks
- Plan check passes: 368.3 s (about 338 s of its own), 830/830 words placed, every cut on the half-beat, no suspect word, no copied lines. Parts 84.3 / 89.4 / 90.1 s (part 3 is 0.1 s over the 83-90 aim); Shorts 88.4 / 94.5 / 94.0 s.
- Stills: every shot in 16:9 and in 9:16, then again after the fixes (taken from the film's own page in a browser, two to three moments per shot).
- Drafts of all four (1080p) + pace_check before any 4K render: one 8.8 s stretch (Milo's answer), cut in two.
- Lesson render and final AV1 file (368.3 s, 88 MB): 4K, pace 0 over 8 s (longest 7.2 s), MARK yes, corner sheet looked at (sky, leaves, fruit and nuts only), BOOKENDS yes; frames looked at (three moments of every shot of the render, one of every shot of the AV1 file), every quiz reveal ticks the right sign.
- Shorts (in cartoon/ as rendered, compared byte for byte): 4K, pace 0 over 8 s (7.0 / 5.8 / 7.5 s), MARK yes, corner sheets and three moments of every shot looked at.
- listen.py --episode before the render (picture looked at) and again on the final script (numbers read): no clicks, no silences, C major .97; the only CLASH lines are the lesson bed's known E over F. Files: no clicks, no silences, about -15 LUFS, true peak -1.4 dB, pictures looked at.
- Thumbnails looked at (the lesson's also at 168x94): HELLO!, COPYCAT!, CRACK!, PEEP! PEEP!
- review.py PASS and upload_guard.py OK TO UPLOAD for all four (its 24-hour count reads 0 in this shallow clone: the daily run counts again).

## Not checked
- Nobody has heard the voices or the music: listen.py measures, it does not hear. The parrot's voices are new.
- The owner has not seen the new drawings. Frames were looked at a few moments per shot, not every frame.
- PLAYBOOK.md: the "Cartoon pipeline" section was read, not every later note. docs/cartoon's bible pages were not opened.

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep66) pace: an 8.8 s Milo close-up again, caught on the draft: split into two shots. FIXED.
- (zc_ep66) words on Mango's ears in her close-ups at x .74-.76: .82-.83 is clear of them. FIXED.
- (zc_ep66) 9:16: a word at y .7 touches a two-line caption; .66 or under the title is clear. Most FIXED; LEFT: A SEED! and ME TOO! in Short 2 still touch it.
- (zc_ep66) chicks that "hop" in a nest hole show their egg-shaped bottoms: a 26 px bob instead. FIXED.
- (zc_ep66) docs/cartoon/build_plan.py: theme lists ended without a comma, so adding a title broke `--next`; FIXED. OPEN: running the file stops at its own thumbnail check ("Are All Zebra Stripes the Same?" repeats "same"), so plan.html was not rebuilt.
- (zc_ep66) LEFT: the iris disc in the last frames before three cuts (engine); a parrot is cut at the frame edge for a moment while the 9:16 view pans along the flock (Short 2, 0:22-0:29); the level dip where the intro joins.
- (zc_ep66) process: one build of the film's page, then stills straight from it in a browser, takes seconds per look instead of about 4 minutes with stills.sh.
