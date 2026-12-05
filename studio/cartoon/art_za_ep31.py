"""Pictures for za_ep31 "Can Tumble Move the Big Log?" (Dec 4 2026). New props only: no character, place or older prop is drawn
differently (Tumble is art2's calf as it is; the places are art2's savanna and acacia, art_za_ep28's bushland, art_za_ep21's water hole).

Props (drawn IN FRONT of the actors):
  log(p)          a big fallen log lying left to right, about 760 wide and 160 tall, a branch stub with two leaves. Anchored at its foot middle.
                  Inner group "<p>-body" (the log itself) so the whole log can tilt round one end with transformOrigin.
  vine(p, dx, dy) a green vine rope from (0, 0) to (dx, dy), a little slack, two leaves on it. Anchored at its first end.
  stick(p, flip)  a long thin stick, 520 long, lying from (0, 0) up to the right (to 500, -150; flip: up to the left), a fork near its high end. Anchored at its low end.
  strongboard(p)  the fact board "so strong, so gentle": left, a grey trunk curled round a big log; right, a trunk tip holding one little straw.
                  Anchored at the ground line middle. Inner groups "<p>-big" (the log side) and "<p>-small" (the straw side).
  muscleboard(p)  the fact board "lots and lots of muscles": one big trunk shape drawn with many little curved muscle stripes inside it, and
                  a magnifier circle showing the stripes bigger. Anchored at the middle. Inner group "<p>-lens".
  handboard(p)    the fact board "a trunk works like a hand": a hand and a trunk tip side by side, each holding the same round fruit.
                  Anchored at the middle. Inner group "<p>-fruit" (both fruits).
  drinkboard(p)   the fact board "drinking with the trunk": an elephant head beside a water line, its trunk curled up to its mouth with blue
                  water part way up inside, drops going into the mouth. Anchored at the water line middle. Inner group "<p>-drops".
"""
import art
from art import INK

BARK, BARK_D, BARK_L, RING, RING_D = "#9a6a3c", "#76502b", "#b98653", "#e8c98f", "#c9a066"
GREY, GREY_D, GREY_L, ELINE = "#a9bdd0", "#8aa1b8", "#cfdcea", "#3d5068"     # Tumble's colours (art2.ELE)
WATER, WATER_L, WATER_D = "#58b9e8", "#bfe6fb", "#3f9fd0"
LEAF, LEAF_D = "#6fa84a", "#4f8a33"


def _log_shape(w=760, h=160):
    hw = w / 2
    body = (f'<path d="M{-hw:.0f} {-h:.0f} L{hw:.0f} {-h:.0f} L{hw:.0f} 0 L{-hw:.0f} 0Z" fill="{BARK}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{-hw + 20:.0f} {-h + 26:.0f} L{hw - 30:.0f} {-h + 26:.0f}" stroke="{BARK_L}" stroke-width="18" stroke-linecap="round" opacity=".8"/>'
            + "".join(f'<path d="M{x} {y} q60 -10 120 0" stroke="{BARK_D}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                      for x, y in ((-300, -70), (-140, -110), (40, -60), (160, -118), (-60, -36), (230, -40)))
            # the round cut end on the right, the rough end on the left
            + f'<ellipse cx="{hw:.0f}" cy="{-h / 2:.0f}" rx="{h * .32:.0f}" ry="{h / 2:.0f}" fill="{RING}" stroke="{INK}" stroke-width="9"/>'
            + "".join(f'<ellipse cx="{hw:.0f}" cy="{-h / 2:.0f}" rx="{h * .32 * k:.0f}" ry="{h / 2 * k:.0f}" fill="none" stroke="{RING_D}" stroke-width="5"/>' for k in (.68, .4))
            + f'<ellipse cx="{-hw:.0f}" cy="{-h / 2:.0f}" rx="{h * .3:.0f}" ry="{h / 2:.0f}" fill="{BARK_D}" stroke="{INK}" stroke-width="9"/>'
            # a branch stub with two leaves on top
            + f'<path d="M-90 {-h + 4:.0f} L-130 {-h - 70:.0f}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M-90 {-h + 4:.0f} L-130 {-h - 70:.0f}" stroke="{BARK}" stroke-width="16" stroke-linecap="round"/>'
            + f'<path d="M-130 {-h - 70:.0f} c-50 -30 -80 -10 -90 20 c40 10 70 6 90 -20Z" fill="{LEAF}" stroke="{INK}" stroke-width="6"/>'
            + f'<path d="M-130 {-h - 70:.0f} c30 -50 70 -50 90 -30 c-30 30 -60 40 -90 30Z" fill="{LEAF}" stroke="{INK}" stroke-width="6"/>')
    return body


def log(p):
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="420" ry="20" fill="#000" opacity=".12"/><g id="{p}-body">{_log_shape()}</g></g>'


def vine(p, dx=400, dy=0):
    mx, my = dx / 2, dy / 2 + 60
    d = f"M0 0 Q{mx:.0f} {my:.0f} {dx:.0f} {dy:.0f}"
    leaf = lambda x, y, r: f'<path transform="translate({x:.0f} {y:.0f}) rotate({r})" d="M0 0 c14 -26 44 -30 60 -14 c-18 22 -42 26 -60 14Z" fill="{LEAF}" stroke="{INK}" stroke-width="5"/>'
    return (f'<g id="{p}"><path d="{d}" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{LEAF_D}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + leaf(dx * .3, dy * .3 + 40, -30) + leaf(dx * .65, dy * .65 + 38, 160) + '</g>')


def stick(p, flip=False):
    inner = (f'<path d="M0 0 L500 -150" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M0 0 L500 -150" stroke="{BARK_L}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M400 -120 L450 -190" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M400 -120 L450 -190" stroke="{BARK_L}" stroke-width="10" stroke-linecap="round"/>')
    return f'<g id="{p}"><g transform="scale({-1 if flip else 1} 1)">{inner}</g></g>'


def _trunk_round(x, y, s=1.0):
    """A grey trunk coming down from the top-left and curling round from below (the curl is open on the top right)."""
    d = "M-180 -420 C-120 -300 -120 -160 -110 -60 C-100 40 40 60 90 0 C120 -40 100 -90 70 -96"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" stroke="{ELINE}" stroke-width="96" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{GREY}" stroke-width="78" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{a} {b} q24 6 44 -2" stroke="{GREY_D}" stroke-width="6" fill="none" stroke-linecap="round"/>' for a, b in ((-150, -330), (-140, -260), (-136, -190), (-130, -120)))
            + f'<ellipse cx="70" cy="-96" rx="12" ry="9" fill="{ELINE}"/></g>')


def strongboard(p):
    """So strong, so gentle: a trunk lifting a log (left), a trunk tip holding one straw (right); a soft line between them."""
    big = (f'<g id="{p}-big"><g transform="translate(-330 -110) rotate(-8) scale(.62)">{_log_shape()}</g>'
           + _trunk_round(-300, -110, .9) + _head(-500, -510, .8) + '</g>')
    straw = f'<path d="M330 -170 L360 -40" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M330 -170 L360 -40" stroke="#f2cf55" stroke-width="8" stroke-linecap="round"/>'
    tipd = "M440 -420 C430 -330 420 -260 400 -200 C390 -170 370 -150 350 -150"
    small = (f'<g id="{p}-small">{straw}' + _head(390, -440, .55) + f'<path d="{tipd}" stroke="{ELINE}" stroke-width="60" fill="none" stroke-linecap="round"/>'
             f'<path d="{tipd}" stroke="{GREY}" stroke-width="46" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{a} {b} q18 4 32 -2" stroke="{GREY_D}" stroke-width="5" fill="none" stroke-linecap="round"/>' for a, b in ((412, -360), (408, -300), (398, -240)))
             + '</g>')
    return (f'<g id="{p}"><path d="M-640 0 L640 0" stroke="#c9a84a" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M80 -440 L80 -20" stroke="#c9a84a" stroke-width="8" stroke-dasharray="20 22" stroke-linecap="round"/>' + big + small + '</g>')


def _stripes(cx, cy, w, h, n, col="#e7a3a0"):
    out = ""
    for i in range(n):
        y = cy - h / 2 + (i + .5) * h / n
        for j in range(3):
            x = cx - w / 2 + (j + .5) * w / 3
            out += f'<path d="M{x - w / 8:.0f} {y:.0f} q{w / 16:.0f} -10 {w / 8:.0f} 0 t{w / 8:.0f} 0" stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return out


def _head(x, y, s=1.0):
    """A small elephant head seen from the side (facing right), the trunk goes on from its right; ear, eye and smile."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 60 C-190 -60 -120 -170 -10 -170 C80 -170 130 -110 120 -30 C114 30 80 70 30 80 L-110 90Z" fill="{GREY_L}" stroke="{ELINE}" stroke-width="10"/>'
            f'<path d="M-120 -120 C-200 -100 -220 20 -150 70 C-110 40 -100 -40 -120 -120Z" fill="{GREY}" stroke="{ELINE}" stroke-width="8"/><path d="M-130 -90 C-180 -70 -186 0 -150 34" stroke="#f3b8c4" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<circle cx="40" cy="-80" r="13" fill="{INK}"/><circle cx="45" cy="-85" r="4" fill="#fff"/><path d="M20 10 q24 18 50 6" stroke="{ELINE}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def muscleboard(p):
    """Lots and lots of muscles: a big trunk (a long rounded shape bending down) full of little curved stripes, and a magnifier."""
    d = "M-520 -170 C-260 -200 0 -170 160 -60 C260 10 300 120 300 210 L190 210 C190 140 160 70 90 20 C-40 -70 -260 -80 -520 -60Z"
    clip = f'<clipPath id="{p}-clip"><path d="{d}"/></clipPath>'
    lens = (f'<g id="{p}-lens"><circle cx="360" cy="-200" r="150" fill="#fff" stroke="{INK}" stroke-width="12"/>'
            f'<g clip-path="url(#{p}-lc)">' + _stripes(360, -200, 300, 300, 7, "#d9827f") + '</g>'
            f'<clipPath id="{p}-lc"><circle cx="360" cy="-200" r="140"/></clipPath>'
            f'<path d="M250 -90 L170 -10" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M250 -90 L170 -10" stroke="#c9a84a" stroke-width="20" stroke-linecap="round"/></g>')
    return (f'<g id="{p}">{clip}<path d="{d}" fill="{GREY}" stroke="{ELINE}" stroke-width="12"/>'
            f'<g clip-path="url(#{p}-clip)">' + _stripes(-110, 20, 860, 420, 12) + '</g>'
            f'<path d="{d}" fill="none" stroke="{ELINE}" stroke-width="12"/>'
            + _head(-560, -110, 1.0) + lens + '</g>')


def handboard(p):
    """A trunk works like a hand: left a child's hand holding a red fruit, right a trunk tip holding the same fruit."""
    fruit = lambda x, y: (f'<circle cx="{x}" cy="{y}" r="58" fill="#e8483b" stroke="{INK}" stroke-width="8"/>'
                          f'<path d="M{x} {y - 58} q6 -26 20 -34" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                          f'<ellipse cx="{x - 20}" cy="{y - 22}" rx="14" ry="9" fill="#fff" opacity=".6"/>')
    hand = (f'<g transform="translate(-330 60)"><path d="M-70 120 L-70 10 C-90 -30 -96 -70 -76 -80 C-60 -88 -50 -60 -40 -30 L-40 -110 C-40 -140 0 -140 0 -110 '
            f'L0 -40 L10 -120 C14 -150 52 -146 50 -116 L44 -40 L60 -100 C68 -126 100 -118 96 -92 L80 0 C76 60 60 100 50 120Z" fill="#f2c9a0" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>')
    tipd = "M420 -300 C410 -200 400 -110 380 -40 C370 0 340 30 300 26"
    trunk = (f'<path d="{tipd}" stroke="{ELINE}" stroke-width="80" fill="none" stroke-linecap="round"/><path d="{tipd}" stroke="{GREY}" stroke-width="64" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{a} {b} q20 4 36 -2" stroke="{GREY_D}" stroke-width="6" fill="none" stroke-linecap="round"/>' for a, b in ((390, -240), (384, -170), (374, -100))))
    return (f'<g id="{p}"><path d="M0 -300 L0 240" stroke="#c9a84a" stroke-width="8" stroke-dasharray="20 22" stroke-linecap="round"/>'
            + hand + trunk + f'<g id="{p}-fruit">' + fruit(-330, -60) + fruit(300, 90) + '</g></g>')


def drinkboard(p):
    """Drinking with the trunk: the water line at the bottom; an elephant head (right) with its trunk curled up to its open mouth, blue water
    part way up inside the trunk (San Diego Zoo: the water goes only part way up), drops falling into the mouth."""
    head = (f'<path d="M80 -120 C40 -260 140 -380 300 -380 C430 -380 500 -290 490 -170 C484 -90 440 -40 380 -20 L200 -20 C140 -30 100 -70 80 -120Z" fill="{GREY_L}" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M420 -330 C520 -300 560 -200 520 -110 C470 -120 440 -200 420 -330Z" fill="{GREY}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="230" cy="-250" r="13" fill="{INK}"/><path d="M150 -110 q30 30 70 20" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    td = "M150 -170 C60 -150 0 -60 10 60 C14 120 40 160 70 170"          # from the face down into the water
    curl = "M150 -170 C60 -150 -20 -150 -40 -240 C-50 -300 20 -320 70 -290 C110 -260 140 -170 180 -120"
    water_in = "M150 -170 C60 -150 -20 -150 -40 -240"
    return (f'<g id="{p}"><rect x="-560" y="0" width="1120" height="260" rx="30" fill="{WATER}" opacity=".85"/>'
            f'<path d="M-560 0 L560 0" stroke="{WATER_D}" stroke-width="10"/>' + head
            + f'<path d="{curl}" stroke="{ELINE}" stroke-width="74" fill="none" stroke-linecap="round"/><path d="{curl}" stroke="{GREY}" stroke-width="58" fill="none" stroke-linecap="round"/>'
            + f'<path d="{water_in}" stroke="{WATER}" stroke-width="30" fill="none" stroke-linecap="round" opacity=".95"/>'
            + f'<g id="{p}-drops">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WATER}" stroke="{WATER_D}" stroke-width="4"/>' for x, y, r in ((186, -104, 11), (176, -76, 9), (196, -56, 7))) + '</g>'
            + f'<path d="M-380 60 q40 -14 80 0 q40 14 80 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            + f'<path d="M-200 150 q40 -14 80 0 q40 14 80 0" stroke="{WATER_L}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
