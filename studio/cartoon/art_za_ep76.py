"""Pictures for za_ep76 "Who Is Floating on Its Back in the Sea?" (Ocean week, Dec 23 2026). New places and new props only: no character,
place or older prop is drawn differently (Tula is art2.turtle, Milo is art.py's; the sea, the sand, the stones and Milo's tall rock are
art_za_ep12's helpers as they are; the underwater kelp forest "kelp" is art_za_ep13's).

The sea otter is drawn from what was read on Dec 23 2026 (quotes in episodes/za_ep76.py): it floats on its back (National Geographic Kids,
IFAW, UC Davis, AMNH), holds its hind flippers and paws out of the water (UC Davis, Georgia Aquarium), puts a rock on its chest and smashes
the shellfish against it (National Geographic Kids, National Geographic, Georgia Aquarium), wraps kelp around its body before a nap (UC
Davis, Georgia Aquarium, IFAW), has thick fur (AMNH, Georgia Aquarium). The pale head on a brown body is how sea otters are pictured on
those pages; the big eyes, the smile and the exact shapes are a cartoon.

Props (drawn IN FRONT of the actors, in the order they are listed):
  otter(p, rock, shell, kelp, sleep)  returns a prop: the otter floating on its back, side view, head at the RIGHT, the water line at y 0,
                 about 620 long at scale 1, anchored at the middle of its body on the water line. Parts: -in (all of it: bob it), -arms
                 (drawn raised; rotate round ARM by TAP degrees to bring the paws down onto the rock), -shell (in the paws), -rock (on its
                 chest), -kelp (a kelp ribbon over its tummy and along the water), -eye / -eye2 (-lid: opacity 1 = shut), -feet (the hind
                 flippers held out of the water: wiggle them), -fur (the fluffed-up fur lines).
  swimmer(rot, clam)  returns a prop: the otter swimming under water, side view, drawn facing RIGHT and turned by `rot` degrees (90 = nose
                 down), about 520 long, anchored at its middle. Parts: -in, -tail (wag), -eye-lid.
  clam(p)        a closed clam on the sand, about 120 wide, anchored at its bottom.
  bits(p)        four small pieces of shell (-b0..-b3) round (0, 0), to let sink.
  tangle(p)      a tangle of kelp ribbons IN FRONT of the swimmers, about 1700 x 900, anchored at its middle. -in (sway).
  bigwaves(p)    three rows of big rolling waves in front of everything, anchored at the water line (y 0): -r0, -r1, -r2 (slide them in x).
  splash(p)      a ring of white drops round (0, 0): -in (pop it).
  ribbon(p)      one kelp ribbon with a leaf and a float, about 260 long, hanging from (0, 0): for Tula's flipper.
  pouchboard(p)  the picture board: the otter sitting up, one arm lifted (-arm), and under that arm the loose pocket of skin (-pocket),
                 with its rock (-prock) and a clam (-pclam) tucked in; both slide out to the right. About 1560 x 820, anchored at its middle.
  otter_thumb(p) the thumbnail's picture: the otter big, rock on its chest, shell in its paws, with water round it.
Places:
  "otterkelp"     split view: the sky above the water line (A12.WL = 300), the kelp forest under it reaching up to the surface, the sandy
                  floor with clams, Milo's tall rock at the right (top at ROCK_TOP).
  "ottertop"      close, at the surface: the water line at TOPY = 600, sky and a far shore above, kelp tops floating on the water, kelp
                  stalks going down below; a rock for Milo at the right (top at TOPROCK).
  "ottertop_eve"  the same at sunset.
  "kelpfloor"     the sea floor under the kelp: sand from y 840 down, the thick feet of the kelp, clams, stones, pebbles.
"""
import math, random
import art, art2
from art import INK, eye
import art_za_ep12 as A12

WL = A12.WL
ROCK_TOP = (1640, 250)                 # where Milo stands on the tall rock in "otterkelp"
TOPY = 600                             # the water line of "ottertop"
TOPROCK = (1680, 452)                  # where Milo stands on the rock in "ottertop"
BR, BRD, BRL, LINE = "#8a5a3a", "#6a4128", "#ab7a52", "#3e2415"
FACE, MUZ = "#ecd6ae", "#fff6e2"
KELP, KELPD, KELPL = "#7d9a2c", "#5c7a1c", "#a8c044"
ARM = (160, -66)                       # the shoulder the arms turn round
TAP = -20                              # degrees: the paws come down onto the rock


def _ol(shapes, w=8, c=LINE): return f'<g fill="{c}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _clam(x, y, s=1.0, rot=0):
    ribs = "".join(f'<path d="M0 12 L{dx} {dy}" stroke="#c9a070" stroke-width="4" stroke-linecap="round"/>' for dx, dy in ((-24, -12), (-12, -20), (0, -23), (12, -20), (24, -12)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-34 6 C-40 -30 40 -30 34 6 C20 20 -20 20 -34 6Z" fill="#f6e3c2" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>{ribs}'
            f'<path d="M-30 8 Q0 18 30 8" stroke="#a87c50" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def _blade(x0, y0, L, ang, col=KELP, floats=True):
    """one kelp leaf with its little float, from (x0, y0), length L, turned by ang degrees"""
    fl = f'<circle cx="14" cy="0" r="11" fill="{KELPL}" stroke="{KELPD}" stroke-width="3"/>' if floats else ""
    return (f'<g transform="translate({x0} {y0}) rotate({ang})">{fl}<path d="M22 0 C{L * .3:.0f} -20 {L * .75:.0f} -16 {L} 0 C{L * .75:.0f} 14 {L * .3:.0f} 16 22 0Z" fill="{col}"/>'
            f'<path d="M30 0 L{L - 14} 0" stroke="{KELPD}" stroke-width="3" opacity=".6"/></g>')


def _otter(p, rock=True, shell=True, kelp=False, sleep=False, water=True):
    body_d = "M-250 -8 C-240 -70 -120 -92 0 -92 C90 -92 150 -84 190 -60 C215 -30 200 30 120 44 C0 60 -170 52 -230 30 C-250 20 -254 6 -250 -8Z"
    tail_d = "M-236 2 C-300 -8 -350 6 -376 22 C-340 36 -280 34 -232 28Z"
    f1 = "M-232 -16 C-262 -66 -252 -122 -220 -132 C-194 -122 -192 -60 -204 -16Z"
    f2 = "M-196 -30 C-214 -76 -200 -124 -170 -130 C-148 -118 -152 -64 -166 -30Z"
    feet = (f'<g id="{p}-feet">{_ol(f"<path d=\"{f1}\"/><path d=\"{f2}\"/>")}<path d="{f2}" fill="{BRD}"/><path d="{f1}" fill="{BR}"/>'
            f'<path d="M-236 -100 L-228 -62 M-220 -112 L-218 -66" stroke="{LINE}" stroke-width="4" stroke-linecap="round" opacity=".5"/></g>')
    fur = "".join(f'<path d="M{x} {y} q8 -10 16 0" stroke="{BRD}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
                  for x, y in ((-190, -40), (-140, -20), (-90, -44), (-30, -24), (30, -40), (90, -20), (140, -40), (-60, 4), (60, 6), (-170, 2)))
    body = (_ol(f'<path d="{tail_d}"/><path d="{body_d}"/>') + f'<path d="{tail_d}" fill="{BRD}"/><path d="{body_d}" fill="{BR}"/>'
            f'<path d="M-170 -76 C-70 -96 90 -94 160 -72 C120 -50 -110 -48 -170 -76Z" fill="{BRL}"/><g id="{p}-fur">{fur}</g>')
    rk = (f'<g id="{p}-rock" opacity="{1 if rock else 0}"><path d="M14 -92 C10 -116 40 -126 70 -124 C104 -124 122 -112 118 -92Z" fill="#8d93ad" stroke="#565b78" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M36 -112 q26 -10 54 -2" stroke="#b3b9d0" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    arm1 = "M178 -56 C162 -110 122 -150 94 -160 C78 -164 70 -146 84 -138 C112 -128 132 -100 146 -48Z"
    arm2 = "M196 -60 C184 -112 150 -150 122 -162 C106 -166 98 -148 112 -140 C138 -128 154 -102 166 -52Z"
    sh = f'<g id="{p}-shell" opacity="{1 if shell else 0}">{_clam(88, -154, .95, -20)}</g>'
    rot = f' transform="rotate({TAP} {ARM[0]} {ARM[1]})"' if sleep else ""
    arms = (f'<g{rot}><g id="{p}-arms">{_ol(f"<path d=\"{arm2}\"/>", 7)}<path d="{arm2}" fill="{BRD}"/>{sh}{_ol(f"<path d=\"{arm1}\"/>", 7)}<path d="{arm1}" fill="{BR}"/>'
            f'<circle cx="88" cy="-150" r="15" fill="{BRD}"/></g></g>')
    hx, hy = 236, -84
    head = (_ol(f'<circle cx="{hx - 62}" cy="{hy - 52}" r="17"/><circle cx="{hx + 62}" cy="{hy - 52}" r="17"/><circle cx="{hx}" cy="{hy}" r="84"/>')
            + f'<circle cx="{hx - 62}" cy="{hy - 52}" r="17" fill="{BR}"/><circle cx="{hx + 62}" cy="{hy - 52}" r="17" fill="{BR}"/><circle cx="{hx}" cy="{hy}" r="84" fill="{FACE}"/>'
            + f'<path d="M{hx - 70} {hy - 46} C{hx - 40} {hy - 92} {hx + 40} {hy - 92} {hx + 70} {hy - 46} C{hx + 30} {hy - 66} {hx - 30} {hy - 66} {hx - 70} {hy - 46}Z" fill="#d9bd8e"/>'
            + eye(p + "-eye", hx - 30, hy - 14, 20, iris="#3a2414", lid=FACE) + eye(p + "-eye2", hx + 30, hy - 14, 20, iris="#3a2414", lid=FACE)
            + f'<ellipse cx="{hx - 17}" cy="{hy + 34}" rx="23" ry="18" fill="{MUZ}"/><ellipse cx="{hx + 17}" cy="{hy + 34}" rx="23" ry="18" fill="{MUZ}"/>'
            + f'<path d="M{hx - 19} {hy + 8} Q{hx} {hy} {hx + 19} {hy + 8} Q{hx + 12} {hy + 30} {hx} {hy + 32} Q{hx - 12} {hy + 30} {hx - 19} {hy + 8}Z" fill="#2a1a12"/>'
            + f'<path id="{p}-smile" d="M{hx - 16} {hy + 46} q16 12 32 0" stroke="{LINE}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{hx + sx * 34} {hy + 30 + k * 8} l{sx * 34} {-6 + k * 8}" stroke="{LINE}" stroke-width="3" stroke-linecap="round" opacity=".6"/>' for sx in (-1, 1) for k in range(3))
            + f'<ellipse cx="{hx - 52}" cy="{hy + 22}" rx="12" ry="7" fill="#ff9ab0" opacity=".6"/><ellipse cx="{hx + 52}" cy="{hy + 22}" rx="12" ry="7" fill="#ff9ab0" opacity=".6"/>')
    if sleep:
        head = head.replace(f'<g id="{p}-eye-lid" opacity="0">', f'<g id="{p}-eye-lid" opacity="1">').replace(f'<g id="{p}-eye2-lid" opacity="0">', f'<g id="{p}-eye2-lid" opacity="1">')
    kp = (f'<g id="{p}-kelp" opacity="{1 if kelp else 0}">'
          f'<path d="M-112 30 C-116 -40 -108 -92 -84 -98 C-60 -100 -44 -92 -40 -60 L-36 34Z" fill="{KELP}" stroke="{KELPD}" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M30 40 C26 -30 34 -90 56 -96 C76 -96 88 -84 90 -56 L92 42Z" fill="{KELP}" stroke="{KELPD}" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M-90 -80 L-60 30 M50 -80 L72 34" stroke="{KELPL}" stroke-width="5" opacity=".7" stroke-linecap="round"/>'
          + _blade(-420, 14, 180, -4) + _blade(-116, 22, 150, 176) + _blade(92, 26, 200, 4) + _blade(330, 16, 170, -3) + _blade(-40, 30, 120, 6, KELPD, False) + '</g>')
    wt = ""
    if water:
        top = "M-460 10 " + " ".join("q30 -12 60 0 q30 12 60 0" for _ in range(8))
        wt = (f'<path d="{top} L500 10 C430 110 -390 110 -460 10Z" fill="#4fb4ea" opacity=".5"/><path d="{top}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".9"/>'
              '<path d="M-330 34 q26 -8 52 0 M250 38 q26 -8 52 0 M-60 62 q30 -8 60 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>')
    return f'<g id="{p}"><g id="{p}-in">{feet}{body}{kp}{rk}{head}{arms}{wt}</g></g>'


def otter(rock=True, shell=True, kelp=False, sleep=False):
    return lambda p: _otter(p, rock, shell, kelp, sleep)


def swimmer(rot=0, clam=False):
    def fn(p):
        body_d = "M-230 0 C-200 -54 60 -62 150 -42 C200 -28 200 30 150 42 C60 60 -200 52 -230 0Z"
        tail_d = "M-214 -6 C-280 -20 -330 -6 -352 8 C-320 22 -270 24 -214 14Z"
        foot_d = "M-190 20 C-240 30 -280 60 -276 84 C-246 86 -206 60 -170 36Z"
        arm_d = "M110 26 C120 56 150 76 172 70 C182 60 166 44 150 22Z"
        hx, hy = 196, -8
        head = (_ol(f'<circle cx="{hx - 34}" cy="{hy - 52}" r="15"/><circle cx="{hx}" cy="{hy}" r="64"/>') + f'<circle cx="{hx - 34}" cy="{hy - 52}" r="15" fill="{BR}"/><circle cx="{hx}" cy="{hy}" r="64" fill="{FACE}"/>'
                + eye(p + "-eye", hx + 16, hy - 16, 17, iris="#3a2414", lid=FACE) + f'<ellipse cx="{hx + 44}" cy="{hy + 16}" rx="22" ry="17" fill="{MUZ}"/>'
                + f'<ellipse cx="{hx + 58}" cy="{hy + 4}" rx="13" ry="10" fill="#2a1a12"/><path d="M{hx + 34} {hy + 26} q10 8 22 2" stroke="{LINE}" stroke-width="4" fill="none" stroke-linecap="round"/>')
        cl = _clam(182, 66, .8, 10) if clam else ""
        g = (f'<g id="{p}-tail">{_ol(f"<path d=\"{tail_d}\"/>")}<path d="{tail_d}" fill="{BRD}"/></g>{_ol(f"<path d=\"{foot_d}\"/><path d=\"{body_d}\"/>")}<path d="{foot_d}" fill="{BRD}"/>'
             f'<path d="{body_d}" fill="{BR}"/><path d="M-150 26 C-40 50 80 46 150 30 C80 20 -60 20 -150 26Z" fill="{BRL}"/>{head}{cl}{_ol(f"<path d=\"{arm_d}\"/>", 6)}<path d="{arm_d}" fill="{BRD}"/>')
        return f'<g id="{p}"><g id="{p}-in" transform="rotate({rot})">{g}</g></g>'
    return fn


def clam(p): return f'<g id="{p}">{_clam(0, -22, 1.7)}</g>'


def bits(p):
    pc = lambda k, x, y, r: f'<g id="{p}-b{k}"><path d="M{x - 14} {y + 6} Q{x} {y - 16} {x + 14} {y + 6}Z" fill="#fff6e6" stroke="{LINE}" stroke-width="5" stroke-linejoin="round" transform="rotate({r} {x} {y})"/></g>'
    return f'<g id="{p}">{pc(0, -60, 0, 20)}{pc(1, -10, -20, -30)}{pc(2, 40, 6, 70)}{pc(3, 90, -14, -10)}</g>'


def tangle(p):
    r = random.Random(76)
    out = ""
    for k in range(9):
        x0 = -760 + k * 190 + r.randint(-30, 30); lean = r.choice((-1, 1)) * r.randint(120, 300)
        col = (KELP, KELPD, "#6c8a24")[k % 3]
        d = f"M{x0} 520 C{x0 + lean} 260 {x0 - lean} -40 {x0 + lean // 2} -520"
        out += f'<path d="{d}" stroke="{KELPD}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="28" fill="none" stroke-linecap="round"/>'
        for j in range(4):
            t = .2 + j * .2; x = x0 + lean * (.6 * t if j % 2 else -.3 * t); y = 520 - 1040 * t
            out += _blade(round(x), round(y), 170, (20 if j % 2 else 160) + r.randint(-20, 20), col)
    return f'<g id="{p}"><g id="{p}-in">{out}</g></g>'


def bigwaves(p):
    def row(k, y, h, col, op):
        d = f"M-2300 {y} " + " ".join(f"q130 {-h} 260 0 q130 {h // 2} 260 0" for _ in range(9))
        return (f'<g id="{p}-r{k}"><path d="{d} L2380 700 L-2300 700Z" fill="{col}" opacity="{op}"/><path d="{d}" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
                + "".join(f'<path d="M{x} {y - h // 2 - 4} q30 -26 64 -8" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>' for x in range(-2240, 2300, 520)) + '</g>')
    return f'<g id="{p}">{row(0, -40, 120, "#9fdcf6", .4)}{row(1, 60, 150, "#6cc4ee", .4)}{row(2, 190, 130, "#4fb0e4", .45)}</g>'


def splash(p):
    drops = "".join(f'<ellipse cx="{math.cos(math.radians(a)) * rr:.0f}" cy="{-abs(math.sin(math.radians(a))) * rr:.0f}" rx="13" ry="20" fill="#fff" stroke="#8fd0f0" stroke-width="4" transform="rotate({90 - a} {math.cos(math.radians(a)) * rr:.0f} {-abs(math.sin(math.radians(a))) * rr:.0f})"/>'
                    for a, rr in ((20, 150), (50, 170), (80, 190), (110, 180), (140, 160), (165, 140), (65, 110), (125, 110)))
    return f'<g id="{p}"><g id="{p}-in">{drops}<ellipse cx="0" cy="6" rx="150" ry="22" fill="none" stroke="#fff" stroke-width="9"/></g></g>'


def ribbon(p):
    d = "M0 0 C30 60 -30 130 10 200 C20 230 10 250 0 262"
    return (f'<g id="{p}"><path d="{d}" stroke="{KELPD}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{KELP}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            + _blade(8, 120, 130, 20) + _blade(4, 210, 110, 150) + '</g>')


def pouchboard(p):
    box = f'<rect x="-780" y="-410" width="1560" height="820" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><rect x="-766" y="-396" width="1532" height="792" rx="24" fill="#d8f1fb"/>'
    bx = -330
    body_d = f"M{bx - 190} 396 C{bx - 230} 120 {bx - 170} -110 {bx} -120 C{bx + 170} -110 {bx + 230} 120 {bx + 190} 396Z"
    body = _ol(f'<path d="{body_d}"/>', 9) + f'<path d="{body_d}" fill="{BR}"/><path d="M{bx - 110} 396 C{bx - 130} 160 {bx - 90} -20 {bx} -30 C{bx + 90} -20 {bx + 130} 160 {bx + 110} 396Z" fill="{BRL}"/>'
    hx, hy = bx, -210
    head = (_ol(f'<circle cx="{hx - 92}" cy="{hy - 78}" r="25"/><circle cx="{hx + 92}" cy="{hy - 78}" r="25"/><circle cx="{hx}" cy="{hy}" r="126"/>', 9)
            + f'<circle cx="{hx - 92}" cy="{hy - 78}" r="25" fill="{BR}"/><circle cx="{hx + 92}" cy="{hy - 78}" r="25" fill="{BR}"/><circle cx="{hx}" cy="{hy}" r="126" fill="{FACE}"/>'
            + eye(p + "-eye", hx - 44, hy - 20, 30, iris="#3a2414", lid=FACE) + eye(p + "-eye2", hx + 44, hy - 20, 30, iris="#3a2414", lid=FACE)
            + f'<ellipse cx="{hx - 26}" cy="{hy + 52}" rx="34" ry="27" fill="{MUZ}"/><ellipse cx="{hx + 26}" cy="{hy + 52}" rx="34" ry="27" fill="{MUZ}"/>'
            + f'<path d="M{hx - 28} {hy + 12} Q{hx} {hy} {hx + 28} {hy + 12} Q{hx + 18} {hy + 46} {hx} {hy + 48} Q{hx - 18} {hy + 46} {hx - 28} {hy + 12}Z" fill="#2a1a12"/>'
            + f'<path d="M{hx - 24} {hy + 70} q24 18 48 0" stroke="{LINE}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    sx, sy = bx + 150, -40                                   # the shoulder of the lifted arm
    pocket = (f'<g id="{p}-pocket"><path d="M{sx - 30} {sy + 40} C{sx + 70} {sy + 60} {sx + 90} {sy + 220} {sx - 10} {sy + 270} C{sx - 60} {sy + 200} {sx - 60} {sy + 100} {sx - 30} {sy + 40}Z" fill="#c99a70" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
              f'<path d="M{sx - 20} {sy + 60} C{sx + 50} {sy + 80} {sx + 62} {sy + 200} {sx - 6} {sy + 246}" stroke="{BRD}" stroke-width="7" fill="none" stroke-dasharray="14 12" stroke-linecap="round"/></g>')
    prock = (f'<g id="{p}-prock"><path d="M{sx - 34} {sy + 150} C{sx - 40} {sy + 110} {sx + 10} {sy + 96} {sx + 40} {sy + 108} C{sx + 64} {sy + 124} {sx + 60} {sy + 160} {sx + 30} {sy + 170} C{sx} {sy + 176} {sx - 24} {sy + 170} {sx - 34} {sy + 150}Z" fill="#8d93ad" stroke="#565b78" stroke-width="8" stroke-linejoin="round"/>'
             f'<path d="M{sx - 10} {sy + 122} q24 -10 44 0" stroke="#b3b9d0" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    pclam = f'<g id="{p}-pclam">{_clam(sx + 4, sy + 214, 1.5, 8)}</g>'
    arm_d = f"M{sx - 40} {sy + 30} C{sx + 20} {sy - 40} {sx + 120} {sy - 150} {sx + 190} {sy - 190} C{sx + 226} {sy - 200} {sx + 240} {sy - 160} {sx + 214} {sy - 140} C{sx + 150} {sy - 90} {sx + 80} {sy + 20} {sx + 30} {sy + 80}Z"
    arm = f'<g id="{p}-arm">{_ol(f"<path d=\"{arm_d}\"/>", 9)}<path d="{arm_d}" fill="{BR}"/><circle cx="{sx + 212}" cy="{sy - 168}" r="26" fill="{BRD}"/></g>'
    arm2_d = f"M{bx - 110} -10 C{bx - 190} 60 {bx - 190} 170 {bx - 150} 220 C{bx - 120} 230 {bx - 104} 200 {bx - 110} 170 C{bx - 110} 110 {bx - 90} 60 {bx - 70} 20Z"
    arm2 = _ol(f'<path d="{arm2_d}"/>', 9) + f'<path d="{arm2_d}" fill="{BR}"/>'
    ring = f'<circle cx="430" cy="20" r="250" fill="#bfe9f7" stroke="{INK}" stroke-width="10" stroke-dasharray="26 20" opacity=".9"/>'
    return f'<g id="{p}">{box}{ring}{body}{arm2}{pocket}{pclam}{prock}{arm}{head}</g>'


def otter_thumb(p):
    top = "M-1300 40 " + " ".join("q60 -24 120 0 q60 24 120 0" for _ in range(11))
    sea = f'<path d="{top} L1340 900 L-1300 900Z" fill="#2f9fd8"/><path d="{top}" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>'
    ot = _otter(p + "o", True, True, False, False, water=False)
    fr = "M-520 14 " + " ".join("q40 -16 80 0 q40 16 80 0" for _ in range(7))
    front = f'<path d="{fr} L600 200 L-520 200Z" fill="#2f9fd8" opacity=".8"/><path d="{fr}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    stars = "".join(f'<path d="M{x} {y} l10 -30 l10 30 l30 10 l-30 10 l-10 30 l-10 -30 l-30 -10Z" fill="#fff36a" stroke="{LINE}" stroke-width="4"/>' for x, y in ((40, -236), (150, -214), (-10, -180)))
    return f'<g id="{p}">{sea}<g transform="scale(1.0)">{ot}{front}{stars}</g></g>'


# ------------------------------------------------------------------ places
def _wline(y, col="#ffffff", band="#bfeeff"):
    d = "M-500 %d " % y + " ".join("q40 -16 80 0 q40 16 80 0" for _ in range(19))
    return '<path d="%s L2540 %d L-500 %d Z" fill="%s" opacity=".55"/><path d="%s" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round" opacity=".95"/>' % (d, y + 46, y + 46, band, d, col)


def _stalk(x, y0, y1, r, col=KELP, w=18, top=0):
    """a kelp stalk from the floor (y0) up to y1, swaying; `top` > 0: its tip lies along the water for that many pixels"""
    s = r.choice((-1, 1)) * r.randint(30, 70); h = y0 - y1
    d = f"M{x} {y0} C{x + s} {y0 - h * .3:.0f} {x - s} {y0 - h * .7:.0f} {x} {y1}"
    if top: d += f" C{x + top * .2:.0f} {y1 - 10} {x + top * .6:.0f} {y1 + 12} {x + top} {y1 + 6}"
    out = f'<path d="{d}" stroke="{KELPD}" stroke-width="{w + 8}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    n = int(h // 120)
    for k in range(1, n + 1):
        t = k / (n + 1); yy = y0 - h * t; xx = x + (s * .4 if t < .5 else -s * .4)
        out += _blade(round(xx), round(yy), r.randint(110, 150), (-24 if k % 2 else 204) + r.randint(-10, 10), col)
    if top:
        for k in range(3): out += _blade(round(x + top * (.25 + k * .3)), y1 + 8, r.randint(100, 140), (-8, 6, -4)[k], col)
    return out


def _clams(pts): return "".join(_clam(x, y, s, r) for x, y, s, r in pts)


def bg_otterkelp(p):
    r = random.Random(761)
    far = (A12._airsky(p) + art._sun(p + "sun", 1160, 96, 58) + art._cloud(p + "c1", 520, 110, .7) + art._cloud(p + "c2", 880, 60, .45)
           + A12._under(p, "#b6f2de", "#2f9fb6", WL, k="ok")
           + "".join(_stalk(x, 880, WL + 16, r, "#8fb85c", 12, r.choice((0, 150))) for x in range(-200, 2300, 210)))
    sm, sn = A12._sand()
    mid = A12._waves() + sm + "".join(_stalk(x + r.randint(-20, 20), 880, WL + 10, r, r.choice((KELP, "#6c8a24")), 18, r.choice((160, 220))) for x in (140, 520, 900, 1250))
    near = (sn + A12._tall_rock(1440, 1840, ROCK_TOP[1], 1560, 1720) + _clams(((300, 1000, 1.3, -6), (760, 1050, 1.1, 8), (1180, 990, 1.2, 0), (1040, 1090, .9, 14)))
            + A12._stone(520, 960, 130, 70) + A12._stone(980, 940, 100, 56, "#9aa0b8", "#bcc2d8"))
    return far, mid, near


def _ottertop(p, eve=False):
    r = random.Random(762)
    if eve:
        sky = art._sky(p, "#6c5fa8", "#ffc08a", y0=-1900, y1=TOPY) + '<circle cx="420" cy="520" r="110" fill="#fff0b0"/><circle cx="420" cy="520" r="170" fill="#ffe08a" opacity=".3"/>'
        hills, wtop, wbot, wl, band = "#7a6fa8", "#5f8fd0", "#24508e", "#ffe6c8", "#9fb4e0"
    else:
        sky = art._sky(p, "#8fd8ff", "#eaf8ff", y0=-1900, y1=TOPY) + art._sun(p + "sun", 360, 170, 64) + art._cloud(p + "c1", 900, 180, .8) + art._cloud(p + "c2", 1500, 110, .55)
        hills, wtop, wbot, wl, band = "#8fc7a4", "#7fd8f2", "#2f9fd6", "#ffffff", "#bfeeff"
    shore = f'<path d="M-500 {TOPY} L-500 {TOPY - 60} C-200 {TOPY - 130} 100 {TOPY - 70} 400 {TOPY - 50} C800 {TOPY - 30} 1100 {TOPY - 90} 1500 {TOPY - 110} C1900 {TOPY - 130} 2200 {TOPY - 60} 2420 {TOPY - 70} L2420 {TOPY}Z" fill="{hills}" opacity=".7"/>'
    far = sky + shore + A12._under(p, wtop, wbot, TOPY, rays=False, k="ot")
    kc = (KELP, "#6c8a24") if not eve else ("#5f7a2c", "#4c6420")
    mid = ("".join(_stalk(x + r.randint(-30, 30), 1300, TOPY + 14, r, r.choice(kc), 16, r.choice((180, 260, 320))) for x in (-120, 300, 1180, 1960))
           + _wline(TOPY, wl, band))
    rock = A12._stone(TOPROCK[0], TOPY + 60, 330, 216) if not eve else A12._stone(TOPROCK[0], TOPY + 60, 330, 216, "#6f7496", "#9096b4")
    near = rock + f'<path d="M{TOPROCK[0] - 190} {TOPY + 8} q40 -14 80 0 q40 14 80 0 q40 -14 80 0 q40 14 80 0 q30 -10 60 0" stroke="{wl}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
    return far, mid, near


def bg_kelpfloor(p):
    r = random.Random(763)
    far = (A12._under(p, "#9be6c8", "#2f9fb6", k="kf") + "".join(_stalk(x, 860, -200, r, "#8fb85c", 12) for x in range(-300, 2300, 200))
           + "".join('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#fff" stroke-width="5" opacity=".6"/>' % (x, y, rr) for x, y, rr in ((420, 360, 16), (460, 280, 10), (1500, 420, 14), (1540, 340, 9))))
    sm, sn = A12._sand(840)
    feet = "".join(f'<path d="M{x - 60} 850 C{x - 40} 800 {x - 16} 790 {x} 760 C{x + 16} 790 {x + 40} 800 {x + 60} 850Z" fill="{KELPD}"/>' + _stalk(x, 800, -200, r, KELP, 24) for x in (160, 1040, 1780))
    mid = sm + feet + A12._stone(560, 830, 200, 110) + A12._stone(1420, 836, 240, 130, "#9aa0b8", "#bcc2d8")
    near = (sn + _clams(((330, 960, 1.5, -6), (700, 1050, 1.2, 10), (1240, 990, 1.4, 4), (1560, 1060, 1.1, -12), (980, 930, 1.0, 0), (1820, 960, 1.3, 8)))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w // 2}" fill="#c9c2b0"/>' for x, y, w in ((480, 1030, 30), (1100, 1080, 26), (1680, 1010, 34), (140, 1060, 28))))
    return far, mid, near


art.BG.update({"otterkelp": bg_otterkelp, "ottertop": lambda p: _ottertop(p), "ottertop_eve": lambda p: _ottertop(p, True), "kelpfloor": bg_kelpfloor})
art.PLACE.update({"otterkelp": "the kelp forest and Milo's rock", "ottertop": "the top of the kelp forest, on the water", "ottertop_eve": "the top of the kelp forest at sunset",
                  "kelpfloor": "the sea floor under the kelp"})
