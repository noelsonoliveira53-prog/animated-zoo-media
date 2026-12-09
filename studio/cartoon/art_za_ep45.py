"""Pictures for za_ep45 "Who Is Rolling in the Mud on the Farm?" (Farm week, Dec 9 2026). A new animal (as props), new places and new props
only: no character, place or older prop is drawn differently (Clover is art2.lamb as it is; "farm" is art2's, "hayyard" and "trough" are
art_za_ep18's, used as they are).

The pig (no voice, drawn as props, not a rig). From the sources read Dec 9 2026: "their light pink skin" (Wonderopolis), "little hair" (RSPCA
Australia), mud "coats their skin" (University of Missouri Extension, Farm Sanctuary). Cartoon choices, not read at a source: the curly tail, the
ear shape, the round snout with two nostrils, the smile, the exact shades.
  pig(p, mud=True)   the pig standing, side view, facing right: round pink body, four short legs with dark trotters, a round head with a flat
                     snout, one floppy ear (-ear), a curly tail (-tail), eye (-eye) with lids (-lids, hidden). mud=True: brown mud on the
                     back, the tummy, the legs and one cheek. Feet on y = 0; about 560 wide and 330 tall at scale 1.
  pig_roll(p)        the pig on its back in the mud: tummy up, four short legs in the air (-legs), the head at the right, a big smile, the
                     curly tail (-tail) at the left; the whole pig is in -pig (rock it on "0 -70"); a lip of mud in front of it (the pig lies
                     IN the mud). pig_board(p) = the same with its own round pool of mud (for the picture boards). Anchored on the mud's surface (0, 0) at the pig's middle; about 600 wide and 300 tall at scale 1.
  flymud(p)          five drops of mud flying up (each -d0..-d4): the splashes seen above the fence. Anchored where they start.
  duck(p)            a white duck floating, side view, facing right: body, wing, an orange bill, eye with lids (-lids: asleep), two ripples.
                     Anchored on the water line at its middle; about 230 wide and 170 tall. (White with an orange bill is a cartoon choice,
                     not read at a source; nothing is said about ducks as a fact.)
  hose(p)            a green garden hose rolled up on the ground with a yellow nozzle; no water. Anchored at its foot.
  coolwaves(p)       three wavy light-blue lines (cool). Anchored at their middle.
  nosweat(p)         two sweat drops with a red line through them (a pig cannot sweat much). Anchored at the middle.
  rays(p)            three sun rays coming down from the top right, stopping at (0, 0) with a little bounce mark (the mud keeps the sun off).
Places (feet at y 945; hot-day sky of art_za_ep18):
  "mudfence"  behind the red barn: the barn's wall on the left (to x 520), a tall plank fence from there to the right edge (top y 600):
              too tall for a lamb to see over.
  "duckpond"  the duck pond: a blue pond in the grass (x 720-1900, y 840-960), reeds, the barn far away.
  "wallow"    the other side of the fence: the plank fence behind, and in front of it a wide pool of brown mud (x 690-1810, y 850-1010).
"""
import art, art2, kit
from art import eye, INK
from art2 import MUD
import art_za_ep16 as A16
import art_za_ep18 as A18

PIG = {"fill": "#f8b7c6", "light": "#fcd3dc", "dark": "#ec8fa6", "snout": "#f39ab0", "line": "#7a3b4a", "hoof": "#8a5560"}


def _head(p, c, x, y, r=100, lids=True):
    """the pig's head, facing right, centred on (x, y): ear, eye, flat snout, smile"""
    ln = c["line"]
    ear = (f'<g id="{p}-ear"><path d="M{x - 50} {y - 70} C{x - 90} {y - 150} {x - 20} {y - 160} {x + 6} {y - 92} C{x - 10} {y - 76} {x - 30} {y - 66} {x - 50} {y - 70}Z" '
           f'fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/></g>')
    far_ear = f'<path d="M{x + 30} {y - 84} C{x + 30} {y - 150} {x + 80} {y - 140} {x + 76} {y - 70}Z" fill="{c["dark"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
    sn = (f'<ellipse cx="{x + 92}" cy="{y + 14}" rx="40" ry="48" fill="{c["snout"]}" stroke="{ln}" stroke-width="8"/>'
          f'<ellipse cx="{x + 86}" cy="{y + 2}" rx="7" ry="11" fill="{ln}"/><ellipse cx="{x + 106}" cy="{y + 2}" rx="7" ry="11" fill="{ln}"/>')
    ey = eye(f"{p}-eye", x + 24, y - 26, 24, lid=c["fill"])
    ld = (f'<g id="{p}-lids" opacity="0"><circle cx="{x + 24}" cy="{y - 26}" r="27" fill="{c["fill"]}"/>'
          f'<path d="M{x} {y - 24} q24 18 48 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/></g>') if lids else ""
    smile = f'<path d="M{x + 30} {y + 48} q26 22 50 4" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    cheek = f'<ellipse cx="{x + 14}" cy="{y + 24}" rx="18" ry="11" fill="#ff7fa2" opacity=".55"/>'
    return (far_ear + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/>' + ear + ey + ld + smile + cheek + sn)


def _tail(p, c, x, y):
    return (f'<g id="{p}-tail"><path d="M{x} {y} c-40 -6 -56 -44 -28 -60 c26 -14 46 16 24 30 c-14 8 -26 -6 -18 -16" stroke="{c["line"]}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x} {y} c-40 -6 -56 -44 -28 -60 c26 -14 46 16 24 30 c-14 8 -26 -6 -18 -16" stroke="{c["dark"]}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def pig(p, mud=True, c=PIG):
    ln = c["line"]

    def leg(x, far):
        col = c["dark"] if far else c["fill"]
        m = f'<rect x="{x - 26}" y="-60" width="52" height="42" fill="{MUD[0]}"/>' if mud and not far else ""
        return (f'<rect x="{x - 26}" y="-120" width="52" height="118" rx="20" fill="{col}" stroke="{ln}" stroke-width="8"/>{m}'
                f'<path d="M{x - 26} -22 h52 v10 q0 12 -12 12 h-28 q-12 0 -12 -12Z" fill="{c["hoof"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>')
    body = f'<ellipse cx="-20" cy="-180" rx="210" ry="122" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/><ellipse cx="-30" cy="-214" rx="150" ry="60" fill="{c["light"]}" opacity=".7"/>'
    md = ""
    if mud:
        md = (f'<clipPath id="{p}-bc"><ellipse cx="-20" cy="-180" rx="205" ry="117"/></clipPath><g clip-path="url(#{p}-bc)">'
              f'<path d="M-240 -110 q60 -40 120 -10 q60 30 120 -6 q60 -30 130 10 L140 -40 L-240 -40Z" fill="{MUD[0]}"/>'
              f'<ellipse cx="-110" cy="-280" rx="70" ry="30" fill="{MUD[0]}"/><ellipse cx="20" cy="-296" rx="40" ry="18" fill="{MUD[0]}"/>'
              f'<ellipse cx="-124" cy="-288" rx="26" ry="8" fill="{MUD[2]}" opacity=".8"/></g>'
              f'<circle cx="-170" cy="-190" r="14" fill="{MUD[0]}"/><circle cx="60" cy="-150" r="11" fill="{MUD[0]}"/>')
    hm = f'<ellipse cx="170" cy="-150" rx="26" ry="18" fill="{MUD[0]}"/><circle cx="150" cy="-290" r="12" fill="{MUD[0]}"/>' if mud else ""
    sh = '<ellipse cx="0" cy="4" rx="250" ry="16" fill="#000" opacity=".12"/>'
    return (f'<g id="{p}">{sh}{_tail(p, c, -222, -200)}{leg(-150, True)}{leg(60, True)}{body}{md}{leg(-100, False)}{leg(110, False)}'
            f'<g id="{p}-head">{_head(p, c, 190, -220)}{hm}</g></g>')


def pig_roll(p, c=PIG, pool=False):
    ln = c["line"]
    legs = "".join(f'<g transform="translate({x} -196) rotate({a})"><rect x="-24" y="-96" width="48" height="100" rx="20" fill="{c["fill"]}" stroke="{ln}" stroke-width="8"/>'
                   f'<path d="M-24 -78 v-10 q0 -12 12 -12 h24 q12 0 12 12 v10Z" fill="{c["hoof"]}" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
                   f'</g>' for x, a in ((-130, -16), (-60, -4), (40, 6), (110, 18)))
    body = (f'<ellipse cx="-10" cy="-120" rx="215" ry="118" fill="{c["fill"]}" stroke="{ln}" stroke-width="9"/>'
            f'<ellipse cx="-20" cy="-170" rx="140" ry="56" fill="{c["light"]}" opacity=".8"/>'
            f'<clipPath id="{p}-bc"><ellipse cx="-10" cy="-120" rx="210" ry="113"/></clipPath><g clip-path="url(#{p}-bc)">'
            f'<ellipse cx="-120" cy="-150" rx="50" ry="26" fill="{MUD[0]}"/><ellipse cx="60" cy="-190" rx="38" ry="18" fill="{MUD[0]}"/>'
            f'<path d="M-240 -70 q60 -34 120 -6 q60 28 120 -4 q60 -26 130 8 L140 20 L-240 20Z" fill="{MUD[0]}"/></g>')
    head = f'<g id="{p}-head" transform="rotate(-14 200 -130)">{_head(p, c, 200, -130)}<ellipse cx="176" cy="-56" rx="30" ry="16" fill="{MUD[0]}"/><circle cx="150" cy="-200" r="12" fill="{MUD[0]}"/></g>'
    lip = (f'<path d="M-330 14 q30 -40 90 -30 q50 -26 110 -8 q60 -24 120 -4 q60 -22 120 -2 q50 -18 110 8 q50 -6 110 36 q20 34 -60 40 L-290 54 q-80 -6 -40 -40Z" fill="{MUD[0]}"/>'
           f'<path d="M-250 -12 q40 -12 70 0 M-60 -18 q40 -12 80 0 M150 -14 q40 -10 70 2" stroke="{MUD[2]}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>')
    pool = (f'<ellipse cx="0" cy="14" rx="420" ry="62" fill="{MUD[1]}"/><ellipse cx="0" cy="10" rx="408" ry="54" fill="{MUD[0]}"/>') if pool else ""
    return f'<g id="{p}">{pool}<g id="{p}-pig">{_tail(p, c, -214, -130)}<g id="{p}-legs">{legs}</g>{body}{head}</g>{lip}</g>'


def pig_board(p): return pig_roll(p, pool=True)      # for the picture boards: the pig in its own round pool of mud


def flymud(p):
    d = lambda k, x, s: (f'<g transform="translate({x} 0)"><g id="{p}-d{k}" opacity="0"><path d="M0 -44 C22 -14 30 0 30 16 A30 30 0 0 1 -30 16 C-30 0 -22 -14 0 -44Z" transform="scale({s})" '
                         f'fill="{MUD[0]}" stroke="{MUD[1]}" stroke-width="6"/></g></g>')
    return f'<g id="{p}">' + "".join(d(k, x, s) for k, (x, s) in enumerate(((-150, .9), (-70, 1.2), (0, .8), (80, 1.3), (160, 1.0)))) + '</g>'


def duck(p):
    ln = "#5a4a3a"
    return (f'<g id="{p}"><g id="{p}-b"><path d="M-110 -6 C-120 -60 -70 -84 -20 -76 C10 -72 30 -80 40 -100 L40 -6Z" fill="#fff" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-112 -30 l-26 -34 l40 14Z" fill="#fff" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="52" cy="-122" r="42" fill="#fff" stroke="{ln}" stroke-width="8"/><rect x="20" y="-100" width="50" height="94" fill="#fff"/><path d="M70 -90 V-6" stroke="{ln}" stroke-width="8"/>'
            f'<path d="M-112 -6 H72" stroke="#fff" stroke-width="10"/>'
            f'<path d="M-70 -44 q36 -26 76 -4 q-30 34 -76 4Z" fill="#eef3f7" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M88 -128 q40 -4 46 12 q-20 14 -48 6Z" fill="#ff9a3c" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/>'
            + eye(f"{p}-eye", 62, -134, 11, lid="#fff")
            + f'<g id="{p}-lids"><circle cx="62" cy="-134" r="14" fill="#fff"/><path d="M50 -132 q12 9 24 0" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>'
            f'<path d="M-150 2 q30 -12 60 0 M-40 6 q30 -12 60 0 M70 2 q30 -12 60 0" stroke="#e6f6ff" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def hose(p):
    rings = "".join(f'<ellipse cx="0" cy="{-40 - k * 26}" rx="{150 - k * 6}" ry="38" fill="none" stroke="#2f7a3a" stroke-width="30"/>'
                    f'<ellipse cx="0" cy="{-40 - k * 26}" rx="{150 - k * 6}" ry="38" fill="none" stroke="#56b060" stroke-width="18"/>' for k in range(3))
    end = ('<path d="M146 -40 q60 4 96 22" stroke="#2f7a3a" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M146 -40 q60 4 96 22" stroke="#56b060" stroke-width="18" fill="none" stroke-linecap="round"/>'
           f'<path d="M236 -34 l60 14 l-8 30 l-60 -14Z" fill="#ffd23f" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    return f'<g id="{p}"><ellipse cx="20" cy="2" rx="210" ry="14" fill="#000" opacity=".12"/>{rings}{end}</g>'


def coolwaves(p):
    return (f'<g id="{p}">' + "".join(f'<path d="M-110 {y} q28 -24 56 0 q28 24 56 0 q28 -24 56 0 q28 24 56 0" stroke="#6fc8f5" stroke-width="14" fill="none" stroke-linecap="round"/>'
                                      for y in (-50, 0, 50)) + '</g>')


def nosweat(p):
    d = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 C30 -20 40 0 40 20 A40 40 0 0 1 -40 20 C-40 0 -30 -20 0 -60Z" fill="#7fd0f5" stroke="#3f9fd0" stroke-width="7"/><ellipse cx="-14" cy="16" rx="8" ry="13" fill="#fff" opacity=".7"/></g>'
    return (f'<g id="{p}"><circle r="130" fill="#fff" stroke="#e5484d" stroke-width="18"/>{d(-36, -10, 1)}{d(46, 30, .75)}'
            '<path d="M-92 -92 L92 92" stroke="#e5484d" stroke-width="18" stroke-linecap="round"/></g>')


def rays(p):
    r = "".join(f'<path d="M{dx + 300} -330 L{dx + 24} -26" stroke="#ffb020" stroke-width="16" stroke-linecap="round" stroke-dasharray="46 22"/>' for dx in (-90, 0, 90))
    return (f'<g id="{p}">{r}<path d="M-110 -8 q30 -30 60 0 M-20 -8 q30 -30 60 0 M70 -8 q30 -30 60 0" stroke="#ff8a3d" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


# ------------------------------------------------------------------ places
def _planks(x0, x1, top=600, bottom=905):
    out = []
    for k, x in enumerate(range(x0, x1, 120)):
        col = "#c58f5c" if k % 2 else "#cd9863"
        out.append(f'<path d="M{x} {bottom} V{top + 40} L{x + 60} {top} L{x + 120} {top + 40} V{bottom}Z" fill="{col}" stroke="#8a5a34" stroke-width="8" stroke-linejoin="round"/>')
    out.append(f'<rect x="{x0}" y="{top + 90}" width="{x1 - x0}" height="26" fill="#a8774a" stroke="#8a5a34" stroke-width="6"/>'
               f'<rect x="{x0}" y="{bottom - 90}" width="{x1 - x0}" height="26" fill="#a8774a" stroke="#8a5a34" stroke-width="6"/>')
    return "".join(out)


def _hills(): return '<path d="M-500 690 C0 590 500 650 900 620 S1700 590 2420 680 L2420 820 L-500 820Z" fill="#a8e08a"/>'
def _grassmid(): return '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>'


def bg_mudfence(p):
    far = A18._sky_hot(p, (1640, 170)) + _hills()
    barn = ('<rect x="-500" y="-200" width="1020" height="1110" fill="#e2574c"/>'
            + "".join(f'<rect x="{x}" y="-200" width="8" height="1110" fill="#c9463c"/>' for x in range(-400, 520, 130))
            + '<rect x="500" y="-200" width="26" height="1110" fill="#fff"/><rect x="-500" y="560" width="1010" height="22" fill="#fff"/>'
            + '<g transform="translate(180 330)"><rect x="-110" y="-110" width="220" height="220" rx="14" fill="#b83b34" stroke="#fff" stroke-width="16"/><path d="M-110 -110 L110 110 M110 -110 L-110 110" stroke="#fff" stroke-width="12"/></g>')
    mid = _grassmid() + _planks(526, 2440) + barn
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((240, 1050, 1.1), (1000, 1064, 1.0), (1760, 1046, 1.1)))
            + A16._flowers(((640, 1040, 11, "#fff"), (1400, 1056, 11, "#ffd23f"))))
    return far, mid, near


def bg_duckpond(p):
    far = A18._sky_hot(p, (320, 170)) + _hills() + A16._far_barn(380, 700, .4)
    mid = _grassmid()
    reed = lambda x, y, h: (f'<path d="M{x} {y} q-8 -{h // 2} 4 -{h}" stroke="#4f9a3c" stroke-width="10" fill="none" stroke-linecap="round"/>'
                            f'<ellipse cx="{x + 4}" cy="{y - h - 20}" rx="11" ry="30" fill="#8a5a34"/>')
    pond = ('<ellipse cx="1310" cy="900" rx="600" ry="66" fill="#3f9fd6"/><ellipse cx="1310" cy="896" rx="590" ry="60" fill="#6fc3ef"/>'
            '<path d="M900 880 q40 -12 80 0 M1500 916 q40 -12 80 0 M1180 930 q40 -12 80 0" stroke="#d8f3ff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>' + pond
            + reed(740, 900, 150) + reed(780, 910, 110) + reed(1880, 900, 160) + reed(1840, 912, 110)
            + "".join(A16._blades(x, y, s) for x, y, s in ((140, 1050, 1.1), (900, 1064, 1.0), (1700, 1050, 1.1)))
            + A16._flowers(((560, 1030, 11, "#fff"), (1240, 1050, 11, "#ff7aa2"))))
    return far, mid, near


def bg_wallow(p):
    far = A18._sky_hot(p, (300, 170)) + _hills()
    mid = _grassmid() + _planks(-520, 2440)
    pool = (f'<ellipse cx="1250" cy="930" rx="570" ry="84" fill="{MUD[1]}"/><ellipse cx="1250" cy="926" rx="556" ry="76" fill="{MUD[0]}"/>'
            f'<path d="M860 900 q40 -12 80 0 M1500 950 q40 -12 80 0 M1020 964 q40 -12 80 0" stroke="{MUD[2]}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<ellipse cx="640" cy="960" rx="40" ry="12" fill="{MUD[0]}"/><ellipse cx="1870" cy="950" rx="34" ry="11" fill="{MUD[0]}"/>')
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>' + pool
            + "".join(A16._blades(x, y, s) for x, y, s in ((120, 1050, 1.1), (1940, 1050, 1.1)))
            + A16._flowers(((300, 1040, 11, "#fff"), (2000, 1010, 11, "#ffd23f"))))
    return far, mid, near


art.BG.update({"mudfence": bg_mudfence, "duckpond": bg_duckpond, "wallow": bg_wallow})
art.PLACE.update({"mudfence": "behind the red barn, by the tall fence", "duckpond": "the duck pond", "wallow": "the mud pool behind the fence"})
