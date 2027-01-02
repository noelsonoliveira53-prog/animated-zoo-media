# zc_ep60 "How Do Owls Fly Without a Sound?" (fact lesson + 3 Shorts, Night forest week: Hazel the hedgehog, her owl friend, Milo; built by FLOW)

Claimed and built Dec 22 2026, about 2:05-8:15 AM ET, by the scheduled 1:47 AM lesson build (https://claude.ai/code/session_014CFVfXjeW5aSwGThZhRx5U), claim commit bed9de7. Not uploaded: the daily run schedules it.

## Slots and titles
- `upload_guard.py --next lesson` gave zc_ep60, lesson Dec 25 2026 9:30 AM; Shorts Jan 17, 18, 19 2027 at 7:30 AM. "unfinished_first" was empty.
- Shorts: 1 "Why Can't You Hear an Owl Flying?" (band WHY CAN'T YOU / HEAR IT?), 2 "What Is Special About an Owl Feather?" (WHAT'S ON THIS / FEATHER?), 3 "How Does an Owl Hear a Tiny Mouse?" (WHO HEARS / THE MOUSE?).
- Setup: the container already held a checkout (not sparse, full working tree); used as it was. setup.sh and hyperframes 0.8.231 installed. 2 CPUs: lesson render about 75 min, each Short about 25 min.

## FLOW
- One night at the big old tree. Hook: the owl glides past the moon from frame one, "listen... nothing at all!"; Milo: my wings go whoosh. Part 1: Hazel wants to watch the owl fly and hear her wings (the goal); Milo flies in, whoosh, Hazel hears him from far; the owl lifts off: not one whoosh; board: most birds' flapping makes a sound, an owl flies almost silently; board: big wings for her body, slow glides, few flaps; Milo: but how so quiet? A soft feather floats down. Part 2: the feather in the moonlight; board: the little comb on the front edge; Milo's own feather is smooth; board: the soft fringe; board: soft like velvet, together they help quiet the air; Milo tries a quiet flight: still a whoosh; he glides: a tiny whoosh; Hazel hears a rustle by the old log. Part 3: a little mouse nibbling seeds; Milo: we keep still; the owl glides over the glade without a sound and hears every rustle; board: quiet flight helps an owl hear the little sounds of her food below while she flies; Milo: my whoosh would cover it; the mouse goes home into its log; the owl lands right behind Hazel, unheard (happy surprise); the owl blinks hello; Milo says the secret back; Hazel keeps the feather; back at the tree Milo lands with only a tiny whoosh (callback).
- Quiz: `quiz.pick("zc_ep60", BANK)` drew 3 of 5: how the feather feels (SOFT, right), what the owl heard (A MOUSE, left), Milo's wings (WHOOSH, left; the draw's side rule kept them from all being on one side).
- Main intro after the hook and as the last four shots; SUBSCRIBE_LINE right before the closing intro; no "Bye-bye"; `"beat": True`. No tune shot in this episode.
- Voices: Milo af_heart, Hazel as in zc_ep55 (af_sky). The owl has no voice (as in za_ep40, zc_ep41). The mouse has no voice.
- Nothing hunts or catches on screen: the mouse finishes its seeds and goes home; hunting and prey not hearing the owl were read but not said.

## Facts (read at the source today, about 2:25 AM ET, by the session's page reader; verbatim quotes in the episode docstring; most pages were stored copies dated Dec 17-21 2026)
Audubon (The Silent Flight of Owls, Explained); Alaska Department of Fish and Game (Some Special Owl Features); HowStuffWorks (Owls' Feathers and Wing Structure); PBS NewsHour / Knowable (Owls' silent flight inspires quieter technology); University of Cambridge (The owl and the wind turbine); The MIT Press Reader (The Genius of the Barn Owl's Feathers).
- Cambridge says the comb may serve diving and take-off rather than silence, PBS says owls do flap: so the script says the comb, the fringe and the velvet together HELP quiet the air, and the owl flies "with only a few flaps".
- Not from a source, story only: the feather floating down (no claim about moulting), Milo's smooth feather, the mouse and its log.

## New art (art_zc_ep60.py; nothing existing redrawn, no engine change)
Kind "owl_fly" (the za_ep40 owl with spread wings, fringed back edges, a little comb on the front edges); props feather, bluefeather, whoosh, mouse, logdoor; boards whooshboard, featherboard, bigwingboard, hearboard; owl_thumb. The owner has not seen the new drawings.

## Checks
- Plan check: passes; 364.6 s with the intros (own content about 335 s), 834/834 words placed, 57/57 cuts on the half-beat, no suspect word, 0 lines copied from earlier episodes. Parts 84.1 / 84.1 / 89.7 s; Shorts 88.8 / 88.5 / 93.7 s.
- `listen.py --episode` before the render: no clicks, no silences, C major (fit .96), 95 bpm, no CLASH line; picture looked at. (No tune shot in this episode.)
- Stills: 16:9 every shot three rounds plus targeted re-looks; 9:16 every shot of the three Shorts two rounds plus targeted re-looks. Fixed before the render: board rings did not show (a double dash in the selector); the feather prop sat on Hazel's face in five shots; WHOOSH! on Milo's face; owl wing tips cut by the frame in the hook and the take-off; Hazel and the mouse cut at the frame bottom (cam2 too high) in three shots; the owl half hidden behind Hazel when she lands; 9:16: owl, Milo and Hazel cut at the edges in eight shots, words stacked on one spot, SMOOTH on Milo's crest, NO SOUND on Milo's face.
- First lesson render: pace_check failed once (4:26-4:34.8, 8.8 s, Milo's recap shot: its small words were not seen as a change). Fixed (bigger words, a third word) and the lesson rendered again; the hook's LOOK! (which sat on the owl in the first file's frames) was moved in the same re-render. Short 3 failed pace_check three times in its first render (small moving owl in a wide 9:16 view): 9:16 cameras and word sizes changed, rendered again. Short 2 rendered again to move "a tiny whoosh" off Milo's face in 9:16. Short 3 a third time so the landing owl is not cut at the 9:16 edge.
- Lesson (second render): 4K yes, pace 0 stretches over 8 s (longest 6.8 s), MARK yes, corner sheet looked at, BOOKENDS yes at both ends, 116 frames looked at (middle and end of every shot, the three quiz reveals with the check on the right sign), listen.py: no clicks, no silences, -15.4 LUFS, true peak -1.2 dB, picture looked at.
- Final file `cartoon/zc_ep60.mp4` (AV1 + AAC, 364.6 s, 87 MB): 4K yes, pace 0 over 8 s, MARK yes, BOOKENDS yes, listen.py the same, 116 decoded frames looked at.
- Shorts (2160x3840, into cartoon/ as rendered, compared byte for byte): 4K yes, pace 0 over 8 s (longest 6.5 / 6.5 / 7.2 s), MARK yes, corner sheets looked at, 28 frames each (middle and end of every shot) looked at, listen.py: no clicks, no silences, -15.0 / -15.1 / -14.9 LUFS, true peak about -1.4 dB, pictures looked at.
- review.py PASS on all four, contact sheets looked at. `upload_guard.py`: OK TO UPLOAD for all four.
- Thumbnails looked at: SHHH! (also at 168x94), NOT A PEEP!, A COMB?!, RUSTLE!. Short 2 and 3 thumbnails were redrawn once (the feather and the owl were cut by the frame).
- Hashtags: #TheAnimatedZoo #Owl #NightAnimals #AnimalFacts #KidsLearning (+ #Shorts).

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened to the voices or the music.
- Frames were looked at two moments per shot, not every frame. PLAYBOOK.md's Cartoon notes and docs/IMPROVE.md were not read end to end in this run (CLAUDE.md, docs/CARTOON_RUN.md, quiz.py and the zc_ep59 run note were).
- The youtube-network-channels skill was not loaded in this run.

## Defects for docs/IMPROVE.md (the daily run folds them in)
- (zc_ep60) LEFT, engine (already OPEN): the iris disc shows as a full blue circle with a yellow middle on the last frames before an iris cut (seen in the lesson and in Shorts 2 and 3).
- (zc_ep60) LEFT: Milo passes under the watermark corner for a moment as he flies in (about 0:45 of the lesson). Wide night shots: the caption crosses Hazel's feet when she stands near the middle.
- (zc_ep60) The board ring helper was given names with a leading dash, so `#{p}fb--pcomb` matched nothing and no ring showed (plan check cannot see it). FIXED.
- (zc_ep60) process: pace_check misses small words (size .55 or less) and small moving actors in wide 9:16 views; a 9-s close shot with only small words failed. Make words in a long close shot at least .7, and give wide 9:16 shots a pcam2 push.
- (zc_ep60) process: in 9:16 the S helper clamps a word's y to .3 or more, so words placed higher stack on one spot.
