"""Pictures for za_ep21 "Can Tumble Find a Friend to Play With?" (Nov 29 2026). New places and props only: no character, place or older prop is
drawn differently (Tumble is art2's calf as it is; Gigi the giraffe and the zebras are art_zc_ep11's rigs; Pip, Kiki and Bo are art_za_ep03's birds).

Places (actors stand at y 920-940 like every place; every sky runs to y 1100):
  "acacia"     the savanna with one great flat-topped acacia on the right: its crown is high (y 130-330, x 1190-2120), where only a giraffe reaches.
  "waterhole"  the savanna water hole, full of water: a wide blue pool in front (top edge y 940), reeds; the friends stand behind its near edge.
Props:
  leaves(p)    a high branch of the acacia with leaves, for the picture board (about 700 wide). Anchored at the branch's left end.
  tongue(p)    a long dark purple giraffe tongue curling up round a leaf (giraffe units: put it at the mouth). Anchored at its root.
  shower(p)    cool water falling in drops (an arc of drops, about 300 wide). Anchored at its top middle.
  grass(p)     a tuft of savanna grass for the board. Anchored at its foot.
  herdline(p)  the board picture of a herd: many little zebra shapes in a row on a plain. Anchored at its middle.
"""
import art, art2
from art import INK

WATER, WATER_L, WATER_D = "#58b9e8", "#bfe6fb", "#3f9fd0"


def _big_acacia(x, y, s=1.0):
    col, dark, light = "#6f9a4a", "#57803a", "#86b25a"
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-40 0 Q-60 -260 -20 -470 L-260 -600 L-236 -622 L0 -510 L30 -640 L60 -636 L44 -500 L250 -610 L270 -588 L40 -460 Q30 -240 50 0Z" fill="#8a6238"/>'
            f'<path d="M10 0 Q0 -240 20 -460 L40 -460 Q30 -240 50 0Z" fill="#735029" opacity=".7"/>'
            f'<ellipse cx="-20" cy="-640" rx="470" ry="96" fill="{dark}"/><ellipse cx="0" cy="-680" rx="440" ry="96" fill="{col}"/>'
            f'<ellipse cx="-200" cy="-720" rx="240" ry="70" fill="{light}"/><ellipse cx="200" cy="-730" rx="220" ry="66" fill="{col}"/>'
            f'<ellipse cx="-330" cy="-610" rx="150" ry="60" fill="{col}"/></g>')


def bg_acacia(p):
    far, mid, near = art2.bg_savanna(p)
    return far, mid + _big_acacia(1660, 940, 1.0), near


def bg_waterhole(p):
    far, mid, _ = art2.bg_savanna(p)
    reed = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<path d="M{k * 16} 0 q{-8 + k * 5} -60 {-18 + k * 14} -112" stroke="#7fae4c" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(-2, 3)) + '</g>'
    near = ('<rect x="-500" y="840" width="2920" height="1200" fill="#e0bf5c"/>' + art2._hill("M-500 860 C300 820 900 850 1400 832 S2100 840 2420 850 L2420 900 L-500 900Z", "#e0bf5c")
            + f'<ellipse cx="1060" cy="1060" rx="1060" ry="128" fill="#b9974f"/><ellipse cx="1060" cy="1066" rx="1020" ry="112" fill="{WATER_D}"/>'
            + f'<ellipse cx="1060" cy="1074" rx="990" ry="100" fill="{WATER}"/>'
            + "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
                      for x, y in ((300, 1040), (820, 1090), (1300, 1050), (1640, 1100), (560, 1120)))
            + reed(40, 1010, 1.2) + reed(2010, 1000, 1.3) + reed(130, 1130, 1.0) + art2._grass(1880, 930, 1.0) + art2._grass(240, 930, .9))
    return far, mid, near


art.BG.update({"acacia": bg_acacia, "waterhole": bg_waterhole})
art.PLACE.update({"acacia": "the tall acacia tree", "waterhole": "the water hole"})


# ------------------------------------------------------------------ props
def _leaf(x, y, r, s=1.0, col="#6fae4a"):
    return f'<ellipse cx="0" cy="0" rx="34" ry="14" fill="{col}" stroke="#3f7a2c" stroke-width="4" transform="translate({x} {y}) rotate({r}) scale({s})"/>'


def leaves(p):
    br = '<path d="M0 0 C200 -20 420 -10 700 -60" stroke="#8a6238" stroke-width="30" fill="none" stroke-linecap="round"/>'
    lv = "".join(_leaf(x, y + (18 if k % 2 else -18), (30 if k % 2 else -30), 1.1, ("#6fae4a", "#86c25a", "#5a9a3c")[k % 3])
                 for k, (x, y) in enumerate((80 + i * 52, -6 - i * 4.5) for i in range(12)))
    return f'<g id="{p}">{br}{lv}</g>'


def tongue(p):
    d = "M0 0 C18 -6 34 -22 40 -46 C44 -64 34 -76 22 -70"
    return (f'<g id="{p}"><path d="{d}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="#6a4a8a" stroke-width="12" fill="none" stroke-linecap="round"/>' + _leaf(30, -80, -30, .7) + '</g>')


def shower(p):
    d = lambda x, y, s: (f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C20 -10 30 10 30 22 A30 30 0 0 1 -30 22 C-30 10 -20 -10 0 -40Z" '
                         f'fill="{WATER}" stroke="{WATER_D}" stroke-width="6"/>')
    return f'<g id="{p}">' + "".join(d(x, y, s) for x, y, s in ((-130, 40, .7), (-60, 0, .8), (10, 50, .7), (80, 10, .8), (140, 60, .6), (-100, 120, .6), (40, 130, .7), (110, 170, .5), (-30, 190, .6))) + '</g>'


def grass(p):
    return f'<g id="{p}">' + art2._grass(-30, 0, 1.6, "#7fae4c") + art2._grass(30, 0, 1.9, "#6a9a3c") + art2._grass(80, 0, 1.4, "#7fae4c") + '</g>'


def herdline(p):
    z = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-70" width="120" height="50" rx="24" fill="#fff" stroke="{INK}" stroke-width="7"/>'
                         + "".join(f'<path d="M{a} -68 v46" stroke="{INK}" stroke-width="9"/>' for a in (-34, -12, 10, 32))
                         + f'<path d="M50 -60 L84 -110 L104 -100 L76 -50Z" fill="#fff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                         + "".join(f'<path d="M{a} -22 v44" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for a in (-44, -24, 26, 46)) + '</g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="30" rx="560" ry="60" fill="#e6cd72"/>'
            + "".join(z(x, y, s) for x, y, s in ((-420, 10, .8), (-250, -10, .9), (-80, 20, 1.0), (90, -6, .9), (260, 16, 1.0), (420, -4, .8), (-170, 50, .7), (170, 54, .7))) + '</g>')
