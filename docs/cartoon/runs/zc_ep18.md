# zc_ep18 "Who Lives on the Ice?" - run note (scheduled 1:17 PM lesson build, Nov 28 2026; session in the commits' Claude-Session line)

Nothing was uploaded; no Studio, no browser, nothing on the PC. The 6:31 AM daily run schedules the four files.

## Why this title
`upload_guard.py --next lesson` (1:20 PM ET): unfinished_first empty; Arctic week "Who Lives on the Ice?", id zc_ep18, lesson Dec 5 9:30 AM,
Shorts Dec 6 11:30 AM / Dec 7 11:30 AM / Dec 8 7:30 AM (each on its own day; the guard skips days that carry 'bear'). Claimed in commit 9ace306.
No other upload on Dec 5-8 is about a seal, walrus, fox, penguin or bear (plan files read).

## What exists
- `studio/cartoon/episodes/zc_ep18.py` ("beat": True; `*intro_shots()` right after the hook and as the last four shots; the shot before the closing
  intro is Milo saying `intro.SUBSCRIBE_LINE`; the goodbye before it is "Thank you for meeting your neighbours, Poppy! Have a happy day on the ice!",
  no "Bye-bye"). Cold open: Poppy on the ice beside a penguin with a "?" ("Who lives on the ice with Poppy? Is it a penguin?").
  Part 1 the ringed seal (breathing hole, claws, resting), part 2 the walrus (tusks are teeth, pull onto the ice, whiskers, both parents have
  tusks), part 3 no penguins (the round world: Poppy at the top, penguins far away in the south) and the Arctic fox (white winter coat, grey-brown
  summer coat, furry feet like snow boots, tail like a blanket). Quiz of three, recap with all four animals.
- New art only in `studio/cartoon/art_zc_ep18.py`: new rigs "seal", "walrus", "arcticfox", "arcticfox_summer" (registered there); props ice_hole
  (the seal's head comes up through it), flipper_claws, tusk_climb, walrus_face, world_poles, no_penguin (zc_ep14's penguin drawing with a red
  cross over its body, not its face), snowflake, sun_icon, fox_paw (paw = snow boot), fox_curl. Poppy, the penguin drawing and the Arctic places
  are reused unchanged.
- Engine change (smallest): `studio/sing/sing.py` fix_pron sends "ringed" to the voice as "ringd" (phonemizer gave ɹˈɪŋɡd, "ring-g-d"; after the
  change ɹˈɪŋd). Captions keep the spelling. No other episode file contains "ringed" (grep), so no older voice line changes.
- Files: `cartoon/zc_ep18.mp4` (AV1 4K, 373.3 s: about 343 s own content + the main intro at both ends), `cartoon/zc_ep18_short1.mp4` 91.5 s,
  `_short2.mp4` 87.2 s, `_short3.mp4` 93.0 s (2160x3840 H.264, copied byte for byte from the render, cmp). Thumbnails `brand/zoo/thumb_zc_ep18.jpg`
  (NO PENGUINS?!: Poppy and a penguin, the first shot's picture), `brand/zoo/shorts/thumb_zc_ep18_short1..3.jpg` (PEEKABOO! seal in its hole /
  CLIMB! walrus tusks on the ice / NOPE! the world with Poppy on top and a penguin at the bottom).

## Facts (read Nov 28, about 1:35-1:45 PM ET, by the session's page reader; verbatim quotes in the episode file's header)
Used: NOAA Fisheries "Ringed Seal" (verbatim only for its first ~40k characters; only one sentence from that part is used); Alaska Department of
Fish and Game Wildlife Notebook "Ringed Seal" (PDF, whole); PBS Nature "Walrus Fact Sheet"; SeaWorld "Walrus"; WWF-Canada "Ten wildest facts about
walrus"; Columbus Zoo "Arctic fox"; National Geographic Kids "Arctic fox"; National Geographic "Arctic and Antarctica wildlife myths explained";
Discover Wildlife "Why aren't there any penguins in the Arctic?"; Aurora Expeditions "Why are there no penguins in the Arctic?".
Wording kept inside the sources: "penguins live far, far away, in the south" (Discover Wildlife names the Galapagos penguin on the equator, so not
"only at the bottom of the world"); "polar bears and penguins live far, far apart" (not "never meet"); seals "come up at their hole to breathe"
(ADF&G "breathing holes"); NOAA "the most common Arctic seal" said as "the most common seal in the Arctic".
Not said: walrus weights, seal diving depths, pups, anything about hunting or what polar bears and foxes eat (no predation on screen), the penguins
brought to Norway in 1936 (Aurora Expeditions).
Kid safety: copy-me moves are a big breath in and out, scratching the air like claws, lying down and stretching, two fingers down like tusks,
wiggling your nose, pointing to white and brown things, stamping your feet, curling up small. Nobody hunts, is hurt, lost, crying or trapped.

## Checks before the render
- Plan check: no fails, 373.3 s; parts 88.8 / 84.1 / 88.8 s; 711/711 words placed; all 78 cuts on the half-beat; 6/6 intro tunes on a beat; no
  suspect word; longest stretch 5.2 s. First version was 288 s own content (parts 66-70 s) and "Shh!" was a suspect word: 12 shots added, the line
  changed to "Sleep tight!".
- Phonemizer checks: walrus, walruses, Arctic, neighbours, Peekaboo, tusks, whiskers, breathe, grey (right); ringed (wrong, fixed in fix_pron).
- listen.py --episode BEFORE rendering: key C (fit 0.98), no click, no silence, tempo 95.0; CLASH lines only E4 over F2 at the bed's bar changes
  (77.4 ... 277.8 s, the known E-over-F of the lessons' bed); none inside a tune (the only tunes are the two intros). Picture looked at.
- Stills 16:9 of every shot (round 1, 79 stills) and changed shots (rounds 2-3); 9:16 stills of every shot of each Short (round 1) and the changed
  shots (rounds 2-4). Fixed: Poppy half in the frame on the hole shots (hidden there); the seal and the hole at the bottom edge of the hole camera
  (camera moved); ring numbers off the rings; the claws board read as a leaf (redrawn: the seal in its hole with both flippers' claws on the rim) and
  its head cut at the top; the walrus tusks cut at the bottom of the head close-ups; the tusk-climb board's tusks hidden under the muzzle, then
  pointing sideways (redrawn: head above the ice, tusks down on the ice top); the walrus face and whiskers too small, FOOD! cut at the top; the
  penguin's feet cut, then the red cross over its face (moved to the body); the world board's penguin cut at the bottom; the snowflake on the
  fox's ear, then under the watermark (16:9) and at the 9:16 edge; WINTER!/SUMMER! cut at the bottom; the paw board unreadable (redrawn as paw =
  snow boot); the recap animals inside each other (re-spaced); 9:16: captions on the seal (higher view), IN!/OUT! and WHITE!/BROWN! on Milo's
  crest (side by side), walrus tail cut by the 9:16 push-ins (pull-outs instead), the NO sign over the penguin's face (smaller, lower), snowflake
  and sun stacked on one spot (each its own 9:16 place).

## Renders and checks on the finished files
- Lesson (one render): --check4k 3840x2160, pace 0 stretches over 8 s (longest 7.2 s), MARK yes, corner sheet looked at (sky, boards, gate post;
  the iris disc at 5:55), BOOKENDS yes (both ends), frames at the middle and end of every shot looked at (all 9 answer reveals included),
  listen.py -15.6 LUFS, true peak -1.4 dB, no clicks, no silences, picture looked at. AV1 `cartoon/zc_ep18.mp4`: see the last section.
- Short 1: render 1 failed pace (8.2 s at 0:00-0:08: the hook and the next shot had nearly the same 9:16 camera on the hole; ripples do not count).
  Fixed with a wider 9:16 camera on "neighbour 1"; render 2: 0 stretches over 8 s (longest 6.0 s). Short 3: render 1 failed pace (9.8 s at
  1:18-1:28: "say it" and "question 3b" had the same 9:16 view of the fox); fixed with a closer 9:16 view on "say it"; render 2: 0 over 8 s
  (longest 6.5 s). Short 2: one render, 0 over 8 s (longest 7.2 s).
- Each Short (final files): --check4k 2160x3840, MARK yes, corner sheet looked at, frames at the middle and end of every shot looked at (every
  reveal), listen.py about -15.3 LUFS, true peak -1.3/-1.4 dB, no clicks, no silences.
- Thumbnails looked at full size and the lesson's at 168x94 (first versions of the three Shorts' thumbnails had the object too small: reframed;
  NOPE! touched the penguin's feet: moved).

## Not checked / for the owner's ears and eyes
- listen.py measures, it does not hear: nobody listened. "ringed", "walrus", "Arctic", "Peekaboo" checked by phonemes and word alignment only.
- New art the owner has not seen: the seal, walrus and Arctic fox rigs, the ice hole, claws board, tusk climb, walrus face, the round world with
  Poppy and a penguin, the paw = snow boot board, the curled-up fox.
- Seen in the frames and LEFT (minor, a re-render costs 50 minutes): on "count whiskers" (16:9, about 2:48) the walrus face's top is cut by the
  push-in and the numbers 2 and 3 sit close together; on "both have tusks" (Short 2, 9:16) the caption touches the walrus's tail tip. The iris wipe
  starts as a disc in the last frames before parts 2 and 3 (engine behaviour, as zc_ep16/17).
- Ringed seals have five claws on each front flipper; the claws board draws five per flipper but no line counts them.

## Defects for docs/IMPROVE.md (the daily run folds them in)
- 2026-11-28: Two shots in a row on the same subject with the same 9:16 camera fail pace_check in the Short (zc_ep18 Short 1 hook + "neighbour 1",
  Short 3 "say it" + "question 3b"; ripples and wobbling signs do not count as a change): every consecutive pair of shots on one subject gets a
  clearly different 9:16 framing (at least 20% wider or narrower), checked in the plan before the render.
- 2026-11-28: The voice read "ringed" as ring-g-d: FIXED in fix_pron (ringd), phonemizer ɹˈɪŋd.
- 2026-11-28: A 9:16 push-in (pcam2 narrower than pcam) on a wide animal (walrus, 1015 units at scale .9) cuts its tail by the end of the shot:
  wide animals get 9:16 pull-outs only.
- 2026-11-28: A face-on board prop whose top is near the frame under a push-in cam2 loses its top by the shot's end (count whiskers): check the
  END still of every push-in board.
