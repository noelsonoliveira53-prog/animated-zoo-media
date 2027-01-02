# One 2D song a day for Tiny Truck Town, Bloop's Color Lab, Fruity Friends and Moonbeam Bedtime

> Owner, Jan 1 2027: "Create agents for each one of those these should follow the same as animated zoo byut each should generate one song video a day
> in 2D carton and upload to their respective channels."

That message ends the pause of Nov 13 for these four channels, for these songs only: one 2D cartoon song a day each, no Shorts, no lessons, nothing in 3D, and nothing
from the old plans (`upload_plan_episodes.json`, `upload_plan_bloop*.json`, the 3D songs marked "paused_channel") is uploaded. It is also his word to upload. His older rule
("nothing in a new format is uploaded until the owner has watched one full video of it") is kept this way: the FIRST song of each channel is scheduled at
least 18 hours ahead and sent to him with its link, so he can watch it and stop it. If he says no, it is set to Private and his changes come first.

Four scheduled tasks, one per channel. Each run makes ONE song and does everything for it: writes it, has it sung on the PC, draws and builds it, checks it, uploads it.
**The process is docs/SONG_RUN.md, step by step, with CLAUDE.md and docs/CARTOON_RUN.md (setup, stills, checks). This file says only what is different.**
`studio/song_channels.py` holds the names, ids, slots and boilerplate.

| key | Channel | Host | Ids | Slot (ET) | Ages |
|---|---|---|---|---|---|
| truck | Tiny Truck Town | Bolt the little tow truck | ts_epNN | 1:40 PM | 2-6 |
| bloop | Bloop's Color Lab | Bloop the jelly blob | bs_epNN | 1:50 PM | 1-5 |
| fruity | Fruity Friends | Pip the strawberry, Kiko the broccoli | fs_epNN | 2:20 PM | 2-6 |
| moon | Moonbeam Bedtime | Luna the sleepy owl | ms_epNN | 7:00 PM | 2-7 |

## What is different from Sing With Milo
- **Plan and tools.** Entries go only into `studio/upload_plan_song_<key>.json` (format `cartoon_song`, file `cartoon/<id>.mp4`, `"made_for_kids": true`, `"watermark": "tl"`,
  `"series"`). `python3 studio/upload_guard.py --next song --channel <key>` gives id, slot and what to finish first; `upload_guard.py <file> --channel <key>` before the upload.
  `hashtags.py` and `zoo3d/review.py` find the channel from the plan; `zoo3d/watermark.py ... --channel <key>`. The Zoo's and Gizmo's plans, files and playlists are not touched.
- **The opening screen, the like-and-subscribe goodbye and the closing screen, in EVERY song** (owner, Jan 1 2027 8:23 PM ET: "make sure the other YouTube channels videos follow the same
  standards of opening intro and closing screens and animated zoo"; 8:26 PM, on "Should the other kids channels' goodbyes ask for like and subscribe?": "Yes, same as the Zoo"). EP has
  `"wm": "brand/<key>"` and NO `"intro": False` (that is for the preview episodes only). Shape: the host asks the song's question in the first second with the channel's name card on screen
  (under 6 s in all), the opening screen, the song, a short goodbye (3 to 6 s), the host alone saying the SUBSCRIBE_LINE, the closing screen as the last four shots:
  `SHOTS = [hook, *<key>_intro_shots(), *SONG_SHOTS, goodbye, S(place, cam, <KEY>_SUBSCRIBE_LINE, who=<host>, ...), *<key>_intro_shots(...)]` and `STAGES.update(<KEY>_INTRO_STAGES)` before `Kit(STAGES)`.
  Each channel has its own, with its own tune; copy the use from the first song: truck `intro_truck.py` (closing: `close=True`, `ts_ep01`), bloop `intro_bloop.py` (`bs_ep01`), fruity
  `intro_fruity.py` (`fs_ep01`), moon `intro_moon.py` (closing: `closing=True`, everybody asleep; no extra goodbye, Luna's line holds the goodnight, `ms_ep01`). The closing one comes in on a cut (moon: a fade), so
  the two screens never look like a loop. They are changed in their own file only, never in an episode. Never Milo, the zoo, Gizmo or their intros.
  Gates: `toon.py --plan` fails a song without both screens or without the line; `zoo3d/review.py` compares the finished file with `brand/<key>/intro_card.png` at both ends (by hand:
  `python3 studio/bookends.py check <video> --channel <key>`). This line is the one call to action in the video: none in the song, the title, the description or on a thumbnail.
- **4K, always** (owner, same message: "make sure every kids videos as we created are uploaded with 4k quality"): rendered at 3840x2160, never enlarged. `toon.py` and `review.py` refuse any other size. After
  the upload, look once in Studio (or on the watch page's quality menu) when processing is done: 2160p is there. YouTube shows lower sizes first.
- **The cast is the channel's own.** Shared characters live in `studio/cartoon/art_<key>.py` (rigs registered in `art2.RIGS`, points in `kit.PT` / `kit.BOX`, as `art_gizmo.py` does),
  the song's own places and props in `studio/cartoon/art_<id>.py`. Once a host is drawn and shipped, it is not redrawn by a daily run.
- **The song.** Same engine, same three takes, same `song_timing.py` rule (a take with a wrong line is never used). Shape for ages 1-6: a question chorus first, two or three
  verses that each show ONE true thing, a call-and-response bridge with a move done on the spot, a last chorus that hands over to the child. 1:30 to 2:30. Four places or more.
  Style line: that of `songs/zm_ep01.song.json` with the instruments of the channel (below), so every channel has its own sound.
- **Never the same song twice:** read the titles that exist for the channel: `titles_so_far`, its old songs in `upload_plan_3d.json` (tt3d_, bl3d_, fr3d_, mb3d_) and
  `upload_plan_episodes.json`. Three songs in a row are never on one subject, and the first lines of two choruses are never alike.
- **Title:** the question first, "<Series>" last, 60 characters at most. Description: what happens, the channel's boilerplate, where the facts come from, the hashtag line.

## Order of a run (the PC part early, so that a problem there shows early)
1. `--next song`. Something in `upload_first`: upload it first. Something in `unfinished_first` that no session touched for 3 hours: finish it instead of starting a new one.
2. Claim (entry "in_production", your session in the note), commit, push. Refused: pull, look again. Never force a push.
3. Facts, lyrics, and at once the three song jobs to the PC: folder `C:\Users\Noels\Documents\ZooBlender`, as docs/SONG_RUN.md step 3 says. In a project thread the files are
   first saved under `/mnt/project-files/kids-channels/jobs/` (device_commit_files takes them only from there). While the PC sings, draw.
4. Draw and build; stills of every shot looked at; render; checks; thumbnail; `review.py` PASS; entry "to_upload"; run note `docs/cartoon/runs/<id>.md`; commit, push.
5. Upload (below), or leave it "to_upload" for the next run if Studio is busy.
**If the PC cannot be reached or nobody sings** (status.txt is old and the jobs stay untouched for 30 minutes: the render worker is not running): do the drawing and the stills with a
stand-in timing (as zm_ep02 did), leave the entry "in_production", write in the run note where it stopped, tell Noelson in one line (START_RENDER_WORKER.bat in
Documents\ZooBlender), and stop. The next run goes on from there and starts no second song while one waits.

## First run of a channel
Before the first song, draw the channel's world, and take the time: it is what every later video is made of.
1. Look at how the host looked before (`brand/<key>/`, the 3D stills; old 2D art in `studio/art_bloop.py`, `art_truck.py`, `art_fruity.py`, `art_moon.py`) and keep what makes it recognizable.
2. `studio/cartoon/art_<key>.py`: the host as a full rig like Milo or Gizmo (blinking eyes, a mouth that follows the words, moving parts, three expressions, a bounce and a sway), two
   friends or helpers, and four places with a near, a middle and a far layer. Flat 2D in the style of the Zoo's cartoons, the channel's own colours.
3. Look at every drawing alone and large, in two poses, next to a Zoo still. Redraw what looks stiff, empty or unlike the mascot.
4. `brand/<key>/avatar.png` (a square picture of the host's face on the channel's colour), then `python3 studio/zoo3d/watermark.py build <key>`; look at the mark on a still.
5. Write under the channel below what the cast is called, which voices they use, and what was learned.
If that fills the run, stop there: "in_production", a clear run note, and the next run makes the song.

## Upload
docs/DAILY_RUN.md part C and docs/GIZMO_RUN.md "Never upload twice, on the RIGHT channel" apply. In short:
- One run in Studio at a time. Wait while another run uses it: an upload commit of any channel in the last 20 minutes, the file `studio/STUDIO_BUSY` in the newest main less than
  90 minutes old, or the time from 6:20 AM until the Zoo's 6:31 AM run has ended. Then write `studio/STUDIO_BUSY` (channel, session, time), commit, push; delete it when done.
- Open `https://studio.youtube.com/channel/<channel id>`. The four pages opened this way on Jan 1 2027. Read the channel's name in the drawer and the id in the address before arming
  the file and again before Schedule. If it is another channel: avatar menu > Switch account. When done, open The Animated Zoo again and read its name.
- `studio/studio-upload2.js` with `window.__CHAN` = the channel's name and `window.__PLAN = 'upload_plan_song_<key>.json'`. `zlive("<title>")` must give live = [] with rows_read above 0.
- Made for kids, always Schedule, never Public. If the slot is less than 30 minutes away (the first song of a channel: less than 18 hours), take the next free day.
- Custom thumbnail. Truck, Fruity and Moonbeam were not phone-verified on Nov 7: if Studio asks to verify a phone number, cancel, set `window.__NOTHUMB = true`, choose the best of the
  three frames Studio offers, and tell Noelson once (youtube.com/verify is his). Write `"thumb_set": false` in the entry.
- At most 20 uploads in 24 hours over ALL channels of the account (`upload_guard.py` prints the count). At 20 or more: leave it "to_upload".
- A sign-in page, a CAPTCHA or new terms: type nothing, tell Noelson, leave the entry "to_upload".
- The video id into the plan, status "scheduled", commit and push right after Studio's confirmation. The first song of a channel: send Noelson the link and the slot, and say he can stop it.

## The channels

### truck: Tiny Truck Town
Bolt: chunky red tow truck, big friendly headlight eyes, smiling bumper, yellow hook. Sunny small town, clean bold colours (#7fd3ff to #c9f0ff, text #173a63, accent #e8402f).
Sound: about 112 bpm, bouncy bass, handclaps, banjo or ukulele, toy horn. Each verse one vehicle and the work it really does.
Songs: What Does a Tow Truck Do?; Who Picks Up the Trash?; What Does a Digger Dig?; Who Cleans the Street?; How Does a Cement Mixer Mix?; Who Brings the Mail?
Safety: children watch from the pavement with a grown-up; nobody runs after a vehicle, no crash, nobody stuck or in danger, seat belts on.
Learned (ts_ep01, Jan 1 2027): everything is in `studio/cartoon/art_truck.py` (kinds bolt, bolt_tow, dot, minty, rosie, rosie_load, kid_a, kid_b, tess; places tt_town, tt_eve, tt_street, tt_sea, tt_shop,
tt_park); take `episodes/ts_ep01.py` as the pattern (helpers BOB, DRIVE, LIFT, TILT, FLASH, HORN, UP, CLAP). Dot is a yellow car, Minty a green car, Rosie a pink flatbed truck, Tess the mechanic. Spoken voice of
Bolt: af_bella. The name card stands in the first shot, the opening screen comes right after it. Opening intro and closing screen: `intro_truck.py` (`TRUCK_INTRO_STAGES`, `*truck_intro_shots()` after the hook, `*truck_intro_shots(close=True)` last, `"intro": True`); the shot before the closing one is Bolt saying `TRUCK_SUBSCRIBE_LINE`. A `fromto` shows its start state from the first frame of the shot: what must stay hidden until its cue needs `to` with keyframes. With only `cartoon/` on the path `art_truck` is this file; `studio/art_truck.py` is an older, different file. Repeated words need their number in
the cue ("w:up:2"), or every one pops on the first. Answers in brackets sung fast ("Up, up, up!") are what a take gets wrong first. Two roof lights flash in turn on the beat, under 2 a second.

### bloop: Bloop's Color Lab
Bloop: a wobbly jelly blob that changes colour, big round eyes, tiny lab goggles. White lab with rainbow shelves (#fff3fb to #e9f6ff, text #3d2a7a, accent #9d6bff).
Sound: about 116 bpm, marimba, soft synth plucks, hand claps. Few words, slow, repeated.
Songs 1 and 2 are written and wait in `songs/bs_ep01.song.json` and `bs_ep02.song.json` (from the plan of Dec 18 2026; that plan's own videos are not in this repo). Then: How Many Can You
Count?; What Comes Next? (patterns); Which One Is Big?; What Letter Is It?; Where Is Yellow?
Safety: only paint is mixed; nothing is tasted, no heat, no chemicals. Bloop changing colour is make-believe.
Learned (bs_ep01, Jan 1 2027):
- World: `studio/cartoon/art_bloop.py`. Bloop's kinds `bloop` (purple, the house colour), `bloop_clear/red/yellow/blue/orange/green/pink`; friends `heart` (red), `star` (yellow), `square`
  (blue), the three paints; places `blab` (Color Lab), `bmix` (mixing room), `borchard`, `bpond`, `bnight` (lab at sunset). Spoken lines: bf_isabella, speed .9. Look at everything: a stills sheet.
- Moves: TINT (Bloop changes colour; .12 to .15 s, slower shows a muddy olive between orange and green), PAINT (levels inside him), SWIRL / UNSWIRL, ARM, ARMS, SQUISH, JOY; props dropper,
  drop, equation (the card red + yellow = orange), namecard, apple, duck, ball.
- Cues: a word sung twice in a line MUST get its number. In "Mix two paints, one, two, three" `w:two,` meant the first "two", so the 2 stood on the screen before the 1; only the finished
  film showed it. Stills of a counting line: one before the first number and one after each.
- Camera: no narrower than (960, 715, 1110) on Bloop alone; 1720 to 1860 for the rows; words at the sides at .165 and .835, size .82 in the close view.
- The song engine sings "Bloop" so that the listening model writes "Blue" (all three takes). In later songs put "Bloop" where "Blue" cannot be meant, or spell it "Bloop!" on its own.

### fruity: Fruity Friends
Pip the strawberry and Kiko the broccoli, cheerful best friends. Farmers' market and kitchen in warm sunlight (#fff2c8 to #ffe1d2, text #7a2b2b, accent #3aa856).
Sound: about 112 bpm, acoustic guitar, whistling, egg shaker, claps. Habits: washing hands, brushing teeth, trying food, water, please and thank you, sharing.
Songs: How Do You Wash Your Hands?; How Do You Brush Your Teeth?; What Color Is Your Snack?; Who Wants to Share?; What Do You Say? (please, thank you); When Do We Drink Water?
Safety: nobody bites or cuts a character that talks; no knives or stove; whole grapes and nuts are not shown as a snack for small children; no food is called bad; no health promises.
Learned: (Jan 1 2027, fs_ep01) Cast in `studio/cartoon/art_fruity.py`: pip, kiko, nana (banana), grandma (pear); moves BRUSH, HOLD, GRIN, WAVE, ARM, LEAP; places f_market, f_kitchen,
f_garden, f_bath, f_smile, and f_market_eve, f_bath_eve. Spoken voice: Pip af_bella (pitch +2, formant 1.08); Kiko am_puck (+4, 1.12) is defined and not used yet. Of seven takes only one
sang both names clearly: read what the listener wrote for "Pip" and "Kiko" before anything else, and send five seeds at once. Words it blurred: "round they go", "breakfast's done", "hooray for you".
In a place or a prop never use the ids `{p}f {p}m {p}n {p}c {p}c1 {p}c2`: they are toon.py's layers, and a clip path with such a name clips nothing.
Jan 1 2027: screens `intro_fruity.py` (after the hook, and last), Pip says FRUITY_SUBSCRIBE_LINE right before the closing one. Not phone-verified: the upload window SHOWS a custom thumbnail and drops it on save without a
word, so look at the video's page after scheduling (open it from the channel's content list: opened by address it runs as another account) and write `"thumb_set": false`. Word signs near y .2, above the heads.

### moon: Moonbeam Bedtime
Luna: a soft lavender owl in a night cap, holding a little lantern. Starry blues and lavenders, warm lantern glow (#1b1747 to #3b2f86, text #fff6dc, accent #ffd94a).
Sound: a real lullaby, 66 to 76 bpm, celesta, soft piano, nylon guitar, a quiet warm voice, no drums, no claps, no key change, a last chorus softer than the first. Set "bpm" and the style
line to that; the wording "high-energy" of the Zoo's style line is not used. Movements slow (sway, blink, breathe), cuts soft and rarer, no confetti, pops or flashing, words on screen small.
The plan check's limit of 6 s without a change is met with slow changes (a star lights up, the lantern dims), not with fast cuts.
Songs: Where Does the Moon Sleep? (only if the answer is honest make-believe); Who Says Goodnight?; How Many Stars Can You See?; What Do Owls Do at Night?; Are Your Toes Asleep?
Safety: nobody is alone, afraid of the dark or lost; each song ends with everybody cosy and asleep.
Cast (drawn Jan 1 2027, `studio/cartoon/art_moon.py`, not redrawn by a daily run): Luna (rigs `luna` with her lantern, `luna_bed` without), Bibi the bunny in pink striped pyjamas, Bo the bear
in blue moon pyjamas. Places mroom (bedroom), mhill (night hill with the little house), msea, mcloud, mbed (one big bed; put the prop `quilt` at 960,690 in front). Props zzz, card (the channel's name card).
Luna speaks with af_bella at speed 0.78; only she speaks, the song voice sings for everybody.
Learned (ms_ep01):
- EP `"soft": True` makes words fade instead of pop, `trans="fade"` is a slow cross-fade, `"css"` holds the channel's night-violet outlines, `("drowse", at, who)` lets a character fall asleep with two slow blinks.
- Half-closed eyes drawn low look stern. The lid stays high and leans outward (meye half 46-48); look at every new face at 900 px.
- The engine fills the seconds after the last line with a LOUD instrumental (louder than the song). Listen's level curve shows it: end the take on a fade right after the last word, and start it 4 s before the first.
- `song_cut.py` prints the likeness at the join: under about 0.5 do not cut there, trim the ends instead.
