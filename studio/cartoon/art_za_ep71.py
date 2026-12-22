"""Pictures for za_ep71 "Who Is Swimming Through the Sand?" (Desert week, Dec 21 2026). New props only: no character, place or older prop
is drawn differently (Sandy is art_zc_ep48's kneeling calf "sandy_k", Milo is art.py's; sandflat is art_za_ep23's, hotdunes / cactusspot /
dusk art_za_ep27's, the tree art_za_ep65's, paper_blue art.py's).

The sandfish is drawn from what was read on Dec 21 2026 (quotes in episodes/za_ep71.py): a skink with "smooth, shiny scales" (Wikipedia,
Georgia Tech, Live Science), "yellow-caramel with brown-black cross bands" (Wikipedia), "a long, wedge-shaped snout" (Wikipedia, Georgia
Tech, Live Science, Discover Wildlife), "short and sturdy" legs "with long and flattened fringed toes" (Georgia Tech); it swims "with its
limbs tucked against its sides" (Wikipedia) in "a wave motion" (Georgia Tech). The big eye, the smile, the pink cheek and the exact shades
are a cartoon, not read today.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  sandfish(p)     the sandfish on the sand, side view facing RIGHT: belly near y 0, nose tip at about x 312, tail tip at x -340, top of the back
                  at y -118 at scale 1. Parts: -in (all), -hd (the head: turn round (150 -66)), -tail (wiggle round (-120 -60)), -legs (opacity 0
                  = tucked in), -shine (the shiny spots), -eye-lid (opacity 1 = shut).
  sandfish_l(p)   the same, facing LEFT.
  insand(p, rot, col)  a sandfish IN the sand: everything below y 0 is hidden (the sand), with a little rim of sand at the hole drawn in
                  front. -in carries the lizard: tween its y (+260 = all under, 0 = all out) and x; `rot` tips it (-40: nose up, coming out;
                  40: nose down, diving). The lizard's own parts are named <p>f-hd, <p>f-tail, <p>f-eye-lid. -rim is the rim (opacity).
  bump(p, col)    a little hump of sand moving along with nobody to see under it; anchored at its foot middle. -in: wiggle it (scaleY, round
                  "0 0") or flatten it (scaleY 0).
  rings(p)        three arcs of "thump" going out through the sand from a footstep; anchored at the middle; -r0 -r1 -r2 for the tweens.
  beetle(p)       a little dark beetle walking, facing RIGHT, feet on y 0, about 70 long; -legs for the step wiggle.
  spray(p)        sand flying up where something pops out; anchored at the hole; -in for the pop (scale from 0).
  swimboard(p)    the picture board: under the sand, the lizard wiggles like a wave, legs tucked in. A cut-away: sky strip, the sand's top, the
                  sand full of grains; -sf moves the lizard across (x), -w0 -w1 -w2 are its three wave shapes (show one at a time).
  thumb_fish(p)   the thumbnail: the sandfish bursting out of a dune nose up, sand flying; anchored where it comes out of the sand.
"""
import math
import art
from art import INK

SF = {"fill": "#efbf68", "light": "#f9dc9c", "belly": "#f8e6bc", "band": "#6a4428", "line": "#7a5230", "toe": "#d9a050", "cheek": "#ff9fb4"}
SAND = "#e4aa64"


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


BODY = "M-130 -86 C-80 -122 90 -126 160 -100 C176 -78 176 -40 160 -24 C90 -6 -80 -8 -130 -34Z"
HEAD = "M140 -104 C200 -118 262 -96 312 -62 C270 -40 214 -24 140 -26Z"
TAIL = "M-120 -84 C-200 -82 -280 -54 -340 -36 C-280 -30 -200 -28 -120 -36Z"


def _leg(x, far, c):
    col = c["toe"] if far else c["fill"]; ln = c["line"]
    toes = "".join(f'<path d="M{x + 4} -6 l{dx} 4" stroke="{ln}" stroke-width="6" stroke-linecap="round"/>' for dx in (-30, 34, 40))
    fr = "".join(f'<path d="M{x + 20 + k * 9} -4 l3 6" stroke="{ln}" stroke-width="3" stroke-linecap="round"/>' for k in range(3))
    d = f"M{x - 22} -44 C{x - 30} -24 {x - 16} -8 {x + 2} -4 C{x + 16} -6 {x + 16} -18 {x + 10} -30 C{x + 6} -40 {x + 14} -46 {x + 18} -48Z"
    return f'{_ol(f"<path d=\"{d}\"/>", ln, 6)}<path d="{d}" fill="{col}"/>{toes}{fr}'


def sandfish(pid, c=SF):
    ln = c["line"]
    far = f'<g id="{pid}-legs">{_leg(-60, True, c)}{_leg(150, True, c)}'
    near = f'{_leg(-96, False, c)}{_leg(112, False, c)}</g>'
    clip = f'<clipPath id="{pid}-bc"><path d="{BODY}"/><path d="{TAIL}"/></clipPath>'
    bands = (f'<g clip-path="url(#{pid}-bc)">'
             + "".join(f'<path d="M{x} -130 q-14 34 -4 60" stroke="{c["band"]}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".85"/>'
                       for x, w in ((-200, 12), (-150, 16), (-80, 20), (-10, 22), (60, 22), (128, 18)))
             + f'<path d="M-340 -22 C-200 -18 60 -4 170 -20 L170 20 L-340 20Z" fill="{c["belly"]}"/></g>')
    shine = (f'<g id="{pid}-shine"><ellipse cx="-20" cy="-104" rx="60" ry="9" fill="#fff" opacity=".75"/><ellipse cx="96" cy="-106" rx="26" ry="6" fill="#fff" opacity=".7"/>'
             f'<path d="M-50 -120 l0 -22 M-61 -131 l22 0" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')
    tail = (f'<g id="{pid}-tail">{_ol(f"<path d=\"{TAIL}\"/>", ln)}<path d="{TAIL}" fill="{c["fill"]}"/>'
            + "".join(f'<path d="M{x} -82 q-6 24 0 48" stroke="{c["band"]}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".8"/>' for x, w in ((-230, 10), (-290, 8)))
            + f'<path d="M-340 -36 C-280 -30 -200 -28 -120 -36" stroke="{c["belly"]}" stroke-width="8" fill="none" opacity=".9"/></g>')
    head = (f'<g id="{pid}-hd">{_ol(f"<path d=\"{HEAD}\"/>", ln)}<path d="{HEAD}" fill="{c["fill"]}"/>'
            f'<path d="M150 -30 C214 -28 266 -42 306 -60" stroke="{c["belly"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M232 -44 C258 -48 282 -54 300 -62" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M170 -110 C210 -116 250 -104 280 -86" stroke="{c["light"]}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/>'
            f'<ellipse cx="222" cy="-52" rx="16" ry="9" fill="{c["cheek"]}" opacity=".6"/>'
            + art.eye(f"{pid}-eye", 206, -76, 19, iris="#3a2414", lid=c["fill"]) + '</g>')
    body = _ol(f'<path d="{BODY}"/>', ln) + f'<path d="{BODY}" fill="{c["fill"]}"/>'
    sh = '<ellipse cx="-20" cy="4" rx="260" ry="14" fill="#000" opacity=".12"/>'
    return f'<g id="{pid}"><defs>{clip}</defs>{sh}<g id="{pid}-in">{far}{tail}{body}{bands}{head}{shine}{near}</g></g>'


def _mirror(svg): return f'<g transform="scale(-1 1)">{svg}</g>'
def sandfish_l(pid): return _mirror(sandfish(pid))


def _rim(p, col):
    dk = _shade(col)
    return (f'<g id="{p}-rim"><path d="M-170 8 C-120 -34 -60 -46 0 -46 C60 -46 120 -34 170 8Z" fill="{col}"/>'
            f'<path d="M-120 -20 C-70 -40 70 -40 120 -20" stroke="#fbe2b4" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{dk}"/>' for x, y in ((-110, -6), (-40, -22), (50, -18), (120, -4))) + '</g>')


def _shade(col):
    r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    return "#%02x%02x%02x" % (int(r * .85), int(g * .85), int(b * .85))


def insand(p, rot=-40, col=SAND, flip=False):
    """the sandfish in the sand; (0, 0) is the hole. Its middle sits at the hole when -in y is 0 (half out); y 300 = all under; y 60 = only the
    head out (for rot -40). flip=True mirrors it (facing LEFT)."""
    inner = f'<g transform="rotate({rot}) translate(0 60)">{sandfish(p + "f")}</g>'
    if flip: inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-900" y="-1100" width="1800" height="1104"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in">{inner}</g></g>{_rim(p, col)}</g>')


def bump(p, col=SAND):
    dk = _shade(col)
    return (f'<g id="{p}"><ellipse cx="0" cy="8" rx="190" ry="16" fill="#000" opacity=".1"/><g id="{p}-in"><path d="M-180 8 C-120 -100 120 -100 180 8Z" fill="{col}"/>'
            f'<path d="M-180 8 C-120 -100 120 -100 180 8" stroke="{dk}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M-90 -52 C-40 -76 40 -76 90 -52" stroke="#fde6b8" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{dk}"/>' for x, y in ((-90, -14), (-20, -40), (40, -30), (110, -10), (0, -6))) + '</g>'
            + "".join(f'<path d="M{-200 - 90 * k} 10 q30 -12 60 0" stroke="{dk}" stroke-width="7" fill="none" stroke-linecap="round" opacity="{.7 - .2 * k:.1f}"/>' for k in range(3)) + '</g>')


def rings(p):
    one = lambda k, r: (f'<g id="{p}-r{k}"><path d="M{-r} 0 A{r} {r * .32:.0f} 0 0 1 {r} 0" stroke="#fff4d6" stroke-width="12" fill="none" stroke-linecap="round" opacity=".95"/>'
                        f'<path d="M{-r} 0 A{r} {r * .32:.0f} 0 0 1 {r} 0" stroke="#c98a45" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="16 18"/></g>')
    return f'<g id="{p}">{one(0, 110)}{one(1, 200)}{one(2, 290)}</g>'


def beetle(p):
    legs = "".join(f'<path d="M{x} -12 l{d} 14" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for x, d in ((-14, -10), (4, 6), (20, 12)))
    return (f'<g id="{p}"><g id="{p}-legs">{legs}</g><ellipse cx="0" cy="-24" rx="36" ry="22" fill="#3b3f6b" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M0 -46 v44" stroke="{INK}" stroke-width="4"/><circle cx="38" cy="-24" r="12" fill="#2a2d50" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="42" cy="-28" r="4" fill="#fff"/><ellipse cx="-12" cy="-34" rx="12" ry="5" fill="#8f96d8" opacity=".8"/>'
            f'<path d="M44 -34 q10 -14 20 -12 M46 -30 q14 -6 22 2" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def spray(p, col="#f2d19a"):
    return (f'<g id="{p}"><g id="{p}-in">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#d9a868" stroke-width="4"/>'
                                                     for x, y, r in ((-90, -40, 16), (-60, -96, 20), (-20, -140, 14), (30, -120, 22), (80, -70, 18),
                                                                     (110, -26, 12), (-120, -10, 10), (0, -60, 12), (60, -170, 10))) + '</g></g>')


def _wave_body(phase, c=SF, amp=34, k=2 * math.pi / 420):
    """the lizard as one wavy line (legs tucked in), facing RIGHT, the head at x 200..330; y = amp * sin(k x + phase)."""
    ln = c["line"]
    def pts(x0, x1):
        return " ".join(f"{x:.0f},{amp * math.sin(k * x + phase):.1f}" for x in range(x0, x1 + 1, 10))
    segs = ((-340, -170, 26), (-250, -20, 50), (-110, 200, 74))
    yh = amp * math.sin(k * 200 + phase); a = math.degrees(math.atan(amp * k * math.cos(k * 200 + phase)))
    HD = "M-40 -40 C30 -50 90 -30 140 0 C90 22 30 34 -40 32Z"
    out = ""
    for x0, x1, w in segs: out += f'<polyline points="{pts(x0, x1)}" stroke="{ln}" stroke-width="{w + 16}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    out += f'<g transform="translate(200 {yh:.1f}) rotate({a:.1f})">{_ol(f"<path d=\"{HD}\"/>", ln)}</g>'
    for x0, x1, w in segs: out += f'<polyline points="{pts(x0, x1)}" stroke="{c["fill"]}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for x in (-250, -150, -60, 30, 120):
        y = amp * math.sin(k * x + phase)
        out += f'<path d="M{x} {y - 26:.0f} q-8 18 0 34" stroke="{c["band"]}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8" transform="translate(0 0)"/>'
    head = (f'<g transform="translate(200 {yh:.1f}) rotate({a:.1f})">'
            f'<path d="{HD}" fill="{c["fill"]}"/>'
            f'<circle cx="46" cy="-10" r="18" fill="#fff" stroke="{ln}" stroke-width="3"/><circle cx="50" cy="-9" r="11" fill="#1a1a2e"/><circle cx="54" cy="-13" r="4" fill="#fff"/>'
            f'<path d="M70 12 q30 -4 56 -10" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    return out + head


def swimboard(p):
    grains = "".join(f'<circle cx="{(k * 137) % 1480 - 740}" cy="{(k * 89) % 560 - 150}" r="{4 + k % 3 * 2}" fill="#c98a45" opacity=".55"/>' for k in range(90))
    bg = (f'<rect x="-750" y="-410" width="1500" height="230" fill="#bfe8ff"/><rect x="-750" y="-190" width="1500" height="600" fill="#e8b46e"/>'
          f'<path d="M-750 -190 C-500 -214 -250 -170 0 -190 S500 -214 750 -186" stroke="#f6d7a0" stroke-width="16" fill="none"/>{grains}'
          '<circle cx="560" cy="-330" r="46" fill="#ffd23f" stroke="#f0a020" stroke-width="7"/>')
    poses = "".join(f'<g id="{p}-w{k}" opacity="{1 if k == 0 else 0}">{_wave_body(k * 2 * math.pi / 3)}</g>' for k in range(3))
    arrows = "".join(f'<path d="M{x} 210 q40 -30 80 0 t80 0" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (-560, -200))
    return f'<g id="{p}">' + _box(p, bg + arrows + f'<g id="{p}-sf"><g transform="translate(-260 70)">{poses}</g></g>') + '</g>'


def _box(p, inner, x=-750, y=-410, w=1500, h=820):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><clipPath id="{p}-bx"><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="24"/></clipPath>'
            f'<g clip-path="url(#{p}-bx)">{inner}</g>')


def thumb_fish(p):
    """the thumbnail: the sandfish bursting nose up out of a dune, most of its body out, sand flying behind it; anchored on the dune's top"""
    inner = f'<g transform="translate(-30 -170) rotate(-34) translate(0 60)">{sandfish(p + "f")}</g>'
    dune = (f'<path d="M-900 6 C-500 -60 -200 -70 0 -60 C220 -70 520 -50 900 10 L900 500 L-900 500Z" fill="#eebf80"/>'
            f'<path d="M-900 6 C-500 -60 -200 -70 0 -60 C220 -70 520 -50 900 10" stroke="#fbdcaa" stroke-width="16" fill="none" stroke-linecap="round"/>')
    burst = f'<g transform="translate(-20 -70) scale(1.6)">{spray(p + "s")}</g>'
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-900" y="-1100" width="1800" height="1044"/></clipPath></defs>'
            f'{burst}<g clip-path="url(#{p}cl)">{inner}</g>{dune}<g transform="translate(-10 -56)">{_rim(p, "#eebf80")}</g></g>')
