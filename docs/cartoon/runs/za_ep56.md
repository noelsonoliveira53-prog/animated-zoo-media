# za_ep56 "Who Is Hopping Across the Desert at Night?" (cartoon adventure, Desert week: Sandy the baby camel and the jerboa) - run note

Built Dec 14 2026, about 8:45 AM - 11:00 AM ET by the session's clock, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfXA4uKF15pXfDBX4Fd).
Slot: Dec 16 2026, 1:30 PM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a full 35 GB checkout (detached at origin/main, clean); it was deleted and the repo cloned light as the task says (5.7 GB with the checkout). setup.sh ok; hyperframes and the Python packages were there. 2 CPU cores. `upload_guard.py --audit` ran during the render (not at the very start): 309 live videos in the plans, 0 failures, 0 topic pairs.

## The claim
`upload_guard.py --next adventure` printed no title ("every THEMES title of this kind has a plan entry"). Five new adventure themes written into docs/cartoon/build_plan.py (one each: savanna "Whose Giant Egg Is by the Water Hole?" (ostrich), desert "Who Is Hopping Across the Desert at Night?" (jerboa), arctic "Who Has Branches on Its Head in the Snow?" (reindeer), ocean "Who Lives in the Wiggly Sea Garden?" (clownfish), night forest "Who Hangs Upside Down in the Night Forest?" (bat); jungle and farm were the two newest builds' themes). --next then gave the desert title, za_ep56, Dec 16 1:30 PM. Claimed in commit d2ddacbb.

## Story and facts
Model: za_ep52 (the newest Sandy / desert mystery: S(), _feet(), the hook score, the checked tune, the shot order). Every morning there are little footprints by Sandy's camp; who hops there at night? Guesses: a ball (Milo; round marks, no toes, cannot bounce by itself), the grasshopper on a bush (Sandy; too tiny), a bird like Milo (Milo sleeps in his nest at night, and the footprints come at night). Low moment: Sandy a little sad, Milo stays. Sandy's own idea: stay up tonight with Mama and watch, quiet and still. Sunset, then moon: a jerboa hops out. Three fact boards with questions, copy-me moves on the spot (hop with both feet, curl up tiny, be still, balance on one foot), the rhyme SAID by Sandy, the tune on instruments (za_ep33's checked notes, as in za_ep52), two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Nobody is hurt, lost, crying or trapped; Mama is beside Sandy all night; the jerboa is never chased or touched.
Changed from the premise: the footprints are drawn in pairs but "in twos" is not said (no page read describes the tracks); "not a little bird" became Milo's own guess.

Facts read at the source today, about 9:00-9:10 AM ET, by the session's page reader (quotes in the episode docstring): Animal Diversity Web, Jaculus jaculus (live); A-Z Animals, Jerboa (live); DesertUSA, The Jerboa (live); HowStuffWorks (stored copy, date unknown) and Wikipedia (stored copy of Dec 7) only as extra support; Audubon (live) had no line used; fws.gov loaded without its text.
Said on screen: a jerboa hops on its long back legs [ADW, AZ, DUSA]; jerboas come out at night when the desert is cool, and in the hot day a jerboa sleeps in a burrow under the sand [ADW, AZ, DUSA]; its long tail helps it balance [ADW, AZ, DUSA]; big ears and tiny arms (said by Milo) [AZ, DUSA].
NOT said: what it eats, jump distances, where on the map, the kangaroo comparison, footprint shape.

## New files
`studio/cartoon/episodes/za_ep56.py`, `studio/cartoon/art_za_ep56.py` (rig "jerboa"; props hoptrack, ball, balldent, hopper (bush with a grasshopper); boards hopboard, dayboard, tailboard; jerboa_thumb), `studio/cartoon/score_za_ep56.py` (a copy of score_za_ep52, the same checked tune). Places reused as they are: art_za_ep23 sandflat and rocky, art_za_ep27 hotdunes, cactusspot and dusk, art.py night (with its lantern), zoo_eve, paper boards; art_za_ep48 cactus, art_za_ep13 think_bulb. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep56.jpg` (BOING!: the jerboa mid-hop under the moon; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass. 371.6 s (two intros about 30 s), 702/702 words placed, 54/54 cuts on the half-beat, 8/8 songs on a beat, longest gap 4.5 s, nothing over 6 s, 15 questions.
- `listen.py --episode za_ep56` before the render: key C (fit .95), no click, no silence, tempo heard 95.3; CLASH lines only the bed's known E4 over F2 (27.4, 77.4, 127.4, 137.4, 177.4, 197.4, 237.4, 287.4 s) and the answer ding against the bed (B4 + C6 at 254.3 s, the tail-or-nose question); none in the hook or the tune shots (288.1-298.1, 332.5-337.5 s). Picture looked at.
- Stills (16:9; no Short from an adventure), all looked at (studio/cartoon/out/za_ep56/look/): end of every shot r1-r3, middle of every non-intro shot m1, start (+0.3 s) of every non-intro shot s1, fix rounds f1-f8.
- Render 1 (4K, tmux, about 9:13-10:00 AM ET) is the final render: --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s; SAME SHOT line 10 over 8 s, 33%, as in earlier adventures); MARK yes; BOOKENDS yes. Corner sheet looked at (look/corner1.jpg): sky, sun, dunes, sign corners, Milo's crest below the mark at 4:30; no word or face under the mark. 103 frames looked at (look/fin1_0-4.jpg: middle and 1 s before the end of every non-intro shot, one per intro shot, the last frame): every reveal on the right sign (LITTLE, NO, TINY, NIGHT, SAD, JERBOA, HOP, NIGHT, TAIL, WAIT, BACK), the rhyme and both tune shots as planned, the film ends on the logo with the whole cast.
- listen.py on the rendered file: -15.3 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, key C (fit .92). Picture looked at: even level; the known short dip where the first intro joins (about 28 s; OPEN engine item in IMPROVE, toon.mix_parts). listen.py measures, it does not hear.
- Thumbnail (thumb.py) looked at full size and at 168x94 (look/thumb_168.png).
- AV1 encode (tmux, about 10:08-10:30 AM ET): cartoon/za_ep56.mp4, 371.6 s, 88 MB: --check4k 3840x2160, pace_check 0 over 8 s (longest 6.8 s; SAME SHOT 11 over 8 s), MARK yes, BOOKENDS yes. Corner sheet of the AV1 file looked at (look/corner_av1.jpg): as the render's. 103 frames of the AV1 file looked at (look/av1_0-4.jpg): every reveal on the right sign, nothing new seen.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep56.png looked at). Hashtags `#TheAnimatedZoo #Jerboa #DesertAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep56.mp4`: OK TO UPLOAD; it printed 21 of 20 uploads in the last 24 hours by the commit log (the Dec 14 daily run's 17 plus others): the daily run must count again in Studio before uploading.
- After the render and the encode: the silent file, the HyperFrames artifacts and the work folder deleted.

## Defects found and fixed before the render
- Stills r1: footprints too small and faint to read (the hook's promise): pairs drawn about twice as big and darker, the hook camera closer; Mama camel cut by the left frame edge in every night shot and at sunset (moved right); Milo cut by the frame top in the day-or-night question; THE MOON! on Mama's head and Milo over Sandy's head in the arrival shot; the lantern glow right behind the jerboa's face in its close-ups (jerboa moved left); JERBOA sign over Mama's head (questions without Mama); ASLEEP! on the board's sun (sun moved); BALANCE! over the tail arrow.
- Stills r2 / f1: Milo over Sandy's head in the arrival shot (Milo left out of it) and in the walk under the moon; A JERBOA! on the jerboa's ear; the ball's round dents invisible and the footprints on the caption band (dents darker, camera moved).
- Middle stills / f2-f7: Milo under the NIGHT, FISH and RUN signs (Milo moved low beside the lantern), Milo over Sandy's head in the tune shot, the tune and closing-rhyme words on Milo or cut by the top (moved; the closing rhyme keeps one word), Milo cut at the right edge at the start of the recap question (camera moved).

## Seen in the finished file and left
- LET'S FIND OUT! and LET'S THINK! are small and tilted for their first moment (the word's entrance).
- At sunset (about 165-170 s) Milo flies in front of Sandy's neck.
- Milo stands in front of the lantern in the two recap/jerboa questions and at the goodbye; the lantern glow sits behind the jerboa in the walk and the tune shots.
- THE MOON!: the moon is mostly above the frame in that shot.
- The jerboa reads close to a long-eared mouse or little rabbit at a glance; its tuft is small in far views.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). phonemize was run for "jerboa" (dʒɜːbˈoʊə, jer-BOH-uh), "Boing!" (bˈɔɪŋ) and "grasshopper" (ɡɹˈæshɑːpɚ); they read as expected on paper.
- The new jerboa drawing, the grasshopper bush, the ball and the boards are a first look for the owner.
- The SAME SHOT line of pace_check (33-36%) is as high as recent adventures; the gate line passes.
- review.py's cartoon notes ("no song/lesson spec found", "no --job given") as for every cartoon.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep56.mp4: AV1 4K (3840x2160), 371.6 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 16 2026 1:30 PM, title "Who Is Hopping Across the Desert at Night?", description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep56.jpg (BOING!), seconds 371.6.
