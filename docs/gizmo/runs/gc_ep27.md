# gc_ep27 "How Does a Mirror Work? Gizmo Explains" (Gizmo daily run, Dec 20 about 10:10 PM to Dec 21 ET, session_014CFVfXh4UQVjT9oxvDY6Vn)

## Start
The session's own repository setup failed (REPO_SETUP_FAILED: a full copy of the repo, about 41 GB). The light clone of docs/CARTOON_RUN.md "Setup" worked:
55 s, 6.8 GB with the checkout. `--audit --channel gizmo`: 98 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "How Does a Mirror Work?", id gc_ep27, slots Dec 22 2:10 PM (explainer), Dec 23 7:10 PM, Dec 24 12:10 PM, Dec 25 8:10 AM (Shorts); claimed in bd0ca85.
The six held old-style Shorts (FLOW_REBUILD_SHORTS.md) were not touched and are not rebuilt.

## Files
- `cartoon/gc_ep27.mp4`: AV1 3840x2160, 345.9 s (own content about 316 s + Gizmo's intro 2 x 15 s), parts 86.6 / 83.4 / 84.1 s, 82.0 MB.
- `cartoon/gc_ep27_short1.mp4` "Why Can't You See Yourself in Paper?" 91.2 s, `_short2` "Why Are Words Backwards in a Mirror?" 86.8 s, `_short3` "Can a Mirror
  See Around a Corner?" 88.5 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro, no quiz.
- Thumbnails `brand/gizmo/thumb_gc_ep27.jpg` (THAT'S ME!), `_short1` (NO PAL!), `_short2` (HUH?), `_short3` (FOUND IT!): looked at, the main one also at 168x94.
- New `studio/cartoon/art_gc_ep27.py`: Pal from behind (pal_b) and Pal upside down in water (pal_r); places gmirror (the lab corner with a big standing mirror) and
  glake (a still pond); signs, clear sheet, paper, tray, ball, toy box, small mirror, ripples, spoon, nine board pictures. Nothing that existed was changed.
  How the mirror works on screen: Pal from behind and a second actor "refl" in the glass; BOTH / HOP2 / LEAN move them together, on the same side.

## FLOW
Plan check with flow_gate: pass; 0 lines copied from earlier episodes. Quiz by quiz.pick (bank of 5): 3 questions (a tilted mirror; metal; front to back).
Story: a pink robot in the big mirror does what Pal does -> it is Pal's own light, bounced back -> she wants a mirror by her bed, tries paper: no Pal (bumps scatter
the light) -> a shiny tray -> her HELLO sign looks backwards -> same side stays the same side, a mirror flips front to back, she turned the sign herself -> she writes it
the wrong way around -> the ball rolls behind the toy box -> a ball at a wall, light at a mirror -> a tilted mirror finds it -> periscope, pond, spoon -> goodnight wave.

## Facts (read at the source Dec 20 2026 about 10:35 PM ET by the page reader; quotes at the top of the episode file)
Science Buddies (read to 69% of the page), Wonderopolis (stored copy), Mental Floss, Kiddle, West Texas A&M (Baird), Explain that Stuff, OpenStax (stored copy), Questacon
(stored copy). All eight answered. CHANGED: topics.json's angle says "left and right swap"; two of the sources say a mirror does not do that, it flips front to back.
The episode teaches front to back.

## What was looked at
- Stills of every shot in 16:9 (3 rounds) and 9:16 (3 rounds). listen.py --episode before both renders: C major, no click, no silence; the bed's known E4+F2; round 1
  also showed B4+C6 for 0.26 s at 293 s in the quiz (not in a tune shot; not there in round 2).
- Explainer render 1: pace FAIL (8.2 s at 0:28); a sign left in the air at 2:12. Render 2: --check4k yes, pace 0 over 8 s (longest 7.1 s), MARK yes, BOOKENDS yes, frames of
  every shot (middle and end) with all three quiz reveals, corner sheet, listen.py picture (-15.8 LUFS, true peak -1.4 dB, no click, no silence).
- Shorts: --check4k yes, pace longest 5.2 / 5.8 / 7.2 s, MARK yes, corner sheets, frames (Short 1 every 2 s, Shorts 2-3 three per shot), listen.py, all looked at.
- review.py PASS x4. upload_guard OK x4; the explainer with "same_topic_ok" (it matched gc_ep04, the heart, on the words "How Does ... Work").

## Defects
1. Stills r1: Pal cut at the left; feet under the caption; FOUND IT! on the ring, BOUNCE! on the board's edge, five words touching props or heads. FIXED.
2. 9:16: Pal out of frame when the ball rolls, cut in the tray shot; WOBBLY! on her face. FIXED.
3. Pace 8.2 s: one wide shot with two small robots hopping and leaning is not a change for pace_check. Split in two shots. FIXED.
4. ARMS() puts BOTH arms back to 0: on a character holding a prop (HOLD) the arm drops and the prop stays in the air. FIXED (no ARMS or hops in a HOLD shot).
5. LEFT (engine): the iris wipe's blue disc with a yellow middle; the short level dip at the first intro's join (0:14).

## Not checked
How the voices and music sound to a person (listen.py measures, it does not hear); motion was looked at in frames only; review.py had no lesson spec or --job. No dub tracks
(the rule waits for Noelson's yes). Noelson has not seen the new drawings.

## Upload
- Dec 21 about 1:05-1:12 AM ET, built-in browser on the PC; no Zoo upload commit in the 30 minutes before; no sign-in page, no limit message. Uploads in the last 24 hours
  before these four: 10 by upload_guard's count.
- Channel name "Gizmo Explains" and id UCJaMYOrKCEA54kaOMyYNiKQ read before arming each file and before each Schedule click; window.__SHA = 92fb252, __PLAN = upload_plan_gizmo_v3.json;
  no row with any of the four titles on the content lists before (30 rows read on each, gc_ep26 and its Shorts there as control); armed file sizes equal the local files.
- "We're still checking your content" came for the explainer and Shorts 2 and 3 (a notice, Got it). Confirmations read the planned dates and times; read back on the lists as Scheduled.
- Scheduled: gc_ep27 D9FJRYL3tWI Dec 22 2:10 PM; short1 8-_U3DQgz8g Dec 23 7:10 PM; short2 mGqRFvUJC3U Dec 24 12:10 PM; short3 eHQXA9bh5Q0 Dec 25 8:10 AM; made for kids, custom
  thumbnails. Each id recorded, committed and pushed right after its confirmation.
- Studio switched back to The Animated Zoo at the end; its name read.
