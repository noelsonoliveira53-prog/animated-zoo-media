# za_ep67 "Who Has Five Arms on the Sea Floor?" (cartoon adventure, Ocean week: Tula, Milo and a sea star)

Claimed and WRITTEN Dec 19 2026 3:36-3:58 PM ET by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfZABfH6tC4wWEZr3Ah): episode file, art file (the sea star, its trail, the tube-feet board, the fish, the places), facts read at the source, plan check, stills. That build left no run note and no commit after 3:58 PM.
FINISHED Dec 19 2026 about 7:50-9:35 PM ET by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfVnEUUyeeN64ZMo6i5): `upload_guard.py --next adventure` listed za_ep67 under "unfinished_first", with nothing in the commit log for almost 4 hours, so this build took it over instead of starting za_ep68 (the takeover was committed and pushed at once, 7:52 PM). The container came with a full clone of main already in place (22 GB .git, not sparse); it was used as it was, with nothing deleted.

Slot: 2026-12-22 1:30 PM ET. Status: to_upload. File cartoon/za_ep67.mp4 (AV1, 84.7 MB, 353.5 s, 3840x2160). Thumbnail brand/zoo/thumb_za_ep67.jpg ("A STAR?").

## The story (FLOW)
Frame one: the sea star itself creeping across the sand with a trail of tiny dots behind it, and Tula swimming in ("Who has five arms on the sea floor?"). Tula thinks the star fell out of the sky and wants to carry it home (goal). Obstacle 1: it cannot tell her (it says nothing and doesn't twinkle). Obstacle 2: it's gone when she comes back with Milo. Obstacle 3: her flippers stir up the sand and the water turns cloudy. Low moment: "I never even said goodbye" (sad, no crying). Solution: she floats slow and still, the water clears, a trail of dots shows the way to a big rock, and the star is climbing it. Facts shown as they're said: a sea star; most have five arms (counted 1-5 on the arms); rows of tiny tube feet under each arm, hundreds of them; each tip holds on like a little sucker; not a fish (no fins, scales or gills). Tula SAYS the rhyme, then the tune plays on instruments. Night: sky stars above, a sea star below (the callback). Then the quiz, the goodbye, the like-and-subscribe line and the main intro.
Quiz (quiz.pick, seeded by the id), 3 questions: tube feet or roller skates (right sign on the RIGHT); trail of dots or shouted (on the LEFT); slowly or fast (on the RIGHT).

## Facts
Read at the source Dec 19 2026 about 3:50 PM ET by the 3:07 PM build (quotes in the episode file's docstring): NOAA National Ocean Service, National Geographic Kids, National Geographic, Smithsonian Ocean, National Aquarium, Ocean Conservancy, AMNH OLogy. Three of these were the page reader's stored copies of Dec 18-19. This build did NOT read them again: they were read on the same day, which is what the rule asks for.

## Checks (this build)
- Plan check (`toon.py za_ep67 --plan`, FLOW gate included): exit 0, no fails, 0 lines copied from earlier episodes, 803/803 words placed, 49/49 cuts on the half-beat, songs 7/7 entering on a beat, longest stretch without change 5.4 s. Run again after the one fix below: still no fails.
- Stills of every shot (51, 16:9) looked at (out/za_ep67/look/L0-L4.jpg). One fix: in "back they hurry: only a shell", Milo's crest was almost touching the frame top at the end of the push-in. His flight line was lowered from y 260 to 290; the still taken again shows him whole with room above (look/fix13.png). Looked at and left as they are: the tube-feet close-up (the magnifier circle is cut at the top and bottom, but the whole row of feet and their sucker tips is in view); the GILLS word close above Tula's head (it doesn't touch).
- `listen.py --episode za_ep67` before rendering, picture looked at: no clicks, no silences, key C major (fit .96), no out-of-key pitches. Four CLASH lines, none inside the tune shot (246.25-256.25 s): E4 + F2 at 37.4, 97.4 and 317.4 s (the lesson bed's known E over F) and B4 + C6 for 0.26 s at 293.6 s (the bed's G bar ringing into C, as logged for gc_ep16).
- Render (4K, tmux, about 7:57-8:46 PM ET): EXIT 0. Render log: "GSAP target not found" only for the engine's own cloud ids (#sNc1,#sNc2) and #sN_milo-neck; none of this episode's prop ids.
- On the render: --check4k 3840x2160; pace_check --max 8: 0 stretches over 8 s (longest 7.2 s). The informational SAME SHOT figure is 18 stretches over 8 s (52%, much higher than za_ep66's 6%): many shots hold one framing for 8-17 s with the actors moving inside it. Not a gate; noted.
- MARK yes; corner sheet looked at (look/corner.jpg): sky, water, the rock's edge, the board's border and night stars pass under the mark; no face, word or sign. BOOKENDS yes (beginning and end).
- 100 frames of the render looked at (look/fin_0-6.jpg: the middle and end of every shot), including all three quiz questions and reveals (both signs on screen, then the tick on the right one with the wrong one gone), the rhyme shot and the tune shot. No word on a face or the watermark, nobody cut by the frame, nobody inside anyone else.
- listen.py on the file, picture looked at: no clicks, no silences, LUFS -15.3, true peak -1.3 dB, no clipping, key C major (fit .92), and no speech inside the tune shot.
- AV1 encode (about 8:58-9:16 PM ET; no git pull while it ran): --check4k 3840x2160, MARK yes, BOOKENDS yes. 23 frames of it looked at (the first 8 s, obstacles, boards, the tune, night, the three quiz reveals, the goodbye, the closing logo).
- Thumbnail looked at full size and at 168x94 (look/th_small.png): one big orange sea star with Tula's head at the side and "A STAR?", which reads at that size; none of the title's words.
- review.py PASS; contact sheet studio/zoo3d/finished/review_za_ep67.png looked at.
- Hashtags: #TheAnimatedZoo #SeaStar #Starfish #OceanAnimals #KidsCartoon #KidsLearning (hashtags.py --check OK).
- upload_guard.py cartoon/za_ep67.mp4: OK TO UPLOAD (10 of 20 uploads in the last 24 h by the commit log).

## Not checked
- Nobody has HEARD the voices, the pronunciation or the tune. listen.py measures; it does not hear.
- The owner has not seen the new sea star drawing, the trail or the tube-feet board.
- Frames were looked at two moments per shot, not every frame; the iris wipes were seen only around 189 s (frame by frame, 12 fps).
- No 9:16 stills: an adventure has no Shorts.

## Defects found (for docs/IMPROVE.md)
- (za_ep67) A flying actor at y 260 in a WIDE split view with a push-in (cam2) ends with the crest at the frame top. FIXED before render (y 290); look at the still at the END of a push-in.
- (za_ep67) LEFT, engine (already OPEN): the iris transition's blue-and-yellow disc covers the whole frame for about 0.2 s (whole wipe about 0.5 s) at the iris cuts, e.g. 3:09 into the tube-feet board and 2:35.
- (za_ep67) LEFT: the tube-feet close-up ("holds on like a little sucker") cuts the magnifier circle at the top and bottom, with the board's edge and grid paper at the right; it reads as a close-up.
- (process) The 3:07 PM build stopped after "written, plan check passes, stills looked at" with no run note: a build that has to stop should write its run note before its last push, so the next build knows where it stopped.
- (process) pace_check.py takes the file as its FIRST argument: `pace_check.py --max 8 <file>` crashes (IndexError); `pace_check.py <file> --max 8` works.
