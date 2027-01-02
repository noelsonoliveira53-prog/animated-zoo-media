"""Pictures for za_ep62 "Who Is Waddling Down to the Farm Pond?" (Farm week, Dec 17 2026). New places and new props only: no character, place
or older prop is drawn differently (Clover is art2.lamb as it is, Penny the hen art_za_ep30's "hen", the hay yard art_za_ep18's, the duck pond
art_za_ep45's, all used as they are).

The duck family is drawn from what was read on Dec 17 2026 (quotes in episodes/za_ep62.py): webbed feet, toes joined by skin, spread wide to
push against the water (University of Oregon Museum of Natural and Cultural History, "Duck Detective"; Iowa DNR). The white mama with an orange
bill and the yellow ducklings are a cartoon (farm ducks), not read today; the pink cheeks and smiles are a cartoon.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  mamaduck(p, feet=False)  Mama Duck, side view, facing right. feet=False: floating, anchored on the water line at her middle, about 300 wide
                and 230 tall at scale 1, two ripples under her. feet=True: standing on two orange webbed feet, feet on y 0 (about 300 tall).
                Parts: -b (the body, bob it), -head (head and neck, rotate round (60 -110): -60 turns her bill back to her tail to preen),
                -wing, -lids (opacity 1 = eyes shut), -fl / -fr (the feet, rotate round their ankle for a waddle; feet=True only).
  *_l(p)        the same four drawings facing LEFT (mamaduck_l, mamaduck_walk_l, duckling_l, duckling_walk_l): the pond's bank is on the left.
  duckling(p, feet=False)  a little yellow duckling, the same parts (-b, -head, -wing, -lids, -fl/-fr), about 130 wide at scale 1.
  webprint(p)   one webbed footprint pressed into mud, seen on the ground (squashed): three toes with the skin between them. About 70 wide.
  trail(p, n, dx, dy)  n webbed footprints in a little zig-zag line from (0, 0) towards (dx, dy) (each -k0 .. -k<n-1>, so they can pop in one by one).
  hoofprint(p)  Clover's own hoof print: two round halves side by side, no toes. About 70 wide.
  henprint(p)   Penny's footprint: three thin toes and one at the back, no skin between them. About 80 wide.
  ripples(p)    three rings on the water (-r1, -r2, -r3: scale them out and fade them). Anchored at their middle.
  splash(p)     a splash: five drops jumping up (-d0..-d4) and a ring. Anchored at the water line.
  drops(p)      four water drops (-d0..-d3) that sit on Mama's back and roll off: anchored where they sit.
  webfoot(p)    the big picture of a duck's foot for the board: three long toes with orange skin between them, spread wide. Anchored at its
                ankle; -f is the foot (rotate round (0 0) to paddle).
  tallgrass(p, path=False)  a wide band of tall meadow grass, about 300 tall, from x -500 to 2420, anchored at its foot. path=True: a pale wavy
                line where the grass is bent down (-path), winding down the hill to the right (seen from above by Milo).
  reedclump(p)  a clump of tall reeds with brown tops in front of the water (hides what is behind it). Anchored at its foot.
  thumb_prints(p)  the thumbnail picture: a big trail of webbed prints in brown mud leading to a blue pond with ripples.
Places (feet at y 945):
  "muddoor"   in front of the red barn's door in the morning: the barn wall and its open door on the left, a brown muddy path from the door
              down to the right, the hills and the far pond glinting at the right.
  "tallgrass" the meadow on the way down the hill (the tall grass itself is the prop, so Clover can stand IN it).
  "pondside"  close by the farm pond: a muddy bank on the left, the water from x 640 to the right edge, reeds at the back, the barn far away.
  "pond_gold" the same pond when the sun is low (the end of the story).
"""
import art, art2, kit
from art import INK
import art_za_ep16 as A16
import art_za_ep18 as A18

WH = {"fill": "#ffffff", "shade": "#e8eef4", "line": "#5a4a3a", "bill": "#ff9a3c", "foot": "#ff8a2a", "cheek": "#ffc2c2"}
YE = {"fill": "#ffe066", "shade": "#ffd23a", "line": "#a8791a", "bill": "#ff9a3c", "foot": "#ff8a2a", "cheek": "#ffb3a0"}
MUDC = ("#a7784c", "#7c5434", "#c79a6a")


def _foot(pid, x, c, s=1.0):
    """one orange webbed foot from its ankle at (x, 0)-ish: leg, then three toes with the skin between them"""
    return (f'<g id="{pid}"><g transform="translate({x} 0) scale({s})"><path d="M0 -64 V-8" stroke="{c["foot"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-4 -10 L-30 2 Q-6 10 34 4 L44 -2Z" fill="{c["foot"]}" stroke="{c["line"]}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-4 -8 L-16 4 M2 -8 L12 6 M6 -8 L36 2" stroke="#d96a12" stroke-width="3" stroke-linecap="round"/></g></g>')


def _duck(p, c, feet, s, flip=False):
    """the shared duck drawing (mama at s=1, a duckling at s=.45 with a rounder head); facing right"""
    ln = c["line"]; lift = 70 if feet else 0
    body = (f'<path d="M-130 -40 C-150 -80 -110 -112 -40 -108 C20 -106 60 -96 96 -70 C120 -40 104 -4 60 2 L-80 2 C-120 0 -140 -16 -130 -40Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-128 -56 L-170 -92 L-118 -82Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/>')
    wing = f'<g id="{p}-wing"><path d="M-84 -66 Q-20 -98 40 -66 Q-10 -24 -84 -66Z" fill="{c["shade"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>'
    hr = 52 if s >= .8 else 64
    hx, hy = 70, -150 if s >= .8 else -140
    head = (f'<g id="{p}-head"><path d="M40 -96 Q44 -130 {hx - 10} {hy + 20} L{hx + 26} {hy + 24} Q96 -100 92 -74Z" fill="{c["fill"]}"/>'
            f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c["fill"]}" stroke="{ln}" stroke-width="8"/>'
            f'<path d="M38 -94 Q42 -124 {hx - 20} {hy + 34}" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M{hx + hr - 8} {hy + 4} q{hr * .9:.0f} -6 {hr * 1.0:.0f} 14 q-{hr * .5:.0f} 16 -{hr * 1.0:.0f} 8Z" fill="{c["bill"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="{hx + 6}" cy="{hy + hr * .42:.0f}" r="{hr * .22:.0f}" fill="{c["cheek"]}" opacity=".8"/>'
            f'<circle cx="{hx + 14}" cy="{hy - hr * .18:.0f}" r="{hr * .2:.0f}" fill="#2a2030"/><circle cx="{hx + 18}" cy="{hy - hr * .26:.0f}" r="{hr * .07:.0f}" fill="#fff"/>'
            f'<g id="{p}-lids" opacity="0"><circle cx="{hx + 14}" cy="{hy - hr * .18:.0f}" r="{hr * .25:.0f}" fill="{c["fill"]}"/>'
            f'<path d="M{hx + 3} {hy - hr * .16:.0f} q11 8 22 0" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')
    legs = (_foot(f"{p}-fl", -30, c) + _foot(f"{p}-fr", 30, c)) if feet else ""
    rip = "" if feet else '<path d="M-170 4 q34 -12 68 0 M-40 8 q34 -12 68 0 M80 4 q34 -12 68 0" stroke="#e6f6ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{p}"><g transform="scale({-s if flip else s} {s})"><g id="{p}-b">{legs}<g transform="translate(0 {-lift})">{body}{wing}{head}</g></g>{rip}</g></g>')


def mamaduck(p, feet=False, flip=False): return _duck(p, WH, feet, 1.0, flip)
def mamaduck_walk(p, flip=False): return _duck(p, WH, True, 1.0, flip)
def duckling(p, feet=False, flip=False): return _duck(p, YE, feet, .45, flip)
def duckling_walk(p, flip=False): return _duck(p, YE, True, .45, flip)
def mamaduck_l(p): return _duck(p, WH, False, 1.0, True)          # facing left
def mamaduck_walk_l(p): return _duck(p, WH, True, 1.0, True)
def duckling_l(p): return _duck(p, YE, False, .45, True)
def duckling_walk_l(p): return _duck(p, YE, True, .45, True)


def _print(x, y, a=0, s=1.0):
    """one webbed footprint in mud at (x, y), toes pointing at angle a (0 = right), squashed onto the ground"""
    return (f'<g transform="translate({x} {y}) scale(1 .5) rotate({a}) scale({s})">'
            f'<path d="M-22 0 L20 -28 Q16 -10 30 0 Q16 10 20 28Z" fill="#8f6440" stroke="#6a4628" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-22 0 L22 -30 M-22 0 L32 0 M-22 0 L22 30" stroke="#4a2f1a" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="-20" cy="0" r="13" fill="#8f6440" stroke="#6a4628" stroke-width="3"/><circle cx="22" cy="-30" r="5" fill="#4a2f1a"/><circle cx="32" cy="0" r="5" fill="#4a2f1a"/><circle cx="22" cy="30" r="5" fill="#4a2f1a"/></g>')


def webprint(p): return f'<g id="{p}">{_print(0, 0, 0, 1.2)}</g>'


def trail(p, n=8, dx=900, dy=60, s=1.0):
    import math
    a = math.degrees(math.atan2(dy * 2, dx))
    out = []
    for k in range(n):
        t = k / max(1, n - 1); side = 18 if k % 2 else -18
        x = dx * t - side * math.sin(math.radians(a)) * .2; y = dy * t + side
        out.append(f'<g id="{p}-k{k}">{_print(round(x), round(y), round(a), s)}</g>')
    return f'<g id="{p}">' + "".join(out) + '</g>'


def hoofprint(p):
    return (f'<g id="{p}"><g transform="scale(1 .5)"><path d="M-4 -34 C-40 -34 -44 30 -4 34Z" fill="{MUDC[1]}" stroke="#5e3e24" stroke-width="5"/>'
            f'<path d="M4 -34 C40 -34 44 30 4 34Z" fill="{MUDC[1]}" stroke="#5e3e24" stroke-width="5"/></g></g>')


def henprint(p):
    return (f'<g id="{p}"><g transform="scale(1 .5)"><path d="M-30 0 L34 -34 M-30 0 L42 0 M-30 0 L34 34 M-30 0 L-52 0" stroke="#5e3e24" stroke-width="8" stroke-linecap="round"/></g></g>')


def ripples(p):
    return (f'<g id="{p}">' + "".join(f'<g id="{p}-r{k}"><ellipse cx="0" cy="0" rx="{40 + k * 50}" ry="{10 + k * 12}" fill="none" stroke="#e6f6ff" stroke-width="{9 - k * 2}" opacity="{1 - k * .2:.1f}"/></g>'
                                      for k in (1, 2, 3)) + '</g>')


def splash(p):
    d = lambda k, x, y, s: (f'<g id="{p}-d{k}" transform="translate({x} {y})"><path d="M0 -36 C18 -12 24 0 24 12 A24 24 0 0 1 -24 12 C-24 0 -18 -12 0 -36Z" '
                            f'transform="scale({s})" fill="#9fdcff" stroke="#3f9fd6" stroke-width="6"/></g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="120" ry="22" fill="none" stroke="#e6f6ff" stroke-width="9"/>'
            + "".join(d(k, x, y, s) for k, (x, y, s) in enumerate(((-90, -60, .8), (-40, -120, 1.0), (10, -150, 1.2), (60, -110, 1.0), (100, -50, .8)))) + '</g>')


def drops(p):
    return (f'<g id="{p}">' + "".join(f'<g id="{p}-d{k}"><g transform="translate({x} {y})"><path d="M0 -20 C10 -6 14 0 14 7 A14 14 0 0 1 -14 7 C-14 0 -10 -6 0 -20Z" fill="#bfe8ff" stroke="#3f9fd6" stroke-width="4"/>'
                                      f'<ellipse cx="-4" cy="4" rx="3" ry="5" fill="#fff"/></g></g>' for k, (x, y) in enumerate(((-90, -110), (-30, -122), (20, -116), (-60, -100)))) + '</g>')


def webfoot(p):
    toe = lambda a: f'<g transform="rotate({a})"><path d="M0 0 L250 0" stroke="#d96a12" stroke-width="22" stroke-linecap="round"/></g>'
    claw = lambda a: f'<g transform="rotate({a})"><ellipse cx="262" cy="0" rx="22" ry="16" fill="#c95a10"/></g>'
    return (f'<g id="{p}"><g id="{p}-f"><path d="M0 0 L212 -132 Q196 -60 250 0 Q196 60 212 132Z" fill="#ffb060" stroke="#7a4a1a" stroke-width="10" stroke-linejoin="round"/>'
            + toe(-32) + toe(0) + toe(32) + claw(-32) + claw(0) + claw(32)
            + '<path d="M-150 0 L0 0" stroke="#ff8a2a" stroke-width="44" stroke-linecap="round"/></g></g>')


def tallgrass(p, path=False, k=1.0):
    import random
    r = random.Random(62)
    bl = []
    for x in range(-500, 2440, 26):
        h = round(r.randint(250, 320) * k); lean = r.randint(-30, 30); col = ("#4f9a3c", "#5fae48", "#6cbb52")[r.randint(0, 2)]
        bl.append(f'<path d="M{x - 12} 10 Q{x + lean // 2} {-h // 2} {x + lean} {-h} Q{x + lean // 2 + 8} {-h // 2} {x + 14} 10Z" fill="{col}"/>')
    base = f'<rect x="-500" y="{round(-150 * k)}" width="2940" height="{round(150 * k) + 20}" fill="#5fae48"/>'
    pth = (f'<g id="{p}-path"><path d="M300 {round(-250 * k)} C600 {round(-230 * k)} 700 {round(-180 * k)} 1000 {round(-200 * k)} S1500 {round(-150 * k)} 1800 {round(-120 * k)} S2200 {round(-90 * k)} 2440 {round(-70 * k)}" stroke="#c8ec9a" stroke-width="34" fill="none" stroke-linecap="round" stroke-dasharray="70 26"/></g>'
           if path else "")
    return f'<g id="{p}">{base}{"".join(bl)}{pth}</g>'


def reedclump(p):
    rd = lambda x, h, b: (f'<path d="M{x} 0 q{b} -{h // 2} {b // 2} -{h}" stroke="#4f9a3c" stroke-width="14" fill="none" stroke-linecap="round"/>'
                          f'<ellipse cx="{x + b // 2}" cy="{-h - 26}" rx="14" ry="38" fill="#8a5a34"/>')
    lf = lambda x, h, b: f'<path d="M{x} 0 q{b} -{h // 2} {b * 2} -{h}" stroke="#5fae48" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{p}">' + lf(-110, 260, -30) + rd(-80, 380, -16) + rd(-30, 460, 10) + lf(-10, 300, 26) + rd(30, 420, 20) + rd(80, 340, -10) + lf(100, 280, 30)
            + rd(130, 300, 14) + '<ellipse cx="0" cy="6" rx="170" ry="22" fill="#4f9a3c"/></g>')


def thumb_prints(p):
    pond = ('<ellipse cx="560" cy="-40" rx="420" ry="90" fill="#3f9fd6"/><ellipse cx="560" cy="-46" rx="404" ry="80" fill="#6fc3ef"/>'
            '<ellipse cx="520" cy="-50" rx="80" ry="18" fill="none" stroke="#e6f6ff" stroke-width="9"/><ellipse cx="520" cy="-50" rx="150" ry="34" fill="none" stroke="#e6f6ff" stroke-width="7" opacity=".7"/>')
    mud = f'<path d="M-700 200 C-400 120 -100 60 200 10 L320 30 C40 120 -300 230 -700 330Z" fill="{MUDC[0]}"/>'
    prints = "".join(_print(x, y, -14, 2.2 - k * .2) for k, (x, y) in enumerate(((-560, 250), (-380, 200), (-220, 140), (-70, 104), (70, 60))))
    return f'<g id="{p}">{pond}{mud}{prints}</g>'


# ------------------------------------------------------------------ places
def _sky_morning(p, sun=(1600, 180)):
    return art._sky(p, "#8fd8ff", "#eaf8ff") + art._sun(p + "sun", sun[0], sun[1], 86) + art._cloud(p + "c1", 700, 170, .9) + art._cloud(p + "c2", 1240, 250, .6)


def bg_muddoor(p):
    far = _sky_morning(p) + '<path d="M-500 690 C0 600 500 650 900 620 S1700 600 2420 670 L2420 820 L-500 820Z" fill="#a8e08a"/>'
    farpond = '<ellipse cx="1900" cy="790" rx="300" ry="26" fill="#6fc3ef"/><path d="M1760 786 q30 -8 60 0 M1900 796 q30 -8 60 0" stroke="#e6f6ff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    barn = ('<rect x="-500" y="-200" width="1000" height="1110" fill="#e2574c"/>'
            + "".join(f'<rect x="{x}" y="-200" width="8" height="1110" fill="#c9463c"/>' for x in range(-420, 500, 130))
            + '<rect x="490" y="-200" width="26" height="1110" fill="#fff"/>'
            + '<rect x="40" y="520" width="380" height="390" fill="#6b3a2a"/><rect x="40" y="520" width="380" height="390" fill="none" stroke="#fff" stroke-width="18"/>'
            + '<path d="M60 900 L180 560 M60 560 L180 900" stroke="#4a2a1e" stroke-width="10" opacity=".5"/>'
            + '<g transform="translate(-140 300)"><rect x="-90" y="-90" width="180" height="180" rx="12" fill="#b83b34" stroke="#fff" stroke-width="14"/><path d="M-90 -90 L90 90 M90 -90 L-90 90" stroke="#fff" stroke-width="10"/></g>')
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + farpond + barn
    path = (f'<path d="M100 905 C500 910 900 940 1300 980 S2000 1060 2440 1090 L2440 1180 C2000 1150 1300 1080 800 1030 S300 990 40 990Z" fill="{MUDC[0]}"/>'
            f'<path d="M300 950 q40 -10 80 0 M1100 1000 q40 -10 80 0 M1700 1060 q40 -10 80 0" stroke="{MUDC[2]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>' + path
            + "".join(A16._blades(x, y, s) for x, y, s in ((760, 900, .9), (1500, 940, 1.0), (1900, 990, 1.1), (300, 1060, 1.1)))
            + A16._flowers(((980, 900, 10, "#fff"), (1640, 920, 10, "#ffd23f"), (560, 1070, 11, "#ff7aa2"))))
    return far, mid, near


def bg_tallgrass(p):
    far = _sky_morning(p, (1700, 160)) + ('<path d="M-500 640 C-100 540 300 600 700 570 S1500 520 2420 640 L2420 820 L-500 820Z" fill="#a8e08a"/>'
                                         + A16._far_barn(220, 640, .34)
                                         + '<ellipse cx="2000" cy="760" rx="380" ry="34" fill="#6fc3ef"/><path d="M1860 756 q30 -8 60 0 M2040 768 q30 -8 60 0" stroke="#e6f6ff" stroke-width="5" fill="none" stroke-linecap="round"/>')
    mid = '<path d="M-500 760 C200 700 700 740 1200 730 S2000 740 2420 790 L2420 920 L-500 920Z" fill="#8fd470"/>' + A16._tree(1680, 790, .7)
    near = '<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>' + "".join(A16._blades(x, y, s) for x, y, s in ((200, 1040, 1.2), (900, 1060, 1.1), (1600, 1040, 1.2)))
    return far, mid, near


def bg_pondside(p, gold=False):
    sky = A16._sky_gold(p, (1500, 520)) if gold else _sky_morning(p, (1650, 170))
    far = sky + '<path d="M-500 680 C0 600 500 650 900 630 S1700 600 2420 670 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(300, 700, .34)
    reed = lambda x, y, h: (f'<path d="M{x} {y} q-8 -{h // 2} 4 -{h}" stroke="#4f9a3c" stroke-width="11" fill="none" stroke-linecap="round"/>'
                            f'<ellipse cx="{x + 4}" cy="{y - h - 22}" rx="12" ry="32" fill="#8a5a34"/>')
    mid = ('<path d="M-500 780 C200 740 700 770 1200 760 S2000 750 2420 780 L2420 900 L-500 900Z" fill="#8fd470"/>'
           + "".join(reed(x, 820, h) for x, h in ((900, 160), (940, 120), (1300, 150), (1700, 170), (1740, 120), (2100, 150))))
    water = ('<path d="M560 840 C700 820 1000 816 1400 818 S2200 822 2440 830 L2440 1200 L760 1200 C700 1080 620 940 560 840Z" fill="#3f9fd6"/>'
             '<path d="M600 852 C740 834 1000 830 1400 832 S2200 836 2440 844 L2440 1200 L790 1200 C730 1080 660 950 600 852Z" fill="#6fc3ef"/>'
             '<path d="M1000 900 q40 -12 80 0 M1500 960 q40 -12 80 0 M1250 1040 q40 -12 80 0 M1800 880 q40 -12 80 0" stroke="#d8f3ff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    bank = (f'<path d="M-500 860 L560 840 C620 940 700 1080 760 1200 L-500 1200Z" fill="#7cc95e"/>'
            f'<path d="M240 930 C380 920 520 910 600 900 C640 960 680 1040 720 1110 C560 1080 360 1040 200 1010Z" fill="{MUDC[0]}"/>')
    near = water + bank + "".join(A16._blades(x, y, s) for x, y, s in ((60, 1040, 1.2), (-260, 980, 1.0))) + A16._flowers(((140, 960, 10, "#fff"), (-120, 1060, 11, "#ffd23f")))
    if gold: return far, mid + A16.GOLD, near + A16.GOLD
    return far, mid, near


art.BG.update({"muddoor": bg_muddoor, "tallgrass": bg_tallgrass, "pondside": bg_pondside, "pond_gold": lambda p: bg_pondside(p, True)})
art.PLACE.update({"muddoor": "by the red barn's door in the morning", "tallgrass": "the tall grass on the way down the hill", "pondside": "by the farm pond",
                  "pond_gold": "the farm pond when the sun is low"})
