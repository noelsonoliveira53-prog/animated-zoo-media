"""Pictures for za_ep59 "Who Has Branches on Its Head in the Snow?" (Arctic week, Dec 15 2026). New props only: no character, place or older
prop is drawn differently (Poppy is art2 "bear" / art_za_ep10 "bear_belly", the snowy shore is art2 "arctic", the hill art_za_ep10's
"snowhill", the ice wall art_za_ep42's "icewall"; the snowdrift is art_za_ep51.bank, the snow puffs art_za_ep51.puffs, the falling flakes
art_za_ep51.flakes).

The reindeer is drawn from what was read on Dec 15 2026 (quotes in episodes/za_ep59.py): both males and females grow antlers, a male's much
bigger than a female's (PBS Nature: "A male's antlers can measure up to 51 inches long, and a female's antlers can reach 20 inches."); cloven
hooves "divided into two" (National Geographic Kids); "covered in hair from their nose to the bottom of their feet" (FDA); stocky "with thick
necks, big hooves and square noses" (PBS NewsHour). The pale neck ruff, the white tail and the colours are a cartoon of a reindeer, not read
today. The nose is dark brown: no red nose (that would be another company's character).

Props (each anchored as written; props are drawn IN FRONT of the actors, in the order they are listed):
  reindeer(p, ant, graze, flip)  a reindeer standing, side view, facing LEFT, about 560 wide, 470 tall to the top of its head and about 820 with big
                  antlers (ant 1.0; the mama's ant .62; flip: facing RIGHT); anchored at the middle of its feet on the ground. Parts: -in (the whole deer: bob),
                  -up (neck and head up) and -dn (neck and head down, grazing: hidden, opacity 0) for a crossfade, -upant (the antlers of the
                  head that is up), -fl (the near front leg, for scraping: rotate round its top FL_TOP), -l1..-l4 (the legs, for a walk:
                  rotate round their tops at y LEG_TOP), -tail, -jaw (the mouth of the grazing head: chew), -ear.
  antup(p, ant)   the same reindeer behind the snowdrift: everything below y 0 (the drift top) is cut off; at -in y 0 only the antlers and the
                  tips of the ears stand over the drift; -in y UP_GONE = all down out of sight.
  lichen(p)       a patch of pale green-grey lichen ("reindeer moss") in a scraped hollow of snow, about 300 wide; anchored at its middle.
                  -snow is the snow lying over it (scraped away by GSAP: opacity/scale), -moss the lichen.
  prints(p, ang)  a line of five big cloven hoofprints across the snow, about 900 long, anchored at the left end. -0..-4 each print.
  crunch(p)       three little crunch marks (zig-zags) round a paw, -0..-2, anchored at the middle.
  rd_thumb(p)     the thumbnail picture: big antlers over a snowdrift.
"""
import math
from art_za_ep51 import bank, puffs, SNOW, SNOW_L

INK = "#4a3426"
FUR, FUR_D, FUR_L = "#9b6a43", "#7a5133", "#b98658"
RUFF, RUFF_D = "#f2e6cf", "#d9c6a3"
LEG, HOOF = "#6d4a30", "#3c2b22"
ANT, ANT_L, ANT_D = "#8c5f36", "#c49460", "#6f4826"
NOSE = "#3e2c24"
LEG_TOP = -190
FL_TOP = (-118, -190)
UP_GONE = 900


def _antler(dx=0, col=ANT, hi=ANT_L, w=18):
    beam = "M0 0 C-6 -70 -36 -130 -12 -200 C6 -250 56 -280 110 -276"
    tines = ("M-8 -64 C-44 -78 -74 -100 -86 -128",           # the brow tine, forward over the face
             "M-20 -150 C-56 -170 -70 -200 -66 -236",
             "M-4 -214 C-26 -250 -20 -290 2 -316",
             "M50 -268 C58 -300 80 -322 96 -336",
             "M96 -277 C120 -296 140 -318 146 -344")
    d = " ".join([beam, *tines])
    return (f'<g transform="translate({dx} 0)"><path d="{d}" stroke="{INK}" stroke-width="{w + 9}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{beam}" stroke="{hi}" stroke-width="{max(4, w // 3)}" fill="none" stroke-linecap="round" opacity=".7" transform="translate(4 2)"/></g>')


def _head(p, ant=1.0, graze=False):
    """the head facing left, its back (where the antlers grow) at (0, 0); the square nose at about (-150, 40)"""
    far = f'<g transform="translate(58 -34) rotate(14) scale({ant})">{_antler(0, ANT_D, ANT, 16)}</g>'
    near = f'<g transform="translate(6 -40) scale({ant})">{_antler(0)}</g>'
    ear = (f'<g id="{p}-ear"><path d="M30 -20 C70 -50 110 -50 120 -36 C100 -16 66 -4 34 0Z" fill="{FUR}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
           f'<path d="M44 -18 C70 -34 96 -36 104 -32 C88 -20 66 -12 46 -10Z" fill="#e8b9a0" opacity=".8"/></g>')
    head = (f'<path d="M40 -30 C50 20 30 60 -10 66 L-120 74 C-160 76 -176 50 -170 20 C-164 -6 -140 -16 -100 -24 C-60 -34 -20 -60 40 -30Z" '
            f'fill="{FUR}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    muzzle = (f'<path d="M-112 -14 C-150 -12 -174 6 -170 30 C-166 60 -140 74 -110 72 C-96 52 -96 4 -112 -14Z" fill="{RUFF_D}" opacity=".9"/>'
              f'<ellipse cx="-152" cy="22" rx="20" ry="15" fill="{NOSE}"/><ellipse cx="-158" cy="17" rx="6" ry="4" fill="#fff" opacity=".5"/>')
    jaw = f'<g id="{p}-jaw"><path d="M-150 56 C-130 70 -100 74 -80 66" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    eye = (f'<ellipse cx="-34" cy="-2" rx="15" ry="18" fill="#2a2633"/><circle cx="-39" cy="-8" r="6" fill="#fff"/><circle cx="-28" cy="4" r="2.5" fill="#fff"/>'
           f'<path d="M-56 -26 q20 -10 40 -2" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    cheek = '<ellipse cx="-62" cy="34" rx="20" ry="11" fill="#e89a86" opacity=".45"/>'
    return f'{far}{ear}{head}{muzzle}{jaw}{eye}{cheek}{near}'


def _neck_up(p, ant):
    neck = (f'<path d="M-170 -300 C-200 -350 -230 -400 -236 -440 L-150 -470 C-130 -430 -96 -380 -64 -320Z" fill="{FUR}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-178 -290 C-214 -322 -226 -362 -222 -404 C-206 -390 -196 -372 -188 -360 C-180 -380 -172 -392 -160 -400 C-150 -370 -136 -330 -110 -296Z" '
            f'fill="{RUFF}" stroke="{RUFF_D}" stroke-width="6" stroke-linejoin="round"/>')
    return f'<g id="{p}-up">{neck}<g transform="translate(-196 -466)"><g id="{p}-upant">{_head(p + "u", ant)}</g></g></g>'


def _neck_dn(p, ant):
    neck = (f'<path d="M-160 -300 C-210 -260 -250 -210 -276 -150 L-206 -112 C-186 -170 -130 -220 -80 -250Z" fill="{FUR}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-170 -260 C-210 -230 -236 -196 -250 -160 C-230 -166 -214 -178 -200 -188 C-190 -210 -170 -230 -140 -246Z" fill="{RUFF}" stroke="{RUFF_D}" stroke-width="6"/>')
    return f'<g id="{p}-dn" opacity="0">{neck}<g transform="translate(-250 -170) rotate(-64)">{_head(p, ant, True)}</g></g>'


def _leg(p, k, x, col, near=True):
    w = 18
    d = f"M{x - w} {LEG_TOP} C{x - w - 4} -120 {x - w + 2} -70 {x - w + 4} -24 L{x + w - 4} -24 C{x + w - 2} -70 {x + w + 2} -120 {x + w} {LEG_TOP}Z"
    hoof = (f'<path d="M{x - 26} -26 L{x + 26} -26 L{x + 28} 0 L{x - 30} 0Z" fill="{HOOF}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x - 2} -22 L{x - 2} 0" stroke="#6b5649" stroke-width="5"/>'
            f'<path d="M{x - 24} -30 q24 -10 50 0" stroke="{RUFF}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}-l{k}"><path d="{d}" fill="{col}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>{hoof}</g>'


def _deer(p, ant=1.0):
    far = _leg(p, 2, -84, "#56392a") + _leg(p, 4, 150, "#56392a")
    body = (f'<path d="M-180 -260 C-186 -334 -70 -350 40 -346 C150 -342 214 -310 214 -240 C214 -180 168 -164 70 -166 L-90 -166 C-160 -168 -178 -206 -180 -260Z" '
            f'fill="{FUR}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-150 -196 C-60 -176 60 -176 180 -196 C170 -176 120 -168 70 -168 L-90 -168 C-130 -168 -146 -180 -150 -196Z" fill="{RUFF}" opacity=".85"/>'
            f'<path d="M-40 -310 q30 -10 60 0 M60 -300 q26 -8 52 2" stroke="{FUR_L}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    tail = f'<g id="{p}-tail"><path d="M206 -300 C236 -306 248 -280 236 -262 C226 -252 210 -262 206 -270Z" fill="#fbf6ea" stroke="{INK}" stroke-width="7"/></g>'
    near = _leg(p, 3, 116, LEG) + f'<g id="{p}-fl">{_leg(p, 1, -118, LEG)}</g>'
    return f'{far}{tail}{body}{near}{_neck_dn(p, ant)}{_neck_up(p, ant)}'


def reindeer(p, ant=1.0, graze=False, flip=False):
    inner = _deer(p, ant)
    if graze: inner = inner.replace(f'id="{p}-dn" opacity="0"', f'id="{p}-dn" opacity="1"').replace(f'<g id="{p}-up">', f'<g id="{p}-up" opacity="0">')
    if flip: inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return f'<g id="{p}"><g id="{p}-in">{inner}</g></g>'


def antup(p, ant=1.0):
    """the reindeer behind the drift: at -in y 0 its antlers (and the ear tips) stand over the drift top (y 0); below y 0 is cut off"""
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-1600" y="-1800" width="3200" height="1800"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in"><g transform="translate(196 {round(466 + 80)})">{_deer(p, ant)}</g></g></g></g>')


def _tuft(x, y, h, k):
    """one little bush of reindeer lichen: pale branching stems that fork and fork again, like a tiny coral"""
    st = []
    def br(x0, y0, a, L, n):
        x1, y1 = x0 + L * math.sin(math.radians(a)), y0 - L * math.cos(math.radians(a))
        st.append(f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}")
        if n: br(x1, y1, a - 24, L * .72, n - 1); br(x1, y1, a + 24, L * .72, n - 1)
    br(x, y, (k % 3 - 1) * 6, h * .42, 3)
    d = " ".join(st)
    return (f'<path d="{d}" stroke="#7f9a6a" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="#d6e2bd" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def lichen(p):
    moss = "".join(_tuft(x, y, h, k) for k, (x, y, h) in enumerate(((-110, 14, 90), (-60, 10, 120), (-6, 16, 110), (50, 10, 124), (104, 14, 92), (-30, 24, 80), (78, 26, 76))))
    hollow = f'<ellipse cx="0" cy="10" rx="170" ry="44" fill="#a9cce9" stroke="{SNOW_L}" stroke-width="8"/>'
    lid = (f'<g id="{p}-snow"><path d="M-180 14 C-170 -60 -60 -84 0 -84 C60 -84 170 -60 180 14Z" fill="{SNOW}" stroke="#b9d6ef" stroke-width="8"/>'
           f'<path d="M-90 -40 q40 -16 80 0" stroke="#dcecfa" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    heap = f'<path d="M150 10 C160 -40 250 -44 262 10Z" fill="{SNOW}" stroke="#b9d6ef" stroke-width="7"/><path d="M-150 10 C-160 -30 -230 -34 -244 10Z" fill="{SNOW}" stroke="#b9d6ef" stroke-width="7"/>'
    return f'<g id="{p}">{hollow}{heap}<g id="{p}-moss">{moss}</g>{lid}</g>'


def _print(x, y, a=0):
    return (f'<g transform="translate({x} {y}) rotate({a})"><path d="M-30 -24 C-34 -4 -26 20 -8 22 C-2 4 -4 -16 -12 -28Z" fill="#8fb6dc"/>'
            f'<path d="M30 -24 C34 -4 26 20 8 22 C2 4 4 -16 12 -28Z" fill="#8fb6dc"/></g>')


def prints(p, ang=0):
    return f'<g id="{p}"><g transform="rotate({ang:.1f})">' + "".join(f'<g id="{p}-{k}">{_print(k * 200 + (k % 2) * 30, (k % 2) * 40 - 20, 86)}</g>' for k in range(5)) + '</g></g>'


def crunch(p):
    out = ""
    for k, (x, y, a) in enumerate(((-110, -40, -30), (0, -90, 0), (110, -40, 30))):
        out += f'<g id="{p}-{k}"><path transform="translate({x} {y}) rotate({a})" d="M-24 0 l12 -16 l12 16 l12 -16 l12 16" stroke="#5b86b4" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return f'<g id="{p}">{out}</g>'


def rd_thumb(p):
    return f'<g id="{p}">{antup(p + "a", 1.15)}{bank(p + "b", 1500)}</g>'
