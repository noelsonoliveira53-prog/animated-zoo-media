"""Pictures for zc_ep57 "How Does an Octopus Squeeze Through Tiny Gaps?" (Ocean week, Dec 20 2026). New props only: no character, place or
older prop is drawn differently (Ollie is art_za_ep35's "octopus", Tula is art2.turtle with art_za_ep12's parts, the places are art_za_ep13 /
art_za_ep24 / art_za_ep67's as they are).

What the drawings show was read on Dec 20 2026 (quotes in episodes/zc_ep57.py): no bones, the beak the only hard part (National Geographic);
one arm through first, then more arms, then the head and body (Smithsonian Magazine, Science News, Popular Science); arms lined with suckers
(Ranger Rick, National Geographic); a den in a hole in the rock with a rock pulled in as a door (National Geographic, Ranger Rick); moving fast
by shooting water out of a tube called a siphon (Ranger Rick, National Geographic). The faces, colours and exact shapes are a cartoon.

Props (props are drawn IN FRONT of the actors, in the order they are listed; anchors are where they stand on the sand):
  den(p)        Ollie's home: a round grey rock about 640 wide and 380 tall with one small dark hole in its front (the door) at HOLE
                (relative to the anchor), r 54. An actor placed behind it is hidden by it.
  armpeek(p)    one curly octopus arm with suckers, its root at (0, 0), reaching up and to the right; -in turns round (0, 0). Placed at the
                den's hole it is an arm poking out of the door. ~150 long at scale 1.
  gapwall(p)    a tall coral wall seen from the side, about 150 thick (x -75..75), from the sand (y 0) up to y -900, standing on two low
                stones with a teeny gap under it (y -96 .. 0, between x -75 and 75). An actor behind it shows only in the gap.
  stone(p)      the round smooth door stone, r 52, anchored at its bottom; -in (all of it).
  beakboard(p)  picture board: a big round octopus with NO BONES written nowhere (the picture): Ollie squished long and thin through a hole
                in a grey slab (-o), and a magnifying ring (-ring) on his little dark beak (the only hard part). ~1000 x 640.
  stepboard(p)  picture board: three little panels (-p0, -p1, -p2): one arm through a hole in a slab, four arms through, the whole octopus
                through on the other side. ~1000 x 640.
  jetboard(p)   picture board: Ollie from the side zooming right, head first, his eight arms trailing behind, his siphon tube puffing a
                stream of water backwards (-jet: the stream, -o: him), speed lines. ~1000 x 640.
  doorboard(p)  picture board: the den from the front with the round stone pulled into the door, an arm tip holding it (-st: the stone).
"""
import math
import art, art2
from art import INK
import art_za_ep35 as A35

STONE, STONE_D, STONE_L = "#8d93ad", "#565b78", "#b3b9d0"
HOLE = (-40, -150)          # the den's door, relative to the den's anchor (r 54)


def den(p):
    body = ('<path d="M-330 0 C-340 -220 -190 -390 10 -386 C210 -382 340 -230 330 0Z" fill="%s" stroke="%s" stroke-width="10" stroke-linejoin="round"/>' % (STONE, STONE_D)
            + '<path d="M-200 -300 Q-60 -372 120 -330" stroke="%s" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>' % STONE_L
            + '<path d="M150 -150 q50 -30 110 -6 M-280 -80 q50 -26 110 -4 M60 -60 q60 -28 120 -2" stroke="#73799a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>'
            + '<path d="M210 -6 q24 -40 50 -4 q26 -40 54 0 l0 10 l-104 0Z" fill="#6fcf7a"/><path d="M-300 -4 q20 -34 42 -4 q22 -34 46 0 l0 8 l-88 0Z" fill="#ff8fd0"/>')
    hx, hy = HOLE
    hole = (f'<ellipse cx="{hx}" cy="{hy}" rx="62" ry="58" fill="#5a607e"/>'
            f'<ellipse id="{p}-hole" cx="{hx}" cy="{hy + 4}" rx="52" ry="48" fill="#262a44"/>'
            f'<path d="M{hx - 50} {hy - 20} q50 -36 100 0" stroke="#3a3f5e" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}">{body}{hole}</g>'


def _armpath(pts, w0=46, w1=12, f="#ff8a5c", ln="#8a3418"):
    d = A35._taper(pts, w0, w1)
    return f'<path d="{d}" fill="{f}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>' + A35._suckers(pts, 0, 1, ln, "#ffd9c4")


def armpeek(p):
    pts = A35._bez((0, 0), (40, -20), (90, -90), (140, -110), 20)
    cx, cy = 140, -138
    for k in range(1, 9):
        a = math.pi / 2 - k * .45; rr = 28 - k * 1.8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return f'<g id="{p}"><g id="{p}-in">{_armpath(pts)}</g></g>'


def gapwall(p):
    col, dark, hi = "#c98ad8", "#8a4f9e", "#e7c3f0"
    wall = (f'<path d="M-75 -96 L-75 -820 C-75 -880 75 -880 75 -820 L75 -96 C40 -110 -40 -110 -75 -96Z" fill="{col}" stroke="{dark}" stroke-width="10" stroke-linejoin="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{hi}" stroke="{dark}" stroke-width="4"/>' for x, y, r in
                      ((-30, -760, 16), (24, -690, 12), (-20, -600, 14), (30, -520, 10), (-28, -430, 15), (22, -350, 12), (-24, -260, 11), (26, -180, 14)))
            + f'<path d="M-40 -800 L-40 -140" stroke="{hi}" stroke-width="12" stroke-linecap="round" opacity=".6"/>')
    feet = (f'<path d="M-130 0 C-130 -70 -60 -104 -40 -96 L-40 0Z" fill="{STONE}" stroke="{STONE_D}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M40 0 L40 -96 C60 -104 130 -70 130 0Z" fill="{STONE}" stroke="{STONE_D}" stroke-width="8" stroke-linejoin="round"/>')
    return f'<g id="{p}">{wall}{feet}</g>'


def _stone(r=52):
    return (f'<ellipse cx="0" cy="{-r}" rx="{r * 1.08:.0f}" ry="{r}" fill="#9fb0c8" stroke="#56627e" stroke-width="8"/>'
            f'<path d="M{-r * .55:.0f} {-r * 1.45:.0f} q{r * .5:.0f} {-r * .3:.0f} {r:.0f} {-r * .05:.0f}" stroke="#e4ecf8" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{r * .35:.0f}" cy="{-r * .6:.0f}" r="{r * .12:.0f}" fill="#7f8fa8"/>')


def stone(p): return f'<g id="{p}"><g id="{p}-in">{_stone()}</g></g>'


def _card(w=1000, h=640, col="#fffaf0"):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{col}" stroke="{INK}" stroke-width="10"/>'


SEA = '<rect x="-470" y="-290" width="940" height="560" rx="30" fill="#bfeeff"/><rect x="-470" y="200" width="940" height="70" fill="#ecd592"/>'


def _beak(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 -10 Q0 -60 34 -10 Q10 0 0 30 Q-10 0 -34 -10Z" fill="#3a2a2a" stroke="#1a1010" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-14 -24 Q0 -40 14 -24" stroke="#8a7a7a" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def beakboard(p):
    slab = ('<path d="M-60 -290 L60 -290 L60 -10 C30 -30 -30 -30 -60 -10Z M-60 110 C-30 90 30 90 60 110 L60 200 L-60 200Z" fill="#9aa0b8" stroke="#5f6582" stroke-width="8"/>')
    # Ollie long and thin through the hole in the slab: squished in y, stretched in x
    o = f'<g id="{p}-o"><g transform="translate(-30 136) scale(.5 .2)">{A35.octopus(p + "m")}</g></g>'
    left = f'<g transform="translate(-300 210) scale(.36)">{A35.octopus(p + "m2")}</g>'
    ring = (f'<g id="{p}-ring"><circle cx="300" cy="-60" r="130" fill="#ffffff" stroke="{INK}" stroke-width="14"/>{_beak(300, -60, 1.6)}'
            f'<path d="M210 40 L150 110" stroke="{INK}" stroke-width="26" stroke-linecap="round"/></g>')
    return f'<g id="{p}">{_card()}{SEA}{left}{o}{slab}{ring}</g>'


def _panel(i, n_arms, through):
    x0 = -310 + 310 * i
    g = f'<rect x="{x0 - 145}" y="-270" width="290" height="520" rx="24" fill="#d8f6ff" stroke="{INK}" stroke-width="6"/>'
    slab = (f'<path d="M{x0 - 18} -250 L{x0 + 18} -250 L{x0 + 18} 60 L{x0 - 18} 60Z M{x0 - 18} 130 L{x0 + 18} 130 L{x0 + 18} 230 L{x0 - 18} 230Z" '
            f'fill="#9aa0b8" stroke="#5f6582" stroke-width="6"/>')
    if through:
        body = f'<g transform="translate({x0 + 75} 220) scale(.24)">{A35.octopus("stp%d" % i)}</g>'
        return g + slab + body
    body = f'<g transform="translate({x0 - 78} 220) scale(.24)">{A35.octopus("stp%d" % i)}</g>'
    arms = ""
    for k in range(n_arms):
        y = 84 + (k - (n_arms - 1) / 2) * 10
        pts = A35._bez((x0 - 30, y + 8), (x0, y), (x0 + 50, y - 10 - 12 * k), (x0 + 100, y - 40 - 18 * k), 14)
        arms += _armpath(pts, 18, 6)
    return g + body + slab + arms


def stepboard(p):
    parts = "".join(f'<g id="{p}-p{i}">{_panel(i, n, i == 2)}</g>' for i, n in enumerate((1, 4, 0)))
    nums = "".join(f'<g><circle cx="{-310 + 310 * i - 100}" cy="-226" r="32" fill="#ffd23f" stroke="{INK}" stroke-width="5"/>'
                   f'<text x="{-310 + 310 * i - 100}" y="-213" text-anchor="middle" font-size="38" font-family="Fredoka, Nunito, sans-serif" font-weight="700" fill="{INK}">{i + 1}</text></g>' for i in range(3))
    return f'<g id="{p}">{_card()}{parts}{nums}</g>'


def _side_octopus(p):
    """Ollie from the side, zooming right: the round head (mantle) in front, eyes, the eight arms trailing behind together, the siphon under the head."""
    f, sh, ln, sp = A35.SKINS[0]
    arms = ""
    for k in range(8):
        dy = -54 + k * 15
        pts = A35._bez((-60, dy * .5), (-160, dy * .8), (-260, dy * 1.2 + 20 * ((-1) ** k)), (-360, dy * 1.4), 16)
        arms += f'<path d="{A35._taper(pts, 34, 8)}" fill="{f}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
    head = (f'<ellipse cx="40" cy="-10" rx="150" ry="104" fill="{f}" stroke="{ln}" stroke-width="9"/>'
            f'<ellipse cx="80" cy="-60" rx="26" ry="14" fill="{sp}" opacity=".8" transform="rotate(-20 80 -60)"/>'
            f'<ellipse cx="-36" cy="-8" rx="30" ry="34" fill="#fff" stroke="#3a1a10" stroke-width="6"/><circle cx="-30" cy="-4" r="18" fill="#2a1a10"/><circle cx="-24" cy="-12" r="6" fill="#fff"/>'
            f'<ellipse cx="-50" cy="34" rx="20" ry="11" fill="#ff5f8a" opacity=".5"/>')
    siphon = (f'<path d="M-20 70 Q-70 96 -120 86" stroke="{ln}" stroke-width="34" fill="none" stroke-linecap="round"/>'
              f'<path d="M-20 70 Q-70 96 -120 86" stroke="{sh}" stroke-width="22" fill="none" stroke-linecap="round"/>')
    return arms + siphon + head


def jetboard(p):
    jet = "".join(f'<circle cx="{-170 - 58 * k}" cy="{90 + (k % 2) * 16 - 8}" r="{26 - 3 * k}" fill="#ffffff" fill-opacity=".8" stroke="#7fc8e8" stroke-width="5"/>' for k in range(5))
    lines = "".join(f'<path d="M{x} {y} l-120 0" stroke="#7fc8e8" stroke-width="10" stroke-linecap="round"/>' for x, y in ((-60, -170), (-120, -120), (260, 170)))
    o = f'<g id="{p}-o"><g transform="translate(160 -20) scale(.9)">{_side_octopus(p)}</g></g>'
    return f'<g id="{p}">{_card()}{SEA}{lines}<g id="{p}-jet">{jet}</g>{o}</g>'


def doorboard(p):
    d = den(p + "d").replace(f'id="{p}d"', f'id="{p}d" transform="translate(40 230) scale(.95)"', 1)
    hx, hy = 40 + HOLE[0] * .95, 230 + HOLE[1] * .95
    st = f'<g id="{p}-st" transform="translate({hx:.0f} {hy + 50:.0f})">{_stone(50)}</g>'
    pts = A35._bez((hx + 40, hy + 40), (hx + 90, hy + 30), (hx + 110, hy - 10), (hx + 70, hy - 30), 12)
    return f'<g id="{p}">{_card()}{SEA}{d}{st}{_armpath(pts, 22, 8)}</g>'
