"""Pictures for za_ep42 "Who Has a Long Swirly Tooth in the Sea?" (Arctic week, Dec 8 2026). New place and props only: no character, place or
older prop is drawn differently (Poppy is art2 "bear", the ice edge is art_za_ep34's "iceedge" / "iceedge_eve", the sea seen from the side is
art_zc_ep27's "arctic_sea" with its sea_glass, the snowy shore is art2 "arctic", water_front and splash are art_zc_ep13's).

The narwhal is drawn from what was read on Dec 8 2026 (quotes in episodes/za_ep42.py): "adults are a mottled gray" (WWF), "a black and white
mottled skin pattern and are white underneath" (NOAA Ocean Explorer); the tusk is "a single long, straight tooth (or tusk) that protrudes ...
out of the upper left jaw" and "grows in a counterclockwise spiral" (NOAA). So: a grey whale with darker spots on its back and a white
underside, one long straight cream tusk from the front of the upper jaw with slanted spiral grooves all along it. No back fin is drawn (a
back fin is not named on any page read today; none is drawn rather than one invented). Flippers, tail flukes, the eye and the smile are
cartoon parts drawn from general knowledge of whales, not read today.

Place:
  icewall      the ice edge (art_za_ep34's picture) with a tall wall of blue ice on the left that leans out over the shelf (its underside at
               about y 380 between x 470 and 700): icicles hang there (the `icicles` prop).
Props (each anchored as written; props are drawn IN FRONT of the actors):
  narwhal(p, tilt)  the whole narwhal, side view, facing LEFT, about 800 long with the tusk another 430; anchored at the middle of its body.
                    Parts: -body, -tusk, -eye, -flip (flipper), -tail. `tilt` turns it head-up round its middle.
  narup(p)          the narwhal coming up out of the sea, head and tusk up (65 degrees): everything below y 0 (the water line) is cut off, with
                    ripple rings on the water in front. -in is the part that rises and sinks (GSAP y: 0 = head and tusk out, UP_TUSK = only
                    the tusk out, UP_GONE = all under), -bob for a little bob. Anchored on the water line under the head.
  tuskbig(p)        the tusk alone, lying level, 1200 long, big: five spiral grooves -g0..-g4 (to count) ; anchored at its middle.
  icicles(p)        five icicles hanging from y 0 (-i0..-i4) and one drop (-d) under the longest; about 260 wide, 230 tall.
  stick(p)          a brown stick floating flat on the water, with two ripple lines; about 360 long, anchored at the water line.
  fish(p)           a little silver fish, side view facing right, about 150 long; anchored at its middle.
  tooth(p)          a white tooth (the picture-book kind: a crown and two roots) with a shine, about 260 x 320; anchored at its middle.
  swirlarrow(p)     a round-and-round arrow (a spiral line with an arrow head), about 300 across; anchored at its middle.
  seacard(p)        a picture card of the cold sea: pale sky, white ice hills, blue water with floating ice; 900 x 520, anchored at its middle.
  tusk_thumb(p)     for the thumbnail: the tusk and the top of the head out of the water, big, strong outlines, with splashes of white.
"""
import math
import art
import art_za_ep34 as A34

INKB = "#33475c"          # the narwhal's outline (a dark blue-grey)
GREY, SPOT, BELLY = "#9fb1c4", "#6f8399", "#f6fafd"
TUSK, TUSK_L, TUSK_G = "#fff1cf", "#8a6a3a", "#c9a25e"
UP_TUSK, UP_GONE = 380, 800


def _tusk(x0, y0, L, w, n=7, lw=9):
    """A straight tusk from its base at (x0, y0) pointing LEFT, L long, w wide at the base, with n slanted spiral grooves."""
    cone = f'<path d="M{x0} {y0 - w / 2} L{x0 - L} {y0 - 3} Q{x0 - L - 10} {y0} {x0 - L} {y0 + 3} L{x0} {y0 + w / 2}Z" fill="{TUSK}" stroke="{TUSK_L}" stroke-width="{lw}" stroke-linejoin="round"/>'
    gr = ""
    for k in range(n):
        f = (k + .6) / (n + .4); x = x0 - L * f; h = (w / 2) * (1 - f) + 2; d = 16 + 12 * (1 - f)
        gr += f'<path d="M{x + d:.0f} {y0 - h:.0f} Q{x:.0f} {y0:.0f} {x - d:.0f} {y0 + h:.0f}" stroke="{TUSK_G}" stroke-width="{max(4, lw - 3)}" fill="none" stroke-linecap="round"/>'
    return cone + gr


def _whale(p, lw=10):
    body = ("M-390 -6 C-392 -96 -300 -150 -150 -150 C60 -150 230 -96 338 -30 C372 -66 420 -96 470 -92 C462 -50 448 -20 420 2 "
            "C448 26 462 60 468 98 C420 100 370 66 338 32 C230 84 60 112 -150 104 C-300 98 -388 70 -390 -6Z")
    belly = "M-386 20 C-300 60 -150 80 0 74 C140 70 250 50 330 22 C230 84 60 112 -150 104 C-300 98 -380 74 -386 20Z"
    spots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{SPOT}" opacity=".75"/>' for x, y, a, b in
                    ((-200, -112, 26, 14), (-120, -84, 18, 11), (-40, -118, 30, 15), (50, -80, 20, 12), (130, -100, 26, 13), (210, -62, 18, 10),
                     (-280, -96, 16, 10), (-10, -52, 14, 9), (270, -30, 14, 8), (-90, -130, 14, 8)))
    flip = f'<path id="{p}-flip" d="M-196 70 C-190 120 -150 160 -96 168 C-104 130 -116 96 -130 74Z" fill="{GREY}" stroke="{INKB}" stroke-width="{lw}" stroke-linejoin="round"/>'
    eye = (f'<g id="{p}-eye"><circle cx="-296" cy="-22" r="17" fill="#22303f"/><circle cx="-301" cy="-28" r="6" fill="#fff"/></g>'
           f'<path d="M-384 24 C-360 44 -326 48 -300 38" stroke="{INKB}" stroke-width="{lw - 2}" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-262" cy="14" rx="24" ry="13" fill="#ff9db0" opacity=".55"/>')
    return (f'<g id="{p}-tusk">{_tusk(-372, -34, 430, 54, 7, lw - 1)}</g>'
            f'<g id="{p}-body"><path d="{body}" fill="{GREY}" stroke="{INKB}" stroke-width="{lw}" stroke-linejoin="round"/><path d="{belly}" fill="{BELLY}"/>'
            f'<path d="{body}" fill="none" stroke="{INKB}" stroke-width="{lw}" stroke-linejoin="round"/>{spots}{eye}</g>{flip}')


def narwhal(p, tilt=0): return f'<g id="{p}"><g transform="rotate({tilt})">{_whale(p)}</g></g>'


def _ripples(w=1.0, col="#ffffff"):
    return ("".join(f'<ellipse cx="0" cy="{y}" rx="{rx * w:.0f}" ry="{ry}" fill="none" stroke="{col}" stroke-width="9" opacity="{o}"/>' for y, rx, ry, o in ((6, 150, 20, .9), (10, 250, 32, .55)))
            + f'<ellipse cx="0" cy="8" rx="{110 * w:.0f}" ry="13" fill="#5fb3e6"/>')


def narup(p, rip=1.0):
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-1400" y="-1600" width="2800" height="1606"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g id="{p}-in"><g id="{p}-bob"><g transform="rotate(65)">{_whale(p)}</g></g></g></g>'
            f'<g id="{p}-rip" transform="translate(-60 0)">{_ripples(rip)}</g></g>')


def tuskbig(p):
    L, w, n = 1200, 110, 5
    cone = f'<path d="M{L / 2} {-w / 2} L{-L / 2} -6 Q{-L / 2 - 16} 0 {-L / 2} 6 L{L / 2} {w / 2}Z" fill="{TUSK}" stroke="{TUSK_L}" stroke-width="14" stroke-linejoin="round"/>'
    gr = ""
    for k in range(n):
        x = L / 2 - 150 - k * 200; f = (L / 2 - x) / L; h = (w / 2) * (1 - f) + 3
        gr += f'<path id="{p}-g{k}" d="M{x + 46:.0f} {-h:.0f} Q{x:.0f} 0 {x - 46:.0f} {h:.0f}" stroke="{TUSK_G}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}">{cone}{gr}</g>'


def icicles(p):
    out = ""
    for k, (x, L, w) in enumerate(((-110, 130, 24), (-56, 200, 30), (0, 150, 26), (56, 230, 32), (112, 120, 22))):
        out += (f'<g id="{p}-i{k}"><path d="M{x - w} 0 L{x} {L} L{x + w} 0Z" fill="#dff2ff" stroke="#8fbfe6" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M{x - w * .35:.0f} 12 L{x - 2} {L * .6:.0f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/></g>')
    drop = f'<path id="{p}-d" d="M56 236 C70 258 72 272 56 280 C40 272 42 258 56 236Z" fill="#7cc4ff" stroke="#2c7fc1" stroke-width="5"/>'
    return f'<g id="{p}">{out}{drop}</g>'


def stick(p):
    return (f'<g id="{p}"><path d="M-180 -8 C-90 -22 60 -20 176 -10 L178 8 C60 0 -90 2 -180 12Z" fill="#9a6a3c" stroke="#5e3d1e" stroke-width="9" stroke-linejoin="round"/>'
            '<path d="M-40 -16 L-10 -52 L6 -46 L-14 -14Z" fill="#9a6a3c" stroke="#5e3d1e" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-120 -4 L-60 -8 M40 -6 L120 -2" stroke="#c48f58" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M-250 22 q40 -14 80 0 M170 24 q40 -14 80 0" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".85"/></g>')


def fish(p):
    return (f'<g id="{p}"><path d="M-70 0 L-112 -34 L-104 0 L-112 34Z" fill="#8fa9c4" stroke="{INKB}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-76 0 C-50 -44 30 -50 74 0 C30 50 -50 44 -76 0Z" fill="#c9d9ea" stroke="{INKB}" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-56 12 C-20 34 28 30 60 6" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-14 -38 L6 -58 L22 -36Z" fill="#8fa9c4" stroke="{INKB}" stroke-width="6" stroke-linejoin="round"/>'
            '<circle cx="42" cy="-8" r="9" fill="#22303f"/><circle cx="44" cy="-11" r="3" fill="#fff"/></g>')


def tooth(p):
    d = ("M-110 -110 C-110 -160 -60 -170 -30 -150 C-10 -138 10 -138 30 -150 C60 -170 110 -160 110 -110 C114 -40 96 10 84 70 "
         "C76 120 60 160 44 160 C26 160 30 90 0 90 C-30 90 -26 160 -44 160 C-60 160 -76 120 -84 70 C-96 10 -114 -40 -110 -110Z")
    return (f'<g id="{p}"><path d="{d}" fill="#ffffff" stroke="{INKB}" stroke-width="14" stroke-linejoin="round"/>'
            '<path d="M-74 -112 C-70 -132 -52 -138 -38 -130" stroke="#bfe0f7" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def swirlarrow(p, col="#ff8c2a"):
    pts = []
    for k in range(0, 56):
        a = k * .2; r = 30 + 10.5 * a; pts.append((r * math.cos(a), r * math.sin(a)))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    (x1, y1), (x0, y0) = pts[-1], pts[-3]; a = math.atan2(y1 - y0, x1 - x0); h = 46
    head = "M{:.0f} {:.0f} L{:.0f} {:.0f} L{:.0f} {:.0f}Z".format(x1 + h * math.cos(a), y1 + h * math.sin(a), x1 + h * .7 * math.cos(a + 2.2), y1 + h * .7 * math.sin(a + 2.2),
                                                             x1 + h * .7 * math.cos(a - 2.2), y1 + h * .7 * math.sin(a - 2.2))
    return f'<g id="{p}"><path d="{d}" stroke="{col}" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{head}" fill="{col}" stroke="{col}" stroke-width="10" stroke-linejoin="round"/></g>'


def seacard(p, w=900, h=520):
    inner = ('<rect x="-460" y="-270" width="920" height="300" fill="#cfeeff"/>'
             '<path d="M-460 10 L-300 -120 L-160 -20 L20 -160 L200 -10 L360 -110 L460 -30 L460 30 L-460 30Z" fill="#ffffff" stroke="#b9d6ef" stroke-width="6"/>'
             '<rect x="-460" y="20" width="920" height="260" fill="#4aa0d8"/><rect x="-460" y="20" width="920" height="60" fill="#6fbfe8"/>'
             + "".join(f'<path d="M{x} {y} q30 -26 80 -12 q50 -22 100 8 l-10 26 l-170 0Z" fill="#ffffff" stroke="#b9d6ef" stroke-width="5"/>' for x, y in ((-400, 80), (220, 60), (-80, 200), (300, 210)))
             + "".join(f'<path d="M{x} {y} q30 -12 60 0 q30 12 60 0" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y in ((-200, 110), (60, 150), (-380, 190))))
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)">{inner}</g><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36" fill="none" stroke="#7fb0d6" stroke-width="14"/></g>')


def tusk_thumb(p):
    sp = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.3:.0f}" fill="#ffffff" stroke="#7cc4ff" stroke-width="5"/>' for x, y, r in ((-190, -70, 14), (-240, -20, 10), (150, -60, 13), (210, -24, 9), (-120, -120, 9), (100, -130, 8)))
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="-1400" y="-1600" width="2800" height="1606"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><g transform="translate(0 {UP_TUSK - 40}) rotate(65)">{_whale(p, 12)}</g></g>'
            f'<g transform="translate(-60 0)">{_ripples(1.1)}</g>{sp}</g>')


def bg_icewall(p):
    far, mid, shelf = A34._iceedge(p)
    wall = ('<path d="M-500 120 L330 120 C480 130 620 200 716 350 L660 392 C610 360 540 362 500 400 L470 870 L-500 870Z" fill="#cfeaff" stroke="#8fbfe6" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M716 350 L660 392 C610 360 540 362 500 400 L470 870 L420 870 L440 380 C500 320 600 310 716 350Z" fill="#b4dcf7"/>'
            '<path d="M-300 240 L60 220 M-360 420 L-120 408 M-80 600 L200 590 M100 330 L300 322" stroke="#ffffff" stroke-width="18" stroke-linecap="round"/>')
    return far, mid, shelf + wall


art.BG["icewall"] = bg_icewall
art.PLACE["icewall"] = "the tall wall of ice at the edge of the sea ice, icicles hanging from it"
