"""Pictures for za_ep55 "Who Wakes Up the Farm Every Morning?" (Farm week, Dec 13 2026). A new animal (as props), new places and new props
only: no character, place or older prop is drawn differently (Clover is art2.lamb as it is; art2's farm, art_za_ep16's barn and meadow,
art_za_ep45's duck pond and ducks, art_za_ep30's hen, eggs and red X are used as they are).

The rooster (no voice, drawn as props, not a rig). From the source read Dec 13 2026 (The Old Farmer's Almanac, "Why Do Roosters Crow?"):
"Males have long tail feathers, a larger comb and wattles": so he has a tall red comb, big red wattles and long arching tail feathers.
Cartoon choices, not read at a source: the colours (red-brown body, gold neck feathers, dark green tail), the eye, the cheek.
  rooster(p)      the rooster standing, side view, facing right: #<p>-r (everything; hop it), #<p>-neck (head, comb, wattles, gold neck
                  feathers: tilt it up to crow, pivot "60 -250"), #<p>-jaw (the lower beak: rotate it open, pivot "158 -318"), #<p>-tail
                  (pivot "-90 -200"), #<p>-wing (pivot "-20 -170"), #<p>-lids (hidden: blink). Feet on y = 0; about 470 wide, 470 tall at scale 1.
  crowlines(p)    three curved sound lines coming out of a beak to the right (the call). Anchored at their left middle.
  clock(p)        an old red alarm clock with two bells on top, sitting still; #<p>-c (wobble it). Anchored at its foot; about 230 wide, 280 tall.
  ticktock(p)     two little tick marks either side of the clock (it only ticks). Anchored at their middle.
  sunrise(p)      a picture-board sun half over a green hill, with rays (#<p>-rays). Anchored at the hill's middle foot.
  moonstar(p)     a pale moon and two stars (night-time, for a wrong answer). Anchored at the middle.
Places (feet at y 945):
  "farm_dawn"       art2's farm (barn, white fence, fields) as it is, under a sunrise sky: the sun half over the hills on the left.
  "fencepost_early" the edge of the farm very early, before the sun is up: a pink and violet sky with three pale stars, a wooden rail fence
                    and, on the right, one tall fence post (top at FP = (1380, 600)).
  "fencepost"       the same fence when the sun comes up: a gold sky, the sun half over the hills right behind the tall post.
"""
import art, art2, kit
from art import eye, INK
from art2 import _ol
import art_za_ep16 as A16
import art_za_ep45 as A45

RO = {"body": "#c8462f", "shade": "#a5361f", "hackle": "#f2a93a", "hackle_d": "#d98a1f", "tail": "#2f6f5a", "tail_l": "#3f8f72", "line": "#5a2414",
      "beak": "#ffc23a", "beak_d": "#e8961a", "leg": "#f0a020", "comb": "#e8332e", "comb_d": "#c4231f"}
FP = (1380, 600)          # the top of the tall fence post in "fencepost" / "fencepost_early": the rooster stands here


# ------------------------------------------------------------------ the rooster
def rooster(p, c=RO):
    ln = c["line"]
    legs = "".join(f'<path d="M{x} -96 L{x} -10 M{x} -10 l-26 10 M{x} -10 l6 12 M{x} -10 l30 8" stroke="{c["leg"]}" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                   for x in (-30, 34))
    # long arching sickle feathers (the tail): three dark green arcs and two lighter ones
    tf = ['M-80 -200 C-150 -380 -260 -420 -300 -330 C-250 -360 -190 -330 -130 -190Z',
          'M-90 -180 C-190 -330 -300 -320 -320 -220 C-270 -270 -200 -250 -120 -160Z',
          'M-90 -160 C-200 -250 -290 -200 -290 -120 C-250 -170 -180 -160 -110 -130Z']
    tl = ['M-96 -190 C-170 -300 -240 -320 -262 -270 C-220 -290 -170 -260 -112 -176Z']
    tail = (f'<g id="{p}-tail">' + _ol("".join(f'<path d="{d}"/>' for d in tf + tl), ln, 6)
            + "".join(f'<path d="{d}" fill="{c["tail"]}"/>' for d in tf) + "".join(f'<path d="{d}" fill="{c["tail_l"]}"/>' for d in tl) + '</g>')
    body_sh = '<ellipse cx="0" cy="-180" rx="128" ry="98"/>'
    body = (_ol(body_sh, ln, 7) + f'<g fill="{c["body"]}">{body_sh}</g>'
            f'<ellipse cx="52" cy="-150" rx="72" ry="62" fill="{c["shade"]}" opacity=".55"/>')
    wing = (f'<g id="{p}-wing"><ellipse cx="-24" cy="-184" rx="78" ry="48" fill="{c["shade"]}" stroke="{ln}" stroke-width="7" transform="rotate(14 -24 -184)"/>'
            f'<path d="M-74 -160 q12 18 32 12 M-44 -152 q12 16 30 10 M-14 -148 q10 14 26 8" stroke="{c["body"]}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    hx, hy, hr = 112, -330, 56
    hackle_sh = f'<path d="M30 -240 Q40 -330 {hx - 20} {hy - 30} L{hx + 40} {hy + 20} Q140 -230 120 -190 Q70 -180 30 -240Z"/>'
    hackle = (_ol(hackle_sh, ln, 6) + f'<g fill="{c["hackle"]}">{hackle_sh}</g>'
              + "".join(f'<path d="M{x} {y} q8 22 2 40" stroke="{c["hackle_d"]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((60, -290), (86, -276), (110, -262), (72, -250))))
    comb_sh = "".join(f'<circle cx="{hx + dx}" cy="{hy + dy}" r="{r}"/>' for dx, dy, r in ((-44, -40, 18), (-24, -60, 22), (2, -70, 24), (28, -62, 21), (48, -44, 17)))
    comb_sh += f'<rect x="{hx - 52}" y="{hy - 56}" width="104" height="30" rx="14"/>'
    bx, by = hx + hr - 8, hy + 6
    wattle = f'<path d="M{bx - 14} {by + 14} q-6 50 12 66 q20 -10 10 -66Z" fill="{c["comb"]}" stroke="{ln}" stroke-width="5"/>'
    head = (f'<g id="{p}-neck">' + hackle + _ol(comb_sh, ln, 6) + f'<g fill="{c["comb"]}">{comb_sh}</g>'
            + _ol(f'<circle cx="{hx}" cy="{hy}" r="{hr}"/>', ln, 7) + f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c["body"]}"/>'
            + f'<ellipse cx="{hx + 22}" cy="{hy + 18}" rx="26" ry="20" fill="{c["comb"]}" opacity=".9"/>'
            + wattle
            + eye(f"{p}-eye", hx + 14, hy - 12, 21, iris="#e08a14", lid=c["body"])
            + f'<g id="{p}-lids" opacity="0"><circle cx="{hx + 14}" cy="{hy - 12}" r="22" fill="{c["body"]}"/><path d="M{hx - 6} {hy - 10} q20 12 40 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
            + f'<path d="M{hx - 8} {hy - 42} q22 -12 44 -2" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-jaw"><path d="M{bx} {by + 2} L{bx + 42} {by + 6} L{bx + 2} {by + 22}Z" fill="{c["beak_d"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>'
            f'<path d="M{bx} {by - 20} L{bx + 58} {by + 2} L{bx} {by + 8}Z" fill="{c["beak"]}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>')
    sh = '<ellipse cx="0" cy="3" rx="120" ry="13" fill="#000" opacity=".13"/>'
    return f'<g id="{p}"><g id="{p}-r">{sh}{legs}{tail}{body}{wing}{head}</g></g>'


def crowlines(p):
    return (f'<g id="{p}">' + "".join(f'<path d="M{20 + 34 * k} {-40 - 16 * k} q{26 + 10 * k} {40 + 16 * k} 0 {80 + 32 * k}" stroke="#fff" stroke-width="26" fill="none" stroke-linecap="round"/>'
                                     f'<path d="M{20 + 34 * k} {-40 - 16 * k} q{26 + 10 * k} {40 + 16 * k} 0 {80 + 32 * k}" stroke="#ff8a3d" stroke-width="14" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g>')


# ------------------------------------------------------------------ the alarm clock (it only ticks)
def clock(p):
    bell = lambda x, r: (f'<g transform="rotate({r} {x} -236)"><path d="M{x - 46} -230 a46 46 0 0 1 92 0Z" fill="#f2c94c" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                         f'<circle cx="{x}" cy="-280" r="9" fill="{INK}"/></g>')
    ticks = "".join(f'<rect x="-5" y="-212" width="10" height="22" rx="4" fill="{INK}" transform="rotate({k * 30} 0 -130)"/>' for k in range(12))
    return (f'<g id="{p}"><g id="{p}-c"><ellipse cx="0" cy="2" rx="100" ry="11" fill="#000" opacity=".14"/>'
            f'<path d="M-60 -40 l-26 40 M60 -40 l26 40" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
            + bell(-62, -24) + bell(62, 24) + f'<path d="M0 -230 V-262" stroke="{INK}" stroke-width="12"/><rect x="-30" y="-272" width="60" height="16" rx="8" fill="{INK}"/>'
            f'<circle cx="0" cy="-130" r="104" fill="#e8443a" stroke="{INK}" stroke-width="11"/><circle cx="0" cy="-130" r="80" fill="#fffaf0" stroke="{INK}" stroke-width="7"/>'
            + ticks + f'<path d="M0 -130 V-186 M0 -130 L38 -112" stroke="{INK}" stroke-width="11" stroke-linecap="round"/><circle cx="0" cy="-130" r="10" fill="{INK}"/>'
            f'<ellipse cx="-50" cy="-180" rx="18" ry="10" fill="#fff" opacity=".6" transform="rotate(-36 -50 -180)"/></g></g>')


def ticktock(p):
    m = lambda x, s: f'<path d="M{x} -30 l{14 * s} -16 M{x + 6 * s} 0 l{22 * s} 0 M{x} 30 l{14 * s} 16" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    return f'<g id="{p}">{m(-150, -1)}{m(150, 1)}</g>'


# ------------------------------------------------------------------ fact-board props
def sunrise(p):
    rays = "".join(f'<path d="M0 -170 L0 -236" stroke="#ffb020" stroke-width="20" stroke-linecap="round" transform="rotate({a})"/>' for a in (-80, -55, -30, 0, 30, 55, 80))
    return (f'<g id="{p}"><g transform="translate(0 -40)"><g id="{p}-rays">{rays}</g><circle cx="0" cy="0" r="140" fill="#ffd23f" stroke="#ffb020" stroke-width="12"/>'
            f'<circle cx="-40" cy="-50" r="28" fill="#fff6c8" opacity=".8"/></g>'
            f'<path d="M-330 0 C-220 -120 -80 -70 0 -80 C120 -90 220 -130 330 0Z" fill="#8fd470" stroke="#4f9a3c" stroke-width="10" stroke-linejoin="round"/></g>')


def moonstar(p):
    st = lambda x, y, r: f'<path d="M{x} {y - r} L{x + r * .3} {y - r * .3} L{x + r} {y} L{x + r * .3} {y + r * .3} L{x} {y + r} L{x - r * .3} {y + r * .3} L{x - r} {y} L{x - r * .3} {y - r * .3}Z" fill="#ffe98a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    return (f'<g id="{p}"><path d="M30 -110 a110 110 0 1 0 80 190 a90 90 0 1 1 -80 -190Z" fill="#fff6c9" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
            + st(150, -80, 34) + st(190, 60, 24) + '</g>')


# ------------------------------------------------------------------ places
def _sky_dawn(p, sun=(420, 660)):
    return (art._sky(p, "#ffb36b", "#fff0b8") + f'<circle cx="{sun[0]}" cy="{sun[1]}" r="260" fill="#fff6c4" opacity=".45"/>' + art._sun(p + "sun", sun[0], sun[1], 118, "#ffcf3a")
            + art._cloud(p + "c1", 1000, 180, 1.0, "#ffe2c8", .9) + art._cloud(p + "c2", 1620, 300, .7, "#ffd6bd", .9))


def _sky_early(p):
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x, y, r in ((300, 140, 6), (980, 90, 5), (1640, 180, 6)))
    return (art._sky(p, "#7b78c8", "#ffc2a6") + stars + '<ellipse cx="1380" cy="690" rx="700" ry="140" fill="#ffe3b0" opacity=".5"/>'
            + art._cloud(p + "c1", 700, 260, .9, "#c9b8e8", .8))


def bg_farm_dawn(p):
    far, mid, near = art2.bg_farm(p)
    far = _sky_dawn(p) + '<path d="M-500 700 C0 580 500 640 900 610 S1700 580 2420 680 L2420 800 L-500 800Z" fill="#a8e08a"/>'
    return far, mid + A16.GOLD, near + A16.GOLD


def _fence(post=FP):
    rail = '<rect x="-520" y="{y}" width="2960" height="20" rx="8" fill="#b98352" stroke="#7a4f2a" stroke-width="6"/>'
    posts = "".join(f'<rect x="{x - 16}" y="700" width="32" height="170" rx="8" fill="#c18a57" stroke="#7a4f2a" stroke-width="6"/>' for x in range(-460, 2440, 240) if abs(x - post[0]) > 120)
    big = (f'<rect x="{post[0] - 34}" y="{post[1] + 6}" width="68" height="{870 - post[1]}" rx="10" fill="#c18a57" stroke="#7a4f2a" stroke-width="8"/>'
           f'<rect x="{post[0] - 46}" y="{post[1] - 6}" width="92" height="22" rx="8" fill="#a8774a" stroke="#7a4f2a" stroke-width="7"/>'
           f'<path d="M{post[0] - 14} {post[1] + 60} v120 M{post[0] + 10} {post[1] + 120} v140" stroke="#a8774a" stroke-width="6" stroke-linecap="round"/>')
    return posts + rail.format(y=740) + rail.format(y=800) + big


def bg_fencepost(p, early=False):
    hills = '<path d="M-500 690 C0 590 500 650 900 620 S1700 590 2420 680 L2420 820 L-500 820Z" fill="#a8e08a"/>'
    far = (_sky_early(p) if early else _sky_dawn(p, (1380, 640))) + hills + A16._far_barn(300, 712, .36)
    mid = '<path d="M-500 790 C200 740 700 770 1200 750 S2000 740 2420 780 L2420 910 L-500 910Z" fill="#8fd470"/>' + _fence()
    near = ('<rect x="-500" y="860" width="2920" height="1200" fill="#7cc95e"/>'
            + "".join(A16._blades(x, y, s) for x, y, s in ((140, 1050, 1.1), (900, 1064, 1.0), (1760, 1046, 1.1)))
            + A16._flowers(((520, 1030, 11, "#fff"), (1240, 1054, 11, "#ffd23f"), (2000, 1030, 11, "#ff7aa2"))))
    tint = '<rect x="-700" y="-1100" width="3400" height="3400" fill="#5a4fa0" opacity=".10"/>' if early else A16.GOLD
    return far, mid + tint, near + tint


art.BG.update({"farm_dawn": bg_farm_dawn, "fencepost": bg_fencepost, "fencepost_early": lambda p: bg_fencepost(p, True)})
art.PLACE.update({"farm_dawn": "the farm at sunrise", "fencepost": "the tall fence post at sunrise", "fencepost_early": "the tall fence post before the sun is up"})
