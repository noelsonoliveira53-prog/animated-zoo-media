# za_ep35 "Who Can Change Colour Under the Sea?" (cartoon adventure, Ocean week: Tula the sea turtle and Ollie the octopus) - run note

Built Dec 6 2026, from about 9:00 AM ET by the session's clock, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfXnPDKHB4F2iaRebAX).
Slot: Dec 13 2026, 5:30 AM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Status at the end: see "Final file".
Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a checkout already in place in /home/claude/animated-zoo-media (a full clone, not sparse, clean, equal to origin/main; 41 GB free), as for za_ep33 and za_ep34. It was used as it was, not cloned again. `studio/zoo3d/setup.sh` was run, hyperframes was already installed. The claim (commit 8b8bf4a) was pushed at about 9:02 AM. `upload_guard.py --audit` was not run in this session (the daily run runs it).

## Story and facts
Tula (art2 turtle with art_za_ep12's parts; voice bf_emma as in za_ep24), Ollie the octopus (NEW kind "octopus", art_za_ep35.py; no voice: he waves, hops, blinks and changes colour, his "HEE HEE!" is on-screen words only), Milo (on his rock tops or flying above the waves, never under the water). Hook at 0 s: Ollie in the rainbow reef, orange, then purple, "Who can change colour under the sea?"; his colour tune plays on recorded instruments from the first frame (see "Hook music"). Goal: Ollie wants to play hide and seek with his new friend Tula. Obstacle 1: grey by the rocks, Tula swims right past. Obstacle 2: sandy on the sand, Tula only sees sand. Obstacle 3: purple in the rainbow reef, Tula swims past again. Low moment: "Ollie hides too well. Maybe I can't find him." (a little sad, never crying; Milo stays). Solution (Tula's own): something blinks in the purple coral; "Ollie can change his colour, but he can't hide his eyes. I will look for his eyes!"; she finds him in the coral, by the rocks and on the sand. Evening: the colour game together, Ollie's thank-you wave, Tula SAYS the rhyme, the tune is played on instruments, recap questions, closing rhyme, end tune, goodbye without "Bye-bye", Milo's `SUBSCRIBE_LINE`, the closing intro (entered on a cut). Copy-me moves on the spot: wave, hands over the eyes and peek, point to the eyes, wiggle the fingers; a count of the eight arms. Nobody is hurt, lost, crying or trapped: hide and seek is Ollie's own game and he giggles each time he is found.

Facts read at the source today, Dec 6 about 9:10 AM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- National Geographic, "Octopuses 101" (loaded fully, the reader's stored copy of Dec 5): "They can match the colors and even textures of their surroundings, allowing them to hide in plain sight."; "They have bulbous heads, large eyes, and eight very useful arms."; "The octopus's arms are lined with hundreds of suckers".
- National Geographic Kids, "Octopus facts" (the article part read verbatim; the comments at the end of the page were not read): "They can also hide and blend in with their surroundings, too, by changing colour to grey, brown, pink, blue or green."; "... bulging eyes and eight long arms."
- Ranger Rick, "8 Great Octopus Facts" (loaded fully): "And it can change color, too."; "An octopus gets its name from its eight long arms."; "The arms are lined with suckers".
- National Geographic, "8 fascinating facts about octopuses" (loaded fully): "... change the octopus's color, pattern, and texture to blend into its surroundings"; "... with their eight arms, which can have hundreds of suckers each."
Said on screen: an octopus can change its colour to match what is around it; an octopus has eight arms; its arms are lined with suckers.
Not said as facts: that an octopus cannot hide its eyes (Tula's idea in the story only), purple as an octopus colour (the coral skin is the story's picture; the board says "match what is around it"), how the colour change works, sucker numbers, texture (drawn as bumps, not said), ink.

## New files
`studio/cartoon/episodes/za_ep35.py`, `studio/cartoon/art_za_ep35.py` (kind "octopus": four skins sk0 orange / sk1 rock / sk2 sand / sk3 coral drawn in every part and crossfaded by SKIN() in the episode; eight arms -a0..-a7 that turn on ARM_ROOT; props colourboard, armsboard with number tags, suckerboard with a sliding magnifying ring, hidecircle, bubbles), `studio/cartoon/score_za_ep35.py` (the hook music). Places reused as they are: rainbowreef, rainbowreef_eve, sandy_sea (art_za_ep24), rocks, shore (art_za_ep13), paper boards, zoo_eve. No existing character, place or prop changed. No engine change.

## Hook music (IMPROVE 2026-12-06: "the instrument tune enters on the first frame of the hook")
The two hook shots carry `score="score_za_ep35:score"` (the mechanism of the main intro's score): the episode's own tune (the notes of SING_PLAY, C G F C, one chord a bar) on flute + glockenspiel with harp, nylon guitar, pizzicato, strings, acoustic bass and shaker from studio/sing/sf2render.py (the recorded instruments of the owner-approved intro score), dipped under the voice by toon.mix_parts, faded out by the end of the hook so the intro's score starts clean. These are the same instruments as the approved intro, not a new kind of sound; nobody has heard this arrangement yet.

## Checks done (and what they showed)
- Plan check: pass on the first run. 337.9 s (two intros 30.7 s, own content about 307 s), 612/612 words placed, 54/54 cuts on the half-beat, 8/8 songs on a beat, longest gap 5.42 s, no stretch over 6 s, 15 questions, main intro at 14.4 s and 321.9 s.
- `listen.py --episode` before the render: key C (fit .95), no click, no silence, tempo heard 95.4; CLASH lines only E4 over F2 / F4 (the bed's known colour) at 67.4, 87.4/87.8, 167.4/167.8 and 287.4 s, under speech; none in the hook score (0-14.4 s) or in the two tune shots (257.5-267.5 s, 301.25-306.25 s). Picture looked at (studio/listen/out/za_ep35_music_stem_listen.png).
- Stills (16:9; no Short is made from an adventure): Ollie's four skins and the three boards drawn alone first (look/oct_r1..r3), then the end of every shot (r1), the middle of every non-intro shot (m1), changed shots again (r2-r8). Sheets in studio/cartoon/out/za_ep35/look/.

- Render 1 (4K, tmux, 9:32-10:21 AM by the clock, 49 min; an earlier start at 9:20 was stopped after a few minutes for the rig fix below): `--check4k` 3840x2160, MARK yes, but pace_check FAILED: 8.8 s with no visual change at 72.5-81.2 s ("Ollie turns grey by the rocks", then "Tula swims past the rocks" on the same wide camera of the same place: the grey-on-grey change and that cut are invisible to the checker). 117 frames of render 1 looked at (fin1/sheet0-5.jpg); defects below; fixed, stills again (r9, r10).
- Render 2 (4K, tmux, 10:30-11:17 AM, 47 min): `--check4k` 3840x2160; pace_check 0 stretches over 8 s (longest 6.2 s); MARK yes.
- AV1 encode (11:19-11:44 AM): cartoon/za_ep35.mp4. Then the sound was made again (see the engine fix) and put on the same AV1 picture (video stream copied, the engine's own loudnorm and AAC settings): 337.9 s, 80.1 MB, `--check4k` 3840x2160, MARK yes, BOOKENDS yes (beginning and end).
- Corner sheet of the AV1 file looked at (look/corner.jpg): sky, water, board edges and sign corners under the mark; nothing that matters under it.
- 119 frames of the AV1 file looked at (fin2/sheet0-5.jpg: the first frame, the middle and end of every shot, 1 s before the end of every question, the rhyme and both tune shots, the last frame): every answer reveal shows the check on the right sign (YES, 8, ROCKS, SANDY, YES, SAD, EYES, SUCKERS, 8, GREY); the colour changes happen on their words; no blue iris disc anywhere; the film ends on the logo with the whole cast.
- listen.py on the finished file: -15.4 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .94), tempo heard 94.7; picture looked at (studio/cartoon/out/za_ep35/look/za_ep35_listen.png). With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- `listen.py --episode` again after the sound change: the same bed-only CLASH lines as before, none in the hook or the tune shots, no click.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep35.png looked at). hashtags `#TheAnimatedZoo #Octopus #SeaTurtle #Ocean #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep35.mp4`: OK TO UPLOAD (11 of 20 uploads in the last 24 hours by the commit log of this full clone).

## Engine change (toon.mix_parts, smallest fix)
listen.py's picture of the first AV1 file showed the sound dropping to about -70 dB for a moment at 14.4 s. Cause: each score's hold multiplied the WHOLE bed, so the main intro's hold, with its 0.3 s ramp before the intro, also wiped the end of the hook score mixed in before it. Now every score is added after all the holds. For an episode whose only scores are the two main intros (every older episode) the result is the same: their hold ranges never touch each other's music. After the fix (and the hook score's last C chord ringing 0.5 s into the intro, over the intro's own C harp chord) the dip is about -46 dB for a fraction of a second, shallower than the closing intro's usual entry at 322 s (about -58 dB, in every episode). Old episodes' plan checks do not involve the sound; none was re-run.

## Final file
- cartoon/za_ep35.mp4: AV1 4K (3840x2160), 337.9 s, 80.1 MB; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 13 2026 5:30 AM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep35.jpg (SPOT ME?: none of the title's words; Ollie half sandy, half orange; looked at full size and at 168x94), seconds 337.9.

## Defects found and fixed (before the render)
- Rig: skin spots and the head's shine poked out above the head's outline (seen as bumps in r1 and in the first thumbnail): moved inside.
- Stills r1: Ollie's three swim-ins ended off-screen: a `fromto` on x/y of the actor's wrapper replaces its translate (the gc_ep13 rule of Dec 5): now absolute from/to values. The count's number tags sat crammed on the arm tips: now a row on the sand. Words on Tula (copy-me peek, found you in the coral, found you on the sand); Tula cut at the frame top (found you in the coral, eyes-or-hat question); Milo cut at the top in the sandy and reef wides (cameras raised or Milo left out of the shot); GREY! and THE COLOUR GAME! pushed out of the top by the camera push; LIKE THE CORAL! on Ollie's head; Ollie's arms on the caption at the shore and on the sand; RED? YELLOW? stacked.
- Stills m1: LIKE THE SAND! showed on the first "sand" (cue now "w:sand!:2").
- Stills r6: the blue ring of the engine's iris wipe showed between Ollie's eyes at the end of the peek-a-boo shot: every transition in this episode is now a plain cut (no iris disc anywhere). The hook's bubbles crossed the COLOUR? word: moved left.
- Thumbnail r1: SPOT ME? over Ollie's eye: moved to the top right.

## Defects found in render 1's frames (fixed in render 2)
- The pace failure above: the "Tula swims past the rocks" shot now has its own camera that pans with her (800 to 1180).
- The first main intro still entered on the engine's iris: a full-frame blue disc with a yellow centre at 14.2 s, inside the first 30 s. Both intros now enter on a cut (the closing one already did, zc_ep31's fix; intro.py unchanged).
- THE EYES! pushed out of the top by the camera push in "found you by the rocks"; the moved words then touched Tula (r9): placed right of her (r10).
- THANK YOU! on Milo's crest at the end of the like-and-subscribe shot: his second flight ends nearer the middle.

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). The hook score is a new arrangement on the intro's approved recorded instruments; it plays under Milo's hook line.
- Ollie has no voice (no new voice was used, so the voice gate does not apply).
- A blink frame shows Ollie's lids (brown) for 0.14 s; in the disguised skins the lid colour does not match the skin (seen at 186.9 s, left).
- The colour board's purple coral is drawn as branches behind the purple octopus; it reads as coral at full size, less clearly when the board is small (question shot).
- ROCK? in "Tula swims past the rocks" sits at about fx .13, fy .21: just below the rule's fy .2 line; the corner sheet shows nothing under the mark.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
