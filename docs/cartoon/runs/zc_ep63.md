# zc_ep63 "Why Do Walruses Have Long Tusks?" (fact lesson + 3 Shorts, Arctic week: Poppy, Milo, a big walrus, a little walrus and a herd; built by FLOW)

Claimed and built Dec 23 2026, about 1:55 PM - evening ET, by the scheduled 1:17 PM lesson build (https://claude.ai/code/session_014CFVfVCD6HhYvnAwtyhQg9), claim commit 76a939a. Not uploaded: the daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson`: zc_ep63, lesson Dec 26 2026 5:30 PM; Shorts Jan 20, 21, 22 2027 at 7:30 AM. "unfinished_first" was empty.
- Shorts: 1 "How Does a Walrus Climb Out of the Sea?" (HOW DOES IT / CLIMB OUT?), 2 "How Does a Walrus Find Food in the Dark?" (HOW DOES IT / FIND FOOD?), 3 "Do Girl Walruses Have Tusks?" (DO GIRLS HAVE / TUSKS?).
- Setup: the container held a full (not sparse) checkout, used as it was (9.5 GB free at the start, 7.6 GB at the lowest). setup.sh run (setup ok); hyperframes 0.8.231 installed with npm. 2 CPUs: lesson render about 45 min, each Short about 13 min.

## FLOW
- One day at the edge of the Arctic sea ice. Hook: two long tusks hook onto the edge of the ice, a whiskery head comes up (heave-ho); Milo's name; main intro. Part 1 (the morning): Poppy pads across the snow to the edge; she wants to meet whoever owns the tusks (the goal); the tusks hook on, the walrus climbs out with them (board: hook on and pull); Poppy: what are they made of? Milo: long teeth that keep growing; the walrus rests on the sea ice; Poppy asks it to play, but it wriggles back into the sea: where is it going? Part 2 (a problem of the dark): Poppy peeks into the dark water; how can it find food? Milo: lots of stiff whiskers; board: sensitive whiskers feel and find food; the snout along the bottom (board, closer); Poppy lies still and waits; clack, the tusks again, it climbs out beside Poppy; Milo welcomes it back; two SMALL tusks hook on. Part 3 (who, then evening): the big walrus makes room and a little walrus climbs out; boy or girl? board: girl and boy walruses both have tusks; the little one copies the big one; walruses like to be together; at sunset more climb out and rest close in a herd; Poppy asks to rest near them, lies still (callback to part 2), new friends; Milo's answer; Poppy's thank-you (heave-ho callback); good night.
- Quiz: `quiz.pick("zc_ep63", BANK)` drew 2 of 5: do girl walruses have tusks (YES, right sign on the right), how does a walrus find food on the dark sea floor (WHISKERS, right sign on the left).
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`. No tune shot. Voices: Milo af_heart, Poppy as in za_ep49. The walruses have no voice.

## Facts (read at the source today, about 2:15 PM ET by the session's page reader; verbatim quotes in the episode docstring)
PBS Nature Walrus Fact Sheet (stored copy Dec 18 2026); National Geographic Walrus (stored copy Dec 21); National Geographic Kids Walrus (stored copy Dec 20); SeaWorld Walrus (live); WWF-Canada Ten wildest facts (live); Ocean Conservancy 10 Things (live); Defenders of Wildlife huddle of walrus facts (live). A first read of the URLs copied from za_ep49's docstring was refused by the page reader (no provenance); the pages were found again by a web search and read.
- Read but not said: lengths (3 feet), defense, how many whiskers, what the food is, how long calves stay with their mothers (the pages disagree: two or five years).

## Art
No new drawing and no engine change: the walrus, ice lip, hooked tusks and the three boards are art_za_ep49's; places iceedge / iceedge_eve (art_za_ep34) and arctic (art2); Poppy is art2 "bear" / art_za_ep10 "bear_belly". New in this episode only as placement: a little walrus (the same walrus at scale .36-.42) and a herd of three in a row.

## Checks
- Plan check passes: 356.4 s (about 326 s of own content), 812/812 words placed, all cuts on the half-beat, no suspect word, 0 lines copied from the 8 episodes before, no FLOW fail. Parts 86.9 / 85.9 / 87.2 s; Shorts 93.1 / 92.0 / 94.0 s. (First plan: 283 s of own content, 5 places, parts 76-69 s, one stretch over 6 s, one unplaced word: lines lengthened, two shots added per part, the snowy shore added as the 6th place, the hook line reworded because its last "heave-ho!" did not align.)
- `listen.py --episode` before the render: no clicks, no silences, C major (fit .95), 95 bpm; CLASH B4 + C6 0.26 s at 303.4 s and E4 + F2 0.43 s at 317.4 s, both inside quiz questions (the bed and the quiz sounds, not a tune; no tune shot besides the intros). Picture looked at.
- Stills: 16:9 every shot in three full rounds plus targeted re-looks; 9:16 every shot of the three Shorts in two full rounds plus targeted re-looks. Fixed before the render: the rising walrus's head cut at the top (hook, bubble, clack shots: wider camera); THE ARCTIC on Milo; Milo out of frame / under the watermark in the long-teeth close-up; A REST on Milo; the herd overlapping Poppy's face and cut at the frame (positions and cameras moved twice); the little walrus inside the big one; in 9:16: WHO? / FOOD? / CLEVER! / BOY OR GIRL? / LUNCH? on faces, walruses and Poppy cut at the edges of many shots (heave-ho, rest, splash, peek, waiting, small tusks, the little walrus, the herd), BUBBLES! on Milo.
- Lesson render 1: pace_check failed (Milo's welcome-back close-up 8.5 s with no visual change) and the iris disc showed over the picture before two iris cuts; render 1 was not used. Fixed with a push-in, more moves and two more words on that shot, and every `trans="iris"` changed to a cut. Render 2: 4K yes, pace 0 stretches over 8 s (longest 8.0 s), MARK yes, corner sheet looked at (only sky, clouds, boards; Milo's crest passes under it for a moment in the intro), BOOKENDS yes at both ends, frames looked at (middle and end of every shot, both quiz reveals with the check on the right sign: YES on the right, WHISKERS on the left; no iris disc), listen.py: no clicks, no silences, -15.4 LUFS, true peak -1.4 dB, picture looked at.
- Final file `cartoon/zc_ep63.mp4` (AV1 + AAC, 356.5 s, 85 MB): 4K yes, pace 0 over 8 s, MARK yes, BOOKENDS yes, listen.py the same numbers, decoded frames (middle and end of every shot) looked at.
- Shorts (2160x3840, into cartoon/ as rendered, compared byte for byte): 4K yes, pace 0 over 8 s (longest 5.5 / 6.8 / 7.2 s), MARK yes, corner sheets looked at, frames (middle and end of every shot) looked at, listen.py: no clicks, no silences, -15.1 / -14.9 / -14.9 LUFS, true peak -1.4 / -1.5 / -1.5 dB, pictures looked at.
- review.py PASS on all four, contact sheets looked at. `upload_guard.py`: OK TO UPLOAD for all four.
- Thumbnails looked at: HOOK ON! (Poppy and the walrus with its tusks; also at 168x94; redrawn twice: the first was the same picture as za_ep49's thumbnail, the second had Poppy's nose touching the walrus), UP WE GO! (the hooked tusks), WHISKERS! (the whisker board), BOTH! (a big and a little walrus; redrawn once, the big one was cut at the left). thumb.py: none of the title's words.
- Hashtags: #TheAnimatedZoo #Walrus #ArcticAnimals #AnimalFacts #KidsLearning (+ #Shorts).
- No "AI", no "subscribe", no '<' '>' in titles or descriptions.

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music.
- Frames were looked at two moments per shot, not every frame.
- PLAYBOOK.md's Cartoon notes and the youtube-network-channels skill were not read end to end in this run (CLAUDE.md, docs/CARTOON_RUN.md, quiz.py, zc_ep62's run note and docs/IMPROVE.md's iris entries were).

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep63) engine, OPEN (as logged): the iris disc shows over the picture before an iris cut (render 1, before part 2 and before the evening herd). This build used cuts only; FLOW's "iris into a new place" is not in this episode.
- (zc_ep63) process: a Milo close-up of 8+ s with only hops fails pace_check (render 1 lost, about 45 min); give every close-up over 7 s a cam2 push-in and a word in its middle.
- (zc_ep63) process: the page reader refuses URLs copied from a repo file (no provenance); search first, then read the result URLs.
- (zc_ep63) LEFT: in Short 1 "Milo flies close for a look" Milo is outside the 9:16 view; the herd's three walruses overlap each other (a huddle, one in front of the other); Short 3's thumbnail: the little walrus's tail touches the right edge.
