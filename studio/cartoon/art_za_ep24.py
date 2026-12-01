"""Pictures for za_ep24 "Can Tula Show Milo the Rainbow Reef?" (Dec 1 2026). New places and props only: no character, place or older prop is
drawn differently (Tula is art2.turtle with the parts art_za_ep12 gave her, Milo is art.py's; the water line, sky, waves, sand, stones, coral
and fans are art_za_ep12's helpers).

Places (all are "split" views like za_ep12/13/15: the sky above the water line WL = 300, the water below, sand from about y 880; Milo stays in
the AIR, flying or on a rock top, never under the water):
  "sandy_sea"       open shallow water, greener, with soft sand ripples and low sand mounds: the cloudy-water spot.
  "sandbar"         a long sand bank rises from the bottom almost to the top of the water in the middle (foam where the waves touch it).
  "rainbowreef"     the rainbow reef: corals in every colour (red, orange, yellow, green, blue, purple) across the bottom, a sea anemone by the
                    rock, and Milo's rock on the right whose top (REEF_TOP) is above the water.
  "rainbowreef_eve" the same in the evening light.
Props:
  murk(p)        a cloud of stirred-up sand in the water (puffs #p-0..#p-5), anchored at its middle; about 1500 wide, 500 tall.
  reeffish(p)    six little reef fish in a loose group (#p-f0..#p-f5: red, orange clownfish, yellow, green, blue, purple), anchored at the middle;
                 about 900 wide, 260 tall. Each fish is its own part so the shot can hide them into the coral and bring them out one by one.
  anemone(p)     a pink sea anemone with wavy tentacles (#p-t sways) and an orange-and-white clownfish among them (#p-cf peeks out), anchored at its foot.
  polypboard(p)  the picture-board drawing: a pink coral branch on the left, a magnifying circle on the right (#p-zoom) with three tiny coral
                 animals (polyps) whose tentacles wave (#p-tent). Anchored at the middle; about 1300 wide.
  homeboard(p)   the picture-board drawing: a little reef with many sea animals (fish, a crab, a sea star, shells). Anchored at the middle; 1300 wide.
  ripple_slow(p) three thin rings on the water: a quiet swim (#p-0..#p-2).
  splash(p)      a big white splash on the water: a fast swim (#p-0..#p-3).
"""
import random
import art
from art import INK
import art_za_ep12 as A12

WL = A12.WL
REEF_TOP = (1640, 250)          # where Milo stands on his rock at the rainbow reef

RAINBOW = (("#ff5d5d", "#d63c3c"), ("#ff9a3c", "#e07818"), ("#ffd23f", "#e0aa1f"), ("#6fd36f", "#3fa94f"), ("#5aa8ff", "#2f78d6"), ("#b98cff", "#8a5ad6"))


# ------------------------------------------------------------------ helpers
def _brain(x, y, s, col, dark):
    """A round brain coral."""
    return ('<g transform="translate(%d %d) scale(%.2f)"><path d="M-120 0 C-130 -150 130 -150 120 0Z" fill="%s" stroke="%s" stroke-width="9"/>'
            '<path d="M-80 -30 q20 -40 40 0 q20 40 40 0 q20 -40 40 0 M-70 -80 q25 -30 50 0 q25 30 50 0" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
            % (x, y, s, col, dark, dark))


def _tube(x, y, s, col, dark):
    """Tube coral: three upright tubes."""
    t = "".join('<rect x="%d" y="%d" width="46" height="%d" rx="20" fill="%s" stroke="%s" stroke-width="8"/><ellipse cx="%d" cy="%d" rx="20" ry="9" fill="%s"/>'
                % (dx - 23, -h, h, col, dark, dx, -h + 10, dark) for dx, h in ((-50, 170), (0, 230), (50, 150)))
    return '<g transform="translate(%d %d) scale(%.2f)">%s</g>' % (x, y, s, t)


def _rainbow_corals(eve=False):
    """Corals in every colour across the bottom, x 60 .. 1360 (the rock stands right of them)."""
    out = ""
    k = .85 if eve else 1.0
    spots = ((80, 870, "coral", 1.5, 0), (300, 880, "brain", 1.3, 1), (470, 872, "fan", 1.2, 2), (640, 880, "tube", 1.2, 3), (820, 868, "coral", 1.6, 4),
             (1010, 880, "brain", 1.1, 5), (1150, 874, "fan", 1.0, 0))
    for x, y, kind, s, ci in spots:
        col, dark = RAINBOW[ci]
        if kind == "coral": out += A12._coral(x, y, s, col, dark)
        elif kind == "brain": out += _brain(x, y, s, col, dark)
        elif kind == "fan": out += A12._fan(x, y, s, col)
        else: out += _tube(x, y, s, col, dark)
    return out


def _ripples_sand(y0=900):
    return "".join('<path d="M%d %d q60 -18 120 0 q60 18 120 0" stroke="#e2c784" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>' % (x, y0 + (k % 3) * 40)
                   for k, x in enumerate(range(-300, 2300, 330)))


# ------------------------------------------------------------------ places
def bg_sandy_sea(p):
    """Open shallow water over soft sand: greener water, low sand mounds, a few seagrass tufts."""
    far = (A12._airsky(p, "#9fdcff", "#f0fbff") + art._sun(p + "sun", 1500, 120, 60) + art._cloud(p + "c1", 600, 100, .6) + art._cloud(p + "c2", 1050, 60, .45)
           + A12._under(p, "#b4f2e4", "#3fb3b8", WL, k="ss")
           + "".join('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#e6cf8e" opacity=".75"/>' % (x, 880, w, h) for x, w, h in ((150, 300, 70), (900, 380, 60), (1750, 320, 80))))
    sm, sn = A12._sand(890, "#f4e2ae", "#eed9a0")
    mid = A12._waves() + sm + "".join(A12._blade(x, 870, 150, d, "#45b07e") for x, d in ((360, 24), (400, -20), (1300, 26), (1340, -24)))
    near = sn + _ripples_sand(960) + A12._shells(((560, 1020, 40, "#ff9ab8"), (1460, 1040, 44, "#fff3b8")))
    return far, mid, near


def bg_sandbar(p):
    """A long sand bank rises almost to the top of the water in the middle; little foamy waves where it nearly touches the air."""
    far = (A12._airsky(p) + art._sun(p + "sun", 360, 110, 60) + art._cloud(p + "c1", 1250, 90, .6)
           + A12._under(p, "#a6ecff", "#3aa6da", WL, k="sb") + "".join(A12._stone(x, 860, w, h, "#58b4e0", "#79c8ec") for x, w, h in ((-60, 220, 160), (2000, 220, 180))))
    bank = ('<path d="M120 900 C330 900 470 %d 760 %d L1160 %d C1450 %d 1590 900 1800 900Z" fill="#f2dfa6" stroke="#d8bd78" stroke-width="10" stroke-linejoin="round"/>'
            % (WL + 70, WL + 38, WL + 38, WL + 70)
            + '<path d="M760 %d L1160 %d" stroke="#fff8e0" stroke-width="16" stroke-linecap="round" opacity=".9"/>' % (WL + 46, WL + 46)
            + "".join('<path d="M%d %d q40 -18 80 0" stroke="#e2c784" stroke-width="8" fill="none" stroke-linecap="round"/>' % (x, y) for x, y in ((560, 560), (1260, 560), (700, 450), (1130, 450), (900, 640)))
            + A12._star(960, WL + 120, 30, "#ff8a5c") + A12._shells(((820, WL + 200, 26, "#ff9ab8"), (1100, WL + 230, 24, "#c9a8f0"))))
    foam = "".join('<ellipse cx="%d" cy="%d" rx="%d" ry="12" fill="#fff" opacity=".9"/>' % (x, WL + 4, w) for x, w in ((780, 50), (900, 70), (1040, 60), (1150, 46)))
    sm, sn = A12._sand()
    mid = A12._waves() + sm + bank + foam
    near = sn + A12._shells(((300, 1010, 44, "#fff3b8"), (1600, 1030, 50, "#ff9ab8"))) + _ripples_sand(980)
    return far, mid, near


def _rainbowreef(p, eve=False):
    if eve:
        far = (A12._airsky(p, "#ffb38a", "#ffe6b0") + '<circle cx="460" cy="%d" r="92" fill="#ffd27a"/><circle cx="460" cy="%d" r="140" fill="#ffd27a" opacity=".3"/>' % (WL - 30, WL - 30)
               + art._cloud(p + "c1", 1050, 100, .7, "#ffe1ea") + A12._under(p, "#cdeaf2", "#3f86c2", WL, k="rre"))
        waves = A12._waves("#fff3e0", "#ffd9c0")
    else:
        far = (A12._airsky(p) + art._sun(p + "sun", 1180, 100, 60) + art._cloud(p + "c1", 560, 110, .7) + art._cloud(p + "c2", 900, 60, .45)
               + A12._under(p, "#b3f0ff", "#36a6dc", WL, k="rr"))
        waves = A12._waves()
    far += "".join(A12._stone(x, 860, w, h, "#58b4e0" if not eve else "#6f9fd0", "#79c8ec") for x, w, h in ((260, 260, 150), (1000, 300, 120)))
    sm, sn = A12._sand()
    mid = waves + sm + _rainbow_corals(eve)
    near = (sn + A12._tall_rock(1440, 1840, REEF_TOP[1], 1560, 1720) + A12._shells(((260, 1010, 44, "#ff9ab8"), (1180, 1030, 40, "#fff3b8"), (720, 1050, 36, "#c9a8f0")))
            + A12._star(980, 1010, 30, "#ff8a5c"))
    return far, mid, near


art.BG.update({"sandy_sea": bg_sandy_sea, "sandbar": bg_sandbar, "rainbowreef": lambda p: _rainbowreef(p), "rainbowreef_eve": lambda p: _rainbowreef(p, True)})
art.PLACE.update({"sandy_sea": "the sandy shallow water", "sandbar": "the sandbar", "rainbowreef": "the rainbow reef", "rainbowreef_eve": "the rainbow reef in the evening"})


# ------------------------------------------------------------------ props
def murk(p):
    """Stirred-up sand: soft tan puffs that make the water cloudy."""
    r = random.Random(24)
    puffs = ""
    for k, (x, y, w, h) in enumerate(((-520, 60, 420, 220), (-180, -60, 480, 260), (200, 40, 500, 240), (560, -40, 420, 220), (-60, 160, 620, 200), (420, 170, 460, 180))):
        blobs = "".join('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#d9c08a" opacity=".55"/>' % (x + r.randint(-80, 80), y + r.randint(-40, 40), w * .45, h * .45) for _ in range(3))
        puffs += '<g id="%s-%d"><ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#cdb27a" opacity=".6"/>%s</g>' % (p, k, x, y, w // 2, h // 2, blobs)
    return '<g id="%s">%s</g>' % (p, puffs)


def _fishcol(fill, shade, fin, line="#5a3a20", belly="#fff3d8"):
    return {"fill": fill, "shade": shade, "fin": fin, "line": line, "belly": belly}


FISH_COLS = (_fishcol("#ff6b6b", "#d84848", "#ffb0b0"), _fishcol("#ff8a1f", "#ffffff", "#ff8a1f", "#4a2a10", "#ffd9b0"), _fishcol("#ffd23f", "#f2a81f", "#ffe98a"),
             _fishcol("#7be07b", "#4fba5a", "#c4f5a8", "#2f5a2a"), _fishcol("#5aa8ff", "#2f78d6", "#ffd23f", "#1f3a6a"), _fishcol("#c49bff", "#9a6ae0", "#ffb0e0", "#4a2a7a"))
FISH_AT = ((-380, -60, .22, False), (-150, 40, .24, True), (60, -90, .2, False), (260, 30, .22, True), (420, -70, .2, False), (-280, 90, .18, True))


def reeffish(p):
    out = ""
    for k, (x, y, s, flip) in enumerate(FISH_AT):
        out += '<g id="%s-f%d"><g transform="translate(%d %d) scale(%s %s)">%s</g></g>' % (p, k, x, y, -s if flip else s, s, A12.fish("%s-fi%d" % (p, k), FISH_COLS[k]))
    return '<g id="%s">%s</g>' % (p, out)


def clownfish(pid, s=.3, flip=False):
    return '<g transform="scale(%s %s)">%s</g>' % (-s if flip else s, s, A12.fish(pid, FISH_COLS[1]))


def anemone(p):
    """A pink sea anemone: a short column and many wavy tentacles; a clownfish among them."""
    tent = "".join('<path d="M%d -120 q%d -60 %d -%d" stroke="%s" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="%d" cy="%d" r="15" fill="#ffd0e6"/>'
                   % (x, (-30 if k % 2 else 30), x * 1.25 - x + (k % 3) * 6, 120 + (k % 3) * 40, ("#ff8fc8", "#ff7ab8")[k % 2], round(x * 1.25 + (k % 3) * 6), -240 - (k % 3) * 40)
                   for k, x in enumerate(range(-150, 160, 30)))
    col = '<path d="M-110 0 C-120 -70 -120 -110 -100 -130 L100 -130 C120 -110 120 -70 110 0Z" fill="#c95a9a" stroke="#8a3a6a" stroke-width="9"/>'
    fish = '<g id="%s-cf"><g transform="translate(0 -175)">%s</g></g>' % (p, clownfish(p + "-fish", .32, True))
    return '<g id="%s">%s%s<g id="%s-t">%s</g></g>' % (p, col, fish, p, tent)


def _polyp(x, y, s, pid=""):
    tents = "".join('<path d="M0 -60 q%d -40 %d -%d" stroke="#ffb0cf" stroke-width="12" fill="none" stroke-linecap="round"/>' % (dx // 2, dx, 70 + abs(dx) // 4) for dx in (-80, -50, -20, 20, 50, 80))
    return ('<g transform="translate(%d %d) scale(%.2f)"><path d="M-46 40 L-38 -60 L38 -60 L46 40Z" fill="#ff8fa8" stroke="%s" stroke-width="8"/>'
            '<g class="tent" id="%s">%s</g><ellipse cx="0" cy="-60" rx="38" ry="12" fill="#e0607f"/><circle cx="0" cy="-62" r="8" fill="#a83a5a"/></g>' % (x, y, s, INK, pid, tents))


def polypboard(p):
    branch = A12._coral(-380, 330, 2.6, "#ff8fa8", "#e0607f")
    dots = "".join('<circle cx="%d" cy="%d" r="9" fill="#fff" opacity=".8"/>' % (x, y) for x, y in ((-560, 60), (-470, -60), (-380, -110), (-290, -70), (-200, 20), (-430, 120), (-330, 140)))
    zoom = ('<g id="%s-zoom"><path d="M-300 -60 L190 -260 M-300 -60 L190 260" stroke="%s" stroke-width="6" stroke-dasharray="20 16" opacity=".5"/>'
            '<circle cx="350" cy="0" r="260" fill="#eaf8ff" stroke="%s" stroke-width="14"/><circle cx="350" cy="0" r="260" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>'
            '<g id="%s-tent">%s%s%s</g><path d="M534 184 L640 290" stroke="#8a5a2a" stroke-width="40" stroke-linecap="round"/></g>'
            % (p, INK, INK, p, _polyp(230, 90, 1.0), _polyp(360, 60, 1.15), _polyp(490, 100, .95)))
    return '<g id="%s">%s%s%s</g>' % (p, branch, dots, zoom)


def homeboard(p):
    r = random.Random(7)
    corals = _rainbow_corals().replace("translate(", "translate(", 1)
    reef = '<g transform="translate(-700 -760) scale(1.0)">%s</g>' % corals
    fish = ""
    pts = ((-520, -330), (-300, -400), (-60, -340), (180, -420), (420, -330), (600, -250), (-420, -200), (-180, -220), (80, -200), (320, -180), (520, -110), (-600, -110))
    for k, (x, y) in enumerate(pts):
        fish += '<g transform="translate(%d %d) scale(%s .2)">%s</g>' % (x, y, ".2" if k % 2 else "-.2", A12.fish("%s-h%d" % (p, k), FISH_COLS[k % 6]))
    crab = ('<g transform="translate(470 60)"><ellipse cx="0" cy="-40" rx="70" ry="44" fill="#ff6b4a" stroke="%s" stroke-width="7"/>'
            '<circle cx="-24" cy="-96" r="12" fill="#fff" stroke="%s" stroke-width="5"/><circle cx="24" cy="-96" r="12" fill="#fff" stroke="%s" stroke-width="5"/>'
            '<circle cx="-24" cy="-96" r="5" fill="%s"/><circle cx="24" cy="-96" r="5" fill="%s"/><path d="M-60 -50 q-50 -40 -40 -80 M60 -50 q50 -40 40 -80" stroke="#ff6b4a" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
            % (INK, INK, INK, INK, INK))
    return '<g id="%s">%s%s%s%s</g>' % (p, reef, fish, crab, A12._star(-560, 60, 44, "#ff8a5c"))


def ripple_slow(p):
    return '<g id="%s">%s</g>' % (p, "".join('<ellipse id="%s-%d" cx="0" cy="0" rx="%d" ry="%d" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>' % (p, k, 80 + k * 70, 14 + k * 9) for k in range(3)))


def splash(p):
    drops = ((-90, -80, 26), (-30, -130, 30), (40, -110, 24), (100, -70, 22))
    return '<g id="%s">%s</g>' % (p, "".join('<g id="%s-%d"><path d="M%d %d q-18 30 0 44 q18 -14 0 -44Z" fill="#fff" stroke="#bfeeff" stroke-width="5"/><ellipse cx="%d" cy="0" rx="%d" ry="10" fill="#fff" opacity=".9"/></g>'
                                             % (p, k, x, y, x, r * 2) for k, (x, y, r) in enumerate(drops)))
