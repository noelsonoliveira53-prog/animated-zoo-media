"""Pictures for za_ep26 "Can Mango Find the Sweetest Fruit?" (Dec 2 2026). New places and props only: no character, place or older prop is
drawn differently (Mango is art2's monkey, standing or hanging by her tail; Tumble is art2's calf; Milo is art.py's).

Places (every sky runs to y 1100 or further):
  "canopy_green"  the treetops (art2.bg_canopy) with a tree full of GREEN fruit above the branch (y about 420): not ready yet.
  "jungle_picnic" the green jungle (art2.bg_jungle) with more sky above (for tall views) and a red picnic blanket on the grass. Actors stand at y 930.
Props:
  hangfruit(p)    one golden fruit (art2.fruit) at the end of a long thin stem; (0, 0) is where the stem leaves the branch, the fruit's middle is at
                  (0, STEM + 110 * FS) below it.
  stem(p)         the long thin stem alone (left behind on the branch when the fruit is picked).
  greenfruit(p)   one green fruit (zc_ep06's green_fruit).
  goldfruit(p)    one golden fruit (art2.fruit).
  halves(p)       a golden fruit cut in three pieces on a big leaf, for the picnic.
  piece(p)        one piece of fruit (for a hand).
  colourboard(p)  the picture-board drawing: a green fruit with a little "not yet" clock and a golden fruit with a sparkle.
  fruitpile(p)    the picture-board drawing: a heap of golden fruit.
"""
import art, art2
import art_zc_ep06 as A6
from art import INK

STEM = 200          # the stem's length below the branch
FS = .62            # the hanging fruit's size


def bg_canopy_green(p):
    far, mid, near = art2.bg_canopy(p)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                     ((420, -40, 460, 170, "#3f9e5c"), (1500, -20, 520, 180, "#4fb56c"), (960, -130, 620, 150, "#3f9e5c"), (-260, 60, 300, 160, "#4fb56c"), (2200, 40, 320, 170, "#3f9e5c")))
    spots = ((150, 196), (330, 150), (560, 176), (760, 120), (1180, 170), (1640, 186), (1820, 150), (1480, 130), (2050, 230), (-120, 250), (-330, 230), (2260, 250))
    fruit = "".join(A6._small_fruit(f"{p}gf{k}", x, y, .34, True) for k, (x, y) in enumerate(spots))
    return '<rect x="-500" y="-1900" width="2920" height="1010" fill="#9fe0ff"/>' + far, mid + leaves + fruit, near


def bg_jungle_picnic(p):
    far, mid, near = art2.bg_jungle(p)
    blanket = ('<g transform="translate(980 1000) scale(1.25 .9)"><path d="M-420 -70 L400 -80 L470 90 L-470 100Z" fill="#ff6f6f" stroke="#a83a3a" stroke-width="9" stroke-linejoin="round"/>'
               + "".join(f'<path d="M{-420 + k * 164} {-70 - k * 2} L{-470 + k * 188} {100 - k * 2}" stroke="#fff" stroke-width="22" opacity=".85"/>' for k in range(1, 5))
               + '<path d="M-444 -4 L436 -10" stroke="#fff" stroke-width="22" opacity=".85"/></g>')
    return '<rect x="-500" y="-1900" width="2920" height="1010" fill="#bff0d4"/>' + far, mid, near + blanket


art.BG.update({"canopy_green": bg_canopy_green, "jungle_picnic": bg_jungle_picnic, "canopy_hang": art2.bg_canopy})     # canopy_hang: the canopy itself, a second stage (Mango hanging by her tail)
art.PLACE.update({"canopy_green": "the green fruit tree", "jungle_picnic": "the picnic in the jungle", "canopy_hang": "the treetops (hanging)"})


def stem(p):
    return (f'<g id="{p}"><path d="M0 0 C-14 {STEM * .3:.0f} 14 {STEM * .7:.0f} 0 {STEM}" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 0 C-14 {STEM * .3:.0f} 14 {STEM * .7:.0f} 0 {STEM}" stroke="#6a8a3a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def hangfruit(p):
    return (f'<g id="{p}">{stem(p + "s")}<g id="{p}-f"><g transform="translate(0 {STEM + 132 * FS - 10:.0f}) scale({FS})">{art2.fruit(p + "fr")}</g></g></g>')


def greenfruit(p): return A6.green_fruit(p)


def goldfruit(p): return art2.fruit(p)


def _piece(x, y, r, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-60 20 A70 70 0 0 1 60 20 Z" fill="#ffb81f" stroke="#a8640a" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-46 16 A54 54 0 0 1 46 16 Z" fill="#ffe9a8"/><ellipse cx="0" cy="2" rx="9" ry="13" fill="#8a5a2c"/></g>')


def piece(p): return f'<g id="{p}">' + _piece(0, 0, 0) + '</g>'


def halves(p):
    leaf = (f'<path d="M-230 10 C-120 -70 120 -70 230 10 C120 80 -120 80 -230 10Z" fill="#6fae4a" stroke="#3f7a2c" stroke-width="8"/>'
            f'<path d="M-210 10 L210 10" stroke="#3f7a2c" stroke-width="6" opacity=".7"/>')
    return (f'<g id="{p}">{leaf}<g id="{p}-1">{_piece(-110, -10, -10)}</g><g id="{p}-2">{_piece(0, -24, 0)}</g><g id="{p}-3">{_piece(110, -10, 10)}</g></g>')


def colourboard(p):
    clock = (f'<circle cx="-330" cy="-200" r="54" fill="#fff" stroke="{INK}" stroke-width="8"/><path d="M-330 -200 V-236 M-330 -200 H-302" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    spark = "".join(f'<path d="M{x} {y} l10 -30 l10 30 l30 10 l-30 10 l-10 30 l-10 -30 l-30 -10Z" fill="#ffd23f" stroke="#c98a0a" stroke-width="5"/>' for x, y in ((390, -230), (450, -120)))
    return (f'<g id="{p}"><g transform="translate(-260 0) scale(1.5)">{A6.green_fruit(p + "g")}</g><g transform="translate(260 0) scale(1.5)">{art2.fruit(p + "y")}</g>{clock}{spark}</g>')


def fruitpile(p):
    spots = ((-150, 60), (0, 60), (150, 60), (-75, -50), (75, -50), (0, -160))
    return f'<g id="{p}">' + "".join(f'<g transform="translate({x} {y}) scale(.8)">{art2.fruit(f"{p}{k}")}</g>' for k, (x, y) in enumerate(spots)) + '</g>'
