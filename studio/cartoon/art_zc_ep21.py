"""Pictures for zc_ep21 "How Does a Lamb Find Its Mama?" (Farm week, Nov 30 2026). New props only: no character, place or older prop is drawn
differently (Clover is art2.lamb as it is; Mama, Woolly, Daisy and Bramble are art_za_ep16's sheep as they are; the meadow, the barn and the farm are
art_za_ep16's and art2's places as they are).

Props:
  calls(p, col)  a sheep's call: three round sound arcs ")))" that open to the right, in one colour (each sheep's baa has its own colour on the
                 board: "each sheep's bleat has its own vocal signature"). Anchored at the arcs' left middle (put it at a mouth); about 200 x 220.
                 calls_pink / calls_blue / calls_gold / calls_green are the four colours; a mirrored copy (opening to the left) is calls_*_l, and one opening upward (anchored at its foot, to sit on top of a head) is calls_*_up.
  smell(p)       three soft wavy smell lines rising, with a little heart at the top (Mama sniffing her lamb). Anchored at the lines' foot; 170 x 260.
  clock(p)       a round clock with a yellow rim and a curved arrow going round it ("in just a few hours"). Anchored at its middle; radius about 190.
  heart(p)       a big pink heart. Anchored at its middle; about 240 wide.
  ear(p)         a big cupped ear card (a child's ear with a hand cupped behind it) for "listen". Anchored at its middle; about 420 x 460.
  nose(p)        a big sheep's nose card: Mama's pink nose with three smell lines going in. Anchored at its middle; about 460 x 360.
"""
import art, kit
from art import INK


def _arcs(p, col, flip=False, up=False):
    a = "".join(f'<path d="M{20 + k * 60} {-60 - k * 30} Q{70 + k * 80} 0 {20 + k * 60} {60 + k * 30}" stroke="{INK}" stroke-width="{30 - k * 2}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{20 + k * 60} {-60 - k * 30} Q{70 + k * 80} 0 {20 + k * 60} {60 + k * 30}" stroke="{col}" stroke-width="{18 - k * 2}" fill="none" stroke-linecap="round"/>'
                for k in range(3))
    inner = f'<g transform="rotate(-90)">{a}</g>' if up else (f'<g transform="scale(-1 1)">{a}</g>' if flip else a)
    return f'<g id="{p}">{inner}</g>'


COLS = {"pink": "#ff7aa2", "blue": "#4dabf7", "gold": "#ffc23c", "green": "#51cf66"}
for _n, _c in COLS.items():
    globals()[f"calls_{_n}"] = (lambda c: lambda p: _arcs(p, c))(_c)
    globals()[f"calls_{_n}_l"] = (lambda c: lambda p: _arcs(p, c, True))(_c)
    globals()[f"calls_{_n}_up"] = (lambda c: lambda p: _arcs(p, c, up=True))(_c)


def _heart_path(s=1.0):
    return (f'<path transform="scale({s})" d="M0 40 C-60 -10 -120 -40 -100 -90 C-84 -130 -30 -130 0 -90 C30 -130 84 -130 100 -90 C120 -40 60 -10 0 40Z" '
            f'fill="#ff7aa2" stroke="{INK}" stroke-width="{10 / s:.0f}" stroke-linejoin="round"/>')


def smell(p):
    w = "".join(f'<path d="M{x} 0 C{x - 30} -50 {x + 30} -90 {x} -140 C{x - 30} -180 {x + 20} -210 {x} -240" stroke="#b9a7ff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/>'
                for x in (-60, 0, 60))
    return f'<g id="{p}">{w}<g transform="translate(0 -250)">{_heart_path(.42)}</g></g>'


def heart(p):
    return f'<g id="{p}">{_heart_path(1.2)}</g>'


def clock(p):
    ticks = "".join(f'<path d="M0 -150 V-128" stroke="{INK}" stroke-width="12" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g id="{p}"><circle r="190" fill="#ffd23f" stroke="{INK}" stroke-width="12"/><circle r="160" fill="#ffffff" stroke="{INK}" stroke-width="8"/>{ticks}'
            f'<g id="{p}-hands"><path d="M0 0 V-110" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M0 0 L70 30" stroke="{INK}" stroke-width="16" stroke-linecap="round"/></g>'
            f'<circle r="16" fill="#ff7aa2" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M150 -150 A212 212 0 0 1 210 40" stroke="#ff8a3d" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M180 20 L212 64 L240 18" stroke="#ff8a3d" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def ear(p):
    skin, shade = "#f5c7a0", "#e2a87e"
    return (f'<g id="{p}"><path d="M-40 -200 C80 -230 160 -120 140 -10 C124 80 60 110 50 170 C40 230 -40 240 -70 190 C-100 140 -40 120 -60 80 C-140 40 -160 -170 -40 -200Z" '
            f'fill="{skin}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M-40 -130 C40 -150 90 -80 76 -10 C66 40 20 50 10 90" stroke="{shade}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-hand"><path d="M150 -180 C230 -150 250 0 200 140 C180 190 140 200 130 160 C170 60 170 -60 120 -150Z" fill="#eab48a" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M190 -90 q20 10 26 30 M196 0 q20 6 24 26 M184 80 q18 6 20 24" stroke="{shade}" stroke-width="9" fill="none" stroke-linecap="round"/></g></g>')


def nose(p):
    lines = "".join(f'<path d="M{x} -160 C{x - 24} -120 {x + 24} -90 {x} -50" stroke="#b9a7ff" stroke-width="14" fill="none" stroke-linecap="round"/>' for x in (-90, 0, 90))
    return (f'<g id="{p}"><g id="{p}-in">{lines}</g><ellipse cx="0" cy="60" rx="220" ry="130" fill="#f7efe2" stroke="{INK}" stroke-width="12"/>'
            f'<path d="M-60 20 l120 0 l-60 70Z" fill="#e88aa0" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M0 90 v30 M0 120 q-40 30 -70 6 M0 120 q40 30 70 6" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
