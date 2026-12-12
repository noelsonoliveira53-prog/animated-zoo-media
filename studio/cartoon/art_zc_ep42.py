"""Pictures for zc_ep42 "Why Do Meerkats Stand Up Tall?" (Desert week, Dec 12 2026). One new rig kind and new props only: no character, place
or older prop is drawn differently (the meerkats are art_za_ep48's rigs, the hill with a hole is art_za_ep48.guardhill, Sandy is art.py's
calf, the places are art_za_ep23's and art_za_ep27's, used as they are). Props are drawn IN FRONT of the actors.

Read on Dec 12 2026 (quotes in the episode docstring): "Meerkats have thin fur and dark skin on their stomachs" (San Diego Zoo Wildlife
Alliance); "A nearly bald patch of darker skin acts like a solar panel to soak up the sun's rays." (Cincinnati Zoo). art_za_ep48's rigs give
the meerkat a light belly (a drawing choice there), so this lesson, which is about the tummy, uses a new kind with the darker, thin-furred
patch on the lower belly.

Kinds:
  "meerkat_sun"   art_za_ep48.meerkat_up (upright, side view facing right, feet at y 0, about 440 tall) with a darker skin patch on the lower
                  belly (part -belly) and a few thin fur strokes on it. Same parts, PT and BOX as "meerkat_up".
Props:
  lookboard(p)    a picture board, about 1500 wide, anchored at the ground line middle: on the left a meerkat stands up tall on a sand mound
                  (part -hi) and a dashed line of sight goes far away over tall grass to a little tree (part -lh, hidden); in the middle a
                  meerkat on four legs, down low behind the grass (part -lo), and its short line of sight stops at the grass (part -ll, hidden).
                  The little tree far away: part -tree.
  glarecard(p)    a sunny card, 1300 x 760, anchored at its middle: the sun at the top left with bright rays (part -rays) coming down toward a big
                  meerkat face (part -face) whose dark eye patch has a dashed ring round it (part -ring, hidden); a pair of sunglasses at the
                  bottom right (part -glasses).
  bellycard(p)    a sunny card, 1300 x 760, anchored at its middle: the sun at the top left (part -sun), its warm rays (part -rays, hidden) going
                  to a big standing meerkat (part -mk, kind meerkat_sun) whose belly patch has a dashed ring (part -ring, hidden); little warm
                  wavy lines beside the tummy (part -warm, hidden).
"""
import art2, kit
from art import INK
import art_za_ep48 as A48
import art_za_ep33 as A33

MK = A48.MK
SKIN = "#9c6a3e"; SKIN_L = "#b07c4a"


def meerkat_sun(pid, c=MK):
    """art_za_ep48.meerkat_up with the darker belly patch drawn over its light belly (inside the body, under the arms and the head)."""
    s = A48.meerkat_up(pid, c)
    light = 'C20 -30 4 -60 2 -130 C0 -200 4 -260 14 -300Z" fill="' + c["light"] + '"/>'
    i = s.index(light) + len(light)
    patch = (f'<g id="{pid}-belly"><path d="M22 -200 C46 -196 56 -150 54 -100 C52 -70 46 -48 38 -38 C24 -44 16 -80 16 -120 C16 -160 16 -190 22 -200Z" fill="{SKIN}"/>'
             f'<path d="M28 -186 C40 -176 46 -150 46 -126" stroke="{SKIN_L}" stroke-width="5" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x} {y} l6 -10" stroke="{c["light"]}" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
                       for x, y in ((24, -170), (36, -150), (28, -126), (42, -110), (30, -90), (40, -70)))
             + '</g>')
    return s[:i] + patch + s[i:]


art2.RIGS["meerkat_sun"] = dict(A48._UP, build=lambda p: meerkat_sun(p))
kit.PT["meerkat_sun"] = dict(kit.PT["meerkat_up"])
kit.BOX["meerkat_sun"] = kit.BOX["meerkat_up"]


def _card(W, H, sky="#9fdcff", sand="#f0c878", horizon=120):
    return (f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="{sky}"/>'
            f'<path d="M{-W / 2} {horizon} C{-W / 4} {horizon - 30} {W / 4} {horizon + 20} {W / 2} {horizon - 10} V{H / 2 - 44} Q{W / 2} {H / 2} {W / 2 - 44} {H / 2} '
            f'H{-W / 2 + 44} Q{-W / 2} {H / 2} {-W / 2} {H / 2 - 44}Z" fill="{sand}"/>')


def _frame(W, H): return f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'


def _grass(x, y, s=1.0):
    blades = "".join(f'<path d="M{x + dx} {y} q{dx * .4} -{h * .6} {dx * .9} -{h}" stroke="#2c8048" stroke-width="{16 * s}" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{x + dx} {y} q{dx * .4} -{h * .6} {dx * .9} -{h}" stroke="#5cbf6e" stroke-width="{9 * s}" fill="none" stroke-linecap="round"/>'
                     for dx, h in ((-40 * s, 200 * s), (-14 * s, 250 * s), (12 * s, 230 * s), (38 * s, 190 * s), (0, 170 * s)))
    return blades


def _tree(x, y, s=1.0):
    return (f'<path d="M{x} {y} v-{120 * s}" stroke="{INK}" stroke-width="{30 * s}" stroke-linecap="round"/><path d="M{x} {y} v-{120 * s}" stroke="#a8743c" stroke-width="{18 * s}" stroke-linecap="round"/>'
            f'<ellipse cx="{x}" cy="{y - 150 * s}" rx="{110 * s}" ry="{60 * s}" fill="#5cbf6e" stroke="{INK}" stroke-width="{8 * s}"/>'
            f'<ellipse cx="{x - 30 * s}" cy="{y - 168 * s}" rx="{40 * s}" ry="{18 * s}" fill="#8fd9a0"/>')


def lookboard(p):
    ground = '<ellipse cx="0" cy="14" rx="820" ry="44" fill="#e6cd72"/>'
    mound = '<path d="M-720 10 C-700 -110 -600 -150 -480 -150 C-360 -150 -260 -110 -240 10Z" fill="#f0c878" stroke="#d9a854" stroke-width="10" stroke-linejoin="round"/>'
    hi = f'<g id="{p}-hi"><g transform="translate(-480 -140) scale(.8)">{A48.meerkat_up(p + "kh")}</g></g>'
    lo = f'<g id="{p}-lo"><g transform="translate(-160 0) scale(.62)">{A48.meerkat(p + "kl", A48.MK_C)}</g></g>'
    grass = _grass(120, 10, 1.2)
    tree = f'<g id="{p}-tree">{_tree(640, 0, .9)}</g>'
    # the tall one's eye: about (-480 + 42*.8, -140 - 376*.8) = (-446, -441); the low one's eye: about (-160 + 178*.62, -196*.62) = (-50, -122)
    lh = (f'<g id="{p}-lh" opacity="0"><path d="M-420 -440 L600 -170" stroke="#ff7a2a" stroke-width="14" stroke-dasharray="34 26" fill="none" stroke-linecap="round"/>'
          f'<circle cx="640" cy="-150" r="150" fill="none" stroke="#ff7a2a" stroke-width="10" stroke-dasharray="24 18"/></g>')
    ll = f'<g id="{p}-ll" opacity="0"><path d="M-30 -124 L60 -124" stroke="#3aa0ff" stroke-width="14" stroke-dasharray="26 20" fill="none" stroke-linecap="round"/></g>'
    return f'<g id="{p}">{ground}{tree}{mound}{hi}{lo}{grass}{lh}{ll}</g>'


def _glasses(p):
    lens = lambda x: f'<ellipse cx="{x}" cy="0" rx="78" ry="58" fill="#2a2440" stroke="{INK}" stroke-width="10"/><path d="M{x - 44} -26 q20 -16 44 -14" stroke="#7d74a8" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{p}-glasses"><path d="M-30 -6 q30 -22 60 0" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M-180 -18 l-70 -20 M180 -18 l70 -20" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>{lens(-100)}{lens(100)}</g>')


def glarecard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    rays = (f'<g id="{p}-rays">' + "".join(f'<path d="M-470 -250 L{x} {y}" stroke="#fff3a0" stroke-width="{w}" stroke-linecap="round" opacity=".8"/>'
                                          for x, y, w in ((-60, -60, 26), (-10, 20, 18), (-120, 40, 22), (40, -110, 16))) + '</g>')
    sun = f'<g transform="translate(-470 -250)">{A33._sun(84)}</g>'
    face = f'<g id="{p}-face"><g transform="translate(-30 80) scale(2.6)">{A48._head(p + "f", MK, 0, 0, 58)}</g></g>'
    # the eye patch of the head: centre (26, -10) of the head, times 2.6, from (-30, 80): about (38, 54)
    ring = f'<g id="{p}-ring" opacity="0"><ellipse cx="38" cy="54" rx="120" ry="104" fill="none" stroke="#ff4f8b" stroke-width="12" stroke-dasharray="30 20"/></g>'
    gl = f'<g transform="translate(400 230) scale(.85)">{_glasses(p)}</g>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{_card(W, H, horizon=200)}{rays}{sun}{face}{ring}{gl}</g>{_frame(W, H)}</g>'


def bellycard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sun = f'<g id="{p}-sun" transform="translate(-450 -230)">{A33._sun(84)}</g>'
    rays = (f'<g id="{p}-rays" opacity="0">' + "".join(f'<path d="M-450 -230 L{x} {y}" stroke="#ffb81f" stroke-width="{w}" stroke-linecap="round" opacity=".75"/>'
                                                      for x, y, w in ((200, 40, 22), (200, 130, 22), (190, 220, 18))) + '</g>')
    # the meerkat at (140, 330), scale 1.3: its belly patch about (140 + 36*1.3, 330 - 120*1.3) = (187, 174)
    mk = f'<g id="{p}-mk"><g transform="translate(140 330) scale(1.3)">{meerkat_sun(p + "m")}</g></g>'
    ring = f'<g id="{p}-ring" opacity="0"><ellipse cx="188" cy="176" rx="72" ry="128" fill="none" stroke="#ff4f8b" stroke-width="12" stroke-dasharray="28 18"/></g>'
    warm = (f'<g id="{p}-warm" opacity="0">' + "".join(f'<path d="M{x} {y} q18 -22 0 -44 q-18 -22 0 -44" stroke="#ff7a2a" stroke-width="10" fill="none" stroke-linecap="round"/>'
                                                      for x, y in ((330, 260), (380, 200), (330, 140))) + '</g>')
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{_card(W, H, horizon=230)}{rays}{sun}{mk}{ring}{warm}</g>{_frame(W, H)}</g>'
