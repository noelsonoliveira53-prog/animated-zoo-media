"""Pictures for zc_ep31 "Where Do Polar Bear Cubs Sleep?" (Arctic week, Dec 5 2026). New places and props only: no character, rig, place or older
prop is drawn differently (Poppy and Mama are art2 "bear" as she is, Mama drawn bigger; art_zc_ep13's thermometer, art_zc_ep27's ruler and
turn_arrow, art_zc_ep18's snowflake and sun_icon are reused as they are).

Places:
  "denhill"   the snowy Arctic with a big snowdrift on the right (x 900 .. 2420, top about y 380), flat snow (y 935) on the left, a pale sky,
              far white hills. The den's round door is a prop (door), so snow can cover it.
  "denroom"   inside a snow den: a soft blue dome of snow (lit, so faces read), a white floor at y 935, a short tunnel rising to the right
              toward a round patch of daylight, a warm glow on the floor, a little air hole in the roof (x 900, y 120) with a pale ray.
Props (each anchored as written):
  door(p)       the den's round door in the snowdrift: a dark-blue arch with a thick snow rim, 320 wide, 270 tall, anchored at the middle of its
                bottom. Inside: -peek (two round white bear ears and the top of a head, clipped by the door; hidden), -plug (fresh snow filling the
                door; hidden), -glow (a warm light inside; hidden).
  snowfall(p)   six big snowflakes in a loose cloud (-f0..-f5), 520 x 420, anchored at its middle.
  puffs(p)      three snow puffs that fly up from digging paws (-p0..-p2), anchored at the paws.
  den_map(p)    a picture board: the snowdrift cut open like a cake: the door at the right, a short tunnel (-tun) going UP into one round room
                (-room, slightly higher than the tunnel), a mama bear lying in the room (-mama), an air hole through the roof (-hole) with
                three little air lines (-air), the door filled with snow (-snow, hidden), two tiny cubs at her tummy (-cubs, hidden).
                About 1500 x 820, anchored at the middle of its base.
  newborn(p)    a newborn polar bear cub lying on its tummy, eyes closed (-shut) or open (-open, hidden): soft, thin white fur, 600 long
                (as long as art_zc_ep27's 30 cm ruler at the same scale), anchored at the middle of its belly line (y 0 = the floor).
  twins(p)      two newborn cubs side by side, curled up (-c0 left, -c1 right), about 760 x 260, anchored at the middle of the floor line.
  months(p)     three winter calendar cards with a snowflake (-m0, -m1, -m2) and a fourth with a sun (-sun, spring); each card 230 x 280,
                1100 wide in all, anchored at the middle.
  milk(p)       a big white milk drop with a shine and a small heart, 260 x 340, anchored at its middle.
  sunray(p)     soft sun rays fanning down-left from the top right (spring daylight), 1400 x 900, anchored at the top right.
"""
import art, art2
from art import INK
from art2 import BEAR

SNOW, SNOW_SH, SKYT, SKYB = "#ffffff", "#d6ebfb", "#bfe6ff", "#f2fbff"
DOOR, DOOR_IN = "#2f4f8f", "#3d62a8"
FLOOR_Y = 935


def _bear(pid, s, x=0, y=0, flip=False):
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{art2.bear(pid)}</g>'


# ================================================================== places
def bg_denhill(p):
    """Outside the den: sky, far hills, flat snow on the left and a big snowdrift on the right."""
    far = (f'<rect x="-900" y="-2600" width="3700" height="1720" fill="{SKYT}"/>' + art._sky(p, SKYT, SKYB, y1=1100) + art._sun(p + "sun", 330, 210, 70, "#fff7c9") + art._cloud(p + "c1", 820, 150, .8) + art._cloud(p + "c2", 1500, 110, .6)
           + '<path d="M-500 700 L-120 470 L260 660 L620 430 L980 660 L1400 470 L1800 650 L2420 520 L2420 800 L-500 800Z" fill="#dcefff"/>'
           '<path d="M-120 470 L0 544 L-80 570Z M620 430 L740 520 L640 548Z M1400 470 L1520 548 L1420 574Z" fill="#fff"/>')
    mid = ('<path d="M-500 900 C200 870 700 890 1000 880 L2420 880 L2420 2600 L-500 2600Z" fill="#eef7ff"/>'
           f'<path d="M820 {FLOOR_Y} C900 700 1080 470 1400 400 C1700 340 2100 360 2420 420 L2420 {FLOOR_Y}Z" fill="#f7fbff" stroke="#b5d8f2" stroke-width="20"/>'
           '<path d="M1060 640 C1200 520 1360 470 1520 450" stroke="#e6f3fd" stroke-width="40" fill="none" stroke-linecap="round"/>'
           '<path d="M1900 520 C2050 500 2200 510 2400 540" stroke="#e6f3fd" stroke-width="34" fill="none" stroke-linecap="round"/>')
    near = (f'<path d="M-500 {FLOOR_Y - 10} C200 {FLOOR_Y - 30} 900 {FLOOR_Y - 6} 1400 {FLOOR_Y - 14} S2100 {FLOOR_Y - 10} 2420 {FLOOR_Y - 4} L2420 2600 L-500 2600Z" fill="{SNOW}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="9" fill="{SNOW_SH}"/>' for x, y, w in ((240, 1010, 120), (760, 1060, 150), (1500, 1020, 110), (1900, 1080, 140))))
    return far, mid, near


def bg_denroom(p):
    """Inside the den: a lit dome of snow, a white floor, a tunnel up to the right with daylight, an air hole in the roof."""
    far = (f'<rect x="-900" y="-2600" width="3700" height="5400" fill="#5d7fc4"/>'
           f'<path d="M-500 {FLOOR_Y} C-460 300 200 40 900 30 C1500 24 1900 200 2000 520 L2000 {FLOOR_Y}Z" fill="#8fb0e6"/>'
           f'<path d="M-300 {FLOOR_Y} C-240 380 260 150 900 140 C1420 136 1760 290 1840 560 L1840 {FLOOR_Y}Z" fill="#a9c6f0"/>'
           '<path d="M1700 700 L2420 300 L2420 520 L1840 860Z" fill="#7a9bd8"/>'
           '<circle cx="2330" cy="370" r="120" fill="#fff9df"/><circle cx="2330" cy="370" r="190" fill="#fff9df" opacity=".35"/>'
           '<path d="M860 40 L940 40 L1010 520 L790 520Z" fill="#ffffff" opacity=".18"/><ellipse cx="900" cy="80" rx="46" ry="30" fill="#eaf6ff"/>')
    mid = (f'<ellipse cx="820" cy="{FLOOR_Y - 120}" rx="760" ry="330" fill="#ffffff" opacity=".22"/>'
           f'<ellipse cx="820" cy="{FLOOR_Y - 90}" rx="520" ry="220" fill="#fff6dc" opacity=".3"/>'
           + "".join(f'<path d="M{x} {y} q30 -16 60 0" stroke="#c7dbf6" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, y in ((120, 420), (360, 260), (1460, 300), (1640, 520), (220, 640))))
    near = (f'<path d="M-500 {FLOOR_Y} C200 {FLOOR_Y - 18} 1200 {FLOOR_Y - 10} 2420 {FLOOR_Y - 20} L2420 2600 L-500 2600Z" fill="#eef6ff"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="9" fill="#d6e6fa"/>' for x, y, w in ((260, 1000, 130), (980, 1050, 160), (1700, 1010, 120))))
    return far, mid, near


# ================================================================== props
def door(p, peek=False, plug=False, glow=False):
    arch = "M-160 0 C-160 -170 -90 -270 0 -270 C90 -270 160 -170 160 0Z"
    clip = f'<clipPath id="{p}-clip"><path d="{arch}"/></clipPath>'
    inner = f'<path d="{arch}" fill="{DOOR}"/><path d="M-110 0 C-110 -120 -60 -200 0 -200 C60 -200 110 -120 110 0Z" fill="{DOOR_IN}"/>'
    glow = f'<g id="{p}-glow" opacity="{1 if glow else 0}"><ellipse cx="0" cy="-50" rx="120" ry="70" fill="#ffe7a3" opacity=".9"/><ellipse cx="0" cy="-50" rx="70" ry="40" fill="#fff6d6"/></g>'
    peek = (f'<g id="{p}-peek" opacity="{1 if peek else 0}" clip-path="url(#{p}-clip)"><g transform="translate(0 70)">'
            f'<circle cx="-62" cy="-232" r="34" fill="{BEAR["fill"]}" stroke="{BEAR["line"]}" stroke-width="9"/><circle cx="-62" cy="-228" r="17" fill="#f6c9d3"/>'
            f'<circle cx="62" cy="-232" r="34" fill="{BEAR["fill"]}" stroke="{BEAR["line"]}" stroke-width="9"/><circle cx="62" cy="-228" r="17" fill="#f6c9d3"/>'
            f'<circle cx="0" cy="-130" r="112" fill="{BEAR["fill"]}" stroke="{BEAR["line"]}" stroke-width="9"/>'
            f'<circle cx="-40" cy="-150" r="15" fill="#1a1a2e"/><circle cx="40" cy="-150" r="15" fill="#1a1a2e"/><circle cx="-35" cy="-156" r="5" fill="#fff"/><circle cx="45" cy="-156" r="5" fill="#fff"/>'
            '</g></g>')
    plug = (f'<g id="{p}-plug" opacity="{1 if plug else 0}"><path d="{arch}" fill="#e4f2fd" stroke="#9cc8ea" stroke-width="12"/>'
            '<path d="M-90 -120 q40 -30 80 -10 q40 -24 90 0" stroke="#e3f1fc" stroke-width="18" fill="none" stroke-linecap="round"/></g>')
    rim = (f'<path d="M-200 6 C-200 -210 -110 -320 0 -320 C110 -320 200 -210 200 6 L160 6 C160 -170 90 -270 0 -270 C-90 -270 -160 -170 -160 6Z" fill="{SNOW}" stroke="{SNOW_SH}" stroke-width="12" stroke-linejoin="round"/>')
    return f'<g id="{p}">{clip}{inner}{glow}{peek}{plug}{rim}</g>'


def _flake(pid, x, y, s=1.0):
    arms = "".join(f'<path d="M0 0 L0 -40" stroke="#ffffff" stroke-width="12" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 60))
    edge = "".join(f'<path d="M0 0 L0 -40" stroke="#8cc4ee" stroke-width="20" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return f'<g id="{pid}" transform="translate({x} {y}) scale({s})">{edge}{arms}</g>'


def snowfall(p):
    pts = ((-200, -160, 1.1), (-40, -190, .8), (140, -150, 1.2), (220, 10, .9), (-160, 60, 1.0), (40, 120, 1.15))
    return f'<g id="{p}">' + "".join(_flake(f"{p}-f{k}", x, y, s) for k, (x, y, s) in enumerate(pts)) + '</g>'


def puffs(p):
    def puff(k, x, y, r):
        return f'<g id="{p}-p{k}" opacity="0"><circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#cfe5f7" stroke-width="8"/><circle cx="{x + r * .6:.0f}" cy="{y + r * .3:.0f}" r="{r * .7:.0f}" fill="#ffffff" stroke="#cfe5f7" stroke-width="6"/></g>'
    return f'<g id="{p}">{puff(0, -60, -60, 50)}{puff(1, -150, -120, 40)}{puff(2, -20, -170, 36)}</g>'


def den_map(p, snow=False, cubs=False):
    mound = f'<path d="M-760 0 C-720 -520 -320 -820 60 -820 C420 -820 720 -560 760 0Z" fill="{SNOW}" stroke="#a9d0ef" stroke-width="18"/>'
    room = '<path d="M-560 -150 C-540 -480 -330 -620 -60 -620 C200 -620 340 -470 360 -150Z" fill="#5d7fc4"/>'
    room_in = '<path d="M-520 -160 C-500 -450 -320 -570 -60 -570 C180 -570 300 -440 320 -160Z" fill="#7d9fda"/>'
    glow = f'<g id="{p}-room"><ellipse cx="-110" cy="-280" rx="360" ry="200" fill="#ffffff" opacity=".3"/></g>'
    floor = '<path d="M-540 -150 L340 -150 L340 -130 L-540 -130Z" fill="#e8f3ff"/>'
    tun = (f'<g id="{p}-tun"><path d="M300 -170 L760 -40 L760 0 L560 0 L300 -110Z" fill="#5d7fc4"/>'
           f'<path d="M300 -170 L760 -40" stroke="#ffb020" stroke-width="0" fill="none"/></g>')
    door = f'<path d="M600 0 C600 -90 660 -150 760 -160 L760 0Z" fill="{DOOR}"/>'
    snow = f'<g id="{p}-snow" opacity="{1 if snow else 0}"><path d="M540 0 L330 -100 L330 -150 L760 -30 L760 0Z" fill="{SNOW}"/><path d="M590 0 C590 -100 660 -170 770 -180 L770 0Z" fill="{SNOW}" stroke="#a9d0ef" stroke-width="10"/></g>'
    hole = f'<g id="{p}-hole"><path d="M-110 -610 L-70 -610 L-40 -820 L-140 -820Z" fill="#5d7fc4"/></g>'
    air = (f'<g id="{p}-air">' + "".join(f'<path d="M{x} -860 q-16 -30 0 -60 q16 -30 0 -60" stroke="#7cc4ff" stroke-width="12" fill="none" stroke-linecap="round"/>' for x in (-130, -90, -50)) + '</g>')
    mama = f'<g id="{p}-mama">{_bear(p + "-mb", .62, -130, -150)}</g>'
    cubs = (f'<g id="{p}-cubs" opacity="{1 if cubs else 0}"><g transform="translate(70 -150) scale(.32)">{twins(p + "-tw")}</g></g>')
    return f'<g id="{p}">{mound}{room}{room_in}{glow}{floor}{tun}{door}{snow}{hole}{air}{mama}{cubs}</g>'


def newborn(p, eyes=True, open_=False):
    ln = BEAR["line"]; fill = "#fbf6ee"
    body = f'<ellipse cx="-30" cy="-80" rx="230" ry="88" fill="{fill}" stroke="{ln}" stroke-width="10"/>'
    legs = "".join(f'<ellipse cx="{x}" cy="-12" rx="46" ry="22" fill="{fill}" stroke="{ln}" stroke-width="8"/>' for x in (-170, -60, 110, 190))
    head = (f'<circle cx="190" cy="-120" r="96" fill="{fill}" stroke="{ln}" stroke-width="10"/>'
            f'<circle cx="140" cy="-200" r="28" fill="{fill}" stroke="{ln}" stroke-width="8"/><circle cx="141" cy="-197" r="14" fill="#f6c9d3"/>'
            f'<ellipse cx="262" cy="-96" rx="50" ry="38" fill="#ffffff" stroke="#e4dccd" stroke-width="5"/><ellipse cx="296" cy="-110" rx="16" ry="12" fill="#5a4a44"/>'
            f'<ellipse cx="240" cy="-92" rx="15" ry="9" fill="#ff8fb1" opacity=".55"/>')
    shut = f'<g id="{p}-shut" opacity="{0 if open_ else 1}"><path d="M190 -146 q18 14 36 0" stroke="{ln}" stroke-width="8" fill="none" stroke-linecap="round"/></g>' if eyes else ""
    opn = f'<g id="{p}-open" opacity="{1 if open_ else 0}"><circle cx="208" cy="-146" r="15" fill="#1a1a2e"/><circle cx="213" cy="-151" r="5" fill="#fff"/></g>' if eyes else ""
    fur = "".join(f'<path d="M{x} -160 q6 -14 0 -26" stroke="#e8e0d2" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (-180, -110, -40, 30))
    sh = '<ellipse cx="0" cy="4" rx="260" ry="16" fill="#000" opacity=".1"/>'
    return f'<g id="{p}">{sh}{legs}{body}{fur}{head}{shut}{opn}</g>'


def twins(p):
    return (f'<g id="{p}"><g id="{p}-c0"><g transform="translate(-200 0) scale(.62)">{newborn(p + "-a")}</g></g>'
            f'<g id="{p}-c1"><g transform="translate(200 0) scale(.62)">{newborn(p + "-b")}</g></g></g>')


def _card(pid, x, sun=False):
    face = (f'<rect x="-115" y="-140" width="230" height="280" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="12"/>'
            f'<rect x="-115" y="-140" width="230" height="64" rx="26" fill="{"#ffb020" if sun else "#5fb0ff"}" stroke="{INK}" stroke-width="12"/>'
            f'<circle cx="-56" cy="-148" r="12" fill="{INK}"/><circle cx="56" cy="-148" r="12" fill="{INK}"/>')
    if sun:
        rays = "".join(f'<path d="M0 0 L0 -86" stroke="#ffb020" stroke-width="14" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45))
        icon = f'<g transform="translate(0 30)">{rays}<circle r="56" fill="#ffd23f" stroke="{INK}" stroke-width="9"/></g>'
    else:
        icon = f'<g transform="translate(0 30) scale(1.3)">' + "".join(f'<g transform="rotate({a})"><path d="M0 0 L0 -50 M0 -32 L-14 -44 M0 -32 L14 -44" stroke="#5fb0ff" stroke-width="10" stroke-linecap="round"/></g>' for a in range(0, 360, 60)) + '</g>'
    return f'<g id="{pid}" transform="translate({x} 0)"><g>{face}{icon}</g></g>'


def months(p):
    return f'<g id="{p}">' + _card(f"{p}-m0", -420) + _card(f"{p}-m1", -140) + _card(f"{p}-m2", 140) + _card(f"{p}-sun", 420, True) + '</g>'


def milk(p):
    drop = f'<path d="M0 -170 C60 -80 130 -10 130 60 C130 130 70 170 0 170 C-70 170 -130 130 -130 60 C-130 -10 -60 -80 0 -170Z" fill="#ffffff" stroke="{INK}" stroke-width="12"/>'
    shine = '<path d="M-70 40 C-70 0 -40 -40 -20 -60" stroke="#dcefff" stroke-width="18" fill="none" stroke-linecap="round"/>'
    heart = '<path d="M0 110 C-50 70 -60 30 -30 20 C-12 14 0 30 0 40 C0 30 12 14 30 20 C60 30 50 70 0 110Z" fill="#ff8fb1"/>'
    return f'<g id="{p}">{drop}{shine}{heart}</g>'


def sunray(p):
    rays = "".join(f'<path d="M0 0 L{x} 900 L{x + 160} 900Z" fill="#fff6c9" opacity=".22"/>' for x in (-1400, -1050, -700, -380))
    return f'<g id="{p}">{rays}<circle cx="0" cy="0" r="120" fill="#fff6c9" opacity=".5"/></g>'


art.BG.update({"denhill": bg_denhill, "denroom": bg_denroom})
art.PLACE.update({"denhill": "the snowdrift with the den's round door", "denroom": "inside the snow den"})
