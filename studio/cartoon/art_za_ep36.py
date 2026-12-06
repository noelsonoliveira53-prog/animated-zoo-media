"""Pictures for za_ep36 "Can Tumble Reach the Tall, Tall Leaves?" (Dec 6 2026). New props only: no character, place or older prop is drawn
differently (Tumble is art2's calf as it is, Gigi the giraffe is art_zc_ep11's rig, the tall acacia and the water hole are art_za_ep21's places).

Props (drawn IN FRONT of the actors, like every prop):
  bough(p)     one long branch of the tall acacia, drawn around its ROOT at (0, 0) so it can bend down there (rotation on "0 0"): it runs 500 to
               the left and a little up, ends in a big bunch of juicy bright leaves (centre about (-520, -70), 110 round), and one long thin twig
               hangs down from near its end to (-470, 190). Parts: #<p> (turns), #<p>-bunch (the leaves, can be nibbled smaller).
  oneleaf(p)   one little leaf (about 70 wide), for Milo to carry. Anchored at its middle.
  sprig(p)     a little twig with five leaves, for the food board. Anchored at its foot.
  twinkle(p)   three little sparkles (the juicy leaves shine). Anchored at the middle.
  measure(p)   a tall two-headed arrow with ticks, 760 tall, for the "tallest" board. Anchored at its foot.
  tummy(p)     three small "rumble" curves beside a hungry tummy. Anchored at the middle.
"""
import art, art2
from art import INK

BARK, BARK_D = "#8a6238", "#735029"
G1, G2, G3, GL = "#5fb53a", "#7fd04e", "#4a9a30", "#2f6e22"
SUN = "#ffd23f"


def _lf(x, y, r, s=1.0, col=G1):
    return f'<ellipse cx="0" cy="0" rx="40" ry="17" fill="{col}" stroke="{GL}" stroke-width="5" transform="translate({x} {y}) rotate({r}) scale({s})"/>'


def _bunch(cx, cy):
    import math
    out = f'<circle cx="{cx}" cy="{cy}" r="96" fill="{G3}" stroke="{INK}" stroke-width="9"/>'
    k = 0
    for ring, n, s in ((78, 11, 1.25), (44, 7, 1.2), (0, 1, 1.3)):
        for i in range(n):
            a = 2 * math.pi * i / n + ring * .01; x = cx + ring * math.cos(a); y = cy + ring * math.sin(a)
            out += _lf(round(x), round(y), round(math.degrees(a)) + 20, s, (G1, G2, G3)[k % 3]); k += 1
    out += "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="9" fill="{SUN}" stroke="#c9961a" stroke-width="3"/>' for dx, dy in ((-40, -50), (38, -22), (-12, 48), (60, 40)))
    out += f'<path d="M{cx - 60} {cy - 62} q30 -22 64 -12" stroke="#d6f5b0" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>'
    return out


def bough(p, twig=True):
    d = "M0 0 C-150 -10 -330 -40 -500 -80"
    br = (f'<path d="{d}" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{BARK}" stroke-width="30" fill="none" stroke-linecap="round"/>'
          f'<path d="M-20 6 C-160 -2 -330 -30 -490 -70" stroke="{BARK_D}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>')
    small = "".join(_lf(x, y + (20 if k % 2 else -22), (28 if k % 2 else -28), .8, (G1, G3)[k % 2]) for k, (x, y) in enumerate((-90 - i * 62, -6 - i * 9) for i in range(5)))
    td = "M-440 -66 C-452 20 -430 100 -470 190"
    tw = "" if not twig else (f'<path d="{td}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="{td}" stroke="{BARK}" stroke-width="11" fill="none" stroke-linecap="round"/>'
                              + _lf(-452, 60, 60, .5, G1) + _lf(-436, 120, -50, .5, G3))
    return f'<g id="{p}">{tw}{br}{small}<g id="{p}-bunch">{_bunch(-520, -70)}</g></g>'


def bough_plain(p): return bough(p, twig=False)


def oneleaf(p):
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="38" ry="17" fill="{G2}" stroke="{GL}" stroke-width="6" transform="rotate(-20)"/><path d="M-30 10 L28 -10" stroke="{GL}" stroke-width="4" stroke-linecap="round"/></g>'


def sprig(p):
    st = f'<path d="M0 0 C-6 -70 10 -130 0 -200" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M0 0 C-6 -70 10 -130 0 -200" stroke="{BARK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    lv = _lf(-44, -60, 200, 1.3, G1) + _lf(46, -100, -20, 1.3, G2) + _lf(-42, -140, 200, 1.2, G3) + _lf(40, -180, -30, 1.2, G1) + _lf(0, -230, -90, 1.3, G2)
    return f'<g id="{p}">{st}{lv}</g>'


def _star(x, y, r):
    return f'<path d="M{x} {y - r} Q{x + r * .18} {y - r * .18} {x + r} {y} Q{x + r * .18} {y + r * .18} {x} {y + r} Q{x - r * .18} {y + r * .18} {x - r} {y} Q{x - r * .18} {y - r * .18} {x} {y - r}Z" fill="#fff8c8" stroke="#e9b528" stroke-width="5" stroke-linejoin="round"/>'


def twinkle(p):
    return f'<g id="{p}">{_star(-120, -60, 34)}{_star(110, -90, 26)}{_star(130, 70, 30)}</g>'


def measure(p, h=760):
    d = f"M0 0 L0 {-h}"
    head = lambda y, s: f'<path d="M-34 {y + 40 * s} L0 {y} L34 {y + 40 * s}" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-34 {y + 40 * s} L0 {y} L34 {y + 40 * s}" stroke="{SUN}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    ticks = "".join(f'<path d="M-22 {-y} L22 {-y}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' for y in range(95, h - 60, 95))
    return (f'<g id="{p}"><path d="{d}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="{d}" stroke="{SUN}" stroke-width="16" stroke-linecap="round"/>{ticks}'
            + head(-h, 1) + head(0, -1) + '</g>')


def tummy(p):
    return f'<g id="{p}">' + "".join(f'<path d="M{-70 + k * 50} {k * 18 - 20} q18 -26 36 0 q18 26 36 0" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g>'
