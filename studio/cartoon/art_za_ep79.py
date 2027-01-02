"""Pictures for za_ep79 "Who Is Building a Wall Across the Stream?" (Night forest week, Jan 1 2027). New rigs, places and props only: no character, place or
older prop is drawn differently (Hazel is art2's "hedgehog", the night-wood helpers come from art_za_ep17).

The beaver is drawn from what was read on Jan 1 2027 (quotes in episodes/za_ep79.py): brown fur, big orange front teeth, a large flat scaly tail,
webbed hind feet, front paws that carry mud, sticks carried in the teeth. Eyes, smile and proportions are cartoon choices.

Rigs (registered into art2.RIGS, all face right):
  beaver        on land, feet on y 0; about 560 wide with the tail, 320 tall. Parts: -neck (head), -jaw, -eye, -brow, -tail, legs -fl -fl2 -bl -bl2,
                -stk (the stick in its teeth, hidden: show it with opacity), -mud (a mud ball in the front paws, hidden)
  beaver_swim   at the surface, y 0 is the water line: head and back above it; -stk as above
  beaver_under  the whole beaver stretched out under the water, its middle at (0, 0)
Places (characters stand at y 700 in the dam places: the banks and the top of the dam; at y 945 elsewhere):
  "dam_night" "dam_day" "dam_dawn"     the dam seen from downstream: banks left and right, the wall of sticks between them, the pond behind it
  "pond_night" "pond_day" "pond_dawn"  the pond from the near bank: the stepping stones under the water, the lodge, Hazel's crunchy leaf pile on the far side
  "stumpwood"   the sunny wood with chewed tree stumps
  "lodgecut"    a cut through the pond and the lodge at night: water line y 560, the dry room's floor at y 545, the doorway under the water at the left
Props: trickle, splash, stick, mud, leaf, stump, ducks, heron, fish, twigwall (Milo's wall and a ladybug), vee (ripples), loose (a stick standing in the wall)
"""
import math, random
import art, art2, kit
from art import INK, eye
from art2 import _brow, _mouth, _ol
import art_za_ep17 as A17

FUR, FUR_D, FUR_L, LINE = "#9a6238", "#7a4a28", "#c08a58", "#3d2415"
TAIL, TAIL_L = "#5f4a44", "#7d6660"
PAW = "#54382a"
TOOTH = "#ff9a2e"
ST = ("#a8713f", "#8d5a30", "#c08a52", "#9a6a3c", "#b47c48")


# ------------------------------------------------------------------ the beaver
def _stick(x0, y0, x1, y1, w=20, col=ST[0], leaf=False):
    s = (f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{LINE}" stroke-width="{w + 10}" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
         f'<circle cx="{x1}" cy="{y1}" r="{w * .44:.0f}" fill="#f0cf9a"/><circle cx="{x0}" cy="{y0}" r="{w * .44:.0f}" fill="#f0cf9a"/>')
    if leaf:
        mx, my = x0 * .25 + x1 * .75, y0 * .25 + y1 * .75
        s += f'<path d="M{mx} {my} q10 -46 50 -58 q4 44 -50 58Z" fill="#6cc463" stroke="#2f7a3c" stroke-width="6" stroke-linejoin="round"/>'
    return s


def _head(p, stick=True):
    sil = '<path d="M98 -222 C100 -306 204 -336 262 -276 C300 -262 326 -232 318 -196 C312 -160 262 -146 214 -142 C140 -138 98 -160 98 -222Z"/>'
    ear = f'<g id="{p}-ear"><circle cx="128" cy="-300" r="29" fill="{FUR}" stroke="{LINE}" stroke-width="9"/><circle cx="130" cy="-297" r="14" fill="#f0b9a0"/></g>'
    muzzle = f'<path d="M232 -232 C262 -262 322 -238 316 -196 C310 -162 262 -152 226 -158 C206 -180 212 -212 232 -232Z" fill="{FUR_L}"/>'
    jaw = f'<g id="{p}-jaw" opacity="0"><path d="M214 -158 q42 20 76 2 q-4 36 -38 38 q-32 0 -38 -40Z" fill="#c9667d" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/></g>'
    stk = f'<g id="{p}-stk" opacity="0">{_stick(150, -96, 452, -168, 24, ST[2], True)}</g>' if stick else ""
    teeth = (f'<g id="{p}-teeth"><rect x="252" y="-170" width="23" height="44" rx="6" fill="{TOOTH}" stroke="{LINE}" stroke-width="6"/><rect x="275" y="-172" width="23" height="44" rx="6" fill="{TOOTH}" stroke="{LINE}" stroke-width="6"/>'
             f'<path d="M258 -160 v16 M282 -162 v16" stroke="#ffd08a" stroke-width="5" stroke-linecap="round"/></g>')
    lip = f'<path d="M222 -160 C240 -148 268 -152 284 -160 C300 -164 312 -172 314 -186 C300 -196 240 -196 222 -160Z" fill="{FUR_L}"/><path d="M220 -164 C244 -146 290 -152 312 -178" stroke="{LINE}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    nose = '<ellipse cx="304" cy="-228" rx="26" ry="20" fill="#2a1c16"/><ellipse cx="298" cy="-235" rx="8" ry="5" fill="#fff" opacity=".7"/>'
    return (f'<g id="{p}-neck">{ear}{_ol(sil, LINE, 9)}<g fill="{FUR}">{sil}</g><path d="M104 -200 C110 -160 160 -142 214 -142 C170 -168 130 -170 104 -200Z" fill="{FUR_D}" opacity=".6"/>{muzzle}{jaw}{stk}{teeth}{lip}{nose}'
            + eye(f"{p}-eye", 204, -244, 29, lid=FUR) + _brow(p, 204, -290, 50, LINE, 8)
            + f'<path id="{p}-smile" d="M218 -166 q-12 -4 -14 -18" stroke="{LINE}" stroke-width="7" fill="none" stroke-linecap="round"/><path id="{p}-frown" opacity="0" d="M218 -164 q-10 2 -16 12" stroke="{LINE}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + '<ellipse cx="178" cy="-196" rx="19" ry="12" fill="#ff8f8f" opacity=".6"/>'
            + f'<path d="M262 -200 l-34 -6 M262 -190 l-32 8" stroke="{FUR_D}" stroke-width="4" stroke-linecap="round"/></g>')


def _tail(p):
    d = "M-150 -58 C-210 -96 -330 -104 -392 -66 C-420 -48 -414 -16 -384 -6 C-320 12 -210 2 -150 -20Z"
    hatch = "".join(f'<path d="M{x} -84 l44 66 M{x + 44} -84 l-44 66" stroke="{TAIL_L}" stroke-width="5" stroke-linecap="round" opacity=".8"/>' for x in range(-366, -190, 46))
    return f'<g id="{p}-tail"><path d="{d}" fill="{TAIL}" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>{hatch}<path d="M-388 -58 C-330 -90 -240 -88 -170 -62" stroke="#a08a82" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/></g>'


def beaver(p):
    def arm(x, name, far=False, mud=False):
        c = FUR_D if far else FUR
        m = (f'<g id="{p}-mud" opacity="0"><path d="M{x - 30} 6 C{x - 34} -30 {x} -44 {x + 24} -40 C{x + 66} -40 {x + 84} -6 {x + 70} 20 C{x + 40} 42 {x - 20} 38 {x - 30} 6Z" fill="#a06f4c" stroke="{LINE}" stroke-width="8"/>'
             f'<path d="M{x} -14 q20 -16 40 -8" stroke="#c99a72" stroke-width="8" fill="none" stroke-linecap="round"/></g>') if mud else ""
        return (f'<g id="{p}-{name}"><path d="M{x - 30} -140 C{x - 34} -80 {x - 26} -40 {x - 20} -16 L{x + 26} -16 C{x + 30} -60 {x + 34} -100 {x + 30} -140 C{x + 24} -172 {x - 24} -172 {x - 30} -140Z" fill="{c}" stroke="{LINE}" stroke-width="9" stroke-linejoin="round"/>'
                f'<path d="M{x - 26} -24 C{x - 30} 2 {x + 50} 6 {x + 50} -8 C{x + 48} -26 {x + 20} -32 {x - 26} -24Z" fill="{PAW}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path d="M{x + 16} -14 l10 12 M{x + 30} -15 l8 12" stroke="{FUR_L}" stroke-width="4" stroke-linecap="round"/>{m}</g>')

    def hind(x, name, far=False):
        c = FUR_D if far else FUR
        return (f'<g id="{p}-{name}"><ellipse cx="{x}" cy="-74" rx="72" ry="66" fill="{c}" stroke="{LINE}" stroke-width="9"/>'
                f'<path d="M{x - 46} -22 C{x - 40} -44 {x + 40} -42 {x + 96} -20 C{x + 112} -8 {x + 104} 4 {x + 90} 4 L{x - 40} 4 C{x - 58} 4 {x - 58} -12 {x - 46} -22Z" fill="{PAW}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path d="M{x + 40} -22 l28 20 M{x + 10} -26 l20 24" stroke="#8a6a58" stroke-width="5" stroke-linecap="round"/></g>')
    bd = "M-196 -60 C-232 -190 -170 -300 -40 -304 C60 -306 140 -262 158 -180 C168 -110 146 -44 100 -26 L-140 -22 C-176 -24 -190 -40 -196 -60Z"
    body = (_ol(f'<path d="{bd}"/>', LINE, 9) + f'<path d="{bd}" fill="{FUR}"/><path d="M-190 -76 C-150 -30 20 -20 130 -60 C120 -36 110 -28 96 -26 L-140 -22 C-172 -24 -186 -46 -190 -76Z" fill="{FUR_D}" opacity=".6"/>'
            f'<path d="M20 -60 C60 -130 130 -150 156 -170 C166 -110 146 -44 100 -26 L40 -24Z" fill="{FUR_L}" opacity=".75"/>'
            f'<path d="M-130 -246 q40 -34 90 -34 M-160 -190 q-6 30 0 54 M-90 -210 q14 -16 32 -16 M-20 -240 q16 -12 34 -8 M-110 -150 q14 -14 30 -12" stroke="{FUR_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>')
    sh = '<ellipse cx="-40" cy="4" rx="260" ry="16" fill="#000" opacity=".14"/>'
    return f'<g id="{p}">{sh}{_tail(p)}{hind(-60, "bl2", True)}{arm(118, "fl2", True)}{body}{hind(-110, "bl")}{_head(p)}{arm(76, "fl", mud=True)}</g>'


def _back(p): return f'<path d="M-214 20 C-196 -46 -110 -84 -10 -76 C50 -72 96 -56 120 20Z" fill="{FUR}" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/><path d="M-150 -34 q50 -28 110 -26" stroke="{FUR_L}" stroke-width="8" fill="none" stroke-linecap="round"/>'


def beaver_swim(p):
    return (f'<defs><clipPath id="{p}cp"><rect x="-460" y="-420" width="1000" height="420"/></clipPath></defs><g id="{p}">'
            f'<g clip-path="url(#{p}cp)"><g transform="translate(-16 40)">{_tail(p)}</g>{_back(p)}<g transform="translate(-60 124)">{_head(p)}</g></g>'
            f'<path d="M-330 2 q30 -14 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" stroke="#dff2ff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".95"/>'
            f'<path d="M-250 22 q30 -10 60 0 t60 0 t60 0 M60 24 q30 -10 60 0 t60 0" stroke="#dff2ff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/></g>')


def beaver_under(p):
    bd = "M-170 0 C-170 -70 -80 -96 10 -88 C90 -84 140 -50 140 0 C130 52 60 70 -30 66 C-110 64 -166 46 -170 0Z"
    foot = lambda n, y, far: f'<g id="{p}-{n}"><path d="M-110 {y} C-150 {y + 20} -210 {y + 20} -250 {y + 44} C-240 {y + 76} -180 {y + 70} -90 {y + 44}Z" fill="{PAW if not far else "#432c20"}" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/></g>'
    return (f'<g id="{p}"><g transform="translate(0 40)">{_tail(p)}</g>{foot("bl2", -4, True)}{_ol(f"<path d=\"{bd}\"/>", LINE, 9)}<path d="{bd}" fill="{FUR}"/><path d="M-150 30 C-60 64 60 60 126 30 C90 66 20 68 -30 66 C-90 64 -130 54 -150 30Z" fill="{FUR_L}"/>'
            f'{foot("bl", 10, False)}<path d="M60 40 C50 66 20 84 -10 84" stroke="{LINE}" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M60 40 C50 66 20 84 -10 84" stroke="{PAW}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(-40 196)">{_head(p)}</g></g>')


_R = dict(neck="110 -190", tail="-150 -40", ear="128 -276", legs={"fl": 76, "bl": -110, "fl2": 118, "bl2": -60}, hip=-110, jaw=("y", 10), eyes=["eye"], brows=["brow"])
art2.RIGS["beaver"] = dict(_R, build=beaver)
art2.RIGS["beaver_swim"] = dict(_R, build=beaver_swim, legs=None)
art2.RIGS["beaver_under"] = dict(_R, build=beaver_under, legs=None)
kit.PT["beaver"] = {"head": (204, -230), "eye": (204, -244), "mouth": (276, -150), "body": (-20, -160), "top": (128, -330), "feet": (0, 0), "all": (-30, -160), "tail": (-290, -50)}
kit.BOX["beaver"] = (-420, 330, -335)
kit.PT["beaver_swim"] = {"head": (144, -110), "body": (-20, -40), "mouth": (216, -26), "feet": (0, 0), "all": (0, -80)}
kit.BOX["beaver_swim"] = (-430, 270, -210)
kit.PT["beaver_under"] = {"head": (164, -40), "body": (0, 0), "feet": (0, 90), "all": (0, 0)}
kit.BOX["beaver_under"] = (-420, 290, -140)

# ------------------------------------------------------------------ light: night, day, dawn
T = {"night": dict(sky=("#2b3f8f", "#6a80cf"), water="#3f78ad", water2="#2c5a8e", glint="#cfe4ff", hill="#3f6f86", grass="#548a7a", grass2="#65a08a", earth="#5f4a58", earth2="#4c3b4a", pine=("#2f6a6a", "#3a7f7a", "#4a3a5a"), bush=("#2f6a5a", "#3a7f6a", "#479277"), tint=.20),
     "day": dict(sky=("#8fd8ff", "#dff4ff"), water="#57b4e0", water2="#3a93c6", glint="#ffffff", hill="#8fd07a", grass="#79c85a", grass2="#93da70", earth="#9a7350", earth2="#7d5b3e", pine=("#4f9a62", "#5caf74", "#7a5a4a"), bush=("#4f9a62", "#5caf74", "#6cc283"), tint=0),
     "dawn": dict(sky=("#ff9fb8", "#ffe2a6"), water="#9db4dc", water2="#7793c6", glint="#fff3d6", hill="#9ccf8a", grass="#86c870", grass2="#9dd884", earth="#9a7350", earth2="#7d5b3e", pine=("#5e9f78", "#6fb388", "#7a5a4a"), bush=("#4f9a62", "#5caf74", "#6cc283"), tint=0)}
TINT = lambda o: f'<rect x="-700" y="-1100" width="3400" height="3400" fill="#1a2766" opacity="{o}"/>' if o else ""
DT = 700                       # the banks' ground and the top of the dam
DX0, DX1 = 430, 1560           # the dam, from bank to bank
HOLE = (600, 745)              # where the loose stick sat


def _skyof(p, t, moon=(1500, 190)):
    c = T[t]; s = art._sky(p, *c["sky"], y1=1100)
    if t == "night": return s + A17._stars(61, 44, 420) + A17._moon(*moon, 92)
    if t == "day": return s + art._sun(p + "sun", moon[0], moon[1], 90) + art._cloud(p + "c1", 620, 190, .9) + art._cloud(p + "c2", 1080, 120, .6)
    return s + art._sun(p + "sun", moon[0], moon[1] + 230, 100, "#ffb84d") + art._cloud(p + "c1", 620, 200, .9, "#ffd9e2", .9) + art._cloud(p + "c2", 1040, 300, .6, "#ffe6cf", .9)


def _wall(x0, x1, top, bottom, n=170, seed=3, lo=110, hi=230, w=(18, 22, 26)):
    """a wall of woven sticks with mud in the gaps; top(x) and bottom(x) give its edges"""
    r = random.Random(seed); xs = [x0 + (x1 - x0) * k / 40 for k in range(41)]
    d = "M" + " L".join(f"{x:.0f} {top(x) + 14:.0f}" for x in xs) + " L" + " L".join(f"{x:.0f} {bottom(x):.0f}" for x in reversed(xs)) + "Z"
    out = [f'<path d="{d}" fill="#5c4130" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>']
    for k in range(n):
        v = 1 - k / n; x = r.uniform(x0 + 20, x1 - 20); t, b = top(x), bottom(x); y = t + (b - t) * (v * .95 + .02); L = r.uniform(lo, hi) / 2; a = math.radians(r.choice((-1, 1)) * r.uniform(3, 30))
        out.append(_stick(round(x - L * math.cos(a)), round(y - L * math.sin(a)), round(x + L * math.cos(a)), round(y + L * math.sin(a)), r.choice(w), r.choice(ST)))
        if k % 7 == 3: out.append(f'<ellipse cx="{x:.0f}" cy="{y + 20:.0f}" rx="{r.uniform(34, 60):.0f}" ry="{r.uniform(14, 22):.0f}" fill="#6b4630"/>')
    return "".join(out)


DTOP = lambda x: DT - 4 + 10 * math.sin(x / 90)
_CACHE = {}


def bg_dam(p, t):
    c = T[t]
    far = _skyof(p, t) + f'<path d="M-500 560 C100 500 700 530 1200 506 S2000 500 2420 540 L2420 640 L-500 640Z" fill="{c["hill"]}"/>' + "".join(A17._pine(x, 590, s, *c["pine"]) for x, s in ((60, .85), (330, .62), (1490, .5), (1690, .8), (1960, .95)))
    mid = (f'<rect x="-500" y="586" width="2920" height="220" fill="{c["water"]}"/><path d="M-500 586 H2420" stroke="{c["glint"]}" stroke-width="6" opacity=".6"/>'
           + "".join(f'<path d="M{x} {y} h{l}" stroke="{c["glint"]}" stroke-width="7" stroke-linecap="round" opacity=".6"/>' for x, y, l in ((520, 622, 120), (820, 648, 90), (1120, 616, 150), (1390, 652, 100), (680, 668, 80))))
    stream = (f'<rect x="-500" y="930" width="2920" height="900" fill="{c["earth2"]}"/><path d="M{DX0 - 40} 930 C{DX0 - 80} 1060 {DX0 - 160} 1300 {DX0 - 260} 1800 L{DX1 + 260} 1800 C{DX1 + 140} 1300 {DX1 + 80} 1060 {DX1 + 40} 930Z" fill="{c["water2"]}"/>'
              + "".join(f'<path d="M{x} {y} h{l}" stroke="{c["glint"]}" stroke-width="8" stroke-linecap="round" opacity=".5"/>' for x, y, l in ((620, 990, 110), (980, 1030, 150), (1290, 985, 110), (760, 1080, 130)))
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#9aa2b8" stroke="{INK}" stroke-width="6"/>' for x, y, r in ((560, 965, 52), (900, 975, 40), (1420, 970, 56))))
    if "w" not in _CACHE: _CACHE["w"] = _wall(DX0 - 30, DX1 + 30, DTOP, lambda x: 950, 210, 3)
    left = f'<path d="M-500 {DT} L{DX0 - 30} {DT} C{DX0 + 30} {DT + 20} {DX0 + 10} {DT + 120} {DX0 - 20} 960 L{DX0 - 120} 1900 L-500 1900Z" fill="{c["earth"]}"/><path d="M-500 {DT - 14} L{DX0 - 40} {DT - 14} C{DX0 + 20} {DT - 8} {DX0 + 20} {DT + 30} {DX0 - 10} {DT + 50} C{DX0 - 120} {DT + 36} 100 {DT + 56} -500 {DT + 46}Z" fill="{c["grass"]}"/><path d="M-500 {DT - 12} L{DX0 - 40} {DT - 12}" stroke="{c["grass2"]}" stroke-width="14" stroke-linecap="round"/>'
    right = f'<path d="M2420 {DT} L{DX1 + 30} {DT} C{DX1 - 30} {DT + 20} {DX1 - 10} {DT + 120} {DX1 + 20} 960 L{DX1 + 120} 1900 L2420 1900Z" fill="{c["earth"]}"/><path d="M2420 {DT - 14} L{DX1 + 40} {DT - 14} C{DX1 - 20} {DT - 8} {DX1 - 20} {DT + 30} {DX1 + 10} {DT + 50} C{DX1 + 120} {DT + 36} 1900 {DT + 56} 2420 {DT + 46}Z" fill="{c["grass"]}"/><path d="M{DX1 + 40} {DT - 12} H2420" stroke="{c["grass2"]}" stroke-width="14" stroke-linecap="round"/>'
    tuft = lambda x, y: f'<path d="M{x} {y} q-16 -34 -28 -44 M{x} {y} q-2 -40 2 -58 M{x} {y} q14 -32 30 -42" stroke="{c["grass2"]}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    near = stream + _CACHE["w"] + left + right + tuft(60, 690) + tuft(1900, 690) + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#8a7a70"/>' for x, y in ((120, 830), (260, 900), (1760, 840), (1860, 920)))
    if t == "night": near += A17._flies(((220, 470), (1680, 430), (1160, 380)))
    return far, mid, near + ""


def _lodge(x, y, s, seed=5):
    k = f"l{seed}"
    if k not in _CACHE: _CACHE[k] = _wall(-230, 230, lambda x: -190 * (1 - (x / 250) ** 2) ** .7 if abs(x) < 249 else 0, lambda x: 12, 90, seed, 90, 170, (16, 20))
    return f'<g transform="translate({x} {y}) scale({s})">{_CACHE[k]}</g>'


def bg_pond(p, t):
    c = T[t]; moon = (1500, 170)
    far = _skyof(p, t, moon) + f'<path d="M-500 520 C100 450 700 490 1200 462 S2000 456 2420 500 L2420 600 L-500 600Z" fill="{c["hill"]}"/>' + "".join(A17._pine(x, 556, s, *c["pine"]) for x, s in ((-40, .9), (190, .66), (900, .5), (1180, .6), (1930, .9)))
    wl = 560
    mid = (f'<path d="M-500 {wl - 30} H2420 V{wl + 20} H-500Z" fill="{c["grass"]}"/><defs><linearGradient id="pd{p}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["water"]}"/><stop offset="1" stop-color="{c["water2"]}"/></linearGradient></defs>'
           f'<rect x="-500" y="{wl}" width="2920" height="420" fill="url(#pd{p})"/>')
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .36:.0f}" fill="#c9d2e6" stroke="#22406e" stroke-width="6" opacity=".42"/>' for x, y, r in ((640, 850, 74), (560, 786, 62), (620, 728, 52), (556, 680, 44), (600, 638, 36), (560, 602, 30)))
    refl = ""
    if t == "night": refl = f'<g opacity=".75"><ellipse cx="{moon[0] - 180}" cy="770" rx="80" ry="30" fill="#fff6c9"/><path d="M{moon[0] - 290} 812 h200 M{moon[0] - 250} 838 h120" stroke="#fff6c9" stroke-width="10" stroke-linecap="round"/></g>'
    gl = "".join(f'<path d="M{x} {y} h{l}" stroke="{c["glint"]}" stroke-width="7" stroke-linecap="round" opacity=".5"/>' for x, y, l in ((180, 620, 120), (380, 760, 110), (820, 610, 120), (860, 850, 140), (1500, 640, 120), (1650, 850, 120), (100, 850, 100)))
    bsh = f'<g transform="translate(430 566) scale(.5)">{A17.leafpile(p + "bb")}</g>'
    near = (stones + refl + gl + bsh + _lodge(1060, 705, 1.0)
            + f'<path d="M810 712 q40 -12 80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="{c["glint"]}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>'
            + f'<path d="M-500 890 C100 866 700 884 1200 872 S2000 870 2420 884 L2420 2000 L-500 2000Z" fill="{c["grass"]}"/><path d="M-500 890 C100 866 700 884 1200 872 S2000 870 2420 884" stroke="{c["grass2"]}" stroke-width="16" fill="none"/>')
    reed = lambda x, h, a: f'<path d="M{x} 900 q{a} {-h * .6:.0f} {a * 1.4:.0f} {-h}" stroke="{c["bush"][1]}" stroke-width="12" fill="none" stroke-linecap="round"/><ellipse cx="{x + a * 1.4:.0f}" cy="{890 - h}" rx="13" ry="38" fill="#8a5a34"/>'
    near += reed(1730, 250, 10) + reed(1775, 320, -6) + reed(1822, 230, 16) + reed(40, 260, -8) + reed(-10, 200, -14)
    return far, mid, near


def _stump(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})">{stump("bgst" + str(x))}</g>'


def stump(p):
    """a tree stump chewed to a point like a pencil, the tooth marks all the way round"""
    marks = "".join(f'<path d="M{x} {y} q{w} {h} {2 * w} 0" stroke="#c9935a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y, w, h in
                    ((-74, -196, 20, 12), (-26, -190, 22, 12), (26, -194, 20, 12), (-60, -232, 18, 11), (-16, -228, 18, 11), (26, -234, 14, 10), (-42, -268, 16, 10), (-4, -266, 16, 10), (-26, -304, 14, 9), (-10, -336, 9, 7)))
    chips = "".join(f'<path d="M{x} {y} l34 -12 l10 14 l-36 10Z" fill="#f3d6a2" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>' for x, y in ((-190, 4), (-140, 16), (120, 6), (170, 18), (80, 22)))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="170" ry="18" fill="#000" opacity=".14"/><path d="M-120 6 C-100 -30 -96 -90 -98 -160 L98 -160 C96 -90 100 -30 124 6 C60 22 -60 22 -120 6Z" fill="#8d5a30" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-98 -160 C-60 -140 60 -140 98 -160 C70 -230 36 -320 8 -378 C0 -388 -10 -386 -16 -376 C-40 -310 -70 -230 -98 -160Z" fill="#f0cf9a" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-60 -110 q6 40 -4 84 M0 -116 q8 50 2 96 M56 -110 q-4 40 8 80" stroke="#6b4226" stroke-width="9" fill="none" stroke-linecap="round"/>{marks}{chips}</g>')


def bg_stumpwood(p):
    c = T["day"]
    leafy = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-330" width="52" height="330" fill="#9a6f4a"/><circle cx="-90" cy="-400" r="120" fill="#5caf74"/><circle cx="90" cy="-400" r="120" fill="#5caf74"/><circle cx="0" cy="-490" r="140" fill="#6cc283"/></g>'
    far = _skyof(p, "day", (1640, 170)) + f'<path d="M-500 720 C100 640 700 680 1200 650 S2000 650 2420 690 L2420 900 L-500 900Z" fill="{c["hill"]}"/>' + leafy(120, 800, .8) + leafy(430, 770, .6) + leafy(1560, 780, .7) + leafy(1900, 810, .9)
    mid = f'<path d="M-500 800 C200 760 700 786 1200 766 S2000 760 2420 790 L2420 960 L-500 960Z" fill="#84cf66"/>' + _stump(1330, 840, .36) + _stump(700, 830, .3)
    near = f'<rect x="-500" y="862" width="2920" height="1200" fill="{c["grass"]}"/><path d="M-500 864 C300 850 900 872 1500 856 S2200 866 2420 858" stroke="{c["grass2"]}" stroke-width="16" fill="none"/>' + A17._fern(-40, 960, .8, "#4f9a52") + A17._fern(1940, 960, .9, "#4f9a52")
    return far, mid, near


ROOM = (1080, 420, 300, 165)   # the dry room: centre and radii; its floor is at y 545
DOOR = (640, 850)              # the doorway under the water


def bg_lodgecut(p):
    c = T["night"]; cx, cy, rx, ry = ROOM; WL = 560
    far = _skyof(p, "night", (320, 170)) + "".join(A17._pine(x, WL, s, *c["pine"]) for x, s in ((60, .6), (560, .45), (1720, .6), (1900, .8)))
    water = (f'<defs><linearGradient id="lc{p}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c8fc4"/><stop offset="1" stop-color="#234f85"/></linearGradient></defs><rect x="-500" y="{WL}" width="2920" height="1400" fill="url(#lc{p})"/>'
             f'<path d="M-500 1000 C0 970 500 1000 1000 984 S2000 990 2420 1004 L2420 2000 L-500 2000Z" fill="#6a5a5e"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#8a8fa8" stroke="#3a4468" stroke-width="5"/>' for x, y, r in ((150, 1000, 50), (330, 1014, 34), (1830, 1004, 50))))
    weed = "".join(f'<path d="M{x} 1004 q-24 -50 0 -100 t0 -{h}" stroke="#4fa76a" stroke-width="14" fill="none" stroke-linecap="round"/>' for x, h in ((90, 60), (130, 110), (1760, 90), (1880, 60)))
    k = "cut"
    if k not in _CACHE: _CACHE[k] = _wall(470, 1690, lambda x: 1000 - 800 * max(0, 1 - ((x - 1080) / 625) ** 2) ** .62, lambda x: 1004, 300, 9, 130, 260)
    tun = f"M{DOOR[0] - 120} {DOOR[1] - 76} C{DOOR[0] + 60} {DOOR[1] - 90} {cx - 260} {cy + 230} {cx - 230} {cy + 60} L{cx - 50} {cy + 70} C{cx - 40} {cy + 300} {DOOR[0] + 260} {DOOR[1] + 90} {DOOR[0] - 120} {DOOR[1] + 90}Z"
    tunnel = (f'<defs><clipPath id="lw{p}"><rect x="-500" y="{WL}" width="2920" height="1400"/></clipPath></defs><path d="{tun}" fill="#3b2a24" stroke="{LINE}" stroke-width="16" stroke-linejoin="round"/><g clip-path="url(#lw{p})"><path d="{tun}" fill="#3a78b4"/></g>')
    room = (f'<path d="M{cx - rx} 545 C{cx - rx - 20} {cy - ry * 1.25:.0f} {cx + rx + 20} {cy - ry * 1.25:.0f} {cx + rx} 545 Z" fill="#c98f58" stroke="{LINE}" stroke-width="16" stroke-linejoin="round"/>'
            f'<path d="M{cx - rx + 26} 530 C{cx - rx + 20} {cy - ry:.0f} {cx + rx - 20} {cy - ry:.0f} {cx + rx - 26} 530 Z" fill="#e8b273"/><ellipse cx="{cx}" cy="470" rx="220" ry="80" fill="#ffe0a0" opacity=".55"/>'
            f'<path d="M{cx - 40} 548 H{cx + rx - 6}" stroke="#f3d6a2" stroke-width="26" stroke-linecap="round"/>' + "".join(f'<path d="M{x} 548 l26 -14" stroke="#c9935a" stroke-width="7" stroke-linecap="round"/>' for x in range(cx - 40, cx + rx - 30, 34)))
    line = f'<path d="M-500 {WL} H470 M1690 {WL} H2420" stroke="#dff2ff" stroke-width="10" opacity=".9"/>'
    near = water + weed + _CACHE[k] + tunnel + room + line
    return far, "", near


for _t in ("night", "day", "dawn"):
    art.BG["dam_" + _t] = (lambda t: lambda p: bg_dam(p, t))(_t); art.BG["pond_" + _t] = (lambda t: lambda p: bg_pond(p, t))(_t)
art.BG.update({"stumpwood": bg_stumpwood, "lodgecut": bg_lodgecut})
art.PLACE.update({"dam_night": "the wall across the stream at night", "dam_day": "the wall in the daytime", "dam_dawn": "the wall at sunrise", "pond_night": "the pond at night", "pond_day": "the sunny pond",
                  "pond_dawn": "the pond at sunrise", "stumpwood": "the sunny wood", "lodgecut": "inside the beaver's home"})


# ------------------------------------------------------------------ props
def stick(p, leaf=False): return f'<g id="{p}"><g id="{p}-in">{_stick(-130, 24, 130, -24, 24, ST[2], leaf)}</g></g>'


def loose(p):
    """a stick standing in the wall, its foot at (0, 0), leaning left over the bank"""
    return f'<g id="{p}"><g id="{p}-in">{_stick(10, 30, -70, -150, 25, ST[2], True)}</g></g>'


def trickle(p):
    """the hole, with water running out of it down the face of the wall; anchored at the hole"""
    flow = "M-22 6 C-20 60 -30 120 -34 210 L34 210 C30 120 24 60 22 6Z"
    dr = "".join(f'<path d="M{x} {y} q-9 16 0 24 q9 -8 0 -24Z" fill="#ffffff" opacity=".9"/>' for x, y in ((-10, 40), (8, 90), (-14, 130), (12, 160)))
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="50" ry="36" fill="#1c1210" stroke="{LINE}" stroke-width="8"/><g id="{p}-fl"><path d="{flow}" fill="#7cc6ff" stroke="#dff2ff" stroke-width="7" stroke-linejoin="round"/><g id="{p}-dr">{dr}</g>'
            f'<g id="{p}-sp"><ellipse cx="0" cy="212" rx="66" ry="16" fill="#bfe4ff"/><circle cx="-60" cy="192" r="9" fill="#dff2ff"/><circle cx="58" cy="186" r="11" fill="#dff2ff"/><circle cx="26" cy="168" r="7" fill="#dff2ff"/></g></g></g>')


def splash(p):
    dr = "".join(f'<path id="{p}-d{k}" d="M{x} {y} q-16 26 0 40 q16 -14 0 -40Z" fill="#dff2ff" stroke="#6aa8dc" stroke-width="5"/>' for k, (x, y) in enumerate(((-130, -90), (-80, -170), (-20, -210), (50, -190), (110, -130), (150, -70))))
    return f'<g id="{p}"><g id="{p}-in">{dr}<path d="M-170 6 C-160 -60 -120 -90 -104 -34 C-90 -130 -40 -150 -26 -50 C-10 -150 50 -140 54 -44 C80 -110 130 -80 130 -24 C156 -50 176 -20 174 6Z" fill="#bfe4ff" stroke="#6aa8dc" stroke-width="7" stroke-linejoin="round"/><ellipse cx="0" cy="8" rx="210" ry="16" fill="#dff2ff"/></g></g>'


def rings(p): return f'<g id="{p}">' + "".join(f'<ellipse id="{p}-r{k}" cx="0" cy="0" rx="{70 + 66 * k}" ry="{16 + 14 * k}" fill="none" stroke="#dff2ff" stroke-width="8" opacity="{.95 - .22 * k:.2f}"/>' for k in range(4)) + '</g>'


def mudpat(p): return (f'<g id="{p}"><path d="M-74 4 C-84 -36 -40 -56 -4 -50 C40 -60 84 -34 76 6 C70 40 30 44 0 38 C-34 48 -70 38 -74 4Z" fill="#6b4630" stroke="{LINE}" stroke-width="8"/><path d="M-40 -14 q24 -20 56 -12 M-10 14 q20 8 44 0" stroke="#94684a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def leaf(p): return f'<g id="{p}"><g id="{p}-in"><path d="M-66 10 C-40 -40 30 -46 70 -10 C36 36 -30 42 -66 10Z" fill="#e08b3c" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/><path d="M-84 18 L50 -8 M-20 6 l10 -22 M10 0 l12 -20 M-10 4 l18 16" stroke="#a8642f" stroke-width="6" stroke-linecap="round" fill="none"/></g></g>'


def _duck(c1, c2, head):
    return (f'<path d="M-110 0 C-130 -60 -90 -74 -60 -60 C-10 -76 50 -66 66 -40 C76 -80 76 -120 110 -128 C150 -132 164 -96 146 -66 C130 -40 110 -20 100 0Z" fill="{c1}" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M72 -60 C76 -92 84 -124 110 -128 C150 -132 164 -96 146 -66 C130 -50 96 -44 72 -60Z" fill="{head}"/><path d="M148 -98 C176 -102 196 -94 198 -86 C186 -74 160 -74 148 -78Z" fill="#ffb02e" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-70 -44 C-20 -62 30 -40 30 -22 C-10 -8 -60 -10 -70 -44Z" fill="{c2}" stroke="{LINE}" stroke-width="6"/><path d="M114 -98 q10 8 20 0" stroke="{LINE}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-130 4 q30 -10 60 0 t60 0 t60 0 t60 0" stroke="#dff2ff" stroke-width="9" fill="none" stroke-linecap="round"/>')


def ducks(p): return f'<g id="{p}"><g id="{p}-a">{_duck("#d9c3a0", "#b89a70", "#2f8a5a")}</g><g id="{p}-b"><g transform="translate(-270 26) scale(.9)">{_duck("#c79a68", "#a87c4c", "#c79a68")}</g></g></g>'


def heron(p):
    return (f'<g id="{p}"><g stroke="{LINE}" stroke-width="16" stroke-linecap="round" fill="none"><path d="M-20 -190 L-24 0 M24 -190 L36 0"/></g><g stroke="#d9a05a" stroke-width="8" stroke-linecap="round" fill="none"><path d="M-20 -190 L-24 0 M24 -190 L36 0"/></g>'
            f'<path d="M-150 -170 C-120 -270 -20 -300 60 -270 C90 -240 60 -180 0 -170 C-60 -160 -110 -160 -150 -170Z" fill="#9fb4cf" stroke="{LINE}" stroke-width="9" stroke-linejoin="round"/><path d="M-120 -186 C-80 -240 -20 -250 20 -236 C0 -200 -60 -180 -120 -186Z" fill="#7d94b4"/>'
            f'<g id="{p}-hd"><path d="M40 -240 C100 -300 20 -350 70 -420" stroke="{LINE}" stroke-width="46" fill="none" stroke-linecap="round"/><path d="M40 -240 C100 -300 20 -350 70 -420" stroke="#dfe8f4" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="M100 -452 L220 -428 L100 -414Z" fill="#ffb02e" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/><circle cx="82" cy="-434" r="38" fill="#eef4fb" stroke="{LINE}" stroke-width="8"/><path d="M60 -462 C20 -480 -20 -470 -44 -450 C-10 -450 30 -446 62 -446Z" fill="#33415e"/><circle cx="94" cy="-438" r="9" fill="{LINE}"/></g>'
            f'<path d="M-80 4 q26 -10 52 0 t52 0 t52 0" stroke="#dff2ff" stroke-width="9" fill="none" stroke-linecap="round"/></g>')


def fish(p): return f'<g id="{p}"><path d="M-70 0 L-116 -34 L-106 0 L-116 34Z" fill="#ff8a5c" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/><path d="M-80 0 C-40 -50 50 -50 84 0 C50 50 -40 50 -80 0Z" fill="#ffb05c" stroke="{LINE}" stroke-width="8"/><circle cx="46" cy="-10" r="10" fill="#fff" stroke="{LINE}" stroke-width="4"/><circle cx="48" cy="-10" r="5" fill="{LINE}"/><path d="M-20 -20 q16 20 0 40 M6 -24 q16 24 0 48" stroke="#e0763a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'


def twigwall(p):
    """Milo's own wall, three twigs tall, and the ladybug (-lb) that climbs over it"""
    tw = "".join(_stick(-90 + d, -14 - 30 * k, 90 + d, -18 - 30 * k + e, 18, ST[k]) for k, d, e in ((0, 0, 4), (1, 8, -6), (2, -6, 6)))
    lb = (f'<g id="{p}-lb"><g transform="translate(-110 -6)"><ellipse cx="0" cy="-16" rx="28" ry="22" fill="#e63946" stroke="{LINE}" stroke-width="6"/><circle cx="26" cy="-12" r="12" fill="{LINE}"/><path d="M0 -38 V6" stroke="{LINE}" stroke-width="5"/>'
          f'<circle cx="-12" cy="-20" r="5" fill="{LINE}"/><circle cx="11" cy="-24" r="5" fill="{LINE}"/><circle cx="-8" cy="-6" r="4" fill="{LINE}"/></g></g>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="120" ry="12" fill="#000" opacity=".15"/>{tw}{lb}</g>'
