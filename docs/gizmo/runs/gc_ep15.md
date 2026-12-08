# gc_ep15 "Why Do Leaves Change Color? Gizmo Explains" (Gizmo daily run, Dec 7 9:45 PM to Dec 8 ~1:05 AM ET, session_014CFVfuCvUf5LxhnFKGuXY)

## Result in one line
A new 2D explainer on why leaves change colour (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer fOcgNIgl3-4 Dec 10 2:10 PM; Shorts x_-zqwySfSA Dec 11 7:10 PM, h3JvWrlGzjo Dec 12 12:10 PM, Ogz-R69onYI Dec 13 8:10 AM.

`upload_guard.py --audit --channel gizmo` at the start: 56 live, 0 failures; at the end 60, 0 failures. `--next explainer --channel gizmo` printed nothing unfinished,
no Shorts missing, nothing waiting, and "Why Do Leaves Change Color?" (angle "green from chlorophyll; in fall the green fades and yellow and orange show"), id gc_ep15;
claimed in d31d047. `--next` now prints gc_ep16 "How Do Plants Drink Water?". The clone in /home/claude was already there (a full checkout, not the light
sparse clone the task asks for; 38 GB free): updated, not cloned again. Explainer render about 35 min (twice), each Short about 10 min, AV1 about 25 min.

## Files
- `cartoon/gc_ep15.mp4`: AV1 3840x2160, 360.9 s (own content about 331 s + Gizmo's intro 2 x about 15 s at 15.9 s and 345 s), 61 shots, 20 questions by the plan.
- `cartoon/gc_ep15_short1.mp4` "Why Are Leaves Green?" 87.8 s, `_short2` "Why Do Leaves Turn Yellow?" 87.6 s, `_short3` "Why Do Some Leaves Turn Red?" 93.9 s:
  2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep15.jpg` (FALL!: the red-orange-yellow tree in the autumn park), `_short1` (YUM!: the green leaf with sugar sparkles),
  `_short2` (PEEKABOO!: the yellow leaf), `_short3` (BRAND NEW!: the red leaf); thumb.py word check passed, no mark; looked at full size and the main one at 168x94.
  First main thumbnail had the crown cut at the top and the word on the crown, the Shorts' leaves small: reframed, looked at again.
- Hashtags on all four: #GizmoExplains #Leaves #Fall #Trees #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep15.py` (new place gfall: gc_ep03's park in autumn with yellow, orange and red trees and fallen leaves; props: a leaf in three layers
  (yellow-orange always, red fading in, green fading out, sugar sparkles), the Sun shining on a leaf, a big tree whose green crown fades and whose leaves fall, a day
  bar that shortens between Sun and Moon, a carrot beside an orange leaf, a pine beside a bare maple, three leaves in a row, drifting leaves),
  `studio/cartoon/episodes/gc_ep15.py`. Places: glab, gbench, gpark, gfall, gmeadow, gyard, the board.
- Engine: `studio/sing/sing.py` `fix_pron()` sends "chlorophyll" as "Klorofil" (phonemize check: klˈɔːɹəfˌɪl instead of klˌɔːɹoʊfˈɪl); old episodes never say the word.

## Facts (read at the source on Dec 7 2026, quotes at the top of the episode file)
National Park Service "Why Do Leaves Change in the Fall?", NOAA NESDIS "Why Do Leaves Change Color?", Smithsonian Science Education Center "Why Do Leaves Change Color
in the Fall?", KidsGardening "Why Leaves Change Colors", Britannica "Why do leaves change colour in the fall?": loaded by the page reader (NOAA's, Smithsonian's and
Britannica's text came from the reader's stored copies; NOAA's pigment list did not render and nothing was taken from it). ASU Ask A Biologist did not load as text:
nothing taken from it. Not said: carotenoid, anthocyanin, xanthophyll, photosynthesis as words; that every leaf turns red; how a leaf comes off; colours of
particular trees except red maples. Safe: copy-me actions are hands up like leaves, curling up small and popping up, swaying gently, looking at leaves outside
"with a grown-up"; nothing to climb, pick or eat.

## What was looked at
- Plan check: pass (final 360.8 s, 666/666 words placed, 61/61 cuts on the half-beat, intro tunes 6/6 on a beat). First version: parts 70.6 / 76.9 / 94.7 s, 3
  stretches over 6 s on board shots, "them." not placed. Fixed: a question on where chlorophyll is (part 1), "less sunlight is a signal" (part 2), the cool-fall
  red maple line taken out (part 3), pulses on the board items, reworded line. Parts 84.1 / 83.4 / 89.7 s; Shorts 87.8 / 87.6 / 93.9 s.
- `listen.py --episode gc_ep15` before the render: C major (fit 0.97), no click; CLASH lines only the bed's known E over F (and E4 + F4 once at 307 s); none in the intro scores.
- Stills: every shot in 16:9 (round 1, changed shots in rounds 2-6), every Short shot in 9:16 (round 1, changed shots in round 2), mid-question stills of the quiz
  signs, stills across both intro cuts.
- Explainer render 1 (not used): --check4k, pace longest 7.1 s, MARK yes, BOOKENDS yes, corner sheet and 79 frames looked at: found defects 3 and 4 below.
- Explainer render 2: --check4k, pace longest 7.1 s (0 over 8), MARK yes and corner sheet looked at (nothing under the mark), BOOKENDS yes, 79 frames (every shot end and
  every question's middle) looked at, listen.py on the file (no click, no silence flagged, -16.1 LUFS, true peak -1.4 dB; picture looked at: one dip at 345 s, defect 5;
  it measures, it does not hear).
- Shorts: --check4k 2160x3840, pace longest 6.2 / 5.0 / 6.2 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at,
  listen.py on each (no click, no silence, about -16 LUFS; pictures looked at).
- AV1: --check4k, MARK yes, BOOKENDS yes, two frames looked at. review.py PASS on the four files (contact sheets looked at). upload_guard OK TO UPLOAD x4.
- Upload (Dec 8 ~12:40-1:00 AM ET): no Zoo upload commit in the 30 min before (last at Dec 7 7:07 AM); the 24 h commit log showed 11 scheduled across both channels;
  Studio showed no limit message. Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo Explains; drawer name "Gizmo Explains" and URL
  id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup checks it) and in zread before every Schedule; window.__SHA = a713f04 (the to_upload commit), __PLAN =
  upload_plan_gizmo_v3.json (helpers pasted: zmeta reads __PLAN, zup refuses any channel but Gizmo Explains); zlive live = [] for all four titles (Shorts list rows_read 30,
  Videos list 23); each armed file's size matched the local file; made for kids, custom thumbnail (data: image in the dialog, bytes matched brand/gizmo); each
  confirmation read; the lists then showed the four rows "Scheduled" Dec 10/11/12/13. Ids committed one by one. Studio switched back to The Animated Zoo and its name
  and id (UC1YuY8nqnViTtm85qxE_M1w) read.

## Defects (also in docs/IMPROVE.md)
1. Stills r1: red patches on the tree looked like apples; pine and maple cut at the top of the board; 9:16 words on the trunk, crown under the title band; 16:9 crown at the
   top edge. FIXED, stills again.
2. Main thumbnail r1: crown cut, word on the crown; Shorts' leaves small. FIXED.
3. Render 1 frames: the long left signs CHLOROPHYLL and SHORT DAYS ran into the thinking dots. FIXED in render 2 (GREEN / PURPLE; MUSIC / SHORTER).
4. Render 1 frames: the iris into the first intro left a blue disc on Gizmo's screen in the hook's last frame. FIXED in render 2 (both intros and the shot after the first
   one enter on a cut). OPEN, known (gc_ep14 defect 4): the small blue ring before the other iris cuts, and one contact-sheet tile of each Short catches the iris disc mid-wipe.
5. OPEN: about 0.3 s of digital silence right before the closing intro (345.0 s), not flagged by listen.py.
6. Studio: on the explainer the "blank click" at (420, 320) of the recipe landed on "Save or publish" and collapsed the Schedule section; it was opened again and
   zread showed Dec 10 / 2:10 PM / Schedule before the click. On the Shorts the blank click was left out (Return after the time was enough).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "chlorophyll" sounds with the new respelling.
- Motion (the green fading, the leaves falling and drifting, the day bar shrinking) was looked at in still frames only, not watched at speed.
- Studio showed "We're still checking your content" on each upload (acknowledged with "Got it"); the check results were not read afterwards.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-14). No dub tracks (the 3-language rule waits for Noelson's yes).
