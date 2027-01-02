"""art for zc_ep47 "Why Do Wild Elephants Sleep Standing Up?" (Dec 15 2026, 1:47 AM lesson build).
New: the savanna at dusk, at night and at dawn (art2's savanna and art_za_ep21's acacia, recoloured, with a moon and stars), Tumble lying
down for a nap (his legs folded under him), a two-hour clock board and a moon board. No existing character, prop or place is redrawn:
the new places are new names, the nap pose is a new rig name."""
import math, random
import art, art2, kit
import art_za_ep21 as A21          # bg_acacia (the tall acacia tree)

NIGHT = {"#8fd6ff": "#1d2b5c", "#fff2c9": "#3b4f86", "#d9c877": "#46507a", "#e6cd72": "#4f5a7c", "#e0bf5c": "#5a5f73", "#cba94a": "#4a4f62",
         "#c9a84a": "#6d6f78", "#6f9a4a": "#2f4a46", "#57803a": "#253c3a", "#7da755": "#345048", "#ffe066": "#fdf6d8", "#fff": "#8d9cc8"}
DUSK = {"#8fd6ff": "#ff9f7a", "#fff2c9": "#ffd9a0", "#d9c877": "#c99a6a", "#e6cd72": "#d6a764", "#e0bf5c": "#c99d56", "#cba94a": "#ad8448",
        "#c9a84a": "#b0874a", "#6f9a4a": "#5e7a45", "#57803a": "#4b6638", "#7da755": "#6a8650", "#ffe066": "#ffd166", "#fff": "#ffe3d0"}
DAWN = {"#8fd6ff": "#9cc4f0", "#fff2c9": "#ffd2b8", "#d9c877": "#cfb98a", "#e6cd72": "#dcc07c", "#e0bf5c": "#d6b468", "#cba94a": "#bc9c56",
        "#c9a84a": "#bf9f5a", "#ffe066": "#ffc8a0", "#fff": "#fff1ea"}


def _tint(svg, table):
    out = svg
    keys = sorted(table, key=len, reverse=True)
    for k, v in ((k, table[k]) for k in keys):
        out = out.replace(f'"{k}"', f'"@@{v}@@"')
    return out.replace("@@", "")


def _stars(seed=7, n=46):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(-450, 2370):.0f}" cy="{r.uniform(-60, 470):.0f}" r="{r.uniform(3, 7):.1f}" fill="#fff8dc" opacity="{r.uniform(.55, 1):.2f}"/>' for _ in range(n))


def _moon(x=420, y=170, r=78):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r * 1.9}" fill="#fdf6d8" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fdf6d8"/>'
            f'<circle cx="{x + 22}" cy="{y - 16}" r="{r * .2:.0f}" fill="#e8dfbd"/><circle cx="{x - 24}" cy="{y + 22}" r="{r * .14:.0f}" fill="#e8dfbd"/></g>')


def _night(far, mid, near):
    far = _tint(far, NIGHT)
    i = far.find("</defs>") + len("</defs>")
    j = far.find("/>", i) + 2              # after the sky rect
    far = far[:j] + _stars() + far[j:]          # the sun, recoloured, is the moon
    return far, _tint(mid, NIGHT), _tint(near, NIGHT) + '<rect x="-500" y="-900" width="2920" height="2900" fill="#101a3c" opacity=".12"/>'


def _top(far, col):
    """the sky goes on above the frame top: tall 9:16 views showed a strip of another colour above y -900 (CLAUDE.md, cartoon stills)"""
    return f'<rect x="-500" y="-4000" width="2920" height="3200" fill="{col}"/>' + far


def bg_savnight(p): f, m, n = _night(*art2.bg_savanna(p)); return _top(f, "#1d2b5c"), m, n
def bg_acacnight(p): f, m, n = _night(*A21.bg_acacia(p)); return _top(f, "#1d2b5c"), m, n


def bg_savdusk(p):
    far, mid, near = art2.bg_savanna(p)
    far = _tint(far, DUSK).replace('cx="1500" cy="220"', 'cx="1500" cy="560"')
    return _top(far, "#ff9f7a"), _tint(mid, DUSK), _tint(near, DUSK)


def bg_savdawn(p):
    far, mid, near = art2.bg_savanna(p)
    far = _tint(far, DAWN).replace('cx="1500" cy="220"', 'cx="1560" cy="600"')
    return _top(far, "#9cc4f0"), _tint(mid, DAWN), _tint(near, DAWN)


art.BG.update({"savnight": bg_savnight, "acacnight": bg_acacnight, "savdusk": bg_savdusk, "savdawn": bg_savdawn})
art.PLACE.update({"savnight": "the savanna at night", "acacnight": "under the tall acacia tree at night", "savdusk": "the savanna at sunset",
                  "savdawn": "the savanna at sunrise"})


# ------------------------------------------------------------------ Tumble lying down (a nap): his legs folded under him, his tummy on the ground
def tumble_nap(pid):
    svg = art2.elephant(pid, calf=True)
    for name in ("fl", "fl2", "bl", "bl2"):
        svg = svg.replace(f'<g id="{pid}-{name}">', f'<g id="{pid}-{name}" transform="translate(0 -250) scale(1 .3) translate(0 250)">', 1)
    return f'<g transform="translate(0 150)">' + svg + '</g>'


art2.RIGS["tumble_nap"] = dict(art2.RIGS["tumble"], build=tumble_nap, legs=None)
kit.PT["tumble_nap"] = {k: (v[0], v[1] + 150) for k, v in kit.PT["tumble"].items()}
kit.PT["tumble_nap"]["feet"] = (0, 0)
kit.BOX["tumble_nap"] = (-320, 590, -500)


# ------------------------------------------------------------------ boards
INK = "#3a2a1a"


def clockboard(pid):
    """A big clock face with two hours shaded (12 to 2): 'about two hours a day'."""
    R = 300
    ticks = "".join(f'<circle cx="{(R - 52) * math.sin(math.radians(a)):.0f}" cy="{-(R - 52) * math.cos(math.radians(a)):.0f}" r="{16 if a % 90 == 0 else 10}" fill="#3a4a7a"/>' for a in range(0, 360, 30))
    a1 = math.radians(60)
    wedge = f'<path id="{pid}-wedge" d="M0 0 L0 {-(R - 20)} A{R - 20} {R - 20} 0 0 1 {(R - 20) * math.sin(a1):.0f} {-(R - 20) * math.cos(a1):.0f}Z" fill="#ffd166"/>'
    return (f'<g id="{pid}"><circle cx="0" cy="12" r="{R + 22}" fill="#00000022"/><circle cx="0" cy="0" r="{R}" fill="#fffaf0" stroke="#3a4a7a" stroke-width="26"/>'
            f'{wedge}{ticks}<path id="{pid}-hr" d="M0 0 V-150" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
            f'<path id="{pid}-min" d="M0 0 V-230" stroke="#e63946" stroke-width="16" stroke-linecap="round"/><circle cx="0" cy="0" r="26" fill="{INK}"/>'
            f'<g transform="translate({R * .62:.0f} {-R * .78:.0f})"><circle r="70" fill="#1d2b5c"/><circle cx="20" cy="-14" r="56" fill="#fdf6d8"/><circle cx="44" cy="-30" r="48" fill="#1d2b5c"/></g></g>')


def nightsboard(pid):
    """Four little moons in a row (four nights): elephants lie down only on one of every three or four nights; the fourth moon has a lying-down mark."""
    out = []
    for k in range(4):
        x = -510 + k * 340
        out.append(f'<g id="{pid}-n{k}" transform="translate({x} 0)"><rect x="-140" y="-170" width="280" height="340" rx="40" fill="#24346a" stroke="#fff" stroke-width="12"/>'
                   f'<circle cx="0" cy="-60" r="62" fill="#fdf6d8"/><circle cx="26" cy="-80" r="52" fill="#24346a"/>'
                   + "".join(f'<circle cx="{sx}" cy="{sy}" r="7" fill="#fff8dc"/>' for sx, sy in ((-90, -120), (80, -20), (-70, 20)))
                   + '</g>')
    out.append(f'<g id="{pid}-lie" transform="translate({-510 + 3 * 340} 92)"><rect x="-96" y="-22" width="192" height="44" rx="22" fill="#ffd166"/>'
               f'<text x="0" y="16" text-anchor="middle" font-family="Fredoka, Baloo 2, sans-serif" font-weight="700" font-size="40" fill="#3a2a1a">Zzz</text></g>')
    return f'<g id="{pid}">' + "".join(out) + '</g>'


def zzz(pid, s=1.0):
    """Three Z's that float up above a sleeper."""
    return (f'<g id="{pid}" transform="scale({s})" font-family="Fredoka, Baloo 2, sans-serif" font-weight="700" fill="#fdf6d8" stroke="#1d2b5c" stroke-width="6" paint-order="stroke">'
            f'<text id="{pid}-a" x="0" y="0" font-size="70">z</text><text id="{pid}-b" x="50" y="-70" font-size="90">z</text><text id="{pid}-c" x="110" y="-160" font-size="110">Z</text></g>')


def mama_asleep(pid):
    """Mama elephant asleep on her feet (eyes shut, head a little low, trunk tip down): the thumbnail's one big object."""
    svg = art2.elephant(pid).replace(f'<g id="{pid}-eye-lid" opacity="0">', f'<g id="{pid}-eye-lid" opacity="1">')
    svg = svg.replace(f'<g id="{pid}-neck"', f'<g id="{pid}-neck" transform="rotate(9 200 -420)"', 1)
    return f'<g id="{pid}">{svg}</g>'


def tumble_nap_asleep(pid):
    """Tumble lying down with his eyes shut (the Short 1 thumbnail)."""
    return tumble_nap(pid).replace(f'<g id="{pid}-eye-lid" opacity="0">', f'<g id="{pid}-eye-lid" opacity="1">')
