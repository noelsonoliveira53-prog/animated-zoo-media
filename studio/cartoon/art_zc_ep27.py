"""Pictures for zc_ep27 "How Do Polar Bears Swim?" (Arctic week, Dec 3 2026). New rigs and props only: no character, place or older prop is drawn
differently (Poppy standing is art2 "bear" as she is; the Arctic places, art_zc_ep13's water_front, splash and paw_sole as they are).

Rig (registered into art2.RIGS):
  bear_swim   Poppy swimming, side view: the same body, head, ear, tail and face as art2.bear (same colours, same outline), but the legs are held
              the way a swimming polar bear holds them (SeaWorld: "A polar bear's front paws propel them through the water dog-paddle style.";
              "The hind feet and legs are held flat and are used as rudders."): the two front legs reach forward and down, each ending in a big,
              wide paw (-fl near, -fl2 far, pivot at the shoulder 140 / 96, -170), the two back legs lie flat behind her (-bl near, -bl2 far,
              pivot -106 / -150, -170). No ground shadow. The water line sits at about y -215 (her back and head above it).
              Parts the episode moves: -fl / -fl2 (a paddle stroke: rotation round the shoulder), -bl / -bl2 (the rudder: a small tilt), -neck,
              -ear, -tail, -eye, -brow, -smile.
Props (each anchored as written):
  sea_glass(p, w)  the sea seen from the side, see-through: a wavy white top line (y = 0, the water line), a pale blue body of water with
                   opacity, so the legs show through it, glints. w wide (default 2600), 700 deep, anchored at the middle of the water line.
  ruler(p)         a yellow school ruler, 600 long, ticks and "30 cm" written on it; anchored at its middle.
  boat(p)          a little red boat seen from the side (facing right) on its own short strip of water, with a rudder at the back (-rud: rotation
                   round "-250 10"); about 600 x 400, anchored at the water line under the boat's middle.
  turn_arrow(p)    a curved arrow that bends up and round to the left (a turn); about 420 x 260, anchored at its middle.
  clock(p)         a round clock: white face, 12 ticks, a long hand (-long) and a short hand (-short), both turning round "0 0"; radius 230.
  nose(p)          a polar bear's muzzle, big and face-on: the pale muzzle, the black nose with two nostrils that are open (-open) and two
                   closed slits (-shut, opacity 0); about 560 x 440, anchored at the nose's middle.
  bubbles(p)       five round bubbles in a loose column (-b0..-b4 bottom to top); about 120 x 360, anchored at the bottom bubble.
  swirl(p)         three curved white "push" lines behind a paw (-s0..-s2); about 260 x 200, anchored at their left ends' middle.
  floe(p, w)       a flat floating piece of sea ice (white top, blue side) w wide (default 420); anchored at the middle of its water line.
"""
import art, art2
from art import eye, INK
from art2 import BEAR, _ol, _brow, _mouth

WATER, WATER_D, WAVE = "#5fb3e6", "#3f94cf", "#ffffff"


def bear_swim(pid, c=BEAR):
    """Poppy swimming (see the docstring above)."""
    ln = c["line"]

    def leg(x, far, name, rot, front):
        col = c["far"] if far else c["fill"]; sh = f'<rect x="{x - 44}" y="-190" width="88" height="170" rx="40"/>'
        paw = (f'<ellipse cx="{x + (14 if front else 0)}" cy="-20" rx="{62 if front else 52}" ry="34"/>')
        pad = "" if far else f'<path d="M{x - 26 + (14 if front else 0)} -14 q8 -14 16 0 M{x + 2 + (14 if front else 0)} -14 q8 -14 16 0 M{x + 30 + (14 if front else 0)} -14 q8 -14 16 0" stroke="{c["shade"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        body = f'<rect x="{x - 44}" y="-190" width="88" height="170" rx="40" fill="{col}"/>' + paw.replace("/>", f' fill="{col}"/>')
        return f'<g id="{pid}-{name}"><g transform="rotate({rot} {x} -170)">{_ol(sh + paw, ln)}{body}{pad}</g></g>'
    body = _ol('<ellipse cx="-10" cy="-212" rx="212" ry="132"/>', ln) + f'<ellipse cx="-10" cy="-212" rx="212" ry="132" fill="{c["fill"]}"/>'
    shade = f'<path d="M-214 -180 A212 132 0 0 0 190 -180 A270 180 0 0 1 -214 -180Z" fill="{c["shade"]}" opacity=".7"/>'
    tail = f'<g id="{pid}-tail">{_ol("<circle cx=\"-214\" cy=\"-250\" r=\"30\"/>", ln, 7)}<circle cx="-214" cy="-250" r="30" fill="{c["fill"]}"/></g>'
    head_sh = '<circle cx="214" cy="-306" r="118"/><ellipse cx="300" cy="-272" rx="70" ry="54"/>'
    ear_sh = '<circle cx="150" cy="-402" r="38"/>'
    neck = (f'<g id="{pid}-neck"><g id="{pid}-ear">{_ol(ear_sh, ln)}<circle cx="150" cy="-402" r="38" fill="{c["fill"]}"/><circle cx="152" cy="-398" r="20" fill="#f6c9d3"/></g>'
            + _ol(head_sh, ln) + f'<circle cx="214" cy="-306" r="118" fill="{c["fill"]}"/><circle cx="266" cy="-408" r="34" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/><circle cx="266" cy="-404" r="18" fill="#f6c9d3"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M270 -246 q34 30 70 4 q-6 36 -36 36 q-26 0 -34 -40Z" fill="#c9667d" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>'
            f'<ellipse cx="300" cy="-272" rx="70" ry="54" fill="{c["light"]}"/><ellipse cx="300" cy="-262" rx="70" ry="44" fill="{c["shade"]}" opacity=".35"/>'
            f'<ellipse cx="346" cy="-296" rx="24" ry="17" fill="#2a2320"/><ellipse cx="340" cy="-302" rx="8" ry="4" fill="#fff" opacity=".6"/>'
            + _mouth(pid, 318, -246, 54, ln, 6) + eye(f"{pid}-eye", 246, -330, 28, lid=c["fill"]) + _brow(pid, 246, -374, 52, ln, 8)
            + f'<ellipse cx="266" cy="-284" rx="17" ry="10" fill="#ff8fb1" opacity=".6"/></g>')
    far_legs = leg(-150, True, "bl2", 84, False) + leg(96, True, "fl2", -30, True)
    near_legs = leg(-106, False, "bl", 80, False) + leg(140, False, "fl", -48, True)
    return f'<g id="{pid}">{tail}<g>{far_legs}</g>{body}{shade}{near_legs}{neck}</g>'


art2.RIGS["bear_swim"] = dict(build=lambda p: bear_swim(p), neck="120 -250", tail="-214 -250", ear="150 -402", legs=None, hip=-170, jaw=("y", 12), eyes=["eye"], brows=["brow"])


def sea_glass(p, w=2600):
    x0 = -w // 2
    wave = " ".join("q60 -30 120 0 q60 30 120 0" for _ in range(w // 240 + 3))
    band = (f'<g id="{p}-wv"><path d="M{x0 - 240} 0 {wave} L{x0 + w + 480} 700 L{x0 - 240} 700Z" fill="{WATER}" opacity=".5"/>'
            f'<path d="M{x0 - 240} 0 {wave}" stroke="{WAVE}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/></g>')
    glints = "".join(f'<path d="M{x} {y} h{l}" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".55"/>' for x, y, l in ((x0 + 260, 110, 120), (-260, 190, 150), (420, 120, 110), (x0 + w - 380, 200, 130)))
    return f'<g id="{p}">{band}{glints}</g>'


def ruler(p):
    ticks = "".join(f'<path d="M{x} -55 v{30 if k % 5 else 52}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' for k, x in enumerate(range(-270, 281, 18)) if k <= 30)
    return (f'<g id="{p}"><rect x="-300" y="-55" width="600" height="110" rx="14" fill="#ffd34d" stroke="{INK}" stroke-width="10"/>{ticks}'
            f'<text x="0" y="40" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="44" fill="{INK}">30 cm</text></g>')


def boat(p):
    water = (f'<path d="M-330 10 q55 -22 110 0 q55 22 110 0 q55 -22 110 0 q55 22 110 0 q55 -22 110 0 q55 22 110 0 L330 110 L-330 110Z" fill="{WATER}"/>'
             f'<path d="M-330 10 q55 -22 110 0 q55 22 110 0 q55 -22 110 0 q55 22 110 0 q55 -22 110 0 q55 22 110 0" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>')
    rud = f'<g id="{p}-rud"><path d="M-250 -10 L-250 60 L-300 80 L-300 -6Z" fill="#ffd34d" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>'
    hull = f'<path d="M-260 -60 L250 -60 L190 30 L-220 30Z" fill="#e8402f" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M-240 -36 L236 -36" stroke="#fff" stroke-width="10"/>'
    cabin = f'<rect x="-120" y="-170" width="200" height="110" rx="16" fill="#fff" stroke="{INK}" stroke-width="10"/><circle cx="-60" cy="-116" r="22" fill="#7cc4ff" stroke="{INK}" stroke-width="7"/><circle cx="20" cy="-116" r="22" fill="#7cc4ff" stroke="{INK}" stroke-width="7"/>'
    flag = f'<path d="M110 -60 L110 -260" stroke="{INK}" stroke-width="9"/><path d="M110 -260 L190 -232 L110 -204Z" fill="#ffd34d" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    return f'<g id="{p}">{rud}{flag}{cabin}{hull}{water}</g>'


def turn_arrow(p, col="#ff8c2a"):
    d = "M180 100 C180 -60 -40 -120 -150 -20"
    return (f'<g id="{p}"><path d="{d}" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M-210 -90 L-110 30 L-210 50Z" transform="rotate(-20 -170 -20)" fill="{col}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>')


def clock(p):
    ticks = "".join(f'<path d="M0 -190 v{40 if k % 3 == 0 else 24}" stroke="{INK}" stroke-width="{12 if k % 3 == 0 else 8}" stroke-linecap="round" transform="rotate({k * 30})"/>' for k in range(12))
    return (f'<g id="{p}"><circle r="242" fill="#7cc4ff" stroke="{INK}" stroke-width="14"/><circle r="214" fill="#ffffff" stroke="{INK}" stroke-width="6"/>{ticks}'
            f'<g id="{p}-short"><path d="M0 16 L0 -100" stroke="{INK}" stroke-width="22" stroke-linecap="round"/></g>'
            f'<g id="{p}-long"><path d="M0 22 L0 -160" stroke="#e8402f" stroke-width="14" stroke-linecap="round"/></g><circle r="20" fill="{INK}"/></g>')


def nose(p, c=BEAR):
    ln = c["line"]
    muzzle = f'<ellipse cx="0" cy="40" rx="280" ry="200" fill="{c["light"]}" stroke="{ln}" stroke-width="14"/><ellipse cx="0" cy="80" rx="270" ry="150" fill="{c["shade"]}" opacity=".35"/>'
    nz = '<path d="M-150 -40 C-150 -110 150 -110 150 -40 C150 40 40 90 0 90 C-40 90 -150 40 -150 -40Z" fill="#2a2320"/><ellipse cx="-60" cy="-70" rx="40" ry="16" fill="#fff" opacity=".45"/>'
    op = '<g id="' + p + '-open"><ellipse cx="-62" cy="0" rx="34" ry="24" fill="#000"/><ellipse cx="62" cy="0" rx="34" ry="24" fill="#000"/><ellipse cx="-62" cy="0" rx="34" ry="24" fill="none" stroke="#5a4a40" stroke-width="5"/><ellipse cx="62" cy="0" rx="34" ry="24" fill="none" stroke="#5a4a40" stroke-width="5"/></g>'
    sh = '<g id="' + p + '-shut" opacity="0"><path d="M-96 2 q34 14 68 0 M28 2 q34 14 68 0" stroke="#d8ccc2" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
    mouth = f'<path d="M0 90 L0 150 M0 150 q-70 50 -130 10 M0 150 q70 50 130 10" stroke="{ln}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return f'<g id="{p}">{muzzle}{mouth}{nz}{op}{sh}</g>'


def bubbles(p):
    out = "".join(f'<g id="{p}-b{k}"><circle cx="{dx}" cy="{-k * 80}" r="{r}" fill="#ffffff" fill-opacity=".35" stroke="#ffffff" stroke-width="7"/><circle cx="{dx - r * .35:.0f}" cy="{-k * 80 - r * .35:.0f}" r="{r * .25:.0f}" fill="#fff"/></g>'
                  for k, (dx, r) in enumerate(((0, 30), (24, 22), (-14, 26), (16, 18), (-6, 22))))
    return f'<g id="{p}">{out}</g>'


def swirl(p):
    out = "".join(f'<g id="{p}-s{k}"><path d="M0 {y} q70 -40 140 0 q50 28 110 4" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".25"/>'
                  f'<path d="M0 {y} q70 -40 140 0 q50 28 110 4" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/></g>' for k, y in enumerate((-70, 0, 70)))
    return f'<g id="{p}">{out}</g>'


def floe(p, w=420):
    h = w // 2
    return (f'<g id="{p}"><path d="M{-h} -30 L{-h + 40} -60 L{h - 30} -62 L{h} -28 L{h - 20} 30 L{-h + 20} 30Z" fill="#9cd3f2" stroke="#6aaed8" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M{-h} -30 L{-h + 40} -60 L{h - 30} -62 L{h} -28 L{h - 40} -10 L{-h + 30} -8Z" fill="#ffffff" stroke="#9cc6e6" stroke-width="6" stroke-linejoin="round"/></g>')


# ================================================================== place: the Arctic sea seen from the side (above and under the water line)
SEA_Y = 600          # the water line of "arctic_sea"


def bg_arctic_sea(p):
    """The Arctic sea, side view: pale sky to y 1100 (no strip of page colour), far white ice hills at the horizon, two floating floes on the
    water line at y 600, and the sea under it, light blue at the top and deeper blue below, with soft light rays and a few bubbles, so a
    swimmer's legs show under the water."""
    far = (art._sky(p, "#bfe6ff", "#f2fbff", y1=1100) + art._sun(p + "sun", 1540, 200, 70, "#fff7c9") + art._cloud(p + "c1", 380, 170) + art._cloud(p + "c2", 1100, 110, .7)
           + '<path d="M-500 600 L-120 430 L240 580 L640 400 L1020 600 L1420 450 L1820 590 L2420 470 L2420 620 L-500 620Z" fill="#dcefff"/>'
           '<path d="M-120 430 L0 500 L-80 524Z M640 400 L760 486 L660 514Z M1420 450 L1540 528 L1440 552Z" fill="#fff"/>')
    mid = ""
    sea = (f'<defs><linearGradient id="sea{p}" gradientUnits="userSpaceOnUse" x1="0" y1="{SEA_Y}" x2="0" y2="1400"><stop offset="0" stop-color="#7fd0f5"/>'
           f'<stop offset="1" stop-color="#2f7fbf"/></linearGradient></defs><rect x="-500" y="{SEA_Y}" width="2920" height="1400" fill="url(#sea{p})"/>')
    rays = "".join(f'<path d="M{x} {SEA_Y} L{x + 120} {SEA_Y} L{x - 120} 1500 L{x - 300} 1500Z" fill="#ffffff" opacity=".1"/>' for x in (-200, 380, 980, 1580, 2160))
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffffff" stroke-width="5" opacity=".5"/>' for x, y, r in ((160, 900, 14), (210, 980, 9), (1760, 860, 12), (1720, 950, 18), (1240, 1040, 10)))
    wave = " ".join("q60 -26 120 0 q60 26 120 0" for _ in range(14))
    top = f'<path d="M-500 {SEA_Y} {wave}" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/>'
    floes = (f'<g transform="translate(160 {SEA_Y})">{floe(p + "fa", 380)}</g>' f'<g transform="translate(1800 {SEA_Y})">{floe(p + "fb", 300)}</g>')
    near = sea + rays + bub + top + floes
    return far, mid, near


art.BG["arctic_sea"] = bg_arctic_sea
art.PLACE["arctic_sea"] = "the Arctic sea, above and under the water"
