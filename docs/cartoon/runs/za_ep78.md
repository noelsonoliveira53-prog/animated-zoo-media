# za_ep78 "Who Has the Shaggiest Coat in the Snow?" (cartoon adventure, Arctic week: Poppy, Milo, three musk oxen and a calf)

Claimed and built Jan 1 2027, about 4:50 PM - 7:10 PM ET, by the adventure build (https://claude.ai/code/session_014CFVfXfL3rnzDeXjcPyVfy), run by hand that day.
The container came with a full shallow clone (27 GB .git, not sparse); it was not cloned again: the checkout was made sparse in place with the task's patterns (30 GB free). setup.sh ran, hyperframes@0.8.231 installed.
`upload_guard.py --next adventure`: unfinished_first empty; this title and slot. First build after the stop of Dec 24 - Jan 1. NOT run: `upload_guard.py --audit` (the daily run does it; this build uploads nothing).

Slot: 2027-01-02 1:30 PM ET. File cartoon/za_ep78.mp4 (AV1, 3840x2160, 383.5 s, 92 MB). Thumbnail brand/zoo/thumb_za_ep78.jpg ("SO FLUFFY!"). Status: to_upload.

## The story (FLOW)
Frame one: a big musk ox swishing her long hair in falling snow. Goal: a soft brown tuft floats down on Poppy's nose (achoo!); somebody is losing a coat and will be chilly, so she wants to give it back. Obstacle 1 (too quick): the wind takes the pile over the hill; Milo saves one tuft. Obstacle 2 (no trail): the new snow is deep and has covered every footprint. Obstacle 3 (nobody to ask): three big brown shapes on the tundra say nothing; only rocks. Low moment beside the biggest rock (sad, no crying). Milo: no wind here, and this rock is warm. Poppy's own idea: stop looking with her eyes, use her nose. Sniff, sniff: the rock! It opens one eye, the snow slides off: a musk ox. Facts as they are shown. Ending: a bed lined with wool, and one last tuft lands on Poppy's nose (callback: achoo).
Poppy SAYS the rhyme, then the tune on instruments. The oxen and the calf have no voice and no sound effect.
Quiz (quiz.pick, 2 questions): WOOL (right sign on the right), HUDDLE (left).

## Facts
Read at the source Jan 1 2027 about 5:20-5:40 PM ET through the session's page reader (quotes in the episode file's docstring): National Park Service (Gates of the Arctic; Bering Land Bridge), University of Alaska Fairbanks (What is Qiviut?), National Geographic (Musk ox), Animal Diversity Web, Hinterland Who's Who (PDF), Alaska Department of Fish and Game (PDF and species page; the end of the species page only as a summary), PBS Nature, Yukon.ca, Oceanwide Expeditions; polar bear smell: SeaWorld, Burke Museum, National Geographic Kids, Active Wild.
Said: long hair nearly to the ground; no other animal in North America has fur this long (NPS, HWW); a second short woolly coat under it; the long hair keeps out wind and snow (UAF); the old wool is let go every spring; about eight times warmer than sheep's wool (NPS, HWW, ADW); they huddle in the cold wind (NPS: a photo caption, "Muskoxen huddle together in the cold and snow."; the only page that says it so directly); a calf keeps warm under his mama's long hair next to her belly (ADW); a polar bear has a wonderful sense of smell; the open tundra.
Not said on purpose: the word qiviut (nobody can check the voice), digging with the hooves and the month of the shedding (the pages disagree: HWW says midsummer), predators. "Cousins of sheep and goats" was written and cut for length (398 s).
The story's own: snow settling on musk oxen until they look like rocks, sheltering a bear cub, the bed of wool.

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 892/892 words placed, cuts 58/58 on the half-beat, songs 7/7 on a beat, 0 suspect words, 0 lines from earlier episodes, 383.5 s with the two intros (about 353 s of its own). First run: 398 s, two shots cut.
- Stills (16:9), out/za_ep78/look: r1 (3 moments of every shot), r2 (4 moments of every shot), r3 (changed shots). Fixed after looking: see Defects.
- listen.py --episode before the render, picture looked at: no clicks, no silences, C major (fit .97), tempo 95.1 of 96. CLASH at 357.4 and 357.8 s (the bed's own E4 over F2, in the goodbye); none in the tune (about 279-289 s). Run on the second plan; afterwards only one caption line got a word shorter and pictures moved, the tune was not changed.
- Draft render (1080p): pace_check 0 stretches over 8 s (longest 7.2 s); one frame every 2 s looked at (192 frames).
- Render (4K, EXIT 0, about 50 min): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.2 s; SAME SHOT 27%, informational); MARK yes; corner sheet looked at (sky, sun, clouds, snow, a board's edge, Milo's crest beside it; no face or word under the mark); BOOKENDS yes at both ends; 163 frames of the 4K file looked at (start, middle and end of every shot, each intro shot, both quiz reveals: WOOL and HUDDLE ticked), rhyme and tune shots included.
- listen.py on the 4K file, picture looked at: no clicks, no silences, -15.3 LUFS, true peak -1.4 dB, no clipping, C major (fit .95). One BETWEEN NOTES line at 111.7 s lies inside a spoken line.
- AV1 encode (EXIT 0, 383.5 s, 92 MB): --check4k 3840x2160, MARK yes, BOOKENDS yes; 24 frames decoded from the AV1 file itself looked at (look/av1_0.jpg). review.py PASS (no spec or job to check words, scene plan and variety against); contact sheet studio/zoo3d/finished/review_za_ep78.png looked at. upload_guard.py: OK TO UPLOAD (0 of 20 uploads in the last 24 h by the commit log).
- Thumbnail looked at full size and at 168x94: one big musk ox, "SO FLUFFY!" (none of the title's words). The first version had the word on her face: fixed.
- hashtags.py --check OK: #TheAnimatedZoo #MuskOx #ArcticAnimals #PolarBear #KidsCartoon #KidsLearning.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("musk oxen", "tundra", "achoo", "flump") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new drawings: the musk ox, the calf, the snowy rock, the wool, the two picture boards, the tundra.
- Frames were looked at three moments per shot on the final file (one every 2 s on the draft), not every frame. No 9:16 stills: an adventure has no Shorts.
- Read of docs: CLAUDE.md, docs/CARTOON_RUN.md, quiz.py, PLAYBOOK's "Cartoon pipeline" section, the newest entries of docs/IMPROVE.md, the notes of za_ep73 and za_ep77 and their episodes. docs/cartoon's bible pages (findings / bible / plan .html) were not opened.

## Defects found (for docs/IMPROVE.md)
- (za_ep78) The musk ox covered in snow was first drawn with its hair locks showing and looked like a log cabin: an animal that must pass for a rock needs its own smooth rock shape over it, faded away at the reveal. FIXED.
- (za_ep78) Two words on one spot stacked (CLOSE / THE ROCK, WIGGLE / PEEKABOO, the tune's words): the episode's S() now takes hold={"WORD": seconds}. FIXED.
- (za_ep78) Words on the big animal's body and face in centred cameras: for a wide animal put it right of centre and the words in the free third at the left. FIXED.
- (za_ep78) A "fromto" draws its start state from the first frame: the closed eye showed as a white line on the rock before it opened (start at opacity 0). FIXED. A cue on "long" fired on the first "long" ("w:long!:2"). FIXED.
- (za_ep78) The drift prop (art_za_ep51.bank) ended inside the picture; a drift over the whole width is now art_za_ep78.deep. FIXED. A background twig grew out of Poppy's ear: twig taken out. FIXED.
- LEFT: the iris transition's disc (old open engine defect); at 1:37 Poppy's hop in the deep snow shows the tops of her legs for a moment; MY NOSE! touches a background twig (2:36); the third musk ox stands at the right edge in the wide views.
