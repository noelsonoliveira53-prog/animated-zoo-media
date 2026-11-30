"""Pictures for za_ep22 "Can Mango Build a Bed in the Trees?" (Nov 30 2026). New places and props only: no character, place or older prop is
drawn differently (Mango is art2's monkey, standing or hanging by her tail; Tumble is art2's calf; Milo is art.py's).

Places (every sky runs to y 1100 or further):
  "jungle_eve"   the green jungle (art2.bg_jungle) at sunset: orange sky, a low sun behind the far trunks. Actors stand at y 930.
  "jungle_dusk"  the same jungle a little later: a lilac-blue evening sky, the first stars and a rising moon. Actors stand at y 930.
  "twig_eve"     high in the treetops at sunset, with NO strong branch: one tree trunk on the right; the bendy twig is a prop (twig) that
                 grows out of it, so it can dip. Mango stands on the twig (her feet at the twig's top line).
  "bumpy_eve"    the treetops at sunset (zc_ep06's canopy_eve) with a knobbly branch: round bumps all along the top of the branch (y 430).
  "windy_eve"    the very top of the tallest tree at sunset (zc_ep08's emergent layer, recoloured): the tree tops far below, the branch at y 430,
                 wind lines in the sky.
  "sleeptree"    night above the jungle: dark-blue sky, stars, a round moon, dark tree tops below, and one tall tree whose trunk splits
                 into a wide Y: the fork (where Mango sleeps) has its floor at about (960, 600).
Props:
  twig(p)        a long thin bendy twig with a few leaves, 900 long, anchored at its RIGHT end (where it grows out of the trunk), its top at y 0.
  leafbed(p)     a soft cushion of big leaves, about 300 wide, anchored at its bottom middle.
  bigleaf(p)     one big soft leaf (about 170 long), anchored at its middle.
  wind(p)        three swirly wind lines, about 520 wide, anchored at the middle.
  yfork(p)       the picture-board drawing of a wide branch that splits like a Y, its floor at (0, 0); about 700 wide, 520 tall.
  thin(p)        the picture-board drawing of a thin twig, about 520 long, anchored at its middle.
  sunmoon(p)     the picture-board drawing: a sun on the left (day) and a moon with stars on the right (night), about 900 wide.
"""
import random
import art, art2
import art_zc_ep06               # canopy_eve
import art_zc_ep08 as Z8          # emergent, _crown
from art import INK

BARK, BARK_D, BARK_L = "#8a6238", "#735029", "#a57a4a"


def _warm(s):
    for a, b in (("#3f9e5c", "#3a8a55"), ("#4fb56c", "#4a9f62"), ("#2f8a4c", "#2b7845"), ("#57c078", "#52a86c"), ("#5cb86a", "#58a462"), ("#4aa85a", "#479a56"),
                 ("#3c9550", "#378a4b"), ("#6f9a72", "#8a8a6c"), ("#8fc98f", "#b3b884")):
        s = s.replace(a, b)
    return s


def _dusk(s):
    for a, b in (("#3f9e5c", "#2f6f5c"), ("#4fb56c", "#367b62"), ("#2f8a4c", "#255f4c"), ("#57c078", "#3f8468"), ("#5cb86a", "#3a7a60"), ("#4aa85a", "#346f58"),
                 ("#3c9550", "#2c6450"), ("#6f9a72", "#55707a"), ("#8fc98f", "#5f7f8f"), ("#7a5632", "#5e4a46"), ("#8a6238", "#6a5048")):
        s = s.replace(a, b)
    return s


def _stars(seed, n=50, y0=-900, y1=420):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(-400, 2300):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.choice((3, 4, 5))}" fill="#fff8d6" opacity="{r.uniform(.5, 1):.2f}"/>' for _ in range(n))


def _moon(x, y, r=92):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.6:.0f}" fill="#fff6c9" opacity=".16"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c9"/>'
            f'<circle cx="{x - r * .28:.0f}" cy="{y - r * .22:.0f}" r="{r * .17:.0f}" fill="#efe2a8"/><circle cx="{x + r * .32:.0f}" cy="{y + r * .3:.0f}" r="{r * .12:.0f}" fill="#efe2a8"/>')


# ------------------------------------------------------------------ places
def bg_jungle_eve(p):
    far, mid, near = art2.bg_jungle(p)
    sky = art._sky(p, "#ff9f6e", "#ffe0a8", y0=-1900, y1=1100)
    far = far.split("</linearGradient></defs>", 1)[1].split("/>", 1)[1]        # drop bg_jungle's own sky rect, keep its trunks and crowns
    far = sky + f'<circle cx="1180" cy="560" r="170" fill="#fff0a0" opacity=".3"/><circle cx="1180" cy="560" r="96" fill="#ffe27a"/>' + _warm(far)
    return far, _warm(mid), _warm(near)


def bg_jungle_dusk(p):
    far, mid, near = art2.bg_jungle(p)
    sky = art._sky(p, "#3b3f8e", "#b48ab8", y0=-1900, y1=1100)
    far = far.split("</linearGradient></defs>", 1)[1].split("/>", 1)[1]
    far = sky + _stars(22) + _moon(1460, 250, 80) + _dusk(far)
    return far, _dusk(mid), _dusk(near)


def bg_twig_eve(p):
    far, mid, near = art.BG["canopy_eve"](p)
    mid = mid.split('<path d="M-500 400', 1)[0]                                 # the canopy's leaves without its strong branch
    trunk = (f'<path d="M1700 1400 C1690 900 1700 300 1690 -900 L1900 -900 C1890 300 1900 900 1910 1400Z" fill="{BARK}"/>'
             f'<path d="M1820 1400 C1810 900 1820 300 1810 -900 L1900 -900 C1890 300 1900 900 1910 1400Z" fill="{BARK_D}" opacity=".7"/>'
             + "".join(f'<path d="M{1730 + (k % 2) * 60} {900 - k * 230} q18 -30 4 -70" stroke="#6a4a26" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(7)))
    return far, mid + trunk, near


def bg_bumpy_eve(p):
    far, mid, near = art.BG["canopy_eve"](p)
    bumps = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BARK}" stroke="#6a4a26" stroke-width="7"/>'
                    f'<ellipse cx="{x - rx * .3:.0f}" cy="{y - ry * .3:.0f}" rx="{rx * .3:.0f}" ry="{ry * .25:.0f}" fill="{BARK_L}" opacity=".7"/>'
                    for x, y, rx, ry in ((-300, 404, 46, 30), (-60, 400, 40, 26), (180, 402, 52, 32), (430, 410, 44, 28), (660, 416, 50, 30),
                                         (1160, 420, 48, 30), (1400, 412, 42, 26), (1640, 412, 52, 32), (1900, 412, 44, 28), (2180, 410, 48, 30)))
    knots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="12" fill="#6a4a26"/>' for x, y in ((60, 440), (560, 450), (1280, 452), (1780, 440)))
    return far, mid + bumps + knots, near


def bg_windy_eve(p):
    far, mid, near = art.BG["emergent"](p)
    far = (far.replace("#7fd0ff", "#ff9a72").replace("#dff6ff", "#ffe0a8").replace("#ffe066", "#ffe9a0")
           + "".join(f'<path d="M{x} {y} c80 -40 160 40 240 0 s120 -60 70 -90 s-80 20 -20 40" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/>'
                     for x, y in ((560, 60), (1200, 40), (700, -160), (1500, 300))))
    return _warm(far), _warm(mid), _warm(near)


def bg_sleeptree(p):
    sky = art._sky(p, "#16226a", "#43559f", y0=-1900, y1=1100)
    far = sky + f'<rect x="-500" y="-1900" width="2920" height="200" fill="#16226a"/>' + _stars(31, 120, -1800, 520) + _moon(1520, 140, 96)
    tops = [(-400, 760, 240, 120), (-120, 740, 230, 130), (160, 780, 250, 120), (460, 750, 240, 130), (760, 790, 260, 120), (1060, 760, 240, 130), (1360, 780, 260, 125),
            (1660, 750, 240, 130), (1960, 780, 250, 120), (2260, 760, 240, 130)]
    mid = ("".join(Z8._crown(x, y, rx, ry, "#2f6a62" if k % 2 else "#285d57", "#1d4744") for k, (x, y, rx, ry) in enumerate(tops))
           + "".join(Z8._crown(x + 150, y + 150, rx, ry, "#285d57" if k % 2 else "#336f66", "#1d4744") for k, (x, y, rx, ry) in enumerate(tops))
           + '<rect x="-500" y="960" width="2920" height="1300" fill="#1d4744"/>')
    # the tall tree: one trunk from below that splits into a wide Y; the fork's floor is a broad saddle at y 600 (x 800-1120)
    tree = (f'<path d="M860 2200 C870 1500 880 900 820 640 C760 520 640 380 520 250 L610 190 C720 300 840 440 960 560 C1080 440 1200 300 1310 190 L1400 250 '
            f'C1280 380 1160 520 1100 640 C1040 900 1050 1500 1060 2200Z" fill="{BARK}" stroke="#4a3220" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M980 2200 C990 1500 1000 900 1050 660 C1100 540 1220 400 1340 230 L1400 250 C1280 380 1160 520 1100 640 C1040 900 1050 1500 1060 2200Z" fill="{BARK_D}" opacity=".7"/>'
            + "".join(f'<path d="M{900 + (k % 2) * 70} {1000 + k * 160} q18 -30 4 -70" stroke="#5a3e22" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(5))
            + Z8._crown(480, 170, 230, 120, "#3a7f6a", "#24584c") + Z8._crown(1440, 170, 230, 120, "#3a7f6a", "#24584c")
            + Z8._crown(300, 250, 140, 80, "#336f62", "#24584c") + Z8._crown(1620, 250, 140, 80, "#336f62", "#24584c"))
    return far, mid + tree, ""


art.BG.update({"jungle_eve": bg_jungle_eve, "jungle_dusk": bg_jungle_dusk, "twig_eve": bg_twig_eve, "bumpy_eve": bg_bumpy_eve, "windy_eve": bg_windy_eve, "sleeptree": bg_sleeptree})
art.PLACE.update({"jungle_eve": "the jungle at sunset", "jungle_dusk": "the jungle in the evening", "twig_eve": "the bendy twig", "bumpy_eve": "the bumpy branch",
                  "windy_eve": "the windy treetop", "sleeptree": "the sleeping tree"})


# ------------------------------------------------------------------ props
def _lf(x, y, r, s=1.0, col="#6fae4a", dark="#3f7a2c"):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-80 0 C-40 -46 40 -46 80 0 C40 46 -40 46 -80 0Z" fill="{col}" stroke="{dark}" stroke-width="7"/>'
            f'<path d="M-70 0 L70 0" stroke="{dark}" stroke-width="5" opacity=".7"/></g>')


def twig(p):
    br = (f'<path d="M0 10 C-200 14 -500 20 -900 34" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round"/>'
          f'<path d="M0 10 C-200 14 -500 20 -900 34" stroke="{BARK}" stroke-width="18" fill="none" stroke-linecap="round"/>')
    lv = "".join(_lf(x, y, r, .55, c) for x, y, r, c in ((-860, 10, -30, "#7fbe5a"), (-760, 52, 30, "#5a9a3c"), (-620, 0, -24, "#6fae4a"), (-180, 40, 28, "#7fbe5a"), (-90, -10, -20, "#5a9a3c")))
    return f'<g id="{p}">{br}{lv}</g>'


def leafbed(p):
    cols = ("#7fbe5a", "#6fae4a", "#8fcf66", "#5a9a3c")
    lv = "".join(_lf(x, y, r, s, cols[k % 4]) for k, (x, y, r, s) in enumerate(((-110, -30, -20, .9), (110, -30, 20, .9), (0, -44, 0, 1.0), (-60, -66, -30, .8), (70, -70, 26, .8), (0, -86, 4, .7))))
    return f'<g id="{p}">{lv}</g>'


def bigleaf(p):
    return f'<g id="{p}">' + _lf(0, 0, -20, 1.1, "#7fbe5a") + '</g>'


def wind(p):
    return (f'<g id="{p}">' + "".join(f'<path d="M{x} {y} c80 -40 160 40 240 0 s120 -60 70 -90 s-80 20 -20 40" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>'
                                      for x, y in ((-260, -60), (-180, 40), (-300, 130))) + '</g>')


def yfork(p):
    return (f'<g id="{p}"><path d="M-90 400 C-80 200 -70 80 -120 30 C-180 -60 -280 -180 -360 -300 L-290 -340 C-210 -230 -110 -110 0 -10 C110 -110 210 -230 290 -340 L360 -300 '
            f'C280 -180 180 -60 120 30 C70 80 80 200 90 400Z" fill="{BARK}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            + Z8._crown(-330, -360, 150, 80, "#4fb56c", "#2f8a4c") + Z8._crown(330, -360, 150, 80, "#4fb56c", "#2f8a4c") + '</g>')


def thin(p):
    return (f'<g id="{p}"><path d="M-260 0 C-100 -10 100 10 260 -6" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M-260 0 C-100 -10 100 10 260 -6" stroke="{BARK}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            + _lf(220, -30, -30, .5, "#7fbe5a") + _lf(-200, 26, 24, .5, "#5a9a3c") + '</g>')


def sunmoon(p):
    return (f'<g id="{p}"><circle cx="-300" cy="0" r="210" fill="#ffe9a0" opacity=".5"/><circle cx="-300" cy="0" r="140" fill="#ffd23f" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<path d="M-300 0 m0 -190 v-50" stroke="#ffb81f" stroke-width="16" stroke-linecap="round" transform="rotate({a} -300 0)"/>' for a in range(0, 360, 45))
            + f'<circle cx="300" cy="0" r="200" fill="#2a3a8a"/><circle cx="300" cy="0" r="120" fill="#fff6c9" stroke="{INK}" stroke-width="10"/>'
            f'<circle cx="352" cy="-34" r="104" fill="#2a3a8a"/>'
            + "".join(f'<path d="M{x} {y} l8 18 l20 2 l-15 13 l5 20 l-18 -11 l-18 11 l5 -20 l-15 -13 l20 -2Z" fill="#fff6c9"/>' for x, y in ((380, -150), (440, 60), (220, 120)))
            + '</g>')
