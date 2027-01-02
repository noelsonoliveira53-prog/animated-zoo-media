# gc_ep14 "Where Does Light Come From? Gizmo Explains" (Gizmo daily run, Dec 6 9:52 PM to Dec 7 ~1:15 AM ET, session_014CFVfUir3JMEMr1VzbCr7T)

## Result in one line
A new 2D explainer on where light comes from (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer ymKSakZJetk Dec 9 2:10 PM; Shorts 9MHd_7vmFtQ Dec 10 7:10 PM, YjOZCmJXI5M Dec 11 12:10 PM, kH-9F6M7A-U Dec 12 8:10 AM.

`upload_guard.py --audit --channel gizmo` at the start: 52 live, 0 failures; at the end 56, 0 failures. `--next explainer --channel gizmo` printed nothing unfinished,
no Shorts missing, nothing waiting, and "Where Does Light Come From?" (angle "the Sun, lamps; light travels in straight lines"), id gc_ep14; claimed in 7c48a05.
It was the last topic in docs/gizmo/topics.json: five new calm topics were added (leaves changing colour, plants drinking water, lungs, sleep, snowflakes);
`--next` now prints gc_ep15 "Why Do Leaves Change Color?". The clone in /home/claude was already there (full checkout, not sparse): updated, not cloned again.
The container had been recycled: setup.sh and hyperframes@0.8.231 again. Explainer render about 42 min, each Short about 10-11 min, AV1 about 30 min (slowed
by checks run at the same time).

## Files
- `cartoon/gc_ep14.mp4`: AV1 3840x2160, 362.1 s (own content about 332 s + Gizmo's intro 2 x about 15 s at 16.2 s and 346 s), 63 shots, 21 questions by the plan.
- `cartoon/gc_ep14_short1.mp4` "Is the Sun a Star?" 89.7 s, `_short2` "Can Animals Make Their Own Light?" 90.6 s, `_short3` "Does Light Travel in Straight
  Lines?" 92.4 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep14.jpg` (SUNSHINE!: the glowing Sun over the yard), `_short1` (GLOWING!: the Sun with its halo on the board), `_short2`
  (BLINK!: the firefly with its glowing tail at night), `_short3` (ZOOM!: the flashlight and its straight rays); thumb.py word check passed, no mark; looked at
  full size and the main one at 168x94. Short 3's first thumbnail had the rays cut at the right: smaller, looked at again.
- Hashtags on all four: #GizmoExplains #Light #Sun #Fireflies #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep14.py` (no new place; props: the Sun with a halo, Sun/lamp/firefly row with rings, sunlight dot travelling Sun to Earth with a
  clock, a sunflower under the Sun, a desk lamp that switches on, lamp and wooden block, a firefly with glowing tail and flapping wings, a squid with glowing spots,
  Sun-Moon-Earth with sunlight bouncing off the Moon, a flashlight with straight rays, lamp-ball-eye, night fireflies, twinkling stars),
  `studio/cartoon/episodes/gc_ep14.py`. Places: glab, gbench, gpark, gyard, gshow, gnight, the board.

## Facts (read at the source on Dec 6 2026, quotes at the top of the episode file)
Kiddle "Light facts for kids" and "Firefly facts for kids", NASA Space Place "All About the Sun" and "All About the Moon", NASA Science "Moonlight", Smithsonian
How Things Fly (sunlight 8 min 20 s), National Geographic Kids "Firefly", TIME for Kids "Bioluminescent": loaded by the page reader, quotes copied verbatim.
Kiddle "Sun" was read only partly (truncated page): nothing taken from its unread part. Not said (on no page read): mirrors, any speed number, why stars glow,
fire or candles, electricity, star distances, the fireflies' mate-finding. Safe: copy-me actions are a Sun with the arms, pretending to click a lamp, open/close
hands, arms out straight, looking around; "Never look right at the Sun!" said once; no fire, no plugs.

## What was looked at
- Plan check: pass (362.1 s, 685/685 words placed, 58/58 cuts on the half-beat, intro tunes 6/6 on a beat). First version 298 s own content, one 6.1 s stretch
  in the blink copy-me, parts 81.6 / 79.4 / 65 s: fixed (part 3 got the "Does the ball make its own light?" question and answer, "light is energy" and a
  look-around copy-me; repeats in the say-it shots; longer lines; a body rock in the blink shot). Parts 85.3 / 86.3 / 88.4 s; Shorts 89.7 / 90.6 / 92.4 s.
- `listen.py --episode gc_ep14` before the render: C major (fit 0.97), no click; CLASH lines only the bed's known E over F and B4 + C6; none in the intro scores.
- Stills: every shot in 16:9 (round 1, changed shots in rounds 2-4), every Short shot in 9:16 (round 1, changed shots in rounds 2-3).
- Explainer render 1: --check4k, pace longest 7.1 s (0 over 8), MARK yes and corner sheet looked at (nothing under the mark), BOOKENDS yes, 90 frames (every shot
  end and every question's middle) looked at, listen.py on the file (no click, no silence, -16.1 LUFS, true peak -1.4 dB; picture looked at; it measures, it does
  not hear). One render was enough.
- Shorts: --check4k 2160x3840, pace longest 6.5 / 6.2 / 6.0 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at,
  listen.py on each (no click, no silence, about -16 LUFS; pictures looked at).
- AV1: --check4k, MARK yes, BOOKENDS yes, two frames looked at. review.py PASS on the four files (main contact sheet looked at). upload_guard OK TO UPLOAD x4
  (the explainer with --same-topic-ok, see defect 5).
- Upload (Dec 7 ~12:30-1:10 AM ET): no Zoo upload commit in the 30 min before; 11 of 20 in the 24 h before by the commit log; Studio showed no limit message.
  Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ
  read before arming and on every Schedule step; window.__SHA = 90d78b0 (the to_upload commit), zmeta reading __PLAN = upload_plan_gizmo_v3.json (helpers pasted);
  zlive live = [] for all four titles (Videos list rows_read 22, Shorts list 30); each armed file's size matched the local file; made for kids, custom thumbnail
  (data: / i9.ytimg image in the dialog, bytes matched brand/gizmo); each confirmation read; the Shorts list then showed the three rows "Scheduled" Dec 10/11/12.
  Ids committed one by one. Studio switched back to The Animated Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.

## Defects (also in docs/IMPROVE.md)
1. Stills r1: words at fx .82 on board cameras cut by the right edge (DAYTIME!, STAR!, EARTH!, LAMP!, SQUID!, BOUNCE!, STRAIGHT!, ENERGY!); FIXED (fx .74).
2. Stills r1: the sunflower's soil floated above the yard fence; the squid's arms under the caption; Gizmo cut at the bottom in the gpark say-it shot and at the left
   in the gshow see-answer shot; THE SUN! and FIREFLY! crossed by twinkling stars; BYE-BYE! on the Sun's halo; SUNLIGHT! on Gizmo's head; FIXED, stills again.
3. 9:16 stills: answer signs over the Sun (question 1) and over the Moon (question 7); PLANTS! on the stem; Gizmo cut at the left in the gshow 9:16 view; the lamp
   and block too small; FIXED. Left as seen: in question 1's 9:16 view the Sun ends low, near the fence line, after the pull-out.
4. Frames (OPEN, known): the iris wipe into the next shot shows as a small blue ring in the last frames before an iris cut (seen at 315.0 s by the Sun) and fills
   one corner-sheet frame (4:25 of the explainer, 0:25 of Short 2). In the see-answer shot's first frames Gizmo's left hand touches the frame edge (whole by its end).
5. upload_guard: "Where Does Light Come From?" counted as the same topic as the live "Where Does Rain Come From?" and "Where Do Shadows Come From?" (title words only,
   OPEN since gc_ep09); handled with "same_topic_ok" on the lesson entry and --same-topic-ok at upload.
6. Checks run during the AV1 encode were slow (frame extraction and listen.py timed out once at 10 min): run frame checks before starting the encode.

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); pronunciation ("bioluminescence" is not said; "squid", "firefly").
- Motion (the travelling sunlight dot, the rays growing, the firefly wings, the twinkles) was looked at in still frames only, not watched at speed.
- Studio showed "We're still checking your content" on the explainer and on each Short (acknowledged with "Got it"); the explainer's confirmation said public
  Dec 9 2:10 PM after SD processing; the check results were not read afterwards.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-13). No dub tracks (the 3-language rule waits for Noelson's yes).
