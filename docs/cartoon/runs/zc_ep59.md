# zc_ep59 "How Does a Seal Breathe Under the Ice?" (fact lesson + 3 Shorts, Arctic week: Poppy, Selma the ringed seal, her pup Pebble, Milo; built by FLOW)

Claimed and built Dec 21 2026, 1:30-4:30 PM ET, by the scheduled 1:17 PM lesson build (https://claude.ai/code/session_014CFVfUskaDJ8bomzgZwiBe), claim commit ec664c0. Not uploaded: the 6:31 AM daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` gave zc_ep59, lesson Dec 24 2026 5:30 PM; Shorts Jan 14, 15, 16 2027 at 7:30 PM. "unfinished_first" was empty. `--audit` at the start: 375 live, 0 failures.
- Shorts: 1 "Who Made This Hole in the Ice?" (band WHO MADE THIS / ICE HOLE?), 2 "How Long Can a Seal Stay Under Water?" (HOW LONG CAN A / SEAL DIVE?), 3 "Where Does a Baby Seal Stay Warm?" (WHO IS IN THE / SNOW HEAP?).
- Setup: the container held a full checkout (24 GB .git); turned light in place, not cloned again. 2 CPUs: lesson render 49 min, each Short 11-13 min, AV1 28 min.

## FLOW
- One spring day at a hole in the ice. Hook: the seal's face in its hole from frame one, "Pop!". Part 1: the hole blows bubbles at Poppy ("does the ice have the hiccups?"), Selma pops up to breathe, her claws, the ice as thick as a grown-up is tall (board), the hole from the side, down she goes. Part 2: air out, nose shut (board), Poppy guards the door while Selma has lunch, about 3 minutes / up to 45 (board), Selma pops up behind Poppy, then far away: lots of doors; she rests on the ice and peeks at a heap of snow. Part 3: the snow sneezes; the snow cave over another hole; in through the floor; Pebble's woolly coat (board); wind outside, snug inside; Poppy was born in a snow den too; Pebble's first swim; tiny bubbles in Poppy's hole, two heads pop up; "the ice never had the hiccups" (callback).
- Quiz: `quiz.pick("zc_ep59", BANK)` drew 2 of 5: the color of Pebble's coat (WHITE, left), what Selma scratches with (CLAWS, right). The answer stays hidden in the picture until the reveal.
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`.
- Voices: Milo af_heart; Poppy as in zc_ep54 (af_jessica); Selma bf_emma, speed .84, pitch 1, formant 1.05, gain .8 (new setting). Pebble has no voice (the narrator says "achoo").

## Facts (read at the source today, about 1:45-2:00 PM ET, by the session's page reader; verbatim quotes in the episode docstring; some pages were stored copies)
National Geographic (ringed seal); Alaska Department of Fish and Game (Ringed Seal PDF, 2008); Oceana; Animal Diversity Web; Natural Habitat Adventures; Smithsonian Ocean; Discover Wildlife; Woods Hole Oceanographic Institution; Polar Bears International (Top Mom and Cub Facts). NOAA's ringed seal page came partly as a summary: not used.
Not used: that the bubbles check for bears, hunting of seals, dive depth (pages disagree), when the white coat is shed (they disagree), how many holes, that the snow hides the cave.
Not from a source, plain arithmetic: "eight of our stories" = 45 minutes / about 5.5 minutes.

## New art (art_zc_ep59.py; nothing existing redrawn, no engine change)
Rigs seal_pop, seal_claws, pup_pop (from the front, in a hole), seal_swim, pup_swim, pup. Places underice and icehome (cut open from the side). Props hole, bubs, drift, snacks, swirls; boards holeboard, diveboard, clockboard, coatboard. The owner has not seen the new drawings.

## Checks
- Plan check: passes; 351.4 s with the intros (own content about 321 s), 864/864 words placed, 59/59 cuts on the half-beat, no suspect word, 0 lines copied. Part 3 was 97 s in the first draft, shortened to about 89 s. Shorts 91.8 / 92.8 / 94.5 s.
- `listen.py --episode` before the render: no clicks, no silences, C major (fit .95), 95 bpm; one CLASH moment at 28.63 s (E4 + F4, as the lesson bed comes back after the intro's tune), none inside a tune; picture looked at.
- Stills: 16:9 every shot at the end (three rounds) and the middle; 9:16 every shot at the end (two rounds) and the middle. Fixed before the render: words on Milo and on Selma's face; Milo cut at the frame top; Poppy under the 9:16 title band; Poppy, Selma and holes cut at 9:16 edges in 9 shots; captions on the holes; the top of the sunk seal's head showing in the hole; a step in the hole's rim (seen at full size on the thumbnail).
- Lesson render: 4K yes, pace 0 stretches over 8 s (longest 7.0 s), MARK yes, corner sheet looked at (nothing that matters under the mark; the plain blue tile at 3:00 is the iris transition), BOOKENDS yes at both ends, 120 frames looked at (middle and end of every shot, both quiz reveals with the check on the right sign), listen.py: no clicks, no silences, -15.4 LUFS, true peak -1.4 dB, picture looked at.
- Final file `cartoon/zc_ep59.mp4` (AV1 + AAC, 351.4 s, 81 MB): the same checks again, 120 decoded frames looked at.
- Shorts (2160x3840, into cartoon/ as rendered, compared byte for byte): 4K yes, pace 0 over 8 s (longest 6.8 / 6.0 / 5.8 s), MARK yes, corner sheets looked at, frames at the middle and end of every shot (30 / 30 / 32) looked at, listen.py: no clicks, no silences, -15.2 / -15.0 / -15.1 LUFS, true peak -1.4 dB, pictures looked at. Short 2: one BETWEEN NOTES reading at 28.2 s while a voice speaks; not in the music check above.
- review.py PASS on all four, contact sheets looked at. `upload_guard.py`: OK TO UPLOAD for all four.
- Thumbnails looked at: PEEKABOO! (also at 168x94), SCRATCH!, 45 MINUTES?!, ACHOO!.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music; Selma's voice is a new setting.
- Frames were looked at two moments per shot, not every frame. PLAYBOOK.md's Cartoon notes and all of docs/IMPROVE.md were not read end to end (the newest IMPROVE entries, CLAUDE.md, docs/CARTOON_RUN.md and the notes of zc_ep58 and za_ep70 were).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep59) LEFT: Short 1, about 1:28: the word DOWN! touches Selma's tail for a moment as she swims away.
- (zc_ep59) LEFT: the numbers 1 and 3 sit close to the 9:16 edges in Short 2's three-holes shot; IN HER BLOOD is small in 16:9.
- (zc_ep59) LEFT, engine (already OPEN): the iris disc shows at iris cuts; the level dip at each intro join.
- (zc_ep59) A stroke that starts at the side of an ellipse leaves a step at full size (small stills hide it): draw a rim as one filled shape. FIXED.
- (zc_ep59) Picture boards: camera centre y 605 at width 1600 with the 1300 x 760 board at scale .95, y 570 keeps the captions clear of the board. FIXED here, usable by every board shot.
- process: frames of the AV1 file decode slowly (about 7 min for 120): run that check in tmux, not in a call with other steps.
