"""Pictures for za_ep18 "Why Do Sheep Get a Haircut?" (Nov 28 2026). New places, kinds and props only: no character, place or older prop is drawn
differently. Clover and Mama are art2.lamb / art_za_ep16's sheep as they are; their "after the haircut" kinds are the same head, legs and parts with a
short, smooth coat instead of the big wool puffs (same parts and ids, so every effect works the same).

Places:
  "hayyard"   the farmyard by a big stack of hay bales on a hot day: high sun, fence, the red barn far away.
  "bigtree"   under one big round tree on the hill: the sun high on the right (the shade on the ground is the prop "shade", so it can move).
  "trough"    the water trough by the fence: a long wooden trough full of blue water, a tap post, the fields behind.
  "barn_day"  inside the barn by day: plank walls, a window with blue sky and sun, hay bales, straw on the floor (the haircut day barn).
Kinds (registered into art2.RIGS, kit.PT, kit.BOX):
  "lamb_shorn" (Clover after her haircut), "sheep_mama_shorn" (Mama after her haircut, her blue collar and bell kept).
Props:
  heat(p)     three wavy orange lines (it is hot). Anchored at their foot.
  shade(p)    a soft dark ellipse on the grass: the tree's shade. Anchored at its middle.
  woolpile(p) a big soft heap of cut wool. Anchored at its foot.
  yarn(p)     a ball of cream yarn with a loose end. Anchored at its foot.
  sweater(p)  a little cream sweater (the wool-to-yarn example). Anchored at its middle.
  scarf(p)    a striped blue and cream knitted scarf with tassels. Anchored at its middle.
  sandwich(p) a sandwich (the wrong answer's picture). Anchored at its middle.
  cup(p)      a cup of water (the drink copy-me). Anchored at its foot.
"""
import art, art2, kit
import art_za_ep16 as A16            # registers lamb, sheep_mama, ... and the meadow / barn places
from art2 import eye, _ol, _mouth, _brow

INK = art.INK


# ------------------------------------------------------------------ kinds: after the haircut
def shorn_lamb(pid, c=art2.LAMB):
    """art2.lamb after a haircut: a smooth, short coat instead of the big puffs, a small tuft on the head, the same head, legs and parts."""
    ln = c["line"]

    def leg(x, far, name):
        col = c["far"] if far else c["leg"]; sh = f'<rect x="{x - 17}" y="-170" width="34" height="164" rx="15"/><ellipse cx="{x + 2}" cy="-8" rx="24" ry="13"/>'
        return f'<g id="{pid}-{name}">{_ol(sh, ln, 7)}<rect x="{x - 17}" y="-170" width="34" height="164" rx="15" fill="{col}"/><ellipse cx="{x + 2}" cy="-8" rx="24" ry="13" fill="{ln}"/></g>'
    # a short, even coat: one smooth rounded body with small scallops all round (clearly trimmed next to the big puffs of the fluffy kinds)
    import math as _m
    rx, ry, bx, by = 146, 82, -14, -238
    sc = [(round(bx + (rx - 4) * _m.cos(a)), round(by + (ry - 4) * _m.sin(a))) for a in [k * 2 * _m.pi / 20 for k in range(20)]]
    wool_sh = f'<ellipse cx="{bx}" cy="{by}" rx="{rx}" ry="{ry}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="16"/>' for x, y in sc)
    body = _ol(wool_sh, ln) + f'<g fill="#fdf3e6">{wool_sh}</g>' + "".join(
        f'<path d="M{x - 12} {y + 4} q12 -14 24 0" stroke="{c["shade"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        for x, y in ((-90, -250), (-30, -272), (40, -256), (-60, -212), (20, -214)))
    tail_sh = '<circle cx="-164" cy="-256" r="20"/>'
    tail = f'<g id="{pid}-tail">{_ol(tail_sh, ln, 7)}<circle cx="-164" cy="-256" r="20" fill="{c["wool"]}"/></g>'
    head_sh = '<ellipse cx="222" cy="-330" rx="84" ry="74"/><circle cx="186" cy="-392" r="26"/><circle cx="222" cy="-402" r="28"/><circle cx="256" cy="-390" r="24"/>'
    ear_sh = '<ellipse cx="150" cy="-338" rx="42" ry="20" transform="rotate(28 150 -338)"/>'
    neck = (f'<g id="{pid}-neck">' + _ol(head_sh, ln) + f'<ellipse cx="222" cy="-330" rx="84" ry="74" fill="{c["face"]}"/>'
            f'<g fill="{c["wool"]}"><circle cx="186" cy="-392" r="26"/><circle cx="222" cy="-402" r="28"/><circle cx="256" cy="-390" r="24"/></g>'
            f'<g id="{pid}-ear">{_ol(ear_sh, ln, 7)}<ellipse cx="150" cy="-338" rx="42" ry="20" fill="{c["face"]}" transform="rotate(28 150 -338)"/><ellipse cx="148" cy="-336" rx="26" ry="10" fill="#f6b8c6" transform="rotate(28 148 -336)"/></g>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M258 -292 q22 22 46 2 q-4 28 -24 28 q-18 0 -22 -30Z" fill="#c9667d" stroke="{ln}" stroke-width="6" stroke-linejoin="round"/></g>'
            f'<ellipse cx="282" cy="-306" rx="34" ry="26" fill="{c["face"]}"/><path d="M286 -322 l14 0 l-7 10Z" fill="#e88aa0" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/>'
            + _mouth(pid, 286, -294, 36, ln, 6) + eye(f"{pid}-eye", 232, -346, 27, lid=c["face"]) + _brow(pid, 232, -386, 46, ln, 7)
            + f'<ellipse cx="250" cy="-304" rx="14" ry="9" fill="#ff8fb1" opacity=".6"/></g>')
    sh = '<ellipse cx="0" cy="4" rx="190" ry="15" fill="#000" opacity=".12"/>'
    return f'<g id="{pid}">{sh}{tail}<g>{leg(-120, True, "bl2")}{leg(70, True, "fl2")}</g>{body}{leg(-80, False, "bl")}{leg(110, False, "fl")}{neck}</g>'


def _mama_shorn(p):
    s = shorn_lamb(p)
    return s.replace(f'<g id="{p}-neck">', f'<g id="{p}-neck">' + A16.BELL.replace("{p}", p), 1)


_Q = art2.RIGS["lamb"]
art2.RIGS["lamb_shorn"] = dict(_Q, build=lambda p: shorn_lamb(p))
art2.RIGS["sheep_mama_shorn"] = dict(_Q, build=_mama_shorn)
for _k in ("lamb_shorn", "sheep_mama_shorn"):
    kit.PT[_k] = dict(kit.PT["lamb"])
    kit.BOX[_k] = (-230, 330, -470)


# ------------------------------------------------------------------ places
def _sky_hot(p, sun=(1580, 170)):
    return (art._sky(p, "#7fd0ff", "#e6f7ff") + f'<circle cx="{sun[0]}" cy="{sun[1]}" r="200" fill="#fff3b0" opacity=".5"/>' + art._sun(p + "sun", sun[0], sun[1], 100)
            + art._cloud(p + "c1", 460, 190, .8))


def bg_hayyard(p):
    far = _sky_hot(p) + '<path d="M-500 690 C0 590 500 650 900 620 S1700 590 2420 680 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(1700, 700, .4)
    bale = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-220" width="380" height="220" rx="26" fill="#f0cf6a" stroke="#b08a2c" stroke-width="12"/>'
                            '<path d="M-190 -150 H190 M-190 -76 H190" stroke="#d9b24a" stroke-width="10"/><path d="M-70 -220 V0 M70 -220 V0" stroke="#b08a2c" stroke-width="12"/></g>')
    fence = ("".join(f'<rect x="{x}" y="716" width="18" height="100" rx="6" fill="#f2e6c8"/>' for x in range(900, 2400, 130))
             + '<rect x="880" y="736" width="1560" height="16" rx="6" fill="#f2e6c8"/><rect x="880" y="778" width="1560" height="16" rx="6" fill="#f2e6c8"/>')
    mid = ('<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence
           + bale(100, 880, 1.0) + bale(480, 880, 1.0) + bale(290, 660, 1.0) + bale(-280, 880, 1.0) + bale(-90, 660, 1.0))
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#8ccf62"/>'
            + "".join(f'<path d="M{x} {y} l{dx} -16 M{x + 30} {y + 14} l{dx} -12" stroke="#d9b24a" stroke-width="8" stroke-linecap="round"/>'
                      for x, y, dx in ((640, 960, 70), (980, 1010, -60), (1300, 980, 70), (1700, 1020, -64), (300, 1040, 66)))
            + "".join(A16._blades(x, y, s) for x, y, s in ((820, 1050, 1.0), (1500, 1060, 1.1), (1950, 1020, 1.1))))
    return far, mid, near


def bg_bigtree(p):
    far = _sky_hot(p, (1620, 160)) + '<path d="M-500 700 C0 600 500 660 900 630 S1700 600 2420 690 L2420 820 L-500 820Z" fill="#a8e08a"/>'
    tree = ('<g transform="translate(960 900)"><path d="M-60 0 Q-40 -200 -50 -420 L50 -420 Q40 -200 60 0Z" fill="#8a5a34"/>'
            '<circle cx="-330" cy="-560" r="200" fill="#4f9a3c"/><circle cx="330" cy="-570" r="210" fill="#5aaa46"/><circle cx="0" cy="-700" r="260" fill="#66b850"/>'
            '<circle cx="-170" cy="-500" r="170" fill="#5aaa46"/><circle cx="190" cy="-500" r="170" fill="#4f9a3c"/>'
            '<circle cx="-120" cy="-760" r="22" fill="#ff6b6b"/><circle cx="160" cy="-640" r="22" fill="#ff6b6b"/><circle cx="-300" cy="-560" r="22" fill="#ff6b6b"/></g>')
    mid = '<path d="M-500 800 C200 740 700 780 1200 760 S2000 750 2420 790 L2420 920 L-500 920Z" fill="#8fd470"/>' + tree
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((90, 1040, 1.2), (560, 1060, 1.0), (1400, 1060, 1.1), (1870, 1030, 1.2)))
            + A16._flowers(((300, 1010, 11, "#fff"), (1240, 1040, 11, "#ff7aa2"), (1700, 1060, 11, "#ffd23f"))))
    return far, mid, near


def bg_trough(p):
    far = _sky_hot(p, (300, 170)) + '<path d="M-500 680 C0 580 500 640 900 610 S1700 580 2420 670 L2420 820 L-500 820Z" fill="#a8e08a"/>' + A16._far_barn(1760, 700, .36)
    fence = ("".join(f'<rect x="{x}" y="706" width="18" height="110" rx="6" fill="#f2e6c8"/>' for x in range(-460, 2400, 130))
             + '<rect x="-480" y="726" width="2900" height="16" rx="6" fill="#f2e6c8"/><rect x="-480" y="770" width="2900" height="16" rx="6" fill="#f2e6c8"/>')
    trough = (f'<g transform="translate(1180 905)"><rect x="-300" y="-150" width="600" height="150" rx="20" fill="#9a6a3e" stroke="{INK}" stroke-width="10"/>'
              '<rect x="-280" y="-138" width="560" height="36" rx="12" fill="#5cc0f0"/><path d="M-240 -124 q30 -10 60 0 M-60 -124 q30 -10 60 0 M120 -124 q30 -10 60 0" stroke="#d8f3ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
              '<path d="M-300 -96 H300 M-300 -50 H300" stroke="#7d5432" stroke-width="8"/>'
              f'<rect x="250" y="-330" width="34" height="190" rx="10" fill="#8a8f98" stroke="{INK}" stroke-width="8"/><path d="M266 -320 h-70 v40" stroke="#8a8f98" stroke-width="26" fill="none" stroke-linecap="round"/></g>')
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + fence + trough
    near = ('<rect x="-500" y="880" width="2920" height="1200" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((120, 1050, 1.1), (640, 1064, 1.0), (1700, 1046, 1.1)))
            + A16._flowers(((380, 1040, 11, "#fff"), (900, 1060, 11, "#ff7aa2"), (1960, 1050, 11, "#fff"))))
    return far, mid, near


def bg_barn_day(p):
    planks = "".join(f'<rect x="{x}" y="-900" width="150" height="1760" fill="{"#c58f5c" if k % 2 else "#cd9863"}"/><rect x="{x}" y="-900" width="8" height="1760" fill="#a8774a"/>' for k, x in enumerate(range(-500, 2440, 150)))
    win = (f'<g transform="translate(1460 330)"><rect x="-170" y="-150" width="340" height="300" rx="24" fill="#8fd8ff" stroke="#7a4f2a" stroke-width="26"/>'
           '<circle cx="70" cy="-50" r="50" fill="#ffe066"/><path d="M-170 70 Q0 20 170 80 L170 150 L-170 150Z" fill="#8fd470"/>'
           '<path d="M0 -150 V150 M-170 0 H170" stroke="#7a4f2a" stroke-width="18"/></g>'
           '<path d="M1300 480 L1000 900 L1660 900 L1620 480Z" fill="#fff6c9" opacity=".22"/>')
    far = planks + '<rect x="-500" y="-60" width="2940" height="46" fill="#8a5a34"/>' + win
    bale = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-220" width="380" height="220" rx="26" fill="#f0cf6a" stroke="#b08a2c" stroke-width="12"/>'
                            '<path d="M-190 -150 H190 M-190 -76 H190" stroke="#d9b24a" stroke-width="10"/><path d="M-70 -220 V0 M70 -220 V0" stroke="#b08a2c" stroke-width="12"/></g>')
    mid = '<rect x="-500" y="800" width="2940" height="120" fill="#a8774a"/>' + bale(1800, 850, 1.0) + bale(-60, 850, 1.0) + bale(-40, 640, .8)
    near = ('<rect x="-500" y="860" width="2940" height="1200" fill="#f1d683"/><path d="M-500 862 C300 846 900 874 1500 852 S2200 866 2440 856 L2440 900 L-500 900Z" fill="#f6e09a"/>'
            + "".join(f'<path d="M{x} {y} l{dx} -16 M{x + 30} {y + 14} l{dx} -12" stroke="#d9b24a" stroke-width="8" stroke-linecap="round"/>'
                      for x, y, dx in ((60, 960, 70), (420, 1010, -60), (800, 980, 70), (1180, 1020, -64), (1560, 970, 70), (1900, 1020, -60), (240, 1060, 66), (1360, 1064, 60))))
    return far, mid, near


art.BG.update({"hayyard": bg_hayyard, "bigtree": bg_bigtree, "trough": bg_trough, "barn_day": bg_barn_day})
art.PLACE.update({"hayyard": "the hay bales in the farmyard", "bigtree": "the big shady tree", "trough": "the water trough", "barn_day": "inside the barn by day"})


# ------------------------------------------------------------------ props
def heat(p):
    w = "M0 0 q-20 -30 0 -60 q20 -30 0 -60 q-20 -30 0 -60"
    return (f'<g id="{p}">' + "".join(f'<path d="{w}" transform="translate({x} {y})" stroke="#ff8a3d" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>'
                                      for x, y in ((-70, 0), (0, -26), (70, 0))) + '</g>')


def shade(p):
    return f'<g id="{p}"><ellipse rx="300" ry="46" fill="#2f6a2a" opacity=".32"/></g>'


def woolpile(p):
    puffs = [(-170, -70, 80), (-60, -110, 100), (70, -100, 96), (170, -60, 76), (-100, -40, 80), (20, -50, 90), (120, -40, 70), (-20, -170, 80), (90, -170, 60)]
    sh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in puffs)
    return (f'<g id="{p}"><path d="M-250 0 H250" stroke="none"/>' + _ol(sh, "#6a5140", 8) + f'<g fill="#fffaf0">{sh}</g>'
            + "".join(f'<path d="M{x - 24} {y + 6} q24 -26 48 0" stroke="#eadfcd" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-110, -90), (20, -130), (110, -80), (-40, -40), (60, -190)))
            + '<rect x="-250" y="-6" width="500" height="12" fill="#fffaf0"/></g>')


def yarn(p):
    return (f'<g id="{p}"><circle cx="0" cy="-90" r="90" fill="#fff4dc" stroke="{INK}" stroke-width="10"/>'
            '<path d="M-80 -130 Q0 -60 80 -130 M-88 -80 Q0 -10 88 -80 M-60 -160 Q10 -100 30 -176 M-40 -20 Q20 -90 70 -30" stroke="#e3cfa2" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M80 -40 q60 20 80 50 q20 30 70 20" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M80 -40 q60 20 80 50 q20 30 70 20" stroke="#fff4dc" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def sweater(p):
    return (f'<g id="{p}"><path d="M-80 -140 L-200 -80 L-170 0 L-120 -20 L-120 140 L120 140 L120 -20 L170 0 L200 -80 L80 -140 Q0 -90 -80 -140Z" fill="#fff4dc" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M-120 110 H120 M-120 80 H120" stroke="#e3cfa2" stroke-width="10"/><path d="M-60 -20 l20 30 l20 -30 l20 30 l20 -30 l20 30" stroke="#ff7aa2" stroke-width="10" fill="none" stroke-linejoin="round"/></g>')


def scarf(p):
    stripes = "".join(f'<rect x="{x}" y="-40" width="40" height="80" fill="{"#4f8fe0" if k % 2 else "#fff4dc"}"/>' for k, x in enumerate(range(-200, 200, 40)))
    tass = "".join(f'<path d="M{s * 200} {y} h{s * 40}" stroke="#4f8fe0" stroke-width="10" stroke-linecap="round"/>' for s in (-1, 1) for y in (-28, -8, 12, 32))
    return (f'<g id="{p}"><g transform="rotate(-6)"><clipPath id="{p}-c"><rect x="-200" y="-40" width="400" height="80" rx="20"/></clipPath>'
            f'<g clip-path="url(#{p}-c)">{stripes}</g><rect x="-200" y="-40" width="400" height="80" rx="20" fill="none" stroke="{INK}" stroke-width="10"/>{tass}</g></g>')


def sandwich(p):
    return (f'<g id="{p}"><path d="M-150 30 L150 30 L150 70 Q0 90 -150 70Z" fill="#f2c27a" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            '<path d="M-160 10 q40 -20 80 0 q40 20 80 0 q40 -20 80 0 q40 20 80 0 L160 32 L-160 32Z" fill="#7ccf5a"/>'
            '<rect x="-150" y="-12" width="300" height="24" fill="#ff8a6b"/>'
            f'<path d="M-150 -12 Q-160 -110 0 -110 Q160 -110 150 -12Z" fill="#f2c27a" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/></g>')


def cup(p):
    return (f'<g id="{p}"><path d="M-70 -160 L70 -160 L56 0 L-56 0Z" fill="#e8f6ff" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            '<path d="M-62 -110 L62 -110 L54 -8 L-54 -8Z" fill="#5cc0f0"/></g>')
