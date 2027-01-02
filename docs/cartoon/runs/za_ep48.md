# za_ep48 "Who Is Standing Guard on the Sand Hill?" (cartoon adventure, Desert week: Sandy the baby camel and a meerkat family) - run note

Started Dec 10 2026 by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfY1iPZioXsbuaxtUxh): claim 89a5d9c (about 3:32 PM), episode, art and hook score 186a1ed, stills r1-r5 and plan check f3e28fe (4:03 PM). That session left no run note and no render, and nothing was committed for it after 4:03 PM.
Finished Dec 10 2026, from about 7:45 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfWXPXabZP93pR91MTe; the task started about 17 minutes late). `upload_guard.py --next adventure` listed za_ep48 in unfinished_first; its last commit was 3 h 40 min old, so this build finished it instead of starting za_ep49 (Arctic week, walrus), which stays unclaimed for the next adventure build.
Slot: Dec 11 2026, 3:30 PM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a full (not sparse) checkout already in /home/claude/animated-zoo-media (14 GB .git, clean, up to date with main), as za_ep45-47 did; it was used as it was, not re-cloned. setup.sh run (pyworld was missing); hyperframes 0.8.231 installed.

## Story and facts
Written by the 3:07 PM build (see the episode docstring): a little furry friend stands up tall on a sand hill near Sandy's camp and pops down a hole whenever Sandy and Milo come close. Guesses: a stick (Milo), a little cactus (Sandy, looked at from where they stand: prickly), a tall rock. Low moment: Sandy a little sad, Milo stays. Sandy's own idea: stay far away, very still, and wait. Up comes a meerkat; three more come out from behind the hill and dig for food while the one on the hill stands guard; the guards take turns. Three fact boards with questions, rhyme said by Sandy, tune on instruments, two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot (stand up tall, pop down and up, be still). Nobody is hurt, lost, crying or trapped; nobody chases or touches the meerkats.
Facts: read at the source by the 3:07 PM build on Dec 10 about 3:50-4:00 PM ET (verbatim quotes in the episode docstring: San Diego Zoo Wildlife Alliance, National Geographic Kids, National Geographic, PBS Nature, Los Angeles Zoo, Live Science stored copy). Said on screen: meerkats live together in a big group called a mob; one stands guard up high and watches while the others look for food, and they take turns; meerkats live in burrows under the ground, where it is safe and cool. This build did NOT read the pages again (same day; it relied on the quotes recorded in the docstring).

## Checks done by this build (and what they showed)
- Plan check: pass. 376.6 s (two intros 30.4 s), 749/749 words placed, 57/57 cuts on the half-beat, 8/8 songs on a beat, no suspect word, longest gap 4.16 s, 14 questions; places hotdunes, sandflat, cactusspot, rocky, zoo_eve + 3 boards; main intro at 13.8 s and 360.9 s.
- `listen.py --episode za_ep48` before the render: key C (fit .94), no click, no silence, tempo heard 95.3. CLASH lines only the bed's known E4 over F2 (77.4, 157.4, 207.4, 237.4, 317.4 s), B4 + C6 at 134.8 s (known bed chord change) and E4 + F4 at 28.67 s (the first intro's last chord against the bed as the goal shot starts, as in za_ep43); none in the hook (0-13.8 s) or the tune shots (293.75-303.75, 338.75-343.75 s). Picture looked at (studio/listen/out/za_ep48_music_stem_listen.png). The later fixes moved words only (timing unchanged, 376.6 s); listen.py --episode was not run again.
- Stills (16:9; no Short is made from an adventure): end (-0.3 s), middle and start (+0.2 s) of every non-intro shot (out/za_ep48/look/end_*, mid_*, start_*), then fix1, fix2, fix4 on the changed shots.
- Render 1 (4K, tmux): check4k, pace (longest 7.2 s), mark, bookends passed; corner sheet and 127 frames looked at: defect below, so fixed and rendered again.
- Render 2 (4K, tmux, about 8:40-9:25 PM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.2 s; SAME SHOT line 14 stretches over 8 s, cuts and camera moves only); MARK yes; BOOKENDS yes. Corner sheet (look/corner_render2.jpg): sky, sun, answer-sign corners, Milo's crest tip at 5:30-5:35 far below the mark; no word or face under it.
- 127 frames of render 2 looked at (look/fin2_00-08.jpg: middle and end of every non-intro shot, 1 s before the end of every question, copy-me, rhyme and tune shot, one frame per intro shot, the last frame): every reveal on the right sign (UP, NO, GREEN, NO, SAD, MEERKAT, TOGETHER, WATCH, BURROW, WAIT, MOB); rhyme and both tune shots as planned; the film ends on the logo with the whole cast.
- listen.py on render 2: -15.3 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .91). Picture looked at (out/za_ep48/za_ep48_listen.png): one short level dip (to about -40 dB) at 13.8 s where the hook joins the first intro (the engine join defect, OPEN in IMPROVE). listen.py measures, it does not hear.
- AV1 encode (tmux, about 9:30-9:52 PM): cartoon/za_ep48.mp4, 376.6 s, about 86 MB: --check4k 3840x2160, pace 0 over 8 s (longest 6.8 s), MARK yes, BOOKENDS yes; corner sheet look/corner_av1.jpg looked at (same as render 2). 43 frames of the AV1 file looked at (look/fin3_00-01.jpg): same as render 2.
- Thumbnail (thumb.py; LOOK OUT!, none of the title's words) looked at full size and at 168x94 (look/thumb_168.png): one meerkat standing tall on the hill, Sandy peeking.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep48.png looked at). Hashtags `#TheAnimatedZoo #Meerkat #DesertAnimals #KidsCartoon #KidsLearning` (--check OK). `upload_guard.py cartoon/za_ep48.mp4`: OK TO UPLOAD (7 of 20 in the last 24 hours by the commit log); `--audit`: 0 failures.

## Defects found and fixed by this build
- Stills r6: VERY STILL! sat on Sandy's hump ("Sandy's idea" shot): words raised. THE SKY touched the meerkat's nose: moved right. SEE YOU SOON! touched Milo's crest in the goodbye shot: word taken out, Milo lowered.
- Thumbnail: LOOK OUT! cut at the right edge and touching the meerkat's nose: lower and smaller.
- Render 1 frames: YOUR TURN! touched Milo's crest at the end of the three copy-me shots (55.9, 106.3, 185.0 s; the forced 22% pull-out moves the words toward Milo). Moving the words left put them on Sandy (stills fix3), so YOUR TURN! was taken out of the stand-up and pop shots and moved right in the be-still shot (stills fix4 clean); render 2.

## Seen and left
- Milo blinks (eyes shut in one frame, 343.45 s), idle blink.
- Small faded words at their entrance in a frame (THE SKY at 194.2 s).
- The first word of a caption half under its left edge in frames taken at a caption change, as in earlier episodes.
- Level dip at 13.8 s (engine join, OPEN in IMPROVE).

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only).
- The facts were read by the 3:07 PM build, not again by this one.
- listen.py --episode not re-run after the word-only fixes.
- Only middle and reveal frames of the AV1 file (43); render 2's 127 frames cover the rest. One frame per intro shot.
- review.py's cartoon notes ("no song/lesson spec found", "no --job given") as for every cartoon.
- za_ep49 (walrus) not started: left for the next adventure build.

## Final file
- cartoon/za_ep48.mp4: AV1 4K (3840x2160), 376.6 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 11 2026 3:30 PM, title, description (no '<' '>', no AI, no "subscribe", channel boilerplate, sources, hashtag line last), tags, thumb brand/zoo/thumb_za_ep48.jpg (LOOK OUT!), seconds 376.6.

STATUS: to_upload.
