"""Pictures for za_ep44 "Who Is Gliding Between the Night Trees?" (Night forest week, Dec 9 2026). A new animal (as props), a new place and new
props only: no character, place or older prop is drawn differently (Hazel is art2 "hedgehog", Puff is art_za_ep06's "bat" rig, the night places
are art2 "nightforest", art_za_ep17 "leafwood" / "logglade", art_za_ep29 "moonpond" and art_za_ep40 "owlwood", used as they are).

The flying squirrel (no voice, drawn as props, not a rig). From the sources read Dec 9 2026: back gray-brown (NWF "gray-brown", MDC "mostly gray
on top", NCWRC "light brown"), belly white (MDC, NWF, NCWRC), big dark eyes (NPS "large eyes ... almost entirely black", NCWRC "big saucer-like
eyes"), a furry skin from the wrists to the ankles (NatGeo, NPS, NCWRC), a long flat fluffy tail (NatGeo "long, fluffy tails", NPS "flat tail").
Cartoon choices, not read: the pink cheeks, the smile, the ear shape, the exact shade.
  glider(p, dark=False)  the squirrel gliding, seen from below: arms and legs out, the furry skin (-skin) stretched between them, the flat tail
                         (-tail) behind, big dark eyes (-eyes, with -lids). About 300 wide and 260 tall at scale 1. Anchored at its middle.
                         dark=True: the same shape as a dark shadow with two shining eyes (the mystery in the trees).
  squirrel(p)            the squirrel sitting up, side-ish view: body, white belly, the skin folded along its side (a soft fringe), big dark eyes
                         (-eyes, -lids), the fluffy tail curled up behind (-tail). Feet on y = 0, about 150 wide and 230 tall at scale 1.
  glidepath(p)           two little trees and a dashed curved arrow from the top of one to the trunk of the other. Anchored at the middle.
  leaffall(p)            one leaf with a dashed zig-zag line down to the ground under it (a leaf falls down). Anchored at the leaf.
Place "glidewood": the night wood between two tall trees (left trunk x 180-400, right trunk x 1520-1740, leafy crowns above 300), a wide open
  sky in the middle with the moon, so a glide reads from one trunk to the other. Ground (feet) at y 945.
"""
import art, art2, kit
from art import eye
import art_za_ep17 as A17

SQ = {"fur": "#9a8b7c", "dark": "#6f6155", "light": "#b9ab9b", "belly": "#f6f1e7", "skin": "#a89888", "edge": "#d8cdbf", "line": "#4a3a30",
      "eye": "#20161a", "nose": "#e88a9a"}


def _face(p, c, x=0, y=0, r=26):
    """Two big dark eyes, a pink nose, a small smile; centred on (x, y)."""
    ln = c["line"]
    eyes = (f'<g id="{p}-eyes">' + eye(f"{p}-eyeL", x - 30, y - 6, r, iris=c["eye"], lid=c["fur"]) + eye(f"{p}-eyeR", x + 30, y - 6, r, iris=c["eye"], lid=c["fur"])
            + f'<g id="{p}-lids" opacity="0"><circle cx="{x - 30}" cy="{y - 6}" r="{r + 2}" fill="{c["fur"]}"/><circle cx="{x + 30}" cy="{y - 6}" r="{r + 2}" fill="{c["fur"]}"/>'
            + f'<path d="M{x - 52} {y - 6} H{x - 8} M{x + 8} {y - 6} H{x + 52}" stroke="{ln}" stroke-width="5" stroke-linecap="round"/></g></g>')
    return (eyes + f'<ellipse cx="{x}" cy="{y + 26}" rx="9" ry="7" fill="{c["nose"]}" stroke="{ln}" stroke-width="4"/>'
            + f'<path d="M{x - 12} {y + 38} Q{x} {y + 48} {x + 12} {y + 38}" stroke="{ln}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="{x - 52}" cy="{y + 26}" rx="11" ry="7" fill="#ff8fb1" opacity=".55"/><ellipse cx="{x + 52}" cy="{y + 26}" rx="11" ry="7" fill="#ff8fb1" opacity=".55"/>')


def glider(p, dark=False, c=SQ):
    ln = c["line"]
    if dark:
        sh = "#1a2147"
        skin = '<path d="M-150 -70 C-90 -40 -60 -40 -50 -60 L50 -60 C60 -40 90 -40 150 -70 C140 0 150 60 130 110 C80 80 50 90 40 100 L-40 100 C-50 90 -80 80 -130 110 C-150 60 -140 0 -150 -70Z"/>'
        tail = '<path d="M-26 96 C-34 160 -20 220 0 250 C20 220 34 160 26 96Z"/>'
        head = '<circle cx="0" cy="-86" r="54"/><circle cx="-40" cy="-130" r="16"/><circle cx="40" cy="-130" r="16"/>'
        shine = lambda x: f'<circle cx="{x}" cy="-92" r="16" fill="#ffe98a" opacity=".25"/><circle cx="{x}" cy="-92" r="8" fill="#ffe98a"/>'
        return (f'<g id="{p}"><g fill="{sh}" opacity=".95"><g id="{p}-tail">{tail}</g><g id="{p}-skin">{skin}</g>{head}</g>'
                f'<g id="{p}-eyes">{shine(-20)}{shine(20)}<g id="{p}-lids" opacity="0"></g></g></g>')
    skin_d = "M-150 -70 C-90 -40 -60 -40 -50 -60 L50 -60 C60 -40 90 -40 150 -70 C140 0 150 60 130 110 C80 80 50 90 40 100 L-40 100 C-50 90 -80 80 -130 110 C-150 60 -140 0 -150 -70Z"
    skin = (f'<g id="{p}-skin"><path d="{skin_d}" fill="{c["skin"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-140 -50 C-128 0 -132 60 -120 96 M140 -50 C128 0 132 60 120 96" stroke="{c["edge"]}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M-100 -30 C-96 10 -98 50 -90 80 M100 -30 C96 10 98 50 90 80" stroke="{c["light"]}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    paws = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="12" fill="{c["light"]}" stroke="{ln}" stroke-width="5"/>' for x, y in ((-152, -72), (152, -72), (-132, 112), (132, 112)))
    tail = (f'<g id="{p}-tail"><path d="M-30 90 C-44 150 -30 214 0 250 C30 214 44 150 30 90Z" fill="{c["fur"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M0 110 V230" stroke="{c["light"]}" stroke-width="8" stroke-linecap="round" opacity=".7"/></g>')
    body = (f'<ellipse cx="0" cy="20" rx="62" ry="92" fill="{c["fur"]}" stroke="{ln}" stroke-width="8"/><ellipse cx="0" cy="26" rx="44" ry="74" fill="{c["belly"]}"/>')
    ears = "".join(f'<ellipse cx="{s * 40}" cy="-132" rx="18" ry="22" fill="{c["fur"]}" stroke="{ln}" stroke-width="6"/><ellipse cx="{s * 40}" cy="-130" rx="9" ry="12" fill="#e9b7b0"/>' for s in (-1, 1))
    head = ears + f'<circle cx="0" cy="-86" r="58" fill="{c["fur"]}" stroke="{ln}" stroke-width="8"/><ellipse cx="0" cy="-64" rx="38" ry="26" fill="{c["belly"]}"/>' + _face(p, c, 0, -92, 21)
    return f'<g id="{p}">{tail}{skin}{paws}{body}{head}</g>'


def squirrel(p, c=SQ):
    ln = c["line"]
    tail = (f'<g id="{p}-tail"><path d="M-40 -20 C-110 -30 -130 -120 -110 -190 C-96 -240 -50 -250 -40 -220 C-70 -200 -84 -150 -70 -100 C-60 -70 -40 -50 -30 -40Z" '
            f'fill="{c["fur"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-90 -110 C-100 -150 -90 -190 -66 -214" stroke="{c["light"]}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/></g>')
    body = (f'<ellipse cx="0" cy="-70" rx="58" ry="72" fill="{c["fur"]}" stroke="{ln}" stroke-width="8"/>'
            f'<ellipse cx="6" cy="-62" rx="38" ry="56" fill="{c["belly"]}"/>'
            f'<path d="M-58 -96 C-74 -60 -70 -20 -50 -6 M58 -96 C74 -60 70 -20 50 -6" stroke="{c["edge"]}" stroke-width="10" fill="none" stroke-linecap="round"/>')      # the folded skin along each side
    feet = "".join(f'<ellipse cx="{x}" cy="-6" rx="24" ry="10" fill="{c["light"]}" stroke="{ln}" stroke-width="5"/>' for x in (-26, 26))
    arms = "".join(f'<ellipse cx="{x}" cy="-44" rx="11" ry="9" fill="{c["light"]}" stroke="{ln}" stroke-width="5"/>' for x in (-14, 26))
    ears = "".join(f'<ellipse cx="{s * 38}" cy="-212" rx="17" ry="21" fill="{c["fur"]}" stroke="{ln}" stroke-width="6"/><ellipse cx="{s * 38}" cy="-210" rx="8" ry="11" fill="#e9b7b0"/>' for s in (-1, 1))
    head = (f'<g id="{p}-head">{ears}<circle cx="0" cy="-168" r="56" fill="{c["fur"]}" stroke="{ln}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="-146" rx="36" ry="24" fill="{c["belly"]}"/>{_face(p, c, 0, -172, 20)}</g>')
    sh = '<ellipse cx="0" cy="2" rx="62" ry="9" fill="#000" opacity=".15"/>'
    return f'<g id="{p}">{sh}{tail}<g id="{p}-body">{body}{feet}{arms}{head}</g></g>'


def glidepath(p):
    tree = lambda x, h: (f'<rect x="{x - 22}" y="{-h}" width="44" height="{h}" fill="#7a5a40" stroke="#4a3a30" stroke-width="6"/>'
                         f'<ellipse cx="{x}" cy="{-h}" rx="110" ry="70" fill="#4c9472" stroke="#2f6a5a" stroke-width="6"/>')
    return (f'<g id="{p}" transform="translate(0 180)">{tree(-330, 380)}{tree(330, 260)}'
            f'<path id="{p}-arc" d="M-280 -380 C-120 -420 140 -330 290 -170" stroke="#ff8a3d" stroke-width="14" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/>'
            f'<path d="M262 -206 L306 -150 L236 -146Z" fill="#ff8a3d" stroke="#c45a1c" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-500 0 H500" stroke="#8a7a5a" stroke-width="8"/></g>')


def leaffall(p):
    return (f'<g id="{p}"><path d="M0 40 L-60 120 L40 200 L-40 290 L20 360" stroke="#dfe8ff" stroke-width="9" fill="none" stroke-dasharray="18 16" stroke-linecap="round"/>'
            f'<g id="{p}-leaf"><path d="M-40 0 C-16 -34 16 -34 40 0 C16 34 -16 34 -40 0Z" fill="#e08b3c" stroke="#5a2e1a" stroke-width="6"/>'
            f'<path d="M-34 0 H34" stroke="#7a4a22" stroke-width="5"/></g></g>')


# ------------------------------------------------------------------ the place
def _bigtree(x0, x1, top=-200, branch=None):
    m = (x0 + x1) / 2
    t = (f'<path d="M{x0} 905 C{x0 + 20} 700 {x0 + 30} 300 {x0 + 10} {top} L{x1 - 10} {top} C{x1 - 30} 300 {x1 - 20} 700 {x1} 905Z" fill="#5a4636" stroke="#3a2c22" stroke-width="10"/>'
         + "".join(f'<path d="M{m + dx} {y} q16 50 0 110" stroke="#3e2f24" stroke-width="9" fill="none" stroke-linecap="round"/>' for dx, y in ((-50, 160), (40, 420), (-30, 640), (60, 260)))
         + f'<path d="M{x0 - 40} 908 C{x0 - 10} 885 {x0 + 10} 865 {x0 + 30} 835 M{x1 + 40} 908 C{x1 + 10} 885 {x1 - 10} 865 {x1 - 30} 835" stroke="#5a4636" stroke-width="36" fill="none" stroke-linecap="round"/>')
    if branch:
        bx, by, s = branch
        t += (f'<path d="M{m} {by + 26} C{m + s * 120} {by + 20} {m + s * 220} {by + 6} {bx} {by} C{bx + s * 14} {by - 6} {bx + s * 6} {by - 22} {bx - s * 10} {by - 20} '
              f'C{m + s * 200} {by - 18} {m + s * 120} {by - 10} {m} {by - 14}Z" fill="#5a4636" stroke="#3a2c22" stroke-width="8" stroke-linejoin="round"/>')
    crown = "".join(f'<ellipse cx="{m + dx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"/>' for dx, y, rx, ry, col in
                    ((0, -60, 330, 170, "#2f6a5a"), (-200, 30, 200, 110, "#3a7f6a"), (210, 40, 210, 110, "#3a7f6a"), (-60, 90, 150, 70, "#3a7f6a")))
    return t + crown


def bg_glidewood(p):
    far = (art._sky(p, "#2b3f8f", "#5a6fc0", y1=1100) + A17._stars(44, 40, 460) + A17._moon(960, 200, 90)
           + "".join(f'<path d="M{x} 780 L{x + 90} {460 - h} L{x + 180} 780Z" fill="#33508f"/>' for x, h in ((520, 30), (760, 90), (1000, 10), (1220, 60))))
    mid = ('<path d="M-500 800 C200 760 700 780 1200 765 S2000 760 2420 790 L2420 910 L-500 910Z" fill="#3f6f86"/>'
           + _bigtree(180, 400, branch=(620, 360, 1)) + _bigtree(1520, 1740, branch=(1300, 420, -1)))
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#4d7f8f"/>' + A17._fern(620, 1010, .85, "#3f7f7a") + A17._fern(1330, 1000, .9, "#3f7f7a")
            + A17._leaves_ground(44, 900, 1110, 30) + A17._flies(((700, 640), (1180, 560), (900, 720))))
    return far, mid, near


art.BG.update({"glidewood": bg_glidewood})
art.PLACE.update({"glidewood": "between the night trees"})
