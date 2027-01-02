#!/usr/bin/env python3
"""Hashtags on every new video of The Animated Zoo and Gizmo Explains (owner, Dec 1 2026 12:16 AM:
"Make sure to properly include hashtags to every new video on both animated zoo and gizmo explains").

The hashtags are the LAST line of the description (YouTube shows up to three of them above the title and links each one).
YouTube's rules (support.google.com/youtube/answer/6390658, read Dec 1 2026): no spaces inside a hashtag; every hashtag
relates to the video; over-tagging can remove a video from search, and over 60 hashtags are all ignored. Our own limit is
4-8, in this order:
  1. the channel tag: #TheAnimatedZoo or #GizmoExplains
  2. 1-3 topic tags the builder writes for THIS episode, the animal or the science thing it is about (#Hedgehog #Hibernation)
  3. the format tag: Zoo lesson / Guess With Milo #AnimalFacts, Zoo adventure #KidsCartoon, Zoo sing-along #KidsSongs, Gizmo #ScienceForKids
  4. #KidsLearning
  5. #Shorts on every Short (and nothing else after it)
The plan entry keeps the topic tags in "hashtags_topic" (a list); the full line is written into "description" and kept in "hashtags".

  python3 studio/hashtags.py <file> --topic "#Hedgehog #Hibernation"   writes the line into the plan entry (replaces an old one)
  python3 studio/hashtags.py <file> --check                            prints the problems, exit 1 if any
review.py and upload_guard.py run check() on every entry that has no video id yet: no new video goes up without its hashtags.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import song_channels

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PLANS = ["studio/upload_plan_3d.json", "studio/upload_plan_shorts_zoo.json", "studio/upload_plan_gizmo_v3.json"] + song_channels.plans()      # the song channels: gizmo = the channel's dict instead of True
TAG = re.compile(r"^#[A-Za-z][A-Za-z0-9]{1,39}$")
BANNED = ["cocomelon", "bluey", "peppa", "pawpatrol", "disney", "pixar", "pokemon", "minecraft", "spiderman", "elsa", "mickey", "sesame",
          "blippi", "msrachel", "babyshark", "pinkfong", "ai", "subscribe", "viral", "fyp", "foryou", "trending", "scary"]


def plan_of(fname):
    for p in PLANS:
        path = os.path.join(REPO, p); d = json.load(open(path))
        L = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))
        for e in L:
            if e.get("file") == fname or os.path.basename(e.get("file", "")) == os.path.basename(fname):
                return path, d, e, song_channels.of_plan(p) or p.endswith("gizmo_v3.json")
    sys.exit(f"{fname} is not in an upload plan")


def is_short(e): return "short" in (e.get("format") or "") or "_short" in (e.get("file") or "")


def fixed(e, gizmo):
    """(channel tag, format tag) for this entry."""
    if isinstance(gizmo, dict): return gizmo["tag"], "#KidsSongs"      # a song channel (owner, Jan 1 2027)
    if gizmo: return "#GizmoExplains", "#ScienceForKids"
    f = (e.get("format") or "") + " " + (e.get("file") or "")
    if "cartoon_song" in f or "/zm_" in f: return "#TheAnimatedZoo", "#KidsSongs"      # the 2D sing-along series (Dec 11 2026)
    return "#TheAnimatedZoo", ("#KidsCartoon" if "adventure" in f or "compilation" in f or "/za_" in f else "#AnimalFacts")


def build(e, gizmo, topic):
    ch, fm = fixed(e, gizmo)
    tags = [ch] + [t for t in topic if t.lower() not in (ch.lower(), fm.lower(), "#kidslearning", "#shorts")] + [fm, "#KidsLearning"]
    if is_short(e): tags.append("#Shorts")
    seen, out = set(), []
    for t in tags:
        if t.lower() not in seen: seen.add(t.lower()); out.append(t)
    return out


def last_line(desc):
    lines = [l for l in (desc or "").rstrip().split("\n")]
    return lines[-1].strip() if lines else ""


def check(e, gizmo):
    """Problems with this entry's hashtags (empty list = fine)."""
    p = []; desc = e.get("description") or ""
    line = last_line(desc)
    tags = line.split() if line.startswith("#") else []
    if not tags:
        return ["no hashtag line at the end of the description: run `python3 studio/hashtags.py %s --topic \"#Animal #Topic\"` (1-3 topic tags about THIS episode; owner, Dec 1 2026)" % e.get("file")]
    bad = [t for t in tags if not TAG.match(t)]
    if bad: p.append(f"hashtags with spaces, punctuation or a leading digit: {bad} (YouTube: no spaces inside a hashtag)")
    if not 4 <= len(tags) <= 8: p.append(f"{len(tags)} hashtags: use 4-8 (YouTube removes over-tagged videos from search)")
    ch, fm = fixed(e, gizmo)
    if tags[0] != ch: p.append(f"the first hashtag must be the channel's own: {ch}")
    if fm not in tags: p.append(f"missing the format tag {fm}")
    if is_short(e) and tags[-1] != "#Shorts": p.append("a Short ends its hashtag line with #Shorts")
    if not is_short(e) and "#Shorts" in tags: p.append("#Shorts on a long video")
    topic = [t for t in tags if t not in (ch, fm, "#KidsLearning", "#Shorts")]
    if not 1 <= len(topic) <= 3: p.append(f"{len(topic)} topic tags: write 1-3 about this episode's animal or science thing")
    if len({t.lower() for t in tags}) != len(tags): p.append("a hashtag is repeated")
    low = [t[1:].lower() for t in tags]
    hit = [b for b in BANNED if b in low]
    if hit: p.append(f"hashtag not allowed: {hit} (other brands, AI, calls to action and engagement bait are never used)")
    if desc.count("#") != len(tags): p.append("hashtags only on the last line of the description (one line, nothing after it)")
    if isinstance(gizmo, dict):
        if set(tags) & ({"#TheAnimatedZoo", "#GizmoExplains"} | {c["tag"] for c in song_channels.SONGS.values()}) - {gizmo["tag"]}: p.append("another channel's tag")
    elif gizmo and "#TheAnimatedZoo" in tags or not gizmo and "#GizmoExplains" in tags: p.append("the other channel's tag")
    if (e.get("hashtags") or tags) != tags: p.append("the plan's \"hashtags\" field differs from the description's line: re-run hashtags.py")
    return p


def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    fname = sys.argv[1]; path, d, e, gz = plan_of(fname)
    if sys.argv[2] == "--check":
        pr = check(e, gz)
        for x in pr: print("FAIL", x)
        print("OK hashtags" if not pr else ""); sys.exit(1 if pr else 0)
    if sys.argv[2] != "--topic" or len(sys.argv) < 4: sys.exit(__doc__)
    topic = sys.argv[3].split()
    if e.get("video_id"): print(f"note: {e['file']} is already uploaded ({e['video_id']}): the plan changes, the video's description on YouTube does not (edit it in Studio)")
    tags = build(e, gz, topic)
    desc = (e.get("description") or "").rstrip()
    if last_line(desc).startswith("#"): desc = desc[: desc.rstrip().rfind("\n")].rstrip() if "\n" in desc else ""
    e["description"] = desc + "\n\n" + " ".join(tags)
    e["hashtags_topic"] = topic; e["hashtags"] = tags
    pr = check(e, gz)
    if pr:
        for x in pr: print("FAIL", x)
        sys.exit(1)
    json.dump(d, open(path, "w"), indent=1, ensure_ascii=False); open(path, "a").write("\n")
    print(e["file"], " ".join(tags))


if __name__ == "__main__":
    main()
