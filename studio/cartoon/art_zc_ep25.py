"""Pictures for zc_ep25 "How Do Elephants Talk to Each Other?" (Savanna week, Dec 2 2026). New props only: no character, place or older prop is
drawn differently (Tumble and Mama are art2.elephant as they are; savanna, bigtree, river, zoo, zoo_eve, paper and paper_blue as they are).

Props:
  rumble(p)     a low elephant rumble: three thick, slow, wavy purple arcs ")))" opening to the right (-r1, -r2, -r3 from the inside out).
                Anchored at the arcs' left middle (put it at a mouth or trunk); about 330 x 380. rumble_l opens to the left.
  feel(p)       a board: a strip of ground cut open (grass on top, brown soil under it) with a big grey elephant foot standing on it (-foot,
                four toenails), three wavy purple ground waves in the soil coming from the left to the foot (-w1, -w2, -w3, hidden), little yellow
                "feel" sparks round the foot (-spark, hidden) and the tip of a trunk resting on the ground at the right (-trunk, hidden).
                Anchored at the middle of the ground line; about 1000 x 640 (foot top at y -420, soil bottom at y 220).
  burst(p)      a trumpet burst: yellow and white zig-zag rays fanning up and to the right from one point. Anchored at that point; about 300 x 300.
  boardele(p)   Mama elephant on a board (art2.elephant, facing right) with a rumble at her mouth (-rm, its arcs -rm-r1..3). Anchored at her feet.
"""
import art2
from art import INK

PURP, PURP2, SOIL, SOIL2 = "#9775fa", "#d0bfff", "#b07a4a", "#8c5a32"


def _wave_arc(k):           # one wavy arc: a ")" shape whose line wobbles, so it reads as a low, rolling sound
    x0, h = 30 + k * 85, 90 + k * 50
    pts = []
    for n in range(9):
        t = n / 8; y = -h + 2 * h * t; bow = 70 + k * 30
        x = x0 + bow * (1 - (2 * t - 1) ** 2) + (6 if n % 2 else -6)
        pts.append((x, y))
    d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(f"Q{(pts[i][0] + pts[i + 1][0]) / 2 + (8 if i % 2 else -8):.0f} {(pts[i][1] + pts[i + 1][1]) / 2:.0f} {pts[i + 1][0]:.0f} {pts[i + 1][1]:.0f}" for i in range(8))
    return d


def rumble(p, flip=False):
    a = "".join(f'<g id="{p}-r{k + 1}"><path d="{_wave_arc(k)}" stroke="{INK}" stroke-width="{34 - k * 3}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{_wave_arc(k)}" stroke="{PURP if k != 1 else "#b197fc"}" stroke-width="{20 - k * 3}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
                for k in range(3))
    return f'<g id="{p}">' + (f'<g transform="scale(-1 1)">{a}</g>' if flip else a) + '</g>'


def rumble_l(p): return rumble(p, True)


def feel(p):
    """Mama (art2.elephant, facing right, scale .62) standing on a strip of ground cut open; the ground waves come from the right, under the grass,
    towards her feet; sparks at her feet (-spark) and at her trunk tip (-tspark)."""
    ground = (f'<rect x="-500" y="0" width="1000" height="220" rx="36" fill="{SOIL}" stroke="{INK}" stroke-width="12"/>'
              f'<rect x="-500" y="-26" width="1000" height="56" rx="26" fill="#7cc66b" stroke="{INK}" stroke-width="12"/>'
              + "".join(f'<path d="M{x} -20 l{-8 + (x % 3) * 8} -36" stroke="#3f9a4a" stroke-width="12" stroke-linecap="round"/>' for x in range(-470, 471, 52))
              + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOIL2}"/>' for x, y, r in ((-420, 170, 14), (-250, 190, 10), (330, 175, 12), (440, 120, 9), (180, 195, 9))))
    waves = "".join(f'<g id="{p}-w{k + 1}" opacity="0"><path d="M{460 - k * 110} {70 + k * 45} q-40 -36 -80 0 t-80 0 t-80 0 t-80 0" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round"/>'
                    f'<path d="M{460 - k * 110} {70 + k * 45} q-40 -36 -80 0 t-80 0 t-80 0 t-80 0" stroke="{PURP}" stroke-width="14" fill="none" stroke-linecap="round"/></g>' for k in range(3))
    ele = f'<g transform="translate(-150 6) scale(.62)">{art2.elephant(p + "e")}</g>'
    def sparks(gid, pts):
        return f'<g id="{gid}" opacity="0">' + "".join(
            f'<path d="M{x} {y} l{dx} {dy}" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{x} {y} l{dx} {dy}" stroke="#ffd43b" stroke-width="11" stroke-linecap="round"/>'
            for x, y, dx, dy in pts) + '</g>'
    spark = sparks(f"{p}-spark", ((-290, -30, -46, -16), (-290, -90, -44, -36), (60, -30, 46, -16), (60, -90, 44, -36)))
    tsp = sparks(f"{p}-tspark", ((190, -60, 30, -34), (215, -40, 46, 0), (160, -30, -10, 40)))
    return f'<g id="{p}">{ground}{waves}{ele}{spark}{tsp}</g>'


def burst(p):
    rays = [(-70, 150), (-40, 190), (-10, 160), (20, 180), (50, 140)]
    out = ""
    import math
    for a, r in rays:
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        mx, my = x * .5 + 16 * math.sin(math.radians(a)), y * .5 - 16 * math.cos(math.radians(a))
        d = f"M{x * .18:.0f} {y * .18:.0f} L{mx:.0f} {my:.0f} L{x * .62:.0f} {y * .62:.0f} L{x:.0f} {y:.0f}"
        out += (f'<path d="{d}" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" stroke="#ffd43b" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g id="{p}">{out}<circle cx="120" cy="-150" r="14" fill="#fff" stroke="{INK}" stroke-width="6"/><circle cx="170" cy="-40" r="10" fill="#fff" stroke="{INK}" stroke-width="5"/></g>'


def boardele(p):
    # Mama faces right; her mouth is at about (387, -327) at scale 1 (kit.PT elephant "mouth"); the rumble sits just in front of it
    return f'<g id="{p}">{art2.elephant(p + "e")}<g transform="translate(470 -384) scale(.9)">{rumble(p + "-rm")}</g></g>'


def boardcalf(p):          # Tumble on a board, facing LEFT (towards Mama), for the "far away" board
    return f'<g id="{p}"><g transform="scale(-1 1)">{art2.elephant(p + "e", calf=True)}</g></g>'
