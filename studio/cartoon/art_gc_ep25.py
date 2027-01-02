"""Art for gc_ep25 "Why Does a Ball Bounce?" (Gizmo Explains, daily run Dec 17 2026, session_014CFVfYBqqWUmB1ufutvpaB): no new place (the episode
uses gbench, glab, gtrack, gyard, gpark and the board) and the props: a ball that the engine drops and bounces (a red rubber ball, Pal's lumpy clay
ball that ends as a flat pancake, the big striped play ball that is soft and squishy until it is pumped round); Gizmo's fluffy rug; a ball pump;
the board pictures: a ball hitting a floor in slow motion (gravity's arrow, the squash, the floor's push), the clay ball and the rubber ball side
by side, a hard floor next to a soft carpet with their bounce paths, a row of bounces each lower than the one before (sound lines, warm marks),
a big ball cut open to show the air inside, a full ball next to a soft one with their bounce paths.
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own
(its place and size are on a group inside it).

A ball (ball()): the ground is y 0, the ball's bottom touches it at rest. -b: the part the engine lifts and drops (y, in the prop's own units;
negative = up); -s inside it: the part the engine squashes (scaleY < 1 with transformOrigin "50% 100%"); -sh: the shadow on the ground."""
import math
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE
from art_gc_ep22 import ring, at

RED = "#ff5a4f"; REDD = "#b8302a"; CLAY = "#7fc46a"; CLAYD = "#3f8a3a"; YEL = "#ffd84d"; BLUE = "#4f86e8"; BLUED = "#2a55a8"
RUG = "#ff9ccb"; RUGD = "#c95b8f"; TILE = "#c9d3e6"; TILED = "#8496bf"; CARP = "#c39bff"; CARPD = "#7b55c8"; WARM = "#ff9a3c"; AIR = "#bfe6ff"


def _shine(r):
    return f'<ellipse cx="{-r * .38:.0f}" cy="{-r * 1.4:.0f}" rx="{r * .22:.0f}" ry="{r * .13:.0f}" fill="#fff" opacity=".75" transform="rotate(-30 {-r * .38:.0f} {-r * 1.4:.0f})"/>'


def _body(kind, r):
    """the ball's picture, its bottom at y 0"""
    if kind == "rubber":
        return (f'<circle cx="0" cy="{-r}" r="{r}" fill="{RED}" stroke="{NAVY}" stroke-width="12"/>'
                f'<path d="M{-r} {-r} Q0 {-r * .55:.0f} {r} {-r}" stroke="{YEL}" stroke-width="{r * .18:.0f}" fill="none"/>'
                f'<path d="M{-r} {-r} Q0 {-r * .55:.0f} {r} {-r}" stroke="{NAVY}" stroke-width="5" fill="none" opacity=".5"/>' + _shine(r))
    if kind == "clay":      # lumpy, matte, a thumbprint
        pts = []
        for k in range(14):
            a = 2 * math.pi * k / 14; rr = r * (1 + (.06 if k % 3 == 0 else -.03 if k % 2 else .02))
            pts.append(f"{rr * math.cos(a):.0f} {-r + rr * math.sin(a):.0f}")
        return (f'<path d="M{pts[0]} Q' + " ".join(pts[1:]) + f' {pts[0]}Z" fill="{CLAY}" stroke="{CLAYD}" stroke-width="12" stroke-linejoin="round"/>'
                f'<path d="M{-r * .2:.0f} {-r * 1.2:.0f} q{r * .15:.0f} {-r * .1:.0f} {r * .3:.0f} 0" stroke="{CLAYD}" stroke-width="7" fill="none"/>'
                f'<path d="M{r * .1:.0f} {-r * .6:.0f} q{r * .12:.0f} {r * .08:.0f} {r * .25:.0f} 0" stroke="{CLAYD}" stroke-width="7" fill="none"/>')
    if kind == "big":       # the big play ball: blue and yellow stripes
        return (f'<circle cx="0" cy="{-r}" r="{r}" fill="{BLUE}" stroke="{NAVY}" stroke-width="12"/>'
                f'<path d="M0 {-2 * r} C{r * .55:.0f} {-r * 1.5:.0f} {r * .55:.0f} {-r * .5:.0f} 0 0 C{-r * .55:.0f} {-r * .5:.0f} {-r * .55:.0f} {-r * 1.5:.0f} 0 {-2 * r}Z" fill="{YEL}" stroke="{NAVY}" stroke-width="8"/>'
                f'<circle cx="0" cy="{-r}" r="{r}" fill="none" stroke="{NAVY}" stroke-width="12"/>' + _shine(r))
    raise KeyError(kind)


def _soft(r):
    """the big play ball with too little air: wider, lower, with wrinkles, its bottom flat on the ground"""
    return (f'<path d="M{-r * 1.12:.0f} {-r * .2:.0f} C{-r * 1.2:.0f} {-r * 1.5:.0f} {r * 1.2:.0f} {-r * 1.5:.0f} {r * 1.12:.0f} {-r * .2:.0f} Q{r * 1.05:.0f} 0 {r * .8:.0f} 0 '
            f'H{-r * .8:.0f} Q{-r * 1.05:.0f} 0 {-r * 1.12:.0f} {-r * .2:.0f}Z" fill="{BLUE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M0 {-r * 1.32:.0f} C{r * .5:.0f} {-r * 1.0:.0f} {r * .45:.0f} {-r * .3:.0f} {r * .2:.0f} 0 H{-r * .2:.0f} C{-r * .45:.0f} {-r * .3:.0f} {-r * .5:.0f} {-r * 1.0:.0f} 0 {-r * 1.32:.0f}Z" fill="{YEL}" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M{-r * .75:.0f} {-r * .35:.0f} q{r * .15:.0f} {-r * .12:.0f} {r * .3:.0f} 0 M{r * .5:.0f} {-r * .4:.0f} q{r * .15:.0f} {-r * .12:.0f} {r * .3:.0f} 0 '
            f'M{-r * .55:.0f} {-r * .95:.0f} q{r * .12:.0f} {r * .1:.0f} {r * .24:.0f} 0" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>')


def ball(pid, kind="rubber", r=100, lift=0, soft=0, flat=0, ring_r=None):
    """A ball on the ground (bottom at y 0). lift: its starting height (the -b part is drawn that much higher: y -lift); the engine moves -b by y
    relative to that. kind "clay": -flat, a green pancake on the ground (opacity flat), and the round ball inside -b (opacity 1 - flat).
    kind "big": -soft (the squishy ball, opacity soft) and -full (the round ball, opacity 1 - soft), both inside -s. Ring -g0 around the ball."""
    sh = f'<g id="{pid}-sh"><ellipse cx="0" cy="6" rx="{r * .95:.0f}" ry="{r * .2:.0f}" fill="{NAVY}" opacity=".22"/></g>'
    if kind == "big":
        inner = f'<g id="{pid}-full" opacity="{1 - soft}">{_body("big", r)}</g><g id="{pid}-soft" opacity="{soft}">{_soft(r)}</g>'
    else:
        inner = _body(kind, r)
    bop = 1 - flat if kind == "clay" else 1
    b = f'<g id="{pid}-b" opacity="{bop}"><g transform="translate(0 {-lift})"><g id="{pid}-s">{inner}</g></g></g>'
    fl = ""
    if kind == "clay":
        fl = (f'<g id="{pid}-flat" opacity="{flat}"><path d="M{-r * 1.6:.0f} 0 C{-r * 1.6:.0f} {-r * .5:.0f} {-r * .7:.0f} {-r * .62:.0f} 0 {-r * .62:.0f} '
              f'C{r * .7:.0f} {-r * .62:.0f} {r * 1.6:.0f} {-r * .5:.0f} {r * 1.6:.0f} 0Z" fill="{CLAY}" stroke="{CLAYD}" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M{-r:.0f} {-r * .25:.0f} q{r * .2:.0f} {-r * .1:.0f} {r * .4:.0f} 0 M{r * .4:.0f} {-r * .3:.0f} q{r * .2:.0f} {-r * .1:.0f} {r * .4:.0f} 0" stroke="{CLAYD}" stroke-width="7" fill="none"/></g>')
    return f'<g id="{pid}">{sh}{fl}{b}{at(0, -r - lift, ring(pid + "-g0", ring_r or round(r * 1.35)))}</g>'


# ================================================================== Gizmo's fluffy rug (on the lab floor, y 0 = its middle)
def rug(pid):
    fr = "".join(f'<path d="M{x} {y0} l{dx} {dy}" stroke="{RUGD}" stroke-width="9" stroke-linecap="round"/>'
                 for k in range(36) for x, y0, dx, dy in [(math.cos(2 * math.pi * k / 36) * 330, math.sin(2 * math.pi * k / 36) * 70,
                                                           math.cos(2 * math.pi * k / 36) * 26, math.sin(2 * math.pi * k / 36) * 10)])
    tufts = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#ffc2e0"/>' for x, y in ((-220, -20), (-120, 20), (-20, -30), (80, 15), (190, -15), (-60, 40), (140, 45), (240, 25), (-250, 30)))
    return (f'<g id="{pid}">{fr}<ellipse rx="330" ry="70" fill="{RUG}" stroke="{RUGD}" stroke-width="10"/>'
            f'<ellipse rx="250" ry="48" fill="none" stroke="#fff" stroke-width="8" opacity=".6" stroke-dasharray="20 14"/>{tufts}</g>')


# ================================================================== a ball pump (standing on the ground, y 0); -h: the handle the engine pushes (y)
def pump(pid):
    return (f'<g id="{pid}"><rect x="-110" y="-24" width="220" height="30" rx="12" fill="{STEEL}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M60 -10 C200 -10 220 -60 300 -60" stroke="{NAVY}" stroke-width="24" fill="none" stroke-linecap="round"/>'
            f'<path d="M60 -10 C200 -10 220 -60 300 -60" stroke="#3a3f55" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-h"><rect x="-12" y="-420" width="24" height="220" fill="{SILVER}" stroke="{NAVY}" stroke-width="7"/>'
            f'<rect x="-110" y="-450" width="220" height="44" rx="20" fill="{ORANGE}" stroke="{NAVY}" stroke-width="10"/></g>'
            f'<rect x="-50" y="-300" width="100" height="290" rx="22" fill="{RED}" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="-30" y="-280" width="18" height="240" rx="9" fill="#fff" opacity=".45"/></g>')


# ================================================================== board pictures
def _floor(x1, x2, kind="tile"):
    if kind == "tile":
        return (f'<rect x="{x1}" y="0" width="{x2 - x1}" height="70" fill="{TILE}" stroke="{NAVY}" stroke-width="10"/>'
                + "".join(f'<path d="M{x} 0 V70" stroke="{TILED}" stroke-width="6"/>' for x in range(x1 + 120, x2, 120)))
    bumps = "".join(f'<circle cx="{x}" cy="2" r="26" fill="{CARP}" stroke="{CARPD}" stroke-width="8"/>' for x in range(x1 + 30, x2 - 10, 46))
    return f'<rect x="{x1}" y="0" width="{x2 - x1}" height="70" fill="{CARP}" stroke="{CARPD}" stroke-width="10"/>{bumps}'


def _arc(pid, x1, x2, h, col=ACC, op=0):
    """a dashed bounce path from (x1, 0) up to height h and down at x2"""
    m = (x1 + x2) / 2
    return (f'<g id="{pid}" opacity="{op}"><path d="M{x1} -110 Q{m:.0f} {-110 - 2 * h:.0f} {x2} -110" stroke="{NAVY}" stroke-width="22" fill="none" stroke-dasharray="34 26" stroke-linecap="round"/>'
            f'<path d="M{x1} -110 Q{m:.0f} {-110 - 2 * h:.0f} {x2} -110" stroke="{col}" stroke-width="12" fill="none" stroke-dasharray="34 26" stroke-linecap="round"/></g>')


def bd_bounce(pid, lift=560):
    """a ball over a floor, slowed down: -k the ball (ball() ids, starting lift high); -down: gravity's arrow beside it; -push: the floor's
    push, two arrows under the ball pointing up (opacity 0). The floor top is y 0."""
    down = f'<g id="{pid}-down" opacity="0">{art.arrow(pid + "a1", -330, -620, -330, -220, ACC)}</g>'
    push = f'<g id="{pid}-push" opacity="0">{art.arrow(pid + "a2", -170, 150, -110, -40, SUN)}{art.arrow(pid + "a3", 170, 150, 110, -40, SUN)}</g>'
    return f'<g id="{pid}">{_floor(-640, 640)}{down}{ball(pid + "-k", "rubber", 110, lift)}{push}</g>'


def bd_two(pid, lift=520):
    """the clay ball (left, -c) and the rubber ball (right, -r) over one floor, both starting lift high"""
    return f'<g id="{pid}">{_floor(-760, 760)}{ball(pid + "-c", "clay", 100, lift)}{ball(pid + "-r", "rubber", 100, lift)}</g>'.replace(
        f'<g id="{pid}-c">', f'<g id="{pid}-c" transform="translate(-380 0)">').replace(f'<g id="{pid}-r">', f'<g id="{pid}-r" transform="translate(380 0)">')


def bd_surf(pid, lift=520):
    """a hard tile floor (left) and a soft carpet (right), a rubber ball over each (-l, -r, starting lift high), their bounce paths -al (high) and
    -ar (low) (opacity 0)."""
    s = (f'<g id="{pid}">{_floor(-800, -60)}{_floor(60, 800, "carpet")}'
         f'{at(-430, 0, _arc(pid + "-al", -60, 60, 330))}{at(430, 0, _arc(pid + "-ar", -60, 60, 70, ORANGE))}'
         f'<g id="{pid}-lw" transform="translate(-430 0)">{ball(pid + "-l", "rubber", 90, lift)}</g>'
         f'<g id="{pid}-rw" transform="translate(430 0)">{ball(pid + "-r", "rubber", 90, lift)}</g></g>')
    return s


ARCS = [(-620, -300, 380), (-300, -40, 240), (-40, 170, 150), (170, 330, 90), (330, 450, 50)]     # each bounce lower than the one before


def bd_arcs(pid):
    """a floor with a row of bounce paths, each lower than the one before (-a0 .. -a4, opacity 0), the ball -k at the start of the first one
    (the engine moves -k-b in x and y along them), sound lines -snd and warm marks -warm at the landings (opacity 0)."""
    arcs = "".join(_arc(f"{pid}-a{k}", x1, x2, h) for k, (x1, x2, h) in enumerate(ARCS))
    snd = "".join(f'<g transform="translate({x2} -40)"><path d="M30 -30 q30 30 0 60 M60 -55 q50 55 0 110" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/></g>' for _, x2, _ in ARCS[:3])
    warm = "".join(f'<g transform="translate({x2} 20)"><ellipse rx="70" ry="16" fill="{WARM}" opacity=".85"/><path d="M-30 -30 q-12 -20 0 -40 M10 -30 q-12 -20 0 -40" stroke="{WARM}" stroke-width="9" fill="none" stroke-linecap="round"/></g>' for _, x2, _ in ARCS[:3])
    k = ball(pid + "-k", "rubber", 80, 380).replace(f'<g id="{pid}-k">', f'<g id="{pid}-k" transform="translate(-620 0)">')
    return f'<g id="{pid}">{_floor(-760, 760)}{arcs}<g id="{pid}-snd" opacity="0">{snd}</g><g id="{pid}-warm" opacity="0">{warm}</g>{k}</g>'


def bd_air(pid):
    """the big play ball cut open over a floor: its skin, the air inside as dots (-dots), arrows pushing out from the middle (-out, opacity 0).
    -s: the whole ball (the engine squashes it with transformOrigin "50% 100%"). Ring -g0 around the air."""
    r = 300
    dots = "".join(f'<circle cx="{x}" cy="{y - r}" r="20" fill="#fff" stroke="{BLUED}" stroke-width="5"/>'
                   for x, y in ((-150, -120), (-40, -180), (90, -140), (180, -30), (-200, 20), (-80, -40), (40, 30), (150, 110), (-120, 140), (10, 170), (-10, -100), (110, -10)))
    out = "".join(art.arrow(f"{pid}o{k}", round(math.cos(a) * 120), round(-r + math.sin(a) * 120), round(math.cos(a) * 250), round(-r + math.sin(a) * 250), SUN)
                  for k, a in enumerate((0, math.pi / 2, math.pi, -math.pi / 2, math.pi / 4, 3 * math.pi / 4, -math.pi / 4, -3 * math.pi / 4)))
    ball_ = (f'<g id="{pid}-s"><circle cx="0" cy="{-r}" r="{r}" fill="{AIR}" stroke="{BLUE}" stroke-width="40"/>'
             f'<circle cx="0" cy="{-r}" r="{r + 20}" fill="none" stroke="{NAVY}" stroke-width="10"/><circle cx="0" cy="{-r}" r="{r - 20}" fill="none" stroke="{NAVY}" stroke-width="6"/>'
             f'<g id="{pid}-dots">{dots}</g><g id="{pid}-out" opacity="0">{out}</g></g>')
    return f'<g id="{pid}">{_floor(-640, 640)}{ball_}{at(0, -r, ring(pid + "-g0", 210))}</g>'


def bd_full(pid, lift=0):
    """a full play ball (left, -l) and a soft one (right, -r) on one floor, each with its bounce path (-al high, -ar low, opacity 0)"""
    return (f'<g id="{pid}">{_floor(-800, 800)}{at(-400, 0, _arc(pid + "-al", -70, 70, 330))}{at(400, 0, _arc(pid + "-ar", -70, 70, 80, ORANGE))}'
            f'<g transform="translate(-400 0)">{ball(pid + "-l", "big", 110, lift)}</g><g transform="translate(400 0)">{ball(pid + "-r", "big", 110, lift, soft=1)}</g></g>')
