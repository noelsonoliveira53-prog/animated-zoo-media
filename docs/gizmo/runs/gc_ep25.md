# gc_ep25 "Why Does a Ball Bounce? Gizmo Explains" (Gizmo daily run, Dec 17 9:59 PM to Dec 18 about 1:30 AM ET, session_014CFVfYBqqWUmB1ufutvpaB)

## Result in one line
The third FLOW explainer and its three Shorts were built, checked and scheduled in Studio: explainer 6L1iF8m7xqw Dec 20 2:10 PM; Shorts
GbXQ4IeemTo Dec 21 7:10 PM, e6fwwVaL6Do Dec 22 12:10 PM, fQyNstcf8eQ Dec 23 8:10 AM.

`upload_guard.py --audit --channel gizmo` at the start: 96 live, 0 failures (100 live at the end, 0 failures). `--next explainer --channel gizmo`: nothing
unfinished, no Shorts missing, nothing waiting, no topic left, so five new topics were added to docs/gizmo/topics.json first (Why Does a Ball Bounce?,
How Does a Seesaw Lift Things?, How Does a Mirror Work?, What Makes the Wind Blow?, Where Does Sand Come From?). `--next` then gave "Why Does a Ball
Bounce?", id gc_ep25; claimed in e0fbada. The folder in /home/claude was already a full checkout from an earlier session (not re-cloned).
2 CPU cores: explainer render about 40 min, each Short about 10-12 min, AV1 about 20 min.

## Files
- `cartoon/gc_ep25.mp4`: AV1 3840x2160, 335.2 s (own content about 305 s + Gizmo's intro 2 x 15 s at 15.0 s and 319.7 s), parts 85.3 / 88.1 / 83.8 s.
- `cartoon/gc_ep25_short1.mp4` "Why Doesn't a Clay Ball Bounce?" 89.1 s, `_short2` "Why Won't It Bounce on a Rug?" 92.2 s, `_short3` "Why Does a Soft Ball
  Bounce Low?" 88.0 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro, no quiz.
- Thumbnails `brand/gizmo/thumb_gc_ep25.jpg` (BOING!: the rubber ball on the bike path), `_short1` (SPLAT!: the flat clay), `_short2` (THUD!: the ball on
  the rug), `_short3` (PUMP IT!: the soft play ball and the pump); no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Bounce #Gravity #Physics #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep25.py` (props only, nothing registered): a ball the engine drops, squashes and bounces (red rubber ball; Pal's lumpy
  clay ball that ends as a flat pancake; the big striped play ball, soft and squishy or round), Gizmo's fluffy rug, a ball pump, and six board pictures
  (slow-motion bounce with gravity's arrow and the floor's push; clay and rubber side by side; hard tiles next to a soft carpet; a row of bounces each lower,
  with sound lines and warm marks; the play ball cut open with its air; a full ball next to a soft one). Places: gbench, glab, gtrack, gyard, gpark, board.
- Episode helpers new in gc_ep25.py: BOUNCE (fall, squash timed with each landing, each bounce to a given height, optional travel in x), SPLAT, ROLL, PUMPS.

## FLOW
Plan check with flow_gate: pass (no signs or stops inside the story, no formula lines, no line said twice, 0 lines copied from the 8 episodes before).
Quiz drawn by quiz.pick("gc_ep25", BANK of 5): 2 questions (what pulls a dropped ball down: GRAVITY on the left; hard floor or soft rug: HARD FLOOR on the right).
Story: Pal's clay ball goes splat (the ball does not spring back) -> gravity, squash, the rubber springs back and the floor pushes it up; clay stays flat ->
Pal borrows the rubber ball; in the lab it lands on Gizmo's rug: thud (the ground soaks up the bounce) -> hard floor and soft carpet -> the bike path: each
bounce lower, sound and warmth -> "give it a new drop" -> the big play ball goes plop even on the hard path (too little air) -> the air inside pushes the
ball round again; more air, less squash, a bigger bounce -> Gizmo pumps it -> boing -> callback: a game of catch. Two voices in most scenes.

## Facts (read at the source on Dec 17 2026 about 10:15 PM ET by the page reader; quotes at the top of the episode file)
Exploratorium "That's the Way the Ball Bounces" (stored copy, not confirmed live), Highlights Kids "Why do balls bounce when they're filled with air?",
Indiana Public Media / A Moment of Science "Bouncing Balls", Science Buddies "Surface Science: Where Does a Basketball Bounce Best?", Science Sparks
"Why do balls bounce?", Illinois Physics Van Q&A "Why do Things Bounce?" and "Bouncing Balls on Carpet" (stored copies), ScienceABC "Why Does A Rubber
Ball Bounce Back While An Iron Ball Doesn't?". All eight URLs answered.
Not said: "elastic" and "energy" by name, the test numbers, steel balls, putty that bounces when squashed fast. Sand and grass were left out of the
soft-ground line (the pages read today name carpet): the story uses a rug. Safe: what a child could copy is dropping and bouncing a ball on a floor or a
rug ("You can see it at home, too").

## What was looked at
- Plan check: pass (335.2 s, 787/787 words placed, 52/52 cuts on the half-beat, intro tunes 6/6 on a beat). r1: 270 s own content and parts 77/81/64 s:
  six shots added (Gizmo: nice and slow; see it at home; Pal: can't see air; Gizmo: too little air; Pal: hard like a drum; Gizmo: more push), one 6.4 s
  stretch fixed (the full/soft board now drops both balls).
- `listen.py --episode gc_ep25` before the render: C major (fit 0.98), no click, no silence; CLASH E6+F4 0.3 s at 29.9 s (intro tail into the bed) and the
  bed's known E4+F2 at 197, 227, 237, 297, 307 s (outside tune shots, as in gc_ep24). Picture looked at.
- Stills: every shot in 16:9 (r1-r4 + the changed shots, plus mid-action stills of the drops) and every Short shot in 9:16 (r1-r2 + the changed shots).
- Explainer: --check4k, pace 0 over 8 s (longest 8.0 s), MARK yes and corner sheet looked at (only background under the mark), BOOKENDS yes, frames of every
  shot (middle and end, 106 frames: both quiz questions and both reveals), listen.py on the file (no click, no silence, -15.7 LUFS, true peak -1.4 dB; the
  known dip at the first intro join; picture looked at; it measures, it does not hear). AV1 file: 4K, AV1 + AAC, 335.25 s, MARK yes, BOOKENDS yes, four
  frames looked at, review.py PASS and its contact sheet looked at.
- Shorts: --check4k 2160x3840, pace 0 over 8 s (longest 6.3 / 6.5 / 7.8 s), MARK yes and corner sheets looked at, frames of every shot looked at (ends of
  Short 1; middle and end of Shorts 2 and 3 after their second render), listen.py (no click, no silence, about -16 LUFS), review.py PASS x3.
- `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4 (no same-topic flag this time).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 16:9: hook and bench cameras too wide, balls small; Gizmo cut at the left in the lab, path and park wide shots; Gizmo inside Pal in the squeeze
   shot; IT BOUNCES! cut at the right. FIXED.
2. Stills r1: some bounces rose higher than the drop (bench, lab, park). FIXED (each bounce lower than the one before, as the story says).
3. Words touching in pairs in 16:9 and 9:16 (BIG!/SMALLER, PUSH!/ROUND!, CLAY/FLAT!, GRAVITY/BOING!, SOUND/WARMTH, SPRING BACK/NO BOUNCE). FIXED.
4. Rendered Short 2 r1 and Short 3 r1 looked at: the ball cut at the right in "Pal plays on the path"; Pal half out at the left (park hook and plop),
   Gizmo's arm cut at the right (pump, bounce). Cameras fixed, stills looked at again, both Shorts rendered again and their frames looked at. FIXED.
5. Thumbnails r1: the main ball cut at the bottom, Short 3's soft ball at the left edge, Short 1 small. FIXED.
6. Process: stills.sh for a Short ran while another Short rendered (same proj_p folder); the render finished clean and its frames were checked, but the two
   must not run together.
7. Left (engine, as before): the iris transition's blue disc with a yellow middle shows for a moment at a few cuts.
8. OPEN (known, every build): the short level dip where each intro joins.

## Not checked
- How Gizmo's and Pal's voices and the music sound to a person (listen.py measures; it does not hear); pronunciation of "squishy", "Robo", "Plop".
- Motion (drops, squashes, bounces, the pump) was looked at in still frames only.
- review.py: no lesson spec for the word check, no --job (as for gc_ep01-24). No dub tracks (the 3-language rule waits for Noelson's yes).
- The new drawings (balls, rug, pump, boards) have not been seen by Noelson.

## Upload (built-in browser on the PC; no other commit in the 30 minutes before; Studio showed no sign-in page and no limit message)
- Dec 18 about 12:30-1:15 AM ET. Studio was on The Animated Zoo (a direct Gizmo URL gave "Oops" 403); switched with avatar menu > Switch account > Gizmo
  Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule;
  window.__SHA = f6e16d9, __PLAN = upload_plan_gizmo_v3.json; upload_guard OK TO UPLOAD x4 (count of uploads in the last 24 hours: 1 of 20); zlive live = []
  (Videos list 30 rows with gc_ep24 as control; Shorts list 30 rows with gc_ep24's Shorts as control); file sizes matched.
- Every Schedule click brought up "We're still checking your content" (a notice, Got it); the confirmation then read "Video scheduled" / "will be set to
  public on ...". On the explainer a blank click meant to close the time field hit the "Save or publish" header and collapsed the Schedule section; it was
  opened again by script, the date and time read back unchanged, then Schedule (no visibility radio was ever ticked).
- Scheduled: gc_ep25 6L1iF8m7xqw Dec 20 2:10 PM; short1 GbXQ4IeemTo Dec 21 7:10 PM; short2 e6fwwVaL6Do Dec 22 12:10 PM; short3 fQyNstcf8eQ Dec 23 8:10 AM;
  made for kids, custom thumbnail (data: image in the dialog; the explainer's BOING! picture seen in the preview). Commits fc73c99, 472bc9d, f84b6b8, 4b0aff9.
  The Shorts list then read the three new rows Scheduled Dec 21-23.
- Studio switched back to The Animated Zoo at the end; drawer name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
