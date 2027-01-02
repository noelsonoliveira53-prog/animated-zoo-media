"""The four kids channels that post one 2D cartoon song a day (owner, Jan 1 2027: "Create agents for each one of those these should follow the same as
animated zoo byut each should generate one song video a day in 2D carton and upload to their respective channels").

One place for what differs per channel; upload_guard.py, hashtags.py, zoo3d/review.py and zoo3d/watermark.py read it (`--channel <key>`).
How a song is made: docs/KIDS_SONGS_RUN.md. The Animated Zoo and Gizmo Explains are not in here and do not change."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)


def _c(name, cid, prefix, time, tag, ages, series, host, intro, places):
    """host: who says the like-and-subscribe line; intro: the module of the channel's own opening and closing screen; places: how its places' names begin."""
    return {"name": name, "channel_id": cid, "prefix": prefix, "time": time, "tag": tag, "ages": ages, "series": series, "host": host, "intro": intro, "intro_places": places}


SONGS = {
    "truck": _c("Tiny Truck Town", "UCT9z8wj_nch3Xl6viCbHt2g", "ts_ep", "1:40 PM", "#TinyTruckTown", "2-6", "Sing With Bolt", "bolt", "intro_truck", "tt_"),
    "bloop": _c("Bloop's Color Lab", "UCMNBNh0bGzAzJtT0gI-qygQ", "bs_ep", "1:50 PM", "#BloopsColorLab", "1-5", "Sing With Bloop", "bloop", "intro_bloop", "bs_"),
    "fruity": _c("Fruity Friends", "UC-LLQukUADaTEv4OmoKOf5Q", "fs_ep", "2:20 PM", "#FruityFriends", "2-6", "Sing With Pip and Kiko", "pip", "intro_fruity", "fr_"),
    "moon": _c("Moonbeam Bedtime", "UCMyBf9KBVMPgm5cR3ppZTFg", "ms_ep", "7:00 PM", "#MoonbeamBedtime", "2-7", "Sing With Luna", "luna", "intro_moon", "ms_"),
}
for _k, _v in SONGS.items():
    _v["key"] = _k; _v["plan"] = f"upload_plan_song_{_k}.json"; _v["brand"] = f"brand/{_k}"
    _v["boilerplate"] = (f"{_v['name']} makes gentle, colorful videos for little learners. New videos every day! Made with care for ages {_v['ages']}. "
                         "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")


def of_plan(path):
    """The channel a plan file belongs to, or None (The Animated Zoo, Gizmo)."""
    b = os.path.basename(path); return next((c for c in SONGS.values() if c["plan"] == b), None)


def of_brand(wm):
    """The channel of an episode's EP "wm" (brand/<key>), or None."""
    return next((c for c in SONGS.values() if c["brand"] == wm), None)


def of_file(fname):
    """The channel a video file or episode id belongs to, by its id's first letters, or None."""
    b = os.path.basename(fname); return next((c for c in SONGS.values() if b.startswith(c["prefix"])), None)


def plans(): return ["studio/" + c["plan"] for c in SONGS.values() if os.path.exists(os.path.join(HERE, c["plan"]))]


if __name__ == "__main__": print(json.dumps(SONGS, indent=1, ensure_ascii=False))
