"""Pictures for zc_ep65 "How Do Ducks Stay Dry in the Pond?" (Farm week, Jan 2 2027). New places and props only: no character, place or older prop
is drawn differently (Clover is art2.lamb; "lamb_wet" is the same drawing in rain-grey colours with water drops on her wool; Pearl is art_za_ep62's
white duck with new poses; the pond and the barn are art_za_ep62's in rain colours).

Kinds: "lamb_wet" (registered into art2.RIGS, kit.PT, kit.BOX).
Props (drawn IN FRONT of the actors):
  preen(p, feet)   Pearl with her neck bent back and her beak at the base of her tail; facing right, same size as art_za_ep62.mamaduck. Parts -b,
                   -wing, -pn (neck and head, rotate round (84 -80): -8 = down at the tail, +16 = along the back), -lids. feet=True: on y 0.
  dabble(p)        a duck tail-up in the water (only the back half shows), anchored at the water line. -k the body (rock it), -fa / -fb the feet.
  beads(p)         three fat round water beads on a duck's back (-d0..-d2), anchored like mamaduck.
  bigleaf(p)       a tall plant with one big leaf bending over to the right: an umbrella for Milo. Anchored at its foot; the leaf is about 300 above.
  wetdrops(p)      six drops that fly off a shaking lamb (-d0..-d5), anchored at the middle of her wool.
  fluff(p)         a tuft of wool on Clover's nose.
  downfeather(p)   one little curly fluffy feather, anchored at its middle, about 150 wide.
  wind(p)          three curly wind lines (-c0..-c2).
  zipboard(p)      board: a feather, and a round close-up of two rows of little hooks (-za, -zb) that slide together; -drop a bead on top.
  oilboard(p)      board: a duck's tail end close up with the golden oil spot (-spot) and the beak (-beak).
  coatboard(p)     board: a round close-up of a feather with a golden shine (-g), three beads (-d0..-d2) that slide off.
  downboard(p)     board: a round close-up, outside feathers on top, fluffy down underneath (-fl), warm orange air (-w0..-w4), beads on the outside.
  floatboard(p)    board: a duck on the water line with light-blue air bubbles in her feathers (-a0..-a5); -b bobs.
Places: "pond_dry" (pondside, its ground carried on further down), "pond_rain" (the same in the rain), "barn_rain" (the barn door in the rain, with a little roof beside the door), "bank" (the grassy bank, the pond
behind), rain = the group #<p>_rain in the backdrop (behind the characters), loop it with x -60, y 240.
"""
import random
import art, art2, kit
from art import INK
import art_za_ep16 as A16
import art_za_ep62 as A62
from art_zc_ep33 import RAIN, _recolor

LN = A62.WH["line"]
GOLD = "#ffc53a"


# ------------------------------------------------------------------ the wet lamb
WET = {**art2.LAMB, "wool": "#dbe3ea", "shade": "#a3b4c2"}


def _bead(x, y, r=16):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8fd6fb" stroke="#2f8fc8" stroke-width="{max(4, r // 5)}"/>'
            f'<circle cx="{x - r * .3:.1f}" cy="{y - r * .35:.1f}" r="{r * .28:.1f}" fill="#fff"/>')


def _tear(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -34 C16 -12 22 0 22 11 A22 22 0 0 1 -22 11 C-22 0 -16 -12 0 -34Z" fill="#8fd6fb" stroke="#2f8fc8" stroke-width="6"/>'
            f'<ellipse cx="-7" cy="6" rx="5" ry="8" fill="#fff"/></g>')


def lamb_wet(pid):
    s = art2.lamb(pid, WET)
    dr = "".join(_tear(x, y, k) for x, y, k in ((-176, -96, .9), (-96, -70, 1.1), (4, -66, 1.0), (96, -78, 1.1), (168, -116, .8), (-120, -300, .6), (40, -330, .6), (-20, -230, .6)))
    return s[:-4] + dr + "</g>"


art2.RIGS["lamb_wet"] = {**art2.RIGS["lamb"], "build": lamb_wet}
kit.PT["lamb_wet"] = kit.PT["lamb"]; kit.BOX["lamb_wet"] = kit.BOX["lamb"]


# ------------------------------------------------------------------ Pearl's new poses (the body is art_za_ep62._duck's)
def _body(p, c=A62.WH):
    return (f'<path d="M-130 -40 C-150 -80 -110 -112 -40 -108 C20 -106 60 -96 96 -70 C120 -40 104 -4 60 2 L-80 2 C-120 0 -140 -16 -130 -40Z" fill="{c["fill"]}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-128 -56 L-170 -92 L-118 -82Z" fill="{c["fill"]}" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
            f'<g id="{p}-wing"><path d="M-84 -50 Q-20 -84 40 -52 Q-10 -12 -84 -50Z" fill="{c["shade"]}" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/></g>')


RIP = '<path d="M-170 4 q34 -12 68 0 M-40 8 q34 -12 68 0 M80 4 q34 -12 68 0" stroke="#e6f6ff" stroke-width="7" fill="none" stroke-linecap="round"/>'


def _back_head(p, oil=False):
    """neck and head turned back over the body, the bill pointing down to the tail"""
    hx, hy = -44, -164
    return (f'<g id="{p}-pn"><path d="M84 -88 C112 -166 50 -196 {hx + 10} {hy - 6}" stroke="{LN}" stroke-width="88" fill="none"/>'
            f'<path d="M70 -52 L84 -88 C112 -166 50 -196 {hx + 10} {hy - 6}" stroke="#fff" stroke-width="72" fill="none" stroke-linejoin="round"/>'
            f'<circle cx="{hx}" cy="{hy}" r="50" fill="#fff" stroke="{LN}" stroke-width="8"/><path d="M{hx + 20} {hy - 41} L{hx + 64} {hy - 40} L{hx + 64} {hy + 24} L{hx + 20} {hy + 36}Z" fill="#fff"/>'
            f'<g transform="translate({hx} {hy}) rotate(-44)"><path d="M-44 -12 q-46 -4 -58 12 q26 18 58 14Z" fill="#ff9a3c" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/>'
            + (f'<path d="M-96 0 q10 14 30 14" stroke="{GOLD}" stroke-width="12" fill="none" stroke-linecap="round"/>' if oil else "") + '</g>'
            f'<circle cx="{hx - 4}" cy="{hy - 12}" r="10" fill="#2a2030"/><circle cx="{hx - 7}" cy="{hy - 16}" r="3.5" fill="#fff"/><circle cx="{hx + 12}" cy="{hy + 14}" r="11" fill="#ffc2c2" opacity=".8"/>'
            f'<g id="{p}-lids" opacity="0"><circle cx="{hx - 4}" cy="{hy - 12}" r="13" fill="#fff"/><path d="M{hx - 16} {hy - 11} q12 9 24 0" stroke="{LN}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')


def preen(p, feet=True):
    legs = (A62._foot(f"{p}-fl", -30, A62.WH) + A62._foot(f"{p}-fr", 30, A62.WH)) if feet else ""
    return f'<g id="{p}"><g id="{p}-b">{legs}<g transform="translate(0 {-70 if feet else 0})">{_body(p)}{_back_head(p)}</g></g>{"" if feet else RIP}</g>'


def dabble(p):
    foot = lambda n, x, a: f'<g id="{p}-{n}"><g transform="translate({x} -96) rotate({a})"><path d="M0 0 V-40" stroke="#ff8a2a" stroke-width="12" stroke-linecap="round"/><path d="M-4 -36 L-30 -62 L0 -56 L26 -66 L8 -34Z" fill="#ff8a2a" stroke="{LN}" stroke-width="5" stroke-linejoin="round"/></g></g>'
    return (f'<g id="{p}"><g id="{p}-k">{foot("fa", 84, 34)}{foot("fb", 62, 8)}'
            f'<path d="M-84 0 C-104 -80 -76 -170 -14 -208 L-26 -262 L26 -214 C78 -180 104 -80 84 0Z" fill="#fff" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-50 -40 Q-62 -110 -24 -160 Q4 -100 -50 -40Z" fill="{A62.WH["shade"]}" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/></g>'
            f'<path d="M-130 -6 Q0 -30 130 -6 L120 22 Q0 34 -120 22Z" fill="#6fc3ef"/><path d="M-150 2 q40 -18 80 -4 q70 -16 140 0 q40 -10 80 4" stroke="#e6f6ff" stroke-width="9" fill="none" stroke-linecap="round"/></g>')


def beads(p): return f'<g id="{p}">' + "".join(f'<g id="{p}-d{k}">{_bead(x, y, r)}</g>' for k, (x, y, r) in enumerate(((-92, -116, 15), (-42, -126, 19), (8, -122, 14)))) + '</g>'


def bigleaf(p):
    return (f'<g id="{p}"><path d="M0 0 C-10 -140 0 -260 70 -310" stroke="#3f8a34" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-l"><path d="M-40 -270 C0 -380 150 -400 260 -300 C280 -280 290 -262 292 -246 C220 -276 60 -286 -40 -270Z" fill="#5fae48" stroke="#2f6a28" stroke-width="9" stroke-linejoin="round"/>'
            '<path d="M-6 -290 C80 -330 180 -320 264 -268 M90 -318 l-6 34 M160 -318 l6 36" stroke="#3f8a34" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + _bead(60, -366, 12) + _bead(180, -350, 10) + '</g><path d="M0 -6 q-50 -50 -84 -40 q20 40 84 40 q40 -60 74 -44 q-14 40 -74 44Z" fill="#4f9a3c"/></g>')


def wetdrops(p): return f'<g id="{p}">' + "".join(f'<g id="{p}-d{k}">{_tear(x, y, s)}</g>' for k, (x, y, s) in enumerate(((-150, -40, 1.2), (-90, -120, 1.0), (-20, -150, 1.3), (60, -140, 1.0), (-170, 40, 1.0), (20, -90, .9)))) + '</g>'


def fluff(p):
    c = [(-20, 0, 20), (4, -12, 22), (24, 4, 18), (2, 10, 18)]
    return (f'<g id="{p}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r + 5}" fill="{LN}"/>' for x, y, r in c) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffaf0"/>' for x, y, r in c)
            + '<path d="M-14 0 q12 -14 24 0" stroke="#d8c8ae" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def downfeather(p, s=1.0):
    r = random.Random(5); hair = []
    for k in range(26):
        t = k / 25; x = -46 + 92 * t; side = -1 if k % 2 else 1; h = 50 - 26 * abs(t - .5) + r.uniform(-8, 8)
        hair.append(f'<path d="M{x:.0f} {8 - 10 * t:.0f} q{-10 + 8 * t:.0f} {side * h * .6:.0f} {-20 + r.uniform(-8, 8):.0f} {side * h:.0f}" />')
    g = "".join(hair)
    return (f'<g id="{p}"><g id="{p}-f"><g fill="none" stroke-linecap="round"><g stroke="#9fb4c8" stroke-width="15">{g}</g><g stroke="#ffffff" stroke-width="9">{g}</g></g>'
            f'<path d="M-60 12 Q0 6 72 -14" stroke="#c9a98c" stroke-width="7" fill="none" stroke-linecap="round"/></g></g>')


def wind(p):
    L = ("M-260 0 C-120 -30 40 -20 120 -10 C190 0 190 -70 140 -66 C112 -62 116 -30 140 -32", "M-180 60 C-40 40 120 50 230 44 C300 40 300 110 250 108 C226 106 226 80 246 80", "M-230 -70 C-140 -86 -60 -84 20 -80")
    return f'<g id="{p}">' + "".join(f'<g id="{p}-c{k}" opacity="0"><path d="{d}" stroke="#6fa9c8" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/></g>' for k, d in enumerate(L)) + '</g>'


# ------------------------------------------------------------------ the boards (each anchored at its middle)
def _feather(s=1.0, rot=0, col="#ffffff", sh="#cfdae4"):
    barbs = "".join(f'<path d="M0 {y} q-44 6 -84 42 M0 {y} q44 6 84 42" stroke="{sh}" stroke-width="7" fill="none" stroke-linecap="round"/>' for y in range(-210, 130, 34))
    return (f'<g transform="rotate({rot}) scale({s})"><path d="M0 -290 C96 -210 120 -20 78 130 Q40 176 0 190 Q-40 176 -78 130 C-120 -20 -96 -210 0 -290Z" fill="{col}" stroke="{LN}" stroke-width="11" stroke-linejoin="round"/>'
            f'{barbs}<path d="M0 -262 V300" stroke="#c9a98c" stroke-width="13" stroke-linecap="round"/></g>')


def _lens(p, r=270, bg="#dff1fb"):
    return f'<circle r="{r + 16}" fill="{INK}"/><circle r="{r}" fill="{bg}"/><clipPath id="{p}-cl"><circle r="{r}"/></clipPath>'


def zipboard(p):
    def side(d):         # d = -1 the left half, +1 the right half: slanted strands ending in little hooks
        o = ""
        for k in range(-3, 4):
            y = k * 84 + (0 if d < 0 else 42)
            path = f"M{d * 300} {y - 70} L{d * 40} {y} q{-d * 52} 14 {-d * 50} -20 q{d * 4} -18 {d * 22} -12"
            o += f'<path d="{path}" stroke="{LN}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        for k in range(-3, 4):
            y = k * 84 + (0 if d < 0 else 42)
            path = f"M{d * 300} {y - 70} L{d * 40} {y} q{-d * 52} 14 {-d * 50} -20 q{d * 4} -18 {d * 22} -12"
            o += f'<path d="{path}" stroke="{"#ffffff" if d < 0 else "#e8eef6"}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return o
    return (f'<g id="{p}"><g transform="translate(-420 0)"><g id="{p}-fe">{_feather(1.0, 12)}<circle cx="34" cy="-60" r="58" fill="none" stroke="#2f80ed" stroke-width="14"/></g></g>'
            f'<path d="M-318 -96 L-20 -190 M-330 -10 L-20 170" stroke="#2f80ed" stroke-width="9" stroke-dasharray="20 16"/>'
            f'<g transform="translate(200 0)">{_lens(p)}<g clip-path="url(#{p}-cl)"><g id="{p}-za">{side(-1)}</g><g id="{p}-zb">{side(1)}</g></g></g></g>')


def oilboard(p):
    """a duck's tail end, close up: the golden oil spot where the tail begins, and the beak that comes to it"""
    return (f'<g id="{p}"><path d="M-330 -40 L-470 -190 L-300 -150 C-200 -230 60 -250 1100 -210 L1100 230 L-160 230 C-330 210 -380 80 -330 -40Z" fill="#fff" stroke="{LN}" stroke-width="14" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} {y} q46 40 92 0" stroke="#cfdae4" stroke-width="11" fill="none" stroke-linecap="round"/>' for x, y in ((-200, -40), (-60, -60), (80, -50), (220, -60), (-130, 60), (10, 50), (150, 60), (290, 50), (360, -50), (500, -60), (640, -50), (430, 60), (570, 50), (360, 150), (500, 150), (640, 150), (-200, 140), (-60, 150), (80, 150), (220, 150)))
            + f'<path d="M-330 -40 L-470 -190 L-300 -150" fill="none" stroke="{LN}" stroke-width="14" stroke-linejoin="round"/>'
            f'<g transform="translate(-236 -186)"><g id="{p}-spot"><circle r="46" fill="{GOLD}" stroke="#a8701a" stroke-width="10"/><circle cx="-13" cy="-14" r="11" fill="#fff"/></g></g>'
            f'<g id="{p}-beak"><path d="M70 -380 C200 -430 350 -370 350 -222" stroke="{LN}" stroke-width="176" fill="none"/><path d="M70 -380 C200 -430 350 -370 350 -222 V-170" stroke="#fff" stroke-width="148" fill="none"/><g transform="translate(-40 -330) rotate(-24)"><circle cx="110" cy="-10" r="124" fill="#fff" stroke="{LN}" stroke-width="14"/><path d="M0 -42 q-120 -8 -158 30 q66 48 158 40Z" fill="#ff9a3c" stroke="{LN}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M-4 0 q-70 6 -128 -6" stroke="{LN}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M150 -116 L260 -60 L240 60 L150 96Z" fill="#fff"/><circle cx="92" cy="-46" r="22" fill="#2a2030"/><circle cx="84" cy="-55" r="8" fill="#fff"/><circle cx="110" cy="30" r="24" fill="#ffc2c2" opacity=".8"/></g></g></g>')


def coatboard(p):
    return (f'<g id="{p}"><g id="{p}-fe">{_feather(1.15, 68)}</g>'
            f'<g id="{p}-g" opacity="0"><g transform="rotate(68) scale(1.15)"><path d="M0 -290 C96 -210 120 -20 78 130 Q40 176 0 190 Q-40 176 -78 130 C-120 -20 -96 -210 0 -290Z" fill="{GOLD}" opacity=".4"/>'
            f'<path d="M-62 90 C-96 -20 -70 -150 -20 -220" stroke="#fff3c4" stroke-width="22" fill="none" stroke-linecap="round"/></g></g>'
            + "".join(f'<g id="{p}-d{k}">{_bead(x, y, r)}</g>' for k, (x, y, r) in enumerate(((-90, -96, 44), (60, -130, 52), (200, -150, 38)))) + '</g>')


def downboard(p):
    sh = "".join(f'<path d="M{x - 80} {y} Q{x} {y + 92} {x + 80} {y} L{x + 80} {y - 70} L{x - 80} {y - 70}Z" fill="{"#ffffff" if (i + j) % 2 else "#edf3f8"}" stroke="{LN}" stroke-width="9" stroke-linejoin="round"/>'
                 for j, y in reversed(list(enumerate((-150, -94)))) for i, x in enumerate(range(-400 + (70 if j else 0), 480, 140)))
    r = random.Random(3)
    puffs = [(x + r.randint(-10, 10), y + r.randint(-8, 8), r.randint(50, 64)) for y in (10, 90, 170, 240) for x in range(-330 + (45 if y in (90, 240) else 0), 350, 92)]
    down = "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fffdf6" stroke="#d6c6a8" stroke-width="6"/><path d="M{x - 24} {y + 4} q12 -22 24 0 q12 22 24 0" stroke="#e0d2b6" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y, q in puffs)
    warm = "".join(f'<g transform="translate({x} {y})"><g id="{p}-w{k}"><circle r="27" fill="#ffb14a" stroke="#e07a1a" stroke-width="7"/><circle cx="-8" cy="-9" r="7" fill="#fff3d0"/></g></g>' for k, (x, y) in enumerate(((-170, 60), (-60, 130), (40, 50), (150, 120), (10, 210))))
    return (f'<g id="{p}">{_lens(p, 300, "#cfe9f8")}<g clip-path="url(#{p}-cl)"><g id="{p}-fl">{down}{warm}</g>{sh}</g>'
            f'<g id="{p}-d0">{_bead(-110, -226, 26)}</g><g id="{p}-d1">{_bead(0, -240, 32)}</g><g id="{p}-d2">{_bead(110, -222, 24)}</g></g>')


def floatboard(p):
    air = "".join(f'<g id="{p}-a{k}"><circle cx="{x}" cy="{y}" r="{r}" fill="#bfe8ff" stroke="#2f8fc8" stroke-width="3"/><circle cx="{x - 3}" cy="{y - 3}" r="3" fill="#fff"/></g>' for k, (x, y, r) in enumerate(((-100, -34, 11), (-64, -22, 9), (-30, -14, 10), (10, -18, 9), (46, -30, 11), (72, -48, 9))))
    return (f'<g id="{p}"><g transform="scale(2.1)"><g id="{p}-b">{A62.mamaduck(p + "-u")}{air}</g></g>'
            '<path d="M-620 0 q52 -26 104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 V200 H-620Z" fill="#6fc3ef" opacity=".82"/>'
            '<path d="M-620 0 q52 -26 104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0 t104 0" stroke="#3f9fd6" stroke-width="11" fill="none"/></g>')


# ------------------------------------------------------------------ places
def _rainlines(p, dry=False):
    r = random.Random(65); pts = [(r.randint(0, 2900), r.randint(0, 239)) for _ in range(20)]; out = ""
    for j in range(-1, 8):
        for x, y in pts: out += f'<path d="M{x - 300 - 60 * j} {y + 240 * j - 300} l-13 52" />'
    hole = " M40 520 H420 V910 H40Z M500 600 L824 672 V922 H500Z" if dry else ""
    return f'<clipPath id="{p}_rc"><path clip-rule="evenodd" d="M-900 -900 H2900 V2400 H-900Z{hole}"/></clipPath><g clip-path="url(#{p}_rc)"><g id="{p}_rain"><g stroke="#5f9fc8" stroke-width="9" stroke-linecap="round" opacity=".55">{out}</g><g stroke="#e6f6ff" stroke-width="4" stroke-linecap="round">{out}</g></g></g>'


def _greyclouds(p): return "".join(art._cloud(p + f"g{k}", x, y, s, c, 1) for k, (x, y, s, c) in enumerate(((260, 150, 1.2, "#c9d3dc"), (960, 110, 1.4, "#d3dbe3"), (1680, 160, 1.2, "#c9d3dc"))))


WATER = (("#6fc3ef", "#7fb9d6"), ("#3f9fd6", "#4f92b8"))


EXT = ('<path d="M-500 1196 L760 1196 C850 1368 960 1600 1040 2100 L-500 2100Z" fill="#7cc95e"/><path d="M780 1196 H2440 V2100 H1056 C976 1600 866 1368 780 1196Z" fill="#6fc3ef"/>'
       '<path d="M773 1190 C866 1368 976 1600 1056 2100" stroke="#3f9fd6" stroke-width="28" fill="none"/>')


def bg_pond(p):
    """art_za_ep62's "pondside", with the bank and the water carried on below its edge: a tall 9:16 view showed a strip of sky under it"""
    far, mid, near = A62.bg_pondside(p)
    return far, mid, near + EXT


def bg_pond_rain(p):
    far, mid, near = bg_pond(p)
    rings = "".join(f'<ellipse cx="{x}" cy="{y}" rx="44" ry="11" fill="none" stroke="#d8f3ff" stroke-width="5"/>' for x, y in ((900, 1000), (1180, 880), (1480, 1030), (1720, 930), (1080, 1090)))
    return _recolor(far, RAIN) + _greyclouds(p), _recolor(mid, RAIN), _recolor(near, RAIN + WATER) + rings + _rainlines(p)


def bg_barn_rain(p):
    far, mid, near = A62.bg_muddoor(p)
    roof = ('<path d="M500 560 L850 640 L850 676 L500 606Z" fill="#8a5a34" stroke="#5e3e24" stroke-width="9" stroke-linejoin="round"/><rect x="800" y="650" width="24" height="268" fill="#a8774a" stroke="#5e3e24" stroke-width="7"/>')
    pud = '<ellipse cx="1360" cy="1010" rx="290" ry="46" fill="#4f92b8"/><ellipse cx="1360" cy="1005" rx="278" ry="40" fill="#7fb9d6"/><path d="M1180 1000 q30 -10 60 0 M1440 1018 q30 -10 60 0" stroke="#d8f3ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return _recolor(far, RAIN) + _greyclouds(p), _recolor(mid, RAIN), _recolor(near, RAIN) + pud + _rainlines(p, True) + roof


def bg_bank(p):
    far = A62._sky_morning(p, (1700, 170)) + '<path d="M-500 660 C0 580 500 630 900 610 S1700 580 2420 650 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(1500, 672, .34)
    reed = lambda x, y, h: (f'<path d="M{x} {y} q-8 -{h // 2} 4 -{h}" stroke="#4f9a3c" stroke-width="11" fill="none" stroke-linecap="round"/><ellipse cx="{x + 4}" cy="{y - h - 22}" rx="12" ry="32" fill="#8a5a34"/>')
    mid = ('<path d="M-500 730 H2420 V900 H-500Z" fill="#8fd470"/><path d="M-500 752 C300 736 1400 736 2420 752 V900 H-500Z" fill="#3f9fd6"/><path d="M-500 762 C300 746 1400 746 2420 762 V900 H-500Z" fill="#6fc3ef"/>'
           '<path d="M300 800 q40 -12 80 0 M900 786 q40 -12 80 0 M1400 810 q40 -12 80 0 M1800 790 q40 -12 80 0" stroke="#d8f3ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
           + "".join(reed(x, 850, h) for x, h in ((1560, 150), (1600, 110), (1900, 160), (60, 140), (20, 100))))
    near = ('<path d="M-500 850 C200 826 1000 838 2420 846 V2000 H-500Z" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((160, 1040, 1.1), (1100, 1056, 1.0), (1760, 1020, 1.1), (1400, 900, .8)))
            + A16._flowers(((1240, 920, 10, "#fff"), (1500, 1000, 11, "#ffd23f"), (80, 1000, 11, "#ff7aa2"))))
    return far, mid, near


art.BG.update({"pond_dry": bg_pond, "pond_rain": bg_pond_rain, "barn_rain": bg_barn_rain, "bank": bg_bank})
art.PLACE.update({"pond_dry": "by the farm pond", "pond_rain": "the farm pond in the rain", "barn_rain": "by the barn door in the rain", "bank": "the grassy bank by the pond"})
