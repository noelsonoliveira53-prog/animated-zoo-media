# za_ep21 "Can Tumble Find a Friend to Play With?" (cartoon adventure, Savanna week 4: the fourth Tumble story)

Slot: Nov 30 2026, 3:30 PM ET (tomorrow's afternoon slot: the 6:31 AM daily run uploads it). Claimed Nov 29 by the scheduled 7:23 PM adventure build
(https://claude.ai/code/session_014CFVfVnNf379ftrTRXedDt; claim commit a38912a5, about 7:31 PM ET by the session's clock). Status: see the end of this note.

## Setup and claim
- The session had an old, detached, non-sparse checkout; it was deleted and the light clone of the prompt was run exactly (filter blob:limit=2m,
  sparse checkout, `cartoon/zintro.mp4` added). 26-28 GB free, 2 CPUs, 7 GB RAM. setup.sh and hyperframes@0.8.231 installed.
- `upload_guard.py --next adventure` printed no title ("every THEMES title of this kind has a plan entry"). Five new adventure themes were written into
  docs/cartoon/build_plan.py (one each for savanna, jungle, desert, arctic, ocean; plan.html rebuilt, its count assert now 25 adventures):
  "Can Tumble Find a Friend to Play With?", "Can Mango Build a Bed in the Trees?", "Sandy and the Desert Flowers", "Can Poppy Catch a Snowflake?",
  "Tula and the Rainbow Reef". `--next` then gave za_ep21, Nov 30 3:30 PM, the savanna title (tie on the slot, THEMES order). unfinished_first empty.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 7:40 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- San Diego Zoo Wildlife Alliance Library, Giraffe fact sheet, Diet ("Browsers: eat leaves and young shoots."; "Able to feed at heights unreachable by all
  other browsers, except for the elephant"; "Long, prehensile, sticky tongue enables a giraffe to feed on hard-to-reach leaves.").
- Lincoln Park Zoo, Giraffe ("Leaves (mostly from acacia, mimosa, and wild apricot trees)"; "...tongues to grab and eat leaves"; "Still, they may spend
  up to 20 hours a day browsing for leaves.").
- San Diego Zoo Wildlife Alliance Library, Plains Zebra fact sheet, Behavior ("Form large herds of several hundred individuals"; "Individuals congregate
  to sleep and graze").
- WWF UK, Unforgettable elephant facts ("they keep cool by squirting a trunkful of cool water over their bodies"); National Geographic Kids, African
  elephant ("First they squirt a trunkful of cool water over their bodies.").
- Said as facts: giraffes eat leaves high up in the trees and grab them with a long tongue; giraffes spend lots of the day eating leaves; zebras live
  together in big groups called herds and eat and sleep together; elephants keep cool by squirting cool water over their bodies with their trunks.
- NOT said as facts: tongue length, giraffe height, zebra speed, anything about the birds (story birds of no named kind, as in za_ep03).

## What was built
- Episode `studio/cartoon/episodes/za_ep21.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a fun day on the savanna! See you on the next adventure, friends!" has no
  "Bye-bye").
- Art `studio/cartoon/art_za_ep21.py`: new places "acacia" (the savanna with one great acacia whose crown only a giraffe reaches) and "waterhole" (the
  full water hole); props leaves, tongue, shower, grass, herdline (herdline not used). Reused: art2 savanna, zoo_eve and paper boards, Tumble (art2),
  Gigi the giraffe and the zebras (art_zc_ep11 rigs; new names, non-speaking), Pip, Kiki and Bo (art_za_ep03 birds, non-speaking), art_za_ep03 rocks and
  squirt, art_zc_ep11 sandtrail, art3 hot_sun, art_za_ep13 think_bulb. Voices as in za_ep03 (Tumble am_puck pitch +5); only Milo and Tumble speak.
- Story: hook (Tumble and busy Gigi under the acacia: "Can Tumble find a friend to play with? Everybody looks so busy!"), goal (Tumble wants to play
  today), obstacle 1 (Gigi eats leaves high up; Tumble stretches his trunk: too high), obstacle 2 (the zebras graze together, then run off; Tumble runs
  after them: too fast), obstacle 3 (Pip, Kiki and Bo fly up; Tumble flaps his ears: elephants can't fly), low moment (Tumble sits under a tree, "maybe
  I'm too different to play"; Milo stays: "being different can be a good thing"), solution (the sun gets hot; Tumble's own idea: at the water hole he
  squirts cool water; Gigi bends down for a shower, the zebras run through the drops, the birds fly through them), rhyme said by Tumble ("Squirt and
  splash, run and fly! We play together, you and I!"), tune on instruments, warm ending (everyone cool and happy together; "You shared what you can do!"),
  recap questions, closing rhyme and tune, goodbye, like-and-subscribe. Nobody is hurt, lost, crying or trapped; the copy-me moves are on the spot
  (stretch up, run on the spot, flap your arms, squirt with an arm).
- Thumbnail `brand/zoo/thumb_za_ep21.jpg` ("HELLO, GIRAFFE!", none of the title's words): Tumble big in front waving his trunk up at Gigi, under the
  acacia (the hook's place).

## Checks before the render
- Plan check (`toon.py za_ep21 --plan`): exit 0 (run again after every change and once more on the newest main before to_upload), 351.0 s (main intro at
  5.0 s and 335.3 s, 30.4 s together: own content 320.6 s), 60 shots, 6 places + 3 boards, 15 questions, every story beat, words 650/650, sync 59/59 cuts
  on the half-beat, 8/8 songs on a beat, no suspect word, fails []. The first draft left "Wheee!" unplaced: the line now ends "Look at them go!".
- `listen.py --episode za_ep21` (before render 1 and again before to_upload): C major (fit 0.93), no clicks, no silences, tempo 95.3 vs 96. CLASH lines only
  the bed's E4 over F2 (67.4, 197.4, 267.4, 307.4 s; the known 3D-lessons bed case); none inside the tune shots (273.1-283.75 s, 315.0-320.0 s). Picture
  looked at (`studio/listen/out/za_ep21_music_stem_listen.png`). listen.py measures, it does not hear.
- Stills: one still near the end of every shot in rounds 1 and 2 (`out/za_ep21/look/r1.jpg`, `r2.jpg`), the middle of every non-intro shot plus two times
  inside the tune (`look/mid.jpg`), the changed shots in rounds 3-10.

## Defects found and fixed (each seen fixed in a later still or frame)
- Stills: giraffe's head cut by the top edge in the hook and cut at the right edge in "Tumble stretches" (wider cameras, Gigi moved to x 1270 so her head
  reaches the crown); the board branch through Gigi's head in the high/low question (branch starts at her mouth); the tongue drawn like a hook (thinner);
  Milo behind the words "FIND A FRIEND!", "STRETCH UP!", "CLIP, CLOP!", "PUFF, PUFF!", "FLAP, FLAP!", "RIGHT HERE", "SQUIRT!", "SPLASH!", the closing rhyme
  and "HOORAY!" (Milo moved); Milo sitting under the SLEEP sign; Milo on Tumble's head at the end of "off they go"; "FIND A FRIEND!" on the watermark;
  "SOMEBODY ELSE!" on "TOO TALL!"; Milo on Gigi's face and "PLAY TOGETHER!" cut at the top in the tune shot; the birds on "COOL AND HAPPY!"; the giraffe
  at the right edge of the water hole (x 1660); the squirt landing on Milo's head in the copy-me squirt (Milo taken out of that shot); Gigi's neck reset by a
  "happy" face (removed, she bends down for the shower); zebras' heads barely lowered while grazing (55 degrees).
- Render 1 (frames of the finished file and pace_check): 8.5 s without a visual change in the copy-me flap shot (Tumble now walks while flapping; render 2:
  longest 6.8 s); "WAY UP HIGH!", "ZEBRAS!", "SO HOT!", "SQUIRT!", "COOL AND HAPPY!", "SQUIRT AND SPLASH!" cut by the top edge at the end of a push-in (all
  moved down to fy .18-.2); Tumble cut at the left edge in "the birds fly up" (camera moved left).
- Render 2 (review.py contact sheet, then the frames): in the copy-me squirt the water showed on the FIRST "squirt" of the line ("Can you squirt, like
  Tumble?"), floating in the air before the trunk was lifted. The cue now reads "w:squirt!:2" (the CLAUDE.md rule for a word said twice; this build broke it
  first). A scan of every cue on a word said twice in a line found no other one that fires on the wrong word. Render 3: the squirt comes with the lifted trunk.

## Render and finished file (render 3)
- Render in 4K (tmux, about 40 min each; three renders): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 6.8 s;
  "same shot" 3 stretches over 8 s, longest 13.8 s: board, question and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl3.jpg`,
  every 5 s) looked at: under the mark only sky, clouds, tree tops, board paper and the corners of signs and words passing by; `bookends.py check`: intro at
  both ends.
- Frames of render 3 looked at (`look/fr3/sheet_00..08.jpg`, 131 frames): middle and end of every shot (the intro shots too), every question and copy-me
  1.1 s and 0.3 s before its cut (the check mark is on the right answer each time: PLAY, HIGH, NO, HERD, ZEBRAS, NO, SAD, SQUIRT, YES, LEAVES, HERD), four
  times inside the copy-me squirt, the rhyme and both tune shots, the like-and-subscribe goodbye and the closing intro.
- AV1 `cartoon/za_ep21.mp4` (about 25 min): AV1 + AAC, 3840x2160, 351.0 s, 83 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the file: -15.5 LUFS,
  true peak -1.3 dB, no clipped samples, no clicks, no silences, picture looked at (`cartoon/za_ep21_listen.png`, even level). With the speaking voice in the
  file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep21.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep21.png`). Its row in docs/REVIEW_LOG.md was not
  committed by this build (a build writes only its own files).
- Thumbnail looked at full size and at 168x94 (`out/za_ep21/look/thumb_small.png`); the first version had Tumble's trunk straight out touching Gigi's back
  (trunk pose -70 is level, not up): now -115, Gigi moved right.
- `upload_guard.py cartoon/za_ep21.mp4`: OK TO UPLOAD (10 of 20 uploads in the last 24 hours by the commit log).

## Not checked / kept
- How anything sounds: Milo's and Tumble's voices in these lines, the two tunes, how "Gigi", "Kiki" and "Wheee" are said. listen.py measures, it does not
  hear. Noelson's ears decide.
- The AV1 file's frames one by one (render 3's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- The two new places (acacia, waterhole) and the names Gigi and the zebras are a first look for the owner.
- Kept, small: the known iris-wipe dot (a small blue ring before an iris cut, e.g. 4.7 s, 41.3 s, 96.3 s, 142.8 s, 174.1 s); at the middle of each iris wipe
  the blue disc covers the whole picture, the channel mark included, for a few frames (engine behaviour in every cartoon, e.g. 212.4-212.5 s; not changed
  here); "GIGI" sits on Gigi's body in the wide shot; Gigi's head is at the lower left edge of the acacia's crown rather than inside it; one zebra stands
  inside the squirt's arc while they run through the drops; the bed's E over F lines above.
- `upload_guard.py --audit` was not run (the daily run runs it). No Short (an adventure has none). No dub tracks (the owner's voice gate).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Nov 30 3:30 PM and puts it into its playlists).
