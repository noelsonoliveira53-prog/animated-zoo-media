"""Bloop's world for the 2D songs of Bloop's Color Lab (Jan 1 2027, the channel's first run; docs/KIDS_SONGS_RUN.md "First run of a channel").

The cast, kept from the channel's earlier pictures (brand/bloop/thumb_bl3d_ep07.png): Bloop the jelly blob (a gumdrop with a knob on top, big eyes, tiny
goggles pushed up on a purple strap, soft round arms) and three shape friends with noodle arms and legs, each one a paint colour: the HEART is red,
the STAR is yellow, the SQUARE is blue. Flat fills, one shade, one light, a thick coloured outline, like the Zoo's cartoons; nothing in 3D.
Registered from here the way art_gizmo.py does it. Feet (the bottom of the jelly) stand on y = 0.

Bloop's colour: kinds "bloop" (purple, his house colour since the first 3D songs), "bloop_clear" (clear jelly, ready for paint) and "bloop_red" ... "bloop_green". In a shot the colour changes with
    TINT(at, "orange")                                          his whole body turns that colour
    PAINT(at, "red", "yellow", a=(from, to), b=(from, to))      paint inside him: how full he is of the first and of the second colour (0..1)
    SWIRL(at, "red", "yellow", seconds)                         the two paints turn inside him in a spiral
"""
import math
import art, art2, kit

TXT = "#3d2a7a"; ACC = "#9d6bff"; STRAP = "#6a3fd0"; IRIS = "#3d2a7a"
COL = {"pink": ("#ff8ac4", "#c2448a"), "clear": ("#f3edff", "#a690d8"), "red": ("#f6453f", "#a81d22"), "yellow": ("#ffd52e", "#c28400"), "blue": ("#2f86f2", "#1a4fa6"),
       "orange": ("#ff8c1a", "#b95200"), "green": ("#35b957", "#1b7436"), "purple": ("#9a62f5", "#56259a")}
RAINBOW = [COL[k][0] for k in ("red", "orange", "yellow", "green", "blue", "purple")]
_bz = lambda t, a, b, c, d: (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
_ARMC = [(_bz(k / 24, 168, 214, 236, 246), _bz(k / 24, -128, -126, -104, -76)) for k in range(25)]
BODY = "M-192 -34 C-206 -196 -138 -334 0 -334 C138 -334 206 -196 192 -34 C188 10 142 14 112 2 C82 -10 60 14 18 10 C-22 6 -50 -8 -84 4 C-120 16 -186 12 -192 -34Z"
KNOB = "M-44 -318 C-50 -372 -30 -408 0 -408 C30 -408 50 -372 44 -318Z"


def _eye(pid, cx, cy, rx, ry, k=1.0, lid=None):
    """A big oval eye with a navy iris. -pupil looks, -lid shuts it: the lid has no colour of its own, so it always has the colour of the skin."""
    f = f' fill="{lid}"' if lid else ""
    return (f'<g id="{pid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" stroke="currentColor" stroke-width="{6 * k:.0f}"/>'
            f'<g id="{pid}-pupil"><ellipse cx="{cx}" cy="{cy + 4 * k:.0f}" rx="{rx * .68:.1f}" ry="{ry * .68:.1f}" fill="{IRIS}"/><ellipse cx="{cx}" cy="{cy + 5 * k:.0f}" rx="{rx * .42:.1f}" ry="{ry * .44:.1f}" fill="#150c33"/>'
            f'<circle cx="{cx + rx * .26:.1f}" cy="{cy - ry * .24:.1f}" r="{rx * .25:.1f}" fill="#fff"/><circle cx="{cx - rx * .24:.1f}" cy="{cy + ry * .34:.1f}" r="{rx * .12:.1f}" fill="#fff" opacity=".85"/></g>'
            f'<g id="{pid}-lid" opacity="0"><ellipse cx="{cx}" cy="{cy}" rx="{rx + 5 * k:.0f}" ry="{ry + 5 * k:.0f}"{f}/>'
            f'<path d="M{cx - rx * .8:.0f} {cy + 10 * k:.0f} Q{cx} {cy - ry * .62:.0f} {cx + rx * .8:.0f} {cy + 10 * k:.0f}" stroke="{TXT}" stroke-width="{10 * k:.0f}" fill="none" stroke-linecap="round"/></g></g>')


def _spiral(r1, turns, n=90):
    return "M" + " L".join(f"{r1 * k / n * math.cos(turns * 2 * math.pi * k / n):.0f} {-165 + r1 * k / n * math.sin(turns * 2 * math.pi * k / n):.0f}" for k in range(n + 1))


WAVE = lambda y: f"M-260 {y} q32 -18 65 0 t65 0 t65 0 t65 0 t65 0 t65 0 t65 0 t65 0 V{y + 520} H-260Z"


def bloop(pid, col="purple"):
    """Bloop, front view. Parts: -skin (carries his colour: fill, and the outline as `color`), -body, -knob (wobbles), -al / -ar (arms; shoulders (-172 -128) / (172 -128)),
    -eyeL / -eyeR, -browL / -browR, -smile / -frown, -jaw (the open mouth), -pa / -pb (paint inside him, two levels), -sw (the spiral: -swa ground, -swb stripe)."""
    c, ln = COL[col]
    arm = lambda s, a: (f'<g id="{pid}-{a}"><path d="M{168 * s} -128 C{214 * s} -126 {236 * s} -104 {246 * s} -76" stroke="currentColor" stroke-width="66" fill="none" stroke-linecap="round"/><circle cx="{250 * s}" cy="-66" r="46" fill="currentColor"/>'
                        f'<g class="jelly"><circle cx="{250 * s}" cy="-66" r="36"/>' + "".join(f'<circle cx="{s * x:.1f}" cy="{y:.1f}" r="23.5"/>' for x, y in _ARMC) + '</g>'
                        f'<circle cx="{244 * s - 8}" cy="-80" r="9" fill="#fff" opacity=".6"/></g>')
    inside = (f'<clipPath id="{pid}-cp"><path d="{BODY}"/></clipPath><g clip-path="url(#{pid}-cp)">'
              f'<g id="{pid}-pb" transform="translate(0 460)"><path d="{WAVE(-380)}" fill="{COL["yellow"][0]}"/></g>'
              f'<g id="{pid}-pa" transform="translate(0 460)"><path d="{WAVE(-380)}" fill="{COL["red"][0]}"/></g>'
              f'<g id="{pid}-sw" opacity="0"><circle cx="0" cy="-165" r="330" id="{pid}-swa" fill="{COL["red"][0]}"/><path id="{pid}-swb" d="{_spiral(320, 2.6)}" fill="none" stroke="{COL["yellow"][0]}" stroke-width="58" stroke-linecap="round"/></g>'
              f'<path d="M-200 -70 Q0 60 200 -70 V40 H-200Z" fill="{TXT}" opacity=".13"/>'
              f'<ellipse cx="-118" cy="-236" rx="26" ry="58" fill="#fff" opacity=".5" transform="rotate(32 -118 -236)"/><circle cx="-154" cy="-160" r="11" fill="#fff" opacity=".5"/>'
              f'<g fill="none" stroke="#fff" stroke-width="5" opacity=".5"><circle cx="128" cy="-54" r="15"/><circle cx="92" cy="-30" r="8"/><circle cx="-132" cy="-46" r="11"/><circle cx="150" cy="-100" r="7"/></g></g>')
    gog = (f'<g clip-path="url(#{pid}-cp)"><path d="M-230 -186 Q0 -326 230 -186" stroke="{TXT}" stroke-width="27" fill="none"/><path d="M-230 -186 Q0 -326 230 -186" stroke="{STRAP}" stroke-width="14" fill="none"/></g>'
           + "".join(f'<circle cx="{x}" cy="-274" r="37" fill="{TXT}"/><circle cx="{x}" cy="-274" r="31" fill="#fff"/><circle cx="{x}" cy="-274" r="21" fill="#a9e6ff"/><path d="M{x - 12} -278 q5 -12 16 -12" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (-43, 43))
           + f'<rect x="-10" y="-281" width="20" height="13" rx="5" fill="{TXT}"/>')
    face = (_eye(f"{pid}-eyeL", -66, -172, 45, 54) + _eye(f"{pid}-eyeR", 66, -172, 45, 54)
            + f'<path id="{pid}-browL" d="M-92 -234 q22 -14 42 -6" stroke="currentColor" stroke-width="0" fill="none" stroke-linecap="round"/><path id="{pid}-browR" d="M92 -234 q-22 -14 -42 -6" stroke="currentColor" stroke-width="0" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="-128" cy="-118" rx="22" ry="14" fill="#ff5f9e" opacity=".55"/><ellipse cx="128" cy="-118" rx="22" ry="14" fill="#ff5f9e" opacity=".55"/>'
            + f'<g id="{pid}-smile"><path d="M-40 -104 Q0 -62 40 -104" stroke="{TXT}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
            + f'<g id="{pid}-frown" opacity="0"><ellipse cx="0" cy="-88" rx="17" ry="20" fill="#7a1f45" stroke="{TXT}" stroke-width="9"/></g>'
            + f'<g id="{pid}-jaw" opacity="0"><path d="M-46 -108 Q0 -118 46 -108 Q42 -42 0 -42 Q-42 -42 -46 -108Z" fill="#7a1f45" stroke="{TXT}" stroke-width="10" stroke-linejoin="round"/><path d="M-27 -60 Q0 -84 27 -60 Q14 -47 0 -47 Q-14 -47 -27 -60Z" fill="#ff7aa8"/></g>')
    return (f'<g id="{pid}"><ellipse cx="0" cy="8" rx="206" ry="20" fill="{TXT}" opacity=".16"/><g id="{pid}-skin" fill="{c}" style="color:{ln}"><g id="{pid}-body">'
            + arm(-1, "al") + arm(1, "ar")
            + f'<g id="{pid}-knob"><path d="{KNOB}" stroke="currentColor" stroke-width="20" stroke-linejoin="round"/><path d="{KNOB}"/><ellipse cx="-14" cy="-376" rx="8" ry="15" fill="#fff" opacity=".6" transform="rotate(14 -14 -376)"/></g>'
            + f'<path d="{BODY}" stroke="currentColor" stroke-width="20" stroke-linejoin="round"/><path d="{BODY}"/>{inside}{gog}{face}</g></g></g>')


# ------------------------------------------------------------------ the shape friends
def _star_d(R=142, r=82, cy=-196):
    return "M" + " L".join(f"{(R if k % 2 == 0 else r) * math.sin(k * math.pi / 5):.0f} {cy - (R if k % 2 == 0 else r) * math.cos(k * math.pi / 5):.0f}" for k in range(10)) + "Z"


SHAPE = {"heart": ("red", "M0 -66 C-60 -116 -148 -168 -148 -244 C-148 -326 -40 -338 0 -262 C40 -338 148 -326 148 -244 C148 -168 60 -116 0 -66Z", -222, 96, 18),
         "star": ("yellow", _star_d(), -186, 92, 30),
         "square": ("blue", "M-100 -296 H100 V-84 H-100Z", -200, 98, 40)}


def friend(pid, kind):
    """A shape friend, front view: one flat shape with a face, noodle arms and legs. Parts as Bloop's: -body, -al / -ar (shoulders (-sx -170) / (sx -170)), -eyeL.."""
    cn, d, ey, sx, rj = SHAPE[kind]; c, ln = COL[cn]
    nood = lambda p, w: f'<path d="{p}" stroke="{TXT}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    legs = "".join(nood(f"M{34 * s} -96 L{38 * s} -18", 17) + f'<ellipse cx="{46 * s}" cy="-12" rx="31" ry="17" fill="{c}" stroke="{ln}" stroke-width="8"/>' for s in (-1, 1))
    arm = lambda s, a: f'<g id="{pid}-{a}">{nood(f"M{(sx - 6) * s} -170 C{(sx + 44) * s} -166 {(sx + 58) * s} -140 {(sx + 62) * s} -112", 17)}<circle cx="{(sx + 63) * s}" cy="-98" r="21" fill="#fff" stroke="{TXT}" stroke-width="8"/></g>'
    return (f'<g id="{pid}"><ellipse cx="0" cy="6" rx="100" ry="13" fill="{TXT}" opacity=".15"/><g style="color:{ln}">{legs}<g id="{pid}-body">{arm(-1, "al")}{arm(1, "ar")}'
            f'<path d="{d}" fill="{ln}" stroke="{ln}" stroke-width="{rj + 20}" stroke-linejoin="round"/><path d="{d}" fill="{c}" stroke="{c}" stroke-width="{rj}" stroke-linejoin="round"/>'
            f'<ellipse cx="{-74 if kind != "star" else -22}" cy="{ey - 62}" rx="13" ry="26" fill="#fff" opacity=".55" transform="rotate(38 {-74 if kind != "star" else -22} {ey - 62})"/>'
            + _eye(f"{pid}-eyeL", -37, ey, 28, 34, .8, c) + _eye(f"{pid}-eyeR", 37, ey, 28, 34, .8, c)
            + f'<ellipse cx="-72" cy="{ey + 38}" rx="14" ry="9" fill="#ff5f9e" opacity=".6"/><ellipse cx="72" cy="{ey + 38}" rx="14" ry="9" fill="#ff5f9e" opacity=".6"/>'
            f'<g id="{pid}-smile"><path d="M-22 {ey + 44} q22 24 44 0" stroke="{TXT}" stroke-width="9" fill="none" stroke-linecap="round"/></g><g id="{pid}-frown" opacity="0"><circle cx="0" cy="{ey + 52}" r="10" fill="#7a1f45" stroke="{TXT}" stroke-width="7"/></g>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M-27 {ey + 42} Q0 {ey + 36} 27 {ey + 42} Q24 {ey + 80} 0 {ey + 80} Q-24 {ey + 80} -27 {ey + 42}Z" fill="#7a1f45" stroke="{TXT}" stroke-width="8" stroke-linejoin="round"/></g></g></g></g>')


_rig = lambda b, tail=None, jy=4: dict(build=b, neck=None, tail=tail, ear=None, legs=None, hip=0, jaw=("y", jy), eyes=["eyeL", "eyeR"], brows=[])
for _c in COL:
    _k = "bloop" if _c == "purple" else "bloop_" + _c
    art2.RIGS[_k] = _rig(lambda p, c=_c: bloop(p, c).replace(f'id="{p}-knob"', f'id="{p}-tail"'), tail="0 -322")      # the knob wobbles the way a tail does
    kit.PT[_k] = {"head": (0, -190), "face": (0, -160), "body": (0, -165), "top": (0, -408), "feet": (0, 0), "all": (0, -200)}
    kit.BOX[_k] = (-300, 300, -420)
for _k in SHAPE:
    art2.RIGS[_k] = _rig(lambda p, k=_k: friend(p, k), jy=2)
    kit.PT[_k] = {"head": (0, -200), "body": (0, -180), "top": (0, -345), "feet": (0, 0), "all": (0, -170)}
    kit.BOX[_k] = (-190, 190, -350)


# ------------------------------------------------------------------ moves
def TINT(at, col, d=.45, who="bloop"): return ("to", at, "#{p}%s-skin" % who, {"fill": COL[col][0], "color": COL[col][1], "duration": d, "ease": "power1.inOut"}, f"{who} turns {col}")


def _lv(v): return round(460 - 380 * v)      # 0 = no paint inside, 1 = full to the top


def PAINT(at, a, b, pa=(0, 0), pb=(0, 0), d=.5, who="bloop"):
    """Paint inside Bloop: colour a fills him from pa[0] to pa[1], colour b (behind it, so its level shows above a's) from pb[0] to pb[1]."""
    q = "#{p}%s" % who
    out = [("to", -.05, q + "-pa path", {"fill": COL[a][0], "duration": .001}, ""), ("to", -.05, q + "-pb path", {"fill": COL[b][0], "duration": .001}, "")]
    for el, (u, v), c in (("-pa", pa, a), ("-pb", pb, b)):
        out.append(("fromto", -.05, q + el, {"y": _lv(u)}, {"y": _lv(u), "duration": .001}, ""))
        if u != v: out.append(("to", at, q + el, {"y": _lv(v), "duration": d, "ease": "back.out(1.5)"}, f"{c} paint goes into {who}"))
    return out


def SWIRL(at, a, b, turns=1.0, d=2.0, who="bloop", fade=.25):
    q = "#{p}%s" % who
    return [("to", -.05, q + "-swa", {"fill": COL[a][0], "duration": .001}, ""), ("to", -.05, q + "-swb", {"stroke": COL[b][0], "duration": .001}, ""),
            ("to", at, q + "-sw", {"opacity": 1, "duration": fade}, "the paints swirl"),
            ("fromto", at, q + "-sw", {"rotation": 0, "svgOrigin": "0 -165"}, {"rotation": 360 * turns, "duration": d, "ease": "none"}, "")]


def UNSWIRL(at, d=.5, who="bloop"): return [("to", at, "#{p}%s-%s" % (who, e), {"opacity": 0, "duration": d}, "") for e in ("sw", "pa", "pb")]


def ARM(at, who, side, deg, d=.3, n=0, kind=None):
    """An arm: negative degrees lift the right arm, positive ones the left. n = extra swings (waves)."""
    sx = SHAPE[who][3] if who in SHAPE else 172; y = -170 if who in SHAPE else -128; o = f"{-sx if side == 'l' else sx} {y}"
    v = {"rotation": deg, "svgOrigin": o, "duration": d, "ease": "back.out(1.6)"}
    return [("to", at, "#{p}%s-a%s" % (who, side), v, f"{who} lifts an arm")]


def ARMS(at, *who, deg=105, d=.3): return [f for w in who for f in ARM(at, w, "l", deg, d) + ARM(at, w, "r", -deg, d)]


def SQUISH(at, who="bloop", k=.84, n=1): return ("to", at, "#{p}%s-body" % who, {"scaleY": k, "scaleX": 2 - k, "svgOrigin": "0 0", "duration": .13, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} squishes")


def JOY(at, who="bloop", d=.9): return [f for e in ("eyeL", "eyeR") for f in (("to", at, "#{p}%s-%s-lid" % (who, e), {"opacity": 1, "duration": .05}, ""), )]


# ------------------------------------------------------------------ props (drawn round (0, 0))
def drop(col):
    c, ln = COL[col]
    return lambda pid: (f'<g id="{pid}"><path d="M0 -96 C34 -40 62 -10 62 26 C62 64 34 88 0 88 C-34 88 -62 64 -62 26 C-62 -10 -34 -40 0 -96Z" fill="{c}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>'
                        f'<path d="M-34 22 q0 32 24 42" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".75"/></g>')


def dropper(col):
    """A lab dropper pointing down, its tip at (0, 0), full of paint. -bulb can be squeezed."""
    c, ln = COL[col]
    return lambda pid: (f'<g id="{pid}"><path d="M-9 0 L-18 -70 H18 L9 0Z" fill="#fff" stroke="{TXT}" stroke-width="8" stroke-linejoin="round"/><rect x="-32" y="-250" width="64" height="184" rx="20" fill="#eafaff" stroke="{TXT}" stroke-width="9"/>'
                        f'<rect x="-23" y="-200" width="46" height="124" rx="13" fill="{c}"/><rect x="-16" y="-190" width="10" height="90" rx="5" fill="#fff" opacity=".6"/>'
                        f'<g id="{pid}-bulb"><path d="M-44 -262 C-58 -330 -34 -366 0 -366 C34 -366 58 -330 44 -262Z" fill="{ACC}" stroke="{TXT}" stroke-width="9" stroke-linejoin="round"/><ellipse cx="-16" cy="-326" rx="9" ry="18" fill="#fff" opacity=".6"/></g>'
                        f'<rect x="-50" y="-274" width="100" height="26" rx="10" fill="#fff" stroke="{TXT}" stroke-width="8"/></g>')


def _splat(x, y, k, col):
    c, ln = COL[col]; n = 9; pts = [(1.0 if j % 2 == 0 else .74) for j in range(2 * n)]; r = 74 * k; p = []
    for j, m in enumerate(pts): a = math.pi * j / n; p.append((x + r * m * math.cos(a), y + r * m * math.sin(a)))
    d = f"M{(p[0][0] + p[-1][0]) / 2:.0f} {(p[0][1] + p[-1][1]) / 2:.0f} " + " ".join(f"Q{a[0]:.0f} {a[1]:.0f} {(a[0] + b[0]) / 2:.0f} {(a[1] + b[1]) / 2:.0f}" for a, b in zip(p, p[1:] + p[:1])) + "Z"
    return f'<path d="{d}" fill="{c}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .34:.0f}" rx="{r * .17:.0f}" ry="{r * .1:.0f}" fill="#fff" opacity=".7" transform="rotate(-30 {x - r * .3:.0f} {y - r * .34:.0f})"/>'


def equation(a, b, c):
    """The card that shows it: one paint + the other paint = the new colour. Parts -a, -b, -c (the answer)."""
    sign = lambda x, t: f'<text x="{x}" y="30" font-family="Baloo" font-size="104" text-anchor="middle" fill="{TXT}">{t}</text>'
    return lambda pid: (f'<g id="{pid}"><rect x="-352" y="-112" width="704" height="224" rx="46" fill="{TXT}" opacity=".16" transform="translate(0 14)"/><rect x="-352" y="-112" width="704" height="224" rx="46" fill="#fff" stroke="{ACC}" stroke-width="12"/>'
                        f'<g id="{pid}-a">{_splat(-242, 0, 1, a)}</g>{sign(-122, "+")}<g id="{pid}-b">{_splat(0, 0, 1, b)}</g>{sign(120, "=")}<g id="{pid}-c">{_splat(240, 0, 1.12, c)}</g></g>')


def namecard(pid):
    """The channel's name card for the first shot."""
    t = lambda y, fs, s, f: f'<text x="0" y="{y}" font-family="Baloo" font-size="{fs}" text-anchor="middle" fill="{f}" stroke="#fff" stroke-width="18" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return (f'<g id="{pid}"><rect x="-392" y="-96" width="784" height="176" rx="56" fill="{TXT}" opacity=".18" transform="translate(0 14)"/><rect x="-392" y="-96" width="784" height="176" rx="56" fill="{ACC}" stroke="#fff" stroke-width="14"/>'
            + "".join(f'<circle cx="{-330 + k * 132}" cy="-96" r="22" fill="{c}" stroke="#fff" stroke-width="8"/>' for k, c in enumerate(RAINBOW))
            + f'<text x="0" y="44" font-family="Baloo" font-size="98" text-anchor="middle" fill="#fff" stroke="{TXT}" stroke-width="16" paint-order="stroke" stroke-linejoin="round">Bloop\'s Color Lab</text></g>')


def _hl(x, y, a=-30, k=1.0): return f'<ellipse cx="{x}" cy="{y}" rx="{11 * k:.0f}" ry="{20 * k:.0f}" fill="#fff" opacity=".6" transform="rotate({-a} {x} {y})"/>'


def apple(pid, col="red"):
    c, ln = COL[col]
    return (f'<g id="{pid}"><path d="M4 -66 q-4 -34 14 -50" stroke="#7a4a22" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M14 -88 q34 -34 72 -14 q-26 36 -72 14Z" fill="{COL["green"][0]}" stroke="{COL["green"][1]}" stroke-width="7"/>'
            f'<path d="M0 -62 C-44 -92 -98 -58 -94 4 C-90 60 -46 96 0 80 C46 96 90 60 94 4 C98 -58 44 -92 0 -62Z" fill="{c}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>{_hl(-54, -18, -30)}</g>')


def orange_fruit(pid):
    c, ln = COL["orange"]
    return (f'<g id="{pid}"><circle r="92" fill="{c}" stroke="{ln}" stroke-width="10"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{ln}" opacity=".5"/>' for x, y in ((30, 20), (52, -10), (10, 50), (-20, 34), (44, 46), (-44, 50), (0, 8)))
            + f'<path d="M0 -84 q40 -44 84 -18 q-34 42 -84 18Z" fill="{COL["green"][0]}" stroke="{COL["green"][1]}" stroke-width="7"/>{_hl(-46, -40, -40)}</g>')


def leaf(pid):
    c, ln = COL["green"]
    return f'<g id="{pid}"><path d="M-96 70 C-110 -50 0 -110 104 -92 C112 20 30 104 -74 62Z" fill="{c}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/><path d="M-112 92 C-50 30 20 -20 70 -60 M-34 24 l-8 -50 M-2 -4 l48 6 M24 -26 l-6 -36" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'


def grapes(pid):
    c, ln = COL["purple"]
    return (f'<g id="{pid}"><path d="M0 -84 q2 -28 20 -36" stroke="#7a4a22" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M4 -96 q-40 -36 -78 -6 q30 32 78 6Z" fill="{COL["green"][0]}" stroke="{COL["green"][1]}" stroke-width="7"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="35" fill="{c}" stroke="{ln}" stroke-width="8"/><circle cx="{x - 11}" cy="{y - 12}" r="7" fill="#fff" opacity=".65"/>' for x, y in ((-56, -50), (0, -56), (56, -50), (-30, -4), (30, -4), (0, 44))) + '</g>')


def duck(pid):
    c, ln = COL["yellow"]
    return (f'<g id="{pid}"><path d="M-104 6 C-112 70 -50 86 6 86 C74 86 112 54 104 4 C98 -12 74 -6 56 0 C70 -20 70 -54 46 -76 C14 -102 -38 -86 -42 -42 C-43 -24 -36 -10 -26 2 C-52 10 -80 8 -104 6Z" fill="{c}" stroke="{ln}" stroke-width="10" stroke-linejoin="round" transform="scale(-1 1)"/>'
            f'<path d="M38 -46 q44 -6 50 10 q-20 20 -52 8Z" fill="{COL["orange"][0]}" stroke="{COL["orange"][1]}" stroke-width="7" stroke-linejoin="round"/><circle cx="6" cy="-50" r="10" fill="{TXT}"/><path d="M-64 30 q34 34 70 4" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/></g>')


def ball(pid):
    c, ln = COL["blue"]
    return f'<g id="{pid}"><circle r="90" fill="{c}" stroke="{ln}" stroke-width="10"/><path d="M-84 -18 Q0 -70 84 -18 M-80 34 Q0 -12 80 34" stroke="#bfe0ff" stroke-width="13" fill="none"/>{_hl(-44, -48, -40)}</g>'


# ------------------------------------------------------------------ places
def _jar(x, y, s, col, label=True):
    """A paint jar: the paint shows through the glass; a white lid."""
    c, ln = COL[col]
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-118" width="100" height="118" rx="20" fill="{c}"/><path d="M-50 -74 q25 -14 50 0 t50 0 V-98 q0 -20 -20 -20 H-30 q-20 0 -20 20Z" fill="#fff" opacity=".55"/>'
            f'<rect x="-50" y="-118" width="100" height="118" rx="20" fill="none" stroke="{ln}" stroke-width="5" opacity=".55"/><rect x="-54" y="-140" width="108" height="28" rx="11" fill="#fff" stroke="#cfc0ee" stroke-width="5"/><rect x="-36" y="-100" width="12" height="76" rx="6" fill="#fff" opacity=".65"/></g>')


def _shelf(x, y, w, cols, s=.92):
    n = len(cols); return (f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="10" fill="#fff" stroke="#d9cbf5" stroke-width="5"/><rect x="{x + 14}" y="{y + 22}" width="{w - 28}" height="10" rx="5" fill="{TXT}" opacity=".07"/>'
                           + "".join(_jar(x + w * (k + .5) / n, y, s, c) for k, c in enumerate(cols)))


def _rainbow(cx, cy, r, w=34, op=1.0): return "".join(f'<path d="M{cx - r + k * w} {cy} A{r - k * w} {r - k * w} 0 0 1 {cx + r - k * w} {cy}" stroke="{c}" stroke-width="{w + 1}" fill="none" opacity="{op}"/>' for k, c in enumerate(RAINBOW))


def _puff(x, y, s=1.0, col="#fff", ln="#e6dcf8"):
    b = ((-70, 0, 54), (-14, -34, 66), (56, -6, 58), (0, 14, 56)); return f'<g transform="translate({x} {y}) scale({s})"><g fill="{ln}">' + "".join(f'<circle cx="{a}" cy="{c}" r="{r + 6}"/>' for a, c, r in b) + f'</g><g fill="{col}">' + "".join(f'<circle cx="{a}" cy="{c}" r="{r}"/>' for a, c, r in b) + '</g></g>'


def _crayon(x, y, s, col, rot=0):
    c, ln = COL[col]
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 -260 L-9 -322 H9 L30 -260Z" fill="{c}" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/><rect x="-36" y="-262" width="72" height="262" rx="8" fill="{c}" stroke="{ln}" stroke-width="7"/>'
            f'<path d="M-36 -226 H36 M-36 -40 H36" stroke="{ln}" stroke-width="12"/><rect x="-24" y="-206" width="12" height="146" rx="6" fill="#fff" opacity=".45"/></g>')


def _dots(y0, rows, seed=1):
    import random
    r = random.Random(seed); out = ""; k = 0
    for j in range(rows):
        y = y0 + 34 + j * (46 + j * 16); w = 42 + j * 12
        for x in range(-560 + (j % 2) * 110, 2520, 220): out += f'<ellipse cx="{x + r.randint(-16, 16)}" cy="{y}" rx="{w}" ry="{w * .3:.0f}" fill="{RAINBOW[(k * 5 + j) % 6]}" opacity=".5"/>'; k += 1
    return out


def _wall(p, a, b, stripe, op=.6):
    return (f'<defs><linearGradient id="{p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect x="-600" y="-900" width="3120" height="1900" fill="url(#{p}g)"/>'
            + "".join(f'<rect x="{x}" y="-900" width="90" height="1700" fill="{stripe}" opacity="{op}"/>' for x in range(-600, 2520, 180)))


def bg_blab(p):
    """The Color Lab: striped wall, the big rainbow between two clouds, shelves of paint jars, a cup of giant crayons, a dotted floor."""
    far = (_wall(p, "#fff3fb", "#eef4ff", "#f6e3f6") + _rainbow(960, 760, 560, 42) + _puff(440, 730, 1.5) + _puff(1490, 730, 1.5)
           + _shelf(-130, 250, 520, ("purple", "pink", "blue", "green")) + _shelf(-130, 470, 520, ("green", "yellow", "red", "orange"))
           + _shelf(1540, 250, 520, ("orange", "blue", "pink", "yellow")) + _shelf(1540, 470, 520, ("red", "purple", "green", "blue")))
    mid = (f'<rect x="-600" y="742" width="3120" height="58" fill="#cdeee6"/><rect x="-600" y="736" width="3120" height="12" fill="#fff"/>'
           + _crayon(1716, 760, .86, "red", -14) + _crayon(1776, 760, .95, "blue", 0) + _crayon(1838, 760, .86, "yellow", 13)
           + f'<path d="M1650 640 H1900 L1878 812 H1672Z" fill="#ffc2e0" stroke="#d983b4" stroke-width="8" stroke-linejoin="round"/><rect x="1636" y="618" width="278" height="38" rx="18" fill="#ffd6ea" stroke="#d983b4" stroke-width="8"/>'
           + "".join(_jar(x, 806, s, c) for x, s, c in ((70, 1.25, "blue"), (210, 1.0, "yellow"), (330, .8, "red"))))
    near = f'<rect x="-600" y="798" width="3120" height="1300" fill="#fbf7ff"/><rect x="-600" y="796" width="3120" height="9" fill="#dccff5"/>' + _dots(810, 7)
    return far, mid, near


def bg_bmix(p):
    """The mixing room: a mint wall with tiles, tubes of paint running along it, a long white counter with bowls, a round window."""
    far = (_wall(p, "#e3fbf4", "#f2fbff", "#d3f5ec", .7)
           + "".join(f'<path d="M-600 {70 + k * 54} H{420 + k * 190} q46 0 46 46 V{620}" stroke="#fff" stroke-width="40" fill="none"/><path d="M-600 {70 + k * 54} H{420 + k * 190} q46 0 46 46 V{620}" stroke="{COL[c][0]}" stroke-width="24" fill="none"/>' for k, c in enumerate(("red", "yellow", "blue")))
           + f'<circle cx="1500" cy="270" r="214" fill="#fff" stroke="#b9e6da" stroke-width="10"/><circle cx="1500" cy="270" r="182" fill="#a9dcff"/><circle cx="1580" cy="190" r="48" fill="#ffd52e"/>'
           f'<path d="M1322 310 q90 -60 180 -6 t178 -4 A182 182 0 0 1 1322 310Z" fill="#8fdc94"/><path d="M1500 88 V452 M1318 270 H1682" stroke="#fff" stroke-width="18"/>' + _shelf(1800, 420, 520, ("blue", "red", "yellow", "green")))
    bowl = lambda x, c, s=1.0: (f'<g transform="translate({x} 690) scale({s})"><ellipse cx="0" cy="-92" rx="112" ry="24" fill="{COL[c][0]}"/><path d="M-118 -92 Q-112 0 -40 0 H40 Q112 0 118 -92 Q0 -52 -118 -92Z" fill="#fff" stroke="#c6b8ea" stroke-width="7"/><ellipse cx="0" cy="-92" rx="116" ry="26" fill="none" stroke="#c6b8ea" stroke-width="7"/></g>')
    mid = (bowl(486, "red", .8) + bowl(676, "yellow", .8) + bowl(866, "blue", .8) + "".join(_jar(x, 690, 1.0, c) for x, c in ((-150, "green"), (0, "orange"), (150, "purple"), (1640, "pink"), (1790, "orange")))
           + f'<rect x="-600" y="684" width="3120" height="34" rx="12" fill="#fff" stroke="#cfc0ee" stroke-width="7"/><rect x="-600" y="716" width="3120" height="92" fill="#e9defb"/>'
           + "".join(f'<rect x="{x}" y="732" width="240" height="62" rx="14" fill="#f5efff" stroke="#cfc0ee" stroke-width="5"/><circle cx="{x + 120}" cy="763" r="9" fill="{ACC}"/>' for x in range(-580, 2500, 270)))
    near = f'<rect x="-600" y="804" width="3120" height="1300" fill="#f4fffb"/><rect x="-600" y="802" width="3120" height="9" fill="#bfe8dc"/>' + _dots(816, 7, 5)
    return far, mid, near


def _tree(x, y, s, col, fruit=None):
    c, ln = col; out = f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 Q-14 -120 -20 -200 H20 Q14 -120 22 0Z" fill="#a9744a"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{c}"/>' for a, b, r in ((-82, -240, 82), (80, -250, 84), (0, -320, 96), (0, -220, 90)))
    return out + f'<path d="M-96 -200 q90 50 190 -6 q-12 46 -60 52 h-80 q-44 -6 -50 -46Z" fill="{ln}" opacity=".35"/>' + ("".join(f'<circle cx="{a}" cy="{b}" r="21" fill="{fruit}"/><circle cx="{a - 6}" cy="{b - 7}" r="5" fill="#fff" opacity=".7"/>' for a, b in ((-90, -250), (-20, -330), (60, -290), (100, -220), (0, -230))) if fruit else "") + '</g>'


def _flw(x, y, s, c, h=90):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V{-h}" stroke="{COL["green"][1]}" stroke-width="10"/><ellipse cx="22" cy="-34" rx="23" ry="11" fill="{COL["green"][0]}" transform="rotate(-28 22 -34)"/>'
            + "".join(f'<circle cx="{28 * math.cos(a * 1.2566 - 1.57):.0f}" cy="{-h - 10 + 28 * math.sin(a * 1.2566 - 1.57):.0f}" r="22" fill="{c}"/>' for a in range(5)) + f'<circle cx="0" cy="{-h - 10}" r="16" fill="#fff"/><circle cx="0" cy="{-h - 10}" r="9" fill="{ACC}"/></g>')


def bg_borchard(p):
    """Outside, the sunny orange grove behind the lab: orange trees, soft hills, a picket fence, flowers."""
    sky = f'<defs><linearGradient id="{p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86d3ff"/><stop offset=".8" stop-color="#e2f6ff"/></linearGradient></defs><rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}g)"/>'
    T = ("#62c46c", "#2f8a45")
    far = (sky + f'<circle cx="1560" cy="170" r="150" fill="#ffd52e" opacity=".22"/><circle cx="1560" cy="170" r="98" fill="#ffd52e"/>' + _puff(420, 190, .9, "#fff", "#fff") + _puff(1090, 110, .65, "#fff", "#fff")
           + '<path d="M-600 620 C0 480 420 560 900 540 S1800 470 2520 560 V900 H-600Z" fill="#b5e59a"/>' + "".join(_tree(x, y, .5, ("#86d27f", "#4aa95a"), "#ff8c1a") for x, y in ((250, 575), (560, 560), (870, 560), (1180, 552), (1480, 540), (1790, 546))))
    mid = ('<path d="M-600 740 C100 660 800 720 1400 690 S2200 700 2520 700 V1000 H-600Z" fill="#93d67e"/>' + _tree(90, 800, 1.35, T, "#ff8c1a") + _tree(1850, 800, 1.4, T, "#ff8c1a")
           + "".join(f'<path d="M{x} 800 V694 l17 -20 l17 20 V800Z" fill="#fff" stroke="#e2d5f5" stroke-width="4"/>' for x in range(330, 1620, 66)) + '<path d="M330 724 H1630 M330 772 H1630" stroke="#fff" stroke-width="15"/>')
    near = ('<rect x="-600" y="796" width="3120" height="1300" fill="#7fca6d"/><path d="M-600 800 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 V850 H-600Z" fill="#7fca6d"/>'
            + "".join(f'<path d="M{x} {y} l-9 -30 M{x + 11} {y} l2 -36 M{x + 22} {y} l12 -28" stroke="#57a84f" stroke-width="7" stroke-linecap="round"/>' for x, y in ((-60, 1000), (420, 1052), (760, 900), (1200, 1050), (1560, 920), (1960, 1030), (180, 900)))
            + _flw(60, 1040, 1.0, "#ff8ac4") + _flw(300, 980, .8, "#fff6b8") + _flw(1700, 1050, 1.0, "#ff8ac4") + _flw(1900, 980, .85, "#fff6b8"))
    return far, mid, near


def bg_bpond(p):
    """The green pond: reeds, lily pads, leafy hills."""
    sky = f'<defs><linearGradient id="{p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9be4f5"/><stop offset=".8" stop-color="#f1ffe2"/></linearGradient></defs><rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}g)"/>'
    far = (sky + _puff(600, 150, .85, "#fff", "#fff") + _puff(1400, 210, .7, "#fff", "#fff") + '<path d="M-600 560 C-100 380 300 440 760 520 S1700 380 2520 500 V900 H-600Z" fill="#a8e0a0"/>'
           + "".join(_tree(x, y, .62, ("#6fca7c", "#379552")) for x, y in ((120, 560), (420, 540), (1500, 520), (1800, 520))))
    pad = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M8 2 L84 -18 A96 27 0 1 0 92 8Z" fill="#35b957" stroke="#1b7436" stroke-width="6" stroke-linejoin="round"/></g>'
    reed = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-6 -120 4 -230 M34 0 Q40 -100 28 -180 M-30 0 Q-44 -80 -60 -150" stroke="#2f8a45" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="-10" y="-300" width="28" height="84" rx="14" fill="#a9744a"/><rect x="16" y="-242" width="26" height="74" rx="13" fill="#a9744a"/></g>'
    mid = ('<path d="M-600 660 C0 610 700 650 1300 630 S2200 640 2520 640 V900 H-600Z" fill="#7ed08a"/><path d="M-600 712 C200 690 1400 690 2520 712 V860 H-600Z" fill="#6cc9ea"/>'
           + "".join(f'<path d="M{x} {y} q36 -12 72 0" stroke="#d7f4ff" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((120, 750), (520, 770), (1000, 744), (1420, 772), (1760, 748))) + pad(360, 762, .8) + pad(1290, 752, .7) + pad(1620, 782, .9) + reed(40, 800, 1.1) + reed(1860, 800, 1.15) + reed(230, 800, .8))
    near = ('<path d="M-600 812 C0 780 700 806 1200 798 S2100 800 2520 806 V2100 H-600Z" fill="#cdeb9b"/>'
            + "".join(f'<path d="M{x} {y} l-9 -30 M{x + 11} {y} l2 -36 M{x + 22} {y} l12 -28" stroke="#8cc65a" stroke-width="7" stroke-linecap="round"/>' for x, y in ((-60, 1000), (420, 1050), (700, 890), (1240, 1050), (1560, 900), (1960, 1030), (180, 900)))
            + _flw(90, 1050, 1.0, "#fff6b8") + _flw(1780, 1050, 1.0, "#fff"))
    return far, mid, near


def bg_bnight(p):
    """The lab at sunset: a tall purple window with the first stars and a moon, lanterns in all the colours, the jars glowing softly on the sill."""
    far = (_wall(p, "#cdb6ff", "#e9dcff", "#c0a5fb", .5)
           + f'<defs><linearGradient id="{p}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b36b5"/><stop offset="1" stop-color="#ff9ccb"/></linearGradient></defs><path d="M500 640 V180 Q500 -60 960 -60 Q1420 -60 1420 180 V640Z" fill="url(#{p}w)" stroke="#fff" stroke-width="34"/>'
           + "".join(f'<path d="M{x} {y - r} L{x + r * .28:.0f} {y - r * .28:.0f} L{x + r} {y} L{x + r * .28:.0f} {y + r * .28:.0f} L{x} {y + r} L{x - r * .28:.0f} {y + r * .28:.0f} L{x - r} {y} L{x - r * .28:.0f} {y - r * .28:.0f}Z" fill="#fff3b0"/>' for x, y, r in ((610, 150, 18), (760, 60, 14), (1080, 40, 16), (1330, 260, 15), (880, 190, 11), (580, 330, 12), (1180, 180, 12)))
           + '<path d="M1290 90 A74 74 0 1 0 1330 200 A60 60 0 1 1 1290 90Z" fill="#fff3b0"/><path d="M500 560 C700 470 1000 560 1420 500 V640 H500Z" fill="#7d52cf"/><path d="M960 -60 V640 M500 330 H1420" stroke="#fff" stroke-width="18"/>')
    lan = "".join(f'<path d="M{x} {y} v40" stroke="{TXT}" stroke-width="6"/><circle cx="{x}" cy="{y + 84}" r="80" fill="{c}" opacity=".2"/><circle cx="{x}" cy="{y + 84}" r="46" fill="{c}" stroke="#fff" stroke-width="7"/><rect x="{x - 20}" y="{y + 32}" width="40" height="14" rx="6" fill="#fff"/>' for x, y, c in
                  ((-240, 50, RAINBOW[0]), (-60, 92, RAINBOW[1]), (130, 118, RAINBOW[2]), (320, 130, RAINBOW[3]), (1600, 130, RAINBOW[3]), (1790, 118, RAINBOW[4]), (1980, 92, RAINBOW[5]), (2160, 50, RAINBOW[0])))
    mid = (f'<path d="M-600 20 Q-100 190 440 120 M1480 120 Q2000 190 2520 20" stroke="{TXT}" stroke-width="7" fill="none"/>{lan}<rect x="420" y="636" width="1080" height="34" rx="14" fill="#fff" stroke="#b79cf0" stroke-width="6"/>'
           + f'<rect x="-600" y="742" width="3120" height="62" fill="#a987f0"/><rect x="-600" y="736" width="3120" height="12" fill="#fff"/>' + "".join(_jar(x, 806, s, c) for x, s, c in ((40, 1.2, "red"), (190, 1.0, "blue"), (320, .8, "purple"), (1620, .9, "purple"), (1770, 1.2, "blue"), (1920, 1.0, "red"))))
    near = f'<rect x="-600" y="800" width="3120" height="1300" fill="#efe4ff"/><rect x="-600" y="798" width="3120" height="9" fill="#c9b2f5"/>' + _dots(812, 7, 9)
    return far, mid, near


art.BG.update({"blab": bg_blab, "bmix": bg_bmix, "borchard": bg_borchard, "bpond": bg_bpond, "bnight": bg_bnight})
art.PLACE.update({"blab": "the Color Lab", "bmix": "the mixing room", "borchard": "the orange grove", "bpond": "the green pond", "bnight": "the lab at sunset"})
