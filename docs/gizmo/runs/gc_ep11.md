# gc_ep11 "How Do Birds Fly? Gizmo Explains" (Gizmo daily run, Dec 3 9:42 PM to Dec 4 ET, session_014CFVfZ5FFDZFPtMAjH7XKB)

## Result in one line
A new 2D explainer on how birds fly (Gizmo's main intro at both ends) and its three Shorts were built and checked and are "to_upload"
(explainer Dec 6 2:10 PM, Shorts Dec 7 7:10 PM, Dec 8 12:10 PM, Dec 9 8:10 AM). Upload: see the section at the end.

`upload_guard.py --audit --channel gizmo` at the start: 40 live videos, 0 failures. `--next explainer --channel gizmo` printed nothing
unfinished, no Shorts missing, and the title "How Do Birds Fly?" (angle "wings push air; light bones; feathers"), id gc_ep11; claimed in
commit b5a0f27. The clone in /home/claude was already there (full checkout, not sparse, from an earlier run): updated to origin/main, not
cloned again. The container had been recycled: `npm i -g hyperframes@0.8.231` and `studio/zoo3d/setup.sh` again.

## Files
- `cartoon/gc_ep11.mp4`: AV1 3840x2160, 357.7 s (own content about 327 s + Gizmo's intro 2 x about 15 s at 15.0 s and 342.5 s), 66 shots,
  23 questions counted by the plan (answer signs and thinking time, copy-me shots included), the quiz among them; parts 88.4 / 86.3 / 86.9 s.
- `cartoon/gc_ep11_short1.mp4` "How Does a Bird Take Off?" 92.8 s, `_short2` "Why Are Bird Bones Hollow?" 90.9 s, `_short3` "How Does a
  Bird Steer?" 91.6 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep11.jpg` (FLAP!: Gizmo on the hilltop and a big bluebird with its wings up), `_short1` (PUSH!: the bird
  with the air arrows pushed down), `_short2` (AIR INSIDE!: the cut-open bone), `_short3` (TAIL!: the bird from above); thumb.py word check
  passed, no mark; looked at full size, the main one also at 168x94.
- Hashtag line on all four: #GizmoExplains #Birds #BirdFlight #Wings #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep11.py` (places `gsky`: open sky over a green hilltop, and `glake`: a calm lake with a sandy shore; props: a
  side-view flying bird whose wings flap (scaleY around the shoulder) with air arrows down, a lift arrow, a forward arrow and a chest-muscle
  glow, a pelican with legs that runs, a sparrow, the wing-tip feathers closed and open with air arrows, a bird bone whole and cut open with
  struts, the wing cut across with air lines over and under, a bird from above whose tail steers and spreads, a perch, warm air rising over
  sunny rocks with a big soaring bird, a hummingbird at a flower whose wings flutter), `studio/cartoon/episodes/gc_ep11.py`.
  Places: gsky, glake, glab, gbench, gpark, the board.
- The plan entry of the explainer carries "same_topic_ok" (upload_guard's same_topic() took "How Do Birds Fly?" for the live "How Do Rockets
  Fly?" because of the shared words, as it did for gc_ep09's "Where Do ... Come From?"); the upload uses `--same-topic-ok` with the same reason.

## Facts (read at the source on Dec 3 2026, quotes at the top of the episode file)
The Conversation (Curious Kids, birds and gravity), Minnesota Conservation Volunteer "How Do Birds Fly?" (DNR PDF), Cornell Lab's Celebrate
Urban Birds "How do birds fly?", National Wildlife Federation "The Mystery of Flight". All four loaded and were read by the page reader.
ASU Ask A Biologist loaded only as a summary of its text: nothing taken from it.
Not said: weights, speeds, flightless birds, "every bird" has hollow bones (said "birds have hollow bones" as CK and CUB say), circling in warm air.
Safe: copy-me actions are flapping the arms, opening and closing the hands, floating the arms down, spreading the arms and landing softly in
place, wiggling the hands fast.

## What was looked at
- Plan check (`toon.py gc_ep11 --plan`): pass (357.7 s, 683/683 words placed, 71/71 cuts on the half-beat, intro tunes 6/6 on a beat). First
  version was 383 s with parts of 101 / 96 / 90 s: six shots taken out (pelican question and answer folded into one shot, the wing-tip intro
  folded into the closed-feathers shot, "air spaces", "tip up", "swoop"). Short plans 92.8 / 90.9 / 91.6 s, no fails.
- `listen.py --episode gc_ep11` before the render: C major (fit 0.97), no click; CLASH lines only the bed's E over F (known), none inside the
  intro scores. Picture looked at.
- Stills: every shot in 16:9 (rounds 1, 2, 3, 4), every Short shot in 9:16 (rounds 1, 2, 3), 9:16 stills during the thinking time of every
  question of the three Shorts (both signs and the dots up: clear of the subjects), and stills of the changed question shots after the
  pace fix.
- Explainer: render 1 failed pace_check (three question shots, defect 3); render 2 and 3 failed it at quiz 1 (8.2 s); render 4 passes
  (longest 7.0 s). On render 4: `--check4k`, `watermark.py check --channel gizmo` MARK yes and its corner sheet looked at (backdrop, pots,
  signs' corners and words pass under the mark; the iris wipe covers the mark for a moment at about 262 s, as in every iris cut),
  `bookends.py check --channel gizmo` BOOKENDS yes, frames of every shot's middle and every question's end (about 80 frames) looked at, and
  frames of render 1 (79) before that; `listen.py` on the file: no click, no silence, -16.0 LUFS, true peak -1.4 dB (picture looked at; it
  measures, it does not hear).
- Shorts: `--check4k`, pace (longest 5.8 / 5.5 / 7.0 s), MARK yes and corner sheets looked at (with `--channel gizmo`), frames of every
  shot's middle and every question's end of each Short looked at, `listen.py` on each (no click, no silence, about -16 LUFS).
- AV1 encode of render 4 (`cartoon/gc_ep11.mp4`, 84.0 MB, 357.75 s): `--check4k`, MARK yes, BOOKENDS yes, two frames looked at.
  review.py PASS on the four files in cartoon/ (contact sheets looked at). `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4 (the
  explainer with --same-topic-ok). `hashtags.py` lines written.

## Defects found and fixed (also in docs/IMPROVE.md)
1. Stills r1: wing tips and the lift arrow cut by the frame top; the raised wing touching the MUSCLES sign; arrows and warm-air lines on the
   caption; TURN?, THAT'S HOW!, UP! on the lift arrow or the sun; the hill lower than Gizmo's jets and a strip of far-hill colour at the
   bottom of tall 9:16 sky views. Fixed (smaller, lower bird props, shorter arrows, words moved, hill raised and drawn to y 2200).
2. 9:16 stills: Gizmo cut at the left edge in the lake, park and sky-question views; the forward arrow cut at the right; a bird under the
   title band; the count number on the hummingbird's wings. Fixed (pcam x moved, wider pcam, bird and hummingbird lower).
3. Render 1: pace_check 9.5 s (question 1), 8.5 s (question 11), 8.2 s (quiz 1): question pull-outs of 10% did not count. Fixed with
   20% pull-outs (16:9 1500 to 1800, 9:16 1700 to 1980) and a hover move in question 11. Render 2: quiz 1 and its answer still 8.2 s;
   render 3 with a close-up answer on the same board: still 8.2 s; render 4 with the answer in the sky place: pass.
4. Thumbnail r1: the bird's wing cut at the top and Gizmo's arm cut at the left. Fixed; Short 1 thumbnail bird made bigger with its air arrows.
5. `watermark.py corner` without `--channel gizmo` laid the Zoo's mark over the sheet; run again with it.

## Open / not checked
- The small blue iris-wipe dot before iris cuts (known in toon.py): seen in the last frames of the pelican shot (9:16) and of Short 3's hook,
  and on the bird's wing before quiz 2 in render 3.
- In Short 1 the pelican runs out of the 9:16 picture before the shot ends (it is seen running at the start).
- The open wing-tip feathers read as a spread fan with arrows through it; the gaps between the feathers are thin at Shorts size.
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation ("ruby throated hummingbird") is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-10).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).
