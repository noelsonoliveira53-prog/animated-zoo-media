"""Art for gc_ep17 "How Do Our Lungs Help Us Breathe?" (Gizmo Explains, daily run Dec 9 2026, session_014CFVfWkhUEajPad5m1aKLj): no new place
(the episode uses glab, gbench, gpark, gtrack, gmeadow, ggarden and the board) and the props: a child seen as a see-through picture from the front
(the nose and mouth, the windpipe going down into the chest, two lungs that fill with air, the ribs, the diaphragm under the lungs that moves down;
air arrows going in and coming out); two balloons on a Y-shaped tube that fill up (the lungs are a bit like balloons); a close-up of a face's nose
and mouth with air going in, tiny hairs in the nose and specks of dust that stop at them, a warm glow inside the nose; a close-up of tiny air sacs
deep in a lung with a blood vessel around them, oxygen dots moving into the blood and used-air dots moving out; a calm child sitting and a child
running who puffs. Registered nothing: props only, nothing that exists changes.
Props are drawn around (0, 0); a part the engine moves has no transform of its own (its place and size are on a group inside it)."""
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER

PINK = "#ffb3c1"; PINKD = "#d9707f"; PINKL = "#ffd6de"; RED = "#e8475a"; REDD = "#a8283a"; KID = "#ffe2c4"; SHIRT = "#ffd34d"
SEE = "#d6ecff"; AIRIN = ACC; AIROUT = "#c9b6ff"; DUST = "#9a8f84"; MUSCLE = "#f08aa0"; WARM = "#ffb04a"; HAIR = "#6b4226"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def _arrows(pid, segs, col, op=0):
    return f'<g id="{pid}" opacity="{op}">' + "".join(art.arrow(f"{pid}{k}", *s, col) for k, s in enumerate(segs)) + '</g>'


def _lobe(s):
    """one lung (s = -1 left on screen, 1 right), top at y -230, bottom at about 245"""
    return (f'<path d="M{40 * s} -230 C{150 * s} -260 {260 * s} -120 {260 * s} 60 C{260 * s} 200 {200 * s} 250 {120 * s} 240 C{60 * s} 232 {40 * s} 200 {40 * s} 140Z" '
            f'fill="{PINK}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{70 * s} -150 C{110 * s} -100 {130 * s} -20 {150 * s} 60 M{110 * s} -40 C{160 * s} -30 {200 * s} 0 {220 * s} 40 M{120 * s} 60 C{150 * s} 110 {170 * s} 160 {180 * s} 200" '
            f'stroke="{PINKD}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M{150 * s} -170 C{200 * s} -150 {230 * s} -100 {238 * s} -40" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".6"/>')


# ================================================================== a see-through child: nose, windpipe, lungs, diaphragm
def chest(pid, full=0):
    """A child from the front, head to hips (head top at y -620, hips at y 380), the body see-through pale blue. The nose and mouth, the windpipe
    (y -400 down to -150) that splits into two tubes going into the lungs. -lungs: the two lungs (the engine scales them from their top: they fill
    with air); -dia: the diaphragm, a dome-shaped muscle under the lungs (the engine moves it down); -ribs: four soft rib lines on each side;
    -in: cyan arrows, air going in at the nose and down the windpipe; -out: lilac arrows, air going up and out (both opacity 0); rings -g0 nose,
    -g1 windpipe, -g2 lungs, -g3 diaphragm (opacity 0); -dglow the diaphragm outlined in cyan (opacity 0). full=1: the lungs drawn already full."""
    sc = 1 + .1 * full
    torso = (f'<path d="M-90 -290 C-170 -280 -235 -250 -250 -180 L-235 330 Q0 400 235 330 L250 -180 C235 -250 170 -280 90 -290Z" fill="{SEE}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
             f'<path d="M-250 -170 C-300 -80 -315 60 -305 200" stroke="{NAVY}" stroke-width="70" fill="none" stroke-linecap="round"/><path d="M-250 -170 C-300 -80 -315 60 -305 200" stroke="{SEE}" stroke-width="50" fill="none" stroke-linecap="round"/>'
             f'<path d="M250 -170 C300 -80 315 60 305 200" stroke="{NAVY}" stroke-width="70" fill="none" stroke-linecap="round"/><path d="M250 -170 C300 -80 315 60 305 200" stroke="{SEE}" stroke-width="50" fill="none" stroke-linecap="round"/>'
             f'<rect x="-48" y="-345" width="96" height="70" fill="{KID}" stroke="{NAVY}" stroke-width="10"/>')
    head = (f'<circle cx="0" cy="-470" r="150" fill="{KID}" stroke="{NAVY}" stroke-width="12"/>'
            f'<path d="M-148 -500 C-140 -630 140 -640 148 -500 C110 -560 -70 -570 -148 -500Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="10"/>'
            f'<circle cx="-52" cy="-490" r="15" fill="{INK}"/><circle cx="52" cy="-490" r="15" fill="{INK}"/>'
            f'<path d="M-14 -470 Q0 -432 14 -470" stroke="{NAVY}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-12" cy="-448" r="6" fill="{NAVY}"/><circle cx="12" cy="-448" r="6" fill="{NAVY}"/>'
            f'<path d="M-40 -400 Q0 -372 40 -400" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-96" cy="-430" rx="22" ry="12" fill="{PINK}"/><ellipse cx="96" cy="-430" rx="22" ry="12" fill="{PINK}"/>')
    ribs = f'<g id="{pid}-ribs" opacity=".55">' + "".join(f'<path d="M{s * 40} {y} C{s * 120} {y - 30} {s * 200} {y - 10} {s * 225} {y + 40}" stroke="#7fa3d6" stroke-width="16" fill="none" stroke-linecap="round"/>'
                                                           for s in (-1, 1) for y in (-200, -120, -40, 40)) + '</g>'
    pipe = (f'<path d="M0 -420 V-160 M0 -170 C-20 -140 -60 -130 -90 -110 M0 -170 C20 -140 60 -130 90 -110" stroke="{NAVY}" stroke-width="44" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 -420 V-160 M0 -170 C-20 -140 -60 -130 -90 -110 M0 -170 C20 -140 60 -130 90 -110" stroke="{PINKL}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M-13 {y} H13" stroke="{PINKD}" stroke-width="6" stroke-linecap="round"/>' for y in range(-320, -170, 30)))
    lungs = f'<g id="{pid}-lungs"><g transform="translate(0 50) scale({.72 * sc:.3f})">{_lobe(-1)}{_lobe(1)}</g></g>'
    dome = "M-230 250 Q0 120 230 250"
    dia = (f'<g id="{pid}-dia"><path d="{dome}" stroke="{NAVY}" stroke-width="56" fill="none" stroke-linecap="round"/><path d="{dome}" stroke="{MUSCLE}" stroke-width="38" fill="none" stroke-linecap="round"/>'
           f'<g id="{pid}-dglow" opacity="0"><path d="{dome}" stroke="{ACC}" stroke-width="16" fill="none" stroke-linecap="round"/></g></g>')
    arin = _arrows(pid + "-in", [(-360, -590, -170, -490), (0, -360, 0, -200), (-60, -110, -150, -10), (60, -110, 150, -10)], AIRIN)
    arout = _arrows(pid + "-out", [(-150, -20, -60, -120), (150, -20, 60, -120), (0, -200, 0, -360), (170, -490, 360, -590)], AIROUT)
    rings = (f'<g transform="translate(0 -445)">{ring(pid + "-g0", 42, w=10)}</g><g transform="translate(0 -270)">{ring(pid + "-g1", 95)}</g>'
             f'<g transform="translate(0 40)">{ring(pid + "-g2", 250)}</g><g transform="translate(0 200)">{ring(pid + "-g3", 120)}</g>')
    return f'<g id="{pid}">{torso}{ribs}{lungs}{dia}{pipe}{head}{arin}{arout}{rings}</g>'


# ================================================================== two balloons that fill up
def balloons(pid, full=0):
    """Two pink balloons on a Y-shaped tube, like the windpipe and the lungs (tube bottom at y 330, balloons up to about y -330). -bl / -br: each
    balloon (the engine scales it from its neck: it fills up; drawn small unless full); -air: cyan arrows up the tube (opacity 0)."""
    s = 1 if full else .7
    tube = (f'<path d="M0 330 V60 M0 70 C-30 30 -80 10 -130 -10 M0 70 C30 30 80 10 130 -10" stroke="{NAVY}" stroke-width="46" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 330 V60 M0 70 C-30 30 -80 10 -130 -10 M0 70 C30 30 80 10 130 -10" stroke="{SILVER}" stroke-width="28" fill="none" stroke-linecap="round"/>')

    def bal(side):
        x = 150 * side
        return (f'<g id="{pid}-b{"l" if side < 0 else "r"}"><g transform="translate({x} -20) scale({s}) translate({-x} 20)">'
                f'<ellipse cx="{x + 40 * side}" cy="-190" rx="135" ry="165" fill="{PINK}" stroke="{NAVY}" stroke-width="12"/>'
                f'<path d="M{x - 6 * side} -30 l{14 * side} 18 l{-28 * side} 0Z" fill="{PINKD}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M{x - 30 * side} -280 C{x - 10 * side} -320 {x + 40 * side} -330 {x + 70 * side} -310" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" opacity=".7"/></g></g>')
    air = _arrows(pid + "-air", [(0, 300, 0, 120)], AIRIN)
    return f'<g id="{pid}">{tube}{bal(-1)}{bal(1)}{air}</g>'


# ================================================================== the nose and mouth, close up
_DUST = [(-330, 260), (-250, 340), (330, 260), (260, 350)]


def nose(pid, show=0):
    """A round close-up (r 430) of a smiling face's nose and mouth. -in: cyan arrows, air going in at the nostrils and the mouth (opacity show);
    -hairs: tiny hairs at the nostrils (always drawn, pulsed by the engine); dust specks -d0..-d3 (each its own group, no transform: the engine moves
    each up to the nostril hairs, where it stops); -warm: a warm glow inside the nose (opacity 0)."""
    hairs = "".join(f'<path d="M{s * x} {y} l{s * dx} {dy}" stroke="#2b1a10" stroke-width="9" stroke-linecap="round"/>'
                    for s in (-1, 1) for x, y, dx, dy in ((42, 92, 4, -34), (58, 98, 0, -38), (74, 98, -2, -38), (90, 94, -4, -36), (104, 84, -8, -28)))
    dust = "".join(f'<g id="{pid}-d{k}"><g transform="translate({x} {y})"><circle r="27" fill="{DUST}" stroke="#4a423a" stroke-width="7"/><circle cx="-8" cy="-8" r="7" fill="#d8cfc5"/></g></g>'
                   for k, (x, y) in enumerate(_DUST))
    arin = _arrows(pid + "-in", [(-340, 170, -110, 80), (340, 170, 110, 80), (-330, 330, -120, 270)], AIRIN, show)
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="430"/></clipPath></defs><circle r="452" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-460" y="-460" width="920" height="920" fill="{KID}"/>'
            f'<circle cx="-190" cy="-300" r="34" fill="{INK}"/><circle cx="190" cy="-300" r="34" fill="{INK}"/><circle cx="-178" cy="-312" r="10" fill="#fff"/><circle cx="202" cy="-312" r="10" fill="#fff"/>'
            f'<ellipse cx="-280" cy="80" rx="60" ry="34" fill="{PINK}"/><ellipse cx="280" cy="80" rx="60" ry="34" fill="{PINK}"/>'
            f'<g id="{pid}-warm" opacity="0"><ellipse cx="0" cy="20" rx="150" ry="120" fill="{WARM}" opacity=".7"/></g>'
            f'<path d="M-30 -220 C-40 -120 -150 -20 -140 50 C-130 110 -60 110 -30 96 Q0 110 30 96 C60 110 130 110 140 50 C150 -20 40 -120 30 -220" fill="#ffd0a8" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<ellipse cx="-70" cy="74" rx="38" ry="22" fill="#a2584a"/><ellipse cx="70" cy="74" rx="38" ry="22" fill="#a2584a"/>'
            f'<g id="{pid}-hairs">{hairs}</g>'
            f'<path d="M-170 230 Q0 370 170 230 Q0 300 -170 230Z" fill="#8a2d3c" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'{dust}{arin}</g><circle r="430" fill="none" stroke="{NAVY}" stroke-width="12"/></g>')


# ================================================================== tiny air sacs and the blood
_SACS = [(0, 0), (-80, -40), (80, -40), (-110, 50), (110, 50), (-40, 110), (40, 110), (0, -100), (-150, -100), (150, -100), (0, 200), (-170, 150), (170, 150)]
_O2 = [((-40, -10), (-250, -60)), ((60, 60), (240, 120)), ((-80, 120), (-200, 240)), ((40, -90), (120, -270))]
_CO2 = [((260, -20), (100, -10)), ((-230, 160), (-90, 70)), ((10, 300), (0, 160))]


def sacs(pid):
    """A round close-up (r 430) deep inside a lung: a little tube from the top ending in a bunch of tiny round air sacs, a red blood vessel winding
    around them. Oxygen dots -o0..-o3 (cyan, each its own group, no transform: the engine moves each from the sacs into the blood, by the
    offsets in _O2), used-air dots -c0..-c2 (lilac, from the blood into the sacs, offsets in _CO2), all opacity 1; -glow: cyan ring on the sacs."""
    vessel = "M-420 -160 C-300 -300 -200 60 -260 180 C-320 300 -60 380 40 300 C140 220 340 330 300 120 C260 -80 420 -180 300 -300 C200 -400 60 -260 60 -200"
    sac = "".join(f'<circle cx="{x}" cy="{y}" r="62" fill="{PINKL}" stroke="{PINKD}" stroke-width="9"/><circle cx="{x - 18}" cy="{y - 18}" r="13" fill="#fff" opacity=".8"/>' for x, y in _SACS)
    dots = lambda lst, col, tag: "".join(f'<g id="{pid}-{tag}{k}"><g transform="translate({a[0]} {a[1]})"><circle r="30" fill="{col}" stroke="{NAVY}" stroke-width="7"/></g></g>'
                                         for k, (a, b) in enumerate(lst))
    return (f'<g id="{pid}"><defs><clipPath id="{pid}-c"><circle r="430"/></clipPath></defs><circle r="452" fill="{SILVER}" stroke="{NAVY}" stroke-width="12"/>'
            f'<g clip-path="url(#{pid}-c)"><rect x="-460" y="-460" width="920" height="920" fill="#fff0f3"/>'
            f'<path d="{vessel}" stroke="{REDD}" stroke-width="58" fill="none" stroke-linecap="round"/><path d="{vessel}" stroke="{RED}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 -460 V-150" stroke="{NAVY}" stroke-width="60" stroke-linecap="round"/><path d="M0 -460 V-150" stroke="{PINKL}" stroke-width="40" stroke-linecap="round"/>'
            f'{sac}<g id="{pid}-glow" opacity="0"><circle cx="0" cy="40" r="270" fill="none" stroke="{ACC}" stroke-width="14"/></g>'
            f'{dots([(a, b) for a, b in _O2], AIRIN, "o")}{dots([(a, b) for a, b in _CO2], AIROUT, "c")}</g>'
            f'<circle r="430" fill="none" stroke="{NAVY}" stroke-width="12"/></g>')


def _kid(x, run=False):
    band = f'<rect x="{x - 122}" y="-392" width="244" height="30" rx="14" fill="{RED}" stroke="{NAVY}" stroke-width="7"/>' if run else ""
    mouth = (f'<ellipse cx="{x}" cy="-245" rx="24" ry="20" fill="#8a2d3c" stroke="{NAVY}" stroke-width="7"/>' if run
             else f'<path d="M{x - 40} -250 Q{x} -215 {x + 40} -250" stroke="{NAVY}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return (f'<path d="M{x - 200} 0 Q{x - 200} -120 {x - 80} -140 H{x + 80} Q{x + 200} -120 {x + 200} 0Z" fill="{"#7b5cd6" if run else SHIRT}" stroke="{NAVY}" stroke-width="9"/>'
            f'<rect x="{x - 46}" y="-200" width="92" height="80" fill="{KID}" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="{x}" cy="-300" r="120" fill="{KID}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M{x - 120} -320 Q{x - 110} -440 {x} -430 Q{x + 110} -440 {x + 120} -320 Q{x + 90} -390 {x} -380 Q{x - 90} -390 {x - 120} -320Z" fill="{HAIR}" stroke="{NAVY}" stroke-width="8"/>'
            f'{band}<circle cx="{x - 42}" cy="-300" r="14" fill="{NAVY}"/><circle cx="{x + 42}" cy="-300" r="14" fill="{NAVY}"/>{mouth}'
            f'<circle cx="{x - 80}" cy="-262" r="{20 if run else 16}" fill="#ff8a96" opacity="{.9 if run else .6}"/><circle cx="{x + 80}" cy="-262" r="{20 if run else 16}" fill="#ff8a96" opacity="{.9 if run else .6}"/>')


def pair(pid, show=0):
    """A calm child sitting still (left, x -320) and a child running with a red headband (right, x 320), shoulders on y 220. -p0: one slow puff of
    air at the calm child's mouth, -p1: three quick puffs at the runner's mouth, -lines: speed lines behind the runner (all opacity show);
    rings -g0 / -g1 around each child (opacity 0)."""
    puff = lambda x, y, k: f'<path d="M{x} {y} q30 -24 60 0 q30 24 60 0" stroke="{AIROUT}" stroke-width="16" fill="none" stroke-linecap="round" transform="translate(0 {-34 * k})"/>'
    return (f'<g id="{pid}"><g transform="translate(0 220)">{_kid(-320)}{_kid(320, True)}'
            f'<g id="{pid}-p0" opacity="{show}">{puff(-250, -240, 0)}</g>'
            f'<g id="{pid}-p1" opacity="{show}">{puff(390, -210, -1)}{puff(390, -210, 0)}{puff(390, -210, 1)}</g>'
            f'<g id="{pid}-lines" opacity="{show}"><path d="M560 -330 H640 M570 -270 H660 M560 -210 H640" stroke="{ACC}" stroke-width="14" stroke-linecap="round"/></g></g>'
            f'<g transform="translate(-320 -60)">{ring(pid + "-g0", 270)}</g><g transform="translate(320 -60)">{ring(pid + "-g1", 270)}</g></g>')
