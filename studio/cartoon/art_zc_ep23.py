"""Pictures for zc_ep23 "Why Do Sheep Chew and Chew?" (Farm week, Dec 1 2026). New props only: no character, place or older prop is drawn
differently (Clover is art2.lamb as it is; Mama, Woolly and Daisy are art_za_ep16's sheep as they are; meadow, barn and farm as they are).

Props:
  grass_bite(p)  a little bunch of grass blades sticking out to the right (grass in a mouth). Anchored at its left end (put it at a mouth); 150 x 90.
  cud(p)         a soft green ball of chewed grass ("cud"), with blade lines. Anchored at its middle; radius 46.
  cudtrip(p)     the board picture of where the cud goes: Clover drawn big (art2.lamb as it is) with a light see-through tummy circle and a dashed
                 orange arrow from the tummy up the neck to the mouth. Anchored like the lamb (feet middle). At scale k on (X, Y): tummy at
                 (X - 10k, Y - 210k), mouth at (X + 290k, Y - 292k). The cud ball (-cud, radius 40) starts in the tummy: tween it x +300, y -82 (local units) to reach the mouth.
  stomach(p)     the four-part tummy: one BIG green part (the rumen, -c1) and three smaller parts (-c2 orange, -c3 blue, -c4 pink), joined by a tube
                 coming down from the top (-tube); tiny smiling helpers inside the rumen (-mic, hidden until shown). Anchored at its middle; 640 x 440.
  teeth(p)       a sheep's mouth seen from the front: a pink pad on top (-pad, no teeth up there) and a row of eight little bottom front teeth (-low).
                 Anchored at its middle; 520 x 380.
  molars(p)      big back teeth seen from the side: three on top, three on the bottom (-bot) with bits of green grass between. Anchored at its
                 middle; 520 x 340.
"""
import art2
from art import INK

G1, G2, G3 = "#4fae4a", "#6cc070", "#8fd07a"


def grass_bite(p):
    bl = [(0, 0, 150, -40, G1), (0, 6, 140, 10, G2), (0, 10, 120, 50, G1), (0, -4, 110, -70, G3), (0, 4, 96, 70, G2)]
    s = "".join(f'<path d="M{x0} {y0} Q{x1 * .55:.0f} {(y0 + y1) / 2 - 10:.0f} {x1} {y1}" stroke="{INK}" stroke-width="24" fill="none" stroke-linecap="round"/>' for x0, y0, x1, y1, c in bl)
    s += "".join(f'<path d="M{x0} {y0} Q{x1 * .55:.0f} {(y0 + y1) / 2 - 10:.0f} {x1} {y1}" stroke="{c}" stroke-width="13" fill="none" stroke-linecap="round"/>' for x0, y0, x1, y1, c in bl)
    return f'<g id="{p}">{s}</g>'


def _ball(r=46):
    return (f'<circle r="{r}" fill="{G2}" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M{-r * .6:.0f} {-r * .2:.0f} q{r * .4:.0f} {-r * .3:.0f} {r * .8:.0f} {-r * .1:.0f} M{-r * .5:.0f} {r * .3:.0f} q{r * .5:.0f} {-r * .2:.0f} {r:.0f} 0 '
            f'M{-r * .2:.0f} {-r * .6:.0f} q{r * .3:.0f} {r * .1:.0f} {r * .5:.0f} {r * .4:.0f}" stroke="#3a8a4c" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{-r * .35:.0f}" cy="{-r * .45:.0f}" rx="{r * .22:.0f}" ry="{r * .13:.0f}" fill="#fff" opacity=".55"/>')


def cud(p):
    return f'<g id="{p}">{_ball()}</g>'


def cudtrip(p):
    lamb = art2.lamb(p + "-lamb")
    tummy = f'<circle cx="-10" cy="-210" r="96" fill="#fff6d6" stroke="#e8a000" stroke-width="9" stroke-dasharray="20 14"/>'
    arrow = ('<path d="M10 -280 C60 -360 160 -390 238 -330" stroke="#ff8a3d" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="34 22"/>'
             '<path d="M214 -364 L250 -322 L198 -310" stroke="#ff8a3d" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    ball = f'<g transform="translate(-10 -210)"><g id="{p}-cud">{_ball(40)}</g></g>'
    return f'<g id="{p}">{lamb}{tummy}<g id="{p}-arrow">{arrow}</g>{ball}</g>'


def _blob(d, col, dark):
    return f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{dark}" stroke-width="5" opacity=".0"/>'


def stomach(p):
    tube = f'<g id="{p}-tube"><path d="M70 -300 C70 -200 46 -150 20 -128" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M70 -300 C70 -200 46 -150 20 -128" stroke="#f3a9b8" stroke-width="26" fill="none" stroke-linecap="round"/></g>'
    c1 = f'<g id="{p}-c1">' + _blob("M-300 -20 C-310 -150 -180 -200 -60 -170 C40 -150 60 -60 40 40 C20 150 -120 200 -220 160 C-290 130 -296 60 -300 -20Z", "#8fd07a", "#3a8a4c") + '</g>'
    c2 = f'<g id="{p}-c2">' + '<circle cx="110" cy="-110" r="70" fill="#ffc46b" stroke="' + INK + '" stroke-width="11"/></g>'
    c3 = f'<g id="{p}-c3">' + '<circle cx="190" cy="10" r="74" fill="#74c0fc" stroke="' + INK + '" stroke-width="11"/></g>'
    c4 = f'<g id="{p}-c4">' + _blob("M100 110 C150 70 260 80 300 140 C330 190 290 230 230 220 C170 210 120 220 90 190 C70 160 74 130 100 110Z", "#ff9fb8", "#c9667d") + '</g>'
    shine = '<ellipse cx="-200" cy="-80" rx="40" ry="22" fill="#fff" opacity=".5"/>'
    mic = "".join(f'<g transform="translate({x} {y})"><circle r="17" fill="{c}" stroke="{INK}" stroke-width="5"/><circle cx="-5" cy="-3" r="3" fill="{INK}"/>'
                  f'<circle cx="5" cy="-3" r="3" fill="{INK}"/><path d="M-6 5 q6 6 12 0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
                  for x, y, c in ((-210, 10, "#ffe066"), (-140, -90, "#b197fc"), (-90, 50, "#ffa8a8"), (-40, -60, "#63e6be"), (-170, 100, "#74c0fc"), (-30, 40, "#ffd8a8"),
                                  (-240, -60, "#63e6be"), (-110, 120, "#ffe066")))
    return f'<g id="{p}">{tube}{c1}{shine}{c2}{c3}{c4}<g id="{p}-mic" opacity="0">{mic}</g></g>'


def teeth(p):
    face = f'<ellipse cx="0" cy="20" rx="260" ry="190" fill="#f7efe2" stroke="{INK}" stroke-width="12"/>'
    mouth = f'<path d="M-170 -10 Q0 -40 170 -10 Q150 130 0 140 Q-150 130 -170 -10Z" fill="#7a2e3c" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
    pad = f'<g id="{p}-pad"><path d="M-180 -20 Q0 -70 180 -20 Q170 30 0 24 Q-170 30 -180 -20Z" fill="#f29bb0" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>' \
          '<path d="M-110 -18 Q0 -40 110 -18" stroke="#ffd0dc" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
    low = f'<g id="{p}-low">' + "".join(f'<rect x="{-136 + k * 35}" y="{44 + abs(k - 3.5) * 6:.0f}" width="30" height="{80 - abs(k - 3.5) * 5:.0f}" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
                                         for k in range(8)) + '</g>'
    lip = f'<path d="M-170 120 Q0 190 170 120" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}">{face}{mouth}{pad}{low}{lip}</g>'


def molars(p):
    def tooth(x, top):
        if top:   # gum at y -100, chewing edge (cusps) at y -8
            d = f"M{x - 66} -100 L{x - 66} -20 L{x - 33} -8 L{x} -20 L{x + 33} -8 L{x + 66} -20 L{x + 66} -100Z"
        else:     # gum at y 100, chewing edge at y 8
            d = f"M{x - 66} 100 L{x - 66} 20 L{x - 33} 8 L{x} 20 L{x + 33} 8 L{x + 66} 20 L{x + 66} 100Z"
        return f'<path d="{d}" fill="#fffaf0" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
    gum = (f'<rect x="-260" y="-170" width="520" height="76" rx="30" fill="#f29bb0" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="-260" y="94" width="520" height="76" rx="30" fill="#f29bb0" stroke="{INK}" stroke-width="10"/>')
    top = "".join(tooth(x, True) for x in (-160, 0, 160))
    bot = "".join(tooth(x, False) for x in (-160, 0, 160))
    grass = "".join(f'<path d="M{x} {y} l44 -6" stroke="{G1}" stroke-width="12" stroke-linecap="round"/>' for x, y in ((-210, -2), (-70, 4), (70, -3), (150, 5), (-130, 6)))
    return f'<g id="{p}"><rect x="-260" y="-170" width="520" height="340" rx="40" fill="#7a2e3c" stroke="{INK}" stroke-width="10"/>{top}{grass}<g id="{p}-bot">{gum[gum.index("<rect", 10):]}{bot}</g>{gum[:gum.index("<rect", 10)]}</g>'
