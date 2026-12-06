"""Pictures for za_ep34 "Can Poppy Swim in the Icy Sea?" (Arctic week, Dec 5 2026). New places and props only: no character, place or older
prop is drawn differently (Poppy standing is art2 "bear", Poppy and Mama swimming are art_zc_ep27 "bear_swim", the seals are art_zc_ep18 "seal",
the Arctic places, art_zc_ep27's floe / sea_glass / swirl / turn_arrow, art_zc_ep13's water_front / splash and art_za_ep11's warm_layers as they are).

Places:
  iceedge       the edge of the sea ice: a white ice shelf on the left (top at y 860, its blue edge at x 1000-1060), the open sea on the right
                (water line ICE_SEA = 905 in front of the shelf), far ice hills; a swimmer in the sea stands at y ICE_SEA + 215 * s and has
                water_front drawn in front of it (props are in front of actors), so only its back and head show.
  iceedge_eve   the same in the evening (pink sky, warm far hills).
Props (each anchored as written):
  floe_big(p, w)   art_zc_ep27.floe, w wide (a floe a cub can stand on); anchored at the middle of its water line.
  coldpuff(p)      three little white "brr" lines that shiver beside a paw (-c0..-c2); about 200 x 160, anchored at its middle.
"""
import art, art2
import art_zc_ep27 as A27

ICE_SEA = 905        # the water line of "iceedge" in front of the ice shelf


def _iceedge(p, sky=("#bfe6ff", "#f2fbff"), hills="#dcefff"):
    far = (art._sky(p, *sky, y1=1100) + art._sun(p + "sun", 1560, 210, 70, "#fff7c9") + art._cloud(p + "c1", 420, 160) + art._cloud(p + "c2", 1180, 120, .7)
           + f'<path d="M-500 690 L-120 470 L240 640 L640 430 L1020 680 L1420 470 L1820 650 L2420 500 L2420 720 L-500 720Z" fill="{hills}"/>'
           '<path d="M-120 470 L0 540 L-80 564Z M640 430 L760 516 L660 544Z M1420 470 L1540 548 L1440 572Z" fill="#fff"/>')
    sea = ('<defs><linearGradient id="ie%s" gradientUnits="userSpaceOnUse" x1="0" y1="700" x2="0" y2="1400"><stop offset="0" stop-color="#8fd6f5"/>'
           '<stop offset="1" stop-color="#3f94cf"/></linearGradient></defs><rect x="-500" y="700" width="2920" height="1400" fill="url(#ie%s)"/>' % (p, p))
    lines = "".join(f'<path d="M{x} {y} q50 -18 100 0 q50 18 100 0" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>'
                    for x, y in ((1200, 760), (1700, 790), (2050, 750), (1450, 840)))
    far_floes = (f'<g transform="translate(1900 770) scale(.45)">{A27.floe(p + "ff1", 380)}</g>'
                 f'<g transform="translate(260 740) scale(.35)">{A27.floe(p + "ff2", 300)}</g>')
    mid = sea + lines + far_floes
    shelf = ('<path d="M-500 860 C0 840 500 856 980 852 L1040 880 L1060 1400 L-500 1400Z" fill="#ffffff"/>'
             '<path d="M980 852 L1040 880 L1060 1400 L1000 1400 Z" fill="#9cd3f2"/>'
             '<path d="M-500 900 C0 884 500 896 1000 892" stroke="#dcefff" stroke-width="10" fill="none"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="8" fill="#dcefff"/>' for x, y, w in ((200, 960, 120), (640, 1010, 110), (-200, 1000, 90))))
    return far, mid, shelf


def bg_iceedge(p): return _iceedge(p)
def bg_iceedge_eve(p): return _iceedge(p, ("#f7a8c4", "#ffe2b0"), "#f2d6e8")


def floe_big(p, w=760): return A27.floe(p, w)


def coldpuff(p):
    out = "".join(f'<path id="{p}-c{k}" d="M{x} {y} q20 -14 40 0 q20 14 40 0" stroke="#2f6fae" stroke-width="12" fill="none" stroke-linecap="round"/>'
                  for k, (x, y) in enumerate(((-90, -60), (-40, 0), (-90, 60))))
    return f'<g id="{p}">{out}</g>'


art.BG.update({"iceedge": bg_iceedge, "iceedge_eve": bg_iceedge_eve})
art.PLACE.update({"iceedge": "the edge of the sea ice, the open sea beside it", "iceedge_eve": "the edge of the sea ice in the evening"})
