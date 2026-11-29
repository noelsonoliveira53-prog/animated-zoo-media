"""Pictures for za_ep20 "Can Clover Jump Over the Big Puddle?" (theme title "Clover's Big Jump Over the Puddle", Nov 29 2026). New places, kinds
and props only: no character, place or older prop is drawn differently (Clover is art2.lamb as it is; her friends Pip and Dot are the same lamb
drawing with other colours, made the way art_za_ep16 makes the big sheep).

Places (actors stand at y 930-950 like every place; a bright day just after the rain; every sky runs to y 1100):
  "puddlefield"  the field after the rain: a soft rainbow, wet shiny grass, and on the right the patch of sweet clover (the big puddle is a prop).
  "puddletrack"  a farm track after the rain: a sandy track across the grass, a fence, a haystack far away (the practice puddles are props).
Kinds (registered into art2.RIGS, kit.PT, kit.BOX):
  "lamb_pip" (grey face and legs, light grey wool), "lamb_dot" (brown face and legs, cream wool, a pink bow on her head).
Props:
  bigpuddle(p)   the big puddle: about 860 wide, 170 deep, a muddy rim, sky in the water. Anchored at its middle; #<p> can be scaled.
  longpuddle(p)  the same puddle seen along its length: about 2400 wide (it runs off both edges of the frame). Anchored at its middle.
  midpuddle(p)   a middle puddle (about 420 wide). Anchored at its middle.
  tinypuddle(p)  a tiny puddle (about 220 wide). Anchored at its middle.
  clover(p)      a clump of sweet clover: three-leaf clovers and two pink-and-white clover flowers. Anchored at its foot.
  updrops(p)     the board picture of a drying puddle: little drops rising from a puddle, with up arrows. Anchored at the puddle's middle.
  bigsun(p)      a round smiling sun for the board. Anchored at its middle.
  cookie(p)      a cookie (the wrong answer's picture). Anchored at its middle.
  mudhoof(p)     two little brown mud spots with drips (Clover's muddy hooves). Anchored at the middle between them.
"""
import art, art2, kit
from art import INK
import art_za_ep16 as A16            # registers lamb, sheep_mama, the meadow and the helpers
import art_za_ep18 as A18            # bigtree, trough (registered there)

WATER, WATER_D, RIM = "#8fd2ef", "#5aa6c8", "#9a7a54"


# ------------------------------------------------------------------ kinds: Clover's lamb friends
BOW = ('<g transform="translate(196 -432)"><path d="M0 0 L-34 -22 L-34 22Z M0 0 L34 -22 L34 22Z" fill="#ff7aa2" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>'
       '<circle r="10" fill="#ff7aa2" stroke="' + INK + '" stroke-width="5"/></g>')
_Q = art2.RIGS["lamb"]
for _k, _pal, _mark in (("lamb_pip", {"wool": "#eceae6", "shade": "#cfcbc4", "face": "#8d8782", "leg": "#77716c", "far": "#625d59", "line": "#4a4541"}, ""),
                        ("lamb_dot", {"wool": "#fff4dc", "shade": "#ecd9b4", "face": "#a9805f", "leg": "#8a6548", "far": "#70523a", "line": "#5a4030"}, BOW)):
    art2.RIGS[_k] = dict(_Q, build=A16._sheep(_pal, _mark))
    kit.PT[_k] = dict(kit.PT["lamb"])
    kit.BOX[_k] = kit.BOX["lamb"]


# ------------------------------------------------------------------ places
def _sky_wet(p, bow=True):
    s = (art._sky(p, "#86d3ff", "#eaf8ff", y1=1100) + art._sun(p + "sun", 1640, 170, 80) + art._cloud(p + "c1", 420, 200, .8) + art._cloud(p + "c2", 1180, 150, .6)
         + art._cloud(p + "c3", 1900, 260, .7))
    if bow:      # a soft rainbow low over the far hills on the left (drawn behind the hills; nothing stands on it)
        cols = ("#ff6b6b", "#ffa94d", "#ffe066", "#69db7c", "#4dabf7", "#9775fa")
        s += "".join(f'<path d="M-260 760 A620 520 0 0 1 980 760" stroke="{c}" stroke-width="26" fill="none" opacity=".55" transform="translate(0 {k * 26})"/>'
                     for k, c in enumerate(cols))
    return s


def _cloverbed(x0, x1, y0, y1, seed=3):
    """Lots of little three-leaf clovers and clover flowers between x0..x1, y0..y1 (the sweet clover patch)."""
    import random
    r = random.Random(seed); out = []
    for _ in range(int((x1 - x0) / 22)):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); s = r.uniform(1.0, 1.5)
        out.append(_trefoil(x, y, s, r.choice(("#4f9a3c", "#5aaa46", "#3f8a34"))))
    for _ in range(int((x1 - x0) / 45)):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); out.append(_flower(x, y - 40, r.uniform(1.3, 1.8), r.choice(("#ffb3c8", "#ffffff", "#ff9ab8"))))
    return "".join(out)


def _trefoil(x, y, s=1.0, col="#4f9a3c"):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"><path d="M0 0 V-34" stroke="#3f7f32" stroke-width="6"/>'
            + "".join(f'<circle cx="0" cy="-22" r="16" fill="{col}" transform="translate(0 -34) rotate({a})"/>' for a in (-120, 0, 120)) + '</g>')


def _flower(x, y, s=1.0, col="#ffb3c8"):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"><path d="M0 0 V40" stroke="#3f7f32" stroke-width="6"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="11" fill="{col}" stroke="#d9668a" stroke-width="3"/>' for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 10), (-8, -10), (8, -10), (0, 0)))
            + '</g>')


def bg_puddlefield(p):
    far = (_sky_wet(p) + '<path d="M-500 700 C0 610 500 660 900 630 S1700 600 2420 690 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(1760, 700, .36))
    fence = ("".join(f'<rect x="{x}" y="726" width="18" height="96" rx="6" fill="#f2e6c8"/>' for x in range(-460, 800, 130))
             + '<rect x="-480" y="744" width="1290" height="14" rx="6" fill="#f2e6c8"/><rect x="-480" y="784" width="1290" height="14" rx="6" fill="#f2e6c8"/>')
    mid = ('<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence + A16._tree(2080, 820, .7))
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#7cc95e"/>'
            '<path d="M1340 896 C1500 872 1900 876 2420 888 L2420 1200 L1280 1200Z" fill="#6fbd52"/>'      # the clover patch's ground, a darker green
            + _cloverbed(1380, 2420, 915, 1120)
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffffff" opacity=".8"/>' for x, y in ((120, 980), (380, 1040), (600, 1000), (240, 1100), (520, 1120)))   # raindrops on the grass
            + "".join(A16._blades(x, y, s) for x, y, s in ((60, 1060, 1.1), (520, 1080, 1.0))))
    return far, mid, near


def bg_puddletrack(p):
    far = (_sky_wet(p, bow=False) + '<path d="M-500 690 C0 600 500 650 900 620 S1700 590 2420 680 L2420 820 L-500 820Z" fill="#a8e08a"/>'
           + '<g transform="translate(1720 720)"><path d="M-130 0 Q-120 -150 0 -170 Q120 -150 130 0Z" fill="#f0cf6a" stroke="#b08a2c" stroke-width="8"/></g>')
    fence = ("".join(f'<rect x="{x}" y="716" width="18" height="100" rx="6" fill="#f2e6c8"/>' for x in range(-460, 2400, 130))
             + '<rect x="-480" y="736" width="2900" height="16" rx="6" fill="#f2e6c8"/><rect x="-480" y="778" width="2900" height="16" rx="6" fill="#f2e6c8"/>')
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#7cc95e"/>'
            '<path d="M-500 900 C300 880 1200 900 2420 890 L2420 1060 C1500 1070 600 1050 -500 1070Z" fill="#e2c48e"/>'      # the sandy track
            '<path d="M-500 940 C400 930 1400 946 2420 934 M-500 1020 C500 1010 1400 1030 2420 1016" stroke="#c9a46a" stroke-width="10" fill="none"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((100, 1120, 1.1), (700, 1130, 1.0), (1500, 1120, 1.1), (2000, 1110, 1.0)))
            + A16._flowers(((380, 1110, 11, "#fff"), (1180, 1130, 11, "#ff7aa2"), (1800, 1120, 11, "#ffd23f"))))
    return far, mid, near


art.BG.update({"puddlefield": bg_puddlefield, "puddletrack": bg_puddletrack})
art.PLACE.update({"puddlefield": "the field with the big puddle and the sweet clover", "puddletrack": "the farm track with little puddles"})


# ------------------------------------------------------------------ props
def _puddle(p, rx, ry):
    return (f'<g id="{p}"><ellipse rx="{rx + 18}" ry="{ry + 12}" fill="{RIM}"/><ellipse rx="{rx}" ry="{ry}" fill="{WATER_D}"/>'
            f'<ellipse cy="{-ry * .08:.0f}" rx="{rx * .95:.0f}" ry="{ry * .82:.0f}" fill="{WATER}"/>'
            f'<ellipse cx="{rx * .25:.0f}" cy="{-ry * .25:.0f}" rx="{rx * .22:.0f}" ry="{ry * .18:.0f}" fill="#ffffff" opacity=".75"/>'      # a cloud in the water
            f'<ellipse cx="{rx * .38:.0f}" cy="{-ry * .32:.0f}" rx="{rx * .12:.0f}" ry="{ry * .15:.0f}" fill="#ffffff" opacity=".75"/>'
            f'<path d="M{-rx * .6:.0f} {ry * .2:.0f} q{rx * .1:.0f} -10 {rx * .2:.0f} 0 M{-rx * .1:.0f} {ry * .45:.0f} q{rx * .1:.0f} -10 {rx * .2:.0f} 0" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/></g>')


def bigpuddle(p): return _puddle(p, 430, 86)
def longpuddle(p): return _puddle(p, 1300, 96)
def midpuddle(p): return _puddle(p, 210, 46)
def tinypuddle(p): return _puddle(p, 110, 26)


def clover(p):
    return (f'<g id="{p}">' + _trefoil(-50, 0, 1.5) + _trefoil(10, 0, 1.8, "#5aaa46") + _trefoil(70, 0, 1.4, "#3f8a34")
            + _flower(-30, -100, 1.6) + _flower(50, -120, 1.6, "#ffffff") + '</g>')


def updrops(p):
    d = lambda x, y, s: (f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C20 -10 30 10 30 22 A30 30 0 0 1 -30 22 C-30 10 -20 -10 0 -40Z" '
                         f'fill="#bfe8ff" stroke="{INK}" stroke-width="5"/>')
    arr = lambda x, y: f'<path d="M{x} {y} v-70 m-22 22 l22 -22 l22 22" stroke="#ff8a3d" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<g id="{p}">' + _puddle(p + "-pd", 260, 52).replace(f'<g id="{p}-pd">', '<g>') + d(-120, -150, .7) + d(10, -230, .6) + d(130, -170, .7)
            + arr(-190, -110) + arr(70, -150) + arr(200, -100) + '</g>')


def bigsun(p):
    rays = "".join(f'<path d="M0 -150 V-200" stroke="#ffb703" stroke-width="16" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 40))
    return (f'<g id="{p}">{rays}<circle r="120" fill="#ffe066" stroke="#e8a400" stroke-width="10"/><circle cx="-40" cy="-20" r="12" fill="{INK}"/>'
            f'<circle cx="40" cy="-20" r="12" fill="{INK}"/><path d="M-50 30 Q0 74 50 30" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def cookie(p):
    return (f'<g id="{p}"><circle r="120" fill="#e0a85a" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#6b3f1f"/>' for x, y in ((-50, -40), (40, -60), (10, 10), (-60, 40), (60, 40), (0, 70))) + '</g>')


def mudhoof(p):
    return (f'<g id="{p}">' + "".join(f'<ellipse cx="{x}" cy="0" rx="34" ry="14" fill="#8a5a34" opacity=".9"/><path d="M{x - 10} 8 v20 M{x + 12} 8 v14" stroke="#8a5a34" stroke-width="8" stroke-linecap="round"/>'
                                       for x in (-60, 60)) + '</g>')
