"""Pictures for za_ep75 "Who Is Doing a Headstand on the Dune?" (Desert week, Dec 23 2026). New places and props only: no character,
place or older prop is drawn differently (Sandy is art_zc_ep48's kneeling calf "sandy_k", Milo is art.py's, "night" is art.py's,
"zoo_eve" art2's, "paper_blue" art.py's; the sand spray is art_za_ep71's, used as it is).

The beetle is drawn from what was read on Dec 23 2026 (quotes in episodes/za_ep75.py): "a fully black beetle, with a fused elytra and no
wings" (Wikipedia, Onymacris unguicularis); in the fog it stands "angling their heads toward the ground and lifting their dorsal side towards
the wind" (Wikipedia), "a handstand by lowering its head and raising its posterior" (Wikipedia, Toktokkies); "fog water condenses on the
surface of the beetle's elytra and runs down their body into their mouth" (Wikipedia). The tilt of the headstand (28 degrees here) is near the
measured 23 degrees (Wikipedia, PMC). The big white eye, the smile, the blue-grey shine and the size next to a camel are a cartoon, not read.

Places (every sky runs to y 1100; actors stand at y 935):
  "fogdawn"   early morning: a lilac-and-peach sky, ONE big dune, its crest at (1250, 330), its steep face down to the left (foot at about
              x 600), its gentle back running down to the right; soft fog in the backdrop (id <p>_fog, so an episode tweens "#{p}fog": opacity and x), behind the actors.
  "sundune"   the same dune with the sun up (blue sky, the sun low on the left), no fog.
  "dunecrest" on the top of the dune in the fog: a sand ridge from y 900 down, pale dunes far off in the fog, fog bands (id <p>_fog, "#{p}fog") behind.
  "crestsun"  the same top with the sun up, no fog.
Props (drawn IN FRONT of the actors, in the order they are listed):
  beetle(p)      the beetle walking, side view facing RIGHT, feet on y 0, about 330 long and 190 tall at scale 1. Parts: -in, -legs (wiggle
                 y for a step), -eye-lid (opacity 1 = shut), -bd (the body).
  beetle_l(p)    the same facing LEFT.
  headstand(p)   the beetle in its headstand, facing RIGHT (head down at the right, back end up), feet on y 0. Parts: -in, -eye-lid,
                 -d0..-d3 (fog drops on its back: scale them from 0 round DROPS[k]), -roll (one drop: move it along ROLL, x/y deltas
                 from its start), -mouth (a little smile under the head).
  fogveil(p)     a soft bank of fog, 2400 wide, anchored at its middle; -in (tween opacity / x). It is see-through (opacity .5).
  fogboard(p)    the picture board: the foggy wind blows in from the left (-wind), the headstand beetle big in the middle; its drops are
                 <p>b-d0..d3 and <p>b-roll (the same DROPS / ROLL numbers, the beetle drawn at scale BS inside the board at BX, BY).
  thumb_hs(p)    the thumbnail: the headstand beetle big on a dune top in the fog, one big drop rolling down its back.
"""
import math, random
import art
from art import INK

BK = {"fill": "#2a2b36", "dark": "#15161e", "shine": "#69708f", "far": "#3d3e4c", "line": "#101018"}
TILT = 34                       # the headstand's tilt, degrees (clockwise: the head goes down)
PIV = (150, -24)                # it turns round the front feet


def _rot(pt, a=TILT, c=PIV):
    r = math.radians(a); x, y = pt[0] - c[0], pt[1] - c[1]
    return (round(c[0] + x * math.cos(r) - y * math.sin(r), 1), round(c[1] + x * math.sin(r) + y * math.cos(r), 1))


def _body(pid, c=BK):
    ln = c["line"]
    ely = '<ellipse cx="-10" cy="-96" rx="132" ry="74"/>'
    pro = '<ellipse cx="118" cy="-86" rx="44" ry="40"/>'
    hd = '<circle cx="172" cy="-72" r="36"/>'
    ol = f'<g fill="{ln}" stroke="{ln}" stroke-width="14" stroke-linejoin="round">{ely}{pro}{hd}</g>'
    fill = (f'<g fill="{c["fill"]}">{pro}{hd}</g><ellipse cx="-10" cy="-96" rx="132" ry="74" fill="{c["fill"]}"/>'
            f'<path d="M-10 -168 C-14 -130 -14 -60 -10 -24" stroke="{c["dark"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M-110 -128 C-70 -160 20 -170 70 -146" stroke="{c["shine"]}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/>'
            f'<ellipse cx="-60" cy="-120" rx="26" ry="10" fill="#9aa3c8" opacity=".55" transform="rotate(-18 -60 -120)"/>'
            f'<path d="M96 -112 C110 -122 128 -122 140 -114" stroke="{c["shine"]}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    ant = "".join(f'<path d="M{x0} -98 C{x0 + 20} -140 {x0 + 50} -160 {x0 + 78} -{y1}" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  f'<circle cx="{x0 + 78}" cy="-{y1}" r="7" fill="{ln}"/>' for x0, y1 in ((178, 168), (188, 150)))
    face = (art.eye(f"{pid}-eye", 182, -82, 17, iris="#3a2a1c", lid=c["fill"])
            + f'<path id="{pid}-mouth" d="M190 -52 Q200 -44 210 -54" stroke="#ff9fb4" stroke-width="5" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="198" cy="-62" rx="9" ry="5" fill="#ff9fb4" opacity=".55"/>')
    return ant + ol + fill + face


def _leg(a, f, col, up=34, w=10, ln=BK["line"], kd=None):
    kx, ky = (a[0] + f[0]) / 2, min(a[1], f[1]) - up
    if kd is not None: kx, ky = (a[0] + f[0]) / 2 + kd, (a[1] + f[1]) / 2 - 10      # a knee bent out to the side (the headstand's legs)
    d = f"M{a[0]} {a[1]} L{kx:.1f} {ky:.1f} L{f[0]} {f[1]}"
    return (f'<path d="{d}" stroke="{ln}" stroke-width="{w + 7}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{f[0] - 6} {f[1]} h16" stroke="{ln}" stroke-width="7" stroke-linecap="round"/>')


ATT = ((-80, -40), (20, -32), (112, -40))         # where the legs join the body (walking pose)


def beetle(pid, c=BK):
    far = "".join(_leg((x + 14, y), (x + 40, 0), c["far"], 30, 8) for x, y in ATT)
    near = "".join(_leg((x, y), (x + dx, 0), c["fill"], 34) for (x, y), dx in zip(ATT, (-40, -4, 36)))
    sh = '<ellipse cx="20" cy="4" rx="190" ry="12" fill="#000" opacity=".14"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-in"><g id="{pid}-legs">{far}</g><g id="{pid}-bd">{_body(pid, c)}</g>'
            f'<g id="{pid}-legs2">{near}</g></g></g>')


def beetle_l(pid): return f'<g transform="scale(-1 1)">{beetle(pid)}</g>'


# the headstand, in the beetle's own units (facing right)
_A = [_rot(p) for p in ATT]
DROPS = [_rot(p) for p in ((-104, -146), (-50, -164), (4, -166), (56, -154))]       # the drops' middles on its back
_R0 = _rot((-118, -150)); _R1 = _rot((96, -124)); _R2 = _rot((208, -50))
ROLL = [(0, 0), (round(_R1[0] - _R0[0], 1), round(_R1[1] - _R0[1], 1)), (round(_R2[0] - _R0[0], 1), round(_R2[1] - _R0[1], 1))]   # start, top of the head, the mouth


def _drop(x, y, r, pid, col="#bfe9ff"):
    return (f'<g id="{pid}"><path d="M{x} {y - r * 1.5:.1f} C{x + r * .9:.1f} {y - r * .4:.1f} {x + r} {y + r * .3:.1f} {x} {y + r:.1f} C{x - r} {y + r * .3:.1f} {x - r * .9:.1f} {y - r * .4:.1f} {x} {y - r * 1.5:.1f}Z" '
            f'fill="{col}" stroke="#2f7fb8" stroke-width="4"/><circle cx="{x - r * .3:.1f}" cy="{y - r * .2:.1f}" r="{r * .28:.1f}" fill="#fff"/></g>')


def headstand(pid, c=BK):
    feet = ((_A[0][0] - 60, 0), (_A[1][0] - 10, 0), (_A[2][0] + 50, 0))
    KD = (-46, -30, 34)
    far = "".join(_leg((a[0] + 14, a[1]), (f[0] + 26, 0), c["far"], 0, 8, kd=kd) for a, f, kd in zip(_A, feet, KD))
    near = "".join(_leg(a, f, c["fill"], 0, kd=kd) for a, f, kd in zip(_A, feet, KD))
    drops = "".join(_drop(x, y, 13, f"{pid}-d{k}") for k, (x, y) in enumerate(DROPS))
    roll = _drop(_R0[0], _R0[1], 15, f"{pid}-roll")
    sh = '<ellipse cx="40" cy="4" rx="190" ry="12" fill="#000" opacity=".14"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-in">{far}<g id="{pid}-bd" transform="rotate({TILT} {PIV[0]} {PIV[1]})">{_body(pid, c)}</g>{near}'
            f'{drops}{roll}</g></g>')


def fogveil(p, op=.5):
    r = random.Random(75)
    puffs = "".join(f'<ellipse cx="{x}" cy="{r.uniform(-40, 40):.0f}" rx="{r.uniform(220, 340):.0f}" ry="{r.uniform(50, 90):.0f}" fill="#fbf8ff"/>' for x in range(-1200, 1300, 260))
    return f'<g id="{p}"><g id="{p}-in" opacity="{op}">{puffs}</g></g>'


# ------------------------------------------------------------------ places
def _fog(p, y0, op=.55, seed=7):
    r = random.Random(seed)
    bands = "".join(f'<ellipse cx="{r.uniform(-400, 2300):.0f}" cy="{y0 + r.uniform(-90, 150):.0f}" rx="{r.uniform(280, 520):.0f}" ry="{r.uniform(40, 80):.0f}" fill="#fdfaff" opacity="{r.uniform(.5, .9):.2f}"/>'
                    for _ in range(16))
    return f'<g id="{p}_fog" opacity="{op}">{bands}</g>'


DUNE = "M-500 1100 L-500 930 L560 930 C760 860 1020 560 1250 330 C1420 420 1800 600 2420 760 L2420 1100Z"
FACE = "M560 930 C760 860 1020 560 1250 330 C1220 520 1180 760 1150 930Z"


def _bigdune(sun):
    base = "#ecc08e" if sun else "#e2b58c"; face = "#d59f6a" if sun else "#c99a78"; hl = "#fbdcaa" if sun else "#f1d2b6"
    return (f'<path d="{DUNE}" fill="{base}"/><path d="{FACE}" fill="{face}" opacity=".7"/>'
            f'<path d="M560 930 C760 860 1020 560 1250 330 C1420 420 1800 600 2420 760" stroke="{hl}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {y} q50 -14 100 0" stroke="{face}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
                      for x, y in ((1500, 640), (1720, 720), (1380, 760), (1900, 800))))


def bg_fogdawn(p):
    far = (art._sky(p, "#b8b4dc", "#f9dcc6", y0=-1900, y1=1100) + '<circle cx="300" cy="640" r="150" fill="#fff2d8" opacity=".5"/>'
           + art._dune(640, 30, "#e9cbb7", 751))
    mid = _bigdune(False) + _fog(p, 520)
    near = (f'<rect x="-500" y="900" width="2920" height="1200" fill="#d9a77c"/>' + art._dune(906, 10, "#d9a77c", 753)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#c08a60" opacity=".6"/>' for x, y, w in ((200, 1000, 90), (900, 1050, 110), (1600, 990, 80))))
    return far, mid, near


def bg_sundune(p):
    far = (art._sky(p, "#9fdcff", "#fff0c8", y0=-1900, y1=1100) + '<circle cx="300" cy="560" r="170" fill="#fff3a0" opacity=".35"/>'
           '<circle cx="300" cy="560" r="100" fill="#ffd23f" stroke="#f0a020" stroke-width="8"/>' + art._cloud(p + "c1", 1700, 160, .7)
           + art._dune(640, 30, "#f6d6a2", 751))
    mid = _bigdune(True)
    near = (f'<rect x="-500" y="900" width="2920" height="1200" fill="#e4aa64"/>' + art._dune(906, 10, "#e4aa64", 753)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#cf9050" opacity=".6"/>' for x, y, w in ((200, 1000, 90), (900, 1050, 110), (1600, 990, 80))))
    return far, mid, near


def _crest(sun):
    base = "#ecc08e" if sun else "#e0b48c"; hl = "#fbdcaa" if sun else "#f3d6bc"; dk = "#d39c66" if sun else "#c39674"
    return (f'<path d="M-500 1100 L-500 960 C-200 930 200 905 700 898 C1200 892 1700 905 2420 940 L2420 1100Z" fill="{base}"/>'
            f'<path d="M-500 960 C-200 930 200 905 700 898 C1200 892 1700 905 2420 940" stroke="{hl}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {y} q60 -14 120 0" stroke="{dk}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
                      for x, y in ((150, 1000), (640, 1050), (1300, 1010), (1800, 1060))))


def bg_dunecrest(p):
    far = (art._sky(p, "#c8c4e2", "#f5e3d6", y0=-1900, y1=1100) + art._dune(700, 40, "#e8d2c6", 755) + art._dune(780, 30, "#e3c6b4", 756)
           + _fog(p + "f", 640, .8, 11).replace(f'id="{p}f_fog"', f'id="{p}ffar"'))
    mid = _fog(p, 760, .7, 13)
    near = _crest(False)
    return far, mid, near


def bg_crestsun(p):
    far = (art._sky(p, "#9fdcff", "#fff0c8", y0=-1900, y1=1100) + '<circle cx="320" cy="520" r="160" fill="#fff3a0" opacity=".35"/>'
           '<circle cx="320" cy="520" r="96" fill="#ffd23f" stroke="#f0a020" stroke-width="8"/>' + art._cloud(p + "c1", 1600, 180, .7)
           + art._dune(720, 40, "#f6d6a2", 755) + art._dune(800, 30, "#efc890", 756))
    return far, "", _crest(True)


art.BG.update({"fogdawn": bg_fogdawn, "sundune": bg_sundune, "dunecrest": bg_dunecrest, "crestsun": bg_crestsun})
art.PLACE.update({"fogdawn": "the big dune in the morning fog", "sundune": "the big dune in the sun", "dunecrest": "the top of the dune in the fog",
                  "crestsun": "the top of the dune in the sun"})


# ------------------------------------------------------------------ the board and the thumbnail
BS = 1.9; BX = -120; BY = 250


def _box(p, inner, x=-750, y=-410, w=1500, h=820):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#fff" stroke="{INK}" stroke-width="10"/><clipPath id="{p}-bx"><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="24"/></clipPath>'
            f'<g clip-path="url(#{p}-bx)">{inner}</g>')


def fogboard(p):
    bg = ('<rect x="-750" y="-410" width="1500" height="660" fill="#d9d6ef"/><rect x="-750" y="250" width="1500" height="200" fill="#e2b58c"/>'
          '<path d="M-750 250 C-400 236 300 236 750 252" stroke="#f1d2b6" stroke-width="14" fill="none"/>')
    puff = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="90" ry="34" fill="#fff"/><ellipse cx="-44" cy="-18" rx="46" ry="34" fill="#fff"/><ellipse cx="38" cy="-22" rx="52" ry="38" fill="#fff"/></g>'
    wind = (f'<g id="{p}-wind">' + "".join(puff(x, y, .8) for x, y in ((-600, -280), (-560, -60), (-640, 120)))
            + "".join(f'<path d="M-500 {y} q50 -30 100 0 t100 0" stroke="#7fa8d8" stroke-width="12" fill="none" stroke-linecap="round"/>'
                      f'<path d="M-310 {y - 22} L-286 {y} L-310 {y + 22}" stroke="#7fa8d8" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for y in (-200, 0, 170)) + '</g>')
    hs = f'<g transform="translate({BX} {BY}) scale({BS})">{headstand(p + "b")}</g>'
    return f'<g id="{p}">' + _box(p, bg + wind + hs) + '</g>'


def thumb_hs(p):
    """the thumbnail: the headstand beetle big on a foggy dune top, one big drop on its back; anchored at its feet"""
    fog = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="46" fill="#fff" opacity=".55"/>' for x, y, w in ((-700, -520, 360), (600, -640, 420), (-300, -760, 300), (760, -300, 300)))
    crest = ('<path d="M-1100 40 C-600 0 -200 -10 0 -12 C300 -10 700 0 1100 40 L1100 600 L-1100 600Z" fill="#e0b48c"/>'
             '<path d="M-1100 40 C-600 0 -200 -10 0 -12 C300 -10 700 0 1100 40" stroke="#f3d6bc" stroke-width="16" fill="none"/>')
    hs = headstand(p + "h").replace(f'<g id="{p}h-roll">', f'<g id="{p}h-roll" opacity="0">')      # the rolling drop is for the films only
    return f'<g id="{p}">{fog}{crest}<g transform="translate(-40 -6)">{hs}</g></g>'
