"""Art for gc_ep21 "How Does a Caterpillar Become a Butterfly?" (Gizmo Explains, daily run Dec 13 2026, session_014CFVfXUjKPE9tkEw62S4Sj):
no new place (the episode uses glab, gbench, gpark, gtrack, gmeadow and the board) and the props: a caterpillar and a monarch butterfly side by side
(the hook); the life-cycle wheel (egg, caterpillar, chrysalis, butterfly with arrows between); a milkweed leaf with a tiny egg, a round close-up of
the egg and a baby caterpillar that hatches; a caterpillar munching a leaf (three leaf pieces go, the caterpillar grows); a caterpillar on a twig
with its old skins and five counting dots; a caterpillar hanging in a J from a twig and the green chrysalis it turns into (a window shows the
butterfly taking shape inside); a butterfly just out of its chrysalis whose crumpled, wet wings open and dry; a butterfly on a flower with its
long tube coiled, then straight into the flower; a butterfly laying eggs on a milkweed leaf.
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own
(its place and size are on a group inside it)."""
import math
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER

LEAF = "#5cc16a"; LEAFD = "#2f7d3a"; LEAFL = "#8fdc7a"; EGG = "#fff3c4"; YEL = "#ffd23f"; BLK = "#2b2b38"; WHT = "#ffffff"
ORA = "#f7931e"; ORAL = "#ffb347"; JADE = "#7fd6a0"; JADED = "#3f9e6c"; GOLD = "#ffd23f"; TWIG = "#8a5a2c"; TWIGD = "#5a3a1c"
PINK = "#ff8fc0"; PINKD = "#c9508a"; MAG = "#b06ad9"; NECT = "#ffe066"; DROP = "#9fdcff"; SKIN = "#e8d9a8"; FACE = "#ffe07a"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def at(x, y, inner, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


# ------------------------------------------------------------------ pieces
def cat(cid, L=1.0):
    """A friendly monarch caterpillar lying along x, tail at x -170*L, head at x +190*L, belly on y 0. Stripes black / yellow / white, a smiling
    yellow face, two black feelers at each end, little feet. Head group cid-h (the engine pulses it: munching)."""
    w = 340 * L; x0 = -170 * L; h = 86
    stripes = "".join(f'<rect x="{x0 + k * 34 * L:.0f}" y="{-h}" width="{34 * L * .55:.0f}" height="{h}" fill="{(BLK, YEL)[k % 2]}"/>' for k in range(10))
    feet = "".join(f'<ellipse cx="{x0 + 30 + k * 52 * L:.0f}" cy="4" rx="13" ry="10" fill="{BLK}"/>' for k in range(int(6 * L) or 1))
    body = (f'<defs><clipPath id="{cid}-cl"><rect x="{x0:.0f}" y="{-h}" width="{w:.0f}" height="{h}" rx="{h / 2}"/></clipPath></defs>'
            f'{feet}<rect x="{x0:.0f}" y="{-h}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{WHT}"/>'
            f'<g clip-path="url(#{cid}-cl)">{stripes}</g>'
            f'<rect x="{x0:.0f}" y="{-h}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="none" stroke="{NAVY}" stroke-width="10"/>'
            f'<path d="M{x0 + 20:.0f} {-h + 10} q-30 -50 -60 -60" stroke="{BLK}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    hx = x0 + w + 10
    head = (f'<g id="{cid}-h"><circle cx="{hx:.0f}" cy="-62" r="62" fill="{FACE}" stroke="{NAVY}" stroke-width="10"/>'
            f'<circle cx="{hx - 8:.0f}" cy="-78" r="11" fill="{INK}"/><circle cx="{hx + 26:.0f}" cy="-78" r="11" fill="{INK}"/>'
            f'<circle cx="{hx - 4:.0f}" cy="-82" r="4" fill="{WHT}"/><circle cx="{hx + 30:.0f}" cy="-82" r="4" fill="{WHT}"/>'
            f'<path d="M{hx - 10:.0f} -46 Q{hx + 10:.0f} -28 {hx + 32:.0f} -46" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{hx - 30:.0f}" cy="-50" rx="12" ry="8" fill="#ffb3c1"/>'
            f'<path d="M{hx - 14:.0f} -118 q-10 -50 -40 -66 M{hx + 22:.0f} -120 q10 -50 40 -64" stroke="{BLK}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    return body + head


def wing(op_ora=ORA):
    """The LEFT wings of a monarch seen from above (forewing up, hindwing down), body at x 0."""
    fore = "M-8 -10 C-60 -170 -250 -230 -330 -170 C-360 -120 -300 -40 -200 -10 C-120 10 -40 6 -8 -10Z"
    hind = "M-8 6 C-80 10 -230 40 -240 130 C-245 200 -140 230 -80 190 C-30 150 -10 60 -8 6Z"
    out = (f'<path d="{fore}" fill="{op_ora}" stroke="{BLK}" stroke-width="22" stroke-linejoin="round"/>'
           f'<path d="{hind}" fill="{ORAL}" stroke="{BLK}" stroke-width="22" stroke-linejoin="round"/>'
           f'<path d="M-30 -20 C-110 -80 -200 -140 -280 -160 M-40 -14 C-120 -40 -220 -60 -300 -110 M-30 20 C-80 60 -150 110 -190 160 M-24 30 C-50 90 -90 140 -110 190" '
           f'stroke="{BLK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHT}"/>' for x, y, r in ((-300, -150, 10), (-318, -122, 8), (-262, -192, 9), (-220, -206, 8), (-200, 170, 8), (-226, 140, 7))))
    return out


def bfly(bid, s=1.0):
    """A smiling monarch butterfly seen from the front, wings open, body on x 0 from y -120 to 150. Wing groups bid-wl / bid-wr (the engine
    scales them around the body: flapping, crumpled wings opening)."""
    body = (f'<ellipse cx="0" cy="40" rx="26" ry="120" fill="{BLK}" stroke="{NAVY}" stroke-width="6"/>'
            f'<circle cx="0" cy="-100" r="52" fill="{BLK}" stroke="{NAVY}" stroke-width="6"/>'
            f'<circle cx="-18" cy="-106" r="10" fill="{WHT}"/><circle cx="18" cy="-106" r="10" fill="{WHT}"/>'
            f'<circle cx="-16" cy="-104" r="5" fill="{INK}"/><circle cx="20" cy="-104" r="5" fill="{INK}"/>'
            f'<path d="M-18 -80 Q0 -66 18 -80" stroke="{WHT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M-14 -146 Q-40 -220 -80 -236 M14 -146 Q40 -220 80 -236" stroke="{BLK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-80" cy="-236" r="14" fill="{BLK}"/><circle cx="80" cy="-236" r="14" fill="{BLK}"/>')
    return (f'<g transform="scale({s})"><g id="{bid}-wl"><g>{wing()}</g></g><g id="{bid}-wr"><g transform="scale(-1 1)">{wing()}</g></g>{body}</g>')


def leafshape(L=1.0, col=LEAF, dark=LEAFD):
    """A long milkweed-like leaf along x, from x -450*L to 450*L, centred on y 0."""
    a = 450 * L
    return (f'<path d="M{-a:.0f} 0 C{-a * .6:.0f} -200 {a * .6:.0f} -200 {a:.0f} 0 C{a * .6:.0f} 200 {-a * .6:.0f} 200 {-a:.0f} 0Z" fill="{col}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{-a + 10:.0f} 0 L{a - 30:.0f} 0" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x:.0f} 0 L{x + 90 * L:.0f} {s * 100 * L:.0f}" stroke="{dark}" stroke-width="8" stroke-linecap="round"/>'
                      for x in (-a * .55, -a * .2, a * .15, a * .45) for s in (-1, 1)))


def eggshape(r=1.0):
    return (f'<ellipse cx="0" cy="{-34 * r:.0f}" rx="{25 * r:.0f}" ry="{34 * r:.0f}" fill="{EGG}" stroke="{NAVY}" stroke-width="{max(4, 7 * r):.0f}"/>'
            + "".join(f'<path d="M{x * r:.0f} {-62 * r:.0f} L{x * r:.0f} {-8 * r:.0f}" stroke="#e5d28f" stroke-width="{max(2, 4 * r):.0f}"/>' for x in (-12, 0, 12)))


def twig(x1, x2, y=0):
    return (f'<path d="M{x1} {y} L{x2} {y}" stroke="{TWIGD}" stroke-width="56" stroke-linecap="round"/>'
            f'<path d="M{x1} {y} L{x2} {y}" stroke="{TWIG}" stroke-width="38" stroke-linecap="round"/>'
            f'<path d="M{x1 + 80} {y} q30 -60 90 -70" stroke="{TWIGD}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{x1 + 190}" cy="{y - 80}" rx="60" ry="26" fill="{LEAF}" stroke="{NAVY}" stroke-width="8" transform="rotate(-20 {x1 + 190} {y - 80})"/>')


def chrys(cid, op=1):
    """The jade-green monarch chrysalis hanging from y -200 (its stalk) down to y 190, with a band of gold dots."""
    return (f'<g id="{cid}" opacity="{op}"><path d="M0 -200 L0 -170" stroke="{BLK}" stroke-width="14"/>'
            f'<path d="M0 -175 C-110 -170 -125 -20 -100 70 C-80 150 -30 195 0 195 C30 195 80 150 100 70 C125 -20 110 -170 0 -175Z" fill="{JADE}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-104 -40 Q0 -10 104 -40" stroke="{BLK}" stroke-width="10" fill="none"/>'
            + "".join(f'<circle cx="{x}" cy="{-40 + abs(x) * -.1 + 22:.0f}" r="10" fill="{GOLD}" stroke="{NAVY}" stroke-width="4"/>' for x in (-70, -35, 0, 35, 70))
            + f'<circle cx="-30" cy="120" r="9" fill="{GOLD}" stroke="{NAVY}" stroke-width="4"/><circle cx="30" cy="120" r="9" fill="{GOLD}" stroke="{NAVY}" stroke-width="4"/>'
            f'<path d="M-60 -120 Q-80 0 -50 120" stroke="#b8f0cc" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


# ================================================================== the hook: a caterpillar and a butterfly
def pair(pid):
    """Left (x -330): a caterpillar on a little leaf (-cat); middle: a cyan arrow (-arr); right (x 360, y -60): a monarch butterfly (-bf, wings
    -bf-wl / -bf-wr). Rings -g0 caterpillar, -g1 butterfly (opacity 0). About 1300 x 700."""
    return (f'<g id="{pid}">{at(-330, 120, leafshape(.5))}<g id="{pid}-cat">{at(-360, 110, cat(pid + "-c", .8))}</g>'
            f'<g id="{pid}-arr">{art.arrow(pid + "a", -40, 0, 110, 0, ACC)}</g>'
            f'<g id="{pid}-bf">{at(400, -20, bfly(pid + "-bf", .8))}</g>'
            f'{at(-330, 60, ring(pid + "-g0", 250))}{at(400, -40, ring(pid + "-g1", 300))}</g>')


# ================================================================== the life-cycle wheel
def cycle(pid):
    """Four stages around a wheel: top (0, -330) a tiny egg on a leaf, right (400, 0) a caterpillar, bottom (0, 330) the chrysalis, left
    (-400, 0) the butterfly; cyan arrows go round clockwise. Stage groups -s0..-s3, rings -g0..-g3 (opacity 0). About 1150 x 1000."""
    st = [at(0, -330, leafshape(.3) + at(30, -20, eggshape(1.6))),
          at(390, 30, cat(pid + "-c", .62), 1),
          at(0, 330, at(0, -150, twig(-150, 150)) + at(0, 40, chrys(pid + "-ch"), .62)),
          at(-400, 10, bfly(pid + "-bf", .5))]
    arrows = "".join(f'<g opacity=".95">{art.arrow(pid + f"a{k}", *xy, ACC)}</g>' for k, xy in enumerate(
        ((170, -300, 320, -170), (330, 180, 180, 300), (-170, 300, -320, 180), (-330, -170, -180, -300))))
    rings = "".join(at(x, y, ring(pid + f"-g{k}", 200)) for k, (x, y) in enumerate(((0, -340), (400, -20), (0, 300), (-400, 0))))
    return (f'<g id="{pid}">{arrows}' + "".join(f'<g id="{pid}-s{k}">{s}</g>' for k, s in enumerate(st)) + rings + '</g>')


# ================================================================== a tiny egg on a milkweed leaf, then the baby caterpillar
SHELL = f'<path d="M-26 0 L-22 -30 L-10 -18 L0 -36 L10 -18 L22 -30 L26 0Z" fill="{EGG}" stroke="{NAVY}" stroke-width="6"/>'


def leafegg(pid, zoom=1):
    """A big milkweed leaf (900 x 400) with a tiny egg on it at (150, -30) (-egg); ring -g0 around the egg (opacity 0); a round close-up of the
    egg at (-260, -330), r 170 (-zoom, opacity zoom) with a line to the egg; a baby caterpillar beside the egg (-baby, opacity 0); the empty
    eggshell (-shell, opacity 0: shown when the baby has hatched and eats it)."""
    z = (f'<g id="{pid}-zoom" opacity="{zoom}"><path d="M-160 -230 L120 -60" stroke="{NAVY}" stroke-width="10" stroke-dasharray="26 18"/>'
         f'<circle cx="-260" cy="-330" r="175" fill="{SILVER}" stroke="{NAVY}" stroke-width="14"/>{at(-260, -270, eggshape(2.6))}</g>')
    return (f'<g id="{pid}">{leafshape(1)}<g id="{pid}-egg">{at(150, -30, eggshape(1.0))}</g>'
            f'<g id="{pid}-shell" opacity="0">{at(150, -20, SHELL)}</g>'
            f'<g id="{pid}-baby" opacity="0">{at(250, -20, cat(pid + "-b", .45))}</g>{z}{at(170, -60, ring(pid + "-g0", 90, w=12))}</g>')


# ================================================================== a caterpillar munching a leaf
def munch(pid):
    """A leaf (x -450..450) whose right tip has three round pieces (-l0..-l2: the engine fades them, the caterpillar has eaten them); the
    caterpillar on the leaf (-cat, its tail at x -330: the engine scales it from the tail, it grows; head -cat-c-h munches); ring -g0 (opacity 0)."""
    pieces = "".join(f'<g id="{pid}-l{k}"><circle cx="{x}" cy="{y}" r="{r}" fill="{LEAF}" stroke="{NAVY}" stroke-width="10"/></g>'
                     for k, (x, y, r) in enumerate(((330, -50, 80), (400, 20, 70), (320, 70, 70))))
    return (f'<g id="{pid}">{at(0, 0, leafshape(.85))}{pieces}<g id="{pid}-cat"><g transform="translate(-330 -40)">{at(170, 0, cat(pid + "-c", .9))}</g></g>'
            f'{at(-40, -80, ring(pid + "-g0", 260))}</g>')


# ================================================================== the caterpillar sheds its skin
def molt(pid, skins=0):
    """A twig along y 60 (x -480..480); the caterpillar on it (-cat, head right; the engine slides it right); behind it the old skin it has
    wriggled out of (-skin, opacity skins: a pale crumpled skin); five counting dots above (-n0..-n4, opacity 0, x -300..300, y -330);
    ring -g0 around the old skin (opacity 0)."""
    skin = (f'<path d="M-400 40 C-390 -10 -330 -30 -300 -20 C-280 -40 -240 -40 -220 -20 C-200 -36 -170 -30 -160 0 C-150 30 -200 46 -260 44 C-320 50 -380 56 -400 40Z" '
            f'fill="{SKIN}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-370 20 q20 -20 40 0 M-310 14 q20 -20 40 0 M-250 12 q20 -20 40 0" stroke="#b8a46a" stroke-width="7" fill="none"/>')
    dots = "".join(f'<g id="{pid}-n{k}" opacity="0"><circle cx="{-300 + k * 150}" cy="-330" r="52" fill="{ACC}" stroke="{NAVY}" stroke-width="10"/>'
                   f'<text x="{-300 + k * 150}" y="-308" font-family="Baloo 2, Arial Rounded MT Bold, sans-serif" font-weight="800" font-size="64" text-anchor="middle" fill="{NAVY}">{k + 1}</text></g>'
                   for k in range(5))
    return (f'<g id="{pid}">{twig(-480, 480, 60)}<g id="{pid}-skin" opacity="{skins}">{skin}</g>'
            f'<g id="{pid}-cat">{at(20, 40, cat(pid + "-c", 1.0))}</g>{dots}{at(-280, 10, ring(pid + "-g0", 160))}</g>')


# ================================================================== hanging in a J, then the chrysalis
def hang(pid, stage=0):
    """A twig at y -360 (x -380..380); stage 0: the caterpillar hangs head down in a J from it (-j); stage 1: the jade chrysalis (-chr).
    Both are drawn; opacity follows stage (the engine fades one into the other). -win: a round window in the chrysalis showing the butterfly
    taking shape inside (opacity 0); -sp: four sparkles (opacity 0); ring -g0 (opacity 0). About 800 x 800."""
    j = (f'<path d="M0 -340 L0 -300" stroke="{BLK}" stroke-width="14"/>'
         f'{at(0, -200, cat(pid + "-c", .72), 1, 90)}'
         f'<path d="M-50 160 C-60 240 40 270 70 200" stroke="{NAVY}" stroke-width="0" fill="none"/>')
    win = (f'<g id="{pid}-win" opacity="0"><circle cx="0" cy="40" r="95" fill="#e9fff1" stroke="{NAVY}" stroke-width="10"/>'
           f'{at(0, 40, bfly(pid + "-wb", .26))}</g>')
    sp = "".join(f'<g transform="translate({x} {y})"><path d="M0 -34 L9 -9 L34 0 L9 9 L0 34 L-9 9 L-34 0 L-9 -9Z" fill="{GOLD}" stroke="{NAVY}" stroke-width="6"/></g>'
                 for x, y in ((-230, -120), (230, -60), (-210, 200), (220, 230)))
    return (f'<g id="{pid}">{twig(-230, 230, -360)}<g id="{pid}-j" opacity="{1 - stage}">{j}</g>'
            f'<g id="{pid}-chr" opacity="{stage}">{at(0, -140, chrys(pid + "-ch"), 1.05)}{at(0, -140, win, 1.05)}</g>'
            f'<g id="{pid}-sp" opacity="0">{sp}</g>{at(0, 0, ring(pid + "-g0", 270))}</g>')


# ================================================================== out of the chrysalis: wet, crumpled wings open and dry
def emerge(pid):
    """A twig at y -380; the empty, see-through chrysalis shell hanging from it (x -250); the butterfly beside it (x 140, y 60), wings -bf-wl /
    -bf-wr (the engine starts them small and crumpled and opens them); water drops on the wings (-d, opacity 1: the engine fades them, the wings
    dry); ring -g0 (opacity 0). About 1100 x 900."""
    shell = (f'<g opacity=".55"><path d="M0 -175 C-110 -170 -125 -20 -100 70 C-80 150 -30 195 0 195 C30 195 80 150 100 70 C125 -20 110 -170 0 -175Z" fill="#e9fff1" stroke="{NAVY}" stroke-width="10"/>'
             f'<path d="M-60 150 L-30 110 L0 160 L30 110 L60 150" stroke="{NAVY}" stroke-width="8" fill="none"/></g><path d="M0 -200 L0 -170" stroke="{BLK}" stroke-width="14"/>')
    drops = "".join(f'<path transform="translate({x} {y})" d="M0 -28 C14 -8 22 4 22 14 C22 28 12 36 0 36 C-12 36 -22 28 -22 14 C-22 4 -14 -8 0 -28Z" fill="{DROP}" stroke="{NAVY}" stroke-width="6"/>'
                    for x, y in ((-170, -80), (-110, 70), (190, -110), (140, 80), (-230, 10), (240, 10)))
    return (f'<g id="{pid}">{twig(-480, 480, -380)}{at(-300, -180, shell, .9)}'
            f'<g transform="translate(160 40)">{bfly(pid + "-bf", .9)}<g id="{pid}-d">{drops}</g></g>{at(160, 10, ring(pid + "-g0", 330))}</g>')


# ================================================================== a butterfly drinks from a flower
def sip(pid, straight=0):
    """A big pink flower (centre (0, 260), petals r about 260) on a stem; the butterfly above it (centre (0, -220)); its long tube coiled under
    its head (-coil, opacity 1 - straight) or straight down into the flower (-tube, opacity straight); a yellow nectar drop in the flower (-nec);
    ring -g0 around the tube (opacity 0). About 900 x 1000."""
    petals = "".join(f'<ellipse cx="{150 * math.cos(a):.0f}" cy="{260 + 80 * math.sin(a):.0f}" rx="150" ry="80" fill="{PINK}" stroke="{NAVY}" stroke-width="10" '
                     f'transform="rotate({math.degrees(a):.0f} {150 * math.cos(a):.0f} {260 + 80 * math.sin(a):.0f})"/>' for a in [k * math.pi / 3 for k in range(6)])
    flower = (f'<path d="M0 340 L0 600" stroke="{LEAFD}" stroke-width="40" stroke-linecap="round"/>{petals}'
              f'<ellipse cx="0" cy="260" rx="90" ry="60" fill="{MAG}" stroke="{NAVY}" stroke-width="10"/>'
              f'<g id="{pid}-nec"><ellipse cx="0" cy="250" rx="34" ry="22" fill="{NECT}" stroke="{NAVY}" stroke-width="6"/></g>')
    hb = -237
    def line(d, op, gid): return (f'<g id="{gid}" opacity="{op}"><path d="{d}" stroke="{WHT}" stroke-width="24" fill="none" stroke-linecap="round"/>'
                                  f'<path d="{d}" stroke="{BLK}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    coil = line(f"M0 {hb} C0 {hb + 50} 80 {hb + 50} 80 {hb + 100} C80 {hb + 150} 20 {hb + 150} 20 {hb + 115} C20 {hb + 88} 52 {hb + 88} 52 {hb + 108}", 1 - straight, pid + "-coil")
    tube = line(f"M0 {hb} C10 {hb + 120} -10 120 0 240", straight, pid + "-tube")
    return (f'<g id="{pid}">{flower}{tube}<g transform="translate(0 -200)">{bfly(pid + "-bf", .78)}</g>'
            f'{coil}{at(0, 20, ring(pid + "-g0", 190))}</g>')


# ================================================================== a butterfly lays eggs on a milkweed leaf
def lay(pid):
    """A milkweed leaf (x -450..450, y 160); the butterfly standing above it (x -120, y -150, wings -bf-wl / -bf-wr); three tiny eggs on the leaf
    (-e0..-e2, opacity 0: the engine shows them one by one); a cyan loop arrow at the right (-arr, opacity 0: it all starts again);
    ring -g0 around the eggs (opacity 0)."""
    eggs = "".join(f'<g id="{pid}-e{k}" opacity="0">{at(x, 140, eggshape(1.2))}</g>' for k, x in enumerate((100, 190, 280)))
    loop = (f'<g id="{pid}-arr" opacity="0"><path d="M340 -330 A150 150 0 1 1 290 -40" stroke="{NAVY}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M340 -330 A150 150 0 1 1 290 -40" stroke="{ACC}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M250 -70 L330 -10 L330 -100Z" fill="{ACC}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/></g>')
    return (f'<g id="{pid}">{at(0, 160, leafshape(1))}<g transform="translate(-160 -150)">{bfly(pid + "-bf", .8)}</g>{eggs}{loop}'
            f'{at(190, 110, ring(pid + "-g0", 160))}</g>')
