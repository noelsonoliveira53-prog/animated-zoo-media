"""Pictures for zc_ep59 "How Does a Seal Breathe Under the Ice?" (Arctic week, Dec 21 2026). New rigs, props and places only: no character,
place or older prop is drawn differently (Poppy is art2 "bear", Milo art.py's, the seal lying on the ice is art_zc_ep18's "seal").

Rigs (registered into art2.RIGS, kit.PT, kit.BOX; drawn in art_zc_ep18's seal colours):
  "seal_pop"   a ringed seal seen from the front, popping up through a round hole in the ice. Anchored at the middle of the hole (about 520 wide).
               -up moves the whole seal: y 0 = up, y 400 = under the water (clipped at the front rim). -neck, -jaw, -smile/-frown, eyes, brows,
               -rip (rings on the water, hidden), -h (warm breath, hidden).
  "seal_claws" the same with both front flippers on the rim, big claws on them (-fl: a tween of y scratches), scratch lines (-scr).
  "pup_pop"    the pup in its white woolly coat, the same way.
  "hole"       the empty hole.
  "seal_swim"  the seal swimming, side view facing right, anchored at its middle, about 740 long: -neck (head), -ff (front flipper), -tail.
  "pup_swim"   the pup swimming.   "pup" the pup lying on its tummy, facing right, feet at y 0, about 460 wide.
Places (cut open like a cake, from the side):
  "underice"   sky, a thick slab of ice (top ICE_T, underside ICE_B) with three breathing holes, narrow at the top and wide at the bottom
               (NG: "cone-shaped breathing holes"), at HOLES, and the blue sea below.
  "icehome"    the same ice (top HOME_T) with a drift of snow on it, a round room dug in the drift (ADFG: "Females dig birth lairs in the snow
               above the breathing holes"), a hole in its floor at HOME_H.
Props: bubs (bubbles, -b0..-b4), drift (a heap of snow, seen from outside), school / shrimp, holeboard, diveboard, clockboard, coatboard.
"""
import math
import art, art2, kit
from art import eye, INK
from art_zc_ep18 import SEAL, ICE, ICE_LN, WATER, WATER_D, _ol, _whiskers

PUP = {"fill": "#fffdf6", "shade": "#ece6d8", "light": "#ffffff", "line": "#7b7468", "ring": "#efe8da", "far": "#ece6d8"}
W, H = 1300, 760


def _wool(pts, r, c):
    """a woolly edge: one ring of soft bumps with a thin outline round the whole silhouette"""
    s = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"/>' for x, y in pts)
    return f'<g fill="{c["line"]}" stroke="{c["line"]}" stroke-width="14">{s}</g><g fill="{c["fill"]}">{s}</g>'


def _ell(cx, cy, rx, ry, n, a0=0, a1=360): return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


# ================================================================== the seal in its hole, from the front
def _hole_back(pid): return (f'<ellipse cx="0" cy="8" rx="262" ry="88" fill="#d3e9fa"/><ellipse cx="0" cy="2" rx="236" ry="74" fill="#ffffff"/><ellipse cx="0" cy="0" rx="214" ry="64" fill="{WATER_D}"/>'
                             f'<ellipse cx="0" cy="12" rx="180" ry="42" fill="{WATER}" opacity=".6"/>')
def _hole_front(): return ('<path d="M-226 0 C-222 84 -120 98 0 98 C120 98 222 84 226 0 L214 0 A214 52 0 0 1 -214 0Z" fill="#ffffff"/>'
                            '<path d="M-200 56 Q0 118 200 56" stroke="#bcdcf2" stroke-width="7" fill="none" stroke-linecap="round"/>')


def seal_pop(pid, baby=False, claws=False):
    c = PUP if baby else SEAL; ln = c["line"]; e = 44 if baby else 33
    body_d = "M-150 90 C-172 -70 -150 -190 -112 -244 C-70 -300 70 -300 112 -244 C150 -190 172 -70 150 90Z"
    if baby:
        body = _wool(_ell(0, -150, 122, 138, 26, 150, 390) + [(-140, 0), (-146, 50), (140, 0), (146, 50)], 26, c) + f'<path d="{body_d}" fill="{c["fill"]}"/>'
        marks = "".join(f'<path d="M{x} {y} q10 14 22 2" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-104, -30), (76, -40), (-30, 10), (30, -8), (-10, -262), (-60, 30), (90, 20)))
    else:
        body = f'<path d="{body_d}" fill="{c["fill"]}" stroke="{ln}" stroke-width="13"/>'
        marks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="13" fill="none" stroke="{c["ring"]}" stroke-width="7"/>' for x, y in ((-100, -40), (100, -30), (-54, 14), (52, 20), (0, -262), (-62, -248), (64, -246)))
    head = (f'<g id="{pid}-neck">'
            f'<ellipse cx="-34" cy="-118" rx="52" ry="42" fill="{c["light"]}"/><ellipse cx="34" cy="-118" rx="52" ry="42" fill="{c["light"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><ellipse cx="0" cy="-74" rx="32" ry="26" fill="#c9667d" stroke="{ln}" stroke-width="7"/></g>'
            f'<ellipse cx="0" cy="-142" rx="27" ry="19" fill="#2a2a30"/><ellipse cx="-7" cy="-148" rx="9" ry="5" fill="#fff" opacity=".6"/>'
            f'<path id="{pid}-smile" d="M-40 -94 q20 20 40 0 q20 20 40 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path id="{pid}-frown" opacity="0" d="M-26 -82 q26 -18 52 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + _whiskers(52, -122, 3, ln, 96, 1) + _whiskers(-52, -122, 3, ln, 96, -1)
            + eye(f"{pid}-eyeL", -62, -190, e, iris="#2a2a30", lid=c["fill"]) + eye(f"{pid}-eyeR", 62, -190, e, iris="#2a2a30", lid=c["fill"])
            + f'<path id="{pid}-browL" d="M-88 {-190 - e - 16} q26 -14 52 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path id="{pid}-browR" d="M36 {-190 - e - 16} q26 -14 52 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-104" cy="-138" rx="18" ry="11" fill="#ff8fb1" opacity=".5"/><ellipse cx="104" cy="-138" rx="18" ry="11" fill="#ff8fb1" opacity=".5"/></g>')
    fl = ""
    if claws:
        def flip(s):
            cl = "".join(f'<path d="M{s * x} {y} q{s * 12} 18 {s * 8} 44" stroke="#2a2a30" stroke-width="13" fill="none" stroke-linecap="round"/>' for x, y in ((188, 40), (214, 42), (240, 40), (264, 34), (284, 24)))
            d = f"M{s * 110} -40 C{s * 190} -60 {s * 280} -20 {s * 292} 24 C{s * 260} 54 {s * 200} 56 {s * 160} 44 C{s * 130} 30 {s * 112} 0 {s * 110} -40Z"
            return f'<path d="{d}" fill="{c["shade"]}" stroke="{ln}" stroke-width="11"/>{cl}'
        scr = "".join(f'<path d="M{s * x} 92 l{s * 10} 34" stroke="{ICE_LN}" stroke-width="9" stroke-linecap="round"/>' for s in (-1, 1) for x in (190, 220, 250, 280))
        fl = f'<g id="{pid}-scr" opacity="0">{scr}</g><g id="{pid}-fl">{flip(-1)}{flip(1)}</g>'
    clip = f'<clipPath id="{pid}cl"><rect x="-420" y="-900" width="840" height="900"/><ellipse cx="0" cy="0" rx="214" ry="64"/></clipPath>'
    rip = f'<g id="{pid}-rip" opacity="0"><ellipse cx="0" cy="8" rx="150" ry="40" fill="none" stroke="#dff3ff" stroke-width="8"/><ellipse cx="0" cy="8" rx="192" ry="54" fill="none" stroke="#bfe6ff" stroke-width="7"/></g>'
    puff = f'<g id="{pid}-h" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#bcdcf2" stroke-width="6"/>' for x, y, r in ((176, -96, 24), (214, -130, 32), (262, -160, 24))) + '</g>'
    return (f'<g id="{pid}">{_hole_back(pid)}{rip}{clip}<g clip-path="url(#{pid}cl)"><g id="{pid}-up">{body}{marks}{head}</g></g>{_hole_front()}{fl}{puff}</g>')


def hole(pid): return f'<g id="{pid}">{_hole_back(pid)}{_hole_front()}</g>'


# ================================================================== swimming, side view facing right, anchored at the middle
def seal_swim(pid, baby=False):
    c = PUP if baby else SEAL; ln = c["line"]; r = 98 if baby else 88
    if baby: body_d = "M-240 6 C-200 -96 -40 -124 100 -104 C180 -92 200 -50 200 0 C180 78 60 104 -50 96 C-150 88 -220 50 -240 6Z"
    else: body_d = "M-300 4 C-240 -100 -60 -132 110 -108 C200 -92 226 -50 226 0 C200 76 60 104 -60 94 C-180 84 -270 44 -300 4Z"
    x0 = -230 if baby else -288
    tail_d = f"M{x0 + 30} -12 C{x0 - 40} -40 {x0 - 90} -80 {x0 - 116} -66 C{x0 - 110} -34 {x0 - 80} -12 {x0 - 50} 4 C{x0 - 86} 18 {x0 - 116} 44 {x0 - 104} 66 C{x0 - 64} 66 {x0 - 10} 40 {x0 + 30} 18Z"
    tail = f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["shade"]}"/></g>'
    if baby: body = _wool(_ell(-20, -4, 200, 92, 30), 20, c) + f'<path d="{body_d}" fill="{c["fill"]}"/>'
    else: body = _ol(f'<path d="{body_d}"/>', ln, 8) + f'<path d="{body_d}" fill="{c["fill"]}"/><path d="M-270 26 C-150 96 100 104 214 40 C180 78 60 104 -60 94 C-170 86 -240 56 -270 26Z" fill="{c["light"]}" opacity=".8"/>'
    if baby: body += "".join(f'<path d="M{x} {y} q12 14 26 2" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-150, -30), (-90, 10), (-60, -60), (0, -20), (50, -66), (-20, 40), (70, 10)))
    else: body += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{q}" ry="{q * .7:.0f}" fill="none" stroke="{c["ring"]}" stroke-width="7"/>' for x, y, q in ((-190, -30, 20), (-120, -62, 18), (-50, -44, 23), (20, -80, 17), (80, -46, 20), (-110, -4, 15), (20, -10, 15)))
    ff_d = "M70 44 C96 70 88 130 40 168 C10 178 -6 160 0 138 C10 100 20 70 34 44Z"
    claws = "" if baby else "".join(f'<path d="M{x} {y} l-9 15" stroke="#2a2a30" stroke-width="7" stroke-linecap="round"/>' for x, y in ((8, 164), (24, 168), (40, 162)))
    ff = f'<g id="{pid}-ff">{_ol(f"<path d=\"{ff_d}\"/>", ln, 7)}<path d="{ff_d}" fill="{c["shade"]}"/>{claws}</g>'
    hx = 208 if baby else 238
    head_sh = f'<circle cx="{hx}" cy="-26" r="{r}"/><ellipse cx="{hx + 82}" cy="4" rx="50" ry="40"/>'
    hw = _wool(_ell(hx, -26, r - 12, r - 12, 14, 150, 330), 20, c) if baby else ""
    e = 36 if baby else 30
    neck = (f'<g id="{pid}-neck">{hw}{_ol(head_sh, ln, 8)}<circle cx="{hx}" cy="-26" r="{r}" fill="{c["fill"]}"/><ellipse cx="{hx + 82}" cy="4" rx="50" ry="40" fill="{c["light"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M{hx + 66} 30 q20 14 40 0 q-4 20 -20 20 q-16 0 -20 -20Z" fill="#c9667d" stroke="{ln}" stroke-width="5"/></g>'
            f'<ellipse cx="{hx + 122}" cy="-10" rx="16" ry="12" fill="#2a2a30"/><ellipse cx="{hx + 118}" cy="-14" rx="6" ry="3" fill="#fff" opacity=".6"/>'
            + _whiskers(hx + 88, 6, 3, ln, 62, 1) + art2._mouth(pid, hx + 94, 24, 30, ln, 5) + eye(f"{pid}-eye", hx + 20, -48, e, iris="#2a2a30", lid=c["fill"])
            + art2._brow(pid, hx + 20, -48 - e - 10, 40, ln, 7) + f'<ellipse cx="{hx + 44}" cy="2" rx="14" ry="8" fill="#ff8fb1" opacity=".5"/></g>')
    return f'<g id="{pid}">{tail}{body}{ff}{neck}</g>'


def pup(pid):
    """The pup on its tummy, facing right, y 0 = the snow, about 460 wide."""
    c, ln = PUP, PUP["line"]
    tail_d = "M-190 -40 C-230 -76 -276 -84 -286 -62 C-270 -44 -250 -34 -236 -28 C-262 -18 -276 0 -264 12 C-236 12 -204 -2 -186 -18Z"
    tail = f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["shade"]}"/></g>'
    body = _wool([(x, y) for x, y in _ell(-30, -84, 168, 74, 30) if y < -20], 24, c) + f'<path d="M-200 -80 C-190 -160 120 -170 140 -80 L136 -6 C60 6 -120 6 -190 -10Z" fill="{c["fill"]}"/><path d="M-196 -8 C-110 8 60 8 136 -6" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    marks = "".join(f'<path d="M{x} {y} q12 14 26 2" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-150, -60), (-100, -110), (-60, -50), (-20, -100), (30, -46), (-120, -30)))
    ff_d = "M60 -46 C100 -52 134 -30 142 -4 C120 6 80 6 54 -8Z"
    ff = f'<g id="{pid}-ff">{_ol(f"<path d=\"{ff_d}\"/>", ln, 6)}<path d="{ff_d}" fill="{c["shade"]}"/></g>'
    hx, hy, r = 142, -150, 98
    head_sh = f'<circle cx="{hx}" cy="{hy}" r="{r}"/><ellipse cx="{hx + 76}" cy="{hy + 32}" rx="46" ry="36"/>'
    neck = (f'<g id="{pid}-neck">{_wool(_ell(hx, hy, r - 12, r - 12, 16, 130, 340), 20, c)}{_ol(head_sh, ln, 7)}<circle cx="{hx}" cy="{hy}" r="{r}" fill="{c["fill"]}"/><ellipse cx="{hx + 76}" cy="{hy + 32}" rx="46" ry="36" fill="{c["light"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M{hx + 60} {hy + 54} q20 14 38 0 q-4 20 -19 20 q-15 0 -19 -20Z" fill="#c9667d" stroke="{ln}" stroke-width="5"/></g>'
            f'<ellipse cx="{hx + 114}" cy="{hy + 18}" rx="15" ry="11" fill="#2a2a30"/><ellipse cx="{hx + 110}" cy="{hy + 14}" rx="6" ry="3" fill="#fff" opacity=".6"/>'
            + _whiskers(hx + 82, hy + 34, 2, ln, 50, 1) + art2._mouth(pid, hx + 86, hy + 48, 30, ln, 5) + eye(f"{pid}-eye", hx + 22, hy - 16, 38, iris="#2a2a30", lid=c["fill"])
            + art2._brow(pid, hx + 22, hy - 66, 40, ln, 7) + f'<ellipse cx="{hx + 34}" cy="{hy + 38}" rx="16" ry="10" fill="#ff8fb1" opacity=".55"/></g>')
    return f'<g id="{pid}"><ellipse cx="-20" cy="4" rx="220" ry="14" fill="#000" opacity=".12"/>{tail}{body}{marks}{ff}{neck}</g>'


_POP = dict(neck="0 -60", tail=None, ear=None, legs=None, hip=0, jaw=("y", 8), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
art2.RIGS["seal_pop"] = dict(_POP, build=lambda p: seal_pop(p))
art2.RIGS["seal_claws"] = dict(_POP, build=lambda p: seal_pop(p, claws=True))
art2.RIGS["pup_pop"] = dict(_POP, build=lambda p: seal_pop(p, baby=True))
_SW = dict(ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eye"], brows=["brow"])
art2.RIGS["seal_swim"] = dict(_SW, build=lambda p: seal_swim(p), neck="170 -10", tail="-270 0")
art2.RIGS["pup_swim"] = dict(_SW, build=lambda p: seal_swim(p, True), neck="150 -10", tail="-210 0")
art2.RIGS["pup"] = dict(_SW, build=lambda p: pup(p), neck="70 -90", tail="-190 -30")
for _k in ("seal_pop", "seal_claws", "pup_pop"):
    kit.PT[_k] = {"head": (0, -160), "eye": (0, -190), "body": (0, -100), "top": (0, -300), "feet": (0, 0), "all": (0, -130)}; kit.BOX[_k] = (-270, 270, -320)
for _k in ("seal_swim", "pup_swim"):
    kit.PT[_k] = {"head": (250, -26), "eye": (258, -48), "body": (0, 0), "top": (200, -130), "feet": (0, 160), "all": (0, 0)}; kit.BOX[_k] = (-410, 390, -150)
kit.PT["pup"] = {"head": (160, -150), "eye": (164, -166), "body": (-20, -80), "top": (140, -260), "feet": (0, 0), "all": (0, -110)}; kit.BOX["pup"] = (-300, 290, -270)

# ================================================================== places
ICE_T, ICE_B = 430, 610; HOLES = (420, 1010, 1600)
HOME_T, HOME_B, HOME_H = 600, 760, 880


def _sea(p, y, b):
    rays = "".join(f'<path d="M{x - 70} {b - 10} L{x + 70} {b - 10} L{x + 190} 1700 L{x - 260} 1700Z" fill="#ffffff" opacity=".13"/>' for x in y)
    bub = "".join(f'<circle cx="{x}" cy="{q}" r="{r}" fill="none" stroke="#ffffff" stroke-width="5" opacity=".45"/>' for x, q, r in ((130, 900, 13), (180, 980, 8), (1780, 860, 12), (1740, 960, 16), (1290, 1130, 10), (640, 1240, 14)))
    far = "".join(f'<path d="M{x} {q} q60 -34 120 0 q-60 34 -120 0 l-26 -20 l0 40Z" fill="#ffffff" opacity=".12"/>' for x, q in ((250, 1130), (760, 1060), (1500, 1180), (1900, 1050)))
    return (f'<defs><linearGradient id="us{p}" gradientUnits="userSpaceOnUse" x1="0" y1="{b - 180}" x2="0" y2="1700"><stop offset="0" stop-color="#6cc6f2"/><stop offset=".45" stop-color="#3b93d2"/><stop offset="1" stop-color="#1f5f9e"/></linearGradient></defs>'
            f'<rect x="-500" y="{b - 170}" width="2920" height="2500" fill="url(#us{p})"/>{rays}{far}{bub}')


def _slab(top, bot, holes, tw=66, bw=128):
    """the ice from the side, with cone-shaped holes (narrow on top)"""
    xs = [-500]; seg = []
    for h in holes: seg.append((xs[-1], h)); xs.append(h)
    d = ""; prev_t, prev_b = -500, -500
    for h in list(holes) + [None]:
        rt, rb = (h - tw, h - bw) if h is not None else (2420, 2420)
        d += f'M{prev_t} {top} L{rt} {top} Q{(rt + rb) / 2 + 14:.0f} {(top + bot) / 2} {rb} {bot} L{prev_b} {bot + 8} Q{(prev_t + prev_b) / 2 - (14 if prev_t > -500 else 0):.0f} {(top + bot) / 2} {prev_t} {top}Z '
        if h is not None: prev_t, prev_b = h + tw, h + bw
    cracks = "".join(f'<path d="M{x} {top + 50} l26 30 l-14 34" stroke="#b4dcf5" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (120, 700, 1290, 1880) if all(abs(x - h) > 170 for h in holes))
    snow = ""; prev = -500
    for h in list(holes) + [None]:
        e = h - tw if h is not None else 2420
        snow += f'<path d="M{prev} {top - 10} L{e} {top - 10} L{e + (6 if h is not None else 0)} {top + 22} Q{(prev + e) / 2:.0f} {top + 34} {prev - (6 if prev > -500 else 0)} {top + 22}Z" fill="#ffffff"/>'
        if h is not None: prev = h + tw
    lines = "".join(f'<path d="M{h - tw + 8} {top + 40} q30 -14 {tw - 8} 0 q30 14 {tw - 8} 0" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/>' for h in holes)
    return f'<path d="{d}" fill="#d9effc" stroke="#8cc3e6" stroke-width="8" stroke-linejoin="round"/>{cracks}{snow}{lines}'


def _far(p, y):
    return (art._sky(p, "#bfe6ff", "#f2fbff", y1=1100) + art._sun(p + "sun", 1640, 130, 60, "#fff7c9") + art._cloud(p + "c1", 380, 90, .8) + art._cloud(p + "c2", 1180, 60, .6)
            + f'<path d="M-500 {y} L-120 {y - 150} L240 {y - 20} L640 {y - 180} L1020 {y - 10} L1420 {y - 140} L1820 {y - 20} L2420 {y - 130} L2420 {y + 40} L-500 {y + 40}Z" fill="#dcefff"/>'
            f'<path d="M-120 {y - 150} L0 {y - 84} L-80 {y - 60}Z M640 {y - 180} L760 {y - 94} L660 {y - 66}Z M1420 {y - 140} L1540 {y - 70} L1440 {y - 48}Z" fill="#fff"/>')


def bg_underice(p): return _far(p, ICE_T), _sea(p, HOLES, ICE_B), _slab(ICE_T, ICE_B, HOLES)


DRIFT = f"M420 {HOME_T + 14} C560 {HOME_T - 30} 640 {HOME_T - 330} 900 {HOME_T - 420} C1060 {HOME_T - 476} 1240 {HOME_T - 450} 1360 {HOME_T - 350} C1480 {HOME_T - 250} 1520 {HOME_T - 40} 1700 {HOME_T + 14}Z"
ROOM = f"M740 {HOME_T + 4} C730 {HOME_T - 200} 850 {HOME_T - 330} 1060 {HOME_T - 330} C1280 {HOME_T - 330} 1380 {HOME_T - 190} 1370 {HOME_T + 4}Z"


def bg_icehome(p):
    room = (f'<defs><linearGradient id="rm{p}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9c8ea"/><stop offset="1" stop-color="#d6e8f8"/></linearGradient></defs>'
            f'<path d="{DRIFT}" fill="#ffffff" stroke="#b9d9ef" stroke-width="9"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="6" fill="#dcefff"/>' for x, y in ((640, 480), (720, 390), (1440, 420), (1520, 520), (1000, 190), (1240, 200)))
            + f'<path d="{ROOM}" fill="url(#rm{p})" stroke="#8fb8dc" stroke-width="10"/>'
            + "".join(f'<path d="M{x} {y} q18 12 34 0" stroke="#8fb8dc" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y in ((860, 350), (980, 310), (1130, 316), (1250, 370), (1310, 460), (790, 470))))
    return _far(p, HOME_T), _sea(p, (HOME_H,), HOME_B), room + _slab(HOME_T, HOME_B, (HOME_H,))


art.BG.update({"underice": bg_underice, "icehome": bg_icehome})
art.PLACE.update({"underice": "the frozen sea from the side: ice, breathing holes, blue water", "icehome": "the snow cave on the ice, from the side"})


# ================================================================== props
def bubs(p, n=5, k=1.0):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-b{i}"><circle cx="{x * k:.0f}" cy="{y * k:.0f}" r="{r * k:.0f}" fill="#eaf8ff" fill-opacity=".75" stroke="#5fb0e0" stroke-width="6"/><circle cx="{(x - r * .35) * k:.0f}" cy="{(y - r * .35) * k:.0f}" r="{r * .25 * k:.0f}" fill="#fff"/></g>'
                                     for i, (x, y, r) in enumerate(((-60, -20, 26), (30, -46, 34), (84, -8, 22), (-20, -86, 20), (60, -110, 26))[:n])) + '</g>'


def drift(p):
    """A heap of snow from outside: y 0 = the ground, about 900 wide, 380 tall."""
    return (f'<g id="{p}"><ellipse cx="0" cy="6" rx="470" ry="22" fill="#000" opacity=".08"/><path d="M-450 6 C-330 -10 -270 -230 -90 -330 C40 -396 170 -350 250 -250 C320 -160 350 -30 450 6Z" fill="#ffffff" stroke="#b9d9ef" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-250 -60 C-190 -180 -90 -270 10 -300 M120 -270 q70 40 100 100" stroke="#dcefff" stroke-width="14" fill="none" stroke-linecap="round"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="7" fill="#dcefff"/>' for x, y in ((-160, -60), (0, -140), (170, -90), (60, -40), (-60, -220))) + '</g>')


def _fishlet(x, y, s, col="#ffb347"): return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 l-34 -26 l0 52Z" fill="{col}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><ellipse rx="56" ry="28" fill="{col}" stroke="{INK}" stroke-width="7"/>'
                                                f'<circle cx="26" cy="-6" r="8" fill="#fff"/><circle cx="28" cy="-6" r="4" fill="{INK}"/><path d="M-6 -14 q14 14 0 28" stroke="{INK}" stroke-width="4" fill="none" opacity=".5"/></g>')
def _shrimp(x, y, s): return (f'<g transform="translate({x} {y}) scale({s})"><path d="M50 -16 C20 -44 -40 -34 -52 6 C-56 30 -40 44 -24 40 C-32 14 -6 0 48 10Z" fill="#ff9a8a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                              f'<path d="M50 -14 q40 -24 60 -6 M50 -8 q40 -4 56 14 M-10 14 l-4 24 M10 10 l0 24 M30 10 l6 20" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="38" cy="-10" r="6" fill="{INK}"/></g>')
def snacks(p):
    """little fish and shrimps, -s0..-s5, about 620 x 260, anchored at the middle"""
    L = [_fishlet(-230, -60, .8, "#c9d6e2"), _shrimp(-120, 60, .8), _fishlet(-10, -80, .8, "#c9d6e2"), _fishlet(90, 40, .8, "#c9d6e2"), _shrimp(210, -40, .8), _fishlet(280, 70, .8, "#c9d6e2")]
    return f'<g id="{p}">' + "".join(f'<g id="{p}-s{k}">{s}</g>' for k, s in enumerate(L)) + '</g>'


def _board(p, inner): return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs><g clip-path="url(#{p}cl)">{inner}</g>'
                              f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/></g>')


def _grownup(x, y):
    """a friendly grown-up in a parka, 400 tall, feet at y"""
    return (f'<g transform="translate({x} {y})"><path d="M-34 0 L-34 -150 L-4 -150 L-4 0Z M4 0 L4 -150 L34 -150 L34 0Z" fill="#3b5b92" stroke="{INK}" stroke-width="8"/><path d="M-46 4 h46 v-24 h-40Z M2 4 h50 l-8 -24 h-42Z" fill="#6b4226" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-62 -140 C-66 -240 -50 -290 0 -290 C50 -290 66 -240 62 -140Z" fill="#e2574c" stroke="{INK}" stroke-width="9"/><path d="M-56 -250 C-90 -210 -92 -170 -84 -140 M56 -250 C90 -210 92 -170 84 -140" stroke="{INK}" stroke-width="38" fill="none" stroke-linecap="round"/>'
            f'<path d="M-56 -250 C-90 -210 -92 -170 -84 -140 M56 -250 C90 -210 92 -170 84 -140" stroke="#e2574c" stroke-width="24" fill="none" stroke-linecap="round"/><circle cx="-84" cy="-132" r="14" fill="#ffd23f" stroke="{INK}" stroke-width="6"/><circle cx="84" cy="-132" r="14" fill="#ffd23f" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-338" r="62" fill="#f7f1e6" stroke="{INK}" stroke-width="8"/><circle cx="0" cy="-334" r="42" fill="#c98f62"/><circle cx="-15" cy="-340" r="6" fill="{INK}"/><circle cx="15" cy="-340" r="6" fill="{INK}"/><path d="M-16 -320 q16 14 32 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def holeboard(p):
    """Two pictures: left the ice new and thin with a small hole (-thin), right the ice thick with the seal's cone-shaped hole (-thick), a grown-up as tall as the ice (-man)."""
    bg = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#cfeafd"/><rect x="{-W / 2}" y="-150" width="{W}" height="700" fill="#3b93d2"/><path d="M0 -380 L0 380" stroke="#fff" stroke-width="14"/>'
    def ice(x0, x1, hx, top, bot, tw, bw): return (f'<path d="M{x0} {top} L{hx - tw} {top} Q{hx - (tw + bw) / 2 + 10} {(top + bot) / 2} {hx - bw} {bot} L{x0} {bot}Z M{x1} {top} L{hx + tw} {top} Q{hx + (tw + bw) / 2 - 10} {(top + bot) / 2} {hx + bw} {bot} L{x1} {bot}Z" fill="#e4f4fe" stroke="#8cc3e6" stroke-width="8"/>'
                                                       f'<path d="M{x0} {top} L{hx - tw} {top} M{hx + tw} {top} L{x1} {top}" stroke="#fff" stroke-width="22"/>')
    def sl(x, y, rot, s): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{seal_swim(p + "sl" + str(x).replace("-", "m"))}</g>'
    thin = f'<g id="{p}-thin">{ice(-660, -7, -330, -190, -140, 52, 66)}<g id="{p}-s1">{sl(-330, 40, -84, .55)}</g></g>'
    thick = f'<g id="{p}-thick">{ice(7, 660, 250, -190, 210, 56, 120)}<g id="{p}-s2">{sl(250, 60, -84, .5)}</g></g>'
    man = f'<g id="{p}-man">{_grownup(520, 208)}<path d="M428 -190 L428 210 M408 -190 h40 M408 210 h40" stroke="#e2574c" stroke-width="10" stroke-linecap="round"/></g>'
    return _board(p, bg + thin + thick + man)


def diveboard(p):
    """The seal's head and chest, big, facing right: air blown out (-out), the nose shut (-shut over -open), a red heart and little round drops of
    air travelling in her blood (-blood). Smithsonian Ocean: "Right before a dive, pinnipeds will exhale"; WHOI: "their nostrils close"."""
    c, ln = SEAL, SEAL["line"]
    bg = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#8fd3f5"/><path d="M-650 -250 q50 -24 100 0 q50 24 100 0 q50 -24 100 0 q50 24 100 0 q50 -24 100 0 q50 24 100 0 q50 -24 100 0 q50 24 100 0 q50 -24 100 0 q50 24 100 0 q50 -24 100 0 q50 24 100 0 q50 -24 100 0" stroke="#fff" stroke-width="12" fill="none"/>'
    body = f'<path d="M-700 -60 C-520 -210 -260 -240 -60 -190 L-40 190 C-240 300 -520 280 -700 200Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="14"/><path d="M-700 150 C-520 240 -240 250 -60 150 L-40 190 C-240 300 -520 280 -700 200Z" fill="{c["light"]}"/>'
    rings = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="24" fill="none" stroke="{c["ring"]}" stroke-width="11"/>' for x, y in ((-560, -70), (-430, -140), (-250, -170), (-590, 40)))
    head = (f'<circle cx="60" cy="-10" r="226" fill="{c["fill"]}" stroke="{ln}" stroke-width="14"/><ellipse cx="270" cy="66" rx="130" ry="104" fill="{c["light"]}" stroke="{ln}" stroke-width="14"/><path d="M-120 60 C-60 180 100 230 220 160 L120 -120 L-90 -80Z" fill="{c["fill"]}"/><ellipse cx="262" cy="66" rx="120" ry="94" fill="{c["light"]}"/>'
            f'<ellipse cx="378" cy="26" rx="46" ry="34" fill="#2a2a30"/>' + _whiskers(300, 90, 3, ln, 150, 1) + f'<path d="M270 128 q40 26 84 0" stroke="{ln}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            + eye(p + "-eye", 110, -70, 70, iris="#2a2a30", lid=c["fill"]) + f'<ellipse cx="170" cy="70" rx="34" ry="20" fill="#ff8fb1" opacity=".5"/>'
            f'<g id="{p}-open"><ellipse cx="392" cy="24" rx="15" ry="19" fill="#8b95a3"/></g><g id="{p}-shut" opacity="0"><path d="M376 26 q16 14 32 0" stroke="#dfe6ee" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    out = f'<g id="{p}-out" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#5fb0e0" stroke-width="8"/>' for x, y, r in ((472, -8, 26), (530, -56, 38), (600, -104, 30), (560, 26, 22))) + '</g>'
    blood = (f'<g id="{p}-blood" opacity="0"><path d="M-300 60 C-440 160 -560 120 -620 60 M-300 60 C-420 -60 -540 -40 -620 -10 M-300 60 C-180 160 -80 140 0 100" stroke="#e2574c" stroke-width="26" fill="none" stroke-linecap="round"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#eaf8ff" stroke="#5fb0e0" stroke-width="4"/>' for x, y in ((-380, 110), (-460, 126), (-540, 112), (-380, -8), (-470, -32), (-560, -22), (-210, 120), (-110, 136), (-40, 118)))
             + f'<g id="{p}-heart"><path d="M-300 140 C-420 60 -390 -40 -300 10 C-210 -40 -180 60 -300 140Z" fill="#ff5d6c" stroke="#a3283a" stroke-width="12" stroke-linejoin="round"/></g></g>')
    return _board(p, bg + body + rings + blood + head + out)


def clockboard(p):
    """A big clock: a small wedge of 3 minutes (-short), a big wedge of 45 minutes (-long); the seal swims under it (-seal)."""
    def wedge(a, col): 
        x, y = 230 * math.sin(math.radians(a)), -230 * math.cos(math.radians(a))
        return f'<path d="M0 0 L0 -230 A230 230 0 {1 if a > 180 else 0} 1 {x:.0f} {y:.0f}Z" fill="{col}"/>'
    ticks = "".join(f'<path d="M0 -258 L0 {-222 if k % 3 == 0 else -238}" transform="rotate({k * 30})" stroke="{INK}" stroke-width="{14 if k % 3 == 0 else 8}" stroke-linecap="round"/>' for k in range(12))
    clock = (f'<g transform="translate(-300 -10)"><circle r="290" fill="#fff" stroke="{INK}" stroke-width="14"/><g id="{p}-long">{wedge(270, "#5fb0ff")}</g><g id="{p}-short">{wedge(18, "#ffb020")}</g>{ticks}'
             f'<path d="M0 0 L0 -190" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><g id="{p}-hand"><path d="M0 0 L0 -200" stroke="#e2574c" stroke-width="16" stroke-linecap="round"/></g><circle r="20" fill="{INK}"/></g>')
    vids = "".join(f'<g id="{p}-v{k}" transform="translate({150 + (k % 4) * 128} {-150 + (k // 4) * 130})"><rect x="-54" y="-44" width="108" height="88" rx="16" fill="#ffd23f" stroke="{INK}" stroke-width="8"/><path d="M-14 -22 L24 0 L-14 22Z" fill="{INK}"/></g>' for k in range(8))
    seal = f'<g id="{p}-seal"><g transform="translate(330 210) scale(.62)">{seal_swim(p + "ss")}</g></g>'
    return _board(p, f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#dff3fb"/><path d="M0 90 q60 -26 120 0 q60 26 120 0 q60 -26 120 0 q60 26 120 0 q60 -26 120 0 q60 26 120 0 L720 400 L0 400Z" fill="#7cc8f0"/>' + clock + vids + seal)


def coatboard(p):
    """Left: the pup in its woolly coat, snowflakes round it (-flakes) and a warm glow (-glow); right: the grown-up seal with its layer of fat drawn as a warm yellow line under the skin (-big)."""
    def fl(x, y, r): return "".join(f'<path d="M{x} {y - r} L{x} {y + r}" transform="rotate({a} {x} {y})" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>' for a in (0, 60, 120))
    flakes = f'<g id="{p}-flakes">' + "".join(f'<g id="{p}-f{k}">{fl(x, y, 26)}</g>' for k, (x, y) in enumerate(((-590, -270), (-430, -310), (-250, -290), (-90, -250), (-600, -60)))) + '</g>'
    glow = f'<g id="{p}-glow" opacity="0"><ellipse cx="-320" cy="40" rx="310" ry="230" fill="#fff4b8" opacity=".8"/></g>'
    pp = f'<g id="{p}-pup"><g transform="translate(-330 190) scale(1.05)">{pup(p + "pp")}</g></g>'
    fat = "M-268 0 C-216 -80 -60 -106 70 -90 C122 -82 134 -40 134 0 C128 50 40 80 -58 72 C-168 64 -242 34 -268 0Z"
    big = f'<g id="{p}-big"><g transform="translate(330 70) scale(.72)">{seal_swim(p + "bs")}<path id="{p}-fat" d="{fat}" fill="none" stroke="#ffc83d" stroke-width="26" stroke-linejoin="round" opacity=".95"/></g></g>'
    return _board(p, f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#9fd2f3"/><path d="M-650 180 Q-300 140 10 180 L10 400 L-650 400Z" fill="#fff"/><rect x="10" y="-400" width="700" height="800" fill="#4aa8e8"/><path d="M10 -380 L10 380" stroke="#fff" stroke-width="14"/>' + flakes + glow + pp + big)


def swirls(p):
    """wind: three curly lines (-s0..-s2), about 420 wide"""
    return f'<g id="{p}">' + "".join(f'<g id="{p}-s{k}"><path d="M{x} {y} q90 -40 180 0 q70 26 120 -14 q24 -30 -8 -44 q-30 -4 -28 24" stroke="#7fb2d8" stroke-width="13" fill="none" stroke-linecap="round"/></g>' for k, (x, y) in enumerate(((-200, -80), (-120, 0), (-220, 80)))) + '</g>'
