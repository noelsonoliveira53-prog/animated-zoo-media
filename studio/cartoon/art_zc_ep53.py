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
    """The bottom of a fennec's foot, about 440 wide and 470 tall, centre at 0 0: a paw shape (four toe pads and the big pad) in a shaggy
    outline of fur, the pink pads only peeking out between the fur tufts."""
    import math
    c = A12.FOX
    def shag(cx, cy, rx, ry, n, bump, col, ln):
        pts = []
        for k in range(n):
            a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + .5) / n
            x0, y0 = cx + rx * math.cos(a0), cy + ry * math.sin(a0)
            x1, y1 = cx + (rx + bump) * math.cos(a1), cy + (ry + bump) * math.sin(a1)
            pts.append(f"{x0:.0f} {y0:.0f} Q{x1:.0f} {y1:.0f}")
        d = "M" + " ".join(pts[:1]) + " " + " ".join(f"{q.split(' Q')[1]} {q.split(' Q')[0]}" if False else "" for q in pts)
        d = "M" + f"{cx + rx:.0f} {cy:.0f}"
        for k in range(n):
            a1 = 2 * math.pi * (k + .5) / n; a2 = 2 * math.pi * (k + 1) / n
            d += f" Q{cx + (rx + bump) * math.cos(a1):.0f} {cy + (ry + bump) * math.sin(a1):.0f} {cx + rx * math.cos(a2):.0f} {cy + ry * math.sin(a2):.0f}"
        return f'<path d="{d}Z" fill="{col}" stroke="{ln}" stroke-width="9" stroke-linejoin="round"/>'
    out = shag(0, 70, 150, 130, 18, 30, c["fill"], c["line"])                 # the big pad's fur
    out += "".join(shag(x, y, 62, 66, 10, 20, c["fill"], c["line"]) for x, y in ((-150, -110), (-55, -175), (55, -175), (150, -110)))   # the toes' fur
    pads = ('<path d="M-80 90 C-90 20 -40 0 0 30 C40 0 90 20 80 90 C70 140 -70 140 -80 90Z" fill="#e8a0a8"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="34" fill="#e8a0a8"/>' for x, y in ((-150, -110), (-55, -175), (55, -175), (150, -110))))
    fur = "".join(f'<path d="M{x} {y} q{dx} {dy} {2 * dx} {2 * dy}" stroke="{c["fur"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                  for x, y, dx, dy in ((-70, 40, 18, 14), (70, 40, -18, 14), (-40, 110, 14, -16), (40, 110, -14, -16), (0, 20, 0, 22), (-70, 120, 22, 4), (70, 120, -22, 4),
                                       (-170, -90, 14, -18), (-130, -130, 10, 18), (-75, -160, 16, -6), (-35, -195, 8, 18), (35, -195, -8, 18), (75, -160, -16, -6),
                                       (130, -130, -10, 18), (170, -90, -14, -18)))
    return f'<g id="{p}">{out}{pads}{fur}</g>'


def feetboard(p):
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#ffe6a8"/>'
    sand = (f'<path d="M{-W / 2} 120 C-300 90 300 150 {W / 2} 110 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#e9b96a"/>'
            f'<path d="M{-W / 2} 230 C-200 210 200 260 {W / 2} 220" stroke="#dda552" stroke-width="16" fill="none"/>')
    heat = (f'<g id="{p}-heat">' + "".join(f'<path d="M{x} 110 q20 -26 0 -52 q-20 -26 0 -52" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>'
                                           for x in (-560, -470, -380, 380, 470, 560)) + '</g>')
    fox = f'<g id="{p}-fox" transform="translate(-430 330) scale(.5)">{A12.fennec(p + "fx")}</g>'
    paw = f'<g id="{p}-paw" transform="translate(170 -10) rotate(-6) scale(1.12)">{furry_paw(p + "pw")}</g>'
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
