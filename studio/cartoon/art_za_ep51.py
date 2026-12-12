"""Pictures for za_ep51 "Who Is Digging in the Snow?" (Arctic week, Dec 12 2026). New props only: no character, place or older prop is drawn
differently (Poppy is art2 "bear" / art_za_ep10 "bear_belly", the snowy shore is art2 "arctic", the ice edge is art_za_ep34's "iceedge" /
"iceedge_eve", the ice wall is art_za_ep42's "icewall", water_front is art_zc_ep13's).

The Arctic hare is drawn from what was read on Dec 12 2026 (quotes in episodes/za_ep51.py): "In winter, they sport a brilliant white coat"
(National Geographic); "During the winter season, their coat is long, thick, soft and white and their ears are black-tipped." and "large,
heavily padded feet with strong front and hind claws" (Animal Diversity Web); "long claws, especially on its hind legs" (NatureWorks). The
willow sprig is what it digs up: "Willow constitutes 95% of their diet in every season." (Animal Diversity Web). The eye, the smile, the pink
inside the ears and the round shapes are cartoon parts, not read today.

Props (each anchored as written; props are drawn IN FRONT of the actors, in the order they are listed):
  hare(p, look)   the Arctic hare sitting up, side view, facing LEFT, about 330 wide and 470 tall (ears up); anchored at the middle of its feet on
                  the ground. Parts: -in (the whole hare, for a hop), -ears (wiggle, pivot round the top of the head), -head (turns round the neck),
                  -paw (front paws with claws, for digging: rotate round the shoulder), -nose (twitch).
  harup(p)        the hare behind the snow bank: everything below y 0 (the bank top) is cut off. -in rises and sinks (GSAP y: 0 = ears, head and
                  shoulders over the bank, UP_GONE = all down out of sight); -ears wiggle. Anchored on the bank top.
  bank(p)         a soft round snow bank, 640 wide and BANK_H tall, anchored at the middle of its bottom.
  puffs(p)        a burst of snow flying up (five round puffs, -a..-e), anchored at its bottom middle; GSAP moves each.
  hole(p)         a little dug hole in the snow with a heap of dug snow beside it, about 200 wide; anchored at its middle.
  snowball(p)     a round snowball, 120 wide, anchored at its bottom; track(p): the long line a rolling snowball leaves, 700 long, anchored at
                  its left end (-in is the line, drawn by scaleX from the left).
  wind(p)         three swirly wind lines with snow bits (-in), 700 wide; anchored at its middle.
  flakes(p)       six snowflakes (-0..-5) spread over 900 x 500; anchored at the middle.
  sprig(p)        a little willow sprig: a brown twig with small green leaves, about 120 tall; anchored at its bottom.
  digboard(p)     fact card: snow cut open: the hare digging on top (-paw, -puff), a willow plant under the snow (-plant), a down arrow (-arrow).
  coatboard(p)    fact card: a snowy hill, the white hare in its winter coat (-hare), falling snowflakes (-f).
  hopboard(p)     fact card: the hare in the air on a dotted hop arc (-hare), its back-foot prints in the snow (-prints).
  hare_thumb(p)   the thumbnail picture: the hare digging on the bank with snow flying up.
"""
import math

INK = "#5f7591"                 # the outline: a soft blue-grey, so the white hare reads on white snow
FUR, SHADE, PINK, TIP = "#ffffff", "#e3ecf6", "#ffc4d2", "#2d2f3a"
SNOW, SNOW_L = "#ffffff", "#9cc9ea"
BANK_H = 210
UP_GONE = 560


def _claws(x, y, lw=5):
    return "".join(f'<path d="M{x + dx} {y} l{-10} {14}" stroke="{TIP}" stroke-width="{lw}" stroke-linecap="round"/>' for dx in (-12, 0, 12))


def _ears(p, lw=9):
    def ear(rot, dx):
        return (f'<g transform="translate({dx} 0) rotate({rot})">'
                f'<path d="M-30 0 C-46 -90 -40 -190 -8 -236 C14 -250 30 -236 34 -200 C42 -120 30 -50 26 0Z" fill="{FUR}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
                f'<path d="M-14 -20 C-24 -90 -20 -170 -2 -206 C10 -214 18 -200 18 -176 C20 -110 14 -60 12 -20Z" fill="{PINK}" opacity=".85"/>'
                f'<path d="M-12 -214 C-6 -246 26 -248 32 -206 C30 -196 20 -192 10 -196 C2 -200 -8 -204 -12 -214Z" fill="{TIP}" stroke="{TIP}" stroke-width="4" stroke-linejoin="round"/></g>')
    return f'<g id="{p}-ears">{ear(14, 26)}{ear(-6, -18)}</g>'


def _head(p, lw=9):
    """the head facing left, round its neck at (0, 0): ears on top, the nose at about (-118, 4)"""
    head = f'<path d="M48 -10 C56 -70 10 -112 -50 -108 C-110 -104 -140 -56 -132 -6 C-124 40 -70 66 -16 60 C30 56 44 26 48 -10Z" fill="{FUR}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
    eye = (f'<ellipse cx="-62" cy="-36" rx="15" ry="18" fill="#2a2633"/><circle cx="-67" cy="-42" r="6" fill="#fff"/><circle cx="-56" cy="-30" r="2.5" fill="#fff"/>'
           f'<path d="M-82 -62 q18 -10 36 -2" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    cheek = '<ellipse cx="-34" cy="8" rx="20" ry="11" fill="#ffb3c4" opacity=".55"/>'
    nose = (f'<g id="{p}-nose"><path d="M-136 -6 C-130 -16 -118 -14 -116 -6 C-118 2 -128 6 -136 -6Z" fill="#f48aa4" stroke="{INK}" stroke-width="4"/></g>'
            f'<path d="M-124 4 C-120 16 -108 18 -100 10 M-124 4 C-128 16 -138 18 -142 12" stroke="{INK}" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    wh = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".7"/>' for x, y, dx, dy in
                 ((-112, 8, -54, -8), (-110, 14, -54, 8), (-104, 18, -46, 20)))
    return f'<g id="{p}-head"><g transform="translate(-20 -88)">{_ears(p, lw)}</g>{head}{eye}{cheek}{nose}{wh}</g>'


def _hare(p, lw=9):
    """sitting up, facing left; feet on the ground at y 0; the neck at (-40, -250)"""
    tail = f'<circle cx="150" cy="-104" r="30" fill="{FUR}" stroke="{INK}" stroke-width="{lw}"/>'
    body = f'<path d="M-90 -200 C-110 -270 -20 -300 60 -270 C150 -236 176 -150 160 -70 C150 -24 110 -4 50 -4 L-60 -4 C-110 -4 -120 -60 -110 -120 C-104 -160 -96 -180 -90 -200Z" fill="{FUR}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
    haunch = f'<path d="M40 -170 C110 -170 150 -110 136 -50 C120 -10 40 -6 10 -30" fill="{SHADE}" stroke="{INK}" stroke-width="{lw - 3}" stroke-linecap="round"/>'
    fur = "".join(f'<path d="M{x} {y} q12 8 24 0" stroke="#c9d8e8" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((-40, -200), (10, -230), (70, -210), (-60, -140)))
    foot = (f'<path d="M-30 -4 C-30 -40 140 -44 150 -14 C156 6 120 10 60 10 L-10 10 C-36 10 -40 4 -30 -4Z" fill="{FUR}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
            + _claws(-28, -6, 5))
    paw = (f'<g id="{p}-paw"><path d="M-62 -150 C-104 -130 -112 -60 -104 -14 C-100 8 -56 10 -50 -8 C-44 -40 -40 -100 -34 -140Z" fill="{SHADE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
           f'<path d="M-96 -12 C-90 -2 -66 -2 -58 -10" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
           + _claws(-88, -2, 5) + '</g>')
    return f'{tail}{body}{haunch}{fur}{foot}{paw}<g transform="translate(-40 -250)">{_head(p, lw)}</g>'


def hare(p, look=0):
    return f'<g id="{p}"><g id="{p}-in"><g transform="rotate({look} -40 -250)">{_hare(p)}</g></g></g>'


def harup(p):
    """the hare behind the bank: at -in y 0 its ears, head and shoulders stand over the bank top (y 0); everything below y 0 is cut off"""
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-1400" y="-1600" width="2800" height="1600"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in"><g transform="translate(20 170)">{_hare(p)}</g></g></g></g>')


def bank(p, w=640):
    h = BANK_H
    return (f'<g id="{p}"><path d="M{-w / 2} 0 C{-w / 2 + 20} {-h * .7:.0f} {-w / 4:.0f} {-h} 0 {-h} C{w / 4:.0f} {-h} {w / 2 - 20} {-h * .7:.0f} {w / 2} 0Z" '
            f'fill="{SNOW}" stroke="{SNOW_L}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{-w / 3:.0f} {-h * .42:.0f} q{w / 8:.0f} -22 {w / 4:.0f} 0 M{w / 10:.0f} {-h * .6:.0f} q{w / 10:.0f} -18 {w / 5:.0f} 0" stroke="#d6ecfb" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def puffs(p):
    pts = ((-60, -30, 44), (10, -60, 54), (70, -26, 40), (-20, -100, 36), (50, -110, 30))
    return f'<g id="{p}">' + "".join(f'<g id="{p}-{"abcde"[k]}"><circle cx="{x}" cy="{y}" r="{r}" fill="{SNOW}" stroke="#b9d6ef" stroke-width="6"/></g>' for k, (x, y, r) in enumerate(pts)) + '</g>'


def hole(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="90" ry="30" fill="#8fb6dc" stroke="{SNOW_L}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="6" rx="62" ry="18" fill="#6c97c4"/>'
            f'<path d="M80 -6 C90 -50 160 -54 170 -6 Z" fill="{SNOW}" stroke="#b9d6ef" stroke-width="7" stroke-linejoin="round"/></g>')


def snowball(p):
    return (f'<g id="{p}"><circle cx="0" cy="-60" r="60" fill="{SNOW}" stroke="{SNOW_L}" stroke-width="9"/>'
            f'<path d="M-30 -90 q14 -14 34 -12" stroke="#d6ecfb" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M-36 -30 q30 18 66 2" stroke="#d6ecfb" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def track(p, L=700, ang=0):
    dx, dy = L * math.cos(math.radians(ang)), L * math.sin(math.radians(ang))
    return (f'<g id="{p}"><g id="{p}-in"><path d="M0 0 L{dx:.0f} {dy:.0f}" stroke="#b9d6ef" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M0 0 L{dx:.0f} {dy:.0f}" stroke="#dcecfa" stroke-width="12" stroke-linecap="round"/></g></g>')


def wind(p):
    lines = "".join(f'<path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#8fbde3" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>'
                    for x, y in ((-350, -90), (-300, 20), (-380, 120)))
    bits = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#b9d6ef" stroke-width="4"/>' for x, y, r in ((-200, -40, 12), (40, 70, 10), (200, -120, 9), (-80, 160, 11), (260, 40, 8)))
    return f'<g id="{p}"><g id="{p}-in"><g opacity=".9">{lines}</g>{bits}</g></g>'


def _flake(r=34, col="#ffffff", line="#8fbde3"):
    arms = "".join(f'<path d="M0 0 L{r * math.cos(a):.0f} {r * math.sin(a):.0f}" stroke="{line}" stroke-width="13" stroke-linecap="round"/>' for a in (k * math.pi / 3 for k in range(6)))
    arms2 = "".join(f'<path d="M0 0 L{r * math.cos(a):.0f} {r * math.sin(a):.0f}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>' for a in (k * math.pi / 3 for k in range(6)))
    return arms + arms2


def flakes(p):
    pts = ((-380, -180), (-150, -60), (60, -200), (260, -90), (420, -210), (-300, 60))
    return f'<g id="{p}">' + "".join(f'<g id="{p}-{k}"><g transform="translate({x} {y})">{_flake()}</g></g>' for k, (x, y) in enumerate(pts)) + '</g>'


def sprig(p, s=1.0):
    leaves = "".join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 C10 -16 34 -16 40 0 C34 14 10 14 0 0Z" fill="#7cc66b" stroke="#3f7d3a" stroke-width="4"/></g>'
                     for x, y, r in ((0, -40, -30), (0, -70, -150), (2, -96, -40), (-2, -116, -140), (0, -130, -80)))
    return f'<g id="{p}"><g transform="scale({s})"><path d="M0 0 C-4 -40 6 -80 0 -132" stroke="#8a5a36" stroke-width="9" fill="none" stroke-linecap="round"/>{leaves}</g></g>'


def _card(p, inner, w=1000, h=620, edge="#7fb0d6"):
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)">{inner}</g><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36" fill="none" stroke="{edge}" stroke-width="14"/></g>')


def _arrow(p, x, y, h=200, col="#ff8c2a", down=True):
    if down:
        return (f'<g id="{p}"><path d="M{x} {y - h / 2} L{x} {y + h / 2 - 40}" stroke="{col}" stroke-width="26" stroke-linecap="round"/>'
                f'<path d="M{x - 52} {y + h / 2 - 56} L{x} {y + h / 2} L{x + 52} {y + h / 2 - 56}Z" fill="{col}" stroke="{col}" stroke-width="12" stroke-linejoin="round"/></g>')
    return ""


def digboard(p):
    sky = '<rect x="-520" y="-330" width="1040" height="700" fill="#d8f0ff"/>'
    snow = '<path d="M-520 -40 C-200 -60 200 -50 520 -40 L520 360 L-520 360Z" fill="#ffffff" stroke="#9cc9ea" stroke-width="10"/>'
    cut = '<path d="M-60 -44 C-20 40 120 60 200 -40 Z" fill="#cfe4f7" stroke="#9cc9ea" stroke-width="8"/>'          # the dug hole, cut open
    ground = '<rect x="-520" y="230" width="1040" height="140" fill="#a7835c"/><path d="M-520 230 L520 230" stroke="#7d5f40" stroke-width="10"/>'
    plant = f'<g id="{p}-plant"><g transform="translate(70 236)">{sprig(p + "s", 1.25)}</g></g>'
    h = f'<g transform="translate(-200 -36) scale(.7)">{_hare(p)}</g>'
    pf = f'<g id="{p}-puff"><g transform="translate(40 -60) scale(.8)">{puffs(p + "pf")}</g></g>'
    return _card(p, sky + snow + ground + cut + plant + h + pf + _arrow(p + "-arrow", 330, 60, 240))


def coatboard(p):
    sky = '<rect x="-520" y="-330" width="1040" height="700" fill="#cfe8fb"/>'
    hill = '<path d="M-520 120 C-240 20 160 30 520 110 L520 360 L-520 360Z" fill="#ffffff" stroke="#9cc9ea" stroke-width="10"/>'
    h = f'<g id="{p}-hare"><g transform="translate(0 210) scale(.78)">{_hare(p)}</g></g>'
    fl = f'<g id="{p}-f"><g transform="scale(.8)">{flakes(p + "fl")}</g></g>'
    return _card(p, sky + hill + fl + h)


def hopboard(p):
    sky = '<rect x="-520" y="-330" width="1040" height="700" fill="#e3f4ff"/><path d="M-520 200 C-200 180 200 190 520 200 L520 360 L-520 360Z" fill="#ffffff" stroke="#b9d6ef" stroke-width="6"/>'
    arc = '<path d="M-400 220 C-280 -160 140 -160 300 220" stroke="#ff8c2a" stroke-width="10" fill="none" stroke-dasharray="4 26" stroke-linecap="round"/>'
    prints = f'<g id="{p}-prints">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="42" ry="14" fill="#b9d6ef"/>' for x, y in ((-420, 250), (-370, 262), (320, 250), (370, 262))) + '</g>'
    h = f'<g id="{p}-hare"><g transform="translate(-40 60) rotate(-18) scale(.6)">{_hare(p)}</g></g>'
    return _card(p, sky + arc + prints + h)


def hare_thumb(p):
    return (f'<g id="{p}">{bank(p + "b", 900)}<g transform="translate(-60 {-BANK_H + 30}) scale(1.25)">{_hare(p + "h")}</g>'
            f'<g transform="translate(-300 {-BANK_H - 20}) scale(1.4)">{puffs(p + "pf")}</g></g>')
