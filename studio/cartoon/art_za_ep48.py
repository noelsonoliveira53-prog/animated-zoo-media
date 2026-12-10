"""Pictures for za_ep48 "Who Is Standing Guard on the Sand Hill?" (Desert week, Dec 10 2026). Two new rigs (a meerkat standing upright and a
meerkat on four legs), new props and boards. No character, place or older prop is drawn differently (Sandy is art.py's calf, Mama art.py's camel,
Milo art.py's; the places are art_za_ep23's and art_za_ep27's; the sand hill is art_za_ep33's with a little dark hole added on its top).

Colours read on Dec 10 2026: "Meerkat coats can be gold, silver, orange or brown with dark patches of fur around the eyes." (Live Science, stored
copy); "They have dark patches around their eyes ..., as well as a dark tip on their tail." (PBS Nature, loaded live); "large eyes surrounded by
dark patches" (National Geographic Kids, loaded live). So: a golden-brown coat, a dark patch round the eye, a dark tail tip, small dark ears.
NOT drawn from a page: the lighter belly and face (a drawing choice), no stripes on the back (not read).

Kinds (rigs; side view facing right, feet at y = 0):
  "meerkat_up"   standing upright on its back legs, about 440 tall, the thin tail down to the ground behind it. Parts: -neck (head), -jaw, -eye,
                 -brow, -smile / -frown, -ear, -tail, -fl -fl2 (the two arms, hanging in front of the chest), -bl -bl2 (the feet).
  "meerkat_up2"  the same in a slightly lighter coat (the second guard, when they take turns).
  "meerkat"      on four legs, about 250 tall and 520 long with its tail. The same part names; -fl digs.
  "meerkat2/3"   the same in two more coat shades.
Props (drawn IN FRONT of the actors):
  guardhill(p, tone)  art_za_ep33.hill with a small dark hole on its top (x -70..70): a meerkat that stands behind the top looks as if it stood
                      in the hole; when it drops 240 it is gone behind the hill.
  stick(p)        a dry stick standing in the sand, about 300 tall, with two twigs. Anchored at its foot.
  cactus(p)       a little green barrel cactus with one arm and a pink flower, about 300 tall. Anchored at its foot.
  tallrock(p)     a tall grey rock standing up, about 300 tall. Anchored at its foot.
  mobboard(p)     board drawing: five meerkats together on a sand line (parts -m0 .. -m4), about 1400 wide; anchored at the ground line middle.
  guardboard(p)   board drawing: a little mound with one meerkat standing on it (part -g) and two meerkats below with their noses to the sand
                  (parts -a, -b), an eye sign over the guard (part -eye). About 1400 wide; anchored at the ground line middle.
  burrowboard(p)  picture board, 1300 x 760, anchored at its middle: a cut through the sand; on top the sun and the hot sand, a tunnel goes down
                  to a round room where two meerkats rest (parts -sun, -mk, -cool).
"""
import art, art2, kit
from art import eye, INK
import art_za_ep33 as A33

MK = {"fill": "#d9a860", "shade": "#c08e48", "light": "#f6e3bc", "line": "#6a4424", "far": "#c4944e", "patch": "#4a3020", "tip": "#3a2414", "ear": "#5a3a22"}
MK_B = dict(MK, fill="#e6bc7c", far="#d0a468", shade="#cfa260")
MK_C = dict(MK, fill="#cf9a58", far="#b98648", shade="#b78442")
MK_D = dict(MK, fill="#e0b070", far="#c89a5a", shade="#c8985a")


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _head(pid, c, hx, hy, r=58):
    """the head: round, a pointed snout to the right, a small dark ear, a dark patch round the eye. Centre hx hy."""
    ln = c["line"]
    snout = f"M{hx + 26} {hy - 30} C{hx + 76} {hy - 18} {hx + 104} {hy + 2} {hx + 110} {hy + 16} C{hx + 104} {hy + 30} {hx + 70} {hy + 38} {hx + 30} {hy + 34}Z"
    sh = f'<circle cx="{hx}" cy="{hy}" r="{r}"/><path d="{snout}"/>'
    ear = (f'<g id="{pid}-ear"><ellipse cx="{hx - 30}" cy="{hy - 40}" rx="17" ry="21" fill="{c["ear"]}" stroke="{ln}" stroke-width="7"/>'
           f'<ellipse cx="{hx - 29}" cy="{hy - 38}" rx="7" ry="10" fill="#8a6038"/></g>')
    return (ear + _ol(sh, ln, 8) + f'<circle cx="{hx}" cy="{hy}" r="{r}" fill="{c["fill"]}"/><path d="{snout}" fill="{c["fill"]}"/>'
            f'<path d="M{hx - 10} {hy + 30} C{hx + 30} {hy + 44} {hx + 80} {hy + 40} {hx + 106} {hy + 22} C{hx + 90} {hy + 8} {hx + 40} {hy + 6} {hx + 8} {hy + 14}Z" fill="{c["light"]}"/>'
            f'<ellipse cx="{hx + 26}" cy="{hy - 10}" rx="30" ry="25" fill="{c["patch"]}" transform="rotate(-12 {hx + 26} {hy - 10})"/>'
            f'<ellipse cx="{hx + 107}" cy="{hy + 12}" rx="12" ry="10" fill="{c["tip"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M{hx + 56} {hy + 34} q20 14 40 2 q-4 20 -20 20 q-16 0 -20 -22Z" fill="#c9667d" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>'
            + art2._mouth(pid, hx + 74, hy + 34, 34, ln, 5) + eye(f"{pid}-eye", hx + 28, hy - 10, 18, lid=c["patch"]) + art2._brow(pid, hx + 28, hy - 44, 30, ln, 6))


def meerkat_up(pid, c=MK):
    ln = c["line"]
    tail_d = "M-30 -70 C-70 -50 -120 -30 -176 -14 C-190 -10 -190 4 -174 4 C-110 -4 -60 -20 -16 -40Z"
    tail = (f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 6)}<path d="{tail_d}" fill="{c["fill"]}"/>'
            f'<path d="M-140 -22 C-160 -18 -186 -10 -176 2 C-160 4 -144 0 -128 -4Z" fill="{c["tip"]}"/></g>')

    def foot(x, far, name):
        col = c["far"] if far else c["fill"]
        sh = f'<ellipse cx="{x}" cy="-10" rx="40" ry="15"/>'
        return f'<g id="{pid}-{name}">{_ol(sh, ln, 6)}<ellipse cx="{x}" cy="-10" rx="40" ry="15" fill="{col}"/></g>'

    def arm(x, far, name):
        col = c["far"] if far else c["fill"]
        sh = f'<rect x="{x - 13}" y="-262" width="26" height="96" rx="13"/><ellipse cx="{x + 2}" cy="-166" rx="16" ry="12"/>'
        return (f'<g id="{pid}-{name}">{_ol(sh, ln, 6)}<rect x="{x - 13}" y="-262" width="26" height="96" rx="13" fill="{col}"/>'
                f'<ellipse cx="{x + 2}" cy="-166" rx="16" ry="12" fill="{c["tip"] if not far else col}"/></g>')
    body_sh = '<path d="M-58 -20 C-76 -120 -70 -260 -30 -320 C0 -350 50 -340 60 -300 C80 -200 78 -110 56 -20Z"/>'
    body = (_ol(body_sh, ln, 8) + f'<path d="M-58 -20 C-76 -120 -70 -260 -30 -320 C0 -350 50 -340 60 -300 C80 -200 78 -110 56 -20Z" fill="{c["fill"]}"/>'
            f'<path d="M14 -300 C52 -280 66 -200 62 -120 C58 -70 50 -40 44 -26 C20 -30 4 -60 2 -130 C0 -200 4 -260 14 -300Z" fill="{c["light"]}"/>')
    neck = f'<g id="{pid}-neck">' + _head(pid, c, 14, -366) + '</g>'
    sh = '<ellipse cx="0" cy="4" rx="110" ry="12" fill="#000" opacity=".13"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}{foot(-6, True, "bl2")}{arm(52, True, "fl2")}{body}{foot(26, False, "bl")}{arm(30, False, "fl")}{neck}</g></g>'


def meerkat(pid, c=MK):
    ln = c["line"]

    def leg(x, far, name):
        col = c["far"] if far else c["fill"]
        sh = f'<rect x="{x - 14}" y="-104" width="28" height="100" rx="12"/><ellipse cx="{x + 8}" cy="-7" rx="24" ry="11"/>'
        return (f'<g id="{pid}-{name}">{_ol(sh, ln, 6)}<rect x="{x - 14}" y="-104" width="28" height="100" rx="12" fill="{col}"/>'
                f'<ellipse cx="{x + 8}" cy="-7" rx="24" ry="11" fill="{c["tip"] if not far else col}"/></g>')
    far_legs = leg(-104, True, "bl2") + leg(70, True, "fl2"); near_legs = leg(-78, False, "bl") + leg(96, False, "fl")
    body_sh = '<ellipse cx="-4" cy="-128" rx="132" ry="54"/>'
    body = (_ol(body_sh, ln, 8) + f'<ellipse cx="-4" cy="-128" rx="132" ry="54" fill="{c["fill"]}"/>'
            f'<path d="M-124 -106 C-60 -78 50 -76 122 -104 C70 -84 -60 -84 -124 -106Z" fill="{c["light"]}"/>')
    tail_d = "M-124 -150 C-190 -170 -250 -190 -300 -226 C-312 -234 -324 -222 -314 -210 C-270 -160 -200 -124 -124 -112Z"
    tail = (f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 6)}<path d="{tail_d}" fill="{c["fill"]}"/>'
            f'<path d="M-268 -204 C-286 -214 -306 -232 -316 -220 C-314 -204 -294 -186 -274 -174Z" fill="{c["tip"]}"/></g>')
    neck = f'<g id="{pid}-neck">' + _head(pid, c, 150, -186, 54) + '</g>'
    sh = '<ellipse cx="0" cy="4" rx="180" ry="13" fill="#000" opacity=".13"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}<g>{far_legs}</g>{body}{near_legs}{neck}</g></g>'


_UP = dict(neck="14 -310", tail="-30 -50", ear="-16 -406", legs={"fl": 30, "bl": 26, "fl2": 52, "bl2": -6}, hip=-250, jaw=("y", 6), eyes=["eye"], brows=["brow"])
_FOUR = dict(neck="110 -160", tail="-124 -130", ear="120 -226", legs={"fl": 96, "bl": -78, "fl2": 70, "bl2": -104}, hip=-104, jaw=("y", 6), eyes=["eye"], brows=["brow"])
art2.RIGS["meerkat_up"] = dict(_UP, build=lambda p: meerkat_up(p))
art2.RIGS["meerkat_up2"] = dict(_UP, build=lambda p: meerkat_up(p, MK_B))
art2.RIGS["meerkat"] = dict(_FOUR, build=lambda p: meerkat(p, MK_C))
art2.RIGS["meerkat2"] = dict(_FOUR, build=lambda p: meerkat(p, MK_B))
art2.RIGS["meerkat3"] = dict(_FOUR, build=lambda p: meerkat(p, MK_D))
for _k in ("meerkat_up", "meerkat_up2"):
    kit.PT[_k] = {"head": (40, -366), "eye": (42, -376), "ears": (-16, -410), "body": (0, -180), "top": (14, -430), "tail": (-150, -10),
                  "legs": (0, -20), "feet": (0, 0), "all": (0, -220)}
    kit.BOX[_k] = (-190, 130, -430)
for _k in ("meerkat", "meerkat2", "meerkat3"):
    kit.PT[_k] = {"head": (170, -186), "eye": (178, -196), "ears": (120, -230), "body": (-4, -128), "top": (150, -246), "tail": (-280, -200),
                  "legs": (0, -50), "feet": (0, 0), "all": (0, -130)}
    kit.BOX[_k] = (-320, 264, -246)


# ------------------------------------------------------------------ props
def guardhill(p, tone="day"):
    fill, line, light, dark = A33.TONES[tone]
    h = A33.hill(p, tone)
    hole = (f'<ellipse cx="0" cy="-290" rx="92" ry="20" fill="{dark}" stroke="{line}" stroke-width="8"/>'
            f'<path d="M-92 -290 C-92 -262 92 -262 92 -290 C92 -270 -92 -270 -92 -290Z" fill="{fill}"/>'
            f'<path d="M-100 -284 C-60 -258 60 -258 100 -284" stroke="{line}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return h[:-4] + hole + '</g>'


def stick(p):
    B, D = "#a8743c", "#7a5024"
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="70" ry="10" fill="#000" opacity=".13"/>'
            f'<path d="M0 0 C-6 -100 8 -200 0 -300" stroke="{INK}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M2 -170 L54 -230 M-2 -90 L-46 -140" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 0 C-6 -100 8 -200 0 -300" stroke="{B}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M2 -170 L54 -230 M-2 -90 L-46 -140" stroke="{B}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-4 -40 q6 -30 0 -60 M4 -200 q-6 -30 0 -60" stroke="{D}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def cactus(p):
    G, D, L = "#4fb06a", "#2c8048", "#8fd9a0"
    body = "M-62 0 C-70 -120 -66 -250 0 -290 C66 -250 70 -120 62 0Z"
    arm = "M56 -120 H112 V-200"
    spines = "".join(f'<path d="M{x} {y} l{dx} -10" stroke="#fff6d8" stroke-width="5" stroke-linecap="round"/>'
                     for x, y, dx in ((-40, -60, -12), (-44, -140, -12), (-36, -220, -10), (0, -90, 0), (0, -180, 0), (0, -250, 0), (38, -60, 12), (42, -230, 10)))
    return (f'<g id="{p}"><ellipse cx="10" cy="4" rx="110" ry="12" fill="#000" opacity=".13"/>'
            f'<path d="{arm}" stroke="{INK}" stroke-width="58" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{arm}" stroke="{G}" stroke-width="42" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{body}" fill="{G}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-24 -20 C-30 -120 -26 -220 0 -270 M24 -20 C30 -120 26 -220 0 -270" stroke="{D}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M-44 -200 C-40 -240 -20 -262 -4 -270" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>{spines}'
            + "".join(f'<ellipse cx="0" cy="-306" rx="13" ry="22" fill="#ff8fb1" stroke="{INK}" stroke-width="5" transform="rotate({a} 0 -290)"/>' for a in (-50, 0, 50))
            + '<circle cx="0" cy="-292" r="10" fill="#ffd23f"/></g>')


def tallrock(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="110" ry="12" fill="#000" opacity=".13"/>'
            f'<path d="M-70 0 C-84 -90 -66 -230 -24 -296 C4 -320 46 -300 58 -250 C84 -160 86 -70 74 0Z" fill="#a9a7ae" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-40 -230 C-28 -270 0 -292 22 -290" stroke="#d2d0d8" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30 -120 l40 -26 l30 34 M-44 -50 l34 -14" stroke="#7d7b86" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def mobboard(p):
    ms = [(-520, .62, "up", MK), (-260, .78, "four", MK_C), (20, .7, "up", MK_B), (290, .78, "four", MK_D), (560, .62, "up", MK)]
    out = "".join(f'<g id="{p}-m{k}"><g transform="translate({x} 0) scale({s})">{(meerkat_up if kind == "up" else meerkat)(f"{p}k{k}", c)}</g></g>'
                  for k, (x, s, kind, c) in enumerate(ms))
    return f'<g id="{p}"><ellipse cx="0" cy="12" rx="780" ry="40" fill="#e6cd72"/>{out}</g>'


def _eye_sign(p):
    return (f'<g id="{p}"><path d="M-70 0 C-40 -44 40 -44 70 0 C40 44 -40 44 -70 0Z" fill="#fff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle r="26" fill="#3aa0ff" stroke="{INK}" stroke-width="6"/><circle r="11" fill="#1a1a2e"/><circle cx="8" cy="-8" r="5" fill="#fff"/></g>')


def guardboard(p):
    mound = f'<path d="M-250 10 C-240 -150 -120 -190 0 -190 C120 -190 240 -150 250 10Z" fill="#f0c878" stroke="#d9a854" stroke-width="10" stroke-linejoin="round"/>'
    g = f'<g id="{p}-g"><g transform="translate(-10 -180) scale(.7)">{meerkat_up(p + "kg")}</g></g>'
    a = f'<g id="{p}-a"><g transform="translate(-520 0) scale(.74)">{meerkat(p + "ka", MK_C)}</g></g>'
    b = f'<g id="{p}-b"><g transform="translate(520 0) scale(-.74 .74)">{meerkat(p + "kb", MK_B)}</g></g>'
    es = f'<g transform="translate(250 -440)">{_eye_sign(p + "-eye")}</g>'
    return f'<g id="{p}"><ellipse cx="0" cy="14" rx="800" ry="40" fill="#e6cd72"/>{g}{mound}{a}{b}{es}</g>'


def burrowboard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sky = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="250" fill="#9fdcff"/>'
    sand = (f'<rect x="{-W / 2}" y="-130" width="{W}" height="{H / 2 + 130}" fill="#e9b96a"/>'
            f'<path d="M{-W / 2} 60 C-300 90 300 30 {W / 2} 70 L{W / 2} 200 C300 170 -300 220 {-W / 2} 190Z" fill="#dda552" opacity=".7"/>'
            f'<path d="M{-W / 2} -130 H{W / 2}" stroke="#fbe3a8" stroke-width="18"/>')
    hot = "".join(f'<path d="M{x} -150 q20 -26 0 -52 q-20 -26 0 -52" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>' for x in (-580, -120, -20, 80, 180))
    tunnel = ('<path d="M360 -130 C350 0 270 80 150 120" stroke="#6a4424" stroke-width="120" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="-90" cy="150" rx="370" ry="180" fill="#6a4424"/><ellipse cx="-90" cy="160" rx="340" ry="155" fill="#8a6038"/>')
    cool = (f'<g id="{p}-cool">' + "".join(f'<path d="M{x} {y} l0 44 M{x - 19} {y + 11} l38 22 M{x + 19} {y + 11} l-38 22" stroke="#bfe8ff" stroke-width="8" stroke-linecap="round"/>'
                                           for x, y in ((-370, 40), (190, 30))) + '</g>')
    mk = (f'<g id="{p}-mk"><g transform="translate(-270 290) scale(.6)">{meerkat(p + "k1", MK_C)}</g>'
          f'<g transform="translate(110 296) scale(-.54 .54)">{meerkat(p + "k2", MK_B)}</g></g>')
    sun = f'<g id="{p}-sun" transform="translate(-380 -270)">{A33._sun(62)}</g>'
    frame = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{sky}{sand}{hot}{tunnel}{cool}{mk}{sun}</g>{frame}</g>'
