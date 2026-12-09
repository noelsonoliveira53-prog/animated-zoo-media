"""Pictures for za_ep43 "Who Is Carrying the Baby Seahorses?" (Ocean week, Dec 8 2026). New places and props only: no character, place or older
prop is drawn differently (Tula is art2.turtle with art_za_ep12's parts; the shore, the sandy sea and the rainbow reef are art_za_ep13's and
art_za_ep24's; the sky, water line, sand, seagrass blades and rock helpers are art_za_ep12's).

The seahorse is drawn from what was read on Dec 8 2026 (quotes in episodes/za_ep43.py): a little fish that swims upright ("swim upright among
seaweed and other plants", NG Kids; "They swim slowly, in an upright position", IFAW), "named for the shape of their head, which looks like the
head of a tiny horse" (NG Kids), with "dorsal fins (back fins)" (NG Kids) and "a curly tail that can be used to grip marine vegetation" (IFAW);
the male's brood pouch is on his front ("frontal 'brood pouch'", National Geographic; "a pouch on the male seahorse's abdomen", NG Kids). So: an
upright seahorse facing LEFT, a horse-shaped head with a long snout, a fan fin on his back, rings across the body, a round full pouch on his
front tummy, and a curly tail wrapped round a seagrass blade. The colour (warm orange), the eye, the smile and the little crown bumps are
cartoon choices, not read at a source.

Places (split views like art_za_ep24's: the sky above the water line WL = 300, the water below, sand from about y 880; Milo stays in the AIR):
  seagrass       the seagrass meadow in shallow water: light and dark seagrass blades all across the bottom, Milo's rock on the right whose
                 top (GRASS_TOP) is above the water.
  seagrass_eve   the same in the evening light.
Props (props are drawn IN FRONT of the actors):
  seahorse(p, full=True)  the daddy seahorse holding on to his own seagrass blade with his curly tail; anchored at the blade's foot on the sand;
                 about 330 wide and 760 tall at scale 1 (the head top at y -712). Parts: -sway (all of him and the blade, to sway), -hs (the
                 seahorse alone, to bob), -fin (the back fin, to flutter: svgOrigin FIN), -pouch (the round tummy: scale it on POUCH), -lid
                 (eyelids, hidden: show to blink), -tail. POUCH is the middle of the pouch in prop coordinates.
  babies(p)      five tiny seahorses -b0..-b4, each drawn at (0, 0) so a tween can bring it out of the pouch to BABY_AT[k]; -bb0..-bb4 to bob.
  ball(p)        a striped beach ball floating on the water line, about 200 across, anchored at the water line; -in bobs.
  bubbles(p)     five bubbles rising from the sand, -u0..-u4, each drawn at (0, 0) of its column; and a "pop" star -pop at the top, hidden.
  seagrassboard(p) the picture board drawing: a seahorse's curly tail wrapped round a seagrass blade, big (ring -ring round the coil).
  fishcard(p)    a seahorse and a little fish side by side on a card, the word FISH under each (the card says they are both fish).
  ripplehold(p)  a soft arc of "hold on" lines round the tail coil, hidden.
"""
import art
import art_za_ep12 as A12

WL = A12.WL
GRASS_TOP = (1640, 250)                  # where Milo stands on his rock in the seagrass meadow
SH_INK, SH_FILL, SH_DARK, SH_BELLY = "#8a4b12", "#ffb347", "#e98a2a", "#ffe3a8"
DX, DY = 25, -485                        # where the seahorse's own drawing sits on its blade (its tail coil on the blade at y -250)
POUCH = (DX - 48, DY + 26)               # the middle of the round pouch, prop coordinates
FIN = (DX + 78, DY - 6)                  # the root of the back fin
BABY_AT = ((-250, -90), (-130, -210), (-300, -320), (-150, -400), (-60, -100))   # where the babies swim to, from the pouch


# ------------------------------------------------------------------ the seahorse
def _seahorse(p, k=1.0, pid=True, blink=True):
    """The seahorse alone, facing LEFT, origin at the middle of his tummy. pid=False: no part ids (for small copies)."""
    i = (lambda n: f' id="{p}-{n}"') if pid else (lambda n: "")
    lw = 9
    tail = "M18 100 C46 160 50 216 26 252 C4 286 -50 282 -52 242 C-54 210 -18 200 -12 228"
    body = ("M-25 -105 C-75 -95 -108 -45 -102 20 C-96 85 -45 122 10 118 C50 110 78 60 78 -10 C78 -60 66 -95 52 -118 "
            "C72 -165 48 -218 0 -222 C-38 -224 -58 -198 -68 -176 L-150 -170 C-174 -168 -174 -138 -150 -136 L-62 -132 C-56 -115 -42 -106 -25 -105Z")
    fin = (f'<g{i("fin")}><path d="M74 -50 C130 -64 146 4 84 34 Z" fill="#ffd27a" stroke="{SH_INK}" stroke-width="{lw - 2}" stroke-linejoin="round"/>'
           f'<path d="M80 -36 L118 -40 M82 -16 L128 -14 M82 6 L116 14" stroke="{SH_DARK}" stroke-width="5" stroke-linecap="round"/></g>')
    rings = "".join(f'<path d="M{x0} {y} Q{(x0 + 74) / 2:.0f} {y + 12} 74 {y - 4}" stroke="{SH_DARK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                    for x0, y in ((-30, -70), (-2, -36), (4, 0), (2, 36), (-8, 70)))
    pouch = (f'<g{i("pouch")}><ellipse cx="-48" cy="26" rx="54" ry="72" fill="{SH_BELLY}"/>'
             '<path d="M-82 -6 Q-70 -30 -48 -34" stroke="#fff6dc" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    crown = f'<path d="M-22 -218 L-14 -246 L0 -224 L12 -250 L22 -222 L34 -240 L38 -212" fill="{SH_FILL}" stroke="{SH_INK}" stroke-width="{lw - 2}" stroke-linejoin="round"/>'
    eye = ('<circle cx="2" cy="-164" r="22" fill="#fff" stroke="#5a3a10" stroke-width="5"/><circle cx="-4" cy="-164" r="12" fill="#2a1a08"/>'
           '<circle cx="-8" cy="-169" r="4.5" fill="#fff"/>')
    lid = (f'<g{i("lid")} opacity="0"><circle cx="2" cy="-164" r="24" fill="{SH_FILL}" stroke="{SH_INK}" stroke-width="5"/>'
           f'<path d="M-20 -162 Q2 -150 24 -162" stroke="{SH_INK}" stroke-width="5" fill="none" stroke-linecap="round"/></g>') if blink else ""
    face = (f'<path d="M-150 -146 Q-140 -140 -128 -146" stroke="{SH_INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-36" cy="-138" rx="16" ry="10" fill="#ff8f8f" opacity=".55"/>')
    t = (f'<g{i("tail")}><path d="{tail}" stroke="{SH_INK}" stroke-width="{34 + 2 * lw}" fill="none" stroke-linecap="round"/>'
         f'<path d="{tail}" stroke="{SH_FILL}" stroke-width="34" fill="none" stroke-linecap="round"/>'
         f'<path d="M30 150 L52 146 M38 196 L58 200 M10 262 L22 282 M-40 266 L-56 282" stroke="{SH_DARK}" stroke-width="6" stroke-linecap="round"/></g>')
    return (f'<g transform="scale({k})">{t}{fin}<path d="{body}" fill="{SH_FILL}" stroke="{SH_INK}" stroke-width="{lw}" stroke-linejoin="round"/>'
            f'{pouch}{rings}{crown}{eye}{lid}{face}</g>')


def _stalk(h=760, x=0, col="#3fae7a", w=26):
    d = f"M{x} 0 q32 {-h // 4} 0 {-h // 2} q-32 {-h // 4} 0 {-h // 2}"
    return (f'<path d="{d}" stroke="#1f6f4c" stroke-width="{w + 12}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def seahorse(p, full=True):
    # the blade passes through the tail's coil: drawn first, then the seahorse, then a short piece of blade over the coil's front turn
    over = '<path d="M0 -236 L0 -268" stroke="#1f6f4c" stroke-width="38" stroke-linecap="round"/><path d="M0 -238 L0 -266" stroke="#3fae7a" stroke-width="26" stroke-linecap="round"/>'
    return (f'<g id="{p}"><g id="{p}-sway">{_stalk()}<g transform="translate({DX} {DY})"><g id="{p}-hs">{_seahorse(p)}</g></g>{over}</g></g>')


def babies(p):
    out = ""
    for k in range(5):
        s = (.2, .17, .19, .16, .18)[k]
        out += f'<g id="{p}-b{k}" opacity="0"><g id="{p}-bb{k}"><g transform="scale({s})">{_seahorse(p, 1.0, pid=False, blink=False)}</g></g></g>'
    return f'<g id="{p}">{out}</g>'


# ------------------------------------------------------------------ props
def ball(p):
    r = 100
    stripes = ("#ff5d5d", "#ffd23f", "#5aa8ff", "#ffffff")
    seg = ""
    for k, c in enumerate(stripes * 2):
        a0, a1 = k * 45, (k + 1) * 45
        import math
        x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0)); x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
        seg += f'<path d="M0 0 L{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}Z" fill="{c}"/>'
    body = (f'<g transform="translate(0 -70)">{seg}<circle r="{r}" fill="none" stroke="#3a2a40" stroke-width="9"/><circle r="22" fill="#fff" stroke="#3a2a40" stroke-width="6"/>'
            '<path d="M-60 -50 Q-40 -76 -10 -82" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    rip = '<ellipse cx="0" cy="12" rx="160" ry="20" fill="none" stroke="#fff" stroke-width="8" opacity=".85"/>'
    return f'<g id="{p}">{rip}<g id="{p}-in">{body}</g></g>'


def bubbles(p):
    out = ""
    for k, (x, r) in enumerate(((-60, 26), (10, 18), (70, 30), (-20, 14), (40, 22))):
        out += f'<g id="{p}-u{k}" opacity="0"><circle cx="{x}" cy="0" r="{r}" fill="#ffffff" fill-opacity=".3" stroke="#ffffff" stroke-width="6"/><circle cx="{x - r * .35:.0f}" cy="{-r * .35:.0f}" r="{max(3, r * .22):.0f}" fill="#fff"/></g>'
    pop = "".join(f'<path d="M0 0 L{dx} {dy}" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>' for dx, dy in ((0, -50), (36, -36), (50, 0), (36, 36), (0, 50), (-36, 36), (-50, 0), (-36, -36)))
    return f'<g id="{p}">{out}<g id="{p}-pop" opacity="0">{pop}</g></g>'


def seagrassboard(p):
    """A big close look at the curly tail wrapped round a blade of seagrass."""
    tail = "M-60 -300 C40 -160 80 -10 30 90 C-10 170 -170 160 -176 60 C-182 -20 -80 -40 -64 30"
    blade = '<path d="M-120 330 q60 -170 0 -340 q-60 -170 0 -340" stroke="#1f6f4c" stroke-width="70" fill="none" stroke-linecap="round"/><path d="M-120 330 q60 -170 0 -340 q-60 -170 0 -340" stroke="#3fae7a" stroke-width="52" fill="none" stroke-linecap="round"/>'
    t = (f'<path d="{tail}" stroke="{SH_INK}" stroke-width="104" fill="none" stroke-linecap="round"/><path d="{tail}" stroke="{SH_FILL}" stroke-width="84" fill="none" stroke-linecap="round"/>'
         f'<path d="M30 -200 L80 -214 M66 -90 L118 -90 M64 30 L112 50 M-60 150 L-70 196 M-170 110 L-214 128" stroke="{SH_DARK}" stroke-width="12" stroke-linecap="round"/>')
    front = '<path d="M-120 60 L-118 0" stroke="#1f6f4c" stroke-width="70" stroke-linecap="round"/><path d="M-120 58 L-118 2" stroke="#3fae7a" stroke-width="52" stroke-linecap="round"/>'
    ring = f'<circle id="{p}-ring" cx="-100" cy="40" r="210" fill="none" stroke="#ff8c2a" stroke-width="18" stroke-dasharray="40 26" opacity="0"/>'
    return f'<g id="{p}">{blade}{t}{front}{ring}</g>'


def fishcard(p):
    fish = A12.fish(p + "-f", A12.ZIPC)
    lab = lambda x: f'<text x="{x}" y="300" text-anchor="middle" font-family="Baloo, sans-serif" font-weight="800" font-size="96" fill="#2f5f9e">FISH</text>'
    return (f'<g id="{p}"><g id="{p}-sh" transform="translate(-300 60) scale(.62)">{_seahorse(p + "c", 1.0, pid=False, blink=False)}</g>'
            f'<g id="{p}-fi" transform="translate(320 80) scale(.62)">{fish}</g>{lab(-300)}{lab(320)}</g>')


def ripplehold(p):
    return (f'<g id="{p}" opacity="0">' + "".join(f'<path d="M{-a} 0 A{a} {a * .8:.0f} 0 0 1 {a} 0" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity="{o}" transform="rotate(180)"/>'
                                               for a, o in ((110, .9), (150, .6))) + '</g>')


# ------------------------------------------------------------------ places
def _seagrass(p, eve=False):
    import random
    r = random.Random(43)
    if eve:
        far = (A12._airsky(p, "#ffb38a", "#ffe6b0") + '<circle cx="420" cy="%d" r="92" fill="#ffd27a"/><circle cx="420" cy="%d" r="140" fill="#ffd27a" opacity=".3"/>' % (WL - 30, WL - 30)
               + art._cloud(p + "c1", 980, 100, .7, "#ffe1ea") + A12._under(p, "#cdeaf2", "#3f86c2", WL, k="sge"))
        waves = A12._waves("#fff3e0", "#ffd9c0"); g1, g2 = "#6fb898", ("#3a9a70", "#358f68", "#43a67a")
    else:
        far = (A12._airsky(p) + art._sun(p + "sun", 360, 110, 60) + art._cloud(p + "c1", 880, 100, .7) + art._cloud(p + "c2", 1260, 60, .45)
               + A12._under(p, "#b4f2e4", "#36a6c8", WL, k="sg"))
        waves = A12._waves(); g1, g2 = "#79d4a4", ("#3fae7a", "#35a06e", "#49ba84")
    far += "".join(A12._blade(x, 870, r.randint(220, 380), r.choice((-30, 26, 34, -24)), g1, 12) for x in range(-300, 2300, 64))
    sm, sn = A12._sand(890, "#f4e2ae", "#eed9a0")
    mid = waves + sm + "".join(A12._blade(x + r.randint(-14, 14), 892, r.randint(200, 330), r.choice((-36, 32, 40, -30)), r.choice(g2), 17) for x in range(-260, 2300, 88))
    near = sn + A12._tall_rock(1440, 1840, GRASS_TOP[1], 1560, 1720) + A12._shells(((300, 1010, 44, "#ff9ab8"), (1180, 1030, 40, "#fff3b8"), (760, 1050, 36, "#c9a8f0")))
    return far, mid, near


art.BG.update({"seagrass": lambda p: _seagrass(p), "seagrass_eve": lambda p: _seagrass(p, True)})
art.PLACE.update({"seagrass": "the seagrass meadow in the shallow water", "seagrass_eve": "the seagrass meadow in the evening"})
