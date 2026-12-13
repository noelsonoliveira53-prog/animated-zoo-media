"""Pictures for za_ep54 "Who Is Carrying Leaves Through the Jungle?" (Jungle week, Dec 13 2026). A new animal (as props), one new place and new
props only: no character, place or older prop is drawn differently (Mango is art2's monkey as she is, Milo is art.py's; "jungle" is art2's,
"jungle_path" art_zc_ep07's, "mangotree" art_za_ep32's, "jungle_picnic" art_za_ep26's, used as they are).

The leafcutter ant (no voice, drawn as props, not a rig). From the pages read Dec 13 2026: "An ant's six legs are attached to its thorax", "The
head has antennae" (San Diego Zoo Wildlife Alliance, Ant); "use their powerful mandibles to cut pieces off the leaf", "a groove on top of their
head to help hold the leaf pieces they carry" (San Diego Zoo Wildlife Explorers, Leafcutter Ants); "Many carry pieces so large ..." (Smithsonian
Tropical Research Institute). Cartoon choices, not read at a source: the reddish-brown colour, the eye, the smile-less round head, the size next
to Mango (drawn far bigger than life so a child can see it), the leaf piece's shape.
  ant(p, leaf=True)   one ant, side view, facing RIGHT: three body parts, six legs, two antennae, small jaws; with leaf=True it holds a piece of
                      leaf standing up on top of its head. (0, 0) is the middle of its feet; about 110 long, 60 tall (about 170 tall with
                      the leaf). Parts: -ant (the ant alone: fade it), -leaf (the piece, pivot "30 -52"), -legs.
  antl(p)             the same facing LEFT.
  line6(p) / line6a(p)  six ants with leaf pieces in a line, 150 apart, walking RIGHT; anchored at the first (leftmost) ant's feet. line6: the
                      ants are NOT drawn (opacity 0: from far away only the leaves are seen); line6a: ants drawn. Parts: -march (moves the line),
                      -i0 ... -i5 (each ant with its leaf: bob it), -n0-ant ... -n5-ant (the ants alone: fade them in), -u0 ... -u5 (the leaf pieces: in line6 / line3 they sit 46 lower, on the branch; tween y to 0 as the ants fade in).
  line3(p) / line3a(p)  the same with three ants, for the close views and the ground.
  caterpillar(p)      a long green caterpillar; tcat(p), train(p): thought clouds with a caterpillar / raindrops (Mango's and Milo's guesses).
  cutleaf(p)          one big leaf with two round pieces already cut out of its edge and an ant on it holding the third piece. About 760 wide,
                      anchored at the leaf's middle. -ant, <p>a-leaf.
  trailboard(p)       board drawing: the ground, three ants with leaves walking along it to a hole, a tunnel down to a round room under the
                      ground. About 1100 wide, anchored at the middle of the ground line. -march.
  foodboard(p)        board drawing: a round room under the ground: leaf pieces on the left, an arrow, pale fluffy food growing on the right
                      (PBS Deep Look: "white tufts of nutritious fungus"), an ant. About 900 wide. -food, -arrow.
Place (feet at y 930, as in art2's jungle):
  "leafbranch"  the green jungle (art2.bg_jungle) with more sky above, a great trunk on the right (x about 1590-1830) and one low, strong branch
                from it to the left (its top at y BR = 620, from x 1600 down to x 190). At the foot of the trunk, on its left, the ants' nest:
                a little mound of earth with a dark hole (NEST = (1440, 838)). All in the middle layer: actors and props are in front.
"""
import art, art2
from art import INK
import art_za_ep37 as A37

ANT, ANT_D, ANT_L = "#c4572e", "#8f3a1c", "#e08a5c"
LEAF, LEAF_D, LEAF_L = "#4fc26a", "#2f8a4c", "#9be29a"
BR = 620
NEST = (1440, 838)


# ------------------------------------------------------------------ the ant
def _piece(pid):
    """a piece of leaf standing up on the ant's head (pivot 30 -52): a half-round piece with a cut, wavy edge"""
    return (f'<g id="{pid}"><path d="M30 -50 C4 -70 -14 -112 6 -150 C30 -176 78 -172 96 -140 C108 -112 92 -84 70 -66 C58 -58 44 -52 30 -50Z" '
            f'fill="{LEAF}" stroke="{LEAF_D}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M32 -56 C40 -90 54 -124 78 -150" stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M44 -88 l-22 -12 M56 -112 l-26 -10 M52 -98 l26 -4 M64 -124 l22 -6" stroke="{LEAF_D}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M16 -132 q14 -22 40 -24" stroke="{LEAF_L}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/></g>')


def _ant(p, leaf=True, shown=True, lift=""):
    """lift: an id for a group round the leaf piece; with shown=False the piece sits 46 lower (on the branch: the ant under it is not drawn)
    and the group can be tweened back to y 0 while the ant fades in."""
    def leg(x0, x1, far=False):
        c = ANT_D if far else INK
        return f'<path d="M{x0} -22 Q{(x0 + x1) / 2 + (x1 - x0) * .35:.0f} -22 {x1} 0" stroke="{c}" stroke-width="{5 if far else 6}" fill="none" stroke-linecap="round"/>'
    far = leg(-4, -20, True) + leg(4, 16, True) + leg(10, 50, True)
    near = leg(-8, -36) + leg(0, 0) + leg(8, 36)
    body = (f'<ellipse cx="-38" cy="-30" rx="27" ry="19" fill="{ANT}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-54 -38 q14 -10 30 -4" stroke="{ANT_L}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-30" rx="15" ry="12" fill="{ANT}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="30" cy="-36" r="18" fill="{ANT}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="36" cy="-39" r="6" fill="#1e1e24"/><circle cx="38" cy="-41" r="2" fill="#fff"/>'
            f'<path d="M45 -27 l12 4 l-10 4" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M42 -50 q18 -14 26 2 M36 -52 q22 -24 38 -10" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    op = "" if shown else ' opacity="0"'
    pc = _piece(p + "-leaf") if leaf else ""
    if lift: pc = f'<g id="{lift}" transform="translate(0 {0 if shown else 46})">{pc}</g>'
    return f'<g id="{p}-ant"{op}><g id="{p}-legs">{far}{near}</g>{body}</g>' + pc


def ant(p, leaf=True): return f'<g id="{p}">{_ant(p, leaf)}</g>'
def antnoleaf(p): return ant(p, False)
def antl(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_ant(p, True)}</g></g>'


def _line(p, n, shown, gap=150):
    items = "".join(f'<g id="{p}-i{k}" transform="translate({k * gap} 0)">{_ant(f"{p}-n{k}", True, shown, f"{p}-u{k}")}</g>' for k in range(n))
    return f'<g id="{p}"><g id="{p}-march">{items}</g></g>'


def line6(p): return _line(p, 6, False)
def line6a(p): return _line(p, 6, True)
def line3(p): return _line(p, 3, False)
def line3a(p): return _line(p, 3, True)


# ------------------------------------------------------------------ the guesses
def caterpillar(p):
    segs = "".join(f'<circle cx="{-110 + k * 44}" cy="{-4 if k % 2 else 4}" r="30" fill="{"#7fd46a" if k % 2 else "#63c257"}" stroke="{INK}" stroke-width="6"/>' for k in range(5))
    head = (f'<circle cx="112" cy="-6" r="36" fill="#8fe07a" stroke="{INK}" stroke-width="6"/><circle cx="124" cy="-14" r="7" fill="#1e1e24"/>'
            f'<path d="M110 10 q14 10 26 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M100 -38 q-4 -26 -18 -30 M122 -40 q6 -24 22 -26" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}">{segs}{head}</g>'


def tcat(p): return A37.think(p, f'<g transform="scale(.82) translate(-6 8)">{caterpillar(p + "c")}</g>')


def train(p):
    drops = "".join(f'<path d="M{x} {y - 34} C{x + 22} {y - 4} {x + 20} {y + 20} {x} {y + 22} C{x - 20} {y + 20} {x - 22} {y - 4} {x} {y - 34}Z" fill="#6ab8f0" stroke="#3a86c8" stroke-width="5"/>'
                    for x, y in ((-70, -20), (0, 20), (70, -30), (-30, 64), (50, 70)))
    return A37.think(p, drops)


# ------------------------------------------------------------------ the place
def _bark(d, col="#8a6238"): return f'<path d="{d}" fill="{col}" stroke="#4a3220" stroke-width="10" stroke-linejoin="round"/>'


def bg_leafbranch(p):
    far, mid, near = art2.bg_jungle(p)
    sky = '<rect x="-500" y="-1900" width="2920" height="1010" fill="#bff0d4"/>'
    trunk = (_bark("M1570 960 C1600 600 1610 0 1590 -1100 L1850 -1100 C1830 0 1830 600 1870 960Z")
             + '<path d="M1750 960 C1740 600 1750 0 1750 -1100 L1850 -1100 C1830 0 1830 600 1870 960Z" fill="#735029" opacity=".7"/>'
             + "".join(f'<path d="M{1640 + (k % 2) * 80} {860 - k * 190} q20 -30 6 -70" stroke="#6a4a26" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(7))
             + '<path d="M1510 960 q60 -40 90 -110 M1930 960 q-60 -40 -80 -100" stroke="#4a3220" stroke-width="12" fill="none" stroke-linecap="round"/>')
    branch = (_bark(f"M1640 {BR - 6} L230 {BR} C196 {BR + 2} 186 {BR + 40} 226 {BR + 46} L1640 {BR + 84}Z")
              + "".join(f'<path d="M{x} {BR + 26} q30 -8 56 2" stroke="#6a4a26" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (420, 760, 1080, 1380)))
    twig = (art2._leaf(236, BR + 30, .9, 150, "#3f9e5c") + art2._leaf(240, BR + 34, .8, 200, "#57c078") + art2._leaf(250, BR + 40, .7, 110, "#2f8a4c"))
    crown = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                    ((1720, -160, 520, 260, "#3f9e5c"), (1240, -40, 420, 150, "#4fb56c"), (2060, 40, 320, 180, "#4fb56c"), (1500, 60, 280, 100, "#57c078")))
    nx, ny = NEST
    nest = (f'<ellipse cx="{nx}" cy="{ny + 14}" rx="150" ry="40" fill="#8a6a44"/><ellipse cx="{nx}" cy="{ny + 4}" rx="110" ry="34" fill="#a8845a"/>'
            f'<ellipse cx="{nx}" cy="{ny}" rx="44" ry="20" fill="#3a2a1c"/>'
            + "".join(f'<circle cx="{nx + dx}" cy="{ny + dy}" r="7" fill="#7a5c3a"/>' for dx, dy in ((-96, 18), (-70, 30), (84, 24), (110, 12), (60, 34))))
    return sky + far, mid + trunk + crown + branch + twig + nest, near


art.BG.update({"leafbranch": bg_leafbranch})
art.PLACE.update({"leafbranch": "the low branch by Mango's tree"})


# ------------------------------------------------------------------ the picture boards
def cutleaf(p):
    """a big leaf lying flat, stem to the left, two round bites cut out of its top edge; an ant stands on the top edge on the right with the third piece"""
    leaf = (f'<path d="M-380 40 C-300 -120 -200 -180 -150 -190 C-130 -120 -40 -120 -20 -196 C20 -200 40 -196 70 -190 C80 -124 170 -116 196 -170 '
            f'C290 -130 350 -50 380 30 C300 150 100 210 -80 190 C-220 172 -330 120 -380 40Z" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-470 60 C-380 40 -100 20 360 30" stroke="{LEAF_D}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {28 + (x + 400) * .005:.0f} q{40} {s * 60} {90} {s * 110}" stroke="{LEAF_D}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
                      for x, s in ((-260, 1), (-120, 1), (20, 1), (160, 1), (-200, -1), (60, -1), (200, -1)))
            + f'<path d="M-330 20 q60 -90 150 -150" stroke="{LEAF_L}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>')
    a = f'<g id="{p}-ant" transform="translate(250 -128) scale(1.9)">{_ant(p + "a", True)}</g>'
    return f'<g id="{p}">{leaf}{a}</g>'


def trailboard(p):
    ground = (f'<rect x="-560" y="0" width="1120" height="330" rx="26" fill="#b08a5e" stroke="#7a5c3a" stroke-width="8"/>'
              f'<path d="M-560 0 h1120" stroke="#5cb86a" stroke-width="26" stroke-linecap="round"/>'
              f'<path d="M330 4 C330 90 250 110 210 170" stroke="#3a2a1c" stroke-width="46" fill="none" stroke-linecap="round"/>'
              f'<ellipse cx="150" cy="220" rx="150" ry="84" fill="#3a2a1c"/><ellipse cx="150" cy="224" rx="132" ry="68" fill="#5a4230"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4efe4" stroke="#cfc6b4" stroke-width="4"/>' for x, y, r in ((90, 246, 30), (140, 232, 36), (196, 248, 30), (238, 256, 22), (60, 262, 20)))
              + f'<ellipse cx="330" cy="0" rx="50" ry="16" fill="#3a2a1c"/>')
    plant = (f'<path d="M-470 -6 q-10 -90 10 -170" stroke="{LEAF_D}" stroke-width="12" fill="none" stroke-linecap="round"/>'
             + art2._leaf(-462, -120, 1.0, -30, LEAF) + art2._leaf(-466, -70, .9, 200, "#3f9e5c") + art2._leaf(-460, -168, .8, -80, "#57c078"))
    ants = f'<g id="{p}-march">' + "".join(f'<g transform="translate({x} -8) scale(1.15)">{_ant(f"{p}-n{k}", True)}</g>' for k, x in enumerate((-300, -110, 80))) + '</g>'
    return f'<g id="{p}">{ground}{plant}{ants}</g>'


def foodboard(p):
    room = (f'<ellipse cx="0" cy="0" rx="450" ry="270" fill="#8a6a44" stroke="#5a4230" stroke-width="10"/><ellipse cx="0" cy="6" rx="404" ry="228" fill="#5a4230"/>')
    bits = "".join(f'<g transform="translate({x} {y}) rotate({r}) scale({s}) translate(-40 110)">{_piece(f"{p}-b{k}")}</g>'
                   for k, (x, y, r, s) in enumerate(((-280, 96, -70, .8), (-210, 120, 60, .75), (-250, 40, 10, .7), (-170, 60, -30, .7))))
    arrow = (f'<g id="{p}-arrow"><path d="M-90 60 h110" stroke="#ffd23f" stroke-width="24" stroke-linecap="round"/>'
             f'<path d="M14 22 L78 60 L14 98Z" fill="#ffd23f" stroke="#c89a10" stroke-width="6" stroke-linejoin="round"/></g>')
    food = (f'<g id="{p}-food">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f8f4ea" stroke="#cfc6b4" stroke-width="5"/>'
                                           for x, y, r in ((170, 110, 46), (236, 84, 56), (300, 116, 44), (206, 44, 40), (270, 30, 36), (330, 66, 34), (140, 70, 30)))
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#e2d9c6"/>' for x, y in ((190, 100), (250, 70), (300, 104), (220, 40), (280, 34))) + '</g>')
    a = f'<g transform="translate(-20 -70) scale(1.5)">{_ant(p + "a", False)}</g>'
    return f'<g id="{p}">{room}{bits}{arrow}{food}{a}</g>'
