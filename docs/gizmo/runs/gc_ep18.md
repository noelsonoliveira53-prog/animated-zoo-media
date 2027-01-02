# gc_ep18 "Why Do We Need to Sleep? Gizmo Explains" (Gizmo daily run, Dec 10 9:57 PM to Dec 11 ET, session_014CFVfxHFV7ygXzGcBFRJwd)

## Result in one line
A new 2D explainer on why we need to sleep (Gizmo's main intro at both ends) and its three Shorts were built and checked, and scheduled on Gizmo Explains:
explainer FFMHOkcNo9Q Dec 13 2:10 PM; Shorts wAsFqyzvVM4 Dec 14 7:10 PM, z5ipZ0b31UY Dec 15 12:10 PM, z6SSEqXvkEA Dec 16 8:10 AM (review.py PASS x4,
upload_guard OK TO UPLOAD x4).

`upload_guard.py --audit --channel gizmo` at the start: 68 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "Why Do We Need to Sleep?" (angle "the body and brain rest and grow; kids need lots of sleep"), id gc_ep18; claimed in 9defba5.
The clone in /home/claude was already there (a full, non-sparse checkout from earlier runs, about 30 GB free): updated, not cloned again. The machine was
fresh (setup.sh and hyperframes installed first). 2 CPU cores: explainer render 36 min, each Short about 10 min, AV1 about 21 min.
topics.json had one title left after this one: five new calm topics added (bones, caterpillar to butterfly, how fish breathe, why the ocean is salty, muscles).

## Files
- `cartoon/gc_ep18.mp4`: AV1 3840x2160, 365.2 s (own content about 335 s + Gizmo's intro 2 x 15 s at 18.4 s and 349.7 s), 63 cuts, 22 questions with answer
  signs (19 in the parts + 3 quiz).
- `cartoon/gc_ep18_short1.mp4` "Why Does Your Body Need Sleep?" 91.1 s, `_short2` "What Does Your Brain Do at Night?" 92.5 s, `_short3` "How Can You Get a Good
  Sleep?" 92.2 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep18.jpg` (ZZZ!: the child asleep in bed with Z letters), `_short1` (GROW!: the child by the growth chart), `_short2`
  (DREAMS!: the sleeping child with a rainbow dream cloud), `_short3` (BEDTIME!: toothbrush, book and music cards); thumb.py word check passed, no mark;
  looked at full size and the main one at 168x94 (r1: the bed cut at the bottom and the Short 3 cards cut at the sides; fixed and looked at again).
- Hashtags on all four: #GizmoExplains #Sleep #HumanBody #HealthyHabits #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep18.py` (props only: the child asleep in bed with Z letters, slow heart and breath puff; a child by a growth chart who grows;
  a friendly brain taking in three picture cards; a dream cloud; two sleep towers, a grown-up's short one and a child's tall one, no numbers; a tired and a
  rested child; three bedtime routine cards; a bedtime clock and a tablet that turns off), `studio/cartoon/episodes/gc_ep18.py` (uses gc_ep04's bed and night
  window, gc_ep12's toothbrush). Places: glab, gbench, gpark, gtrack, gmeadow, ggarden, gwindow (night, Gizmo hidden), the board.

## Facts (read at the source on Dec 10 2026, quotes at the top of the episode file)
KidsHealth (Nemours) for kids "Why Do I Need to Sleep?" (kidshealth.org/CHOC copy), KidsHealth for parents "Kids and Sleep" (served at the Rady Children's
not-tired URL), Ask Dr. Universe (WSU) "Why does sleep feel so short?" and "How does sleeping charge us up?", AASM Sleep Education "How much sleep children
need" and the Child Sleep Duration Health Advisory, National Geographic Kids "Why do I get sleepy?": all seven loaded fully (several were the page reader's
stored copies). Not said: any number of hours (the ranges differ by age and page); the brain's "cleanup crew" (the page says "it's possible"); why we dream;
hormones or melatonin by name; naps. Not found on any page, so not said: a dark or quiet room, exercise in the day. Safe: copy-me actions are a stretch and
a pretend yawn, pointing to your head, closing your eyes with your head on your hands; no number beside a Z (IMPROVE Dec 10).

## What was looked at
- Plan check: pass (final 365.2 s, 710/710 words placed, 63/63 cuts on the half-beat, intro tunes 6/6 on a beat). First version 338.3 s with parts 71.2 /
  77.2 / 88.4 s: added a "recharge" shot and a heart question in part 1, a rested-or-tired question and its answer in part 2; quiz 1 became "who needs more
  sleep". Parts 86.6 / 88.1 / 88.4 s; Shorts 91.1 / 92.5 / 92.2 s.
- `listen.py --episode gc_ep18` before the render: C major (fit 0.97), no click, no silence; CLASH lines only the bed's known E over F (and E4 + F4) and one
  B4 + C6 at 314 s (the bed's G-into-C change); none inside a tune shot. Picture looked at.
- Stills: every shot in 16:9 (r1-r3, changed shots r4-r6), every Short shot in 9:16 (r1-r4) and every 9:16 question at its middle (2 rounds). Defects 1-4.
- Explainer render: --check4k, pace longest 5.2 s (0 over 8), MARK yes and corner sheet looked at (nothing that matters under the mark), BOOKENDS yes, 85
  frames (every shot end and every question's middle) looked at, listen.py on the file (no click, no silence, -16.0 LUFS, true peak -1.4 dB; picture looked
  at; it measures, it does not hear). AV1 file: 4K, MARK yes, BOOKENDS yes.
- Shorts: --check4k 2160x3840, pace longest 5.2 / 5.0 / 7.0 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at,
  listen.py on each (no click, no silence, about -16 LUFS, pictures looked at). Short 1 was rendered twice (defect 3).
- review.py PASS x4, contact sheets looked at (Short 1's fifth tile catches the iris disc mid-wipe, known).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): board props too small, most of all in question pull-outs; DEEP SLEEP!, REMEMBER!, BEDTIME! cut at the left edge; THAT'S WHY! and
   LET'S GO! on the Z letters; the bench camera cut Gizmo's feet. FIXED.
2. Stills r1-r3 (9:16): question props too small, then (enlarged) at the frame edges and on the caption band; bench words on Gizmo's head; the night moon cut.
   FIXED.
3. Short 1 render 1: in 9:16 question shots the caption sat on the bed's rails and the child's legs. End-of-shot stills miss it (the caption is gone by then).
   FIXED (9:16 question props inside world y about 350-1000), question-middle stills of all three Shorts, Short 1 rendered again; Shorts 2 and 3 rendered after.
4. The sleep towers grew from nothing while the heads on them stayed: taken out before the render (towers shown whole, pulsed).
5. Left: question 7 in the explainer (about 228 s), the right sign GROWN-UP touches the tall tower child's hair; QUIZ TIME! on the lab shelf jars; Short 2's
   picture cards start their flight at the caption band for about a second ("Your memories!"); Short 3's caption "Kids need more sleep than grown-ups" touches
   the tower bottoms; the night window's moon is cut by the right edge in Short 3.
6. OPEN (known, every build): a short level dip right before the closing intro (about 348 s), not flagged by listen.py.

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "recharge" and "routine" sound (not phonemize-checked).
- Motion (Z letters rising, heart and breath, the child growing, cards flying, the tablet turning off) was looked at in still frames only, not at speed.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-17). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Dec 11 about 12:20-12:40 AM ET: no Zoo upload commit in the hours before (last Zoo commit 21:57, a to_upload); upload_guard printed OK TO UPLOAD for each;
Studio showed no limit message. Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains"
and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = e9484ba (the to_upload commit),
__PLAN = upload_plan_gizmo_v3.json (helpers pasted from studio-upload2.js with zmeta reading __PLAN and zup checking Gizmo's name and id); zlive live = [] for all
four titles (Videos list 26 rows with gc_ep17 as control, Shorts list 30 rows with gc_ep17's Short 1 as control); each armed file's size matched the local file;
made for kids, custom thumbnail (data: image in the dialog); date by clicking the day in the open calendar, time by ztime + typing + Return; the "still checking
your content" notice (explainer, Shorts 1 and 2) acknowledged with Got it; each confirmation read; ids committed one by one (de2e1bd, 096108e, 43ef87a, a2116c8);
the Videos and Shorts lists then showed the four rows "Scheduled" Dec 13/14/15/16. Studio switched back to The Animated Zoo and its name and id
(UC1YuY8nqnViTtm85qxE_M1w) read.
