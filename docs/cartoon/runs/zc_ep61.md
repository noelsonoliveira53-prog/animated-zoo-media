# zc_ep61 "Why Can't an Ostrich Fly?" (fact lesson + 3 Shorts, Savanna week: Tumble, Milo and a mama ostrich; built by FLOW)

Claimed and built Dec 22 2026, about 1:50-4:30 PM ET, by the scheduled 1:17 PM lesson build (https://claude.ai/code/session_014CFVfWaeEoFhE3biDAL1tr), claim commit 84284b6. Not uploaded: the daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` first printed `title: null` ("every THEMES title of this kind has a plan entry"): five new lesson titles were written into docs/cartoon/build_plan.py (one each in savanna, jungle, arctic, ocean, farm: ostrich, orangutan leaf umbrellas, walrus tusks, seahorse dad, duck staying dry; every fact marked V, to be read on the build day). It then gave zc_ep61, lesson Dec 25 2026 5:30 PM; Shorts Jan 17, 18, 19 2027 at 11:30 AM. "unfinished_first" was empty.
- Shorts: 1 "Why Can't the Biggest Bird Fly?" (BIGGEST BIRD / CAN'T FLY?), 2 "How Fast Can an Ostrich Run?" (HOW FAST CAN / SHE RUN?), 3 "What Are an Ostrich's Wings For?" (WHAT ARE HER / WINGS FOR?).
- Setup: the container already held a full (not sparse) checkout; used as it was (11 GB free). setup.sh run (its optional bpy step was cut off by a 10-minute limit; the voice model, Python packages and fonts were in place), hyperframes 0.8.231. 2 CPUs: lesson render about 38 min, each Short about 15 min, AV1 about 22 min.

## FLOW
- One morning on the savanna. Hook: the ostrich flaps and hops, feet on the ground, Milo flying above. Part 1 (water hole, a problem of flying): a tall bird walks up; Milo: race to the acacia, "I'll fly, and you can fly with me!" (goal); she flaps, hops, comes down; boards: biggest and heaviest bird, too heavy to fly; small wings for her big body; soft loose feathers that do not hook together; Tumble: so how will she get there? She lifts one long leg. Part 2 (golden grass, a problem of speed): go! she runs past Milo; board: no other bird runs as fast on land; giant steps, footprints; two-toed prints; board: the only bird with two toes; Milo and Tumble follow the prints; a prickly bush is in her way. Part 3 (the bush and the acacia, a problem of turning): wings out, one up one down, she swoops round; board: wings help her balance and turn; Tumble tries it with his ears; she is first at the tree; Milo: you're a running bird; recap; callback: Milo rides on her back to the water hole.
- Quiz: `quiz.pick("zc_ep61", BANK)` drew 3 of 5: wings help her TURN (right sign on the right), TWO toes (left), she RAN (left).
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`. No tune shot. Voices: Milo af_heart, Tumble as in zc_ep58. The ostrich has no voice (as in za_ep57).

## Facts (read at the source today, about 1:55 PM ET, by the session's page reader; verbatim quotes in the episode docstring)
San Diego Zoo Wildlife Alliance (Ostrich, stored copy Dec 22); Smithsonian's National Zoo (How Fast Is an Ostrich?, stored copy Dec 22); Ranger Rick (The Body of a Ratite, stored copy, date unknown); Columbus Zoo (Common ostrich, live); PBS Nature (Ostrich fact sheet, stored copy Dec 21); National Geographic Kids (Ostrich, stored copy Dec 11). Toronto Zoo's page had no text (not used); San Diego Zoo kids page redirected (not followed).
- Speeds in numbers and stride lengths were read but not said (the pages disagree on the figures). The footprints, the bush, Tumble's ears and Milo's ride are story only.

## New art (art_zc_ep61.py; nothing existing redrawn, no engine change)
Props prints (two-toed footprints), boards bigboard, wingboard (with a neat hooked feather vs a loose plume), toeboard (foot close up + print), steerboard, ost_thumb. The ostrich is art_zc_ep14's ostrich_mom rig; wing moves rotate its -wing part. The owner has not seen the new drawings.

## Checks
- Plan check passes: 355.8 s, 826/826 words placed, 54/54 cuts on the half-beat, no suspect word, 0 lines copied from the 8 episodes before. Parts 84.1 / 83.4 / 84.1 s; Shorts 89.1 / 87.5 / 90.5 s. (First plan: 288 s of own content and "Whee!" suspect words; five shots added, the Whee lines rewritten.)
- `listen.py --episode` before the render: no clicks, no silences, C major (fit .96), 95.1 bpm; one CLASH E4 + F2 0.59 s at 317.4 s (in the quiz, the lesson bed's own E over F, as logged; no tune shot besides the intros). Picture looked at.
- Stills: 16:9 every shot three rounds plus targeted re-looks; 9:16 every shot of the three Shorts two rounds plus targeted re-looks. Fixed before the render: Tumble cut by the frame in every close shot (camera too tight); footprints invisible (squashed flat), then unreadable (turned sideways): drawn upright and less squashed; the foot drawing looked like a pole and a cone: redrawn; runboard ostrich cut at the top; Milo off frame in the hook; Milo floating above the ostrich instead of on her back; TOO HEAVY on the ring and then on Milo; SMALL WINGS on the neck; LITTLE WINGS on Milo's face; THANK YOU touching Milo; 9:16: boards cut at the sides (portrait scale .8), Tumble and the ostrich cut at the edges in wide shots, ? over the ostrich's head, BUMP on the caption, words on Tumble's face, ostrich off frame at the end of runs.
- Lesson (render): 4K yes, pace 0 stretches over 8 s (longest 8.0 s), MARK yes, corner sheet looked at, BOOKENDS yes at both ends, 110 frames looked at (middle and end of every shot, the three quiz reveals with the check on the right sign), listen.py: no clicks, no silences, -15.4 LUFS, true peak -1.3 dB, picture looked at.
- Final file `cartoon/zc_ep61.mp4` (AV1 + AAC, 357.1 s, 82 MB): 4K yes, pace 0 over 8 s, MARK yes, BOOKENDS yes, listen.py the same, 110 decoded frames looked at.
- Shorts (2160x3840, into cartoon/ as rendered, compared byte for byte): 4K yes, pace 0 over 8 s (longest 7.2 s in Short 1), MARK yes, corner sheets looked at, 26 frames each (middle and end of every shot) looked at, listen.py: no clicks, no silences, -14.9 / -15.1 / -15.0 LUFS, true peak about -1.4 dB; Short 3's picture looked at (Shorts 1 and 2: numbers only).
- review.py PASS on all four, contact sheets looked at. `upload_guard.py`: OK TO UPLOAD for all four.
- Thumbnails looked at: FLAP, FLAP! (also at 168x94), TOO HEAVY!, ZOOM!, SWOOSH!. The lesson's and Shorts 2 and 3's were redrawn once (ostrich head cut; boards cut at 9:16; a word on the beak).
- Hashtags: #TheAnimatedZoo #Ostrich #SavannaAnimals #AnimalFacts #KidsLearning (+ #Shorts).

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music.
- Frames were looked at two moments per shot, not every frame. PLAYBOOK.md's Cartoon notes and docs/IMPROVE.md were not read end to end in this run (CLAUDE.md, docs/CARTOON_RUN.md, quiz.py, the zc_ep60 run note and the channel skill were).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep61) LEFT, engine (already OPEN): the iris disc shows as a blue circle with a yellow middle on the last frames before an iris cut (a dot on Tumble's ear / the bush in the lesson, a full disc at about 3.5 s of Short 2).
- (zc_ep61) LEFT: some wide running shots end with the runner leaving the frame, and in 9:16 Tumble is cut at the side while he walks in; the ostrich's legs in the boards stand still (no running pose).
- (zc_ep61) process: the S helper's word positions and the 9:16 board scale: a board prop at portrait scale 1.0 is wider than a 9:16 view of 1900; use p=(x, y, s * .8).
- (zc_ep61) process: upload_guard --next gave no title until new lesson titles were written; five were added (four left for the next builds: orangutan, walrus, seahorse, duck).
