# ms_ep01 "How Do Animals Sleep? Calm Lullaby! Sing With Luna" (the first 2D song of Moonbeam Bedtime) - run note

Owner, Jan 1 2027: "Create agents for each one of those these should follow the same as animated zoo byut each should generate one song video a day in 2D carton and upload to their respective channels."
Session: https://claude.ai/code/session_014CFVfWG6XMukERJi7H35uN (Jan 1 2027, from 7:00 PM ET). Process: docs/KIDS_SONGS_RUN.md.

- **World** (`studio/cartoon/art_moon.py`, `art_ms_ep01.py`): Luna with and without her lantern, Bibi the bunny, Bo the bear; bedroom, night hill, sea, clouds, the big bed, a bats' cave in the morning, a flamingo
  lagoon; otter, three bats, flamingo awake and asleep on one leg. Every drawing looked at large. Redrawn after looking: lids that looked stern, Luna's wings over her cheeks, the flamingo's wing.
- **Facts** read Jan 1 at the source; quotes in the episode's header (National Geographic Kids: sea otter; Children's Museum of Indianapolis and National Geographic: bats; Smithsonian: flamingos).
  Not checked: that a flamingo lays its head on its back to sleep. It is drawn, not said.
- **Song:** three takes sung on the PC. a: the last line was not sung. c: no bad line, heard_mean 0.92. **b is used**: 27 of 27 lines, no bad line, heard_mean 0.94, 72.0 bpm, beats within 3.4 ms. The engine put
  10.6 s of music before the first line and 28 s after the last one, the end LOUDER than the song: the take is trimmed at both ends (first line at 3.9 s, fade after the last word). Nothing cut inside.
- **Episode:** 29 shots, 2:10. Spoken by Luna: the question at the start, the goodnight at the end. Stills of every shot looked at, middle and end; fixed: "in..." on Bibi's ear, the bat's ears under the caption.
- **toon.py:** `"soft"`, `"css"`, `trans="fade"`, `"drowse"`, `"asleep"` for two-eyed rigs. zm_ep01 still passes its plan check.
- **Finished file:** 3840x2160, 129.8 s, AV1 31.8 MB. Two frames of every shot looked at, captions light up with the sung words; pace: longest stretch 5.2 s; the mark is on all through; review.py PASS. Sound measured, not
  heard: no clicks, no silences, -13.7 LUFS, true peak -1.2 dB, 72 bpm, C major. Nobody has heard how the song sounds.
- **Upload:** RMc0oDfb9Jc, scheduled for Jan 2 2027, 7:00 PM ET on Moonbeam Bedtime, made for kids. "Upload file" asked to verify the phone number: cancelled, Studio's first frame picked ("thumb_set": false; the
  drawn thumbnail waits in brand/moon/thumb_ms_ep01.jpg for after youtube.com/verify). Frames take about 90 s to appear in the dialog. Studio had today's date in the field already; only the time was typed.

## Version 2 (Jan 1 2027, from 8:30 PM ET, https://claude.ai/code/session_014CFVfXPPbm5BtEgWwYdwVu)
Owner, 8:23 PM: "make sure the other YouTube channels videos follow the same standards of opening intro and closing screens and animated zoo"; 8:26 PM: like and subscribe, "Yes, same as the Zoo".
- New: `intro_moon.py` + `score_msintro.py` (celesta, flute, harp and strings; no drums), after the hook and as the last four shots (closing: everybody asleep, Luna drowses). Luna's last line is the like-and-subscribe
  line with her goodnight. The song and its shots are unchanged.
- File: 3840x2160, 172.3 s, AV1 about 42 MB. Frames of every shot looked at; pace: longest stretch 6.0 s; both screens found by `bookends.py check --channel moon`; review.py PASS. Sound measured, not heard: -13.8 LUFS,
  true peak -1.2 dB, no clicks, no silences; the intro plays about 3 dB under the song.
- Uploaded: QRdI8bjmujk, scheduled Jan 2 2027, 7:00 PM ET, made for kids; Studio shows 4K done. Thumbnail is YouTube's own frame (all three in bed), because the channel is not phone-verified. It replaces RMc0oDfb9Jc, now Private and renamed "OLD (replaced): ...". Nobody has heard the new screens' music yet.
