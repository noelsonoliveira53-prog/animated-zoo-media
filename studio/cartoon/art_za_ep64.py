"""Pictures for za_ep64 "Who Wears a Mask in the Night Forest?" (Night forest week, Dec 18 2026). New props only: no character, place or older
prop is drawn differently (Hazel is art2's "hedgehog", the night places are art_za_ep17's "logglade" / "leafwood", art_za_ep44's "glidewood",
art_za_ep29's "moonpond" and art2's "nightforest", used as they are).

The raccoon is drawn from what was read on Dec 18 2026 (quotes in episodes/za_ep64.py): a black mask of fur across the eyes (PBS, BioKIDS,
ADW, Missouri MDC, SUNY ESF), a bushy tail with dark rings (PBS 5-8, ESF 5-7: it has 6), front paws like slender little hands with five long
toes (PBS, BioKIDS, ADW, Will County), tracks that look like small hands (Missouri MDC, Iowa DNR, MSU Extension). The grey colour, pink
cheeks and smile are a cartoon.

Props (drawn IN FRONT of the actors, in the order they are listed; anchors as written):
  raccoon(p, left=False)  the raccoon on all fours, side view, facing RIGHT (left=True: facing left). Feet on y 0, about 640 wide and 400 tall
                at scale 1 (head top about y -400 at x +190, tail tip about x -400). Parts: -b (bob), -head (rotate round (150 -220)), -lids
                (opacity 1 = eyes shut), -tail (swish: rotate round (-210 -190)), -fl -fr -bl -br (legs: rotate round their tops for a walk).
  raccoon_sit(p) the raccoon sitting up on its back legs, front view, at the water's edge. Feet on y 0, about 300 wide and 480 tall (head top
                y -480). Parts: -b, -head (tilt round (0 -330)), -lids, -tail (round (110 -40)), -al / -ar (the arms, rotate round the shoulders
                (-70 -250) / (70 -250): + 0 = paws in front of the tummy at about y -110; -ar rotation 40 / -al -40 = paws reach down and forward
                to about y +10, into the water), -acorn (an acorn held in both paws, hidden until shown).
  rprint(p)     one raccoon front print: a palm pad and five long thin toes, like a small hand. About 90 wide, 110 tall, anchored at the palm.
  trail(p, n=5, step=170, ang=0)  n prints in a line along x (left and right paws side by side, a little apart), -t0..-t<n-1> (fade in one
                after another). Anchored at the first print.
  hzprint(p)    Hazel's own little print (a round pad, five tiny toes), about 50 wide. birdprint(p): three thin toes forward, one back (Milo).
  logbasket(p, open=True)  Hazel's hollow log with her pinecone basket in front of it: the lid (-lid) lying open on the ground, pinecones
                (-pc0..-pc3) rolled out on the grass. open=False: the lid on the basket, the pinecones inside. About 900 wide, anchored at the
                middle bottom of the log. flip=True: mirrored (the basket on the LEFT of the log; tweens on -lid / -pc<k> stay in the drawing's own x).
  tailpeek(p, left=False)  only the ringed tail, sticking out sideways from behind a trunk, its base at (0, 0), pointing RIGHT (left=True:
                LEFT). -tail: tween scaleX to 0 (transformOrigin "0% 50%" / "100% 50%") = it slips back round the tree.
  acorn(p)      one acorn, about 40 wide.
  thumb_peek(p) the thumbnail: a tree trunk with the raccoon's masked face and one hand peeking round it, under the moon. Anchored at the
                face's middle; about 900 x 1000.
"""
import art
from art import INK

FUR, FUR_D, FUR_L, MASK, FACE = "#8f93a3", "#6f7385", "#c6c9d4", "#2b2d38", "#f4f4f7"
PINK = "#f2a7b8"
PRINT = "#3b4a5e"


def _sh(shape, fill, w=8, extra=""):
    """a shape with a dark outline under it (the same way the rigs are drawn)"""
    return f'<g fill="{INK}" stroke="{INK}" stroke-width="{w * 2}" stroke-linejoin="round">{shape}</g><g fill="{fill}" {extra}>{shape}</g>'


def _ringtail(pid, pts, r0=44, r1=24):
    """a bushy tail along points from base to tip: fur and dark rings one after another, tip dark"""
    n = len(pts); out = ""
    for k in range(n - 1, -1, -1):                      # tip first, base drawn last (on top)
        x, y = pts[k]; r = r0 + (r1 - r0) * k / (n - 1)
        out += f'<circle cx="{x}" cy="{y}" r="{r + 7:.0f}" fill="{INK}"/>'
    for k in range(n - 1, -1, -1):
        x, y = pts[k]; r = r0 + (r1 - r0) * k / (n - 1)
        col = MASK if (k % 2 == 1 or k == n - 1) else FUR
        out += f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="{col}"/>'
    return f'<g id="{pid}">{out}</g>'


def _face(pid, cx, cy, s=1.0, side=False):
    """the masked face. side=True: three-quarter view facing right (snout to the right)."""
    S = lambda v: v * s
    if side:
        ears = "".join(f'<path d="M{cx + S(dx) - S(30)} {cy - S(60)} L{cx + S(dx)} {cy - S(120)} L{cx + S(dx) + S(30)} {cy - S(60)}Z" fill="{FUR}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
                       f'<path d="M{cx + S(dx) - S(14)} {cy - S(68)} L{cx + S(dx)} {cy - S(100)} L{cx + S(dx) + S(14)} {cy - S(68)}Z" fill="{FACE}"/>' for dx in (-40, 40))
        head = _sh(f'<ellipse cx="{cx}" cy="{cy}" rx="{S(92)}" ry="{S(80)}"/><ellipse cx="{cx + S(78)}" cy="{cy + S(24)}" rx="{S(62)}" ry="{S(40)}"/>', FUR)
        white = (f'<ellipse cx="{cx + S(20)}" cy="{cy + S(14)}" rx="{S(76)}" ry="{S(56)}" fill="{FACE}"/><ellipse cx="{cx + S(84)}" cy="{cy + S(28)}" rx="{S(52)}" ry="{S(32)}" fill="{FACE}"/>'
                 f'<path d="M{cx - S(30)} {cy - S(70)} Q{cx + S(10)} {cy - S(20)} {cx + S(40)} {cy - S(72)}" fill="{FUR}"/>')
        mask = (f'<path d="M{cx - S(80)} {cy - S(10)} C{cx - S(60)} {cy - S(48)} {cx - S(10)} {cy - S(44)} {cx + S(20)} {cy - S(22)} C{cx + S(50)} {cy - S(46)} {cx + S(100)} {cy - S(40)} '
                f'{cx + S(108)} {cy - S(8)} C{cx + S(90)} {cy + S(14)} {cx + S(50)} {cy + S(14)} {cx + S(20)} {cy + S(6)} C{cx - S(20)} {cy + S(20)} {cx - S(66)} {cy + S(22)} {cx - S(80)} {cy - S(10)}Z" fill="{MASK}"/>')
        ex = ((cx - S(20), cy - S(12)), (cx + S(60), cy - S(14)))
        nose = f'<ellipse cx="{cx + S(132)}" cy="{cy + S(18)}" rx="{S(18)}" ry="{S(13)}" fill="{INK}"/>'
        mouth = f'<path d="M{cx + S(96)} {cy + S(42)} q{S(16)} {S(12)} {S(32)} 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        cheek = f'<ellipse cx="{cx + S(40)}" cy="{cy + S(40)}" rx="{S(16)}" ry="{S(10)}" fill="{PINK}" opacity=".6"/>'
    else:
        ears = "".join(f'<path d="M{cx + S(dx) - S(34)} {cy - S(56)} L{cx + S(dx) + S(dx) * .15} {cy - S(124)} L{cx + S(dx) + S(34)} {cy - S(60)}Z" fill="{FUR}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
                       f'<path d="M{cx + S(dx) - S(16)} {cy - S(66)} L{cx + S(dx) + S(dx) * .12} {cy - S(102)} L{cx + S(dx) + S(16)} {cy - S(68)}Z" fill="{FACE}"/>' for dx in (-62, 62))
        head = _sh(f'<ellipse cx="{cx}" cy="{cy}" rx="{S(100)}" ry="{S(86)}"/>', FUR)
        white = (f'<ellipse cx="{cx}" cy="{cy + S(22)}" rx="{S(88)}" ry="{S(60)}" fill="{FACE}"/>'
                 f'<path d="M{cx - S(14)} {cy - S(84)} L{cx} {cy - S(26)} L{cx + S(14)} {cy - S(84)}Z" fill="{MASK}"/>')
        mask = (f'<path d="M{cx - S(96)} {cy - S(4)} C{cx - S(80)} {cy - S(44)} {cx - S(30)} {cy - S(44)} {cx} {cy - S(20)} C{cx + S(30)} {cy - S(44)} {cx + S(80)} {cy - S(44)} {cx + S(96)} {cy - S(4)} '
                f'C{cx + S(80)} {cy + S(24)} {cx + S(40)} {cy + S(24)} {cx} {cy + S(8)} C{cx - S(40)} {cy + S(24)} {cx - S(80)} {cy + S(24)} {cx - S(96)} {cy - S(4)}Z" fill="{MASK}"/>')
        ex = ((cx - S(44), cy - S(8)), (cx + S(44), cy - S(8)))
        nose = f'<ellipse cx="{cx}" cy="{cy + S(34)}" rx="{S(20)}" ry="{S(14)}" fill="{INK}"/>'
        mouth = f'<path d="M{cx - S(20)} {cy + S(54)} q{S(20)} {S(16)} {S(40)} 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        cheek = "".join(f'<ellipse cx="{cx + S(d)}" cy="{cy + S(46)}" rx="{S(16)}" ry="{S(10)}" fill="{PINK}" opacity=".6"/>' for d in (-58, 58))
    r = S(17)
    eyes = "".join(f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="#fff"/><circle cx="{x + r * .15:.0f}" cy="{y + r * .1:.0f}" r="{r * .62:.0f}" fill="#1a1a2e"/><circle cx="{x + r * .4:.0f}" cy="{y - r * .3:.0f}" r="{r * .25:.0f}" fill="#fff"/>' for x, y in ex)
    lids = (f'<g id="{pid}-lids" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r + 3:.0f}" fill="{MASK}"/><path d="M{x - r} {y + 2} q{r} {r * .6:.0f} {2 * r} 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ex) + '</g>')
    return ears + head + white + mask + eyes + lids + cheek + nose + mouth


def raccoon(p, left=False):
    legs = {"bl": -150, "br": -90, "fl": 70, "fr": 130}
    leg_sh = lambda x: f'<rect x="{x - 26}" y="-150" width="52" height="150" rx="22"/>'
    paw = lambda x: "".join(f'<ellipse cx="{x - 18 + k * 9}" cy="-4" rx="6" ry="12" fill="{MASK}"/>' for k in range(5))
    far = "".join(f'<g id="{p}-{n}">{_sh(leg_sh(x), FUR_D)}{paw(x)}</g>' for n, x in legs.items() if n in ("br", "fr"))
    near = "".join(f'<g id="{p}-{n}">{_sh(leg_sh(x), FUR)}{paw(x)}</g>' for n, x in legs.items() if n in ("bl", "fl"))
    tail = _ringtail(f"{p}-tail", [(-200 - k * 34, -190 - k * 14 + (k * k) * 1.2) for k in range(7)], 46, 26)
    body = (_sh('<ellipse cx="-30" cy="-190" rx="200" ry="115"/>', FUR)
            + f'<ellipse cx="-20" cy="-150" rx="170" ry="60" fill="{FUR_L}" opacity=".7"/>'
            + f'<path d="M-180 -270 C-100 -300 40 -300 120 -270" stroke="{FUR_D}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>')
    head = f'<g id="{p}-head">{_face(p, 190, -250, 1.0, side=True)}</g>'
    inner = f'<g id="{p}-b">{far}{tail}{body}{near}{head}</g>'
    sh = '<ellipse cx="-10" cy="2" rx="230" ry="16" fill="#000" opacity=".16"/>'
    return f'<g id="{p}">{sh}<g transform="scale({-1 if left else 1} 1)">{inner}</g></g>'


def _hand(x, y, a=0, s=1.0, col=MASK):
    """a slender raccoon hand: a small palm and five long toes spread like fingers, pointing DOWN (+y) at a=0, turned by a"""
    toes = "".join(f'<ellipse cx="0" cy="{34 * s:.0f}" rx="{5.5 * s:.1f}" ry="{17 * s:.0f}" fill="{col}" transform="rotate({(k - 2) * 17} 0 {4 * s:.0f})"/>' for k in range(5))
    return f'<g transform="translate({x} {y}) rotate({a})"><ellipse cx="0" cy="4" rx="{19 * s:.0f}" ry="{16 * s:.0f}" fill="{col}"/>{toes}</g>'


def raccoon_sit(p):
    tail = f'<g id="{p}-tail">{_ringtail(p + "-tr", [(110 + k * 30, -40 - k * 16 - (k * k) * 3) for k in range(7)], 40, 24)}</g>'
    body = (_sh('<ellipse cx="0" cy="-150" rx="125" ry="150"/>', FUR) + f'<ellipse cx="0" cy="-130" rx="80" ry="110" fill="{FUR_L}"/>'
            + "".join(f'<ellipse cx="{x}" cy="-14" rx="50" ry="22" fill="{FUR_D}" stroke="{INK}" stroke-width="7"/>' for x in (-70, 70)))
    arm = lambda side: (f'<g id="{p}-a{"l" if side < 0 else "r"}">' + _sh(f'<path d="M{side * 70} -262 C{side * 100} -200 {side * 80} -150 {side * 50} -112 L{side * 22} -126 C{side * 44} -170 {side * 50} -210 {side * 40} -250Z"/>', FUR)
                        + _hand(side * 36, -118, -side * 20, 1.0) + '</g>')
    acorn = f'<g id="{p}-acorn" opacity="0">{_acorn(0, -112, 1.0)}</g>'
    head = f'<g id="{p}-head">{_face(p, 0, -340, 1.0)}</g>'
    sh = '<ellipse cx="20" cy="2" rx="170" ry="14" fill="#000" opacity=".16"/>'
    return f'<g id="{p}">{sh}<g id="{p}-b">{tail}{body}{head}{acorn}{arm(-1)}{arm(1)}</g></g>'


def _acorn(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="17" ry="22" fill="#c98a3c" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-22 -2 C-20 -22 20 -22 22 -2Z" fill="#7a5530" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M0 -18 v-10" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')


def acorn(p): return f'<g id="{p}">{_acorn(0, 0, 1.0)}</g>'


def rprint(p, col=PRINT): return f'<g id="{p}">{_hand(0, 0, 180, 2.0, col)}</g>'


def trail(p, n=5, step=170, ang=0, col=PRINT):
    out = ""
    for k in range(n):
        x = k * step; y = -24 if k % 2 == 0 else 24
        out += f'<g id="{p}-t{k}">{_hand(x, y, -90, 1.8, col)}</g>'
    return f'<g id="{p}" transform="rotate({ang})">{out}</g>'


def hzprint(p, col=PRINT):
    toes = "".join(f'<circle cx="{-16 + k * 8}" cy="{-22 + abs(k - 2) * 4}" r="4.5" fill="{col}"/>' for k in range(5))
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="15" ry="13" fill="{col}"/>{toes}</g>'


def birdprint(p, col=PRINT):
    return (f'<g id="{p}" stroke="{col}" stroke-width="9" stroke-linecap="round" fill="none"><path d="M0 0 L0 -60 M0 0 L-34 -48 M0 0 L34 -48 M0 0 L0 30"/></g>')


def _pinecone(x, y, a=0, s=1.0):
    scales = "".join(f'<path d="M{-18 + (k % 3) * 18} {-30 + (k // 3) * 18} q9 12 18 0" stroke="#5a3a22" stroke-width="5" fill="none"/>' for k in range(9))
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="44" fill="#a0683a" stroke="{INK}" stroke-width="6"/>{scales}'
            f'<path d="M0 -44 v-12" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>')


def logbasket(p, open=True, flip=False):
    log = (_sh('<rect x="-460" y="-190" width="600" height="190" rx="90"/>', "#7a5a40")
           + '<ellipse cx="140" cy="-95" rx="70" ry="95" fill="#b58a5c" stroke="#3a2c22" stroke-width="8"/><ellipse cx="140" cy="-95" rx="44" ry="66" fill="#2a1e18"/>'
           + "".join(f'<path d="M{x} -170 q30 10 60 0" stroke="#5a4030" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (-380, -240, -100))
           + '<path d="M-420 -40 h420" stroke="#5a4030" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
           + '<ellipse cx="-300" cy="-196" rx="40" ry="14" fill="#5f9a6a"/><ellipse cx="-260" cy="-204" rx="26" ry="10" fill="#79b27f"/>')
    bx = 360
    weave = "".join(f'<path d="M{bx - 110} {-110 + k * 30} H{bx + 110}" stroke="#8a5a2c" stroke-width="6"/>' for k in range(4)) + \
        "".join(f'<path d="M{bx - 100 + k * 40} -118 V-6" stroke="#8a5a2c" stroke-width="5" opacity=".7"/>' for k in range(6))
    basket = _sh(f'<path d="M{bx - 130} -130 H{bx + 130} L{bx + 106} 0 H{bx - 106}Z"/>', "#d3a25c") + weave + \
        f'<path d="M{bx - 110} -130 C{bx - 100} -230 {bx + 100} -230 {bx + 110} -130" stroke="{INK}" stroke-width="22" fill="none"/><path d="M{bx - 110} -130 C{bx - 100} -230 {bx + 100} -230 {bx + 110} -130" stroke="#b5823e" stroke-width="10" fill="none"/>'
    if open:
        lid = f'<g id="{p}-lid">' + _sh(f'<ellipse cx="{bx + 260}" cy="-14" rx="120" ry="24"/>', "#c08d48") + f'<ellipse cx="{bx + 260}" cy="-20" rx="20" ry="9" fill="#8a5a2c"/></g>'
        inside = _pinecone(bx - 30, -140, -20, .8)
        cones = "".join(f'<g id="{p}-pc{k}">{_pinecone(x, y, a, .85)}</g>' for k, (x, y, a) in enumerate(((bx + 150, 50, 70), (bx - 220, 46, -60), (bx + 30, 80, 100), (bx + 420, 64, 30))))
        return f'<g id="{p}"><g transform="scale({-1 if flip else 1} 1)">{log}{inside}{basket}{lid}{cones}</g></g>'
    lid = f'<g id="{p}-lid">' + _sh(f'<ellipse cx="{bx}" cy="-134" rx="140" ry="26"/>', "#c08d48") + f'<ellipse cx="{bx}" cy="-140" rx="20" ry="9" fill="#8a5a2c"/></g>'
    inside = _pinecone(bx - 50, -150, -20, .8) + _pinecone(bx + 40, -156, 15, .8)
    return f'<g id="{p}"><g transform="scale({-1 if flip else 1} 1)">{log}{inside}{basket}{lid}</g></g>'


def tailpeek(p, left=False):
    t = _ringtail(p + "-r", [(30 + k * 36, -k * 6 - (k * k) * 1.5) for k in range(7)], 42, 24)
    o = "100% 50%" if left else "0% 50%"
    return f'<g id="{p}"><g transform="scale({-1 if left else 1} 1)"><g id="{p}-tail">{t}</g></g></g>'


def thumb_peek(p):
    trunk = _sh('<path d="M-560 -700 C-540 -300 -560 200 -600 500 L-120 500 C-90 200 -100 -300 -120 -700Z"/>', "#5a4636") + \
        "".join(f'<path d="M{x} {y} q18 60 0 130" stroke="#3e2f24" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, y in ((-420, -500), (-300, -100), (-460, 220)))
    face = _face(p, 40, 0, 2.2, side=False)
    hand = f'<g>{_sh("<ellipse cx=\"-130\" cy=\"200\" rx=\"60\" ry=\"46\"/>", FUR)}' + "".join(f'<ellipse cx="{-170 + k * 22}" cy="{246 + (0 if k in (0, 4) else 8)}" rx="11" ry="26" fill="{MASK}"/>' for k in range(5)) + '</g>'
    return f'<g id="{p}">{face}{trunk}{hand}</g>'
