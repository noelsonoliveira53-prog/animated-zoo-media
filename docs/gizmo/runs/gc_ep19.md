# gc_ep19 "How Do Snowflakes Form? Gizmo Explains" (Gizmo daily run, Dec 11 9:56 PM to Dec 12 ET, session_014CFVfWH25ftXXW1FSLzSat)

## Result in one line
A new 2D explainer on how snowflakes form (Gizmo's main intro at both ends) and its three Shorts were built and checked,
and scheduled on Gizmo Explains: explainer b_zV4MOuTSU Dec 14 2:10 PM; Shorts FBToaOttrtM Dec 15 7:10 PM, ly64R2pgKk4 Dec 16 12:10 PM,
fW1TwweRbhY Dec 17 8:10 AM (review.py PASS x4, upload_guard OK TO UPLOAD x4).

`upload_guard.py --audit --channel gizmo` at the start: 72 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "How Do Snowflakes Form?" (angle "water vapor freezes on a tiny speck in a cloud; six sides"), id gc_ep19; claimed in d4ff316.
The clone in /home/claude was already there (a full, non-sparse checkout from earlier runs, about 30 GB free): updated, not cloned again. The machine was
fresh (setup.sh and hyperframes installed first). 2 CPU cores: each explainer render about 36 min, each Short about 10-12 min, AV1 about 25 min.

## Files
- `cartoon/gc_ep19.mp4`: AV1 3840x2160, 365.9 s (own content about 336 s + Gizmo's intro 2 x 15 s at 18.4 s and about 350 s), 59 cuts, 19 questions with
  answer signs (16 in the parts + 3 quiz).
- `cartoon/gc_ep19_short1.mp4` "Where Does a Snowflake Start?" 92.4 s, `_short2` "How Does a Snowflake Grow?" 89.3 s, `_short3` "Are Two Snowflakes Ever
  the Same?" 94.6 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep19.jpg` (SIX ARMS!: one big snowflake), `_short1` (DUST!: the speck of dust in the magnifier with vapor dots),
  `_short2` (BRANCHES!: the crystal with arms and branches), `_short3` (UNIQUE!: two different snowflakes); thumb.py word check passed, no mark; looked at
  full size and the main one at 168x94 (r1: the flake too small; r2: Short 3's flakes cut at the sides and the word on the flake's arm tip; r3 fixed).
- Hashtags on all four: #GizmoExplains #Snowflakes #Snow #Winter #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep19.py` (props only: a cold cloud with a thermometer under the freezing mark and falling snow; the speck of dust in a round
  magnifier with vapor dots, a six-sided ice crystal, six arms and branches; a snowflake whose arms are counted with number badges; a cloud with one flake
  that falls to snowy ground; three crystal cards plate / star / needle; two snowflakes that differ; three crystals that stick together; a clear crystal
  next to a white heap with light bouncing off it), `studio/cartoon/episodes/gc_ep19.py` (uses gc_ep03's cloud, speck drawing and winter window, gc_ep07's
  thermometer and snowy yard). Places: glab, gbench, gsnow, gpark, gtrack, gwindow (winter window, Gizmo hidden), the board.

## Facts (read at the source on Dec 11 2026, quotes at the top of the episode file)
UCAR Center for Science Education "What Are Snowflakes?", SciJinks (NOAA/NASA) "How Do Snowflakes Form?", Science News Explores "Explainer: The making of
a snowflake", Met Office "Snowflakes", Caltech (K. Libbrecht) "A Snow Crystal Primer": all five loaded (the page reader's stored copies). Not said: any
temperature number (the thermometer shows only the 0°C / 32°F mark), how many crystals a flake can hold, sizes, speeds in numbers, supercooled drops.
Safe: copy-me actions are wiggling fingers up high, arms out and a slow sway, drawing a snowflake in the air; nothing about eating or licking snow.

## What was looked at
- Plan check: pass (365.8 s, 678/678 words placed, 59/59 cuts on the half-beat, intro tunes 6/6 on a beat). First version 371.5 s with parts 90.3 / 85.0 /
  93.4 s and two unplaced words ("Brr!" read too long; "A speck of dust! Water vapor freezes onto it." left a word unplaced): "Brr!" taken out, the line
  reworded with "The", lines shortened. Parts 88.4 / 85.3 / 89.7 s; Shorts 92.4 / 89.3 / 94.6 s.
- `listen.py --episode gc_ep19` before the render: C major (fit 0.97), no click, no silence; CLASH lines only the bed's known E over F (and E4 + F4) and
  B4 + C6 (the bed's G-into-C change), none inside a tune shot (the intros). Picture looked at.
- Stills: every shot in 16:9 (r1-r2, changed shots r3-r7), every Short shot in 9:16 at its end (r1) and at its middle (r2, all three Shorts), changed
  shots again (r3). Defects 1-3.
- Explainer render 1: frames of every shot end and every question's middle looked at: defect 4. Render 2: --check4k, pace longest 7.1 s (0 over 8), MARK
  yes and corner sheet looked at (nothing that matters under the mark), BOOKENDS yes, 83 frames looked at, listen.py on the file (no click, no silence,
  -16.0 LUFS, true peak -1.3 dB; picture looked at; it measures, it does not hear). AV1 file: see below.
- Shorts: --check4k 2160x3840, pace longest 6.2 / 6.2 / 4.0 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at,
  listen.py on each (no click, no silence, about -16 LUFS, pictures looked at).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): every board prop too small (the falling flake, the speck, the vapor dots, the hexagon, the thermometer labels); QUIZ TIME! on the lab
   shelf jars. FIXED (props about 20-40% bigger, speck 1.7x, dots 24 px, crystal r 108), stills again.
2. Stills r2-r5 (16:9): the hook cloud's ring cut at the frame top by the push-in; COLD! / SNOW! / CLOUD! on the ring; 32°F on the ring; LET'S GO!,
   BRANCHES!, THAT'S HOW! on the magnifier, then (moved top-left) on the watermark corner and cut at the frame edge; DIFFERENT! and CLEAR! on the rings;
   ONE OF A KIND! on Gizmo's antenna; the snow heap's ring into the caption band. FIXED (cloud prop lower and right, bigger ring, thermometer moved,
   words placed clear), stills r3-r7.
3. Stills r1 (9:16): the caption sat on the bottom of the magnifier, the count flake's "4" badge and the snowy ground in board shots. FIXED (9:16 board
   props higher and a little smaller), end and middle stills of every Short shot again.
4. Explainer render 1 (frames): BRANCHES! cut by the right edge at the end of the push-in (155 s), CLEAR! touching the frame top (274 s), QUIZ TIME!
   touching Gizmo's antenna (306 s). Stills at the shot end did not show the cut (the render's push-in ends closer than the still). FIXED, rendered again.
5. Left: COLD! and CLOUD! touch the cloud's ring (48 s, 342 s); in Short 1's hook the two-line caption sits over the falling snow for about 2 s.
6. OPEN (known, every build): a short level dip right before the closing intro (about 349 s), seen in the listen picture, not flagged by listen.py.

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "vapor", "pollen" and "crystal" sound (not phonemize-checked).
- Motion (vapor moving in, the crystal and arms growing, the flake falling, the crystals sticking) was looked at in still frames only, not at speed.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-18). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Dec 12 about 12:45-1:10 AM ET: no Zoo upload commit in the hours before (last Zoo commit 21:47, za_ep50 listen files); upload_guard printed OK TO UPLOAD for each;
Studio showed no limit message. Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains"
and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = 4333436 (the to_upload commit),
__PLAN = upload_plan_gizmo_v3.json (studio-upload2.js helpers pasted with zmeta reading __PLAN and zup checking Gizmo's name and id); zlive live = [] for all four
titles (Videos list 27 rows with gc_ep18 as control, Shorts list 30 rows with gc_ep18's Short 1 as control); each armed file's size matched the local file (Short 2's
first zup was refused for a size I had typed wrong, the silent file's; nothing was armed; re-run with the right size); made for kids, custom thumbnail (data: image in
the dialog); date by clicking the day in the open calendar, time by ztime + typing + Return. On the explainer the "blank click" at (420, 320) landed on the
"Save or publish" box and folded the Schedule section (no visibility was picked: all three radios read false); it was opened again by script and read Dec 14 2:10 PM
before Schedule; for the Shorts the blank click went to the footer (620, 530). The "still checking your content" notice (explainer, Shorts 1 and 3) acknowledged with
Got it; each confirmation read; ids committed one by one (2f1e75b, b346880, 6b1aab3, ab4c905):
explainer b_zV4MOuTSU Dec 14 2:10 PM; Shorts FBToaOttrtM Dec 15 7:10 PM, ly64R2pgKk4 Dec 16 12:10 PM, fW1TwweRbhY Dec 17 8:10 AM. The Shorts list then showed
the three rows "Scheduled" Dec 15/16/17; the Videos list showed the explainer row "Pending" (still processing 4K at the time; the confirmation read "will be set to
public on December 14, 2026 at 2:10 PM"). Studio switched back to The Animated Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
