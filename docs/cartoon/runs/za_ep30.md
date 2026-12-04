# za_ep30 "Can Clover Find the Hen's Eggs?" (cartoon adventure) - run note

Built Dec 4 2026, about 3:20 PM - 6:15 PM ET by the session's clock, by the scheduled 3:07 PM adventure build (https://claude.ai/code/session_014CFVfYGd5toqgFRhQqbY1N).
Slot: Dec 6 2026, 1:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Farm week, adventure 4. Status at the end: to_upload. Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a checkout already in place in /home/claude/animated-zoo-media (not sparse, clean, equal to origin/main, 45 GB free). It was used as it was (fetched, `--deepen=60` for the guard), not removed and cloned again; the free disk never went under 40 GB. cartoon/za_ep30.mp4 was added with `git add --sparse`.

## Story and facts
Clover (art2.lamb, voice af_bella as in za_ep16/18/20), Milo, and a new friend: Penny the hen (new kinds "hen" / "hen_sit", voice af_sarah). Penny has made a new nest, laid her eggs in it and hidden it very well; she tells Clover herself, as a game. Obstacle 1, the hay yard: something white in the hay is only a feather. Obstacle 2, the water trough: an old bucket on its side holds only a stripy sock. Obstacle 3, the barn: the soft round shape behind the big door is Coco the cat, having a nap (they let her sleep). Low moment: "I looked everywhere. Maybe the nest is too well hidden for me." (a little sad; Milo stays). Clover's own idea: her eyes did not find it, so she will use her ears; everybody is quiet, she hears a soft cluck, cluck (said by Milo, then played by instruments in its own tune shot), follows it behind the red barn into the tall grass and finds Penny sitting on her nest. Penny hops off for a little drink, Clover counts five eggs, Penny sits back on. Rhyme said by Clover, tune on instruments (three `~` tune shots in all). Nobody touches the eggs; nobody is hurt, lost, crying or trapped.
Facts read at the source today, Dec 4 about 3:30 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- Penn State Extension 4-H, How the chicken incubates eggs naturally: "the female bird selects the nest site and lays a clutch of eggs (usually 8 to 13 eggs), one egg per day."; "Once she has a clutch of eggs, she begins sitting on the egg full time, leaving only for food and water."; "When the hen sits on the eggs, she heats the eggs to 100°F to 101°F."
- Oklahoma Ag in the Classroom, Chickens and Eggs (background): "...so the hens will lay their eggs in places that are safe and protected."; "If the farmer didn't provide a nest, the hen would hide her own nest so carefully that the farmer might not be able to find it."; "Eggs hatch in 21 days."
- Britannica Kids, chicken: "The chicks hatch after 21 days."  Britannica, chicken: "...chicks hatch approximately 21 days later."  MSD Veterinary Manual: "the incubation period for chickens is 21 days".  Omlet: "The hen will then sit on the eggs for 21 days - only leaving the nest for short periods of time ... to get feed, drink".
Said on screen: a hen lays her eggs in a nest and can hide her nest so well that it is very hard to find; when a hen sits on her eggs, her warm body heats them; a hen sits on her eggs for twenty-one days, then the chicks hatch.
Not said: how many eggs a hen lays (the five eggs are the story's count-along; Penn State says a clutch is usually 8 to 13), that a hen clucks on her nest (no page read today says so: the cluck is the story), egg turning, anything about sheep, cats or roosters.

## New files
`studio/cartoon/episodes/za_ep30.py`, `studio/cartoon/art_za_ep30.py` (places "nook", "nook_gold"; kinds "hen", "hen_sit"; props nest_front, eggs, egg, tallgrass, feather, bucket, cat, door, chick, calendar, notes, cross, card, warm). No existing character, place or prop changed. No engine change.

## Checks done (and what they showed)
- Plan check: pass. 373.5 s file, own content about 343 s, 66 shots, 722/722 words placed, 65/65 cuts on the half-beat, 9/9 songs on a beat, longest stretch without change in the plan 5.2 s, 17 questions. Every question and copy-me shot ends on a pull-out at least 16% wider (the loop at the end of SHOTS).
- `listen.py --episode` before the render: key C, no click, no silence; CLASH lines only E4 over F2 (the bed's known colour) at 87, 117, 147, 227 and 257 s; none inside the three tune shots (201-206 s, 284-294 s, 337-342 s). Picture looked at.
- Stills: one at the end of every shot (round 1, 66 shots), all non-intro shots again after the fixes (round 2), a still in the MIDDLE of every non-intro shot (questions during the thinking time with both signs up), the changed shots (rounds 3 and 4). Sheets in studio/cartoon/out/za_ep30/look/.
- Render 1 (4K): 3840x2160, MARK yes, BOOKENDS yes, but pace_check --max 8 FAILED: 10.8 s at 5:46.8-5:57.5 (the goodbye and the like-and-subscribe shot: Milo alone on the flat sunset sky, the cut and the pull-out did not count as a change). Its frames were looked at in full (end of every shot, middles of the second half) before the second render: nothing else to fix.
- Render 2 (the like-and-subscribe shot moved in front of the red barn wall, pull-out 760 to 1150, two short flights): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.5 s); MARK yes, corner sheet looked at (barn door wood and sky under the mark, word corners near it, nothing that matters under it; the one all-blue tile is the engine's iris wipe into the closing intro); BOOKENDS yes.
- AV1 encode to `cartoon/za_ep30.mp4` (89 MB, 373.5 s, av1 + aac): --check4k 3840x2160, MARK yes, BOOKENDS yes. Frames of this final file looked at: the end of every shot (66) and the middle of every non-intro shot plus two more of each tune shot (64): every answer reveal shows the check on the right sign; words clear of faces and of the mark.
- listen.py on the final file: -15.5 LUFS, true peak -1.3 dB, no clicks, no silences, key C; picture looked at. listen.py measures, it does not hear: how the voices, the tunes and the pronunciation sound has not been judged by anyone.
- review.py PASS (contact sheet looked at).
- Thumbnail `brand/zoo/thumb_za_ep30.jpg`: Clover looking at the crate nest with five eggs behind the barn, "PEEK-A-BOO!" (none of the title's words; thumb.py's check passed). First version had the word on Clover's head and the eggs hidden behind the straw: recomposed. Looked at full size and at 168x94.
- Hashtags `#TheAnimatedZoo #Hen #Eggs #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep30.mp4`: OK TO UPLOAD; `--audit`: 0 failures.

## Defects found and fixed
- Plan: the aligner could not place a word in Clover's "…Maybe I can not find the nest." (af_bella, also with "I looked and looked"): line rewritten ("Maybe the nest is too well hidden for me."), 722/722.
- Stills r1: words cut by the top edge or on the watermark corner in nine shots (A NEST!, A CLUE!, THE WATER TROUGH, COCO THE CAT!, VERY STILL after a push-in, BEHIND THE BARN, A LITTLE DRINK, 21 DAYS, THE SUN GOES DOWN): moved to fy .2 or lower, the push-in made smaller.
- Stills r1-r3: Milo cut at the frame edge or under the mark's corner (Penny comes, the nest rhyme, the hooray tune), under the word WARM EGGS REST! in the tune shot, on the tap post in the peek-a-boo shot: moved.
- Stills r1: PENNY? on the caption; PUFF, PUFF! on Clover's legs; PEEK... under PENNY'S NEST!; music notes under A SOFT SOUND and FROM OVER THERE!; Clover cut at the left edge in "Penny on her nest": moved, camera widened.
- Stills r1: the eggs were almost hidden by the straw rim (raised), the bucket read as a long pipe (shorter, tapered), hen and chick small on three boards (bigger).
- Render 1: pace_check 10.8 s at the like-and-subscribe goodbye (see above). The fifth adventure to lose a render to an 8 s stretch; this time the last shot before the closing intro. For the next adventure: the like-and-subscribe shot gets a background with structure (a wall, trees), not a flat sky, and a flight.

## Not checked / open
- Nobody has heard the voices (Penny the hen's voice, af_sarah, is new in this role), the three tunes or the pronunciation (listen.py measures only).
- Penny's eye is shut in two end-of-shot frames (35.6 s, 41.0 s): those are the engine's blinks landing on the sampled frame; her eye is open in the frames before (33.4 s, 38.6 s). Not changed.
- The small blue-and-yellow dot in the middle of frames taken 0.3 s before an iris cut is the engine's iris wipe starting, the same in every episode. Not changed.
- No Short is made from an adventure (as for every adventure).
- The first-30-seconds retention test of the main intro is not part of this run.
- "egg" (one big egg) is used on the 21-days board only; "card"/"cross" only in the low-moment shot.
