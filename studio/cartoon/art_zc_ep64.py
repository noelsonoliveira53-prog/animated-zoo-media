"""Pictures for zc_ep64 "Why Does a Seahorse Dad Carry the Babies?" (Ocean week, Dec 24 2026). New props only: no character, place or older prop
is drawn differently. The seahorse, the babies, the seagrass meadow (seagrass, seagrass_eve), the seagrass board and the fish card are
art_za_ep43's; the little shrimps are art_zc_ep59's; the card frame is art_za_ep49's.

Read on Dec 24 2026 (quotes in episodes/zc_ep64.py): the mom puts her eggs into the dad's pouch on his front [NG, NGK, IFAW, EBSCO]; a seahorse
grips seagrass with its tail so the water does not sweep it away [IFAW, NG, NGK]; its tube-shaped snout sucks up tiny food like a vacuum [NGK,
NG]; a baby seahorse is about the size of a jelly bean [NGK]. The mom's pink colour is a cartoon choice (only so she is told apart from the dad),
not read at a source.

Props (drawn IN FRONT of the actors):
  krill(p)      six teeny shrimps -k0..-k5 (about 420 x 200, anchored at the middle), each its own part so it can drift or vanish.
  slurp(p)      three suction arcs -l0..-l2, opening to the right, the tip at (0, 0): put it at the seahorse's snout.
  push(p)       three white "whoosh" lines -c0..-c2 (the water pushing to the right), about 700 x 260, anchored at the middle; hidden parts.
  eggboard(p)   a picture card: a pink mom seahorse (left, facing right) and the orange dad (right, facing left); six eggs -e0..-e5 drawn in the
                dad's pouch, hidden (tween them in from x -470, the mom's tummy); -mom, -dad to bob; -pouch the dad's pouch.
  snoutboard(p) a picture card: a big seahorse head and its tube snout, a stream of teeny shrimps -k0..-k5 going into it, arcs -l0..-l2.
  beanboard(p)  a picture card: a pink jelly bean (-bean) beside a baby seahorse (-bab) of the same size, on a sandy floor.
"""
import art_za_ep43 as A43
import art_zc_ep59 as C59
import art_za_ep49 as A49

INK = "#5b3626"
MOM = {A43.SH_FILL: "#ff9ecb", A43.SH_DARK: "#e56fa6", A43.SH_BELLY: "#ffd6ea", "#ffd27a": "#ffc4e1"}


def _mom(p, k=1.0):
    s = A43._seahorse(p, k, pid=False, blink=False)
    for a, b in MOM.items(): s = s.replace(a, b)
    return s.replace('rx="54" ry="72"', 'rx="34" ry="58"')        # a flatter tummy: no pouch


def krill(p):
    pts = ((-170, -50), (-60, 40), (40, -70), (150, 30), (-120, 80), (90, 90))
    return f'<g id="{p}">' + "".join(f'<g id="{p}-k{k}">{C59._shrimp(x, y, .34)}</g>' for k, (x, y) in enumerate(pts)) + '</g>'


def slurp(p):
    return f'<g id="{p}">' + "".join(f'<path id="{p}-l{k}" d="M{-40 - 46 * k} -{34 + 14 * k} Q{-14 - 46 * k} 0 {-40 - 46 * k} {34 + 14 * k}" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0"/>'
                                     for k in range(3)) + '</g>'


def push(p):
    L = ""
    for k, (y, w) in enumerate(((-90, 560), (0, 700), (90, 520))):
        L += (f'<g id="{p}-c{k}" opacity="0"><path d="M{-w / 2} {y} q{w / 4} -30 {w / 2} 0 t{w / 2 - 60} 0" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'
              f'<path d="M{w / 2 - 90} {y - 30} L{w / 2 - 30} {y} L{w / 2 - 90} {y + 30}" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{p}">{L}</g>'


def _sea(): return ('<rect x="-520" y="-330" width="1040" height="700" fill="#9fe3ee"/><rect x="-520" y="-330" width="1040" height="220" fill="#c6f1f4"/>'
                    '<path d="M-520 230 Q-260 200 0 226 T520 220 L520 360 L-520 360Z" fill="#f4e2ae"/>')


def eggboard(p, shown=False):
    mom = f'<g id="{p}-mom"><g transform="translate(-250 10) scale(-.62 .62)">{_mom(p + "m")}</g></g>'
    px, py = 250, 10            # the dad's tummy middle; his pouch is at (-48, 26) of it, scaled .62
    eggs = "".join(f'<g id="{p}-e{k}" opacity="{1 if shown else 0}"><circle cx="{px - 48 * .62 + dx:.0f}" cy="{py + 26 * .62 + dy:.0f}" r="15" fill="#ffd34d" stroke="#d98a1a" stroke-width="5"/>'
                   f'<circle cx="{px - 48 * .62 + dx - 4:.0f}" cy="{py + 26 * .62 + dy - 5:.0f}" r="4" fill="#fff6c8"/></g>'
                   for k, (dx, dy) in enumerate(((-14, -20), (14, -14), (-18, 10), (12, 14), (-4, 36), (20, 38))))
    dad = f'<g id="{p}-dad"><g transform="translate(250 10) scale(.62)">{A43._seahorse(p + "d", 1.0, pid=False, blink=False)}</g></g>'
    return A49._card(p, _sea() + mom + dad + eggs)


def snoutboard(p):
    head = f'<g id="{p}-hs"><g transform="translate(260 120) scale(1.25)">{A43._seahorse(p + "h", 1.0, pid=False, blink=False)}</g></g>'
    # the snout tip of _seahorse is at (-160, -153): at scale 1.25 from (260, 120) that is (60, -71)
    tip = (60, -71)
    food = "".join(f'<g id="{p}-k{k}">{C59._shrimp(tip[0] - 120 - 80 * k, tip[1] + (18 if k % 2 else -18), .36)}</g>' for k in range(6))
    arcs = "".join(f'<path id="{p}-l{k}" d="M{tip[0] - 50 - 44 * k} {tip[1] - 34 - 12 * k} Q{tip[0] - 24 - 44 * k} {tip[1]} {tip[0] - 50 - 44 * k} {tip[1] + 34 + 12 * k}" '
                   f'stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity="0"/>' for k in range(3))
    return A49._card(p, _sea() + head + food + arcs)


def beanboard(p):
    bean = (f'<g id="{p}-bean"><g transform="translate(-220 40) rotate(-18)"><path d="M-70 -110 C-10 -150 90 -120 96 -30 C100 40 40 50 40 100 C40 150 -70 150 -92 70 C-112 -10 -120 -80 -70 -110Z" '
            f'fill="#ff7eb6" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><path d="M-60 -80 Q-20 -104 20 -96" stroke="#ffd0e6" stroke-width="16" fill="none" stroke-linecap="round"/></g></g>')
    bab = f'<g id="{p}-bab"><g transform="translate(230 40) scale(.5)">{A43._seahorse(p + "b", 1.0, pid=False, blink=False)}</g></g>'
    return A49._card(p, _sea() + bean + bab)


def fishcard(p):
    """art_za_ep43's fish card drawn again with each animal inside its own wrapper (-sh, -fi), so a tween on y does not replace the
    drawing's own translate and scale (GSAP writes the transform of the element it moves)."""
    import art_za_ep12 as A12
    fish = A12.fish(p + "-f", A12.ZIPC)
    lab = lambda x: f'<text x="{x}" y="350" text-anchor="middle" font-family="Baloo, sans-serif" font-weight="800" font-size="96" fill="#2f5f9e">FISH</text>'
    return (f'<g id="{p}"><g id="{p}-sh"><g transform="translate(-300 60) scale(.62)">{A43._seahorse(p + "c", 1.0, pid=False, blink=False)}</g></g>'
            f'<g id="{p}-fi"><g transform="translate(320 80) scale(.62)">{fish}</g></g>{lab(-300)}{lab(320)}</g>')
