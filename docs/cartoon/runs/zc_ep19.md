# zc_ep19 "What Do Sea Turtles Eat?" (Ocean week, lesson + 3 Shorts)

Built Nov 29 2026 by the scheduled 1:47 AM lesson build (https://claude.ai/code/session_014CFVfVynjtjCHaL2n9bq19). Not uploaded: the daily run schedules it.

## Slots
- Lesson Dec 1 9:30 AM (as `upload_guard.py --next lesson` printed).
- Shorts: the guard printed Dec 3 7:30 PM, Dec 9 and Dec 10 7:30 AM. Dec 3 already carries a sea-turtle Short (zc_ep14_short2, 7:30 AM; the open day-rule issue in IMPROVE Nov 28) and every day Dec 2-8 carries a turtle Short, so the three Shorts were moved to Dec 9, 10 and 11, 7:30 AM (commit d4d1462).

## What was built
- `episodes/zc_ep19.py`, `art_zc_ep19.py`: three parts (seagrass and algae, plant eaters / no teeth, a zigzag beak that rips seagrass and scrapes algae / leatherbacks eat mostly jellyfish, hawksbills mostly sponges with a narrow, pointy beak), quiz, recap, goodbye to Tula (no "Bye-bye"), Milo's `SUBSCRIBE_LINE`, the main intro after the hook and as the last four shots, `"beat": True`.
- Lesson 361.4 s (331 s own content + both intros), parts 83.8 / 86.9 / 85.0 s; Shorts 86.7 / 90.0 / 88.2 s. 10 questions with answer signs and 3.2 s thinking time plus 3 quiz questions; four count-alongs; ten copy-me moves.
- Facts read today at the source (quotes in the episode docstring): Sea Turtle Conservancy (green turtle, read whole), NOAA Fisheries green turtle (verbatim only for its first ~40k characters; nothing used from the summarised rest), Olive Ridley Project, SEE Turtles, PBS Nature. Not said: young green turtles' mixed diet, loggerheads (the sources disagree on omnivore/carnivore), numbers.
- New art the owner has not seen: a leatherback and a hawksbill drawn on Tula's rig in their own colours (leatherback dark with white spots and ridges; hawksbill amber with a pointy beak), the algae rock, the big beak close-up with its zigzag edge, a jellyfish (smiling, never eaten on screen), tube sponges, three lunch plates.
- Engine change (smallest fix, `studio/sing/sing.py` fix_pron): "Tula" -> "Toola" (the phonemizer read Tula as tʃəlˈæ, "chuh-LA", in every Tula episode so far; now tˈuːlə) and "algae" -> "aljee" (was ˈælɡiː with a hard g; now ɐldʒˈiː). zc_ep16's plan check still passes. Captions keep the spelling.

## Checks (all on the final files)
- Plan check passing (596/596 words placed, all 72 cuts on the half-beat, 6/6 songs on a beat, no suspect word, longest stretch without a change 5.2 s).
- `listen.py --episode zc_ep19` before rendering: no clicks; the only CLASH lines are the bed's own E over F every ~10 s (known, logged) and one B4+C6 at 304.6 s in the bed outside any tune shot; the only tune shots are the intro's. Picture looked at.
- Stills of every shot in 16:9 and 9:16, three rounds plus the changed shots again. Found and fixed: "?" on Tula's shell in the hook close-up; the algae rock cut by the frame on "count seagrass" (16:9 and 9:16); the numbers 1 2 3 on Tula's eye on "count bumps"; half the hawksbill at the frame edge on "count sponges"; in 9:16 SEAGRASS!/ALGAE! words on top of each other, the jellyfish and the sponges cut at the right edge, WOBBLE!/REACH!/the sponge numbers under the title band, the leatherback's head cut on "soft and wobbly".
- Lesson rendered twice: render 1's frames showed ZIGZAG! on Tula's head and eye at the end of "board: zigzag edge" (the push-in moved the face under it); moved, stills again (twice), rendered again. Short 1 and Short 2 rendered twice: render 1's frames showed seagrass blades in front of Tula's eye in the 9:16 meadow shots (hook, "seagrass!", "plant eaters", "say it", "seagrass rip"); the seagrass moved right in 9:16, stills again, rendered again.
- Every final file: `--check4k` (3840x2160; Shorts 2160x3840), pace_check --max 8: 0 stretches (longest 6.5 / 6.2 / 6.8 / 5.0 s), watermark MARK yes and the corner sheets looked at (nothing under the mark), `bookends.py check` on the lesson: yes at both ends, frames at the middle and end of every shot of the lesson (render 1) and of each Short, and on the lesson's render 2 every answer reveal 1.1 s and 0.3 s before the cut plus the changed shot. listen.py on every file: no clicks, no silences, -15.4 to -15.7 LUFS, true peak -1.4 dB; pictures looked at.
- AV1 of the lesson into `cartoon/zc_ep19.mp4` (361.5 s, AV1 + AAC): --check4k 3840x2160, pace 0 stretches over 8 s, MARK yes, BOOKENDS yes, decoded frames looked at (zigzag board, a reveal, the leatherback answer), listen.py -15.7 LUFS, no clicks, no silences. Shorts go into `cartoon/` as rendered.
- review.py PASS on all four files; the lesson's contact sheet looked at. `upload_guard.py` OK TO UPLOAD for all four (11 of 20 uploads in the last 24 hours by the commit log at 6:10 AM).
- Thumbnails looked at full size and the lesson's at 168x94; first versions had seagrass blades across Tula's face (lesson, Short 1): moved and made again.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened. "Toola", "aljee", "leatherback", "hawksbill", "zigzag" checked by phonemes and word alignment only.
- Left as seen (minor): the iris wipe starts as a disc in the last frames before an iris cut (engine behaviour, as zc_ep16-18); in question 2b the YES sign touches the top of the beak close-up's head (not the eye) in 16:9 and 9:16; on "quiz 2: a beak" NO! sits on the head's outline next to the eye; the leatherback's ridges are drawn as pale lines.
- Facts kept simple for ages 2-6: "plant eaters" for herbivores (algae are called algae, not plants); "grown-up" because young green turtles eat other things too.

## Defects for docs/IMPROVE.md (the daily run folds them in)
- 2026-11-29: The voice said "Tula" as tʃəlˈæ ("chuh-LA") in every Tula episode (za_ep12-15, zc_ep14, zc_ep16-17): FIXED in fix_pron ("Toola", tˈuːlə). "algae" said with a hard g: FIXED ("aljee", ɐldʒˈiː). Episodes already rendered keep the old sound.
- 2026-11-29: A word placed beside a face on a board close-up ends on the face when cam2 pushes in (ZIGZAG!, zc_ep19 render 1): look at the END still of every push-in close-up with words, not only the middle. FIXED in zc_ep19, frame shows it clear.
- 2026-11-29: seagrass_front drawn in front of the swimmer covers Tula's eye in a 9:16 head close-up when its 9:16 place is closer than its 16:9 place (zc_ep19 Shorts 1-2 render 1, and the first thumbnails): keep the blades' left edge right of the head's front (x + 346 * scale of the turtle) in every view. FIXED, frames show it clear.
- 2026-11-29: upload_guard's day rule handed out Dec 3 7:30 PM for a sea-turtle Short although Dec 3 7:30 AM already carries zc_ep14_short2 (sea turtle eggs): still OPEN in the guard; moved by hand.
