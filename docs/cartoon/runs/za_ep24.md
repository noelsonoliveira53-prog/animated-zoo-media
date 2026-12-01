# za_ep24 "Can Tula Show Milo the Rainbow Reef?" (cartoon adventure, Ocean week: Tula the sea turtle)

Slot: Dec 3 2026, 5:30 AM ET. Claimed Dec 1 by the scheduled 8:43 AM adventure build
(https://claude.ai/code/session_014CFVfZD5nkZNd3euTEkvvL; claim commit 11e9ff8, about 8:46 AM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing non-sparse checkout of main (detached HEAD, clean, 20 GB free); main was checked out from origin and it was
  not re-cloned light. hyperframes@0.8.231, setup.sh (voice model, pyworld, pedalboard, tinysoundfont) installed.
- `upload_guard.py --next adventure` printed za_ep24, Dec 3 5:30 AM, theme "Tula and the Rainbow Reef" (Ocean week); unfinished_first empty.
- Title made a question for the viral packaging: "Can Tula Show Milo the Rainbow Reef?" (36 characters).
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).
- Side effect cleaned up: a test `toon.py za_ep15 --plan` (to look at the ocean places) rewrote out/za_ep15/za_ep15_timing.json; restored from git
  before committing. It also showed za_ep15's plan check exits 1 today (an old episode under newer rules; not looked into, not changed).

## Facts (read at the source today, about 9:00 AM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- NOAA Ocean Service, "Is coral a plant or an animal?": "made up of hundreds to thousands of tiny coral creatures called polyps"; "Corals are animals".
- NOAA Ocean Exploration, "Are corals animals or plants?": "Corals are animals."; "made up of hundreds or thousands of individual animals called polyps".
- NOAA Fisheries, "Shallow Coral Reef Habitat" (first 39,908 of 56,830 characters verbatim): "built by tiny sea animals"; "an excellent home for
  thousands of marine creatures".
- National Geographic Kids, "Clown anemonefish": "it lives among the tentacles"; "gains protection from predators"; "bright orange with three white stripes".
- Georgia Aquarium, "Clown Anemonefish": "lives among the tentacles"; "provides the clownfish with protection from predators".
- Did not load: NOAA Florida Keys sanctuary "Corals are animals" (page not found) - not used.
- Said as facts: coral is made of tiny animals called polyps; a clownfish lives in a sea anemone, among its wavy tentacles, and stays safe there; a coral
  reef is a home for thousands of sea animals.
- NOT said: that fish hide from a splashing swimmer or that stirred sand clouds the water (story, shown not taught), what sea turtles eat, that
  anemones sting, any species for the other reef fish, "fish, crabs, sea stars" (the NOAA Fisheries list was in the part not read verbatim).

## What was built
- Episode `studio/cartoon/episodes/za_ep24.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a colourful day at the reef! See you on the next adventure, friends!" has no "Bye-bye").
  Voices as za_ep15 (Milo af_heart, Tula bf_emma).
- Art `studio/cartoon/art_za_ep24.py`: places sandy_sea (greener shallow water over sand), sandbar (a sand bank almost to the top of the water),
  rainbowreef and rainbowreef_eve (corals in six colours, a sea anemone, Milo's rock on the right); props murk (stirred-up sand), reeffish (six story
  fish, each its own part to hide and come out), anemone (with a clownfish that peeks and tucks in), polypboard, homeboard, ripple_slow, splash.
  Reused: shore (za_ep13), meadow and reef (za_ep12), sea_front (za_ep15), think_bulb (za_ep13), Tula's parts (za_ep12). Milo is only in the air
  (flying just above the waves or on a rock top), never under the water.
- Story: hook (the rainbow reef, "Can Tula show Milo the rainbow reef?"), goal (Milo has never seen a coral reef; Tula will show him), obstacle 1 (Tula
  swims fast, the sand clouds the water, they wait until it settles), obstacle 2 (a sandbar too shallow to swim over; Milo sees from the air that
  the water is deep at the end, Tula swims round through the seagrass), obstacle 3 (Tula zooms in splashing, every fish hides, the clownfish into its
  anemone), low moment ("maybe you can't see them today", a little sad, Milo stays), solution (Tula's own idea: fast is too splashy, so slowly and
  quietly; the fish peek out one by one), count the six fish, rhyme said by Tula, tune on instruments, evening, thank-yous both ways, recap questions,
  closing rhyme and tune, goodbye, like-and-subscribe. Copy-me: paddle with your arms; finger on your lips and whisper. 12 questions with answer signs.
  Nobody is hurt, lost, crying or trapped.
- Thumbnail `brand/zoo/thumb_za_ep24.jpg` ("SO COLOURFUL!", none of the title's words; thumb.py checked): Tula over the rainbow reef with the six fish.
  Looked at full size and at 168x94 (`studio/cartoon/out/za_ep24/look/thumb_small_x4.png`). First two versions fixed: the word on Tula's shell and a
  fish cut at the right edge, then a fish over Tula's back flipper. Kept: the red fish touches the tip of her front flipper.

## Checks before the render
- Plan check: exit 0, 348.5 s (main intro at 6.6 s and 332.8 s, 30.0 s together: own content 318.5 s), 56 shots, 7 places + intro + 2 boards, 12
  questions (longest 56 s without one), every story beat, words 668/668, sync 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails [].
- `listen.py --episode za_ep24`: C major (fit 0.97), no clicks, no silences, tempo 95.2 vs 96. CLASH lines only the bed's E4 + F2 (77.4, 127.4, 247.4,
  297.4 s, the known 3D-lessons bed case); none inside the tune shots (257.5-267.5 s, 312.5-317.5 s). Picture looked at
  (`studio/listen/out/za_ep24_music_stem_listen.png`).
- Stills: one near the end of every shot (rounds 1 and 2, `out/za_ep24/look/g1_*`, `g2_*`), changed shots again (`g3_*`, `r4_*`, `r5_*`, `r6_*`),
  and a mid-shot round of every shot with question shots taken during the thinking time, both signs up (`m1_*`).

## Defects found in the stills and fixed (each seen fixed in a later still)
- The sea_front water sheet over the reef made the coral grey and dull: taken off every reef shot (kept on the open-water places).
- Hook: both words on Tula: Tula lower-left, words to the right.
- Setting off: Tula swam into the rock (drawn on top of it): she swims left; then Milo flew out past the top-left corner and ended under the
  watermark: he flies out to the right.
- Milo cut by the top edge when flying (sandy spot, sandbar, the sand settling): flies lower (feet at y 250).
- "All cloudy": the cloudy water was out of Milo's picture: wider, lower camera.
- Sandbar: Milo behind "A SANDBAR!" (end and mid-shot): word to the left, Milo flies in from the right. "Swim round": Tula's head at the left edge: hidden.
- Rainbow reef: "RED" cut by the left edge: colour words moved in. Tula touching the red fish in the reef wides, the count and the fast/slow question:
  fish moved right, Tula left, Tula hidden in the count.
- Clownfish fact: anemone too big, words on the tentacles: smaller anemone, words beside it. Anemone questions: the tentacle tips reached the sign row:
  anemone lower.
- Song shot: "RAINBOW REEF!" beside Tula's head: moved; Tula no longer swims into the fish.
- Closing rhyme, closing tune, goodbye: Milo cut at the top and right edge on a 1700-wide camera: full-width cameras, words in the middle.

## Render and finished file
- Render 1 (tmux, about 40 min): `--check4k` 3840x2160, MARK yes, BOOKENDS yes; `pace_check.py --max 8` FAILED: 8.5 s without a visual change at
  292.5-301.0 s (the recap question "anemone or rock": only the sway). Frames of render 1 looked at (`look/fs_*`, 108 frames: middle and end of every
  shot, every question 1.1 s before its cut): no other defect.
- Fix: in both anemone questions the clownfish tucks in and out twice and the camera pushes in further (1300 -> 1040); anemone lower (see above).
- Render 2 (tmux, about 44 min): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 6.8 s). Its "same shot" line reads
  longest 21.5 s: it found 37 of the 55 cuts (cuts between the blue underwater places look alike to it); not changed. `watermark.py check`: MARK yes;
  corner sheet (`look/corner_tl.jpg`, every 5 s) looked at: under the mark only sky, water, sun, board paper and signs/words passing below it; one tile
  (about 267.5 s) is the engine's iris wipe passing over the corner for a fraction of a second. `bookends.py check`: intro at both ends.
- Frames of render 2 (`look/fz_*`, 124 frames): middle and end of every shot, every question 1.1 s before its cut (the check mark on the right answer
  each time: ANIMALS, CLOUDY, NO, ANEMONE, SAD, SLOW, LOTS, ANIMALS, ANEMONE), the rhyme, both tune shots, the like-and-subscribe goodbye and both intros.
  Seen and kept: the known iris-wipe dot (a small blue dot in the last 0.3 s before an iris cut, engine behaviour) at 90.0 s.
- `listen.py` on the render: -15.4 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (even level). With the
  speaking voice in the file it judges level and silences only. listen.py measures, it does not hear.
- AV1 `cartoon/za_ep24.mp4` (about 20 min): AV1 + AAC, 3840x2160, 348.5 s, 79 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the AV1 file:
  -15.4 LUFS, true peak -1.4 dB, no clicks, no silences (level and silences only, a voice is speaking; it measures, it does not hear).
- `review.py cartoon/za_ep24.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep24.png`).
- `toon.py za_ep24 --plan` once more right before "to_upload": exit 0, fails []. Hashtag line written by `hashtags.py` (#TheAnimatedZoo #SeaTurtle
  #CoralReef #Clownfish #KidsCartoon #KidsLearning). Title and description: no '<' '>', no "AI", no "subscribe", fact-check line present.
  `upload_guard.py cartoon/za_ep24.mp4`: OK TO UPLOAD (10 of 20 uploads in the last 24 hours by the commit log).

## Not checked / kept
- How anything sounds: Milo's and Tula's voices in these lines, the two tunes, how "anemone", "polyps", "colourful" and "Hmm" are said (the plan's
  aligner flagged no suspect word). listen.py measures, it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (the render's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The four new places, the reef fish, the anemone and the two boards are a first look for the owner.
- Kept, small: the iris-wipe dot before iris cuts (engine); the iris wipe crossing the watermark corner for a fraction of a second (engine); decorative
  fish passing under "A BIG HOME!" and "THOUSANDS!" on the reef board; the red fish touches Tula's flipper tip in the thumbnail; Tula and the red fish
  overlap for a moment as she zooms in (the action that makes them hide).
- Spelling "colourful" (British, as the theme in docs/cartoon/build_plan.py wrote it) in the thumbnail, captions and description; earlier titles and
  descriptions use "colorful" in the channel boilerplate. Not changed.
- `upload_guard.py --audit` was not run (the daily run runs it). No Short (an adventure has none). No dub tracks (the owner's voice gate).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 3 5:30 AM and puts it into its playlists).
