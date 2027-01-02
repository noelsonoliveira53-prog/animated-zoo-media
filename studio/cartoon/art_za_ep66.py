"""Pictures for za_ep66 "Who Is Swimming in the Jungle River?" (Jungle week, Dec 19 2026). New places and new props only: no character,
place or older prop is drawn differently (Mango is art2's spider monkey as she is, Milo art.py's; the jungle backdrop is art2.bg_jungle's
far and middle layers, the evening tint art_za_ep22's).

The capybara is drawn from what was read on Dec 19 2026 (quotes in episodes/za_ep66.py): eyes, ears and nostrils near the top of the head,
so it can swim with most of its body under the water (San Diego Zoo, Rainforest Alliance, NHM, WWF, National Geographic); partly webbed
feet, four toes on each front foot (San Diego Zoo, Rainforest Alliance, National Geographic). The reddish-brown colour, the pink cheek, the
smile and the exact shapes are a cartoon.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  capy(p)       the capybara standing, side view facing RIGHT: feet on y 0, about 660 long (snout tip x 372, rump x -270) and 330 tall at scale 1.
                The tops of the eye (y -306), the ear (y -330) and the nostril bump (y -300) are the only parts above y -284: a water line at
                y -284 shows just those three (the swim). Parts: -b (the whole body, bob it), -head (rotate round (150 -170): + nose down),
                -jaw (opacity 1 = mouth open, y = munch), -ear (wiggle round its foot), -eye-lid (opacity 1 = shut), -fl -fr -bl -br (legs:
                rotate round (x -100) for a walk or a paddle).
  capy_l(p)     the same, facing LEFT.
  wfront(p, x0, top)  river water in FRONT of what swims in it: the place's water colour from x0 to the right, cut off above y `top`, with
                ripple lines. Put it at (0, 0), scale 1, AFTER the swimmer. -ring: ripples round (0, 0) of the ring group (fade in; it sits at
                the swimmer: give the ring its own prop).
  ring(p)       a ring of ripples on the water, anchored at its middle, about 420 wide (fade in, scale out).
  mango(p)      Mango's ripe mango: a fat kidney shape, green at the stem, gold and red-orange, about 150 wide, anchored at its middle bottom.
  stick(p)      a long thin stick, held at its top (0, 0), 520 long, pointing down.
  reeds(p, n)   a band of tall green reeds and water plants, anchored at its middle bottom, about 900 wide and 520 tall.
  grass(p)      a patch of short green grass and water plants on the bank, anchored at its middle bottom, about 440 wide.
  footboard(p)  the picture board: a big capybara front foot, four toes with skin between them (partly webbed), paddling; -foot (rotate it),
                -drop0..2 (water drops). About 760 x 560, anchored at its middle.
  swimboard(p)  the picture board: a cut through the river from the side: the water line, the capybara swimming with only its eyes, ears
                and nose above it, its legs paddling under the water (-sw: move it with x; -fl -bl: the paddling legs). About 1500 x 800.
  peek_thumb(p) the thumbnail's picture: a big capybara head peeking out of green water, eyes, ears and nose above the line.
Places (feet on the near bank stand at y 930; the river's back edge is about y 780):
  "riverbend"   the slow jungle river by day: Mango's tree on the near bank at the left with a long branch out over the water (its top at
                y BRY), the water from x 640 to the right, the far bank and jungle behind.
  "shallows"    the river's edge further down: a wide muddy-sand bank across the front, pebbles and a few stones in the water.
  "reedbed"     the bend where tall reeds and water plants grow in the river (the reeds prop goes in front of what hides in them).
  "grassbank"   a soft grassy bank by the river: short grass across the front, the river behind it (y 760-880).
  "river_eve"   "riverbend" when the sun goes down.
"""
import art, art2, art_za_ep22 as A22
from art import INK

CA, CA_S, CA_L, CA_D, PINK = "#c0844a", "#9e6634", "#e0b07a", "#6e4422", "#f2a7a0"
WATER, WATER_D, WATER_L = "#4fa9c2", "#3a8aa3", "#c4ecf4"
BANK, BANK_D, MUD = "#4aa85a", "#3c9550", "#a9824e"
BRY = 430                     # the top of the branch over the river in "riverbend"


def _ol(shapes, w=9, c=INK): return f'<g fill="{c}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _capy(pid):
    """facing RIGHT, feet on y 0"""
    def leg(x, far, name):
        col = CA_S if far else CA
        sh = f'<rect x="{x - 34}" y="-120" width="68" height="114" rx="28"/><ellipse cx="{x + 10}" cy="-8" rx="44" ry="16"/>'
        toes = "" if far else "".join(f'<path d="M{x - 14 + k * 18} -2 l6 -14" stroke="{CA_D}" stroke-width="5" stroke-linecap="round"/>' for k in range(3))
        return f'<g id="{pid}-{name}">{_ol(sh, 8)}<g fill="{col}">{sh}</g><ellipse cx="{x + 10}" cy="-8" rx="44" ry="16" fill="{CA_D}" opacity=".55"/>{toes}</g>'
    far = leg(-150, True, "br") + leg(150, True, "fr")
    near = leg(-190, False, "bl") + leg(110, False, "fl")
    body_sh = '<ellipse cx="-20" cy="-160" rx="250" ry="118"/>'
    body = (_ol(body_sh) + f'<g fill="{CA}">{body_sh}</g>'
            + f'<path d="M-250 -130 A250 118 0 0 0 230 -130 A270 140 0 0 1 -250 -130Z" fill="{CA_L}" opacity=".55"/>'
            + f'<ellipse cx="-40" cy="-238" rx="150" ry="22" fill="{CA_L}" opacity=".45"/>'
            + "".join(f'<path d="M{x} {y} q10 -12 22 -4" stroke="{CA_S}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((-160, -200), (-60, -170), (40, -210), (-120, -120), (80, -150))))
    # the head: a big blunt box, flat on top; eye, ear and nostrils are the bumps on top
    head_sh = ('<path d="M120 -250 C180 -290 300 -290 350 -262 C380 -240 384 -190 366 -150 C346 -110 250 -100 170 -110 C120 -118 100 -200 120 -250Z"/>'
               '<circle cx="232" cy="-282" r="30"/><ellipse cx="338" cy="-286" rx="36" ry="20"/>')
    ear = (f'<g id="{pid}-ear"><ellipse cx="160" cy="-308" rx="27" ry="30" fill="{CA_S}" stroke="{INK}" stroke-width="8"/>'
           f'<ellipse cx="162" cy="-305" rx="12" ry="15" fill="{PINK}"/></g>')
    nos = f'<ellipse cx="350" cy="-294" rx="11" ry="7" fill="{INK}"/><ellipse cx="322" cy="-296" rx="10" ry="6" fill="{INK}" opacity=".85"/>'
    smile = f'<path d="M300 -150 q30 16 60 -4" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    jaw = f'<g id="{pid}-jaw" opacity="0"><path d="M300 -146 q34 30 64 -2 q-6 26 -32 28 q-26 0 -32 -26Z" fill="#b8566a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
    cheek = f'<ellipse cx="262" cy="-176" rx="28" ry="17" fill="{PINK}" opacity=".8"/>'
    head = (f'<g id="{pid}-head">' + ear + _ol(head_sh) + f'<g fill="{CA}">{head_sh}</g>'
            + f'<path d="M140 -240 C200 -270 300 -272 340 -250" stroke="{CA_L}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".6"/>'
            + art.eye(f"{pid}-eye", 234, -286, 22, iris="#3a2414", lid=CA) + nos + cheek + smile + jaw + '</g>')
    return f'<g id="{pid}-b">' + far + body + near + head + '</g>'


def capy(p): return f'<g id="{p}">{_capy(p)}</g>'
def capy_l(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_capy(p)}</g></g>'


def _ripples(pts, col=WATER_L, w=8):
    return "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".9"/>' for x, y in pts)


def wfront(p, x0=640, top=960):
    pts = [(x, y) for x, y in ((760, 1010), (1120, 980), (1460, 1040), (1780, 990), (980, 1080), (1300, 1110), (1640, 1100), (2000, 1050)) if y > top + 16 and x > x0]
    return (f'<g id="{p}"><clipPath id="{p}-cl"><rect x="{x0}" y="{top}" width="4000" height="2000"/></clipPath>'
            f'<g clip-path="url(#{p}-cl)"><rect x="{x0 - 40}" y="{top - 40}" width="4000" height="2000" fill="{WATER}"/>{_ripples(pts)}</g>'
            '</g>')


def ring(p):
    return (f'<g id="{p}"><g id="{p}-in"><ellipse cx="0" cy="0" rx="150" ry="26" fill="none" stroke="{WATER_L}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="0" rx="220" ry="40" fill="none" stroke="{WATER_L}" stroke-width="6" opacity=".7"/></g></g>')


def mango(p):
    return (f'<g id="{p}"><g id="{p}-in">'
            f'<path d="M-70 -60 C-80 -120 0 -150 50 -126 C96 -104 90 -30 50 -8 C10 12 -60 0 -70 -60Z" fill="#ffb02e" stroke="#8a4a12" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M10 -130 C60 -120 90 -80 70 -30 C56 -60 40 -100 10 -130Z" fill="#ff6a3d" opacity=".75"/>'
            f'<path d="M-62 -84 C-60 -120 -30 -138 -4 -136 C-30 -120 -48 -100 -62 -84Z" fill="#9fd45a" opacity=".9"/>'
            f'<ellipse cx="-30" cy="-90" rx="16" ry="24" fill="#fff4c0" opacity=".7" transform="rotate(-30 -30 -90)"/>'
            f'<path d="M-20 -136 q-4 -22 10 -34" stroke="#6a4a26" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M-10 -168 q40 -22 64 4 q-36 18 -64 -4Z" fill="#4fb56c" stroke="#2f8a4c" stroke-width="6" stroke-linejoin="round"/></g></g>')


def stick(p):
    return (f'<g id="{p}"><path d="M0 0 L30 520" stroke="#5a3a1c" stroke-width="22" stroke-linecap="round"/><path d="M0 0 L30 520" stroke="#9a6a3a" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M12 200 l34 -30" stroke="#5a3a1c" stroke-width="10" stroke-linecap="round"/><path d="M14 210 l40 -26 q14 -4 8 10Z" fill="#4fb56c"/></g>')


def reeds(p, n=11, seed=3):
    import random
    r = random.Random(seed)
    out = []
    for k in range(n):
        x = -450 + k * 900 / (n - 1) + r.uniform(-30, 30); h = r.uniform(380, 520); lean = r.uniform(-40, 40)
        col = r.choice(("#3f9e5c", "#2f8a4c", "#57b56a"))
        out.append(f'<path d="M{x:.0f} 0 Q{x + lean * .4:.0f} {-h * .5:.0f} {x + lean:.0f} {-h:.0f}" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{x:.0f} 0 Q{x + lean * .4:.0f} {-h * .5:.0f} {x + lean:.0f} {-h:.0f}" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>')
        if k % 2 == 0:
            out.append(f'<ellipse cx="{x + lean:.0f}" cy="{-h + 30:.0f}" rx="14" ry="44" fill="#8a5a2c" stroke="{INK}" stroke-width="6" transform="rotate({lean / 4:.0f} {x + lean:.0f} {-h + 30:.0f})"/>')
        if k % 3 == 1:
            out.append(f'<path d="M{x:.0f} {-h * .4:.0f} q-60 -40 -110 -20 q50 30 110 20Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    pads = "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="20" fill="#5cb86a" stroke="{INK}" stroke-width="6"/><path d="M{x} {y} l60 -8" stroke="{WATER}" stroke-width="8"/>' for x, y in ((-380, 10), (-60, 20), (300, 6)))
    return f'<g id="{p}"><g id="{p}-in">{"".join(out)}{pads}</g></g>'


def grass(p):
    blades = "".join(f'<path d="M{x} 0 q{-8 + (x % 5) * 4} -44 {-16 + (x % 7) * 5} -78" stroke="#4f9e3e" stroke-width="12" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{x} 0 q{-8 + (x % 5) * 4} -44 {-16 + (x % 7) * 5} -78" stroke="#7cc95e" stroke-width="6" fill="none" stroke-linecap="round"/>'
                     for x in range(-200, 220, 24))
    return f'<g id="{p}"><g id="{p}-in"><ellipse cx="0" cy="0" rx="240" ry="24" fill="#6fbd52"/>{blades}</g></g>'


def footboard(p):
    box = (f'<rect x="-380" y="-280" width="760" height="560" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="-370" y="-270" width="740" height="200" rx="26" fill="#bfe6fb"/><rect x="-370" y="-70" width="740" height="330" rx="20" fill="{WATER}"/>'
           f'<path d="M-370 -70 q60 -14 120 0 q60 14 120 0 q60 -14 120 0 q60 14 120 0 q60 -14 120 0 q60 14 120 0" stroke="{WATER_L}" stroke-width="7" fill="none"/>')
    toes = [(-120, 60), (-40, 90), (40, 90), (120, 60)]
    web = (f'<path d="M-130 -10 L-120 60 Q-80 40 -40 90 Q0 60 40 90 Q80 40 120 60 L130 -10Z" fill="#e8b88a" opacity=".85"/>')
    toe_sh = "".join(f'<path d="M{x * .4:.0f} -60 L{x} {y}" stroke="{INK}" stroke-width="58" stroke-linecap="round"/>' for x, y in toes)
    toe_f = "".join(f'<path d="M{x * .4:.0f} -60 L{x} {y}" stroke="{CA}" stroke-width="42" stroke-linecap="round"/>' for x, y in toes)
    nails = "".join(f'<ellipse cx="{x * 1.08:.0f}" cy="{y + 22}" rx="14" ry="12" fill="{CA_D}"/>' for x, y in toes)
    leg = f'<rect x="-80" y="-260" width="160" height="220" rx="60" fill="{CA}" stroke="{INK}" stroke-width="9"/>'
    foot = f'<g id="{p}-foot" transform="translate(0 0)">{leg}{toe_sh}{web}{toe_f}{nails}</g>'
    drops = "".join(f'<g id="{p}-drop{k}"><path d="M{x} {y} q-16 26 0 34 q16 -8 0 -34Z" fill="#fff" stroke="{WATER_D}" stroke-width="5"/></g>' for k, (x, y) in enumerate(((-250, 100), (230, 60), (-200, 200))))
    return f'<g id="{p}">{box}{foot}{drops}</g>'


def swimboard(p):
    box = (f'<rect x="-750" y="-400" width="1500" height="800" rx="30" fill="#fff" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="-740" y="-390" width="1480" height="260" fill="#bfe6fb"/>'
           f'<rect x="-740" y="-130" width="1480" height="520" fill="{WATER}"/>'
           f'<path d="M-740 270 C-400 240 0 290 400 255 S700 270 740 262 L740 390 L-740 390Z" fill="#8a6a42"/>')
    line = f'<path d="M-740 -130 L740 -130" stroke="{WATER_L}" stroke-width="8"/>'
    sw = f'<g id="{p}-sw" transform="translate(-60 154) scale(.9)">{_capy(p + "c")}</g>'
    ring_ = f'<ellipse cx="190" cy="-130" rx="230" ry="20" fill="none" stroke="{WATER_L}" stroke-width="6" opacity=".8"/>'
    # the water in front of the swimmer below the line is drawn see-through, so the paddling legs show
    veil = f'<rect x="-740" y="-130" width="1480" height="400" fill="{WATER}" opacity=".25"/>'
    return f'<g id="{p}">{box}{sw}{veil}{line}{ring_}</g>'


def peek_thumb(p):
    head = f'<g transform="translate(-735 744) scale(3.0) rotate(-16 245 -200)">{_capy(p + "h")}</g>'
    water = (f'<rect x="-1400" y="40" width="3000" height="900" fill="#3f9a8a"/>' + _ripples(((-700, 160), (300, 210), (-200, 330), (620, 130), (-1000, 260), (-560, 90)), "#bfeee0", 12))
    return f'<g id="{p}">{head}{water}</g>'


# ------------------------------------------------------------------ places
def _far(p):
    far, mid, _ = art2.bg_jungle(p)
    mid = mid.replace('fill="#5cb86a"/>', 'fill="#5cb86a"/>', 1)
    return far, mid


def _farbank():
    return ('<path d="M-500 740 C200 720 800 744 1300 730 S2100 736 2420 742 L2420 800 L-500 800Z" fill="#3f9e5c"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2f8a4c"/>' for x, y, rx, ry in ((60, 744, 120, 40), (520, 736, 160, 46), (1100, 734, 140, 40), (1680, 740, 170, 44), (2160, 744, 130, 40))))


def _river_w(y0=790):
    return (f'<rect x="-500" y="{y0}" width="2920" height="1400" fill="{WATER}"/>'
            + f'<path d="M-500 {y0 + 8} L2420 {y0 + 8}" stroke="{WATER_D}" stroke-width="18" opacity=".5"/>'
            + _ripples(((200, 840), (720, 880), (1180, 850), (1600, 900), (1900, 840), (420, 950), (980, 990), (1500, 1040), (1820, 1000), (700, 1090))))


def bg_riverbend(p):
    far, mid = _far(p)
    bank = (f'<path d="M-500 880 L520 880 C600 890 650 930 670 1000 L700 1300 L-500 1300Z" fill="{MUD}"/>'
            f'<path d="M-500 870 L500 870 C570 878 610 900 630 960 L650 1300 L-500 1300Z" fill="{BANK}"/>'
            + art2._leaf(-60, 1000, 1.4, -60, BANK_D) + art2._leaf(80, 1040, 1.1, -100, "#2f8a4c")
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/><circle cx="{x}" cy="{y}" r="5" fill="#fff6c0"/>' for x, y, c in ((380, 1000, "#ff7aa2"), (180, 960, "#ffb347"))))
    trunk = ('<path d="M150 1300 C160 900 140 500 160 -200 L300 -200 C290 500 310 900 300 1300Z" fill="#7a5632"/>'
             '<path d="M240 1300 C250 900 230 500 250 -200 L300 -200 C290 500 310 900 300 1300Z" fill="#5f4226" opacity=".6"/>')
    branch = (f'<path d="M250 {BRY + 60} C500 {BRY + 10} 800 {BRY - 4} 1060 {BRY + 14} L1060 {BRY + 46} C800 {BRY + 34} 500 {BRY + 46} 270 {BRY + 110}Z" fill="#7a5632" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
              + "".join(art2._leaf(x, BRY + 10, s, r, c) for x, s, r, c in ((1040, 1.0, -30, "#3f9e5c"), (1050, .9, 20, "#2f8a4c"), (880, .8, -150, "#4fb56c"), (640, .7, -40, "#3f9e5c")))
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((220, 120, 330, 170, "#3f9e5c"), (520, 260, 220, 110, "#4fb56c"))))
    near = _farbank() + _river_w() + bank + trunk + branch
    return far, mid, near


def bg_shallows(p):
    far, mid = _far(p)
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9aa3a8" stroke="{INK}" stroke-width="7"/><ellipse cx="{x - rx * .3:.0f}" cy="{y - ry * .4:.0f}" rx="{rx * .3:.0f}" ry="{ry * .2:.0f}" fill="#d8dde0"/>'
                     for x, y, rx, ry in ((1320, 880, 60, 24), (1720, 940, 80, 30), (1520, 1000, 46, 18)))
    pebbles = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="#c9b48a" opacity=".7"/>' for x, y in ((900, 1000), (1000, 1040), (1140, 990), (1260, 1060), (1400, 1100)))
    bank = (f'<path d="M-500 900 C200 890 600 900 860 930 C980 960 1040 1040 1100 1300 L-500 1300Z" fill="#c8a36a"/>'
            f'<path d="M-500 888 C200 878 600 888 820 914" stroke="#a9824e" stroke-width="14" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="8" fill="#a9824e" opacity=".6"/>' for x, y, w in ((200, 1000, 90), (560, 1060, 120), (60, 1110, 70)))
            + art2._leaf(-80, 980, 1.3, -60, BANK_D))
    near = _farbank() + _river_w() + pebbles + stones + bank
    return far, mid, near


def bg_reedbed(p):
    far, mid = _far(p)
    bank = (f'<path d="M-500 900 L380 900 C460 910 520 950 540 1020 L560 1300 L-500 1300Z" fill="{BANK}"/>'
            + art2._leaf(-40, 1000, 1.4, -60, BANK_D))
    back_reeds = f'<g transform="translate(1500 800) scale(.7)" opacity=".85">{reeds(p + "rb", 9, 7)}</g>'
    near = _farbank() + _river_w() + back_reeds + bank
    return far, mid, near


def bg_grassbank(p):
    far, mid = _far(p)
    near = (_farbank() + _river_w(780)
            + f'<path d="M-500 880 C200 860 900 884 1400 866 S2100 872 2420 880 L2420 1300 L-500 1300Z" fill="#6fbd52"/>'
            + f'<path d="M-500 880 C200 860 900 884 1400 866 S2100 872 2420 880" stroke="#4f9e3e" stroke-width="12" fill="none"/>'
            + "".join(f'<path d="M{x} {y} q-6 -30 -14 -50 M{x + 12} {y} q2 -34 8 -56 M{x + 24} {y} q8 -26 20 -44" stroke="#4f9e3e" stroke-width="8" fill="none" stroke-linecap="round"/>'
                      for x, y in ((100, 1000), (420, 1060), (880, 1020), (1300, 1070), (1700, 1010), (2000, 1060), (-200, 1040)))
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/><circle cx="{x}" cy="{y}" r="5" fill="#fff6c0"/>' for x, y, c in ((300, 990, "#ff7aa2"), (1160, 1010, "#fff"), (1560, 1050, "#ffb347"))))
    return far, mid, near


def bg_river_eve(p):
    far0, mid0, near0 = A22.bg_jungle_eve(p)
    _, _, near = bg_riverbend(p)
    return far0, mid0, A22._warm(near)


art.BG.update({"riverbend": bg_riverbend, "shallows": bg_shallows, "reedbed": bg_reedbed, "grassbank": bg_grassbank, "river_eve": bg_river_eve})
art.PLACE.update({"riverbend": "the slow jungle river by Mango's tree", "shallows": "the muddy edge of the river", "reedbed": "the reeds in the river",
                  "grassbank": "the grassy bank by the river", "river_eve": "the jungle river at sunset"})
