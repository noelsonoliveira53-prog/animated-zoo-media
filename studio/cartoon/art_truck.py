"""Tiny Truck Town's 2D world (first drawn Jan 1 2027 for ts_ep01): Bolt the little tow truck, his friends, the people of the town and its places.
Flat fills, one darker and one lighter shade, a thick coloured outline, in the style of the Zoo's cartoons; the channel's colours (#7fd3ff to #c9f0ff, text
#173a63, accent #e8402f). Bolt keeps what the 3D trucks had: a blue windscreen with big brown eyes, heavy brows, pink cheeks, round headlights, a silver bumper.
Nothing here changes a Zoo or Gizmo drawing. Vehicles face right, wheels on y = 0; people face the viewer, feet on y = 0.

Kinds: bolt, dot (the little yellow car), minty (a green car), rosie (the pink flatbed), rosie_load (Rosie with Minty on her bed), kid_a, kid_b, tess (the mechanic).
Parts the episodes move (each {pid}-...):
  vehicles  -tilt (the whole vehicle leans: towed cars), -body (the suspension: bounces over the wheels), -w0 -w1 (wheels: rotate about WHEELS[kind]),
            -glowL -glowR (roof lights lit, opacity), -ml -mr (mirrors), -lift (Bolt's wheel lift: y), -hook (swings about "-418 -418"), -horn (sound waves, opacity)
            Rosie: -bedr (rotates about BED_PIVOT) > -beds (slides along itself: x) ; rosie_load: -load (Minty on the bed: x) ; -drum (the winch: rotates about DRUM)
  people    -al -ar (arms, shoulders at (-44 -196) / (44 -196)), -roll (two fists that roll round each other, hidden), -leg (feet)
Places: tt_town, tt_eve (the town in the evening), tt_street (the houses), tt_sea (the seaside road), tt_shop (the repair shop), tt_park (the park fence)."""
import math
import art, art2, kit
from art import eye, SUN

SKY = ("#7fd3ff", "#c9f0ff"); NAVY = "#173a63"; RED = "#e8402f"; HOOK = "#ffc928"
TYRE = "#2f3547"; TYRE_L = "#1d2130"; CHROME = ("#dfe8f1", "#a9bacb", "#7288a0")
PAL = {"bolt": dict(f=RED, d="#c02c20", l="#ff7a66", ln="#8a1a14"), "dot": dict(f="#ffd035", d="#eba91b", l="#ffe88a", ln="#a86a08"),
       "minty": dict(f="#4fc98a", d="#2fa36a", l="#9be8c0", ln="#1b6b46"), "rosie": dict(f="#ff86b3", d="#e55f93", l="#ffb9d4", ln="#9c2f5e")}
WHEELS = {"bolt": ("-335 -72", "-120 -72"), "bolt_tow": ("-335 -72", "-120 -72"), "dot": ("-230 -54", "-68 -54"), "minty": ("-230 -54", "-68 -54"), "rosie": ("-640 -72", "-120 -72"), "rosie_load": ("-640 -72", "-120 -72")}
BED_PIVOT = "-690 -150"; DRUM = "-214 -236"


# ================================================================== vehicles
def _wheel(pid, x, r, hub):
    sp = "".join(f'<rect x="{x - r * .09:.1f}" y="{-r - r * .5:.1f}" width="{r * .18:.1f}" height="{r * .5:.1f}" rx="{r * .08:.1f}" fill="{CHROME[2]}" transform="rotate({a} {x} {-r})"/>' for a in range(0, 360, 72))
    return (f'<g id="{pid}"><circle cx="{x}" cy="{-r}" r="{r}" fill="{TYRE}" stroke="{TYRE_L}" stroke-width="8"/><circle cx="{x}" cy="{-r}" r="{r * .6:.1f}" fill="{CHROME[0]}" stroke="{CHROME[2]}" stroke-width="5"/>'
            f'{sp}<circle cx="{x}" cy="{-r}" r="{r * .22:.1f}" fill="{hub}"/></g>')


def _front(pid, c, x, k, roof="truck"):
    """The face: the front of the cab, its middle at x, size k. Windscreen with the eyes, brows, cheeks, mouth, headlights, bumper."""
    ln = c["ln"]; hw = 130 if roof == "truck" else 62
    top = (f'<path d="M-168 -110 V-400 Q-168 -452 -116 -452 H116 Q168 -452 168 -400 V-110Z" fill="{c["f"]}" stroke="{ln}" stroke-width="11" stroke-linejoin="round"/>' if roof == "truck" else
           f'<path d="M-176 -96 V-250 Q-176 -284 -150 -300 L-124 -400 Q-112 -440 -66 -440 H66 Q112 -440 124 -400 L150 -300 Q176 -284 176 -250 V-96Z" fill="{c["f"]}" stroke="{ln}" stroke-width="13" stroke-linejoin="round"/>')
    glass = (f'<rect x="-140" y="-416" width="280" height="158" rx="38" fill="#bfe9ff" stroke="{ln}" stroke-width="8"/>' if roof == "truck" else
             f'<path d="M-112 -388 Q-104 -412 -72 -412 H72 Q104 -412 112 -388 L134 -286 Q138 -262 110 -262 H-110 Q-138 -262 -134 -286Z" fill="#bfe9ff" stroke="{ln}" stroke-width="9"/>')
    shine = '<path d="M-118 -300 L-70 -404 H-38 L-90 -286Z" fill="#fff" opacity=".5"/>'
    tyres = f'<rect x="-150" y="-84" width="74" height="86" rx="20" fill="{TYRE}" stroke="{TYRE_L}" stroke-width="8"/><rect x="76" y="-84" width="74" height="86" rx="20" fill="{TYRE}" stroke="{TYRE_L}" stroke-width="8"/>'
    lower = f'<path d="M-163 -150 Q0 -118 163 -150 V-112 H-163Z" fill="{c["d"]}" opacity=".7"/><path d="M{-hw} -430 Q0 -440 {hw} -430" stroke="{c["l"]}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    mir = "".join(f'<g id="{pid}-m{n}"><path d="M{s * 166} -330 h{s * 26}" stroke="{ln}" stroke-width="12" stroke-linecap="round"/><rect x="{s * 208 - 19}" y="-372" width="38" height="74" rx="14" fill="{c["f"]}" stroke="{ln}" stroke-width="9"/></g>' for n, s in (("l", -1), ("r", 1)))
    lamp = "".join(f'<circle cx="{s * 122}" cy="-166" r="32" fill="#fff6cf" stroke="{CHROME[2]}" stroke-width="9"/><circle cx="{s * 122 - 9}" cy="-176" r="10" fill="#fff"/>' for s in (-1, 1))
    cheek = "".join(f'<ellipse cx="{s * 128}" cy="-226" rx="25" ry="15" fill="#ff9dbb" opacity=".95"/>' for s in (-1, 1))
    brow = "".join(f'<path id="{pid}-brow{n}" d="M{s * 104} -414 Q{s * 66} -446 {s * 26} -424" stroke="{TYRE_L}" stroke-width="15" fill="none" stroke-linecap="round"/>' for n, s in (("L", -1), ("R", 1)))
    mouth = (f'<g id="{pid}-smile"><path d="M-58 -208 Q0 -152 58 -208" stroke="{TYRE_L}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-66 -214 q-4 6 2 12 M66 -214 q4 6 -2 12" stroke="{TYRE_L}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
             f'<g id="{pid}-frown" opacity="0"><path d="M-44 -176 Q0 -208 44 -176" stroke="{TYRE_L}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
             f'<g id="{pid}-jaw" opacity="0"><path d="M-64 -222 Q0 -206 64 -222 Q60 -138 0 -138 Q-60 -138 -64 -222Z" fill="#6b1420" stroke="{TYRE_L}" stroke-width="9" stroke-linejoin="round"/><path d="M-34 -156 Q0 -184 34 -156 Q18 -143 0 -143 Q-18 -143 -34 -156Z" fill="#ff7f97"/><path d="M-50 -214 Q0 -202 50 -214 L46 -200 Q0 -190 -46 -200Z" fill="#fff"/></g>')
    bump = (f'<rect x="-190" y="-124" width="380" height="48" rx="22" fill="{CHROME[0]}" stroke="{CHROME[2]}" stroke-width="9"/><path d="M-166 -110 H150" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M-166 -88 H166" stroke="{CHROME[1]}" stroke-width="8" stroke-linecap="round"/>')
    eyes = eye(f"{pid}-eyeL", -62, -338, 58, lid=c["l"]) + eye(f"{pid}-eyeR", 62, -338, 58, lid=c["l"])
    return f'<g transform="translate({x} 0) scale({k})">{tyres}</g>', f'<g transform="translate({x} 0) scale({k})">{mir}{top}{lower}{glass}{shine}{eyes}{brow}{cheek}{lamp}{mouth}{bump}</g>'


def _beacon(pid, x, y, k=1):
    """Two amber lights on the roof; -glowL / -glowR are the same lamps lit, with rays."""
    o = f'<g transform="translate({x} {y}) scale({k})"><rect x="-104" y="-14" width="208" height="22" rx="10" fill="{TYRE}"/>'
    for n, s in (("L", -1), ("R", 1)):
        o += (f'<path d="M{s * 62 - 36} -12 V-34 Q{s * 62 - 36} -58 {s * 62} -58 Q{s * 62 + 36} -58 {s * 62 + 36} -34 V-12Z" fill="#f39a1e" stroke="#a85d06" stroke-width="7"/>'
              f'<g id="{pid}-glow{n}" opacity="0"><circle cx="{s * 62}" cy="-34" r="92" fill="#ffd94a" opacity=".38"/>'
              + "".join(f'<path d="M{s * 62} -104 v-32" stroke="#ffe36b" stroke-width="12" stroke-linecap="round" transform="rotate({a} {s * 62} -34)"/>' for a in (-60, -20, 20, 60))
              + f'<path d="M{s * 62 - 36} -12 V-34 Q{s * 62 - 36} -58 {s * 62} -58 Q{s * 62 + 36} -58 {s * 62 + 36} -34 V-12Z" fill="#ffe65c" stroke="#e59a10" stroke-width="7"/><ellipse cx="{s * 62 - 10}" cy="-42" rx="9" ry="7" fill="#fff"/></g>')
    return o + '</g>'


def _horn(pid, x, y, k=1):
    return (f'<g id="{pid}-horn" opacity="0"><g transform="translate({x} {y}) scale({k})" stroke="{HOOK}" stroke-width="15" fill="none" stroke-linecap="round">'
            '<path d="M0 -34 Q22 0 0 34"/><path d="M36 -62 Q74 0 36 62"/><path d="M74 -90 Q126 0 74 90"/></g></g>')


def _wrap(pid, x0, x1, static, body):
    return (f'<g id="{pid}"><ellipse cx="{(x0 + x1) / 2}" cy="3" rx="{(x1 - x0) / 2}" ry="17" fill="#000" opacity=".17"/><g id="{pid}-tilt">{static[0]}<g id="{pid}-body">{body}</g>{static[1]}</g></g>')


def bolt(pid, tow=False):
    """Bolt. tow=False: the wheel lift stands folded behind the bed; tow=True: it reaches back, a towed car's front wheels sit between its two yellow stops."""
    c = PAL["bolt"]; ln = c["ln"]; tyres, face = _front(pid, c, 112, 1.0)
    lift = (f'<g id="{pid}-lift"><path d="M-420 -104 L-500 -44" stroke="{CHROME[2]}" stroke-width="34" stroke-linecap="round"/><path d="M-420 -104 L-500 -44" stroke="{CHROME[1]}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-500 -36 H-700" stroke="{TYRE_L}" stroke-width="32" stroke-linecap="round"/><path d="M-500 -36 H-700" stroke="{HOOK}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-700 -36 V-66 M-506 -36 V-66" stroke="{TYRE_L}" stroke-width="30" stroke-linecap="round"/><path d="M-700 -38 V-64 M-506 -38 V-64" stroke="{HOOK}" stroke-width="16" stroke-linecap="round"/></g>')
    if not tow:
        lift = (f'<g id="{pid}-lift"><path d="M-440 -84 H-494 V-236" stroke="{TYRE_L}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-440 -84 H-494 V-236" stroke="{HOOK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>')
    boom = (f'<path d="M-214 -214 L-414 -420" stroke="{TYRE_L}" stroke-width="46" stroke-linecap="round"/><path d="M-214 -214 L-414 -420" stroke="{CHROME[0]}" stroke-width="28" stroke-linecap="round"/>'
            f'<path d="M-330 -214 L-330 -326" stroke="{TYRE_L}" stroke-width="28" stroke-linecap="round"/><path d="M-330 -214 L-330 -326" stroke="{CHROME[1]}" stroke-width="13" stroke-linecap="round"/>'
            f'<g id="{pid}-hook"><path d="M-418 -418 V-318" stroke="{TYRE_L}" stroke-width="9"/><circle cx="-418" cy="-302" r="17" fill="{HOOK}" stroke="#a86a08" stroke-width="7"/>'
            f'<path d="M-418 -286 V-262 q0 30 -30 30 q-28 0 -28 -28" stroke="#a86a08" stroke-width="27" fill="none" stroke-linecap="round"/><path d="M-418 -286 V-262 q0 30 -30 30 q-28 0 -28 -28" stroke="{HOOK}" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
            f'<circle cx="-418" cy="-422" r="26" fill="{HOOK}" stroke="#a86a08" stroke-width="8"/><circle cx="-418" cy="-422" r="8" fill="#a86a08"/>')
    bed = (f'<path d="M-448 -232 H-170 V-88 H-448 Q-462 -88 -462 -104 V-216 Q-462 -232 -448 -232Z" fill="{c["f"]}" stroke="{ln}" stroke-width="11" stroke-linejoin="round"/>'
           f'<path d="M-452 -178 H-170" stroke="#fff" stroke-width="18"/><path d="M-446 -214 H-184" stroke="{c["l"]}" stroke-width="10" stroke-linecap="round"/><rect x="-474" y="-176" width="24" height="44" rx="8" fill="#ff9a3c" stroke="{ln}" stroke-width="6"/>'
           f'<path d="M-430 -70 A96 96 0 0 1 -240 -70Z" fill="{ln}"/>')
    side = (f'<path d="M-196 -92 V-330 Q-190 -432 -110 -440 H-20 V-92Z" fill="{c["d"]}" stroke="{ln}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M-168 -286 Q-164 -392 -104 -400 H-70 V-286Z" fill="#9fdcff" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/><path d="M-148 -300 L-118 -384" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M-160 -236 h34" stroke="{CHROME[0]}" stroke-width="12" stroke-linecap="round"/><path d="M-214 -70 A96 96 0 0 1 -26 -70Z" fill="{ln}"/>')
    wheels = _wheel(f"{pid}-w0", -335, 72, HOOK) + _wheel(f"{pid}-w1", -120, 72, HOOK)
    return _wrap(pid, -470, 300, (lift, ""), boom + bed + side + wheels + tyres + face + _beacon(pid, 20, -452) + _horn(pid, 330, -200))


def car(pid, kind):
    c = PAL[kind]; ln = c["ln"]; tyres, face = _front(pid, c, 84, .66, "car")
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".92"/>' for x, y, r in ((-284, -150, 13), (-236, -172, 10), (-146, -164, 14), (-186, -150, 8), (-104, -142, 9), (-152, -116, 7))) if kind == "dot" else f'<path d="M-308 -144 H-40" stroke="#fff" stroke-width="13"/>'
    side = (f'<path d="M-262 -200 Q-240 -290 -170 -294 H10 V-190Z" fill="{c["d"]}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/><path d="M-232 -206 Q-214 -268 -164 -272 H-122 V-206Z" fill="#9fdcff" stroke="{ln}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-108 -272 H-44 V-206 H-108Z" fill="#9fdcff" stroke="{ln}" stroke-width="7"/><path d="M-316 -62 V-160 Q-316 -204 -272 -206 H0 V-62Z" fill="{c["f"]}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>{dots}'
            f'<rect x="-330" y="-164" width="20" height="36" rx="8" fill="#ff6b5e" stroke="{ln}" stroke-width="5"/><rect x="-336" y="-92" width="44" height="26" rx="12" fill="{CHROME[0]}" stroke="{CHROME[2]}" stroke-width="6"/>'
            f'<path d="M-300 -54 A70 70 0 0 1 -160 -54Z" fill="{ln}"/><path d="M-138 -54 A70 70 0 0 1 2 -54Z" fill="{ln}"/>')
    return _wrap(pid, -325, 205, ("", ""), side + _wheel(f"{pid}-w0", -230, 54, "#fff") + _wheel(f"{pid}-w1", -68, 54, "#fff") + tyres + face)


def rosie(pid, load=False):
    c = PAL["rosie"]; ln = c["ln"]; tyres, face = _front(pid, c, 112, 1.0)
    chassis = f'<rect x="-740" y="-128" width="600" height="44" rx="12" fill="#5b6478" stroke="{TYRE_L}" stroke-width="9"/>'
    cargo = f'<g id="{pid}-load"><g transform="translate(-440 -176) scale(.86)">{car(pid + "-ld", "minty")}</g></g>' if load else ""
    bed = (f'<g id="{pid}-bedr"><g id="{pid}-beds"><rect x="-790" y="-176" width="596" height="36" rx="10" fill="{CHROME[0]}" stroke="{CHROME[2]}" stroke-width="9"/><path d="M-776 -148 H-206" stroke="{HOOK}" stroke-width="12"/>'
           + "".join(f'<path d="M{x} -148 l18 0" stroke="{TYRE_L}" stroke-width="12"/>' for x in range(-770, -210, 44))
           + f'<path d="M-212 -176 V-236" stroke="{CHROME[2]}" stroke-width="26" stroke-linecap="round"/>{cargo}'
           f'<g id="{pid}-cable" opacity="0"><path d="M-214 -236 L-812 -206" stroke="{TYRE_L}" stroke-width="10" stroke-linecap="round"/><circle cx="-812" cy="-206" r="13" fill="{HOOK}" stroke="{TYRE_L}" stroke-width="6"/></g>'
           f'<g id="{pid}-strap" opacity="0">' + "".join(f'<path d="M{x - 60} -178 Q{x} -398 {x + 60} -178" stroke="{NAVY}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M{x - 60} -178 Q{x} -398 {x + 60} -178" stroke="{HOOK}" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in (-638, )) + '</g>'
           f'<g id="{pid}-drum"><circle cx="-214" cy="-236" r="38" fill="{HOOK}" stroke="#a86a08" stroke-width="9"/><path d="M-214 -268 V-204 M-246 -236 H-182" stroke="#a86a08" stroke-width="9" stroke-linecap="round"/></g></g></g>')
    side = (f'<path d="M-176 -92 V-330 Q-172 -432 -100 -440 H-20 V-92Z" fill="{c["d"]}" stroke="{ln}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M-148 -286 Q-144 -392 -94 -400 H-70 V-286Z" fill="#9fdcff" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/><path d="M-148 -236 h34" stroke="{CHROME[0]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-214 -70 A96 96 0 0 1 -26 -70Z" fill="{ln}"/>')
    wh = _wheel(f"{pid}-w0", -640, 72, "#fff") + _wheel(f"{pid}-w1", -120, 72, "#fff")
    return _wrap(pid, -770, 300, (chassis, ""), _wheel(f"{pid}-w0", -640, 72, "#fff") + bed + side + _wheel(f"{pid}-w1", -120, 72, "#fff") + tyres + face + _beacon(pid, 20, -452) + _horn(pid, 330, -200))


# ================================================================== people
def person(pid, skin, hair, top, legs, style, adult=False, cap=None):
    """A small person, front view. Adults are the same drawing with longer legs (the engine scales them)."""
    ln = "#5a3420"; L = 92 if adult else 62; y0 = -L                       # y0: the bottom of the shirt
    leg = "".join(f'<path d="M{s * 22} {y0 - 8} V-16" stroke="{ln}" stroke-width="42" stroke-linecap="round"/><path d="M{s * 22} {y0 - 8} V-16" stroke="{legs}" stroke-width="28" stroke-linecap="round"/><path d="M{s * 18} -8 h{s * 18}" stroke="{ln}" stroke-width="34" stroke-linecap="round"/><path d="M{s * 18} -8 h{s * 18}" stroke="#fff" stroke-width="20" stroke-linecap="round"/>' for s in (-1, 1))
    dy = y0 + 62
    arm = lambda s, n: (f'<g id="{pid}-a{n}"><path d="M{s * 44} -196 Q{s * 74} -166 {s * 78} -124" stroke="{ln}" stroke-width="38" fill="none" stroke-linecap="round"/><path d="M{s * 44} -196 Q{s * 74} -166 {s * 78} -124" stroke="{skin}" stroke-width="24" fill="none" stroke-linecap="round"/>'
                        f'<path d="M{s * 44} -196 Q{s * 60} -184 {s * 68} -166" stroke="{top}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="{s * 78}" cy="-118" r="18" fill="{skin}" stroke="{ln}" stroke-width="6"/></g>')
    body = f'<path d="M-50 -60 L-46 -196 Q-40 -214 0 -214 Q40 -214 46 -196 L50 -60 Q0 -46 -50 -60Z" fill="{top}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
    if adult: body += f'<path d="M-30 -60 V-150 H30 V-60Z" fill="{legs}" stroke="{ln}" stroke-width="6"/><path d="M-26 -150 L-32 -204 M26 -150 L32 -204" stroke="{legs}" stroke-width="13" stroke-linecap="round"/><circle cx="0" cy="-112" r="13" fill="{HOOK}"/>'
    else: body += '<path d="M0 -158 l9 18 l20 2 l-15 13 l5 20 l-19 -11 l-19 11 l5 -20 l-15 -13 l20 -2z" fill="#fff" opacity=".95"/>'
    back = {"puffs": f'<circle cx="-82" cy="-350" r="42" fill="{hair}" stroke="{ln}" stroke-width="7"/><circle cx="82" cy="-350" r="42" fill="{hair}" stroke="{ln}" stroke-width="7"/>',
            "tail": f'<path d="M50 -320 Q130 -300 104 -196 Q76 -226 48 -250Z" fill="{hair}" stroke="{ln}" stroke-width="7"/>', "short": ""}[style]
    hairtop = {"puffs": f'<path d="M-84 -290 Q-92 -384 0 -388 Q92 -384 84 -290 Q60 -340 0 -342 Q-60 -340 -84 -290Z" fill="{hair}"/>', "tail": f'<path d="M-86 -286 Q-96 -388 0 -390 Q96 -388 86 -286 Q66 -346 -10 -344 Q-66 -336 -86 -286Z" fill="{hair}"/>',
               "short": f'<path d="M-86 -292 Q-100 -392 10 -394 Q98 -390 86 -292 Q80 -330 52 -344 Q10 -322 -50 -346 Q-78 -330 -86 -292Z" fill="{hair}"/>'}[style]
    capx = f'<path d="M-90 -330 Q-88 -404 0 -404 Q88 -404 90 -330Z" fill="{cap}" stroke="{ln}" stroke-width="7"/><path d="M-96 -328 Q0 -352 96 -328" stroke="{ln}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M-94 -328 Q0 -352 94 -328" stroke="{cap}" stroke-width="9" fill="none" stroke-linecap="round"/>' if cap else ""
    head = (f'<circle cx="-86" cy="-284" r="17" fill="{skin}" stroke="{ln}" stroke-width="6"/><circle cx="86" cy="-284" r="17" fill="{skin}" stroke="{ln}" stroke-width="6"/><ellipse cx="0" cy="-292" rx="86" ry="82" fill="{skin}" stroke="{ln}" stroke-width="8"/>{hairtop}{capx}'
            + eye(f"{pid}-eyeL", -34, -286, 21, lid=skin) + eye(f"{pid}-eyeR", 34, -286, 21, lid=skin)
            + f'<ellipse cx="-56" cy="-252" rx="14" ry="9" fill="#ff8f9f" opacity=".7"/><ellipse cx="56" cy="-252" rx="14" ry="9" fill="#ff8f9f" opacity=".7"/>'
            f'<g id="{pid}-smile"><path d="M-22 -250 Q0 -228 22 -250" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/></g><g id="{pid}-frown" opacity="0"></g>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M-25 -254 Q0 -248 25 -254 Q22 -222 0 -222 Q-22 -222 -25 -254Z" fill="#6b1420" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/><ellipse cx="0" cy="-230" rx="12" ry="6" fill="#ff7f97"/></g>')
    roll = (f'<g id="{pid}-roll" opacity="0"><g id="{pid}-rollg"><circle cx="-24" cy="-140" r="21" fill="{skin}" stroke="{ln}" stroke-width="7"/><circle cx="24" cy="-140" r="21" fill="{skin}" stroke="{ln}" stroke-width="7"/></g></g>')
    return (f'<g id="{pid}"><ellipse cx="0" cy="4" rx="74" ry="12" fill="#000" opacity=".15"/><g id="{pid}-leg">{leg}</g><g id="{pid}-body"><g transform="translate(0 {dy})">{back}{body}{arm(-1, "l")}{arm(1, "r")}{head}{roll}</g></g></g>')


_veh = dict(neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 7), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
_per = dict(neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 3), eyes=["eyeL", "eyeR"], brows=[])
art2.RIGS.update({
    "bolt": dict(build=bolt, **_veh), "bolt_tow": dict(build=lambda p: bolt(p, True), **_veh), "dot": dict(build=lambda p: car(p, "dot"), **_veh), "minty": dict(build=lambda p: car(p, "minty"), **_veh), "rosie": dict(build=rosie, **_veh),
    "rosie_load": dict(build=lambda p: rosie(p, True), **dict(_veh, eyes=["eyeL", "eyeR", "ld-eyeL", "ld-eyeR"])),
    "kid_a": dict(build=lambda p: person(p, "#8d5a3a", "#2b1a14", "#ffb02e", "#3b6fd4", "puffs"), **_per),
    "kid_b": dict(build=lambda p: person(p, "#ffd2ad", "#a8522a", "#3aa9e0", "#4a5a78", "short"), **_per),
    "tess": dict(build=lambda p: person(p, "#e0a47a", "#4a2c1c", "#ffffff", "#2f6fc0", "tail", adult=True, cap=RED), **_per)})
_V = lambda fx, k, top: {"head": (fx, -330 * k), "mouth": (fx, -190 * k), "eye": (fx, -338 * k), "body": (fx - 180 * k, -220 * k), "top": (fx, -500 * k), "feet": (0, 0)}
kit.PT.update({"bolt_tow": dict(_V(112, 1, 0), all=(-90, -270), back=(-430, -260), lift=(-600, -60)), "bolt": dict(_V(112, 1, 0), all=(-90, -270), back=(-430, -260), lift=(-600, -60)), "dot": dict(_V(84, .66, 0), all=(-40, -160)), "minty": dict(_V(84, .66, 0), all=(-40, -160)),
               "rosie": dict(_V(112, 1, 0), all=(-240, -270), bed=(-490, -170), drum=(-214, -236)), "rosie_load": dict(_V(112, 1, 0), all=(-240, -270), bed=(-490, -170), drum=(-214, -236)),
               **{k: {"head": (0, -285), "body": (0, -150), "top": (0, -390), "feet": (0, 0), "all": (0, -190)} for k in ("kid_a", "kid_b")}, "tess": {"head": (0, -315), "body": (0, -180), "top": (0, -420), "feet": (0, 0), "all": (0, -210)}})
kit.BOX.update({"bolt": (-515, 330, -530), "bolt_tow": (-720, 330, -530), "dot": (-340, 210, -310), "minty": (-340, 210, -310), "rosie": (-800, 330, -530), "rosie_load": (-800, 330, -560), "kid_a": (-130, 130, -400), "kid_b": (-110, 110, -400), "tess": (-110, 130, -440)})


# ================================================================== places
def _sky(p, a=SKY[0], b=SKY[1], h=1000):
    return f'<defs><linearGradient id="{p}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect x="-900" y="-900" width="3720" height="{900 + h}" fill="url(#{p}sk)"/>'


def _cloud(pid, x, y, s=1, op=1): return f'<g id="{pid}" opacity="{op}"><g transform="translate({x} {y}) scale({s})" fill="#fff"><ellipse cx="0" cy="0" rx="120" ry="40"/><circle cx="-48" cy="-24" r="44"/><circle cx="22" cy="-38" r="56"/><circle cx="76" cy="-14" r="36"/></g></g>'
def _sun(x, y, r=84): return f'<circle cx="{x}" cy="{y}" r="{r * 1.6:.0f}" fill="#fff3b0" opacity=".4"/><circle cx="{x}" cy="{y}" r="{r}" fill="{SUN}"/>'


def _tree(x, y, s=1, c=("#58bd5e", "#3f9f4b", "#86d77f")):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-15 0 L-10 -130 H10 L15 0Z" fill="#9a6337"/><circle cx="-52" cy="-160" r="62" fill="{c[1]}"/><circle cx="52" cy="-164" r="64" fill="{c[1]}"/><circle cx="0" cy="-212" r="80" fill="{c[0]}"/>'
            f'<circle cx="-8" cy="-150" r="60" fill="{c[0]}"/><circle cx="-28" cy="-238" r="30" fill="{c[2]}"/><circle cx="40" cy="-190" r="17" fill="{c[2]}"/></g>')


def _bush(x, y, s=1, c="#4fb259"): return f'<g transform="translate({x} {y}) scale({s})"><circle cx="-46" cy="-26" r="38" fill="{c}"/><circle cx="44" cy="-26" r="38" fill="{c}"/><circle cx="0" cy="-46" r="50" fill="{c}"/><rect x="-82" y="-28" width="164" height="30" rx="14" fill="{c}"/><circle cx="-16" cy="-64" r="16" fill="#8fdc86"/></g>'


def _win(x, y, w, h, g="#c8f0ff", fr="#fff"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{g}" stroke="{fr}" stroke-width="10"/><path d="M{x + w * .18:.0f} {y + h * .8:.0f} L{x + w * .5:.0f} {y + h * .16:.0f}" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".6"/>'


def _shop(x, w, h, wall, dark, kind, lit=False, base=806):
    """A shop front standing on y = base: awning, a big window with what it sells, a door, upper windows, a picture sign."""
    y = base - h; g = "#ffe48a" if lit else "#c8f0ff"; n = max(4, int(w / 52)); aw = w / n
    awn = "".join(f'<path d="M{x + k * aw:.1f} {base - 236} h{aw:.1f} v44 a{aw / 2:.1f} 20 0 0 1 {-aw:.1f} 0z" fill="{"#fff" if k % 2 else dark}"/>' for k in range(n))
    up = "".join(_win(x + w * f - 34, y + 74, 68, 84, g) for f in ((.25, .75) if w < 330 else (.18, .5, .82))) if h > 430 else ""
    ware = {"cake": '<g transform="translate(0 0)"><path d="M-34 0 L-26 34 H26 L34 0Z" fill="#c98a4b"/><circle cx="-18" cy="-8" r="22" fill="#ff9ec4"/><circle cx="18" cy="-8" r="22" fill="#ff9ec4"/><circle cx="0" cy="-26" r="24" fill="#ffc2da"/><circle cx="0" cy="-52" r="9" fill="#e8402f"/></g>',
            "ice": '<path d="M-22 -4 L0 50 L22 -4Z" fill="#e0a050"/><circle cx="0" cy="-20" r="28" fill="#fff3d0"/><circle cx="-4" cy="-48" r="20" fill="#ff9ec4"/>',
            "book": '<rect x="-36" y="-36" width="18" height="70" rx="3" fill="#e8402f"/><rect x="-14" y="-26" width="16" height="60" rx="3" fill="#3561d9"/><rect x="6" y="-40" width="20" height="74" rx="3" fill="#ffc928"/>',
            "flower": "".join(f'<g transform="translate({a} {b})"><path d="M0 0 V34" stroke="#2f8a4a" stroke-width="6"/><circle r="15" fill="{q}"/><circle r="6" fill="#ffd23f"/></g>' for a, b, q in ((-28, -6, "#ff7aa2"), (0, -22, "#fff"), (28, -4, "#b58cff")))}[kind]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{wall}"/><rect x="{x - 12}" y="{y - 14}" width="{w + 24}" height="34" rx="12" fill="{dark}"/><rect x="{x}" y="{base - 30}" width="{w}" height="30" fill="{dark}" opacity=".5"/>{up}'
            f'<rect x="{x + w * .07:.0f}" y="{base - 190}" width="{w * .54:.0f}" height="142" rx="10" fill="{g}" stroke="#fff" stroke-width="10"/><g transform="translate({x + w * .34:.0f} {base - 100}) scale(1.05)">{ware}</g>'
            f'<rect x="{x + w * .69:.0f}" y="{base - 180}" width="{w * .23:.0f}" height="180" rx="12" fill="{dark}"/><rect x="{x + w * .725:.0f}" y="{base - 160}" width="{w * .16:.0f}" height="78" rx="8" fill="{g}"/><circle cx="{x + w * .88:.0f}" cy="{base - 66}" r="7" fill="{SUN}"/>{awn}'
            f'<circle cx="{x + w / 2:.0f}" cy="{base - 276}" r="0" fill="#fff"/>')


def _road(top=806, kerb="#e9dfc9", pave="#f6ecd6", road="#68758c", dash="#fff3c4", grass=None):
    """The pavement, the kerb and the road (the near layer). Vehicles stand at y 900 to 980."""
    return (f'<rect x="-900" y="{top}" width="3720" height="60" fill="{pave}"/>' + "".join(f'<path d="M{x} {top} l-16 60" stroke="{kerb}" stroke-width="5"/>' for x in range(-880, 2800, 120))
            + f'<rect x="-900" y="{top + 56}" width="3720" height="18" fill="#b9b2a4"/><rect x="-900" y="{top + 72}" width="3720" height="1300" fill="{road}"/><rect x="-900" y="{top + 72}" width="3720" height="12" fill="#000" opacity=".12"/>'
            + "".join(f'<rect x="{x}" y="{top + 196}" width="120" height="14" rx="7" fill="{dash}"/>' for x in range(-880, 2800, 220)) + f'<rect x="-900" y="{top + 330}" width="3720" height="900" fill="#5c687e"/>')


def _lamp(x, y=806, lit=False): return (f'<circle cx="{x}" cy="{y - 330}" r="90" fill="#ffe48a" opacity=".3"/>' if lit else "") + f'<rect x="{x - 7}" y="{y - 300}" width="14" height="300" rx="6" fill="{NAVY}"/><rect x="{x - 20}" y="{y - 16}" width="40" height="18" rx="6" fill="{NAVY}"/><path d="M{x - 26} {y - 360} h52 l-10 60 h-32z" fill="{"#fff0a8" if lit else "#fff"}" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>'


def _bunting(x0, y0, x1, y1, dip=70, n=11):
    o = f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {max(y0, y1) + dip} {x1} {y1}" stroke="#fff" stroke-width="5" fill="none"/>'
    for k in range(n):
        t = (k + .5) / n; x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * (x0 + x1) / 2 + t * t * x1; y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * (max(y0, y1) + dip) + t * t * y1
        o += f'<path d="M{x - 19:.0f} {y:.0f} h38 l-19 40z" fill="{("#e8402f", "#ffc928", "#4fc98a", "#3561d9", "#ff86b3")[k % 5]}"/>'
    return o


def _hills(y, c, seed=0): return f'<path d="M-900 {y + 40} C-500 {y - 110 + seed} -100 {y - 60} 300 {y} S1000 {y - 130 - seed} 1500 {y - 20} S2300 {y - 120} 2820 {y} V1100 H-900Z" fill="{c}"/>'


def _town(p, eve):
    far = ((_sky(p, "#3b3f8f", "#ff9f7a") + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c8"/>' for x, y, r in ((120, 60, 5), (420, 130, 4), (700, 40, 6), (1010, 110, 4), (1260, 50, 5), (1560, 140, 4), (1800, 70, 6), (-200, 90, 5), (-420, 30, 4), (2120, 110, 5), (300, -80, 5), (1420, -60, 5)))
            + '<path d="M1650 96 A74 74 0 1 0 1734 190 A62 62 0 0 1 1650 96Z" fill="#fff3c4"/>') if eve else (_sky(p) + _sun(1660, 130)))
    far += _cloud(f"{p}c1", 360, 150, 1, .5 if eve else 1) + _cloud(f"{p}c2", 1200, 90, .8, .5 if eve else .95) + _hills(640, "#7a7fb0" if eve else "#a5dd9a") + _hills(720, "#5f7f9a" if eve else "#7ecb7c", 30)
    d = (lambda a, b: b if eve else a)
    mid = (_shop(-620, 320, 470, d("#b9a2f0", "#8a78c4"), d("#7f63cf", "#5a489c"), "book", eve) + _shop(-280, 360, 400, d("#ffd58a", "#d69a72"), d("#f0913a", "#a85c40"), "flower", eve)
           + _shop(110, 330, 520, d("#f7b6d2", "#c07ba6"), d("#df6a9f", "#8d4580"), "cake", eve)
           + f'<g><rect x="480" y="356" width="520" height="450" rx="14" fill="{d("#ef6a58", "#b04a5a")}"/><path d="M452 372 L740 232 L1028 372Z" fill="{d("#c02c20", "#7f2a40")}"/><circle cx="740" cy="320" r="36" fill="#fff"/><path d="M740 320 V296 M740 320 h17" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>'
           + "".join(f'<rect x="{x}" y="560" width="204" height="246" rx="14" fill="{d("#f4f8fc", "#d9c8d4")}"/>' + "".join(f'<rect x="{x + 16 + q * 60}" y="580" width="48" height="44" rx="7" fill="{d("#9fdcff", "#ffe48a")}"/>' for q in range(3)) + "".join(f'<path d="M{x + 10} {yy} h184" stroke="#c4d0dc" stroke-width="6"/>' for yy in (650, 700, 750)) for x in (516, 760))
           + _win(540, 420, 80, 84, d("#c8f0ff", "#ffe48a")) + _win(700, 420, 80, 84, d("#c8f0ff", "#ffe48a")) + _win(860, 420, 80, 84, d("#c8f0ff", "#ffe48a")) + '</g>'
           + _shop(1040, 350, 430, d("#ffe27a", "#d3a56c"), d("#eba91b", "#9c6a3a"), "ice", eve) + _shop(1430, 330, 500, d("#8fd6ee", "#6b87b8"), d("#3f9fc8", "#3f5a92"), "flower", eve) + _shop(1800, 360, 410, d("#a8e0a0", "#739a86"), d("#4fa75c", "#3f6a5a"), "cake", eve) + _shop(2200, 320, 480, d("#f7b6d2", "#c07ba6"), d("#df6a9f", "#8d4580"), "book", eve)
           + _bunting(-200, 300, 480, 250) + _bunting(1000, 250, 1780, 300))
    tc = ("#3f8a62", "#2f6f52", "#62a97c") if eve else ("#58bd5e", "#3f9f4b", "#86d77f")
    near = _tree(86, 812, .8, tc) + _tree(1412, 812, .84, tc) + _tree(-300, 812, .8, tc) + _tree(2180, 812, .8, tc) + _lamp(462, lit=eve) + _lamp(1020, lit=eve) + _lamp(1786, lit=eve) + _lamp(-640, lit=eve) + (_road(kerb="#b9a8ae", pave="#cdbcc0", road="#4c5478", dash="#ffe9a8") if eve else _road())
    return far, mid, near


def bg_town(p): return _town(p, False)
def bg_eve(p): return _town(p, True)


def _house(x, w, h, wall, roof, door, base=790):
    y = base - h
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{wall}"/><rect x="{x + w * .7:.0f}" y="{y - 130}" width="42" height="100" rx="5" fill="#b8694a"/><path d="M{x - 30} {y + 14} L{x + w / 2} {y - 150} L{x + w + 30} {y + 14}Z" fill="{roof}"/><circle cx="{x + w / 2}" cy="{y - 48}" r="28" fill="#c8f0ff" stroke="#fff" stroke-width="9"/>'
            f'{_win(x + w * .1, y + 50, w * .26, 84)}{_win(x + w * .64, y + 50, w * .26, 84)}<path d="M{x + w * .07:.0f} {y + 146} h{w * .32:.0f} M{x + w * .61:.0f} {y + 146} h{w * .32:.0f}" stroke="{roof}" stroke-width="18" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x + w * f:.0f}" cy="{y + 134}" r="10" fill="{c}"/>' for f, c in ((.13, "#ff7aa2"), (.22, "#fff"), (.31, "#ff7aa2"), (.67, "#ffc928"), (.76, "#ff7aa2"), (.85, "#ffc928")))
            + f'<path d="M{x + w / 2 - 38} {base} v-112 q0 -38 38 -38 q38 0 38 38 v112z" fill="{door}"/><circle cx="{x + w / 2 + 20}" cy="{base - 54}" r="7" fill="{SUN}"/>')


def bg_street(p):
    """The street of small houses, with gardens and white fences."""
    far = _sky(p) + _sun(240, 150) + _cloud(f"{p}c1", 820, 120, 1.05) + _cloud(f"{p}c2", 1560, 190, .8) + _hills(600, "#a5dd9a", 20) + _hills(690, "#86d080")
    mid = ('<path d="M-900 740 C0 700 1400 730 2820 712 V900 H-900Z" fill="#74c86f"/>' + _house(-560, 340, 290, "#ffe9b8", "#e8704a", "#3f9fc8") + _tree(-90, 790, 1.0) + _house(60, 350, 300, "#bfe6ff", "#3f7fc8", "#e8402f") + _tree(540, 790, 1.1)
           + _house(690, 340, 280, "#ffd3df", "#c9578a", "#ffc928") + _house(1180, 360, 310, "#d9f2c4", "#4fa75c", "#8a63cf") + _tree(1660, 790, 1.08) + _house(1800, 340, 290, "#ffe2c4", "#d98a3a", "#3aa856") + _tree(2270, 790, 1.0))
    fence = "".join(f'<path d="M{x} 812 v-72 l15 -16 l15 16 v72z" fill="#fff" stroke="#d3dde6" stroke-width="4"/>' for x in range(-880, 2800, 44) if not any(a - 20 < x < a + 80 for a in (-420, 200, 826, 1326, 1936)))
    return far, mid, fence + _bush(-250, 812, .8) + _bush(466, 812, .9) + _bush(1100, 812, .85) + _bush(1610, 812, .8) + _road()


def bg_sea(p):
    """The seaside road: the sea with sail boats and a lighthouse, sand, a white railing."""
    far = (_sky(p, "#5cc3fb", "#d9f5ff") + _sun(420, 150, 90) + _cloud(f"{p}c1", 980, 130, 1.1) + _cloud(f"{p}c2", 1640, 80, .8)
           + '<rect x="-900" y="480" width="3720" height="400" fill="#37a6e0"/><rect x="-900" y="480" width="3720" height="36" fill="#67c3ee"/>' + "".join(f'<path d="M{x} {y} q22 -14 44 0 q22 14 44 0" stroke="#a9e2fa" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((-700, 560), (-320, 610), (40, 560), (330, 620), (640, 566), (930, 628), (1230, 570), (1500, 622), (1800, 566), (2120, 612), (2420, 570)))
           + "".join(f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 H60 L40 30 H-40Z" fill="{c}"/><path d="M-4 -8 V-130 L-56 -14Z" fill="#fff"/><path d="M6 -8 V-110 L50 -14Z" fill="{c2}"/></g>' for x, y, s, c, c2 in ((180, 540, .9, "#e8402f", "#ffc928"), (1180, 520, .7, "#3561d9", "#ff86b3"), (-300, 530, .7, "#3aa856", "#fff3c4"))))
    mid = ('<path d="M1420 640 C1560 560 1900 540 2820 570 V900 H1360Z" fill="#7ecb7c"/><path d="M1740 590 L1764 260 H1846 L1870 590Z" fill="#fff"/><path d="M1749 470 L1755 380 H1855 L1861 470Z" fill="#e8402f"/><rect x="1752" y="212" width="106" height="54" rx="8" fill="#ffe48a"/><path d="M1742 216 L1805 160 L1868 216Z" fill="#e8402f"/><rect x="1786" y="530" width="38" height="60" rx="14" fill="#3f7fc8"/>'
           '<path d="M-900 720 C-200 660 700 700 1500 680 S2300 690 2820 670 V900 H-900Z" fill="#ffe3a3"/><path d="M-900 720 C-200 660 700 700 1500 680 S2300 690 2820 670" stroke="#fff" stroke-width="12" fill="none" opacity=".9"/>'
           + "".join(f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-170" stroke="#fff" stroke-width="10"/><path d="M-110 -110 Q-90 -200 0 -200 Q90 -200 110 -110Z" fill="{a}"/><path d="M-40 -110 Q-36 -190 0 -200 Q36 -190 40 -110Z" fill="#fff"/></g>' for x, y, s, a in ((-120, 770, .8, "#e8402f"), (690, 770, .8, "#ff86b3"), (1340, 768, .76, "#3aa9e0")))
           + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#e6bf74"/>' for x, y in ((60, 750), (260, 764), (460, 740), (900, 756), (1120, 744), (1560, 750))))
    rail = ('<rect x="-900" y="724" width="3720" height="14" rx="6" fill="#fff"/><rect x="-900" y="766" width="3720" height="12" rx="6" fill="#fff"/>' + "".join(f'<rect x="{x}" y="712" width="18" height="100" rx="7" fill="#fff" stroke="#cfdbe6" stroke-width="3"/>' for x in range(-880, 2800, 130)))
    return far, mid, rail + _road()


def bg_shop(p):
    """Tess's repair shop: a big open door with the lift and the tool wall inside, a wrench sign, tyres, a petrol-blue front."""
    far = _sky(p) + _sun(1720, 140) + _cloud(f"{p}c1", 300, 110, .95) + _cloud(f"{p}c2", 1340, 70, .75) + _hills(620, "#a5dd9a") + _hills(710, "#7ecb7c", 24)
    mid = (_tree(-420, 806, 1.1) + _tree(-180, 806, .9) + _tree(1850, 806, 1.15) + _tree(2140, 806, .95)
           + f'<rect x="120" y="250" width="1480" height="556" rx="18" fill="#3f9fc8"/><rect x="96" y="226" width="1528" height="52" rx="16" fill="#2b6f9c"/><rect x="120" y="770" width="1480" height="36" fill="#2b6f9c" opacity=".6"/>'
           + f'<rect x="250" y="386" width="760" height="420" rx="16" fill="#fff"/><rect x="274" y="410" width="712" height="396" rx="8" fill="#2d4a66"/><rect x="274" y="410" width="712" height="46" fill="#dbe6ef"/><path d="M274 433 h712" stroke="#b3c5d4" stroke-width="6"/>'
           + '<rect x="330" y="492" width="260" height="150" rx="10" fill="#5b7d9c"/><path d="M370 520 v80" stroke="#ffc928" stroke-width="15" stroke-linecap="round"/><circle cx="370" cy="520" r="18" fill="none" stroke="#ffc928" stroke-width="11"/><path d="M430 516 v92" stroke="#dfe8f1" stroke-width="13" stroke-linecap="round"/><path d="M412 516 h36" stroke="#dfe8f1" stroke-width="22" stroke-linecap="round"/><path d="M490 516 v60" stroke="#ff86b3" stroke-width="18" stroke-linecap="round"/><path d="M490 576 v34" stroke="#dfe8f1" stroke-width="9"/><circle cx="548" cy="560" r="28" fill="none" stroke="#4fc98a" stroke-width="13"/>'
           + '<rect x="700" y="690" width="230" height="116" rx="10" fill="#e8402f"/>' + "".join(f'<rect x="716" y="{y}" width="198" height="24" rx="6" fill="#ff7a66"/><rect x="790" y="{y + 8}" width="50" height="8" rx="4" fill="#fff"/>' for y in (704, 738, 772))
           + '<path d="M850 410 V500" stroke="#ffe48a" stroke-width="6"/><path d="M812 530 L830 496 H870 L888 530Z" fill="#ffc928"/><ellipse cx="850" cy="532" rx="38" ry="10" fill="#fff6c8"/>'
           + _win(1110, 420, 190, 150) + _win(1350, 420, 190, 150) + '<rect x="1196" y="610" width="150" height="196" rx="12" fill="#ffc928"/><rect x="1222" y="636" width="98" height="72" rx="8" fill="#c8f0ff"/><circle cx="1324" cy="730" r="9" fill="#173a63"/>'
           + f'<g transform="translate(620 300)"><rect x="-210" y="-66" width="420" height="120" rx="26" fill="#ffc928" stroke="#fff" stroke-width="12"/><g transform="rotate(-24) scale(.72)"><rect x="-90" y="-13" width="180" height="26" rx="12" fill="{NAVY}"/><circle cx="-96" cy="0" r="34" fill="{NAVY}"/><path d="M-140 -15 h40 v30 h-40z" fill="#ffc928"/><circle cx="96" cy="0" r="34" fill="{NAVY}"/><path d="M140 -15 h-40 v30 h40z" fill="#ffc928"/></g>'
           f'<circle cx="-158" cy="-6" r="28" fill="{TYRE}"/><circle cx="-158" cy="-6" r="13" fill="#fff"/><circle cx="158" cy="-6" r="28" fill="{TYRE}"/><circle cx="158" cy="-6" r="13" fill="#fff"/></g>')
    ty = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="58" ry="24" fill="{TYRE}" stroke="{TYRE_L}" stroke-width="5"/><ellipse cx="{x}" cy="{y - 6}" rx="24" ry="9" fill="#7288a0"/>'
    return far, mid, ty(1490, 800) + ty(1490, 764) + ty(1490, 728) + _bush(170, 812, .7) + _road()


def bg_park(p):
    """The park beside the road: lawn, a pond, swings and a slide far back, a low hedge; the pavement where children stand is wide."""
    far = _sky(p) + _sun(1500, 150) + _cloud(f"{p}c1", 480, 130, 1.1) + _cloud(f"{p}c2", 1900, 120, .8) + _hills(560, "#b4e4a6", 24) + _hills(640, "#93d68b")
    mid = ('<path d="M-900 680 C0 640 1400 670 2820 650 V900 H-900Z" fill="#74c86f"/>' + _tree(-320, 740, 1.15) + _tree(40, 730, 1.0) + _tree(1790, 740, 1.15) + _tree(2130, 730, 1.0)
           + '<g stroke-linecap="round" fill="none"><path d="M330 730 L390 500 L450 730 M690 730 L750 500 L810 730 M390 500 H750" stroke="#e8402f" stroke-width="16"/><path d="M480 500 V660 M540 500 V660 M610 500 V660 M670 500 V660" stroke="#7288a0" stroke-width="6"/><path d="M474 662 H546 M604 662 H676" stroke="#ffc928" stroke-width="16"/></g>'
           + '<path d="M1180 520 Q1240 700 1400 716" stroke="#3aa9e0" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M1180 520 Q1240 700 1400 716" stroke="#8fd6ee" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M1116 740 V500 M1170 740 V500 M1116 560 H1170 M1116 620 H1170 M1116 680 H1170" stroke="#ffc928" stroke-width="13" stroke-linecap="round"/><path d="M1090 490 L1144 430 L1204 490Z" fill="#e8402f"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x}" cy="{y}" r="4" fill="#ffd23f"/>' for x, y, c in ((120, 760, "#fff"), (230, 744, "#ff7aa2"), (900, 750, "#fff"), (980, 764, "#b58cff"), (1480, 752, "#ff7aa2"), (1600, 764, "#fff"), (-120, 760, "#b58cff"), (860, 720, "#ff7aa2"))))
    hedge = "".join(f'<circle cx="{x}" cy="788" r="40" fill="#3f9f4b"/>' for x in range(-880, 2800, 62)) + "".join(f'<circle cx="{x + 20}" cy="770" r="12" fill="#62bd68"/>' for x in range(-880, 2800, 124))
    return far, mid, hedge + _road(top=800)


art.BG.update({"tt_town": bg_town, "tt_eve": bg_eve, "tt_street": bg_street, "tt_sea": bg_sea, "tt_shop": bg_shop, "tt_park": bg_park})
art.PLACE.update({"tt_town": "the town square", "tt_eve": "the town in the evening", "tt_street": "the street of small houses", "tt_sea": "the seaside road", "tt_shop": "the repair shop", "tt_park": "the park"})


# ================================================================== props
def name_card(pid):
    """The channel's name card: a road sign with TINY TRUCK TOWN."""
    return (f'<g id="{pid}"><rect x="-300" y="-118" width="600" height="236" rx="52" fill="#fff"/><rect x="-284" y="-102" width="568" height="204" rx="40" fill="{RED}"/><rect x="-268" y="-86" width="536" height="172" rx="30" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="26 16"/>'
            f'<g font-family="Baloo, sans-serif" font-weight="800" text-anchor="middle"><text x="0" y="-2" font-size="88" fill="#fff">TINY TRUCK</text><text x="0" y="74" font-size="80" fill="{HOOK}">TOWN</text></g>'
            + "".join(f'<g transform="translate({x} 46)"><circle r="23" fill="{TYRE}"/><circle r="10" fill="#fff"/></g>' for x in (-190, 190)) + '</g>')


def cable(x0, y0, x1, y1): return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{TYRE_L}" stroke-width="9" stroke-linecap="round"/>'


def notes(pid, c=NAVY):
    return f'<g id="{pid}" fill="{c}" stroke="#fff" stroke-width="6" paint-order="stroke"><path d="M0 0 a20 15 0 1 1 -14 -14 V-92 L66 -108 V-16 a20 15 0 1 1 -14 -14 V-80 L0 -70Z"/></g>'
