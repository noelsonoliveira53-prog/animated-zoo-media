"""Pictures for za_ep23 "Can Sandy Find the Desert Flowers?" (Nov 30 2026). New places and props only: no character, place or older prop is
drawn differently (Sandy is art.py's calf, Mama art.py's camel, Milo art.py's).

Places (every sky runs to y 1100):
  "dunes_rain"  Sandy's dunes the morning after a rain: the last grey-white clouds going away, a soft rainbow, dark damp patches on the sand,
                two cacti. Actors stand at y 935 (Mama 905).
  "sandflat"    the first spot: only sand, smooth dunes, nothing growing. Actors at y 935.
  "rocky"       the second spot: only rocks, big and small (art.bg_trail's hills with three big round rocks in front). Actors at y 935.
  "thorny"      the third spot: prickly thorn bushes (art._thorn) and one big round cactus on the right. Actors at y 935.
  "greenway"    sand with a line of tiny green plants that winds from the front left to a low hill on the right. Actors at y 935.
  "bloom"       a desert valley full of little flowers (pink, yellow, purple, white) after the rain, far mountains. Actors at y 935.
Props:
  flower(p, col)  one small desert flower, anchored at its foot; about 120 tall.
  seedsoil(p)     the picture-board drawing: the ground in a cut (sand on top, little seeds inside), a rain cloud above with drops (#p-rain,
                  hidden by the shot until the rain), three sprouts (#p-sp, hidden until they come up). Anchored at the middle of the ground line; 900 wide.
  cactusfat(p)    the picture-board drawing: a round cactus with folds; #p-body is the part that gets wider (scaleX around its foot), drops above
                  (#p-drops). Anchored at its foot; about 420 tall.
  bloomboard(p)   the picture-board drawing: three steps left to right: a seed in the ground, a little sprout, a flower. Anchored at the ground line, middle; 1000 wide.
  bunch(p)        a little bunch of flowers that Sandy carries / shows Mama; anchored at its foot.
"""
import math, random
import art
from art import INK

FL_COLS = ("#ff7ab8", "#ffd23f", "#b98cff", "#ffffff", "#ff9a5c")


def _flower(x, y, s=1.0, col="#ff7ab8", centre="#ffb81f", pid=""):
    idattr = f' id="{pid}"' if pid else ""
    petals = "".join(f'<ellipse cx="0" cy="-26" rx="15" ry="24" fill="{col}" stroke="{INK}" stroke-width="4" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return (f'<g{idattr} transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-6 -50 0 -100" stroke="#4f9a3c" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-20" cy="-40" rx="20" ry="9" fill="#5fb04a" transform="rotate(-30 -20 -40)"/><ellipse cx="18" cy="-60" rx="18" ry="8" fill="#5fb04a" transform="rotate(30 18 -60)"/>'
            f'<g transform="translate(0 -110)">{petals}<circle r="15" fill="{centre}" stroke="{INK}" stroke-width="4"/></g></g>')


def _sprout(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-30" stroke="#4f9a3c" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M0 -26 C-30 -44 -40 -20 -6 -22Z M0 -30 C26 -52 40 -26 6 -26Z" fill="#6cc04f" stroke="#3f7a2c" stroke-width="3"/></g>')


def _damp(r, n, y0, y1):
    return "".join(f'<ellipse cx="{r.uniform(-300, 2200):.0f}" cy="{r.uniform(y0, y1):.0f}" rx="{r.uniform(60, 150):.0f}" ry="{r.uniform(8, 16):.0f}" fill="#c98a45" opacity=".55"/>' for _ in range(n))


def _rock(x, y, s=1.0, col="#b98558", dark="#9a6a44"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 C-130 -70 -80 -120 -10 -124 C70 -128 128 -80 124 -10 C122 6 -118 8 -120 0Z" fill="{col}" stroke="#7a5030" stroke-width="7"/>'
            f'<path d="M-60 -96 C-20 -110 30 -110 60 -90" stroke="#d6a77a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M20 -10 C60 -30 90 -40 110 -30 L118 -6Z" fill="{dark}" opacity=".6"/></g>')


def _rainbow(x, y, r):
    cols = ("#ff8a8a", "#ffc46b", "#fff07a", "#8fe08a", "#7ac8ff", "#b49cff")
    return "".join(f'<path d="M{x - r + k * 22} {y} A{r - k * 22} {r - k * 22} 0 0 1 {x + r - k * 22} {y}" stroke="{c}" stroke-width="22" fill="none" opacity=".55"/>' for k, c in enumerate(cols))


def _ground(y, col, seed):
    return f'<rect x="-500" y="{y}" width="2920" height="1200" fill="{col}"/>' + art._dune(y + 6, 12, col, seed)


# ------------------------------------------------------------------ places
def bg_dunes_rain(p):
    r = random.Random(231)
    far = (art._sky(p, "#8fd6ff", "#fff0d2", y0=-1900, y1=1100) + _rainbow(1300, 640, 420)
           + art._cloud(p + "c1", 380, 150, 1.1, "#eef2f7") + art._cloud(p + "c2", 1650, 120, .9, "#e6ebf2") + art._cloud(p + "c3", 950, 90, .6)
           + art._dune(560, 40, "#f2cc92", 3))
    mid = art._dune(660, 50, "#ecb873", 5) + art._cactus(170, 700, .8) + art._cactus(1760, 690, .65)
    near = (art._dune(800, 30, "#e3a65e", 7) + _ground(900, "#dc9c54", 9) + _damp(r, 9, 920, 1060)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="10" fill="#9fd4ef" opacity=".7"/>' for x, y, w in ((420, 1000, 70), (1460, 1030, 90))))
    return far, mid, near


def bg_sandflat(p):
    far = art._sky(p, "#8fd6ff", "#ffeccc", y0=-1900, y1=1100) + art._cloud(p + "c1", 1500, 160, .8) + art._dune(600, 30, "#f3d09a", 61)
    mid = art._dune(700, 34, "#eebf80", 63)
    near = _ground(880, "#e4aa64", 65) + "".join(f'<path d="M{x} {y} q60 -14 120 0" stroke="#d6964f" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
                                                 for x, y in ((200, 980), (640, 1040), (1100, 970), (1560, 1020), (1800, 960), (900, 1080)))
    return far, mid, near


def bg_rocky(p):
    far, mid, near = art.BG["trail"](p)
    far = far.replace('y2="700"', 'y2="1100"').replace('height="1600"', 'height="3000"').replace('y="-900"', 'y="-1900"', 1)
    mid += _rock(300, 830, 1.4) + _rock(1600, 840, 1.2, "#c49268") + _rock(980, 800, .8, "#a87a52")
    near += _rock(-60, 1060, 1.3, "#b07a4e") + _rock(1980, 1050, 1.1)
    return far, mid, near


def bg_thorny(p):
    far = art._sky(p, "#86d2ff", "#ffe6bf", y0=-1900, y1=1100) + art._cloud(p + "c1", 520, 140, .8) + art._dune(590, 36, "#f2cd96", 71)
    mid = (art._dune(690, 30, "#ebbc7c", 73) + art._thorn(p + "t1", 300, 800, 1.1) + art._thorn(p + "t2", 1130, 760, .8)
           + art._thorn(p + "t3", 1370, 770, .6))
    near = _ground(880, "#e1a661", 75) + art._thorn(p + "t4", -60, 1000, 1.3)
    return far, mid, near


def bg_greenway(p):
    far = art._sky(p, "#8fd6ff", "#ffeccc", y0=-1900, y1=1100) + art._cloud(p + "c1", 700, 130, .7) + art._dune(600, 30, "#f3d09a", 81)
    mid = art._dune(700, 50, "#eebf80", 83)
    way = [(-200 + k * 110, 1080 - 18 * k + 40 * math.sin(k * .7)) for k in range(22)]
    sprouts = "".join(_sprout(x, y, 1.1 - k * .03) + _sprout(x + 40, y + 16, .9 - k * .025) for k, (x, y) in enumerate(way))
    near = _ground(880, "#e3a862", 85) + f'<path d="M-260 1100 ' + " ".join(f"L{x:.0f} {y + 10:.0f}" for x, y in way) + '" stroke="#c98a45" stroke-width="70" fill="none" opacity=".4" stroke-linecap="round"/>' + sprouts
    return far, mid, near


def bg_bloom(p):
    r = random.Random(91)
    far = (art._sky(p, "#7fcfff", "#fff3d8", y0=-1900, y1=1100) + art._cloud(p + "c1", 360, 130, .9) + art._cloud(p + "c2", 1560, 170, .7)
           + '<path d="M-500 620 L60 380 L380 560 L760 320 L1100 560 L1500 340 L1900 580 L2420 420 L2420 760 L-500 760Z" fill="#d9a7b8"/>'
           + art._dune(640, 30, "#f0c98e", 91))
    midfl = "".join(_flower(r.uniform(-400, 2300), r.uniform(720, 800), r.uniform(.28, .38), r.choice(FL_COLS)) for _ in range(70))
    mid = art._dune(700, 26, "#e9bd7c", 93) + midfl
    nearfl = "".join(_flower(r.uniform(-400, 2300), r.uniform(880, 1100), r.uniform(.5, .8), r.choice(FL_COLS)) for _ in range(80))
    near = _ground(860, "#dfb06a", 95) + "".join(f'<ellipse cx="{r.uniform(-400, 2300):.0f}" cy="{r.uniform(870, 1080):.0f}" rx="70" ry="18" fill="#7fbf5a" opacity=".5"/>' for _ in range(30)) + nearfl
    return far, mid, near


art.BG.update({"dunes_rain": bg_dunes_rain, "sandflat": bg_sandflat, "rocky": bg_rocky, "thorny": bg_thorny, "greenway": bg_greenway, "bloom": bg_bloom})
art.PLACE.update({"dunes_rain": "the dunes after the rain", "sandflat": "the sandy spot", "rocky": "the rocky spot", "thorny": "the thorny spot",
                  "greenway": "the green line", "bloom": "the flower field"})


# ------------------------------------------------------------------ props
def flower(p, col="#ff7ab8"):
    return f'<g id="{p}">' + _flower(0, 0, 1.0, col) + '</g>'


def bigcactus(p):
    """The big round cactus of the thorny spot, as a prop so the shot can show it fat (anchored at its foot, about 330 tall)."""
    ribs = "".join(f'<path d="M{x} -20 C{x * 1.05:.0f} -150 {x * .8:.0f} -280 {x * .3:.0f} -320" stroke="#2c8048" stroke-width="7" fill="none"/>' for x in (-80, -40, 0, 40, 80))
    sp = "".join(f'<path d="M{x} {y} l{d * 16} -10 M{x} {y} l{d * 16} 8" stroke="#fff3c4" stroke-width="4" stroke-linecap="round"/>' for x, y, d in
                 ((-118, -100, -1), (-112, -200, -1), (118, -110, 1), (110, -210, 1), (-70, -290, -1), (70, -292, 1)))
    return (f'<g id="{p}"><g id="{p}-body"><path d="M-120 0 C-140 -160 -110 -300 0 -330 C110 -300 140 -160 120 0Z" fill="#3fa65f" stroke="{INK}" stroke-width="8"/>{ribs}{sp}</g>'
            + '</g>')


def seedsoil(p):
    seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="10" fill="#7a4a22" stroke="{INK}" stroke-width="4" transform="rotate({a} {x} {y})"/>'
                    for x, y, a in ((-300, 90, 20), (-120, 150, -30), (60, 80, 10), (240, 160, 40), (360, 70, -20), (-380, 190, 0), (150, 230, 25)))
    drops = "".join(f'<path d="M{x} {y} q-14 24 0 30 q14 -6 0 -30Z" fill="#5fb6ee" stroke="#2f7fb8" stroke-width="3"/>' for x, y in ((-200, -300), (-60, -240), (80, -310), (200, -230), (-140, -170), (140, -160)))
    sp = "".join(_sprout(x, 0, 2.0) for x in (-300, 60, 360))
    return (f'<g id="{p}"><rect x="-460" y="0" width="920" height="300" rx="30" fill="#e6b06a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-460 0 H460" stroke="#c98a45" stroke-width="16"/>{seeds}'
            f'<g id="{p}-rain"><g transform="translate(0 -400) scale(1.6)"><ellipse cx="0" cy="0" rx="130" ry="44" fill="#d6dde8"/><ellipse cx="-66" cy="-24" rx="66" ry="46" fill="#d6dde8"/><ellipse cx="54" cy="-32" rx="74" ry="52" fill="#d6dde8"/></g>{drops}</g>'
            f'<g id="{p}-sp">{sp}</g></g>')


def cactusfat(p):
    ribs = "".join(f'<path d="M{x} -10 C{x * 1.1:.0f} -150 {x * .8:.0f} -300 {x * .3:.0f} -380" stroke="#2c8048" stroke-width="9" fill="none"/>' for x in (-90, -45, 0, 45, 90))
    drops = "".join(f'<path d="M{x} {y} q-14 24 0 30 q14 -6 0 -30Z" fill="#5fb6ee" stroke="#2f7fb8" stroke-width="3"/>' for x, y in ((-160, -520), (-40, -560), (90, -510), (190, -470)))
    return (f'<g id="{p}"><g id="{p}-drops">{drops}</g><g id="{p}-body"><path d="M-130 0 C-150 -180 -120 -360 0 -400 C120 -360 150 -180 130 0Z" fill="#3fa65f" stroke="{INK}" stroke-width="9"/>{ribs}'
            f'<path d="M-40 -150 h20 M20 -150 h20" stroke="{INK}" stroke-width="0"/></g>'
            f'<path d="M-200 0 H200" stroke="#c98a45" stroke-width="18" stroke-linecap="round"/></g>')


def bloomboard(p):
    arrow = lambda x: f'<path d="M{x - 70} -120 H{x + 50} M{x + 30} -140 L{x + 60} -120 L{x + 30} -100" stroke="#e08a2a" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<g id="{p}"><rect x="-520" y="0" width="1040" height="120" rx="24" fill="#e6b06a" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-380" cy="50" rx="22" ry="14" fill="#7a4a22" stroke="{INK}" stroke-width="4"/>' + arrow(-220)
            + _sprout(0, 0, 2.6) + arrow(200) + _flower(380, 0, 1.6, "#ff7ab8") + '</g>')


def bunch(p):
    return (f'<g id="{p}">' + _flower(-30, 0, .7, "#ffd23f") + _flower(0, 0, .8, "#ff7ab8") + _flower(30, 0, .7, "#b98cff")
            + '<path d="M-26 -30 Q0 -14 26 -30 L18 -4 Q0 4 -18 -4Z" fill="#ff9ab8" stroke="#b8324f" stroke-width="4"/></g>')
