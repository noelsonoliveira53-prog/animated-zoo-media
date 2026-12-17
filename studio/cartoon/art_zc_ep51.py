"""Pictures for zc_ep51 "How Do Sea Turtles Sleep?" (Ocean week, Dec 17 2026). Two new places and new props only: no character, place or older
prop is drawn differently (Tula is art2.turtle / art_za_ep15's "turtle_up" as they are; the sea places of art_za_ep12/13/24/43/50 and
art_zc_ep29 are used as they are).

Places (all under the water, no sky: Milo is not in them):
  "ledgenight"  the sea floor at night: dark blue water, a soft moonbeam from above, sand at y = 980, and on the right Tula's big rock with a
                hollow under its ledge (a dark, snug space from about x 960 to 1480, y 760 to 980). The ledge's front lip is the prop `lip`, so it is
                drawn IN FRONT of a turtle tucked into the hollow (feet point about (1210, 975) at scale .6).
  "ledgemorn"   the same rock in the morning: lighter water, sunbeams.
Props:
  lip(p)        the ledge's front edge: a rock slab with a rounded lip, drawn in front of the turtle's shell top (anchor: the hollow's top middle,
                (1220, 760) in the places above; about 640 wide).
  smallhole(p)  a round rock with a small dark hole (about 150 wide), base at y = 0: the hole a turtle's head fits but her shell does not.
  current(p)    four soft curved current lines (-c0..-c3) that drift sideways: the open water rocking a floating turtle along.
  tulasleep(p)  Tula (art2.turtle) with her eye shut and a smile: for the thumbnails only (a prop, no voice).
Cartoon choices, not read at a source: the colours, the rock's shape, the moonbeam.
"""
import art, art2, kit
import art_za_ep12 as A12
import art_za_ep14 as A14
from art import INK

SAND = 980
HOLLOW = (1220, 760)          # the top middle of the snug space under the ledge
TUCK = (1200, 975)            # where Tula's feet point sits when she is tucked under the ledge (scale .6)


def _rock(p, col, dark, hi):
    """Tula's big rock: a wide grey-blue mass on the right with a dark hollow under its ledge."""
    body = (f'<path d="M880 {SAND + 10} C860 700 940 520 1180 470 C1420 420 1700 470 1840 560 C2000 660 2060 820 2080 {SAND + 10}Z" fill="{col}" stroke="{dark}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M1060 560 q120 -70 260 -60" stroke="{hi}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M1600 540 q90 20 150 80" stroke="{hi}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    hollow = (f'<path d="M950 {SAND + 6} C930 860 990 770 1120 755 C1260 740 1420 750 1490 800 C1540 840 1540 920 1530 {SAND + 6}Z" fill="#0f1d40" opacity=".88"/>'
              f'<path d="M1000 {SAND} C990 900 1030 830 1130 815 C1250 800 1380 810 1440 850" stroke="#1d2f5e" stroke-width="10" fill="none" opacity=".8"/>')
    weed = "".join(f'<path d="M{x} {SAND + 4} q-26 -80 0 -160 q26 -80 0 -160" stroke="#2f7a6a" stroke-width="20" fill="none" stroke-linecap="round"/>' for x in (1640, 1720))
    return body + hollow + weed


def _floor(p, col, line):
    return (f'<path d="M-500 {SAND} C200 {SAND - 30} 900 {SAND + 10} 1500 {SAND - 10} S2200 {SAND} 2420 {SAND + 10} L2420 2600 L-500 2600Z" fill="{col}"/>'
            f'<path d="M-500 {SAND} C200 {SAND - 30} 900 {SAND + 10} 1500 {SAND - 10} S2200 {SAND} 2420 {SAND + 10}" stroke="{line}" stroke-width="12" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{SAND + 40 + (k % 3) * 18}" rx="{26 + (k % 2) * 10}" ry="12" fill="{line}" opacity=".7"/>' for k, x in enumerate(range(-300, 2300, 260))))


def bg_ledgenight(p):
    far = (A12._under(p, "#2b4f9a", "#0f2459", -900, rays=False, k="ln")
           + f'<path d="M560 -100 L380 {SAND} L900 {SAND} L760 -100Z" fill="#fff6c9" opacity=".07"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#cfe0ff" stroke-width="5" opacity=".35"/>' for x, y, r in ((300, 320, 12), (330, 250, 8), (820, 200, 10), (1700, 260, 12)))
           + "".join(A12._stone(x, SAND, w, h, "#24407e", "#33528f") for x, w, h in ((140, 240, 160), (620, 200, 110))))
    mid = _floor(p, "#5c6684", "#727c9a")
    near = _rock(p, "#55648c", "#33406a", "#7484ab")
    return far, mid, near


def bg_ledgemorn(p):
    far = (A12._under(p, "#9fe4ff", "#3c97d4", -900, rays=True, k="lm")
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="5" opacity=".55"/>' for x, y, r in ((300, 320, 12), (330, 250, 8), (820, 200, 10), (1700, 260, 12)))
           + "".join(A12._stone(x, SAND, w, h, "#5d9bd0", "#7cb4e0") for x, w, h in ((140, 240, 160), (620, 200, 110))))
    mid = _floor(p, "#efd9a0", "#e2c98a")
    near = _rock(p, "#8d93ad", "#5a6480", "#aab0c8")
    return far, mid, near


art.BG.update({"ledgenight": bg_ledgenight, "ledgemorn": bg_ledgemorn})
art.PLACE.update({"ledgenight": "under Tula's rock at night", "ledgemorn": "under Tula's rock in the morning"})


def lip(pid, morning=False):
    col, dark, hi = ("#8d93ad", "#5a6480", "#aab0c8") if morning else ("#55648c", "#33406a", "#7484ab")
    return (f'<g id="{pid}"><path d="M-300 -120 C-200 -150 120 -150 300 -110 C330 -60 300 10 250 30 C120 0 -120 -6 -250 24 C-300 0 -320 -60 -300 -120Z" '
            f'fill="{col}" stroke="{dark}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M-200 -110 q120 -30 260 -16" stroke="{hi}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def lip_morn(pid): return lip(pid, True)


def smallhole(pid):
    return (f'<g id="{pid}"><path d="M-260 0 C-280 -200 -120 -300 20 -290 C180 -280 290 -160 260 0Z" fill="#2f6fb8" stroke="#1f4f8e" stroke-width="12" stroke-linejoin="round"/>'
            f'<ellipse cx="-60" cy="-110" rx="70" ry="56" fill="#0d2a5e"/><path d="M-124 -126 q64 -46 128 0" stroke="#1a3d78" stroke-width="10" fill="none"/>'
            f'<path d="M20 -220 q60 -40 130 -20" stroke="#4a8ad0" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def current(pid):
    out = ""
    for k, (x, y, w) in enumerate(((-260, -80, 220), (-40, 40, 260), (160, -120, 200), (-200, 170, 240))):
        out += (f'<path id="{pid}-c{k}" d="M{x} {y} q{w / 4:.0f} -34 {w / 2:.0f} 0 q{w / 4:.0f} 34 {w / 2:.0f} 0" stroke="#ffffff" stroke-width="12" '
                f'fill="none" stroke-linecap="round" opacity=".55"/>')
    return f'<g id="{pid}">{out}</g>'


def tulasleep(pid):
    """Tula asleep (eye shut, smiling): art2.turtle with a lid drawn over her eye."""
    t = art2.turtle(pid + "-t")
    lid = (f'<circle cx="272" cy="-186" r="31" fill="{art2.TUR["skin"]}"/>'
           f'<path d="M248 -184 q24 18 48 0" stroke="{art2.TUR["line"]}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}">{t}{lid}</g>'
