# za_ep22 "Can Mango Build a Bed in the Trees?" (cartoon adventure, Jungle week 4: the fourth Mango story)

Slot: Dec 1 2026, 1:30 PM ET (tomorrow's afternoon slot: the 6:31 AM daily run uploads it). Claimed Nov 30 by the scheduled 8:43 AM adventure build
(https://claude.ai/code/session_014CFVfYwbNK6VTkeSo4LDQJ; claim commit 4b74739, about 8:55 AM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing non-sparse checkout of main (detached HEAD); `git checkout -B main origin/main` brought it to the newest main.
  It was not re-cloned light (20 GB free throughout). setup.sh, hyperframes@0.8.231 and the Python packages installed.
- `upload_guard.py --next adventure` printed za_ep22, Dec 1 1:30 PM, "Can Mango Build a Bed in the Trees?" (Jungle week); unfinished_first empty.
  No other session's commits touched za_ep22 in the last 3 hours.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 9:00-9:15 AM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- Honolulu Zoo, Black-handed spider monkey: "Spider monkeys are diurnal and at night use sleeping trees which are usually tall enough..."; "...horizontally
  forked branches for prolonged resting postures."; "...prehensile tail ... is used as an extra hand."
- National Geographic, Spider monkeys: the tail "acts as a fifth limb"; "allows them to hang onto branches".
- National Geographic Kids, Spider monkey: "They spend most of the daylight hours climbing and swinging through the high canopy of trees."; the tail "can be used
  like a fifth limb".
- Los Angeles Zoo, Geoffroy's spider monkey: "prehensile tails that can be used as a fifth limb for climbing".
- Said as facts: spider monkeys are awake in the daytime and sleep at night high up in tall trees; the tail can hold on like an extra hand; their sleeping
  trees have wide branches that split in two (like a Y), good for a long rest.
- NOT said as facts: that spider monkeys build nests or beds (no page read says so: the premise's "bends leafy twigs into a nest" was changed: Mango finds
  a Y-shaped branch and her friends' three leaves make it soft; Milo never says monkeys build beds), predators (Honolulu Zoo names them: not for ages
  2-6), sleeping together in a group (no page read says so), tail length. The DOI paper "Spider Monkeys Rule the Roost" loaded without its abstract: not used.

## What was built
- Episode `studio/cartoon/episodes/za_ep22.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a cosy night in the jungle! See you on the next adventure, friends!" has no "Bye-bye").
- Art `studio/cartoon/art_za_ep22.py`: new places jungle_eve (art2 jungle at sunset), jungle_dusk (evening, first stars, moon), twig_eve (treetops with
  no strong branch, a trunk on the right), bumpy_eve (zc_ep06's canopy_eve with round bumps on the branch), windy_eve (zc_ep08's emergent layer at sunset,
  wind lines), sleeptree (night above the jungle, a tall tree whose trunk splits into a wide Y); props twig (bends), leafbed, bigleaf, wind, yfork, thin,
  sunmoon. Reused: Mango (art2 monkey and monkey_hang), Tumble, Milo, zoo_night (art_za_ep09), think_bulb (art_za_ep13), paper boards. Voices as za_ep06
  (Mango af_bella pitch +2, Tumble am_puck pitch +5).
- Story: hook (sleepy Mango at sunset: "Can Mango build a bed, high in the trees? The sun is going down!"), goal (a cosy bed high up), obstacle 1 (a long
  thin branch: boing, too bendy), obstacle 2 (a thick branch: bumps, she wiggles, not comfy), obstacle 3 (the very top: the wind, she holds on with her tail,
  too windy), low moment (back on the ground in the evening, "maybe there is no bed for me"; Milo and Tumble stay), solution (her own idea: her family
  sleeps on a wide branch shaped like a Y; Tumble picks three leaves, Milo carries them up, she finds the Y branch and makes it cosy), rhyme said by Mango
  ("Not too bendy, not too bumpy, and the wind is soft and light. My cosy bed is just right. Good night!"), tune on instruments, warm ending (she snuggles in,
  tail round the branch, eyes shut; "your own idea"), recap questions, closing rhyme and tune, goodbye, like-and-subscribe. Nobody is hurt, lost, crying or
  trapped. Copy-me moves on the spot: bounce, wiggle, squeeze your hands, a pillow with your hands.
- Thumbnail `brand/zoo/thumb_za_ep22.jpg` ("NIGHT NIGHT!", none of the title's words): Mango big in the Y branch on her leaf bed at night (the place of the
  solution and the ending); looked at full size and at 168x94 (`out/za_ep22/look/thumb_small_x4.png`).

## Checks before the render
- Plan check (`toon.py za_ep22 --plan`): exit 0, 346.6 s (main intro at 5.3 s and 330.6 s, 30.4 s together: own content 316.2 s), 56 shots, 7 places + 3
  boards, 13 questions, every story beat, words 666/666, sync 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails []. The first
  draft failed one stretch of 6.7 s ("Mango a little sad"): she now climbs down and Milo flies in that shot (longest gap 5.2 s).
- `listen.py --episode za_ep22` (before the render): C major (fit 0.96), no clicks, no silences, tempo 95.2 vs 96. CLASH lines: the bed's E4 over F2
  (137.4, 147.4, 177.4, 217.4, 247.4 s; the known 3D-lessons bed case) and B4 + C6 for 0.26 s at 83.5 s (the answer-sign reveal's bell over the bed, in a
  question shot); none inside the tune shots (257.5-267.5 s, 310.0-315.0 s). Picture looked at (`studio/listen/out/za_ep22_music_stem_listen.png`).
  listen.py measures, it does not hear.
- Stills: one still near the end of every shot in rounds 1 and 2 (`out/za_ep22/look/r1_*.jpg`, `r2_*.jpg`), the middle of every non-intro shot
  (`look/mid_*.jpg`), four times inside each changed shot in rounds 3 and 4 (`look/r3_*`, `r4_*`).

## Defects found in the stills and fixed (each seen fixed in a later still)
- Hook: Mango small at the bottom of a wide view (now a close camera on her); arms straight up (150) went behind her head (now 105, out and up, the
  za_ep04 rule for Mango).
- "MANGO" label on her hair; Mango on the first fact board cut by the bottom edge; Milo cut at the top while flying up; "THIN BRANCH" on Milo; Milo half in
  the frame in the "boing" close-up (hidden); "BOING, BOING!" / "YOUR TURN!" on Milo, then on Mango's tail; "BUMPS!" on the caption; "WHOOSH!" on Milo;
  Milo behind "YOUR TURN!" (squeeze, pillow); "TOO WINDY!" on Mango's arm; "COSY BED!" on Milo; "YOUR TURN!" touching Mango's ear (pillow);
  "TOO BUMPY!" on her hair; the tune's "JUST RIGHT!" cut by the top edge at the end of the push-in; the recap "tail or nose" close-up had the branch and
  tail at 0.21 of the view under the signs (camera now higher and wider: branch at 0.39); the board "tail or ears" lowered; Tumble cut at the left in the
  zoo goodbye; "3" behind Milo's face as he flew up (numbers moved left, Milo starts right); the three leaves stayed by Tumble while Milo "carried them up"
  (they now fly up with him).
- Mango's eyes opened again after "close your eyes" and in the closing tune (the idle blink reopens a lid set shut by hand): `("sleep", ...)` added with
  the lids, so the blinks stop; stills at 247.97-249.76 s and 312.5-314.3 s show them shut.

- After render 1 (frames of the finished file): the tune shot's opening words "NOT BENDY, NOT BUMPY!" touched Milo's crest (259.8 s). The word moved
  left and lower (x 860, y 200) and Milo's first flight in that shot goes lower right (1440, 430): stills at eight times inside the shot
  (`look/r5_00.jpg`) show it clear. Rendered again (render 2). Nothing else changed between the two renders (timeline identical: plan 346.6 s).

## Render and finished file (render 2)
- Render in 4K (tmux, about 39 min each; two renders): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 8.0 s;
  "same shot" 8 stretches over 8 s, longest 13.2 s: board, question and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl2.jpg`,
  every 5 s) looked at: under the mark only sky, leaves, tree trunks, board paper, the corners of signs and words passing by and Milo's crest tips at
  1:10 below the mark; `bookends.py check`: intro at both ends.
- Frames of render 1 (`look/frsheet_00..07.jpg`) and of render 2 (`look/fr2sheet_0..3.jpg`), 133 frames each: middle and end (0.3 s before the cut) of
  every shot, the intro shots too, every question and copy-me 1.1 s before its cut as well (the check mark is on the right answer each time: NIGHT, NO,
  SMOOTH, TAIL, SAD, Y BRANCH, THREE, TAIL, Y SHAPE), the rhyme, both tune shots at a quarter and three quarters, the like-and-subscribe goodbye and
  the closing intro.
- AV1 `cartoon/za_ep22.mp4` (about 22 min): AV1 + AAC, 3840x2160, 346.6 s, 71 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the file: -15.4 LUFS,
  true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (`cartoon/za_ep22_listen.png`, even level). With the speaking voice in
  the file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep22.mp4`: PASS (after the plan entry got its description and thumbnail; the first run failed on exactly those two), contact
  sheet looked at (`studio/zoo3d/finished/review_za_ep22.png`). Its row in docs/REVIEW_LOG.md was not committed by this build (a build writes only its
  own files).
- `toon.py za_ep22 --plan` once more on the newest main right before "to_upload": exit 0, fails [].

## Not checked / kept
- How anything sounds: Milo's, Mango's and Tumble's voices in these lines, the two tunes, how "Mango", "Brrr" and "Whoa" are said. listen.py measures, it
  does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (render 2's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The six new places and the Y-shaped sleeping tree are a first look for the owner.
- Kept, small: the iris wipe starts as a small blue disc at the frame centre in the last 0.3 s before an iris cut, so in a still taken then it sits on
  whoever is centred (Mango's face at 5.0 s, 84.7 s, 116.3 s; engine behaviour in every cartoon, not changed here); the bed's E over F lines and the
  reveal bell B4 + C6 above; Mango stands a few pixels above the bendy twig at the top of a bounce; Mango's raised arm (105) reads as a hand near her ear
  in the "up high" close-up; Tumble's tail cut at the left edge in the zoo goodbye.
- `upload_guard.py --audit` was not run (the daily run runs it). No Short (an adventure has none). No dub tracks (the owner's voice gate).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 1 1:30 PM and puts it into its playlists).
