"""gc_ep28: fill the four plan entries and set them to_upload. Repo root: python3 studio/cartoon/out/gc_ep28/finish_entries.py <explainer s> <short1 s> <short2 s> <short3 s>"""
import json, sys, importlib
sys.path.insert(0, "studio/cartoon"); sys.path.insert(0, "studio/cartoon/episodes")
E = importlib.import_module("gc_ep28"); secs = [float(x) for x in sys.argv[1:5]]; F = "studio/upload_plan_gizmo_v3.json"; p = json.load(open(F))
short_desc = {
    1: ("What is wind made of? Out in the yard, the leaves jump and tumble, but nobody is there. Wind is air on the move, and air is made of billions of "
        "tiny bits, much too small to see. Pal makes her own little wind with a paper fan and spins a pinwheel, but it is far too small for her kite. "
        "A gentle science Short for ages 4-8."),
    2: ("Why is there a breeze at the beach? The sun warms the ground, the ground warms the air above it, and warm air is lighter, so it rises. Cooler air "
        "rushes in to take its place, and that rush of air is the wind. In the daytime the land warms up faster than the water, so cool air from the sea "
        "flows in: a sea breeze! A gentle science Short for ages 4-8."),
    3: ("What is a windsock for? On the hill, a red windsock hangs down when the wind is light and flies straight out when the wind is strong. In a light "
        "breeze leaves rustle, a bit stronger and flags stretch out, stronger still and small trees sway. Then Pal's kite goes up, and Gizmo shows how wind "
        "fills sails and turns wind turbines. A gentle science Short for ages 4-8."),
}
short_tags = ["what makes the wind blow", "what is wind for kids", "wind for kids", "weather for kids", "science for kids", "Gizmo Explains", "Shorts"]
note = " ; finished and checked, to_upload (session_014CFVfXQfEtx811rDmHyb4T)"
for e in p:
    if e["file"] == "cartoon/gc_ep28.mp4":
        e.update(title=E.EP["title"], description=E.EP["description"], tags=E.EP["tags"], thumb="brand/gizmo/thumb_gc_ep28.jpg", thumb_text=E.EP["thumb_text"], seconds=secs[0], status="to_upload"); e["note"] += note
    for k in (1, 2, 3):
        if e["file"] == f"cartoon/gc_ep28_short{k}.mp4":
            sh = E.SHORTS[k - 1]
            e.update(title=sh["title"], description=short_desc[k] + "\n\n" + E.BOILER + "\n\n" + E.SRC, tags=short_tags, thumb=f"brand/gizmo/thumb_gc_ep28_short{k}.jpg", thumb_text=sh["thumb_text"], seconds=secs[k], status="to_upload"); e["note"] += note
open(F, "w").write(json.dumps(p, indent=1, ensure_ascii=False) + "\n"); print("ok")
