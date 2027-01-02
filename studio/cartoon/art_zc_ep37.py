"""zc_ep37 "Why Do Giraffes Have Such Long Necks?": new props only (no new character, place or rig; nothing existing is redrawn).
Gigi is art_zc_ep11's giraffe rig ("giraffe"), Tumble art2's calf elephant ("tumble"); the tall acacia, the water hole, the leaves, the tongue
and the zebra herd are art_za_ep21's, used as they are.
  neckbones  a board card: a giraffe's long neck and head (side view, facing right, the rig's colours) cut open to show SEVEN long neck bones
             in a row along the neck (-b0 at the bottom .. -b6 at the top, each a cream bone with a knob at each end); (0, 0) the middle of the
             neck's foot; about 560 wide and 820 tall
  kidneck    a board card: a child's head and shoulders (front view, a friendly face) with the neck shown open: SEVEN small bones stacked
             (-k0 at the bottom .. -k6 at the top); (0, 0) the middle of the shoulders' bottom; about 420 wide and 520 tall
  lookline   a dotted line that curves from (0, 0) out to the right and down to (dx, dy) and ends in a small arrow head (where she looks)
  tongue_r   art_za_ep21.tongue turned 50 degrees forward (for a giraffe facing RIGHT): anchored at its root (put it at the mouth)
  tongue_l   tongue_r mirrored (for a giraffe facing LEFT)
"""
import math
import art, art2
import art_zc_ep11 as A11
import art_za_ep21 as A21
from art import INK

GIR = A11.GIR
BONE, BONE_D = "#fff6dc", "#c9b48a"


def _ol(shapes, ln, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _bone(pid, x, y, L, Wd, rot):
    """One neck bone: a long rounded bar with a round knob at each end, centred at (x, y), turned rot degrees."""
    h = L / 2; k = Wd * .62
    sh = (f'<rect x="{-h:.0f}" y="{-Wd / 2:.0f}" width="{L:.0f}" height="{Wd:.0f}" rx="{Wd * .45:.0f}"/>'
          f'<circle cx="{-h:.0f}" cy="0" r="{k:.0f}"/><circle cx="{h:.0f}" cy="0" r="{k:.0f}"/>')
    return (f'<g id="{pid}" transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f})">'
            f'<g fill="{BONE_D}" stroke="{BONE_D}" stroke-width="12" stroke-linejoin="round">{sh}</g><g fill="{BONE}">{sh}</g>'
            f'<path d="M{-h * .6:.0f} {-Wd * .18:.0f} L{h * .6:.0f} {-Wd * .18:.0f}" stroke="#ffffff" stroke-width="{Wd * .16:.0f}" stroke-linecap="round" opacity=".8"/></g>')


def neckbones(pid, c=GIR):
    """A giraffe's neck and head on a card, the seven long bones inside, in a row from the foot (0, 0) up to the head."""
    ln = c["line"]
    x0, y0, x1, y1 = -90, -20, 150, -640                  # the neck's line, foot to top
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0)); n = 7; L = math.hypot(x1 - x0, y1 - y0)
    neck_d = f"M{x0} {y0} L{x1} {y1}"
    shape = (f'<path d="{neck_d}" fill="none" stroke-width="{170 + 18}" stroke-linecap="round"/>'
             f'<ellipse cx="{x1 + 60}" cy="{y1 - 40}" rx="120" ry="76" transform="rotate(18 {x1 + 60} {y1 - 40})"/>'
             f'<ellipse cx="{x1 + 150}" cy="{y1 + 4}" rx="72" ry="60"/>')
    spots = "".join(f'<path d="M{x0 + (x1 - x0) * t - 64:.0f} {y0 + (y1 - y0) * t + 10:.0f} l30 -10 l10 28 l-32 10Z" fill="{c["spot_l"]}" opacity=".55"/>'
                    for t in (.12, .4, .68))
    mane = "".join(f'<path d="M{x0 + (x1 - x0) * t - 80:.0f} {y0 + (y1 - y0) * t - 20:.0f} l-34 -10 l18 -30Z" fill="{c["mane"]}"/>' for t in (.1, .25, .4, .55, .7, .85))
    head = (f'<ellipse cx="{x1 + 60}" cy="{y1 - 40}" rx="120" ry="76" fill="{c["fill"]}" transform="rotate(18 {x1 + 60} {y1 - 40})"/>'
            f'<ellipse cx="{x1 + 150}" cy="{y1 + 4}" rx="72" ry="60" fill="{c["light"]}"/>'
            f'<ellipse cx="{x1 + 196}" cy="{y1 - 16}" rx="12" ry="8" fill="{ln}" transform="rotate(-20 {x1 + 196} {y1 - 16})"/>'
            f'<path d="M{x1 + 20} {y1 - 106} l-8 -66 l32 -2 l2 64Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="8"/><circle cx="{x1 + 28}" cy="{y1 - 176}" r="20" fill="{c["horn"]}"/>'
            f'<path d="M{x1 - 30} {y1 - 70} q-70 -30 -90 -6 q36 30 90 28Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="8"/>'
            + art.eye(f"{pid}-eye", x1 + 64, y1 - 64, 30, lashes=1, lid=c["fill"])
            + f'<path d="M{x1 + 140} {y1 + 40} q22 12 44 -4" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    inner = f'<path d="{neck_d}" fill="none" stroke="#d98f45" stroke-width="112" stroke-linecap="round" opacity=".95"/>'
    step = L / n; bl = step * .74
    bones = "".join(_bone(f"{pid}-b{k}", x0 + (x1 - x0) * (k + .5) / n, y0 + (y1 - y0) * (k + .5) / n, bl, 40, ang) for k in range(n))
    return (f'<g id="{pid}"><ellipse cx="0" cy="6" rx="200" ry="20" fill="#000" opacity=".1"/>' + _ol(shape, ln) + mane
            + f'<path d="{neck_d}" fill="none" stroke="{c["fill"]}" stroke-width="170" stroke-linecap="round"/>{spots}{inner}{bones}{head}</g>')


def kidneck(pid):
    """A child's head and shoulders, front view, the neck shown open with seven small bones stacked."""
    skin, skin_d, shirt, shirt_d, hair = "#f3c7a0", "#d9a27a", "#5aa9e6", "#3f86c2", "#6b3f22"
    body = (f'<path d="M-200 0 C-200 -90 -150 -150 -60 -160 L60 -160 C150 -150 200 -90 200 0Z" fill="{shirt}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-60 -160 Q0 -120 60 -160" stroke="{shirt_d}" stroke-width="14" fill="none"/>')
    neck = f'<rect x="-46" y="-262" width="92" height="120" rx="20" fill="{skin}" stroke="{INK}" stroke-width="10"/>'
    window = f'<rect x="-28" y="-252" width="56" height="102" rx="14" fill="#f9e2cc" stroke="{skin_d}" stroke-width="5"/>'
    bones = "".join(f'<g id="{pid}-k{k}"><rect x="-20" y="{-162 - k * 13.5:.1f}" width="40" height="10" rx="5" fill="{BONE}" stroke="{BONE_D}" stroke-width="3"/></g>'
                    for k in range(7))
    head = (f'<circle cx="0" cy="-370" r="132" fill="{skin}" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M-128 -400 C-120 -500 -40 -520 10 -512 C80 -506 130 -470 130 -396 C100 -440 40 -450 -10 -446 C-60 -444 -100 -430 -128 -400Z" fill="{hair}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="-134" cy="-360" r="26" fill="{skin}" stroke="{INK}" stroke-width="8"/><circle cx="134" cy="-360" r="26" fill="{skin}" stroke="{INK}" stroke-width="8"/>'
            + art.eye(f"{pid}-el", -46, -370, 22, iris="#4a2c14") + art.eye(f"{pid}-er", 46, -370, 22, iris="#4a2c14")
            + '<ellipse cx="-80" cy="-320" rx="18" ry="11" fill="#ff8fb1" opacity=".55"/><ellipse cx="80" cy="-320" rx="18" ry="11" fill="#ff8fb1" opacity=".55"/>'
            + f'<path d="M-40 -310 Q0 -276 40 -310" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}">{body}{neck}{window}{bones}{head}</g>'


def lookline(pid, dx=900, dy=160):
    """Dots curving from (0, 0) to (dx, dy), then an arrow head: where her eyes look."""
    pts = []
    for k in range(1, 15):
        t = k / 15; x = dx * t; y = dy * t * t - 140 * math.sin(math.pi * t)
        pts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{12 - k * .35:.1f}" fill="#ffffff" stroke="{INK}" stroke-width="4"/>')
    a = math.atan2(dy * 2 - 0, dx) if dx else 0
    head = f'<path d="M{dx} {dy} l-46 -26 l8 30 l-8 30Z" fill="#ffffff" stroke="{INK}" stroke-width="5" stroke-linejoin="round" transform="rotate({math.degrees(a) * .4:.0f} {dx} {dy})"/>'
    return f'<g id="{pid}">{"".join(pts)}{head}</g>'


def tongue_r(pid):
    """art_za_ep21.tongue turned 50 degrees forward, so it reaches out from the mouth towards the leaves (not up over the snout: stills r1)."""
    return f'<g id="{pid}"><g transform="rotate(50)">{A21.tongue(pid + "-in")}</g></g>'


def tongue_l(pid):
    """tongue_r mirrored, for a giraffe facing left."""
    return f'<g id="{pid}"><g transform="scale(-1 1) rotate(50)">{A21.tongue(pid + "-in")}</g></g>'
