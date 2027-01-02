# gc_ep09 "Where Do Shadows Come From? Gizmo Explains": built and scheduled (Gizmo daily run, Dec 1 9:40 PM to Dec 2 about 1:30 AM ET, session_014CFVfYTK28L21m6s6BBdFA)

## Result in one line
A new 2D explainer on shadows (Gizmo's main intro at both ends) and its three Shorts were built, checked and SCHEDULED on Gizmo Explains:
gc_ep09 gEOw2EQD0m8 (Dec 4 2:10 PM), gc_ep09_short1 lgqE15Yjw98 (Dec 5 7:10 PM), gc_ep09_short2 aOzCsSWVuMY (Dec 6 12:10 PM), gc_ep09_short3 EvFRxZwiAWQ (Dec 7 8:10 AM).

`upload_guard.py --audit --channel gizmo` at the start: 32 live videos, 0 failures. `--next` printed nothing unfinished and no Shorts missing; this run took the next title (gc_ep09, "Where Do Shadows Come From?", angle "light blocked by a thing; long and short shadows"), claimed in commit 5e83462.
The repo clone in /home/claude was already there (a full clone, not sparse, from an earlier run): it was updated to origin/main, not cloned again. The container had been recycled: `npm i -g hyperframes@0.8.231` and `studio/zoo3d/setup.sh` again.

## Files
- `cartoon/gc_ep09.mp4`: AV1 3840x2160, 346.5 s (own content 316.6 s + Gizmo's intro 2 x about 15 s at 12.2 s and 330.9 s), 67 shots, 24 questions counted by the plan (answer signs and thinking time, copy-me shots included), the quiz among them; parts 83.4 / 83.4 / 88.4 s.
- `cartoon/gc_ep09_short1.mp4` "How Is a Shadow Made?" 87.3 s, `_short2` "Can Light Pass Through Glass?" 87.1 s, `_short3` "Why Is My Shadow So Long?" 92.8 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep09.jpg` (SO LONG!: Gizmo, the low Sun, his long shadow), `_short1` (BLOCKED!), `_short2` (CLEAR!), `_short3` (LOW SUN!); thumb.py word check passed, no mark; looked at full size, the main one also at 168x94.
- Hashtag line on all four: #GizmoExplains #Shadows #Light #ScienceForKids #KidsLearning (+ #Shorts); `hashtags.py --check` OK.
- New: `studio/cartoon/art_gc_ep09.py` (places `gyard`: a sunny yard with a fence and no Sun in the backdrop, so the Sun is a prop; `gshow`: Gizmo's shadow-show corner, a dim room with a big white screen; props: Gizmo's shadow lying on the ground (shortens and swings with scaleX), Gizmo's shadow standing on the screen with waving arms, a floor lamp with its beam, the flashlight-thing-wall picture in six versions (ball, star, toy bunny, wooden block, clear glass, pink see-through bottle) with straight rays and a '?' card, a block and a glass side by side with their shadows, a tree with the Sun low / high / low and three shadows, a spinning Earth, a hand-shadow bird), `studio/cartoon/episodes/gc_ep09.py`. Places: gyard, gshow, glab, gbench, gwindow, gpark, the board.

## Facts (read at the source on Dec 1 2026, quotes at the top of the episode file)
Science Learning Hub NZ "Light and shadows", image 4012, image 4007, "Investigating shadows using transparent, translucent and opaque materials", "Alternative conceptions about light and shadows"; UCAR Center for Science Education "Shadow Science"; The Schools' Observatory "Why Do Shadows Change Over Time?". All eight pages (incl. "Building Science Concepts: Shadows", not quoted) loaded and were read in full by the page reader.
Not said (no page read today says it): that a thing closer to the light makes a bigger shadow; shadows pointing north (only true for the northern half of the world); any number for the speed of light. The hand-shadow bird is an activity, not a fact.
Safety: no fire or candles; a flashlight only "with a grown-up"; "Never look right at the Sun. Look down at your shadow instead!" (UCAR's rule); the things to do are waving at the screen, a hand bird with a grown-up and a flashlight, stretching tall / curling small, finding your own shadow with a grown-up.

## What was looked at
- Plan check (`toon.py gc_ep09 --plan`): pass (346.5 s, own content 316.6 s, 691/691 words placed, 66/66 cuts on the half-beat, intro tunes 6/6 on a beat, longest gap 4.5 s); one line was not aligned at first ("... or a very faint one?") and was rewritten. Short plans: 87.3 / 87.1 / 92.8 s, no fails.
- `listen.py --episode gc_ep09` before the render: C major (fit 0.98), no click; CLASH lines only the bed's E over F every 10 s (known), none inside the intro scores. Picture looked at.
- Stills: every shot in 16:9 (round 1, round 2 for all after fixes, then the changed shots), every Short shot in 9:16 (round 1 and round 2 for all three), then 9:16 stills DURING the thinking time of every question shot (IMPROVE rule of Nov 30) and the changed shots again.
- Finished files: `--check4k` (explainer renders 1-2, every Short render, the AV1), `pace_check.py --max 8` (explainer 0 stretches, longest 7.0 s; Shorts longest 4.8 / 7.5 / 6.2 s), `watermark.py check --channel gizmo` MARK yes on all, corner sheets of the explainer (renders 1 and 2) and of every Short looked at (only backdrop and the edge of signs under the mark), `bookends.py check --channel gizmo` BOOKENDS yes (render 1, render 2, AV1),
  frames of every shot's middle and every question's end of explainer render 1 (91 frames), then the changed shot of render 2; each Short: a frame of every shot's middle and every question's end (Short 3 after both renders); `listen.py` on the explainer and the three Shorts (no click, no silence, about -16 LUFS, true peak -1.3 / -1.4 dB; picture looked at; it measures, it does not hear); review.py PASS on the four files in cartoon/ (main contact sheet looked at).

## Defects found and fixed (also in docs/IMPROVE.md)
1. Stills r1: ground shadows (Gizmo's, the tree's) laid flat too thin to see and under the caption: fatter shadows, a ground strip on the board, Gizmo higher in the yard.
2. Stills r1: lamp on a table above Gizmo (the beam missed him while his shadow showed); the hand bird read as a bat: floor lamp, bird redrawn.
3. Stills: the Sun cut by the frame (window, evening) and missing in the 9:16 yard: Sun props moved, each with a 9:16 place.
4. Words on the subject: SHORT! on the noon Sun, EVERY DAY! on the Earth's arrow and at the left edge, MOVE! on Gizmo, then (render 1 frames, 250 s) on the climbing Sun: moved; render 2 of the explainer, render 2 of Short 3 (MOVE! in 9:16 and the noon framing).
5. 9:16 thinking time: stacked signs and dots touching the high Sun and the Earth's arrow: board props lower in 9:16.
6. thumb.py: Gizmo missing from both yard thumbnails (actor tuple written as a STAGES tuple): fixed and looked at.
7. upload_guard.py: "Where Do Shadows Come From?" refused as the same topic as the live "Where Does Rain Come From?" (title words only): "same_topic_ok" on the lesson entry and `--same-topic-ok` at upload. same_topic() itself is unchanged (OPEN).

## Open / not checked
- Short 3 "away" and "part 3 recap": the caption sits over the lower edge of the ground strip in 9:16 (shadow visible).
- 16:9 words on background props: TALL! on the lab pots, BLOCKED! / CLEAR! / LONG! on the bench's wall screen (nothing hidden).
- The 9:16 lamp shot shows only the lit screen (the lamp is out of frame).
- The small blue iris-wipe dot before iris cuts (known in toon.py).
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-08).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).

## Upload
Dec 2, about 1:10-1:30 AM ET.
- No other commit in the 2 hours before (the newest: this run's own); Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer "Gizmo Explains" and URL channel id UCJaMYOrKCEA54kaOMyYNiKQ read before arming each file and again on each dialog's Schedule step.
- window.__SHA = a9609ea (the "to_upload" commit) for the explainer, b9bdf12 for the Shorts; window.__PLAN = upload_plan_gizmo_v3.json (helpers pasted, zmeta reading __PLAN); upload_guard OK TO UPLOAD x4 (the explainer with --same-topic-ok, see defect 7); zlive live = [] on the Videos list (rows_read 17) and the Shorts list (28-30); each armed file's size matched the local file (81852439 = AV1 of render 2; Shorts 42122687 / 36042626 / 51742920, Short 3 = its render 2).
- Made for kids, custom thumbnail (data: or i9.ytimg image in the dialog; byte sizes matched brand/gizmo), title and description (hashtag line last) from the plan; dates picked in the calendar, times typed + Return; each confirmation read ("will be set to public on December 4, 2026 at 2:10 PM" etc.); the Shorts list afterwards shows the three new rows "Scheduled" Dec 5/6/7. Each id committed and pushed right after its confirmation.
- Studio's checks: the explainer showed "We're still checking your content" (acknowledged with "Got it", as for gc_ep06-08); Short 2 read "Checks complete. No issues found."; Shorts 1 and 3 were still checking when scheduled. Results not read later.
- Upload count: upload_guard counted 10 in the 24 hours before (commit log), 14 with these four; Studio showed no "Daily upload limit reached".
- Studio switched back to The Animated Zoo (drawer "The Animated Zoo", URL UC1YuY8nqnViTtm85qxE_M1w).
