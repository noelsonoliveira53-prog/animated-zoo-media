# za_ep68 "Who Is Flying Under the Icy Sea?" (cartoon adventure, Arctic week: Poppy, Milo and a puffin)

Claimed and built Dec 20 2026, about 9:12 AM-11:20 AM ET, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfJcC48GTSM87cJt7v4).
The container came with a full clone of main already in place (not sparse); it was used as it was. The session was cut once during the first render (about 10:03 AM): the render was killed, its partial file deleted, and the render was started again at 10:04 AM.

Slot: 2026-12-23 5:30 AM ET. Status: to_upload. File cartoon/za_ep68.mp4 (AV1, 3840x2160, 373.5 s). Thumbnail brand/zoo/thumb_za_ep68.jpg ("SPLASH!").

## The story (FLOW)
Frame one: a puffin on the ice edge, bobbing and flapping, with Poppy walking in ("Who is flying under the icy sea?"); it hops into the sea, splash, and does not come up. Goal: Poppy wants to see where it went and say hello. Obstacle 1 (too shiny): the water only shines the sky back at her. Obstacle 2 (too quick): Milo spots it from the sky, but it dives each time Poppy pads close and pops up somewhere else; then it flies off to its cliff. Obstacle 3 (too high): the cliff goes straight up like a wall, and the bird goes into a hole at the top. Low moment: "I'll never get to say hello" (sad, no crying; Milo stays). Milo sees it fly back down to the sea, again and again; Poppy's own idea: lie down flat right at the water and keep very still. The little waves go smooth and she can see down: the puffin flies under the water (wings), steers with its orange feet, catches little fish one after another, and pops up beside her nose with a row of fish in its beak. It flies them to its cliff; Milo peeks into the hole: a fluffy puffling. Boards: lots of fish in its beak at once (counted to six); a burrow at the top of a sea cliff, the parents bring fish to the puffling. Poppy SAYS the rhyme, the tune on instruments under the water. Evening callback: Poppy lies still at the edge and a puffin dives in front of her nose, splash. Then the quiz, the goodbye, the like-and-subscribe line and the main intro.
Quiz (quiz.pick, seeded by the id), 3 questions: still or jumped (right sign LEFT); fish or snowball (LEFT); burrow or ice (RIGHT).

## Facts
Read at the source Dec 20 2026 about 9:20 AM ET through the session's page reader (quotes in the episode file's docstring): National Geographic Kids, National Geographic, Cornell Lab All About Birds, Audubon Guide, PBS Nature (stored copies of Dec 1-18), Canadian Geographic and Mass.gov (live). Audubon's Hog Island puffin FAQ redirected to another page and was NOT read; nothing comes from it.
Left out on purpose: dive depths, winter bill colour, exact fish counts, where puffins live (no page read says "Arctic", so the narration never says puffins live in the Arctic; the setting is Poppy's).
The puffling's colour (dark grey, fluffy) was not read today: it is a cartoon.

## Checks
- Plan check (`toon.py za_ep68 --plan`, FLOW gate included): exit 0, no fails, 0 lines copied from earlier episodes, 918/918 words placed, 54/54 cuts on the half-beat, songs 7/7 on a beat, longest stretch without change 5.84 s, 373.5 s with the two intros (30 s). One line was rewritten before that ("A row of little fish, all lined up!" had one word the aligner could not place).
- `listen.py --episode za_ep68` before rendering, picture looked at: no clicks, no silences, C major (fit .96). Two CLASH lines, neither inside the tune shot (266.9-276.9 s): B4 + C6 for 0.21 s at 313.7 s and E4 + F2 at 337.4 s (the lesson bed's known ones).
- The new drawings (puffin standing / floating / swimming, puffling, fish, boards) looked at alone before and after fixes (fish moved behind the bill so it shows, a grey line behind the eye that read as a second closed eye removed).
- Stills of every shot, end of shot and middle of shot plus 0.6/2.5/4.5 s, in 5 rounds (look/r1-r5). Fixed after looking: Milo's crest cut at the frame top in 8 shots (flight lines lowered, cameras widened); words on Poppy's face or head in 7 shots and on Milo in 4 (moved); Milo standing on Poppy's head and in front of her nose in 2 shots; half of Poppy at the left edge in 2 shots; the puffin cut at the frame top in the cliff shot; the far puffin too small; the board's fish shrunk to a tenth of their size (GSAP's scale on a group that carried its own transform: the fish now have an outer group for GSAP); the shine on the water invisible (made brighter). Each fix seen fixed in the next round.
- Render (4K, tmux, 10:04-10:42 AM): EXIT 0. "GSAP target not found" only for the engine's own cloud ids and #sN_milo-neck.
- On the render: --check4k 3840x2160; `pace_check.py <file> --max 8`: 0 stretches over 8 s (longest 7.5 s); informational SAME SHOT figure 15 stretches over 8 s (43%).
- MARK yes; corner sheet looked at (look/corner.jpg): sky, clouds, sun, iceberg tips and a board's border pass under the mark; no face, word or sign. BOOKENDS yes (beginning and end).
- 114 frames of the render looked at (look/fin_0-5.jpg: the middle and end of every shot plus the first 5 s), including all three quiz questions and reveals (both signs, then the tick on the right one with the wrong one gone), the rhyme shot and the tune shot.
- listen.py on the file, picture looked at: no clicks, no silences, -15.4 LUFS, true peak -1.4 dB, no clipping, C major (fit .95), no speech inside the tune shot.
- Thumbnail looked at full size and at 168x94 (look/th_small.png): one puffin flying under blue water, "SPLASH!" readable at that size, none of the title's words.
- Hashtags: #TheAnimatedZoo #Puffin #SeaBirds #PolarBear #KidsCartoon #KidsLearning.

## Not checked
- Nobody has HEARD the voices, the pronunciation or the tune. listen.py measures; it does not hear.
- The owner has not seen the new puffin, puffling, cliff or boards.
- Frames were looked at two moments per shot, not every frame.
- No 9:16 stills: an adventure has no Shorts.

## Defects found (for docs/IMPROVE.md)
- (za_ep68) A GSAP `scale` tween on an element that carries its own `transform="... scale(k)"` replaces k: the beak board's fish showed at a tenth of their size. FIXED (outer group for GSAP, the transform on an inner group), seen fixed in r4.
- (za_ep68) Milo's flying rig reaches about 300 px above his y at scale .66: a flight line at y 200-330 with a camera top near 0-100 cut his crest in 8 shots. FIXED before render.
- (za_ep68) sheet.py sorts the frames by name (frame-00..frame-105), so with more than 100 stills the sheet is out of time order; this build tiled them by time with its own script. LEFT (engine; not changed by a build).
- (za_ep68) LEFT, engine (already OPEN): the iris transition's blue-and-yellow disc shows over the picture in the last 0.25 s before an iris cut (seen over Poppy's face at 106.3, 158.5 and 174.4 s).
- (process) The session was shut down during the render (the tmux render died with it). The run note was written and pushed right after, before restarting.
