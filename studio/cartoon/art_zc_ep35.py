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
PAD = "#b07a4c"; PAD_D = "#6e4526"; PAD_L = "#cf9a68"; NAIL = "#3d2a1c"


def sandmound(p, w=760, h=None, col="#e4aa64", line="#d6964f", light="#eebf80"):
    """A low mound of soft sand in the desert ground's own colours (art_za_ep23 sandflat: ground #e4aa64, ripples #d6964f)."""
    h = h or w / 4
    d = (f"M{-w / 2:.0f} 0 C{-w / 2:.0f} {-h * .62:.0f} {-w * .34:.0f} {-h:.0f} {-w * .16:.0f} {-h * .98:.0f} "
         f"C{-w * .05:.0f} {-h * 1.05:.0f} {w * .08:.0f} {-h * 1.07:.0f} {w * .18:.0f} {-h * .99:.0f} C{w * .37:.0f} {-h:.0f} {w / 2:.0f} {-h * .62:.0f} {w / 2:.0f} 0Z")
    r = random.Random(7)
    rip = "".join(f'<path d="M{x:.0f} {y:.0f} q{w * .06:.0f} -10 {w * .12:.0f} 0" stroke="{line}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
                  for x, y in [(r.uniform(-w * .4, w * .25), r.uniform(-h * .7, -h * .2)) for _ in range(max(2, int(w / 160)))])
    return (f'<g id="{p}"><path d="{d}" fill="{col}"/>'
            f'<path d="M{-w * .36:.0f} {-h * .72:.0f} C{-w * .2:.0f} {-h * .94:.0f} {w * .05:.0f} {-h * .98:.0f} {w * .26:.0f} {-h * .88:.0f}" stroke="{light}" stroke-width="{max(7, min(h / 8, w / 50)):.0f}" fill="none" stroke-linecap="round"/>{rip}</g>')


def sandband(p, w=1700, h=140):
    """A flat strip of desert sand for a board (top edge at y 0, w wide, h deep): a walker's feet stand on it."""
    return (f'<g id="{p}"><rect x="{-w / 2}" y="0" width="{w}" height="{h}" rx="30" fill="#e4aa64" stroke="#c98a45" stroke-width="10"/>'
            f'<path d="M{-w * .4} 50 q60 -14 120 0 M{-w * .05} 90 q60 -14 120 0 M{w * .25} 46 q60 -14 120 0" stroke="#d6964f" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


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


def bigprint(p, card=True):
    """The board picture: a round card of sand (radius 300) with ONE big round camel footprint pressed into it, seen from above: a wide round pad
    print split at the front into two toes (#<p>-tl, #<p>-tr, each with its toenail mark) that can spread apart. Anchored at its middle."""
    r = 300
    def half(flip):
        k = -1 if flip else 1
        return (f"M0 170 C{-120 * k} 175 {-215 * k} 110 {-215 * k} -10 C{-215 * k} -140 {-150 * k} -215 {-70 * k} -215 "
                f"C{-28 * k} -215 {-8 * k} -190 {-8 * k} -150 L{-8 * k} 150Z")
    toes = ""
    for nm, flip in (("tl", False), ("tr", True)):        # half(False) is the LEFT toe
        k = -1 if flip else 1; d = half(flip)
        toes += (f'<g id="{p}-{nm}"><path d="{d}" fill="{PRINT_D}" stroke="{PRINT_D}" stroke-width="14" stroke-linejoin="round"/><path d="{d}" fill="{PRINT}" transform="translate({-6 * k} 6) scale(.94)"/>'
                 f'<ellipse cx="{-80 * k}" cy="-188" rx="34" ry="20" fill="{NAIL}" opacity=".85"/>'
                 f'<path d="M{-150 * k} 40 q{40 * k} 30 {90 * k} 10" stroke="{PRINT_D}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/></g>')
    if not card: return f'<g id="{p}"><g transform="translate(0 20) scale(1.05)">{toes}</g></g>'
    return (f'<g id="{p}"><circle r="{r + 18}" fill="#fff" stroke="{INK}" stroke-width="12"/><circle r="{r}" fill="{SAND}"/>'
            f'<path d="M-230 210 q60 -14 120 0 M90 240 q60 -14 120 0 M-260 -150 q50 -12 100 0" stroke="{SAND_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(0 20) scale(1.05)">{toes}</g><circle r="{r}" fill="none" stroke="{INK}" stroke-width="8"/></g>')


def birdprint(p, card=True):
    """The board picture: a round card of sand (radius 300) with ONE little bird footprint pressed into it. Anchored at its middle."""
    if not card: return f'<g id="{p}"><g stroke="{PRINT_D}" stroke-width="20" stroke-linecap="round" fill="none"><path d="M0 50 L0 -70 M0 50 L-56 -46 M0 50 L56 -46 M0 50 L0 96"/></g></g>'
    return (f'<g id="{p}"><circle r="318" fill="#fff" stroke="{INK}" stroke-width="12"/><circle r="300" fill="{SAND}"/>'
            f'<g stroke="{PRINT_D}" stroke-width="20" stroke-linecap="round" fill="none"><path d="M0 50 L0 -70 M0 50 L-56 -46 M0 50 L56 -46 M0 50 L0 96"/></g>'
            f'<circle r="300" fill="none" stroke="{INK}" stroke-width="8"/></g>')


def _half(flip):
    k = -1 if flip else 1
    return (f"M0 170 C{-120 * k} 175 {-215 * k} 110 {-215 * k} -10 C{-215 * k} -140 {-150 * k} -215 {-70 * k} -215 "
            f"C{-28 * k} -215 {-8 * k} -190 {-8 * k} -150 L{-8 * k} 150Z")


def sole(p):
    """The bottom of a camel's foot on a round card (radius 280): the same round two-toed shape as the footprint, filled with a big, tough,
    bumpy, leathery pad, a dark toenail at the front of each toe; #<p>-heat: wavy heat lines rising from the sand at the bottom (opacity 0)."""
    r = 280; rr = random.Random(5)
    foot = ""
    for flip in (True, False):
        k = -1 if flip else 1; d = _half(flip)
        bumps_ = "".join(f'<circle cx="{k * x:.0f}" cy="{y:.0f}" r="{rr.uniform(5, 9):.0f}" fill="{PAD_D}" opacity=".45"/>'
                        for x, y in [(rr.uniform(30, 190), rr.uniform(-170, 140)) for _ in range(40)] if ((x - 110) / 100) ** 2 + (y / 175) ** 2 < 1)
        foot += (f'<path d="{d}" fill="{PAD_D}" stroke="{PAD_D}" stroke-width="16" stroke-linejoin="round"/><path d="{d}" fill="{PAD}"/>'
                 f'<path d="M{-150 * k} -120 C{-120 * k} -175 {-70 * k} -185 {-40 * k} -160" stroke="{PAD_L}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".8"/>'
                 f'<path d="M{-30 * k} -212 C{-50 * k} -262 {-120 * k} -262 {-134 * k} -206 C{-100 * k} -222 {-60 * k} -222 {-30 * k} -212Z" fill="{NAIL}"/>')
    bumps = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr.uniform(5, 9):.0f}" fill="{PAD_D}" opacity=".45"/>'
                    for x, y in [(rr.uniform(-190, 190), rr.uniform(-170, 150)) for _ in range(110)] if 20 < abs(x) and ((abs(x) - 110) / 100) ** 2 + (y / 175) ** 2 < 1)
    heat = (f'<g id="{p}-heat" opacity="0">' + "".join(f'<path d="M{x} 262 q-18 -26 0 -52 q18 -26 0 -52" stroke="#ff7a2a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>' for x in (-170, -60, 60, 170)) + '</g>')
    return (f'<g id="{p}"><circle r="{r + 18}" fill="#fff" stroke="{INK}" stroke-width="12"/><circle r="{r}" fill="#fff4dc"/>'
            f'<clipPath id="{p}-sc"><circle r="{r}"/></clipPath><rect x="-{r}" y="200" width="{2 * r}" height="100" fill="{SAND}" clip-path="url(#{p}-sc)"/>'
            f'<g transform="translate(0 6) scale(.92)">{foot}{bumps}</g>{heat}<circle r="{r}" fill="none" stroke="{INK}" stroke-width="8"/></g>')


def shoe(p):
    d = "M-170 40 L-170 -40 C-170 -90 -120 -110 -80 -100 C-40 -60 20 -40 90 -30 C150 -20 190 10 190 40Z"
    return (f'<g id="{p}"><path d="{d}" fill="#e63946" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<rect x="-180" y="30" width="380" height="34" rx="16" fill="#fff" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<path d="M{x} -86 L{x + 40} -50" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' for x in (-110, -70, -30))
            + '<circle cx="-136" cy="-30" r="14" fill="#fff" opacity=".6"/></g>')


def chestpad(p):
    """Mama camel's chest pad (art.camel: the body's underside at the front, x about 120..190, y about -232)."""
    return (f'<g id="{p}"><ellipse cx="70" cy="-214" rx="46" ry="20" fill="#8f5a2b" stroke="#5e3a1c" stroke-width="6"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#6e4526"/>' for x, y in ((48, -218), (64, -208), (80, -222), (94, -212), (74, -200))) + '</g>')


def legbar(p, h=300):
    return (f'<g id="{p}">' + art.arrow(p + "-u", 0, -40, 0, -h) + art.arrow(p + "-d", 0, -h + 40, 0, 0) + '</g>')
