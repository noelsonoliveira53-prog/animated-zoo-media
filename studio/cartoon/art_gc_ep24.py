"""Art for gc_ep24 "How Do Our Muscles Help Us Move?" (Gizmo Explains, daily run Dec 16 2026, session_014CFVfWG8Fg56Drq9SzSiW4): no new place
(the episode uses gbench, glab, gpark, gmeadow, gyard and the board) and the props: Pal's Robo-Arm on its stand (a silver upper arm, an elbow
hinge, a forearm with a gripper hand that the engine turns; a pink stretchy band on top that is long and thin when the arm is straight and short
and fat when it bends; a wavy version of it when Pal tries to push; a blue band underneath that pulls the arm straight; a ball in the hand);
a see-through child with pink muscles all over; a child's arm with the biceps on top, the triceps underneath and the white tendons; a leg
with the muscle in front of the thigh and the one behind it, the lower leg swinging; a round close-up of the chest and tummy with the heart
and the stomach working on their own; a round close-up of a smiling face with the cheek muscles; three play cards (a ball, running shoes,
a jump with music).
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own
(its place and size are on a group inside it)."""
import math
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE
from art_gc_ep20 import bone, limb, small_heart, face, BONE, SEE, SEED, KID, HAIR, PINK, PINKD, MUS, MUSD, BALL, CARD, GREEN, GREEND
from art_gc_ep22 import ring, at

BAND = "#ff6fae"; BANDD = "#b8306e"; BLUE = "#4f86e8"; BLUED = "#2a55a8"; TEN = "#ffffff"; TUM = "#ffb07a"; TUMD = "#c8703a"; YEL = "#ffe14d"


def _rot(x, y, deg):
    a = math.radians(deg)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def _band(x1, y1, x2, y2, w, col, dark, bulge=0.0):
    """a stretchy band from (x1, y1) to (x2, y2): a lens shape, fatter in the middle by bulge * its width"""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; L = math.hypot(x2 - x1, y2 - y1) or 1; nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    h = w / 2 + bulge * w
    return (f'<path d="M{x1:.0f} {y1:.0f} Q{mx + nx * h * 2:.0f} {my + ny * h * 2:.0f} {x2:.0f} {y2:.0f} Q{mx - nx * h * 2:.0f} {my - ny * h * 2:.0f} {x1:.0f} {y1:.0f}Z" '
            f'fill="{col}" stroke="{dark}" stroke-width="10" stroke-linejoin="round"/>'
            f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="16" fill="{SILVER}" stroke="{NAVY}" stroke-width="7"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="16" fill="{SILVER}" stroke="{NAVY}" stroke-width="7"/>')


def _wavy(x1, y1, x2, y2, col, dark):
    n = 6; pts = []
    for k in range(n + 1):
        t = k / n; x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t + (0 if k in (0, n) else (36 if k % 2 else -36))
        pts.append(f"{x:.0f} {y:.0f}")
    d = "M" + " L".join(pts)
    return (f'<path d="{d}" stroke="{dark}" stroke-width="34" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="20" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')


# ================================================================== Pal's Robo-Arm
TOP_A = (-300, -46); TOP_B = (130, -46)        # top band: upper arm -> forearm (straight)
BOT_A = (-300, 46); BOT_B = (-60, 46)          # bottom band: upper arm -> the forearm's little stub behind the elbow (straight)
BENT = -70; FLOP = 40


def robarm(pid, rest=0, top=0, bot=0, ball=0):
    """Pal's Robo-Arm, the elbow at (0, 0): a post and base on the left (x -420, base at y 330), the silver upper arm from x -470 to the elbow,
    -fore: the forearm + gripper hand (+ -ball in it) that the engine turns around 0 0 (svgOrigin "0 0"; -70 = bent up, 62 = flopped down);
    its inner rotate(rest) is the starting pose. Bands (opacity): -top0 the pink band long and thin (arm straight), -top1 short and fat (arm bent
    -70), -top2 wavy (pushed), -bot0 the blue band short and fat (arm straight), -bot1 long and thin (arm bent). -arr: a cyan pull arrow along the
    top band (opacity 0); -arr2 under the bottom band; rings -g0 elbow, -g1 top band (opacity 0)."""
    post = (f'<rect x="-450" y="0" width="60" height="320" rx="14" fill="{STEEL}" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="-600" y="310" width="360" height="56" rx="20" fill="{SILVER}" stroke="{NAVY}" stroke-width="10"/>'
            f'<circle cx="-420" cy="338" r="12" fill="{ORANGE}"/>')
    upper = (f'<rect x="-480" y="-50" width="480" height="100" rx="44" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
             f'<path d="M-440 -18 H-60" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity=".7"/>')
    hand = (f'<path d="M440 -20 L520 -80 L560 -60 L490 0 L560 60 L520 80 L440 20Z" fill="{STEEL}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>')
    fore = (f'<rect x="-80" y="-44" width="530" height="88" rx="40" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M20 -14 H400" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".7"/>' + hand
            + f'<g id="{pid}-ball" opacity="{ball}"><circle cx="560" cy="0" r="70" fill="{BALL}" stroke="{NAVY}" stroke-width="10"/>'
              f'<path d="M500 -20 Q560 30 620 -20" stroke="{NAVY}" stroke-width="8" fill="none"/></g>')
    hinge = f'<circle r="58" fill="{ORANGE}" stroke="{NAVY}" stroke-width="12"/><circle r="18" fill="{NAVY}"/>'
    tb = _rot(*TOP_B, BENT); bb = _rot(*BOT_B, BENT)
    bands = (f'<g id="{pid}-top0" opacity="{1 if top == 1 else 0}">{_band(*TOP_A, *TOP_B, 30, BAND, BANDD, 0)}</g>'
             f'<g id="{pid}-top1" opacity="{1 if top == 2 else 0}">{_band(*TOP_A, *tb, 44, BAND, BANDD, .9)}</g>'
             f'<g id="{pid}-top2" opacity="{1 if top == 3 else 0}">{_wavy(*TOP_A, *TOP_B, BAND, BANDD)}</g>'
             f'<g id="{pid}-bot0" opacity="{1 if bot == 1 else 0}">{_band(*BOT_A, *BOT_B, 44, BLUE, BLUED, .8)}</g>'
             f'<g id="{pid}-bot1" opacity="{1 if bot == 2 else 0}">{_band(*BOT_A, *bb, 30, BLUE, BLUED, 0)}</g>')
    arr = (f'<g id="{pid}-arr" opacity="0">{art.arrow(pid + "a1", 40, -150, -300, -150, ACC)}</g>'
           f'<g id="{pid}-arr2" opacity="0">{art.arrow(pid + "a2", -60, 150, -330, 150, ACC)}</g>')
    return (f'<g id="{pid}">{post}{upper}<g id="{pid}-fore"><g transform="rotate({rest})">{fore}</g></g>{hinge}{bands}{arr}'
            f'{ring(pid + "-g0", 100)}{at(-90, -60, ring(pid + "-g1", 260, w=12))}</g>')


# ================================================================== a see-through child with pink muscles all over
def _m(x1, y1, x2, y2, w):
    return _band(x1, y1, x2, y2, w, MUS, MUSD, .6).replace(f'fill="{SILVER}"', 'fill="none"').replace(f'stroke="{NAVY}" stroke-width="7"', 'stroke="none"')


def kidmus(pid):
    """A child from the front, head top y -640, feet y 860, see-through pale blue, with many pink muscles (arms, shoulders, chest, tummy, legs,
    cheeks); -m: all the muscles (the engine pulses it); ring -g0 around the whole child (opacity 0)."""
    body = (limb(-215, -250, -270, 230, 130) + limb(215, -250, 270, 230, 130) + limb(-95, 200, -105, 820, 150) + limb(95, 200, 105, 820, 150)
            + f'<path d="M-90 -300 C-170 -290 -235 -260 -250 -190 L-230 220 Q0 280 230 220 L250 -190 C235 -260 170 -290 90 -300Z" fill="{SEE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            + f'<rect x="-50" y="-350" width="100" height="70" fill="{SEE}" stroke="{NAVY}" stroke-width="10"/>'
            + f'<ellipse cx="-110" cy="850" rx="85" ry="34" fill="{NAVY}"/><ellipse cx="110" cy="850" rx="85" ry="34" fill="{NAVY}"/>'
            + f'<circle cx="0" cy="-480" r="160" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            + f'<path d="M-158 -510 C-150 -650 150 -660 158 -510 C120 -570 -80 -580 -158 -510Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="10"/>' + face(0, -440, 120))
    mus = "".join([_m(s * 215, -230, s * 240, -20, 54) for s in (-1, 1)] + [_m(s * 248, 20, s * 266, 200, 44) for s in (-1, 1)]
                  + [_m(s * 40, -230, s * 200, -200, 60) for s in (-1, 1)] + [_m(s * 60, -120, s * 60, 160, 50) for s in (-1, 1)]
                  + [_m(s * 95, 250, s * 100, 500, 70) for s in (-1, 1)] + [_m(s * 102, 560, s * 105, 790, 56) for s in (-1, 1)]
                  + [_m(s * 90, -420, s * 70, -360, 30) for s in (-1, 1)])
    return f'<g id="{pid}">{body}<g id="{pid}-m">{mus}</g>{at(0, 100, ring(pid + "-g0", 820))}</g>'


# ================================================================== a child's arm: biceps on top, triceps underneath, the white tendons
def armpair(pid, rest=0):
    """An arm seen from the side, the elbow at (0, 0), like art_gc_ep20.armp: the upper arm from the shoulder (x -470) to the elbow, -fore the
    lower arm and hand (the engine turns it around 0 0; inner rotate(rest)). -bi: the biceps on top of the upper arm (pink; the engine scales it to
    bulge), -tri: the triceps underneath (violet), -ten: the white tendons that tie the biceps to the lower arm and the triceps to the elbow.
    Rings -g0 elbow, -g1 the biceps' tendon, -gb biceps, -gt triceps (opacity 0)."""
    fore = (limb(0, 0, 380, 0, 150) + f'<circle cx="430" cy="0" r="86" fill="{SEE}" stroke="{NAVY}" stroke-width="12"/>'
            + bone(40, -24, 360, -24, 30) + bone(40, 28, 360, 28, 26)
            + "".join(f'<circle cx="{445 + 22 * (k % 2)}" cy="{-40 + 26 * k}" r="13" fill="{BONE}" stroke="{NAVY}" stroke-width="6"/>' for k in range(4)))
    ten = (f'<g id="{pid}-ten"><path d="M-70 -66 Q-20 -60 30 -44" stroke="{NAVY}" stroke-width="26" fill="none" stroke-linecap="round"/>'
           f'<path d="M-70 -66 Q-20 -60 30 -44" stroke="{TEN}" stroke-width="14" fill="none" stroke-linecap="round"/>'
           f'<path d="M-90 66 Q-40 70 -10 50" stroke="{NAVY}" stroke-width="26" fill="none" stroke-linecap="round"/>'
           f'<path d="M-90 66 Q-40 70 -10 50" stroke="{TEN}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
    bi = (f'<g id="{pid}-bi"><g transform="translate(-240 -64)"><ellipse rx="170" ry="56" fill="{MUS}" stroke="{MUSD}" stroke-width="12"/>'
          f'<path d="M-105 -10 Q0 -38 105 -10" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/></g></g>')
    tri = (f'<g id="{pid}-tri"><g transform="translate(-260 66)"><ellipse rx="170" ry="52" fill="#c39bff" stroke="#7b55c8" stroke-width="12"/>'
           f'<path d="M-105 12 Q0 36 105 12" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/></g></g>')
    return (f'<g id="{pid}">{limb(-470, 0, 0, 0, 190)}<g id="{pid}-fore"><g transform="rotate({rest})">{fore}</g></g>'
            f'<circle cx="0" cy="0" r="100" fill="{SEE}"/>{bone(-430, 0, -40, 0, 50)}'
            f'<circle cx="0" cy="0" r="40" fill="{BONE}" stroke="{NAVY}" stroke-width="10"/>{ten}{bi}{tri}'
            f'{ring(pid + "-g0", 110)}{at(-20, -58, ring(pid + "-g1", 70, w=12))}{at(-240, -64, ring(pid + "-gb", 200, w=12))}{at(-260, 66, ring(pid + "-gt", 200, w=12))}</g>')


# ================================================================== a leg: the muscle in front of the thigh, the one behind it
def legpair(pid):
    """A leg seen from the side (the toes point right), the knee at (0, 0): the thigh from the hip (y -420) to the knee with -front (the muscle in
    front, on the right, pink) and -back (the muscle behind, on the left, violet); -shin: the lower leg and foot (the engine turns it around 0 0:
    positive = the foot swings back). Rings -gf front, -gk back (opacity 0)."""
    shin = (limb(0, 0, 0, 380, 150) + bone(0, 40, 0, 360, 40)
            + f'<path d="M-70 400 H150 Q190 450 120 470 H-70Z" fill="{SEE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>')
    front = f'<g id="{pid}-front"><g transform="translate(62 -220)"><ellipse rx="54" ry="170" fill="{MUS}" stroke="{MUSD}" stroke-width="12"/></g></g>'
    back = f'<g id="{pid}-back"><g transform="translate(-62 -220)"><ellipse rx="50" ry="165" fill="#c39bff" stroke="#7b55c8" stroke-width="12"/></g></g>'
    return (f'<g id="{pid}">{limb(0, -420, 0, 0, 200)}<g id="{pid}-shin">{shin}</g><circle cx="0" cy="0" r="104" fill="{SEE}"/>'
            f'{bone(0, -390, 0, -40, 54)}<circle cx="0" cy="0" r="40" fill="{BONE}" stroke="{NAVY}" stroke-width="10"/>{front}{back}'
            f'{at(62, -220, ring(pid + "-gf", 200, w=12))}{at(-62, -220, ring(pid + "-gk", 200, w=12))}</g>')


# ================================================================== the chest and tummy: the heart and the stomach work on their own
def inside(pid):
    """A round close-up (r 400) of a child's chest and tummy, see-through: -heart (the engine pulses it) top right of the middle, -tum: the stomach
    (orange bean, lower left; the engine squeezes it) with food crumbs -food; rings -g0 heart, -g1 stomach (opacity 0)."""
    tum = (f'<g id="{pid}-tum"><g transform="translate(-40 170)"><path d="M-170 -60 C-180 -150 -40 -170 20 -110 C90 -40 190 -60 200 20 C210 120 60 160 -40 120 C-130 90 -165 30 -170 -60Z" '
           f'fill="{TUM}" stroke="{TUMD}" stroke-width="14" stroke-linejoin="round"/>'
           f'<g id="{pid}-food">' + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff4c9" stroke="{TUMD}" stroke-width="5"/>' for x, y in ((-90, -40), (-30, 10), (40, 30), (110, 40), (-60, 50))) + '</g></g></g>')
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="400"/></clipPath></defs><circle r="422" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-430" y="-430" width="860" height="860" fill="{SEE}"/>'
            f'<g id="{pid}-heart">{at(40, -170, small_heart(.8))}</g>{tum}</g>'
            f'<circle r="400" fill="none" stroke="{NAVY}" stroke-width="12"/>{at(40, -170, ring(pid + "-g0", 170))}{at(-30, 170, ring(pid + "-g1", 230))}</g>')


# ================================================================== a smiling face and its cheek muscles
def smile(pid):
    """A round close-up (r 400) of a child's face: -m0 a small closed mouth (opacity 1), -m1 a big smile (opacity 0); -ch: the cheek muscles (pink
    bands from the cheekbones to the corners of the mouth, opacity 0); ring -g0 (opacity 0)."""
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="400"/></clipPath></defs><circle r="422" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-430" y="-430" width="860" height="860" fill="#eaf4ff"/>'
            f'<circle cx="0" cy="60" r="330" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-330 20 C-320 -330 320 -330 330 20 C260 -150 -200 -170 -330 20Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="12"/>'
            f'<circle cx="-120" cy="20" r="30" fill="{INK}"/><circle cx="120" cy="20" r="30" fill="{INK}"/>'
            f'<g id="{pid}-ch" opacity="0">{_m(-200, 60, -95, 190, 40)}{_m(200, 60, 95, 190, 40)}</g>'
            f'<g id="{pid}-m0"><path d="M-60 200 Q0 220 60 200" stroke="{INK}" stroke-width="18" fill="none" stroke-linecap="round"/></g>'
            f'<g id="{pid}-m1" opacity="0"><path d="M-110 170 Q0 290 110 170 Q0 220 -110 170Z" fill="#a8283a" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/></g>'
            f'<ellipse cx="-210" cy="150" rx="44" ry="24" fill="{PINK}"/><ellipse cx="210" cy="150" rx="44" ry="24" fill="{PINK}"/></g>'
            f'<circle r="400" fill="none" stroke="{NAVY}" stroke-width="12"/>{ring(pid + "-g0", 300)}</g>')


# ================================================================== three play cards
def _pcard(kind):
    if kind == 0:      # a ball with motion lines
        return (f'<circle cx="20" cy="20" r="105" fill="{BALL}" stroke="{NAVY}" stroke-width="12"/><path d="M-80 0 Q20 60 120 0 M-20 -90 Q10 20 -20 120" stroke="{NAVY}" stroke-width="10" fill="none"/>'
                f'<path d="M-130 -110 h-40 M-130 -60 h-50 M-130 -10 h-40" stroke="{ACC}" stroke-width="14" stroke-linecap="round"/>')
    if kind == 1:      # a running shoe with speed lines
        return (f'<path d="M-120 40 C-120 -40 -90 -90 -40 -90 L0 -40 C40 -20 100 -10 130 20 C150 40 140 80 110 80 H-110 C-125 80 -120 60 -120 40Z" fill="{BLUE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
                f'<path d="M-130 80 H130" stroke="#ffffff" stroke-width="22" stroke-linecap="round"/><path d="M-130 80 H130" stroke="{NAVY}" stroke-width="6" stroke-linecap="round" opacity=".4"/>'
                f'<path d="M-40 -40 l40 20 M-30 -10 l40 20" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M-150 -60 h-30 M-150 -10 h-40 M-150 40 h-30" stroke="{ACC}" stroke-width="14" stroke-linecap="round"/>')
    return (f'<path d="M-60 -60 V80" stroke="{NAVY}" stroke-width="14"/><ellipse cx="-90" cy="84" rx="40" ry="30" fill="{NAVY}"/>'      # music notes and a hop arc
            f'<path d="M-60 -60 L40 -90 V50" stroke="{NAVY}" stroke-width="14" fill="none"/><ellipse cx="10" cy="54" rx="40" ry="30" fill="{NAVY}"/>'
            f'<path d="M-130 140 Q0 -10 130 140" stroke="{ACC}" stroke-width="14" fill="none" stroke-dasharray="26 20" stroke-linecap="round"/>'
            f'<circle cx="100" cy="-110" r="22" fill="{YEL}" stroke="{NAVY}" stroke-width="7"/>')


def play(pid, show=1):
    """Three cards side by side (x -440, 0, 440; 360 x 440): a ball, running shoes, music and a hop. -k0..-k2: each card (opacity show)."""
    return f'<g id="{pid}">' + "".join(
        f'<g id="{pid}-k{k}" opacity="{show}"><g transform="translate({x} 0)"><rect x="-180" y="-220" width="360" height="440" rx="34" fill="{CARD}" stroke="{NAVY}" stroke-width="12"/>{_pcard(k)}</g></g>'
        for k, x in enumerate((-440, 0, 440))) + '</g>'
