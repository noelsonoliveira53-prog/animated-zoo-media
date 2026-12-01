"""Art for gc_ep08 "How Does Sound Travel?" (Gizmo Explains, daily run Nov 30 2026, session_014CFVfVQAgNcv615ecFaKQm): two new places (gmusic:
Gizmo's music corner, a warm room with shelves of instruments and a rug; gcliff: a sunny valley with a tall rock wall on the right, where an echo
comes back) and the props (a drum whose top wiggles, a hanging bell that swings, sound-wave rings, a row of tiny air bits that bump into each
other, a child's head with a buzz at the throat, a big ear with the canal and the eardrum, three race lanes AIR / WATER / SOLID, wavy lines fast
and slow, big and small, sound lines through the bench, a singing bird, an echo picture). Registered from here the way art_gc_ep07.py does:
nothing that exists changes. Props are drawn around (0, 0); things that stand have their bottom on y = 0."""
import art, art2, kit
from art import INK, SUN
from art_gizmo import NAVY, SCREEN, CYAN, ACC, ORANGE, SILVER, STEEL, B1, B2, GREEN, _grad, _flower

RED = "#e8475a"; REDD = "#a8283a"; WOOD = "#c98a4f"; WOODD = "#8a5630"; SKIN = "#ffd9b8"; SKIND = "#c98a62"; PURP = "#7b5cd6"; WAVE = ACC
WATER = "#7fd0f5"; ROCK = "#b59b82"; ROCKD = "#8a7058"; FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"


# ================================================================== places
def bg_gmusic(p):
    """Gizmo's music corner: a warm violet wall with a big round window, two shelves with little instruments (maracas, a tambourine, a recorder),
    music notes painted on the wall, a wooden floor with a round rug (floor line at y 820)."""
    note = lambda x, y, s, o: (f'<g transform="translate({x} {y}) scale({s})" opacity="{o}"><ellipse cx="0" cy="0" rx="26" ry="20" fill="#fff" transform="rotate(-20)"/>'
                               f'<path d="M22 -6 V-110 L70 -90" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    far = (_grad(f"{p}g", "#5b3fb0", "#8a6be0") + f'<rect x="-600" y="-900" width="3120" height="1900" fill="url(#{p}g)"/>'
           + "".join(f'<path d="M{x} -900 V820" stroke="#ffffff" stroke-width="3" opacity=".07"/>' for x in range(-560, 2500, 160))
           + f'<circle cx="1500" cy="300" r="190" fill="#bfe6ff" stroke="{SILVER}" stroke-width="24"/><circle cx="1500" cy="300" r="190" fill="none" stroke="{NAVY}" stroke-width="8"/>'
           + f'<path d="M1310 300 H1690 M1500 110 V490" stroke="{SILVER}" stroke-width="14"/><circle cx="1570" cy="220" r="44" fill="{SUN}"/>'
           + note(900, 220, 1.0, .35) + note(1100, 160, .8, .28) + note(-200, 200, .9, .3) + note(2050, 180, .9, .3)
           + f'<rect x="60" y="260" width="560" height="22" rx="8" fill="{SILVER}"/><rect x="60" y="480" width="560" height="22" rx="8" fill="{SILVER}"/>'
           # maracas, tambourine, recorder on the shelves
           + f'<g transform="translate(150 260)"><path d="M0 0 V-60" stroke="{WOODD}" stroke-width="12"/><ellipse cx="0" cy="-90" rx="36" ry="44" fill="{ORANGE}" stroke="{NAVY}" stroke-width="7"/></g>'
           + f'<g transform="translate(230 260)"><path d="M0 0 V-60" stroke="{WOODD}" stroke-width="12"/><ellipse cx="0" cy="-90" rx="36" ry="44" fill="{SUN}" stroke="{NAVY}" stroke-width="7"/></g>'
           + f'<g transform="translate(420 200)"><circle r="62" fill="#ffe7b8" stroke="{WOOD}" stroke-width="18"/>' + "".join(f'<circle cx="{62 * __import__("math").cos(a / 57.3):.0f}" cy="{62 * __import__("math").sin(a / 57.3):.0f}" r="10" fill="{SILVER}" stroke="{NAVY}" stroke-width="4"/>' for a in range(0, 360, 60)) + '</g>'
           + f'<rect x="120" y="440" width="300" height="34" rx="16" fill="#f4f0e0" stroke="{NAVY}" stroke-width="6" transform="rotate(-6 270 457)"/>'
           + "".join(f'<circle cx="{x}" cy="{457 - (x - 270) * .1:.0f}" r="7" fill="{NAVY}"/>' for x in (200, 250, 300, 350))
           + f'<g transform="translate(520 480)"><rect x="-40" y="-70" width="80" height="70" rx="12" fill="{RED}" stroke="{NAVY}" stroke-width="6"/></g>')
    mid = ""
    near = (f'<rect x="-600" y="820" width="3120" height="1300" fill="{WOOD}"/>'
            + "".join(f'<path d="M-600 {y} H2520" stroke="{WOODD}" stroke-width="5" opacity=".5"/>' for y in (880, 960, 1060, 1180))
            + f'<path d="M-600 820 H2520" stroke="{NAVY}" stroke-width="8"/>'
            + f'<ellipse cx="960" cy="980" rx="760" ry="110" fill="#e85d8a" opacity=".85"/><ellipse cx="960" cy="980" rx="620" ry="80" fill="none" stroke="#ffd34d" stroke-width="10" opacity=".8"/>')
    return far, mid, near


def bg_gcliff(p):
    """A sunny valley: blue sky, soft clouds, far green hills, a tall rock wall (cliff) on the right from x about 1350 to the edge, grass in front
    (top about y 840)."""
    far = (_grad(f"{p}s", "#7cc0f5", "#dff1ff") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>'
           + f'<ellipse cx="300" cy="170" rx="130" ry="38" fill="#fff"/><ellipse cx="390" cy="146" rx="80" ry="34" fill="#fff"/><ellipse cx="900" cy="120" rx="110" ry="30" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 660 C-200 540 300 580 700 640 S1300 600 1500 640 V900 H-600Z" fill="#9fd88a"/>')
    cliff = (f'<path d="M1350 840 L1380 600 L1340 420 L1420 220 L1400 60 L1500 -200 L2520 -200 L2520 840Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M1440 700 L1520 640 M1420 480 L1520 430 M1480 300 L1580 250 M1460 120 L1560 80 M1700 560 L1820 500 M1760 300 L1900 260" stroke="{ROCKD}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M1350 840 L1380 600 L1340 420 L1420 220 L1400 60 L1500 -200" stroke="#d8c3ad" stroke-width="10" fill="none" opacity=".7" transform="translate(20 0)"/>')
    mid = (cliff + f'<path d="M-600 760 C0 730 700 750 1400 770 V900 H-600Z" fill="#7cc46a"/>'
           + _flower(200, 790, .8, "#ff7aa2") + _flower(420, 800, .7, SUN) + _flower(900, 800, .75, "#b98cff"))
    near = (f'<rect x="-600" y="840" width="3120" height="1300" fill="#63b257"/>'
            + f'<path d="M-600 840 C200 820 1200 830 2520 850" stroke="#4f9a45" stroke-width="8" fill="none"/>'
            + "".join(f'<path d="M{x} {y} q8 -26 16 0 M{x + 20} {y} q8 -30 16 0" stroke="#4f9a45" stroke-width="6" fill="none"/>' for x, y in ((-300, 980), (300, 1060), (700, 960), (1500, 1080), (2100, 990))))
    return far, mid, near


art.BG.update({"gmusic": bg_gmusic, "gcliff": bg_gcliff})
art.PLACE.update({"gmusic": "Gizmo's music corner", "gcliff": "the valley with the rock wall"})


# ================================================================== props
def _ring(r, col=WAVE, w=12, a0=-55, a1=55):
    """An arc of a sound-wave ring of radius r opening to the right (from angle a0 to a1, degrees)."""
    import math
    x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0)); x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
    return f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def drum(pid):
    """A round drum on the floor (bottom at y 0), about 380 wide and 300 tall: a red shell with white zigzag cords, -skin the white top (the
    engine squashes it to show the wiggle), -stick a drumstick above the top (it taps by rotating), -lines short sound lines on both sides
    (opacity 0)."""
    zig = "".join(f'<path d="M{x} -230 L{x + 40} -40 L{x + 80} -230" stroke="#fff" stroke-width="8" fill="none"/>' for x in range(-180, 180, 80))
    return (f'<g id="{pid}"><path d="M-190 -240 V-30 Q0 30 190 -30 V-240Z" fill="{RED}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>{zig}'
            f'<path d="M-190 -40 Q0 20 190 -40" stroke="{SUN}" stroke-width="16" fill="none"/>'
            f'<g id="{pid}-skin"><ellipse cx="0" cy="-240" rx="190" ry="46" fill="#fffaf0" stroke="{NAVY}" stroke-width="10"/></g>'
            f'<g id="{pid}-stick"><path d="M60 -300 L300 -420" stroke="{WOOD}" stroke-width="18" stroke-linecap="round"/><circle cx="58" cy="-299" r="20" fill="{WOODD}"/></g>'
            f'<g id="{pid}-lines" opacity="0"><path d="M-240 -260 l-60 -40 M-250 -200 l-80 0 M-240 -140 l-60 40 M240 -260 l60 -40 M250 -200 l80 0 M240 -140 l60 40" '
            f'stroke="{WAVE}" stroke-width="14" stroke-linecap="round"/></g></g>')


def bell(pid):
    """A golden bell hanging from a small wooden frame (frame feet on y 0, about 420 wide and 480 tall): -body the bell (it swings around its top,
    (0, -400)), -rings sound rings on both sides (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-200 0 L-170 -420 L170 -420 L200 0" stroke="{WOODD}" stroke-width="20" fill="none" stroke-linejoin="round"/>'
            f'<path d="M-200 -430 H200" stroke="{WOOD}" stroke-width="26" stroke-linecap="round"/>'
            f'<g id="{pid}-body"><path d="M0 -420 V-380" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M-40 -380 Q-60 -360 -70 -260 Q-80 -190 -120 -170 H120 Q80 -190 70 -260 Q60 -360 40 -380Z" fill="{SUN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-150" r="22" fill="{ORANGE}" stroke="{NAVY}" stroke-width="7"/><path d="M-40 -330 Q-50 -270 -60 -220" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/></g>'
            f'<g id="{pid}-rings" opacity="0"><g transform="translate(40 -260)">{_ring(130)}{_ring(200)}</g><g transform="translate(-40 -260) scale(-1 1)">{_ring(130)}{_ring(200)}</g></g></g>')


def waves(pid):
    """Sound-wave rings going out to the right from (0, 0): -r0 ... -r3 (opacity 0; the engine shows them one after another), about 560 wide."""
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-r{k}" opacity="0">{_ring(120 + 130 * k, WAVE, 16)}</g>' for k in range(4)) + '</g>'


def air(pid):
    """Tiny bits of air seen very, very big: a row of 7 round bits (-d0 ... -d6) inside a dashed frame, middle at (0, 0), about 900 wide; the
    engine pushes them one after another (a bump passed along)."""
    out = "".join(f'<g id="{pid}-d{k}"><circle cx="{-360 + 120 * k}" cy="0" r="44" fill="#dff4ff" stroke="{NAVY}" stroke-width="8"/>'
                  f'<circle cx="{-374 + 120 * k}" cy="-14" r="11" fill="#fff"/></g>' for k in range(7))
    return f'<g id="{pid}"><rect x="-450" y="-120" width="900" height="240" rx="40" fill="#ffffff" fill-opacity=".14" stroke="{ACC}" stroke-width="10" stroke-dasharray="26 18"/>{out}</g>'


def kid(pid):
    """A smiling child's head and shoulders (bottom of the shoulders at y 0, about 420 tall): -buzz little lines at the throat (opacity 0) where
    the vocal cords are, -cords two small cyan lines inside the throat."""
    return (f'<g id="{pid}"><path d="M-200 0 Q-200 -120 -80 -140 H80 Q200 -120 200 0Z" fill="#ffd34d" stroke="{NAVY}" stroke-width="9"/>'
            f'<rect x="-46" y="-200" width="92" height="80" fill="{SKIN}" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="0" cy="-300" r="120" fill="{SKIN}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-120 -320 Q-110 -440 0 -430 Q110 -440 120 -320 Q90 -390 0 -380 Q-90 -390 -120 -320Z" fill="#6b3d1f" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="-42" cy="-300" r="14" fill="{NAVY}"/><circle cx="42" cy="-300" r="14" fill="{NAVY}"/><path d="M-40 -250 Q0 -215 40 -250" stroke="{NAVY}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-80" cy="-262" r="16" fill="#ff9aa8" opacity=".7"/><circle cx="80" cy="-262" r="16" fill="#ff9aa8" opacity=".7"/>'
            f'<g id="{pid}-cords"><path d="M-14 -175 V-145 M14 -175 V-145" stroke="{ACC}" stroke-width="8" stroke-linecap="round"/></g>'
            f'<g id="{pid}-buzz" opacity="0"><path d="M-70 -180 l-40 -14 M-74 -160 l-46 0 M-70 -140 l-40 14 M70 -180 l40 -14 M74 -160 l46 0 M70 -140 l40 14" stroke="{WAVE}" stroke-width="10" stroke-linecap="round"/></g></g>')


def ear(pid):
    """A big friendly ear seen from the side, middle at (0, 0), about 620 wide: the outer ear on the left, the canal going right into a cut-away
    circle with the eardrum (-drum, a pink oval) and three tiny bones (-bones), -in sound rings coming in from the left (opacity 0)."""
    rings = "".join(_ring(r, WAVE, 14, 125, 235) for r in (60, 120, 180))
    return (f'<g id="{pid}"><circle cx="190" cy="-10" r="150" fill="#ffeef0" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-150 -40 L170 -40 L170 30 L-150 30Z" fill="#f7c7a5" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-210 -260 C-60 -300 30 -200 10 -80 C0 -20 -40 10 -50 60 C-60 140 -120 220 -200 200 C-250 190 -240 140 -210 120 C-160 90 -150 40 -170 -10 C-200 -80 -300 -100 -290 -180 C-280 -240 -250 -255 -210 -260Z" '
            f'fill="{SKIN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-200 -200 C-110 -220 -50 -160 -70 -90 C-80 -50 -110 -30 -120 0" stroke="{SKIND}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-drum"><ellipse cx="170" cy="-5" rx="22" ry="62" fill="#ff8fa3" stroke="{NAVY}" stroke-width="7"/></g>'
            f'<g id="{pid}-bones"><path d="M205 -30 q30 -10 40 20 M230 10 q30 -20 50 10 M270 20 l20 30 l20 -30" stroke="#fffaf0" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M205 -30 q30 -10 40 20 M230 10 q30 -20 50 10 M270 20 l20 30 l20 -30" stroke="{NAVY}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
            f'<g id="{pid}-in" opacity="0"><g transform="translate(-280 -60)">{rings}</g></g></g>')


def race(pid):
    """Three race lanes, middle at (0, 0), about 1000 wide: AIR (a cloud), WATER (a drop), SOLID (a brick) with an arrow in each lane:
    -a (short), -w (over four times longer), -s (the longest). The engine grows each arrow from its left end with scaleX."""
    def lane(y, label, icon, col, key, ln):
        return (f'<rect x="-500" y="{y - 60}" width="1000" height="120" rx="30" fill="#ffffff" fill-opacity=".12" stroke="{ACC}" stroke-width="6"/>'
                f'<g transform="translate(-430 {y})">{icon}</g>'
                f'<text x="-350" y="{y + 18}" font-family="{FONT}" font-weight="700" font-size="52" fill="#fff">{label}</text>'
                f'<g id="{pid}-{key}"><path d="M-80 {y} H{-80 + ln}" stroke="{col}" stroke-width="30" stroke-linecap="round"/>'
                f'<path d="M{-80 + ln - 10} {y - 36} L{-80 + ln + 40} {y} L{-80 + ln - 10} {y + 36}Z" fill="{col}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></g>')
    cloud = f'<ellipse cx="0" cy="8" rx="44" ry="24" fill="#fff"/><circle cx="-14" cy="-6" r="22" fill="#fff"/><circle cx="14" cy="-12" r="26" fill="#fff"/>'
    dropi = f'<path d="M0 -40 C18 -12 30 6 30 18 a30 30 0 0 1 -60 0 C-30 6 -18 -12 0 -40Z" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/>'
    brick = f'<rect x="-40" y="-26" width="80" height="52" rx="6" fill="#d2674f" stroke="{NAVY}" stroke-width="6"/><path d="M-40 0 H40 M0 -26 V0 M-20 0 V26 M20 0 V26" stroke="{NAVY}" stroke-width="4"/>'
    return (f'<g id="{pid}">' + lane(-150, "AIR", cloud, "#ffffff", "a", 100) + lane(0, "WATER", dropi, WATER, "w", 430)
            + lane(150, "SOLID", brick, SUN, "s", 520) + '</g>')


def wiggle(pid, n=4, amp=60, w=760, col=WAVE):
    """A wavy line, middle at (0, 0), w wide: n waves, amp high (fast = many close waves, slow = few wide waves; loud = high, soft = low)."""
    import math
    pts = " ".join(f"{-w / 2 + w * i / 200:.0f},{-amp * math.sin(2 * math.pi * n * i / 200):.0f}" for i in range(201))
    return (f'<g id="{pid}"><rect x="{-w / 2 - 50}" y="{-amp - 60}" width="{w + 100}" height="{2 * amp + 120}" rx="30" fill="#ffffff" fill-opacity=".1" stroke="{ACC}" stroke-width="6"/>'
            f'<polyline id="{pid}-l" points="{pts}" stroke="{col}" stroke-width="18" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
def fast(pid): return wiggle(pid, 7, 60)
def slow(pid): return wiggle(pid, 2, 60, col=SUN)
def big(pid): return wiggle(pid, 3, 120)
def small(pid): return wiggle(pid, 3, 30, col=SUN)


def benchwaves(pid):
    """Sound lines running along the bench top from x 0 to the right (about 800 long), drawn at the top edge (y 0): -r0 ... -r2 (opacity 0)."""
    return f'<g id="{pid}">' + "".join(f'<path id="{pid}-r{k}" opacity="0" d="M{80 + 240 * k} -12 q30 -34 60 0 t60 0" stroke="{WAVE}" stroke-width="14" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g>'


def bird(pid):
    """A small round blue bird on a branch (the branch is at y 0, about 360 wide): -beak opens (rotation), -notes sound rings to the left (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-180 0 Q0 -14 180 10" stroke="{WOODD}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M110 0 q30 -40 70 -40" stroke="{WOODD}" stroke-width="12" fill="none"/><ellipse cx="190" cy="-46" rx="30" ry="16" fill="#62b85a"/>'
            f'<path d="M30 -60 Q90 -60 110 -90" stroke="{NAVY}" stroke-width="8" fill="#4f86e8"/>'
            f'<ellipse cx="0" cy="-80" rx="74" ry="64" fill="#4f86e8" stroke="{NAVY}" stroke-width="9"/><ellipse cx="-6" cy="-60" rx="44" ry="34" fill="#cfe3ff"/>'
            f'<ellipse cx="20" cy="-90" rx="40" ry="24" fill="#3567c4" stroke="{NAVY}" stroke-width="6"/>'
            f'<circle cx="-34" cy="-104" r="11" fill="{NAVY}"/><circle cx="-37" cy="-107" r="4" fill="#fff"/>'
            f'<g id="{pid}-beak"><path d="M-70 -96 L-104 -88 L-70 -80Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></g>'
            f'<path d="M-14 -16 v16 M10 -16 v16" stroke="{ORANGE}" stroke-width="7"/>'
            f'<g id="{pid}-notes" opacity="0"><g transform="translate(-110 -90) scale(-1 1)">{_ring(60, WAVE, 10)}{_ring(110, WAVE, 10)}{_ring(160, WAVE, 10)}</g></g></g>')


def echo(pid):
    """An echo picture, middle at (0, 0), about 1000 wide: a rock wall on the right, sound rings going out to it (-out, opacity 0) and rings coming
    back to the left (-back, opacity 0), with an arrow out and an arrow back."""
    return (f'<g id="{pid}"><path d="M330 220 L360 80 L330 -40 L380 -170 L360 -240 L500 -240 L500 220Z" fill="{ROCK}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M380 120 l60 -30 M370 -60 l70 -30" stroke="{ROCKD}" stroke-width="9" stroke-linecap="round"/>'
            f'<g id="{pid}-out" opacity="0"><g transform="translate(-460 -60)">{_ring(90, WAVE, 14)}{_ring(170, WAVE, 14)}{_ring(250, WAVE, 14)}</g>'
            f'<path d="M-300 -150 H200" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path d="M190 -180 L240 -150 L190 -120Z" fill="#fff"/></g>'
            f'<g id="{pid}-back" opacity="0"><g transform="translate(320 80) scale(-1 1)">{_ring(90, SUN, 14)}{_ring(170, SUN, 14)}{_ring(250, SUN, 14)}</g>'
            f'<path d="M260 160 H-240" stroke="{SUN}" stroke-width="14" stroke-linecap="round"/><path d="M-230 130 L-280 160 L-230 190Z" fill="{SUN}"/></g></g>')


def calls(pid):
    """Sound rings going out to the right from (0, 0) in the valley (-r0 ... -r2, opacity 0) and coming back to the left from x 700 (-b0 ... -b2,
    opacity 0), about 800 wide."""
    out = "".join(f'<g id="{pid}-r{k}" opacity="0">{_ring(100 + 120 * k, WAVE, 16)}</g>' for k in range(3))
    back = "".join(f'<g id="{pid}-b{k}" opacity="0"><g transform="translate(720 0) scale(-1 1)">{_ring(100 + 120 * k, SUN, 16)}</g></g>' for k in range(3))
    return f'<g id="{pid}">{out}{back}</g>'
