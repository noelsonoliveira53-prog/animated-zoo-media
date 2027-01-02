"""Art for gc_ep09 "Where Do Shadows Come From?" (Gizmo Explains, daily run Dec 1 2026, session_014CFVfYTK28L21m6s6BBdFA): two new places (gyard:
a sunny yard with a fence and no sun in the backdrop, so the Sun is a prop that can sit low or high; gshow: Gizmo's shadow-show corner, a dim room
with a little table for a lamp on the left and a big white screen on the right) and the props (Gizmo's shadow lying on the ground, Gizmo's
shadow standing on the screen with a waving arm, a lamp with its beam, a flashlight-ball-wall picture with straight light rays in six versions,
a block and a glass side by side with their shadows, a tree with the Sun low, high and low again and its three shadows, a spinning Earth,
a hand-shadow bird). Registered from here the way art_gc_ep08.py does: nothing that exists changes. Props are drawn around (0, 0)."""
import math
import art, art2, kit
from art import INK, SUN
from art_gizmo import NAVY, SCREEN, CYAN, ACC, ORANGE, SILVER, STEEL, B1, B2, GREEN, _grad, _flower, warm_sun

SH = "#141c3e"           # shadow colour on a lit wall
GSH = "#1b2a3a"          # shadow colour on grass
WOOD = "#c98a4f"; WOODD = "#8a5630"; RED = "#e8475a"; PINK = "#ff7ab8"; LIGHT = "#fff3a6"
FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"


# ================================================================== places
def bg_gyard(p):
    """A sunny yard: blue sky to y 1100 (no sun drawn: the Sun is a prop), soft clouds, far hills, a white fence, grass from y 800."""
    far = (_grad(f"{p}s", "#6fb6f2", "#dff1ff") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>'
           + f'<ellipse cx="1180" cy="150" rx="130" ry="38" fill="#fff"/><ellipse cx="1270" cy="124" rx="80" ry="34" fill="#fff"/><ellipse cx="1750" cy="230" rx="100" ry="30" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 640 C-100 560 400 600 900 620 S1800 570 2520 630 V900 H-600Z" fill="#9fd88a"/>')
    fence = "".join(f'<path d="M{x} 790 V640 l22 -26 l22 26 V790Z" fill="#fff" stroke="#9aa6c0" stroke-width="5"/>' for x in range(-600, 2520, 70))
    mid = (f'<path d="M-600 700 C200 670 900 690 1500 680 S2200 690 2520 690 V900 H-600Z" fill="#7cc46a"/>' + fence
           + f'<rect x="-600" y="680" width="3120" height="18" fill="#fff" stroke="#9aa6c0" stroke-width="5"/><rect x="-600" y="740" width="3120" height="18" fill="#fff" stroke="#9aa6c0" stroke-width="5"/>'
           + _flower(-200, 800, .8, "#ff7aa2") + _flower(1700, 800, .75, SUN) + _flower(2100, 805, .8, "#b98cff"))
    near = (f'<rect x="-600" y="800" width="3120" height="1300" fill="#63b257"/>'
            + f'<path d="M-600 800 C200 790 1200 800 2520 810" stroke="#4f9a45" stroke-width="8" fill="none"/>'
            + "".join(f'<path d="M{x} {y} q8 -26 16 0 M{x + 20} {y} q8 -30 16 0" stroke="#4f9a45" stroke-width="6" fill="none"/>' for x, y in ((-300, 1060), (120, 1080), (1500, 1070), (2100, 1050))))
    return far, mid, near


def bg_gshow(p):
    """Gizmo's shadow-show corner: a dim blue room, room on the left for a small lamp on the floor (a prop), a big white
    screen on the right (x 980-1860, y 90-770) on two legs, a dark wooden floor from y 820."""
    far = (_grad(f"{p}g", "#1a2a6a", "#2c3f8f") + f'<rect x="-600" y="-900" width="3120" height="1900" fill="url(#{p}g)"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".35"/>' for x, y in ((-300, 120), (80, 60), (420, 180), (760, 90), (2100, 140), (2350, 60)))
           + f'<rect x="980" y="90" width="880" height="680" rx="16" fill="#e9e4d4" stroke="{SILVER}" stroke-width="22"/>'
           + f'<rect x="980" y="90" width="880" height="680" rx="16" fill="none" stroke="{NAVY}" stroke-width="8"/>'
           + f'<path d="M1060 770 V830 M1780 770 V830" stroke="{SILVER}" stroke-width="20" stroke-linecap="round"/>')
    mid = ""
    near = (f'<rect x="-600" y="820" width="3120" height="1300" fill="#5a3b2a"/>'
            + "".join(f'<path d="M-600 {y} H2520" stroke="#3f281c" stroke-width="5" opacity=".6"/>' for y in (880, 960, 1060, 1180))
            + f'<path d="M-600 820 H2520" stroke="{NAVY}" stroke-width="8"/>')
    return far, mid, near


art.BG.update({"gyard": bg_gyard, "gshow": bg_gshow})
art.PLACE.update({"gyard": "the sunny yard", "gshow": "Gizmo's shadow-show corner"})


# ================================================================== Gizmo's shadow
def _gz_sil(pid, col):
    """Gizmo's outline filled with one colour, in the rig's inner units (feet at y 370): head, ears, antenna, body, base, jets, and the two
    arms as groups -al / -ar (shoulders at (-120 120) / (120 120), as the rig: the same keyframes wave them)."""
    arm = lambda s, aid: (f'<g id="{pid}-{aid}"><path d="M{120 * s} 120 C{190 * s} 130 {220 * s} 175 {240 * s} 215" stroke="{col}" stroke-width="34" fill="none" stroke-linecap="round"/>'
                          f'<circle cx="{244 * s}" cy="225" r="38" fill="{col}"/></g>')
    return (f'<g fill="{col}">' + arm(-1, "al") + arm(1, "ar")
            + '<path d="M-55 300 l18 70 l18 -70z M37 300 l18 70 l18 -70z"/><ellipse cx="0" cy="285" rx="152" ry="40"/>'
            '<path d="M-124 66 h248 l-24 220 h-200z"/>'
            '<rect x="-209" y="-124" width="48" height="128" rx="16"/><rect x="161" y="-124" width="48" height="128" rx="16"/>'
            '<rect x="-154" y="-199" width="308" height="42" rx="14"/><rect x="-181" y="-176" width="362" height="262" rx="38"/>'
            '<rect x="-12" y="-234" width="24" height="70"/><circle cx="0" cy="-245" r="35"/></g>')


def gzshadow(pid, k=1.5, side=1):
    """Gizmo's shadow lying on the ground from his feet (0, 0) to the right (side=1) or to the left (side=-1), k times his height long at
    scale 1. -sh is the shadow: the engine shortens it with scaleX around (0 0) (negative: it swings to the other side)."""
    return (f'<g id="{pid}"><g id="{pid}-sh"><g opacity=".38" transform="scale({side} 1)"><g transform="matrix(0 0.42 {-k} 0 0 0)">'
            f'<g transform="translate(0 -370)">{_gz_sil(pid + "x", GSH)}</g></g></g></g></g>')


def gzwall(pid):
    """Gizmo's shadow standing up on the screen (feet at (0, 0)), his arms -al / -ar as in the rig (WAVE's keyframes wave -ar)."""
    return f'<g id="{pid}" opacity=".9"><g transform="translate(0 -370)">{_gz_sil(pid, SH)}</g></g>'


# ================================================================== lamp, flashlight pictures
def lamp(pid):
    """A small lamp standing on the floor (base at y 0), its light at (125, -180) facing right; -beam the pale light from its head to the screen
    (drawn for the lamp at (420, 905) and the screen at x 980-1860: the beam reaches the screen's left edge from y 100 to 790, the lit oval sits
    at (1420, 430))."""
    return (f'<g id="{pid}"><g id="{pid}-beam"><path d="M125 -215 L580 -805 L580 -115 L125 -145Z" fill="{LIGHT}" opacity=".22"/>'
            f'<ellipse cx="1000" cy="-475" rx="400" ry="320" fill="{LIGHT}" opacity=".55"/></g>'
            f'<ellipse cx="0" cy="-8" rx="70" ry="18" fill="{ORANGE}" stroke="{NAVY}" stroke-width="7"/>'
            f'<path d="M0 -16 L-20 -90 L50 -160" stroke="{NAVY}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M0 -16 L-20 -90 L50 -160" stroke="{SILVER}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M30 -230 L120 -230 L130 -130 L40 -160Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
            f'<ellipse cx="125" cy="-180" rx="14" ry="52" fill="{LIGHT}" stroke="{NAVY}" stroke-width="6"/></g>')


def _star(r=80):
    pts = " ".join(f"{(r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5):.0f},{-(r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5):.0f}" for i in range(10))
    return f'<polygon points="{pts}"/>'


def _bunny():
    return ('<circle cx="0" cy="30" r="58"/><ellipse cx="-28" cy="-60" rx="20" ry="58" transform="rotate(-10 -28 -60)"/>'
            '<ellipse cx="28" cy="-60" rx="20" ry="58" transform="rotate(10 28 -60)"/>')


SHAPES = {"ball": '<circle r="72"/>', "star": _star(84), "bunny": _bunny(), "wood": '<rect x="-62" y="-84" width="124" height="168" rx="8"/>',
          "glass": '<path d="M-58 -84 H58 L46 84 H-46Z"/>', "tint": '<path d="M-22 -96 H22 V-66 Q58 -50 58 -10 V84 H-58 V-10 Q-58 -50 -22 -66Z"/>'}


def torchwall(pid, kind="ball", shadow=False, cover=False):
    """The flashlight picture, middle at (0, 0), about 1150 wide: a flashlight on the left (x -560 to -380), its pale beam and five straight
    light rays (-rays) going right to a wall panel on the right (x 300-560, drawn a little turned); a thing in the middle (-obj): a ball, a star,
    a toy bunny, a wooden block, a clear glass or a pink see-through bottle. A thing that light cannot pass stops the three middle rays; the
    clear glass lets them all through, the pink bottle lets them through pink. -shad its shadow on the wall (dark; very faint for the glass;
    faint pink for the bottle), opacity 1 if shadow else 0. -cover a card with a '?' over the thing (opacity 1 if cover)."""
    opaque = kind in ("ball", "star", "bunny", "wood")
    beam = f'<path d="M-380 -56 L300 -290 L300 300 L-380 56Z" fill="{LIGHT}" opacity=".18"/>'
    rays = ""
    for k, yw in enumerate((-230, -115, 0, 115, 230)):
        y0 = -40 + 20 * k; blocked = opaque and k in (1, 2, 3)
        xe = -70 if blocked else 300; ye = y0 + (yw - y0) * (xe + 380) / 680
        col = (PINK if kind == "tint" and k in (1, 2, 3) and not blocked else LIGHT)
        rays += f'<path d="M-380 {y0} L{xe} {ye:.0f}" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
        if blocked: rays += f'<circle cx="{xe}" cy="{ye:.0f}" r="10" fill="{LIGHT}"/>'
    torch = (f'<rect x="-570" y="-36" width="140" height="72" rx="18" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/>'
             f'<path d="M-432 -42 L-380 -62 L-380 62 L-432 42Z" fill="{SILVER}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
             f'<ellipse cx="-380" cy="0" rx="12" ry="56" fill="{LIGHT}" stroke="{NAVY}" stroke-width="6"/><rect x="-520" y="-50" width="34" height="18" rx="6" fill="{NAVY}"/>')
    wall = (f'<path d="M300 -290 L560 -240 L560 250 L300 300Z" fill="#f4f0e2" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M300 -290 L560 -240 L560 250 L300 300Z" fill="{LIGHT}" opacity=".45"/>')
    if kind == "ball": obj = f'<circle r="72" fill="{RED}" stroke="{NAVY}" stroke-width="9"/><path d="M-40 -30 Q-20 -55 10 -58" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>'
    elif kind == "star": obj = f'<g fill="{SUN}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round">{_star(84)}</g>'
    elif kind == "bunny": obj = (f'<g fill="#fff" stroke="{NAVY}" stroke-width="8">{_bunny()}</g><ellipse cx="-28" cy="-60" rx="8" ry="36" fill="#ffb3c9" transform="rotate(-10 -28 -60)"/>'
                                 f'<ellipse cx="28" cy="-60" rx="8" ry="36" fill="#ffb3c9" transform="rotate(10 28 -60)"/><circle cx="-20" cy="22" r="8" fill="{NAVY}"/><circle cx="20" cy="22" r="8" fill="{NAVY}"/><circle cx="0" cy="42" r="8" fill="#ff8fb1"/>')
    elif kind == "wood": obj = (f'<rect x="-62" y="-84" width="124" height="168" rx="8" fill="{WOOD}" stroke="{NAVY}" stroke-width="9"/>'
                                f'<path d="M-40 -60 Q0 -40 40 -62 M-44 0 Q0 20 44 -4 M-40 50 Q0 70 40 46" stroke="{WOODD}" stroke-width="7" fill="none"/>')
    elif kind == "glass": obj = (f'<path d="M-58 -84 H58 L46 84 H-46Z" fill="#dff8ff" fill-opacity=".25" stroke="{ACC}" stroke-width="9" stroke-linejoin="round"/>'
                                 f'<path d="M-34 -60 L-28 50" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>')
    else: obj = (f'<path d="M-22 -96 H22 V-66 Q58 -50 58 -10 V84 H-58 V-10 Q-58 -50 -22 -66Z" fill="{PINK}" fill-opacity=".45" stroke="#d6408a" stroke-width="9" stroke-linejoin="round"/>'
                 f'<path d="M-34 -10 L-30 60" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>')
    scol, sop = {"glass": ("#9aa6c0", .22), "tint": (PINK, .5)}.get(kind, (SH, .92))
    shad = (f'<g id="{pid}-shad" opacity="{1 if shadow else 0}"><g transform="translate(430 4) skewY(11) scale(1.55)" fill="{scol}" opacity="{sop}">{SHAPES[kind]}</g></g>')
    cov = (f'<g id="{pid}-cover" opacity="{1 if cover else 0}"><rect x="-110" y="-120" width="220" height="240" rx="30" fill="{ACC}" stroke="{NAVY}" stroke-width="9"/>'
           f'<text x="0" y="62" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="190" fill="{NAVY}">?</text></g>')
    return (f'<g id="{pid}">{beam}{wall}{shad}<g id="{pid}-rays">{rays}</g>{torch}<g id="{pid}-obj">{obj}</g>{cov}</g>')


def tw(kind, shadow=False, cover=False): return lambda p: torchwall(p, kind, shadow, cover)


def pair(pid):
    """A wooden block (left, x -250) and a clear glass (right, x 250) standing on a table line (y 120), about 1000 wide, the Sun small at the
    top left; -sb the block's dark shadow and -sg the glass's very faint shadow on the table to the right of each (opacity 0)."""
    flat = lambda shape, x, col, op: (f'<g transform="translate({x} 120)" opacity="{op}"><g transform="matrix(1 0 -1.1 .32 0 0)" fill="{col}">'
                                      f'<g transform="translate(0 -84)">{shape}</g></g></g>')
    return (f'<g id="{pid}"><path d="M-520 120 H560" stroke="{SILVER}" stroke-width="14" stroke-linecap="round"/>'
            f'<g transform="translate(-470 -150) scale(.34)">{warm_sun(pid + "-sun")}</g>'
            f'<g id="{pid}-sb" opacity="0">{flat(SHAPES["wood"], -250, SH, .85)}</g><g id="{pid}-sg" opacity="0">{flat(SHAPES["glass"], 250, "#c9d3e6", .35)}</g>'
            f'<g transform="translate(-250 36)"><rect x="-62" y="-84" width="124" height="168" rx="8" fill="{WOOD}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-40 -60 Q0 -40 40 -62 M-44 0 Q0 20 44 -4 M-40 50 Q0 70 40 46" stroke="{WOODD}" stroke-width="7" fill="none"/></g>'
            f'<g transform="translate(250 36)"><path d="M-58 -84 H58 L46 84 H-46Z" fill="#dff8ff" fill-opacity=".25" stroke="{ACC}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-34 -60 L-28 50" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/></g></g>')


def _tree_sil(col):
    return f'<g fill="{col}"><rect x="-24" y="-170" width="48" height="172"/><circle cx="0" cy="-250" r="100"/><circle cx="-70" cy="-200" r="62"/><circle cx="70" cy="-205" r="66"/></g>'


def sunday(pid):
    """The Sun and a tree, middle at (0, 0), about 1050 wide: the ground line at y 120, the tree on it at x 0 (about 350 tall); the Sun in three
    places (opacity 0): -s0 low on the left, -s1 high in the middle, -s2 low on the right; the tree's shadow on the ground (opacity 0): -h0 long
    to the right, -h1 short, -h2 long to the left."""
    tree = (f'<g transform="translate(0 150)"><rect x="-24" y="-170" width="48" height="172" rx="10" fill="#8a5a32"/>'
            f'<circle cx="0" cy="-250" r="100" fill="#4fae4a"/><circle cx="-70" cy="-200" r="62" fill="#5fbf5a"/><circle cx="70" cy="-205" r="66" fill="#57b552"/></g>')
    flat = lambda k, side: (f'<g transform="translate(0 150) scale({side} 1)" opacity=".7"><g transform="matrix(0 0.3 {-k} 0 0 0)">{_tree_sil(SH)}</g></g>')
    sun = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})">{warm_sun(pid + f"-u{x}")}</g>'
    return (f'<g id="{pid}"><rect x="-560" y="100" width="1120" height="110" rx="40" fill="#7cc46a" stroke="{NAVY}" stroke-width="7"/>'
            f'<g id="{pid}-h0" opacity="0">{flat(1.4, 1)}</g><g id="{pid}-h1" opacity="0">{flat(.35, 1)}</g><g id="{pid}-h2" opacity="0">{flat(1.4, -1)}</g>'
            f'{tree}<g id="{pid}-s0" opacity="0">{sun(-470, 40, .42)}</g><g id="{pid}-s1" opacity="0">{sun(0, -310, .4)}</g><g id="{pid}-s2" opacity="0">{sun(470, 40, .42)}</g></g>')


def earth(pid):
    """The Earth seen from space, middle at (0, 0), radius 220: blue sea, green land (-land, drawn twice side by side: the engine slides it left
    by 440 again and again, so the Earth turns), a curved arrow around it."""
    land = "".join(f'<g transform="translate({dx} 0)"><path d="M-160 -120 q60 -50 120 -10 q40 40 0 90 q-60 40 -110 0 q-30 -40 -10 -80Z" fill="#62b85a"/>'
                   f'<path d="M40 40 q50 -30 100 10 q30 50 -20 90 q-60 20 -80 -20Z" fill="#62b85a"/><path d="M60 -160 q40 -10 60 20 q-10 30 -50 20Z" fill="#62b85a"/></g>' for dx in (0, 440, 880))
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="220"/></clipPath></defs><circle r="220" fill="#3b8fe0" stroke="{NAVY}" stroke-width="10"/>'
            f'<g clip-path="url(#{pid}-c)"><g id="{pid}-land" transform="translate(-440 0)">{land}</g></g>'
            f'<circle r="220" fill="none" stroke="{NAVY}" stroke-width="10"/><ellipse cx="-80" cy="-90" rx="60" ry="30" fill="#fff" opacity=".25"/>'
            f'<path d="M-250 -110 A270 270 0 0 1 250 -110" stroke="{SUN}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M232 -146 L268 -96 L210 -90Z" fill="{SUN}"/></g>')


def handbird(pid):
    """A hand-shadow bird on the screen, middle at (0, 0), about 560 wide: a round body with a head and a beak to the right, a tail to the left,
    two wings (-wl the far wing, -wr the near wing; they flap around the shoulder (0, -20)), and two wrists that come up from below (the hands
    that make it)."""
    return (f'<g id="{pid}" fill="{SH}" opacity=".92">'
            f'<path d="M-40 60 Q-60 180 -90 300 L10 300 Q20 180 30 70Z"/><path d="M20 60 Q50 180 60 300 L150 300 Q110 170 80 60Z"/>'
            f'<g id="{pid}-wl"><path d="M-10 -20 Q-60 -170 -190 -230 Q-150 -190 -170 -170 Q-120 -150 -140 -120 Q-80 -110 -90 -80 Q-40 -60 -20 -10Z"/></g>'
            f'<ellipse cx="0" cy="20" rx="140" ry="70"/><path d="M-120 0 L-270 -40 L-250 20 L-270 70 L-120 50Z"/>'
            f'<circle cx="150" cy="-30" r="52"/><path d="M190 -48 L270 -24 L190 -6Z"/>'
            f'<g id="{pid}-wr"><path d="M10 -10 Q40 -190 170 -260 Q140 -215 160 -200 Q110 -180 130 -150 Q80 -140 90 -110 Q50 -90 40 -10Z"/></g>'
            f'<circle cx="160" cy="-40" r="10" fill="#e9e4d4"/></g>')
