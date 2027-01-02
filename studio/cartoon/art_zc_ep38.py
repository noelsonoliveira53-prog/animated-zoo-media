"""Pictures for zc_ep38 "Why Do Toucans Have Such Big Beaks?" (Dec 9 2026). New props only: the toucan is art_za_ep37's toucan as he is
(Tiko), Mango is art2's monkey, the places are older (canopy, jungle_path, paper boards, zoo, zoo_eve). Nothing older is drawn differently.

Props (drawn IN FRONT of the actors, like every prop):
  twig(p)      a thin twig growing up and to the LEFT out of the strong branch: (0, 0) is where it leaves the branch; its tip is about
               (-250, -250), where a bunch of three red berries hangs (#<p>-fr, the bunch; #<p>-b0..-b2 the berries; #<p>-tw the twig itself, which
               can bend: svgOrigin "0 0").
  billcut(p)   board drawing: a big toucan bill on its own, about 760 wide and 300 tall, its back half cut open to show the inside: lots of
               little round air pockets between thin walls (#<p>-in the cut-open part, #<p>-out the bill). (0, 0) is the bill's middle; it
               points LEFT.
  nailhand(p)  board drawing: a child's open hand, palm toward us, fingers up, about 420 wide and 520 tall, (0, 0) at the wrist; the five
               fingernails are #<p>-n0..-n4 (they pulse).
  sleeper(p)   board drawing: a toucan asleep: his head turned back so the bill lies on his back, tucked under the wing, his tail flipped up over
               it, eyes shut. About 520 wide and 420 tall, (0, 0) at his toes on a little branch.
  zz(p)        three small z's going up to the right, about 160 tall (anchored at the first z).
  airdots(p)   three small round air pockets, drawn alone to point at (anchored at the middle one).
"""
import art
from art import INK
import art_za_ep37 as A37

BLACK, BIB, RING = A37.BLACK, A37.BIB, A37.RING
BILL, BILL_T, BILL_D = A37.BILL, A37.BILL_T, A37.BILL_D
BARK, LINE = A37.BARK, A37.LINE


def twig(p):
    tw = (f'<g id="{p}-tw"><path d="M0 0 C-60 -40 -150 -120 -250 -240" stroke="{LINE}" stroke-width="22" fill="none" stroke-linecap="round"/>'
          f'<path d="M0 0 C-60 -40 -150 -120 -250 -240" stroke="{BARK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
          f'<path d="M-120 -96 q-40 -10 -60 -46 q40 4 60 46Z" fill="#4fb56c" stroke="#2f7a44" stroke-width="5"/>'
          f'<path d="M-190 -170 q30 -30 66 -26 q-20 30 -66 26Z" fill="#57c078" stroke="#2f7a44" stroke-width="5"/>'
          f'<g id="{p}-fr" transform="translate(-262 -226)">'
          f'<path d="M12 -20 L0 6 M12 -20 L30 10 M12 -20 L-14 22" stroke="{LINE}" stroke-width="5"/>'
          + "".join(f'<g id="{p}-b{k}"><circle cx="{x}" cy="{y}" r="22" fill="#e8344a" stroke="{INK}" stroke-width="5"/>'
                    f'<circle cx="{x - 7}" cy="{y - 7}" r="6" fill="#fff" opacity=".8"/></g>' for k, (x, y) in enumerate(((0, 18), (32, 22), (-16, 44))))
          + '</g></g>')
    return f'<g id="{p}">{tw}</g>'


def _billpath(s=1.0):
    return f'M{380*s:.0f} {-150*s:.0f} C{120*s:.0f} {-170*s:.0f} {-200*s:.0f} {-120*s:.0f} {-380*s:.0f} {40*s:.0f} C{-150*s:.0f} {10*s:.0f} {120*s:.0f} {80*s:.0f} {380*s:.0f} {150*s:.0f}Z'


def billcut(p):
    out = (f'<g id="{p}-out"><path d="{_billpath()}" fill="{BILL}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M380 -150 C120 -170 -200 -120 -380 40 C-180 -70 120 -110 380 -60Z" fill="{BILL_T}"/>'
           f'<path d="M-380 40 C-330 -10 -290 -40 -250 -56 L-260 30Z" fill="{BLACK}"/>'
           f'<path d="M-120 -110 q90 -26 180 -24" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/></g>')
    clip = f'<clipPath id="{p}-c"><path d="{_billpath(.96)}"/></clipPath>'
    import random
    rnd = random.Random(38); cells = []
    for y in range(-140, 160, 34):
        for x in range(0, 400, 36):
            cells.append(f'<circle cx="{x + (17 if (y // 34) % 2 else 0) + rnd.uniform(-5, 5):.0f}" cy="{y + rnd.uniform(-4, 4):.0f}" r="{rnd.uniform(11, 15):.0f}" fill="#fff8e8" stroke="#e0a050" stroke-width="4"/>')
    inside = (f'<g id="{p}-in"><g clip-path="url(#{p}-c)"><rect x="-10" y="-200" width="420" height="400" fill="#f2b45a"/>{"".join(cells)}</g>'
              f'<path d="M-6 -150 C10 -60 10 60 -6 150" stroke="{INK}" stroke-width="8" fill="none"/></g>')
    return f'<g id="{p}"><defs>{clip}</defs>{out}{inside}<path d="{_billpath()}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>'


def nailhand(p):
    SK, SKD = "#f6c9a0", "#d99a6c"
    fingers = ((-150, -250, -12, 150), (-70, -330, -4, 190), (10, -350, 0, 205), (90, -320, 5, 185), (160, -170, 35, 130))
    body = f'<path d="M-130 0 L-140 -170 C-150 -230 160 -230 150 -170 L140 0Z" fill="{SK}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    fs, ns = "", ""
    for k, (x, y, r, ln) in enumerate(fingers):
        fs += (f'<g transform="rotate({r} {x} {y + ln * .9})"><rect x="{x - 34}" y="{y}" width="68" height="{ln}" rx="34" fill="{SK}" stroke="{INK}" stroke-width="8"/></g>')
        ns += (f'<g transform="rotate({r} {x} {y + ln * .9})"><g id="{p}-n{k}"><rect x="{x - 22}" y="{y + 10}" width="44" height="50" rx="18" fill="#ffe8ec" stroke="#e58aa0" stroke-width="6"/>'
               f'<path d="M{x - 12} {y + 22} q12 -6 24 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')
    palm = f'<path d="M-110 -150 C-60 -170 60 -170 110 -150 L100 0 L-100 0Z" fill="{SK}"/><path d="M-60 -60 q60 24 120 0" stroke="{SKD}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}">{fs}{body}{palm}{ns}</g>'


def sleeper(p):
    branch = f'<path d="M-260 10 C-80 0 80 14 260 4 L260 30 C80 38 -80 26 -260 34Z" fill="{BARK}" stroke="{LINE}" stroke-width="7"/>'
    feet = ''.join(f'<path d="M{x} -26 L{x} 4" stroke="#5a6a8a" stroke-width="9" stroke-linecap="round"/>' for x in (-20, 20))
    body = f'<ellipse cx="0" cy="-130" rx="130" ry="112" fill="{BLACK}" stroke="{INK}" stroke-width="7"/>'
    tail = f'<path d="M110 -150 C150 -260 90 -340 -10 -350 L-20 -310 C60 -300 100 -250 80 -170Z" fill="{BLACK}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    head = (f'<circle cx="-70" cy="-210" r="62" fill="{BLACK}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-128 -186 C-120 -150 -96 -134 -70 -134 L-80 -170Z" fill="{BIB}"/>'
            f'<circle cx="-86" cy="-222" r="24" fill="{RING}" stroke="#2a8fd0" stroke-width="4"/>'
            f'<path d="M-100 -222 q14 12 28 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    bill = (f'<path d="M-40 -244 C40 -270 140 -262 200 -226 C130 -222 40 -214 -36 -196Z" fill="{BILL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-36 -240 C40 -262 130 -254 186 -232 C120 -244 40 -244 -34 -226Z" fill="{BILL_T}"/>'
            f'<path d="M200 -226 C188 -240 176 -246 166 -248 L170 -222Z" fill="{BLACK}"/>')
    wing = f'<path d="M-20 -200 C80 -220 150 -170 140 -90 C80 -120 10 -150 -20 -200Z" fill="#33333f" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    return f'<g id="{p}">{branch}{feet}{body}{head}{bill}{wing}{tail}</g>'


def zz(p):
    z = lambda x, y, s: f'<path transform="translate({x} {y}) scale({s})" d="M-20 -20 L20 -20 L-20 20 L20 20" stroke="#5a6ad0" stroke-width="9" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    return f'<g id="{p}">{z(0, 0, 1)}{z(50, -60, 1.3)}{z(110, -130, 1.6)}</g>'


def airdots(p):
    return f'<g id="{p}">' + "".join(f'<circle cx="{x}" cy="0" r="30" fill="#fff8e8" stroke="#e0a050" stroke-width="7"/>' for x in (-70, 0, 70)) + '</g>'
