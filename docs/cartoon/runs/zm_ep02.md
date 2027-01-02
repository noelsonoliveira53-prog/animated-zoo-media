# zm_ep02 "How Do You Say Hello? Animal Hello Song! Sing With Milo" - run note

## JAN 1 2027: the song is sung, the video built and checked (session_014CFVfVQqrnf48UErb7f5Pw)
- **PC.** The run started again with no connected folder; asked for `Documents\ZooBlender` once, allowed at once (8:00 PM ET). The worker was running. Takes a, b, c had been sung at 6:11-6:16 PM the same day, d and e at 8:00-8:03 PM.
- **Takes.** b, d, e have bad lines; **a (seed 2101) has none: 33 of 33 lines, heard_mean 0.986, 116.00 bpm, beats within 0.6 ms. a is used.** The listening model wrote "up off" for "a puff" and "by" for "baa".
- **Cut.** One 4-bar phrase (8.28 s, 118.02-126.30) out of the 20 s ending with song_cut.py; likeness at the join 0.52, no click measured. Song 128.7 s, D major.
- **Episode.** 39 song shots: six new "~" shots (dance break 2, "READY?" 1, ending 3). Stills of every shot looked at with the real timing. Fixed and looked at again: words on the watermark in the chorus close views,
  Poppy's and Clover's faces touching in the row, PUFF! on the mum's ear, HUG! and LOW! placement. **Mango's wave could not be seen** (that arm goes up behind his head and Tumble): he waves with the other, open
  arm now, a little longer, and "Wave your hand, high and low" is a close shot of him.
- **Two renders.** 1st: the goodbye 8.2 s without a change (pace_check). "LIKE!" put in its middle. 2nd: longest stretch 6.8 s. 3840x2160, 173.2 s, mark yes, intro at both ends, review.py PASS.
  Looked at: 94 frames of the 1st render (two a shot) and the mark's corner sheet, 17 frames of the encoded 2nd (goodbye, every chorus); the captions light up on "trunk", "Hazel" and "snug!" at their times. topcut.py named "Hazel sniffs": a false read on a night shot, Milo is whole.
- **Sound, measured, not heard by anybody:** no clicks, no silences, -13.5 LUFS, true peak -1.0 dB. listen.py's "outside the key" lines are the main intro (C major).
- **Left:** in the last wide shot Mango's hand touches the left edge for a moment (2:25); the iris disc into the first intro (engine); WHO IS HERE? / LET'S GO! cover Milo's feet.
- **Upload:** r7lkiyO0Fls, scheduled for Jan 2 2027, 4:30 PM ET, made for kids, custom thumbnail, playlists Every Episode and Sing With Milo (read back after a reload). The Browser pane was hidden: done by script with the
  requestAnimationFrame shim of docs/PLAYLISTS.md; only the time was typed.
- Facts were read on Dec 23, when the lyrics were written; not read again on Jan 1.

(What follows is the notes of Dec 23-24.)

Session session_014CFVfZB6DodRNEHiCofZXX (song task, Dec 23 2026, started 3:36 AM ET).

## STATE (Dec 24, 5:31 AM ET): STILL NOT FINISHED, waiting for the PC folder (session_014CFVfXPHPgoR3mtLLmnYDq)
The PC answers, `connectedFolders` is empty again and reading ZooBlender\status.txt is refused, so whether the render worker runs is not known.
The folder was asked for once at about 5:28 AM; nobody was at the PC, the prompt stays open there about two hours (to about 7:28 AM). An Allow counts for this run
and every later one. Noelson was notified. Done meanwhile: entry moved to Dec 24 4:30 PM, session set up, the three job files prepared
(not on the PC), plan check run again (the same two known fails: the stand-in timing, two empty stretches). Nothing sung, rendered or uploaded.

**Checked again at 6:11 and 7:25 AM ET (Dec 24):** still no connected folder. The run stopped here; the folder was not asked for a second time.
Next run: finish this one first (move the entry to a free 4:30 PM slot); if the folder is missing again, only the owner can fix it (attach it in the task's settings, or Allow on the PC).

## STATE (Dec 23, 3:50 AM ET): NOT FINISHED. The cartoon is written; the song is not sung.
**Where it stopped.** The PC (noeltvdesk) answers, but the run had NO connected folder: `get_device_info.connectedFolders` is empty although the task
names `Documents\ZooBlender`. The folder was asked for once at about 3:40 AM; the prompt waits on the PC for about two hours. So the three song
jobs are not on the PC, and status.txt / worker.log could not be read (whether the render worker runs is not known).

**Checked again at 5:36 AM ET:** still no connected folder. The run stopped here; the folder was not asked for a second time. Nothing was sung, rendered or uploaded.
The next song run finishes this one first (move the entry to a free 4:30 PM slot); it needs `Documents\ZooBlender` attached.

## What exists and was checked
- Lyrics, 33 lines (songs/zm_ep02.song.json, 140 s, seeds a 2101, b 2202, c 2303). Every fact read at its source Dec 23; quotes in the episode header.
  Not sung because no source says it: that hedgehogs greet by sniffing (Hazel only sniffs the air).
- Episode episodes/zm_ep02.py, art_zm_ep02.py (the puff, the call lines); songs/zm_ep02_timing.json is a STAND-IN (zm_ep01's line times, even words).
- Plan check with the stand-in: 47/47 words placed; fails = the stand-in itself and two empty stretches at zm_ep01's breaks (both go with the real song).
- Stills of all 43 shots looked at (stand-in timing), fixed and the changed ones looked at again: LOW! on Poppy's face, the caption on Hazel, the puff on the mum's
  face, the bears' noses inside each other, hug arms on a cheek, words against the watermark, Milo cut at the top in "Hazel sniffs".
- Thumbnail (BOOP!, two bears nose to nose): looked at.

## To finish (docs/SONG_RUN.md steps 3 to 9)
Write zm_ep02a/b/c.song.json from songs/zm_ep02.song.json with the three seeds, copy to `ZooBlender\jobs\`, choose the take, replace the timing file, add "~" shots for
breaks over 6 s, look at every still again, render, check, upload.
