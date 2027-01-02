"""Art for gc_ep07 "Why Does Ice Melt?" (Gizmo Explains, daily run Nov 29 2026, session_014CFVfVQAgNcv615ecFaKQm): two new places (gkitchen:
Gizmo's bright kitchen with a fridge and freezer, a counter and a sunny window; gsnow: a snowy yard on a cold, bright day with a little shed whose
roof has icicles) and the props (an ice cube that melts into a puddle, a tall glass and a round bowl of water, an ice cube tray that freezes, a
thermometer at 0 degrees, a field of tiny wiggling bits, icicles that drip, a snow pile that melts, a glass with a floating ice cube, a plate).
Registered from here the way art_gc_ep06.py does: nothing that exists changes. Props are drawn around (0, 0); things that stand have their
bottom on y = 0."""
import art, art2, kit
from art import INK, SUN
from art_gizmo import NAVY, SCREEN, CYAN, ACC, ORANGE, SILVER, STEEL, B1, B2, GREEN, _grad, _flower, warm_sun

ICE = "#c9efff"; ICE2 = "#a6e0fa"; ICE3 = "#85cdf0"; ICED = "#2f80c0"; WATER = "#7fd0f5"; WLINE = "#2f80c0"; SNOW = "#f6fbff"; SNOWD = "#c7d8ea"
RED = "#e8423f"


# ================================================================== places
def bg_gkitchen(p):
    """Gizmo's kitchen: a warm cream wall, a big sunny window on the left, a tall white fridge with its freezer on top (right), cupboards,
    a long counter in front (top at y 760) with tiles below."""
    far = (f'<rect x="-600" y="-900" width="3120" height="1900" fill="#fff3d6"/>'
           + "".join(f'<path d="M{x} -900 V760" stroke="#f0dfb6" stroke-width="6"/>' for x in range(-560, 2500, 140))
           + f'<rect x="-40" y="90" width="620" height="440" rx="20" fill="#bfe6ff" stroke="{SILVER}" stroke-width="26"/>'
           + f'<rect x="-40" y="90" width="620" height="440" rx="20" fill="none" stroke="{NAVY}" stroke-width="8"/>'
           + f'<path d="M270 90 V530 M-40 310 H580" stroke="{SILVER}" stroke-width="18"/>'
           + f'<circle cx="460" cy="190" r="52" fill="{SUN}"/><ellipse cx="120" cy="420" rx="110" ry="34" fill="#fff" opacity=".9"/>'
           + f'<path d="M-40 530 H580" stroke="{NAVY}" stroke-width="10"/>'
           + "".join(f'<rect x="{x}" y="60" width="200" height="220" rx="14" fill="#7fb0e8" stroke="{NAVY}" stroke-width="8"/><circle cx="{x + 170}" cy="240" r="10" fill="{NAVY}"/>' for x in (760, 980, 1200))
           # the fridge (right): freezer door on top, fridge door below
           + f'<g transform="translate(1720 0)"><rect x="-200" y="20" width="400" height="760" rx="30" fill="#f4f8ff" stroke="{NAVY}" stroke-width="10"/>'
           f'<path d="M-200 270 H200" stroke="{NAVY}" stroke-width="8"/><rect x="140" y="80" width="22" height="140" rx="10" fill="{STEEL}" stroke="{NAVY}" stroke-width="5"/>'
           f'<rect x="140" y="320" width="22" height="200" rx="10" fill="{STEEL}" stroke="{NAVY}" stroke-width="5"/>'
           f'<g transform="translate(-60 150)" opacity=".85">' + "".join(f'<path d="M0 0 L0 -40" stroke="{ICE3}" stroke-width="10" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 60)) + '</g></g>')
    mid = ""
    near = (f'<rect x="-600" y="760" width="3120" height="1300" fill="#e7c48f"/><rect x="-600" y="740" width="3120" height="50" rx="10" fill="#fdfaf2" stroke="{NAVY}" stroke-width="8"/>'
            + f'<rect x="-600" y="790" width="3120" height="18" fill="#c9a26d"/>'
            + "".join(f'<rect x="{x}" y="830" width="300" height="220" rx="16" fill="#efd3a6" stroke="#c9a26d" stroke-width="5"/><rect x="{x + 110}" y="860" width="80" height="14" rx="7" fill="{NAVY}"/>' for x in range(-560, 2500, 340)))
    return far, mid, near


def bg_gsnow(p):
    """A snowy yard on a bright, cold day: pale blue sky, white hills, snowy pine trees, a little red shed on the right whose roof edge is at
    y 440 (the icicles prop hangs there), deep snow in front (top about y 820)."""
    far = (_grad(f"{p}s", "#8cc4f2", "#e6f4ff") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>'
           + f'<ellipse cx="300" cy="160" rx="120" ry="36" fill="#fff"/><ellipse cx="380" cy="136" rx="80" ry="34" fill="#fff"/><ellipse cx="1000" cy="110" rx="110" ry="30" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 620 C-200 500 300 540 800 590 S1800 520 2520 580 V900 H-600Z" fill="#e8f2fc"/>')
    pine = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-16" y="-40" width="32" height="60" fill="#7a4d2b"/>'
                            f'<path d="M0 -360 L120 -140 L60 -140 L150 -20 L-150 -20 L-60 -140 L-120 -140Z" fill="#3f8f55"/>'
                            f'<path d="M0 -360 L50 -270 L-50 -270Z M-120 -140 L-60 -160 L60 -160 L120 -140 L60 -140 Z" fill="{SNOW}"/>'
                            f'<path d="M-150 -20 L-90 -40 L90 -40 L150 -20Z" fill="{SNOW}"/></g>')
    shed = (f'<g transform="translate(1600 0)"><rect x="-230" y="440" width="460" height="320" fill="#d2534a" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="-70" y="560" width="140" height="200" rx="10" fill="#8a3a33" stroke="{NAVY}" stroke-width="8"/><circle cx="40" cy="660" r="9" fill="{SUN}"/>'
            f'<rect x="-190" y="500" width="90" height="80" fill="#bfe6ff" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-290 450 L0 250 L290 450Z" fill="#8a5a32" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-300 452 L0 240 L300 452 L270 440 L0 270 L-270 440Z" fill="{SNOW}" stroke="{SNOWD}" stroke-width="6" stroke-linejoin="round"/></g>')
    mid = (pine(-300, 700, 1.0) + pine(100, 690, .75) + pine(2200, 700, .9) + shed
           + f'<path d="M-600 730 C200 700 900 720 1500 740 S2200 720 2520 730 V900 H-600Z" fill="{SNOW}"/>')
    near = (f'<rect x="-600" y="820" width="3120" height="1300" fill="{SNOW}"/>'
            + f'<path d="M-600 820 C200 790 1200 810 2520 830" stroke="{SNOWD}" stroke-width="8" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="14" fill="{SNOWD}" opacity=".6"/>' for x, y in ((-300, 980), (300, 1060), (900, 1000), (1500, 1080), (2100, 990))))
    return far, mid, near


art.BG.update({"gkitchen": bg_gkitchen, "gsnow": bg_gsnow})
art.PLACE.update({"gkitchen": "Gizmo's kitchen", "gsnow": "the snowy yard"})


# ================================================================== props
def _cube(s=1.0, extra=""):
    """An ice cube about 200 wide, bottom at y 0: a front face, a top and a right side in three icy blues, a white shine, dark blue outline."""
    k = lambda v: f"{v * s:.0f}"
    return (f'<g {extra}><path d="M{k(-100)} 0 L{k(-100)} {k(-180)} L{k(70)} {k(-180)} L{k(70)} 0Z" fill="{ICE}" stroke="{ICED}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{k(-100)} {k(-180)} L{k(-50)} {k(-225)} L{k(120)} {k(-225)} L{k(70)} {k(-180)}Z" fill="#e8f9ff" stroke="{ICED}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{k(70)} 0 L{k(70)} {k(-180)} L{k(120)} {k(-225)} L{k(120)} {k(-45)}Z" fill="{ICE2}" stroke="{ICED}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{k(-76)} {k(-150)} L{k(-76)} {k(-60)}" stroke="#fff" stroke-width="{k(16)}" stroke-linecap="round"/>'
            f'<path d="M{k(-46)} {k(-155)} L{k(-10)} {k(-155)}" stroke="#fff" stroke-width="{k(12)}" stroke-linecap="round" opacity=".8"/></g>')


def ice(pid):
    """An ice cube on the counter (bottom at y 0): -body is the cube (the engine shrinks it from its bottom), -pud a puddle of water under it
    (opacity 0, the engine fades it in and widens it), -drip three drops running down the cube (opacity 0)."""
    drips = "".join(f'<path d="M{x} {y} c7 11 10 16 10 21 a10 10 0 0 1 -20 0 c0 -5 3 -10 10 -21z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>' for x, y in ((-60, -110), (20, -70), (95, -120)))
    return (f'<g id="{pid}"><g id="{pid}-pud" opacity="0"><ellipse cx="10" cy="0" rx="230" ry="44" fill="{WATER}" stroke="{WLINE}" stroke-width="8"/>'
            f'<ellipse cx="-60" cy="-8" rx="70" ry="12" fill="#fff" opacity=".6"/></g>'
            f'<g id="{pid}-body">{_cube()}</g><g id="{pid}-drip" opacity="0">{drips}</g></g>')


def plate(pid):
    """A white plate seen from the side, its top at y 0 (an ice cube prop stands on it)."""
    return (f'<g id="{pid}"><ellipse cx="0" cy="6" rx="280" ry="46" fill="#ffffff" stroke="{NAVY}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="2" rx="200" ry="28" fill="#eef3fb"/></g>')


def glass(pid, water=True):
    """A tall glass, bottom at y 0, about 200 wide and 330 tall: -w is the water inside (its shape is the glass's shape)."""
    w = (f'<g id="{pid}-w"><path d="M-82 -200 L-74 -14 Q-72 -2 -60 -2 L60 -2 Q72 -2 74 -14 L82 -200Z" fill="{WATER}" opacity=".9"/>'
         f'<path d="M-82 -200 Q0 -188 82 -200" stroke="{WLINE}" stroke-width="6" fill="none"/></g>') if water else ""
    return (f'<g id="{pid}">{w}<path d="M-100 -330 L-86 -14 Q-84 6 -64 6 L64 6 Q84 6 86 -14 L100 -330" fill="#ffffff" fill-opacity=".25" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-70 -300 L-62 -60" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/></g>')


def bowl(pid):
    """A wide round bowl, bottom at y 0, about 420 wide: -w is the water inside (wide and low: the bowl's shape)."""
    return (f'<g id="{pid}"><g id="{pid}-w"><path d="M-196 -120 Q-180 -10 0 -6 Q180 -10 196 -120Z" fill="{WATER}" opacity=".9"/>'
            f'<path d="M-196 -120 Q0 -104 196 -120" stroke="{WLINE}" stroke-width="6" fill="none"/></g>'
            f'<path d="M-220 -180 Q-210 6 0 6 Q210 6 220 -180" fill="#ffffff" fill-opacity=".2" stroke="{NAVY}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="-180" rx="220" ry="26" fill="none" stroke="{NAVY}" stroke-width="8"/></g>')


def glass_ice(pid):
    """A glass of water with an ice cube floating at the top (-cube bobs; the cube pokes out of the water)."""
    return (f'<g id="{pid}"><path d="M-82 -230 L-74 -14 Q-72 -2 -60 -2 L60 -2 Q72 -2 74 -14 L82 -230Z" fill="{WATER}" opacity=".9"/>'
            f'<g id="{pid}-cube"><g transform="translate(-6 -200)">{_cube(.42)}</g></g>'
            f'<path d="M-82 -230 Q0 -218 82 -230" stroke="{WLINE}" stroke-width="6" fill="none"/>'
            f'<path d="M-100 -330 L-86 -14 Q-84 6 -64 6 L64 6 Q84 6 86 -14 L100 -330" fill="#ffffff" fill-opacity=".2" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-70 -300 L-62 -60" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/></g>')


def tray(pid):
    """An ice cube tray (2 x 4 pockets seen from above at a slant), its middle at (0, 0), about 520 wide: -w water in every pocket, -ice ice
    cubes in every pocket (opacity 0)."""
    cells = [(-195 + 130 * i, -45 + 90 * j) for j in range(2) for i in range(4)]
    w = "".join(f'<rect x="{x - 52}" y="{y - 34}" width="104" height="68" rx="14" fill="{WATER}"/>' for x, y in cells)
    ic = "".join(f'<rect x="{x - 50}" y="{y - 32}" width="100" height="64" rx="12" fill="{ICE}" stroke="{ICED}" stroke-width="5"/><path d="M{x - 30} {y - 16} h30" stroke="#fff" stroke-width="9" stroke-linecap="round"/>' for x, y in cells)
    pk = "".join(f'<rect x="{x - 56}" y="{y - 38}" width="112" height="76" rx="16" fill="#e6f1fb" stroke="{NAVY}" stroke-width="6"/>' for x, y in cells)
    return (f'<g id="{pid}"><rect x="-280" y="-120" width="560" height="240" rx="30" fill="#5fb0f0" stroke="{NAVY}" stroke-width="9"/>{pk}'
            f'<g id="{pid}-w">{w}</g><g id="{pid}-ice" opacity="0">{ic}</g></g>')


def freezer(pid):
    """An open freezer seen from the front (cold blue inside, frost on the walls, a shelf), its middle at (0, 0), about 700 wide and 500 tall:
    -cold (little snowflake marks drifting, opacity 0)."""
    flake = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 0 L0 -26" stroke="#fff" stroke-width="7" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 60)) + '</g>'
    return (f'<g id="{pid}"><rect x="-350" y="-250" width="700" height="500" rx="30" fill="#f4f8ff" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="-300" y="-205" width="600" height="410" rx="18" fill="#9fd6f7"/>'
            f'<path d="M-300 -150 q60 20 120 0 t120 0 t120 0 t120 0 t120 0" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'
            f'<rect x="-300" y="120" width="600" height="16" fill="#e6f1fb" stroke="{NAVY}" stroke-width="5"/>'
            f'<g id="{pid}-cold" opacity="0">{flake(-220, -60, 1)}{flake(210, -80, .9)}{flake(-120, 60, .7)}{flake(150, 50, .8)}{flake(20, -120, .6)}</g></g>')


def thermo(pid):
    """A thermometer, bottom bulb at (0, 0), about 560 tall: a white tube with a red line (-red, the engine raises it from the bulb with scaleY)
    and a mark at the middle labelled 0°C and 32°F (-mark, opacity 0)."""
    return (f'<g id="{pid}"><rect x="-46" y="-560" width="92" height="560" rx="46" fill="#ffffff" stroke="{NAVY}" stroke-width="10"/>'
            + "".join(f'<path d="M-46 {y} h26" stroke="{NAVY}" stroke-width="6"/>' for y in range(-500, -80, 60))
            + f'<g id="{pid}-red"><rect x="-18" y="-300" width="36" height="300" rx="18" fill="{RED}"/></g>'
            f'<circle cx="0" cy="0" r="70" fill="{RED}" stroke="{NAVY}" stroke-width="10"/><circle cx="-22" cy="-20" r="14" fill="#fff" opacity=".7"/>'
            f'<g id="{pid}-mark" opacity="0"><path d="M-80 -300 H80" stroke="{ACC}" stroke-width="12" stroke-linecap="round"/>'
            f'<rect x="96" y="-350" width="250" height="100" rx="22" fill="{NAVY}"/>'
            f'<text x="221" y="-283" font-family="Fredoka, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="58" fill="#fff" text-anchor="middle">0°C</text>'
            f'<rect x="-346" y="-350" width="250" height="100" rx="22" fill="{NAVY}"/>'
            f'<text x="-221" y="-283" font-family="Fredoka, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="58" fill="#fff" text-anchor="middle">32°F</text></g></g>')


def bits(pid, loose=False):
    """Tiny bits of ice seen very, very big: 5 x 4 small round blue bits in neat rows inside a frame (-d0 ... -d19, the engine wiggles them).
    Middle at (0, 0), about 560 wide."""
    out = ""
    for j in range(4):
        for i in range(5):
            x, y = -200 + 100 * i, -150 + 100 * j
            out += f'<g id="{pid}-d{j * 5 + i}"><circle cx="{x}" cy="{y}" r="36" fill="{ICE2}" stroke="{ICED}" stroke-width="7"/><circle cx="{x - 12}" cy="{y - 12}" r="9" fill="#fff" opacity=".8"/></g>'
    return f'<g id="{pid}"><rect x="-280" y="-230" width="560" height="460" rx="40" fill="#ffffff" fill-opacity=".14" stroke="{ACC}" stroke-width="10" stroke-dasharray="26 18"/>{out}</g>'


def icicles(pid):
    """Icicles hanging from the shed's roof edge (the edge is y 0, from x -270 to 270): -i0 ... -i5 the icicles (each shrinks from its top),
    -drip drops falling from their tips (opacity 0)."""
    xs = (-230, -140, -50, 40, 130, 220); ls = (150, 210, 120, 230, 170, 140)
    ic = "".join(f'<g id="{pid}-i{k}"><path d="M{x - 26} 0 L{x + 26} 0 L{x} {l}Z" fill="{ICE}" stroke="{ICED}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M{x - 10} 12 L{x - 2} {l * .6:.0f}" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>' for k, (x, l) in enumerate(zip(xs, ls)))
    dr = "".join(f'<path d="M{x} {l + 30} c8 13 11 19 11 25 a11 11 0 0 1 -22 0 c0 -6 3 -12 11 -25z" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>' for x, l in zip(xs, ls))
    return f'<g id="{pid}">{ic}<g id="{pid}-drip" opacity="0">{dr}</g></g>'


def snowpile(pid):
    """A round pile of snow, bottom at y 0, about 520 wide: -body (shrinks from its bottom), -pud the water it leaves (opacity 0)."""
    return (f'<g id="{pid}"><g id="{pid}-pud" opacity="0"><ellipse cx="0" cy="0" rx="300" ry="50" fill="{WATER}" stroke="{WLINE}" stroke-width="8"/>'
            f'<ellipse cx="-80" cy="-8" rx="90" ry="14" fill="#fff" opacity=".6"/></g>'
            f'<g id="{pid}-body"><path d="M-250 0 C-260 -120 -160 -230 -40 -240 C80 -260 230 -160 250 0Z" fill="{SNOW}" stroke="{SNOWD}" stroke-width="9"/>'
            f'<path d="M-150 -120 q30 -50 80 -60 M60 -190 q50 0 80 40" stroke="{SNOWD}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#dbe8f6"/>' for x, y in ((-100, -60), (20, -110), (130, -60), (-30, -170), (170, -120))) + '</g></g>')


def bigflake(pid):
    """A big snowflake made of ice crystals (six arms with branches), middle at (0, 0), about 360 wide."""
    arm = '<path d="M0 0 V-170 M0 -100 l-44 -44 M0 -100 l44 -44 M0 -50 l-30 -30 M0 -50 l30 -30 M0 -150 l-20 -20 M0 -150 l20 -20" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{pid}">' + "".join(f'<g transform="rotate({a})"><g stroke="{ICED}" stroke-width="30">{arm}</g><g stroke="#ffffff" stroke-width="16">{arm}</g></g>' for a in range(0, 360, 60))
            + f'<circle r="34" fill="#fff" stroke="{ICED}" stroke-width="8"/></g>')


def cup_pour(pid):
    """A small jug tipped to the right to pour: -s the stream of water (opacity 0), from the spout near (190, -110) down to (240, 70)."""
    return (f'<g id="{pid}"><g transform="rotate(35)"><path d="M-90 -200 L-80 0 L80 0 L90 -200Z" fill="#ffffff" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M90 -200 L120 -220" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M-80 -120 L-78 -10 L78 -10 L82 -120Z" fill="{WATER}" opacity=".9"/>'
            f'<path d="M-90 -150 q-60 0 -60 60 q0 50 60 50" stroke="{NAVY}" stroke-width="12" fill="none"/></g>'
            f'<g id="{pid}-s" opacity="0"><path d="M190 -110 Q236 -70 240 70" stroke="{WATER}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="M190 -110 Q236 -70 240 70" stroke="{WLINE}" stroke-width="4" fill="none" opacity=".6"/></g></g>')
