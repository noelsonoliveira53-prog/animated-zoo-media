# gc_ep31 "Why Do Stars Twinkle?": a second session on the same explainer (Gizmo daily run, Jan 1 2027 9:37 PM ET, session_014CFVfWMdtra7zra4ACe6zs)

What happened: `--next explainer --channel gizmo` listed gc_ep31 under "unfinished_first". main had been restarted without its history at 8:04 PM ET, and the
archive branch showed the last gc_ep31 push at 5:41 PM ET (session_014CFVfZK2xm5sEcFdqQQAFM, "draft pace fixes"), over 3 hours before. ListAgents showed
no other session on this machine. So this run took it over (lock commit 504f6212, 9:45 PM ET). But that session was still working in its own container.
Between 11:49 and 11:56 PM ET it pushed gc_ep31 finished and checked, and it scheduled the explainer xT-qD6UKRkY (Jan 2 2:10 PM), Short 1 dIB4wpqogyY (Jan 3 8:10 AM)
and Short 2 ACJb0x-xfaU (Jan 4 12:10 PM). It is rendering Short 3 again. This run saw that at 12:15 AM ET before it pushed anything more. It
stopped, dropped its own unpushed commit (a second AV1 file and the same plan fields) and uploaded NOTHING. `upload_guard.py --audit --channel gizmo`
after: 117 live videos, 0 failures.

Kept from this run (pushed before the other session's finish, commit f47b914d):
- studio/sing/sf2 was a committed link to /home/user/amz/studio/sing/sf2, broken in a fresh clone. Because of it, `listen.py --episode` and every render with Gizmo's
  intro score stopped with FileExistsError. The link was removed; sf2render.py fetches the SoundFont again (ignored by .gitignore).
- gc_ep31 Short 3: the 9:16 pills MORE AIR (it touched the left edge, then covered the viewer's eye) and PINPOINT / DISK (they touched the edge and
  each other) were moved. Stills were looked at after each move.

Looked at by this run (for the record; the uploaded files are the other session's): plan check pass (flow, 817/817 words, 49/49 cuts on the half-beat); stills of
every shot in 16:9 and in the three 9:16 Shorts; listen.py --episode (C major, no click; CLASH only the bed's known E4 over F2); its own render 1 pace_check
FAILED (8.5 s and 8.8 s on two Gizmo close-ups, 0:49-0:57 and 1:35-1:44). Its render 2 (cam2 740 instead of 840 and bigger words) passed with 8.0 s and 0 over 8.
Not checked here: whether the other session's uploaded explainer was rendered with a pace fix like that one. Its commit 0ca01e34 says "finished and checked".

Not done, on purpose: no new explainer (gc_ep32 "How Do Seeds Travel?") was claimed. Under docs/GIZMO_RUN.md (Jan 1) it belongs to the three-task pipeline:
story and research 7:52 AM, art 12:22 PM, render and upload 9:37 PM, for its Jan 3 2:10 PM slot. Its new picture standard (a guest, a new place) starts there.
