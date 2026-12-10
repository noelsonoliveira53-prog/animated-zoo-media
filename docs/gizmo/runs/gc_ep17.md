# gc_ep17 "How Do Our Lungs Help Us Breathe? Gizmo Explains" (Gizmo daily run, Dec 9 9:40 PM to Dec 10 ET, session_014CFVfWkhUEajPad5m1aKLj)

## Result in one line
A new 2D explainer on how our lungs help us breathe (Gizmo's main intro at both ends) and its three Shorts were built, checked and scheduled on Gizmo Explains: explainer AnVoINPe2rQ Dec 12 2:10 PM; Shorts ceYNpUda0ic Dec 13 7:10 PM, -UxZyDvah2I Dec 14 12:10 PM, LhibpUPrBaU Dec 15 8:10 AM (review.py PASS x4, upload_guard OK TO UPLOAD x4; the explainer with --same-topic-ok: the title check matched gc_ep12 "How Do Our Teeth Help Us?" on the word "help" only). Upload: see "Upload" below.

`upload_guard.py --audit --channel gizmo` at the start: 64 live, 0 failures. `--next explainer --channel gizmo` printed nothing unfinished, no Shorts missing, nothing waiting,
and "How Do Our Lungs Help Us Breathe?" (angle "air in through nose and mouth; lungs fill like balloons; breathe out"), id gc_ep17, explainer Dec 12 2:10 PM, Shorts
Dec 13 7:10 PM / Dec 14 12:10 PM / Dec 15 8:10 AM; claimed in c2a6080. The clone in /home/claude was already there (a full, non-sparse checkout, 30+ GB free): updated, not cloned again.
The machine has 2 CPU cores: explainer render about 50 min, each Short about 10-12 min, AV1 about 25 min.

## Files
- `cartoon/gc_ep17.mp4`: AV1 3840x2160, 360.2 s (own content about 330 s + Gizmo's intro 2 x about 15 s at 18.4 s and 338.4 s), 59 shots, 18 questions with answer signs (15 in the parts + 3 quiz).
- `cartoon/gc_ep17_short1.mp4` "How Does Air Get Into Your Body?" 89.0 s, `_short2` "Why Do Your Lungs Get Bigger?" 87.7 s, `_short3` "Why Does Your Body Need Air?" 93.3 s:
  2160x3840, a whole part + its own hook, own 9:16 cameras, no intro (copied into cartoon/ as rendered).
- Thumbnails `brand/gizmo/thumb_gc_ep17.jpg` (WHOOSH!: the see-through child with air arrows going in), `_short1` (SNIFF!: the nose close-up), `_short2` (BALLOONS!:
  the two balloons on a Y tube), `_short3` (OXYGEN!: the air sacs with oxygen dots); thumb.py word check passed, no mark; looked at full size and the main one at 168x94.
- Hashtags on all four: #GizmoExplains #Lungs #Breathing #HumanBody #ScienceForKids #KidsLearning (+ #Shorts).
- New: `studio/cartoon/art_gc_ep17.py` (no new place; props: a see-through child with nose, windpipe, two lungs that fill, ribs, diaphragm that moves down, air arrows in and
  out; two balloons on a Y tube that fill; a nose-and-mouth close-up with nose hairs, dust specks and a warm glow; air sacs with a blood vessel, oxygen and used-air dots;
  a calm child and a running child who puffs), `studio/cartoon/episodes/gc_ep17.py` (also uses gc_ep04's lungs-with-heart prop). Places: glab, gbench, gpark, gtrack, gmeadow, ggarden, the board.

## Facts (read at the source on Dec 9 2026, quotes at the top of the episode file)
KidsHealth (Nemours) for kids "Your Lungs & Respiratory System" (kidshealth.org/NAPNAP and akronchildrens.org copies), Ask Dr. Universe (WSU) "How do lungs work?",
NHLBI "How the Lungs Work" (three pages), American Lung Association "How Lungs Work", Lung Health Foundation (lung.ca) "Breathing": all eight loaded as text (several were the
page reader's stored copies; the akronchildrens copy was cut at about 80% and only its read part was used). Not found on any page, so not said: that we breathe while asleep;
breath counts for children; seeing your breath on a cold day; feeling the chest rise. Read but left out for length: breathing usually needs no thought. Not said as words:
trachea, alveoli, bronchioles, cilia. Safe: copy-me actions are a slow breath in through the nose and out, hands on the chest while breathing in, slow breaths counted to three;
no holding the breath, no blowing up balloons (only a picture), nothing put in the mouth or nose.

## What was looked at
- Plan check: pass (final 360.2 s, 696/696 words placed, all cuts on the half-beat, intro tunes 6/6 on a beat). First version: parts 71.2 / 84.1 / 94.7 s and 2 words not
  placed (a diaphragm question and the "without thinking" line). Fixed: a "warmer or colder" question and its answer in part 1, the "without thinking" shot taken out of part 3,
  question 6 reworded until every word aligned, "Two lungs!" and "thousands of times" lines in part 2. Parts 84.7 / 83.4 / 89.1 s; Shorts 89.0 / 87.7 / 93.3 s.
- `listen.py --episode gc_ep17` before the render: C major (fit 0.97), no click, no silence; CLASH lines only the bed's known E over F (and E4 + F4 once at 107 s) and one
  B4 + C6 at 323 s (the bed's G-into-C change, logged before); none inside a tune shot. Picture looked at.
- Stills: every shot in 16:9 (r1, r2, changed shots r3-r5, question middles), every Short shot in 9:16 (r1-r3 with question middles). Defects 1-3 below.
- Explainer render: --check4k, pace longest 6.2 s (0 over 8), MARK yes and corner sheet looked at (nothing that matters under the mark), BOOKENDS yes, 77 frames (every shot
  end and every question's middle) looked at, listen.py on the file (no click, no silence flagged, -16.0 LUFS, true peak -1.4 dB; picture looked at: one dip at about 344 s, right
  before the closing intro, defect 4; it measures, it does not hear).
- Shorts: --check4k 2160x3840, pace longest 6.2 / 5.5 / 6.2 s, MARK yes and corner sheets looked at, frames of every shot end and question middle looked at, listen.py on each
  (no click, no silence, about -16 LUFS).

## Defects (also in docs/IMPROVE.md)
1. Stills r1 (16:9): the air arrow into the nose ran across the child's face; the nose and air-sac circles reached into the caption; dust specks and nose hairs too small to read;
   the diaphragm too thin; NOSE!/MOUTH! words on the circle; LET'S GO! and THAT'S IT! under the watermark corner. FIXED, stills again.
2. Stills r1 (9:16): answer signs and thinking dots sat on the child's head, the nose circle and the lungs in question shots (signs stack at 570/725 px and dots at 850 px in 9:16);
   the board props were moved lower and smaller in question shots (q=True props). FIXED.
3. Stills r3: quiz 2's long right sign DIAPHRAGM touched the thinking dots and Q9's USED AIR the same (the gc_ep15 rule holds for the right sign too when the word is 9+ letters).
   FIXED: quiz 2 asks UP / DOWN, Q9 FLOWERS / AIR.
4. OPEN (known, gc_ep14/15/16, zc_ep35/37): a short level dip right before the closing intro (about 344 s), not flagged by listen.py.
5. Left: the ring around the nose in the "today" and recap shots is small and sits on the face (cyan ring, readable).

## Not checked
- How Gizmo's voice and the music sound to a person (listen.py measures; it does not hear); how "diaphragm" and "carbon dioxide" sound (phonemize looked right).
- Motion (lungs filling, diaphragm moving, balloons growing, dots moving) was looked at in still frames only, not watched at speed.
- review.py: no lesson spec for the word check, no --job for the scene plan (as for gc_ep01-16). No dub tracks (the 3-language rule waits for Noelson's yes).

## Descriptions
review.py first FAILED all four on the banned word "blood" in the descriptions (the network's banned-word list; the source name "National Heart, Lung, and Blood
Institute" and two "into the blood" lines). Rewritten: the source is named "NIH, National Institutes of Health (How the Lungs Work)" and the lines say the oxygen moves on
from the air sacs to travel all around the body. The video itself still says "blood" (spoken and on the answer sign); only titles and descriptions are checked for it.
review.py contact sheets looked at: Short 2's first tile catches the iris disc mid-wipe (known, gc_ep14 defect 4).

## Upload
Dec 10 ~12:25-12:50 AM ET: no Zoo upload commit in the hours before (last Zoo commit 21:43, a to_upload, not an upload); upload_guard counted 11 of 20 in the last 24 hours;
Studio showed no limit message. Studio was on The Animated Zoo (a direct Gizmo URL gave "Oops" 403) and was switched with avatar menu > Switch account > Gizmo Explains;
drawer name "Gizmo Explains" and URL id UCJaMYOrKCEA54kaOMyYNiKQ read before arming (zup refuses any other) and in zread before every Schedule; window.__SHA = e2e9c54
(the to_upload commit), __PLAN = upload_plan_gizmo_v3.json (helpers pasted from studio-upload2.js with zmeta reading __PLAN and zup checking Gizmo); zlive live = [] for all four
titles (Videos list 25 rows with gc_ep16 as control, Shorts list 30 rows with gc_ep16's Short 1 found live as a control); each armed file's size matched the local file; made for
kids, custom thumbnail (data: image in the dialog); date by typing in the open calendar, time by ztime + typing + Return (no blank click); the "still checking your content"
notice (explainer, Short 2) acknowledged with Got it; each confirmation read; ids committed one by one; the lists then showed the four rows "Scheduled" Dec 12/13/14/15.
Studio switched back to The Animated Zoo and its name and id (UC1YuY8nqnViTtm85qxE_M1w) read.
