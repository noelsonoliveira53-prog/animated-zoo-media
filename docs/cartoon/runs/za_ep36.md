# za_ep36 "Can Tumble Reach the Tall, Tall Leaves?" (cartoon adventure, Savanna week: Tumble the baby elephant and Gigi the giraffe) - run note

Built Dec 6 2026, 3:22 PM - 6:20 PM ET by the session's clock, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfY5fmhdnX7H2MtwMHx).
Slot: Dec 7 2026, 3:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Status at the end: to_upload.
Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a checkout already in place in /home/claude/animated-zoo-media (a clone that is not sparse, clean, equal to origin/main; about 40 GB free), as for za_ep33-35. It was used as it was, not cloned again; `git fetch --deepen=60` was run for the guard. `studio/zoo3d/setup.sh` was run and hyperframes@0.8.231 installed. `upload_guard.py --audit` at the start and at the end: 236 live videos, 0 failures, 0 topic pairs.

## Five new adventure themes (docs/cartoon/build_plan.py)
`--next adventure` printed no title (every adventure title had a plan entry), so five were written first, one per theme: savanna "Can Tumble Reach the Tall, Tall Leaves?" (this build), jungle "Who Has the Big Bright Beak in the Jungle?" (toucan), desert "Who Carries a House Across the Desert?" (desert tortoise), Arctic "Who Is Hiding in the White, White Snow?" (Arctic fox), night forest "Who Says Hoo-Hoo in the Night Forest?" (owl). Their facts are marked V (to read on the build day). The count check at the bottom of build_plan.py was stale (it said 28 lessons, the file has 33) and stopped the script: now (40, 33, 10, 20); plan.html was built again. The claim (commit eefb230) was pushed at about 3:35 PM.

## Story and facts
Tumble (art2 calf, voice am_puck pitched, as in za_ep21/28/31), Gigi the giraffe (art_zc_ep11's rig, no voice: she walks in, munches, nods, bends her neck), Milo. Hook at 0 s: the bunch of juicy leaves high above Tumble's stretched trunk, "Can Tumble reach the tall, tall leaves?"; the episode's tune plays on recorded instruments from the first frame (see "Hook music"). Goal: lunch time, Tumble wants the big juicy leaves of the tall tree. Obstacle 1: tiptoes and a stretched trunk: too high. Obstacle 2: he tries to jump: his feet stay on the ground (elephants can't jump). Obstacle 3: Milo brings one little leaf at a time: too small for an elephant's tummy, and Milo's wings get tired. Gigi eats at the very top (two fact boards). Low moment: "Gigi is so tall. And I am so small. Maybe the leaves are just too high for me." (a little sad, never crying; Milo stays). Solution (Tumble's own): "I can't go up to the leaves. But maybe, the leaves can come down to me!": he wraps his trunk around a long twig that hangs from the branch and pulls gently: the whole branch bends down; he munches, then holds it down for Milo and Gigi. Ending at the water hole: Tumble SAYS the rhyme, the tune is played on instruments, recap questions, closing rhyme, end tune, goodbye without "Bye-bye", Milo's `SUBSCRIBE_LINE`, the closing intro (entered on a cut). Copy-me moves on the spot: stretch up, jump, pull down. Nobody is hurt, lost, crying or trapped; nothing breaks.

Facts read at the source today, Dec 6 about 3:45 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- Lincoln Park Zoo, Giraffe (loaded fully): "Giraffes are the world's tallest mammals."; "They use their dark-colored, prehensile, 21-inch-long tongues to grab and eat leaves" "from trees across Africa."
- San Diego Zoo Wildlife Alliance Library, Giraffe, Diet (loaded fully): "Browsers: eat leaves and young shoots."; "Long, prehensile, sticky tongue enables a giraffe to feed on hard-to-reach leaves."
- San Diego Zoo Wildlife Alliance, Elephant (loaded fully): "Elephants eat all types of vegetation, from grass and fruit to leaves, roots and bark"; "Elephants also use their trunk like we use our hands" "to grab, hold, pick up, reach, touch, pull, push, and throw."
- National Geographic Kids, African elephant (loaded fully, the reader's stored copy of Dec 6): "Elephants can also use its trunk to grasp an entire tree branch and pull it down to its mouth"
- San Diego Zoo Wildlife Alliance Library, African Elephant, Diet (loaded fully): "Can also wrap trunk around branches and grass tufts to eat larger amounts at one time"
- National Geographic, African elephant (loaded fully, a stored copy of Dec 5): "But did you know elephants can't jump?" (the text beside the page's video; the only page read today that says it); "Elephants eat roots, grasses, fruit, and bark."
- Not readable today (nothing taken from it): animals.sandiegozoo.org/animals/giraffe (the page reader's permission request was not answered). A first reading attempt with the addresses copied from za_ep21's file failed the same way for all four pages; the pages above were then found by a web search and read.
Said on screen: elephants eat plants: grass, fruit and lots of leaves; elephants can't jump; giraffes are the tallest mammals in the world; a giraffe has a long tongue and uses it to grab leaves from the trees; an elephant can hold a whole branch with its trunk and pull it down to its mouth.
Not said as facts: heights, the tongue's length, the number of muscles in a trunk (the three pages give three different numbers), that the top leaves are juicier (Tumble's wish).
za_ep21 ("Can Tumble Find a Friend to Play With?", live) also shows Gigi eating high leaves and Tumble stretching once; this story is about reaching them. `upload_guard.py` does not count the two as one topic (OK TO UPLOAD).

## New files
`studio/cartoon/episodes/za_ep36.py`, `studio/cartoon/art_za_ep36.py` (props only: bough = the high branch drawn around its root so it bends there, with the bunch of leaves and the hanging twig; oneleaf, sprig, twinkle, measure; `tummy` is in the file and not used), `studio/cartoon/score_za_ep36.py` (the hook music). Places reused as they are: acacia and waterhole (art_za_ep21), savanna, bushland (art_za_ep28), sandtrail (art_zc_ep11), paper boards, zoo_eve. No existing character, place or prop changed. No engine change.

## Hook music
The two hook shots carry `score="score_za_ep36:score"` (za_ep35's mechanism): this episode's tune (the notes of SING_PLAY; chords C G F C) on the recorded instruments of the owner-approved intro score (flute + glockenspiel, harp, nylon guitar, pizzicato, strings, acoustic bass, shaker), dipped under the voice. Same instruments as the approved intro and as za_ep35's hook; nobody has heard this arrangement.

## Checks done (and what they showed)
- Plan check: pass. 362.2 s (two intros 30.7 s, own content about 331.5 s), 686/686 words placed (round 1: one word of "... around it..." could not be placed; the line now ends ", and holds on."), 57/57 cuts on the half-beat, 8/8 songs on a beat, longest gap 4.58 s, no stretch over 6 s, 15 questions, main intro at 11.9 s and 346.2 s.
- `listen.py --episode` before the render and again on the final plan: key C (fit .95), no click, no silence, tempo heard 95.3; CLASH lines only E4 over F2 (the bed's known colour) at 47.4, 87.4, 137.4, 157.4, 187.4 s, under speech; none in the hook score (0-11.9 s) or in the two tune shots (279.4-289.4 s, 325.6-330.6 s). Picture looked at (studio/listen/out/za_ep36_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure): the end of every shot (look/r1, r2), the middle of every non-intro shot (m1), changed shots again (r3, m2-m5). Thumbnail looked at full size and at 168x94 (look/thumb_look.jpg).
- A 1080p draft render (17 min) BEFORE the 4K render, for pace_check: 0 stretches over 8 s (longest 7.0 s); 124 of its frames looked at (look/d1_0-6.jpg). This is why no 4K render was lost to pace_check this time.
- Render 1 (4K, tmux, 4:14-4:54 PM, 40 min): `--check4k` 3840x2160, pace_check 0 stretches over 8 s (longest 6.8 s), MARK yes. 124 frames looked at (fin1/sheet0-6.jpg): three placement defects (below), fixed, stills again.
- Render 2 (4K, tmux, 4:59-5:38 PM, 39 min): `--check4k` 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s); MARK yes. The three fixed shots looked at in its frames (look/fix2.jpg).
- AV1 encode (5:39-5:58 PM): cartoon/za_ep36.mp4, 362.25 s, 86.1 MB: `--check4k` 3840x2160, pace_check 0 stretches over 8 s (longest 6.8 s), MARK yes, BOOKENDS yes (beginning and end).
- Corner sheet of the AV1 file looked at (look/corner.jpg): sky, clouds, far tree crowns and trunks, board grids, the corners of answer signs and of three words below the mark; nothing that matters under it.
- 124 frames of the AV1 file looked at (fin2/sheet0-6.jpg: the middle and the end of every shot, 1 s before the end of every question, both tune shots, the last frame): every answer reveal shows the check on the right sign (UP HIGH, PLANTS, NO, NO, TUMBLE, GIRAFFE, TONGUE, SAD, TRUNK, YES, TONGUE, PULL); the branch bends on its words; no blue iris disc anywhere (every transition is a cut); the film ends on the logo with the whole cast.
- listen.py on the finished file: -15.4 LUFS, true peak -1.3 dB, no clicks, no silences, key C (fit .93), tempo heard 95.3; picture looked at (look/za_ep36_listen.png): the level dips for a fraction of a second where each main intro's music enters (12 s to about -47 dB, 346 s to about -58 dB), as in za_ep35 and the episodes before it. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep36.png looked at). Hashtags `#TheAnimatedZoo #Elephant #Giraffe #Savanna #KidsCartoon #KidsLearning` (hashtags.py --check OK; the line and its two fields were written into this build's own plan block by hand, because hashtags.py re-dumps the whole plan file). `upload_guard.py cartoon/za_ep36.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log).

## Final file
- cartoon/za_ep36.mp4: AV1 4K (3840x2160), 362.25 s, 86.1 MB; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 7 2026 3:30 PM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep36.jpg (TOO HIGH!: none of the title's words; the bunch of leaves above Tumble's stretched trunk), seconds 362.2.

## Defects found and fixed (before the first render)
- Stills r1: the bunch hung so low that the trunk looked as if it reached it: the branch is 30 higher and Tumble stands further left until the solution (T0 320), under the twig only then (TX 430). An answer sign lay on the bunch in three question shots (the camera is wider and higher there; the giraffe recap question moved to a board). The "rumble" squiggle on Tumble's side read as a crack: taken out (his body shakes instead). The food on the board overlapped Tumble's trunk. Words on Milo or Milo behind words in about ten shots; words pushed out of the frame by camera moves in four; MY TRUNK!, FOR MY FRIENDS! and the closing rhyme's words cut at the top; Milo inside Tumble's head at the water hole; the idea bulb above the frame; the board characters' feet below the frame.
- Stills m1 (the middle of every shot): Milo crossing in front of Tumble in the hook (he comes in from the right now); the GIGI name on her neck while she walks in (cued on "eats"); YOU TRIED! on Milo; Tumble's raised trunk on a word; LONG NECK cut at the right edge, then stacked on WINGS (two more rounds); in the tune shot Milo on Tumble's ear, PULL! on Gigi's nose, Tumble's trunk on Milo.
- Thumbnail r1: the bunch cut at the top and the words on the trunk; reframed.

## Defects found in render 1's frames (fixed in render 2)
- OFF WE GO! lay over Milo while he flew across the sandy trail (he waits at the right now and flies up a little).
- DOWN, DOWN! touched the right edge at the end of the push-in (moved left, smaller); PULL! lowered clear of the bent branch.
- REACH UP! lay on the branch while it bobbed down in the copy-me shot (words lower; Milo left out of that shot).

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only).
- Seen in the final frames and left: on the "tallest" board the caption's long first line reaches the feet of Gigi, Tumble and Milo for about 3 s (149-151 s); Tumble's raised trunk tip touches the NOT UP... sign for a moment (about 200 s); when the branch is bent the bunch hangs in front of Tumble's forehead rather than his mouth ("right in front of his nose"); in the hook the twig hangs to the right of his trunk tip, so a careful viewer sees it before he does.
- Gigi's long tongue is shown on the two boards only, not in the tree scenes.
- "Elephants can't jump" rests on one sentence beside a National Geographic video; no second source was read today.
- pace_check's SAME SHOT line (cuts and camera moves only) reads one stretch of 8.8 s; the gate (any visual change) passes.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
