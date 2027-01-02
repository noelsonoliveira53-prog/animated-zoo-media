"""Pictures for za_ep56 "Who Is Hopping Across the Desert at Night?" (Desert week, Dec 14 2026). One new rig (a jerboa), new props and
boards. No character, place or older prop is drawn differently (Sandy is art.py's calf, Mama art.py's camel, Milo art.py's; sandflat / rocky
are art_za_ep23's, hotdunes / cactusspot / dusk art_za_ep27's, night art.py's).

Looks read on Dec 14 2026 (quotes in episodes/za_ep56.py): "huge hind legs" (Animal Diversity Web), "Hind legs, typically four times longer
than forelegs" (DesertUSA), "very short arms" and "disproportionately long ears, and a long, powerful tail" (A-Z Animals), "The tail is very
long ... with a clump of hairs at the tip" (Animal Diversity Web). So: a small sandy rodent standing on two long back legs with long back
feet, tiny arms, big ears, a very long thin tail with a dark-and-white tuft at its tip. Cartoon choices (not from a page): the big round eye,
the smile, the exact shades, the pink nose and inner ears.

Kind (rig; side view facing right, feet at y = 0, about 430 tall with the ears, about 620 long with the tail):
  "jerboa"   parts: -all, -ear (both ears, round 40 -310), -tail (round -70 -120), -fl (near back leg), -fl2 (far back leg), -arm,
             -eye, -brow, -smile / -frown, -jaw (the little chin).
Props (drawn IN FRONT of the actors):
  hoptrack(p)    a row of 6 pairs of long little footprints along the sand, 1200 long from x 0 to the right; parts -k0 .. -k5 (one per pair).
  ball(p)        a red-and-yellow ball, about 180 across, anchored at its bottom; part -in (bounces).
  balldent(p)    a row of 3 round dents in the sand (where a ball bounced); parts -d0 .. -d2.
  hopper(p)      a little desert bush with a tiny green grasshopper on a twig, about 300 wide; parts -gh (the grasshopper).
  hopboard(p)    board drawing: a jerboa mid-hop over the sand with a dotted arc, its long back legs pointing back (parts -jb, -arc);
                 about 1300 wide, anchored at the ground line middle.
  dayboard(p)    picture board 1400 x 760, anchored at its middle: left, the hot sun and a jerboa asleep in its burrow under the sand (part -day);
                 right, the moon and stars and a jerboa hopping on the sand (part -night).
  tailboard(p)   picture board 1300 x 760, anchored at its middle: a jerboa standing up tall, its long tail on the ground like a prop, a
                 green arrow along the tail (part -tl) and a balance mark (part -bal).
  jerboa_thumb(p)  the thumbnail drawing: the jerboa mid-hop, legs back, tail out.
"""
import art, art2, kit
from art import eye

JB = {"body": "#e3b77c", "dark": "#c08a52", "light": "#fbeed6", "ear": "#f2a6a0", "nose": "#f08a8a", "tuft": "#3a2a20", "tip": "#fbf6ec",
      "line": "#4a2e16", "foot": "#f0cf9c"}


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def jerboa(pid, c=JB, hop=False):
    """hop=True: the legs stretched back (the mid-hop drawing for boards and the thumbnail)."""
    ln = c["line"]

    def leg(far, name):
        col = c["dark"] if far else c["body"]
        dx = -14 if far else 0
        if hop:
            thigh = f'<ellipse cx="{-30 + dx}" cy="-110" rx="66" ry="50" transform="rotate(30 {-30 + dx} -110)"/>'
            foot = f'<path d="M{-60 + dx} -80 L{-150 + dx} -30 L{-250 + dx} 10" stroke-width="30" stroke-linecap="round" fill="none"/>'
            foot2 = f'<path d="M{-60 + dx} -80 L{-150 + dx} -30 L{-250 + dx} 10" stroke="{c["foot"]}" stroke-width="16" stroke-linecap="round" fill="none"/>'
        else:
            thigh = f'<ellipse cx="{-20 + dx}" cy="-92" rx="70" ry="56"/>'
            foot = f'<path d="M{-40 + dx} -46 L{-30 + dx} -8 L{96 + dx} -4" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            foot2 = f'<path d="M{-40 + dx} -46 L{-30 + dx} -8 L{96 + dx} -4" stroke="{c["foot"]}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        return (f'<g id="{pid}-{name}"><g stroke="{ln}" fill="{ln}">{foot}</g>{foot2}'
                f'{_ol(thigh, ln, 7)}<g fill="{col}">{thigh}</g></g>')
    tail_d = "M-70 -120 C-170 -110 -280 -60 -400 -50 C-430 -48 -450 -50 -460 -54"
    tail = (f'<g id="{pid}-tail"><path d="{tail_d}" stroke="{ln}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="{tail_d}" stroke="{c["body"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-470" cy="-56" rx="52" ry="26" fill="{c["tuft"]}" stroke="{ln}" stroke-width="8" transform="rotate(8 -470 -56)"/>'
            f'<ellipse cx="-500" cy="-60" rx="22" ry="15" fill="{c["tip"]}" transform="rotate(8 -500 -60)"/></g>')
    body_d = "M-80 -120 C-90 -210 -20 -270 50 -250 C110 -232 120 -160 96 -110 C76 -66 10 -50 -30 -60 C-64 -70 -78 -92 -80 -120Z"
    body = (_ol(f'<path d="{body_d}"/>', ln, 8) + f'<path d="{body_d}" fill="{c["body"]}"/>'
            f'<path d="M30 -230 C90 -214 104 -160 86 -118 C66 -84 30 -76 10 -84 C40 -120 46 -180 30 -230Z" fill="{c["light"]}"/>')
    arm = (f'<g id="{pid}-arm"><path d="M70 -170 L104 -148 L112 -132" stroke="{ln}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
           f'<path d="M70 -170 L104 -148 L112 -132" stroke="{c["body"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>')
    ear_far = '<ellipse cx="10" cy="-352" rx="30" ry="86" transform="rotate(-30 10 -352)"/>'
    ear_near = '<ellipse cx="62" cy="-366" rx="32" ry="92" transform="rotate(-8 62 -366)"/>'
    ears = (f'<g id="{pid}-ear">{_ol(ear_far, ln, 7)}<g fill="{c["dark"]}">{ear_far}</g>'
            f'<ellipse cx="12" cy="-356" rx="15" ry="62" fill="{c["ear"]}" opacity=".7" transform="rotate(-30 12 -356)"/>'
            f'{_ol(ear_near, ln, 7)}<g fill="{c["body"]}">{ear_near}</g>'
            f'<ellipse cx="64" cy="-370" rx="17" ry="68" fill="{c["ear"]}" transform="rotate(-8 64 -370)"/></g>')
    head_d = "M10 -270 C10 -320 60 -336 100 -320 C130 -306 152 -284 158 -262 C160 -248 146 -240 126 -238 C100 -232 60 -230 36 -238 C16 -244 10 -256 10 -270Z"
    head = (_ol(f'<path d="{head_d}"/>', ln, 8) + f'<path d="{head_d}" fill="{c["body"]}"/>'
            f'<path d="M60 -236 C90 -232 120 -234 140 -242 C130 -252 100 -252 70 -248Z" fill="{c["light"]}"/>'
            f'<circle cx="158" cy="-266" r="11" fill="{c["nose"]}" stroke="{ln}" stroke-width="5"/>'
            f'<g id="{pid}-jaw"><path d="M110 -240 q18 6 34 0" stroke="{ln}" stroke-width="0" fill="none"/></g>'
            + "".join(f'<path d="M150 {y} l{dx} {dy}" stroke="{ln}" stroke-width="3" stroke-linecap="round" opacity=".7"/>' for y, dx, dy in ((-262, 60, -10), (-258, 64, 4), (-254, 56, 16)))
            + art2._mouth(pid, 130, -248, 22, ln, 5)
            + eye(f"{pid}-eye", 96, -284, 19, lid=c["body"]) + art2._brow(pid, 98, -312, 26, ln, 6))
    sh = '<ellipse cx="0" cy="4" rx="150" ry="12" fill="#000" opacity=".13"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-all">{leg(True, "fl2")}{tail}{body}{arm}{leg(False, "fl")}'
            f'<g id="{pid}-neck">{ears}{head}</g></g></g>')


art2.RIGS["jerboa"] = dict(build=lambda p: jerboa(p), neck="40 -230", tail="-70 -120", ear=None, legs={"fl": -20, "fl2": -34}, hip=-92,
                           jaw=("y", 3), eyes=["eye"], brows=["brow"])
kit.PT["jerboa"] = {"head": (90, -290), "eye": (96, -284), "body": (0, -150), "top": (50, -460), "tail": (-300, -70), "ears": (40, -380),
                    "legs": (0, -60), "feet": (0, 0), "all": (0, -200)}
kit.BOX["jerboa"] = (-530, 175, -462)


# ------------------------------------------------------------------ props
def _pair(col="#94602e"):
    """one pair of jerboa footprints seen from above and flattened: two long narrow feet side by side, three toe dots each"""
    one = lambda y: (f'<ellipse cx="0" cy="{y}" rx="34" ry="11" fill="{col}"/>'
                     + "".join(f'<circle cx="40" cy="{y + d}" r="6" fill="{col}"/>' for d in (-8, 0, 8)))
    return f'<g transform="scale(1.9 1.18)"><ellipse rx="70" ry="50" fill="#d9a868" opacity=".35"/>{one(-22)}{one(22)}</g>'


def hoptrack(p, n=6, step=260):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-k{k}" transform="translate({k * step} {(-10 if k % 2 else 10)})">{_pair()}</g>' for k in range(n)) + '</g>'


def ball(p):
    b = ('<circle cx="0" cy="-90" r="90" fill="#ff5a4a" stroke="#4a2e16" stroke-width="10"/>'
         '<path d="M-90 -90 C-40 -60 40 -60 90 -90 L90 -88 C40 -40 -40 -40 -90 -88Z" fill="#ffd23a"/>'
         '<path d="M-60 -156 C-20 -170 30 -168 64 -150" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="80" ry="12" fill="#000" opacity=".13"/><g id="{p}-in">{b}</g></g>'


def balldent(p, n=3, step=260):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-d{k}" transform="translate({k * step} 0)"><ellipse rx="64" ry="20" fill="#a8743c" opacity=".85"/>'
                                     f'<ellipse cy="-4" rx="44" ry="11" fill="#7a4e24" opacity=".8"/></g>' for k in range(n)) + '</g>'


def hopper(p):
    bush = ("".join(f'<path d="M0 0 C{x * .4:.0f} -60 {x * .8:.0f} -120 {x} {y}" stroke="#7a5a3a" stroke-width="12" fill="none" stroke-linecap="round"/>'
                    for x, y in ((-130, -170), (-60, -230), (20, -250), (100, -210), (150, -140)))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="#8ab04a" stroke="#4e6a2a" stroke-width="5" transform="rotate({r} {x} {y})"/>'
                      for x, y, r in ((-130, -176, -30), (-60, -236, -10), (20, -256, 0), (100, -216, 20), (150, -146, 30), (-90, -120, -20), (70, -140, 15))))
    gh = ('<g id="{p}-gh" transform="translate(30 -262)"><path d="M-38 0 C-20 -18 20 -18 38 -4 C20 8 -20 8 -38 0Z" fill="#5ab84a" stroke="#2e5a22" stroke-width="4"/>'
          '<path d="M-10 -6 L-40 -34 L-58 6" stroke="#2e5a22" stroke-width="5" fill="none" stroke-linejoin="round"/>'
          '<circle cx="30" cy="-6" r="5" fill="#1b1b1b"/><path d="M36 -12 q20 -26 40 -30 M32 -12 q10 -28 26 -38" stroke="#2e5a22" stroke-width="3" fill="none"/></g>').replace("{p}", p)
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="150" ry="14" fill="#000" opacity=".12"/>{bush}{gh}</g>'


def _panel(w, h, fill, rx=44):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#4a2e16" stroke-width="10"/>'


def _mini(pid, x, y, s, hop=False, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{jerboa(pid, hop=hop)}</g>'


def hopboard(p):
    arc = "".join(f'<circle cx="{x}" cy="{-1200 * ((x + 560) / 760) * (1 - (x + 560) / 760):.0f}" r="10" fill="#4a2e16" opacity=".5"/>'
                  for x in range(-490, 200, 70))
    return (f'<g id="{p}"><path d="M-650 0 H650" stroke="#c99a62" stroke-width="16" stroke-linecap="round"/>'
            f'<ellipse cx="-560" cy="6" rx="60" ry="14" fill="#c99a62"/><g id="{p}-arc">{arc}</g>'
            f'<g id="{p}-jb">{_mini(p + "j", 260, -170, .9, True)}</g></g>')


def _sun(x, y, r=60):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffc93a" stroke="#e8962a" stroke-width="8"/>'
            + "".join(f'<path d="M{x} {y - r - 18} v-30" stroke="#e8962a" stroke-width="10" stroke-linecap="round" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 45)))


def _moon(x, y, r=56):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff4c2" stroke="#d9c47a" stroke-width="6"/>'
            f'<circle cx="{x + r * .45:.0f}" cy="{y - r * .3:.0f}" r="{r * .8:.0f}" fill="#2c3470"/>')


def dayboard(p):
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff8d6"/>' for x, y in ((180, -300), (300, -250), (560, -310), (460, -200), (620, -180)))
    day = (f'<g id="{p}-day"><rect x="-680" y="-360" width="660" height="720" rx="36" fill="#ffe7a8"/>{_sun(-150, -250, 50)}'
           '<rect x="-680" y="-60" width="660" height="420" fill="#e8b46a"/><path d="M-680 -60 H-20" stroke="#c48a4a" stroke-width="10"/>'
           '<path d="M-470 -60 C-470 20 -420 80 -350 120" stroke="#a8743c" stroke-width="44" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-300" cy="170" rx="150" ry="100" fill="#a8743c"/><ellipse cx="-300" cy="170" rx="126" ry="78" fill="#8a5a2c"/>'
           f'<g transform="translate(-300 220) scale(.36)">{jerboa(p + "s")}</g>'
           '<text x="-200" y="80" font-size="60" font-family="Arial Black,Arial" fill="#4a2e16" opacity=".8">z</text>'
           '<text x="-160" y="30" font-size="76" font-family="Arial Black,Arial" fill="#4a2e16" opacity=".8">z</text></g>')
    night = (f'<g id="{p}-night"><rect x="20" y="-360" width="660" height="720" rx="36" fill="#2c3470"/>{_moon(520, -250)}{stars}'
             '<rect x="20" y="160" width="660" height="200" fill="#5a66b4"/><path d="M20 160 H680" stroke="#3c488e" stroke-width="10"/>'
             f'{_mini(p + "n", 340, 140, .5, True)}</g>')
    return f'<g id="{p}">{_panel(1420, 780, "#fffaf0")}{day}{night}</g>'


def tailboard(p):
    return (f'<g id="{p}">{_panel(1300, 760, "#fffaf0")}<rect x="-600" y="200" width="1200" height="150" rx="20" fill="#f0c878"/>'
            f'{_mini(p + "j", 200, 210, .95)}'
            f'<g id="{p}-tl"><path d="M120 120 C20 140 -100 170 -220 180" stroke="#3aa04a" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="40 26"/>'
            '<path d="M-200 150 L-250 182 L-196 206" stroke="#3aa04a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
            '<g id="{p}-bal" transform="translate(-320 -150)"><path d="M-130 0 H130" stroke="#4a2e16" stroke-width="16" stroke-linecap="round"/>'
            '<path d="M0 0 L-40 80 H40Z" fill="#ffb81f" stroke="#4a2e16" stroke-width="8" stroke-linejoin="round"/>'
            '<circle cx="-130" cy="-20" r="26" fill="#ff7ab8" stroke="#4a2e16" stroke-width="6"/><circle cx="130" cy="-20" r="26" fill="#ff7ab8" stroke="#4a2e16" stroke-width="6"/></g></g>').replace("{p}", p)


def jerboa_thumb(p):
    return f'<g id="{p}">{_mini(p + "j", 0, 0, 1.0, True)}</g>'
