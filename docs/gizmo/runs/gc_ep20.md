# gc_ep20 "Why Do We Have Bones? Gizmo Explains" (Gizmo daily run, Dec 12 9:56 PM to Dec 13 about 1:35 AM ET, session_014CFVfWkESXyE4PaXnim4Ut)

## Result in one line
A new 2D explainer on bones (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer g1H6Athcxfw Dec 15 2:10 PM; Shorts loNrRKPeh0A Dec 16 7:10 PM, 1ioUd_M8eGk Dec 17 12:10 PM, pUZXLaP8hdU Dec 18 8:10 AM
(review.py PASS x4, upload_guard OK TO UPLOAD x4).

`upload_guard.py --audit --channel gizmo` at the start: 76 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting to upload; "Why Do We Have Bones?" (angle "bones hold the body up and protect the inside; joints let us bend"), id gc_ep20; claimed in 06670f9.
The clone in /home/claude was already there (a full, non-sparse checkout, about 27 GB free): updated, not cloned again. Fresh machine: setup.sh and
hyperframes installed first. 2 CPU cores: explainer render about 37 min, each Short about 10-12 min, AV1 about 25 min.

## Files
- `cartoon/gc_ep20.mp4`: AV1 3840x2160, 346.5 s (own content about 316 s + Gizmo's intro 2 x 15 s at 14.4 s and 330.9 s), 63 cuts, 18 questions with
  answer signs in the plan count (15 in the parts + 3 quiz).
- `cartoon/gc_ep20_short1.mp4` "What Do Our Bones Do?" 88.3 s, `_short2` "How Do We Bend Our Arms?" 87.3 s, `_short3` "Do Our Bones Grow?" 87.9 s:
  2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep20.jpg` (SKELETON!: the see-through child with the skeleton), `_short1` (SKULL!: the skull around the brain),
  `_short2` (ELBOW!: the bent arm), `_short3` (TALLER!: the child by the growth chart); thumb.py word check passed, no mark; looked at full size and the
  main one at 168x94 (r1: skull and arm cut at the left edge, skeleton's feet cut; r2 whole).
- Hashtags on all four: #GizmoExplains #Bones #Skeleton #HumanBody #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep20.py` (props only: see-through child with a friendly skeleton; head close-up with the skull around the brain and a bike
  helmet; rib cage around heart and lungs; arm with the elbow, lower arm that bends and a muscle that bulges; knee next to a door on a hinge; child by a
  growth chart; two small bones that join; baby and grown-up; thigh bone and ear with the stirrup bone; ball / milk / beans and greens cards),
  `studio/cartoon/episodes/gc_ep20.py`. Places: glab, gbench, gpark, gtrack, gmeadow, the board.

## Facts (read at the source on Dec 12 2026 by the page reader, all four loaded; quotes at the top of the episode file)
KidsHealth from Nemours "Bones, Muscles, and Joints" (NAPNAP copy), Cleveland Clinic "Skeletal System", Cleveland Clinic "Bones", Cleveland Clinic Health
Essentials "How Many Bones Does a Baby Have?". Not said: a newborn's number (the pages differ: 270 / 275-300), "206 to 213" (said as "most grown-ups have
206", as the baby page says), broken bones or anyone hurt, marrow, tendons by name, the stirrup's name. "Like a helmet", the door and the growth chart are
pictures, not facts. Safe: the copy-me actions are a gentle tap on the head and ribs, bending an elbow and a knee, touching an ear and patting a thigh,
three hops in place; food only as picture cards.

## What was looked at
- Plan check: pass (346.5 s, 657/657 words placed, 63/63 cuts on the half-beat, intro tunes 6/6 on a beat). First version: own content 276 s, parts
  70.6 / 65.6 / 75.3 s; five interactive shots added; parts 84.7 / 83.1 / 84.1 s.
- `listen.py --episode gc_ep20` before the render: C major (fit 0.97), no click, no silence; CLASH lines only the bed's known E over F and B4 + C6, none
  inside the intro tune shots. Picture looked at.
- Stills: every shot in 16:9 (r1, changed shots r2-r5), every Short shot in 9:16 at its end (r1-r2) and at the middle of every question (r3), changed shots
  again (r4-r5). Defects 1-3.
- Explainer render 1: frames of every shot end and every question's middle (85 frames): defect 4. Render 2: --check4k, pace longest 6.5 s (0 over 8), MARK yes
  and corner sheet (Gizmo's mark) looked at (nothing under it; the empty frame at 2:00 is the iris transition), BOOKENDS yes, 85 frames looked at,
  listen.py on the file (no click, no silence, -16.1 LUFS, true peak -1.2 dB; picture looked at; it measures, it does not hear). AV1 file: 4K check,
  BOOKENDS yes, MARK yes, four frames looked at.
- Shorts: --check4k 2160x3840, pace longest 6.5 / 6.0 / 5.8 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at
  (Short 3 twice, see defect 5), listen.py on each (no click, no silence, -16.1 LUFS, pictures not opened for Shorts 2-3).

## Defects (also in docs/IMPROVE.md)
1. Plan check r1: parts 65-75 s with about 13 shots each. FIXED (interactive shots added).
2. Stills r1 (16:9): skeleton too small; bent arm cut at the left and top; several props at the frame top; words on heads, rings and the door. FIXED r2-r3.
3. Stills r1-r3 (9:16): words on the skeleton's and kid's heads; helmet cut at the right; three-wide props cut at the sides; arm too small, then cut. FIXED r3-r4.
4. Explainer render 1 frames: MUSCLES! touching the left edge (169 s); captions over the leg's foot (148 s) and the kid's feet (317 s). FIXED, rendered again.
5. Short 3 render 1 frames: the thigh bone's ring cut at the left edge (42.9 s). FIXED, rendered again.
6. Thumbnails r1: skull and arm cut at the left edge, skeleton's feet cut. FIXED.
7. Left: the 206 caption over the grown-up's lower legs (240 s); QUIZ TIME! over the lab bench line (293 s); the thigh ring close to the left edge in Short 3.
8. OPEN (known, every build): a short level dip where the first intro joins (about 14.4 s).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "skeleton", "calcium" and "thigh" sound (not phonemize-checked).
- Motion (the arm bending, the knee and door, the child growing, the bones joining) was looked at in still frames only, not at speed.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-19). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Dec 13 about 1:15-1:35 AM ET: no other commit in the 2 hours before; upload_guard printed OK TO UPLOAD for each; Studio showed no limit message.
Studio was on The Animated Zoo (a direct Gizmo URL answered "Oops" 403) and was switched with avatar menu > Switch account > Gizmo Explains; drawer name
"Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = 832774d,
__PLAN = upload_plan_gizmo_v3.json (studio-upload2.js helpers pasted with zmeta reading __PLAN and zup checking Gizmo's name and id); zlive live = [] for all
four titles (Videos list 28 rows with gc_ep19 as control, Shorts list 30 rows with gc_ep19's Short 1 as control); each armed file's size matched the local
file; made for kids, custom thumbnail (data: image in the dialog); date by clicking the day in the open calendar (read back by ztime), time by ztime + typing
+ Return. The "still checking your content" notice acknowledged with Got it each time. Short 1's closing dialog was titled "Video published"; its row read
"Scheduled, Dec 16" right after (the others read "Video scheduled ..."). Ids committed one by one (d79fed7, 961d310, faab757, 211ec48):
explainer g1H6Athcxfw Dec 15 2:10 PM; Shorts loNrRKPeh0A Dec 16 7:10 PM, 1ioUd_M8eGk Dec 17 12:10 PM, pUZXLaP8hdU Dec 18 8:10 AM. The Shorts list then
showed the three rows Scheduled Dec 16/17/18. Studio switched back to The Animated Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
