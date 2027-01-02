"""Pictures for za_ep27 "Can Sandy Find Some Shade?" (Dec 2 2026). New places and props only: no character, place or older prop is
drawn differently (Sandy is art.py's calf, Mama art.py's camel, Milo art.py's).

The sun is always on the LEFT (behind Sandy, who faces right), so every shade lies to the RIGHT of what makes it.
Places (every sky runs to y 1100):
  "hotdunes"   Sandy's dunes at midday: a big hot sun high on the left with turning rays, pale hot sky, heat lines over the sand
               (group #<p>heat, tween it relatively). Actors stand at y 935 (Mama 905).
  "smallrock"  flat sand with ONE little rock (x 1120) and its little shade to its right. Actors at y 935.
  "cactusspot" flat sand, far dunes, the sun high on the left; the tall cactus is a prop (saguaro). Actors at y 935.
  "bigdune"    flat sand in front of one big dune on the left (its foot from x 0 to x 900); the sun and the dune's shade are props
               (sun, duneshade), so the sun can climb and the shade can shrink. Actors at y 935.
  "dusk"       the dunes at sunset: orange-pink sky, the sun low on the left horizon, the first stars at the top. Actors at y 935 (Mama 905).
  (the ending uses art.py's "night")
Props:
  hotsun(p)      a big sun with rays (#p-rays turns), about 360 across with the glow; anchored at its centre.
  saguaro(p)     a tall cactus with THREE arms (arm tips at about (-150, -430), (150, -560), (-120, -700) from its foot), and its long thin
                 shade lying to the right; anchored at its foot. About 820 tall.
  duneshade(p)   the big dune's cool shade on the sand: a soft dark shape from x 0 to x 620, anchored at its LEFT end (where it touches the
                 dune); shrink it with scaleX around svgOrigin "0 0".
  shade(p)       a camel's shade on the sand: a soft dark oval, 560 wide, anchored at its LEFT end (Sandy's feet).
  coatboard(p)   picture board: the sun on the left, three wavy heat arrows (#p-heat) that stop at a thick furry coat on the right, with a little
                 cool camel face under the coat; anchored at the middle of the ground line, about 1000 wide, 520 tall.
  legsboard(p)   picture board: a camel on its long legs over hot sand (wavy heat lines), an up-and-down arrow (#p-gap) between its tummy and
                 the sand; anchored at the middle of the sand line, about 900 wide, 640 tall.
  bulb is art_za_ep13.think_bulb, sunmoon is art_za_ep22.sunmoon.
"""
import math, random
import art
from art import INK

SHADE = "#7a4a2a"


def _heat(p, xs, y0, gap=70):
    return (f'<g id="{p}heat">' + "".join(f'<path d="M{x} {y0 + k * 6} q30 -{gap / 2} 0 -{gap} q-30 -{gap / 2} 0 -{gap}" stroke="#fff6d6" stroke-width="8" fill="none" '
                                          f'stroke-linecap="round" opacity=".55"/>' for k, x in enumerate(xs)) + '</g>')


def _sunrays(p, r):
    return "".join(f'<path d="M0 {-r - 34} v-56" stroke="#ffb81f" stroke-width="18" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 30))


def _ground(y, col, seed):
    return f'<rect x="-500" y="{y}" width="2920" height="1200" fill="{col}"/>' + art._dune(y + 6, 12, col, seed)


def _rock(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 C-130 -70 -80 -120 -10 -124 C70 -128 128 -80 124 -10 C122 6 -118 8 -120 0Z" fill="#b98558" stroke="#7a5030" stroke-width="7"/>'
            f'<path d="M-60 -96 C-20 -110 30 -110 60 -90" stroke="#d6a77a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M20 -10 C60 -30 90 -40 110 -30 L118 -6Z" fill="#9a6a44" opacity=".6"/></g>')


# ------------------------------------------------------------------ places
def bg_hotdunes(p):
    far = (art._sky(p, "#9fdcff", "#fff1c8", y0=-1900, y1=1100)
           + f'<g transform="translate(560 300)"><circle r="230" fill="#fff3a0" opacity=".35"/><g id="{p}rays">{_sunrays(p, 120)}</g>'
             f'<circle r="120" fill="#ffd23f" stroke="#f0a020" stroke-width="8"/></g>'
           + art._cloud(p + "c1", 1500, 150, .6, "#fff", .8) + art._dune(560, 40, "#f6d49a", 3))
    mid = art._dune(660, 50, "#f2c078", 5) + art._cactus(1780, 700, .6)
    near = (art._dune(800, 30, "#eaae62", 7) + _ground(900, "#e4a456", 9)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#d18f48" opacity=".6"/>' for x, y, w in ((300, 990, 90), (900, 1040, 120), (1500, 980, 80)))
            + _heat(p, (180, 620, 1060, 1420, 1840), 860))
    return far, mid, near


def bg_smallrock(p):
    far = art._sky(p, "#9fdcff", "#ffeccc", y0=-1900, y1=1100) + art._cloud(p + "c1", 1500, 160, .7) + art._dune(600, 30, "#f3d09a", 271)
    mid = art._dune(700, 34, "#eebf80", 273)
    near = (_ground(880, "#e4aa64", 275)
            + "".join(f'<path d="M{x} {y} q60 -14 120 0" stroke="#d6964f" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
                      for x, y in ((180, 990), (560, 1050), (1560, 1030), (1820, 970)))
            + f'<ellipse cx="1240" cy="940" rx="120" ry="20" fill="{SHADE}" opacity=".38"/>' + _rock(1120, 945, .55))
    return far, mid, near


def bg_cactusspot(p):
    far = (art._sky(p, "#96d8ff", "#ffeac4", y0=-1900, y1=1100) + art._cloud(p + "c1", 1600, 130, .7)
           + '<path d="M-500 640 L100 470 L420 600 L820 430 L1200 600 L1600 450 L2000 610 L2420 500 L2420 760 L-500 760Z" fill="#e9bf96"/>'
           + art._dune(640, 30, "#f2cd96", 281))
    mid = art._dune(720, 30, "#ebbc7c", 283) + art._thorn(p + "t1", 220, 790, .7)
    near = _ground(880, "#e1a661", 285) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#cf9050" opacity=".6"/>' for x, y, w in ((200, 1000, 90), (760, 1050, 110)))
    return far, mid, near


def bg_bigdune(p):
    far = art._sky(p, "#9fdcff", "#fff0c8", y0=-1900, y1=1100) + art._cloud(p + "c1", 1550, 150, .7) + art._dune(620, 24, "#f4d39c", 291)
    mid = ('<path d="M-400 930 C-300 700 -80 380 220 360 C470 350 700 640 980 930Z" fill="#f0bd78" stroke="#d99b55" stroke-width="6"/>'
           '<path d="M60 420 C200 360 330 380 420 450" stroke="#fbdcaa" stroke-width="20" fill="none" stroke-linecap="round" opacity=".8"/>'
           '<path d="M600 640 C700 740 820 840 900 925" stroke="#d99b55" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/>')
    near = _ground(910, "#e3a862", 295) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#cf9050" opacity=".6"/>' for x, y, w in ((1500, 1000, 90), (300, 1050, 110), (1800, 1060, 70)))
    return far, mid, near


def bg_dusk(p):
    r = random.Random(27)
    stars = "".join(f'<circle cx="{r.uniform(-400, 2300):.0f}" cy="{r.uniform(-900, 120):.0f}" r="{r.choice((3, 4, 5))}" fill="#fff8d6" opacity="{r.uniform(.5, .9):.2f}"/>' for _ in range(40))
    far = (art._sky(p, "#5b5ea8", "#ffb27a", y0=-1900, y1=1100) + stars
           + '<circle cx="260" cy="590" r="170" fill="#ffd28a" opacity=".35"/><circle cx="260" cy="590" r="110" fill="#ff9f5a"/>'
           + art._dune(590, 40, "#d9926a", 297))
    mid = art._dune(680, 50, "#c98060", 298) + art._cactus(1760, 700, .62, "#3f8a5a", "#2c6a48")
    near = _ground(900, "#c97f55", 299) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#b06a46" opacity=".6"/>' for x, y, w in ((300, 990, 90), (1100, 1040, 120), (1600, 980, 80)))
    return far, mid, near


art.BG.update({"hotdunes": bg_hotdunes, "smallrock": bg_smallrock, "cactusspot": bg_cactusspot, "bigdune": bg_bigdune, "dusk": bg_dusk})
art.PLACE.update({"hotdunes": "the hot dunes at midday", "smallrock": "the little rock", "cactusspot": "the tall cactus", "bigdune": "the big dune",
                  "dusk": "the dunes at sunset"})


# ------------------------------------------------------------------ props
def hotsun(p):
    return (f'<g id="{p}"><circle r="200" fill="#fff3a0" opacity=".35"/><g id="{p}-rays">{_sunrays(p, 110)}</g>'
            f'<circle r="110" fill="#ffd23f" stroke="#f0a020" stroke-width="8"/></g>')


def saguaro(p):
    G, D = "#3fa65f", "#2c8048"
    def arm(x0, y0, dx, up, w=60):
        sgn = 1 if dx > 0 else -1
        d = f"M{x0} {y0} H{x0 + dx} V{y0 - up}"
        return (f'<path d="{d}" stroke="{INK}" stroke-width="{w + 16}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" stroke="{G}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M{x0 + dx} {y0 - 10} V{y0 - up + 10}" stroke="{D}" stroke-width="6" fill="none"/>')
    sp = "".join(f'<path d="M{x} {y} l{d * 14} -8 M{x} {y} l{d * 14} 8" stroke="#fff3c4" stroke-width="4" stroke-linecap="round"/>' for x, y, d in
                 ((-52, -160, -1), (52, -240, 1), (-52, -380, -1), (52, -520, 1), (-52, -640, -1), (52, -760, 1), (-180, -380, -1), (180, -500, 1), (-150, -660, -1)))
    shade = f'<path d="M20 -6 L620 -16 Q680 4 620 24 L20 26Z" fill="{SHADE}" opacity=".42"/>'
    trunk = (f'<rect x="-60" y="-820" width="120" height="830" rx="60" fill="{INK}"/><rect x="-52" y="-812" width="104" height="818" rx="52" fill="{G}"/>'
             + "".join(f'<path d="M{x} -20 V-790" stroke="{D}" stroke-width="6"/>' for x in (-20, 20)))
    return (f'<g id="{p}">{shade}' + arm(-40, -260, -110, 170) + arm(40, -380, 110, 180) + arm(-40, -560, -80, 140, 50) + trunk + sp + '</g>')


def duneshade(p):
    return (f'<g id="{p}"><path d="M-80 -40 C120 -70 460 -50 660 6 C460 70 120 80 -80 60Z" fill="{SHADE}" opacity=".42"/></g>')


def shade(p):
    return f'<g id="{p}"><path d="M0 -10 C140 -40 440 -36 560 2 C440 40 140 46 0 26Z" fill="{SHADE}" opacity=".36"/></g>'


def coatboard(p):
    fur = "".join(f'<path d="M{x} {y} q-16 -34 10 -46 q26 -8 18 20 q-8 18 -22 8" stroke="#b8793a" stroke-width="12" fill="none" stroke-linecap="round"/>'
                  for x in range(60, 460, 70) for y in (-380, -300, -220))
    arrows = "".join(f'<path d="M-300 {y} q40 -30 80 0 t80 0 t80 0" stroke="#ff7a2a" stroke-width="16" fill="none" stroke-linecap="round"/>'
                     f'<path d="M-50 {y - 26} L-14 {y} L-50 {y + 26}" stroke="#ff7a2a" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     for y in (-400, -300, -200))
    sun = f'<g transform="translate(-400 -300)"><g>{_sunrays(p, 70)}</g><circle r="70" fill="#ffd23f" stroke="#f0a020" stroke-width="7"/></g>'
    coat = (f'<path d="M20 -460 C120 -500 420 -500 500 -440 L500 -140 C420 -110 120 -110 20 -140Z" fill="#e8b26e" stroke="{INK}" stroke-width="9"/>{fur}')
    face = (f'<g transform="translate(260 -40)"><ellipse cx="0" cy="0" rx="90" ry="62" fill="#e8b26e" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="-30" cy="-12" r="9" fill="{INK}"/><circle cx="30" cy="-12" r="9" fill="{INK}"/><path d="M-26 18 Q0 38 26 18" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}">{sun}<g id="{p}-heat">{arrows}</g>{coat}{face}<path d="M-500 0 H520" stroke="#c98a45" stroke-width="16" stroke-linecap="round"/></g>'


def legsboard(p):
    cam = f'<g transform="scale(.8)">{art.camel(p + "c", 1)}</g>'
    sand = f'<rect x="-460" y="0" width="920" height="90" rx="24" fill="#e6b06a" stroke="{INK}" stroke-width="7"/>'
    heat = "".join(f'<path d="M{x} -12 q22 -24 0 -48 q-22 -24 0 -48" stroke="#ff8a3a" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (-380, -300, 330, 410))
    gap = (f'<g id="{p}-gap"><path d="M10 -30 V-180" stroke="#2f7fb8" stroke-width="14" stroke-linecap="round"/>'
           f'<path d="M-14 -60 L10 -26 L34 -60 M-14 -150 L10 -184 L34 -150" stroke="#2f7fb8" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{p}">{sand}{heat}{cam}{gap}</g>'
