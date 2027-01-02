# Cartoon run: one episode from draft to scheduled (for a scheduled, unattended session)

Rules: `CLAUDE.md` (every line applies). Engine notes: `PLAYBOOK.md`, section "Cartoon" (search "kit.py", "stills.sh", "Studio upload"). Decide and act; nobody answers questions at night.
Never: passwords, purchases, new accounts or terms, deleting a video, CAPTCHAs, "Publish" (always Schedule). Stop all Studio work by 6:15 AM ET: the daily run uses the same browser at 6:31 AM.

## STOP: no sung or hummed voice (owner, Nov 17 8:25 PM)
Milo's sung line in za_ep02 "sounds robotic". From now on no cartoon shot has a voice synthesized onto notes: no lyrics in a `sing` line, no `"hum": True`. A song moment = one ordinary spoken shot where the character SAYS the rhyme, then one `sing` shot where only instruments play the tune: `{"text": "~ ~ ~ ~", "notes": "C4:1 E4:1 G4:1 D4:2"}` (one `~` per note group; bpm 96, chords in C), words on screen with numeric times (`("words", 0.4, ...)` style cues, not `w:`), nobody's mouth moving. The models za_ep01.py, za_ep02.py and zc_ep01.py are fixed (Nov 17 11 PM): their `SING_*` and `HUM_*` lines are the pattern. A tune's notes over a chord are that chord's notes or a whole step from them (E over the F bar clashed). Run `python3 ../listen/listen.py --episode <id>` BEFORE rendering: no click, no CLASH line inside a tune shot (the bed's own E over F every 10 s is the 3D lessons' bed, logged in docs/IMPROVE.md). A build that already wrote a sung or hummed line changes it before its plan check and never renders it.

## VIRAL PACKAGING: every new 2D lesson, adventure and Short (owner approved Nov 20 2026, 10:37 AM: "implement the changes proposed to make those videos viral starting today")
Evidence: `drafts/growth_test_2026-11/01_audit.md` (lessons lose 61-68% of viewers in the first 10 s; every lesson so far opened with a greeting).
1. **Cold open.** Shot 1 shows the episode's promise (the mystery, the problem, the example) from the first frame, and the first spoken line asks
   or shows the title's question within 0-3 s. Never open on "Hi, friends! I'm Milo..." or a channel greeting. Milo says his name AFTER the hook
   (around 0:08-0:12), once. The story's first turn (the first obstacle, the first surprise) is on screen by 0:20.
2. **Title.** The promise in the first 40 characters, as the question a child would ask ("Whose Feet Are These?", "Why Do Camels Have Humps?");
   a series name last if there is one ("Guess With Milo"); no "for Kids!" filler, no "5 Fun Facts", under 60 characters, no '<' '>' and no "AI".
3. **Thumbnail.** ONE big object (the mystery or the animal doing the action) filling about half the frame, high-contrast background,
   Milo only where he adds meaning (looking, pointing, guessing), 1-2 words (3 at most), none of the title's words (`thumb.py`). It shows the
   same picture as the first shot, so the click leads straight to what was promised. Check it at 168x94 px.
4. **Answering room (the end quiz only, since Dec 14 2026: see FLOW).** Each quiz question is followed by 4 s of thinking time with the
   answer signs on screen. Inside the story nothing stops for the viewer. No sound effect on a spoken word; the music bed ducked under every line.
5. **Each Short** opens on its own mystery (the part's first shot), never on a greeting.

## FLOW: one flowing story, one random quiz at the end (owner, Dec 14 2026 9:33 PM: "Change the animated zoo episodes to be more fluid and ask just a random quiz at the end right now it feels repetitive we need better story telling change all automations updated to that")
Why: every lesson had become the same loop (fact, "Hmm." question, two signs, 4 s of dots, copy-me action, "Say it with me", quick check):
zc_ep46 had 17 answer-sign stops and 10 "Hmm." lines, za_ep57 had 11 sign stops; zc_ep40-46 all repeat "Say it with me" three times.
From za_ep58 (adventures) and zc_ep47 (lessons and Guess With Milo) on, the plan check (`toon.py --plan`, `flow_gate`) holds every episode to this:
1. **One story, told without stopping.** A lesson is a story too: Milo goes WITH the animal through a moment of its life (a morning, a
   problem, a trip), and each fact is what happens in it ("the hummingbird tips into the flower and drinks" + the nectar drawn), not a fact
   read and then asked about. No answer signs, no thinking-time dots, no pause over 1.5 s inside the story (songs excepted).
2. **Storytelling.** Someone wants something in the first 20 s; every scene ends with what causes the next one ("but..." / "so..." between
   scenes, never "and then"); each obstacle is a different KIND of problem (too far, too small, too dark; not three times the same wall);
   the friends find the answer with what the animal can really do (the facts); a small callback at the end to the first scene; one feeling
   per scene (curious, surprised, proud, cosy). Dialogue between characters, not narration over a still picture: two voices in most scenes.
3. **Fluid picture.** Motion carries across the cut (an actor still walking or flying when the next shot opens, the camera pushing in the
   same direction), `trans` varied by the story (iris into a new place, a cut on action within a place), no shot that starts frozen. Every
   word in sync, each fact shown on screen as it is said.
4. **No formula lines.** None of "Say it with me", "Can you guess", "Let's find out", "Let's count", more than one "Hmm."; no line said twice;
   at most 2 lines of 4+ words copied from the 8 episodes before it (the check reads their timing files in `out/`).
5. **The quiz, once, at the end.** Right before the like-and-subscribe goodbye (at most two shots between): Milo says something like "Quiz
   time! What do you remember?" and asks 2 or 3 questions drawn by `quiz.pick(EP["id"], BANK)` from a bank of 4-6 questions about what the
   episode SHOWED (`studio/cartoon/quiz.py` has the template). Each: the signs (`("signs", "w:<last word>", options, correct, "wait:2.0")`),
   `pause=3.2`, `beat="quiz"`, `part=0` (never in a Short), the animal or the example back on screen at the reveal. The right sign is on a
   random side (the draw makes sure it is not the same every time). Look at every reveal frame as before.
6. **Shorts.** Each lesson part is still cut whole into a Short of 85-95 s: a part is a chapter of the story with its own small turn and ending
   line, so it stands alone without a quiz.
Episodes built before keep their file and their old rules (a fix re-render does not rewrite them). Gizmo Explains follows FLOW from gc_ep23 on (owner, Dec 14 2026 9:55 PM: "Do the same for gizmo explains channel"): Gizmo and Pal in place of Milo and the animal, no like-and-subscribe line.

## MAIN INTRO in every new long 2D episode (owner, Nov 20 2026 12:44 PM: "create a main intro for the animated zoo that will be repeated on every episode ... just for future ones")
`studio/cartoon/intro.py` (made richer on the owner's ask, Nov 20 12:56 PM: "more sophisticated with more details and effects"): the same four shots
every time (about 15 s), a cut on each bar line. MUSIC (owner, Nov 20 3:52 PM: "now it sounds like artificial music"): one continuous score
on RECORDED instruments (`studio/cartoon/score_intro.py` -> `studio/sing/sf2render.py`, GeneralUser GS SoundFont, licence free for commercial
music): flute + bells carry the tune (C E G C | D B G B D | A C F C E D C D C), nylon guitar, pizzicato, acoustic bass, strings, light kit with
tambourine and shaker; every picture hit has its own instrument (pops = marimba, swoops = harp, letters = xylophone run, ZOO = brass + low piano +
kick, ding = tubular bell, confetti = celesta, ears = wood blocks), no synthetic sound effects; each group has its own room, EQ, compression,
then a master. The tune shots keep `sing` for their timing with `"mute": True`; the first shot carries `score` / `score_shots` (toon.mix_parts
mixes it, dips it under Milo's line and holds the lesson bed back). Real mallets, timpani, toms, crash and brass have overtones listen.py reads as
clashes: check `listen.py --episode` after every change (rounds 1-11 on Nov 20 removed each one; the reasons are in the comments).
PICTURE (round 3, owner Nov 20 4:20 PM: "improve on that animation, bring more items to make a viral entry"; the music was approved as it is
and was not touched): the WHOLE cast is in the intro: Milo, Tumble, Mango, Sandy, Tula, Poppy, Clover, Hazel.
1. the sky: a smiling sun that blinks and winks, turning rays, clouds, far birds, a hot-air balloon; Milo flies across with a sparkle trail and
does a roll; the camera glides down. 2. the gate: the seven friends pop up one per half beat in puffs of stars and hop to the beat, Tumble
lifts his trunk, Mango throws his arms out, Sandy nods, flowers pop up, bunting / balloons / bubbles / butterflies, Milo swoops in and lands on
the arch, a star grows out of the gate and fills the picture (the wipe into the logo, on the cymbal roll). 3. the logo, out of the flash:
turning sunburst, badge with a spinning star and light rings, THE, rainbow ANIMATED letter by letter, ZOO slams in and its O's bounce, a
rainbow draws on behind, six fireworks, confetti, a shine along the letters, Milo flies in with a roll and lands on the badge, the friends pop
up along the bottom and hop, the letters do a wave. 4. Milo says "The Animated Zoo!" and each word of the logo lights up and jumps as he says
it (the shot has `nocap`: the logo is the caption); on the last chord everyone jumps, trunk and arms go up, Milo flips, fireworks, confetti.
Never in a 9:16 Short, so it has no 9:16 framing. Rules the stills taught (Nov 20):
  - nothing is drawn behind the logo's letters (the bear ears behind ZOO looked like "3 dots" to the owner);
  - props are drawn IN FRONT of the actors: anything that drifts (confetti, confetti rain, bubbles, far birds, the sun, clouds) is drawn in the
    backdrop instead (`bg_intro` / `bg_logo`), so it never crosses a face (a confetti piece sat on Milo's eye in the last frame);
  - the friends' places come from the rigs' measured outlines (comment at INTRO_STAGES): no friend stands inside another, none at the frame edge;
  - a run along a word (`stagger`) with a return puts `repeat` / `yoyo` INSIDE the stagger object; at the top level GSAP plays the whole run and
    then runs it backwards, so the letters came down late and in reverse order;
  - Mango's arms straight up (160) hide behind his head: out and up is 105;
  - a `fromTo` draws its start state from the first frame: a burst that must stay unseen until its moment sits in a hidden wrapper.
- AT THE BEGINNING AND AT THE END (owner, Nov 20 4:50 PM: "let's include that at the end of every long version new video we upload in 2D and 3D
  as well"; 4:51 PM: "at the beginning and at the end"). In the episode file: `from intro import INTRO_STAGES, intro_shots`,
  `STAGES = {..., **INTRO_STAGES}` before `Kit(STAGES)`, and `*intro_shots()` TWICE in SHOTS: RIGHT AFTER the hook shots (the episode still
  opens on its promise; the intro starts inside the first 30 s; the shot after it gets `trans="iris"`) and again as the LAST four shots, after
  the goodbye (the video ends on the logo with the whole cast). It replaces the old "Welcome to The Animated Zoo, friends!" gate shot.
- The plan check (`toon.py <id> --plan`) fails an episode that has it in one place only, or not last, and counts the length without it: the
  episode's own content is 300 s or more, the whole file 390 s or less (the two intros are about 30 s). `plan["main_intro"]` shows where they are.
  Episodes that were live before it existed (toon.PRE_INTRO: za_ep01-08, zc_ep01-10) keep their file: a fix re-render stays without it.
- The gate before upload: `review.py` fails a new long video (cartoon lesson, adventure, 3D song) whose file does not carry it at both ends
  (`python3 studio/bookends.py check <file>` looks for the logo card in the first 75 s and at the very end).
- Not in the Shorts (the intro shots carry no `part`, so `--short` leaves them out). Not on Gizmo Explains (it has its own intro in every new long video since Nov 21 12:18 PM: `intro_gizmo.py`, docs/GIZMO_RUN.md). The four song channels have their own since Jan 1 2027: `intro_<truck|bloop|fruity|moon>.py`, docs/KIDS_SONGS_RUN.md.
- Preview alone: `python3 toon.py zintro`. Never edit the intro inside one episode: change `intro.py`, so every episode keeps the same intro.

## Guess With Milo (2D series, owner Nov 20 2026: "Guess With Milo should be always 2d not 3d; 3d is only for viral songs")
A Guess With Milo episode is a `cartoon_lesson` (5:00-6:30, three parts of 83-90 s, three Shorts) with this shape:
- Cold open on ONE mystery clue (a footprint, two ears in the grass, a wobbling egg). The first line asks "Who ...?". The words "Guess With Milo" are said once after the hook.
- Since Dec 14 2026 (FLOW, zc_ep47 on): each part is a chapter of one search: Milo and a friend follow the clue through a place, other clues
  appear as they go (the sound, the shadow, the food left behind), and the animal shows itself by DOING the thing the clue came from; the
  fact is what it does, shown as it is said. No signs and no thinking pauses inside the parts.
- The end quiz (2-3 questions drawn by quiz.pick, e.g. "Whose footprint was the round one?"), then the closing picture names the next Guess With Milo.
- Title "Whose/Who ... ? Guess With Milo"; Shorts' title band "WHOSE" / "FOOT?" style (two lines, at most 15 and 10 letters).
- The titles are queued in `docs/cartoon/build_plan.py` (theme "guess"), so `upload_guard.py --next lesson` hands them out first.
- It is the approved 2D fact-lesson format with a new opening and series name, so it posts like any cartoon lesson. Send the owner the first
  finished episode's file and link in the run report.

## Setup (fresh session)
**MAIN RESTARTED LEAN (Nov 27 2026, owner's yes 2:27 PM):** main now starts at a commit of Nov 21 and holds no video files except cartoon/zintro.mp4 and cartoon/gzintro.mp4 (about 1 GB instead of 18 GB). Every older commit and every video file of the repo is on the branch `archive/main-2026-11-27` (commit 594d9553); to get one back: `git fetch origin archive/main-2026-11-27 && git checkout FETCH_HEAD -- <path>`. Never merge that branch into main. New finished videos are still committed so the upload can read them at a pushed SHA.

**FINISHED VIDEOS MOVED OFF MAIN (Jan 1 2027):** the runs of Dec 24 stopped before they began, because the scheduler itself clones main whole and 28 GB did not fit in its 30 minutes. The 374 videos already uploaded to YouTube left main; all of them are on the branch `archive/main-2027-01-01`. To get one back for a compilation or a check (never commit it again):
```
git fetch --filter=blob:none --depth 1 origin archive/main-2027-01-01
mkdir -p cartoon && git show FETCH_HEAD:cartoon/<ep>.mp4 > cartoon/<ep>.mp4
```
Never merge that branch into main. Videos from before Nov 27 are on `archive/main-2026-11-27`.

**MAIN RESTARTED AGAIN WITHOUT ITS HISTORY (Jan 1 2027, owner's yes 7:59 PM):** the scheduler loads main with its whole history, so taking the videos off main was not enough: the 7:23 PM run still stopped after 30 minutes. Main is now one commit with the same files. The whole history up to `eae4c73b` is on the branch `archive/main-2027-01-02`; never merge it into main (older commits: fetch that branch and read its log).
In a clone made before the restart, commit your work and run exactly `git pull --rebase origin main` (no render or encode writing in the repo): only your own commits carry over. Never `git merge`, a plain `git rebase origin/main` or a forced push: they can bring the old history back. If it conflicts in files you did not touch, `git rebase --abort`, make a fresh light clone and copy your own files into it.

**CLONE LIGHT, NEVER A FULL CLONE** (Nov 27 2026: every scheduled run, builds and the daily run, ended "RUN_ERRORED" after about 10 minutes from Nov 23 to Nov 27, and nothing was built or uploaded. The repo had grown to 18.4 GB of committed videos (16.4 GB in the current tree): a full clone fills a session's disk. A light clone measured Nov 27: 26 s, about 2 GB with the checkout):
```
git clone --filter=blob:limit=2m --no-checkout https://github.com/noelsonoliveira53-prog/animated-zoo-media.git /home/claude/animated-zoo-media
cd /home/claude/animated-zoo-media
git sparse-checkout set --no-cone '/*' '!*.mp4' '!*.mov' '!*.webm' '!/packages/' '!/truck/' '!/moon/' '!/bloop/' '!/fruity/' '!/space/' '!/wild/'
git checkout main
```
- A video you need (to review it or to upload it from the PC) comes alone: `git sparse-checkout add '/cartoon/<file>.mp4'`. The browser upload reads the file from raw.githubusercontent.com at the pushed commit, so the uploading session needs no local copy of it except for review.py.
- A new video you made is committed with `git add --sparse <file>` (a plain `git add` refuses a path outside the sparse checkout).
- After a finished render delete `studio/cartoon/out/<id>/*_silent.mp4` and `studio/cartoon/out/<id>/proj_*/.hyperframes/artifacts/` (gigabytes each); keep 2 GB free.
`bash studio/zoo3d/setup.sh` (voice model), `which hyperframes` (else `npm i -g hyperframes@0.8.231`), `python3 -c "import pyworld, pocketsphinx, kokoro_onnx, soundfile, pedalboard, tinysoundfont"` (else pip install with `--break-system-packages`; tinysoundfont with `--no-deps`; setup.sh installs both since Nov 21).
HyperFrames refuses to start under 1 GB of free disk (`df -h .`). If needed: `git sparse-checkout set --no-cone '/*' '!/truck/' '!/moon/' '!/bloop/' '!/gizmo/' '!/fruity/' '!/space/' '!/wild/'` (they stay in git).
Renders and encodes: ONE at a time, started as a tracked background command, never `nohup ... &` (the render is cancelled when the launching call returns). No `git pull`, stash or rebase while one writes.

## GOODBYE: LIKE AND SUBSCRIBE (owner, Nov 27 2026 7:29 PM)
Every new long Zoo episode (za_ep17+, zc_ep17+) ends: the story's goodbye shot (without "Bye-bye"), then Milo alone saying `SUBSCRIBE_LINE` (`from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE`), then `*intro_shots()`:
```
S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
  words=[("w:Thank", "THANK YOU!", .8, .18, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
```
(the place needs Milo in STAGES; "zoo_eve" or "zoo" as in the lessons). The plan check fails a new episode without it. Not in Shorts, not on Gizmo, not in titles or descriptions. Look at its still like every other shot.

## Steps (all in `studio/cartoon/`)
1. `python3 toon.py <id> --plan` must exit 0 (300-390 s, no stretch over 6 s, 6 places, the story beats, every word placed, `sync`: all cuts on the half-beat, songs on a beat, no suspect word).
2. `./stills.sh <id> L <sheet.jpg> 8 300`: LOOK at one still of EVERY shot. Fix what the plan check cannot see (a character inside another, a word on a face or on the watermark, half a character at the edge, a prop that is not where the line says, a sign over a face). Stills again after each fix (`TAGS="tag a|tag b"` limits them).
3. Render: `python3 toon.py <id>` (4K, about 35 min for 5 minutes), then `toon.py --check4k`, `pace_check.py --max 8`, `../zoo3d/watermark.py check` and the mark's corner sheet, frames of the finished file (every answer reveal), `../listen/listen.py --episode <id>` and on the file (LOOK at its picture; it measures, it does not hear).
4. AV1: `ffmpeg -i out/<id>/<id>.mp4 -c:v libsvtav1 -preset 9 -b:v 2150k -svtav1-params tune=0 -g 240 -pix_fmt yuv420p10le -c:a copy -movflags +faststart ../../cartoon/<id>.mp4` (about 20 min). Thumbnail: `python3 thumb.py <id>` and look at it. `python3 ../zoo3d/review.py` gate on the final file (a PASS is not the look).
5. Upload (an adventure build that uploads itself; daily builds do NOT upload, see "The two daily builds"): `python3 ../upload_guard.py <plan file>` must say OK TO UPLOAD and `zlive("<title>")` on Studio's content list must give live = [] (never a second upload of a file, a title or a slot; a fix is `--replace <old id>`, then old one Private and renamed "OLD (replaced): <title>"). Count the last 24 hours first (`git log --since="24 hours ago" --format="%ad %s" --date=format:%H:%M | grep -i scheduled`; 20 is the allowance). Studio recipe: PLAYBOOK "Studio upload" + `studio/studio-upload2.js` (made for kids, custom thumbnail, the button must read "Schedule", list row reads "Scheduled").
6. Record: `studio/upload_plan_3d.json` (status, video_id), `docs/cartoon/status.json`, defects in `docs/IMPROVE.md`, a run note in `PLAYBOOK.md`; the video into its playlists (`python3 ../playlists.py <plan file>`, then `--done`; docs/PLAYLISTS.md); commit and push.
If a step cannot be finished: leave the entry un-uploaded, write exactly what was and was not done, commit, stop. Never upload a file whose stills or frames were not looked at.

## za_ep02 "Baby Elephant Tumble and the Big Muddy Puddle" (state: Nov 17, 3:05 PM ET)
- DONE: stills of every shot looked at and fixed, rendered in 4K, every check of steps 3 and 4 passed, scheduled for Nov 19 5:30 AM ET (GxNV3lIIkyA). Run note in PLAYBOOK.md, defects in docs/IMPROVE.md.
- Long renders on this machine: `tmux new-session -d -s render "python3 toon.py <id> > out/<id>/render.log 2>&1; echo EXIT \$? >> out/<id>/render.log"`, then read the log until EXIT 0 (a watched background command ends after 30 min; `--from/--to` fails with assertSwiftShader).
- Answer signs: reveal at least 1 s before the shot ends (pause 3.2 with "wait:2.0"), and look at the reveal frames of the finished file.
- Not built: a Short from it (its 9:16 cameras are not written), the closing "next adventure" picture.

## Several cartoon builds at the same time (Nov 17 evening: za_ep03 and the lessons zc_ep03, zc_ep04, zc_ep05, zc_ep06)
Each build is its own session with its own copy of the repo. So that their pushes do not collide:
- A build writes ONLY: `studio/cartoon/episodes/<id>.py`, a new art file `studio/cartoon/art_<id>.py` (register new places and kinds from there, the way `art3.py` does; never change how an existing character, prop or place is drawn), `studio/cartoon/out/<id>/` (timing files and logs), `cartoon/<id>*.mp4`, its thumbnails under `brand/zoo/`, its OWN entries in the two upload plans (already there as "in_production": change only those blocks), and its run note `docs/cartoon/runs/<id>.md` (what was done, what was not checked, defects found). Not PLAYBOOK.md, not docs/IMPROVE.md, not docs/cartoon/status.json: the daily run folds the run notes in.
- An engine bug that blocks the build (`toon.py`, `kit.py`, `thumb.py`): the smallest fix, described in the run note. Old episodes must still pass their plan check.
- Before pushing, with no render or encode running: `git pull --rebase origin main`, then push; on a conflict keep both sides.
- A lesson build does NOT upload. It leaves every finished and checked file with status "to_upload" (title, description, tags, thumb, thumb_text, seconds filled in); the 6:31 AM daily run schedules them soonest first as the 20-per-24-hours allowance frees.

## A fact lesson and its three Shorts
Model: `episodes/zc_ep02.py` (three parts with `part=1|2|3`, `SHORTS`, `THUMBS`, a 9:16 camera `pcam` on every shot, `pcam2` for wide views, the two-line title band) plus `"beat": True` in EP as in `episodes/za_ep02.py`.
- Lesson: at least 5:00, three parts written 83-90 s each so part + hook is a Short of 85-95 s; told as one flowing story (FLOW), on-screen examples of the exact thing, every word in sync; the end quiz (2-3 random questions, reveal at least 1 s before the shot ends) after part 3, part=0.
- Stills of EVERY shot twice: `./stills.sh <id> L sheet.jpg 8 300` (16:9) and `./stills.sh <id> 0|1|2 sheet.jpg 8 300` (9:16), again after each fix.
- Render the lesson (`python3 toon.py <id>`), then each Short (`python3 toon.py <id> --short 0`, then 1, then 2), one at a time. Every finished file: `--check4k` (3840x2160, Shorts 2160x3840), pace check, watermark check and corner sheet, frames looked at, listen.py, AV1 encode into `cartoon/`, its own thumbnail (`thumb.py`; 3 words at most, none of its title's words), review.py.

## The daily builds (owner, Nov 17 10:42 PM: continuous 2D production; Nov 18 11:00 PM: fill the empty slots. Nov 20 11:13 PM: 2D only, the 3D song's 3:30 PM slot becomes a third adventure slot. Scheduled tasks: cartoon lesson + 3 Shorts at 1:47 AM and 1:17 PM ET, cartoon adventure at 8:43 AM, 3:07 PM ("daily build, afternoon", trig_01BWFXZ2v2Ac4mT7YzGLgUmC, created Nov 20 11:41 PM; it runs on the model of the conversation that created it, Fable 5.2) and 7:23 PM ET; the other four on Opus 5.5. Builds may run at the same time: the claim commit in step 2 is what keeps two of them off one title or slot)
1. `git pull --rebase origin main`, then `python3 studio/upload_guard.py --next lesson` (or `adventure`): it prints the title, premise, facts to read today and thumbnail idea of a THEMES entry (`docs/cartoon/build_plan.py`) that has no plan entry, the next free id (`zc_epNN` / `za_epNN`) and its slots (lesson 9:30 AM or 5:30 PM, adventure 5:30 AM, 1:30 PM or 3:30 PM, three Short slots 7:30 AM / 11:30 AM / 7:30 PM). Since Nov 21: slots start two days ahead, and TOMORROW's afternoon slots count too (adventure 1:30 PM and 3:30 PM, lesson 5:30 PM: the 6:31 AM run uploads what was built today); of the first free title of each theme, the one that reaches the earliest slot is taken (one animal or topic a day), and the theme of the two newest builds of that kind waits a turn. Build the title it prints, not the next one in the file.
2. Claim it at once: add the entries to the plans as "in_production" with that title, date, time, format (`cartoon_lesson` + three `cartoon_short_90`, or `cartoon_adventure`), `"res"`, `"watermark": "tl"` and a note with the session id; commit and push. If the push is refused because another session claimed the same id or title, pull and take the next one.
3. Build by this file ("Steps", "A fact lesson and its three Shorts", the STOP section, "Several cartoon builds at the same time": write only your own files). Facts are read at their source today; a line whose source cannot be read is taken out.
4. Finish: every checked file "to_upload" (title, description, tags, thumb, thumb_text, seconds), its hashtag line (`python3 studio/hashtags.py <file> --topic "#Animal #Topic"`, 1-3 topic tags about this episode; the Shorts take the lesson's topic tags and get #Shorts by themselves; CLAUDE.md "Hashtags"), `python3 studio/upload_guard.py <file>` says OK TO UPLOAD for each, run note `docs/cartoon/runs/<id>.md` (what was looked at, what was not checked, defects), commit and push. No browser, no upload: the 6:31 AM daily run schedules them on their slots.
5. If the build cannot be finished in the session: leave the entries "in_production", write in the run note exactly where it stopped (the next day's build of the same kind finishes it first, before starting a new title).
