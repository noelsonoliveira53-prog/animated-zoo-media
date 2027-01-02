"""Pictures for zc_ep32 "What Do Hedgehogs Eat at Night?" (Night forest week, Dec 6 2026). New props only: no character, place or older prop is
drawn differently (Hazel is art2 "hedgehog" as she is; the night places are art_za_ep17's and art_za_ep29's, used as they are).

The food is drawn WITHOUT faces (a snack with a smiling face that Hazel eats is not for ages 2-6): simple, bright, friendly shapes.
Props (drawn IN FRONT of the actors; every one anchored at the middle of its foot unless said):
  food_beetle(p)   a shiny round beetle, side view, facing right: dark blue-green wing case with a shine, six little legs, two feelers. About 220 wide.
  food_cat(p)      a green caterpillar, side view, facing right: seven round segments with yellow spots, a round head with two feelers. About 300 wide.
                   #<p>-b is the body (it can squash and stretch for the wiggle).
  food_worm(p)     a pink earthworm lying in a wave, with rings and the pale band. About 260 wide.
  food_earwig(p)   a brown earwig, side view, facing right: a long body, a curved pair of tail pincers at the back, six legs, two feelers. About 260 wide.
  food_milli(p)    a brown millipede, side view, facing right: twelve round segments, two little legs under each one, two feelers. About 360 wide.
                   #<p>-legs can shuffle.
  wormhole(p)      a little mound of dark soil with a hole; the worm #<p>-w stands up out of it (a translate only: move it down to hide it in the hole).
                   The mound's front is drawn over the worm's foot. About 260 wide.
  greenleaf(p)     a big green leaf lying on the ground with its stem, for the caterpillar to sit on. About 460 wide, 60 tall.
  sensecard(p, k)  a round picture card (radius 150), anchored at its MIDDLE: "eye" (a big sleepy eye, a little blurry), "nose" (Hazel's dark nose
                   with smell lines), "ear" (a round cream ear with sound waves).
  snuffle(p)       little white puffs and curls in front of a nose (the snuffle and snort noises). Anchored at the left middle. #<p>-a, #<p>-b, #<p>-c.
"""
import art
from art import INK

BUG_DARK, BUG_SHELL, BUG_SHINE = "#24345a", "#2f7f8a", "#8fe0e6"


def _legs(xs, y, dx=18, h=34, col=INK, w=7):
    return "".join(f'<path d="M{x} {y} l{dx} {h}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for x in xs)


def food_beetle(p):
    legs = _legs((-60, -10, 40), -36, 16, 36) + _legs((-40, 10, 60), -36, -16, 36)
    return (f'<g id="{p}"><ellipse cx="0" cy="2" rx="110" ry="10" fill="#000" opacity=".18"/>{legs}'
            f'<ellipse cx="-6" cy="-62" rx="96" ry="58" fill="{BUG_SHELL}" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-6 -120 Q10 -62 -6 -6" stroke="{INK}" stroke-width="6" fill="none"/>'
            f'<ellipse cx="-44" cy="-92" rx="34" ry="12" fill="{BUG_SHINE}" opacity=".7" transform="rotate(-14 -44 -92)"/>'
            f'<circle cx="98" cy="-52" r="30" fill="{BUG_DARK}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M112 -76 q14 -26 40 -32 M100 -80 q4 -30 22 -44" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def food_cat(p):
    segs = "".join(f'<circle cx="{x}" cy="-36" r="32" fill="{"#7ccf4a" if k % 2 else "#94dd5e"}" stroke="{INK}" stroke-width="7"/>'
                   f'<circle cx="{x}" cy="-50" r="7" fill="#ffe14d"/>' for k, x in enumerate(range(-150, 90, 40)))
    legs = "".join(f'<path d="M{x} -6 v10" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for x in range(-150, 90, 40))
    return (f'<g id="{p}"><ellipse cx="-20" cy="4" rx="170" ry="10" fill="#000" opacity=".15"/><g id="{p}-b">{legs}{segs}'
            f'<circle cx="120" cy="-46" r="38" fill="#6cc040" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M112 -82 l-10 -28 M132 -82 l12 -26" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="100" cy="-110" r="7" fill="{INK}"/><circle cx="146" cy="-108" r="7" fill="{INK}"/></g></g>')


def _worm_path(d, p_id=""):
    return (f'<path d="{d}" stroke="{INK}" stroke-width="46" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="#ef9a9a" stroke-width="32" fill="none" stroke-linecap="round"/>')


def food_worm(p):
    d = "M-120 -24 q32 -50 64 0 t64 0 t64 0 t40 -10"
    rings = "".join(f'<path d="M{x} {-38 if k % 2 else -12} v18" stroke="#c96a6a" stroke-width="5"/>' for k, x in enumerate((-96, -64, -30, 4, 40, 74, 104)))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="140" ry="9" fill="#000" opacity=".15"/>{_worm_path(d)}{rings}'
            f'<path d="M10 -40 q8 18 0 36" stroke="#f7c0c0" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def food_earwig(p):
    legs = _legs((-50, 0, 50), -26, 18, 26) + _legs((-30, 20, 70), -26, -18, 26)
    body = "M-110 -36 C-110 -64 60 -70 110 -50 C130 -42 130 -26 110 -20 C60 -6 -110 -10 -110 -36Z"
    return (f'<g id="{p}"><ellipse cx="0" cy="2" rx="150" ry="9" fill="#000" opacity=".15"/>{legs}'
            f'<path d="M-104 -40 C-150 -60 -170 -30 -150 -8 M-104 -30 C-140 -10 -160 -20 -150 -8" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-104 -40 C-150 -60 -170 -30 -150 -8 M-104 -30 C-140 -10 -160 -20 -150 -8" stroke="#c8743a" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="{body}" fill="#a85a2e" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M{x} -60 q6 22 0 44" stroke="#7a3f1e" stroke-width="5" fill="none"/>' for x in (-60, -20, 20, 56))
            + f'<ellipse cx="-30" cy="-54" rx="40" ry="8" fill="#e0a070" opacity=".6"/>'
            f'<circle cx="118" cy="-36" r="22" fill="#7a3f1e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M130 -52 q20 -24 46 -26 M122 -56 q10 -28 30 -38" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def food_milli(p):
    xs = list(range(-160, 160, 28))
    legs = "".join(f'<path d="M{x - 6} -12 l-6 16 M{x + 6} -12 l6 16" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for x in xs)
    segs = "".join(f'<circle cx="{x}" cy="-34" r="24" fill="{"#8a5a3a" if k % 2 else "#a06a44"}" stroke="{INK}" stroke-width="6"/>' for k, x in enumerate(xs))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="190" ry="9" fill="#000" opacity=".15"/><g id="{p}-legs">{legs}</g>{segs}'
            f'<circle cx="180" cy="-38" r="26" fill="#6a4028" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M192 -58 q16 -22 38 -24 M182 -62 q6 -26 24 -36" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def wormhole(p):
    d = "M0 0 C-8 -60 22 -100 6 -150 C-4 -180 10 -200 24 -206"
    worm = (f'<g id="{p}-w">{_worm_path(d)}'
            + "".join(f'<path d="M{x - 14} {y} h28" stroke="#c96a6a" stroke-width="5"/>' for x, y in ((0, -40), (6, -80), (12, -120), (6, -160)))
            + '<path d="M-6 -96 h30" stroke="#f7c0c0" stroke-width="14" stroke-linecap="round"/></g>')
    back = '<ellipse cx="0" cy="-10" rx="70" ry="22" fill="#2a1a12"/>'
    front = ('<path d="M-130 0 C-120 -40 -70 -50 -60 -14 C-40 4 40 4 60 -14 C70 -50 120 -40 130 0Z" fill="#6a4a32" stroke="#3a281a" stroke-width="7"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#4a3222"/>' for x, y in ((-100, -16), (-80, -30), (90, -20), (110, -10), (70, -30))))
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="150" ry="10" fill="#000" opacity=".18"/>{back}<clipPath id="{p}-cl"><rect x="-200" y="-400" width="400" height="390"/></clipPath><g clip-path="url(#{p}-cl)">{worm}</g>{front}</g>'


def greenleaf(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="6" rx="240" ry="14" fill="#000" opacity=".15"/>'
            f'<path d="M-230 -10 C-150 -70 140 -70 230 -10 C140 30 -150 30 -230 -10Z" fill="#4fae4a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-230 -10 H200 M-120 -10 l40 -30 M-20 -10 l40 -34 M80 -10 l40 -30 M-120 -10 l40 24 M-20 -10 l40 26 M80 -10 l40 22" stroke="#2f8a3a" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M-230 -10 q-40 10 -60 40" stroke="#3f8a3a" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def sensecard(p, k):
    if k == "eye":
        inner = ('<rect x="-150" y="-150" width="300" height="300" fill="#cfd8ff"/>'
                 '<ellipse cx="0" cy="0" rx="96" ry="62" fill="#ffffff" stroke="#24345a" stroke-width="10"/><circle cx="0" cy="4" r="40" fill="#3a2a20"/>'
                 '<circle cx="-12" cy="-8" r="11" fill="#fff"/><path d="M-100 -6 Q0 -84 100 -6" fill="#e9d2b0" stroke="#24345a" stroke-width="10"/>'
                 '<ellipse cx="0" cy="0" rx="130" ry="96" fill="#ffffff" opacity=".35"/>'
                 '<path d="M-118 64 q30 -14 60 0 t60 0 t60 0" stroke="#ffffff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>')
    elif k == "nose":      # Hazel's snout in profile (spines at the top left, cream snout, dark nose at the tip) with smell lines at the tip
        sp = "".join(f'<path d="M{-170 + 40 * j} {-40 - 18 * j} l-26 -60" stroke="#5a3a2a" stroke-width="14" stroke-linecap="round"/>' for j in range(4))
        inner = ('<rect x="-150" y="-150" width="300" height="300" fill="#cfeec8"/>'
                 '<path d="M-170 -150 L-170 -30 C-120 -60 -60 -100 -20 -150Z" fill="#8a5a3a"/>' + sp +
                 '<path d="M-170 -10 C-110 -70 -20 -60 40 0 C70 26 96 40 96 64 C96 92 60 100 20 92 C-60 80 -130 90 -170 110Z" fill="#f2dcbc" stroke="#5a3a2a" stroke-width="9"/>'
                 '<circle cx="-70" cy="0" r="16" fill="#2a2320"/><circle cx="-75" cy="-5" r="5" fill="#fff"/><ellipse cx="-40" cy="44" rx="18" ry="11" fill="#ff8fb1" opacity=".6"/>'
                 '<circle cx="92" cy="62" r="30" fill="#2a2320" stroke="#5a3a2a" stroke-width="5"/><circle cx="84" cy="54" r="8" fill="#fff" opacity=".7"/>'
                 + "".join(f'<path d="M{x} 20 q-14 -18 0 -36 t0 -36 t0 -36" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round"/>'
                           f'<path d="M{x} 20 q-14 -18 0 -36 t0 -36 t0 -36" stroke="#7a4a2a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (70, 110, 150)))
    else:
        inner = ('<rect x="-150" y="-150" width="300" height="300" fill="#dff5e6"/>'
                 '<circle cx="-30" cy="10" r="74" fill="#f2dcbc" stroke="#5a3a2a" stroke-width="10"/><circle cx="-26" cy="16" r="38" fill="#f6b8c6"/>'
                 + "".join(f'<path d="M{60 + 26 * k} {-30 - 14 * k} q{24 + 8 * k} {40 + 14 * k} 0 {80 + 28 * k}" stroke="#2f8a6a" stroke-width="10" fill="none" stroke-linecap="round"/>' for k in range(3)))
    return (f'<g id="{p}"><clipPath id="{p}-c"><circle r="150"/></clipPath><g clip-path="url(#{p}-c)">{inner}</g>'
            f'<circle r="150" fill="none" stroke="{INK}" stroke-width="12"/></g>')


def snuffle(p):
    puff = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#9fb0d8" stroke-width="4"/>'
    curl = lambda x, y: f'<path d="M{x} {y} q20 -24 40 0 q10 14 -6 18" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{p}"><g id="{p}-a">{puff(20, 0, 14)}{puff(44, -12, 10)}</g><g id="{p}-b">{puff(70, 10, 16)}{curl(86, -24)}</g>'
            f'<g id="{p}-c">{puff(120, -4, 12)}{curl(130, 20)}</g></g>')
