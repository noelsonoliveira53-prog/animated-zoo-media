"""Art for Fruity Friends' 2D songs (fs_ep01, Jan 1 2027): the cast and the places every song of the channel is made of.
Pip the strawberry (red, leafy crown, green arms, white gloves, yellow shoes) and Kiko the broccoli (round green crown, pale stalk, purple shoes) keep what
made them recognizable in the 3D songs (brand/fruity/thumb_fr3d_*.png). Friends: Nana the banana (pink shoes, blue eyes) and Grandma Pear (glasses, shawl),
the grown-up who helps. Flat fills, one dark coloured outline, art.eye's big eyes. Feet on y = 0, front view.

Parts of every rig: -hb (a toothbrush in the right hand, hidden; HOLD()), -body, -al / -ar (arms, turn them with ARM()), -eyeL / -eyeR (-lid), -browL / -browR, -smile, -jaw (open mouth, follows the words),
-frown, -grin (a wide smile with both rows of teeth, hidden), -ab (the right arm bent up with a toothbrush at the mouth, hidden; use BRUSH()), -foam (hidden).
Shared moves for the episodes: ARM, WAVE, BRUSH, GRIN, LEAP (silent, on the song's beat)."""
import math, random
import art, art2, kit
from art import SUN, eye

TXT = "#7a2b2b"; LEAF = "#3aa856"; LEAF_D = "#23793b"; LEAF_L = "#7ed07f"; CREAM = "#fff2c8"; PEACH = "#ffe1d2"; WOOD = "#d99a5b"; WOOD_D = "#b0723a"; AQUA = "#5cc8d8"
GLOVE = "#fffaf0"


def _ol(sh, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{sh}</g>'


def _limb(d, col, ln, w=22): return f'<path d="{d}" stroke="{ln}" stroke-width="{w + 14}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def _glove(x, y, ln, r=25): return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GLOVE}" stroke="{ln}" stroke-width="7"/><path d="M{x - 8} {y + 6} v10 M{x + 6} {y + 6} v10" stroke="#d9cbb5" stroke-width="5" stroke-linecap="round"/>')


def brush(pid, col=AQUA, paste=False):
    """A toothbrush lying flat, its bristles up: the head at (0, 0), the handle to the right."""
    p = f'<path d="M-34 -34 q8 -20 20 -8 q8 -18 20 -4 q12 -12 22 10Z" fill="#fff" stroke="#8cc9e8" stroke-width="5" stroke-linejoin="round"/>' if paste else ""
    return (f'<g id="{pid}"><path d="M-36 0 H52 C90 0 100 10 140 10 H246" stroke="#1f6d7d" stroke-width="32" stroke-linecap="round" fill="none"/><path d="M-36 0 H52 C90 0 100 10 140 10 H246" stroke="{col}" stroke-width="19" stroke-linecap="round" fill="none"/>'
            + "".join(f'<rect x="{x}" y="-36" width="13" height="28" rx="4" fill="{c}" stroke="#1f6d7d" stroke-width="3"/>' for x, c in ((-42, "#fff"), (-27, "#bdeffb"), (-12, "#fff"), (3, "#bdeffb"), (18, "#fff"), (33, "#bdeffb"))) + p
            + '<path d="M160 6 H232" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/></g>')


def _teeth(x0, x1, y, h, n, up=True):
    w = (x1 - x0) / n
    return "".join(f'<rect x="{x0 + k * w:.1f}" y="{y}" width="{w - 2:.1f}" height="{h}" rx="6" fill="#fff" stroke="#d9e4ee" stroke-width="2.5"/>' for k in range(n))


def _face(pid, ey, ln, skin, iris, ex=50, r=40, mw=52, cheeks="#ff8fb1", my=72):
    """Eyes at (+-ex, ey), the mouth `my` below them."""
    m = ey + my; M = f"M{-mw} {m} Q0 {m + 12} {mw} {m}"
    gw = mw + 16
    return (eye(f"{pid}-eyeL", -ex, ey, r, iris=iris, lid=skin) + eye(f"{pid}-eyeR", ex, ey, r, iris=iris, lid=skin)
            + f'<path id="{pid}-browL" d="M{-ex - 30} {ey - r - 14} q28 -18 56 -4" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + f'<path id="{pid}-browR" d="M{ex + 30} {ey - r - 14} q-28 -18 -56 -4" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="{-ex - 32}" cy="{ey + 52}" rx="19" ry="12" fill="{cheeks}" opacity=".85"/><ellipse cx="{ex + 32}" cy="{ey + 52}" rx="19" ry="12" fill="{cheeks}" opacity=".85"/>'
            + f'<g id="{pid}-smile"><path d="M{-mw + 6} {m - 2} Q0 {m + 40} {mw - 6} {m - 2}" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
            + f'<g id="{pid}-jaw" opacity="0"><path d="{M} Q{mw - 6} {m + 62} 0 {m + 64} Q{-mw + 6} {m + 62} {-mw} {m}Z" fill="#8a2438" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
              f'<path d="M{-mw + 8} {m + 5} Q0 {m + 15} {mw - 8} {m + 5} L{mw - 13} {m + 19} Q0 {m + 27} {-mw + 13} {m + 19}Z" fill="#fff"/><ellipse cx="0" cy="{m + 51}" rx="26" ry="11" fill="#ff8fa3"/></g>'
            + f'<g id="{pid}-frown" opacity="0"><path d="M-26 {m + 18} Q0 {m - 2} 26 {m + 18}" stroke="{ln}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
            + f'<g id="{pid}-grin" opacity="0"><clipPath id="{pid}-gc"><path d="M{-gw} {m - 8} Q0 {m + 8} {gw} {m - 8} Q{gw - 4} {m + 62} 0 {m + 66} Q{-gw + 4} {m + 62} {-gw} {m - 8}Z"/></clipPath>'
              f'<path d="M{-gw} {m - 8} Q0 {m + 8} {gw} {m - 8} Q{gw - 4} {m + 62} 0 {m + 66} Q{-gw + 4} {m + 62} {-gw} {m - 8}Z" fill="#8a2438" stroke="{ln}" stroke-width="16" stroke-linejoin="round"/>'
              f'<g clip-path="url(#{pid}-gc)"><rect x="{-gw}" y="{m - 12}" width="{2 * gw}" height="90" fill="#8a2438"/>{_teeth(-gw + 2, gw - 2, m - 12, 42, 6)}{_teeth(-gw + 14, gw - 14, m + 34, 40, 5)}</g></g>')


def _brusharm(pid, m, sx, sy, limb, ln, col):
    """The right arm bent up, the toothbrush across the mouth (head at the mouth's middle), and the foam."""
    foam = "".join(f'<circle cx="{x}" cy="{m + y}" r="{r}" fill="#fff" stroke="#bfe6f5" stroke-width="3"/>' for x, y, r in ((-50, 30, 13), (-32, 48, 16), (-8, 56, 14), (16, 54, 17), (-62, 12, 9), (40, 42, 12)))
    hx, hy = 196, m + 40
    return (f'<g id="{pid}-foam" opacity="0">{foam}</g>'
            f'<g id="{pid}-ab" opacity="0"><g id="{pid}-abm">{_limb(f"M{sx} {sy} C{sx + 24} {max(sy, hy) + 96} {hx + 46} {hy + 104} {hx} {hy}", limb, ln)}<g transform="translate(0 {m + 22}) rotate(4)">{brush(pid + "-tb", col)}</g>{_glove(hx, hy - 4, ln)}</g></g>')


def _rig(pid, back, body, ey, ln, skin, iris, limb, shoe, sh=(118, -215), hip=-92, lx=42, tb=AQUA, extra="", hand_l="", hand_r="", **fk):
    sx, sy = sh; my = fk.get("my", 72)
    legs = "".join(_limb(f"M{s * lx} {hip} L{s * (lx + 4)} -26", limb, ln) + f'<path d="M{s * (lx - 18)} -2 Q{s * (lx - 20)} -36 {s * (lx + 8)} -36 Q{s * (lx + 52)} -34 {s * (lx + 54)} -2Z" fill="{shoe}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
                   f'<path d="M{s * (lx - 16)} -4 H{s * (lx + 52)}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' for s in (-1, 1))
    def arm(s, aid, held): return f'<g id="{pid}-{aid}">{_limb(f"M{s * sx} {sy} C{s * (sx + 52)} {sy + 8} {s * (sx + 62)} {sy + 50} {s * (sx + 54)} {sy + 96}", limb, ln)}{held}{_glove(s * (sx + 54), sy + 102, ln)}</g>'
    hand_r = f'<g id="{pid}-hb" opacity="0"><g transform="translate({sx + 54} {sy + 102}) rotate(200) translate(-165 -8)">{brush(pid + "-hbb", tb)}</g></g>' + hand_r
    return (f'<g id="{pid}"><ellipse cx="0" cy="4" rx="120" ry="15" fill="#5a2a10" opacity=".16"/><g id="{pid}-body">{legs}{back}{arm(-1, "al", hand_l)}{arm(1, "ar", hand_r)}{body}'
            + _face(pid, ey, ln, skin, iris, **fk) + extra + _brusharm(pid, ey + my, sx, sy, limb, ln, tb) + '</g></g>')


def _leafcap(y, s=1.0, ln=LEAF_D):
    lv = "".join(f'<path d="M0 0 C{-26} {-20} {-30} {-74} 0 {-112} C30 {-74} 26 {-20} 0 0Z" transform="rotate({a}) scale({k})"/>' for a, k in ((-104, .95), (104, .95), (-66, 1.02), (66, 1.02), (-28, .8), (28, .8)))
    st = '<path d="M-9 0 C-12 -50 0 -78 20 -96 L36 -82 C18 -66 12 -40 12 0Z"/>'
    vein = "".join(f'<path d="M0 -14 V-82" transform="rotate({a})" stroke="{LEAF_L}" stroke-width="6" stroke-linecap="round"/>' for a in (-104, 104, -66, 66))
    return f'<g transform="translate(0 {y}) scale({s})">{_ol(st + lv, ln)}<g fill="{LEAF_D}">{st}</g><g fill="{LEAF}">{lv}</g>{vein}</g>'


def pip(pid):
    d = "M0 -62 C-46 -66 -96 -150 -128 -226 C-158 -300 -140 -398 -58 -408 C-30 -411 -14 -404 0 -398 C14 -404 30 -411 58 -408 C140 -398 158 -300 128 -226 C96 -150 46 -66 0 -62Z"; ln = "#8f1526"
    seed = lambda x, y, a=0: f'<ellipse cx="{x}" cy="{y}" rx="6" ry="10" fill="#ffe08a" stroke="#c42336" stroke-width="2.5" transform="rotate({a} {x} {y})"/>'
    body = (_ol(f'<path d="{d}"/>', ln, 9) + f'<path d="{d}" fill="#ee3348"/>'
            f'<path d="M128 -226 C96 -150 46 -66 0 -62 C-20 -64 -42 -80 -62 -108 C20 -96 84 -160 104 -240 C118 -300 116 -360 98 -398 C146 -368 150 -290 128 -226Z" fill="#c8203a" opacity=".55"/>'
            f'<ellipse cx="-104" cy="-346" rx="17" ry="34" fill="#fff" opacity=".4" transform="rotate(20 -104 -346)"/>'
            + "".join(seed(*q) for q in ((-60, -376, 10), (62, -376, -10), (0, -368), (-116, -290, 8), (118, -292, -8), (-98, -196, 20), (98, -196, -20), (-46, -126, 20), (46, -126, -20), (0, -96), (-70, -158, 20), (70, -158, -20))))
    return _rig(pid, "", body, -294, ln, "#ee3348", "#6b3a18", "#4fb765", SUN, sh=(112, -224), hip=-84, lx=34, tb=AQUA, extra=_leafcap(-400), cheeks="#ff9db4")


def _crown(ln, spots=True):
    cs = ((-112, -352, 56), (112, -352, 56), (-88, -416, 62), (88, -416, 62), (0, -452, 74), (-46, -370, 66), (46, -370, 66), (-132, -392, 40), (132, -392, 40))
    sh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in cs)
    return (_ol(sh, ln, 9) + f'<g fill="{LEAF}">{sh}</g>' + "".join(f'<circle cx="{x - r * .2:.0f}" cy="{y - r * .25:.0f}" r="{r * .55:.0f}" fill="#58c26c"/>' for x, y, r in cs[:5])
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{LEAF_L}"/>' for x, y in ((-100, -440), (-70, -452), (-14, -496), (16, -484), (84, -452), (104, -434), (-126, -372), (124, -372), (0, -462)))
            + f'<path d="M-96 -330 q20 18 44 4 q24 20 52 4 q26 18 52 -4 q22 14 44 -4" stroke="{LEAF_D}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>')


def kiko(pid):
    d = "M-84 -350 C-88 -250 -100 -170 -94 -110 Q-88 -68 0 -66 Q88 -68 94 -110 C100 -170 88 -250 84 -350Z"; ln = "#1f6b38"
    body = (_ol(f'<path d="{d}"/>', ln, 9) + f'<path d="{d}" fill="#c9ec9b"/><path d="M84 -340 C88 -250 100 -170 94 -110 Q88 -68 0 -66 Q-30 -67 -52 -74 C40 -76 62 -110 58 -180 C55 -240 54 -290 52 -340Z" fill="#a3d672" opacity=".75"/>'
            f'<path d="M-66 -120 v-34 M-46 -104 v-20" stroke="#a3d672" stroke-width="8" stroke-linecap="round"/><g transform="translate(0 -28)">' + _crown(ln) + '</g>')
    return _rig(pid, "", body, -258, ln, "#c9ec9b", "#2f8a3c", "#8fd06a", "#9b6bdf", sh=(92, -190), hip=-84, lx=36, tb="#ff9f43", ex=44, r=37, mw=46, my=68)


def nana(pid):
    d = "M-58 -452 C-50 -466 -20 -470 -12 -456 C4 -400 64 -350 92 -266 C116 -190 92 -104 30 -70 C4 -58 -22 -64 -34 -76 C-96 -120 -112 -230 -92 -312 C-82 -356 -62 -400 -58 -452Z"; ln = "#a06a10"
    body = (_ol(f'<path d="{d}"/>', ln, 9) + f'<path d="{d}" fill="#ffd83d"/><path d="M92 -266 C116 -190 92 -104 30 -70 C4 -58 -22 -64 -34 -76 C40 -84 74 -160 62 -236 C52 -300 10 -350 -12 -400 L-10 -450 C6 -398 64 -350 92 -266Z" fill="#f2b51f" opacity=".7"/>'
            f'<path d="M-60 -446 C-62 -480 -58 -496 -52 -502 L-22 -498 C-18 -484 -14 -470 -10 -452 Q-34 -462 -60 -446Z" fill="#8a6a2a" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-74 -330 q-16 60 -8 110" stroke="#fff3a8" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>')
    return _rig(pid, "", body, -268, ln, "#ffd83d", "#2f7fd0", "#e0a83a", "#ff7fb0", sh=(94, -206), hip=-84, lx=34, tb="#ff6f91", ex=43, r=37, mw=44, my=68)


def grandma(pid):
    d = "M0 -462 C-64 -462 -84 -404 -88 -350 C-94 -290 -146 -250 -148 -170 C-150 -98 -84 -64 0 -64 C84 -64 150 -98 148 -170 C146 -250 94 -290 88 -350 C84 -404 64 -462 0 -462Z"; ln = "#5d7a1c"
    shawl = f'<path d="M-112 -258 Q0 -196 112 -258 Q152 -210 148 -160 Q60 -104 0 -150 Q-60 -104 -148 -160 Q-152 -210 -112 -258Z" fill="#b79af0" stroke="#6a4bb0" stroke-width="8" stroke-linejoin="round"/>' + \
        "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#efe6ff"/>' for x, y in ((-104, -196), (-62, -172), (-20, -184), (22, -184), (64, -172), (106, -196))) + '<circle cx="0" cy="-206" r="15" fill="#ffd23f" stroke="#6a4bb0" stroke-width="7"/>'
    hair = _ol('<circle cx="-58" cy="-428" r="26"/><circle cx="-26" cy="-452" r="30"/><circle cx="14" cy="-456" r="30"/><circle cx="52" cy="-434" r="28"/><circle cx="0" cy="-500" r="32"/>', "#a9a3b8", 7) + \
        '<g fill="#f6f3fb"><circle cx="-58" cy="-428" r="26"/><circle cx="-26" cy="-452" r="30"/><circle cx="14" cy="-456" r="30"/><circle cx="52" cy="-434" r="28"/><circle cx="0" cy="-500" r="32"/></g>' + \
        f'<path d="M18 -526 C40 -560 84 -560 96 -536 C74 -516 40 -512 18 -526Z" fill="{LEAF}" stroke="{LEAF_D}" stroke-width="7" stroke-linejoin="round"/>'
    body = (_ol(f'<path d="{d}"/>', ln, 9) + f'<path d="{d}" fill="#cfe06a"/><path d="M88 -350 C94 -290 146 -250 148 -170 C150 -98 84 -64 0 -64 C90 -80 112 -170 84 -240 C60 -290 62 -380 50 -446 C80 -424 84 -396 88 -350Z" fill="#a9c244" opacity=".6"/>' + hair + shawl)
    glasses = '<g fill="#fff" fill-opacity=".14" stroke="#7a4bb0" stroke-width="8"><circle cx="-43" cy="-366" r="40"/><circle cx="43" cy="-366" r="40"/></g><path d="M-6 -370 Q0 -378 6 -370" stroke="#7a4bb0" stroke-width="8" fill="none"/>'
    tube = f'<g id="{pid}-tube" opacity="0" transform="translate(-182 -98)">{tube_art()}</g>'
    return _rig(pid, "", body, -366, ln, "#cfe06a", "#5b3413", "#a9c244", "#7a4bb0", sh=(132, -204), hip=-84, lx=52, ex=43, r=31, mw=34, my=54, extra=glasses, hand_l=tube)


def tube_art(pid="tube"):
    """A toothpaste tube, the nozzle down at (0, 0)... held upside down, squeezed from the top."""
    return (f'<g transform="translate(0 0)"><path d="M-30 -8 L-46 -124 H46 L30 -8Z" fill="#fff" stroke="#2c8fb0" stroke-width="8" stroke-linejoin="round"/><path d="M-40 -78 L-34 -38 H34 L40 -78Z" fill="{AQUA}"/>'
            f'<path d="M0 -72 l6 12 13 1 -10 8 4 12 -13 -7 -13 7 4 -12 -10 -8 13 -1Z" fill="#fff"/><rect x="-52" y="-142" width="104" height="22" rx="6" fill="#2c8fb0"/><rect x="-17" y="-10" width="34" height="26" rx="6" fill="#ff7f6b" stroke="#a83c34" stroke-width="6"/></g>')


for _n, _f in (("pip", pip), ("kiko", kiko), ("nana", nana), ("grandma", grandma)):
    art2.RIGS[_n] = dict(build=_f, neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 5), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
kit.PT.update({"pip": {"head": (0, -290), "mouth": (0, -205), "body": (0, -220), "top": (0, -510), "feet": (0, 0), "all": (0, -250)},
               "kiko": {"head": (0, -270), "mouth": (0, -170), "body": (0, -200), "top": (0, -558), "feet": (0, 0), "all": (0, -270)},
               "nana": {"head": (0, -270), "mouth": (0, -180), "body": (0, -200), "top": (0, -505), "feet": (0, 0), "all": (0, -250)},
               "grandma": {"head": (0, -350), "mouth": (0, -290), "body": (0, -220), "top": (0, -560), "feet": (0, 0), "all": (0, -270)}})
kit.BOX.update({"pip": (-210, 210, -515), "kiko": (-190, 190, -558), "nana": (-180, 180, -505), "grandma": (-215, 215, -560)})
SHOULDER = {"pip": (112, -224), "kiko": (92, -190), "nana": (94, -206), "grandma": (132, -204)}


# ---- moves (who = the actor's id, which is also its kind)
def ARM(at, who, side, deg, d=.35, kind=None):
    """Lift an arm outwards: deg 0 = down, 90 = out, 150 = up."""
    x, y = SHOULDER[kind or who]; s = 1 if side == "r" else -1
    return ("to", at, f"#{{p}}{who}-a{side}", {"rotation": -s * deg, "svgOrigin": f"{s * x} {y}", "duration": d, "ease": "back.out(1.5)"}, f"{who} lifts an arm")


def WAVE(at, who, side="r", bl=60 / 112, n=4, kind=None):
    """An arm up and waving, a wave a beat."""
    x, y = SHOULDER[kind or who]; s = 1 if side == "r" else -1; o = f"{s * x} {y}"
    return [("fromto", at, f"#{{p}}{who}-a{side}", {"rotation": -s * 110, "svgOrigin": o}, {"rotation": -s * 150, "duration": bl / 2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} waves")]


def GRIN(at, who, on=True): return ("to", at, f"#{{p}}{who}-grin", {"opacity": 1 if on else 0, "duration": .05}, f"{who} smiles with all the teeth")


def BRUSH(at, who, foam=True, n=40, d=.24, amp=17):
    """The bent arm with the toothbrush comes up and the brush goes round in small circles over the teeth."""
    p = f"#{{p}}{who}"
    out = [("to", at, f"{p}-ar", {"opacity": 0, "duration": .01}, ""), ("to", at, f"{p}-ab", {"opacity": 1, "duration": .01}, f"{who} brushes"), GRIN(at, who),
           ("fromto", at, f"{p}-abm", {"x": -amp}, {"x": amp, "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""),
           ("fromto", at, f"{p}-ab", {"y": 0}, {"y": -amp * .8, "duration": d, "delay": d / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
    if foam: out.append(("to", at, f"{p}-foam", {"opacity": 1, "duration": .6}, ""))
    return out


def HOLD(at, who):
    """The right arm up with the toothbrush held high."""
    return [("to", at, f"#{{p}}{who}-hb", {"opacity": 1, "duration": .01}, ""), ARM(at, who, "r", 110)]


def LEAP(who, at, amp=80, n=1): return ("to", at, "#{p}" + who, {"y": f"-={amp}", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, f"{who} jumps")


# ================================================================== places
def _grad(gid, c0, c1): return f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs>'


def _cloud(x, y, s=1, o=.95): return f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity="{o}"><ellipse rx="110" ry="36"/><circle cx="-40" cy="-22" r="42"/><circle cx="24" cy="-34" r="52"/></g>'


def _stars(seed, n, x0, x1, y0, y1):
    r = random.Random(seed)
    return "".join(f'<path d="M0 -9 L2.5 -2.5 L9 0 L2.5 2.5 L0 9 L-2.5 2.5 L-9 0 L-2.5 -2.5Z" fill="#fff6c8" opacity="{r.uniform(.5, 1):.2f}" transform="translate({r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f}) scale({r.uniform(.6, 1.5):.2f})"/>' for _ in range(n))


def _moon(x, y, r=70): return f'<circle cx="{x}" cy="{y}" r="{r * 1.5:.0f}" fill="#fff6c8" opacity=".16"/><path d="M{x + r * .35:.0f} {y - r} A{r} {r} 0 1 0 {x + r * .35:.0f} {y + r} A{r * 1.25:.0f} {r * 1.25:.0f} 0 0 1 {x + r * .35:.0f} {y - r}Z" fill="#fff0b0"/>'


def _bath(p, night=False):
    w0, w1 = ("#56508c", "#7d6ba6") if night else ("#fff2c8", "#ffe1d2"); tile = "#8b7fb8" if night else "#fff"; line = "#655a97" if night else "#f4c9ae"
    far = (_grad(p + "w", w0, w1) + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}w)"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="92" height="92" rx="10" fill="{tile}" opacity="{.9 if (x // 100 + y // 100) % 2 else .6}" stroke="{line}" stroke-width="3"/>' for x in range(-600, 2500, 100) for y in range(400, 700, 100)))
    sky = ("#252457", "#4b4690") if night else ("#8fd8ff", "#e8f9ff")
    inside = (_moon(300, 190, 54) + _stars(3, 16, 150, 480, 110, 330)) if night else (f'<circle cx="250" cy="190" r="48" fill="{SUN}"/><circle cx="250" cy="190" r="72" fill="{SUN}" opacity=".25"/>' + _cloud(400, 250, .6))
    hill = "#3c4a7c" if night else "#9fdc8a"
    far += (_grad(p + "k", *sky) + f'<clipPath id="{p}wc"><rect x="130" y="80" width="370" height="290" rx="24"/></clipPath><g clip-path="url(#{p}wc)"><rect x="130" y="80" width="370" height="290" fill="url(#{p}k)"/><ellipse cx="260" cy="390" rx="260" ry="70" fill="{hill}"/>{inside}</g>'
            f'<rect x="130" y="80" width="370" height="290" rx="24" fill="none" stroke="#fff" stroke-width="22"/><path d="M315 80 V370" stroke="#fff" stroke-width="12"/>'
            f'<path d="M104 60 H526 V110 Q490 150 455 112 Q420 150 385 112 Q350 150 315 112 Q280 150 245 112 Q210 150 175 112 Q140 150 104 110Z" fill="{"#c76a86" if night else "#ff8f8f"}"/><rect x="110" y="372" width="410" height="24" rx="10" fill="#fff"/>'
            f'<rect x="690" y="70" width="560" height="330" rx="60" fill="{"#b6a9e0" if night else "#d3f3f7"}" stroke="{WOOD}" stroke-width="24"/><path d="M760 320 L960 110 M840 350 L1080 110" stroke="#fff" stroke-width="22" stroke-linecap="round" opacity=".5"/>'
            f'<rect x="1440" y="150" width="330" height="16" rx="8" fill="{WOOD_D}"/><path d="M1480 158 h120 v190 q-60 18 -120 0Z" fill="#ff9f8f"/><path d="M1480 300 h120" stroke="#fff" stroke-width="14"/><path d="M1626 158 h110 v150 q-55 16 -110 0Z" fill="#8fd6a0"/><path d="M1626 262 h110" stroke="#fff" stroke-width="14"/>')
    if night: far += f'<circle cx="970" cy="20" r="210" fill="#ffe6a0" opacity=".2"/>'
    cup = f'<g transform="translate(1180 560)"><path d="M-10 -40 L-34 -140 M12 -40 L34 -146" stroke="{AQUA}" stroke-width="13" stroke-linecap="round"/><path d="M14 -40 L30 -130" stroke="#ff9f43" stroke-width="13" stroke-linecap="round"/><path d="M-42 -84 L-32 0 H32 L42 -84Z" fill="#fff" stroke="#e7b79b" stroke-width="6"/><circle cx="0" cy="-42" r="14" fill="#ee3348"/></g>'
    mid = (f'<rect x="560" y="556" width="820" height="34" rx="14" fill="#fff" stroke="#e7b79b" stroke-width="6"/><rect x="590" y="590" width="760" height="170" rx="12" fill="{"#8f78b8" if night else "#ffc9a8"}"/>'
           + "".join(f'<rect x="{x}" y="610" width="230" height="130" rx="14" fill="{"#a08bc8" if night else "#ffd9bf"}"/><circle cx="{x + 115}" cy="640" r="10" fill="{WOOD_D}"/>' for x in (612, 856, 1100))
           + f'<path d="M800 556 q0 -12 20 -12 h300 q20 0 20 12Z" fill="#e6f6fa" stroke="#b5d5df" stroke-width="5"/><path d="M970 546 v-60 q0 -34 -36 -34 q-30 0 -30 30" stroke="#a9bcc8" stroke-width="18" fill="none" stroke-linecap="round"/>' + cup
           + f'<g transform="translate(690 556)"><rect x="-26" y="-70" width="52" height="70" rx="12" fill="#a8e0b4" stroke="#57a868" stroke-width="5"/><path d="M0 -70 v-22 h24" stroke="#57a868" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    f0, f1 = ("#5f5590", "#6f649f") if night else ("#bfe9ee", "#e9fbfd")
    rows = ((720, 54), (774, 72), (846, 96), (942, 128), (1070, 170), (1240, 220))
    near = (f'<rect x="-600" y="720" width="3120" height="1300" fill="{f0}"/>' + "".join(f'<rect x="{x}" y="{y}" width="160" height="{h}" fill="{f1}"/>' for q, (y, h) in enumerate(rows) for x in range(-600 + 160 * (q % 2), 2500, 320))
            + f'<rect x="-600" y="700" width="3120" height="26" fill="{"#443b70" if night else "#fff"}"/><ellipse cx="960" cy="880" rx="640" ry="84" fill="{"#a06f9a" if night else "#ffb6a3"}"/><ellipse cx="960" cy="880" rx="570" ry="66" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="26 20" opacity=".8"/>')
    if night: near += f'<rect x="-600" y="-900" width="3120" height="2900" fill="#2a1f5c" opacity=".1"/>'
    return far, mid, near


def _crate(x, y, kind, s=1.0):
    r = random.Random(int(x) + len(kind)); it = ""
    for row in range(2):
        for k in range(5 - row):
            cx = -96 + k * 48 + row * 24 + r.uniform(-3, 3); cy = -64 - row * 34
            if kind == "apple": it += f'<circle cx="{cx:.0f}" cy="{cy}" r="27" fill="#f2554f" stroke="#b02a2f" stroke-width="5"/><path d="M{cx:.0f} {cy - 24} q4 -12 12 -12" stroke="#7a4a22" stroke-width="5" fill="none"/><circle cx="{cx - 9:.0f}" cy="{cy - 8}" r="6" fill="#fff" opacity=".6"/>'
            if kind == "orange": it += f'<circle cx="{cx:.0f}" cy="{cy}" r="27" fill="#ffa23a" stroke="#d0721a" stroke-width="5"/><circle cx="{cx - 9:.0f}" cy="{cy - 8}" r="6" fill="#fff" opacity=".6"/>'
            if kind == "carrot": it += f'<path d="M{cx - 17:.0f} {cy - 20} Q{cx:.0f} {cy - 30} {cx + 17:.0f} {cy - 20} L{cx:.0f} {cy + 40}Z" fill="#ff8f3a" stroke="#c9621a" stroke-width="5" stroke-linejoin="round"/><path d="M{cx:.0f} {cy - 26} l-12 -26 M{cx:.0f} {cy - 26} v-32 M{cx:.0f} {cy - 26} l12 -26" stroke="{LEAF}" stroke-width="7" stroke-linecap="round"/>'
            if kind == "lettuce": it += f'<circle cx="{cx:.0f}" cy="{cy}" r="29" fill="#9bdc6a" stroke="#5a9e35" stroke-width="5"/><path d="M{cx - 14:.0f} {cy + 6} q14 -26 28 0" stroke="#5a9e35" stroke-width="5" fill="none"/>'
            if kind == "plum": it += f'<circle cx="{cx:.0f}" cy="{cy}" r="26" fill="#9b6bdf" stroke="#6338a8" stroke-width="5"/><circle cx="{cx - 9:.0f}" cy="{cy - 8}" r="6" fill="#fff" opacity=".6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{it}<rect x="-132" y="-52" width="264" height="60" rx="8" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="6"/><path d="M-126 -22 H126" stroke="{WOOD_D}" stroke-width="5"/></g>'


def _stall(x, y, c, crates, s=1.0, night=False):
    aw = "".join(f'<path d="M{-260 + k * 65} -400 h65 l8 96 q-36 42 -74 0Z" fill="{c if k % 2 == 0 else "#fffaf0"}"/>' for k in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-244" y="-400" width="18" height="400" fill="{WOOD_D}"/><rect x="226" y="-400" width="18" height="400" fill="{WOOD_D}"/><rect x="-236" y="-320" width="472" height="200" fill="{"#6b4a5e" if night else "#f7d7a8"}"/>'
            + _crate(-112, -118, crates[0], .8) + _crate(112, -118, crates[1], .8) + f'<rect x="-262" y="-124" width="524" height="124" rx="10" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="6"/><path d="M-262 -62 H262" stroke="{WOOD_D}" stroke-width="5"/>{aw}<rect x="-272" y="-416" width="544" height="24" rx="10" fill="{c}"/></g>')


def _bunting(y, cols, night=False):
    o = f'<path d="M-600 {y} Q-200 {y + 90} 200 {y} T1000 {y} T1800 {y} T2600 {y}" stroke="{"#ffe9b0" if night else "#fff"}" stroke-width="6" fill="none"/>'
    for k in range(40):
        x = -560 + k * 80; u = (x + 600) / 800; v = u % 1; dy = 180 * v * (1 - v) * (1 if int(u) % 2 == 0 else -1)
        yy = y + dy
        o += (f'<circle cx="{x}" cy="{yy + 18:.0f}" r="26" fill="#ffe08a" opacity=".3"/><circle cx="{x}" cy="{yy + 18:.0f}" r="12" fill="#fff0b0"/>' if night else f'<path d="M{x - 24} {yy:.0f} h48 l-24 50Z" fill="{cols[k % len(cols)]}"/>')
    return o


def _market(p, night=False):
    sky = ("#3a2f74", "#e58a86") if night else ("#8fd8ff", "#fff3d0"); h1, h2 = ("#6b5a8c", "#57497c") if night else ("#b5e59a", "#93d47c")
    far = (_grad(p + "s", *sky) + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/>' + ((_moon(1560, 130, 66) + _stars(8, 50, -500, 2400, -300, 300)) if night else (f'<circle cx="1560" cy="130" r="82" fill="{SUN}"/><circle cx="1560" cy="130" r="122" fill="{SUN}" opacity=".25"/>' + _cloud(520, 130) + _cloud(1120, 70, .7)))
           + f'<path d="M-600 560 C-100 420 500 540 960 470 S1900 420 2520 540 V800 H-600Z" fill="{h1}"/><path d="M-600 620 C0 540 700 620 1200 560 S2100 560 2520 620 V800 H-600Z" fill="{h2}"/>')
    mid = (_stall(-180, 720, "#ff7f6b", ("carrot", "lettuce"), .95, night) + _stall(440, 720, "#ff7f6b", ("apple", "orange"), .95, night) + _stall(1480, 720, "#4fb7a5", ("lettuce", "carrot"), .95, night) + _stall(2100, 720, "#4fb7a5", ("plum", "apple"), .95, night)
           + _stall(960, 712, "#ffb93a", ("orange", "plum"), .9, night) + _bunting(150, ("#ff7f6b", SUN, "#3aa856", "#5cc8d8", "#ff9db4"), night))
    g0, g1 = ("#8a6a8e", "#9a7a9a") if night else ("#f6d6a4", "#fbe5c0")
    near = (f'<rect x="-600" y="712" width="3120" height="1300" fill="{g0}"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .2:.0f}" fill="{g1}"/>' for x, y, w in ((-300, 770, 130), (40, 850, 160), (420, 770, 120), (700, 880, 170), (1060, 780, 130), (1400, 870, 170), (1760, 780, 130), (2100, 860, 160), (300, 960, 190), (1100, 980, 200), (1900, 970, 190), (-200, 980, 190)))
            + f'<rect x="-600" y="704" width="3120" height="14" fill="{"#6d5175" if night else "#e3b87c"}"/>')
    return far, mid, near


def _kitchen(p):
    far = (_grad(p + "w", "#fff2c8", "#ffe1d2") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}w)"/>' + "".join(f'<path d="M{x} -900 V700" stroke="#fff" stroke-width="26" opacity=".4"/>' for x in range(-580, 2500, 110))
           + _grad(p + "k", "#8fd8ff", "#eafaff") + f'<clipPath id="{p}kwin"><rect x="660" y="60" width="600" height="330" rx="26"/></clipPath><g clip-path="url(#{p}kwin)"><rect x="660" y="60" width="600" height="330" fill="url(#{p}k)"/><circle cx="830" cy="170" r="62" fill="{SUN}"/><circle cx="830" cy="170" r="94" fill="{SUN}" opacity=".25"/>{_cloud(1090, 170, .7)}<ellipse cx="960" cy="410" rx="420" ry="80" fill="#9fdc8a"/></g>'
           f'<rect x="660" y="60" width="600" height="330" rx="26" fill="none" stroke="#fff" stroke-width="24"/><path d="M960 60 V390 M660 230 H1260" stroke="#fff" stroke-width="12"/>'
           f'<path d="M630 40 H1290 V100 Q1235 146 1180 102 Q1125 146 1070 102 Q1015 146 960 102 Q905 146 850 102 Q795 146 740 102 Q685 146 630 100Z" fill="#ff8f8f"/>'
           + "".join(f'<rect x="{x}" y="200" width="470" height="18" rx="8" fill="{WOOD}"/>' for x in (90, 1380)) + "".join(f'<g transform="translate({x} 200)"><path d="M-36 0 V-74 Q-36 -84 -26 -84 H26 Q36 -84 36 -74 V0Z" fill="{c}" stroke="#fff" stroke-width="6"/><rect x="-40" y="-98" width="80" height="18" rx="6" fill="{WOOD_D}"/></g>' for x, c in ((160, "#ff9db4"), (270, SUN), (380, "#8fd6a0"), (1460, AQUA), (1570, "#ffb07a"), (1680, "#c9b0f5")))
           + f'<g transform="translate(490 200)"><path d="M-30 0 L-38 -50 H38 L30 0Z" fill="#e8894f"/><path d="M0 -50 q-44 -20 -40 -60 q34 4 40 60 q-2 -60 10 -76 q24 30 -10 76 q16 -50 50 -44 q-4 36 -50 44" fill="{LEAF}"/></g>')
    mid = (f'<rect x="-600" y="480" width="3120" height="30" rx="8" fill="#fffaf0" stroke="#e7b79b" stroke-width="5"/><rect x="-600" y="510" width="3120" height="210" fill="#8fd6c0"/>'
           + "".join(f'<rect x="{x}" y="532" width="220" height="168" rx="14" fill="#a9e3d1" stroke="#6fbfa8" stroke-width="5"/><circle cx="{x + 190}" cy="616" r="10" fill="{WOOD_D}"/>' for x in range(-580, 2500, 250)) + _crate(1640, 480, "orange", .7) + _crate(240, 480, "apple", .7))
    near = (f'<rect x="-600" y="720" width="3120" height="1300" fill="#f3c48c"/>' + "".join(f'<path d="M-600 {y} H2520" stroke="#e0a566" stroke-width="5"/>' for y in (775, 840, 920, 1020, 1140)) + "".join(f'<path d="M{x} {y} v{h}" stroke="#e0a566" stroke-width="5"/>' for x, y, h in ((-200, 720, 55), (300, 775, 65), (700, 720, 55), (1100, 840, 80), (1500, 775, 65), (1900, 720, 55), (100, 840, 80), (600, 920, 100), (1700, 920, 100)))
            + f'<rect x="-600" y="708" width="3120" height="16" fill="#fff"/>')
    return far, mid, near


def _sunflower(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-10 -90 8 -150 0 -240" stroke="{LEAF_D}" stroke-width="16" fill="none"/><path d="M0 -80 C-50 -130 -90 -110 -100 -90 C-70 -60 -30 -60 0 -80 C40 -150 90 -140 104 -120 C80 -84 30 -74 0 -80Z" fill="{LEAF}"/>'
            + "".join(f'<ellipse cx="0" cy="-60" rx="20" ry="34" fill="{SUN}" stroke="#e8a000" stroke-width="4" transform="translate(0 -250) rotate({a})"/>' for a in range(0, 360, 30)) + '<circle cx="0" cy="-250" r="44" fill="#8a5a2a"/><circle cx="0" cy="-250" r="28" fill="#a8743f"/></g>')


def _garden(p):
    far = (_grad(p + "s", "#7fd0ff", "#fff6dc") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/><circle cx="360" cy="140" r="84" fill="{SUN}"/><circle cx="360" cy="140" r="126" fill="{SUN}" opacity=".25"/>' + _cloud(900, 110) + _cloud(1500, 170, .8) + _cloud(1950, 90, .7)
           + '<path d="M-600 540 C0 400 500 560 1000 480 S1900 440 2520 520 V800 H-600Z" fill="#b5e59a"/>'
           + f'<g transform="translate(1480 520)"><rect x="-120" y="-150" width="240" height="160" fill="#fffaf0" stroke="#e7b79b" stroke-width="5"/><path d="M-150 -140 L0 -260 L150 -140Z" fill="#ff7f6b"/><rect x="-28" y="-80" width="56" height="90" rx="26" fill="{WOOD}"/><circle cx="-76" cy="-90" r="20" fill="{AQUA}"/><circle cx="76" cy="-90" r="20" fill="{AQUA}"/></g>')
    mid = ('<path d="M-600 620 C100 560 800 640 1300 590 S2200 590 2520 620 V820 H-600Z" fill="#8fd470"/>' + "".join(f'<rect x="{x}" y="540" width="30" height="160" rx="12" fill="#fff" stroke="#e3d3bf" stroke-width="4"/>' for x in range(-580, 2500, 84)) + '<rect x="-600" y="580" width="3120" height="18" fill="#fff"/><rect x="-600" y="648" width="3120" height="18" fill="#fff"/>'
           + "".join(_sunflower(*q) for q in ((-240, 740, 1.1), (60, 730, 1.25), (250, 740, 1.0), (1700, 740, 1.05), (1880, 730, 1.3), (2120, 740, 1.1))))
    near = ('<rect x="-600" y="712" width="3120" height="1300" fill="#79c95c"/><path d="M-600 712 C0 690 1400 700 2520 712 V740 H-600Z" fill="#8fd970"/>' + "".join(f'<path d="M{x} {y} l-8 -24 M{x + 8} {y} v-30 M{x + 16} {y} l8 -24" stroke="#58a840" stroke-width="6" stroke-linecap="round"/>' for x, y in ((-300, 800), (100, 880), (420, 780), (620, 940), (980, 790), (1300, 900), (1560, 790), (1820, 880), (2200, 800)))
            + "".join(f'<g transform="translate({x} {y})">' + "".join(f'<circle cx="{13 * math.cos(a):.0f}" cy="{13 * math.sin(a):.0f}" r="9" fill="{c}"/>' for a in (0, 1.26, 2.51, 3.77, 5.03)) + f'<circle r="8" fill="{SUN}"/></g>' for x, y, c in ((40, 960, "#fff"), (260, 830, "#ff9db4"), (1680, 950, "#fff"), (1500, 850, "#ff9db4"), (1980, 950, "#ff9db4"), (-160, 900, "#ff9db4"))))
    return far, mid, near


SM_TOP, SM_BOT = 372, 640      # the gum lines of the giant smile


def _smile(p):
    """Right up close: Pip's own giant smile (red skin with seeds, both rows of teeth, the tongue). The middle six teeth are the front ones, the outer ones the back ones."""
    sd = "".join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="25" fill="#ffe08a" stroke="#c42336" stroke-width="5"/>' for x, y in ((130, 190), (420, 90), (780, 70), (1180, 80), (1540, 100), (1810, 210), (90, 800), (330, 960), (1640, 950), (1850, 800), (-200, 400), (2120, 420), (-120, 900), (2040, 900)))
    far = '<rect x="-600" y="-900" width="3120" height="2900" fill="#ee3348"/><path d="M1500 -900 H2520 V2000 H1200 C1800 1400 2000 300 1500 -900Z" fill="#c8203a" opacity=".4"/>' + sd + '<ellipse cx="60" cy="520" rx="110" ry="74" fill="#ff9db4" opacity=".9"/><ellipse cx="1860" cy="520" rx="110" ry="74" fill="#ff9db4" opacity=".9"/>'
    m = "M250 330 Q960 210 1670 330 C1660 640 1370 850 960 850 C550 850 260 640 250 330Z"
    def tooth(x, w, y, h, up):
        r = 30; d = (f"M{x} {y} H{x + w} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} H{x + r} Q{x} {y + h} {x} {y + h - r}Z" if up else f"M{x} {y} H{x + w} V{y - h + r} Q{x + w} {y - h} {x + w - r} {y - h} H{x + r} Q{x} {y - h} {x} {y - h + r}Z")
        return f'<path d="{d}" fill="#fffdf6" stroke="#cfdde8" stroke-width="6"/><path d="M{x + 20} {y + (26 if up else -26)} v{(h - 64) * (1 if up else -1)}" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M{x + w - 14} {y + (20 if up else -20)} v{(h - 50) * (1 if up else -1)}" stroke="#e6eef5" stroke-width="10" stroke-linecap="round"/>'
    up = "".join(tooth(x, 126, 290, 212 - int(abs(x + 63 - 960) ** 2 / 4200) * 1, True) for x in range(321, 1590, 128))
    lo = "".join(tooth(x, 118, 850, 196 + int(abs(x + 59 - 960) ** 2 / 2600), False) for x in range(480, 1430, 120))
    near = (f'<path d="{m}" fill="#8f1526" stroke="#8f1526" stroke-width="44" stroke-linejoin="round"/><clipPath id="{p}lips"><path d="{m}"/></clipPath><g clip-path="url(#{p}lips)"><path d="{m}" fill="#6e1a30"/><ellipse cx="960" cy="690" rx="300" ry="130" fill="#ff8fa3"/><path d="M960 590 V700" stroke="#e8708a" stroke-width="12" stroke-linecap="round"/>'
            f'{up}<path d="M200 200 H1720 V372 Q960 316 200 372Z" fill="#ff9aa8"/>{lo}<path d="M200 900 V560 Q560 782 960 782 T1720 560 V900Z" fill="#ff9aa8"/></g>')
    return far, "", near


art.BG.update({"f_bath": lambda p: _bath(p), "f_bath_eve": lambda p: _bath(p, True), "f_market": lambda p: _market(p), "f_market_eve": lambda p: _market(p, True), "f_kitchen": _kitchen, "f_garden": _garden, "f_smile": _smile})
art.PLACE.update({"f_bath": "the sunny bathroom", "f_bath_eve": "the bathroom at night", "f_market": "the farmers' market", "f_market_eve": "the market in the evening", "f_kitchen": "the kitchen", "f_garden": "the sunflower garden", "f_smile": "Pip's big smile, close up"})
