"""Pictures for zc_ep41 "Why Do Owls Have Such Big Eyes?" (Night forest week, Dec 11 2026). New props only: no character, place or older prop is
drawn differently (the owl is art_za_ep40's "owl" rig as it is, Hazel is art2 "hedgehog", the places are art_za_ep40's "owlwood", art2's
"nightforest" and art_za_ep29's "moonpond", used as they are). Props are drawn IN FRONT of the actors.

  lightcard(p)  a night card: a moon at the top, moonlight rays going down into a BIG eye (left) and a little eye (right); more rays reach the
                big eye. Parts: -moon, -big, -small, -rb (the rays into the big eye, hidden), -rs (the rays into the little eye, hidden). About
                1100 x 700, anchored at its middle.
  eyeshapes(p)  a cream card with two eyes seen from the side: a round ball (-ball, "your eye") and a long tube (-tube, "an owl's eye"); a
                curved two-way arrow over the ball (-roll, hidden: a ball can roll) and a straight arrow out of the tube (-ahead, hidden:
                it points straight ahead). About 1200 x 640, anchored at its middle.
  turnclock(p)  the head-turn dial: a dotted full circle (r 230) and the orange arc three quarters of the way round (as art_za_ep40.turnarrow),
                plus -hand: a small owl face at the top of the circle that can be turned (rotation, svgOrigin "0 0") 0..270 along the arc,
                and -gap: the part of the circle the owl does NOT reach (a soft grey band, hidden). Anchored at the circle's middle.
  owlface(p)    the thumbnail: one owl face, very big, front-on: ear tufts, face discs, two huge yellow-orange eyes, little beak.
                Anchored at the middle of the eyes, about 900 wide.
"""
import math
import art_za_ep40 as A40

OWL = A40.OWL
CARD = "#fff6e2"; LINE = "#4a2f1c"


def _eye(x, y, r, iris=None):
    iris = iris or OWL["iris"]
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd25a" stroke="{LINE}" stroke-width="{max(5, r // 12)}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .72:.0f}" fill="{iris}"/><circle cx="{x}" cy="{y + r * .04:.0f}" r="{r * .44:.0f}" fill="#1a1428"/>'
            f'<circle cx="{x + r * .28:.0f}" cy="{y - r * .26:.0f}" r="{r * .16:.0f}" fill="#fff"/>')


def lightcard(p):
    rays = lambda nm, pts: (f'<g id="{p}-{nm}" opacity="0">' + "".join(
        f'<path d="M-380 -230 L{x - 14} {y} L{x + 14} {y}Z" fill="#fff3a8" opacity=".55"/>' for x, y in pts) + '</g>')
    return (f'<g id="{p}"><rect x="-560" y="-350" width="1120" height="700" rx="56" fill="#24305e" stroke="#16204a" stroke-width="12"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x, y, r in ((120, -270, 6), (300, -220, 5), (460, -280, 7), (-60, -300, 5), (380, -120, 4)))
            + rays("rb", ((-260, -20), (-200, 20), (-140, 60), (-80, 30), (-180, 120)))
            + rays("rs", ((260, 120), (300, 140)))
            + f'<g id="{p}-moon"><circle cx="-400" cy="-240" r="70" fill="#fff6c8"/><circle cx="-372" cy="-262" r="58" fill="#24305e"/></g>'
            + f'<g id="{p}-big">{_eye(-170, 90, 150)}</g>'
            + f'<g id="{p}-small">{_eye(290, 150, 52)}</g></g>')


def eyeshapes(p):
    ball = (f'<g id="{p}-ball"><circle cx="-300" cy="40" r="150" fill="#fff" stroke="{LINE}" stroke-width="10"/>'
            f'<path d="M-160 -30 Q-120 40 -160 110" stroke="{LINE}" stroke-width="8" fill="#bfe3ff"/>'
            f'<ellipse cx="-168" cy="40" rx="20" ry="60" fill="#3a6fb0"/><ellipse cx="-160" cy="40" rx="8" ry="30" fill="#1a1428"/></g>')
    tube = (f'<g id="{p}-tube"><path d="M120 -70 C160 -120 300 -130 420 -110 C500 -96 520 -60 520 40 C520 140 500 176 420 190 C300 210 160 200 120 150 '
            f'C160 120 170 -40 120 -70Z" fill="#fff" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M520 -70 Q580 40 520 150" stroke="{LINE}" stroke-width="8" fill="#ffe08a"/>'
            f'<ellipse cx="530" cy="40" rx="22" ry="82" fill="{OWL["iris"]}"/><ellipse cx="540" cy="40" rx="10" ry="44" fill="#1a1428"/></g>')
    roll = (f'<g id="{p}-roll" opacity="0"><path d="M-430 -170 Q-300 -260 -170 -170" stroke="#ff8a3d" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-450 -200 L-436 -150 L-396 -182Z" fill="#ff8a3d"/><path d="M-150 -200 L-164 -150 L-204 -182Z" fill="#ff8a3d"/></g>')
    ahead = (f'<g id="{p}-ahead" opacity="0"><path d="M590 40 L700 40" stroke="#ff8a3d" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M690 0 L750 40 L690 80Z" fill="#ff8a3d"/></g>')
    return (f'<g id="{p}"><rect x="-620" y="-320" width="1400" height="640" rx="56" fill="{CARD}" stroke="#e4c99a" stroke-width="12"/>'
            f'<path d="M60 -260 L60 260" stroke="#e4c99a" stroke-width="8" stroke-dasharray="8 22" stroke-linecap="round"/>{ball}{tube}{roll}{ahead}</g>')


def _minihead(x, y, s):
    c = OWL
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -40 L-52 -104 L-18 -66Z M60 -40 L52 -104 L18 -66Z" fill="{c["dark"]}" stroke="{LINE}" stroke-width="7"/>'
            f'<circle cx="0" cy="0" r="74" fill="{c["fur"]}" stroke="{LINE}" stroke-width="8"/>'
            f'<circle cx="-30" cy="-4" r="38" fill="{c["disc"]}"/><circle cx="30" cy="-4" r="38" fill="{c["disc"]}"/>{_eye(-30, -6, 24)}{_eye(30, -6, 24)}'
            f'<path d="M-9 22 L9 22 L0 42Z" fill="{c["beak"]}" stroke="{LINE}" stroke-width="4"/></g>')


def turnclock(p):
    r = 230
    a0, a1 = math.radians(-90), math.radians(180)
    x0, y0 = r * math.cos(a0), r * math.sin(a0); x1, y1 = r * math.cos(a1), r * math.sin(a1)
    return (f'<g id="{p}"><circle cx="0" cy="0" r="{r}" fill="none" stroke="#c9d2e8" stroke-width="10" stroke-dasharray="6 26" stroke-linecap="round"/>'
            f'<path id="{p}-gap" opacity="0" d="M{x1:.0f} {y1:.0f} A{r} {r} 0 0 1 {x0:.0f} {y0:.0f}" stroke="#9aa3bf" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 1 1 {x1:.0f} {y1:.0f}" stroke="#ff8a3d" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x1 - 44:.0f} {y1 + 40:.0f} L{x1:.0f} {y1 - 30:.0f} L{x1 + 44:.0f} {y1 + 40:.0f}Z" fill="#ff8a3d" stroke="#c45a1c" stroke-width="6" stroke-linejoin="round"/>'
            f'<g id="{p}-hand">{_minihead(0, -r, .8)}</g></g>')


def owlface(p):
    c = OWL
    return (f'<g id="{p}"><path d="M-400 -120 L-360 -470 L-170 -260Z M400 -120 L360 -470 L170 -260Z" fill="{c["dark"]}" stroke="{LINE}" stroke-width="14" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="40" rx="470" ry="420" fill="{c["fur"]}" stroke="{LINE}" stroke-width="16"/>'
            f'<circle cx="-200" cy="0" r="230" fill="{c["disc"]}"/><circle cx="200" cy="0" r="230" fill="{c["disc"]}"/>'
            f'{_eye(-200, 0, 170)}{_eye(200, 0, 170)}'
            f'<path d="M-50 190 L50 190 L0 300Z" fill="{c["beak"]}" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/></g>')
