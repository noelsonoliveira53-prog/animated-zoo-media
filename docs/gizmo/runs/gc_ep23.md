# gc_ep23 "Why Is the Ocean Salty? Gizmo Explains" (Gizmo daily run, Dec 15 9:52 PM to Dec 16 ET, session_014CFVfYeN2tKBdKztdrh3to)

## Result in one line
The first Gizmo explainer told by FLOW (one story, Gizmo and his helper Pal talking, no answer signs or pauses inside it, one random quiz of 2 at the
end) and its three Shorts were built and checked; entries "to_upload" (explainer Dec 18 2:10 PM; Shorts Dec 19 7:10 PM, Dec 20 12:10 PM, Dec 21 8:10 AM).
NOT uploaded: the PC's built-in browser was not reachable (see "Upload").

`upload_guard.py --audit --channel gizmo` at the start: 88 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "Why Is the Ocean Salty?" (angle "rivers carry tiny bits of salt from rocks to the sea; water rises, salt stays"), id gc_ep23;
claimed in 9bf143d. The folder in /home/claude was a full clone; it was switched to the light sparse checkout of the run prompt (no re-clone).
2 CPU cores: explainer render 34 min, each Short about 11 min, AV1 about 21 min.

## Files
- `cartoon/gc_ep23.mp4`: AV1 3840x2160, 339.6 s (own content 309.4 s + Gizmo's intro 2 x 15 s at 15.3 s and 324.4 s), parts 86.3 / 83.1 / 89.1 s.
- `cartoon/gc_ep23_short1.mp4` "Where Does Beach Salt Come From?" 90.2 s, `_short2` "Can Rain Take Salt Out of Rocks?" 87.7 s, `_short3` "Why Does Salt
  Stay in the Sea?" 93.9 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro, no quiz.
- Thumbnails `brand/gizmo/thumb_gc_ep23.jpg` (SPARKLES!: the white salt left in the rock pool), `_short1` (SPARKLES!), `_short2` (PITTER PATTER!: the rock
  in the rain with its salt bits), `_short3` (WATER UP!: the sun lifting water vapor off the salty sea); no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Ocean #SaltWater #WaterCycle #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep23.py`: PAL, Gizmo's little pink helper robot, as a 2D rig (Gizmo's drawing in pink/violet with a heart and a yellow
  antenna bulb; same parts, so every Gizmo move works on her); places gbeach (sunny beach, big flat rock with a rock pool) and gmount (rocky mountain top
  where a stream begins); props: rock pool that dries to white salt, splash, glass of sea water with dissolved salt, salt shaker = sea wave, river jar vs
  sea jar, rock in the rain giving off salt bits, zoomed raindrop, stream salt bits, world rivers, sun lifting vapor off the sea, window-sill dish,
  rain cloud, white cloud. Places used: gbeach, gmount, ghills (gc_ep03), gsky (gc_ep11), gwindow, glab, the board.
- Pal's voice: af_sarah with pitch +3 and formant 1.1 (the voice Sandy the baby camel uses on The Animated Zoo, so not a new kind of sound). Pal is a new
  character drawing Noelson has not seen.

## FLOW (first Gizmo episode under it)
Plan check with flow_gate: pass. 0 answer signs inside the story, 0 stops over 1.5 s, no formula lines, no line said twice, 0 lines copied from gc_ep15-22.
Quiz drawn by quiz.pick("gc_ep23", BANK of 5): 2 questions (water goes up / rivers carry the salt), right answers on different sides, part 0, right
before the goodbye. Story: Pal finds salt on a rock -> where does it come from (a mystery) -> up the river to the mountain, rain dissolving salt out of the
rocks seen through Gizmo's zoom screen (too small to see) -> back to the beach, the sun's trick, the window-sill dish (too slow to see) with a callback to
the rock. Three problem kinds, two voices in most scenes, flights carried across the part cuts (they fly out of the top of the frame and in at the next place).

## Facts (read at the source on Dec 15 2026 about 10:05 PM ET by the page reader; quotes at the top of the episode file)
NOAA Ocean Service "Why is the ocean salty?" and "Why are rivers not salty?", USGS Water Science School "Why is the ocean salty?", WHOI "What makes the
ocean salty?", The Conversation "Curious kids: why is the sea salty?", Frontiers for Young Minds "Why is the ocean salty?". All six loaded.
Not said: percentages and parts per thousand, the salt-over-the-land comparison (one page, "by some estimates"), billions vs millions of years (the
pages differ; the film says "a very, very long time"), sodium and chloride by name, volcanoes. The sea-floor vents line was written and then cut for length
(part 3 was 99.7 s). Safe: nobody drinks or tastes sea water; the dish of sea water left by a sunny window is the only thing a child could copy, and it is safe.

## What was looked at
- Plan check: pass (339.6 s, 812/812 words placed, 54/54 cuts on the half-beat, intro tunes 6/6 on a beat, longest gap 5.8 s). r1: parts 92.2 / 83.1 /
  99.7 s and four 6 s stretches: lines shortened, the vents shot cut, motion added.
- `listen.py --episode gc_ep23` before the render: C major (fit 0.98), no click, no silence; CLASH lines only the bed's known E4 + F2 (37, 77, 177, 247,
  287, 297 s), none inside the intro tune shots. Picture looked at.
- Stills: every shot in 16:9 (r1-r5) and every Short shot in 9:16 (r1-r4 + the changed shots). Defects 1-4.
- Explainer: --check4k, pace 0 over 8 s (longest 7.1 s), MARK yes and corner sheet looked at (only sky/clouds/board under the mark), BOOKENDS yes,
  frames of every shot end + the quiz reveals + mid-frames of the splash, drying pool, dissolving and vapor (62 frames) and the splash at 30.1-30.9 s,
  listen.py on the file (no click, no silence, -15.7 LUFS, true peak -1.4 dB; the known level dip at the closing intro join, 324 s; picture looked at; it
  measures, it does not hear). AV1 file: 4K, AV1 + AAC, 339.6 s, MARK yes, BOOKENDS yes, three frames looked at.
- Shorts: --check4k 2160x3840, MARK yes and corner sheets looked at, frames of every shot end looked at, listen.py (no click, no silence, about -15.8 LUFS).
  Pace: Short 1 longest 5.8 s; Short 2 r1 8.8 s and Short 3 r1 8.5 s FAILED (defect 5): fixed and rendered again: r2 longest 6.5 s and 5.5 s, 0 over 8 s;
  r2 frames, corner sheets and listen.py looked at again.
- review.py: PASS x4 (contact sheets looked at); `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4.

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): words on Pal's and Gizmo's heads in almost every close-up (close cameras too tight for a word beside the head); the rain cloud out of
   the frame in its own shot; robots under the quiz sign over the hills; board words on the shaker cap / globe / sun; the cycle board small; the mountain
   boulders drawn as flat pale ovals that read as holes. FIXED r2 (close cameras 1.22-1.3 x wider, words at fx .82 fy .26).
2. Stills r2: A LONG, LONG TIME cut at the right edge. FIXED.
3. Stills 9:16 r1-r3: half a robot at the frame edge in six shots (splash, rivers, stream, sky, dish, now-I-know), captions on the robots' jets in the
   mountain pair shots, the flying-off words on Gizmo, robots under the title band over the hills. FIXED (their own 9:16 cameras, TWO floor .68, the
   robots fly out of the top of the frame, hidden in the rivers shot).
4. Thumbnails r1: Short 2's and Short 3's object about a third of the frame. FIXED (enlarged).
5. Short 2 r1 and Short 3 r1: one stretch each of 8.8 / 8.5 s with no counted visual change in 9:16 (Pal's close-up after the 4-billion-tons board; the
   two sky shots on one slow 9:16 view). FIXED in the 9:16 cameras only (a strong push-in; the rain shot its own view), so the rendered explainer is
   unchanged; rendered again.
6. Left: the rain shows from the first frame of "rain over the land again" (the FALL fromTo draws its start state at once); the cloud drifts out of the
   9:16 view at the end of that shot; QUIZ TIME! close to the lab window frame.
7. OPEN (known, every build): the short level dip where the closing intro joins (about 324 s).

## Not checked
- How Gizmo's and Pal's voices and the music sound to a person (listen.py measures; it does not hear); how "acidic", "dissolves", "vapor" sound (not
  phonemize-checked).
- Motion (the splash, the pool drying, the rain, the vapor rising, the flights) was looked at in still frames only.
- review.py: no lesson spec for the word check, no --job (as for gc_ep01-22). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Not done. At about 12:20 AM ET, before arming anything, the built-in browser tools answered "The device this session is bound to is not connected to
the bridge" (Noelson's PC offline or the Claude desktop app closed), and then left the session. Nothing was typed or uploaded; Studio was not opened.
The four entries stay "to_upload" with every field filled; the next Gizmo run (or a run with the PC online) uploads them on their slots (explainer
Dec 18 2:10 PM, Shorts Dec 19 7:10 PM, Dec 20 12:10 PM, Dec 21 8:10 AM).
