"""Pictures for za_ep41 "Who Built the Tall Mud Tower?" (Savanna week, Dec 8 2026). A new place and new props only: no character, place or
older prop is drawn differently (Tumble is art2's calf as it is, Gigi is art_zc_ep11's giraffe rig, the savanna, the acacia, the water hole and the
bushy savanna are art2's, art_za_ep21's and art_za_ep28's places, used as they are).

Termites as drawn (Britannica, Termite: nests, read Dec 8 2026: "Workers are pale in colour, soft-bodied"; workers and soldiers "are wingless and
usually lack eyes"): pale cream, soft round bodies, a little tan head, no wings, NO EYES (only a small smile), two short feelers, six short legs.

Place (actors stand at y 930 like every savanna place):
  "moundplain"  the sunny savanna with one tall, bumpy red-brown termite mound on the right: base x 1250-1600 at y 935, top about (1420, 300),
                three little dark openings at its foot (1330, 905), (1440, 918), (1540, 902) (MOUTHS). It is drawn last in the place's near layer (the
                middle layer is covered by the near ground below y 840), so the actors stand in front of it.
Props (anchored as written; props are drawn IN FRONT of the actors):
  tpeek(p)      one tiny termite poking its head and feelers out of an opening: -t (hidden until shown). Anchored at the opening's middle.
  tline(p)      a line of seven tiny termites going up the mound's left side, each carrying a crumb of soil: -t0..-t6 (each hidden until shown),
                -all (march them with a small x/y tween). Anchored at the first opening (1330, 905) so it sits on the mound with p = that point.
  termite(p)    one big friendly termite for the boards (about 300 long): -body, -legs, -feel (feelers), -crumb (a crumb of soil held in its jaws, hidden).
  mound(p)      the mound alone for the boards (about 330 wide, 640 tall). Anchored at its foot.
  grownup(p)    a plain grown-up shape (a soft grey silhouette, no face) about 340 tall, for the "taller than a grown-up" board. Anchored at its feet.
  crowd(p)      many tiny termites on a patch of soil (a colony), about 700 wide. Anchored at its middle.
  knock(p)      three short curved "knock" lines. Anchored at the middle.
  soilpile(p)   a little pile of soil crumbs. Anchored at its foot.
  mound_thumb(p) the thumbnail mound (bigger, bolder). Anchored at its foot.
"""
import art, art2, kit
from art import INK

RED, RED_D, RED_L = "#c4683a", "#a4522c", "#dc8a56"
PALE, PALE_D, HEAD = "#f6e6c4", "#d9c094", "#d9a86a"
MOUTHS = ((1330, 905), (1440, 918), (1540, 902))


def _mound(s=1.0, holes=True, bold=False):
    """The mound around its foot at (0, 0): bumpy sides, a few spires, little openings at the foot."""
    w = 9 if not bold else 12
    out = (f'<path d="M-180 0 C-176 -90 -150 -170 -138 -260 C-128 -330 -120 -380 -92 -430 C-80 -470 -72 -540 -40 -600 C-28 -628 -8 -640 6 -632 '
           f'C30 -610 36 -560 48 -500 C58 -452 84 -420 96 -360 C104 -320 92 -300 104 -250 C118 -190 150 -150 160 -90 C166 -50 172 -20 180 0Z" '
           f'fill="{RED}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
           # a small spire on the left and one on the right
           f'<path d="M-120 -330 C-150 -360 -158 -420 -146 -460 C-136 -470 -126 -460 -118 -420 C-112 -390 -104 -360 -100 -350Z" fill="{RED}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
           f'<path d="M92 -300 C110 -330 118 -380 134 -396 C146 -390 146 -350 136 -310 C130 -290 120 -270 108 -262Z" fill="{RED}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
           f'<path d="M-30 -590 C-40 -480 -60 -360 -80 -200 C-90 -120 -96 -60 -100 0 L-150 0 C-140 -120 -120 -260 -96 -400 C-80 -480 -60 -560 -30 -590Z" fill="{RED_D}" opacity=".45"/>'
           f'<path d="M10 -600 C24 -540 30 -480 40 -430" stroke="{RED_L}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>'
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="{RED_L}" opacity=".7"/>' for x, y, r in
                     ((20, -380, 16), (-40, -300, 12), (60, -220, 14), (-70, -150, 13), (90, -120, 11), (0, -470, 10), (-20, -200, 9), (110, -60, 10), (-110, -60, 12)))
           + "".join(f'<path d="M{x - 14} {y} q14 -10 28 0" stroke="{RED_D}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in
                     ((-60, -420, ), (40, -320), (-30, -250), (70, -170), (-90, -100), (30, -110), (-10, -540))))
    if holes:
        out += "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="16" fill="#3a1e12"/><ellipse cx="{x}" cy="{y - 4}" rx="22" ry="7" fill="{RED_D}" opacity=".6"/>'
                       for x, y in ((-90, -30), (20, -17), (120, -33)))
    out += f'<ellipse cx="0" cy="4" rx="210" ry="18" fill="#b8924a" opacity=".55"/>'
    return f'<g transform="scale({s})">{out}</g>'


def bg_moundplain(p):
    far, mid, near = art2.bg_savanna(p)
    return far, mid, near + f'<g transform="translate(1420 935)">{_mound()}</g>'      # in the near layer: the mid layer sits behind the near ground, which hid the foot


art.BG.update({"moundplain": bg_moundplain})
art.PLACE.update({"moundplain": "the tall mud tower"})


# ------------------------------------------------------------------ termites
def _termite(k=1.0, crumb=False, legs=True):
    """One termite facing right, body centre at (0, 0), about 120 long at k = 1. No eyes (workers usually lack eyes)."""
    out = ""
    if legs:
        out += "".join(f'<path d="M{x} 6 l{dx} 26" stroke="{PALE_D}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, dx in ((-30, -10), (-6, -4), (18, 6)))
    out += (f'<ellipse cx="-34" cy="0" rx="34" ry="22" fill="{PALE}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="2" cy="-2" rx="18" ry="16" fill="{PALE}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-52 -6 q6 10 0 18 M-36 -10 q6 12 0 22" stroke="{PALE_D}" stroke-width="4" fill="none"/>'
            f'<path d="M36 -16 q14 -22 30 -24 M40 -12 q22 -10 34 -2" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<circle cx="34" cy="-4" r="18" fill="{HEAD}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M34 4 q8 6 14 0" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    if crumb:
        out += f'<circle cx="58" cy="2" r="11" fill="#8a4a26" stroke="{INK}" stroke-width="4"/>'
    return f'<g transform="scale({k})">{out}</g>'


def tpeek(p):
    """A termite's head, feelers and the top of its body coming up out of the opening (nothing below the hole's lip), drawn 1.6 times big so it reads."""
    head = (f'<g id="{p}-t" opacity="0"><g transform="scale(1.6)">'
            f'<ellipse cx="0" cy="-4" rx="12" ry="14" fill="{PALE}" stroke="{INK}" stroke-width="3.5"/>'
            f'<path d="M-4 -30 q-10 -14 -20 -16 M4 -30 q10 -14 20 -16" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-22" r="11" fill="{HEAD}" stroke="{INK}" stroke-width="3.5"/>'
            f'<path d="M-5 -18 q5 4 10 0" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/></g></g>')
    return f'<g id="{p}">{head}<ellipse cx="0" cy="8" rx="24" ry="10" fill="#3a1e12"/></g>'


# where the seven termites of the line sit, relative to the first opening (1330, 905): up the mound's left side
LINE = ((0, -6, -60), (-18, -70, -78), (-30, -140, -80), (-34, -214, -76), (-30, -290, -74), (-18, -362, -70), (-2, -430, -66))


def tline(p):
    ts = "".join(f'<g id="{p}-t{k}" opacity="0" transform="translate({x} {y}) rotate({r})">{_termite(.36, crumb=True)}</g>' for k, (x, y, r) in enumerate(LINE))
    return f'<g id="{p}"><g id="{p}-all">{ts}</g></g>'


def termite(p):
    legs = "".join(f'<path d="M{x} 30 l{dx} 70 l{dx * .6:.0f} 12" stroke="{PALE_D}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                   for x, dx in ((-120, -30), (-40, -10), (40, 16)))
    body = (f'<ellipse cx="-110" cy="0" rx="110" ry="70" fill="{PALE}" stroke="{INK}" stroke-width="9"/>'
            + "".join(f'<path d="M{x} -50 q16 50 0 100" stroke="{PALE_D}" stroke-width="7" fill="none"/>' for x in (-170, -120, -70))
            + f'<ellipse cx="10" cy="-6" rx="56" ry="50" fill="{PALE}" stroke="{INK}" stroke-width="9"/>'
            + f'<circle cx="104" cy="-16" r="62" fill="{HEAD}" stroke="{INK}" stroke-width="9"/>'
            + f'<path d="M92 14 q20 16 40 0" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="78" cy="2" rx="13" ry="8" fill="#ff8fb1" opacity=".55"/><ellipse cx="140" cy="2" rx="11" ry="7" fill="#ff8fb1" opacity=".55"/>'
            + f'<path d="M150 18 l26 8 M150 30 l22 14" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    feel = f'<g id="{p}-feel"><path d="M110 -74 q20 -60 70 -76 M130 -66 q50 -30 84 -16" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
    crumb = f'<g id="{p}-crumb" opacity="0"><circle cx="196" cy="34" r="30" fill="#8a4a26" stroke="{INK}" stroke-width="7"/><circle cx="186" cy="24" r="8" fill="#a8623a"/></g>'
    return f'<g id="{p}"><g id="{p}-legs">{legs}</g><g id="{p}-body">{body}</g>{feel}{crumb}</g>'


def mound(p): return f'<g id="{p}">{_mound(1.0, True)}</g>'


def mound_thumb(p): return f'<g id="{p}">{_mound(1.0, True, bold=True)}</g>'


def grownup(p):
    col = "#8d99ae"
    return (f'<g id="{p}"><circle cx="0" cy="-300" r="40" fill="{col}"/>'
            f'<path d="M-62 -240 Q0 -262 62 -240 L74 -120 L46 -120 L44 0 L10 0 L4 -110 L-4 -110 L-10 0 L-44 0 L-46 -120 L-74 -120Z" fill="{col}"/></g>')


def crowd(p):
    import random
    rnd = random.Random(41)
    out = f'<ellipse cx="0" cy="30" rx="370" ry="70" fill="#a8623a" stroke="{INK}" stroke-width="7"/><ellipse cx="0" cy="20" rx="330" ry="46" fill="#bb7448"/>'
    for k in range(26):
        x = rnd.uniform(-300, 300); y = rnd.uniform(-10, 50); r = rnd.choice((-20, -10, 0, 10, 20, 170, 180, 190))
        out += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r})">{_termite(.42, crumb=k % 4 == 0)}</g>'
    return f'<g id="{p}">{out}</g>'


def knock(p):
    return (f'<g id="{p}">' + "".join(f'<path d="M{x} {y} q{dx} {dy} 0 {dy * 2}" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/>'
                                      for x, y, dx, dy in ((0, -60, 30, 30), (36, -80, 44, 50), (74, -100, 58, 70))) + '</g>')


def soilpile(p):
    return (f'<g id="{p}"><path d="M-110 0 C-80 -60 -30 -96 0 -96 C30 -96 80 -60 110 0Z" fill="#8a4a26" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a8623a"/>' for x, y, r in ((-40, -40, 12), (10, -70, 10), (50, -30, 14), (-10, -20, 9))) + '</g>')
