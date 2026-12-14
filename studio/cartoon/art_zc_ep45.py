"""Pictures for zc_ep45 "Are All Zebra Stripes the Same?" (Savanna week, Dec 14 2026). New zebra KINDS and new props only: no character,
place or older prop is drawn differently (the zebra is art_zc_ep11's rig: here it is built by art_zc_ep11.zebra and only its body and neck
stripes are swapped for a pattern of its own, so every zebra in the film has stripes that are clearly its own; Tumble is art2's calf, Milo is
art.py's; "savanna" is art2's, "acacia" and "waterhole" art_za_ep21's, "sandtrail" art_zc_ep11's).

Read on Dec 14 2026 (quotes in the episode docstring): "Each zebra has a unique stripe pattern-no two are alike." (San Diego Zoo Wildlife
Alliance); "Zebra foals have soft, fuzzy fur, and their stripes are usually brown and white at first." (SDZWA); "It's the pattern of stripes,
vocalization, and scent that a baby zebra imprints on and uses to recognize their mother." (African Wildlife Foundation).

Kinds (rigs, same parts, points and box as art_zc_ep11's "zebra"):
  "zebA"  body stripes with ONE big forked stripe (a "Y") in the middle, neck stripes with a fork too: the mama zebra.
  "zebB"  one very thick stripe and one broken stripe (a gap) on the body, three thick neck stripes.
  "zebC"  many thin, wavy stripes close together, seven thin neck stripes.
  "zebD"  zigzag stripes on the body, broken neck stripes.
  "foal"  the baby zebra: brown and white stripes (art_zc_ep11's own pattern, seed 5), drawn at a smaller scale in the film.
Props (drawn IN FRONT of the actors):
  stripecard(p)  a picture card 1500 x 760, anchored at its middle: zebA (left, facing right) and zebB (right, facing left), nose to nose, on
                 golden grass. Parts -a, -b; dashed rings -ra (round A's forked stripe) and -rb (round B's thick stripe), hidden.
  printcard(p)   a picture card 1500 x 760: left a big fingertip with its swirly lines (-f), middle "=" (-eq), right a patch of zebA's
                 stripes (-z); a dashed ring round each (-rf, -rz), hidden.
  browncard(p)   a picture card 1500 x 760: left the foal with brown stripes (-f), middle an arrow (-arrow, hidden), right a grown zebra
                 with black stripes (-m).
  knowcard(p)    a picture card 1500 x 760 in three panels, how a foal knows its mama: her stripes (-s, a patch of zebA's stripes), her
                 smell (-n, a zebra nose with sniff lines), her voice (-v, a zebra head with sound waves, -waves).
  memo(p)        a thought cloud (art_za_ep37.think) with a patch of the mama's forked stripes in it (the foal remembers them).
  patch(p, v)    a rounded patch of the stripes of kind v ("A".."D"), 360 x 240, anchored at its middle.
  herdcard(p)    a picture card 1500 x 760: a herd of five zebras (four grown-ups with their own stripes and the brown foal) close
                 together on golden grass; -z0 .. -z4.
"""
import re
import art, art2, kit
from art import INK
import art_zc_ep11 as Z
import art_za_ep37 as A37
import art_zc_ep44 as A44            # card frame, clip and ring helpers (read only)

GRASS, GRASS_D, SKY = "#e6cd72", "#c9a94a", "#bfe6ff"
STR = Z.ZEB["stripe"]
FOAL = dict(Z.ZEB, fill="#fcf6ec", stripe="#9a6440", shade="#e6dccb", far="#ece2d2", mane="#7a4c30", line="#4a3428", muzzle="#6a5244", hoof="#4a3a34")


# ------------------------------------------------------------------ stripe patterns of their own
def _body(v, col=STR):
    """Body stripes (inside the body ellipse cx 0, cy -360, rx 214, ry 108)."""
    sw = lambda d, w=19: f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    if v == "A":      # the fork: a big Y in the middle
        out = [sw(f"M{x} -474 q{12 if k % 2 else -12} 60 {4 if k % 2 else -4} 120 q-6 50 2 {96}") for k, x in enumerate((-150, -96, 104, 158))]
        out += [sw("M4 -476 q-6 56 0 104"), sw("M4 -372 q-34 34 -56 124", 22), sw("M4 -372 q34 34 56 124", 22)]
        return "".join(out)
    if v == "B":      # one very thick stripe, one broken stripe
        out = [sw(f"M{x} -474 q-10 60 -2 120 q8 50 0 96") for x in (-156, -108, 120, 170)]
        out += [sw("M-40 -476 q-12 110 -2 228", 46), sw("M40 -476 q8 40 4 76"), sw("M44 -344 q6 40 0 96")]
        return "".join(out)
    if v == "C":      # many thin wavy stripes
        return "".join(sw(f"M{x} -474 q22 30 0 60 q-22 30 0 60 q22 30 0 60 q-22 30 0 60", 10) for x in range(-170, 210, 30))
    if v == "D":      # zigzags
        return "".join(sw(f"M{x} -474 l26 40 l-26 40 l26 40 l-26 40 l26 40 l-26 40", 16) for x in (-160, -100, -40, 20, 80, 140, 196))
    return ""


def _neck(v, col=STR):
    def at(t): return 160 + t * 120, -400 - t * 180
    line = lambda t, w=18, a=-50, b=50: (lambda c: f'<path d="M{c[0] + a * .83:.0f} {c[1] + a * .55:.0f} L{c[0] + b * .83:.0f} {c[1] + b * .55:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')(at(t))
    if v == "A":
        c = at(.5)
        fork = (f'<path d="M{c[0] - 50 * .83:.0f} {c[1] - 50 * .55:.0f} L{c[0]:.0f} {c[1]:.0f}" stroke="{col}" stroke-width="18" stroke-linecap="round"/>'
                f'<path d="M{c[0]:.0f} {c[1]:.0f} L{c[0] + 50 * .83 + 14:.0f} {c[1] + 50 * .55 - 22:.0f} M{c[0]:.0f} {c[1]:.0f} L{c[0] + 50 * .83 - 14:.0f} {c[1] + 50 * .55 + 22:.0f}" stroke="{col}" stroke-width="15" stroke-linecap="round"/>')
        return "".join(line(t) for t in (.04, .27, .74, .98)) + fork
    if v == "B": return "".join(line(t, 30) for t in (.12, .5, .9))
    if v == "C": return "".join(line(t, 11) for t in (0, .17, .34, .51, .68, .85, 1.02))
    if v == "D": return "".join(line(t, 18, -50, -8) + line(t + .08, 18, 8, 50) for t in (.02, .3, .58, .86))
    return ""


_BODY_RX = re.compile(r'<path d="M-?\d+ -472 [^>]*/>')
_NECK_RX = re.compile(r'<path d="M[\d.-]+ [\d.-]+ L[\d.-]+ [\d.-]+" stroke="[^"]+" stroke-width="18" stroke-linecap="round"/>')


def zebra_v(pid, v, c=Z.ZEB, seed=3):
    """art_zc_ep11.zebra with its body and neck stripes swapped for pattern v (the rump, leg, head and tail stripes stay the rig's)."""
    s = Z.zebra(pid, c=c, seed=seed)
    if not v: return s
    s = _BODY_RX.sub("", s)
    s = s.replace(f'<g clip-path="url(#{pid}-bc)"><ellipse cx="0" cy="-360" rx="214" ry="108" fill="{c["fill"]}"/>',
                  f'<g clip-path="url(#{pid}-bc)"><ellipse cx="0" cy="-360" rx="214" ry="108" fill="{c["fill"]}"/>{_body(v, c["stripe"])}', 1)
    first = [True]

    def rep(m):
        if first[0]:
            first[0] = False; return _neck(v, c["stripe"])
        return ""
    s = _NECK_RX.sub(rep, s)
    return s


for _k, _v in (("zebA", "A"), ("zebB", "B"), ("zebC", "C"), ("zebD", "D")):
    art2.RIGS[_k] = dict(art2.RIGS["zebra"], build=(lambda vv: (lambda p: zebra_v(p, vv)))(_v))
    kit.PT[_k] = kit.PT["zebra"]; kit.BOX[_k] = kit.BOX["zebra"]
art2.RIGS["foal"] = dict(art2.RIGS["zebra"], build=lambda p: Z.zebra(p, c=FOAL, seed=5))
kit.PT["foal"] = kit.PT["zebra"]; kit.BOX["foal"] = kit.BOX["zebra"]


# ------------------------------------------------------------------ props
def _z(sid, x, y, s, v, flip=False, c=Z.ZEB, seed=3):
    sx = -s if flip else s
    body = Z.zebra(sid, c=c, seed=seed) if v == "F" else zebra_v(sid, v)
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{body}</g>'


def _grassband(W, H, y0=150):
    return (f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="{SKY}"/>'
            f'<path d="M{-W / 2} {y0} C{-W / 4} {y0 - 20} {W / 4} {y0 - 10} {W / 2} {y0 + 6} L{W / 2} {H / 2} L{-W / 2} {H / 2}Z" fill="{GRASS}"/>'
            + "".join(f'<path d="M{x} {y0 + 30 + (x * 7) % 60} q-8 -26 -2 -44" stroke="{GRASS_D}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in range(-W // 2 + 60, W // 2, 110)))


def stripecard(p, W=1500, H=760):
    a = f'<g id="{p}-a">{_z(p + "-za", -330, 330, .9, "A")}</g>'
    b = f'<g id="{p}-b">{_z(p + "-zb", 330, 330, .9, "B", flip=True)}</g>'
    return (f'<g id="{p}">{A44._clip(p, W, H)}<g clip-path="url(#{p}cl)">{_grassband(W, H, 260)}{a}{b}</g>'
            f'{A44._ring(p + "-ra", -330, 10, 120, 150)}{A44._ring(p + "-rb", 290, 10, 110, 150)}{A44._frame(W, H)}</g>')


def patch(p, v="A", w=360, h=240, col=STR):
    """A rounded window onto the body stripes of pattern v, scaled to w x h."""
    k = w / 300
    return (f'<g id="{p}"><defs><clipPath id="{p}c"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40"/></clipPath></defs>'
            f'<g clip-path="url(#{p}c)"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#fbfaf6"/>'
            f'<g transform="scale({k * 1.35} {h / 216 * 1.1}) translate(0 360)">{_body(v, col)}</g></g>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="none" stroke="{INK}" stroke-width="10"/></g>')


def _finger(p, s=1.0):
    swirl = "".join(f'<ellipse cx="0" cy="{-20 + k * 4}" rx="{40 + k * 26}" ry="{56 + k * 30}" fill="none" stroke="#d27a8c" stroke-width="9"/>' for k in range(5))
    return (f'<g id="{p}" transform="scale({s})"><path d="M-170 300 L-170 -60 C-170 -260 170 -260 170 -60 L170 300Z" fill="#ffd2b8" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<defs><clipPath id="{p}c"><ellipse cx="0" cy="-40" rx="150" ry="190"/></clipPath></defs><g clip-path="url(#{p}c)">{swirl}'
            f'<path d="M-30 -60 q30 -40 60 0" stroke="#d27a8c" stroke-width="9" fill="none"/></g>'
            f'<path d="M-120 230 q120 30 240 0" stroke="#e8a890" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def printcard(p, W=1500, H=760):
    f = f'<g id="{p}-f" transform="translate(-400 40)">{_finger(p + "-fi", 1.0)}</g>'
    eq = f'<g id="{p}-eq"><path d="M-70 -30 h140 M-70 40 h140" stroke="{INK}" stroke-width="26" stroke-linecap="round"/></g>'
    z = f'<g id="{p}-z" transform="translate(400 0)">{patch(p + "-zp", "A", 440, 340)}</g>'
    return (f'<g id="{p}">{A44._clip(p, W, H)}<g clip-path="url(#{p}cl)"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#fff6e4"/>{f}{eq}{z}</g>'
            f'{A44._ring(p + "-rf", -400, 0, 230, 290)}{A44._ring(p + "-rz", 400, 0, 260, 210)}{A44._frame(W, H)}</g>')


def browncard(p, W=1500, H=760):
    f = f'<g id="{p}-f">{_z(p + "-zf", -420, 300, .62, "F", c=FOAL, seed=5)}</g>'
    m = f'<g id="{p}-m">{_z(p + "-zm", 380, 320, .86, "A")}</g>'
    arrow = (f'<g id="{p}-arrow" opacity="0"><circle cx="-40" cy="-160" r="92" fill="#ffffff" stroke="{INK}" stroke-width="10"/>'
             f'<path d="M-90 -160 L0 -160 M-30 -196 L8 -160 L-30 -124" stroke="#ff7a3d" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{p}">{A44._clip(p, W, H)}<g clip-path="url(#{p}cl)">{_grassband(W, H, 250)}{f}{m}</g>{arrow}{A44._frame(W, H)}</g>'


def _nose(p):
    return (f'<g id="{p}"><path d="M-130 -120 C-60 -170 90 -150 140 -60 C180 20 120 110 20 110 C-90 110 -170 40 -150 -40Z" fill="#4a4452" stroke="{INK}" stroke-width="10"/>'
            f'<ellipse cx="60" cy="-30" rx="26" ry="16" fill="#16141c" transform="rotate(30 60 -30)"/><ellipse cx="-30" cy="-50" rx="22" ry="14" fill="#16141c"/>'
            f'<g id="{p}-sn" stroke="#5aa0e6" stroke-width="12" fill="none" stroke-linecap="round">'
            f'<path d="M150 -150 q30 -20 60 0"/><path d="M170 -100 q30 -20 60 0"/><path d="M150 -50 q30 -20 60 0"/></g></g>')


def _head(sid):
    """the zebra's head and neck alone, from the rig, facing right."""
    return f'<g transform="translate(-300 560)">{zebra_v(sid, "A")}</g>'


def knowcard(p, W=1500, H=760):
    s = f'<g id="{p}-s" transform="translate(-500 20)">{patch(p + "-sp", "A", 330, 300)}</g>'
    n = f'<g id="{p}-n" transform="translate(-30 20) scale(1.05)">{_nose(p + "-no")}</g>'
    waves = (f'<g id="{p}-waves" stroke="#ff7a3d" stroke-width="14" fill="none" stroke-linecap="round">'
             f'<path d="M110 -150 q30 30 0 60"/><path d="M150 -180 q50 60 0 120"/><path d="M190 -210 q70 90 0 180"/></g>')
    v = (f'<g id="{p}-v" transform="translate(470 40)"><defs><clipPath id="{p}hc"><rect x="-230" y="-330" width="460" height="560"/></clipPath></defs>'
         f'<g clip-path="url(#{p}hc)"><g transform="translate(-180 10) scale(.9)">{_head(p + "-vh")}</g></g>{waves}</g>')
    divs = f'<path d="M-250 {-H / 2} L-250 {H / 2} M240 {-H / 2} L240 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return (f'<g id="{p}">{A44._clip(p, W, H)}<g clip-path="url(#{p}cl)"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#fff6e4"/>'
            f'<rect x="-750" y="-380" width="500" height="760" fill="#eaf4ff"/><rect x="240" y="-380" width="510" height="760" fill="#fff0f4"/>{s}{n}{v}</g>{divs}{A44._frame(W, H)}</g>')


def memo(p):
    return A37.think(p, f'<g transform="scale(.62)">{patch(p + "-mp", "A", 300, 200)}</g>')


def herdcard(p, W=1500, H=760):
    zs = [("A", -470, 330, .62, False), ("B", -150, 300, .58, True), ("C", 170, 330, .62, False), ("D", 480, 300, .58, True)]
    out = "".join(f'<g id="{p}-z{k}">{_z(f"{p}-h{k}", x, y, s, v, f)}</g>' for k, (v, x, y, s, f) in enumerate(zs))
    out += f'<g id="{p}-z4">{_z(p + "-h4", -250, 350, .38, "F", c=FOAL, seed=5)}</g>'
    return f'<g id="{p}">{A44._clip(p, W, H)}<g clip-path="url(#{p}cl)">{_grassband(W, H, 200)}{out}</g>{A44._frame(W, H)}</g>'


def twins_thumb(p):
    """thumbnail: two big zebra heads nose to nose (A left, B right)."""
    return (f'<g id="{p}"><g transform="translate(-560 500) scale(1.25)">{zebra_v(p + "-a", "A")}</g>'
            f'<g transform="translate(560 500) scale(-1.25 1.25)">{zebra_v(p + "-b", "B")}</g></g>')
