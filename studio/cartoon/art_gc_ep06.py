"""Art for gc_ep06 "How Do Bees Make Honey?" (Gizmo Explains, daily run Nov 28 2026, session_014CFVfVQAgNcv615ecFaKQm): one new place (ghive: inside
a beehive, a warm wall of wax honeycomb) and the props (a friendly honey bee with fluttering wings, a honey stomach and pollen baskets; a big flower
with a drop of nectar; a piece of honeycomb whose cells fill with nectar, turn to thick honey and get wax caps; one big cell close up; a beehive box
in the garden; a honey jar). Registered from here the way art_gc_ep02.py does: nothing that exists changes. Props are drawn around (0, 0)."""
import math
import art, art2, kit
from art import INK, SUN
from art_gizmo import NAVY, SCREEN, CYAN, ACC, ORANGE, SILVER, STEEL, B1, B2, GREEN, _grad, _flower

BEE_Y = "#ffc928"; BEE_D = "#3a2a1a"; WING = "#e8f6ff"; HONEY = "#f2a516"; HONEYD = "#b86e05"; NECTAR = "#fff2a6"; WAX = "#ffe08a"; WAXD = "#d9a531"
PINK = "#ff7aa2"; PINKD = "#d94f7c"


def _hex(cx, cy, r):
    return " ".join(f"{cx + r * math.cos(math.radians(60 * k)):.0f},{cy + r * math.sin(math.radians(60 * k)):.0f}" for k in range(6))


# ================================================================== place
def bg_ghive(p):
    """Inside a beehive: a warm amber light and a whole wall of wax honeycomb (some cells golden with honey, some capped pale), darker at the edges."""
    r = 78; dx = r * 1.5; dy = r * math.sqrt(3)
    cells = []
    for i in range(-6, 26):
        for j in range(-6, 14):
            x = -600 + i * dx; y = -300 + j * dy + (dy / 2 if i % 2 else 0)
            k = (i * 7 + j * 13) % 5
            fill = ("#c98a26", "#b8740f", "#d9a040", "#c2801c", "#a8650a")[k]
            cells.append(f'<polygon points="{_hex(x, y, r - 4)}" fill="{fill}" stroke="#7d4c06" stroke-width="10"/>')
    far = (f'<rect x="-600" y="-900" width="3120" height="2900" fill="#e0a030"/>' + "".join(cells)
           + f'<radialGradient id="{p}rv" cx="50%" cy="45%" r="70%"><stop offset="55%" stop-color="#5a3404" stop-opacity="0"/><stop offset="100%" stop-color="#5a3404" stop-opacity=".55"/></radialGradient>'
           + f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}rv)"/>'
           + f'<rect x="-600" y="-900" width="3120" height="2900" fill="#3a2002" opacity=".18"/>')
    return far, "", ""


art.BG.update({"ghive": bg_ghive})
art.PLACE.update({"ghive": "inside the beehive"})


# ================================================================== props
def bee(pid, flip=False, pollen=False, tummy=False):
    """A friendly honey bee facing right, its middle at (0, 0), about 300 wide: a striped yellow body, a round head with big eyes and a smile,
    two antennae, six little legs, -wings (two see-through wings the engine flutters), -pollen (orange pollen balls on the back legs; shown when
    pollen=True, else opacity 0) and -tummy (the honey stomach: a drop of nectar seen inside the body; opacity 0 unless tummy=True)."""
    pol = "" if pollen else ' opacity="0"'
    tum = "" if tummy else ' opacity="0"'
    legs = "".join(f'<path d="M{x} 50 q{-6} 26 {-16} 40" stroke="{BEE_D}" stroke-width="9" fill="none" stroke-linecap="round"/>' for x in (-40, 0, 40))
    body = (f'<ellipse cx="-10" cy="0" rx="100" ry="70" fill="{BEE_Y}" stroke="{BEE_D}" stroke-width="9"/>'
            f'<path d="M-62 -56 Q-48 0 -62 56 L-36 66 Q-20 0 -36 -66Z" fill="{BEE_D}"/><path d="M-4 -70 Q12 0 -4 70 L22 66 Q36 0 22 -66Z" fill="{BEE_D}"/>'
            f'<path d="M-110 0 L-138 -6 L-110 12Z" fill="{BEE_D}"/>'
            f'<g id="{pid}-tummy"{tum}><ellipse cx="-30" cy="10" rx="40" ry="32" fill="#fff" opacity=".85" stroke="{HONEYD}" stroke-width="6"/>'
            f'<path d="M-30 -14 C-14 4 -10 12 -10 22 A20 20 0 0 1 -50 22 C-50 12 -46 4 -30 -14Z" fill="{HONEY}" stroke="{HONEYD}" stroke-width="5"/></g>')
    head = (f'<circle cx="104" cy="-14" r="54" fill="{BEE_Y}" stroke="{BEE_D}" stroke-width="9"/>'
            f'<path d="M96 -64 Q86 -110 60 -122" stroke="{BEE_D}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="58" cy="-124" r="11" fill="{BEE_D}"/>'
            f'<path d="M122 -64 Q132 -110 160 -118" stroke="{BEE_D}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="162" cy="-120" r="11" fill="{BEE_D}"/>'
            f'<ellipse cx="96" cy="-24" rx="15" ry="19" fill="#fff" stroke="{BEE_D}" stroke-width="5"/><circle cx="99" cy="-22" r="9" fill="{BEE_D}"/>'
            f'<ellipse cx="132" cy="-24" rx="15" ry="19" fill="#fff" stroke="{BEE_D}" stroke-width="5"/><circle cx="135" cy="-22" r="9" fill="{BEE_D}"/>'
            f'<circle cx="101" cy="-26" r="3" fill="#fff"/><circle cx="137" cy="-26" r="3" fill="#fff"/>'
            f'<path d="M98 8 Q116 24 136 6" stroke="{BEE_D}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="84" cy="4" rx="10" ry="6" fill="{PINK}" opacity=".55"/><ellipse cx="148" cy="2" rx="10" ry="6" fill="{PINK}" opacity=".55"/>')
    wings = (f'<g id="{pid}-wings"><ellipse cx="-30" cy="-100" rx="44" ry="62" fill="{WING}" stroke="#7fb6d9" stroke-width="6" opacity=".9" transform="rotate(-20 -30 -100)"/>'
             f'<ellipse cx="22" cy="-104" rx="40" ry="58" fill="{WING}" stroke="#7fb6d9" stroke-width="6" opacity=".9" transform="rotate(18 22 -104)"/></g>')
    pollen_g = f'<g id="{pid}-pollen"{pol}><circle cx="-58" cy="98" r="18" fill="{ORANGE}" stroke="#c96a00" stroke-width="5"/><circle cx="-18" cy="102" r="16" fill="{ORANGE}" stroke="#c96a00" stroke-width="5"/></g>'
    inner = legs + pollen_g + body + head + wings
    if flip: inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return f'<g id="{pid}"><g id="{pid}-fly">{inner}</g></g>'


def bee_l(pid): return bee(pid, flip=True)
def bee_t(pid): return bee(pid, tummy=True)
def bee_lt(pid): return bee(pid, flip=True, tummy=True)
def bee_p(pid): return bee(pid, pollen=True)
def bee_lp(pid): return bee(pid, flip=True, pollen=True)


def flower(pid, col=PINK, line=PINKD):
    """A big flower standing on (0, 0), its middle at (0, -420): a stem with two leaves, eight petals, a yellow centre; -nectar is a shiny drop of
    nectar in the centre (opacity 0 until shown), -pollen the pollen dots on the centre."""
    pet = "".join(f'<ellipse cx="0" cy="-118" rx="46" ry="82" fill="{col}" stroke="{line}" stroke-width="8" transform="translate(0 -420) rotate({a}) translate(0 0)"/>' for a in range(0, 360, 45))
    return (f'<g id="{pid}"><path d="M0 0 C-14 -140 14 -280 0 -420" stroke="{GREEN[1]}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-70" cy="-170" rx="76" ry="28" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="7" transform="rotate(-30 -70 -170)"/>'
            f'<ellipse cx="72" cy="-250" rx="76" ry="28" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="7" transform="rotate(30 72 -250)"/>'
            + pet + f'<circle cx="0" cy="-420" r="74" fill="{SUN}" stroke="#e8a000" stroke-width="8"/>'
            f'<g id="{pid}-pollen">' + "".join(f'<circle cx="{x}" cy="{-420 + y}" r="9" fill="{ORANGE}"/>' for x, y in ((-40, -20), (36, -30), (-20, 34), (30, 30), (0, -46), (-46, 16), (46, 4))) + '</g>'
            f'<g id="{pid}-nectar" opacity="0"><path d="M0 -470 C22 -440 30 -424 30 -410 A30 30 0 0 1 -30 -410 C-30 -424 -22 -440 0 -470Z" fill="{NECTAR}" stroke="{HONEY}" stroke-width="7"/>'
            f'<ellipse cx="-10" cy="-414" rx="7" ry="11" fill="#fff"/></g></g>')


def flower_y(pid): return flower(pid, SUN, "#e8a000")
def flower_c(pid): return flower(pid, ACC, "#2bb7c4")


def comb(pid, n=4, m=3, r=86):
    """A piece of honeycomb: n x m wax cells (six sides each) around (0, 0). Layers for the story, each opacity 0 until the episode shows it:
    -nectar (thin watery nectar in every cell), -honey (thick golden honey), -caps (pale wax lids), -air (wavy lines: the air the wings blow)."""
    dx = r * 1.5; dy = r * math.sqrt(3)
    pts = [((i - (n - 1) / 2) * dx, (j - (m - 1) / 2) * dy + (dy / 2 if i % 2 else 0) - dy / 4) for i in range(n) for j in range(m)]
    walls = "".join(f'<polygon points="{_hex(x, y, r - 5)}" fill="#fff7dc" stroke="{WAXD}" stroke-width="14"/>' for x, y in pts)
    inner = lambda col, op, k=.72: "".join(f'<polygon points="{_hex(x, y + r * (1 - k) * .4, (r - 5) * k)}" fill="{col}" opacity="{op}"/>' for x, y in pts)
    honey = "".join(f'<polygon points="{_hex(x, y, r - 14)}" fill="{HONEY}"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" rx="{r * .12:.0f}" ry="{r * .2:.0f}" fill="#fff" opacity=".55"/>' for x, y in pts)
    caps = "".join(f'<polygon points="{_hex(x, y, r - 12)}" fill="{WAX}" stroke="{WAXD}" stroke-width="5"/><path d="M{x - r * .4:.0f} {y:.0f} q{r * .4:.0f} {-r * .2:.0f} {r * .8:.0f} 0" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/>' for x, y in pts)
    w = n * dx + r
    air = "".join(f'<path d="M{-w / 2:.0f} {y:.0f} q{w / 8:.0f} -40 {w / 4:.0f} 0 q{w / 8:.0f} 40 {w / 4:.0f} 0 q{w / 8:.0f} -40 {w / 4:.0f} 0 q{w / 8:.0f} 40 {w / 4:.0f} 0" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/>'
                  for y in (-m * dy / 2 - 60, -m * dy / 2 - 130))
    return (f'<g id="{pid}">{walls}<g id="{pid}-nectar" opacity="0">{inner("#ffe066", 1)}</g><g id="{pid}-honey" opacity="0">{honey}</g>'
            f'<g id="{pid}-caps" opacity="0">{caps}</g><g id="{pid}-air" opacity="0">{air}</g></g>')


def comb_big(pid): return comb(pid, 5, 3, 96)


def cell(pid, r=230):
    """ONE wax cell seen close, its middle at (0, 0): six wax walls; -nectar (a little thin nectar at the bottom), -honey (full of thick honey),
    -cap (the wax lid), each opacity 0 until shown; -six: six dots on the corners, to count the six sides."""
    return (f'<g id="{pid}"><polygon points="{_hex(0, 0, r)}" fill="#fff7dc" stroke="{WAXD}" stroke-width="30" stroke-linejoin="round"/>'
            f'<g id="{pid}-nectar" opacity="0"><polygon points="{_hex(0, 40, r * .55)}" fill="{NECTAR}" stroke="#f3d76a" stroke-width="6"/></g>'
            f'<g id="{pid}-honey" opacity="0"><polygon points="{_hex(0, 0, r - 24)}" fill="{HONEY}"/><ellipse cx="{-r * .35:.0f}" cy="{-r * .35:.0f}" rx="{r * .1:.0f}" ry="{r * .18:.0f}" fill="#fff" opacity=".6"/></g>'
            f'<g id="{pid}-cap" opacity="0"><polygon points="{_hex(0, 0, r - 20)}" fill="{WAX}" stroke="{WAXD}" stroke-width="10"/>'
            f'<path d="M{-r * .45:.0f} {-r * .05:.0f} q{r * .45:.0f} {-r * .25:.0f} {r * .9:.0f} 0" stroke="#fff" stroke-width="12" fill="none" opacity=".7"/></g>'
            f'<g id="{pid}-six" opacity="0">' + "".join(f'<circle cx="{r * math.cos(math.radians(60 * k)):.0f}" cy="{r * math.sin(math.radians(60 * k)):.0f}" r="30" fill="{ACC}" stroke="{NAVY}" stroke-width="8"/>' for k in range(6)) + '</g></g>')


def hive(pid):
    """A beehive box standing in the garden, its bottom at (0, 0): a stand, three white wooden boxes, a roof and a little door at the bottom where
    the bees go in and out. -snow: snow on the roof (opacity 0)."""
    box = lambda y, h: (f'<rect x="-210" y="{y}" width="420" height="{h}" rx="10" fill="#fdfaf0" stroke="{NAVY}" stroke-width="10"/>'
                        f'<rect x="-90" y="{y + h * .38:.0f}" width="180" height="20" rx="10" fill="#d9d2bd"/>')
    return (f'<g id="{pid}"><ellipse cx="0" cy="8" rx="300" ry="30" fill="#000" opacity=".14"/>'
            f'<rect x="-190" y="-80" width="30" height="80" fill="#9a6a3a" stroke="{NAVY}" stroke-width="8"/><rect x="160" y="-80" width="30" height="80" fill="#9a6a3a" stroke="{NAVY}" stroke-width="8"/>'
            f'<rect x="-240" y="-110" width="480" height="40" rx="8" fill="#b07a42" stroke="{NAVY}" stroke-width="8"/>'
            + box(-290, 180) + box(-470, 180) + box(-650, 180)
            + f'<rect x="-70" y="-140" width="140" height="26" rx="12" fill="{NAVY}"/>'
            f'<path d="M-250 -650 L-250 -700 L250 -700 L250 -650Z" fill="#ff8a5b" stroke="{NAVY}" stroke-width="10"/>'
            f'<g id="{pid}-snow" opacity="0"><path d="M-262 -700 C-200 -760 -60 -740 0 -752 C80 -766 200 -748 262 -700Z" fill="#fff" stroke="#c9d6ea" stroke-width="6"/></g></g>')


def jar(pid):
    """A glass jar of golden honey standing on (0, 0), with a lid and a honey dipper's drip on the side. No words on it."""
    return (f'<g id="{pid}"><rect x="-130" y="-330" width="260" height="330" rx="50" fill="#fff" opacity=".35" stroke="#9fb0cc" stroke-width="10"/>'
            f'<rect x="-114" y="-270" width="228" height="254" rx="40" fill="{HONEY}"/><ellipse cx="-62" cy="-200" rx="16" ry="40" fill="#fff" opacity=".55"/>'
            f'<rect x="-146" y="-380" width="292" height="70" rx="20" fill="{ORANGE}" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M110 -310 C130 -280 128 -250 118 -230 A14 14 0 0 1 96 -238 C100 -260 100 -290 110 -310Z" fill="{HONEY}" stroke="{HONEYD}" stroke-width="5"/></g>')


def nectar_drop(pid):
    """A drop of thin nectar (pale yellow)."""
    return (f'<g id="{pid}"><path d="M0 -70 C34 -24 46 0 46 22 A46 46 0 0 1 -46 22 C-46 0 -34 -24 0 -70Z" fill="{NECTAR}" stroke="{HONEY}" stroke-width="8"/>'
            f'<ellipse cx="-16" cy="16" rx="10" ry="16" fill="#fff" opacity=".75"/></g>')


def honey_drop(pid):
    """A drop of thick golden honey."""
    return (f'<g id="{pid}"><path d="M0 -70 C34 -24 46 0 46 22 A46 46 0 0 1 -46 22 C-46 0 -34 -24 0 -70Z" fill="{HONEY}" stroke="{HONEYD}" stroke-width="8"/>'
            f'<ellipse cx="-16" cy="16" rx="10" ry="16" fill="#fff" opacity=".6"/></g>')


def flowers_many(pid):
    """A row of many little flowers (to count: a bee visits lots of flowers in a day), standing on (0, 0), about 1300 wide."""
    cols = (PINK, SUN, ACC, "#fff", PINK, SUN, ACC, "#fff", PINK, SUN)
    return f'<g id="{pid}">' + "".join(_flower(-585 + k * 130, 0 - (k % 2) * 40, 1.1, c) for k, c in enumerate(cols)) + '</g>'
