"""Art for ms_ep01 "How Do Animals Sleep?": Oona the sea otter floating on her back in kelp, Dot the little bat hanging upside down, Rosa the flamingo
(awake on two legs, one leg up, asleep), the cave in the morning and the flamingo lagoon. Ids {p}_tw.. as in art_moon.py."""
import math, random
import art, art2, kit
import art_moon as M
from art_moon import _two, _ol, meye, grad, glow, stars, star, moon, cloud, CREAM, MOON, PINK, NIGHT0

OT = dict(fur="#9a6b4c", shade="#7c5239", face="#ecd2b0", line="#4a3040"); BT = dict(fur="#8d74b8", shade="#6f5a9a", wing="#5f4b8c", line="#3c2f60", ear="#ffb7c8"); FL = dict(f="#ff9fb8", s="#f0809e", l="#ffc6d4", line="#a8486c")


def otter(pid):
    """Oona floats on her back: her body along the water (y = 0), head at the left, feet at the right, paws on her chest, a ribbon of kelp across her.
    Parts: -body (all), -neck (head), -eyeL/-eyeR, -jaw, -al/-ar (paws), -feet, -kelp."""
    c = OT; T = lambda s, f, w=7: _two(s, f, c["line"], w)
    body = '<path d="M-150 -44 C-90 -104 120 -100 220 -50 C262 -26 262 16 214 32 C100 62 -90 58 -150 26Z"/>'
    tail = T('<path d="M214 -16 C280 -36 352 -32 380 -6 C352 24 280 26 214 14Z"/>', c["shade"])
    foot = lambda x, y, r: T(f'<path d="M{x - 26} {y} C{x - 30} {y - 54} {x - 14} {y - 84} {x + 4} {y - 84} C{x + 26} {y - 82} {x + 34} {y - 44} {x + 24} {y}Z" transform="rotate({r} {x} {y})"/>', c["shade"]) + f'<path d="M{x - 6} {y - 26} v-36 M{x + 10} {y - 26} v-34" stroke="{c["fur"]}" stroke-width="7" stroke-linecap="round" transform="rotate({r} {x} {y})"/>'
    paw = lambda x, y, r, n: f'<g id="{pid}-{n}">' + T(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="23" transform="rotate({r} {x} {y})"/>', c["shade"]) + '</g>'
    leafs = "".join(f'<path d="M{a} {b} q{12 * f} -30 {64 * f} -26 q{-22 * f} 30 {-64 * f} 26Z" fill="{g}" stroke="#1f5a4c" stroke-width="5" stroke-linejoin="round"/>' for a, b, f, g in ((40, -74, -1, "#4fae86"), (62, -44, 1, "#3f9a7c"), (52, -8, -1, "#4fae86"), (72, 20, 1, "#3f9a7c")))
    kelp = (f'<g id="{pid}-kelp"><path d="M-330 44 C-220 20 -120 62 -20 50 C60 40 40 -30 46 -84 C66 -96 84 -92 92 -84 C70 -20 90 50 170 50 C270 56 330 30 430 48" stroke="#1f5a4c" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-330 44 C-220 20 -120 62 -20 50 C60 40 40 -30 46 -84 C66 -96 84 -92 92 -84 C70 -20 90 50 170 50 C270 56 330 30 430 48" stroke="#3f9a7c" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{leafs}'
            + "".join(f'<path d="M{a} {b} q26 {d} 84 {d * .8:.0f} q-36 {-d * .8:.0f} -84 {-d * .8:.0f}Z" fill="#4fae86" stroke="#1f5a4c" stroke-width="5" stroke-linejoin="round"/><circle cx="{a}" cy="{b}" r="10" fill="#8ad3a6" stroke="#1f5a4c" stroke-width="4"/>' for a, b, d in ((-300, 40, 30), (-210, 38, -30), (-110, 52, 30), (200, 52, 30), (300, 46, -30), (380, 44, 28))) + '</g>')
    head_d = '<path d="M-210 -166 C-140 -166 -98 -124 -100 -66 C-102 -6 -144 22 -210 22 C-276 22 -318 -6 -320 -66 C-322 -124 -280 -166 -210 -166Z"/>'
    X = -210
    head = (f'<g id="{pid}-neck">' + "".join(T(f'<circle cx="{X + s * 88}" cy="-134" r="22"/>', c["fur"]) + f'<circle cx="{X + s * 88}" cy="-132" r="10" fill="{c["face"]}"/>' for s in (-1, 1)) + T(head_d, c["fur"])
            + f'<path d="M{X} -118 C{X + 40} -146 {X + 92} -112 {X + 88} -62 C{X + 84} -14 {X + 46} 10 {X} 10 C{X - 46} 10 {X - 84} -14 {X - 88} -62 C{X - 92} -112 {X - 40} -146 {X} -118Z" fill="{c["face"]}"/>'
            + meye(f"{pid}-eyeL", X - 42, -74, 27, "#d9b98f", "#5b3413", 48, c["line"]) + meye(f"{pid}-eyeR", X + 42, -74, 27, "#d9b98f", "#5b3413", 48, c["line"])
            + f'<ellipse cx="{X - 66}" cy="-34" rx="15" ry="9" fill="{PINK}" opacity=".8"/><ellipse cx="{X + 66}" cy="-34" rx="15" ry="9" fill="{PINK}" opacity=".8"/>'
            f'<ellipse cx="{X - 17}" cy="-30" rx="25" ry="20" fill="#fff6e4"/><ellipse cx="{X + 17}" cy="-30" rx="25" ry="20" fill="#fff6e4"/><path d="M{X - 17} -24 q8 11 17 0 q9 11 17 0" stroke="{c["line"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M{X - 13} -20 Q{X} 8 {X + 13} -20Z" fill="#a03a58" stroke="{c["line"]}" stroke-width="5" stroke-linejoin="round"/></g><path d="M{X - 17} -52 q17 -10 34 0 q-2 16 -17 18 q-15 -2 -17 -18Z" fill="#3a2430"/>'
            f'<path d="M{X - 46} -30 h-34 M{X - 46} -22 l-32 8 M{X + 46} -30 h34 M{X + 46} -22 l32 8" stroke="{c["shade"]}" stroke-width="4" stroke-linecap="round"/></g>')
    water = (f'<path d="M-420 34 C-300 14 -200 48 -90 36 S120 46 230 34 S400 26 470 38 C480 74 380 96 220 98 C0 108 -240 104 -360 88 C-430 76 -440 50 -420 34Z" fill="#4653ae" opacity=".72"/><path d="M-420 34 C-300 14 -200 48 -90 36 S120 46 230 34 S400 26 470 38" stroke="#aab4f4" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>')
    return (f'<g id="{pid}"><g id="{pid}-body">{tail}<g id="{pid}-feet">{foot(196, -24, 14)}{foot(240, -14, 30)}</g>{T(body, c["fur"])}<path d="M-120 -42 C-60 -82 90 -84 170 -50 C120 -24 -60 -18 -120 -42Z" fill="{c["face"]}" opacity=".55"/>{head}{paw(-58, -62, 14, "al")}{paw(-46, -26, -8, "ar")}{kelp}</g>{water}</g>')


def bat(pid, big=True):
    """Dot the little bat hangs from her feet: (0, 0) is where her toes hold on, she hangs down to y = 330. Wings folded at her sides. Parts: -swing (turns about the toes),
    -wl / -wr (wings), -eyeL / -eyeR, -jaw."""
    c = BT; T = lambda s, f, w=7: _two(s, f, c["line"], w)
    toes = "".join(f'<path d="M{x} 60 V10 M{x} 12 q-12 -22 0 -26 M{x} 12 q-2 -24 10 -26 M{x} 12 q14 -14 20 -22" stroke="{c["line"]}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M{x} 60 V10 M{x} 12 q-12 -22 0 -26 M{x} 12 q-2 -24 10 -26 M{x} 12 q14 -14 20 -22" stroke="{c["ear"]}" stroke-width="7" stroke-linecap="round" fill="none"/>' for x in (-26, 22))
    body = T('<ellipse cx="0" cy="118" rx="66" ry="84"/>', c["fur"]) + '<ellipse cx="0" cy="124" rx="40" ry="58" fill="#cbb8e6"/>'
    wing = lambda s: f'<g id="{pid}-w{"l" if s < 0 else "r"}">' + T(f'<path d="M{s * 40} 196 C{s * 112} 190 {s * 128} 120 {s * 104} 58 C{s * 92} 36 {s * 74} 40 {s * 62} 52 C{s * 56} 40 {s * 40} 40 {s * 32} 52 C{s * 26} 100 {s * 22} 150 {s * 40} 196Z"/>', c["wing"]) + f'<path d="M{s * 48} 186 C{s * 84} 150 {s * 96} 100 {s * 92} 56 M{s * 46} 184 C{s * 64} 140 {s * 66} 100 {s * 62} 62" stroke="#7d68ae" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    # the head is drawn upright and turned over: upside down like the rest of her
    ears = "".join(T(f'<path d="M{s * 22} -62 L{s * 74} -140 L{s * 88} -38Z"/>', c["fur"]) + f'<path d="M{s * 38} -66 L{s * 68} -112 L{s * 76} -52Z" fill="{c["ear"]}"/>' for s in (-1, 1))
    head = (f'<g transform="translate(0 252) rotate(180)">{ears}' + T('<path d="M0 -78 C58 -78 92 -44 90 0 C88 44 52 66 0 66 C-52 66 -88 44 -90 0 C-92 -44 -58 -78 0 -78Z"/>', c["fur"]) + f'<ellipse cx="0" cy="26" rx="52" ry="30" fill="#cbb8e6"/>'
            + meye(f"{pid}-eyeL", -36, -12, 27, c["shade"], "#4a3a8a", 48, c["line"]) + meye(f"{pid}-eyeR", 36, -12, 27, c["shade"], "#4a3a8a", 48, c["line"])
            + f'<ellipse cx="-62" cy="22" rx="14" ry="9" fill="{PINK}" opacity=".8"/><ellipse cx="62" cy="22" rx="14" ry="9" fill="{PINK}" opacity=".8"/><path d="M-11 12 q11 -8 22 0 q-3 12 -11 12 q-8 0 -11 -12Z" fill="{c["line"]}"/>'
            f'<path d="M-15 32 q8 9 15 0 q7 9 15 0" stroke="{c["line"]}" stroke-width="5" fill="none" stroke-linecap="round"/><g id="{pid}-jaw" opacity="0"><path d="M-11 36 Q0 58 11 36Z" fill="#a03a58"/></g></g>')
    return f'<g id="{pid}"><g id="{pid}-swing">{toes}{body}{head}{wing(-1)}{wing(1)}</g></g>'


def flamingo(pid, asleep=False):
    """Rosa the flamingo, side view, standing in shallow water (feet on y = 0). Awake: -neck turns about (70 -360); -leg2 is her second leg standing, -tuck the same leg folded up
    under her (hidden; the episode cross-fades them). asleep=True: one leg, the neck curled back and the head resting on her feathers, eye closed."""
    c = FL; T = lambda s, f, w=7: _two(s, f, c["line"], w)
    leg = lambda x, n: f'<g id="{pid}-{n}"><path d="M{x} -270 V-10" stroke="{c["line"]}" stroke-width="28" stroke-linecap="round"/><path d="M{x} -270 V-10" stroke="{c["s"]}" stroke-width="14" stroke-linecap="round"/><circle cx="{x}" cy="-140" r="15" fill="{c["s"]}" stroke="{c["line"]}" stroke-width="7"/></g>'
    tuck = f'<path d="M36 -270 L74 -196 L-40 -214" stroke="{c["line"]}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M36 -270 L74 -196 L-40 -214" stroke="{c["s"]}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    body = ('<path d="M104 -372 C130 -310 70 -248 -20 -250 C-96 -252 -150 -290 -196 -270 C-180 -330 -120 -400 -20 -410 C40 -416 88 -406 104 -372Z"/>')
    fea = f'<path d="M60 -366 C40 -300 -60 -282 -150 -292 C-120 -340 -60 -380 60 -366Z" fill="{c["s"]}"/><path d="M36 -350 C14 -318 -50 -306 -104 -310" stroke="{c["l"]}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M40 -326 C10 -300 -40 -294 -80 -296" stroke="{c["l"]}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
    bill = lambda: f'<path d="M64 -14 C98 -14 120 4 118 40 C112 56 100 58 92 46 C92 30 80 22 58 20Z" fill="#ffe3c8" stroke="{c["line"]}" stroke-width="7" stroke-linejoin="round"/><path d="M110 12 C120 24 120 44 112 54 C104 58 96 52 92 44 C94 30 100 20 110 12Z" fill="#3a2a44"/>'
    eye_ = lambda: meye(f"{pid}-eye", 30, -12, 21, "#ffb9cb", "#6a3a5a", 48, c["line"]) + f'<ellipse cx="22" cy="18" rx="13" ry="8" fill="#ff6f96" opacity=".6"/>'
    hd = '<path d="M0 -50 C42 -52 70 -30 70 0 C70 26 44 40 8 38 C-30 36 -46 20 -46 -4 C-46 -32 -28 -50 0 -50Z"/>'
    if asleep:
        nk = "M78 -350 C150 -400 156 -500 90 -520 C40 -534 4 -510 -4 -478"
        up = (f'<path d="{nk}" stroke="{c["line"]}" stroke-width="58" fill="none" stroke-linecap="round"/><path d="{nk}" stroke="{c["f"]}" stroke-width="44" fill="none" stroke-linecap="round"/>'
              f'<g id="{pid}-neck"><g transform="translate(4 -462) scale(-1 1) rotate(30)">{bill()}{T(hd, c["f"])}{eye_()}<g id="{pid}-jaw" opacity="0"></g></g></g>')
        front = f'<path d="M56 -396 C20 -440 -70 -424 -104 -398 C-150 -372 -170 -330 -184 -296 C-120 -286 -30 -296 30 -340 C52 -356 62 -378 56 -396Z" fill="{c["f"]}" stroke="{c["line"]}" stroke-width="7" stroke-linejoin="round"/><path d="M34 -388 C0 -414 -60 -402 -92 -380 C-60 -350 0 -350 34 -388Z" fill="{c["l"]}" opacity=".7"/><path d="M6 -340 C-30 -318 -80 -308 -130 -306 M24 -358 C-20 -330 -70 -326 -110 -326" stroke="{c["s"]}" stroke-width="9" fill="none" stroke-linecap="round"/>'
        return f'<g id="{pid}"><g id="{pid}-body">{leg(0, "leg1")}{tuck}{T(body, c["f"])}{fea}{up}{front}</g></g>'
    nk = "M76 -350 C160 -380 150 -450 110 -500 C74 -546 80 -606 128 -626"
    up = (f'<g id="{pid}-neck"><path d="{nk}" stroke="{c["line"]}" stroke-width="58" fill="none" stroke-linecap="round"/><path d="{nk}" stroke="{c["f"]}" stroke-width="44" fill="none" stroke-linecap="round"/><g transform="translate(136 -628)">{bill()}{T(hd, c["f"])}{eye_()}<g id="{pid}-jaw" opacity="0"></g></g></g>')
    return f'<g id="{pid}"><g id="{pid}-body">{leg(36, "leg2")}<g id="{pid}-tuck" opacity="0">{tuck}</g>{leg(0, "leg1")}{up}{T(body, c["f"])}{fea}</g></g>'


_r = lambda f, eyes, neck=None: dict(build=f, neck=neck, tail=None, ear=None, legs=None, hip=0, jaw=("y", 5), eyes=eyes, brows=[])
art2.RIGS.update({"m_otter": _r(otter, ["eyeL", "eyeR"]), "m_bat": _r(bat, ["eyeL", "eyeR"]), "m_flam": _r(flamingo, ["eye"], "70 -360"), "m_flam_zz": _r(lambda p: flamingo(p, True), ["eye"])})
kit.PT.update({"m_otter": {"head": (-210, -70), "body": (20, -30), "all": (30, -40), "feet": (0, 0), "top": (-210, -170)}, "m_bat": {"head": (0, 252), "body": (0, 120), "all": (0, 170), "feet": (0, 0), "top": (0, 380)},
               "m_flam": {"head": (140, -628), "body": (0, -330), "all": (10, -350), "feet": (0, 0), "top": (130, -690)}, "m_flam_zz": {"head": (-14, -446), "body": (0, -330), "all": (0, -300), "feet": (0, 0), "top": (70, -550)}})
kit.BOX.update({"m_otter": (-430, 480, -170), "m_bat": (-130, 130, 0), "m_flam": (-200, 260, -690), "m_flam_zz": (-200, 180, -560)})


def bg_mcave(p):
    """A cosy rock hollow in the early morning: violet rock all round, outside a peach sky with the sun just coming up. The roof the bats hold on to is at y = 190-210."""
    far = (grad(p + "s", "#f7b7b0", "#ffd2a8", "#ffe9c0") + f'<rect x="-600" y="-900" width="3120" height="2000" fill="url(#{p}s)"/>{glow(p + "sg", 1180, 590, 420, "#fff3c0", .9)}<circle cx="1180" cy="600" r="92" fill="#fff3c4"/>' + cloud(760, 360, .9, "#ffe4d6", .9) + cloud(1400, 300, .7, "#ffe4d6", .8)
           + '<path d="M-600 640 C0 560 700 660 1100 610 S1900 590 2520 640 V1100 H-600Z" fill="#b58fc4"/><path d="M-600 720 C200 660 800 740 1300 690 S2100 680 2520 720 V1100 H-600Z" fill="#8d6fb4"/>')
    mid = '<path d="M-600 -900 H2520 V2000 H-600Z M420 1000 C340 780 330 480 520 330 C700 200 1240 200 1430 330 C1610 470 1590 780 1510 1000Z" fill="#4d3f86" fill-rule="evenodd"/><path d="M420 1000 C340 780 330 480 520 330 C700 200 1240 200 1430 330 C1610 470 1590 780 1510 1000" stroke="#7a66b8" stroke-width="18" fill="none" opacity=".8"/>'
    near = ('<path d="M-600 -900 H2520 V150 C2200 210 1900 150 1700 205 C1500 240 1300 180 1100 200 C900 222 700 178 520 206 C300 240 0 170 -600 200Z" fill="#3a2f6c"/><path d="M-600 200 C0 170 300 240 520 206 C700 178 900 222 1100 200 C1300 180 1500 240 1700 205 C1900 150 2200 210 2520 150" stroke="#65539f" stroke-width="12" fill="none"/>'
            + "".join(f'<path d="M{x - 46} {y} Q{x - 8} {y + h * .6} {x} {y + h} Q{x + 10} {y + h * .6} {x + 46} {y}Z" fill="#3a2f6c"/>' for x, y, h in ((120, 190, 190), (260, 200, 110), (1690, 190, 170), (1830, 160, 110), (-120, 180, 150)))
            + '<path d="M-600 1000 C-100 900 300 960 700 975 S1500 940 1800 910 S2300 930 2520 900 V2000 H-600Z" fill="#3a2f6c"/><path d="M-600 1000 C-100 900 300 960 700 975 S1500 940 1800 910 S2300 930 2520 900" stroke="#65539f" stroke-width="12" fill="none"/>'
            + "".join(f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 q-4 -40 -24 -58 M0 0 q2 -46 6 -70 M0 0 q10 -36 34 -50" stroke="#6fae9a" stroke-width="10" fill="none" stroke-linecap="round"/></g>' for x, y, s in ((180, 950, 1.2), (1640, 935, 1.1), (1760, 925, .8), (60, 945, .8))))
    return far, mid, near


def bg_mlagoon(p):
    """A quiet lagoon at nightfall: a rose and violet sky, far flamingos asleep, reeds, still water with the sky in it."""
    fl = lambda x, y, s, f=1: f'<g transform="translate({x} {y}) scale({s * f} {s})" fill="#d98ab4"><path d="M40 -120 C44 -94 10 -76 -20 -78 C-50 -80 -66 -92 -80 -86 C-70 -116 -40 -134 0 -136 C24 -136 36 -132 40 -120Z"/><path d="M-4 -84 V0" stroke="#d98ab4" stroke-width="9"/><path d="M30 -116 C62 -134 60 -170 34 -176 C14 -180 2 -170 0 -156" stroke="#d98ab4" stroke-width="18" fill="none" stroke-linecap="round"/></g>'
    far = (grad(p + "s", "#2a2168", "#5a459f", "#b072b4", "#f0a3ae") + f'<rect x="-600" y="-900" width="3120" height="1560" fill="url(#{p}s)"/>' + stars(p, ((240, 110, 1.0), (460, 210, .8), (760, 90, .8), (1080, 190, .8), (1790, 250, .9), (1260, 70, .8)), 31, 70, (-600, 2520, -880, 330)) + moon(p, 1540, 210, 92)
           + cloud(420, 400, 1.0, "#c98ac0", .6) + cloud(1200, 440, .9, "#c98ac0", .5) + '<path d="M-600 600 C-200 500 200 560 620 540 S1500 500 2520 570 V700 H-600Z" fill="#6a4f9c"/><path d="M-600 640 C0 590 700 630 1200 606 S2100 600 2520 630 V700 H-600Z" fill="#553f8a"/>')
    mid = (grad(p + "l", "#d78fb8", "#8a68b8", "#4b4494") + f'<rect x="-600" y="646" width="3120" height="1400" fill="url(#{p}l)"/>' + fl(330, 720, .8) + fl(470, 706, .62, -1) + fl(1420, 712, .7) + fl(1560, 730, .85, -1)
           + "".join(f'<ellipse cx="{1540 + d}" cy="{y}" rx="{w}" ry="7" fill="#fff0bd" opacity="{o}"/>' for d, y, w, o in ((0, 760, 90, .5), (12, 792, 70, .4), (-10, 830, 100, .3))))
    wave = lambda k, x, y, w: f'<path id="{p}_w{k}" d="M{x} {y} q{w / 4} -12 {w / 2} 0 t{w / 2} 0" stroke="#e6b6dc" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>'
    reed = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-4 -120 -10 -200 -24 -280 M20 0 C22 -120 24 -220 34 -320 M40 0 C50 -100 70 -170 92 -230 M-20 0 C-40 -90 -60 -130 -84 -170" stroke="#3a5c80" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="-34" y="-340" width="22" height="74" rx="11" fill="#7a4a5a" transform="rotate(-4 -24 -300)"/><rect x="24" y="-386" width="22" height="78" rx="11" fill="#7a4a5a" transform="rotate(4 34 -340)"/></g>'
    lily = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L74 -18 A80 26 0 1 1 60 -22Z" fill="#4f9a94"/><path d="M-20 -14 q-20 -30 0 -46 q20 16 0 46 M-20 -14 q-40 -8 -44 -32 q34 0 44 32 M-20 -14 q40 -8 44 -32 q-34 0 -44 32" fill="#ffd6e2"/></g>'
    near = wave(0, 300, 840, 220) + wave(1, 1180, 880, 240) + wave(2, 560, 960, 260) + wave(3, 1560, 960, 220) + wave(4, 60, 920, 200) + reed(70, 960, 1.1) + reed(-90, 1000, 1.2) + reed(1830, 950, 1.1) + reed(1990, 1000, 1.2) + lily(330, 1010, 1.0) + lily(1620, 1040, 1.1) + lily(1420, 830, .6)
    return far, mid, near


art.BG.update({"mcave": bg_mcave, "mlagoon": bg_mlagoon})
art.PLACE.update({"mcave": "the bats' cave in the morning", "mlagoon": "the flamingo lagoon"})


def ripple(pid):
    """Still-water rings round a leg."""
    return f'<g id="{pid}"><ellipse cx="0" cy="0" rx="60" ry="12" fill="none" stroke="#ffd6ea" stroke-width="7" opacity=".8"/><ellipse cx="0" cy="0" rx="110" ry="22" fill="none" stroke="#ffd6ea" stroke-width="5" opacity=".5"/></g>'
