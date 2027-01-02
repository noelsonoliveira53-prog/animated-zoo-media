"""Props of fs_ep01 "How Do You Brush Your Teeth?" (Fruity Friends, Jan 1 2027). Drawn around (0, 0)."""
import math
from art import SUN
import art_fruity as F


def bigbrush(col=F.AQUA, rot=0, flip=False): return lambda pid: f'<g id="{pid}"><g transform="rotate({rot}) scale(1 {-1 if flip else 1})">{F.brush(pid + "b", col)}</g></g>'


def dot(pid):
    """A tiny dot of toothpaste (pea-sized next to the brush head)."""
    return f'<g id="{pid}"><path d="M-15 0 Q-17 -15 -3 -17 Q3 -27 8 -16 Q18 -13 15 0Z" fill="#fff" stroke="#59b7cf" stroke-width="3.5" stroke-linejoin="round"/><path d="M-7 -6 q6 -6 13 -2" stroke="#8fdcea" stroke-width="4" fill="none" stroke-linecap="round"/></g>'


def tubehand(pid):
    """The tube, nozzle down at (0, 16), in Grandma Pear's gloved hand."""
    return f'<g id="{pid}">{F.tube_art(pid + "t")}{F._limb("M250 -190 C180 -170 110 -120 62 -76", "#a9c244", "#5d7a1c", 24)}<ellipse cx="38" cy="-70" rx="34" ry="28" fill="{F.GLOVE}" stroke="#5d7a1c" stroke-width="7"/><path d="M8 -84 h34 M6 -68 h34 M10 -53 h30" stroke="#d9cbb5" stroke-width="5" stroke-linecap="round"/></g>'


def tooth(pid):
    """One big clean tooth in its gum (a model: no face, so nobody's face is brushed)."""
    d = "M-150 120 C-178 20 -176 -120 -120 -160 C-80 -186 -40 -150 0 -150 C40 -150 80 -186 120 -160 C176 -120 178 20 150 120Z"
    return (f'<g id="{pid}"><path d="{d}" fill="#fffdf6" stroke="#9fb9cc" stroke-width="13" stroke-linejoin="round"/><path d="M96 -140 C140 -90 140 20 120 110 H150 C178 20 176 -120 120 -160Z" fill="#dfeaf2"/><path d="M-118 -112 q-22 50 -16 120" stroke="#fff" stroke-width="20" stroke-linecap="round" fill="none"/>'
            f'<path d="M-250 210 V120 Q-250 70 -190 76 Q-150 128 0 104 Q150 128 190 76 Q250 70 250 120 V210Z" fill="#ff9aa8" stroke="#d76377" stroke-width="11" stroke-linejoin="round"/><path d="M-210 130 q20 26 60 22" stroke="#ffc4cd" stroke-width="12" stroke-linecap="round" fill="none"/></g>')


def timer(pid):
    """A kitchen timer with a big 2; -hand turns."""
    tk = "".join(f'<path d="M0 -104 V-88" transform="rotate({a})" stroke="#7a2b2b" stroke-width="8" stroke-linecap="round"/>' for a in range(0, 360, 30))
    return (f'<g id="{pid}"><rect x="-22" y="-176" width="44" height="40" rx="10" fill="#ff7f6b" stroke="#a83c34" stroke-width="8"/><circle r="138" fill="#ff7f6b" stroke="#a83c34" stroke-width="10"/><circle r="112" fill="#fffaf0"/>{tk}'
            f'<path id="{pid}-sec" d="M0 0 V-74" stroke="#3aa856" stroke-width="13" stroke-linecap="round"/><circle r="50" fill="{SUN}" stroke="#e0a000" stroke-width="6"/><text y="32" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="88" fill="#7a2b2b">2</text></g>')


def sink(pid):
    """A pedestal sink that stands in front; -water runs, -drops fall into it."""
    return (f'<g id="{pid}"><path d="M-46 0 L-30 200 H30 L46 0Z" fill="#dff2f6" stroke="#8fb6c4" stroke-width="8"/><g id="{pid}-water" opacity="0"><path d="M112 -66 C112 -40 108 -24 108 -2" stroke="#7fd0f5" stroke-width="15" stroke-linecap="round" fill="none"/></g>'
            f'<path d="M-196 -8 C-186 70 -110 92 0 92 S186 70 196 -8Z" fill="#fff" stroke="#8fb6c4" stroke-width="9" stroke-linejoin="round"/><rect x="-212" y="-26" width="424" height="34" rx="17" fill="#fff" stroke="#8fb6c4" stroke-width="9"/>'
            f'<path d="M168 -28 V-96 Q168 -124 140 -124 Q112 -124 112 -94" stroke="#7d93a0" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M168 -28 V-96 Q168 -124 140 -124 Q112 -124 112 -94" stroke="#c3d2da" stroke-width="15" fill="none" stroke-linecap="round"/></g>')


def drops(pid):
    """The foam and water that go into the sink: white bubbles in a small arc."""
    return f'<g id="{pid}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#8fd3ec" stroke-width="5"/>' for x, y, r in ((0, 0, 15), (-16, 26, 11), (14, 34, 13), (-4, 62, 10), (22, 74, 8))) + '</g>'


def table(pid):
    """The breakfast table: two empty bowls, a cup."""
    bowl = lambda x, c: f'<path d="M{x - 82} -62 Q{x - 70} 0 {x} 0 Q{x + 70} 0 {x + 82} -62Z" fill="{c}" stroke="#7a2b2b" stroke-width="7" stroke-linejoin="round"/><ellipse cx="{x}" cy="-62" rx="82" ry="16" fill="#fffaf0" stroke="#7a2b2b" stroke-width="7"/><path d="M{x + 18} -66 L{x + 84} -116" stroke="#9fb0ba" stroke-width="11" stroke-linecap="round"/>'
    return (f'<g id="{pid}"><rect x="-470" y="30" width="44" height="260" fill="{F.WOOD_D}"/><rect x="426" y="30" width="44" height="260" fill="{F.WOOD_D}"/><rect x="-540" y="-6" width="1080" height="48" rx="18" fill="{F.WOOD}" stroke="{F.WOOD_D}" stroke-width="8"/>'
            f'<path d="M-400 38 L-360 110 L-300 42 L-240 110 L-180 42 L-120 110 L-60 42 L0 110 L60 42 L120 110 L180 42 L240 110 L300 42 L360 110 L400 38 V-8 H-400Z" fill="#fff" stroke="#e7b79b" stroke-width="5" stroke-linejoin="round"/>{bowl(-215, "#ff9db4")}{bowl(215, "#8fd6c0")}'
            f'<path d="M-36 -92 L-28 -4 H28 L36 -92Z" fill="#bfeaf5" stroke="#6bb5c9" stroke-width="7"/></g>')


def sparkle(pid):
    s = lambda x, y, k: f'<path transform="translate({x} {y}) scale({k})" d="M0 -60 L13 -13 L60 0 L13 13 L0 60 L-13 13 L-60 0 L-13 -13Z" fill="#fff" stroke="#ffd23f" stroke-width="9" stroke-linejoin="round"/>'
    return f'<g id="{pid}">{s(0, 0, 1)}{s(74, -56, .5)}{s(-62, 50, .42)}</g>'


def ring(pid):
    """Round and round: two arrows in a circle."""
    a = '<path d="M-104 -60 A120 120 0 0 1 96 -72" stroke="#fff" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M128 -30 L58 -62 L122 -116Z" fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round"/><path d="M-104 -60 A120 120 0 0 1 96 -72" stroke="#ff7f6b" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M128 -30 L58 -62 L122 -116Z" fill="#ff7f6b"/>'
    return f'<g id="{pid}">{a}<g transform="rotate(180)">{a}</g></g>'


def badge(night):
    def fn(pid):
        if night: inner = f'<circle r="120" fill="#3b3678" stroke="#fff" stroke-width="14"/>' + F._moon(-4, 0, 62) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c8"/>' for x, y, r in ((62, -50, 7), (74, 14, 5), (44, 62, 6), (-70, -56, 5)))
        else: inner = '<circle r="120" fill="#8fd8ff" stroke="#fff" stroke-width="14"/>' + "".join(f'<path d="M0 -66 V-90" transform="rotate({a})" stroke="#ffb020" stroke-width="13" stroke-linecap="round"/>' for a in range(0, 360, 45)) + f'<circle r="52" fill="{SUN}" stroke="#ffb020" stroke-width="7"/>'
        return f'<g id="{pid}">{inner}</g>'
    return fn


def namecard(pid):
    """The channel's name card for the first seconds."""
    t = lambda y, s, c, x: f'<text y="{y}" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="{s}" fill="{c}" stroke="#7a2b2b" stroke-width="20" paint-order="stroke" stroke-linejoin="round">{x}</text>'
    return (f'<g id="{pid}"><rect x="-440" y="-118" width="880" height="226" rx="70" fill="{F.LEAF}" stroke="#fffaf0" stroke-width="16"/><rect x="-414" y="-92" width="828" height="174" rx="52" fill="none" stroke="{F.LEAF_L}" stroke-width="7" stroke-dasharray="22 18"/>{t(40, 142, "#ffd23f", "Fruity Friends")}</g>')
