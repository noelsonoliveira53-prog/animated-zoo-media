# za_ep27 "Can Sandy Find Some Shade?" (cartoon adventure, Desert week: Sandy the baby camel)

Slot: Dec 3 2026, 3:30 PM ET (tomorrow's afternoon slot: the 6:31 AM daily run uploads it). Claimed Dec 2 by the scheduled 7:23 PM adventure build
(https://claude.ai/code/session_014CFVfVBcsf7f7eexSYzp9Q; claim commit f94e364, about 7:30 PM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing full (non-sparse, 6.7 GB) checkout of main, clean, every commit on origin. It was deleted and re-cloned
  light exactly as the run prompt says (filter blob:limit=2m, sparse, cartoon/zintro.mp4 added): 3.2 GB checkout, 25-27 GB free.
  setup.sh OK, Python packages load, hyperframes@0.8.231 had to be installed (stills failed without it).
- `upload_guard.py --next adventure` printed za_ep27, Dec 3 3:30 PM, "Can Sandy Find Some Shade?" (Desert week); unfinished_first empty.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).
- The workspace restarted once during the first render (about 20:05 ET): tmux and the render were gone, the repo and files stayed. The render
  was started again from the start; nothing else was lost.

## Facts (read at the source today, about 7:45 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- Natural History Museum, London, "How do camels survive in deserts?": "their coats actually serve as insulation, protecting them from the heat".
- Live Science, "Why do deserts get so cold at night?": camels have "lots of insulation in the form of fat and thick fur" ... "which prevents them
  from gaining too much heat during the day"; Sahara "from an average high of 100 degrees Fahrenheit (38 degrees Celsius) during the day" "to an
  average low of 25 degrees Fahrenheit (minus 4 degrees Celsius) during the night".
- San Diego Zoo Wildlife Alliance Library, Camels Fact Sheet, Physical Characteristics: "Long legs keep bodies further from the hot ground to reduce
  overheating."
- Popular Science (The Conversation), "How hot does it get in the desert?": "a desert can go from roasting at noon to freezing at midnight".
- Said as facts: a camel's thick coat keeps the heat out on hot desert days; a camel's long legs keep its body up, away from the hot ground; desert
  nights are much cooler than desert days.
- NOT said as facts: that a camel's shade cools a bird, how shadows move with the sun (the dune's shade getting smaller is shown as the story's),
  camels and shade in general (no page read today says it). The premise's facts line ("thick coat on its back protects it from the hot sun") was
  said as the pages put it: the coat keeps the HEAT out.

## What was built
- Episode `studio/cartoon/episodes/za_ep27.py` ("beat": True, the main intro right after the 2-shot hook and as the last four shots, Milo's
  `intro.SUBSCRIBE_LINE` goodbye as the shot before the closing intro; the story's goodbye "What a cool, calm night in the desert! See you on the
  next adventure, friends!" has no "Bye-bye"). Voices as za_ep23 (Sandy af_sarah pitched, Milo af_heart). Mama camel has no voice.
- Art `studio/cartoon/art_za_ep27.py`: new places hotdunes (midday dunes, big sun, heat lines), smallrock, cactusspot, bigdune, dusk; art.py's
  night for the ending. Props: hotsun, saguaro (three arms, with its thin shade), duneshade, shade (Sandy's), coatboard, legsboard. Reused:
  think_bulb (za_ep13), sunmoon (za_ep22), paper boards, hearts.
- Story: hook (Milo too warm under the big sun: "Can Sandy find some shade? The desert sun is so hot today!") and a first question with answer
  signs at about 6 s (SUN / SHADE), the intro, goal (Milo needs a shady spot; Sandy helps), obstacle 1 (a little rock: only his feet fit),
  obstacle 2 (a tall cactus: long thin shade, but prickly, they do not go close), obstacle 3 (the big dune's cool shade gets smaller as the sun
  moves), low moment (Milo tired, Sandy a little sad; "let's think together"), solution (Sandy's own idea: "I am big, I can make my own shade";
  she stands beside Milo and her shade covers him; her coat and long legs mean she is okay in the sun), rhyme said by Sandy, tune on
  instruments, cool evening, Mama comes and nuzzles Sandy, "your own idea", recap questions, the closing rhyme at night, end tune, goodbye,
  like-and-subscribe. Copy-me: make yourself small, arms up like a cactus, stand tall on tiptoes; counting: three cactus arms. 15 questions with
  answer signs. Nobody is hurt, lost, crying or trapped; nobody touches the cactus.
- Thumbnail `brand/zoo/thumb_za_ep27.jpg` ("SO COOL!", none of the title's words; thumb.py checked): Sandy with Milo in her shade on the hot sand,
  the sun top left. Looked at full size and at 168x94 (`studio/cartoon/out/za_ep27/look/thumb_small_x4.png`).

## Checks before the render
- Plan check: exit 0, 337.2 s (main intro at 12.8 s and 321.6 s, 30 s together: own content about 307 s), 55 shots, 6 story places + intro +
  3 boards, 15 questions (longest 55.4 s without one), every story beat, words 627/627, sync 54/54 cuts on the half-beat, 8/8 songs on a
  beat, no suspect word, over_6s [], fails []. Run again after every change and once more right before "to_upload".
- `listen.py --episode za_ep27` (before the render): C major (fit 0.96), no clicks, no silences, tempo 95.2 vs 96. CLASH lines: the bed's E4 + F2
  (27.4, 77.4, 137.4, 187.4, 257.4, 287.4 s; the known 3D-lessons bed case) and B4 + C6 for 0.22-0.26 s at 113.8, 163.3, 213.5 s (the answer-sign
  reveal's bell, in question shots); none inside the tune shots (231.9-242.5 s, 300.0-305.6 s). Picture looked at
  (`studio/listen/out/za_ep27_music_stem_listen.png`). listen.py measures, it does not hear.
- Stills (all in `studio/cartoon/out/za_ep27/look/`): end of every non-intro shot (r1, r2), the changed shots again (r3, r5, r6, r7), the middle of
  every shot plus every question 1.1 s before its cut (m1), the changed shots at start, middle and end (r4, r5, r7). No 9:16 stills (no Shorts).

## Defects found and fixed (each seen fixed in a later still or frame)
- Stills r1: Milo inside Mama's head (goal wide, closing rhyme, end tune, goodbye), inside Sandy's legs (solution shots, cool evening), on the sun
  (setting off), behind a sign (first question); words on the sun (hook), on Sandy's face (copy-me small, arms up), cut by the top edge (tune, end of
  the push-in); the cactus cut at the top (now scale .8) and the count numbers not beside the arms; the dune's shade and the cactus's shade too faint
  to see (darker, wider); the long-legs board cut at the bottom; Sandy walking in from the wrong side and facing away from Milo; hearts cut at the top;
  Mama cut at the right in the goodbye.
- Stills r2-r6: Milo at the frame edge in the hook, the first question's SUN sign on the sun (now framed on Milo alone on the hot sand), Milo
  overlapping Mama and the sun while setting off (now above, between them), Milo on Sandy's head mid-walk (little rock, tall cactus).
- Render 1 frames and pace_check: 8.2 s without a change in the cactus question (107-115 s) and 8.5 s in the tiptoes copy-me (215-223.5 s): Milo
  now flies and Sandy looks inside both; the sun cut by the top edge as it moved (now moves sideways only); Sandy's head cut at the right in the
  "bigger or smaller" question; the camel's head on the long-legs board touching the top. Rendered again (render 2); timeline identical (337.2 s).

## Render and finished file (render 2)
- Render in 4K (tmux, about 40 min each; the first attempt was lost when the workspace restarted, so three starts in all): `--check4k` 3840x2160;
  `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 7.8 s; "same shot" 9 stretches over 8 s, longest 15.2 s: board and tune shots);
  `watermark.py check`: MARK yes; corner sheet (`look/corner_tl2.jpg`, every 5 s) looked at: under the mark only sky, the sun's glow and edge, board
  paper, the iris wipe's blue and the corners of signs and words passing below it; `bookends.py check`: intro at both ends.
- Frames of render 1 (`look/fs1_*.jpg`, 117 frames) and of render 2 (`look/fs2_*.jpg`, 117 frames): middle and end (0.3 s before the cut) of every
  shot, every question 1.1 s before its cut (the check mark is on the right answer each time: SHADE, COAT, SMALL, NO, SMALLER, SAD, SANDY, LEGS,
  NIGHT, COAT, LEGS), the rhyme, both tune shots, the like-and-subscribe goodbye, the end of each intro shot.
- `listen.py` on the render: -15.3 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (even level). With the speaking
  voice in the file it judges level and silences only. listen.py measures, it does not hear.
- AV1 `cartoon/za_ep27.mp4` (about 26 min): AV1 + AAC, 3840x2160, 337.25 s, 79 MB; `--check4k`, MARK yes, BOOKENDS yes.
- `review.py cartoon/za_ep27.mp4`: PASS; contact sheet looked at (`studio/zoo3d/finished/review_za_ep27.png`). Its row in docs/REVIEW_LOG.md is not
  committed by this build (a build writes only its own files).
- Hashtags: `hashtags.py --topic "#Camel #Desert #Shade"` -> #TheAnimatedZoo #Camel #Desert #Shade #KidsCartoon #KidsLearning; `--check` OK.
- `toon.py za_ep27 --plan` once more right before "to_upload": exit 0, fails []. `upload_guard.py cartoon/za_ep27.mp4`: OK TO UPLOAD (10 of 20 uploads
  in the last 24 hours by the commit log).

## Not checked / kept
- How anything sounds: Milo's and Sandy's voices in these lines, the two tunes, pronunciation. listen.py measures, it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (render 2's frames were looked at; the AV1 checks are 4K, mark, bookends and review's sheet).
- The new places (midday dunes, little rock, tall cactus, big dune, sunset) are a first look for the owner.
- No 9:16 stills (an adventure has no Shorts). No dub tracks (the owner's voice gate).
- Kept, small: the iris wipe starts as a small blue dot in the last 0.3 s before an iris cut (engine behaviour, seen at 62, 84, 115 and 290 s); the bed's
  E over F lines and the reveal bell; the hook's sun sits near the watermark's right end in the setting-off shot (sun only, nothing else under the
  mark); Milo's "happy" face closes his eyes (contented look) in the shade shots; in the first question (where can Milo rest?) the sun is out of the
  picture, the heat lines show the heat; "HOT GROUND" touches the board's sand bar.
- Story liberty noted: Sandy's shade lies beside her although the sun is high; the dune's shade shrinking as the sun moves is shown, not taught.
- Overlap noted: za_ep23 (Dec 2, "Can Sandy Find the Desert Flowers?") is the same cast and desert; different facts and story. `upload_guard.py`
  printed OK (no camel upload on Dec 3).
- `upload_guard.py --audit` was not run (the daily run runs it).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 3 3:30 PM and puts it into its playlists).
