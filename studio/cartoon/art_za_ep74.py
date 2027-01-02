"""Pictures for za_ep74 "Who Is Weaving a Basket in the Tree?" (Savanna week, Dec 22 2026). New places and props only: no character, place or
older prop is drawn differently (Tumble is art2's "tumble", Mama art2's "elephant", the savanna art2's "savanna").

The weaver bird is drawn from what was read on Dec 22 2026 (quotes in episodes/za_ep74.py): the male builder is bright yellow with a black head
(LA Zoo: "black heads, bright yellow bodies"; Drayton Manor: "A bright yellow bird"); the nest is a ball of woven grass that hangs from a tree
branch with its entrance at the bottom (LA Zoo, Marwell: "a spout-like entrance at the bottom"). The stout seed-eater's beak, the eye, the wing
and tail colours are cartoon parts from general knowledge of the bird, not read today.

Places (actors stand at y 920-940 like every place; every sky runs to y 1100):
  "thorntree"      the sunny savanna with one great flat-topped thorn tree (acacia) on the right; its crown is high (y about -70 to 240,
                   x 1000-2200). A nest prop hangs from its own thin branch, anchored at the crown's left edge (about 1150, 190).
  "thorntree_eve"  the same, in warm evening light.
  "thorntop"       up in the tree, close: blue sky, the crown's leaves along the top, thorns; for close-ups of the nest at scale 2.
Props (props are drawn IN FRONT of the actors):
  nest(p, full)    a thin thorny branch from its anchor (its right end, where it leaves the crown) to the left, and a ball of woven green grass
                   hanging from it, its door at the bottom of a short spout. -twig (the branch with the nest: rotate about 0 0 to bounce; a thicker piece reaches 300 to the right, into the crown);
                   -ball (the woven ball: scale it to make it grow, origin -300 30); -strand (a fresh bright strand, hidden); -door (a ring
                   round the door, hidden). The ball's middle is at (-300, 120), its door at (-318, 262). full=False: only the first ring
                   of grass knotted round the branch.
  weaver(p, up)    the yellow weaver bird, facing right, about 230 long, anchored at its feet; up=True: hanging upside down from its feet; flip=True: facing left.
                   -body (the whole bird but the feet), -wing (flap: rotate about -10 -70), -head (nod: rotate about 30 -80), -carry (a grass
                   blade in its beak, hidden), -sing (three little notes above it, hidden).
  blade(p)         one long blade of green grass, about 260 long, anchored at its middle.
  heap(p)          Tumble's grass on the ground, about 420 wide: -pile (a neat pile), -roll (rolled up into a bundle, hidden), -mess (fallen
                   apart, flat and scattered, hidden). Anchored at its bottom middle.
  bed(p)           the woven grass bed: an oval mat, over and under, with four knots (-k0..-k3); about 560 wide, anchored at its bottom middle.
  weaver_thumb(p)  for the thumbnail: the weaver hanging upside down under a big woven nest.
"""
import art, art2
import art_za_ep21 as A21
from art import INK

YEL, YEL_D, OLIVE, MASK = "#ffd21f", "#e8b40c", "#b89a16", "#2b2620"
G1, G2, G3 = "#9cc94a", "#7fae3a", "#c4e07a"          # grass greens: body, dark, light


# ------------------------------------------------------------------ places
def bg_thorntree(p):
    far, mid, near = art2.bg_savanna(p)
    return far, mid + A21._big_acacia(1640, 940, 1.3), near


def bg_thorntree_eve(p):
    far, mid, near = bg_thorntree(p)
    far = far.replace("#8fd6ff", "#ff9f6e").replace("#fff2c9", "#ffe3a8").replace('cx="1500" cy="220"', 'cx="380" cy="600"')
    sw = {"#6f9a4a": "#5f8a48", "#57803a": "#4c7238", "#86b25a": "#74a056", "#e0bf5c": "#d8ae58", "#e6cd72": "#dcb466", "#d9c877": "#cfae6c"}
    for a, b in sw.items(): mid = mid.replace(a, b); near = near.replace(a, b); far = far.replace(a, b)
    return far, mid, near


def bg_thorntop(p):
    far = art._sky(p, "#7fd0ff", "#e4f6ff", -900, 2100) + art._cloud(p + "c1", 520, 620, 1.2) + art._cloud(p + "c2", 1500, 760, .9)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                     ((300, -40, 520, 170, "#57803a"), (1200, -70, 640, 190, "#6f9a4a"), (2000, -30, 520, 190, "#57803a"),
                      (760, 40, 300, 110, "#6f9a4a"), (1700, 60, 360, 120, "#86b25a"), (-160, 60, 300, 120, "#6f9a4a")))
    thorns = "".join(f'<path d="M{x} {y} l{d * 26} -34 l{d * 8} 30Z" fill="#e9dcc0" stroke="#8a6238" stroke-width="3"/>' for x, y, d in ((420, 160, 1), (980, 150, -1), (1560, 170, 1), (1880, 150, -1)))
    mid = leaves + '<path d="M-500 150 C200 120 900 160 1600 140 S2200 150 2420 160 L2420 200 C1800 190 1000 200 -500 196Z" fill="#8a6238"/>' + thorns
    return far, mid, ""


art.BG.update({"thorntree": bg_thorntree, "thorntree_eve": bg_thorntree_eve, "thorntop": bg_thorntop})
art.PLACE.update({"thorntree": "the tall thorn tree", "thorntree_eve": "the thorn tree in the evening", "thorntop": "up in the thorn tree"})


# ------------------------------------------------------------------ the nest
def _weave(cx, cy, rx, ry):
    """over-and-under strands across a woven ball"""
    out = []
    for k in range(-3, 4):
        x = cx + k * rx / 4
        out.append(f'<path d="M{x - 20} {cy - ry + 14} C{x + 30} {cy - ry / 2} {x - 30} {cy + ry / 2} {x + 18} {cy + ry - 12}" stroke="{G2}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    for k in range(-2, 3):
        y = cy + k * ry / 3.2
        out.append(f'<path d="M{cx - rx + 16} {y} C{cx - rx / 3} {y - 18} {cx + rx / 3} {y + 18} {cx + rx - 16} {y - 4}" stroke="{G3}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def nest(p, full=True):
    twig = ('<path d="M300 -50 C200 -40 90 -20 0 0" stroke="#8a6238" stroke-width="20" fill="none" stroke-linecap="round"/>'
            '<path d="M0 0 C-120 6 -260 20 -400 44" stroke="#8a6238" stroke-width="16" fill="none" stroke-linecap="round"/>'
            '<path d="M-400 44 l-40 10" stroke="#8a6238" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {y} l{d * 22} {-26 if d > 0 else 26} l6 2Z" fill="#e9dcc0" stroke="#8a6238" stroke-width="3"/>' for x, y, d in ((-90, 4, 1), (-190, 12, -1), (-370, 38, 1)))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="11" fill="#6f9a4a" transform="rotate({r} {x} {y})"/>' for x, y, r in ((-130, -8, -20), (-230, 2, 25), (-430, 40, -15))))
    if full:
        ball = (f'<path d="M-318 196 C-330 230 -336 250 -340 262 L-296 262 C-296 246 -292 226 -284 196Z" fill="{G1}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path d="M-330 214 L-296 230 M-336 240 L-296 248" stroke="{G2}" stroke-width="6" fill="none"/>'
                f'<ellipse cx="-300" cy="120" rx="104" ry="96" fill="{G1}" stroke="{INK}" stroke-width="8"/>'
                + _weave(-300, 120, 104, 96)
                + f'<path d="M-330 30 C-322 18 -284 16 -270 30" stroke="{G2}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                + f'<ellipse cx="-318" cy="262" rx="26" ry="10" fill="#3d4a1e" stroke="{INK}" stroke-width="5"/>')
    else:
        ball = (f'<ellipse cx="-300" cy="70" rx="70" ry="44" fill="none" stroke="{G1}" stroke-width="16"/>'
                f'<ellipse cx="-300" cy="70" rx="70" ry="44" fill="none" stroke="{G2}" stroke-width="5" stroke-dasharray="18 14"/>')
    strand = f'<path id="{p}-strand" opacity="0" d="M-392 90 C-340 70 -270 150 -206 110" stroke="#e6f7a8" stroke-width="11" fill="none" stroke-linecap="round"/>'
    door = f'<ellipse id="{p}-door" opacity="0" cx="-318" cy="262" rx="52" ry="26" fill="none" stroke="#ffffff" stroke-width="8"/>'
    return f'<g id="{p}"><g id="{p}-twig">{twig}<g id="{p}-ball">{ball}{strand}</g>{door}</g></g>'


# ------------------------------------------------------------------ the weaver bird
def _bird(p, lw=6, carry=False):
    wing = (f'<g id="{p}-wing"><path d="M-70 -78 C-40 -112 22 -110 34 -70 C10 -50 -40 -44 -78 -56Z" fill="{OLIVE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
            f'<path d="M-50 -66 L-4 -80 M-56 -58 L-8 -64" stroke="#7a6610" stroke-width="5" stroke-linecap="round"/></g>')
    head = (f'<g id="{p}-head"><circle cx="40" cy="-96" r="40" fill="{YEL}" stroke="{INK}" stroke-width="{lw}"/>'
            f'<path d="M30 -128 C58 -132 82 -112 80 -86 C78 -66 54 -58 34 -66 C30 -86 26 -110 30 -128Z" fill="{MASK}"/>'
            f'<circle cx="52" cy="-100" r="10" fill="#e86a2a"/><circle cx="52" cy="-100" r="5" fill="#1a1a1a"/><circle cx="49" cy="-104" r="2.6" fill="#fff"/>'
            f'<path d="M76 -104 L114 -92 L76 -78Z" fill="#4a4540" stroke="{INK}" stroke-width="{lw - 1}" stroke-linejoin="round"/>'
            f'<g id="{p}-carry" opacity="{1 if carry else 0}"><path d="M110 -90 C90 -60 40 -40 -30 -36 C-70 -34 -110 -46 -140 -60" stroke="{G1}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M110 -90 C90 -60 40 -40 -30 -36" stroke="{G2}" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')
    body = (f'<path d="M-62 -70 L-118 -90 L-112 -64 L-60 -52Z" fill="{OLIVE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
            f'<ellipse cx="-6" cy="-62" rx="66" ry="46" fill="{YEL}" stroke="{INK}" stroke-width="{lw}"/>'
            f'<ellipse cx="4" cy="-46" rx="44" ry="24" fill="#ffe67a"/>')
    notes = (f'<g id="{p}-sing" opacity="0">' + "".join(
        f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="13" ry="10" fill="{c}" transform="rotate(-20)"/><path d="M11 0 L11 -46 C26 -40 30 -28 24 -18" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
        for x, y, s, c in ((96, -150, 1.0, "#ff5f8f"), (140, -196, 1.2, "#2f9be0"), (90, -236, .9, "#ff8c2a"))) + '</g>')
    feet = '<path d="M-14 -20 L-18 0 M10 -20 L12 0 M-30 0 L-4 0 M0 0 L24 0" stroke="#c07a3a" stroke-width="6" stroke-linecap="round"/>'
    return f'{feet}<g id="{p}-body">{body}{wing}{head}{notes}</g>'


def weaver(p, up=False, carry=False, flip=False):
    inner = _bird(p, carry=carry)
    if flip: inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return f'<g id="{p}">' + (f'<g transform="rotate(180)">{inner}</g>' if up else inner) + '</g>'


# ------------------------------------------------------------------ grass
def _blade(x, y, s=1.0, rot=0, col=G1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-130 10 C-60 -14 40 -16 130 -6 C40 -2 -60 6 -130 14Z" fill="{col}" stroke="{G2}" stroke-width="3" stroke-linejoin="round"/></g>')


def blade(p):
    return f'<g id="{p}">{_blade(0, 0, 1.0, 0)}</g>'


def heap(p):
    pile = "".join(_blade(x, y, 1.0, r, c) for x, y, r, c in ((-80, -20, -6, G1), (70, -24, 8, G3), (0, -44, 2, G1), (-40, -62, -10, G3), (50, -70, 6, G1), (0, -88, -3, G1)))
    roll = (f'<ellipse cx="0" cy="-70" rx="150" ry="62" fill="{G1}" stroke="{G2}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} -128 C{x + 30} -90 {x - 30} -50 {x + 10} -12" stroke="{G2}" stroke-width="6" fill="none"/>' for x in (-90, -40, 10, 60, 110)))
    mess = "".join(_blade(x, y, s, r, c) for x, y, s, r, c in ((-170, -8, .9, -18, G1), (-60, -6, 1.0, 12, G3), (80, -10, .9, -8, G1), (180, -6, .8, 22, G3),
                                                         (-120, -22, .8, 30, G1), (40, -26, .9, -26, G1), (140, -20, .7, 40, G3), (-10, -14, 1.0, 4, G1)))
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="230" ry="16" fill="#cba94a" opacity=".6"/>'
            f'<g id="{p}-pile">{pile}</g><g id="{p}-roll" opacity="0">{roll}</g><g id="{p}-mess" opacity="0">{mess}</g></g>')


def bed(p):
    mat = (f'<ellipse cx="0" cy="-60" rx="280" ry="70" fill="{G1}" stroke="{INK}" stroke-width="8"/>'
           f'<ellipse cx="0" cy="-66" rx="236" ry="50" fill="{G3}" opacity=".5"/>')
    over = "".join(f'<path d="M{x} -124 C{x + 16} -96 {x - 16} -30 {x} -4" stroke="{G2}" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="26 18"/>' for x in range(-220, 240, 44))
    under = "".join(f'<path d="M-250 {y} C-100 {y - 10} 100 {y + 10} 250 {y}" stroke="#d8ef9a" stroke-width="9" fill="none" stroke-linecap="round" stroke-dasharray="20 24" stroke-dashoffset="22"/>' for y in (-92, -60, -28))
    knots = "".join(f'<g id="{p}-k{k}"><circle cx="{x}" cy="{y}" r="16" fill="{G2}" stroke="{INK}" stroke-width="5"/><path d="M{x - 8} {y + 4} l-16 22 M{x + 8} {y + 4} l16 22" stroke="{G2}" stroke-width="7" stroke-linecap="round"/></g>'
                    for k, (x, y) in enumerate(((-262, -64), (-90, -126), (90, -126), (262, -64))))
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="300" ry="18" fill="#cba94a" opacity=".6"/>{mat}{over}{under}{knots}</g>'


# ------------------------------------------------------------------ thumbnail
def weaver_thumb(p):
    n = nest(p + "n").replace('stroke-width="8"', 'stroke-width="11"')
    b = weaver(p + "b", up=True)
    return (f'<g id="{p}"><g transform="translate(300 -230)">{n}</g>'
            f'<g transform="translate(40 -10) rotate(-6) scale(1.3)">{b}</g></g>')
