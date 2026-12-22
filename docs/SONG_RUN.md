# Sing With Milo (2D): one sing-along a day, from lyrics to a checked file

Owner, Dec 11 2026 3:52 PM: "let's create a new daily update series, you will be the director and produce a sing daily video the same way we had
the 3D but this is 2D produced and uploaded on the channel daily, treat this as a new automation, an increase on top of what we have, create the
first one and show me a demo". First episode: `zm_ep01` "What Can You Do? Animal Friends Song! Sing With Milo" (the demo).

**APPROVED TO POST** (owner, Dec 22 2026 11:46 AM: "create the new 2D carton singing video for animated zoo and post it this will be a seprated
workflow to post 2D songs to the channel stating now"). The marker `studio/cartoon/SONG_SERIES_APPROVED` holds his words. He had not heard the song
when he said it: what he says after watching zm_ep01 comes first.

**A workflow of its own.** The task "Animated Zoo 2D songs (Sing With Milo: build and post, daily)", `trig_015EJjqxm3i7mcwvUTG4hukR`, every day at
3:13 AM ET, bound to the PC with the folder `Documents\ZooBlender` attached (created Dec 22 2026), does everything for the song: writes it, has it
sung on the PC, builds, checks and uploads it (step 9). The five cartoon builds and the 6:31 AM daily run never touch a `cartoon_song`. The first
task (`trig_014HNJwohRBebYq3C4UpXeAB`, no folder attached) stays switched off and is not used.

Rules: CLAUDE.md (every line), docs/CARTOON_RUN.md (setup, stills, checks, viral packaging, main intro, goodbye). What is different for a song is here.

## What a sing-along is
- A cartoon video (`studio/cartoon/toon.py`, EP `"kind": "song"`, format `cartoon_song`, id `zm_epNN`): Milo's spoken hook question (first second),
  the main intro, THE SONG, Milo's like-and-subscribe goodbye, the main intro. As long as the song needs (songs have no minimum length): the
  song 2:15-2:45, the file about 3:00-3:20. No Short is cut from a song. Slot: one a day at **4:30 PM ET**, on top of the five long slots.
- **Who sings: the song engine on the PC (ACE-Step 1.5, the engine of the 3D songs), from our lyrics.** Never a speaking voice put on notes
  (owner, Nov 17: robotic): `sing=` lines stay instrument-only; a song shot is `song=`. Lead voice: a bright, warm young female voice (Milo
  speaks with a female voice), a children's group on the choruses. It measures nothing about how pleasant the voice is: that is the owner's ear.
- The song's shape (the proven one): a QUESTION chorus that every verse answers, the chorus first (no instrumental intro), each verse about
  one or two friends doing ONE true thing a child can copy, a call-and-response bridge with the moves, a last chorus that hands over to the
  child. Simple words, 4 lines a part, about 116 bpm, a new place with every friend. A song is on a new theme: check the titles of the songs
  that exist (3D `zoo3d_ep*`, 2D `zm_ep*` in studio/upload_plan_3d.json) and never repeat one.
- Every animal fact in the lyrics is read at its source on the day (the quotes go in the episode file's header); a line whose source cannot
  be read is taken out BEFORE the song is sung. Nothing scary, nobody hurt, lost, crying or trapped; moves on the spot only.

## Steps
1. **Claim.** `git pull --rebase origin main`; next id = the highest `zm_epNN` in studio/upload_plan_3d.json + 1; date = the first day, today included, with no
   `cartoon_song` entry (a build that ends after 4:00 PM moves its entry to the next free day), time "4:30 PM". Add the entry (format `cartoon_song`, "in_production", a note
   naming the session), commit, push.
2. **Lyrics and facts.** Write the lyrics; read every fact at its source (WebSearch, then WebFetch the result's page); write
   `studio/cartoon/songs/<id>.song.json`: {"style", "lyrics" with [Section] lines, "duration" 140, "bpm" 116, "key", "seed", "meta"}.
   Copy the style of songs/zm_ep01.song.json (the voice the owner heard) and change only the instruments that fit the theme.
3. **Sing it on the PC.** Three takes, three seeds: write `<id>a/b/c.song.json` (same lyrics) to a new folder under /mnt/user-data/outputs and
   copy them to `C:\Users\Noels\Documents\ZooBlender\jobs\` (device_commit_files). The render worker there (START_RENDER_WORKER.bat; status.txt
   says IDLE / SONG <id> / ALIGNING <id>) sings each one into `ZooBlender\songs_out\<id>x\`: song.mp3, words.json, words_tx.json, SONG_DONE.
   A take needs about 2 to 6 minutes when the graphics card is free (zoo3d_ep23, Nov 20: 6 min 19 s from the task to SONG DONE).
   List only `songs_out\<id>x` (never the whole jobs or songs_out folder: thousands of lines); read `status.txt` and the end of `worker.log`.
   - **WAITING_GPU <id>** in status.txt: another program on the PC holds the graphics card's memory (the card has 8 GB, the song engine needs
     about 6.6 GB and 1.5 GB more for its last step). The worker has stopped the song engine and tries again every 10 minutes by itself;
     worker.log names the free memory and the programs on the card (when nvidia-smi can be read). Wait up to 60 minutes; after that leave the
     entry "in_production", write it in the run note, tell the owner which programs worker.log names and that the song starts by itself once
     the card is free, and stop. Never close a program on his PC.
   - status.txt unchanged for 30 minutes, or worker.log says ACE-Step is not installed: the worker is not running or is an old one that is
     stuck. Tell the owner (he closes the window "ZooBlender render worker" and starts START_RENDER_WORKER.bat again) and stop; the entry
     stays "in_production".
4. **Choose the take.** Stage the three takes' files, then for each:
   `python3 studio/cartoon/song_timing.py <song.mp3> <words.json> <words_tx.json> <id>.song.json <out>.json --report`.
   Take the one with no "bad" line and the highest `heard_mean` (how many of the written words a listening model heard at their place);
   among equals the one whose `beat_fit_ms` is smallest. A take with a bad line is not used (a wrong word in a kids' song is a wrong fact);
   if all three are bad, sing three more seeds, and after that simplify the lines that fail and start again at step 3.
   Ask for 140 s, not 156: the longer takes filled the time with repeats of the chorus (zm_ep01 a, b). A take is about a minute, so sing more seeds rather
   than accept a bad line. A repeated instrumental phrase (over 8 s with nobody singing) comes out with `song_cut.py ... --cut A:B` (whole bars, then
   run song_timing.py again on its files); `beat_fit_ms` should be under 20.
   Copy the chosen take to `studio/cartoon/songs/<id>.mp3` and its timing to `studio/cartoon/songs/<id>_timing.json`.
   `python3 studio/listen/listen.py studio/cartoon/songs/<id>.mp3` and LOOK at its picture (level, clicks, silences; it measures, it does not hear).
5. **The episode.** `studio/cartoon/episodes/<id>.py` on the model of `zm_ep01.py`: EP "kind": "song", "song": {"audio", "timing"}; one
   `G(place, cam, "<the sung line exactly as in the lyrics>", who=..., also=[...])` per line ("~" for a break with no singing; toon.py stops
   with a clear message when a line is missing or out of order); dance moves on the song's beat ("bounce", "sway", "flap", and `"b:N"` = the
   N-th beat of the shot); a big word on the key word of every line; the friends' real actions drawn (trunk, flippers, ball ...); no
   sound effect during the song (the engine drops them). `python3 toon.py <id> --plan` must pass (4 places or more, under 300 s, the song
   under way inside 30 s, no stretch over 6 s without a change, the main intro twice, the goodbye line, no bad line).
6. **Stills.** `./stills.sh <id> L <sheet.jpg> 6 640`, LOOK at every shot, fix, look again: no word on a face or on Milo, nobody half in the
   frame (hide the friends a close view would cut), feet above the caption, the caption readable. Thumbnail (`THUMBS`, `thumb.py`): one friend
   doing the action, 1-2 words, none of the title's words; look at it.
7. **Render and check.** `python3 toon.py <id>` as a tracked background command (4K; the song is laid over the film's sound at its own
   quality, 48 kHz stereo). Then: `toon.py --check4k`, `pace_check.py --max 8`, `watermark.py check` and its corner sheet, `bookends.py check`,
   frames of the finished file LOOKED at (each chorus, each friend's action, the words), `listen.py` on the file with its picture looked at,
   and the SYNC look: frames at three sung words' times show that word lit in the caption. AV1 encode into `cartoon/<id>.mp4`; `review.py` PASS.
8. **Finish.** Plan entry: title (the question first, "Sing With Milo" last, under 60 characters), description (what the friends do, the
   boilerplate, where the facts come from), tags, thumb, thumb_text, seconds, hashtags (`hashtags.py <file> --topic "#Animal #Move"`, format tag
   #KidsSongs); status "to_upload"; `upload_guard.py <file>` OK; run note
   `docs/cartoon/runs/<id>.md` (what was looked at, what was not checked, defects); commit (`git add --sparse` for the video), push.
   Playlists after the upload: "Every Episode" and "Sing With Milo" (studio/playlists.json knows `cartoon_song`).
9. **Upload it** (docs/DAILY_RUN.md part C, studio/studio-upload2.js, the built-in browser on the PC), only when no other run uses Studio: no Zoo or
   Gizmo upload commit in the last 20 minutes, never between 6:20 AM and the end of the 6:31 AM daily run. Read the channel name (The Animated Zoo)
   before arming the file and before Schedule; `upload_guard.py <file>` OK; `zlive("<title>")` live = [] with rows_read above 0; made for kids, custom
   thumbnail, scheduled for 4:30 PM ET, never published at once. The video id into the plan ("scheduled"), commit, push, playlists.

## What the first one taught (zm_ep01, Dec 11 2026)
- Milo flies in every shot, so his wings already beat: no "flap" on a flying Milo. A word at the top middle sits on him: Milo hovers at the
  side of a group view and the words go to the other side.
- A close view of half the row cuts the friends at its edge: hide the ones that are not whole in the view.
- A pushed-in or drifting camera moves words near the edge out of the frame: keep a word's whole width between 8% and 92% of the view.
- Feet at 78% of the height or higher, or the caption sits on them; a friend who stands in front of the row (Hazel) needs the view lower.
- (Dec 22) A break with no singing gets its own "~" shots: friends dancing with "DANCE!", and the ending's last hits get a jump each ("b:N" counted from
  the shot's first beat; read them from the timing file).
- (Dec 22) A pill or word next to a head in a close view: put it on the empty side at k .65-.75, never over the head.
- (Dec 22) After the render: `python3 topcut.py <mp4> out/<id>/<id>_timing.json` names the shots where Milo's tuft or feet are cut by the top edge (he hovers and hops: a still can
  miss it); look at each one named, night shots read as hits by mistake. Goodbye shot: camera 1080 to 890 on Milo, "THANK YOU!" at (.71, .25, .72) and "SEE YOU!" on "See" at (.27, .34, .66);
  with a still camera it stood 8.2 s without a change and failed pace_check. Words move outwards with a camera that goes in: look at the shot's LAST frame.
  The closing intro enters on a cut, as in the lessons: `*[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())]` (with the iris a blue and yellow disc
  opened on Milo's face for a tenth of a second). Look at the 20 frames around every "iris" too.
- The PC could not sing while another program held the graphics card (Dec 11, 7:45-9 PM): 0.03 GB of 8 GB free at the last step (1.4-1.9 GB
  on Nov 16-20), the engine fell back to the processor for it and had not finished after more than an hour; takes b and c waited their 30
  minutes behind it and timed out, and the old worker would have queued them again for ever. `worker.py` (on the PC since Dec 11, 8:53 PM;
  it takes effect when the worker window is started again) now reads the engine's log, stops the engine when it falls back, writes
  WAITING_GPU and retries every 10 minutes, stops the engine after any timeout, and stops it when no song is waiting, so it no longer keeps
  about 5 GB of the card between songs (it had been loaded since Nov 16). On Windows since Dec 22 2026, 11:54 AM: seven takes at about
  1 minute each, the engine stopped by itself when no song was waiting.
