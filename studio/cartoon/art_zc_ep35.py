"""Pictures for zc_ep35 "Why Do Camels Have Big, Wide Feet?" (Desert week, Dec 8 2026). New props only: no character, rig or place is drawn
differently (Sandy is art's "calf", Mama art's "camel" (art_za_ep07), the desert places are art_za_ep23's sandflat / rocky and art_za_ep27's
hotdunes / cactusspot; the hot sun and heat lines are art3's, the knee pad art_za_ep09's, the banana art_za_ep05's).

Props (drawn IN FRONT of the actors; anchored at the bottom middle unless said):
  sandmound(p, w)  a low mound of soft sand seen from the front (w wide, about w/4 tall): hides the feet and legs of whoever stands or lies
                   behind it (Milo's sinking feet, Sandy lying down).
  cprints(p)       a line of six big round camel footprints in the sand (#<p>-f0 .. -f5, 170 apart, left to right), seen from the side.
  bprints(p)       a line of six little deep bird footprints (#<p>-f0 .. -f5, 70 apart): Milo's feet sink in.
  snowshoe(p)      a snowshoe: a round wooden frame with criss-cross laces (the picture for "like a snowshoe"). Anchored at its middle.
  bigprint(p)      the board picture: ONE big round camel footprint seen from above, two toes (#<p>-tl, #<p>-tr, each with its toenail) that
                   can spread apart; anchored at its middle.
  birdprint(p)     the board picture: ONE little bird footprint from above (three thin toes and a back toe). Anchored at its middle.
  sole(p)          the board picture: the bottom of a camel's foot on a round card: a big tough leathery pad (bumpy), two toes with toenails at
                   the front; #<p>-heat (wavy heat lines under it, hidden: opacity 0). Anchored at its middle, radius about 280.
  shoe(p)          a red shoe with white laces (the wrong-answer picture). Anchored at its middle.
  chestpad(p)      the tough chest pad of a grown camel, in CAMEL units at the feet point (as art_za_ep09.knee_pad): put it at Mama's feet point
                   with her scale.
  legbar(p, h)     a yellow up-and-down arrow h tall from the ground (0, 0) up to (0, -h): how high the body is above the hot sand.
"""
import random
import art
from art import INK

SAND = "#f0c878"; SAND_D = "#d9a854"; SAND_L = "#f8dc9c"; PRINT = "#c99a52"; PRINT_D = "#a8783a"
PAD = "#8a5a34"; PAD_D = "#5e3a1c"; PAD_L = "#a8744a"; NAIL = "#3d2a1c"


def sandmound(p, w=760):
    h = w / 4
    d = (f"M{-w / 2:.0f} 0 C{-w / 2:.0f} {-h * .62:.0f} {-w * .34:.0f} {-h:.0f} {-w * .16:.0f} {-h * .98:.0f} "
         f"C{-w * .05:.0f} {-h * 1.05:.0f} {w * .08:.0f} {-h * 1.07:.0f} {w * .18:.0f} {-h * .99:.0f} C{w * .37:.0f} {-h:.0f} {w / 2:.0f} {-h * .62:.0f} {w / 2:.0f} 0Z")
    r = random.Random(7)
    grains = "".join(f'<circle cx="{r.uniform(-w * .42, w * .42):.0f}" cy="{r.uniform(-h * .8, -h * .1):.0f}" r="{r.uniform(3, 6):.0f}" fill="{SAND_D}" opacity=".7"/>' for _ in range(int(w / 18)))
    return (f'<g id="{p}"><path d="{d}" fill="{SAND_D}" stroke="{SAND_D}" stroke-width="14" stroke-linejoin="round"/><path d="{d}" fill="{SAND}"/>'
            f'<path d="M{-w * .36:.0f} {-h * .7:.0f} C{-w * .2:.0f} {-h * .92:.0f} {w * .05:.0f} {-h * .96:.0f} {w * .26:.0f} {-h * .86:.0f}" stroke="{SAND_L}" stroke-width="{max(8, w / 50):.0f}" fill="none" stroke-linecap="round"/>{grains}</g>')


def _cp(x):
    return (f'<ellipse cx="{x}" cy="0" rx="62" ry="17" fill="{PRINT}"/><ellipse cx="{x - 14}" cy="-2" rx="24" ry="8" fill="{PRINT_D}"/>'
            f'<ellipse cx="{x + 18}" cy="-2" rx="24" ry="8" fill="{PRINT_D}"/><path d="M{x + 2} -14 V10" stroke="{SAND}" stroke-width="5"/>')


def cprints(p):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-f{k}">{_cp(k * 170)}</g>' for k in range(6)) + '</g>'


def _bp(x):
    return (f'<ellipse cx="{x}" cy="0" rx="20" ry="9" fill="{PRINT_D}"/><ellipse cx="{x}" cy="-2" rx="12" ry="5" fill="#7a5226"/>')


def bprints(p):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-f{k}">{_bp(k * 70)}</g>' for k in range(6)) + '</g>'


def snowshoe(p):
    wood = "#b8743a"; wood_d = "#7a4a22"
    laces = "".join(f'<path d="M{x} -170 L{x} 170" stroke="#f4ead2" stroke-width="8"/>' for x in (-60, -20, 20, 60)) + \
            "".join(f'<path d="M-110 {y} L110 {y}" stroke="#f4ead2" stroke-width="8"/>' for y in (-120, -70, -20, 30, 80, 130))
    return (f'<g id="{p}"><clipPath id="{p}-c"><ellipse cx="0" cy="0" rx="112" ry="196"/></clipPath>'
            f'<ellipse cx="0" cy="0" rx="130" ry="214" fill="none" stroke="{INK}" stroke-width="44"/>'
            f'<g clip-path="url(#{p}-c)">{laces}</g><ellipse cx="0" cy="0" rx="130" ry="214" fill="none" stroke="{wood}" stroke-width="28"/>'
            f'<ellipse cx="-30" cy="-150" rx="40" ry="14" fill="#e0a868" opacity=".8" transform="rotate(-30 -30 -150)"/>'
            f'<rect x="-50" y="-24" width="100" height="40" rx="14" fill="{wood_d}" stroke="{INK}" stroke-width="8"/></g>')


def _toe(cx, cy, flip, p, nail=True):
    s = -1 if flip else 1
    t = (f'<path d="M{cx} {cy + 120} C{cx - 70 * s} {cy + 110} {cx - 92 * s} {cy - 40} {cx - 60 * s} {cy - 120} C{cx - 30 * s} {cy - 170} {cx + 30 * s} {cy - 170} '
         f'{cx + 40 * s} {cy - 110} C{cx + 50 * s} {cy - 30} {cx + 30 * s} {cy + 80} {cx} {cy + 120}Z"')
    n = (f'<path d="M{cx - 44 * s} {cy - 128} C{cx - 30 * s} {cy - 186} {cx + 30 * s} {cy - 186} {cx + 34 * s} {cy - 124} C{cx + 10 * s} {cy - 138} {cx - 20 * s} {cy - 138} {cx - 44 * s} {cy - 128}Z" '
         f'fill="{NAIL}"/>') if nail else ""
    return t, n


def bigprint(p):
    """One big round camel footprint from above (the print in the sand), two toes that spread."""
    out = f'<g id="{p}"><ellipse cx="0" cy="40" rx="250" ry="70" fill="#000" opacity=".08"/>'
    for nm, cx, flip in (("tl", -70, True), ("tr", 70, False)):
        t, n = _toe(cx, 0, flip, p)
        out += (f'<g id="{p}-{nm}"><path {t} fill="{PRINT_D}" stroke="{PRINT_D}" stroke-width="18" stroke-linejoin="round"/><path {t} fill="{PRINT}"/>{n}'
                f'<ellipse cx="{cx + (-20 if flip else 20)}" cy="20" rx="30" ry="60" fill="{SAND_D}" opacity=".6"/></g>')
    return out + '</g>'


def birdprint(p):
    return (f'<g id="{p}" stroke="{PRINT_D}" stroke-width="18" stroke-linecap="round" fill="none">'
            f'<path d="M0 40 L0 -60 M0 40 L-48 -40 M0 40 L48 -40 M0 40 L0 80"/></g>')


def sole(p):
    r = 280; rr = random.Random(5)
    bumps = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr.uniform(6, 10):.0f}" fill="{PAD_D}" opacity=".55"/>'
                    for x, y in [(rr.uniform(-150, 150), rr.uniform(-60, 170)) for _ in range(70)] if (x / 170) ** 2 + ((y - 50) / 150) ** 2 < 1)
    toes = ""
    for cx, flip in ((-70, True), (70, False)):
        t, n = _toe(cx, -70, flip, p)
        toes += f'<g transform="translate(0 0) scale(.82)"><path {t} fill="{PAD_L}" stroke="{PAD_D}" stroke-width="10" stroke-linejoin="round"/>{n}</g>'
    heat = (f'<g id="{p}-heat" opacity="0">' + "".join(f'<path d="M{x} 250 q-18 -26 0 -52 q18 -26 0 -52" stroke="#ff7a2a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>' for x in (-150, -50, 50, 150)) + '</g>')
    return (f'<g id="{p}"><circle r="{r + 18}" fill="#fff" stroke="{INK}" stroke-width="12"/><circle r="{r}" fill="#fff4dc"/>'
            f'<clipPath id="{p}-sc"><circle r="{r}"/></clipPath><rect x="-{r}" y="190" width="{2 * r}" height="100" fill="{SAND}" clip-path="url(#{p}-sc)"/>'
            f'{toes}<ellipse cx="0" cy="60" rx="190" ry="160" fill="{PAD_D}"/><ellipse cx="0" cy="56" rx="180" ry="150" fill="{PAD}"/>'
            f'<ellipse cx="-50" cy="0" rx="80" ry="34" fill="{PAD_L}" opacity=".6"/>{bumps}{heat}<circle r="{r}" fill="none" stroke="{INK}" stroke-width="8"/></g>')


def shoe(p):
    d = "M-170 40 L-170 -40 C-170 -90 -120 -110 -80 -100 C-40 -60 20 -40 90 -30 C150 -20 190 10 190 40Z"
    return (f'<g id="{p}"><path d="{d}" fill="#e63946" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<rect x="-180" y="30" width="380" height="34" rx="16" fill="#fff" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<path d="M{x} -86 L{x + 40} -50" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' for x in (-110, -70, -30))
            + '<circle cx="-136" cy="-30" r="14" fill="#fff" opacity=".6"/></g>')


def chestpad(p):
    """Mama camel's chest pad (art.camel: the body's underside at the front, x about 120..190, y about -232)."""
    return (f'<g id="{p}"><ellipse cx="146" cy="-228" rx="46" ry="22" fill="#8f5a2b" stroke="#5e3a1c" stroke-width="6"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#6e4526"/>' for x, y in ((124, -232), (140, -222), (156, -236), (170, -226), (150, -214))) + '</g>')


def legbar(p, h=300):
    return (f'<g id="{p}">' + art.arrow(p + "-u", 0, -40, 0, -h) + art.arrow(p + "-d", 0, -h + 40, 0, 0) + '</g>')
