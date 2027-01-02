# za_ep25 "Can Poppy Catch a Snowflake?" (cartoon adventure, Arctic week: Poppy the polar bear cub)

Slot: Dec 6 2026, 5:30 AM ET. Claimed Dec 1 by the scheduled 7:23 PM adventure build
(https://claude.ai/code/session_014CFVfVKEWT4758jLWZ3p8j; claim commit b89b595b, about 7:30 PM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing full (non-sparse) checkout, detached HEAD, clean, nothing ahead of origin/main. It was removed and the repo
  cloned light exactly as the task says (filter blob:limit=2m, sparse checkout without videos, then cartoon/zintro.mp4 added). hyperframes@0.8.231
  was already installed; `studio/zoo3d/setup.sh` ran OK; the six Python imports load.
- `upload_guard.py --next adventure` printed za_ep25, Dec 6 5:30 AM, "Can Poppy Catch a Snowflake?" (Arctic week); unfinished_first was empty.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 7:45 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- NOAA SciJinks "How Do Snowflakes Form?" (and the same text on NOAA NESDIS): "This begins to form a slowly growing ice crystal--a snowflake!";
  "The crystal structure of frozen ice is a six-sided shape."
- UCAR Center for Science Education, "What Are Snowflakes?": "Each snowflake is made of as many as 200 ice crystals."; "They form a hexagonal
  (six-sided) shape ..."; "Take the black paper and magnifying glass with you."; "Hold the black paper flat so that snowflakes fall on it.";
  "Keep your hands at the edges of the paper to avoid melting snowflakes."
- UCAR Center for Science Education, "Catching Snowflakes": "Snowflakes are made from ice crystals ..."; "Head outside into the falling snow with
  black construction paper and magnifying glasses."
- Said as facts: a snowflake is made of ice, tiny ice crystals stuck together; a snowflake has six sides; people catch snowflakes on black paper to
  look at them and hold the paper by its edges so warm hands do not melt them.
- Taken out because no page read today says it: the premise's "snowflakes are easiest to see on something cold and dark" as a taught fact (no page
  gives a reason for the black paper, and none says to chill a surface: the cold dark stone is the STORY, shown, not taught), "no two snowflakes are
  alike" (UCAR: "they can look alike"). The theme's "six arms" is said only while counting the arms of the drawn snowflake; the fact line says
  "six sides".

## What was built
- Episode `studio/cartoon/episodes/za_ep25.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a snowy day in the Arctic! See you on the next adventure, friends!" has no
  "Bye-bye"). Voices as za_ep10 (Milo af_heart, Poppy af_jessica pitched).
- Art `studio/cartoon/art_za_ep25.py`: snowy-day versions of existing places (grey-blue sky, no sun, falling snow drawn in the ground layer, behind
  the characters, moved down by the episode): arctic_snow, field_snow, hilltop_snow, hillmid_snow, and a new stones_snow (dark stones in the snow);
  props bigflake (six-armed snowflake with side branches, dark outline so it shows on white and on dark), drop, stone, frost, iceboard, sixboard,
  paperboard. Reused: arctic_eve (za_ep10), think_bulb (za_ep13), paper boards.
- Story: hook (snow falling, one big snowflake drifting by Poppy, "Can Poppy catch a snowflake?"), goal (catch one snowflake and see its shape),
  obstacle 1 (on her tongue: it melts), obstacle 2 (on her paw pad: a drop of water), obstacle 3 (on Milo's wing: it melts too; on white snow you
  cannot see them: "white on white"), low moment ("maybe I can never see a snowflake's shape", a little sad, Milo stays), solution (Poppy's own
  idea: warm melts them, white hides them, so something cold and dark: a flat dark stone left in the snow; one snowflake lands and stays), count the
  six arms, rhyme said by Poppy, tune on instruments, evening, thank-yous both ways, recap questions, closing rhyme and tune, goodbye,
  like-and-subscribe. Copy-me: hands out and look up; flap like Milo; make a circle with your fingers and peek. 14 questions with answer signs.
  Nobody is hurt, lost, crying or trapped.
- Thumbnail `brand/zoo/thumb_za_ep25.jpg` ("SO PRETTY!", none of the title's words; thumb.py checked): Poppy looking at one big snowflake just in
  front of her nose, on the snowy shore. Looked at full size and at 168x94 (`out/za_ep25/look/thumb_small_x4.png`). First version fixed: the
  snowflake covered her eye and nose.

## Checks before the render
- Plan check: exit 0, 345.4 s (main intro at 5.3 s and 329.4 s, 30.4 s together: own content about 315 s), 8 places incl. intro + 2 boards, 14
  questions (longest 56.9 s without one), every story beat, words 661/661, sync 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word,
  fails []. Round 1 failed one stretch over 6 s (the low-moment wide): Milo flies down to her, Poppy looks up and down, a second word.
- `listen.py --episode za_ep25` (run again after the last change): C major (fit 0.95), no clicks, no silences, tempo 95.3 vs 96. CLASH lines only
  the bed's E4 + F2 (37.4, 57.4, 147.4, 217.4, 287.4 s, the known 3D-lessons bed case); none inside the tune shots (254.4-264.4 s, 308.8-313.8 s).
  Picture looked at (`studio/listen/out/za_ep25_music_stem_listen.png`).
- Stills: end of every shot (rounds a1, b1), the middle of every shot (m1), every question in its thinking time with both signs up (q1), and the
  changed shots again (c1, r2-r5), all in `out/za_ep25/look/`.

## Defects found in the stills and fixed (each seen fixed in a later still)
- Words at the top-left touching or under the channel mark (ONE SNOWFLAKE!, LET'S CATCH ONE!, TONGUE OUT!, UP WE GO!, SIX SIDES!, BLACK PAPER,
  COLD!, PEEK!, DOWN, DOWN...): moved right or down.
- "ICE CRYSTALS" on the caption and the magnifier: moved to the top.
- Six-sides board: the number 6 showed before the count ("six" is said twice: the cue is "w:six:2" now); number 4 on the caption: board smaller and
  higher (fact and both questions).
- Milo's snowflake landed on his EYE and its drop read like a tear: it lands on his wing tip now.
- Poppy's idea: the light bulb was above the picture: moved down beside her head.
- The landing on the stone: half of Poppy at the left edge: she is not in that shot; "I can see its shape", the peek and the rhyme: the stone and its
  snowflake were cut at the right edge: one wider camera holds Poppy and the stone whole.
- The arm count: numbers 1 and 4 at the edges / on the caption: wider camera centred on the snowflake.
- Thumbnail: snowflake over her face (see above).

## Render and finished file
- Render 1 (tmux, about 40 min): 3840x2160, MARK yes, BOOKENDS yes; `pace_check.py --max 8` FAILED: 9.0 s at 254-263 s (the tune shot) and
  10.5 s at 318.8-329.2 s (the like-and-subscribe shot). Frames of render 1 looked at (112: middle and end of every shot, every question 1.1 s
  before its cut): no other defect.
- Fix: tune shot: stronger camera push, Milo flies down and back, Poppy takes a few steps (its word moved so the push does not cut it);
  subscribe shot: the camera pulls out and Milo flies a little on "like" and "See". Stills of both looked at (mid and end).
- Render 2 (tmux, about 39 min): `--check4k` 3840x2160; `pace_check.py --max 8`: 0 stretches over 8 s (longest 7.0 s); `watermark.py check`:
  MARK yes; corner sheet (`look/corner_tl.jpg`, every 5 s) looked at: under the mark only sky, falling snow, clouds, board grid; words and signs
  pass beside or below it. `bookends.py check`: intro at both ends.
- Frames of render 2 (`look/f2_*`, 112 frames): middle and end of every shot, every question 1.1 s before its cut (the check mark on the right
  answer each time: ICE, NO, DROP, SIX, SAD, STONE, COLD, BLACK, ICE, SIX), the rhyme, both tune shots, the goodbye, the like-and-subscribe shot
  and both intros. Seen and kept: the known iris-wipe dot (a small blue-and-yellow dot in the last moment before an iris cut, engine behaviour) at
  5.1 s, 264.1 s and 329.1 s.
- `listen.py` on the render: -15.5 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, even level in its picture. With the speaking
  voice in the file it judges level and silences only. listen.py measures, it does not hear.
- AV1 `cartoon/za_ep25.mp4` (about 19 min): AV1 + AAC, 3840x2160, 345.4 s, 79 MB; `--check4k`, MARK yes, BOOKENDS yes. `listen.py` on the AV1 file:
  -15.5 LUFS, true peak -1.4 dB, no clicks, no silences (level and silences only, a voice is speaking; it measures, it does not hear).
- `review.py cartoon/za_ep25.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep25.png`).
- Hashtag line written by `hashtags.py` (#TheAnimatedZoo #Snowflakes #PolarBear #Snow #KidsCartoon #KidsLearning), `--check` OK. Title and
  description: no '<' '>', no "AI", no "subscribe", fact-check line present. `upload_guard.py cartoon/za_ep25.mp4`: OK TO UPLOAD (10 of 20 uploads
  in the last 24 hours by the commit log).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 6 5:30 AM and puts it into its playlists).

## Not checked / kept
- How anything sounds: Milo's and Poppy's voices in these lines, the two tunes, how "snowflake's", "crystals" and "Hmm" are said (the aligner
  flagged no suspect word). listen.py measures, it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (the render's frames were looked at; the AV1 checks are 4K, mark, bookends, listen, review's sheet).
- New look for the owner: the snowy-day sky, the falling snow, the dark stones and the three boards.
- Kept, small: Poppy's melted-snowflake drop sits at her mouth/chin with a sad face for a few seconds (at the mouth, not the eye); the iris-wipe dot
  (engine); the snowflake on the stone is drawn standing up rather than lying flat.
- No Short (an adventure has none). No dub tracks (the owner's voice gate).
