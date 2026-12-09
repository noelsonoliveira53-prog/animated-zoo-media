# gc_ep16 "How Do Plants Drink Water? Gizmo Explains" (Gizmo daily run, Dec 8 9:40 PM to Dec 9 ET, session_014CFVfZKH774sKQbcgS3ZFg)

## Result in one line
A new 2D explainer on how plants drink water (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer BaKkxdsvykM Dec 11 2:10 PM; Shorts qhyxUVovFR0 Dec 12 7:10 PM, e9SDyMKhJNo Dec 13 12:10 PM, 1oRebfB9hKM Dec 14 8:10 AM.

`upload_guard.py --audit --channel gizmo` at the start: 60 live, 0 failures. `--next explainer --channel gizmo` printed nothing unfinished, no Shorts missing,
nothing waiting, and "How Do Plants Drink Water?" (angle "roots take in water; it moves up the stem to the leaves"), id gc_ep16; claimed in f7f081b.
The clone in /home/claude was a full checkout (12 GB .git) left by an earlier session: it was moved aside to /home/claude/old-azm (deleting it was refused
by the session's safety check; it is still there) and the light sparse clone of the task was made. The session's machine was replaced once during the
first render (exit 137); the render was started again. The new machine has 2 CPU cores: explainer render about 40 min, each Short about 9 min, AV1 about 22 min.

## Files
- `cartoon/gc_ep16.mp4`: AV1 3840x2160, 355.9 s (own content about 325.6 s + Gizmo's intro 2 x about 15 s at 16.6 s and 340.0 s), 61 shots, 22 questions by the plan.
- `cartoon/gc_ep16_short1.mp4` "How Do Roots Drink Water?" 88.3 s, `_short2` "How Does Water Get Up a Stem?" 89.4 s, `_short3` "What Do Leaves Do With Water?" 90.6 s:
  2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep16.jpg` (SLURP!: the plant in its see-through pot on the window sill, water blue in roots, stem and leaves),
  `_short1` (SIP!: the root close-up with water inside), `_short2` (CLIMB!: celery in blue water), `_short3` (PUFF!: the leaf with its tiny holes and vapor);
  thumb.py word check passed (Short 2's first word UP! was refused: "Up" is in its title), no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Plants #Water #Roots #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep16.py` (no new place; props: a plant in a see-through pot with roots and fine root hairs, tiny tubes in the stem, water shown
  blue rising in roots, stem and leaves, vapor above the leaves, the same plant drooping; a root close-up with drops moving in; a straw beside a stem cut
  open with three tubes; celery in blue water; a leaf close-up with tiny holes and vapor; a tall plant beside a droopy one), `studio/cartoon/episodes/gc_ep16.py`.
  Places: glab, gbench, gwindow, gsoil, ggarden, gmeadow, the board.

## Facts (read at the source on Dec 8 2026, quotes at the top of the episode file)
USGS Water Science School "The Water Cycle for Kids: Plant Uptake" and "Evapotranspiration and the Water Cycle", USGS image page "Celery draws up water
from the roots into the top of the stalks.", Ask Dr. Universe (WSU) "Why do plants need water?", Science Buddies "Water Transport in Plants", The Australian
Museum "D.I.WHY: Do plants have mouths?", UC Berkeley Botanical Garden "Water Transport", WVU Extension "How Plants Take Up Water": all eight loaded as text
(several were the page reader's stored copies). Not found on any page, so not said: that roots hold a plant in place; the word "minerals". Not said as words:
xylem, stomata, transpiration, photosynthesis, carbon dioxide. Safe: copy-me actions are wiggling fingers, standing tall and pretending to sip, stretching
and waving; "look at a plant with a grown-up"; no dye experiment to copy, nothing to eat, pick or climb.

## What was looked at
- Plan check: pass (final 355.8 s, 690/690 words placed, 61/61 cuts on the half-beat, intro tunes 6/6 on a beat). First version: 336.5 s, parts 75.9 / 75.6 /
  84.7 s and one word not placed in the "look around" line. Fixed: a question on where roots find water (part 1), a question on where the stem takes the water
  (part 2), the line reworded. Parts 84.4 / 84.7 / 86.6 s; Shorts 88.3 / 89.4 / 90.6 s.
- `listen.py --episode gc_ep16` before the render: C major (fit 0.97), no click, no silence; CLASH lines only the bed's known E over F and a short B4 + C6 at
  three bed chord changes (logged); none inside a tune shot.
- Stills: every shot in 16:9 (r1, r2, changed shots r3-r4), every Short shot in 9:16 (r1, r2, changed shots r3, r5, r6). Defects 1-3 below.
- Explainer render: --check4k, pace longest 8.0 s (0 over 8), MARK yes and corner sheet looked at (nothing that matters under the mark; at 5:20 the full-frame
  iris covers it for an instant), BOOKENDS yes, 72 frames (every shot end and every question's middle) looked at, listen.py on the file (no click, no silence
  flagged, -16.0 LUFS, true peak -1.3 dB; picture looked at: a short dip right before the closing intro at about 340 s, defect 5; it measures, it does not hear).
- Shorts: --check4k 2160x3840, pace longest 5.5 / 5.5 / 6.5 s (Short 3 first render failed with 8.5 s, defect 4, rendered again), MARK yes and corner
  sheets looked at, frames of every shot end and question middle looked at, listen.py on each (no click, no silence, about -16 LUFS; pictures looked at).
- AV1: --check4k, MARK yes, BOOKENDS yes, two frames looked at. review.py PASS on the four files (contact sheets looked at). upload_guard OK TO UPLOAD x4.

- Upload (Dec 9 ~12:20-12:45 AM ET): no Zoo upload commit in the hour before; upload_guard counted 11 of 20 in the last 24 hours (after git fetch --deepen=60);
  Studio showed no limit message. Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL id
  UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = 43adb2a (the to_upload commit), __PLAN =
  upload_plan_gizmo_v3.json (helpers pasted from studio-upload2.js with zmeta reading __PLAN and zup checking Gizmo); zlive live = [] for all four titles (Videos list
  24 rows, Shorts list 30 rows with gc_ep15's Short found live as a control); each armed file's size matched the local file; made for kids, custom thumbnail (data: image
  in the dialog); date by real typing in the open calendar, time by ztime + typing + Return (no blank click); each "still checking your content" notice acknowledged
  with Got it; each confirmation read; ids committed one by one; the lists then showed the four rows "Scheduled" Dec 11/12/13/14. Studio switched back to The Animated
  Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.

## Defects (also in docs/IMPROVE.md)
1. Stills r1 16:9: plant's top leaf cut by the frame top (window, soil); board props cut by the push-in or under the caption; PLANT FOOD! cut at the edge. FIXED.
2. Stills r1 9:16: captions on pots, the straw glass and the root circle; Gizmo cut at the edge (window wide, garden); ROOTS!/STEM! stacked. FIXED.
3. Thumbnails r1: top leaf cut, roots dry; Short 3's leaf without holes. FIXED.
4. Short 3 render 1: pace 8.5 s over the "holes" and "vapor" board shots (same leaf, same 9:16 camera). FIXED: "vapor" has its own 9:16 camera and leaf size
   (pcam only: the explainer was not changed), Short 3 rendered again (6.5 s).
5. OPEN (known, gc_ep15 and zc_ep35): a short dip in level right before the closing intro (about 340 s), not flagged by listen.py.
6. OPEN (known, gc_ep14/15): the engine's iris wipe: a small blue ring before the cut, one contact-sheet tile of the explainer (311 s) and of Shorts 1 and 3 catches the disc mid-wipe.
7. Left: in 9:16 board questions the lower answer sign touches the top leaf of the small plant or the celery (no face covered).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear).
- Motion (water rising, vapor floating, drops soaking in, the plant drooping) was looked at in still frames only, not watched at speed.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-15). No dub tracks (the 3-language rule waits for Noelson's yes).
