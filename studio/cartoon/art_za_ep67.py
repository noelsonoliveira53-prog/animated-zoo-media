"""Pictures for za_ep67 "Who Has Five Arms on the Sea Floor?" (Ocean week, Dec 19 2026). New places and new props only: no character,
place or older prop is drawn differently (Tula is art2.turtle with art_za_ep12's parts, Milo is art.py's; the sea, the sand, the corals and
Milo's reef rock are art_za_ep12 / art_za_ep24's helpers as they are).

The sea star is drawn from what was read on Dec 19 2026 (quotes in episodes/za_ep67.py): five arms (National Geographic Kids, National
Aquarium, AMNH, National Geographic), rows of tiny tube feet under the arms (National Aquarium, AMNH, Smithsonian Ocean, NOAA), a small
disk or sucker at the tip of each tube foot (AMNH), hard and bumpy skin (National Aquarium). The orange colour, the two cartoon eyes and
the smile in its middle and the exact shapes are a cartoon (a real sea star has no face).

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  star(p)        the sea star lying on the sand, seen from above, a little flattened (scale y .82): five arms, about 300 across at scale 1,
                 anchored at its middle. Parts: -in (all of it: wiggle or turn it), -a0..-a4 (the arms, a0 points up, clockwise: rotate round
                 "0 0" for a little curl), -eye / -eye2 (-lid: scaleY), -smile.
  star_up(p)     the same, not flattened: the star flat against the rock it climbs.
  trail(pts)     returns a prop: a trail of teeny tiny dots in the sand through the points `pts` (relative to its anchor): -d0.. (two
                 small dots each), to show one by one.
  underboard(p)  the picture board: the UNDERSIDE of a sea star (pale, a groove along each arm, two rows of tiny tube feet: -f0..-f49) and,
                 in a round window at the right, a piece of an arm from the side: six tube feet (-t0..-t5: swing them to step) with a small
                 round sucker at each tip, standing on a rock. About 1560 x 820, anchored at its middle. The window's middle is at (+430, 0).
  fish(p)        a small blue fish, side view facing LEFT, with fins (-fin, -tail), scales and a gill line: what a sea star has NOT.
  star_thumb(p)  the thumbnail's picture: one big sea star.
Places (all under the sea; the two split ones show the sky above the water line WL = 300, so Milo can sit on his rock in the air):
  "starsand"     the sandy floor at the bottom of the reef, close: sand from y 800 down, a pink scallop shell at SHELL, corals far behind.
  "starreef"     split view: the rainbow reef with Milo's rock (top at REEF_TOP) and a wide strip of sand in front; the pink shell at RSHELL.
  "starrock"     the big grey rock that stands on the sand (its face from x 980 to 1560, y 330 to 900), corals behind.
  "starreef_eve" "starreef" at night: a dark blue sky full of stars and a moon, the sea dark blue.
"""
import math
import art, art2
from art import INK, eye
import art_za_ep12 as A12
import art_za_ep24 as A24

WL = A12.WL
REEF_TOP = A24.REEF_TOP                 # (1640, 250): where Milo stands on his rock
SHELL = (800, 1005)                     # the pink shell on the sand in "starsand"
RSHELL = (860, 915)                    # the pink shell in the split views
OR, ORD, ORL, ORP = "#ff8a2a", "#d9611a", "#ffc27a", "#ffe0bd"
LINE = "#7a3410"


def _ol(shapes, w=9, c=LINE): return f'<g fill="{c}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _arm(r=150, w=50):
    return f'<path d="M{-w} 8 C{-w * .92:.0f} {-r * .5:.0f} {-w * .5:.0f} {-r * .92:.0f} 0 {-r} C{w * .5:.0f} {-r * .92:.0f} {w * .92:.0f} {-r * .5:.0f} {w} 8Z"/>'


def _star(pid, sq=1.0, face=True, under=False):
    """the sea star seen from above (or from below with under=True), its middle at (0, 0), arm tips 150 away"""
    fill, bump = (ORP, "#f3b98a") if under else (OR, ORL)
    arms_ol = "".join(f'<g transform="rotate({72 * k})">{_arm()}</g>' for k in range(5)) + '<circle cx="0" cy="0" r="62"/>'
    out = _ol(arms_ol)
    for k in range(5):
        if under:      # a groove along the arm and two rows of tiny tube feet
            det = '<path d="M0 -20 L0 -132" stroke="#e79a6a" stroke-width="9" stroke-linecap="round"/>'
            det += "".join(f'<circle id="{pid}-f{k * 10 + n * 2 + j}" cx="{(-1, 1)[j] * (17 - n * 2.2):.1f}" cy="{-34 - n * 22}" r="{7 - n * .5:.1f}" fill="#fff" stroke="#c9764a" stroke-width="3.5"/>'
                           for n in range(5) for j in range(2))
        else:          # hard, bumpy skin
            det = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bump}"/>' for x, y, r in ((0, -124, 6), (0, -98, 8), (-13, -74, 7), (13, -74, 7), (0, -52, 8)))
            det += f'<path d="M-30 -20 C-28 -70 -14 -118 0 -138" stroke="{ORD}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".45"/>'
        out += f'<g transform="rotate({72 * k})"><g id="{pid}-a{k}"><g fill="{fill}">{_arm()}</g>{det}</g></g>'
    out += f'<circle cx="0" cy="0" r="62" fill="{fill}"/>'
    if under:
        out += '<circle cx="0" cy="0" r="13" fill="#e79a6a"/>'
    elif face:
        out += (eye(pid + "-eye", -24, -8, 19, lid=OR) + eye(pid + "-eye2", 24, -8, 19, lid=OR)
                + f'<path id="{pid}-smile" d="M-18 22 q18 16 36 0" stroke="{LINE}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                + '<ellipse cx="-44" cy="14" rx="10" ry="6" fill="#ff9ab0" opacity=".75"/><ellipse cx="44" cy="14" rx="10" ry="6" fill="#ff9ab0" opacity=".75"/>')
    shadow = '' if under else '<ellipse cx="4" cy="62" rx="138" ry="56" fill="#b89a5a" opacity=".3"/>'
    return f'<g id="{pid}">{shadow}<g id="{pid}-in" transform="scale(1 {sq})">{out}</g></g>'


def star(p): return _star(p, .82)
def star_up(p): return _star(p, 1.0).replace('<ellipse cx="4" cy="62" rx="138" ry="56" fill="#b89a5a" opacity=".3"/>', '')


def trail(pts):
    def fn(p):
        out = ""
        n = 0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0); k = max(1, int(L / 34)); nx, ny = -(y1 - y0) / L, (x1 - x0) / L
            for j in range(k):
                x, y = x0 + (x1 - x0) * j / k, y0 + (y1 - y0) * j / k
                out += (f'<g id="{p}-d{n}"><ellipse cx="{x + nx * 9:.0f}" cy="{y + ny * 6:.0f}" rx="8" ry="5" fill="#b8975a"/>'
                        f'<ellipse cx="{x - nx * 9 + 12:.0f}" cy="{y - ny * 6:.0f}" rx="8" ry="5" fill="#b8975a"/></g>')
                n += 1
        return f'<g id="{p}">{out}</g>'
    fn.n = sum(max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 34)) for a, b in zip(pts, pts[1:]))
    return fn


def underboard(p):
    box = f'<rect x="-780" y="-410" width="1560" height="820" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><rect x="-766" y="-396" width="1532" height="792" rx="24" fill="#d8f1fb"/>'
    big = f'<g transform="translate(-360 70) scale(1.9)">{_star(p + "u", 1.0, under=True)}</g>'
    # the round window: a piece of an arm from the side, standing on a rock on its tube feet
    cx = 430
    win = (f'<circle cx="{cx}" cy="0" r="300" fill="#bfe9f7" stroke="{INK}" stroke-width="10"/><clipPath id="{p}-wc"><circle cx="{cx}" cy="0" r="295"/></clipPath>')
    inside = (f'<path d="M{cx - 320} 150 C{cx - 150} 128 {cx + 120} 140 {cx + 320} 150 L{cx + 320} 320 L{cx - 320} 320Z" fill="#8d93ad"/>'
              f'<path d="M{cx - 200} 190 q70 -20 150 -4 M{cx + 40} 220 q60 -18 130 -2" stroke="#aab0c8" stroke-width="12" fill="none" stroke-linecap="round"/>')
    feet = ""
    for n in range(6):
        x = cx - 200 + n * 80
        feet += (f'<g id="{p}-t{n}"><path d="M{x} -70 L{x} 122" stroke="{LINE}" stroke-width="34" stroke-linecap="round"/><path d="M{x} -70 L{x} 122" stroke="#fff3e6" stroke-width="20" stroke-linecap="round"/>'
                 f'<ellipse cx="{x}" cy="132" rx="30" ry="13" fill="#fff" stroke="{LINE}" stroke-width="7"/></g>')
    arm = (f'<path d="M{cx - 330} -300 L{cx + 330} -300 L{cx + 330} -90 C{cx + 120} -60 {cx - 120} -60 {cx - 330} -90Z" fill="{OR}" stroke="{LINE}" stroke-width="10"/>'
           + "".join(f'<circle cx="{cx - 220 + k * 88}" cy="{-190 + (k % 2) * 50}" r="17" fill="{ORL}"/>' for k in range(6)))
    link = f'<path d="M-312 -82 L{cx - 262} -146 M-312 -46 L{cx - 290} 70" stroke="{INK}" stroke-width="6" stroke-dasharray="16 14" fill="none" opacity=".6"/><circle cx="-352" cy="-64" r="42" fill="none" stroke="{INK}" stroke-width="7"/>'
    return f'<g id="{p}">{box}{big}{link}{win}<g clip-path="url(#{p}-wc)">{inside}{feet}{arm}</g><circle cx="{cx}" cy="0" r="300" fill="none" stroke="{INK}" stroke-width="10"/></g>'


def fish(p):
    """a small blue fish facing LEFT, its middle at (0, 0), about 300 long: fins, scales and a gill line"""
    c, d, f = "#5aa8ff", "#2f78d6", "#ffd23f"
    body_d = "M-150 0 C-100 -96 80 -96 130 0 C80 96 -100 96 -150 0Z"
    tail_d = "M118 0 L214 -78 Q190 0 214 78Z"
    top_d = "M-50 -66 Q10 -150 70 -62Z"; fin_d = "M-20 14 Q40 70 64 18 Q20 2 -20 14Z"
    scales = "".join(f'<path d="M{x} {y} q14 12 0 26" stroke="{d}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((-10, -40), (30, -44), (70, -30), (10, -6), (50, -8), (90, -2), (-20, 26), (30, 30), (70, 22)))
    return (f'<g id="{p}"><g id="{p}-tail">{_ol(f"<path d=\"{tail_d}\"/>", 7, "#1d4f96")}<path d="{tail_d}" fill="{f}"/></g>'
            f'{_ol(f"<path d=\"{top_d}\"/>", 7, "#1d4f96")}<path d="{top_d}" fill="{f}"/>'
            f'{_ol(f"<path d=\"{body_d}\"/>", 8, "#1d4f96")}<path d="{body_d}" fill="{c}"/>{scales}'
            f'<path d="M-70 -52 Q-44 0 -70 52" stroke="#1d4f96" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-fin">{_ol(f"<path d=\"{fin_d}\"/>", 6, "#1d4f96")}<path d="{fin_d}" fill="{f}"/></g>'
            + eye(p + "-eye", -104, -18, 20, lid=c) + '<path d="M-140 14 q12 10 26 2" stroke="#1d4f96" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def star_thumb(p): return _star(p, .9)


# ------------------------------------------------------------------ places
def _scallop(x, y, s=1.0, col="#ff9ab8", dark="#d9668c"):
    ribs = "".join(f'<path d="M0 0 L{dx} {dy}" stroke="{dark}" stroke-width="6" stroke-linecap="round"/>' for dx, dy in ((-52, -44), (-28, -62), (0, -70), (28, -62), (52, -44)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 8 L22 8 L16 -6 L-16 -6Z" fill="{dark}"/>'
            f'<path d="M0 0 C-90 -10 -84 -84 0 -84 C84 -84 90 -10 0 0Z" fill="{col}" stroke="{dark}" stroke-width="8" stroke-linejoin="round"/>{ribs}</g>')


def _sandlines(pts, col="#d9c27e"):
    return "".join(f'<path d="M{x} {y} q{w // 4} -12 {w // 2} 0 t{w // 2} 0" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y, w in pts)


def bg_starsand(p):
    far = (A12._under(p, "#a6ecff", "#38a8de", k="ss") + "".join(A12._stone(x, 800, w, h, "#58b4e0", "#79c8ec") for x, w, h in ((240, 280, 200), (1080, 340, 150), (1800, 260, 230)))
           + "".join('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#fff" stroke-width="5" opacity=".6"/>' % (x, y, r) for x, y, r in ((420, 360, 16), (460, 280, 10), (1500, 420, 14), (1540, 340, 9), (1000, 230, 12))))
    sm, sn = A12._sand(840)
    mid = sm + A12._coral(120, 800, 1.0) + A12._fan(1700, 806, .9, "#c9a8f0") + A12._coral(1480, 796, .8, "#ffb347", "#e08a1f") + A24._brain(900, 800, .9, "#6fd36f", "#3fa94f")
    near = (sn + _sandlines(((140, 900, 200), (900, 1040, 240), (1500, 930, 220), (1240, 1100, 200), (300, 1090, 220)))
            + _scallop(*SHELL, 1.25) + A12._shells(((1640, 1050, 40, "#fff3b8"), (1180, 880, 26, "#c9a8f0"))))
    return far, mid, near


def _starreef(p, night=False):
    if night:
        sky = ('<rect x="-500" y="-900" width="2920" height="%d" fill="#1f2a63"/>' % (900 + WL)
               + '<rect x="-500" y="%d" width="2920" height="130" fill="#3b3f86" opacity=".7"/>' % (WL - 130)
               + '<circle cx="1300" cy="130" r="64" fill="#fff6d0"/><circle cx="1328" cy="114" r="58" fill="#1f2a63"/>'
               + "".join(A12._star(x, y, r, "#ffe98a").replace('stroke="#402010" stroke-width="9"', 'stroke="#fff6d0" stroke-width="2"')
                         for x, y, r in ((120, 60, 14), (640, 70, 18), (860, 180, 12), (1040, 50, 16), (1120, 150, 20), (1470, 70, 12), (1830, 90, 16), (700, 230, 10), (1100, 240, 12), (200, 210, 12), (1560, 130, 10))))
        far = sky + A12._under(p, "#5f8fd0", "#1f4f8e", WL, rays=False, k="sn")
        waves = A12._waves("#dfe8ff", "#8fa8e0")
    else:
        far = (A12._airsky(p) + art._sun(p + "sun", 1180, 100, 60) + art._cloud(p + "c1", 560, 110, .7) + art._cloud(p + "c2", 900, 60, .45)
               + A12._under(p, "#b3f0ff", "#36a6dc", WL, k="sr"))
        waves = A12._waves()
    far += "".join(A12._stone(x, 860, w, h, "#58b4e0" if not night else "#4a78b8", "#79c8ec" if not night else "#6a94cc") for x, w, h in ((260, 260, 150), (1000, 300, 120)))
    sm, sn = A12._sand() if not night else A12._sand(880, "#c9c4b0", "#bdb8a0")
    mid = waves + sm + A24._rainbow_corals(night)
    near = (sn + A12._tall_rock(1440, 1840, REEF_TOP[1], 1560, 1720) + _scallop(*RSHELL, .8)
            + A12._shells(((260, 1010, 44, "#fff3b8"), (1240, 1050, 36, "#c9a8f0"))) + _sandlines(((380, 960, 200), (980, 1060, 220)), "#d9c27e" if not night else "#a8a48c"))
    return far, mid, near


def bg_starrock(p):
    far = (A12._under(p, "#a6ecff", "#38a8de", k="sk") + "".join(A12._stone(x, 820, w, h, "#58b4e0", "#79c8ec") for x, w, h in ((160, 260, 220), (760, 240, 140)))
           + "".join('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#fff" stroke-width="5" opacity=".6"/>' % (x, y, r) for x, y, r in ((300, 300, 14), (340, 220, 9), (760, 420, 12))))
    sm, sn = A12._sand(860)
    rock = ('<path d="M940 900 C930 640 990 360 1240 330 C1500 320 1590 600 1600 900Z" fill="#8d93ad" stroke="#565b78" stroke-width="10" stroke-linejoin="round"/>'
            '<path d="M1050 470 Q1230 360 1440 450" stroke="#b3b9d0" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'
            '<path d="M1010 780 q60 -36 130 -8 M1380 700 q50 -30 110 -6 M1300 850 q60 -30 130 -4" stroke="#73799a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>'
            '<path d="M1500 892 q24 -40 50 -4 q26 -40 54 0 l0 14 l-104 0Z" fill="#6fcf7a"/>')
    mid = sm + A12._coral(200, 826, 1.1, "#ff8fd0", "#d860a8") + A12._fan(1780, 830, 1.0, "#ffd27a")
    near = sn + rock + _sandlines(((200, 960, 220), (620, 1070, 220), (1640, 1010, 200))) + A12._shells(((360, 1040, 40, "#fff3b8"), (1740, 950, 34, "#ff9ab8")))
    return far, mid, near


art.BG.update({"starsand": bg_starsand, "starreef": lambda p: _starreef(p), "starrock": bg_starrock, "starreef_eve": lambda p: _starreef(p, True)})
art.PLACE.update({"starsand": "the sandy floor of the reef", "starreef": "Tula's reef and Milo's rock", "starrock": "the big grey rock on the sea floor", "starreef_eve": "the reef at night"})
