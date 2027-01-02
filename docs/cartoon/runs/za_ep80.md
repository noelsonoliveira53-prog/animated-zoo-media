# za_ep80 "Who Is Knocking on the Jungle Tree?" (cartoon adventure, Jungle week: Mango, Milo and a pair of woodpeckers)

Claimed and built Jan 1 2027 about 10:00 PM - Jan 2 12:10 AM ET by the scheduled 7:23 PM adventure build, which started at 9:48 PM (https://claude.ai/code/session_014CFVfXZrt6Pcxv78exVKLv).
The container came with a full clone (4.1 GB .git); it was not cloned again: made sparse in place with the task's patterns. setup.sh ran, hyperframes@0.8.231 installed.
`upload_guard.py --next adventure` first printed no title; unfinished_first was za_ep79 (claimed by another session 46 minutes earlier: left alone). Five new themes written into docs/cartoon/build_plan.py (elephant's tiny cousin, this one, sandgrouse, turtle shell cleaners, dancing bee). `--audit` at the start: 0 failures.
strategy s179884284401: done. The stills and the finished frames of both story shots after the opening intro show the knocking trunk, the red crest and the flying chips big on screen; Mango says she wants to meet the visitor; the background is half a line of Milo's ("your old tree").

Slot: 2027-01-03 5:30 AM ET. File cartoon/za_ep80.mp4 (AV1, 3840x2160, 368.5 s, 87 MB). Thumbnail brand/zoo/thumb_za_ep80.jpg ("TAP TAP!"). Status: to_upload.

## The story (FLOW)
Frame one: chips fly and something red jumps out from behind the trunk. Goal: Mango wants to meet her first visitor who knocks. Obstacle 1 (it moves): each side she tiptoes to, the knocking is on the other; all she catches is her own tail. Obstacle 2 (too quiet): soft fingers only pat; the nut goes clonk, jumps out of her hand and bounces down into a heap of chips. Obstacle 3 (too high, too smooth): the bare top; Milo finds a dark round hole and the knocking stops. Low moment (sad, no crying). She hugs the tree and feels a tap in her fingers: INSIDE. Her own idea: somebody lives here, so she is the visitor; she knocks softly and waits. A woodpecker. Facts as she shows them. "Nobody was ever knocking at a door. They were making one!" Rhyme said by Mango, tune on instruments. Ending at sunset: Mango's own knock-knock joke ("Wood you like to be my neighbours?"), the callback.
Quiz (quiz.pick, 3 questions): CHIPS (left), WOODPECKER (right), TAIL (right).

## Facts
Read Jan 1 2027 about 10:10-10:20 PM ET through the session's page reader; quotes in the episode file's docstring: Missouri Department of Conservation (two pages), Texas Parks and Wildlife, National Wildlife Federation, Wonderopolis, Birdfact (Lineated woodpecker), University of the West Indies (PDF), EBSCO. The two Missouri pages, the Texas page and Wonderopolis came as stored copies. Wikipedia could not be read and is not used.
Not said on purpose: that woodpeckers slip round a trunk to hide (no page says it; in the story she only moves), how the head is protected, pecks a day, the tongue, the name "lineated". "Mama" and "Papa" differ by the red cheek and forehead (Birdfact, UWI).
The story's own: the nut, the tail round the trunk, feeling taps through the wood, three eggs in the picture (no number said).

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 844/844 words placed, cuts 56/56 on the half-beat, songs 7/7 on a beat, 0 suspect words, 0 lines from earlier episodes, 368.5 s with the two intros (about 338 s of its own).
- Stills (16:9): 4 moments of every shot over 5 s, 2 of the short ones, then again for the changed shots (four rounds).
- listen.py --episode before the render, picture looked at: no clicks, no silences, C major (fit .97), tempo 95.2 of 96. CLASH lines at 127.4, 307.4 and 317.4 s are the bed's own E over F; none in the tune (271.9-281.9 s). Words and pictures were changed after it, not the tune or the voice lines.
- Draft render (1080p): pace_check 0 stretches over 8 s but one of exactly 8.0 (the home board) and 7.8 (the tune): words added there. One frame every 2 s looked at.
- Render (4K, EXIT 0, about 48 min): --check4k 3840x2160; pace_check 0 over 8 s (longest 6.8 s); MARK yes; corner sheet looked at (sky, trunks, leaves, Milo's crest just under it once, board edges; no face or word under the mark); BOOKENDS yes at both ends; 155 frames looked at (start, middle, end of every shot, one of each intro shot; the three quiz reveals tick CHIPS, WOODPECKER, TAIL; rhyme and tune shots).
- listen.py on the 4K file, picture looked at: no silences, -15.3 LUFS, true peak -1.4 dB, no clipping.
- AV1 (EXIT 0): --check4k, MARK yes, BOOKENDS yes; 25 frames decoded from it looked at. review.py PASS (no spec or job: words, scene plan and variety not checked by it); contact sheet looked at. upload_guard.py: OK TO UPLOAD (its 24 h count read 0 of 20 from the commit log of a restarted main: the uploading run counts again). hashtags --check OK.
- Thumbnail looked at full size and at 168x94: the woodpecker on the trunk, chips flying, "TAP TAP!". First version cut the crest at the top: fixed.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("woodpecker", "clonk", "achoo", the joke "Wood you like") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new drawings: the woodpeckers, the old tree and its round door, the three picture boards.
- Frames were looked at three moments per shot on the final file, not every frame. No 9:16 stills: an adventure has no Shorts.
- docs/cartoon's bible pages were not opened; PLAYBOOK's Cartoon section was read in part.
- There is no knocking SOUND in the film: a sound effect over narration is not allowed and a new kind of sound goes to the owner first.

## Defects found (for docs/IMPROVE.md)
- (za_ep80) Big bird on a trunk at s .95: crest cut by the frame top in two fact shots; s .78 and a 900 wide camera hold it whole. FIXED.
- (za_ep80) Words on the clue (crest) and on Milo's head in the hook; the clue moved lower, words above it. FIXED.
- (za_ep80) A clipped head in a hole showed its neck hanging over the wood: the part of the clip outside the hole ends at the bill. FIXED.
- (za_ep80) Chips thrown from a bill flew back over the bird's face: throw them over the trunk. FIXED.
- (za_ep80) Arms up on the "monkey" rig hide behind her ears: use art_za_ep70's "monkey_up" for a stretch. FIXED.
- (za_ep80) docs/cartoon/build_plan.py stops at its own check on 'Are All Zebra Stripes the Same?' (thumbnail word SAME? is in the title), so plan.html is not rebuilt since that title was added. OPEN (the list itself works).
- LEFT: the iris transition's disc (old open engine defect); at about 0:59 LEFT! touches Mango's hair for a moment as she turns; in the quiz only Mango stands by the tree.
