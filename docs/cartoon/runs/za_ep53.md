# za_ep53 "Who Is Zooming Across the Savanna?" (cartoon adventure, Savanna week: Tumble the baby elephant and a cheetah) - run note

Built Dec 13 2026, about 9:05 - 11:15 AM ET by the session's clock, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfWw6oSM47xCjuh5TPr; the task started about 20 minutes late).
Slot: Dec 15 2026, 1:30 PM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a FULL clone already in /home/claude/animated-zoo-media (16 GB .git, clean, up to date). The claim was committed and pushed from it (0bceb3a), then it was deleted (nothing uncommitted) and the light sparse clone was made exactly as the task writes it, plus `/cartoon/zintro.mp4`. setup.sh ran (setup ok); hyperframes 0.8.231 and the Python packages were already there. 2 CPU cores (the 4K render took about 46 min).

## The claim
`upload_guard.py --next adventure`: unfinished_first empty; title "Who Is Zooming Across the Savanna?", za_ep53, Dec 15 1:30 PM (Savanna week). Claimed in commit 0bceb3a (plan entry in_production).

## Story and facts
Model: za_ep52 (S(), _feet(), the hook score, the tune) and za_ep47 / za_ep41 (Tumble, the savanna places, the giraffe). A yellow, spotty blur zooms across the savanna from the first frame. Guesses: the wind (Milo's; not yellow, no spots, we cannot even see it), the giraffe at the big tree (Tumble's; busy eating leaves, very tall, the blur was low), the zebras at the water hole (stripes, not spots). Low moment: Tumble a little sad, Milo stays. Tumble's own idea: it is sunny and hot, maybe the fast friend wants shade too, so he waits under the big tree, quiet and still. The blur comes and stops in the shade: a cheetah. Spots, long tail, black lines from its eyes to its mouth, the tail helps it turn; Milo: after a fast run a cheetah needs a long rest. Three fact boards with questions, copy-me moves on the spot (run on the spot, sway like the grass, be still, swish your arm and turn round), the rhyme said by Tumble, the tune on instruments (za_ep52's checked notes), two recap questions (wait or run; spots or stripes), closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Nobody is hurt, lost, crying or trapped; the cheetah chases nothing and nobody chases or touches it.

Facts read at the source today, about 9:15-9:20 AM ET, by the session's page reader (quotes, each under 125 characters, in the episode docstring): Smithsonian's National Zoo (live), National Geographic Kids (live), San Diego Zoo Wildlife Alliance (live), SeaWorld (live); National Geographic, PBS Nature and Live Science came from the reader's stored copies (not named in the description).
Said on screen: a cheetah is the fastest runner of all the animals on land [SNZ, NGK, SDZ]; black lines on its face from its eyes down to its mouth [SNZ, NGK]; its long tail helps it turn when it runs fast [SNZ, SDZ, SW]. Said by Milo: lots of black spots [SNZ, SW, NGK]; after a fast run it needs a long rest [SDZ, NGK]. Recap: spots, not stripes [SNZ].
NOT said: speed figures (60, 65, 70 mph on the pages), what the tear marks are for (the pages say "may" / "thought to"), hunting or food, roaring or purring, where in Africa, that cheetahs seek shade on purpose (Tumble's idea only).
No next Savanna-week title is left in build_plan.py, so the goodbye says only "See you on the next adventure" (the Dec 10 IMPROVE idea could not be applied, as in za_ep47-52).

## New files
`studio/cartoon/episodes/za_ep53.py`, `studio/cartoon/art_za_ep53.py` (rig "cheetah"; props blur / blur_l, grasswind, speedboard, faceboard, turnboard, cheetah_thumb), `studio/cartoon/score_za_ep53.py` (copy of score_za_ep52, same checked tune). Places and characters reused as they are: art2 savanna, art_za_ep21 acacia / waterhole, art_za_ep47 tallgrass, art_zc_ep11 giraffe and zebras, art_za_ep13 think_bulb, zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep53.jpg` (SO SPEEDY!).

## Checks done (and what they showed)
- Plan check: pass (one fail in the first run: the sway copy-me shot had no visual change for 6.8 s; hops and YOUR TURN! added). 373.5 s (two intros 30.7 s; own content about 343 s), 719/719 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, 15 questions; main intro at 13.1 s and 357.5 s.
- `listen.py --episode za_ep53` before the render: key C (fit .96), no click, no silence, tempo heard 95.3; CLASH lines only the bed's known E4 over F2/F4 (107.4, 127.4, 177.4, 197.4, 247.4, 257.4, 267.4 s); none in the hook (0-13.1 s) or the tune shots (291.9-301.9, 336.3-341.3 s). Picture looked at (studio/listen/out/za_ep53_music_stem_listen.png). Later fixes were picture only; not re-run.
- Stills (16:9; no Short is made from an adventure), all looked at (out/za_ep53/look/): end of every shot r1-r3, start (+0.25 s) and middle of every non-intro shot, fix rounds f1-f2.
- Render 1 of 1 (4K, tmux, about 9:33-10:20 AM ET): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.2 s; SAME SHOT 5 stretches over 8 s, longest 23.2 s, cuts and camera moves only); MARK yes; BOOKENDS yes (beginning and end). Corner sheet (look/corner_render1.jpg) looked at: sky, tree crowns, a trunk, answer-sign corners; no word or face under the mark.
- 122 frames of render 1 looked at (look/fin1_00-05.jpg: middle and end of every non-intro shot, 1 s before the end of every question, copy-me and tune shot, one frame per intro shot, the last frame): every reveal on the right sign (FAST, NO, TALL, STRIPES, SAD, CHEETAH, CHEETAH, FACE, TAIL, WAIT, SPOTS); the rhyme and both tune shots as planned; the film ends on the logo with the whole cast.
- listen.py on render 1: -15.4 LUFS, true peak -1.3 dB, no clicks, no silences, key C (fit .96). Picture looked at (out/za_ep53/za_ep53_listen.png): the known one-moment dips at the intro joins (about 13 s and 358 s; the OPEN engine item in IMPROVE, toon.mix_parts). listen.py measures, it does not hear.
- Thumbnail (thumb.py, words checked against the title) looked at full size and at 168x94 (look/thumb_168.png). First version: the cheetah's front paw on Tumble's trunk and Tumble cut at the bottom; reframed (cheetah smaller on the left, Tumble whole on the right, nothing touching).
- AV1 encode (tmux, about 10:31-10:59 AM ET): cartoon/za_ep53.mp4, 373.5 s, 85 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 7.2 s), MARK yes, BOOKENDS yes; corner sheet (look/corner_av1.jpg) looked at, the same as the render's; 74 frames of the AV1 file looked at (look/fin2_00-02.jpg: the middle of every shot, 1 s before the end of every question, copy-me and tune shot, the last frame): the same as the render, every reveal on the right sign.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep53.png looked at). Hashtags `#TheAnimatedZoo #Cheetah #SafariAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep53.mp4`: OK TO UPLOAD (it printed 0 of 20 uploads in the last 24 hours by the commit log of this clone; the daily run counts again).
- After the encode: the silent file and the HyperFrames artifacts deleted.

## Defects found and fixed before the render
- Plan r1: a cue on "tail:" (a colon in the word) broke toon.py's cue parser (`w:tail:`); written `w:tail`.
- Stills r1: words on Milo in about ten shots (TUMBLE, FAR AWAY!, ZOOM ZOOM!, SWAY SWAY!, A GIRAFFE, THE ZEBRAS?, RIGHT HERE, IN THE SHADE, ZOOM!/STOP!, WAIT sign, A NEW FRIEND!); the giraffe's head cut at the frame top in the "busy and tall" shot and the TALL sign on her head; STRIPES on a zebra's head; the cheetah too small (s .5) and standing in Tumble's trunk under the tree; the wind gusts cut at the right edge in Milo's close shot (prop taken out: the line says we cannot see the wind); the hook blur cut at the right edge at the end.
- Stills r2: the small far acacia's crown sat on Tumble's head like a hat under the big tree (Tumble moved to x 580, the cheetah to 1480, Milo on the ground between them); the TALL question's camera reached past the world's right edge (blue strip).
- Stills r3 / f1: Tumble's ear cut at the top in three close shots under the tree (wider TH framing); words touching Tumble's head (STILL..., STOP!, FRIENDS!).
- Start stills: the hook's first frame showed the blur cut at the left edge; Milo starting on Tumble's trunk in the walk shot; Milo touching Tumble's trunk in the swish copy-me. Middle stills: the blur racing in front of Milo and Tumble when it came back (it now comes from the right, behind the big tree, and runs left to the shade: blur_l).

## Seen in the finished file and left
- In the giraffe question (105-110 s) the thinking-time dots between the SHORT and TALL signs pass over the giraffe's head, and the TALL sign sits close to it (seen on the review contact sheet and the frames); not on her eyes.
- STRIPES touches the top of the second zebra's ear for a moment (119 s).
- YOUR TURN! is close to Milo's crest in the be-still copy-me (177-178 s); Milo's wing is close to Tumble's trunk tip in the swish copy-me (265 s).
- In the resting shot the cheetah settles a little lower (its feet in the grass line).
- Tumble and Milo blink (eyes shut in some frames), the idle blink.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). No phonemize check was run for "cheetah" or "giraffe" (both appear in earlier episodes' scripts; not listened to).
- listen.py --episode not re-run after the picture-only fixes.
- National Geographic, PBS and Live Science were stored copies; the facts on screen each stand on pages loaded live.
- The new cheetah drawing is a first look for the owner.
- review.py's cartoon notes ("no song/lesson spec found", "no --job given") as for every cartoon.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep53.mp4: AV1 4K (3840x2160), 373.5 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 15 2026 1:30 PM, title "Who Is Zooming Across the Savanna?", description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep53.jpg (SO SPEEDY!), seconds 373.5.
