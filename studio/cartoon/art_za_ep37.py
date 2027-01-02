"""Pictures for za_ep37 "Who Has the Big Bright Beak in the Jungle?" (Dec 6 2026). One new place and new props only: no character, place or
older prop is drawn differently (Mango is art2's monkey as she is, Milo is art.py's; the canopy, jungle_path and jungle_picnic are older places).

Place (every sky runs to y 1100 or further):
  "beakhole"  high in the treetops (art2.bg_canopy: one strong branch, its top at y about 400-420) with more leaves above. The big tree trunk
              with the hole is NOT in the background: it is the prop `trunk` (below), so the toucan can sit between the hole's dark inside and the
              bark. Mango sits on the branch (monkey at y 420); keep Milo and Mango left of x 1320 (the trunk is drawn in front of the actors).
Props (drawn IN FRONT of the actors, like every prop):
  trunk(p)    the great tree trunk, 300 wide, from far above the frame to far below it, with the round hole: (0, 0) is the hole's middle; the hole
              is 140 x 180 (dark inside), with a lighter rim. Place it at (HX, HY).
  tin(p)      the toucan IN the hole: placed at the hole's middle (HX, HY) AFTER the trunk. His head sits at (0, 0), his bill points left out of the
              hole. #<p>-bird moves him: x 0 = peeking out, x HIDE = gone inside (a clip shows him only through the hole and, left of the hole,
              in a band where his bill sticks out). Parts inside: #<p>-bill (the bill: nods), the eye blinks with the rig's lid.
  toucan(p)   the toucan standing (out of the hole, on the branch, or on a board): (0, 0) is where his toes hold the branch; he faces LEFT; about
              230 tall (head about (-5, -190)), the bill reaches x -255. Parts: #<p>-bird, #<p>-bill, #<p>-tail, #<p>-wing.
  berry(p)    one round purple berry with a little leaf, 50 across. Anchored at its middle.
  bunch(p)    a bunch of purple berries on a leaf (art_za_ep17's berries). Anchored at the leaf's middle.
  think(p)    an empty thought cloud with three small puffs down to the LEFT. About 320 x 230, anchored at the cloud's middle.
  tbanana(p), tflower(p), tslice(p)   the thought cloud with a banana / a flower / a slice of orange in it (Mango's guesses).
  slice(p)    a slice of orange, about 200 wide. Anchored at the middle of its straight edge.
  fruitrow(p) board drawing: a golden fruit, a slice of orange, a bunch of berries in a row (toucans eat mostly fruit). About 800 wide.
  nestboard(p) board drawing: a tree trunk with a hole and a toucan's head peeking out of it, leaves above. About 700 tall, anchored at its foot.
  tw(p)       three little sparkles (art_za_ep36's twinkle).
"""
import art, art2
from art import INK, eye
import art_za_ep05 as A5
import art_za_ep17 as A17
import art_zc_ep06 as A6
import art_za_ep36 as A36

HX, HY = 1480, 270          # the hole's middle in "beakhole"
HIDE = 330                  # tin's #-bird x when the toucan is inside the hole
BARK, BARK_D, BARK_L, LINE = "#8a6238", "#735029", "#a07446", "#4a3220"
BLACK, BIB, BIB_L = "#22222c", "#ffe066", "#fff4b8"
BILL, BILL_T, BILL_D, RING = "#ff8a1e", "#ffd23f", "#c8580a", "#5fc8ff"


# ------------------------------------------------------------------ place
def bg_beakhole(p):
    far, mid, near = art2.bg_canopy(p)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                     ((300, -70, 460, 170, "#3f9e5c"), (980, -150, 620, 150, "#4fb56c"), (-280, 60, 300, 160, "#4fb56c"), (2260, 20, 320, 200, "#3f9e5c")))
    hang = "".join(art2._leaf(x, y, s, r, c) for x, y, s, r, c in ((520, 120, .9, 80, "#2f8a4c"), (1000, 100, .8, 100, "#57c078")))
    return '<rect x="-500" y="-1900" width="2920" height="1010" fill="#9fe0ff"/>' + far, mid + leaves + hang, near


art.BG.update({"beakhole": bg_beakhole})
art.PLACE.update({"beakhole": "Mango's branch by the tree hole"})


# ------------------------------------------------------------------ props
def trunk(p):
    body = (f'<path d="M-150 -1600 L150 -1600 C140 -600 150 400 170 1400 L-170 1400 C-150 400 -140 -600 -150 -1600Z" fill="{BARK}" stroke="{LINE}" stroke-width="10"/>'
            f'<path d="M60 -1600 L150 -1600 C140 -600 150 400 170 1400 L80 1400 C70 400 60 -600 60 -1600Z" fill="{BARK_D}" opacity=".8"/>'
            + "".join(f'<path d="M{x} {y} q18 -34 4 -80" stroke="#6a4a26" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y in
                      ((-110, -260), (-60, -420), (40, -330), (-120, 300), (50, 330), (-40, 520), (100, 600), (-100, 720), (20, -560)))
            + f'<path d="M-170 160 q-40 30 -70 26" stroke="{LINE}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    hole = (f'<ellipse cx="0" cy="0" rx="90" ry="110" fill="{BARK_L}" stroke="{LINE}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="4" rx="70" ry="90" fill="#1c120a"/><ellipse cx="10" cy="20" rx="50" ry="64" fill="#2a1a0e"/>')
    return f'<g id="{p}">{body}{hole}</g>'


def _bird(pid):
    """the toucan, (0, 0) at his toes on the branch, facing left"""
    tail = f'<g id="{pid}-tail"><path d="M40 -60 C70 -10 86 40 90 90 L54 96 C46 40 30 -10 10 -50Z" fill="{BLACK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
    feet = ''.join(f'<path d="M{x} -30 L{x - 4} 0 M{x - 4} 0 l-16 4 M{x - 4} 0 l12 6" stroke="#5a6a8a" stroke-width="9" fill="none" stroke-linecap="round"/>' for x in (-6, 26))
    body = (f'<ellipse cx="14" cy="-100" rx="62" ry="88" fill="{BLACK}" stroke="{INK}" stroke-width="6" transform="rotate(12 14 -100)"/>'
            f'<path d="M-40 -150 C-56 -110 -44 -70 -10 -54 C0 -90 -4 -130 -20 -160Z" fill="{BIB}"/>'
            f'<path d="M-46 -132 C-50 -110 -40 -90 -26 -84" stroke="{BIB_L}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M-4 -40 C10 -30 40 -30 56 -44" stroke="#d63a3a" stroke-width="14" fill="none" stroke-linecap="round"/>')
    wing = (f'<g id="{pid}-wing"><path d="M20 -150 C70 -140 86 -80 70 -30 C50 -50 20 -90 20 -150Z" fill="#33333f" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M40 -120 q16 30 14 70" stroke="#55556a" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    head = (f'<circle cx="-5" cy="-190" r="50" fill="{BLACK}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-50 -200 C-54 -170 -46 -150 -30 -142 L-20 -170Z" fill="{BIB}"/>'
            f'<circle cx="-14" cy="-198" r="24" fill="{RING}" stroke="#2a8fd0" stroke-width="4"/>' + eye(f"{pid}-eye", -14, -198, 14, iris="#3a2a1a", lid=RING))
    bill = (f'<g id="{pid}-bill">'
            f'<path d="M-40 -222 C-120 -238 -210 -224 -258 -186 C-200 -196 -120 -186 -42 -168Z" fill="{BILL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-44 -220 C-120 -234 -200 -222 -246 -194 C-190 -214 -110 -220 -46 -208Z" fill="{BILL_T}"/>'
            f'<path d="M-42 -168 C-120 -186 -200 -194 -258 -186 C-210 -168 -120 -152 -40 -156Z" fill="{BILL_D}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-258 -186 C-246 -200 -232 -208 -222 -210 L-226 -180Z" fill="{BLACK}"/>'
            f'<path d="M-40 -224 L-42 -156" stroke="{BLACK}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-130 -220 q34 -6 66 -2" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/></g>')
    return f'<g id="{pid}-bird">{tail}{feet}{body}{wing}{head}{bill}</g>'


def toucan(p):
    return f'<g id="{p}">{_bird(p)}</g>'


def tin(p):
    clip = (f'<clipPath id="{p}-clip"><ellipse cx="0" cy="4" rx="70" ry="90"/><rect x="-2000" y="-56" width="2000" height="112"/></clipPath>')
    return (f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}-clip)"><g id="{p}-in"><g transform="translate(5 195)">{_bird(p)}</g></g></g></g>')


def berry(p):
    return (f'<g id="{p}"><circle r="25" fill="#5b2f8a" stroke="{INK}" stroke-width="6"/><circle cx="-8" cy="-9" r="7" fill="#fff" opacity=".8"/>'
            f'<path d="M0 -24 q10 -18 26 -16 q-6 14 -26 16Z" fill="#4fae4a" stroke="{INK}" stroke-width="4"/></g>')


def bunch(p): return A17.berries(p)


def think(p, inner=""):
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="7"/>' for x, y, r in ((-150, 150, 26), (-190, 196, 17), (-218, 232, 11)))
    cloud = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in ((-100, 10, 80), (0, -40, 100), (100, 0, 86), (20, 60, 80), (-60, 60, 70), (120, 60, 60)))
    edge = "".join(f'<circle cx="{x}" cy="{y}" r="{r + 7}" fill="{INK}"/>' for x, y, r in ((-100, 10, 80), (0, -40, 100), (100, 0, 86), (20, 60, 80), (-60, 60, 70), (120, 60, 60)))
    return f'<g id="{p}">{puffs}{edge}{cloud}<g transform="translate(10 14)">{inner}</g></g>'


def slice(p):
    segs = "".join(f'<path d="M0 0 L{x1:.0f} {y1:.0f}" stroke="#ffd9a0" stroke-width="7"/>' for x1, y1 in
                   [(84 * __import__("math").cos(__import__("math").radians(a)), -84 * __import__("math").sin(__import__("math").radians(a))) for a in range(0, 181, 30)])
    return (f'<g id="{p}"><path d="M-100 0 A100 100 0 0 1 100 0Z" fill="#ff9a1e" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-84 0 A84 84 0 0 1 84 0Z" fill="#ffb54a"/>{segs}<path d="M-100 0 L100 0" stroke="{INK}" stroke-width="8"/></g>')


def tbanana(p): return think(p, f'<g transform="scale(.9) rotate(-10)">{A5.banana(p + "b")}</g>')
def tflower(p): return think(p, f'<g transform="scale(1.1)">{A6.flower(p + "f")}</g>')
def tslice(p): return think(p, f'<g transform="translate(0 30) scale(.85)">{slice(p + "s")}</g>')


def fruitrow(p):
    return (f'<g id="{p}"><g id="{p}-a" transform="translate(-280 0) scale(.75)">{art2.fruit(p + "fr")}</g>'
            f'<g id="{p}-b" transform="translate(0 30) scale(.95)">{slice(p + "sl")}</g>'
            f'<g id="{p}-c" transform="translate(280 30) scale(1.0)">{A17.berries(p + "be")}</g></g>')


def nestboard(p):
    tr = (f'<path d="M-130 0 C-120 -200 -130 -480 -150 -700 L150 -700 C130 -480 120 -200 130 0Z" fill="{BARK}" stroke="{LINE}" stroke-width="10"/>'
          f'<path d="M40 0 C40 -200 40 -480 50 -700 L150 -700 C130 -480 120 -200 130 0Z" fill="{BARK_D}" opacity=".8"/>'
          + "".join(f'<path d="M{x} {y} q14 -26 4 -60" stroke="#6a4a26" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-80, -80), (60, -120), (-60, -560), (50, -600))))
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="#2f7a44" stroke-width="7"/>' for x, y, rx, ry, c in
                     ((-160, -690, 170, 80, "#4fb56c"), (150, -700, 180, 86, "#3f9e5c"), (0, -760, 200, 90, "#57c078")))
    hole = (f'<ellipse cx="0" cy="-360" rx="72" ry="90" fill="{BARK_L}" stroke="{LINE}" stroke-width="8"/><ellipse cx="0" cy="-356" rx="56" ry="74" fill="#1c120a"/>')
    head = (f'<g clip-path="url(#{p}-c)"><g transform="translate(18 -175)">{_bird(p + "b")}</g></g>'
            f'<defs><clipPath id="{p}-c"><ellipse cx="0" cy="-356" rx="56" ry="74"/><rect x="-600" y="-400" width="600" height="90"/></clipPath></defs>')
    return f'<g id="{p}">{tr}{leaves}{hole}{head}</g>'


def tw(p): return A36.twinkle(p)
