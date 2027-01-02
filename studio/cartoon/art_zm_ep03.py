"""Pictures for zm_ep03 "How Do You Get Clean?" (Jan 2 2027). New kinds, places and props only: no character, place or older prop is drawn differently.

Kinds: "mango_wash"  Mango (art2.monkey) with her left arm drawn in front of her, a yellow sponge in the hand (part -al, as before)
       "mango_comb"  the same with a pink comb
       "hazel_scr"   Hazel (art2.hedgehog) with one hind leg that lifts and scratches her side (part -sf)
Places: "bathzoo", "bathmeadow", "batheve": the zoo gate, the meadow, the zoo in the evening on bath day: a line of towels and soap bubbles, all in the
        backdrop (behind the characters). #{p}_bub is the group of bubbles.
"""
import math, random
import art, art2, kit
from art import INK

WATER, WATER_D = "#7cc4ff", "#2c7fc1"


def _front_arm(pid, held):
    svg = art2.monkey(pid); i = svg.index(f'<g id="{pid}-al">'); j = svg.index('</g>', i) + 4
    arm = svg[i:j]; svg = svg[:i] + svg[j:]; assert svg.endswith('</g></g>')
    return svg[:-8] + arm[:-4] + held + '</g></g></g>'


def _sponge():      # in the hand at (-118, -62)
    holes = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#e0a81e"/>' for x, y in ((-146, -62), (-122, -44), (-98, -62), (-128, -76), (-100, -40)))
    foam = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#9fd0ee" stroke-width="4"/>' for x, y, r in ((-158, -30, 15), (-136, -20, 18), (-110, -18, 16), (-86, -28, 14)))
    hand = '<path d="M-140 -86 q22 -22 44 0" stroke="#3b2417" stroke-width="20" fill="none" stroke-linecap="round"/>'
    return f'<g><rect x="-166" y="-88" width="96" height="62" rx="20" fill="#ffd23f" stroke="{INK}" stroke-width="7"/>{holes}{foam}{hand}</g>'


def _comb():        # the hand at (-118, -62), the arm points up when it combs: the teeth look back to the head
    teeth = "".join(f'<path d="M{-150 + k * 14} -50 v36" stroke="#ff5f96" stroke-width="8" stroke-linecap="round"/>' for k in range(6))
    return f'<g transform="rotate(64 -118 -62)"><rect x="-162" y="-76" width="96" height="30" rx="13" fill="#ff7aa2" stroke="{INK}" stroke-width="6"/>{teeth}</g>'


art2.RIGS["mango_wash"] = dict(art2.RIGS["monkey"], build=lambda p: _front_arm(p, _sponge()))
art2.RIGS["mango_comb"] = dict(art2.RIGS["monkey"], build=lambda p: _front_arm(p, _comb()))
for _k in ("mango_wash", "mango_comb"): kit.PT[_k] = kit.PT["monkey"]; kit.BOX[_k] = kit.BOX["monkey"]


art2.RIGS["tumble_up"] = dict(art2.RIGS["tumble"], build=lambda p: art2.elephant(p, calf=True).replace(f'<g id="{p}-trunk">', f'<g id="{p}-trunk" transform="rotate(-130 392 -430)">'))      # for the thumbnail
kit.PT["tumble_up"] = kit.PT["tumble"]; kit.BOX["tumble_up"] = kit.BOX["tumble"]


def hazel_scr(pid):
    svg = art2.hedgehog(pid); c = art2.HOG; ln = c["line"]; bl = f'<g id="{pid}-bl">'; i = svg.index(bl); j = svg.index('</g>', i) + 4
    d = "M-96 -30 C-70 -50 -30 -40 -6 -76"
    leg = (f'<g id="{pid}-sf"><path d="{d}" stroke="{ln}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c["face"]}" stroke-width="28" fill="none" stroke-linecap="round"/>'
           + "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{ln}" stroke-width="7" stroke-linecap="round"/>' for x, y, dx, dy in ((-18, -94, -5, -17), (-3, -96, 2, -18), (11, -88, 9, -15))) + '</g>')
    return svg[:i] + leg + svg[j:]


art2.RIGS["hazel_scr"] = dict(art2.RIGS["hedgehog"], build=hazel_scr)


# ------------------------------------------------------------------ places
def _bubble(x, y, r, op=.85):
    return (f'<g opacity="{op}"><circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".28" stroke="#ffffff" stroke-width="{max(4, r * .12):.0f}"/>'
            f'<path d="M{x - r * .55:.0f} {y - r * .2:.0f} A{r * .6:.0f} {r * .6:.0f} 0 0 1 {x - r * .1:.0f} {y - r * .58:.0f}" stroke="#fff" stroke-width="{max(4, r * .16):.0f}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x + r * .38:.0f}" cy="{y + r * .42:.0f}" r="{r * .13:.0f}" fill="#ffc4e4"/></g>')


def _bathday(base, seed, line_y=430):
    def bg(p):
        far, mid, near = art.BG[base](p); r = random.Random(seed)
        rope = f'<path d="M-120 {line_y - 20} Q960 {line_y + 76} 2040 {line_y - 20}" stroke="#a8743a" stroke-width="9" fill="none"/>'
        tw = ""
        for k, (x, col, st) in enumerate(((130, "#ff9ec4", "#fff"), (470, "#ffd23f", "#fff"), (1060, "#8fd8ff", "#fff"), (1440, "#b6f09a", "#fff"), (1790, "#ffb07a", "#fff"))):
            y = line_y - 20 + 48 * (1 - ((x - 960) / 1080) ** 2) * 1.0
            tw += (f'<g id="{p}_tw{k}"><rect x="{x - 75}" y="{y:.0f}" width="150" height="190" rx="12" fill="{col}" stroke="{INK}" stroke-width="7"/><path d="M{x - 72} {y + 140:.0f} h144 M{x - 72} {y + 160:.0f} h144" stroke="{st}" stroke-width="9"/>'
                   + "".join(f'<rect x="{x + dx - 8}" y="{y - 20:.0f}" width="16" height="40" rx="6" fill="#d9a05a" stroke="{INK}" stroke-width="5"/>' for dx in (-52, 52)) + '</g>')
        bubs = "".join(_bubble(round(r.uniform(-60, 1980)), round(r.uniform(150, 1300)), round(r.uniform(16, 52))) for _ in range(46))
        return far, mid, near + rope + tw + f'<g id="{p}_bub">{bubs}</g>'
    return bg


BATH = (960, 620, .8)


def _birdbath(p):
    far, mid, near = art.BG["meadow"](p)
    return far, mid, near + f'<g transform="translate({BATH[0]} {BATH[1]}) scale({BATH[2]})">{bath_back(p + "_bb")}</g>'


def register():     # after every other art file: the base places are the ones the episode uses
    art.BG.update({"bathzoo": _bathday("zoo", 3), "bathmeadow": _bathday("meadow", 5), "batheve": _bathday("zoo_eve", 8), "birdbath": _birdbath})
    art.PLACE.update({"bathzoo": "bath day at the zoo gate", "bathmeadow": "bath day on the meadow", "batheve": "bath day at the zoo in the evening", "birdbath": "the bird bath on the meadow"})


# ------------------------------------------------------------------ props
def _drop(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -50 C30 -10 32 22 0 30 C-32 22 -30 -10 0 -50Z" fill="{WATER}" stroke="{WATER_D}" stroke-width="7"/>'
            f'<ellipse cx="-10" cy="6" rx="7" ry="11" fill="#fff" opacity=".7"/></g>')


def jet(p):
    """Water out of a raised trunk tip at (0, 0): it goes up, over to the left and falls on the back. About 420 wide."""
    arcs = "".join(f'<path d="M0 0 C{-30 - k * 14} {-140 - k * 14} {-300 - k * 50} {-190 - k * 14} {-390 - k * 52} {78 + k * 4}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-dasharray="{da}"/>'
                   for k, (c, w, da) in enumerate(((WATER, 24, "60 20"), ("#bfe6ff", 15, "40 24"), (WATER, 20, "50 26"))))
    drops = "".join(_drop(x, y, s) for x, y, s in ((-350, 110, .6), (-420, 140, .7), (-490, 108, .55), (-385, 30, .5)))
    return f'<g id="{p}">{arcs}{drops}</g>'


def splash(p):
    """A crown of water, its foot at (0, 0); about 520 wide, 260 tall."""
    return f'<g id="{p}">' + "".join(_drop(round(250 * math.cos(a)), round(-190 * math.sin(a) - 30), .9 if k % 2 else .65, round(90 - math.degrees(a))) for k, a in enumerate([math.pi * x for x in (.05, .13, .22, .31, .69, .78, .87, .95)])) + '</g>'


def pool(p):
    """A round pool of water on the ground, its middle at (0, 0); 760 wide."""
    return (f'<g id="{p}"><ellipse rx="390" ry="66" fill="#c9a05a"/><ellipse cy="-4" rx="370" ry="56" fill="{WATER}" stroke="{WATER_D}" stroke-width="7"/>'
            '<path d="M-240 -10 q50 -16 100 0 q50 16 100 0 M40 16 q50 -14 100 0 q50 14 100 0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/></g>')


def bath_back(p):   # for the backdrop side: the far rim and the water
    return f'<g id="{p}"><ellipse cx="0" cy="0" rx="330" ry="52" fill="#e9eef5" stroke="{INK}" stroke-width="9"/><ellipse cx="0" cy="4" rx="296" ry="38" fill="{WATER}"/></g>'


def bath_front(p):
    """The stone bird bath in front of a bird that stands in it: the water line at y = 0, the near rim, the bowl and the foot."""
    return (f'<g id="{p}"><path d="M-330 0 Q-310 54 0 56 Q310 54 330 0 Q300 190 70 196 L96 470 L-96 470 L-70 196 Q-300 190 -330 0Z" fill="#dfe6ef" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-296 2 Q-150 -14 0 0 Q150 14 296 0 Q280 42 0 44 Q-280 42 -296 2Z" fill="{WATER}"/><path d="M-200 14 q40 -12 80 0 M60 22 q40 -12 80 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M-250 96 Q0 170 250 96" stroke="#b9c4d4" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<rect x="-150" y="462" width="300" height="44" rx="20" fill="#dfe6ef" stroke="{INK}" stroke-width="9"/></g>')


def algae(p):
    """Green fuzz on Tula's shell, in turtle units: four tufts (#p-a .. -d) that the fish clean off one by one."""
    def tuft(n, x, y): return f'<g id="{p}-{n}">' + "".join(f'<path d="M{x + dx} {y} q{s} -24 {s // 2} -44" stroke="#4f8f2f" stroke-width="13" fill="none" stroke-linecap="round"/>' for dx, s in ((-26, -14), (-9, -6), (9, 8), (26, 16))) + '</g>'
    return f'<g id="{p}">{tuft("a", -130, -242)}{tuft("b", -52, -290)}{tuft("c", 40, -292)}{tuft("d", 122, -246)}</g>'


def fluff(p):
    """Little bits of leaf picked out of the fur; about 120 wide."""
    return f'<g id="{p}">' + "".join(f'<path transform="translate({x} {y}) rotate({a}) scale(.9)" d="M0 -22 Q20 0 0 22 Q-20 0 0 -22Z" fill="{c}" stroke="#3f6b2a" stroke-width="5"/>' for x, y, a, c in ((-36, 0, 30, "#8fd470"), (6, -22, -40, "#b6d94f"), (40, 8, 70, "#8fd470"))) + '</g>'


def shine(p):
    """Three little stars of clean."""
    def star(x, y, r, col): return f'<path d="M' + " ".join(f"{x + (r if k % 2 == 0 else r * .36) * math.cos(math.pi / 4 * k - math.pi / 2):.0f} {y + (r if k % 2 == 0 else r * .36) * math.sin(math.pi / 4 * k - math.pi / 2):.0f}" for k in range(8)) + f'Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    return f'<g id="{p}">{star(-80, 14, 40, "#ffe36e")}{star(20, -46, 54, "#ffffff")}{star(96, 26, 34, "#ffe36e")}</g>'


def suds(p):
    """A handful of foam, middle at (0, 0), about 200 wide."""
    return f'<g id="{p}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#9fd0ee" stroke-width="5"/>' for x, y, r in ((-70, 10, 26), (-34, -10, 32), (8, 6, 36), (48, -12, 28), (82, 12, 20), (-10, -38, 20))) + '</g>'
