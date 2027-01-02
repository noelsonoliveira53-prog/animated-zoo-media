"""Pictures for zc_ep58 "Why Do Rhinos Have Horns?" (Savanna week, Dec 21 2026). New rigs and props only: no existing character, place or prop is
drawn differently (Mama Rhino is art_zc_ep12's "rhino" as it is, Tumble art2's "tumble" / "tumble_mud", the mud pool art3's, the acacia art_za_ep21's).

What the drawings show was read on Dec 21 2026 (quotes in episodes/zc_ep58.py): two horns, the front one bigger; a calf born without a horn, the
horn showing after a month or two; keratin like hair and fingernails; mud between the skin and the sun and the insects; digging up roots,
breaking branches, guiding a calf with the horn. The faces, colours and exact shapes are a cartoon.

Rigs (facing right, feet at y 0, the parts of "rhino"):
  rhino_calf       Juno: the rhino with a tiny horn bud, lighter skin, a rounder belly shade. Use it at about half Mama's scale.
  rhino_newborn    the same with no horn at all (picture board only).
  rhino_mud, rhino_calf_mud    the two with brown mud on the back, the side, the legs and the forehead.
Props (drawn IN FRONT of the actors, in the order they are listed):
  hornpeek(p)   one big horn pointing up, base at (0, 0), 190 tall: put it behind a grass_tall to show a pointy thing sliding along.
  mound(p)      a dry earth bank 420 wide, 170 tall, anchored at the ground; -roots: the roots inside, which rise out (hidden until shown).
  roots(p)      a bunch of three pale, plump roots with little hairs, anchored at its bottom middle; -in (all of it).
  crumbs(p)     clods of earth flying up, anchored at the ground; -c0..c4.
  branch(p)     a leafy acacia branch reaching in from the upper right, its leafy tip at (0, 0); -in (all of it: it tips down).
  bugs(p)       three tiny buzzing flies; -b0 -b1 -b2.
  keratinboard(p)  board: a big horn in the middle (-horn), a lock of hair left (-hair), a hand with fingernails right (-nail). 1000 x 640
  growboard(p)     board: a newborn with no horn (-p0), a small calf with a bud (-p1), a grown-up with a big horn (-p2). 1000 x 480
  mudboard(p)      board: skin from the side, a mud coat on it (-mud), sun rays (-sun) and bugs (-bugs) that stop at the mud. 1000 x 640
  jobsboard(p)     board: three jobs of a horn: digging roots (-p0), hooking a branch (-p1), guiding a calf (-p2). 1000 x 480
"""
import art, art2, kit
from art import INK
import art_zc_ep12 as R12

MUD = art2.MUD
CALF = dict(R12.RHI, fill="#b9b3b0", shade="#9f9995", light="#d8d3d0", far="#a5a09d")
H1 = "M396 -282 C404 -340 418 -400 440 -440 C452 -390 458 -330 460 -272Z"
H2 = "M334 -352 C340 -380 350 -404 362 -416 C370 -392 374 -366 376 -340Z"
SHINE = '<path d="M412 -300 q10 -50 26 -110" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>'
BUD1 = "M404 -286 C408 -312 418 -332 430 -342 C442 -328 450 -306 454 -276Z"
FLAT = "M400 -276 L402 -278 L404 -276Z"


def _calf(pid, bud=True):
    s = R12.rhino(pid, CALF)
    s = s.replace(H1, BUD1 if bud else FLAT).replace(H2, FLAT)
    assert SHINE in s
    return s.replace(SHINE, "")


def _muddy(pid, svg):
    """brown mud on a rhino: inside the body's outline, on the near legs, on the forehead and the cheek (it moves with the head)."""
    c0, c1, c2 = MUD
    body = (f'<clipPath id="{pid}-mc"><ellipse cx="-20" cy="-300" rx="270" ry="160"/></clipPath><g clip-path="url(#{pid}-mc)">'
            f'<path d="M-300 -470 L260 -470 L260 -330 C220 -270 180 -340 130 -300 C90 -250 40 -330 -10 -290 C-60 -240 -110 -330 -160 -280 C-210 -240 -250 -300 -300 -270Z" fill="{c0}"/>'
            f'<ellipse cx="-120" cy="-190" rx="60" ry="30" fill="{c0}"/><ellipse cx="70" cy="-200" rx="44" ry="24" fill="{c0}"/><circle cx="-210" cy="-220" r="20" fill="{c0}"/>'
            f'<path d="M-170 -424 q110 -34 230 -4" stroke="{c2}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    k = f'<g id="{pid}-bl">'
    assert k in svg
    svg = svg.replace(k, body + k, 1)
    for name, x in (("bl", -140), ("fl", 150)):
        k = f'<g id="{pid}-{name}">'; i = svg.index(k); j = svg.index("</g>", svg.index("</g>", i) + 4)      # the end of this leg's group (its outline group closes first)
        sock = f'<path d="M{x - 48} -40 L{x - 48} -120 q24 -30 48 0 q24 26 48 -6 L{x + 48} -40 Q{x + 48} 0 {x + 14} 0 L{x - 14} 0 Q{x - 48} 0 {x - 48} -40Z" fill="{c0}"/>'
        svg = svg[:j] + sock + svg[j:]
    k = f'<g id="{pid}-jaw"'
    head = f'<path d="M176 -420 C220 -446 270 -426 306 -392 C286 -380 280 -396 258 -384 C240 -372 222 -396 200 -372 C182 -356 168 -390 176 -420Z" fill="{c0}"/><ellipse cx="282" cy="-262" rx="26" ry="14" fill="{c0}"/>'
    return svg.replace(k, head + k, 1)


def _reg(name, build):
    art2.RIGS[name] = dict(art2.RIGS["rhino"], build=build)
    kit.PT[name] = dict(kit.PT["rhino"]); kit.BOX[name] = kit.BOX["rhino"]


_reg("rhino_calf", lambda p: _calf(p))
_reg("rhino_newborn", lambda p: _calf(p, False))
_reg("rhino_mud", lambda p: _muddy(p, R12.rhino(p)))
_reg("rhino_calf_mud", lambda p: _muddy(p, _calf(p)))

HORN, HORN_D, HORN_L = "#d9cdb8", "#a89878", "#f4ecdc"
EARTH, EARTH_D, EARTH_L = "#b08446", "#83602e", "#cfa566"
ROOT, ROOT_D = "#f0d9a8", "#b58f52"


def _horn(s=1.0, x=0, y=0):
    d = "M-62 0 C-50 -70 -26 -140 30 -190 C46 -130 60 -70 58 0 Q0 22 -62 0Z"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="{HORN}" stroke="{INK}" stroke-width="{10 / max(s, 1):.1f}" stroke-linejoin="round"/>'
            f'<path d="M-30 -10 C-22 -60 -6 -110 24 -150 M0 -6 C4 -50 14 -90 28 -120" stroke="{HORN_D}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'<path d="M-44 -14 C-36 -60 -18 -106 8 -140" stroke="{HORN_L}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def hornpeek(p): return f'<g id="{p}">{_horn(1.25)}</g>'


def _root(x, y, r, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 -92 C34 -92 40 -46 24 -14 C16 8 6 22 0 46 C-6 22 -16 8 -24 -14 C-40 -46 -34 -92 0 -92Z" fill="{ROOT}" stroke="{ROOT_D}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-22 -46 h16 M10 -30 h14 M-14 -12 h14" stroke="{ROOT_D}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-6 -92 q-14 -26 -30 -34 M0 -92 q0 -30 2 -44 M6 -92 q14 -24 28 -30" stroke="#8aa34e" stroke-width="9" fill="none" stroke-linecap="round"/></g>')


def _bunch(): return _root(-46, -52, -20, .95) + _root(48, -52, 20, .95) + _root(0, -50, 0, 1.05)


def roots(p): return f'<g id="{p}"><g id="{p}-in">{_bunch()}</g></g>'


def mound(p):
    body = (f'<path d="M-230 6 C-200 -60 -150 -150 -40 -168 C60 -180 150 -120 230 6Z" fill="{EARTH}" stroke="{EARTH_D}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-120 -96 q60 -50 130 -44" stroke="{EARTH_L}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path d="M-90 -30 l26 -22 l18 20 M40 -50 l24 -18 l22 22 M-10 -90 l18 -16" stroke="{EARTH_D}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>')
    tuft = "".join(f'<path d="M{x} -150 q{b} -40 {b * 2} -74" stroke="#c9a84a" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, b in ((-60, -9), (-44, -2), (-26, 6), (-8, 12)))
    return f'<g id="{p}"><g id="{p}-roots"><g transform="translate(20 -140)">{_bunch()}</g></g>{tuft}{body}</g>'


def crumbs(p):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-c{i}"><path d="M{x} {y} l18 -16 l22 6 l4 20 l-18 14 l-22 -6Z" fill="{EARTH}" stroke="{EARTH_D}" stroke-width="6" stroke-linejoin="round"/></g>'
                                     for i, (x, y) in enumerate(((-120, -40), (-60, -110), (0, -150), (60, -100), (120, -50)))) + '</g>'


def _leafs(p, n=9):
    out = ""
    for k in range(n):
        x = 30 + k * 34; y = -10 - k * 17; r = 60 if k % 2 else -130
        out += (f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 C16 -34 66 -40 92 -10 C66 14 22 18 0 0Z" fill="{("#7cb552", "#649a3e", "#8cc862")[k % 3]}" stroke="#3f7a2c" stroke-width="6" stroke-linejoin="round"/></g>')
    return out


def branch(p):
    d = "M0 0 C120 -50 260 -130 420 -210 C560 -276 700 -320 860 -350"
    return (f'<g id="{p}"><g id="{p}-in"><path d="{d}" stroke="{INK}" stroke-width="38" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#8a6238" stroke-width="24" fill="none" stroke-linecap="round"/>'
            f'{_leafs(p)}</g></g>')


def twig(p):
    """the broken-off leafy piece of the branch, lying on the ground; about 380 wide, anchored at its left end."""
    d = "M0 -14 C110 -30 240 -20 360 -40"
    lv = "".join(f'<g transform="translate({30 + k * 36} {-20 - (k % 2) * 6}) rotate({(-70, 20, -110, 40)[k % 4]})"><path d="M0 0 C16 -34 66 -40 92 -10 C66 14 22 18 0 0Z" fill="{("#7cb552", "#649a3e", "#8cc862")[k % 3]}" stroke="#3f7a2c" stroke-width="6" stroke-linejoin="round"/></g>' for k in range(9))
    return f'<g id="{p}"><g id="{p}-in"><path d="{d}" stroke="{INK}" stroke-width="32" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#8a6238" stroke-width="20" fill="none" stroke-linecap="round"/>{lv}</g></g>'


def _bug(x=0, y=0, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-10" cy="-18" rx="17" ry="9" fill="#e8f6ff" stroke="{INK}" stroke-width="4" transform="rotate(-30 -10 -18)"/>'
            f'<ellipse cx="12" cy="-18" rx="17" ry="9" fill="#e8f6ff" stroke="{INK}" stroke-width="4" transform="rotate(30 12 -18)"/><ellipse cx="0" cy="0" rx="19" ry="13" fill="#4a4a66" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="12" cy="-4" r="5" fill="#fff"/><circle cx="13" cy="-4" r="2.5" fill="{INK}"/></g>')


def bugs(p): return f'<g id="{p}">' + "".join(f'<g id="{p}-b{i}">{_bug(x, y, 1.15)}</g>' for i, (x, y) in enumerate(((-90, 0), (0, -50), (90, -6)))) + '</g>'


# ------------------------------------------------------------------ picture boards
def _card(col="#fffaf0", w=1000, h=640): return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{col}" stroke="{INK}" stroke-width="10"/>'
def _tile(x, w, col, h=520, y0=None): return f'<rect x="{x - w / 2}" y="{-h / 2 if y0 is None else y0}" width="{w}" height="{h}" rx="26" fill="{col}" stroke="{INK}" stroke-width="6"/>'


def keratinboard(p):
    hair = ('<path d="M-70 120 C-110 40 -90 -60 -30 -120 C-10 -140 30 -140 46 -116 C90 -50 96 50 60 130 C44 104 40 110 22 138 C8 108 -4 110 -18 142 C-34 108 -48 104 -70 120Z" fill="#8a4a24" stroke="#4a2410" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-54 90 C-70 20 -50 -50 -10 -100 M-10 100 C-24 30 -10 -50 14 -104 M36 96 C44 30 40 -40 28 -96" stroke="#c0743c" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M-44 -112 q50 -28 104 0 l-6 28 q-46 -22 -92 0Z" fill="#ff6f91" stroke="#b8324f" stroke-width="6" stroke-linejoin="round"/>')
    sk, sl = "#f0b98c", "#a8683c"
    fing = "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-23" y="-150" width="46" height="170" rx="23" fill="{sk}" stroke="{sl}" stroke-width="7"/>'
                   f'<path d="M-14 -108 L-14 -128 Q0 -150 14 -128 L14 -108 Q0 -98 -14 -108Z" fill="#ffe3ea" stroke="#d98aa0" stroke-width="5"/></g>' for x, y, r in ((-62, 20, -14), (-20, 2, -4), (24, 4, 6), (66, 26, 16)))
    hand = fing + (f'<g transform="translate(-80 84) rotate(-58)"><rect x="-22" y="-120" width="44" height="140" rx="22" fill="{sk}" stroke="{sl}" stroke-width="7"/><path d="M-13 -80 L-13 -98 Q0 -118 13 -98 L13 -80 Q0 -72 -13 -80Z" fill="#ffe3ea" stroke="#d98aa0" stroke-width="5"/></g>'
                   f'<path d="M-90 10 Q0 -30 92 14 L84 130 Q0 168 -78 130Z" fill="{sk}"/><path d="M-84 56 L-78 130 Q0 168 84 130 L92 40" fill="none" stroke="{sl}" stroke-width="7" stroke-linecap="round"/>')
    return (f'<g id="{p}">{_card()}{_tile(-320, 280, "#ffeef0")}{_tile(0, 320, "#fff3cf")}{_tile(320, 280, "#e6f4ff")}'
            f'<g id="{p}-hair"><g transform="translate(-320 10) scale(1.15)">{hair}</g></g><g id="{p}-horn">{_horn(1.75, -4, 180)}</g>'
            f'<g id="{p}-nail"><g transform="translate(332 44) scale(.84)">{hand}</g></g></g>')


def _ground(x, w, y=150, h=110): return f'<path d="M{x - w / 2 + 4} {y} L{x + w / 2 - 4} {y} L{x + w / 2 - 4} {y + h - 24} Q{x + w / 2 - 4} {y + h - 4} {x + w / 2 - 26} {y + h - 4} L{x - w / 2 + 26} {y + h - 4} Q{x - w / 2 + 4} {y + h - 4} {x - w / 2 + 4} {y + h - 24}Z" fill="#e0bf5c"/>'


def growboard(p):
    pan = lambda i, x, w, rig, s, col, dx=0: (f'<g id="{p}-p{i}">{_tile(x, w, col, 400, -140)}{_ground(x, w)}<g transform="translate({x + dx} 190) scale({s})">{art2.RIGS[rig]["build"](f"{p}r{i}")}</g></g>')
    return (f'<g id="{p}">{_card(h=480)}<g transform="translate(0 -60)">' + pan(0, -350, 236, "rhino_newborn", .24, "#e6f4ff", -16) + pan(1, -84, 260, "rhino_calf", .29, "#fff3cf", -18) + pan(2, 264, 400, "rhino", .45, "#ffeef0", -28) + '</g></g>')


def mudboard(p):
    sky = '<rect x="-470" y="-290" width="940" height="560" rx="26" fill="#bfe8ff"/>'
    skin = (f'<path d="M-470 110 Q0 60 470 110 L470 244 Q470 270 444 270 L-444 270 Q-470 270 -470 244Z" fill="#b4afac" stroke="#4a4542" stroke-width="9"/>'
            '<path d="M-380 190 q40 -16 80 0 M-120 180 q40 -16 80 0 M160 186 q40 -16 80 0" stroke="#8d8986" stroke-width="8" fill="none" stroke-linecap="round"/>')
    mud = (f'<g id="{p}-mud"><path d="M-470 118 Q0 66 470 118 L470 30 C420 -6 380 40 320 6 C260 -26 220 22 150 0 C90 -22 40 14 -20 -4 C-90 -26 -130 20 -200 2 C-270 -20 -310 30 -370 6 C-410 -8 -440 10 -470 30Z" fill="{MUD[0]}" stroke="{MUD[1]}" stroke-width="9" stroke-linejoin="round"/>'
           f'<path d="M-330 40 q60 -20 130 -4 M40 36 q70 -18 150 4" stroke="{MUD[2]}" stroke-width="13" fill="none" stroke-linecap="round"/></g>')
    sun = (f'<g id="{p}-sun"><circle cx="-330" cy="-200" r="66" fill="#ffd23f" stroke="#e8a020" stroke-width="8"/>'
           + "".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#ff9a2e" stroke-width="16" stroke-linecap="round"/><path d="M{x1 - 26} {y1 - 12} L{x1 + 3} {y1 + 6} L{x1 + 8} {y1 - 28}" stroke="#ff9a2e" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     for x0, y0, x1, y1 in ((-330, -110, -314, -36), (-270, -130, -222, -40), (-240, -168, -140, -52))) + '</g>')
    bg = f'<g id="{p}-bugs">{_bug(130, -70, 1.7)}{_bug(260, -110, 1.7)}{_bug(380, -64, 1.7)}</g>'
    return f'<g id="{p}">{_card()}{sky}{skin}{mud}{sun}{bg}</g>'


def _bent(pid, rig, rot, dy=0):
    """a rhino with its head turned (rot degrees down) for a board."""
    s = art2.RIGS[rig]["build"](pid)
    return s.replace(f'<g id="{pid}-neck">', f'<g id="{pid}-neck" transform="translate(0 {dy}) rotate({rot} 180 -380)">', 1)


def jobsboard(p):
    X = (-318, 0, 318); W = 296; cols = ("#fff3cf", "#e6f7e0", "#ffeef0")
    p0 = (f'<g transform="translate({X[0] - 58} 178) scale(.25)">{_bent(p + "a", "rhino", 52, 30)}</g><g transform="translate({X[0] + 78} 180) scale(.29)">{mound(p + "m").replace(f"{p}m-roots", f"{p}m-r")}</g>')
    p1 = (f'<g transform="translate({X[1] - 34} 178) scale(.27)">{_bent(p + "b", "rhino", -14)}</g><g transform="translate({X[1] + 40} 26) scale(.3)">'
          f'<path d="M0 0 C120 -50 200 -90 300 -130" stroke="{INK}" stroke-width="42" fill="none" stroke-linecap="round"/><path d="M0 0 C120 -50 200 -90 300 -130" stroke="#8a6238" stroke-width="26" fill="none" stroke-linecap="round"/>{_leafs(p + "l", 8)}</g>')
    p2 = (f'<g transform="translate({X[2] - 46} 178) scale(.25)">{_bent(p + "c", "rhino", 14)}</g><g transform="translate({X[2] + 78} 190) scale(.135)">{art2.RIGS["rhino_calf"]["build"](p + "d")}</g>')
    out = ""
    for i, inner in enumerate((p0, p1, p2)): out += f'<g id="{p}-p{i}">{_tile(X[i], W, cols[i], 400, -140)}{_ground(X[i], W)}{inner}</g>'
    return f'<g id="{p}">{_card(h=480)}<g transform="translate(0 -60)">{out}</g></g>'


# ------------------------------------------------------------------ places: the savanna places as they are, with the sky going on above for tall 9:16 views
import art3
import art_za_ep21 as A21
import art_za_ep28 as A28
import art_zc_ep47 as A47


def _tall(fn, col="#8fd6ff"):
    def bg(p):
        far, mid, near = fn(p); return A47._top(far, col), mid, near
    return bg


art.BG.update({"rh_hole": _tall(A21.bg_waterhole), "rh_sav": _tall(art2.bg_savanna), "rh_mud": _tall(art3.bg_mudhole), "rh_acacia": _tall(A21.bg_acacia), "rh_bush": _tall(A28.bg_bushland)})
art.PLACE.update({"rh_hole": "the water hole", "rh_sav": "the golden savanna", "rh_mud": "the mud pool", "rh_acacia": "the tall acacia tree", "rh_bush": "the bushy savanna"})


def mudfront(p):
    """art3's mud in front of an animal, going on far below the frame for tall 9:16 views."""
    return f'<g id="{p}"><rect x="-1460" y="380" width="3120" height="1600" fill="{MUD[0]}"/>{art3.mud_front(p + "f")}</g>'


def oneroot(p):
    """one single root (Juno's), anchored at its bottom; -in (all of it)."""
    return f'<g id="{p}"><g id="{p}-in">{_root(0, -50, 12)}</g></g>'
