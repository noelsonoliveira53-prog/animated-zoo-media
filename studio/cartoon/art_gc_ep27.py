"""Art for gc_ep27 "How Does a Mirror Work?" (Gizmo Explains, daily run Dec 20 2026, session_014CFVfXh4UQVjT9oxvDY6Vn): Pal seen from behind
(pal_b: Pal's drawing without the face, for standing in front of a mirror), Pal upside down in still water (pal_r); two places (gmirror: the lab
corner with a big standing mirror; glake: a still pond with a grassy bank); and the props: the mirror's shine, Pal's HELLO sign (from behind, from
the front, or as the mirror shows it), a clear sheet, a sheet of paper, a shiny tray, the red ball, the big toy box, a small mirror on a stand,
ripples, a spoon, and the board pictures (the path of the light, bumpy paper, a smooth mirror, what a mirror is made of, the toy arrow, a ball at
a wall, light at a mirror, around the corner, a periscope).
Nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own."""
import re
import art, art2, kit
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2, _grad, gizmo
from art_gc_ep22 import ring, at
from art_gc_ep23 import pal, PINK, PINKL, VIOLET

FONT = "Fredoka, Arial Rounded MT Bold, Arial, sans-serif"
GLASS = "#d9f2ff"; GLASSD = "#a9d6f0"; RED = "#ff5a4f"; REDD = "#b8302a"; WOOD = "#ffb648"; WOODD = "#c9771f"; GREEN = "#5fc06a"; PAPER = "#fffdf4"


# ------------------------------------------------------------------ Pal from behind, Pal in the water
def pal_b(pid):
    """Pal seen from behind: the same drawing and part ids, a plain back panel over the screen face and no heart."""
    s = pal(pid)
    back = (f'<rect x="-175" y="-170" width="350" height="250" rx="34" fill="{PINK}" stroke="{NAVY}" stroke-width="11"/>'
            f'<rect x="-120" y="-120" width="240" height="150" rx="24" fill="{PINKL}" stroke="{NAVY}" stroke-width="7"/>'
            + "".join(f'<path d="M-70 {y} H70" stroke="{VIOLET}" stroke-width="13" stroke-linecap="round"/>' for y in (-82, -45, -8)))
    chest = f'<rect x="-62" y="125" width="124" height="66" rx="14" fill="{PINKL}" stroke="{NAVY}" stroke-width="8"/><circle cx="-26" cy="158" r="9" fill="{VIOLET}"/><circle cx="26" cy="158" r="9" fill="{VIOLET}"/>'
    i = s.rindex("</g></g></g></g>")
    return s[:i] + back + chest + s[i:]


def pal_r(pid):
    """Pal's picture in still water: upside down, a little see-through."""
    return f'<g transform="scale(1 -1)" opacity=".62">{pal(pid)}</g>'


for _k, _f in (("pal_b", pal_b), ("pal_r", pal_r)):
    art2.RIGS[_k] = dict(art2.RIGS["pal"], build=_f)
    kit.PT[_k] = dict(kit.PT["pal"]); kit.BOX[_k] = kit.BOX["pal"]
art2.RIGS["pal_b"]["build"] = lambda p: pal_b(p)
kit.BOX["pal_r"] = (-290, 290, 0)

# ------------------------------------------------------------------ places
GL = (650, 90, 660, 800)          # the big mirror's glass: x, y, w, h


def bg_gmirror(p):
    """The lab corner with the big standing mirror: the glass (GL) shows the room behind us (a lighter wall, a shelf, the floor from y 760)."""
    x, y, w, h = GL
    far = (_grad(f"{p}g", B1, B2) + f'<rect x="-600" y="-900" width="3120" height="1900" fill="url(#{p}g)"/>'
           + "".join(f'<path d="M{k} -900 V880" stroke="#fff" stroke-width="3" opacity=".06"/>' for k in range(-560, 2500, 160))
           + f'<rect x="60" y="230" width="400" height="22" rx="8" fill="{SILVER}"/>'
           + "".join(f'<rect x="{90 + k * 62}" y="{230 - q}" width="46" height="{q}" rx="6" fill="{c}" stroke="{NAVY}" stroke-width="6"/>' for k, (q, c) in enumerate(((130, RED), (150, SUN), (120, GREEN), (145, ORANGE), (125, ACC))))
           + f'<g transform="translate(1700 240)"><path d="M0 -240 V-60" stroke="{NAVY}" stroke-width="10"/><path d="M-90 0 L-46 -70 H46 L90 0Z" fill="{SUN}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/><ellipse cx="0" cy="6" rx="46" ry="22" fill="#fff8c8" stroke="{NAVY}" stroke-width="7"/><path d="M-110 40 L-260 520 H260 L110 40Z" fill="#fff6b0" opacity=".12"/></g>')
    near = (f'<rect x="-600" y="870" width="3120" height="1300" fill="#142c6e"/>'
            + "".join(f'<path d="M{k} 870 L{k + (k - 960) * .6:.0f} 1500" stroke="#2a4a9c" stroke-width="5"/>' for k in range(-560, 2500, 180))
            + "".join(f'<path d="M-600 {k} H2520" stroke="#2a4a9c" stroke-width="5"/>' for k in (930, 1010, 1110, 1240, 1400))
            + f'<ellipse cx="980" cy="935" rx="430" ry="34" fill="#000" opacity=".22"/>'
            + f'<path d="M{x + 40} 900 L{x - 30} 950 M{x + w - 40} 900 L{x + w + 30} 950" stroke="{NAVY}" stroke-width="40" stroke-linecap="round"/><path d="M{x + 40} 900 L{x - 30} 950 M{x + w - 40} 900 L{x + w + 30} 950" stroke="{WOODD}" stroke-width="24" stroke-linecap="round"/>'
            + f'<rect x="{x - 44}" y="{y - 44}" width="{w + 88}" height="{h + 88}" rx="70" fill="{WOOD}" stroke="{NAVY}" stroke-width="12"/>'
            + f'<clipPath id="{p}gc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40"/></clipPath><g clip-path="url(#{p}gc)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8fb8ee"/>'
            + "".join(f'<path d="M{k} {y} V760" stroke="#fff" stroke-width="4" opacity=".18"/>' for k in range(x + 60, x + w, 110))
            + f'<circle cx="{x + 510}" cy="{y + 150}" r="80" fill="#e6f7ff" stroke="{SILVER}" stroke-width="16"/><path d="M{x + 430} {y + 150} h160 M{x + 510} {y + 70} v160" stroke="{SILVER}" stroke-width="10"/>'
            + f'<rect x="{x}" y="760" width="{w}" height="200" fill="#4f74c4"/><path d="M{x} 760 h{w} M{x} 820 h{w}" stroke="#7d9de0" stroke-width="5"/></g>'
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="none" stroke="{NAVY}" stroke-width="10"/>')
    return far, "", near


def bg_glake(p):
    """A still pond: sky, hills and trees, a grassy far bank whose edge is at y 640 (Pal stands on it), and smooth water from there down, with
    the bank's own soft picture in it."""
    far = (_grad(f"{p}s", "#6fb6f2", "#dff1ff") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/>'
           + f'<ellipse cx="420" cy="110" rx="130" ry="38" fill="#fff"/><ellipse cx="500" cy="84" rx="80" ry="34" fill="#fff"/><ellipse cx="1650" cy="170" rx="110" ry="32" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 500 C0 380 500 440 1000 470 S1900 380 2520 480 V700 H-600Z" fill="#9fd88a"/>')
    tree = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="170" rx="12" fill="#8a5a32"/>'
                            f'<circle cx="0" cy="-230" r="120" fill="#4fae4a"/><circle cx="-80" cy="-180" r="80" fill="#5fbf5a"/><circle cx="80" cy="-190" r="86" fill="#57b552"/></g>')
    near = (tree(260, 590, .85) + tree(1660, 590, 1.0) + f'<path d="M-600 570 C300 555 1500 575 2520 560 V660 H-600Z" fill="#63b257"/>'
            + f'<rect x="-600" y="640" width="3120" height="1500" fill="#3f86c9"/><path d="M-600 640 H2520 V720 C1500 706 400 730 -600 712Z" fill="#4c9a62" opacity=".7"/>'
            + f'<g opacity=".35" transform="translate(0 1290) scale(1 -1)">{tree(260, 590, .85)}{tree(1660, 590, 1.0)}</g>'
            + f'<path d="M-600 640 H2520" stroke="#3f7f3c" stroke-width="14"/>'
            + "".join(f'<path d="M{x} {y} h{w}" stroke="#a9d8f5" stroke-width="6" stroke-linecap="round" opacity=".5"/>' for x, y, w in ((60, 800, 160), (420, 960, 200), (1480, 860, 180), (1780, 1010, 160), (1300, 1120, 200), (300, 1300, 220), (1400, 1400, 240))))
    return far, "", near


art.BG.update({"gmirror": bg_gmirror, "glake": bg_glake})
art.PLACE.update({"gmirror": "the lab's big mirror", "glake": "the still pond"})


# ------------------------------------------------------------------ props
def shine(pid):
    """soft streaks of light on the big mirror's glass (stage coordinates)"""
    x, y, w, h = GL
    return (f'<g id="{pid}" opacity=".2"><path d="M{x + 40} {y + 250} L{x + 250} {y + 20} h70 L{x + 40} {y + 330}Z M{x + 40} {y + 390} L{x + 375} {y + 20} h26 L{x + 40} {y + 420}Z" fill="#fff"/></g>')


def _hello(size=92, col=NAVY, flip=False):
    t = f'<text x="0" y="{size * .35:.0f}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{size}" fill="{col}">HELLO</text>'
    return f'<g transform="scale(-1 1)">{t}</g>' if flip else t


def sign(pid, side="front", backwards=False):
    """A sign on a stick; the hand holds the stick at (0, 0). side: "back" (its plain back), "front" (what is written on it). backwards: the letters
    are the wrong way around. In the mirror, a sign written the right way shows backwards."""
    b = _hello(100, flip=backwards) if side == "front" else ""
    plain = "" if side == "front" else f'<path d="M-100 -420 H160 M-100 -380 H160" stroke="#e6cf9b" stroke-width="8" stroke-linecap="round"/>'
    return (f'<g id="{pid}"><path d="M0 40 V-320" stroke="{NAVY}" stroke-width="28" stroke-linecap="round"/><path d="M0 40 V-320" stroke="{WOODD}" stroke-width="15" stroke-linecap="round"/>'
            f'<rect x="-145" y="-480" width="350" height="160" rx="22" fill="{PAPER if side == "front" else "#f3e2b8"}" stroke="{NAVY}" stroke-width="11"/>{plain}<g transform="translate(30 -400)">{b}</g></g>')


def writing(pid, backwards=False):
    """The sign lying big on the bench, its five letters -l0..-l4 come on one at a time (opacity 0), and a pencil -pc."""
    L = "HELLO"; g = ""
    for k, ch in enumerate(L):
        x = (-300 + 150 * k) * (-1 if backwards else 1)
        t = f'<text x="0" y="65" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="185" fill="{NAVY}">{ch}</text>'
        g += f'<g id="{pid}-l{k}" opacity="0"><g transform="translate({x} 0){" scale(-1 1)" if backwards else ""}">{t}</g></g>'
    return (f'<g id="{pid}"><rect x="-430" y="-150" width="860" height="300" rx="30" fill="{PAPER}" stroke="{NAVY}" stroke-width="14"/>{g}'
            f'<g id="{pid}-pc"><g transform="translate(0 100) rotate(30)"><rect x="-17" y="-230" width="34" height="180" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/><path d="M-17 -50 L0 0 L17 -50Z" fill="#f4d7a8" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/><rect x="-17" y="-262" width="34" height="34" rx="8" fill="{PINK}" stroke="{NAVY}" stroke-width="8"/></g></g></g>')


def clear(pid):
    """a clear plastic sheet with HELLO on it (the hand holds its lower edge at (0, 0)): it reads the same from where we stand and in the mirror"""
    return (f'<g id="{pid}"><path d="M0 40 V-320" stroke="{NAVY}" stroke-width="24" stroke-linecap="round"/><path d="M0 40 V-320" stroke="{ACC}" stroke-width="12" stroke-linecap="round"/><rect x="-145" y="-490" width="370" height="180" rx="20" fill="#eafaff" fill-opacity=".45" stroke="{ACC}" stroke-width="12"/><g transform="translate(40 -400)">{_hello(100, REDD)}</g>'
            f'<path d="M-125 -470 l40 0 l-40 50z" fill="#fff" opacity=".8"/></g>')


def paper(pid):
    """a big sheet of white paper standing on the bench on a clip, bottom at y 0; no picture in it; -q a question mark (opacity 0)"""
    return (f'<g id="{pid}"><rect x="-90" y="-30" width="180" height="34" rx="10" fill="{ORANGE}" stroke="{NAVY}" stroke-width="9"/><path d="M-230 -470 L190 -470 L230 -430 V-24 H-230Z" fill="{PAPER}" stroke="{NAVY}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M190 -470 V-430 H230" fill="#e9e4d4" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/></g>')


def tray(pid):
    """a shiny metal tray standing on the kitchen counter (bottom at y 0), with a soft, blurry Pal in it (-im, opacity 0)"""
    im = pal(pid + "m")
    return (f'<g id="{pid}"><rect x="-330" y="-430" width="660" height="430" rx="60" fill="{STEEL}" stroke="{NAVY}" stroke-width="13"/><rect x="-285" y="-390" width="570" height="350" rx="40" fill="#e9f1fb" stroke="#9fb0cc" stroke-width="8"/>'
            f'<defs><filter id="{pid}f" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs>'
            f'<g id="{pid}-im" opacity="0"><g transform="translate(0 -62) scale(.43)" filter="url(#{pid}f)" opacity=".85">{im}</g></g>'
            f'<path d="M-250 -170 L-120 -375 h50 L-250 -100Z" fill="#fff" opacity=".55"/></g>')


def ball(pid, r=62):
    """the red ball; it rests on y 0; -bl turns about (0, -r)"""
    return (f'<g id="{pid}"><g id="{pid}-bl"><circle cx="0" cy="{-r}" r="{r}" fill="{RED}" stroke="{NAVY}" stroke-width="10"/><path d="M{-r + 6} {-r - 8} Q0 {-r + 26} {r - 6} {-r - 8}" stroke="#fff" stroke-width="13" fill="none"/>'
            f'<circle cx="{-r * .35:.0f}" cy="{-r * 1.42:.0f}" r="{r * .16:.0f}" fill="#fff" opacity=".9"/></g></g>')


def toybox(pid):
    """a big blue toy box (bottom at y 0), taller than a robot"""
    return (f'<g id="{pid}"><rect x="-230" y="-400" width="460" height="400" rx="26" fill="#4f86e8" stroke="{NAVY}" stroke-width="13"/><rect x="-255" y="-450" width="510" height="76" rx="26" fill="#7fb0ff" stroke="{NAVY}" stroke-width="13"/>'
            f'<path d="M0 -300 l28 56 62 9 -45 44 11 62 -56 -29 -56 29 11 -62 -45 -44 62 -9Z" fill="{SUN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/></g>')


def standmirror(pid, big=1.0):
    """a small round mirror on a stand (foot at y 0): -tm turns about (0, -300); in it the red ball -im (opacity 0)"""
    return (f'<g id="{pid}"><path d="M-80 0 H80 M0 0 V-170" stroke="{NAVY}" stroke-width="34" stroke-linecap="round"/><path d="M-80 0 H80 M0 0 V-170" stroke="{ORANGE}" stroke-width="18" stroke-linecap="round"/>'
            f'<g id="{pid}-tm"><circle cx="0" cy="-300" r="150" fill="{ORANGE}" stroke="{NAVY}" stroke-width="12"/><circle cx="0" cy="-300" r="120" fill="#a9dcf5" stroke="{NAVY}" stroke-width="8"/>'
            f'<path d="M-112 -262 A120 120 0 0 0 112 -262Z" fill="#6cc070"/><g id="{pid}-im" opacity="0"><g transform="translate(8 -232)">{ball(pid + "b", 46)}</g></g>'
            f'<path d="M-80 -310 L-10 -395 h34 L-80 -270Z" fill="#fff" opacity=".7"/></g>{at(0, -300, ring(pid + "-g0", 185))}</g>')


def ripples(pid):
    """rings on the water (-r0..-r2, opacity 0), centred on (0, 0)"""
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-r{k}" opacity="0"><ellipse rx="{120 + 130 * k}" ry="{34 + 36 * k}" fill="none" stroke="#e8f7ff" stroke-width="{16 - 3 * k}"/></g>' for k in range(3)) + "</g>"


def spoon(pid):
    """a big shiny spoon, seen into its bowl, with Gizmo upside down in it (-im)"""
    im = gizmo(pid + "m")
    return (f'<g id="{pid}"><path d="M0 200 V520" stroke="{NAVY}" stroke-width="74" stroke-linecap="round"/><path d="M0 200 V520" stroke="{STEEL}" stroke-width="50" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="230" ry="290" fill="{STEEL}" stroke="{NAVY}" stroke-width="14"/><ellipse cx="0" cy="0" rx="190" ry="248" fill="#e9f1fb" stroke="#9fb0cc" stroke-width="9"/>'
            f'<g id="{pid}-im"><g transform="translate(0 -175) scale(.5 -.5)">{im}</g></g><path d="M-140 -60 Q-120 -180 -40 -205" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" opacity=".9"/></g>')


# ------------------------------------------------------------------ board pictures (about x -700..700, y -620..0)
def _beam(gid, x1, y1, x2, y2, col=SUN, op=0): return f'<g id="{gid}" opacity="{op}">{art.arrow(gid + "a", x1, y1, x2, y2, col)}</g>'


def _wallmirror(x, y1, y2, side=-1):
    """a mirror seen from its edge: blue glass towards `side`, a thin orange back"""
    return (f'<rect x="{x - 20}" y="{y1}" width="40" height="{y2 - y1}" rx="10" fill="{GLASS}" stroke="{NAVY}" stroke-width="11"/>'
            f'<rect x="{x + (14 if side < 0 else -34)}" y="{y1 - 14}" width="20" height="{y2 - y1 + 28}" rx="8" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/>')


def _lamp(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-90 0 L-46 -76 H46 L90 0Z" fill="{SUN}" stroke="{NAVY}" stroke-width="11" stroke-linejoin="round"/><ellipse cx="0" cy="8" rx="48" ry="24" fill="#fff8c8" stroke="{NAVY}" stroke-width="8"/><path d="M0 -76 V-130" stroke="{NAVY}" stroke-width="12"/></g>')


def bd_path(pid):
    """lamp -> Pal -> mirror -> Pal's eyes: -a1, -a2, -a3 come on one by one"""
    return (f'<g id="{pid}">{_lamp(-560, -520)}{at(-230, 0, pal(pid + "p"), .72)}{_wallmirror(600, -560, -10)}'
            f'{_beam(pid + "-a1", -520, -480, -365, -335)}{_beam(pid + "-a2", -20, -60, 560, -200)}{_beam(pid + "-a3", 560, -215, -70, -360, ACC)}</g>')


def _incoming(pid, xs, y):
    return "".join(_beam(f"{pid}-i{k}", x - 170, -560, x, y) for k, x in enumerate(xs))


def bd_rough(pid):
    """bumpy paper seen very close: three beams come in side by side (-i0..2) and go off every which way (-o0..2)"""
    top = "M-700 -120 L-610 -165 L-520 -90 L-430 -170 L-330 -110 L-240 -180 L-150 -85 L-60 -165 L40 -100 L130 -185 L230 -95 L320 -170 L420 -100 L510 -175 L610 -105 L700 -150 V0 H-700Z"
    return (f'<g id="{pid}"><path d="{top}" fill="{PAPER}" stroke="{NAVY}" stroke-width="13" stroke-linejoin="round"/>{_incoming(pid, (-240, 0, 240), -190)}'
            f'{_beam(pid + "-o0", -270, -200, -600, -330, ACC)}{_beam(pid + "-o1", 30, -190, 60, -560, ACC)}{_beam(pid + "-o2", 280, -190, 640, -280, ACC)}</g>')


def bd_smooth(pid):
    """a smooth mirror: three beams in, three beams out side by side"""
    return (f'<g id="{pid}"><rect x="-700" y="-130" width="1400" height="80" rx="14" fill="{GLASS}" stroke="{NAVY}" stroke-width="13"/><rect x="-700" y="-56" width="1400" height="40" rx="12" fill="{ORANGE}" stroke="{NAVY}" stroke-width="11"/>'
            f'<path d="M-640 -100 H-300 M200 -100 H420" stroke="#fff" stroke-width="12" stroke-linecap="round"/>{_incoming(pid, (-240, 0, 240), -150)}'
            + "".join(_beam(f"{pid}-o{k}", x + 26, -150, x + 196, -560, ACC) for k, x in enumerate((-240, 0, 240))) + "</g>")


def bd_layers(pid):
    """what a mirror is made of: the glass -gl in front, the thin layer of metal -mt behind it (they slide apart); a beam in and out"""
    return (f'<g id="{pid}"><g id="{pid}-mt"><path d="M-40 -560 L300 -470 V-20 L-40 -110Z" fill="{STEEL}" stroke="{NAVY}" stroke-width="13" stroke-linejoin="round"/><path d="M20 -470 L180 -430 M20 -400 L120 -375" stroke="#fff" stroke-width="16" stroke-linecap="round"/></g>'
            f'<g id="{pid}-gl"><path d="M-120 -560 L220 -470 V-20 L-120 -110Z" fill="{GLASS}" fill-opacity=".72" stroke="{NAVY}" stroke-width="13" stroke-linejoin="round"/><path d="M-70 -290 L60 -450 h60 L-70 -210Z" fill="#fff" opacity=".7"/></g></g>')


def bd_flip(pid):
    """a toy arrow in front of a mirror and the arrow the mirror shows: the points face each other. -t1 the toy, -t2 its picture (opacity 0)"""
    ar = lambda col, d: f'<g transform="scale({d} 1)"><path d="M-170 -50 H20 V-120 L170 0 L20 120 V50 H-170Z" fill="{col}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/></g>'
    return (f'<g id="{pid}"><g id="{pid}-t1"><g transform="translate(-330 -290)">{ar(RED, 1)}</g></g><g id="{pid}-t2" opacity="0"><g transform="translate(330 -290)" opacity=".78">{ar(RED, -1)}</g></g>{_wallmirror(0, -560, -10)}</g>')


def _brick(y=0):
    return (f'<rect x="-700" y="{y - 90}" width="1400" height="90" rx="10" fill="#e58a5a" stroke="{NAVY}" stroke-width="12"/>'
            + "".join(f'<path d="M{x} {y - 84} v36 M{x + 70} {y - 44} v38" stroke="#b8623a" stroke-width="7"/>' for x in range(-630, 680, 140)) + f'<path d="M-694 {y - 46} H694" stroke="#b8623a" stroke-width="7"/>')


def bd_ball(pid):
    """a ball rolling at a wall, seen from above: -b the ball (the engine moves it), -s1 / -s2 the slanted path in and out (opacity 0)"""
    dash = lambda g, x1, y1, x2, y2, c: f'<g id="{pid}-{g}" opacity="0"><path d="M{x1} {y1} L{x2} {y2}" stroke="{NAVY}" stroke-width="24" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="13" stroke-linecap="round" stroke-dasharray="30 24"/></g>'
    return f'<g id="{pid}">{_brick()}{dash("s1", -440, -560, 0, -150, SUN)}{dash("s2", 0, -150, 440, -560, ACC)}<g id="{pid}-b"><g transform="translate(0 -92)">{ball(pid + "bb", 58)}</g></g></g>'


def bd_angle(pid):
    """light at a mirror: a slanted beam in (-i), the same slant out (-o), and the two equal corners (-c)"""
    return (f'<g id="{pid}"><rect x="-700" y="-110" width="1400" height="70" rx="14" fill="{GLASS}" stroke="{NAVY}" stroke-width="13"/><rect x="-700" y="-44" width="1400" height="36" rx="12" fill="{ORANGE}" stroke="{NAVY}" stroke-width="11"/>'
            f'<g id="{pid}-c" opacity="0"><path d="M-240 -116 A240 240 0 0 1 -172 -284 L-6 -120Z" fill="{PINK}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/><path d="M240 -116 A240 240 0 0 0 172 -284 L6 -120Z" fill="{PINK}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>'
            f'{_beam(pid + "-i", -440, -560, -14, -135)}{_beam(pid + "-o", 14, -135, 440, -560, ACC)}</g>')


def bd_corner(pid):
    """around the corner, seen from above: the toy box, the ball behind it, Pal's head at the left below, the tilted mirror at the right; -p1
    ball to mirror, -p2 mirror to Pal, -no the blocked straight way (all opacity 0)"""
    head = f'<g transform="translate(-470 -90)"><rect x="-90" y="-70" width="180" height="140" rx="34" fill="{PINK}" stroke="{NAVY}" stroke-width="12"/><circle cx="56" cy="-30" r="20" fill="{ACC}" stroke="{NAVY}" stroke-width="7"/><circle cx="56" cy="30" r="20" fill="{ACC}" stroke="{NAVY}" stroke-width="7"/><circle cx="-30" cy="0" r="22" fill="#ffe14d" stroke="{NAVY}" stroke-width="8"/></g>'
    box = f'<rect x="-610" y="-400" width="630" height="170" rx="26" fill="#4f86e8" stroke="{NAVY}" stroke-width="13"/><path d="M-580 -370 H-10 M-580 -260 H-10" stroke="#7fb0ff" stroke-width="12" stroke-linecap="round"/>'
    mir = f'<g transform="translate(500 -315) rotate(0)"><rect x="-14" y="-130" width="30" height="260" rx="10" fill="{GLASS}" stroke="{NAVY}" stroke-width="11"/><rect x="16" y="-140" width="20" height="280" rx="8" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/></g>'
    return (f'<g id="{pid}"><rect x="-700" y="-630" width="1400" height="640" rx="40" fill="#9fd88a" stroke="{NAVY}" stroke-width="12"/>{box}{head}{mir}{at(-430, -480, ball(pid + "k", 56))}'
            f'{_beam(pid + "-p1", -360, -528, 470, -325)}{_beam(pid + "-p2", 470, -302, -350, -100, ACC)}</g>')


def bd_peri(pid):
    """a periscope beside a wall: a tall tube with a slanted mirror at the top and one at the bottom; -p1 in at the top, -p2 down, -p3 out to the
    eye of Pal at the left (opacity 0); a flower behind the wall"""
    body = (f'<path d="M-100 -630 H190 V-470 H100 V-125 H-190 V-300 H-100Z" fill="#dfeaff" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/><path d="M0 -118 V0 M-90 0 H90" stroke="{NAVY}" stroke-width="26" stroke-linecap="round"/>')
    mir = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{NAVY}" stroke-width="36" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="{GLASS}" stroke-width="17" stroke-linecap="round"/>'
    wall = f'<rect x="230" y="-400" width="110" height="400" rx="12" fill="#e58a5a" stroke="{NAVY}" stroke-width="13"/><path d="M236 -300 H334 M236 -200 H334 M236 -100 H334 M285 -394 V-306 M285 -194 V-106" stroke="#b8623a" stroke-width="7"/>'
    flower = (f'<g transform="translate(560 0)"><path d="M0 0 V-470" stroke="#2f8a4a" stroke-width="22"/><path d="M0 -200 q70 -70 120 -20 q-50 60 -120 40Z" fill="{GREEN}" stroke="{NAVY}" stroke-width="8"/>'
              + "".join(f'<ellipse cx="0" cy="-78" rx="34" ry="52" fill="{SUN}" stroke="{NAVY}" stroke-width="8" transform="translate(0 -548) rotate({a})"/>' for a in range(0, 360, 45)) + f'<circle cx="0" cy="-548" r="46" fill="#a8622a" stroke="{NAVY}" stroke-width="9"/></g>')
    return (f'<g id="{pid}">{at(-440, 0, pal(pid + "p"), .5)}{body}{mir(-58, -590, 58, -492)}{mir(-58, -262, 58, -164)}{wall}{flower}'
            f'{_beam(pid + "-p1", 470, -548, 30, -548)}{_beam(pid + "-p2", 0, -510, 0, -245)}{_beam(pid + "-p3", -30, -213, -330, -213, ACC)}</g>')
