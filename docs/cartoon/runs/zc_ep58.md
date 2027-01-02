# zc_ep58 "Why Do Rhinos Have Horns?" (fact lesson + 3 Shorts, Savanna week: Mama Rhino, her calf Juno, Tumble and Milo; built by FLOW)

Claimed and built Dec 21 2026 by the scheduled 1:47 AM lesson build (https://claude.ai/code/session_014CFVfVhGpmdzL7Q17K6Zzx), claim commit b97c54e. Not uploaded: the 6:31 AM daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` gave zc_ep58 "Why Do Rhinos Have Horns?", lesson Dec 24 2026 9:30 AM; Shorts Jan 14, 15, 16 2027 at 11:30 AM. "unfinished_first" was empty. `upload_guard.py --audit` at the start: 365 live, 0 failures.
- Shorts: 1 "What Is a Rhino's Horn Made Of?" (band WHAT IS A HORN / MADE OF?), 2 "Why Do Rhinos Roll in Mud?" (WHY ROLL IN / THE MUD?), 3 "How Does a Rhino Use Its Horn?" (WHAT CAN A / HORN DO?).
- Setup: the container already held a full, clean checkout of main (23 GB .git); it was turned into the light layout in place with `git sparse-checkout set` (used disk fell from 59 GB to 39 GB), not cloned again. 2 CPUs: lesson render about 45 min, each Short about 13-16 min.

## FLOW (owner, Dec 14 9:33 PM)
- One day with a rhino family. Hook: Milo perched on the tip of Mama's big horn; Milo's name; the main intro. Part 1 (what IS it?): Tumble at the water hole sees something pointy sliding along above the tall grass; Mama Rhino and Juno step out; two horns; a newborn has none (board); Tumble touches it, hard like his toenails: keratin (board); it keeps growing; "what can you do with a horn?" "Spend the day with us." Part 2 (too hot, too tickly): tender skin; the mud pool; Mama tests the mud with her horn; the roll; the mud coat (board); the shade. Part 3 (hungry): Mama digs up roots; brings down a branch Tumble's trunk cannot reach; Juno skips after a butterfly and Mama turns her round with the side of her horn; three jobs of a horn (board); Juno digs up one tiny root; "the two best noses on the whole savanna".
- Voices: Milo af_heart, Tumble as in earlier episodes (am_puck), Juno with Dot's setting of zc_ep56 (af_sky), Mama Rhino af_sarah, speed .82, pitch 1, gain .9 (new setting). Nobody listened to them; placed by the aligner.
- No answer signs or thinking stops inside the story, no formula lines; flow_gate passes, 0 lines copied from the 8 episodes before.
- Quiz: `quiz.pick("zc_ep58", BANK_Q)` drew 2 of 5: what keeps the sun and the bugs off (MUD, right side), what Mama dug up (ROOTS, left side); part 0, right before the goodbye. New: the piece of the board that gives the answer away stays hidden until the reveal.
- Main intro after the hook and as the last four shots (both on a cut); SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`.

## Facts (read at the source today, about 2:15-2:30 AM ET, by the session's page reader; verbatim quotes in the episode docstring; some pages were stored copies up to two weeks old or of unknown date)
International Fund for Animal Welfare, Rhino FAQ; Ranger Rick, Get Ready for Rhinos; San Diego Zoo, Rhinoceros; National Geographic, White rhinoceros; David Shepherd Wildlife Foundation, Rhino Factsheet; Indianapolis Zoo, Rhinoceros; Sciencing, What Do Rhinos Use Their Horns For?
Said: two horns, the big one in front [IFAW, NG]; born with no horn, it starts to show after a month or two [DSWF; Indianapolis: hornless for the first 6 weeks]; keratin, the same stuff as hair and fingernails [IFAW, RR, DSWF]; grows all her life [IFAW, RR]; tender skin that the sun can burn and bugs bite [SDZ]; tests the mud with her horn [Sciencing only]; mud keeps off sun and bugs and cools [RR, SDZ]; shade in the hottest part of the day [RR, NG]; digs up roots when the grass is dry [IFAW, SDZ]; digs for water in dry rivers [Sciencing, DSWF]; breaks branches [SDZ, DSWF]; steers her calf with the horn [Sciencing, DSWF]; keeps the calf safe [NG, DSWF].
Not read: Toronto Zoo (no records shown), a University of Missouri page (refused), San Diego Zoo Kids (redirected to another site). Not used: fighting, predators, poaching, horn lengths, a horn growing back, rolling makes water holes.

## New art (art_zc_ep58.py; nothing existing redrawn)
- Rigs: rhino_calf (Juno), rhino_newborn, rhino_mud, rhino_calf_mud (made from art_zc_ep12's rhino). Props: hornpeek, mound, roots, oneroot, crumbs, branch, twig, bugs, mudfront, keratinboard, growboard, mudboard, jobsboard. Places rh_hole, rh_sav, rh_mud, rh_acacia, rh_bush: the existing savanna places with the sky going on above for tall 9:16 views. The owner has not seen the new drawings.
- No engine change (toon.py, kit.py, thumb.py untouched).

## Checks
- Plan check: passes; 357.1 s (own content about 327 s), 851/851 words placed, 59 cuts all on the half-beat, songs 6/6 on a beat (the intros), no suspect word, no stretch over 6 s. First draft was 385 s with parts of 92.8 / 95.6 / 102.8 s, two 6.6-6.8 s stretches and one unplaced word: two shots cut and lines shortened to 88.4 / 88.8 / 85.9 s. Shorts rendered 93.5 / 94.7 / 91.8 s.
- `listen.py --episode zc_ep58` before rendering: no clicks, no silences, key C (fit .95), 95 bpm; one CLASH moment at 307.4 s (E4 + F: the lesson bed's own E over F during the quiz), none inside a tune; picture looked at.
- Stills: 16:9 r1-r3 every shot, r4, r5 changed shots, and every shot at its middle and at 72%; 9:16 every shot at the end (three rounds) and at the middle (two rounds). Found and fixed before the render: words on ears, on Milo and on Mama's eye; heat waves drawn across faces; boards too small, then too big for the caption; Milo, Tumble, Mama and Juno cut at the 9:16 edges; Tumble's lifted trunk out of the 9:16 frame (seen only in the middle stills); a green strip under the mud in 9:16; roots showing under the earth bank before they are dug up; three roots drawn for "one root"; captions over the rolling rhino in 9:16; five cues firing on the wrong repeat of a word (ONE ROOT! popped on "One day").
- Lesson render (4K, 357.1 s): 4K yes, pace 0 stretches over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes at both ends, corner sheet looked at, 112 frames looked at (middle and end of every shot, both quiz reveals: the right sign with its check), listen.py on the file: no clicks, no silences, -15.5 LUFS, true peak -1.3 dB, picture looked at.
- Shorts: 2160x3840. Each: 4K yes, pace 0 over 8 s (longest 6.5 / 7.0 / 6.8 s), MARK yes, corner sheet looked at (Short 1's plain blue tile is the iris transition covering the picture for about 0.1 s), frames at the middle and end of every shot looked at (30 / 32 / 30), listen.py: no clicks, no silences, -15.2 / -15.1 / -15.3 LUFS, true peak -1.4 dB, pictures looked at. Into cartoon/ as rendered (compared byte for byte).
- Final lesson file `cartoon/zc_ep58.mp4` (AV1 + AAC, 357.1 s, 85 MB, 3840x2160): 4K yes, pace 0 over 8 s, MARK yes, BOOKENDS yes, corner sheet looked at, 112 decoded frames looked at (middle and end of every shot, both quiz reveals).
- review.py PASS on all four; the contact sheets looked at. `upload_guard.py`: OK TO UPLOAD for all four; `--audit` at the end: 0 failures.
- Hashtags on all four: #TheAnimatedZoo #Rhino #SavannaAnimals #AnimalFacts #KidsLearning (+ #Shorts). Titles and descriptions: no '<' '>', no "AI", no "subscribe". Only this build's four plan entries changed.
- Sheets of what was looked at: studio/cartoon/out/zc_ep58/look/.
- Thumbnails: lesson POINTY! (Milo on the tip of the horn; the first try had the word on Mama's smile; looked at full size and at 168x94); Shorts SO POINTY!, SPLAT!, DIG! (reframed after the first look). thumb.py's word check passed.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music; Mama Rhino's and Juno's voices and the word "keratin" were not heard.
- Left as seen (minor): in the quiz the caption's line touches the bottom border of the picture card (readable); on "Poke, poke" Mama's nose reaches the mud before her horn does; the branch tip sits just above her horn at "snap"; NO HORN on the horn board is small; an eye is shut in a blink in a few end frames; the iris transition's small blue dot shows for the last frames before a new place (the open engine defect).
- Not run this session: the 24-hour upload count (this run uploads nothing).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- 2026-12-21: stills only near the end of a shot miss what happens in it: Tumble's lifted trunk left the 9:16 frame in six shots and showed only in stills taken at the middle. Take middle stills too, in both formats. FIXED before render.
- 2026-12-21: a cue on a word that is said twice fires on the first one also when the first is capitalised ("One day" for "one!"); list every cue whose word repeats in its line before rendering. FIXED (five cues).
- 2026-12-21: art3.mud_front is 400 deep: a low 9:16 camera shows another colour under it; use art_zc_ep58.mudfront. FIXED.
- 2026-12-21: a quiz board that shows the answer while the question is asked: hide that piece until "wait:2.0". FIXED in this episode.
- 2026-12-21: this first draft came out 5-15 s LONG per part with 14-16 story shots of 15-20 words; aim for 14 shots of about 16 words. FIXED.
- process: the page reader only opens addresses that a search returned in the session; search first, then send it the result links. A frame or corner check while a render uses both CPUs runs over the 10-minute call limit: run it in tmux with a log.
