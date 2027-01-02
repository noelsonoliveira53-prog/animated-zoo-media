"""Pictures for zc_ep20 "Why Does a Hedgehog Have Spikes?" (Night forest week, Nov 29 2026). New kinds and props only: no character, place or older
prop is drawn differently (Hazel is art2.hedgehog as it is; her curled-up ball is art_za_ep19.hogball as it is; the night places are art_za_ep17's).

Kinds (registered into art2.RIGS, kit.PT, kit.BOX):
  "hoglet"   a young hedgehog: art2.hedgehog's drawing with white spines (the first spines of a baby are white). Used small (scale .4-.5).
Props:
  spine_big(p)  ONE spine, very big, lying across the board: cream with a brown band round the middle (Wildlife Online), the thick end cut open so
                the hollow inside shows (#<p>-hole). Anchored at its middle; about 1000 wide, 200 tall.
  straw(p)      a striped drinking straw, its end open (#<p>-end). Anchored at its middle; about 760 wide.
  hairnail(p)   a board card: a child's hand with its fingernails (#<p>-nail) and a lock of hair (#<p>-hair). Anchored at its middle; 1000 x 520.
  drawbag(p)    a little cloth bag with a drawstring, open (#<p>-open) and pulled shut (#<p>-shut), an arrow between. Anchored at the middle of its
                foot; about 900 wide, 380 tall.
  newborn(p)    a newborn hoglet: pink, smooth, eyes shut, little white bumps where the spines are still under the skin (#<p>-bumps).
                Anchored at its foot, in hedgehog units (about 470 wide, 260 tall at scale 1).
  regrow(p)     a board picture: a strip of Hazel's back, one old spine lying on the ground (#<p>-old), a little new spine growing (#<p>-new) and an up
                arrow (#<p>-arrow). Anchored at the middle of its foot; about 900 wide, 420 tall.
"""
import math
import art, art2, kit
from art import INK

HOGLET = {"spine": "#f3eee2", "dark": "#cfc6b2", "face": "#f6dfc0", "line": "#3f2a1a"}
art2.RIGS["hoglet"] = dict(art2.RIGS["hedgehog"], build=lambda p: art2.hedgehog(p, HOGLET))
kit.PT["hoglet"] = dict(kit.PT["hedgehog"])
kit.BOX["hoglet"] = kit.BOX["hedgehog"]

CREAM, BAND, LINE = "#f7ecd2", "#7a4e2c", "#3f2a1a"


def spine_big(p):
    body = "M-500 -40 C-300 -60 200 -40 470 -6 Q500 0 470 6 C200 40 -300 60 -500 40 Z"
    band = '<path d="M-90 -50 L120 -36 L120 36 L-90 50Z" fill="%s"/>' % BAND
    tubes = "".join(f'<path d="M-470 {y} C-200 {y * .9:.0f} 200 {y * .5:.0f} 440 {y * .15:.0f}" stroke="#e4d4b0" stroke-width="5" fill="none"/>' for y in (-22, 0, 22))
    hole = (f'<g id="{p}-hole"><ellipse cx="-500" cy="0" rx="26" ry="42" fill="{CREAM}" stroke="{LINE}" stroke-width="9"/>'
            f'<ellipse cx="-500" cy="0" rx="14" ry="26" fill="#2b1d12"/></g>')
    return (f'<g id="{p}"><g transform="rotate(-8)"><path d="{body}" fill="{CREAM}" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<g id="{p}-band">{band}</g>{tubes}<path d="M-480 -30 C-200 -46 160 -30 430 -8" stroke="#fff" stroke-width="8" fill="none" opacity=".6"/>{hole}</g></g>')


def straw(p):
    stripes = "".join(f'<path d="M{x} -34 L{x + 46} -34 L{x + 76} 34 L{x + 30} 34Z" fill="#ff7aa2"/>' for x in range(-360, 340, 92))
    return (f'<g id="{p}"><g transform="rotate(-8)"><defs><clipPath id="{p}-c"><rect x="-380" y="-34" width="760" height="68" rx="10"/></clipPath></defs>'
            f'<rect x="-380" y="-34" width="760" height="68" rx="10" fill="#fff"/><g clip-path="url(#{p}-c)">{stripes}</g>'
            f'<rect x="-380" y="-34" width="760" height="68" rx="10" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<g id="{p}-end"><ellipse cx="-380" cy="0" rx="18" ry="34" fill="#fff" stroke="{INK}" stroke-width="8"/><ellipse cx="-380" cy="0" rx="9" ry="20" fill="#3a2a2a"/></g></g></g>')


def hairnail(p):
    skin, nail = "#f5c9a6", "#ffd9e0"
    fingers = "".join(f'<rect x="{x}" y="-170" width="74" height="250" rx="37" fill="{skin}" stroke="{INK}" stroke-width="9"/>' for x in (-380, -296, -212))
    nails = "".join(f'<rect x="{x + 14}" y="-160" width="46" height="56" rx="20" fill="{nail}" stroke="{INK}" stroke-width="6"/>' for x in (-380, -296, -212))
    palm = f'<path d="M-400 30 L-120 30 L-110 200 L-410 200Z" fill="{skin}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
    thumb = f'<rect x="-150" y="-30" width="70" height="170" rx="35" fill="{skin}" stroke="{INK}" stroke-width="9" transform="rotate(30 -115 60)"/>'
    hair = "".join(f'<path d="M{x} -180 C{x + 60} -100 {x - 60} -20 {x} 60 C{x + 60} 140 {x - 40} 180 {x + 10} 220" stroke="#8a5a34" stroke-width="16" fill="none" stroke-linecap="round"/>'
                   for x in (180, 230, 280, 330))
    tie = f'<rect x="160" y="-200" width="190" height="34" rx="16" fill="#ff7aa2" stroke="{INK}" stroke-width="7"/>'
    card = '<rect x="-500" y="-260" width="1000" height="520" rx="50" fill="#fffaf0" stroke="%s" stroke-width="12"/>' % INK
    return f'<g id="{p}">{card}<g id="{p}-nail">{palm}{fingers}{thumb}{nails}</g><g id="{p}-hair">{hair}{tie}</g></g>'


def _bag(x, shut):
    cloth, dark = "#8fc9ff", "#5a9ad6"
    if shut:
        body = f'<path d="M{x - 150} 0 C{x - 170} -170 {x - 60} -250 {x - 26} -270 L{x + 26} -270 C{x + 60} -250 {x + 170} -170 {x + 150} 0Z" fill="{cloth}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
        top = (f'<path d="M{x - 40} -300 L{x - 26} -270 L{x + 26} -270 L{x + 40} -300Z" fill="{cloth}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
               f'<path d="M{x - 30} -268 q-60 20 -70 60 M{x + 30} -268 q60 20 70 60" stroke="#ff7aa2" stroke-width="10" fill="none" stroke-linecap="round"/>')
    else:
        body = f'<path d="M{x - 150} 0 C{x - 180} -120 {x - 170} -240 {x - 150} -300 L{x + 150} -300 C{x + 170} -240 {x + 180} -120 {x + 150} 0Z" fill="{cloth}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
        top = (f'<ellipse cx="{x}" cy="-300" rx="150" ry="34" fill="{dark}" stroke="{INK}" stroke-width="9"/>'
               f'<path d="M{x - 150} -290 q150 40 300 0" stroke="#ff7aa2" stroke-width="10" fill="none"/>')
    return body + top


def drawbag(p):
    arrow = f'<path d="M-90 -150 L60 -150 L60 -190 L130 -130 L60 -70 L60 -110 L-90 -110Z" fill="#ffd34d" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    return f'<g id="{p}"><g id="{p}-open">{_bag(-300, False)}</g>{arrow}<g id="{p}-shut">{_bag(330, True)}</g></g>'


def newborn(p):
    pink, ln = "#f7b9c0", "#7a4a4a"
    dome = "M-230 -60 C-220 -200 40 -250 150 -150 C180 -110 170 -70 150 -44 Q-40 -10 -230 -60Z"
    bumps = "".join(f'<circle cx="{-180 + k * 44}" cy="{-110 - 60 * math.sin(k * .38):.0f}" r="9" fill="#fff" opacity=".95"/>' for k in range(8))
    bumps += "".join(f'<circle cx="{-150 + k * 46}" cy="{-80 - 40 * math.sin(k * .42):.0f}" r="7" fill="#fff" opacity=".9"/>' for k in range(7))
    head = (f'<path d="M110 -170 C190 -170 260 -110 290 -70 C296 -56 284 -46 268 -46 C200 -40 130 -44 100 -60Z" fill="{pink}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="286" cy="-66" r="14" fill="#c9667d"/><path d="M168 -112 q16 12 32 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<circle cx="140" cy="-150" r="20" fill="{pink}" stroke="{ln}" stroke-width="7"/><ellipse cx="206" cy="-82" rx="13" ry="8" fill="#ff8fb1" opacity=".7"/>')
    legs = "".join(f'<ellipse cx="{x}" cy="-12" rx="30" ry="16" fill="{pink}" stroke="{ln}" stroke-width="7"/>' for x in (-140, -80, 60, 120))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="230" ry="14" fill="#000" opacity=".12"/>{legs}'
            f'<path d="{dome}" fill="{pink}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/><g id="{p}-bumps">{bumps}</g>{head}</g>')


def regrow(p):
    """A strip of Hazel's spiny back on the earth: one old spine lies on the ground, a short new one grows where it was, an up arrow."""
    ground = f'<path d="M-480 0 L480 0 L480 90 Q0 120 -480 90Z" fill="#9a6a3c" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    back = f'<path d="M-460 0 C-380 -150 380 -150 460 0Z" fill="#6a4429" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
    sp = []
    for k in range(17):
        x = -400 + k * 50
        if k == 8: continue                                  # the gap where the new spine grows
        yb = -105 * math.sin((x + 460) / 920 * math.pi) + 20
        sp.append(f'<g transform="translate({x} {yb:.0f}) rotate({-28 + k * 1.2:.0f})"><path d="M0 0 L0 -150" stroke="{LINE}" stroke-width="26" stroke-linecap="round"/>'
                  f'<path d="M0 0 L0 -150" stroke="{CREAM}" stroke-width="16" stroke-linecap="round"/><path d="M0 -60 L0 -95" stroke="{BAND}" stroke-width="16"/></g>')
    new = (f'<g id="{p}-new"><g transform="translate(0 -85) rotate(-18)"><path d="M0 0 L0 -60" stroke="{LINE}" stroke-width="26" stroke-linecap="round"/>'
           f'<path d="M0 0 L0 -60" stroke="#fff6dc" stroke-width="16" stroke-linecap="round"/></g></g>')
    arrow = f'<g id="{p}-arrow"><path d="M30 -170 L30 -270 L0 -270 L50 -340 L100 -270 L70 -270 L70 -170Z" fill="#7be07b" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>'
    lying = (f'<g id="{p}-old"><g transform="translate(-180 55) rotate(-4)"><rect x="-150" y="-14" width="300" height="28" rx="14" fill="{CREAM}" stroke="{LINE}" stroke-width="7"/>'
             f'<rect x="-20" y="-14" width="56" height="28" fill="{BAND}"/></g></g>')
    return f'<g id="{p}">{ground}{"".join(sp)}{back}{new}{arrow}{lying}</g>'
