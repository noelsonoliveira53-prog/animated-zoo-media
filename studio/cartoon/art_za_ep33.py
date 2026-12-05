"""Pictures for za_ep33 "Who Has the Biggest Ears in the Desert?" (Dec 5 2026). New props only: no character, place or older prop is drawn
differently (Sandy is art.py's calf, Mama art.py's camel, Milo art.py's, Finn the fennec fox is art_zc_ep12's "fennec" rig).

Props are drawn IN FRONT of the actors, so a sand hill hides the fox who stands behind it; only what is higher than the hill shows.
  hill(p, tone)      a round sand hill with its own outline, base at y = 0, 900 wide, 300 high (flat top from about x -200 to 200).
                     tone "day" | "dusk" | "night".
  denhill(p, tone)   the same hill with a round dark door on its right flank (the den): a fox who walks to the right from behind the hill
                     comes out by the door.
  footprints(p)      six little paw prints in a row going right, 150 apart, the first at 0 0: parts -f0 .. -f5.
  sandpuff(p)        little puffs of flying sand (digging), parts -a, -b, -c; anchored where the paws dig.
  earsboard(p)       picture board: a fennec fox's face with its two big ears and wavy heat lines going up out of the ears (part -heat);
                     anchored at the middle of the face, about 900 wide, from y -700 to y 160.
  denboard(p)        picture board: a cut through the sand. On top the hot sun and the hot sand; a tunnel goes down to a round den where a
                     little fox rests (parts -sun, -fox, -cool); anchored at the middle, about 1300 x 760.
  nightboard(p)      picture board: the night sky with the moon and stars, a sand hill with its door and a little fox outside
                     (parts -moon, -fox); anchored at the middle, about 1300 x 760.
"""
import random
import art, art2
import art_zc_ep12 as A12
from art import INK

TONES = {"day": ("#f0c878", "#d9a854", "#fbe3a8", "#6a4424"),
         "dusk": ("#d99a6a", "#b87a4e", "#f0bd8c", "#4a2c1c"),
         "night": ("#5a66b4", "#3c488e", "#8a96d8", "#161c44")}
DOME = "M-450 30 C-440 -250 -260 -300 0 -300 C260 -300 440 -250 450 30Z"


def hill(p, tone="day", door=False):
    fill, line, light, dark = TONES[tone]
    d = ""
    if door:
        d = (f'<path d="M196 30 C196 -150 384 -150 384 30Z" fill="{dark}" stroke="{line}" stroke-width="8" stroke-linejoin="round"/>'
             f'<path d="M222 30 C222 -112 358 -112 358 30Z" fill="#000" opacity=".28"/>')
    return (f'<g id="{p}"><path d="{DOME}" fill="{fill}" stroke="{line}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-250 -150 C-140 -240 80 -250 200 -200" stroke="{light}" stroke-width="18" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-330 -40 q60 -16 120 0 M-120 -90 q50 -14 100 0" stroke="{line}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>{d}</g>')


def denhill(p, tone="day"): return hill(p, tone, True)


def _paw(x, y, col):
    return (f'<ellipse cx="{x}" cy="{y}" rx="20" ry="15" fill="{col}"/>'
            + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="7.5" fill="{col}"/>' for dx, dy in ((-20, -22), (-7, -30), (8, -30), (21, -22))))


def footprints(p, col="#a8703a"):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-f{k}">{_paw(k * 150, (-1) ** k * 16, col)}</g>' for k in range(6)) + '</g>'


def sandpuff(p, col="#f0c878", line="#d9a854"):
    def blob(n, pts):
        return f'<g id="{p}-{n}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{line}" stroke-width="5"/>' for x, y, r in pts) + '</g>'
    return (f'<g id="{p}">' + blob("a", ((-60, -40, 22), (-96, -84, 15), (-130, -50, 11))) + blob("b", ((-30, -100, 18), (-70, -150, 12), (-10, -160, 9)))
            + blob("c", ((-150, -110, 13), (-190, -70, 9), (-120, -170, 8))) + '</g>')


def _panel(w, h, fill, rx=44):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="10"/>'


def _sun(r=70):
    rays = "".join(f'<path d="M0 {-r - 22} v-40" stroke="#ffb81f" stroke-width="14" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f'{rays}<circle r="{r}" fill="#ffd23f" stroke="#f0a020" stroke-width="7"/>'


def earsboard(p):
    heat = (f'<g id="{p}-heat"><g transform="translate(-250 -470) scale(.9)">{A12.heat_waves(p + "h1")}</g>'
            f'<g transform="translate(250 -470) scale(.9)">{A12.heat_waves(p + "h2")}</g></g>')
    return f'<g id="{p}">{heat}{A12.fox_face(p + "ff")}</g>'


def denboard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="250" fill="#9fdcff"/>'
    sand = (f'<rect x="{-W / 2}" y="-130" width="{W}" height="{H / 2 + 130}" fill="#e9b96a"/>'
            f'<path d="M{-W / 2} 60 C-300 90 300 30 {W / 2} 70 L{W / 2} 200 C300 170 -300 220 {-W / 2} 190Z" fill="#dda552" opacity=".7"/>'
            f'<path d="M{-W / 2} -130 H{W / 2}" stroke="#fbe3a8" stroke-width="18"/>')
    hot = "".join(f'<path d="M{x} -150 q20 -26 0 -52 q-20 -26 0 -52" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>' for x in (-560, -470, -60, 40, 140))
    tunnel = ('<path d="M330 -130 C320 0 240 80 120 120" stroke="#6a4424" stroke-width="120" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="-80" cy="150" rx="330" ry="170" fill="#6a4424"/>'
              '<ellipse cx="-80" cy="160" rx="300" ry="145" fill="#8a6038"/>')
    cool = (f'<g id="{p}-cool">' + "".join(f'<path d="M{x} {y} l0 44 M{x - 19} {y + 11} l38 22 M{x + 19} {y + 11} l-38 22" stroke="#bfe8ff" stroke-width="8" stroke-linecap="round"/>'
                                           for x, y in ((-330, 60), (150, 40))) + '</g>')
    fox = f'<g id="{p}-fox" transform="translate(-100 290) scale(.62)">{A12.fennec(p + "fx")}</g>'
    sun = f'<g id="{p}-sun" transform="translate(-380 -270)">{_sun(62)}</g>'
    frame = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{sky}{sand}{hot}{tunnel}{cool}{fox}{sun}</g>{frame}</g>'


def nightboard(p):
    W, H = 1300, 760
    r = random.Random(33)
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#1c2a66"/>'
    stars = "".join(f'<circle cx="{r.uniform(-620, 620):.0f}" cy="{r.uniform(-360, 60):.0f}" r="{r.choice((4, 5, 6))}" fill="#fff8d6" opacity="{r.uniform(.6, 1):.2f}"/>' for _ in range(34))
    moon = f'<g id="{p}-moon" transform="translate(-400 -200)"><circle r="130" fill="#fff6c9" opacity=".2"/><circle r="88" fill="#fff6c9"/><circle cx="-24" cy="-20" r="15" fill="#f0e3a4"/><circle cx="28" cy="24" r="10" fill="#f0e3a4"/></g>'
    ground = f'<path d="M{-W / 2} 230 C-300 200 300 250 {W / 2} 220 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#4a57a8"/>'
    den = f'<g transform="translate(300 240) scale(.75)">{hill(p + "hl", "night", True)}</g>'
    fox = f'<g id="{p}-fox" transform="translate(-180 300) scale(.8)">{A12.fennec(p + "fx")}</g>'
    frame = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{sky}{stars}{moon}{ground}{den}{fox}</g>{frame}</g>'
