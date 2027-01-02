# za_ep37 "Who Has the Big Bright Beak in the Jungle?" (cartoon adventure, Jungle week: Mango the spider monkey and Tiko the toucan) - run note

Built Dec 6 2026, about 7:40 PM - 10:45 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfYKmqVYZYrmFZtvYpy).
Slot: Dec 8 2026, 1:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Status at the end: to_upload.
Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a checkout already in place in /home/claude/animated-zoo-media (a clone that is not sparse, clean, equal to origin/main; about 40 GB free), as for za_ep33-36. It was used as it was, not cloned again. `studio/zoo3d/setup.sh` ran; hyperframes@0.8.231 was already installed. `git fetch --deepen=60` did not finish within 2 minutes (killed); `upload_guard.py --audit` at the start: 236 live videos, 0 failures, 0 topic pairs. The claim (commit afe3460) was pushed at about 7:40 PM.

## Story and facts
Mango (art2 monkey, af_bella pitched as in za_ep32), Milo, and Tiko the toucan (new, no voice: drawn in `art_za_ep37.py`, he peeks, hides, hops, nods, takes a berry). Hook at 0 s: the big bright beak poking out of the tree hole next to Mango, "Who has the big bright beak in the jungle?"; the episode's tune plays on recorded instruments from the first frame (score_za_ep37.py, za_ep36's mechanism and instruments). Goal: Mango wants to know whose beak it is. Obstacle 1: "a banana?" Mango tiptoes closer along her branch: whoosh, the beak slips back into the hole (a banana can't hide by itself). Obstacle 2: "a flower?" Milo flies close: whoosh. Obstacle 3: "a slice of fruit?" Mango reaches out her long arm: whoosh. Low moment: "Every time we come close, it hides. Maybe it does not want to be friends." (a little sad, never crying; Milo stays). Solution (Mango's own): they came close, quick and loud; she picks berries at the berry bush, leaves one berry on the branch near the hole, sits back far away with Milo and waits quietly; the beak comes out, the toucan hops out and takes the berry with the tip of his beak. Three fact boards with questions; ending: berries shared on the branch, "your own idea", a berry picnic, Mango SAYS the rhyme, the tune on instruments, two recap questions, closing rhyme, end tune, goodbye without "Bye-bye", Milo's `SUBSCRIBE_LINE`, the closing intro (entered on a cut). Copy-me moves on the spot: tiptoe, reach out, be quiet and wait. Nobody is hurt, lost, crying or trapped; nobody falls.

Facts read at the source today, Dec 6 about 7:55 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- San Diego Zoo Wildlife Alliance, Toucan (loaded fully): "a bird with an extraordinarily large beak"; "the large and brightly colored bill"; "They are primarily frugivores"; "Home for the toucan is a nest in a hollowed-out tree cavity."
- National Geographic, Toucan (loaded fully): "Both male and female toucans possess large, colorful bills."; "These toucans nest in tree cavities".
- San Francisco Zoo, Toco toucan (loaded fully): "Known for their large, colorful bills"; "They feed primarily on fruit"; "will nest in a tree cavity."
- PBS Nature, Toucan Fact Sheet (loaded fully, a stored copy of Nov 28): "best known for their large, colorful bills"; "feed mostly on raw fruits"; "nests in hollowed-out tree cavities."
- Louisville Zoo, Toucan, Toco (loaded fully): "known for their large, brightly colored beaks."
- Not read (nothing taken from it): kids.sandiegozoo.org/stories/get-know-toucans (redirected to another site, not followed).
Said on screen: a toucan has a very big, colorful beak; toucans eat mostly fruit; toucans make their nests in holes in trees.
Taken out of the premise: the toucan "tosses the berry up and catches it": no page read today says a toucan does that with food (San Diego Zoo mentions tossing fruit only between mates). Tiko takes the berry with the tip of his beak instead.
Not said as facts: the bill's length, that it is light and hollow (read on four pages, left out to keep three facts), other foods (insects, eggs), that toucans are shy or hide from noise (the hiding is the story's).

## New files
`studio/cartoon/episodes/za_ep37.py`, `studio/cartoon/art_za_ep37.py` (place "beakhole" = art2's canopy with more leaves; props: trunk with the hole, tin = the toucan inside the hole behind a clip, toucan standing, berry, bunch, thought clouds with banana / flower / orange slice, fruitrow and nestboard boards), `studio/cartoon/score_za_ep37.py` (hook music). Places reused as they are: jungle_path (art_zc_ep07), jungle_picnic (art_za_ep26), paper boards, zoo_eve. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep37.jpg` (PEEK!: the beak poking out of the hole; none of the title's words).

## Hook music and tunes
The two hook shots carry `score="score_za_ep37:score"`: this episode's tune (C5 E5 G4 C5 | D5 B4 G4 | F4 A4 C5 A4 | G4 E4 C5; chords C G F C) on the recorded instruments of the approved intro score. Round 1 used B4 D5 G4 and A4 C5 F4 A4 in bars 2-3: listen.py read C5+B4 at 2.43 s and E4+F5 at 6.19 s inside the hook; bars 2-4 now follow za_ep36's passing order, and SING_PLAY was changed to the same notes. Nobody has heard this arrangement.

## Checks done (and what they showed)
- Plan check: pass. 342.2 s in the plan (two intros 30.4 s, own content about 312 s), 655/655 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, longest gap 4.35 s, main intro at 13.1 s and 327.8 s. Round 1: "Shh... shh..." was flagged (suspect word, not placed): the spoken lines now say "Quiet, quiet, quiet." and SHH! is only a word on screen; two lines of af_bella ending "...meet us" lost a word to the aligner: rewritten ("...does not want to be friends.", "...came out to say hello!"). A cue on "see:" crashed the cue parser (colon, as noted in IMPROVE): the rhyme uses a comma.
- `listen.py --episode` before the render (final plan): key C (fit .95), no click, no silence, tempo heard 95.3; CLASH lines only E4 over F2 (the bed's known colour) at 77.4, 127.4, 217.4, 227.4, 287.4, 297.4 s, under speech; none in the hook (0-13.1 s) or in the tune shots (272.5-282.5 s, 306.9-311.9 s). Picture looked at.
- Stills (16:9; no Short is made from an adventure): the end of every shot (r1-r4) and the middle of every non-intro shot (mid1, mid2), changed shots again (r5-r10). Thumbnail looked at full size and at 168x94 (look/thumb_look.jpg).
- Render 1 (4K, tmux, about 8:12-8:55 PM): `--check4k` 3840x2160, pace_check 0 stretches over 8 s (longest 4.8 s), MARK yes; 105 frames looked at (fin1, not kept: render 1 was replaced): two placement defects (below), fixed, stills again.
- Render 2 (4K, tmux, about 9:04-9:43 PM): `--check4k` 3840x2160; the two fixed shots looked at in its frames (84.5, 85.6, 248.5, 250.6 s; the sheet was not kept, the same shots are in fin3).
- AV1 encode (about 9:44-10:05 PM): cartoon/za_ep37.mp4, 342.9 s, 82.0 MB: `--check4k` 3840x2160, pace_check 0 stretches over 8 s (longest 4.8 s), MARK yes, BOOKENDS yes (beginning and end).
- Corner sheet of the AV1 file looked at (look/corner.jpg): leaves, sky, sun, board grids, corners of answer signs and words, the tip of Milo's crest twice; nothing that matters under it.
- 119 frames of the AV1 file looked at (fin3/sheet0-7.jpg: the middle and the end of every shot, 1 s before the end of every question, the last frame): every answer reveal shows the check on the right sign (BIG, NO, HIDE, NO, SAD, TOUCAN, COLORFUL, FRUIT, TREE HOLE, FRUIT, TREE HOLE); the beak slips in on each "whoosh"; no blue iris disc (every place change is a cut); the film ends on the logo with the whole cast.
- listen.py on the finished file: -15.4 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .94), tempo heard 96.0; picture looked at (out/za_ep37/look/za_ep37_listen.png): the level dips for a moment where the first main intro's music enters (about 13 s, to about -40 dB), as in za_ep35/36. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear. (A first run inside `timeout 900` printed nothing and was killed at 900 s; run again with `python3 -u` it finished at once.)
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep37.png looked at). Hashtags `#TheAnimatedZoo #Toucan #Rainforest #KidsCartoon #KidsLearning` (hashtags.py --check OK; written into this build's own plan block by hand, not with hashtags.py, which re-dumps the whole plan file). `upload_guard.py cartoon/za_ep37.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Final file
- cartoon/za_ep37.mp4: AV1 4K (3840x2160), 342.9 s, 82.0 MB; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 8 2026 1:30 PM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep37.jpg (PEEK!), seconds 342.9.

## Defects found and fixed (before the first render)
- Stills r1: about twenty words at fy .82-.86 lay on the caption (the low word row of za_ep36's cameras is the caption band here); words at fy .12-.14 were cut at the top by push-ins (words are placed from the first camera); Milo cut at the top or near the watermark in five shots, behind words in six (LET'S THINK, HIGH UP, YOUR TURN, FAR AWAY, HELLO TIKO, QUIET); Milo behind the flower cloud; the toucan cut at the bottom on all four toucan boards; Mango cut at the left edge in two shots; Mango half inside the berry bush.
- Middle stills: Milo crossing Mango while she tiptoes and reaches (Milo left out of those two shots); Milo over Mango in the flower shots (Mango moved back to x 780 there); an answer sign on Milo's head (HAPPY, STAY OUT; Milo lower); the orange-slice cloud cut at the top and near the watermark (now on the right); the berry in front of Mango's foot while she walks away (she starts further left).
- Thumbnail r1: the bill's white shine ran across the toucan's head (shortened in art, before any render).

## Defects found in render 1's frames (fixed in render 2)
- "berries for friends" (about 249-251 s): Milo flew behind Mango's head (actors are drawn by height); he now stops to her left. FRIENDS! then lay on the toucan's beak, then touched the trunk: now below the branch.
- "peek again: a flower?" (about 84-86 s): the thought cloud's puffs lay on Milo's crest and eye: smaller and higher.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). Mango's lines use af_bella as in za_ep32.
- Seen in the final frames and left: the toucan crosses in front of the trunk for a moment as he hops out of the hole (about 187 s, mid-hop); FRIENDS! lies below the branch over the sky; the "CLOSER..." word touches Mango's feet in one shot (92 s).
- pace_check's SAME SHOT line (cuts and camera moves only) reads two stretches over 8 s (longest 14.8 s); the gate (any visual change) passes, longest 4.8 s.
- The toucan rig is new: drawn from the rules in docs/cartoon (outlined, flat colours), not compared with a reference picture of a toco toucan. Of its colours only the bill was read today (San Diego Zoo Wildlife Alliance Library: "Bill red-orange with black at base and tip"); the black body, yellow throat and blue ring round the eye are drawn from general knowledge, not checked at a source.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
