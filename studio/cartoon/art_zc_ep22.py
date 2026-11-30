"""Pictures for zc_ep22 "Why Do Hedgehogs Sleep All Winter?" (Night forest week, Nov 30 2026). New places and props only: no character, place or
older prop is drawn differently (Hazel is art2.hedgehog as it is; her curled-up ball is art_za_ep19.hogball and the leaf nest art_za_ep19.nestbig, as
they are; the night places are art_za_ep17's).

Places (actors stand at y 930-950 like every place; bright enough to read faces):
  "snowwood"   the edge of the wood on a winter night: the same bush and pines as "dusk_wood", snow on the ground, on the bush and on the pines, still
               snowflakes in the sky (drawn in the backdrop, behind everything). No nest in the ground: the sleeping nest is a PROP (hibnest).
Props:
  hibnest(p, snow)  Hazel asleep in her winter nest: art_za_ep19.nestbig with her curled-up ball (art_za_ep19.hogball, eye shut) in the doorway and a
               few leaves in front of it; snow=True puts a cap of snow on top. Anchored at its foot; about 700 wide, 330 tall at scale 1.
  beetle(p)    a small friendly beetle (no scared face). Anchored at the middle of its foot.
  leaf1(p), leaf2(p), leaf3(p), twig(p)   one dry leaf (three colours) and one twig for the counting board. Anchored at their middle.
  thermo(p)    a thermometer card: a sun at the top, a snowflake at the bottom, the red level #<p>-lvl (scaleY from its foot: 1 = warm, .3 = cool).
               Anchored at its middle; about 360 wide, 700 tall.
  heartcard(p) a round card with a big heart #<p>-h (beats with scale tweens from its middle). Anchored at its middle; about 520 wide.
  seasons(p)   three round season cards in a row with arrows: autumn (a falling leaf, #<p>-a), winter (a snowflake and a sleeping ball, #<p>-w),
               spring (a flower, #<p>-s). Anchored at its middle; about 1300 wide, 420 tall.
  snowcap(p)   a soft cap of snow (put on top of a nest in the counting/recap boards). Anchored at its middle.
"""
import math, random
import art, art2, kit
from art import INK
import art_za_ep17 as A17
import art_za_ep19 as A19
import art_za_ep10 as A10

_pine, _bush, _stars, _moon = A17._pine, A17._bush, A17._stars, A17._moon
SNOW, SNOW_SH = "#f4f9ff", "#c9dcf0"


def _flakes(seed=5, n=46, y1=820):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(-400, 2300):.0f}" cy="{r.uniform(-700, y1):.0f}" r="{r.choice((5, 6, 8))}" fill="#ffffff" opacity="{r.uniform(.55, .95):.2f}"/>'
                   for _ in range(n))


def _snowpine(x, y, s=1.0):
    return (_pine(x, y, s, "#2f6a6a", "#3a7f7a") +
            f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -100 Q0 -150 130 -100 L90 -150 Q0 -190 -90 -150Z" fill="{SNOW}"/>'
            f'<path d="M-100 -240 Q0 -290 100 -240 L60 -300 Q0 -330 -60 -300Z" fill="{SNOW}"/><path d="M-30 -440 L0 -500 L30 -440 Q0 -455 -30 -440Z" fill="{SNOW}"/></g>')


def _snowbush(x, y, s=1.0):
    return (_bush(x, y, s, ("#2f6a5a", "#3a7f6a", "#479277")) +
            f'<g transform="translate({x} {y}) scale({s})"><path d="M-230 -170 Q-130 -250 -40 -200 Q0 -330 120 -290 Q200 -260 240 -170 Q120 -215 0 -230 Q-120 -215 -230 -170Z" fill="{SNOW}"/>'
            f'<ellipse cx="0" cy="-310" rx="90" ry="28" fill="{SNOW}"/></g>')


def bg_snowwood(p):
    sky = art._sky(p, "#2e3f8f", "#7c86c8", y1=1100) + _stars(29, 24, 380) + _moon(1560, 260, 92) + _flakes(5, 46, 760)
    hills = '<path d="M-500 700 C0 600 500 660 900 630 S1700 600 2420 690 L2420 820 L-500 820Z" fill="#b9c8e8"/>'
    far = sky + hills + "".join(_snowpine(x, 780, s) for x, s in ((960, .7), (1300, .85), (2000, .8)))
    mid = ('<path d="M-500 800 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#d6e2f4"/>'
           + _snowpine(120, 860, 1.0) + _snowbush(330, 860, 1.25))
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#e6effa"/>'
            '<path d="M-500 900 C200 880 900 895 1500 880 S2200 860 2420 850 L2420 1000 C1900 1020 900 1030 -500 1040Z" fill="#f4f9ff"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="{SNOW_SH}" opacity=".7"/>' for x, y, rx in ((200, 1000, 140), (1250, 1060, 180), (1800, 990, 120))))
    return far, mid, near


art.BG.update({"snowwood": bg_snowwood})
art.PLACE.update({"snowwood": "the edge of the wood on a snowy winter night"})


# ------------------------------------------------------------------ props
def hibnest(p, snow=False):
    ball = f'<g transform="translate(-40 6) scale(.6)">{A19.hogball(p + "b")}</g>'
    r = random.Random(23); cols = ("#c9703a", "#e08b3c", "#b85a2e", "#d9a043")
    front = "".join((lambda x, y, a, c: f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><ellipse rx="40" ry="16" fill="{c}" stroke="#5a3418" stroke-width="5"/></g>')(
        r.uniform(-260, -150) if k % 2 else r.uniform(110, 240), r.uniform(-24, -4), r.uniform(-50, 50), r.choice(cols)) for k in range(8))
    cap = ""
    if snow:
        cap = (f'<path d="M-300 -150 Q-200 -265 0 -290 Q200 -265 300 -150 Q220 -185 140 -170 Q60 -205 -20 -180 Q-120 -205 -190 -168 Q-250 -180 -300 -150Z" '
               f'fill="{SNOW}" stroke="{SNOW_SH}" stroke-width="7" stroke-linejoin="round"/><ellipse cx="-80" cy="-250" rx="60" ry="14" fill="#ffffff"/>')
    return f'<g id="{p}"><g transform="scale(1.3)">{A19.nestbig(p + "n")}{ball}{front}{cap}</g></g>'


def snowcap(p):
    return (f'<g id="{p}"><path d="M-300 30 Q-200 -85 0 -110 Q200 -85 300 30 Q220 -5 140 10 Q60 -25 -20 0 Q-120 -25 -190 12 Q-250 0 -300 30Z" '
            f'fill="{SNOW}" stroke="{SNOW_SH}" stroke-width="7" stroke-linejoin="round"/></g>')


def beetle(p):
    legs = "".join(f'<path d="M{x} -40 l{d * 26} 40" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' for x, d in ((-50, -1), (0, 0), (50, 1)))
    return (f'<g id="{p}">{legs}<ellipse cx="0" cy="-60" rx="95" ry="62" fill="#3f8f6a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M0 -120 V0" stroke="{INK}" stroke-width="6"/><circle cx="-40" cy="-70" r="12" fill="#2f6f52"/><circle cx="40" cy="-50" r="12" fill="#2f6f52"/>'
            f'<ellipse cx="-34" cy="-96" rx="20" ry="9" fill="#ffffff" opacity=".45"/>'
            f'<circle cx="112" cy="-62" r="36" fill="#2a3a3a" stroke="{INK}" stroke-width="7"/><circle cx="122" cy="-70" r="9" fill="#ffffff"/><circle cx="124" cy="-70" r="4" fill="{INK}"/>'
            f'<path d="M120 -48 q10 6 18 0" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M128 -94 q10 -30 34 -36 M108 -96 q0 -32 18 -46" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def _dryleaf(p, col):
    return (f'<g id="{p}"><g transform="rotate(-20)"><path d="M-150 0 C-90 -80 80 -90 150 0 C80 90 -90 80 -150 0Z" fill="{col}" stroke="#5a3418" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-170 0 H140" stroke="#7a4a22" stroke-width="7" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} 0 l40 {d * 40}" stroke="#7a4a22" stroke-width="5" stroke-linecap="round"/>' for x in (-80, -10, 60) for d in (-1, 1)) + '</g></g>')


def leaf1(p): return _dryleaf(p, "#e08b3c")
def leaf2(p): return _dryleaf(p, "#d9a043")
def leaf3(p): return _dryleaf(p, "#b85a2e")


def twig(p):
    return (f'<g id="{p}"><g transform="rotate(-10)"><path d="M-180 0 L180 0 M40 0 l60 -50 M-60 0 l-40 -46" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-180 0 L180 0 M40 0 l60 -50 M-60 0 l-40 -46" stroke="#9a6a3c" stroke-width="18" stroke-linecap="round"/></g></g>')


def thermo(p):
    card = f'<rect x="-180" y="-350" width="360" height="700" rx="50" fill="#fffaf0" stroke="{INK}" stroke-width="12"/>'
    tube = f'<rect x="-36" y="-250" width="72" height="420" rx="36" fill="#ffffff" stroke="{INK}" stroke-width="10"/>'
    bulb = f'<circle cx="0" cy="220" r="70" fill="#ff5a5a" stroke="{INK}" stroke-width="10"/>'
    lvl = f'<g id="{p}-lvl"><rect x="-22" y="-210" width="44" height="420" rx="22" fill="#ff5a5a"/></g>'
    ticks = "".join(f'<path d="M50 {y} h34" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for y in range(-200, 170, 60))
    sun = art._sun(p + "s", -110, -270, 34)
    flake = f'<g transform="translate(-112 120) scale(.9)">{A10.snowflake(p + "f", "#7fb6ff")}</g>'
    return f'<g id="{p}">{card}{sun}{flake}{tube}{lvl}{bulb}<circle cx="0" cy="220" r="44" fill="#ff5a5a"/>{ticks}</g>'


def heartcard(p):
    card = f'<circle r="260" fill="#fffaf0" stroke="{INK}" stroke-width="12"/>'
    h = f'<g id="{p}-h"><g transform="scale(3.2) translate(0 4)">{art2.heart(p + "hh")}</g></g>'
    return f'<g id="{p}">{card}{h}</g>'


def _card(x, bg, inner, pid):
    return (f'<g id="{pid}" transform="translate({x} 0)"><circle r="190" fill="{bg}" stroke="{INK}" stroke-width="12"/>{inner}</g>')


def seasons(p):
    autumn = _card(-450, "#ffd9a8", f'<g transform="scale(.75)">{_dryleaf(p + "l", "#e08b3c")}</g>', p + "-a")
    winter = _card(0, "#cfe3ff", f'<g transform="translate(-70 -70) scale(1.3)">{A10.snowflake(p + "f", "#ffffff")}</g>'
                   f'<g transform="translate(40 120) scale(.42)">{A19.hogball(p + "b")}</g>', p + "-w")
    spring = _card(450, "#c9f0b0", f'<g transform="translate(0 60) scale(4)">{_flower_raw()}</g>', p + "-s")
    arrow = lambda x: f'<path d="M{x - 40} -20 L{x + 10} -20 L{x + 10} -50 L{x + 60} 0 L{x + 10} 50 L{x + 10} 20 L{x - 40} 20Z" fill="#ffd34d" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    return f'<g id="{p}">{autumn}{winter}{spring}{arrow(-235)}{arrow(215)}</g>'


def _flower_raw(col="#ff8fb8"):
    return ('<path d="M0 0 V36" stroke="#3f7f32" stroke-width="5"/>'
            + "".join(f'<circle cx="{12 * math.cos(a):.1f}" cy="{-12 + 12 * math.sin(a):.1f}" r="9" fill="{col}" stroke="#d9668a" stroke-width="2.5"/>' for a in [k * math.pi / 3 for k in range(6)])
            + '<circle cx="0" cy="-12" r="8" fill="#ffd34d" stroke="#e8a000" stroke-width="2.5"/>')


def bigflower(p):
    return f'<g id="{p}"><g transform="scale(6)">{_flower_raw()}</g></g>'
