"""Pictures for za_ep70 "Who Is Running on Top of the Water?" (Jungle week, Dec 21 2026). New places, props and one new pose of Mango (registered here
as the kind "monkey_up"); no older character, place or prop is drawn differently.

The green basilisk is drawn from what was read on Dec 21 2026 (quotes in episodes/za_ep70.py): bright green with white or light-blue markings
(Smithsonian's National Zoo), a crest on head, back and tail (SF Zoo, National Geographic), hind legs much longer than the front ones and long toes
(National Zoo), flaps of skin along the toes of the back feet (SF Zoo, National Geographic), a very long tail (SF Zoo), yellow belly (SF Zoo). The
smile, the cheek and the exact shapes are a cartoon.

Props (drawn IN FRONT of the actors, in the order they are listed):
  runner(p)    the basilisk upright on its two back legs, facing RIGHT; (0, 0) is the water under its hips. About 560 tall, tail tip at x -560, snout at x 330.
               Parts: -in (bob), -lf -lb (back legs, rotate round "0 -190"), -af (arms, round "128 -330"), -tail (round "-30 -190"), -hd (head, round
               "160 -400"), -sp (the splash at its feet, scale round "0 0"), -eye-lid.
  sitter(p)    the basilisk on all fours, facing RIGHT, feet on y 0; tail tip at x -470, snout at x 330, crest top y -330. Parts: -in, -hd (round
               "130 -150"), -tail (round "-130 -90"), -toe (the near back foot, lifts round "-70 -70"), -eye-lid. sitter_l = facing LEFT.
  splash(p)    a crown of water, anchored at its foot, about 420 wide and 250 tall (scale it up from 0 round "0 0": -in).
  shoes(p)     two big leaves tied on with vine: (0, 0) is where Mango stands (scale 1 = her scale). Parts: -l -r (rotate round their heels).
  leaf(p)      one of the big leaves alone, anchored at its middle.
  wfront(p, x0, x1, top)  the pool's water in FRONT of what dives into it, from x0 to x1, from y `top` down.
  ring(p)      ripples, anchored at their middle (-in).
  toeboard(p)  a picture board, 1500 x 820, anchored at its middle: a big back foot with five long toes; -f0..-f4 = the flaps of skin along each toe
               (scaleY round "0 0": .15 folded, 1 spread), -foot (sway).
  slapboard(p) a picture board, 1500 x 820: the water cut from the side; -foot (moves with y: 0 above, 200 = in the water), -cav (the pocket of air,
               scale round "0 -40": 0 = shut, 1 = open), -dr (drops, opacity).
  diveboard(p) a picture board, 1500 x 820: the pool cut from the side, the basilisk resting on the bottom; -b0..-b5 bubbles, -hand the clock's long hand
               (rotate round "540 -210": 60 degrees = ten minutes).
Kind "monkey_up": Mango hanging by both long arms from a branch: (0, 0) is where her feet would be, her hands hold on at y -486; -sw = the whole of her
(rotate round "0 -486" to swing). Same head, face and tail as "monkey".
Places (feet on the banks stand at y 930):
  "lilypool"   a green jungle pool with a bank on the left (to about x 430) and on the right (from about x 1500), a long branch across the whole top
               (its under side at y BR = 150), lily pads; what runs on the water runs at y WL = 868.
  "pool_eve"   the same at sunset.
  "puddlepath" a jungle path with one wide shallow puddle, middle (1180, 948), 330 half wide.
  "mosslog"    the near edge of the pool: soft moss at the left (to about x 760), a mossy log lying along the water's edge from x 760 to x 1420, its top at y LOG = 800;
               the pool behind and to the right.
"""
import math, random
import art, art2, kit
import art_za_ep22 as A22
from art import INK, eye
from art2 import _leaf

G, G_D, G_L, LN, BEL, BLU, YEL = "#5fce3e", "#3f9f33", "#a4ec6e", "#1d5230", "#e9f58c", "#bdf0ff", "#ffcf3a"
WATER, WATER_D, WATER_L = "#3fb7a4", "#2b9483", "#d2f7ea"
BANK, BANK_D, MOSS = "#4aa85a", "#3c9550", "#7cc95e"
BR, WL, LOG = 150, 868, 800


def _s(d, w, col, ow=16): return (f'<path d="{d}" stroke="{LN}" stroke-width="{w + ow}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                                  f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def _head(pid):
    """the head, facing RIGHT; (0, 0) is the back of the neck"""
    crest = (f'<path d="M20 -66 C-10 -110 -20 -160 -4 -204 C40 -196 86 -150 96 -92Z" fill="{G_L}" stroke="{LN}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M34 -80 L8 -176 M58 -86 L40 -166" stroke="{G_D}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M-18 -40 C-56 -64 -78 -104 -72 -138 C-36 -132 -2 -104 12 -66Z" fill="{G_L}" stroke="{LN}" stroke-width="9" stroke-linejoin="round"/>')
    sh = 'M-34 -24 C-40 -80 20 -112 84 -100 C120 -94 150 -72 186 -60 C212 -50 212 -14 186 -6 C130 12 60 24 10 26 C-20 24 -32 4 -34 -24Z'
    return (f'<g id="{pid}-hd">{crest}<path d="{sh}" fill="{G}" stroke="{LN}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-10 20 C60 24 140 12 190 -8 C150 -2 90 -4 60 -8 C30 -4 4 4 -10 20Z" fill="{BEL}"/>'
            f'<path d="M92 -8 C130 6 164 0 192 -20" stroke="{LN}" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="184" cy="-42" r="5" fill="{LN}"/>'
            f'<ellipse cx="88" cy="-22" rx="17" ry="10" fill="#ff9fb4" opacity=".8"/>{eye(pid + "-eye", 86, -66, 30, iris="#e08a00", lid=G)}</g>')


def _crest(pts, h, col=G_L):
    """a scalloped crest along the points (the back's outline), standing up by h"""
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        d += f" Q{(x0 + x1) / 2 + nx * h * 1.7:.0f} {(y0 + y1) / 2 + ny * h * 1.7:.0f} {x1} {y1}"
    return f'<path d="{d}" fill="{col}" stroke="{LN}" stroke-width="9" stroke-linejoin="round"/>'


def _toes(x, y, col, k=1.0): return "".join(_s(f"M{x} {y} L{x + dx * k:.0f} {y + dy * k:.0f}", 13, col, 11) for dx, dy in ((70, -26), (96, -4), (74, 14)))


def runner(p):
    def leg(name, col, a0): return f'<g id="{p}-{name}">{_toes(26, -14, col)}{_s("M0 -190 C70 -170 96 -130 60 -96 C36 -70 6 -50 26 -14", 38, col)}</g>'
    tail = (f'<g id="{p}-tail">{_crest([(-90, -206), (-160, -180), (-230, -150), (-300, -122)], 30)}'
            f'<path d="M-10 -232 C-120 -230 -260 -150 -380 -90 C-450 -56 -510 -40 -566 -44 C-500 -16 -420 -22 -350 -50 C-230 -94 -120 -130 0 -140Z" fill="{G}" stroke="{LN}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-160 -176 l-14 34 M-240 -138 l-12 30 M-320 -98 l-8 26 M-400 -62 l-4 18" stroke="{G_D}" stroke-width="12" stroke-linecap="round"/></g>')
    back = _crest([(116, -414), (74, -362), (34, -310), (0, -258), (-26, -208)], 44)
    body = (f'<path d="M-50 -170 C-60 -250 40 -350 116 -420 C150 -440 196 -410 186 -370 C170 -290 110 -190 40 -140 C0 -118 -44 -126 -50 -170Z" fill="{G}" stroke="{LN}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M178 -366 C160 -290 104 -196 40 -150 C70 -210 120 -290 146 -370Z" fill="{BEL}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLU}"/>' for x, y, r in ((96, -350, 10), (58, -296, 11), (24, -236, 10), (0, -186, 8), (90, -286, 7))))
    arm = f'<g id="{p}-af">{_s("M128 -330 C170 -300 190 -280 178 -250", 20, G, 14)}{_s("M178 -250 l26 -2 M178 -250 l18 16", 8, G, 9)}</g>'
    arm2 = f'<g id="{p}-ab">{_s("M150 -338 C200 -320 222 -300 218 -272", 18, G_D, 14)}</g>'
    sp = (f'<g id="{p}-sp"><path d="M-90 6 C-80 -40 -60 -56 -40 -20 C-30 -70 0 -80 10 -24 C30 -70 66 -60 60 -14 C96 -44 116 -20 120 6 C60 26 -40 26 -90 6Z" fill="{WATER_L}" stroke="{WATER_D}" stroke-width="6" stroke-linejoin="round"/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{WATER_D}" stroke-width="4"/>' for x, y, r in ((-120, -50, 10), (-84, -84, 8), (130, -56, 10), (96, -86, 7), (-150, -14, 8))) + '</g>')
    return (f'<g id="{p}"><g id="{p}-in">{arm2}{leg("lb", G_D, 0)}{tail}{back}{body}<g transform="translate(160 -400) rotate(-6)">{_head(p)}</g>{leg("lf", G, 0)}{arm}</g>{sp}</g>')


def runner_l(p): return f'<g id="{p}"><g transform="scale(-1 1)">{runner(p + "q").replace(p + "q", p)}</g></g>'.replace(f'<g id="{p}"><g transform', f'<g id="{p}-out"><g transform', 1)


def _sit(p):
    tail = (f'<g id="{p}-tail">{_crest([(-150, -128), (-210, -104), (-270, -76), (-326, -50)], 24)}'
            f'<path d="M-110 -138 C-220 -130 -320 -60 -400 -40 C-440 -32 -470 -44 -480 -60 C-470 -10 -420 -2 -370 -8 C-280 -18 -200 -50 -110 -50Z" fill="{G}" stroke="{LN}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-190 -112 l-8 34 M-256 -80 l-8 30 M-326 -48 l-6 24" stroke="{G_D}" stroke-width="12" stroke-linecap="round"/></g>')
    far = _s("M96 -80 C120 -50 126 -30 118 -10 l30 0", 20, G_D, 14) + _s("M-40 -70 C0 -60 10 -40 -8 -10 l54 0", 22, G_D, 14)
    back = _crest([(96, -168), (40, -170), (-16, -166), (-70, -154), (-120, -134)], 46)
    body = (f'<path d="M-150 -100 C-120 -160 0 -180 90 -174 C160 -168 180 -120 150 -80 C110 -44 -20 -34 -90 -44 C-140 -52 -166 -72 -150 -100Z" fill="{G}" stroke="{LN}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M150 -84 C110 -48 -20 -38 -80 -46 C-20 -70 80 -76 150 -84Z" fill="{BEL}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLU}"/>' for x, y, r in ((60, -138, 10), (0, -134, 11), (-56, -124, 9), (30, -108, 7))))
    hind = f'<g id="{p}-toe">{_toes(-26, -12, G, 1.1)}{_s("M-70 -86 C-20 -100 10 -70 -26 -44 C-50 -30 -50 -18 -26 -12", 34, G)}</g>'
    fore = _s("M120 -96 C160 -70 150 -40 142 -10 l34 0", 24, G, 14)
    return f'<g id="{p}-in">{far}{tail}{back}{body}<g transform="translate(136 -150)">{_head(p)}</g>{hind}{fore}</g>'


def sitter(p): return f'<g id="{p}">{_sit(p)}</g>'
def sitter_l(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_sit(p)}</g></g>'


def peeker(p):
    """the basilisk coming up out of the water, facing LEFT: only what is above the water line (y 0) shows; -up: y 380 = all under, 118 = head out"""
    return (f'<g id="{p}"><clipPath id="{p}-pc"><rect x="-700" y="-700" width="1400" height="700"/></clipPath><g clip-path="url(#{p}-pc)"><g id="{p}-up" transform="translate(0 380)"><g transform="scale(-1 1)">{_sit(p)}</g></g></g>'
            f'<path d="M-330 2 q50 -14 100 0 t100 0 t100 0 t100 0 t100 0" stroke="{WATER_L}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def splash(p):
    return (f'<g id="{p}"><g id="{p}-in"><path d="M-200 10 C-190 -70 -160 -120 -140 -60 C-130 -170 -90 -210 -70 -90 C-50 -230 0 -270 16 -110 C40 -220 90 -210 92 -80 C120 -160 160 -130 156 -50 C190 -90 210 -40 206 10 C100 40 -100 40 -200 10Z" fill="{WATER_L}" stroke="{WATER_D}" stroke-width="8" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} {y} q-14 24 0 32 q14 -8 0 -32Z" fill="#fff" stroke="{WATER_D}" stroke-width="5"/>' for x, y in ((-230, -120), (-150, -220), (-30, -300), (100, -270), (200, -190), (260, -90))) + '</g></g>')


def _bigleaf(): return (f'<path d="M-30 0 C10 -84 150 -96 236 -20 C160 60 20 60 -30 0Z" fill="#4fb56c" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                        '<path d="M-20 0 C60 -16 150 -20 220 -18 M50 -12 l30 -34 M110 -18 l30 -28 M60 -8 l34 24 M120 -14 l30 22" stroke="#2f8a4c" stroke-width="7" fill="none" stroke-linecap="round"/>')


def shoes(p):
    tie = lambda x: f'<path d="M{x - 26} -34 q26 16 52 0 M{x - 26} -22 q26 16 52 0" stroke="#8a5a2c" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{x + 20} -30 q24 -26 30 -2 q-8 14 -30 2" stroke="#8a5a2c" stroke-width="7" fill="none"/>'
    return (f'<g id="{p}"><g id="{p}-l"><g transform="translate(-60 6) scale(-.95 .8)">{_bigleaf()}</g>{tie(-60)}</g><g id="{p}-r"><g transform="translate(60 6) scale(.95 .8)">{_bigleaf()}</g>{tie(60)}</g></g>')


def leaf(p): return f'<g id="{p}"><g id="{p}-in"><g transform="translate(-103 0)">{_bigleaf()}</g></g></g>'


def _rip(pts, col=WATER_L, w=8): return "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y in pts)


def wfront(p, x0, x1, top, h=700):
    return (f'<g id="{p}"><clipPath id="{p}-cl"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{h}"/></clipPath><g clip-path="url(#{p}-cl)"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{h}" fill="{WATER}"/>'
            + _rip([(x, y) for x in range(int(x0) + 40, int(x1) - 100, 330) for y in (top + 40 + (x // 10) % 40, top + 120 + (x // 7) % 40)]) + '</g></g>')


def pfront(p):
    """a little of the puddle's water in FRONT of somebody who sits in it, anchored at its middle"""
    return f'<g id="{p}"><path d="M-170 -6 C-120 -26 -60 -2 0 -10 S120 -26 170 -6 C170 42 100 56 0 56 S-170 42 -170 -6Z" fill="#6cc3dc"/><path d="M-170 -6 C-120 -26 -60 -2 0 -10 S120 -26 170 -6" stroke="#d9f4fb" stroke-width="8" fill="none" stroke-linecap="round"/></g>'


def drops(p):
    """water dripping, anchored at the middle: -d0..-d4 (tween y and opacity)"""
    return f'<g id="{p}">' + "".join(f'<path id="{p}-d{k}" d="M{x} {y} q-14 24 0 32 q14 -8 0 -32Z" fill="#d9f4fb" stroke="#4a9fba" stroke-width="5"/>' for k, (x, y) in enumerate(((-90, -60), (-40, 20), (20, -20), (70, 30), (104, -70)))) + '</g>'


def ring(p): return f'<g id="{p}"><g id="{p}-in"><ellipse rx="120" ry="20" fill="none" stroke="{WATER_L}" stroke-width="8"/><ellipse rx="190" ry="33" fill="none" stroke="{WATER_L}" stroke-width="6" opacity=".7"/></g></g>'


# ------------------------------------------------------------------ picture boards
def _box(p, inner, x=-750, y=-410, w=1500, h=820):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><clipPath id="{p}-bx"><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="24"/></clipPath>'
            f'<g clip-path="url(#{p}-bx)">{inner}</g>')


def toeboard(p):
    bg = (f'<rect x="-750" y="-410" width="1500" height="820" fill="{WATER}"/>' + _rip(((-700, -300), (-520, 300), (420, -320), (560, 260), (-680, 60), (600, -40)), WATER_L, 9))
    toes = ""
    for k, (a, L) in enumerate(((-52, 300), (-26, 400), (0, 470), (26, 400), (52, 290))):
        n = 7; fr = "M0 0"
        for j in range(n): fr += f" Q{L * (j + .5) / n:.0f} {-96 * math.sin(math.pi * (j + 1) / (n + 1)):.0f} {L * (j + 1) / n:.0f} {-52 * math.sin(math.pi * (j + 1.2) / (n + 1.4)):.0f}"
        low = fr.replace("M0 0", "M0 0"); up = f'<path d="{fr} L{L} 0Z" fill="{BEL}" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
        toes += (f'<g transform="translate(-160 10) rotate({a})"><g id="{p}-f{k}">{up}<g transform="scale(1 -1)">{up}</g></g>{_s(f"M0 0 L{L} 0", 40, G)}'
                 f'<path d="M{L} -6 q34 -4 48 8 q-20 10 -48 6Z" fill="{LN}"/><path d="M{L * .35:.0f} -12 v24 M{L * .65:.0f} -11 v22" stroke="{G_D}" stroke-width="7" stroke-linecap="round"/></g>')
    foot = f'<g id="{p}-foot">{toes}{_s("M-560 -40 C-420 -30 -300 -10 -160 10", 96, G, 20)}<circle cx="-160" cy="10" r="66" fill="{G}"/><circle cx="-420" cy="-34" r="13" fill="{BLU}"/><circle cx="-320" cy="-4" r="11" fill="{BLU}"/><circle cx="-240" cy="-22" r="12" fill="{BLU}"/></g>'
    return f'<g id="{p}">{_box(p, bg + foot)}</g>'


def slapboard(p):
    sky, w = "#c9f1fb", WATER
    bg = f'<rect x="-750" y="-410" width="1500" height="370" fill="{sky}"/><rect x="-750" y="-40" width="1500" height="450" fill="{w}"/><path d="M-750 -40 H750" stroke="{WATER_L}" stroke-width="12"/>' + _rip(((-680, 60), (-560, 200), (420, 90), (540, 240), (-640, 320), (400, 330)), WATER_L, 8)
    cav = (f'<g id="{p}-cav"><path d="M-250 -46 C-230 70 -200 190 0 196 C200 190 230 70 250 -46Z" fill="{sky}" stroke="{WATER_L}" stroke-width="12"/><path d="M-160 60 q-10 60 40 96" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    foot = (f'<g id="{p}-foot">{_s("M-120 -560 C-60 -420 -130 -320 -90 -210", 84, G, 20)}' + "".join(_s(f"M-90 -205 L{x} {y}", 30, G, 16) for x, y in ((150, -236), (190, -196), (150, -160)))
            + f'<path d="M20 -200 q30 40 60 0 q30 40 60 0" fill="{BEL}" stroke="{LN}" stroke-width="7"/><circle cx="-96" cy="-206" r="40" fill="{G}"/><circle cx="-100" cy="-330" r="12" fill="{BLU}"/><circle cx="-86" cy="-270" r="10" fill="{BLU}"/></g>')
    dr = f'<g id="{p}-dr" opacity="0">' + "".join(f'<path d="M{x} {y} q-16 28 0 38 q16 -10 0 -38Z" fill="{WATER_L}" stroke="{WATER_D}" stroke-width="5"/>' for x, y in ((-330, -130), (-390, -210), (-290, -250), (330, -140), (400, -220), (300, -270))) + '</g>'
    return f'<g id="{p}">{_box(p, bg + cav + foot + dr)}</g>'


def diveboard(p):
    bg = (f'<rect x="-750" y="-410" width="1500" height="200" fill="#c9f1fb"/><rect x="-750" y="-230" width="1500" height="640" fill="{WATER}"/><path d="M-750 -230 H750" stroke="{WATER_L}" stroke-width="12"/>'
          f'<path d="M-750 290 C-400 250 0 310 380 270 S700 280 760 270 V420 H-750Z" fill="#a98452"/>'
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5}" fill="#8f98a0" stroke="{INK}" stroke-width="7"/>' for x, y, r in ((-600, 300, 60), (330, 310, 46), (560, 300, 80)))
          + "".join(f'<path d="M{x} 300 q-24 -70 0 -130 q24 -60 0 -120" stroke="#2f8a4c" stroke-width="16" fill="none" stroke-linecap="round"/>' for x in (-670, -510, 440, 660))
          + "".join(f'<ellipse cx="{x}" cy="-230" rx="80" ry="16" fill="#58b85a" stroke="{INK}" stroke-width="7"/>' for x in (-540, -300, 200)))
    liz = f'<g transform="translate(-60 300) scale(1.0)">{sitter(p + "z")}</g>'
    veil = f'<rect x="-750" y="-224" width="1500" height="640" fill="{WATER}" opacity=".16"/>'
    bub = "".join(f'<circle id="{p}-b{k}" cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".35" stroke="#fff" stroke-width="6"/>' for k, (x, y, r) in enumerate(((250, 60, 16), (274, 10, 11), (244, -40, 18), (280, -90, 12), (252, -140, 15), (276, -180, 10))))
    clock = (f'<circle cx="540" cy="-210" r="112" fill="#fff" stroke="{INK}" stroke-width="12"/>' + "".join(f'<path d="M540 -306 v18" stroke="{INK}" stroke-width="8" transform="rotate({a} 540 -210)"/>' for a in range(0, 360, 30))
             + f'<path d="M540 -210 L540 -302 A92 92 0 0 1 619.7 -256Z" fill="{YEL}" opacity=".75"/><path d="M540 -210 L494 -182" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><g id="{p}-hand"><path d="M540 -210 V-292" stroke="#e8402f" stroke-width="12" stroke-linecap="round"/></g><circle cx="540" cy="-210" r="11" fill="{INK}"/>')
    return f'<g id="{p}">{_box(p, bg + liz + veil + bub + clock)}</g>'


# ------------------------------------------------------------------ Mango hanging by her two long arms
def monkey_up(pid):
    s = art2.monkey(pid); c = art2.MON; ln = c["line"]
    a = s.index(f'<g id="{pid}-al">'); b = s.index(f'<g id="{pid}-ar">'); e = s.index('</g>', b) + 4
    def limb(d, w=28): return f'<path d="{d}" stroke="{ln}" stroke-width="{w + 16}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c["fur"]}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    def hand(x, y): return f'<circle cx="{x}" cy="{y}" r="24" fill="{c["dark"]}" stroke="{ln}" stroke-width="7"/>'
    arms = (f'<g id="{pid}-al">{limb("M-58 -206 C-150 -220 -190 -340 -168 -480")}{hand(-168, -486)}</g><g id="{pid}-ar">{limb("M58 -206 C150 -220 190 -340 168 -480")}{hand(168, -486)}</g>')
    s = s[:a] + arms + s[e:]
    s = s.replace('<ellipse cx="0" cy="4" rx="110" ry="14" fill="#000" opacity=".13"/>', "").replace(f'<g id="{pid}">', f'<g id="{pid}"><g id="{pid}-sw">', 1) + "</g>"
    return s


art2.RIGS["monkey_up"] = dict(art2.RIGS["monkey"], build=monkey_up)
kit.PT["monkey_up"] = kit.PT["monkey"]; kit.BOX["monkey_up"] = (-200, 200, -510)


# ------------------------------------------------------------------ places
def _pad(x, y, r, fl=None):
    s = (f'<path d="M{x} {y} L{x + r} {y - r * .1:.0f} A{r} {r * .28:.0f} 0 1 1 {x + r * .8:.0f} {y - r * .17:.0f}Z" fill="#58b85a" stroke="#2c7a40" stroke-width="6" stroke-linejoin="round"/>'
         f'<path d="M{x} {y} L{x - r * .7:.0f} {y - r * .08:.0f} M{x} {y} L{x - r * .3:.0f} {y + r * .2:.0f}" stroke="#2c7a40" stroke-width="4" opacity=".5"/>')
    if fl: s += "".join(f'<ellipse cx="{x}" cy="{y - 24}" rx="9" ry="24" fill="{fl}" stroke="#a83a6a" stroke-width="4" transform="rotate({a} {x} {y - 4})"/>' for a in (-56, 56, -28, 28, 0))
    return s


def _pool(y0=780):
    return (f'<rect x="-500" y="{y0}" width="2920" height="1400" fill="{WATER}"/><path d="M-500 {y0 + 6} H2420" stroke="{WATER_D}" stroke-width="16" opacity=".5"/>'
            + f'<path d="M-500 {y0 + 60} C0 {y0 + 40} 500 {y0 + 70} 960 {y0 + 50} S1900 {y0 + 40} 2420 {y0 + 60}" stroke="{WATER_L}" stroke-width="7" fill="none" opacity=".5"/>')


def _far(p):
    far, mid, _ = art2.bg_jungle(p)
    bank = ('<path d="M-500 744 C200 726 800 750 1300 734 S2100 740 2420 746 L2420 800 L-500 800Z" fill="#3f9e5c"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2f8a4c"/>' for x, y, rx, ry in ((160, 748, 130, 40), (620, 740, 150, 44), (1010, 742, 120, 36), (1420, 742, 160, 42), (1900, 746, 140, 40))))
    return far, mid, bank


def bg_lilypool(p):
    far, mid, bank = _far(p)
    pads = _pad(620, 836, 74) + _pad(1330, 846, 84, "#ff9ac4") + _pad(980, 822, 56) + _pad(700, 1020, 110, "#ff9ac4") + _pad(1260, 1040, 120) + _pad(1000, 1090, 90)
    left = (f'<path d="M-500 884 L300 884 C390 890 440 930 452 1000 L470 1400 L-500 1400Z" fill="{BANK}" stroke="{BANK_D}" stroke-width="10"/>' + _leaf(-60, 1010, 1.4, -60, "#2f8a4c") + _leaf(60, 1040, 1.1, -100, "#3f9e5c"))
    right = (f'<path d="M2420 884 L1640 884 C1540 890 1494 930 1482 1000 L1464 1400 L2420 1400Z" fill="{BANK}" stroke="{BANK_D}" stroke-width="10"/>' + _leaf(1960, 1010, 1.4, -130, "#2f8a4c") + _leaf(1840, 1050, 1.1, -90, "#3f9e5c")
             + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/><circle cx="{x}" cy="{y}" r="5" fill="#fff6c0"/>' for x, y, c in ((1700, 1010, "#ff7aa2"), (1600, 960, "#ffb347"), (220, 990, "#ff7aa2"), (330, 1030, "#fff"))))
    trunks = "".join(f'<path d="M{x - 70} 900 C{x - 50} 500 {x - 60} 200 {x - 60} -300 L{x + 60} -300 C{x + 60} 200 {x + 50} 500 {x + 76} 900Z" fill="#7a5632"/><path d="M{x + 14} 900 C{x + 20} 500 {x + 16} 200 {x + 16} -300 L{x + 60} -300 C{x + 60} 200 {x + 50} 500 {x + 76} 900Z" fill="#5f4226" opacity=".6"/>' for x in (-20, 1940))
    branch = (f'<path d="M-500 {BR - 40} C100 {BR - 62} 600 {BR - 44} 960 {BR - 52} S1800 {BR - 60} 2420 {BR - 44} L2420 {BR + 2} C1800 {BR - 8} 1300 {BR + 2} 960 {BR} S100 {BR - 6} -500 {BR + 6}Z" fill="#8a6238" stroke="{INK}" stroke-width="8"/>'
              + "".join(_leaf(x, BR - 34, s, r, c) for x, s, r, c in ((420, .7, -150, "#4fb56c"), (700, .6, -50, "#3f9e5c"), (1120, .7, -140, "#57c078"), (1460, .6, -40, "#3f9e5c")))
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((-60, -20, 380, 130, "#3f9e5c"), (640, -90, 460, 110, "#4fb56c"), (1350, -90, 480, 112, "#3f9e5c"), (2000, -20, 380, 130, "#4fb56c"))))
    return far, mid, bank + _pool() + pads + trunks + left + right + branch


def bg_pool_eve(p):
    far0, mid0, _ = A22.bg_jungle_eve(p); _, _, near = bg_lilypool(p)
    near = A22._warm(near).replace(WATER, "#5aa79a").replace(WATER_L, "#ffe3b8")
    return far0, mid0, near


def bg_puddlepath(p):
    far, mid, near = art2.bg_jungle(p)
    path = ('<path d="M-500 900 C200 880 900 890 1500 884 S2200 890 2420 896 L2420 1060 C1800 1080 900 1060 300 1076 S-300 1070 -500 1080Z" fill="#c99f68"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="9" fill="#a9824e" opacity=".5"/>' for x, y, r in ((180, 1000, 70), (560, 1030, 90), (1720, 1010, 80), (300, 930, 50)))
            + f'<ellipse cx="1180" cy="962" rx="350" ry="84" fill="#a9824e"/><ellipse cx="1180" cy="960" rx="330" ry="74" fill="#6cc3dc" stroke="#4a9fba" stroke-width="7"/><ellipse cx="1100" cy="936" rx="150" ry="15" fill="#fff" opacity=".45"/>')
    return far, mid, near + path


def bg_mosslog(p):
    far, mid, bank = _far(p)
    moss = (f'<path d="M-500 880 C100 868 500 880 700 900 C800 920 850 980 1500 990 C1700 1000 1760 1060 1780 1400 L-500 1400Z" fill="{MOSS}" stroke="#4f9e3e" stroke-width="10"/>'
            + "".join(f'<path d="M{x} {y} q-6 -30 -14 -50 M{x + 12} {y} q2 -34 8 -56 M{x + 24} {y} q8 -26 20 -44" stroke="#4f9e3e" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((90, 1040), (640, 1050), (1500, 1080), (-160, 1000)))
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/><circle cx="{x}" cy="{y}" r="5" fill="#fff6c0"/>' for x, y, c in ((150, 960, "#ff7aa2"), (560, 1000, "#fff"), (980, 1060, "#ffb347"))))
    log = (f'<path d="M780 {LOG} C980 {LOG - 10} 1200 {LOG - 4} 1400 {LOG + 4} C1450 {LOG + 20} 1450 {LOG + 140} 1400 {LOG + 156} C1200 {LOG + 166} 980 {LOG + 164} 780 {LOG + 150}Z" fill="#8a6238" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M880 {LOG + 60} q120 -14 260 4 M980 {LOG + 112} q140 12 300 -4 M1220 {LOG + 40} q60 8 120 0" stroke="#5f4226" stroke-width="8" fill="none" stroke-linecap="round"/>'
           f'<path d="M800 {LOG + 2} C960 {LOG - 16} 1180 {LOG - 12} 1330 {LOG} q-20 34 -60 14 q-40 34 -80 6 q-50 40 -100 4 q-40 30 -90 2 q-60 36 -110 0 q-50 14 -90 -24Z" fill="{MOSS}" stroke="#4f9e3e" stroke-width="7" stroke-linejoin="round"/>'
           f'<ellipse cx="782" cy="{LOG + 76}" rx="40" ry="78" fill="#d8b07a" stroke="{INK}" stroke-width="10"/><ellipse cx="782" cy="{LOG + 76}" rx="20" ry="42" fill="none" stroke="#a9824e" stroke-width="7"/>')
    pads = _pad(1620, 850, 90, "#ff9ac4") + _pad(300, 832, 70) + _pad(1860, 930, 110)
    return far, mid, bank + _pool() + pads + moss + log


art.BG.update({"lilypool": bg_lilypool, "pool_eve": bg_pool_eve, "puddlepath": bg_puddlepath, "mosslog": bg_mosslog})
art.PLACE.update({"lilypool": "the green jungle pool", "pool_eve": "the pool at sunset", "puddlepath": "the jungle path with a puddle", "mosslog": "the mossy log by the pool"})


def thumb_runner(p):
    """the thumbnail: the runner in mid-stride, one leg out in front, one behind"""
    r = runner(p + "r")
    return f'<g id="{p}">' + r.replace(f'<g id="{p}r-lb">', f'<g id="{p}r-lb" transform="rotate(44 0 -190)">').replace(f'<g id="{p}r-lf">', f'<g id="{p}r-lf" transform="rotate(-40 0 -190)">') + '</g>'
