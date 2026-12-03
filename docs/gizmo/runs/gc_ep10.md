# gc_ep10 "Why Does the Moon Change Shape? Gizmo Explains" (Gizmo daily run, Dec 2 9:40 PM to Dec 3 ET, session_014CFVfVv9yttgEVQvko89Hvv)

## Result in one line
A new 2D explainer on the Moon's phases (Gizmo's main intro at both ends) and its three Shorts were built, checked and SCHEDULED on Gizmo Explains:
gc_ep10 _ZrT_nfw1YU (Dec 5 2:10 PM), gc_ep10_short1 WYdc0KNDcIU (Dec 6 7:10 PM), gc_ep10_short2 NsZg0YTpS38 (Dec 7 12:10 PM), gc_ep10_short3 oHcnZTjgiK8 (Dec 8 8:10 AM).

`upload_guard.py --audit --channel gizmo` at the start: 36 live videos, 0 failures. `--next` printed nothing unfinished and no Shorts missing;
this run took the next title (gc_ep10, "Why Does the Moon Change Shape?", angle "we see the sunlit part; the Moon keeps its shape"), claimed in
commit e525806. The clone in /home/claude was already there (full, not sparse, from an earlier run): updated to origin/main, not cloned again.
The container had been recycled: `npm i -g hyperframes@0.8.231` and `studio/zoo3d/setup.sh` again.

## Files
- `cartoon/gc_ep10.mp4`: AV1 3840x2160, 345.8 s (own content about 315 s + Gizmo's intro 2 x about 15 s at 13.1 s and 311.9 s), 69 shots,
  20 questions counted by the plan (answer signs and thinking time, copy-me shots included), the quiz among them; parts 83.4 / 85.3 / 83.8 s.
- `cartoon/gc_ep10_short1.mp4` "Does the Moon Make Its Own Light?" 87.5 s, `_short2` "What Is a New Moon?" 89.1 s, `_short3` "How Long Is a
  Moon Cycle?" 87.9 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep10.jpg` (SO THIN!: Gizmo on the night hill and a big crescent Moon with its dark part dashed),
  `_short1` (SUNLIGHT!: the Sun lighting half the Moon), `_short2` (GROWING!: a crescent), `_short3` (MONTHLY!: the row of phases);
  thumb.py word check passed, no mark; looked at full size, the main one also at 168x94.
- Hashtag line on all four: #GizmoExplains #Moon #MoonPhases #Space #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep10.py` (place `gnight`: a calm night hill, no Moon in the backdrop; props: the Moon in eight phases with the
  dark part faint and dashed (moonset, phases fade one into the next), the Sun lighting one half of the Moon with HALF marked, the view from
  above of the Moon going around the Earth with eight half-lit Moons and a ring that steps around, a row of the eight phases with a sliding
  ring and an ABOUT A MONTH label, a night-sky card for the board, a pale daytime Moon), `studio/cartoon/episodes/gc_ep10.py`.
  Places: gnight, glab, gbench, gwindow (night window from art_gc_ep04), gyard (from art_gc_ep09, daytime Moon, no Sun), gpark, the board.

## Facts (read at the source on Dec 2 2026, quotes at the top of the episode file)
NASA Space Place "What Are the Moon's Phases?" and "All About the Moon"; NASA Science "Moon Phases". All three loaded and were read by the page reader.
Did NOT load today: Royal Museums Greenwich (phases page) and UCAR "Shadow Science" (the Sun-safety line): no line taken from them; the Sun is
never shown in the daytime-Moon shots and nobody is told to look toward it.
Not said: any distance; that the Moon is a ball (said as "the whole Moon is still there"); days between phases; the 27-day orbit.
Safe: copy-me actions are arms out wide, a circle in the air, curling up small, a full Moon with the arms; looking at the Moon at night with a grown-up.

## What was looked at
- Plan check (`toon.py gc_ep10 --plan`): pass (345.8 s, 728/728 words placed, every cut on the half-beat, intro tunes 6/6 on a beat, longest
  gap 4.3 s). First version had 297 s of own content and Short parts of 79-85 s: four shots added, one copy-me pause longer. Short plans
  87.5 / 89.1 / 87.9 s, no fails.
- `listen.py --episode gc_ep10` before the render: C major (fit 0.97), no click; CLASH lines only the bed's E over F (known), none inside the
  intro scores. Picture looked at.
- Stills: every shot in 16:9 (round 1, round 2 for all after fixes, then the changed shots), every Short shot in 9:16 (rounds 1 and 2), then
  9:16 stills during the thinking time of every question (both signs up) and again for the fixed question 8 and the Short 2 "half moon" shot.
- Explainer render 1: `--check4k`, `pace_check.py --max 8` (0 stretches, longest 7.1 s), `watermark.py check --channel gizmo` MARK yes and its
  corner sheet (only backdrop, pots and plants under the mark), `bookends.py check --channel gizmo` BOOKENDS yes, frames of every shot's middle
  and every question's end (93 frames) looked at: defect 4 below. Render 2: the same checks again (all pass), frames of question 8 and its
  neighbours, `listen.py` on the file (no click, no silence, -16.0 LUFS, true peak -1.4 dB; picture looked at; it measures, it does not hear).
- Shorts: `--check4k`, pace (Short 1 longest 5.2 s, Short 2 render 2 5.5 s, Short 3 7.5 s), MARK yes and corner sheets looked at, frames of
  every shot's middle and every question's end of each Short looked at, `listen.py` on each (no click, no silence, about -16 LUFS).
- AV1 encode of render 2 (`cartoon/gc_ep10.mp4`, 81.7 MB): `--check4k`, MARK yes, BOOKENDS yes, two frames looked at. review.py PASS on the four files
  in cartoon/ (main contact sheet looked at). `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4. `hashtags.py` lines written.

## Defects found and fixed (also in docs/IMPROVE.md)
1. Stills r1: the phase row cut at both sides under push-ins; the orbit's bottom Moon under the caption; the "half answer" close-up cut the Sun
   and its HALF! word sat on the prop's own HALF label. Fixed (row shots only pull out, smaller orbit, wider close-up, word dropped).
2. Stills r1: the orbit ring ended on the new-Moon side while the line said "far side ... whole lit half" (ORBIT keyframes are absolute
   angles). Fixed with a fromto 180 -> 360.
3. 9:16 stills r1: Sun-and-Moon board, orbit board and night card cut at the sides; Gizmo near the left edge in night/yard views; the night
   window's crescent cut at the right. Fixed (9:16 scales, pcam x 760, pcam2 pulls out, window pcam x 1060).
4. Render 1 frames: question 8's PALE sign covered the top of the daytime Moon in 16:9. Fixed (camera on the Moon's height); render 2.
5. Short 2 render 1: pace_check 8.8 s without change (38.5-47.2 s: crescent and half Moon on the same card, same framing). Fixed: the half-Moon
   shot has its own 9:16 push-in; Short 2 rendered again (longest 5.5 s).
6. thumb.py refused "A MONTH!" (the title has "a"): MONTHLY!. Short thumbnail props re-sized to fit the 9:16 picture.

## Open / not checked
- The small blue iris-wipe dot before iris cuts (known in toon.py): seen at the end of Short 2's and Short 3's hook shots (on the empty card
  and under the "?") and before two quiz iris cuts in the explainer.
- The 9:16 phase row is small (it must fit the 9:16 width); the Moons read but are small at phone size.
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation ("gibbous", "waning") is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-09).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).

## Upload
Dec 3, about 12:40-1:10 AM ET.
- No other upload commit in the 30 minutes before (the newest commits were this run's own and za_ep27's in-production build). Studio was on The Animated Zoo
  and was switched with avatar menu > Switch account > Gizmo Explains; drawer "Gizmo Explains" and URL channel id UCJaMYOrKCEA54kaOMyYNiKQ read before arming
  each file and again on each dialog's Schedule step.
- window.__SHA = cf5e8a0 (the "to_upload" commit); window.__PLAN = upload_plan_gizmo_v3.json (helpers pasted, zmeta reading __PLAN); upload_guard OK TO UPLOAD x4;
  zlive live = [] on the Videos list (rows_read 18) and the Shorts list (30); each armed file's size matched the local file (81685961 = AV1 of render 2; Shorts
  40027415 / 46332121 (render 2) / 47141478); thumbnails 109771 / 145178 / 133520 / 146420 bytes, matching brand/gizmo.
- Made for kids, custom thumbnail (data: image in the dialog, looked at), title and description (hashtag line last) from the plan; date typed first, then time;
  each confirmation read ("will be set to public on December 5, 2026 at 2:10 PM", Dec 6 7:10 PM, Dec 7 12:10 PM, Dec 8 8:10 AM). Each id committed and pushed
  right after its confirmation.
- Studio's checks: the explainer showed "We're still checking your content" (acknowledged with "Got it", as for gc_ep06-09); Shorts 1-3 read "Checks complete.
  No issues found." when scheduled.
- Dialog note: on the Shorts the first click on Schedule (right after the time's Return) did nothing; a second click after zread() scheduled (once only after
  the checks had finished). The "Select files" click also missed twice on Shorts 2 and 3 (window.__q stayed 1); clicking it again (by ref) worked.
- Upload count: upload_guard counted 10 in the 24 hours before (commit log), 14 with these four; Studio showed no "Daily upload limit reached".
- Studio switched back to The Animated Zoo (drawer "The Animated Zoo", URL UC1YuY8nqnViTtm85qxE_M1w).
- Disk: the session's disk filled during the upload prep (a `git fetch --deepen=60` had grown .git to 21 GB); the full checkout's old videos were taken out of
  the working tree with the light sparse-checkout pattern (nothing deleted from git).
