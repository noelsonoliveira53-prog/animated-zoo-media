"""Pictures for za_ep57 "Whose Giant Egg Is by the Water Hole?" (Savanna week, Dec 14 2026). One new rig (the mama ostrich SITTING: art_zc_ep14's
ostrich_mom drawing, lowered onto the ground with its legs folded away), new props and one board. No character, place or older prop is drawn
differently (Tumble is art2's calf, Milo art.py's; the savanna places are art2's / art_za_ep21's / art_za_ep47's; the standing ostriches, the
big egg, the scrape nest, the egg grid and the day/night cards are art_zc_ep14's, used as they are).

Looks read on Dec 14 2026 (quotes in episodes/za_ep57.py): "Adult male ostriches have striking black-and-white plumage; immature birds and
adult females have grayish brown feathers." (San Diego Zoo Wildlife Alliance), "a shallow depression scratched in the dirt" (the same page),
"ostriches hold their wings out to help them balance when they run" (the same page). No page read gives the egg's colour: the pale egg is the
drawing only (art_zc_ep14.EGG_OST) and no line says a colour.

Kind (rig): "ostrich_sit"  the mama ostrich sitting, side view facing right, the bottom of her body at y = 0 (about 610 tall); parts as the
            ostrich's (-neck, -eye, -brow, -wing, -tail); no legs to see.
Props (drawn IN FRONT of the actors):
  featherblur(p), featherblur_l(p)  the big feathery someone hurrying past (featherblur_l runs to the LEFT): a tall brown-grey streak with
                  plume strokes, two long pale leg streaks under it and speed lines, about 700 wide and 560 tall, anchored at its bottom middle;
                  parts -a -b -c (streak pieces), -sl (speed lines).
  rock(p)         a gray, bumpy rock, about 300 wide and 210 tall, bottom at y = 0.
  ball(p)         a striped play ball, 220 across, bottom at y = 0; part -in (it turns).
  coconut(p)      a brown, hairy coconut, about 250 wide and 210 tall, bottom at y = 0.
  runboard(p)     board drawing: an ostrich running along a ground line, wings held out, speed lines behind it (parts -os, -sl; the legs are
                  <p>o-fl and <p>o-fl2); about 1400 wide, anchored at the ground line middle.
  egg_thumb(p)    the thumbnail drawing: the giant egg in its sandy scrape.
"""
import art, art2, kit
import art_zc_ep14 as A14
from art import INK

SIT = 388      # how far the body comes down when she sits (the body's underside is at about -400 in the standing drawing)


def ostrich_sit(pid, c=A14.OST_MOM):
    s = A14.ostrich(pid, c)
    s = s.replace(f'<g id="{pid}-fl2">', f'<g id="{pid}-fl2" display="none">').replace(f'<g id="{pid}-fl">', f'<g id="{pid}-fl" display="none">')
    a = f'<g id="{pid}-all">'
    assert a in s and s.endswith("</g></g>")
    return s.replace(a, a + f'<g transform="translate(0 {SIT})">')[:-len("</g></g>")] + "</g></g></g>"


# the turning points stay the standing drawing's: the parts sit inside the lowered group, and GSAP's svgOrigin is in that group's own units
art2.RIGS["ostrich_sit"] = dict(build=lambda p: ostrich_sit(p), neck="150 -580", tail="-240 -560", ear=None, legs=None, hip=0, jaw=("y", 4), eyes=["eye"], brows=["brow"])
kit.PT["ostrich_sit"] = {k: (x, y + SIT) for k, (x, y) in kit.PT["ostrich"].items() if k not in ("feet", "legs")}
kit.PT["ostrich_sit"]["feet"] = (0, 0); kit.PT["ostrich_sit"]["all"] = (40, -300)
kit.BOX["ostrich_sit"] = (-370, 380, -1010 + SIT)

FB = {"fill": "#9a8774", "line": "#6f5d4c", "plume": "#d9cbb8", "leg": "#e9c3a8"}


def featherblur(p, flip=False):
    c = FB

    def piece(n, x0, x1, h, y):
        w = x1 - x0
        pl = "".join(f'<path d="M{x0 + w * k:.0f} {y - h * .28:.0f} q{w * .1:.0f} {h * .2:.0f} {w * .2:.0f} {h * .04:.0f}" stroke="{c["plume"]}" stroke-width="13" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{x0 + w * k:.0f} {y + h * .1:.0f} q{w * .1:.0f} {h * .2:.0f} {w * .2:.0f} {h * .04:.0f}" stroke="{c["plume"]}" stroke-width="11" fill="none" stroke-linecap="round" opacity=".8"/>'
                     for k in (.14, .4, .66))
        return f'<g id="{p}-{n}"><rect x="{x0}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{c["fill"]}" stroke="{c["line"]}" stroke-width="8" opacity=".96"/>{pl}</g>'
    legs = "".join(f'<path d="M{x} -250 L{x - 90} -8" stroke="{c["leg"]}" stroke-width="26" stroke-linecap="round" opacity=".85"/>' for x in (40, 170))
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#fff6dc" stroke-width="18" stroke-linecap="round"/>' for x, y, w in ((-350, -500, 190), (-380, -400, 250), (-350, -300, 180), (-300, -110, 160)))
    inner = (f'<g id="{p}-sl">{sl}</g>{legs}' + piece("c", -330, -130, 110, -390) + piece("b", -230, 70, 170, -400) + piece("a", -60, 330, 240, -400)
             + "".join(f'<path d="M{x} {y} q30 -34 64 -30 q-12 30 -64 30Z" fill="{c["plume"]}" stroke="{c["line"]}" stroke-width="5" stroke-linejoin="round"/>' for x, y in ((-300, -200), (-180, -560), (-420, -250))))
    return f'<g id="{p}"><g transform="scale(-1 1)">{inner}</g></g>' if flip else f'<g id="{p}">{inner}</g>'


def featherblur_l(p): return featherblur(p, flip=True)


def rock(p):
    d = "M-150 0 C-170 -70 -130 -150 -60 -170 C-30 -215 50 -215 80 -170 C140 -160 170 -90 150 0Z"
    bumps = "".join(f'<path d="M{x} {y} q{w / 2} {-h} {w} 0" stroke="#7d7f86" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y, w, h in ((-110, -70, 70, 40), (-20, -120, 80, 44), (50, -50, 70, 36), (-70, -20, 60, 26)))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="170" ry="14" fill="#000" opacity=".13"/><path d="{d}" fill="#a3a6ad" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-150 0 C-160 -40 -140 -70 -110 -60 C-40 -30 80 -30 150 0Z" fill="#8b8e96"/>{bumps}'
            f'<circle cx="-40" cy="-150" r="10" fill="#c4c7cd"/><circle cx="70" cy="-110" r="8" fill="#c4c7cd"/></g>')


def ball(p):
    cols = ("#ff5a5a", "#ffd23f", "#3aa0ff", "#ffffff")
    seg = "".join(f'<path d="M0 0 L{110 * __import__("math").cos(a * 1.5708):.1f} {110 * __import__("math").sin(a * 1.5708):.1f} A110 110 0 0 1 {110 * __import__("math").cos((a + 1) * 1.5708):.1f} {110 * __import__("math").sin((a + 1) * 1.5708):.1f}Z" fill="{cols[a]}"/>'
                  for a in range(4))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="100" ry="12" fill="#000" opacity=".13"/><g transform="translate(0 -110)"><g id="{p}-in">{seg}'
            f'<circle r="26" fill="#fff" stroke="{INK}" stroke-width="6"/></g><circle r="110" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<ellipse cx="-44" cy="-50" rx="16" ry="26" fill="#fff" opacity=".7" transform="rotate(30 -44 -50)"/></g></g>')


def coconut(p):
    hairs = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#5a3a1c" stroke-width="7" stroke-linecap="round"/>' for x, y, dx, dy in
                    ((-118, -120, -24, -16), (-124, -70, -26, 6), (-70, -196, -12, -26), (10, -206, 4, -28), (84, -186, 18, -22), (122, -110, 26, -10), (118, -60, 26, 8),
                     (-60, -110, 22, 10), (10, -70, 24, 8), (40, -140, 22, -8), (-30, -50, 20, 10), (-90, -40, -16, 16), (70, -30, 18, 14)))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="120" ry="13" fill="#000" opacity=".13"/><ellipse cx="0" cy="-104" rx="124" ry="104" fill="#8a5a2c" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-112 -60 C-60 -10 60 -10 112 -60 C90 10 -90 10 -112 -60Z" fill="#6f4520"/>{hairs}'
            f'<circle cx="-26" cy="-150" r="11" fill="#3d2610"/><circle cx="22" cy="-156" r="11" fill="#3d2610"/><circle cx="2" cy="-122" r="11" fill="#3d2610"/></g>')


def runboard(p):
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#ffb85c" stroke-width="24" stroke-linecap="round"/>' for x, y, w in ((-380, -500, 320), (-340, -360, 220), (-360, -250, 180), (-300, -130, 200)))
    o = A14.ostrich(p + "o", A14.OST_MOM)
    return (f'<g id="{p}"><path d="M-700 6 H700" stroke="#c9a84a" stroke-width="22" stroke-linecap="round"/><g id="{p}-sl">{sl}</g>'
            f'<g id="{p}-os"><g transform="translate(60 0) scale(.82)">{o}</g></g></g>')


def egg_thumb(p):
    return (f'<g id="{p}">{A14.scrape_back(p + "b", 620)}<g transform="translate(0 -6)">{A14.big_egg(p + "e", 300, 380, crack=False)}</g>'
            f'<g transform="translate(0 14)">{A14.scrape_front(p + "f", 620)}</g></g>')
