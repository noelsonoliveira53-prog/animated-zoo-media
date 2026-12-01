# gc_ep08 "How Does Sound Travel? Gizmo Explains": built (Gizmo daily run, Nov 30 9:40 PM to Dec 1 ET, session_014CFVfVQAgNcv615ecFaKQm)

## Result in one line
A new 2D explainer on sound (Gizmo's main intro at both ends) and its three Shorts were built, checked and SCHEDULED on Gizmo Explains:
gc_ep08 l7eXfoG_QDM (Dec 3 2:10 PM), gc_ep08_short1 FjVOh0Jp0kg (Dec 4 7:10 PM), gc_ep08_short2 4RD07O5-ImQ (Dec 5 12:10 PM), gc_ep08_short3 nqsDMHDxWvA (Dec 6 8:10 AM).

`upload_guard.py --audit --channel gizmo` at the start: 28 live videos, 0 failures. `--next` printed nothing unfinished and no Shorts missing, so this run took the next title (gc_ep08, Dec 3 2:10 PM; Shorts Dec 4 7:10 PM, Dec 5 12:10 PM, Dec 6 8:10 AM), claimed in commit 393721d.
The session's container had been recycled (pyworld and the other voice packages missing): `npm i -g hyperframes@0.8.231` and `studio/zoo3d/setup.sh` again before the build. The repo clone in /home/claude was already there from the gc_ep07 run (not sparse); it was pulled, not cloned again.

## Files
- `cartoon/gc_ep08.mp4`: AV1 3840x2160, 350.2 s (own content about 320 s + Gizmo's intro 2 x about 15 s at 11.6 s and 336.9 s), 69 shots, 23 questions counted by the plan (answer signs and thinking time) plus the copy-me shots; parts 83.8 / 87.5 / 86.6 s.
- `cartoon/gc_ep08_short1.mp4` "What Makes a Sound?" 87.5 s, `_short2` "Can Sound Travel Through Water?" 91.7 s, `_short3` "How Do Your Ears Hear?" 90.4 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep08.jpg` (BOOM!), `_short1` (DING!), `_short2` (SO FAST), `_short3` (CATCH!); thumb.py word check passed, no mark; looked at full size, the main one also at 168x94.
- Hashtag lines: written by another session at 12:23 AM (owner's new rule, Dec 1 12:16 AM); Short 3's topic tags changed here to "#Sound #Hearing" (it is about the ear); `hashtags.py --check` OK on all four.

- New: `studio/cartoon/art_gc_ep08.py` (places `gmusic`: Gizmo's music corner, violet wall, shelves with maracas, a tambourine and a recorder, a round rug; `gcliff`: a sunny valley with a tall rock wall on the right; props: drum whose top wiggles with a stick, hanging bell that swings with sound rings, sound-wave rings, a row of tiny air bits that bump, a child's head with a buzz at the throat, a big ear with canal, eardrum and three tiny bones, race lanes AIR / WATER / SOLID, wavy lines fast/slow and big/small, sound lines along the bench, a singing bird, an echo picture, calls that go out and come back), `studio/cartoon/episodes/gc_ep08.py`. Places: gmusic, glab, gbench, gpark, gspace (art_gc_ep02), gcliff, the board.

## Facts (read at the source on Nov 30 2026, quotes at the top of the episode file)
Britannica Kids "sound"; Science Learning Hub NZ "Hearing sound", "Sound on the move", "Hearing", "For sounds to be produced something needs to move"; Smithsonian How Things Fly "How does sound travel in space?"; Caltech IPAC Cool Cosmos "Can you hear sound in space?". All seven pages were read in full by the page reader.
Not said (not on a page read today): that the eardrum itself vibrates (the page says the waves reach it and it makes three bones vibrate: the line says exactly that), any number for the speed of sound, how a guitar works.
"Slow wiggles make a low sound" is the other side of Britannica's "The higher the frequency of a tone, the higher its pitch" and SLH's "A fast vibration ... higher pitch"; no page says "slow = low" in those words.
Safety: nothing loud, nothing in or near an ear; the things to do are pretend drumming, a hand on the throat while saying hello, a soft tap on a table with a grown-up, listening quietly, a squeak and a rumble.

## What was looked at
- Plan check (`toon.py gc_ep08 --plan`): pass (350.2 s, 661/661 words placed, 66/66 cuts on the half-beat, intro tunes 6/6 on a beat, no stretch over 6 s); one line was not aligned at first ("In water! Sound travels over four times faster in water than in air.") and was rewritten; run again before "to_upload" (exit 0).
- `listen.py --episode gc_ep08` before the render: C major (fit 0.98), no click; CLASH lines only the bed's E over F (known) and one B4 + C6 0.25 s at 243.6 s (answer ding over the bed, known), none inside the intro scores. Picture looked at.
- Stills: every shot in 16:9 (round 1, round 2 for all after fixes, round 3 for all, then the race shots twice more and the bump shot) and every Short shot in 9:16 (round 1 all three, round 2 all three, then the changed shots).
- Finished files: `--check4k` (explainer renders 1-3, every Short render, AV1), `pace_check.py --max 8` (explainer render 3: 0 stretches, longest 7.5 s; Shorts 0 stretches, longest 5.5 / 4.8 / 5.0 s), `watermark.py check --channel gizmo` MARK yes on all, corner sheets of the explainer and every Short looked at (only backdrop under the mark; Short 3 at 60.0 s shows the frame of an iris wipe without the mark for that instant), `bookends.py check --channel gizmo` BOOKENDS yes (render 2 and AV1),
  frames of every shot's middle and every answer reveal of render 1 (92 frames), then the changed shots of renders 2 and 3; each Short: a frame of every shot's middle and every question's end, after each render; `listen.py` on the explainer and the three Shorts (no click, no silence, about -16 LUFS, true peak -1.3 / -1.4 dB; pictures looked at; it measures, it does not hear); review.py PASS on the four files in cartoon/ (contact sheets looked at), again after the hashtag rule landed.

## Defects found and fixed
1. Stills r1 16:9: drum stick cut at the top of the hook; the bell cut at the right edge of the music-corner wide shots (pull-out cam2 now); the park camera cut Gizmo at the bottom; words on the bench screen in the three "say it" shots, on the lab magnifier and shelves (moved); the race lanes and the small wiggle under the caption (raised); the EARDRUM sign on the ear top (ear lower); the q7 close-up cut the fast wiggle (q7 shows the slow one only); signs over the big wiggle in q8 (wider); the drum stick under the NO sign on the board (stick hidden there).
2. Stills r1 9:16: race lanes and air bits cut at both sides (smaller); BOOM! and DING! on the drum and the bell; Gizmo cut at the left in the bench, music-corner and valley shots; RUMBLE! on Gizmo; SOFT! and LOW! on the caption; the wiggles cut in q7/q8.
3. Render 1 explainer: pace_check 11.0 s at 155-166 s (three race-board shots with near framings): new framings, render 2 longest 7.5 s.
4. Short renders: stacked 9:16 answer signs reached the subject (TOES on the kid's hair in Short 1, SMALL on the big wiggle in Short 3, NO on the satellite in Short 2); Gizmo's hand cut at the left in the Short 2 park shot; Short 3's q8 framing then failed pace (8.5 s). All fixed; Short 1 rendered twice, Short 2 three times, Short 3 three times.
5. Render 2 explainer: BUMP! on the left frame edge at the end of the push-in (review.py contact sheet): moved, render 3.

## Open / not checked
- The small blue iris-wipe dot in the last frames before an iris cut (and, in the Shorts, the yellow iris circle growing at the first cut), known in toon.py.
- Short 2: "TAP TAP!" sits on the bench's wall screen in 9:16 (readable, nothing hidden).
- 16:9 words on background props in the lab (magnifier, shelf jars) in "squeak", "quiz time" and "pass it on" (no face, nothing hidden).
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-07).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).

## Upload
Dec 1, about 3:00-3:35 AM ET.
- No Zoo upload commit in the 30 minutes before (the newest other commits: the zc_ep23 claim at 1:51 AM and the hashtag commits at 12:22-12:23 AM); Studio was already on Gizmo Explains (drawer "Gizmo Explains", URL channel id UCJaMYOrKCEA54kaOMyYNiKQ), read again on every dialog's Schedule step.
- window.__SHA = 7df15f6 (the explainer, the pushed "to_upload" commit), then e7b96a4 for the Shorts; window.__PLAN = upload_plan_gizmo_v3.json (helpers pasted into the page, zmeta reading __PLAN); upload_guard OK TO UPLOAD x4 (after the hashtag merge); zlive live = [] on the Videos list (rows_read 16) and the Shorts list (25-27); each armed file's size matched the local file (explainer 82546192 = render 3 AV1, Shorts 47916451 / 46956980 / 53585942 = the last renders).
- Made for kids, custom thumbnail set (data: or i9.ytimg image read in the dialog; each thumbnail's byte size matched brand/gizmo), title and description (hashtag line last) from the plan; each confirmation read ("will be set to public on ..."); the Shorts list afterwards shows the three rows "Scheduled" Dec 4/5/6. Each id committed and pushed right after its confirmation.
- Studio's checks: the explainer showed "We're still checking your content" (acknowledged with "Got it", as for gc_ep06/07); Short 1 read "Checks complete. No issues found."; Shorts 2 and 3 were still checking when scheduled. Results not read later.
- On Short 1's schedule step one "7:10 PM" was typed while the time box had moved (the checks banner closed); it landed in no field: the time box read 12:00 AM, the title and the description read back unchanged, and the time was typed again in the box.
- Upload count: 12 "scheduled" commit messages in the 24 hours before (commit messages only), 16 with these four; Studio showed no "Daily upload limit reached".
- Studio switched back to The Animated Zoo (drawer "The Animated Zoo", URL UC1YuY8nqnViTtm85qxE_M1w).
