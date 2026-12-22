# za_ep73 "Who Is Singing Under the Ice?" (cartoon adventure, Arctic week: Poppy, Milo and a beluga whale)

Claimed and built Dec 22 2026, about 3:45 PM - 5:20 PM ET, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfUqF2FgZjfWv8zM9Kn). The run started about 26 minutes late.
The container came with a full clone (49 GB, 12 GB free). It was NOT replaced by the light clone this time: the build ran in it (9.4 GB free at the end); `git add --sparse` was not needed.

Slot: 2026-12-25 1:30 PM ET. File cartoon/za_ep73.mp4 (AV1, 3840x2160, 342.2 s, 81 MB). Thumbnail brand/zoo/thumb_za_ep73.jpg ("LA LA LA!"). Status: to_upload.

## The story (FLOW)
Frame one: the white beluga herself, gliding under the blue ice, notes rising ("Who is singing under the ice?"). Goal: a song comes out of a little round hole beside Poppy's hill and Poppy wants to sing with whoever is down there. Obstacle 1 (cannot see): the ice is as thick as a wall, only a pale shadow slides by. Obstacle 2 (too noisy): with every stamp of her paws the song gets quieter and stops. Obstacle 3 (too quick): the singer swims from hole to hole; a hole far ahead, a hole far behind. Low moment by the first hole ("maybe my voice is too growly", sad, no crying). Poppy's own idea: she heard it best before she stamped, so she stays still and says her little rhyme softly. Up comes a white, smiling head. Facts shown as they are said. The beluga copies Poppy's tune: the tune on instruments (no voice on notes). Evening callback: beside Poppy's hill the hole sings again, just like this morning, and two heads pop up, one white, one small and grey. Quiz, goodbye, like-and-subscribe, the main intro.
Quiz (quiz.pick, 3 questions): WHITE or GREEN (left), PINK or GREY (right), PUMPKIN or MELON (right).
The beluga has no voice and no sound effect: her song is drawn as notes; the only music is the instruments' tune and the bed.

## Facts
Read at the source Dec 22 2026 about 3:50-4:10 PM ET through the session's page reader (quotes in the episode file's docstring): World Wildlife Fund (Beluga), WWF-Canada (Listen to the canaries of the sea), National Geographic Kids (Beluga whale, stored copy Dec 20), Ocean Conservancy (Facts About Beluga Whales), Discover Wildlife (Beluga whale guide), Smithsonian Ocean (Baby Beluga, stored copy Dec 21), The Canadian Encyclopedia (Beluga whale), Alaska Department of Fish and Game (Beluga whale PDF, stored copy Dec 22). NOAA Fisheries' beluga page and Wikipedia could NOT be read and are not used. dosits.org was only partly read (a summary, not verbatim) and is not used.
Said: canaries of the sea, because they sing so much (chirp, whistle, click, squeal); she breathes through a little hole on top of her head and came up for air; grown-ups white, babies born grey, turning white as they grow up; the round forehead is called a melon and changes shape as she sings; she can nod her head and turn it from side to side; belugas can copy sounds they hear (National Geographic Kids only); belugas live in groups called pods; cracks and holes in the sea ice (ADFG: "leads or cracks in the sea ice").
Not said on purpose: "no back fin" (the pages do not agree: "There is no dorsal fin" / "reduced to a low ridge"; the drawing has a smooth back); how long a beluga holds its breath; swimming backwards; predators. Three pages read today name polar bears among the beluga's predators: the story never shows or says it (Poppy only listens, waits and sings; the pairing is the build plan's premise).
The story's own, said by no page: that the song is heard through a hole in the ice, that stamping makes it stop, that the beluga brings her calf.

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 799/799 words placed, all cuts on the half-beat, songs 7/7 on a beat, 342.2 s with the two intros (312 s of its own), 0 lines from earlier episodes.
- listen.py --episode before the render, picture looked at: no clicks, no silences, C major (fit .96). CLASH lines at 287.4 s and 297.4 s (the lesson bed's E4 + F2, quiz shots); none inside the tune (220.6-230.6 s). (Run on the first plan, before two shots were added; the tune was not changed after it.)
- Stills (16:9): r1 (end of every shot), r2 (end and middle of every shot), r3 (end of every shot) in out/za_ep73/look. Fixed after looking: the front-view beluga's mouth (a big ring, redrawn as a short jaw line), words on Milo (GOOD MORNING, STAMP, LA LA LEE in the tune), words on Poppy's back and ear (close-ups moved, rhyme words), CHIRP / WHISTLE / CLICK on the beluga's face (moved to the right), the notes under the watermark corner in that shot (moved), GREY on the calf, HELLO over WOBBLE, a white shadow on white snow (now pale blue), Poppy walking backwards to the hole behind her (the shot was cut in two, Poppy turned round), the calf missing from the shot where Poppy greets it (wider camera), Milo landing on Poppy's back.
- Render 1 (final, EXIT 0, about 37 min): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s; SAME SHOT 27%, informational); MARK yes; corner sheet look/corner.jpg looked at (sky, ice, a note beside the mark at 0:05, Milo's crest below it at 0:35; no face or word under the mark); BOOKENDS yes at both ends; 149 frames looked at (look/fin_0..3: start, middle and end of every shot, plus the reveal of each quiz question): all three reveals show the tick on the right sign; the rhyme and tune shots looked at.
- listen.py on the file, picture looked at: no clicks, no silences, -15.4 LUFS, true peak -1.3 dB, no clipping, C major (fit .97).
- AV1 encode (EXIT 0): --check4k 3840x2160, MARK yes, BOOKENDS yes; 24 frames of it looked at (look/av1.jpg).
- Thumbnail looked at full size and at 168x94: one big smiling white beluga singing up through a hole in the ice, two notes, "LA LA LA!" (thumb.py: none of the title's words). First version had a note behind the words and one cut at the edge: fixed.
- review.py PASS (no spec to check words against); contact sheet studio/zoo3d/finished/review_za_ep73.png looked at.
- hashtags.py --check OK: #TheAnimatedZoo #BelugaWhale #Whales #ArcticAnimals #KidsCartoon #KidsLearning. Description: no '<' '>', no "AI", no "subscribe", the fact-check line, the sources.
- upload_guard.py cartoon/za_ep73.mp4: OK TO UPLOAD; --audit 0 failures. (Its 24-hour count read 0 of 20 "by the commit log" in this clone; not deepened, this run uploads nothing.)

## Not checked
- Nobody has HEARD the voices, the pronunciation ("beluga", "canaries", "melon") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new drawings: the beluga (front view in her hole, side view, the grey calf), the notes.
- Frames were looked at three moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- PLAYBOOK.md's Cartoon section and docs/IMPROVE.md were NOT read this run, and the docs/cartoon bible only through the earlier episodes' sheets: CLAUDE.md, docs/CARTOON_RUN.md, quiz.py, za_ep72's run note and episode, za_ep68 / zc_ep59 (Arctic models) were.
- zc_ep59 "How Does a Seal Breathe Under the Ice?" (scheduled Dec 24) also shows Poppy and an animal at a hole in the ice: the stories and animals differ, the setting is alike. Not the same day (guard OK).

## Defects found (for docs/IMPROVE.md)
- (za_ep73) A backwards `walk` does not turn the actor: Poppy walked backwards. Cut the shot and flip the actor. FIXED before the render.
- (za_ep73) Words at x .3 land on a subject that the camera puts left of centre (hole close-ups): check which side is free. FIXED.
- (za_ep73) LEFT: at 2:05 Milo flies in from the top left, close beside the watermark, his crest cut by the frame top for a moment; the white beluga and white Poppy on white snow are carried only by their outlines; the pale shadow under the ice (0:50) is faint; the iris transition's disc (old open defect).
- process: the scheduled task's repository setup again made a full 49 GB clone; this run worked in it instead of re-cloning.
