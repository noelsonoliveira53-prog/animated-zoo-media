"""Pictures for za_ep49 "Who Climbs Out of the Sea with Long Tusks?" (Arctic week, Dec 11 2026). New props only: no character, place or older
prop is drawn differently (Poppy is art2 "bear" / art_za_ep10 "bear_belly", the ice edge is art_za_ep34's "iceedge" / "iceedge_eve", the ice
wall and the icicles and the floating stick are art_za_ep42's, the snowy shore is art2 "arctic", water_front and splash are art_zc_ep13's).

The walrus is drawn from what was read on Dec 11 2026 (quotes in episodes/za_ep49.py): "wrinkled, pink-brown skin" (PBS Nature), "wrinkled brown
and pink hides ... long white tusks, grizzly whiskers" (National Geographic), "long, coarse whiskers" (National Geographic Kids), "about 400 to
700 vibrissae on its snout" (SeaWorld: drawn as a whisker pad with many dots and short bristles). The eye, the smile, the flipper shapes and the
wrinkle lines are cartoon parts, not read today.

Props (each anchored as written; props are drawn IN FRONT of the actors, in the order they are listed):
  walrus(p)     the whole walrus lying on the ice, side view, facing LEFT, about 760 long and 420 tall with the tusks; anchored at the middle of
                its belly on the ground. Parts: -in (the whole animal, for a slide or a hop), -head (head, whisker pad and tusks; turns round the
                neck), -tusks, -whisk (the bristles, for a wiggle), -flip (front flipper).
  walup(p)      the walrus coming up from behind the edge of the ice: everything below y 0 is cut off (y 0 = the top of the ice lip). -in is the
                part that rises and sinks (GSAP y: 0 = head, whiskers and tusks up over the lip, UP_GONE = all down out of sight). Anchored on
                the top of the lip, under the walrus's chin.
  icelip(p)     the raised edge of the ice: a thick snowy lip, 560 wide and LIP_H tall; anchored at the middle of its bottom.
  hooks(p)      two long white tusks hooked over the top of the ice lip, their roots hidden behind it (the hook picture); -in slides them back
                over the lip; anchored on the top of the lip.
  feather(p)    a white feather, about 240 long, anchored at its middle.
  pullboard(p)  fact card: the sea, the edge of the ice, a walrus half out of the water with its tusks dug into the ice, an up arrow (-wal, -arrow);
                1000 x 620, anchored at its middle.
  whiskboard(p) fact card: the walrus's face big (-whisk wiggles) over the sea floor, three clams in the sand (-c0..-c2); 1000 x 620.
  twoboard(p)   fact card: two walruses side by side, a bigger one and a smaller one, both with tusks (-a, -b); 1000 x 620.
  hooks_thumb(p)  the thumbnail picture: the hooked tusks big over the snowy lip, with bubbles.
"""
import math

INK = "#5b3626"
SKIN, SHADE, PAD = "#c98d6e", "#ad6f52", "#efc2a6"
TUSK, TUSK_L = "#fffbf0", "#a8946a"
LIP_H = 230
UP_GONE = 520


def _tapered(pts, w0, w1=4):
    """A filled tusk along the polyline pts, w0 wide at the first point narrowing to w1 at the last."""
    n = len(pts); L, R = [], []
    for k, (x, y) in enumerate(pts):
        a = pts[min(k + 1, n - 1)]; b = pts[max(k - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d; w = (w0 + (w1 - w0) * k / (n - 1)) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    tip = pts[-1]
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in L) + f" Q{tip[0]:.0f} {tip[1]:.0f} " + " L".join(f"{x:.0f} {y:.0f}" for x, y in reversed(R)) + "Z"


def _curve(p0, p1, p2, n=14):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (k / (n - 1) for k in range(n))]


def _tusk(p0, p1, p2, w0=34, lw=7):
    return f'<path d="{_tapered(_curve(p0, p1, p2), w0, max(4, w0 * .22))}" fill="{TUSK}" stroke="{TUSK_L}" stroke-width="{lw}" stroke-linejoin="round"/>'


def _head(p, lw=10, tusks=True):
    """the head facing left; the neck at (0, 0); the whisker pad round (-150, 20); the tusks hang down from under the pad."""
    head = f'<path d="M70 -60 C60 -150 -60 -175 -170 -130 C-230 -90 -245 10 -200 80 C-150 130 -20 120 60 60 C80 30 80 -20 70 -60Z" fill="{SKIN}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
    tk = (f'<g id="{p}-tusks">{_tusk((-176, 70), (-190, 160), (-170, 250), 36)}{_tusk((-112, 76), (-122, 166), (-100, 256), 36)}</g>') if tusks else ""
    pad = (f'<ellipse cx="-180" cy="30" rx="62" ry="52" fill="{PAD}" stroke="{INK}" stroke-width="{lw - 2}"/>'
           f'<ellipse cx="-112" cy="36" rx="62" ry="52" fill="{PAD}" stroke="{INK}" stroke-width="{lw - 2}"/>'
           f'<ellipse cx="-146" cy="10" rx="24" ry="14" fill="#6b3f2c"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}"/>' for x, y in
                   ((-206, 22), (-190, 40), (-170, 26), (-200, 56), (-176, 60), (-150, 48), (-124, 30), (-104, 46), (-86, 30), (-120, 58), (-96, 64), (-140, 66)))
    wh = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#fff3e6" stroke-width="5" stroke-linecap="round"/>' for x, y, dx, dy in
                 ((-236, 26, -40, -6), (-238, 44, -42, 8), (-232, 62, -36, 22), (-58, 30, 40, -6), (-56, 48, 42, 8), (-62, 64, 36, 22)))
    eye = (f'<circle cx="-110" cy="-62" r="15" fill="#2a1a12"/><circle cx="-115" cy="-67" r="5" fill="#fff"/>'
           f'<path d="M-138 -90 q24 -12 46 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-60" cy="2" rx="22" ry="12" fill="#ff9db0" opacity=".5"/>')
    return f'<g id="{p}-head">{tk}{head}{eye}{pad}{dots}<g id="{p}-whisk">{wh}</g></g>'


def _face(p, lw=10):
    """the parts of the head that sit over the body's front edge (drawn again on top so the body's outline does not cut them): the face only"""
    return ""


def _walrus(p, lw=10):
    body = ("M-250 -250 C-150 -330 60 -330 200 -250 C300 -190 360 -110 372 -30 C376 -6 364 0 340 0 L-230 0 C-300 0 -320 -60 -300 -140 C-290 -190 -276 -230 -250 -250Z")
    wr = "".join(f'<path d="M{x} {y} q30 -14 60 0" stroke="{SHADE}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in
                 ((-120, -220), (0, -250), (120, -210), (-40, -150), (90, -120), (200, -150), (-150, -100)))
    flip = f'<path id="{p}-flip" d="M-150 -40 C-200 -20 -240 0 -250 6 C-190 14 -120 10 -90 -6 Z" fill="{SHADE}" stroke="{INK}" stroke-width="{lw - 2}" stroke-linejoin="round"/>'
    back = f'<path d="M330 -20 C380 -40 430 -36 452 -10 C420 6 380 8 340 4Z" fill="{SHADE}" stroke="{INK}" stroke-width="{lw - 2}" stroke-linejoin="round"/>'
    return (f'{back}<g transform="translate(-220 -250)">{_head(p, lw)}</g><path d="{body}" fill="{SKIN}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>{wr}{flip}'
            f'<g transform="translate(-220 -250)">{_face(p, lw)}</g>')


def walrus(p, look=0):
    return f'<g id="{p}"><g id="{p}-in"><g transform="rotate({look} -220 -250)">{_walrus(p)}</g></g></g>'


def walup(p):
    """the walrus rising behind the ice lip, head up (turned 35 degrees), its tusk tips just over the lip top when -in is at 0: everything below
    y 0 (the lip top) is cut off. The head stands about 340 over the lip; the back shows to the right of the head."""
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-1400" y="-1600" width="2800" height="1600"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in"><g id="{p}-bob"><g transform="translate(290 170) rotate(35)">{_walrus(p)}</g></g></g></g></g>')


def icelip(p, w=560):
    h = LIP_H
    return (f'<g id="{p}"><path d="M{-w / 2} 0 L{-w / 2 + 10} {-h + 50} C{-w / 2 + 30} {-h} {-w / 4} {-h - 10} 0 {-h + 4} C{w / 4} {-h - 12} {w / 2 - 20} {-h + 6} {w / 2 - 6} {-h + 60} L{w / 2} 0Z" '
            f'fill="#ffffff" stroke="#9cc9ea" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{-w / 2 + 40} {-h * .45:.0f} L{-w / 6:.0f} {-h * .5:.0f} M{w / 8:.0f} {-h * .3:.0f} L{w / 2 - 50} {-h * .36:.0f}" stroke="#d6ecfb" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{-w / 2 + 30} -30 L{w / 2 - 30} -30" stroke="#d6ecfb" stroke-width="10" stroke-linecap="round"/></g>')


def hooks(p, s=1.0):
    """two tusks whose roots are behind the lip top (y 0): they come up out of sight, curve over the top and point down the front."""
    t = (_tusk((-60, -6), (-100, -8), (-104, 210), 64, 9) + _tusk((80, -8), (40, -10), (38, 216), 64, 9))
    return f'<g id="{p}"><g id="{p}-in">{t}</g></g>'


def feather(p):
    spine = '<path d="M-120 40 C-40 10 40 -20 120 -40" stroke="#c9d6e2" stroke-width="7" fill="none" stroke-linecap="round"/>'
    vane = ('<path d="M-100 34 C-60 -30 40 -70 120 -40 C60 -10 0 40 -100 34Z" fill="#ffffff" stroke="#b7c7d6" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-100 34 C-40 60 60 30 120 -40" fill="#f2f7fb" stroke="#b7c7d6" stroke-width="6" stroke-linejoin="round"/>')
    return f'<g id="{p}">{vane}{spine}</g>'


def _card(p, inner, w=1000, h=620, edge="#7fb0d6"):
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)">{inner}</g><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36" fill="none" stroke="{edge}" stroke-width="14"/></g>')


def _arrow(p, x, y, h=200, col="#ff8c2a"):
    return (f'<g id="{p}"><path d="M{x} {y + h / 2} L{x} {y - h / 2 + 40}" stroke="{col}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M{x - 52} {y - h / 2 + 56} L{x} {y - h / 2} L{x + 52} {y - h / 2 + 56}Z" fill="{col}" stroke="{col}" stroke-width="12" stroke-linejoin="round"/></g>')


def pullboard(p):
    sky = '<rect x="-520" y="-330" width="1040" height="700" fill="#d8f0ff"/>'
    sea = '<rect x="-520" y="40" width="1040" height="320" fill="#4aa0d8"/><rect x="-520" y="40" width="1040" height="40" fill="#6fbfe8"/>'
    ice = '<path d="M60 -20 L520 -20 L520 360 L80 360 Z" fill="#ffffff" stroke="#9cc9ea" stroke-width="10"/><path d="M60 -20 L520 -20 L520 10 L70 10Z" fill="#eef8ff"/>'
    wal = f'<g id="{p}-wal"><g transform="translate(-80 230) rotate(-24) scale(.62) scale(-1 1)">{_walrus(p + "w")}</g></g>'
    front = '<path d="M-520 120 q60 -18 120 0 q60 18 120 0 q60 -18 120 0 q60 18 120 0 q60 -18 100 0 L60 360 L-520 360Z" fill="#3f94cf" opacity=".85"/>'
    return _card(p, sky + sea + ice + wal + front + _arrow(p + "-arrow", -330, -130, 220))


def whiskboard(p):
    sea = '<rect x="-520" y="-330" width="1040" height="700" fill="#5fb0e0"/><rect x="-520" y="160" width="1040" height="200" fill="#e8d3a6"/>'
    clams = "".join(f'<g id="{p}-c{k}" transform="translate({x} {y})"><path d="M-42 0 C-40 -44 40 -44 42 0 Z" fill="#f4e2c8" stroke="#8a6a4a" stroke-width="6"/>'
                    f'<path d="M-20 -6 L-22 -28 M0 -6 L0 -34 M20 -6 L22 -28" stroke="#c9ac84" stroke-width="5"/></g>'
                    for k, (x, y) in enumerate(((-330, 230), (20, 250), (330, 228))))
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffffff" stroke-width="5" opacity=".8"/>' for x, y, r in ((-420, -200, 14), (-380, -250, 9), (400, -220, 12)))
    face = f'<g transform="translate(150 -40) scale(1.05) rotate(10)">{_head(p)}</g>'
    return _card(p, sea + clams + bub + face)


def twoboard(p):
    sky = '<rect x="-520" y="-330" width="1040" height="700" fill="#e3f4ff"/><path d="M-520 200 C-200 180 200 190 520 200 L520 360 L-520 360Z" fill="#ffffff" stroke="#b9d6ef" stroke-width="6"/>'
    a = f'<g id="{p}-a"><g transform="translate(-210 214) scale(.5)">{_walrus(p + "a")}</g></g>'
    b = f'<g id="{p}-b"><g transform="translate(260 214) scale(.42)">{_walrus(p + "b")}</g></g>'
    return _card(p, sky + a + b)


def hooks_thumb(p):
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#7cc4ff" stroke-width="6"/>' for x, y, r in ((-250, -60, 16), (-210, -120, 10), (240, -90, 14), (200, -150, 9)))
    return f'<g id="{p}"><g transform="scale(1.35)">{icelip(p + "l", 640)}<g transform="translate(0 {-LIP_H})">{hooks(p + "h")}</g></g>{bub}</g>'
