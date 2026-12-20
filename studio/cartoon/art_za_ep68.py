"""Pictures for za_ep68 "Who Is Flying Under the Icy Sea?" (Arctic week, Dec 20 2026). New place and new props only: no character, place or
older prop is drawn differently (Poppy is art2 "bear" / art_za_ep10 "bear_belly", Milo is art.py's; the ice edge is art_za_ep34's "iceedge" /
"iceedge_eve", the sea seen from the side is art_zc_ep27's "arctic_sea", the snowy shore is art2 "arctic", water_front and splash are
art_zc_ep13's).

The puffin is drawn from what was read on Dec 20 2026 (quotes in episodes/za_ep68.py): "black above and white below" (PBS), "black head,
back and wings contrast sharply with its white face and underside" and "vibrant orange feet" (Canadian Geographic), "a gaudy black, orange,
and yellow bill" in the breeding season (PBS), short wings used for "flying" underwater (Audubon), feet as a rudder (All About Birds), fish
held "crosswise in their bill" (All About Birds), the nest in a burrow on a sea cliff (All About Birds, Mass.gov). The chick ("puffling",
National Geographic Kids) is drawn as a round, fluffy, dark grey ball with a paler belly: its colour was NOT read today, it is a cartoon.
The blue-grey stripe at the base of the bill, the cartoon eyes and the smile are cartoon too.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  puffin(p, flip=False, fish=0, bow=False)
                 the puffin standing (or floating, with the sea drawn in front of it), side view facing RIGHT (flip: LEFT), about 330 tall at
                 scale 1, anchored between its feet. Parts: -in (all of it but the feet: bob it), -wing (the near wing: rotation round the
                 shoulder "-14 -196"), -head (turn / nod round "10 -200"), -eye (-lid: scaleY), -f0..-f(fish-1) (little fish held crosswise in
                 the bill, to show one by one). bow=True: no legs and feet (a puffin floating on the water).
  puffin_swim(p, flip=False, fish=0)
                 the puffin "flying" under the water, side view facing RIGHT (flip: LEFT), body level, both wings out: about 470 long at
                 scale 1, anchored at the middle of its body. Parts: -w1 (near wing, rotation round "10 -18"), -w2 (far wing, round
                 "-6 -26"), -feet (the orange feet held behind it, the rudder: rotation round "-120 6"), -b0..-b4 (a trail of bubbles behind),
                 -f0..-f(fish-1) (fish in the bill), -eye (-lid).
  puffling(p)    the chick: a round fluffy dark grey ball with a paler belly and a small dark bill, about 200 across, anchored at its bottom.
                 Parts: -in (wiggle / hop), -eye, -eye2 (-lid), -beak (opens: scaleY).
  school(p)      seven little silver fish swimming right in a loose shoal: -s0..-s6, each about 120 long; about 760 x 300, anchored at the
                 middle.
  fishone(p)     one little silver fish, side view facing right, about 140 long, anchored at its middle.
  beakboard(p)   a picture board: the puffin's head, big, side view facing right, holding little fish crosswise in its bill (-f0..-f5: show
                 them one by one to count), with a dotted line along the bill. About 1500 x 820, anchored at its middle.
  burrowboard(p) a picture board: the top of a sea cliff cut open like a cake: grass on top, brown earth, a long tunnel (-tun) going in from
                 a hole in the slope, the chick in the round room at the end (-chick, its own -eye/-eye2), the sea below the cliff on the
                 left. About 1500 x 820, anchored at its middle. The tunnel mouth is at (-340, -170), the room at (330, 40).
  ripples(p)     three white rings on the water where something dived (-r0..-r2: grow and fade), about 300 wide, anchored at the middle.
  glare(p)       the shine on the top of the water: six white glints (-g0..-g5), about 900 x 140, anchored at its middle.
  puffin_thumb(p)  the thumbnail's picture: one puffin "flying" under blue water, big, bubbles behind.
Place:
  "puffcliff"    a tall sea cliff on the right (its sheer grey face from x 1060 to the frame edge, its grassy top at y 300 with three dark
                 burrow holes: the puffin's at BURROW), little snow patches on its ledges, the sea at its foot (water line 900 on the right),
                 a pebbly, snowy beach at the left (ground GROUND = 930) where Poppy stands.
"""
import art
from art import eye

INKP = "#1d2230"                 # the puffin's outline
BLK, BLK2, WHT = "#23283a", "#3a4057", "#ffffff"
ORG, ORG_D, YEL, BLU = "#ff7a1f", "#d9521a", "#ffd23f", "#8fa6bf"
SILV, SILV_D = "#d6dfea", "#7f93a8"
BURROW = (1530, 316)             # the puffin's hole at the top of the cliff ("puffcliff")
GROUND = 930                     # the beach of "puffcliff"
SEA_Y = 900                      # the sea at the foot of the cliff


def _fishlet(pid, x, y, rot, s=1.0):
    """one little fish hanging crosswise: a thin silver body, about 100 long at s 1, its middle at (x, y)"""
    return (f'<g id="{pid}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-50 0 C-30 -14 30 -14 46 0 C30 14 -30 14 -50 0Z" fill="#eef3f8" stroke="#5f7690" stroke-width="6"/>'
            f'<path d="M44 0 L64 -14 L60 0 L64 14Z" fill="{SILV}" stroke="{SILV_D}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="-34" cy="-2" r="4" fill="#1a1a2e"/><path d="M-14 -6 h46" stroke="#9fb3c8" stroke-width="4" stroke-linecap="round"/></g></g>')


def _beak(x0, ytop, ybot, tip, pid):
    """the bill from the face at x0 to the tip (tip = (x, y)): blue-grey base, yellow, then orange-red, with two curved grooves"""
    tx, ty = tip
    d = f"M{x0} {ytop} C{x0 + 40} {ytop - 4} {tx - 20} {ty - 22} {tx} {ty} C{tx - 22} {ty + 22} {x0 + 40} {ybot + 2} {x0} {ybot}Z"
    w = tx - x0
    bands = (f'<clipPath id="{pid}-bc"><path d="{d}"/></clipPath><g clip-path="url(#{pid}-bc)">'
             f'<rect x="{x0 - 10}" y="{ytop - 60}" width="{w + 40}" height="{ybot - ytop + 120}" fill="{ORG}"/>'
             f'<rect x="{x0 - 10}" y="{ytop - 60}" width="{w * .42 + 10:.0f}" height="{ybot - ytop + 120}" fill="{YEL}"/>'
             f'<rect x="{x0 - 10}" y="{ytop - 60}" width="{w * .16 + 10:.0f}" height="{ybot - ytop + 120}" fill="{BLU}"/>'
             f'<path d="M{x0 + w * .55:.0f} {ytop - 20} q-14 {(ybot - ytop) / 2 + 20:.0f} 0 {ybot - ytop + 40}" stroke="{ORG_D}" stroke-width="6" fill="none"/>'
             f'<path d="M{x0 + w * .7:.0f} {ytop - 20} q-12 {(ybot - ytop) / 2 + 20:.0f} 0 {ybot - ytop + 40}" stroke="{ORG_D}" stroke-width="6" fill="none"/></g>')
    return f'<path d="{d}" fill="none" stroke="{INKP}" stroke-width="16" stroke-linejoin="round"/>{bands}<path d="{d}" fill="none" stroke="{INKP}" stroke-width="6" stroke-linejoin="round"/>'


def _face(pid, cx, cy, r):
    """the white face disk with the eye, the little dark line behind it and a smile"""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .82:.0f}" ry="{r * .74:.0f}" fill="{WHT}"/>'
            + eye(pid + "-eye", cx + r * .18, cy - r * .14, r * .25, iris="#3a2a1a", lid="#e9edf3")
            + f'<path d="M{cx + r * .38:.0f} {cy + r * .3:.0f} q{r * .14:.0f} {r * .12:.0f} {r * .3:.0f} {r * .02:.0f}" stroke="{INKP}" stroke-width="{max(3, r * .06):.0f}" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="{cx + r * .02:.0f}" cy="{cy + r * .34:.0f}" rx="{r * .14:.0f}" ry="{r * .08:.0f}" fill="#ff9ab0" opacity=".7"/>')


def puffin(p, flip=False, fish=0, bow=False):
    feet = "" if bow else (
        f'<path d="M-22 -40 L-22 -6 M22 -40 L22 -6" stroke="{ORG_D}" stroke-width="18" stroke-linecap="round"/>'
        f'<path d="M-52 4 L-22 -10 L8 4 Q-22 14 -52 4Z M-8 4 L22 -10 L52 4 Q22 14 -8 4Z" fill="{ORG}" stroke="{ORG_D}" stroke-width="6" stroke-linejoin="round"/>')
    body = (f'<path d="M-90 -120 C-96 -200 -40 -232 10 -226 C70 -220 96 -170 90 -110 C84 -50 50 -30 0 -30 C-52 -30 -86 -56 -90 -120Z" fill="{BLK}" stroke="{INKP}" stroke-width="10"/>'
            f'<path d="M-30 -150 C-20 -196 70 -196 78 -132 C82 -76 50 -44 10 -44 C-30 -44 -40 -100 -30 -150Z" fill="{WHT}"/>'
            f'<path d="M-6 -60 q20 10 40 0" stroke="#e2e7ef" stroke-width="6" fill="none" stroke-linecap="round"/>')
    wing = (f'<g id="{p}-wing"><path d="M-14 -196 C-80 -176 -96 -100 -70 -50 C-50 -80 -28 -130 -14 -196Z" fill="{BLK2}" stroke="{INKP}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-40 -150 q-16 30 -20 66" stroke="{BLK}" stroke-width="5" fill="none"/></g>')
    fishes = "".join(_fishlet(f"{p}-f{k}", 100 + k * 13, -238 + (k % 2) * 8, 84 + (k % 3) * 5, .95) for k in range(fish))
    head = (f'<g id="{p}-head"><circle cx="20" cy="-268" r="78" fill="{BLK}" stroke="{INKP}" stroke-width="10"/>'
            + _face(p, 26, -262, 70) + fishes + _beak(80, -300, -228, (176, -258), p) + '</g>')
    inner = f'<g id="{p}-in">{body}{wing}{head}</g>'
    sh = '' if bow else '<ellipse cx="0" cy="6" rx="78" ry="12" fill="#000" opacity=".12"/>'
    tr = ' transform="scale(-1 1)"' if flip else ''
    return f'<g id="{p}"><g{tr}>{sh}{feet}{inner}</g></g>'


def puffin_swim(p, flip=False, fish=0):
    bub = "".join(f'<circle id="{p}-b{k}" cx="{-170 - k * 52}" cy="{-30 - (k % 2) * 26 - k * 6}" r="{14 - k * 1.6:.0f}" fill="none" stroke="#fff" stroke-width="5" opacity=".85"/>' for k in range(5))
    w2 = (f'<g id="{p}-w2"><path d="M-6 -26 C-40 -110 -100 -150 -150 -150 C-110 -110 -60 -60 -6 -6Z" fill="#141826" stroke="{INKP}" stroke-width="8" stroke-linejoin="round"/></g>')
    feet = (f'<g id="{p}-feet"><path d="M-120 6 L-196 -14 L-184 10 L-196 30Z" fill="{ORG}" stroke="{ORG_D}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-120 14 L-186 34 L-170 46 L-178 64Z" fill="#ff9a4d" stroke="{ORG_D}" stroke-width="6" stroke-linejoin="round"/></g>')
    body = (f'<path d="M-140 0 C-120 -60 40 -78 110 -40 C140 -20 140 30 100 46 C30 72 -110 60 -140 0Z" fill="{BLK}" stroke="{INKP}" stroke-width="10"/>'
            f'<path d="M-100 20 C-40 60 60 60 104 30 C90 46 30 62 -20 58 C-60 54 -90 40 -100 20Z" fill="{WHT}"/>'
            f'<path d="M-80 26 C-20 54 70 50 112 18 C118 34 100 50 60 58 C10 66 -60 56 -80 26Z" fill="{WHT}"/>')
    w1 = (f'<g id="{p}-w1"><path d="M10 -18 C-20 -110 -90 -170 -150 -176 C-100 -120 -50 -60 -20 6Z" fill="{BLK2}" stroke="{INKP}" stroke-width="8" stroke-linejoin="round"/>'
          f'<path d="M-30 -60 q-40 -50 -84 -86" stroke="{BLK}" stroke-width="5" fill="none"/></g>')
    fishes = "".join(_fishlet(f"{p}-f{k}", 196 + k * 14, -8 + (k % 2) * 6, 84 + (k % 3) * 5, .85) for k in range(fish))
    head = (f'<circle cx="130" cy="-30" r="62" fill="{BLK}" stroke="{INKP}" stroke-width="10"/>' + _face(p, 136, -26, 56)
            + fishes + _beak(178, -54, 4, (262, -26), p))
    tr = ' transform="scale(-1 1)"' if flip else ''
    return f'<g id="{p}"><g{tr}>{bub}{w2}{feet}{body}{w1}{head}</g></g>'


def puffling(p):
    fluff = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((-80, -60, 34), (-70, -120, 34), (-30, -158, 36), (24, -162, 36), (72, -130, 34), (86, -70, 34),
                                                                       (60, -20, 30), (-60, -20, 30), (0, -12, 34)))
    body = (f'<g fill="{INKP}" stroke="{INKP}" stroke-width="20">{fluff}</g><g fill="#5e6475">{fluff}</g>'
            f'<ellipse cx="8" cy="-60" rx="56" ry="46" fill="#b9bfcc"/>'
            + eye(p + "-eye", -18, -112, 15, iris="#3a2a1a", lid="#5e6475") + eye(p + "-eye2", 34, -112, 15, iris="#3a2a1a", lid="#5e6475")
            + f'<g id="{p}-beak"><path d="M2 -96 L28 -92 L10 -78Z" fill="#3b3f4d" stroke="{INKP}" stroke-width="4" stroke-linejoin="round"/></g>'
            + '<ellipse cx="-44" cy="-86" rx="10" ry="6" fill="#ff9ab0" opacity=".7"/><ellipse cx="62" cy="-86" rx="10" ry="6" fill="#ff9ab0" opacity=".7"/>')
    return f'<g id="{p}"><g id="{p}-in">{body}</g></g>'


def fishone(p):
    return f'<g id="{p}">{_fishlet(p + "-x", 0, 0, 0, 1.4)}</g>'


def school(p):
    pts = ((-300, -40), (-160, -110), (-170, 40), (-20, -40), (120, -120), (120, 60), (290, -30))
    return f'<g id="{p}">' + "".join(_fishlet(f"{p}-s{k}", x, y, 0, 1.2) for k, (x, y) in enumerate(pts)) + '</g>'


def ripples(p):
    return (f'<g id="{p}">' + "".join(f'<ellipse id="{p}-r{k}" cx="0" cy="0" rx="{60 + k * 50}" ry="{14 + k * 10}" fill="none" stroke="#fff" stroke-width="7" opacity=".9"/>' for k in range(3)) + '</g>')


def glare(p):
    pts = ((-380, -20, 120), (-180, 30, 160), (40, -30, 130), (220, 20, 170), (380, -24, 110), (-60, 54, 120))
    return f'<g id="{p}"><ellipse cx="0" cy="10" rx="420" ry="70" fill="#fffbe0" opacity=".45"/>' + "".join(f'<path id="{p}-g{k}" d="M{x - l // 2} {y} h{l}" stroke="#fffbe0" stroke-width="26" stroke-linecap="round" opacity=".95"/>' for k, (x, y, l) in enumerate(pts)) + '</g>'


def _board(p, fill="#dff3fb"):
    return f'<rect x="-750" y="-410" width="1500" height="820" rx="34" fill="#fff" stroke="#402010" stroke-width="10"/><rect x="-736" y="-396" width="1472" height="792" rx="24" fill="{fill}"/>'


def beakboard(p):
    head = (f'<g transform="translate(-180 60)"><path d="M-420 300 C-430 120 -300 -40 -120 -60 L-60 300Z" fill="{BLK}" stroke="{INKP}" stroke-width="12"/>'
            f'<circle cx="-60" cy="-60" r="230" fill="{BLK}" stroke="{INKP}" stroke-width="12"/>' + _face(p + "h", -40, -50, 210)
            + "".join(_fishlet(f"{p}-f{k}", 180 + k * 46, 40 + (k % 2) * 26, 86 + (k % 3) * 4, 3.2) for k in range(6))
            + _beak(130, -150, 70, (450, -40), p + "k")
            + f'<path d="M150 -180 L470 -70" stroke="#402010" stroke-width="6" stroke-dasharray="14 12" opacity=".5"/></g>')
    return f'<g id="{p}">{_board(p)}<clipPath id="{p}-cl"><rect x="-736" y="-396" width="1472" height="792" rx="24"/></clipPath><g clip-path="url(#{p}-cl)">{head}</g></g>'


def burrowboard(p):
    sea = '<rect x="-736" y="160" width="420" height="236" fill="#5fb3e6"/><path d="M-736 160 q40 -14 80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="#fff" stroke-width="8" fill="none"/>'
    sky = '<rect x="-736" y="-396" width="1472" height="560" fill="#cfeeff"/>' + art._cloud(p + "c", -520, -300, .6)
    cliff = ('<path d="M-330 396 L-300 -120 C-200 -200 200 -210 736 -220 L736 396Z" fill="#9b7650"/>'
             '<path d="M-300 -120 C-200 -200 200 -210 736 -220 L736 -170 C200 -160 -180 -150 -296 -76Z" fill="#7cc95e"/>'
             + "".join(f'<path d="M{x} {y} l10 -34 l10 34" stroke="#4fa84a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((-200, -170), (-40, -186), (140, -196), (420, -206), (600, -212)))
             + '<path d="M-310 100 q60 -20 120 0 M-290 260 q50 -18 100 0" stroke="#7a5a3a" stroke-width="10" fill="none" stroke-linecap="round"/>'
             + '<ellipse cx="-180" cy="300" rx="50" ry="14" fill="#fff" opacity=".9"/>')
    tun = (f'<g id="{p}-tun"><path d="M-300 -150 C-180 -130 -40 -40 120 20 C200 50 240 50 280 40" stroke="#4a3320" stroke-width="120" fill="none" stroke-linecap="round"/>'
           f'<ellipse cx="330" cy="40" rx="190" ry="130" fill="#4a3320"/><ellipse cx="330" cy="120" rx="170" ry="40" fill="#6b4b2e"/></g>')
    chick = f'<g transform="translate(330 150) scale(.9)">{puffling(p + "-chick")}</g>'
    return f'<g id="{p}">{_board(p)}<clipPath id="{p}-cl"><rect x="-736" y="-396" width="1472" height="792" rx="24"/></clipPath><g clip-path="url(#{p}-cl)">{sky}{sea}{cliff}{tun}{chick}</g></g>'


def puffin_thumb(p):
    return puffin_swim(p, False, 0)


# ------------------------------------------------------------------ the place
def bg_puffcliff(p):
    far = (art._sky(p, "#a9dcff", "#eef9ff", y1=1100) + art._sun(p + "sun", 360, 190, 70, "#fff7c9") + art._cloud(p + "c1", 700, 150, .8) + art._cloud(p + "c2", 220, 330, .5)
           + '<path d="M-500 760 L-160 600 L180 730 L520 620 L900 780 L-500 800Z" fill="#dcefff"/><path d="M-160 600 L-60 660 L-130 676Z M520 620 L610 680 L540 694Z" fill="#fff"/>')
    sea = ('<defs><linearGradient id="pc%s" gradientUnits="userSpaceOnUse" x1="0" y1="760" x2="0" y2="1400"><stop offset="0" stop-color="#8fd6f5"/><stop offset="1" stop-color="#3f94cf"/></linearGradient></defs>'
           '<rect x="-500" y="780" width="2920" height="700" fill="url(#pc%s)"/>' % (p, p)
           + "".join(f'<path d="M{x} {y} q40 -16 80 0 q40 16 80 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>' for x, y in ((200, 820), (640, 850), (1240, 880), (1600, 860))))
    cliff = ('<path d="M1060 1300 L1080 900 C1060 700 1100 480 1180 330 C1300 300 1700 292 2420 290 L2420 1300Z" fill="#8a8fa6" stroke="#5f6480" stroke-width="10" stroke-linejoin="round"/>'
             '<path d="M1180 330 C1300 300 1700 292 2420 290 L2420 350 C1800 352 1400 360 1190 380Z" fill="#7cc95e"/>'
             + "".join(f'<path d="M{x} {y} l9 -30 l9 30" stroke="#4fa84a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((1240, 326), (1380, 312), (1660, 306), (1820, 304), (2040, 300)))
             + '<path d="M1120 560 q90 -14 170 6 M1100 760 q120 -20 220 4 M1300 460 q80 -10 160 6 M1500 640 q100 -14 200 4" stroke="#a4a9c0" stroke-width="14" fill="none" stroke-linecap="round"/>'
             + '<path d="M1110 556 q90 -14 170 6 l0 14 q-80 -16 -170 -6Z M1300 754 q110 -18 200 4 l0 12 q-90 -14 -200 -4Z" fill="#fff"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2c2418"/>' for x, y, rx, ry in ((BURROW[0], BURROW[1], 44, 26), (1880, 312, 36, 22), (2160, 306, 38, 22))))
    foam = '<path d="M1050 900 q30 -14 60 0 q30 14 60 0" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>'
    mid = sea
    beach = ('<path d="M-500 900 C0 880 600 900 1090 930 L1090 1980 L-500 1980Z" fill="#c9c4b6"/>'
             '<path d="M-500 940 C0 920 500 930 1090 960 L1090 1980 L-500 1980Z" fill="#f4f8fc"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for x, y, w, h, c in ((200, 1000, 40, 18, "#b5b0a2"), (520, 1060, 30, 14, "#a9a496"), (860, 990, 46, 20, "#b5b0a2"), (340, 1120, 26, 12, "#a9a496")))
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="8" fill="#dcefff"/>' for x, y, w in ((120, 1080, 110), (700, 1120, 140))))
    near = beach + cliff + foam
    return far, mid, near


art.BG.update({"puffcliff": bg_puffcliff})
art.PLACE.update({"puffcliff": "the puffins' sea cliff, the beach at its foot"})
