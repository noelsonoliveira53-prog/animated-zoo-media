# za_ep55 "Who Wakes Up the Farm Every Morning?" (cartoon adventure, Farm week: Clover the lamb and the rooster) - run note

Built Dec 13 2026, about 7:30 - 9:15 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfYXhwcivUaV6wXQki6; the task started about 6 minutes late).
Slot: Dec 17 2026, 5:30 AM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a full (not sparse) checkout already in /home/claude/animated-zoo-media (clean, up to date, 26 GB free); it was used as it was instead of a new light clone (the light clone exists to save disk; the disk was not short). setup.sh ran (setup ok); hyperframes 0.8.231 had to be installed (`npm i -g`); the Python packages were there. 2 CPU cores (the 4K render took about 37 min). `upload_guard.py --audit` was NOT run at the start; it ran at the end of the build (about 9:25 PM ET): 292 live videos in the plans, 0 failures, 0 topic pairs.

## The claim
`upload_guard.py --next adventure`: unfinished_first empty; title "Who Wakes Up the Farm Every Morning?", za_ep55, Dec 17 5:30 AM (Farm week). Claimed in commit b699fd2 (plan entry in_production).

## Story and facts
Model: za_ep45 (the newest Clover / farm mystery: S(), _feet(), the hook score, the tune, the shot order) with za_ep54's _feet-before-words. At sunrise a loud call wakes the farm (said in speech: "Cock-a-doodle-doo!"; the rooster has no voice and no sound effect, only sound lines drawn beside the barn and his beak). Clover wants to find out who is calling; every time they run to look, the call is over: the old alarm clock in the barn (it only ticks), the ducks on the pond (very still; ducks say quack), Mama Sheep in the meadow (she says baa). Low moment: the farm is quiet, Clover a little sad ("maybe I will never find out"), Milo stays. Clover's own idea: the call comes when the sun comes up, so tomorrow she gets up very early and waits by the fence very quietly. Next morning (pink sky), she waits by the tall fence post; the sun comes up; a rooster flutters up onto the post and calls. Three fact boards with questions, copy-me moves on the spot (stretch and yawn, flap your arms, sit very still), the rhyme said by Clover, the tune on instruments (za_ep37's checked notes), two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Nobody is hurt, lost, crying or trapped; nobody chases or touches the rooster.
Changed from the premise: "the farmer's alarm clock" is the old alarm clock in the barn (no person is drawn); "the cow" is Mama Sheep (the repo has no cow drawing; Mama is art_za_ep16's sheep_mama as she is).

Facts read at the source today, about 7:40 PM ET, by the session's page reader (quotes in the episode docstring): The Old Farmer's Almanac "Why Do Roosters Crow?" (live); RSPCA Australia Knowledgebase "Do I need to keep a rooster with my backyard hens?" (live); A-Z Animals "Roosters Do More Than Crow" (live; the asked URL served the page under its canonical URL); National Geographic "How a Rooster Knows to Crow at Dawn" (live); Smithsonian "How Do Roosters Know When to Crow?" (live); VOA News (live). Live Science came back as a stored copy and is not used.
Said on screen: a rooster is a grown-up boy chicken [Almanac: "an adult male chicken"]; he has a big red comb and long tail feathers [Almanac: "Males have long tail feathers, a larger comb and wattles"]; roosters crow every morning and often start before the sun comes up [RSPCA "They crow – loudly – every morning", "usually starts before dawn"; Almanac "usually START crowing just before sunrise"; NG; A-Z]; hens lay eggs, roosters do not [A-Z "roosters can't have eggs"; Almanac, RSPCA: hens lay eggs].
NOT said, and why: that roosters crow ONLY in the morning (Almanac and RSPCA say they crow at other times too; the question is "every morning, or only at bedtime?" and in the story he calls again later); why they crow (internal clock); "quack", "baa", "tick, tock" and "cock-a-doodle-doo" are the story's words, not facts read; the rooster's colours are a cartoon choice. The build plan's thumbnail words (WAKE UP!) repeat the title's "Wakes Up": changed to SO EARLY!.
No next Farm-week adventure title is left in build_plan.py, so the goodbye says only "See you on the next adventure".

## New files
`studio/cartoon/episodes/za_ep55.py`, `studio/cartoon/art_za_ep55.py` (props rooster (no rig: -r, -neck, -jaw, -tail, -wing, -lids), crowlines, clock, ticktock, sunrise, moonstar; places farm_dawn (art2's farm under a sunrise sky), fencepost_early and fencepost (a rail fence with one tall post, before and at sunrise)), `studio/cartoon/score_za_ep55.py` (score_za_ep45 with seed 55, the same checked tune). Reused as they are: art2 farm, art_za_ep16 barn, meadow and sheep_mama, art_za_ep45 duckpond and duck, art_za_ep30 hen, eggs and cross, art_za_ep13 think_bulb, art3, zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep55.jpg` (SO EARLY!: the rooster on his post with the sun rising behind; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass. 348.5 s (two intros 30.4 s; own content about 318 s), 630/630 words placed, 52/52 cuts on the half-beat, 8/8 songs on a beat, longest gap 5.4 s, nothing over 6 s, 14 questions; main intro at 15.0 s and 332.8 s.
- `listen.py --episode za_ep55` before the render (on the final script): key C (fit .96), no click, no silence, tempo heard 95.4; CLASH lines only the bed's known E4 over F2 (57.4, 77.4, 107.4, 127.4, 177.4, 197.4, 237.4, 247.4 s) and the answer ding against the bed (B4 + C6 at 153.8 s, the happy-or-sad question); none in the hook (0-15 s) or the tune shots (269.4-279.4, 311.9-316.9 s). Picture looked at (studio/listen/out/za_ep55_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure), all looked at (studio/cartoon/out/za_ep55/look/): end of every shot r1, fix round r2, end of every shot r3, middle of every non-intro shot m1, start (+0.3 s) of every non-intro shot s1, fix rounds f1-f4 (the clock question, both rooster questions, the egg board, the tune shot at eight moments).
- Render 1 (4K, tmux, about 7:54-8:31 PM ET) is the final render: --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s; the SAME SHOT line: 10 stretches over 8 s, longest 16.2 s, at 0, 30, 42, 138, 186, 202, 224, 255, 285, 302 s: pace_check counts only 23 of the 52 cuts, the ones between shots of the same place with similar framing are not seen as cuts; the gate line is the first one); MARK yes; BOOKENDS yes (beginning and end). Corner sheet (look/corner1.jpg) looked at: sky, barn planks, hills, answer-sign corners, Milo's crest below the mark at 2:50; no word or face under the mark. 99 frames looked at (look/fin1_00-04.jpg: middle and 1 s before the end of every non-intro shot, one per intro shot, the last frame): every reveal on the right sign (YES, TICK TOCK, QUACK, BAA, SAD, ROOSTER, BOY, MORNING, HEN, WAITING, CHICKEN), the rooster on the post and calling, the rhyme and both tune shots as planned, the film ends on the logo with the whole cast.
- listen.py on the rendered file: -15.3 LUFS, true peak -1.3 dB, no clipped samples, no clicks, no silences, key C (fit .92). Picture looked at (out/za_ep55/za_ep55_listen.png): even level; the known one-moment dip where the first intro joins (about 15 s; the OPEN engine item in IMPROVE, toon.mix_parts). listen.py measures, it does not hear.
- Thumbnail (thumb.py, words checked against the title) looked at full size and at 168x94 (look/thumb_168.png). First version: SO EARLY! on the tail feathers and Clover cut by the frame bottom; reframed (rooster alone).
- AV1 encode (tmux, about 8:42-9:02 PM ET): cartoon/za_ep55.mp4, 348.5 s, 83 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 6.8 s; SAME SHOT 11 over 8 s, as above), MARK yes, BOOKENDS yes (beginning and end). Corner sheet of the AV1 file (look/corner_av1.jpg) looked at: the same as the render's. 99 frames of the AV1 file looked at (look/av1_00-04.jpg, the same moments as the render's): every reveal on the right sign, nothing new seen.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep55.png looked at). Hashtags `#TheAnimatedZoo #Rooster #FarmAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep55.mp4`: OK TO UPLOAD (it printed 0 of 20 uploads in the last 24 hours by the commit log; the daily run counts again).
- After the encode: the silent file and the HyperFrames artifacts deleted.

## Defects found and fixed before the render
- Stills r1: the call's sound lines and the rooster never showed (fx tweened the inner group's opacity; a hidden prop's opacity is on its `_w` wrapper); COCK-A-DOODLE-DOO! on the rooster's comb, A RED COMB! and LONG TAIL! on the comb and tail (close-up and fact board); THE CALL IS OVER, FLAP, FLAP!, A LITTLE SAD and the closing words touching Milo; MAMA SHEEP? on Mama's head; WAKE UP! and SEE YOU SOON! on the small rooster's head by the barn.
- Stills r2: the sound lines cut by the frame top in the hook; the rooster's comb at the frame top as he hops up; Milo at the frame top in the barn.
- Middle stills: the TICK, TOCK sign over the clock; the DUCK and RUNNING signs over the rooster's head (both questions reframed on the rooster alone); the eggs under the caption on the egg board.
- Start / fix stills: COCK-A-DOODLE-DOO! over the rooster's tail, then over Milo's crest in the tune shot (Milo flies lower now, words at y 400).

## Seen in the finished file and left
- EVERY MORNING grows in small and tilted for its first moment (33.9 s, the word's entrance).
- A RED COMB! sits on the post and the sun's glow, below the rooster, not on the comb (205-209 s).
- THE SUN IS UP! touches the top of the fence post (264 s); GOOD MORNING! touches the barn roof (310 s).
- Clover and Milo blink (eyes shut in some frames), the idle blink.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). phonemize was run for "Cock-a-doodle-doo!" (kˈɑːkɐdˈuːdəldˈuː), "rooster", "crow" and the rhyme's last line; they read as expected on paper.
- `upload_guard.py --audit` ran at the end of the build, not at its start.
- The new rooster drawing, the alarm clock and the sunrise places are a first look for the owner.
- The SAME SHOT line of pace_check (34% in stretches over 8 s) is higher than za_ep54's; the gate line passes.
- review.py's cartoon notes ("no song/lesson spec found", "no --job given") as for every cartoon.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep55.mp4: AV1 4K (3840x2160), 348.5 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 17 2026 5:30 AM, title "Who Wakes Up the Farm Every Morning?", description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep55.jpg (SO EARLY!), seconds 348.5.
