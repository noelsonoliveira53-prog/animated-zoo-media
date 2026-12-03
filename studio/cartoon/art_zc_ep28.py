"""Pictures for zc_ep28 "Can a Hedgehog Swim and Climb?" (Night forest week, Dec 3 2026). New rigs, places and props only: no character, place or
older prop is drawn differently (Hazel standing is art2 "hedgehog" as she is; art_za_ep17's night places and helpers as they are).

Rig (registered into art2.RIGS):
  hog_swim   Hazel with her legs showing: exactly art2.hedgehog (same spines, face, colours, outline), but each of the four little leg ovals is
             replaced by a longer leg with a foot (RSPCA: "...legs that are longer than you might think - up to 10cm! - hidden beneath their
             spines."), and no ground shadow. Legs -fl / -fl2 / -bl / -bl2 pivot at their top (x, -40): a paddle is a rotation there.
             In the pond the water line sits at about y -55 of the rig (the face and the spiny back above, the belly and legs under).
Places (actors stand where each says):
  "hogpond"   the night forest with a little pond, side view: banks at y 800 on both sides, the water line at y 900 (WY), the bottom at 1160,
              a steep left bank and, on the right, a gently sloping ramp of pebbles from the bottom up to the right bank (BHPS: "Always ensure
              that there are several gently sloping slipways around the edge of the water"; "Hedgehogs can use this to climb out of the water
              to safety."). The water is see-through so the ramp shows under it. RAMP(x) gives the ramp's surface y.
  "climblog"  art_za_ep17's moonlit "logglade" with a big log lying on a slant (22 degrees, rising to the right) in the ground layer, so Hazel
              walks ON it, in front. LOG_TOP(t) gives a point t along the log's top and LOG_DEG its angle.
Props:
  pond_glass(p)   the pond's water in front of a swimmer, see-through (anchor it at 0, 0 with scale 1: it is drawn in place coordinates).
  ruler10(p)      a yellow ruler standing up, 220 tall, ten centimetre ticks, "10 cm" beside it; anchored at its foot.
  frontprint(p)   a hedgehog's front footprint, big: a palm pad and five toe pads with little claw marks (RSPCA: "Hedgehog's front feet leave
                  tracks that look like tiny handprints"; "They have five toes on each foot"; NHM: "five-toed footprints with sharp claw marks").
                  Toes -t0..-t4 (left to right). About 520 x 560, anchored at the palm's middle.
  speedlines(p)   three white speed lines and two dust puffs, trailing to the LEFT of the anchor (put it behind a runner facing right).
  nightpath(p)    a night map card (1500 x 820): moon, stars, Hazel's leaf nest at the left, a dotted winding path to a far tree at the right.
                  -mk is a little hedgehog marker at the nest; PATH_PTS are points along the path (card coordinates) to move it to.
                  -dots are the path's dots (pulse them). Anchored at the card's middle.
"""
import math, random, re
import art, art2
from art import INK
from art2 import HOG
import art_za_ep17 as A17

WY = 900                       # the pond's water line
BANK = 800                     # both banks' ground
POND_L, POND_B = 470, 1160     # the steep left bank's top x, the bottom's y
RAMP0, RAMP1 = (1000, 1160), (1760, 800)    # the pebble ramp, from the pond's bottom up to the right bank
WATER_N, WATER_D = "#3f8fb8", "#235a86"


def RAMP(x):
    (x0, y0), (x1, y1) = RAMP0, RAMP1
    return round(y0 + (min(max(x, x0), x1) - x0) * (y1 - y0) / (x1 - x0))


RAMP_DEG = math.degrees(math.atan2(RAMP0[1] - RAMP1[1], RAMP1[0] - RAMP0[0]))      # about 25.3
WATER_R = round(RAMP0[0] + (RAMP0[1] - WY) * (RAMP1[0] - RAMP0[0]) / (RAMP0[1] - RAMP1[1]))   # where the ramp meets the water line (about 1549)


# ------------------------------------------------------------------ Hazel with her legs showing
def _long_leg(pid, name, x, c):
    ln = c["line"]
    return (f'<g id="{pid}-{name}"><rect x="{x - 21}" y="-52" width="42" height="100" rx="21" fill="{c["face"]}" stroke="{ln}" stroke-width="8"/>'
            f'<ellipse cx="{x + 12}" cy="50" rx="32" ry="17" fill="{c["face"]}" stroke="{ln}" stroke-width="8"/>'
            f'<path d="M{x + 30} 44 l12 -2 M{x + 32} 54 l12 2" stroke="{ln}" stroke-width="5" stroke-linecap="round"/></g>')


def hog_swim(pid, c=HOG):
    svg = art2.hedgehog(pid, c)
    svg = svg.replace('<ellipse cx="10" cy="4" rx="240" ry="15" fill="#000" opacity=".12"/>', "", 1)            # no ground shadow
    for name, x in (("bl2", -150), ("fl2", 60), ("bl", -100), ("fl", 120)):
        svg, n = re.subn(rf'<g id="{re.escape(pid)}-{name}"><ellipse[^>]*/></g>', _long_leg(pid, name, x, c).replace("\\", "\\\\"), svg, count=1)
        assert n == 1, name
    return svg


art2.RIGS["hog_swim"] = dict(art2.RIGS["hedgehog"], build=lambda p: hog_swim(p), legs=None)


# ------------------------------------------------------------------ the pond
def _pebbles(seed, x0, y0, x1, y1, n, under=False):
    r = random.Random(seed); cols = ("#9aa2b8", "#b3b9c9", "#8a8fa8", "#c4b8a8", "#a89a8a")
    out = []
    for k in range(n):
        t = r.random(); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + r.uniform(4, 26); rx = r.choice((22, 26, 30, 34))
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{rx * .62:.0f}" fill="{r.choice(cols)}" stroke="{INK}" stroke-width="5"/>')
    return "".join(out)


def bg_hogpond(p):
    far = art._sky(p, "#2e4396", "#6a80cf", y1=1100) + A17._stars(51, 40, 420) + A17._moon(1560, 210, 96) + \
        "".join(A17._pine(x, 740, s, "#2f5a7a", "#386a8a", "#3a3050") for x, s in ((-60, .9), (240, .7), (1180, .65), (1960, .95), (2240, .8)))
    mid = ('<path d="M-500 760 C200 700 700 730 1200 712 S2000 706 2420 744 L2420 820 L-500 820Z" fill="#3f6f86"/>'
           + A17._bush(160, 790, .7, ("#2f6a5a", "#3a7f6a", "#479277")) + A17._fern(1880, 800, .9, "#3f8f7a"))
    earth = (f'<path d="M-500 {BANK} L{POND_L} {BANK} C{POND_L + 40} {BANK + 120} {POND_L + 30} {POND_B - 60} {POND_L + 60} {POND_B} '
             f'L{RAMP0[0]} {RAMP0[1]} L{RAMP1[0]} {RAMP1[1]} L2420 {BANK} L2420 1700 L-500 1700Z" fill="#5a4a5e"/>'
             f'<path d="M-500 {BANK} L{POND_L} {BANK} L{POND_L} {BANK + 34} L-500 {BANK + 34}Z M{RAMP1[0]} {BANK} L2420 {BANK} L2420 {BANK + 34} L{RAMP1[0] - 40} {BANK + 34}Z" fill="#548a8a"/>'
             f'<path d="M-500 {BANK} L{POND_L} {BANK} M{RAMP1[0]} {BANK} L2420 {BANK}" stroke="#6aa59a" stroke-width="16" stroke-linecap="round"/>')
    ramp = _pebbles(7, RAMP0[0] + 10, RAMP0[1] - 18, RAMP1[0] - 10, RAMP1[1] - 18, 40)
    water = (f'<defs><linearGradient id="pw{p}" gradientUnits="userSpaceOnUse" x1="0" y1="{WY}" x2="0" y2="{POND_B}"><stop offset="0" stop-color="{WATER_N}"/>'
             f'<stop offset="1" stop-color="{WATER_D}"/></linearGradient></defs>'
             f'<path d="M{POND_L + 4} {WY} L{WATER_R} {WY} L{RAMP0[0]} {RAMP0[1]} L{POND_L + 60} {POND_B} C{POND_L + 30} {POND_B - 60} {POND_L + 40} {BANK + 120} {POND_L + 4} {WY}Z" fill="url(#pw{p})" opacity=".78"/>')
    lilies = "".join(f'<ellipse cx="{x}" cy="{WY + 4}" rx="46" ry="14" fill="#4fae7a" stroke="{INK}" stroke-width="5"/><path d="M{x} {WY + 4} l30 -10" stroke="{INK}" stroke-width="5"/>'
                     for x in (560, 1420))
    top = f'<path d="M{POND_L + 4} {WY} L{WATER_R} {WY}" stroke="#cfe9ff" stroke-width="10" stroke-linecap="round" opacity=".9"/>'
    near = (earth + ramp + water + lilies + top + A17._fern(-120, 830, 1.0, "#3f8f7a") + A17._fern(2100, 830, 1.1, "#3f8f7a")
            + A17._flies(((640, 560), (1240, 520), (1760, 640), (420, 700))))
    return far, mid, near


def pond_glass(p):
    d = (f'M{POND_L + 4} {WY} L{WATER_R} {WY} L{RAMP0[0]} {RAMP0[1]} L{POND_L + 60} {POND_B} C{POND_L + 30} {POND_B - 60} {POND_L + 40} {BANK + 120} {POND_L + 4} {WY}Z')
    glints = "".join(f'<path d="M{x} {y} h{l}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".45"/>' for x, y, l in ((600, 960, 90), (900, 1010, 120), (1250, 950, 100)))
    return (f'<g id="{p}"><path d="{d}" fill="{WATER_N}" opacity=".5"/>{glints}'
            f'<path d="M{POND_L + 4} {WY} ' + " ".join("q30 -12 60 0 q30 12 60 0" for _ in range((WATER_R - POND_L) // 120)) +
            f'" stroke="#e6f4ff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/></g>')


# ------------------------------------------------------------------ the climbing log
LOG_DEG = 22.0
LOG_C0 = (560, 900)            # the log's centre line starts here (its low end resting on the ground at about y 955)
LOG_LEN, LOG_R = 900, 55


def LOG_TOP(t):
    a = math.radians(LOG_DEG); x = LOG_C0[0] + t * math.cos(a) - LOG_R * math.sin(a); y = LOG_C0[1] - t * math.sin(a) - LOG_R * math.cos(a)
    return round(x), round(y)


def bg_climblog(p):
    far, mid, near = A17.bg_logglade(p)
    a = LOG_DEG; (x0, y0) = LOG_C0; x1 = x0 + LOG_LEN * math.cos(math.radians(a)); y1 = y0 - LOG_LEN * math.sin(math.radians(a))
    rock = f'<path d="M{x1 - 170:.0f} 950 C{x1 - 190:.0f} {y1 + 120:.0f} {x1 - 60:.0f} {y1 + 40:.0f} {x1 + 20:.0f} {y1 + 50:.0f} C{x1 + 140:.0f} {y1 + 60:.0f} {x1 + 190:.0f} 820 {x1 + 170:.0f} 950Z" fill="#8a8fa8" stroke="{INK}" stroke-width="9"/>'
    log = (f'<g transform="translate({x0} {y0}) rotate({-a})"><rect x="-20" y="{-LOG_R}" width="{LOG_LEN + 20}" height="{2 * LOG_R}" rx="{LOG_R}" fill="#9a6a3c" stroke="{INK}" stroke-width="10"/>'
           f'<path d="M80 -14 h200 M340 18 h240 M640 -20 h160" stroke="#7a5030" stroke-width="9" stroke-linecap="round"/>'
           f'<ellipse cx="{LOG_LEN}" cy="0" rx="34" ry="{LOG_R}" fill="#c99a62" stroke="{INK}" stroke-width="10"/><ellipse cx="{LOG_LEN}" cy="0" rx="16" ry="{LOG_R // 2}" fill="none" stroke="#9a6a3c" stroke-width="7"/>'
           + "".join(f'<circle cx="{x}" cy="{-LOG_R + 6}" r="{r}" fill="#6cc463"/>' for x, r in ((150, 22), (420, 26), (700, 20))) + '</g>')
    shadow = f'<ellipse cx="{(x0 + x1) / 2:.0f}" cy="958" rx="520" ry="22" fill="#000" opacity=".18"/>'
    return far, mid, near + shadow + rock + log


art.BG.update({"hogpond": bg_hogpond, "climblog": bg_climblog})
art.PLACE.update({"hogpond": "the little pond in the night forest", "climblog": "the clearing with the slanting log"})


# ------------------------------------------------------------------ boards and props
def ruler10(p):
    ticks = "".join(f'<path d="M-40 {-k * 20} h{26 if k % 5 else 44}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for k in range(0, 11))
    return (f'<g id="{p}"><rect x="-44" y="-214" width="80" height="228" rx="12" fill="#ffd34d" stroke="{INK}" stroke-width="8"/>{ticks}'
            f'<text x="60" y="-90" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="56" fill="{INK}">10 cm</text></g>')


def frontprint(p):
    pad = '<path d="M-170 60 C-200 -60 -80 -110 0 -100 C80 -110 200 -60 170 60 C150 170 -150 170 -170 60Z" fill="#6a4429" stroke="#3f2a1a" stroke-width="12"/>'
    toes = ""
    for k, (x, y) in enumerate(((-220, -150), (-120, -250), (0, -282), (120, -250), (220, -150))):
        ang = math.degrees(math.atan2(x, -y - 40))
        toes += (f'<g id="{p}-t{k}"><ellipse cx="{x}" cy="{y}" rx="46" ry="56" fill="#6a4429" stroke="#3f2a1a" stroke-width="10" transform="rotate({ang:.0f} {x} {y})"/>'
                 f'<path d="M{x + x * .16:.0f} {y - 58} l{x * .12:.0f} -40" stroke="#3f2a1a" stroke-width="12" stroke-linecap="round" transform="rotate({ang * .3:.0f} {x} {y})"/></g>')
    return f'<g id="{p}"><ellipse cx="0" cy="-60" rx="320" ry="330" fill="#f2e6d0" opacity=".6"/>{pad}{toes}</g>'


def speedlines(p):
    lines = "".join(f'<path d="M{-60 - k * 30} {y} h-{l}" stroke="{INK}" stroke-width="22" stroke-linecap="round" opacity=".35"/>'
                    f'<path d="M{-60 - k * 30} {y} h-{l}" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>' for k, (y, l) in enumerate(((-200, 220), (-130, 300), (-60, 200))))
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8dccb" stroke="{INK}" stroke-width="6" opacity=".85"/>' for x, y, r in ((-90, -14, 30), (-150, -24, 22)))
    return f'<g id="{p}">{lines}{puffs}</g>'


PATH_PTS = [(-560, 220), (-380, 120), (-140, 180), (80, 60), (300, 0), (480, -140)]


def _hog_icon(p):
    return (f'<g id="{p}" transform="scale(1.7)"><path d="M-46 0 C-46 -54 30 -58 46 -10 L60 0Z" fill="{HOG["spine"]}" stroke="{HOG["line"]}" stroke-width="6"/>'
            f'<path d="M20 -26 C40 -26 58 -14 66 0 L22 0Z" fill="{HOG["face"]}" stroke="{HOG["line"]}" stroke-width="5"/><circle cx="36" cy="-14" r="5" fill="#2a2320"/></g>')


def nightpath(p):
    card = '<rect x="-750" y="-410" width="1500" height="820" rx="60" fill="#2e3f8f"/>'
    sky = A17._moon(520, -250, 80) + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff8d6"/>' for x, y in ((-560, -300), (-300, -240), (-60, -320), (200, -260), (-420, -150), (60, -180)))
    ground = '<path d="M-750 40 C-300 0 200 60 750 -40 L750 350 Q750 410 690 410 L-690 410 Q-750 410 -750 350Z" fill="#3f6f86"/>'
    pts = PATH_PTS
    dots = ""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        for k in range(5):
            t = k / 5; dots += f'<circle cx="{xa + (xb - xa) * t:.0f}" cy="{ya + (yb - ya) * t:.0f}" r="11" fill="#ffe98a"/>'
    nest = "".join(f'<ellipse cx="{-600 + dx}" cy="{250 + dy}" rx="44" ry="20" fill="{c}" stroke="{INK}" stroke-width="5" transform="rotate({a} {-600 + dx} {250 + dy})"/>'
                   for dx, dy, a, c in ((-50, 10, -20, "#c9703a"), (40, 6, 20, "#e08b3c"), (0, -20, 5, "#d9a043"), (-30, -40, -30, "#b85a2e"), (30, -44, 30, "#e6b04a")))
    tree = A17._pine(560, -60, .62, "#3f8f7a", "#4ca08a", "#4a3a5a")
    return (f'<g id="{p}">{card}{sky}{ground}{tree}{nest}<g id="{p}-dots">{dots}</g>'
            f'<g transform="translate({pts[0][0]} {pts[0][1]})"><g id="{p}-mk">{_hog_icon(p + "-ic")}</g></g>'
            f'<rect x="-750" y="-410" width="1500" height="820" rx="60" fill="none" stroke="{INK}" stroke-width="14"/></g>')
