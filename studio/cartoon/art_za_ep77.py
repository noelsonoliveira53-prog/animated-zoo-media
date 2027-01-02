"""Pictures for za_ep77 "Who Is Standing on Top of the Haystack?" (Farm week, Dec 23 2026). New places and new props only: no character,
place or older prop is drawn differently (Clover is art2.lamb as it is, Milo is art.py's; "farm" is art2's, "farm_gold" art_za_ep16's,
"bigtree" art_za_ep18's, all as they are).

The little goat (a kid) is drawn from what was read on Dec 23 2026 (quotes in episodes/za_ep77.py): split hooves, each in two parts
(Oakland Zoo, Kiddle, EBSCO), a hard outer edge and a softer inner pad (EBSCO, A-Z Animals); small and agile. Its colours, the big eyes,
the smile, the horn buds and the exact shapes are a cartoon (round pupils: the cartoon's eyes, not a claim about goats' eyes).

Props (drawn IN FRONT of the actors, in the order they are listed):
  goat(left)     returns a prop: the kid goat standing, side view, facing RIGHT (left=True: facing left, the mirror inside), hooves on y 0,
                 about 400 long and 420 tall at scale 1. Parts: -in (all of it: hop it), -body (turn round the back hooves to stand up),
                 -head (turn round the neck: nod, nudge, munch), -jaw (munch), -legf / -legb (front and back legs: step), -tail (wag),
                 -eye (-lid: opacity 1 = shut), -hay (a tuft of hay in its mouth, opacity 0).
  stack(p)       the haystack: bales of hay in a pyramid (3, then 2, then 1), 1140 wide and 660 tall at scale 1, anchored at the middle of
                 its bottom. TOP = the middle of its top at scale 1; STEP1 / STEP2 = the middles of the top of the first and second row.
  ball(p)        Clover's red ball (r 90 at scale 1), anchored at its bottom; -in (spin it).
  ladder(p)      a wooden ladder with thin round steps, about 640 tall, anchored at the middle of its feet; -in (wobble round the feet).
  slide(p)       little hay bits and swish lines where hooves slide (-in: pop it).
  hoofboard(p)   the picture board: a goat's hoof from below, big: two toes, the hard edge (-rim), the soft pad (-pad); beside it a little
                 goat hoof on a rock (-rock). About 1560 x 820, anchored at its middle.
  branch(p)      a leafy branch hanging from the top of the goat yard's tree, anchored at its tip; -in (sway); -leaf (the leaf that is eaten).
  goat_thumb(p)  the thumbnail: the haystack with the goat on top, the red ball by its hoof.
Places:
  "goatyard"     the goats' corner of the farm: sky, hills, a little goat shed, a fence, a big round boulder (top at BOULDER_TOP) and a log,
                 the low branch of a tree at the left.
  "haystack"     art2's farm (barn, fence, fields) as it is, with the haystack (stack) drawn in front of the fields at SX, SY, scale SS:
                 the top of the haystack at y SY + TOP[1] * SS = 422; the rows' tops at 774 and 598.
  "haystack_gold" the same under art_za_ep16's sunset sky and gold light.
"""
import math, random
import art, art2
from art import INK, eye
import art_za_ep16 as A16

FUR, FURD, FURL, BLAZE, LINE = "#c98a4e", "#a86c38", "#e0ab72", "#fff4e2", "#4a2e16"
HOOF, PAD, HORN = "#3a2a20", "#e9b9a4", "#d9d2c4"
HAY, HAYD, HAYL = "#f0cf6a", "#b08a2c", "#f8e49a"
TOP = (0, -660)                  # the top of the haystack at scale 1
STEP1 = (0, -220)                # the top of the bottom row
STEP2 = (0, -440)                # the top of the middle row
BOULDER_TOP = (1280, 690)        # where a goat stands on the boulder in "goatyard"


def _ol(shapes, w=8, c=LINE): return f'<g fill="{c}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _leg(x, top, col, name, p):
    """one leg from the body (top) down to a split hoof on y 0"""
    sh = f'<rect x="{x - 15}" y="{top}" width="30" height="{-top - 28}" rx="13"/>'
    hoof = (f'<path d="M{x - 18} -32 L{x + 20} -32 L{x + 22} 0 L{x - 20} 0Z" fill="{HOOF}"/>'
            f'<path d="M{x + 1} -30 L{x + 2} 0" stroke="{FURL}" stroke-width="5"/>')
    return f'<g id="{p}-{name}">{_ol(sh, 6)}<rect x="{x - 15}" y="{top}" width="30" height="{-top - 28}" rx="13" fill="{col}"/>{hoof}</g>'


def _goat(p, hay=False):
    body_d = "M-170 -250 C-190 -330 -120 -360 -20 -356 C80 -360 150 -340 168 -290 C184 -240 160 -186 90 -178 C0 -170 -110 -172 -150 -190 C-176 -204 -178 -228 -170 -250Z"
    tail = f'<g id="{p}-tail"><path d="M-170 -300 C-200 -330 -210 -366 -196 -380 C-180 -372 -170 -340 -160 -312Z" fill="{FURD}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/></g>'
    body = (_ol(f'<path d="{body_d}"/>', 8) + f'<path d="{body_d}" fill="{FUR}"/>'
            f'<path d="M-120 -200 C-40 -186 60 -186 130 -198 C110 -176 -90 -170 -120 -200Z" fill="{BLAZE}" opacity=".9"/>'
            f'<path d="M-60 -330 q20 -10 40 0 M10 -336 q20 -10 40 0 M-110 -300 q18 -8 36 0" stroke="{FURL}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # the head, round the neck point (150, -330)
    hx, hy = 210, -400
    EARF = f"M{hx - 20} {hy - 40} C{hx - 60} {hy - 80} {hx - 100} {hy - 84} {hx - 118} {hy - 70} C{hx - 100} {hy - 50} {hx - 60} {hy - 36} {hx - 26} {hy - 22}Z"
    EARN = f"M{hx - 14} {hy - 14} C{hx - 60} {hy - 24} {hx - 104} {hy - 4} {hx - 120} {hy + 18} C{hx - 96} {hy + 32} {hx - 50} {hy + 20} {hx - 12} {hy + 8}Z"
    ear = lambda sx: f'<path d="M{hx + sx * 30} {hy - 30} C{hx + sx * 80} {hy - 40} {hx + sx * 112} {hy - 20} {hx + sx * 118} {hy - 2} C{hx + sx * 96} {hy + 4} {hx + sx * 60} {hy - 4} {hx + sx * 30} {hy - 10}Z"'
    head = (f'<path d="M140 -320 C150 -370 170 -400 190 -410 L220 -360 C200 -330 186 -300 170 -280Z" fill="{FUR}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            + _ol(f'<path d="{EARF}"/>', 6) + f'<path d="{EARF}" fill="{FURD}"/>'
            + f'<path d="M{hx - 16} {hy - 58} C{hx - 22} {hy - 86} {hx - 10} {hy - 100} {hx} {hy - 102} C{hx + 6} {hy - 90} {hx + 6} {hy - 70} {hx + 4} {hy - 56}Z" fill="{HORN}" stroke="{LINE}" stroke-width="6"/>'
            + f'<path d="M{hx + 26} {hy - 56} C{hx + 24} {hy - 84} {hx + 36} {hy - 98} {hx + 46} {hy - 100} C{hx + 52} {hy - 88} {hx + 50} {hy - 68} {hx + 46} {hy - 54}Z" fill="{HORN}" stroke="{LINE}" stroke-width="6"/>'
            + _ol(f'<ellipse cx="{hx + 6}" cy="{hy}" rx="70" ry="62"/><ellipse cx="{hx + 66}" cy="{hy + 34}" rx="48" ry="38"/>', 7)
            + f'<ellipse cx="{hx + 6}" cy="{hy}" rx="70" ry="62" fill="{FUR}"/><ellipse cx="{hx + 66}" cy="{hy + 34}" rx="48" ry="38" fill="{FURL}"/>'
            + f'<path d="M{hx - 6} {hy - 56} C{hx + 20} {hy - 40} {hx + 50} {hy} {hx + 80} {hy + 10} C{hx + 60} {hy + 20} {hx + 20} {hy} {hx - 6} {hy - 56}Z" fill="{BLAZE}"/>'
            + eye(p + "-eye", hx + 20, hy - 12, 20, iris="#6a4a1e", lid=FUR)
            + f'<ellipse cx="{hx + 96}" cy="{hy + 26}" rx="8" ry="6" fill="{LINE}"/>'
            + f'<g id="{p}-jaw"><path d="M{hx + 58} {hy + 52} q22 12 44 -4" stroke="{LINE}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            + f'<g id="{p}-hay" opacity="{1 if hay else 0}"><path d="M{hx + 70} {hy + 56} l60 -14 M{hx + 66} {hy + 60} l64 6 M{hx + 74} {hy + 52} l50 -30" stroke="{HAY}" stroke-width="8" stroke-linecap="round"/>'
            + f'<path d="M{hx + 70} {hy + 56} l60 -14" stroke="{HAYD}" stroke-width="3" stroke-linecap="round"/></g></g>'
            + f'<g id="{p}-ear">' + _ol(f'<path d="{EARN}"/>', 6) + f'<path d="{EARN}" fill="{FURL}"/></g>'
            + f'<ellipse cx="{hx + 30}" cy="{hy + 22}" rx="12" ry="8" fill="#ff9ab0" opacity=".6"/>')
    g = (f'<g id="{p}-body">{tail}<g id="{p}-far">{_leg(-120, -210, FURD, "legb2", p)}{_leg(70, -200, FURD, "legf2", p)}</g>'
         f'{body}{_leg(-70, -200, FUR, "legb", p)}{_leg(122, -210, FUR, "legf", p)}<g id="{p}-head">{head}</g></g>')
    return g


def goat(left=False, hay=False):
    def fn(p):
        g = _goat(p, hay)
        if left: g = f'<g transform="scale(-1 1)">{g}</g>'
        return f'<g id="{p}"><g id="{p}-in">{g}</g></g>'
    return fn


def _bale(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-220" width="380" height="220" rx="26" fill="{HAY}" stroke="{HAYD}" stroke-width="12"/>'
            f'<path d="M-170 -150 H170 M-170 -76 H170" stroke="#d9b24a" stroke-width="10"/><path d="M-150 -196 l40 -6 M60 -40 l46 4 M-40 -110 l36 -8 M100 -180 l30 6" stroke="{HAYL}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-70 -220 V0 M70 -220 V0" stroke="#9a3a2a" stroke-width="10"/></g>')


def stack(p):
    bales = (_bale(-380, 0) + _bale(0, 0) + _bale(380, 0) + _bale(-190, -220) + _bale(190, -220) + _bale(0, -440))
    tufts = "".join(f'<path d="M{x} {y} l{dx} -26 M{x + 16} {y} l{dx // 2} -30" stroke="{HAYD}" stroke-width="7" stroke-linecap="round"/>' for x, y, dx in ((-500, 0, -14), (420, 2, 16), (-260, -440, -10), (230, -440, 12), (-110, -660, -10), (90, -660, 12)))
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="620" ry="34" fill="#000" opacity=".12"/>{bales}{tufts}</g>'


def ball(p):
    b = ('<circle cx="0" cy="-90" r="90" fill="#ff4a3d" stroke="#5a1a12" stroke-width="10"/>'
         '<path d="M-86 -110 C-40 -70 40 -70 86 -110" stroke="#fff3c0" stroke-width="16" fill="none" stroke-linecap="round"/>'
         '<circle cx="-34" cy="-130" r="16" fill="#fff" opacity=".7"/>')
    return f'<g id="{p}"><g id="{p}-in">{b}</g></g>'


def ladder(p):
    rails = (f'<path d="M-110 0 L-70 -640 M110 0 L70 -640" stroke="{LINE}" stroke-width="40" stroke-linecap="round"/>'
             f'<path d="M-110 0 L-70 -640 M110 0 L70 -640" stroke="#b9814f" stroke-width="26" stroke-linecap="round"/>')
    rungs = "".join(f'<path d="M{-110 + 40 * t:.0f} {-640 * t:.0f} H{110 - 40 * t:.0f}" stroke="{LINE}" stroke-width="20" stroke-linecap="round"/>'
                    f'<path d="M{-110 + 40 * t:.0f} {-640 * t:.0f} H{110 - 40 * t:.0f}" stroke="#d9a46a" stroke-width="10" stroke-linecap="round"/>' for t in (.14, .3, .46, .62, .78, .94))
    return f'<g id="{p}"><g id="{p}-in">{rails}{rungs}</g></g>'


def slide(p):
    bits = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{HAYD}" stroke-width="8" stroke-linecap="round"/>' for x, y, dx, dy in ((-60, -40, -30, -20), (40, -60, 28, -24), (-10, -90, -6, -30), (70, -20, 30, 6)))
    sw = '<path d="M-90 -10 q-30 -40 -10 -90 M90 -10 q30 -40 10 -90" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}"><g id="{p}-in">{bits}{sw}</g></g>'


def hoofboard(p):
    box = f'<rect x="-780" y="-410" width="1560" height="820" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><rect x="-766" y="-396" width="1532" height="792" rx="24" fill="#eaf6e0"/>'
    # the hoof from below: two toes side by side, each a hard rim round a soft pad
    toe = lambda sx, k: (f'<g id="{p}-toe{k}"><path d="M{sx * 24} -290 C{sx * 150} -290 {sx * 230} -160 {sx * 230} 40 C{sx * 230} 230 {sx * 150} 290 {sx * 60} 290 C{sx * 30} 290 {sx * 24} 260 {sx * 24} 220Z" fill="{HOOF}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
                         f'<path d="M{sx * 60} -220 C{sx * 140} -210 {sx * 180} -110 {sx * 180} 40 C{sx * 180} 180 {sx * 130} 236 {sx * 80} 236 C{sx * 64} 236 {sx * 60} 220 {sx * 60} 200Z" fill="{PAD}"/></g>')
    rim = (f'<g id="{p}-rim" opacity="0"><path d="M24 -290 C150 -290 230 -160 230 40 C230 230 150 290 60 290 M-24 -290 C-150 -290 -230 -160 -230 40 C-230 230 -150 290 -60 290"'
           f' stroke="#ffd23f" stroke-width="22" fill="none" stroke-linecap="round" opacity=".95"/></g>')
    pad = (f'<g id="{p}-pad" opacity="0"><ellipse cx="120" cy="20" rx="62" ry="160" fill="#fff" opacity=".45"/><ellipse cx="-120" cy="20" rx="62" ry="160" fill="#fff" opacity=".45"/></g>')
    hoof = f'<g transform="translate(-330 0) scale(1.15)">{toe(1, 0)}{toe(-1, 1)}{rim}{pad}</g>'
    # beside it: a little goat's leg on a bumpy rock
    rock = (f'<g id="{p}-rock" transform="translate(400 210)"><path d="M-300 120 C-280 -20 -180 -90 -60 -80 C40 -130 170 -90 230 -10 C280 40 290 90 290 120Z" fill="#a9a7b6" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-160 -40 q30 -20 60 0 M60 -70 q30 -14 60 6" stroke="#cfcdd9" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(-20 -92)"><rect x="-30" y="-420" width="60" height="370" rx="26" fill="{FUR}" stroke="{LINE}" stroke-width="9"/>'
            f'<path d="M-40 -70 L40 -70 L46 0 L-46 0Z" fill="{HOOF}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M0 -66 L0 0" stroke="{FURL}" stroke-width="8"/></g></g>')
    return f'<g id="{p}">{box}{hoof}{rock}</g>'


def branch(p):
    leaf = lambda x, y, a, k="": f'<g{k}><path d="M{x} {y} c20 -30 60 -30 80 0 c-20 30 -60 30 -80 0Z" fill="#5aaa46" stroke="#3a7a2c" stroke-width="5" transform="rotate({a} {x} {y})"/></g>'
    br = f'<path d="M-700 -400 C-500 -300 -260 -160 0 0" stroke="#7a4f2a" stroke-width="34" fill="none" stroke-linecap="round"/>'
    leaves = "".join(leaf(x, y, a) for x, y, a in ((-560, -330, 30), (-420, -250, -20), (-300, -180, 40), (-180, -110, -10), (-80, -50, 30)))
    return f'<g id="{p}"><g id="{p}-in">{br}{leaves}<g id="{p}-leaf">{leaf(-10, -6, 60)}{leaf(-30, 10, -40)}</g></g></g>'


def goat_thumb(p):
    g = _goat(p + "g")
    return (f'<g id="{p}"><g transform="scale(.8)">{stack(p + "s")}</g>'
            f'<g transform="translate(-30 -528) scale(.8)">{g}</g>'
            f'<g transform="translate(150 -528) scale(.62)">{ball(p + "b")}</g></g>')


# ------------------------------------------------------------------ places
def bg_goatyard(p):
    far = (art._sky(p, "#8fd8ff", "#eaf8ff") + art._sun(p + "sun", 1640, 180, 80) + art._cloud(p + "c1", 700, 150, .8) + art._cloud(p + "c2", 1200, 90, .5)
           + '<path d="M-500 700 C0 590 500 650 900 620 S1700 590 2420 680 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(1760, 700, .34))
    shed = ('<g transform="translate(560 830)"><path d="M-170 0 V-200 L0 -300 L170 -200 V0Z" fill="#c89a62" stroke="#7a4f2a" stroke-width="10" stroke-linejoin="round"/>'
            '<path d="M-200 -190 L0 -320 L200 -190" stroke="#9a3a2a" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M-56 0 V-120 Q0 -160 56 -120 V0Z" fill="#7a4f2a"/></g>')
    fence = ("".join(f'<rect x="{x}" y="716" width="18" height="100" rx="6" fill="#f2e6c8"/>' for x in range(800, 2400, 130))
             + '<rect x="780" y="736" width="1660" height="16" rx="6" fill="#f2e6c8"/><rect x="780" y="778" width="1660" height="16" rx="6" fill="#f2e6c8"/>')
    tree = ('<g transform="translate(-60 900)"><path d="M-60 0 Q-40 -260 -50 -560 L50 -560 Q40 -260 60 0Z" fill="#8a5a34"/>'
            '<circle cx="-60" cy="-720" r="240" fill="#4f9a3c"/><circle cx="200" cy="-700" r="200" fill="#5aaa46"/><circle cx="60" cy="-860" r="200" fill="#66b850"/></g>')
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence + shed + tree
    bx, by = BOULDER_TOP
    boulder = (f'<path d="M{bx - 260} 960 C{bx - 270} 820 {bx - 150} {by + 10} {bx} {by} C{bx + 150} {by + 10} {bx + 270} 820 {bx + 260} 960Z" fill="#a9a7b6" stroke="#6f6d80" stroke-width="12" stroke-linejoin="round"/>'
               f'<path d="M{bx - 150} {by + 80} q40 -24 90 -8 M{bx + 40} {by + 120} q40 -20 80 0" stroke="#cfcdd9" stroke-width="12" fill="none" stroke-linecap="round"/>')
    log = ('<g transform="translate(1820 960)"><rect x="-200" y="-110" width="400" height="110" rx="55" fill="#9a6a3e" stroke="#6a4128" stroke-width="10"/>'
           '<ellipse cx="200" cy="-55" rx="40" ry="55" fill="#d9a46a" stroke="#6a4128" stroke-width="10"/><ellipse cx="200" cy="-55" rx="18" ry="26" fill="none" stroke="#9a6a3e" stroke-width="6"/></g>')
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#7cc95e"/>' + boulder + log
            + "".join(A16._blades(x, y, s) for x, y, s in ((120, 1040, 1.1), (700, 1060, 1.0), (1560, 1060, 1.0)))
            + A16._flowers(((380, 1030, 11, "#fff"), (980, 1060, 11, "#ff7aa2"), (2000, 1050, 11, "#ffd23f"))))
    return far, mid, near


SX, SY, SS = 1200, 950, .8         # the haystack in "haystack": middle of its bottom, scale


def bg_haystack(p, eve=False):
    far, mid, near = art2.bg_farm(p)
    st = f'<g transform="translate({SX} {SY}) scale({SS})">{stack(p + "hs")}</g>'
    if not eve: return far, mid, near + st
    far = A16._sky_gold(p, (340, 520)) + '<path d="M-500 700 C0 580 500 640 900 610 S1700 580 2420 680 L2420 800 L-500 800Z" fill="#a8e08a"/>'
    return far, mid + A16.GOLD, near + st + A16.GOLD


art.BG.update({"goatyard": bg_goatyard, "haystack": bg_haystack, "haystack_gold": lambda p: bg_haystack(p, True)})
art.PLACE.update({"goatyard": "the goats' corner of the farm", "haystack": "the tall haystack on the farm", "haystack_gold": "the haystack at sunset"})
