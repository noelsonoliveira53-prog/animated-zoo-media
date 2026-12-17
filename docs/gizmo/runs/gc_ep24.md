# gc_ep24 "How Do Our Muscles Help Us Move? Gizmo Explains" (Gizmo daily run, Dec 16 10:00 PM to Dec 17 ET, session_014CFVfWG8Fg56Drq9SzSiW4)

## Result in one line
The second FLOW explainer (one story, Gizmo and Pal talking, no signs or pauses inside it, one random quiz of 3 at the end) and its three Shorts were
built and checked; entries "to_upload" (explainer Dec 19 2:10 PM; Shorts Dec 20 7:10 PM, Dec 21 12:10 PM, Dec 22 8:10 AM). gc_ep23's four entries,
left "to_upload" by the last run, were uploaded and scheduled this run (see "Upload").

`upload_guard.py --audit --channel gizmo` at the start: 88 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
gc_ep23 waiting; "How Do Our Muscles Help Us Move?" (angle "muscles pull on bones; they get stronger with play"), id gc_ep24; claimed in 120f734.
The folder in /home/claude was already a full checkout from an earlier session (not re-cloned). 2 CPU cores: explainer render about 35 min (twice,
see defect 5), each Short about 10 min, AV1 about 22 min.
docs/gizmo/topics.json has no topic left after this one: the next run's `--next` will print no title and must add five new topics first.

## Files
- `cartoon/gc_ep24.mp4`: AV1 3840x2160, 352.8 s (own content about 322 s + Gizmo's intro 2 x 15 s at 15.0 s and 336.9 s), parts 89.7 / 86.3 / 85.9 s.
- `cartoon/gc_ep24_short1.mp4` "Why Does a Robot Arm Flop?" 93.3 s, `_short2` "Can a Muscle Push?" 89.5 s, `_short3` "Who Is the Boss of Your
  Muscles?" 90.7 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro, no quiz.
- Thumbnails `brand/gizmo/thumb_gc_ep24.jpg` (FLOP!: the flopped Robo-Arm), `_short1` (MUSCLES!: the arm with biceps and triceps), `_short2`
  (WIGGLY!: the arm with the wiggly band), `_short3` (BEAT BEAT!: the chest/tummy close-up); no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Muscles #HumanBody #Biceps #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep24.py` (props only, nothing registered): Pal's Robo-Arm (stand, upper arm, elbow hinge, forearm the engine turns, a pink
  band long/thin, short/fat, or wiggly, a blue band underneath, a ball in the gripper), a see-through child with pink muscles, a child's arm with biceps,
  triceps and white tendons, a leg with the muscle in front of and behind the thigh, a round chest/tummy close-up (heart beats, stomach squeezes), a
  smiling face with cheek muscles, three play cards. Places: gbench, gyard, gmeadow, gpark, glab and the board (all existing).
- `upload_plan_gizmo_v3.json`: gc_ep24 carries "same_topic_ok" (see defect 6).

## FLOW
Plan check with flow_gate: pass (0 signs or stops inside the story, no formula lines, no line said twice, 0 lines copied from the 8 episodes before).
Quiz drawn by quiz.pick("gc_ep24", BANK of 5): 3 questions (how many muscles / pairs / push or only pull), right answers on left, right, right.
Story: Pal's Robo-Arm flops (nothing moves) -> robots have motors, kids have 600+ muscles; tendon; the biceps gets shorter and pulls -> Pal's pink band,
the arm bends -> she pushes the band to bring it down, it goes wiggly (can't come back: muscles only pull) -> triceps, pairs; the blue band, up and
down; the leg team -> who pulls a kid's muscles? (control): you do, by thinking about moving; the heart and the stomach work on their own; face
muscles smile and talk; muscles tire, rest, play keeps them fit -> callback: the Robo-Arm lifts a ball in the park. Two voices in most scenes.

## Facts (read at the source on Dec 16 2026 about 10:25 PM ET by the page reader; quotes at the top of the episode file)
KidsHealth (Nemours) "Bones, Muscles & Joints" (kidshealth.org/NAPNAP/en/kids/muscles.html served that combined article), Cleveland Clinic "Muscle" and
"Skeletal Muscle", CK-12 Life Science 11.10 "Skeletal Muscles". All five URLs loaded; the reader said it served stored copies of the Cleveland Clinic
pages dated Dec 13 and Dec 15 2026 (not re-fetched live today).
Not said: biggest/smallest muscle (no page read today names them), the names hamstrings/quadriceps, flexor/extensor, "contracts", injuries.
"Feel the top of your arm" when bending the elbow and "kids rest a little, then play again" are everyday statements, not quoted facts. Safe: the only
things a child could copy are bending an elbow, smiling and playing.

## What was looked at
- Plan check: pass (352.7 s, 804/804 words placed, 59/59 cuts on the half-beat, intro tunes 6/6 on a beat). r1: 275 s own content and parts 75/71/68 s:
  eight lines added; one 7.4 s stretch fixed.
- `listen.py --episode gc_ep24` before the render: C major (fit 0.98), no click, no silence; CLASH E6+F4 0.25 s at 29.9 s (intro tail into the bed,
  outside tune shots) and the bed's known E4+F2 at 167 and 327 s. Picture looked at.
- Stills: every shot in 16:9 (r1, r2 + the changed shots) and every Short shot in 9:16 (r1 + the changed shots). Defects 1-4.
- Explainer r2: --check4k, pace 0 over 8 s (longest 6.5 s), MARK yes and corner sheet looked at (only background under the mark), BOOKENDS yes,
  frames of every shot (mid + end) of r1 and of the quiz region of r2 (every quiz question and reveal), listen.py on the file (no click, no silence,
  -15.9 LUFS, true peak -1.4 dB; the known level dips at both intro joins; picture looked at; it measures, it does not hear). AV1 file: 4K, AV1 +
  AAC, 352.8 s, MARK yes, BOOKENDS yes, three frames looked at.
- Shorts: --check4k 2160x3840, pace 0 over 8 s (longest 6.0 / 6.0 / 5.0 s), MARK yes and corner sheets looked at, frames of every shot end looked at,
  listen.py (no click, no silence, about -16 LUFS).
- review.py: PASS x4 (contact sheet of the explainer looked at); `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4 (the explainer with
  --same-topic-ok, defect 6).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 16:9: the flopped arm's hand inside the bench top; the blue-band shot showed the old fat pink band under the thin one (wrong prop state);
   words on heads in pair shots (IT BENDS!, THINK!, SMILING?, NOW I KNOW!, QUIZ TIME!); the leg board cut at the top, the child's arm low. FIXED.
2. Stills 9:16 r1: ELBOW + FLOP! and FLOP! + FLOP! stacked, BICEPS + TENDON touching, the hook's "?" on the gripper, the arm cut on the triceps board,
   Pal half in the frame in the park arm shot. FIXED.
3. Thumbnails r1: the main one cut the arm's hand at the bottom, Short 1's arm cut at the left and then under the word, Short 3's circle cut at the
   sides. FIXED.
4. Left: the iris transition's blue disc with a yellow middle shows over a robot's face for a moment at a few part cuts (engine transition, as before);
   QUIZ TIME! sits right beside Pal's head.
5. Render r1 failed pace: quiz 2 (8.8 s on the arm board) had one bend and then nothing until the reveal. FIXED (the arm bends and straightens four
   times through the thinking time); the explainer rendered again (r2 passes); the Shorts were not affected.
6. upload_guard refused gc_ep24 as the "same topic" as gc_ep12 (teeth) and gc_ep13 (bicycle): title words only ("help", "move" + "Gizmo Explains"),
   as for gc_ep09 and gc_ep11. "same_topic_ok" written on the entry and --same-topic-ok used. same_topic() unchanged (OPEN).
7. OPEN (known, every build): the short level dip where each intro joins (about 15 s and 337 s).

## Not checked
- How Gizmo's and Pal's voices and the music sound to a person (listen.py measures; it does not hear); how "biceps", "triceps", "tendon" sound (not
  phonemize-checked).
- Motion (the arm bending, the bands swapping, the heart beating, the leg swinging) was looked at in still frames only.
- review.py: no lesson spec for the word check, no --job (as for gc_ep01-23). No dub tracks (the 3-language rule waits for Noelson's yes).
- The new drawings (Robo-Arm, muscles child, arm, leg, chest, face) have not been seen by Noelson.

## Upload (built-in browser on the PC; no other commit in the 30 minutes before either session; Studio showed no sign-in page and no limit message)
- Dec 16 about 10:25-10:40 PM ET, gc_ep23 (left "to_upload" by the last run): Studio was on The Animated Zoo; switched with avatar menu > Switch account
  > Gizmo Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before
  every Schedule; window.__SHA = 120f734, __PLAN = upload_plan_gizmo_v3.json (studio-upload2.js helpers pasted with zmeta reading __PLAN and zup checking
  Gizmo's name and id); upload_guard OK TO UPLOAD x4; zlive live = [] (Videos list 30 rows with gc_ep22 as control; Shorts list 30 rows with gc_ep22's
  Shorts as control); file sizes matched. Scheduled: gc_ep23 0ktZNA06Z48 Dec 18 2:10 PM, short1 vtHSM-wnRy8 Dec 19 7:10 PM, short2 -fsuPeIsAok Dec 20
  12:10 PM, short3 AfGYWCeeNeY Dec 21 8:10 AM. On short2 the first date entry did not take (the calendar had not opened; the typed date and time went
  nowhere visible): opened again, set, and the description was read back on its edit page afterwards (unchanged). Commits 7570079, ee012a6, e4a7ac2, 77a6fa1.
- Dec 17 about 12:45-1:05 AM ET, gc_ep24 (same checks, __SHA = 3613f1c; upload_guard OK x4, the explainer with --same-topic-ok): gc_ep24 1OQQwjqIUmc
  Dec 19 2:10 PM, short1 TXMQZskOXhA Dec 20 7:10 PM, short2 3O2SpBULTXU Dec 21 12:10 PM, short3 GbiumMgbjj8 Dec 22 8:10 AM; made for kids, custom
  thumbnail (data: image in the dialog). Commits c3d5ae6, 4083327, a25979f, 2d50910. The Shorts list then read the six new rows Scheduled Dec 19-22.
- Studio switched back to The Animated Zoo after each session; drawer name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
- Uploads in the last 24 hours before gc_ep24 by upload_guard: 15 of 20 (the Zoo's 15 plus none counted yet for gc_ep23's commits at that moment);
  Studio never showed "Daily upload limit reached".
