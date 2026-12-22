# The Animated Zoo: production playbook

Channel: **The Animated Zoo** (@TheAnimatedZoo, UC1YuY8nqnViTtm85qxE_M1w). Host: **Milo the bluebird**.
Audience: kids 3–8. Channel and every video are set **made for kids**.

## Posting cadence (keep to this)
- **4 Shorts a day** at **7:30 AM, 11:00 AM, 3:00 PM and 7:00 PM ET**.
- **1 five-minute episode a day** at **5:00 PM ET**.
- This is Noelson's chosen volume. Keep every video different: a new animal or a NEW fact
  (never re-upload the same script). Near-identical mass uploads risk YouTube's
  "repetitious content" rule, which is the main risk to the channel.
- Every upload is scheduled ahead in Studio, so posting doesn't need the PC to be on.
- Keep at least 2 days of videos scheduled ahead.

## Kids-safety rules (non-negotiable)
- Facts only from zoo / science sources (San Diego Zoo, Smithsonian's National Zoo, NOAA, NASA,
  Natural History Museum). If unsure, cut the line. Hedge guesses ("scientists think").
- No scary words (kill, attack, deadly, blood-and-guts, monster), no predation detail,
  no brands or toys, no "subscribe" nagging, no requests for kids' names, ages or comments.
- Calm pacing (TTS speed 0.85 for long-form), music ducked under voice, loudness -16 LUFS.
- All art is original (`studio/art.py`, `studio/art2.py`). Never draw known characters.
- Every video ends with the kindness rule: "Be kind to every animal."

## Animation quality layer (`studio/fx.py`)
Every video gets: dark sticker outline + ground shadow, eye blinks, breathing/idle sway,
Milo's beak moving while he talks, slow camera push-in, bounce/slide-in entrances with squash,
confetti + camera punch on reveals, twinkling sparkles, birds flying across, circle-wipe
transitions between animals (episodes), and bouncy captions. GSAP gotcha: never combine
`rotation` with `svgOrigin` in the same tween as `x` on `#animal`; it leaves an offset.
Any new art must keep `<g id="animal">` and dark pupils `fill="#1a1a2e"` so blinks work.

## Formats
- **Short** (1080x1920, ~25 s): hook question → Milo flies in → 3 facts → move-along ask → sign-off.
  Defined in `studio/shorts2.json` / `studio/episodes.json`, built with `build.py <id>`.
- **Episode** (1920x1080, ~5 min): intro + count-along → 5 animals × (clue + guess pause, fact,
  move-along, question + think pause, reveal, say-it-together, fact, bye) → recap → outro.
  Defined in `studio/eps/*.json`, built with `long.py eps/<id>.json`.

## Build environment
```
npm i -g hyperframes@0.8.231 && pip install kokoro-onnx soundfile numpy --break-system-packages
cd studio && mkdir -p vendor && cd vendor && npm pack gsap@3.15.0 @fontsource/baloo-2@5.1.1 \
  && tar xzf gsap-3.15.0.tgz && mkdir f && tar xzf fontsource-baloo-2-5.1.1.tgz -C f && cd ..
export HYPERFRAMES_BROWSER_PATH=$(node -e "console.log(require('playwright').chromium.executablePath())")
./night.sh s_<animal> ep04_<theme>     # renders, then pushes MP4s to this repo
```
`night.sh` expects the repo at /home/claude/animated-zoo-media and the builder in /root/zoo;
adjust the two paths if running elsewhere.

## Posting (YouTube Studio in the browser on Noelson's PC)
YouTube's API isn't reachable from the cloud workspace, so uploads go through Studio:
1. Open `studio.youtube.com/channel/UC1YuY8nqnViTtm85qxE_M1w/videos/upload?d=ud`.
2. In the page, fetch `https://raw.githubusercontent.com/noelsonoliveira53-prog/animated-zoo-media/main/<file>.mp4`
   into a File and intercept `HTMLInputElement.prototype.click` for file inputs (see `studio/studio-upload.js`).
3. Click **Select files** (it's at about (400, 547) in an 800x892 view).
4. Fill title + description (execCommand insertText into `#textbox`), tick made-for-kids,
   click `#next-button` ×3, click `#second-container-expand-button` (Schedule), and set the TIME
   by script first (`ytcp-datetime-picker input`, insertText "7:30 AM", then dispatch input/change).
   The DATE needs real input: click the date trigger at about (150, 489) in an 800x892 view, take a
   screenshot to confirm the calendar is open, triple-click the date box at (150, 482), type e.g.
   "Nov 5, 2026", press Enter. Verify `#datepicker-trigger` text and the time value by script, then
   click `#done-button`. Confirm with a zoom on (140,220)-(660,380): "Video scheduled ... on <date> at <time>".
   (Clicking calendar day cells is unreliable, so don't.)
   If execCommand returns false (browser pane hidden / page not focused), click the title box once with a
   real click first, then rerun the fill script. If Studio opens on another channel, switch to
   @TheAnimatedZoo via the account menu > Switch account. Schedule panel shows GMT-0500 = ET.
   **If the browser pane is hidden on the PC** (document.hasFocus() is false), execCommand does nothing.
   Then set the title and description by writing `textContent` on each `#textbox` and dispatching an
   `input` InputEvent. Set the date and time with real input only: click the date trigger (150, 489),
   take a screenshot (the calendar must be open), triple-click the date text (120, 483), type, press Enter,
   click empty space (680, 420) to close the calendar. For the TIME, the reliable way is: by script run
   `ti=document.querySelector('ytcp-uploads-dialog ytcp-datetime-picker input'); ti.focus(); ti.select()`,
   then type "3:00 PM" with real keystrokes and press Enter.
   If #done-button click by script does nothing, wait until the header stops saying "Saving..." and click
   the Schedule button for real at about (731, 810).
   Read back `#datepicker-trigger` and the time value by script before clicking `#done-button`, because a
   wrong value silently schedules for 12:00 AM. To fix a scheduled time later: open /video/<id>/edit, open
   Visibility, retype the time the same way, click Done, then click `#save`.
   Other channels: Studio only opens the channel that is active in the channel switcher. Switch with
   youtube.com/channel_switcher (click the channel's ytd-account-item-renderer), and switch back to
   The Animated Zoo when done, or the nightly task's Zoo URLs show "Oops".
   Nov 4 run (hidden pane, 800x892 emulated): after the 3 Nexts, really click the Schedule header (540, 583); if the calendar
   doesn't open, click the date box (150, 496). Then by script focus+select the calendar's date input (value contains the year),
   type "Nov 7, 2026" + Enter; focus+select the time input by script, type + Enter; read back; real-click Schedule (731, 808).
   Do NOT use studio-upload.js `fill()` for scheduled posts: it clicks PUBLIC and publishes immediately.
5. Episodes: also set the thumbnail from `brand/thumb_<id>.png` via `ytcp-thumbnail-uploader input#file-loader`.
   **Verified channels (Nov 7, 2026, Noelson): The Animated Zoo, Bloop's Color Lab and Gizmo Explains are phone-verified.**
   On those three, EVERY upload gets the full package before scheduling: custom thumbnail `brand/<channel>/thumb_<id>.png`
   (1280x720, under 2 MB), title, searchable description, made for kids. Do it in the upload dialog's Details step:
   `armThumb(path)` (same File + `HTMLInputElement.prototype.click` interception as the MP4), scroll `ytcp-thumbnail-uploader`
   into view, then REAL-click its "Upload file" tile (the tile's left third). Setting files on input#file-loader by script does
   nothing. Confirm an `img` with a `data:` src appears in the uploader before clicking Next. If it was missed, fix it after
   scheduling on /video/<id>/edit (same click, then click `ytcp-button#save`; "Changes saved" toast).
   Tiny Truck Town, Fruity Friends and Moonbeam Bedtime are NOT verified: "Upload file" opens "verify your phone number";
   cancel it and schedule without a custom thumbnail.
   Channel switching (Nov 7): if youtube.com/channel_switcher clicks stop sticking, use Studio's own avatar menu >
   Switch account (avatar at about (758, 32) on a desktop-size pane), then pick the channel. That always worked.
   Nov 7 run (focused pane): execCommand worked; after "Select files" the date input in the open calendar has no offsetParent, so find it
   with `[...document.querySelectorAll('input')].filter(i=>/202\d/.test(i.value))` (no visibility filter), focus+select, type, Enter.

## Animal library
Drawn: giraffe, penguin, elephant, lion, zebra, hippo, monkey, flamingo, kangaroo, octopus,
sea turtle, polar bear, owl, panda, koala, sloth, red panda, meerkat, sea otter, gorilla, rhino, harbor seal, camel, ostrich.
Fact-highlight variants (Shorts): `gorillanose` (ring on nose), `rhinoears` (sound waves at ears).
Next to draw: tiger (gentle), peacock, armadillo, toucan, chameleon, bison.
Episodes made: ep01 savanna, ep02 ocean & ice, ep03 treetops, ep04 amazing animal bodies, ep05 baby animals, ep06 sunny desert (camel, meerkat, ostrich, kangaroo, lion).
Shorts made: panda, kangaroo, sloth, zebra, hippo, lion, flamingo, polar bear, turtle, octopus, monkey, koala, red panda, owl, meerkat, sea otter, camel, gorilla, ostrich, rhino.
Note: the seal pup (`#fx` in SEAL) sits partly past x 1080, so it suits episodes; reposition it before using it in a Short. SLOTH now also has a baby sloth in `#fx2`.

## Schedule so far
See `studio/upload_plan.json`.

## Sister channels (same engine, pick with `CHANNEL=space|dino|wild`)
Settings live in `studio/channel.py`. Each channel keeps the same safety rules and its own art, so no
video is reused across channels. New channels follow the network ramp in `docs/CHANNELS.md` (week 1:
1 Short/day + an episode every 2 days; week 2: 2 Shorts + 1 episode daily; week 3: 3 + 1; week 4 on: 4 + 1).
Never start a new channel at full speed. Keep 2 hours between uploads on one channel.
Slot offsets so channels don't post at the same minute: Space +50 min, Dino +60, Wild +70
(on the network's Shorts 07:30 / 11:30 / 15:30 / 18:30 and episode 13:30 ET slots).
Handles: @SpaceKidsAcademy and @DinoWorldKids belong to other people; use the HQ versions.
Writing voice for these three channels: `docs/voice.md`.

| Channel | Host | Voice | Art | Shorts / episodes | Repo folder |
|---|---|---|---|---|---|
| Space Kids Academy | Nova the robot | af_nova | `art_space.py` | `shorts_space.json`, `eps/sp_*.json` | `space/` |
| Dino World Kids | Dash the baby dino | af_sky | `art_dino.py` | `shorts_dino.json`, `eps/dn_*.json` | `dino/` |
| WildKids Discovery | Pip the mouse explorer | bf_emma | `art_wild.py` | `shorts_wild.json`, `eps/wk_*.json` | `wild/` |

Build: `CHANNEL=dino SUBDIR=dino bash night.sh dn_trex dn_ep01_dinos` (anything with `ep0` goes to long.py).
Brand assets: `python3 brand2.py` writes `brand/<channel>/banner, avatar, thumb_<episode>` HTML (screenshot to PNG).
Fact sources: NASA (space); Natural History Museum London and Smithsonian NMNH (dinosaurs);
Smithsonian, NHM and USDA (bugs). Dino scripts say "scientists think" for anything still debated,
and remind kids that birds are living dinosaurs. Bug scripts end with "Be gentle with every bug."

Drawn so far. Space: Mercury, Venus, Moon, Mars, Jupiter, Saturn, Sun. Dino: T. rex, Triceratops,
Stegosaurus, Brachiosaurus, Pteranodon. Wild: ladybug, honeybee, butterfly, ant, snail.
Next ideas. Space: Uranus, Neptune, comets, astronauts, rockets. Dino: Ankylosaurus, Velociraptor
(feathers!), Parasaurolophus, Diplodocus, Spinosaurus. Wild: firefly, grasshopper, caterpillar, dragonfly, worm.

## Upload limit (learned Nov 3, 2026)
- Nov 16, 2026 (owner, 11:09 PM): only The Animated Zoo uploads now, so the whole allowance is its own: up to 20 uploads in any 24 hours, no lower cap per run or per session. Count the last 24 hours in the commit log before uploading (docs/DAILY_RUN.md, C). On Nov 16 a session held two finished Shorts back and wrote "at the daily cap" from an estimate; the commit log showed 16 uploads, 4 were free. The older caps below (15, 5, 6, 9 per run) are history.
- Phone-unverified channels hit "Daily upload limit reached" — and the cap is **account-wide** across all Brand Accounts (~20 uploads in 24h hit it).
- A blocked upload saves nothing (no draft). Window is rolling 24h from each upload.
- Fix: phone-verify each channel at youtube.com/verify (also unlocks custom thumbnails). Until then, spread uploads ≤ ~20/day and upload the soonest slots first.
- Render queue: `studio/queue.txt` + `studio/runq.sh` — each run pops one chunk (<2h) and logs to night_q.log.
- Container clock is America/New_York.

## Upload cap (Nov 3, 2026)
- Hard cap: **max 15 uploads per morning run** across the 5 new kids channels (YouTube allows ~20 per rolling 24h account-wide; the Animated Zoo nightly batch needs the rest).
- Soonest slots first; anything over the cap waits for the next day's run (plans are scheduled ahead, so nothing airs late).
- Descriptions: first 2 lines = searchable phrase + subjects (yt-seo query test); titles ≤ 60 chars (yt-package).

## Duplicate guard (Nov 4, 2026)
- Before uploading on a channel, check its Studio Shorts/Videos tabs (or the Command Center status) as well as the plan file: Nov 3 scheduled all 5 Tiny Truck Town Shorts without marking the plan, and the Nov 4 run re-uploaded tt_firetruck. The duplicate (1VDyCj71-hA) was set to Private; delete it in Studio when convenient.
- After switching channels, the first Studio load returns 403 "Oops"; just load it again (sometimes 2-3 times).

## Strategy change: episodes only (Nov 4, 2026, Noelson's call)
- **No more Shorts** on the 5 kids channels (Tiny Truck Town, Bloop's Color Lab, Fruity Friends, Moonbeam Bedtime, Gizmo Explains).
  The 15 Shorts already scheduled in Studio stay and air as planned; every other unposted Short is marked `"status": "dropped"` in the old plans — never upload those.
- **One episode per channel per day** at each channel's slot: Truck 1:40 PM, Bloop 1:50 PM, Gizmo 2:10 PM, Fruity 2:20 PM, Moonbeam 7:00 PM ET.
- The only plan to upload from is `studio/upload_plan_episodes.json` (sorted by date). Stock runs through Nov 15.
- Upload budget: **5 uploads per morning run** (one per channel, the soonest `to_upload` episode for each). Never more. That keeps the account far under YouTube's ~20/24h cap with room for The Animated Zoo.
- The render queue holds episodes only (`studio/queue.txt`); Shorts generators are retired for these channels.

## Strategy change 2: Blender 3D sing-alongs only (Nov 4, 2026, 10:30 AM)
- **All 2D production is stopped.** Every unposted 2D episode is `"status": "paused_2d"`; never upload those. Render queue is empty.
- From now on every video is a **Blender 3D**, informational **sing-along** episode built to go viral. One per channel per day once the pipeline is producing.
- Rendering happens on Noelson's PC (RTX 4060 Ti) through the ZooBlender render worker. Jobs go into Documents\ZooBlender\jobs and finished videos land in Documents\ZooBlender\out.
- Only upload from `studio/upload_plan_3d.json`. Until it has `to_upload` entries, the morning run uploads nothing and only checks analytics.

## 3D pipeline location (Nov 4, 2026)
- Code: `studio/zoo3d/` (engine.py, lib.py, chars/, sets/, songs/, jobs/, finish.py, worker.py, setup.sh) and `studio/sing/sing.py`.
- Daily runbook: `studio/zoo3d/DAILY_3D.md`. Contract: `studio/zoo3d/API.md`. Viral rules: `docs/STRATEGY_3D.md`.
- Episode 1 for all six channels: tt3d_ep01 (Fire Truck Song), bl3d_ep01 (Colors Song), fr3d_ep01 (Yummy Fruits Song),
  mb3d_ep01 (Time for Bed, Sleepyhead), gz3d_ep01 (The Planets Song), zoo3d_ep01 (Savanna Animals Song).
- PC worker: Documents\ZooBlender\START_RENDER_WORKER.bat runs zoo3d\worker.py inside Blender 5.4 (portable copy in Downloads),
  renders EEVEE frames, and assembles the MP4 with ffmpeg. Its log is worker.log and its status is status.txt.

## Views check recipe (Nov 5, 2026)
- Per channel: switch with youtube.com/channel_switcher, then open
  `studio.youtube.com/channel/<id>/analytics/tab-content/period-default/explore?entity_type=CHANNEL&entity_id=<id>&time_period=lifetime&explore_type=TABLE_AND_CHART&metric=VIEWS&granularity=DAY&t_metrics=VIEWS&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS_VTR&t_metrics=AVERAGE_WATCH_TIME&t_metrics=AVERAGE_WATCH_PERCENTAGE&t_metrics=RATINGS_LIKES&dimension=VIDEO&o_column=VIEWS&o_direction=ANALYTICS_ORDER_DIRECTION_DESC`
  (reload once or twice on "Oops"), and read the `yta-explore-table-row` cells. The views cell has the share glued on ("35748.3%" = 357 views, 48.3%).
- In the hidden browser pane the channel switcher list doesn't render until a screenshot is taken; take one, then click the
  `ytd-account-item-renderer` by script. Reset the 800x892 viewport emulation to desktop before switching, or the switcher stays blank.

## Video quality standard (Nov 6, 2026, Noelson: "make the upscaling standard for every video")
EVERY episode published from now on is 4K. No exceptions, no 1080p uploads.
1. Render: Blender EEVEE at native 1920x1080, every frame (job "res": "1920x1080", "step": 1). align.py sets these by default.
2. Finish: `studio/zoo3d/finish.py` ALWAYS upscales to 3840x2160 (lanczos + light unsharp), burns the karaoke lyrics at 4K,
   and encodes AV1 10-bit (SVT-AV1, tune VQ) with the bitrate sized to land under 100 MB (GitHub raw limit), AAC 192k audio.
3. Quality gate (built into finish.py): the output must probe 3840x2160 and be under 100 MB, or finish.py exits with an error
   and the episode must NOT be uploaded. The old 1080p --hd path is disabled.
4. Upload: in YouTube Studio the uploader should see "4K" processing; YouTube serves 2160p/1440p/VP9-AV1 streams for 4K uploads.
5. Thumbnails stay 1280x720 PNG (YouTube's thumbnail spec).
Episodes uploaded before this rule (Nov 5–6 batch, 1080p H.264) stay as they are unless Noelson asks to replace them.

## Schedule buffer rule (Noelson, Nov 8, 2026) — the schedule is ALWAYS filled
- Every channel keeps at least 3 days of episodes uploaded and scheduled in YouTube Studio ahead of today. Every production check uploads the soonest `to_upload` entries (within the ~20/24h account cap) until that buffer is met.
- Format changes never empty a slot. New formats (2D/3D hybrid, new worlds, lessons) are tested on extra renders only; the classic 3D sing-along keeps rendering daily as the default. If a new-format episode is held or rejected, a classic episode takes that date (as zoo3d_ep06c did for Nov 11).
- If a render fails or its timing is broken, re-render it or fill the slot with the next finished episode for that channel. A missing slot is worse than a late fix.

## Packaging rules (yt-package check, Nov 9, 2026)
- Thumbnail text: 3 words max and it must NOT repeat the title's words (the title says the topic, the thumbnail adds the hook: "ALL RED!", "STICK OR NOT?", "1 TO 10!"). Set `meta.thumb_text` that way in every new song spec; lint with `python3 /root/.claude/skills/yt-package/title.py --title "..." --thumb "..."`.
- Custom thumbnails only show on Zoo, Bloop and Gizmo (phone-verified). To redo a thumbnail after finishing: `studio/zoo3d/rethumb.py` (crops out the burned-in lyrics).
- Before every finish: `studio/zoo3d/check_timing.py <timing.json> <words_tx.json>`; skipped verses or garbled/wrong-fact singing → rebuild timing or re-sing; never publish a wrong fact.

## Run notes (Nov 9, 2026)
- `fetch(raw).blob()` on a 90 MB MP4 sometimes throws "Failed to fetch" in the hidden pane; reading `r.body.getReader()` chunks into a File worked every time.
- Install the `HTMLInputElement.prototype.click` intercept BEFORE clicking "Select files", and make it swallow every file-input click, so a failed fetch never opens a native picker on the PC.
- Studio avatar menu > Switch account: the submenu opens slowly; wait ~2 s and screenshot before clicking a channel, or the click lands on the account under the cursor (it switched to Rainy Window Dog TV twice).
- The Schedule button usually needs two real clicks at (720, 535) in an 800x600 frame (first one blurs the time field). Confirm via the "Video processing ... set to public on <date> at <time>" dialog.

## Zoo Shorts test (Noelson approved Nov 9, 2026)
- The Nov 4 "no Shorts" rule is lifted for **The Animated Zoo only**, as a test after "Why Are Flamingos Pink?" went 85 -> 1,825 views in a day.
- One Short a day at **11:00 AM ET**, made from finished 3D songs: `studio/zoo3d/make_short.sh <song.mp4> <start> <end> "<LINE1>" "<LINE2>" shorts3d/<id>.mp4`
  (vertical 1080x1920, blurred background, 4:3 song crop with the burned lyrics, question title on top, loudness -16 LUFS). Find clean cut points by OCR'ing the
  burned lyrics (1 fps strips + tesseract) because job timing files don't match the published edit.
- Pick one animal + one true fact or sound per Short, 13-20 s, title "What/Why ... ? <Verb> Along with Milo!" (60 chars max). Made for kids, scheduled, never published now.
  Studio preselects PUBLIC for Shorts: always open Schedule and confirm the button reads "Schedule" before clicking it.
- Plan file: `studio/upload_plan_shorts_zoo.json`. These count toward the account's ~20 uploads/24h, so they come after the 6 daily episodes.
- Tiny Truck Town duplicate 1VDyCj71-hA was deleted Nov 9 (Noelson approved).

## Nov 13, 2026 run notes
- **Missed runs:** no morning runs happened Nov 10-12, so Truck/Fruity/Moonbeam slots on those days stayed empty. Backlogs were re-dated to one per day
  from Nov 14 (`planned_date` keeps the old date). If a run is missed again, upload the soonest `to_upload` per channel on the next free day.
- **Holds:** `"status": "hold_fact_check"` in upload_plan_3d.json means never upload until fixed (zoo3d_ep08: hippo "purple" line).
- **Upload recipe that worked (PC browser pane, hidden):** Studio tab (not fronted is fine for script steps) -> `?d=ud` -> one script that fetches the plan
  JSON from raw GitHub, arms the MP4, clicks `#select-files-button`, fills title/description (execCommand with textContent fallback), ticks made for kids.
  Thumbnail (verified channels): arm the PNG, then scroll `ytcp-thumbnail-uploader` into view; it has zero size until the video finishes uploading, so
  scroll the dialog once with the mouse and retry, then real-click "Upload file" at about (122, 328) in an 800x600 view and check for a `data:` img.
  Then Next x3 by script, expand Schedule, real-click the date box (144, 388), focus+select the date input by script, type "Nov 13, 2026" + Enter,
  focus+select the time input, type "1:40 PM" + Enter, read both back, real-click Schedule (720, 535).
- **Channel switch:** youtube.com/channel_switcher, take a screenshot (renders the list), click the `ytd-account-item-renderer` by script, then load
  Studio twice (first load is a 403 "Oops").
- **Google Vids:** see docs/GOOGLE_VIDS.md. Noelson's PC browser pane is signed in to vids.google.com. Free plan = about 10 AI clips a month.
- **Zoo-only mode (Nov 13, evening):** other 5 channels paused (plan status "paused_channel").
- **PC render state (Nov 13):** zoo3d_ep11-13 (v1 songs) are already RENDERED in Documents\ZooBlender\out (since Nov 10) and only need
  finish.py (4K) + upload: Zoo stock for Nov 15-17. Note: the cloud box has 2 cores, so a full 4K finish takes about an hour per episode;
  do one per run. zoo3d_ep14-16 (songs v2 + editing v2) were copied to ZooBlender\jobs for the worker to make songs; next runs build
  timing/job files and queue the renders. ZooBlender\zoo3d\engine.py now = repo engine.py (PC version merged with the v2 cut logic).

### Nov 13 (night) variety re-renders
- PC queue (worker, alphabetical): zoo3d_ep12w (rendering, ~35 min each), ep13w, ep14w, ep15w, ep16w. Old savanna jobs zoo3d_ep15/ep16 have STOP files; zoo3d_ep14/ep15 savanna raws exist but must not be used.
- Finish each with `python3 finish.py <ZooBlender/out/<id>w/<id>w_raw.mp4> jobs/<id>w.json --date <plan date> --time "4:00 PM" --nopush --preset 10`; it publishes as <id>.mp4 and sets to_upload.
- Plan dates: ep12 Nov 16, ep13 Nov 17 (status rendering_variety until finished); ep14-16 get the next free days.
- Nov 13 (late): zoo3d_ep12.mp4 is now the new-places render (to_upload, Nov 16). Songs v3 (studio/zoo3d/make_specs_v3.py): ep17 panda/tiger/monkey/koala/fox, ep18 polar bear/arctic fox/bear/horse, ep19 cow/pig/horse; their .song.json files are on the PC. When songs_out/<id> is done, build timing + jobs/<id>.json from the spec's "job" block (already zooworld + locations) and send it to the PC.
- The daily task's model could not be changed from a session (device-bound task): Noelson switches it to Fable in the task's settings.
- Nov 13 (night 2): finer scene plans. PC queue is now zoo3d_ep14x, ep15x, ep16x (the ep14w/15w/16w jobs are cancelled with DONE markers and have no usable video; zoo3d_ep13w is finished on the PC and needs finish.py -> zoo3d_ep13.mp4, Nov 17). Finish <id>x jobs like <id>w jobs (they publish under the song id). For ep17-19: when songs_out has the song, build timing, write jobs/<id>.json from the spec's "job", run routes.py on it, variety check, test 2 stills, send to the PC.
- Nov 13 (night 3): zoo3d_ep13.mp4 is the new-places render (to_upload, Nov 17). PC WORKER STUCK since 18:14 PC time: after Blender crashed on zoo3d_ep14w (access violation), the next Blender (zoo3d_ep15w) hung before its first frame and the old worker has no timeout. A new worker.py with a watchdog is on the PC but only loads when the worker restarts (Noelson: close the worker window, run START_RENDER_WORKER.bat). If status.txt still says "RENDERING zoo3d_ep15w 2026-11-13 18:14", tell Noelson; nothing renders until then. After the restart the queue is zoo3d_ep14x, 15x, 16x, and the ep17-19 songs.
- Nov 14: uploads to the PC over about 3 MB time out. Song/lesson audio goes up as Opus (`ffmpeg -i x.wav -c:a libopus -b:a 72k -f ogg`) saved under the name `<id>_song.wav`; the PC's ffmpeg reads it by content. zool_ep01 (first lesson) is on the PC this way. The daily task now just points at docs/DAILY_RUN.md.
- Nov 14 (03:10 UTC): TWO SESSIONS ARE WORKING ON THIS REPO AND PC. Always `git pull --rebase` before editing and before pushing. Variety fix: `variety.py check` now compares a recorded episode with the ones BEFORE it in the ledger (ep17 was failing only because the forest lesson zool_ep01 was recorded after it). Ledger order = posting order: ... ep16x, ep17, ep18, ep19, zool_ep01. zoo3d_ep17 is OK to send to the PC. ep14x was interrupted at frame 1605 by a worker restart (it resumes); a4k_zoo3d_ep18 (native 4K test) renders first because of its name.
- Nov 14: SILENT-VIDEO BUG found and fixed before upload. Re-render jobs (<id>w, <id>x, a4k_*) were assembled without sound because the worker looked for <jobid>_song.wav. zoo3d_ep12.mp4 and zoo3d_ep13.mp4 now have their songs muxed in (video untouched). On the PC, copies named zoo3d_ep14x/15x/16x_song.wav and a4k_zoo3d_ep18_song.wav are in jobs\, the new worker.py falls back to job["audio"] (loads at the next worker restart), finish.py refuses or repairs a silent raw, and review.py fails a video with no or near-silent audio. Shorts are now 3 a day (8 new cuts added); upload cap per run is 6.
- Nov 14 (daily run, ~04:00 UTC): ep12 and ep13 HELD at the quality gate even after the audio fix: their contact sheets are below docs/quality_baseline (ep12: 8 of 12 frames in one night meadow; both: crowd line-ups, 6-7 scenes, a 50 s static outro with mis-heard captions). Re-renders zoo3d_ep12y and zoo3d_ep13y are on the PC (jobs + <id>y_song.wav = the songs_out mp3); they render right after a4k_zoo3d_ep18 (alphabetical). 13 scenes each: routes.py plus 2 extra outro places ("line" index inside outro1), shows fixed by hand (ep13: verse2 second half giraffe+giraffe_calf, verse3 hippo+hippo_calf; routes.py's word match picked the elephant 'calf' for "a giraffe is a calf too"), and bare-animal shot names replaced with close:<id> (a bare 'giraffe' shot became an empty wide shot of the field). Test stills checked. Finish: `python3 finish.py <ZooBlender/out/zoo3d_ep12y/zoo3d_ep12y_raw.mp4> jobs/zoo3d_ep12y.json --date 2026-11-16 --time "4:00 PM" --nopush --preset 10` (ep13y: Nov 17), confirm the output has audio, review, then upload. Plan status for both is rendering_variety until then. Ledger: 12w/13w entries replaced by 12y/13y.
- Nov 14 (daily run): 4 Shorts scheduled: bxGO367Jkgo (Nov 14 6:30 PM), i4rqbji991k (Nov 15 7:30 AM), pc0zAY86lcE (Nov 15 6:30 PM), Cq7yX_gDLzk (Nov 16 7:30 AM). The scheduled task's own rule caps a run at 4 uploads; DAILY_RUN.md now says 6 (changed Nov 14 by another session) - the scheduled run keeps to 4 until Noelson confirms. Upload flow that worked in the hidden pane: arm via getReader, #select-files-button, textContent fallback for title/description, made-for-kids radio, 3x #next-button by script, #second-container-expand-button by script (a real click on the Schedule header only selects text), real-click date box (144,388), focus+select the input whose value has the year, type date + Enter, focus+select the time input, type + Enter, read back, real-click Schedule (720,535) twice.
- Nov 14 (daily run, 6:45-9:00 AM ET): Studio refreshed: 26,724 views (+4,258), mostly old fact Shorts. 6 uploads: ep12 ssAP26fD0hI (Nov 16 4 PM), ep13 tt34irM1y7o (Nov 17 4 PM), lesson zool_ep01 U0f336VeEjM (Nov 18 4 PM), Shorts qo1yYmWfPbo (Nov 16 11:30, Lions Sleep) and 1hWZMJUm1eA (Nov 16 6:30, Baby Zebra Foal). BKfS-luRPeo = first ep13 upload with mis-heard outro captions ("four"/"foe"), now Private; Noelson may delete it. finish.py clean_extra now also matches captions across two lyric lines.
  PC worker: it looped forever on the cancelled zoo3d_ep16 (STOP file, no DONE: exit code 3 every minute, status stuck on RENDERING). A DONE marker in out\zoo3d_ep16 fixed it. Worker bug: the idle reset `fails = {k: v for k, v in fails.items() if v < 3}` forgets failed jobs, so a job that always fails is retried forever; give cancelled jobs a DONE marker.
  New: zoo3d_ep17y (16 scenes, 9 places, engine.py "after" key = seconds into a section, so long outros get extra places) rendered in 30 min; finished as zoo3d_ep17.mp4 for Nov 21 (cast = zool_ep01's, so never post it next to the forest lesson). zool_ep02 "Amazing Animal Noses" (elephant, rhino, pig, bear, cow; facts sourced in the spec) is on the PC. Raws waiting for the 4K finish: zoo3d_ep14x, ep15x, ep16x (Nov 19/20/22 candidates; ep18 native-4K test is hold_review, moved to Nov 19).
  Upload notes: the raw GitHub CDN serves stale files for a few minutes after a push (even with ?query); fetch from the commit SHA (raw.githubusercontent.com/<owner>/<repo>/<sha>/<path>). In the hidden pane, take a screenshot before reading element rects (they are 0x0 until it renders) and split long scripts (45 s tool timeout). Studio video edit: Visibility at page (1168,685) with a 1400x900 viewport.
  Shorts plan Nov 17 has two cuts from the OLD ep12 render (sleep_zebra, sleep_action, same episode, same day): re-cut them from the new ep12 with fact titles before uploading.

### Nov 14 (noon, production session): TEACHING FIRST + interactive lessons v2
- Noelson (12:01-12:10 ET): shift from music-only to teaching videos: 1 music video + 4 teaching lessons a day, Shorts only from
  lessons, everything native 4K, 5 prototypes for his review, current videos and schedule stay, nothing new uploads before he
  approves. Lessons must be interactive and in-depth with examples on screen; music videos keep their style. See docs/DAILY_RUN.md rule 5.
- New files: `studio/zoo3d/teach.py` (lesson builder v2), `teachprops.py` (answer signs, thinking dots, mystery box, counters and
  ~25 example props), `make_lessons_p2.py` (5 prototype specs zool_ep03..07), `lesson_shorts.py` (4K vertical fact Shorts from the
  lesson RAW with their own captions), `teach_stills.py` (local test stills). Engine additions: prop type "teach" with per-frame
  animation, shots "teach"/"exhibit", formation "teach", location "place" (exact spot for one cast member), job "hold_shots"
  (same framing over several lines = one continuous shot), directive "jumpers", location key "shot" no longer makes a new set.
  New look-alike kinds in chars/animal.py: pink_cub (newborn panda), summer_fox, cat. PC copy: zoo3d\engine.py, teachprops.py,
  chars\animal.py, fonts\Baloo2-ExtraBold.ttf (all sent Nov 14 12:36 ET).
- Measured on the PC (jobs aa_t16 / aa_t32, same 72 frames at 3840x2160): 16 samples = 1.35 s/frame, 32 samples = 1.97 s/frame,
  PSNR 45 dB, no visible difference. Lessons use 16 samples. The 4K song test used 32 (1.7 s/frame); songs can drop to 16 too.
- Background processes started with nohup/& die when the turn ends in this container: run long encodes with the Bash tool's
  run_in_background (finish.py was killed this way once).

### Nov 14 (1:30 PM): thumbnails on every upload, Shorts included
- Noelson: "ensure the new posts are activating with YouTube skills to ensure personalized thumbnails are being applied to all
  videos upon posting". Audit in Studio: the 5 scheduled episodes (Nov 14-18) all show their custom thumbnail. The Animated Zoo
  CAN take custom thumbnails on Shorts: a Short's Details page has the same `ytcp-thumbnail-uploader input#file-loader`
  ("up to 2160 by 3840 pixels (9:16 ratio)", under 50 MB). The 7 scheduled Shorts (Nov 14 6:30 PM - Nov 16 6:30 PM) now have theirs
  (plan "thumb_set": true); the 7 to_upload Shorts have a thumbnail file in brand/zoo/shorts/ and get it at upload.
- Recipe that worked (hidden pane): open studio.youtube.com/video/<id>/edit, wait 8 s, one script: fetch the PNG from
  raw.githubusercontent.com/<owner>/<repo>/<commit sha>/<path>, `new File`, DataTransfer into
  `ytcp-thumbnail-uploader input#file-loader`, dispatch `change`, wait until an `ytcp-thumbnail-uploader img` has a `data:` src.
  Then `find` "Save" and REAL-click the button ref (a scripted `#save.click()` saved only sometimes). Success = toast
  "Changes saved" and the uploader img becomes `.../vi/<id>/sddefault.jpg?v=...` (an auto frame is `vi_webp/<id>/sd2.webp`).
  Never navigate away before the toast: the change is silently dropped.
- Shorts thumbnails: `studio/zoo3d/short_thumb.py` (existing cuts) and `lesson_shorts.py` (lesson Shorts) write 1080x1920 PNGs with
  their own 3 words; text sits at the top of the picture area so YouTube's 3:2 crop keeps it.

### Nov 14 (3:30-3:55 PM): plan confirmed, word sync, enriched props, raw size limit
- Noelson 3:28 PM: "Keep that as the new plan" + use the youtube-network-channels skill on every new video + "graphics improved
  and enriched with details and all words in sync" + "don't make assumptions, say only what is delivered" (DAILY_RUN rule 5).
- Word sync: `studio/zoo3d/wordsync.py` force-aligns every spoken line (PocketSphinx, pip, no network). All 5 prototype lessons:
  605/605, 609/609, 540/540, 567/567, 568/568 words aligned; at pauses the next word starts 23-34 ms (mean) from the measured sound
  onset. Before this, word times were estimated from word length (the counting props could be ~0.4 s off).
- The check also caught two mispronunciations: the Kokoro voice spelled out "Shh." (S-H-H) and "Brrr" (B-R-R-R). wordsync.SAY now
  gives the voice "Shush" / "Burr" while captions keep the written word. teach.py prints CHECK PRONUNCIATION for any word that
  takes far too long.
- teachprops.py got a detail pass (`_detail`): confetti burst on the right answer, sparkles around the mystery box and check marks,
  house with shutters/flower box/chimney smoke/bushes/path, numbered ruler, cars with lamps/bumpers/hubcaps, smiling sun, pool with
  stones/lily pads/reeds, mud with bubbles and grass, den with stone arch, town with road and trees, fork and spoon by the plate.
  `prop_gallery.py` renders all props on one sheet for a quick check.
- zool_ep03 rendered (285 s, 4K) but its raw is 515 MB: over the 400 MB per-file fetch limit. worker.py now has split_big
  (pieces of ~230 MB, lossless); it needs START_RENDER_WORKER.bat restarted once (asked Noelson 3:36 PM).
- The first renders (zool_ep03 done, zool_ep04..07 queued) were made before word sync and the detail pass: zool_ep04..07 cancelled
  (DONE markers / STOP), replaced by zool_ep03b..07b (same lessons, song id zool_epNN, new timing + audio + props) queued 3:49 PM.
  A stopped job keeps being retried by the worker until it has a DONE marker: write DONE, not only STOP.
- Nov 14, 5:15-6:30 PM (lesson format v3; Noelson 5:12 PM: "adjust the shorts to be a minute and half long and long videos to
  be minimum 5 minutes long. Perfect the process and the prompt here to adjust to that and the quality improvement process going"):
  * New specs `studio/zoo3d/make_lessons_p3.py` -> lessons/zool_ep08..12.json ("version": 3): hello, 3 parts of 85-95 s, quiz,
    goodbye. Built: zool_ep08 333.3 s (parts as Shorts 88.2/89.2/89.4 s), ep09 337.2 (88.6/91.3/88.7), ep10 339.9 (88.0/88.6/87.2),
    ep11 350.9 (89.0/88.8/88.8), ep12 336.7 (88.4/87.7/88.9). Word sync 732/732, 709/709, 709/709, 741/741, 718/718.
    Casts: 08 zebra pig koala; 09 giraffe elephant lion; 10 tiger panda cow; 11 polar_bear horse giraffe; 12 arctic_fox monkey bear.
  * Code: teach.py ("checks" = extra question rounds, board cleared before each, Shorts = whole part, FAIL lines + jobs/<id>_problems.json),
    teachprops.py (sign width cap 2.8, flies fs 0.5, plate r 0.4, new props grass + milk), engine.py (teach formation: Milo x -2.8,
    animal x -0.45), lesson_shorts.py (v3: 85-95 s, crop = centre 90% of the width, 100 MB guard, format lesson_fact_short_90),
    review.py (v3 lesson 300-390 s, lesson Shorts 85-95 s and 2160x3840, teach.py problems fail the video), finish.py (v3 lessons are
    written as hold_review until the file studio/zoo3d/LESSON_V3_APPROVED exists).
  * PC at 6:16 PM: zool_ep03b at frame 6,319 of 6,842 (log). zool_ep04b..07b CANCELLED (DONE markers written 6:20 PM). engine.py and
    teachprops.py copied to Documents\ZooBlender\zoo3d. zool_ep08 job + timing + audio (Opus 58k as _song.wav) on the PC; timing +
    audio for zool_ep09..12 are on the PC, their job files go up after their test stills are looked at.
  * 6:38-7:10 PM: test stills looked at for all five lessons (out/chk_ep08/09/11/12.png, out/zool_ep10_sheet.png). Fixed from them:
    answer signs x 2.2 -> 1.95 and width cap 3.0 -> 2.8 (NOT A BEAR badge was at 92.5% of the width), Short crop 3:2 -> centre 90%,
    ep08 fly count was above the exhibit shot (moved to z=3.0; exhibit shots end near z=3.7, teach shots show z=4.2), ep12 snowflake/sun
    lowered for the same reason, ep10 sign text BLACK+WHITE, ep11 plate r 0.22, ep09 arrow over the giraffe's water.
    NOT re-checked with a still after the last change: ep11 plate at r=0.22, ep12 snowflake/sun, ep09 arrow, ep10 BLACK+WHITE sign.
    Open: the giraffe does not bend down while Milo says it bends to drink (no such animation); only 4 of the 5 flies were visible
    in the counted frame; the plate is white on snow.
  * PC queue at 7:06 PM: zool_ep03b DONE 6:32 PM (raw 531.7 MB + 3 parts; old 4:45 format, not finished into a video: superseded).
    zool_ep08 was stopped at 6:38 PM (STOP + DONE) and replaced by job zool_ep08a (same lesson, song id zool_ep08, fly count fix):
    frame 1,102 of 8,000 at 7:06 PM, no errors in the log, worker's own estimate ~151 min left. Then zool_ep09, 10, 11, 12 (all job
    files on the PC). Finish 08a with `finish.py <raw> jobs/zool_ep08a.json` (publishes as zool_ep08.mp4).
  * Variety ledger: entries zool_ep03..07 (never published) replaced by zool_ep08..12.
  * Daily-run scheduled task prompt updated (lengths, nine-step quality loop, hold_review, reporting rule). docs/DAILY_RUN.md rule 4
    "THE QUALITY LOOP FOR EVERY NEW LESSON" and rule 5 "LENGTHS".
  * Old prototypes (zool_ep03.mp4, zool_ep03b when it finishes, shorts3d/zs4k_*.mp4) stay hold_review: under 5:00 / 30-second Shorts.
  * Finish a v3 lesson: stage out\<id>\<id>_raw.partNN.mp4, concat -c copy, `python3 finish.py <raw> jobs/<id>.json --date <d> --time
    "1:30 PM" --nopush --preset 10` (run_in_background), `review.py <id>.mp4 --job jobs/<id>.json`, `lesson_shorts.py <raw> <id>`.
- Nov 14, 9:50-11:00 PM (first v3 lesson finished): job zool_ep08a DONE on the PC 9:38:46 PM (2 h 59 m 51 s, 8,000 frames, 1.30 s/frame).
  Raw staged in 3 parts, joined: 3840x2160, 333.3 s. finish.py -> zool_ep08.mp4 (AV1 4K, 90.5 MB, 333.4 s, hold_review, Nov 20 1:30 PM
  placeholder date), thumbnail brand/zoo/thumb_zool_ep08.png. review.py PASS (after the superseded zool_ep03.mp4 plan entry was set to
  "dropped": same title). lesson_shorts.py -> shorts3d/zs90_zebra_stripes.mp4 88.2 s 70.7 MB, zs90_pig_mud.mp4 89.2 s 81.8 MB,
  zs90_koala_notbear.mp4 89.4 s 78.5 MB (2160x3840, hold_review, review.py PASS each). Encoding the lesson and the 3 Shorts together
  took about 50 minutes on this 2-core container.
  Frames looked at: 14 of the lesson (flies, fly count, all answer signs, mud, SNOUT, joey, leaves), 7 of the Shorts, 3 thumbnails.
  Defects found: sun above the pig cut at the top of the exhibit shot (2:23); Short thumbnails first landed on Milo's close-up (redone
  with "thumb_line"); Short captions small (164 pt from the next cut). zool_ep09 was rendering next on the PC (not checked after 9:38 PM).
- Nov 14 11:00 PM - Nov 15 12:35 AM:
  * Noelson 11:00 PM: "1: approved" (lesson format v3), "2: yes" (re-cut the zool_ep08 Shorts with larger captions), "3: leave songs
    duration according to each necessity you judge". Done: studio/zoo3d/LESSON_V3_APPROVED, zool_ep08.mp4 to_upload Nov 15 1:30 PM,
    the 3 Shorts re-cut (captions 164 pt) to_upload Nov 17/18/19 11:30 AM (three song Shorts moved to later slots), DAILY_RUN rule 5
    and C.1, daily task prompt. NOT decided: the slots for lessons 2-4 a day (one lesson a day at 1:30 PM until he answers).
  * TRAP: `git pull --rebase --autostash` while ffmpeg was still writing a tracked file (shorts3d/zs90_pig_mud.mp4) replaced the
    half-written file: "moov atom not found". Re-cut with --only. Never run git stash/pull while an encode writes into the repo.
  * Noelson 11:40 PM: "Animal baby episode is sloppy, the babies inside the animals is strange, fix that one; the already uploaded
    episode cancel and upload the fixed one". = zoo3d_ep13 "Baby Animal Names!" (video tt34irM1y7o, was scheduled Nov 17 4:00 PM).
    Cause: the 13y re-render has 10 animals on formations with 6 places; engine.set_location wrapped around (slots[k % 6]) and put each
    baby ON its parent in all 8 group scenes. A scan of every zoo job found no other job with more animals than places.
    Fix: engine._formation_spots (every character gets its own free, visible spot; babies beside their parents; lessons unchanged).
    Checked on 6 test stills of the group scenes (out/zoo3d_ep13z/sheet4.png): all 10 characters separate.
    YouTube: tt34irM1y7o set to PRIVATE, schedule removed (11:46 PM, "Changes saved", Private after reload). Not deleted.
    PC: engine.py copied; job zoo3d_ep13z (native 4K, 16 samples, song zoo3d_ep13). To render it before the next lesson, zool_ep11 was
    marked DONE (skipped) and re-queued as zool_ep11a. Order after zool_ep10: zoo3d_ep13z, zool_ep09, zool_ep11a, zool_ep12.
    Plan: zoo3d_ep13.mp4 = "hold_fix". The Shorts zs3d_baby_cub / baby_foal / baby_action were looked at (6 frames each): no baby
    inside a parent in them (two come from the first render, baby_foal shows only single animals); left as they are.
    TO DO when zoo3d_ep13z is DONE: finish.py <raw> jobs/zoo3d_ep13z.json --date 2026-11-17 --time "4:00 PM" --nopush --preset 10,
    review.py, look at every group scene, upload as a NEW video with its thumbnail, schedule Nov 17 4:00 PM, record the new id.
- Nov 15, 1:00-1:30 AM:
  * zool_ep10 DONE on the PC 12:48:16 AM (8,158 frames). Raw joined 3840x2160 339.9 s -> zool_ep10.mp4 (AV1 4K, 90.3 MB, 340.0 s),
    to_upload Nov 16 1:30 PM, review.py PASS, 18 frames looked at (every answer sign inside the 5%-95% lines, magnifier, cub on the
    table, bamboo, fingerprint, counts, grass, milk). Weak spots logged: "tall grass" only reaches the tiger's feet; jungle backdrop
    reads as a flat green wall.
  * The PC took zoo3d_ep13z right after zool_ep10 (frames folder present at 1:01 AM), as planned.
  * Noelson 1:08 AM: "Fit four" -> THE DAILY GRID in docs/DAILY_RUN.md rule 5 (lessons 5:30 AM, 9:30 AM, 1:30 PM, 5:30 PM; Shorts
    7:30 AM, 11:30 AM, 7:30 PM; song 3:30 PM). Not-yet-uploaded plan items moved (songs 4:00 -> 3:30 PM, evening Shorts 6:30 -> 7:30 PM
    from Nov 17). Upload cap per run 6 -> 9. The fixed zoo3d_ep13 goes to Nov 17 3:30 PM (not 4:00 PM).
  * Noelson 1:22 AM: use the task-observer skill, "learn all improvement that works and perfect them next time". -> CLAUDE.md
    "## Working preferences" in the repo root (15 rules) and a line in docs/DAILY_RUN.md: read it first, add one line per run.
- Nov 15, 2:35-3:00 AM (the first "fixed" baby render was NOT fixed; caught before upload):
  * PC job zoo3d_ep13z DONE 2:18:43 AM (3840x2160, 4,080 frames). Frame check of 31 frames: babies STILL inside their parents.
    Cause: C:\...\ZooBlender\zoo3d\engine.py on the PC was the 6:20 PM version (27,147 bytes, no _formation_spots). The 12:27 AM
    device_commit_files call had reported "written", but it re-used the staged path /mnt/user-data/outputs/ZooBlender/v3/zoo3d/engine.py
    from the 6:20 PM copy and the PC received the OLD content. Nothing from 13z was encoded to the repo or uploaded (finish.py killed).
  * RULE (also in CLAUDE.md): every copy to the PC gets a NEW staged file name, and is read back (device_stage_files) and compared by
    md5 before a render depends on it. Done now: engine.py 2e32bf750e73 and teachprops.py cdcbb249c531 on the PC = local (read back).
    Side finding: the PC's teachprops.py had also been the 6:20 PM version (sign width cap 3.0 instead of 2.8) for zool_ep08a, zool_ep10
    and zool_ep09; the frames of ep08 and ep10 that were looked at show every sign inside the picture.
  * Queue now: zool_ep09 is rendering (started ~2:19 AM, old engine: fine for lessons). zool_ep11a and zool_ep12 marked DONE (skipped)
    and re-queued as zool_ep11b and zool_ep12a so that the next scan takes zoo3d_ep13za (the real fix) first, then 11b, 12a.
  * zoo3d_ep13.mp4 stays "hold_fix"; old video tt34irM1y7o stays Private. Upload slot for the fix: Nov 17 3:30 PM.
- Nov 15, 7:15-7:45 AM (check-in session):
  * zoo3d_ep13za (the real fix) DONE on the PC 6:46 AM: raw 3840x2160, 4,080 frames. 32 frames of the RAW looked at before encoding:
    in every group scene each baby stands beside or in front of its parent, none inside. finish.py -> zoo3d_ep13.mp4 (AV1 4K, 170.1 s,
    90.1 MB), thumbnail brand/zoo/thumb_zoo3d_ep13.png, review.py PASS. Plan: to_upload Nov 17 3:30 PM as a NEW video (old tt34irM1y7o
    stays Private). Ledger entry zoo3d_ep13y renamed zoo3d_ep13za (same episode).
  * zool_ep09 DONE on the PC 5:15 AM: raw 3840x2160, 8,092 frames -> zool_ep09.mp4 (AV1 4K, 337.2 s, 86.7 MB), to_upload Nov 16 9:30 AM,
    review.py PASS after one fix: the description contained the banned word "blood" (elephant-ears fact) -> reworded in the spec, the
    song json and the plan. 18 frames looked at: every answer sign inside the 5%-95% lines; the giraffe's water arrow, the 1-2-3 count,
    the four cars and the 5 MILES town are in the picture. Defect logged: at 0:30 the winning GIRAFFE sign is half cut in the close-up.
  * Not uploaded by this session: the daily run started 6:31 AM and may be in YouTube Studio.
- Nov 15, 8:05 AM (check-in session, after pulling the daily run's commit 10e9f17): the daily run is still running (trigger last_run
  PENDING), so this session did NOT open YouTube Studio. zoo3d_ep13.mp4 (fixed) is "to_upload" Nov 17 3:30 PM for whichever session
  uploads first; check Studio for an existing scheduled "Baby Animal Names" before uploading. zool_ep09 / zool_ep10 are "hold_fix" by the
  daily run (answer signs cut in close-up answer shots; re-renders zool_ep09b / zool_ep10a queued). A check-in at 10:30 AM verifies.
- Nov 15, 6:43-9:00 AM ET (daily run):
  * Views (Studio Content list + overview): 30.4K views / 28 days, 7,406 / 48 h, 68 subs. Fact Shorts still lead (Ants +549, Octopus +423,
    Camel +288 since Nov 14); new song-cut Shorts 3-69. Impressions/CTR/AVD per video NOT read. docs/ANALYTICS.md, Command Center
    analytics/animated-zoo-2026-11-15 + ops/status v31.
  * Uploads (2 of 9): zool_ep08 "Who Am I?" ulm1vcaY7ZM, Nov 15 1:30 PM; zoo3d_ep13 fixed "Baby Animal Names!" lHrOXq1Ccvo, Nov 17 3:30 PM
    (new video; tt34irM1y7o and BKfS-luRPeo stay Private). Both: review.py PASS, custom thumbnail seen as data: img, "scheduled" dialog read.
  * HELD: zool_ep09 and zool_ep10. Frame check of the reveal moments: when an answer line is a close-up, the answer signs (still up for the
    "hold") are cut by the right edge (ep09 0:30 GIRAFFE, ep10 0:31 STRIPES, 3:28 SPOTS). Same pattern found in the specs of zool_ep12 (monkey)
    and in zool_ep11's hello (YES/NO signs cut in a vista shot, missing in the close:host reveal).
    Fix: teach.py forces the 'teach' shot on every line that starts while answer signs are up; studio/zoo3d/fix_sign_shots.py patches an
    existing job without re-voicing. Re-render jobs (test stills looked at for every changed line): zool_ep09b, zool_ep10a, zool_ep11c
    (hello lines 3-6 'wide' + YES/NO signs at z 3.95), zool_ep12b. zool_ep11b was stopped at 8:54 AM (STOP+DONE), zool_ep12a skipped (DONE).
  * New lessons (make_lessons_p4.py, facts read Nov 15 at SDZWA Library fact sheets, Save the Rhino, Missouri Dept. of Conservation, NPS,
    eXtension Horses): zool_ep13 "Super Senses!" (hippo, rhino, fox; 347 s, parts 93.2/92.3/87.7) and zool_ep14 "Baby Animals" (bear+cub,
    horse+foal, elephant+calf; 340 s, parts 86.6/88.5/93.0). teach.py: no FAIL line, 747/747 and 753/753 words aligned. Test stills looked
    at (9 + 4 frames ep14, 9 ep13). Variety OK, recorded. Jobs + timing + audio (Opus 56k as _song.wav) on the PC, md5 read back.
    Only TWO new lessons were written this run (the run asks for four).
  * PC queue at 8:55 AM (worker picks alphabetically): zool_ep09b rendering, then zool_ep10a, zool_ep11c, zool_ep12b, zool_ep13, zool_ep14
    (about 3 h each). Finish 09b/10a/11c/12b with their own job file (they publish as zool_ep09/10/11/12.mp4); frame-check every reveal.
  * Next slots: Nov 16 9:30 AM zool_ep09 (from 09b), 1:30 PM zool_ep10 (from 10a); Nov 17 lessons from 11c/12b; Nov 18 from ep13/ep14.
  * wordsync.EXTRA: peekaboo, yip, kits. Note: a pgrep -f loop matches its own bash command line; don't wait with "while pgrep -f".
- Nov 15, 12:05-2:30 PM ET (check-in session; the daily run ended 8:57 AM):
  * Studio (read only): lHrOXq1Ccvo "Baby Animal Names" is Scheduled Nov 17, 2026 3:30 PM, made for kids; tt34irM1y7o and BKfS-luRPeo are
    Private. Nothing was changed in Studio.
  * zool_ep09b DONE on the PC 11:51 AM (8,092 frames, 3 parts joined) -> zool_ep09.mp4 (AV1 4K, 337.2 s, 87.0 MB), review.py PASS,
    plan "to_upload" Nov 16 9:30 AM. 30 raw frames + 6 final frames of the six answer reveals looked at: every winning sign is whole.
    finish.py had put WHO WINS? back over the giraffe's eyes (old thumb_frame 1143): thumbnail restored from git, thumb_frame now 1265.
  * FOUND in the same look (34 more raw frames) and ALSO in zool_ep08 "Who Am I?" (public since 1:30 PM today, same frames checked in the
    final file): (1) quiz: the green check covers the answering animal's face in the close-up (lion 5:16 of ep09, koala 5:12 of ep08);
    (2) quiz: the "?" badge covers the middle of QUIZ TIME!; (3) the 3D word's end is behind a wide top sign; (4) a close-up while the sun
    example is up shows only a ray of it (2:32 ep09, 2:23 ep08). zool_ep08 was NOT touched (the owner approved that video; his call).
  * Fix: studio/zoo3d/fix_layout.py patches a job without re-voicing; teach.py does the same for new lessons (teach.py was NOT run
    after the edit: the next lesson build is its first test). Stills looked at for every quiz answer of ep09/10/11/12/13/14's
    back-left animal and for all three answers of every one of the six lessons: faces clear, checks at least 95% visible
    (the elephant's check touches the edge of its ear; Milo's head touches the edge of the polar bear's and the bear's check).
  * PC: zool_ep11c.json, zool_ep12b.json, zool_ep13.json and zool_ep14.json REPLACED with the patched jobs before they start (md5
    57d116cfedd7, a5960e53a901, 8ca68f1b9e6d, dcf737b3e12b; each read back = local; jobs/ in the repo holds the same files). New slice jobs (render only
    a frame range; they run after zool_ep14, about 3-4 AM Nov 16): zool_ep09q [6913,7635) quiz, zool_ep09s [3448,3789) sun line,
    zool_ep10q [6898,7611) quiz (read back = local). zool_ep10a was already rendering with the old layout (frame 6,545 of 8,159 at 2:20 PM).
  * To use a slice: stage out\<slice>\<slice>_raw.mp4 and the full raw, then
    `python3 splice_slices.py <full raw> <out raw> <09q raw>:6913 <09s raw>:3448` (checks the frame count; tested on a small copy),
    then finish.py with the ORIGINAL job (jobs/zool_ep09b.json / zool_ep10a.json), look at the quiz frames, review.py.
  * Still stills: one Blender at a time, at most 10 stills per run (two at once: out of memory, one run was killed).
  * Next: zool_ep10a ends about 3:00 PM (finish as it is for Nov 16 1:30 PM, slice later); zool_ep11c about 6 PM, zool_ep12b about 9 PM,
    zool_ep13 about midnight, zool_ep14 about 3 AM, then the three slices. zool_ep11/12/13/14 need no slice.
- Nov 15, 2:50-3:05 PM ET: Noelson: "Make the decision yourself and start uploading, don't ask me every time" -> CLAUDE.md rule. zool_ep09.mp4
  uploaded from commit 04a418c and SCHEDULED Nov 16 9:30 AM: wzJiaHEj6tY (thumbnail attached in the dialog, data: img seen; Details page read
  back: title, 1,637-character description, made for kids, custom thumbnail; visibility showed "Pending" while 4K was processing).
  Decisions taken: (1) lessons are uploaded as soon as they pass the frame look; (2) a spliced, checked file replaces an uploaded one on the
  same slot (old one Private) only before its publish time; (3) the public zool_ep08 stays as it is.
- Nov 15, 3:08-3:50 PM ET (check-in): Studio: wzJiaHEj6tY (zool_ep09) reads Scheduled, Nov 16, 2026, 9:30 AM.
  zool_ep10a DONE on the PC 3:00 PM (8,158 frames, 3 parts joined) -> zool_ep10.mp4 (AV1 4K, 340.0 s, 90.3 MB), review.py PASS; 18 raw and
  6 final frames of the six answer reveals looked at (every winning sign whole), 18 frames of examples and quiz. Thumbnail LOOK CLOSE!
  looked at (words in the sky). Uploaded from commit 03ae1df and SCHEDULED Nov 16 1:30 PM: 8IgNBQcHiZw (dialog and Details page read back,
  thumbnail attached). Old quiz layout still in it (check on the cow's face 5:15); slice zool_ep10q replaces it if ready in time.
  The Short zs90_tiger_skin was cut from the OLD zool_ep10 render (frames looked at: the answer is a close-up, no sign in the picture):
  re-cut from the zool_ep10a raw with lesson_shorts.py --only.
- Nov 15, 6:15-6:50 PM ET (check-in): zool_ep11c DONE on the PC 6:12 PM (8,420 frames) -> zool_ep11.mp4 (AV1 4K, 350.9 s, 88.0 MB), review.py
  PASS. First lesson rendered with fix_layout.py: quiz word, "?" badge and the three checks looked at in raw frames (faces clear; the giraffe's
  check touches the left edge at 5:22). Thumbnail: COUNT THE BONES! was on the giraffe's eyes -> words at the bottom (job "thumb_align": 1,
  new option in finish.py). Uploaded from commit 019fc27 and SCHEDULED Nov 16 5:30 PM: mdOiBUzxczo (dialog + Details page read back).
  Studio list 6:48 PM: 8IgNBQcHiZw and wzJiaHEj6tY read Scheduled Nov 16; "Who Am I?" and the 4 PM song read Public.
  Uploads on the channel since 7 AM Nov 15: 2 (daily run) + 3 (this session). DECISION: zool_ep12 goes on Nov 16 5:30 AM (last free
  lesson slot of Nov 16) when it passes the frame look tonight; zool_ep13/14 are for Nov 17.
- Nov 15, 9:22-10:05 PM ET (check-in): zool_ep12b DONE on the PC 9:10 PM (8,080 frames) -> zool_ep12.mp4 (336.7 s, 86.6 MB). 18 raw frames of
  the six answer reveals, 9 quiz frames and 27 example/hello/goodbye frames looked at. Reveals and quiz are right (checks beside the heads).
  NOT UPLOADED: the HOT thermometer's sign covers the bear's face in the hello for 11 s. DECISION: hold_fix, Nov 17 1:30 PM; Nov 16 5:30 AM
  stays empty. Slice zool_ep12h [0,496) on the PC (md5 4ba8efc4ab10, read back = local); stills of the corrected hello looked at (four
  faces visible, word alone, then 1-2-3 alone). zool_ep14.json on the PC patched again before its render (hello count line wide, word
  leaves first; read back = local). teach.py: same two hello rules (not run since the edit). The local 12b raw was deleted to free disk
  (re-stage the three parts from out\zool_ep12b for the splice).
  PC order from here: zool_ep13 (frame 1,897 of 8,324 at 9:54 PM), zool_ep14, then slices 09q, 09s, 10q, 12h.
- Nov 16, 12:27-1:10 AM ET (check-in): zool_ep13 DONE on the PC 12:16 AM (8,323 frames) -> zool_ep13.mp4 (AV1 4K, 346.9 s, 90.4 MB), review.py
  PASS; frames looked at (see the plan note). Uploaded from commit 1c867bf and SCHEDULED Nov 17 9:30 AM: tXURpJDJE04 (date picker read
  "Nov 17, 2026" before the click; dialog + Details page read back). Uploads on the channel since 7 AM Nov 15: 2 (daily run) + 4 (this session).
  PC 1:06 AM: zool_ep14 is rendering (started about 12:16 AM); the slices 09q, 09s, 10q, 12h follow.
- Nov 16, 3:50-5:30 AM ET (check-in): PC: zool_ep14 DONE 3:15 AM (3 parts, NOT finished here: for the daily run, Nov 17 5:30 PM slot;
  its job has the quiz fix and the hello count fix); slices zool_ep09q/09s DONE 3:47 AM, zool_ep10q 4:11 AM, zool_ep12h 4:25 AM.
  * splice_slices.py rewritten (first version killed for memory on 4K): every piece its own ffmpeg, joined by stream copy; new `--cover`
    for the 7 frames after a quiz/hello slice where the old frames still show the section word shrinking away. NEXT TIME make the slice's
    frame_range end 12 frames into the next section instead.
  * zool_ep09: spliced (09q at 6913, 09s at 3448, --cover 7635:12:1480:220:900:260 done by hand), slice frames + all four seams + 18 final
    frames looked at, review PASS, uploaded from commit 34dd853, SCHEDULED Nov 16 9:30 AM: WDlKaVPnu-4 (list read: Scheduled). Old
    wzJiaHEj6tY set to Private (list read: Private).
  * zool_ep10: spliced (10q at 6898, --cover 7611:9:1500:260:820:170), 12 slice frames + seams + 15 final frames looked at, review PASS,
    uploaded from commit da02215, SCHEDULED Nov 16 1:30 PM: F2TrIgZA3HY (dialog + Details page read back).
  * Studio: after midnight the schedule date picker defaults to TOMORROW. For a same-day slot open the calendar (real click on the date
    box, wait 2 s, read the day cell's position by script) and click today's cell. A click on a stale position hit "Save or publish" and
    armed "Publish" (Public): nothing was published (the button was read before every click). ALWAYS read the button text before clicking it.
  * 5:31 AM: old zool_ep10 upload 8IgNBQcHiZw set to Private (list read: Private; F2TrIgZA3HY read Scheduled Nov 16 first).
  * zool_ep12: spliced (12h at 0, --cover 496:9:1300:150:1350:270), finish.py from the spliced raw, 27 final frames + thumbnail looked at
    (hello: four faces clear, word then 1-2-3; six answer reveals whole; three quiz checks beside the heads), review PASS, uploaded from
    commit 6cad283, SCHEDULED Nov 17 1:30 PM: luS9bWs3hG8 (dialog + Details page read back; list row read "Scheduled ; Nov 17, 2026" at 5:58 AM).
    Left in and logged: HOT/COLD sign plates' blank edges touch the frame edge at 0:16-0:20 (next lesson: group-scene side props at
    |x| <= 2.9; teach.py NOT changed yet). Shorts tab read 5:33 AM: three Nov 16 Shorts read Scheduled (times not read).
  * NOT done here: zool_ep14 (DONE on the PC, 3 parts in out\zool_ep14) is not finished or checked; Nov 17 5:30 AM lesson slot is empty;
    Nov 17 5:30 PM is for zool_ep14. teach.py's Nov 15-16 rules have not run on a new lesson yet.
- Nov 16, 6:44 AM-9:40 AM ET (daily run):
  * Views (Studio Advanced analytics, lifetime): 32,766 views, 371,491 impressions, 2.2% CTR. Ants +186, Octopus +155, Lion song-cut Short +119,
    Snail +109, Camel +87 since Nov 15. First v3 lesson "Who Am I?" 5 views (Content list); its CTR/retention not in the table yet.
    docs/ANALYTICS.md, Command Center analytics/animated-zoo-2026-11-16.
  * Uploads (4 of 9, all with custom thumbnails seen as data: img, "Video scheduled" dialog read, list rows read Scheduled):
    zool_ep14 "Baby Animals for Kids!" Jxf5Dgz4btk Nov 17 5:30 PM (finished here: 339.7 s AV1 4K, 67 raw + 8 final frames looked at,
    thumbnail redone as WINTER DEN! because FIRST STEPS! sat on the bear-and-den frame); Shorts zs90_bear_cub 3e6ZuMoRujM Nov 17 7:30 AM (new cut from
    zool_ep14, 86.6 s), zs90_zebra_stripes aNdFX35OUMU Nov 17 11:30 AM, zs90_tiger_skin 8egrAUdIMVY Nov 17 7:30 PM. Song-cut zs3d_sleep_zebra
    taken off Nov 17 7:30 AM (status spare_song_cut).
  * New lessons zool_ep15-18 (make_lessons_p5.py; facts read Nov 16 at SDZWA Library fact sheets and Primate Info Net): ep15 What Do Animals Eat
    (panda, koala, zebra; 328 s), ep16 Amazing Animal Feet (polar bear, tiger, hippo; 334 s), ep17 Whose Tail Is This? (lion, monkey, giraffe; 327 s),
    ep18 Hot or Cold? (elephant, koala, tiger; 331 s). teach.py: no FAIL line, 100% words aligned. 6-10 test stills each looked at, fixes stilled again.
    Jobs PATCHED after teach.py (not re-voiced): hello places (variety), 3D word on at the fact line, PADDLES! sign -> WIDE FEET!, ep17 tail props +
    flies at z 1.6 with leave 3.3 s, ep18 tiger sits in the pool (visit place z -0.45) on lines 3-4. Variety recorded. teachprops.py ("tail") copied
    to the PC zoo3d folder; all 13 files read back, md5 = local.
  * PC queue 9:35 AM: zool_ep15 rendering (started about 7:45 AM), then ep16, ep17, ep18 (about 3 h each). Slots: Nov 18 9:30 AM ep16, 1:30 PM ep15,
    5:30 AM ep17 (Nov 18 5:30 PM stays empty: zool_ep01 is at 4:00 PM), Nov 19 ep18. ep17 is the first render with the tail prop: look at its tail
    and flies frames. Every one still needs finish.py, the frame look, review.py and its Shorts.
  * NOT done: no new song queued. zoo3d_ep19y (Good Morning, Farm! at native 4K, re-routed places) failed its stills: the horse is half out of the
    picture in its own verse and missing from the bridge and outro shots (close:<id> shots did not take effect in the 4-character song).
    jobs/zoo3d_ep19y.json is in the repo, not on the PC. Nov 17 5:30 AM lesson slot is still empty.


### Nov 16, 10 AM: channel watermark (Noelson: "include watermark on all videos on upload with the channel characteristics")
  * YouTube's own channel watermark is not available on made-for-kids videos (support.google.com/youtube/answer/10456525, read
    Nov 16), so the mark is burned in: Milo's channel picture (brand/avatar.png) in a white ring + "The Animated Zoo" in Baloo 2
    ExtraBold, 88% opacity. `studio/zoo3d/watermark.py` (build / still / apply / check / corner).
  * finish.py: top left on every episode (job "watermark_pos": "tr" for top right), stops if the mark is not in the output.
    lesson_shorts.py: centred above the Short's title. review.py fails a video without the mark. Thumbnails: no mark.
    Tested: finish.py's filter graph on 6 s of 4K (AV1 10-bit, sound kept, mark found, both corners); lesson_shorts.make() on a
    16 s cut (mark found). A full finish.py run with the mark has NOT happened yet: zool_ep15-18 will be the first.
  * Waiting files re-encoded with the mark (frames looked at, sound stream present): Shorts zs3d_baby_action, mama_giraffe,
    milo_lion, count123, knees_paws, sleep_action, zs90_pig_mud, zs90_koala_notbear; songs zoo3d_ep17 and zoo3d_ep18 (held; corner
    sheets: nothing under the mark; ep18 encoded twice because the first pass undershot, 73 -> 62 MB, now 69.8 MB). review PASS read for zs3d_baby_action and zs90_pig_mud.
  * NOT marked: everything already uploaded or scheduled (through Nov 17, plus zool_ep01 on Nov 18) and the held zs4k_* Shorts.
  * Top right is where the answer sign's check mark sits (WHITE sign, zool_ep12 1:43), so top left is the default. For every new
    lesson LOOK at `watermark.py corner <file> <sheet.jpg>` before uploading.
  * Corner sheets of two whole lessons (mark laid on for the look only; both are scheduled without it): zool_ep14 nothing under
    the mark; zool_ep11 the giraffe's face in its close-ups (5:05, 5:25, 5:45) and the top of the YES sign (0:10-0:25). So a
    lesson can need job "watermark_hide": [[from, to], ...]: the mark fades away (0.3 s) for those moments. Tested on 32 s of
    zool_ep11 (frames: up, fading, away, back) and in finish.py's filter graph on 6 s. A looped-picture version of the fade was
    killed for memory on 4K; the fade now works only on the mark's own rectangle cut from the video.
  * NOT done: no lesson has been finished with hide windows from a real job yet; nobody has chosen windows for zool_ep15-18.

## Cartoon pipeline (Nov 16, 2026) - APPROVED by Noelson Nov 16, 3:36 PM ("cartoon formats are approved, build and post")
- Why: his brief of Nov 16 (three pillars: songs 3D, adventure stories and fact lessons cartoon, Shorts cartoon). Findings, style bible and
  content plan: `docs/cartoon/findings.html`, `bible.html`, `plan.html` (built by the three build_*.py files next to them).
- Engine: `studio/cartoon/toon.py` (HyperFrames: HTML + SVG + GSAP, 24 fps, 4K), art in `art.py` (Milo, camels, desert) and `art2.py`
  (elephants, Mango, Poppy, Clover, Hazel, Tula, savanna, jungle, ocean, Arctic, farm, night forest). One episode = one file in `episodes/`.
- Order of work for one episode:
  1. read the facts at their sources, write them into the episode file's docstring;
  2. `python3 toon.py <id> --plan` until "fails" is empty;
  3. `python3 toon.py <id> --stills <t1,t2,...>` for the end of EVERY shot, `python3 sheet.py out/<id>/proj_l sheet.jpg 6 480`, look, fix, again;
     the same with `--short 0` and `proj_p` for the 9:16 version;
  4. `python3 toon.py <id>` and `python3 toon.py <id> --short 0` (render); `--audio` puts new sound on a picture that is already rendered;
  5. `python3 pace_check.py out/<id>/<id>.mp4 --max 8`, `python3 ../zoo3d/watermark.py check <file>` and `corner <file> <sheet.jpg>`;
     frames of the finished file at the end of every shot, looked at;
  6. `python3 thumb.py <id>` (refuses more than 3 words or a word of the title).
- Hums and songs inside a cartoon (Nov 16, after the owner's note on the camel lesson): a shot with `sing={...}` is sung by sing.py and the show's loop is silent while it plays. `"hum": True` makes the voice hum "mmm" on the notes (sing.hum_word: the "m" of that Kokoro voice gives the colour, the notes give the pitch); `"level"` sets how loud (0.26-0.3 puts a hum at the narration's level, -21 dBFS); `"style": "lullaby"` is the soft music box; a word written `~` is played by the bells alone. Write the notes in C. Give the shot `who=""` so no mouth opens for a hum. `("sleep", at, who)` shuts a camel's eyes for the rest of the shot. Check by numbers (pitch of each note, level against the narration) and send the owner the sound: nobody here can listen.
- Listening, limits found the same night: with a speaking voice in the file the tool judges only level, silences, tempo, balance and long loud pure tones (a beep); short tones, clashes and clicks are judged only on music without speech (`--episode <id>`, or `--music-only` for a music file), because vowels read as "wrong notes" and spoken s/t/k as "clicks" (two narrated Shorts gave dozens of false findings before this). Known and harmless in the first cartoon loop: E4 over F for 0.3 s at every A minor to F change (an F major 7 colour), reported as a clash.
- Listening (Nov 16): `python3 studio/listen/listen.py --episode <id> [--from a --to b]` rebuilds the episode's music without the speaking voice and reports held tones, tones outside the key of C, semitone clashes, the tempo it hears and the share of attacks on the half-beat grid, clicks, silences, level; `listen.py <file> --key C --bpm 96` does the same on any finished file (there the faint findings are often the speaking voice, the LOUD ones are real). It writes `<name>_listen.json` and `<name>_listen.png` (spectrogram with red bars on out-of-key tones, pitch classes, level): read the picture. Proof on the first camel upload, 47-58 s: it marked A#3 (233 Hz) for 0.81 s at 51.05 s and 54.3 s as the loudest held tones and outside the key, which was the beep the owner heard. On the fixed lesson's music: no tone outside the key, tempo heard 95.5, hums read as written (Sandy C5 G4 E4), and Mama's first hum note G3 about 8 dB weaker than her other two (open, see IMPROVE).
- Music and sync like the 3D videos (Nov 16, owner: "implement on the 2D videos same process [as] the 3D for the music and sync"): `EP["beat"] = True`. What it switches on in toon.py: `bed3d` (zoo3d/lesson.py's music, 96 bpm, with teach.py's ducking 0.42 -> 0.12 under the voice), cuts snapped to the half-beat inside the silence before each line (the voice does not move), sung shots start on a beat, `idle_beat` (breath and tail one beat, head two beats, starting on the grid), mouth envelope at 24 per second, `sync` in the plan output. `TOON_BEAT=1 python3 toon.py <old id> --plan` tries it on an older episode without changing its file (it overwrites out/<id>/<id>_timing.json: run the plan again without it afterwards). Camel lesson measured both ways: cuts on the half-beat 8 of 85 -> 85 of 85, hums entering on a beat 0 of 4 -> 4 of 4, length 318.7 -> 320.3 s, voice 15 dB over the music.
- Multilingual (owner's brief Nov 16, `docs/multilang/`): one picture, extra voice tracks fitted into the English lines' slots. `python3 studio/multilang/build.py <id> --fit` lists lines that are too long, `build.py <id>` writes `packages/<id>/` and READY or NOT READY. Translations are `studio/cartoon/episodes/lang/<id>.<code>.json`. It uploads nothing; a track goes on YouTube only after the owner has heard it and said yes. Run it as a tracked background command (10 minutes the first time, the voices are cached after that).
- Starting a render (Nov 16, three Shorts lost this way): a render started with `nohup ... &` inside a shell call is cancelled the moment that shell call returns if HyperFrames is already drawing ("render_cancelled_parent_exited" in the log, also with setsid and stdin from /dev/null). Start every render as a tracked background command of the session (it reports when it ends), one at a time, or make sure the shell call returns within 2-3 s, before the voice lines are built. HyperFrames also refuses to start with less than 1 GB free: delete `<id>_silent.mp4` of finished films first.
- Measured on the session's machine (2 cores): zc_ep01 (304.7 s) rendered in 37 min, za_ep01 (304.5 s) in 33 min, the Short (87.7 s) in 13 min.
  A changed ending can be rendered alone: `--from <keyframe time> --to <end>`, then join with the first part cut at that keyframe
  (`-video_track_timescale 12288` on the new part first, or the joined file's clock is wrong). Never run stills for an
  episode while that episode is rendering: both write the same `proj_l/index.html`.
- Voices: Kokoro (sing.py) per character from EP["cast"], pitched with WORLD (`toon.shift`); sung refrains from `sing.build`. Nobody has
  listened to them: they were checked by word alignment (every word placed, also on the pitched voices) and loudness only.
- Posting a cartoon video: the long ones are re-encoded to 4K AV1 for the repo (`ffmpeg -i out/<id>/<id>.mp4 -c:v libsvtav1 -preset 9 -b:v 2150k -svtav1-params tune=0 -g 240 -pix_fmt yuv420p10le -c:a copy -movflags +faststart cartoon/<id>.mp4`,
  about 72 MB, 20-25 min each on 2 cores), then `toon.py --check4k`, `watermark.py check`, `review.py cartoon/<id>.mp4` (PASS), frames looked at, commit, push, Studio ("Posting" above). Shorts go into `cartoon/` as rendered (about 50 MB).
- Studio in fewer steps: `studio/studio-upload2.js` (armFile, zfill reads title, description, thumbnail, date and time from the plan file at the pushed commit, zthumb, zsched, zdate, ztime, zread, zdone).
  Five cartoon uploads were scheduled with it on Nov 16; the real clicks that stay are Select files, the thumbnail's Upload file tile, the date trigger, the typed date and time, and Schedule.
- New episodes start from `kit.py` (cameras for 16:9 and 9:16, `WV` = a 9:16 view that holds the named characters whole, words with their 9:16 place, props with a 9:16 place) and set `"nest": True` in EP.
  Write every part 83-90 s long so each part plus its hook is a Short of 85-95 s. A Short is `{"part": n, "extra_first": [hook shot], "extra_last": [...]}`; its title band is two lines of at most 15 and 10 letters.
- 9:16 stills: `studio/cartoon/stills.sh <id> <short index | L> <sheet.jpg> [cols] [width]` = `toon.py <id> --short <n> --plan`, then `--stills` at t1-0.3 of every shot from `<short id>_timing.json`, then `sheet.py out/<id>/proj_p sheet.jpg 8 300`. Never while a render of the same episode runs.
- Not built: the closing "next adventure" picture, a Short cut from the adventure, voices for Poppy, Tula, Clover and Hazel, the playlists.

### Nov 17, 12:30 AM: no overnight loop (Noelson: "save credits and keep production on schedule so schedule items for the night instead")
  * The night's work is scheduled tasks at fixed times, not a session that keeps waking itself. One cartoon run tonight (1:00 AM, `docs/CARTOON_RUN.md`); everything else is the 6:31 AM daily run.
  * FOR THE 6:31 AM RUN, songs: `zoo3d_ep20` Trunks Up! (elephant) and `zoo3d_ep21` Swing-a-Ding! (spider monkey) were written with `make_specs_v3.py zoo3d_ep20 zoo3d_ep21`
    (facts read Nov 16 11:58 PM, quotes in the file) and their `.song.json` copied to the PC at 11:55 PM (read back, same md5; worker was IDLE). Collect them from `songs_out`
    (step B.2: timing, routes.py, variety, test stills, job to the PC). `make_specs_v3.py` now builds only the ids it is given.
  * FOR THE 6:31 AM RUN, uploads: nothing was uploaded after 11:19 PM. Ready and not uploaded: Shorts zs3d_baby_action (Nov 18 7:30 AM), zs90_pig_mud (Nov 18 11:30 AM),
    zs90_koala_notbear (Nov 19 11:30 AM), song zoo3d_ep17 (Nov 21 3:30 PM). Count of the last 24 hours at 11:52 PM: 18 (the oldest four fall out at 12:53, 4:56, 5:25 and 5:51 AM).
  * Cartoon adventure za_ep02 (Tumble and the Big Muddy Puddle): first draft, plan check passes, NO stills looked at. Slot Nov 19 5:30 AM reserved as "in_production" in upload_plan_3d.json.
    New: `studio/cartoon/art3.py` (mud hole and props), muddy elephants `tumble_mud` / `elephant_mud` (clean ones unchanged by hash), kit.py knows the new kinds.
  * This workspace: the paused channels' folders are left out of the working copy (sparse checkout; they stay in git) because the disk allowance was down to 989 MB.
  * PC and 2D: the PC cannot render cartoons yet (Node.js is not installed there; a download needs the owner's yes). Cartoons are rendered in the cloud; the PC renders the 3D songs and lessons.

- Nov 17, 6:42 AM ET- (daily run, part 1):
  * Views (Studio Advanced analytics, lifetime, 7:30 AM): 34,661 views (+1,895 since Nov 16 8:40 AM), 393,680 impressions, 2.1% CTR. Lion song-cut Short +150, Ants +140,
    Octopus +128, Snail +115, Camel +83. v3 lessons 3-9 views after 1-2 days, songs 4-12 (Content list). docs/ANALYTICS.md, Command Center analytics/animated-zoo-2026-11-17.
  * PC at 6:42 AM: IDLE. zool_ep15-18 DONE Nov 16 (3 parts each). The worker had rendered zoo3d_ep20/ep21 on its own from the song engine's default jobs (1920x1080,
    no scene plan): NOT usable. 4K job zoo3d_ep20y (routes.py, variety OK and recorded, 'side' shots -> dolly/wide, verse words removed after stills showed the cast from
    behind and GRAB! cut) sent at 7:24 AM, read back same md5; rendering at 3.72 s/frame (3,840 frames). zoo3d_ep21 has no 4K job yet.
  * Finished: zool_ep15 (90.4 MB AV1 4K, 328 s; thumbnail redone on the bamboo frame, job thumb_frame 912), zool_ep16 (89.7 MB, 333.6 s). Both: review PASS, answer
    reveals + goodbye frames looked at, watermark corner sheet looked at (nothing under the mark), listen.py: no clicks/silences, -15.5 LUFS (measured, not heard).
  * Uploaded (custom thumbnails, "Video processing/scheduled" dialog read): zool_ep15 ShDmhyJuoeM Nov 18 1:30 PM; zool_ep16 0NqRykGsKwY Nov 19 1:30 PM; Shorts
    zs90_pig_mud IV3TzHjRQMM Nov 18 11:30 AM, zs90_koala_notbear jGkxqn4Dyvc Nov 19 11:30 AM; song zoo3d_ep17 27dOgZh10N4 moved to Nov 19 3:30 PM (thumbnail redone:
    PANDA! sat on the panda's face; variety recorded). Count of the last 24 h after these: 20 (commit log). The oldest four fall out at 2:33 PM.
  * Studio refuses '<' or '>' in a description (zool_ep15's facts had '>90%'): review.py now fails it.
  * New lessons zool_ep19-22 (make_lessons_p6.py, facts read Nov 17), no FAIL line, 100% words aligned, 10 stills each looked at; late-cued signs moved to early words
    in the jobs (den, magnifier, CHEW CHEW!, COZY NEST, HELLO SNIFF!, 25, NIGHT TIME x2, sun, SLEEPING PIT). All four on the PC (read back: same md5; the wav files come
    back 5.8 KB larger from the bridge but decode to identical audio). Queue: zoo3d_ep20y, then the four lessons (about 3 h each).
  * Defects logged in docs/IMPROVE.md: hello/goodbye words cut by the frame top (teach.py now z 3.15 for both; ep19/ep20 jobs patched), quiz answer close-ups that turn an
    animal away (zebra ep15, polar bear ep22 stills: still open), song 'side' shots.
  * zool_ep17: watermark corner sheet showed the giraffe's face under the mark at 5:10 -> job watermark_hide [[303.5, 308.0]]; the first finish with the hide window was
    killed for memory (ran next to bpy); finishing again alone. zool_ep18 finish and four Shorts (polar_paws, tiger_claws, lion_tuft, elephant_ears) queued after it.
  * 11:25 AM: zool_ep17 and zool_ep18 finished and checked (see commit f17e182); four lesson Shorts cut and checked (polar_paws, tiger_claws, lion_tuft, elephant_ears).
    The Shorts' song tracks on the PC are Opus inside .wav names (2.5 MB); lesson_shorts.py reads them fine. Waiting for upload room: 20 in the last 24 h until 2:33 PM.
    To upload at 2:40 PM, soonest first: zs90_polar_paws (Nov 18 7:30 AM), zool_ep17 (Nov 19 5:30 PM), zool_ep18 (Nov 20 1:30 PM), zs90_tiger_claws, zs90_lion_tuft, zs90_elephant_ears.
- Run note Nov 17, cartoon run (scheduled task, 12:39-3:05 PM ET): za_ep02 "Baby Elephant Tumble and the Big Muddy Puddle" finished and SCHEDULED for Nov 19 5:30 AM ET (GxNV3lIIkyA).
  * Stills of all 77 shots looked at in three rounds (sheets of 16 at 480 px, doubtful and touching shots at 960 px), about 40 fixes in the episode file (list in docs/IMPROVE.md); plan check passes (302.9 s, 76/76 cuts on the half-beat, 3/3 songs on a beat, 697/697 words).
  * Rendered twice in 4K (29 min each): the first file's frames showed the answer check marks for only 0.1-0.3 s, so the reveals moved to wait:2.0 and Milo sits lower under the signs; second file: --check4k, pace_check (0 stretches over 8 s, longest 6.8 s), watermark check, corner sheet, 83 frames (every shot end and the four reveals) looked at.
  * Sound: listen.py --episode (music alone): key C, nothing outside the key, no clicks or silences, tempo 95.2; six E4-over-F moments of 0.3-0.55 s (the known F major 7 colour of the bed); closing songs read again with --from 286 --to 300. Finished file: -15.4 LUFS, peak -1.3 dB, no silences. Measured, not heard: Tumble's, Mango's and Mama's voices, the refrains and the pronunciation are for the owner's ears.
  * AV1 4K 68 MB (17 min), thumbnail SPLASH TIME! (muddy Tumble, splash moved off his trunk), review PASS, contact sheet looked at. Upload with the helpers typed into the page (Studio's Trusted Types refuse eval of the fetched studio-upload2.js: paste its functions as code). Made for kids, custom thumbnail, date typed, time typed, button read Schedule; Studio: "will be set to public on November 19, 2026 at 5:30 AM".
  * Uploads in the commit log for the 24 h before this one: 16; this is the 17th. The six items the morning run listed for 2:40 PM (zs90_polar_paws, zool_ep17, zool_ep18, three Shorts) had no upload commit when this run pushed.
  * This machine: a part render (--from/--to) fails (assertSwiftShader), and a watched background command ends after 30 min, so the whole film was rendered inside tmux (docs/IMPROVE.md). Not built: a Short from za_ep02 (no 9:16 cameras), the closing 'next adventure' picture.
  * Afternoon uploads (all custom thumbnails, confirmation dialog read): zs90_polar_paws btWYy6HeuS4 Nov 18 7:30 AM; 27dOgZh10N4 set Private (Details page
    read "Visibility Private", "Changes saved") and the cut zoo3d_ep17 uploaded on its slot as 6eAr9x5Krfc Nov 19 3:30 PM; zool_ep17 jkZ4ChFok3s Nov 19 5:30 PM;
    zool_ep18 wyrIjHDaGRc Nov 20 1:30 PM; zoo3d_ep20 FUveI9NKAC4 Nov 20 3:30 PM; zs90_tiger_claws xyTtEONlhKg Nov 20 7:30 PM; zs90_lion_tuft J32cKF1dCnY Nov 21 11:30 AM;
    zs90_elephant_ears s1F3xrNm2iY Nov 21 7:30 PM. Another session scheduled za_ep02 GxNV3lIIkyA (Nov 19 5:30 AM) at 2:46 PM. Count of the last 24 h at 5:05 PM: 20.
  * Commit times: this session's commits are in UTC, the cartoon session's in ET; git log --since compares absolute times, so the count is right, only the printed hours differ.
  * PC at 5:05 PM: zool_ep19 and zool_ep20 DONE (raws in out\), zool_ep21 rendering, zool_ep22 queued. None of them finished or checked here yet: next run.
  * Open slots after this run: Nov 20 5:30 AM / 9:30 AM / 5:30 PM lessons (zool_ep19/20 for them), Nov 21 lessons and song, Nov 22+.

- Run note Nov 17, 8:25 PM - 11:30 PM (this session; the owner's report on Milo's robotic singing and his 10:42 PM message):
  * Uploaded tonight (4): zc_ep01 bNiddYe1v70 (Nov 18 9:30 AM), zc_ep01_short1 LUviDteBBX8 (Nov 18 7:30 PM), za_ep02 hAV7FdAsjKY (Nov 19 5:30 AM), za_ep01 m_avJSjZmMY (Nov 18 5:30 AM). All four read "Scheduled" with their dates on Studio's content list after the uploads (before 11:10 PM). Old uploads Private: Ge-YyiXyX6U, 52oYu9SobqY, GxNV3lIIkyA, UAVL9LThIQE.
  * Checked on za_ep01 (309.4 s) and za_ep02 (307.9 s): 4K AV1, plan check, pace check (0 stretches over 8 s), watermark check and corner sheet looked at, frames of the finished files looked at (every answer reveal, the spoken rhyme, the tune shots), listen.py on the music stem (0 clicks, no clash inside a tune) and on the file (no silences, -15.3 / -15.4 LUFS) with its pictures looked at, review PASS. Not checked: how it sounds to a person. The picture frames were looked at on the first re-render; the final files carry the same picture with the corrected sound (frame counts 7425 and 7389, unchanged).
  * Sound-only fix of a rendered cartoon: `toon.py <id> --plan` (timeline must not move: compare the timing file's shots), `toon.py <id> --wav`, then put the wav on the picture with the ffmpeg line of toon.py (`-c:v copy`, loudnorm -14). 2 minutes instead of 55.
  * New tools and rules: `studio/upload_guard.py` (check, --replace, --audit, --next), `zlive()` and the Schedule-button read in `studio/studio-upload2.js` (the content list is not readable behind the upload dialog: run zlive BEFORE opening it), CLAUDE.md (four lines changed or added), docs/DAILY_RUN.md (cartoon uploads, guard, 3D lessons only for slots without a cartoon), docs/CARTOON_RUN.md ("The two daily builds").
  * Scheduled tasks: "Animated Zoo cartoon lesson + 3 Shorts (daily build)" 1:17 PM ET (trig_01NVv8nA6bjQD2ixbhUAPScd), "Animated Zoo cartoon adventure (daily build)" 7:23 PM ET (trig_01Cck6a6FVXKZ1uviXgPK6wg); the daily run's prompt now uploads cartoon entries and runs the guard.
  * Tonight's five one-off builds, as read in the commit log at 11:10 PM: zc_ep03 finished (lesson + 3 Shorts "to_upload"), zc_ep06 Shorts "to_upload" and its lesson rendering again, za_ep03 changed to instrument tunes (not finished), zc_ep04 no commit seen yet, zc_ep05 is the duplicate topic (held by the guard). None of them was looked at by this session.
  * Also uploaded: za_ep03 CQudy3aNW84 (Nov 20 5:30 AM), 11:20 PM, after its tunes got the corrected notes and bells (new sound on the same picture). Studio's dialog said "public on November 20, 2026 at 5:30 AM"; the PC did not answer for a few minutes at 11:21 PM (three tries), then came back: za_ep03's row reads "Scheduled Nov 20, 2026". Then zc_ep03 UiNte2k1GQw (Nov 20 9:30 AM), 11:24 PM; dialog "public on November 20, 2026 at 9:30 AM", its row read "Pending" (processing) right after: the morning run reads it again. Waiting as "to_upload": zc_ep03's three Shorts (Nov 22/23/24 7:30 AM) and zc_ep06's three Shorts (Nov 25).
  * Uploads in the last 24 hours by the commit log at 11:25 PM: 20 (the next ones fall out of the window from 8:07 AM). The morning run counts again before uploading.
  * 11:37 PM, owner: remove every video that was set Private. All 12 old copies deleted after his yes to the list (ids in docs/IMPROVE.md and as "deleted_video_ids" in the plans). The channel has no Private video now. How: content list, filter Visibility: Private, select all, More actions, Delete forever, tick the box, Delete forever; "Deleting videos" stays on screen for about a minute.

- Run note Nov 18, daily run (6:42 AM ET -, session 014CFVfUgSw4t5jzfxC5ELd6):
  * Guard: `upload_guard.py --audit` found one SAME TOPIC pair: zc_ep05 "What Is Inside a Camel's Hump?" (to_upload) vs the live zc_ep01 camel-hump lesson. zc_ep05 and its three Shorts set to hold_review (never upload both); audit then 0 pairs. Its slots (Nov 21 9:30 AM; Shorts Nov 22/23/24 7:30 PM) are free.
  * Views (Studio Advanced analytics lifetime, 6:55 AM): 36,394 views (+1,733), 419,809 impressions, 2.0% CTR. Lion question Short +231, T. Rex Tiny Arms +201, Ants +182, Octopus +176. First cartoon adventure public 5:30 AM (1 view at 6:55). docs/ANALYTICS.md, Command Center analytics/animated-zoo-2026-11-18.
  * Cartoon uploads (review.py PASS, contact sheets looked at, frames scanned for the iris wipe and the empty seeds board, thumbnails looked at, upload_guard OK, zlive [] on Videos and Shorts tabs; each recorded and pushed right after Studio's dialog): zc_ep06 Wk-VzEcNJb0 Nov 21 5:30 PM; zc_ep03_short1 SUeis3qZyy4 Nov 22 7:30 AM; zc_ep03_short2 KDBVRW-Riyk Nov 23 7:30 AM; zc_ep03_short3 yRELDoeotyo Nov 24 7:30 AM. All custom thumbnails, made for kids.
  * Upload count, read again from the plan diffs: the Nov 17 morning uploads were committed 8:07 AM (zool_ep15), 8:15 AM (zool_ep16, pig, koala) and 8:19 AM ET (zoo3d_ep17), so in the rolling 24 hours my uploads at about 8:12 and 8:14 AM made 21 and 22 (20 again from 8:15 AM). Studio showed no limit message. upload_guard.py now counts the video ids written into the plans since the last commit older than 24 hours (it needs history: this workspace was a shallow clone and the count could not see back; `git fetch --deepen=60` first) and takes the larger of that and the old message count: 19 at 8:36 AM, which is right.
  * PC: zool_ep19-22 raws were DONE (Nov 17 evening). Finished here: zool_ep19 (Nov 21 1:30 PM) and zool_ep20 (Nov 22 1:30 PM), each 4K AV1, review PASS, quiz reveals and corner sheet looked at. Both needed watermark_hide for the hello and recap close-ups (animal face under the mark at 3.8-7.6 s and about 318-326 s); for ep20 the windows were taken from a corner sheet of the UNMARKED raw before the finish (one encode). zool_ep21 (Nov 23 1:30 PM, hide 309.3-313.6 s) and zool_ep22 (Nov 24 1:30 PM, hide 309.8-316.3 s) finished the same way, review PASS, quiz reveals, thumbnails and corner sheets looked at. All four 'to_upload'; they wait for upload room. Known and left: quiz answer close-ups turn the neighbour animal away / cut it at the edge (open defect). Not cut: their lesson Shorts (Shorts slots are filled to Nov 25 by cartoon Shorts, except Nov 22-24 7:30 PM).
  * Song: zoo3d_ep21 Swing-a-Ding! 4K job zoo3d_ep21y sent to the PC 7:27 AM (rendering at 7:38 AM): timing from the ACE-Step words with "swing a ding" merged into one token (7 bad lines -> 1, a transcription error), silent tail 128.5-160 s cut (duration 131 s, fade from 128.5), routes.py plan with every 'side' changed to 'dolly', text props at z 2.75 (were cut by the frame top at 3.15 in close shots), multiword props double-spaced (UPSIDE DOWN read as one word), variety OK and recorded; two rounds of test stills looked at (640x360 Cycles). Slot: Nov 21 3:30 PM when finished.
  * zc_ep04 (Why Do Monkeys Have Long Tails?, Nov 20 5:30 PM) is still in_production with no run note and no file: the 1:17 PM build should finish it first (unfinished_first). Tomorrow's run: if it is still not finished, its slot gets zool_ep22 (rendered, not finished).
  * Afternoon (2:57-3:10 PM ET, after the Nov 17 afternoon uploads left the window; upload_guard 15 -> 20, zlive [] each): zc_ep06_short2 PEVtO0LC9Xc Nov 25 11:30 AM; zc_ep06_short3 E2YEoz8ngaA Nov 25 7:30 PM; zool_ep19 3D6N_xhfn1w Nov 21 1:30 PM; zool_ep20 6ymc_29VVdQ Nov 22 1:30 PM; zool_ep21 QUYq7rvwy2A Nov 23 1:30 PM. Custom thumbnails (Studio showed each image before Next), made for kids, dialogs read.
  * In this pane Studio's Create menu sometimes closes on the click on "Upload videos": opening the menu with a real click and then clicking the item by script (`tp-yt-paper-item` with "Upload videos") worked every time. After the first upload the page keeps the helper functions (Studio is one page), so arm -> menu -> Select files repeats without pasting them again.
  * Song zoo3d_ep21 (Swing-a-Ding!, re-render job zoo3d_ep21z with text props at z 3.0) finished for Nov 21 3:30 PM: review PASS, contact sheet and thumbnail looked at, listen.py on the file (key heard A major = the song engine's key, no clicks, -13.9 LUFS, 26 clipped samples). Open: REACH! half behind Milo's crest in the low bridge shot, BYE-BYE! cut at the top of the last close shot (engine should hide song words in close and low shots).
  * listen.py on zool_ep19-22 (run after the uploads of 19-21, before 22): no clicks, no silences, -15.4/-15.5 LUFS, key C; pictures looked at. Measured, not heard.
  * Left for 5:06 PM (window): zool_ep22 (Nov 24 1:30 PM) and zoo3d_ep21 (Nov 21 3:30 PM). zc_ep04 is being built by the 1:17 PM lesson task (stills done at 2:50 PM by its commits).
  * Evening (5:13-5:20 PM ET, after the Nov 17 evening uploads left the window): the 1:17 PM build had finished zc_ep04 (lesson + 3 Shorts, to_upload). Review PASS for all four, contact sheets and thumbnails looked at here, upload_guard OK, zlive [] (Shorts tab checked with a live control Short). Scheduled: zc_ep04 xu8F0XyIayY Nov 20 5:30 PM; song zoo3d_ep21 us_-LLwbflM Nov 21 3:30 PM; zc_ep04_short1 I7EAa_nB_fg Nov 22 11:30 AM; zc_ep04_short2 -fCLctL1HfI Nov 23 11:30 AM. Count 20 of 20 at 5:20 PM.
  * Studio in fewer clicks (worked five times tonight): the Create button, its "Upload videos" item, "Select files" (#select-files-button) and the thumbnail's "Upload file" BUTTON can all be clicked by script with the file interception in place; the date and time still need typed keys, and Schedule (#done-button) still needs a real click (a scripted click does nothing). The pane flips between 800x600 and 800x892: set the viewport again and take a screenshot before every real click.
  * Waiting for the 24-hour window, for the Nov 19 6:31 AM run: zc_ep04_short3 (Nov 24 11:30 AM) and zool_ep22 (Nov 24 1:30 PM), both checked and to_upload.
  * Uploads today: 14 (5 morning, 5 afternoon, 4 evening). Nothing was set Private or replaced; no old copies to report.

- Cartoon builds folded in on Nov 19 (daily run): za_ep04 "Mango and the Wobbly Vine Bridge" (321.6 s), za_ep05 "Who Took Mango's Breakfast?" (358.4 s, new Dot the baby tapir),
  za_ep06 "The Rainy Day Umbrella" (313.0 s, new Puff the little white bat, silent), zc_ep07 "Who Looks After a Baby Elephant?" (320.7 s + Shorts 91.1/90.9/89.6 s),
  zc_ep08 "Who Lives at the Top of the Jungle?" (318.8 s + Shorts 90.1/87.7/87.2 s; new anteater, tree frog, macaw, harpy eagle). Run notes in docs/cartoon/runs/; their defects are in
  docs/IMPROVE.md (2026-11-19). Engine changes in those builds: toon.py `count` clamps the last number to its shot; sheet.py accepts a single still. Not built in any of them: a Short
  from an adventure, a closing "next adventure" picture. New characters (Dot, Puff, the four rainforest animals) are a first look for the owner; nobody has listened to any voice or tune.

- Run note Nov 19, daily run (6:44 AM ET -, session_014CFVfXFKfcn1cjbe4ipD7a), first run under the 90-day plan:
  * 90-day plan read with the Claude Docs connector and saved as docs/GROWTH_90D.md, linked from docs/DAILY_RUN.md (it overrides the older rules there).
  * 3D cap: zool_ep22 (3D lesson, to_upload, not on YouTube) set hold_3d_cap. No 3D lesson job was queued on the PC (jobs folder read; the worker was IDLE).
  * Guard: `upload_guard.py --audit` 0 failures, 0 topic pairs at the start and after the uploads (117 live ids).
  * Views / YPP: Analytics lifetime 37.8K views, 172.5 h, 86 subs; last 7 days 19.4K views, 69.9 h, +42 subs; Earn tab (data as of Nov 14) 86 subs, 71 qualified h, 11K Shorts views.
    First line of docs/YPP_PROGRESS.md: 53.8 h/day needed to Jan 31; even all watch time (10 h/day) is below it. docs/ANALYTICS.md entry. NOT read: per-video impressions/CTR/retention.
  * Same-day topic rule: the builds had put a Mango adventure on the monkey song + monkey lesson day, an elephant lesson and elephant Shorts on elephant-Short days, and three zc_ep08 Shorts on one day.
    8 entries moved before upload (za_ep04 -> Nov 26 5:30 AM, za_ep05 -> Nov 27 5:30 AM, zc_ep07 -> Nov 25 9:30 AM, zc_ep07 Shorts -> Nov 26 11:30 AM / Nov 27 7:30 AM / Nov 28 7:30 AM,
    zc_ep08_short2 -> Nov 23 7:30 PM, zc_ep08_short3 -> Nov 24 7:30 PM). Cause fixed: `upload_guard.py --next` now skips days that carry the title's animal (Mango = monkey,
    Tumble = elephant, Sandy = camel) and gives each Short its own day. The next THEMES lesson (camel eyelashes) repeated the live zc_ep01 part 3: replaced by "What Do Camels Eat in the Desert?".
  * Uploaded (review.py PASS for all 12, contact sheets and thumbnails looked at, upload_guard OK TO UPLOAD, zlive [] on the content list, Studio dialog read, recorded and pushed one by one):
    zc_ep08 YWVWVgrELdI Nov 22 9:30 AM; za_ep06 BzCIUSW0f8I Nov 23 5:30 AM; zc_ep08_short2 vMSzqSRHf98 Nov 23 7:30 PM; zc_ep04_short3 VJLdIpc6DUM Nov 24 11:30 AM;
    zc_ep08_short3 gEASfQ_Onl0 Nov 24 7:30 PM; zc_ep07 DTHR8ud-J34 Nov 25 9:30 AM; za_ep04 kHGre2aHQfY Nov 26 5:30 AM; zc_ep08_short1 35lIdFvap8U Nov 26 7:30 AM;
    zc_ep07_short1 aXYL9kYmsL4 Nov 26 11:30 AM; za_ep05 MrmVrrNAm3o Nov 27 5:30 AM; zc_ep07_short2 7f5tgx5y8b0 Nov 27 7:30 AM. All custom thumbnails, made for kids.
    Waiting for the 24-hour window (20 of 20 at 8:40 AM ET): zc_ep07_short3 (Nov 28 7:30 AM, to_upload).
  * Studio, learned: in this pane the in-page tab switch (Videos -> Shorts chip) does NOT change the list: the Shorts-tab zlive of the first Shorts read the Videos list.
    Checked afterwards on /videos/short (navigated): every Short uploaded today is there exactly once. Read the Shorts list by navigating to /videos/short (then paste the helpers again).
    A row still "Pending" (processing) is not counted by the stock zlive(): count Pending as live. Opening the upload dialog works by script alone (menu item click + #select-files-button);
    the thumbnail "Upload file" button works by script; the date picker needs a real click (often two) and picking the day in the calendar is surer than typing the date.
  * Song: zoo3d_ep22 "Stretch Up Tall! Giraffe Song for Kids with Milo" (giraffe, zebra, rhino, horse; facts read today at National Geographic and Britannica Kids) written, sung by the
    PC's song engine, timing rebuilt (sung lyrics differ in the bridge and the coda; 0 bad lines), tail cut at 145.5 s, 4K job zoo3d_ep22y with the new `text_hide_shots` (song words
    hidden in close, low and dolly shots, placed right of the giraffe) after three rounds of test stills; rendering on the PC since 7:38 AM (3.9 s/frame). The song engine's default
    1080p job zoo3d_ep22 started by itself first and was stopped with out\zoo3d_ep22\STOP (it will fail its third try and stay undone; it is not a video to use).
  * Song slots Nov 22-25 3:30 PM were empty at the start; zoo3d_ep18 stays hold_review (Noelson's approval), zoo3d_ep08 hold_fact_check.
  * Compilations: not started. Public cartoon episodes on one theme (elephant/Tumble) reach 6 on Nov 25 (za_ep01, za_ep02, zc_ep02, za_ep03, zc_ep03, zc_ep07); the first compilation can be built from then.
  * Build tasks: all four enabled; their last runs SUCCEEDED (list_triggers).
  * Nothing was set Private or replaced; no old copies to report.
  * Afternoon (to 12:20 PM ET): song zoo3d_ep22 rendered (7:38-11:30 AM PC clock), first finish looked at: song words huge across the animals' heads in the two 'high' shots and the
    giraffe's face under a top-left mark. Fixed: slices zoo3d_ep22s1/s2 (frames 2730-2790, 2958-3018) re-rendered with "high" in text_hide_shots and spliced (3492 frames), mark top right
    with hide windows over the zebra close-ups, finished again: review.py PASS, contact sheet, thumbnail and crops of the mark corner looked at; listen.py on the file (D major, no clicks,
    -13.5 LUFS, a 1 s quiet break at 15.5-16.5 s inside the song; measured, not heard). Description uses the new fact-checked line (another session's no-AI rule, owner Nov 19 10:32 AM).
    New: `engine.py --cuts` prints the camera plan (shot names and frames) for slice re-renders.
  * Left "to_upload" for the Nov 20 6:31 AM run (24-hour window full until 3:00 PM ET today; the 3D cap allows the song only after 5:17 PM ET, when the Nov 18 3D uploads leave the window):
    za_ep07 Sandy and the Flying Scarf (Nov 21 5:30 AM, built by the 8:43 AM task, not gated by this run), zoo3d_ep22 (Nov 22 3:30 PM), zc_ep07_short3 (Nov 28 7:30 AM).

- Cartoon builds folded in on Nov 20 (daily run): za_ep07 "Sandy and the Flying Scarf" (319.9 s), za_ep08 "The Long Walk to the Oasis" (308.3 s), zc_ep09 "What Do Camels Eat in the Desert?"
  (315.4 s + Shorts 88.3 s each), zc_ep10 "One Hump or Two? Meet the Camels" (315.7 s + Shorts 90.2/88.2/89.0 s). Run notes in docs/cartoon/runs/; their defects are in docs/IMPROVE.md (2026-11-20).
  Nobody has listened to their voices or tunes (listen.py measures, it does not hear). Not built in any of them: a Short from an adventure, a closing "next adventure" picture.

- Run note Nov 20, daily run (6:47 AM ET -, session_014CFVfXDjuuz64TBr7e8VQV):
  * Guard: `upload_guard.py --audit` 0 failures, 0 topic pairs at the start (117 live ids) and after the uploads (129).
  * Views / YPP: Analytics 7 days (Nov 13-19) 18.6K views, 72.7 h, +41 subs, 91 subscribers; Earn tab (data as of Nov 15) 91 subs, 72 qualified h, 11K Shorts views.
    docs/YPP_PROGRESS.md: 54.6 h/day needed to Jan 31; qualified hours grew 1 h between the Nov 14 and Nov 15 readings. NOT read: per-video impressions, CTR, retention. Command Center not written this run.
  * Uploaded, all 12 "to_upload" entries (review.py PASS for each, contact sheets looked at: nothing below the quality bar; the blue discs in three Shorts' sheets are the iris wipe;
    upload_guard OK TO UPLOAD; zlive [] with 30 rows read, long videos on /videos/upload, Shorts on /videos/short; Studio's dialog read; recorded, committed and pushed one by one):
    za_ep07 KAfMlniFKhA Nov 21 5:30 AM; zc_ep09 ABrZY1ekpVM Nov 22 5:30 PM; zc_ep10 T-hSQaRrjJE Nov 23 9:30 AM; za_ep08 fmx-h1JkpUw Nov 24 5:30 AM;
    song zoo3d_ep22 Dfe5da7DJS0 Nov 22 3:30 PM (the day's one 3D upload; no 3D upload in the 24 h before it by the commit log);
    Shorts zc_ep09_short1 ai-WKw6--sI Nov 26 7:30 PM, zc_ep09_short2 PH3W4FAnxJU Nov 27 11:30 AM, zc_ep07_short3 WbRXJjPyrdg Nov 28 7:30 AM, zc_ep09_short3 5MGJ3wn7A5s Nov 28 11:30 AM,
    zc_ep10_short1 SaEGZ8C9RkA Nov 29 7:30 AM, zc_ep10_short2 DVpKv4ECFGA Nov 30 7:30 AM, zc_ep10_short3 -vsqJwlQm0M Dec 1 7:30 AM. All custom thumbnails (a data: image in the uploader before Next), made for kids.
    Count by the commit log: 11 of 20 at the start; the Nov 19 morning uploads left the window during the run.
  * Studio, learned: the whole dialog up to the Schedule panel runs by script in one call (zlive, armFile, Create -> "Upload videos" -> #select-files-button, zfill, the thumbnail's
    "Upload file" button by script, zsched). The date picker needs a real click and opened on the first click 10 times of 12; check it with a SCREENSHOT before typing (a DOM check
    said "closed" while it was open, and "open" once when it was not): when it was closed, the typed date went nowhere and the date stayed Nov 21; zread() before Schedule caught it.
    The description of that upload (zc_ep09_short2) was read back on its Details page afterwards: 724 characters, unchanged.
  * review.py `--note` writes the note into docs/IMPROVE.md: the gate note must be a real "do better next time" line (my 12 placeholder notes were removed again).
  * upload_guard.py: `--next` now counts a THEMES title's friend animal (The Long Walk to the Oasis = camel), the cause of za_ep08 landing on the camel-lesson day; `crab` added.
  * 3D cap: no 3D lesson is to_upload or in_production (zool_ep22 stays hold_3d_cap); the 3D lessons already scheduled stay (e.g. zool_ep20 Nov 22 1:30 PM).
  * Compilations: not started; no theme has 6 public cartoon episodes yet (elephant/Tumble reaches 6 on Nov 25).
  * Build tasks: all four Zoo builds enabled, last runs SUCCEEDED (list_triggers). The Gizmo task's run note (Nov 20) says it could not reach the PC render folder twice (docs/IMPROVE.md): that is the Gizmo task's, not changed here.
  * Nothing was set Private or replaced; no old copies to report. CLAUDE.md: no line changed.
  * Empty long slots after this run (plan read at 7:15 AM): Nov 21 9:30 AM; Nov 22 5:30 AM; Nov 23 5:30 PM (3:30 PM: zoo3d_ep23 rendering); Nov 24 9:30 AM, 1:30 PM, 5:30 PM and the song; Nov 25-27 three long slots and the song each. The daily builds fill them; an empty slot stays empty.
  * Song (step B, the day's one 3D video): zoo3d_ep23 "Stripes and Splashes! Tiger Song for Kids with Milo" (tiger, hippo, bear, koala; facts read today at National Geographic Kids
    and Smithsonian's National Zoo, quotes in make_specs_v3.py) written, sung by the PC's song engine (07:26-07:32 AM), timing built here (215/215 words, check_timing 0 bad lines),
    tail cut at 152 s with a 1.9 s fade, 4K job zoo3d_ep23y (routes.py, 13 places, side -> dolly; variety OK and recorded), three rounds of 640x360 test stills looked at
    (studio/zoo3d/finished/ep23_stills*.jpg; fixes in docs/IMPROVE.md). PC copies read back (job and timing same md5; flac decodes to identical audio). RENDERING on the PC since
    7:50 AM PC clock (3,649 frames). FOR THE NOV 21 RUN: finish it (finish.py with jobs/zoo3d_ep23y.json), corner sheet, frames, listen.py, review.py, thumbnail; slot Nov 23 3:30 PM.
    Nov 22 has zoo3d_ep22 (giraffe) at 3:30 PM; song slots Nov 24 onward are empty.
  * PC worker: zoo3d_ep22's 1080p default job had looped since Nov 19 (561 failed renders); cancelled with out\zoo3d_ep22\DONE (docs/IMPROVE.md).
  * check_timing.py imports timing_lib from its own folder (it pointed at /root/zoo/...).

- Nov 20, 11:13 PM to Nov 21, 12:00 AM (owner in the chat: "Let's keep just 2d cartons on the channel suspend all 3d uploads of songs and fill the spaces with the same carton model we have"): THE ANIMATED ZOO IS 2D ONLY.
  * Rules: CLAUDE.md "2D only", "Daily grid", "Cartoon production never stops"; docs/DAILY_RUN.md "2D ONLY" at the top of the standing rules; docs/GROWTH_90D.md; docs/CARTOON_RUN.md "The daily builds".
  * Guard: `upload_guard.py` refuses every 3D format for the Zoo (with --replace too), its audit fails a 3D entry that is "to_upload" or "in_production", and `--next adventure` hands out 5:30 AM, 1:30 PM and 3:30 PM (3:30 PM was the song's).
  * Scheduled tasks: the 6:31 AM daily run's prompt was rewritten (no 3D at all, five builds, the new grid; its name is now "Animated Zoo daily run (views, 2D uploads, YPP tracking, reviews)"); a third adventure build was created, "Animated Zoo cartoon adventure (daily build, afternoon)", every day 3:07 PM ET (trig_01BWFXZ2v2Ac4mT7YzGLgUmC). The four older build prompts still say "four builds"; they read CLAUDE.md, which says five.
  * Studio, read back on the Private filter after the change (Videos: exactly 5 rows, Shorts: exactly 2 rows): set from Scheduled to Private, NOT deleted, titles unchanged: zoo3d_ep21 us_-LLwbflM "Swing-a-Ding! Monkey Song" (was Nov 21 3:30 PM), zoo3d_ep22 Dfe5da7DJS0 "Stretch Up Tall! Giraffe Song" (Nov 22 3:30 PM), zool_ep19 3D6N_xhfn1w "Horns, Tongues and Teeth!" (Nov 21 1:30 PM), zool_ep20 6ymc_29VVdQ "Ready for Winter!" (Nov 22 1:30 PM), zool_ep21 QUYq7rvwy2A "Farm Animal Facts" (Nov 23 1:30 PM), zs90_lion_tuft J32cKF1dCnY (Nov 21 11:30 AM), zs90_elephant_ears s1F3xrNm2iY (Nov 21 7:30 PM). Plan status "hold_2d_only". THESE SEVEN ARE NOT "OLD (replaced)" COPIES: they have no replacement, they are not renamed and they are not on any list to delete.
  * NOT done and not to be done by a run: finishing zoo3d_ep23y (rendered on the PC Nov 20), building zoo3d_ep24 / ep25, any 3D lesson. Nothing on the PC was touched or deleted. Public 3D videos (songs, lessons, Shorts) were left exactly as they are.
  * Slots now empty because of the hold, and not filled tonight (no cartoon was ready for them; `--next` starts two days ahead): Nov 21 1:30 PM and 3:30 PM, Nov 22 3:30 PM, Nov 23 3:30 PM unless a build takes them; `--next adventure` now gives Nov 22 1:30 PM first.
  * Gizmo Explains: not changed (another channel, 3D explainers by its own rule).
  * The bulk edit (Content list: tick rows, Edit, Visibility, "Private" is the default, Update videos, tick "I understand", Update videos) worked by script on the Videos tab in seconds ("5 of 5 videos successfully updated"). On the Shorts tab the confirm dialog stayed on screen and the bar read "Update will begin in a few moments" for over a minute while the Browser pane was hidden; the update did go through (read after a reload on the Private filter). Do not click the dialog a second time: reload and read the Private filter.

- Cartoon builds folded in on Nov 21 (daily run): za_ep09 "Sandy's First Night Away" (338.5 s with the main intro at both ends), za_ep10 "Can Poppy Slide Down the Snowy Hill?" (336.6 s), zc_ep11 "Whose Feet Are These? Guess With Milo" (364.0 s) and zc_ep12 "Whose Ears Are These? Guess With Milo" (364.0 s), each with three Shorts for the lessons; their defects are in docs/IMPROVE.md (2026-11-21 block). The missing intro-score packages (pedalboard, tinysoundfont) are now in studio/zoo3d/setup.sh and in CARTOON_RUN's setup check.
- Run note Nov 21, daily run (6:47 AM ET -, session_014CFVfXwLDsqwfrXYp15ydn):
  * Guard: `upload_guard.py --audit` 0 failures, 0 topic pairs at the start (122 live ids) and after the uploads (132).
  * Views / YPP: Analytics 7 days (Nov 14-20) 18.2K views, 73.2 h, +34 subs; 28 days 44.3K views, 202.7 h, +95 subs; 95 subscribers. Earn tab (data as of Nov 16): 95 subs, 73 qualified h, 12K Shorts views. docs/YPP_PROGRESS.md: 55.3 h/day needed to Jan 31; qualified hours grow about 1 h/day (BELOW RATE). Top 28 days: Camel Humps Are Full of Fat 5.6K, An Octopus Has 3 Hearts 5.0K, Where Is My Mama? 3.9K; traffic 90% suggested videos. "Sandy and the Flying Scarf" (public 5:30 AM today) showed 0 views at 1 h 28 min (too early to judge). NOT read: per-video impressions, CTR, retention; Command Center not written; the main-intro retention test has no public video old enough yet.
  * Uploaded, all 10 "to_upload" entries (review.py PASS for each, contact sheets looked at: nothing below the quality bar; upload_guard OK TO UPLOAD; zlive [] with 30 rows read, long videos on /videos/upload, Shorts on /videos/short; Studio's dialog read; recorded, committed and pushed one by one; all custom thumbnails (data: image in the uploader before Next), made for kids):
    za_ep10 WOXc77Mqi9I Nov 22 5:30 AM; zc_ep11 DtDeV72SupE Nov 23 5:30 PM; zc_ep12 iIijZuowyxY Nov 24 9:30 AM; za_ep09 A5m8e3iU7Ng Nov 25 5:30 AM;
    Shorts zc_ep11_short1 cOJ1A-iTWgE Nov 27 7:30 PM, zc_ep11_short2 nCNT0b9on5Y Nov 28 7:30 PM, zc_ep11_short3 TcBuC7wxUvQ Nov 29 11:30 AM, zc_ep12_short1 kDAwvjVtFkw Nov 29 7:30 PM, zc_ep12_short2 6fPEEjJgLZw Nov 30 11:30 AM, zc_ep12_short3 Ig2NIeeqqXA Dec 1 11:30 AM.
    Count by the commit log at the start: 8 of 20 in the last 24 h (the Nov 20 morning uploads); 18 after this run's 10.
  * Playlists: added in Studio with the bulk "Add to playlist" (no dashed box ticked; every box was empty before ticking): the six Shorts -> Quick Animal Facts; zc_ep11 + zc_ep12 -> Every Episode, Animal Facts, Guess With Milo; za_ep09 + za_ep10 -> Every Episode, Adventures; za_ep09 -> Camels. Counts read back on Studio's Playlists page: Quick 84, Every 60, Animal Facts 11, Guess 6, Adventures 10, Camels 7 (each = the earlier count + this run's videos: no duplicates). `playlists.py --todo` empty. za_ep10's plan entry already carried "playlists" from its build although it was not in them; it was added today.
  * Studio, learned: the Browser pane's javascript tool runs under Studio's CSP: `eval` of the fetched studio-upload2.js is refused, so the helper text is pasted as the script itself. With the pane hidden innerWidth reads 0 (coordinates from the helpers come out null); the date trigger was at (145, 389) and Schedule at (721, 536) in the 800x600 screenshot frame every time, and the calendar opened on the first real click 9 times of 9 (screenshot before typing). The thumbnail's "Upload file" button clicked by script worked every time. The bulk "Add to playlist" dialog opens from the leaf span or the dropdown trigger but can take 5-8 s to build its list. Shorts' "Video scheduled" dialog sometimes appears only 10-15 s after Schedule.
  * Plan files are written with `json.dumps(d, indent=1, ensure_ascii=True) + "\n"` (any other dump rewrites all 6,700 lines).
  * Build tasks: all five Zoo builds enabled; last runs SUCCEEDED (the afternoon adventure build has not fired yet: first run today 3:07 PM).
  * Compilations: not started; no theme has 6 public cartoon episodes yet (elephants/Tumble reach 6 on Nov 25).
  * 3D: nothing built, finished or uploaded; zoo3d_ep23y stays unfinished on the PC; nothing touched there. Nothing set Private, replaced or deleted; no old copies to report. CLAUDE.md: no line changed.
  * Empty long slots after this run (plan read 7:50 AM): Nov 21 9:30 AM, 1:30 PM, 3:30 PM; Nov 22-23 1:30 PM and 3:30 PM; Nov 24-25 1:30 PM, 3:30 PM, 5:30 PM; Nov 26-27 all but 5:30 AM; Nov 28 all five. The daily builds fill them; an empty slot stays empty.
- Run note Nov 21, 11:27 AM - (owner in the chat: "chaneg gizmo as well and start the workflow for the day"; 12:01 PM: "create an intro for the gizmo explain as well"; session_014CFVfVuQKcnZwKkabBsmrF):
  * GIZMO EXPLAINS IS 2D ONLY. CLAUDE.md (the Gizmo rule), docs/GIZMO_RUN.md (2D ONLY block, "A cartoon explainer, step by step", the format gate), docs/gizmo/topics.json (the topic list as data), `upload_guard.py --channel gizmo` (refuses gizmo_explainer and gizmo_short_90; `--next explainer --channel gizmo`), the plan (gzx_ep01, gzx_ep02 and six Shorts "hold_2d_only": never rendered, never uploaded). The scheduled task is now "Gizmo Explains: daily cartoon explainer + 3 Shorts" (same time, 9:37 PM ET; prompt rewritten, re-signed for the PC) and was fired by hand at 12:01 PM: Shorts 2 and 3 of gc_ep01, then gc_ep02 "How Do Rockets Fly?".
  * THE FORMAT GATE WAS KEPT: he has not watched a Gizmo cartoon. cartoon/gc_ep01.mp4 and gc_ep01_short1.mp4 were sent to him at noon (review.py PASS with the NOT APPROVED note, contact sheet looked at; it opens with a greeting: built before the Nov 20 packaging rule). Nothing of Gizmo's is uploaded until his yes writes studio/cartoon/GIZMO_CARTOON_APPROVED.
  * THE ZOO, today: the 6:31 AM run had scheduled 10 uploads. This session: za_ep11 "How Can Milo Get Warm in the Snow?" uploaded about 11:45 AM on today's empty 3:30 PM slot (nZ9fFch4zcQ; review PASS, contact sheet and thumbnail looked at, guard OK, zlive [] with 30 rows, Studio: "will be set to public on November 21, 2026 at 3:30 PM"; custom thumbnail, made for kids; in Every Episode and Adventures: the details page reads "2 playlists"). Two Guess With Milo Shorts moved up to the empty 7:30 PM slots: cOJ1A-iTWgE Nov 27 -> Nov 21, nCNT0b9on5Y Nov 28 -> Nov 22 (details page > Visibility > date typed > Done > Save with a trusted Enter: "Changes saved"; read back on the Shorts list). Both come out before their lesson zc_ep11 (Nov 23 5:30 PM).
  * SLOTS FILL A DAY SOONER: `--next` hands out tomorrow's afternoon slots too (adventure 1:30 PM, 3:30 PM, lesson 5:30 PM), builds the theme that reaches the earliest slot, and rests a theme after two builds in a row. Read after the change: adventure -> "Tula and the Slow, Slow Race" Nov 22 1:30 PM (before: a third Poppy story, two days out); lesson -> "How Do Polar Bears Stay Warm?" Nov 24 5:30 PM (before: a third Guess With Milo). The day rule now sees Poppy and the snow titles.
  * Studio, learned: a reschedule of a scheduled video is the details page's Visibility box: its date field is at the same place as in the upload dialog's (313, 703 in the 800-wide frame) and needs a real click; the time field's value has a narrow no-break space (U+202F) before PM, so compare with a regex, not with "7:30 PM". After a Save the page's Save turns disabled and the toast reads "Changes saved". When the upload has finished before zsched(), the uploader's image is served from i9.ytimg.com (zsched said "no thumbnail set"; the helper accepts it now). `offsetParent` of ytcp-playlist-dialog stays set after it closes: read its box's width instead. A single ticked row's "Add to playlist" Save shows the toast "Added to <one playlist>", not "Playlists edited".
  * GIZMO'S MAIN INTRO: studio/cartoon/intro_gizmo.py + score_gzintro.py + episodes/gzintro.py (14.8 s, 4 shots, cuts on the half-beat 3/3). listen.py --episode gzintro (it measures, it does not hear): C major fit 0.97, no click, no silence, heard 95.1 bpm against 96; round 1 had one clash (the tune's B5 ringing into the C chord at 9.3 s): the note is a D6 now. Stills at 22 moments looked at; round 1 showed a small ring on the bulb before the idea (a fromTo shows its start state from the first frame): keyframes now. Sent to him; in no episode until his yes.
  * 12:18 PM, owner: "amazing emplement on every new video and update the worflows , also run one new video and upload on youtube for the animated zoo new version". GIZMO'S INTRO IS APPROVED (picture and music): in every new long Gizmo cartoon after the hook and as the last four shots. toon.py's plan check fails the other channel's intro in an episode; bookends.py has `use("gizmo")` / `--channel gizmo` (reference cartoon/gzintro.mp4); review.py fails a long Gizmo cartoon without it (read: gc_ep01 FAIL "the main intro is not at the beginning and end"; a Zoo file, za_ep11: BOOKENDS yes, plan check exit 0). The Gizmo task's prompt carries it. gc_ep01, and gc_ep02 if the noon build finished it without one, get the intro before any upload. His message does not say the Gizmo cartoon itself is approved: the format gate stays as it was.
  * One extra Zoo adventure was started by hand at 12:20 PM (the afternoon build task, session cse_014CFVfYtmTLVmGLEisYDUnX); this session uploads it the same day when its commit says "to_upload".
  * 2:33 PM, owner: "gizmo is aproved please upload". The marker studio/cartoon/GIZMO_CARTOON_APPROVED is written; gc_ep01_short1 is "to_upload" (Nov 22 8:10 AM); gc_ep01 got Gizmo's intro after the hook and as the last four shots (plan check passes with the intro enforced: 339.6 s, 76 cuts on the half-beat; stills of the intro shots and their neighbours looked at) and is being rendered again. CORRECTION: gc_ep01 does not open with a greeting, its first line is the hook question (the noon note was read off a contact sheet's first frame).
  * 2:42 PM: THE BUILT-IN BROWSER IS SIGNED OUT OF GOOGLE (accounts.google.com "Choose an account", the account marked "Signed out"): no upload is possible until Noelson signs in himself (passwords are his). Waiting: za_ep12 (Zoo, Nov 22 1:30 PM; review PASS, contact sheet and thumbnail looked at, guard OK) and gc_ep01_short1 (Gizmo). He was told at 2:43 PM.
  * toon.py: the bed no longer swells back for 0.3 s under the last chord when a score closes the film (docs/IMPROVE.md).
- Run note Nov 28, 6:31 AM (scheduled daily run, session_014CFVfYQsurz7teiHDVAzn4):
  * Setup: the session already had a full (non-sparse) clone from earlier (2.7 GB, 25 GB free); pulled to d234e01. `upload_guard.py --audit`: 147 live, 0 failures, 0 topic pairs. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Nov 23): 146 subs, 119 qualified hours, 20K Shorts views; 6.6 h/day over 7 days against 60.6 h/day needed (docs/YPP_PROGRESS.md). Analytics 7 d (Nov 21-27): 199.9 h, 89.8K views, +51 subs; the public 3D Lion song leads (29.8K views in 48 h).
  * HELD: za_ep17 "How Does Hazel Find Snacks at Night?" (Nov 29 1:30 PM): no like-and-subscribe goodbye (required for za_ep17+, toon.py's plan check fails it). Back to in_production; its run note says where it stops; the next adventure build finishes it first.
  * MOVED before upload: zc_ep16_short2 Dec 3 7:30 PM -> Dec 8 7:30 PM (Dec 3 already had zc_ep14_short2, a sea-turtle Short).
  * Uploaded, 11 (review.py PASS: zc_ep17 run here, the other ten by the 1:04 AM pre-run review in docs/REVIEW_LOG.md; contact sheets of all eleven looked at; upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each, long videos on /videos/upload, Shorts on /videos/short; file sizes fetched in the browser equal the local files; custom thumbnail seen in the uploader before scheduling; made for kids; Studio's confirmation read; recorded, committed and pushed one by one):
    zc_ep16 k4JJ9jHPKaE Nov 29 5:30 PM; zc_ep17 Y8sm8GAMf8o Nov 30 9:30 AM; Shorts zc_ep14_short1 GmXK2AmsXE0 Dec 2 7:30 AM, zc_ep14_short2 iILOquPZc0M Dec 3 7:30 AM, zc_ep14_short3 feQqWCeItOc Dec 4 7:30 AM, zc_ep16_short1 Pb-KejtRP4w Dec 2 7:30 PM, zc_ep16_short2 FEbwpVrjQsg Dec 8 7:30 PM, zc_ep16_short3 ksDI_2Qe5CQ Dec 4 7:30 PM, zc_ep17_short1 1m4v9Zd6N_8 Dec 5 7:30 AM, zc_ep17_short2 GhxLvRGXT6c Dec 6 7:30 AM, zc_ep17_short3 fpxKzHKJHaQ Dec 7 7:30 AM.
    Count: main was restarted lean on Nov 27, so the guard sees no older commits; by the commit log 3 Zoo uploads in the 24 h before this run (zc_ep15 Shorts, Nov 27 7:15 PM), 14 after it.
  * Playlists (bulk "Add to playlist", every box empty before ticking, no dash): the 9 Shorts -> Quick Animal Facts (toast "Added to Quick Animal Facts"); zc_ep16 + zc_ep17 -> Every Episode and Animal Facts with Milo (toasts read). `playlists.py --todo`: every live video has its playlists recorded. Playlist counts on the Playlists page were NOT read back this run.
  * Studio, learned: Create > Upload videos > Select files can all be clicked by script (the patched input.click takes the armed file); only the date and time need real typing. The Content page's Shorts/Videos tabs switch the list in-page and keep the pasted helpers.
  * Build tasks: all five enabled. Last runs: lesson 1:47 AM SUCCEEDED (zc_ep17), lesson 1:17 PM SUCCEEDED (Nov 27), adventure 7:23 PM SUCCEEDED (za_ep17), adventure 3:07 PM SUCCEEDED (Nov 27), adventure 8:43 AM FAILED on Nov 27 (RUN_ERRORED; one failure seen, not two in a row).
  * Run notes za_ep13-17 and zc_ep13-17 folded (defects in docs/IMPROVE.md). Compilations: not started this run (no compilation built). Not done this run: the Command Center write, docs/ANALYTICS.md per-video table.
  * Empty long slots ahead (plan read after the uploads): Nov 29 1:30 PM (za_ep17 in_production) and 3:30 PM; Nov 30 5:30 AM, 1:30 PM, 3:30 PM, 5:30 PM; Dec 1 onward: all long slots. Nothing in 3D fills them.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Nov 29, 6:31 AM (scheduled daily run, session_014CFVfW4bE3Pi4XhFy7zDwo):
  * Setup: the session already had a non-sparse clone; pulled to 0595061 (origin main had been force-updated since this copy's last pull). `upload_guard.py --audit`: 158 live, 0 failures, 0 topic pairs at the start; 168 live after the uploads. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Nov 24): 156 subs, 128 qualified hours, 22K Shorts views; 6.9 h/day over 8 days against 61.5 h/day needed (docs/YPP_PROGRESS.md). Analytics 7 d (Nov 22-28): 226.8 h, 105.6K views, +54 subs; 28 d: 443.2 h, 153.4K views; 87% suggested videos; top 28 d: Lion song 71.2K, Nest song 17.0K, Camel Humps 6.3K. NOT read: per-video impressions, CTR, retention; Command Center not written; docs/ANALYTICS.md not updated.
  * review.py run in this session on all 11 files: PASS each (za_ep17 before its upload; the other ten ran in the background while the first uploads went out, their builds' PASS and contact sheets looked at first). Contact sheets looked at; frames of zc_ep19 (190-200 s) and zc_ep19_short2 (80-86 s) pulled and looked at after the sheets.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each, long videos on /videos/upload, Shorts on /videos/short; the browser's fetched size equals the local file each time; custom thumbnail as a data: image in the uploader before Next; made for kids; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep17 CmEb-e0vitc Nov 29 1:30 PM; za_ep18 mV_PkJ0kwMk Nov 30 5:30 AM; za_ep19 HHo-4snf5Xs Nov 30 1:30 PM; zc_ep18 ktA83N5IqU0 Dec 5 9:30 AM; zc_ep19 4LJeteAbyQI Dec 1 9:30 AM;
    Shorts zc_ep18_short1 6zlzLY5pClc Dec 6 11:30 AM, zc_ep18_short2 r6AO8CCg2gU Dec 7 11:30 AM, zc_ep18_short3 ashYy2AHL-g Dec 8 7:30 AM, zc_ep19_short1 wIDy1mTr4KU Dec 9 7:30 AM, zc_ep19_short3 dNzelnrzDfo Dec 11 7:30 AM.
    Count by the commit log: 11 Zoo uploads in the 24 h before this run (Nov 28 6:43-6:56 AM), at most 12 inside any 24-hour window by the commit times (they did not overlap: yesterday's ran 6:43-6:56 AM, today's 6:42-6:57 AM by the commit clock); Studio never showed "Daily upload limit reached".
  * HELD: zc_ep19_short2 "Do Sea Turtles Have Teeth?" (Dec 10 7:30 AM) is "hold_fix": in the quick check "question 2b" the NO sign and the thinking dots sit on Tula's eye. The same shot in the lesson zc_ep19 (already scheduled, 4LJeteAbyQI, Dec 1 9:30 AM) has the YES sign's corner and the dots touching her head above the eye: plan entry "fix_needed"; a fix (re-frame, stills, re-render, `--replace 4LJeteAbyQI` before Dec 1 9:30 AM) was NOT done here: this session has no toon.py toolchain (no hyperframes, no kokoro). docs/IMPROVE.md has the rule.
  * Playlists (bulk "Add to playlist", every box empty before ticking, no dash): 5 Shorts -> Quick Animal Facts; za_ep17/18/19 -> Every Episode + Adventures; zc_ep18/19 -> Every Episode + Animal Facts (toasts read). `playlists.py --todo`: empty. Playlist counts on the Playlists page NOT read back.
  * Studio, learned: the pane's `type` action does not press Enter for a trailing newline: type the date, then a separate key Return (the date then sticks every time); a date in the past at the default 12:00 AM is refused, so today's date is picked by clicking the day. Schedule's place (720, 535) and the date trigger (145, 389) in the 800x600 frame were the same for long videos and Shorts. A one-call `zup(file)` (arm, Create > Upload videos > Select files, zfill, thumbnail, zsched) worked 10 of 10.
  * Build tasks: all five enabled, last runs SUCCEEDED (lesson 1:47 AM today: zc_ep19; adventure 7:23 PM, 3:07 PM, 8:43 AM and lesson 1:17 PM on Nov 28).
  * Run notes za_ep18, za_ep19, zc_ep18 folded (defects in docs/IMPROVE.md). Compilations: NOT started again (a theme has had 6 public cartoon episodes since Nov 25; this session cannot build the 2D opening and bridges without the toolchain).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Nov 30, 6:31 AM (scheduled daily run, session_014CFVfY3L8LzdWnUBoG2WAa):
  * Setup: the session had an old non-sparse shallow clone (git fetch --deepen tried to pull full blobs); replaced by the light clone of the task. A `git gc --auto` repack took one of the machine's 2 cores for 10 minutes: stopped, `gc.auto 0` set in this clone. `upload_guard.py --audit`: 168 live, 0 failures at the start; 179 after. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Nov 25): 168 subs, 136 qualified hours, 28K Shorts views; 7.0 h/day over 9 days against 62.3 h/day needed (docs/YPP_PROGRESS.md). Analytics 7 d (Nov 23-29): 241.1 h, 112.9K views, +61 subs; Shorts feed 80% of views, suggested 28% of watch time.
  * WEEKLY REVIEW (first one, docs/REVIEW_WEEKLY.md): 2D adventures 35.7 s watched per view, 2D lessons 33.4 s (six videos each): no slot moved. 2D long videos hold about 30 s of 5-6 min while CTR is 1.7-7.8%: the fix is in the first 30 s (IMPROVE 2026-11-30 views); no title or thumbnail changed in Studio. Retention graphs and the main-intro test NOT read.
  * review.py run here on all 10 to_upload files: PASS each; contact sheets and thumbnails looked at.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each, long videos on /videos/upload, Shorts on /videos/short; the browser's fetched size equals the local file each time; custom thumbnail as a data: image in the uploader before Next; made for kids; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep21 d_KNNl4jzIQ Nov 30 3:30 PM; za_ep20 41k5CV9-JcQ Dec 1 5:30 AM; zc_ep20 4HrfWqDfHjY Dec 1 5:30 PM; zc_ep21 jYP6yFsdnz4 Dec 2 9:30 AM;
    Shorts zc_ep20_short1 UKcdtHVDA3E Dec 3 7:30 PM, zc_ep20_short2 ATAwWMYQreI Dec 5 11:30 AM, zc_ep21_short1 wpzQrq9zIGU Dec 5 7:30 PM, zc_ep20_short3 af_Xr3BeemM Dec 6 7:30 PM, zc_ep21_short2 y-Fk66oNXko Dec 7 7:30 PM, zc_ep21_short3 nhIYrNTcQhg Dec 8 11:30 AM.
  * FIXED AND REPLACED: zc_ep19 "What Do Sea Turtles Eat?" (Dec 1 9:30 AM, fix_needed since Nov 29): 'question 2b' reframed (cam (960,520,1750), cam2 (960,510,1700)), stills looked at, the whole lesson rendered again in 4K inside tmux (38 min on 2 cores; a part render still fails with assertSwiftShader), then ONLY 190-200 s re-encoded to AV1 with the same settings and spliced between the old AV1's keyframes at 190 and 200 s by stream copy (4560 + 240 + 3875 = 8675 frames, the old audio kept, full decode clean, seams looked at): about 2 minutes instead of a full AV1 encode. pace (0 over 8 s), watermark MARK yes, bookends yes, 4K, review.py PASS, contact sheet looked at. Uploaded with --replace 4LJeteAbyQI on the same slot: MUNgKO94LOU (Dec 1 9:30 AM); the old 4LJeteAbyQI set Private and renamed "OLD (replaced): What Do Sea Turtles Eat?" in one save ("Changes saved"; the content list shows the new row Pending and the old row Private). It stays Private (deleting is the owner's decision).
  * FIXED: zc_ep19_short2 "Do Sea Turtles Have Teeth?" (hold_fix): pcam (960,420,1900) / pcam2 (960,430,1800), 9:16 stills and frames of the re-render looked at, pace/watermark/4K, review.py PASS; uploaded pSLfG56dh5M Dec 10 7:30 AM.
  * Count: 12 Zoo uploads this run (10 + the replacement + the fixed Short); Nov 29's 10 were 24 h old before these began. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist"; a selection that showed a dash was closed unsaved and done one video at a time): 7 Shorts -> Quick Animal Facts; za_ep20/21 -> Every Episode + Adventures (+ za_ep21 Elephants); zc_ep19 new/20/21 -> Every Episode + Animal Facts (+ zc_ep21 Baby Animals); toasts read; `playlists.py --todo` empty. Studio's playlist page reads Every Episode 80, Quick Animal Facts 110, Adventures 21, Animal Facts 20 (before the zc_ep19 replacement and its Short); no duplicate check beyond the counts.
  * Studio, learned: after typing the time + Return, the first click on the date trigger may not open the calendar, and a blind triple-click at the picker's text then hits the "Details" step tab: open the calendar, LOOK, then type the date, then the time (IMPROVE). The upload dialog's title and description are not in the DOM on the Visibility step.
  * Build tasks: all five enabled. Last runs: lesson 1:47 AM SUCCEEDED (zc_ep21), adventure 7:23 PM SUCCEEDED (za_ep21), lesson 1:17 PM SUCCEEDED (zc_ep20), adventure 8:43 AM SUCCEEDED (za_ep20), adventure 3:07 PM FAILED Nov 29 (usage limit reached; one failure, Nov 28 succeeded).
  * Run notes zc_ep19, zc_ep20, zc_ep21, za_ep20, za_ep21 folded (IMPROVE.md). Compilations: NOT built this run (the time went to the zc_ep19 fix). Not done: Command Center write, docs/ANALYTICS.md table, retention graphs.
  * Empty long slots: not re-read after the uploads; after this run every to_upload entry is scheduled and nothing is in_production.
  * 3D: nothing built, finished or uploaded. One video set Private (the replaced zc_ep19); nothing deleted. CLAUDE.md: no line changed.
- Run note Dec 1, 6:31 AM (scheduled daily run, session_014CFVfXSFjYv6ApyDYSz7Zo):
  * Setup: the session had a non-sparse clone from an earlier run (5.2 GB .git, 20 GB free); fetched and fast-forwarded to 9f5959d. `upload_guard.py --audit`: 179 live, 0 failures, 0 topic pairs at the start; 189 live after. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Nov 26): 177 subs, 143 qualified hours, 34K Shorts views; 7.0 h/day over 10 days against 63.2 h/day needed (docs/YPP_PROGRESS.md). Analytics 7 d (Nov 24-30): 254.1 h, 118.2K views, +63 subs; 28 d: 506.5 h, 177.3K views, +175 subs.
  * MONTHLY REVIEW (first one, docs/REVIEW_MONTHLY.md): 2D adventures 37.0 s per view, 2D lessons 36.0 s (28-day top 50); no dub tracks; compilations 0%; near-duplicate titles only within the Guess With Milo pattern; Day-30 milestone off track. Sent to Noelson.
  * review.py run here on all 10 files: PASS each; the four long videos' contact sheets, the six Shorts' sheets and all ten thumbnails looked at.
  * Hashtags (owner, Dec 1 12:16 AM): all ten entries already carried the hashtag line written by `hashtags.py`; it was read in the upload dialog's description before scheduling.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; the browser's fetched size equals the local file each time; custom thumbnail as a data: image in the uploader before Next; made for kids; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep22 UVM1OxNGGyc Dec 1 1:30 PM; zc_ep22 X35EHriG8Jw Dec 2 5:30 PM; za_ep23 egtiB4Cz3mg Dec 2 5:30 AM; zc_ep23 5ttSUEaPrgM Dec 3 9:30 AM;
    Shorts zc_ep22_short1 MGdh7A0sGDw Dec 9 11:30 AM, zc_ep23_short1 _XedkyMf_3c Dec 9 7:30 PM, zc_ep22_short2 SpEvfXBWTXc Dec 10 11:30 AM, zc_ep23_short2 tGpnYKOJYyE Dec 10 7:30 PM, zc_ep22_short3 S1WgV5FSFzE Dec 11 11:30 AM, zc_ep23_short3 Ab5c89lBnoI Dec 11 7:30 PM.
    Count: the guard counted 1 upload in the 24 h before (the Gizmo commits are another channel's); 10 Zoo uploads this run. Studio never showed "Daily upload limit reached".
  * Playlists (no box showed a dash): 6 Shorts -> Quick Animal Facts (bulk); za_ep22 + za_ep23 -> Every Episode + Adventures (bulk); zc_ep22 + zc_ep23 -> Every Episode + Animal Facts (bulk); za_ep22 -> Monkeys and Rainforest (single). za_ep23 -> Camels and Desert: the content list's single-video save stuck on "Please wait. One or more playlists are being edited" and did not add it; done on the video's details page (picker, Done, focused Save + Enter, "Changes saved", "3 playlists"). za_ep22's details page reads "3 playlists". `playlists.py --todo`: empty.
  * Studio, learned: after several saves in a row the content list's "Add to playlist" greys out and a single-video save is dropped silently; read the result on the details page and add there. The playlist dialog's rows move (the most recently used first): read the rows by DOM (aria-checked) before Save instead of trusting screen positions.
  * Build tasks: the 3:07 PM adventure build FAILED on Nov 29 and Nov 30 (usage limit reached both times): two in a row, Noelson told. The other four: last runs SUCCEEDED (lesson 1:47 AM today, adventure 7:23 PM, lesson 1:17 PM and adventure 8:43 AM on Nov 30).
  * Run notes za_ep22, za_ep23, zc_ep22, zc_ep23 folded (docs/IMPROVE.md). Compilations: NOT built this run. Not done: Command Center write, docs/ANALYTICS.md table, retention graphs, the Analytics export beyond the top 50.
  * Empty long slots after this run: every to_upload entry is scheduled and nothing is in_production; Dec 1 3:30 PM, Dec 2 1:30 PM and 3:30 PM, Dec 3 5:30 AM, 1:30 PM, 3:30 PM, 5:30 PM; Dec 4 all five; Dec 5 all but 9:30 AM; later days all five have no video yet (plan read after the uploads).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 2, 6:31 AM (scheduled daily run, session_014CFVfUvgBpRQYWZhEhLZHy):
  * Setup: the session had a non-sparse clone from an earlier run (6.1 GB .git, 18 GB free); origin main had been rewritten again (50 commits): local main reset to origin/main (nothing local was unpushed). `upload_guard.py --audit`: 189 live, 0 failures, 0 topic pairs at the start; 199 live after. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Nov 27): 183 subs, 152 qualified hours, 40K Shorts views; 7.2 h/day since Nov 16 (8.3 over the last 4 days) against 64.1 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d: 544.5 h, 188.9K views, +183 subs. Not read: per-video impressions, CTR, retention; the 7-day card; Command Center not written; docs/ANALYTICS.md not updated.
  * review.py run here on all 10 files: PASS each; the four long videos' contact sheets and thumbnails and the six Shorts' sheets and thumbnails looked at.
  * Day rule, judged by hand: za_ep24 (Tula the sea turtle, Dec 3 5:30 AM) shares Dec 3 with zc_ep14_short2 "Whose Eggs Are in the Sand?" (sea-turtle eggs); the guard does not map "Tula" or "eggs in the sand" to turtle. Kept on its slot: the story's facts are about the coral reef (polyps, clownfish in an anemone, a reef as a home), not about turtles, and turtle Shorts are scheduled on almost every day Dec 2-11, so no slot without one exists before Dec 12.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; the browser's fetched size equals the local file each time; custom thumbnail as a data: image in the uploader before Next; made for kids; the hashtag line read at the end of the filled description; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep24 4os8lr5X0xU Dec 3 5:30 AM; zc_ep25 0kx1Hp8dV-c Dec 3 5:30 PM; zc_ep24 soRcUBvqk5g Dec 4 9:30 AM; za_ep25 jmHtO9lnV70 Dec 6 5:30 AM;
    Shorts zc_ep24_short1 9k5Ay2xGe1k Dec 12 7:30 AM, zc_ep25_short1 hHPZQ3OPN3k Dec 12 11:30 AM, zc_ep24_short2 fHAzRmqFXig Dec 13 7:30 AM, zc_ep25_short2 _TrP7chjTW0 Dec 13 11:30 AM, zc_ep24_short3 dieUukykFK8 Dec 14 7:30 AM, zc_ep25_short3 hRBm7PzcCNE Dec 14 11:30 AM.
    Count: the guard counted 10 uploads in the 24 h before (Dec 1's run); this run's 10 began after those were about 24 h old. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", every box read empty by DOM before ticking, no dash): 6 Shorts -> Quick Animal Facts; za_ep24 + za_ep25 -> Every Episode + Adventures; zc_ep24 + zc_ep25 -> Every Episode + Animal Facts; zc_ep25 -> Elephants (single; the dialog showed its two earlier playlists ticked, so the bulk save had landed). za_ep24's dialog re-opened afterwards reads Every Episode + Adventures. `playlists.py --todo`: empty.
  * Studio, learned: the Create button has no #create-icon any more (button[aria-label=Create]); the "Upload videos" menu item reads offsetParent null, so match it by text only; a Short's "Video scheduled" dialog is ytcp-video-share-dialog and its text is found in document.body.innerText. A one-call zup(file) (arm, Create > Upload videos > Select files, zfill, thumbnail by script click, then zsched) worked 10 of 10; only the date and time are typed for real.
  * Build tasks: the 3:07 PM adventure build FAILED again on Dec 1 (usage limit reached): three in a row (Nov 29, Nov 30, Dec 1); it is the only build set to model claude-fable-5-2. Noelson told. The other four: last runs SUCCEEDED (lesson 1:47 AM today, adventure 7:23 PM, lesson 1:17 PM and adventure 8:43 AM on Dec 1).
  * Run notes za_ep24, za_ep25, zc_ep24, zc_ep25 folded (docs/IMPROVE.md). Compilations: NOT built this run. Not done: Command Center write, docs/ANALYTICS.md table, retention graphs.
  * Empty long slots after this run (plan read after the uploads): Dec 2 1:30 PM, 3:30 PM; Dec 3 1:30 PM, 3:30 PM; Dec 4 5:30 AM, 1:30 PM, 3:30 PM, 5:30 PM; Dec 5 all but 9:30 AM; Dec 6 all but 5:30 AM; Dec 7 all five. `upload_guard.py --next adventure` prints no title: every adventure THEMES title has an entry (the next adventure build writes five new themes first, as its prompt says).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 3, 6:31 AM (scheduled daily run, session_014CFVfWo46x7Ge1Ev41MZmx):
  * Setup: the session had a full (non-sparse, 7.1 GB .git) clone and `git pull` timed out at 2 min; it was deleted (clean, nothing unpushed) and re-cloned light exactly as the run prompt says (1.7 GB .git), then `git fetch --deepen=60`. `upload_guard.py --audit`: 199 live, 0 failures, 0 topic pairs at the start; 209 live after. Studio in the built-in browser was signed in on The Animated Zoo (name read before the first upload).
  * YPP (Earn, data as of Nov 28): 195 subs, 162 qualified hours, 45K Shorts views; 8.6 h/day over the 5 days since Nov 23 against 65.1 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 5 - Dec 2): 585.4 h, 203.3K views, +195 subs; 48-hour views 31,677. Not read: per-video impressions, CTR, retention, the 7-day card; Command Center not written; docs/ANALYTICS.md not updated. Not a Monday or the 1st: no weekly or monthly review.
  * review.py run here on all 10 files: PASS each; the four long videos' contact sheets and the six Shorts' sheets looked at (zc_ep26: a backdrop flower over the last letter of the COCO name tag, minor, logged). Thumbnails were not opened separately in this run (the builds' run notes say each was looked at; the uploader showed each as a data: image before Next).
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; the browser's fetched size equals the local file each time; custom thumbnail as a data: image in the uploader before Next; made for kids; the hashtag line read at the end of the filled description; Studio's confirmation read in a screenshot; recorded, committed and pushed one by one):
    za_ep26 XlEZaR69eqQ Dec 3 1:30 PM; za_ep27 8OK-PCpXo5Y Dec 3 3:30 PM; zc_ep26 Y43Knh3p5fs Dec 4 5:30 PM; zc_ep27 UMIGbWMsT6g Dec 7 9:30 AM;
    Shorts zc_ep26_short1 PNI2ct_BtAc Dec 12 7:30 PM, zc_ep26_short2 oBgFFHDDMDg Dec 13 7:30 PM, zc_ep26_short3 fhXD-RpK74o Dec 14 7:30 PM, zc_ep27_short1 dyLDBCdluzw Dec 15 7:30 AM, zc_ep27_short2 oHgH1g3YG0g Dec 16 7:30 AM, zc_ep27_short3 ziqikeTTVIQ Dec 17 7:30 AM.
    Count: the guard counted 9 uploads in the 24 h before; 10 Zoo uploads this run (19 in the window). Studio never showed "Daily upload limit reached".
  * Day rule: Dec 3 carries the monkey story and the camel story at 1:30 and 3:30 PM besides the reef story, sheep lesson and elephant lesson already scheduled; Dec 7 the polar-bear lesson at 9:30 AM with a walrus Short at 11:30 AM (different animals). No same-animal pair found in the plan.
  * Playlists (bulk "Add to playlist", every target box read empty by DOM before ticking, never a dash; each result read back by reopening the dialog): 6 Shorts -> Quick Animal Facts (all six read full tick); the 4 long -> Every Episode; za_ep26 + za_ep27 -> Adventures; zc_ep26 + zc_ep27 -> Animal Facts; za_ep26 + zc_ep26 -> Monkeys and Rainforest; za_ep27 -> Camels and Desert; zc_ep26 -> Baby Animals. `playlists.py --done` per file; `--todo`: "every live video has its playlists recorded".
  * Studio, learned: (1) on the Videos list the bulk "Add to playlist" is a ytcp-text-dropdown-trigger that ignores scripted clicks: click it for real (find "Add to playlist" -> ref click); on the Shorts list the scripted click worked. (2) After typing the time + Return, the first click on Schedule only closes the time list: click a blank spot of the dialog first (or click Schedule twice and read the confirmation before anything else); the time field takes typing only after a real click on it (ztime() alone left it unfocused once). (3) A scheduled date for today is picked by clicking the day in the calendar; the calendar trigger sometimes needs two clicks, and two quick clicks close it again: LOOK after each. (4) The pane was hidden for the playlists: the requestAnimationFrame patch from docs/PLAYLISTS.md was needed. (5) Studio's CSP refuses eval: the helpers are pasted, not fetched.
  * Plan writes: the Shorts plan mixes raw characters and \\u escapes; a json.dump rewrote other entries' description lines (zc_ep27 Shorts). Each write now restores lines whose value did not change, so every commit touches only its own entry.
  * Build tasks: the 3:07 PM adventure build FAILED again on Dec 2 (usage limit reached): four in a row (Nov 29, Nov 30, Dec 1, Dec 2); it is the only build set to model claude-fable-5-2. Noelson told. The other four: last runs SUCCEEDED (lesson 1:47 AM today: zc_ep27; adventure 7:23 PM Dec 2: za_ep27; lesson 1:17 PM Dec 2: zc_ep26; adventure 8:43 AM Dec 2: za_ep26). The Gizmo build last ran SUCCEEDED (not this run's channel; nothing touched).
  * Run notes za_ep26, za_ep27, zc_ep26, zc_ep27 folded (docs/IMPROVE.md). Compilations: NOT built this run. Not done: Command Center write, docs/ANALYTICS.md table, retention graphs.
  * After this run every to_upload entry is scheduled and nothing is in_production. `--next lesson` offers a Hazel swimming lesson and `--next adventure` a Tumble hide-and-seek story (titles exist for the next builds).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 5, 6:31 AM (scheduled daily run, session_014CFVfYrakCGoSmcyuW1Fjr):
  * Setup: the session already had a FULL (non-sparse) clone from an earlier run (27 GB .git, 44 GB free); `git pull` timed out at 2 min, `git fetch` + `git rebase origin/main` worked; `git fetch --deepen=60` timed out at 5 min but the log reached back to Dec 3. `upload_guard.py --audit`: 209 live, 0 failures, 0 topic pairs at the start; 225 live after. Studio in the built-in browser was signed in on The Animated Zoo (name read before every upload). No daily-run note exists for Dec 4 (no Zoo upload commit that day).
  * YPP (Earn, data as of Nov 30): 226 subs, 191 qualified hours, 51K Shorts views; 10.3 h/day over the 7 days since the Nov 23 reading against 66.8 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 7 - Dec 4): 658.7 h, 233.0K views, +222 subs; 48-hour views 33,541. Not read: per-video impressions, CTR, retention, the 7-day card; Command Center not written; docs/ANALYTICS.md not updated. Not a Monday or the 1st: no weekly or monthly review.
  * Passed slots: za_ep28 (Dec 4 1:30 PM) and za_ep29 (Dec 4 3:30 PM) were still to_upload; moved to Dec 6 3:30 PM (no other elephant that day; Dec 5 has za_ep31, also Tumble) and Dec 8 5:30 AM (no hedgehog that day: hedgehog Shorts Dec 5 and 6, hedgehog lesson Dec 7), notes in the entries, committed before any upload.
  * review.py run here on all 16 files: PASS each; the seven long videos' contact sheets and the nine Shorts' sheets looked at (only the known iris-wipe disc on the last tile of zc_ep29 and za_ep29; za_ep31's caption "hands: to grab..." starts mid-sentence, minor). Thumbnails were not opened separately (the builds' run notes say each was looked at; the uploader showed each as a data: image before Next).
  * Uploaded, 16 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; the browser's fetched size equals the local file each time; custom thumbnail as a data: image before Next; made for kids; the hashtag line read at the end of the filled description; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep31 xkZ1dDmToAM Dec 5 1:30 PM; za_ep28 bQ3l8yhd6zc Dec 6 3:30 PM; za_ep30 qPqQAg4M5qw Dec 6 1:30 PM; zc_ep30 3yrxLLjhoqI Dec 6 5:30 PM; zc_ep28 nYqI9Frr7lE Dec 7 5:30 PM; za_ep29 Ye_nYJIDXKk Dec 8 5:30 AM; zc_ep29 96USLYcU1xA Dec 12 9:30 AM;
    Shorts zc_ep28_short1 y8DfPyVyd_4 Dec 15 11:30 AM, zc_ep28_short2 xCU_lfcWkis Dec 16 11:30 AM, zc_ep28_short3 VJFVo2HKBTQ Dec 17 11:30 AM, zc_ep29_short1 Z5Emw9HVBIM Dec 15 7:30 PM, zc_ep29_short2 2EEZGiPW-0s Dec 16 7:30 PM, zc_ep29_short3 Ez_6Ilesw8o Dec 17 7:30 PM, zc_ep30_short1 0GxMDPuR12I Dec 18 7:30 AM, zc_ep30_short2 LfrlXsCA3Ng Dec 19 7:30 AM, zc_ep30_short3 _F6mymyEDKw Dec 20 7:30 AM.
    Count: 0 Zoo uploads in the 24 h before (the Gizmo commits are another channel's); 16 this run. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", target box read empty by DOM before each tick, never a dash; each result read back by reopening the dialog for the next group): 9 Shorts -> Quick Animal Facts (read back full tick); 7 long -> Every Episode; za_ep28/29/30/31 -> Adventures; zc_ep28/29/30 -> Animal Facts; za_ep28 + za_ep31 -> Elephants; zc_ep29 -> Baby Animals; zc_ep30 -> Guess With Milo. `playlists.py --todo`: "every live video has its playlists recorded".
  * Studio, learned: the schedule date takes TYPING: click the date trigger (145, 389), triple-click the picker's date text (150, 102), type "Dec 15, 2026", key Return; no calendar clicks needed for any day. The time field sometimes ignores the first triple-click (it stayed 12:00 AM once): click it once, then triple-click, type, Return, and read zread() before Schedule. A one-call zup(file) pasted with the helpers (arm video, Create > Upload videos > Select files, zfill, thumbnail "Upload file" by script, zsched) worked 16 of 16. The zup source is in this session's transcript; it is not in the repo yet.
  * Build tasks: the 8:43 AM adventure build FAILED on Dec 4 (usage limit reached); its previous run (Dec 3, za_ep28) succeeded: one failure, not two. The 3:07 PM adventure build (claude-fable-5-2) SUCCEEDED on Dec 4 after four failures in a row (Nov 29-Dec 2). The others: last runs SUCCEEDED (lesson 1:47 AM today: zc_ep30; adventure 7:23 PM Dec 4: za_ep31; lesson 1:17 PM Dec 4: zc_ep29).
  * Run notes za_ep28, za_ep29, za_ep30, za_ep31, zc_ep28, zc_ep29, zc_ep30 folded (docs/IMPROVE.md, 2026-12-05 block). Two notes added with review.py --improve (first frame of a Short = the mystery object; the closing iris-wipe disc). Compilations: NOT built this run.
  * Empty long slots after this run (plan read after the uploads): Dec 5 5:30 AM (passed), 3:30 PM, 5:30 PM; Dec 6 9:30 AM; Dec 7 5:30 AM, 1:30 PM, 3:30 PM; Dec 8 9:30 AM, 1:30 PM, 3:30 PM, 5:30 PM; Dec 9 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 6, 6:31 AM (scheduled daily run, session_014CFVfXNgBXSYAPa4rDW9KD):
  * Setup: the session again had a FULL (non-sparse) clone at /home/claude/animated-zoo-media and `git pull` timed out at 2 min while the disk filled (32 -> 40 GB used); deleting it was refused by the session's safety check, so the light clone of the run prompt was made beside it at /home/claude/azm (all work there), then `git fetch --deepen=60`. `upload_guard.py --audit`: 225 live, 0 failures, 0 topic pairs at the start. Studio in the built-in browser was signed in on The Animated Zoo (name read before the first upload).
  * YPP (Earn, data as of Dec 1): 241 subs, 210 qualified hours, 54K Shorts views; 11.7 h/day over the 7 days since the Nov 24 reading against 67.7 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 8 - Dec 5): 693.7 h, 249.2K views, +236 subs; 48-hour views 34,784. Not read: per-video impressions, CTR, retention, the 7-day card; Command Center not written; docs/ANALYTICS.md not updated. Sunday: no weekly or monthly review.
  * Day rule: zc_ep32 "What Do Hedgehogs Eat at Night?" was planned Dec 8 5:30 PM, the same day as za_ep29 (fireflies with Hazel the hedgehog, #Hedgehog, scheduled 5:30 AM); the guard did not see it (the title has no hedgehog). Moved to Dec 12 5:30 PM (Dec 9-11 carry hedgehog Shorts), committed before the uploads.
  * review.py run here on all 11 files: PASS each; the five long videos' contact sheets and the six Shorts' sheets looked at (zc_ep32 Short 2: the iris ring with the yellow disc at 3.75 s, frames looked at, a half-second transition after the hook; logged). The six Shorts were reviewed from the old full clone's copies (a background command started there); their sha1 equals the light clone's files. Thumbnails were not opened separately (the builds' run notes say each was looked at; the uploader showed each as a data: image, three long ones also in a screenshot).
  * Uploaded, 11 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; the browser's fetched size equals the local file each time; custom thumbnail as a data: image before Next; made for kids; the hashtag line read at the end of the filled description; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep32 ymIHRayDMao Dec 7 5:30 AM; za_ep33 VR16_LOICMg Dec 7 1:30 PM; za_ep34 Tk26yO7Lxqo Dec 9 5:30 AM; zc_ep31 FrUPGNJrD1Q Dec 8 9:30 AM; zc_ep32 BnxCvkGiXGM Dec 12 5:30 PM;
    Shorts zc_ep31_short1 8pVMY7JEkHs Dec 18 11:30 AM, zc_ep31_short2 lWJAtlWU85c Dec 19 11:30 AM, zc_ep31_short3 1Qd-n0yZFLA Dec 20 11:30 AM, zc_ep32_short1 FFq_EqZgTzM Dec 18 7:30 PM, zc_ep32_short2 Zzg4A7EoUTc Dec 19 7:30 PM, zc_ep32_short3 RfAu7FgaKq0 Dec 20 7:30 PM.
    Count: the guard counted 16 uploads in the 24 h before (Dec 5's run, 6:58-7:34 AM); this run kept the rolling count at 20 or under by waiting for each of those to pass 24 h (it read 20 of 20 three times and the next upload waited). Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", target box read empty in a zoomed screenshot before each tick, never a dash): 6 Shorts -> Quick Animal Facts (read back full tick); 5 long -> Every Episode (read back full tick in three later dialogs); za_ep32/33/34 -> Adventures; zc_ep31/32 -> Animal Facts; za_ep32 -> Monkeys and Rainforest; za_ep33 -> Camels and Desert; zc_ep31 -> Baby Animals. `playlists.py --todo`: "every live video has its playlists recorded".
  * Studio, learned: (1) the dialog's date defaults to tomorrow; for any other day type it (trigger at 145,389 in the 800-wide frame, triple-click the picker text at 130,102, type, Return). (2) The time field sometimes needs a click, then a triple-click that OPENS the time list (the list showing means the text is selected), then type + Return; a blank click at (420,300) closes the list so the first Schedule click is not eaten. (3) The Shorts and Videos tabs of the content list switch in-page and keep the pasted helpers. (4) A one-call zup(file) + zsched() pasted with studio-upload2.js worked 11 of 11.
  * Build tasks: all five last runs SUCCEEDED (lesson 1:47 AM today: zc_ep32; adventure 7:23 PM Dec 5: za_ep34; lesson 1:17 PM Dec 5: zc_ep31; adventure 3:07 PM Dec 5: za_ep33; adventure 8:43 AM Dec 5: za_ep32).
  * Run notes za_ep32, za_ep33, za_ep34, zc_ep31, zc_ep32 folded (docs/IMPROVE.md, 2026-12-06 block). Two notes added with review.py --improve (no iris wipe at a Short's hook cut; the tune enters on the first frame of an adventure's hook). Compilations: NOT built this run (none exists; the first one still waits to be built and shown to Noelson).
  * Empty long slots after this run (plan read after the uploads): Dec 6 9:30 AM (passed); Dec 7 3:30 PM; Dec 8 1:30 PM, 3:30 PM, 5:30 PM; Dec 9 all but 5:30 AM; Dec 10 and 11 all five; Dec 12 5:30 AM, 1:30 PM, 3:30 PM; Dec 13 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 7, 6:31 AM (scheduled daily run, session_014CFVfVKwB3SqvtuUbTJtTt):
  * Setup: the session had a full (non-sparse) clone at /home/claude/animated-zoo-media again; this time `git pull --rebase` finished (about 6 min, 17 GB .git, 17 GB free after) and all work was done there. `upload_guard.py --audit`: 236 live, 0 failures, 0 topic pairs. Studio in the built-in browser was signed in on The Animated Zoo (name read before every upload).
  * YPP (Earn, data as of Dec 2): 259 subs, 231 qualified hours, 58K Shorts views; 13.6 h/day over the 7 days since the Nov 25 reading against 68.5 h/day needed (docs/YPP_PROGRESS.md). Analytics 7 d (Nov 30 - Dec 6): 284.7 h, 110,681 views, +92 subs; 28 d 714.9 h, 262.5K views; 48-hour views 35,585.
  * Monday weekly review written (docs/REVIEW_WEEKLY.md, week Nov 30 - Dec 6; Advanced mode per-video table, top 50 by watch time). No slot moved (adventures lead on seconds per view, lessons on CTR). zc_ep04 retitled in Studio "Why Do Monkeys Have Long Tails?" -> "Can a Monkey Hang by Its Tail?" (CTR 1.6%, 6.0% viewed), saved and read back after a reload; plan entry keeps previous_titles. Not read: traffic sources, retention graphs, likes; main-intro retention test not read; Command Center and docs/ANALYTICS.md not written.
  * review.py run here on all 7 files: PASS each; all 7 contact sheets looked at (za_ep35: two octopuses overlap during the colour change on two tiles; zc_ep33 Short 2: WAX/JAM cards overlap mid-slide; Short 3: one tile of an empty board between items; logged). Thumbnails seen only in the upload dialog's preview (TOO HIGH!, PEEK!, SO COZY!, SPOT ME?, COZY CURLS!, DRIP DROP!, BIGGER!), not opened separately.
  * Uploaded, 7 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; fetched size equal to the local file each time; custom thumbnail as a data: (or i9.ytimg) image before Next; made for kids; hashtag line read at the end of the filled description; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep36 QUk8uxzIWYU Dec 7 3:30 PM; za_ep37 j1pmeiPHK7c Dec 8 1:30 PM; zc_ep33 VPVzqBuJZJw Dec 9 9:30 AM; za_ep35 yMIc9_myFV4 Dec 13 5:30 AM;
    Shorts zc_ep33_short1 sKDwLxo-Nsg Dec 21 7:30 AM, zc_ep33_short2 8Zfrc4vYgxs Dec 22 7:30 AM, zc_ep33_short3 rAwvsqomLps Dec 23 7:30 AM.
    Count: the guard counted 11 in the 24 h before (Gizmo's four included); 7 this run. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", target box read empty before each tick by DOM, never a dash; read back in the next dialog): 3 Shorts -> Quick Animal Facts; 4 long -> Every Episode; za_ep35/36/37 -> Adventures; za_ep36 -> Elephants; za_ep37 -> Monkeys and Rainforest; zc_ep33 -> Animal Facts. `playlists.py --todo`: "every live video has its playlists recorded".
  * Studio, learned: the time field takes `ztime()` (focus + select by script) and then typing, every time; a REAL click at the date trigger sometimes does not open the calendar, and the triple-click meant for the picker then lands on the "Details" step badge (the dialog jumped back to Details once, nothing was typed into a field: title and description read back equal to the plan): take a screenshot after the trigger click before typing. zup() is now in studio/studio-upload2.js.
  * Build tasks: the 1:47 AM lesson build of Dec 7 FAILED (RUN_ERRORED at 2:24 AM) after claiming zc_ep34 (elephant mud baths, Dec 8 5:30 PM + Shorts Dec 21-23 11:30 AM); no run note, entries still "in_production". Its previous run (Dec 6, zc_ep32) succeeded: one failure, not two. The other four last runs SUCCEEDED (8:43 AM za_ep35, 1:17 PM zc_ep33, 3:07 PM za_ep36, 7:23 PM za_ep37, all Dec 6).
  * Run notes za_ep35, za_ep36, za_ep37, zc_ep33 folded (docs/IMPROVE.md, 2026-12-07 block). Two notes added with review.py --improve (lessons show the animal doing the title's thing in the first 30 s; cut at a colour change). Compilations: NOT built this run (none exists; the first one still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 8 3:30 PM; Dec 9 1:30, 3:30, 5:30 PM; Dec 10 and 11 all five; Dec 12 5:30 AM, 1:30, 3:30 PM; Dec 13 all but 5:30 AM; Dec 8 5:30 PM holds zc_ep34 "in_production" (the 1:17 PM lesson build finds it under unfinished_first; less than 36 h to its slot). Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 8, 6:31 AM (scheduled daily run, session_014CFVfYqhQyWHYegd5bHdSg):
  * Setup: the session again had a full (non-sparse) clone at /home/claude/animated-zoo-media (24 GB, 37 GB free); `git pull --rebase` brought it to main and all work was done there. `upload_guard.py --audit`: 243 live, 0 failures, 0 topic pairs (254 after the uploads). Studio in the built-in browser was signed in on The Animated Zoo (name read by zup before every upload).
  * YPP (Earn, data as of Dec 3): 269 subs, 252 qualified hours, 61K Shorts views; 15.6 h/day over the 7 days since the Nov 26 reading against 69.4 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 10 - Dec 7): 710.3 h, 269.5K views, +239 subs; 48-hour views 31,749. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Tuesday: no weekly or monthly review.
  * review.py run here on all 11 files (AV1 long files take about 10 min each; nine ran in the background at once without trouble on 2 CPUs / 8 GB): PASS each; all 11 contact sheets looked at (zc_ep35 tile 10: faded YES! against the hump edge, logged; za_ep39 and za_ep40 low moments are "a little sad", nobody crying, lost or hurt). Thumbnails seen only in the upload dialog's preview, not opened separately.
  * Uploaded, 11 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; long videos from the Videos list, Shorts from the Shorts list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep38 IgHLAOVz7JE Dec 8 3:30 PM; zc_ep34 4qDq5PaIiyQ Dec 8 5:30 PM; zc_ep35 d301kPJppz8 Dec 9 5:30 PM; za_ep39 kAbDPnHD2PI Dec 10 5:30 AM; za_ep40 _jiccSgCMdM Dec 13 1:30 PM;
    Shorts zc_ep34_short1 88YZGyFZFgU Dec 21 11:30 AM, zc_ep34_short2 EwY3ylBidOA Dec 22 11:30 AM, zc_ep34_short3 hDcC8pU3Kyo Dec 23 11:30 AM, zc_ep35_short1 dNr4PVi2KJg Dec 21 7:30 PM, zc_ep35_short2 PWm7twV8xR0 Dec 22 7:30 PM, zc_ep35_short3 -MrQ7vQ5EVw Dec 23 7:30 PM.
    Count: the guard counted 7 Zoo uploads in the 24 h before (Dec 7's run); 18 after this run. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist"): 6 Shorts -> Quick Animal Facts; 5 long -> Every Episode; za_ep38/39/40 -> Adventures; zc_ep34/35 -> Animal Facts; zc_ep34 -> Elephants; za_ep38, zc_ep35 -> Camels and Desert. Every long video's dialog read back by DOM afterwards (exactly the playlists playlists.py names, no dash ticked). One mis-click ticked Baby Animals in a dialog; it was unticked and read false by DOM before Save. `playlists.py --todo`: "every live video has its playlists recorded".
  * Studio, learned: (1) in the playlist dialog tick boxes by DOM (`ytcp-checkbox-lit` beside the name: refuse one that is checked or indeterminate, then .click()), not by coordinates: the rows sit 24 px apart and a coordinate click hit the row below; a dark box in a screenshot can be hover, read `.checked` / `.indeterminate`. (2) Escape closes the dialog without saving. (3) The in-page Shorts/Videos tab is the `generic "Shorts"` element (find), a JS click on tp-yt-paper-tab did nothing. (4) The blank click at (420,320) after the time did not collapse Schedule on this run (zread read "Schedule" every time).
  * Build tasks: all five last runs SUCCEEDED (8:43 AM, 1:17 PM, 3:07 PM, 7:23 PM of Dec 7; 1:47 AM of Dec 8).
  * Run notes za_ep38, za_ep39, za_ep40, zc_ep34, zc_ep35 folded (docs/IMPROVE.md, 2026-12-08 block; the OPEN zc_ep34 entry resolved). Two notes added with review.py --improve (celebration words in open space, one spelling of "color"; a lion or savanna lesson topic next to the top video). Compilations: NOT built this run (none exists; the first one still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 9 1:30, 3:30 PM; Dec 10 9:30 AM and all afternoon; Dec 11 all five; Dec 12 5:30 AM, 1:30, 3:30 PM; Dec 13 9:30 AM, 3:30, 5:30 PM; Dec 14 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 9, 6:31 AM (scheduled daily run, session_014CFVfVadDHJG4zEsX2GgqZ):
  * Setup: the session again had a full (non-sparse) clone at /home/claude/animated-zoo-media (13 GB .git); `git pull --rebase` ran over 10 min fetching video blobs without finishing. Nothing was unpushed or uncommitted (`git log origin/main..main` and `git status` empty), so it was deleted and the light clone of the run prompt was made in its place (2.3 GB .git). review.py on a long cartoon needs `cartoon/zintro.mp4` checked out (bookends.check reads it; without it every long review ends in a ValueError): `git sparse-checkout add /cartoon/zintro.mp4` first. `upload_guard.py --audit`: 254 live, 0 failures, 0 topic pairs at the start; 265 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 4): 280 subs, 273 qualified hours, 64K Shorts views; 17.3 h/day over the 7 days since the Nov 27 reading against 70.3 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 11 - Dec 8): 738.8 h, 281.5K views, +247 subs; 48-hour views 30,897. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Wednesday: no weekly or monthly review.
  * review.py run here on all 11 files: PASS each; all 11 contact sheets looked at (two-line captions on an animal's legs in zc_ep36 Short 3 and zc_ep37 Short 1, one tile each; za_ep42 tile 6: TOO CLOSE! and STILL, AND WAIT! pills nearly touching; logged). Thumbnails seen only as the upload dialog's data: preview and its small picture, not opened separately.
  * Uploaded, 11 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep41 Zd3VAFZwIRQ Dec 9 1:30 PM; zc_ep36 gT8ngn0L1Ag Dec 10 9:30 AM; zc_ep37 8d0KFfhO5v0 Dec 10 5:30 PM; za_ep42 0wkQrZqlifA Dec 11 5:30 AM; za_ep43 kMY-rsN0qkA Dec 14 5:30 AM;
    Shorts zc_ep36_short1 4Ujv7xJAY0k Dec 24 7:30 AM, zc_ep36_short2 Fn6LuMe9TPY Dec 25 7:30 AM, zc_ep36_short3 RlDyk9gk-NY Dec 26 7:30 AM, zc_ep37_short1 Sml7OhqLKCY Dec 24 11:30 AM, zc_ep37_short2 yj5MUr97LNM Dec 25 11:30 AM, zc_ep37_short3 PtFLMzxGHtk Dec 26 11:30 AM.
    Count: the guard counted 4 at the start (the tail of Dec 8's run, which aged out during this run); 11 in the last 24 h after the last upload, all this run's. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash): 5 long -> Every Episode; za_ep41/42/43 -> Adventures (Every Episode read fully ticked for the three, the first save read back); zc_ep36/37 -> Animal Facts; zc_ep36 -> Guess With Milo (read back: Guess With Milo, Animal Facts, Every Episode); za_ep43 -> Baby Animals; 6 Shorts -> Quick Animal Facts (read back on one). `playlists.py --todo`: "every live video has its playlists recorded". Learned: `ytcp-checkbox-lit` in the content rows has no aria-checked attribute; select rows by its `.checked` property (a toggle by attribute unticked a selection once).
  * Build tasks: all five last runs SUCCEEDED (8:43 AM, 1:17 PM, 3:07 PM, 7:23 PM of Dec 8; 1:47 AM of Dec 9).
  * Run notes za_ep41, za_ep42, za_ep43, zc_ep36, zc_ep37 folded (docs/IMPROVE.md, 2026-12-09 block). Two notes added with review.py --improve (no caption on legs or feet; a calm 2D dinosaur lesson, from the T. Rex video's 4.9K views in 28 days). Compilations: NOT built this run (none exists; the first still waits to be built and shown to Noelson; no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 9 3:30 PM; Dec 10 1:30, 3:30 PM; Dec 11 9:30 AM and all afternoon; Dec 12 5:30 AM, 1:30, 3:30 PM; Dec 13 9:30 AM, 3:30, 5:30 PM; Dec 14 all but 5:30 AM; Dec 15 and 16 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 10, 6:31 AM (scheduled daily run, started about 16 min late; session_014CFVfZ6ozr3ViP1o2kDj1c):
  * Setup: the session again had a full (non-sparse) clone at /home/claude/animated-zoo-media (22 GB .git, 26 GB free), at origin/main with nothing unpushed. `git pull --rebase` hung past 2 minutes; `git fetch origin main` + `git rebase origin/main` worked every time and all work was done in that clone. `upload_guard.py --audit`: 265 live, 0 failures, 0 topic pairs at the start; 272 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 5): 297 subs, 291 qualified hours, 68K Shorts views; 18.4 h/day over the 7 days since the Nov 28 reading against 71.3 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 12 - Dec 9): 758.5 h, 287.7K views, +252 subs; 48-hour views 27,245; monthly audience 48.1K, 96% new viewers. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Thursday: no weekly or monthly review.
  * review.py run here on all 7 files: PASS each; all 7 contact sheets looked at (zc_ep38 tile 9: a counting "1" beside the sleep Z's; the Shorts: the known thinking dots on the beak card / beak tip and the caption on Tiko's tail, as the build's run note says). Thumbnails seen only as the upload dialog's data: preview and its small picture, not opened separately.
  * Uploaded, 7 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep46 LoWdmmdZqqw Dec 10 1:30 PM; zc_ep38 T_yL8DLDUQk Dec 11 9:30 AM; za_ep44 2lRUPLozBqc Dec 14 1:30 PM; za_ep45 FD5Wby8Bmpw Dec 15 5:30 AM;
    Shorts zc_ep38_short1 GiSnRXPDE-c Dec 24 7:30 PM, zc_ep38_short2 pkWGCaFHGBo Dec 25 7:30 PM, zc_ep38_short3 qcXdWe-s_EA Dec 26 7:30 PM.
    Count: the guard counted 11 in the last 24 h at the start (Dec 9's run, aging out during this run). Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash): 3 Shorts -> Quick Animal Facts; 4 long -> Every Episode; za_ep44/45/46 -> Adventures (Every Episode read fully ticked for the three); zc_ep38 -> Animal Facts; za_ep46 -> Monkeys and Rainforest (its dialog read Every Episode and Adventures already ticked). `playlists.py --todo`: "every live video has its playlists recorded".
  * Build tasks: the 1:47 AM lesson build of Dec 10 FAILED (run errored at 2:17 AM; no claim and no commit from it); its run of Dec 9 succeeded, so not yet two in a row. The other four last runs SUCCEEDED (8:43 AM, 1:17 PM, 3:07 PM, 7:23 PM of Dec 9). Gizmo's 9:37 PM run succeeded.
  * Run notes za_ep44, za_ep45, za_ep46, zc_ep38 folded (docs/IMPROVE.md, 2026-12-10 block; the intro-join level dip is now in every build). Two notes added with review.py --improve (9:16 thinking dots clear of the board prop; name the next episode's friend in an adventure's last 15 s). Compilations: NOT built this run (none exists; no compilation tool exists in the repo; the first still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 10 3:30 PM; Dec 11 1:30, 3:30, 5:30 PM; Dec 12 5:30 AM, 1:30, 3:30 PM; Dec 13 9:30 AM, 3:30, 5:30 PM; Dec 14 9:30 AM, 3:30, 5:30 PM; Dec 15 all but 5:30 AM; Dec 16 and 17 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 11, 6:31 AM (scheduled daily run, started about 17 min late; session_014CFVfY9cuBURpqRbeAsNTk):
  * Setup: the session again had a full (non-sparse) clone at /home/claude/animated-zoo-media (22 GB .git), at origin/main, clean. `git pull --rebase` timed out at 2 min, and a second try with a longer timeout fetched every remote branch and took free disk from 32 GB to 7.1 GB (main itself was already up to date). Use `git fetch origin main` + `git rebase origin/main` only (as the Dec 10 note said); never a plain pull in this clone. `upload_guard.py --audit`: 272 live, 0 failures, 0 topic pairs at the start; 282 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload). The pane's screenshot frame is 800x600 for a 1024x768 page: date trigger (147,389), date box (130,102), Schedule (720,535) in screenshot coordinates; zread()'s btnAt is in page pixels (x 0.78).
  * YPP (Earn, data as of Dec 6): 308 subs, 304 qualified hours, 72K Shorts views; 18.8 h/day over the 6 days since the Nov 30 reading against 72.5 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 13 - Dec 10): 774.0 h, 293.3K views, +256 subs; 48-hour views 22,551; monthly audience 48.5K, 96% new viewers. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Friday: no weekly or monthly review.
  * review.py run here on all 10 files: PASS each; all 10 contact sheets looked at (zc_ep40 Short 1: SWOOSH! cut at the right edge on one tile; a 1 fps strip of the file shows it whole at 49-50 s: an entrance during a 9:16 pan, as its run note says; left, logged). Thumbnails seen only as the upload dialog's data: preview, not opened separately.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep47 hmvU28JmBl8 Dec 11 1:30 PM; za_ep48 GGMpvTUvk0w Dec 11 3:30 PM; zc_ep39 vzrqtttsrNk Dec 16 9:30 AM; zc_ep40 _1VVWccVYds Dec 18 9:30 AM;
    Shorts zc_ep39_short1 0gA7QOZJVPs Dec 27 7:30 AM, zc_ep39_short2 ZED8zSoJAFk Dec 28 7:30 AM, zc_ep39_short3 06rnNxzMx5w Dec 29 7:30 AM, zc_ep40_short1 Fl80Zzbg0fs Dec 27 11:30 AM, zc_ep40_short2 n82UKidevfU Dec 28 11:30 AM, zc_ep40_short3 joHXwzS-imM Dec 29 11:30 AM.
    Count: the guard counted 6 in the last 24 h at the start; 16 after the last upload. Studio never showed "Daily upload limit reached". One Short dialog's preview showed the previous Short's picture in a screenshot; a second screenshot showed the right one (stale preview), and the fetched size matched the file.
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash): 6 Shorts -> Quick Animal Facts; 4 long -> Every Episode; za_ep47/48 -> Adventures; zc_ep39/40 -> Animal Facts. Read back on za_ep47 and zc_ep39 (exactly their two playlists). `playlists.py --todo`: "every live video has its playlists recorded".
  * Build tasks: the 3:07 PM adventure build of Dec 10 FAILED (usage limit reached at 4:04 PM; za_ep48 was finished by the 7:23 PM build); its Dec 9 run succeeded, so not two in a row. The other four last runs SUCCEEDED (8:43 AM, 1:17 PM, 7:23 PM of Dec 10; 1:47 AM of Dec 11). Gizmo's 9:37 PM run succeeded.
  * Run notes za_ep47, za_ep48, zc_ep39, zc_ep40 folded (docs/IMPROVE.md, 2026-12-11 block). Two notes added with review.py --improve (words entering during a 9:16 pan; lion and nest themes to catch the two songs' suggested traffic). Compilations: NOT built this run (none exists; no compilation tool exists in the repo; the first still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 11 5:30 PM; Dec 12 5:30 AM, 1:30, 3:30 PM; Dec 13 and 14 9:30 AM, 3:30, 5:30 PM; Dec 15 all but 5:30 AM; Dec 16 all but 9:30 AM; Dec 17 all five; Dec 18 all but 9:30 AM; Dec 19 all five. Nothing is to_upload or in_production now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 12, 6:31 AM (scheduled daily run, started about 19 min late; session_014CFVfX8achohiEcYDQepXk):
  * Setup: the session had a full (non-sparse) clone at /home/claude/animated-zoo-media (26 GB .git), at origin/main, clean. `git pull --rebase` timed out at 2 min again; `git fetch origin main` showed main already current, and every commit was pushed with fetch + `rebase --autostash` + push. `upload_guard.py --audit`: 282 live, 0 failures, 0 topic pairs at the start; 292 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 7): 321 subs, 319 qualified hours, 75K Shorts views; 18.3 h/day over the 7 days since the Nov 30 reading against 73.6 h/day needed (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 14 - Dec 11): 797.1 h, 300.3K views, +254 subs; 48-hour views 23,921; monthly audience 48.7K, 96% new viewers. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Saturday: no weekly or monthly review.
  * review.py run here on all 10 files: PASS each; all 10 contact sheets looked at (nothing new; the boards cut at the edge at the end of 9:16 pans in zc_ep41 Short 2 and zc_ep42 Short 2, as their run notes say; logged). Thumbnails seen only as the upload dialog's data: preview (and its small picture in the date screenshots), not opened separately.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep49 lxpP0DEOWZA Dec 12 1:30 PM; zc_ep42 Rlo0lHcWpOk Dec 13 5:30 PM; za_ep50 F281ZGyLugI Dec 19 5:30 AM; zc_ep41 CpTDd1bpUFc Dec 21 9:30 AM;
    Shorts zc_ep41_short1 r7IUTpeWBng Dec 27 7:30 PM, zc_ep41_short2 _DzfJHqbGeQ Dec 28 7:30 PM, zc_ep41_short3 W1x94qzkSRU Dec 29 7:30 PM, zc_ep42_short1 7UztDHIRufc Dec 30 7:30 AM, zc_ep42_short2 3ZtLVJo48Kg Dec 31 7:30 AM, zc_ep42_short3 KtMEhToaiv8 Jan 1 7:30 AM.
    Count: no Zoo upload in the 24 h before (Dec 11's run ended 7:23 AM ET; Gizmo's four of 00:44-00:48 are the other channel); 10 after. Studio never showed "Daily upload limit reached". Two Short dialogs took 6-12 s after Schedule before the confirmation showed (zdone() read [] once, then the confirmation).
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash; toasts "Playlist edited" / "Added to ..."): 6 Shorts -> Quick Animal Facts; za_ep49/50 -> Every Episode + Adventures; zc_ep41/42 -> Every Episode + Animal Facts. `playlists.py --todo`: "every live video has its playlists recorded". Learned: `playlists.py --done` takes the plan FILE name (cartoon/<id>.mp4), not the plan json. zselect(ids) / zpl(names) (select rows, tick boxes by DOM, refuse checked or dash) were pasted into the page this run; they are not yet in studio-upload2.js.
  * Build tasks: the 3:07 PM adventure build FAILED on Dec 11 (run errored at 3:37 PM) and on Dec 10 (usage limit, Dec 11 note): TWO IN A ROW, Noelson told. The other four last runs SUCCEEDED (8:43 AM and 1:17 PM and 7:23 PM of Dec 11; 1:47 AM of Dec 12). Gizmo's 9:37 PM run succeeded. The Sing With Milo task stays switched off (not approved); zm_ep01 still "in_production" (its own check-in task at 7:30 AM ET).
  * Run notes za_ep49, za_ep50, zc_ep41, zc_ep42 folded (docs/IMPROVE.md, 2026-12-12 block; new OPEN engine item: "Shh!" is read as the letters S-H-H, said in za_ep43 and zc_ep38). Two notes added with review.py --improve (a 9:16 pan stops while the board card is whole; big famous animals for lesson themes). Compilations: NOT built this run (none exists; no compilation tool exists in the repo; the first still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 12 5:30 AM (passed), 3:30 PM; Dec 13 9:30 AM, 3:30 PM; Dec 14 9:30 AM, 3:30, 5:30 PM; Dec 15 all but 5:30 AM; Dec 16 all but 9:30 AM; Dec 17 all five; Dec 18 all but 9:30 AM; Dec 19 all but 5:30 AM; Dec 20 all five. Nothing is to_upload now (zm_ep01 in_production, not uploadable).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 14, 6:31 AM (scheduled daily run, Monday; session_014CFVfWaSqZZg2FzidctEq8):
  * Setup: the session had a full (non-sparse) clone at /home/claude/animated-zoo-media (18 GB .git, 26 GB free), detached at origin/main, clean. `git fetch origin main` + `checkout -B main origin/main`; every commit pushed with fetch + `rebase --autostash` + push. NO DAILY RUN TOOK PLACE ON DEC 13 (no commit from it): za_ep51's slot Dec 13 3:30 PM passed without an upload; it went to the next free adventure slot, Dec 16 5:30 AM (note in its plan entry). `upload_guard.py --audit`: 292 live, 0 failures, 0 topic pairs at the start; 309 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 9): 349 subs, 358 qualified hours, 81K Shorts views; 18.1 h/day over the 7 days since the Dec 2 reading against 75.9 h/day needed; Day-30 milestone (Dec 17: 1,400 h + 400 subs) will not be met (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 16 - Dec 13): 860.3 h, 317.9K views, +276 subs; 48-hour views 25,628; monthly audience 50.3K, 96% new.
  * Monday weekly review written (docs/REVIEW_WEEKLY.md, week Dec 7-13; Advanced mode per-video table, top 50 by watch time, `time_period=week` in the explore URL works, `7_days` renders nothing). No slot moved (lessons 44.6 vs adventures 42.8 s per view, first week lessons lead). za_ep10 retitled in Studio "Can Poppy Slide Down the Snowy Hill?" -> "Is Poppy Too Shy to Slide Down the Snowy Hill?" (CTR 1.2%), saved and read back after a reload; plan entry keeps previous_titles. Last week's zc_ep04 retitle did not lift CTR (0.9%). Not read: traffic sources per video, retention graphs, likes; main-intro retention test not read; Command Center and docs/ANALYTICS.md not written.
  * review.py run here on all 17 files: PASS each (8 long run in parallel took about 25 min on 2 CPUs; the 9 Shorts one after another). All 17 contact sheets looked at: zc_ep45 tile 5 BLUE sign on the zebra's ear; zc_ep45 Short 1 NOT THE SAME! cut at the left on the title band (as its run note says); zc_ep43 Short 3 snail's shell cut at the left edge in close views; za_ep53 thinking dots over the giraffe's head (as its run note says). Left, logged. Thumbnails seen only as the upload dialog's data: preview, not opened separately.
  * Uploaded, 17 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    zc_ep43 Q8hlGhM2-JI Dec 14 9:30 AM; za_ep52 NutHHiUj6yg Dec 14 3:30 PM; zc_ep44 KnY545Qzo4U Dec 14 5:30 PM; za_ep53 HMBtuQN6zoc Dec 15 1:30 PM; za_ep54 p6TluxNeHJI Dec 15 3:30 PM; za_ep51 IGuQzIor5Q4 Dec 16 5:30 AM; zc_ep45 TcTutQ3m-l0 Dec 16 5:30 PM; za_ep55 _X5262mUqhI Dec 17 5:30 AM;
    Shorts zc_ep43_short1 Yno7zOzR9L0 Dec 30 11:30 AM, short2 xifIoNJJJTU Dec 31 11:30 AM, short3 DwO_eemnoJI Jan 1 11:30 AM; zc_ep44_short1 BS0rLPdrkR4 Dec 30 7:30 PM, short2 5QBGsnTxdT0 Dec 31 7:30 PM, short3 dCvL_Bhla98 Jan 1 7:30 PM; zc_ep45_short1 wBOdW8k7Sh4 Jan 2 7:30 AM, short2 qw1VIeFBjuw Jan 3 7:30 AM, short3 20FV6ZpaEuE Jan 4 7:30 AM.
    The FIRST try of zc_ep43 ended in Studio's "Processing abandoned / Oops, something went wrong" right after Select files; the dialog was closed, no row with that title was on the content list, and the second try went through. Count: the guard counted 4 in the 24 h before (Gizmo's gc_ep21 x4, the other channel); 17 Zoo uploads this run (guard prints 21 including Gizmo's). Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash; toasts read): 9 Shorts -> Quick Animal Facts; 8 long -> Every Episode; za_ep51-55 -> Adventures (Every Episode read fully ticked); zc_ep43/44/45 -> Animal Facts; zc_ep43 -> Guess With Milo; za_ep52 -> Camels and Desert; za_ep54 -> Monkeys and Rainforest. `playlists.py --todo`: "every live video has its playlists recorded".
  * Build tasks: all five last runs SUCCEEDED (8:43 AM, 1:17 PM, 3:07 PM, 7:23 PM of Dec 13; 1:47 AM of Dec 14). Gizmo's 9:37 PM run succeeded. The Sing With Milo task stays switched off (not approved).
  * Run notes za_ep51-55, zc_ep43-45 folded (docs/IMPROVE.md, 2026-12-14 block). Notes added: 9:16 answer signs clear of heads/ears; ocean themes (the week's top 3 2D videos); open on the mystery object (views). Compilations: NOT built this run (none exists; no compilation tool exists in the repo; the first still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 15 9:30 AM, 5:30 PM; Dec 16 1:30, 3:30 PM; Dec 17 all but 5:30 AM; Dec 18 all but 9:30 AM; Dec 19 all but 5:30 AM; Dec 20 all five; Dec 21 all but 9:30 AM. Nothing is to_upload now (zm_ep01 in_production, not uploadable).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 15, 6:31 AM (scheduled daily run, Tuesday, started about 14 min late; session_014CFVfWL5PkBqf95LuzFFqQ):
  * Setup: the session had a full (non-sparse) clone at /home/claude/animated-zoo-media (18 GB .git, 25 GB free), on main, clean. `git pull --rebase` timed out at 2 min again; `git fetch origin main` + `git rebase origin/main` worked, every commit pushed with fetch + `rebase --autostash` + push. `upload_guard.py --audit`: 309 live, 0 failures, 0 topic pairs at the start; 319 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload). review.py takes the plan's file name WITH its folder (`cartoon/<id>.mp4`); a bare `<id>.mp4` prints "is not in an upload plan".
  * YPP (Earn, data as of Dec 10): 361 subs, 376 qualified hours, 83K Shorts views; 17.7 h/day over the 7 days since the Dec 3 reading against 77.1 h/day needed to Jan 31; Day-30 milestone (Dec 17: 1,400 h + 400 subs) will not be met (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 17 - Dec 14): 886.1 h, 326.0K views, +284 subs; 48-hour views 23,529; monthly audience 51.8K, 96% new. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Tuesday: no weekly or monthly review.
  * review.py run here on all 10 files: PASS each; all 10 contact sheets looked at (zc_ep46 Short 3: DOWN! on Milo's crest; zc_ep47 Short 2: the iris transition's blue circle over the frame on one tile, as its run note says; zc_ep47: ON HER FEET on Mama's head top, TONIGHT! touching Milo's feet; logged). Thumbnails seen only as the upload dialog's data: preview and the dialog's small picture, not opened separately.
  * Uploaded, 10 (upload_guard OK TO UPLOAD for each; zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep56 wU7rvLu93-w Dec 16 1:30 PM; zc_ep46 4H49eicZfYQ Dec 17 9:30 AM; za_ep57 0Fp7zDBt9Xw Dec 17 1:30 PM; zc_ep47 N__f5qUmy2Q Dec 18 5:30 PM (the first FLOW lesson);
    Shorts zc_ep46_short1 9dDBK53eVHc Jan 2 11:30 AM, short2 6lIa_LpVJsE Jan 3 11:30 AM, short3 BryEKwIcMRo Jan 4 11:30 AM; zc_ep47_short1 ugXutDkLbfs Jan 2 7:30 PM, short2 4B8UXLdFyUw Jan 3 7:30 PM, short3 72MUZQ0393c Jan 4 7:30 PM.
    Count: at the start the commit log held 17 Zoo uploads of Dec 14 (07:02-07:20 ET) plus Gizmo's 4 (the guard prints 21); the first upload began after 7:00 AM, as those aged out one by one. Studio never showed "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes ticked by DOM with `.checked` / `.indeterminate` read first, never a dash; toasts read): 6 Shorts -> Quick Animal Facts; 4 long -> Every Episode (read fully ticked in each later dialog); za_ep56/57 -> Adventures; zc_ep46/47 -> Animal Facts; za_ep56 -> Camels and Desert; zc_ep47 -> Elephants. `playlists.py --todo`: "every live video has its playlists recorded".
  * Build tasks: the 3:07 PM adventure build of Dec 14 FAILED (usage limit; za_ep57 was finished by the 7:23 PM build through unfinished_first); its Dec 13 run succeeded, so not two in a row. The other four last runs SUCCEEDED (8:43 AM, 1:17 PM, 7:23 PM of Dec 14; 1:47 AM of Dec 15). Gizmo's 9:37 PM run succeeded. The Sing With Milo task stays switched off (not approved); zm_ep01 still "in_production", not uploadable.
  * Run notes za_ep56, za_ep57, zc_ep46, zc_ep47 folded (docs/IMPROVE.md, 2026-12-15 block). Notes added with review.py --improve: a word above a head sits clear of it in 9:16; an ocean theme first again (from the 48-hour views). Compilations: NOT built this run (none exists; no compilation tool exists in the repo; the first still waits to be built and shown to Noelson).
  * Empty long slots after this run: Dec 15 9:30 AM, 5:30 PM; Dec 16 3:30 PM; Dec 17 3:30, 5:30 PM; Dec 18 5:30 AM, 1:30, 3:30 PM; Dec 19 all but 5:30 AM; Dec 20 all five; Dec 21 all but 9:30 AM. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
- Run note Dec 16 (scheduled daily run, Wednesday; scheduled 6:31 AM, started 3:37 PM ET, about 9 hours late; session_014CFVfWsuoZjGM9qFdf26he):
  * Setup: the session held a full, non-sparse clone (24 GB .git); `git sparse-checkout set` with the light pattern took the worktree to 3.1 GB (34 GB free). `git pull --rebase` timed out at 2 min; `git fetch origin main` + rebase worked. review.py on a cartoon needs `cartoon/zintro.mp4` checked out (bookends.check crashes on an empty ffprobe without it). `upload_guard.py --audit`: 319 live, 0 failures at the start; 334 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 11): 375 subs, 395 qualified hours, 85K Shorts views; 17.4 h/day over the 7 days since the Dec 4 reading against 78.4 h/day needed to Jan 31 (docs/YPP_PROGRESS.md). Analytics 28 d (Nov 18 - Dec 15): 915.3 h, 333.1K views, +286 subs; 48-hour views 22,628; monthly audience 54.6K, 96% new. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Wednesday: no weekly or monthly review.
  * review.py run here on all 15 files: PASS each; all 15 contact sheets looked at (za_ep59: CAN'T SEE! across Milo's wing and beak with his crest cut at 1:34-1:38, looked at in a 9-frame sheet, left and logged; zc_ep48 Shorts 1 and 3: the iris transition's circle over the camel on the first tile, as its run note says; zc_ep48 Short 3: Milo touching the title band; zc_ep49 Short 3: HOLD ON TIGHT! low and Fern at the right edge; zc_ep49: THIN AND WET on a toe pad). Thumbnails seen only as the upload dialog's data: preview and its small picture.
  * Uploaded, 15 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file each time; custom thumbnail as a data: image before Next; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    zc_ep48 GKlZ1iSTeyE Dec 17 5:30 PM; za_ep60 bh7s3mjZCls Dec 18 5:30 AM; zc_ep49 CFtkaqBnPWk Dec 19 9:30 AM; zc_ep50 YkdL6Whsz44 Dec 19 5:30 PM (finished by the 1:17 PM build during this run); za_ep58 DTHO1uNdX8s Dec 20 5:30 AM (the first FLOW adventure); za_ep59 MAocGI1O8zI Dec 21 5:30 AM;
    Shorts zc_ep48_short1 TGWQ2fyDRIU Jan 5 7:30 AM, short2 onD13dzYHkU Jan 6 7:30 AM, short3 TbykhGUXblw Jan 7 7:30 AM; zc_ep49_short1 TLjG2WkCrak Jan 5 11:30 AM, short2 xRuc8J2zoQ0 Jan 6 11:30 AM, short3 LrLcko0pmWk Jan 7 11:30 AM; zc_ep50_short1 Oy3aUkBHqlo Jan 5 7:30 PM, short2 vNvUNLEo6Ok Jan 6 7:30 PM, short3 B3bTJogBAzQ Jan 7 7:30 PM.
    Count: 0 Zoo uploads in the 24 h before this run by the commit log; 15 this run. Studio never showed "Daily upload limit reached". The rec helper's autostash once conflicted on docs/REVIEW_LOG.md (another session's append): resolved by keeping both sides.
  * Playlists (bulk "Add to playlist", boxes read by DOM `.checked` / `.indeterminate` first, never a dash; toasts read): 9 Shorts -> Quick Animal Facts; 6 long -> Every Episode; za_ep58/59/60 -> Adventures; zc_ep48/49/50 -> Animal Facts; zc_ep48 -> Camels and Desert; za_ep60 -> Monkeys and Rainforest. `playlists.py --todo`: "every live video has its playlists recorded".
  * Build tasks: the 3:07 PM adventure build of Dec 16 FAILED (usage limit); the Dec 15 3:07 PM build left no commit (not confirmed as failed). 8:43 AM, 7:23 PM (Dec 15) and 1:47 AM succeeded; the 1:17 PM build was still running and finished zc_ep50 during this run. Gizmo's 9:37 PM run succeeded (gc_ep23 not uploaded by it: PC offline). The Sing With Milo task stays switched off (not approved); zm_ep01 still "in_production".
  * Run notes za_ep58, za_ep59, za_ep60, zc_ep48, zc_ep49 folded (docs/IMPROVE.md, 2026-12-16 block); zc_ep50's note not folded yet (finished during the run). Notes added with review.py --improve: Milo's crest inside the frame and words beside him in close shots; a savanna animal on the move next (from the 48-hour views). Compilations: NOT built (none exists; no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 17 3:30 PM; Dec 18 1:30, 3:30 PM; Dec 19 1:30, 3:30 PM; Dec 20 9:30 AM, 1:30, 3:30, 5:30 PM; Dec 21 1:30, 3:30, 5:30 PM; Dec 22 all five. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.

- Run note Dec 17, 6:31 AM (scheduled daily run, Thursday, started about 24 min late; session_014CFVfZJYhEF3Lr779pZvRx):
  * Setup: full (non-sparse) clone at /home/claude/animated-zoo-media, clean; `git pull --rebase` timed out at 2 min again, `git fetch origin main` was already up to date. `upload_guard.py --audit`: 334 live, 0 failures, 0 topic pairs at the start; 335 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name).
  * YPP (Earn, data as of Dec 12): 385 subs, 419 qualified hours, 88K Shorts views; 18.3 h/day over the 7 days since the Dec 5 reading against 79.6 h/day needed to Jan 31. DAY-30 MILESTONE (Dec 17: 1,400 h + 400 subs) NOT MET. Analytics 28 d (Nov 19 - Dec 16): 940.7 h, 342.0K views, +297 subs; 48-hour views 22,213; monthly audience 54.6K, 96% new. Not read: 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Thursday: no weekly or monthly review.
  * review.py on za_ep61: PASS; contact sheet and thumbnail (PEEKABOO!) looked at.
  * Uploaded, 1 (upload_guard OK TO UPLOAD, zlive [] with 30 rows read, fetched size equal to the local file, custom thumbnail as a data: image, made for kids, date and time read back by zread() and in a screenshot, Studio's confirmation read; recorded, committed, pushed): za_ep61 FCtfF4msgfQ Dec 18 1:30 PM. Count: 15 Zoo uploads in the 24 h before (Dec 16 4:16-4:39 PM); 16 after. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate`, none dashed; toasts read): za_ep61 -> Every Episode, Adventures. `playlists.py --todo`: every live video has its playlists recorded.
  * Build tasks: the 1:47 AM lesson build of Dec 17 FAILED (run errored; no claim left in the plans); its Dec 16 run succeeded. The 3:07 PM adventure build FAILED on Dec 16 (usage limit) and left no commit on Dec 15 (not confirmed as failed). 8:43 AM (Dec 16), 1:17 PM (Dec 16) and 7:23 PM (Dec 16, za_ep61) succeeded. Gizmo's 9:37 PM run succeeded. The Sing With Milo task stays switched off; zm_ep01 still "in_production".
  * Run notes zc_ep50 and za_ep61 folded (docs/IMPROVE.md, 2026-12-17 block). Notes added with review.py --improve: words clear of a small character's face in close shots; the animal moving toward its goal in the first 2 s (from the turtle lesson's 13% viewed in its first hours). Compilations: NOT built (no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 17 3:30 PM; Dec 18 3:30 PM; Dec 19 1:30, 3:30 PM; Dec 20 9:30 AM, 1:30, 3:30, 5:30 PM; Dec 21 1:30, 3:30, 5:30 PM; Dec 22 and 23 all five. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.

- Run note Dec 18, 6:31 AM (scheduled daily run, Friday, started about 24 min late; session_014CFVfUjF6uyzpUm3C515JF):
  * Setup: full (non-sparse) clone, clean; `git pull --rebase` timed out at 2 min again, `git fetch origin main` was current; every commit pushed with fetch + `rebase --autostash` + push. `upload_guard.py --audit`: 335 live, 0 failures at the start; 345 after. Studio in the built-in browser was signed in on The Animated Zoo.
  * GIZMO HOLD (CLAUDE.md, owner Dec 18 2:20 AM "Hold and rebuild"), done FIRST, before any upload: Studio switched to Gizmo Explains (drawer name and channel id read), each of the six old-style Shorts opened on its Details page (filename read), visibility Scheduled -> Private, Save, page reloaded and read "Visibility Private" for all six: gc_ep20_short3 pUZXLaP8hdU (was Dec 18 8:10 AM), gc_ep21_short2 AmDWZDD982o, gc_ep22_short1 R2MzgYdKd3s, gc_ep21_short3 SQRTRT3x80k, gc_ep22_short2 l-varyKs3AQ, gc_ep22_short3 40hUbSsxC80. Plan entries: status "hold_flow_rebuild", "visibility": "private". Studio switched back to The Animated Zoo (name read). The REBUILD (FLOW_REBUILD_SHORTS.md steps 2-5) is not done: it is the Gizmo build's work.
  * YPP (Earn, data as of Dec 13): 395 subs, 441 qualified hours, 91K Shorts views; 19.6 h/day over the 7 days since the Dec 6 reading against 80.9 h/day needed to Jan 31. Dashboard 28 d: 952.4 h, 346.9K views, +303 subs. Not read: Analytics tab, 48-hour views, per-video numbers; Command Center and docs/ANALYTICS.md not written. Friday: no weekly or monthly review.
  * review.py on all 10 files: PASS each; all 10 contact sheets and the 4 long thumbnails looked at (za_ep63: CAN'T SEE! on Milo's beak, as its run note says; zc_ep52 Short 3: Milo drawn inside Mango on the vine swing for a moment, logged). Shorts thumbnails seen only as the dialog's data: preview.
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; fetched size equal to the local file; custom thumbnail as a data: image; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep62 MVeWXUq7NiU Dec 18 3:30 PM; za_ep63 jzkkBRGiJK0 Dec 19 1:30 PM; zc_ep51 e62HsCshuvI Dec 21 5:30 PM; zc_ep52 Vn2jjcfykA4 Dec 20 9:30 AM (finished by the 1:47 AM build during this run);
    Shorts zc_ep51_short1 wiiJ2TTbO1E Jan 8 7:30 AM, short2 pY5QwWv1zFU Jan 9 7:30 AM, short3 bmcSRJCahtg Jan 10 7:30 AM; zc_ep52_short1 wV-NwTPsbzc Jan 8 11:30 AM, short2 Dc5oHjps_Us Jan 9 11:30 AM, short3 zOK0-kvjqoA Jan 10 11:30 AM.
    Count: 0 Zoo uploads in the 24 h before by the commit log; 10 this run. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate` first, none dashed; toasts read): 6 Shorts -> Quick Animal Facts; zc_ep51/52 -> Every Episode + Animal Facts; za_ep62/63 -> Every Episode + Adventures. `playlists.py --todo`: every live video has its playlists recorded.
  * Studio, learned: (1) row checkboxes tick only with a REAL click (a JS click on ytcp-checkbox-lit did nothing), and the rows move down about 63 px when the "N selected" bar appears after the first tick: read the positions again after the first click (one wrong row was ticked and unticked); `ytcp-checkbox-lit.checked` reads the state. (2) In the 1024-wide pane frame: date trigger (186,498), picker text (180,132), Schedule (922,685). (3) rec.py must write the plans with indent=1 (an indent=2 dump re-indented 16,000 lines once; restored in its own commit).
  * Build tasks: the 3:07 PM adventure build FAILED TWICE IN A ROW (Dec 16 and Dec 17, usage limit): Noelson told. 8:43 AM (Dec 17), 1:17 PM (Dec 17), 7:23 PM (Dec 17) succeeded; the 1:47 AM build (Dec 18) was still running and finished zc_ep52 during this run. Gizmo's 9:37 PM run succeeded. The Sing With Milo task stays switched off; zm_ep01 still "in_production".
  * Run notes za_ep62, za_ep63, zc_ep51 folded (docs/IMPROVE.md, 2026-12-18 block); zc_ep52's note not folded yet (finished during the run). Notes added with review.py --improve: a swing path clear of other characters in 9:16; ocean themes for lessons. Compilations: NOT built (no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 19 3:30 PM; Dec 20 1:30, 3:30, 5:30 PM; Dec 21 1:30, 3:30 PM; Dec 22 all five. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing deleted. CLAUDE.md: no line changed.

- Run note Dec 19, 6:31 AM (scheduled daily run, Saturday, started about 24 min late; session_014CFVfYmMDbeRt6PGSnHBMt):
  * Setup: the session's clone was a FULL clone again (22 GB .git, no partial filter) and the disk allowance was spent: `git pull --rebase` died with "no space left" and every command's output was lost. Nothing was unpushed (clean, up to date with origin), so the folder was deleted and the light clone of CARTOON_RUN.md "Setup" made again (3.2 GB .git). `upload_guard.py --audit`: 345 live, 0 failures at the start; 355 after. Studio in the built-in browser was signed in on The Animated Zoo.
  * YPP (Earn, data as of Dec 14): 408 subs, 458 qualified hours, 93K Shorts views; 19.9 h/day over the 7 days since the Dec 7 reading against 82.4 h/day needed to Jan 31 (docs/YPP_PROGRESS.md). Dashboard 28 d: 968.2 h, 352.3K views, +310 subs; 48-hour views 19,071. Not read: Analytics 7-day card, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Saturday: no weekly or monthly review.
  * review.py on all 10 files: PASS each; all 10 contact sheets looked at (za_ep65: one tile an almost white frame, the "too bright" shot; zc_ep53 Short 3: the iris transition's blue circle on one tile; zc_ep54 Short 2: Milo behind the title band, as its run note says). Thumbnails seen as the upload dialog's preview (BIG EARS!, PEEKABOO!, ROLL!, STICKS?, SOFT PAWS!, COOL DEN!, COZY FUR!, SO MESSY!, SPLASH!, SNOW TOWEL!).
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file; custom thumbnail as a data: image; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep65 Zjugx8cdOzU Dec 19 3:30 PM; zc_ep53 fxX4lPDTPY0 Dec 20 5:30 PM; za_ep64 _mMCcCynY9M Dec 22 5:30 AM; zc_ep54 m8rDaQ6LoK0 Dec 22 9:30 AM;
    Shorts zc_ep53_short1 oUTmA5CIL_8 Jan 8 7:30 PM, short2 qFh8lawIP6k Jan 9 7:30 PM, short3 YvNzBuUZKAQ Jan 10 7:30 PM; zc_ep54_short1 DPM3f1vbqwk Jan 11 7:30 AM, short2 6NSqtHC_bpw Jan 12 7:30 AM, short3 jJlntxlXFDg Jan 13 7:30 AM.
    Count: the guard counted 5 (then 4) in the 24 h before; 10 this run. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate` first, none dashed; toasts read): 6 Shorts -> Quick Animal Facts; zc_ep53/54 -> Every Episode + Animal Facts; za_ep64/65 -> Every Episode + Adventures; za_ep65 -> Camels and Desert. `playlists.py --todo`: every live video has its playlists recorded.
  * Studio, learned: (1) in this pane the javascript tool's getBoundingClientRect y for content-list checkboxes reads about 23 px LOWER than the screenshot frame (row 1 at 345 in JS, 320 in the screenshot): click rows from a screenshot. (2) the helpers' coordinates are CSS pixels in the 1024 frame (date trigger 186,498, Schedule 923,686, picker text 180,132) and matched every time. (3) today's date in the picker is picked by clicking the day, other days by typing.
  * Build tasks: the 7:23 PM adventure build of Dec 18 FAILED (run errored after 30 min); its Dec 17 run succeeded, so not two in a row. 8:43 AM, 1:17 PM, 3:07 PM (Dec 18) and 1:47 AM (Dec 19) succeeded. The Sing With Milo task stays switched off; zm_ep01 still "in_production". (Gizmo's 9:37 PM run of Dec 18 also errored; not this run's channel.)
  * Run notes za_ep64, za_ep65, zc_ep53, zc_ep54 folded (docs/IMPROVE.md, 2026-12-19 block). Notes added: a "too bright" moment stays readable (no near-white frame); open an adventure on the animal itself on the move (from today's 5:30 AM adventure: 4 views in its first 2 h). Compilations: NOT built (no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 20 1:30, 3:30 PM; Dec 21 1:30, 3:30 PM; Dec 22 1:30, 3:30, 5:30 PM; Dec 23 all five. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.

- Run note Dec 20, 6:31 AM (scheduled daily run, Sunday, started about 26 min late; session_014CFVfYQDUoXaUaH8u9FDmK):
  * Setup: the session's clone was again a full (non-sparse) clone, clean, 16 GB free; `git pull --rebase` timed out at 2 min, `git fetch origin main` was current. Every commit pushed with fetch + `rebase --autostash` + push. `upload_guard.py --audit`: 355 live, 0 failures at the start; 365 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 15): 416 subs, 477 qualified hours, 95K Shorts views; 19.8 h/day over the 6 days since the Dec 9 reading against 83.9 h/day needed to Jan 31 (docs/YPP_PROGRESS.md). Dashboard 28 d: 980.1 h, 356.3K views, +314 subs. Not read: Analytics tab, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Sunday: no weekly or monthly review.
  * review.py on all 10 files: PASS each; all 10 contact sheets looked at (zc_ep56 Shorts: the iris transition's blue disc on one tile, Mama tapir at the left edge, as its run note says). Thumbnails seen as the upload dialog's preview (PEEK!, A STAR?, WIGGLE!, ECHO!, SO SPOTTY!, SNORKEL!, SEEDS!, SO COZY!, ZOOM!, YUM!).
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; Shorts from the Shorts list, long videos from the Videos list; fetched size equal to the local file; custom thumbnail as a data: image; made for kids; hashtag line read at the end of the filled description; date and time read back by zread() before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep66 LnuHKpXz-QU Dec 21 1:30 PM; za_ep67 Vz9wFNOxHGI Dec 22 1:30 PM; zc_ep56 o_NqKqmRR7E Dec 22 5:30 PM; zc_ep55 fkBuBV-1B2c Dec 23 9:30 AM;
    Shorts zc_ep56_short1 cYHAiSisCK8 Jan 11 7:30 PM, short2 _djUKvZSdrY Jan 12 7:30 PM, short3 Oix2h8ict0o Jan 13 7:30 PM; zc_ep55_short1 Sktm5vTOI40 Jan 11 11:30 AM, short2 Y1WMw6QBm5U Jan 12 11:30 AM, short3 sv5hG4BxJgQ Jan 13 11:30 AM.
    Count: 10 Zoo uploads in the commit log's 24 h before (Dec 19 7:16-7:25 AM, past 24 h by the first upload) plus 4 Gizmo; 10 this run. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate` first, none dashed in the dialog; toasts read): 6 Shorts -> Quick Animal Facts; zc_ep55/56 -> Every Episode + Animal Facts; za_ep66/67 -> Every Episode + Adventures; za_ep66 -> Monkeys and Rainforest. `playlists.py --todo`: every live video has its playlists recorded.
  * Studio, learned: (1) the date picker opened on Dec 21 by default; za_ep66 (Dec 21) needed only the time. (2) the "N selected" bar's X at (969, 215/284) can land on the Views column header when the bar has already closed after a Save and re-sort the list by views: read the rows again (or click Date) before ticking. (3) After a bulk-playlist Save the selection clears by itself.
  * Build tasks: the 3:07 PM adventure build of Dec 19 FAILED (usage limit; za_ep67 was taken over and finished by the 7:23 PM build); its Dec 18 run succeeded, so not two in a row. 8:43 AM, 1:17 PM, 7:23 PM (Dec 19) and 1:47 AM (Dec 20) succeeded. The Sing With Milo task stays switched off; zm_ep01 still "in_production".
  * Run notes za_ep66, za_ep67, zc_ep55, zc_ep56 folded (docs/IMPROVE.md, 2026-12-20 block). Notes added with review.py --improve: a big animal's whole body inside the 9:16 frame through a walk into water; the title's animal big and moving in the first frame of a 5:30 AM adventure (Dec 19 and 20 5:30 AM adventures: 4 and 3 views in their first 2 h). Compilations: NOT built (no compilation tool exists in the repo).
  * Empty long slots after this run: Dec 20 1:30, 3:30 PM; Dec 21 3:30 PM; Dec 22 3:30 PM; Dec 23 5:30 AM, 1:30, 3:30, 5:30 PM; Dec 24 all five. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.

- Run note Dec 21, 6:31 AM (scheduled daily run, Monday, started about 13 min late; session_014CFVfWbUqiENJ72tQsHfiy):
  * Setup: the session's clone was again a full (non-sparse) clone, clean, 14 GB free, equal to origin/main (`git pull --rebase` timed out at 2 min, `git ls-remote` showed the same commit). `upload_guard.py --audit`: 365 live before, 375 after, 0 failures. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 16): 420 subs, 495 qualified hours, 98K Shorts views; 19.6 h/day over the 7 days since the Dec 9 reading against 85.5 h/day needed to Jan 31 (docs/YPP_PROGRESS.md).
  * Monday weekly review written (docs/REVIEW_WEEKLY.md, week Dec 14-20): 208.9 h, 67,893 views (watch time -20% on the week before). NEW: the traffic-source table (dimension=TRAFFIC_SOURCE_TYPE) and the retention curves are read: on /video/<id>/analytics/tab-overview/period-default the last `svg path.line-series` with 100 points is the curve, the y ticks give the scale. Lessons lead adventures on seconds per view for the second week (47.0 vs 42.6); the 3:30 PM slot was NOT moved: it needs the 3:07 PM adventure build turned into a lesson build, which this run does not do by itself (told Noelson). zc_ep46 retitled "How Does a Hummingbird Hover?" -> "How Can a Hummingbird Stop in the Air?" (CTR 1.7% on 9.8K impressions), saved and read back after a reload; plan entry keeps previous_titles. Not read: traffic sources per video, retention of the other videos; Command Center and docs/ANALYTICS.md not written.
  * review.py on all 10 files: PASS each; all 10 contact sheets looked at (zc_ep57 Short 1: the iris transition's disc fills the first tile; zc_ep57 Short 3: WAIT! touches Milo's crest; zc_ep57: Ollie's arm over the door stone). Thumbnails seen as the upload dialog's preview (SPLASH!, SQUISH!, SO SOFT!, POINTY!, NO BONES!, SUCKERS!, WHOOSH!, SO POINTY!, SPLAT!, DIG!).
  * Uploaded, 10 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; the six Shorts' titles read against the newest 30 rows of the Shorts list once, before the first of them; fetched size equal to the local file; custom thumbnail as a data: image; made for kids; hashtag line read at the end of the filled description; date and time read back before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep68 EPiZIJ8GS0c Dec 23 5:30 AM; zc_ep57 31cgsP40ATE Dec 23 5:30 PM; za_ep69 giuUNP3BYjU Dec 24 5:30 AM; zc_ep58 ukEL3smoqXA Dec 24 9:30 AM;
    Shorts zc_ep57_short1 T2yHqMiI_as Jan 14 7:30 AM, short2 nlzY-tQzknU Jan 15 7:30 AM, short3 g8ixhWaBvEU Jan 16 7:30 AM; zc_ep58_short1 UWdfsTLuLVE Jan 14 11:30 AM, short2 2_nllnOobNI Jan 15 11:30 AM, short3 ed_qJiZdjqM Jan 16 11:30 AM. All four long videos read "Scheduled" on the content list afterwards.
    Count: the guard counted 10 in the 24 h before; 10 this run. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate` first, none dashed): 6 Shorts -> Quick Animal Facts; zc_ep57/58 -> Every Episode + Animal Facts; za_ep68/69 -> Every Episode + Adventures. No toast was caught on a screenshot; the Playlists page read "Dec 21, 2026" as last update on all four, Adventures 69 = the plans' 69. `playlists.py --todo`: every live video has its playlists recorded. OPEN: Studio's counts are above the plans' on three playlists (Every Episode 166 vs 152 + 8 old ones, Animal Facts 58 vs 57, Quick Animal Facts 216 vs 189); not looked into (private copies, old Shorts or doubles).
  * Studio, learned: (1) one browser_batch can do a whole upload: start zup in the page (`window.__last`), wait 38-40 s, a small screenshot, date, time, a JS step that THROWS when date, time or button are not the expected ones (the batch stops there), then Schedule and zdone(). (2) Right after zsched the dialog can still be invisible (trig reads [0,0], the click on the date does nothing): take a screenshot first, it wakes the page. (3) The time text holds a narrow no-break space: compare with `\s+` replaced. (4) A title save by a focused Enter does nothing in a background tab: front the tab and click Save. (5) The Playlists page is /channel/<id>/content/playlists.
  * COMPILATIONS: the first one is built (co_ep01 "Who Lives in the Big Blue Sea? 8 Ocean Stories with Milo", 42 min 31 s, 4K AV1, 616 MB): new tool `studio/compile2d.py`, new opening and 7 bridges (`episodes/co_ep01.py`), how-to in docs/COMPILATIONS.md. Plan entry "hold_review", no date: a new format, Noelson watches it first. NOT in the repo (over GitHub's 100 MB; rebuilt from the recipe). Checked: every frame count, one frame on each side of all 24 joins, 4K, main intro at both ends, loudness -15.7 LUFS, no step or silence at a join. review.py PASS, contact sheet looked at; a 720p copy and the thumbnail sent to Noelson in the session. Not checked: nobody has listened to it; listen.py ran out of memory on 42 minutes; true peak -0.5 dB (the episodes: -1.3).
  * Build tasks: the 3:07 PM adventure build FAILED TWO DAYS IN A ROW (Dec 19 and Dec 20, both "usage limit reached"): told Noelson. 8:43 AM, 1:17 PM, 7:23 PM (Dec 20) and 1:47 AM (Dec 21) succeeded. The Sing With Milo task stays switched off; zm_ep01 still "in_production". (Gizmo's 9:37 PM run of Dec 20 ended as "repository setup failed" in the task list, but its commits show gc_ep27 built and scheduled; not this run's channel.)
  * Run notes za_ep68, za_ep69, zc_ep57, zc_ep58 folded (docs/IMPROVE.md, 2026-12-21 block). Notes added: hook on the animal itself, not on its hiding place (retention curves); no push-in under 1780 wide with Milo high in the frame.
  * Empty long slots after this run: Dec 21 3:30 PM; Dec 22 3:30 PM; Dec 23 1:30, 3:30 PM; Dec 24 1:30, 3:30, 5:30 PM; Dec 25 on all. Nothing is to_upload now. The adventure themes in docs/cartoon/build_plan.py are used up: the next adventure build writes five new ones first (its own rule).
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
  * COMPILATIONS APPROVED (Noelson, Dec 21 2026 about 8:05 PM ET, after watching the 720p copy of co_ep01: "wqtched and aproved"). The format is approved: co_ep01 goes on Dec 25 5:30 AM, and the daily run builds the next ones every 2 days by docs/COMPILATIONS.md (5:30 AM slot on its day).
  * co_ep01 UPLOADED the same evening: JCPwFtakp8g, scheduled Dec 25 2026 5:30 AM (Studio's confirmation read; upload_guard OK TO UPLOAD and zlive [] with 30 rows first; joined file size equal to the local file; custom thumbnail SPLASH PARTY! as a data: image; made for kids). Playlist: Every Episode (toast "Added to Milo's Zoo - Every Episode!"). The 4K file came from 7 pieces on the branch upload/co_ep01 (never merge; it can be deleted once the video is public). Not checked: Studio's 4K processing had not finished when the run ended.

- Run note Dec 22, 6:31 AM (scheduled daily run, Tuesday, started about 20 min late; session_014CFVfUSqY2p17PqYbQCFGk):
  * Setup: the session's folder was again a full shallow clone (25 GB .git); `git pull --rebase` timed out. It was clean and equal to origin, but the safety check refused deleting the working folder, so a NEW light clone was made at /home/claude/zoo and all work was done there (disk 4.7 GB free at the start; the out/ folders of other episodes were left out of the sparse checkout to make room). `upload_guard.py --audit`: 376 live, 0 failures at the start; 387 after. Studio in the built-in browser was signed in on The Animated Zoo (zup read the name before every upload).
  * YPP (Earn, data as of Dec 17): 427 subs, 511 qualified hours, 100K Shorts views; 19.3 h/day over the 7 days since the Dec 10 reading against 87.2 h/day needed to Jan 31 (docs/YPP_PROGRESS.md). Day-30 milestone (1,400 h + 400 subs) missed on hours. Not read: Dashboard, Analytics tab, per-video impressions/CTR/retention; Command Center and docs/ANALYTICS.md not written. Tuesday: no weekly or monthly review.
  * review.py PASS on all 11 files, all 11 contact sheets looked at (zc_ep59 Shorts 2 and 3 and zc_ep60 Shorts 2 and 3: the iris disc on one tile; zc_ep60 Short 3: the owl behind the title band, the owl cut at the right edge). Thumbnails seen as the dialog's data: image.
  * Uploaded, 11 (upload_guard OK TO UPLOAD and zlive [] with 30 rows read for each; fetched size equal to the local file; custom thumbnail as a data: image; made for kids; hashtag line read at the end of the filled description; date and time read back before Schedule; Studio's confirmation read; recorded, committed and pushed one by one):
    za_ep70 cacnZrE2qwE Dec 23 1:30 PM; za_ep71 w_CsYouaMgQ Dec 24 1:30 PM; zc_ep59 s8TDxUJ8chs Dec 24 5:30 PM; zc_ep60 cI4i5189RBA Dec 25 9:30 AM (finished by the 1:47 AM build during this run); co_ep02 dRt_DB6vJm0 Dec 27 5:30 AM;
    Shorts zc_ep59_short1 AW4gVOaRZuk Jan 14 7:30 PM, short2 TLxEyYObtA0 Jan 15 7:30 PM, short3 GVU0gbQW4S0 Jan 16 7:30 PM; zc_ep60_short1 acBbUPd6Ze4 Jan 17 7:30 AM, short2 oP-cLwqmLvc Jan 18 7:30 AM, short3 KpQc67g0GtE Jan 19 7:30 AM.
    Count: the guard counted 7 in the 24 h before co_ep02; 11 this run. No "Daily upload limit reached".
  * Playlists (bulk "Add to playlist", boxes read by `.checked` / `.indeterminate` first, none dashed; toasts "Playlists edited" / "Playlist edited" read): 6 Shorts -> Quick Animal Facts; zc_ep59, zc_ep60 -> Every Episode + Animal Facts; za_ep70/71 -> Every Episode + Adventures; co_ep02 -> Every Episode. `playlists.py --todo`: every live video has its playlists recorded.
  * COMPILATION co_ep02 built and uploaded (approved format): "Who Plays in the Cold, White Snow? 8 Snow Stories with Milo", 43:01, snow theme: za_ep25, za_ep39, zc_ep15, za_ep51, zc_ep18, za_ep34, zc_ep31, za_ep59 (the first choice za_ep10/11/14 is not on main). New opening + 7 bridges (studio/cartoon/episodes/co_ep02.py; stills of every shot looked at in 3 rounds: Tumble cut at the frame edge and two words cut by the push-in, fixed). Checks: 61,951 frames = expected, 4K, MARK yes, BOOKENDS yes, -15.8 LUFS, no silence over 1.5 s, 4 frames at each of the 24 joins looked at (no frame of a wrong shot; the episodes' own iris discs at their intro cuts), review.py PASS, contact sheet and thumbnail WINTER FUN! looked at. Pieces: branch upload/co_ep02 (commit 0a337a5f, never merge; can go once the video is public). listen.py could not run on the 43-min file (killed for memory): it was NOT run; ffmpeg's loudness and silence reads were used instead.
  * Build tasks: the 3:07 PM adventure build FAILED THREE DAYS IN A ROW (Dec 19, 20, 21; "usage limit reached"); it is the only Zoo build set to the model claude-fable-5-2. Noelson told. 8:43 AM, 1:17 PM, 7:23 PM (Dec 21) succeeded; the 1:47 AM build (Dec 22) finished zc_ep60 during this run. The Sing With Milo task stays switched off; zm_ep01 still "in_production".
  * Run notes za_ep70, za_ep71, zc_ep59, zc_ep60 folded (docs/IMPROVE.md, two 2026-12-22 blocks). Notes added with review.py --improve: the iris disc on every Short sheet; pair an unfamiliar animal with a familiar one (Dec 20: sloth 145 views vs fennec fox 18).
  * Empty long slots after this run: Dec 22, 23, 24 3:30 PM; Dec 25 1:30, 3:30, 5:30 PM; Dec 26 all five; Dec 27 all but 5:30 AM. Nothing is to_upload now.
  * 3D: nothing built, finished or uploaded. Nothing set Private, replaced or deleted. CLAUDE.md: no line changed.
