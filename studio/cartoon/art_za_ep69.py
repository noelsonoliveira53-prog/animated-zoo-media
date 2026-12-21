"""Pictures for za_ep69 "Who Flutters Round the Lantern at Night?" (Night forest week, Dec 20 2026). A new place and new props only: no character,
place or older prop is drawn differently (Hazel is art2's "hedgehog", the log is art_za_ep17.biglog, the night places are art_za_ep17's "logglade",
art_za_ep40's "owlwood" and art2's "nightforest").

The moth is a cartoon moth, no named species, drawn from what was read on Dec 20 2026 (quotes in episodes/za_ep69.py): plump and furry (Missouri
MDC), feathery feelers (LOC, MDC, Smithsonian), brown wings with wavy lines like tree bark (MDC underwing moths, FWS), wings covered in tiny
overlapping scales (BioKIDS, National Aquarium), a coiled tongue (FWS, BioKIDS, Smithsonian). The peach back wings, the smile, the big eye and the
pink cheek are cartoon. The flowers are cartoon night flowers: pale and open at night (US Forest Service, FWS).

Props (drawn IN FRONT of the actors, in the order they are listed):
  moth_top(p)   from above, no face (the flutterer): wings out, about 400 wide and 260 tall at scale 1, anchored at the middle of its body. Parts: -wl -wr
                (flutter: scaleX round "0 0").
  moth_rest(p)  sitting on the bark, wings folded flat, in the trunk's own colours: about 190 wide and 250 tall, anchored at its middle. Parts: -ant
                (feelers, opacity 0 at first), -ol (a dashed outline to find it, opacity 0 at first), -in (a little shuffle).
  moth_side(p)  side view facing RIGHT, with its face: anchored at the mouth (0, 0); the body to x -330, the wings up to y -290, the feelers to
                x 90, y -190. Parts: -in (bob), -wf (wing, rotate round "-120 -56"), -ant (feelers, round "-30 -70"), -eye (-lid), -coil (the rolled-up
                tongue), -long (the tongue out: strokeDashoffset 170 = in, 0 = out, its tip at (72, 74)), -pol (yellow pollen on the fur, hidden).
  lantern(p, lit=True)  a lantern hanging from a crooked post, anchored at the post's foot; the lantern's middle at (120, -330), its handle's top at
                (120, -446). Parts: -glow (the soft light round it), -on (the lit glass over the dark one), -sw (the swinging lantern, round "120 -470").
  flower(p)     a tall pale night flower, a wide open cup on a stem; anchored at the foot, about 330 tall, the cup's rim at y -300, x -100..100, its
                throat at (0, -292). Parts: -cup (opens: scaleX round "0 -190"), -gl (the soft glow).
  dim(p)        the night after the light goes out: a dark blue veil over the whole picture (tween its opacity on the _w wrapper).
  scaleboard(p) a picture board: the moth from above on the left, a round magnifier on the right with rows of tiny scales (-r0..-r6). 1500 x 820.
  thumb_moth(p) the thumbnail: the moth from the side, big, a soft light behind it.
Place "moonglade": a clearing with a big low moon, soft hills, small pale flowers far off; ground (feet) at y 945.
"""
import random
import art, art2
from art import eye, INK
import art_za_ep17 as A17

LN, FUR, FUR_L, BR, BR_D, BR_L, PEACH, CREAM = "#4a3226", "#f0ddc0", "#fff4e0", "#a5794f", "#6e4c30", "#d0a878", "#ffb59a", "#ffe9cf"
BARK, BARK_D, BARK_L = "#5f4a39", "#3e2f24", "#6d5644"


def _wing_top(pid, s):
    """one pair of wings on side s (-1 left, 1 right)"""
    X = lambda v: s * v
    hind = (f'<path d="M0 10 C{X(60)} 20 {X(150)} 40 {X(140)} 96 C{X(120)} 140 {X(50)} 130 0 50Z" fill="{PEACH}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M{X(40)} 84 Q{X(80)} 112 {X(126)} 84" stroke="{BR_D}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    fore = (f'<path d="M0 -40 C{X(60)} -110 {X(150)} -130 {X(204)} -100 C{X(214)} -40 {X(170)} 34 {X(110)} 50 C{X(60)} 50 {X(20)} 30 0 20Z" fill="{BR}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M{X(60)} -86 q{X(22)} 34 {X(-4)} 62 q{X(-16)} 26 {X(8)} 58 M{X(116)} -108 q{X(26)} 40 {X(-2)} 74 q{X(-18)} 32 {X(4)} 66 M{X(166)} -110 q{X(20)} 36 {X(-2)} 66 q{X(-14)} 20 {X(-6)} 40" stroke="{BR_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{X(94)}" cy="-46" r="17" fill="{CREAM}" stroke="{BR_D}" stroke-width="6"/><circle cx="{X(94)}" cy="-46" r="6" fill="{BR_D}"/>')
    return f'<g id="{pid}">{hind}{fore}</g>'


def _feather(x, y, dx, dy, bend, w=1.0, col=BR_D):
    """a feathery feeler from (x, y) to (x + dx, y + dy), with side branches, bending sideways by `bend`"""
    import math
    out = ""; pts = []
    cx, cy = x + dx * .5 + bend * (-dy) / 100, y + dy * .5 + bend * dx / 100
    for k in range(0, 11):
        t = k / 10; px = (1 - t) ** 2 * x + 2 * (1 - t) * t * cx + t * t * (x + dx); py = (1 - t) ** 2 * y + 2 * (1 - t) * t * cy + t * t * (y + dy)
        tx = 2 * (1 - t) * (cx - x) + 2 * t * (x + dx - cx); ty = 2 * (1 - t) * (cy - y) + 2 * t * (y + dy - cy); L = math.hypot(tx, ty) or 1
        pts.append((px, py, tx / L, ty / L, t))
    for px, py, tx, ty, t in pts[1:]:
        ln = 30 * w * (1 - .75 * abs(t - .45) / .55)
        for s in (-1, 1): out += f'M{px:.1f} {py:.1f} L{px + tx * ln * .6 - s * ty * ln:.1f} {py + ty * ln * .6 + s * tx * ln:.1f} '
    return (f'<path d="{out}" stroke="{col}" stroke-width="{5 * w:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x} {y} Q{cx:.1f} {cy:.1f} {x + dx} {y + dy}" stroke="{col}" stroke-width="{8 * w:.1f}" fill="none" stroke-linecap="round"/>')


def _fluff(cx, cy, rx, ry, col, n=16, r=16, line=LN):
    import math
    c = "".join(f'<circle cx="{cx + rx * math.cos(6.283 * k / n):.1f}" cy="{cy + ry * math.sin(6.283 * k / n):.1f}" r="{r}"/>' for k in range(n)) + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'
    return f'<g fill="{line}" stroke="{line}" stroke-width="14">{c}</g><g fill="{col}">{c}</g>'


def moth_top(p):
    body = (f'<path d="M-24 20 C-30 90 -14 126 0 132 C14 126 30 90 24 20Z" fill="{BR_L}" stroke="{LN}" stroke-width="8"/><path d="M-22 56 h44 M-20 82 h40 M-12 106 h24" stroke="{BR_D}" stroke-width="7" stroke-linecap="round"/>'
            + _fluff(0, 0, 30, 34, FUR, 12, 14) + _fluff(0, -56, 20, 16, FUR_L, 10, 10))
    feel = _feather(-8, -76, -56, -62, 12, .8, "#e8c79c") + _feather(8, -76, 56, -62, -12, .8, "#e8c79c")
    return f'<g id="{p}">{feel}{_wing_top(p + "-wl", -1)}{_wing_top(p + "-wr", 1)}{body}</g>'


def moth_rest(p):
    w = 'M0 -96 C-34 -96 -52 -60 -66 -10 C-80 40 -96 90 -88 112 C-50 128 -20 118 0 104 C20 118 50 128 88 112 C96 90 80 40 66 -10 C52 -60 34 -96 0 -96Z'
    lines = (f'<path d="M-40 -50 q16 40 -4 78 q-14 36 -4 78 M-62 20 q12 30 0 84 M40 -50 q-16 40 4 78 q14 36 4 78 M62 20 q-12 30 0 84 M0 -70 V96" stroke="{BARK_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
             f'<path d="M-22 -40 q8 60 -4 120 M22 -40 q-8 60 4 120" stroke="{BARK_L}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    ant = f'<g id="{p}-ant" opacity="0">{_feather(-14, -104, -56, -50, 12, .75, "#c9a27a")}{_feather(14, -104, 56, -50, -12, .75, "#c9a27a")}</g>'
    head = f'<ellipse cx="0" cy="-98" rx="28" ry="22" fill="{BARK}" stroke="{BARK_D}" stroke-width="5"/>'
    ol = f'<path id="{p}-ol" opacity="0" d="{w}" fill="none" stroke="#ffe066" stroke-width="10" stroke-dasharray="22 16" stroke-linecap="round"/>'
    return f'<g id="{p}"><g id="{p}-in">{ant}<path d="{w}" fill="{BARK}" stroke="{BARK_D}" stroke-width="5"/>{lines}{head}{ol}</g></g>'


def moth_side(p):
    hind = (f'<path d="M-140 -50 C-210 -90 -300 -110 -346 -70 C-340 0 -250 30 -150 0Z" fill="{PEACH}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-306 -86 q24 36 6 70" stroke="{BR_D}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    fore = (f'<path d="M-104 -60 C-120 -150 -190 -260 -280 -290 C-340 -250 -330 -130 -250 -60 C-210 -30 -150 -30 -104 -60Z" fill="{BR}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-160 -178 q-50 40 -20 80 q20 30 -6 56 M-224 -248 q-60 60 -26 108 q24 40 2 76" stroke="{BR_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-216" cy="-150" r="22" fill="{CREAM}" stroke="{BR_D}" stroke-width="7"/><circle cx="-216" cy="-150" r="8" fill="{BR_D}"/>')
    ab = (f'<path d="M-130 -56 C-220 -50 -290 0 -300 34 C-250 60 -160 40 -110 6Z" fill="{BR_L}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
          f'<path d="M-180 -40 q10 30 0 62 M-216 -24 q10 26 0 58 M-252 0 q8 20 0 40" stroke="{BR_D}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    legs = f'<path d="M-96 14 q10 34 34 48 M-126 16 q0 36 20 56 M-70 10 q16 22 40 26" stroke="{LN}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    pol = f'<g id="{p}-pol" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffd23f" stroke="#c98a1a" stroke-width="3"/>' for x, y in ((-128, 6), (-104, 16), (-80, 8), (-112, -14), (-90, -18))) + '</g>'
    ant = f'<g id="{p}-ant">{_feather(-52, -70, 20, -126, -14, 1.0, "#c79a6a")}{_feather(-30, -66, 96, -92, -14, 1.15, "#e8c79c")}</g>'
    head = (_fluff(-40, -28, 34, 34, FUR_L, 14, 14) + eye(p + "-eye", -26, -36, 25, iris="#3a2a4a", lid="#f0ddc0")
            + f'<path d="M-24 0 q10 9 22 3" stroke="{LN}" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-50" cy="-4" rx="11" ry="7" fill="#ff8fb1" opacity=".65"/>')
    lp = "M0 -2 C40 -30 78 -8 72 74"
    long_ = (f'<g id="{p}-tg"><path class="{p}-long" d="{lp}" stroke="{LN}" stroke-width="13" fill="none" stroke-linecap="round" stroke-dasharray="170" stroke-dashoffset="171"/>'
             f'<path class="{p}-long" d="{lp}" stroke="#ff9a6a" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="170" stroke-dashoffset="171"/></g>')
    coil = (f'<g id="{p}-coil"><path d="M-2 -2 C14 -8 32 0 30 16 C28 30 8 30 8 18 C8 10 18 9 20 15" stroke="{LN}" stroke-width="13" fill="none" stroke-linecap="round"/>'
            f'<path d="M-2 -2 C14 -8 32 0 30 16 C28 30 8 30 8 18 C8 10 18 9 20 15" stroke="#ff9a6a" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    return (f'<g id="{p}"><g id="{p}-in">{legs}{hind}{ab}{_fluff(-108, -26, 38, 34, FUR, 14, 17)}{pol}<g id="{p}-wf">{fore}</g>{ant}{long_}{coil}{head}</g></g>')


def lantern(p, lit=True):
    post = (f'<ellipse cx="0" cy="0" rx="60" ry="12" fill="#000" opacity=".2"/><path d="M0 0 V-470 C0 -560 120 -560 120 -486" stroke="{INK}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            '<path d="M0 0 V-470 C0 -560 120 -560 120 -486" stroke="#8a6238" stroke-width="16" fill="none" stroke-linecap="round"/>')
    op = "1" if lit else "0"
    glow = (f'<g id="{p}-glow" opacity="{op}"><circle cx="120" cy="-330" r="300" fill="#ffe58a" opacity=".13"/><circle cx="120" cy="-330" r="210" fill="#ffe58a" opacity=".18"/>'
            '<circle cx="120" cy="-330" r="130" fill="#fff0b0" opacity=".35"/></g>')
    glass = 'M66 -390 H174 L188 -276 H52Z'
    body = (f'<path d="M78 -400 C78 -460 162 -460 162 -400" stroke="{INK}" stroke-width="18" fill="none"/><path d="M78 -400 C78 -460 162 -460 162 -400" stroke="#d9a043" stroke-width="8" fill="none"/>'
            f'<path d="{glass}" fill="#5b6f9a" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<g id="{p}-on" opacity="{op}"><path d="{glass}" fill="#ffe58a" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><circle cx="120" cy="-330" r="34" fill="#fffbe0"/><circle cx="120" cy="-330" r="50" fill="#fffbe0" opacity=".5"/></g>'
            f'<path d="M93 -388 L84 -280 M147 -388 L156 -280" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M54 -388 L82 -424 H158 L186 -388Z M46 -278 H194 V-250 H46Z" fill="#d9a043" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><circle cx="120" cy="-264" r="9" fill="#c0392b" stroke="{INK}" stroke-width="4"/>')
    return f'<g id="{p}">{post}<g id="{p}-sw">{glow}{body}</g></g>'


def _cup(k=""):
    return (f'<path d="M-100 -300 C-80 -340 -50 -350 -30 -326 C-16 -356 16 -356 30 -326 C50 -350 80 -340 100 -300 C60 -280 -60 -280 -100 -300Z" fill="#fdf6ff" stroke="#8a7fb5" stroke-width="7" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-298" rx="62" ry="17" fill="#cfc3ea"/><ellipse cx="0" cy="-294" rx="30" ry="9" fill="#ffe58a"/>'
            f'<path d="M-104 -302 C-84 -250 -34 -240 -16 -186 H16 C34 -240 84 -250 104 -302 C76 -270 46 -286 26 -266 C10 -290 -10 -290 -26 -266 C-46 -286 -76 -270 -104 -302Z" fill="#ffffff" stroke="#8a7fb5" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-52 -262 Q-22 -240 -8 -200 M52 -262 Q22 -240 8 -200" stroke="#d9d0f0" stroke-width="6" fill="none" stroke-linecap="round"/>')


def flower(p):
    return (f'<g id="{p}"><path d="M0 0 C-14 -70 12 -120 0 -190" stroke="#1f4a3a" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M0 0 C-14 -70 12 -120 0 -190" stroke="#4c9f78" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<path d="M-2 -60 C-50 -120 -110 -110 -130 -80 C-90 -50 -40 -40 -2 -60Z M2 -90 C40 -140 100 -136 120 -110 C84 -76 36 -70 2 -90Z" fill="#58b085" stroke="#1f4a3a" stroke-width="7" stroke-linejoin="round"/>'
            f'<g id="{p}-gl"><circle cx="0" cy="-290" r="170" fill="#fdf6ff" opacity=".12"/><circle cx="0" cy="-290" r="120" fill="#fdf6ff" opacity=".16"/></g>'
            f'<g id="{p}-cup">{_cup()}</g><path d="M-20 -178 Q0 -214 20 -178 Q0 -164 -20 -178Z" fill="#58b085" stroke="#1f4a3a" stroke-width="6"/></g>')


def dim(p): return f'<g id="{p}"><rect x="-900" y="-900" width="3800" height="3200" fill="#0d1540" opacity=".34"/></g>'


def scaleboard(p):
    cols = ("#a5794f", "#c79a6a", "#8a6040", "#e3bf92", "#b98556", "#ffb59a", "#d0a878")
    rows = ""
    for k in range(7):
        y = 300 - k * 88; row = ""                            # the lowest row first: every row above laps over the one below, like tiles on a roof
        for j in range(-5, 6):
            x = j * 92 + (46 if k % 2 else 0); c = cols[(k * 2 + j) % 7]
            row += f'<path d="M{x - 50} {y - 90} H{x + 50} V{y} Q{x} {y + 52} {x - 50} {y}Z" fill="{c}" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/><path d="M{x - 18} {y - 60} V{y + 6} M{x + 18} {y - 60} V{y + 6}" stroke="{LN}" stroke-width="3" opacity=".3"/>'
        rows += f'<g id="{p}-r{k}">{row}</g>'
    return (f'<g id="{p}"><rect x="-750" y="-410" width="1500" height="820" rx="34" fill="#fff" stroke="#402010" stroke-width="10"/><rect x="-736" y="-396" width="1472" height="792" rx="24" fill="#33467f"/>'
            f'<g transform="translate(-410 0) scale(1.35)">{moth_top(p + "m")}</g>'
            f'<circle cx="-283" cy="-62" r="46" fill="none" stroke="#fff" stroke-width="9"/><path d="M-256 -100 L110 -260 M-256 -24 L110 290" stroke="#fff" stroke-width="7" stroke-dasharray="16 14"/>'
            f'<clipPath id="{p}-cl"><circle cx="0" cy="0" r="300"/></clipPath><g transform="translate(330 20)"><circle r="318" fill="#fff" stroke="{INK}" stroke-width="10"/><circle r="300" fill="#e9dcc8"/><g clip-path="url(#{p}-cl)">{rows}</g>'
            f'<circle r="300" fill="none" stroke="{INK}" stroke-width="6"/></g></g>')


def thumb_moth(p): return f'<g id="{p}">{moth_side(p + "m")}</g>'


def bg_moonglade(p):
    r = random.Random(69)
    far = (art._sky(p, "#24357f", "#6a7fd0", y1=1100) + A17._stars(69, 60, 460) + A17._moon(1540, 300, 170)
           + '<path d="M-500 760 C0 660 500 720 960 680 S1900 660 2420 720 L2420 900 L-500 900Z" fill="#3a5c98"/>'
           + "".join(A17._pine(x, 800, s, "#2f5a7a", "#386a8a", "#3a3050") for x, s in ((-60, .9), (160, .7), (2080, .9))))
    tiny = "".join(f'<path d="M{x} {y} v-26" stroke="#3f8f7a" stroke-width="5"/><circle cx="{x}" cy="{y - 32}" r="{q}" fill="#fdf6ff" opacity=".9"/>' for x, y, q in
                   ((r.uniform(-300, 2300) // 1, r.uniform(812, 868) // 1, r.choice((8, 10, 12))) for _ in range(46)))
    mid = '<path d="M-500 800 C200 740 700 780 1200 756 S2000 746 2420 790 L2420 920 L-500 920Z" fill="#457a8a"/>' + tiny
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#548a8a"/><path d="M-500 862 C300 846 900 872 1500 852 S2200 866 2420 856 L2420 900 L-500 900Z" fill="#5c9590"/>'
            + "".join(f'<path d="M{x} {y} q6 -36 2 -60 M{x + 14} {y} q-4 -30 8 -52" stroke="#6fae9f" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((60, 1010), (380, 1060), (760, 1030), (1120, 1070), (1480, 1040), (1840, 1064))))
    return far, mid, near


art.BG.update({"moonglade": bg_moonglade})
art.PLACE.update({"moonglade": "the moonlit clearing with the night flowers"})
