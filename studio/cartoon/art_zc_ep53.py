"""Pictures for zc_ep53 "How Does a Fennec Fox Stay Cool?" (Dec 18 2026). New props only: no character, place or older prop is drawn
differently (Finn is art_zc_ep12's "fennec" rig, Sandy art.py's calf, the hills, the den and the ears / den / night boards are art_za_ep33's).

  feetboard(p)   picture board (about 1300 x 760, anchored at its middle): hot sand with heat lines rising (part -heat), and the bottom of one
                 fennec foot, big, covered in soft fur, the pink pads only peeking out (part -paw); a little fox trotting on the sand (part -fox).
                 SDZWA: "They even have fur on their feet that protects their footpads from the scorching ground."
  coatboard(p)   picture board (about 1300 x 760): left the hot day (sun, part -sun; rays that bounce back off the fox's sandy coat, part -rays),
                 right the cold night (moon, part -moon; a warm glow round the fox, part -glow). SDZWA: "They have a thick, sandy-colored coat that
                 keeps them warm at night and reflects the sunlight during the day."
"""
import art_zc_ep12 as A12
from art import INK
from art_za_ep33 import _panel, _sun

W, H = 1300, 760


def _frame():
    return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'


def _clip(p):
    return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'


def furry_paw(p):
    """The bottom of a fennec's foot, about 360 wide: a round soft foot covered in fur tufts, four small pink pads peeking out. Centre at 0 0."""
    c = A12.FOX
    tufts = "".join(f'<path d="M{x} {y} q{dx} {-18} {2 * dx} 0" stroke="{c["shade"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                    for x, y, dx in ((-120, -40, 16), (-80, 10, 14), (-130, 60, 15), (60, -50, 15), (100, 20, 14), (70, 80, 16), (-30, 100, 14),
                                     (-20, -110, 13), (20, 40, 13), (-60, -70, 12), (120, -100, 12), (-150, -100, 12)))
    pads = ('<ellipse cx="0" cy="30" rx="58" ry="40" fill="#e8a0a8" opacity=".8"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="20" fill="#e8a0a8" opacity=".8"/>' for x, y in ((-80, -60), (-28, -96), (28, -96), (80, -60))))
    fur = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{c["fur"]}" stroke-width="10" stroke-linecap="round"/>'
                  for x, y, dx, dy in ((-40, 0, 26, -12), (40, 0, -26, -12), (-90, -40, 20, -6), (90, -40, -20, -6), (0, 60, 0, -26), (-50, -100, 24, 4),
                                       (50, -100, -24, 4), (-110, 20, 26, -4), (110, 20, -26, -4)))
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="190" ry="170" fill="{c["line"]}"/>'
            f'<ellipse cx="0" cy="0" rx="180" ry="160" fill="{c["fill"]}"/>{pads}{fur}{tufts}'
            f'<path d="M-150 -60 C-120 -140 120 -140 150 -60" stroke="{c["light"]}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/></g>')


def feetboard(p):
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#ffe6a8"/>'
    sand = (f'<path d="M{-W / 2} 120 C-300 90 300 150 {W / 2} 110 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#e9b96a"/>'
            f'<path d="M{-W / 2} 230 C-200 210 200 260 {W / 2} 220" stroke="#dda552" stroke-width="16" fill="none"/>')
    heat = (f'<g id="{p}-heat">' + "".join(f'<path d="M{x} 110 q20 -26 0 -52 q-20 -26 0 -52" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>'
                                           for x in (-560, -470, -380, 380, 470, 560)) + '</g>')
    fox = f'<g id="{p}-fox" transform="translate(-380 250) scale(.42)">{A12.fennec(p + "fx")}</g>'
    paw = f'<g id="{p}-paw" transform="translate(180 -60) rotate(-8)">{furry_paw(p + "pw")}</g>'
    sun = f'<g transform="translate(-520 -270)">{_sun(56)}</g>'
    return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{sky}{sun}{sand}{heat}{fox}{paw}</g>{_frame()}</g>'


def coatboard(p):
    day = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#9fdcff"/>'
    night = f'<rect x="0" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#1c2a66"/>'
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff8d6"/>' for x, y in ((120, -300), (300, -250), (560, -310), (470, -160), (200, -120), (600, -60)))
    sand = (f'<path d="M{-W / 2} 200 C-400 180 -200 220 0 200 L0 {H / 2} L{-W / 2} {H / 2}Z" fill="#e9b96a"/>'
            f'<path d="M0 200 C200 180 400 220 {W / 2} 200 L{W / 2} {H / 2} L0 {H / 2}Z" fill="#4a57a8"/>')
    sun = f'<g id="{p}-sun" transform="translate(-520 -250)">{_sun(58)}</g>'
    # sun rays coming down to the fox's back and bouncing back up (the light sandy coat sends the sunshine back)
    rays = (f'<g id="{p}-rays">' + "".join(
        f'<path d="M{x0} {y0} L{x1} {y1} L{x2} {y2}" stroke="#ffb81f" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="26 18"/>'
        f'<path d="M{x2 - 18} {y2 + 26} L{x2} {y2} L{x2 + 28} {y2 + 14}" stroke="#ffb81f" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        for x0, y0, x1, y1, x2, y2 in ((-470, -180, -330, 40, -200, -150), (-430, -200, -270, 30, -120, -170))) + '</g>')
    fox_d = f'<g transform="translate(-320 290) scale(.55)">{A12.fennec(p + "fd")}</g>'
    moon = f'<g id="{p}-moon" transform="translate(470 -250)"><circle r="96" fill="#fff6c9" opacity=".2"/><circle r="64" fill="#fff6c9"/><circle cx="-18" cy="-14" r="12" fill="#f0e3a4"/></g>'
    glow = f'<g id="{p}-glow"><ellipse cx="330" cy="170" rx="240" ry="190" fill="#ffb347" opacity=".35"/><ellipse cx="330" cy="180" rx="170" ry="140" fill="#ffb347" opacity=".4"/></g>'
    fox_n = f'<g transform="translate(330 290) scale(.55)">{A12.fennec(p + "fn")}</g>'
    mid = f'<path d="M0 {-H / 2} V{H / 2}" stroke="{INK}" stroke-width="8"/>'
    return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{day}{night}{stars}{sand}{sun}{moon}{glow}{fox_d}{rays}{fox_n}</g>{mid}{_frame()}</g>'
