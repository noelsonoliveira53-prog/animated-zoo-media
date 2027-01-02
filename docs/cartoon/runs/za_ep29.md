# za_ep29 "Who Makes the Little Lights at Night?" (cartoon adventure) - run note

Built Dec 3 2026, about 7:30 PM - 10:45 PM ET, by the scheduled 7:23 PM adventure build (https://claude.ai/code/session_014CFVfVBcsf7f7eexSYzp9Q).
Slot: Dec 4 2026, 3:30 PM ET (from `upload_guard.py --next adventure`; unfinished_first was empty). Theme title "Hazel and the Little Glowing Lights" (Night forest week); the video title is the viral-packaging question. Status at the end: to_upload. Not uploaded (the 6:31 AM daily run does that).

Setup note: the session started with a full, non-sparse checkout already in place in /home/claude/animated-zoo-media; it was removed and the repo cloned light exactly as the task says (sparse checkout, cartoon/zintro.mp4 added). Disk stayed at about 25 GB free.

## Story and facts
Hazel (art2.hedgehog, voice af_sky as in za_ep17/19) and Milo. Tiny lights blink in the night forest; Hazel wants to find out who makes them. Obstacle 1, the starry hill: are they stars? No, the stars are far up, the lights are down low by the grass. Obstacle 2, the pond: is it the moon on the water? No, the moon does not blink or fly. Obstacle 3, the clearing: Milo's shiny feathers? No, they do not blink, and when Milo flies behind the bush the lights are still there. Low moment: every time Hazel runs close the lights fly away ("maybe I will never find out"; a little sad, Milo stays). Hazel's own idea: be very quiet and very still and wait in the tall grass; one light lands on her nose: a little beetle with a glowing tail end, a firefly. Rhyme said by Hazel, tune on instruments (two `~` tune shots). Nobody catches a firefly: Hazel says hello, the firefly flies off to its friends on its own.
Before the reveal the lights are drawn as lights only (no bodies), so the hook keeps its mystery; after the reveal they are little fireflies.
Facts read at the source today, Dec 3 about 7:45 PM ET (pages fetched by the session's page reader, quoted verbatim; quotes in the episode docstring):
- National Geographic Kids, Firefly: "Also known as lightning bugs, fireflies are beetles."; "...to light up the ends of their abdomen."; "Fireflies mostly use their light to "talk" to other fireflies and find a mate."
- National Geographic, Fireflies: "...these insects are actually beetles..."; "Fireflies have dedicated light organs that are located under their abdomens."; "Each blinking pattern is an optical signal..."
- Smithsonian Magazine, 14 Fun Facts About Fireflies: "...a type of beetle."; "...bioluminescent, meaning that they can produce their own light."
- Britannica Kids, firefly: "Despite their name, fireflies are not really flies—they are beetles"; "...located in the end segments of the insect's body."
- Mississippi State University MiMs fact sheet, Lampyridae: "Fireflies aren't flies at all! They're beetles!"; "Around 80% of fireflies are bioluminescent, meaning they make their own light."
Said on screen: fireflies are beetles, not flies; fireflies make their own light at the end of their body; fireflies blink their lights to talk to other fireflies.
Not said: anything about hedgehogs as a fact (no hedgehog page was read today; Hazel being awake at night is the story), that every firefly glows, what fireflies eat, mates.

## New files
`studio/cartoon/episodes/za_ep29.py`, `studio/cartoon/art_za_ep29.py` (places "starhill", "moonpond"; props firefly, swarm (lights only, or little fireflies with `bodies=True`), tallgrass, shine, bigstar (unused), lightboard, talkboard). No existing character, place or prop changed. No engine change.

## Checks done (and what they showed)
- Plan check: pass. 381.0 s file, own content about 351 s, 62 shots, 712/712 words placed, 61/61 cuts on the half-beat, 8/8 songs on a beat, longest stretch without change in the plan 5.2 s. Every question and copy-me shot ends on a pull-out at least 16% wider (a loop at the end of SHOTS), after the Dec 2 IMPROVE note.
- `listen.py --episode` before the render: key C, no click, no silence; CLASH lines only E4 over F2/F3 (the bed's known colour) at bar changes and B4+C6 0.26 s at 53.4 s and 84.4 s (bed under spoken questions); none inside the two tune shots (291-301 s, 344-349 s). Picture looked at.
- Stills: one at the end of every shot (round 1, 62 shots), all again after the fixes (round 2), the changed shots (rounds 3-7), a still in the MIDDLE of every non-intro shot (questions with both signs up, moving shots), and the end of every question and copy-me shot after the pull-out change (round 8), the new hook (round 9). Sheets in studio/cartoon/out/za_ep29/look/.
- Render 1 (4K): 3840x2160, MARK yes, BOOKENDS yes, but pace_check --max 8 FAILED: 10.5 s at 0:00-0:10.5 (the hook and the hook question: same place, nearly the same camera, only small lights blinking and two words). Its frames were looked at in full (77 frames) before the second render: nothing else to fix.
- Render 2 (hook: a real push-in 1300 -> 960 wide with Hazel scurrying in, the question cut to a wide 1700 view): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 8.0 s); MARK yes, corner sheet looked at (only words and signs near the corner, nothing under the mark); BOOKENDS yes.
- Frames of render 2 looked at: the end of every non-intro shot plus the middle of every question, copy-me, rhyme, tune and hook shot (77 frames): every answer reveal shows the check on the right sign; words clear of faces.
- The blue disk with a yellow middle seen in frames 0.25 s before every iris cut (and in review.py's last tile, over Milo before the closing intro) is the engine's standard iris transition (#iris in toon.py, 0.7 s), the same in every episode; not changed.
- listen.py on the finished file: -15.4 LUFS, true peak -1.3 dB, no clicks, no silences, key C; picture looked at. listen.py measures, it does not hear: how the voices, the tunes and the pronunciation sound has not been judged by anyone.
- AV1 encode to `cartoon/za_ep29.mp4` (87 MB, 381.0 s, av1 + aac): --check4k 3840x2160, MARK yes, BOOKENDS yes, review.py PASS (contact sheet looked at).
- Thumbnail `brand/zoo/thumb_za_ep29.jpg`: Hazel with a glowing firefly on her nose, the moon, "GLOW!" (none of the title's words; thumb.py's check passed). First version had the firefly over her snout and mouth: moved up onto the nose. Looked at full size and at 168x94.
- Hashtags `#TheAnimatedZoo #Firefly #Hedgehog #KidsCartoon #KidsLearning` (hashtags.py --check OK). `upload_guard.py cartoon/za_ep29.mp4`: OK TO UPLOAD (10 uploads in the last 24 h by the commit log). Title checked against every plan title with same_topic(): no collision.

## Defects found and fixed
- Stills r1: the far-away lights were drawn as little bugs, which gave away the answer in the hook: the lights are now only glows until the reveal (swarm `bodies=False`), little fireflies after it.
- Stills r1: lights on Hazel's eye and face (starry hill, clearing), on Milo's face (dusk question, clearing question, closing rhyme, the end tune) and under words (firefly rhyme): the groups moved, Milo moved in those shots.
- Stills r1: the NO sign on Milo (question about his feathers): Milo moved under the sign's row to the left.
- Stills r1: the tall grass hid Hazel's face in the waiting, reveal and song shots: the grass is now 70-118 high instead of 130-210.
- Stills r1: Hazel cut at the left edge in "tiptoes to the water" and almost out of "it is the moon" (camera centred on the moon): cameras widened and moved.
- Stills r1-r2: the caption on Milo's feet in "the stars are far up", then (r3) the DOWN LOW word on his body: Milo's camera lowered, the word moved left.
- Stills r1: A ROUND LIGHT on the moon; SIT DOWN close to Milo's crest; ONE close to the mark's corner: moved.
- Stills r2: the sparkles of Milo's shiny feathers sat on his eyes: moved beside his wing.
- Stills r1: the lightboard's arrow ended far from the glowing end: moved 150 to the right.
- Stills r6: Milo cut at the right edge at the end of the closing rhyme (the cam2 pushed in): cam2 is now a pull-out.
- Render 1: pace_check 10.5 s in the hook (see above): a fourth adventure to lose a render to an 8 s stretch, this time in the hook, not a question: two hook shots in one place need a different framing and a real camera move, small blinking lights do not count as a change.

## Not checked / open
- Nobody has heard the voices, the two tunes or the pronunciation (listen.py measures only).
- No Short is made from an adventure (as for every adventure).
- The first-30-seconds retention test of the main intro is not part of this run.
- "bigstar" in art_za_ep29.py is drawn but not used in the film.

