"""Pictures for za_ep30 "Can Clover Find the Hen's Eggs?" (Dec 4 2026). New places, kinds and props only: no character, place or older prop is drawn
differently (Clover is art2.lamb as it is; the farm, the hay yard, the trough and the barn by day are art2 / art_za_ep18's places as they are).

Places:
  "nook"       the quiet corner behind the red barn: the barn's plank wall on the right, tall grass, a bush, and an old wooden crate lined with straw
               (the BACK of the crate and the straw bed are in the ground layer at x 1380, y 925, so the hen sits in front of them; the front rim is the prop nest_front).
  "nook_gold"  the same corner when the sun is low.
Kinds (registered into art2.RIGS, kit.PT, kit.BOX):
  "hen"        Penny the hen, side view, facing right: a ginger body, a cream chest, a red comb and wattle, a fan tail, two thin legs.
               Parts: -neck (the head: nods, pecks), -wing, -tail, -jaw (the lower beak), -eye (-lid), -brow, -smile / -frown (empty: a beak does not smile).
  "hen_sit"    the same hen sitting: no legs, the body 50 lower (her underside at y = 0).
Props:
  nest_front(p)  the front of the nest: the crate's low front board and a rim of straw. Anchored at the middle of its foot (put it at the crate: 1380, 950).
  eggs(p)        five cream eggs in a row, #<p>-e0 .. -e4 (left to right). Anchored at the middle of their foot.
  egg(p)         one big egg. Anchored at its middle.
  tallgrass(p)   a clump of tall grass (it hides the nest; it can be moved aside). Anchored at its foot.
  feather(p)     one soft white feather. Anchored at its middle.
  bucket(p)      an old tin bucket lying on its side, the open end to the LEFT. Anchored at its foot.
  cat(p)         Coco the cat, curled up asleep: grey with stripes; #<p>-zz (the little z's), #<p>-body (breathes). Anchored at her foot.
  door(p)        the big wooden barn door (it slides). Anchored at the middle of its foot.
  chick(p)       a chick peeping out of a cracked egg. Anchored at its foot.
  calendar(p)    a calendar page with a big 21. Anchored at its middle.
  notes(p)       two music notes. Anchored at their middle.
  cross(p)       a red X. Anchored at its middle.
  card(p)        a white rounded card (a thought picture's ground). Anchored at its middle.
  warm(p)        soft orange warmth lines rising. Anchored at their foot.
"""
import art, art2, kit
import art_za_ep16 as A16            # registers lamb, the sheep, the meadow / barn places and helpers
from art import eye, INK
from art2 import _ol

HEN = {"fill": "#f2a65a", "shade": "#d9853a", "belly": "#ffe6c0", "line": "#7a3f18", "beak": "#ffb52e", "beak_d": "#e08a14", "leg": "#e08a14", "comb": "#e8443a"}
FONT = 'font-family="Fredoka, Nunito, sans-serif" font-weight="700"'


# ------------------------------------------------------------------ kinds
def hen(pid, sit=False, c=HEN):
    ln = c["line"]
    legs = "" if sit else "".join(f'<path d="M{x} -64 L{x} -8 M{x} -8 l-20 8 M{x} -8 l4 10 M{x} -8 l24 7" stroke="{c["leg"]}" stroke-width="11" fill="none" stroke-linecap="round"/>' for x in (-26, 34))
    tail_sh = '<path d="M-92 -190 Q-150 -300 -214 -322 Q-196 -270 -224 -246 Q-190 -226 -206 -186 Q-160 -180 -104 -130Z"/>'
    tail = f'<g id="{pid}-tail">{_ol(tail_sh, ln, 7)}<g fill="{c["shade"]}">{tail_sh}</g></g>'
    body_sh = '<ellipse cx="0" cy="-150" rx="122" ry="100"/><path d="M40 -230 Q60 -300 70 -330 L130 -300 Q124 -230 112 -180Z"/>'
    body = (_ol(body_sh, ln, 7) + f'<g fill="{c["fill"]}">{body_sh}</g>'
            f'<ellipse cx="44" cy="-124" rx="70" ry="66" fill="{c["belly"]}"/>'
            + "".join(f'<path d="M{x - 14} {y} q14 14 28 0" stroke="{c["shade"]}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((30, -150), (66, -124), (34, -100))))
    wing = (f'<g id="{pid}-wing"><ellipse cx="-30" cy="-156" rx="72" ry="46" fill="{c["shade"]}" stroke="{ln}" stroke-width="7" transform="rotate(16 -30 -156)"/>'
            f'<path d="M-74 -134 q12 16 30 12 M-46 -126 q12 14 28 10 M-18 -122 q10 12 24 8" stroke="{c["fill"]}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    hx, hy, hr = 100, -300, 60
    comb_sh = f'<circle cx="{hx - 26}" cy="{hy - 56}" r="18"/><circle cx="{hx}" cy="{hy - 68}" r="21"/><circle cx="{hx + 26}" cy="{hy - 54}" r="17"/>'
    bx, by = hx + hr - 8, hy + 8
    head = (f'<g id="{pid}-neck">' + _ol(comb_sh, ln, 6) + f'<g fill="{c["comb"]}">{comb_sh}</g>'
            + _ol(f'<circle cx="{hx}" cy="{hy}" r="{hr}"/>', ln, 7) + f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c["fill"]}"/>'
            f'<ellipse cx="{hx - 22}" cy="{hy - 30}" rx="20" ry="10" fill="#fff" opacity=".3" transform="rotate(-24 {hx - 22} {hy - 30})"/>'
            f'<ellipse cx="{bx - 2}" cy="{by + 44}" rx="13" ry="22" fill="{c["comb"]}" stroke="{ln}" stroke-width="5"/>'
            + eye(f"{pid}-eye", hx + 16, hy - 8, 23, lid=c["fill"])
            + f'<path id="{pid}-brow" d="M{hx - 8} {hy - 38} q22 -14 46 -2" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{hx + 26}" cy="{hy + 26}" rx="12" ry="8" fill="#ff8fb1" opacity=".8"/>'
            f'<g id="{pid}-jaw"><path d="M{bx} {by + 4} L{bx + 40} {by + 6} L{bx + 2} {by + 22}Z" fill="{c["beak_d"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>'
            f'<path d="M{bx} {by - 18} L{bx + 54} {by + 4} L{bx} {by + 10}Z" fill="{c["beak"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/>'
            f'<g id="{pid}-smile"></g><g id="{pid}-frown" opacity="0"></g></g>')
    sh = '' if sit else '<ellipse cx="0" cy="3" rx="110" ry="13" fill="#000" opacity=".13"/>'
    inner = f'{sh}{legs}{tail}{body}{wing}{head}'
    if sit: inner = f'<g transform="translate(0 50)">{inner}</g>'
    return f'<g id="{pid}">{inner}</g>'


_HR = dict(neck="70 -240", tail="-100 -180", ear=None, legs=None, hip=0, jaw=("rot", 18, "152 -288"), eyes=["eye"], brows=["brow"])
art2.RIGS["hen"] = dict(_HR, build=lambda p: hen(p))
art2.RIGS["hen_sit"] = dict(_HR, build=lambda p: hen(p, sit=True))       # the pivots are inside the moved group: the same numbers
kit.PT["hen"] = {"head": (100, -300), "eye": (116, -308), "body": (0, -150), "top": (100, -390), "beak": (200, -290), "feet": (0, 0), "all": (0, -190)}
kit.PT["hen_sit"] = {k: (x, y + 50) for k, (x, y) in kit.PT["hen"].items()}
kit.BOX["hen"] = (-230, 215, -395); kit.BOX["hen_sit"] = (-230, 215, -345)


# ------------------------------------------------------------------ places
NEST = (1380, 925)      # where the hen sits in "nook"


def _crate_back(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-200" y="-150" width="400" height="170" rx="14" fill="#a8774a" stroke="{INK}" stroke-width="10"/>'
            '<path d="M-200 -96 H200 M-200 -40 H200" stroke="#8a5a34" stroke-width="8"/><rect x="-176" y="-128" width="352" height="140" rx="10" fill="#7a4f2a"/>'
            '<path d="M-176 12 Q-120 -50 -60 -30 Q0 -64 60 -30 Q120 -52 176 12Z" fill="#f0cf6a"/>'
            '<path d="M-130 -10 q30 -26 60 -20 M-20 -22 q30 -22 62 -8 M70 -16 q30 -16 60 4" stroke="#b08a2c" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def bg_nook(p, gold=False):
    sky = A16._sky_gold(p, (360, 520)) if gold else A16._sky_day(p)
    far = sky + '<path d="M-500 700 C0 600 500 660 900 630 S1700 600 2420 690 L2420 820 L-500 820Z" fill="#a8e08a"/>'
    wall = ('<rect x="1010" y="-900" width="1500" height="1790" fill="#e2574c"/>'
            + "".join(f'<rect x="{x}" y="-900" width="8" height="1790" fill="#c9463c"/>' for x in range(1130, 2500, 120))
            + '<rect x="990" y="-900" width="44" height="1790" fill="#ffffff"/><rect x="1010" y="836" width="1500" height="50" fill="#ffffff"/>'
            '<g transform="translate(1760 300)"><rect x="-150" y="-130" width="300" height="260" rx="16" fill="#ffffff"/><rect x="-124" y="-104" width="248" height="208" rx="8" fill="#7a2f2a"/>'
            '<path d="M0 -104 V104 M-124 0 H124" stroke="#ffffff" stroke-width="18"/></g>')
    bush = ('<g transform="translate(420 850)"><circle cx="-150" cy="-70" r="110" fill="#4f9a3c"/><circle cx="0" cy="-130" r="140" fill="#5aaa46"/><circle cx="160" cy="-70" r="110" fill="#4f9a3c"/>'
            '<circle cx="-60" cy="-150" r="16" fill="#ff7aa2"/><circle cx="90" cy="-110" r="16" fill="#ff7aa2"/><circle cx="-170" cy="-60" r="16" fill="#ffffff"/></g>')
    fence = ("".join(f'<rect x="{x}" y="716" width="18" height="100" rx="6" fill="#f2e6c8"/>' for x in range(-460, 980, 130))
             + '<rect x="-480" y="736" width="1480" height="16" rx="6" fill="#f2e6c8"/><rect x="-480" y="778" width="1480" height="16" rx="6" fill="#f2e6c8"/>')
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence + wall + bush
    near = ('<rect x="-500" y="870" width="2920" height="1200" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((120, 1050, 1.1), (640, 1064, 1.0), (980, 1040, 1.1), (1820, 1050, 1.2)))
            + A16._flowers(((300, 1020, 11, "#fff"), (820, 1050, 11, "#ffd23f"), (1900, 1000, 11, "#fff")))
            + _crate_back(*NEST))
    if gold: return far, mid + A16.GOLD, near + A16.GOLD
    return far, mid, near


art.BG.update({"nook": bg_nook, "nook_gold": lambda p: bg_nook(p, True)})
art.PLACE.update({"nook": "the quiet corner behind the barn", "nook_gold": "the quiet corner when the sun is low"})


# ------------------------------------------------------------------ props
def nest_front(p):
    straw = "M-196 0 Q-190 -66 -120 -60 Q-70 -84 -10 -62 Q50 -86 110 -60 Q186 -68 196 0Z"
    return (f'<g id="{p}"><rect x="-200" y="-34" width="400" height="60" rx="12" fill="#a8774a" stroke="{INK}" stroke-width="10"/><path d="M-200 -4 H200" stroke="#8a5a34" stroke-width="8"/>'
            f'<g transform="translate(0 -30)"><path d="{straw}" fill="#f0cf6a" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            '<path d="M-150 -18 q30 -30 64 -22 M-40 -26 q34 -28 70 -12 M60 -22 q36 -24 70 0 M-100 -6 q20 -12 44 -8 M10 -8 q24 -12 50 -4" stroke="#b08a2c" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M-196 -40 l-30 -22 M196 -40 l32 -18 M-150 -58 l-14 -30 M150 -58 l16 -28" stroke="#d9b24a" stroke-width="9" stroke-linecap="round"/></g></g>')


def _egg(x, y, rx=30, ry=38, i=None, p=""):
    g = (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff4dc" stroke="{INK}" stroke-width="{max(6, rx * .2):.0f}"/>'
         f'<ellipse cx="{x - rx * .3:.0f}" cy="{y - ry * .4:.0f}" rx="{rx * .24:.0f}" ry="{ry * .2:.0f}" fill="#ffffff" transform="rotate(-24 {x - rx * .3:.0f} {y - ry * .4:.0f})"/>')
    return f'<g id="{p}-e{i}">{g}</g>' if i is not None else g


def eggs(p):
    return f'<g id="{p}">' + "".join(_egg(x, y, i=k, p=p) for k, (x, y) in enumerate(((-124, -40), (-62, -46), (0, -42), (62, -47), (124, -40)))) + '</g>'


def egg(p):
    return f'<g id="{p}">' + _egg(0, 0, 120, 152) + '</g>'


def tallgrass(p):
    bl = [(-130, -10, -170, -230), (-96, 0, -100, -300), (-60, -6, -84, -250), (-28, 0, -20, -330), (6, -4, 24, -270), (40, 0, 66, -320), (74, -6, 110, -240), (108, 0, 170, -280), (136, -8, 196, -200)]
    d = " ".join(f"M{x} 0 Q{x + c} -140 {tx} {ty}" for x, c, tx, ty in bl)
    return (f'<g id="{p}"><path d="{d}" stroke="#2f7a34" stroke-width="34" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#5fb84c" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<path d="M-150 0 H150" stroke="#5fb84c" stroke-width="26" stroke-linecap="round"/></g>')


def feather(p):
    return (f'<g id="{p}"><g transform="rotate(-28)"><path d="M0 110 Q-70 30 -44 -60 Q-20 -130 0 -150 Q20 -130 44 -60 Q70 30 0 110Z" fill="#ffffff" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M0 150 V-120" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M0 60 l-34 -30 M0 10 l-40 -30 M0 -40 l-32 -28 M0 60 l34 -30 M0 10 l40 -30 M0 -40 l32 -28" stroke="#d6dde6" stroke-width="7" stroke-linecap="round"/></g></g>')


def bucket(p):
    return (f'<g id="{p}"><path d="M-150 -200 L96 -160 L96 -30 L-150 6Z" fill="#aab4c0" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            '<path d="M-70 -186 L-70 -8 M20 -172 L20 -20" stroke="#8d98a6" stroke-width="10"/><path d="M96 -160 Q126 -96 96 -30" stroke="#8d98a6" stroke-width="10" fill="none"/>'
            f'<ellipse cx="-150" cy="-97" rx="48" ry="103" fill="#4a525e" stroke="{INK}" stroke-width="10"/><ellipse cx="-142" cy="-97" rx="27" ry="74" fill="#2f353e"/>'
            f'<path d="M-150 -200 Q-60 -300 20 -172" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/></g>')


def cat(p, c="#9aa3ad", d="#6f7884"):
    zz = "".join(f'<text x="{x}" y="{y}" {FONT} font-size="{s}" fill="#5b8fd0" stroke="#ffffff" stroke-width="6" paint-order="stroke">z</text>' for x, y, s in ((120, -190, 50), (160, -240, 64), (206, -300, 80)))
    return (f'<g id="{p}"><ellipse cx="0" cy="2" rx="170" ry="12" fill="#000" opacity=".12"/><g id="{p}-body">'
            f'<path d="M-150 0 Q-190 -20 -230 -40" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M-150 -4 Q-190 -20 -230 -40" stroke="{c}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            f'<path d="M-214 -44 l14 22" stroke="{d}" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="-10" cy="-78" rx="160" ry="80" fill="{c}" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M-90 -150 q10 30 0 54 M-40 -156 q10 30 0 56 M10 -154 q10 30 0 52" stroke="{d}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M44 -112 L52 -176 L96 -134Z M150 -128 L176 -182 L190 -112Z" fill="{c}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<ellipse cx="116" cy="-76" rx="84" ry="68" fill="{c}" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M72 -84 q16 14 32 0 M126 -84 q16 14 32 0" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M108 -58 l8 8 l8 -8Z" fill="#ff8fb1" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M104 -40 q12 10 12 -8 q0 18 12 8" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M60 -50 h-40 M62 -38 l-38 10 M172 -50 h40 M170 -38 l38 10" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
            f'</g><g id="{p}-zz">{zz}</g></g>')


def door(p):
    planks = "".join(f'<path d="M{x} -640 V0" stroke="#7a4f2a" stroke-width="8"/>' for x in (-126, -42, 42, 126))
    return (f'<g id="{p}"><rect x="-216" y="-646" width="432" height="646" rx="10" fill="#9a6a3e" stroke="{INK}" stroke-width="12"/>{planks}'
            '<path d="M-200 -590 H200 M-200 -60 H200 M-196 -70 L196 -580" stroke="#6a4424" stroke-width="34" stroke-linecap="round"/>'
            f'<circle cx="-160" cy="-320" r="22" fill="#ffd23f" stroke="{INK}" stroke-width="8"/></g>')


def chick(p):
    return (f'<g id="{p}"><g id="{p}-ch"><circle cx="0" cy="-150" r="78" fill="#ffd94a" stroke="{INK}" stroke-width="9"/>'
            f'<circle cx="-26" cy="-164" r="12" fill="{INK}"/><circle cx="26" cy="-164" r="12" fill="{INK}"/><circle cx="-22" cy="-168" r="4" fill="#fff"/><circle cx="30" cy="-168" r="4" fill="#fff"/>'
            f'<path d="M-16 -140 L16 -140 L0 -116Z" fill="#ff8a3d" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-50" cy="-136" rx="12" ry="8" fill="#ff8fb1" opacity=".8"/><ellipse cx="50" cy="-136" rx="12" ry="8" fill="#ff8fb1" opacity=".8"/></g>'
            f'<path d="M-110 -110 L-70 -140 L-36 -104 L0 -140 L36 -104 L70 -140 L110 -110 Q116 0 0 0 Q-116 0 -110 -110Z" fill="#fff4dc" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>')


def calendar(p):
    return (f'<g id="{p}"><rect x="-150" y="-170" width="300" height="340" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="12"/>'
            f'<path d="M-150 -90 V-144 Q-150 -170 -124 -170 H124 Q150 -170 150 -144 V-90Z" fill="#e8443a" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<circle cx="-80" cy="-170" r="16" fill="#b0b6c8" stroke="{INK}" stroke-width="7"/><circle cx="80" cy="-170" r="16" fill="#b0b6c8" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="110" text-anchor="middle" {FONT} font-size="210" fill="{INK}">21</text></g>')


def notes(p):
    n = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="30" ry="22" fill="{INK}" transform="rotate(-20 {x} {y})"/><path d="M{x + 26} {y - 6} V{y - 130}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    return f'<g id="{p}">{n(-60, 50)}{n(50, 30)}<path d="M-34 -80 L76 -100 V-70 L-34 -50Z" fill="{INK}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>'


def cross(p):
    return (f'<g id="{p}"><path d="M-60 -60 L60 60 M60 -60 L-60 60" stroke="{INK}" stroke-width="52" stroke-linecap="round"/><path d="M-60 -60 L60 60 M60 -60 L-60 60" stroke="#e8443a" stroke-width="32" stroke-linecap="round"/></g>')


def card(p):
    return f'<g id="{p}"><rect x="-560" y="-190" width="1120" height="380" rx="60" fill="#ffffff" stroke="{INK}" stroke-width="12" opacity=".96"/></g>'


def warm(p):
    w = "M0 0 q-18 -26 0 -52 q18 -26 0 -52"
    return (f'<g id="{p}">' + "".join(f'<path d="{w}" transform="translate({x} {y})" stroke="#ff8a3d" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>'
                                      for x, y in ((-110, 0), (-36, -22), (40, -22), (112, 0))) + '</g>')
