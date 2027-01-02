# bs_ep01 "What Color Am I? Mixing Colors Song | Sing With Bloop" - run note

Session session_014CFVfVUfHvazeoADtAGsPW (song task of Bloop's Color Lab, Jan 1 2027, started 7:00 PM ET). The channel's first 2D song.

## The song
- Words: `songs/bs_ep01.song.json`, 25 lines. Three takes sung on the PC in about 3 minutes (the folder was connected after Noelson allowed the connection card).
- All three: 25 of 25 lines heard as written, 0 bad. c adds "Thanks for watching!", a has a 17 s outro; **b** is used (113.9 s, 115 bpm, 2.9 ms off the beat).
- listen.py: no click, no silence, -15.0 LUFS, true peak -0.8 dB. Nobody has listened to it with ears.
- Open: the listening model writes "Blue can change color" for "Bloop can change color" in all three takes (word score 0.86).

## Facts (read Jan 1 2027, quotes in the episode's header)
- Hirshhorn (Smithsonian), mini art lesson: red and yellow make orange; yellow and blue make green; red and blue make purple.
- Royal Academy of Arts, "How to make a colour wheel": the same three.

## The picture
- New world: `studio/cartoon/art_bloop.py` (Bloop in 8 colours, Heart, Star, Square; the lab, the mixing room, the orange grove, the green pond, the lab at sunset).
- 29 shots, all looked at in two stills each, three rounds. Fixed: words cut at the edges, a pill on Bloop's knob, cards cut at the top, the camera narrower than the words,
  feet on the caption, a red drop that stayed above Bloop after it had fallen, colour changes passing through olive green (now .15 s).
- Plan check: fails [], 20 of 20 words placed, longest stretch without a change 3.15 s, 23 of 28 cuts on the half beat.
- Thumbnail (SWIRL IT!): looked at large and at 168x94.

## The finished file
- Render 1 (12 minutes): watched in 116 frames. Three defects, all fixed in render 2: the "2" of the count came on "Mix two paints", before the "1" (cue without a number, three shots);
  two captions over each other for one frame where a line starts exactly at the cut (fixed in toon.py captions()); olive green in the colour changes.
- Render 2, the one that goes up: 3840x2160, 122.7 s, AV1 30.7 MB, decodes without an error. 128 frames looked at: 1, 2, 3 in order in all three counts, captions light up with the sung words.
  Pace: longest stretch 5.0 s; the mark is on all through; no clicks, no silences, -13.7 LUFS, true peak -0.9 dB, C major. Measured, not heard.
- **Upload:** 8wVNJU-mYFw, scheduled for Jan 3 2027, 1:50 PM ET on Bloop's Color Lab, made for kids, own thumbnail accepted (no phone question on this channel).
  Studio warns "We're still checking your content" when Schedule is pressed before its checks end: "Got it", then read the Restrictions column later.

## Version 2 (Jan 1 2027, from 8:30 PM ET, https://claude.ai/code/session_014CFVfXPPbm5BtEgWwYdwVu)
Owner, 8:23 PM: "make sure the other YouTube channels videos follow the same standards of opening intro and closing screens and animated zoo? Like bloops lab for exemple video uploaded today does not have that";
8:26 PM: like and subscribe, "Yes, same as the Zoo".
- New: `intro_bloop.py` + `score_bsintro.py`, after the hook and as the last four shots; the goodbye now says "Hooray, friends! What color can you find today?", then Bloop asks to like and subscribe. The song and its shots are unchanged.
- Caught on a still: two word pops in the same place ("THANK YOU!" and "SEE YOU!") lay on top of each other; words stay until the shot ends. The second one is gone.
- File: 3840x2160, 158.1 s, AV1 38 MB. Frames of every shot looked at; pace: longest stretch 4.8 s; both screens found by `bookends.py check --channel bloop`; review.py PASS. Sound measured, not heard: -13.8 LUFS, true
  peak -1.2 dB, no clicks, no silences.
- Uploaded: scPLYjQAqZs, scheduled Jan 3 2027, 1:50 PM ET, made for kids; Studio shows 4K done and the drawn thumbnail kept. It replaces 8wVNJU-mYFw, now Private and renamed "OLD (replaced): ...". Nobody has heard the new screens' music yet.
