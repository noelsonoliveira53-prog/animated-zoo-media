"""Art for gc_ep20 "Why Do We Have Bones?" (Gizmo Explains, daily run Dec 12 2026, session_014CFVfWkESXyE4PaXnim4Ut): no new place (the episode
uses glab, gbench, gpark, gtrack, gmeadow and the board) and the props: a see-through child with a friendly skeleton inside (skull around the
brain, backbone, ribs around the heart, arm bones with the elbow, leg bones with the knee); a round close-up of a head with the skull around the
brain and a bike helmet beside it; a round close-up of the rib cage around the heart and the lungs; an arm with its two bones meeting at the
elbow, the lower arm bends and a muscle on top bulges; a leg whose knee bends next to a door that swings on its hinge; a child next to a
growth chart (the child grows); two small bones that slide together into one; a baby with many small bones and a grown-up with fewer, longer
ones; the big thigh bone next to an ear with the tiny stirrup bone; three cards: playing with a ball, a glass of milk, beans and leafy greens.
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own
(its place and size are on a group inside it)."""
import math
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER

BONE = "#fff6e0"; BONEL = "#ffffff"; SEE = "#d6ecff"; SEED = "#9cc3ef"; KID = "#ffe2c4"; HAIR = "#6b4226"; PINK = "#ffb3c1"; PINKD = "#d9707f"
BRAIN = "#ff9fb8"; BRAIND = "#c95b7c"; RED = "#e8475a"; REDD = "#a8283a"; MUS = "#f08aa0"; MUSD = "#b8506a"; DOOR = "#d98b4a"; DOORD = "#8a5226"
GREEN = "#5cc16a"; GREEND = "#2f7d3a"; BEAN = "#b5562f"; BALL = "#ff7a45"; CARD = "#fffbe8"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def at(x, y, inner): return f'<g transform="translate({x} {y})">{inner}</g>'


def bone(x1, y1, x2, y2, w=44, fill=BONE):
    """a cartoon bone from (x1, y1) to (x2, y2): a shaft with two round knobs at each end"""
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w * .45, dx / L * w * .45
    knobs = [(x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny)]
    r = w * .52
    out = f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{NAVY}" stroke-width="{w + 16}" stroke-linecap="round"/>'
    out += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r + 8:.0f}" fill="{NAVY}"/>' for x, y in knobs)
    out += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round"/>'
    out += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{fill}"/>' for x, y in knobs)
    return out


def limb(x1, y1, x2, y2, w=120):
    """see-through skin around a bone"""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{NAVY}" stroke-width="{w + 20}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{SEE}" stroke-width="{w}" stroke-linecap="round"/>')


def small_heart(s=1.0):
    H = "M0 130 C-120 50 -200 -20 -190 -95 C-180 -165 -90 -190 -30 -140 C-12 -125 -4 -112 0 -100 C4 -112 12 -125 30 -140 C90 -190 180 -165 190 -95 C200 -20 120 50 0 130Z"
    return f'<g transform="scale({s})"><path d="{H}" fill="{RED}" stroke="{NAVY}" stroke-width="{12 / s:.0f}" stroke-linejoin="round"/></g>'


def lobe(s, k=1.0):
    return (f'<g transform="scale({k})"><path d="M{40 * s} -230 C{150 * s} -260 {260 * s} -120 {260 * s} 60 C{260 * s} 200 {200 * s} 250 {120 * s} 240 C{60 * s} 232 {40 * s} 200 {40 * s} 140Z" '
            f'fill="{PINK}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/></g>')


def brain(r=95):
    return (f'<ellipse rx="{r}" ry="{r * .78:.0f}" fill="{BRAIN}" stroke="{BRAIND}" stroke-width="{r * .1:.0f}"/>'
            f'<path d="M0 {-r * .7:.0f} V{r * .7:.0f} M{-r * .6:.0f} {-r * .3:.0f} q{r * .25:.0f} {r * .2:.0f} 0 {r * .4:.0f} M{r * .6:.0f} {-r * .3:.0f} q{-r * .25:.0f} {r * .2:.0f} 0 {r * .4:.0f}" '
            f'stroke="{BRAIND}" stroke-width="{r * .08:.0f}" fill="none" stroke-linecap="round"/>')


def face(cx, cy, r, smile=True):
    return (f'<circle cx="{cx - r * .36:.0f}" cy="{cy}" r="{r * .1:.0f}" fill="{INK}"/><circle cx="{cx + r * .36:.0f}" cy="{cy}" r="{r * .1:.0f}" fill="{INK}"/>'
            f'<path d="M{cx - r * .3:.0f} {cy + r * .35:.0f} Q{cx} {cy + r * .58:.0f} {cx + r * .3:.0f} {cy + r * .35:.0f}" stroke="{INK}" stroke-width="{r * .08:.0f}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{cx - r * .62:.0f}" cy="{cy + r * .3:.0f}" rx="{r * .14:.0f}" ry="{r * .08:.0f}" fill="{PINK}"/><ellipse cx="{cx + r * .62:.0f}" cy="{cy + r * .3:.0f}" rx="{r * .14:.0f}" ry="{r * .08:.0f}" fill="{PINK}"/>')


# ================================================================== the see-through child with the skeleton
def skel(pid):
    """A child from the front, head top y -640, feet y 860, see-through pale blue, with a friendly skeleton inside. Groups: -skull (the bone shell
    around the pink brain, the face drawn on top), -spine, -ribs (around a small heart), -arms, -legs; rings -g0 skull, -g1 ribs, -g2 elbow
    (right on screen), -g3 knee (right on screen) (opacity 0)."""
    body = (limb(-215, -250, -270, 230, 130) + limb(215, -250, 270, 230, 130) + limb(-95, 200, -105, 820, 150) + limb(95, 200, 105, 820, 150)
            + f'<path d="M-90 -300 C-170 -290 -235 -260 -250 -190 L-230 220 Q0 280 230 220 L250 -190 C235 -260 170 -290 90 -300Z" fill="{SEE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            + f'<rect x="-50" y="-350" width="100" height="70" fill="{SEE}" stroke="{NAVY}" stroke-width="10"/>'
            + f'<ellipse cx="-110" cy="850" rx="85" ry="34" fill="{NAVY}"/><ellipse cx="110" cy="850" rx="85" ry="34" fill="{NAVY}"/>'
            + f'<circle cx="0" cy="-480" r="160" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            + f'<path d="M-158 -510 C-150 -650 150 -660 158 -510 C120 -570 -80 -580 -158 -510Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="10"/>')
    skull = (f'<g id="{pid}-skull"><path d="M-128 -440 C-150 -600 150 -600 128 -440" stroke="{NAVY}" stroke-width="50" fill="none" stroke-linecap="round"/>'
             f'<path d="M-128 -440 C-150 -600 150 -600 128 -440" stroke="{BONE}" stroke-width="32" fill="none" stroke-linecap="round"/>'
             f'{at(0, -500, brain(92))}</g>')
    fc = face(0, -415, 120)
    spine = f'<g id="{pid}-spine">' + "".join(f'<rect x="-24" y="{y}" width="48" height="30" rx="12" fill="{BONE}" stroke="{NAVY}" stroke-width="8"/>' for y in range(-320, 170, 40)) + '</g>'
    ribs = (f'<g id="{pid}-ribs">{at(40, -150, small_heart(.32))}'
            + "".join(f'<path d="M{s * 30} {y} C{s * 110} {y - 34} {s * 190} {y - 14} {s * 205} {y + 40}" stroke="{NAVY}" stroke-width="30" fill="none" stroke-linecap="round"/>'
                      f'<path d="M{s * 30} {y} C{s * 110} {y - 34} {s * 190} {y - 14} {s * 205} {y + 40}" stroke="{BONE}" stroke-width="16" fill="none" stroke-linecap="round"/>'
                      for s in (-1, 1) for y in (-230, -165, -100, -35)) + '</g>')
    arms = f'<g id="{pid}-arms">' + "".join(bone(s * 215, -240, s * 245, -10, 36) + bone(s * 248, 10, s * 268, 215, 32) for s in (-1, 1)) + '</g>'
    hips = f'<path d="M-150 170 Q-160 240 -90 250 Q0 215 90 250 Q160 240 150 170 Q0 205 -150 170Z" fill="{BONE}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
    legs = f'<g id="{pid}-legs">' + "".join(bone(s * 95, 250, s * 100, 505, 46) + bone(s * 102, 535, s * 105, 800, 40) for s in (-1, 1)) + '</g>'
    rings = at(0, -500, ring(pid + "-g0", 190)) + at(0, -130, ring(pid + "-g1", 245)) + at(246, 0, ring(pid + "-g2", 70, w=12)) + at(101, 520, ring(pid + "-g3", 75, w=12))
    return f'<g id="{pid}">{body}{spine}{ribs}{hips}{arms}{legs}{skull}{fc}{rings}</g>'


# ================================================================== the head close-up: skull around the brain, a helmet beside it
def skullz(pid, helmet=0):
    """A round close-up (r 400) of a head: the skull as a thick bone shell around the pink brain, the face below (smiling). -brain pulses;
    -helmet: a bike helmet to the right outside the circle (x 560, opacity helmet); ring -g0 around the skull (opacity 0)."""
    hel = (f'<g id="{pid}-helmet" opacity="{helmet}"><g transform="translate(600 -60)"><path d="M-170 60 C-170 -150 170 -150 170 60Z" fill="{ACC}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
           f'<path d="M-90 -70 L-60 40 M0 -90 V40 M90 -70 L60 40" stroke="{NAVY}" stroke-width="12" stroke-linecap="round"/>'
           f'<rect x="-190" y="50" width="380" height="34" rx="16" fill="{NAVY}"/></g></g>')
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="400"/></clipPath></defs><circle r="422" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-430" y="-430" width="860" height="860" fill="#eaf4ff"/>'
            f'<circle cx="0" cy="60" r="330" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-270 70 C-300 -260 300 -260 270 70" stroke="{NAVY}" stroke-width="84" fill="none" stroke-linecap="round"/>'
            f'<path d="M-270 70 C-300 -260 300 -260 270 70" stroke="{BONE}" stroke-width="60" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-brain">{at(0, -40, brain(190))}</g>{face(0, 200, 230)}</g>'
            f'<circle r="400" fill="none" stroke="{NAVY}" stroke-width="12"/>{at(0, -40, ring(pid + "-g0", 300))}{hel}</g>')


# ================================================================== the rib cage around the heart and lungs
def cage(pid):
    """A round close-up (r 400) of the chest: two pink lungs, the heart between them (-heart, pulses), the rib cage drawn over them (-ribs: six bone
    curves on each side from the backbone in the middle, and the breastbone); ring -g0 around the cage (opacity 0)."""
    ribs = "".join(f'<path d="M{s * 30} {y} C{s * 170} {y - 60} {s * 300} {y - 20} {s * 320} {y + 70}" stroke="{NAVY}" stroke-width="44" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{s * 30} {y} C{s * 170} {y - 60} {s * 300} {y - 20} {s * 320} {y + 70}" stroke="{BONE}" stroke-width="26" fill="none" stroke-linecap="round"/>'
                   for s in (-1, 1) for y in (-250, -160, -70, 20, 110, 200))
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="400"/></clipPath></defs><circle r="422" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-430" y="-430" width="860" height="860" fill="{SEE}"/>'
            f'{at(-20, 10, lobe(-1, 1.15))}{at(20, 10, lobe(1, 1.15))}<g id="{pid}-heart">{at(30, 40, small_heart(.75))}</g>'
            f'<g id="{pid}-ribs">{ribs}<rect x="-30" y="-300" width="60" height="560" rx="26" fill="{BONE}" stroke="{NAVY}" stroke-width="10"/></g></g>'
            f'<circle r="400" fill="none" stroke="{NAVY}" stroke-width="12"/>{ring(pid + "-g0", 300)}</g>')


# ================================================================== an arm: two bones meet at the elbow; a muscle pulls
def armp(pid, bend=0):
    """An arm seen from the side, the elbow at (0, 0): the upper arm from the shoulder (x -460) to the elbow, the lower arm from the elbow to the
    hand (x 420). See-through skin, the bones inside. -fore: the lower arm and hand (the engine turns it around 0 0; bend=1 draws it bent up 70
    degrees); -mus: the muscle on top of the upper arm (the engine scales it: it bulges); ring -g0 around the elbow (opacity 0)."""
    fore = (limb(0, 0, 380, 0, 150) + f'<circle cx="430" cy="0" r="86" fill="{SEE}" stroke="{NAVY}" stroke-width="12"/>'
            + bone(40, -24, 360, -24, 30) + bone(40, 28, 360, 28, 26) + "".join(f'<circle cx="{445 + 22 * (k % 2)}" cy="{-40 + 26 * k}" r="13" fill="{BONE}" stroke="{NAVY}" stroke-width="6"/>' for k in range(4)))
    rot = -70 if bend else 0
    return (f'<g id="{pid}">{limb(-470, 0, 0, 0, 170)}<g id="{pid}-fore"><g transform="rotate({rot})">{fore}</g></g>'
            f'<circle cx="0" cy="0" r="92" fill="{SEE}"/>{bone(-430, 0, -40, 0, 50)}'
            f'<circle cx="0" cy="0" r="40" fill="{BONE}" stroke="{NAVY}" stroke-width="10"/>'
            f'<g id="{pid}-mus"><g transform="translate(-230 -64)"><ellipse rx="175" ry="58" fill="{MUS}" stroke="{MUSD}" stroke-width="12"/>'
            f'<path d="M-110 -10 Q0 -40 110 -10" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/></g></g>'
            f'{ring(pid + "-g0", 110)}</g>')


# ================================================================== a knee next to a door on a hinge
def legdoor(pid):
    """Left: a leg seen from the side, the knee at (-300, 0): the thigh from the hip (y -400) down to the knee, -shin: the lower leg and foot
    (the engine turns it around -300 0: the knee bends). Right: a door in its frame, its hinge on the left edge (x 140); -door: the door panel
    (the engine squeezes it from the hinge: it swings open). Rings -g0 knee, -g1 hinge (opacity 0)."""
    shin = limb(-300, 0, -300, 380, 150) + bone(-300, 40, -300, 360, 40) + f'<path d="M-370 400 H-160 Q-130 450 -200 460 H-370Z" fill="{SEE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
    door = (f'<rect x="140" y="-380" width="300" height="760" rx="10" fill="{DOOR}" stroke="{NAVY}" stroke-width="12"/>'
            f'<rect x="185" y="-330" width="210" height="280" rx="10" fill="none" stroke="{DOORD}" stroke-width="10"/><rect x="185" y="20" width="210" height="300" rx="10" fill="none" stroke="{DOORD}" stroke-width="10"/>'
            f'<circle cx="400" cy="0" r="22" fill="{SILVER}" stroke="{NAVY}" stroke-width="8"/>')
    return (f'<g id="{pid}">{limb(-300, -400, -300, 0, 170)}<g id="{pid}-shin">{shin}</g><circle cx="-300" cy="0" r="94" fill="{SEE}"/>'
            f'{bone(-300, -380, -300, -40, 50)}<circle cx="-300" cy="0" r="40" fill="{BONE}" stroke="{NAVY}" stroke-width="10"/>'
            f'<rect x="120" y="-400" width="340" height="800" fill="#fff" stroke="{NAVY}" stroke-width="12"/><rect x="120" y="-400" width="340" height="800" fill="{SEED}" opacity=".35"/>'
            f'<g id="{pid}-door">{door}</g>'
            + "".join(f'<rect x="124" y="{y}" width="32" height="70" rx="8" fill="{SILVER}" stroke="{NAVY}" stroke-width="8"/>' for y in (-300, 230))
            + at(-300, 0, ring(pid + "-g0", 120)) + at(140, -265, ring(pid + "-g1", 80, w=12)) + '</g>')


# ================================================================== a child grows next to a growth chart
def growb(pid):
    """A growth chart on the left (x -330, marks from y 420 up to -420), a see-through child on the right whose bones show (feet on y 430);
    -kid: the child (the engine scales it from the feet: it grows); -up: a cyan arrow up beside the chart (opacity 0); ring -g0 (opacity 0)."""
    chart = (f'<rect x="-420" y="-440" width="170" height="880" rx="16" fill="#fff4c9" stroke="{NAVY}" stroke-width="12"/>'
             + "".join(f'<path d="M-420 {y} h{60 if k % 2 else 100}" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>' for k, y in enumerate(range(380, -430, -80))))
    kid = (limb(-55, 120, -60, 400, 100) + limb(55, 120, 60, 400, 100) + limb(-120, -110, -150, 120, 80) + limb(120, -110, 150, 120, 80)
           + f'<path d="M-60 -150 Q-130 -145 -135 -90 L-125 150 Q0 180 125 150 L135 -90 Q130 -145 60 -150Z" fill="{SEE}" stroke="{NAVY}" stroke-width="10"/>'
           + bone(-55, 150, -58, 380, 30) + bone(55, 150, 58, 380, 30) + bone(-122, -90, -146, 110, 24) + bone(122, -90, 146, 110, 24)
           + "".join(f'<rect x="-14" y="{y}" width="28" height="20" rx="8" fill="{BONE}" stroke="{NAVY}" stroke-width="6"/>' for y in range(-140, 130, 28))
           + f'<ellipse cx="-62" cy="420" rx="58" ry="22" fill="{NAVY}"/><ellipse cx="62" cy="420" rx="58" ry="22" fill="{NAVY}"/>'
           + f'<circle cx="0" cy="-250" r="105" fill="{KID}" stroke="{NAVY}" stroke-width="10"/>'
           + f'<path d="M-104 -270 C-96 -360 96 -366 104 -270 C80 -310 -50 -316 -104 -270Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="8"/>' + face(0, -235, 85))
    return (f'<g id="{pid}">{chart}<g id="{pid}-up" opacity="0">{art.arrow(pid + "a", -160, 300, -160, -300, ACC)}</g>'
            f'<g id="{pid}-kid"><g transform="translate(150 0)">{kid}</g></g>{at(150, 0, ring(pid + "-g0", 420))}</g>')


# ================================================================== two small bones join into one
def join(pid):
    """Two short bones in a row with a gap (-j0 left, x -420..-140; -j1 right, x 140..420; the engine moves each 120 toward the middle so their
    ends meet); a baby's smiling face above (y -300); ring -g0 around the middle (opacity 0)."""
    baby = (f'<circle cx="0" cy="-320" r="130" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-20 -440 Q0 -480 25 -445" stroke="{HAIR}" stroke-width="14" fill="none" stroke-linecap="round"/>' + face(0, -320, 110))
    return (f'<g id="{pid}">{baby}<g id="{pid}-j0">{bone(-420, 80, -150, 80, 58)}</g><g id="{pid}-j1">{bone(150, 80, 420, 80, 58)}</g>'
            f'{at(0, 80, ring(pid + "-g0", 170))}</g>')


# ================================================================== a baby with many small bones, a grown-up with fewer long ones
def babygrown(pid):
    """Left (x -330): a baby, see-through, with many small bones inside; right (x 330): a grown-up, taller, with fewer, longer bones. Rings -g0
    baby, -g1 grown-up (opacity 0). Feet on y 430."""
    def person(x, h, n, r):
        top = 430 - h
        out = (f'<rect x="{x - r * .9:.0f}" y="{top + r * 1.9:.0f}" width="{r * 1.8:.0f}" height="{h - r * 1.9:.0f}" rx="{r * .7:.0f}" fill="{SEE}" stroke="{NAVY}" stroke-width="12"/>'
               f'<circle cx="{x}" cy="{top + r:.0f}" r="{r}" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>' + face(x, top + r * 1.05, r * .85))
        y0, y1 = top + r * 2.2, 410
        seg = (y1 - y0) / n
        for k in range(n):
            ya = y0 + seg * k + 10; yb = y0 + seg * (k + 1) - 14
            for dx in (-r * .4, r * .4): out += bone(x + dx, ya, x + dx, yb, 22 if n > 3 else 30)
        return out
    return (f'<g id="{pid}">{person(-330, 520, 5, 105)}{person(330, 860, 2, 115)}'
            f'{at(-330, 170, ring(pid + "-g0", 270))}{at(330, 0, ring(pid + "-g1", 450))}</g>')


# ================================================================== the big thigh bone and the tiny ear bone
def bigsmall(pid):
    """Left: the thigh bone, big (x -300, y -420 to 420), with a leg outline around it; right: a round close-up (r 230, at x 330, y -40) of an ear
    with the tiny stirrup bone in it (drawn very small). Rings -g0 thigh, -g1 ear (opacity 0)."""
    ear = (f'<g transform="translate(330 -40)"><defs><clipPath id="{pid}-c"><circle r="230"/></clipPath></defs><circle r="250" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
           f'<g clip-path="url(#{pid}-c)"><rect x="-240" y="-240" width="480" height="480" fill="{KID}"/>'
           f'<path d="M-60 -160 C80 -200 150 -60 90 40 C60 90 20 110 30 170 C10 200 -50 190 -60 150" fill="#ffd0a8" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
           f'<path d="M-10 -100 C60 -110 80 -30 40 20" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>'
           f'<g transform="translate(-140 40)"><path d="M-22 -30 L22 -30 L12 18 L-12 18Z" fill="none" stroke="{NAVY}" stroke-width="7"/><rect x="-26" y="14" width="52" height="12" rx="4" fill="{BONE}" stroke="{NAVY}" stroke-width="5"/>'
           f'<circle cx="0" cy="-36" r="9" fill="{BONE}" stroke="{NAVY}" stroke-width="5"/></g>'
           f'<g transform="translate(-140 40)">{ring(pid + "-dot", 60, 1, "#ff9f1c", 9)}</g></g>'
           f'<circle r="230" fill="none" stroke="{NAVY}" stroke-width="12"/></g>')
    return (f'<g id="{pid}">{limb(-300, -420, -300, 420, 260)}{bone(-300, -380, -300, 380, 90)}{ear}'
            f'{at(-300, 0, ring(pid + "-g0", 470))}{at(330, -40, ring(pid + "-g1", 290))}</g>')


# ================================================================== what helps bones grow strong
def _card(kind):
    if kind == 0:      # a ball and motion lines: run, jump and play
        return (f'<circle cx="0" cy="20" r="105" fill="{BALL}" stroke="{NAVY}" stroke-width="12"/><path d="M-100 0 Q0 60 100 0 M-40 -90 Q-10 20 -40 120" stroke="{NAVY}" stroke-width="10" fill="none"/>'
                f'<path d="M-150 -110 h-50 M-150 -60 h-70 M-150 -10 h-50" stroke="{ACC}" stroke-width="14" stroke-linecap="round"/>')
    if kind == 1:      # a glass of milk
        return (f'<path d="M-80 -130 L-62 150 Q0 170 62 150 L80 -130Z" fill="#ffffff" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
                f'<path d="M-76 -80 L76 -80" stroke="#cfe3f5" stroke-width="10"/><path d="M-50 -40 L-42 120" stroke="#e8f2fb" stroke-width="16" stroke-linecap="round"/>')
    return (f'<ellipse cx="0" cy="90" rx="150" ry="55" fill="#f2c27a" stroke="{NAVY}" stroke-width="12"/>'      # beans and leafy greens in a bowl
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="16" fill="{BEAN}" stroke="{NAVY}" stroke-width="6"/>' for x, y in ((-70, 60), (-30, 52), (10, 62), (50, 54), (-50, 80)))
            + "".join(f'<path d="M{x} 60 C{x - 60} -10 {x - 40} -110 {x} -140 C{x + 40} -110 {x + 60} -10 {x} 60Z" fill="{GREEN}" stroke="{GREEND}" stroke-width="9"/>'
                      f'<path d="M{x} 50 V-110" stroke="{GREEND}" stroke-width="7"/>' for x in (60, 115)))


def strong(pid, show=1):
    """Three cards side by side (x -440, 0, 440; 360 x 440): a ball (run, jump and play), a glass of milk, beans and leafy greens in a bowl.
    -k0..-k2: each card (opacity show)."""
    return f'<g id="{pid}">' + "".join(
        f'<g id="{pid}-k{k}" opacity="{show}"><g transform="translate({x} 0)"><rect x="-180" y="-220" width="360" height="440" rx="34" fill="{CARD}" stroke="{NAVY}" stroke-width="12"/>{_card(k)}</g></g>'
        for k, x in enumerate((-440, 0, 440))) + '</g>'
