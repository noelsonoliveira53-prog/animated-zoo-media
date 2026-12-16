"""Pictures for zc_ep50 "What Does a Pig Do With Its Snout?" (Farm week, Dec 16 2026). One new character drawing and new props only: no
character, place or older prop is drawn differently (Clover is art2.lamb as it is; "farm_dawn", "farm", "puddletrack", "nook", "meadow" are the
existing places, used as they are; the pig of za_ep45 (art_za_ep45.pig, a prop with no voice) is not changed).

Rosie the pig (a rig, so she can speak; the same look as art_za_ep45's pig: its colours PIG, the round body, the round head with a flat snout,
the floppy ear, the curly tail; here without mud). From the sources read Dec 16 2026: the snout ends in "the flat disc of cartilage"
(FarmHealthOnline) / "large round disk" (Almanac); "The pig's nostrils are on its leathery snout" (National Geographic Kids). Cartoon choices,
not read at a source: the colours, the face, the bow-less plain look.
  "rosie"       side view, facing right, feet on y = 0, about 560 wide and 330 tall at scale 1. Parts: -tail, legs -fl -bl -fl2 -bl2, -neck (the
                head: -ear, -eye, -brow, -jaw, -smile / -frown, -snout, -dirt: soil on the tip of the snout, hidden), so the engine moves her like a
                four-legged rig. Her head turns down about "120 -190" (the neck point).
  "rosie_root"  the same, head down, the snout's disc on the ground at about (262, -30): rooting. -dig wraps the head (wiggle it a little).
Props:
  snoutboard(p) board drawing: Rosie's snout seen from the front, very big: the flat, round disc (-disc), two nostrils (-nl, -nr: flare them
                with scaleX), the face round it with two small eyes at the top. About 900 wide and 760 tall, anchored at the disc's middle.
  soil(p)       five clods of soil flying up (-d0..-d4, hidden: art_za_ep45.flymud's drops in soil colours). Anchored where they start.
  pile(p)       a little heap of turned soil with a dug hole beside it; -heap grows (scaleY from 0, transformOrigin 50% 100%). Anchored on the ground.
  hard(p)       a patch of hard, dry, cracked ground with pebbles (the track packed hard). Anchored on the ground at its middle; about 620 wide.
  worm(p)       a little pink earthworm, -w wiggles (rotate about its middle), about 200 long. Anchored at its middle.
  root(p)       a fat, sweet root: a round orange-brown root with thin root hairs and a little green top. About 260 wide, anchored at its middle.
  leaves(p)     a heap of fallen leaves (-l0..-l5: each leaf, so they can scatter). About 520 wide, anchored on the ground.
  whiff(p)      art_zc_ep08.nose_waves (three smell lines), as drawn.
  rosiethumb(p) thumbnail: Rosie's head very big, snout down in the soil, clods flying, smell lines. About 1000 wide.
"""
import art, art2, kit
from art import eye, INK
from art2 import _brow, _mouth
import art_za_ep45 as A45, art_zc_ep08 as A08

PIG = A45.PIG
SOIL = ("#8a5a34", "#6a4226", "#a8774a")


def _head(p, c, x=190, y=-220, r=100):
    ln = c["line"]
    far_ear = f'<path d="M{x + 30} {y - 84} C{x + 30} {y - 150} {x + 80} {y - 140} {x + 76} {y - 70}Z" fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
    ear = (f'<g id="{p}-ear"><path d="M{x - 50} {y - 70} C{x - 90} {y - 150} {x - 20} {y - 160} {x + 6} {y - 92} C{x - 10} {y - 76} {x - 30} {y - 66} {x - 50} {y - 70}Z" '
           f'fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/></g>')
    jaw = (f'<g id="{p}-jaw" opacity="0"><path d="M{x + 28} {y + 50} q26 34 56 4 q-6 34 -30 34 q-22 0 -26 -38Z" fill="#b8506a" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>')
    snout = (f'<g id="{p}-snout"><ellipse cx="{x + 92}" cy="{y + 14}" rx="40" ry="48" fill="{c["snout"]}" stroke="{ln}" stroke-width="8"/>'
             f'<ellipse cx="{x + 86}" cy="{y + 2}" rx="7" ry="11" fill="{ln}"/><ellipse cx="{x + 106}" cy="{y + 2}" rx="7" ry="11" fill="{ln}"/>'
             f'<g id="{p}-dirt" opacity="0"><path d="M{x + 60} {y + 40} q20 22 52 18 q14 -4 18 -20 q-10 16 -34 12 q-20 -2 -36 -10Z" fill="{SOIL[0]}"/>'
             f'<circle cx="{x + 120}" cy="{y + 22}" r="7" fill="{SOIL[0]}"/><circle cx="{x + 70}" cy="{y + 28}" r="6" fill="{SOIL[0]}"/></g></g>')
    ey = eye(f"{p}-eye", x + 24, y - 26, 24, lid=c["fill"])
    cheek = f'<ellipse cx="{x + 14}" cy="{y + 30}" rx="18" ry="11" fill="#ff7fa2" opacity=".55"/>'
    return (far_ear + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/>' + ear + ey
            + _brow(p, x + 24, y - 62, 42, ln, 7) + jaw + _mouth(p, x + 50, y + 50, 44, ln, 6) + cheek + snout)


def rosie(p, c=PIG, down=0):
    ln = c["line"]

    def leg(x, far, name):
        col = c["dark"] if far else c["fill"]
        return (f'<g id="{p}-{name}"><rect x="{x - 26}" y="-120" width="52" height="118" rx="20" fill="{col}" stroke="{ln}" stroke-width="8"/>'
                f'<path d="M{x - 26} -22 h52 v10 q0 12 -12 12 h-28 q-12 0 -12 -12Z" fill="{c["hoof"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>')
    body = (f'<ellipse cx="-20" cy="-180" rx="210" ry="122" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/>'
            f'<ellipse cx="-30" cy="-214" rx="150" ry="60" fill="{c["light"]}" opacity=".7"/>')
    sh = '<ellipse cx="0" cy="4" rx="250" ry="16" fill="#000" opacity=".12"/>'
    head = _head(p, c)
    if down: head = f'<g id="{p}-dig" transform="translate(20 70) rotate({down} 120 -190)">{head}</g>'
    return (f'<g id="{p}">{sh}{A45._tail(p, c, -222, -200)}{leg(-150, True, "bl2")}{leg(60, True, "fl2")}{body}{leg(-100, False, "bl")}{leg(110, False, "fl")}'
            f'<g id="{p}-neck">{head}</g></g>')


def rosie_root(p): return rosie(p, down=40)


art2.RIGS.update({
    "rosie": dict(build=lambda p: rosie(p), neck="120 -190", tail="-222 -200", ear="150 -290", legs={"fl": 110, "bl": -100, "fl2": 60, "bl2": -150},
                  hip=-120, jaw=("y", 6), eyes=["eye"], brows=["brow"]),
    "rosie_root": dict(build=rosie_root, neck="120 -190", tail="-222 -200", ear="150 -290", legs={"fl": 110, "bl": -100, "fl2": 60, "bl2": -150},
                       hip=-120, jaw=("y", 6), eyes=["eye"], brows=["brow"]),
})
kit.PT.update({"rosie": {"head": (190, -220), "eye": (214, -246), "body": (-10, -180), "top": (190, -330), "nose": (282, -206), "mouth": (240, -170), "feet": (0, 0), "all": (20, -170)},
               "rosie_root": {"head": (200, -130), "eye": (230, -150), "body": (-10, -180), "top": (60, -310), "nose": (262, -40), "mouth": (220, -60), "feet": (0, 0), "all": (20, -160)}})
kit.BOX.update({"rosie": (-280, 330, -340), "rosie_root": (-280, 330, -310)})


# ================================================================== props
def snoutboard(p):
    c = PIG; ln = c["line"]
    face = (f'<ellipse cx="0" cy="-120" rx="440" ry="380" fill="{c["fill"]}" stroke="{ln}" stroke-width="14"/>'
            f'<ellipse cx="-150" cy="-330" rx="60" ry="60" fill="#fff" stroke="{ln}" stroke-width="10"/><circle cx="-140" cy="-322" r="30" fill="#3a2320"/><circle cx="-128" cy="-334" r="10" fill="#fff"/>'
            f'<ellipse cx="150" cy="-330" rx="60" ry="60" fill="#fff" stroke="{ln}" stroke-width="10"/><circle cx="140" cy="-322" r="30" fill="#3a2320"/><circle cx="128" cy="-334" r="10" fill="#fff"/>'
            f'<ellipse cx="-250" cy="-120" rx="50" ry="30" fill="#ff7fa2" opacity=".5"/><ellipse cx="250" cy="-120" rx="50" ry="30" fill="#ff7fa2" opacity=".5"/>')
    disc = (f'<g id="{p}-disc"><ellipse cx="0" cy="0" rx="250" ry="190" fill="{c["snout"]}" stroke="{ln}" stroke-width="14"/>'
            f'<ellipse cx="-30" cy="-60" rx="150" ry="60" fill="#fff" opacity=".25"/>'
            f'<g transform="translate(-90 10)"><ellipse id="{p}-nl" rx="44" ry="80" fill="{ln}"/></g>'
            f'<g transform="translate(90 10)"><ellipse id="{p}-nr" rx="44" ry="80" fill="{ln}"/></g></g>')
    return f'<g id="{p}">{face}{disc}</g>'


def soil(p):
    d = lambda k, x, s: (f'<g transform="translate({x} 0)"><g id="{p}-d{k}" opacity="0"><g transform="scale({s})"><path d="M-26 -10 q-6 -26 20 -30 q30 -6 34 18 q4 26 -24 28 q-26 2 -30 -16Z" '
                         f'fill="{SOIL[0]}" stroke="{SOIL[1]}" stroke-width="6"/></g></g></g>')
    return f'<g id="{p}">' + "".join(d(k, x, s) for k, (x, s) in enumerate(((-120, .9), (-50, 1.2), (10, .8), (70, 1.3), (140, 1.0)))) + '</g>'


def pile(p):
    hole = f'<ellipse cx="-150" cy="0" rx="130" ry="26" fill="{SOIL[1]}"/><ellipse cx="-150" cy="-4" rx="110" ry="16" fill="#4a2e1a"/>'
    heap = (f'<g id="{p}-heap"><path d="M-20 4 Q20 -110 110 -116 Q200 -110 240 4Z" fill="{SOIL[0]}" stroke="{SOIL[1]}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="60" cy="-50" r="14" fill="{SOIL[2]}"/><circle cx="150" cy="-80" r="11" fill="{SOIL[2]}"/><circle cx="180" cy="-30" r="9" fill="{SOIL[1]}"/></g>')
    return f'<g id="{p}">{hole}{heap}</g>'


def hard(p):
    cr = "M-200 -6 l50 -10 l30 8 l60 -12 M-40 4 l40 -14 l50 6 M90 -4 l60 -10 l40 8"
    peb = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="#b9aa98" stroke="#7d6e60" stroke-width="5"/>' for x, y, r in ((-230, -8, 16), (-80, 6, 12), (40, -10, 18), (190, 2, 14), (260, -12, 10)))
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="320" ry="40" fill="#d9b98c"/><ellipse cx="0" cy="-2" rx="300" ry="32" fill="#e6c89c"/>'
            f'<path d="{cr}" stroke="#a88a62" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{peb}</g>')


def worm(p):
    return (f'<g id="{p}"><g id="{p}-w"><path d="M-90 0 C-60 -40 -20 30 10 -10 C40 -50 70 10 95 -16" stroke="#c46a7a" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="M-90 0 C-60 -40 -20 30 10 -10 C40 -50 70 10 95 -16" stroke="#f29aa8" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<circle cx="88" cy="-22" r="4" fill="#3a2320"/><path d="M-40 -8 l0 14 M-10 4 l0 14 M30 -24 l0 14" stroke="#c46a7a" stroke-width="4"/></g></g>')


def root(p):
    hairs = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#a86a3c" stroke-width="5" stroke-linecap="round"/>' for x, y, dx, dy in
                    ((-90, 20, -20, 18), (-40, 50, -6, 26), (20, 54, 6, 26), (80, 30, 22, 16), (120, -10, 30, 4)))
    top = ('<path d="M-60 -60 q-30 -70 -10 -100 q20 30 16 90Z M-40 -64 q10 -80 40 -96 q4 40 -20 96Z" fill="#5fbf4a" stroke="#2e7a30" stroke-width="6" stroke-linejoin="round"/>')
    return (f'<g id="{p}">{hairs}{top}<path d="M-130 -10 C-130 -70 -40 -76 40 -60 C120 -44 150 -10 150 10 C150 40 80 60 0 56 C-80 52 -130 40 -130 -10Z" '
            f'fill="#e8894a" stroke="#8a4a24" stroke-width="9"/><path d="M-80 -30 q40 -14 90 -6 M-40 20 q40 8 80 0" stroke="#c66a34" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-60" cy="-36" rx="34" ry="12" fill="#fff" opacity=".3"/></g>')


def leaves(p):
    cols = ("#e8892e", "#c95a2a", "#e8b23a", "#b8732e", "#d8682a", "#e0a03a")
    lf = lambda k, x, y, a: (f'<g id="{p}-l{k}"><g transform="translate({x} {y}) rotate({a})"><path d="M-60 0 C-30 -34 30 -34 60 0 C30 34 -30 34 -60 0Z" fill="{cols[k]}" stroke="#7a4420" stroke-width="6"/>'
                             f'<path d="M-56 0 H56" stroke="#7a4420" stroke-width="4"/></g></g>')
    return (f'<g id="{p}"><path d="M-260 4 Q0 -120 260 4Z" fill="#c98a3e" stroke="#7a4420" stroke-width="7"/>'
            + "".join(lf(k, x, y, a) for k, (x, y, a) in enumerate(((-170, -20, -10), (-80, -60, 20), (20, -80, -6), (110, -50, 30), (190, -18, -20), (-10, -30, 8)))) + '</g>')


def whiff(p): return A08.nose_waves(p)


def rosiethumb(p):
    big = f'<g transform="translate(-330 20) scale(2.0)">{rosie(p + "r", down=40)}</g>'
    clods = "".join(f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -10 q-6 -26 20 -30 q30 -6 34 18 q4 26 -24 28 q-26 2 -30 -16Z" fill="{SOIL[0]}" stroke="{SOIL[1]}" stroke-width="6"/></g>'
                    for x, y, s in ((420, -200, 2.4), (560, -60, 2.0), (330, -360, 1.8), (600, -300, 1.6), (480, -470, 1.3)))
    ground = f'<path d="M-2400 10 Q0 -30 2400 10 L2400 900 L-2400 900Z" fill="{SOIL[0]}"/><path d="M120 14 Q320 -80 560 14Z" fill="{SOIL[1]}"/>'
    waves = f'<g transform="translate(380 -40) scale(2.0)">{A08.nose_waves(p + "w")}</g>'
    return f'<g id="{p}">{ground}{big}{clods}{waves}</g>'
