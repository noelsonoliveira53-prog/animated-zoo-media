"""Pictures for za_ep38 "Who Carries a House Across the Desert?" (Dec 7 2026). New props only: no character, place or older prop is drawn
differently (Sandy is art.py's calf, Mama art.py's camel, Milo art.py's; the desert places are art_za_ep23 / art_za_ep27's, the sand hills
and the sand puffs art_za_ep33's).

Props (drawn IN FRONT of the actors, like every prop):
  tortoise(p)   a desert tortoise, side view, facing RIGHT; (0, 0) is the sand under the middle of its shell. About 400 wide with head and
                tail out, 240 tall (the shell's top at y -200, the head's top at y -140). It is drawn with head and legs OUT. Nested groups:
                  #<p>-walk  move it along the sand (x);
                  #<p>-drop  y +16 sets the shell down on the sand when the legs are in;
                  #<p>-head  the neck and head: x -130 pulls the head into the shell (drawn behind the shell, so it is hidden there);
                  #<p>-legs  the four legs: y -40 pulls them in;  #<p>-tail the tail: x 50 pulls it in;  #<p>-fl the near front leg (rotate it about svgOrigin "86 -48" to dig);
                  #<p>-eye   art.eye (pupil and lid).
                IN = head x -130, legs y -40, tail x 50, drop y 16: then it is a round, bumpy "rock" with no face (the story's mystery).
  tortoise_l(p) the same, facing LEFT (a mirror inside the prop; the part names are the same, so x -130 still pulls the head in).
  tracks(p)     tortoise tracks in the sand: six little pairs of claw marks in a row going right, 110 apart, the first at 0 0: parts -f0 .. -f5.
  oldspot(p)    a soft round dent in the sand where the "rock" sat yesterday, with a little dotted line leading right; anchored at the dent's middle.
  shovel(p)     a little garden shovel (blade down), about 120 wide and 330 tall, anchored at the blade's tip.
  burrowboard(p) picture board: a cut through the sand; the hot sun on top, a sloping tunnel down to a round room where the tortoise rests in
                the cool (parts -sun, -tt, -cool); about 1300 x 760, anchored at the middle.
"""
import art
from art import INK, eye

SHELL, SHELL_L, SHELL_D, SCUTE = "#a9823f", "#c9a25a", "#7a5a26", "#5c421c"
SKIN, SKIN_D, SKIN_L = "#b7a47c", "#8c7a54", "#d4c49e"


def _leg(x, near=True, pid=None):
    c = SKIN if near else SKIN_D
    nails = "".join(f'<path d="M{x + dx} -2 l{6 if near else 4} 10" stroke="#4a3a20" stroke-width="5" stroke-linecap="round"/>' for dx in (-14, -2, 10))
    g = (f'<path d="M{x - 24} -64 C{x - 26} -30 {x - 28} -10 {x - 24} 0 L{x + 22} 0 C{x + 26} -10 {x + 24} -30 {x + 22} -64Z" fill="{c}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<path d="M{x - 14} -40 q8 4 16 0 M{x - 10} -22 q8 4 16 0" stroke="{SKIN_D if near else "#6e6040"}" stroke-width="4" fill="none" stroke-linecap="round"/>{nails}')
    return f'<g id="{pid}">{g}</g>' if pid else g


def _body(p):
    legs = (f'<g id="{p}-legs">{_leg(-62, False)}{_leg(56, False)}{_leg(-96, True)}{_leg(86, True, p + "-fl")}</g>')
    tail = f'<g id="{p}-tail"><path d="M-140 -46 L-186 -30 L-138 -24Z" fill="{SKIN}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
    head = (f'<g id="{p}-head">'
            f'<path d="M84 -92 C120 -112 150 -118 170 -112 L176 -64 C150 -62 116 -56 84 -50Z" fill="{SKIN}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M112 -92 q10 12 0 30 M134 -98 q10 14 0 34" stroke="{SKIN_D}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="190" cy="-98" rx="52" ry="40" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="206" cy="-118" rx="22" ry="10" fill="{SKIN_L}" opacity=".7"/>'
            + eye(f"{p}-eye", 200, -108, 12, iris="#3a2a14", lid=SKIN) +
            f'<path d="M206 -80 q18 6 34 -6" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="236" cy="-100" r="3.5" fill="{INK}"/></g>')
    dome = "M-152 -26 C-156 -150 -80 -204 0 -204 C80 -204 156 -150 152 -26Z"
    shell = (f'<path d="{dome}" fill="{SHELL}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
             # the scutes: a middle row of three, a lower row of four, the rim
             f'<path d="M-40 -186 L40 -186 L58 -136 L0 -112 L-58 -136Z" fill="{SHELL_L}" stroke="{SCUTE}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-58 -136 L0 -112 L0 -60 L-66 -60 L-96 -100Z" fill="{SHELL_L}" stroke="{SCUTE}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M58 -136 L0 -112 L0 -60 L66 -60 L96 -100Z" fill="{SHELL_L}" stroke="{SCUTE}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-40 -186 L-58 -136 L-96 -100 L-128 -112 C-110 -160 -80 -180 -40 -186Z" fill="{SHELL}" stroke="{SCUTE}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M40 -186 L58 -136 L96 -100 L128 -112 C110 -160 80 -180 40 -186Z" fill="{SHELL}" stroke="{SCUTE}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-150 -56 C-60 -64 60 -64 150 -56 L152 -26 C60 -34 -60 -34 -152 -26Z" fill="{SHELL_D}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             + "".join(f'<path d="M{x} -60 L{x} -30" stroke="{SCUTE}" stroke-width="5"/>' for x in (-110, -66, -22, 22, 66, 110))
             + f'<path d="M-30 -172 C10 -180 40 -176 54 -166" stroke="#e6c47e" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
             f'<path d="{dome}" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>')
    return f'<g id="{p}-walk"><g id="{p}-drop">{legs}{tail}{head}{shell}</g></g>'


def tortoise(p):
    return f'<g id="{p}">{_body(p)}</g>'


def tortoise_l(p):
    return f'<g id="{p}"><g transform="scale(-1 1)">{_body(p)}</g></g>'


def _mark(x, y, col):
    return "".join(f'<path d="M{x + dx} {y} l10 -16 M{x + dx + 10} {y + 2} l10 -16 M{x + dx + 20} {y + 4} l10 -16" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
                   for dx in (0,)) + f'<ellipse cx="{x + 14}" cy="{y + 4}" rx="22" ry="8" fill="{col}" opacity=".45"/>'


def tracks(p, col="#a8703a"):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-f{k}">{_mark(k * 110, -26, col)}{_mark(k * 110 + 40, 26, col)}</g>' for k in range(6)) + '</g>'


def oldspot(p, col="#d9a854"):
    dots = "".join(f'<circle cx="{x}" cy="{abs(x - 330) * -0.03:.0f}" r="9" fill="{col}"/>' for x in range(170, 640, 52))
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="150" ry="34" fill="{col}" opacity=".9"/>'
            f'<ellipse cx="0" cy="6" rx="122" ry="22" fill="#c48f3e" opacity=".55"/>{dots}</g>')


def shovel(p):
    return (f'<g id="{p}"><path d="M0 0 C-60 -20 -66 -90 -56 -130 L56 -130 C66 -90 60 -20 0 0Z" fill="#b8c4d0" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-30 -112 C-34 -80 -30 -50 -14 -30" stroke="#e8f0f6" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<rect x="-14" y="-300" width="28" height="176" rx="8" fill="#c8843a" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-46 -300 L46 -300 L46 -280 C46 -330 -46 -330 -46 -280Z" fill="#c8843a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/></g>')


def _sun(r=62):
    rays = "".join(f'<path d="M0 {-r - 22} v-40" stroke="#ffb81f" stroke-width="14" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f'{rays}<circle r="{r}" fill="#ffd23f" stroke="#f0a020" stroke-width="7"/>'


def burrowboard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="250" fill="#9fdcff"/>'
    sand = (f'<rect x="{-W / 2}" y="-130" width="{W}" height="{H / 2 + 130}" fill="#e9b96a"/>'
            f'<path d="M{-W / 2} 60 C-300 90 300 30 {W / 2} 70 L{W / 2} 200 C300 170 -300 220 {-W / 2} 190Z" fill="#dda552" opacity=".7"/>'
            f'<path d="M{-W / 2} -130 H{W / 2}" stroke="#fbe3a8" stroke-width="18"/>')
    hot = "".join(f'<path d="M{x} -150 q20 -26 0 -52 q-20 -26 0 -52" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>' for x in (-560, -470, -60, 40, 140))
    tunnel = ('<path d="M400 -130 C380 -20 260 70 120 110" stroke="#6a4424" stroke-width="150" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="-90" cy="160" rx="330" ry="160" fill="#6a4424"/>'
              '<ellipse cx="-90" cy="170" rx="300" ry="136" fill="#8a6038"/>')
    cool = (f'<g id="{p}-cool">' + "".join(f'<path d="M{x} {y} l0 44 M{x - 19} {y + 11} l38 22 M{x + 19} {y + 11} l-38 22" stroke="#bfe8ff" stroke-width="8" stroke-linecap="round"/>'
                                           for x, y in ((-340, 70), (160, 50))) + '</g>')
    tt = f'<g id="{p}-tt" transform="translate(-110 270) scale(.78)">{tortoise(p + "t")}</g>'
    sun = f'<g id="{p}-sun" transform="translate(-400 -270)">{_sun()}</g>'
    frame = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{sky}{sand}{hot}{tunnel}{cool}{tt}{sun}</g>{frame}</g>'
