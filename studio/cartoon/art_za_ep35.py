"""Pictures for za_ep35 "Who Can Change Colour Under the Sea?" (Dec 6 2026). One new kind and new props only: no character, place or older prop
is drawn differently (Tula is art2.turtle with art_za_ep12's parts; the places are art_za_ep12/13/24's as they are).

Kind (registered into art2.RIGS, kit.PT, kit.BOX):
  "octopus"  Ollie the octopus, seen from the front, sitting on the sea floor: a round head (mantle) with two big friendly eyes, a smile, and eight
             curly arms spread out on the sand, with round suckers on their lower sides. (0, 0) is the sea floor under him; he is about 470 tall
             and 700 wide at scale 1.
             Four SKINS drawn one over the other in every part (class sk0..sk3, only sk0 shows at first):
               sk0 his own colour (orange with light spots and pink cheeks), sk1 rock (grey with bumps), sk2 sand (sandy yellow with speckles),
               sk3 coral (purple with round bumps). The eyes, brows and smile are drawn on top of every skin: "look for his eyes".
             Parts: -neck (the head; pivot 0 -200), -a0 .. -a7 (the arms, left to right; each turns on its root, ARM_ROOT[i]), -eyeL -eyeR (-lid),
             -browL -browR, -jaw (opens with the voice; Ollie has no voice in za_ep35), -smile / -frown, -hover (the whole body bobs a little).
             CHANGE(k) in the episode crossfades the skins.
Props:
  colourboard(p)  picture board: three little octopuses beside what they match: grey on a rock, sandy on the sand, purple by a coral. ~1000 wide.
  armsboard(p)    picture board: one octopus with its eight arms spread and a number tag by each arm tip (-n0 .. -n7, opacity 0). ~1000 wide.
  suckerboard(p)  picture board: one big curled arm with its row of round suckers, a magnifying ring on them (-ring). ~1000 wide.
  hidecircle(p)   a soft dashed circle to show where Ollie hides (opacity 0 at first, the episode shows it). Anchored at its middle, r 170.
  bubbles(p)      a little column of rising bubbles (-b0..-b4). Anchored at the lowest.
"""
import math
import art, art2, kit
from art import eye, INK

FONT = 'font-family="Fredoka, Nunito, sans-serif" font-weight="700"'

# fill, shade, line, spot for each skin
SKINS = (("#ff8a5c", "#e8643a", "#8a3418", "#ffc2a0"),      # 0: his own colour
         ("#9aa0b8", "#7f86a6", "#5f6582", "#bcc2d8"),      # 1: rock (art_za_ep12._stone colours)
         ("#ecd592", "#d9bf74", "#a88a42", "#f7e8b8"),      # 2: sand (art_za_ep12._sand colours)
         ("#b98cff", "#8a5ad6", "#5a3a8a", "#dcc8ff"))      # 3: coral (art_za_ep24 RAINBOW purple)
ROOT_Y = -196
ARM_ROOT = [(-105 + 30 * i, ROOT_Y) for i in range(8)]
# end point and the curl's direction of each arm (left half; the right half mirrors it)
_ENDS = ((-340, -70), (-260, -12), (-170, -4), (-70, -2))


def _bez(p0, p1, p2, p3, n=22):
    pts = []
    for k in range(n + 1):
        t = k / n; a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return pts


def _arm_line(i):
    """the centre line of arm i: down from its root, out along the sand, the tip curling up."""
    s = -1 if i < 4 else 1; j = i if i < 4 else 7 - i
    r = ARM_ROOT[i]; ex, ey = _ENDS[j]; ex = ex * (1 if s < 0 else -1)
    if j == 3: ex = r[0] + s * 50
    p1 = (r[0] + s * 10, r[1] + 110); p2 = (ex - s * 90, ey + 10)
    pts = _bez(r, p1, p2, (ex, ey))
    cx, cy = ex, ey - 26                      # the curl: a small turn up and back
    for k in range(1, 9):
        a = math.pi / 2 - k * .42
        rr = 26 - k * 1.6
        pts.append((cx + s * rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def _taper(pts, w0=50, w1=12):
    n = len(pts); L = []; R = []
    for k, (x, y) in enumerate(pts):
        a = pts[max(0, k - 1)]; b = pts[min(n - 1, k + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln; w = (w0 + (w1 - w0) * (k / (n - 1)) ** .8) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    poly = L + R[::-1]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in poly) + "Z"


def _suckers(pts, k, s, ln, light):
    """round suckers along the lower side of the arm's last two thirds."""
    out = []; n = len(pts)
    for q in range(n // 3, n - 6, 3):
        x, y = pts[q]; a = pts[q - 1]; b = pts[q + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        if ny < 0: nx, ny = -nx, -ny        # the side facing down / out
        w = (50 + (12 - 50) * (q / (n - 1)) ** .8) / 2
        r = max(4.5, w * .42)
        out.append(f'<circle cx="{x + nx * w * .55:.1f}" cy="{y + ny * w * .55:.1f}" r="{r:.1f}" fill="{light}" stroke="{ln}" stroke-width="3"/>')
    return "".join(out)


def _pattern(k, shape_id, pts=None, box=None):
    """the skin's own marks inside a part."""
    f, sh, ln, sp = SKINS[k]
    if pts is None: return ""
    marks = []
    for q in range(3, len(pts) - 8, 4 if k != 2 else 3):
        x, y = pts[q]
        if k == 0 and q % 8 == 3: marks.append(f'<circle cx="{x:.0f}" cy="{y - 4:.0f}" r="6" fill="{sp}" opacity=".8"/>')
        if k == 1: marks.append(f'<circle cx="{x + 3:.0f}" cy="{y - 6:.0f}" r="{7 + q % 3 * 2}" fill="{sh}"/><circle cx="{x:.0f}" cy="{y - 9:.0f}" r="4" fill="{sp}"/>')
        if k == 2: marks.append(f'<circle cx="{x + (q % 2) * 6 - 3:.0f}" cy="{y - 5:.0f}" r="3.2" fill="{sh}"/>')
        if k == 3: marks.append(f'<circle cx="{x:.0f}" cy="{y - 6:.0f}" r="{6 + q % 2 * 3}" fill="{sp}" stroke="{sh}" stroke-width="3"/>')
    return "".join(marks)


def _arm(pid, i):
    pts = _arm_line(i); d = _taper(pts); s = -1 if i < 4 else 1
    g = []
    for k, (f, sh, ln, sp) in enumerate(SKINS):
        light = "#ffd9c4" if k == 0 else sp
        g.append(f'<g class="sk{k}" opacity="{1 if k == 0 else 0}"><path d="{d}" fill="{f}" stroke="{ln}" stroke-width="9" stroke-linejoin="round"/>'
                 + _pattern(k, "", pts) + _suckers(pts, k, s, ln, light) + '</g>')
    return f'<g id="{pid}-a{i}">' + "".join(g) + '</g>'


MANTLE = "M-150 -236 C-178 -470 178 -470 150 -236 C140 -168 -140 -168 -150 -236Z"


def octopus(pid):
    arms_back = "".join(_arm(pid, i) for i in (0, 7, 1, 6))      # the outer arms behind
    arms_front = "".join(_arm(pid, i) for i in (2, 5, 3, 4))
    head = []
    for k, (f, sh, ln, sp) in enumerate(SKINS):
        marks = ""
        if k == 0: marks = (f'<ellipse cx="-70" cy="-400" rx="30" ry="16" fill="{sp}" opacity=".85" transform="rotate(-30 -70 -400)"/>'
                            f'<circle cx="60" cy="-410" r="12" fill="{sp}" opacity=".7"/><circle cx="100" cy="-370" r="9" fill="{sp}" opacity=".7"/>'
                            f'<ellipse cx="-96" cy="-212" rx="22" ry="13" fill="#ff5f8a" opacity=".55"/><ellipse cx="96" cy="-212" rx="22" ry="13" fill="#ff5f8a" opacity=".55"/>')
        if k == 1: marks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{sh}"/><circle cx="{x - 3}" cy="{y - 4}" r="{r * .4:.0f}" fill="{sp}"/>' for x, y, r in ((-90, -380, 22), (40, -420, 16), (96, -350, 20), (-40, -330, 12), (120, -260, 12), (-120, -280, 14)))
        if k == 2: marks = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{sh}"/>' for x, y in ((-100, -380), (-60, -420), (0, -400), (60, -430), (110, -380), (-130, -300), (130, -300), (-20, -350), (40, -360), (90, -320), (-80, -330), (0, -440)))
        if k == 3: marks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{sp}" stroke="{sh}" stroke-width="4"/>' for x, y, r in ((-90, -390, 16), (-30, -428, 12), (40, -410, 15), (100, -360, 13), (-120, -300, 11), (126, -290, 10), (0, -360, 10)))
        head.append(f'<g class="sk{k}" opacity="{1 if k == 0 else 0}"><path d="{MANTLE}" fill="{f}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>'
                    f'<path d="M-112 -300 C-110 -380 -60 -428 -10 -432" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".25"/>{marks}</g>')
    eL, eR = (-58, -276), (58, -276)
    face = (f'<ellipse cx="{eL[0]}" cy="{eL[1]}" rx="46" ry="50" fill="#fff" stroke="#3a1a10" stroke-width="7"/>'
            f'<ellipse cx="{eR[0]}" cy="{eR[1]}" rx="46" ry="50" fill="#fff" stroke="#3a1a10" stroke-width="7"/>'
            + eye(f"{pid}-eyeL", eL[0], eL[1] + 4, 30, iris="#2a1a10", lid="#c98a6a") + eye(f"{pid}-eyeR", eR[0], eR[1] + 4, 30, iris="#2a1a10", lid="#c98a6a")
            + f'<path id="{pid}-browL" d="M{eL[0] - 26} {eL[1] - 66} q26 -14 52 0" stroke="#3a1a10" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + f'<path id="{pid}-browR" d="M{eR[0] - 26} {eR[1] - 66} q26 -14 52 0" stroke="#3a1a10" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + f'<g id="{pid}-jaw" opacity="0"><ellipse cx="0" cy="-200" rx="18" ry="13" fill="#8a2f3f" stroke="#3a1a10" stroke-width="5"/></g>'
            + art2._mouth(pid, 0, -210, 54, "#3a1a10", 8))
    return (f'<g id="{pid}"><g id="{pid}-hover">{arms_back}{arms_front}'
            f'<g id="{pid}-neck">{"".join(head)}{face}</g></g></g>')


art2.RIGS["octopus"] = dict(build=lambda p: octopus(p), neck="0 -200", tail=None, ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eyeL", "eyeR"], brows=["browL", "browR"], hover=10)
kit.PT["octopus"] = {"head": (0, -330), "eye": (0, -276), "body": (0, -300), "top": (0, -460), "feet": (0, 0), "all": (0, -230)}
kit.BOX["octopus"] = (-370, 370, -470)


# ------------------------------------------------------------------ props
def _card(w=1000, h=640, col="#fffaf0"):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{col}" stroke="{INK}" stroke-width="10"/>'


def _mini(pid, x, y, s, k=0):
    g = octopus(pid)
    if k:
        g = g.replace('class="sk0" opacity="1"', 'class="sk0" opacity="0"').replace(f'class="sk{k}" opacity="0"', f'class="sk{k}" opacity="1"')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def _rock(x, y, w, h, col="#9aa0b8", hi="#bcc2d8"):
    return (f'<path d="M{x - w} {y} C{x - w} {y - h * 1.3} {x + w} {y - h * 1.3} {x + w} {y}Z" fill="{col}" stroke="#5f6582" stroke-width="6"/>'
            f'<path d="M{x - w * .5} {y - h * .8} q{w * .5} {-h * .25} {w} 0" stroke="{hi}" stroke-width="10" fill="none" stroke-linecap="round"/>')


def _coral(x, y, s, col, dark):
    br = "".join(f'<path d="M{x} {y} q{dx * .4} {-60 * s} {dx} {-h * s}" stroke="{dark}" stroke-width="{30 * s + 10}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{x} {y} q{dx * .4} {-60 * s} {dx} {-h * s}" stroke="{col}" stroke-width="{30 * s}" fill="none" stroke-linecap="round"/>'
                 for dx, h in ((-70 * s, 170), (0, 220), (70 * s, 160), (-30 * s, 120), (40 * s, 130)))
    return br


def colourboard(p):
    sand = '<path d="M-470 250 L470 250 L470 300 L-470 300Z" fill="#ecd592"/><path d="M-170 250 C-150 210 -10 210 20 250Z" fill="#ecd592"/>'
    bg = '<rect x="-470" y="-290" width="940" height="560" rx="30" fill="#bfeeff"/>'
    rock = _rock(-310, 250, 130, 120)
    coral = _coral(330, 252, .9, "#b98cff", "#8a5ad6")
    minis = _mini(f"{p}m1", -300, 254, .34, 1) + _mini(f"{p}m2", 10, 254, .34, 2) + _mini(f"{p}m3", 330, 254, .3, 3)
    return f'<g id="{p}">{_card()}{bg}{sand}{rock}{coral}{minis}</g>'


def armsboard(p):
    tags = []
    for i in range(8):
        tx, ty = -345 + 98.6 * i, 232      # a row of number tags on the sand under the arms, left to right like the arms
        tags.append(f'<g id="{p}-n{i}" opacity="0"><circle cx="{tx:.0f}" cy="{ty:.0f}" r="40" fill="#ffd23f" stroke="{INK}" stroke-width="6"/>'
                    f'<text x="{tx:.0f}" y="{ty + 15:.0f}" text-anchor="middle" font-size="46" {FONT} fill="{INK}">{i + 1}</text></g>')
    bg = '<rect x="-470" y="-290" width="940" height="560" rx="30" fill="#bfeeff"/><rect x="-470" y="200" width="940" height="70" fill="#ecd592"/>'
    return f'<g id="{p}">{_card()}{bg}' + _mini(f"{p}o", 0, 150, .62) + "".join(tags) + '</g>'


def suckerboard(p):
    bg = '<rect x="-470" y="-290" width="940" height="560" rx="30" fill="#bfeeff"/>'
    pts = _bez((-420, -40), (-200, 220), (160, 220), (300, 40), 30)
    cx, cy = 300, -10
    for k in range(1, 12):
        a = math.pi / 2 + k * .5; rr = 52 - k * 3.2
        pts.append((cx + rr * math.cos(a) * -1, cy + rr * math.sin(a)))
    f, sh, ln, sp = SKINS[0]
    arm = f'<path d="{_taper(pts, 120, 26)}" fill="{f}" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>'
    sk = []; n = len(pts)
    for q in range(3, n - 8, 2):
        x, y = pts[q]; a = pts[q - 1]; b = pts[q + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        if ny < 0: nx, ny = -nx, -ny
        w = (120 + (26 - 120) * (q / (n - 1)) ** .8) / 2; r = max(7, w * .36)
        sk.append(f'<circle cx="{x + nx * w * .5:.0f}" cy="{y + ny * w * .5:.0f}" r="{r:.0f}" fill="#ffd9c4" stroke="{ln}" stroke-width="5"/>'
                  f'<circle cx="{x + nx * w * .5:.0f}" cy="{y + ny * w * .5:.0f}" r="{r * .45:.0f}" fill="#f2a888"/>')
    ring = f'<g id="{p}-ring"><circle cx="-40" cy="110" r="110" fill="none" stroke="{INK}" stroke-width="14"/><path d="M38 188 L120 262" stroke="{INK}" stroke-width="26" stroke-linecap="round"/></g>'
    return f'<g id="{p}">{_card()}{bg}<g transform="translate(0 -60)">{arm}{"".join(sk)}</g>{ring}</g>'


def hidecircle(p):
    return f'<g id="{p}" opacity="0"><circle r="170" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="30 20"/></g>'


def bubbles(p):
    return f'<g id="{p}">' + "".join(f'<circle id="{p}-b{k}" cx="{(k % 2) * 18 - 9}" cy="{-k * 46}" r="{9 + k * 2}" fill="#e8fbff" fill-opacity=".35" stroke="#ffffff" stroke-width="4"/>' for k in range(5)) + '</g>'
