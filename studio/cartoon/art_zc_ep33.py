"""Pictures for zc_ep33 "Why Do Sheep Have Woolly Coats?" (Farm week, Dec 6 2026). New places and props only: no character, rig or older place is
drawn differently (Clover is art2.lamb as she is, Mama art_za_ep16's sheep_mama and art_za_ep18's sheep_mama_shorn; the yarn, sweater and wool pile are
art_za_ep18's props, used as they are).

Places (the same meadow as art_za_ep16's "meadow", other weather; actors stand at y 930-950; everything that drifts is in the backdrop):
  "snowmeadow"  the meadow on a winter day: pale blue sky, a soft white sun, snow on the hills and the grass, snowflakes in the sky.
  "rainmeadow"  the meadow in a gentle rain: grey-blue sky, soft grey clouds, thin rain lines in the sky behind everyone, darker wet grass.
Props (drawn IN FRONT of the actors; every one anchored at its middle unless said):
  fibers(p)     the board picture of wool up close: a round lens card (radius 260) with three wavy, curly cream wool hairs; #<p>-air is a group of
                little light-blue air pockets between the curls (hidden until shown: opacity 0); #<p>-a1..a3 three of them, for counting.
  straight(p)   a round card (radius 200) with three straight brown hairs (the "straight" picture next to the curly wool). Anchored at its middle.
  drops(p)      three blue raindrops in a row (#<p>-a, #<p>-b, #<p>-c), about 240 wide; each can slide.
  lanolin(p)    the board picture of lanolin: a round card (radius 260) with two thick curly wool hairs coated in a golden shine, a little gold drop
                label, and a round blue water drop sitting on top (#<p>-drop) that can roll off.
  woolgrow(p)   a simple sheep picture for the board: thin legs, a face, and its wool cloud #<p>-wool (scale it from "0 -150" to grow the wool).
  flakes(p)     five little snowflakes in a loose cluster about 300 wide (they drift; place them where no face is).
  cozy(p)       four soft orange warm curls (the "warm" sign), anchored at their foot (art_za_ep30's warm, a little rounder).
  jamjar(p)     a jar of red jam (the wrong answer's picture). Anchored at its foot.
"""
import math
import art, art2, kit
from art import INK
import art_za_ep16 as A16            # registers lamb, sheep_mama, meadow and the helpers
import art_za_ep18 as A18            # sheep_mama_shorn, woolpile, yarn, sweater (registered there)

WOOL, WOOL_SH, AIR = "#fffaf0", "#e3cfa2", "#9ad8ff"


# ------------------------------------------------------------------ places
def _recolor(s, pairs):
    for a, b in pairs: s = s.replace(a, b)
    return s


SNOW = (("#8fd8ff", "#8fbde6"), ("#eaf8ff", "#dceaf6"), ("#a8e08a", "#eef5fa"), ("#96d67a", "#e4eef6"), ("#8fd470", "#eaf2f8"), ("#7cc95e", "#f6f9fc"),
        ("#86d066", "#ffffff"), ("#5fae48", "#c9d8e4"), ("#ffe066", "#fffbe6"))
RAIN = (("#8fd8ff", "#9fb3c6"), ("#eaf8ff", "#dfe7ee"), ("#a8e08a", "#8fc77a"), ("#96d67a", "#82bb6c"), ("#8fd470", "#7cb764"), ("#7cc95e", "#6fb455"),
        ("#86d066", "#78bd5e"), ("#ffe066", "#e8edf2"))


def _flake(x, y, r=14, col="#ffffff", edge="#7f9fbd"):
    arms = "".join(f'<path d="M0 0 L{r * math.cos(math.radians(a)):.1f} {r * math.sin(math.radians(a)):.1f}" />' for a in range(0, 360, 60))
    w = max(3, r // 4)
    return (f'<g transform="translate({x} {y})" stroke-linecap="round"><g stroke="{edge}" stroke-width="{w + 5}">{arms}</g>'
            f'<g stroke="{col}" stroke-width="{w}">{arms}</g></g>')


def bg_snowmeadow(p):
    far, mid, near = A16.bg_meadow(p)
    far = _recolor(far, SNOW) + "".join(_flake(x, y, r) for x, y, r in ((140, 120, 14), (420, 330, 10), (700, 90, 12), (980, 260, 16), (1260, 110, 11), (1500, 380, 13),
                                                                           (1780, 160, 15), (300, 520, 9), (860, 470, 11), (1380, 520, 10), (1880, 440, 12), (-120, 300, 12), (2100, 260, 14)))
    mid = _recolor(mid, SNOW) + '<path d="M-500 800 C200 760 700 790 1200 770 S2000 760 2420 800 L2420 812 L-500 812Z" fill="#ffffff" opacity=".9"/>'
    near = _recolor(near, SNOW) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" fill="#e2ebf3"/>' for x, y, rx in ((240, 1000, 120), (900, 1060, 160), (1600, 1010, 130), (-100, 1080, 140)))
    return far, mid, near


def bg_rainmeadow(p):
    far, mid, near = A16.bg_meadow(p)
    lines = "".join(f'<path d="M{x} {y} l-14 46" stroke="#e8f1f8" stroke-width="5" stroke-linecap="round" opacity=".75"/>'
                    for k, (x, y) in enumerate([(-200 + (k * 137) % 2600, 60 + (k * 211) % 640) for k in range(70)]))
    clouds = art._cloud(p + "g1", 300, 150, 1.1, "#c9d3dc", 1) + art._cloud(p + "g2", 980, 110, 1.3, "#d3dbe3", 1) + art._cloud(p + "g3", 1700, 170, 1.0, "#c9d3dc", 1)
    far = _recolor(far, RAIN) + clouds + lines
    near = _recolor(near, RAIN) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="#a9d4ee" opacity=".7"/>' for x, y, rx in ((300, 1010, 90), (1180, 1050, 120), (1750, 1000, 80)))
    return far, _recolor(mid, RAIN), near


art.BG.update({"snowmeadow": bg_snowmeadow, "rainmeadow": bg_rainmeadow})
art.PLACE.update({"snowmeadow": "the meadow on a snowy day", "rainmeadow": "the meadow in the rain"})


# ------------------------------------------------------------------ props
def _curl(x0, y0, w, amp, n, col=WOOL, wd=26, ln=INK):
    """a wavy wool hair from (x0, y0), w long, n waves of height amp: an outlined thick wave."""
    d = f"M{x0} {y0} " + " ".join(f"q{w / n / 4:.1f} {-amp if k % 2 == 0 else amp} {w / n / 2:.1f} 0" for k in range(2 * n))
    return (f'<path d="{d}" stroke="{ln}" stroke-width="{wd + 14}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{wd}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def fibers(p):
    hairs = _curl(-200, -110, 400, 46, 4) + _curl(-200, 0, 400, 46, 4) + _curl(-200, 110, 400, 46, 4)
    pockets = [(-150, -55, 20), (-50, -55, 18), (50, -55, 20), (150, -55, 18), (-100, 55, 20), (0, 55, 18), (100, 55, 20)]
    air = "".join(f'<circle id="{p}-a{k + 1}" cx="{x}" cy="{y}" r="{r}" fill="{AIR}" stroke="#4fa8e0" stroke-width="5"/>' if k in (0, 2, 5) else
                  f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AIR}" stroke="#4fa8e0" stroke-width="5"/>' for k, (x, y, r) in enumerate(pockets))
    return (f'<g id="{p}"><circle r="260" fill="#fff4dc" stroke="{INK}" stroke-width="14"/><circle r="236" fill="#fdecc8"/>'
            f'<clipPath id="{p}-cl"><circle r="236"/></clipPath><g clip-path="url(#{p}-cl)">{hairs}<g id="{p}-air" opacity="0">{air}</g></g></g>')


def straight(p):
    hairs = "".join(f'<path d="M-140 {y} H140" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M-140 {y} H140" stroke="#a9805f" stroke-width="16" stroke-linecap="round"/>'
                    for y in (-70, 0, 70))
    return f'<g id="{p}"><circle r="200" fill="#ffffff" stroke="{INK}" stroke-width="12"/>{hairs}</g>'


def _drop(nm, x, y, s=1.0):
    return (f'<g id="{nm}" transform="translate({x} {y}) scale({s})"><path d="M0 -60 C22 -26 40 -6 40 16 C40 40 22 56 0 56 C-22 56 -40 40 -40 16 C-40 -6 -22 -26 0 -60Z" '
            f'fill="#5cc0f0" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><ellipse cx="-14" cy="10" rx="9" ry="16" fill="#fff" opacity=".7"/></g>')


def drops(p):
    return f'<g id="{p}">' + _drop(f"{p}-a", -100, 0) + _drop(f"{p}-b", 0, -30, .85) + _drop(f"{p}-c", 100, 0) + '</g>'


def lanolin(p):
    gold = _curl(-200, -40, 400, 50, 3, "#fff1c4", 44, "#c9962a") + _curl(-200, 70, 400, 50, 3, "#fff1c4", 44, "#c9962a")
    shine = "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="7" fill="#ffffff" opacity=".85" transform="rotate(-20 {x} {y})"/>' for x, y in ((-150, -64), (-20, -20), (110, -64), (-90, 50), (40, 94)))
    return (f'<g id="{p}"><circle r="260" fill="#fff8e6" stroke="{INK}" stroke-width="14"/>'
            f'<clipPath id="{p}-cl"><circle r="244"/></clipPath><g clip-path="url(#{p}-cl)">{gold}{shine}</g>'
            + _drop(f"{p}-drop", 40, -150, 1.0) + '</g>')


def woolgrow(p, c=art2.LAMB):
    ln = c["line"]
    legs = "".join(f'<rect x="{x - 15}" y="-84" width="30" height="84" rx="13" fill="{c["leg"]}" stroke="{ln}" stroke-width="8"/>' for x in (-90, -40, 50, 100))
    puffs = [(-100, -170, 70), (-20, -205, 78), (70, -190, 70), (-70, -120, 66), (30, -120, 72), (110, -135, 56)]
    sh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in puffs)
    wool = (f'<g id="{p}-wool">' + art2._ol(sh, ln, 8) + f'<g fill="{c["wool"]}">{sh}</g>'
            + "".join(f'<path d="M{x - 20} {y + 6} q20 -24 40 0" stroke="{c["shade"]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((-60, -180), (40, -200), (-10, -130), (90, -140))) + '</g>')
    head = (f'<g transform="translate(190 -200)"><ellipse rx="62" ry="54" fill="{c["face"]}" stroke="{ln}" stroke-width="9"/>'
            f'<ellipse cx="-56" cy="-10" rx="30" ry="14" fill="{c["face"]}" stroke="{ln}" stroke-width="7" transform="rotate(28 -56 -10)"/>'
            f'<circle cx="8" cy="-12" r="12" fill="{ln}"/><circle cx="12" cy="-16" r="4" fill="#fff"/><path d="M30 18 q12 10 24 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="170" ry="14" fill="#000" opacity=".12"/>{wool}{legs}{head}</g>'


def flakes(p):
    return f'<g id="{p}">' + "".join(_flake(x, y, r, "#ffffff", "#6f93b8") for x, y, r in ((-130, -40, 26), (-40, 30, 20), (40, -60, 24), (120, 20, 22), (0, 90, 18))) + '</g>'


def cozy(p):
    w = "M0 0 q-22 -28 0 -56 q22 -28 0 -56"
    return (f'<g id="{p}">' + "".join(f'<path d="{w}" transform="translate({x} {y})" stroke="#ff8a3d" stroke-width="16" fill="none" stroke-linecap="round" opacity=".95"/>'
                                      for x, y in ((-120, 0), (-40, -24), (40, -24), (120, 0))) + '</g>')


def jamjar(p):
    return (f'<g id="{p}"><rect x="-80" y="-190" width="160" height="40" rx="10" fill="#ff6b6b" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M-90 -150 H90 V-20 Q90 0 70 0 H-70 Q-90 0 -90 -20Z" fill="#d6304a" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            f'<rect x="-60" y="-110" width="120" height="66" rx="12" fill="#fff4dc" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="-77" r="18" fill="#d6304a"/></g>')
