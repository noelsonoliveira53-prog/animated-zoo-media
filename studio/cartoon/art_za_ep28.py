"""Pictures for za_ep28 "Can Tumble Play Hide-and-Seek?" (Dec 3 2026). New places and props only: no character, place or older prop is
drawn differently (Tumble is art2's calf as it is; the water hole is art_za_ep21's place).

Places (actors stand at y 920-940 like every place; every sky runs to y 1100):
  "bushland"   the savanna with low round bushes far back (the hide-and-seek field).
Props (all drawn IN FRONT of the actors, so a hider stands behind them):
  bush(p)        one low round bush, about 340 wide and 230 tall. Anchored at its foot middle.
  bigrock(p)     one big grey rock, about 400 wide and 330 tall. Anchored at its foot middle.
  littletree(p)  a thin little tree, about 300 tall, crown 200 wide. Anchored at its foot.
  pool(p)        the deep middle of the water hole, a blue sheet with a wavy top (1500 wide, top at y 0, runs 700 down). Anchored at the top middle.
  tip(p)         only the tip of a trunk sticking out of the water, two nostrils on top, with ripple rings. Anchored at the water line.
  fountain(p)    a tall fountain of water going up from (0, 0) and falling in drops on both sides, about 360 tall. Anchored at its foot.
  bigboard(p)    the fact board "biggest on land": a big elephant shape beside a small giraffe-less row (a rhino, a hippo, a zebra) shapes, all grey-blue. Anchored at the ground line middle.
  snorkelboard(p) the fact board "trunk like a snorkel": water line, an elephant head under the water with its trunk up out of it, air dots. Anchored at the water line middle.
"""
import art, art2
from art import INK

WATER, WATER_L, WATER_D = "#58b9e8", "#bfe6fb", "#3f9fd0"
GREY, GREY_D, GREY_L, ELINE = "#a9bdd0", "#8aa1b8", "#cfdcea", "#3d5068"     # Tumble's colours (art2.ELE)


def _bush_shape(x, y, s=1.0, col="#6fa84a", dark="#57883a", light="#86c25a"):
    """A lumpy round bush: seven leafy puffs with a dark base, leaf flecks on top."""
    puffs = ((-120, -70, 70), (-60, -130, 78), (20, -160, 82), (100, -120, 76), (150, -60, 62), (0, -80, 100), (-150, -30, 46), (160, -24, 44))
    out = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r + 7}" fill="{INK}"/>' for cx, cy, r in puffs)
    out += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dark if k % 3 == 0 else col}"/>' for k, (cx, cy, r) in enumerate(puffs))
    out += "".join(f'<circle cx="{cx - r * .25:.0f}" cy="{cy - r * .3:.0f}" r="{r * .45:.0f}" fill="{light}" opacity=".8"/>' for cx, cy, r in puffs[1:5])
    out += "".join(f'<path d="M{fx} {fy} q8 -10 16 0" stroke="#3f7a2c" stroke-width="5" fill="none" stroke-linecap="round"/>' for fx, fy in ((-90, -90), (-20, -120), (60, -100), (110, -60), (-40, -40), (30, -50)))
    out += f'<rect x="-190" y="-6" width="380" height="14" rx="7" fill="#57883a"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{out}</g>'


def bg_bushland(p):
    far, mid, near = art2.bg_savanna(p)
    small = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="110" ry="50" fill="#7da755"/>'
                             f'<ellipse cx="-40" cy="-62" rx="60" ry="40" fill="#8cb862"/><ellipse cx="46" cy="-66" rx="64" ry="44" fill="#86b25a"/></g>')
    return far, mid + small(560, 760, .8) + small(1380, 750, .7) + small(1880, 770, .9), near


art.BG.update({"bushland": bg_bushland})
art.PLACE.update({"bushland": "the bushy savanna"})


# ------------------------------------------------------------------ props
def bush(p):
    return f'<g id="{p}">' + _bush_shape(0, 0, 1.0) + '</g>'


def bigrock(p):
    return (f'<g id="{p}"><path d="M-200 0 C-214 -120 -170 -250 -60 -310 C20 -350 130 -320 180 -230 C226 -150 214 -60 200 0Z" fill="#a8937a" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-120 -230 C-90 -280 -30 -300 20 -298" stroke="#cbb89e" stroke-width="22" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M60 -120 l40 30 l30 -10" stroke="#7e6c56" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="220" ry="18" fill="#7e6c56" opacity=".5"/></g>')


def littletree(p):
    return (f'<g id="{p}"><path d="M-10 0 Q-14 -110 -6 -190 L8 -190 Q14 -110 12 0Z" fill="#8a6238" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0 -150 L-46 -190 M2 -170 L40 -206" stroke="#8a6238" stroke-width="10" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-232" rx="104" ry="40" fill="#6f9a4a" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-30" cy="-246" rx="56" ry="20" fill="#86b25a"/><ellipse cx="44" cy="-244" rx="40" ry="16" fill="#86b25a"/></g>')


def _wave_top(w, amp=14, n=12):
    seg = w / n
    d = f"M{-w / 2:.0f} 0"
    for k in range(n):
        d += f" q{seg / 4:.1f} {-amp if k % 2 == 0 else amp} {seg / 2:.1f} 0 t{seg / 2:.1f} 0"
    return d


def pool(p):
    """The deep middle of the water hole: a blue sheet with a wavy top whose ends slope down into the place's own water (no hard side edges)."""
    w = 1500
    edge = f"M{-w / 2 - 110:.0f} 74 C{-w / 2 - 50:.0f} 40 {-w / 2 - 20:.0f} 4 {-w / 2:.0f} 0" + _wave_top(w)[len(f"M{-w / 2:.0f} 0"):] + f" C{w / 2 + 20:.0f} 4 {w / 2 + 50:.0f} 40 {w / 2 + 110:.0f} 74"
    body = edge + f" L{w / 2 + 110:.0f} 700 L{-w / 2 - 110:.0f} 700Z"
    return (f'<g id="{p}"><path d="{body}" fill="{WATER}"/>'
            f'<path d="{edge}" stroke="{WATER_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M{-w / 2:.0f} 34 L{w / 2:.0f} 34 L{w / 2 + 60:.0f} 90 L{w / 2 + 60:.0f} 700 L{-w / 2 - 60:.0f} 700 L{-w / 2 - 60:.0f} 90Z" fill="{WATER_D}" opacity=".18"/>'
            + "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
                      for x, y in ((-560, 60), (-200, 110), (220, 70), (520, 130), (-420, 170), (60, 190))) + '</g>')


def tip(p):
    """The trunk's tip out of the water: a curved grey trunk end (wrinkle rings, the open end up), two ripple rings round it, three air bubbles."""
    trunk = "M-30 10 C-34 -40 -30 -80 -10 -110 C6 -132 30 -136 46 -122 L50 -118 C58 -110 54 -94 40 -92 C26 -92 18 -100 10 -92 C0 -76 -2 -40 22 10Z"
    return (f'<g id="{p}"><ellipse cx="-4" cy="8" rx="130" ry="24" fill="none" stroke="{WATER_L}" stroke-width="7" class="{p}-r2"/>'
            f'<ellipse cx="-4" cy="6" rx="76" ry="14" fill="none" stroke="#fff" stroke-width="7" opacity=".9" class="{p}-r1"/>'
            f'<path d="{trunk}" fill="{GREY}" stroke="{ELINE}" stroke-width="7" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{a} {b} q{c} 4 {2 * c} -2" stroke="{GREY_D}" stroke-width="5" fill="none" stroke-linecap="round"/>' for a, b, c in ((-26, -20, 22), (-26, -46, 20), (-20, -72, 18), (-8, -96, 14)))
            + f'<ellipse cx="46" cy="-112" rx="9" ry="14" fill="{ELINE}" transform="rotate(30 46 -112)"/>'
            + f'<g class="{p}-air">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{WATER_D}" stroke-width="4"/>' for x, y, r in ((70, -150, 10), (92, -184, 8), (74, -212, 6))) + '</g></g>')


def fountain(p):
    drop = lambda x, y, s: (f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C20 -10 30 10 30 22 A30 30 0 0 1 -30 22 C-30 10 -20 -10 0 -40Z" '
                            f'fill="{WATER}" stroke="{WATER_D}" stroke-width="6"/>')
    jet = "M-14 0 C-18 -120 -10 -240 -4 -330 L8 -330 C14 -240 20 -120 16 0Z"
    arcs = ('M0 -330 C-60 -380 -150 -330 -190 -200 M0 -330 C60 -380 150 -330 190 -200')
    return (f'<g id="{p}"><path d="{jet}" fill="{WATER}" stroke="{WATER_D}" stroke-width="6"/>'
            f'<path d="{arcs}" stroke="{WATER_D}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="{arcs}" stroke="{WATER}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="{arcs}" stroke="{WATER_L}" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="26 22"/>'
            + "".join(drop(x, y, s) for x, y, s in ((-210, -150, .6), (-180, -90, .5), (-230, -60, .45), (210, -150, .6), (190, -90, .5), (236, -60, .45), (0, -370, .55)))
            + '</g>')


def _shape_elephant(x, y, s, col="#8aa0bd"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 L-200 -60 C-230 -140 -200 -260 -60 -290 C60 -310 150 -280 190 -220 '
            f'C240 -230 270 -180 260 -120 C255 -60 260 -20 280 10 L250 14 C230 -20 225 -60 215 -100 L200 -100 L200 0 L140 0 L140 -80 L-130 -80 L-130 0Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M110 -250 C70 -210 70 -150 120 -120 C150 -150 160 -210 140 -250Z" fill="#a3b6cf" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="200" cy="-200" r="9" fill="{INK}"/></g>')


def _shape_zebra(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-110" width="120" height="50" rx="24" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M{a} -108 v46" stroke="{INK}" stroke-width="9"/>' for a in (-34, -12, 10, 32))
            + f'<path d="M50 -100 L84 -150 L104 -140 L76 -90Z" fill="#fff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{a} -62 v62" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for a in (-44, -24, 26, 46)) + '</g>')


def _shape_hippo(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 L-110 -40 C-130 -110 -60 -140 20 -136 C80 -134 110 -120 130 -90 C170 -96 190 -70 186 -40 '
            f'C184 -20 160 -10 130 -14 L120 0 L80 0 L80 -30 L-60 -30 L-60 0Z" fill="#b39ab8" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="130" cy="-104" r="7" fill="{INK}"/></g>')


def bigboard(p):
    """Biggest on land: a big elephant shape beside a zebra and a hippo shape, on one ground line."""
    return (f'<g id="{p}"><path d="M-620 0 L620 0" stroke="#c9a84a" stroke-width="14" stroke-linecap="round"/>'
            + _shape_hippo(-470, 0, .9) + _shape_zebra(-180, 0, 1.15) + f'<g id="{p}-big">' + _shape_elephant(260, 0, 1.25) + '</g></g>')


def snorkelboard(p):
    """Trunk like a snorkel: the water line; an elephant head under the water (paler), the trunk going up out of the water; air dots near the tip."""
    return (f'<g id="{p}"><rect x="-520" y="0" width="1040" height="330" rx="30" fill="{WATER}" opacity=".85"/>'
            f'<path d="{_wave_top(1040, 12, 10)}" stroke="{WATER_D}" stroke-width="10" fill="none"/>'
            f'<g opacity=".75"><path d="M-260 260 C-300 140 -220 40 -90 40 C10 40 70 90 80 150 C90 210 50 260 -20 270Z" fill="{GREY_L}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-200 100 C-260 140 -260 220 -190 250 C-160 220 -150 150 -170 100Z" fill="{GREY}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="10" cy="120" r="10" fill="{INK}"/></g>'
            f'<path d="M50 140 C110 130 140 90 140 40 L140 -110 C140 -144 200 -144 200 -110 L200 40 C200 130 150 190 60 200Z" fill="{GREY}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<ellipse cx="160" cy="-122" rx="8" ry="5" fill="{INK}"/><ellipse cx="182" cy="-120" rx="7" ry="5" fill="{INK}"/>'
            f'<g id="{p}-air">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{WATER_D}" stroke-width="4"/>' for x, y, r in ((190, -180, 12), (220, -220, 9), (186, -250, 7))) + '</g></g>')
