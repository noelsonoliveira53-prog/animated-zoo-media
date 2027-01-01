"""Pictures for za_ep78 "Who Has the Shaggiest Coat in the Snow?" (Arctic week, Jan 1 2027). New props and three new places only: no character,
place or older prop is drawn differently.

The musk ox is drawn from what was read on Jan 1 2027 (quotes in episodes/za_ep78.py): long shaggy brown hair hanging nearly to the ground,
a lighter patch on the back, pale legs, horns on both sexes, short legs, stocky. The face turned to the viewer, the size of the eyes and the
smile are cartoon choices.

Props (anchored at the middle of the feet on the ground unless it says otherwise; props are drawn IN FRONT of the actors):
  musk(p, rock, calf, flip, baby)  a musk ox, body side view facing LEFT, head turned to us; about 640 wide, 480 tall.
        parts: -in (all: bob), -sk (long lower hair), -s2 (upper hair), -head, -lids (eyes shut), -mouth, -ears, -tuft (wool hanging off her side)
        rock=True: covered with snow like a rock: -cap (snow on the back), -hood (brown lump with snow over the head), -drift, -peek (one eye)
        calf=True: a calf's face under her long hair: -ck (the calf), -cl / -cr (the two halves of the hair curtain in front of it)
  calf(p, flip)   the calf on its own, about 300 wide, 250 tall
  tuft(p)         a tuft of soft brown wool, about 150 wide, anchored at its middle
  twig(p)         a low willow twig sticking out of the snow with wool caught on it (-w0 -w1)
  coatboard(p), warmboard(p), cousins(p)   picture boards 1000 x 620, anchored at the middle
  sniff(p)        three little smell lines -0..-2;  nest(p)  a round nest lined with brown wool
"""
import math, random
import art, art2
import art_za_ep25 as A25
import art_za_ep77 as A77

INK = "#33231a"
HAIR, HAIR_D, HAIR_L, HAIR_M = "#6b4630", "#4d3121", "#936647", "#7c5439"
CREAM, CREAM_D = "#ecdcbf", "#cdb68f"
HORN, HORN_D = "#f3e4c2", "#b59a6c"
WOOL, WOOL_D, WOOL_L = "#c39c78", "#8a6446", "#dcbc9c"
SNOW, SNOW_L = "#ffffff", "#9cc4e4"


def _lock(x, y0, y1, w, col, lean=0, line=INK, lw=5):
    """one long lock of hair: wide at the top, a soft point at the bottom"""
    m = (y0 + y1) / 2
    return (f'<path d="M{x - w / 2:.0f} {y0:.0f} C{x - w * .44:.0f} {y0 - w * .62:.0f} {x + w * .44:.0f} {y0 - w * .62:.0f} {x + w / 2:.0f} {y0:.0f} '
            f'C{x + w * .62:.0f} {m:.0f} {x + w * .5 + lean:.0f} {y1 - 44:.0f} {x + lean:.0f} {y1:.0f} C{x - w * .5 + lean:.0f} {y1 - 40:.0f} {x - w * .62:.0f} {m:.0f} {x - w / 2:.0f} {y0:.0f}Z" fill="{col}" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>')


def _row(x0, x1, step, y0, y1, w, cols, seed, lean=8):
    r = random.Random(seed); out = []; x = x0; k = 0
    while x <= x1:
        out.append(_lock(x, y0(x) + r.uniform(-8, 8), y1(x) + r.uniform(-14, 10), w, cols[k % len(cols)], lean + r.uniform(-8, 8), HAIR_D)); x += step; k += 1
    return "".join(out)


def _face(p, baby=False):
    """the head turned to us, its middle at (0, 0): about 210 wide with the horns, 270 tall"""
    hc, hd = (HAIR_L, HAIR) if baby else (HAIR_M, HAIR_D)
    ears = (f'<g id="{p}-ears"><path d="M-84 -34 C-130 -52 -158 -36 -166 -14 C-140 2 -108 4 -84 -4Z" fill="{hc}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M84 -34 C130 -52 158 -36 166 -14 C140 2 108 4 84 -4Z" fill="{hc}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/></g>')
    beard = "".join(_lock(x, 40, 150 - abs(x) * .5, 44, c, 0, HAIR_D) for x, c in ((-72, hd), (72, hd), (-40, hc), (40, hc), (0, hd)))
    skull = (f'<path d="M-94 -60 C-98 -130 98 -130 94 -60 C96 0 74 60 62 92 C48 128 -48 128 -62 92 C-74 60 -96 0 -94 -60Z" fill="{hc}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    muz = (f'<path d="M-58 66 C-60 34 -30 22 0 22 C30 22 60 34 58 66 C58 104 36 120 0 120 C-36 120 -58 104 -58 66Z" fill="{CREAM}" stroke="{CREAM_D}" stroke-width="5"/>'
           f'<path d="M-30 50 C-24 36 24 36 30 50 C28 68 12 72 0 72 C-12 72 -28 68 -30 50Z" fill="#4a3730"/><ellipse cx="-11" cy="48" rx="7" ry="4" fill="#fff" opacity=".45"/>')
    mouth = f'<g id="{p}-mouth"><path d="M0 72 V84 M-26 84 C-18 100 -4 98 0 86 C4 98 18 100 26 84" stroke="#4a3730" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    eyes = ""
    for s in (-1, 1):
        eyes += (f'<ellipse cx="{s * 46}" cy="-22" rx="23" ry="27" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="{s * 44}" cy="-19" rx="16" ry="20" fill="#3b2416"/>'
                 f'<circle cx="{s * 44 - 5}" cy="-27" r="7" fill="#fff"/><circle cx="{s * 44 + 6}" cy="-12" r="3" fill="#fff"/>')
    lids = f'<g id="{p}-lids" opacity="0">' + "".join(f'<ellipse cx="{s * 46}" cy="-22" rx="25" ry="29" fill="{hc}"/><path d="M{s * 46 - 22} -18 q22 18 44 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>' for s in (-1, 1)) + '</g>'
    cheek = "".join(f'<ellipse cx="{s * 70}" cy="18" rx="15" ry="10" fill="#ff9d8f" opacity=".6"/>' for s in (-1, 1))
    if baby:
        horns = "".join(_lock(x, -128, -66, 40, c, d, HAIR_D) for x, c, d in ((-44, hc, -6), (44, hc, 6), (-16, HAIR, -4), (16, HAIR, 4), (0, hc, 0)))
    else:
        horns = ""
        for s in (-1, 1):
            d = f"M{s * 5} -126 C{s * 52} -142 {s * 104} -116 {s * 116} -50 C{s * 122} -4 {s * 150} 14 {s * 186} -34 C{s * 176} 40 {s * 106} 46 {s * 84} -14 C{s * 74} -52 {s * 50} -76 {s * 5} -78Z"
            horns += f'<path d="{d}" fill="{HORN}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M{s * 168} -12 C{s * 160} 10 {s * 146} 14 {s * 136} 6" stroke="{HORN_D}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{s * 24} -112 C{s * 54} -116 {s * 80} -100 {s * 92} -70" stroke="#fffaf0" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return f'{beard}{ears}{skull}{muz}{mouth}{eyes}{lids}{cheek}{horns}'


def _hoofleg(x, far=False, h=110):
    c = CREAM_D if far else CREAM
    return (f'<path d="M{x - 27} {-h} L{x - 25} -18 L{x + 25} -18 L{x + 27} {-h}Z" fill="{c}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{x - 31} -24 L{x + 31} -24 C{x + 38} -6 {x + 34} 2 {x + 28} 2 L{x - 30} 2 C{x - 36} 2 {x - 38} -6 {x - 31} -24Z" fill="#3c2b22" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M{x} -20 V0" stroke="#7a6253" stroke-width="5"/>')


LEGX, LEG_TOP = (-120, 200, -178, 252), -110
BODY = "M-236 -120 C-290 -250 -260 -400 -160 -452 C-90 -492 -20 -470 40 -440 C140 -430 240 -420 284 -340 C318 -270 312 -170 296 -110Z"
TOP = lambda x: -455 + ((x + 90) / 380) ** 2 * 130          # the line of the back, roughly


def _snowcap(p):
    return (f'<g id="{p}-cap"><path d="M-408 -262 C-400 -330 -350 -396 -290 -400 C-250 -404 -230 -412 -210 -430 C-170 -486 -100 -504 -40 -490 C40 -474 200 -456 270 -394 C300 -366 314 -320 318 -286 C296 -316 276 -290 250 -312 C220 -336 196 -306 164 -330 '
            f'C124 -358 92 -330 52 -352 C6 -376 -24 -344 -66 -366 C-110 -386 -140 -344 -178 -350 C-210 -354 -216 -320 -250 -326 C-290 -332 -300 -292 -334 -300 C-370 -306 -384 -270 -408 -262Z" fill="{SNOW}" stroke="{SNOW_L}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-160 -446 q50 -24 100 -10 M70 -430 q50 -2 90 16 M-340 -350 q20 -22 46 -24" stroke="#dcecfa" stroke-width="11" fill="none" stroke-linecap="round"/></g>')


def musk(p, rock=False, calf_in=False, flip=False, tufts=False):
    leg = lambda k, x, f: f'<g id="{p}-l{k}">{_hoofleg(x, f)}</g>'          # a walk: rotate each round its top, y LEG_TOP (x LEGX)
    far = leg(0, LEGX[0], True) + leg(1, LEGX[1], True)
    near = leg(2, LEGX[2], False) + leg(3, LEGX[3], False)
    body = f'<path d="{BODY}" fill="{HAIR}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
    saddle = (f'<path d="M-20 -452 C40 -448 110 -436 168 -420 C176 -380 150 -352 128 -366 C112 -340 84 -346 72 -364 C52 -342 22 -350 14 -372 C-14 -366 -40 -410 -20 -452Z" fill="{CREAM}" stroke="{CREAM_D}" stroke-width="6" stroke-linejoin="round"/>')
    bot = lambda x: -44 - 10 * math.sin(x / 40)
    up = _row(-206, 276, 44, lambda x: -346 + max(0, x) * .12, lambda x: -190, 64, (HAIR_M, HAIR, HAIR_L), 5)
    CX = 74
    if calf_in:
        l = _row(-214, CX - 24, 40, lambda x: -236, bot, 58, (HAIR, HAIR_M, HAIR_D), 7)
        r = _row(CX + 8, 286, 40, lambda x: -236, bot, 58, (HAIR_M, HAIR, HAIR_L), 8)
        ck = f'<g id="{p}-ck"><g transform="translate({CX} -128) scale(.72)">{_face(p + "k", True)}</g></g>'
        cl = (f'<path d="M{CX - 150} -240 L{CX + 150} -240 L{CX + 140} -80 C{CX + 90} -62 {CX - 90} -62 {CX - 140} -80Z" fill="#2c1c13"/><g transform="translate({CX} 0) scale(.7)">{_hoofleg(-44)}{_hoofleg(44)}</g>{ck}<g id="{p}-sk"><g id="{p}-cl">{l}</g><g id="{p}-cr">{r}</g></g>')
    else:
        cl = f'<g id="{p}-sk">{_row(-214, 286, 40, lambda x: -236, bot, 58, (HAIR, HAIR_M, HAIR_D, HAIR_M, HAIR_L), 7)}</g>'
    wool = ""
    if tufts: wool = f'<g id="{p}-tuft">' + "".join(f'<g transform="translate({x} {y}) scale({s})">{_wool()}</g>' for x, y, s in ((120, -262, .7), (-70, -240, .55), (236, -220, .55))) + '</g>'
    head = f'<g id="{p}-head" opacity="{0 if rock else 1}"><g transform="translate(-250 -262)">{_face(p)}</g></g>'
    snow = ""
    if rock:
        sd = "M-398 20 C-440 -120 -420 -300 -330 -372 C-280 -410 -236 -400 -206 -420 C-170 -470 -100 -492 -40 -478 C40 -462 190 -446 262 -388 C322 -330 330 -140 312 20Z"
        lines = "".join(f'<path d="M{x} {y} q10 26 2 52 M{x + 22} {y + 8} q8 22 0 42" stroke="#4f3a2d" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>' for x, y in
                        ((-366, -180), (-210, -120), (-120, -250), (-40, -150), (60, -290), (130, -170), (230, -260), (250, -130), (-250, -250)))
        hood = (f'<g id="{p}-hood"><path d="{sd}" fill="#7d5f4b" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
                f'<path d="M-398 20 C-420 -60 -420 -130 -410 -190 C-340 -60 -180 -50 -60 -70 C80 -40 240 -60 318 -190 C322 -110 318 -40 312 20Z" fill="#664a39" opacity=".8"/>'
                f'<path d="M-196 -330 C-176 -260 -180 -180 -204 -130" stroke="#5a4232" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>{lines}</g>'
                f'<g id="{p}-peek" opacity="0"><ellipse cx="-286" cy="-216" rx="34" ry="36" fill="#fff" stroke="{INK}" stroke-width="7"/><ellipse cx="-290" cy="-212" rx="22" ry="26" fill="#3b2416"/><circle cx="-298" cy="-224" r="9" fill="#fff"/><circle cx="-282" cy="-200" r="4" fill="#fff"/></g>')
        drift = (f'<g id="{p}-drift"><path d="M-450 26 C-420 -50 -330 -76 -240 -58 C-150 -96 -40 -60 40 -74 C140 -96 220 -56 290 -66 C350 -60 380 -16 392 26Z" fill="{SNOW}" stroke="{SNOW_L}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-470 12 H410 V44 H-470Z" fill="{SNOW}"/></g>')
        snow = hood + _snowcap(p) + drift
    sh = '<ellipse cx="0" cy="4" rx="320" ry="20" fill="#000" opacity=".12"/>'
    g = f'{sh}{far}{near}{body}{cl}<g id="{p}-s2">{up}</g>{saddle}{wool}{head}{snow}'
    if flip: g = f'<g transform="scale(-1 1)">{g}</g>'
    return f'<g id="{p}"><g id="{p}-in">{g}</g></g>'


def calf(p, flip=False):
    legs = "".join(f'<g id="{p}-l{k}"><g transform="translate({x} 0) scale(.8)">{_hoofleg(0, k > 1)}</g></g>' for k, x in ((2, -40), (3, 92), (0, -76), (1, 128)))
    body = f'<path d="M-110 -80 C-130 -180 -60 -226 20 -214 C110 -214 170 -180 164 -84 C160 -50 -96 -46 -110 -80Z" fill="{HAIR_L}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
    hair = _row(-90, 146, 34, lambda x: -130, lambda x: -50, 50, (HAIR_L, HAIR_M), 3, 4) + _row(-70, 130, 40, lambda x: -176, lambda x: -106, 52, (HAIR_M, HAIR_L), 4, 4)
    g = f'<ellipse cx="20" cy="4" rx="150" ry="13" fill="#000" opacity=".12"/>{legs}{body}{hair}<g id="{p}-head"><g transform="translate(-104 -176) scale(.74)">{_face(p, True)}</g></g>'
    if flip: g = f'<g transform="scale(-1 1)">{g}</g>'
    return f'<g id="{p}"><g id="{p}-in">{g}</g></g>'


def _wool():
    pts = ((-46, 8, 30), (-20, -20, 34), (18, -24, 36), (48, 0, 30), (22, 20, 32), (-18, 22, 30), (0, 0, 40))
    return ("".join(f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="{WOOL_D}"/>' for x, y, r in pts) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WOOL}"/>' for x, y, r in pts)
            + f'<path d="M-50 6 q14 -22 30 -4 q-4 18 -16 10 M-4 -26 q24 -18 36 4 q-6 18 -20 8 M0 16 q20 -14 36 4 M-66 20 q-18 10 -12 26 M62 -16 q20 -10 20 -28" stroke="{WOOL_L}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M-70 24 q-16 8 -12 22 M64 -18 q18 -8 18 -24 M44 34 q14 8 12 22" stroke="{WOOL_D}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def tuft(p): return f'<g id="{p}"><g id="{p}-in">{_wool()}</g></g>'


def _twig(x, y, s=1.0):
    d = "M0 0 C-6 -60 -30 -110 -70 -150 M-14 -70 C-10 -120 10 -150 14 -200 M4 -130 C30 -150 50 -160 74 -196 M-40 -116 C-60 -110 -80 -112 -104 -124 M0 0 C14 -40 50 -70 90 -84"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" stroke="#7a4a34" stroke-width="13" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#b0714d" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="4" rx="60" ry="16" fill="#fff"/></g>'


def twig(p):
    return (f'<g id="{p}">{_twig(0, 0, 1.4)}<g id="{p}-w0"><g transform="translate(-100 -214) scale(.7)">{_wool()}</g></g><g id="{p}-w1"><g transform="translate(104 -270) scale(.6)">{_wool()}</g></g></g>')


def sniff(p):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-{k}"><path d="M{k * 40} {-k * 6} q-16 -22 0 -44 q16 -22 0 -44" stroke="#e39a4a" stroke-width="11" fill="none" stroke-linecap="round"/></g>' for k in range(3)) + '</g>'


def nest(p):
    r = random.Random(4); front = back = ""
    for k in range(9): back += f'<g transform="translate({-240 + k * 60} {-70 - 30 * math.sin(math.pi * k / 8):.0f}) scale(.95) rotate({r.uniform(-40, 40):.0f})">{_wool()}</g>'
    for k in range(9): front += f'<g transform="translate({-250 + k * 62} {-16 + 24 * math.sin(math.pi * k / 8):.0f}) scale({1.0 + r.uniform(-.06, .1):.2f}) rotate({r.uniform(-40, 40):.0f})">{_wool()}</g>'
    return f'<g id="{p}">{front}</g>'


def deep(p):
    """a deep drift across the whole picture, its top at y 0 in the middle; no bottom edge"""
    return (f'<g id="{p}"><path d="M-1900 90 C-1200 30 -700 -4 0 0 C700 4 1200 40 1900 80 V900 H-1900Z" fill="{SNOW}"/><path d="M-1900 90 C-1200 30 -700 -4 0 0 C700 4 1200 40 1900 80" stroke="{SNOW_L}" stroke-width="10" fill="none"/>'
            + "".join(f'<path d="M{x} {y} q90 -18 180 0" stroke="#d6ecfb" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, y in ((-700, 70), (-260, 110), (200, 60), (520, 120))) + '</g>')


# ------------------------------------------------------------------ picture boards, 1000 x 620, anchored at the middle
def _card(p, inner, fill="#dff1ff", edge="#7fb0d6"):
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-500" y="-310" width="1000" height="620" rx="44"/></clipPath></defs>'
            f'<rect x="-514" y="-298" width="1028" height="624" rx="54" fill="#1b3a57" opacity=".18"/><rect x="-500" y="-310" width="1000" height="620" rx="44" fill="{fill}"/>'
            f'<g clip-path="url(#{p}cl)">{inner}</g><rect x="-500" y="-310" width="1000" height="620" rx="44" fill="none" stroke="{edge}" stroke-width="14"/></g>')


def coatboard(p):
    """a slice through the coat: skin, short soft wool, long hair combed over it; the wind (-wind) slides over the top"""
    r = random.Random(8)
    skin = f'<rect x="-520" y="230" width="1040" height="110" fill="#e9b79a"/><path d="M-520 230 H520" stroke="{INK}" stroke-width="9"/>'
    soft = "".join(f'<g transform="translate({x} {y}) scale(.95) rotate({r.uniform(-60, 60):.0f})">{_wool()}</g>' for y in (128, 192) for x in range(-500, 540, 84))
    longh = ""
    for x in range(-620, 520, 56):
        longh += (f'<path d="M{x} 226 C{x + 10} 90 {x + 60} -30 {x + 230} -60" stroke="{INK}" stroke-width="24" fill="none" stroke-linecap="round"/>'
                  f'<path d="M{x} 226 C{x + 10} 90 {x + 60} -30 {x + 230} -60" stroke="{HAIR_L if (x // 56) % 2 else HAIR_M}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    wind = ""
    for x, y in ((-460, -230), (-80, -180), (200, -250), (-300, -130)):
        d = f"M{x} {y} q80 -34 160 0 q70 30 130 -6"
        wind += f'<path d="{d}" stroke="#7fb4de" stroke-width="18" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
    wind += "".join(f'<circle cx="{r.uniform(-480, 480):.0f}" cy="{r.uniform(-290, -100):.0f}" r="{r.choice((9, 12, 15))}" fill="#fff" stroke="#8fb3da" stroke-width="4"/>' for _ in range(16))
    return _card(p, f'{skin}<g id="{p}-soft">{soft}</g><g id="{p}-long">{longh}</g><g id="{p}-wind">{wind}</g>')


def _sunlet(x, y, s=1.0):
    rays = "".join(f'<path d="M0 -44 V-60" transform="rotate({a})" stroke="#ff9a2e" stroke-width="10" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return f'<g transform="translate({x} {y}) scale({s})">{rays}<circle r="34" fill="#ffd23f" stroke="#ff9a2e" stroke-width="7"/><circle cx="-11" cy="-5" r="4.5" fill="#7a4a10"/><circle cx="11" cy="-5" r="4.5" fill="#7a4a10"/><path d="M-12 9 q12 12 24 0" stroke="#7a4a10" stroke-width="5" fill="none" stroke-linecap="round"/></g>'


def warmboard(p):
    """left: a tuft of a sheep's white wool with one little sun; right: a tuft of brown musk ox wool with eight (-s1..-s8)"""
    white = _wool().replace(WOOL_D, "#a9b4c4").replace(WOOL_L, "#dfe6ef").replace(WOOL, "#ffffff")
    left = f'<rect x="-510" y="-320" width="510" height="640" fill="#cfe6f8"/><g transform="translate(-250 180) scale(1.45)">{white}</g>{_sunlet(-250, -36, 1.1)}'
    suns = "".join(f'<g id="{p}-s{k + 1}">{_sunlet(82 + (k % 4) * 112, -92 + (k // 4) * 112, .8)}</g>' for k in range(8))
    right = f'<rect x="0" y="-320" width="510" height="640" fill="#ffe7bd"/><g transform="translate(250 190) scale(1.45)">{_wool()}</g>{suns}'
    return _card(p, left + right + '<path d="M0 -320 V320" stroke="#7fb0d6" stroke-width="12"/>')


def cousins(p):
    """a family picture: a sheep, a musk ox, a goat (-a -b -c)"""
    hill = '<path d="M-520 170 C-200 130 200 130 520 170 L520 330 L-520 330Z" fill="#ffffff"/>'
    sheep = f'<g id="{p}-a"><g transform="translate(-350 236) scale(.5)">{art2.lamb(p + "lamb")}</g></g>'
    goat = f'<g id="{p}-c"><g transform="translate(385 236) scale(.5)">{A77.goat(True)(p + "goat")}</g></g>'
    ox = f'<g id="{p}-b"><g transform="translate(64 236) scale(.54)">{musk(p + "ox")}</g></g>'
    return _card(p, hill + sheep + goat + ox, "#bfe6ff")


def musk_thumb(p): return musk(p)


# ------------------------------------------------------------------ places: the wide open tundra
def _tundra(p, sky, ridge, plain, near_col="#ffffff", lowsun=None):
    far = art._sky(p, *sky) + (art._sun(p + "sun", *lowsun) if lowsun else "") + art._cloud(p + "c1", 620, 170, .9) + art._cloud(p + "c2", 1420, 110, .7) + \
        f'<path d="M-500 620 C-200 560 100 590 420 560 S1000 600 1300 556 S2000 590 2420 560 L2420 800 L-500 800Z" fill="{ridge}"/>'
    mid = f'<path d="M-500 700 C0 650 500 700 1000 676 S1900 660 2420 700 L2420 900 L-500 900Z" fill="{plain}"/>' + "".join(_twig(x, y, s) for x, y, s in ((90, 745, .42), (1240, 742, .38), (1830, 744, .42)))
    near = (f'<path d="M-500 796 C100 770 700 800 1200 782 S2000 776 2420 796 L2420 1980 L-500 1980Z" fill="{near_col}"/><path d="M-500 796 C100 770 700 800 1200 782 S2000 776 2420 796" stroke="#b9d6ef" stroke-width="8" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="9" fill="#dcecfb"/>' for x, y, w in ((240, 1000, 120), (1000, 1030, 150), (1700, 990, 110), (620, 870, 80), (1420, 864, 90))))
    return far, mid, near


def bg_tundra(p): return _tundra(p, ("#9fd4f7", "#eef8ff"), "#d3e7f8", "#e9f4fd", lowsun=(1660, 210, 74, "#fff3b8"))
def bg_tundra_eve(p): return _tundra(p, ("#f59db9", "#ffe3b0"), "#eccbe2", "#f7e3f0", "#fffafc", lowsun=(1500, 520, 96, "#ffcf70"))
def bg_tundra_snow(p):
    far, mid, near = _tundra(p, ("#9fb6d6", "#e6eef8"), "#c6d6e8", "#dde8f4")
    return far, mid, near + A25.snowfall(p, 78, 90)


art.BG.update({"tundra": bg_tundra, "tundra_eve": bg_tundra_eve, "tundra_snow": bg_tundra_snow})
art.PLACE.update({"tundra": "the wide open tundra", "tundra_eve": "the tundra at sunset", "tundra_snow": "the tundra in falling snow"})
