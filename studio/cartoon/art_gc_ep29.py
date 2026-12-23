"""Art for gc_ep29 "Where Does Sand Come From?" (Gizmo Explains, daily run Dec 22 2026, session_014CFVfWRd1a5jUKYEcEZ7hr): no new place (the story
uses the beach, the bench, the mountain top, the hills with the river, and the picture board); the props: Pal's sandcastle with its bucket and spade,
a little pile of sand on the bench, a big cracked rock on the mountain, the foam of a wave on the beach, and the board pictures (sand grains seen
through the magnifier beside a penny's edge, a rock that grows and shrinks between a hot day and a cool night until it cracks, bits of rock tumbling
down a river and getting rounder, a parrotfish nibbling coral, three piles of sand in three colours).
Nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own."""
import math, random
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2
from art_gc_ep22 import at, ring
from art_gc_ep23 import PINK, PINKL, VIOLET, YEL, SAND, SANDD, ROCK, ROCKD, ROCKL, WATER, WLINE, FOAM

TAN = "#e2b878"; TAND = "#b98a4e"; QW = "#f4f1ea"; BLK = "#3a3a46"; PINKS = "#f6a7b8"; CORAL = "#ff8a6a"; FISH = "#4fc7a8"; FISH2 = "#8a7cf0"
SEA = "#5aaee8"; RIVER = "#6cc4f0"


def _grain(r, x, y, s, col, jag):
    """one grain of sand: a rounded blob (jag 0) or a jagged one (jag 1)"""
    n = 7 if jag else 10
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n + r.random() * .3
        rr = s * ((.62 + .5 * r.random()) if jag else (.88 + .14 * r.random()))
        pts.append((x + rr * math.cos(a), y + rr * .8 * math.sin(a)))
    if jag: d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts) + "Z"
    else:
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(f"Q{pts[k][0]:.0f} {pts[k][1]:.0f} {(pts[k][0] + pts[(k + 1) % n][0]) / 2:.0f} {(pts[k][1] + pts[(k + 1) % n][1]) / 2:.0f}" for k in range(n)) + "Z"
    return f'<path d="{d}" fill="{col}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'


def sandpile(pid):
    """a little pile of tan sand on the bench (bottom at y 0), with a few darker and white specks"""
    r = random.Random(291)
    specks = "".join(f'<circle cx="{r.randint(-150, 150)}" cy="{r.randint(-80, -12)}" r="{r.randint(4, 7)}" fill="{c}"/>' for c in [BLK, QW, TAND] * 7)
    return (f'<g id="{pid}"><path d="M-220 0 C-170 -40 -90 -120 0 -120 C90 -120 170 -40 220 0Z" fill="{TAN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<clipPath id="{pid}c"><path d="M-220 0 C-170 -40 -90 -120 0 -120 C90 -120 170 -40 220 0Z"/></clipPath><g clip-path="url(#{pid}c)">{specks}</g></g>')


def magnifier_s(pid):
    """the magnifier from art_gizmo, drawn here so the engine can move it as one piece (-m)"""
    import art_gizmo as G
    return f'<g id="{pid}"><g id="{pid}-m">{G.magnifier(pid + "x")}</g></g>'


def castle(pid):
    """Pal's sandcastle on the beach (bottom at y 0): a low half-built wall at the left (always there); -t a tall tower with a flag that the
    engine pops up (opacity 0); a red bucket and a spade beside it"""
    wall = (f'<path d="M-260 0 V-90 H-230 V-120 H-190 V-90 H-150 V-120 H-110 V-90 H-70 V0Z" fill="{TAN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-200 0 V-46 Q-170 -70 -140 -46 V0Z" fill="{TAND}" stroke="{NAVY}" stroke-width="7"/>')
    tower = (f'<g id="{pid}-t" opacity="0"><path d="M-60 0 L-48 -190 H48 L60 0Z" fill="{TAN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M-48 -190 V-226 H-18 V-196 H18 V-226 H48 V-190Z" fill="{TAN}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M-40 -120 H40 M-44 -60 H44" stroke="{TAND}" stroke-width="7"/><path d="M0 -226 V-320" stroke="{NAVY}" stroke-width="8"/>'
             f'<path d="M4 -318 L70 -298 L4 -278Z" fill="{PINK}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/></g>')
    bucket = (f'<g transform="translate(190 0)"><path d="M-70 -150 H70 L54 0 H-54Z" fill="#ff5a4f" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M-66 -150 Q0 -240 66 -150" stroke="{NAVY}" stroke-width="8" fill="none"/><path d="M-62 -110 H62" stroke="#fff" stroke-width="10" opacity=".7"/></g>')
    spade = (f'<g transform="translate(320 -10) rotate(20)"><path d="M0 0 V-160" stroke="{NAVY}" stroke-width="20" stroke-linecap="round"/><path d="M0 0 V-160" stroke="{YEL}" stroke-width="9" stroke-linecap="round"/>'
             f'<path d="M-40 0 H40 L30 70 Q0 96 -30 70Z" fill="{ACC}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/></g>')
    return f'<g id="{pid}">{wall}{tower}{bucket}{spade}</g>'


def bigrock(pid):
    """a big grey rock on the mountain ledge (bottom at y 0) with a long crack down its middle; -p0..-p2 three small pieces at its foot (the
    engine can drop them in)"""
    body = (f'<path d="M-300 0 C-320 -120 -250 -300 -100 -330 C40 -360 230 -300 290 -150 C320 -70 300 -20 280 0Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="13" stroke-linejoin="round"/>'
            f'<path d="M-230 -220 C-180 -280 -110 -300 -60 -300" stroke="{ROCKL}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M20 -342 L-10 -250 L40 -180 L0 -100 L30 0" stroke="{NAVY}" stroke-width="12" fill="none" stroke-linejoin="round"/>'
            f'<path d="M-10 -250 L-70 -220 M40 -180 L110 -170" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    pieces = "".join(f'<g id="{pid}-p{k}"><path d="M{x - 34} 0 L{x - 24} -40 L{x + 10} -52 L{x + 36} -20 L{x + 30} 0Z" fill="{ROCKL}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/></g>'
                     for k, x in enumerate((-390, 360, 440)))
    return f'<g id="{pid}">{body}{pieces}</g>'


def foam(pid):
    """the edge of a wave on the wet sand (a white foam band about x -700..700 around y 0); the engine slides -f up and down the sand"""
    return (f'<g id="{pid}"><g id="{pid}-f"><path d="M-1520 -30 Q-1330 -80 -1140 -30 T-760 -30 T-380 -30 T0 -30 T380 -30 T760 -30 T1140 -30 T1520 -30 V40 H-1520Z" fill="{FOAM}" stroke="{WLINE}" stroke-width="8" opacity=".95"/>'
            f'<path d="M-640 10 q40 -16 80 0 M-220 6 q40 -16 80 0 M200 10 q40 -16 80 0 M560 6 q40 -16 80 0" stroke="{WLINE}" stroke-width="6" fill="none" stroke-linecap="round"/></g></g>')


# ------------------------------------------------------------------ board pictures (about x -700..700, y -620..0)
def bd_grains(pid):
    """sand seen through the magnifier: a big round lens full of grains (jagged and round ones, tan, smoky white and black); -pn a panel at the
    right with a penny on its edge and three grains beside it, as thick as it (opacity 0); -j / -o rings around a jagged and a round grain (opacity 0)"""
    r = random.Random(29)
    grains = ""
    for k in range(34):
        x, y = r.randint(-300, 300), r.randint(-560, -80)
        if (x * x + (y + 320) ** 2) > 270 ** 2: continue
        grains += _grain(r, x, y, r.randint(28, 42), [TAN, TAN, QW, BLK, TAND][k % 5], k % 2)
    lens = (f'<clipPath id="{pid}c"><circle cx="0" cy="-320" r="290"/></clipPath><circle cx="0" cy="-320" r="290" fill="#fff6e0"/>'
            f'<g clip-path="url(#{pid}c)">{grains}</g><circle cx="0" cy="-320" r="290" fill="none" stroke="{NAVY}" stroke-width="40"/>'
            f'<circle cx="0" cy="-320" r="290" fill="none" stroke="{SILVER}" stroke-width="20"/><path d="M200 -110 L330 20" stroke="{NAVY}" stroke-width="56" stroke-linecap="round"/>'
            f'<path d="M200 -110 L330 20" stroke="{ORANGE}" stroke-width="34" stroke-linecap="round"/>')
    rj = f'<g transform="translate(-150 -430)">{ring(pid + "-j", 70)}</g>'
    ro = f'<g transform="translate(150 -230)">{ring(pid + "-o", 70)}</g>'
    pn = (f'<g id="{pid}-pn" opacity="0"><g transform="translate(560 -300)"><rect x="-150" y="-230" width="300" height="420" rx="30" fill="#e8f6ff" stroke="{NAVY}" stroke-width="11"/>'
          f'<g transform="translate(14 0) scale(1.2)"><rect x="-120" y="-10" width="120" height="44" rx="8" fill="#d98a4a" stroke="{NAVY}" stroke-width="8"/><path d="M-110 12 H-10" stroke="#b86a30" stroke-width="5"/>'
          + "".join(_grain(random.Random(7 + k), x, 12, 22, c, 0) for k, (x, c) in enumerate(((40, TAN), (88, QW), (40, BLK))) if k < 2)
          + _grain(random.Random(9), 64, -36, 22, BLK, 0) + '</g></g></g>')
    return f'<g id="{pid}"><g transform="translate(-140 0)">{lens}{rj}{ro}</g>{pn}</g>'


def bd_crack(pid):
    """a rock between a hot day and a cool night: at the left a sun panel (-sun), at the right a moon panel (-moon); the rock in the middle (-r,
    the engine scales it a little bigger and smaller about its middle); -c the crack (opacity 0), -b small pieces broken off at its foot (opacity 0)"""
    sun = (f'<g id="{pid}-sun"><g transform="translate(-520 -440)"><circle r="80" fill="{SUN}" stroke="{NAVY}" stroke-width="10"/>'
           + "".join(f'<path d="M0 -104 V-140" stroke="{SUN}" stroke-width="16" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45)) + '</g></g>')
    moon = (f'<g id="{pid}-moon"><g transform="translate(520 -440)"><path d="M30 -80 A86 86 0 1 0 30 80 A64 64 0 1 1 30 -80Z" fill="#fff3b0" stroke="{NAVY}" stroke-width="10"/>'
            f'<circle cx="-90" cy="-90" r="8" fill="#fff"/><circle cx="90" cy="70" r="6" fill="#fff"/></g></g>')
    rock = (f'<g id="{pid}-r"><path d="M-300 -60 C-320 -200 -220 -380 -40 -400 C140 -410 290 -300 300 -150 C310 -90 290 -70 270 -60Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="13" stroke-linejoin="round"/>'
            f'<path d="M-220 -280 C-170 -340 -100 -360 -40 -360" stroke="{ROCKL}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-c" opacity="0"><path d="M0 -405 L-30 -300 L30 -220 L-10 -130 L20 -60" stroke="{NAVY}" stroke-width="14" fill="none" stroke-linejoin="round"/>'
            f'<path d="M-30 -300 L-100 -270 M30 -220 L110 -200" stroke="{NAVY}" stroke-width="9" fill="none" stroke-linecap="round"/></g></g>')
    ground = f'<rect x="-700" y="-60" width="1400" height="60" rx="20" fill="#8a9a7a" stroke="{NAVY}" stroke-width="11"/>'
    bits = "".join(f'<path d="M{x - 30} -60 L{x - 20} -96 L{x + 10} -106 L{x + 32} -78 L{x + 26} -60Z" fill="{ROCKL}" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>' for x in (-380, -330, 350, 410))
    return f'<g id="{pid}">{sun}{moon}{ground}{rock}<g id="{pid}-b" opacity="0">{bits}</g></g>'


def bd_tumble(pid):
    """bits of rock rolling down a river: the river runs from the top left down to the bottom right; jagged bits at the top, rounder ones lower
    down, round grains at the bottom (each group -g0, -g1, -g2: the engine shows them one after the other); -a an arrow down the river (opacity 0)"""
    river = (f'<path d="M-700 -560 C-300 -560 -340 -300 0 -300 C340 -300 300 -60 700 -60 V0 H560 C220 0 260 -220 0 -220 C-280 -220 -220 -470 -700 -470Z" fill="{RIVER}" stroke="{NAVY}" stroke-width="12"/>'
             f'<path d="M-560 -520 q30 -12 60 0 M-60 -262 q30 -12 60 0 M420 -94 q30 -12 60 0" stroke="#e8f7ff" stroke-width="8" fill="none" stroke-linecap="round"/>')
    r = random.Random(5)
    g0 = "".join(_grain(r, x, y, 40, ROCKL, 1) for x, y in ((-560, -515), (-470, -505)))
    g1 = "".join(_grain(r, x, y, 30, ROCKL, k % 2) for k, (x, y) in enumerate(((-80, -262), (0, -258), (80, -266))))
    g2 = "".join(_grain(r, x, y, 20, TAN, 0) for x, y in ((420, -40), (480, -34), (540, -42), (600, -36)))
    return (f'<g id="{pid}">{river}<g id="{pid}-g0">{g0}</g><g id="{pid}-g1" opacity="0">{g1}</g><g id="{pid}-g2" opacity="0">{g2}</g>'
            f'<g id="{pid}-a" opacity="0">{art.arrow(pid + "-aa", -330, -420, 260, -150, SUN)}</g></g>')


def parrotfish(pid, flip=False):
    """a friendly parrotfish facing left, its beak at about (-150, 0); -t its tail (wags about (130, 0))"""
    body = (f'<path d="M-160 0 C-140 -90 40 -110 130 -20 C40 90 -140 90 -160 0Z" fill="{FISH}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-170 -6 Q-190 6 -168 18 L-150 10Z" fill="#fff" stroke="{NAVY}" stroke-width="6"/>'
            f'<path d="M-60 -70 C-20 -110 40 -100 60 -66" fill="{FISH2}" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-40 -60 C-20 -20 -20 30 -40 60 M10 -66 C30 -20 30 30 10 66" stroke="{FISH2}" stroke-width="10" fill="none"/>'
            f'<circle cx="-110" cy="-20" r="16" fill="#fff" stroke="{NAVY}" stroke-width="6"/><circle cx="-114" cy="-20" r="8" fill="{NAVY}"/>')
    tail = f'<g id="{pid}-t"><path d="M120 -10 L200 -70 L190 0 L200 70 L120 20Z" fill="{FISH2}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>'
    inner = f'{tail}{body}'
    if flip: inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return f'<g id="{pid}">{inner}</g>'


def _coral(x, s):
    return (f'<g transform="translate({x} 0) scale({s})"><path d="M0 0 V-160 M0 -100 L-60 -170 M0 -130 L60 -210 M-60 -170 V-230 M60 -210 L100 -250" stroke="{NAVY}" stroke-width="40" stroke-linecap="round" fill="none"/>'
            f'<path d="M0 0 V-160 M0 -100 L-60 -170 M0 -130 L60 -210 M-60 -170 V-230 M60 -210 L100 -250" stroke="{CORAL}" stroke-width="24" stroke-linecap="round" fill="none"/></g>')


def bd_fish(pid):
    """under the sea: a blue water panel, coral on a white sandy floor; -f the parrotfish (the engine swims it in and nibbles); -s a puff of fine
    white sand floating down behind the fish (opacity 0)"""
    water = (f'<rect x="-680" y="-620" width="1360" height="620" rx="40" fill="{SEA}" stroke="{NAVY}" stroke-width="13"/>'
             f'<path d="M-680 -80 C-400 -120 -200 -60 0 -90 C200 -120 400 -60 680 -90 V-20 A20 20 0 0 1 660 0 H-660 A20 20 0 0 1 -680 -20Z" fill="#fbf6ea" stroke="{NAVY}" stroke-width="10"/>'
             f'<path d="M-520 -480 q30 -14 60 0 M300 -520 q30 -14 60 0 M-120 -540 q30 -14 60 0" stroke="#d8f1ff" stroke-width="8" fill="none" stroke-linecap="round"/>')
    coral = at(-420, -70, _coral(0, 1.4)) + at(-170, -80, _coral(0, .9))
    puff = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff" stroke="#c7d8e8" stroke-width="3"/>' for x, y, rr in ((260, -250, 12), (300, -210, 9), (250, -180, 10), (330, -170, 8), (290, -140, 11), (240, -120, 8), (320, -110, 9)))
    return (f'<g id="{pid}">{water}{coral}<g id="{pid}-s" opacity="0">{puff}</g>'
            f'<g id="{pid}-f"><g transform="translate(60 -330)">{parrotfish(pid + "x")}</g></g></g>')


def bd_colors(pid):
    """three little beaches side by side, each a pile of sand: -s1 black sand with a bit of old lava rock, -s2 pink sand with tiny shells,
    -s3 white sand with coral bits (all opacity 0: the engine shows them one by one)"""
    def pile(k, x, col, extra):
        return (f'<g id="{pid}-s{k}" opacity="0"><g transform="translate({x} 0)"><rect x="-200" y="-600" width="400" height="600" rx="30" fill="#e8f6ff" stroke="{NAVY}" stroke-width="11"/>'
                f'<rect x="-200" y="-600" width="400" height="300" rx="30" fill="{SEA}" opacity=".55"/>'
                f'<path d="M-200 -40 C-140 -200 140 -200 200 -40 V-30 A30 30 0 0 1 170 0 H-170 A30 30 0 0 1 -200 -30Z" fill="{col}" stroke="{NAVY}" stroke-width="10"/>{extra}</g></g>')
    lava = f'<path d="M-130 -360 L-60 -420 L40 -410 L110 -350 L60 -300 H-100Z" fill="#4a4a58" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/><circle cx="-30" cy="-370" r="10" fill="#2a2a34"/><circle cx="40" cy="-360" r="8" fill="#2a2a34"/>'
    shells = "".join(f'<g transform="translate({x} {y})"><path d="M-30 0 A30 30 0 0 1 30 0Z" fill="#ffd0dc" stroke="{NAVY}" stroke-width="6"/><path d="M0 0 V-28 M-16 0 L-24 -18 M16 0 L24 -18" stroke="{NAVY}" stroke-width="4"/></g>' for x, y in ((-60, -350), (50, -380), (0, -320)))
    coralbits = at(0, -300, _coral(0, .7))
    return f'<g id="{pid}">' + pile(1, -470, "#4a4a58", lava) + pile(2, 0, PINKS, shells) + pile(3, 470, "#fbf6ea", coralbits) + "</g>"


def streamrocks(pid):
    """little grey bits of rock riding down the mountain stream (gmount's stream path, as art_gc_ep23.streambits), -b (opacity 0; the engine
    shows them and moves them down)"""
    pts = ((1540, 470), (1590, 560), (1520, 660), (1500, 760), (1470, 880), (1380, 960))
    r = random.Random(3)
    return f'<g id="{pid}"><g id="{pid}-b" opacity="0">' + "".join(_grain(r, x - 1460, y - 700, 18, [ROCKL, TAN][k % 2], 1) for k, (x, y) in enumerate(pts)) + '</g></g>'
