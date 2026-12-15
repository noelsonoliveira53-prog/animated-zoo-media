# zc_ep48 "How Does a Camel Kneel Down?" (fact lesson + 3 Shorts, Desert week: Sandy the baby camel and Mama; built by FLOW)

Claimed and built Dec 15 2026 by the scheduled 1:17 PM lesson build (https://claude.ai/code/session_014CFVfX7rD3RCWjXBRdeRxP), about 1:35 PM to about 4:05 PM ET (session clock), claim commit 65dfd80. Not uploaded: a daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` printed this title (zc_ep48, Dec 17 5:30 PM; Shorts Jan 5, 6, 7 2027 at 7:30 AM), the one zc_ep47's build had left for a later build because it needed a kneeling camel rig. "unfinished_first" was empty.
- Shorts: 1 "Why Do Camels Have Tough Knees?" (band TOUGH / KNEES?), 2 "Which Legs Does a Camel Bend First?" (WHICH LEGS / GO DOWN?), 3 "How Does a Camel Stand Up?" (HOW DO THEY / GET UP?).

## FLOW (owner, Dec 14 9:33 PM)
- One story, one hot day in the desert: the long walk, Sandy is tired, the sand by the dune is hot, Mama shows the tough pads on her knees and chest; Mama kneels front legs first (knees down, back end still up), then back legs, down onto her chest pad; Sandy tries back legs first and ends up sitting up like a puppy (a story mix-up, said as what happens, not as a fact), laughs, tries again the right way; they rest, air flows under a lying camel's body; time to go to the oasis: getting up is back legs first, then front legs; Mama drinks; callback: Sandy kneels by the water all by herself. Sandy and Mama speak (Sandy's voice as in za_ep48-56; Mama uses the af_sarah "mama" voice setting already used in the series): two voices in most scenes.
- No answer signs or thinking stops inside the story, no "Say it with me" / "Hmm." / "Can you guess" / "Let's find out" / "Let's count"; flow_gate passes, 0 lines copied from earlier episodes.
- The quiz: `quiz.pick("zc_ep48", BANK)` drew 2 of 5 questions (when a camel gets up, back or front legs: right BACK on the left; Mama's other pad, tail or chest: right CHEST on the right); part 0, right before the goodbye; reveal frames show the check on the right sign and Mama doing the answer.
- Main intro after the hook and as the last four shots (both on a cut); SUBSCRIBE_LINE right before the closing intro; the goodbye has no "Bye-bye"; `"beat": True`.

## Facts (read at the source today, about 1:50-2:05 PM ET, by the session's page reader; verbatim quotes in the episode docstring)
Read and used: Natural History Museum London (How do camels survive in deserts?); Oakland Zoo (Dromedary camel); Louisville Zoo (Dromedary camel); fohn.net (Arabian camels); Cornell University Career Services (Wendy Chen, camel rides); Collette (How to ride a camel); The Roving Gypsy (camel ride in Cairo).
Not read (failed): Wikipedia "Camel" and "Dromedary" (the page reader's permission step timed out), animal-world.com (redirects to another site). Read with nothing used: PBS Nature fact sheet, Animal Diversity Web, San Diego Zoo, SDZWA Library (Bactrian page: "no callosities on knees", wild Bactrian only).
Said: tough, leathery pads on the knees and on the chest [NHM, OAK, LOU, FOHN]; they protect a camel from the hot sand when it kneels [OAK, NHM, FOHN]; kneels front legs first, then back legs [CU, COL, RG]; gets up back legs first, then front legs [CU, COL, RG, FOHN]; lying down, air can still flow under its body, which helps keep it cool [NHM].
Not said: elbow and foot pads, whether a calf is born with the pads (no page read says it: Sandy's rig has no pads), riding, the stifle fold. The kneeling-order sources are a university career page and two travel pages (first-hand rider accounts, all agreeing); no zoo page read today states the order.

## New art (art_zc_ep48.py; nothing existing redrawn)
- Kinds `camel_k` (Mama, with knee and chest pads) and `sandy_k` (Sandy, no pads): art.camel's own body, hump, neck and head, cut out of its drawing, with new two-part legs (upper leg turns at the hip, lower leg at the knee) inside a `-torso` group that tilts and sinks. `pose(at, who, "stand" | "front" | "down" | "sit", d)` tweens the kneel; `held()` sets a pose at a shot's start; `posed()` draws a still pose for thumbnails; `breeze()` prop. The owner has not seen this rig.
- No engine change (toon.py, kit.py, thumb.py untouched).

## Checks
- Plan check: passes; 357.7 s, parts 90.0 / 86.3 / 88.8 s, 836/836 words placed, all cuts on the half-beat, songs 6/6 on a beat, no suspect word, no stretch over 6 s. First drafts failed: own content 277 s (lines added), one word not placed (a line reworded), "w:look:" cue with a colon broke the cue parser (punctuation changed).
- `listen.py --episode zc_ep48` before rendering: no clicks, no silences, key C (fit .97), 95.1 bpm; CLASH lines only outside the tunes (57.4 s and 307.4 s: the bed's E4 over F, as in every lesson); none inside the intro tunes. Picture looked at. listen.py measures, it does not hear.
- Stills 16:9: r1 (end of every shot, small), r2, r3 (after fixes, large), m1 (30/50/70 % of every kneel, rise and walk shot), r4 (after the last fixes); 9:16: p1 and p2 of all three Shorts. Found and fixed before render: words on Milo or on Mama's face in a dozen shots, Milo flying on Mama's head (trail), Milo landing "in the shade" right after "no shade here" (line and move changed), Mama's head cut at the left of 9:16 views when she kneels (cameras moved), Sandy cut at the 9:16 edge in walks and wide views (wider pair framing, cameras follow the walk), the pads board cutting Mama's head, Sandy's kneel at the frame bottom.
- Render (one pass, 2:09-3:24 PM): lesson 4K 3840x2160, 357.7 s; pace 0 stretches over 8 s (longest 7.5 s); MARK yes; BOOKENDS yes at both ends; corner sheet looked at (sky, sun rays, Sandy's ear tips pass below the mark at 2:30-2:55, nothing under it); frames at the middle and 0.3 s before the end of every shot (128) looked at, both quiz reveals included. listen.py on the file: no clicks, no silences, -15.4 LUFS, true peak -1.4 dB, picture looked at.
- Shorts (each part whole after its own hook; no quiz, no intro, no subscribe line): 2160x3840, 93.1 / 90.8 / 93.3 s; each: pace 0 over 8 s, MARK yes, corner sheet looked at (sky only), frames at the middle and end of every shot looked at (30 / 36 / 30), no clicks, no silences, -14.9 / -15.1 / -14.9 LUFS, true peak -1.4 dB, listen pictures looked at. Went into cartoon/ as rendered (byte-compared).
- AV1 `cartoon/zc_ep48.mp4`: AV1 + AAC, 357.7 s, 85 MB, 4K, pace 0 over 8 s, MARK yes, BOOKENDS yes; decoded frames at the end of every shot and both reveals (64) looked at.
- Thumbnails `brand/zoo/thumb_zc_ep48.jpg` (SOFT LANDING!: Mama going down on her front knees; also looked at 168x94), `brand/zoo/shorts/thumb_zc_ep48_short1-3.jpg` (PADS!: Mama lying on her pads; KNEES DOWN!: Mama on her front knees; WOBBLE!: Sandy getting up). First versions had a cactus at Mama's mouth (looked eaten) and heads cut at the 9:16 edge; fixed and looked at again. thumb.py's word check passed; none uses a title word.
- review.py PASS on all four, contact sheets looked at.
- Hashtags on all four: #TheAnimatedZoo #Camel #DesertAnimals #AnimalFacts #KidsLearning (+ #Shorts); `hashtags.py --check` OK. Titles and descriptions: no '<' '>', no "AI", no "subscribe". Only this build's four plan entries changed.
- `upload_guard.py`: OK TO UPLOAD for all four.
- Sheets of what was looked at: studio/cartoon/out/zc_ep48/look/.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music. Mama camel speaks for the first time in the series (an existing voice setting, af_sarah); how Sandy's and Mama's lines sound, and words like "oasis", "knelt", "leathery", were placed by the aligner, not heard.
- The new kneeling rig is a simple cartoon fold (straight leg segments): it reads as kneeling in the frames, but the owner has not seen it.
- Left as seen (minor): the iris transition shows a blue-and-yellow circle in the middle of the picture for a moment at each part start, also on the Shorts' second shot (engine, as in zc_ep47); in the "lying down" pose the folded legs dip a few pixels into the sand line; the Short 1 thumbnail's camel fills about 70 % of the width, not more.

## Defects for docs/IMPROVE.md (the daily run folds them in)
- 2026-12-15: a word cue with a colon in the word ("w:look:") crashes toon.py's cue parser; write the line with a comma (zc_ep48 plan check). Not changed in the engine.
- 2026-12-15: in the desert places Milo's default flying spot (about x 1000, y 420) is exactly where a WIDE shot's top-middle word goes; put WIDE words at the upper left (.22, .3) or move Milo (zc_ep48 stills r1-r2).
- 2026-12-15: a kneeling or lying camel is longer forward than its standing BOX: 9:16 cameras on it need about 150 units more on the head side, and kit.WV pairs need pad .14 (zc_ep48 stills p1).
