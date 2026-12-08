"""Pictures for za_ep40 "Who Says Hoo-Hoo in the Night Forest?" (Night forest week, Dec 7 2026). A new animal rig, a new place and new props only:
no character, place or older prop is drawn differently (Hazel is art2 "hedgehog" as she is, the frog is art_zc_ep08's "frog" rig, the night places
are art2's "nightforest", art_za_ep17's "leafwood" and "logglade" and art_za_ep29's "moonpond", used as they are).

Rig "owl" (an owl with ear tufts, front view, sitting; feet on y = 0, about 270 wide and 450 tall at scale 1; no voice):
  -body, -wl / -wr (wings at the sides), -head (ear tufts, head, face; turn it with -face / -back), -face (the pale face disc, the two big
  eyes -eyeL / -eyeR with orange irises, the little beak), -back (the back of the head: brown feathers, hidden; shown when the head turns
  round), -jaw / -smile / -frown (empty groups: the owl never talks).
Place "owlwood": the night wood at the big old tree: a thick trunk on the right with a round hole high up (at 1520, 380) and a long branch
  reaching left (its top at y 600 between x 820 and 1360: an actor stands on it with y 600). Bright enough to read faces.
Props (anchored as written; props are drawn IN FRONT of the actors):
  holeeyes(p)   two big round eyes in the dark of the tree hole: -eyes (hidden until shown), -lids (a blink). Anchored at the hole's middle.
  darkeyes(p)   only two round eyes glowing softly in the dark (for a far tree): -eyes (hidden), -lids. Anchored at their middle.
  windgust(p)   three curly wind lines and four leaves blowing: -w1..-w3, -lv0..-lv3. Anchored at the middle.
  turnarrow(p)  a curved arrow three quarters of the way round a circle (r 230): "very far round, not all the way". Anchored at its middle.
  owl_prop(p)   the owl rig's drawing as a prop (for the boards). Same parts as the rig.
  owl_thumb(p)  the thumbnail: two big round owl eyes in a dark tree hole, with the tree round it. Anchored at the hole's middle.
"""
import art, art2, kit
from art import INK, eye
import art_za_ep17 as A17

OWL = {"fur": "#9a6b45", "dark": "#6e4a2e", "light": "#c99a68", "belly": "#ecd3a6", "disc": "#f3dfb9", "iris": "#f2a01d", "beak": "#e08a2a",
       "foot": "#e8b04a", "line": "#4a2f1c"}
_ol = art2._ol


def owl(pid, c=OWL):
    ln = c["line"]
    wing = lambda s: (f'<g id="{pid}-w{"lr"[s > 0]}"><path d="M{s * 70} -260 C{s * 150} -250 {s * 160} -120 {s * 120} -30 L{s * 90} -60 L{s * 80} -24 L{s * 60} -70Z" '
                      f'fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
                      f'<path d="M{s * 100} -210 q{s * 22} 60 {s * 14} 130 M{s * 124} -190 q{s * 10} 50 {s * 4} 110" stroke="{c["light"]}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    feet = "".join(f'<path d="M{x} -26 l-16 22 M{x} -26 l0 26 M{x} -26 l16 22" stroke="{c["foot"]}" stroke-width="13" fill="none" stroke-linecap="round"/>' for x in (-36, 36))
    body_sh = '<ellipse cx="0" cy="-140" rx="112" ry="140"/>'
    head_sh = ('<circle cx="0" cy="-320" r="108"/><path d="M-96 -360 L-84 -462 L-30 -404Z"/><path d="M96 -360 L84 -462 L30 -404Z"/>')
    body = (_ol(body_sh, ln, 8) + f'<ellipse cx="0" cy="-140" rx="112" ry="140" fill="{c["fur"]}"/>'
            + f'<ellipse cx="0" cy="-118" rx="74" ry="104" fill="{c["belly"]}"/>'
            + "".join(f'<path d="M{x - 10} {y} l10 10 l10 -10" stroke="{c["light"]}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                      for x, y in ((-34, -180), (0, -160), (34, -180), (-40, -120), (0, -100), (40, -120), (-24, -60), (24, -60))))
    tufts = (f'<path d="M-96 -360 L-84 -462 L-30 -404Z" fill="{c["dark"]}"/><path d="M96 -360 L84 -462 L30 -404Z" fill="{c["dark"]}"/>')
    face = (f'<g id="{pid}-face"><circle cx="-44" cy="-322" r="60" fill="{c["disc"]}"/><circle cx="44" cy="-322" r="60" fill="{c["disc"]}"/>'
            f'<path d="M-100 -360 Q0 -300 100 -360" stroke="{c["light"]}" stroke-width="0" fill="none"/>'
            + eye(f"{pid}-eyeL", -44, -326, 40, iris=c["iris"], lid=c["fur"]) + eye(f"{pid}-eyeR", 44, -326, 40, iris=c["iris"], lid=c["fur"])
            + f'<path d="M-14 -282 L14 -282 L0 -250Z" fill="{c["beak"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/>'
            + f'<ellipse cx="-78" cy="-270" rx="13" ry="8" fill="#ff8fb1" opacity=".55"/><ellipse cx="78" cy="-270" rx="13" ry="8" fill="#ff8fb1" opacity=".55"/></g>')
    back = (f'<g id="{pid}-back" opacity="0"><circle cx="0" cy="-320" r="104" fill="{c["fur"]}"/>'
            + "".join(f'<path d="M{x - 14} {y} q14 16 28 0" stroke="{c["dark"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                      for x, y in ((-50, -370), (0, -384), (50, -370), (-60, -320), (-10, -330), (40, -322), (-30, -276), (24, -270)))
            + '</g>')
    head = (f'<g id="{pid}-head">{_ol(head_sh, ln, 8)}{tufts}<circle cx="0" cy="-320" r="108" fill="{c["fur"]}"/>{face}{back}'
            f'<ellipse cx="-40" cy="-400" rx="26" ry="10" fill="#fff" opacity=".22" transform="rotate(-18 -40 -400)"/></g>')
    empty = f'<g id="{pid}-jaw" opacity="0"></g><g id="{pid}-smile"></g><g id="{pid}-frown" opacity="0"></g>'
    return f'<g id="{pid}">{wing(-1)}{wing(1)}{feet}<g id="{pid}-body">{body}{head}{empty}</g></g>'


def owl_prop(p): return owl(p)


art2.RIGS["owl"] = dict(build=lambda p: owl(p), neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 4), eyes=["eyeL", "eyeR"], brows=[])
kit.PT["owl"] = {"head": (0, -320), "eye": (0, -326), "body": (0, -140), "top": (0, -462), "feet": (0, 0), "all": (0, -230)}
kit.BOX["owl"] = (-160, 160, -462)


# ------------------------------------------------------------------ props
def _eyes(p, r, halo):
    one = lambda x: (f'<circle cx="{x}" cy="0" r="{r}" fill="#ffd25a"/><circle cx="{x}" cy="0" r="{r * .7:.0f}" fill="{OWL["iris"]}"/>'
                     f'<circle cx="{x}" cy="2" r="{r * .42:.0f}" fill="#1a1428"/><circle cx="{x + r * .3:.0f}" cy="{-r * .3:.0f}" r="{r * .18:.0f}" fill="#fff"/>')
    lids = "".join(f'<circle cx="{x}" cy="0" r="{r + 2}" fill="{halo}"/>' for x in (-r * 1.25, r * 1.25))
    return (f'<g id="{p}-eyes" opacity="0">' + "".join(f'<circle cx="{x}" cy="0" r="{r * 1.7:.0f}" fill="#ffe98a" opacity=".16"/>' for x in (-r * 1.25, r * 1.25))
            + one(-r * 1.25) + one(r * 1.25) + f'<g id="{p}-lids" opacity="0">{lids}</g></g>')


def holeeyes(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="96" ry="116" fill="#5a4030"/><ellipse cx="0" cy="6" rx="78" ry="98" fill="#1c1430"/>'
            + _eyes(p, 26, "#1c1430") + '</g>')


def darkeyes(p): return f'<g id="{p}">{_eyes(p, 22, "#24305e")}</g>'


def windgust(p):
    w = lambda k, y, ln: (f'<path id="{p}-w{k}" d="M-{ln} {y} C-{ln * .5:.0f} {y - 30} 0 {y + 30} {ln * .5:.0f} {y} C{ln * .7:.0f} {y - 14} {ln * .8:.0f} {y - 60} {ln * .62:.0f} {y - 66} '
                          f'C{ln * .5:.0f} {y - 70} {ln * .48:.0f} {y - 40} {ln * .58:.0f} {y - 34}" stroke="#dfe8ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/>')
    leaf = lambda k, x, y, col, r: (f'<g id="{p}-lv{k}"><path d="M{x - 30} {y} C{x - 12} {y - 26} {x + 12} {y - 26} {x + 30} {y} C{x + 12} {y + 26} {x - 12} {y + 26} {x - 30} {y}Z" '
                                    f'fill="{col}" stroke="#5a2e1a" stroke-width="5" transform="rotate({r} {x} {y})"/></g>')
    return (f'<g id="{p}">{w(1, -110, 300)}{w(2, 0, 380)}{w(3, 110, 260)}'
            + leaf(0, -220, -40, "#e08b3c", 20) + leaf(1, 60, -150, "#c9703a", -30) + leaf(2, 200, 60, "#d9a043", 40) + leaf(3, -60, 150, "#b85a2e", -10) + '</g>')


def turnarrow(p):
    import math
    r = 230; a0, a1 = math.radians(-90), math.radians(180)
    x0, y0 = r * math.cos(a0), r * math.sin(a0); x1, y1 = r * math.cos(a1), r * math.sin(a1)
    return (f'<g id="{p}"><circle cx="0" cy="0" r="{r}" fill="none" stroke="#c9d2e8" stroke-width="10" stroke-dasharray="6 26" stroke-linecap="round"/>'
            f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 1 1 {x1:.0f} {y1:.0f}" stroke="#ff8a3d" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x1 - 44:.0f} {y1 + 40:.0f} L{x1:.0f} {y1 - 30:.0f} L{x1 + 44:.0f} {y1 + 40:.0f}Z" fill="#ff8a3d" stroke="#c45a1c" stroke-width="6" stroke-linejoin="round"/></g>')


def owl_thumb(p):
    trunk = ('<rect x="-330" y="-700" width="660" height="1400" rx="60" fill="#5a4636"/>'
             + "".join(f'<path d="M{x} {y} q24 80 0 170" stroke="#3e2f24" stroke-width="14" fill="none" stroke-linecap="round"/>' for x, y in ((-250, -560), (230, -420), (-210, 260), (250, 300)))
             + '<ellipse cx="0" cy="0" rx="250" ry="290" fill="#7a5a40"/><ellipse cx="0" cy="14" rx="210" ry="250" fill="#1c1430"/>')
    one = lambda x: (f'<circle cx="{x}" cy="0" r="105" fill="#ffe98a" opacity=".25"/><circle cx="{x}" cy="0" r="80" fill="#ffd25a" stroke="#4a2f1c" stroke-width="8"/>'
                     f'<circle cx="{x}" cy="0" r="58" fill="{OWL["iris"]}"/><circle cx="{x}" cy="4" r="34" fill="#1a1428"/><circle cx="{x + 22}" cy="-22" r="14" fill="#fff"/>')
    return f'<g id="{p}">{trunk}{one(-96)}{one(96)}</g>'


# ------------------------------------------------------------------ the place
def bg_owlwood(p):
    far = (art._sky(p, "#2b3f8f", "#5a6fc0", y1=1100) + A17._stars(40, 36, 420) + A17._moon(520, 210, 96)
           + "".join(f'<path d="M{x} 760 L{x + 90} {440 - h} L{x + 180} 760Z" fill="#33508f"/>' for x, h in ((-80, 0), (300, 70), (700, 30), (1150, 80))))
    trunk = ('<path d="M1340 900 C1360 700 1370 300 1350 -100 L1690 -100 C1670 300 1680 700 1720 900Z" fill="#5a4636" stroke="#3a2c22" stroke-width="10"/>'
             '<path d="M1300 905 C1330 880 1360 860 1380 830 M1740 905 C1710 880 1690 860 1680 830" stroke="#5a4636" stroke-width="40" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x} {y} q18 60 0 130" stroke="#3e2f24" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, y in ((1410, 100), (1620, 40), (1440, 620), (1640, 700), (1600, 520)))
             + '<path d="M1360 640 C1200 640 1000 630 820 618 C800 617 790 600 806 592 C980 590 1200 594 1362 586Z" fill="#5a4636" stroke="#3a2c22" stroke-width="9" stroke-linejoin="round"/>'
             + '<path d="M980 604 C950 570 930 560 900 556" stroke="#5a4636" stroke-width="18" fill="none" stroke-linecap="round"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"/>' for x, y, rx, ry, col in
                       ((1500, -60, 360, 170, "#2f6a5a"), (1250, 20, 220, 120, "#3a7f6a"), (1780, 40, 240, 130, "#3a7f6a"), (890, 556, 46, 26, "#3f8f6a"), (850, 548, 30, 18, "#479277"))))
    mid = (A17._pine(140, 860, 1.0, "#2f6a5a", "#3a7f6a") + '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#3f6f86"/>'
           + trunk)
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#4d7f8f"/>' + A17._fern(260, 1010, .9, "#3f7f7a") + A17._fern(1900, 1000, 1.0, "#3f7f7a")
            + A17._leaves_ground(17, 900, 1110, 30) + A17._flies(((380, 620), (760, 480), (1100, 700))))
    return far, mid, near


art.BG.update({"owlwood": bg_owlwood})
art.PLACE.update({"owlwood": "the big old tree"})
