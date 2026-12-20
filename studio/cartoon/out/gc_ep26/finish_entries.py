"""gc_ep26: fill the four plan entries (title, description, tags, thumb, thumb_text, seconds) and set them to the status --next printed (to_upload).
Run from the repo root: python3 studio/cartoon/out/gc_ep26/finish_entries.py <explainer s> <short1 s> <short2 s> <short3 s>"""
import json, sys, os
sys.path.insert(0, "studio/cartoon"); sys.path.insert(0, "studio/cartoon/episodes")
import importlib
E = importlib.import_module("gc_ep26")
secs = [float(x) for x in sys.argv[1:5]]
F = "studio/upload_plan_gizmo_v3.json"
p = json.load(open(F))
BO, SRC = E.BOILER, E.SRC
short_desc = {
    1: ("Why won't the seesaw go up? Pal sits on one end and Gizmo on the other, but Gizmo's end stays down. A seesaw is a lever: a long board "
        "that turns on one point in the middle, called the fulcrum. Push one end down, and the other end goes up. But Gizmo is much heavier than "
        "little Pal. A gentle science Short for ages 4-8."),
    2: ("Where should you sit on a seesaw? On Gizmo's bench, a ruler on a little block is a tiny seesaw. Pal's little block near the middle "
        "cannot lift the box of crayons, but out at the far end it can: the farther from the middle you push, the more a lever can lift. So the "
        "heavier rider sits close to the middle, and the lighter one sits far out. A gentle science Short for ages 4-8."),
    3: ("Why do you go down so far on a seesaw? Pal's seat is far from the middle, so it moves a long way, while Gizmo's seat close in moves "
        "just a little. A lever turns a small push into a big lift, but the far end has to move a longer way, and the longer the lever, the "
        "smaller the push. You can make one too, with a ruler, a pencil and a box of crayons. A gentle science Short for ages 4-8."),
}
short_tags = ["how does a seesaw work", "seesaw science for kids", "lever for kids", "simple machines for kids", "physics for kids",
              "science for kids", "Gizmo Explains", "Shorts"]
note = " ; finished and checked, to_upload (session_014CFVfXbSdzgypjZ9J64Rjf)"
for e in p:
    f = e["file"]
    if f == "cartoon/gc_ep26.mp4":
        e.update(title=E.EP["title"], description=E.EP["description"], tags=E.EP["tags"], thumb="brand/gizmo/thumb_gc_ep26.jpg",
                 thumb_text=E.EP["thumb_text"], seconds=secs[0], status="to_upload"); e["note"] += note
    for k in (1, 2, 3):
        if f == f"cartoon/gc_ep26_short{k}.mp4":
            sh = E.SHORTS[k - 1]
            e.update(title=sh["title"], description=short_desc[k] + "\n\n" + BO + "\n\n" + SRC, tags=short_tags,
                     thumb=f"brand/gizmo/thumb_gc_ep26_short{k}.jpg", thumb_text=sh["thumb_text"], seconds=secs[k], status="to_upload"); e["note"] += note
json.dump(p, open(F, "w"), indent=1, ensure_ascii=False); open(F, "a").write("\n")
print("ok")
