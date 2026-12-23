"""Pictures for zc_ep62 "Why Do Orangutans Use Leaf Umbrellas?" (Dec 23 2026). New kinds, one new place and new props only: no character, place
or older prop is drawn differently (Mango is art2's monkey, Milo art.py's; canopy, figtree and canopy_eve are older places used as they are;
the rain streaks are art_za_ep03.rain, read only).

Kinds (registered into art2.RIGS, kit.PT, kit.BOX), front view, (0, 0) between the feet:
  "orangutan"        Lulu, a young orangutan: orange-red shaggy hair, a big round body, short bent legs, very long arms that reach down to her
                     feet, a tan face with a pale muzzle. Parts: -legs, -body, -al -ar (arms; shoulders at (-84, -238) and (84, -238)), -neck (the
                     head; pivot 0 -268), -eyeL -eyeR, -browL -browR, -jaw, -smile / -frown, -shut (closed sleepy eyes, opacity 0).
  "orangutan_leaf"   the same, her right arm up, holding a giant leaf over her head like an umbrella by its stalk (the leaf: -leaf, pivot at
                     the hand 100 -478; -dr0..-dr3 raindrops at the leaf's edges, for sliding off).
  "orangutan_hang"   the same, both arms straight up: her hands hold a branch at y = -560 (she hangs and swings under it: -swing, pivot 0 -560).
  "orangutan_mom", "orangutan_mom_leaf"   her mother: the same drawing in deeper red-brown hair (she is shown bigger by the stage scale).
Place:
  "canopy_rain"      the treetops in the rain: art2.bg_canopy's branch and leaves (top line about y 405-418), a grey sky with rain clouds, a grey
                     light over the backdrop and rain streaks BEHIND the actors (#<p>_rn, move it x -60 / y +220 to loop).
Props:
  bigleaf(p)         one giant green leaf on its stalk, lying flat, about 420 wide, anchored at the stalk's end.
  nest(p)            a round nest of bent leafy branches on a branch, about 560 wide, anchored at its bottom middle; -b0..-b5 its branches
                     (each can appear on its own while the nest is built), -roof a leaf laid over it (opacity 0).
  treeboard(p)       picture board: a tall rainforest tree, a little orangutan high in its crown, the ground far below (-rtop ring, -arrow).
  armboard(p)        picture board: an orangutan standing, her arm reaching down to her feet beside her short leg (-rarm, -rleg rings).
  umbrellaboard(p)   picture board: an orangutan under her leaf umbrella, rain above, drops running off its edges (-rleaf ring, -drop0..2).
  nestboard(p)       picture board: night: a nest high in a tree with a sleeping orangutan, a moon; three little nests with moons below, one for
                     each night (-rnest ring, -n1 -n2 -n3).
  Boards are about 960 x 640, anchored at the middle.
Facts drawn: docs in episodes/zc_ep62.py (each read at its source Dec 23 2026).
"""
import art, art2, kit
import art_za_ep03 as R3
from art import INK, eye
from art2 import _ol, _mouth

FONT = 'font-family="Fredoka, Nunito, sans-serif" font-weight="700"'
LULU = {"fur": "#d8641e", "dark": "#a9461a", "light": "#ef8a3e", "face": "#c98a62", "muz": "#efc8a0", "line": "#4a220e"}
MOM = {"fur": "#b9541c", "dark": "#8e3c16", "light": "#d4743a", "face": "#bb7e58", "muz": "#e8bf98", "line": "#3d1c0b"}
LEAF, LEAF_D, LEAF_L, STALK = "#3f9e5c", "#25693a", "#62c17d", "#3b7a2e"
WATER, WATER_L = "#5db7e8", "#d9f2ff"


def _limb(d, c, w=36):
    return (f'<path d="{d}" stroke="{c["line"]}" stroke-width="{w + 16}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{c["fur"]}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def _fringe(pts, c):
    """shaggy hair: short strokes sticking out"""
    return "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{c["fur"]}" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, y, dx, dy in pts)


def _hand(x, y, c, up=False):
    f = -1 if up else 1
    return (f'<ellipse cx="{x}" cy="{y}" rx="30" ry="26" fill="{c["dark"]}" stroke="{c["line"]}" stroke-width="7"/>'
            + "".join(f'<path d="M{x + dx} {y + 6 * f} q0 {14 * f} {4 if dx < 0 else -4} {20 * f}" stroke="{c["line"]}" stroke-width="5" fill="none" stroke-linecap="round"/>' for dx in (-12, 0, 12)))


def _leaf_umbrella(pid, hx=100, hy=-478):
    """the giant leaf held up by its stalk from the hand at (hx, hy)"""
    shape = ("M-210 -506 C-190 -640 0 -712 120 -676 C240 -640 286 -560 262 -486 C220 -520 160 -532 104 -522 "
             "C40 -540 -40 -544 -100 -526 C-150 -520 -186 -512 -210 -506Z")
    veins = "".join(f'<path d="M30 -650 Q{x * .5 + 15:.0f} {y - 40} {x} {y}" stroke="{LEAF_D}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>'
                    for x, y in ((-170, -514), (-90, -530), (0, -540), (100, -526), (190, -508), (250, -492)))
    drops = "".join(f'<g id="{pid}-dr{k}"><path d="M{x} {y} c8 14 12 22 12 28 a12 12 0 0 1 -24 0 c0 -6 4 -14 12 -28z" fill="{WATER}" stroke="#2f7fb0" stroke-width="4"/></g>'
                    for k, (x, y) in enumerate(((-206, -500), (-120, -520), (180, -514), (258, -480))))
    return (f'<g id="{pid}-leaf"><path d="M{hx} {hy} L54 -600" stroke="{STALK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="{shape}" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-150 -560 C-80 -640 40 -670 120 -650" stroke="{LEAF_L}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'{veins}<path d="M30 -650 L54 -600" stroke="{LEAF_D}" stroke-width="8" stroke-linecap="round"/>{drops}</g>')


def orangutan(pid, c=LULU, pose="down"):
    ln = c["line"]
    legs = (f'<g id="{pid}-legs">' + _limb("M-44 -100 C-80 -74 -88 -42 -74 -16", c, 40) + _limb("M44 -100 C80 -74 88 -42 74 -16", c, 40)
            + f'<ellipse cx="-84" cy="-8" rx="42" ry="18" fill="{c["dark"]}" stroke="{ln}" stroke-width="7"/><ellipse cx="84" cy="-8" rx="42" ry="18" fill="{c["dark"]}" stroke="{ln}" stroke-width="7"/></g>')
    torso = (_ol('<ellipse cx="0" cy="-180" rx="112" ry="116"/>', ln, 8) + f'<ellipse cx="0" cy="-180" rx="112" ry="116" fill="{c["fur"]}"/>'
             f'<ellipse cx="0" cy="-158" rx="64" ry="76" fill="{c["light"]}"/>'
             + "".join(f'<path d="M{x} {y} q{dx} 8 {dx * 1.4:.0f} 26" stroke="{c["dark"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                       for x, y, dx in ((-70, -250, -10), (-88, -190, -12), (70, -250, 10), (88, -190, 12), (-40, -100, -8), (40, -100, 8))))
    if pose == "hang":
        dl, dr, hl, hr = "M-84 -238 C-130 -320 -118 -460 -84 -540", "M84 -238 C130 -320 118 -460 84 -540", (-84, -556, True), (84, -556, True)
        fl = [(-128, -330, -22, -6), (-124, -420, -22, 0), (128, -330, 22, -6), (124, -420, 22, 0)]
    else:
        dl, hl = "M-84 -238 C-160 -222 -184 -140 -166 -50", (-164, -34, False)
        fl = [(-160, -200, -24, 8), (-176, -130, -24, 6), (-176, -76, -22, 4)]
        if pose == "leaf":
            dr, hr = "M84 -238 C170 -270 168 -400 104 -466", (100, -478, True)
            fl += [(160, -300, 24, 0), (154, -390, 22, -6)]
        else:
            dr, hr = "M84 -238 C160 -222 184 -140 166 -50", (164, -34, False)
            fl += [(160, -200, 24, 8), (176, -130, 24, 6), (176, -76, 22, 4)]
    al = f'<g id="{pid}-al">{_limb(dl, c)}{_fringe([f for f in fl if f[0] < 0], c)}{_hand(*hl[:2], c, hl[2])}</g>'
    ar = f'<g id="{pid}-ar">{_limb(dr, c)}{_fringe([f for f in fl if f[0] > 0], c)}{_hand(*hr[:2], c, hr[2])}</g>'
    head_sh = '<circle cx="0" cy="-352" r="92"/><circle cx="-80" cy="-326" r="36"/><circle cx="80" cy="-326" r="36"/>'
    tufts = "M-30 -436 q-8 -34 10 -48 M0 -442 q2 -40 24 -50 M28 -434 q16 -28 36 -30"
    eL, eR = (-25, -366), (25, -366)
    shut = (f'<g id="{pid}-shut" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{c["face"]}"/><path d="M{x - 13} {y + 1} q13 11 26 0" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in (eL, eR)) + '</g>')
    head = (f'<g id="{pid}-neck">'
            f'<path d="{tufts}" stroke="{ln}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            + _ol(head_sh, ln, 8)
            + f'<path d="{tufts}" stroke="{c["fur"]}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-80" cy="-326" r="36" fill="{c["fur"]}"/><circle cx="80" cy="-326" r="36" fill="{c["fur"]}"/><circle cx="0" cy="-352" r="92" fill="{c["fur"]}"/>'
            f'<ellipse cx="-30" cy="-414" rx="30" ry="12" fill="#fff" opacity=".22" transform="rotate(-16 -30 -414)"/>'
            f'<ellipse cx="0" cy="-362" rx="62" ry="44" fill="{c["face"]}"/><ellipse cx="0" cy="-314" rx="56" ry="40" fill="{c["muz"]}"/>'
            + eye(f"{pid}-eyeL", *eL, 16, iris="#3a2210", lid=c["face"]) + eye(f"{pid}-eyeR", *eR, 16, iris="#3a2210", lid=c["face"]) + shut
            + f'<path id="{pid}-browL" d="M-46 -392 q20 -12 40 -2" stroke="{c["dark"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + f'<path id="{pid}-browR" d="M46 -392 q-20 -12 -40 -2" stroke="{c["dark"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="-46" cy="-318" rx="13" ry="8" fill="#ff8fb1" opacity=".65"/><ellipse cx="46" cy="-318" rx="13" ry="8" fill="#ff8fb1" opacity=".65"/>'
            + f'<circle cx="-8" cy="-328" r="4.5" fill="{ln}"/><circle cx="8" cy="-328" r="4.5" fill="{ln}"/>'
            + f'<g id="{pid}-jaw" opacity="0"><path d="M-22 -304 Q0 -266 22 -304Z" fill="#8a2f3f" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>'
            + f'<path d="M-28 -308 h56 v7 h-56Z" fill="{c["muz"]}"/>' + _mouth(pid, 0, -304, 50, ln, 6) + '</g>')
    leaf = _leaf_umbrella(pid) if pose == "leaf" else ""
    sh = '<ellipse cx="0" cy="4" rx="140" ry="16" fill="#000" opacity=".13"/>' if pose != "hang" else ""
    body = f'<g id="{pid}-body">{legs}{al}{torso}{ar}{head}{leaf}</g>'
    if pose == "hang": body = f'<g id="{pid}-swing">{body}</g>'
    return f'<g id="{pid}">{sh}{body}</g>'


_R = dict(neck="0 -268", tail=None, ear=None, legs=None, hip=0, jaw=("y", 10), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
_PT = {"head": (0, -352), "eye": (0, -366), "body": (0, -190), "top": (0, -450), "feet": (0, 0), "all": (0, -230)}
for _k, _c, _p in (("orangutan", LULU, "down"), ("orangutan_leaf", LULU, "leaf"), ("orangutan_hang", LULU, "hang"),
                   ("orangutan_mom", MOM, "down"), ("orangutan_mom_leaf", MOM, "leaf")):
    art2.RIGS[_k] = dict(build=(lambda c, q: lambda p: orangutan(p, c, q))(_c, _p), **_R)
    kit.PT[_k] = dict(_PT, **({"top": (30, -690), "all": (20, -330)} if _p == "leaf" else {"top": (0, -570), "all": (0, -300)} if _p == "hang" else {}))
    kit.BOX[_k] = {"down": (-210, 210, -460), "leaf": (-220, 270, -720), "hang": (-180, 180, -580)}[_p]


# ------------------------------------------------------------------ the rainy treetops
def _up(col): return f'<rect x="-500" y="-1900" width="2920" height="1010" fill="{col}"/>'


def bg_canopy_rain(p):
    """The treetops in the rain: the canopy's branch and leaves, a grey sky, rain clouds, the rain falling behind the actors."""
    _, mid, near = art2.bg_canopy(p)
    far = (_up("#9fb2c0") + art._sky(p, "#9fb2c0", "#dfe7ea", y1=1300)
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#86b592"/>' for x, y, rx, ry in ((200, 1000, 420, 200), (980, 1060, 460, 210), (1760, 1010, 420, 200)))
           + "".join(f'<g transform="translate({x} {y}) scale({s})">{R3.cloud(f"{p}_cl{k}", "#a8b6c4", "#8e9daf")}</g>'
                     for k, (x, y, s) in enumerate(((260, 120, 1.1), (900, 60, 1.3), (1600, 140, 1.2), (2150, 80, 1.0), (-300, 90, 1.0)))))
    sw = {"#3f9e5c": "#378f55", "#4fb56c": "#45a463", "#2f8a4c": "#2a7c45", "#57c078": "#4fae6d"}
    for a, b in sw.items(): mid = mid.replace(a, b); near = near.replace(a, b)
    rain = f'<g transform="translate(-500 -1300)" opacity=".85"><g id="{p}_rn">{R3.rain(p + "_rnin", 3400, 3200)}</g></g>'
    tint = '<rect x="-3000" y="-3000" width="6000" height="6000" fill="#4a6a8a" opacity=".12"/>'
    return far, mid + tint + rain, near


art.BG.update({"canopy_rain": bg_canopy_rain})
art.PLACE.update({"canopy_rain": "the treetops in the rain"})


# ------------------------------------------------------------------ props
def bigleaf(p):
    """one giant leaf on its stalk, lying flat (the stalk's end at 0, 0)"""
    return (f'<g id="{p}"><path d="M0 0 L60 -20" stroke="{STALK}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M60 -20 C120 -130 330 -150 440 -40 C330 40 140 50 60 -20Z" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M60 -20 C200 -50 330 -46 440 -40" stroke="{LEAF_D}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {y0} q30 {dy} 60 {dy * 1.6:.0f}" stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
                      for x, y0, dy in ((140, -36, -40), (240, -42, -44), (330, -42, -34), (140, -36, 30), (240, -42, 34), (330, -42, 26)))
            + f'<path d="M120 -80 C200 -116 300 -112 370 -84" stroke="{LEAF_L}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/></g>')


def _branch(d, w=22, col="#7a5632", ln="#4a3220"):
    return f'<path d="{d}" stroke="{ln}" stroke-width="{w + 12}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def _tuft(x, y, r=40, cols=("#3f9e5c", "#57c078")):
    return "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="{r}" ry="{r * .55:.0f}" fill="{cols[k % 2]}" transform="rotate({rot} {x + dx} {y + dy})"/>'
                   for k, (dx, dy, rot) in enumerate(((-26, 0, -20), (22, -8, 18), (0, 14, 0))))


def nest(p, roof=True):
    """a round nest of bent leafy branches (bottom middle at 0, 0): the front rim the sleeper sinks into"""
    parts = [("M-280 -110 C-200 -10 200 -10 280 -110", (-250, -112), (250, -112)),
             ("M-270 -60 C-150 20 150 20 270 -60", (-150, -30), (160, -26)),
             ("M-240 -150 C-160 -40 60 -30 160 -80", (-210, -150), (40, -60)),
             ("M240 -150 C160 -40 -60 -30 -160 -80", (210, -150), (-40, -60)),
             ("M-200 -20 C-100 40 100 40 200 -20", (-60, 10), (90, 6)),
             ("M-290 -120 C-260 -60 -220 -30 -160 -10", (-280, -96), (260, -90))]
    out = ""
    for k, (d, t1, t2) in enumerate(parts):
        out += f'<g id="{p}-b{k}">{_branch(d, 20)}{_tuft(*t1, 38)}{_tuft(*t2, 34)}</g>'
    rf = (f'<g id="{p}-roof" opacity="0">' + _branch("M-250 -110 C-262 -260 -270 -380 -262 -470", 14) + _branch("M250 -110 C262 -260 270 -380 262 -470", 14)
          + f'<path d="M-320 -470 C-220 -610 220 -620 320 -480 C220 -510 -220 -510 -320 -470Z" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="9" stroke-linejoin="round"/>'
          f'<path d="M-280 -480 C-100 -566 120 -566 300 -486" stroke="{LEAF_D}" stroke-width="6" fill="none"/></g>') if roof else ""
    return f'<g id="{p}">{out}{rf}</g>'


def _card(w=960, h=640, col="#fffaf0"):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="44" fill="{col}" stroke="{INK}" stroke-width="10"/>'


def _ring(pid, cx, cy, rx, ry, col="#ff5d8f"):
    return f'<ellipse id="{pid}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="12" stroke-dasharray="26 14" opacity="0"/>'


def _mini(pid, x, y, s, c=LULU, pose="down", sleep=False):
    o = orangutan(pid, c, pose)
    if sleep: o = o.replace(f'id="{pid}-shut" opacity="0"', f'id="{pid}-shut" opacity="1"')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def treeboard(p):
    """a tall rainforest tree, a little orangutan high in its crown, the ground far below"""
    tree = ('<path d="M-60 270 C-50 120 -44 -60 -40 -170 L40 -170 C44 -60 50 120 60 270Z" fill="#8a6238" stroke="#4a3220" stroke-width="8"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="#25693a" stroke-width="6"/>' for x, y, rx, ry, c in
                      ((-150, -170, 170, 90, "#3f9e5c"), (150, -175, 170, 90, "#3f9e5c"), (0, -230, 220, 90, "#4fb56c")))
            + _branch("M-30 -150 C-90 -150 -160 -140 -230 -150", 16) + _branch("M30 -140 C100 -140 170 -132 240 -142", 16))
    ground = ('<path d="M-470 270 L470 270 L470 310 C200 312 -200 312 -470 310Z" fill="#5cb86a"/>'
              + "".join(f'<path d="M{x} 270 l-8 -24 M{x + 10} 270 l6 -26" stroke="#3f9450" stroke-width="6" stroke-linecap="round"/>' for x in (-380, -250, 150, 300, 400)))
    arrow = (f'<g id="{p}-arrow"><path d="M300 230 L300 -120" stroke="#ff7a3c" stroke-width="16" stroke-linecap="round" stroke-dasharray="4 30"/>'
             f'<path d="M270 -100 L300 -150 L330 -100Z" fill="#ff7a3c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
    return (f'<g id="{p}">{_card(960, 660, "#e9f8ff")}<g transform="translate(0 6)">{ground}{tree}{_mini(p + "-o", -150, -136, .34)}{arrow}'
            f'{_ring(p + "-rtop", -150, -220, 120, 120)}</g></g>')


def armboard(p):
    """an orangutan standing: her arm reaches down to her feet, next to her short leg"""
    return (f'<g id="{p}">{_card(960, 640, "#fff4e6")}<path d="M-460 250 L460 250" stroke="#d9c7a8" stroke-width="8"/>'
            f'{_mini(p + "-o", 0, 250, 1.0)}'
            f'{_ring(p + "-rarm", -168, -130, 66, 150, "#ff5d8f")}{_ring(p + "-rleg", 78, 200, 64, 60, "#2f80ed")}</g>')


def umbrellaboard(p):
    """an orangutan under her leaf umbrella, rain above, drops running off the edges"""
    streaks = "".join(f'<path d="M{x} {y} l-10 40" stroke="{WATER}" stroke-width="7" stroke-linecap="round"/>'
                      for x, y in ((-380, -290), (-260, -250), (-140, -296), (-20, -280), (100, -300), (220, -262), (340, -290), (-320, -200), (300, -190), (-420, -120), (420, -110)))
    drops = "".join(f'<g id="{p}-drop{k}"><path d="M{x} {y} c8 14 12 22 12 28 a12 12 0 0 1 -24 0 c0 -6 4 -14 12 -28z" fill="{WATER}" stroke="#2f7fb0" stroke-width="4"/></g>'
                    for k, (x, y) in enumerate(((-190, -20), (240, -10), (-196, 60))))
    return (f'<g id="{p}">{_card(960, 640, "#e3eef6")}{streaks}<path d="M-460 270 L460 270" stroke="#9fb2c0" stroke-width="8"/>'
            f'{_mini(p + "-o", 0, 272, .74, pose="leaf")}{drops}{_ring(p + "-rleaf", 20, -150, 230, 90)}</g>')


def nestboard(p):
    """night: a nest high in a tree with a sleeping orangutan, a moon; below, three little nests, one for each night"""
    sky = _card(960, 660, "#2f3d6e") + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff3b0"/>' for x, y, r in ((-380, -250, 6), (-260, -200, 4), (180, -270, 5), (380, -180, 6), (-60, -280, 4), (300, -60, 4)))
    moon = '<circle cx="330" cy="-220" r="56" fill="#fff3b0"/><circle cx="356" cy="-238" r="50" fill="#2f3d6e"/>'
    crown = ("".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((-120, -90, 230, 110, "#2f7a4a"), (90, -110, 210, 100, "#348552")))
             + _branch("M-330 40 C-150 30 60 30 260 20", 22, "#7a5632"))
    big = f'<g transform="translate(-40 30) scale(.62)">{_mini(p + "-o", 0, -40, .62, sleep=True)}{nest(p + "-nb", roof=False)}</g>'
    small = ""
    for k, x in enumerate((-260, 0, 260), 1):
        small += (f'<g id="{p}-n{k}"><g transform="translate({x} 250) scale(.26)">{nest(f"{p}-ns{k}", roof=False)}</g>'
                  f'<circle cx="{x + 70}" cy="182" r="20" fill="#fff3b0"/><circle cx="{x + 80}" cy="176" r="18" fill="#2f3d6e"/></g>')
    return f'<g id="{p}">{sky}{moon}{crown}{big}{_ring(p + "-rnest", -40, -10, 190, 110, "#ffd23f")}{small}</g>'
