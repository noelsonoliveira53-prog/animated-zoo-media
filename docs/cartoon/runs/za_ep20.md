# za_ep20 "Can Clover Jump Over the Big Puddle?" (cartoon adventure, Farm week 3: the third Clover story)

Theme title "Clover's Big Jump Over the Puddle". Slot: Dec 1 2026, 5:30 AM ET. Claimed Nov 29 by the scheduled 8:43 AM adventure build
(https://claude.ai/code/session_014CFVfXXtKtavqj3Bqf7jki; claim commit 921cc32b, about 8:50 AM ET by the session's clock). Status: **to_upload**
(not uploaded; the 6:31 AM daily run schedules it and puts it into its playlists).
File: `cartoon/za_ep20.mp4`, AV1 4K 3840x2160, 348.5 s (318.1 s own content + the main intro at the beginning and at the end, 30.4 s), 83 MB.
Thumbnail: `brand/zoo/thumb_za_ep20.jpg` ("HOP, HOP!", none of the title's words; Clover in mid-jump over the big shiny puddle, the clover patch at
the corner, the same field as the hook).

## Setup and claim
- The session had an old, detached, non-sparse checkout; it was deleted and the light clone of the prompt was run exactly (filter blob:limit=2m,
  sparse checkout, `cartoon/zintro.mp4` added). 23-28 GB free, 2 CPUs. setup.sh and hyperframes@0.8.231 installed.
- `upload_guard.py --next adventure`: za_ep20, Dec 1 5:30 AM, "Clover's Big Jump Over the Puddle", unfinished_first empty. The title was made a question
  for the viral packaging ("Can Clover Jump Over the Big Puddle?", 36 characters); the THEMES title is kept as theme_title.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 9:05 AM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- Animals Australia "The secret lives of sheep" ("Lambs love leaping, head-butting and running around with friends."); Sheep 101 "Clover and grass"
  ("Mostly sheep eat grass, legumes, forbs, and other pasture plants.", picture caption "Clover and grass"); Britannica Kids "sheep" ("They eat grasses
  and other plants."); American Chemical Society, Inquiry in Action, "Lesson K 1.2 - Why Do Puddles Dry Up?" (water particles break away from a warmed
  puddle and go into the air; the sun warms real puddles).
- Said as facts: sheep eat grass and other plants, like clover; when the sun warms a puddle, tiny bits of water go up into the air and little by little
  the puddle dries up; lambs love to leap and run around with their friends.
- Pages that did NOT load: RSPCA kids "sheep" pages (redirect); not used. Four Paws "five cool facts" loaded but had no usable sentence; not used.
- NOT said as facts: how long a puddle takes to dry, how far a lamb can jump, head-butting, that clover is sweeter than grass (Clover's own taste).
- "Like clover" rests on Sheep 101's "legumes" with its "Clover and grass" picture (clover is a legume); no page sentence says "clover" in words.

## What was built
- Episode `studio/cartoon/episodes/za_ep20.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a happy day on the farm! See you on the next adventure, friends!" has no
  "Bye-bye" and names no next title: the Farm week theme has no fourth title).
- Art `studio/cartoon/art_za_ep20.py`: new places puddlefield (after the rain, rainbow, the clover patch on the right) and puddletrack (sandy farm track);
  new kinds lamb_pip and lamb_dot (art2.lamb drawn with other colours, the way art_za_ep16 makes the big sheep; Dot has a pink bow); props bigpuddle,
  longpuddle, midpuddle, tinypuddle, clover, updrops, bigsun, cookie, mudhoof. Reused: art2 farm, Clover (art2.lamb), Mama (art_za_ep16), art_za_ep16
  meadow and tuft, art_za_ep18 hayyard and bigtree, art_za_ep19 splash and drops, art_za_ep13 think_bulb. Voices as in za_ep18 (Clover af_bella pitch +4).
- Story: hook (Clover, the big puddle and the clover patch: "Can Clover jump over the big puddle?"), goal (no more rain, she is hungry for the sweet
  clover; the puddle is in the way), obstacle 1 (walk round it: by the hay bales the puddle goes on and on), obstacle 2 (tiptoe through: splash, cold,
  muddy hooves; she steps straight back onto the grass and shakes), obstacle 3 (wait under the big tree for the sun to dry it: a tiny bit smaller,
  so long), low moment (she lies in the grass, hungry and a little sad; Milo stays), solution (Pip and Dot leap and play in the meadow; Clover's own
  idea: practise little hops; a tiny puddle, then a middle one on the farm track; back at the big puddle: count, run, jump, she lands on the grass),
  the rhyme said by Clover, the tune on instruments (Pip and Dot jump over too), warm ending (the three share the sweet clover; "Little hops made a big
  jump!"), recap questions, closing rhyme and tune, goodbye, like-and-subscribe. Nobody is hurt, lost, crying or trapped; Clover only steps into the
  edge of a shallow rain puddle; every copy-me move is on the spot (walk, shake, hop), no child is asked to jump into or over water.

## Checks before the render
- Plan check (`toon.py za_ep20 --plan`): exit 0 (run again after every change and once more on the newest main before to_upload), 348.5 s (main intro at
  6.2 s and 332.8 s, 30.4 s together: own content 318.1 s), 61 shots, longest gap 5.16 s, nothing over 6 s, 6 own places + 3 boards, 17 questions
  (longest stretch without one 51.3 s), every story beat, words 643/643, sync 60/60 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails [].
  First run stopped on a cue key with a colon ("w:two:"): written "w:two". CNT3 set to 0.47 s from the timing file.
- `listen.py --episode za_ep20` before the render: C major (fit 0.94), no clicks, no silences, tempo 95.2 vs 96. CLASH lines only the bed's E4 over F2
  (47.4, 77.4, 137.4, 177.4, 197.4, 247.4, 257.4 s) and the answer ding's C6 against the bed's B4 (83.6, 154.8 s, the known za_ep09 case); none inside the
  tune shots (263.1-273.1 s, 312.5-317.5 s). Picture looked at (`out/za_ep20/look/listen_episode.png`). listen.py measures, it does not hear.
- Stills: one still near the end of every shot in rounds 1 and 2 (`look/r1.jpg`, `look/r2.jpg`), the changed shots in rounds 3-7 (`look/r3`-`r7.jpg`,
  with extra times inside the tune shot), the middle of every non-intro shot (`look/mid.jpg`).

## Defects found in the stills (each fixed and seen fixed in a later round)
- Round 1: Clover cut by the left edge in the hook and several field shots, the clover patch too faint to read: puddle made smaller and moved, Clover
  at x 400, the hook camera lower and tighter, the clover flowers and leaves drawn bigger.
- The obstacle-1 place (the trough) made the long puddle look like the trough's water and Clover stand in the trough: moved to the hay bales (hayyard).
- Pip and Dot inside each other in the meadow (their walks crossed), Pip and Dot inside Clover in "back to the big puddle", in the tune shot and in the
  sharing shots, Dot cut at the left or right edge in the big jump, the practice shots and the tune: places, walks, jump lengths and cameras changed.
- The tiny puddle hidden under the caption: raised, the camera moved up. The splash shot left Clover short of the water: she walks further in.
- Words on Milo: "SPLASH!", "SHAKE, SHAKE!" / "YOUR TURN!", "SO LONG!", "HOP ONE!", "HOP TWO!", "LITTLE HOPS!" (closing rhyme), "ONE BIG LEAP!"
  (tune, also cut by the top edge at the end of the push): words or Milo moved. Milo cut by the top edge at the end of the tune shot: moved down.
- The water drops of the shake shot on Clover's face: moved above and right of her head.
- Thumbnail 1: Clover's head cut by the top edge, the words on her body, a ground shadow under a lamb in the air: lamb smaller, words to the left, the
  shadow hidden (thumbnail 2 looked at full size and at 168x94, `look/thumb_small.png`).

## Render and finished file
- Render (4K, tmux, about 40 min): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s without a visual change (longest 7.5 s;
  "same shot" 5 stretches over 8 s, longest 15.8 s: board, question and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl.jpg`,
  every 5 s, made with ffmpeg) looked at: under the mark only sky, rainbow, sun, board paper, tree tops and the corners of words and signs passing by;
  `bookends.py check`: intro at both ends.
- Frames of the render looked at (`look/fr/sheet_00..11.jpg`, 139 frames): middle and end of every shot (the intro shots too), every question 1.1 s and
  0.3 s before its cut (the check mark is on the right answer each time: ACROSS, GRASS, NO, COLD, AIR, NO, SAD, LEAP, YES, YES, GRASS, AIR), the count
  (ends on 3), the copy-me moments, the splash and shake, the jumps (`look/jumps.jpg`, `look/jumps2.jpg`: Clover in the air over the big puddle), the
  rhyme and both tune shots, the like-and-subscribe goodbye and the closing intro. The render matches the stills.
- AV1 `cartoon/za_ep20.mp4` (about 26 min): AV1 + AAC, 3840x2160, 348.5 s, 83 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the file:
  -15.5 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (`look/listen_file.png`, even level). With the speaking
  voice in the file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep20.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep20.png`). Its row in docs/REVIEW_LOG.md was not
  committed by this build (a build writes only its own files; the daily run logs its own review).
- `upload_guard.py cartoon/za_ep20.mp4`: OK TO UPLOAD (10 of 20 uploads in the last 24 hours by the commit log).

## Not checked
- How anything sounds: Milo's and Clover's voices in these lines, the two tunes, how "practise", "tiptoeing" and "Baa, baa!" are said. listen.py measures,
  it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (the render's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The two new places, the puddles and the new lambs Pip and Dot are a first look for the owner.
- A 9:16 version: none (an adventure has no Short).
- Small, kept: the known iris-wipe dot (a small blue ring before an iris cut) shows in several shots (e.g. 6.0 s, 33.8 s, 88.8 s, 233.8 s, 272.8 s);
  Clover's jumps are a straight glide with a modest arc (legs do not tuck); in the tune shot Pip and then Dot pass behind Clover for a moment in the air;
  the "SO LONG!" word touches the tree trunk; at the end of the tune shot Dot stands close to the tree trunk.
