"""Pictures for za_ep46 "Who Is Humming Near the Jungle Flowers?" (Jungle week, Dec 9 2026). A new animal (as props), one new place and new
props only: no character, place or older prop is drawn differently (Mango is art2's monkey as she is, Milo is art.py's; "jungle" is art2's,
"jungle_path" art_zc_ep07's, "mangotree" art_za_ep32's, "jungle_picnic" art_za_ep26's, used as they are).

The hummingbird, Zuzu (no voice, drawn as props, not a rig). From the pages read Dec 9 2026: "metallic green plumage" and "Males have a brilliant
red throat" (Smithsonian's National Zoo, ruby-throated hummingbird); "Most hummingbirds are colored in shades of blue and green" (San Diego Zoo,
Zoonooz); "The long, slender bill is adapted to collect nectar from flowers", "long, split tongue" (San Diego Zoo); "tiny, beating wings" (San
Diego Zoo). Cartoon choices, not read at a source: the pale belly, the eye, the exact shades, the tail's shape, the size next to Mango (drawn
bigger than life so a child can see it).
  hum(p, flip=False)  the hummingbird hovering, side view, facing LEFT (flip=True: facing RIGHT): green back and head, red throat, pale belly,
                      a long thin dark bill, a small forked tail. (0, 0) is the middle of its body; about 300 wide (bill tip at x -175, y -26)
                      and 250 tall with the wing up. Parts: -bird (moves it), -wing (the near wing, pivot "10 -18": flutter it with a
                      scaleY yoyo), -blur (two pale wing shadows, always faintly there: the wings are fast), -tongue (opacity 0: the
                      long tongue out at the bill tip), -lids (opacity 0: a blink). humr(p) = hum(p, True).
  BILL_TIP            where the bill's tip is, at scale 1, facing left: (-175, -26). Facing right: (175, -26).
  zipaway(p)          the hummer zipping away: a little green blur with three speed lines behind it (to the left of the blur). Anchored at
                      the blur. -blur moves.
  humwaves(p)         three curved sound lines (a hum), opening to the RIGHT. Anchored at their left middle.
  bee(p)              a round cartoon bee (yellow, two dark stripes, two pale wings). Anchored at its middle; about 120 wide.
  think(p, inner)     the thought cloud (art_za_ep37's); tbee(p), twind(p), twing(p): with a bee / blowing wind lines / one of Milo's wings
                      in it (Mango's and Milo's guesses).
  trumpet(p, rot)     one big red trumpet flower on a green stalk, its mouth opening to the LEFT at (0, 0); a drop of nectar inside (-drop).
  wingboard(p)        board drawing: the hummingbird big, its wings drawn as a fan of pale blurs, humwaves beside it. About 760 wide, anchored
                      at the bird's middle. -bird, <p>b-wing.
  nectarboard(p)      board drawing: a big red trumpet flower and the hummingbird at its mouth, the tongue reaching in, a nectar drop.
                      About 900 wide, anchored at the middle. -bird, <p>b-tongue (the bird's tongue), -drop.
  backboard(p)        board drawing: the hummingbird facing left with a big curved arrow pointing RIGHT behind it (it flies backward) and
                      two faint "before" outlines. About 900 wide, anchored at the bird. -bird, -arrow, <p>b-wing.
Place (feet at y 930, as in art2's jungle):
  "humflowers"  the green jungle (art2.bg_jungle) with more sky above, and on the right a big leafy bush full of red trumpet flowers (drawn in
                the middle layer, so actors and the hummingbird are in front of it). The flowers' mouths face LEFT; their places are FLOWERS
                (a list of (x, y) mouths). The bush spans about x 1180-1820, y 330-900.
"""
import art, art2
from art import INK, eye
import art_za_ep37 as A37

GREEN, GREEN_D, GREEN_L = "#2fae6a", "#1f8a52", "#7fdca0"
RED, RED_D, RED_L = "#e8304a", "#b81f36", "#ff8a96"
BELLY, BILLC, WINGC = "#eef7e6", "#2a2a33", "#bfeedd"
BILL_TIP = (-175, -26)
FLOWERS = [(1290, 520), (1250, 660), (1380, 760), (1470, 450), (1560, 610)]


# ------------------------------------------------------------------ the hummingbird
def _bird(p):
    tail = (f'<path d="M44 10 L128 18 L112 34 L132 52 L40 34Z" fill="{GREEN_D}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    blur = (f'<g id="{p}-blur" opacity=".45"><path d="M6 -24 C-40 -120 10 -150 64 -110 C70 -70 40 -40 20 -18Z" fill="{WINGC}"/>'
            f'<path d="M14 -16 C70 -80 120 -60 110 -10 C80 0 50 -4 22 -8Z" fill="{WINGC}"/></g>')
    body = (f'<ellipse cx="0" cy="0" rx="66" ry="36" fill="{GREEN}" stroke="{INK}" stroke-width="6" transform="rotate(-14 0 0)"/>'
            f'<path d="M-50 10 C-30 34 30 40 58 18 C30 26 -20 24 -50 10Z" fill="{BELLY}"/>'
            f'<path d="M-30 -22 q30 -14 60 -6" stroke="{GREEN_L}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>')
    head = (f'<circle cx="-54" cy="-30" r="32" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-82 -16 C-74 6 -48 14 -28 2 C-36 -6 -54 -10 -70 -24Z" fill="{RED}" stroke="{RED_D}" stroke-width="3"/>'
            f'<path d="M-72 -10 q12 8 28 6" stroke="{RED_L}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            + eye(f"{p}-eye", -60, -38, 10, iris="#1e1e24", lid=GREEN)
            + f'<g id="{p}-lids" opacity="0"><circle cx="-60" cy="-38" r="12" fill="{GREEN}"/><path d="M-70 -37 q10 7 20 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
    bill = (f'<path d="M-82 -38 L-176 -27 L-176 -25 L-84 -26Z" fill="{BILLC}" stroke="{BILLC}" stroke-width="4" stroke-linejoin="round"/>')
    tongue = f'<path id="{p}-tongue" d="M-176 -26 L-214 -24" stroke="#ff7fa2" stroke-width="5" stroke-linecap="round" opacity="0"/>'
    wing = (f'<g id="{p}-wing"><path d="M6 -18 C-14 -110 30 -150 74 -120 C78 -80 50 -40 26 -14Z" fill="{WINGC}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M24 -40 q10 -40 34 -66" stroke="#8fd0bb" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}-bird">{blur}{tail}{body}{head}{bill}{tongue}{wing}</g>'


def hum(p, flip=False):
    inner = _bird(p)
    return f'<g id="{p}">' + (f'<g transform="scale(-1 1)">{inner}</g>' if flip else inner) + '</g>'


def humr(p): return hum(p, True)


def zipaway(p):
    lines = "".join(f'<path d="M{-60 - k * 10} {y} h-{90 - k * 16}" stroke="{GREEN_D}" stroke-width="7" stroke-linecap="round" opacity="{.8 - k * .2}"/>' for k, y in enumerate((-18, 0, 18)))
    return (f'<g id="{p}"><g id="{p}-blur">{lines}<ellipse cx="0" cy="0" rx="46" ry="22" fill="{GREEN}" opacity=".85"/>'
            f'<ellipse cx="10" cy="-26" rx="34" ry="16" fill="{WINGC}" opacity=".6"/><circle cx="-36" cy="-6" r="7" fill="{RED}"/></g></g>')


def humwaves(p):
    return f'<g id="{p}">' + "".join(f'<path d="M{20 + k * 34} {-40 - k * 22} q{30 + k * 10} {40 + k * 22} 0 {80 + k * 44}" stroke="#5a7bd8" stroke-width="9" fill="none" stroke-linecap="round" opacity="{.9 - k * .2}"/>' for k in range(3)) + '</g>'


def bee(p):
    return (f'<g id="{p}"><ellipse cx="-14" cy="-36" rx="26" ry="18" fill="#e8f6ff" stroke="{INK}" stroke-width="5" opacity=".9"/>'
            f'<ellipse cx="16" cy="-38" rx="26" ry="18" fill="#e8f6ff" stroke="{INK}" stroke-width="5" opacity=".9"/>'
            f'<ellipse cx="0" cy="0" rx="56" ry="38" fill="#ffd23f" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-12 -36 q-8 36 0 72 M14 -36 q-8 36 0 72" stroke="#3a2a1a" stroke-width="14" fill="none"/>'
            f'<circle cx="-40" cy="-6" r="7" fill="{INK}"/><path d="M-50 12 q8 6 16 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def think(p, inner=""): return A37.think(p, inner)
def tbee(p): return think(p, f'<g transform="scale(1.2)">{bee(p + "b")}</g>')


def twind(p):
    w = "".join(f'<path d="M-110 {y} q40 -26 80 0 t80 0 q30 -20 30 -40" stroke="#6aa8e8" stroke-width="12" fill="none" stroke-linecap="round"/>' for y in (-40, 10, 60))
    return think(p, w)


def twing(p):
    w = (f'<path d="M-60 40 C-70 -40 0 -90 80 -60 C60 -20 20 20 -20 50Z" fill="#5fb8ff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<path d="M-30 30 q20 -40 70 -66" stroke="#3a90d8" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return think(p, w)


# ------------------------------------------------------------------ flowers
def _trumpet(p, x=0, y=0, rot=0, s=1.0, drop=False):
    d = (f'<ellipse id="{p}-drop" cx="40" cy="6" rx="12" ry="15" fill="#bfe8ff" stroke="#6aa8d8" stroke-width="4"/>' if drop else "")
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M150 0 C200 10 240 40 260 90" stroke="#3a8a3a" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path d="M150 -16 C100 -18 50 -40 0 -54 C-14 -20 -14 20 0 54 C50 40 100 18 150 16Z" fill="{RED}" stroke="{RED_D}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M140 -6 C100 -10 60 -24 20 -34" stroke="{RED_L}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="20" ry="54" fill="#ffd0d6" stroke="{RED_D}" stroke-width="7"/>{d}'
            f'<path d="M156 -18 l20 -18 M160 0 l26 0 M156 18 l20 18" stroke="#3a8a3a" stroke-width="10" stroke-linecap="round"/></g>')


def trumpet(p, rot=0): return f'<g id="{p}">{_trumpet(p, 0, 0, rot, 1.0, True)}</g>'


def _bush():
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                     ((1500, 640, 330, 270, "#2f8a4c"), (1380, 520, 220, 170, "#3f9e5c"), (1620, 480, 230, 170, "#3f9e5c"), (1480, 380, 170, 120, "#4fb56c"),
                      (1300, 760, 200, 150, "#3f9e5c"), (1700, 760, 200, 160, "#2f8a4c"), (1520, 820, 300, 110, "#3f9e5c")))
    lf = "".join(art2._leaf(x, y, s, r, c) for x, y, s, r, c in ((1220, 600, .8, 160, "#57c078"), (1260, 820, .9, 190, "#4fb56c"), (1750, 420, .8, -30, "#57c078"), (1820, 650, .9, 10, "#4fb56c")))
    fl = "".join(_trumpet("bg", x, y, r, .62) for (x, y), r in zip(FLOWERS, (-8, 6, -4, 12, -10)))
    return leaves + lf + fl


def bg_humflowers(p):
    far, mid, near = art2.bg_jungle(p)
    sky_up = '<rect x="-500" y="-1700" width="2920" height="900" fill="#bff0d4"/>'
    return sky_up + far, mid + _bush(), near


art.BG.update({"humflowers": bg_humflowers})
art.PLACE.update({"humflowers": "the red flowers by Mango's tree"})


# ------------------------------------------------------------------ the picture boards
def wingboard(p):
    fan = "".join(f'<path d="M10 -18 C-30 -140 {20 + k * 30} -190 {80 + k * 30} -150 C80 -100 50 -50 26 -14Z" fill="{WINGC}" opacity="{.35 + k * .15}" transform="rotate({-30 + k * 20} 10 -18)"/>' for k in range(4))
    return (f'<g id="{p}"><g transform="translate(330 -40) scale(1.3)">{humwaves(p + "w")}</g>'
            f'<g id="{p}-bird" transform="scale(1.6)">{fan}{_bird(p + "b")}</g></g>')


def nectarboard(p):
    """the flower's mouth at (120, 0); the bird faces it from the left, its tongue's tip just inside the mouth. Parts: -bird, <p>b-tongue, <p>-drop"""
    return (f'<g id="{p}"><g transform="translate(120 0)">{_trumpet(p, 0, 0, 0, 1.5, True)}</g>'
            f'<g id="{p}-bird" transform="translate(-118 30) scale(1.25)"><g transform="scale(-1 1)">{_bird(p + "b")}</g></g></g>')


def backboard(p):
    ghosts = "".join(f'<g transform="translate({-170 * k} 0)" opacity="{.25 - .07 * k}">{_bird(p + "g%d" % k)}</g>' for k in (1, 2))
    arrow = (f'<g id="{p}-arrow"><path d="M120 -150 C260 -220 380 -150 400 -40" stroke="#ff8a1e" stroke-width="22" fill="none" stroke-linecap="round"/>'
             f'<path d="M352 -70 L404 -20 L440 -86Z" fill="#ff8a1e" stroke="#c8580a" stroke-width="6" stroke-linejoin="round"/></g>')
    return f'<g id="{p}"><g transform="scale(1.3)">{arrow}<g id="{p}-bird">{_bird(p + "b")}</g></g></g>'
