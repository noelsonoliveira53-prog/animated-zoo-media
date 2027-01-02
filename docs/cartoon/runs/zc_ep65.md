# zc_ep65 "How Do Ducks Stay Dry in the Pond?" (fact lesson + 3 Shorts, Farm week: Clover, Milo, Pearl the duck; built by FLOW)

Claimed and built Jan 2 2027, about 12:35 AM - 4 AM ET, by the scheduled lesson build (https://claude.ai/code/session_014CFVfYZYa6Uh7wAgCX6yZZ), claim commit 083397c. Not uploaded: the daily run schedules it.

opening: hook shows Pearl the duck on the rainy farm pond (then Milo under a big leaf on the same bank); the two shots after the intro show Clover the lamb (with Milo) at the barn door in the rain, then Clover wet on the pond bank with Milo under his leaf; same no

## Slots and titles
- `upload_guard.py --next lesson`: zc_ep65, lesson Jan 3 2027 5:30 PM; Shorts Jan 20, 21, 22 2027 at 7:30 PM. "unfinished_first" was empty.
- Shorts: 1 "What Happens When Rain Lands on a Duck?" (WHEN RAIN FALLS / ON A DUCK?; changed from the claim's "Why Does Water Roll Off a Duck?", because part 1 shows only half of that answer), 2 "What Is a Duck Doing With Its Beak?" (WHAT IS IT / DOING?), 3 "What Keeps a Duck Warm in Cold Water?" (WHAT KEEPS A / DUCK WARM?).
- Setup: the container's ready-made clone was used (shallow, whole checkout, 9 GB, 51 GB free), not the light clone of the prompt. 2 CPUs: each Short 10 min, lesson about 40 min, AV1 about 24 min.
- Nearest older episode: za_ep62 (adventure, "Who Is Waddling Down to the Farm Pond?") has two lines about the oil and a shake; the story, the words and the boards here are new.

## FLOW
- One rainy day at the pond. Hook: rain on a duck's back, every drop rolls off. Part 1 (rain): Clover trots out for breakfast, gets soaked, wishes for a coat that stays dry; Pearl paddles out and is not drippy; a drop sits like a marble and rolls away; board: tiny hooks zip the feather shut; one more secret by her tail; the rain stops. Part 2 (a puzzle): the beak by the tail: an itch? board: the oil spot; she spreads it; board: zipped feathers + oil = a raincoat; Clover tries it and gets fluff on her nose; a couple of hours every day; the test: splash, tail up, and dry. Part 3 (cold): a chilly wind, cold water; Pearl naps, cosy; a fluffy feather floats down; down; board: it holds warm air; the rain comes back and Clover runs for the barn this time (callback); Milo's answer; Pearl in the puddle.
- Quiz: `quiz.pick` drew 3 of 5: what a raindrop does on a duck (ROLL OFF, right), what keeps a duck warm (DOWN, left), what Clover got on her nose (FLUFF, right; the fluff appears only at the reveal).
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE before the closing intro; `"beat": True`; only cuts, no iris. No tune shot. Voices: Milo af_heart, Clover af_bella (as in her earlier episodes). Pearl has no voice.

## Facts (read Jan 2, about 12:45 AM ET, by the session's page reader; verbatim quotes in the episode docstring)
Missouri Department of Conservation (live), KQED Deep Look (stored copy), Ducks Unlimited (stored copy), Bird Spot (live), BBC Science Focus (live), Science Learning Hub wool page (stored copy); Campaign for Wool and Discover were read, not named.
- The pages weigh hooks and oil differently (KQED: both together; Bird Spot: the oil mainly keeps feathers healthy): the film says each one "helps to keep the water out".
- Read but not said: air in the feathers helps a duck float (true; cut for length), percentages, gland names. Not said: that lambs have no oil (sheep have lanolin).

## Art (studio/cartoon/art_zc_ep65.py, new only)
Kind "lamb_wet"; Pearl's poses preen and dabble; beads, bigleaf, wetdrops, fluff, downfeather, wind; boards zipboard, oilboard, coatboard, downboard (floatboard is drawn but not used); places pond_rain, barn_rain, bank, pond_dry. No older character, place or prop is drawn differently; no engine change.

## Checks
- Plan check: no fails; 363.9 s (about 334 s without the intros), 834/834 words placed, all 54 cuts on the half-beat, no suspect word, no copied lines. Parts 88.8 / 89.1 / 87.2 s; Shorts 93.6 / 94.5 / 93.7 s. (First plan: 406 s, parts 99-108 s: five shots cut, lines shortened.)
- `listen.py --episode` before the render: no clicks, no silences, C major (fit .95), 95 bpm; E4 over F2/F4 for 0.3-0.6 s at 307, 317 and 327 s: the bed's known colour under the quiz, no tune there. It was run on the script before two shots were split; the music bed did not change. Picture looked at.
- Stills of every shot: 16:9 twice, 9:16 twice, then the changed ones again. Drafts of all four films before any 4K render (two frames per shot looked at, pace_check).
- Lesson render and the final file `cartoon/zc_ep65.mp4` (AV1 + AAC, 86 MB): 4K yes, pace 0 over 8 s (longest 8.0 s), MARK yes, BOOKENDS yes at both ends, listen.py no clicks, no silences, -15.4 LUFS, true peak -1.4 dB, picture looked at; corner sheet looked at (sky, reeds, barn wall, leaf, boards; no character); frames of both files looked at (two per shot, all three quiz reveals).
- Shorts (2160x3840, into cartoon/ as rendered, compared byte for byte): 4K yes, pace 0 over 8 s (longest 6.0 / 8.0 / 8.0 s), MARK yes, corner sheets, frames (two per shot) and listen pictures looked at (Short 3's listen picture on its first render, same sound), -14.9 / -15.0 / -14.9 LUFS, true peak -1.5 / -1.4 / -1.4 dB, no silences.
- Thumbnails looked at (the lesson's also at 168 px wide): PLIP!, ROLLS OFF!, NIBBLE!, FLUFF!
- `upload_guard.py`: OK TO UPLOAD for all four. review.py PASS on all four; contact sheets looked at.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music.
- Frames were looked at two moments per shot, not every frame.
- The owner has not seen Pearl's new poses, the wet Clover or the new boards.
- PLAYBOOK.md was read only in its Cartoon section, and not to the end.
- No Portuguese or Spanish track (waiting for the owner's yes to a voice).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep65) 9:16: art_za_ep62's "pondside" ends at y 1200: every tall view showed a strip of sky under the water. FIXED with "pond_dry" (ground and water carried on below); use it instead of "pondside" for Shorts.
- (zc_ep65) 9:16: two words stacked at .31 and .41 covered Pearl's head in close-ups; the camera goes up (the animal lower), or the second word takes the first one's place. NEW in the episode's S(): `phold={"WORD": seconds}` (9:16 only). FIXED. Measure the hold against the word times: "ZIPPED UP!" and "OIL!" lay on each other for 0.3 s in the first 4K render of Short 3 (rendered again).
- (zc_ep65) a word at the side of a moving 9:16 view was cut at the frame edge at the start of the shot: the last-moment still does not show it; look at a still early in every shot with a travelling camera. FIXED.
- (zc_ep65) pace: 8.2 s in Short drafts 1 and 2 (a duck close-up of 8.5 s): split into two shots. FIXED. Drafts before 4K saved the long renders.
- (zc_ep65) art: preening with art_za_ep62's duck turns the beak up, not to the tail. Use art_zc_ep65.preen.
- (zc_ep65) LEFT: in 16:9 "ALL ROUND!" (2:10) and "OVER HER BACK" (2:33) touch the outline of Pearl's head (not her eye or beak); a small gap in the outline where her bent neck meets her chest; Pearl is half in view for a moment as she swims in from the right in Shorts 1 and 2.
