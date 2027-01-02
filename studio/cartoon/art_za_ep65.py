"""Pictures for za_ep65 "Who Has Two Long Horns in the Desert?" (Desert week, Dec 18 2026). New props only: no character, place or older prop
is drawn differently (Sandy is art.py's calf, Milo art.py's; sandflat / greenway are art_za_ep23's, hotdunes / cactusspot / dusk art_za_ep27's,
dunes art.py's).

The Arabian oryx is drawn from what was read on Dec 18 2026 (quotes in episodes/za_ep65.py): "long, straight or slightly curved horns" on
both sexes (SDZ Wildlife Explorers; Wikipedia adds "ringed"), "fairly straight and ... directed backwards from the eyes" (Animal Diversity
Web), "a bright white coat" with "striking black markings on its face and legs" (Fossil Rim), "the undersides and legs are brown, and black
stripes occur where the head meets the neck, on the forehead, on the nose" (Wikipedia). The pink cheek, the smile, the big eye and the exact
shades are a cartoon, not read today.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  oryx(p)        the oryx standing, side view facing RIGHT: feet on y 0, about 560 long, 520 to the top of the head and 860 to the horn tips
                 at scale 1. Parts: -in (the whole animal), -head (neck, head and horns: nod / sniff, turn round (150 -350)), -eye-lid
                 (opacity 1 = shut), -jaw (chew), -fl -fr -bl -br (legs: swing round their hips for a walk), -tail.
  oryx_l(p)      the same, facing LEFT.
  oryx_lie(p)    the oryx lying down (legs folded under), facing right: belly on y 0. The same parts without the legs.
  oryx_lie_l(p)  the same, facing LEFT.
  ridge(p)       the front of a big dune: its crest runs through (0, 0) (a gentle hill 2600 wide, sand down to y 900); drawn AFTER the oryx
                 it hides everything of the oryx below the crest, so only the horns show.
  tree(p)        a desert tree with a flat umbrella crown (about 760 tall, crown 900 wide) and its shade on the sand, anchored at its foot.
  hollow(p)      the shallow hollow the oryx scraped: a darker, cooler patch of sand, anchored at its middle; about 620 wide.
  lip(p)         the hollow's front rim of pushed-up sand, drawn AFTER the lying oryx; anchored like hollow.
  plants(p)      a clump of juicy green desert plants with two small round melons, anchored at its foot; about 420 wide, 150 tall.
  raincloud(p)   a far grey cloud with rain falling under it (-rain: the streaks), anchored at the cloud's middle; about 420 wide.
  horn_thumb(p)  the thumbnail: two big long horns and the tips of two ears, anchored at the horns' foot (the ridge is drawn over it).
"""
import art
from art import INK

OX = {"fill": "#fbf6ea", "shade": "#e3d8c4", "light": "#ffffff", "line": "#8a7458", "leg": "#6b4a34", "leg_far": "#8a6a52", "hoof": "#3a2a22",
      "mark": "#4a3428", "horn": "#5a463a", "ring": "#8a7460", "tuft": "#3a2a22", "ear_in": "#f2b8a8"}
SAND = "#eebf80"; SAND_D = "#d99b55"; SHADE = "#7a4a2a"


def _ol(shapes, ln, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _horn(x0, y0, x1, y1, c):
    n = 7
    rings = "".join(f'<path d="M{x0 + (x1 - x0) * k / 10 - 9:.0f} {y0 + (y1 - y0) * k / 10 + 2:.0f} l18 -5" stroke="{c["ring"]}" stroke-width="5" stroke-linecap="round"/>' for k in range(1, n))
    return (f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{c["line"]}" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{c["horn"]}" stroke-width="20" stroke-linecap="round"/>{rings}')


def _headneck(pid, c, dy=0):
    """neck, head and the two horns; the neck joins the body at about (150, -350 + dy)"""
    ln = c["line"]
    neck_d = f"M150 {-340 + dy} C210 {-370 + dy} 238 {-420 + dy} 250 {-480 + dy}"
    Y = dy
    head_sh = (f'<path d="{neck_d}" fill="none" stroke-width="{96 + 18}" stroke-linecap="round"/><ellipse cx="286" cy="{-506 + Y}" rx="84" ry="60" transform="rotate(12 286 {-506 + Y})"/>'
               f'<ellipse cx="352" cy="{-470 + Y}" rx="54" ry="40"/><path d="M216 {-548 + Y} q-58 -30 -84 6 q40 30 88 22Z"/>')
    horns = _horn(236, -556 + Y, 150, -850 + Y, c) + _horn(262, -562 + Y, 200, -862 + Y, c)
    marks = (f'<path d="M258 {-560 + Y} q34 -10 60 12 q-20 26 -52 24Z" fill="{c["mark"]}"/>'                              # forehead
             f'<path d="M322 {-512 + Y} q42 6 62 30 q-18 16 -50 6 q-16 -12 -12 -36Z" fill="{c["mark"]}"/>'                 # nose
             f'<path d="M268 {-500 + Y} q10 40 60 52 q-36 14 -66 -14 q-8 -20 6 -38Z" fill="{c["mark"]}" opacity=".85"/>')   # cheek stripe under the eye
    return (f'<g id="{pid}-head">{horns}'
            f'<g fill="{ln}" stroke="{ln}" stroke-width="18" stroke-linejoin="round" stroke-linecap="round">{head_sh}</g>'
            f'<path d="{neck_d}" fill="none" stroke="{c["fill"]}" stroke-width="96" stroke-linecap="round"/>'
            f'<path d="M196 {-330 + dy} C246 {-362 + dy} 268 {-404 + dy} 278 {-450 + dy}" fill="none" stroke="{c["shade"]}" stroke-width="26" stroke-linecap="round" opacity=".7"/>'
            f'<g id="{pid}-ear"><path d="M216 {-548 + Y} q-58 -30 -84 6 q40 30 88 22Z" fill="{c["fill"]}"/><path d="M204 {-544 + Y} q-36 -16 -54 4 q26 14 54 10Z" fill="{c["ear_in"]}"/></g>'
            f'<ellipse cx="286" cy="{-506 + Y}" rx="84" ry="60" fill="{c["fill"]}" transform="rotate(12 286 {-506 + Y})"/>'
            f'<g id="{pid}-jaw"><path d="M318 {-456 + Y} q40 30 78 8 q-8 30 -44 32 q-28 0 -34 -40Z" fill="{c["shade"]}"/></g>'
            f'<ellipse cx="352" cy="{-470 + Y}" rx="54" ry="40" fill="{c["fill"]}"/>{marks}'
            f'<ellipse cx="392" cy="{-478 + Y}" rx="12" ry="9" fill="{c["hoof"]}"/><path d="M356 {-446 + Y} q24 12 44 -6" stroke="{c["hoof"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            + art.eye(f"{pid}-eye", 292, -520 + Y, 26, iris="#5b3413", lid=c["fill"])
            + f'<ellipse cx="322" cy="{-462 + Y}" rx="14" ry="9" fill="#ff8fb1" opacity=".5"/></g>')


def _tail(pid, c, dy=0):
    return (f'<g id="{pid}-tail"><path d="M-206 {-350 + dy} q-44 30 -40 120" stroke="{c["line"]}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            f'<path d="M-206 {-350 + dy} q-44 30 -40 120" stroke="{c["fill"]}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-246" cy="{-212 + dy}" rx="20" ry="34" fill="{c["tuft"]}"/></g>')


def oryx(pid, c=OX):
    ln = c["line"]
    def leg(x, far, name):
        up = c["shade"] if far else c["fill"]; lo = c["leg_far"] if far else c["leg"]
        sh = f'<rect x="{x - 24}" y="-270" width="48" height="150" rx="22"/><rect x="{x - 16}" y="-140" width="32" height="132" rx="14"/><path d="M{x - 22} -22 h46 l6 22 h-58Z"/>'
        return (f'<g id="{pid}-{name}">{_ol(sh, ln, 8)}<rect x="{x - 24}" y="-270" width="48" height="150" rx="22" fill="{up}"/>'
                f'<rect x="{x - 16}" y="-140" width="32" height="132" rx="14" fill="{lo}"/><path d="M{x - 22} -22 h46 l6 22 h-58Z" fill="{c["hoof"]}"/></g>')
    far_legs = leg(-150, True, "bl2") + leg(112, True, "fl2"); near_legs = leg(-112, False, "bl") + leg(150, False, "fl")
    body = _ol('<ellipse cx="0" cy="-330" rx="214" ry="108"/>', ln) + f'<ellipse cx="0" cy="-330" rx="214" ry="108" fill="{c["fill"]}"/>'
    shade = (f'<path d="M-204 -300 A214 108 0 0 0 204 -300 A280 150 0 0 1 -204 -300Z" fill="{c["shade"]}"/>'
             f'<path d="M-150 -244 Q0 -214 150 -244" stroke="{c["leg_far"]}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/>'
             f'<ellipse cx="-60" cy="-398" rx="90" ry="22" fill="{c["light"]}" opacity=".9"/>')
    sh = '<ellipse cx="10" cy="4" rx="240" ry="18" fill="#000" opacity=".13"/>'
    npatch = f'<circle cx="156" cy="-338" r="52" fill="{c["fill"]}"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-in">{_tail(pid, c)}<g>{far_legs}</g>{body}{_headneck(pid, c)}{npatch}{shade}{near_legs}</g></g>')


def oryx_lie(pid, c=OX):
    ln = c["line"]; dy = 216                    # the body comes down so the belly rests on y 0
    body = _ol(f'<ellipse cx="0" cy="{-330 + dy}" rx="214" ry="108"/>', ln) + f'<ellipse cx="0" cy="{-330 + dy}" rx="214" ry="108" fill="{c["fill"]}"/>'
    shade = (f'<path d="M-204 {-300 + dy} A214 108 0 0 0 204 {-300 + dy} A280 150 0 0 1 -204 {-300 + dy}Z" fill="{c["shade"]}"/>'
             f'<ellipse cx="-60" cy="{-398 + dy}" rx="90" ry="22" fill="{c["light"]}" opacity=".9"/>')
    fold = lambda x, w: (_ol(f'<rect x="{x}" y="-40" width="{w}" height="40" rx="20"/>', ln, 7) + f'<rect x="{x}" y="-40" width="{w}" height="40" rx="20" fill="{c["leg"]}"/>'
                         f'<path d="M{x + w - 30} -40 h10 a20 20 0 0 1 0 40 h-10Z" fill="{c["hoof"]}"/>')
    npatch = f'<circle cx="156" cy="{-338 + dy}" r="52" fill="{c["fill"]}"/>'
    return (f'<g id="{pid}"><g id="{pid}-in">{_tail(pid, c, dy)}{body}{_headneck(pid, c, dy)}{npatch}{shade}{fold(60, 170)}{fold(-190, 150)}</g></g>')


def _mirror(svg): return f'<g transform="scale(-1 1)">{svg}</g>'
def oryx_l(pid): return _mirror(oryx(pid))
def oryx_lie_l(pid): return _mirror(oryx_lie(pid))


def ridge(p, col=SAND, dark=SAND_D, light="#f8dcae"):
    d = "M-1500 900 L-1500 150 C-1000 120 -480 0 0 0 C420 0 900 110 1500 170 L1500 900Z"
    return (f'<g id="{p}"><path d="{d}" fill="{col}"/>'
            f'<path d="M-1500 150 C-1000 120 -480 0 0 0 C420 0 900 110 1500 170" stroke="{light}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'
            + "".join(f'<path d="M{x} {y} q70 -16 140 0" stroke="{dark}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>'
                      for x, y in ((-900, 260), (-380, 190), (240, 210), (760, 300), (-640, 420), (60, 400), (520, 470)))
            + '</g>')


def tree(p):
    T, TD, G, GD, GL = "#8a5a34", "#6a4226", "#6f9a44", "#567a34", "#8ab858"
    trunk = (f'<path d="M-34 0 C-20 -180 -60 -300 -10 -470 L40 -470 C10 -300 50 -180 44 0Z" fill="{T}" stroke="{TD}" stroke-width="8" stroke-linejoin="round"/>'
             f'<path d="M-10 -400 C-90 -470 -200 -500 -280 -560 M30 -420 C110 -480 220 -500 300 -560 M10 -450 C10 -520 0 -560 -6 -600" stroke="{T}" stroke-width="26" fill="none" stroke-linecap="round"/>')
    crown = (f'<path d="M-470 -560 C-440 -680 -240 -760 0 -760 C240 -760 440 -690 470 -560 C380 -520 -380 -520 -470 -560Z" fill="{GD}"/>'
             f'<path d="M-440 -590 C-400 -680 -220 -740 0 -740 C220 -740 400 -690 440 -590 C340 -560 -340 -560 -440 -590Z" fill="{G}"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="26" fill="{GL}" opacity=".8"/>' for x, y, w in ((-230, -664, 110), (60, -700, 130), (290, -650, 90))))
    shade = f'<ellipse cx="60" cy="14" rx="520" ry="52" fill="{SHADE}" opacity=".34"/>'
    return f'<g id="{p}">{shade}{trunk}{crown}</g>'


def hollow(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="310" ry="40" fill="#b9814a" opacity=".85"/><ellipse cx="0" cy="6" rx="270" ry="28" fill="#a87442" opacity=".8"/></g>')


def lip(p):
    return (f'<g id="{p}"><path d="M-330 6 C-240 36 240 36 330 6 C300 64 -300 64 -330 6Z" fill="#dba25c"/>'
            f'<path d="M-330 6 C-240 36 240 36 330 6" stroke="#f0c488" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#c98a45"/>' for x, y in ((-250, 40), (-90, 52), (120, 50), (270, 36))) + '</g>')


def plants(p):
    G, GD, GL = "#5fae4a", "#3f8436", "#8fd06a"
    leaf = lambda x, a, l=110: f'<path d="M{x} 0 q-20 -{l * .6:.0f} 0 -{l} q20 {l * .4:.0f} 0 {l}Z" fill="{G}" stroke="{GD}" stroke-width="6" stroke-linejoin="round" transform="rotate({a} {x} 0)"/>'
    leaves = "".join(leaf(x, a, l) for x, a, l in ((-150, -34, 96), (-110, -8, 128), (-60, 18, 104), (-10, -20, 136), (40, 10, 120), (90, -26, 100), (130, 22, 116), (170, 44, 84)))
    vein = "".join(f'<path d="M{x} -10 v-60" stroke="{GL}" stroke-width="5" stroke-linecap="round" transform="rotate({a} {x} 0)"/>' for x, a in ((-110, -8), (-10, -20), (40, 10), (130, 22)))
    melon = lambda x, r: (f'<circle cx="{x}" cy="{-r}" r="{r}" fill="#9fd35a" stroke="{GD}" stroke-width="7"/>'
                          f'<path d="M{x - r * .5:.0f} {-r * 1.8:.0f} q-{r * .3:.0f} {r * .8:.0f} 0 {r * 1.6:.0f} M{x + r * .5:.0f} {-r * 1.8:.0f} q{r * .3:.0f} {r * .8:.0f} 0 {r * 1.6:.0f} M{x} {-r * 2 + 4:.0f} v{r * 2 - 8:.0f}" stroke="{GD}" stroke-width="5" fill="none" opacity=".7"/>'
                          f'<ellipse cx="{x - r * .3:.0f}" cy="{-r * 1.4:.0f}" rx="{r * .22:.0f}" ry="{r * .14:.0f}" fill="#fff" opacity=".6"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="230" ry="20" fill="#000" opacity=".1"/>{leaves}{vein}{melon(-196, 40)}{melon(214, 34)}</g>'


def raincloud(p):
    cl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                 ((-110, 10, 110, 60, "#8f9bb0"), (40, -20, 140, 80, "#9aa6ba"), (150, 16, 90, 52, "#8f9bb0"), (0, 30, 200, 44, "#7f8ca2")))
    rain = f'<g id="{p}-rain">' + "".join(f'<path d="M{x} {y} l-14 46" stroke="#6fb4e8" stroke-width="8" stroke-linecap="round"/>' for x in range(-150, 180, 46) for y in (80, 150, 220)) + '</g>'
    return f'<g id="{p}">{rain}{cl}</g>'


def horn_thumb(p):
    c = OX
    ear = lambda s: (f'<path d="M{s * 40} 20 q{s * 150} -90 {s * 250} -10 q{-s * 100} 100 {-s * 250} 90Z" fill="{c["fill"]}" stroke="{c["line"]}" stroke-width="12" stroke-linejoin="round"/>'
                     f'<path d="M{s * 80} 26 q{s * 100} -50 {s * 170} -8 q{-s * 70} 54 {-s * 170} 46Z" fill="{c["ear_in"]}"/>')
    def horn(x0, x1):
        rings = "".join(f'<path d="M{x0 + (x1 - x0) * k / 12 - 26:.0f} {-620 * k / 12 + 6:.0f} l52 -12" stroke="{c["ring"]}" stroke-width="11" stroke-linecap="round"/>' for k in range(1, 9))
        return (f'<path d="M{x0} 60 L{x1} -620" stroke="{c["line"]}" stroke-width="84" stroke-linecap="round"/><path d="M{x0} 60 L{x1} -620" stroke="{c["horn"]}" stroke-width="60" stroke-linecap="round"/>{rings}')
    return f'<g id="{p}">{ear(-1)}{ear(1)}{horn(-70, -150)}{horn(70, 150)}</g>'


def horntops(p, left=True):
    """only what shows ABOVE a dune's crest: the two horns (and the ear tips), cut flat at y 0; anchored at the horns' foot on the crest.
    -in is the oryx behind the crest: tween its y up to +420 and the horns sink away behind the dune. About 330 tall at scale 1."""
    inner = f'<g transform="translate(-246 586)">{_headneck(p + "h", OX)}</g>'
    if left: inner = _mirror(inner)
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-700" y="-1200" width="1400" height="1200"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in">{inner}</g></g></g>')


def horntops_r(p): return horntops(p, left=False)


def hill(p, col="#d68f64", light="#eeb080", dark="#b87048", foot="#c97f55"):      # foot = art_za_ep27.bg_dusk's ground colour: the dune's foot melts into the sand
    """a dune standing on the ground BEHIND which the oryx walks: crest at (0, 0), 1800 wide, its foot from y 340 down to y 430 (in front of the oryx's feet). Drawn AFTER the oryx."""
    d = "M-900 340 C-600 330 -380 0 0 0 C380 0 600 330 900 340 L900 430 L-900 430Z"
    grad = f'<defs><linearGradient id="{p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/><stop offset=".72" stop-color="{foot}"/><stop offset="1" stop-color="{foot}"/></linearGradient></defs>'
    return (f'<g id="{p}">{grad}<path d="{d}" fill="url(#{p}g)"/><path d="M-520 200 C-380 60 -200 0 0 0 C200 0 380 60 520 200" stroke="{light}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>'
            + "".join(f'<path d="M{x} {y} q60 -14 120 0" stroke="{dark}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".5"/>' for x, y in ((-420, 250), (-120, 150), (200, 220), (420, 290)))
            + '</g>')


def rays(p):
    """sunshine that comes down and bounces away: three yellow arrows, each a V with its point at y 0; anchored at the middle point. About 420 wide, 300 tall."""
    one = lambda x: (f'<path d="M{x - 70} -280 L{x} 0 L{x + 70} -250" stroke="#b8791a" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<path d="M{x - 70} -280 L{x} 0 L{x + 70} -250" stroke="#ffd23f" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<path d="M{x + 34} -236 L{x + 74} -262 L{x + 92} -216Z" fill="#ffd23f" stroke="#b8791a" stroke-width="7" stroke-linejoin="round"/>')
    return f'<g id="{p}"><g id="{p}-in">{one(-150)}{one(0)}{one(150)}</g></g>'


def puff(p):
    """little puffs of sand kicked up by a hoof; anchored where the hoof scrapes. -in is tweened (opacity, x, y)."""
    return (f'<g id="{p}"><g id="{p}-in">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2d19a" stroke="#d9a868" stroke-width="4"/>'
                                                      for x, y, r in ((-30, -14, 20), (4, -34, 26), (40, -12, 18), (-58, -4, 12), (70, -30, 13))) + '</g></g>')


def glare(p):
    """the bright shine of morning sun on white sand: a soft white haze, 1800 wide; anchored at its middle; hidden until tweened (-in opacity)."""
    return (f'<g id="{p}"><g id="{p}-in" opacity="0"><ellipse cx="0" cy="0" rx="900" ry="250" fill="#fffbe8" opacity=".75"/><ellipse cx="0" cy="0" rx="560" ry="150" fill="#ffffff" opacity=".8"/>'
            + "".join(f'<path d="M{x} {y} l0 -44 M{x - 22} {y - 22} l44 0" stroke="#fff" stroke-width="9" stroke-linecap="round"/>' for x, y in ((-420, -40), (-120, 60), (260, -70), (520, 30)))
            + '</g></g>')
