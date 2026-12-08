# za_ep42 "Who Has a Long Swirly Tooth in the Sea?" (cartoon adventure, Arctic week: Poppy the polar bear cub and a narwhal) - run note

Built Dec 8 2026, about 3:10 PM - 6:15 PM ET by the session's clock, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfWqMmX9KppcCvoXaqb).
Slot: Dec 11 2026, 5:30 AM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit ae0c77b.
Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup note: the session started with a checkout already in /home/claude/animated-zoo-media (12 GB .git, shallow, detached at an older commit, clean). It was not cloned again: `git checkout main`, fast-forward to origin/main, the run's sparse-checkout patterns applied (`--no-cone`, no .mp4 except cartoon/zintro.mp4), `git fetch --deepen=60`. About 45 GB free. setup.sh: setup ok; hyperframes and the Python modules were there. `upload_guard.py --audit` at the start: 254 live videos, 0 failures.

## Story and facts
Poppy (art2 bear, voice af_jessica as in za_ep39), Milo, a narwhal (NEW drawing, no voice). Hook at 0 s on the tusk sticking out of the sea beside the ice edge: "Who has a long, swirly tooth in the sea? Look! Something long, and swirly, in the water! Whose is it?"; question "Is it long, or short?". Goal: Poppy wants to know whose it is; the swirls are counted (1-5). Obstacle 1: an icicle? Icicles hang down from the wall of ice and stay; the spike points up and moves; they go closer and it slips under. Obstacle 2: a stick floating by? A stick floats flat, the spike stands up tall; Milo flies closer, gone again. Obstacle 3: a fish? A little fish jumps and is gone; the spike is long and thin; Poppy hurries along the ice, gone again (counted: three times). Low moment: Poppy a little sad, Milo stays. Solution (Poppy's own idea): every time they come close it goes away, so she lies still at the edge and waits; the spike comes closer, the narwhal comes up (seen from the side through the water, then beside the ice); Milo tells her the tusk is a tooth. Three fact boards with questions and a copy-me; evening ending; rhyme said by Poppy, tune on instruments, recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: stand up tall with arms up; keep still and wait; draw a swirl in the air. Nobody is hurt, lost, crying or trapped; nobody touches or chases the narwhal; the tusk never points at anybody.

Facts read at the source today, about 3:25-3:30 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- NOAA Ocean Explorer, narwhal ocean fact (loaded): "toothed whale that is only found in Arctic waters"; "a single long, straight tooth (or tusk)"; "grows in a counterclockwise spiral"; "black and white mottled skin pattern and are white underneath".
- WWF, Unicorn of the Sea: Narwhal Facts (the reader's stored copy, retrieval date unknown): "an enlarged tooth"; "spiraled tusk"; "Arctic waters of Canada, Greenland, Norway, and Russia"; "adults are a mottled gray".
- Ocean Conservancy, What Exactly IS a Narwhal Tusk? (loaded; a 2019 article): "an overgrown spiralized tooth"; "Arctic Ocean".
- University of Alaska Fairbanks Geophysical Institute, The Twists of the Narwhal's Horn (loaded; a 1988 article): "modified teeth"; "a continued solid spiral"; "high Arctic waters".
Said on screen: a narwhal's long tusk is a tooth; the tusk grows in a spiral; narwhals are whales and live in the cold Arctic sea.
TAKEN OUT: the theme's "a tooth that grows out through its lip": no page read today says "lip" (NOAA says "out of the upper left jaw"); the film says only that the tusk is a tooth. Not said: which narwhals have a tusk, its length, what it is for, food, breathing.
Drawn from the sources: grey back with darker spots, white underside, one straight cream tusk with slanted grooves. Drawn from general knowledge, not read today: flippers, tail flukes, eye, smile; no back fin is drawn (no page read today names one either way). The narwhal holding its tusk up out of the water beside the ice, and coming back in the evening, is the story's.

## New files
`studio/cartoon/episodes/za_ep42.py`, `studio/cartoon/art_za_ep42.py` (place "icewall" = art_za_ep34's ice edge + a wall of ice; props narwhal, narup, tuskbig, icicles, stick, fish, tooth, swirlarrow, seacard, tusk_thumb), `studio/cartoon/score_za_ep42.py` (hook music, a copy of score_za_ep41 with seed 42). Places reused as they are: art_za_ep34 iceedge / iceedge_eve, art_zc_ep27 arctic_sea, art2 arctic, zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep42.jpg` (UNICORN?!: the tusk out of the water, Poppy looking; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass on the first run and after every fix. 356.6 s (two intros 30.0 s), 710/710 words placed, 57/57 cuts on the half-beat, 8/8 songs on a beat, no suspect word, no stretch over 6 s, 15 questions, 6 places (iceedge, icewall, arctic, arctic_sea, iceedge_eve, zoo_eve).
- Phonemize check (kokoro tokenizer): narwhal nˈɑːɹwəl, tusk tˈʌsk, icicle ˈaɪsɪkəl, Arctic ˈɑːɹktɪk. How they sound was not heard.
- `listen.py --episode` before the render (run again after the last script change): key C (fit .96), no click, no silence, tempo heard 95.3; CLASH lines only the bed's E4 over F2/F4 (107.4, 157.4, 177.4, 207.4, 237.4, 297.4 s among them); none in the hook (0-13.4 s) or the tune shots (275.6-286.2, 318.8-324.4 s). Picture looked at (studio/listen/out/za_ep42_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure): r1 start (+1 s), middle and end of every shot; r2 start (+0.08 s), middle, end of every shot; r3-r5 the changed shots at +0.08 s, +1 s, middle, end -1.2 s, end. Sheets in studio/cartoon/out/za_ep42/look/ (s1_* .. s5_*); a first sheet of the new art alone (art.png).
- Render 1 of 1 (4K, tmux, about 3:40-4:40 PM): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.5 s); MARK yes; BOOKENDS yes (beginning and end); corner sheet (look/corner_render.jpg) looked at: sky, clouds, the ice wall's top, corners of answer signs, Milo's crest once (1:05); no word and no face under the mark.
- 158 frames of the render looked at (look/fin1_sheet0-9.jpg: first and last frame, middle and end of every shot, 0.4 s in, middle and 1 s before the end of every question, copy-me, count, rhyme and tune shot): every answer reveal shows the check on the right sign (LONG, DOWN, WATER, SAD, NARWHAL, TOOTH, SWIRLY, SEA, STILL, TOOTH); the rhyme shot and both tune shots as planned; the film ends on the logo with the whole cast; both intros enter on a cut (no blue disc seen).
- listen.py on the render: -15.4 LUFS, true peak -1.3 dB, no clicks, no silences, key C (fit .95); picture looked at (out/za_ep42/za_ep42_listen.png): no hole in the level. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png): the word and the tusk read.
- AV1 encode (tmux, about 4:50-5:22 PM): cartoon/za_ep42.mp4, 356.6 s, about 81 MB: --check4k 3840x2160, pace 0 over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes; corner sheet (look/corner.jpg) the same as the render's. 73 frames of the AV1 file looked at (look/fin2_sheet0-4.jpg: end of every shot, middle of every question, rhyme and tune shot, first and last frame): as in the render, nothing new.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep42.png looked at). Hashtags `#TheAnimatedZoo #Narwhal #PolarBear #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep42.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Final file
- cartoon/za_ep42.mp4: AV1 4K (3840x2160), 356.6 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 11 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep42.jpg (UNICORN?!), seconds 356.6.

## Defects found and fixed (all in the stills, before the render)
- r1: the tusk drawn too thin to read as swirly at story size (base 40 -> 54). Words on Milo, on Poppy or across the tusk in about fifteen shots (WHO?, WHOSE IS IT?, POPPY, A SWIRLY SPIKE!, UP!, IT MOVES!, TALL!, NOT A STICK!, ARMS UP!, LONG!, NOT A FISH!, A NARWHAL!, the three NOT pills, the closing rhyme's pills and FRIENDS! on the caption band); Milo flying across the tusk or cut at the frame edge (goal, icicle, closer, tune shots); the tusk under an answer sign (LONG/SHORT, NARWHAL/SEAL, STILL/SPLASHING: the narwhal lower in the water and the camera moved; the last question became "Did Poppy keep still, or did she run?" with STILL / RUN, a short right sign); the icicles under the DOWN sign (camera wider); the swirls counted from the thick end (now tip to base, left to right, numbers under each groove); the narwhal's tusk tip out of the frame top in the reveal and evening shots (cameras higher and wider, the narwhal 30-60 lower).
- r2-r5: Milo on Poppy's head in the "a little closer" shot and cut at the top in the copy-me (he hops instead of flying up); CLOSER... on Milo; Milo behind the tusk when he flies closer (he stops left of it).

## Seen in the finished file and left
- Milo's crest touches the frame top and he is near the left edge in "it slips under the water" (67-70 s); his crest is under the watermark's row at 1:05 (the top of the frame, not the mark's letters).
- The pill A HEAD! sits on the see-through water in the side view (190-192 s); readable.
- The narwhal is drawn smaller on the "narwhal or seal" and "still or run" question shots (lower in the water, so the tusk clears the signs) than in the shots around them.
- Captions write "grey" (British), as za_ep39 wrote "colour"; no "color/colour" word is in this film's captions.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only; the phonemize check reads symbols).
- The WWF page was a stored copy of unknown date; the three facts said on screen each stand on at least one page loaded today.
- Flippers, flukes, eye and the missing back fin are from general knowledge, not read today.
- pace_check's SAME SHOT line (cuts and camera moves only) reads 11 stretches over 8 s (longest 13.0 s); the gate (any visual change) passes, longest 7.5 s.
- review.py's own notes: "no song/lesson spec found to check the words", "no --job given" (as for every cartoon).
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.
