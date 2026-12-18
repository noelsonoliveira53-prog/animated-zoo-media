"""Pictures for zc_ep52 "Why Do Sloths Move So Slowly?" (Dec 18 2026). New places, one new kind and new props only: no character, place or older
prop is drawn differently (Sunny is art_za_ep32's sloth, Mango art2's monkey, Milo art.py's; treetop, canopy, emergent, mangotree, figtree,
canopy_eve and canopy_night are older places used as they are).

Place:
  "jungleriver"  the green jungle (art2.bg_jungle's sky, trunks and leaves) with a wide brown-green river across the middle of the picture: the
                 left bank (x < 560) with Sunny's tree and its LOW branch reaching over the water (top line y = LOW_TOP, from x 160 to 860), the water
                 from x 560 to 1420 (its surface at y = RIVER), the right bank (x > 1420) with the big fig tree (trunk x 1600-1760, figs in the crown).
                 Actors on the banks stand at y 900. A swimmer's anchor (its claws) sits at y = RIVER + 120 * scale.
Kind (registered into art2.RIGS, kit.PT, kit.BOX):
  "slothswim"    Sunny swimming: the same sloth drawing turned belly-down (her claws reach DOWN into the water to paddle, her back up), the head
                 turned back the right way up. Same part names as "sloth" (-arm paddles, -neck, -eyeL/-eyeR, -jaw, -shut, -zz).
                 (0, 0) is where her claws are; her head is about 176 above it, her back about 256 above it.
Props:
  riverfront(p)  a thin sheet of water in front of a swimmer, anchored at the river's surface (y = 0), 860 wide (x -430 to 430).
  splash(p)      water rings and drops (opacity 0 by default where used hidden). Anchored at the water line.
  sunbeam(p)     a soft fan of warm sunlight coming down from the top left, anchored at its top point.
  energyboard(p) picture board: one big leaf, an arrow, and a tall energy jar with only a little bit of yellow at the bottom (#<p>-fill, #<p>-bolt).
                 About 900 x 600, anchored at the middle.
  monthboard(p)  picture board: a calendar page of 30 days with a little leaf (#<p>-leaf) that travels from day 1 to day 30 (x +600, y +320).
                 About 900 x 640, anchored at the middle.
  figs(p)        a little pile of green and purple figs on a big leaf (the party). Anchored at the middle.
"""
import art, art2, kit
import art_za_ep32 as S32
from art import INK
from art2 import _leaf

RIVER = 860                 # the river's surface in "jungleriver"
LOW_TOP = 600               # the low branch's top line over the water
FONT = 'font-family="Fredoka, Nunito, sans-serif" font-weight="700"'


# ------------------------------------------------------------------ Sunny swimming
def slothswim(pid):
    g = S32.sloth(pid)
    g = g.replace(f'<g id="{pid}">', '<g>', 1)
    g = g.replace(f'<g id="{pid}-neck">', f'<g id="{pid}-neck"><g transform="rotate(180 210 176)">', 1)
    assert g.endswith('</g></g>'); g = g + '</g>'      # the sloth ends with the neck's close and the root's close: one more close for the new wrapper
    return f'<g id="{pid}"><g transform="scale(1 -1)">{g}</g></g>'


art2.RIGS["slothswim"] = dict(build=lambda p: slothswim(p), neck="150 160", tail=None, ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
kit.PT["slothswim"] = {"head": (210, -176), "eye": (210, -184), "body": (20, -150), "top": (40, -290), "feet": (0, 0), "all": (40, -150)}
kit.BOX["slothswim"] = (-200, 300, -300)


# ------------------------------------------------------------------ the river place
def bg_jungleriver(p):
    far, mid, _ = art2.bg_jungle(p)
    # the near ground is replaced: two banks and the river between them
    bankL = ('<path d="M-500 850 C0 836 300 848 560 852 C600 900 620 1000 640 1100 L-500 1100Z" fill="#4aa85a"/>'
             '<path d="M520 852 C580 900 600 1000 620 1100 L680 1100 C650 1000 620 900 560 852Z" fill="#7a5a34"/>')
    bankR = ('<path d="M1420 852 C1700 840 2000 846 2420 850 L2420 1100 L1300 1100 C1330 1000 1370 900 1420 852Z" fill="#4aa85a"/>'
             '<path d="M1380 856 C1340 920 1320 1000 1300 1100 L1250 1100 C1280 1000 1310 920 1420 852Z" fill="#7a5a34"/>')
    water = (f'<path d="M500 {RIVER} L1460 {RIVER} L1460 1100 L500 1100Z" fill="#6cc3c9"/>'
             f'<path d="M500 {RIVER + 70} L1460 {RIVER + 70} L1460 1100 L500 1100Z" fill="#58adb5" opacity=".7"/>'
             + "".join(f'<path id="{p}rw{k}" d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="#dff6f4" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/>'
                       for k, (x, y) in enumerate(((640, 900), (980, 950), (1240, 905), (780, 1010), (1150, 1040)))))
    rest = ('<rect x="-500" y="1100" width="2920" height="900" fill="#3f9450"/>'
            + _leaf(-40, 900, 1.5, -40, "#2f8a4c") + _leaf(60, 930, 1.3, -80, "#3f9e5c") + _leaf(2000, 930, 1.5, -130, "#2f8a4c") + _leaf(1900, 950, 1.2, -95, "#3f9e5c")
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/><circle cx="{x}" cy="{y}" r="5" fill="#fff6c0"/>' for x, y, c in ((260, 980, "#ff7aa2"), (1660, 1000, "#ffb347"), (1820, 1050, "#ff7aa2"))))
    # Sunny's tree on the left bank, its low branch over the water
    tree = ('<path d="M120 900 C140 600 150 0 130 -1100 L330 -1100 C310 0 320 600 360 900Z" fill="#8a6238"/>'
            '<path d="M260 900 C250 600 260 0 260 -1100 L330 -1100 C310 0 320 600 360 900Z" fill="#735029" opacity=".7"/>'
            f'<path d="M300 {LOW_TOP - 30} C500 {LOW_TOP - 6} 700 {LOW_TOP + 2} 880 {LOW_TOP + 10} C890 {LOW_TOP + 30} 880 {LOW_TOP + 44} 860 {LOW_TOP + 50} C700 {LOW_TOP + 50} 500 {LOW_TOP + 46} 300 {LOW_TOP + 40}Z" fill="#8a6238" stroke="#4a3220" stroke-width="9" stroke-linejoin="round"/>'
            + _leaf(760, LOW_TOP - 10, .8, -60, "#3f9e5c") + _leaf(880, LOW_TOP + 4, .7, -120, "#57c078"))
    # the big fig tree on the right bank
    fig = ('<path d="M1600 900 C1620 600 1640 200 1630 -300 L1770 -300 C1760 200 1780 600 1800 900Z" fill="#8a6238"/>'
           '<path d="M1720 900 C1710 600 1720 200 1720 -300 L1770 -300 C1760 200 1780 600 1800 900Z" fill="#735029" opacity=".7"/>'
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((1700, 120, 420, 220, "#3f9e5c"), (1500, 260, 260, 130, "#4fb56c"), (1950, 250, 280, 140, "#4fb56c")))
           + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" stroke="#3b2c1e" stroke-width="4"/>' for x, y, c in ((1440, 300, "#7a4a8c"), (1560, 340, "#8bbf4a"), (1880, 320, "#7a4a8c"), (2010, 300, "#8bbf4a"), (1700, 330, "#7a4a8c"))))
    return far, mid + fig + tree, bankL + bankR + water + rest


art.BG.update({"jungleriver": bg_jungleriver})
art.PLACE.update({"jungleriver": "the jungle river"})


# ------------------------------------------------------------------ props
def riverfront(p, col="#6cc3c9", line="#ffffff"):
    top = "M-430 0 " + " ".join("q22 -10 43 0 q22 10 43 0" for _ in range(10))
    return (f'<g id="{p}"><path d="{top} L430 260 L-430 260Z" fill="{col}" opacity=".55"/>'
            f'<path d="{top}" stroke="{line}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".95"/></g>')


def splash(p):
    rings = "".join(f'<ellipse cx="0" cy="0" rx="{r}" ry="{r * .28:.0f}" fill="none" stroke="#ffffff" stroke-width="8" opacity="{o}"/>' for r, o in ((90, .95), (170, .7), (250, .45)))
    drops = "".join(f'<path d="M{x} {y} q-12 22 0 34 q12 -12 0 -34Z" fill="#bfe9f0" stroke="#ffffff" stroke-width="4"/>' for x, y in ((-80, -90), (-30, -140), (30, -150), (90, -100), (0, -110)))
    return f'<g id="{p}">{rings}{drops}</g>'


def sunbeam(p):
    rays = "".join(f'<path d="M0 0 L{x1} 900 L{x2} 900Z" fill="#fff3a6" opacity="{o}"/>' for x1, x2, o in ((80, 360, .32), (420, 700, .26), (760, 980, .2)))
    return f'<g id="{p}">{rays}<circle cx="0" cy="0" r="70" fill="#fff6c8" opacity=".55"/></g>'


def _card(w=900, h=600, col="#fffaf0"):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{col}" stroke="{INK}" stroke-width="10"/>'


def energyboard(p):
    leaf = (f'<g transform="translate(-250 10)">' + _leaf(-150, 40, 1.7, -30, "#3f9e5c") + _leaf(-120, 50, 1.1, -50, "#57c078")
            + '<path d="M-150 40 L40 -80" stroke="#2f7a44" stroke-width="8" stroke-linecap="round"/></g>')
    arrow = '<path d="M-40 0 L90 0" stroke="#3b2c1e" stroke-width="16" stroke-linecap="round"/><path d="M70 -34 L120 0 L70 34Z" fill="#3b2c1e"/>'
    jar = ('<g transform="translate(270 0)"><rect x="-90" y="-220" width="180" height="440" rx="40" fill="#eaf7ff" stroke="#3b2c1e" stroke-width="12"/>'
           f'<rect id="{p}-fill" x="-74" y="150" width="148" height="54" rx="20" fill="#ffd23f" stroke="#d9a400" stroke-width="5"/>'
           '<rect x="-60" y="-200" width="26" height="300" rx="13" fill="#ffffff" opacity=".8"/>'
           f'<path id="{p}-bolt" d="M18 -150 L-28 -40 L6 -40 L-14 50 L40 -70 L6 -70 L30 -150Z" fill="#ffd23f" stroke="#c99a10" stroke-width="6" stroke-linejoin="round" opacity=".35"/></g>')
    return f'<g id="{p}">' + _card() + leaf + arrow + jar + '</g>'


def monthboard(p):
    head = '<rect x="-450" y="-320" width="900" height="120" rx="40" fill="#ff8a65" stroke="#3b2c1e" stroke-width="10"/><rect x="-450" y="-250" width="900" height="50" fill="#ff8a65"/>'
    rings = "".join(f'<rect x="{x}" y="-350" width="26" height="70" rx="13" fill="#3b2c1e"/>' for x in (-300, -100, 100, 300))
    cells = ""
    for k in range(30):
        r, c = divmod(k, 6)
        x, y = -390 + c * 136, -170 + r * 96
        cells += f'<rect x="{x}" y="{y}" width="116" height="80" rx="16" fill="#fff6e8" stroke="#c9b08a" stroke-width="5"/>'
        cells += f'<text x="{x + 58}" y="{y + 56}" text-anchor="middle" font-size="40" fill="#8a6f4a" {FONT}>{k + 1}</text>'
    leaf = f'<g id="{p}-leaf" transform="translate(-332 -130)">' + _leaf(-40, 10, .5, -30, "#2f9e4c") + '</g>'
    body = '<rect x="-450" y="-320" width="900" height="640" rx="40" fill="#fffaf0" stroke="#3b2c1e" stroke-width="10"/>'
    return f'<g id="{p}">' + body + head + rings + cells + leaf + '</g>'


def figs(p):
    base = _leaf(-160, 20, 1.2, -10, "#3f9e5c")
    fr = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}" stroke="#3b2c1e" stroke-width="5"/><path d="M{x} {y - 30} l0 -12" stroke="#3b2c1e" stroke-width="6" stroke-linecap="round"/>'
                 for x, y, c in ((-60, -10, "#7a4a8c"), (0, -20, "#8bbf4a"), (60, -8, "#7a4a8c"), (-28, -50, "#8bbf4a"), (34, -52, "#7a4a8c")))
    return f'<g id="{p}">{base}{fr}</g>'


def oneleaf(p, col="#3f9e5c"):
    """one big green leaf on a little stalk, hanging down from a branch (the stalk's top is the anchor)"""
    return (f'<g id="{p}"><path d="M0 0 C6 20 -4 40 2 60" stroke="#2f7a44" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + _leaf(2, 58, 1.0, 80, col) + f'<path d="M2 58 L10 210" stroke="#2f7a44" stroke-width="5" opacity=".6"/></g>')


def brightleaf(p): return oneleaf(p, "#9be15d")
