# 2D compilations of The Animated Zoo (90-day plan; daily run step 3d)

20-40 minutes (40+ from Dec 20 to Jan 3) made of cartoon episodes that are already PUBLIC, one theme, a new title, its own thumbnail, a new 2D opening under 10 s and
one-shot 2D bridges; no 3D footage; 4K; plan format "compilation", slot 5:30 AM on its day.
APPROVED (Noelson, Dec 21 2026 about 8:05 PM ET, after watching co_ep01: "wqtched and aproved"). A new compilation every 2 days, built by the daily run, uploaded on the 5:30 AM slot of its day, after every check below.

## Build one (measured Dec 21 2026 on 2 CPUs; times below are co_ep01's)
1. Theme: at least 6 public cartoon episodes. Take the ones with the best hold first (docs/REVIEW_WEEKLY.md). `studio/compilations/<id>.json` = {"id", "theme", "episodes": [...]}.
   Each episode needs `cartoon/<ep>.mp4` (sparse clone: `git sparse-checkout add '/cartoon/<ep>.mp4'`; if `git ls-tree HEAD cartoon/<ep>.mp4` prints nothing, take it from the archive branch as docs/CARTOON_RUN.md "Setup" says) and `studio/cartoon/out/<ep>/<ep>_timing.json`.
2. Opening and bridges: `studio/cartoon/episodes/<id>.py` on the model of co_ep01.py: shot 0 = the opening (the theme's question, what is coming), shot k = the bridge
   before story k+1 (points at the next story's animal without naming it). EP "kind": "bridges", "intro": False. The plan check prints two fails that do not apply to it
   (length under 300 s, "the first shot must be the hook question"); any other fail is fixed. Stills at the start and the end of every shot, then `python3 toon.py <id>` (about 7 min).
3. `python3 studio/compile2d.py <id> --plan` prints the running order and the length; without --plan it builds /root/compile/<id>/<id>.mp4. The stories lose their main
   intro, goodbye and closing intro; the main intro plays once after the opening and once at the very end; the last story keeps its goodbye. 10-second groups are copied
   untouched, only the seconds next to a cut are encoded again.
4. Thumbnail: THUMBS in the episode file, `python3 thumb.py <id>`. Plan entry with title, description, hashtags, thumb.
5. Checks: --check4k, frames at every join (2 before, 2 after), watermark, bookends, listen.py on the file, review.py PASS, contact sheet.

## Upload (only after his yes)
The file is over GitHub's 100 MB, so it is not committed: rebuild it with steps 2 and 3 (same input, same cuts). For the upload split it (`split -b 90M`), push the pieces to
a branch of their own that is never merged into main, fetch the pieces in the Studio page at that commit and join them into one File (`new File([b1, b2, ...])`) before
arming it; compare the joined size with the local file. WORKED Dec 21 2026 for co_ep01: 7 pieces of 90 MB on the branch upload/co_ep01 (pushed with git plumbing, no checkout: hash-object, mktree, commit-tree, push <commit>:refs/heads/upload/<id>, 81 s), joined size 615,775,138 bytes = the local file; Studio took it (about 40 s to fetch and arm) and scheduled it. The page's armFile reads window.PIECES = {'cartoon/<id>.mp4': {sha, n}}.
Playlists: a compilation goes into Every Episode only (studio/playlists.json).
