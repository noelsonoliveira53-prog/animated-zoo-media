# gc_ep06 "How Do Bees Make Honey? Gizmo Explains": built and scheduled (Gizmo daily run, Nov 28 9:40 PM to Nov 29 ~1:45 AM ET, session_014CFVfVQAgNcv615ecFaKQm)

## Result in one line
A new 2D explainer on bees and honey (Gizmo's main intro at both ends) and its three Shorts were built, checked and SCHEDULED on Gizmo Explains:
gc_ep06 KualiCpp3zk (Dec 1 2:10 PM), gc_ep06_short1 ZgfOC4grlDA (Dec 2 7:10 PM), gc_ep06_short2 FOOQlVZcKeI (Dec 3 12:10 PM), gc_ep06_short3 JhDM-Lkh_v8 (Dec 4 8:10 AM).
`upload_guard.py --audit --channel gizmo` at the start: 20 live videos, 0 failures. `--next` printed nothing unfinished and no Shorts missing, so this run took the next title.

## Files
- `cartoon/gc_ep06.mp4`: AV1 3840x2160, 350.3 s (own content ~320 s + Gizmo's intro 2 x ~15 s at 13.4 s and 324.7 s), 70 shots, 22 questions with answer signs or actions; parts 85.3 / 85.3 / 85.0 s.
- `cartoon/gc_ep06_short1.mp4` "Where Does a Honey Bee Go First?" 89.5 s, `_short2` "What Is Inside a Beehive?" 89.4 s, `_short3` "How Does Nectar Turn Into Honey?" 89.6 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep06.jpg` (SO SWEET), `_short1` (SIP SIP!), `_short2` (SIX SIDES), `_short3` (FAN FAN!); thumb.py word check passed, no mark; looked at full size and at 168x94.
- New: `studio/cartoon/art_gc_ep06.py` (place `ghive`: inside a hive, a wall of honeycomb; props: honey bee with fluttering wings / see-through honey stomach / pollen baskets, big flower with a nectar drop, honeycomb whose cells fill with nectar, honey and wax caps, one big cell with six corner dots, beehive box with snow, honey jar, nectar and honey drops, a row of flowers), `studio/cartoon/episodes/gc_ep06.py`. Places: glab, gbench, gmeadow, ggarden, gpark (from art_gc_ep03), ghive, the board.

## Facts (read at the source on Nov 28 2026, quotes at the top of the episode file)
Natural History Museum London "What is honey?"; NC State University News "How Do Bees Make Honey?"; Britannica "How Is Honey Made?"; University of Colorado Museum of Natural History Honey Bee FAQ (PDF).
Not read (redirected): NASA Climate Kids bees page. Taken out (not on the pages read): the waggle dance, the bee's tongue, how much honey one bee makes, keeping warm in a cluster.
Safety: nobody touches a bee; the park line says "watch from far away, and let her work"; no sting, nothing scary. "blood" and the other banned words are not in titles or descriptions.

## What was looked at
- Plan check: pass (350.2 s, 699/699 words placed, 69/69 cuts on the half-beat, intro songs 6/6 on a beat, no stretch over 6 s), run again right before "to_upload".
- `listen.py --episode gc_ep06` before the render: C major (fit 0.98), no click; CLASH lines only the bed's E over F (known) and one B4 + C6 0.26 s at 244.5 s (the answer ding over the bed's B, known since za_ep09), none inside the intro score. Picture looked at.
- Stills: every shot in 16:9 (round 1, round 2 after fixes, round 3 for three shots, round 4 for the two re-framed shots) and every Short shot in 9:16 (rounds 1 and 2, then the changed ones).
- Finished files: `--check4k` (4 renders + AV1), `pace_check.py --max 8` (render 2 of the explainer 0 stretches, longest 8.0 s; Shorts longest 5.7 / 7.8 / 5.0 s), `watermark.py check --channel gizmo` MARK yes on all, corner sheets of all four looked at (sky, grid, comb, pots; no face or sign under the mark), `bookends.py check --channel gizmo` BOOKENDS yes (render and AV1),
  frames of every shot's middle and every answer reveal (explainer: 83 frames of render 1, and the two re-framed shots in render 2; each Short its own sheet), `listen.py` on all four renders (no click, no silence, -16 LUFS, true peak -1.4 / -1.4 / -1.4 / -1.0 dB; pictures looked at; it measures, it does not hear),
  review.py PASS on all four files in cartoon/ with their contact sheets looked at, upload_guard OK TO UPLOAD x4, zlive live = [] on Gizmo's Videos list (rows_read 14) and Shorts list (19-21) before each upload.
- Studio: drawer read "Gizmo Explains" and URL channel id UCJaMYOrKCEA54kaOMyYNiKQ before arming each file and on the Schedule step; made for kids, custom thumbnail (looked at in the dialog), title and description from the plan at the pushed commit (daeac15 / 2a0080d); each confirmation read ("will be set to public on ..."); the Videos and Shorts lists afterwards show the four rows "Scheduled" on Dec 1-4. Studio switched back to The Animated Zoo (drawer read "The Animated Zoo", URL UC1YuY8nqnViTtm85qxE_M1w).

## Defects found and fixed
1. Stills r1 9:16: words at pfy .38 beside the bee (?, WHAT?, SIP SIP!, WAX!, YUM!) sat on it; moved to .6-.62. The honeycomb was cut at both 9:16 edges (scale .85 now). The beehive cut at the right edge in 9:16 (camera x 1200).
2. Stills r1 16:9: FOR HOURS! and FAN! on the caption (moved to the middle); HONEY! cut at the top (middle); quiz 3's signs over a fanning bee (bees taken out of that question); the bee hid the nectar drop (bee moved left); two board shots ended empty after the bee flew off (bee stays in view); nectar in the comb hardly visible (stronger yellow).
3. Render 1 of the explainer: pace_check 11.5 s without change (honey stomach board + question 2 on the same framing): push-in and an own framing, TWO STOMACHS! moved off the top edge. Explainer rendered a second time (longest 8.0 s); Short 1 was rendered only after the fix.
4. Main thumbnail: the bee's wings cut at the top and SWEET at the left edge; Short 1 thumbnail: bee over the nectar. Reframed.

## Open / not checked
- The honey stomach shows about 1.5 s early (the cue "w:honey" fired on "Honey bees"; it should be "w:honey:2"): explainer 64-66 s and Short 1. Picture still matches the line; not re-rendered.
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-05).
- Studio's copyright / ad-suitability checks were still running when the explainer and Short 3 were scheduled ("We're still checking your content", acknowledged with "Got it"); Short 2 read "Checks complete. No issues found."; the other results were not read.
- The upload count over 24 hours: upload_guard warned the clone has no commit older than 24 hours (main restarted Nov 27), so its count is from commit messages only; Studio showed no "Daily upload limit reached".
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).
