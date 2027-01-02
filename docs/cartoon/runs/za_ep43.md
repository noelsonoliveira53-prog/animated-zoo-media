# za_ep43 "Who Is Carrying the Baby Seahorses?" (cartoon adventure, Ocean week: Tula the sea turtle and a daddy seahorse) - run note

Built Dec 8 2026, about 7:26 PM - 9:15 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfVbb1zNSjxHLehvNBK).
Slot: Dec 14 2026, 5:30 AM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit 06bae0e.
Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup note: the session started with a checkout already in /home/claude/animated-zoo-media (12 GB .git, detached at an older commit, clean, not sparse). It was not cloned again: `git checkout main`, pull to origin/main. About 36 GB free. setup.sh: setup ok; hyperframes and the Python modules were there. `upload_guard.py --audit` was NOT run at the start (this build uploads nothing; the daily run runs it).

## Story and facts
Tula (turtle, voice bf_emma as in za_ep35), Milo (on his rock or above the waves, never under the water), a seahorse (NEW drawing, no voice) and five baby seahorses. Hook at 0 s on the seahorse with the round tummy on his seagrass blade: "Who is carrying the baby seahorses? Look! A little seahorse, with a big, round tummy! What is inside?"; question "Is his tummy round, or flat?". Goal: Tula wants to find out what is inside. Obstacle 1: a ball? A ball floats on top of the water; the tummy stays down by the seagrass. Obstacle 2: a big snack? Tula munches when she has a snack; the seahorse is not eating, he holds on and waits. Obstacle 3: a bubble? Bubbles float up and pop; the tummy does not. Low moment: Tula a little sad ("Maybe I will never know"), Milo stays. Solution (Tula's own idea): the seahorse is waiting, so she waits too, quietly, next to him, and watches; the tummy wiggles and five babies swim out (counted 1-5); Milo: he is a daddy, he carried the babies in his pouch. Three fact boards with questions and two copy-me moves; evening ending (the babies float together in a little group by the seagrass); rhyme said by Tula, tune on instruments, recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: wait quietly with hands in your lap; curl a finger and hold on; stand up tall and bob. Nobody is hurt, lost, crying or trapped; nobody touches, chases or feeds the seahorse; the babies stay together by the seagrass.

Facts read at the source today, about 7:40 PM ET (five pages fetched by the session's page reader, quoted; the quotes are in the episode docstring):
- National Geographic, Seahorses (loaded fully; modified Aug 13 2024): the male's "frontal 'brood pouch'"; "carries the young to term"; "give birth to fully developed fry"; "prehensile tails ... to avoid drifting"; "upright-swimming"; Type: Fish.
- National Geographic Kids, Seahorse (loaded fully; the reader's stored copy of Dec 6 2026): "a pouch on the male seahorse's abdomen"; "The tail can grasp objects ... anchor themselves to vegetation"; "tiny fishes"; "swimming upright"; the babies "float together in small groups".
- National Geographic Kids UK/IE, Seahorse facts (the article read verbatim; the comments after it only summarised): same sentences on the pouch and the tail; "tiny fish".
- IFAW, Seahorses (loaded fully, no date): "use their prehensile tail to grip onto seagrasses ... to try and prevent this" (being swept away); "an unusual type of fish"; "swim slowly, in an upright position". It puts the pouch "at the base of a male seahorse's tail ... on the front side of his body" (the other four: front / abdomen); the film says "on his tummy" and draws it on his front.
- EBSCO Research Starters, Seahorses (loaded fully; 2023): "a brood pouch on its abdomen"; tail "grasping vegetation or coral"; "swim upright".
Said on screen: a daddy seahorse has a pouch on his tummy, the eggs stay in it and then the babies come out; a seahorse holds on to seagrass with its curly tail so it does not drift away; a seahorse is a fish that swims standing up.
NOT said: how many babies (five are shown, never said to be the number), how long the eggs stay, how long the birth takes (the sources disagree: minutes, 12 hours, two days), what seahorses eat, that the daddy looks after the babies afterwards.
Drawn from the sources: upright body, horse-like head with a long snout, back fin, curly tail round a seagrass blade, a round pouch on his front. Drawn as cartoon choices, not read today: the orange colour, the eye, smile, cheeks and crown bumps, the body rings.

## New files
`studio/cartoon/episodes/za_ep43.py`, `studio/cartoon/art_za_ep43.py` (places "seagrass" / "seagrass_eve": a split view with a seagrass meadow and Milo's rock; props seahorse, babies, ball, bubbles, seagrassboard, fishcard, ripplehold (not used)), `studio/cartoon/score_za_ep43.py` (hook music: a copy of score_za_ep42 with seed 43, the same checked tune notes as SING_PLAY). Places reused as they are: art_za_ep13 shore, art_za_ep24 rainbowreef / sandy_sea (reef fish), zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep43.jpg` (DADDY?!: the seahorse with the round tummy on his blade, Tula looking; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass on the first run and after every fix. 350.4 s (two intros 30.0 s), 665/665 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, no stretch over 6 s (longest 4.8 s), 15 questions, 6 places (seagrass, shore, rainbowreef, sandy_sea, seagrass_eve, zoo_eve).
- Phonemize check (kokoro tokenizer): seahorse sˈiːhɔːɹs, seahorses sˈiːhɔːɹsᵻz, seagrass sˈiːɡɹæs, pouch pˈaʊtʃ, munching mˈʌntʃɪŋ. How they sound was not heard.
- `listen.py --episode` before the render: key C (fit .96), no click, no silence, tempo heard 95.2, no tone outside the key; CLASH lines only the bed's E4 over F2 (117.4, 137.4, 187.4, 217.4, 287.4, 297.4 s) and one E4 + F4 at 28.67 s (0.35 s, the first intro's last chord against the bed as the goal shot starts; not a tune shot). None in the hook (0-14.1 s) or the tune shots (268.4-278.8, 311.6-316.9 s). Picture looked at (studio/listen/out/za_ep43_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure): r1 start (+0.08 s), middle and end of every shot; r2 +0.08 s, +1 s, middle and end of every shot; r3 the changed shots at +0.08 s, +1 s, middle, end -1.2 s, end. Sheets in studio/cartoon/out/za_ep43/look/ (s1_*, s2_*, s3_*); a first sheet of the new art alone (art.png).
- Render 1 of 1 (4K, tmux, about 7:49-8:28 PM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 5.8 s); MARK yes; BOOKENDS yes (beginning and end); corner sheet (look/corner_render.jpg) looked at: sky, sun, water line and the corners of answer signs pass under the mark; no word and no face.
- 173 frames of the render looked at (look/fin1_sheet00-11.jpg: first and last frame, 0.4 s in, middle and end of every shot, 1 s before the end of every question, count, copy-me, rhyme and tune shot): every answer reveal shows the check on the right sign (ROUND, TOP, WAITING, UP, SAD, DADDY, POUCH, TAIL, FISH, QUIET, TAIL); the five babies come out of the pouch and are counted 1-5; the rhyme shot and both tune shots as planned; both intros enter on a cut (no blue disc seen); the film ends on the logo with the whole cast.
- listen.py on the render: -15.4 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .94); picture looked at (out/za_ep43/za_ep43_listen.png): no hole in the level, also not before the closing intro (about 334.7 s). With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png): the word and the seahorse read. First version had the word on the seahorse's crown: moved to open water, seahorse made bigger.
- AV1 encode (tmux, about 8:33-8:58 PM): cartoon/za_ep43.mp4, 350.4 s, about 83 MB: --check4k 3840x2160, pace 0 over 8 s (longest 6.5 s), MARK yes, BOOKENDS yes; corner sheet (look/corner.jpg) the same as the render's. 57 frames of the AV1 file looked at (look/fin2_sheet0-2.jpg: end of every shot, 1 s before the end of every question, count, rhyme and tune shot, first and last frame): as in the render, nothing new.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep43.png looked at). Hashtags `#TheAnimatedZoo #Seahorse #SeaTurtle #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep43.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Defects found and fixed (all in the stills, before the render)
- r1: Milo cut at the frame top in the ball shots and the goodbye; BOB, BOB! and A BALL? on the ball / Tula; the babies too small (a few px tall at story size) and swimming out over the daddy's own head (BABY_AT moved left and down, babies 1.6x bigger); the daddy cut at the right edge in Tula's close-ups (cameras wider and moved right); Tula at x 780 too close to the daddy (now 620); the bubbles too small to read (1.8x, lower rise); the pouch-board and fish-card props cut at the bottom; words over Tula's shell in the "wait" and "bob" copy-me shots; the low-moment pills over Tula.
- r2: TOP/BOTTOM signs on the ball (camera higher); "YOUR TURN!" on the seahorse's crown (moved right); the closing rhyme's pills over the babies (moved left).

## Seen in the finished file and left
- In the shot "a big snack?" the little reef fish swim behind and around Tula's head for a moment (73.8-80 s); readable.
- In "Tula waits next to him" the WAIT... word sits close to the top of the babies' empty space (no babies yet); nothing covered.
- pace_check's SAME SHOT line (cuts and camera moves only) reads 8 stretches over 8 s (106 s); the gate (any visual change) passes, longest 5.8 s.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only; the phonemize check reads symbols).
- The NG Kids page was the reader's stored copy (Dec 6 2026); the three facts said on screen each stand on at least three pages loaded today.
- The seahorse's colours and face are cartoon choices, not read at a source.
- review.py's own notes: "no song/lesson spec found to check the words", "no --job given" (as for every cartoon).
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep43.mp4: AV1 4K (3840x2160), 350.4 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 14 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep43.jpg (DADDY?!), seconds 350.4.
