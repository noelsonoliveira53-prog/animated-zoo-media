"""art for zc_ep48 "How Does a Camel Kneel Down?" (Dec 15 2026, 1:17 PM lesson build).
New: a camel that can KNEEL (kinds "sandy_k" for Sandy the calf and "camel_k" for Mama): the same drawing as art.camel, but each leg is two
groups (the upper leg turns at the hip, the lower leg at the knee) and the whole body sits in a group that tilts and sinks, so the film can
show the real order: the front legs fold first (the front goes down onto the knees while the back is still up), then the back legs, down
onto the chest; getting up is the other way round, back legs first. Mama's rig carries the tough pads on her knees and chest (NHM,
Oakland Zoo, Louisville Zoo); Sandy's does not (no source read today says a calf has them, so the film does not show it).
No existing character, prop or place is drawn differently: these are new rig names; art.camel is not changed.

    pose(at, who, name, d, calf)   -> fx list: "stand", "front" (front knees down, back up), "down" (couched, legs folded under)
"""
import art, art2, kit
import art_za_ep07          # registers kit.PT["camel"] (read only)

CAMEL = art.CAMEL
PADC, PADL = "#8a5a32", "#5e3a1c"         # the tough, leathery pads (darker, hair rubbed off)


def camel_k(pid, calf=False, pads=True, c=CAMEL):
    L = 1.12 if calf else 1.0; ln = c["line"]; humps = 0 if calf else 1
    def ol(shapes, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'
    top = -262; ky = top + 132 * L

    def leg(x, far, name, front):
        col = c["far"] if far else c["fill"]; pad = c["pad"] if not far else c["shade"]
        up = f'<rect x="{x - 25}" y="{top}" width="50" height="{150 * L:.0f}" rx="24"/>'
        lo = (f'<rect x="{x - 19}" y="{ky:.0f}" width="38" height="{118 * L:.0f}" rx="18"/>'
              f'<ellipse cx="{x + 6}" cy="{top + 252 * L - 4:.0f}" rx="33" ry="15"/>')
        kp = ""
        if pads and front:      # the tough knee pad, on the front of the knee
            kp = f'<ellipse id="{pid}-{name}-pad" cx="{x + 8}" cy="{ky + 4:.0f}" rx="24" ry="21" fill="{PADC if not far else c["shade"]}" stroke="{PADL}" stroke-width="5"/>'
        return (f'<g id="{pid}-{name}">{ol(up)}<rect x="{x - 25}" y="{top}" width="50" height="{150 * L:.0f}" rx="24" fill="{col}"/>'
                f'<g id="{pid}-{name}-lo">{ol(lo)}<rect x="{x - 19}" y="{ky:.0f}" width="38" height="{118 * L:.0f}" rx="18" fill="{col}"/>'
                f'<ellipse cx="{x + 6}" cy="{top + 252 * L - 4:.0f}" rx="33" ry="15" fill="{pad}"/>'
                f'<ellipse cx="{x + 4}" cy="{ky:.0f}" rx="24" ry="19" fill="{col}"/>{kp}</g></g>')
    lift = -(252 * L - 262 + 11)
    far_legs = leg(-178, True, "bl2", False) + leg(118, True, "fl2", True)
    near_legs = leg(-138, False, "bl", False) + leg(160, False, "fl", True)
    # the rest is art.camel's body, hump, neck and head, unchanged: taken from its own drawing, legs left out
    full = art.camel(pid, humps, c=c, calf=calf)
    i0 = full.find(f'<g id="{pid}-all"'); i0 = full.find(">", i0) + 1
    inner = full[i0:full.rfind("</g></g>")]
    # cut art.camel's four legs out of it (each is one <g id="pid-xx">...</g> with two nested groups: find their spans)
    def cut(s, name):
        a = s.find(f'<g id="{pid}-{name}">')
        if a < 0: return s
        depth, j = 0, a
        while True:
            o = s.find("<g", j); cl = s.find("</g>", j)
            if o != -1 and o < cl: depth += 1; j = o + 2
            else:
                depth -= 1; j = cl + 4
                if depth == 0: break
        return s[:a] + s[j:]
    for nm in ("bl2", "fl2", "bl", "fl"): inner = cut(inner, nm)
    inner = inner.replace("<g></g>", f"<g>{far_legs}</g>", 1)
    chest = ""
    if pads:                # the chest pad, under the front of the body (NHM: "sternum"; Oakland, Louisville: "chest pad")
        chest = f'<ellipse id="{pid}-chest" cx="150" cy="-214" rx="62" ry="22" fill="{PADC}" stroke="{PADL}" stroke-width="5"/>'
    # near legs last (in front of the body), the chest pad over the body's underside
    inner = inner + chest + near_legs
    sh = f'<ellipse id="{pid}-shadow" cx="10" cy="4" rx="{250 if not calf else 230}" ry="18" fill="#000" opacity=".13"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-all" transform="translate(0 {lift:.0f})"><g id="{pid}-torso">{inner}</g></g></g>')


# where the parts are (the standing pose, as art's calf and camel)
_RIG = {"neck": "190 -330", "tail": "-232 -340", "ear": "284 -640", "legs": {"fl": 160, "bl": -138, "fl2": 118, "bl2": -178}, "hip": -262,
        "jaw": ("rot", 9, "372 -560"), "eyes": ["eye"], "brows": []}
art2.RIGS["sandy_k"] = dict(_RIG, build=lambda p: camel_k(p, calf=True, pads=False))
art2.RIGS["camel_k"] = dict(_RIG, build=lambda p: camel_k(p, calf=False, pads=True))
kit.PT["sandy_k"] = dict(kit.PT["calf"]); kit.BOX["sandy_k"] = kit.BOX["calf"]
kit.PT["camel_k"] = dict(kit.PT.get("camel", kit.PT["calf"])); kit.BOX["camel_k"] = kit.BOX["camel"]

import math


def _numbers(calf):
    L = 1.12 if calf else 1.0
    lift = -(252 * L - 262 + 11); yg = -lift          # the ground, in the body's own units
    ku = 132 * L; ky = -262 + ku
    d = yg - 30 - ku + 262                             # how far the front must drop for the knees to touch the sand
    th = math.degrees(math.asin(d / 300.0))
    D = yg + 204 - 8                                   # lying down: the belly on the sand
    return L, ky, th, D


def _angles(name, calf):
    L, ky, th, D = _numbers(calf)
    if name == "stand": return (0, 0), {k: (0, 0) for k in ("fl", "fl2", "bl", "bl2")}, "-158 -262"
    if name == "front": return (th, 0), {"fl": (-th, 96), "fl2": (-th, 96), "bl": (-th, 0), "bl2": (-th, 0)}, "-158 -262"
    if name == "sit": return (-24, 0), {"fl": (24, 0), "fl2": (24, 0), "bl": (-36, 120), "bl2": (-36, 120)}, "150 -262"
    return (0, D), {"fl": (-70, 172), "fl2": (-70, 172), "bl": (-60, 160), "bl2": (-60, 160)}, "-158 -262"


def posed(pid, name, calf=False, pads=None):
    """a still camel in a pose (thumbnails): the same numbers as pose(), written into the drawing as transforms"""
    L, ky, th, D = _numbers(calf)
    svg = camel_k(pid, calf=calf, pads=(not calf) if pads is None else pads)
    (rot, dy), A, org = _angles(name, calf)
    ox, oy = org.split()
    svg = svg.replace(f'<g id="{pid}-torso">', f'<g id="{pid}-torso" transform="translate(0 {dy}) rotate({rot} {ox} {oy})">')
    hipx = {"fl": 160, "fl2": 118, "bl": -138, "bl2": -178}
    for k, (a, b) in A.items():
        svg = svg.replace(f'<g id="{pid}-{k}">', f'<g id="{pid}-{k}" transform="rotate({a} {hipx[k]} -262)">')
        svg = svg.replace(f'<g id="{pid}-{k}-lo">', f'<g id="{pid}-{k}-lo" transform="rotate({b} {hipx[k] + 4} {ky:.0f})">')
    return svg


def pose(at, who, name, d=1.0, calf=False, ease="power2.inOut", label=None):
    """the kneel, as tweens: 'stand', 'front' (front knees down on the sand, back still up), 'down' (lying, legs folded under)."""
    L, ky, th, D = _numbers(calf)
    P = lambda part: "#{p}%s-%s" % (who, part)
    hipx = {"fl": 160, "fl2": 118, "bl": -138, "bl2": -178}
    if name == "stand": T = (0, 0); A = {"fl": (0, 0), "fl2": (0, 0), "bl": (0, 0), "bl2": (0, 0)}
    elif name == "front":
        T = (th, 0); A = {"fl": (-th, 96), "fl2": (-th, 96), "bl": (-th, 0), "bl2": (-th, 0)}
    elif name == "sit":        # Sandy's mix-up in the story: the back end down first, the front legs still straight (sitting up)
        T = (-24, 0); A = {"fl": (24, 0), "fl2": (24, 0), "bl": (-36, 120), "bl2": (-36, 120)}
    elif name == "down":
        T = (0, D); A = {"fl": (-70, 172), "fl2": (-70, 172), "bl": (-60, 160), "bl2": (-60, 160)}
    else: raise KeyError(name)
    lab = label if label is not None else f"{who}: {name}"
    org = "150 -262" if name == "sit" else "-158 -262"
    out = [("to", at, P("torso"), {"rotation": round(T[0], 2), "y": round(T[1], 1), "svgOrigin": org, "duration": d, "ease": ease}, lab)]
    for lg, (a, b) in A.items():
        out.append(("to", at, P(lg), {"rotation": round(a, 2), "svgOrigin": f"{hipx[lg]} -262", "duration": d, "ease": ease}, ""))
        out.append(("to", at, P(lg + "-lo"), {"rotation": b, "svgOrigin": f"{hipx[lg] + 4} {ky:.0f}", "duration": d, "ease": ease}, ""))
    return out


def held(who, name, calf=False):
    """already in that pose when the shot opens"""
    return pose(0.0, who, name, .01, calf, "none", "")


def breeze(pid):
    """three soft swooshes of cool air (anchored at their middle), for "air can still flow under its body" (NHM)"""
    w = "".join(f'<path d="M-170 {y} q45 -26 90 0 t90 0 t90 0 t90 0" stroke="#7fd3f7" stroke-width="13" fill="none" stroke-linecap="round" opacity=".9"/>'
                for y in (-40, 0, 40))
    return f'<g id="{pid}">{w}</g>'
