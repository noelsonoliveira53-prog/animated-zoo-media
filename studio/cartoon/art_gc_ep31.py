"""Art for gc_ep31 "Why Do Stars Twinkle?" (Gizmo Explains, daily run Jan 1 2027, session_014CFVfZK2xm5sEcFdqQQAFM): no new place (the story uses
the night hill gnight of gc_ep10, space gspace of gc_ep02, Gizmo's lab, the work bench and the picture board); the props: a big bright star, a
steady planet, three small stars low over the hills, Pal's star map on a little easel, Gizmo's small rocket (art_gc_ep02.rocket_small), a glass of
water, and the board pictures (starlight crossing space and then the air; the wavy car over a hot road; a finger in a glass of water; warm and cool
layers of air bending the light; a star overhead and a star near the horizon; a pinpoint star and a planet's tiny disk).
Nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own (the engine tweens the id)."""
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, B1, B2
from art_gc_ep22 import at, ring
from art_gc_ep23 import PINK, PINKL, WATER, WLINE

STAR = "#fff3a6"; STARD = "#f2c230"; GLOW = "#fff8c8"; SPACE = "#0e1a4a"; AIRW = "#ffc48a"; AIRC = "#a9d8ff"; PLANET = "#ffcf8a"; PLANETD = "#d98a3a"
ROAD = "#6b7390"; CAR = "#ff6b6b"
FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"


def _star(r, fill=STAR, line=NAVY, w=9):
    pts = []
    import math
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .46
        pts.append(f"{rr * math.cos(a):.0f},{rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round"/>'


def _spark(r, op=1):
    """a soft four-point glint (no outline): how a twinkle looks"""
    return (f'<path d="M0 {-r} L{r * .14:.0f} {-r * .14:.0f} L{r} 0 L{r * .14:.0f} {r * .14:.0f} L0 {r} L{-r * .14:.0f} {r * .14:.0f} L{-r} 0 L{-r * .14:.0f} {-r * .14:.0f}Z"'
            f' fill="#fff" opacity="{op}"/>')


def bigstar(pid):
    """the brightest star in the sky, centred on (0, 0): -g its soft glow, -k a glint (the engine flickers -k and scales -g / the star for the twinkle)"""
    return (f'<g id="{pid}"><g id="{pid}-g"><circle r="120" fill="{GLOW}" opacity=".22"/><circle r="80" fill="{GLOW}" opacity=".35"/></g>'
            f'<g id="{pid}-k">{_spark(150, .85)}</g>{_star(58)}<circle cx="-14" cy="-14" r="9" fill="#fff" opacity=".9"/></g>')


def calmstar(pid):
    """the same star, seen from space: steady, no glow halo wobble (one id only)"""
    return f'<g id="{pid}"><circle r="90" fill="{GLOW}" opacity=".25"/>{_star(58)}<circle cx="-14" cy="-14" r="9" fill="#fff" opacity=".9"/></g>'


def planet(pid):
    """a planet: a small round disk with two soft bands and a steady glow, centred on (0, 0)"""
    return (f'<g id="{pid}"><circle r="70" fill="{GLOW}" opacity=".22"/><circle r="38" fill="{PLANET}" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-34 -10 Q0 -2 34 -10 M-32 12 Q0 20 32 12" stroke="{PLANETD}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-12" cy="-16" r="7" fill="#fff" opacity=".7"/></g>')


def lowstars(pid):
    """three small stars low over the far hills, in the night hill's own coordinates (prop at 0, 0): -a, -b, -c (the engine twinkles each)"""
    out = ""
    for k, (x, y, r) in enumerate(((300, 600, 22), (1280, 596, 20), (1620, 590, 24))):
        out += f'<g id="{pid}-{"abc"[k]}"><g transform="translate({x} {y})"><circle r="{r * 2.2:.0f}" fill="{GLOW}" opacity=".25"/>{_star(r, STAR, NAVY, 5)}</g></g>'
    return f'<g id="{pid}">{out}</g>'


def starmap(pid):
    """Pal's star map: a little wooden easel (feet at y 0) holding a sheet with a few dots drawn on it; -w a wobbly, scribbled star (opacity 0);
    -d a neat star drawn at last (opacity 0); -x a little cross-out over the scribble (opacity 0)"""
    legs = (f'<path d="M-120 0 L-60 -330 M120 0 L60 -330 M0 -330 L0 0" stroke="#8a5a32" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-130 -110 H130" stroke="#8a5a32" stroke-width="14" stroke-linecap="round"/>')
    sheet = (f'<rect x="-170" y="-520" width="340" height="300" rx="14" fill="#fffdf3" stroke="{NAVY}" stroke-width="10"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{B1}"/>' for x, y in ((-120, -470), (-60, -300), (110, -460), (130, -290)))
             + f'<path d="M-120 -470 L-60 -300 M110 -460 L130 -290" stroke="{B1}" stroke-width="4" stroke-dasharray="10 10"/>')
    wob = f'<g id="{pid}-w" opacity="0"><path d="M-10 -430 C20 -380 -60 -360 10 -340 C60 -330 -20 -300 30 -270 M-40 -380 C0 -400 30 -350 50 -390" stroke="#ff8fc8" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
    neat = f'<g id="{pid}-d" opacity="0">{at(10, -370, _star(54, "#ffe25a", NAVY, 7))}</g>'
    cross = f'<g id="{pid}-x" opacity="0"><path d="M-60 -420 L70 -290" stroke="#ff8fc8" stroke-width="6" stroke-linecap="round" opacity=".6"/></g>'
    return f'<g id="{pid}">{legs}{sheet}{wob}{cross}{neat}</g>'


def tumbler(pid):
    """a clear glass of plain water on the bench (bottom at y 0)"""
    return (f'<g id="{pid}"><path d="M-110 -300 L-90 -10 Q-86 0 -70 0 H70 Q86 0 90 -10 L110 -300Z" fill="#eaf6ff" fill-opacity=".55" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M-103 -200 L-90 -12 Q-86 -6 -70 -6 H70 Q86 -6 90 -12 L103 -200Z" fill="{WATER}"/>'
            f'<path d="M-103 -200 q34 -12 69 0 t69 0 t69 0" stroke="{WLINE}" stroke-width="6" fill="none"/>'
            f'<path d="M-70 -270 L-58 -40" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".6"/></g>')


# ================================================================== board pictures (drawn round (0, 0), bottom at y 0, about x -700..700, y -640..0)
def _eye(x, y, s=1.0):
    return at(x, y, f'<ellipse rx="70" ry="44" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle r="26" fill="{NAVY}"/><circle cx="-8" cy="-8" r="8" fill="#fff"/>', s)


def _zig(pts, col=STARD, w=16, dash=""):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" stroke="{NAVY}" stroke-width="{w + 10}" fill="none" stroke-linecap="round" stroke-linejoin="round"{da}/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"{da}/>')


def bd_travel(pid):
    """starlight's trip: dark space at the top with the star at the upper left; the blue band of Earth's air below (wavy lines: -a, opacity 0);
    an eye at the lower right. -l1 the light's straight path through space (opacity 0), -l2 its zig-zag path through the air to the eye (opacity 0)"""
    space = f'<rect x="-680" y="-640" width="1360" height="380" rx="30" fill="{SPACE}" stroke="{NAVY}" stroke-width="10"/>' + "".join(
        f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".7"/>' for x, y in ((-300, -600), (-100, -520), (200, -590), (420, -480), (600, -600), (-600, -330), (100, -320)))
    air = (f'<rect x="-680" y="-260" width="1360" height="220" rx="30" fill="{AIRC}" stroke="{NAVY}" stroke-width="10"/>'
           f'<g id="{pid}-a" opacity="0">' + "".join(f'<path d="M-640 {y} q80 -26 160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0" stroke="#fff" stroke-width="9" fill="none" opacity=".8"/>' for y in (-210, -150, -90)) + '</g>')
    ground = f'<rect x="-680" y="-40" width="1360" height="40" rx="14" fill="#3d7a5e" stroke="{NAVY}" stroke-width="8"/>'
    l1 = f'<g id="{pid}-l1" opacity="0">{_zig(((-470, -500), (-120, -262)))}</g>'
    l2 = f'<g id="{pid}-l2" opacity="0">{_zig(((-120, -262), (-40, -215), (-90, -165), (40, -120), (-10, -80), (330, -60)))}</g>'
    return f'<g id="{pid}">{space}{air}{ground}{l1}{l2}{at(-520, -540, _star(70))}{_eye(430, -100, .9)}</g>'


def bd_road(pid):
    """a hot, sunny road running far away, a little red car far off; -w shimmering wavy lines over the road (opacity 0); -c the car (the engine
    wobbles it)"""
    sky = f'<rect x="-680" y="-640" width="1360" height="420" rx="30" fill="#bfe6ff" stroke="{NAVY}" stroke-width="10"/>'
    sun = f'<circle cx="480" cy="-520" r="70" fill="{SUN}" stroke="{NAVY}" stroke-width="8"/>'
    land = f'<path d="M-680 -220 H680 V0 H-680Z" fill="#8fd17a" stroke="{NAVY}" stroke-width="10"/>'
    road = (f'<path d="M-60 -220 H60 L420 0 H-420Z" fill="{ROAD}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M0 -200 V-170 M0 -140 V-100 M0 -70 V-20" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
    car = (f'<g id="{pid}-c"><g transform="translate(0 -250)"><rect x="-70" y="-44" width="140" height="44" rx="14" fill="{CAR}" stroke="{NAVY}" stroke-width="8"/>'
           f'<path d="M-40 -44 L-24 -76 H30 L46 -44Z" fill="{CAR}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
           f'<rect x="-14" y="-68" width="30" height="20" fill="#d8f0ff"/><circle cx="-40" cy="2" r="16" fill="{NAVY}"/><circle cx="40" cy="2" r="16" fill="{NAVY}"/></g></g>')
    wav = f'<g id="{pid}-w" opacity="0">' + "".join(f'<path d="M{x} {y} q30 -16 60 0 t60 0 t60 0" stroke="#fff" stroke-width="8" fill="none" opacity=".85" stroke-linecap="round"/>'
                                                  for x, y in ((-200, -330), (40, -360), (-120, -400), (120, -300), (-260, -270))) + '</g>'
    return f'<g id="{pid}">{sky}{sun}{land}{road}{car}{wav}</g>'


def bd_finger(pid):
    """a finger dipped in a big glass of water (board): the finger above the water stays where it is; -u its part under the water drawn straight
    (what you might expect, opacity 1); -o the part under the water as it looks, shifted to the side, as if disconnected (opacity 0)"""
    glass = (f'<path d="M-260 -600 L-220 -30 Q-214 0 -180 0 H180 Q214 0 220 -30 L260 -600Z" fill="#eaf6ff" fill-opacity=".5" stroke="{NAVY}" stroke-width="12"/>'
             f'<path d="M-247 -400 L-220 -34 Q-214 -10 -180 -10 H180 Q214 -10 220 -34 L247 -400Z" fill="{WATER}" fill-opacity=".85"/>'
             f'<path d="M-247 -400 q41 -14 82 0 t82 0 t82 0 t82 0 t82 0 t82 0" stroke="{WLINE}" stroke-width="8" fill="none"/>')
    top = f'<path d="M-50 -760 V-400 H50 V-760" fill="{PINK}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
    under = lambda dx: (f'<path d="M{-50 + dx} -400 V-200 Q{-50 + dx} -150 {dx} -150 Q{50 + dx} -150 {50 + dx} -200 V-400Z" fill="{PINKL}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
                        f'<path d="M{-26 + dx} -196 Q{dx} -176 {26 + dx} -196" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return (f'<g id="{pid}">{glass}<g id="{pid}-u">{under(0)}</g><g id="{pid}-o" opacity="0">{under(70)}</g>{top}'
            f'<path d="M-260 -600 L-247 -400" stroke="{NAVY}" stroke-width="12"/></g>')


def bd_layers(pid):
    """the air, close up: four bands, warm (orange) and cool (blue) in turn (-L1..-L4: the engine slides them to and fro); the star at the top;
    -z the star's light zig-zagging down through them to the eye (opacity 0); -b two bits of light bent away to the side, missing the eye (opacity 0);
    -e the eye at the bottom"""
    bands = ""
    for k in range(4):
        y = -520 + k * 120
        col = AIRW if k % 2 == 0 else AIRC
        lab = "WARM" if k % 2 == 0 else "COOL"
        bands += (f'<g id="{pid}-L{k + 1}"><rect x="-760" y="{y}" width="1520" height="112" rx="40" fill="{col}" stroke="{NAVY}" stroke-width="8"/>'
                  f'<text x="{-560 if k % 2 == 0 else 560}" y="{y + 74}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="52" fill="{NAVY}" opacity=".7">{lab}</text></g>')
    z = f'<g id="{pid}-z" opacity="0">{_zig(((0, -560), (40, -470), (-30, -350), (50, -230), (-20, -110), (0, -60)))}</g>'
    b = f'<g id="{pid}-b" opacity="0">{_zig(((40, -470), (260, -330), (420, -250)), STARD, 12, "4 22")}{_zig(((-30, -350), (-260, -220), (-400, -160)), STARD, 12, "4 22")}</g>'
    return (f'<g id="{pid}"><rect x="-700" y="-640" width="1400" height="120" rx="30" fill="{SPACE}"/>{bands}{z}{b}'
            f'{at(0, -590, _star(56))}<g id="{pid}-e">{_eye(0, -20, .8)}</g></g>')


def bd_horizon(pid):
    """Pal on top of the round Earth, inside the blue shell of air: -u the light of a star right overhead, a short trip through the air
    (opacity 0); -h the light of a star near the horizon, a long trip through the air (opacity 0)"""
    shell = f'<path d="M-700 -40 A1000 1000 0 0 1 700 -40 V0 H-700Z" fill="{AIRC}" stroke="{NAVY}" stroke-width="10" transform="translate(0 -260) scale(1 .9)"/>'
    shell = (f'<rect x="-700" y="-640" width="1400" height="640" rx="30" fill="{SPACE}"/>'
             f'<ellipse cx="0" cy="620" rx="1060" ry="1000" fill="{AIRC}" stroke="{NAVY}" stroke-width="10"/>'
             f'<ellipse cx="0" cy="620" rx="820" ry="740" fill="#3d8de0" stroke="{NAVY}" stroke-width="10"/>'
             f'<path d="M-300 -60 C-200 -110 -60 -120 20 -100 C120 -90 200 -50 260 -40" fill="none" stroke="#62b85a" stroke-width="40" stroke-linecap="round"/>')
    pal_dot = f'<g transform="translate(0 -142)"><circle r="30" fill="{PINK}" stroke="{NAVY}" stroke-width="8"/><circle cx="-9" cy="-4" r="5" fill="{NAVY}"/><circle cx="9" cy="-4" r="5" fill="{NAVY}"/></g>'
    u = f'<g id="{pid}-u" opacity="0">{_zig(((0, -560), (0, -390), (14, -320), (-8, -250), (0, -180)))}</g>'
    h = f'<g id="{pid}-h" opacity="0">{_zig(((-640, -150), (-520, -150), (-440, -128), (-360, -160), (-280, -130), (-200, -162), (-120, -132), (-40, -150)))}</g>'
    return f'<g id="{pid}">{shell}{u}{h}{pal_dot}{at(0, -580, _star(44))}{at(-640, -150, _star(44))}</g>'


def bd_disk(pid):
    """a star and a planet side by side: -s the star, a tiny pinpoint with ONE zig-zag line of light; -p the planet, a small disk with many lines of
    light side by side (opacity 0 for each, the engine shows them in turn); -k the star's flicker glint (the engine flickers it)"""
    star = (f'<g id="{pid}-s" opacity="0"><g transform="translate(-360 0)">{at(0, -540, _star(34))}<g id="{pid}-k">{at(0, -540, _spark(90, .9))}</g>'
            f'{_zig(((0, -500), (30, -400), (-30, -300), (26, -200), (0, -80)), STARD, 12)}{_eye(0, -30, .6)}</g></g>')
    rays = "".join(_zig(((x, -480), (x + 28, -390), (x - 24, -300), (x + 22, -200), (x, -90)), STARD, 10) for x in (-60, -20, 20, 60))
    pl = (f'<g id="{pid}-p" opacity="0"><g transform="translate(360 0)">{rays}<circle cy="-540" r="80" fill="{PLANET}" stroke="{NAVY}" stroke-width="10"/>'
          f'<path d="M-72 -560 Q0 -546 72 -560 M-70 -520 Q0 -506 70 -520" stroke="{PLANETD}" stroke-width="9" fill="none"/>{_eye(0, -30, .6)}</g></g>')
    return f'<g id="{pid}"><rect x="-700" y="-640" width="1400" height="640" rx="30" fill="{SPACE}" opacity=".9"/>{star}{pl}</g>'
