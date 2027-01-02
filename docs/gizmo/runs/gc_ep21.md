# gc_ep21 "How Does a Caterpillar Become a Butterfly? Gizmo Explains" (Gizmo daily run, Dec 13 9:43 PM to Dec 14 about 1:50 AM ET, session_014CFVfXUjKPE9tkEw62S4Sj)

## Result in one line
A new 2D explainer on the butterfly life cycle (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer z8R7brzAyf0 Dec 16 2:10 PM; Shorts UEfrAqaEbdQ Dec 17 7:10 PM, AmDWZDD982o Dec 18 12:10 PM, SQRTRT3x80k Dec 19 8:10 AM
(review.py PASS x4, upload_guard OK TO UPLOAD x4).

`upload_guard.py --audit --channel gizmo` at the start: 80 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "How Does a Caterpillar Become a Butterfly?" (angle "egg, caterpillar eats and grows, chrysalis, butterfly"), id gc_ep21; claimed in be68837.
The clone in /home/claude was already there (a full, non-sparse checkout of the lean main, about 27 GB free): updated, not cloned again. Fresh machine:
setup.sh and hyperframes installed first. 2 CPU cores: explainer render about 44 min (twice), each Short about 11 min, AV1 about 30 min.

## Files
- `cartoon/gc_ep21.mp4`: AV1 3840x2160, 359.0 s (own content about 329 s + Gizmo's intro 2 x 15 s at 15.9 s and 349.1 s), 63 cuts,
  21 questions in the plan count (9 in the parts with answer signs + 3 quiz, the rest copy-me / say-it shots).
- `cartoon/gc_ep21_short1.mp4` "Where Do Caterpillars Come From?" 89.0 s, `_short2` "What Is a Chrysalis?" 92.6 s, `_short3` "What Does a New Butterfly Do?"
  90.7 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep21.jpg` (CHANGE!: caterpillar, arrow, butterfly), `_short1` (TINY EGG!: the leaf with the egg and its close-up),
  `_short2` (INSIDE!: the chrysalis with the butterfly showing in its window), `_short3` (WINGS!: the new butterfly beside the empty chrysalis); thumb.py
  word check passed, no mark; looked at full size and the main one at 168x94 (r1: Short 1 leaf and Short 3 wing cut at the right edge; r2 whole).
- Hashtags on all four: #GizmoExplains #Butterfly #Caterpillar #LifeCycle #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep21.py` (props only: caterpillar, monarch butterfly with wing groups, pair, life-cycle wheel, leaf with a tiny egg and its
  close-up and the baby caterpillar, munching caterpillar with leaf pieces that go, caterpillar on a twig with its old skin and five counting dots, hanging
  caterpillar and jade chrysalis with a window and sparkles, new butterfly with crumpled wet wings that open, butterfly on a flower with the coiled / straight
  tube, butterfly laying eggs with a loop arrow), `studio/cartoon/episodes/gc_ep21.py`. Places: glab, gbench, gpark, gtrack, gmeadow, the board.

## Facts (read at the source on Dec 13 2026 by the page reader; quotes at the top of the episode file)
USDA Forest Service "Monarch Butterfly Biology", Butterfly Conservation "Life Cycle of Butterflies and Moths", AMNH "Butterfly Metamorphosis", Florida
Museum "Butterfly Life Cycle", USFWS "Spreading Milkweed, Not Myths", Michigan State University "Eastern monarch butterfly", Missouri Department of
Conservation Xplor "Nature's Exclamation Points", National Wildlife Federation "Monarchs" (kids PDF). All nine loaded; ASU Ask a Biologist was read only in
part, so nothing is said from it alone. Not said: egg counts (the pages differ), a caterpillar's number of days (no page gives one for monarchs), "J",
the word proboscis, tasting with feet (not found). "Up to two hours" (wings drying) is the Florida Museum's figure; "about four days" (eggs) is USDA's
for monarchs; "most caterpillars shed their skin five times" is Butterfly Conservation's. Safe: copy-me actions are pretend munching, a wriggle in place,
curling up and staying still, opening the arms and flapping; nobody touches or catches a caterpillar or butterfly.

## What was looked at
- Plan check: pass (359.0 s, 649/649 words placed, 63/63 cuts on the half-beat, intro tunes 6/6 on a beat). r1: parts 81.9 / 93.4 / 90.6 s and one word not
  placed ("A chrysalis! It hangs very still..."); lines rewritten; r2 another word ("...wriggles out of it."); r3 parts 84.7 / 89.1 / 86.3 s, 649/649.
- `listen.py --episode gc_ep21` before the render: C major (fit 0.98), no click, no silence; CLASH lines only the bed's known E4 + F2 (77, 97, 137, 307,
  317 s), none inside the intro tune shots. Picture looked at.
- Stills: every shot in 16:9 (r1-r3, changed shots r4), every Short shot in 9:16 (r2-r3, changed shots r4). Defects 1-3.
- Explainer render 1: frames of every shot end and every question's middle (85 frames): defect 4. Render 2: --check4k, pace longest 6.5 s (0 over 8), MARK yes
  and corner sheet (Gizmo's mark) looked at (nothing under it), BOOKENDS yes, frames at the fixed places looked at (146-148 s count, 255.5 s straw word),
  listen.py on the file (no click, no silence, -16.2 LUFS, true peak -1.4 dB; picture looked at; it measures, it does not hear). AV1 file: 4K check,
  BOOKENDS yes, MARK yes, three frames looked at.
- Shorts: --check4k 2160x3840, pace longest 7.2 / 6.5 / 6.8 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at,
  listen.py on each (no click, no silence, -16.0 / -16.2 / -16.2 LUFS; Short 1's picture looked at, Shorts 2-3 pictures not opened).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): every question pull-out prop too small (leaf, baby caterpillar, chrysalis, new butterfly, flower), the baby caterpillar tiny;
   UPSIDE DOWN!, LIKE A STRAW, BIG CHANGE! and 4 STAGES! cut at the right edge. FIXED r2-r3.
2. Stills r2 (9:16): words at the bottom (p .76-.78) sat on the caption (5 TIMES!, UPSIDE DOWN!, CHRYSALIS!, INSIDE!, WRINKLED!, DRY!); EAT AND GROW!,
   BIG CHANGE! and CHRYSALIS! at the bench (p .32) cut at the left edge; question props small. FIXED r3.
3. Stills r3 (9:16): words moved to the top then sat on the twigs of the hanging / emerging props; 16:9 answer signs touched the twig ends. FIXED r4
   (props lower in 9:16, twig shorter, question props moved right in 16:9).
4. Explainer render 1 frames: the fifth counting dot appeared alone before the count (146 s): the cue "w:five!:1" took the first "five" ("five times").
   FIXED ("w:five!:2", the CLAUDE.md rule: punctuation does not tell two words apart); LIKE A STRAW! touched the butterfly's wing. FIXED; rendered again.
5. Thumbnails r1: the leaf (Short 1) and the wing (Short 3) cut at the right edge. FIXED.
6. Left: answer signs touch the leaf on the twig in the chrysalis questions (170 s, 189 s, 318 s) and the twig end in question 7 (228 s); LIKE A STRAW!
   touches a petal (255 s); in Short 3 the CUP sign touches the butterfly's feeler tips (52 s); in Short 2 a sparkle touches the caption (64 s);
   the bench words in 9:16 sit over the lab monitor.
7. OPEN (known, every build): a short level dip right before the closing intro (about 343 s).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "chrysalis", "metamorphosis" and "milkweed" sound
  (not phonemize-checked).
- Motion (munching, the leaf pieces going, the wriggle, the chrysalis appearing, the wings opening, the tube uncoiling) was looked at in still frames only.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-20). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Dec 14 about 1:00-1:45 AM ET: no other commit in the 40 minutes before; upload_guard printed OK TO UPLOAD for each; Studio showed no limit message.
Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL id
UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = 538f427, __PLAN =
upload_plan_gizmo_v3.json; zlive live = [] for all four titles (Videos list 29 rows with gc_ep20 as control, Shorts list 30 rows with gc_ep20's Shorts as
control); each armed file's size matched the local file; made for kids, custom thumbnail (data: image in the dialog); date by clicking the day in the open
calendar, time by ztime + typing + Return. On the explainer the "blank" click at (420, 320) landed on "Save or publish" and folded the Schedule panel
(no visibility chosen): it was opened again by script, date and time read back unchanged, then Schedule. For the Shorts the blank click went to (500, 175)
(the Visibility heading) and nothing folded. The "still checking your content" notice acknowledged with Got it. Ids committed one by one (71445b9, 60ffc4d,
a709133, c84ea34). The Shorts list then showed the three rows Scheduled Dec 17/18/19. Studio switched back to The Animated Zoo and its name and id
(UC1YuY8nqnViTtm85qxE_M1w) read.
