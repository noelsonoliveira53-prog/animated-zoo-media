# za_ep52 "Who Is Racing Along the Desert Road?" (cartoon adventure, Desert week: Sandy the baby camel and a greater roadrunner) - run note

Built Dec 12 2026, about 7:42 - 9:40 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfZGYQGNxbzvbDJHc9j; the task started about 18 minutes late).
Slot: Dec 14 2026, 3:30 PM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a FULL clone already in /home/claude/animated-zoo-media (16 GB .git, clean, up to date). The claim was committed and pushed from it (c9ff2b5), then it was deleted (nothing uncommitted) and the light sparse clone was made exactly as the task writes it (2.7 GB), plus `/cartoon/zintro.mp4`. setup.sh ran; pedalboard, tinysoundfont (--no-deps) and hyperframes@0.8.231 were installed. The machine has 2 CPU cores (the 4K render took about 41 min).

## The claim
`upload_guard.py --next adventure`: unfinished_first empty; title "Who Is Racing Along the Desert Road?", za_ep52, Dec 14 3:30 PM (Desert week). Claimed in commit c9ff2b5 (plan entry in_production).

## Story and facts
Model: za_ep48 (Sandy, the desert places, S(), _feet(), the tune). A dust cloud races along the desert road from the first frame and leaves little X footprints. Guesses: a tumbleweed (Milo's; it has no feet, cannot make footprints), the lizard resting on its rock (Sandy's; it did not move and it is little, the dust cloud was big), the wind (no feet either). Low moment: Sandy a little sad, Milo stays. Sandy's own idea: wait by the road next to the little cactus, quiet and still, and watch. The cloud comes again and stops beside her: a roadrunner. Crest up and down, long tail helps it steer, its foot (two toes in front, two in back) leaves an X. Three fact boards with questions, copy-me moves on the spot (run on the spot, roll your arms, keep still, make an X with your arms), the roadrunner runs a little way and waits for Sandy, the rhyme said by Sandy, the tune on instruments (za_ep48's checked notes), two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Nobody is hurt, lost, crying or trapped; the roadrunner is never chased or touched; the lizard rests on its rock and the roadrunner never goes near it.
Changed from the build-plan premise: "beep-free" came out (no cartoon sound); "roadrunners live in the deserts of North America" was not put in the film (Sandy's desert is the story's own, as za_ep48 did).

Facts read at the source today, about 7:50-8:00 PM ET, by the session's page reader (quotes, each under 125 characters, in the episode docstring): Audubon Guide (live), All About Birds overview and life history (live), Arizona-Sonora Desert Museum (live), National Wildlife Federation (live), National Geographic (live); NPS White Sands and Animal Diversity Web came from the reader's stored copies (not named in the description).
Said on screen: a roadrunner is a bird that runs very fast along the ground [Audubon, AAB, ASDM, NWF]; it can fly a little (glide down from a post) but would rather run [Audubon, AAB life history, ASDM, NWF, NatGeo]; its footprint looks like an X, two toes in front and two in back [AAB, NatGeo, ASDM]. Said by Milo: its long tail helps it steer [AAB, ASDM, NatGeo, NWF]; its crest goes up and down [Audubon, NatGeo, NWF].
NOT said: speed figures (the pages disagree: 15, 17, 20, 25 mph), what it eats, where it lives, sunbathing.
No next Desert-week title is left in build_plan.py (both later desert titles already have plan entries), so the goodbye says only "See you on the next adventure" (the Dec 10 IMPROVE idea could not be applied).

## New files
`studio/cartoon/episodes/za_ep52.py`, `studio/cartoon/art_za_ep52.py` (rig "roadrunner"; place "desertroad"; props dust, xprint, xtrack, tumbleweed, lizard, sandwind, runboard, flyboard, toeboard, roadrunner_thumb), `studio/cartoon/score_za_ep52.py` (copy of score_za_ep48, same checked tune, seed 46). Places reused as they are: art_za_ep27 hotdunes / cactusspot, art_za_ep23 sandflat / rocky, zoo_eve, paper boards; art_za_ep48 cactus; art_za_ep13 think_bulb. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep52.jpg` (WHOOSH!).

## Checks done (and what they showed)
- Plan check: pass at the first run and after every fix. 367.9 s (two intros 30.4 s; own content about 337 s), 711/711 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, longest gap 4.84 s, 15 questions; main intro at 13.1 s and 352.2 s.
- Phonemize check (kokoro tokenizer): roadrunner ɹˈoʊdɹʌnɚ, tumbleweed tˈʌmbəlwˌiːd, lizard lˈɪzɚd, Whoosh wˈuːʃ, X ˈɛks, steer stˈɪɹ, crest kɹˈɛst, footprints fˈʊtpɹɪnts, glide ɡlˈaɪd, Zoom zˈuːm. How any word sounds was not heard.
- `listen.py --episode za_ep52` before the render: key C (fit .96), no click, no silence, tempo heard 95.3; CLASH lines only the bed's known E4 over F2 (107.4, 127.4, 257.4 s); none in the hook (0-13.1 s) or the tune shots (288.75-298.75, 331.25-336.25 s). Picture looked at (studio/listen/out/za_ep52_music_stem_listen.png). Later fixes were picture only; not re-run.
- Stills (16:9; no Short is made from an adventure), all looked at (out/za_ep52/look/st_*): end of every shot (r1, r2), start (+0.25 s) and middle of every non-intro shot, fix rounds f1-f3.
- Render 1 of 1 (4K, tmux, about 8:10-8:51 PM ET): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 7.2 s; SAME SHOT line 9 stretches over 8 s, longest 20.0 s, cuts and camera moves only); MARK yes; BOOKENDS yes (beginning and end). Corner sheet (look/corner_render1.jpg) looked at: sky, sun, sign corners, a background cactus at 3:30; no word or face under the mark.
- 105 frames of render 1 looked at (look/fin1_00-08.jpg: middle and end of every non-intro shot, 1 s before the end of every question, copy-me and tune shot, one frame per intro shot, the last frame): every reveal on the right sign (FAST, NO, LITTLE, NO, SAD, ROADRUNNER, RUN, RUN, TWO, WAIT, X); the rhyme and both tune shots as planned; the film ends on the logo with the whole cast.
- listen.py on render 1: -15.3 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .94). Picture looked at (out/za_ep52/za_ep52_listen.png): the known one-moment dip at the first intro join (about 13 s; the OPEN engine item in IMPROVE, toon.mix_parts). listen.py measures, it does not hear.
- Thumbnail (thumb.py, words checked against the title) looked at full size and at 168x94 (look/thumb_168.png). First version: WHOOSH! on the roadrunner's crest, its tail tip on Sandy's face and the dust over Sandy; reframed (roadrunner and dust left and middle, Sandy on the right facing it, the word top left).
- AV1 encode (tmux, about 8:58-9:20 PM ET): cartoon/za_ep52.mp4, 367.9 s, about 87 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 7.5 s), MARK yes, BOOKENDS yes; corner sheet (look/corner_av1.jpg) looked at, the same as the render's; 74 frames of the AV1 file looked at (look/fin2_00-03.jpg: the middle of every non-intro shot, 1 s before the end of every question, copy-me and tune shot, one frame per intro shot, the last frame): the same as the render, every reveal on the right sign.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep52.png looked at). Hashtags `#TheAnimatedZoo #Roadrunner #DesertAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep52.mp4`: OK TO UPLOAD (10 of 20 uploads in the last 24 hours by the commit log).
- After the encode: the silent file and the HyperFrames artifacts deleted.

## Defects found and fixed before the render
- Stills r1: the wind props never showed (a hidden prop shown with a "to opacity" tween stays hidden: the engine's "show" fx is what reveals a hidden prop); the same for the X footprint in the foot shot. Milo cut at the frame top or under words in about ten shots (footprints, tumbleweed, no-feet, lizard, waits-by-the-cactus, be-still, make-an-X, dust-cloud, closing rhyme, end tune); WHOOSH! on Milo's wing; the roadrunner-or-rabbit sign touching Milo; TWO IN FRONT on the roadrunner's tail; AN X! on its crest; the toe-board words on the wrong sides (2 IN FRONT now by the green front toes, 2 IN BACK by the orange back toes).
- Start stills: the hook's first frame showed only half the dust cloud at the left edge (it now starts whole in frame and crosses in 4.2 s while the prints appear one by one); Milo starting on Sandy's head (walk-to-the-road and walk-along-the-road shots). Middle stills: the hook cloud was already gone by mid-shot (slower race).
- Fix rounds f1-f3: NOBODY? / FOOTPRINTS! moved off Milo's crest; IT WAITS! off his wing; the wind and footprints lowered off the caption band.

## Seen in the finished file and left
- TWO IN FRONT sits just under the end of the roadrunner's tail in the foot shot (212-216 s), not on it.
- Background cacti of the desertroad place sit behind some words (WHOOSH!, A BIRD!, STILL...): background only, no face.
- Sandy and Milo blink (eyes shut in some frames), the idle blink.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only; the phonemize check reads symbols).
- listen.py --episode not re-run after the picture-only fixes.
- NPS and Animal Diversity Web were stored copies; the facts on screen each stand on pages loaded live.
- review.py's cartoon notes ("no song/lesson spec found", "no --job given") as for every cartoon.
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep52.mp4: AV1 4K (3840x2160), 367.9 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 14 2026 3:30 PM, title "Who Is Racing Along the Desert Road?", description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep52.jpg (WHOOSH!), seconds 367.9.
