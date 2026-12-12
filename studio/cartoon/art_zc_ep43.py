"""zc_ep43 "Whose Shell Is This? Guess With Milo": new props only (no rig, place or older prop is drawn differently).
The tortoise is art_za_ep38.tortoise (a prop: head, legs and tail pull in), the hermit crab art_za_ep13's rigs ("hermit_fit", "hermit_small",
"hermit_none") and its empty snail shells and big_shell_peek; places sandflat (art_za_ep23), shellbed (art_za_ep13), mossy (art_za_ep06).
  snail      a garden snail, side view, facing RIGHT; (0, 0) the ground under the middle of the shell. About 520 wide and 320 tall with the body out.
             Nested groups: -walk (move it along: x), -body (the soft foot, head and tentacles, drawn BEHIND the shell: scaleX .2 / scaleY .55
             about svgOrigin "-40 -60" tucks it into the shell), -tl (the two long tentacles with the eyes on their tips: scaleY .3 about
             svgOrigin "230 -110" pulls them in), -e1 / -e2 (art.eye: pupil and lid), -sh (the shell), -slime (a shiny trail behind it, opacity).
  bonecard   picture board, about 1300 x 760: the tortoise's shell drawn see-through, with the backbone (-spine) along the inside of the top and
             the ribs (-ribs) joined to the shell; anchored at the middle.
  nailcard   picture board, about 1300 x 700: one bumpy shell square (-sc) = a fingertip with its nail (-fn); anchored at the middle.
  growcard   picture board, about 1300 x 700: a little tortoise (-s), an arrow (-ar), a big tortoise (-b); anchored at the middle.
  spiralcard picture board, about 1300 x 700: a tiny snail shell (-s), an arrow (-ar), a big snail shell (-b) with a ring (-dot) round the
             middle of its spiral, where the baby shell is; anchored at the middle.
  shellcard  picture board, about 1300 x 700: a small shell (-s), an arrow (-ar), a big shell (-b); anchored at the middle.
  drops      three raindrops (-d0 -d1 -d2), about 260 wide, anchored at the middle drop's bottom.
"""
import art
import art_za_ep13 as A13
import art_za_ep38 as A38
from art import INK, eye

A13.SHELLS.setdefault("snail", ("#d9a45a", "#a86e2c", "#5a3a18"))      # a new colour key only: the older shells are unchanged
SK, SK_D, SK_L = "#cbb892", "#9c875e", "#e6d8b6"
SL = "#5a4630"


def _card(p, W, H, inner, bg="#fffaf0"):
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    return (f'<g id="{p}"><defs>{clip}</defs><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="{bg}"/>'
            f'<g clip-path="url(#{p}cl)">{inner}</g>'
            f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/></g>')


def _arrow(p, x, y, k=1.0):
    return (f'<g id="{p}" transform="translate({x} {y}) scale({k})"><path d="M-110 -26 L30 -26 L30 -70 L120 0 L30 70 L30 26 L-110 26Z" fill="#ff8a3d" '
            f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>')


# ------------------------------------------------------------------ the snail
def _snail_body(p):
    foot = (f'<path d="M-236 -6 C-250 -40 -200 -60 -120 -62 L170 -66 C200 -110 214 -132 250 -132 C292 -132 306 -96 300 -60 C296 -30 286 -4 250 0 L-210 0 '
            f'C-226 0 -234 -2 -236 -6Z" fill="{SK}" stroke="{SL}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-190 -20 C-80 -30 80 -30 230 -24" stroke="{SK_D}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M210 -116 C232 -126 262 -126 280 -110" stroke="{SK_L}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    tent = (f'<g id="{p}-tl">'
            f'<path d="M222 -120 C214 -170 204 -210 196 -248 M262 -122 C270 -168 282 -206 292 -240" stroke="{SL}" stroke-width="24" fill="none" stroke-linecap="round"/>'
            f'<path d="M222 -120 C214 -170 204 -210 196 -248 M262 -122 C270 -168 282 -206 292 -240" stroke="{SK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<circle cx="196" cy="-256" r="23" fill="{SL}"/>' + eye(p + "-e2", 196, -256, 17, iris="#3a2a14", lid=SK)
            + f'<circle cx="292" cy="-248" r="25" fill="{SL}"/>' + eye(p + "-e1", 292, -248, 19, iris="#3a2a14", lid=SK) + '</g>')
    low = (f'<path d="M290 -78 L322 -64 M286 -60 L318 -40" stroke="{SL}" stroke-width="16" stroke-linecap="round"/>'
           f'<path d="M290 -78 L322 -64 M286 -60 L318 -40" stroke="{SK}" stroke-width="7" stroke-linecap="round"/>')
    smile = f'<path d="M256 -50 q16 14 34 2" stroke="{SL}" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="236" cy="-70" rx="13" ry="8" fill="#f4b8a0" opacity=".8"/>'
    return f'<g id="{p}-body">{low}{foot}{tent}{smile}</g>'


def _snail(p):
    slime = f'<g id="{p}-slime" opacity="0"><path d="M-560 4 L-200 4" stroke="#bfe6ff" stroke-width="16" stroke-linecap="round" opacity=".8"/><path d="M-520 0 L-260 0" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>'
    shell = f'<g id="{p}-sh">{A13._shell("snail", 1.0, -20, -40, hole=False)}</g>'
    shadow = '<ellipse cx="20" cy="6" rx="250" ry="14" fill="#000" opacity=".13"/>'
    return f'<g id="{p}-walk">{slime}{shadow}{_snail_body(p)}{shell}</g>'


def snail(p):
    return f'<g id="{p}">{_snail(p)}</g>'


# ------------------------------------------------------------------ boards
def bonecard(p):
    W, H = 1300, 760
    dome = "M-470 230 C-480 -120 -240 -290 0 -290 C240 -290 480 -120 470 230Z"
    shell = (f'<path d="{dome}" fill="{A38.SHELL_L}" opacity=".55"/>'
             f'<path d="{dome}" fill="none" stroke="{A38.SCUTE}" stroke-width="22" stroke-linejoin="round"/>'
             f'<path d="M-470 230 L470 230" stroke="{A38.SHELL_D}" stroke-width="26"/>')
    spine = (f'<g id="{p}-spine"><path d="M-360 -40 C-200 -210 200 -210 360 -40" stroke="#fff" stroke-width="44" fill="none" stroke-linecap="round"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fff" stroke="#b9ad96" stroke-width="7"/>' for x, y in ((-300, -100), (-180, -168), (-60, -192), (60, -192), (180, -168), (300, -100)))
             + '</g>')
    ribs = (f'<g id="{p}-ribs">' + "".join(f'<path d="M{x0} {y0} Q{xm} {ym} {x1} {y1}" stroke="#fff" stroke-width="26" fill="none" stroke-linecap="round"/>'
                                        for x0, y0, xm, ym, x1, y1 in ((-180, -168, -330, -150, -420, 0), (-60, -192, -220, -90, -300, 180), (60, -192, 220, -90, 300, 180),
                                                                       (180, -168, 330, -150, 420, 0)))
            + '</g>')
    head = (f'<path d="M470 120 C560 90 600 100 620 140 C630 190 560 210 470 200Z" fill="{A38.SKIN}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="580" cy="138" r="11" fill="{INK}"/>'
            f'<path d="M-330 230 l-10 110 h70 l10 -110Z M260 230 l10 110 h70 l-10 -110Z" fill="{A38.SKIN}" stroke="{INK}" stroke-width="8"/>')
    inner = f'<rect x="-650" y="-380" width="1300" height="760" fill="#e8f6ff"/><g transform="translate(-40 -10) scale(.92)">{head}{shell}{ribs}{spine}</g>'
    return _card(p, W, H, inner)


def nailcard(p):
    W, H = 1300, 700
    sc = (f'<g id="{p}-sc" transform="translate(-340 0)">'
          f'<path d="M-200 0 L-100 -170 L100 -170 L200 0 L100 170 L-100 170Z" fill="{A38.SHELL_L}" stroke="{A38.SCUTE}" stroke-width="18" stroke-linejoin="round"/>'
          + "".join(f'<path d="M{-140 + k * 14} {-0 + k * 0} L{-70 + k * 7} {-120 + k * 12} L{70 - k * 7} {-120 + k * 12} L{140 - k * 14} 0 L{70 - k * 7} {120 - k * 12} L{-70 + k * 7} {120 - k * 12}Z" '
                    f'fill="none" stroke="{A38.SHELL_D}" stroke-width="8" opacity=".6"/>' for k in (0, 3, 6))
          + f'<path d="M-60 -130 C-10 -150 40 -146 70 -130" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".6"/></g>')
    eq = '<path d="M-60 -40 H60 M-60 40 H60" stroke="#ff8a3d" stroke-width="30" stroke-linecap="round"/>'
    fn = (f'<g id="{p}-fn" transform="translate(340 60)">'
          f'<path d="M-120 300 L-120 -120 C-120 -250 120 -250 120 -120 L120 300Z" fill="#f5c9a0" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
          f'<path d="M-80 -60 L-80 -150 C-80 -220 80 -220 80 -150 L80 -60 C40 -40 -40 -40 -80 -60Z" fill="#ffe8ee" stroke="#c9768a" stroke-width="10" stroke-linejoin="round"/>'
          f'<path d="M-50 -150 C-40 -190 10 -196 30 -180" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
          f'<path d="M-70 60 q70 24 140 0 M-70 120 q70 24 140 0" stroke="#d99a70" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    inner = f'<rect x="-650" y="-350" width="1300" height="700" fill="#fff4e0"/>{sc}{eq}{fn}'
    return _card(p, W, H, inner)


def growcard(p):
    W, H = 1300, 700
    s = f'<g id="{p}-s" transform="translate(-380 140) scale(.62)">{A38.tortoise(p + "s1")}</g>'
    b = f'<g id="{p}-b" transform="translate(300 220) scale(1.25)">{A38.tortoise(p + "b1")}</g>'
    ground = '<rect x="-650" y="200" width="1300" height="200" fill="#e9c27a"/><rect x="-650" y="-350" width="1300" height="550" fill="#dff3ff"/>'
    return _card(p, W, H, ground + s + _arrow(p + "-ar", -110, 40, .9) + b)


def spiralcard(p):
    W, H = 1300, 700
    s = f'<g id="{p}-s" transform="translate(-420 120)">{A13._shell("snail", .4, 0, 0, hole=False)}</g>'
    dot = '<circle cx="-216" cy="-266" r="40" fill="none" stroke="#ff4f8a" stroke-width="14" stroke-dasharray="18 12"/>'
    b = f'<g id="{p}-b" transform="translate(330 250) scale(1.35)">{A13._shell("snail", 1.0, 0, 0, hole=False)}<g id="{p}-dot" opacity="0">{dot}</g></g>'
    ground = '<rect x="-650" y="-350" width="1300" height="700" fill="#eaf8e6"/><rect x="-650" y="250" width="1300" height="160" fill="#9ad08a"/>'
    return _card(p, W, H, ground + s + _arrow(p + "-ar", -120, 20, .9) + b)


def shellcard(p):
    W, H = 1300, 700
    s = f'<g id="{p}-s" transform="translate(-380 150)">{A13._shell("blue", .5, 0, 0)}</g>'
    b = f'<g id="{p}-b" transform="translate(360 240) scale(1.2)">{A13._shell("gold", 1.0, 0, 0)}</g>'
    ground = '<rect x="-650" y="-350" width="1300" height="700" fill="#d8f2ff"/><rect x="-650" y="240" width="1300" height="160" fill="#f1d9a0"/>'
    return _card(p, W, H, ground + s + _arrow(p + "-ar", -100, 20, .9) + b)


def drops(p):
    d = lambda k, x, y: (f'<g id="{p}-d{k}"><path d="M{x} {y - 110} C{x + 20} {y - 70} {x + 46} {y - 40} {x + 46} {y - 14} C{x + 46} {y + 14} {x + 24} {y + 30} {x} {y + 30} '
                         f'C{x - 24} {y + 30} {x - 46} {y + 14} {x - 46} {y - 14} C{x - 46} {y - 40} {x - 20} {y - 70} {x} {y - 110}Z" fill="#7fd0ff" stroke="#2a78b8" stroke-width="8"/>'
                         f'<path d="M{x - 18} {y - 20} q2 -24 16 -40" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}">{d(0, -130, -60)}{d(1, 0, -30)}{d(2, 130, -60)}</g>'


def gold_peek(p):
    """The hermit crab's own golden shell (art_za_ep13 "hermit_fit": _shell("gold", 1.0) at crab-local (30, -6)) with only its two eyes looking out
    of the opening (-eyes): the second clue. Place it at the crab's x + 30 s, y - 6 s, scale s, and it sits exactly on the crab's shell."""
    c = A13.CRAB; ln = c["line"]
    eyes = ('<g id="%s-eyes">' % p + '<circle cx="-2" cy="-112" r="19" fill="%s"/>' % ln + eye(p + "-e2", -2, -112, 14, lid=c["fill"])
            + '<circle cx="36" cy="-108" r="21" fill="%s"/>' % ln + eye(p + "-e1", 36, -108, 16, lid=c["fill"]) + '</g>')
    return '<g id="%s">%s%s</g>' % (p, A13._shell("gold", 1.0), eyes)
