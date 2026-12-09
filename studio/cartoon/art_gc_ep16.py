"""Art for gc_ep16 "How Do Plants Drink Water?" (Gizmo Explains, daily run Dec 8 2026, session_014CFVfZKH774sKQbcgS3ZFg): no new place (the
episode uses glab, gbench, gwindow, gsoil, ggarden, gmeadow and the board) and the props: a plant in a see-through pot (roots with fine hairs in
the soil, a stem with tiny tubes, leaves; the water shown in blue in the roots, rising up the stem and reaching the leaves; water vapor leaving the
leaves; the same plant drooping); a root seen close up with its fine hairs and drops of water moving in; a drinking straw beside a piece of stem
with three tiny tubes; a celery stalk in a glass of blue water; a leaf seen close up with its tiny holes and water vapor coming out; a tall plant
beside a droopy one. Registered from here the way art_gc_ep15.py does: nothing that exists changes.
Props are drawn around (0, 0); a part the engine moves has no transform of its own (its place and size are on a group inside it)."""
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, B1, B2, SOIL, GREEN

WATER = "#3aa0ff"; WATERL = "#8fd3ff"; ROOT = "#efe6c4"; ROOTD = "#c9b27e"; GLASS = "#dff6ff"
LEAF = "M0 -190 C110 -130 150 0 0 170 C-150 0 -110 -130 0 -190Z"      # tip at y -190, base at y 170 (art_gc_ep15)
STEM = "M0 0 C-10 -180 12 -360 0 -540"
DSTEM = "M0 0 C0 -170 30 -300 120 -350"                               # the drooping stem


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def _leaf_at(x, y, a, s=.45, col=GREEN[0], line=GREEN[1], vein=None):
    """a leaf whose base sits at (x, y), turned by a degrees (0 = pointing up)"""
    v = f'<path d="M0 160 L0 -150" stroke="{vein}" stroke-width="22" stroke-linecap="round"/>' if vein else f'<path d="M0 160 L0 -150" stroke="{line}" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    body = "" if vein else f'<path d="{LEAF}" fill="{col}" stroke="{line}" stroke-width="16" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s}) translate(0 -170)">{body}{v}</g>'


_LEAVES = [(-6, -200, -58), (8, -300, 56), (-4, -410, -48), (6, -490, 42), (0, -540, 0)]
_DLEAVES = [(10, -170, -110), (20, -240, 120), (60, -300, -130), (90, -330, 140), (120, -350, 160)]
_ROOTS = ["M0 0 C6 80 -10 160 4 300", "M2 70 C-40 110 -90 140 -140 220", "M2 90 C50 130 100 170 150 232", "M-2 170 C-30 200 -60 240 -80 296",
          "M3 180 C30 220 60 250 72 300", "M-50 125 C-90 145 -140 158 -186 150", "M60 150 C100 160 150 160 186 140"]
_HAIRS = [(-120, 196, -30), (-90, 150, 24), (120, 200, 30), (90, 170, -24), (-60, 260, -28), (55, 262, 28), (-160, 152, -14), (160, 148, 14), (0, 240, 30), (4, 120, -30),
          (-30, 210, 26), (40, 220, -26)]


def _roots(pid, rwet=0):
    r = "".join(f'<path d="{d}" stroke="{ROOTD}" stroke-width="24" fill="none" stroke-linecap="round"/>' for d in _ROOTS)
    r += "".join(f'<path d="{d}" stroke="{ROOT}" stroke-width="13" fill="none" stroke-linecap="round"/>' for d in _ROOTS)
    hairs = "".join(f'<path d="M{x} {y} l{14 * (1 if a > 0 else -1)} {abs(a)}" stroke="{ROOT}" stroke-width="5" stroke-linecap="round"/>' for x, y, a in _HAIRS)
    rw = "".join(f'<path d="{d}" stroke="{WATER}" stroke-width="8" fill="none" stroke-linecap="round"/>' for d in _ROOTS)
    return f'{r}<g id="{pid}-hairs">{hairs}</g><g id="{pid}-rw" opacity="{rwet}">{rw}</g>'


# ================================================================== a plant that drinks
def plant(pid, wet=0, pot=True, roots=True, droop=0, s_pot=1.0, rwet=0):
    """A leafy plant; the top of the soil at (0, 0), the stem up to y -540, the top leaf to about -700, the roots down to y 310 (in a see-through
    pot from y -10 to 330 when pot). Parts: -rw the water in the roots (opacity), -tube three pale tiny tubes in the stem (opacity 0), -rise the water
    in the stem (a blue line; the engine grows it from the bottom; opacity wet), -lw the water in the leaves (blue veins, opacity), -vap water vapor
    above the leaves (opacity 0; the engine lifts it), -up the standing stem and leaves, -dn the same plant drooping (opacity droop), rings -g0 at the
    roots, -g1 on the stem, -g2 at the leaves (opacity 0)."""
    out = [f'<g id="{pid}">']
    if pot:
        out.append(f'<path d="M-230 -10 L-182 330 H182 L230 -10Z" fill="{GLASS}" opacity=".55"/>'
                   f'<path d="M-224 14 L-184 322 H184 L224 14Z" fill="{SOIL[0]}"/><path d="M-210 120 L-196 220 M-180 60 L-172 100" stroke="{SOIL[2]}" stroke-width="10" stroke-linecap="round" opacity=".6"/>'
                   + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{SOIL[1]}"/>' for x, y in ((-120, 60), (110, 90), (-40, 280), (140, 280), (-150, 260), (60, 40))))
    if roots: out.append(_roots(pid, rwet))
    if pot:
        out.append(f'<path d="M-230 -10 L-182 330 H182 L230 -10" fill="none" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
                   f'<rect x="-250" y="-34" width="500" height="34" rx="14" fill="{GLASS}" stroke="{NAVY}" stroke-width="10"/>'
                   f'<path d="M-200 40 L-166 300" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".5"/>')
    tubes = "".join(f'<path d="{STEM}" transform="translate({dx} 0)" stroke="#dff7cf" stroke-width="5" fill="none" stroke-linecap="round"/>' for dx in (-11, 0, 11))
    up = (f'<path d="{STEM}" stroke="{GREEN[1]}" stroke-width="50" fill="none" stroke-linecap="round"/><path d="{STEM}" stroke="{GREEN[0]}" stroke-width="34" fill="none" stroke-linecap="round"/>'
          f'<g id="{pid}-tube" opacity="0">{tubes}</g><g id="{pid}-rise" opacity="{wet}"><path d="{STEM}" stroke="{WATER}" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
          + "".join(_leaf_at(x, y, a) for x, y, a in _LEAVES)
          + f'<g id="{pid}-lw" opacity="{wet}">' + "".join(_leaf_at(x, y, a, vein=WATER) for x, y, a in _LEAVES) + '</g>')
    dn = (f'<path d="{DSTEM}" stroke="#6f8f3a" stroke-width="46" fill="none" stroke-linecap="round"/><path d="{DSTEM}" stroke="#a8c065" stroke-width="30" fill="none" stroke-linecap="round"/>'
          + "".join(_leaf_at(x, y, a, .42, "#b5c96e", "#7d9440") for x, y, a in _DLEAVES))
    out.append(f'<g id="{pid}-up" opacity="{1 - droop}">{up}</g><g id="{pid}-dn" opacity="{droop}">{dn}</g>')
    vap = "".join(f'<circle cx="{x + 12 * ((k % 2) * 2 - 1)}" cy="{y - 46 * k}" r="{13 - 2 * k}" fill="#fff" stroke="{WATERL}" stroke-width="4"/>' for x, y in ((-190, -560), (0, -760), (190, -600)) for k in range(4))
    out.append(f'<g id="{pid}-vap" opacity="0">{vap}</g>')
    out.append(f'<g transform="translate(0 170)">{ring(pid + "-g0", 230)}</g><g transform="translate(0 -250)">{ring(pid + "-g1", 120)}</g><g transform="translate(0 -520)">{ring(pid + "-g2", 230)}</g>')
    out.append('</g>')
    return "".join(out)


def plant_dry(pid): return plant(pid, 0)
def plant_wet(pid): return plant(pid, 1)


# ================================================================== a root close up
def rootzoom(pid, inside=0):
    """A round close-up view (r 430) of the soil with one thick root across it and its fine hairs (-hairs); -in the water inside the root (opacity 0);
    drops of water -d0..-d3 in the soil (each its own group, no transform: the engine moves each into the root)."""
    root = "M-440 -200 C-200 -120 60 -40 440 160"
    hairs = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{ROOT}" stroke-width="9" stroke-linecap="round"/>'
                    for x, y, dx, dy in ((-330, -158, -20, -70), (-250, -130, 14, -74), (-170, -104, -16, -72), (-90, -78, 18, -70), (-10, -52, -12, -74), (80, -18, 20, -70), (170, 22, -14, -72), (260, 66, 18, -70),
                                         (-300, -150, 18, 72), (-210, -120, -16, 74), (-130, -94, 16, 70), (-50, -66, -18, 72), (40, -36, 14, 74), (130, 2, -16, 72), (220, 44, 18, 70), (310, 90, -14, 70)))
    drops = [(-260, -330), (120, -250), (-60, 170), (300, 260)]
    dr = "".join(f'<g id="{pid}-d{k}"><g transform="translate({x} {y}) scale(.55)"><path d="M0 -60 C30 -20 40 0 40 20 A40 40 0 0 1 -40 20 C-40 0 -30 -20 0 -60Z" fill="{WATERL}" stroke="#2f80c0" stroke-width="9"/>'
                 f'<ellipse cx="-14" cy="14" rx="9" ry="14" fill="#fff" opacity=".75"/></g></g>' for k, (x, y) in enumerate(drops))
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="430"/></clipPath></defs>'
            f'<circle r="452" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/><g clip-path="url(#{pid}-c)"><rect x="-460" y="-460" width="920" height="920" fill="{SOIL[0]}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="#b49a7a" stroke="#7a6248" stroke-width="5"/>' for x, y, r in ((-300, 200, 34), (200, -300, 28), (330, -60, 22), (-120, 320, 24)))
            + f'<g id="{pid}-hairs">{hairs}</g><path d="{root}" stroke="{ROOTD}" stroke-width="96" fill="none" stroke-linecap="round"/><path d="{root}" stroke="{ROOT}" stroke-width="74" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-in" opacity="{inside}"><path d="{root}" stroke="{WATER}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".85"/></g>{dr}</g>'
            f'<circle r="430" fill="none" stroke="{NAVY}" stroke-width="12"/></g>')


# ================================================================== a straw and a stem's tiny tubes
def strawstem(pid):
    """Left (x -300): a glass of water with a straw; -sr the water rising in the straw (the engine grows it from the bottom). Right (x 300): a piece of
    stem cut open with three tiny tubes; -t0..-t2 the water rising in each tube. -g0 / -g1 cyan rings (opacity 0). About 1100 wide, 760 tall."""
    glass = (f'<g transform="translate(-300 0)"><path d="M-150 -170 L-120 260 H120 L150 -170Z" fill="{GLASS}" opacity=".6"/>'
             f'<path d="M-140 -40 L-122 250 H122 L140 -40Z" fill="{WATERL}" opacity=".85"/>'
             f'<rect x="-18" y="-420" width="36" height="640" rx="16" fill="#fff" stroke="{NAVY}" stroke-width="9"/>'
             f'<path d="M-18 -360 H18 M-18 -280 H18 M-18 -200 H18" stroke="#ff7aa2" stroke-width="14"/>'
             f'<g transform="translate(0 210)"><g id="{pid}-sr"><rect x="-10" y="-620" width="20" height="620" rx="9" fill="{WATER}"/></g></g>'
             f'<path d="M-150 -170 L-120 260 H120 L150 -170" fill="none" stroke="{NAVY}" stroke-width="11" stroke-linejoin="round"/>'
             f'<path d="M-110 -120 L-92 220" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".6"/></g>')
    tubes = "".join(f'<rect x="{x - 14}" y="-330" width="28" height="590" rx="12" fill="#e8f9de" stroke="{GREEN[1]}" stroke-width="5"/>'
                    f'<g transform="translate({x} 256)"><g id="{pid}-t{k}"><rect x="-8" y="-580" width="16" height="580" rx="7" fill="{WATER}"/></g></g>' for k, x in enumerate((-50, 0, 50)))
    stem = (f'<g transform="translate(300 0)"><rect x="-110" y="-350" width="220" height="630" rx="40" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="12"/>'
            f'<ellipse cx="0" cy="-350" rx="110" ry="34" fill="#9be08a" stroke="{GREEN[1]}" stroke-width="10"/>{tubes}'
            f'<path d="M-80 -300 V240" stroke="#9be08a" stroke-width="12" stroke-linecap="round" opacity=".7"/></g>')
    return (f'<g id="{pid}"><path d="M-600 280 H600" stroke="{SILVER}" stroke-width="12" stroke-linecap="round" opacity=".6"/>{glass}{stem}'
            f'<g transform="translate(-300 -30)">{ring(pid + "-g0", 300)}</g><g transform="translate(300 -30)">{ring(pid + "-g1", 300)}</g></g>')


# ================================================================== celery in blue water
def celery(pid):
    """A glass of blue water (y -60 to 260) and a celery stalk standing in it (y 250 up to -470, leaves above); -cr three blue lines rising inside the
    stalk (the engine grows them from the bottom); -ct a blue tint on the leaves (opacity 0). About 520 wide, 900 tall."""
    st = "M-40 250 C-50 0 -40 -250 -20 -470 L40 -470 C50 -250 50 0 50 250Z"
    leaves = "".join(f'<path transform="translate({x} {y}) rotate({a}) scale(.36)" d="{LEAF}" fill="{c}" stroke="{GREEN[1]}" stroke-width="16"/>'
                     for x, y, a, c in ((-50, -520, -40, GREEN[0]), (60, -540, 40, GREEN[0]), (0, -600, 0, "#6fd07a"), (-90, -470, -70, "#6fd07a"), (100, -480, 70, GREEN[0])))
    tint = "".join(f'<path transform="translate({x} {y}) rotate({a}) scale(.36)" d="{LEAF}" fill="{WATER}" opacity=".55"/>' for x, y, a in ((-50, -520, -40), (60, -540, 40), (0, -600, 0), (-90, -470, -70), (100, -480, 70)))
    lines = "".join(f'<rect x="{x - 5}" y="-700" width="10" height="700" rx="5" fill="{WATER}"/>' for x in (-14, 6, 26))
    return (f'<g id="{pid}"><path d="M-200 -120 L-170 260 H170 L200 -120Z" fill="{GLASS}" opacity=".55"/>'
            f'<path d="M-188 -60 L-172 250 H172 L188 -60Z" fill="{WATER}" opacity=".75"/>'
            f'{leaves}<path d="{st}" fill="#bfe7a4" stroke="{GREEN[1]}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-14 240 C-18 0 -12 -250 0 -460 M22 240 C24 0 26 -250 26 -460" stroke="#9fd384" stroke-width="7" fill="none"/>'
            f'<g transform="translate(0 240)"><g id="{pid}-cr">{lines}</g></g><g id="{pid}-ct" opacity="0">{tint}</g>'
            f'<path d="M-188 -60 L-172 250 H172 L188 -60Z" fill="{WATER}" opacity=".35"/>'
            f'<path d="M-200 -120 L-170 260 H170 L200 -120" fill="none" stroke="{NAVY}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M-160 -80 L-140 220" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".55"/></g>')


# ================================================================== a leaf close up: tiny holes
_HOLES = [(-60, -250), (40, -180), (-90, -80), (70, -40), (-40, 40), (90, 110), (-90, 170), (20, 250), (-20, -110), (30, 330)]


def leafholes(pid, show=0):
    """A big leaf seen close up (about 900 tall, middle at (0, 40)); -holes its tiny holes (opacity 0), each a little mouth-shaped opening; -vap
    puffs of water vapor coming out of them (opacity 0; the engine lifts them)."""
    hole = lambda x, y: (f'<g transform="translate({x} {y})"><ellipse rx="30" ry="18" fill="#2f8a4a" stroke="#1d5e33" stroke-width="5"/>'
                         f'<ellipse rx="22" ry="5" fill="#123d22"/></g>')
    vap = "".join(f'<g transform="translate({x + 50} {y - 50})">' + "".join(f'<circle cx="{8 * (k % 2)}" cy="{-30 * k}" r="{12 - 2 * k}" fill="#fff" stroke="{WATERL}" stroke-width="4"/>' for k in range(3)) + '</g>'
                  for x, y in _HOLES[::2])
    return (f'<g id="{pid}"><g transform="translate(0 40) rotate(-8) scale(2.2)"><path d="{LEAF}" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M0 -160 L0 165 ' + " ".join(f"M0 {y} L{s * w} {y - 46}" for y, w in ((-80, 60), (-10, 88), (60, 92), (120, 64)) for s in (-1, 1))
            + f'" stroke="{GREEN[1]}" stroke-width="4" fill="none" opacity=".6"/><path d="M0 170 L0 230" stroke="{GREEN[1]}" stroke-width="9" stroke-linecap="round"/></g>'
            f'<g id="{pid}-holes" opacity="{show}">' + "".join(hole(x, y) for x, y in _HOLES) + f'</g><g id="{pid}-vap" opacity="{show}">{vap}</g></g>')


# ================================================================== a tall plant and a droopy one
def tallpair(pid):
    """A standing plant (x -330) and a droopy one (x 330) in pots on a line (y 300); -g0 / -g1 cyan rings around each (opacity 0). About 1100 wide."""
    return (f'<g id="{pid}"><path d="M-600 300 H600" stroke="{SILVER}" stroke-width="12" stroke-linecap="round" opacity=".6"/>'
            f'<g transform="translate(-330 110) scale(.56)">{plant(pid + "-a", 0, roots=False)}</g><g transform="translate(330 110) scale(.56)">{plant(pid + "-b", 0, roots=False, droop=1)}</g>'
            f'<g transform="translate(-330 -60)">{ring(pid + "-g0", 270)}</g><g transform="translate(330 -60)">{ring(pid + "-g1", 270)}</g></g>')
