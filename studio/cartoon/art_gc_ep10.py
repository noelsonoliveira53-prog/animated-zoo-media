"""Art for gc_ep10 "Why Does the Moon Change Shape?" (Gizmo Explains, daily run Dec 2 2026, session_014CFVfVv9yttgEVQvko89Hvv): one new place
(gnight: a calm night hill under a starry sky, no Moon in the backdrop, so the Moon is a prop that can show any phase) and the props (the Moon in
its eight phases with the dark part shown faintly, the Sun lighting one half of the Moon, the Moon going around the Earth with its lit half
always facing the Sun, a row of the eight phases, a pale daytime Moon). Registered from here the way art_gc_ep09.py does: nothing that exists
changes. Props are drawn around (0, 0)."""
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, _grad, warm_sun

LIT = "#fff3c4"; LITE = "#e8c86a"; DARK = "#34406e"; GHOST = "#9fb0e0"; CRATER = "#ecd9a0"
FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"


# ================================================================== place
def bg_gnight(p):
    """A calm night hill: a deep blue sky that gets lighter near the hills (never dark enough to hide a face), many stars, soft far hills, a
    near grassy hill from y 800 with two little bushes. No Moon drawn: the Moon is a prop."""
    stars = "".join(f'<circle cx="{(k * 397) % 3100 - 590}" cy="{(k * 211) % 900 - 380}" r="{3 + k % 4}" fill="#fff" opacity="{.45 + (k % 5) / 10}"/>' for k in range(90))
    far = (_grad(f"{p}n", "#14215a", "#3a55a8") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}n)"/>' + stars
           + f'<path d="M-600 660 C-100 580 500 620 960 640 S1900 590 2520 650 V900 H-600Z" fill="#2c4a7a"/>')
    mid = (f'<path d="M-600 730 C200 690 900 720 1500 705 S2200 715 2520 720 V900 H-600Z" fill="#2f6a5a"/>'
           + "".join(f'<g transform="translate({x} 790)"><circle r="46" fill="#2a5e4c"/><circle cx="40" cy="8" r="36" fill="#2a5e4c"/><circle cx="-38" cy="10" r="32" fill="#2a5e4c"/></g>' for x in (-150, 1880)))
    near = (f'<rect x="-600" y="800" width="3120" height="1300" fill="#3d7a5e"/>'
            + f'<path d="M-600 800 C200 790 1200 800 2520 810" stroke="#2f6a50" stroke-width="8" fill="none"/>'
            + "".join(f'<path d="M{x} {y} q8 -26 16 0 M{x + 20} {y} q8 -30 16 0" stroke="#2f6a50" stroke-width="6" fill="none"/>' for x, y in ((-300, 1060), (120, 1080), (1500, 1070), (2100, 1050))))
    return far, mid, near


art.BG.update({"gnight": bg_gnight})
art.PLACE.update({"gnight": "the night hill"})


# ================================================================== the Moon in phases
def lit_path(r, ph):
    """The lit part of the Moon seen from the Earth, phase ph 0..7 (0 new, 1 crescent growing, 2 half growing, 3 gibbous growing, 4 full,
    5 gibbous shrinking, 6 half shrinking, 7 crescent shrinking). Growing phases are lit on the right, shrinking ones on the left."""
    if ph == 0: return ""
    if ph == 4: return f'M0 {-r} A{r} {r} 0 1 1 0 {r} A{r} {r} 0 1 1 0 {-r}Z'
    k = ph if ph < 4 else 8 - ph                     # 1 crescent, 2 half, 3 gibbous
    rx = round(r * .5)
    if k == 2: d = f'M0 {-r} A{r} {r} 0 0 1 0 {r} Z'
    elif k == 1: d = f'M0 {-r} A{r} {r} 0 0 1 0 {r} A{rx} {r} 0 0 0 0 {-r}Z'
    else: d = f'M0 {-r} A{r} {r} 0 0 1 0 {r} A{rx} {r} 0 0 1 0 {-r}Z'
    return d if ph < 4 else f'{d}" transform="scale(-1 1)'


def _craters(r):
    return "".join(f'<circle cx="{round(x * r)}" cy="{round(y * r)}" r="{round(s * r)}" fill="{CRATER}"/>' for x, y, s in ((-.35, -.3, .17), (.4, .25, .14), (.15, -.5, .1), (-.2, .45, .12), (.5, -.2, .08)))


def moonface(pid, ph, r=150, ghost=True, day=False):
    """One phase of the Moon at (0, 0), radius r: the dark part as a faint navy disc with a dashed outline (ghost) so the whole Moon shows;
    the lit part bright with craters. day: pale, for the blue daytime sky (no dark disc)."""
    lit = lit_path(r, ph)
    base = "" if day else (f'<circle r="{r}" fill="{DARK}" opacity=".55"/>' + (f'<circle r="{r}" fill="none" stroke="{GHOST}" stroke-width="{max(4, r // 25)}" stroke-dasharray="{r // 6} {r // 8}" opacity=".85"/>' if ghost else ""))
    if not lit: return f'<g id="{pid}">{base}</g>'
    fill, edge = ("#f6f8ff", "#cfd8ee") if day else (LIT, LITE)
    return (f'<g id="{pid}" opacity="{.8 if day else 1}">{base}<defs><clipPath id="{pid}-c"><path d="{lit}"/></clipPath></defs>'
            f'<path d="{lit}" fill="{fill}"/><g clip-path="url(#{pid}-c)">{_craters(r)}</g>'
            f'<path d="{lit}" fill="none" stroke="{edge}" stroke-width="{max(4, r // 30)}"/></g>')


def moonset(pid, show=4, r=150, ghost=True, day=False):
    """All eight phases stacked at (0, 0): groups -p0 .. -p7, only `show` visible (opacity 1); the engine fades one out and the next in.
    The dark disc and its dashed outline are drawn once under them (-base), so the whole Moon is always there."""
    base = "" if day else (f'<g id="{pid}-base"><circle r="{r}" fill="{DARK}" opacity=".55"/>'
                           + (f'<circle r="{r}" fill="none" stroke="{GHOST}" stroke-width="{max(4, r // 25)}" stroke-dasharray="{r // 6} {r // 8}" opacity=".85"/>' if ghost else "") + '</g>')
    return (f'<g id="{pid}">{base}' + "".join(f'<g id="{pid}-p{k}" opacity="{1 if k == show else 0}">{moonface(f"{pid}-f{k}", k, r, False, day) if k else ""}</g>' for k in range(8)) + '</g>')


def ms(show=4, r=150, ghost=True, day=False): return lambda p: moonset(p, show, r, ghost, day)


# ================================================================== the Sun lights one half
def _half_lit(pid, r, side=-1):
    """A Moon ball lit on one half (side -1: the left half, toward a Sun on the left), the other half dark."""
    d = f'M0 {-r} A{r} {r} 0 0 0 0 {r} Z' if side < 0 else f'M0 {-r} A{r} {r} 0 0 1 0 {r} Z'
    return (f'<circle r="{r}" fill="{DARK}" stroke="{NAVY}" stroke-width="{max(4, r // 20)}"/>'
            f'<defs><clipPath id="{pid}-hc"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{LIT}"/>'
            f'<g clip-path="url(#{pid}-hc)">{_craters(r)}</g><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{max(4, r // 20)}"/>')


def sunmoon(pid):
    """The Sun on the left (x -470) and the Moon on the right (x 300, radius 170), about 1150 wide: -rays five straight sunbeams from the Sun
    to the Moon (opacity 1, the engine fades them in one by one), -moon the Moon with the half that faces the Sun lit (-lit; the whole
    Moon dark under it), -half a cyan bracket around the lit half with the word HALF (opacity 0)."""
    rays = "".join(f'<path d="M-330 {y0} L{90} {y1}" stroke="{SUN}" stroke-width="12" stroke-linecap="round" opacity=".9"/>'
                   for y0, y1 in ((-70, -150), (-35, -75), (0, 0), (35, 75), (70, 150)))
    return (f'<g id="{pid}"><g transform="translate(-470 0) scale(.62)">{warm_sun(pid + "-sun")}</g><g id="{pid}-rays">{rays}</g>'
            f'<g id="{pid}-moon" transform="translate(300 0)"><circle r="170" fill="{DARK}" stroke="{NAVY}" stroke-width="9"/>'
            f'<g id="{pid}-lit">{_half_lit(pid, 170, -1)}</g></g>'
            f'<g id="{pid}-half" opacity="0"><path d="M300 -210 A210 210 0 0 0 300 210" stroke="{ACC}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<text x="20" y="-215" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="70" fill="{ACC}" stroke="{NAVY}" stroke-width="6" paint-order="stroke">HALF</text></g></g>')


# ================================================================== the Moon goes around the Earth
def _earth(r):
    return (f'<circle r="{r}" fill="#3b8fe0" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M{-r * .6:.0f} {-r * .4:.0f} q{r * .4:.0f} {-r * .3:.0f} {r * .6:.0f} 0 q{r * .1:.0f} {r * .4:.0f} {-r * .3:.0f} {r * .5:.0f} q{-r * .4:.0f} 0 {-r * .3:.0f} {-r * .5:.0f}Z" fill="#62b85a"/>'
            f'<path d="M{r * .2:.0f} {r * .3:.0f} q{r * .4:.0f} {-r * .1:.0f} {r * .5:.0f} {r * .3:.0f} q{-r * .2:.0f} {r * .3:.0f} {-r * .5:.0f} {r * .1:.0f}Z" fill="#62b85a"/>')


def orbit(pid, R=300):
    """Seen from above, middle at (0, 0), about 1300 wide: the Sun's light comes from the left (a small Sun at x -600 and three long rays),
    the Earth in the middle, the Moon's path (a dashed ring of radius R) and eight Moons on it, each lit on the half that faces the Sun.
    -spin: a cyan ring around the Moon at (R, 0) and a small arrow; the engine turns -spin around (0, 0) (svgOrigin "0 0") so the ring
    goes from Moon to Moon. -go: a curved arrow along the path (opacity 1)."""
    moons = "".join(f'<g transform="translate({R * c:.0f} {R * s:.0f})">{_half_lit(pid + f"m{i}", 52, -1)}</g>'
                    for i, (c, s) in enumerate(((1, 0), (.7071, .7071), (0, 1), (-.7071, .7071), (-1, 0), (-.7071, -.7071), (0, -1), (.7071, -.7071))))
    rays = "".join(f'<path d="M-520 {y} L-150 {y}" stroke="{SUN}" stroke-width="10" stroke-linecap="round" opacity=".55"/>' for y in (-230, 0, 230))
    return (f'<g id="{pid}"><g transform="translate(-620 0) scale(.42)">{warm_sun(pid + "-sun")}</g>{rays}'
            f'<circle r="{R}" fill="none" stroke="{SILVER}" stroke-width="8" stroke-dasharray="26 20"/>'
            f'<g id="{pid}-go"><path d="M{R + 40} -150 A{R + 60} {R + 60} 0 0 1 {R + 40} 150" stroke="{ACC}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M{R + 10} 140 L{R + 44} 200 L{R + 80} 136Z" fill="{ACC}"/></g>'
            f'{_earth(90)}{moons}<g id="{pid}-spin"><circle cx="{R}" cy="0" r="78" fill="none" stroke="{ACC}" stroke-width="12"/></g></g>')


# ================================================================== a row of phases
def moonrow(pid, r=62, gap=150):
    """The eight phases in a row (new, crescent, half, gibbous, full, gibbous, half, crescent), middle at (0, 0), about 1150 wide: -m0 .. -m7
    (opacity 1), a curved arrow from the end back to the start under them (-back), a cyan ring (-hl) at the first Moon that the engine slides by
    `gap` (x) from Moon to Moon, the label ABOUT A MONTH under the arrow (-lab, opacity 0)."""
    x0 = -3.5 * gap
    ms_ = "".join(f'<g id="{pid}-m{k}" transform="translate({x0 + k * gap:.0f} 0)">{moonface(f"{pid}-r{k}", k, r, True)}</g>' for k in range(8))
    back = (f'<g id="{pid}-back"><path d="M{x0 + 7 * gap:.0f} {r + 30} C{x0 + 7 * gap:.0f} {r + 130} {x0:.0f} {r + 130} {x0:.0f} {r + 40}" stroke="{ACC}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x0 - 26:.0f} {r + 70} L{x0:.0f} {r + 26} L{x0 + 26:.0f} {r + 70}Z" fill="{ACC}"/></g>')
    lab = (f'<g id="{pid}-lab" opacity="0"><rect x="-300" y="{-r - 170}" width="600" height="96" rx="40" fill="{SUN}" stroke="{NAVY}" stroke-width="8"/>'
           f'<text x="0" y="{-r - 102}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="64" fill="{NAVY}">ABOUT A MONTH</text></g>')
    return (f'<g id="{pid}"><rect x="{x0 - 110:.0f}" y="{-r - 60}" width="{7 * gap + 220:.0f}" height="{2 * r + 120}" rx="50" fill="#1d3a8a" stroke="{NAVY}" stroke-width="8"/>'
            f'{ms_}{back}{lab}<g id="{pid}-hl"><circle cx="{x0:.0f}" cy="0" r="{r + 22}" fill="none" stroke="{ACC}" stroke-width="12"/></g></g>')


def night_sky(pid, show=1, r=150):
    """A dark-blue night picture card for the board (about 760 x 560) with stars and the Moon (moonset, phase `show`) in it, so the board Moon
    reads as the night Moon."""
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" opacity=".85"/>' for x, y in ((-300, -200), (-220, 120), (-120, -230), (240, -210), (300, 60), (180, 190), (-320, 10)))
    return (f'<g id="{pid}"><rect x="-380" y="-280" width="760" height="560" rx="44" fill="#1a2a66" stroke="{SILVER}" stroke-width="14"/>{stars}'
            f'{moonset(pid + "-ms", show, r)}</g>')


def ns(show=1, r=150): return lambda p: night_sky(p, show, r)
