# za_ep79 "Who Is Building a Wall Across the Stream?" (cartoon adventure, Night forest week: Hazel, Milo and a beaver)

Claimed and built Jan 1 2027, about 9:05 PM - Jan 2, 12:15 AM ET, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfWdUuHMTqPjVAJGtcA; it fired at 9:00 PM ET).
The container came with main already checked out (8.4 GB, not sparse, plenty of disk); it was used as it was, not cloned again. setup.sh ran, hyperframes@0.8.231 installed.
`upload_guard.py --next adventure`: unfinished_first empty; this title and slot. NOT run: `upload_guard.py --audit` (the daily run does it; this build uploads nothing).

Slot: 2027-01-02 3:30 PM ET. File cartoon/za_ep79.mp4 (AV1, 3840x2160, 387.9 s, 92 MB). Thumbnail brand/zoo/thumb_za_ep79.jpg ("CHOMP CHOMP!"). Status: to_upload.

strategy s179884284401: done. The first THREE story shots after the opening intro stay on the dam at night, the beaver big on screen with the stick in its teeth, still chewing, while Hazel reacts to its orange teeth and says what she wants (her stepping stones are gone, her leaf pile is on the other side, how does she get across?). Seen in the stills and in frames of the finished file. The background (the stream was a puddle yesterday) is one spoken line in the hook.

## The story (FLOW)
Frame one: the beaver on its wall, a stick in its teeth. Obstacle 1 (out of reach): it is shy, slaps its tail and dives; the pond is wide and too deep for little legs; only a messy heap of sticks in the middle. Obstacle 2 (wrong time): in the sunshine nobody builds; a stump chewed to a point; Hazel, a night animal, falls asleep. Obstacle 3 (her own doing): she pulls out one stick to make a little door, and the water runs out through the hole. Low moment: she spoiled somebody's work (sad, no crying), leaves wash out of the hole. Her own idea: if her roof had a hole she would come running, so be quiet and let the water do the calling. The beaver comes; Hazel says sorry and gives the stick back; they mend the dam. Facts as they are shown, the lodge cut open with the kits. Hazel SAYS the rhyme, then the tune on instruments. Ending: the dam goes from bank to bank, so it is her bridge to the leaf pile (callback); Milo's own wall, three twigs tall, and a ladybug. The beaver has no voice and no sound effect of its own.
Quiz (quiz.pick, 3 questions): FRONT PAWS (right sign on the left), A DAM (right), NIGHT (left).
Changed from the premise: what lies across the water is a leaf pile, not food (no page read today says hedgehogs eat berries); "pats on mud" is done with the front paws; the pulled stick and the apology are new.

## Facts
Read at the source Jan 1 2027 about 9:10-9:30 PM ET through the session's page reader (stored copies of the pages; quotes in the episode file's docstring): Smithsonian's National Zoo (two pages), National Park Service (Acadia, Rocky Mountain, Katahdin Woods and Waters, Gates of the Arctic; Prince William Forest also read), Missouri Department of Conservation, BioKIDS, National Geographic (Hedgehog).
Said: big orange front teeth that never stop growing; sticks in the teeth, mud in the front paws; most busy at night; running water brings a beaver to fix its dam (only the Missouri page says it so directly); the flat tail steers; a tail slap means "careful" (the pages: danger); the door of the home is under the water, warm and dry inside; the family lives together, the babies are kits; ducks, herons and little fish move in; hedgehogs sleep in the day.
Not said on purpose: that a beaver pats mud with its tail (no page says so); predators; iron; frogs.
The story's own: a beaver that lets a hedgehog help, walking over the dam, the leaf pile, Milo's wall.

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 915/915 words placed, all cuts on the half-beat, songs 7/7 on a beat, 0 suspect words, 0 lines from earlier episodes, 387.9 s with the two intros (about 357 s of its own). First run: 412 s, a shot and several sentences cut.
- Stills (16:9), out/za_ep79/look: r1 (2 moments of every shot), r2 (4 moments of every shot, after about 30 fixes), r3 (changed shots).
- listen.py --episode before the render, picture looked at (first plan; run again after the last change, lines read): no clicks, no silences, C major (fit .97), tempo 95.1 of 96. CLASH lines: E4 over F, the lesson bed's known one, at 247, 297, 317, 327, 337 and 347 s; none in the tune (280.6-290.6 s).
- Draft render (1080p): pace_check 1 stretch of 10.5 s (Hazel's "how do I get across" shot): cut in two cameras. One frame every 2 s looked at.
- Render (4K, EXIT 0, about 65 min): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.5 s; SAME SHOT 21%, informational); MARK yes (one sample at 194 s fell on an iris wipe); corner sheet looked at; BOOKENDS yes at both ends; 164 frames of the 4K file looked at (start, middle and end of every shot, each intro shot), all three quiz reveals tick the right sign, the rhyme and tune shots.
- listen.py on the 4K file, picture looked at: no clicks, no silences, -15.3 LUFS, true peak -1.4 dB, no clipping, C major (fit .98). The level dip at about 13 s is the opening intro's join (old open engine defect).
- AV1 encode (EXIT 0, 387.9 s, 92 MB): --check4k 3840x2160, MARK yes, BOOKENDS yes; 24 frames decoded from it looked at. review.py PASS (no spec or job to check words, scene plan and variety against); contact sheet looked at. upload_guard.py: OK TO UPLOAD (its 24-hour count reads 0 in this shallow clone: the daily run counts again).
- Thumbnail looked at full size and at 168x94. hashtags.py --check OK.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("beaver", "dam", "trickle", "kit") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new drawings: the beaver (on land, swimming, under water), the dam, the pond, the cut-open lodge, the stump, the ducks and the heron.
- Frames were looked at three moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- docs/cartoon's bible pages (html) were not opened; of PLAYBOOK.md the "Cartoon pipeline" section, of docs/IMPROVE.md the newest entries.

## Defects found (for docs/IMPROVE.md)
- (za_ep79) A cue on "and..." fired on the first "and" ("w:and:4" is right): ZZZZZ! stood on STILL WAITING. FIXED.
- (za_ep79) Milo beside a close-up of small Hazel ended cut at the frame top or under the watermark in six shots: leave him out of close shots, or put him right of her and low. FIXED.
- (za_ep79) The mud ball was drawn behind the beaver's dark paws and could not be seen: in front of the paws and lighter. FIXED.
- (za_ep79) A shot with only chewing and two words stood still for 10.5 s (the plan check passed it, pace_check on the draft did not). FIXED.
- (za_ep79) process: listen.py on a 4K file while the AV1 encode runs takes more than 8 GB together: the encode was killed (EXIT 137, 2 minutes lost). Run them one after the other. The first `tmux new-session` of a shell call can hold the call open: send its output to /dev/null.
- LEFT: the iris transition's disc (old open engine defect); Milo enters from the frame top, near the mark, for a moment at 2:50; his crest touches the frame top on his last hop at 1:58; the FRONT PAWS sign touches the thinking dots.
- (za_ep79) LEFT: at 1:53 Hazel's eye is open for one single frame (1/24 s) after the cut, because `("asleep", 0.02, who)` is a tl.set 0.02 s after the cut. Next time `("asleep", 0, who)`. Found on review.py's contact sheet.
