# za_ep23 "Can Sandy Find the Desert Flowers?" (cartoon adventure, Desert week: Sandy the baby camel)

Slot: Dec 2 2026, 5:30 AM ET. Claimed Nov 30 by the scheduled 7:23 PM adventure build
(https://claude.ai/code/session_014CFVfVjRJFpC1nKa7QaCJX; claim commit 5d79217, about 7:35 PM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing non-sparse checkout of main (clean, up to date with origin/main, 21 GB free); it was not re-cloned light.
  setup.sh, the Python packages and hyperframes@0.8.231 were installed.
- `upload_guard.py --next adventure` printed za_ep23, Dec 2 5:30 AM, theme "Sandy and the Desert Flowers" (Desert week); unfinished_first empty.
- Title changed to a question for the viral packaging (CLAUDE.md: question title, promise in the first 40 characters): "Can Sandy Find the Desert Flowers?".
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 7:45-7:50 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- UC Riverside Palm Desert CalNat blog, "When do wildflowers bloom": seeds "buried in desert soils", "they can wait there for decades".
- Science News Explores, "Scientists Say: Superbloom": seeds "can lie dormant in the soil for years or even decades, waiting for the right conditions to sprout";
  "They spring up after rainfalls".
- Science News Explores, "Desert plants: The ultimate survivors" (first 40,000 characters read verbatim): caption "wildflowers bloom after rare heavy rains".
- NPS Saguaro National Park, "The Saguaro Cactus": "the pleats expand like an accordion"; "the saguaro uses its stored water and the pleats contract".
- NPS Saguaro National Park, "Cacti and Desert Succulents": pleats "expand while it is absorbing rainwater"; Fishhook Pincushion "Bloom after rains".
- Arizona-Sonora Desert Museum, "Cactaceae" (first 40,000 characters read verbatim): pleats let "the stem to expand in girth during water uptake";
  "water storage tissue".
- Said as facts: desert flower seeds wait in the ground for a long, long time until the rain comes; after a desert rain little plants spring up and
  flowers bloom; a cactus keeps water in its stem and its folds stretch out so it gets fatter after the rain.
- NOT said: that plants grow in a line (story), how many days the flowers take, what camels eat (no page read today says it; the premise did not need
  it), bees or butterflies on desert flowers (only the Desert Museum page names bees for cacti: not used).

## What was built
- Episode `studio/cartoon/episodes/za_ep23.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a happy day in the desert! See you on the next adventure, friends!" has no "Bye-bye").
- Art `studio/cartoon/art_za_ep23.py`: places dunes_rain (Sandy's dunes after the rain: rainbow, damp patches), sandflat (only sand), rocky (art.bg_trail +
  big rocks), thorny (thorn bushes), greenway (a line of tiny green plants across the sand), bloom (a valley full of flowers); props bigcactus (puffs out),
  seedsoil (ground cut with seeds, rain), cactusfat (gets wider), bloomboard (seed -> sprout -> flower), flower, bunch. Every sky runs to y 1100.
  Reused: Sandy (calf), Mama camel (art.camel, kit.PT from art_za_ep07), Milo, think_bulb (art_za_ep13), paper boards. Voices as za_ep09 (Sandy af_sarah).
  Mama has no voice.
- Story: hook ("Can Sandy find the desert flowers? It rained in the desert last night!"), goal (find the flowers that come after the rain, a surprise for
  Mama), obstacle 1 (only sand), obstacle 2 (only rocks; count three rocks), obstacle 3 (only prickly thorns, "I must be careful"; the big cactus is fat
  after the rain), low moment (sun high, "maybe the flowers are not here"; Milo stays), solution (her own idea: she looks closely at her feet, sees tiny
  green leaves making a line and follows the green over a little hill to a flower field), rhyme said by Sandy, tune on instruments, warm ending (she
  brings Mama, Mama nuzzles her), recap questions, closing rhyme and tune, goodbye, like-and-subscribe. Nobody is hurt, lost, crying or trapped.
  Copy-me moves on the spot: look this way and that, feet up high, puff your cheeks, walk on the spot. 14 questions with answer signs.
- Thumbnail `brand/zoo/thumb_za_ep23.jpg` ("SURPRISE!", none of the title's words; thumb.py checked): Sandy and one big pink flower on the wet sand under
  the rainbow; looked at full size and at 168x94 (`studio/cartoon/out/za_ep23/look/thumb_small_x4.png`). First two versions fixed: Sandy's head cut at the
  top and the word on her neck, then the word on her ears.

## Checks before the render
- Plan check: exit 0, 338.5 s (main intro at 5.6 s and 322.8 s, 30.4 s together: own content 308.1 s), 54 shots, 6 places + intro + 3 boards,
  14 questions, every story beat, words 621/621, sync 53/53 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails []. The first draft was
  289 s of own content (fail): three shots added (copy-me "feet up high", "up the little hill", "Mama nuzzles Sandy").
- `listen.py --episode za_ep23`: C major (fit 0.96), no clicks, no silences, tempo 95.4 vs 96. CLASH lines: the bed's E4 over F2 (47.4, 77.4, 97.4 s) and
  E4 + F4 for 0.3 s at 67.4 and 147.4 s (the known 3D-lessons bed case); none inside the tune shots (243.1-253.1 s, 302.5-307.5 s). One faint G#2
  (-19 dB, 0.26 s) at 322.56 s, the cut into the closing intro. Picture looked at (`studio/listen/out/za_ep23_music_stem_listen.png`).
- Stills: one near the end of every shot, rounds 1 and 2 (`out/za_ep23/look/r1b_*.jpg`, `r2_*.jpg`), changed shots in rounds 3-6.

## Defects found in the stills and fixed (each seen fixed in a later still)
- Setting off: Sandy walked into Mama (one camel inside the other) and the hearts sat on Milo's eyes: Sandy now turns and walks off left, hearts above
  Mama, Milo flies left; then Milo was at the top-left by the watermark and "STEP, STEP!" on Mama's ear: Milo lower, word removed.
- Milo cut at the top of the frame in seven shots (copy-me look, feet up high, Milo and the cactus, puff, walk on the spot, up the hill, song) and at the
  right edge in two ending shots: placed lower / moved left of Sandy.
- Count the rocks: "2" on Sandy's head (rock 2 behind her): Sandy stands between rocks 1 and 2.
- Thorny spot: Sandy stood in a thorn bush: bushes moved apart; the big cactus had a pink flower while Sandy says "no flowers": flower removed.
- Milo and the cactus: Sandy half out of the left edge, "NICE AND FAT!" on Milo: Sandy hidden in that shot, word moved.
- Puff: Sandy cut at the left edge: camera moved left; low moment: Milo flew onto Sandy's head: lands beside her.
- Idea close-up: the bulb cut at the left edge and no green leaves in view although she says "look at my feet": wider, lower camera (the sprouts show),
  bulb by her head, words to the left (first on her nose).
- Song shot: "FLOWERS!" over Milo, then cut by the top edge after the push-in: lower in the frame.
- Mama at the flowers / nuzzle: Sandy inside Mama, hearts cut at the top, Mama's tail cut at the right: spacing, hearts lower, wider camera.
- Closing rhyme: "FOLLOW THE GREEN!" over Milo's crest, then on Mama's nose, then the words over the watermark: words and Milo placed apart (round 6).

## Render and finished file
- Render in 4K (tmux, about 43 min): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 7.8 s). Its "same shot" line
  reads longest 28.8 s, 7 stretches over 8 s: it found only 23 of the 53 cuts (several cuts between sand-coloured desert places look alike to it);
  not changed. `watermark.py check`: MARK yes; corner sheet (`look/corner_tl.jpg`, every 5 s) looked at: under the mark only sky, sun, board paper,
  clouds, words and signs passing below it; Milo's eye at 0:50 sits right of the mark, not under it. `bookends.py check`: intro at both ends.
- Frames of the render (`look/frsheet_00..10.jpg`, 125 frames): middle and end (0.3 s before the cut) of every shot, every question and copy-me 1.1 s
  before its cut too (the check mark is on the right answer each time: GROUND, SAND, NO, STEM, SAD, GREEN, RAIN, GROUND, CACTUS), the rhyme, both tune
  shots at a quarter and three quarters, the like-and-subscribe goodbye and the closing intro.
- AV1 `cartoon/za_ep23.mp4` (about 22 min): AV1 + AAC, 3840x2160, 338.5 s, 81 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the file:
  -15.4 LUFS, true peak -1.3 dB, no clipped samples, no clicks, no silences, picture looked at (`cartoon/za_ep23_listen.png`, even level); one
  "BETWEEN NOTES" D#5 +49 cents for 0.68 s at 214.8 s, inside Milo's spoken line "Pink, yellow, and purple flowers" (not in the music stem: the voice).
  With the speaking voice in the file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep23.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep23.png`). The first review.py run was killed when
  the session's container restarted (about 9:22 PM ET); the files on disk were intact, it was run again and passed.
- `toon.py za_ep23 --plan` once more right before "to_upload": exit 0, fails []. `upload_guard.py cartoon/za_ep23.mp4`: OK TO UPLOAD (12 of 20 uploads
  in the last 24 hours by the commit log).

## Not checked / kept
- How anything sounds: Milo's and Sandy's voices in these lines, the two tunes, how "cactus", "prickly" and "Hmm" are said. listen.py measures, it does
  not hear. Noelson's ears decide.
- The AV1 file's frames one by one (the render's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The six new places, the flower field and the fat cactus are a first look for the owner.
- Kept, small: the iris-wipe dot (a small blue ring in the last 0.3 s before an iris cut, engine behaviour, seen at 56.0, 80.3, 111.0, 208.1 s); the seed
  board's three sprouts are drawn but kept hidden (the fact said is only that seeds wait for the rain); a heart's tip leaves the top edge as it floats up
  at the end of "Mama nuzzles Sandy" (265.6 s); Sandy's tail touches the left edge in the "puff" copy-me.
- `upload_guard.py --audit` was not run (the daily run runs it). No Short (an adventure has none). No dub tracks (the owner's voice gate).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 2 5:30 AM and puts it into its playlists).
