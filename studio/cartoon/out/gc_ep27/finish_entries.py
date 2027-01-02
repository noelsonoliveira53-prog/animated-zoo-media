"""gc_ep27: fill the four plan entries and set them to_upload. Repo root: python3 studio/cartoon/out/gc_ep27/finish_entries.py <explainer s> <short1 s> <short2 s> <short3 s>"""
import json, sys, importlib
sys.path.insert(0, "studio/cartoon"); sys.path.insert(0, "studio/cartoon/episodes")
E = importlib.import_module("gc_ep27"); secs = [float(x) for x in sys.argv[1:5]]; F = "studio/upload_plan_gizmo_v3.json"; p = json.load(open(F))
short_desc = {
    1: ("Why can't you see yourself in paper? Pal wants a mirror by her bed and tries a sheet of white paper, but there's no Pal in it. Up close, paper is "
        "full of tiny bumps, so light bounces off every which way. A mirror is very smooth glass with a thin layer of metal on the back, so the light "
        "bounces back in neat lines, right to your eyes. A gentle science Short for ages 4-8."),
    2: ("Why are words backwards in a mirror? Pal holds up a sign that says hello, and in the mirror the letters look all backwards. The mirror keeps each "
        "side on the same side. What it flips is front to back, and Pal turned the sign around herself to show it. So she writes her sign the wrong way "
        "around, and the mirror says hello! A gentle science Short for ages 4-8."),
    3: ("Can a mirror see around a corner? Pal's red ball rolls behind the big toy box, and she wants to find it without taking a step. Light bounces off a "
        "mirror as slanted as it came in, like a ball off a wall, so a tilted mirror shows her the ball. Then a periscope, a still pond and a shiny spoon. "
        "A gentle science Short for ages 4-8."),
}
short_tags = ["how does a mirror work", "mirror science for kids", "reflection for kids", "light for kids", "physics for kids", "science for kids", "Gizmo Explains", "Shorts"]
note = " ; finished and checked, to_upload (session_014CFVfXh4UQVjT9oxvDY6Vn)"
for e in p:
    if e["file"] == "cartoon/gc_ep27.mp4":
        e.update(title=E.EP["title"], description=E.EP["description"], tags=E.EP["tags"], thumb="brand/gizmo/thumb_gc_ep27.jpg", thumb_text=E.EP["thumb_text"], seconds=secs[0], status="to_upload"); e["note"] += note
    for k in (1, 2, 3):
        if e["file"] == f"cartoon/gc_ep27_short{k}.mp4":
            sh = E.SHORTS[k - 1]
            e.update(title=sh["title"], description=short_desc[k] + "\n\n" + E.BOILER + "\n\n" + E.SRC, tags=short_tags, thumb=f"brand/gizmo/thumb_gc_ep27_short{k}.jpg", thumb_text=sh["thumb_text"], seconds=secs[k], status="to_upload"); e["note"] += note
open(F, "w").write(json.dumps(p, indent=1, ensure_ascii=False) + "\n"); print("ok")
