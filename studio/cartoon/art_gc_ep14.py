"""Art for gc_ep14 "Where Does Light Come From?" (Gizmo Explains, daily run Dec 6 2026, session_014CFVfUir3JMEMr1VzbCr7T): no new place
(the lab, the bench, the park, the sunny yard and the shadow-show corner of gc_ep09, the night hill of gc_ep10) and the props: the Sun as a glowing
star with a halo; the Sun, a lamp and a firefly in a row (things that make their own light); sunlight travelling from the Sun to the Earth with a
little clock; a sunflower under the Sun; a desk lamp that switches on; a lamp beside a wooden block; a firefly whose tail end glows; a squid with
glowing spots; the Sun, the Moon and the Earth with sunlight bouncing off the Moon; a flashlight with straight light rays; a lamp, a ball and an
eye (light bounces off the ball, so we see it); fireflies blinking in the night; twinkling stars. Registered from here the way art_gc_ep13.py does:
nothing that exists changes. Props are drawn around (0, 0); a turning or moving part is drawn around its own (0, 0) inside a translate."""
import math
import art
from art import SUN, INK
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2, GREEN, warm_sun, sunflower
from art_gc_ep10 import moonface, _earth

LIGHT = "#fff3a6"; GLOW = "#fff7c2"; FLY = "#d8ff6a"; RED = "#e8475a"; WOOD = "#c98a4f"; WOODD = "#8a5630"; SQ = "#ff9db8"; SQD = "#d0507a"
FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"


def arrow(pid, x1, y1, x2, y2, col=ACC, w=18, op=1):
    """A fat arrow from (x1, y1) to (x2, y2) with a navy outline (as art_gc_ep13.arrow)."""
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 40 * math.cos(a), y2 - 40 * math.sin(a); s, c = math.sin(a), math.cos(a)
    return (f'<g id="{pid}" opacity="{op}"><path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{NAVY}" stroke-width="{w + 14}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2} L{hx - 36 * s:.0f} {hy + 36 * c:.0f} L{hx + 36 * s:.0f} {hy - 36 * c:.0f}Z" fill="{col}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>')


def ring(pid, r, op=0, col=ACC, w=14):
    """A cyan ring (the 'this one!' highlight), opacity op."""
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


# ================================================================== the Sun, a glowing star
def glowsun(pid):
    """The Sun with three soft halo rings around it (-halo, the engine pulses it), radius about 330 with the halo."""
    halo = "".join(f'<circle r="{r}" fill="{LIGHT}" opacity="{o}"/>' for r, o in ((330, .16), (280, .22), (235, .3)))
    return f'<g id="{pid}"><g id="{pid}-halo">{halo}</g>{warm_sun(pid + "-s")}</g>'


# ================================================================== things that make their own light, in a row
def _desklamp(pid, on=True):
    """A desk lamp, base at (0, 0), its shade at about (40, -250) shining down to the right; -glow the bulb and its light (opacity 1 if on)."""
    return (f'<g id="{pid}"><g id="{pid}-glow" opacity="{1 if on else 0}"><path d="M70 -205 L300 40 L-60 40 L10 -225Z" fill="{LIGHT}" opacity=".35"/>'
            f'<circle cx="45" cy="-200" r="46" fill="{GLOW}" opacity=".8"/></g>'
            f'<ellipse cx="0" cy="-10" rx="95" ry="24" fill="{B2}" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M0 -20 L-40 -150 L20 -250" stroke="{NAVY}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M0 -20 L-40 -150 L20 -250" stroke="{SILVER}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="-40" cy="-150" r="16" fill="{ACC}" stroke="{NAVY}" stroke-width="6"/>'
            f'<path d="M-30 -300 L80 -300 L120 -190 L-20 -230Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<ellipse cx="50" cy="-210" rx="62" ry="18" fill="{GLOW}" stroke="{NAVY}" stroke-width="6" transform="rotate(20 50 -210)"/></g>')


def desklamp(pid, on=False): return _desklamp(pid, on)


def _firefly(pid, glow=1):
    """A friendly firefly seen from the side, middle at (0, 0), about 300 wide, facing right: head with an eye and two feelers, a dark body,
    two wings (-wg, they flap around (0, -40)), and the tail end that glows (-glow: the bright end and its halo, opacity glow)."""
    return (f'<g id="{pid}"><g id="{pid}-glow" opacity="{glow}"><circle cx="-110" cy="20" r="110" fill="{FLY}" opacity=".28"/><circle cx="-110" cy="20" r="72" fill="{FLY}" opacity=".45"/></g>'
            f'<ellipse cx="-100" cy="20" rx="62" ry="48" fill="#f2ffb0" stroke="{NAVY}" stroke-width="8"/>'
            f'<ellipse cx="-20" cy="10" rx="74" ry="56" fill="#3c3a5a" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-30 60 l-14 46 M0 62 l0 48 M30 58 l14 46" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="80" cy="0" r="48" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/><circle cx="98" cy="-8" r="13" fill="{NAVY}"/><circle cx="102" cy="-12" r="4" fill="#fff"/>'
            f'<path d="M100 26 Q110 34 120 24" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M84 -44 Q100 -110 150 -120 M66 -46 Q60 -110 100 -140" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-wg"><ellipse cx="-30" cy="-70" rx="80" ry="38" fill="#e8f6ff" fill-opacity=".85" stroke="{NAVY}" stroke-width="6" transform="rotate(-24 -30 -70)"/>'
            f'<ellipse cx="10" cy="-76" rx="70" ry="32" fill="#ffffff" fill-opacity=".9" stroke="{NAVY}" stroke-width="6" transform="rotate(-8 10 -76)"/></g></g>')


def firefly(pid, glow=1): return _firefly(pid, glow)


def trio(pid):
    """The Sun (x -420), a desk lamp (x 0) and a firefly (x 420) in a row, about 1150 wide, on one line (y 150); -g0, -g1, -g2 cyan rings
    around each (opacity 0); the lamp is on."""
    return (f'<g id="{pid}"><path d="M-600 170 H600" stroke="{SILVER}" stroke-width="10" stroke-linecap="round" opacity=".6"/>'
            f'<g transform="translate(-420 0) scale(.56)">{glowsun(pid + "-sun")}</g>'
            f'<g transform="translate(-60 160) scale(.9)">{_desklamp(pid + "-lamp", True)}</g>'
            f'<g transform="translate(440 20) scale(.8)">{_firefly(pid + "-fly")}</g>'
            f'<g transform="translate(-420 0)">{ring(pid + "-g0", 200)}</g><g transform="translate(0 30)">{ring(pid + "-g1", 210)}</g>'
            f'<g transform="translate(420 20)">{ring(pid + "-g2", 190)}</g></g>')


# ================================================================== sunlight travels to the Earth
def sunbeam(pid):
    """The Sun (x -460) and the Earth (x 430, radius 130), about 1200 wide: a dashed path between them; -dot a bright light dot that the engine
    moves from the Sun to the Earth (drawn at the Sun's edge, x -300); -clock a little clock with its hand (-hand turns around (0 0)) above the
    path (opacity 0); -lit a pale glow on the Earth's side that faces the Sun (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-290 0 H290" stroke="{LIGHT}" stroke-width="10" stroke-dasharray="30 26" stroke-linecap="round" opacity=".8"/>'
            f'<g transform="translate(-460 0) scale(.62)">{warm_sun(pid + "-sun")}</g>'
            f'<g transform="translate(430 0)">{_earth(130)}<g id="{pid}-lit" opacity="0"><path d="M0 -130 A130 130 0 0 0 0 130Z" fill="{LIGHT}" opacity=".45"/></g></g>'
            f'<g id="{pid}-dot"><g transform="translate(-300 0)"><circle r="44" fill="{LIGHT}" opacity=".45"/><circle r="26" fill="#fff" stroke="{SUN}" stroke-width="8"/></g></g>'
            f'<g id="{pid}-clock" opacity="0"><g transform="translate(0 -230)"><circle r="92" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
            + "".join(f'<path d="M0 -74 V-60" stroke="{NAVY}" stroke-width="7" transform="rotate({k * 30})"/>' for k in range(12))
            + f'<g id="{pid}-hand"><path d="M0 0 V-62" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/></g><circle r="10" fill="{NAVY}"/></g></g></g>')


# ================================================================== a sunflower under the Sun
def sunplant(pid):
    """A sunflower (feet at (0, 230), about 460 tall) under a small Sun at the top left (-380, -230); -rays three sunbeams from the Sun to the
    leaves (opacity 0); -food little sparkles on the leaves (opacity 0)."""
    rays = "".join(f'<path d="M{-300} {-170 + d} L{x} {y}" stroke="{SUN}" stroke-width="12" stroke-linecap="round" opacity=".9"/>' for d, x, y in ((0, -80, 60), (30, 50, -20), (60, -40, 160)))
    spark = lambda x, y: f'<path d="M{x} {y - 26} L{x + 7} {y - 7} L{x + 26} {y} L{x + 7} {y + 7} L{x} {y + 26} L{x - 7} {y + 7} L{x - 26} {y} L{x - 7} {y - 7}Z" fill="#fff" stroke="{SUN}" stroke-width="4"/>'
    return (f'<g id="{pid}"><path d="M-260 236 Q0 210 260 236" stroke="#8a5a32" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(-380 -230) scale(.5)">{warm_sun(pid + "-sun")}</g><g id="{pid}-rays" opacity="0">{rays}</g>'
            f'<g transform="translate(0 230) scale(.88)">{sunflower(pid + "-sf", 480)}</g>'
            f'<g id="{pid}-food" opacity="0">{spark(-70, 70)}{spark(70, -10)}{spark(-20, 150)}</g></g>')


# ================================================================== a lamp and a wooden block
def lampblock(pid):
    """A desk lamp (left, base at (-260, 200), on) and a wooden block (right, x 280) on a table line (y 200), about 1000 wide; -g0 / -g1 cyan
    rings around each (opacity 0)."""
    return (f'<g id="{pid}"><path d="M-520 205 H540" stroke="{SILVER}" stroke-width="14" stroke-linecap="round"/>'
            f'<g transform="translate(-260 200)">{_desklamp(pid + "-lamp", True)}</g>'
            f'<g transform="translate(280 110)"><rect x="-90" y="-90" width="180" height="180" rx="12" fill="{WOOD}" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M-60 -50 Q0 -24 60 -54 M-64 10 Q0 36 64 4 M-60 60 Q0 84 60 56" stroke="{WOODD}" stroke-width="8" fill="none"/></g>'
            f'<g transform="translate(-230 50)">{ring(pid + "-g0", 210)}</g><g transform="translate(280 110)">{ring(pid + "-g1", 150)}</g></g>')


# ================================================================== a squid with glowing spots
def squid(pid):
    """A friendly squid, middle at (0, 0), about 460 tall, head up: a pointed mantle with two fins, big eyes, eight wavy arms; -glow cyan
    spots and their halos along the body and arms (opacity 1, the engine pulses them); -arms the arms (they wave)."""
    spots = [(-40, -150), (40, -120), (-10, -60), (50, -30), (-50, 10), (-70, 150), (0, 170), (70, 150)]
    glow = "".join(f'<circle cx="{x}" cy="{y}" r="34" fill="{ACC}" opacity=".35"/><circle cx="{x}" cy="{y}" r="15" fill="#e8ffff"/>' for x, y in spots)
    arms = "".join(f'<path d="M{x} 70 q{-18 + 6 * k} 50 0 100 q{18 - 6 * k} 50 {(-30 + 9 * k)} 90" stroke="{SQ}" stroke-width="26" fill="none" stroke-linecap="round"/>'
                   for k, x in enumerate((-70, -50, -30, -10, 10, 30, 50, 70)))
    return (f'<g id="{pid}"><g id="{pid}-arms">{arms}</g>'
            f'<path d="M0 -260 C80 -200 95 -60 85 60 Q0 90 -85 60 C-95 -60 -80 -200 0 -260Z" fill="{SQ}" stroke="{SQD}" stroke-width="10"/>'
            f'<path d="M-60 -200 L-150 -150 L-80 -120Z M60 -200 L150 -150 L80 -120Z" fill="{SQ}" stroke="{SQD}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="-34" cy="30" r="26" fill="#fff" stroke="{NAVY}" stroke-width="6"/><circle cx="34" cy="30" r="26" fill="#fff" stroke="{NAVY}" stroke-width="6"/>'
            f'<circle cx="-30" cy="34" r="12" fill="{NAVY}"/><circle cx="38" cy="34" r="12" fill="{NAVY}"/>'
            f'<g id="{pid}-glow">{glow}</g></g>')


# ================================================================== sunlight bounces off the Moon
def moonlight(pid):
    """The Sun (x -470), the full Moon (x 40, radius 120) and the Earth (x 450, radius 100) in a row, about 1200 wide; -r1 three sunbeams from
    the Sun to the Moon, -r2 three beams from the Moon to the Earth (opacity 0, the engine shows them one after the other); -no a cyan
    cross-out over a little lamp drawn on the Moon's side (opacity 0: 'no lamp inside')."""
    r1 = "".join(f'<path d="M-330 {y0} L-90 {y1}" stroke="{SUN}" stroke-width="12" stroke-linecap="round"/>' for y0, y1 in ((-60, -80), (0, 0), (60, 80)))
    r2 = "".join(f'<path d="M150 {y0} L340 {y1}" stroke="{LIGHT}" stroke-width="10" stroke-linecap="round" stroke-dasharray="26 16"/>' for y0, y1 in ((-50, -40), (0, 0), (50, 40)))
    return (f'<g id="{pid}"><g transform="translate(-470 0) scale(.55)">{warm_sun(pid + "-sun")}</g>'
            f'<g transform="translate(40 0)">{moonface(pid + "-moon", 4, 120, False)}</g><g transform="translate(450 0)">{_earth(100)}</g>'
            f'<g id="{pid}-r1" opacity="0">{r1}</g><g id="{pid}-r2" opacity="0">{r2}</g></g>')


def moonbig(pid):
    """The full Moon alone, radius 170, for the night sky."""
    return f'<g id="{pid}"><circle r="215" fill="{LIGHT}" opacity=".12"/>{moonface(pid + "-m", 4, 170, False)}</g>'


# ================================================================== a flashlight and its straight rays
def torch(pid):
    """A flashlight on the left (x -560 to -380) shining right: -rays five straight light rays from its glass (-380, 0) to x 520 (the engine
    grows them with scaleX from the glass) and a pale beam; -end five bright dots where the rays end (opacity 1)."""
    ends = [(520, y) for y in (-260, -130, 0, 130, 260)]
    rays = "".join(f'<path d="M-380 {round(y * .16)} L{x} {y}" stroke="{LIGHT}" stroke-width="12" stroke-linecap="round"/>' for x, y in ends)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{SUN}" stroke-width="5"/>' for x, y in ends)
    return (f'<g id="{pid}"><g id="{pid}-rays"><path d="M-380 -50 L520 -300 L520 300 L-380 50Z" fill="{LIGHT}" opacity=".16"/>{rays}<g id="{pid}-end">{dots}</g></g>'
            f'<rect x="-570" y="-40" width="150" height="80" rx="20" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-426 -46 L-380 -66 L-380 66 L-426 46Z" fill="{SILVER}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
            f'<ellipse cx="-380" cy="0" rx="12" ry="60" fill="{LIGHT}" stroke="{NAVY}" stroke-width="6"/><rect x="-525" y="-56" width="36" height="20" rx="6" fill="{NAVY}"/></g>')


# ================================================================== a lamp, a ball and an eye: light bounces off the ball, so we see it
def seeball(pid):
    """A desk lamp at the top left (base at (-420, -20)), a red ball on a table (x 0, y 150), a big friendly eye on the right (x 470, y -60),
    about 1150 wide; -r1 an arrow of light from the lamp to the ball, -r2 an arrow from the ball to the eye (opacity 0); -lamp the lamp's glow."""
    return (f'<g id="{pid}"><path d="M-560 236 H600" stroke="{SILVER}" stroke-width="14" stroke-linecap="round"/>'
            f'<g transform="translate(-440 -20) scale(.9)">{_desklamp(pid + "-lamp", True)}</g>'
            f'<g transform="translate(0 150)"><circle r="82" fill="{RED}" stroke="{NAVY}" stroke-width="10"/><path d="M-46 -34 Q-24 -62 10 -66" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".8"/></g>'
            f'<g transform="translate(470 -60)"><ellipse rx="120" ry="80" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="-20" r="48" fill="#4a8fe0" stroke="{NAVY}" stroke-width="7"/>'
            f'<circle cx="-20" r="22" fill="{NAVY}"/><circle cx="-6" cy="-14" r="9" fill="#fff"/>'
            f'<path d="M-110 -70 l-20 -26 M-50 -96 l-6 -30 M20 -98 l6 -30 M80 -80 l20 -26" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/></g>'
            + arrow(pid + "-r1", -340, -150, -80, 70, LIGHT, 18, 0) + arrow(pid + "-r2", 90, 110, 330, -10, LIGHT, 18, 0) + '</g>')


# ================================================================== the night: blinking fireflies, twinkling stars
def flies(pid):
    """Five small fireflies over the night grass, each in its own group -f0..-f4 (so they blink and drift one by one), about 1300 wide."""
    pts = [(-560, 40, .42), (-260, -120, .5), (40, 60, .46), (330, -150, .4), (580, 0, .48)]
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-f{k}" transform="translate({x} {y}) scale({s})">{_firefly(f"{pid}-x{k}")}</g>' for k, (x, y, s) in enumerate(pts)) + '</g>'


def twinkles(pid):
    """Twelve bright four-point stars over the night sky, about 1500 wide and 500 tall, in three groups -t0, -t1, -t2 (they twinkle in turn)."""
    star = lambda x, y, r: f'<path d="M{x} {y - r} Q{x + r * .18} {y - r * .18} {x + r} {y} Q{x + r * .18} {y + r * .18} {x} {y + r} Q{x - r * .18} {y + r * .18} {x - r} {y} Q{x - r * .18} {y - r * .18} {x} {y - r}Z" fill="#fff" stroke="{LIGHT}" stroke-width="4"/>'
    pts = [(-700, -180, 40), (-480, 60, 30), (-260, -220, 46), (-60, -40, 28), (160, -200, 38), (380, 40, 32), (600, -160, 44), (720, 80, 26),
           (-600, 200, 26), (-120, 180, 34), (300, 210, 28), (520, -260, 30)]
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-t{g}">' + "".join(star(x, y, r) for k, (x, y, r) in enumerate(pts) if k % 3 == g) + '</g>' for g in range(3)) + '</g>'
