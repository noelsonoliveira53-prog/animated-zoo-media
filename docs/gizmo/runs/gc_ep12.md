# gc_ep12 "How Do Our Teeth Help Us? Gizmo Explains" (Gizmo daily run, Dec 4 9:50 PM to Dec 5 ET, session_014CFVfWs3E5FpSYmEtu5Pqq)

## Result in one line
A new 2D explainer on teeth (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains
(explainer EECWnM2NDJQ Dec 7 2:10 PM; Shorts UaP--QgV1ms Dec 8 7:10 PM, VHCUhUr8fWQ Dec 9 12:10 PM, qfNff-MoZhQ Dec 10 8:10 AM). The three
gc_ep11 Shorts that waited as "to_upload" were scheduled too (TDYgIGC2eGo Dec 7 7:10 PM, pabsLPwxnIA Dec 8 12:10 PM, -EvpjDx2SCA Dec 9 8:10 AM).

`upload_guard.py --audit --channel gizmo` at the start: 41 live videos, 0 failures; at the end 48, 0 failures. `--next explainer --channel gizmo`
printed nothing unfinished, no Shorts missing, and the title "How Do Our Teeth Help Us?" (angle "biting and chewing; baby teeth and grown-up
teeth"), id gc_ep12; claimed in commit b5791f2. The clone in /home/claude was already there (full checkout, not sparse, from an earlier run):
updated to origin/main, not cloned again. The container had been recycled: `npm i -g hyperframes@0.8.231` and `studio/zoo3d/setup.sh` again.
While the render wrote inside the main checkout, the plan commits for the gc_ep11 uploads were made from a second light clone (/tmp/claude-0/up),
so nothing pulled or rebased in the main checkout during the render.

## Files
- `cartoon/gc_ep12.mp4`: AV1 3840x2160, 353.4 s (own content about 323 s + Gizmo's intro 2 x about 15 s at 15.9 s and 337.5 s), 66 shots,
  23 questions counted by the plan (answer signs and thinking time, copy-me shots included), the quiz among them.
- `cartoon/gc_ep12_short1.mp4` "Which Teeth Bite and Which Chew?" 92.0 s, `_short2` "How Do Teeth Help Us Talk?" 89.3 s, `_short3` "Why Do
  Baby Teeth Fall Out?" 87.1 s: 2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep12.jpg` (CRUNCH!: a red apple with a bite out of it in the kitchen), `_short1` (SCISSORS!: the three
  kinds of teeth, the incisor outlined), `_short2` (HARDEST!: the tooth cut open, its enamel glowing), `_short3` (WOBBLY!: the baby tooth on
  the gum with the grown-up tooth under it); thumb.py word check passed, no mark; looked at full size, the main one also at 168x94.
- Hashtag line on all four: #GizmoExplains #Teeth #BabyTeeth #HumanBody #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep12.py` (place `gsink`: Gizmo's bathroom with a mirror, a sink and a cup of toothbrushes; props: a big open
  mouth seen from the front whose front, pointy and back teeth light up, with a tongue tip and air puffs; the three kinds of teeth side by side;
  an apple with a bite; a slice of bread that tears; a big piece of food and the chewed pieces; one tooth cut open with its enamel; the rows of
  teeth seen from above, 20 or 32; a wobbly baby tooth with the grown-up tooth in the gum; a toothbrush with foam; a two-minute timer; a child
  with a toothy smile and a gap), `studio/cartoon/episodes/gc_ep12.py`. Places: glab, gbench, gkitchen, gmusic, gsink, the board (6 + board).

## Facts (read at the source on Dec 4 2026, quotes at the top of the episode file)
KidsHealth from Nemours "Mouth and Teeth", ADA MouthHealthy "Eruption Charts", Better Health Channel "Teeth development in children", Colgate
"Why do kids lose their teeth". All four loaded in full and were read by the page reader.
Not said: cavities, sugar, toothpaste, fluoride, dentists; that the grown-up tooth pushes the baby tooth out (no page read today says it; the
drawing only shows it in the gum); premolars by name; wisdom teeth; wiggling or pulling a loose tooth.
Safe: copy-me actions are smiling, pretending to chew, touching the top teeth with the tongue and saying "three", counting teeth with the tongue,
pretending to brush.

## What was looked at
- Plan check (`toon.py gc_ep12 --plan`): pass (353.3 s, 661/661 words placed, 66/66 cuts on the half-beat, intro tunes 6/6 on a beat). First
  version: Short 2 was 78.4 s and Short 3 84.7 s; a shape question (SHAPE / COLOR) was added to part 2 and three part-3 lines lengthened.
  Short plans 92.0 / 89.3 / 87.1 s, no fails.
- `listen.py --episode gc_ep12` before the render: C major (fit 0.96), no click; CLASH lines are the bed's E over F (known) and one 0.26 s
  B4 + C6 in the bed at 304.5 s; none inside the intro scores. Picture looked at.
- Stills: every shot in 16:9 (rounds 1-4), every Short shot in 9:16 (rounds 1-3), 9:16 stills during the thinking time of every question of the
  three Shorts (both signs and the dots up), stills of the changed shots after each fix.
- Explainer render 1 (about 30 min): `--check4k` 3840x2160, `pace_check.py --max 8` longest stretch 7.1 s (0 over 8 s), `watermark.py check
  --channel gizmo` MARK yes and its corner sheet looked at (only backdrop pots, sun, maracas and cupboards under the mark; the iris wipe covers it
  at about 335 s), `bookends.py check --channel gizmo` BOOKENDS yes, frames of every shot's middle and every question's and hook's end (88 frames)
  looked at, `listen.py` on the file: no click, no silence, -16.1 LUFS, true peak -1.4 dB (picture looked at; it measures, it does not hear).
- Shorts (one render each): `--check4k` 2160x3840, pace longest 5.8 / 6.0 / 5.8 s, MARK yes and corner sheets looked at (`--channel gizmo`),
  frames of every shot's middle and every question's end looked at, `listen.py` on each (no click, no silence, about -16 LUFS).
- AV1 encode (`cartoon/gc_ep12.mp4`, 83.5 MB, 353.4 s): `--check4k`, MARK yes, BOOKENDS yes, two frames looked at.
  review.py PASS on the four files in cartoon/ (main contact sheet looked at). `upload_guard.py <file> --channel gizmo`: OK TO UPLOAD x4.

## Defects found and fixed (also in docs/IMPROVE.md)
1. Stills r1: highlighted teeth read as YELLOW teeth (the glow stroke was the yellow GLOW colour): glow changed to the cyan accent.
2. Stills r1: the three-teeth board was three plain blocks with an olive glow (yellow at .55 over the blue board); redrawn with navy outlines, a
   cutting edge on the incisor, a long point on the canine, three bumps on the molar, and a cyan ring as the glow.
3. Stills r1: the rows of teeth seen from above drew their gums as filled half-discs (a "pie"), the upper and lower rows met in one ring, and
   the 16:9 rows were cut by the caption after the gum band was added; fixed (a gum band along each row, rows 180 apart, board scale .6).
4. Stills r1: the grown-up tooth was drawn BEHIND the gum (invisible) in the wobbly-tooth picture; drawn over the gum as a cutaway.
5. Stills r1: the tongue tip in "say three" stopped short of the top teeth; lengthened to touch them.
6. Stills r1: the toothbrush floated on the mirror in the bathroom; laid on the sink rim.
7. 9:16 stills: SHAPE!, HARDEST!, ENAMEL!, CARE!, TWICE! on Gizmo's body or base (word places at pfy .62); the tooth prop on Gizmo's arm in
   "enamel answer"; the count number and the 20! word on the rows of teeth; Gizmo cut at the left of the bathroom view (SINKP x 760); the dots
   of the thinking time touching Gizmo's antenna in question 5 and the rows in questions 8 and 9. All fixed (words at pfy .36 or beside Gizmo,
   tooth beside his head, rows lower and smaller in 9:16, SINKP x 700, question-5 view moved up 160).
8. Thumbnail r1: Short 1's incisor cut at the left edge (trio .7 in a 9:16 view 731 wide); trio .6.
9. `pace_check.py` lives in studio/cartoon/ and takes the file before `--max 8`; `watermark.py corner` needs an output path
   (`corner <file> <out.jpg> --channel gizmo`). Not defects of the video; noted so the next run does not lose time.

## Open / not checked
- In the 16:9 "care" shot the toothbrush lies outside the frame while Gizmo says "with a toothbrush" (it is in the 9:16 view and in the next
  shots); left as rendered.
- gc_ep11 Short 1 was scheduled from a DRAFT an earlier run had left in Studio (TDYgIGC2eGo, same title, 1:33, description equal to the plan's,
  custom thumbnail and made for kids already set). Its file was not compared byte for byte with cartoon/gc_ep11_short1.mp4 (Studio does not show
  the uploaded file's size); not uploaded a second time.
- Studio showed "We're still checking your content" on gc_ep11 Shorts 2-3 and all four gc_ep12 files (acknowledged with "Got it", as on earlier
  runs); the checks' results were not read afterwards.
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear). Pronunciation ("incisors", "canines") is Noelson's call.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-11).
- No dub tracks (the 3-language rule waits for Noelson's yes on a voice).
- Upload count: 1 scheduled-commit in the 24 h before this run's uploads by the commit log; Studio showed no "Daily upload limit reached".
