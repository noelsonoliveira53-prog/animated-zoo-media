"""Pictures for za_ep72 "Who Is Dancing Inside the Little Wooden House?" (Farm week, Dec 22 2026, the 8:43 AM adventure build,
session_014CFVfYFPriRRovemFa7QY). New props and one new place only: no character, place or older prop is drawn differently (Clover is art2.lamb
with art_za_ep16's points, Milo is art.py's; "meadow" / "meadow_gold" are art_za_ep16's, "tallgrass" art_za_ep62's, "ghive" art_gc_ep06's;
the honey bee is art_gc_ep06.bee as it is, used read only).

Place:
  "cloverhill"  a whole hill covered in clover flowers (round white and pink heads, three-leaf leaves) under a blue sky; the barn small and far.
Props (all drawn around (0, 0), same hand as art.py: flat fills, one warm dark outline):
  hive(p)       the little wooden house: a beehive box on a stand, two honey-coloured wooden boxes, a little red roof, a tiny door slot over a
                landing board at the bottom, and a little round window on the side of the top box (a glimpse of honeycomb). Bottom at (0, 0),
                about 400 wide and 620 tall. Parts: -door (the slot), -win (the window).
  hum(p)        three soft curved sound lines (the hum), opening to the RIGHT, anchored at their left middle; -l0..-l2 each line.
  wind(p)       three white wind swooshes going LEFT to right, about 700 wide, anchored at the middle; -a, -b, -c each swoosh.
  cloverhead(p) one big clover flower on its stem with a three-leaf leaf, bottom at (0, 0), the flower head's middle at (0, -330), about 200 wide.
  path8(p)      the dance's path drawn as dots: a straight waggle run going UP from (0, 80) to (0, -80), then a loop back on the right and one on
                the left (a figure eight), about 330 wide; -r the right loop, -l the left loop, -run the straight run.
  crowd(p)      a crowd of little bees all over the comb (many, many bees), about 1700 wide, anchored at the middle; every bee in -b0..-b3 groups
                so the groups can wiggle in turn.
  watcher(p, a) one little bee seen from above (a dance follower), facing angle a (0 = up), anchored at its middle, about 120 long.
"""
import math, random
import art, kit
from art import INK
import art_gc_ep06 as G6

WOOD = "#e0a75e"; WOODD = "#b9772f"; WOODL = "#f0c27f"; ROOF = "#d0573f"; ROOFD = "#9e3a28"; LINE = "#6b4220"
CLW = "#fbf6ee"; CLP = "#f6a6c6"; CLPD = "#d9719b"; LEAF = "#4fae4a"; LEAFD = "#2f7f34"


# ------------------------------------------------------------------ the little wooden house
def hive(p):
    box = lambda y, h: (f'<rect x="-180" y="{y}" width="360" height="{h}" rx="12" fill="{WOOD}" stroke="{LINE}" stroke-width="10"/>'
                        + "".join(f'<path d="M-170 {y + k * h / 4:.0f} H170" stroke="{WOODD}" stroke-width="5" opacity=".55"/>' for k in (1, 2, 3))
                        + f'<rect x="-60" y="{y + h * .42:.0f}" width="120" height="18" rx="9" fill="{WOODD}"/>')
    stand = (f'<rect x="-160" y="-90" width="34" height="90" rx="6" fill="{WOODD}" stroke="{LINE}" stroke-width="8"/>'
             f'<rect x="126" y="-90" width="34" height="90" rx="6" fill="{WOODD}" stroke="{LINE}" stroke-width="8"/>'
             f'<rect x="-210" y="-120" width="420" height="40" rx="8" fill="{WOODD}" stroke="{LINE}" stroke-width="8"/>')
    landing = f'<path d="M-120 -126 L120 -126 L150 -100 L-150 -100Z" fill="{WOODL}" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
    lower = box(-310, 190); upper = box(-500, 190)
    door = f'<rect id="{p}-door" x="-80" y="-150" width="160" height="22" rx="10" fill="#3a2410"/>'
    comb = "".join(f'<polygon points="{" ".join(f"{cx + 15 * math.cos(math.radians(60 * k)):.0f},{cy + 15 * math.sin(math.radians(60 * k)):.0f}" for k in range(6))}" fill="#f2b33a" stroke="#a8650a" stroke-width="4"/>'
                   for cx, cy in ((-22, -10), (0, 3), (22, -10), (-22, 16), (22, 16), (0, -23), (0, 29)))
    win = (f'<g id="{p}-win" transform="translate(110 -405)"><circle r="54" fill="#cfe9ff" stroke="{LINE}" stroke-width="10"/>'
           f'<clipPath id="{p}-wc"><circle r="46"/></clipPath><g clip-path="url(#{p}-wc)">{comb}</g>'
           f'<path d="M-30 -30 q14 -14 30 -14" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    roof = (f'<path d="M-230 -500 L0 -620 L230 -500Z" fill="{ROOF}" stroke="{ROOFD}" stroke-width="10" stroke-linejoin="round"/>'
            f'<rect x="-236" y="-512" width="472" height="26" rx="10" fill="{ROOFD}"/>')
    return (f'<g id="{p}"><ellipse cx="0" cy="6" rx="250" ry="26" fill="#000" opacity=".13"/>' + stand + lower + upper + landing + door + win + roof + '</g>')


def hum(p):
    return f'<g id="{p}">' + "".join(f'<path id="{p}-l{k}" d="M{20 + k * 36} {-36 - k * 20} q{28 + k * 10} {36 + k * 20} 0 {72 + k * 40}" stroke="#f2a516" stroke-width="10" fill="none" stroke-linecap="round" opacity="{.95 - k * .2:.2f}"/>' for k in range(3)) + '</g>'


def wind(p):
    sw = lambda n, y, w: (f'<path id="{p}-{n}" d="M{-w / 2:.0f} {y} q{w * .25:.0f} -36 {w * .5:.0f} 0 t{w * .4:.0f} 0 q{w * .08:.0f} -10 {w * .1:.0f} -50" '
                          f'stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>')
    return f'<g id="{p}">' + sw("a", -90, 640) + sw("b", 0, 760) + sw("c", 90, 560) + '</g>'


# ------------------------------------------------------------------ clover
def _head(x, y, r, col, line):
    r_ = random.Random(int(x * 7 + y * 3))
    pts = []
    for k in range(26):
        a = r_.uniform(0, 2 * math.pi); d = r * math.sqrt(r_.uniform(0, 1)) * .8
        pts.append((x + d * math.cos(a), y + d * math.sin(a) * .9))
    pts.sort(key=lambda q: q[1])
    pet = "".join(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r * .26:.0f}" ry="{r * .34:.0f}" fill="{col}" stroke="{line}" stroke-width="{max(2, r * .05):.0f}"/>' for px, py in pts)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{line}" stroke-width="{max(3, r * .08):.0f}"/>' + pet


def _trefoil(x, y, s, rot=0):
    lf = "".join(f'<path d="M0 0 C-40 -30 -40 -80 0 -78 C40 -80 40 -30 0 0Z" fill="{LEAF}" stroke="{LEAFD}" stroke-width="7" transform="rotate({a})"/>'
                 f'<path d="M0 -14 q-10 -20 -2 -46" stroke="#ffffff" stroke-width="6" fill="none" opacity=".45" transform="rotate({a})"/>' for a in (-120, 0, 120))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{lf}</g>'


def cloverhead(p, pink=True):
    col, line = (CLP, CLPD) if pink else (CLW, "#c9b9c4")
    stem = f'<path d="M0 0 C-20 -120 20 -220 0 -300" stroke="{LEAFD}" stroke-width="20" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}">{stem}{_trefoil(30, -110, 1.3, 40)}{_head(0, -330, 100, col, line)}</g>'


def bg_cloverhill(p):
    r = random.Random(72)
    sky = ('<rect x="-500" y="-500" width="2920" height="1800" fill="#8fd3ff"/><rect x="-500" y="300" width="2920" height="600" fill="#b9e6ff" opacity=".7"/>'
           '<circle cx="1640" cy="170" r="86" fill="#ffe27a"/><circle cx="1640" cy="170" r="120" fill="#ffe27a" opacity=".25"/>'
           + "".join(f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="44" fill="#fff"/><ellipse cx="60" cy="-20" rx="70" ry="50" fill="#fff"/><ellipse cx="-60" cy="-6" rx="60" ry="36" fill="#fff"/></g>'
                     for x, y, s in ((300, 150, 1.0), (980, 90, .8), (2100, 140, .9))))
    far = ('<path d="M-500 620 C0 540 500 600 900 560 S1700 520 2420 600 L2420 900 L-500 900Z" fill="#a8dc8c"/>'
           '<g transform="translate(240 600) scale(.32)"><rect x="-160" y="-220" width="320" height="220" fill="#d9534f" stroke="#8e2f2c" stroke-width="14"/>'
           '<path d="M-190 -210 L0 -340 L190 -210Z" fill="#b8433f" stroke="#8e2f2c" stroke-width="14" stroke-linejoin="round"/>'
           '<rect x="-50" y="-120" width="100" height="120" fill="#fff"/></g>')
    hill = '<path d="M-500 760 C200 640 900 620 1400 660 S2100 700 2420 740 L2420 2000 L-500 2000Z" fill="#7cc95e"/>'
    dots = []
    for _ in range(170):                                     # little far clover heads on the hill
        x = r.uniform(-450, 2380); y = r.uniform(690, 900)
        top = 760 - 120 * math.exp(-((x - 1100) / 900) ** 2)
        if y < top + 10: continue
        c = CLP if r.random() < .45 else CLW
        dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 + (y - 690) / 26:.0f}" fill="{c}"/>')
    mid = hill + "".join(dots)
    near = ['<path d="M-500 900 C300 870 1000 890 1500 880 S2100 880 2420 900 L2420 2000 L-500 2000Z" fill="#6fbd52"/>']
    for k in range(60):                                      # big clover flowers and leaves along the front
        x = -440 + k * 48 + r.uniform(-14, 14); y = 960 + r.uniform(-30, 90)
        if r.random() < .5: near.append(_trefoil(x, y, r.uniform(.4, .6), r.uniform(-30, 30)))
        else:
            pink = r.random() < .5
            near.append(f'<path d="M{x:.0f} {y + 40:.0f} q-6 -30 0 -60" stroke="{LEAFD}" stroke-width="8" fill="none"/>' + _head(round(x), round(y - 30), round(r.uniform(22, 32)), CLP if pink else CLW, CLPD if pink else "#c9b9c4"))
    return sky + far, mid, "".join(near)


art.BG.update({"cloverhill": bg_cloverhill})
art.PLACE.update({"cloverhill": "the hill covered in clover"})


# ------------------------------------------------------------------ the dance
def path8(p):
    dot = lambda d, pid: f'<path id="{p}-{pid}" d="{d}" stroke="#fff6c8" stroke-width="12" fill="none" stroke-dasharray="2 26" stroke-linecap="round" opacity=".95"/>'
    return (f'<g id="{p}">' + dot("M0 80 L0 -80", "run") + dot("M0 -80 C150 -120 170 120 0 80", "r") + dot("M0 -80 C-150 -120 -170 120 0 80", "l")
            + f'<path d="M-14 -62 L0 -86 L14 -62" stroke="#fff6c8" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def watcher(p, a=0):
    """a little bee from above: a striped body, a head, two wings; facing up at a = 0"""
    return (f'<g id="{p}" transform="rotate({a})"><ellipse cx="-24" cy="10" rx="20" ry="30" fill="{G6.WING}" stroke="#7fb6d9" stroke-width="4" transform="rotate(-24 -24 10)"/>'
            f'<ellipse cx="24" cy="10" rx="20" ry="30" fill="{G6.WING}" stroke="#7fb6d9" stroke-width="4" transform="rotate(24 24 10)"/>'
            f'<ellipse cx="0" cy="20" rx="24" ry="40" fill="{G6.BEE_Y}" stroke="{G6.BEE_D}" stroke-width="5"/>'
            f'<path d="M-22 14 H22 M-20 34 H20" stroke="{G6.BEE_D}" stroke-width="9"/>'
            f'<circle cx="0" cy="-26" r="18" fill="{G6.BEE_D}"/><path d="M-6 -40 l-12 -20 M6 -40 l12 -20" stroke="{G6.BEE_D}" stroke-width="4" stroke-linecap="round"/></g>')


def crowd(p, hole=0):
    """hole: no bee inside an ellipse of hole x .8*hole round the middle (room for the dancer and her watchers)"""
    r = random.Random(7202); g = {k: [] for k in range(4)}
    for k in range(70):
        x = r.uniform(-850, 850); y = r.uniform(-420, 420)
        if hole and (x / hole) ** 2 + (y / (hole * .8)) ** 2 < 1: continue
        g[k % 4].append(f'<g transform="translate({x:.0f} {y:.0f}) scale({r.uniform(.55, .8):.2f})">{watcher(f"{p}-x{k}", r.uniform(0, 360))}</g>')
    return f'<g id="{p}">' + "".join(f'<g id="{p}-b{k}">{"".join(v)}</g>' for k, v in g.items()) + '</g>'


def tongue(p):
    """the bee's long tongue, sipping: a thin brown tube going straight down from (0, 0), about 80 long"""
    return f'<g id="{p}"><path d="M0 0 L4 80" stroke="{G6.BEE_D}" stroke-width="9" stroke-linecap="round"/></g>'


def crowd_open(p): return crowd(p, 400)


# thumbnail: one big smiling honey bee wiggling on golden honeycomb
def thumb_bee(p):
    return f'<g id="{p}"><g transform="rotate(-12)">{G6.bee(p + "b")}</g></g>'
