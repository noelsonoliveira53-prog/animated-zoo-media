# za_ep41 "Who Built the Tall Mud Tower?" (cartoon adventure, Savanna week: Tumble the baby elephant and the termites) - run note

Built Dec 8 2026, about 8:50 AM - 12:10 PM ET by the session's clock, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfZ3hEdL6XbqYpdVwuv).
Slot: Dec 9 2026, 1:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit 42cbe6c.
Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a full (not sparse, 12 GB .git) checkout already in /home/claude/animated-zoo-media (clean, detached at origin/main, nothing unpushed). The light clone the run asks for could not be made: removing that folder was refused by the session's safety check (a workspace folder). The existing checkout was used: `git checkout main`, `git pull --rebase`. About 36 GB free. setup.sh ran (setup ok); hyperframes@0.8.231 was missing and was installed. `upload_guard.py --audit` was not run in this build (the daily run's start step).

## Five new adventure themes (upload_guard --next had no title)
Written into docs/cartoon/build_plan.py (count assert 40 -> 45), one per theme with a friend who still had room: savanna "Who Built the Tall Mud Tower?" (termites), arctic "Who Has a Long Swirly Tooth in the Sea?" (narwhal), ocean "Who Is Carrying the Baby Seahorses?" (seahorse father), farm "Who Is Rolling in the Mud on the Farm?" (pig), night forest "Who Is Gliding Between the Night Trees?" (flying squirrel). Their facts are marked V (to read on the build day). `--next` then gave the savanna title for Dec 9 1:30 PM.

## Story and facts
Tumble (art2 calf, voice am_puck as in za_ep36), Milo, Gigi the giraffe (art_zc_ep11 rig, no voice), termites (NEW props, no voice). Hook at 0 s on the tall mud tower: "Who built the tall mud tower? Look! A big, bumpy tower, on the savanna! But who made it?", a tiny termite peeks out of an opening; question "Is the tower tall, or short?". Goal: Tumble wants to find the builder. Obstacle 1: a bird's nest? Milo flies to the top: no twigs, no eggs, hard dry mud. Obstacle 2: did tall Gigi build it? She is busy eating leaves and shakes her head. Obstacle 3: a house for an elephant? Tumble knocks gently: nobody answers, the doors are tiny holes. Low moment: Tumble a little sad, Milo stays. Solution (Tumble's own idea): tiny holes, so tiny builders: he sits very still and looks closely, and tiny termites come out one by one, carrying bits of soil up the tower. Three fact boards with questions; warm ending at the water hole; rhyme said by Tumble, tune on instruments, recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: stretch up tall; stretch your neck like Gigi; be still and look closely. Nobody is hurt, lost, crying or trapped; the tower is never broken; nobody touches or chases the termites.

Facts read at the source today, about 9:05-9:15 AM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- National Geographic Kids, Termite (stored copy of Nov 28, loaded fully): colonies of "thousands of individuals", "carrying up soil", mounds "over 17 feet".
- National Geographic, termite mounds article (loaded fully): "17 feet (5 meters) and higher", "groups of a million or two", mounds are "not high-rise residence halls".
- PBS Nature, The Incredible Termite Mound (stored copy of Dec 5, loaded fully): built of "soil, termite saliva and dung"; "several openings" at the base; termites live mostly in a nest at or below ground.
- Britannica, Termite: nests (loaded fully): built of dirt or clay "glued together with saliva"; African mounds 8-9 m; workers "pale in colour, soft-bodied", workers and soldiers "usually lack eyes".
- Guinness World Records, Tallest animal-built structures (loaded fully): "made from soil ...", "8 metres (26 feet)".
- NOT READ: sfzoo.org/termite-mound/ served the zoo's A-Z directory; nothing taken from it.
Said on screen: tiny termites build their mound out of soil; a termite mound can be taller than a grown-up; thousands of termites live together in a big family called a colony. Saliva, dung, heights in numbers and where exactly termites live are not said. The termites are drawn pale and soft with no eyes (Britannica); their six legs and feelers are drawn from general knowledge of insects (not read today). The grown-up on the height board is drawn about 2.7 times shorter than the mound (17 ft against a grown-up).

## New files
`studio/cartoon/episodes/za_ep41.py`, `studio/cartoon/art_za_ep41.py` (place "moundplain" = art2 savanna + the mound drawn last in the NEAR layer; props tpeek, tline, termite, mound, mound_thumb, grownup, crowd, knock, soilpile), `studio/cartoon/score_za_ep41.py` (hook music, a copy of score_za_ep40 with seed 41). Places reused as they are: art2 savanna, art_za_ep21 acacia and waterhole, art_za_ep28 bushland, zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep41.jpg` (SO BIG!: the tall mud tower with Milo small beside it; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass. 357.9 s (two intros 30.0 s, own content about 327.9 s), 655/655 words placed (first try 654/655: "Gigi is tall" in one line could not be placed; reworded "She is tall"), 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, 16 questions, main intro at 12.8 s and 342.2 s.
- `listen.py --episode` before the render: key C (fit .96), no click, no silence, tempo heard 95.3; CLASH lines only the bed's E4 over F2 (27.4, 57.4, 77.4, 137.4, 167.4, 167.8, 257.4, 277.4, 277.8, 307.4 s); none in the hook (0-12.8 s) or the tune shots (278.75-288.75, 320.0-325.0 s). Picture looked at (studio/listen/out/za_ep41_music_stem_listen.png): a short level dip right after the tower tune (about 289 s). Later fixes changed no line, note or timing.
- Stills (16:9; no Short is made from an adventure): r1 start (+1 s), middle and end of every shot; r2 start and end of every shot; r3-r6 the changed shots at +0.05 s, +1 s, middle, end. Sheets in studio/cartoon/out/za_ep41/look/ (s1_*, s2_*, s3_*, s4_*, r5, s6_*).
- Render 1 (4K, tmux, about 9:13-9:57 AM): --check4k 3840x2160, pace 0 over 8 s, MARK yes, BOOKENDS yes; its corner sheet (look/corner_render.jpg) showed TOGETHER! (the tower tune's timed word) UNDER the watermark at 4:45 and TINY TERMITES! next to it: the tune's `word` cues are in world units, so at the end of the push-in they landed in the top-left corner. 157 frames of render 1 looked at (look/fin1/sheet0-6.jpg): the peeking termite's body hung below the opening onto the ground and was very small; Milo cut at the left edge at 40.9 s, 90.6 s, 320 s and 324.7 s. All fixed (tune words at world (900, 400), a bigger peeking termite with nothing below the hole's lip, Milo moved, the end tune's camera wider), stills of the changed shots again (s6_*), then render 2.
- Render 2 (about 10:10-10:58 AM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.5 s); MARK yes; BOOKENDS yes (beginning and end); corner sheet (look/corner_render2.jpg) looked at: sky, clouds, trees and the corners of answer signs; nothing that matters under the mark.
- 132 frames of render 2 looked at (look/fin2/sheet0-5.jpg: middle and end of every shot, 1 s before the end and 0.4 s in of every question, rhyme and tune shot, first and last frame): every answer reveal shows the check on the right sign (TALL, NO, NO, NO, YES, SAD, TERMITES, SOIL, MOUND, TOGETHER, LOOKING, TERMITES); the rhyme shot and both tune shots as planned; the termite peeks out in the hook; the film ends on the logo with the whole cast.
- listen.py on render 2: -15.4 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .94); picture looked at (out/za_ep41/za_ep41_listen.png): no dip, no silence. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png): readable.
- AV1 encode (tmux, about 11:06-11:31 AM): cartoon/za_ep41.mp4, 357.9 s, about 81 MB: --check4k 3840x2160, pace 0 over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes; corner sheet (look/corner.jpg) the same as render 2's. 67 frames of the AV1 file looked at (look/fin3/sheet0-1.jpg: end of every shot, middle of every question, rhyme and tune shot, first and last frame): as in render 2, nothing new.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep41.png looked at). Hashtags `#TheAnimatedZoo #Termites #Elephant #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep41.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Final file
- cartoon/za_ep41.mp4: AV1 4K (3840x2160), 357.9 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 9 2026 1:30 PM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep41.jpg (SO BIG!), seconds 357.9.

## Defects found and fixed
- Stills r1: the mound drawn in the place's middle layer had its foot hidden by the near ground (it stood about 95 px higher than written, so the openings and the peeking termite sat on the ground beside it): moved to the near layer. Words on Milo or on Tumble's head in about fifteen shots (LOOK!, STRETCH!, YOUR TURN!, A NEST?, BIG AND TALL?, GIGI, A HOUSE?, A LITTLE SAD, LET'S THINK!, VERY STILL, SO STILL!, BUMP BUMP!, FRIENDS!, SEE YOU SOON!, BYE TOWER!); answer signs over Milo (nest question) and over Tumble (did-you-see question); Tumble cut at the left and Gigi's head cut at the top in the Gigi shot; Milo huge and cut in the tiny-holes close-up; the height board's long pill on the mound; the soil board's SOIL! on the mound.
- Stills r2-r5: Milo cut at the left (Gigi shot), DOWN LOW touching VERY STILL and Tumble's head, words touching Tumble in the neck copy-me.
- Render 1 (see above): TOGETHER! under the watermark at 4:45; the peeking termite's body below the hole; Milo cut at the frame edge in four shots. Fixed in render 2.

## Seen in the finished file and left
- Milo flies across the front of the mound (over the termite line) for about a second in the tower tune (283 s).
- The second peek in the did-you-see question (after the question) was not caught in any frame looked at; the first peek, and the hook's, were.
- The two-line caption "So many tiny friends, working together, made one big tower!" sits on Tumble's feet (216-220 s).

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). "termites" and "Gigi" were not phonemize-checked.
- Termite legs and feelers are drawn from general knowledge, not read today; the grown-up shape on the height board is a plain silhouette.
- pace_check's SAME SHOT line (cuts and camera moves only) reads 3 stretches over 8 s (longest 11.8 s); the gate (any visual change) passes, longest 7.5 s.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.
