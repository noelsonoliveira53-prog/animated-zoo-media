"""Pictures for za_ep50 "Who Blows a Fountain Out of the Sea?" (Ocean week, Dec 11 2026). New places and props only: no character, place or
older prop is drawn differently (Tula is art2.turtle with art_za_ep12's parts; the shore and the rainbow reef are art_za_ep13's and art_za_ep24's;
the sky, water line, waves and the little fish are art_za_ep12's).

The whale is drawn from what was read on Dec 11 2026 (quotes in episodes/za_ep50.py): "whales have a blowhole on the top of their head"
(National Geographic), "on top of their head" (CIMI), "the hole ... at the top of the head through which the animal breathes air" (Wikipedia);
the spout is the whale's breath, "the cloud of air and condensed water vapor that forms when a whale exhales" (NOAA Stellwagen), "what we're
actually seeing is the whale's breath" (National Geographic), not a spout of water. So: a big whale seen from the side, facing LEFT, one blowhole
on the very top of its head, and a spout drawn as a white CLOUD of breath (round puffs, soft), never as a jet of water. The colour (soft blue),
the face, the smile, the throat lines and the flukes curled up at the end of the tail are cartoon choices, not read at a source; the whale's kind
is not named in the film.

Places (split views like art_za_ep12's: the sky above the water line WL = 300, the water below; Milo stays in the AIR):
  opensea        the open blue sea, far from the reef: deep blue water with light rays, no rock, a far sandy bottom.
  opensea_eve    the same in the evening light.
Props (props are drawn IN FRONT of the actors):
  whale(p)       the whale, anchored at its BLOWHOLE (0, 0): its nose at x -430, its tail flukes to x +1090, its belly down to y +350 at scale 1.
                 Parts: -in (all of it: tween y to bring it up from the deep or take it down), -bob, -tail (the flukes, to wag: svgOrigin TAIL),
                 -lid (eyelids, hidden: show to blink), -hole (the blowhole ring, hidden: show it to point at the hole).
  spout(p)       the whale's breath: a white cloud of round puffs from (0, 0) up to about y -470 at scale 1, with soft breath lines.
                 Parts: -col (the cloud: grow it with scaleY from its foot, fade it), -mist (a few drops of mist round the top, to drift).
  bigwave(p)     a rolling wave on the water line, about 620 wide; -in to roll it along; anchored at the water line.
  raincloud(p)   a little grey rain cloud, anchored at its middle; -rain (the drops, hidden: show and fall), -in to drift.
  leapfish(p)    one little fish (art_za_ep12's Zip) for a jump: -arc moves it, anchored at the water line.
  ripple(p)      rings on the water line where something went down; hidden: show it.
  holeboard(p)   the board drawing: the whale's head, big, the blowhole on top with a ring round it (-ring, hidden) and an arrow (-arrow).
  breathboard(p) the board drawing: the whale's back at the water line with its breath cloud above (-cl: the cloud), the word lines (-ln).
  upboard(p)     the board drawing: the water's top line, a whale deep below (-wh) and a dotted arrow up to the top (-arr).
"""
import art
import art_za_ep12 as A12

WL = A12.WL
INK, BLUE, SHADE, BELLY, GROOVE = "#24406b", "#6f9fd8", "#5584c2", "#dfeefb", "#9fc0e6"
TAIL = (880, 120)                      # the root of the flukes, prop coordinates


# ------------------------------------------------------------------ the whale
def _whale(p, pid=True, lw=12, blink=True):
    i = (lambda n: f' id="{p}-{n}"') if pid else (lambda n: "")
    body = ("M-430 130 C-440 40 -320 -16 -140 -14 C20 -12 280 4 500 44 C660 74 790 104 880 112 "
            "C880 150 880 160 880 168 C760 190 640 250 450 300 C250 350 -100 360 -290 310 C-390 282 -425 210 -430 130Z")
    belly = "M-426 170 C-380 260 -260 310 -80 320 C120 330 300 310 450 300 C250 350 -100 360 -290 310 C-370 288 -415 240 -426 170Z"
    grooves = "".join(f'<path d="M{x0} {y0} Q{x0 + 200} {y0 + 24} {x0 + 420} {y0 + 6}" stroke="{GROOVE}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                      for x0, y0 in ((-380, 228), (-340, 262), (-280, 292)))
    flukes = (f'<g{i("tail")}><path d="M870 112 C930 70 990 10 1080 0 C1080 60 1040 110 980 140 C1040 170 1080 220 1090 280 C1000 270 930 210 870 168Z" '
              f'fill="{SHADE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/></g>')
    flip = (f'<path d="M-150 270 C-140 340 -80 400 20 420 C0 370 -40 320 -80 280Z" fill="{SHADE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>')
    mouth = f'<path d="M-428 168 C-380 190 -300 196 -210 178" stroke="{INK}" stroke-width="{lw - 2}" fill="none" stroke-linecap="round"/>'
    eye = ('<circle cx="-250" cy="110" r="26" fill="#fff" stroke="#1c2c48" stroke-width="5"/><circle cx="-258" cy="112" r="15" fill="#1c2c48"/>'
           '<circle cx="-263" cy="105" r="6" fill="#fff"/><ellipse cx="-300" cy="160" rx="30" ry="15" fill="#ff9db0" opacity=".55"/>')
    lid = (f'<g{i("lid")} opacity="0"><circle cx="-250" cy="110" r="28" fill="{BLUE}" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M-276 112 Q-250 126 -224 112" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>') if blink else ""
    spots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#ffffff" opacity=".22"/>' for x, y, a, b in
                    ((120, 30, 30, 12), (300, 50, 22, 9), (-60, 10, 18, 8), (520, 80, 20, 8)))
    hole = (f'<ellipse cx="0" cy="-10" rx="24" ry="9" fill="#2a3d5e"/><path d="M-12 -12 Q0 -18 12 -12" stroke="#8fb0dc" stroke-width="4" fill="none" stroke-linecap="round"/>')
    ring = f'<circle{i("hole")} cx="0" cy="-8" r="64" fill="none" stroke="#ff8c2a" stroke-width="12" stroke-dasharray="26 16" opacity="0"/>' if pid else ""
    return (f'{flukes}{flip}<path d="{body}" fill="{BLUE}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/><path d="{belly}" fill="{BELLY}"/>{grooves}'
            f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>{spots}{hole}{mouth}{eye}{lid}{ring}')


def whale(p):
    return f'<g id="{p}"><g id="{p}-in"><g id="{p}-bob">{_whale(p)}</g></g></g>'


def _puffs(k=1.0):
    pts = ((0, -40, 44), (-26, -100, 48), (24, -150, 52), (-14, -215, 60), (30, -270, 64), (-40, -320, 66), (40, -360, 70), (-30, -410, 64), (24, -440, 58), (-70, -400, 50), (80, -410, 52))
    back = "".join(f'<circle cx="{x * k:.0f}" cy="{y * k:.0f}" r="{(r + 8) * k:.0f}" fill="#cfe9fb"/>' for x, y, r in pts)
    front = "".join(f'<circle cx="{x * k:.0f}" cy="{y * k:.0f}" r="{r * k:.0f}" fill="#ffffff"/>' for x, y, r in pts)
    return back + front


def spout(p):
    lines = "".join(f'<path d="M{x} -30 Q{x + d} -200 {x + 2 * d} -380" stroke="#e8f5ff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' for x, d in ((-20, -30), (20, 30)))
    mist = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".85"/>' for x, y, r in ((-130, -420, 12), (120, -450, 14), (-100, -340, 9), (130, -330, 10), (0, -520, 12)))
    return (f'<g id="{p}"><g id="{p}-col">{_puffs()}{lines}</g><g id="{p}-mist">{mist}</g></g>')


def bigwave(p):
    d = "M-320 0 C-240 -40 -160 -140 -40 -170 C60 -196 150 -150 170 -90 C130 -120 80 -110 70 -70 C120 -60 200 -20 320 0Z"
    foam = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>' for x, y, r in ((-40, -170, 22), (10, -186, 20), (70, -180, 18), (130, -150, 18), (165, -100, 16)))
    return (f'<g id="{p}"><g id="{p}-in"><path d="{d}" fill="#4fb0e6" stroke="#2f78b8" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-250 -30 C-180 -70 -110 -120 -40 -140" stroke="#bfeeff" stroke-width="12" fill="none" stroke-linecap="round"/>{foam}</g></g>')


def raincloud(p):
    cloud = ('<g>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9aa6b8"/>' for x, y, r in ((-110, 10, 70), (-30, -40, 90), (70, -20, 80), (140, 20, 60))) +
             '<rect x="-180" y="0" width="380" height="80" rx="40" fill="#9aa6b8"/>' +
             "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b8c2d2"/>' for x, y, r in ((-40, -60, 50), (60, -40, 40))) +
             '<circle cx="-40" cy="30" r="9" fill="#4a5568"/><circle cx="40" cy="30" r="9" fill="#4a5568"/><path d="M-20 52 Q0 64 20 52" stroke="#4a5568" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    drops = "".join(f'<path d="M{x} {y} q-8 18 0 26 q8 -8 0 -26Z" fill="#5aa8ff"/>' for x, y in ((-120, 110), (-60, 140), (0, 110), (60, 150), (120, 120), (-90, 190), (30, 200), (100, 210)))
    return f'<g id="{p}"><g id="{p}-in">{cloud}<g id="{p}-rain" opacity="0">{drops}</g></g></g>'


def leapfish(p):
    return f'<g id="{p}"><g id="{p}-arc"><g transform="scale(.42) rotate(-20)">{A12.fish(p + "-f", A12.ZIPC)}</g></g></g>'


def ripple(p):
    return (f'<g id="{p}">' + "".join(f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffffff" stroke-width="9" opacity="{o}"/>'
                                     for y, rx, ry, o in ((6, 120, 18, .9), (10, 210, 30, .55))) + '</g>')


# ------------------------------------------------------------------ boards (paper)
def holeboard(p):
    """The whole whale on the board; the blowhole on the very top of its head, with a ring (-ring) and an arrow (-arrow) pointing at it."""
    hx, hy = -180, 60
    arrow = ('<g id="%s-arrow"><path d="M%d %d L%d %d" stroke="#ff8c2a" stroke-width="26" stroke-linecap="round"/>'
             '<path d="M%d %d L%d %d L%d %d" stroke="#ff8c2a" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>') % (
             p, hx, hy - 330, hx, hy - 90, hx - 56, hy - 150, hx, hy - 76, hx + 56, hy - 150)
    ring = f'<circle id="{p}-ring" cx="{hx}" cy="{hy - 6}" r="56" fill="none" stroke="#ff8c2a" stroke-width="12" stroke-dasharray="26 16"/>'
    return f'<g id="{p}"><g transform="translate({hx} {hy}) scale(.62)">{_whale(p + "w", pid=False, blink=False)}</g>{ring}{arrow}</g>'


def breathboard(p):
    """The whale's back at the top of the water, its breath cloud above it."""
    water = ('<rect x="-760" y="40" width="1520" height="360" rx="30" fill="#8fd0f5"/>'
             '<path d="M-760 40 ' + " ".join("q40 -16 80 0 q40 16 80 0" for _ in range(10)) + '" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>')
    clip = f'<defs><clipPath id="{p}cl"><rect x="-760" y="-700" width="1520" height="1100"/></clipPath></defs>'
    wh = f'<g clip-path="url(#{p}cl)"><g transform="translate(-60 40) scale(.62)">{_whale(p + "w", pid=False, blink=False)}</g></g>'
    cl = f'<g id="{p}-cl"><g transform="translate(-60 34) scale(.9)">{_puffs()}</g></g>'
    ln = "".join(f'<path d="M{x} -500 q{d} -30 {2 * d} 0" stroke="#7fb2e0" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, d in ((-330, 40), (130, 40)))
    return f'<g id="{p}">{water}{wh}{cl}<g id="{p}-ln">{ln}</g></g>'


def upboard(p):
    """The top of the water, a whale deep below it and a dotted arrow up to the top."""
    sea = ('<defs><linearGradient id="%sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd8f8"/><stop offset="1" stop-color="#2f78c8"/></linearGradient></defs>'
           '<rect x="-700" y="-330" width="1400" height="760" rx="30" fill="url(#%sg)"/>' % (p, p)
           + '<path d="M-700 -330 ' + " ".join("q35 -14 70 0 q35 14 70 0" for _ in range(10)) + '" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>'
           + '<rect x="-700" y="-560" width="1400" height="230" fill="#eaf8ff"/>')
    arr = (f'<g id="{p}-arr"><path d="M120 120 L120 -250" stroke="#ffd23f" stroke-width="22" stroke-dasharray="34 24" stroke-linecap="round"/>'
           '<path d="M60 -210 L120 -290 L180 -210" stroke="#ffd23f" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    wh = f'<g id="{p}-wh"><g transform="translate(120 190) scale(.42)">{_whale(p + "w", pid=False, blink=False)}</g></g>'
    return f'<g id="{p}">{sea}{wh}{arr}</g>'


# ------------------------------------------------------------------ places
def _opensea(p, eve=False):
    if eve:
        far = (A12._airsky(p, "#ffb38a", "#ffe6b0") + '<circle cx="380" cy="%d" r="92" fill="#ffd27a"/><circle cx="380" cy="%d" r="140" fill="#ffd27a" opacity=".3"/>' % (WL - 30, WL - 30)
               + art._cloud(p + "c1", 1000, 110, .7, "#ffe1ea") + art._cloud(p + "c2", 1500, 50, .45, "#ffe1ea") + A12._under(p, "#b8dcef", "#2a5fa6", WL, k="ose"))
        waves = A12._waves("#fff3e0", "#ffd9c0"); bot = ("#c9b88e", "#bba97c")
    else:
        far = (A12._airsky(p) + art._sun(p + "sun", 300, 110, 60) + art._cloud(p + "c1", 860, 100, .7) + art._cloud(p + "c2", 1380, 60, .45)
               + A12._under(p, "#8fd8ff", "#2368b8", WL, k="os"))
        waves = A12._waves(); bot = ("#d9c894", "#cdbb84")
    far += "".join('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#fff" stroke-width="5" opacity=".4"/>' % (x, y, r) for x, y, r in ((240, 620, 12), (270, 560, 8), (1660, 700, 14), (1690, 630, 9), (980, 760, 10)))
    sm, sn = A12._sand(980, *bot)
    mid = waves + sm
    near = sn + A12._shells(((300, 1050, 36, "#ff9ab8"), (1400, 1060, 30, "#fff3b8")))
    return far, mid, near


art.BG.update({"opensea": lambda p: _opensea(p), "opensea_eve": lambda p: _opensea(p, True)})
art.PLACE.update({"opensea": "the open blue sea, far from the reef", "opensea_eve": "the open blue sea in the evening"})
