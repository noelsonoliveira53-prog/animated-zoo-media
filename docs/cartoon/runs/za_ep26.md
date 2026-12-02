# za_ep26 "Can Mango Find the Sweetest Fruit?" (cartoon adventure, Jungle week 5: the fifth Mango story)

Slot: Dec 3 2026, 1:30 PM ET (tomorrow's afternoon slot: the 6:31 AM daily run uploads it). Claimed Dec 2 by the scheduled 8:43 AM adventure build
(https://claude.ai/code/session_014CFVfVPPYWHQLmAQT8NVTq; claim commit 7200809, about 8:50 AM ET). Status: see the end of this note.

## Setup and claim
- The session started with an existing full (non-sparse) checkout of main (detached HEAD, clean). It was NOT re-cloned light: `git checkout main`
  and `git pull --rebase` brought it to the newest main; 16-18 GB were free throughout. cartoon/zintro.mp4 was already in the checkout.
  `studio/zoo3d/setup.sh` ran OK; the Python packages load; hyperframes was missing and was installed (`npm i -g hyperframes@0.8.231`).
- `upload_guard.py --next adventure` first printed no title: every THEMES adventure had a plan entry. Five new adventure themes were written into
  docs/cartoon/build_plan.py (one each for savanna, jungle, desert, farm, night forest: "Can Tumble Play Hide-and-Seek?", "Can Mango Find the Sweetest
  Fruit?", "Can Sandy Find Some Shade?", "Can Clover Find the Hen's Eggs?", "Hazel and the Little Glowing Lights"; facts marked V, to be read on the
  build day). --next then printed za_ep26, Dec 3 1:30 PM, "Can Mango Find the Sweetest Fruit?"; unfinished_first was empty.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 9:20 AM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- National Geographic Kids, Spider Monkey: "During the day, the spider monkey searches for fruit, which makes up the main part of its diet."
- National Geographic, Spider monkeys: "This animal's diet consists mostly of fruits ..."; of the tail: "It can support a spider monkey's full body weight and
  allows them to hang onto branches, freeing their hands so they can climb, forage, and eat."
- Los Angeles Zoo, Geoffroy's spider monkey (both of its pages): "Their diet is 80 percent fruit with some young leaves and flowers."; "Their keen color
  vision allows them to select the best fruit."
- IFAW, Spider monkeys: "... spider monkeys primarily sustain themselves on a diet rich in fruits."
- Said as facts: fruit is a spider monkey's main food; spider monkeys see colours very well and that helps them pick the best fruit; a spider monkey's
  tail can hold its whole body, so both hands are free to pick and eat.
- NOT said as facts: that golden means ripe for every fruit (the green "not ready yet" fruit and the golden fruit are this story's, shown, not taught);
  "sweetest" (the story's word); sharing as monkey behaviour; what elephants or birds eat. The premise was changed where no page backs it or it would not
  show: obstacle 2 is a tree with only flowers (not "too high"), obstacle 3 is a fruit at the end of a long thin stem far below the branch (arms too
  short, stem too thin), the third "too sour" was dropped.
- A first attempt to read the pages failed (the page reader refused URLs that had not come from a search in the session); after a web search the same
  pages were read in full.

## What was built
- Episode `studio/cartoon/episodes/za_ep26.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE`
  goodbye as the shot before the closing intro; the story's goodbye "What a sweet picnic in the jungle! See you on the next adventure, friends!" has no
  "Bye-bye"). Voices as za_ep22 (Mango af_bella pitched, Tumble am_puck pitched, Milo af_heart).
- Art `studio/cartoon/art_za_ep26.py`: new places canopy_green (the treetops with a tree full of green fruit), jungle_picnic (art2 jungle with more sky
  and a picnic blanket), canopy_hang (art2's canopy as a second stage for Mango hanging by her tail); props hangfruit (a golden fruit on a long thin
  stem), stem, greenfruit, goldfruit, halves (a fruit in three pieces on a leaf), piece, colourboard (green fruit with a clock / golden fruit with
  sparkles), fruitpile. Reused: Mango (art2 monkey and monkey_hang), Tumble, Milo, blossom and green_fruit/flower (zc_ep06), think_bulb (za_ep13),
  thin twig (za_ep22, on the tail board), paper boards.
- Story: hook (the golden fruit dangling far below the branch, Mango looking: "Can Mango find the sweetest fruit in the jungle? Look, way down there!"),
  goal (picnic day: the sweetest fruit to share), obstacle 1 (a tree full of fruit, all green, hard: not ready yet), obstacle 2 (a tree in flower: no
  fruit at all), obstacle 3 (the golden fruit on a long thin stem: arm too short, stem too thin to climb), low moment ("maybe I can't get the sweetest
  fruit", a little sad; Milo stays), solution (her own idea: her tail can hold her whole body; she hangs down and picks the fruit with both hands free),
  back at the picnic: three pieces (Tumble, Milo, Mango), rhyme said by Mango, tune on instruments, "your own idea", recap questions, closing rhyme and
  tune, goodbye, like-and-subscribe. Copy-me on the spot: shake your head, sniff a flower, stretch your arm down, squeeze your hands, rub your tummy.
  14 questions with answer signs. Nobody is hurt, lost, crying or trapped; Mango holds on with her tail the whole time, nobody falls.
- Thumbnail `brand/zoo/thumb_za_ep26.jpg` ("YUM!", none of the title's words; thumb.py checked): Mango hanging by her tail from the branch, the golden
  fruit in her hand. Looked at full size and at 168x94 (`studio/cartoon/out/za_ep26/look/thumb_small_x4.png`).

## Checks before the render
- Plan check: exit 0, 352.2 s (main intro at 5.9 s and 336.2 s, 30.4 s together: own content about 322 s), 57 shots, 5 places + intro + 3 boards,
  14 questions (longest 54.7 s without one), every story beat, words 667/667, sync 56/56 cuts on the half-beat, 8/8 songs on a beat, no suspect word,
  over_6s [], fails []. Run again after every change and once more right before "to_upload".
- `listen.py --episode za_ep26` (before the render): C major (fit 0.95), no clicks, no silences, tempo 95.3 vs 96. CLASH lines: the bed's E4 + F2
  (67.4, 77.4, 157.4, 247.4, 297.4 s; the known 3D-lessons bed case) and C6 + B4 for 0.26 s at 123.3 and 303.4 s (the answer-sign reveal's bell, in
  question shots, as in za_ep22); none inside the tune shots (270.6-280.6 s, 315.6-320.6 s). Picture looked at
  (`studio/listen/out/za_ep26_music_stem_listen.png`). listen.py measures, it does not hear.
- Stills (all in `studio/cartoon/out/za_ep26/look/`): end of every shot (r1, r2), the changed shots again (r3, r4, r5, r6), the middle of every
  non-intro shot (m1), every question and copy-me 1.1 s before its cut with both signs or the check mark up (q1).

## Defects found in the stills and fixed (each seen fixed in a later still)
- Round 1: Mango cut at the top of the frame in the hook, "reaches down", the stretch copy-me and the "climb the thin stem" question (cameras too low
  for a monkey on the branch with a fruit far below): wider, higher cameras; the stem question shows the fruit and stem only. The green fruit she
  sniffs sat on her eye: it now comes down beside her cheek. The light bulb of her idea was below the picture. Milo cut at the top (green-tree wide,
  flower tree, "a little sad", "let's think together", hang shots, three pieces, tummy copy-me, tune, closing rhyme): moved or hidden. Words on the
  caption or on Milo ("WAY DOWN!", "GREEN!", "GOLDEN!", "THE BEST FRUIT!", "RIGHT HERE", "YOUR IDEA!", "UP, UP, UP!", "SNIFF!" on the flower). The
  tail board's "bar" was the vertical stem (now za_ep22's thin twig, Mango bigger). The picnic fruit pieces were too small to count (now twice as big).
  The picked fruit sat on Mango's face and floated away from her hand: Mango now hangs right of the stem, so her reaching hand ends on the fruit, and
  the fruit stays in her hand in the squeeze copy-me (no swing there).
- Round 4-5: in the climb shot Milo started inside Tumble's head and Mango climbed in mid-air: Milo starts above, Mango climbs the tree trunk at x 1500.
- After render 1 (frames of the finished file): "HOLD ON TIGHT!" sat on Milo's crest in the closing rhyme (310-315 s): Milo flies lower right; stills
  at five times in the shot (r6) show it clear. Rendered again (render 2). Nothing else changed (timeline identical, 352.2 s).

## Render and finished file (render 2)
- Render in 4K (tmux, about 39 and 47 min; two renders): `--check4k` 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 6.8 s;
  "same shot" 3 stretches over 8 s, longest 13.5 s: board and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl2.jpg`, every
  5 s) looked at: under the mark only sky, leaves, tree trunks, board paper and the corners of signs and words passing below it; `bookends.py check`:
  intro at both ends.
- Frames of render 1 (`look/fs1_*.jpg`, 128 frames) and of render 2 (`look/fs2_*.jpg`, 120 frames): middle and end (0.3 s before the cut) of every shot,
  every question and copy-me 1.1 s before its cut as well (the check mark is on the right answer each time: FRUIT, GOLDEN, NO, NO, SAD, TAIL, THREE,
  GOLDEN, TAIL), the rhyme, both tune shots, the like-and-subscribe goodbye, the end of each intro shot.
- `listen.py` on the render: -15.5 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (even level). With the speaking
  voice in the file it judges level and silences only. listen.py measures, it does not hear.
- AV1 `cartoon/za_ep26.mp4` (about 22 min): AV1 + AAC, 3840x2160, 352.25 s, 84 MB; `--check4k`, MARK yes, BOOKENDS yes.
- `review.py cartoon/za_ep26.mp4`: PASS; contact sheet looked at (`studio/zoo3d/finished/review_za_ep26.png`). Its row in docs/REVIEW_LOG.md was not
  committed by this build (a build writes only its own files).
- Hashtags: `hashtags.py --topic "#SpiderMonkey #Monkey #Fruit"` -> #TheAnimatedZoo #SpiderMonkey #Monkey #Fruit #KidsCartoon #KidsLearning; `--check` OK.
- `toon.py za_ep26 --plan` once more right before "to_upload": exit 0, fails []. `upload_guard.py cartoon/za_ep26.mp4`: OK TO UPLOAD (10 of 20 uploads
  in the last 24 hours by the commit log).

## Not checked / kept
- How anything sounds: Milo's, Mango's and Tumble's voices in these lines, the two tunes, how "Mango", "Mmm" and "yummy" are said. listen.py measures, it
  does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (render 2's frames were looked at; the AV1 checks are 4K, mark, bookends and review's sheet).
- The new places (green fruit tree, picnic) are a first look for the owner.
- No 9:16 stills (an adventure has no Shorts). No dub tracks (the owner's voice gate).
- Kept, small: the iris wipe starts as a small blue dot in the last 0.3 s before an iris cut (engine behaviour, seen at 5.6, 55.6 and 93.1 s); the bed's
  E over F lines and the reveal bell C6 + B4; the thumbnail shows the solution (Mango hanging with the fruit) while the first shot shows the fruit far
  below Mango on the branch (same fruit, same branch); Mango's hair tufts touch the thumbnail's bottom edge; the same jungle tune notes as za_ep22's
  shape (new notes, same chords).
- Overlap noted: zc_ep06 (live lesson "What Does a Monkey Eat All Day?") also teaches fruit as the main food and colour vision for the best fruit;
  upload_guard did not count it as the same topic (a story, not a lesson; different title), and this episode's lesson is the tail and the story.
- `upload_guard.py --audit` was not run (the daily run runs it).

Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it on Dec 3 1:30 PM and puts it into its playlists).
