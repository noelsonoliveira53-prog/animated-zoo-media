"""Pictures for zc_ep29 "How Do Baby Sea Turtles Find the Sea?" (Ocean week, Dec 4 2026). New places and props only: no character, place or
older prop is drawn differently (the hatchlings are art_zc_ep14's "turtle_baby" rig as it is; Tula is art2 "turtle" as she is).

Places (actors stand where each says):
  "tbeach"    a sandy beach at night, seen from the side: dark dunes with beach grass on the LEFT (the land), the sea on the RIGHT, bright with
              the moon and the stars shining on it (NSU: "In a natural setting, the night sky, moon, and stars reflect off the water, making it
              the brightest horizon."). The sea's far edge (the horizon) at y HY; the water's edge runs on a slant: SHORE(y) gives its x at a
              height y (about 1390 at y 1000). The nest is a low mound of sand at NEST; babies crawl on the sand at about y 1000 to the right.
              The moon's path on the water is a prop (moonpath) so it can shine brighter when the line says so.
  "nightsea"  under the sea at night, split view: the night sky with the moon down to the water line WL2, the dark blue sea below with soft
              moonlight rays and a sandy floor. The babies swim near the top.
Props:
  moonpath(p)   bright strips of moonlight on the water below the moon (place coordinates: anchor 0, 0 scale 1).
  nest_front(p) the front of the nest mound (sand) drawn IN FRONT of the babies, so a baby under it is hidden; anchored at NEST.
  nest_cut(p)   a picture board: the nest cut open under the sand (1500 x 860 card): a night sky strip with the moon, the sand, the eggs in a
                round chamber at the bottom; three baby turtles -b0 -b1 -b2 (move them up with y), little sand bits -bits.
  hatch_egg(p)  one big round egg (about 520 tall) whose top lifts off (-top), a crack (-crack, hidden), and a baby turtle head -head (hidden)
                that peeks out; on the tip of its nose a tiny pointy bump -bump (Olive Ridley Project: "a small, point keratinous bump on the
                tip of their snout"; Britannica: "a pointed keratinous bump, called a caruncle, on the tip of their snout").
  brightcards(p) two cards side by side (1400 wide): the dark land with dunes (-land) and the bright sea with the moon (-sea).
  splash2(p)    a small splash of white drops (a baby reaching the water).
"""
import math, random
import art, art2
from art import INK, eye
import art_za_ep17 as A17
import art_za_ep12 as A12
import art_zc_ep14 as A14

HY = 600                       # the sea's far edge
NEST = (560, 1000)             # the nest mound's base middle
WL2 = 330                      # nightsea: the water line
MOON = (1600, 400)
SKY_T, SKY_B = "#141f55", "#3d5bb0"
SEA_T, SEA_B = "#6f9fe6", "#3e6fc4"
SAND, SAND2 = "#b8a985", "#a39470"


def SHORE(y):
    """x of the water's edge at height y (the sand is left of it, the sea right of it)."""
    return round(1250 + (y - HY) * 0.68)


def _grass(x, y, s=1.0, col="#1b2440"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{dx} 0 Q{dx + lean * .4:.0f} -90 {dx + lean} -{h}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            for dx, lean, h in ((-30, -40, 150), (-10, -10, 190), (10, 30, 170), (30, 60, 130), (0, 10, 120))) + '</g>')


def bg_tbeach(p):
    far = (art._sky(p, SKY_T, SKY_B, y1=HY) + A17._stars(29, 60, HY - 60) + A17._moon(*MOON, 96)
           + f'<defs><linearGradient id="sea{p}" gradientUnits="userSpaceOnUse" x1="0" y1="{HY}" x2="0" y2="1400"><stop offset="0" stop-color="{SEA_T}"/><stop offset="1" stop-color="{SEA_B}"/></linearGradient></defs>'
           f'<rect x="-500" y="{HY}" width="2920" height="2000" fill="url(#sea{p})"/>'
           f'<path d="M-500 {HY} L2420 {HY}" stroke="#cfe0ff" stroke-width="6" opacity=".8"/>')
    # the land: dark dunes on the left, rising high, with grass (darker than the sea)
    dunes = (f'<path d="M-500 {HY + 80} L-500 380 C-300 330 -100 360 80 420 C260 300 520 330 700 460 C820 520 940 560 1060 {HY + 20} L1060 {HY + 300} L-500 {HY + 300}Z" fill="#232b4e"/>'
             f'<path d="M-500 {HY + 160} C-200 470 200 520 500 560 C700 590 900 620 1100 {HY + 60} L1100 {HY + 400} L-500 {HY + 400}Z" fill="#2c355c"/>'
             + "".join(_grass(x, y, s) for x, y, s in ((-120, 360, 1.0), (60, 420, .8), (330, 330, 1.1), (520, 360, .8), (760, 500, .9), (180, 520, .7), (640, 580, .7))))
    # the sand: from the dunes down to the water's edge (a slant), to y 2600
    y0, y1 = HY + 40, 2600
    sand = (f'<path d="M-500 {HY + 120} C200 640 700 {HY + 30} {SHORE(y0)} {y0} L{SHORE(y1)} {y1} L-500 {y1}Z" fill="{SAND}"/>'
            f'<path d="M-500 {HY + 120} C200 640 700 {HY + 30} {SHORE(y0)} {y0}" stroke="{SAND2}" stroke-width="14" fill="none"/>')
    wet = f'<path d="M{SHORE(y0)} {y0} L{SHORE(y1)} {y1} L{SHORE(y1) - 90} {y1} L{SHORE(y0) - 30} {y0}Z" fill="#8f8a7a"/>'
    foam = "".join(f'<path d="M{SHORE(y) - 10} {y} q40 -22 90 -8" stroke="#eef5ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>' for y in range(HY + 70, 1500, 70))
    r = random.Random(11)
    dots = "".join(f'<ellipse cx="{r.uniform(-300, SHORE(y) - 120):.0f}" cy="{y}" rx="{r.choice((8, 10, 12))}" ry="5" fill="{SAND2}" opacity=".8"/>' for y in range(760, 1400, 26))
    shells = "".join(f'<path d="M{x - 20} {y} q20 -36 40 0Z" fill="#e8d8d0" stroke="{INK}" stroke-width="4"/>' for x, y in ((240, 1120), (980, 1080)))
    mound = f'<ellipse cx="{NEST[0]}" cy="{NEST[1] - 6}" rx="420" ry="50" fill="{SAND2}"/>'
    mid = dunes
    near = sand + wet + foam + dots + shells + mound
    return far, mid, near


art.BG["tbeach"] = bg_tbeach
art.PLACE["tbeach"] = "the beach at night"


def moonpath(p):
    r = random.Random(3); out = []
    for k, y in enumerate(range(HY + 18, 1080, 34)):
        w = 40 + (y - HY) * .32 + r.uniform(-14, 14); x = MOON[0] + r.uniform(-30, 30)
        if x - w / 2 < SHORE(y) + 40: continue
        out.append(f'<path d="M{x - w / 2:.0f} {y} h{w:.0f}" stroke="#fff6c9" stroke-width="{10 + (y - HY) * .012:.0f}" stroke-linecap="round" opacity="{.9 - k * .02:.2f}"/>')
    return f'<g id="{p}">' + "".join(out) + '</g>'


def nest_front(p):
    """The front half of the nest mound, solid sand down to 600 below its base (it hides a baby under it); anchored at NEST."""
    return (f'<g id="{p}"><path d="M-330 600 L-330 20 C-250 0 -200 -64 -110 -72 C-40 -78 40 -78 110 -72 C200 -64 250 0 330 20 L330 600Z" fill="{SAND}"/>'
            f'<path d="M-240 -10 C-170 -60 -90 -70 0 -70 C90 -70 170 -60 240 -10" stroke="#cbbd98" stroke-width="12" fill="none" stroke-linecap="round"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{SAND2}"/>' for x, y in ((-160, -20), (-40, -40), (80, -30), (180, 0), (-90, 20), (40, 30))) + '</g>')


# ------------------------------------------------------------------ under the sea at night
def bg_nightsea(p):
    far = (f'<defs><linearGradient id="ns{p}" gradientUnits="userSpaceOnUse" x1="0" y1="-300" x2="0" y2="{WL2}"><stop offset="0" stop-color="{SKY_T}"/><stop offset="1" stop-color="{SKY_B}"/></linearGradient></defs>'
           f'<rect x="-500" y="-900" width="2920" height="{900 + WL2}" fill="url(#ns{p})"/>' + A17._stars(41, 40, WL2 - 60)
           + A12._under(p, "#4f7fcf", "#1f3f86", WL2, rays=False, k="nu")
           + "".join(f'<path d="M{x} {WL2} L{x + 160} 1000 L{x + 330} 1000 L{x + 90} {WL2}Z" fill="#fff6c9" opacity=".07"/>' for x in (1380, 1460, 900, 200)))
    waves = (f'<path d="M-500 {WL2} ' + " ".join("q40 -16 80 0 q40 16 80 0" for _ in range(19)) + '" stroke="#dfe9ff" stroke-width="12" fill="none" stroke-linecap="round"/>')
    floor = (f'<path d="M-500 1010 C200 970 900 1000 1500 980 S2200 990 2420 1000 L2420 2600 L-500 2600Z" fill="#6f6a7e"/>'
             f'<path d="M-500 1010 C200 970 900 1000 1500 980 S2200 990 2420 1000" stroke="#857f94" stroke-width="12" fill="none"/>')
    weeds = "".join(f'<path d="M{x} 1000 q-30 -100 0 -200 q30 -100 0 -200" stroke="#2f6a6a" stroke-width="22" fill="none" stroke-linecap="round"/>' for x in (120, 1840, 2020))
    return far, waves, floor + weeds


art.BG["nightsea"] = bg_nightsea
art.PLACE["nightsea"] = "in the sea at night"


# ------------------------------------------------------------------ boards
BABY_C = A14.TUR_BABY


def _baby(pid, x, y, s=.22, rot=0):
    return f'<g id="{pid}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">{art2.turtle(pid + "-t", BABY_C)}</g></g>'


def nest_cut(p):
    """The nest cut open under the sand, a 1500 x 860 card centred at 0 0. -b0 -b1 -b2: babies in the chamber (move them up: y -=)."""
    W, H = 1500, 860
    card = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="50" fill="#d9c79b" stroke="{INK}" stroke-width="12"/>'
    sky = (f'<clipPath id="{p}-c"><rect x="{-W / 2 + 6}" y="{-H / 2 + 6}" width="{W - 12}" height="{H - 12}" rx="44"/></clipPath><g clip-path="url(#{p}-c)">'
           f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="200" fill="{SKY_T}"/>' + A17._moon(560, -350, 46)
           + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff8d6"/>' for x, y in ((-600, -380), (-420, -320), (-200, -390), (100, -340), (320, -380)))
           + f'<path d="M{-W / 2} -230 C-300 -250 300 -250 {W / 2} -230 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#c8b48a"/>'
           + "".join(f'<path d="M{-W / 2} {y} C-300 {y - 16} 300 {y + 16} {W / 2} {y}" stroke="#b9a479" stroke-width="10" fill="none"/>' for y in (-120, 0, 120))
           + f'<path d="M{-W / 2} -230 C-300 -250 300 -250 {W / 2} -230" stroke="#e6d6ab" stroke-width="14" fill="none"/>'
           + '<ellipse cx="0" cy="250" rx="330" ry="150" fill="#9c8559"/>' + '</g>')
    eggs = "".join(A14.small_egg(x, y, 40) for x, y in ((-200, 300), (-120, 320), (-40, 330), (40, 330), (120, 320), (200, 300), (-160, 250), (160, 250)))
    babies = _baby(f"{p}-b0", -235, 275, .26) + _baby(f"{p}-b1", 0, 255, .26) + _baby(f"{p}-b2", 235, 275, .26)
    bits = f'<g id="{p}-bits" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#9c8559"/>' for x, y in ((-60, -170), (30, -150), (100, -190), (-20, -120), (60, -100))) + '</g>'
    return f'<g id="{p}">{card}{sky}{eggs}{babies}{bits}</g>'


def _baby_head(pid):
    """A baby turtle's head, big, facing right, with a tiny pointy bump on the tip of its nose (-bump)."""
    c = BABY_C; ln = c["line"]
    sh = '<path d="M-150 60 C-160 -90 -20 -170 110 -130 C200 -100 230 -30 214 20 C200 70 120 90 20 90 C-60 90 -140 100 -150 60Z"/>'
    bump = f'<g id="{pid}-bump"><path d="M206 -36 L248 -48 L214 -2Z" fill="#f4f0dc" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/></g>'
    return (f'<g id="{pid}">' + A14._ol(sh, ln, 9) + f'<g fill="{c["skin"]}">{sh}</g>' + bump
            + f'<path d="M110 40 q50 20 96 -6" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + eye(f"{pid}-eye", 90, -50, 40, lid=c["skin"]) + f'<ellipse cx="150" cy="10" rx="20" ry="11" fill="#ff8fb1" opacity=".6"/>'
            + f'<circle cx="-40" cy="-60" r="12" fill="{c["dark"]}" opacity=".5"/><circle cx="-80" cy="-10" r="9" fill="{c["dark"]}" opacity=".5"/></g>')


def hatch_egg(p):
    """One big round egg on a little sand hollow, bottom at y 0, about 460 tall. -whole / -bot / -top / -crack as art_zc_ep14.big_egg; -head (hidden)
    peeks out between the halves after the top lifts off: show it with ("to", at, "#{p}NAME-head", {"opacity": 1})."""
    egg = A14.big_egg(f"{p}-e", 400, 460, A14.EGG_TUR, crack=True)
    head = f'<g id="{p}-head" opacity="0"><g transform="translate(30 -270) scale(.95)">{_baby_head(p + "-hd")}</g></g>'
    hollow = '<ellipse cx="0" cy="0" rx="300" ry="50" fill="#c79a52"/>'
    front = '<path d="M-1400 600 L-1400 30 Q-700 0 -420 10 C-250 60 250 60 420 10 Q700 0 1400 30 L1400 600Z" fill="#e2c88e"/>'
    return f'<g id="{p}">{hollow}{head}{egg}{front}</g>'


def brightcards(p):
    """Two cards: the dark land with dunes (-land, left) and the bright sea with the moon on it (-sea, right). Centred at 0 0, 1400 wide."""
    land = (f'<g id="{p}-land" transform="translate(-370 0)"><rect x="-330" y="-300" width="660" height="600" rx="50" fill="#1a2148" stroke="{INK}" stroke-width="12"/>'
            '<path d="M-318 120 C-200 -60 -40 -40 60 40 C150 -80 260 -40 318 0 L318 288 L-318 288Z" fill="#262f58"/>'
            + _grass(-150, 20, .9, "#141a36") + _grass(140, 0, .8, "#141a36") + '<path d="M-318 200 C-100 180 100 200 318 190 L318 288 L-318 288Z" fill="#6d6650"/></g>')
    sea = (f'<g id="{p}-sea" transform="translate(370 0)"><rect x="-330" y="-300" width="660" height="600" rx="50" fill="{SKY_B}" stroke="{INK}" stroke-width="12"/>'
           + A17._moon(80, -170, 70) + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff8d6"/>' for x, y in ((-220, -230), (-120, -170), (-230, -110), (200, -60)))
           + f'<rect x="-318" y="-20" width="636" height="308" fill="{SEA_T}"/><path d="M-318 -20 h636" stroke="#e6efff" stroke-width="8"/>'
           + "".join(f'<path d="M{80 - w / 2} {y} h{w}" stroke="#fff6c9" stroke-width="14" stroke-linecap="round"/>' for y, w in ((20, 70), (70, 120), (130, 170), (200, 230)))
           + f'<rect x="-330" y="-300" width="660" height="600" rx="50" fill="none" stroke="{INK}" stroke-width="12"/></g>')
    return f'<g id="{p}">{land}{sea}</g>'


def splash2(p):
    r = random.Random(9)
    drops = "".join(f'<ellipse cx="{r.uniform(-120, 120):.0f}" cy="{r.uniform(-150, -30):.0f}" rx="12" ry="16" fill="#ffffff" stroke="#9cc4ff" stroke-width="5"/>' for _ in range(9))
    return f'<g id="{p}"><path d="M-110 0 Q-80 -70 -50 -6 Q0 -90 50 -6 Q80 -70 110 0Z" fill="#ffffff" stroke="#9cc4ff" stroke-width="6"/>{drops}</g>'


def baby_card(p):
    """For the recap: one baby turtle swimming, on a little blue sea card (500 x 360), centred at 0 0."""
    return (f'<g id="{p}"><rect x="-250" y="-180" width="500" height="360" rx="40" fill="{SEA_B}" stroke="{INK}" stroke-width="12"/>'
            f'<path d="M-238 -110 ' + " ".join("q25 -10 50 0 q25 10 50 0" for _ in range(5)) + '" stroke="#dfe9ff" stroke-width="8" fill="none"/>'
            + _baby(f"{p}-b", -20, 110, .5) + '</g>')
