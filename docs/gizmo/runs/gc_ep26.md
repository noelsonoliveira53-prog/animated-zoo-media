# gc_ep26 "How Does a Seesaw Lift Things? Gizmo Explains" (Gizmo daily run, Dec 19 about 10:00 PM to Dec 20 ET, session_014CFVfXbSdzgypjZ9J64Rjf)

## Result in one line
The fourth FLOW explainer and its three Shorts were built and checked: explainer imx5kRE7mXM Dec 21 2:10 PM; Shorts HyJFStIrcQY Dec 22 7:10 PM,
X5GPqEL0dRs Dec 23 12:10 PM, djWUZ3ZOQmU Dec 24 8:10 AM (all Scheduled on Gizmo Explains, read back on the content lists).

`upload_guard.py --audit --channel gizmo` at the start: 94 live, 0 failures (the clone is shallow; `git fetch --deepen=60` timed out after 2 min and was
not retried). `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing, nothing waiting; it gave "How Does a Seesaw Lift Things?", id gc_ep26,
slots Dec 21 2:10 PM (explainer), Dec 22 7:10 PM, Dec 23 12:10 PM, Dec 24 8:10 AM (Shorts); claimed in d97b070.
The folder in /home/claude was already a checkout of main (not sparse; not re-cloned). 2 CPU cores: explainer render about 37 min, each Short about 10-12 min.
The six held old-style Shorts (docs/gizmo/FLOW_REBUILD_SHORTS.md) are still "hold_flow_rebuild": set Private on Dec 18, NOT rebuilt by this run (not in its task).

## Files
- `cartoon/gc_ep26.mp4`: AV1 3840x2160, 342.1 s (own content about 312 s + Gizmo's intro 2 x 15 s at 15.9 s and 312.8 s), parts 83.8 / 84.4 / 83.4 s.
- `cartoon/gc_ep26_short1.mp4` "Why Won't the Seesaw Go Up?" 88.3 s, `_short2` "Where Should You Sit on a Seesaw?" 89.1 s, `_short3` "Why Do You Go Down So Far?"
  88.4 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro, no quiz.
- Thumbnails `brand/gizmo/thumb_gc_ep26.jpg` (UP!: the seesaw with Gizmo down and Pal up high), `_short1` (BUMP!: Gizmo's low end), `_short2` (FAR OUT!: the ruler
  tipped by Pal's block at the far end), `_short3` (LONG WAY: Pal's end down); no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Seesaw #Lever #SimpleMachines #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep26.py` (props only, nothing registered): the park seesaw (a stand that stays, a board -bd the engine turns on its bolt, seats and
  handles), `seat_at()` (where a rider's feet are for a board angle, so the robots ride with the board), a small lever (a ruler on a little block or on a pencil,
  1 or 2 boxes of crayons, Pal's pink block that slides along it), and three board pictures (a lever with its turning point and push/lift arrows; one block
  balancing two at half the distance; a lever turned near one end with the short and the long paths).
- Episode helpers new in gc_ep26.py: RIDE / TILT / SWAY (board and riders move together), ON_SEESAW (where riders sit for a board angle), RTILT, RC / RV (cameras on a rider).

## FLOW
Plan check with flow_gate: pass (no signs or stops inside the story, no formula lines, no line said twice, 0 lines copied from the 8 episodes before).
Quiz drawn by quiz.pick("gc_ep26", BANK of 5): 3 questions (which lever needs a smaller push: LONG on the right; what the board turns on: THE MIDDLE on the left;
push one end down, what does the other do: GOES UP on the left).
Story: Pal up high on the seesaw, Gizmo's end stays down (too heavy) -> a seesaw is a lever: a long board turning on one point in the middle, the fulcrum; push one
end down, the other goes up; levers lift heavy things -> metal Gizmo is much heavier -> the ruler seesaw on the bench: Pal's block near the middle can't lift the
crayons, out at the end it can (where) -> one child lifts two by sitting twice as far out; heavy in, light out -> back at the park, Gizmo slides in, up and down
-> Pal goes down a long way, Gizmo up a little: the trade (distance) -> the longer the lever, the less push: one block lifts two boxes with a long stick ->
at home: ruler, pencil, crayons -> callback: the ride. Two voices in most scenes.

## Facts (read at the source on Dec 19 2026 about 10:40 PM ET by the page reader; quotes at the top of the episode file)
Science Buddies "The See-Saw as a Simple Machine", "Lifting with a Lever" (lesson plan), "Give It a Lift with a Lever"; Scientific American "Heavy Lifting with
a Lever" (stored copy); Illinois Physics Van Q&A "Levers"; Kids Discover "Levers" (intro only, the rest needs a log-in); UAF physics "The Physics of a Seesaw"
(stored copy, no author named). All seven URLs answered.
Not said: "class 1", "mechanical advantage", "effort" and "load" by name, shovels, wheelbarrows, scissors, the balance sum. Gizmo being metal and heavier than
Pal is the story, not a fact. Safe: riding sitting down holding the handles; the home lever is a ruler, a pencil and a box of crayons on a table.

## What was looked at
- Plan check: pass (342.1 s, 812/812 words placed, all cuts on the half-beat, intro tunes 6/6 on a beat). r1: 298 s own content and part 3 71 s: two shots
  added (Pal: one block, two boxes; Gizmo: off we go) and one line made longer.
- `listen.py --episode gc_ep26` before the render: C major (fit 0.98), no click, no silence; CLASH E4+F2 at 237, 297, 317 s (the bed's known E over F, outside
  tune shots, as in gc_ep24/25). Picture looked at.
- Stills: every shot in 16:9 (r1 + 4 rounds on the changed shots) and every Short shot in 9:16 (r1-r2 + 3 rounds on the changed shots).
- Explainer render 1: pace FAIL (9.8 s with no visual change at 4:46, the first quiz question and its reveal on one camera); frames of every shot looked at (112).
  Render 2: the same 9.8 s (the reveal camera at 84% was not seen as a cut). Render 3: the question's paths and arrow come on as it is asked, the reveal is
  on a camera 72% as wide and moved: --check4k 3840x2160, pace 0 over 8 s (longest
  7.1 s), MARK yes and corner sheet looked at (only sky, wall or background under the mark; at 1:10 a seesaw handle passes behind it), BOOKENDS yes, frames of every
  shot (middle and end, 112: all three quiz questions and reveals), listen.py on the file (no click, no silence, -15.7 LUFS, true peak -1.4 dB; the known dip at
  the end intro's join at 326 s; picture looked at; it measures, it does not hear). AV1 file: 3840x2160 AV1 + AAC, 342.1 s, 80.8 MB; review.py PASS and its
  contact sheet looked at.
- Shorts: --check4k 2160x3840, pace 0 over 8 s (longest 6.2 / 7.0 / 8.0 s), MARK yes and corner sheets looked at (Gizmo's mark only over sky or wall; Short 3's
  0:35 picture on the sheet showed no mark, frames at 34.6/35.0/35.4 s show it), frames of every shot (middle and end) looked at, listen.py (no click, no
  silence, about -15.7 LUFS, true peak -1.4 dB; pictures looked at; it measures, it does not hear), review.py PASS x3 and contact sheets written.

## Defects (also in docs/IMPROVE.md)
1. Stills r1 16:9: Gizmo at the frame edge after hopping off; Gizmo, Pal or a board end through a robot in the standing shots; words on heads (LITTLE, UP!,
   YOU: IN, LESS PUSH!, DOWN!) or touching (FARTHER/UP!); the ruler's far end and block cut; the tiny-seesaw shot without Gizmo. FIXED.
2. Stills 9:16: Pal and Gizmo cut in the wide park shots; a strip below the ground in a 3150-high view; the block and the kitchen ruler cut; words touching
   (UP!/DOWN, NEAR THE MIDDLE/STAYS DOWN, A LITTLE/LONG WAY, CLOSE IN/FAR OUT). FIXED.
3. Pace: a quiz question and its reveal on one board picture with only a gentle rock = 9.8 s with no visual change; a reveal camera only 16% closer is not a
   cut for pace_check. Fix: something comes ON while the question is asked, and the reveal camera is 72% as wide and moved. FIXED in render 3 (two extra
   explainer renders, about 75 min).
4. Thumbnails r1: the riders small in the Short thumbnails, half of Gizmo at the edge of Short 3's, UP! on Pal's head. FIXED.
5. Process: watermark.py corner without `--channel gizmo` lays the Zoo's mark on the sheet (the first Short 1 sheet); run it with `--channel gizmo`.
6. Left (engine, as before): the iris transition's blue disc with a yellow middle shows for a moment at a few cuts (Short 1 frame 1, explainer frame 37).
7. OPEN (known, every build): the short level dip where each intro joins.

## Not checked
- How Gizmo's and Pal's voices and the music sound to a person (listen.py measures; it does not hear); pronunciation of "fulcrum", "seesaw".
- Motion (the board turning with the riders, the block sliding, the ruler tipping) was looked at in still frames only (middle and end of each shot).
- review.py: no lesson spec for the word check, no --job (as for gc_ep01-25). No dub tracks (the 3-language rule waits for Noelson's yes).
- The new drawings (seesaw, ruler levers, boards) have not been seen by Noelson.

## Upload
- Dec 20 about 1:40-2:05 AM ET, built-in browser on the PC; no other commit in the 30 minutes before; no sign-in page, no limit message; uploads in the last
  24 hours before this run's four: 10 (git log count), so 14 of 20 after.
- Studio was on The Animated Zoo; switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ
  read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = cb973e1 (the to_upload commit), __PLAN = upload_plan_gizmo_v3.json
  (helpers pasted from studio-upload2.js with zmeta reading __PLAN and zup checking Gizmo); upload_guard OK TO UPLOAD x4; zlive live = [] for all four titles
  (Videos list 30 rows with gc_ep25 as control; Shorts list 30 rows with gc_ep25's Shorts as control); armed file sizes equal the local files.
- Every Schedule click brought "We're still checking your content" (a notice, Got it). The explainer's and Shorts 1-2's confirmations read "will be set to public
  on ..."; Short 3's confirmation dialog was titled "Video published", but its row on the Shorts list reads Scheduled Dec 24, 2026 (read twice), as do the other two.
- Scheduled: gc_ep26 imx5kRE7mXM Dec 21 2:10 PM; short1 HyJFStIrcQY Dec 22 7:10 PM; short2 X5GPqEL0dRs Dec 23 12:10 PM; short3 djWUZ3ZOQmU Dec 24 8:10 AM;
  made for kids, custom thumbnail (data: image in the dialog; the explainer's UP! picture seen in the preview). Each recorded, committed and pushed right after
  its confirmation (82b0d0c, 25c7e0f, ee56366, 7529adb).
- Studio switched back to The Animated Zoo at the end; drawer name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
- `upload_guard.py --audit --channel gizmo` at the end: 98 live, 0 failures.
