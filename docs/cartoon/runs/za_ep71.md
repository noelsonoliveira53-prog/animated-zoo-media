# za_ep71 "Who Is Swimming Through the Sand?" (cartoon adventure, Desert week: Sandy, Milo and a sandfish)

Claimed and built Dec 21-22 2026, about 7:45 PM - 12:50 AM ET, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfYTyTWHLAZtYGbCq57).
The container came with a full clone (48 GB checked out, 13 GB free): it was deleted and the light clone of docs/CARTOON_RUN.md made instead. The session was restarted once (about 10:30 PM): one render was lost and started again.

Slot: 2026-12-24 1:30 PM ET. File cartoon/za_ep71.mp4 (AV1, 3840x2160, 380.4 s). Thumbnail brand/zoo/thumb_za_ep71.jpg ("POP!").

## The story (FLOW)
Frame one: the sandfish itself, big, bursting up out of the sand and diving back in nose first; a bump zips away. Goal: Sandy wants to say hello. Obstacle 1 (cannot be seen): the bump goes flat when she gets there; Milo from up high sees only sand. Obstacle 2 (too hot): at midday the top of the sand is too hot for her nose; they rest in the shade of a tree, Sandy lies very still, a pointy nose pops up beside her, she jumps up and it is gone. Obstacle 3 (too loud): she tiptoes after the bump, but every thump makes it slide away, deeper. Low moment at sunset ("maybe it doesn't want a hello from a big camel like me", sad, no crying). Milo remembers the one time it came close; Sandy's own idea: be still and let it come. Out comes the sandfish. Facts shown as they are said. A pop-up game, Sandy SAYS the rhyme, the tune on instruments. Callback: its little bump stays right beside her. Milo: "I'll stick to swimming in the sky" (his hook line).
Quiz (quiz.pick, 3 questions): STILL or STOMPED (left), UNDER or TREE (left), HOP or WIGGLE (right).
Changed from the premise: Sandy LIES DOWN still (the kneeling calf "sandy_k" of zc_ep48) in the shade at midday and again in the cool evening.

## Facts
Read at the source Dec 21 2026 about 7:50 PM ET through the session's page reader (quotes in the episode file's docstring): Wikipedia (Scincus scincus, stored copy of Nov 30), Animal Diversity Web (live), Discover Wildlife (live), Georgia Tech news release 2009 (stored copy), Live Science (stored copy), Physics World (stored copy). phys.org did not load and is not used.
Said: a lizard, a skink, not a fish; the Sahara; smooth, shiny, slippery scales; a wedge nose, dives in nose first; legs tucked in, wiggles like a wave; feels the tiny steps of a beetle through the sand; goes under the sand so it does not get too hot.
Not said on purpose: what it eats (the beetle only walks by), how fast it swims, that it hides from enemies, day or night, the Arabian Peninsula (one page only).

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 0 lines from earlier episodes, 874/874 words placed, 55/55 cuts on the half-beat, songs 7/7 on a beat, 380.4 s with the two intros.
- `listen.py --episode za_ep71` before the render, picture looked at: no clicks, no silences, C major (fit .96). CLASH lines: E4 + F4 at 28.67 s (0.35 s, the first story shot right after the intro) and the lesson bed's E4 + F2 at 317.4 s; none inside the tune (274.4-284.4 s).
- Stills (16:9, middle and end of every shot) in rounds r1-r9 (out/za_ep71/look). Fixed after looking: the hook's lizard too small and the frame empty after the dive (bigger, half out from frame one, bump in view); the peeking head did not show (insand geometry); the tree trunk in front of Sandy's face; Sandy cut at the frame edge; Milo standing inside lying Sandy; lying Sandy's face under the captions (new camera SCD); words on Sandy's head; a dive that went the wrong way; pops cut at the frame edge; sand spray over the lizard; the bump too flat to see.
- Renders: 1 and 2 failed pace_check (pop shot; quiz 3, 9.5 s); render 3 was lost at the restart; render 4 failed it again on quiz 3; the question was shortened ("How does a sandfish swim? Does it wiggle, or hop?"). Render 5 (EXIT 0): --check4k 3840x2160; pace_check: 0 stretches over 8 s (longest 7.8 s; SAME SHOT 48%, informational). MARK yes, corner sheet looked at (sky, sun, tree, Milo's crest at 1:50 below the mark, board and sign edges; no face or word under it). BOOKENDS yes at both ends.
- About 110 frames of the render looked at (look/fin_0-3.jpg: middle and end of every shot, plus each quiz question with both signs up), the three reveals with the tick on the right sign, the rhyme and the tune.
- listen.py on the file, picture looked at: no clicks, no silences, -15.3 LUFS, true peak -1.4 dB, no clipping, C major (fit .96).
- AV1 encode, thumbnail, review.py, hashtags, upload_guard: see the end of this note.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("sandfish", "skink", "Sahara", "Peekaboo") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new sandfish drawing, the swim board, or Sandy lying down in an adventure.
- Frames were looked at two or three moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- PLAYBOOK.md's long Cartoon section and all of docs/IMPROVE.md were not read end to end: the newest IMPROVE entries, CLAUDE.md, docs/CARTOON_RUN.md and the notes of za_ep65, za_ep67 and za_ep70 were.

## Defects found (for docs/IMPROVE.md)
- (za_ep71) pace_check does not count small things as a change: answer signs that bob, a "?" word, a lizard creeping across a quarter of the frame. A long quiz question (about 9.5 s with its 3.2 s pause) failed twice; keep a question's spoken part under about 4 s, or give the shot a cut. FIXED (three extra renders, about 2.5 hours).
- (za_ep71) A prop drawn rotated inside a clip (an animal coming up out of sand) needs its own pivot at its middle: `rotate(r) translate(0 60)` in art_za_ep71.insand; the first version showed nothing. FIXED before render.
- (za_ep71) Close-ups of Sandy LYING need their own camera (the standing head position put her face under the captions): SCD = C(place, "sandy", "head", w, -30, 280). FIXED.
- (za_ep71) Props are drawn in front of actors: a tree trunk at the actor's x covers her face; put a tree behind her back. FIXED.
- (za_ep71) LEFT, rig: "sandy_k" has no -smile, -frown or -lid: "face" sad changes only the neck, "blinkslow" does nothing (render log warnings).
- (za_ep71) LEFT, engine (already OPEN): the iris disc shows as a small blue dot for a frame or two before iris cuts (seen at 1:08, 1:48, 2:11, 3:27, 3:37).
- (za_ep71) LEFT: in the quiz questions the "?" sits at the left, a little low beside the signs.
- process: several Bash sleeps sent in one message run at the same time, not one after another; wait with one call at a time.

## Finish (Dec 22, about 12:55 AM ET)
- AV1 encode (EXIT 0, 88 MB, 380.4 s): --check4k 3840x2160, MARK yes, BOOKENDS yes; 17 frames of it looked at (look/av1.jpg).
- Thumbnail looked at full size and at 168x94: the sandfish bursting nose up out of a dune, "POP!" (thumb.py: none of the title's words). First version (lizard mostly hidden) redrawn bigger.
- review.py PASS (it had no spec to check words against); contact sheet studio/zoo3d/finished/review_za_ep71.png looked at.
- hashtags.py --check OK: #TheAnimatedZoo #Sandfish #Lizard #DesertAnimals #KidsCartoon #KidsLearning.
- upload_guard.py cartoon/za_ep71.mp4: OK TO UPLOAD (11 of 20 uploads in the last 24 h by the commit log); --audit 0 failures. Status: to_upload.
