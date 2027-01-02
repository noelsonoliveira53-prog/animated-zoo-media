"""Art for gc_ep13 "How Does a Bicycle Move?" (Gizmo Explains, daily run Dec 5 2026, session_014CFVfUir3JMEMr1VzbCr7T): one new place
(gtrack: a sunny bike path through a park, with a painted bike sign on the path and a bike rack) and the props (a bicycle seen from the side
whose wheels, pedals and chain move and whose parts light up; a close-up wheel with hub, spokes, rim and tyre; the first two-wheeled machine of
1817 with no pedals; a tall-wheel bicycle with the pedals on the front wheel; a set of gears seen from the side; a bicycle on a green hill; a
helmet). Registered from here the way art_gc_ep12.py does: nothing that exists changes. Props are drawn around (0, 0)."""
import math
import art
from art import SUN, INK
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2, _grad

RED = "#e8475a"; REDD = "#a8283a"; TYRE = "#2b3048"; RIM = "#c9d3e6"; WOOD = "#b8793f"; WOODD = "#7a4d2b"; GRASS = "#62b85a"; PATH = "#c9ced8"
LEAF = "#57c078"; AIRC = "#9ff6ff"


def arrow(pid, x1, y1, x2, y2, col=ACC, w=18, op=1):
    """A fat arrow from (x1, y1) to (x2, y2) with a navy outline (as art_gc_ep12.arrow)."""
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 40 * math.cos(a), y2 - 40 * math.sin(a); s, c = math.sin(a), math.cos(a)
    return (f'<g id="{pid}" opacity="{op}"><path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{NAVY}" stroke-width="{w + 14}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2} L{hx - 36 * s:.0f} {hy + 36 * c:.0f} L{hx + 36 * s:.0f} {hy - 36 * c:.0f}Z" fill="{col}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>')


def _flower(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-50" stroke="#2f8a4a" stroke-width="7"/>'
            + "".join(f'<circle cx="{18 * math.cos(a):.0f}" cy="{-60 + 18 * math.sin(a):.0f}" r="14" fill="{col}"/>' for a in (0, 1.26, 2.51, 3.77, 5.03))
            + f'<circle cx="0" cy="-60" r="11" fill="{SUN}"/></g>')


# ================================================================== place: the bike path
def bg_gtrack(p):
    """A sunny bike path through a park: blue sky with soft clouds, far green hills, round trees, a bike rack on the right, a wide grey path along
    the bottom with a dashed white middle line and a painted bike sign (floor line at y 860). Gizmo stands at the left."""
    tree = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="170" rx="12" fill="#8a5a32"/>'
                            f'<circle cx="0" cy="-230" r="120" fill="#4fae4a"/><circle cx="-80" cy="-180" r="80" fill="#5fbf5a"/><circle cx="80" cy="-190" r="86" fill="#57b552"/></g>')
    far = (_grad(f"{p}s", "#5f8fe0", "#cfe9ff") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/>'
           + f'<ellipse cx="300" cy="120" rx="140" ry="42" fill="#fff"/><ellipse cx="390" cy="92" rx="86" ry="40" fill="#fff"/>'
           + f'<ellipse cx="1500" cy="70" rx="120" ry="36" fill="#fff" opacity=".9"/><ellipse cx="1580" cy="46" rx="70" ry="32" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 620 C-200 470 300 500 700 560 S1500 470 2520 560 V800 H-600Z" fill="#8fd08a"/>')
    rack = (f'<g transform="translate(1640 800)">' + "".join(f'<path d="M{x} 0 V-90 Q{x} -130 {x + 40} -130 Q{x + 80} -130 {x + 80} -90 V0" stroke="{STEEL}" stroke-width="16" fill="none"/>'
                                                              f'<path d="M{x} 0 V-90 Q{x} -130 {x + 40} -130 Q{x + 80} -130 {x + 80} -90 V0" stroke="{NAVY}" stroke-width="4" fill="none"/>' for x in (-160, -40, 80))
            + f'<rect x="-190" y="-6" width="380" height="16" rx="6" fill="{NAVY}"/></g>')
    mid = (f'<path d="M-600 690 C200 650 900 680 1500 660 S2200 670 2520 670 V900 H-600Z" fill="#6cc070"/>'
           + tree(-260, 710, 1.0) + tree(130, 700, .8) + tree(2000, 700, .95) + tree(2300, 710, .8) + rack)
    sign = (f'<g transform="translate(980 1000) scale(1 .45)" opacity=".85"><circle cx="-70" cy="0" r="50" fill="none" stroke="#fff" stroke-width="12"/>'
            f'<circle cx="70" cy="0" r="50" fill="none" stroke="#fff" stroke-width="12"/><path d="M-70 0 L-10 -70 H50 L70 0 M-10 -70 L10 0 L-70 0 M40 -90 H70" stroke="#fff" stroke-width="12" fill="none" stroke-linejoin="round"/></g>')
    near = (f'<rect x="-600" y="780" width="3120" height="1820" fill="{GRASS}"/>'
            + f'<path d="M-600 850 C200 830 1200 840 2520 860 V1120 C1200 1100 200 1090 -600 1110Z" fill="{PATH}"/>'
            + f'<path d="M-600 856 C200 836 1200 846 2520 866" stroke="#aab1bf" stroke-width="8" fill="none"/>'
            + f'<path d="M-600 980 C200 962 1200 970 2520 990" stroke="#fff" stroke-width="12" stroke-dasharray="70 60" fill="none"/>' + sign
            + "".join(_flower(x, y, .8, c) for x, y, c in ((-350, 1230, "#ff7aa2"), (60, 1250, SUN), (1600, 1240, ACC), (2100, 1230, "#fff")))
            + "".join(f'<path d="M{x} 1300 l-8 -34 M{x + 10} 1300 l2 -40 M{x + 20} 1300 l12 -30" stroke="#3f9e3c" stroke-width="7" stroke-linecap="round"/>' for x in range(-560, 2500, 110)))
    return far, mid, near


art.BG.update({"gtrack": bg_gtrack})
art.PLACE.update({"gtrack": "the bike path in the park"})


# ================================================================== a wheel that turns (drawn around its hub)
def _spokes(r, n=16, col=STEEL, w=5):
    return "".join(f'<path d="M0 0 L{r * math.cos(2 * math.pi * k / n):.1f} {r * math.sin(2 * math.pi * k / n):.1f}" stroke="{col}" stroke-width="{w}"/>' for k in range(n))


def _wheel(gid, cx, cy, r=200, rim=RIM, spoke=STEEL, tyre=TYRE):
    """A tyre (static ring) and, in it, the turning part (group gid, drawn around the hub so it turns on svgOrigin cx cy): rim, spokes, hub, valve."""
    turn = (f'<g transform="translate({cx} {cy})"><g id="{gid}">{_spokes(r - 22, 16, spoke)}'
            f'<circle r="{r - 22}" fill="none" stroke="{NAVY}" stroke-width="18"/><circle r="{r - 22}" fill="none" stroke="{rim}" stroke-width="10"/>'
            f'<rect x="-7" y="{-(r - 22) - 26}" width="14" height="26" rx="4" fill="{SUN}" stroke="{NAVY}" stroke-width="4"/>'
            f'<circle r="22" fill="{SILVER}" stroke="{NAVY}" stroke-width="7"/><circle r="7" fill="{NAVY}"/></g></g>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r - 6}" fill="none" stroke="{NAVY}" stroke-width="34"/><circle cx="{cx}" cy="{cy}" r="{r - 6}" fill="none" stroke="{tyre}" stroke-width="24"/>'
            + "".join(f'<path d="M{cx + (r + 4) * math.cos(a):.0f} {cy + (r + 4) * math.sin(a):.0f} L{cx + (r - 14) * math.cos(a):.0f} {cy + (r - 14) * math.sin(a):.0f}" stroke="#454b66" stroke-width="5"/>'
                      for a in [2 * math.pi * k / 36 for k in range(36)])
            + turn)


def _ring(gid, cx, cy, r, w=16, op=0):
    return f'<g id="{gid}" opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACC}" stroke-width="{w}"/></g>'


def _gear(r, teeth, col=STEEL):
    """A toothed gear disc around (0, 0)."""
    pts = []
    for k in range(teeth * 2):
        a = math.pi * k / teeth; rr = r + 12 if k % 2 == 0 else r
        pts.append(f"{rr * math.cos(a):.1f} {rr * math.sin(a):.1f}")
    return (f'<path d="M{" L".join(pts)}Z" fill="{col}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle r="{r * .55:.0f}" fill="none" stroke="{NAVY}" stroke-width="5"/>'
            + "".join(f'<circle cx="{r * .33 * math.cos(a):.0f}" cy="{r * .33 * math.sin(a):.0f}" r="{r * .1:.0f}" fill="{NAVY}" opacity=".6"/>' for a in (0, 2.09, 4.19)))


# ================================================================== the bicycle, side view
RW = (-330, 130); FW = (340, 130); BB = (-20, 150); WR = 200; CR = 74; SR = 34; CRANK = 120
CHAIN = (f"M{RW[0]} {RW[1] - SR} L{BB[0]} {BB[1] - CR} A{CR} {CR} 0 0 1 {BB[0]} {BB[1] + CR} L{RW[0]} {RW[1] + SR} A{SR} {SR} 0 0 1 {RW[0]} {RW[1] - SR}Z")


def bike(pid, tilt=0):
    """A red bicycle facing right, about 1100 wide, the hub line at y 130, the tyres touching y 340 (ground). Turning parts: -wr (back wheel), -wf (front
    wheel), -crank (the big front gear with the crank arms and both pedals); each is drawn around its own hub, so it turns on svgOrigin 0 0, -chain (the chain's
    links: tween strokeDashoffset), -lever (the brake lever on the handlebar), -pads (the brake pads at the top of the front rim; they press down 10).
    Glows (opacity 0): -pg (pedals and crank), -gg (the big gear), -cg (chain), -rwg (back wheel), -fwg (front wheel), -hg (handlebars), -lg (brake
    lever), -bpg (brake pads on the rim), -tg (both tyres), -air (dots of air inside the front tyre), -hubg / -spg / -rimg (hub, spokes, rim of the
    front wheel), -seatg (the seat). Arrows (opacity 0): -go (forward, in front of the bike), -turn (a curved arrow: the front wheel turns)."""
    frame = lambda d, w=30: f'<path d="{d}" stroke="{NAVY}" stroke-width="{w + 14}" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="{d}" stroke="{RED}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    tubes = (frame(f"M{BB[0]} {BB[1]} L-105 -120 L250 -150 L268 -90 L{BB[0]} {BB[1]}") + frame(f"M{BB[0]} {BB[1]} L{RW[0]} {RW[1]} L-105 -120", 22)
             + frame(f"M262 -120 L{FW[0]} {FW[1]}", 24) + frame("M-105 -120 L-118 -170", 22))
    seat = (f'<g><path d="M-200 -196 Q-120 -222 -40 -200 Q-60 -170 -120 -172 Q-180 -172 -200 -196Z" fill="{TYRE}" stroke="{NAVY}" stroke-width="8"/></g>'
            f'<g id="{pid}-seatg" opacity="0"><path d="M-200 -196 Q-120 -222 -40 -200 Q-60 -170 -120 -172 Q-180 -172 -200 -196Z" fill="none" stroke="{ACC}" stroke-width="14"/></g>')
    bars_d = "M250 -150 L232 -232 M170 -240 Q230 -246 290 -236 Q330 -228 320 -196"
    bars = (f'<path d="{bars_d}" stroke="{NAVY}" stroke-width="34" stroke-linecap="round" fill="none"/><path d="{bars_d}" stroke="{STEEL}" stroke-width="20" stroke-linecap="round" fill="none"/>'
            f'<path d="M150 -242 L196 -244" stroke="{TYRE}" stroke-width="30" stroke-linecap="round"/>'
            f'<g transform="translate(206 -268)"><path d="M-22 0 A22 22 0 0 1 22 0Z" fill="{SUN}" stroke="{NAVY}" stroke-width="6"/><rect x="-26" y="-2" width="52" height="10" rx="4" fill="{SILVER}" stroke="{NAVY}" stroke-width="4"/></g>')
    hg = f'<g id="{pid}-hg" opacity="0"><path d="{bars_d}" stroke="{ACC}" stroke-width="46" stroke-linecap="round" fill="none" opacity=".75"/></g>'
    lever = (f'<g id="{pid}-lever"><path d="M300 -232 Q350 -214 352 -168" stroke="{NAVY}" stroke-width="22" stroke-linecap="round" fill="none"/>'
             f'<path d="M300 -232 Q350 -214 352 -168" stroke="{SILVER}" stroke-width="10" stroke-linecap="round" fill="none"/></g>')
    lg = f'<g id="{pid}-lg" opacity="0"><circle cx="336" cy="-200" r="54" fill="none" stroke="{ACC}" stroke-width="14"/></g>'
    # the brake on the front wheel: a caliper over the top of the tyre, its pad on the rim
    rimtop = FW[1] - (WR - 22)
    caliper = (f'<path d="M300 {rimtop - 70} Q{FW[0]} {rimtop - 100} 380 {rimtop - 70} L374 {rimtop - 20} M300 {rimtop - 70} L306 {rimtop - 20}" stroke="{NAVY}" stroke-width="22" fill="none" stroke-linecap="round"/>'
               f'<path d="M300 {rimtop - 70} Q{FW[0]} {rimtop - 100} 380 {rimtop - 70} L374 {rimtop - 20} M300 {rimtop - 70} L306 {rimtop - 20}" stroke="{SILVER}" stroke-width="10" fill="none" stroke-linecap="round"/>'
               f'<path d="M{FW[0] - 60} {rimtop - 100} Q{FW[0] - 40} {rimtop - 160} 300 -230" stroke="{TYRE}" stroke-width="8" fill="none"/>')
    pads = (f'<g id="{pid}-pads"><rect x="290" y="{rimtop - 30}" width="30" height="24" rx="6" fill="{TYRE}" stroke="{NAVY}" stroke-width="5"/>'
            f'<rect x="360" y="{rimtop - 30}" width="30" height="24" rx="6" fill="{TYRE}" stroke="{NAVY}" stroke-width="5"/></g>')
    bpg = f'<g id="{pid}-bpg" opacity="0"><ellipse cx="{FW[0]}" cy="{rimtop - 14}" rx="88" ry="42" fill="none" stroke="{ACC}" stroke-width="14"/></g>'
    chain = (f'<path d="{CHAIN}" stroke="{NAVY}" stroke-width="20" fill="none"/>'
             f'<path id="{pid}-chain" d="{CHAIN}" stroke="{SILVER}" stroke-width="10" stroke-dasharray="16 10" stroke-dashoffset="0" fill="none"/>')
    cg = f'<g id="{pid}-cg" opacity="0"><path d="{CHAIN}" stroke="{ACC}" stroke-width="30" fill="none" opacity=".85"/><path d="{CHAIN}" stroke="{NAVY}" stroke-width="6" stroke-dasharray="16 10" fill="none"/></g>'
    sprocket = f'<g transform="translate({RW[0]} {RW[1]})">{_gear(SR - 6, 12, SILVER)}</g>'
    pedal = lambda x, y: (f'<path d="M0 0 L{x} {y}" stroke="{NAVY}" stroke-width="26" stroke-linecap="round"/><path d="M0 0 L{x} {y}" stroke="{SILVER}" stroke-width="14" stroke-linecap="round"/>'
                          f'<rect x="{x - 34}" y="{y - 12}" width="68" height="24" rx="8" fill="{TYRE}" stroke="{NAVY}" stroke-width="6"/>')
    crank = (f'<g transform="translate({BB[0]} {BB[1]})"><g id="{pid}-crank">{_gear(CR - 10, 24, SILVER)}{pedal(round(CRANK * .5), round(CRANK * .866))}{pedal(-round(CRANK * .5), -round(CRANK * .866))}'
             f'<circle r="16" fill="{NAVY}"/></g></g>')
    pg = (f'<g id="{pid}-pg" opacity="0"><circle cx="{BB[0] + CRANK * .5:.0f}" cy="{BB[1] + CRANK * .866:.0f}" r="56" fill="none" stroke="{ACC}" stroke-width="14"/>'
          f'<circle cx="{BB[0] - CRANK * .5:.0f}" cy="{BB[1] - CRANK * .866:.0f}" r="56" fill="none" stroke="{ACC}" stroke-width="14"/></g>')
    gg = _ring(f"{pid}-gg", BB[0], BB[1], CR + 18, 16)
    tg = (f'<g id="{pid}-tg" opacity="0"><circle cx="{RW[0]}" cy="{RW[1]}" r="{WR - 6}" fill="none" stroke="{ACC}" stroke-width="30" opacity=".8"/>'
          f'<circle cx="{FW[0]}" cy="{FW[1]}" r="{WR - 6}" fill="none" stroke="{ACC}" stroke-width="30" opacity=".8"/></g>')
    air = (f'<g id="{pid}-air" opacity="0">' + "".join(f'<circle cx="{FW[0] + (WR - 6) * math.cos(a):.0f}" cy="{FW[1] + (WR - 6) * math.sin(a):.0f}" r="7" fill="#fff"/>'
                                                       for a in [2 * math.pi * k / 18 for k in range(18)]) + '</g>')
    hubg = _ring(f"{pid}-hubg", FW[0], FW[1], 40, 14)
    spg = (f'<g id="{pid}-spg" opacity="0"><g transform="translate({FW[0]} {FW[1]})">{_spokes(WR - 30, 16, ACC, 12)}</g></g>')
    rimg = _ring(f"{pid}-rimg", FW[0], FW[1], WR - 22, 18)
    go = arrow(f"{pid}-go", 580, 40, 820, 40, op=0)
    turn = (f'<g id="{pid}-turn" opacity="0"><path d="M560 300 Q700 300 760 160" stroke="{NAVY}" stroke-width="34" fill="none" stroke-linecap="round"/>'
            f'<path d="M560 300 Q700 300 760 160" stroke="{ACC}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="M790 110 L720 160 L800 196Z" fill="{ACC}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/></g>')
    body = (f'<g id="{pid}-wr_o">{_wheel(pid + "-wr", *RW, WR)}</g><g>{_wheel(pid + "-wf", *FW, WR)}</g>' + sprocket + chain + tubes + caliper + pads + seat + bars + lever + crank
            + pg + gg + cg + _ring(f"{pid}-rwg", *RW, WR + 26) + _ring(f"{pid}-fwg", *FW, WR + 26) + hg + lg + bpg + tg + air + hubg + spg + rimg + go + turn)
    if tilt:
        body = f'<g transform="rotate({tilt} 0 340)">{body}</g>'
    return f'<g id="{pid}">{body}</g>'


def bike_up(pid): return bike(pid, -12)


# ================================================================== the first two-wheeled machine (1817): no pedals
def draisine(pid):
    """The first two-wheeled machine (1817), wood, about 1000 wide, hubs at y 160, tyres on y 340: two wooden wheels (-wr, -wf; svgOrigin 0 0),
    a wooden beam with a saddle, a steering bar. No pedals. -feet (opacity 0): two shoe prints on the ground under the middle and two push arrows
    pointing back (the rider's feet push on the ground). -mid (opacity 0): a dashed cyan ring where the pedals would be, empty."""
    wl = lambda gid, cx, cy: _wheel(gid, cx, cy, 180, rim=WOOD, spoke=WOODD, tyre=WOODD)
    beam = (f'<path d="M-340 -40 Q0 -70 330 -60" stroke="{NAVY}" stroke-width="58" stroke-linecap="round" fill="none"/>'
            f'<path d="M-340 -40 Q0 -70 330 -60" stroke="{WOOD}" stroke-width="42" stroke-linecap="round" fill="none"/>'
            f'<path d="M-320 -40 L-320 160 M310 -60 L330 160" stroke="{NAVY}" stroke-width="30" stroke-linecap="round"/><path d="M-320 -40 L-320 160 M310 -60 L330 160" stroke="{WOODD}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M300 -60 L280 -190 M220 -196 H340" stroke="{NAVY}" stroke-width="30" stroke-linecap="round"/><path d="M300 -60 L280 -190 M220 -196 H340" stroke="{WOODD}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-160 -96 Q-60 -122 40 -100 Q20 -64 -60 -66 Q-140 -66 -160 -96Z" fill="#c0392b" stroke="{NAVY}" stroke-width="8"/>')
    mid = f'<g id="{pid}-mid" opacity="0"><circle cx="0" cy="150" r="80" fill="none" stroke="{ACC}" stroke-width="12" stroke-dasharray="22 16"/></g>'
    shoe = lambda x: f'<ellipse cx="{x}" cy="352" rx="44" ry="16" fill="#8a5a32" opacity=".7"/>'
    feet = (f'<g id="{pid}-feet" opacity="0">{shoe(-80)}{shoe(60)}' + arrow(f"{pid}-push1", -10, 400, -260, 400).replace(f'id="{pid}-push1" opacity="1"', "") + '</g>')
    return f'<g id="{pid}">{wl(pid + "-wr", -320, 160)}{wl(pid + "-wf", 330, 160)}{beam}{mid}{feet}</g>'


# ================================================================== the tall-wheel bicycle: pedals on the front wheel
def tallwheel(pid):
    """A tall-wheel bicycle, about 900 wide: a big front wheel (-wf, hub 120 20, radius 320) with the crank and pedals ON its hub (-crank turns with it),
    a small back wheel (-wr, hub -340 260, radius 80), a curved backbone, a saddle on top, handlebars. Tyres on y 340. -pg (opacity 0): rings on the pedals."""
    big = _wheel(pid + "-wf", 120, 20, 320)
    small = _wheel(pid + "-wr", -340, 260, 80)
    spine_d = "M70 -290 Q-150 -300 -260 -60 Q-320 120 -340 260"
    spine = (f'<path d="{spine_d}" stroke="{NAVY}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="{spine_d}" stroke="{B2}" stroke-width="26" fill="none" stroke-linecap="round"/>'
             f'<path d="M120 20 L90 -320" stroke="{NAVY}" stroke-width="34" stroke-linecap="round"/><path d="M120 20 L90 -320" stroke="{B2}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M10 -350 Q90 -380 170 -350" stroke="{NAVY}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M10 -350 Q90 -380 170 -350" stroke="{STEEL}" stroke-width="14" fill="none" stroke-linecap="round"/>'
             f'<path d="M-40 -318 Q30 -346 100 -322 Q80 -292 30 -294 Q-20 -294 -40 -318Z" fill="{TYRE}" stroke="{NAVY}" stroke-width="8"/>')
    ped = lambda x, y: (f'<path d="M0 0 L{x} {y}" stroke="{NAVY}" stroke-width="24" stroke-linecap="round"/><path d="M0 0 L{x} {y}" stroke="{SILVER}" stroke-width="12" stroke-linecap="round"/>'
                        f'<rect x="{x - 30}" y="{y - 11}" width="60" height="22" rx="8" fill="{TYRE}" stroke="{NAVY}" stroke-width="6"/>')
    crank = f'<g transform="translate(120 20)"><g id="{pid}-crank">{ped(45, 78)}{ped(-45, -78)}<circle r="18" fill="{NAVY}"/></g></g>'
    pg = (f'<g id="{pid}-pg" opacity="0"><circle cx="165" cy="98" r="50" fill="none" stroke="{ACC}" stroke-width="14"/><circle cx="75" cy="-58" r="50" fill="none" stroke="{ACC}" stroke-width="14"/></g>')
    return f'<g id="{pid}">{small}{big}{spine}{crank}{pg}</g>'


# ================================================================== gears, seen from the side (one set on the back wheel)
_GR = (150, 120, 92, 66)


def gears(pid):
    """Four gears of the back wheel seen from the side, one inside the other (radii 150, 120, 92, 66), about 330 across, around (0, 0); the chain
    lies on one of them: -k0 (the biggest) to -k3 (the smallest), each a dashed arc over the gear's top (opacity 0 except -k1). Glows (opacity 0):
    -big (the biggest gear), -small (the smallest gear). -set turns on svgOrigin 0 0."""
    cols = ("#f3c845", SILVER, "#ffb35c", ACC)
    st = "".join(f'{_gear(r, max(10, r // 6), c)}' for r, c in zip(_GR, cols))
    arcs = ""
    for k, r in enumerate(_GR):
        rr = r + 18; d = f"M{-rr} 0 A{rr} {rr} 0 0 1 {rr} 0"
        arcs += (f'<g id="{pid}-k{k}" opacity="{1 if k == 1 else 0}"><path d="{d}" stroke="{NAVY}" stroke-width="22" fill="none"/>'
                 f'<path d="{d}" stroke="{SILVER}" stroke-width="10" stroke-dasharray="16 10" fill="none"/></g>')
    return (f'<g id="{pid}"><g id="{pid}-set">{st}<circle r="20" fill="{NAVY}"/></g>{arcs}'
            f'{_ring(pid + "-big", 0, 0, _GR[0] + 30, 14)}{_ring(pid + "-small", 0, 0, _GR[3] + 22, 12)}</g>')


# ================================================================== a bicycle on a green hill
def hill(pid):
    """A green hill about 1500 wide rising from left to right (its slope: y = 260 at x -700 up to y -60 at x 760), and a small bicycle on it (-ride: the
    bike group, starts at the bottom; move it x +500, y -110 to ride up the slope); the bike's wheels -bk-wr / -bk-wf and crank -bk-crank turn."""
    slope = (f'<path d="M-1400 300 L-700 260 L760 -60 L1500 -60 L1500 1400 L-1400 1400Z" fill="#74c06f"/><path d="M-1400 300 L-700 260 L760 -60 L1500 -60" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linejoin="round"/>'
             f'<path d="M-700 260 L760 -60" stroke="{PATH}" stroke-width="36"/><path d="M-700 260 L760 -60" stroke="#aab1bf" stroke-width="5"/>'
             + "".join(_flower(x, y, .6, c) for x, y, c in ((-400, 330, "#ff7aa2"), (100, 230, SUN), (520, 120, "#fff"))))
    b = bike(pid + "-bk", -12)
    return f'<g id="{pid}">{slope}<g id="{pid}-ride" transform="translate(-380 47)"><g transform="scale(.42)">{b}</g></g></g>'


# ================================================================== a bike helmet
def helmet(pid):
    """A round bike helmet seen from the side, about 520 wide, around (0, 0): a cyan shell with orange stripes and air vents, a soft inside edge,
    the chin strap with its buckle. -shine (opacity 0): a white sparkle."""
    shell = (f'<path d="M-250 60 Q-250 -220 0 -230 Q240 -226 260 40 Q200 70 100 66 L-180 76 Q-240 80 -250 60Z" fill="{ACC}" stroke="{NAVY}" stroke-width="12"/>'
             + "".join(f'<path d="M{x} -150 Q{x + 30} -60 {x + 10} 20" stroke="{ORANGE}" stroke-width="26" fill="none" stroke-linecap="round"/>' for x in (-130, -10, 110))
             + "".join(f'<ellipse cx="{x}" cy="-120" rx="22" ry="44" fill="{B1}" opacity=".85"/>' for x in (-70, 50))
             + f'<path d="M-230 70 Q-20 46 250 46" stroke="#ffe0a8" stroke-width="22" fill="none" stroke-linecap="round"/>'
             f'<path d="M-150 80 Q-130 150 -60 160 Q0 160 30 80" stroke="{NAVY}" stroke-width="14" fill="none"/><rect x="-86" y="146" width="40" height="28" rx="8" fill="{SILVER}" stroke="{NAVY}" stroke-width="6"/>')
    shine = f'<g id="{pid}-shine" opacity="0"><path d="M170 -200 l14 -40 l14 40 l40 14 l-40 14 l-14 40 l-14 -40 l-40 -14Z" fill="#fff" stroke="{NAVY}" stroke-width="5"/></g>'
    return f'<g id="{pid}">{shell}{shine}</g>'
