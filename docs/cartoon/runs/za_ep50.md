# za_ep50 "Who Blows a Fountain Out of the Sea?" (cartoon adventure, Ocean week: Tula the sea turtle and a whale) - run note

Built Dec 11 2026, about 7:50 PM - 9:55 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfVsoLppvrzQg52M6si; the task started about 24 minutes late). `upload_guard.py --next adventure` listed nothing in unfinished_first and gave za_ep50 / Dec 19 2026 5:30 AM ET; claim commit 2916b87.
Slot: Dec 19 2026, 5:30 AM ET. Not uploaded (the 6:31 AM daily run does that). No browser, nothing on the PC.

Setup: the session started with a full (not sparse) checkout already in /home/claude/animated-zoo-media (clean, up to date with main), as za_ep43-49 did; used as it was. setup.sh ok, Python modules there; hyperframes was NOT installed: `npm i -g hyperframes@0.8.231` (exit 0). The session restarted once during the AV1 encode (tmux gone, partial file): the partial file was deleted, the work committed (4cbc0c7) and the encode run again from the start.

## Story and facts
Model: za_ep43 (Tula, same S() and helpers) with za_ep49's tunes and closing. A tall white fountain puffs up far out at sea; every time Tula swims closer it is gone (rings on the water). Guesses: a big wave (rolls along the top of the water and splashes down; the fountain goes straight up), a rain cloud (Milo's: rain falls down from the sky; the fountain comes up out of the sea), a jumping fish (little, splashes back down; the fountain is big, tall and white). Low moment: Tula a little sad, Milo stays. Tula's own idea: float very still at the top of the water and wait. Something big comes up from the deep near her and, whoosh, breathes out: a whale. Milo shows the blowhole. Three fact boards with questions, a copy-me breath, the evening (the whale comes up near Tula to breathe again), rhyme said by Tula, tune on instruments (za_ep49's notes), two recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: paddle your arms, float still with arms out wide, take a big breath and blow it out. Nobody is hurt, lost, crying or trapped; the whale is never chased or touched and comes up near Tula, not under her.
Changed from the build plan's premise: nothing in the story; the fountain is shown as a white cloud of breath (round puffs), never as a jet of water, and the film says so ("It looks like water. But it is a white cloud, from the whale's warm breath").
Facts read at the source today, about 8:15 PM ET, by the session's page reader (verbatim quotes in the episode docstring): National Geographic, whale myths debunked (stored copy of Dec 10 2026); Smithsonian Ocean, humpback whale spout (live); NOAA Stellwagen Bank, whale behaviors (stored copy of Dec 6 2026); CIMI, blowholes (live); Journey North, gray whales for kids (two stored copies, dates not shown); Wikipedia, blowhole (stored copy of Oct 12 2026; not named in the description). All seven loaded. Said on screen: a whale breathes air through a blowhole on the top of its head; the fountain (spout) is the whale breathing out, its warm breath makes a white cloud, not water; a whale can't breathe under the water, so it swims up to the top of the water to breathe. Each stands on at least three pages read today.
NOT said: which kind of whale (one blowhole is drawn; baleen whales have two, National Geographic; the film says "a blowhole" and never names the kind), how long whales hold their breath, how big they get, what they eat.

## New files
`studio/cartoon/episodes/za_ep50.py`, `studio/cartoon/art_za_ep50.py` (places opensea / opensea_eve: split view of the open sea; props whale (anchored at its blowhole), spout (the breath cloud), bigwave, raincloud, leapfish, ripple, holeboard, breathboard, upboard), `studio/cartoon/score_za_ep50.py` (copy of score_za_ep49, seed 46, same checked tune). Places reused as they are: art_za_ep13 shore, art_za_ep24 rainbowreef, zoo_eve, paper boards. No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep50.jpg` (WHOOSH!: the whale's back with its breath cloud, Tula looking; none of the title's words).

## Checks done (and what they showed)
- Plan check: pass. 361.0 s (two intros 30.0 s; own content 331.0 s), 708/708 words placed, 54/54 cuts on the half-beat, 8/8 songs on a beat, no suspect word, longest gap 5.6 s, 14 questions; main intro at 14.1 s and the end. First runs: "up?" unplaced in "Does a wave roll along, or shoot straight up?" (reworded to "...shoot straight up, or roll along?") and "Shh!" flagged suspect.
- Phonemize check (kokoro tokenizer): blowhole blˈoʊhoʊl, whoosh wˈuːʃ, whale wˈeɪl, fountain fˈaʊntɪn, breathe bɹˈiːð, "Pitter, patter" pˈɪɾɚ, pˈæɾɚ. "Shh!" phonemizes as the letters S-H-H (ˌɛsˌeɪtʃˈeɪtʃ): the render was stopped after about a minute and the line changed to "Quiet, quiet." How any word sounds was not heard.
- `listen.py --episode za_ep50` before the render (run again after the "Quiet" change): key C (fit .95), no click, no silence, tempo heard 95.3; CLASH lines only the bed's known E4 over F2 (77.4, 177.4, 187.4, 217.4 s), B4 + C6 at 153.4 s (bed chord change) and E4 + F4 at 28.67 s (first intro's last chord against the bed). None in the hook (0-14.06 s) or the tune shots (280.6-291.3, 323.4-328.8 s). Picture looked at (studio/listen/out/za_ep50_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure), all looked at: end of every non-intro shot (look/end_r1-r3), middle (mid_r1), start (start_r1), fix rounds fix_r1-r3; single frames viewed full size (the whale's spout shot, the shore goal shot).
- Render 1 of 1 (4K, tmux, about 8:14-8:54 PM ET): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s); SAME SHOT line (cuts and camera moves only) 10 stretches over 8 s, longest 39.2 s (many open-sea shots look alike to it); MARK yes; BOOKENDS yes. Corner sheet (look/corner_render1.jpg) looked at: sky, sun, clouds, sign corners; Milo's crest below the mark at 4:40-4:45 and 5:15-5:20; no word or face under the mark.
- 117 frames of render 1 looked at (look/fin1_0-4.jpg: middle and end of every non-intro shot, 1 s before the end of every question and copy-me, one frame per intro shot, the last frame): every reveal on the right sign (UP, ROLL, DOWN, LITTLE, SAD, WHALE, TOP, BREATH, TOP, STILL, TOP); the rhyme and both tune shots as planned; the film ends on the logo with the whole cast.
- listen.py on render 1: -15.3 LUFS, true peak -0.4 dB, no clicks, no silences, key C (fit .93). Picture looked at (out/za_ep50/za_ep50_listen.png). listen.py measures, it does not hear.
- Thumbnail (thumb.py) looked at full size and at 168x94 (look/thumb_168.png). First version cut the top of the breath cloud: camera reframed.
- AV1 encode (second run, about 9:13-9:33 PM ET): cartoon/za_ep50.mp4, 361.0 s, about 84 MB: --check4k 3840x2160, pace 0 over 8 s (longest 6.8 s), MARK yes, BOOKENDS yes; corner sheet (look/corner_av1.jpg) the same as the render's; 117 frames of the AV1 file looked at (look/fin2_0-4.jpg): as in the render.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep50.png looked at). Hashtags `#TheAnimatedZoo #Whale #OceanAnimals #KidsCartoon #KidsLearning`. `upload_guard.py cartoon/za_ep50.mp4`: OK TO UPLOAD (10 of 20 uploads in the last 24 hours by the commit log).

## Defects found and fixed before the render
- Stills r1: Tula cut at the left frame edge in the hook and the "gone again" shots (cameras and Tula moved); words on Tula's head or shell in about eight shots (hello whale, evening, Tula's close-ups, rhyme, closing rhyme, end tune, goodbye); Milo close to the watermark corner or touching the frame top (gone-again shots, floating shots, evening, tune); the far fountain tiny and under A FOUNTAIN! in the shore shot (bigger, moved); the wave question showed no wave at its end (the roll faded; the wave now stays); the blowhole board cut the whale with a straight clip line (now the whole whale).
- Stills r2-r3: Milo beside or touching TO BREATHE, UP, UP!, A BIG NEW FRIEND!, A NEW FRIEND! (Milo hidden in the evening shot and the end tune, words moved); the tune's timed words sat on Tula (moved into the sky, right of the spout); Milo's crest at the frame top in the floating shots (lowered).
- The wave question re-shown in its second roll had opacity 0 from the first roll's fade (opacity 1 added to the roll's start).

## Seen in the finished file and left
- End tune (about 325-328 s): A BIG NEW FRIEND! touches the whale's back line and the base of the breath cloud for about 3 s; readable, nothing covered.
- The whale rising from the deep is see-through for a moment (it fades in as it comes up), as written.
- The rings on the water ("gone") are small at story size.
- listen.py's level line shows the short dip at the intro joins (about 14 s and 345 s), the OPEN engine item in IMPROVE (toon.mix_parts); not fixed.
- The Dec 10 IMPROVE idea (name the next friend of the same week in the last 15 s) was not applied: every Ocean-week adventure title in build_plan.py has a plan entry, so there is no next one to name.

## Engine note for the daily run
- "Shh!" is read by the voice as the letters S-H-H (kokoro phonemizes it ˌɛsˌeɪtʃˈeɪtʃ). Earlier episodes that say "Shh!" (za_ep43's copy-me "Shh! Hands in your lap." and its SHH word, possibly others) were not checked or changed by this build. A fix belongs in sing.fix_pron() with a phonemize check; this build only avoided the word.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only; the phonemize check reads symbols).
- listen.py --episode was run before the render (after the last timing change); later changes were picture only.
- Two of the pages were stored copies (National Geographic Dec 10, NOAA Dec 6); Journey North's copies show no date. The three facts said on screen each stand on at least two pages loaded live or dated.
- The whale's colour, face and up-curled flukes are cartoon choices, not read at a source.
- review.py's own notes: "no song/lesson spec found to check the words", "no --job given" (as for every cartoon).
- The session's clock is the source of every time here.

## Final file
- cartoon/za_ep50.mp4: AV1 4K (3840x2160), 361.0 s; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 19 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep50.jpg (WHOOSH!), seconds 361.0.
