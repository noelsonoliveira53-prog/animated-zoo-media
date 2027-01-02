# gc_ep22 "How Do Fish Breathe Underwater? Gizmo Explains" (Gizmo daily run, Dec 14 9:49 PM to Dec 15 about 12:35 AM ET, session_014CFVfXUjKPE9tkEw62S4Sj)

## Result in one line
A new 2D explainer on how fish breathe (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer heTI0vNF7oQ Dec 17 2:10 PM; Shorts R2MzgYdKd3s Dec 18 7:10 PM, l-varyKs3AQ Dec 19 12:10 PM, 40hUbSsxC80 Dec 20 8:10 AM
(review.py PASS x4, upload_guard OK TO UPLOAD x4).

`upload_guard.py --audit --channel gizmo` at the start: 84 live, 0 failures. `--next explainer --channel gizmo`: nothing unfinished, no Shorts missing,
nothing waiting; "How Do Fish Breathe Underwater?" (angle "gills take oxygen from the water"), id gc_ep22, explainer Dec 17 2:10 PM, Shorts Dec 18 7:10 PM,
Dec 19 12:10 PM, Dec 20 8:10 AM; claimed in c69094c.
The folder in /home/claude was a full clone (18 GB): removed and cloned light as the run prompt says (2.9 GB). setup.sh and hyperframes installed first.
2 CPU cores: explainer render about 32 min (twice), each Short about 11 min, AV1 about 21 min.

FORMAT NOTE: at 10:00 PM (during this build) another session, on Noelson's 9:55 PM message "Do the same for gizmo explains channel", moved Gizmo to the
FLOW format (one story, one random quiz at the end) from gc_ep23 on and wrote that gc_ep22 "was already in production under the old rules"
(commit 67c48ea, docs/IMPROVE.md). gc_ep22 is therefore built in the old format (answer signs inside the parts, copy-me lines, "Say it with me");
toon.py's flow_gate starts at gc_ep23. The next Gizmo build is the first FLOW explainer.

## Files
- `cartoon/gc_ep22.mp4`: AV1 3840x2160, 357.1 s (own content about 327 s + Gizmo's intro 2 x 15 s at 15.6 s and 343.4 s), 63 cuts, 19 questions in the
  plan count (8 in the parts with answer signs + 3 quiz, the rest copy-me / say-it shots).
- `cartoon/gc_ep22_short1.mp4` "How Does Water Go Through a Fish?" 88.3 s, `_short2` "Why Are Fish Gills Red?" 93.7 s, `_short3` "Do Sharks and Dolphins
  Have Gills?" 93.8 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep22.jpg` (GILLS!: the big fish with the ring on its gills), `_short1` (GULP!: the fish with the water arrows), `_short2`
  (FEATHERS?: the gill close-up), `_short3` (BLOWHOLE!: the dolphin breathing out); thumb.py word check passed, no mark; looked at full size and the main
  one at 168x94.
- Hashtags on all four: #GizmoExplains #Fish #Gills #OceanAnimals #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep22.py` (new place gpond: the park pond seen from its bank, cut away under the surface with fish and weeds; props: big fish in a
  water panel with a mouth that opens, a gill flap that opens and in / over / out arrows; fish tank with oxygen dots; lungs card beside a gills card; gill
  close-up with oxygen dots going into the red filaments and carbon dioxide dots going out; shark with five slits and counting dots, or a nurse shark
  resting on the sand; dolphin rising with a blowhole puff; tarpon gulping air at the surface), `studio/cartoon/episodes/gc_ep22.py`.
  Places: glab, gbench, gpark, gpond (new), gmeadow, the board.

## Facts (read at the source on Dec 14 2026 by the page reader; quotes at the top of the episode file)
AMNH "Life in Water: Vertebrates - Breathing", National Park Service "Blue in the Face: Breathing Underwater", Iowa DNR "How do fish breathe?", Ocean
Conservancy "How Do Gills Work?", The Conversation "Curious kids: how do gills work?", UCSD Earthguide "Close-up on Gills", Sharks4Kids "Gills &
Respiration", NOAA Ocean Service "Are dolphins fish?", Wonderopolis "How do fish breathe underwater?". Nine of ten loaded; the Texas Parks and Wildlife
page was not read (its address in the search result was cut), so nothing is said from it. Not said: how many gills a fish has (no page gives a count),
lungfish or betta fish, where the water's oxygen comes from besides the air, anything about a fish out of water. "Red, because they are full of blood"
joins NPS ("full of blood") and UCSD ("red fringe"). Safe: copy-me actions are a pretend fish mouth, hands by the cheeks as gill flaps, a big breath of
air in and out; nobody goes into water or holds their breath under water, nobody touches a fish.
Titles and descriptions carry no "blood" (review.py's banned words, as gc_ep04 and gc_ep17 did); the spoken lines do say it (the gills' red colour).

## What was looked at
- Plan check: pass (357.1 s, 717/717 words placed, 63/63 cuts on the half-beat, intro tunes 6/6 on a beat). r1 parts 81.9 / 92.2 / 90.3 s; lines
  rewritten; r3 parts 83.8 / 89.7 / 89.1 s. Shorts 88.3 / 93.7 / 93.8 s.
- `listen.py --episode gc_ep22` before the render: C major (fit 0.98), no click, no silence; CLASH lines the bed's known E4 + F2 (57, 97, 137, 187, 267,
  287 s) and one B4 + C6 for 0.22 s at 84.65 s (the answer chime of question 2 over the bed), none inside the intro tune shots. Picture looked at.
- Stills: every shot in 16:9 (r1-r2, changed shots r3), every Short shot in 9:16 (r1-r2). Defects 1-3.
- Explainer render 1: frames of every shot end and every question's middle (87 frames): defect 4. Render 2: --check4k, pace longest 7.1 s (0 over 8), MARK
  yes and corner sheet looked at (nothing under the mark; the empty frame at 3:30 is the iris), BOOKENDS yes, frames of the fixed count (219-224 s) looked
  at, listen.py on the file (no click, no silence, -16.1 LUFS, true peak -1.3 dB; picture looked at; it measures, it does not hear). AV1 file: 4K check,
  BOOKENDS yes, MARK yes, three frames looked at.
- Shorts: --check4k 2160x3840, pace longest 5.5 / 7.0 / 6.2 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at
  (21 / 22 / 21), listen.py on each (no click, no silence, -16.1 / -16.0 / -16.0 LUFS; Shorts 1 and 2 pictures looked at, Short 3's not opened).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): board props too big again (lungs/gills card, tank, big fish, gill close-up cut at the edges); words at fy .86-.9 on the caption
   (INTO THE BLOOD!, TINY FOLDS!, ALL OF THEM?, A MAMMAL!, BLOWHOLE!, the quiz YES); the tarpon's mouth under the surface (it must gulp at the top); the
   shark's counting dots crowded over its fin with their lines always showing. FIXED r2.
2. Stills r1 (9:16): Gizmo cut at the left edge and the word on his head in the pond shots (a hand-written 9:16 camera); captions on the bottom of the board
   props. FIXED r2 (the pond shots use GP("gpond"), board props higher in 9:16).
3. Thumbnail r1 and stills: the "water over the gills" arrow crossed the fish's eye. FIXED in the art (render 1 was stopped 3 minutes in); Short 1 and
   Short 3 thumbnails cut at the sides, Short 2's close-up then its fish at the edge. FIXED.
4. Explainer render 1 frames: the fifth counting dot alone before the count (221 s): the cue "w:five!" took "five" in "five gill slits". FIXED
   ("w:five!:2"), rendered again. Same mistake as gc_ep21: punctuation does not tell two words apart (CLAUDE.md rule); count repeated words first.
5. review.py r1: "blood" (banned word) in the explainer's and Short 2's descriptions. FIXED (descriptions rewritten; Short 2's thumbnail word BLOOD!
   became FEATHERS?).
6. Left: in 9:16 a two-line caption touches the small fish of the gill close-up (Short 2, 14 s); OPEN, CLOSE! / IN AND OUT! / FISH HAVE GILLS! sit over the
   lab monitor in the 9:16 bench shots (as in earlier builds); the answer chime at 84.65 s reads as a short B4 + C6 clash in listen.py.
7. OPEN (known, every build): the short level dip where the first intro joins (about 15.6 s).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "carbon dioxide", "tarpon", "operculum"-free lines and
  "blowhole" sound (not phonemize-checked).
- Motion (mouth gulping, gill flap opening, dots moving into the gills, the dolphin rising, the shark swimming) was looked at in still frames only.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-21). No dub tracks (the 3-language rule waits for Noelson's yes).

## Upload
Dec 15 about 12:45-1:05 AM ET: no other commit in the 40 minutes before (the newest was this build's 12:38 AM commit); upload_guard printed OK TO UPLOAD for
each; Studio showed no limit message and no sign-in page. Studio was on The Animated Zoo and was switched with avatar menu > Switch account > Gizmo
Explains; drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule;
window.__SHA = 9253526f, __PLAN = upload_plan_gizmo_v3.json (studio-upload2.js helpers pasted with zmeta reading __PLAN and zup checking Gizmo's name and
id); zlive live = [] for all four titles (Videos list 30 rows with gc_ep21 as control, Shorts list 30 rows with gc_ep21's Short 1 as control); each armed
file's size matched the local file; made for kids, custom thumbnail (data: image in the dialog); date by clicking the day in the open calendar, time by
ztime + typing + Return, then the blank click at (500, 175) (nothing folded). The "still checking your content" notice acknowledged with Got it. Ids
committed one by one (061fc3f, f8cde65, d91e3c8, f602ec7). The Shorts list then showed the three rows Scheduled Dec 18/19/20. Studio switched back to
The Animated Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
