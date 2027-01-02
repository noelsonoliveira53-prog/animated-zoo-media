"""Pictures for zc_ep66 "How Do Parrots Learn to Talk?" (Jan 2 2027). New kinds, new places and new props only: no character, place or older prop is
drawn differently (Mango is art2's monkey, Milo art.py's; figtree, canopy, canopy_eve, zoo_eve are older places used as they are).

Kinds (registered into art2.RIGS, kit.PT, kit.BOX), side view, facing RIGHT, feet on y = 0 (the engine's `flip` mirrors them):
  "kiki"        Kiki-roo, a young green parrot: lime green, a yellow forehead with a small tuft, a pale ring round a big eye, a thick curved beak.
                Parts: -neck (the head; pivot 34 -196), -jaw (lower beak, tongue; opens by turning round 106 -236), -eye, -brow, -wing (pivot -14 -206),
                -tail (pivot -40 -110).
  "kiki_nut"    the same on one foot, the other foot lifted, holding a nut up to the beak (-hold: foot and nut; -nut whole, -open cracked, hidden).
  "kiki_up"     the same turned up (66 degrees, the head less) to climb a trunk on his RIGHT: (0, 0) = his feet on the bark.
  "kiki_fly"    the same flying to the right, (0, 0) = the middle of his body; -wn -wf the wings (flap them round -10 -30 with scaleY).
  "parrot", "parrot_fly"   a grown parrot of the flock: deeper green, a yellow neck, no tuft.
  "chick"       a fluffy parrot chick, front view, (0, 0) = its bottom middle; -jaw, -eyeL, -eyeR.
Places (the canopy's branch, feet at y 418):
  "climbtree"   a thick trunk beside the branch (its left bark at x = 1120) and a second branch high up (feet at y -130);
  "nuttree"     the canopy full of brown nuts;   "nesthole" an old trunk (x 1010..1610) with a big round hole at (1310, 250).
Props: bush (a heap of leaves he hides in; -l0..-l8), rim (the front edge of the nest hole, over the chicks' tummies), nut, sound (a wiggly sound
  ribbon), copyboard, voiceboard, footboard, nameboard, homeboard (picture boards, 960 x 640, anchored at the middle).
Facts drawn: docs in episodes/zc_ep66.py (each read at its source Jan 2 2027)."""
import art, art2, kit
from art import INK, eye
from art2 import _ol, _leaf

KIKI = {"g": "#6fce3f", "d": "#3f9e2f", "l": "#a8ea6a", "y": "#ffd93b", "line": "#1f4a1c", "blue": "#3a8df0", "red": "#ff5a48", "beak": "#6b6470", "beak_l": "#9a93a0", "ring": "#f6fbe9", "foot": "#8e8796"}
FLOCK = dict(KIKI, g="#35ab52", d="#21803c", l="#74d184", line="#123d22")
CHICK = {"g": "#b9dd8f", "l": "#e3f5c6", "d": "#8dbb62", "line": "#3c5a2c"}
SKIN = ("#f2c199", "#9a6240")


def _p(d, fill, ln, w=8, x=""): return f'<path d="{d}" fill="{fill}" stroke="{ln}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'


def _foot(x, c, y=0):
    """a foot on a branch: two toes forward, two toes back"""
    o = ""
    for w, col in ((21, c["line"]), (11, c["foot"])):
        o += f'<path d="M{x} {y - 62} L{x} {y - 12} M{x} {y - 12} q16 -4 30 10 M{x} {y - 12} q12 2 18 16 M{x} {y - 12} q-16 -4 -28 10 M{x} {y - 12} q-10 2 -15 16" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return o


def _head(p, c, tuft=True, jaw=0, old=False):
    ln = c["line"]
    tf = (_p("M30 -326 C10 -352 6 -376 16 -394 C34 -380 42 -362 44 -336Z M50 -332 C44 -362 54 -388 74 -400 C82 -378 78 -354 66 -330Z", c["y"], ln, 7)) if tuft else ""
    nape = f'<path d="M-18 -300 C-34 -262 -26 -214 6 -196 C22 -214 20 -262 14 -304 C4 -312 -8 -310 -18 -300Z" fill="{c["y"]}"/>' if old else ""
    jg = (f'<g id="{p}-jaw"{f""" transform="rotate({jaw} 106 -236)" """ if jaw else ""}>' + _p("M98 -246 C124 -244 142 -226 134 -204 C116 -198 98 -210 92 -230Z", c["beak"], ln, 7)
          + '<path d="M104 -238 C118 -238 130 -228 128 -218 C118 -216 106 -224 104 -238Z" fill="#ff8fa3"/></g>')
    return (f'<g id="{p}-neck">{tf}' + _ol('<circle cx="46" cy="-262" r="74"/>', ln, 7) + f'<circle cx="46" cy="-262" r="74" fill="{c["g"]}"/>{nape}'
            + f'<path d="M36 -334 C72 -342 108 -322 117 -288 L104 -272 C86 -296 62 -306 34 -304 C26 -314 28 -328 36 -334Z" fill="{c["y"]}"/>'
            + f'<ellipse cx="40" cy="-214" rx="40" ry="18" fill="{c["l"]}" opacity=".75"/>' + jg
            + _p("M100 -294 C160 -304 192 -250 160 -196 C152 -218 134 -232 100 -238Z", c["beak"], ln, 7)
            + f'<path d="M116 -282 C142 -282 158 -264 160 -244" stroke="{c["beak_l"]}" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="116" cy="-262" r="5" fill="{ln}"/>'
            + f'<circle cx="62" cy="-266" r="35" fill="{c["ring"]}"/>' + eye(f"{p}-eye", 64, -266, 26, iris="#c9650e", lid=c["l"])
            + f'<path id="{p}-brow" d="M38 -310 q24 -12 46 2" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="22" cy="-226" rx="15" ry="10" fill="#ff8fb1" opacity=".7"/><g id="{p}-smile"></g><g id="{p}-frown" opacity="0"></g></g>')


def _tail(p, c): return (f'<g id="{p}-tail">' + _p("M-58 -150 L-168 8 C-178 30 -164 44 -142 40 L-96 32 L-6 -74Z", c["d"], c["line"])
                         + f'<path d="M-146 -24 L-164 8 C-172 28 -160 38 -142 34 L-120 30 L-102 0Z" fill="{c["red"]}"/><path d="M-60 -116 L-132 18 M-34 -96 L-104 22" stroke="{c["line"]}" stroke-width="5" opacity=".5" stroke-linecap="round"/></g>')


def _body(c):
    d = "M-74 -124 C-92 -214 -40 -274 30 -266 C96 -256 116 -160 84 -84 C62 -36 4 -24 -30 -52 C-52 -70 -68 -94 -74 -124Z"
    return _p(d, c["g"], c["line"], 14) + f'<path d="{d}" fill="{c["g"]}"/><path d="M30 -210 C78 -210 92 -140 68 -86 C50 -52 20 -50 6 -66 C34 -100 42 -160 30 -210Z" fill="{c["l"]}"/>' + \
        "".join(f'<path d="M{x} {y} q9 11 18 0" stroke="{c["d"]}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y in ((46, -170), (54, -140), (40, -118), (52, -94), (30, -84)))


def _wing(p, c):
    return (f'<g id="{p}-wing">' + _p("M-20 -216 C26 -206 38 -140 14 -92 C-6 -50 -50 -22 -98 -14 C-100 -36 -92 -50 -84 -60 C-98 -62 -104 -70 -106 -80 C-82 -110 -78 -190 -20 -216Z", c["d"], c["line"])
            + f'<path d="M-8 -120 C-14 -84 -44 -48 -84 -28 C-82 -46 -66 -62 -54 -84 C-40 -106 -24 -116 -8 -120Z" fill="{c["blue"]}"/>'
            + f'<path d="M4 -148 C2 -136 -2 -126 -8 -118 C-24 -116 -36 -108 -46 -96 C-40 -120 -22 -142 4 -148Z" fill="{c["red"]}"/>'
            + f'<path d="M-44 -176 q16 12 34 8 M-54 -150 q18 12 38 6" stroke="{c["line"]}" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/></g>')


def _nut(x=0, y=0, s=1.0, cracked=False):
    if cracked:
        return (f'<g transform="translate({x} {y}) scale({s})">' + _p("M-46 4 C-44 40 44 40 46 4 L24 -6 L8 8 L-10 -8 L-26 6Z", "#a8692f", "#4a2c10", 8)
                + '<ellipse cx="2" cy="-8" rx="27" ry="22" fill="#ffe9bd" stroke="#b8863f" stroke-width="6"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="44" ry="46" fill="#a8692f" stroke="#4a2c10" stroke-width="8"/>'
            '<path d="M-2 -44 C18 -20 18 20 -2 44" stroke="#4a2c10" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-30 -24 C-18 -10 -18 14 -28 28" stroke="#7a4a1e" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-12" cy="-16" rx="7" ry="13" fill="#e0ab6c" opacity=".85"/></g>')


def parrot(pid, c=KIKI, tuft=True, old=False, pose="stand", jaw=0):
    sh = '<ellipse cx="0" cy="4" rx="84" ry="10" fill="#000" opacity=".13"/>' if pose != "up" else ""
    legs = (_foot(-10, c) + _foot(36, c)) if pose != "nut" else _foot(-4, c)
    hold = ""
    if pose == "nut":
        leg = "".join(f'<path d="M44 -66 C84 -60 120 -84 138 -128" stroke="{k}" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for w, k in ((27, c["line"]), (15, c["foot"])))
        toes = "".join(f'<path d="M138 -126 q-22 -14 -18 -44 M138 -126 q26 -6 34 -36" stroke="{k}" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for w, k in ((20, c["line"]), (10, c["foot"])))
        hold = f'<g id="{pid}-hold">{leg}<g id="{pid}-nut">{_nut(146, -172, .8)}</g><g id="{pid}-open" opacity="0">{_nut(146, -166, .9, True)}</g>{toes}</g>'
    hd = _head(pid, c, tuft, jaw, old)
    if pose == "up": hd = f'<g transform="rotate(34 34 -196)">{hd}</g>'
    inner = _tail(pid, c) + legs + _body(c) + _wing(pid, c) + hd + hold
    return f'<g id="{pid}">{sh}<g transform="rotate({-66 if pose == "up" else 0})">{inner}</g></g>'


def parrot_fly(pid, c=KIKI, tuft=True, old=False):
    ln = c["line"]
    wing = lambda n, col, dx: (f'<g id="{pid}-{n}">' + _p(f"M{-44 + dx} -40 C{-70 + dx} -130 {-120 + dx} -210 {-196 + dx} -262 C{-120 + dx} -272 {-20 + dx} -236 {24 + dx} -150 C{40 + dx} -110 {44 + dx} -70 {40 + dx} -36Z", col, ln, 9)
                               + f'<path d="M{-180 + dx} -256 C{-130 + dx} -214 {-90 + dx} -150 {-66 + dx} -84 C{-50 + dx} -120 {-70 + dx} -210 {-110 + dx} -254Z" fill="{c["blue"]}"/></g>')
    tail = f'<g id="{pid}-tail">' + _p("M-90 -30 L-268 -26 C-286 -18 -286 2 -268 10 L-90 26Z", c["d"], ln) + f'<path d="M-206 -24 L-264 -22 C-276 -14 -276 0 -264 6 L-206 10Z" fill="{c["red"]}"/></g>'
    body = _p("M-124 0 C-110 -58 20 -84 96 -44 C120 -20 108 30 60 46 C-10 66 -100 50 -124 0Z", c["g"], ln, 9) + f'<path d="M-90 20 C-40 52 30 54 78 26 C40 24 -40 26 -90 20Z" fill="{c["l"]}"/>'
    return f'<g id="{pid}">{wing("wf", c["d"], 50)}{tail}{body}<g transform="translate(76 212)">{_head(pid, c, tuft, 0, old)}</g>{wing("wn", c["g"], 0)}</g>'


def chick(pid, c=CHICK):
    ln = c["line"]; fl = "".join(f'<path d="M{x} {y} q{dx} {dy} {dx * 1.4:.0f} {dy * 1.9:.0f}" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y, dx, dy in ((-16, -204, -8, -16), (2, -208, 0, -20), (20, -204, 8, -16)))
    return (f'<g id="{pid}">' + _ol('<ellipse cx="0" cy="-56" rx="78" ry="66"/><circle cx="0" cy="-134" r="72"/>', ln, 7) + f'<ellipse cx="0" cy="-56" rx="78" ry="66" fill="{c["g"]}"/><ellipse cx="0" cy="-44" rx="48" ry="44" fill="{c["l"]}"/>'
            f'<circle cx="0" cy="-134" r="72" fill="{c["g"]}"/>{fl}' + "".join(f'<path d="M{x} {y} l{d} 10" stroke="{c["d"]}" stroke-width="6" stroke-linecap="round"/>' for x, y, d in ((-56, -60, -6), (54, -64, 6), (-44, -28, -6), (46, -30, 6)))
            + eye(f"{pid}-eyeL", -30, -142, 24, iris="#5b3413", lid=c["d"]) + eye(f"{pid}-eyeR", 30, -142, 24, iris="#5b3413", lid=c["d"])
            + f'<g id="{pid}-jaw" opacity="0"><path d="M-17 -112 Q0 -78 17 -112Z" fill="#ff7f93" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>'
            + _p("M-21 -122 C-16 -140 16 -140 21 -122 C14 -112 8 -104 0 -94 C-8 -104 -14 -112 -21 -122Z", "#8f8794", ln, 6)
            + '<ellipse cx="-50" cy="-112" rx="12" ry="8" fill="#ff8fb1" opacity=".7"/><ellipse cx="50" cy="-112" rx="12" ry="8" fill="#ff8fb1" opacity=".7"/>'
            f'<g id="{pid}-smile"></g><g id="{pid}-frown" opacity="0"></g></g>')


_R = dict(neck="34 -196", tail="-40 -110", ear=None, legs=None, hip=0, jaw=("rot", 24, "100 -240"), eyes=["eye"], brows=["brow"])
art2.RIGS.update({
    "kiki": dict(_R, build=lambda p: parrot(p)), "kiki_nut": dict(_R, build=lambda p: parrot(p, pose="nut")), "kiki_up": dict(_R, build=lambda p: parrot(p, pose="up")),
    "kiki_fly": dict(_R, tail="-90 0", build=lambda p: parrot_fly(p)),
    "parrot": dict(_R, build=lambda p: parrot(p, FLOCK, False, True)), "parrot_fly": dict(_R, tail="-90 0", build=lambda p: parrot_fly(p, FLOCK, False, True)),
    "chick": dict(build=lambda p: chick(p), neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 8), eyes=["eyeL", "eyeR"], brows=[])})
_pt = {"head": (60, -262), "body": (0, -160), "top": (50, -390), "beak": (150, -240), "feet": (0, 0), "all": (0, -180)}
kit.PT.update({"kiki": _pt, "kiki_nut": _pt, "parrot": _pt, "kiki_up": {"head": (-230, -138), "body": (-150, -50), "top": (-355, -168), "feet": (0, 0), "all": (-150, -60)},
               "kiki_fly": {"head": (136, -50), "body": (0, 0), "top": (120, -190), "feet": (0, 50), "all": (-20, -60)}, "chick": {"head": (0, -134), "body": (0, -60), "top": (0, -235), "feet": (0, 0), "all": (0, -110)}})
kit.PT["parrot_fly"] = kit.PT["kiki_fly"]
kit.BOX.update({"kiki": (-180, 190, -400), "kiki_nut": (-180, 200, -400), "parrot": (-180, 190, -345), "kiki_up": (-390, 30, -260), "kiki_fly": (-290, 270, -275), "parrot_fly": (-290, 270, -275), "chick": (-90, 90, -245)})


# ------------------------------------------------------------------ places
def _up(col): return f'<rect x="-900" y="-2200" width="3800" height="1400" fill="{col}"/>'
BARK, BARK_D, BARK_L = "#a5764a", "#7d5632", "#c29566"


def _bark(x0, x1, lines, top=-2000):
    return (f'<path d="M{x0} {top} L{x0} 420 C{x0 - 6} 700 {x0 - 20} 1100 {x0 - 50} 1700 L{x1 + 50} 1700 C{x1 + 20} 1100 {x1 + 6} 700 {x1} 420 L{x1} {top}Z" fill="{BARK}" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M{x1 - 70} {top} L{x1 - 70} 420 L{x1 - 20} 1700 L{x1 + 40} 1700 C{x1 + 14} 1100 {x1} 700 {x1 - 5} 420 L{x1 - 5} {top}Z" fill="{BARK_D}" opacity=".4"/><rect x="{x0 + 16}" y="{top}" width="26" height="2500" fill="{BARK_L}" opacity=".7"/>'
            + "".join(f'<path d="M{x} {y} q{d} 44 0 92" stroke="{BARK_D}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y, d in lines))


def bg_climbtree(p):
    far, mid, near = art2.bg_canopy(p)
    ln = [(1120 + 60 + (k * 67) % 150, -700 + k * 83, (-9, 9)[k % 2]) for k in range(19)]
    hi = ('<path d="M1200 -126 C900 -140 500 -128 100 -136 S-500 -130 -700 -136 L-700 -84 C-300 -76 500 -70 900 -76 S1150 -70 1200 -72Z" fill="#8a6238" stroke="#4a3220" stroke-width="8"/>'
          + _leaf(560, -126, 1.0, -70, "#57c078") + _leaf(150, -120, 1.1, -120, "#3f9e5c"))
    return _up("#9fe0ff") + far, mid, near + hi + _bark(1120, 1370, ln) + _leaf(1370, 60, 1.3, -30, "#3f9e5c") + _leaf(1372, 300, 1.0, 20, "#57c078")


def _twig(x, y, k): return (f'<path d="M{x} {y - 190} q{(-14, 16)[k % 2]} 70 0 130" stroke="#6a4a26" stroke-width="9" fill="none"/>' + _leaf(x, y - 120, .5, (200, -20)[k % 2], "#57c078") + _nut(x, y, .9))


def bg_nuttree(p):
    far, mid, near = art2.bg_canopy(p)
    far = far.replace("#9fe0ff", "#a9e6f2").replace("#8fd09a", "#a5d68a"); sw = {"#3f9e5c": "#5d9f3c", "#4fb56c": "#79b84a", "#2f8a4c": "#4b8a30", "#57c078": "#8bc95a"}
    for a, b in sw.items(): mid = mid.replace(a, b); near = near.replace(a, b)
    top = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((-200, -210, 460, 210, "#5d9f3c"), (420, -250, 480, 210, "#79b84a"), (1120, -230, 480, 210, "#5d9f3c"), (1800, -250, 480, 220, "#79b84a"), (600, -520, 1500, 260, "#5d9f3c")))
    return _up("#5d9f3c") + far, mid + top, near + "".join(_twig(x, y, k) for k, (x, y) in enumerate(((120, 60), (430, 10), (760, 70), (1120, 20), (1480, 64), (1800, 10))))


HX, HY = 1310, 250
def bg_nesthole(p):
    far, mid, near = art2.bg_canopy(p)
    ln = [(x, y, d) for k, (x, y, d) in enumerate((1060 + (k * 97) % 500, -760 + k * 61, (-9, 9)[k % 2]) for k in range(34)) if abs(x - HX) > 230 or abs(y + 45 - HY) > 240]
    hole = (f'<ellipse cx="{HX}" cy="{HY}" rx="226" ry="206" fill="{BARK_L}" stroke="{INK}" stroke-width="10"/><ellipse cx="{HX}" cy="{HY + 4}" rx="194" ry="174" fill="#4a2f1a"/><ellipse cx="{HX}" cy="{HY + 40}" rx="170" ry="120" fill="#5d3d24"/>')
    return _up("#9fe0ff") + far, mid, near + _bark(1010, 1610, ln) + hole + _leaf(1600, 30, 1.3, -30, "#3f9e5c") + _leaf(1010, -60, 1.1, 210, "#57c078")


art.BG.update({"climbtree": bg_climbtree, "nuttree": bg_nuttree, "nesthole": bg_nesthole})
art.PLACE.update({"climbtree": "the tall trunk", "nuttree": "the nut tree", "nesthole": "the hole in the old tree"})


# ------------------------------------------------------------------ props
def rim(p):
    """the front edge of the nest hole: over the chicks' tummies; anchored at the hole's middle"""
    return (f'<g id="{p}"><path d="M-226 20 C-224 130 -130 206 0 206 C130 206 224 130 226 20 L190 40 C176 124 100 150 0 150 C-100 150 -176 124 -190 40Z" fill="{BARK_L}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} {y} q{d} -26 {d * 2} -50" stroke="#d9b66a" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y, d in ((-120, 150, -8), (-60, 164, 6), (20, 166, -6), (90, 160, 8), (140, 140, 6))) + '</g>')


def bush(p):
    """leaves he hides in, anchored at the branch: each leaf its own wrapper, so a shake or a move never touches its own turn"""
    L = ((-150, -40, 1.15, -130, "#3f9e5c"), (150, -40, 1.15, -50, "#3f9e5c"), (-110, -130, 1.1, -160, "#57c078"), (120, -130, 1.1, -20, "#57c078"), (-60, -20, 1.2, -100, "#4fb56c"), (60, -20, 1.2, -80, "#4fb56c"),
         (-130, -210, 1.0, 170, "#4fb56c"), (110, -220, 1.0, 10, "#4fb56c"), (0, -10, 1.1, -90, "#57c078"), (-40, -120, 1.15, -120, "#3f9e5c"), (50, -130, 1.1, -60, "#4fb56c"), (0, -210, 1.0, -95, "#57c078"), (-30, -230, 1.0, -75, "#3f9e5c"), (70, 20, 1.0, -55, "#57c078"), (-90, 14, 1.0, -140, "#3f9e5c"), (20, 24, 1.1, -100, "#4fb56c"))
    return f'<g id="{p}">' + "".join(f'<g id="{p}-l{k}">{_leaf(x, y, s, r, c)}</g>' for k, (x, y, s, r, c) in enumerate(L)) + "</g>"


def nut(p): return f'<g id="{p}">{_nut()}</g>'
def nut_open(p): return f'<g id="{p}">{_nut(0, 0, 1, True)}</g>'


def sound(p, col="#ff5d8f", s=1.0):
    """a wiggly sound: the same shape every time it is the same sound"""
    return (f'<g id="{p}"><g transform="scale({s})"><path d="M-90 0 q22 -60 45 0 t45 0 t45 0 t45 0" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M-90 0 q22 -60 45 0 t45 0 t45 0 t45 0" stroke="{col}" stroke-width="17" fill="none" stroke-linecap="round"/></g></g>')


def _card(w=960, h=640, col="#fffaf0"): return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="44" fill="{col}" stroke="{INK}" stroke-width="10"/>'
def _ring(pid, cx, cy, rx, ry, col="#ff5d8f"): return f'<ellipse id="{pid}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="12" stroke-dasharray="26 14" opacity="0"/>'
def _at(x, y, s, g, f=False): return f'<g transform="translate({x} {y}) scale({-s if f else s} {s})">{g}</g>'
def _br(y, x0=-460, x1=460): return f'<path d="M{x0} {y} C-200 {y - 10} 200 {y + 10} {x1} {y}" stroke="#4a3220" stroke-width="40" fill="none"/><path d="M{x0} {y} C-200 {y - 10} 200 {y + 10} {x1} {y}" stroke="#8a6238" stroke-width="26" fill="none"/>'


def copyboard(p):
    """a friend makes a sound (-in), it goes to Kiki's ear; out of his beak comes the same one (-out)"""
    return (f'<g id="{p}">{_card(960, 640, "#fff4e6")}{_br(222)}{_at(-290, 204, .88, parrot(p + "a", FLOCK, False, True, jaw=22))}{_at(90, 204, .92, parrot(p + "b", jaw=22))}'
            f'<g id="{p}-in"><g transform="translate(-72 -34)">{sound(p + "s1", "#ff5d8f", .72)}</g></g><g id="{p}-out"><g transform="translate(318 -34)">{sound(p + "s2", "#ff5d8f", .72)}</g></g>'
            f'{_ring(p + "-rear", 108, -24, 44, 44, "#2f80ed")}</g>')


def voiceboard(p):
    """a big parrot, see-through: the voice box low in the chest (-rbox), the sound going up, the tongue in the beak (-rtongue)"""
    tube = ('<path d="M66 -226 C40 -214 30 -190 26 -148" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round" opacity=".9"/><path d="M66 -226 C40 -214 30 -190 26 -148" stroke="#ffb3c4" stroke-width="18" fill="none" stroke-linecap="round"/>'
            '<path d="M26 -152 L6 -112 M26 -152 L48 -112" stroke="#fff" stroke-width="32" stroke-linecap="round"/><path d="M26 -152 L6 -112 M26 -152 L48 -112" stroke="#ff5d8f" stroke-width="20" stroke-linecap="round"/><circle cx="26" cy="-150" r="17" fill="#ff5d8f" stroke="#fff" stroke-width="6"/>')
    b = parrot(p + "b", jaw=26).replace("#ff8fa3", "#ff3f6c")
    wv = "".join(f'<g id="{p}-v{k}"><path d="M{250 + k * 44} {-72 - k * 24} q34 {42 + k * 20} 0 {84 + k * 42}" stroke="#ff5d8f" stroke-width="15" fill="none" stroke-linecap="round"/></g>' for k in range(3))
    return (f'<g id="{p}">{_card(960, 640, "#e9f8ff")}{_br(282)}{_at(-40, 264, 1.34, b)}{_at(-40, 264, 1.34, tube)}{wv}{_ring(p + "-rbox", -6, 82, 74, 74, "#ffd23f")}{_ring(p + "-rtongue", 116, -46, 58, 50, "#2f80ed")}</g>')


def footboard(p):
    """a parrot's foot from above, holding a branch: two toes forward (-rf), two toes back (-rb)"""
    def toe(x0, y0, x1, y1, bx):
        q = f"M{x0} {y0} Q{bx} {(y0 + y1) / 2:.0f} {x1} {y1}"; d = 1 if y1 > 0 else -1
        return (f'<path d="{q}" stroke="{KIKI["line"]}" stroke-width="74" fill="none" stroke-linecap="round"/><path d="{q}" stroke="#a79fb0" stroke-width="56" fill="none" stroke-linecap="round"/>'
                + "".join(f'<path d="M{x0 + (x1 - x0) * t - 18:.0f} {y0 + (y1 - y0) * t:.0f} q18 {10 * d} 36 0" stroke="#7b7385" stroke-width="7" fill="none" stroke-linecap="round"/>' for t in (.45, .65, .85))
                + f'<path d="M{x1 - 17} {y1 + 18 * d} q17 {58 * d} 34 0 Z" fill="#4a434f" stroke="{KIKI["line"]}" stroke-width="6" stroke-linejoin="round"/>')
    br = ('<path d="M-474 0 C-200 -12 200 12 474 0" stroke="#4a3220" stroke-width="134" fill="none"/><path d="M-474 0 C-200 -12 200 12 474 0" stroke="#a5764a" stroke-width="116" fill="none"/>'
          '<path d="M-430 -20 q120 -14 220 0 M180 24 q120 12 240 -2 M-400 26 q90 8 160 0 M220 -24 q80 -10 170 0" stroke="#7d5632" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return (f'<g id="{p}">{_card(960, 640, "#fff0f5")}<g transform="translate(0 20)">{br}{toe(-20, -10, -96, -168, -76)}{toe(20, -10, 96, -168, 76)}{toe(-20, 10, -96, 168, -76)}{toe(20, 10, 96, 168, 76)}'
            f'<circle cx="0" cy="0" r="52" fill="#a79fb0" stroke="{KIKI["line"]}" stroke-width="9"/><circle cx="0" cy="0" r="26" fill="#7b7385"/>'
            f'{_ring(p + "-rf", 0, -150, 176, 96, "#ff5d8f")}{_ring(p + "-rb", 0, 150, 176, 96, "#2f80ed")}</g></g>')


def nameboard(p):
    """Mom calls (-in) to the chick in the nest hole; the chick tries the same call (-out)"""
    tr = f'<path d="M90 -316 L90 316 L440 316 L440 -316Z" fill="{BARK}"/><path d="M92 -314 L92 314 M438 -314 L438 314" stroke="{INK}" stroke-width="9"/>' + "".join(f'<path d="M{x} {y} q{d} 30 0 62" stroke="{BARK_D}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y, d in ((130, -270, 8), (400, -260, -8), (120, 190, 8), (400, 200, -8), (260, 226, 8)))
    hole = f'<ellipse cx="264" cy="20" rx="134" ry="142" fill="{BARK_L}" stroke="{INK}" stroke-width="9"/><ellipse cx="264" cy="22" rx="110" ry="118" fill="#4a2f1a"/>'
    lip = f'<path d="M130 40 C134 110 190 162 264 162 C338 162 394 110 398 40 L374 52 C366 104 320 126 264 126 C208 126 162 104 154 52Z" fill="{BARK_L}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    return (f'<g id="{p}">{_card(960, 640, "#eaf7df")}{tr}{hole}{_at(264, 136, 1.0, chick(p + "c"))}{lip}{_br(244, -470, 92)}{_at(-280, 226, 1.0, parrot(p + "m", FLOCK, False, True, jaw=22))}'
            f'<g id="{p}-in"><g transform="translate(6 -40)">{sound(p + "s1", "#ff5d8f", .84)}</g></g><g id="{p}-out"><g transform="translate(6 52)">{sound(p + "s2", "#ff5d8f", .7)}</g></g></g>')


def _kid(x, y, skin, hair, shirt, girl):
    h = (f'<path d="M-70 -10 C-84 -96 84 -96 70 -10 C76 40 70 66 60 76 L48 20 C30 -20 -30 -30 -50 10 L-60 76 C-72 60 -76 30 -70 -10Z" fill="{hair}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>' if girl
         else f'<path d="M-66 -4 C-80 -84 74 -96 68 -4 C40 -34 -20 -40 -66 -4Z" fill="{hair}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    return (f'<g transform="translate({x} {y})"><path d="M-74 190 C-76 110 -50 76 0 76 C50 76 76 110 74 190Z" fill="{shirt}" stroke="{INK}" stroke-width="8"/><circle cx="0" cy="10" r="66" fill="{skin}" stroke="{INK}" stroke-width="8"/>{h}'
            f'<circle cx="-22" cy="12" r="8" fill="{INK}"/><circle cx="22" cy="12" r="8" fill="{INK}"/><path d="M-20 34 Q0 54 20 34" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="-38" cy="32" r="9" fill="#ff8fb1" opacity=".6"/><circle cx="38" cy="32" r="9" fill="#ff8fb1" opacity=".6"/></g>')


def homeboard(p):
    """a parrot at home with two children: they say a sound (-in), he says the same one (-out)"""
    win = '<rect x="-60" y="-270" width="190" height="170" rx="12" fill="#9fe0ff" stroke="#8a6238" stroke-width="14"/><path d="M35 -270 L35 -100 M-60 -185 L130 -185" stroke="#8a6238" stroke-width="9"/>'
    perch = f'<path d="M260 290 L260 214 M150 210 L380 210" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M260 290 L260 214 M150 210 L380 210" stroke="#c98b4a" stroke-width="16" stroke-linecap="round"/><path d="M170 296 L350 296" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
    fl = '<path d="M-475 190 L475 190 L475 276 A44 44 0 0 1 436 315 L-436 315 A44 44 0 0 1 -475 276Z" fill="#e8c492"/>'
    return (f'<g id="{p}">{_card(960, 640, "#fff1d6")}{fl}{win}{_kid(-350, 90, SKIN[0], "#7a4522", "#ff8a5c", True)}{_kid(-180, 110, SKIN[1], "#2b1d16", "#5aa9f0", False)}{perch}{_at(270, 198, .96, parrot(p + "b", jaw=22), True)}'
            f'<g id="{p}-in"><g transform="translate(-260 -60)">{sound(p + "s1", "#ff5d8f", .8)}</g></g><g id="{p}-out"><g transform="translate(40 -40)">{sound(p + "s2", "#ff5d8f", .8)}</g></g></g>')
