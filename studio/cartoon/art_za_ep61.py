"""Pictures for za_ep61 "Who Lives in a Hole in the Big Cactus?" (Desert week, Dec 16 2026). New props only: no character, place or older prop
is drawn differently (Sandy is art.py's calf, Milo art.py's; cactusspot / hotdunes / dusk are art_za_ep27's, sandflat art_za_ep23's, night
art.py's; the saguaro is art_za_ep27.saguaro as drawn, the beetle art_zc_ep12.beetle, the moth art_zc_ep49.moth).

The elf owl is drawn from what was read on Dec 16 2026 (quotes in episodes/za_ep61.py): no "ear" tufts, a rounded head (Arizona-Sonora
Desert Museum: "Elf Owls do not have "ear tufts" or feathers on the top of their rounded heads."), "pale yellow" eyes with "thin white
"eyebrows"" and "grayish brown" feathers (Desert Museum), a "vertically-striped, buff-colored breast" (Texas Parks and Wildlife), short tail
(Audubon). The pink cheeks, the smile and the exact shades are a cartoon, not read today.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  elfowl(p)     the little owl sitting, front view: feet on y 0, about 300 wide and 400 tall at scale 1. Parts: -in (the whole owl: bob,
                tilt), -wl / -wr (the wings: rotate them out to fly, round (-96 -210) / (96 -210)), -head (turn it a little), -lids (both
                eyes shut: opacity 1 = closed, 0 = open; shown at the start when sleepy=True), -brows (the white eyebrows).
  elfowl_sleepy(p)  the same with the eyes shut.
  saghole(p)    art_za_ep27's saguaro (feet at y 0, about 820 tall) with a round old woodpecker hole high on its trunk at HOLE (0, -600).
                Parts: -dark (the dark inside of the hole), -eyes (two little pale yellow eyes inside the dark, hidden), -lids (dark lids over
                them: opacity 1 = closed), -peek (the owl's round head inside the hole, clipped by the hole's rim; its translate y 0 = just the
                top of the head shows, y -36 = the head and eyes peek out; hidden), -pklids (the peeking owl's lids).
  beetle(p)     art_zc_ep12.beetle (little black eyes), about 120 wide; anchored at its middle. -in for its scurry.
  moth(p)       art_zc_ep49.moth, about 160 wide; anchored at its body; -wl / -wr its wings.
  owl_thumb(p)  the thumbnail: a big saguaro trunk with the hole and two big pale yellow eyes looking out, anchored at the hole's middle.
"""
import art_za_ep27 as A27
import art_zc_ep12, art_zc_ep49

OW = {"fur": "#8f7d6a", "dark": "#685848", "light": "#bfae98", "belly": "#efe2c6", "streak": "#a8906f", "disc": "#e3d8c8", "iris": "#ffe36e",
      "beak": "#c9b27a", "foot": "#a89878", "line": "#3e3226", "brow": "#ffffff"}
HOLE = (0, -600)
INSIDE = "#1e1628"


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _eye(x, y, r, c=OW):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["iris"]}" stroke="{c["line"]}" stroke-width="{max(3, r * .12):.0f}"/>'
            f'<circle cx="{x + r * .06:.1f}" cy="{y + r * .06:.1f}" r="{r * .5:.1f}" fill="#1a1428"/>'
            f'<circle cx="{x + r * .28:.1f}" cy="{y - r * .26:.1f}" r="{r * .2:.1f}" fill="#fff"/>')


def _head(pid, c=OW, lids_shut=False):
    """the round head, no ear tufts (Desert Museum), centred on (0, -300), radius 110"""
    ln = c["line"]
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c["light"]}"/>' for x, y in ((-60, -380), (-20, -398), (24, -396), (62, -378), (-84, -340), (86, -340)))
    face = (f'<circle cx="-44" cy="-300" r="56" fill="{c["disc"]}"/><circle cx="44" cy="-300" r="56" fill="{c["disc"]}"/>'
            + _eye(-44, -302, 34, c) + _eye(44, -302, 34, c)
            + f'<path d="M-12 -268 L12 -268 L0 -240Z" fill="{c["beak"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/>'
            + f'<ellipse cx="-80" cy="-252" rx="13" ry="8" fill="#ff8fb1" opacity=".5"/><ellipse cx="80" cy="-252" rx="13" ry="8" fill="#ff8fb1" opacity=".5"/>')
    brows = (f'<g id="{pid}-brows"><path d="M-92 -344 Q-56 -366 -14 -340" stroke="{c["brow"]}" stroke-width="13" fill="none" stroke-linecap="round"/>'
             f'<path d="M92 -344 Q56 -366 14 -340" stroke="{c["brow"]}" stroke-width="13" fill="none" stroke-linecap="round"/></g>')
    lids = (f'<g id="{pid}-lids" opacity="{1 if lids_shut else 0}"><circle cx="-44" cy="-302" r="37" fill="{c["fur"]}"/><circle cx="44" cy="-302" r="37" fill="{c["fur"]}"/>'
            f'<path d="M-72 -298 Q-44 -282 -16 -298 M16 -298 Q44 -282 72 -298" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    return (f'<g id="{pid}-head">{_ol("<circle cx=\"0\" cy=\"-300\" r=\"110\"/>", ln, 8)}<circle cx="0" cy="-300" r="110" fill="{c["fur"]}"/>{spots}{face}{lids}{brows}'
            f'<ellipse cx="-40" cy="-384" rx="26" ry="10" fill="#fff" opacity=".2" transform="rotate(-18 -40 -384)"/></g>')


def elfowl(pid, c=OW, sleepy=False):
    ln = c["line"]
    wing = lambda s: (f'<g id="{pid}-w{"lr"[s > 0]}"><path d="M{s * 70} -240 C{s * 140} -230 {s * 150} -110 {s * 112} -30 L{s * 86} -58 L{s * 76} -24 L{s * 58} -66Z" '
                      f'fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
                      + "".join(f'<circle cx="{s * x}" cy="{y}" r="6" fill="{c["light"]}"/>' for x, y in ((100, -190), (116, -150), (108, -110), (92, -76)))
                      + '</g>')
    feet = "".join(f'<path d="M{x} -24 l-14 20 M{x} -24 l0 24 M{x} -24 l14 20" stroke="{c["foot"]}" stroke-width="11" fill="none" stroke-linecap="round"/>' for x in (-32, 32))
    tail = f'<path d="M-30 -30 L0 -6 L30 -30Z" fill="{c["dark"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
    body = (_ol('<ellipse cx="0" cy="-130" rx="100" ry="124"/>', ln, 8) + f'<ellipse cx="0" cy="-130" rx="100" ry="124" fill="{c["fur"]}"/>'
            + f'<ellipse cx="0" cy="-112" rx="66" ry="92" fill="{c["belly"]}"/>'
            + "".join(f'<path d="M{x} {y} v34" stroke="{c["streak"]}" stroke-width="7" stroke-linecap="round"/>'      # "vertically-striped" breast (TPWD)
                      for x, y in ((-36, -170), (0, -186), (36, -170), (-44, -118), (-12, -128), (20, -128), (48, -118), (-26, -74), (14, -72))))
    return (f'<g id="{pid}"><g id="{pid}-in">{tail}{wing(-1)}{wing(1)}{feet}{body}{_head(pid, c, sleepy)}'
            f'<g id="{pid}-jaw" opacity="0"></g><g id="{pid}-smile"></g><g id="{pid}-frown" opacity="0"></g></g></g>')


def elfowl_sleepy(pid): return elfowl(pid, sleepy=True)


def _peekhead(pid):
    """the owl's head, small, for inside the hole: centred on (0, 0), radius 32"""
    c = OW
    return (f'<g transform="scale(.29) translate(0 300)"><circle cx="0" cy="-300" r="110" fill="{c["fur"]}" stroke="{c["line"]}" stroke-width="14"/>'
            f'<circle cx="-44" cy="-300" r="56" fill="{c["disc"]}"/><circle cx="44" cy="-300" r="56" fill="{c["disc"]}"/>'
            + _eye(-44, -302, 34) + _eye(44, -302, 34)
            + f'<path d="M-12 -268 L12 -268 L0 -240Z" fill="{c["beak"]}" stroke="{c["line"]}" stroke-width="5"/>'
            f'<path d="M-92 -344 Q-56 -366 -14 -340 M92 -344 Q56 -366 14 -340" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-pklids" opacity="0"><circle cx="-44" cy="-302" r="37" fill="{c["fur"]}"/><circle cx="44" cy="-302" r="37" fill="{c["fur"]}"/></g></g>')


def saghole(p):
    hx, hy = HOLE
    rim = f'<ellipse cx="{hx}" cy="{hy}" rx="40" ry="48" fill="#6a5034" stroke="#24324a" stroke-width="6"/>'
    clip = f'<clipPath id="{p}cl"><ellipse cx="{hx}" cy="{hy}" rx="33" ry="41"/></clipPath>'
    eyes = (f'<g id="{p}-eyes" opacity="0">'
            + "".join(f'<circle cx="{hx + x}" cy="{hy - 6}" r="11" fill="#ffe36e"/><circle cx="{hx + x + 1}" cy="{hy - 5}" r="5.5" fill="#1a1428"/>'
                      f'<circle cx="{hx + x + 3}" cy="{hy - 9}" r="2.4" fill="#fff"/>' for x in (-13, 13))
            + f'<g id="{p}-lids" opacity="0"><circle cx="{hx - 13}" cy="{hy - 6}" r="12.5" fill="{INSIDE}"/><circle cx="{hx + 13}" cy="{hy - 6}" r="12.5" fill="{INSIDE}"/></g></g>')
    peek = f'<g id="{p}-peek" opacity="0"><g transform="translate({hx} {hy + 40})">{_peekhead(p)}</g></g>'
    return (f'<g id="{p}"><defs>{clip}</defs>{A27.saguaro(p + "sg")}{rim}'
            f'<g clip-path="url(#{p}cl)"><ellipse id="{p}-dark" cx="{hx}" cy="{hy}" rx="33" ry="41" fill="{INSIDE}"/>{eyes}{peek}</g>'
            f'<path d="M{hx - 34} {hy + 30} Q{hx} {hy + 52} {hx + 34} {hy + 30}" stroke="#4a3a26" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def beetle(p): return f'<g id="{p}"><g id="{p}-in">{art_zc_ep12.beetle(p + "b")}</g></g>'


def moth(p):
    m = art_zc_ep49.moth(p + "m").replace(f'id="{p}m-wl"', f'id="{p}-wl"').replace(f'id="{p}m-wr"', f'id="{p}-wr"')
    return f'<g id="{p}"><circle cx="0" cy="-6" r="78" fill="#fff8d0" opacity=".22"/><circle cx="0" cy="-6" r="50" fill="#fff8d0" opacity=".25"/>{m}</g>'      # a soft glow: the brown moth on the night sky


def owl_thumb(p):
    G, D = "#3fa65f", "#2c8048"
    eye = lambda x: (f'<circle cx="{x}" cy="-10" r="62" fill="#ffe36e" stroke="#3e3226" stroke-width="8"/><circle cx="{x + 4}" cy="-6" r="32" fill="#1a1428"/>'
                     f'<circle cx="{x + 20}" cy="-26" r="12" fill="#fff"/>')
    return (f'<g id="{p}"><rect x="-330" y="-900" width="660" height="1900" rx="300" fill="#24324a"/><rect x="-310" y="-880" width="620" height="1860" rx="290" fill="{G}"/>'
            + "".join(f'<path d="M{x} -860 V980" stroke="{D}" stroke-width="22"/>' for x in (-190, -70, 70, 190))
            + f'<ellipse cx="0" cy="0" rx="240" ry="280" fill="#6a5034" stroke="#24324a" stroke-width="14"/><ellipse cx="0" cy="6" rx="200" ry="240" fill="{INSIDE}"/>'
            f'<circle cx="0" cy="40" r="170" fill="{OW["fur"]}"/>'
            f'<path d="M-150 -78 Q-90 -118 -20 -76 M150 -78 Q90 -118 20 -76" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round"/>'
            + eye(-74) + eye(74) + f'<path d="M-20 54 L20 54 L0 90Z" fill="{OW["beak"]}" stroke="#3e3226" stroke-width="6"/></g>')
