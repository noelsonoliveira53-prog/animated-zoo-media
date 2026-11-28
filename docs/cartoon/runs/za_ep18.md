# za_ep18 "Why Do Sheep Get a Haircut?" (cartoon adventure, Farm week 2: the second Clover story)

Theme title "Clover and the Woolly Haircut". Slot: Nov 30 2026, 5:30 AM ET. Claimed Nov 28 by the scheduled 3:07 PM adventure build
(https://claude.ai/code/session_014CFVfYpXxzThrSHCTxnQHR; claim commit ae88fac). Status: **to_upload** (not uploaded; the 6:31 AM daily run schedules it).
File: `cartoon/za_ep18.mp4`, AV1 4K 3840x2160, 352.2 s (321.8 s own content + the main intro at the beginning and at the end, 30.4 s), 84 MB.
Thumbnail: `brand/zoo/thumb_za_ep18.jpg` ("SO FLUFFY!", none of the title's words; fluffy Clover under the hot sun with heat lines, the same picture as the hook).

## Setup and claim
- The session's repo was already there (a full checkout of the old main, detached); it was moved onto the lean origin/main (`git checkout -B main origin/main`), so the light clone of the prompt was not run. 23 GB free, 2 CPUs. setup.sh and hyperframes@0.8.231 installed.
- `upload_guard.py --next adventure`: za_ep18, Nov 30 5:30 AM, "Clover and the Woolly Haircut", unfinished_first empty. The title was made a question for the viral packaging ("Why Do Sheep Get a Haircut?", 27 characters); the THEMES title is kept as theme_title.
- `upload_guard.py --audit` was NOT run in this session (the daily run runs it).

## Facts (read at the source today, about 3:35 PM ET, by the session's page reader; verbatim quotes in the episode's docstring)
- American Wool Council (American Sheep Industry Association), "Why sheep don't shrink when it rains..." (sheepusa.org PDF); Britannica Kids "sheep" and "wool".
- Said as facts: sheep with lots of wool get a haircut about once a year, in the spring, when it gets warm [AWC "annual", "spring when the temperature is warmer"; BK "each spring"]; the haircut does not hurt, it is like when you get your hair cut, and the wool grows back [AWC]; wool is twisted into yarn, and yarn can be made into warm sweaters [BK wool, AWC].
- NOT said as facts: tools, who cuts the wool, a lamb's age at its first haircut, that shade or water cools a sheep, the AWC heat-stroke sentence. The story says only that Clover "feels warm". The Sheep 101 page had no shearing link the reader could follow; it was not used.
- The premise in build_plan said Clover hides "under a bucket"; that was replaced by the water trough (hiding under a bucket could read as trapped).

## What was built and checked
- Episode `studio/cartoon/episodes/za_ep18.py` ("beat": True, the main intro after the hook and as the last four shots, Milo's `intro.SUBSCRIBE_LINE` goodbye as the shot before the closing intro; the story goodbye "Next time: Clover's Big Jump Over the Puddle! See you on the next adventure, friends!" has no "Bye-bye").
- Art `studio/cartoon/art_za_ep18.py`: new places hayyard, bigtree, trough, barn_day; new kinds lamb_shorn and sheep_mama_shorn (Clover's and Mama's same head, legs and parts with a short smooth coat); props heat, shade, woolpile, yarn, sweater, scarf, sandwich (drawn as a burger: the question says "burger"), cup. Reused: art2 farm, Clover (art2.lamb), art_za_ep16 sheep_mama, meadow and arrow, art_za_ep13 think_bulb. Voices as in za_ep16 (Clover af_bella pitch +4, Mama af_sarah).
- Story: hook (fluffy Clover and Mama on a hot day: "Why do sheep get a haircut?"), goal (haircut day; Clover loves her coat and wants to find a cool place herself), obstacle 1 (the hay bales: warm and stuffy), obstacle 2 (the big tree's shade moves with the sun; she follows it, still warm), obstacle 3 (the water trough: cool water, but a drink can not take off a woolly coat), low moment (she sits, warm and a little sad; Milo stays), solution (Mama comes out after her haircut: cool, it did not hurt, the wool grows back, a big soft pile; Clover's own idea: cool now, fluffy later; she chooses a little haircut, off screen, Mama with her), the rhyme said by Clover, the tune on instruments, warm ending (the yarn from her wool becomes a little scarf for Milo), recap questions, closing rhyme and tune, goodbye, like-and-subscribe. Nobody is hurt, lost, crying or trapped; no tool is shown.
- Plan check: exit 0 (run again on the newest main right before to_upload: exit 0), 352.2 s (main intro at 6.9 s and 336.6 s, 30.4 s together: own content 321.8 s), 63 shots, longest gap 5.21 s, nothing over 6 s, 6 own places + 3 boards, 15 questions (longest stretch without one 51.0 s), every story beat, words 677/677, sync 62/62 cuts on the half-beat, 8/8 songs on a beat, no suspect word, fails [].
- `listen.py --episode za_ep18` before the render: C major (fit 0.94), no clicks, no silences, tempo 95.2 vs 96. CLASH lines only the bed's E4 over F2 (47.4, 87.4, 117.4, 127.4, 197.4, 217.4, 307.4 s) and E4 + F4 at 307.4 s (bed); none inside the tune shots (254.1-264.4, 313.8-319.4 s). Picture looked at (`out/za_ep18/look/listen_episode.png`). listen.py measures, it does not hear.
- Stills: one still near the end of every shot in rounds 1 and 2 (`look/r1_*`, `look/r2_*`), round 3 of the 12 changed shots (`look/r3_0`), the middle of every shot (`look/mid_*`).

## Defects found in the stills (each fixed and seen fixed in a later round)
- Round 1: the after-haircut sheep looked almost the same as the fluffy ones (puffs only pulled in): redrawn as a short smooth coat, then made smaller again in round 3 (seen clearly different in r3 and in the finished frames).
- The heat lines vanished or jumped to the top of the frame in most shots: the wave tween set `y: -14` (absolute) and overwrote the prop's place; now `"-=14"` (logged for IMPROVE: tweens on a prop wrapper are relative).
- "A HAIRCUT?" under the channel mark (hook) and "A LITTLE LATER" over the mark: moved.
- Words touching Milo or heads: "SHH!", "A NEW IDEA", "A LITTLE SAD", "SLURP / YOUR TURN" (Milo cut at the top), "SPRING" and "GROWS BACK!" across the sheep's heads on the boards, the closing rhyme words and "HOORAY!" on Milo: moved; Milo moved low in the count and drink shots and left in the hooray tune.
- Clover standing inside Mama and the wool pile overlapping Mama and cut at the edge ("what will it become?"): places and camera changed.
- The walk-out after the haircut ended mid-walk, Clover over the wool pile, Mama cut at the edge; Mama cut at the left edge in the meadow walk-in: walks start earlier, end places changed.
- The scarf sat beside Mama's face and was missing in Milo's close-ups: now placed from Milo's body point in every ending shot.
- Thumbnail 1: heat lines through the words and feet cut by the bottom: words moved left, the lamb smaller (thumbnail 2 looked at full size and at 168x94).

## Render and finished file
- Render (4K, tmux, about 40 min): `--check4k` 3840x2160; `pace_check.py --max 8 --shots`: 0 stretches over 8 s without a visual change ("same shot" 7 stretches over 8 s, longest 18.5 s: board, question and tune shots); `watermark.py check`: MARK yes; corner sheet (`look/corner_tl.jpg`) looked at: under the mark only sky, sun, tree tops, board paper, barn planks and the corners of words and signs passing by; `bookends.py check`: intro at both ends.
- Frames of the render looked at (`look/fr_00..09.jpg`, 140 frames): middle and end of every shot (the intro shots too), every question 1.1 s and 0.3 s before its cut (the check mark is on the right answer each time), the count (ends on 3), the copy-me moments, the rhyme and both tune shots, the like-and-subscribe goodbye and the closing intro. The render matches the stills.
- AV1 `cartoon/za_ep18.mp4` (about 22 min): AV1 + AAC, 3840x2160, 352.25 s, 84 MB; `--check4k` passes. `listen.py` on the file: -15.5 LUFS, true peak -1.4 dB, no clipped samples, no clicks, no silences, picture looked at (`look/listen_file.png`, even level). With the speaking voice in the file it judges level and silences only. listen.py measures, it does not hear.
- `review.py cartoon/za_ep18.mp4`: PASS, contact sheet looked at (`studio/zoo3d/finished/review_za_ep18.png`; its first picture is the main intro's logo building up).
- `upload_guard.py cartoon/za_ep18.mp4`: OK TO UPLOAD (the clone is shallow: its 24-hour count is the commit-message count only; the daily run counts before uploading).

## Not checked
- How anything sounds: Milo, Clover and Mama's voices in these lines, the two tunes, how "haircut", "trough" and "Baa!" are said. listen.py measures, it does not hear. Noelson's ears decide.
- The AV1 file's frames one by one (the render's frames were looked at; the AV1 checks are 4K, listen, review's sheet). Watermark and bookends were checked on the render, not again on the AV1 file.
- The look of the after-haircut sheep and the four new places is a first look for the owner.
- A 9:16 version: none (an adventure has no Short).
- Small, kept: the heat lines are cut by the top edge in Clover's close-up "still so warm" (120 s) and touch the bottom of "STUFFY!" at the end of 75.9 s; the known iris-wipe dot (a small blue ring before an iris cut) shows at 65.3 s and in a few question shots; Clover's head dips only a little into the trough when she drinks.
