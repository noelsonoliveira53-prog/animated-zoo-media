"""Pictures for zc_ep44 "Why Is the Arctic Fox White in Winter?" (Arctic week, Dec 13 2026). One new place and new props only: no character,
place or older prop is drawn differently (the fox is art_zc_ep18's "arcticfox" / "arcticfox_summer" rig and its arctic_fox() drawing, the
curled-up fox is art_zc_ep18.fox_curl, the fox in the snow is art_za_ep39.foxlump, the snowflake and sun are art_zc_ep18's, Poppy is art2's
"bear", the snowy places are art2's and art_za_ep10's as they are). Props are drawn IN FRONT of the actors.

Read on Dec 13 2026 (quotes in the episode docstring): "The Arctic fox is known for its white winter coat, which helps it blend in with the
snow." / "In the summer, its fur changes to a grayish-brown color" (Columbus Zoo); "Their long, fluffy tails act like a blanket, keeping the fox
warm when it wraps the tail around its body to sleep." (National Geographic Kids).

Place:
  "tundra"       the Arctic in summer: no snow, brown ground, grey rocks, little green plants and a few small flowers, pale blue sky with far
                 grey-brown hills. Feet stand on y 935 like the other places.
Props:
  blendcard(p)   a picture card 1500 x 760, anchored at its middle: on the left a white fox on white snow (hard to see: part -l, its dashed
                 ring -rl hidden), on the right the same white fox on brown ground (easy to see: part -r, ring -rr hidden). -div the line between.
  seasoncard(p)  a picture card 1500 x 760, anchored at its middle: left, winter: a snowflake (-flake) over a white fox on snow (-w); middle an
                 arrow (-arrow, hidden); right, summer: a sun (-sun) over a grey-brown fox on brown ground with rocks (-s).
  tuftrow(p)     three little tufts of shed white fur lying in a row on the ground (-t0 .. -t2).
  foxcurl(p)     the fox asleep, curled up, its bushy tail wrapped round its body and over its nose (-tail, -head, -body, -zz).
  tufts(p)       five little white tufts of fur round (0, 0): -t0 .. -t4 (each drifts away on its own: the winter coat sheds).
  blanketcard(p) a picture card 1500 x 760, anchored at its middle: left the fox asleep with its tail wrapped round it (-fox; its tail is
                 -fox-tail; a dashed ring round the tail over the nose, -ring, hidden); middle an equals sign; right a soft folded blanket (-bl).
"""
import art, art2, kit
from art import INK
import art_zc_ep18 as A18

SNOW, SNOW_SH = "#ffffff", "#dcecfb"
SOIL, SOIL_D, ROCK, ROCK_D, PLANT = "#a98a62", "#8f7350", "#9a9aa0", "#6b6b72", "#4f9a4a"


# ------------------------------------------------------------------ the summer tundra
def _rock(x, y, w, h):
    return (f'<path d="M{x - w} {y} C{x - w} {y - h} {x - w * .2} {y - h * 1.15} {x + w * .3} {y - h} C{x + w} {y - h * .8} {x + w} {y - h * .3} {x + w} {y}Z" '
            f'fill="{ROCK}" stroke="{ROCK_D}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{x - w * .5} {y - h * .7} q{w * .3} {-h * .2} {w * .6} 0" stroke="#c2c2c8" stroke-width="10" fill="none" stroke-linecap="round"/>')


def _tuft(x, y, s=1.0):
    return "".join(f'<path d="M{x + dx * s} {y} q{dx * .3 * s} {-h * .6 * s} {dx * .8 * s} {-h * s}" stroke="{PLANT}" stroke-width="{12 * s:.0f}" fill="none" stroke-linecap="round"/>'
                   for dx, h in ((-24, 50), (-8, 70), (8, 64), (24, 46)))


def _flower(x, y, col):
    return (f'<path d="M{x} {y} l0 -40" stroke="{PLANT}" stroke-width="8" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x + dx}" cy="{y - 44 + dy}" r="11" fill="{col}"/>' for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12)))
            + f'<circle cx="{x}" cy="{y - 44}" r="8" fill="#ffd23f"/>')


def bg_tundra(p):
    far = (art._sky(p, "#a9dcff", "#eef9ff") + art._sun(p + "sun", 1580, 210, 70, "#fff3b0") + art._cloud(p + "c1", 700, 160, .8)
           + '<path d="M-500 700 L-120 480 L240 650 L640 430 L1040 640 L1420 470 L1820 660 L2140 500 L2420 640 L2420 760 L-500 760Z" fill="#b8a48c"/>'
           + '<path d="M-120 480 L-40 530 L-110 545Z M640 430 L730 490 L650 505Z M1420 470 L1500 520 L1430 535Z" fill="#e8f2fa"/>')
    mid = ('<path d="M-500 740 C100 710 700 730 1300 720 S2100 726 2420 734 L2420 960 L-500 960Z" fill="#8fae6a"/>'
           + "".join(_tuft(x, y, .7) for x, y in ((80, 800), (520, 780), (1240, 790), (1780, 800))))
    g = "M-500 935 C200 915 800 930 1300 922 S2100 928 2420 935 L2420 1980 L-500 1980Z"
    near = (f'<path d="{g}" fill="{SOIL_D}" transform="translate(0 -10)"/><path d="{g}" fill="{SOIL}"/>'
            + '<path d="M-500 1060 C300 1030 900 1050 1500 1040 S2200 1046 2420 1050 L2420 1980 L-500 1980Z" fill="#9a7c55"/>'
            + _rock(1700, 960, 130, 150) + _rock(1880, 990, 80, 80) + _rock(140, 990, 90, 100)
            + "".join(_tuft(x, y) for x, y in ((420, 1000), (900, 1030), (1320, 990), (640, 1100), (1500, 1110), (260, 1120)))
            + "".join(_flower(x, y, c) for x, y, c in ((520, 1010, "#ff8fb1"), (1180, 1000, "#b48cff"), (760, 1120, "#ffffff"), (1420, 1080, "#ff8fb1"))))
    return far, mid, near


art.BG.update({"tundra": bg_tundra})
art.PLACE.update({"tundra": "the Arctic in summer, with no snow"})


# ------------------------------------------------------------------ picture cards
def _frame(W, H): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="12"/>'


def _clip(p, W, H): return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'


def _fox(sid, x, y, s, c=A18.AFOX, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{A18.arctic_fox(sid, c)}</g>'


def _ring(pid, x, y, rx, ry):
    return (f'<g id="{pid}" opacity="0"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ff5a5a" stroke-width="14" stroke-dasharray="34 22" stroke-linecap="round"/></g>')


def _snowhalf(x0, x1, H):
    return (f'<rect x="{x0}" y="{-H / 2}" width="{x1 - x0}" height="{H}" fill="#eef7ff"/>'
            f'<path d="M{x0} 60 C{x0 + 200} 40 {x1 - 200} 50 {x1} 64 L{x1} {H / 2} L{x0} {H / 2}Z" fill="{SNOW}"/>'
            + "".join(f'<circle cx="{x0 + dx}" cy="{dy}" r="9" fill="{SNOW_SH}"/>' for dx, dy in ((80, -260), (300, -300), (520, -230), (640, -320), (180, -160), (600, -120))))


def _soilhalf(x0, x1, H, rocks=True):
    r = (_rock(x1 - 120, 230, 70, 80) + _rock(x0 + 110, 250, 50, 50)) if rocks else ""
    return (f'<rect x="{x0}" y="{-H / 2}" width="{x1 - x0}" height="{H}" fill="#bfe6ff"/>'
            f'<path d="M{x0} 60 C{x0 + 200} 40 {x1 - 200} 50 {x1} 64 L{x1} {H / 2} L{x0} {H / 2}Z" fill="{SOIL}"/>'
            f'<path d="M{x0} 230 C{x0 + 200} 214 {x1 - 200} 220 {x1} 232 L{x1} {H / 2} L{x0} {H / 2}Z" fill="#9a7c55"/>' + r
            + _tuft(x0 + 230, 150, .8) + _tuft(x1 - 260, 300, .8))


def blendcard(p, W=1500, H=760):
    """Left: the white fox on white snow (hard to see). Right: the same white fox on brown ground (easy to see)."""
    left = f'<g id="{p}-l">{_snowhalf(-W / 2, 0, H)}{_fox(p + "-fl", -380, 230, .82)}</g>'
    right = f'<g id="{p}-r">{_soilhalf(0, W / 2, H)}{_fox(p + "-fr", 370, 230, .82)}</g>'
    div = f'<path id="{p}-div" d="M0 {-H / 2} L0 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return (f'<g id="{p}">{_clip(p, W, H)}<g clip-path="url(#{p}cl)">{left}{right}</g>{div}'
            f'{_ring(p + "-rl", -370, 80, 290, 200)}{_ring(p + "-rr", 380, 80, 290, 200)}{_frame(W, H)}</g>')


def seasoncard(p, W=1500, H=760):
    """Winter (left): snowflake over the white fox on snow. Summer (right): sun over the grey-brown fox on brown ground."""
    win = (f'<g id="{p}-w">{_snowhalf(-W / 2, 0, H)}{_fox(p + "-fw", -390, 250, .72)}'
           f'<g id="{p}-flake" transform="translate(-570 -230) scale(.8)">{A18.snowflake(p + "-sf")}</g></g>')
    summ = (f'<g id="{p}-s">{_soilhalf(0, W / 2, H, rocks=False)}{_rock(640, 250, 60, 70)}{_fox(p + "-fs", 390, 250, .72, A18.AFOX_S)}'
            f'<g id="{p}-sun" transform="translate(570 -230) scale(.75)">{A18.sun_icon(p + "-su")}</g></g>')
    arrow = (f'<g id="{p}-arrow" opacity="0"><circle cx="0" cy="-200" r="92" fill="#ffffff" stroke="{INK}" stroke-width="10"/>'
             f'<path d="M-50 -200 L40 -200 M10 -236 L48 -200 L10 -164" stroke="#ff7a3d" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    div = f'<path d="M0 {-H / 2} L0 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}">{_clip(p, W, H)}<g clip-path="url(#{p}cl)">{win}{summ}</g>{div}{arrow}{_frame(W, H)}</g>'


def tufts(p):
    """Five little white tufts of fur around (0, 0), each about 60 wide."""
    pts = ((-80, -30), (-20, -80), (50, -40), (100, -100), (10, 10))
    t = lambda x, y: (f'<path d="M{x - 30} {y} C{x - 40} {y - 24} {x - 14} {y - 40} {x} {y - 30} C{x + 14} {y - 44} {x + 40} {y - 26} {x + 30} {y} '
                      f'C{x + 34} {y + 18} {x - 30} {y + 20} {x - 30} {y}Z" fill="#ffffff" stroke="#c9d3de" stroke-width="5"/>')
    return f'<g id="{p}">' + "".join(f'<g id="{p}-t{k}">{t(x, y)}</g>' for k, (x, y) in enumerate(pts)) + '</g>'


def blanketcard(p, W=1500, H=760):
    """Left: the fox asleep, its bushy tail wrapped round it and over its nose (art_zc_ep18.fox_curl). Right: a soft blanket."""
    bg = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#e6f1ff"/><path d="M{-W / 2} 200 L{W / 2} 200 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="{SNOW}"/>'
    fox = f'<g id="{p}-fox" transform="translate(-400 230) scale(.95)">{foxcurl(p + "-fox")}</g>'
    eq = f'<path d="M-50 -10 L50 -10 M-50 44 L50 44" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
    q = "M180 100 C170 -20 200 -120 260 -150 L560 -150 C620 -120 640 -20 630 100 C560 140 260 140 180 100Z"
    checks = "".join(f'<rect x="{x}" y="{y}" width="70" height="60" rx="10" fill="#ffd0dd"/>' for x in (230, 370, 510) for y in (-120, 10)) + \
             "".join(f'<rect x="{x}" y="{y}" width="70" height="60" rx="10" fill="#bfe0ff"/>' for x in (300, 440) for y in (-55, 75) if y < 120)
    bl = (f'<g id="{p}-bl"><path d="{q}" fill="#ffffff" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>{checks}'
          f'<path d="M190 70 C300 100 520 100 620 70" stroke="#ff9ab5" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    return (f'<g id="{p}">{_clip(p, W, H)}<g clip-path="url(#{p}cl)">{bg}{fox}</g>{eq}{bl}'
            f'{_ring(p + "-ring", -230, 100, 210, 130)}{_frame(W, H)}</g>')


def tuftrow(p, n=3, gap=230):
    """n little white tufts of shed fur lying in a row on the ground, gap apart, the first at (0, 0): -t0 .. -t{n-1} (each about 90 wide)."""
    t = lambda x: (f'<path d="M{x - 46} 0 C{x - 60} -36 {x - 22} -62 {x} -46 C{x + 22} -66 {x + 62} -40 {x + 46} 0 C{x + 30} 14 {x - 30} 14 {x - 46} 0Z" '
                   f'fill="#ffffff" stroke="#b9c4d0" stroke-width="7" stroke-linejoin="round"/><path d="M{x - 20} -30 q20 -14 40 0" stroke="#dde5ee" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}">' + "".join(f'<g id="{p}-t{k}">{t(k * gap)}</g>' for k in range(n)) + '</g>'


def foxcurl(p, c=A18.AFOX):
    """The Arctic fox asleep, curled up on the snow, its big bushy tail wrapped round the front of its body and over its nose like a blanket:
    only the closed eyes, the forehead and the ears show above the tail. Feet (bottom) at y 0, about 560 wide, 300 tall. Parts: -tail (pulses),
    -body, -head, -zz (a little Z)."""
    ln = c["line"]
    body = f'<g id="{p}-body"><ellipse cx="-20" cy="-120" rx="240" ry="120" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/>' \
           f'<path d="M-220 -90 Q-60 -40 120 -70" stroke="{c["shade"]}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
    ear = lambda x, r: (f'<g transform="translate({x} -222) rotate({r})"><path d="M-30 10 C-36 -26 -20 -60 0 -70 C20 -60 34 -26 28 10Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="9" stroke-linejoin="round"/>'
                        f'<path d="M-14 2 C-18 -20 -10 -42 0 -50 C10 -42 16 -20 12 2Z" fill="{c["ear"]}"/></g>')
    head = (f'<g id="{p}-head">{ear(110, -16)}{ear(178, 14)}<circle cx="150" cy="-160" r="78" fill="{c["fill"]}" stroke="{ln}" stroke-width="10"/>'
            f'<path d="M206 -150 C246 -146 262 -132 262 -122 C250 -112 226 -112 206 -116Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/>'
            f'<ellipse cx="262" cy="-126" rx="11" ry="9" fill="{c["tip"]}"/>'
            f'<path d="M112 -170 q16 12 32 0 M168 -174 q14 10 28 0" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    td = ("M-250 -150 C-300 -40 -170 26 20 22 C180 18 290 -40 300 -110 C304 -150 280 -168 250 -160 C220 -152 210 -130 190 -116 "
          "C120 -70 20 -56 -80 -66 C-170 -76 -230 -110 -250 -150Z")
    tail = (f'<g id="{p}-tail"><path d="{td}" fill="{c["fill"]}" stroke="{ln}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M-200 -60 C-100 -10 100 -10 230 -80" stroke="{c["shade"]}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M262 -150 q12 10 6 26" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    zz = f'<g id="{p}-zz"><path d="M210 -300 L250 -300 L210 -260 L250 -260" stroke="#5fb0ff" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>'
    sh = '<ellipse cx="0" cy="6" rx="280" ry="18" fill="#000" opacity=".12"/>'
    return f'<g id="{p}">{sh}{body}{head}{tail}{zz}</g>'
