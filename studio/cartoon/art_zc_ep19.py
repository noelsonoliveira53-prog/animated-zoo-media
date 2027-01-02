"""Art for zc_ep19 "What Do Sea Turtles Eat?" (Nov 29 2026): two more sea turtles drawn on Tula's rig (art2.turtle) in their own colours (a
dark leatherback with white spots and long ridges on its shell, an amber hawksbill with a narrow pointy beak), a rock with algae patches that
can be scraped off, a big close-up of Tula's head with the zigzag edge of her beak, a soft pink jellyfish, a tube sponge, a seagrass and algae
board, a plate of each turtle's lunch for the recap. Tula is the existing rig ("turtle", art2.py). Same hand as art.py / art2.py: flat fills, one
dark outline round every part. Nothing here changes an existing character, prop or place."""
import art, art2, kit
from art import INK

LB = {"shell": "#4a5870", "dark": "#2e3a4e", "skin": "#7a8aa3", "line": "#1e2636", "belly": "#e3e7ef"}      # leatherback
HB = {"shell": "#c98a3a", "dark": "#6e3f1a", "skin": "#e0bf82", "line": "#4a2a10", "belly": "#f4e3b8"}      # hawksbill
_HI = '<path d="M-120 -260 Q-40 -320 60 -318" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".35"/>'
_CHEEK = '<ellipse cx="296" cy="-150" rx="14" ry="8" fill="#ff8fb1" opacity=".6"/>'


def leatherback(pid):
    """A leatherback sea turtle: Tula's rig in dark blue-grey with white spots and three long ridges along its shell."""
    s = art2.turtle(pid, LB)
    ridges = "".join(f'<path d="{d}" stroke="#9fb0c8" stroke-width="10" fill="none" stroke-linecap="round"/>' for d in
                     ("M-170 -170 Q-20 -330 180 -176", "M-110 -160 Q-10 -280 120 -166", "M-150 -200 Q-30 -300 150 -210"))
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in
                    ((-90, -230, 10), (-20, -270, 8), (60, -250, 11), (110, -200, 8), (-130, -180, 7), (20, -200, 9)))
    s = s.replace(_HI, _HI + ridges + spots, 1)
    return s.replace(_CHEEK, _CHEEK + '<circle cx="240" cy="-150" r="7" fill="#fff" opacity=".8"/><circle cx="214" cy="-196" r="6" fill="#fff" opacity=".8"/>', 1)


def hawksbill(pid):
    """A hawksbill sea turtle: Tula's rig in amber with brown plates and a narrow, pointy beak (-beak) at the front of its head."""
    s = art2.turtle(pid, HB)
    flecks = "".join(f'<path d="M{x} {y} l18 -26 l14 22Z" fill="#7a4a20" opacity=".55"/>' for x, y in ((-100, -220), (-30, -260), (50, -240), (110, -196), (-150, -176)))
    s = s.replace(_HI, _HI + flecks, 1)
    beak = (f'<g id="{pid}-beak"><path d="M326 -176 C350 -170 378 -156 392 -134 C372 -134 350 -132 330 -130Z" fill="#f2d28a" stroke="{HB["line"]}" stroke-width="7" stroke-linejoin="round"/></g>')
    return s.replace(_CHEEK, _CHEEK + beak, 1)


art2.RIGS["leatherback"] = dict(build=lambda p: leatherback(p), neck="180 -170", tail=None, ear=None, legs=None, hip=0, jaw=("y", 9), eyes=["eye"], brows=["brow"])
art2.RIGS["hawksbill"] = dict(build=lambda p: hawksbill(p), neck="180 -170", tail=None, ear=None, legs=None, hip=0, jaw=("y", 9), eyes=["eye"], brows=["brow"])
for _k in ("leatherback", "hawksbill"):
    kit.PT[_k] = dict(kit.PT["turtle"]); kit.BOX[_k] = kit.BOX["turtle"]
kit.PT["hawksbill"]["beak"] = (360, -150)


def algae_rock(pid, w=560):
    """A grey rock with soft green algae patches on top (-a0..-a4, each can be scraped off) and scrape lines (-scr, hidden). Base at y = 0."""
    rock = (f'<path d="M{-w / 2} 0 C{-w / 2} -170 {-w * .25:.0f} -260 0 -260 C{w * .3:.0f} -260 {w / 2} -160 {w / 2} 0Z" fill="#8d93ad" stroke="#5a6480" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{-w * .3:.0f} -170 q60 -50 130 -30" stroke="#aab0c8" stroke-width="12" fill="none" stroke-linecap="round"/>')
    pts = ((-170, -180, 70), (-60, -240, 64), (60, -246, 70), (170, -190, 62), (0, -150, 56))
    alg = "".join(f'<g id="{pid}-a{k}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="#4fbf6a" stroke="#2f8a4a" stroke-width="7"/>'
                  f'<circle cx="{x - r * .3:.0f}" cy="{y - 6}" r="{r * .16:.0f}" fill="#7fe08f"/><circle cx="{x + r * .3:.0f}" cy="{y + 4}" r="{r * .12:.0f}" fill="#7fe08f"/></g>'
                  for k, (x, y, r) in enumerate(pts))
    scr = f'<g id="{pid}-scr" opacity="0">' + "".join(f'<path d="M{x} -235 l40 50" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".8"/>' for x in (-90, -40, 10)) + '</g>'
    return f'<g id="{pid}">{rock}{alg}{scr}</g>'


def beak_close(pid):
    """A big close-up of Tula's head, side view, facing right, mouth shut: NO teeth, a hard beak whose bottom edge is a fine zigzag (-zig, drawn
    bright yellow so it can pulse), with a blade of seagrass (-blade) held in the beak (hidden). Centred about 0 0, about 900 wide."""
    ln = "#1f5a3c"
    head = (f'<path d="M-420 120 C-380 -160 -120 -300 120 -280 C330 -262 450 -150 460 -20 C466 60 400 120 300 140 L-420 200Z" fill="#a8dc8c" stroke="{ln}" stroke-width="16" stroke-linejoin="round"/>'
            f'<circle cx="-200" cy="-60" r="26" fill="#2f8a5a" opacity=".45"/><circle cx="-120" cy="40" r="20" fill="#2f8a5a" opacity=".45"/><circle cx="-280" cy="60" r="18" fill="#2f8a5a" opacity=".45"/>')
    eye = (f'<circle cx="80" cy="-130" r="62" fill="#fff" stroke="{ln}" stroke-width="10"/><circle cx="96" cy="-126" r="36" fill="#1a1a2e"/><circle cx="84" cy="-140" r="12" fill="#fff"/>'
           f'<path d="M20 -214 q60 -36 120 -6" stroke="{ln}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    beak = (f'<path d="M200 -40 C300 -60 420 -40 460 -10 C450 40 400 70 300 70 C250 70 210 50 200 -40Z" fill="#f0d68a" stroke="{ln}" stroke-width="12" stroke-linejoin="round"/>'
            f'<circle cx="420" cy="-30" r="9" fill="{ln}"/>')
    zz = " ".join(f"l{18} {16 if k % 2 == 0 else -16}" for k in range(13))
    zig = f'<g id="{pid}-zig"><path d="M216 40 {zz}" stroke="#ffd23f" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M216 40 {zz}" stroke="{ln}" stroke-width="4" fill="none" stroke-linejoin="round"/></g>'
    blade = (f'<g id="{pid}-blade" opacity="0"><path d="M300 56 C360 120 380 240 330 330" stroke="#1f6f4c" stroke-width="40" fill="none" stroke-linecap="round"/>'
             f'<path d="M300 56 C360 120 380 240 330 330" stroke="#49ba84" stroke-width="26" fill="none" stroke-linecap="round"/></g>')
    cheek = '<ellipse cx="160" cy="0" rx="34" ry="18" fill="#ff8fb1" opacity=".6"/>'
    return f'<g id="{pid}">{blade}{head}{eye}{cheek}{beak}{zig}</g>'


def jelly(pid, col="#ff9ecf"):
    """A soft, round, smiling jellyfish (bell and wavy tentacles -t that wobble). Bell centre at 0 0, about 300 wide."""
    ten = "".join(f'<path d="M{x} 40 q-24 50 0 100 q24 50 0 100" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>' for x in (-90, -45, 0, 45, 90))
    bell = (f'<path d="M-150 40 C-150 -140 150 -140 150 40 C110 60 60 30 0 50 C-60 30 -110 60 -150 40Z" fill="{col}" fill-opacity=".9" stroke="#d0569a" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-90 -60 q40 -40 100 -40" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'<circle cx="-45" cy="-10" r="12" fill="#2a1a2e"/><circle cx="45" cy="-10" r="12" fill="#2a1a2e"/><path d="M-22 18 q22 18 44 0" stroke="#2a1a2e" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}"><g id="{pid}-t">{ten}</g>{bell}</g>'


def sponge(pid):
    """Three yellow-orange tube sponges on the reef (holes on top), base at y = 0, about 360 wide."""
    tube = lambda x, h, w, c: (f'<path d="M{x - w / 2} 0 L{x - w / 2 + 8} {-h} Q{x} {-h - 24} {x + w / 2 - 8} {-h} L{x + w / 2} 0Z" fill="{c}" stroke="#b86a10" stroke-width="10" stroke-linejoin="round"/>'
                               f'<ellipse cx="{x}" cy="{-h}" rx="{w / 2 - 18}" ry="14" fill="#8a4a08"/>'
                               + "".join(f'<circle cx="{x + dx}" cy="{-h * f:.0f}" r="9" fill="#e09a30"/>' for dx, f in ((-20, .3), (16, .55), (-8, .78))))
    return f'<g id="{pid}">{tube(-110, 220, 110, "#ffc04a")}{tube(10, 320, 120, "#ffb030")}{tube(130, 180, 100, "#ffc65e")}</g>'


def lunch_board(pid):
    """Tula's lunch on a board: a clump of seagrass (-sg) on the left and a rock with algae (-al) on the right, base at y = 0."""
    import art_za_ep12 as A12
    return (f'<g id="{pid}"><g id="{pid}-sg"><g transform="translate(-300 0) scale(.75)">{A12.seagrass_front(pid + "-g", 5, 380)}</g></g>'
            f'<g id="{pid}-al"><g transform="translate(300 0) scale(.8)">{algae_rock(pid + "-r", 460)}</g></g></g>')


def plates(pid):
    """Three round plates in a row, each with one turtle's lunch: seagrass (-p0), a jellyfish (-p1), sponges (-p2). Centred at 0 0, about 1500 wide."""
    import art_za_ep12 as A12
    plate = lambda x: f'<ellipse cx="{x}" cy="60" rx="210" ry="60" fill="#ffffff" stroke="#c9b48a" stroke-width="10"/><ellipse cx="{x}" cy="54" rx="160" ry="38" fill="#f6efe0"/>'
    return (f'<g id="{pid}"><g id="{pid}-p0">{plate(-500)}<g transform="translate(-500 70) scale(.42)">{A12.seagrass_front(pid + "-g", 5, 380)}</g></g>'
            f'<g id="{pid}-p1">{plate(0)}<g transform="translate(0 -110) scale(.62)">{jelly(pid + "-j")}</g></g>'
            f'<g id="{pid}-p2">{plate(500)}<g transform="translate(500 70) scale(.6)">{sponge(pid + "-s")}</g></g></g>')
