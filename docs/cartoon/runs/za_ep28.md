# za_ep28 "Can Tumble Play Hide-and-Seek?" (cartoon adventure) - run note

Built Dec 3 2026, 8:48 AM - about 10:50 AM ET, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfXtkwXUKFgrXkEmMBJ).
Slot: Dec 4 2026, 1:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Status at the end: to_upload. Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a full (non-sparse) checkout of the repo already in place; the light re-clone the task asks for was refused by the session's permission check (it would have deleted that folder), so this run worked in that checkout after `git checkout main` and `git pull --rebase`. Disk stayed at 14 GB free.

## Story and facts
Savanna week, Tumble (art2 calf, voice am_puck as in za_ep21) and Milo. Hide-and-seek: the little bush is too small, the big rock is not wide enough, the little tree is too thin and short; low moment (Tumble a little sad, Milo stays); Tumble's own idea: he wades into the deep middle of the water hole until only his trunk tip shows, Milo cannot find him, then a fountain; Milo's turn to hide. Rhyme said by Tumble, tune on instruments (two `~` tune shots). Milo says "Only an elephant can hide like that, with a trunk!" so the water hiding is not presented as something for children to copy.
Facts read at the source today (pages quoted verbatim by the page reader; quotes in the episode docstring):
- National Geographic, African elephant: "African elephants are the largest land animals on Earth."; "...showering by sucking water into their trunks and spraying it all over themselves."
- Live Science, elephants: "Elephants are the largest land animals on Earth"; "Elephants can use their trunk like a snorkel in the water."
- ElephantVoices ethogram, Snorkel: "...using the trunk as a snorkel to breathe."
- Ranger Rick (NWF), elephant snorkels: "Elephants are wonderful swimmers and have built-in snorkels!"
- Not read: kids.nationalgeographic.com (the fetch was refused); the San Diego Zoo fact sheet was only partly read, so it is not cited.
Said on screen: biggest animals on land; good swimmers and the trunk like a snorkel, to breathe in the water; they suck water into their trunks and spray it over themselves.

## New files
`studio/cartoon/episodes/za_ep28.py`, `studio/cartoon/art_za_ep28.py` (place "bushland"; props bush, bigrock, littletree, pool (the deep middle of the water hole, drawn in front of Tumble), tip (trunk tip out of the water), fountain, bigboard, snorkelboard). No existing character, place or prop changed. No engine change.

## Checks done (and what they showed)
- Plan check: pass. 377.2 s file, own content about 347 s, 62 shots, 714/714 words placed, 61/61 cuts on the half-beat, 8/8 songs on a beat, longest stretch without change 5.2 s. First plan run had 1 word the aligner could not place ("right behind it"): line changed to "behind it".
- `listen.py --episode` before the render: key C, no click, no silence; CLASH lines only E4 over F (the bed's known F major 7 colour) at the bar changes, and one B4+C6 0.25 s at 324.6 s in the bed under a spoken question, none inside the two tune shots (289-299 s, 342-347 s). Picture looked at.
- Stills: one still at the end of every shot (round 1, 62 shots), all again after the fixes (round 2), a still in the MIDDLE of every non-intro shot (thinking time with both signs up, moving shots), and the changed shots again (rounds 3-8).
- Render 1 (4K, tmux, about 70 min): `--check4k` 3840x2160; pace_check --max 8: 0 stretches over 8 s (longest 6.8 s), so no second render was needed; watermark check MARK yes, corner sheet looked at (nothing that matters under the mark; the frame at 10.0 s in the sheet looked blank blue, the full frame at 10 s was opened and the mark is there); bookends.py BOOKENDS yes (beginning and end).
- Frames of the finished render looked at: the end of every shot plus the middle of every question, rhyme and tune shot (74 frames): every answer reveal shows the check on the right sign, words clear of faces.
- listen.py on the finished file: -15.3 LUFS, true peak -1.3 dB, no clicks, no silences, key C; picture looked at. listen.py measures, it does not hear: how the voices, the tunes and the pronunciation sound has not been judged by anyone.
- AV1 encode to `cartoon/za_ep28.mp4`; thumbnail `brand/zoo/thumb_za_ep28.jpg` (trunk tip in the water hole, Milo looking, "WHERE?"), looked at full size and at 168x94.
- On the AV1 file: --check4k 3840x2160 (377.25 s), MARK yes, BOOKENDS yes, review.py PASS (its contact sheet looked at; the last tile is the intro's star wipe), hashtags `#TheAnimatedZoo #Elephant #HideAndSeek #KidsCartoon #KidsLearning` (hashtags.py --check OK), `upload_guard.py cartoon/za_ep28.mp4`: OK TO UPLOAD (10 uploads in the last 24 h by the commit log).
- Looked-at sheets are committed in studio/cartoon/out/za_ep28/look/.

## Defects found and fixed (stills, round 1 and later)
- Milo cut at the top or the frame edge in the hook, the hook question, three water-hole shots and the end tune (Milo flying too high under a low camera): moved lower in every one.
- Words on Milo: READY OR NOT!, YOUR TURN! (wiggle), VERY STILL!, LITTLE FRIEND, HOORAY!, the NO! row, the TREE sign, the closing-rhyme words: moved.
- The trunk-tip prop read as a grey stub: redrawn as a curved trunk end with wrinkle rings, open end and air bubbles, in Tumble's own colours (art2.ELE), larger.
- The first bush read as a green bun: redrawn as a lumpy leafy bush.
- The rock covered only Tumble's middle: made 1.25x, so only his bottom and tail peek out as the line says.
- The fountain and the fact-board squirt started from the middle of the trunk: the trunk tip at rotation -100 is (653, -636) x scale from the feet (computed from kit.PT tip and the pivot), not (261, -636) as in za_ep21's fact board.
- Tumble's head still showed above the water at the end of the "only the tip peeks out" shot (the sink tween and the walk overlap): Tumble now fades out as the tip appears.
- The deep-water sheet had hard vertical side edges: its ends now slope down into the place's water.
- A caption lay on Tumble's feet in the "so big" close shot: camera lowered.
- BIG LIKE ME! under the watermark corner in the tune shot: moved.
- "Tumble covers his eyes with his big ears" did not match the picture: line changed to "closes his eyes", with ("sleep") so the idle blink does not reopen them.

## Not checked / open
- Nobody has heard the voices, the two tunes or the pronunciation (listen.py measures only).
- No Short is made from an adventure (as for every adventure).
- The first-30-seconds retention test of the main intro is not part of this run.
