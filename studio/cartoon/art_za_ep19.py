"""Pictures for za_ep19 "Where Does Hazel Sleep in the Day?" (theme title "Hazel and the Crunchy Leaf Bed", Nov 28 2026). New places and props
only: no character, place or older prop is drawn differently (Hazel is art2.hedgehog as it is; the night-wood helpers come from art_za_ep17).

Places (actors stand at y 930-950 like every place; all at dawn or in the early morning, bright enough to read faces):
  "dawnfield"   the far side of the wood at dawn: a pink sky, the sun not up yet, a few pines and a path (no nest here: Hazel walked far tonight).
  "windyhill"   the top of a little hill: long grass bending, a lone small tree leaning, clouds streaking (the windy spot).
  "brookside"   a soft bank by a little brook: puddles, dewy reeds, wet stones (the wet spot).
  "sunnymeadow" an open meadow in full morning sun: no tree, no shade, a big bright sun (the bright spot).
  "oakpatch"    under a big old oak: a carpet of dry fallen leaves and tufts of long dry grass (where they gather the bed).
  "bramble"     the shady hollow under a big thick bush: dry ground, soft light, out of the wind (Hazel's new nest place).
Props:
  gust(p)       three long curly wind lines. Anchored at the middle. #<p>-g slides.
  flyleaf(p)    one orange leaf. Anchored at its middle (blown about by tweens).
  drops(p)      three falling water drops. Anchored at the top one.
  splash(p)     a little splash ring on a puddle. Anchored at its middle.
  glare(p)      bright rays round a point (the sun too bright). Anchored at its middle. #<p>-r turns.
  bundle(p)     a few dry leaves and grass held together (what Milo carries in his beak). Anchored at its middle.
  grass(p)      a tuft of long dry grass. Anchored at its foot.
  nestbig(p)    a round loose nest of dry leaves and grass with a doorway (the new bed). Anchored at its foot; about 520 wide, 230 tall.
  hogball(p)    Hazel curled up into a ball: the spiny dome all round, her ear, a shut eye and the tip of her snout tucked in.
                Anchored at its foot, in hedgehog units (put it at Hazel's feet with Hazel's scale).
  nestcard(p)   a round board card: a nest of leaves and grass under a bush. Anchored at its middle.
"""
import math, random
import art, art2, kit
from art import INK
import art_za_ep17 as A17

_pine, _bush, _fern, _leaves = A17._pine, A17._bush, A17._fern, A17._leaves_ground


def _grassblades(seed, y0, y1, n, lean=0, cols=("#7fc85a", "#6db84c", "#92d46a")):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x = r.uniform(-450, 2350); y = r.uniform(y0, y1); h = r.uniform(50, 110); c = r.choice(cols)
        out.append(f'<path d="M{x:.0f} {y:.0f} q{lean * .5 + 6:.0f} {-h * .6:.0f} {lean + 4:.0f} {-h:.0f}" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def _dry_grass(x, y, s=1.0):
    blades = "".join(f'<path d="M{dx} 0 q{dx * .3 + 8} -90 {dx * .8 + 14} -{160 - abs(dx)}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                     for dx, c in ((-50, "#d9b45a"), (-25, "#e6c46a"), (0, "#c9a24a"), (25, "#e6c46a"), (50, "#d9b45a")))
    return f'<g transform="translate({x} {y}) scale({s})">{blades}</g>'


def _dawn_sky(p, c1="#ff9fb8", c2="#ffe2a6", sun=None):
    sky = art._sky(p, c1, c2, y1=1100)
    if sun: sky += f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2] * 2.3:.0f}" fill="#fff3c4" opacity=".45"/>' + art._sun(p + "sun", sun[0], sun[1], sun[2], "#ffb84d")
    return sky


def bg_dawnfield(p):
    far = (_dawn_sky(p) + art._cloud(p + "c1", 560, 230, .8, "#ffd9e2", .9) + art._cloud(p + "c2", 1380, 300, .6, "#ffe6cf", .9)
           + '<path d="M-500 720 C0 640 600 690 1000 650 S1800 630 2420 700 L2420 830 L-500 830Z" fill="#a8d48e"/>'
           + "".join(_pine(x, 790, s, "#5e9f78", "#6fb388", "#7a5a4a") for x, s in ((120, .8), (300, .65), (1720, .85), (1920, .7))))
    mid = ('<path d="M-500 800 C200 750 700 780 1200 760 S2000 750 2420 790 L2420 910 L-500 910Z" fill="#8fce74"/>'
           )
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#80c962"/>' + _fern(1600, 1000, .8, "#3f9f5a") +
            '<path d="M-500 1010 C200 960 700 990 1100 960 S1900 930 2420 960 L2420 1060 L-500 1080Z" fill="#c9a77a" opacity=".55"/>'
            + _grassblades(51, 890, 1100, 50) + _fern(-40, 1010, .9, "#3f9f5a"))
    return far, mid, near


def bg_windyhill(p):
    streaks = "".join(f'<path d="M{x} {y} q120 -30 240 0 t240 0" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".55"/>'
                      for x, y in ((100, 220), (900, 160), (1400, 330), (420, 400)))
    far = _dawn_sky(p, "#ffb3c4", "#ffe9b8") + art._cloud(p + "c1", 700, 250, .7, "#ffe6ee", .9) + art._cloud(p + "c2", 1500, 200, .5, "#fff0dc", .9) + streaks
    tree = ('<g transform="translate(1640 820) skewX(-14)"><rect x="-22" y="-260" width="44" height="260" fill="#8a5a3c"/>'
            '<circle cx="40" cy="-300" r="110" fill="#6fb85a"/><circle cx="120" cy="-260" r="80" fill="#7fc86a"/><circle cx="-30" cy="-250" r="70" fill="#7fc86a"/></g>')
    mid = '<path d="M-500 900 C0 760 600 660 1000 650 S1900 720 2420 860 L2420 980 L-500 980Z" fill="#9ccf7a"/>' + tree + _grassblades(61, 700, 900, 40, 60)
    near = ('<rect x="-500" y="900" width="2920" height="1200" fill="#86c362"/>' + _grassblades(63, 900, 1110, 90, 70, ("#6db84c", "#5aa63f", "#7fc85a")))
    return far, mid, near


def bg_brookside(p):
    far = (_dawn_sky(p, "#ffb8c8", "#fff0c8", (1600, 640, 70)) + art._cloud(p + "c1", 560, 220, .7, "#ffe6ee", .9)
           + "".join(_pine(x, 760, s, "#5e9f78", "#6fb388", "#7a5a4a") for x, s in ((-60, .8), (180, .65), (2000, .8))))
    brook = ('<path d="M-500 790 C100 770 700 800 1200 780 S2000 770 2420 790 L2420 880 C1800 870 1000 900 -500 880Z" fill="#7fc8e8"/>'
             '<path d="M-200 820 h200 M500 835 h260 M1300 815 h220 M1800 840 h180" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".8"/>')
    reeds = "".join(f'<g transform="translate({x} 870)"><path d="M0 0 q-6 -110 6 -200" stroke="#4f9a52" stroke-width="10" fill="none"/>'
                    f'<rect x="-6" y="-240" width="18" height="60" rx="9" fill="#8a5a3c"/></g>' for x in (140, 190, 1720, 1780, 1840))
    mid = '<path d="M-500 760 C200 740 700 760 1200 750 S2000 740 2420 760 L2420 790 L-500 800Z" fill="#8fce74"/>' + brook + reeds
    puddles = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .22:.0f}" fill="#8fd2ef" stroke="#5aa6c8" stroke-width="5"/>' for x, y, rx in ((300, 1000, 120), (1300, 1040, 160), (1750, 980, 90), (820, 1080, 100)))
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="#9aa2b8" stroke="{INK}" stroke-width="6"/>' for x, y, r in ((60, 940, 50), (1960, 950, 60)))
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#6f9a5a"/>'
            '<path d="M-500 900 C300 890 900 910 1500 896 S2200 900 2420 892 L2420 940 L-500 940Z" fill="#7aa864"/>' + puddles + stones
            + _grassblades(71, 900, 1100, 40, 0, ("#5a9f52", "#4f8f4a")))
    return far, mid, near


def bg_sunnymeadow(p):
    far = (art._sky(p, "#7fd0ff", "#d6f2ff", y1=1100) + '<circle cx="1500" cy="240" r="330" fill="#fff6c9" opacity=".5"/>' + art._sun(p + "sun", 1500, 240, 130, "#ffd54d")
           + '<path d="M-500 740 C0 690 600 720 1000 700 S1800 690 2420 730 L2420 840 L-500 840Z" fill="#a6dc7e"/>')
    fc = ("#ff8fa8", "#ffffff", "#c4a0ff", "#ff8fa8", "#ffffff", "#c4a0ff", "#ff8fa8", "#ffffff")
    flowers = "".join(f'<g transform="translate({x} {y})"><circle r="14" fill="{fc[k]}"/><circle r="6" fill="#ffe14d"/></g>'
                      for k, (x, y) in enumerate(((120, 960), (420, 1040), (700, 990), (1250, 1060), (1500, 980), (1820, 1030), (980, 1090), (240, 1100))))
    mid = '<path d="M-500 800 C200 770 700 790 1200 775 S2000 770 2420 800 L2420 910 L-500 910Z" fill="#9ad874"/>' + _grassblades(81, 790, 900, 30)
    near = '<rect x="-500" y="870" width="2920" height="1200" fill="#8fd16a"/>' + _grassblades(83, 890, 1110, 60) + flowers
    return far, mid, near


def bg_oakpatch(p):
    far = (_dawn_sky(p, "#ffc4a8", "#fff2c8", (300, 560, 70)) + art._cloud(p + "c1", 1300, 200, .7, "#ffe6d8", .9)
           + "".join(_pine(x, 780, s, "#5e9f78", "#6fb388", "#7a5a4a") for x, s in ((900, .55), (1100, .6))))
    oak = ('<g transform="translate(1520 880)"><path d="M-90 0 C-70 -200 -80 -380 -40 -500 L40 -500 C80 -380 70 -200 100 0Z" fill="#7a5034" stroke="#5a3820" stroke-width="10"/>'
           '<path d="M-40 -440 C-140 -520 -260 -540 -330 -520 M30 -460 C140 -560 260 -560 320 -530" stroke="#7a5034" stroke-width="40" fill="none" stroke-linecap="round"/>'
           '<circle cx="-280" cy="-640" r="190" fill="#d98a3c"/><circle cx="0" cy="-720" r="240" fill="#e6a04a"/><circle cx="290" cy="-640" r="190" fill="#d98a3c"/>'
           '<circle cx="-120" cy="-820" r="140" fill="#eeb45a"/><circle cx="160" cy="-830" r="130" fill="#eeb45a"/></g>')
    mid = ('<path d="M-500 800 C200 760 700 780 1200 770 S2000 760 2420 790 L2420 910 L-500 910Z" fill="#a8c878"/>' + oak
           + _leaves(91, 800, 900, 40) + _dry_grass(220, 900, .9) + _dry_grass(1060, 895, .8))
    near = ('<rect x="-500" y="870" width="2920" height="1200" fill="#b89a5c"/>'
            '<path d="M-500 900 C200 880 900 890 1500 876 S2200 850 2420 860 L2420 990 C1900 1010 900 1020 -500 1030Z" fill="#c9a86a"/>'
            + _leaves(93, 880, 1120, 130) + _dry_grass(-30, 1050, 1.0) + _dry_grass(1900, 1060, 1.1))
    return far, mid, near


def bg_bramble(p):
    far = _dawn_sky(p, "#ffd0b0", "#fff4d0", (1700, 360, 70)) + '<path d="M-500 720 C0 660 600 700 1000 680 S1800 660 2420 710 L2420 840 L-500 840Z" fill="#a8d48e"/>'
    big = ('<g transform="translate(760 900)">'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
               (-560, -260, 230, "#3f8a5a"), (560, -260, 230, "#3f8a5a"), (-330, -470, 260, "#4c9a66"), (330, -470, 260, "#4c9a66"), (0, -560, 300, "#57a872"),
               (-200, -700, 160, "#63b67c"), (220, -690, 150, "#63b67c"), (-640, -120, 160, "#3a7f52"), (640, -120, 160, "#3a7f52")))
           + '<path d="M-700 -40 C-500 -330 500 -330 700 -40 L700 0 L-700 0Z" fill="#2f5f44" opacity=".55"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="#ff8fa8"/>' for x, y in ((-420, -520), (-120, -760), (260, -600), (480, -380), (-560, -300), (120, -420)))
           + '</g>')
    mid = '<path d="M-500 800 C200 770 700 790 1200 775 S2000 770 2420 800 L2420 910 L-500 910Z" fill="#8fce74"/>' + big
    near = ('<rect x="-500" y="870" width="2920" height="1200" fill="#86c66a"/>'
            '<ellipse cx="760" cy="930" rx="760" ry="70" fill="#b89a5c" opacity=".55"/>' + _leaves(97, 890, 980, 30) + _grassblades(99, 960, 1110, 40)
            + _fern(1800, 1010, .9, "#3f9f5a"))
    return far, mid, near


art.BG.update({"dawnfield": bg_dawnfield, "windyhill": bg_windyhill, "brookside": bg_brookside, "sunnymeadow": bg_sunnymeadow, "oakpatch": bg_oakpatch, "bramble": bg_bramble})
art.PLACE.update({"dawnfield": "the far side of the wood at dawn", "windyhill": "the windy hill", "brookside": "by the little brook", "sunnymeadow": "the sunny meadow",
                  "oakpatch": "under the big oak", "bramble": "under the big bush"})


# ------------------------------------------------------------------ props
def gust(p):
    line = lambda y, w: (f'<path d="M{-w} {y} q{w * .5} -50 {w} 0 t{w} 0 q40 0 40 -40 q0 -30 -30 -30" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".35"/>'
                         f'<path d="M{-w} {y} q{w * .5} -50 {w} 0 t{w} 0 q40 0 40 -40 q0 -30 -30 -30" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}"><g id="{p}-g">{line(-90, 150)}{line(0, 190)}{line(90, 130)}</g></g>'


def flyleaf(p):
    return (f'<g id="{p}"><g id="{p}-l"><ellipse rx="44" ry="20" fill="#e08b3c" stroke="{INK}" stroke-width="6"/><path d="M-38 0 H38" stroke="#a8642f" stroke-width="5"/></g></g>')


def drops(p):
    d = lambda x, y, s: (f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C20 -10 30 10 30 22 A30 30 0 0 1 -30 22 C-30 10 -20 -10 0 -40Z" '
                         f'fill="#8fd8ff" stroke="{INK}" stroke-width="6"/>')
    return f'<g id="{p}">{d(0, 0, 1)}{d(70, 90, .8)}{d(-60, 150, .9)}</g>'


def splash(p):
    return (f'<g id="{p}"><ellipse rx="110" ry="26" fill="none" stroke="#ffffff" stroke-width="9"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#bfe8ff" stroke="{INK}" stroke-width="4"/>' for x, y in ((-70, -60), (0, -90), (70, -60)))
            + '</g>')


def glare(p):
    rays = "".join(f'<path d="M0 0 L{math.cos(math.radians(a - 6)) * 360:.0f} {math.sin(math.radians(a - 6)) * 360:.0f} '
                   f'L{math.cos(math.radians(a + 6)) * 360:.0f} {math.sin(math.radians(a + 6)) * 360:.0f}Z" fill="#fff2a8" opacity=".55"/>' for a in range(0, 360, 30))
    return f'<g id="{p}"><g id="{p}-r">{rays}</g><circle r="120" fill="#fff6c9" opacity=".7"/></g>'


def bundle(p):
    lv = "".join(f'<g transform="rotate({a})"><ellipse cx="30" cy="0" rx="34" ry="15" fill="{c}" stroke="{INK}" stroke-width="5"/></g>'
                 for a, c in ((-40, "#e08b3c"), (10, "#c9703a"), (60, "#d9a043"), (160, "#e6b04a"), (210, "#b85a2e")))
    gr = "".join(f'<path d="M0 0 q{dx} -40 {dx * 2} -70" stroke="#e6c46a" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx in (-14, 0, 14))
    return f'<g id="{p}">{gr}{lv}</g>'


def grass(p):
    return f'<g id="{p}">{_dry_grass(0, 0, 1.0)}</g>'


def nestbig(p):
    r = random.Random(19); cols = ("#c9703a", "#e08b3c", "#b85a2e", "#d9a043", "#e6b04a")
    lv, gr = [], []
    for k in range(80):
        t = k / 80; yy = -10 - t * 200 + r.uniform(-8, 8); half = 250 * (1 - t ** 1.8) + 24; xx = r.uniform(-half, half)
        if abs(xx) < 80 and yy > -90: continue                            # the doorway
        a = r.uniform(-70, 70); c = r.choice(cols)
        lv.append(f'<g transform="translate({xx:.0f} {yy:.0f}) rotate({a:.0f})"><ellipse rx="44" ry="18" fill="{c}" stroke="#5a3418" stroke-width="5"/>'
                  f'<path d="M-36 0 H36" stroke="#7a4a22" stroke-width="4"/></g>')
    for k in range(14):
        xx = r.uniform(-220, 220); yy = -20 - r.uniform(0, 150)
        gr.append(f'<path d="M{xx:.0f} {yy:.0f} q{r.uniform(-30, 30):.0f} -30 {r.uniform(-50, 50):.0f} -54" stroke="#e6c46a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    door = '<path d="M-78 0 C-78 -110 78 -110 78 0Z" fill="#3a2418" stroke="#5a3418" stroke-width="6"/>'
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="270" ry="20" fill="#000" opacity=".15"/>{"".join(lv[:45])}{door}{"".join(gr)}{"".join(lv[45:])}</g>'


def hogball(p, c=art2.HOG):
    """Hazel curled up: a round ball of spines (art2.hedgehog's colours), her little ear, a shut eye and her snout tip tucked in at the front."""
    ln = c["line"]; pts = []
    for k in range(30):
        a = 2 * math.pi * k / 30; R = 150 if k % 2 == 0 else 186
        pts.append((R * math.cos(a), -165 + R * .92 * math.sin(a)))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z"
    marks = "".join(f'<path d="M{100 * math.cos(a):.0f} {-165 + 92 * math.sin(a):.0f} l{-14 * math.sin(a):.0f} {14 * math.cos(a) - 30:.0f}" stroke="{c["dark"]}" stroke-width="9" stroke-linecap="round"/>'
                    for a in (0.4, 1.4, 2.4, 3.4, 4.4, 5.4))
    face = (f'<path d="M40 -60 C80 -110 150 -100 170 -60 C150 -30 80 -24 40 -60Z" fill="{c["face"]}" stroke="{ln}" stroke-width="7"/>'
            f'<circle cx="172" cy="-62" r="15" fill="#2a2320"/><path d="M78 -74 Q96 -60 114 -74" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<circle cx="60" cy="-104" r="22" fill="{c["face"]}" stroke="{ln}" stroke-width="7"/><circle cx="61" cy="-102" r="11" fill="#f6b8c6"/>'
            f'<ellipse cx="120" cy="-48" rx="12" ry="7" fill="#ff8fb1" opacity=".6"/>')
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="170" ry="14" fill="#000" opacity=".14"/>'
            f'<path d="{d}" fill="{c["spine"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>{marks}{face}</g>')


def nestcard(p):
    inner = ('<rect x="-200" y="-150" width="400" height="300" rx="40" fill="#bfe6a8"/>'
             f'<g transform="translate(0 30) scale(.55)">{_bush(0, 120, .9, ("#3f8a5a", "#4c9a66", "#57a872"))}</g>'
             f'<g transform="translate(0 120) scale(.42)">{nestbig(p + "n")}</g>')
    return f'<g id="{p}">{inner}<rect x="-200" y="-150" width="400" height="300" rx="40" fill="none" stroke="{INK}" stroke-width="12"/></g>'
