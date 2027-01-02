# ts_ep01 "What Does a Tow Truck Do? Sing With Bolt" (first 2D song of Tiny Truck Town) - run note

Session: https://claude.ai/code/session_014CFVfVzRTNpefZc32Hhin9, Jan 1 2027. Owner, Jan 1 2027: one agent per kids channel, one 2D song video a day, uploaded to its own channel.

- **Song.** 33 lines, 112 bpm, C major. Three takes sung on the PC in about 1.5 minutes each (seeds 3101/3202/3303). song_timing.py: **a: no bad line, heard_mean 0.987, beat fit 3.9 ms**; b: no bad
  line, 0.981; c: two bad lines (the "Up, up, up!" and "Round, round, round!" answers). a is used, uncut: its longest stretch without singing is 2.1 s. In a the listener model wrote "meet your
  ride" for "needs a ride" and "Windrow, winch" for "Wind the winch"; both lines pass the limit, and nobody has listened to them.
- **Facts, read at the source on Jan 1 2027.** Wheel lift raises two wheels, the other two roll; a flatbed tips down and a winch pulls the car up (AAA Auto Club Group, Wikipedia "Tow truck");
  cars slow down and move over for a tow truck with its lights on (AAA Carolinas: all 50 states; SGI Saskatchewan); yellow/amber lights (AAA Foundation).
- **Drawn new.** `studio/cartoon/art_truck.py`: Bolt (and bolt_tow with the lift out), Dot, Minty, Rosie with her tipping bed, Tess the mechanic, two kids, six places.
- **Episode.** 45 shots. Owner, Jan 1 8:23 PM ET: opening intro and closing screen like the Zoo's, so the hook's name card went out and `intro_truck.py` (new, with its tune `score_ttintro.py`) stands after the hook and at the end; the shot before the closing screen is the like-and-subscribe line (his card answer, 8:26 PM ET). Stills of every shot looked at with the real timing, near the end and at the middle of each shot.
  Fixed: words that lay on faces or off the edge, all three "ROUND!", a 9.7 s last shot split in two.
- **Renders.** 1: lost to a container restart while the turn was closed. 2: finished; its frames showed the pill "TOW WITH ME!" about two seconds before it is sung, in two shots (the cue "w:Tow" fired on
  "tow truck"); now "w:Tow:2". 3: the file used. Checked on it: 3840x2160, 146.9 s, channel mark present, longest stretch without a change 4.0 s, 25 frames looked at, and 72 frames (two of every shot) on render 2.
- **Sound, measured, not heard:** no clicks, no silences, -13.6 LUFS, true peak -1.5 dB, 112 bpm, C major.
- **Upload copy:** AV1, 35 MB, review.py PASS, upload_guard OK TO UPLOAD.
- **Render 4 (the file used, with the opening intro and closing screen), Jan 1 8:46 PM ET:** 3840x2160, 177.8 s; 84 frames looked at, one a second through both intros; both ends match the channel's card
  (bookends.py of PR 9); no clicks, no silences, -13.6 LUFS, true peak -1.5 dB. The lines above about renders 1 to 3 are the version without the intro; it was never uploaded.
- **Uploaded Jan 1 2027, 9:18 PM ET:** KeHHocD5b-A, scheduled Jan 3 2027, 1:40 PM ET, made for kids, checks "No issues found". Studio asked to verify the phone for the drawn thumbnail (cancelled): it uses the frame "MY JOB!" from the video. The three frames come about 3 minutes after the upload.
