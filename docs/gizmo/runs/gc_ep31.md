# gc_ep31 "Why Do Stars Twinkle?" (Gizmo daily run Jan 1-2 2027, session_014CFVfZK2xm5sEcFdqQQAFM)

`--next explainer --channel gizmo` printed gc_ep31 as "unfinished_first": it was claimed on Dec 24 (10:06 PM ET, session_014CFVfVzvD6q3Q3t9FGX5s6) and never
started (no episode file; the Dec 24 builds did not begin, see the Jan 1 move of the videos off main). Its slots had passed: re-claimed Jan 1 about 4:55 PM ET
with the free slots `--next` printed (explainer Jan 2 2:10 PM, Shorts Jan 3 8:10 AM, Jan 4 12:10 PM, Jan 5 7:10 PM), commit c10165d (before the Jan 1 restart of main).
The audit had 0 FAIL lines. The six held old-style Shorts (hold_flow_rebuild) all read Private in Studio (each video page read); they were not rebuilt in this run.

TAKEN OVER while still being built: at 9:50 PM ET session_014CFVfWMdtra7zra4ACe6zs took gc_ep31 over (this session's last push was at 5:41 PM; it was rendering
and fixing pace between 5:41 and 11:45 PM without pushing, so the 3-hour rule read the episode as abandoned). That session moved two 9:16 board labels of Short 3
(MORE AIR, PINPOINT / DISK); this session took that change (they covered Pal's dot and the star's line) and rendered Short 3 again. The files uploaded are this
session's. LESSON: push something (a run-note line) at least every 2 hours during a long build.

Built: studio/cartoon/episodes/gc_ep31.py, studio/cartoon/art_gc_ep31.py (props: the big star, the calm star, a planet, three low stars, Pal's star map on an easel,
a glass of water, boards: the light's trip through space and air, the wavy car over a hot road, a finger in water, warm and cool layers, overhead and horizon,
pinpoint and disk; places gnight (gc_ep10), gspace (gc_ep02), gbench, glab, the picture board). toon.py: a word can be "portrait_only" (the mirror of
landscape_only; two lines; old episodes unchanged, zc_ep02's plan check passes; no episode uses it now).
Parts 87.8 / 88.4 / 85.6 s; whole file 357.1 s, own content about 327 s (the two Gizmo intros 30.2 s).
Files: cartoon/gc_ep31.mp4 (AV1, 3840x2160, 357.1 s); Shorts (2160x3840, as rendered): short1 "Is That Star Blinking at Us?" 92.8 s, short2 "How Does Air Bend
Starlight?" 94.4 s, short3 "Do Stars Twinkle in Space?" 90.8 s (rendered a second time with the other session's two label moves). Thumbnails brand/gizmo/thumb_gc_ep31*.jpg (WIGGLE!, WIGGLY!, ZIG-ZAG!, STEADY!).

## FLOW
Plan check with flow_gate: pass; 0 lines copied from earlier episodes; 817/817 words placed; all cuts on the half-beat. Quiz by quiz.pick (bank of 5): 3
questions (do stars twinkle in space: NO, right sign left; where do stars twinkle more: LOW, left; which shines more steadily: A PLANET, right).
Story: on the night hill Pal's star map comes out scribbly because the brightest star keeps flickering -> stars are so far away we see them as tiny points; the
light crosses space in a straight line, then Earth's air; air bends light (the wavy car over a hot road) -> at the bench a finger in a glass of water seems to jump
to the side; warm air bends light less, cool air more; the light takes a zig-zag path through the wobbling air; some reaches the eye, some is bent away and the star
seems to disappear for a moment: the twinkle, called scintillation -> up in Gizmo's little rocket, above the air, the stars shine steadily (astronauts see that);
back on the hill the low stars twinkle more (more air); a planet shines steadily (closer, a tiny disk whose zigs and zags cancel out); callback "This evening, I
thought my star was winking at me". Three kinds of problem: a star that seems to blink, air you cannot see, a light that will not twinkle.

## Facts (read at the source Jan 1 2027 about 5:10 PM ET by the page reader; quotes at the top of the episode file)
NASA StarChild "Why do stars twinkle?" (stored copy), Space.com "Why do stars twinkle?" (stored copy), EarthSky "Why do stars twinkle, but planets don't?" (Deborah
Byrd, live page), Hong Kong Observatory "Why do stars twinkle?" (LEE Boon-ying, stored copy), WSU Ask Dr. Universe "Why do stars blink?" (stored copy). Left OUT:
what a star is made of, how far away stars are, colour changes, the Sun being a star (only implied on the pages read).

## What was looked at
- Plan check (flow_gate) on the long and all three Shorts after every change. listen.py --episode before the render: C major, no click, no silence; CLASH lines only
  the bed's known E4 over F2 (47.4, 327.4 s); no tune shot.
- Stills of every shot in 16:9 (rounds 1-2, then each fixed shot again) and in 9:16 for all three Shorts (rounds 1-3, then each fixed shot again).
- Explainer, final render (the 5th 4K render, see Defects): --check4k yes, pace longest 7.5 s (0 over 8), MARK yes, BOOKENDS yes, corner sheet looked at (render 4,
  same corner picture; only the lab's flowerpots pass under the mark at 4:50), listen.py on the file (-15.8 LUFS, true peak -1.4 dB, no click, no silence) and its
  picture. AV1 file: --check4k yes, MARK yes, BOOKENDS yes, frames of the middle and end of every shot looked at (110 frames; all three quiz questions with both
  signs and their reveals). review.py PASS (no lesson spec or --job: words and scene plan not checked by it).
- Shorts 1, 2 and 3 (final renders): --check4k yes, pace longest 7.0 / 6.8 / 7.6 s (0 over 8), MARK yes, corner sheets looked at, frames of the middle and end of
  every shot, listen.py (-15.9 / -15.7 / -15.9 LUFS, no click, no silence), review.py PASS.
- Thumbnails looked at (the main one also at 168x94); none of their words is in their title. upload_guard OK TO UPLOAD for each.

## Defects
docs/IMPROVE.md, section "2027-01-01 (Gizmo daily run)". The big ones: `fly` goes TO a spot (sent both robots out of the space shot); pace_check in 9:16 cannot
see a cut between two close-ups on the same hill, nor a word that appears during a slow push-in or beside a twinkling star: only real cuts fixed the long
stretches (three extra 4K renders of the explainer and one of Short 1 lost; the next build runs `--short N --draft` + pace_check for every Short first).
LEFT: the iris wipe's disc in the last frames before iris cuts (engine, as before). Two helper props (STR9, MAP9) in the episode file are unused.

## Not checked
How the voices and music sound to a person (listen.py measures, it does not hear); motion was looked at in frames only; no dub tracks (the rule waits for
Noelson's yes). Noelson has not seen the new props (the stars, the planet, the star map, the finger in the glass, the air layers).

## Upload
- Jan 1 11:50 PM - Jan 2 ET, built-in browser on the PC; the last other Studio use ended 11:44 PM ET ("Studio free again: Dog TV"); the lock file studio/STUDIO_BUSY
  was committed before and removed after; no sign-in page, no limit message.
- Studio was already on Gizmo Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread
  before every Schedule; window.__SHA = 0ca01e3 (pushed, holds the files), __PLAN = upload_plan_gizmo_v3.json, __CHAN = Gizmo Explains; zlive live = [] for every
  title (30 rows read; controls gc_ep30 explainer and Short 3 found); armed sizes equal the local files; time zone GMT-0500.
- Scheduled: explainer xT-qD6UKRkY Jan 2 2:10 PM; Short 1 dIB4wpqogyY Jan 3 8:10 AM; Short 2 ACJb0x-xfaU Jan 4 12:10 PM (each Schedule brought "We're still
  checking your content", Got it; the confirmation read the date and time). Made for kids, custom thumbnails. Each id recorded, committed and pushed right after
  its confirmation. Studio switched back to The Animated Zoo (drawer name and id UC1YuY8nqnViTtm85qxE_M1w read) while Short 3 rendered again.
- Short 3, after its second render: Studio switched to Gizmo Explains again (avatar menu > Switch account; name and id read), zlive live = [] (30 rows, control: Short 2
  ACJb0x-xfaU Scheduled), __SHA 1449309, scheduled zwXxS_hmnIM Jan 5 7:10 PM (confirmation read), recorded and pushed; Studio switched back to The Animated Zoo
  (name and UC1YuY8nqnViTtm85qxE_M1w read) and studio/STUDIO_BUSY removed. Uploads in the 24 hours before these: not read from a deep history (the clone is
  shallow since the Jan 1 restart of main; upload_guard counted the commit messages and said OK); Studio showed no limit message.
