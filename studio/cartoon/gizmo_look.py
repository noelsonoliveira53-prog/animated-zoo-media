"""Gizmo Explains' picture standard (docs/GIZMO_RUN.md "Picture standard"), checked by toon.py's plan check for every explainer from gc_ep32 on.

Why (Jan 1 2027; the owner asked why Gizmo's videos have one agent and the Zoo's seven, and to make Gizmo better): the last Gizmo explainers showed
only Gizmo and Pal, mostly in places drawn for earlier episodes, with 10 to 29% of the story on flat picture boards (the Zoo's: a guest every time, its own
places, 0 to 14%). The plan check's "6 places" did not catch it: it also counts the places of the logo intro. This check leaves out the intro and the
quiz. The limits are set so that the Zoo's newest episodes would pass and gc_ep23 to gc_ep30 would not.

    python3 studio/cartoon/gizmo_look.py gc_ep32 [more ids]      # the numbers and what fails, without voices or a render
It counts what the episode file says; it cannot see whether a picture is good: the stills are still looked at."""
import os, re, sys

FROM = 32                       # the first explainer held to it (gc_ep31 was being built when this was written)
HOSTS = {"gizmo", "pal"}
NOT_CAST = {"refl"}             # a mirror picture of a host is not a guest
MIN_PLACES, MAX_ONE_PLACE, MAX_BOARDS, MAX_ALONE, MIN_GUEST_LINES, MIN_GUEST_SHOTS = 4, .65, .15, .45, 4, 6


def applies(ep):
    m = re.match(r"gc_ep(\d+)$", str(ep.get("id", "")))
    return bool(m) and int(m.group(1)) >= FROM


def story(shots):
    return [s for s in shots if not (s.get("tag") or "").startswith("INTRO") and s.get("beat") != "quiz"]


def on_screen(s, stages):
    """Who stands in the shot: its own actors or the place's, without the hidden ones. Items are (id, drawing, x, y, scale ...)."""
    acts = s.get("actors") if s.get("actors") is not None else stages.get(s["place"], [])
    return {a[0] for a in acts} - set(s.get("hide") or ())


def measure(shots, stages):
    sh = story(shots); n = max(1, len(sh)); real = [s for s in sh if not s["place"].startswith("paper")]
    count = {}
    for s in real: count[s["place"]] = count.get(s["place"], 0) + 1
    cast = [on_screen(s, stages) for s in sh]
    guests = sorted(set().union(*cast, {s.get("who") for s in sh if s.get("who")}) - HOSTS - NOT_CAST) if sh else []
    alone = [s for s, c in zip(sh, cast) if s in real and len(c - NOT_CAST) == 1 and not s.get("props")]
    return {"story_shots": len(sh), "places": count, "boards": round((len(sh) - len(real)) / n, 2), "most_in_one_place": round(max(count.values(), default=0) / n, 2),
            "alone_with_nothing": round(len(alone) / n, 2), "guests": guests, "guest_shots": sum(1 for c in cast if c & set(guests)),
            "guest_lines": sum(1 for s in sh if s.get("who") in guests and s.get("say"))}


def places_before(number, folder=None):
    """Every place an earlier Gizmo episode file names."""
    folder = folder or os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes"); old = set()
    for f in os.listdir(folder):
        m = re.match(r"gc_ep(\d+)\.py$", f)
        if m and int(m.group(1)) < number: old |= set(re.findall(r"""["'](g[a-z]\w*)["']""", open(os.path.join(folder, f), encoding="utf-8").read()))
    return old


def check(shots, stages, ep_id):
    r = measure(shots, stages); old = places_before(int(re.search(r"\d+", ep_id).group())); r["new_places"] = sorted(set(r["places"]) - old); f = []
    if len(r["places"]) < MIN_PLACES: f.append(f"the story has only {len(r['places'])} places of its own (need {MIN_PLACES}; the intro, the quiz and the boards do not count)")
    if r["most_in_one_place"] > MAX_ONE_PLACE: f.append(f"{r['most_in_one_place']:.0%} of the story stays in one place (at most {MAX_ONE_PLACE:.0%})")
    if not r["new_places"]: f.append("no newly drawn place: every explainer shows at least one place no Gizmo episode had before")
    if r["boards"] > MAX_BOARDS: f.append(f"{r['boards']:.0%} of the story is on picture boards (at most {MAX_BOARDS:.0%}): show the science inside the scene, big and moving")
    if r["alone_with_nothing"] > MAX_ALONE: f.append(f"{r['alone_with_nothing']:.0%} of the story is one character alone with no prop (at most {MAX_ALONE:.0%})")
    if not r["guests"]: f.append("no guest: a third character with a part in the story, besides Gizmo and Pal")
    elif r["guest_lines"] < MIN_GUEST_LINES or r["guest_shots"] < MIN_GUEST_SHOTS:
        f.append(f"the guest ({', '.join(r['guests'])}) has {r['guest_lines']} lines and is in {r['guest_shots']} shots (need {MIN_GUEST_LINES} and {MIN_GUEST_SHOTS})")
    return r, ["picture standard: " + x for x in f]


def gate(film, ep, res, fails):
    if film.portrait or not applies(ep): return
    r, f = check(film.shots, film.stages, ep["id"]); res["picture_standard"] = r; fails += f


if __name__ == "__main__":
    import importlib
    here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [here, os.path.join(here, "episodes")]; bad = 0
    for i in sys.argv[1:] or sys.exit(__doc__):
        m = importlib.import_module(i); r, f = check(m.SHOTS, m.STAGES, i); bad += bool(f); print(i, r)
        for x in f: print("  FAIL", x)
        if not f: print("  OK")
    sys.exit(1 if bad else 0)
