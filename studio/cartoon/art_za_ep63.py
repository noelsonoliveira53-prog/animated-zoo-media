"""Pictures for za_ep63 "Who Is Blowing Bubbles in the Water Hole?" (Savanna week, Dec 17 2026). New places and new props only: no character,
place or older prop is drawn differently (Tumble is art2's calf as it is, the acacia place art_za_ep21's, the savanna art2's).

The hippo is drawn from what was read on Dec 17 2026 (quotes in episodes/za_ep63.py): eyes, ears and nose on the top of its head (National
Geographic Kids, Dublin Zoo); its nose and ears close under water (National Geographic); it walks along the bottom (National Geographic, IFAW,
Dublin Zoo). The lavender-grey colour, pink cheeks and smile are a cartoon.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  hippo(p)      a hippo, side view, facing LEFT (towards Tumble's bank), feet on y 0, about 720 wide and 430 tall at scale 1 (the ear tops at
                y -430, the eye bumps' tops at y -410, the nose at the snout's top front, about (-380, -300)). Parts: -b (the whole hippo, bob it),
                -head (rotate round (-150 -250): + tips the snout down, - lifts it), -ears (wiggle: rotation round their own middle is set
                inside: tween -el / -er), -lids (opacity 1 = eyes shut), -nos (the nostrils: scaleY .15 round their middle = shut), -jaw
                (opacity 1 + y = munching), -fl -fr -bl -br (legs, rotate round their tops for a walk).
  hippo_r(p)    the same hippo facing RIGHT (to walk out up the right bank).
  wfront(p, top)  the water hole's water in front of whatever stands in it: the SAME shape and colour as the place's water, cut off above y
                `top`, with ripple lines. Put it at (0, 0), scale 1, AFTER the hippo / Tumble it must cover. -ring: a ring of ripples (fade in).
  bubbles(p, n=5, big=True)  a bunch of round bubbles on the water (-b0 .. -b<n-1>, each scales up from its bottom and pops: fade). Anchored
                at the water line, about 260 wide (big) or 90 wide (big=False: Tumble's tiny ones).
  cutaway(p)    the picture board: a side view cut through the water hole: sky strip, water, the muddy bottom; the hippo (-hip, walk it with
                x) walking along the bottom, bubbles (-c0..-c4) rising above it. About 1500 x 800, anchored at its middle.
  grasspatch(p) a patch of short green grass on the right bank, for the hippo to eat. Anchored at its middle bottom.
  thumb_hole(p) the thumbnail's picture: big bubbles on the water, a hippo's ears and eyes just above them.
Places (actors stand at y 925 on the left bank; the water's back edge is y 860 between x 560 and 1760, its sides run down out of the frame):
  "bubblehole"  the water hole on a hot, sunny day: the savanna behind (art2's), muddy-green water in the middle, sand banks left and right.
  "hole_gold"   the same water hole when the sun goes down, with a patch of green grass on the right bank.
"""
import art, art2, art_za_ep16 as A16
from art import INK

HIP, HIP_S, HIP_L, PINK = "#a99ac7", "#8c7db0", "#cdbfe2", "#f2a7b8"
WATER, WATER_D, WATER_L = "#79b3a3", "#5d9887", "#d4eee4"
SAND = "#e0bf5c"
W_PATH = "M560 860 C900 848 1400 848 1760 862 C1800 960 1840 1080 1880 1200 L620 1200 C600 1080 580 960 560 860Z"


def _ol(shapes, w=9): return f'<g fill="{INK}" stroke="{INK}" stroke-width="{w * 2}" stroke-linejoin="round">{shapes}</g>'


def _hippo(pid):
    legs = {"bl": 170, "br": 250, "fl": -150, "fr": -70}
    leg_sh = lambda x: f'<rect x="{x - 42}" y="-120" width="84" height="120" rx="32"/>'
    far = "".join(f'<g id="{pid}-{n}">{_ol(leg_sh(x))}<g fill="{HIP_S}">{leg_sh(x)}</g></g>' for n, x in legs.items() if n in ("br", "fr"))
    near = "".join(f'<g id="{pid}-{n}">{_ol(leg_sh(x))}<g fill="{HIP}">{leg_sh(x)}</g>'
                   + "".join(f'<path d="M{x - 30 + k * 22} -4 q10 -16 20 0Z" fill="#efe6f7"/>' for k in range(3)) + '</g>' for n, x in legs.items() if n in ("bl", "fl"))
    body_sh = '<ellipse cx="60" cy="-220" rx="280" ry="170"/>'
    body = (_ol(body_sh) + f'<g fill="{HIP}">{body_sh}</g>'
            + f'<path d="M-200 -170 A280 170 0 0 0 330 -170 A330 200 0 0 1 -200 -170Z" fill="{HIP_S}" opacity=".55"/>'
            + f'<ellipse cx="80" cy="-330" rx="150" ry="34" fill="{HIP_L}" opacity=".6"/>')
    tail = f'<path d="M335 -250 q34 6 40 40" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M335 -250 q34 6 40 40" stroke="{HIP}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # the head, facing left: a round crown with the eye bumps and the little ears on top, a big wide snout in front
    crown = '<ellipse cx="-190" cy="-280" rx="130" ry="112"/>'
    snout = '<ellipse cx="-330" cy="-205" rx="135" ry="108"/>'
    bumps = '<circle cx="-215" cy="-372" r="40"/><circle cx="-160" cy="-378" r="36"/>'
    ears = (f'<g id="{pid}-el"><ellipse cx="-120" cy="-402" rx="20" ry="28" fill="{HIP}" stroke="{INK}" stroke-width="8"/><ellipse cx="-120" cy="-400" rx="9" ry="15" fill="{PINK}"/></g>'
            f'<g id="{pid}-er"><ellipse cx="-82" cy="-392" rx="18" ry="25" fill="{HIP_S}" stroke="{INK}" stroke-width="8"/></g>')
    eye = lambda x, y, r: (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{x - 6}" cy="{y + 2}" r="{r * .55:.0f}" fill="{INK}"/>'
                           f'<circle cx="{x - 11}" cy="{y - 5}" r="{r * .2:.0f}" fill="#fff"/>')
    lids = f'<g id="{pid}-lids" opacity="0"><circle cx="-215" cy="-376" r="24" fill="{HIP}"/><circle cx="-160" cy="-381" r="21" fill="{HIP}"/><path d="M-238 -374 q23 12 46 0 M-180 -379 q20 10 40 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    nos = (f'<g id="{pid}-nos"><ellipse cx="-410" cy="-286" rx="15" ry="11" fill="{INK}"/><ellipse cx="-360" cy="-296" rx="15" ry="11" fill="{INK}"/></g>')
    nbump = f'<ellipse cx="-385" cy="-290" rx="62" ry="30" fill="{HIP}"/>'
    smile = f'<path d="M-450 -170 q70 54 170 20" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    jaw = f'<g id="{pid}-jaw" opacity="0"><path d="M-440 -160 q80 70 170 12 q-20 56 -90 56 q-60 0 -80 -68Z" fill="#c9667d" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/></g>'
    cheek = f'<ellipse cx="-260" cy="-180" rx="34" ry="20" fill="{PINK}" opacity=".8"/>'
    teethless = f'<ellipse cx="-330" cy="-120" rx="80" ry="22" fill="{HIP_L}" opacity=".7"/>'
    head = (f'<g id="{pid}-head">' + ears + _ol(crown + snout + bumps) + f'<g fill="{HIP}">{crown}{snout}</g>' + f'<g fill="{HIP}">{bumps}</g>'
            + f'<ellipse cx="-200" cy="-330" rx="70" ry="26" fill="{HIP_L}" opacity=".55"/>' + teethless + nbump
            + eye(-215, -376, 22) + eye(-160, -381, 19) + lids + nos + cheek + smile + jaw + '</g>')
    return f'<g id="{pid}-b">' + far + tail + body + near + head + '</g>'


def hippo(p): return f'<g id="{p}">{_hippo(p)}</g>'
def hippo_r(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_hippo(p)}</g></g>'


def wfront(p, top=940):
    lines = "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
                    for x, y in ((760, 1030), (1240, 1000), (1520, 1090), (980, 1130), (1660, 960), (700, 960)) if y > top + 14)
    return (f'<g id="{p}"><clipPath id="{p}-cl"><rect x="-500" y="{top}" width="3000" height="2000"/></clipPath>'
            f'<g clip-path="url(#{p}-cl)"><path d="{W_PATH}" fill="{WATER}"/>{lines}</g>'
            f'<g id="{p}-ring" opacity="0"><ellipse cx="0" cy="0" rx="200" ry="34" fill="none" stroke="{WATER_L}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="0" rx="300" ry="52" fill="none" stroke="{WATER_L}" stroke-width="6" opacity=".7"/></g></g>')


def bubbles(p, n=5, big=True):
    spots = ((-90, 0, 46), (0, -8, 62), (96, 2, 42), (-30, 8, 30), (52, 10, 26), (140, 6, 24), (-140, 6, 22))[:n]
    k_ = 1.0 if big else .35
    out = []
    for k, (x, y, r) in enumerate(spots):
        x, y, r = x * k_, y * k_, r * k_
        out.append(f'<g id="{p}-b{k}"><circle cx="{x:.0f}" cy="{y - r:.0f}" r="{r:.0f}" fill="#eaf8f3" fill-opacity=".55" stroke="#ffffff" stroke-width="{max(3, 7 * k_):.0f}"/>'
                   f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * 1.4:.0f}" rx="{r * .28:.0f}" ry="{r * .18:.0f}" fill="#fff"/></g>')
    return f'<g id="{p}">' + "".join(out) + '</g>'


def grasspatch(p):
    blades = "".join(f'<path d="M{x} 0 q{-8 + (x % 5) * 4} -40 {-14 + (x % 7) * 4} -70" stroke="#6fae4a" stroke-width="10" fill="none" stroke-linecap="round"/>'
                     for x in range(-180, 200, 26))
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="220" ry="26" fill="#86c25a"/>{blades}</g>'


def cutaway(p):
    """the board: a cut through the water hole from the side: the hippo walks along the muddy bottom, bubbles rise above it"""
    box = (f'<rect x="-750" y="-400" width="1500" height="800" rx="30" fill="#fff" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="-740" y="-390" width="1480" height="130" fill="#bfe6fb"/>'
           f'<rect x="-740" y="-260" width="1480" height="530" fill="{WATER}"/>'
           f'<path d="M-740 -260 q60 -16 120 0 q60 16 120 0 q60 -16 120 0 q60 16 120 0 q60 -16 120 0 q60 16 120 0 q60 -16 120 0 q60 16 120 0 q60 -16 120 0 q60 16 120 0 q60 -16 120 0 q60 16 120 0 L740 -250 L-740 -250Z" fill="{WATER_D}" opacity=".5"/>'
           f'<path d="M-740 270 C-400 240 0 290 400 255 S700 270 740 262 L740 390 L-740 390Z" fill="#a07a48"/>'
           f'<path d="M-600 320 q30 -10 60 0 M-100 340 q30 -10 60 0 M380 316 q30 -10 60 0" stroke="#7d5a32" stroke-width="7" fill="none" stroke-linecap="round"/>')
    hip = f'<g id="{p}-hip" transform="translate(120 270) scale(.82)">{_hippo(p + "h")}</g>'
    bub = "".join(f'<g id="{p}-c{k}"><circle cx="{-10 + (k % 2) * 30}" cy="{-120 - k * 26}" r="{20 - k * 2}" fill="#eaf8f3" fill-opacity=".6" stroke="#fff" stroke-width="5"/></g>' for k in range(5))
    return f'<g id="{p}">{box}{hip}<g transform="translate(-180 0)">{bub}</g></g>'


def thumb_hole(p):
    hip = f'<g transform="translate(160 330) scale(1.15)">{_hippo(p + "h")}</g>'
    water = (f'<rect x="-1200" y="-110" width="2400" height="900" fill="{WATER}"/>'
             + "".join(f'<path d="M{x} {y} q40 -14 80 0 q40 14 80 0" stroke="{WATER_L}" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, y in ((-700, 60), (300, 120), (-200, 220), (600, -20))))
    bub = (f'<g transform="translate(-420 -70) scale(2.0)">{bubbles(p + "x", 6)}</g>')
    return f'<g id="{p}">{hip}{water}{bub}</g>'


# ------------------------------------------------------------------ places
def _hole(p, gold=False):
    far, mid, _ = art2.bg_savanna(p)
    if gold:
        far = A16._sky_gold(p, (1500, 520)) + art2._hill("M-500 640 C100 540 500 600 900 570 S1700 540 2420 620 L2420 760 L-500 760Z", "#d9b56a")
    near = (f'<rect x="-500" y="840" width="2920" height="1200" fill="{SAND}"/>'
            + art2._hill("M-500 860 C300 820 900 850 1400 832 S2100 840 2420 850 L2420 900 L-500 900Z", SAND)
            + f'<path d="M546 852 C900 838 1400 838 1774 854 C1816 960 1856 1080 1896 1200 L606 1200 C586 1080 566 960 546 852Z" fill="#b9974f"/>'
            + f'<path d="{W_PATH}" fill="{WATER}"/>'
            + f'<path d="M580 872 C900 862 1400 862 1740 874" stroke="{WATER_D}" stroke-width="16" fill="none" opacity=".6"/>'
            + "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
                      for x, y in ((760, 1030), (1240, 1000), (1520, 1090), (980, 1130), (1660, 960), (700, 960), (1100, 900)))
            + art2._grass(120, 900, 1.0) + art2._grass(330, 1060, 1.2) + art2._grass(1980, 950, 1.1) + art2._grass(2100, 1100, 1.2))
    if gold:
        return far, mid + A16.GOLD, near + A16.GOLD
    return far, mid, near


art.BG.update({"bubblehole": _hole, "hole_gold": lambda p: _hole(p, True)})
art.PLACE.update({"bubblehole": "the water hole on a hot day", "hole_gold": "the water hole at sunset"})
