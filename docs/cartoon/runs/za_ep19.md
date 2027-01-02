# za_ep19 "Where Does Hazel Sleep in the Day?" (cartoon adventure, Night forest week 2: the second Hazel story)

Theme title "Hazel and the Crunchy Leaf Bed". Slot: Nov 30 2026, 1:30 PM ET. Claimed Nov 28 by the scheduled 7:23 PM adventure build
(https://claude.ai/code/session_014CFVfYcad78M98mynD5yqm; claim commit c619f569, about 7:28 PM ET by the session's clock). Status: see the end of this note.

## Setup and claim
- The session had an old, detached, non-sparse checkout of the repo (3 GB); it was deleted and the light clone of the prompt was run exactly
  (filter blob:limit=2m, sparse checkout, `cartoon/zintro.mp4` added). 26-28 GB free, 2 CPUs. setup.sh and hyperframes@0.8.231 installed.
- `upload_guard.py --next adventure`: za_ep19, Nov 30 1:30 PM, "Hazel and the Crunchy Leaf Bed", unfinished_first empty. The title was made a question
  for the viral packaging ("Where Does Hazel Sleep in the Day?", 34 characters); the THEMES title is kept as theme_title.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 7:45 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- Live Science "Hedgehog Facts", National Geographic "Hedgehog", Wildlife Online "European Hedgehog Nests", San Diego Zoo Wildlife Alliance "Hedgehog",
  Woodland Trust "Hedgehog". All five pages loaded.
- Said as facts: hedgehogs sleep in the day, all day long, and wake up at night [LS, NG, SDZ, WT]; hedgehogs make nests to sleep in from dry leaves
  and grass, often under a bush or in a hedge [WO, SDZ, LS]; a hedgehog can curl up into a round ball, tucking in its head, legs and tail [SDZ, NG].
- NOT said as facts: why a spot is too windy, wet or bright for a hedgehog (Hazel's own feelings in this story), how a hedgehog carries leaves (Milo
  carries them in his beak; Hazel pushes the grass along), the sources' reason for curling up (danger, predators: left out on purpose; the film says
  only that she CAN curl up), hibernation, pets.

## What was built
- Episode `studio/cartoon/episodes/za_ep19.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "Sweet dreams, Hazel! See you on the next adventure, friends!" has no "Bye-bye").
- Art `studio/cartoon/art_za_ep19.py`: new places dawnfield, windyhill, brookside, sunnymeadow, oakpatch, bramble (all morning, no night tint);
  props gust, flyleaf, drops, splash, glare, bundle, grass, nestbig (the new nest), hogball (Hazel curled up into a ball, art2.hedgehog's colours),
  nestcard. Reused: Hazel (art2.hedgehog as it is), art_za_ep17 helpers, skycard, hog_lids, zzz, leafpile, art_za_ep13 think_bulb. Voices as in za_ep17
  (Hazel af_sky pitch +4 formant 1.2, Milo af_heart).
- Story: hook (sleepy Hazel under the pink dawn sky: "Where will Hazel sleep today?"), goal (they walked far tonight, her old nest is far away,
  hedgehogs sleep in the day: a new bed, right here), obstacle 1 (the top of the hill: every leaf blows away, too windy), obstacle 2 (by the brook:
  splash, squish, too wet), obstacle 3 (the open meadow: the sun in her eyes, too bright), low moment (they sit in the grass, very sleepy, "Maybe there
  is no bed for Hazel"), solution (Hazel's own idea: out of the wind, dry and shady, under a big bush, and she makes her OWN bed; they gather dry leaves
  and grass under the oak, carry them to the bush, Hazel piles them into a round nest), the rhyme said by Hazel, the tune on instruments, warm ending
  (she turns around and curls up into a ball inside; Milo: "Good night... in the morning!"), recap questions, closing rhyme and tune, goodbye,
  like-and-subscribe. Nobody is hurt, lost, crying or trapped.

## Checks before the render
- Plan check (`toon.py za_ep19 --plan`): exit 0 (run again after every change; last run after the tune-shot fix), 346.6 s (main intro at 7.2 s and 330.6 s,
  30.4 s together: own content 316.2 s), 57 shots, longest gap 5.16 s, nothing over 6 s, 6 own places + 3 boards, 17 questions (longest stretch without
  one 50.0 s), every story beat, words 649/649, sync 56/56 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails [].
  First runs failed on "Shh!" (a word the aligner could not place, flagged for pronunciation): the line became "Sleep tight, Hazel!".
  CNT3 (One to three in the count) set to 0.67 s from the timing file (the model's 0.53 was za_ep17's).
- `listen.py --episode za_ep19` before the render: C major (fit 0.94), no clicks, no silences, tempo 95.3 vs 96. CLASH lines only the bed's E4 over F
  (67.4, 117.4, 157.4, 277.4 s) and the answer ding's C6 against the bed's B4 (303.3 s, 0.21 s, the known za_ep09 case); none inside the tune shots
  (240.0-250.0 s, 310.6-315.6 s). Picture looked at (`out/za_ep19/look/listen_episode.png`). listen.py measures, it does not hear.
- Stills: one still near the end of every shot in rounds 1 and 2 (`look/r1b_*`, `look/r2b_*`), the middle of every shot plus the changed shots
  (`look/r3b_*`), then the changed shots again at 30%, 50% and the end (`look/r4b_*`, `look/r5.jpg`, `look/r6_tune.jpg`, `look/r7_tune.jpg`).

## Defects found in the stills (each fixed and seen fixed in a later round)
- Round 1: a strip of the page colour (blue) between the sky and the hills on the windy hill and under the oak (the sky gradient stopped at y 700):
  every new place's sky now runs to y 1100.
- The fern of the dawn field floated in the air (drawn in the middle layer): moved to the ground layer.
- The day card touched the hedgehog's back on the "day or night" board: raised and made smaller.
- The leaf blown away on the windy hill stopped against "WHOOSH!" and started on Hazel's snout: it starts higher and flies off the frame.
- Wind lines through "BRR!" (Hazel's close-up: taken out there), cut by the left edge and touching "YOUR TURN!" / the NO sign (moved right and down).
- Count board: the bottom drop under the "WINDY, WET, BRIGHT" label and the top drop touching the "3"; the label over the caption: drops smaller and
  lower, label moved up (looked at again in r4 and r5).
- The leaf bundle sat on Milo's eye under the oak: moved to his beak.
- "NO WIND" under the channel mark: the three words moved down and in.
- Milo hidden behind "PAT, PAT!" and "HER OWN BED!", behind the BUSH answer sign, cut at the right edge in the curl-up shot and in the recap questions,
  touching the WET sign: Milo placed low on the right of the nest, words moved.
- Hazel's snout inside the nest, then Hazel cut by the left edge (nest shots, rhyme shot): Hazel at 262, cameras wider / moved.
- The splash drops on Milo's face by the brook: moved right.
- Thumbnail 1: a blossom dot touching the "!" of COSY!: the word moved up (thumbnail 2 looked at full size and at 168x94).

## Render and finished file
- Render 1 (4K, tmux, about 50 min): `--check4k` 3840x2160, MARK yes, BOOKENDS yes, frames looked at (`look/fr1_*`), but `pace_check.py --max 8`
  FAILED: 3:59.8-4:08.0 (8.2 s), the "leaves and grass" tune shot (only a small push; hops do not count). Fix: a real push in (1840 -> 1480 wide) and
  Milo flies to a new spot on beat 6; "A COSY SLEEP!" was then cut by the top edge at the end of the push and was moved down (stills r6, r7).
  (`pace_check.py --shots` crashes in this copy: the flag is read as the file; run as `pace_check.py <file> --max 8`.)
- Render 2 (about 50 min): `--check4k` 3840x2160; `pace_check.py --max 8`: 0 stretches over 8 s (longest 7.2 s; "same shot" 5 stretches over 8 s,
  longest 15.5 s: board, question and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl.jpg`, every 5 s, made with ffmpeg
  because `watermark.py corner` did not finish in 10 minutes next to the AV1 encode) looked at: under the mark only sky, bush, board paper and the
  corners of words and signs passing by; `bookends.py check`: intro at both ends.
- Frames of render 2 looked at (`look/fr2_00..08.jpg`, 131 frames): middle and end of every shot (the intro shots too), every question 1.1 s and 0.3 s
  before its cut (the check mark is on the right answer each time: DAY, DAY, NO, WET, BRIGHT, SAD, LEAVES, BUSH, YES, WINDY, LEAVES), the count
  (ends on 3), the copy-me moments, the rhyme and both tune shots, the curl-up, the like-and-subscribe goodbye and the closing intro. Matches the stills.
- AV1 `cartoon/za_ep19.mp4` (about 24 min): AV1 + AAC, 3840x2160, 346.6 s, 82 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the file:
  -15.4 LUFS, true peak -1.3 dB, no clipped samples, no clicks, no silences, picture looked at (`look/listen_file.png`, even level). With the speaking
  voice in the file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep19.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep19.png`).
- Thumbnail `brand/zoo/thumb_za_ep19.jpg` ("COSY!", none of the title's words; Hazel curled up in her round leaf nest under the bush, the picture of
  the ending): looked at full size and at 168x94 (`look/thumb_check.jpg`).
- `upload_guard.py cartoon/za_ep19.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Not checked
- How anything sounds: Milo's and Hazel's voices in these lines, the two tunes, how "hedgehog", "brook" and "Yaaawn!" are said. listen.py measures,
  it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (render 2's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The six new places, the curled-up Hazel and the new nest are a first look for the owner.
- A 9:16 version: none (an adventure has no Short).
- Small, kept: the known iris-wipe dot (a small blue ring in the last 0.3 s before an iris cut) shows at 6.9 s, 54.4 s, 67.5 s, 119.4 s and 203.8 s;
  `("blinkslow", ..., "hazel")` in "too bright" does nothing (GSAP: "#s22_hazel-lid not found"; her eyes are already sleepy there); Milo's "walk" warns
  about legs he does not have (a bouncy walk is used, as in earlier episodes); the leaf bundle shows at Milo's chest while he carries it to the bush;
  "WINDY, WET, BRIGHT" touches the end of the wind lines on the count board; the goodbye does not name the next adventure (the Night forest theme has
  no third Hazel title yet).

Status: **to_upload** on Nov 30 2026, 1:30 PM ET (not uploaded; the 6:31 AM daily run schedules it and puts it into its playlists).
