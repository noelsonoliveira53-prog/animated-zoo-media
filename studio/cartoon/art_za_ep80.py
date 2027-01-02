"""Pictures for za_ep80 "Who Is Knocking on the Jungle Tree?" (Jungle week, Jan 1 2027). New places and props only; no older character, place or
prop is drawn differently.

The woodpecker is drawn from what was read on Jan 1 2027 about the lineated woodpecker (quotes in episodes/za_ep80.py): black above with a white
stripe down the shoulder and one from the face down the neck, a pointed scarlet crest; the male has a red cheek stripe, the female's cheek stripe and
forehead are black. Stiff tail on the trunk, two toes up and two toes down. The smile, the eye and the exact shapes are a cartoon.

Props (drawn IN FRONT of the actors, in the order they are listed):
  pecker(p)   Mama woodpecker clinging to a trunk on her LEFT: (0, 0) is the bark at her feet; crest top y -350, tail tip y 215, back x 230.
              Parts: -in (all of her), -hd (head; PECK turns it round "96 -170"), -tail, -eye-lid. papa(p) = the male. pecker_r / papa_r = the trunk on
              the RIGHT (mirrored).
  hider(p)    the knocker behind the trunk, seen past the RIGHT edge (x 0 = the edge): a red crest and a bit of tail that jump out at each knock (-in, x).
              hider_l = past the LEFT edge.
  chips(p)    eight chips of wood lying in one point: -c0..-c7 (CHIPS throws them).
  peeper(p)   her head in the round door: (0, 0) = the door's middle; -up: x 230 = inside (unseen), 0 = out; -hd nods.
  band(p)     Mango's own long tail all the way round the trunk of "knocktree" (absolute places).
  nut(p), chip(p), heap(p)  a round nut, one wood chip, a heap of chips (anchored at its foot).
  toeboard, noseboard, homeboard(p)  picture boards, 1500 x 820, anchored at the middle.
Places (a thick branch runs across in front of the trunk, its top at y 930; the trunk is x TL..TR):
  "knocktree" the middle of the tall old tree;  "treetop" its bare top with the round door at (HX, HY);  "treetop_eve" the same at sunset;
  "treefoot"  the ground at its foot (feet at y 930).
"""
import random
import art, art2
import art_za_ep22 as A22
from art import INK, eye
from art2 import _leaf
from art_za_ep70 import _box

NV, NV_L, NV_D, CR, CR_D, CREAM, BILL = "#343b5e", "#4d5684", "#1b2038", "#ee3b34", "#a81f22", "#f6e7c6", "#cfd3dc"
WOOD, WOOD_D, WOOD_L, CUT, CUT_D = "#b39a7c", "#8d7558", "#cdb79b", "#f0d3a0", "#c9a066"
TL, TR, HX, HY = 720, 1200, 960, 400


def _o(d, fill, w=10, ln=NV_D): return f'<path d="{d}" fill="{fill}" stroke="{ln}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def _face(p, male=False):
    """the head, looking LEFT; the neck is at about (96, -170), the bill's tip at (-4, -226)"""
    crest = _o("M96 -290 C130 -336 190 -368 262 -366 C238 -336 228 -318 232 -296 C214 -292 204 -270 196 -232 C170 -210 120 -230 96 -290Z", CR)
    if not male: crest += f'<path d="M88 -276 C104 -302 126 -322 150 -336 C150 -310 138 -288 120 -268Z" fill="{NV}"/>'
    head = _o("M62 -236 C62 -290 110 -306 146 -290 C196 -268 200 -214 190 -168 C176 -140 110 -140 90 -168 C72 -190 62 -208 62 -236Z", NV)
    stripe = f'<path d="M66 -222 C96 -206 130 -204 150 -186 C166 -170 168 -156 166 -146 L140 -146 C138 -168 120 -182 96 -190 C80 -196 70 -206 66 -222Z" fill="#fff"/>'
    must = f'<path d="M70 -206 C88 -196 108 -192 122 -182 C112 -172 96 -174 86 -182Z" fill="{CR if male else NV_D}"/>'
    bill = _o("M72 -256 L-4 -226 L70 -204 C78 -220 78 -240 72 -256Z", BILL, 9) + f'<path d="M4 -226 L72 -230" stroke="{NV_D}" stroke-width="5" stroke-linecap="round"/>'
    return f'<g id="{p}-hd">{crest}{head}{stripe}{must}{bill}{eye(p + "-eye", 118, -240, 25, iris="#e0a400", lid=NV_L)}<ellipse cx="150" cy="-206" rx="15" ry="9" fill="#ff9fb4" opacity=".85"/></g>'


def _claw(x0, y0, far=False):
    c = "#6d7590" if far else "#8b93ad"; out = ""
    for dx, dy in ((-2, -44), (-8, -24), (-2, 44), (-8, 24)):
        q = f"M{x0} {y0} Q{x0 - 16} {y0 + dy * .6:.0f} {dx} {y0 + dy}"
        out += f'<path d="{q}" stroke="{NV_D}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="{q}" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return out


def _bird(p, male=False):
    tail = (f'<g id="{p}-tail">' + _o("M70 40 L128 84 C100 140 60 190 14 222 L0 214 L8 180 L-2 168 C24 130 50 90 70 40Z", NV)
            + f'<path d="M92 74 C76 120 44 170 12 204 M108 86 C86 136 52 180 18 210" stroke="{NV_L}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    legs = (f'<path d="M78 -44 L30 -34" stroke="{NV_D}" stroke-width="26" stroke-linecap="round"/><path d="M78 -44 L30 -34" stroke="#6d7590" stroke-width="13" stroke-linecap="round"/>' + _claw(30, -34, True)
            + f'<path d="M88 28 L30 30" stroke="{NV_D}" stroke-width="28" stroke-linecap="round"/><path d="M88 28 L30 30" stroke="#8b93ad" stroke-width="15" stroke-linecap="round"/>' + _claw(30, 30))
    body = _o("M100 -190 C150 -214 204 -180 222 -120 C242 -50 216 50 140 100 C104 122 70 104 62 64 C48 0 58 -110 100 -190Z", NV)
    belly = (f'<path d="M98 -160 C62 -90 56 -10 68 60 C74 88 96 96 112 84 C126 40 128 -60 126 -130 C122 -152 110 -164 98 -160Z" fill="{CREAM}"/>'
             + "".join(f'<path d="M{x} {y} q18 10 34 2" stroke="#8a7a66" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((78, -90), (70, -54), (70, -18), (74, 18), (80, 50))))
    wing = (_o("M150 -150 C206 -150 232 -90 220 -20 C206 50 160 96 118 118 C124 60 116 -30 124 -90 C128 -122 136 -142 150 -150Z", NV_L, 8)
            + '<path d="M146 -160 C134 -130 130 -96 132 -56" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round"/>'
            + f'<path d="M200 -40 C192 10 168 54 138 86 M176 -60 C172 -10 158 30 138 60" stroke="{NV}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return f'<g id="{p}-in">{tail}{body}{belly}{legs}{wing}{_face(p, male)}</g>'


def pecker(p): return f'<g id="{p}">{_bird(p)}</g>'
def papa(p): return f'<g id="{p}">{_bird(p, True)}</g>'
def pecker_r(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_bird(p)}</g></g>'
def papa_r(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_bird(p, True)}</g></g>'


def _hide(p):
    return (f'<clipPath id="{p}-cl"><rect x="5" y="-900" width="1400" height="1800"/></clipPath><g clip-path="url(#{p}-cl)"><g id="{p}-in">'
            + "".join(f'<g transform="translate(-30 -40) rotate({a})">{_o(f"M0 -30 C{L * .4:.0f} -52 {L * .8:.0f} -30 {L} 0 C{L * .8:.0f} 22 {L * .4:.0f} 40 0 30Z", CR, 11, CR_D)}<path d="M20 0 L{L * .72:.0f} 0" stroke="#ff8a78" stroke-width="9" stroke-linecap="round"/></g>' for a, L in ((-6, 190), (-62, 200), (-26, 236), (-45, 250)))
            + _o("M-90 250 L40 300 C52 350 50 400 30 440 L10 420 L-4 436 L-20 410 C-40 380 -70 320 -90 250Z", NV, 10) + "</g></g>")


def hider(p): return f'<g id="{p}">{_hide(p)}</g>'
def hider_l(p): return f'<g id="{p}"><g transform="scale(-1 1)">{_hide(p)}</g></g>'


def _chip(k=0, s=1.0):
    d = ("M-24 -6 L-8 -18 L22 -10 L26 4 L4 16 L-20 10Z", "M-26 2 C-20 -18 8 -22 26 -8 C20 10 -8 16 -26 2Z", "M-20 -12 L18 -16 L26 0 L-4 14 L-26 6Z")[k % 3]
    return f'<g transform="scale({s})"><path d="{d}" fill="{CUT}" stroke="#8a5f2c" stroke-width="6" stroke-linejoin="round"/><path d="M-12 -2 L12 -4" stroke="{CUT_D}" stroke-width="5" stroke-linecap="round"/></g>'


def chips(p): return f'<g id="{p}">' + "".join(f'<g id="{p}-c{k}" opacity="0">{_chip(k, 1 + (k % 3) * .2)}</g>' for k in range(8)) + "</g>"
def chip(p): return f'<g id="{p}"><g id="{p}-in">{_chip(0, 1.5)}</g></g>'


def buzz(p):
    """a tremble felt in the wood: three little arcs, open to the left (-in)"""
    return f'<g id="{p}"><g id="{p}-in">' + "".join(f'<path d="M{r * .5:.0f} {-r} Q{r * 1.25:.0f} 0 {r * .5:.0f} {r}" stroke="#fff3c4" stroke-width="11" fill="none" stroke-linecap="round"/>' for r in (34, 62, 90)) + "</g></g>"


def heap(p):
    r = random.Random(4); s = f'<ellipse cx="0" cy="6" rx="190" ry="26" fill="#000" opacity=".12"/>' + _o("M-180 6 C-140 -40 -90 -50 -50 -86 C-10 -116 40 -100 70 -62 C110 -46 150 -30 184 6 C90 26 -90 26 -180 6Z", "#dcb679", 8, "#8a5f2c")
    for k in range(26):
        x = r.uniform(-150, 150); top = -96 * max(0, 1 - abs(x) / 175); y = r.uniform(top * .9, -2)
        s += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-50, 50):.0f})">{_chip(k, .9)}</g>'
    return f'<g id="{p}">{s}</g>'


def nut(p):
    return (f'<g id="{p}"><g id="{p}-in"><circle r="62" fill="#a8703a" stroke="{INK}" stroke-width="10"/><path d="M-40 -28 C-20 -50 20 -54 40 -30" stroke="#d29b5c" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<circle cx="16" cy="10" r="7" fill="{INK}"/><circle cx="-12" cy="14" r="7" fill="{INK}"/><circle cx="4" cy="34" r="7" fill="{INK}"/></g></g>')


def band(p):
    c = art2.MON; ln = c["line"]
    def t(d, w=30): return f'<path d="{d}" stroke="{ln}" stroke-width="{w + 16}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c["fur"]}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    f = t(f"M622 866 C680 892 800 862 960 820 C1080 790 1160 770 {TR + 14} 756")
    b = f'<g id="{p}-tip">{t(f"M{TL - 2} 690 C680 690 650 700 636 730")}<circle cx="636" cy="730" r="12" fill="{c["dark"]}"/></g>'
    return (f'<g id="{p}"><clipPath id="{p}-a"><rect x="0" y="0" width="{TR + 6}" height="1100"/></clipPath><clipPath id="{p}-b"><rect x="0" y="0" width="{TL + 4}" height="1100"/></clipPath>'
            f'<g clip-path="url(#{p}-a)">{f}</g><g clip-path="url(#{p}-b)">{b}</g></g>')


def peeper(p):
    """her head in the round door, looking LEFT"""
    g = f'<g transform="translate(-128 226)">{_o("M96 -190 C150 -214 260 -200 420 -190 L420 40 L180 20 C120 -30 92 -110 96 -190Z", NV)}{_face(p)}</g>'
    return (f'<g id="{p}"><clipPath id="{p}-cl"><ellipse cx="0" cy="0" rx="100" ry="112"/><rect x="-500" y="-500" width="520" height="548"/></clipPath>'
            f'<g clip-path="url(#{p}-cl)"><g id="{p}-up">{g}</g></g></g>')


# ------------------------------------------------------------------ picture boards
def _bark(x0, x1, y0=-420, y1=420, seed=3, col=WOOD, d=WOOD_D):
    r = random.Random(seed); s = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{col}"/>'
    for _ in range(int((x1 - x0) * (y1 - y0) / 26000)):
        x, y = r.uniform(x0 + 20, x1 - 20), r.uniform(y0, y1 - 60); s += f'<path d="M{x:.0f} {y:.0f} q{r.choice((-10, 10))} {r.uniform(24, 50):.0f} 0 {r.uniform(60, 120):.0f}" stroke="{d}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>'
    return s


def toeboard(p):
    """one foot on the bark: two toes up (-u0 -u1), two toes down (-d0 -d1), each can stretch (scale round "0 0")"""
    def toe(name, a, L):
        seg = "".join(f'<path d="M-24 {-L * k:.0f} q24 12 48 0" stroke="#5d6580" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in (.3, .48, .66, .84))
        return (f'<g transform="translate(20 0) rotate({a})"><g id="{p}-{name}"><path d="M0 0 L0 {-L}" stroke="{NV_D}" stroke-width="82" stroke-linecap="round"/><path d="M0 0 L0 {-L}" stroke="#9aa2bd" stroke-width="58" stroke-linecap="round"/>{seg}'
                f'<path d="M-20 {-L - 20} C-16 {-L - 70} 0 {-L - 92} 10 {-L - 104} C22 {-L - 76} 24 {-L - 44} 20 {-L - 16}Z" fill="{NV_D}"/></g></g>')
    leg = (f'<path d="M20 0 C240 -30 460 -20 800 -90" stroke="{NV_D}" stroke-width="120" fill="none" stroke-linecap="round"/><path d="M20 0 C240 -30 460 -20 800 -90" stroke="#9aa2bd" stroke-width="94" fill="none" stroke-linecap="round"/>'
           + _o("M520 -150 C600 -190 720 -220 800 -220 L800 60 C700 60 590 30 530 -10 C560 -40 556 -60 520 -80 C556 -100 552 -130 520 -150Z", NV))
    hub = '<circle cx="20" cy="0" r="52" fill="#9aa2bd"/>'
    return f'<g id="{p}">{_box(p, _bark(-750, 750, seed=7) + leg + toe("u0", -24, 210) + toe("u1", 16, 224) + toe("d0", 204, 200) + toe("d1", 164, 212) + hub)}</g>'


def noseboard(p):
    """her face very close: a tuft of bristly feathers over the nose hole at the foot of the bill (-br), puffs of dust (-p0..-p5) that bounce off it"""
    sky = '<rect x="-750" y="-410" width="1500" height="820" fill="#d8f3df"/><circle cx="-420" cy="-260" r="210" fill="#bfe8c4"/><circle cx="520" cy="-320" r="260" fill="#bfe8c4"/>'
    g = f'<g transform="translate(-210 640) scale(2.55)">{_o("M96 -190 C150 -214 260 -200 300 -120 L300 60 L60 60 C50 -30 60 -110 96 -190Z", NV)}{_face(p)}'
    br = f'<g id="{p}-br">' + "".join(f'<path d="M{82 - k * .6:.0f} {-266 + k * 5} q{dx} {dy} {dx * 1.8:.0f} {dy * 1.2:.0f}" stroke="{w}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
                                          for k in range(8) for dx, dy in ((-17 - (k % 3) * 3, -1 + k * .9),) for w, sw in ((NV_D, 7), (NV_L, 3))) + "</g></g>"
    dust = "".join(f'<g id="{p}-p{k}" opacity="0"><circle r="{r}" fill="{CUT}" stroke="#a87b3c" stroke-width="5"/><circle cx="{r * .9:.0f}" cy="-6" r="{r * .6:.0f}" fill="{CUT}" stroke="#a87b3c" stroke-width="5"/></g>' for k, r in enumerate((20, 15, 24, 14, 18, 22)))
    return f'<g id="{p}">{_box(p, sky + g + br + dust)}</g>'


def _egg(x, y, a): return f'<ellipse cx="{x}" cy="{y}" rx="26" ry="34" fill="#fff" stroke="#8a7a66" stroke-width="7" transform="rotate({a} {x} {y})"/><ellipse cx="{x - 7}" cy="{y - 12}" rx="6" ry="9" fill="#f4eadb"/>'


def homeboard(p):
    """the old trunk cut open: a round door, a little passage and a deep room. Mama inside (-m...), Papa at the door (-d...), the bed of chips (-bed), three eggs (-eggs)"""
    sky = '<rect x="-750" y="-410" width="1500" height="820" fill="#c9f1e0"/><circle cx="-620" cy="-300" r="220" fill="#8fc98f"/><circle cx="640" cy="-340" r="240" fill="#8fc98f"/><circle cx="-640" cy="330" r="230" fill="#6fb57a"/><circle cx="660" cy="360" r="220" fill="#6fb57a"/>'
    trunk = (f'<rect x="-330" y="-430" width="660" height="860" fill="{WOOD}" stroke="{INK}" stroke-width="10"/><rect x="-278" y="-440" width="556" height="880" fill="{CUT}"/>'
             + "".join(f'<path d="M{x} -430 C{x + 14} -150 {x - 14} 150 {x} 430" stroke="{CUT_D}" stroke-width="7" fill="none" opacity=".7"/>' for x in (-238, -200, 236)))
    room = _o("M336 -262 C240 -276 130 -290 20 -268 C-130 -240 -176 -130 -176 20 C-176 180 -150 320 20 322 C180 320 206 190 204 40 C202 -60 190 -120 200 -150 C240 -158 290 -156 336 -156Z", "#7c5a38", 10, INK)
    bed = f'<g id="{p}-bed"><path d="M-158 196 C-60 176 90 178 192 196 C186 280 130 316 20 317 C-90 316 -142 270 -158 196Z" fill="#dcb679"/>' + "".join(f'<g transform="translate({x} {y}) rotate({a})">{_chip(k, .8)}</g>' for k, (x, y, a) in enumerate(((-120, 214, 20), (-70, 202, -18), (-20, 210, 30), (40, 202, -10), (96, 210, 24), (150, 216, -30), (-80, 250, 8), (0, 262, -22), (80, 254, 12), (30, 290, 6), (-40, 290, 40)))) + "</g>"
    eggs = f'<g id="{p}-eggs">{_egg(52, 180, -14)}{_egg(104, 184, 10)}{_egg(154, 176, 16)}</g>'
    ma = f'<g transform="translate(-166 40) scale(.72)">{pecker(p + "m")}</g>'
    pa = f'<g transform="translate(334 -60) scale(.9)">{papa(p + "d")}</g>'
    return f'<g id="{p}">{_box(p, sky + trunk + room + bed + eggs + ma + pa)}</g>'


# ------------------------------------------------------------------ places
def _trunk(top=None, seed=5):
    """the old grey tree; top = the y where it ends (broken off), None = it goes on up"""
    t = -900 if top is None else top
    crown = (f"L{TR - 6} {t + 30} L1120 {t - 26} L1060 {t + 20} L980 {t - 44} L900 {t + 14} L830 {t - 20} L{TL + 6} {t + 36}Z" if top is not None else f"L{TR} {t} L{TL} {t}Z")
    d = f"M{TL} 1500 L{TL} {t + 60} L{TL} {t + 36} L{TL + 6} {t + 36} L830 {t - 20} L900 {t + 14} L980 {t - 44} L1060 {t + 20} L1120 {t - 26} L{TR - 6} {t + 30} L{TR} {t + 60} L{TR} 1500Z" if top is not None else f"M{TL} 1500 L{TL} {t} L{TR} {t} L{TR} 1500Z"
    r = random.Random(seed); ln = ""
    for _ in range(34):
        x, y = r.uniform(TL + 30, TR - 30), r.uniform(t + 90, 880)
        if top is not None and abs(x - HX) < 130 and abs(y + 40 - HY) < 170: continue
        ln += f'<path d="M{x:.0f} {y:.0f} q{r.choice((-9, 9))} {r.uniform(24, 46):.0f} 0 {r.uniform(50, 110):.0f}" stroke="{WOOD_D}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".65"/>'
    return (f'<path d="{d}" fill="{WOOD}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><rect x="1096" y="{t + 64}" width="98" height="1900" fill="{WOOD_D}" opacity=".38"/><rect x="{TL + 18}" y="{t + 64}" width="34" height="1900" fill="{WOOD_L}" opacity=".7"/>' + ln)


def _limb():
    return (f'<path d="M-700 918 C0 900 700 914 1000 916 S2000 902 2620 918 L2620 1034 C2000 1020 1300 1036 960 1040 S0 1022 -700 1036Z" fill="#9a7a56" stroke="{INK}" stroke-width="10"/>'
            '<path d="M-500 990 q300 -16 620 4 M240 972 q260 12 520 2 M980 1000 q300 -18 560 0 M1500 966 q260 14 560 2" stroke="#73573a" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>'
            '<path d="M-700 922 C-300 908 100 910 420 914 q-20 30 -60 10 q-50 34 -110 4 q-60 30 -120 2 q-70 32 -140 0 q-80 24 -160 0Z" fill="#7cc95e" stroke="#4f9e3e" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M1480 912 C1800 904 2200 908 2620 922 L2620 940 q-90 20 -180 -4 q-90 30 -170 0 q-80 28 -160 2 q-80 24 -150 -4 q-100 30 -190 -4 q-60 20 -110 -12 q-100 20 -180 -2Z" fill="#7cc95e" stroke="#4f9e3e" stroke-width="7" stroke-linejoin="round"/>')


def _canopy(y=1180):
    return f'<rect x="-900" y="{y + 60}" width="3800" height="900" fill="#3f9e5c"/>' + "".join(f'<ellipse cx="{x}" cy="{y + d}" rx="330" ry="130" fill="{c}"/>' for x, d, c in ((-420, 40, "#3f9e5c"), (120, 20, "#4fb56c"), (660, 50, "#3f9e5c"), (1260, 30, "#4fb56c"), (1800, 46, "#3f9e5c"), (2320, 20, "#4fb56c")))


def bg_knocktree(p):
    far, mid, _ = art2.bg_jungle(p)
    return far, mid, _canopy(1120) + _trunk() + _limb() + _leaf(1330, 1010, .8, 40, "#4fb56c") + _leaf(240, 1016, .8, 140, "#3f9e5c")


def _door():
    return (f'<ellipse cx="{HX}" cy="{HY}" rx="96" ry="108" fill="{CUT}" stroke="{INK}" stroke-width="10"/><ellipse cx="{HX + 4}" cy="{HY + 4}" rx="74" ry="86" fill="#3b2817"/>'
            f'<path d="M{HX - 78} {HY - 30} q-6 30 0 60 M{HX + 84} {HY - 24} q6 30 -2 60" stroke="{CUT_D}" stroke-width="8" fill="none" stroke-linecap="round"/>')


def _top(): return _canopy(1120) + _trunk(-70, 11) + _door() + _limb()


def bg_treetop(p):
    far = (art._sky(p, "#8fd8f2", "#e6fadf", y0=-1100, y1=1100) + art._cloud(p + "c1", 330, 90, 1.1) + art._cloud(p + "c2", 1560, -30, .9)
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#a9dcae"/>' for x, y, rx, ry in ((60, 820, 420, 190), (760, 860, 420, 170), (1420, 820, 430, 190), (2100, 850, 420, 180))))
    mid = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((-120, 980, 380, 190, "#6fbf7c"), (480, 1010, 360, 170, "#5fb573"), (1420, 1000, 380, 180, "#6fbf7c"), (2020, 980, 380, 190, "#5fb573")))
    return far, mid, _top()


def bg_treetop_eve(p):
    far = (art._sky(p, "#ff9f6e", "#ffe7b4", y0=-1100, y1=1100) + '<circle cx="1560" cy="470" r="180" fill="#fff0a0" opacity=".32"/><circle cx="1560" cy="470" r="104" fill="#ffe27a"/>'
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#c7b681"/>' for x, y, rx, ry in ((60, 820, 420, 190), (760, 860, 420, 170), (1420, 840, 430, 170), (2100, 850, 420, 180))))
    mid = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((-120, 980, 380, 190, "#87a766"), (480, 1010, 360, 170, "#7a9c60"), (1420, 1000, 380, 180, "#87a766"), (2020, 980, 380, 190, "#7a9c60")))
    return far, mid, A22._warm(_top())


def bg_treefoot(p):
    far, mid, near = art2.bg_jungle(p)
    base = (f'<path d="M690 -900 L690 560 C680 700 620 800 440 884 C560 892 640 880 720 850 C760 900 860 916 940 870 C1020 916 1130 906 1170 856 C1260 890 1350 896 1460 882 C1290 800 1236 700 1230 560 L1230 -900Z" fill="{WOOD}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M1120 -900 L1120 600 C1124 720 1150 800 1170 850 C1260 884 1350 890 1440 880 C1290 800 1230 700 1224 560 L1224 -900Z" fill="{WOOD_D}" opacity=".38"/>'
            + "".join(f'<path d="M{x} {y} q{d} 40 0 90" stroke="{WOOD_D}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y, d in ((780, 120, 10), (900, 260, -10), (1040, 90, 10), (820, 440, -9), (980, 520, 9), (1080, 330, -9), (760, 650, 10), (930, 690, -9), (1060, 720, 8))))
    return far, mid, near + base


art.BG.update({"knocktree": bg_knocktree, "treetop": bg_treetop, "treetop_eve": bg_treetop_eve, "treefoot": bg_treefoot})
art.PLACE.update({"knocktree": "the tall old tree", "treetop": "the bare top of the old tree", "treetop_eve": "the treetop at sunset", "treefoot": "the foot of the old tree"})


def thumb_bird(p):
    """the thumbnail: Papa at work, big chips of wood flying off his bill"""
    return (f'<g id="{p}">{papa(p + "b")}' + "".join(f'<g transform="translate({x} {y}) rotate({a})">{_chip(k, z)}</g>' for k, (x, y, a, z) in enumerate(((-64, -262, 20, 1.3), (-120, -318, -30, 1.5), (-34, -330, 60, 1.2), (-176, -250, 10, 1.3), (-90, -190, -20, 1.2), (-190, -350, 40, 1.1)))) + "</g>")
