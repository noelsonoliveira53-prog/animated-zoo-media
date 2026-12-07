# za_ep39 "Who Is Hiding in the White, White Snow?" (cartoon adventure, Arctic week: Poppy the polar bear cub and an Arctic fox) - run note

Built Dec 7 2026, about 3:08 PM - 5:05 PM ET by the session's clock, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfWUBYNgqTayDkn6iMd).
Slot: Dec 10 2026, 5:30 AM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit a183ba5, pushed about 3:12 PM.
Not uploaded (the 6:31 AM daily run does that). Status at the end: to_upload.

Setup note: the session started with a full (not sparse) checkout already in place in /home/claude/animated-zoo-media (22 GB, clean, detached HEAD 16 commits behind origin/main). It was used as it was (git checkout main, fast-forward to origin/main), not cloned again; about 38 GB free. `studio/zoo3d/setup.sh` ran (setup ok); hyperframes@0.8.231 installed. `upload_guard.py --audit` ran at the start: 243 live videos in the plans, 0 failures, 0 topic pairs. `git fetch --deepen=60` was not needed (full history).

## Story and facts
Poppy (art2 "bear", lying on her tummy = art_za_ep10 "bear_belly"; voice af_jessica pitched, as in za_ep25/za_ep34), Milo, and an Arctic fox (art_zc_ep18's "arcticfox" rig, no voice; curled up in the snow it is a new prop, `foxlump`). Hook at 0 s: little footprints in the snow next to Poppy and a bit of snow that blinks, "Who is hiding in the white, white snow? Look! Little footprints. But nobody is here!"; the episode's tune plays on recorded instruments from the first frame (score_za_ep39.py = za_ep38's mechanism, instruments and notes); question "What colour is the snow?". Goal: Poppy wants to find who made the footprints (six footprints counted). Obstacle 1: behind the big snowdrift: only snow. Obstacle 2: beside a big block of ice: only ice and snow. Obstacle 3: from the top of the hill everything is white; Poppy calls hello, nobody comes out. Each time the children see two eyes blink in the snow behind Poppy (question "Did you see two eyes blink, behind Poppy?"). Low moment: Poppy a little sad ("Maybe I will never find my footprint friend."), Milo stays ("I'm right here with you. Let's think, together."). Solution (Poppy's own idea): the snow never moves, but a friend can blink and wiggle, so she lies very still and watches; a little bit of snow wiggles and blinks, stands up and shakes: an Arctic fox. Three fact boards with their questions. Warm ending: hide and seek in the evening, friends; rhyme said by Poppy, tune on instruments, recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: a hand over your eyes and look this way and that way; keep still and watch. Nobody is hurt, lost, crying or trapped; the fox is playing and is never chased or touched.

Facts read at the source today, Dec 7 about 3:20-3:35 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- Columbus Zoo, Arctic fox (loaded fully): "known for its white winter coat, which helps it blend in with the snow"; in summer "its fur changes to a grayish-brown color ... to match the rocks, soil, and plants around it".
- National Geographic, Arctic Fox (loaded fully): white coats "act as very effective winter camouflage"; "blend into the tundra's ubiquitous snow and ice"; "the fox's coat turns as well, adopting a brown or gray appearance".
- National Geographic Kids, Arctic Fox (loaded fully): "Arctic foxes can be white, brown, or even blueish-gray. Its color depends on the time of year."
- Britannica Kids, Arctic fox (the reader's stored copy of Oct 19 2026): "thick, white winter coat that helps it to blend in with snow and ice"; "grayish brown in summer and white in winter".
- WWF-UK, Top 10 facts about Arctic foxes (the reader's stored copy of today): "In the winter, their fur morphs into the iconic, thick white coating."
- Ross Park Zoo (loaded fully), Racine Zoo (stored copy, date unknown), Discover Wildlife (loaded fully): the same two points (white in winter to blend into the snow; grey/brown in summer).
- Not read (nothing taken from them): kids.sandiegozoo.org (redirected to another site, not followed); Zoo New England, Stone Zoo (the reader returned a summary of the article, not its text).
Said on screen: an Arctic fox has a white coat in winter; the white coat helps the fox blend in with the snow, so it is very hard to see; in summer its coat turns brown, or grey, like the rocks around it.
Changed from the premise: the theme's "Poppy watches for a black nose" is not in the film. None of the eight pages read today says what colour the fox's nose or eyes are, so the line came out: Poppy watches for a wiggle and a blink, and the film says only "Two eyes, and a little nose!". The nose and eyes are drawn dark, as the existing arcticfox rig (zc_ep18) draws them; that colour was not read at a source today.
zc_ep18 (lesson "Who Lives on the Ice?") already teaches the white winter coat and the grey-brown summer coat in one of its parts; this adventure is the story the build plan queued. `upload_guard.py` does not count the two titles as one topic (OK TO UPLOAD).

## New files
`studio/cartoon/episodes/za_ep39.py`, `studio/cartoon/art_za_ep39.py` (props: foxlump / foxlump_thumb, ftracks, iceblock, snowpanel, summerpanel), `studio/cartoon/score_za_ep39.py` (hook music, a copy of score_za_ep38 with seed 39). Places reused as they are: snowbottom, hillmid, hilltop, arctic_eve (art_za_ep10), arctic (art2), paper boards, zoo_eve. Reused: the arcticfox rig and arctic_fox drawing in both coats, snowflake and sun_icon (art_zc_ep18), drift (art_zc_ep30), think_bulb (art_za_ep13). No existing character, place or prop changed. No engine change. The episode wraps kit.S as za_ep38 does (words placed from the tighter camera, between fy .2 and .78). Both intros enter on a cut. Thumbnail `brand/zoo/thumb_za_ep39.jpg` (FOUND YOU!: the fox curled up in the snow with its eyes, nose and ears showing, Poppy looking; none of the title's words).

## Hook music and tunes
The two hook shots carry `score="score_za_ep39:score"` (za_ep37's tune on the recorded instruments of the approved intro score, as in za_ep38). SING_PLAY and SING_END use the same notes as za_ep37/za_ep38. Nobody has heard this arrangement.

## Checks done (and what they showed)
- Plan check: pass on the first run and after each fix. 342.9 s in the plan (two intros 30.4 s, own content about 312.5 s), 659/659 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, longest gap 4.16 s, 15 questions, main intro at 13.4 s and 326.9 s, both entering on a cut.
- `listen.py --episode` before the render: key C (fit .94), no click, no silence, tempo heard 95.3; CLASH lines only the bed's E4 over F (87.4, 117.4, 137.4, 217.4 s); none in the hook (0-13.4 s) or the tune shots (261.9-271.9 s, 305.6-310.6 s). Picture looked at (studio/listen/out/za_ep39_music_stem_listen.png): the one-frame dip in the music where the closing intro enters on a cut (about 327 s), as in za_ep38. The placement fixes made after this run changed no line, note or timing (plan length and cuts unchanged).
- Stills (16:9; no Short is made from an adventure): the start (+1 s), the middle and the end of every non-intro shot (r1, r2), changed shots again after each fix (r3, r4). Sheets in studio/cartoon/out/za_ep39/look/. One last change after r4 was not looked at in a still (Milo moved 70 px right in the goodbye shot); it was looked at in the finished frames.
- Render 1 of 1 (4K, tmux, about 3:30-4:07 PM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.5 s); MARK yes; BOOKENDS yes. 185 frames of the render looked at (look/fin1/sheet0-11.jpg: 0.4 s into, the middle and the end of every shot, 1 s before the end of every question, the first and the last frame).
- AV1 encode (about 4:24-4:44 PM): cartoon/za_ep39.mp4, 342.9 s, 81.6 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes (beginning and end).
- Corner sheets of the render and of the AV1 file looked at (look/corner_render.jpg, look/corner.jpg): sky, sun, mountains, board grids, corners of answer signs, once the corner of the HOORAY! word and once the tip of Milo's crest, all below or right of the mark; nothing that matters under the mark.
- 77 frames of the AV1 file looked at (look/fin2/sheet0-3.jpg: the end of every shot, the middle of every question, copy-me, rhyme and tune shot, first and last frame): every answer reveal shows the check on the right sign (WHITE, YES, BIG, SNOW, SAD, BLINK, FOX, WHITE, HARD, BROWN, STILL, WHITE); the rhyme shot and both tune shots as planned; no blue iris disc in any frame looked at; the film ends on the logo with the whole cast.
- listen.py on the finished file: -15.4 LUFS, true peak -1.3 dB, no clicks, no silences, key C (fit .94); "heard_bpm" 63.6 on the file with the voice (95.3 on the music alone; the earlier builds' files read about 94-95, this difference was not looked into). Picture looked at (look/za_ep39_listen.png): the one-frame level dip at about 327 s. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep39.png looked at). Hashtags `#TheAnimatedZoo #ArcticFox #Arctic #Camouflage #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep39.mp4`: OK TO UPLOAD (7 of 20 uploads in the last 24 hours by the commit log).
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png).

## Final file
- cartoon/za_ep39.mp4: AV1 4K (3840x2160), 342.9 s, 81.6 MB; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 10 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep39.jpg (FOUND YOU!), seconds 342.9.

## Defects found and fixed (stills, before the render)
- r1: Poppy cut at the left in the hook and its question; Milo cut at the frame top or edge in eight shots (his drawn body sits about 150 px above the y given to `fly` and to a flying actor: a flying Milo needs y at least 240 below the camera's top); words on Milo (LITTLE FOOTPRINTS, THAT SIDE, LOOK!, FAR AWAY, QUIET..., the tune's words, the closing rhyme's words); words on a fox's ear or face on all three fact boards and in the reveal; the idea bulb cut at the top; WATCH! on Poppy's back; Milo standing on Poppy's back end when she lies down (day and evening); the hidden fox cut at the left edge in two shots; the footprints under the caption in the wide greeting shot.
- r2-r3: Milo still cut at the top in the hook, at the right in its second flight, and in the tune and goodbye shots; PEEK! on A SNOWDRIFT!; A SNOWDRIFT! touching Milo; the question cards' bottoms under the caption (easy/hard, white/brown), then their tops under the answer signs (cards made smaller); the goodbye words on Milo.
- Thumbnail r1: a hard straight line under the curled-up fox read as an igloo's floor (no line along the snow now).

## Seen in the finished file and left
- 30.5-33 s: the POPPY name pill touches Milo's right wing tip while he hovers (the greeting shot).
- 183 s: AN ARCTIC FOX! sits close above the fox's ear (not on it).
- In the "stands up" shot the fox rises from a flattened drawing of itself (scaleY .5), not from the curled-up lump: the cut from the lump to the standing fox is between two shots.
- The hidden fox is drawn as a smooth white lump with a pale blue shade line; next to Poppy it is plain to see once its eyes show, and faint before, as meant.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only).
- The fox's dark nose and eyes (the rig's drawing) were not read at a source today; nothing is said about their colour.
- "colour" is spelled the British way in the captions of four questions ("What colour is the snow?"); of the earlier episode files 2 write "What colour" and 5 "What color".
- pace_check's SAME SHOT line (cuts and camera moves only) reads 5 stretches over 8 s (longest 16.0 s); the gate (any visual change) passes, longest 7.5 s.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.
