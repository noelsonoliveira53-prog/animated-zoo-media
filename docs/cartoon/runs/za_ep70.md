# za_ep70 "Who Is Running on Top of the Water?" (cartoon adventure, Jungle week: Mango, Milo and a green basilisk)

Claimed and built Dec 21 2026, about 8:45-11:10 AM ET, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfZ2Ms2AycQpHov7PVW).
The container came with a full clone (24 GB .git, 21 GB of videos checked out): it was turned sparse in place with the task's own pattern, not cloned again.
`upload_guard --next adventure` had no title left: five new themes were written into docs/cartoon/build_plan.py (basilisk, weaver bird, sandfish, beluga, honeybee; this build took the first).

Slot: 2026-12-23 1:30 PM ET. Status: to_upload. File cartoon/za_ep70.mp4 (AV1, 90 MB, 3840x2160, 377.9 s). Thumbnail brand/zoo/thumb_za_ep70.jpg ("SPLISH, SPLASH!").

## The story (FLOW)
Frame one: the basilisk itself, big, running across the jungle pool. Goal: Mango wants to do it too. Obstacle 1 (she sinks): in a shallow puddle her feet go to the bottom, however fast she runs. Obstacle 2 (the shoes): two giant leaves tied on, one steps on the other, she sits down in the puddle laughing, a leaf for a hat. Obstacle 3 (nobody to ask): the runner is shy and slips under the water. Low moment: "I shouted at the one who knows how" (sad, no crying). Milo: try a very small hello; it works. The basilisk shows its feet. Mango's own idea: her feet are for holding on, and a branch goes all the way over the pool. The race: one below, one above. Mango SAYS the rhyme, then the tune on instruments. Sunset: the basilisk sleeps on Mango's branch; Milo tries one toe (callback to his hook line).
Quiz (quiz.pick, 3 questions): LEAVES or PANCAKES (left), TAIL or BALLOON (left), BELLS or FLAPS (right).
Changed from the premise: a puddle instead of the river (nobody goes into deep water) and leaf shoes instead of a leaf boat.

## Facts
Read at the source Dec 21 2026 about 9:00 AM ET through the session's page reader (quotes in the episode file's docstring; several were stored copies, the oldest of Nov 13 2026): National Geographic (basilisk; spider monkeys), Smithsonian's National Zoo, San Francisco Zoo, Akron Zoo, Wonderopolis, Harvard Gazette 2004, Hsieh and Lauder PNAS 2004, Primate Info Net. The Toronto Zoo page had no content and is not used.
Not said on purpose: how far or how fast it runs (the pages disagree), that it runs to get away, what it eats.

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 0 lines from earlier episodes, 857/857 words placed, 56/56 cuts on the half-beat, songs 7/7 on a beat, 377.9 s with the two intros (30.7 s). The place count is met with the intro's two places: the story itself uses the pool, the puddle path, the mossy log, the pool at sunset, the zoo gate and picture boards.
- `listen.py --episode za_ep70` before the render, picture looked at: no clicks, no silences, C major (fit .97); six CLASH lines, all E4 + F2 of the lesson bed (117.4, 197.4, 227.4, 317.4, 327.4, 337.4 s), none inside the tune (272.5-282.5 s).
- Stills of every shot (start, middle, end) in r1, the changed shots again in r2, r3 and r4. Fixed after looking: words on Milo or the lizard in about 10 shots; the runner running over the grass of the bank (the water line moved up to y 868); Mango cut at the frame top and frozen in the race shot; the lizard's body showing below the water; captions on the boards' lower edge; Milo cut in 4 shots; the rings gone before "only the rings are left".
- Render (EXIT 0, 9:13-10:07 AM): --check4k 3840x2160; pace_check: 0 stretches over 8 s (longest 5.2 s; SAME SHOT 1 stretch of 11.2 s, 3%). MARK yes, corner sheet looked at (the two arms of Mango touch the mark's edge at 3:50 and 4:30, no face under it). BOOKENDS yes at both ends.
- 108 frames of the render looked at (look/fin_0-5.jpg: two moments of every shot) plus nine larger ones (look/quiz.jpg): the three quiz reveals with the tick on the right sign, the splashes, the tune.
- listen.py on the file, picture looked at: no clicks, no silences, -15.3 LUFS, true peak -1.3 dB, no clipping, C major (fit .97).
- AV1 encode: --check4k, MARK and BOOKENDS yes; 59 frames looked at. review.py PASS, contact sheet looked at (it had no spec to check words against).
- Thumbnail looked at full size and at 168x94. hashtags.py --check OK; upload_guard.py: OK TO UPLOAD (10 of 20 uploads in the last 24 h); --audit 0 failures.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("basilisk" phonemizes as BAZ-i-lisk) or the tune. listen.py measures; it does not hear.
- The owner has not seen the new basilisk, the pool places, the boards or Mango's new hanging pose.
- Frames were looked at two or three moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- PLAYBOOK.md's long Cartoon section and all of docs/IMPROVE.md were not read end to end: the newest IMPROVE entries, CLAUDE.md, docs/CARTOON_RUN.md and the notes of za_ep66 and za_ep69 were.

## Defects found (for docs/IMPROVE.md)
- (za_ep70) A runner on the water drawn at the near bank's height runs over the grass: put its water line above the bank's top edge. FIXED before render.
- (za_ep70) A helper tween of "x += 0" cancels the real x tweens on the same actor (Mango stood still in the race): leave it out when there is no move. FIXED.
- (za_ep70) An animal half under water needs its own clip at the water line, not a strip of water in front (its body showed below the strip). `art_za_ep70.peeker` does it. FIXED.
- (za_ep70) Picture boards: a camera centred at y 596-602 keeps the board's lower edge clear of the captions (the old open defect). FIXED here, usable by every board shot.
- (za_ep70) LEFT: for about the first 0.2 s the basilisk's tail crosses Mango's body; start the runner 100 px further right.
- (za_ep70) LEFT: the basilisk's tail tip is cut at the right edge in "would you show me your feet" (2:58).
- (za_ep70) LEFT: PANCAKES touches the thinking dots (5:16), as long sign words do.
- (za_ep70) LEFT, engine (already OPEN): the iris disc shows for a moment at iris cuts; the level dip at each intro join.
- process: `git fetch --deepen=60` hung for minutes in this full clone (the run's step was cut at 10 minutes): run it only on a shallow light clone. review.py needs the plan's path (`cartoon/za_ep70.mp4`), not the bare name.
