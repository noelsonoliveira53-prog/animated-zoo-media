"""Pictures for za_ep29 "Who Makes the Little Lights at Night?" (theme title "Hazel and the Little Glowing Lights", Dec 3 2026). New places and props
only: no character, place or older prop is drawn differently (Hazel is art2.hedgehog as it is; the night-wood places of art_za_ep17 are used as they are).

Places (actors stand at y 930-950 like every place; every night place is bright enough to read faces; every sky runs to y 1100):
  "starhill"   the top of a little grassy hill in the open: a big starry sky, a small moon far up (the stars are far, far away).
  "moonpond"   a calm pond at the edge of the wood: the moon up in the sky and its round reflection on the water (the pond is at the right, x 760-2000).
Props (drawn IN FRONT of the actors):
  firefly(p)      one friendly firefly, side view, facing right: dark wing covers with yellow edges, a pink-orange head shield with a dark spot, little
                  wings, and a glowing tail end. About 160 wide at scale 1. Anchored at its middle. #<p>-glow pulses, #<p>-wing flutters.
  swarm(p, pts, s) little fireflies at the points pts (offsets from the anchor), each #<p>-f<k> (a translate only, so it can drift); their lights
                  are in two classes, .<p>-gA and .<p>-gB, so they can blink in turn.
  tallgrass(p)    a band of tall green grass blades, about 560 wide and 200 tall, for Hazel to wait in. Anchored at its foot middle.
  shine(p)        three little white-and-yellow sparkles (Milo's feathers shining in the moonlight). Anchored at the middle.
  bigstar(p)      a far star seen close up on a board: a soft yellow star with a halo. Anchored at its middle.
  lightboard(p)   the fact board "their own light": a big firefly with its glowing tail end and a round arrow pointing at it. Anchored at the middle.
  talkboard(p)    the fact board "blink to talk": two fireflies facing each other, each with blink rays (.<p>-gA left, .<p>-gB right). Anchored at the ground middle.
"""
import random
import art, art2
import art_za_ep17 as A17
from art import INK

_moon, _stars, _pine, _bush, _fern, _leaves = A17._moon, A17._stars, A17._pine, A17._bush, A17._fern, A17._leaves_ground
GLOW, GLOW_L, HALO = "#f3ff7a", "#fdffd0", "#fff3a0"


def _glow(cx, cy, rx, ry, cls_id):
    return (f'<g {cls_id}><circle cx="{cx}" cy="{cy}" r="{rx * 2.4:.0f}" fill="{HALO}" opacity=".28"/><circle cx="{cx}" cy="{cy}" r="{rx * 1.5:.0f}" fill="{HALO}" opacity=".4"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{GLOW}" stroke="#c9b84a" stroke-width="5"/><ellipse cx="{cx - rx * .2:.0f}" cy="{cy - ry * .3:.0f}" rx="{rx * .45:.0f}" ry="{ry * .35:.0f}" fill="{GLOW_L}"/></g>')


def _fly(p, glow_attr):
    """The firefly drawing in its own units (facing right, middle at 0 0)."""
    legs = "".join(f'<path d="M{x} 14 l{d} 30" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for x, d in ((-10, -12), (16, -6), (40, 8)))
    wing = (f'<g id="{p}-wing"><ellipse cx="-14" cy="-40" rx="62" ry="26" fill="#e8f4ff" opacity=".75" stroke="#9fb8d8" stroke-width="4" transform="rotate(-18 -14 -40)"/>'
            f'<ellipse cx="6" cy="-46" rx="50" ry="22" fill="#ffffff" opacity=".6" stroke="#9fb8d8" stroke-width="4" transform="rotate(-30 6 -46)"/></g>')
    tail = _glow(-62, 6, 30, 24, glow_attr)
    body = (f'<path d="M-60 -18 C-40 -34 30 -34 50 -14 L52 14 C30 26 -40 26 -60 14Z" fill="#3a2a2a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-56 -14 C-36 -28 28 -28 46 -12" stroke="#f2c94a" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-4 -26 V20" stroke="#5a4646" stroke-width="5"/>')
    head = (f'<path d="M44 -26 C70 -34 92 -20 92 0 C92 16 74 24 50 20Z" fill="#ff9c7a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<ellipse cx="62" cy="-10" rx="10" ry="8" fill="#3a2a2a"/>'
            f'<circle cx="82" cy="6" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="85" cy="6" r="6" fill="{INK}"/><circle cx="87" cy="3" r="2" fill="#fff"/>'
            f'<path d="M88 -18 q16 -26 30 -30 M80 -22 q8 -26 20 -34" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return legs + tail + body + head + wing


def firefly(p):
    return f'<g id="{p}">' + _fly(p, f'id="{p}-glow"') + '</g>'


def swarm(p, pts, s=.42, bodies=False):
    """bodies=False: only the lights (far away, before anyone knows what they are); bodies=True: little fireflies with their lights."""
    out = []
    for k, (x, y) in enumerate(pts):
        flip = -1 if k % 3 == 1 else 1; cls = f'class="{p}-g{"A" if k % 2 == 0 else "B"}"'
        inner = (f'<g transform="translate({x} {y}) scale({s * flip} {s})">' + _fly(f"{p}-x{k}", cls) + '</g>') if bodies else \
            (f'<g transform="translate({x} {y})">' + _glow(0, 0, round(30 * s * 1.6), round(24 * s * 1.6), cls) + '</g>')
        out.append(f'<g id="{p}-f{k}">{inner}</g>')
    return f'<g id="{p}">' + "".join(out) + '</g>'


def tallgrass(p, w=620, n=50, seed=29):
    r = random.Random(seed); cols = ("#3f8f6a", "#4c9f78", "#58b085", "#367f5e")
    blades = []
    for k in range(n):
        x = -w / 2 + w * k / (n - 1) + r.uniform(-8, 8); h = r.uniform(70, 118); lean = r.uniform(-40, 40); c = r.choice(cols)
        blades.append(f'<path d="M{x - 9:.0f} 6 Q{x + lean * .4:.0f} {-h * .55:.0f} {x + lean:.0f} {-h:.0f} Q{x + lean * .3 + 4:.0f} {-h * .5:.0f} {x + 9:.0f} 6Z" fill="{c}" stroke="#1f4a3a" stroke-width="3"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="{w / 2 + 20:.0f}" ry="16" fill="#000" opacity=".14"/>' + "".join(blades) + '</g>'


def _sp(x, y, r):
    return (f'<path d="M{x} {y - r} L{x + r * .25:.0f} {y - r * .25:.0f} L{x + r} {y} L{x + r * .25:.0f} {y + r * .25:.0f} L{x} {y + r} L{x - r * .25:.0f} {y + r * .25:.0f} '
            f'L{x - r} {y} L{x - r * .25:.0f} {y - r * .25:.0f}Z" fill="#ffffff" stroke="#ffe066" stroke-width="5" stroke-linejoin="round"/>')


def shine(p):
    return f'<g id="{p}">{_sp(0, 0, 40)}{_sp(80, -60, 24)}{_sp(-70, 50, 20)}</g>'


def bigstar(p):
    return (f'<g id="{p}"><circle r="190" fill="#fff6c9" opacity=".18"/><circle r="120" fill="#fff6c9" opacity=".25"/>'
            f'<path d="M0 -110 L30 -36 L108 -34 L46 14 L68 92 L0 46 L-68 92 L-46 14 L-108 -34 L-30 -36Z" fill="#ffe066" stroke="#d9a520" stroke-width="10" stroke-linejoin="round"/></g>')


def lightboard(p):
    arrow = (f'<path d="M-420 -250 C-560 -200 -560 -60 -470 -10" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round"/>'
             f'<path d="M-420 -250 C-560 -200 -560 -60 -470 -10" stroke="#ff8a3d" stroke-width="14" fill="none" stroke-linecap="round"/>'
             f'<path d="M-500 -40 L-452 4 L-430 -58" stroke="{INK}" stroke-width="12" fill="#ff8a3d" stroke-linejoin="round"/>')
    return f'<g id="{p}"><g transform="translate(150 0)"><g id="{p}-ar">{arrow}</g></g><g transform="scale(4)">' + _fly(p, f'id="{p}-glow"') + '</g></g>'


def talkboard(p):
    rays = lambda cx, cls: f'<g class="{cls}">' + "".join(f'<path d="M{cx} -150 l{dx} {dy}" stroke="#ffd23f" stroke-width="14" stroke-linecap="round" transform="translate({tx} {ty})"/>'
                                                        for dx, dy, tx, ty in ((0, -50, 0, -70), (40, -36, 60, -40), (-40, -36, -60, -40))) + '</g>'
    left = f'<g transform="translate(-330 -120) scale(2.4)">' + _fly(p + "L", f'class="{p}-gA"') + '</g>'
    right = f'<g transform="translate(330 -120) scale(-2.4 2.4)">' + _fly(p + "R", f'class="{p}-gB"') + '</g>'
    return (f'<g id="{p}"><path d="M-620 0 L620 0" stroke="#7fa6c9" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-140 -260 q40 -26 80 0 M-20 -260 q40 -26 80 0 M100 -260 q40 -26 80 0" stroke="#9fb8d8" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="4 26"/>'
            + rays(-480, f"{p}-gA") + rays(480, f"{p}-gB") + left + right + '</g>')


# ------------------------------------------------------------------ places
def bg_starhill(p):
    far = (art._sky(p, "#16246a", "#3a4f9f", y1=1100) + _stars(29, 120, 600) + _moon(1720, 150, 54)
           + "".join(f'<circle class="{p}star" cx="{x}" cy="{y}" r="9" fill="#fff8d6"/><circle cx="{x}" cy="{y}" r="22" fill="#fff8d6" opacity=".2"/>'
                     for x, y in ((300, 140), (760, 80), (1180, 200), (1480, 60), (560, 320), (1980, 280)))
           + '<path d="M-500 760 C100 700 600 740 1000 720 S1900 700 2420 750 L2420 900 L-500 900Z" fill="#2c4a7a"/>')
    mid = ('<path d="M-500 900 C0 820 500 790 960 790 S1900 820 2420 900 L2420 1000 L-500 1000Z" fill="#3f7a6a"/>'
           + _pine(-60, 830, .7, "#2f5a6a", "#386a7a", "#3a3050") + _pine(2020, 840, .75, "#2f5a6a", "#386a7a", "#3a3050"))
    near = ('<rect x="-500" y="900" width="2920" height="1200" fill="#4a8a74"/>'
            + "".join(f'<path d="M{x} 1000 q6 -40 2 -70 M{x + 14} 1000 q-4 -36 6 -60" stroke="#5aa486" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in range(-300, 2300, 170)))
    return far, mid, near


def bg_moonpond(p):
    far = (art._sky(p, "#24357f", "#5a6fc0", y1=1100) + _stars(57, 50, 420) + _moon(1440, 220, 100)
           + "".join(_pine(x, 790, s, "#2f5a7a", "#386a8a", "#3a3050") for x, s in ((-60, .85), (240, .7), (2060, .9))))
    mid = ('<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#457a8a"/>'
           + _bush(2000, 870, .55, ("#2f6a5a", "#3a7f6a", "#479277")) + _fern(140, 870, 1.0, "#3f8f7a"))
    pond = ('<path d="M760 930 C820 880 1200 870 1500 874 C1800 878 2040 900 2060 940 C2080 1010 1800 1060 1400 1062 C1000 1064 760 1020 760 930Z" fill="#2f5f9a" stroke="#244a7a" stroke-width="10"/>'
            '<path d="M820 940 C900 900 1200 896 1500 898 C1760 900 1960 920 1990 950" stroke="#5f8fd0" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<g id="{p}moonr"><ellipse cx="1440" cy="966" rx="92" ry="34" fill="#fff6c9" opacity=".9"/><ellipse cx="1440" cy="966" rx="150" ry="52" fill="#fff6c9" opacity=".15"/>'
            '<path d="M1360 1004 q40 -10 80 0 q40 10 80 0 M1380 930 q30 -8 60 0 q30 8 60 0" stroke="#fff6c9" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/></g>'
            + "".join(f'<path d="M{x} {y} q30 -10 60 0" stroke="#7fa6e0" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/>' for x, y in ((1000, 960), (1700, 1000), (1150, 1030), (1800, 940))))
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#548a8a"/><path d="M-500 862 C300 846 900 872 1500 852 S2200 866 2420 856 L2420 900 L-500 900Z" fill="#5c9590"/>'
            + pond + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="16" fill="#8a8fa8" stroke="#3a3f5a" stroke-width="5"/>' for x, y in ((770, 990), (2060, 990), (980, 1060))))
    return far, mid, near


art.BG.update({"starhill": bg_starhill, "moonpond": bg_moonpond})
art.PLACE.update({"starhill": "the starry hill", "moonpond": "the moonlit pond"})
