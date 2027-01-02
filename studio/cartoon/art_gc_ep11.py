"""Art for gc_ep11 "How Do Birds Fly?" (Gizmo Explains, daily run Dec 3 2026, session_014CFVfZ5FFDZFPtMAjH7XKB): two new places (gsky: a big
open sky over a green hilltop, so birds have room to fly; glake: a calm lake with a sandy shore, where a pelican runs to take off) and the props
(a flying bird seen from the side whose wings flap, with air arrows, a pelican that runs, the long wing-tip feathers closed and open, a bird bone
whole and cut open, the wing seen from the side with the air flowing over it, a bird seen from above whose tail steers, a perch, warm air rising
over sunny rocks with a big soaring bird, a hummingbird at a flower). Registered from here the way art_gc_ep10.py does: nothing that exists
changes. Props are drawn around (0, 0)."""
import math
import art
from art import SUN, INK
from art_gizmo import NAVY, ACC, SILVER, B1, B2, _grad, warm_sun

FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"
AIR = "#9ff6ff"; WARM = "#ffb35c"


def arrow(pid, x1, y1, x2, y2, col=ACC, w=18, op=1):
    """A fat arrow from (x1, y1) to (x2, y2) with a navy outline."""
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 40 * math.cos(a), y2 - 40 * math.sin(a); s, c = math.sin(a), math.cos(a)
    return (f'<g id="{pid}" opacity="{op}"><path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{NAVY}" stroke-width="{w + 14}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2} L{hx - 36 * s:.0f} {hy + 36 * c:.0f} L{hx + 36 * s:.0f} {hy - 36 * c:.0f}Z" fill="{col}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>')


# ================================================================== places
def bg_gsky(p):
    """A big open sky (light blue, lighter near the hills), soft clouds, far blue hills low down, a green hilltop from y 880 on the left where
    Gizmo stands, a few flowers. The sky runs to y 1100 so no strip of another colour shows in a tall 9:16 view."""
    far = (_grad(f"{p}s", "#5d9be8", "#d4efff") + f'<rect x="-600" y="-1100" width="3120" height="2300" fill="url(#{p}s)"/>'
           + "".join(f'<g transform="translate({x} {y}) scale({s})" opacity=".95"><ellipse cx="0" cy="0" rx="150" ry="48" fill="#fff"/><ellipse cx="70" cy="-30" rx="90" ry="46" fill="#fff"/><ellipse cx="-70" cy="-14" rx="70" ry="36" fill="#fff"/></g>'
                     for x, y, s in ((200, 120, 1.0), (1500, 70, .9), (900, -120, .7), (2200, 200, .8), (-300, 360, .7)))
           + f'<path d="M-600 900 C-100 840 500 870 1000 860 S1900 830 2520 870 V1300 H-600Z" fill="#9fc4ea"/>')
    mid = f'<path d="M-600 960 C300 930 1100 950 1700 935 S2300 945 2520 950 V2200 H-600Z" fill="#7fb07a"/>'
    near = (f'<path d="M-600 860 C-200 830 300 820 700 845 C1000 870 1200 960 1400 1300 L1400 2200 H-600Z" fill="#5fb85f"/>'
            f'<path d="M-600 864 C-200 834 300 824 700 849" stroke="#4a9e4a" stroke-width="8" fill="none"/>'
            + "".join(f'<g transform="translate({x} {y})"><path d="M0 0 v-40" stroke="#3f9e3c" stroke-width="7"/><circle cx="0" cy="-48" r="16" fill="{c}"/><circle cx="0" cy="-48" r="6" fill="{SUN}"/></g>'
                      for x, y, c in ((-200, 960, "#ff7aa2"), (120, 1000, "#fff"), (820, 1010, ACC)))
            + "".join(f'<path d="M{x} 1080 l-8 -30 M{x + 10} 1080 l2 -36 M{x + 20} 1080 l12 -28" stroke="#3f9e3c" stroke-width="7" stroke-linecap="round"/>' for x in range(-560, 1000, 110)))
    return far, mid, near


def bg_glake(p):
    """A calm lake on a sunny day: sky to y 1100, far green hills, the lake from y 640 with soft ripples, reeds at the sides, a sandy shore
    from y 820 where Gizmo stands and the pelican runs."""
    far = (_grad(f"{p}s", "#6aa8ee", "#d8f1ff") + f'<rect x="-600" y="-1100" width="3120" height="2300" fill="url(#{p}s)"/>'
           + f'<g transform="translate(1250 110)"><ellipse rx="140" ry="44" fill="#fff"/><ellipse cx="70" cy="-26" rx="80" ry="40" fill="#fff"/></g>'
           + f'<g transform="translate(300 60) scale(.8)"><ellipse rx="140" ry="44" fill="#fff"/><ellipse cx="-60" cy="-24" rx="80" ry="40" fill="#fff"/></g>'
           + f'<path d="M-600 610 C-100 540 500 580 1000 560 S1900 540 2520 600 V700 H-600Z" fill="#78b86e"/>')
    mid = (f'<rect x="-600" y="640" width="3120" height="240" fill="#5fb3e6"/>'
           + "".join(f'<path d="M{x} {y} q30 -10 60 0 t60 0" stroke="#bfe6fb" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((-200, 690), (300, 740), (800, 700), (1300, 760), (1800, 700), (2200, 750), (500, 800), (1600, 810)))
           + "".join(f'<path d="M{x} 860 q-6 -110 {d} -170" stroke="#3f8f4a" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, d in ((-420, -20), (-380, 10), (-340, 30), (2240, -30), (2280, 0), (2320, 20))))
    near = (f'<path d="M-600 830 C200 815 1200 825 2520 835 V2000 H-600Z" fill="#f1d9a0"/>'
            f'<path d="M-600 834 C200 819 1200 829 2520 839" stroke="#e0c17c" stroke-width="9" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#e3c487"/>' for x, y, r in ((-300, 1000, 30), (260, 1060, 22), (1400, 1020, 26), (2000, 1080, 30))))
    return far, mid, near


art.BG.update({"gsky": bg_gsky, "glake": bg_glake})
art.PLACE.update({"gsky": "the open sky over the hill", "glake": "the lake shore"})


# ================================================================== the flying bird (side view, facing right)
def _wing(pid, col, line, up=1):
    """A wing raised above the shoulder (0, -40), its long tip feathers at the top; the engine flips it with scaleY around (0, -40) to flap."""
    tips = "".join(f'<path d="M{x0} {y0} q{dx * .4:.0f} -60 {dx} -95 q12 18 2 60Z" fill="{col}" stroke="{line}" stroke-width="7" stroke-linejoin="round"/>' for x0, y0, dx in ((-70, -230, -60), (-35, -250, -40), (0, -262, -16), (30, -262, 6)))
    return (f'<g id="{pid}">{tips}<path d="M-40 -40 C-110 -90 -110 -200 -70 -240 C-30 -270 30 -275 60 -250 C80 -200 60 -110 40 -40Z" fill="{col}" stroke="{line}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-50 -120 q40 -14 90 0 M-56 -170 q46 -16 100 0" stroke="#fff" stroke-width="7" fill="none" opacity=".35" stroke-linecap="round"/></g>')


def flybird(pid, body="#4f86e8", belly="#cfe3ff", wing="#3567c4", beak="#f08a24", kind="small", arrows=True):
    """A bird flying to the right, middle of the body at (0, 0), about 460 wide and 300 tall with the wing up. Parts: -wing (near wing) and
    -wing2 (far wing; the engine flaps both with scaleY around (0, -40)), -tail (fan behind, origin (-110, 0)), -chest (the big chest muscle,
    a glow, opacity 0), -down (three air arrows under the bird pointing down, opacity 0), -lift (a big yellow arrow up, opacity 0), -fwd (an
    arrow forward, opacity 0), -legs (pelican only: two legs that the engine swings, origin at the hips). kind "pelican": white with a long
    beak and pouch, legs down."""
    pel = kind == "pelican"
    line = NAVY
    tail = (f'<g id="{pid}-tail">' + "".join(f'<path d="M-100 {y0} L-235 {y1} L-225 {y1 + 34} Z" fill="{wing}" stroke="{line}" stroke-width="7" stroke-linejoin="round"/>' for y0, y1 in ((-10, -50), (0, -14), (10, 22))) + '</g>')
    legs = ""
    if pel:
        legs = "".join(f'<g id="{pid}-leg{n}"><path d="M{x} 50 L{x} 160" stroke="#f08a24" stroke-width="12" stroke-linecap="round"/><path d="M{x - 6} 160 l34 6 l-30 10 Z" fill="#f08a24" stroke="#c0601a" stroke-width="5"/></g>' for n, x in (("L", -20), ("R", 30)))
    hx, hy, hr = (110, -55, 54) if not pel else (120, -80, 50)
    head = f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{body}" stroke="{line}" stroke-width="8"/>'
    if pel:
        head += (f'<path d="M{hx + 20} {hy - 8} L{hx + 250} {hy + 14} L{hx + 30} {hy + 20} Z" fill="{beak}" stroke="{line}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M{hx + 30} {hy + 20} Q{hx + 120} {hy + 90} {hx + 230} {hy + 18}" fill="#ffc98a" stroke="{line}" stroke-width="7"/>')
    else:
        head += f'<path d="M{hx + 44} {hy - 14} L{hx + 100} {hy + 2} L{hx + 44} {hy + 16} Z" fill="{beak}" stroke="{line}" stroke-width="7" stroke-linejoin="round"/>'
    head += (f'<circle cx="{hx + 18}" cy="{hy - 14}" r="12" fill="{NAVY}"/><circle cx="{hx + 14}" cy="{hy - 18}" r="4" fill="#fff"/>'
             f'<ellipse cx="{hx + 6}" cy="{hy + 18}" rx="12" ry="7" fill="#ff8fb1" opacity=".8"/>')
    bod = (f'<ellipse cx="0" cy="0" rx="125" ry="72" fill="{body}" stroke="{line}" stroke-width="9"/>'
           f'<ellipse cx="30" cy="22" rx="80" ry="42" fill="{belly}"/>')
    chest = f'<g id="{pid}-chest" opacity="0"><ellipse cx="52" cy="18" rx="62" ry="44" fill="#ff6f6f" opacity=".75" stroke="{SUN}" stroke-width="8"/></g>'
    arr = ""
    if arrows:
        arr = (f'<g id="{pid}-down" opacity="0">' + "".join(arrow(f"{pid}-d{k}", x, 110, x, 220, AIR, 16) for k, x in enumerate((-80, 10, 100))) + '</g>'
               + f'<g id="{pid}-lift" opacity="0">{arrow(pid + "-la", 0, -330, 0, -450, SUN, 24)}</g>'
               + f'<g id="{pid}-fwd" opacity="0">{arrow(pid + "-fa", 250, 40, 420, 40, SUN, 22)}</g>')
    w2 = f'<g opacity=".85">{_wing(pid + "-wing2", "#2a52a0" if not pel else "#c9ced8", line)}</g>'
    return (f'<g id="{pid}">{arr}{w2}{tail}{legs}{bod}{chest}{head}{_wing(pid + "-wing", wing if not pel else "#e6e9f0", line)}</g>')


def pelican(pid): return flybird(pid, body="#f7f7f2", belly="#ffffff", wing="#e6e9f0", beak="#f6b445", kind="pelican", arrows=False)
def bluebird(pid): return flybird(pid)
def bluebird_plain(pid): return flybird(pid, arrows=False)
def sparrow(pid): return flybird(pid, body="#c98a4a", belly="#f4dcb8", wing="#9a6232", arrows=False)


# ================================================================== the long wing-tip feathers, closed and open
def _fan(pid, angles, width, col="#3567c4"):
    """Long flight feathers fanning to the right from (-120, 0), one per angle."""
    out = ""
    for k, a in enumerate(angles):
        out += (f'<g transform="rotate({a} -120 0)"><path d="M-120 {-width / 2:.0f} L300 {-width / 2 + 6:.0f} Q360 0 300 {width / 2 - 6:.0f} L-120 {width / 2:.0f} Z" fill="{col}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M-120 0 L320 0" stroke="#cfe3ff" stroke-width="6" stroke-linecap="round"/></g>')
    return out


def tipfeathers(pid):
    """The tip of a wing seen from the side, about 900 wide: the wing's base at the left, six long feathers to the right. -closed: the feathers
    overlap (opacity 1) with three air arrows under them pushed down (-push, opacity 0); -open: the same feathers turned apart with gaps
    (opacity 0) and air arrows slipping up through the gaps (-thru, opacity 0); -dn / -up: a big arrow at the left saying which way the wing
    moves (opacity 0)."""
    base = (f'<path d="M-420 -90 C-330 -140 -200 -120 -110 -70 L-110 70 C-200 120 -330 130 -420 90 Z" fill="#4f86e8" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-380 -40 q60 -20 120 0 M-380 30 q60 -20 120 0" stroke="#fff" stroke-width="7" fill="none" opacity=".35" stroke-linecap="round"/>')
    closed = f'<g id="{pid}-closed">' + _fan(pid, (-16, -10, -4, 2, 8, 14), 70) + '</g>'
    opn = f'<g id="{pid}-open" opacity="0">' + _fan(pid, (-33, -20, -7, 6, 19, 32), 42) + '</g>'
    push = f'<g id="{pid}-push" opacity="0">' + "".join(arrow(f"{pid}-p{k}", x, 80, x, 200, AIR, 16) for k, x in enumerate((0, 130, 260))) + '</g>'
    thru = f'<g id="{pid}-thru" opacity="0">' + "".join(arrow(f"{pid}-t{k}", x, 170, x + dx, -200, AIR, 14) for k, (x, dx) in enumerate(((120, 30), (230, 60), (330, 90)))) + '</g>'
    dn = f'<g id="{pid}-dn" opacity="0">{arrow(pid + "-dna", -560, -120, -560, 120, SUN, 26)}</g>'
    up = f'<g id="{pid}-up" opacity="0">{arrow(pid + "-upa", -560, 120, -560, -120, SUN, 26)}</g>'
    return f'<g id="{pid}">{base}{closed}{opn}{push}{thru}{dn}{up}</g>'


# ================================================================== a bird bone, whole and cut open
def _boneshape(fill, line, sw=10):
    return (f'<path d="M-330 -45 L330 -45 C360 -110 450 -100 455 -40 C500 -30 500 30 455 40 C450 100 360 110 330 45 L-330 45 C-360 110 -450 100 -455 40 C-500 30 -500 -30 -455 -40 C-450 -100 -360 -110 -330 -45 Z" '
            f'fill="{fill}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round"/>')


def bone(pid):
    """A bird bone lying flat, about 1000 wide, middle at (0, 0). -whole: the bone outside (opacity 1). -cut: the same bone cut open along its
    length (opacity 0): a thin wall, light-blue air spaces inside, thin criss-cross struts (-struts) holding it strong."""
    BONE = "#f6edd6"; LINE = "#b39a64"
    whole = f'<g id="{pid}-whole">{_boneshape(BONE, LINE)}<path d="M-300 -18 H260" stroke="#fff" stroke-width="12" opacity=".6" stroke-linecap="round"/></g>'
    struts = "".join(f'<path d="M{x} -30 L{x + 70} 30 M{x + 70} -30 L{x} 30" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>' for x in range(-320, 320, 90))
    cut = (f'<g id="{pid}-cut" opacity="0">{_boneshape(BONE, LINE)}'
           f'<path d="M-330 -28 L330 -28 C350 -60 400 -60 420 -30 C440 -10 440 10 420 30 C400 60 350 60 330 28 L-330 28 C-350 60 -400 60 -420 30 C-440 10 -440 -10 -420 -30 C-400 -60 -350 -60 -330 -28 Z" fill="#dff3ff" stroke="{LINE}" stroke-width="6"/>'
           f'<g id="{pid}-struts">{struts}</g></g>')
    return f'<g id="{pid}">{whole}{cut}</g>'


# ================================================================== the wing seen from the side: air over the curved top
def airfoil(pid):
    """A wing cut across, seen from the side, about 900 wide, middle at (0, 0): front (round) at the left, curved top, thin back edge at the
    right. -foil: the wing (the engine tips it with rotation around (0, 0)). -top: three air lines curving over the top (opacity 0); -bot: three
    straighter air lines under it (opacity 0); -push: small yellow arrows under the wing pushing up (opacity 0); -lift: a big arrow up (opacity 0)."""
    foil = (f'<g id="{pid}-foil"><path d="M-400 10 C-410 -60 -320 -120 -160 -125 C40 -130 260 -70 430 10 C260 0 40 20 -160 30 C-300 36 -395 40 -400 10 Z" fill="#4f86e8" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-330 -40 C-200 -90 0 -90 200 -50" stroke="#fff" stroke-width="10" fill="none" opacity=".4" stroke-linecap="round"/></g>')
    top = (f'<g id="{pid}-top" opacity="0">' + "".join(f'<path d="M-560 {y0} C-420 {y0 - 10} -360 {y0 - 90 - d} -160 {y0 - 95 - d} C60 {y0 - 100 - d} 300 {y0 - 40} 560 {y0 + 20}" stroke="{AIR}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="70 34"/>'
                                                       for y0, d in ((-60, 0), (-120, 25), (-180, 45))) + arrow(pid + "-ta", 500, 10, 600, 40, AIR, 12) + '</g>')
    bot = (f'<g id="{pid}-bot" opacity="0">' + "".join(f'<path d="M-560 {y} C-200 {y + 10} 200 {y + 10} 560 {y + 20}" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="40 40"/>' for y in (90, 150, 210)) + '</g>')
    push = f'<g id="{pid}-push" opacity="0">' + "".join(arrow(f"{pid}-u{k}", x, 150, x, 70, SUN, 14) for k, x in enumerate((-250, -60, 130))) + '</g>'
    lift = f'<g id="{pid}-lift" opacity="0">{arrow(pid + "-la", -60, -170, -60, -380, SUN, 26)}</g>'
    return f'<g id="{pid}">{bot}{push}{foil}{top}{lift}</g>'


# ================================================================== a bird seen from above: the tail steers
def topbird(pid):
    """A bird flying up the picture, seen from above, middle at (0, 0), about 720 wide. -b: the whole bird (the engine turns it with rotation
    around (0, 0)); -tail: the tail fan (origin (0, 110): scaleX spreads it, rotation twists it); -tl / -tr: curved arrows to the left and to
    the right (opacity 0)."""
    wing = lambda s: (f'<path d="M{20 * s} -40 C{150 * s} -90 {300 * s} -80 {360 * s} -30 C{300 * s} -10 {260 * s} 20 {230 * s} 40 C{160 * s} 30 {80 * s} 30 {20 * s} 30 Z" fill="#3567c4" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
                      f'<path d="M{120 * s} -40 L{150 * s} 30 M{200 * s} -50 L{220 * s} 34 M{280 * s} -48 L{290 * s} 16" stroke="#cfe3ff" stroke-width="6" opacity=".6"/>')
    tail = (f'<g id="{pid}-tail">' + "".join(f'<path d="M0 100 L{x} 240 L{x + 30 * (1 if x >= 0 else -1) if x else 18} 236 Z" fill="#2a52a0" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>' for x in (-70, -35, 0, 35, 70))
            + f'<path d="M-80 240 Q0 270 80 240 L60 200 L-60 200 Z" fill="#2a52a0" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/></g>')
    body = (f'<ellipse cx="0" cy="10" rx="62" ry="125" fill="#4f86e8" stroke="{NAVY}" stroke-width="9"/>'
            f'<circle cx="0" cy="-130" r="52" fill="#4f86e8" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-16 -176 L0 -216 L16 -176 Z" fill="#f08a24" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="-24" cy="-146" r="9" fill="{NAVY}"/><circle cx="24" cy="-146" r="9" fill="{NAVY}"/>')
    tl = f'<g id="{pid}-tl" opacity="0"><path d="M-120 -260 C-260 -330 -420 -280 -470 -150" stroke="{NAVY}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M-120 -260 C-260 -330 -420 -280 -470 -150" stroke="{SUN}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M-510 -170 L-470 -110 L-430 -180 Z" fill="{SUN}" stroke="{NAVY}" stroke-width="8"/></g>'
    tr = f'<g id="{pid}-tr" opacity="0"><path d="M120 -260 C260 -330 420 -280 470 -150" stroke="{NAVY}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M120 -260 C260 -330 420 -280 470 -150" stroke="{SUN}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M510 -170 L470 -110 L430 -180 Z" fill="{SUN}" stroke="{NAVY}" stroke-width="8"/></g>'
    return f'<g id="{pid}">{tl}{tr}<g id="{pid}-b">{tail}{wing(-1)}{wing(1)}{body}</g></g>'


# ================================================================== a perch to land on
def perch(pid):
    """A wooden post with a round perch bar on top (the bar's top at y -300), standing on y 0, about 260 wide."""
    return (f'<g id="{pid}"><rect x="-26" y="-290" width="52" height="300" rx="10" fill="#b07a42" stroke="#6e4526" stroke-width="8"/>'
            f'<rect x="-130" y="-318" width="260" height="30" rx="15" fill="#c98a4a" stroke="#6e4526" stroke-width="8"/>'
            f'<path d="M-10 -250 v200" stroke="#d6a26a" stroke-width="8" opacity=".7"/></g>')


# ================================================================== warm air rising over sunny rocks, a big bird soaring
def bigbird(pid):
    """A big brown bird soaring, seen from the front-below, wings spread wide and still (about 640 wide), middle at (0, 0)."""
    wing = lambda s: (f'<path d="M{30 * s} -10 C{120 * s} -50 {240 * s} -60 {320 * s} -40 L{300 * s} -14 L{318 * s} -4 L{292 * s} 10 L{306 * s} 22 L{270 * s} 30 C{190 * s} 26 {100 * s} 30 {30 * s} 30 Z" '
                      f'fill="#7a5230" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>')
    return (f'<g id="{pid}">{wing(-1)}{wing(1)}<ellipse cx="0" cy="12" rx="40" ry="62" fill="#8a5f38" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="0" cy="-50" r="30" fill="#9a6e45" stroke="{NAVY}" stroke-width="8"/><path d="M-10 -36 L0 -14 L10 -36 Z" fill="{SUN}" stroke="{NAVY}" stroke-width="5"/>'
            f'<circle cx="-11" cy="-56" r="6" fill="{NAVY}"/><circle cx="11" cy="-56" r="6" fill="{NAVY}"/>'
            f'<path d="M-30 70 L0 110 L30 70 Z" fill="#7a5230" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/></g>')


def thermal(pid):
    """A board picture about 1200 wide, middle at (0, 0): warm sunny rocks along the bottom (y 230 to 330), the Sun at the top left, wavy warm
    air lines rising from the rocks (-air, the engine moves it up), and a big soaring bird (-big, at (60, -120)) that the engine lifts."""
    rocks = (f'<path d="M-600 330 L-600 260 C-520 200 -430 210 -380 250 C-320 190 -220 200 -180 250 C-120 210 -40 200 20 250 C80 196 200 200 240 250 C300 210 420 200 480 250 C530 230 580 240 600 260 L600 330 Z" fill="#d9894a" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M-500 290 q30 -16 60 0 M-100 296 q30 -16 60 0 M320 292 q30 -16 60 0" stroke="#f2b57a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    air = (f'<g id="{pid}-air">' + "".join(f'<path d="M{x} 220 c-40 -50 40 -90 0 -140 c-40 -50 40 -90 0 -140" stroke="{WARM}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>' for x in (-320, -120, 240, 440))
           + '</g>')
    return (f'<g id="{pid}"><g transform="translate(-500 -110) scale(.36)">{warm_sun(pid + "-sun")}</g>{rocks}{air}'
            f'<g id="{pid}-big" transform="translate(60 -120) scale(.8)"><g id="{pid}-bigb">{bigbird(pid + "-bb")}</g></g></g>')


# ================================================================== a hummingbird at a flower
def hummer(pid):
    """A board picture about 900 wide, middle at (0, 0): a red trumpet flower on the right (x 300), a tiny green hummingbird with a red
    throat in front of it (-bird, body at (-40, 0); the engine moves it), its two wings (-wings, the engine makes them flutter) and an arrow
    pointing backward to the left (-back, opacity 0)."""
    flower = (f'<path d="M360 330 C350 200 330 120 340 40" stroke="#3f8f4a" stroke-width="14" fill="none"/><path d="M350 200 q60 -40 110 -10 q-60 30 -110 10Z" fill="#57c078" stroke="#2f8a4a" stroke-width="6"/>'
              f'<path d="M340 40 L200 -40 C190 -70 190 -90 205 -100 L230 -70 L250 -110 L265 -70 L300 -95 C320 -60 340 -20 350 30 Z" fill="#ff4f6e" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>')
    wings = (f'<g id="{pid}-wings"><ellipse cx="-70" cy="-80" rx="34" ry="90" fill="#e8f6ff" stroke="{NAVY}" stroke-width="6" opacity=".85" transform="rotate(-30 -60 -20)"/>'
             f'<ellipse cx="-30" cy="-84" rx="30" ry="84" fill="#ffffff" stroke="{NAVY}" stroke-width="6" opacity=".7" transform="rotate(-10 -40 -20)"/></g>')
    bird = (f'<g id="{pid}-bird" transform="translate(-40 0)"><path d="M-80 10 L-170 40 L-160 0 L-175 -20 Z" fill="#2f8a4a" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>'
            f'<ellipse cx="-20" cy="0" rx="78" ry="44" fill="#3fb36a" stroke="{NAVY}" stroke-width="8" transform="rotate(-18 -20 0)"/>'
            f'<ellipse cx="20" cy="18" rx="40" ry="22" fill="#e8304f" transform="rotate(-18 20 18)"/>'
            f'<circle cx="54" cy="-40" r="36" fill="#3fb36a" stroke="{NAVY}" stroke-width="8"/><path d="M84 -46 L210 -64 L86 -34 Z" fill="#2b2b3a" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="66" cy="-48" r="8" fill="{NAVY}"/><circle cx="63" cy="-51" r="3" fill="#fff"/>{wings}</g>')
    back = f'<g id="{pid}-back" opacity="0">{arrow(pid + "-ba", -150, 150, -420, 150, SUN, 24)}</g>'
    return f'<g id="{pid}">{flower}{back}{bird}</g>'
