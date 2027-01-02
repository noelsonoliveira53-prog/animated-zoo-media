"""Art for gc_ep26 "How Does a Seesaw Lift Things?" (Gizmo Explains, daily run Dec 19 2026, session_014CFVfXbSdzgypjZ9J64Rjf): no new place
(gpark, gbench, glab, gyard, gkitchen, gmeadow and the board) and the props: the park seesaw (a stand that stays, a board that turns on it),
a small lever (a ruler on a little block or a pencil, a box of crayons on one end, Pal's little block that slides along it), and three board
pictures (a lever with its turning point; one block balancing two; the long end that moves a long way and the short end that moves a little).
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0), the ground at y 0; a part the engine moves (-bd, -blk)
has no transform of its own: the engine turns -bd with svgOrigin at the turning point and slides -blk in x."""
import math
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE
from art_gc_ep22 import ring, at

WOOD = "#ffb648"; WOODD = "#c9771f"; RED = "#ff5a4f"; REDD = "#b8302a"; BLUE = "#4f86e8"; BLUED = "#2a55a8"; PINK = "#ff8fc4"; PINKD = "#c9508b"
RULER = "#ffe066"; RULERD = "#c9a21f"; GREEN = "#5fc06a"

# ------------------------------------------------------------------ the park seesaw
SS_L = 640; SS_H = 170; SS_T = 44           # half length, height of the turning point, board thickness
SS_SEAT = 530                               # where a rider sits (from the middle)
SS_RIDE = -SS_H - SS_T // 2 - 26 + 34       # a rider's feet (y, prop units) on a level seat: the seat hides the feet a little


def seesaw(pid, tilt=0):
    """The park seesaw: a red A-frame stand (stays), the board -bd (turns on (0, -SS_H)) with a seat pad and a handle near each end, the bolt on top,
    a ring -g0 around the turning point (opacity 0)."""
    h, L, t = SS_H, SS_L, SS_T
    stand = (f'<path d="M-110 6 L0 {-h} L110 6" stroke="{NAVY}" stroke-width="58" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="M-110 6 L0 {-h} L110 6" stroke="{RED}" stroke-width="38" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<rect x="-150" y="-6" width="300" height="26" rx="12" fill="{REDD}" stroke="{NAVY}" stroke-width="9"/>')
    seat = lambda x: (f'<rect x="{x - 95}" y="{-h - t // 2 - 30}" width="190" height="34" rx="14" fill="{BLUE}" stroke="{NAVY}" stroke-width="9"/>')
    handle = lambda x: (f'<rect x="{x - 13}" y="{-h - t // 2 - 130}" width="26" height="130" rx="10" fill="{STEEL}" stroke="{NAVY}" stroke-width="8"/>'
                        f'<rect x="{x - 48}" y="{-h - t // 2 - 150}" width="96" height="30" rx="14" fill="{SUN}" stroke="{NAVY}" stroke-width="8"/>')
    board = (f'<rect x="{-L}" y="{-h - t // 2}" width="{2 * L}" height="{t}" rx="18" fill="{WOOD}" stroke="{NAVY}" stroke-width="11"/>'
             + "".join(f'<path d="M{x} {-h - t // 2 + 8} V{-h + t // 2 - 8}" stroke="{WOODD}" stroke-width="6" opacity=".7"/>' for x in range(-L + 80, L, 160))
             + seat(-SS_SEAT) + seat(SS_SEAT) + handle(-SS_SEAT + 150) + handle(SS_SEAT - 150))
    bolt = f'<circle cx="0" cy="{-h}" r="24" fill="{SILVER}" stroke="{NAVY}" stroke-width="9"/><circle cx="0" cy="{-h}" r="7" fill="{NAVY}"/>'
    if tilt: board = f'<g transform="rotate({tilt} 0 {-h})">{board}</g>'      # thumbnails only (in a film the engine turns -bd)
    return f'<g id="{pid}">{stand}<g id="{pid}-bd">{board}</g>{bolt}{at(0, -h, ring(pid + "-g0", 95))}</g>'


def seat_at(x_r, deg):
    """where a rider's feet are (prop units, from the stand's foot) when the board is turned `deg` degrees (clockwise: the right end goes down)"""
    a = math.radians(deg); yl = SS_RIDE + SS_H          # the feet's height above the turning point, on a level board
    return round(x_r * math.cos(a) - yl * math.sin(a)), round(-SS_H + x_r * math.sin(a) + yl * math.cos(a))


SS_MAX = math.degrees(math.asin((SS_H - SS_T / 2) / SS_L))     # turned this far, one end rests on the ground


# ------------------------------------------------------------------ a small lever on a table: a ruler on a block (or a pencil), crayons, Pal's block
def _crayons(x, y):
    """a box of crayons standing on y (its bottom), centred on x"""
    cr = "".join(f'<rect x="{x - 58 + k * 24}" y="{y - 150}" width="18" height="60" fill="{c}" stroke="{NAVY}" stroke-width="5"/>'
                 f'<path d="M{x - 58 + k * 24} {y - 150} l9 -22 l9 22Z" fill="{c}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>'
                 for k, c in enumerate((RED, SUN, GREEN, BLUE, PINK)))
    return (cr + f'<rect x="{x - 75}" y="{y - 110}" width="150" height="110" rx="10" fill="{ORANGE}" stroke="{NAVY}" stroke-width="9"/>'
            f'<rect x="{x - 50}" y="{y - 84}" width="100" height="40" rx="8" fill="#fff" opacity=".85"/>'
            f'<path d="M{x - 36} {y - 64} q12 -14 24 0 t24 0 t24 0" stroke="{BLUE}" stroke-width="7" fill="none"/>')


def block(x, y, col=PINK, cold=PINKD, s=70, face=True):
    """a little toy block standing on y, centred on x"""
    f = (f'<circle cx="{x - s * .18:.0f}" cy="{y - s * .58:.0f}" r="{s * .07:.0f}" fill="{NAVY}"/><circle cx="{x + s * .18:.0f}" cy="{y - s * .58:.0f}" r="{s * .07:.0f}" fill="{NAVY}"/>'
         f'<path d="M{x - s * .16:.0f} {y - s * .36:.0f} q{s * .16:.0f} {s * .14:.0f} {s * .32:.0f} 0" stroke="{NAVY}" stroke-width="{max(4, s * .06):.0f}" fill="none" stroke-linecap="round"/>') if face else ""
    return f'<rect x="{x - s / 2:.0f}" y="{y - s}" width="{s}" height="{s}" rx="{s * .16:.0f}" fill="{col}" stroke="{NAVY}" stroke-width="{max(6, s * .1):.0f}"/>' + f


LV_T = 28


def lever(pid, L=420, f=70, pencil=False, box_x=-330, blk_x=None, boxes=1):
    """A ruler (half length L) resting on a turning point f high: a little wooden block, or a yellow pencil seen end on. The ruler -bd turns on
    (0, -f); on it: the box of crayons at box_x and, when blk_x is given, Pal's pink block -blk (the engine slides it in x). Ring -g0 around the
    turning point, arrow -push above the right end pointing down (opacity 0)."""
    t = LV_T
    if pencil:
        r = f
        hexa = " ".join(f"{r * math.cos(math.pi / 3 * k + math.pi / 6):.0f} {-r + r * math.sin(math.pi / 3 * k + math.pi / 6):.0f}" for k in range(6))
        base = (f'<polygon points="{hexa}" fill="{SUN}" stroke="{NAVY}" stroke-width="9"/><circle cx="0" cy="{-r}" r="{r * .3:.0f}" fill="#f4d7a8" stroke="{NAVY}" stroke-width="6"/>'
                f'<circle cx="0" cy="{-r}" r="{r * .1:.0f}" fill="{NAVY}"/>')
        piv = -2 * r
        f = 2 * r
    else:
        base = f'<path d="M-62 0 L0 {-f} L62 0Z" fill="{GREEN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
        piv = -f
    ticks = "".join(f'<path d="M{x} {piv - t // 2} v{14 if x % 100 else 22}" stroke="{RULERD}" stroke-width="5"/>' for x in range(-L + 20, L - 10, 50))
    top = piv - t // 2
    b = (f'<rect x="{-L}" y="{piv - t // 2}" width="{2 * L}" height="{t}" rx="6" fill="{RULER}" stroke="{NAVY}" stroke-width="9"/>{ticks}' + "".join(_crayons(box_x, top - 152 * k) for k in range(boxes - 1, -1, -1)))
    if blk_x is not None:
        b += f'<g id="{pid}-blk"><g transform="translate({blk_x} 0)">{block(0, top)}</g></g>'
    push = f'<g id="{pid}-push" opacity="0">{art.arrow(pid + "pa", L - 60, top - 330, L - 60, top - 90, ACC)}</g>'
    return f'<g id="{pid}">{base}<g id="{pid}-bd">{b}</g>{push}{at(0, piv, ring(pid + "-g0", 80))}</g>'


def lever_tilt(L=420, f=70, pencil=False):
    """how far the ruler turns before one end rests on the table (degrees)"""
    p = 2 * f if pencil else f
    return math.degrees(math.asin((p - LV_T / 2) / L))


# ------------------------------------------------------------------ board pictures (the floor line at y 0)
BD_H = 150; BD_L = 650


def _ground(x1, x2):
    return f'<rect x="{x1}" y="0" width="{x2 - x1}" height="40" rx="10" fill="{GREEN}" stroke="{NAVY}" stroke-width="10"/>'


def _tri(x, h=BD_H, col=RED):
    return f'<path d="M{x - 90} 0 L{x} {-h} L{x + 90} 0Z" fill="{col}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'


def _plank(x1, x2, y, t=50):
    return (f'<rect x="{x1}" y="{y - t // 2}" width="{x2 - x1}" height="{t}" rx="16" fill="{WOOD}" stroke="{NAVY}" stroke-width="11"/>'
            + "".join(f'<path d="M{x} {y - t // 2 + 9} V{y + t // 2 - 9}" stroke="{WOODD}" stroke-width="6" opacity=".7"/>' for x in range(x1 + 90, x2 - 40, 150)))


def bd_lever(pid):
    """A lever: a long board -bd on a turning point (a red triangle) in the middle; ring -g0 around the turning point; -dn: an arrow pushing the
    right end down; -up: an arrow beside the left end pointing up (opacity 0). -bd turns on (0, -BD_H)."""
    L = BD_L
    dn = f'<g id="{pid}-dn" opacity="0">{art.arrow(pid + "d", L - 90, -BD_H - 420, L - 90, -BD_H - 90, ACC)}</g>'
    up = f'<g id="{pid}-up" opacity="0">{art.arrow(pid + "u", -L - 40, -BD_H + 40, -L - 40, -BD_H - 330, SUN)}</g>'
    return (f'<g id="{pid}">{_ground(-800, 800)}{_tri(0)}<g id="{pid}-bd">{_plank(-L, L, -BD_H)}</g>'
            f'<circle cx="0" cy="{-BD_H}" r="22" fill="{SILVER}" stroke="{NAVY}" stroke-width="8"/>{at(0, -BD_H, ring(pid + "-g0", 110))}{dn}{up}</g>')


def bd_two(pid):
    """One block far out on the right (at 500) balances two blocks stacked half as far out on the left (at -250): the board -bd is level.
    -m1 / -m2: the two distances as dashed lines under the board (opacity 0). -bd turns on (0, -BD_H)."""
    L = BD_L; y = -BD_H - 25
    one = block(500, y, ORANGE, "#b85f12", 130, True)
    two = block(-250, y, BLUE, BLUED, 130, True) + block(-250, y - 130, BLUE, BLUED, 130, True)
    m = lambda i, x1, x2, col: (f'<g id="{pid}-m{i}" opacity="0"><path d="M{x1} 80 H{x2}" stroke="{NAVY}" stroke-width="22" stroke-linecap="round"/>'
                                f'<path d="M{x1} 80 H{x2}" stroke="{col}" stroke-width="12" stroke-dasharray="30 22" stroke-linecap="round"/>'
                                f'<path d="M{x1} 50 V110 M{x2} 50 V110" stroke="{NAVY}" stroke-width="12" stroke-linecap="round"/></g>')
    return (f'<g id="{pid}">{_ground(-800, 800)}{_tri(0)}<g id="{pid}-bd">{_plank(-L, L, -BD_H)}{two}{one}</g>'
            f'<circle cx="0" cy="{-BD_H}" r="22" fill="{SILVER}" stroke="{NAVY}" stroke-width="8"/>{m(1, -250, 0, SUN)}{m(2, 0, 500, ACC)}</g>')


TR_P = -330          # the turning point of the trade picture: the short end is 300 long, the long end 1000


def bd_trade(pid):
    """A lever whose turning point is near the left end: the box of crayons on the short end (left), the long end on the right. -bd turns on
    (TR_P, -BD_H). -al: the short path of the left end (up a little), -ar: the long path of the right end (down a long way), dashed (opacity 0);
    -push: an arrow pushing the right end down (opacity 0)."""
    x1, x2 = TR_P - 300, TR_P + 1000; y = -BD_H; th = math.radians(12)
    arc = lambda i, r, sgn, col, w: (f'<g id="{pid}-a{i}" opacity="0"><path d="M{TR_P + sgn * r} {y} A{r} {r} 0 0 {1 if sgn > 0 else 1} {TR_P + sgn * r * math.cos(th):.0f} {y + r * math.sin(th):.0f}" '
                                     f'stroke="{NAVY}" stroke-width="{w + 12}" fill="none" stroke-linecap="round"/>'
                                     f'<path d="M{TR_P + sgn * r} {y} A{r} {r} 0 0 1 {TR_P + sgn * r * math.cos(th):.0f} {y + r * math.sin(th):.0f}" '
                                     f'stroke="{col}" stroke-width="{w}" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/></g>')
    # the left end goes UP when the right end goes down: its arc runs from angle 180 to 180 + 12 (upwards)
    al = (f'<g id="{pid}-al" opacity="0"><path d="M{x1} {y - 60} A300 300 0 0 1 {TR_P - 300 * math.cos(th):.0f} {y - 60 - 300 * math.sin(th):.0f}" stroke="{NAVY}" stroke-width="30" fill="none" stroke-linecap="round"/>'
          f'<path d="M{x1} {y - 60} A300 300 0 0 1 {TR_P - 300 * math.cos(th):.0f} {y - 60 - 300 * math.sin(th):.0f}" stroke="{SUN}" stroke-width="18" fill="none" stroke-dasharray="24 16" stroke-linecap="round"/></g>')
    ar = (f'<g id="{pid}-ar" opacity="0"><path d="M{x2} {y + 60} A1000 1000 0 0 1 {TR_P + 1000 * math.cos(th):.0f} {y + 60 + 1000 * math.sin(th):.0f}" stroke="{NAVY}" stroke-width="30" fill="none" stroke-linecap="round"/>'
          f'<path d="M{x2} {y + 60} A1000 1000 0 0 1 {TR_P + 1000 * math.cos(th):.0f} {y + 60 + 1000 * math.sin(th):.0f}" stroke="{ACC}" stroke-width="18" fill="none" stroke-dasharray="24 16" stroke-linecap="round"/></g>')
    push = f'<g id="{pid}-push" opacity="0">{art.arrow(pid + "p", x2 - 70, y - 400, x2 - 70, y - 70, ACC)}</g>'
    return (f'<g id="{pid}">{_ground(-800, 800)}{_tri(TR_P)}<g id="{pid}-bd">{_plank(x1, x2, y)}{_crayons(x1 + 110, y - 25)}</g>'
            f'<circle cx="{TR_P}" cy="{y}" r="22" fill="{SILVER}" stroke="{NAVY}" stroke-width="8"/>{al}{ar}{push}</g>')
