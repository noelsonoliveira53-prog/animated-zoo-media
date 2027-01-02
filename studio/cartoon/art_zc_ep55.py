"""Pictures for zc_ep55 "How Do Bats Find Their Way in the Dark?" (Dec 19 2026). New poses and props only: no character, place or older prop
is drawn differently (Puff is art_za_ep06's "bat" / "bat_hang" as she is, Hazel is art2's "hedgehog"; the night places are art_za_ep17's
"dusk_wood" / "darkwood" / "dawn_wood", art_za_ep44's "glidewood" and art_za_ep29's "moonpond", used as they are).

Kind (registered into art2.RIGS, kit.PT, kit.BOX); it wraps the existing drawing:
  "bat_sleep"    Puff hanging upside down, asleep: art_za_ep06.bat(hang=True) with both lids shut (no eyes for the idle blink to reopen).
Props:
  branchtree(p)  a tree trunk on the right with a long branch reaching left; anchored where Puff's toes hold the branch (0, 0); the trunk
                 stands at x 420-520 and goes down 1000 to the ground, leaves on top. Drawn in front of the actors, so nothing stands behind it.
  rings(p, back=False)  three sound arcs: a call going out to the right (warm yellow, parts -a -b -c, nearest first), or back=True, an echo
                 coming back to the left (light blue). Anchored at the arcs' inner end. About 260 wide, 260 tall.
  nightboard(p)  picture board (1300 x 760): left a day sky with the sun, a bat asleep hanging upside down from a branch, zzz (-day, -zzz);
                 right a night sky with the moon and a bat flying, wings out (-night, -flyer, its wings -fbat-wl / -fbat-wr).
                 IFAW: "During the day, they rest in shelters known as roosts"; "you'll only see bats flying around outside during the night".
  echoboard(p)   picture board: a night sky, a bat on the left, its call going out to a tree trunk on the right (-out, three arcs -outa..c)
                 and the echo coming back to its ears (-back, -backa..c). MD DNR: "emitting high frequency sound pulses through their mouth
                 or nose and listening to the echo".
  mothboard(p)   picture board: a bat on the left, quick little calls going out (-out, five close arcs -outa..e), a moth on the right (-moth,
                 wings -mothm-wl / -mothm-wr), the echo coming back (-back). Field Museum: "zeroing in on a tasty moth fluttering nearby".
"""
import art, art2, kit
from art import INK
import art_za_ep06 as A06
import art_za_ep17 as A17
import art_zc_ep49 as A49

W, H = 1300, 760
CALL, CALL_D = "#ffd54a", "#c98a14"
ECHO, ECHO_D = "#9fe0ff", "#3f8fc0"


# ------------------------------------------------------------------ Puff asleep
def bat_sleep(pid):
    svg = A06.bat(pid, hang=True)
    for e in ("eyeL", "eyeR"):
        svg = svg.replace(f'<g id="{pid}-{e}-lid" opacity="0">', f'<g id="{pid}-{e}-lid" opacity="1">', 1)
    return svg


art2.RIGS["bat_sleep"] = dict(art2.RIGS["bat_hang"], build=lambda p: bat_sleep(p), eyes=[])
kit.PT["bat_sleep"] = dict(kit.PT["bat_hang"])
kit.BOX["bat_sleep"] = kit.BOX["bat_hang"]


# ------------------------------------------------------------------ props
def branchtree(p):
    bark, bark_d, lf, lf_d, lf_l = "#6a4a3a", "#4a3028", "#2f6a5a", "#24524a", "#3a7f6a"
    trunk = (f'<path d="M420 -260 C410 100 400 500 380 1010 L560 1010 C540 500 530 100 520 -260Z" fill="{bark}" stroke="{bark_d}" stroke-width="10"/>'
             f'<path d="M450 80 q20 60 0 130 M480 420 q-16 50 4 110" stroke="{bark_d}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    branch = (f'<path d="M440 -40 C300 -10 120 -6 -200 6" stroke="{bark_d}" stroke-width="58" fill="none" stroke-linecap="round"/>'
              f'<path d="M440 -40 C300 -10 120 -6 -200 6" stroke="{bark}" stroke-width="42" fill="none" stroke-linecap="round"/>'
              f'<path d="M120 -6 C60 -40 20 -80 -30 -100" stroke="{bark}" stroke-width="20" fill="none" stroke-linecap="round"/>')
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="{c}"/>' for x, y, r, c in
                     ((-40, -120, 50, lf), (-80, -100, 34, lf_l), (470, -330, 170, lf_d), (330, -300, 120, lf), (600, -300, 120, lf), (470, -420, 110, lf_l), (240, -220, 70, lf_l)))
    return f'<g id="{p}">{trunk}{branch}{leaves}</g>'


def rings(p, back=False):
    col, dk = (ECHO, ECHO_D) if back else (CALL, CALL_D)
    s = -1 if back else 1
    arcs = ""
    for k, (r, a) in enumerate(((70, "a"), (150, "b"), (230, "c"))):
        x0 = 0 if not back else 0
        d = f"M{x0 + s * r * .5:.0f} {-r * .86:.0f} Q{x0 + s * r * 1.15:.0f} 0 {x0 + s * r * .5:.0f} {r * .86:.0f}"
        arcs += (f'<g id="{p}-{a}"><path d="{d}" stroke="{dk}" stroke-width="30" fill="none" stroke-linecap="round" opacity=".8"/>'
                 f'<path d="{d}" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/></g>')
    if back: arcs = f'<g transform="translate(300 0)">{arcs}</g>'      # an echo arrives from the right: its anchor is the bat's end too
    return f'<g id="{p}">{arcs}</g>'


def _frame(): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
def _clip(p): return f'<defs><clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath></defs>'
def _board(p, inner): return f'<g id="{p}">{_clip(p)}<g clip-path="url(#{p}cl)">{inner}</g>{_frame()}</g>'


def _night(x0=-W / 2, w=W, seed=5):
    import random
    r = random.Random(seed)
    stars = "".join(f'<circle cx="{r.uniform(x0 + 30, x0 + w - 30):.0f}" cy="{r.uniform(-H / 2 + 30, 120):.0f}" r="{r.choice((5, 6, 8))}" fill="#fff8d6" opacity="{r.uniform(.6, 1):.2f}"/>' for _ in range(18))
    return (f'<rect x="{x0}" y="{-H / 2}" width="{w}" height="{H}" fill="#2e3f8f"/><rect x="{x0}" y="200" width="{w}" height="200" fill="#3f6f86"/>' + stars)


def _arcs(p, name, xs, back=False, r=120, col=None):
    """arcs at the given x positions (a call: ')' facing right; an echo: '(' facing left)"""
    col, dk = ((ECHO, ECHO_D) if back else (CALL, CALL_D)) if col is None else col
    s = -1 if back else 1
    out = ""
    for k, x in enumerate(xs):
        d = f"M{x - s * r * .35:.0f} {-r:.0f} Q{x + s * r * .45:.0f} 0 {x - s * r * .35:.0f} {r:.0f}"
        out += (f'<g id="{p}-{name}{"abcde"[k]}"><path d="{d}" stroke="{dk}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".85"/>'
                f'<path d="{d}" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}-{name}">{out}</g>'


def nightboard(p):
    day = (f'<g id="{p}-day"><rect x="{-W / 2}" y="{-H / 2}" width="{W / 2}" height="{H}" fill="#9fdcff"/>' + art._sun(p + "sun", -470, -240, 70)
           + art._cloud(p + "c", -200, -250, .55)
           + '<path d="M-650 -120 C-500 -100 -300 -96 -40 -110" stroke="#4a3028" stroke-width="40" fill="none" stroke-linecap="round"/>'
           + '<path d="M-650 -120 C-500 -100 -300 -96 -40 -110" stroke="#6a4a3a" stroke-width="28" fill="none" stroke-linecap="round"/>'
           + f'<g transform="translate(-330 -98) scale(.8)">{bat_sleep(p + "sb")}</g>'
           + f'<g id="{p}-zzz" transform="translate(-170 40) scale(.9)">{A17.zzz(p + "z")}</g></g>')
    night = (f'<g id="{p}-night">{_night(0, W / 2, 9)}' + f'<circle cx="480" cy="-230" r="90" fill="#fff6c9" opacity=".18"/><circle cx="480" cy="-230" r="62" fill="#fff6c9"/>'
             + f'<g id="{p}-flyer" transform="translate(320 160) scale(.8)">{A06.bat(p + "fbat")}</g></g>')
    line = f'<path d="M0 {-H / 2} L0 {H / 2}" stroke="{INK}" stroke-width="10"/>'
    return _board(p, day + night + line)


def _tree_r(x=420):
    return (f'<path d="M{x} -400 L{x - 10} 400 L{x + 240} 400 L{x + 230} -400Z" fill="#4a3a50" stroke="#2a2040" stroke-width="10"/>'
            f'<path d="M{x + 60} -120 q20 60 0 120 M{x + 140} 120 q-16 50 4 100" stroke="#2a2040" stroke-width="9" fill="none" stroke-linecap="round"/>')


def echoboard(p):
    bat = f'<g id="{p}-bat" transform="translate(-440 190) scale(.95)">{A06.bat(p + "eb")}</g>'
    out = _arcs(p, "out", (-200, -40, 120))
    back = f'<g transform="translate(0 70)">{_arcs(p, "back", (240, 80, -80), back=True, r=90)}</g>'
    return _board(p, _night() + _tree_r(380) + bat + f'<g transform="translate(0 -60)">{out}</g>' + back)


def mothboard(p):
    bat = f'<g id="{p}-bat" transform="translate(-460 190) scale(.95)">{A06.bat(p + "mb")}</g>'
    out = _arcs(p, "out", (-250, -150, -50, 50, 150), r=90)
    moth = f'<g id="{p}-moth" transform="translate(400 -40) scale(1.3)">{A49.moth(p + "mothm")}</g>'
    glow = '<circle cx="400" cy="-46" r="130" fill="#fff8d0" opacity=".2"/>'
    back = f'<g transform="translate(-40 90)">{_arcs(p, "back", (250, 120), back=True, r=70)}</g>'
    return _board(p, _night(seed=11) + glow + bat + f'<g transform="translate(0 -60)">{out}</g>' + moth + back)
