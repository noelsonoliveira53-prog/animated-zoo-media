# za_ep69 "Who Flutters Round the Lantern at Night?" (cartoon adventure, Night forest week: Hazel, Milo and a moth)

Claimed and built Dec 20 2026, about 7:30-10:20 PM ET, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfXtWoPp3BFR4j2QSEe).
The container came with a full clone of main already in place (not sparse); it was used as it was.

Slot: 2026-12-24 5:30 AM ET. Status: to_upload. File cartoon/za_ep69.mp4 (AV1, 89 MB, 3840x2160, 376.6 s). Thumbnail brand/zoo/thumb_za_ep69.jpg ("SO SOFT!").

## The story (FLOW)
Frame one: the moth itself, big, whirling round Hazel's lantern ("Who flutters round the lantern at night?"). Goal: Hazel wants to see its face. Obstacle 1 (too quick): Hazel's head goes round until she wobbles; Milo flies beside it and sees a brown blur. Obstacle 2 (it vanishes): it lands on the big old tree and there is only bark, until one piece of bark has two feelers. Obstacle 3 (the lantern itself): a bright lamp looks like the sky and muddles it, so Hazel kindly puts her light out, and it flies off. Low moment: "I never saw its face" (sad, no crying; Milo sits close). In the dark her nose finds a sweet smell; pale flowers open under the moon; her own idea: sit still and let it come. The moth lands, uncurls its tongue, drinks, and there is its face. Hazel SAYS the rhyme, then the tune on instruments. Callback: the lantern stays dark and the moth sits on top of it. Then the quiz, the goodbye, the like-and-subscribe line and the main intro.
Quiz (quiz.pick, seeded by the id), 2 questions: scales or buttons (right sign RIGHT); bark or bananas (LEFT).
Changed from the premise: the lantern goes out because it muddles the moth (Hazel's kindness), and the moth is seen drinking before its name is said.

## Facts
Read at the source Dec 20 2026 about 7:45 PM ET through the session's page reader (quotes in the episode file's docstring; several were the reader's stored copies, the oldest of Oct 28 2026): Library of Congress, BioKIDS, Missouri MDC (two pages), Smithsonian, National Aquarium, US Forest Service, National Park Service, US Fish and Wildlife Service, Imperial College London (2024 study: insects take a lamp for the sky).
Not said on purpose: any species name, tongue lengths, that moths are "attracted" to light (MDC says so, the 2024 study says otherwise), that all moths drink. MDC says moths rest on bark by DAY; the story's moth lands on bark at night, and the narration only says it looks like bark when it sits still.
The moth is a cartoon mix (feathery feelers AND a long tongue AND bark wings are each sourced, but not for one species).

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 0 lines copied from earlier episodes, 867/867 words placed, 54/54 cuts on the half-beat, songs 7/7 on a beat, 376.6 s with the two intros (30 s). The place count is met with the intro's two places: the story itself uses the log, the big tree, the night forest, the moonlit clearing, the zoo gate at sunset and one picture board.
- `listen.py --episode za_ep69` before each render, picture looked at before render 1: no clicks, no silences, C major (fit .97). Four CLASH lines, none inside the tune shot (277.5-287.5 s): E4 + F4 at 28.67 s (inside the main intro), E4 + F2 at 317.4, 327.4 and 327.8 s (the lesson bed's known one).
- Stills of every shot (start, a third, two thirds, end) in rounds r1-r3, single shots again in r4 and r5. Fixed after looking: words on the lantern, the moth, Milo and Hazel in about 20 shots; Milo in the lantern's way in 3 shots; flowers' smell lines on a flower; the scales board's magnifier ring off the wing; the moth popping in inside the frame in 2 shots.
- Render 1 (EXIT 0) failed the pace check: 8.8 s without a change at 1:02 (Milo flying round with the moth). That shot was split into two cameras, two words were moved, and the whole film rendered again.
- Render 2 (EXIT 0, 9:35 PM): --check4k 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 7.5 s); informational SAME SHOT figure 11 stretches over 8 s (30%). MARK yes; corner sheet looked at. BOOKENDS yes at both ends.
- 117 frames of render 2 looked at (look/fin_0-7.jpg: the middle and end of every shot, the first seconds), both quiz questions and reveals (both signs, then the tick on the right one), the rhyme shot and the tune shot included.
- listen.py on the file, picture looked at: no clicks, no silences, -15.4 LUFS, true peak -1.3 dB, no clipping, C major (fit .96).
- AV1 encode: --check4k, MARK and BOOKENDS yes; 26 frames of it looked at. review.py PASS, contact sheet looked at (it notes it had no spec to check words against).
- Thumbnail looked at full size and at 168x94: one furry moth beside the glowing lantern; none of the title's words.
- hashtags.py --check OK; upload_guard.py: OK TO UPLOAD (10 of 20 uploads in the last 24 h by the commit log); --audit 0 failures.

## Not checked
- Nobody has HEARD the voices, the pronunciation or the tune. listen.py measures; it does not hear.
- The owner has not seen the new moth, lantern, night flowers or scales board.
- Frames were looked at two moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- PLAYBOOK.md's long Cartoon section and all of docs/IMPROVE.md were not read end to end: the newest IMPROVE entries, CLAUDE.md, docs/CARTOON_RUN.md and the last two run notes were.

## Defects found (for docs/IMPROVE.md)
- (za_ep69) A shot where only small things move (a moth circling, Milo flying) reads as 8+ s without a change even with a slow push-in and two words: the plan check cannot see it. Keep such a shot under 7 s or cut to a second camera. FIXED (render 2).
- (za_ep69) A prop that stands in the middle of the picture (the lantern) leaves only the far left and the far right for words: plan the word places round it first. FIXED before render.
- (za_ep69) LEFT: the moth's wing tip touches the frame top at the end of the tongue close-up (3:47).
- (za_ep69) LEFT: the BANANAS sign touches the thinking dots (5:38); long sign words do that in the engine's sign places.
- (za_ep69) LEFT: captions run over the scales board's lower edge (4:06-4:10), as in earlier board shots.
- (za_ep69) LEFT, engine (already OPEN): the iris transition's blue-and-yellow disc over the picture for a moment at the iris cuts (4:45 on the corner sheet).
