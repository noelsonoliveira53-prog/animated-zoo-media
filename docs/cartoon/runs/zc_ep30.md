# zc_ep30 "Whose Tail Is This? Guess With Milo" (Guess With Milo, lesson + 3 Shorts)

Claimed, written and finished Dec 5 2026 by the scheduled 1:47 AM lesson build (https://claude.ai/code/session_014CFVfVNYCDLgv9XX1PQp3R), between about 2:00 and 6:45 AM ET. Not uploaded: the daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` first said every THEMES lesson title had a plan entry: five new lesson titles were written into `docs/cartoon/build_plan.py` (desert "How Do Camels Keep Sand Out?", guess "Whose Tail Is This? Guess With Milo", arctic "Where Do Polar Bear Cubs Sleep?", farm "Why Do Sheep Have Woolly Coats?", night forest "What Do Hedgehogs Eat at Night?"); `--next` then handed out the Guess With Milo one.
- Lesson Dec 6 5:30 PM; Shorts Dec 18, 19 and 20 at 7:30 AM (claimed in 751116b).
- Shorts: 1 "Whose Striped Tail Is Swishing? Guess With Milo" (band WHOSE STRIPY / TAIL?), 2 "Whose Tail Curls Around the Branch? Guess With Milo" (WHOSE CURLY / TAIL?), 3 "Whose Fluffy Tail Is in the Snow? Guess With Milo" (WHOSE FLUFFY / TAIL?).
- Setup: the working folder already held a full clone (not sparse); worked there, `git pull` first (up to date), videos added with a plain `git add`.

## What was built
- `studio/cartoon/episodes/zc_ep30.py`, `studio/cartoon/art_zc_ep30.py` (new props only: tall bush, the three clue tails `ztail` / `mtail` / `ftail`, snowdrift, flies, question mark; no character, rig or place redrawn).
- Cold open on the striped tail swishing out of a bush with flies around it, "Look! A tail is swishing behind the bush! Whose tail is it?", first answer signs (BIG / TINY) by 0:10; Milo's name and "Guess With Milo" once after the hook; main intro after the hook (16.6 s) and as the last four shots; `SUBSCRIBE_LINE` right before the closing intro; `"beat": True`.
- Parts: 1 zebra (swishes its tail to brush away flies; zebras stand close together and the tail swishes the flies off a friend; grassy plains of Africa; eats grass), 2 spider monkey Mango (the tail grabs and holds on like an extra hand; longer than her body; hangs upside down, hands free for fruit; swings tree to tree), 3 Arctic fox (lives where it is cold and snowy; wraps its fluffy tail around its body like a blanket when it sleeps, which keeps it warm). Each part opens on its tail with the animal hidden, two answer signs and thinking time before the reveal. Quiz (3), recap, goodbye to the three friends (no "Bye-bye"), like-and-subscribe, intro.
- Facts read at the source today, about 2:10-2:25 AM ET: SDZWA Library plains zebra behavior, Taronga Zoo, Dublin Zoo, Nat Geo Kids spider monkey and Arctic fox, Central Florida Zoo, SDZWA monkeys, IFAW (verbatim quotes and what was left out in the episode docstring). The San Diego Zoo zebra and giraffe animal pages and the SDZWA zebra characteristics page could not be read (the page reader was refused), so nothing from them is said.

## Checks
- Plan check passing (666/666 words placed in the last full run, 67 cuts all on the half-beat, 6/6 songs on a beat, no suspect word, no stretch over 6 s); run again after each change. Parts 83.8 / 86.6 / 84.4 s of content (Shorts 88.8 / 91.6 / 90.1 s with their hooks).
- `listen.py --episode zc_ep30` before rendering: no clicks, no silences, key C (fit 0.97), tempo 94.9 against 96; CLASH lines only the bed's known E4 over F2 (57.4, 87.4, 217.4, 267.4, 287.4 s) and C6 + B4 for about 0.25 s at 53.3 and 203.3 s (the answer ding over the bed, known and open); none inside a tune shot (the intro tunes 16.9-28.1 and 354.4-365.6 s). Picture looked at.
- Stills of every shot in 16:9 (68) and 9:16 for the three Shorts (17/17/15), then five more rounds of the changed shots in both views.
- Lesson render 1: 4K, MARK, BOOKENDS yes; pace_check FAILED (8.8 s question 2b, 8.2 s quiz 1). Fixed: every question and quiz shot pulls out 20% (9:16 15%, canopy 6%). Render 2: pace FAILED again at quiz 1 (8.2 s, a paper board). Fixed: the flies bigger and buzzing across the board during the thinking time. Render 3 (the file): pace 0 stretches over 8 s (longest 6.8 s), MARK yes, BOOKENDS yes at both ends, corner sheet looked at (nothing under the mark).
- Frames at the middle and end of every shot of renders 1, 2 and 3 (136 each) and decoded frames of the AV1 file at the end of every shot (68) looked at: every answer reveal shows its check. AV1 `cartoon/zc_ep30.mp4` 369.6 s, 88 MB, 3840x2160, MARK and BOOKENDS yes; listen.py on it: no clicks, no silences, -15.6 LUFS, true peak -1.4 dB, picture looked at.
- Shorts (rendered once each, into `cartoon/` as rendered): --check4k 2160x3840; pace 0 stretches over 8 s (longest 5.5 / 6.8 / 5.2 s); MARK yes; corner sheets looked at (the title band sits below the mark); frames at the middle and end of every shot (32 / 34 / 30) looked at, every reveal shows its check; listen.py: no clicks, no silences, -15.4 / -15.2 / -15.3 LUFS, true peak -1.4 / -1.4 / -1.5 dB; Short 1's picture looked at.
- Thumbnails `brand/zoo/thumb_zc_ep30.jpg` (WHO?: the striped tail out of the bush, flies, Milo peeking over the bush), `brand/zoo/shorts/thumb_zc_ep30_short1-3.jpg` (SWISH!, HOLD ON!, COZY!) looked at full size and at 168x94 / 53x94; first versions had Milo and the tail cut at the edges and the fox cut at the right, fixed and looked at again; thumb.py's word check passed.
- review.py PASS on all four; contact sheets looked at. Hashtags: #TheAnimatedZoo #AnimalTails #GuessTheAnimal #AnimalFacts #KidsLearning (+ #Shorts). `upload_guard.py`: OK TO UPLOAD for all four; audit 0 failures.
- The sheets that were looked at are in `studio/cartoon/out/zc_ep30/look/`.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voice or the music. Pronunciation checked only by word alignment (no suspect word).
- New art the owner has not seen: the tall bush that hides the zebra, the three clue tails (the fox's is its own rig tail drawn 2.2 times bigger), the snowdrift, the flies.
- Left as seen (minor): the known iris-wipe circle in the last frames before iris cuts; the two zebras in part 1 stand in a row (the friend's face just behind the front zebra's tail), not head to tail; Short 1's thumbnail cuts one fly at the left edge; in Short 3's clue shots the drift is cut at the right (the tail, the clue, is whole).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- 2026-12-05: two lesson renders lost to pace_check in question shots again (8.8 s question 2b, then 8.2 s quiz 1 on a plain paper board even after a 20% pull-out). Rule: a question on a paper board needs something that travels across it during the thinking time (here the flies), a pull-out alone is not seen by pace_check on a plain board; set every question's pull-out to 20% before the first render.
- 2026-12-05: a 15% wider 9:16 pull-out under the canopy showed a strip of sky colour below the hill (question 2a): the canopy place ends about y 1360; 9:16 canopy views keep their bottom above it (the camera moved up, pull-out 6%).
- 2026-12-05: the aligner could not place "Wheee!" (and a possessive "fox's?" at the end of a line): write words the voice and aligner know ("Look at her swing!", "the fox").
- 2026-12-05: a clue tail drawn as a new shape read as a cloud or a feather in the stills; drawing the rig's own tail bigger made it read as a tail and match the reveal.
- 2026-12-05: the plan check's word-sync fail does not name the line; SYNC["unaligned"] in toon.py holds it (printed here with a small script).
