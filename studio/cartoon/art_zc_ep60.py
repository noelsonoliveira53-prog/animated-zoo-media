"""Pictures for zc_ep60 "How Do Owls Fly Without a Sound?" (Night forest week, Dec 22 2026). A new pose of the owl and new props only: no
character, place or older prop is drawn differently (the owl sitting is art_za_ep40's "owl" rig as it is, with its colours; Hazel is art2's
"hedgehog"; the places are art_za_ep40's "owlwood", art2's "nightforest", art_za_ep17's "logglade" / "dawn_wood" and art_za_ep29's
"moonpond", used as they are). Props are drawn IN FRONT of the actors.

Kind (registered into art2.RIGS, kit.PT, kit.BOX):
  "owl_fly"     the owl flying, front view, wings spread wide (tip to tip about 1040 at scale 1), feet tucked under, tail fanned. Same head,
                face, eyes and colours as the sitting "owl". Each wing shows its soft fringed back edge (light wavy strands) and the little
                comb on its front edge. Parts: -wl / -wr (the wings, flap with scaleY about their middle), -head, -face, -eyeL / -eyeR,
                -jaw / -smile / -frown (empty: the owl never talks). Anchored as "owl": y 0 is under the tucked feet.
Props:
  feather(p)    one owl wing feather, lying flat, tip to the right (about 520 x 150): the stiff little comb along its front (top) edge
                (-comb), the soft fringe along its back (bottom) edge (-fringe), the soft velvet (-soft, light dots). Anchored at its middle.
  bluefeather(p) one of Milo's blue feathers, the same size, smooth clean edges (for the side-by-side look). Anchored at its middle.
  whoosh(p)     three curved gust lines with WHOOSH air (-a -b -c), drawn to the right of a flapping wing. Anchored at their left middle.
  mouse(p)      a little grey mouse sitting by a pile of leaves, its tail curled (-tail), ears (-ears), the leaves (-leaves) and three tiny
                rustle marks over them (-rs, hidden). About 260 x 160, feet on y 0. Anchored at its feet.
  logdoor(p)    a short hollow log lying on the ground, its round door at the left end (the mouse's home). Feet on y 0. About 340 x 170.
  whooshboard(p) picture board (1300 x 760): left, a day-blue panel with a bird (Milo) flapping and WHOOSH lines (-flap, -wa..wc); right, a
                night panel with the owl gliding, wings wide, and nothing but stars around her (-glide, its wings -gowl-wl / -gowl-wr).
                Audubon: "When most birds fly, the air turbulence created by wing flapping produces sound".
  featherboard(p) picture board: one big owl feather in the middle (-f; parts -f-comb, -f-fringe, -f-soft) on a soft night blue, three
                pointer rings, hidden: -pcomb (the front edge), -pfringe (the back edge), -psoft (the middle). Audubon: "Comb-like
                serrations on the leading edge of wing feathers", "a soft fringe on a wing's trailing edge", "a velvety texture".
  bigwingboard(p) picture board: the owl gliding, wings wide over a moonlit field, a dotted line along her wings (-span, hidden), and the
                small body in a soft ring (-body, hidden). Audubon: "They have large wings relative to their body mass, which let them fly
                unusually slowly".
  hearboard(p)  picture board: the owl gliding at the top left over a night meadow; at the bottom right a pile of leaves with three little
                sound arcs rising from it (-snd, arcs -snda..c, hidden) and her ear-side face glowing (-ear, hidden). MIT Press Reader: "to both
                hear its prey moving as it flies towards it".
  owl_thumb(p)  the thumbnail: the owl gliding past a big moon, wings wide. Anchored at the moon's middle.
"""
import art, art2, kit
from art import INK, eye
import art_za_ep40 as A40
import art_za_ep17 as A17

OWL = A40.OWL
_ol = art2._ol
W, H = 1300, 760


# ------------------------------------------------------------------ the owl flying
def _wing(pid, s, c):
    """one spread wing, s = -1 left, +1 right; shoulder at (s*70, -250)"""
    ln = c["line"]
    # outline: shoulder -> front edge out to the tip -> finger feathers -> fringed back edge -> back to the body
    front = f"M{s * 70} -270 C{s * 200} -340 {s * 360} -350 {s * 500} -300"
    fingers = "".join(f" L{s * x} {y}" for x, y in ((530, -270), (488, -262), (512, -230), (466, -226), (486, -196), (440, -196)))
    back = f" C{s * 360} -150 {s * 220} -140 {s * 80} -170 Z"
    shape = front + fingers + back
    fill = (f'<path d="{shape}" fill="{c["dark"]}" stroke="{ln}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{s * 90} -255 C{s * 210} -310 {s * 340} -318 {s * 460} -284 C{s * 340} -250 {s * 220} -230 {s * 96} -214Z" fill="{c["fur"]}"/>')
    bars = "".join(f'<path d="M{s * x} {y} q{s * 26} 30 {s * 14} 64" stroke="{c["light"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
                   for x, y in ((170, -270), (250, -282), (330, -286), (410, -280)))
    comb = "".join(f'<path d="M{s * x} {y} l{s * 10} -16" stroke="{c["light"]}" stroke-width="5" stroke-linecap="round"/>'
                   for x, y in ((150, -302), (190, -318), (230, -328), (270, -334), (310, -337), (350, -337), (390, -333), (430, -324), (470, -312)))
    fringe = "".join(f'<path d="M{s * x} {y} q{s * 6} 12 {s * -2} 26 q{s * -6} 10 {s * 2} 20" stroke="#e8cfa6" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/>'
                     for x, y in ((110, -172), (150, -164), (190, -158), (230, -154), (270, -154), (310, -158), (350, -164), (390, -176), (420, -188)))
    return f'<g id="{pid}-w{"lr"[s > 0]}">{fringe}{fill}{bars}{comb}</g>'


def owl_fly(pid, c=OWL):
    ln = c["line"]
    tail = (f'<path d="M-50 -60 L-80 30 L-26 10 L0 40 L26 10 L80 30 L50 -60Z" fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-30 -20 l-10 30 M0 -10 l0 34 M30 -20 l10 30" stroke="{c["light"]}" stroke-width="6" stroke-linecap="round"/>')
    feet = "".join(f'<path d="M{x} -40 l-12 18 M{x} -40 l0 22 M{x} -40 l12 18" stroke="{c["foot"]}" stroke-width="11" fill="none" stroke-linecap="round"/>' for x in (-30, 30))
    body_sh = '<ellipse cx="0" cy="-150" rx="100" ry="125"/>'
    body = (_ol(body_sh, ln, 8) + f'<ellipse cx="0" cy="-150" rx="100" ry="125" fill="{c["fur"]}"/>'
            + f'<ellipse cx="0" cy="-130" rx="66" ry="92" fill="{c["belly"]}"/>'
            + "".join(f'<path d="M{x - 10} {y} l10 10 l10 -10" stroke="{c["light"]}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                      for x, y in ((-30, -180), (0, -162), (30, -180), (-34, -124), (0, -106), (34, -124))))
    head_sh = ('<circle cx="0" cy="-320" r="108"/><path d="M-96 -360 L-84 -462 L-30 -404Z"/><path d="M96 -360 L84 -462 L30 -404Z"/>')
    tufts = (f'<path d="M-96 -360 L-84 -462 L-30 -404Z" fill="{c["dark"]}"/><path d="M96 -360 L84 -462 L30 -404Z" fill="{c["dark"]}"/>')
    face = (f'<g id="{pid}-face"><circle cx="-44" cy="-322" r="60" fill="{c["disc"]}"/><circle cx="44" cy="-322" r="60" fill="{c["disc"]}"/>'
            + eye(f"{pid}-eyeL", -44, -326, 40, iris=c["iris"], lid=c["fur"]) + eye(f"{pid}-eyeR", 44, -326, 40, iris=c["iris"], lid=c["fur"])
            + f'<path d="M-14 -282 L14 -282 L0 -250Z" fill="{c["beak"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/>'
            + f'<ellipse cx="-78" cy="-270" rx="13" ry="8" fill="#ff8fb1" opacity=".55"/><ellipse cx="78" cy="-270" rx="13" ry="8" fill="#ff8fb1" opacity=".55"/></g>')
    head = (f'<g id="{pid}-head">{_ol(head_sh, ln, 8)}{tufts}<circle cx="0" cy="-320" r="108" fill="{c["fur"]}"/>{face}'
            f'<ellipse cx="-40" cy="-400" rx="26" ry="10" fill="#fff" opacity=".22" transform="rotate(-18 -40 -400)"/></g>')
    empty = f'<g id="{pid}-jaw" opacity="0"></g><g id="{pid}-smile"></g><g id="{pid}-frown" opacity="0"></g>'
    return f'<g id="{pid}">{_wing(pid, -1, c)}{_wing(pid, 1, c)}{tail}{feet}<g id="{pid}-body">{body}{head}{empty}</g></g>'


art2.RIGS["owl_fly"] = dict(build=lambda p: owl_fly(p), neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 4), eyes=["eyeL", "eyeR"], brows=[])
kit.PT["owl_fly"] = {"head": (0, -320), "eye": (0, -326), "body": (0, -150), "top": (0, -462), "feet": (0, 0), "all": (0, -240)}
kit.BOX["owl_fly"] = (-540, 540, -462)


# ------------------------------------------------------------------ props
def _feather(p, owl=True):
    c = OWL
    vane = "M-250 10 C-200 -60 -40 -78 120 -66 C200 -60 250 -30 268 0 C240 30 180 60 100 66 C-40 74 -200 60 -250 10Z"
    if not owl:
        return (f'<g id="{p}"><path d="{vane}" fill="{art.MILO_BLUE}" stroke="{art.MILO_LINE}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M-280 14 L262 0" stroke="#e8f4ff" stroke-width="9" stroke-linecap="round"/>'
                + "".join(f'<path d="M{x} 6 l40 -44 M{x} 10 l40 44" stroke="{art.MILO_DARK}" stroke-width="5" stroke-linecap="round" opacity=".7"/>' for x in (-160, -60, 40, 140))
                + '</g>')
    comb = f'<g id="{p}-comb">' + "".join(f'<path d="M{x} {-70 + abs(x) * .02 + (x > 120) * (x - 120) * .25:.0f} l12 -22" stroke="#6e4a2e" stroke-width="7" stroke-linecap="round"/>'
                                          for x in range(-190, 250, 26)) + '</g>'
    fringe = f'<g id="{p}-fringe">' + "".join(f'<path d="M{x} {60 - (x > 100) * (x - 100) * .3:.0f} q8 16 -2 32 q-8 12 2 24" stroke="#f3dfb9" stroke-width="7" fill="none" stroke-linecap="round"/>'
                                              for x in range(-200, 240, 18)) + '</g>'
    soft = f'<g id="{p}-soft">' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".35"/>' for x, y in
                                          ((-150, -10), (-110, 20), (-70, -30), (-30, 10), (10, -20), (50, 24), (90, -10), (130, 20), (170, -4), (-190, 24))) + '</g>'
    bars = "".join(f'<path d="M{x} -56 q14 50 0 110" stroke="{c["light"]}" stroke-width="12" fill="none" stroke-linecap="round"/>' for x in (-140, -50, 40, 130))
    return (f'<g id="{p}">{fringe}<path d="{vane}" fill="{c["fur"]}" stroke="{c["line"]}" stroke-width="8" stroke-linejoin="round"/>{bars}{soft}{comb}'
            f'<path d="M-290 16 L262 0" stroke="#f3dfb9" stroke-width="10" stroke-linecap="round"/></g>')


def feather(p): return _feather(p, True)
def bluefeather(p): return _feather(p, False)


def whoosh(p):
    g = lambda k, y, ln: (f'<path id="{p}-{k}" d="M0 {y} C{ln * .3:.0f} {y - 40} {ln * .6:.0f} {y + 30} {ln} {y - 10}" stroke="#e6f2ff" stroke-width="14" fill="none" '
                          f'stroke-linecap="round" opacity=".9"/>')
    return f'<g id="{p}">{g("a", -70, 220)}{g("b", 0, 280)}{g("c", 70, 200)}</g>'


def mouse(p):
    gr, gd, pk = "#a9a3ad", "#6d6672", "#ffb3c4"
    leaves = f'<g id="{p}-leaves">' + "".join(
        f'<path d="M{x - 34} {y} C{x - 14} {y - 26} {x + 14} {y - 26} {x + 34} {y} C{x + 14} {y + 22} {x - 14} {y + 22} {x - 34} {y}Z" fill="{col}" stroke="#5a2e1a" stroke-width="5" transform="rotate({r} {x} {y})"/>'
        for x, y, col, r in ((100, -14, "#d9a043", 10), (150, -26, "#c9703a", -20), (190, -10, "#e08b3c", 24), (130, -40, "#b85a2e", -8), (170, -50, "#d9a043", 30))) + '</g>'
    rs = f'<g id="{p}-rs" opacity="0">' + "".join(f'<path d="M{x} -86 l{dx} -26" stroke="#fff6c9" stroke-width="8" stroke-linecap="round"/>' for x, dx in ((120, -8), (150, 0), (180, 8))) + '</g>'
    tail = f'<path id="{p}-tail" d="M-60 -16 C-110 -10 -130 -50 -100 -70 C-84 -80 -70 -66 -80 -56" stroke="{gd}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    body = (f'<ellipse cx="-20" cy="-36" rx="56" ry="38" fill="{gr}" stroke="{gd}" stroke-width="6"/>'
            f'<g id="{p}-ears"><circle cx="0" cy="-92" r="22" fill="{gr}" stroke="{gd}" stroke-width="6"/><circle cx="0" cy="-92" r="12" fill="{pk}"/>'
            f'<circle cx="34" cy="-96" r="20" fill="{gr}" stroke="{gd}" stroke-width="6"/><circle cx="34" cy="-96" r="11" fill="{pk}"/></g>'
            f'<ellipse cx="30" cy="-60" rx="38" ry="30" fill="{gr}" stroke="{gd}" stroke-width="6"/>'
            f'<circle cx="64" cy="-58" r="7" fill="{pk}"/><circle cx="30" cy="-68" r="7" fill="#1a1428"/><circle cx="32" cy="-70" r="2.5" fill="#fff"/>'
            f'<path d="M64 -54 l22 -4 M64 -52 l22 6" stroke="{gd}" stroke-width="3" stroke-linecap="round"/>'
            f'<ellipse cx="-30" cy="-4" rx="16" ry="7" fill="{pk}"/><ellipse cx="10" cy="-4" rx="16" ry="7" fill="{pk}"/>')
    return f'<g id="{p}">{tail}{body}{leaves}{rs}</g>'


def logdoor(p):
    return (f'<g id="{p}"><path d="M-170 -150 L150 -150 C190 -150 200 0 150 0 L-170 0Z" fill="#7a5a40" stroke="#3a2c22" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-60 -120 q40 10 80 0 M0 -50 q50 10 100 -4" stroke="#5a4030" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-170" cy="-75" rx="44" ry="75" fill="#c9a070" stroke="#3a2c22" stroke-width="10"/>'
            f'<ellipse cx="-170" cy="-62" rx="26" ry="44" fill="#2a1c18"/>'
            f'<ellipse cx="110" cy="-170" rx="44" ry="20" fill="#3f8f6a"/><ellipse cx="80" cy="-176" rx="26" ry="14" fill="#479277"/></g>')


# ------------------------------------------------------------------ boards
def _frame(): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
def _clip(p): return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'
def _board(p, inner): return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{inner}</g>{_frame()}</g>'


def _night(x0=-W / 2, w=W, seed=5):
    import random
    r = random.Random(seed)
    stars = "".join(f'<circle cx="{r.uniform(x0 + 30, x0 + w - 30):.0f}" cy="{r.uniform(-H / 2 + 30, 120):.0f}" r="{r.choice((5, 6, 8))}" fill="#fff8d6" opacity="{r.uniform(.6, 1):.2f}"/>' for _ in range(18))
    return f'<rect x="{x0}" y="{-H / 2}" width="{w}" height="{H}" fill="#2e3f8f"/><rect x="{x0}" y="230" width="{w}" height="200" fill="#3f6f86"/>' + stars


def whooshboard(p):
    left = (f'<rect x="{-W / 2}" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#7fb8e8"/>'
            f'<g id="{p}-flap" transform="translate(-400 170) scale(.95)">{art.milo(p + "bm")}</g>'
            + f'<g transform="translate(-290 -70)">' + "".join(
                f'<path id="{p}-w{k}" d="M0 {y} C{ln * .3:.0f} {y - 40} {ln * .6:.0f} {y + 30} {ln} {y - 10}" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round"/>'
                for k, y, ln in (("a", -70, 200), ("b", 0, 250), ("c", 70, 180))) + '</g>')
    right = (_night(0, W / 2, 9) + '<circle cx="500" cy="-250" r="60" fill="#fff6c9"/>'
             + f'<g id="{p}-glide" transform="translate(330 190) scale(.5)">{owl_fly(p + "gowl")}</g>')
    line = f'<path d="M0 {-H / 2} L0 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return _board(p, left + right + line)


def _ring(p, name, x, y, rx, ry):
    return (f'<g id="{p}-{name}" opacity="0"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffd54a" stroke-width="16"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#c98a14" stroke-width="5"/></g>')


def featherboard(p):
    bg = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#3a4a96"/>' + "".join(
        f'<circle cx="{x}" cy="{y}" r="6" fill="#fff8d6" opacity=".7"/>' for x, y in ((-560, -320), (-420, 300), (520, -300), (560, 250), (-80, -330), (300, 320)))
    f = f'<g transform="translate(0 20) scale(1.85)">{_feather(p + "-f", True)}</g>'
    rings = _ring(p, "pcomb", 20, -130, 470, 60) + _ring(p, "pfringe", 0, 165, 470, 70) + _ring(p, "psoft", -40, 20, 200, 90)
    return _board(p, bg + f + rings)


def bigwingboard(p):
    bg = _night(seed=21) + '<circle cx="-470" cy="-250" r="70" fill="#fff6c9"/><circle cx="-470" cy="-250" r="110" fill="#fff6c9" opacity=".15"/>'
    o = f'<g transform="translate(0 210) scale(.95)">{owl_fly(p + "bo")}</g>'
    span = f'<g id="{p}-span" opacity="0"><path d="M-500 -120 L500 -120" stroke="#ffd54a" stroke-width="12" stroke-dasharray="4 30" stroke-linecap="round"/>' \
           f'<path d="M-520 -120 l40 -26 v52Z M520 -120 l-40 -26 v52Z" fill="#ffd54a"/></g>'
    body = _ring(p, "body", 0, 70, 125, 150)
    return _board(p, bg + o + span + body)


def hearboard(p):
    bg = _night(seed=33) + '<rect x="-650" y="160" width="1300" height="240" fill="#3f6f86"/>'
    o = f'<g transform="translate(-280 20) scale(.55)">{owl_fly(p + "ho")}</g>'
    ear = f'<g id="{p}-ear" opacity="0"><circle cx="-280" cy="-156" r="80" fill="#fff6c9" opacity=".3"/></g>'
    lv = f'<g transform="translate(300 250) scale(1.2)">{mouse(p + "hm")}</g>'
    arcs = f'<g id="{p}-snd">' + "".join(
        f'<g id="{p}-snd{k}" opacity="0"><path d="M{x - r} {y} Q{x} {y - r * .8:.0f} {x + r} {y}" stroke="#ffd54a" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
        for k, x, y, r in (("a", 470, 90, 60), ("b", 420, -10, 90), ("c", 360, -120, 120))) + '</g>'
    return _board(p, bg + ear + o + lv + arcs)


def owl_thumb(p):
    return (f'<g id="{p}"><circle cx="0" cy="0" r="380" fill="#fff6c9" opacity=".18"/><circle cx="0" cy="0" r="290" fill="#fff6c9"/>'
            f'<circle cx="-90" cy="-70" r="46" fill="#efe2a8"/><circle cx="110" cy="90" r="34" fill="#efe2a8"/>'
            f'<g transform="translate(40 330) scale(1.05)">{owl_fly(p + "t")}</g></g>')
