"""Art for gc_ep15 "Why Do Leaves Change Color?" (Gizmo Explains, daily run Dec 7 2026, session_014CFVfuCvUf5LxhnFKGuXY): one new place (gfall:
the park in autumn, the same layout as gc_ep03's gpark but with yellow, orange and red trees and fallen leaves on the grass and the path) and the
props: a leaf in three layers (the yellow and orange that is always inside, a red layer that the engine fades in, the green on top that the engine
fades out); the Sun shining on a green leaf that makes food; a big tree whose green crown fades to yellow and orange, with leaves that fall; a day
bar between the Sun and the Moon that gets shorter; a carrot beside an orange leaf; a pine tree that stays green beside a bare maple; a green,
a yellow and a red leaf in a row; leaves drifting down. Registered from here the way art_gc_ep09.py does: nothing that exists changes.
Props are drawn around (0, 0); a part the engine moves has no transform of its own (its place and size are on a group inside it)."""
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, B1, B2, _grad, _flower, warm_sun

LGREEN = "#4fb84f"; LGREEND = "#2f8a3a"; YEL = "#ffcc3a"; ORG = "#f5922a"; RED = "#e0443e"; REDD = "#a82a35"; PURP = "#9b4fb0"
BARK = "#8a5a32"; BARKD = "#5e3a1e"; LIGHT = "#fff3a6"
LEAF = "M0 -190 C110 -130 150 0 0 170 C-150 0 -110 -130 0 -190Z"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def spark(x, y, r=26, col="#fff", line=SUN):
    return (f'<path d="M{x} {y - r} L{x + r * .27:.0f} {y - r * .27:.0f} L{x + r} {y} L{x + r * .27:.0f} {y + r * .27:.0f} L{x} {y + r} L{x - r * .27:.0f} {y + r * .27:.0f} '
            f'L{x - r} {y} L{x - r * .27:.0f} {y - r * .27:.0f}Z" fill="{col}" stroke="{line}" stroke-width="4"/>')


# ================================================================== a leaf in three layers
def leaf(pid, green=1, red=0, sp=0):
    """A leaf about 380 tall (tip at y -190, stem to y 235), middle at (0, 0). Bottom layer: the yellow and orange that is always in the leaf;
    -rd the red that a leaf makes in the fall (opacity red); -gr the green on top (opacity green, the engine fades it out); veins and outline on
    top of all; -sp sparkles of sugar (opacity sp)."""
    veins = "M0 -160 L0 165 " + " ".join(f"M0 {y} L{s * w} {y - 46}" for y, w in ((-80, 60), (-10, 88), (60, 92), (120, 64)) for s in (-1, 1))
    return (f'<g id="{pid}"><path d="M0 160 L0 235" stroke="{BARK}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="{LEAF}" fill="{YEL}"/><path d="M-40 40 C-60 100 -20 140 0 150 C10 110 40 80 60 30 C20 60 -10 30 -40 40Z" fill="{ORG}" opacity=".85"/>'
            f'<ellipse cx="34" cy="-70" rx="34" ry="46" fill="{ORG}" opacity=".7"/>'
            f'<g id="{pid}-rd" opacity="{red}"><path d="{LEAF}" fill="{RED}"/><ellipse cx="-30" cy="-40" rx="30" ry="56" fill="{PURP}" opacity=".35"/></g>'
            f'<g id="{pid}-gr" opacity="{green}"><path d="{LEAF}" fill="{LGREEN}"/><ellipse cx="-36" cy="-60" rx="22" ry="60" fill="#7fd36a" opacity=".6"/></g>'
            f'<path d="{veins}" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" fill="none" opacity=".35"/>'
            f'<path d="{LEAF}" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<g id="{pid}-sp" opacity="{sp}">{spark(-50, -40)}{spark(50, 30)}{spark(-20, 100, 22)}</g></g>')


# ================================================================== the Sun shines on a green leaf: food
def sunleaf(pid):
    """A small Sun at the top left (-420, -230) and a big green leaf (x 80); -rays three sunbeams from the Sun to the leaf (opacity 0); the leaf's
    sugar sparkles are -lf-sp (opacity 0). About 1100 wide."""
    rays = "".join(f'<path d="M-330 {-170 + d} L{x} {y}" stroke="{SUN}" stroke-width="13" stroke-linecap="round"/>' for d, x, y in ((0, -20, -120), (40, -40, 10), (80, -10, 120)))
    return (f'<g id="{pid}"><g transform="translate(-420 -230) scale(.55)">{warm_sun(pid + "-sun")}</g><g id="{pid}-rays" opacity="0">{rays}</g>'
            f'<g transform="translate(120 20) rotate(14)">{leaf(pid + "-lf")}</g></g>')


# ================================================================== a big tree that changes colour
_CROWN = [(0, -560, 190), (-170, -470, 150), (170, -480, 155), (-90, -660, 140), (100, -680, 135), (-230, -360, 110), (230, -370, 110), (0, -400, 150)]


def bigtree(pid, green=1, red=0):
    """A big round tree, feet at (0, 0), about 820 tall and 720 wide. Bottom: a yellow and orange crown; -rd red patches (opacity red); -gr the
    green crown on top (opacity green, it fades); -l0..-l3 four leaves in the crown (opacity 0) that the engine shows and drops (each moves alone)."""
    trunk = (f'<path d="M-50 0 C-40 -150 -40 -260 -30 -380 L30 -380 C40 -260 40 -150 50 0Z" fill="{BARK}" stroke="{BARKD}" stroke-width="8"/>'
             f'<path d="M-20 -300 L-150 -430 M20 -320 L140 -450" stroke="{BARK}" stroke-width="26" stroke-linecap="round"/>')
    base = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL if k % 2 else ORG}"/>' for k, (x, y, r) in enumerate(_CROWN))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r * .45:.0f}" fill="{YEL}" opacity=".8"/>' for x, y, r in _CROWN[1::2])
    reds = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if k % 2 else "#d0383a"}"/>' for k, (x, y, r) in enumerate(_CROWN[::3]))      # whole parts of the crown turn red (smaller dots looked like apples)
    grn = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LGREEN if k % 2 else "#45a845"}"/>' for k, (x, y, r) in enumerate(_CROWN))
    pts = [(-200, -420, 20, ORG), (180, -440, -24, YEL), (-60, -500, 10, RED), (90, -380, -14, ORG)]
    lv = "".join(f'<g id="{pid}-l{k}" opacity="0"><g transform="translate({x} {y}) rotate({a}) scale(.22)">{leaf(f"{pid}-lv{k}", 0, 1 if c == RED else 0)}</g></g>' for k, (x, y, a, c) in enumerate(pts))
    return (f'<g id="{pid}"><ellipse cx="0" cy="8" rx="260" ry="30" fill="#000" opacity=".12"/>{trunk}{base}{dots}'
            f'<g id="{pid}-rd" opacity="{red}">{reds}</g><g id="{pid}-gr" opacity="{green}">{grn}</g>{lv}</g>')


# ================================================================== the day gets shorter
def daybar(pid):
    """The Sun on the left (x -500), the Moon on the right (x 500) and between them a bar of daylight (yellow, -bar, from x -360 to 360 on a
    night-blue bar): the engine shrinks -bar from the left (scaleX) when the days get shorter. About 1150 wide, 260 tall."""
    return (f'<g id="{pid}"><g transform="translate(-500 0) scale(.42)">{warm_sun(pid + "-sun")}</g>'
            f'<g transform="translate(500 0)"><circle r="90" fill="{LIGHT}" stroke="{NAVY}" stroke-width="9"/><circle cx="40" cy="-20" r="80" fill="{B1}"/>'
            f'<circle r="90" fill="none" stroke="{NAVY}" stroke-width="9"/></g>'
            f'<rect x="-370" y="-70" width="740" height="140" rx="70" fill="{B1}" stroke="{NAVY}" stroke-width="10"/>'
            f'<g id="{pid}-bar"><rect x="-356" y="-56" width="712" height="112" rx="56" fill="{SUN}"/><rect x="-330" y="-40" width="640" height="26" rx="13" fill="#fff" opacity=".45"/></g>'
            f'<rect x="-370" y="-70" width="740" height="140" rx="70" fill="none" stroke="{NAVY}" stroke-width="10"/></g>')


# ================================================================== a carrot and an orange leaf
def carrot(pid):
    """A carrot, about 420 tall, its leafy top up, middle at (0, 0)."""
    return (f'<g id="{pid}"><path d="M-40 -170 Q-90 -260 -60 -300 M0 -170 Q0 -280 30 -320 M40 -170 Q90 -250 110 -280" stroke="{LGREEND}" stroke-width="24" fill="none" stroke-linecap="round"/>'
            f'<path d="M-40 -170 Q-90 -260 -60 -300 M0 -170 Q0 -280 30 -320 M40 -170 Q90 -250 110 -280" stroke="{LGREEN}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M-85 -170 Q0 -200 85 -170 Q60 40 0 230 Q-60 40 -85 -170Z" fill="{ORG}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-50 -90 l40 6 M30 -40 l-36 6 M-30 30 l30 4 M20 100 l-24 4" stroke="#c96a12" stroke-width="8" stroke-linecap="round"/></g>')


def carrotleaf(pid):
    """A carrot (x -300) and an orange fall leaf (x 300) side by side on a line (y 260), about 1000 wide; -g0 / -g1 cyan rings (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-560 270 H560" stroke="{SILVER}" stroke-width="12" stroke-linecap="round" opacity=".6"/>'
            f'<g transform="translate(-300 20)">{carrot(pid + "-ca")}</g><g transform="translate(300 0) rotate(-10)">{leaf(pid + "-lf", 0)}</g>'
            f'<g transform="translate(-300 0)">{ring(pid + "-g0", 270)}</g><g transform="translate(300 10)">{ring(pid + "-g1", 260)}</g></g>')


# ================================================================== a pine that stays green, a bare maple
def pine(pid):
    """A pine tree, feet at (0, 0), about 640 tall."""
    tri = "".join(f'<path d="M0 {-640 + 150 * k} L{150 + 50 * k} {-400 + 140 * k} L{-150 - 50 * k} {-400 + 140 * k}Z" fill="{"#2f9a52" if k % 2 else "#278a48"}" stroke="#1d5e33" stroke-width="8" stroke-linejoin="round"/>' for k in range(3))
    return f'<g id="{pid}"><rect x="-28" y="-130" width="56" height="130" rx="10" fill="{BARK}" stroke="{BARKD}" stroke-width="7"/>{tri}</g>'


def baretree(pid):
    """A maple with no leaves in winter, feet at (0, 0), about 600 tall, a few fallen leaves at its feet."""
    br = "M0 -300 L-160 -470 M-90 -390 L-120 -540 M0 -340 L150 -500 M90 -420 L170 -560 M0 -420 L10 -600"
    fallen = "".join(f'<g transform="translate({x} -10) rotate({a}) scale(.16)">{leaf(f"{pid}-f{k}", 0, 1 if k == 1 else 0)}</g>' for k, (x, a) in enumerate(((-150, 70), (120, -60), (210, 100))))
    return (f'<g id="{pid}"><path d="M-40 0 C-30 -150 -30 -260 -20 -440 L20 -440 C30 -260 30 -150 40 0Z" fill="{BARK}" stroke="{BARKD}" stroke-width="8"/>'
            f'<path d="{br}" stroke="{BARKD}" stroke-width="30" stroke-linecap="round" fill="none"/><path d="{br}" stroke="{BARK}" stroke-width="18" stroke-linecap="round" fill="none"/>{fallen}</g>')


def pinemaple(pid):
    """A pine (x -330) and a bare maple (x 330), feet on a snowy line (y 300), about 1100 wide; -g0 / -g1 cyan rings around each (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-600 300 Q0 270 600 300 L600 340 L-600 340Z" fill="#fff" stroke="{SILVER}" stroke-width="8"/>'
            f'<g transform="translate(-330 300)">{pine(pid + "-pi")}</g><g transform="translate(330 300)">{baretree(pid + "-ma")}</g>'
            f'<g transform="translate(-330 0)">{ring(pid + "-g0", 300)}</g><g transform="translate(330 20)">{ring(pid + "-g1", 290)}</g></g>')


# ================================================================== three leaves in a row
def leaftrio(pid):
    """A green (x -420), a yellow-orange (x 0) and a red leaf (x 420) in a row, about 1100 wide; -g0..-g2 cyan rings around each (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-600 250 H600" stroke="{SILVER}" stroke-width="10" stroke-linecap="round" opacity=".6"/>'
            f'<g transform="translate(-420 0) scale(.72) rotate(-12)">{leaf(pid + "-a", 1)}</g><g transform="translate(0 0) scale(.72)">{leaf(pid + "-b", 0)}</g>'
            f'<g transform="translate(420 0) scale(.72) rotate(12)">{leaf(pid + "-c", 0, 1)}</g>'
            + "".join(f'<g transform="translate({x} 10)">{ring(f"{pid}-g{k}", 190)}</g>' for k, x in enumerate((-420, 0, 420))) + '</g>')


# ================================================================== leaves drifting down
def fallers(pid):
    """Six fall leaves (yellow, orange, red) over about 1300 x 500, each in its own group -d0..-d5 with no transform (the engine drops and sways each)."""
    pts = [(-560, -200, 30, 0), (-300, -80, -40, 1), (-60, -240, 60, 0), (200, -120, -20, 1), (430, -260, 45, 0), (620, -60, -60, 0)]
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-d{k}"><g transform="translate({x} {y}) rotate({a}) scale(.3)">{leaf(f"{pid}-x{k}", 0, r)}</g></g>' for k, (x, y, a, r) in enumerate(pts)) + '</g>'


# ================================================================== the park in autumn
def bg_gfall(p):
    """The park in autumn (gpark's layout): a soft blue sky, round trees in yellow, orange and red, a bench, the grey path, fallen leaves on the
    grass and the path. Gizmo stands at about x 470 on the path, as in gpark."""
    far = (_grad(f"{p}s", "#4f86e0", "#d6ecff") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/>'
           + f'<ellipse cx="420" cy="150" rx="130" ry="40" fill="#fff"/><ellipse cx="500" cy="124" rx="80" ry="38" fill="#fff"/><ellipse cx="1150" cy="90" rx="100" ry="32" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 600 C-100 500 400 540 900 560 S1800 500 2520 560 V800 H-600Z" fill="#b9c96a"/>')
    tree = lambda x, y, s, c1, c2, c3: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="170" rx="12" fill="{BARK}"/>'
                                        f'<circle cx="0" cy="-230" r="120" fill="{c1}"/><circle cx="-80" cy="-180" r="80" fill="{c2}"/><circle cx="80" cy="-190" r="86" fill="{c3}"/></g>')
    mid = (f'<path d="M-600 680 C200 640 900 670 1500 650 S2200 660 2520 660 V900 H-600Z" fill="#9cbf5a"/>'
           + tree(-250, 700, 1.0, ORG, YEL, "#f07a2a") + tree(150, 690, .8, RED, ORG, "#d23a3a") + tree(1900, 690, .95, YEL, ORG, "#ffd84a") + tree(2250, 700, .8, "#d84a30", RED, ORG)
           + f'<g transform="translate(1720 760)"><rect x="-130" y="-70" width="260" height="22" rx="8" fill="#c98a4a" stroke="#7a4d2b" stroke-width="5"/>'
           f'<rect x="-130" y="-40" width="260" height="22" rx="8" fill="#c98a4a" stroke="#7a4d2b" stroke-width="5"/><rect x="-110" y="-20" width="16" height="40" fill="#555"/><rect x="94" y="-20" width="16" height="40" fill="#555"/></g>')
    lf = lambda x, y, a, c: f'<path transform="translate({x} {y}) rotate({a}) scale(.12)" d="{LEAF}" fill="{c}" stroke="{NAVY}" stroke-width="14"/>'
    cols = (ORG, YEL, RED, ORG, "#f07a2a", YEL)
    near = (f'<rect x="-600" y="780" width="3120" height="1300" fill="#8fbf55"/>'
            + f'<path d="M-600 840 C200 820 1200 830 2520 860 V1060 C1200 1040 200 1030 -600 1050Z" fill="#c9ced8"/>'
            + f'<path d="M-600 846 C200 826 1200 836 2520 866" stroke="#aab1bf" stroke-width="8" fill="none"/>'
            + "".join(lf(x, 1110 + (k * 37) % 120, (k * 53) % 180, cols[k % 6]) for k, x in enumerate(range(-560, 2500, 95)))
            + "".join(lf(x, 900 + (k * 29) % 110, (k * 71) % 180, cols[(k + 2) % 6]) for k, x in enumerate(range(-500, 2500, 260)))
            + "".join(f'<path d="M{x} 1200 l-8 -34 M{x + 10} 1200 l2 -40 M{x + 20} 1200 l12 -30" stroke="#6f9e3c" stroke-width="7" stroke-linecap="round"/>' for x in range(-560, 2500, 110)))
    return far, mid, near


art.BG.update({"gfall": bg_gfall})
art.PLACE.update({"gfall": "the park in autumn"})
