# za_ep40 "Who Says Hoo-Hoo in the Night Forest?" (cartoon adventure, Night forest week: Hazel the hedgehog and an owl) - run note

Built Dec 7 2026, about 7:30 - 9:20 PM ET by the session's clock, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfVnfGHxkKB5rNujGJY).
Slot: Dec 13 2026, 1:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Claim commit 46ea286, pushed about 7:35 PM.
Not uploaded (the 6:31 AM daily run does that). Status at the end: to_upload.

Setup note: the session started with a full (not sparse) checkout already in place in /home/claude/animated-zoo-media (clean, on main, up to date); it was used as it was, not cloned again; about 37 GB free. `studio/zoo3d/setup.sh` ran (setup ok); hyperframes@0.8.231 installed. `upload_guard.py --audit` was not run separately in this build session (it is the daily run's start step); `upload_guard.py <file>` ran at the end.
The first 4K render was cut off when the session's tool call that was waiting on it was killed (tmux went with it, no EXIT line, no file); it was started again and finished (render 2 of 2). Nothing else was affected.

## Story and facts
Hazel (art2 "hedgehog", voice af_sky pitched as in za_ep29), Milo, a frog (art_zc_ep08 "frog" rig, no voice) and an owl (NEW rig "owl" in art_za_ep40.py, no voice: ear tufts, big orange eyes; its head "turns" by fading the face to the back of the head with a small tilt). Hook at 0 s on the big old tree: two eyes open in the tree hole, "Who says hoo-hoo in the night forest? Listen! Hoo, hoo! Hazel hears it. But who is it?"; question "Is it day, or night, in the forest?". Goal: Hazel wants to meet whoever says hoo-hoo. Obstacle 1 (leafy path): the wind says whoosh. Obstacle 2 (pond): the frog says ribbit. Obstacle 3 (clearing): Milo tries a hoo-hoo, little and squeaky; the forest's is soft and deep. Each time the children can see two eyes blink high in a far tree (question "Did you see two big eyes, high up in a tree?"). Low moment: Hazel a little sad ("Maybe I will never meet my hoo-hoo friend."), Milo stays ("I'm right here with you. Let's think, together."). Solution (Hazel's own idea): the hoo-hoo comes from up high, so she sits by the big old tree, very quietly, and looks up; two big round eyes look back; an owl comes out onto her branch and turns her head far round and back. Three fact boards with their questions. Warm ending: friends all night; rhyme said by Hazel, tune on instruments, recap questions, closing rhyme, end tune, goodbye (no "Bye-bye"), Milo's like-and-subscribe line, closing intro. Copy-me moves on the spot: a hand by your ear and listen; hop like the frog; be very quiet and look up. Nobody is hurt, lost, crying or trapped; the owl is never chased or touched.

Facts read at the source today, Dec 7 about 7:40 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- San Diego Zoo Wildlife Alliance, Owl (loaded fully): "most are nocturnal"; "owls can't move their eyes. Instead, owls move their entire head"; "no more than 270 degrees"; large eyes "make use of any available light".
- Missouri Department of Conservation, Owl Facts (loaded fully): eyes "fixed and can't turn ... an owl must swivel its head"; "about 270 degrees"; eyes "huge and let in lots of light, producing excellent night vision".
- National Wildlife Federation, Great Horned Owl (loaded fully): "nocturnal, spending its nights awake"; "up to 270 degrees (a three-quarter turn)".
- National Geographic Kids, Great Horned Owl (loaded fully): "nocturnal birds"; "eyes don't move in their sockets, but the owls can swivel their heads"; "deep, soft, stuttering hoots".
- SeaWorld, Great Horned Owl (loaded fully): "270 degrees"; "It is a myth that owls can turn their head all the way around"; the call "who-who-who-who!".
- Audubon, 13 Fun Facts About Owls (loaded fully): "270 degrees"; "Not all owls hoot!".
- Arizona-Sonora Desert Museum, Great horned owl (the reader's stored copy, date unknown): "perch or roost during the day".
- Live Science (partly loaded: the first 40,000 characters verbatim, the rest a summary): nothing taken from the summary.
Said on screen: most owls are awake at night and rest in the day; an owl's big eyes help it see in the dark; an owl cannot move its eyes, so it turns its head very far round, but not all the way round. The 270-degree number is not said. The film does not say all owls hoot. "Whoosh" (wind) and "ribbit" (frog) are the story's sound words.
Changed from the premise: "not Milo's echo" became Milo trying a hoo-hoo himself (an echo is hard to show to 2-6 year olds).

## New files
`studio/cartoon/episodes/za_ep40.py`, `studio/cartoon/art_za_ep40.py` (rig "owl"; place "owlwood"; props holeeyes, darkeyes, windgust, turnarrow, owl_prop, owl_thumb), `studio/cartoon/score_za_ep40.py` (hook music, a copy of score_za_ep39 with seed 40). Places reused as they are: art2 nightforest, art_za_ep17 leafwood and logglade, art_za_ep29 moonpond, paper boards, zoo_eve. Reused: the frog rig (art_zc_ep08), skycard (art_za_ep17), think_bulb (art_za_ep13). No existing character, place or prop changed. No engine change. Thumbnail `brand/zoo/thumb_za_ep40.jpg` (LOOK UP!: two big owl eyes in the tree hole on owlwood's trunk, Hazel looking; none of the title's words).
Pronunciation: the voice reads "Shhh" as the letters S-H-H-H (phonemize check: "ˌɛsˌeɪtʃˌeɪtʃˈeɪtʃ"), so "Shhh" is never spoken in this film (it is only written on screen, SHHH!). Not added to fix_pron() (an engine file shared by other builds); a later episode that wants "Shhh" spoken should add it there with a phonemize check.

## Hook music and tunes
The two hook shots carry `score="score_za_ep40:score"` (za_ep37's tune on the recorded instruments of the approved intro score, as in za_ep38/39). SING_PLAY and SING_END use the same notes as za_ep37-39. Nobody has heard this arrangement.

## Checks done (and what they showed)
- Plan check: pass. 336.0 s (two intros 30.4 s, own content about 305.6 s), 648/648 words placed, 55/55 cuts on the half-beat, 8/8 songs on a beat, no suspect word, 16 questions, main intro at 12.8 s and 320.0 s, both entering on a cut. (Fixes before passing: content 293 s -> two shots added; "hoo-hoo." at the end of a line could not be placed -> "hoo, hoo.").
- `listen.py --episode` before the render: key C (fit .95), no click, no silence, tempo heard 95.4; CLASH lines only the bed's E4 over F2 (27.4, 47.4, 67.4, 117.4, 197.4, 197.8, 237.4, 247.4, 287.4 s); none in the hook (0-12.8 s) or the tune shots (259.4-269.4, 298.8-303.8 s). Picture looked at (studio/listen/out/za_ep40_music_stem_listen.png): the one-frame dip where the closing intro enters on a cut (about 320 s), as in za_ep38/39. Later picture fixes changed no line, note or timing.
- Stills (16:9; no Short is made from an adventure): start (+1 s), middle and end of every non-intro shot (r1, r2), the changed shots and the eye-peek moments again (r3). Sheets in studio/cartoon/out/za_ep40/look/. A last change after r3 was not looked at in a still: Hazel 100 px right and the eyes moved in the wind shot (looked at in the finished frames).
- Render (4K, tmux): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s); MARK yes; BOOKENDS yes (beginning and end).
- Corner sheet of the render looked at (look/corner_render.jpg): moon, sky, trees, board grids and the corners of answer signs; nothing that matters under the mark.
- 170 frames of the render looked at (look/fin1/sheet0-10.jpg: 0.4 s into, the middle and the end of every shot, 1 s before the end of every question, first and last frame): every answer reveal shows the check on the right sign (NIGHT, HAZEL, WHOOSH, YES, NO, SAD, EYES, OWL, NIGHT, BIG, HEAD, QUIET, EYES); the rhyme shot and both tune shots as planned; the film ends on the logo with the whole cast.
- listen.py on the rendered file: -15.5 LUFS, true peak -1.4 dB, no clicks, no silences, key C (fit .93); picture looked at (out/za_ep40/za_ep40_listen.png): the one-frame level dip at about 320 s. With a speaking voice in the file it judges level, silences, tempo and balance only. listen.py measures, it does not hear.
- Thumbnail looked at full size and at 168x94 (look/thumb_168.png).
- AV1 encode (tmux, about 8:45-9:12 PM): cartoon/za_ep40.mp4, 336.0 s, 79.9 MB: --check4k 3840x2160, pace_check 0 stretches over 8 s (longest 6.8 s), MARK yes, BOOKENDS yes (beginning and end); corner sheet looked at (look/corner.jpg): the same as the render's.
- 68 frames of the AV1 file looked at (look/fin2/sheet0-2.jpg: the end of every shot, the middle of every question, rhyme and tune shot, first and last frame): every answer reveal as in the render; nothing new.
- review.py PASS (contact sheet studio/zoo3d/finished/review_za_ep40.png looked at). Hashtags `#TheAnimatedZoo #Owl #NocturnalAnimals #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep40.mp4`: OK TO UPLOAD (7 of 20 uploads in the last 24 hours by the commit log).

## Final file
- cartoon/za_ep40.mp4: AV1 4K (3840x2160), 336.0 s, 79.9 MB; review.py PASS.
- Plan entry studio/upload_plan_3d.json: status to_upload, Dec 13 2026 1:30 PM, title, description (no '<' '>', no AI, no "subscribe", the channel boilerplate, where the facts come from, the hashtag line last), tags, thumb brand/zoo/thumb_za_ep40.jpg (LOOK UP!), seconds 336.0.

## Defects found and fixed (stills, before the render)
- r1: words on Milo (THE WIND?, THE FROG?, HOO HOO! in Milo's try, A LITTLE SAD); answer signs over the eyes in the tree hole (hook question, eyes-or-ears question): the hole moved lower (y 380 -> 450) and the hook question's camera lower; the far eyes in the wind shot and the pond question out of the frame; Hazel cut at the left in the pond question; the idea bulb cut at the top; UP, UP, UP! on the branch; Milo near the watermark in the quiet copy-me; AN OWL! on the owl's head; AND BACK! on the owl's body (head-turn shot re-framed); fact board words over the night and day cards; owls' feet under the caption on the boards; BLINK! and FRIENDS! touching the owl's head; the tune shot's words on top of each other and Milo cut at the left (camera and timed words); the goodbye's words on the owl; the NOISY sign on the owl's head (the owl is out of that question shot); the tree-hole eyes stayed shut for up to a second in each blink (blinks are quick now).
- r2: Hazel cut at the left in the wind shot after its camera moved; SHHH and UP UP UP overlapping; YOUR TURN on Milo; owl's body under the caption on the eyes board.
- Thumbnail r1: a rectangular trunk drawn over the place's tree showed two trunks and a hard edge (the thumbnail now puts only the hole on owlwood's own trunk); Hazel's mouth cut at the bottom.

## Seen in the finished file and left
- At 175.7 s the owl fades in while the eyes in the hole are still fading out (a 0.4 s cross-fade): for a moment both show.
- The owl's head turn is a cross-fade from the face to the back of the head with a small tilt, not a real turning drawing.
- In the wide night shots Hazel's feet sit at the caption band's height (as in the earlier night adventures).

## Not checked / open
- Nobody has heard the voices, the hook score, the two tunes or the pronunciation (listen.py measures only). "Hoo" was checked only with the phonemizer (hˈuː).
- The owl is drawn like a great horned owl (ear tufts) but is not named as one in the film.
- pace_check's SAME SHOT line (cuts and camera moves only) reads 10 stretches over 8 s (longest 17.8 s); the gate (any visual change) passes, longest 6.8 s.
- No Short is made from an adventure. The first-30-seconds retention test of the main intro is not part of this run.
- The session's clock is the source of every time here.
