"""Art for gc_ep23 "Why Is the Ocean Salty?" (Gizmo Explains, daily run Dec 15 2026, session_014CFVfYeN2tKBdKztdrh3to), the first FLOW explainer:
Pal, Gizmo's little pink helper robot, as a toon.py rig (Gizmo's drawing in Pal's colours: pink body, violet trim, a heart on the chest, a
yellow antenna bulb); two new places (gbeach: a sunny beach with a big flat rock and its little rock pool on the right; gmount: the rocky top of
a mountain where a little stream begins between the rocks); and the props: the rock pool (its water dries away and white salt is left), a
wave's splash, a glass of sea water with the salt dissolved in it, the salt shaker beside the sea, a jar of river water beside a jar of sea
water, a rock in the rain with tiny bits of salt washed out of it, a raindrop seen through Gizmo's zoom screen, the stream's tiny salt bits
running down, the world's rivers carrying salt to the sea, the sun lifting water vapor off the sea while the salt stays, the dish of sea water
on the lab's window sill (its water goes and the salt stays).
Registered from here the way art_gc_ep22.py does: nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no
transform of its own (its place and size are on a group inside it)."""
import math, re
import art, art2, kit
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2, _grad, gizmo
from art_gc_ep22 import ring, at, dots, panel
from art_gc_ep03 import _cloud_shape

WATER = "#7fd0f5"; WLINE = "#2f80c0"; DEEP = "#3d8de0"; FOAM = "#e8f7ff"; SAND = "#f3dca0"; SANDD = "#d9b874"
ROCK = "#9aa7bb"; ROCKD = "#6f7d94"; ROCKL = "#c3ccdb"; SALT = "#ffffff"; SALTL = "#2f4a7a"
PINK = "#ff9ccb"; PINKL = "#ffd0e6"; VIOLET = "#8f6cf0"; YEL = "#ffe14d"


# ================================================================== Pal
def pal(pid):
    """Pal: Gizmo's drawing (same parts, same ids: -al / -ar, -glow, -eyeL / -eyeR, -smile, -jaw, -frown, -jets) in Pal's colours, with a heart
    on the chest instead of Gizmo's star. Pal stands smaller (the stage scale), so the rig keeps Gizmo's measurements."""
    s = gizmo(pid)
    s = s.replace(f'fill="{SILVER}"', f'fill="{PINK}"').replace(f'fill="{STEEL}"', f'fill="{PINKL}"').replace(f'stroke="{STEEL}"', f'stroke="{PINKL}"')
    s = s.replace(f'fill="{ORANGE}"', f'fill="{VIOLET}"')
    s = s.replace(f'r="30" fill="{ACC}"', f'r="30" fill="{YEL}"')
    s = re.sub(r'<path d="M0 140 l9 18[^>]*/>', f'<path d="M0 196 C-40 170 -36 136 -16 136 C-6 136 0 144 0 150 C0 144 6 136 16 136 C36 136 40 170 0 196Z" fill="#ff5c8a" stroke="{NAVY}" stroke-width="5"/>', s)
    return s


art2.RIGS.update({"pal": dict(art2.RIGS["gizmo"], build=lambda p: pal(p))})
kit.PT.update({"pal": dict(kit.PT["gizmo"])})
kit.BOX.update({"pal": kit.BOX["gizmo"]})


# ================================================================== places
def bg_gbeach(p):
    """A sunny beach: sky to y 1100 (no strip shows in a tall 9:16 view), the sun high on the right, soft clouds, the sea from the horizon at y 520
    to the wet sand at y 790 with waves, a far green headland on the left; the sand in front (Gizmo and Pal stand on it at the left and middle);
    a big flat grey rock on the right (x 1150-1800, flat top at about y 760) with a hollow on top where the rock pool (a prop) sits at (1470, 752)."""
    far = (_grad(f"{p}s", "#5b9bf0", "#d6efff") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>'
           + f'<circle cx="1640" cy="140" r="96" fill="{SUN}"/><circle cx="1640" cy="140" r="150" fill="{SUN}" opacity=".22"/>'
           + "".join(f'<g transform="translate({x} {y}) scale({k})">{_cloud_shape("#ffffff", .95)}</g>' for x, y, k in ((260, 110, .55), (980, 60, .4), (-300, 260, .5), (2200, 240, .45)))
           + f'<path d="M-600 530 C-300 400 0 380 220 470 C300 500 340 520 380 524 H-600Z" fill="#6fb56a"/>')
    sea = (f'<rect x="-600" y="520" width="3120" height="300" fill="{DEEP}"/>'
           + f'<path d="M-600 600 H2520 V820 H-600Z" fill="#5aaee8"/>'
           + "".join(f'<path d="M{x} {y} q30 -14 60 0 t60 0" stroke="#d8f1ff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".85"/>' for x, y in
                     ((-200, 560), (300, 575), (800, 556), (1300, 570), (1900, 560), (60, 640), (620, 660), (1120, 640), (1700, 650), (2200, 640), (300, 720), (900, 740), (1500, 730)))
           + f'<path d="M-600 790 C-200 770 200 800 600 782 S1400 770 1800 786 S2300 780 2520 784 V830 H-600Z" fill="{FOAM}"/>')
    rock = (f'<path d="M1150 900 C1140 830 1180 772 1260 760 L1700 752 C1770 756 1810 800 1806 860 C1800 900 1790 930 1760 950 H1180 C1160 940 1150 920 1150 900Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="10"/>'
            + f'<path d="M1200 790 C1300 782 1600 778 1760 790" stroke="{ROCKL}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            + f'<path d="M1240 900 C1300 870 1360 880 1400 905 M1580 890 C1630 872 1690 880 1720 900" stroke="{ROCKD}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="1470" cy="756" rx="196" ry="30" fill="{ROCKD}"/>')
    near = (f'<path d="M-600 800 C0 786 700 812 1200 800 S2100 790 2520 800 V2100 H-600Z" fill="{SAND}"/>'
            + f'<path d="M-600 1040 C200 1020 900 1050 1600 1030 S2300 1040 2520 1036" stroke="{SANDD}" stroke-width="8" fill="none"/>'
            + rock
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SANDD}"/>' for x, y, r in ((120, 1000, 7), (700, 1060, 6), (1000, 990, 5), (1900, 1010, 7), (-200, 980, 6), (2300, 1060, 6)))
            + f'<g transform="translate(160 1045) rotate(-12)"><path d="M0 -40 L12 -12 L42 -10 L18 8 L26 38 L0 22 L-26 38 L-18 8 L-42 -10 L-12 -12Z" fill="#ff9a6b" stroke="{NAVY}" stroke-width="6"/></g>'
            + f'<g transform="translate(1000 1050)"><path d="M-40 0 C-40 -50 40 -50 40 0Z" fill="#ffd6e8" stroke="{NAVY}" stroke-width="6"/><path d="M-20 -2 L-8 -34 M0 -2 V-38 M20 -2 L8 -34" stroke="{NAVY}" stroke-width="4"/></g>')
    return far, sea, near


def bg_gmount(p):
    """The rocky top of a mountain on a cool, bright day: sky to y 1100, far snowy peaks, grey rock slopes with boulders; a little stream begins
    between the rocks at the top right (about (1560, 380)) and trickles down to the bottom right (about (1260, 1100)); a flat rocky ledge on the
    left (top at about y 900) where Gizmo and Pal hover; little green tufts. The rain cloud is a prop."""
    far = (_grad(f"{p}s", "#6fa3e8", "#e2f2ff") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>'
           + f'<path d="M-600 520 L-200 160 L120 400 L460 80 L820 420 L1100 200 L1500 470 L1900 120 L2520 560 V700 H-600Z" fill="#9db6d6"/>'
           + f'<path d="M-200 160 L-120 230 L-200 250 L-280 230Z M460 80 L560 170 L460 190 L370 170Z M1900 120 L2000 210 L1900 230 L1810 210Z M1100 200 L1170 260 L1100 270 L1030 260Z" fill="#fff"/>')
    stream = "M1560 380 C1500 470 1620 540 1540 640 C1460 740 1560 820 1440 920 C1360 990 1300 1040 1260 1120"
    mid = (f'<path d="M-600 640 C-200 560 300 600 700 560 C1100 520 1500 360 1700 330 C1900 300 2200 420 2520 480 V2100 H-600Z" fill="{ROCK}"/>'
           + f'<path d="M-600 640 C-200 560 300 600 700 560 C1100 520 1500 360 1700 330 C1900 300 2200 420 2520 480" stroke="{ROCKD}" stroke-width="10" fill="none"/>'
           + "".join(f'<path d="M{x} {y} l60 -30 l70 20 l20 50 l-90 20z" fill="{ROCKL}" stroke="{ROCKD}" stroke-width="7"/>' for x, y in ((300, 640), (900, 600), (1900, 430), (2200, 520)))
           + f'<path d="{stream}" stroke="{WLINE}" stroke-width="52" fill="none" stroke-linecap="round"/><path d="{stream}" stroke="{WATER}" stroke-width="34" fill="none" stroke-linecap="round"/>'
           + f'<path d="M1550 470 q10 30 -6 60 M1500 720 q12 26 0 50 M1420 940 q10 24 -4 44" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>')
    boulders = "".join(f'<path d="M{x - rx} {y + ry * .6:.0f} C{x - rx} {y - ry * .4:.0f} {x - rx * .5:.0f} {y - ry} {x + rx * .1:.0f} {y - ry} C{x + rx * .7:.0f} {y - ry} {x + rx} {y - ry * .2:.0f} {x + rx} {y + ry * .6:.0f}Z" fill="{c}" stroke="{NAVY}" stroke-width="8"/>'
                       f'<path d="M{x - rx * .5:.0f} {y - ry * .5:.0f} C{x - rx * .2:.0f} {y - ry * .8:.0f} {x + rx * .2:.0f} {y - ry * .8:.0f} {x + rx * .4:.0f} {y - ry * .6:.0f}" stroke="#d3dbe7" stroke-width="9" fill="none" stroke-linecap="round"/>'
                       for x, y, rx, ry, c in ((1320, 560, 120, 80, "#8794aa"), (1760, 600, 140, 90, "#8794aa"), (1150, 820, 110, 70, "#7c899f"), (1700, 900, 170, 100, "#7c899f"), (1980, 760, 120, 80, "#8794aa")))
    near = (boulders
            + f'<path d="M-600 900 C-200 880 300 890 900 900 C980 902 1040 930 1060 980 L1080 2100 H-600Z" fill="#8090a8" stroke="{NAVY}" stroke-width="10"/>'
            + f'<path d="M-500 940 C-100 930 400 935 900 944" stroke="{ROCKL}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} 904 l-8 -30 M{x + 10} 904 l2 -36 M{x + 20} 904 l12 -28" stroke="#4fae4a" stroke-width="7" stroke-linecap="round"/>' for x in (-400, 120, 700, 860))
            + f'<path d="M1080 2100 L1060 980 C1100 1000 1200 1010 1300 1010 C1500 1010 1900 1000 2520 1000 V2100Z" fill="{ROCK}"/>')
    return far, mid, near


art.BG.update({"gbeach": bg_gbeach, "gmount": bg_gmount})
art.PLACE.update({"gbeach": "the sunny beach with the big flat rock", "gmount": "the rocky mountain top where the stream begins"})


# ================================================================== props
def _grains(pts, r=9):
    return "".join(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" rx="3" fill="{SALT}" stroke="{SALTL}" stroke-width="3" transform="rotate({(x * 7 + y * 3) % 40} {x} {y})"/>' for x, y in pts)


def pool(pid):
    """The rock pool on the flat rock: -water (blue, it shrinks to nothing as it dries: a scale tween about its middle), -salt (white salt left
    on the rock, opacity 0), -g0 a ring around it (opacity 0)."""
    salt = (f'<ellipse cx="0" cy="0" rx="170" ry="24" fill="#f4f8ff" stroke="{SALTL}" stroke-width="4"/>'
            + _grains([(x, y) for x, y in ((-140, -4), (-100, 6), (-60, -8), (-20, 4), (20, -6), (60, 6), (100, -4), (140, 4), (-120, 10), (0, 10), (120, 8), (-80, -12), (40, -12))], 8))
    return (f'<g id="{pid}"><g id="{pid}-salt" opacity="0">{salt}</g>'
            f'<g id="{pid}-water"><ellipse cx="0" cy="0" rx="176" ry="26" fill="{WATER}" stroke="{WLINE}" stroke-width="6"/>'
            f'<path d="M-90 -4 h60 M30 6 h50" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/></g>'
            f'<g id="{pid}-gw" opacity="0"><ellipse cx="0" cy="0" rx="220" ry="70" fill="none" stroke="{NAVY}" stroke-width="22"/><ellipse cx="0" cy="0" rx="220" ry="70" fill="none" stroke="{ACC}" stroke-width="12"/></g></g>')


def splash(pid):
    """A wave's splash flying up over the rock (the engine shows it and fades it)."""
    drops = "".join(f'<path d="M{x} {y} c8 14 12 20 12 27 a12 12 0 0 1 -24 0 c0 -7 4 -13 12 -27z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>' for x, y in ((-160, -200), (-60, -260), (40, -230), (150, -190), (-110, -120), (90, -130)))
    return (f'<g id="{pid}"><path d="M-220 0 C-200 -120 -120 -150 -80 -90 C-60 -200 40 -210 50 -100 C100 -170 200 -140 220 0Z" fill="{FOAM}" stroke="{WLINE}" stroke-width="8"/>{drops}</g>')


def glass(pid):
    """A big glass of sea water (board): -d the tiny bits of salt dissolved in it (very small, pale: opacity 0, shown when the line says they are
    there), -g0 a ring (opacity 0)."""
    pts = [(-120 + 60 * (k % 5) + (k // 5) * 18, -260 + 70 * (k // 5)) for k in range(25)]
    bits = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{SALTL}" stroke-width="3"/>' for x, y in pts)
    return (f'<g id="{pid}"><path d="M-200 -380 L-170 120 Q-165 160 -125 160 H125 Q165 160 170 120 L200 -380Z" fill="#eaf6ff" fill-opacity=".55" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-192 -300 L-170 116 Q-165 150 -125 150 H125 Q165 150 170 116 L192 -300Z" fill="{WATER}"/>'
            f'<path d="M-192 -300 q48 -18 96 0 t96 0 t96 0 t96 0" stroke="{WLINE}" stroke-width="8" fill="none"/>'
            f'<path d="M-150 -260 L-130 100" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".6"/>'
            f'<g id="{pid}-d" opacity="0">{bits}</g>{ring(pid + "-g0", 330)}</g>')


def shaker(pid):
    """The salt shaker from the kitchen table beside a little wave of sea water (board): the same kind of salt. -a the shaker, -b the wave."""
    holes = "".join(f'<circle cx="{x}" cy="-300" r="8" fill="{NAVY}"/>' for x in (-40, 0, 40))
    sh = (f'<g id="{pid}-a" transform="translate(-300 0)"><path d="M-110 -260 L-130 120 Q-130 150 -100 150 H100 Q130 150 130 120 L110 -260Z" fill="#eaf6ff" stroke="{NAVY}" stroke-width="12"/>'
          f'<path d="M-118 -100 L-128 118 Q-128 140 -100 140 H100 Q128 140 128 118 L118 -100Z" fill="#fff"/>' + _grains([(-60, -60), (0, -70), (60, -60), (-80, 0), (-20, 10), (40, -10), (80, 30), (-50, 70), (20, 80)], 10)
          + f'<path d="M-110 -260 Q-110 -340 0 -340 Q110 -340 110 -260Z" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>{holes}</g>')
    wave = (f'<g id="{pid}-b" transform="translate(300 40)"><path d="M-230 60 C-200 -60 -80 -120 20 -100 C120 -80 170 -10 120 30 C90 50 50 20 70 -10 C10 -10 -40 40 -20 110 H-230Z" fill="{DEEP}" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M-230 110 H230 V0 C180 40 120 60 60 110Z" fill="{WATER}" stroke="{NAVY}" stroke-width="10"/>'
            + _grains([(-150, 60), (-90, 20), (-40, 70), (40, 80), (120, 70), (-170, 0)], 9) + '</g>')
    eq = f'<path d="M-60 -20 H60 M-60 30 H60" stroke="{ACC}" stroke-width="22" stroke-linecap="round"/>'
    return f'<g id="{pid}">{sh}{wave}{eq}</g>'


def _jar(x, n, label_col, pts):
    bits = "".join(f'<circle cx="{px}" cy="{py}" r="12" fill="#fff" stroke="{SALTL}" stroke-width="4"/>' for px, py in pts[:n])
    return (f'<g transform="translate({x} 0)"><path d="M-150 -300 L-150 120 Q-150 160 -110 160 H110 Q150 160 150 120 L150 -300Z" fill="#eaf6ff" fill-opacity=".6" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-142 -220 V116 Q-142 150 -108 150 H108 Q142 150 142 116 V-220Z" fill="{WATER}"/>'
            f'<rect x="-170" y="-340" width="340" height="50" rx="16" fill="{label_col}" stroke="{NAVY}" stroke-width="10"/>{bits}</g>')


def jars(pid):
    """A jar of river water (left: only two tiny bits of salt) beside a jar of sea water (right: lots), board. -r and -s rings (opacity 0)."""
    pts = [(-90 + 60 * (k % 4), -170 + 62 * (k // 4)) for k in range(24)]
    return (f'<g id="{pid}">{_jar(-260, 2, "#6fcf6a", [(-40, -60), (50, 40)])}{_jar(260, 22, DEEP, pts)}'
            f'<g transform="translate(-260 -60)">{ring(pid + "-r", 250)}</g><g transform="translate(260 -60)">{ring(pid + "-s", 250)}</g></g>')


def rockrain(pid):
    """A big rock in the rain (board): raindrops fall on it (-rain, opacity 0: the engine shows it and moves it down), tiny bits of salt come out
    of the rock into the water running off it (-bits, opacity 0), -g0 a ring around the bits (opacity 0)."""
    rain = "".join(f'<path d="M{x} {y} c10 16 14 24 14 32 a14 14 0 0 1 -28 0 c0 -8 4 -16 14 -32z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>'
                   for x, y in ((-260, -420), (-150, -360), (-40, -440), (80, -380), (200, -430), (300, -360), (-210, -300), (20, -320), (240, -300)))
    rock = (f'<path d="M-330 150 C-350 40 -280 -110 -150 -150 C-40 -190 120 -180 230 -120 C330 -60 360 60 330 150Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-240 -40 C-160 -90 -60 -100 20 -80 M60 40 C140 10 220 20 280 60" stroke="{ROCKD}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROCKL}"/>' for x, y, r in ((-120, 20, 18), (100, -60, 14), (180, 90, 16), (-200, 90, 12))))
    run = (f'<path d="M-330 150 C-250 175 250 175 330 150 L360 190 H-360Z" fill="{WATER}" stroke="{WLINE}" stroke-width="6"/>')
    bits = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="{SALTL}" stroke-width="4"/>' for x, y in ((-200, -110), (-60, -150), (90, -140), (230, -90), (-260, 60), (290, 40), (-120, 170), (40, 172), (180, 168)))
    return (f'<g id="{pid}"><g id="{pid}-rain" opacity="0">{rain}</g>{rock}{run}<g id="{pid}-bits" opacity="0">{bits}</g>'
            f'<g transform="translate(-120 170)">{ring(pid + "-g0", 80)}</g></g>')


def dropzoom(pid):
    """A raindrop seen big through Gizmo's zoom screen (board): a round cyan screen frame, the drop inside, the tiny bits of salt in it (-bits,
    opacity 0)."""
    bits = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{SALTL}" stroke-width="5"/>' for x, y in ((-60, 20), (40, -20), (10, 80), (-20, -80), (70, 60), (-80, 100)))
    return (f'<g id="{pid}"><circle r="360" fill="#16204a" stroke="{NAVY}" stroke-width="14"/><circle r="330" fill="none" stroke="{ACC}" stroke-width="16"/>'
            f'<path d="M0 -250 C70 -140 170 -20 170 80 A170 170 0 0 1 -170 80 C-170 -20 -70 -140 0 -250Z" fill="{WATER}" stroke="{WLINE}" stroke-width="10"/>'
            f'<path d="M-90 30 C-90 -20 -60 -70 -30 -110" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<g id="{pid}-bits" opacity="0">{bits}</g></g>')


def streambits(pid):
    """Tiny white bits of salt riding down the mountain stream (gmount's stream path), -b (opacity 0; the engine moves them down)."""
    pts = ((1540, 470), (1590, 560), (1520, 660), (1500, 760), (1470, 880), (1380, 960))
    return f'<g id="{pid}"><g id="{pid}-b" opacity="0">' + "".join(f'<circle cx="{x - 1460}" cy="{y - 700}" r="12" fill="#fff" stroke="{SALTL}" stroke-width="4"/>' for x, y in pts) + '</g></g>'


def world(pid):
    """The world's rivers carrying salt to the sea (board): a round Earth with green land and blue sea, four rivers drawn on the land, arrows of
    salt from each river's mouth into the sea (-a0 .. -a3, opacity 0)."""
    land = (f'<path d="M-260 -120 C-200 -230 -40 -250 40 -180 C120 -120 60 -40 -20 -10 C-120 30 -180 120 -260 60 C-320 10 -300 -60 -260 -120Z" fill="#6fcf6a" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M80 60 C160 20 260 60 260 140 C250 220 160 260 90 220 C40 190 30 110 80 60Z" fill="#6fcf6a" stroke="{NAVY}" stroke-width="9"/>')
    rivers = (f'<path d="M-200 -160 C-170 -110 -150 -60 -120 -20 M-40 -200 C-20 -140 -30 -70 -20 -20 M200 90 C170 130 150 170 120 210 M160 60 C130 80 110 100 90 130" stroke="{WLINE}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    arr = lambda k, x1, y1, x2, y2: f'<g id="{pid}-a{k}" opacity="0">{art.arrow(pid + f"x{k}", x1, y1, x2, y2, ACC)}' + _grains([((x1 + x2) // 2, (y1 + y2) // 2)], 10) + '</g>'
    return (f'<g id="{pid}"><circle r="380" fill="{DEEP}" stroke="{NAVY}" stroke-width="14"/>{land}{rivers}'
            + arr(0, -120, -20, -150, 120) + arr(1, -20, -20, 60, 80) + arr(2, 120, 210, 40, 300) + arr(3, 90, 130, -10, 160) + '</g>')


def seaup(pid):
    """The sun lifting water off the sea (board): the sun at the top, the sea at the bottom with its salt (white bits in the water, always
    there), -v water vapor rising as little dots (opacity 0; the engine moves it up), -h warm lines (opacity 0), -g0 a ring around the salt."""
    vap = "".join(f'<circle cx="{x0 + 18 * math.sin(k * 1.1 + c):.0f}" cy="{-k * 46:.0f}" r="{13 - k * .8:.1f}" fill="#fff" stroke="{WLINE}" stroke-width="3" opacity="{1 - k * .08:.2f}"/>'
                  for c, x0 in enumerate((-240, -120, 0, 120, 240)) for k in range(8))
    sea = (f'<path d="M-420 0 q35 -26 70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 V220 H-420Z" fill="{WATER}" stroke="{WLINE}" stroke-width="10" stroke-linejoin="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{SALTL}" stroke-width="4"/>' for x, y in ((-330, 90), (-220, 150), (-120, 80), (-10, 160), (90, 90), (190, 150), (300, 100), (-270, 190), (240, 190))))
    sun = f'<g transform="translate(0 -470)"><circle r="90" fill="{SUN}" stroke="#e8a000" stroke-width="8"/>' + "".join(f'<path d="M0 -120 v-40" stroke="{SUN}" stroke-width="14" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45)) + '</g>'
    heat = '<g id="' + pid + '-h" opacity="0">' + "".join(f'<path d="M{x} -150 q-20 -40 0 -80 t0 -80" stroke="#ffb020" stroke-width="14" fill="none" stroke-linecap="round"/>' for x in (-300, 300)) + '</g>'
    return (f'<g id="{pid}">{sun}{heat}<g id="{pid}-v" opacity="0"><g transform="translate(0 -30)">{vap}</g></g>{sea}'
            f'<g transform="translate(-30 130)"><g id="{pid}-g0" opacity="0"><ellipse rx="420" ry="120" fill="none" stroke="{NAVY}" stroke-width="22"/><ellipse rx="420" ry="120" fill="none" stroke="{ACC}" stroke-width="12"/></g></g></g>')


def dish(pid):
    """The glass dish of sea water on the lab's sunny window sill: -water (blue, it shrinks away as it dries: scale about its middle), -salt
    (white salt left in the dish, opacity 0), -g0 a ring (opacity 0). Its base sits on y = 0."""
    salt = f'<ellipse cx="0" cy="-26" rx="150" ry="16" fill="#f4f8ff"/>' + _grains([(x, -28 + (x * 13) % 9 - 4) for x in range(-130, 140, 26)], 8)
    return (f'<g id="{pid}"><path d="M-200 -60 L-170 0 H170 L200 -60Z" fill="#eaf6ff" fill-opacity=".6" stroke="{NAVY}" stroke-width="9"/>'
            f'<g id="{pid}-salt" opacity="0">{salt}</g>'
            f'<g id="{pid}-water"><path d="M-186 -44 L-172 -8 H172 L186 -44Z" fill="{WATER}"/><path d="M-186 -44 H186" stroke="{WLINE}" stroke-width="6"/></g>'
            f'<path d="M-200 -60 H200" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>'
            f'<g transform="translate(0 -30)"><g id="{pid}-g0" opacity="0"><ellipse rx="260" ry="90" fill="none" stroke="{NAVY}" stroke-width="20"/><ellipse rx="260" ry="90" fill="none" stroke="{ACC}" stroke-width="11"/></g></g></g>')


def raincloud(pid):
    """A grey rain cloud with rain under it (-rain, opacity 0)."""
    rain = "".join(f'<path d="M{x} {y} c10 16 14 24 14 32 a14 14 0 0 1 -28 0 c0 -8 4 -16 14 -32z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>'
                   for x, y in ((-180, 120), (-100, 190), (-20, 130), (60, 210), (140, 140), (200, 230), (-140, 270), (0, 290), (100, 310), (-60, 350), (180, 370), (-200, 390)))
    return (f'<g id="{pid}"><g id="{pid}-rain" opacity="0">{rain}</g>{_cloud_shape("#9aa6bd")}<ellipse cx="0" cy="40" rx="210" ry="40" fill="#7d8aa3"/></g>')


def whitecloud(pid):
    """A white cloud made of the sea's water vapor (it floats over the land): -rain under it (opacity 0)."""
    rain = "".join(f'<path d="M{x} {y} c10 16 14 24 14 32 a14 14 0 0 1 -28 0 c0 -8 4 -16 14 -32z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>'
                   for x, y in ((-160, 130), (-60, 190), (40, 140), (140, 200), (-110, 270), (90, 290)))
    return f'<g id="{pid}"><g id="{pid}-rain" opacity="0">{rain}</g>{_cloud_shape("#ffffff", 1, "stroke=\"" + WLINE + "\" stroke-width=\"8\"")}</g>'
