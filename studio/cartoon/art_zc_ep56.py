"""Pictures for zc_ep56 "What Can a Tapir Do With Its Nose?" (Jungle week, Dec 20 2026). New props only: no character, place or older prop
is drawn differently (Dot and her mama are art_za_ep05's "tapir" / "tapir_mama" as they are, Mango art2's spider monkey and art_zc_ep04's
"monkey_hangfruit", Milo art.py's; the places are art_za_ep05's "hollow" and art_za_ep66's "riverbend", "shallows", "reedbed", "grassbank",
"river_eve", used as they are; the water in front of a swimmer is art_za_ep66.wfront).

What the drawings show was read on Dec 20 2026 (quotes in episodes/zc_ep56.py): "The tapir's nose and upper lip combine into a flexible snout"
(San Diego Zoo); the snout "can be used as a snorkel when swimming underwater" (San Diego Zoo Wildlife Alliance); calves "look like brown- and
beige-striped watermelons on legs", the pattern "great camouflage ... in the dappled sunlight of the forest" (San Diego Zoo); tapirs drop the
seeds of the fruit they eat in new places (National Geographic, San Diego Zoo).

Props (drawn IN FRONT of the actors, in the order listed):
  lowbranch(p)   a leafy branch coming down from the top left; (0, 0) is the middle of its leaf bunch, about 420 wide. Leaves -l0..-l5
                 (strip them one by one: fade or drop), the bunch -bunch (bend it with rotation round (0 0)).
  fruittree(p)   a fruit tree standing on the bank: trunk at x -60..60 from y 0 up to -560, a round leafy crown from y -1060 to -480,
                 a low branch at y -500 reaching LEFT to x -420 (-br; hang a monkey from its far end, about x -330 y -490), four golden fruit -f0..-f3 hanging under the crown. About 900 wide.
  fruitpile(p)   three golden fruits lying on the grass, (0, 0) the middle of their bottom, about 300 wide (-a -b -c).
  snoutboard(p)  picture board (1300 x 760): Dot big, side view, her snout coloured in two halves: the nose (-nose, light blue, top) and the
                 upper lip (-lip, pink, bottom); arrows round the snout tip (-arr: up, down, forward, curl) for "moves in all directions".
                 Both halves and the arrows start hidden (opacity 0). Dot's own parts carry the prefix p + "t" (-tt-trunk: wiggle it).
  swimboard(p)   picture board: a cut through the river: sky and far bank above the water line (y -120), Dot under the water with her head
                 tipped up, only the tip of her snout above the line (-sw: the swimmer, slide her with x), see-through water in front,
                 bubbles -b0..-b2 and the air above the snout tip (-air, three little lines).
  coatboard(p)   picture board: left half Dot in dappled sunlight (light patches round her, -dot), right half her plain mama (-mama), an arrow
                 between (-arrow).
  seedboard(p)   picture board in three panels: a golden fruit with seeds (-p1), a tapir walking with a little seed trail behind (-p2,
                 seeds -s0..-s2), a little green sprout growing from the ground (-p3, -sprout: scale it from its foot (0 0) of the panel).
"""
import art, art2, kit
from art import INK
import art_za_ep05 as A05

W, H = 1300, 760


def _ol(shapes, w=8, c=INK): return f'<g fill="{c}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'
def _frame(): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
def _clip(p): return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'
def _board(p, inner): return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{inner}</g>{_frame()}</g>'


LEAF, LEAF_D, LEAF_L = "#4fb56c", "#2f8a4c", "#7fd08a"
BARK, BARK_D = "#8a5a32", "#5a3820"


# ------------------------------------------------------------------ a low leafy branch
def lowbranch(p):
    br = "M-640 -520 C-420 -420 -220 -200 -20 -40"
    leaves = []
    for k, (x, y, r) in enumerate(((-120, -80, 20), (-40, -20, 70), (60, -60, 110), (-10, 60, 150), (90, 30, 40), (-110, 20, 100))):
        leaves.append(f'<g id="{p}-l{k}"><g transform="translate({x} {y}) rotate({r})">'
                      f'<path d="M0 0 C40 -70 130 -80 190 -20 C130 20 50 30 0 0Z" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="8" stroke-linejoin="round"/>'
                      f'<path d="M10 -6 C70 -36 120 -38 176 -22" stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                      f'<path d="M30 -22 C70 -50 110 -52 140 -40" stroke="{LEAF_L}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/></g></g>')
    return (f'<g id="{p}"><path d="{br}" stroke="{INK}" stroke-width="46" fill="none" stroke-linecap="round"/>'
            f'<path d="{br}" stroke="{BARK}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-bunch">' + "".join(leaves) + '</g></g>')


# ------------------------------------------------------------------ a fruit tree on the bank
def fruittree(p):
    trunk = '<path d="M-70 0 C-60 -200 -70 -400 -50 -560 L50 -560 C70 -400 60 -200 80 0Z"/>'
    branch = '<path d="M-30 -500 C-130 -520 -300 -520 -420 -490" stroke-width="40" fill="none"/>'
    crown = [(-260, -700, 230), (0, -850, 280), (250, -720, 230), (-120, -560, 170), (150, -580, 170), (0, -660, 220)]
    csh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in crown)
    fruit = "".join(f'<g id="{p}-f{k}" transform="translate({x} {y}) scale(.42)">{art2.fruit(f"{p}fr{k}")}</g>' for k, (x, y) in enumerate(((-250, -520), (-60, -470), (170, -500), (300, -620))))
    return (f'<g id="{p}">{_ol(trunk)}<g fill="{BARK}">{trunk}</g>'
            f'<path d="M-20 -80 C-14 -200 -24 -340 -10 -480" stroke="{BARK_D}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'<g id="{p}-br"><path d="M-30 -500 C-130 -520 -300 -520 -420 -490" stroke="{INK}" stroke-width="56" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30 -500 C-130 -520 -300 -520 -420 -490" stroke="{BARK}" stroke-width="38" fill="none" stroke-linecap="round"/></g>'
            f'{_ol(csh, 9, "#1f6a36")}<g fill="#3f9e5c">{csh}</g>'
            + "".join(f'<circle cx="{x - r * .2:.0f}" cy="{y - r * .25:.0f}" r="{r * .55:.0f}" fill="#57c078" opacity=".8"/>' for x, y, r in crown)
            + fruit + '</g>')


def fruitpile(p):
    return (f'<g id="{p}">' + "".join(f'<g id="{p}-{n}" transform="translate({x} {y}) scale({s})">{art2.fruit(f"{p}{n}f")}</g>'
                                       for n, x, y, s in (("a", -100, 0, .5), ("b", 100, 0, .5), ("c", 0, -8, .55))) + '</g>')


# ------------------------------------------------------------------ boards
def _paper(col="#fff7e4"): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="{col}"/>'


SNOUT_D = "M286 -310 C350 -314 400 -292 414 -250 C424 -220 416 -192 392 -192 C370 -192 366 -212 348 -218 C328 -224 308 -220 292 -212Z"


def snoutboard(p):
    t = p + "t"
    dot = A05.tapir(t, True)
    halves = (f'<defs><clipPath id="{p}-sc"><path d="{SNOUT_D}"/></clipPath></defs>'
              f'<g clip-path="url(#{p}-sc)"><g id="{p}-nose" opacity="0"><rect x="270" y="-330" width="170" height="78" fill="#7fd0ff" opacity=".75"/></g>'
              f'<g id="{p}-lip" opacity="0"><rect x="270" y="-252" width="170" height="80" fill="#ff8fb1" opacity=".75"/></g></g>')
    arrow = lambda d, hx, hy, a: (f'<path d="{d}" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#ffd23f" stroke-width="10" fill="none" stroke-linecap="round"/>'
                                  f'<path d="M0 -18 L24 0 L0 18Z" fill="#ffd23f" stroke="{INK}" stroke-width="6" stroke-linejoin="round" transform="translate({hx} {hy}) rotate({a})"/>')
    arr = (f'<g id="{p}-arr" opacity="0">' + arrow("M430 -280 q20 -60 0 -110", 430, -394, -100) + arrow("M440 -190 q24 50 0 100", 438, -86, 95)
           + arrow("M450 -236 l90 0", 552, -236, 0) + arrow("M372 -330 q-10 -50 -60 -60", 300, -392, 200) + '</g>')
    inner = _paper() + '<ellipse cx="0" cy="330" rx="760" ry="90" fill="#cfeebc"/>'
    inner += f'<g transform="translate(-380 300) scale(1.45)">{dot}{halves}{arr}</g>'
    return _board(p, inner)


def swimboard(p):
    sky = '<rect x="-650" y="-380" width="1300" height="260" fill="#bfefff"/>'
    bank = ('<path d="M-650 -150 C-400 -190 -100 -170 200 -180 S560 -170 650 -160 L650 -120 L-650 -120Z" fill="#4fb56c"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((-560, -200, 90, "#3f9e5c"), (-420, -190, 70, "#57c078"), (420, -210, 100, "#3f9e5c"), (560, -190, 80, "#57c078"))))
    deep = '<rect x="-650" y="-120" width="1300" height="520" fill="#4ea6d8"/><rect x="-650" y="250" width="1300" height="160" fill="#c9a46a"/>'
    d = A05.tapir(p + "t", True).replace(f'<g id="{p}t-neck">', f'<g id="{p}t-neck" transform="rotate(-50 150 -240)">', 1)
    sw = f'<g id="{p}-sw"><g transform="translate(-180 230) rotate(-8) scale(.8)">{d}</g></g>'
    # the tip of the snout after the two turns sits at about (-25, -140), the water line at -112 (looked at, Dec 20)
    front = ('<rect x="-650" y="-112" width="1300" height="380" fill="#58b9e8" opacity=".55"/>'
             '<path d="M-650 -112 L650 -112" stroke="#d6f0fb" stroke-width="10"/>'
             + "".join(f'<path d="M{x} -112 q30 -12 60 0 q30 12 60 0" stroke="#d6f0fb" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (-560, -300, 300, 480)))
    bub = "".join(f'<circle id="{p}-b{k}" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e8f8ff" stroke-width="7"/>' for k, (x, y, r) in enumerate(((60, 20, 16), (90, -30, 11), (40, -70, 8))))
    air = (f'<g id="{p}-air">' + "".join(f'<path d="M{x} {y} q8 -18 0 -36" stroke="#5a8ab0" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-64, -186), (-30, -196), (4, -186))) + '</g>')
    return _board(p, sky + bank + deep + sw + front + bub + air)


def coatboard(p):
    left = ('<rect x="-650" y="-380" width="650" height="760" fill="#3f9e5c"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#b8ec86" opacity=".8"/>' for x, y, rx, ry in
                      ((-520, -220, 80, 40), (-330, -280, 60, 30), (-150, -200, 90, 42), (-560, 40, 70, 30), (-100, 60, 80, 34), (-420, 280, 90, 30), (-200, 300, 70, 26)))
            + "".join(art2._leaf(x, y, 1.0, r, "#2f8a4c") for x, y, r in ((-640, -360, 20), (-120, -380, 120), (-650, 200, -20))))
    right = '<rect x="0" y="-380" width="650" height="760" fill="#e8f6ff"/><ellipse cx="325" cy="300" rx="300" ry="40" fill="#cfeebc"/>'
    dot = f'<g id="{p}-dot" transform="translate(-400 260) scale(.66)">{A05.tapir(p + "d", True)}</g>'
    mama = f'<g id="{p}-mama" transform="translate(250 290) scale(.82)">{A05.tapir(p + "m", False)}</g>'
    arrow = (f'<g id="{p}-arrow"><path d="M-70 -260 L60 -260" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M-70 -260 L60 -260" stroke="#ffd23f" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M50 -296 L104 -260 L50 -224Z" fill="#ffd23f" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>')
    line = f'<path d="M0 {-H / 2} L0 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return _board(p, left + right + dot + mama + line + arrow)


def seedboard(p):
    bg = _paper("#fff3da") + '<rect x="-650" y="200" width="1300" height="200" fill="#9fd47a"/><path d="M-650 200 L650 200" stroke="#6fae4e" stroke-width="10"/>'
    lines = "".join(f'<path d="M{x} {-H / 2} L{x} {H / 2}" stroke="{INK}" stroke-width="8" stroke-dasharray="30 22"/>' for x in (-217, 217))
    seed = lambda x, y, a=20, s=1.0: (f'<ellipse cx="{x}" cy="{y}" rx="{16 * s:.0f}" ry="{24 * s:.0f}" fill="#8a5a2c" stroke="#4a2c10" stroke-width="6" transform="rotate({a} {x} {y})"/>')
    p1 = (f'<g id="{p}-p1"><g transform="translate(-433 60) scale(1.25)">{art2.fruit(p + "fr")}</g>'
          f'<ellipse cx="-433" cy="40" rx="62" ry="70" fill="#ffe08a"/>' + seed(-455, 20, -20) + seed(-410, 30, 25) + seed(-440, 70, 5) + '</g>')
    trail = "".join(f'<g id="{p}-s{k}">{seed(x, 214, a, .9)}</g>' for k, (x, a) in enumerate(((-140, 30), (-80, -20), (-20, 40))))
    p2 = f'<g id="{p}-p2"><g transform="translate(60 196) scale(.5)">{A05.tapir(p + "t", False)}</g>{trail}</g>'
    sprout = (f'<g id="{p}-sprout"><path d="M0 0 C0 -60 6 -120 0 -180" stroke="#2f8a4c" stroke-width="16" fill="none" stroke-linecap="round"/>'
              + art2._leaf(0, -120, .7, -150, "#4fb56c") + art2._leaf(0, -160, .7, -30, "#57c078") + '</g>')
    p3 = f'<g id="{p}-p3">' + seed(433, 214, 10) + f'<g transform="translate(433 204)">{sprout}</g></g>'
    return _board(p, bg + lines + p1 + p2 + p3)


# the board kinds are props; nothing new is registered in art2.RIGS
