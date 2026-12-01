"""Pictures for zc_ep24 "Can Sheep See Behind Them?" (Farm week, Dec 1 2026). New props only: no character, place or older prop is drawn
differently (Clover is art2.lamb as it is; Mama, Woolly and Daisy are art_za_ep16's sheep as they are; meadow, barn and farm as they are).

Props:
  seemap(p)    a board: Clover seen from above (woolly body, head to the RIGHT, one eye on each side of the head, -eyes), inside a big pale-yellow
               fan (-fan) that goes almost all the way round her, with a small grey wedge right behind her tail (-gap: the spot she cannot see)
               and a little bluebird at the back left, inside the fan (-bird). Anchored at the middle of Clover's body; fan radius 300 (600 x 600).
  eye(p)       a sheep's eye very close: amber eye in a cream face patch with lashes, a dark, wide, flat rectangle pupil (-pup, 240 x 66),
               four little star dots on the pupil's corners (-k1..-k4, hidden until shown). Anchored at the middle; 620 x 400.
  headdown(p)  a board: a big lamb head from the side, looking right (art2.LAMB colours), over a strip of grass. The head (-head) turns down
               around the neck (rotation +38, svgOrigin "-120 40"); its pupil (-pup, wide and flat, with a dashed level line -line, hidden) turns
               the other way around the eye (svgOrigin "40 -100") so it stays flat. Anchored at the middle; about 640 x 520.
"""
import math
from art import INK
from art2 import LAMB

FAN, GAPC, AMBER = "#fff1a8", "#d9d9e3", "#e3a43a"


def _wedge(r, a0, a1):      # a filled sector from angle a0 to a1 (degrees, 0 = right, clockwise, SVG y down), going the positive way
    big = 1 if (a1 - a0) % 360 > 180 else 0
    x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0)); x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
    return f"M0 0 L{x0:.0f} {y0:.0f} A{r} {r} 0 {big} 1 {x1:.0f} {y1:.0f}Z"


def _bird(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="34" ry="28" fill="#5aa9f0" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M30 -4 l22 6 l-22 6Z" fill="#ffb02e" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="12" cy="-8" r="6" fill="{INK}"/><path d="M-20 0 q-14 -22 -30 -6" fill="#3f8fd8" stroke="{INK}" stroke-width="6"/></g>')


def seemap(p):
    ln = LAMB["line"]
    fan = (f'<g id="{p}-fan"><path d="{_wedge(300, 200, 160)}" fill="{FAN}" stroke="#f0a020" stroke-width="10" stroke-dasharray="26 16" stroke-linejoin="round"/>'
           '<path d="M0 0 m-210 0" />' + "".join(f'<path d="M{150 * math.cos(math.radians(a)):.0f} {150 * math.sin(math.radians(a)):.0f} l{40 * math.cos(math.radians(a)):.0f} {40 * math.sin(math.radians(a)):.0f}" '
                                                    f'stroke="#f0b840" stroke-width="10" stroke-linecap="round"/>' for a in range(-120, 121, 40)) + '</g>')
    gap = f'<g id="{p}-gap"><path d="{_wedge(300, 160, 200)}" fill="{GAPC}" stroke="#9a9ab0" stroke-width="8" stroke-dasharray="14 10" stroke-linejoin="round"/></g>'
    puffs = [(-110, -40, 52), (-60, -66, 56), (0, -66, 56), (40, -40, 50), (-110, 40, 52), (-60, 66, 56), (0, 66, 56), (40, 40, 50), (-40, 0, 76), (-140, 0, 46)]
    sh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in puffs)
    body = f'<g fill="{ln}" stroke="{ln}" stroke-width="16" stroke-linejoin="round">{sh}</g><g fill="{LAMB["wool"]}">{sh}</g>'
    ears = "".join(f'<ellipse cx="96" cy="{s * 58}" rx="34" ry="16" transform="rotate({s * 30} 96 {s * 58})" fill="{LAMB["face"]}" stroke="{ln}" stroke-width="7"/>' for s in (-1, 1))
    head = (f'<ellipse cx="128" cy="0" rx="70" ry="52" fill="{LAMB["face"]}" stroke="{ln}" stroke-width="8"/>'
            f'<circle cx="104" cy="0" r="34" fill="{LAMB["wool"]}" stroke="{ln}" stroke-width="6"/>'
            f'<ellipse cx="196" cy="0" rx="10" ry="16" fill="#e88aa0"/>')
    eyes = f'<g id="{p}-eyes">' + "".join(f'<ellipse cx="140" cy="{s * 50}" rx="22" ry="14" fill="{AMBER}" stroke="{ln}" stroke-width="6"/>'
                                          f'<rect x="128" y="{s * 50 - 4}" width="24" height="8" rx="3" fill="{INK}"/>' for s in (-1, 1)) + '</g>'
    bird = f'<g id="{p}-bird">{_bird(-190, -190, 1.1)}</g>'
    return f'<g id="{p}">{fan}{gap}{bird}{ears}{body}{head}{eyes}</g>'


def eye(p):
    patch = f'<ellipse cx="0" cy="0" rx="310" ry="200" fill="{LAMB["face"]}" stroke="{INK}" stroke-width="12"/>'
    alm = "M-250 0 Q-120 -150 0 -150 Q140 -150 250 0 Q140 140 0 140 Q-120 140 -250 0Z"
    ball = (f'<path d="{alm}" fill="{AMBER}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>'
            f'<path d="M-170 -40 Q-80 -110 30 -112" stroke="#f6c870" stroke-width="18" fill="none" stroke-linecap="round" opacity=".8"/>')
    pup = f'<g id="{p}-pup"><rect x="-120" y="-33" width="240" height="66" rx="12" fill="#2b2233"/></g>'
    shine = '<ellipse cx="-60" cy="-56" rx="30" ry="18" fill="#fff" opacity=".85"/><circle cx="70" cy="50" r="10" fill="#fff" opacity=".6"/>'
    lash = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
                   for x, y, dx, dy in ((-160, -104, -26, -44), (-70, -140, -12, -50), (30, -150, 6, -52), (130, -126, 22, -48)))
    ks = "".join(f'<g id="{p}-k{n + 1}" opacity="0"><circle cx="{x}" cy="{y}" r="20" fill="#ffd43b" stroke="{INK}" stroke-width="6"/></g>'
                 for n, (x, y) in enumerate(((-120, -33), (120, -33), (120, 33), (-120, 33))))
    return f'<g id="{p}">{patch}{lash}{ball}{pup}{shine}{ks}</g>'


def headdown(p):
    ln = LAMB["line"]
    ground = (f'<rect x="-330" y="230" width="660" height="70" rx="30" fill="#7cc66b" stroke="{INK}" stroke-width="10"/>'
              + "".join(f'<path d="M{x} 236 l{-10 + (x % 3) * 8} -40" stroke="#3f9a4a" stroke-width="12" stroke-linecap="round"/>' for x in range(-300, 301, 46)))
    body = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LAMB["wool"]}" stroke="{ln}" stroke-width="10"/>' for x, y, r in ((-290, 140, 92), (-230, 70, 86), (-180, 150, 84)))
    ear = f'<ellipse cx="-70" cy="-120" rx="70" ry="30" transform="rotate(28 -70 -120)" fill="{LAMB["face"]}" stroke="{ln}" stroke-width="9"/>'
    face = (f'<ellipse cx="60" cy="-60" rx="180" ry="140" fill="{LAMB["face"]}" stroke="{ln}" stroke-width="12"/>'
            f'<ellipse cx="200" cy="-10" rx="60" ry="46" fill="{LAMB["face"]}"/>'
            f'<path d="M210 -40 l26 0 l-13 18Z" fill="#e88aa0" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M190 20 q20 18 40 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LAMB["wool"]}" stroke="{ln}" stroke-width="9"/>' for x, y, r in ((-40, -180, 60), (40, -200, 66), (120, -180, 54))))
    eyeb = (f'<path d="M-30 -100 Q5 -150 40 -150 Q80 -150 110 -100 Q80 -56 40 -56 Q5 -56 -30 -100Z" fill="{AMBER}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    pup = (f'<g id="{p}-pup"><g id="{p}-line" opacity="0"><path d="M-170 -100 L250 -100" stroke="#ff8a3d" stroke-width="10" stroke-dasharray="26 16" stroke-linecap="round"/></g>'
           f'<rect x="6" y="-113" width="68" height="26" rx="6" fill="#2b2233"/><circle cx="18" cy="-124" r="8" fill="#fff" opacity=".85"/></g>')
    neck = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LAMB["wool"]}" stroke="{ln}" stroke-width="10"/>' for x, y, r in ((-150, 50, 78), (-90, -10, 76)))
    head = f'<g id="{p}-head">{neck}{ear}{face}{eyeb}{pup}</g>'
    return f'<g id="{p}">{ground}{body}{head}</g>'


def headdown_low(p):        # the same board with the head already down and the pupil flat, line showing (for a thumbnail)
    return (headdown(p).replace(f'id="{p}-head"', f'id="{p}-head" transform="rotate(38 -120 40)"')
            .replace(f'id="{p}-pup"', f'id="{p}-pup" transform="rotate(-38 40 -100)"').replace(f'id="{p}-line" opacity="0"', f'id="{p}-line"'))
