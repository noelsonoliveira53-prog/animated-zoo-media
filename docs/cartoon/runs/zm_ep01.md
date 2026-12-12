# zm_ep01 "What Can You Do? Animal Friends Song! Sing With Milo" (the first 2D sing-along, the DEMO of the series) - run note

Owner, Dec 11 2026 3:52 PM: "let's create a new daily update series ... a sing daily video the same way we had the 3D but this is 2D produced
and uploaded on the channel daily, treat this as a new automation, an increase on top of what we have, create the first one and show me a demo".
Session: https://claude.ai/code/session_014CFVfVuQKcnZwKkabBsmrF. Nothing was uploaded; no browser was used. On the PC: three song jobs copied
into `ZooBlender\jobs\`, a new `ZooBlender\zoo3d\worker.py` (below), log files read.

## STATE (Dec 12, 7:30 AM ET): NOT FINISHED. The cartoon is built; the song is not sung.
Plan entry `cartoon/zm_ep01.mp4`: "in_production", format `cartoon_song`. The series is not approved: when the file is finished it becomes
"hold_review", and it is uploaded only after the owner has watched it and said yes (`studio/cartoon/SONG_SERIES_APPROVED`).

**Where it stopped.** Three takes were copied to the PC at about 7:44 PM (`zm_ep01a/b/c.song.json`, seeds 1201/1202/1203). worker.log and
acestep.log, read at 8:47 PM:
- 19:45:47 take a accepted; the music was generated in 31 s (19:49:57).
- 19:49:58 "Effective free VRAM before VAE decode: 0.03 GB" (the same step had 1.44-1.90 GB on Nov 16-20), "auto-enabling CPU VAE decode".
  No "VAE decode completed" line after that: the last step had not finished at 8:47 PM, and nothing new was in the engine's audio folder.
- 20:15:49 "zm_ep01a: song timed out"; take b accepted, timed out 20:45:50 (it never ran: it waited behind take a's decode); take c accepted
  20:45:50. status.txt at 9:05 PM: "SONG zm_ep01c 2026-12-11 20:45:50". `songs_out\zm_ep01a` and `zm_ep01b` exist and are empty.
- Which program held the graphics card was not seen: this session had no command line on the PC, only files.
The owner was told at 8:55 PM what to do: close what uses the graphics card, close the window "ZooBlender render worker", start
START_RENDER_WORKER.bat again.

**Checks after that (the same files read each time): nothing changed.**
- 9:50 PM, 11:20 PM (Dec 11) and 7:30 AM (Dec 12): the song engine's log has no line after 19:49:58 except the tasks the worker keeps
  queuing behind the stuck step (23 of them by 7:30 AM); the worker is still the one started on Nov 14 (no "worker started" since, so the
  new worker.py has not run), cycling a, b, c with a 30-minute timeout each (status.txt at 7:30 AM: "SONG zm_ep01c 2026-12-12 07:18:20");
  `songs_out\zm_ep01a|b|c` are empty. The step that fell back to the processor had not finished after 11 hours 40 minutes.
- 7:30 AM was the last scheduled check. The next step starts when the owner says the worker window was started again (closing the window
  also ends the stuck engine and its queue). Then read worker.log: the new worker writes what it does with the song engine.

**To finish it (docs/SONG_RUN.md steps 3 to 8):** when `songs_out\zm_ep01a|b|c\SONG_DONE` exist, stage each take's song.mp3, words.json and
words_tx.json, run song_timing.py with --report on each, choose the take, replace `studio/cartoon/songs/zm_ep01_timing.json` (now a
STAND-IN: even, invented word times, marked "STAND_IN": true; toon.py refuses to render with it) and write `studio/cartoon/songs/zm_ep01.mp3`
(not in the repo yet), write the chosen seed into songs/zm_ep01.song.json, then: plan check, stills of every shot again (the real line
lengths move every cut; breaks over 6 s need a "~" shot), render in 4K, the checks, the demo to the owner.

## What exists and was checked
- Lyrics: 33 lines (chorus, three verses, two pre-choruses, a call-and-response bridge, a last chorus that hands over to the child, an
  outro). Facts read at their sources on Dec 11, about 7:50-7:55 PM ET; the quotes and what is NOT sung are in the episode file's header.
- Engine: toon.py's song mode (`song=` shots timed from the sung words, cuts on the song's half beat, "b:N" beat cues, bounce/sway/flap,
  two singers' mouths with `also=`, the lesson bed silent under the song, the song laid over the film's sound at 48 kHz stereo and matched
  in loudness to Milo's spoken hook), `song_timing.py`, plan rules for "kind": "song". Checked that normal episodes are untouched: the plan
  output of za_ep49 and zc_ep41 is the same with the old and the new toon.py (the timing file gains one key, "song": null), and the page
  toon.py builds for za_ep49 (index.html, 1.5 MB) is byte for byte the same.
- Episode: 43 shots (hook, 4 intro shots, 33 song shots, the goodbye, 4 intro shots), 12 places. Plan check with the stand-in timing: the only
  fail is the stand-in itself; 46/46 words placed; song under way at 18.9 s. 40 of 42 cuts on the half-beat: not looked into yet (the two
  seams between the film's 96 and the song's 116 beats a minute are the likely ones).
- Stills, with the stand-in timing: every shot looked at in three rounds (sheets r1, r2, r3) and fixed: title words on Milo, captions on
  Hazel and on feet, half characters at the edge of the close chorus views, Milo cut at the top in two shots, pills on captions, "THANK
  YOU!" and "YOU!" cut by the camera's drift, Mango hanging with no branch (moved to the canopy), "MANGO!" on her head, camel ears in
  Milo's close-ups. The "BY HER TAIL" shot was looked at on its own afterwards (three stills): the top edge cut Milo under the
  watermark, then his crest touched the mark; he now hovers under the branch, whole and clear of the mark and of the word.
- Thumbnail (thumb.py, "YOUR TURN!", none of the title's words): looked at; Mango hanging by her tail in the canopy.
- The sound path: tested with a test tone in place of the song (the tone laid at 18.92 s, 48 kHz stereo file written). Not a test of how
  the song sounds.

## Not done
The song (nobody has heard a note of it: it does not exist yet), the real timing, listen.py, the render, every check on a finished file,
the AV1 file, review.py, the hashtag line, the demo.

## The PC's worker (changed Dec 11, 8:53 PM; read back from the PC, same md5 as the repo's studio/zoo3d/worker.py)
It takes effect when the worker is started again. New: it reads the song engine's log and, when the engine falls back to the processor
for the last step, stops the engine, writes "WAITING_GPU <id>" in status.txt, logs nvidia-smi's free memory and the programs on the card,
and tries again 10 minutes later; it stops the engine after any 30-minute timeout (a stuck song no longer blocks the next one); it stops
the engine when no song is waiting (it had been loaded on the card since Nov 16); a process on the engine's port is stopped only when its
path or command line names acestep. Tested in the cloud with stand-ins for netstat, taskkill, powershell, nvidia-smi and the engine's
replies. NOT tested on Windows.

## The daily task
"Animated Zoo sing-along (Sing With Milo, daily build)", trig_014HNJwohRBebYq3C4UpXeAB, 3:13 AM ET, switched OFF. It has no PC folder
attached and must be created again with `Documents\ZooBlender` attached before it is switched on (docs/SONG_RUN.md, the gate).
