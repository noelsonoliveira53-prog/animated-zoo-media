"""Pictures for za_ep47 "Whose Stripes Are in the Tall Grass?" (Savanna week, Dec 10 2026). One new place, new props and two more stripe patterns
of art_zc_ep11's zebra rig (registered here as new kinds, the way art_zc_ep11 registers "zebra2"); no character, place or older prop is drawn
differently (Tumble is art2's calf as he is, Milo is art.py's; "savanna" is art2's, "sandtrail" art_zc_ep11's, "acacia" and "waterhole" art_za_ep21's).

From the pages read Dec 10 2026: "All zebras have a unique arrangement of stripes which can be used to identify individuals." (SDZWA Library, Plains
zebra, Physical Characteristics) - so every zebra in this film has its own stripes (rig seeds 3, 11, 23, 31). Black stripes on white, one hoof per
foot: the rig as art_zc_ep11 drew it.

Kinds (rigs): "zebra3" = art_zc_ep11.zebra with seed 23, "zebra4" = seed 31 (same parts, points and box as "zebra").
Place (feet at y 930, as on art2's savanna):
  "tallgrass"  the sunny savanna (art2.bg_savanna) with a band of tall golden grass along the back (middle layer, behind the actors).
Props:
  grasswall(p, w=820)  a thick clump of TALL golden grass, about w wide and 470 tall, anchored at its foot middle. Drawn in FRONT of the actors,
                       so a zebra (scale .5) standing behind it shows only its black-and-white stripes between the blades. -sway (the blades sway).
  zeb(p, seed)         the zebra rig drawn as a prop (for the boards): art_zc_ep11.zebra(p, seed=seed); parts p-neck, p-tail, ...
  tshadow(p), tblanket(p)  the thought cloud (art_za_ep37's) with a dark shadow / a black-and-white striped blanket in it (the friends' guesses).
  eshadow(p)           Tumble's long shadow on the sand: a soft dark elephant shape lying flat on the ground (about 520 wide), anchored at its
                       left end (put it at Tumble's feet).
  reeds(p)             a clump of green reeds by the water (about 260 wide, 330 tall), anchored at its foot. -sway.
  stripeboard(p)       board drawing: two zebras side by side, each with its own stripes, a pink "not the same" sign between them. About 1200 wide,
                       anchored at the ground line middle. Parts -a, -b (the two zebras), -ne (the sign).
  grazeboard(p)        board drawing: a zebra with its head down to a big tuft of green grass. About 900 wide, anchored at the ground middle.
                       Parts -z (the zebra; its neck is <p>z-neck), -g (the grass).
"""
import random
import art, art2
from art import INK
import art_zc_ep11 as Z
import art_za_ep37 as A37

GOLD, GOLD_D, GOLD_L = "#e8c25a", "#c99a35", "#f6dc86"

# ------------------------------------------------------------------ two more stripe patterns (every zebra its own stripes)
art2.RIGS["zebra3"] = dict(art2.RIGS["zebra"], build=lambda p: Z.zebra(p, seed=23))
art2.RIGS["zebra4"] = dict(art2.RIGS["zebra"], build=lambda p: Z.zebra(p, seed=31))
import kit
for _k in ("zebra3", "zebra4"):
    kit.PT[_k] = kit.PT["zebra"]; kit.BOX[_k] = kit.BOX["zebra"]


# ------------------------------------------------------------------ place
def _blades(x0, x1, h, seed, cols=(GOLD, GOLD_D, GOLD_L), sw=14, step=17):
    r = random.Random(seed); out = []
    x = x0
    while x < x1:
        hh = h * r.uniform(.78, 1.05); bend = r.uniform(-60, 60); c = cols[r.randrange(len(cols))]
        out.append(f'<path d="M{x:.0f} 0 Q{x + bend * .3:.0f} {-hh * .55:.0f} {x + bend:.0f} {-hh:.0f}" stroke="{c}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>')
        x += step * r.uniform(.7, 1.3)
    return "".join(out)


def bg_tallgrass(p):
    far, mid, near = art2.bg_savanna(p)
    band = f'<g transform="translate(0 860)">{_blades(-480, 2400, 230, 7, ("#dcb850", "#c9a440", "#e8c86a"), 12, 15)}</g>'
    return far, mid + band, near


art.BG.update({"tallgrass": bg_tallgrass})
art.PLACE.update({"tallgrass": "the tall grass"})


# ------------------------------------------------------------------ props
def grasswall(p, w=820):
    base = (f'<path d="M{-w / 2:.0f} 10 Q{-w / 2 + 40:.0f} -300 {-w / 2 + 120:.0f} -330 L{w / 2 - 120:.0f} -330 Q{w / 2 - 40:.0f} -300 {w / 2:.0f} 10Z" fill="{GOLD_D}" opacity="0"/>')
    back = _blades(-w / 2, w / 2, 470, 3, (GOLD_D, "#b88a2c"), 16, 22)
    front = _blades(-w / 2 + 10, w / 2 - 10, 420, 5, (GOLD, GOLD_L, GOLD_D), 18, 26)
    tufts = "".join(art2._grass(x, 12, 1.6, "#c9a84a") for x in range(int(-w / 2) + 40, int(w / 2), 120))
    return f'<g id="{p}">{base}<g id="{p}-sway">{back}{front}</g>{tufts}</g>'


def zeb(p, seed=3): return Z.zebra(p, seed=seed)


def think(p, inner=""): return A37.think(p, inner)


def tshadow(p):
    sil = ('<g transform="translate(-95 30) scale(.34)" fill="#4a4258"><ellipse cx="200" cy="-200" rx="200" ry="150"/><circle cx="440" cy="-280" r="110"/>'
           '<path d="M500 -230 q60 80 30 190" stroke="#4a4258" stroke-width="50" fill="none" stroke-linecap="round"/>'
           + "".join(f'<rect x="{x}" y="-110" width="70" height="110" rx="20"/>' for x in (40, 150, 260, 340)) + '</g>')
    return think(p, sil)


def tblanket(p):
    st = "".join(f'<rect x="{x}" y="-52" width="18" height="110" fill="{INK}"/>' for x in (-82, -46, -10, 26, 62))
    return think(p, f'<g transform="rotate(-6)"><clipPath id="{p}-bc"><path d="M-100 -52 Q-50 -66 0 -52 T100 -52 L100 58 Q50 44 0 58 T-100 58Z"/></clipPath>'
                    f'<path d="M-100 -52 Q-50 -66 0 -52 T100 -52 L100 58 Q50 44 0 58 T-100 58Z" fill="#fff" stroke="{INK}" stroke-width="7"/>'
                    f'<g clip-path="url(#{p}-bc)">{st}</g><path d="M-100 -52 Q-50 -66 0 -52 T100 -52 L100 58 Q50 44 0 58 T-100 58Z" fill="none" stroke="#ff8fb1" stroke-width="12"/>'
                    + "".join(f'<path d="M{x} {58 + (6 if (x // 20) % 2 else 0)} v22" stroke="#ff8fb1" stroke-width="7" stroke-linecap="round"/>' for x in range(-90, 100, 20)) + '</g>')


def eshadow(p):
    return (f'<g id="{p}" opacity=".32"><path d="M0 0 C60 -40 300 -50 420 -26 C470 -16 520 -6 540 4 C470 18 300 34 120 30 C40 26 -10 14 0 0Z" fill="#3a2a40"/>'
            f'<path d="M500 0 q60 6 80 30" stroke="#3a2a40" stroke-width="30" fill="none" stroke-linecap="round"/></g>')


def reeds(p):
    bl = "".join(f'<path d="M{k * 22} 0 q{-10 + k * 6} -160 {-30 + k * 16} -{300 - abs(k) * 30}" stroke="{c}" stroke-width="13" fill="none" stroke-linecap="round"/>'
                 for k, c in zip(range(-5, 6), ["#5f9a3a", "#7fae4c", "#4f8a30"] * 4))
    tops = "".join(f'<ellipse cx="{-30 + k * 16 + (-10 + k * 6) * 0:.0f}" cy="-{300 - abs(k) * 30}" rx="9" ry="28" fill="#8a5a2a" transform="rotate({k * 4} {-30 + k * 16} -{300 - abs(k) * 30})"/>'
                   for k in (-4, -1, 2, 5))
    return f'<g id="{p}"><g id="{p}-sway">{bl}{tops}</g></g>'


def stripeboard(p):
    ne = (f'<g id="{p}-ne"><circle cx="0" cy="-260" r="62" fill="#ff8fb1" stroke="{INK}" stroke-width="8"/>'
          f'<path d="M-26 -276 h52 M-26 -244 h52" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M22 -300 L-22 -220" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="10" rx="840" ry="40" fill="#e6cd72"/>'
            f'<g transform="translate(-560 0) scale(.8)">{Z.zebra(p + "-a", seed=3)}</g>'
            f'<g transform="translate(560 0) scale(-.8 .8)">{Z.zebra(p + "-b", seed=23)}</g><g transform="translate(0 110)">{ne}</g></g>')


def grazeboard(p):
    g = f'<g id="{p}-g">' + art2._grass(0, 0, 2.6, "#6fae4a") + art2._grass(40, 0, 2.9, "#5a9a3c") + art2._grass(-50, 0, 2.2, "#7fbe58") + '</g>'
    return (f'<g id="{p}"><ellipse cx="0" cy="10" rx="480" ry="34" fill="#e6cd72"/>'
            f'<g transform="translate(-160 0)">{Z.zebra(p + "z", seed=11)}</g><g transform="translate(300 0)">{g}</g></g>')
