"""Pictures for zc_ep61 "Why Can't an Ostrich Fly?" (Savanna week, Dec 22 2026). New props and boards only: no character, place or older
prop is drawn differently (the ostrich is art_zc_ep14's "ostrich_mom" rig as it is, Tumble art2's calf, Milo art.py's; the places are
art_zc_ep58's tall-sky savanna places; the running board is art_za_ep57's runboard; the bush is art_za_ep28's). Props are drawn IN FRONT
of the actors.

Looks read on Dec 22 2026 (quotes in episodes/zc_ep61.py): "Unlike most birds' feathers, ostrich feathers are loose, soft, and smooth. They
don't hook together the way feathers of other birds do." (San Diego Zoo); "its feet have only two toes for greater speed" (San Diego Zoo);
"They can change direction quickly by raising one wing and lowering the other." (Ranger Rick); "Ostriches are heavy with small flight wings"
(Smithsonian's National Zoo).

Props:
  prints(p)     a line of four two-toed ostrich footprints pressed in the sand, going to the right, far apart (one big toe and one small toe
                each), flat on the ground; anchored at the first print. Parts -a -b -c -d (one per print).
  bigboard(p)   picture board (1300 x 760), sunny sky: the ostrich standing tall on the right (-os), a little bluebird on the left (-bird),
                a soft ring round the ostrich (-rbig, hidden).
  wingboard(p)  picture board: the ostrich (-os) with a ring round her small wing (-rwing, hidden); on the right a panel with two feathers:
                a neat flight feather whose little barbs hook into a smooth edge (top) and an ostrich plume, loose and fluffy (-plume,
                bottom); a ring round the plume (-rplume, hidden).
  toeboard(p)   picture board on sand: one big ostrich foot close up (two toes: a big inner toe with a claw and a small outer toe, -foot),
                and a two-toed footprint beside it (-print); a ring round the two toes (-rtoe, hidden).
  steerboard(p) picture board, the savanna from the side: a bush in the middle, a dotted path curving round it (-path), and the ostrich
                running round it, one wing up and one wing down (-os; the far wing -os-w2 is lowered, the near -oswing is raised).
  ost_thumb(p)  the thumbnail drawing: the ostrich with both wings lifted high, flapping, her feet on the ground, little dust puffs.
"""
import art, art2, kit
from art import INK
import art_zc_ep14 as A14
import art_za_ep28 as A28
from art_zc_ep60 import _board, _ring, W, H

OM = A14.OST_MOM
_ol = A14._ol


def _sky(x0=-W / 2, w=W, ground=250):
    return (f'<rect x="{x0}" y="{-H / 2}" width="{w}" height="{H}" fill="#9fd4f2"/><circle cx="{x0 + w - 140}" cy="-250" r="70" fill="#ffe27a"/>'
            f'<rect x="{x0}" y="{ground}" width="{w}" height="{H}" fill="#e2c46a"/><path d="M{x0} {ground} H{x0 + w}" stroke="#c9a84a" stroke-width="14"/>')


def _ostrich(pid, x, y, s, wing=0, far=None):
    """the ostrich_mom drawing at (x, y), scale s; wing = how far the near wing is lifted (degrees, negative = up); far = a far wing drawn
    lowered behind the body (degrees), for the steering pose."""
    o = A14.ostrich(pid, OM)
    if wing:
        o = o.replace(f'<g id="{pid}-wing">', f'<g id="{pid}-wing" transform="rotate({wing} -150 -600)">')
    if far is not None:
        wing_d = "M-150 -600 C-60 -660 90 -650 150 -590 C120 -540 40 -520 -40 -526 C-110 -530 -150 -560 -150 -600Z"
        fw = (f'<g id="{pid}-w2" transform="rotate({far} -150 -600)">{_ol(f"<path d=\"{wing_d}\"/>", OM["line"], 7)}'
              f'<path d="{wing_d}" fill="{OM["plume2"]}"/></g>')
        o = o.replace(f'<g id="{pid}-all">', f'<g id="{pid}-all">{fw}')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def _toe2(x, y, s=1.0, col="#b8925a", dark="#8f6a3a"):
    """one two-toed footprint, pointing up the page: a long big toe with a claw mark at its tip and a shorter little toe beside it"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="-22" cy="-40" rx="40" ry="112" fill="{dark}" opacity=".85"/><ellipse cx="-22" cy="-160" rx="14" ry="16" fill="{dark}"/>'
            f'<ellipse cx="50" cy="10" rx="26" ry="64" fill="{dark}" opacity=".8"/></g>')


def prints(p):
    # a print lies flat on the ground: drawn pointing up the page, turned to point right (the way she ran), then squashed flat
    out = "".join(f'<g id="{p}-{k}" transform="translate({x} 0)"><g transform="scale(1 .5)">{_toe2(0, 0, .9)}</g></g>'
                  for k, x in (("a", 0), ("b", 380), ("c", 760), ("d", 1140)))
    return f'<g id="{p}">{out}</g>'


def bigboard(p):
    bird = f'<g id="{p}-bird" transform="translate(-380 250) scale(.42)">{art.milo(p + "bm")}</g>'
    os = f'<g id="{p}-os">{_ostrich(p + "o", 230, 250, .55)}</g>'
    return _board(p, _sky() + bird + os + _ring(p, "rbig", 250, -50, 260, 330))


def wingboard(p):
    left = _sky(-W / 2, 760) + f'<g id="{p}-os">{_ostrich(p + "o", -300, 250, .6, wing=-6)}</g>'
    right = f'<rect x="110" y="{-H / 2}" width="540" height="{H}" fill="#fff4dc"/><path d="M110 {-H / 2} V{H / 2}" stroke="{INK}" stroke-width="10"/>'
    # a neat flight feather: a stiff shaft, close straight barbs making one smooth edge
    barbs = "".join(f'<path d="M{x} -170 L{x + 40} -230" stroke="#6f8fb3" stroke-width="9" stroke-linecap="round"/><path d="M{x} -170 L{x + 40} -110" stroke="#6f8fb3" stroke-width="9" stroke-linecap="round"/>'
                    for x in range(210, 520, 22))
    neat = (f'<path d="M190 -170 C260 -250 470 -250 580 -170 C470 -90 260 -90 190 -170Z" fill="#a9c3df" stroke="{INK}" stroke-width="7"/>{barbs}'
            f'<path d="M170 -170 H590" stroke="#4c6a8e" stroke-width="10" stroke-linecap="round"/>')
    # an ostrich plume: soft loose curly strands that do not hook together
    strands = "".join(f'<path d="M{x} 150 q{18 + k % 3 * 6} {-60 - k % 4 * 14} {50 + k % 2 * 20} {-80 - k % 3 * 20}" stroke="{OM["plume"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                      f'<path d="M{x} 150 q{18 + k % 3 * 6} {60 + k % 4 * 14} {50 + k % 2 * 20} {80 + k % 3 * 20}" stroke="{OM["plume2"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                      for k, x in enumerate(range(200, 520, 30)))
    plume = f'<g id="{p}-plume">{strands}<path d="M180 150 H560" stroke="#9a8774" stroke-width="10" stroke-linecap="round"/></g>'
    rings = _ring(p, "rwing", -300, -95, 190, 90) + _ring(p, "rplume", 380, 150, 230, 140)
    return _board(p, left + right + neat + plume + rings)


def _foot(pid):
    """one ostrich foot close up, from the side: the scaly lower leg, a long big toe with a strong dark claw at its tip, and a shorter little
    toe just behind it (two toes, nothing more)"""
    ln = OM["line"]
    leg = '<rect x="-55" y="-430" width="110" height="380" rx="44"/>'
    small = '<rect x="-40" y="-120" width="210" height="70" rx="35"/>'
    big = '<rect x="-70" y="-70" width="330" height="86" rx="43"/>'
    scales = "".join(f'<path d="M-50 {y} h100" stroke="{OM["skin2"]}" stroke-width="8" opacity=".8"/>' for y in range(-400, -110, 46))
    return (f'<g id="{pid}">{_ol(small, ln, 7)}<g fill="{OM["skin2"]}">{small}</g>{_ol(leg, ln, 7)}<g fill="{OM["skin"]}">{leg}</g>{scales}'
            f'{_ol(big, ln, 7)}<g fill="{OM["skin"]}">{big}</g>'
            f'<path d="M30 -48 v44 M110 -48 v44 M190 -48 v44 M40 -100 v30 M110 -100 v30" stroke="{OM["skin2"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M250 -60 C300 -56 330 -30 320 0 C300 16 270 16 250 10Z" fill="#4a3528" stroke="{ln}" stroke-width="7"/>'
            f'<path d="M160 -110 C190 -106 206 -92 200 -72 C190 -62 176 -62 166 -66Z" fill="#4a3528" stroke="{ln}" stroke-width="6"/></g>')


def toeboard(p):
    bg = (f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#f2dc9a"/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#d9bd6a"/>' for x, y in ((-560, -300), (-200, 300), (120, -320), (520, 280), (600, -200), (-480, 250))))
    foot = f'<g transform="translate(-380 250) scale(1.05)">{_foot(p + "-foot")}</g>'
    pr = f'<g id="{p}-print">{_toe2(330, 90, 2.0)}</g>'
    return _board(p, bg + foot + pr + _ring(p, "rtoe", -210, 200, 300, 110))


def steerboard(p):
    bg = _sky(ground=220)
    bush = f'<g transform="translate(0 260) scale(1.0)">{A28.bush(p + "-bush")}</g>'
    path = (f'<path id="{p}-path" d="M-560 300 C-300 300 -260 120 0 120 C260 120 300 300 560 300" stroke="#ffffff" stroke-width="16" '
            f'stroke-dasharray="30 26" fill="none" stroke-linecap="round"/>')
    os = f'<g id="{p}-os">{_ostrich(p + "o", 330, 330, .42, wing=-30, far=24)}</g>'
    return _board(p, bg + path + bush + os)


def ost_thumb(p):
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2e2b4" opacity=".9"/>' for x, y, r in ((-200, -10, 46), (-130, -30, 34), (200, -10, 44), (140, -26, 30)))
    return f'<g id="{p}">{_ostrich(p + "o", 0, 0, 1.0, wing=-38)}{puffs}</g>'
