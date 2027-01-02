"""Art for gc_ep12 "How Do Our Teeth Help Us?" (Gizmo Explains, daily run Dec 4 2026, session_014CFVfWs3E5FpSYmEtu5Pqq): one new place
(gsink: Gizmo's bright bathroom with a mirror, a sink and a cup of toothbrushes) and the props (a big open mouth seen from the front whose front
teeth, pointy teeth and back teeth light up, with a tongue and puffs of air; the three kinds of teeth side by side; an apple with a bite out of it;
a slice of bread that tears; a big piece of food and the tiny chewed pieces; one tooth cut open with its enamel; the upper and lower rows of
teeth seen from above, 20 baby teeth or 32 grown-up teeth; a wobbly baby tooth with a grown-up tooth under it in the gum; a toothbrush with
foam; a two-minute timer; a child's face with a toothy smile and, later, a gap). Registered from here the way art_gc_ep11.py does: nothing that
exists changes. Props are drawn around (0, 0)."""
import math
import art
from art import SUN, INK
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2, _grad

TOOTH = "#fffdf6"; TLINE = "#9aa6c4"; GUM = "#ff9db0"; GUMD = "#d9607a"; LIP = "#e8506a"; INSIDE = "#7a1f3a"; TONGUE = "#ff7f98"
GLOW = "#fff36b"; AIR = "#9ff6ff"; SKIN = "#ffd9b8"; SKIND = "#c98a62"
RED = "#e8475a"; REDD = "#a8283a"; LEAF = "#57c078"; BARK = "#8a5a32"; CRUMB = "#f3e3b0"


def arrow(pid, x1, y1, x2, y2, col=ACC, w=18, op=1):
    """A fat arrow from (x1, y1) to (x2, y2) with a navy outline (as art_gc_ep11.arrow)."""
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 40 * math.cos(a), y2 - 40 * math.sin(a); s, c = math.sin(a), math.cos(a)
    return (f'<g id="{pid}" opacity="{op}"><path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{NAVY}" stroke-width="{w + 14}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2} L{hx - 36 * s:.0f} {hy + 36 * c:.0f} L{hx + 36 * s:.0f} {hy - 36 * c:.0f}Z" fill="{col}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>')


# ================================================================== place: the bathroom
def bg_gsink(p):
    """Gizmo's bathroom: light aqua tiles, a round mirror over a white sink on a blue cabinet (right of the middle), a cup with two
    toothbrushes on the sink's edge, a towel on a hook at the right, a light floor (floor line at y 860). Gizmo stands left of the sink."""
    far = (f'<rect x="-600" y="-900" width="3120" height="1900" fill="#dff6f4"/>'
           + "".join(f'<path d="M{x} -900 V860" stroke="#bfe8e4" stroke-width="5"/>' for x in range(-560, 2500, 120))
           + "".join(f'<path d="M-600 {y} H2520" stroke="#bfe8e4" stroke-width="5"/>' for y in range(-840, 860, 120))
           + f'<rect x="-600" y="460" width="3120" height="40" fill="{B2}" opacity=".55"/>'
           # the mirror
           + f'<ellipse cx="1180" cy="230" rx="230" ry="270" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/><ellipse cx="1180" cy="230" rx="200" ry="240" fill="#c9ecff"/>'
           + f'<path d="M1060 120 L1140 40 M1070 200 L1210 60" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/>'
           # the towel on its hook
           + f'<circle cx="1820" cy="200" r="16" fill="{NAVY}"/><path d="M1740 210 H1900 V560 Q1820 600 1740 560Z" fill="#ffb35c" stroke="#c97a2a" stroke-width="8"/>'
           + f'<path d="M1740 480 H1900" stroke="#fff" stroke-width="14" opacity=".7"/>'
           # a little shelf with a plant, left
           + f'<rect x="-120" y="250" width="380" height="22" rx="8" fill="{SILVER}" stroke="{NAVY}" stroke-width="6"/>'
           + f'<g transform="translate(40 250)"><path d="M-40 -70 L-30 0 H30 L40 -70Z" fill="#d9773f" stroke="#8a4320" stroke-width="6"/><path d="M0 -70 V-130" stroke="#2f8a4a" stroke-width="8"/>'
           f'<ellipse cx="-24" cy="-130" rx="26" ry="12" fill="{LEAF}"/><ellipse cx="24" cy="-136" rx="26" ry="12" fill="{LEAF}"/></g>'
           + f'<g transform="translate(180 250)"><rect x="-34" y="-90" width="68" height="90" rx="14" fill="{ACC}" stroke="{NAVY}" stroke-width="6"/><rect x="-14" y="-110" width="28" height="22" rx="6" fill="{SILVER}" stroke="{NAVY}" stroke-width="5"/></g>')
    mid = (f'<rect x="900" y="560" width="560" height="300" rx="20" fill="{B2}" stroke="{NAVY}" stroke-width="10"/>'
           + f'<path d="M1180 580 V840" stroke="{NAVY}" stroke-width="8"/><circle cx="1150" cy="710" r="12" fill="{SILVER}"/><circle cx="1210" cy="710" r="12" fill="{SILVER}"/>'
           + f'<path d="M860 520 H1500 Q1500 600 1420 600 H940 Q860 600 860 520Z" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
           + f'<ellipse cx="1180" cy="530" rx="220" ry="26" fill="#d6eef8"/>'
           + f'<path d="M1180 520 V440 Q1180 410 1210 410 H1250" stroke="{STEEL}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M1180 520 V440 Q1180 410 1210 410 H1250" stroke="{NAVY}" stroke-width="6" fill="none"/>'
           # the cup of toothbrushes on the sink's edge
           + f'<g transform="translate(1420 520)"><path d="M-36 -90 L-28 0 H28 L36 -90Z" fill="#ff8fb1" stroke="{NAVY}" stroke-width="7"/>'
           f'<path d="M-14 -90 L-34 -190" stroke="{ACC}" stroke-width="14" stroke-linecap="round"/><rect x="-52" y="-230" width="26" height="46" rx="8" fill="#fff" stroke="{NAVY}" stroke-width="5" transform="rotate(-12 -39 -207)"/>'
           f'<path d="M12 -90 L26 -196" stroke="{ORANGE}" stroke-width="14" stroke-linecap="round"/><rect x="14" y="-236" width="26" height="46" rx="8" fill="#fff" stroke="{NAVY}" stroke-width="5" transform="rotate(8 27 -213)"/></g>')
    near = (f'<rect x="-600" y="860" width="3120" height="1200" fill="#b9d7f0"/>'
            + "".join(f'<path d="M{x} 860 L{x + (x - 960) * .5:.0f} 1400" stroke="#9cc2e2" stroke-width="5"/>' for x in range(-560, 2500, 200))
            + "".join(f'<path d="M-600 {y} H2520" stroke="#9cc2e2" stroke-width="5"/>' for y in (930, 1020, 1140))
            + f'<ellipse cx="500" cy="960" rx="260" ry="40" fill="#8fd3f0" opacity=".7"/>')
    return far, mid, near


art.BG.update({"gsink": bg_gsink})
art.PLACE.update({"gsink": "Gizmo's bathroom"})


# ================================================================== teeth shapes (a tooth stands on y 0 = the gum line, crown up, unless flipped)
def _incisor(x, y, w=64, h=96, flip=False):
    s = -1 if flip else 1
    return f'<path d="M{x - w / 2} {y} L{x - w / 2 + 4} {y - s * (h - 14)} Q{x} {y - s * h} {x + w / 2 - 4} {y - s * (h - 14)} L{x + w / 2} {y} Z" fill="{TOOTH}" stroke="{TLINE}" stroke-width="6" stroke-linejoin="round"/>'


def _canine(x, y, w=60, h=110, flip=False):
    s = -1 if flip else 1
    return f'<path d="M{x - w / 2} {y} L{x - w / 2 + 6} {y - s * (h - 34)} L{x} {y - s * h} L{x + w / 2 - 6} {y - s * (h - 34)} L{x + w / 2} {y} Z" fill="{TOOTH}" stroke="{TLINE}" stroke-width="6" stroke-linejoin="round"/>'


def _molar(x, y, w=82, h=74, flip=False):
    s = -1 if flip else 1
    q = w / 4
    return (f'<path d="M{x - w / 2} {y} L{x - w / 2} {y - s * (h - 16)} Q{x - w / 2 + q / 2} {y - s * h} {x - q} {y - s * (h - 12)} Q{x} {y - s * (h + 4)} {x + q} {y - s * (h - 12)} '
            f'Q{x + w / 2 - q / 2} {y - s * h} {x + w / 2} {y - s * (h - 16)} L{x + w / 2} {y} Z" fill="{TOOTH}" stroke="{TLINE}" stroke-width="6" stroke-linejoin="round"/>')


# ================================================================== the open mouth, seen from the front
_ROW = (("m", -330, 70, 62), ("m", -255, 76, 70), ("c", -178, 56, 98), ("i", -112, 60, 86), ("i", -40, 66, 96), ("i", 40, 66, 96), ("i", 112, 60, 86),
        ("c", 178, 56, 98), ("m", 255, 76, 70), ("m", 330, 70, 62))


def _rowteeth(kind_filter, upper=True):
    out = ""
    for k, x, w, h in _ROW:
        if kind_filter and k not in kind_filter: continue
        y = -150 + abs(x) * .12 if upper else 150 - abs(x) * .12
        fn = {"m": _molar, "c": _canine, "i": _incisor}[k]
        out += fn(x, y, w, h * (1 if upper else .9), flip=not upper)
    return out


def mouth(pid):
    """A big, friendly open mouth seen from the front, middle at (0, 0), about 960 wide and 560 tall: lips, pink gums, ten upper teeth and ten
    lower teeth (molars at the sides, a pointy canine, four front incisors), a tongue. Glows (opacity 0): -inc (the front teeth), -can (the
    pointy teeth), -mol (the back teeth). -tip: the tongue's tip raised to touch the top front teeth (opacity 0); -air: wavy puffs of air coming out
    at both sides of the mouth (x 470 to 630, opacity 0)."""
    lips = (f'<path d="M-470 0 C-420 -260 -160 -300 0 -260 C160 -300 420 -260 470 0 C420 250 160 300 0 290 C-160 300 -420 250 -470 0Z" fill="{LIP}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-400 0 C-360 -200 -150 -230 0 -205 C150 -230 360 -200 400 0 C360 200 150 235 0 230 C-150 235 -360 200 -400 0Z" fill="{INSIDE}"/>')
    gums = (f'<path d="M-390 -40 C-360 -190 -150 -215 0 -195 C150 -215 360 -190 390 -40 C300 -110 150 -125 0 -120 C-150 -125 -300 -110 -390 -40Z" fill="{GUM}"/>'
            f'<path d="M-390 40 C-360 190 -150 220 0 222 C150 220 360 190 390 40 C300 110 150 125 0 120 C-150 125 -300 110 -390 40Z" fill="{GUM}"/>')
    tongue = f'<g id="{pid}-tongue"><path d="M-250 150 C-240 40 -100 10 0 30 C100 10 240 40 250 150 C150 190 -150 190 -250 150Z" fill="{TONGUE}" stroke="{GUMD}" stroke-width="7"/><path d="M0 50 V140" stroke="{GUMD}" stroke-width="6" opacity=".6"/></g>'
    teeth = f'<g transform="translate(0 10)">{_rowteeth("", True)}</g><g transform="translate(0 -10)">{_rowteeth("", False)}</g>'
    tip = f'<g id="{pid}-tip" opacity="0"><path d="M-70 120 C-80 -40 -40 -150 0 -152 C40 -150 80 -40 70 120Z" fill="{TONGUE}" stroke="{GUMD}" stroke-width="7"/></g>'

    def glow(kinds):
        return (f'<g transform="translate(0 10)">{_rowteeth(kinds, True)}</g><g transform="translate(0 -10)">{_rowteeth(kinds, False)}</g>').replace(f'stroke="{TLINE}" stroke-width="6"', f'stroke="{ACC}" stroke-width="14"')
    gl = (f'<g id="{pid}-inc" opacity="0">{glow("i")}</g><g id="{pid}-can" opacity="0">{glow("c")}</g><g id="{pid}-mol" opacity="0">{glow("m")}</g>')
    air = (f'<g id="{pid}-air" opacity="0">' + "".join(f'<path d="M{sg * 470} {y} q{sg * 40} -30 {sg * 80} 0 q{sg * 40} 30 {sg * 80} 0" stroke="{AIR}" stroke-width="18" fill="none" stroke-linecap="round"/>'
                                                     for sg in (-1, 1) for y in (-60, 0, 60)) + '</g>')
    return f'<g id="{pid}">{lips}{gums}{tongue}{teeth}{gl}{tip}{air}</g>'


# ================================================================== the three kinds of teeth, big, side by side
def trio(pid):
    """Three big teeth on a strip of pink gum (gum line y 120), about 1000 wide, middle at (0, 0): -i the incisor (left: tall and flat with a
    thin straight cutting edge on top, like a scissor blade), -c the canine (middle: a long point), -m the molar (right: wide and low with
    three round bumps on top). Glows (opacity 0): -ig, -cg, -mg, a cyan ring around each tooth."""
    gum = f'<path d="M-520 120 Q0 100 520 120 V230 Q0 250 -520 230Z" fill="{GUM}" stroke="{GUMD}" stroke-width="8"/>'
    inc = "M-90 130 C-96 20 -100 -100 -96 -190 L96 -190 C100 -100 96 20 90 130 Z"
    can = "M-85 130 C-92 30 -88 -80 -60 -150 L0 -250 L60 -150 C88 -80 92 30 85 130 Z"
    mol = "M-135 130 C-145 60 -150 0 -140 -60 Q-130 -110 -90 -105 Q-60 -150 -30 -110 Q0 -150 30 -110 Q60 -150 90 -105 Q130 -110 140 -60 C150 0 145 60 135 130 Z"

    def one(d, x, gid, shine):
        return (f'<g id="{pid}-{gid}g" opacity="0" transform="translate({x} 0)"><path d="{d}" fill="none" stroke="{ACC}" stroke-width="44" stroke-linejoin="round"/></g>'
                f'<g id="{pid}-{gid}" transform="translate({x} 0)"><path d="{d}" fill="{TOOTH}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>{shine}</g>')
    return (f'<g id="{pid}">'
            + one(inc, -340, "i", f'<path d="M-50 -150 V60" stroke="#e8eefc" stroke-width="18" stroke-linecap="round"/><path d="M-96 -190 H96" stroke="{B2}" stroke-width="10" stroke-linecap="round"/>')
            + one(can, 0, "c", f'<path d="M-40 -110 L-10 -200" stroke="#e8eefc" stroke-width="16" stroke-linecap="round"/>')
            + one(mol, 340, "m", f'<path d="M-90 -40 V70" stroke="#e8eefc" stroke-width="18" stroke-linecap="round"/><path d="M-60 -105 Q-30 -80 0 -100 Q30 -80 60 -105" stroke="{TLINE}" stroke-width="7" fill="none"/>')
            + gum + '</g>')


# ================================================================== an apple, with a bite
def apple(pid):
    """A big red apple, middle at (0, 0), about 420 wide. -bite: a bite out of its right side with little tooth marks (opacity 0)."""
    body = (f'<path d="M0 -150 C-110 -230 -230 -110 -200 40 C-170 170 -70 230 0 190 C70 230 170 170 200 40 C230 -110 110 -230 0 -150Z" fill="{RED}" stroke="{REDD}" stroke-width="10"/>'
            f'<path d="M0 -150 Q10 -230 40 -260" stroke="{BARK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M30 -220 Q110 -290 170 -220 Q100 -180 30 -220Z" fill="{LEAF}" stroke="#2f8a4a" stroke-width="6"/>'
            f'<ellipse cx="-110" cy="-40" rx="30" ry="56" fill="#fff" opacity=".5"/>')
    bite = (f'<g id="{pid}-bite" opacity="0"><path d="M215 -90 C120 -110 90 -40 110 0 C90 40 120 110 215 90 Z" fill="{CRUMB}" stroke="{REDD}" stroke-width="10" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} {y} q-14 10 0 22" stroke="#d9c58a" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((150, -70), (128, -30), (126, 10), (140, 50)))
            + f'<ellipse cx="160" cy="0" rx="10" ry="18" fill="#6e4526"/></g>')
    return f'<g id="{pid}">{body}{bite}</g>'


# ================================================================== a slice of bread that tears
def bread(pid):
    """A slice of bread, middle at (0, 0), about 460 wide. -piece: its right corner (the engine moves it away: torn off). -line: a jagged tear
    line (opacity 0)."""
    crust = "#c98a4a"; soft = "#fbe6b2"
    main = (f'<path d="M-200 200 L-200 -80 C-260 -120 -250 -220 -150 -230 C-80 -260 80 -260 150 -230 C200 -220 230 -170 210 -120 L40 -40 L90 40 L20 120 L60 200 Z" fill="{soft}" stroke="{crust}" stroke-width="22" stroke-linejoin="round"/>')
    piece = (f'<g id="{pid}-piece"><path d="M210 -120 C230 -90 210 -80 200 -70 L200 200 L60 200 L20 120 L90 40 L40 -40 Z" fill="{soft}" stroke="{crust}" stroke-width="22" stroke-linejoin="round"/></g>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#e8c98a"/>' for x, y in ((-120, -120), (-60, 0), (-140, 100), (-20, -170), (-90, 150)))
    return f'<g id="{pid}">{main}{dots}{piece}</g>'


# ================================================================== a big piece of food, then tiny chewed pieces
def chunks(pid):
    """A big piece of apple (-big, opacity 1) and the same food chewed into tiny pieces (-small, opacity 0), middle at (0, 0), about 500 wide."""
    big = (f'<g id="{pid}-big"><path d="M-200 80 L-150 -120 L180 -150 L210 70 Z" fill="{CRUMB}" stroke="{REDD}" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M-150 -120 L180 -150" stroke="{RED}" stroke-width="22" stroke-linecap="round"/></g>')
    small = (f'<g id="{pid}-small" opacity="0">' + "".join(
        f'<path d="M{x - 26} {y + 18} L{x - 18} {y - 16} L{x + 20} {y - 20} L{x + 24} {y + 14} Z" fill="{CRUMB}" stroke="#c9a65e" stroke-width="6" stroke-linejoin="round"/>'
        for x, y in ((-200, 40), (-120, -30), (-60, 60), (0, -10), (60, 70), (120, -20), (190, 50), (-160, 110), (100, 120), (20, 130), (-30, -90), (160, -100))) + '</g>')
    return f'<g id="{pid}">{big}{small}</g>'


# ================================================================== one tooth, cut open
def toothcut(pid):
    """One tooth cut open from top to bottom, standing in pink gum, middle of the crown at (0, -120), about 520 wide and 760 tall (gum line
    y 60). Layers: -enamel (the white outside of the crown), the cream inside, two roots in the gum. -eg: a glow on the enamel (opacity 0)."""
    crown = "M-230 60 C-250 -120 -230 -300 -120 -330 C-60 -350 -30 -300 0 -300 C30 -300 60 -350 120 -330 C230 -300 250 -120 230 60 Z"
    roots = (f'<path d="M-200 40 C-190 200 -170 330 -110 360 C-60 330 -50 200 -20 60 Z" fill="#f4e6c6" stroke="{TLINE}" stroke-width="10"/>'
             f'<path d="M20 60 C50 200 60 330 110 360 C170 330 190 200 200 40 Z" fill="#f4e6c6" stroke="{TLINE}" stroke-width="10"/>')
    gum = f'<path d="M-330 40 Q0 0 330 40 V420 H-330Z" fill="{GUM}" stroke="{GUMD}" stroke-width="10"/>'
    inner = "M-170 60 C-185 -90 -170 -240 -100 -262 C-50 -275 -25 -240 0 -240 C25 -240 50 -275 100 -262 C170 -240 185 -90 170 60 Z"
    return (f'<g id="{pid}">{gum}{roots}<g id="{pid}-eg" opacity="0"><path d="{crown}" fill="none" stroke="{GLOW}" stroke-width="56" stroke-linejoin="round"/></g>'
            f'<g id="{pid}-enamel"><path d="{crown}" fill="#ffffff" stroke="{TLINE}" stroke-width="10" stroke-linejoin="round"/></g>'
            f'<path d="{inner}" fill="#f6e3b6" stroke="#e0c58a" stroke-width="6"/>'
            f'<path d="M-180 -200 Q-200 -100 -195 -20" stroke="#e8f4ff" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-330 44 Q0 4 330 44" stroke="{GUMD}" stroke-width="10" fill="none"/></g>')


# ================================================================== the rows of teeth seen from above (a dentist's chart)
def rows(pid, n=20):
    """The upper row (top, a curve opening down) and the lower row (bottom, a curve opening up) of n teeth, seen from above, middle at (0, 0).
    n = 20 (baby teeth: about 640 wide) or n = 32 (grown-up teeth: about 900 wide). Each tooth is a rounded square, front teeth small, back
    teeth big; the front of the mouth is in the middle of the picture."""
    half = n // 2
    R = 260 if n == 20 else 380
    out = ""
    for row, sgn in (("u", -1), ("l", 1)):
        out += f'<path d="M{-R} {sgn * 90} A{R} {R * .85:.0f} 0 0 {1 if sgn < 0 else 0} {R} {sgn * 90}" fill="none" stroke="{GUM}" stroke-width="{110 if n == 20 else 100}" stroke-linecap="round"/>'
        for k in range(half):
            a = math.pi * (k + .5) / half
            x = -math.cos(a) * R; y = sgn * (90 + math.sin(a) * R * .85)
            edge = abs(math.cos(a))
            sz = 48 + 30 * edge if n == 20 else 44 + 32 * edge
            out += (f'<rect x="{x - sz / 2:.0f}" y="{y - sz / 2:.0f}" width="{sz:.0f}" height="{sz:.0f}" rx="{sz * .35:.0f}" fill="{TOOTH}" stroke="{TLINE}" stroke-width="6" '
                    f'transform="rotate({math.degrees(a) - 90:.0f} {x:.0f} {y:.0f})"/>')
    return f'<g id="{pid}">{out}</g>'


def rows20(pid): return rows(pid, 20)
def rows32(pid): return rows(pid, 32)


# ================================================================== a wobbly baby tooth and the grown-up tooth under it
def wobble(pid):
    """A strip of gum cut open, middle at (0, 0), about 700 wide (gum top at y -40): the baby tooth on top (-baby; the engine wiggles it with
    rotation around (0, -40) and fades it) and a bigger grown-up tooth inside the gum below it (-adult at (0, 260); the engine moves it up by
    y -260 to stand in the gap)."""
    gum = (f'<path d="M-360 -40 Q0 -70 360 -40 V420 H-360Z" fill="{GUM}" stroke="{GUMD}" stroke-width="10"/>'
           f'<path d="M-330 -10 Q0 -40 330 -10 V400 H-330Z" fill="#ffc2cf" opacity=".6"/>')
    baby = f'<g id="{pid}-baby">{_incisor(0, -30, 150, 190)}<path d="M-40 -90 V-170" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>'
    adult = (f'<g id="{pid}-adult"><g transform="translate(0 260)">{_incisor(0, -30, 190, 250)}<path d="M-50 -90 V-220" stroke="#fff" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M-80 -30 C-70 60 -40 110 0 120 C40 110 70 60 80 -30Z" fill="#f4e6c6" stroke="{TLINE}" stroke-width="6"/></g></g>')
    side = "".join(_incisor(x, -30, 150, 180) for x in (-240, 240))
    return f'<g id="{pid}">{gum}{adult}{side}{baby}</g>'


# ================================================================== a toothbrush, a two-minute timer
def brush(pid):
    """A toothbrush lying across, head with bristles at the right, middle at (0, 0), about 700 wide. -foam: white foam on the bristles
    (opacity 0)."""
    return (f'<g id="{pid}"><rect x="-360" y="-34" width="520" height="68" rx="34" fill="{ACC}" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="-320" y="-14" width="200" height="22" rx="11" fill="#fff" opacity=".55"/>'
            f'<rect x="150" y="-30" width="220" height="60" rx="22" fill="{ACC}" stroke="{NAVY}" stroke-width="10"/>'
            + "".join(f'<rect x="{x}" y="-120" width="26" height="92" rx="8" fill="#fff" stroke="{NAVY}" stroke-width="6"/>' for x in range(170, 360, 36))
            + f'<g id="{pid}-foam" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#bfe6ff" stroke-width="5"/>' for x, y, r in ((190, -140, 30), (240, -160, 36), (300, -150, 34), (350, -135, 28), (270, -190, 26)))
            + '</g></g>')


def timer(pid):
    """A round two-minute timer, middle at (0, 0), radius 230: a white face with two marks for the two minutes, a big number 2, a hand (-hand,
    the engine turns it with rotation around (0, 0)) and a little bell on top."""
    marks = "".join(f'<path d="M0 -200 V-170" stroke="{NAVY}" stroke-width="10" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g id="{pid}"><rect x="-30" y="-290" width="60" height="50" rx="12" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle r="230" fill="{ORANGE}" stroke="{NAVY}" stroke-width="12"/><circle r="200" fill="#fff"/>{marks}'
            f'<text x="0" y="100" text-anchor="middle" font-family="Baloo" font-size="150" fill="{B1}">2</text>'
            f'<g id="{pid}-hand"><path d="M0 0 V-150" stroke="{NAVY}" stroke-width="18" stroke-linecap="round"/></g><circle r="20" fill="{NAVY}"/></g>')


# ================================================================== a child with a toothy smile
def kidsmile(pid):
    """A smiling child's head and shoulders (bottom of the shoulders at y 0, about 460 tall), with a big open smile that shows the top front
    teeth. -gap: one front tooth gone (a dark gap, opacity 0). -shine: little sparkles beside the smile (opacity 0)."""
    teeth = "".join(f'<rect x="{x}" y="-262" width="24" height="26" rx="5" fill="{TOOTH}" stroke="{TLINE}" stroke-width="3"/>' for x in (-50, -25, 1, 26))
    return (f'<g id="{pid}"><path d="M-200 0 Q-200 -120 -80 -140 H80 Q200 -120 200 0Z" fill="#7b5cd6" stroke="{NAVY}" stroke-width="9"/>'
            f'<rect x="-46" y="-200" width="92" height="80" fill="{SKIN}" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="0" cy="-300" r="120" fill="{SKIN}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-122 -310 Q-120 -440 0 -432 Q120 -440 122 -310 Q100 -380 40 -390 Q20 -360 -10 -388 Q-90 -390 -122 -310Z" fill="#2b1d14" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="-42" cy="-310" r="14" fill="{NAVY}"/><circle cx="42" cy="-310" r="14" fill="{NAVY}"/>'
            f'<path d="M-64 -266 Q0 -262 64 -266 Q50 -200 0 -198 Q-50 -200 -64 -266Z" fill="{INSIDE}" stroke="{NAVY}" stroke-width="7"/>{teeth}'
            f'<g id="{pid}-gap" opacity="0"><rect x="-24" y="-262" width="24" height="26" fill="{INSIDE}"/></g>'
            f'<circle cx="-88" cy="-262" r="16" fill="#ff9aa8" opacity=".7"/><circle cx="88" cy="-262" r="16" fill="#ff9aa8" opacity=".7"/>'
            f'<g id="{pid}-shine" opacity="0">' + "".join(f'<path d="M{x} {y} l8 -26 l8 26 l26 8 l-26 8 l-8 26 l-8 -26 l-26 -8z" fill="{GLOW}" stroke="#e8a000" stroke-width="3"/>' for x, y in ((-150, -250), (140, -280))) + '</g></g>')
