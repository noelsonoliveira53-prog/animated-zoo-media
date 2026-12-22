# za_ep72 "Who Is Dancing Inside the Little Wooden House?" (cartoon adventure, Farm week: Clover, Milo and the honeybees)

Claimed and built Dec 22 2026, about 9:05 AM - 1:25 PM ET, by the scheduled 8:43 AM adventure build (https://claude.ai/code/session_014CFVfYFPriRRovemFa7QY).
The container came with a full clone (49 GB, 12 GB free): it was deleted and the light clone of docs/CARTOON_RUN.md made instead.

Slot: 2026-12-24 3:30 PM ET. File cartoon/za_ep72.mp4 (AV1, 3840x2160, 364.1 s, 87 MB). Thumbnail brand/zoo/thumb_za_ep72.jpg ("WIGGLE!").

## The story (FLOW)
Frame one: the honeybee herself, big, doing her waggle dance on the golden comb with her sisters round her ("Who is dancing inside the little wooden house?"). Goal: the little wooden house at the edge of Clover's meadow hums all day; Clover thinks it's a party and wants to know what it's about. Obstacle 1 (too small): the door is a thin crack, smaller than her ear. Obstacle 2 (can't hear): the wind rolls over the meadow and mixes the hum up. Obstacle 3 (too close, too bouncy): she bounces up close and the visitors zoom away. Low moment under the big tree ("nobody wants a bouncy lamb at their party", sad, no crying). From way back the bees don't zoom away; Clover's own idea: stay well back and watch. Milo sees in through the house's little round window: thousands of bees and one dancer. Facts shown as they are said. Clover: "It's directions!"; staying well back, they follow the bees to a hill of clover ("named after me!"). Nectar sipped with a long tongue, pollen on the back legs from flower to flower, honey made from nectar, clover great for bees. Clover SAYS the rhyme, the tune on instruments. Callback at sunset: the bees fly home and the house hums just like this morning; Clover does her own wiggle dance to show Milo the way. Quiz, goodbye, like-and-subscribe, the main intro.
Quiz (quiz.pick, 3 questions): NOSE or LEGS (right), WELL BACK or CLOSE (left), RAIN or FLOWERS (right).
Changed from the premise: the dance is seen through a little round window drawn in the hive box (a story choice; no fact about hives is said with it). Stinging is never shown or said; nobody touches the bees or the hive.

## Facts
Read at the source Dec 22 2026 about 9:15 AM ET through the session's page reader (quotes in the episode file's docstring): ASU Ask A Biologist (Bee Dance Game), PBS NOVA (Hive Communication), University of Sussex LASI (dance language; how bees make honey), Wikipedia (Waggle dance), Natural History Museum London (What is honey?), Indiana DNR Kids (Honeybees), Live Science (How do bees make honey?), University of Colorado Museum (Honey bee FAQ), BeeSpotter (Honey). The ASU waggle-dance page came back cut short and is not used; PBS Kids Plum Landing loaded but had no bee text.
Said: thousands of bees in a hive; the waggle dance inside the hive tells where flowers are; she wiggles as she walks straight, then circles round; the way she walks shows which way to fly, the longer she wiggles the farther the flowers; the others smell the flowers on her and get a taste of nectar; long tongue like a straw; pollen in baskets on the back legs, flower to flower; honey from nectar; clover is great for bees.
Not said on purpose: what makes the hum (no page read says it), stinging, the queen, wax, the sun as the dance's reference, numbers of bees.

## Checks
- Plan check (FLOW gate included): exit 0, no fails, 806/806 words placed, 53/53 cuts on the half-beat, songs 7/7 on a beat, 364.1 s with the two intros, 0 lines from earlier episodes.
- listen.py --episode before the render, picture looked at: no clicks, no silences, C major (fit .96). CLASH lines at 304.3 s and 324.7 s (B4 + C6, about 0.2 s, quiz shots) and 337.4 s (the lesson bed's E4 + F2); none inside the tune (258.75-268.75 s).
- Stills (16:9, middle and end of every shot; start, middle, end or more for fixed shots) rounds r1-r10 in out/za_ep72/look. Fixed after looking: the bee crowd covering the dancer in the hook (crowd with an open middle, dancer bigger), the hive in front of the barn (moved), bees too small to see, words on Milo (WHOOSH, WAY BACK HERE, SHHH, CLOVER!, THANK YOU CLOVER, WELL BACK, the tune's words), Milo's crest cut at the frame top (4 shots), the bee hovering off the flower with no tongue (lands, a tongue prop shows), wind streaks across Milo's face, THIS WAY! on Clover's head (taken out), Clover cut at the left edge.
- Render 1: pace_check failed (tune shot 258.5-268.5 s, 10 s: small words and bees do not count). 138 frames looked at (look/fin1_*: start, middle, end of every shot), all three quiz reveals with the tick on the right sign. Fixed: tune shot camera push, bigger words, a third word.
- Render 2: pace_check 0 over 8 s; the watermark corner sheet showed Milo's head under the mark at 4:20-4:25 (tune shot). Fixed: Milo moved lower and away from the corner.
- Render 3 (final, EXIT 0): --check4k 3840x2160; pace_check 0 stretches over 8 s (longest 6.8 s; SAME SHOT 36%, informational); MARK yes, corner sheet look/corner3.jpg looked at (bees, sky, tree, comb; no face or word under the mark); BOOKENDS yes at both ends; tune shot frames looked at (look/fin3_tune.jpg). Every other shot is the same as render 1/2, whose frames were looked at.
- listen.py on the file, picture looked at: no clicks, no silences, -15.3 LUFS, true peak -1.4 dB, no clipping, C major (fit .94).
- AV1 encode (EXIT 0): --check4k, MARK yes, BOOKENDS yes; 19 frames of it looked at (look/av1.jpg).
- Thumbnail looked at full size and at 168x94: one big smiling bee on golden honeycomb, "WIGGLE!" (thumb.py: none of the title's words).
- review.py PASS (no spec to check words against); contact sheet studio/zoo3d/finished/review_za_ep72.png looked at.
- hashtags.py --check OK: #TheAnimatedZoo #Honeybees #Bees #FarmAnimals #KidsCartoon #KidsLearning. Description: no '<' '>', no "AI", no "subscribe", the fact-check line, the sources.
- upload_guard.py cartoon/za_ep72.mp4: OK TO UPLOAD (12 of 20 uploads in the last 24 h by the commit log); --audit 0 failures. Status: to_upload.

## Not checked
- Nobody has HEARD the voices, the pronunciation ("waggle", "honeybees", "nectar") or the tune. listen.py measures; it does not hear.
- The owner has not seen the new drawings: the little wooden house, the clover hill, the dance path and the crowd of bees (the bee itself is Gizmo Explains' gc_ep06 drawing).
- Frames were looked at two or three moments per shot, not every frame. No 9:16 stills: an adventure has no Shorts.
- PLAYBOOK.md's long Cartoon section and all of docs/IMPROVE.md were not read end to end: the newest IMPROVE entries, CLAUDE.md, docs/CARTOON_RUN.md, quiz.py and za_ep71's run note were.

## Defects found (for docs/IMPROVE.md)
- (za_ep72) A tune shot with only small bees moving and words of size .44 failed pace_check at 10 s even with the dancing; a camera push and words of .8-.9 fixed it. FIXED (one extra render, about 47 min).
- (za_ep72) A flier placed at the top left of a tune shot ended under the watermark when the push-in tightened; the corner sheet caught it, stills did not. Check the corner at the END of every push-in. FIXED (one extra render).
- (za_ep72) Props are drawn in front of actors: wind streaks crossed Milo's face; a dense crowd prop hid the main bee (crowd now has an open middle). FIXED.
- (za_ep72) A cue on a word said three times ("Boing, boing, boing!") needs ":3" on the last; "clover ... Clover!" needed ":2". FIXED before the plan run.
- (za_ep72) LEFT: in the door close-up (0:56-1:02) a bee and a strip of the barn are cut at the frame edge; Milo's feet show at the frame top for a moment as he flutters down (2:01); a bee crosses Clover's head for a moment in the tune shot; the iris transition's disc (old open defect) shows at iris cuts.
- process: the scheduled task's repository setup again made a full 49 GB clone; the light clone was made by hand.
