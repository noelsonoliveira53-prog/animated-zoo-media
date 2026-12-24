# gc_ep30 "How Does Soap Clean Our Hands?" (Gizmo daily run Dec 23-24 2026, session_014CFVfVzvD6q3Q3t9FGX5s6)

`--next explainer --channel gizmo` printed no title (every topic of docs/gizmo/topics.json had an entry): five new topics were added first (How Does Soap
Clean Our Hands?, Why Do Stars Twinkle?, How Do Seeds Travel?, How Do Worms Help the Soil?, Why Do We Have Seasons?), then gc_ep30 was claimed
(commit 4d0449d, Dec 23 about 11:58 PM ET). The repo folder of this session was a full checkout (52 GB, 8.7 GB free): it was made sparse as the task's
clone command sets it (no mp4 except cartoon/gzintro.mp4), 30 GB free after.

Built: studio/cartoon/episodes/gc_ep30.py, studio/cartoon/art_gc_ep30.py (props only, no new place: the kitchen, the bathroom sink, the bench, the lab
and the picture board). Parts 83.4 / 85.9 / 89.4 s; whole file 340.8 s, own content about 310.6 s (the two intros 30.2 s).
Files: cartoon/gc_ep30.mp4 (AV1, 3840x2160, 340.9 s) and three Shorts (2160x3840, as rendered): short1 "Why Can't Water Wash Off Butter?" 88.0 s,
short2 "How Does Soap Grab Grease?" 91.6 s, short3 "How Long Should You Wash Your Hands?" 93.9 s. Thumbnails brand/gizmo/thumb_gc_ep30*.jpg.
Explainer rendered twice (pace and the ball, see Defects), Short 1 once, Short 2 three times (one render stopped by this run when the 9:16 bench camera
was changed, one finished and replaced), Short 3 twice.

## FLOW
Plan check with flow_gate: pass; 0 lines copied from earlier episodes; 786/786 words placed; 47 of 47 cuts on the half-beat. Quiz by quiz.pick (bank of 5):
2 questions (what shape is a soap molecule: A TADPOLE, right sign on the right; what carries the dirt away: WATER, right sign on the left).
Story: Pal's hands are buttery from cookie dough -> the sink: the water beads on the butter and rolls off, the spots stay; oil and water don't mix, water
alone leaves plenty behind; grease holds dirt and germs -> the bench: a soap molecule is shaped like a tadpole, the round head loves water, the tail keeps
away from water and holds on to oil and grease; rubbing soap and water makes a lather; the molecules crowd round the grease and trap the dirt in a tiny
ball, heads out, and running water carries it away; soap and water can break some germs open -> the sink: Pal rinses at once (too fast); scrub at least
20 seconds (hum Happy Birthday from beginning to end twice); wet, turn off the tap, soap, lather; backs, between the fingers, under the nails; rinse
under clean running water, dry with a clean towel; wash before eating and after the toilet -> the kitchen: cookies with clean hands; callback "This
morning, I thought water could wash off anything". Three kinds of problem: two things that will not mix, a helper too small to see as it works, a wash
done too fast.

## Facts (read at the source Dec 23 2026 about 11:30 PM ET by the page reader; quotes at the top of the episode file)
CDC About Handwashing (cdc.gov/clean-hands, stored copy served Dec 24), CDC Hand Hygiene FAQ (stored copy), The Conversation "Curious Kids: How does soap keep you
clean?" (Paul E. Richardson; read as republished by the Cobb County Courier and the Kiowa County Press), BBC Science Focus "How does soap work?". The CDC
"Show Me the Science" page could not be read (client error): nothing comes from it. Left OUT because no page read today said it: germs too small to see,
how small a soap molecule is, warm water being better, how soap is made.

## What was looked at
- Plan check (flow_gate) on the long and on all three Shorts. listen.py --episode before the render: C major, no click, no silence; CLASH lines only the bed's
  known E4 over F2 (167.4, 197.4, 217.4, 277.4, 297.4 s); no tune shot.
- Stills of every shot in 16:9 (1 round plus re-looks of the fixed shots) and 9:16 for all three Shorts (1 round plus re-looks).
- Explainer: render 1 frames of every shot end and the corner sheet; render 2 (final): --check4k yes, pace longest 7.5 s (0 over 8), MARK yes, BOOKENDS yes,
  corner sheet looked at (mark clear), frames of the changed shots and both quiz questions and reveals looked at, listen.py on the file (-15.8 LUFS, true
  peak -1.4 dB, no click, no silence) and its picture. AV1 file: --check4k yes, MARK yes, BOOKENDS yes, 8 frames looked at (both reveals). review.py PASS
  (no lesson spec or --job: words and scene plan not checked by it).
- Shorts: --check4k yes, pace longest 4.8 / 8.0 / 6.8 s (0 over 8), MARK yes, corner sheets looked at, frames of every shot (Short 1 middle and end; Shorts 2 and 3
  end of every shot, Short 3's changed shot at 9 times), listen.py (-15.7 / -15.6 / -16.0 LUFS, no click, no silence), review.py PASS x3.
- Thumbnails looked at (the main one also at 168x94); none of their words is in their title. upload_guard OK TO UPLOAD x4 (11 of 20 uploads in the 24 hours
  before the explainer by its count).

## Defects
See docs/IMPROVE.md, section "2026-12-24 (Gizmo daily run)". LEFT: the iris wipe's disc (engine); the two moves to the bench end on an empty room for about a second
(both robots fly out of the picture).

## Not checked
How the voices and music sound to a person (listen.py measures, it does not hear); motion was looked at in frames only; the final explainer render was looked at in
frames only for the shots that changed and the quiz (the other shots were looked at in render 1, whose shot plan is the same); Short 1 was rendered before the
pace fixes (they touch only part 2 and 3 shots; its own frames and pace check passed); no dub tracks (the rule waits for Noelson's yes). Noelson has not seen
the new props (the bowl, the tap water, the hand, the soap tadpole, the grease ball, the steps board). The six held old-style Shorts (hold_flow_rebuild)
were not rebuilt in this run.

## Upload
- Dec 24 about 1:55-3:20 AM ET, built-in browser on the PC; no other upload commit in the 30 minutes before each; no sign-in page, no limit message.
- Studio was on The Animated Zoo; switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read
  before arming (zup refuses any other) and in zread before every Schedule; window.__PLAN = upload_plan_gizmo_v3.json, __SHA a pushed commit holding each file;
  zlive live = [] for all four titles (30 rows read on each list; gc_ep29's Short 3 and explainer found as controls); armed sizes equal the local files.
- Scheduled: Short 1 uNdhzMuR8cg Dec 26 7:10 PM; Short 2 CHXFEGh881E Dec 27 12:10 PM; Short 3 ID9HHe9GNtE Dec 28 8:10 AM; explainer Yhvh7X-ui20 Dec 25 2:10 PM
  (its Schedule brought "We're still checking your content", Got it; the confirmation read the date and time; the list row read Pending while processing).
  Made for kids, custom thumbnails. Each id recorded, committed and pushed right after its confirmation. Shorts were uploaded while the explainer rendered.
- Studio switched back to The Animated Zoo at the end; drawer name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
