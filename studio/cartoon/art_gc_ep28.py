"""Art for gc_ep28 "What Makes the Wind Blow?" (Gizmo Explains, daily run Dec 21 2026, session_014CFVfXQfEtx811rDmHyb4T): no new place (the
story uses the lab, the bench, the yard, the beach, the meadow and the picture board); the props: Pal's kite lying flat and the kite flying with its
string, tumbling leaves, a pinwheel, a paper fan, a windsock (hanging down / standing out), a sail boat and a wind turbine, and the board pictures
(tiny bits of air, the sun warming the ground and the warm air rising, the sea breeze, the wind's levels).
Nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own."""
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2
from art_gc_ep22 import at
from art_gc_ep23 import pal, PINK, PINKL, VIOLET, YEL

RED = "#ff5a4f"; GREEN = "#5fc06a"; GREEND = "#2f8a4a"; LEAF = "#f0a030"; LEAF2 = "#e06a3a"; SAND = "#f3dca0"; SEA = "#5aaee8"; WARM = "#ff8a5a"; COOL = "#5fd0ff"


def _kite(col1=PINK, col2=VIOLET):
    return (f'<path d="M0 -170 L120 0 L0 190 L-120 0Z" fill="{col1}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M0 -170 L0 190 M-120 0 H120" stroke="{NAVY}" stroke-width="7"/><path d="M0 -170 L120 0 L0 0Z M0 0 L-120 0 L0 190Z" fill="{col2}" opacity=".55"/>'
            f'<circle cx="0" cy="0" r="18" fill="{YEL}" stroke="{NAVY}" stroke-width="6"/>')


def _tail(gid, n=5):
    bows = "".join(f'<path d="M{-22 + 8 * (k % 2)} {225 + 70 * k} l44 -16 v32Z M{22 + 8 * (k % 2)} {225 + 70 * k} l-44 -16 v32Z" fill="{[SUN, ACC, RED][k % 3]}" stroke="{NAVY}" stroke-width="5"/>' for k in range(n))
    return f'<g id="{gid}"><path d="M0 190 C40 260 -40 320 0 390 S40 520 0 580" stroke="{NAVY}" stroke-width="7" fill="none"/>{bows}</g>'


def kite_flat(pid):
    """the kite lying flat on the grass (bottom at y 0), seen a little from the side"""
    return f'<g id="{pid}"><g transform="translate(0 -40) scale(1 .3) rotate(90)">{_kite()}</g><path d="M130 -30 C200 -10 260 -20 330 -8" stroke="{NAVY}" stroke-width="6" fill="none"/></g>'


def kite(pid, sx=-520, sy=760):
    """the kite in the air at (0, 0) with its tail (-tl, swings about (0, 190)) and its string down to (sx, sy) (the flyer's hand); -k the kite
    itself (it can tilt about (0, 0))"""
    return (f'<g id="{pid}"><path d="M0 0 Q{sx * .5:.0f} {sy * .2:.0f} {sx} {sy}" stroke="#fff" stroke-width="7" fill="none"/>'
            f'<g id="{pid}-k">{_tail(pid + "-tl")}{_kite()}</g></g>')


def leaves(pid):
    """five autumn leaves resting on the grass around (0, 0); each -l0..-l4 is moved by the engine"""
    out = ""
    for k, (x, r, c) in enumerate(((-360, 20, LEAF), (-180, -30, LEAF2), (0, 60, SUN), (180, -10, LEAF), (360, 40, LEAF2))):
        out += (f'<g id="{pid}-l{k}"><g transform="translate({x} -20) rotate({r})"><path d="M-46 0 C-30 -40 30 -40 46 0 C30 40 -30 40 -46 0Z" fill="{c}" stroke="{NAVY}" stroke-width="7"/>'
                f'<path d="M-40 0 H40" stroke="{NAVY}" stroke-width="5"/></g></g>')
    return f'<g id="{pid}">{out}</g>'


def pinwheel(pid):
    """a pinwheel on a stick standing in a pot on the bench (bottom at y 0); -bl the four blades turn about (0, -330)"""
    bl = "".join(f'<path d="M0 0 L0 -130 Q90 -110 0 0Z" fill="{c}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round" transform="rotate({a})"/>' for a, c in ((0, RED), (90, SUN), (180, ACC), (270, GREEN)))
    return (f'<g id="{pid}"><path d="M-70 0 L-56 -90 H56 L70 0Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M0 -80 V-330" stroke="{NAVY}" stroke-width="22" stroke-linecap="round"/><path d="M0 -80 V-330" stroke="{SILVER}" stroke-width="10" stroke-linecap="round"/>'
            f'<g id="{pid}-bl"><g transform="translate(0 -330)">{bl}<circle r="18" fill="{YEL}" stroke="{NAVY}" stroke-width="7"/></g></g></g>')


def fan(pid):
    """a folded paper fan held at its handle (0, 0); -fn the whole fan, waved by the engine about (0, 0)"""
    folds = "".join(f'<path d="M0 0 L{200 * __import__("math").sin(a):.0f} {-200 * __import__("math").cos(a):.0f}" stroke="{NAVY}" stroke-width="5"/>' for a in [(-0.9 + 0.225 * k) for k in range(9)])
    return (f'<g id="{pid}"><g id="{pid}-fn"><path d="M0 0 L-157 -124 A200 200 0 0 1 157 -124Z" fill="{PINKL}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>{folds}'
            f'<rect x="-14" y="-20" width="28" height="70" rx="10" fill="{VIOLET}" stroke="{NAVY}" stroke-width="7"/></g></g>')


def windsock(pid):
    """a windsock on a pole (foot at y 0): -dr hangs down (a light wind), -st stands straight out to the right (a strong wind, opacity 0)"""
    rings = lambda: "".join(f'<path d="M{x} -40 V40" stroke="#fff" stroke-width="16"/>' for x in (60, 140, 220))
    st = (f'<path d="M0 -60 L300 -34 V34 L0 60Z" fill="{RED}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>{rings()}')
    dr = f'<g transform="rotate(72)">{st}</g>'
    return (f'<g id="{pid}"><path d="M0 0 V-560" stroke="{NAVY}" stroke-width="26" stroke-linecap="round"/><path d="M0 0 V-560" stroke="{STEEL}" stroke-width="12" stroke-linecap="round"/>'
            f'<g transform="translate(0 -540)"><g id="{pid}-dr">{dr}</g><g id="{pid}-st" opacity="0">{st}</g><circle r="16" fill="{SUN}" stroke="{NAVY}" stroke-width="7"/></g></g>')


def sailboat(pid):
    """a little sail boat (waterline at y 0); -sl its sail fills out (scaleX) about (0, -60)"""
    return (f'<g id="{pid}"><path d="M-170 -40 H170 L120 30 H-120Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/><path d="M0 -40 V-400" stroke="{NAVY}" stroke-width="14"/>'
            f'<g id="{pid}-sl"><path d="M12 -390 Q170 -230 12 -70Z" fill="#fff" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>'
            f'<path d="M-260 40 q40 -20 80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="{COOL}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def turbine(pid):
    """a wind turbine (foot at y 0); -bl the three blades turn about (0, -560)"""
    bl = "".join(f'<path d="M0 0 C-22 -60 -16 -220 0 -300 C16 -220 22 -60 0 0Z" fill="#fff" stroke="{NAVY}" stroke-width="8" transform="rotate({a})"/>' for a in (0, 120, 240))
    return (f'<g id="{pid}"><path d="M-30 0 L-12 -560 H12 L30 0Z" fill="#fff" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
            f'<g id="{pid}-bl"><g transform="translate(0 -560)">{bl}<circle r="30" fill="{STEEL}" stroke="{NAVY}" stroke-width="8"/></g></g></g>')


def _arrow(gid, x1, y1, x2, y2, col, op=0): return f'<g id="{gid}" opacity="{op}">{art.arrow(gid + "a", x1, y1, x2, y2, col)}</g>'


def _sun(x, y, r=90):
    rays = "".join(f'<path d="M0 {-r - 20} V{-r - 60}" stroke="{SUN}" stroke-width="16" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f'<g transform="translate({x} {y})">{rays}<circle r="{r}" fill="{SUN}" stroke="{NAVY}" stroke-width="10"/><circle cx="-28" cy="-10" r="9" fill="{NAVY}"/><circle cx="28" cy="-10" r="9" fill="{NAVY}"/><path d="M-30 24 Q0 50 30 24" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/></g>'


# ------------------------------------------------------------------ board pictures (about x -700..700, y -620..0)
def bd_air(pid):
    """a window of air seen very close: many tiny bits (-d, the engine slides them), a magnifier ring; -w the word strip WIND (opacity 0)"""
    import random
    r = random.Random(28)
    dots = "".join(f'<circle cx="{r.randint(-560, 560)}" cy="{r.randint(-560, -60)}" r="{r.randint(10, 18)}" fill="{c}" stroke="{NAVY}" stroke-width="4"/>' for c in [ACC, "#fff", COOL, YEL] * 14)
    return (f'<g id="{pid}"><rect x="-640" y="-620" width="1280" height="620" rx="40" fill="#cfeeff" stroke="{NAVY}" stroke-width="13"/>'
            f'<clipPath id="{pid}c"><rect x="-640" y="-620" width="1280" height="620" rx="40"/></clipPath><g clip-path="url(#{pid}c)"><g id="{pid}-d">{dots}</g><g id="{pid}-d2"><g transform="translate(1280 0)">{dots}</g></g></g>'
            f'{_arrow(pid + "-w", -420, -310, 420, -310, SUN)}</g>')


def bd_rise(pid):
    """the sun over the ground: the ground glows warm (-g, opacity 0), warm air rises (-w0..-w2 arrows up), cooler air slides in from both
    sides (-c0, -c1); all opacity 0"""
    ground = f'<rect x="-700" y="-130" width="1400" height="130" rx="20" fill="#9a6a3a" stroke="{NAVY}" stroke-width="12"/><path d="M-700 -130 H700" stroke="{GREEN}" stroke-width="26"/>'
    glow = f'<g id="{pid}-g" opacity="0"><rect x="-300" y="-150" width="600" height="40" rx="20" fill="{WARM}" opacity=".85"/></g>'
    ups = "".join(_arrow(f"{pid}-w{k}", x, -170, x, -470, WARM) for k, x in enumerate((-180, 0, 180)))
    cool = _arrow(pid + "-c0", -660, -210, -330, -210, COOL) + _arrow(pid + "-c1", 660, -210, 330, -210, COOL)
    return f'<g id="{pid}">{_sun(0, -540, 70)}{ground}{glow}{ups}{cool}</g>'


def bd_beach(pid):
    """the beach in the daytime: warm sand at the left, the sea at the right; -w warm air rises over the sand, -c the cool sea breeze blows in
    from the sea to the land (opacity 0)"""
    return (f'<g id="{pid}">{_sun(-380, -520, 64)}<path d="M-700 -140 H40 L120 0 H-700Z" fill="{SAND}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M40 -140 H700 V0 H120Z" fill="{SEA}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} -90 q30 -14 60 0 t60 0" stroke="#d8f1ff" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (220, 460))
            + _arrow(pid + "-w", -330, -170, -330, -450, WARM) + _arrow(pid + "-c", 560, -230, -180, -230, COOL) + "</g>")


def _tree(x, s, gid, h=300):
    return (f'<g transform="translate({x} -40) scale({s})"><rect x="-16" y="-{h}" width="32" height="{h}" rx="10" fill="#8a5a32" stroke="{NAVY}" stroke-width="7"/>'
            f'<g id="{gid}"><circle cx="0" cy="-{h + 70}" r="110" fill="{GREEN}" stroke="{NAVY}" stroke-width="8"/><circle cx="-60" cy="-{h + 20}" r="62" fill="#6fcf6a"/><circle cx="60" cy="-{h + 30}" r="60" fill="#55b552"/></g></g>')


def bd_scale(pid):
    """three little pictures, gentle to strong: -s1 a light breeze (a bush whose leaves rustle, -t1), -s2 a gentle breeze (a small flag stretched
    out), -s3 a stronger wind (a small tree that sways, -t3, about its foot); each panel opacity 0, with 1, 2 and 3 wind lines"""
    def panel(k, x, inner):
        lines = "".join(f'<path d="M{-150 + 6 * j} {-470 + 34 * j} h{70 + 30 * k}" stroke="{ACC}" stroke-width="10" stroke-linecap="round"/>' for j in range(k))
        return f'<g id="{pid}-s{k}" opacity="0"><g transform="translate({x} 0)"><rect x="-210" y="-600" width="420" height="600" rx="30" fill="#e8f6ff" stroke="{NAVY}" stroke-width="11"/><rect x="-210" y="-60" width="420" height="60" rx="20" fill="{GREEN}"/>{inner}{lines}</g></g>'
    flag = (f'<path d="M-40 -40 V-400" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/><path d="M-34 -395 L150 -360 L-34 -320Z" fill="{RED}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>')
    return (f'<g id="{pid}">' + panel(1, -470, _tree(0, .8, pid + "-t1", 160)) + panel(2, 0, flag)
            + panel(3, 470, f'<g id="{pid}-t3">{_tree(0, .75, pid + "-t3x", 280)}</g>') + "</g>")


def bd_uses(pid):
    """what wind can do: a sail boat at the left, a wind turbine at the right (its -bl turn)"""
    return (f'<g id="{pid}"><rect x="-700" y="-100" width="700" height="100" rx="20" fill="{SEA}" stroke="{NAVY}" stroke-width="11"/>{at(-350, -90, sailboat(pid + "b"), .95)}'
            f'<rect x="60" y="-60" width="640" height="60" rx="20" fill="{GREEN}" stroke="{NAVY}" stroke-width="11"/>{at(380, -50, turbine(pid + "t"), .95)}</g>')
