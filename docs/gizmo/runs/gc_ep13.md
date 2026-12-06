# gc_ep13 "How Does a Bicycle Move? Gizmo Explains" (Gizmo daily run, Dec 5 9:52 PM to Dec 6 ~1:20 AM ET, session_014CFVfUir3JMEMr1VzbCr7T)

## Result in one line
A new 2D explainer on how a bicycle moves (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains:
explainer jQqFZ3CHsbE Dec 8 2:10 PM; Shorts 1DbAMOV4G8s Dec 9 7:10 PM, wAHSap3HbzQ Dec 10 12:10 PM, roe7onXHTUo Dec 11 8:10 AM.

`upload_guard.py --audit --channel gizmo` at the start: 48 live, 0 failures; at the end 52, 0 failures. `--next explainer --channel gizmo` printed nothing
unfinished, no Shorts missing, nothing waiting, and "How Does a Bicycle Move?" (angle "pedals, chain, wheels"), id gc_ep13; claimed in db797d9. The clone in
/home/claude was already there (full checkout, not sparse): updated, not cloned again. The container had been recycled: hyperframes@0.8.231 and setup.sh again.
This machine has 2 cores: explainer render about 37 min, each Short about 10 min, AV1 about 15 min.

## Files
- `cartoon/gc_ep13.mp4`: AV1 3840x2160, 352.8 s (own content about 323 s + Gizmo's intro 2 x about 15 s at 15.9 s and 340.3 s), 63 shots, 23 questions by the plan.
- `cartoon/gc_ep13_short1.mp4` "What Does a Bike Chain Do?" 86.5 s, `_short2` "How Do We Steer and Stop a Bike?" 93.0 s, `_short3` "Did the First Bike Have
  Pedals?" 88.8 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep13.jpg` (PEDAL POWER!: the bike with pedals and chain glowing on the bike path), `_short1` (PULL!: the chain close-up),
  `_short2` (SQUEEZE!: brake lever and pads glowing), `_short3` (1817!: the first two-wheeled machine with an empty ring where pedals would be); thumb.py word
  check passed, no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Bicycle #HowThingsWork #Bikes #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep13.py` (place `gtrack`, the bike path; props: a side-view bicycle whose wheels, crank and chain move and whose parts light up,
  the 1817 machine with no pedals, a tall-wheel bicycle with pedals on the front wheel, gears seen from the side with the chain moving gear to gear, a bike on
  a green hill, a helmet), `studio/cartoon/episodes/gc_ep13.py`. Places: glab, gbench, gpark, gtrack, gmusic, ghills, the board.

## Facts (read at the source on Dec 5 2026, quotes at the top of the episode file)
Kiddle "Bicycle facts for kids", Wisconsin DOT "Bike parts", Britannica "Bicycle design", HowStuffWorks "How Bicycles Work": loaded in full and read by the page
reader. britannica.com/technology/bicycle did not load: nothing taken from it. Not said: the inventor's name, Dunlop, "derailleur", which gear is easier,
balance, how to ride, traffic. Safe: copy-me actions are hand circles, steering with hands in the air, squeezing hands, stamping on the spot; no rider is shown
(the bikes move by themselves), so no rider without a helmet appears; the helmet line is said.

## What was looked at
- Plan check: pass (352.7 s, 669/669 words placed, 63/63 cuts on the half-beat, intro tunes 6/6 on a beat). First version: one 6.35 s stretch in "today",
  Short 1 84.3 s, Short 2 98.6 s; fixed (a ride in "today", part-1 lines longer, part 2's say-it shot taken out and two lines shorter). Shorts 86.5 / 93.0 / 88.8 s.
- `listen.py --episode gc_ep13` before the render: C major (fit 0.97), no click; CLASH lines only the bed's known E over F and B4 + C6; none in the intro scores.
- Stills: every shot in 16:9 (rounds 1-3), every Short shot in 9:16 (rounds 1-2), stills of the changed shots after each fix.
- Explainer render 1: 4K, pace longest 6.5 s (0 over 8), MARK yes, BOOKENDS yes, frames of every shot and question end (78) looked at. Its corner sheet showed
  HUB!, AIR!, RIM! under the mark: rendered again. Render 2: --check4k, pace 6.5 s, MARK yes, corner sheet clear, BOOKENDS yes, 78 frames looked at, listen.py
  (no click, no silence, -16.1 LUFS, true peak -1.4 dB; picture looked at; it measures, it does not hear).
- Shorts: --check4k 2160x3840, pace longest 5.8 / 4.8 / 6.8 s, MARK yes and corner sheets looked at, frames of every shot and question end looked at, listen.py
  on each (no click, no silence, about -16 LUFS).
- AV1: --check4k, MARK yes, BOOKENDS yes, two frames looked at. review.py PASS on the four files (main contact sheet looked at). upload_guard OK TO UPLOAD x4.
- Upload: 16 of 20 in the 24 h before by the commit log (after `git fetch --deepen=60`); Studio showed no limit message. Channel name and id read before arming
  and on every Schedule step; zlive gave live = [] for all four titles; each Studio confirmation read; ids committed one by one. Studio switched back to The
  Animated Zoo and its name read.

## Defects (also in docs/IMPROVE.md)
1. Stills r1: wheels drawn around their own hub turned on prop coordinates (svgOrigin), and moved off their frames; FIXED (0 0).
2. Stills r1: a fromto on x/y of a group with a translate replaced the translate (the hill bike rode off the hill); FIXED. The hill's outline drew black edges; FIXED.
3. Stills r1: wheel and handlebar close-ups cut at the top; 9:16 words on the gear and chain; helmet strap read as a jellyfish; Short bike cut at the right; FIXED.
4. Render 1: three words under the watermark (fx .2 fy .14): FIXED, rendered again.
5. OPEN: the pedal glow rings stay still while the crank turns; the 1817 machine touches the left edge mid-shot in Short 3's 9:16 push shot.
6. A click by a stale element reference opened a video's comments page in Studio (nothing changed there); the content list was opened again.

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); pronunciation ("handlebars", "eighteen seventeen").
- Motion of the turning wheels, chain and brake squeeze was looked at in stills and still frames only, not watched at speed.
- Studio showed "We're still checking your content" on the explainer and Short 3 (acknowledged with "Got it"); the explainer's row read "Pending" (processing)
  after scheduling, its confirmation said public Dec 8 2:10 PM; the check results were not read afterwards.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-12). No dub tracks (the 3-language rule waits for Noelson's yes).
