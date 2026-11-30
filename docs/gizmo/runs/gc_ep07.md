# gc_ep07 "Why Does Ice Melt? Gizmo Explains": built (Gizmo daily run, Nov 29 9:41 PM to Nov 30 ET, session_014CFVfVQAgNcv615ecFaKQm)

## Result in one line
A new 2D explainer on ice, melting and freezing (Gizmo's main intro at both ends) and its three Shorts were built, checked and SCHEDULED on Gizmo Explains:
gc_ep07 hj4b2eAJFN4 (Dec 2 2:10 PM), gc_ep07_short1 7VfDqpFm6vg (Dec 3 7:10 PM), gc_ep07_short2 oQPB0zK-e5U (Dec 4 12:10 PM), gc_ep07_short3 1WzEOAfQklg (Dec 5 8:10 AM).
`upload_guard.py --audit --channel gizmo` at the start: 24 live videos, 0 failures. `--next` printed nothing unfinished and no Shorts missing, so this run took the next title.

## Files
- `cartoon/gc_ep07.mp4`: AV1 3840x2160, 356.5 s (own content ~326 s + Gizmo's intro 2 x ~15 s at 11.2 s and 341 s), 70 shots, 25 questions with answer signs (21 counted by the plan as questions, plus 4 quiz/quick checks); parts 88.4 / 88.4 / 88.8 s.
- `cartoon/gc_ep07_short1.mp4` "What Is Ice Made Of?" 92.5 s, `_short2` "What Makes Ice Melt?" 92.9 s (rendered twice, see defects), `_short3` "Can Water Turn Back Into Ice?" 93.0 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep07.jpg` (DRIP DRIP!), `_short1` (SO COLD), `_short2` (HEAT!), `_short3` (BRRR!); thumb.py word check passed, no mark; looked at full size, the main one also at 168x94.
- New: `studio/cartoon/art_gc_ep07.py` (places `gkitchen`: Gizmo's kitchen with a fridge and freezer, counter and sunny window; `gsnow`: a snowy yard with pines and a red shed; props: ice cube that melts into a puddle, plate, tall glass and round bowl of water, glass with a floating cube, jug that pours, ice cube tray that freezes, open freezer, thermometer with a 0°C / 32°F mark, tiny bits that wiggle, icicles that drip, snow pile that melts, big snowflake), `studio/cartoon/episodes/gc_ep07.py`. Places: glab, gbench, gwindow, gkitchen, gsnow, gpark (from art_gc_ep03), the board.

## Facts (read at the source on Nov 29 2026, quotes at the top of the episode file)
Science Learning Hub NZ "Melting and freezing" and "Solids, liquids and gases"; National Geographic Education "Ice"; Ducksters "Melting and Boiling"; UCAR Center for Science Education "What Are Snowflakes?"; Britannica Kids "ice".
Taken out (on no page read today): ice melting faster in the sun than in the shade, how icicles form, why ice is lighter beyond "lighter".
Safety: no stove, oven or hot water; the only things to do are pretend moves, rubbing hands, and watching an ice cube melt on a plate "with a grown-up"; nobody puts ice in a mouth.

## What was looked at
- Plan check: pass (356.5 s, 677/677 words placed, 70/70 cuts on the half-beat, intro songs 6/6 on a beat, no stretch over 6 s; one "Brrr!" line was flagged as a pronunciation suspect and rewritten without it), run again before the render and before "to_upload".
- `listen.py --episode gc_ep07` before the render: C major (fit 0.98), no click; CLASH lines only the bed's E over F (known) and one B4 + C6 0.25 s at 84.6 s (answer ding over the bed's B, known), none inside the intro scores. Picture looked at.
- Stills: every shot in 16:9 (round 1, round 2 for 17 shots, round 3 for 7, round 4 for 4 after render 1) and every Short shot in 9:16 (round 1, then the changed ones twice).
- Finished files: `--check4k` (explainer render 2, 3 Shorts, AV1), `pace_check.py --max 8` (explainer render 2: 0 stretches, longest 7.5 s; Shorts longest 5.2 / 6.5 / 5.0 s), `watermark.py check --channel gizmo` MARK yes on all, corner sheets of all four looked at (nothing under the mark), `bookends.py check --channel gizmo` BOOKENDS yes (render 2 and AV1),
  frames of every shot's middle and every answer reveal (explainer: 86 frames of render 1, then the 4 changed shots in render 2; each Short its own sheet), `listen.py` on all four renders (no click, no silence, -16 LUFS, true peak -1.4 dB; pictures looked at; it measures, it does not hear), review.py on the four files in cartoon/ (see below).

## Defects found and fixed
1. Stills r1 16:9: ICE! on the bench screen then on the glass; LIQUID! on the watermark corner; the park puddle cut at the frame edge; FLOW!/WIGGLE! on the shelf; the "sun comes out" question had no sun in the picture (out of the camera's top), then the sun sat under the watermark; the jug cut at the top of the tray shot; ICICLES! on the door, then cut at the left edge; the puddle under the caption in the snow shot; "again and again" ended with the puddle still showing; the part 3 recap's melt tween left a puddle; question 5 and quiz 3 signs on the props under a tight camera (wider question camera now).
2. Stills r1 9:16: WHAT? on the cube, LIQUID! (pour) on the jug, LIQUID! (park) on the puddle, heat lines under the title band, MELTING! on the heat lines, the sun behind the title band, WATER! on the jug, the icicles cut at both edges.
3. Render 1 of the explainer: pace_check 8.8 s (question 1b + "still a cube", same framing): new close-up and push. TALL! on the glass, puddle under the caption: moved. Explainer rendered a second time (longest 7.5 s).
4. Short 2 render 1: Gizmo's arm cut at the left edge of the snowy-yard shot (pcam x 900 for Gizmo at 560): pcam x 800, Short 2 rendered again.

## Open / not checked
- The small blue iris-wipe dot at the frame centre in the last frames before an iris cut (part 2 and part 3 recaps), known in toon.py.
- Short 1: LIQUID! touches the top of the two-line caption in the pour shot (readable, nothing hidden).
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-06).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).

## Upload (Nov 30, about 12:35-1:05 AM ET)
- No Zoo upload commit in the 30 minutes before; Studio was already on Gizmo Explains (drawer "Gizmo Explains", URL channel id UCJaMYOrKCEA54kaOMyYNiKQ), read again on every dialog's Schedule step.
- window.__SHA = 6a230f8 (the pushed "to_upload" commit), window.__PLAN = upload_plan_gizmo_v3.json (zmeta patched in-page to read it); upload_guard OK TO UPLOAD x4; zlive live = [] on the Videos list (rows_read 15) and the Shorts list (22-24); each armed file's size matched the local file (short2 = render 2).
- Made for kids, custom thumbnail set (data: / i9.ytimg image read in the dialog), title and description from the plan; each confirmation read ("will be set to public on ..."); Shorts list afterwards shows the three rows "Scheduled" Dec 3/4/5. Each id committed and pushed right after its confirmation.
- Studio's checks: the explainer showed "We're still checking your content" (acknowledged with "Got it", as for gc_ep06); Short 2 and Short 3 read "Checks complete. No issues found."; Short 1 was still checking when scheduled. Results not read later.
- Upload count: 15 "scheduled" commit messages in the 24 hours before (the clone has no older history, so this is from commit messages only), 19 with these four; Studio showed no "Daily upload limit reached".
- Studio switched back to The Animated Zoo (drawer "The Animated Zoo", URL UC1YuY8nqnViTtm85qxE_M1w).
