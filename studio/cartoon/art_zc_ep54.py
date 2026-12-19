"""Pictures for zc_ep54 "How Does a Polar Bear Keep Its Fur Clean?" (Dec 19 2026). New poses and props only: no character, place or older
prop is drawn differently (Poppy and Mama are art2's "bear", swimming art_zc_ep27's "bear_swim"; the places are art2 / art_za_ep10 /
art_za_ep34 / art_zc_ep27's Arctic places as they are).

Kinds (registered into art2.RIGS, kit.PT, kit.BOX); each wraps the existing drawing and only ADDS soft messy spots that the engine can fade:
  "bear_mess"       Poppy standing, messy after lunch: spots on her muzzle (part -mm, in the head), her near front paw (-mp, in the leg),
                    her chest (-mc) and her back (-mb).
  "bear_messback"   Poppy standing, only the spot on her back left (-mb): after licking her paws, chest and muzzle.
  "bear_swim_mess"  Poppy swimming, the spot on her back (-mb), which the sea washes away.
  "bear_back"       Poppy (or Mama) lying on her back in the snow, four paws up (-fl, -fl2, -bl, -bl2), her head resting on the right, face up.
Props:
  cleanboard(p)  picture board (1300 x 760): left a messy, wet cub with cold blue lines (-cold, -messy); right a clean, fluffy cub with a warm
                 glow (-clean, -glow). PBI: "Polar bears like to be clean and dry because matted, dirty, and wet fur is a poor insulator."
  lickboard(p)   picture board: a cub licking its paw (-bear; its paw -bearl-fl lifts to the mouth), sparkles where it is clean (-spark).
                 PBI: "spend up to 15 minutes washing off, licking their paws, chests, and muzzles."
  swimboard(p)   picture board: a cub swimming, spots floating off its back (-dirt), bubbles (-bub). WWF: "After feeding, polar bears will
                 usually wash themselves by taking a swim or rolling in the snow."
  rollboard(p)   picture board: a cub on its back in the snow, paws up (-bear), snow puffs (-puff), water drops leaving its fur (-drops).
                 Burke Museum: "Polar bears use snow like a towel." PBS: "drying off after a swim - rolling around in the snow!"
  snowpuff(p)    a burst of snow puffs (parts -a, -b, -c), anchored at its middle.
  sparkle(p)     three little shine stars (parts -a, -b, -c), anchored at its middle.
  shakedrops(p)  water drops flying out to both sides (parts -l, -r), anchored at its middle.
"""
import math
import art, art2, kit
from art import INK
import art_zc_ep27 as A27
from art_za_ep33 import _sun

W, H = 1300, 760
MESS, MESS_D = "#b9926e", "#9a7352"


def _spot(x, y, r, rot=0):
    """A soft messy smudge: a blob of three circles and a darker crumb."""
    return (f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{r}" ry="{r * .72:.0f}" fill="{MESS}" opacity=".88"/>'
            f'<circle cx="{r * .62:.0f}" cy="{-r * .38:.0f}" r="{r * .42:.0f}" fill="{MESS}" opacity=".88"/><circle cx="{-r * .55:.0f}" cy="{r * .3:.0f}" r="{r * .36:.0f}" fill="{MESS}" opacity=".88"/>'
            f'<circle cx="{r * .15:.0f}" cy="{r * .05:.0f}" r="{r * .2:.0f}" fill="{MESS_D}" opacity=".8"/></g>')


def _add(svg, pid, muzzle=True, paws=True, chest=True, back=True):
    if muzzle:      # in the head, so it moves with a nod
        cheek = '<ellipse cx="266" cy="-284" rx="17" ry="10" fill="#ff8fb1" opacity=".6"/></g>'
        svg = svg.replace(cheek, f'<ellipse cx="266" cy="-284" rx="17" ry="10" fill="#ff8fb1" opacity=".6"/><g id="{pid}-mm">{_spot(318, -250, 26, 10)}{_spot(286, -232, 16)}</g></g>', 1)
    if paws:        # in the near front leg, so it lifts with the paw
        key = f'<g id="{pid}-fl">'
        i = svg.index(key); j = svg.index('</g>', svg.index('</g>', i) + 4)      # the leg: <g -fl> <g outline>..</g> fill, pads </g>
        svg = svg[:j] + f'<g id="{pid}-mp">{_spot(134, -36, 26, -8)}{_spot(158, -70, 14)}</g>' + svg[j:]
    extra = ""
    if chest: extra += f'<g id="{pid}-mc">{_spot(150, -168, 30, 20)}</g>'
    if back: extra += f'<g id="{pid}-mb">{_spot(-70, -312, 34, -12)}{_spot(-130, -290, 18)}</g>'
    if extra:       # on the body, under the near legs and the head
        neck = f'<g id="{pid}-neck">'
        k = svg.index(neck)
        nl = svg.rfind(f'<g id="{pid}-bl">', 0, k)
        at = nl if nl > 0 else k
        svg = svg[:at] + extra + svg[at:]
    return svg


def bear_mess(pid, **kw): return _add(art2.bear(pid), pid, **kw)
def bear_swim_mess(pid): return _add(A27.bear_swim(pid), pid, muzzle=False, paws=False, chest=False, back=True)


def bear_back(pid, c=art2.BEAR):
    """Lying on the back in the snow, paws up: the body flat on the snow, four legs up, the head resting on the right, the face turned up."""
    ln = c["line"]
    full = art2.bear(pid)
    neck = full[full.index(f'<g id="{pid}-neck">'):-len('</g>')]
    def leg(x, far, name, rot):
        col = c["far"] if far else c["fill"]; sh = f'<rect x="{x - 44}" y="-330" width="88" height="170" rx="40"/>'
        pad = f'<ellipse cx="{x}" cy="-318" rx="30" ry="14" fill="#3f3a36" opacity=".85"/>'
        return f'<g id="{pid}-{name}"><g transform="rotate({rot} {x} -190)">{art2._ol(sh, ln)}<rect x="{x - 44}" y="-330" width="88" height="170" rx="40" fill="{col}"/>{pad}</g></g>'
    body = art2._ol('<ellipse cx="-10" cy="-120" rx="214" ry="118"/>', ln) + f'<ellipse cx="-10" cy="-120" rx="214" ry="118" fill="{c["fill"]}"/>'
    belly = f'<ellipse cx="-10" cy="-170" rx="150" ry="58" fill="{c["light"]}"/><path d="M-220 -100 A214 118 0 0 0 200 -100 A260 160 0 0 1 -220 -100Z" fill="{c["shade"]}" opacity=".7"/>'
    tail = f'<g id="{pid}-tail">{art2._ol("<circle cx=\"-222\" cy=\"-70\" r=\"28\"/>", ln, 7)}<circle cx="-222" cy="-70" r="28" fill="{c["fill"]}"/></g>'
    head = f'<g transform="translate(40 190) rotate(-48 214 -306)">{neck}</g>'
    sh = '<ellipse cx="0" cy="6" rx="250" ry="18" fill="#000" opacity=".12"/>'
    far = leg(-150, True, "bl2", -14) + leg(70, True, "fl2", 14)
    near = leg(-96, False, "bl", 8) + leg(130, False, "fl", -8)
    return f'<g id="{pid}">{sh}{tail}{far}{body}{belly}{near}{head}</g>'


BEAR_RIG = art2.RIGS["bear"]
art2.RIGS["bear_mess"] = dict(BEAR_RIG, build=lambda p: bear_mess(p))
art2.RIGS["bear_messback"] = dict(BEAR_RIG, build=lambda p: bear_mess(p, muzzle=False, paws=False, chest=False))
art2.RIGS["bear_swim_mess"] = dict(art2.RIGS["bear_swim"], build=lambda p: bear_swim_mess(p))
art2.RIGS["bear_back"] = dict(BEAR_RIG, build=lambda p: bear_back(p), legs=None, hip=-190)

kit.PT["bear"] = {"head": (240, -300), "eye": (246, -330), "body": (-10, -212), "top": (214, -440), "paw": (140, -20), "feet": (0, 0), "all": (60, -230)}
kit.BOX["bear"] = (-250, 380, -450)
kit.PT["bear_mess"] = kit.PT["bear_messback"] = kit.PT["bear"]
kit.BOX["bear_mess"] = kit.BOX["bear_messback"] = kit.BOX["bear"]
kit.PT["bear_swim"] = {"head": (240, -300), "eye": (246, -330), "body": (-10, -212), "top": (214, -440), "paw": (266, -60), "back": (-260, -150), "feet": (0, 0), "all": (40, -230)}
kit.BOX["bear_swim"] = (-350, 380, -450)
kit.PT["bear_swim_mess"] = kit.PT["bear_swim"]; kit.BOX["bear_swim_mess"] = kit.BOX["bear_swim"]
kit.PT["bear_back"] = {"head": (254, -120), "eye": (262, -150), "body": (-10, -140), "top": (240, -260), "paw": (130, -320), "feet": (0, 0), "all": (40, -170)}
kit.BOX["bear_back"] = (-260, 400, -360)


# ------------------------------------------------------------------ small props
def snowpuff(p):
    def burst(n, dx):
        return f'<g id="{p}-{n}" transform="translate({dx} 0)">' + "".join(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#b9d6ef" stroke-width="6"/>' for x, y, r in ((0, 0, 36), (-44, -26, 26), (40, -34, 22), (-14, -60, 18))) + '</g>'
    return f'<g id="{p}">{burst("a", -120)}{burst("b", 0)}{burst("c", 130)}</g>'


def _star(x, y, r, col="#ffe36e"):
    d = " ".join(f"{x + (r if k % 2 == 0 else r * .38) * math.cos(math.pi / 4 * k - math.pi / 2):.0f} {y + (r if k % 2 == 0 else r * .38) * math.sin(math.pi / 4 * k - math.pi / 2):.0f}" for k in range(8))
    return f'<path d="M{d}Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'


def sparkle(p):
    return f'<g id="{p}"><g id="{p}-a">{_star(-70, 10, 40)}</g><g id="{p}-b">{_star(30, -50, 52, "#ffffff")}</g><g id="{p}-c">{_star(90, 30, 30)}</g></g>'


def _drop(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -50 C30 -10 32 22 0 30 C-32 22 -30 -10 0 -50Z" fill="#7cc4ff" stroke="#2c7fc1" stroke-width="7"/>'
            f'<ellipse cx="-10" cy="6" rx="7" ry="11" fill="#fff" opacity=".7"/></g>')


def shakedrops(p):
    left = "".join(_drop(x, y, s, r) for x, y, s, r in ((-260, -40, .9, -60), (-330, 40, .7, -80), (-220, 90, .6, -100), (-300, -130, .6, -40)))
    right = "".join(_drop(x, y, s, r) for x, y, s, r in ((260, -60, .9, 60), (330, 30, .7, 80), (230, 100, .6, 100), (300, -150, .6, 40)))
    return f'<g id="{p}"><g id="{p}-l">{left}</g><g id="{p}-r">{right}</g></g>'


# ------------------------------------------------------------------ picture boards
def _frame(): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
def _clip(p): return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'
def _board(p, inner): return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{inner}</g>{_frame()}</g>'
def _snowfloor(y=190, sky="#bfe6ff"):
    return (f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="{sky}"/>'
            f'<path d="M{-W / 2} {y} C-300 {y - 30} 300 {y + 30} {W / 2} {y - 10} L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#ffffff"/>'
            f'<path d="M{-W / 2} {y + 100} C-200 {y + 80} 200 {y + 130} {W / 2} {y + 90}" stroke="#dcecfb" stroke-width="14" fill="none"/>')


def cleanboard(p):
    mid = f'<path d="M0 {-H / 2} V{H / 2}" stroke="{INK}" stroke-width="8"/>'
    left = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#cfe6f7"/>'
    right = f'<rect x="0" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#ffe9c4"/>'
    floor = f'<path d="M{-W / 2} 230 L{W / 2} 230 L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="#ffffff"/>'
    messy = f'<g id="{p}-messy" transform="translate(-340 250) scale(.62)">{bear_mess(p + "bm")}</g>'
    drips = "".join(_drop(x, y, .55) for x, y in ((-470, -20), (-230, -40), (-410, 80)))
    cold = (f'<g id="{p}-cold">' + "".join(f'<path d="M{x} {y} q-24 -20 0 -40 q24 -20 0 -40" stroke="#3f8fd8" stroke-width="12" fill="none" stroke-linecap="round"/>'
                                          for x, y in ((-560, 60), (-130, 40), (-560, -120))) + drips + '</g>')
    glow = f'<g id="{p}-glow"><ellipse cx="330" cy="120" rx="270" ry="210" fill="#ffb347" opacity=".35"/><ellipse cx="330" cy="130" rx="190" ry="150" fill="#ffb347" opacity=".4"/></g>'
    clean = f'<g id="{p}-clean" transform="translate(300 250) scale(.62)">{art2.bear(p + "bc")}</g>'
    sun = f'<g transform="translate(520 -260)">{_sun(46)}</g>'
    return _board(p, left + right + floor + glow + cold + messy + clean + sun) .replace(_frame(), mid + _frame())


def lickboard(p):
    bg = _snowfloor(200, "#d7efff")
    b = art2.bear(p + "bl")
    b = b.replace(f'<g id="{p}bl-jaw" opacity="0">', f'<g id="{p}bl-jaw" opacity="1">', 1)
    tongue = f'<g id="{p}-tongue"><path d="M300 -238 q24 -8 40 10 q6 30 -22 30 q-24 -4 -18 -40Z" fill="#ff8fb1" stroke="#6a5a4c" stroke-width="6"/></g>'
    b = b[:-len('</g>')] + tongue + '</g>'
    bear = f'<g id="{p}-bear" transform="translate(-110 300) scale(1.0)">{b}</g>'
    spark = f'<g id="{p}-spark" transform="translate(330 -150)">{sparkle(p + "sp")}</g>'
    return _board(p, bg + bear + spark)


def swimboard(p):
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#bfe6ff"/>'
    sea = (f'<rect x="{-W / 2}" y="-40" width="{W}" height="{H}" fill="#5fb3e6"/>'
           f'<path d="M{-W / 2} -40 ' + " ".join("q50 -22 100 0 q50 22 100 0" for _ in range(8)) + '" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/>')
    bear = f'<g id="{p}-bear" transform="translate(-60 170) scale(.85)">{A27.bear_swim(p + "bs")}</g>'
    dirt = f'<g id="{p}-dirt">{_spot(-330, 20, 26)}{_spot(-430, 80, 18)}{_spot(-380, 150, 14)}</g>'
    bub = f'<g id="{p}-bub">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffffff" stroke-width="6" opacity=".8"/>' for x, y, r in ((-250, 180, 16), (-200, 260, 11), (300, 220, 14), (380, 140, 10))) + '</g>'
    spark = f'<g id="{p}-spark" transform="translate(-40 -150) scale(.8)">{sparkle(p + "sp")}</g>'
    return _board(p, sky + sea + bear + dirt + bub + spark)


def rollboard(p):
    bg = _snowfloor(170, "#cfeaff")
    bear = f'<g id="{p}-bear" transform="translate(-30 300) scale(.9)">{bear_back(p + "bb")}</g>'
    puff = f'<g id="{p}-puff" transform="translate(-20 250) scale(.9)">{snowpuff(p + "pf")}</g>'
    drops = f'<g id="{p}-drops">' + "".join(_drop(x, y, .6) for x, y in ((-420, -60), (330, -110), (420, 0), (-300, -170))) + '</g>'
    return _board(p, bg + drops + bear + puff)
