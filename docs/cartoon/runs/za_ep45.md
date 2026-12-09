# za_ep45 "Who Is Rolling in the Mud on the Farm?" (cartoon adventure, Farm week: Clover the lamb and a pig in the mud) - run note

Built Dec 9 2026, about 3:14 PM - 5:10 PM ET by the session's clock, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfWEbEpQZ4Hn3StD9nt).
Slot: Dec 15 2026, 5:30 AM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit ca511b0.
Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup note: the session started with a full (not sparse) checkout already in /home/claude/animated-zoo-media (13 GB .git, detached, clean). It was not cloned again: `git checkout main`, reset to origin/main. About 35 GB free. setup.sh and `npm i -g hyperframes@0.8.231` were run (pyworld and hyperframes were missing). `upload_guard.py --audit` at the start: 265 live videos, 0 failures.

## Story and facts
Clover (art2 "lamb", voice af_bella pitched as in za_ep30), Milo, three ducks and a pig (NEW drawings, props only, no voice). Hook at 0 s behind the red barn: mud flies up over a tall plank fence while Clover looks up: "Who is rolling in the mud on the farm? Listen! Splish, splash, sploosh! Mud is flying up, behind the fence!"; question "Is mud flying up, over the fence?". Goal: Clover wants to find out who is having so much fun. Obstacle 1 (duck pond): the ducks? They float very still, having a nap. Obstacle 2 (farmyard): rain in a puddle? The sky is blue, the sun is shining, not one drop. Obstacle 3 (water trough): the garden hose? Rolled up and dry. Low moment: behind the barn the fence is too tall for a lamb to see over; Clover a little sad ("Maybe I will never find out."), Milo stays ("I'm right here with you. Let's think, together."). Solution (Clover's own idea): she cannot see over the fence, but she can walk round it; she tiptoes along it to the corner and finds a happy pink pig rolling in the cool, brown mud. Three fact boards with questions; warm ending; rhyme said by Clover, tune on instruments, two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: fan your face; hold out your hands and feel for rain; tiptoe. Nobody is hurt, lost, crying or trapped; nobody climbs the fence, nobody chases or touches the pig.
Changed from the premise: "the farmer's hose" is "the garden hose" (no person is drawn); "every time they peek, they see only mud" became the tall fence nobody can see over, with mud flying above it, so that walking round the fence is Clover's own solution.

Facts read at the source today, about 3:25-3:30 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- University of Missouri Extension, "Pigs can't sweat to cool off; give them help on hot days" (loaded fully, live): "When pigs roll in the mud, it cools their skin and prevents sunburn."; "Pigs have few working sweat glands to remove body heat."
- University of Missouri Extension, "Sweating like a pig?" (the reader's stored copy of Dec 7 2026, loaded fully): "the mud cools and coats their skin to prevent sunburn."
- RSPCA Australia Knowledgebase, "Why is wallowing important for pig welfare?" (loaded fully): "little hair and little ability to sweat"; "a protective coating of mud - also serves to protect pigs from sunburn".
- Wonderopolis, "Why do pigs like mud?" (stored copy, loaded fully): "Rolling around in the mud helps to keep pigs from overheating"; "very few sweat glands"; "pigs use mud as a form of sunscreen"; "their light pink skin".
- Live Science, "Do pigs sweat?" (stored copy, loaded fully): "In hot weather, pigs wallow in water or mud"; "they only sweat a small amount".
- Farm Sanctuary, "No, Pigs Aren't Dirty" (stored copy of Dec 9 2026, loaded fully): "pigs lounge in the mud to cool off"; "The mud also coats their skin, protecting them from sunburns".
- NADIS, "Sunburn and Heatstroke/Heatstress" (loaded fully): "Thick mud wallows can provide an effective screen to sunburn".
- NOT read: RSPCA Assured "Mud: the perfect sun oinkment" (the reader got the blog's listing page); nothing is taken from it.
Said on screen: pigs roll in mud to keep cool, the wet mud cools a pig's skin on a hot day; a pig cannot sweat much to cool down, so on a hot day a pig looks for cool, wet mud; mud also covers a pig's skin and keeps the sun off, it works like sunscreen.
NOT said: that mud cools longer than water, why pigs have few sweat glands, anything about ducks as a fact, what pigs eat. "Oink", "sploosh" and the rhyme's "rolls in the mud to play" are the story's words, not read at a source.
Drawn from the sources: the pig is pink ("light pink skin"), with mud coating its skin. Cartoon choices, not read: the curly tail, ears, snout, smile, shades. The ducks (white, orange bill) are cartoon choices, not read at a source.

## New files
`studio/cartoon/episodes/za_ep45.py`, `studio/cartoon/art_za_ep45.py` (places "mudfence" (behind the barn, the tall plank fence), "duckpond", "wallow" (the mud pool on the other side of the fence); props pig (standing, clean or muddy), pig_roll / pig_board (on its back in the mud), flymud, duck, hose, coolwaves, nosweat, rays), `studio/cartoon/score_za_ep45.py` (hook music: a copy of score_za_ep44 with seed 45, the same checked tune notes as SING_PLAY). Places reused as they are: art2 farm, art_za_ep18 hayyard and trough, paper boards, zoo_eve; art3 hot_sun and splash, art_za_ep13 think_bulb. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep45.jpg` (SPLOOSH!: the muddy pig on its back in the mud pool; none of the title's words).
Episode rule kept from za_ep44 (IMPROVE Dec 9): wherever Clover is in the picture, each camera's middle is low enough that her feet end at 78% of the frame height or higher.

## Checks done (and what they showed)
- Plan check: pass. 374.1 s (two intros 30.4 s), 733/733 words placed (first run 734/735: the last word of "Maybe I will never see who it is." could not be placed; the line became "Maybe I will never find out."), 56/56 cuts on the half-beat, 8/8 songs on a beat, no suspect word, no stretch over 6 s (longest 4.61 s), 16 questions, places mudfence, farm, duckpond, hayyard, trough, wallow, zoo_eve + 3 boards; main intro at 16.2 s and 358.4 s, both entering on a cut.
- Phonemize check (kokoro tokenizer): Sploosh splˈuːʃ, Oink ˈɔɪŋk, tiptoe tˈɪptoʊ, sunscreen sˈʌnskɹiːn, sweat swˈɛt, Phew fjˈuː, hooray hˈɔːɹeɪ, trots tɹˈɑːts. How they sound was not heard.
- `listen.py --episode` before the render (twice, the second after the last still fixes): key C (fit .95), no click, no silence, tempo heard 95.3; CLASH lines only the bed's E4 over F2 (197.4, 267.4, 347.4 s) and the bed's B4 + C6 at a chord change (323.3 s); none in the hook (0-16 s) or the tune shots (291.9-301.9, 337.5-342.5 s). Picture looked at (studio/listen/out/za_ep45_music_stem_listen.png): a one-moment dip at about 16.2 s where the first intro enters on a cut.
- Stills (16:9; no Short is made from an adventure): r1 and r2 the end (-0.3 s) of every non-intro shot; then the start (+0.2 s) and the middle of every non-intro shot; then six stills across the tune shot after its fix. Sheets in studio/cartoon/out/za_ep45/look/ (r1_*, r2_*, a_*, m_*, tune.jpg).
- Render 1 of 1 (4K, tmux, about 3:47-4:26 PM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.5 s); MARK yes; BOOKENDS yes (beginning and end).
- Corner sheet of the render (look/corner_render.jpg) looked at: sky, sun, the barn wall, fence tops, board grids and the corners of answer signs pass under the mark; no word and no face.
- 174 frames of the render looked at (look/fin1_00-08.jpg: start, middle and end of every shot, 1 s before the end of every question and tune shot, one of each intro shot, the last frame): every answer reveal shows the check on the right sign (YES, HOT, NAP, NO, DRY, SAD, PIG, PIG, COOL, NO, MUD, ROUND, COOL); the rhyme shot and both tune shots as planned; both intros enter on a cut; the film ends on the logo with the whole cast.
- listen.py on the render: -15.3 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .93), tempo heard 96.2; one BETWEEN NOTES line at 81.96 s (A#4 +42 cents for 0.6 s) during Clover's spoken line "Listen, there it goes again!" (a held vowel of the voice, no tune plays there). Picture looked at (out/za_ep45/za_ep45_listen.png): the short level dip at about 16.2 s before the first intro; no dip seen before the closing intro. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png). First version had the word across the pig's face (thumb words are in picture pixels): word moved to the sky, camera wider.
- AV1 encode (tmux, about 4:33-4:54 PM): cartoon/za_ep45.mp4, 374.1 s, about 89 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes; corner sheet (look/corner.jpg) the same as the render's. 76 frames of the AV1 file looked at (look/fin2_00-03.jpg: the middle of every shot, 1 s before the end of every question and tune shot, the last frame): as in the render, every reveal on the right sign, nothing new.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep45.png looked at). Hashtags `#TheAnimatedZoo #Pig #FarmAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep45.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).
- After the render: the silent file, the uncompressed render, the HyperFrames artifacts and the work folder deleted; 33 GB free.

## Defects found and fixed (stills, before the render)
- r1: words on Milo in five shots (SPLOOSH!, A LITTLE SAD, RIGHT HERE / LET'S THINK!, FRIENDS! / SPLOOSH!, TOO LITTLE) and heat waves on Milo; two or three words of one shot written on the same spot (a word stays until the shot ends: VERY STILL / A LITTLE NAP, THE HOSE? / ROLLED UP, DRY! / SPLOOSH!, LEFT! / RIGHT! / SO COOL!, the closing rhyme's three words, the goodbye's two); the hook's mud drops cut by the frame top (they now fly 150 high, not 230); CURLY TAIL! on the pig's tail; Clover cut at the left edge when she comes round the corner; mud drawn on the rolling pig's legs read as striped socks (taken off); on the picture boards the pig's mud lip was a lopsided blob (the board pig now lies in its own round pool: pig_board); the mud splash under NOT MUCH SWEAT.
- r2: heat waves on the barn roof (prop taken out); TIP, TOE... over the mud drops (moved left); Milo flying across the words in the tiptoe shot (Milo out of that shot).
- Start and middle stills: Clover cut at the left edge at the start of three question shots in the mud pool place (cameras moved left); the tune's COOL, WET MUD! on Milo (words moved right, Milo's first flight shorter).

## Seen in the finished file and left
- In the tiptoe shot the TIP, TOE... pill stands close beside the flying mud drops for a moment (177 s), not on them.
- The pig lies on its back with its head upright (a cartoon pose); its trotters are a darker pink-brown.
- In Clover's close-ups by the mud pool the pig is out of the picture (she looks at it off-frame), as in earlier adventures' close-ups.
- pace_check's SAME SHOT line (cuts and camera moves only) reads 6 stretches over 8 s (64 s); the gate (any visual change) passes, longest 7.5 s.
- The short level dip where the first intro enters (about 16.2 s): the engine's join, not fixed here.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only; the phonemize check reads symbols). How "Sploosh" and "Oink" sound is not known.
- Four of the seven fact pages were the reader's stored copies; each fact said on screen stands on at least three pages, at least one of them loaded live (MU Extension 2018, RSPCA Australia, NADIS).
- The ducks' colours were not read at a source (nothing is said about ducks as a fact).
- Only the middle and reveal frames of the AV1 file were looked at (76), not its shot starts and ends; the render's 174 frames cover those.
- review.py's own notes for cartoons ("no song/lesson spec found", "no --job given") as for every cartoon.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep45.mp4: AV1 4K (3840x2160), 374.1 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 15 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep45.jpg (SPLOOSH!), seconds 374.1.

STATUS: to_upload (finished and checked in this session).
