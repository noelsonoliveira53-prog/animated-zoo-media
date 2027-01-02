"""Art for zc_ep18 "Who Lives on the Ice?" (Nov 28 2026): Poppy's Arctic neighbours. New rigs, registered here the way art_zc_ep12.py registers
its rhino and fennec: a ringed seal ("seal", lying on its belly, facing right), a walrus ("walrus", tusks and whiskers) and an Arctic fox in its
white winter coat ("arcticfox") and its grey-brown summer coat ("arcticfox_summer"). Props: an ice hole a seal's head pops up through, a seal's
fore flipper with its claws on the ice, a walrus hooking its tusks on the ice edge and pulling itself up, a walrus face with its whiskers over
the sea floor, the round world with the Arctic at the top (Poppy) and the far south at the bottom (a penguin), a penguin with a red cross, a
snowflake and a sun (winter / summer), a fox paw with fur under it, a fox curled up under its tail.
Poppy is the existing rig ("bear", art2.py), the penguin is zc_ep14's rig drawing (art_zc_ep14.penguin), the places are the existing Arctic
places. Same hand as art.py / art2.py: flat fills, one warm dark outline round every moving part. Nothing here changes an existing character,
prop or place."""
import math
import art, art2, kit
from art import eye, INK
import art_zc_ep14 as A14

SEAL = {"fill": "#8f9aa6", "shade": "#76818d", "light": "#c9d1d9", "line": "#3d4650", "ring": "#b9c3cc", "far": "#7d8894"}
WAL = {"fill": "#c99278", "shade": "#ad7860", "light": "#e5b9a2", "line": "#5e3a2a", "far": "#b8826a", "tusk": "#fffbea", "muz": "#ddb09a"}
AFOX = {"fill": "#fbfbf6", "shade": "#e3e5e6", "light": "#ffffff", "line": "#5c6470", "far": "#e9ebee", "ear": "#f6c9d3", "tip": "#2a2a30", "fur": "#ffffff"}
AFOX_S = {"fill": "#8c7a66", "shade": "#76654f", "light": "#d9cfc2", "line": "#3f3226", "far": "#7c6a56", "ear": "#e6b8b0", "tip": "#2a2420", "fur": "#cdbfae"}
ICE, ICE_LN, WATER, WATER_D = "#ffffff", "#9cc6e6", "#4aa8e8", "#2d7fc0"


def _ol(shapes, ln, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _whiskers(x, y, n=3, ln="#3d4650", lng=70, side=1):
    return "".join(f'<path d="M{x} {y + k * 10} q{side * lng * .5:.0f} {-8 + k * 8} {side * lng} {-6 + k * 14}" stroke="{ln}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>' for k in range(n))


# ================================================================== ringed seal (lying on its belly on the ice, facing right, about 640 wide)
def seal(pid, c=SEAL):
    """A ringed seal on the ice. Parts: -neck (head: nods, looks; round 170 -150), -eye, -brow, -smile / -frown, -jaw, -ff (fore flipper with
    its claws, -claws), -tail (the hind flippers). Pale rings on its grey back (NOAA: "Ringed seals are the smallest and most common Arctic seal")."""
    ln = c["line"]
    body_d = "M-280 -24 C-310 -120 -160 -200 30 -196 C130 -194 200 -172 226 -120 L236 -22 C120 10 -150 10 -280 -24Z"
    rings = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="none" stroke="{c["ring"]}" stroke-width="7"/>'
                    for x, y, r in ((-170, -120, 22), (-90, -158, 18), (-10, -140, 24), (70, -165, 17), (120, -118, 20), (-120, -70, 16), (20, -82, 15)))
    body = (_ol(f'<path d="{body_d}"/>', ln, 8) + f'<path d="{body_d}" fill="{c["fill"]}"/>'
            f'<path d="M-270 -30 C-150 4 110 6 232 -26 L232 -60 C110 -30 -150 -34 -270 -60Z" fill="{c["light"]}" opacity=".7"/>{rings}')
    tail_d = "M-262 -50 C-320 -90 -380 -110 -400 -86 C-380 -60 -350 -40 -330 -30 C-360 -20 -390 0 -380 20 C-340 20 -300 0 -262 -20Z"
    tail = f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["shade"]}"/></g>'
    ff_d = "M90 -60 C140 -64 186 -40 196 -6 C170 6 120 6 86 -10Z"
    claws = "".join(f'<path d="M{x} -4 l12 14" stroke="#2a2a30" stroke-width="7" stroke-linecap="round"/>' for x in (140, 156, 172, 186))
    ff = f'<g id="{pid}-ff">{_ol(f"<path d=\"{ff_d}\"/>", ln, 7)}<path d="{ff_d}" fill="{c["shade"]}"/><g id="{pid}-claws">{claws}</g></g>'
    head_sh = '<circle cx="250" cy="-170" r="92"/><ellipse cx="330" cy="-142" rx="52" ry="40"/>'
    neck = (f'<g id="{pid}-neck">' + _ol(head_sh, ln, 8) + f'<circle cx="250" cy="-170" r="92" fill="{c["fill"]}"/>'
            f'<ellipse cx="330" cy="-142" rx="52" ry="40" fill="{c["light"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M318 -116 q20 14 40 0 q-4 20 -20 20 q-16 0 -20 -20Z" fill="#c9667d" stroke="{ln}" stroke-width="5"/></g>'
            f'<ellipse cx="372" cy="-156" rx="16" ry="12" fill="#2a2a30"/><ellipse cx="368" cy="-160" rx="6" ry="3" fill="#fff" opacity=".6"/>'
            + _whiskers(338, -140, 3, ln, 64, 1) + _whiskers(322, -136, 2, ln, 50, -1)
            + art2._mouth(pid, 346, -122, 30, ln, 5) + eye(f"{pid}-eye", 268, -194, 30, iris="#2a2a30", lid=c["fill"])
            + art2._brow(pid, 268, -236, 40, ln, 7) + f'<ellipse cx="296" cy="-146" rx="14" ry="8" fill="#ff8fb1" opacity=".5"/></g>')
    sh = '<ellipse cx="-20" cy="4" rx="300" ry="16" fill="#000" opacity=".12"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}{body}{ff}{neck}</g></g>'


# ================================================================== walrus (side view facing right, about 820 wide, 450 tall)
def walrus(pid, c=WAL):
    """A walrus resting on the ice. Parts: -neck (head; round 260 -260), -tusks (two long tusks), -wh (whiskers on the round muzzle), -eye, -brow,
    -smile / -frown, -jaw, -ff (fore flipper), -tail (hind flippers). PBS: "Both males and females have tusks"; SeaWorld: "To locate food,
    walruses use their vibrissae (whiskers)"."""
    ln = c["line"]
    body_d = "M-400 -24 C-430 -210 -210 -400 60 -404 C210 -404 300 -330 320 -220 L330 -22 C150 12 -250 12 -400 -24Z"
    body = (_ol(f'<path d="{body_d}"/>', ln, 9) + f'<path d="{body_d}" fill="{c["fill"]}"/>'
            f'<path d="M-380 -40 C-250 -2 150 0 320 -30 L320 -90 C150 -50 -250 -60 -390 -100Z" fill="{c["shade"]}" opacity=".55"/>'
            + "".join(f'<path d="M{x} {y} q30 -10 60 0" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((-200, -260), (-60, -320), (60, -250), (-150, -170), (120, -330))))
    tail_d = "M-380 -60 C-450 -100 -520 -110 -540 -80 C-510 -60 -470 -44 -450 -36 C-490 -26 -520 -2 -510 18 C-460 18 -420 0 -380 -24Z"
    tail = f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["shade"]}"/></g>'
    ff_d = "M120 -90 C180 -96 250 -60 266 -6 C220 8 150 8 110 -16Z"
    ff = f'<g id="{pid}-ff">{_ol(f"<path d=\"{ff_d}\"/>", ln, 7)}<path d="{ff_d}" fill="{c["shade"]}"/></g>'
    tusk = lambda x: f'<path d="M{x - 15} -214 C{x - 16} -150 {x - 4} -80 {x + 14} -40 C{x + 22} -90 {x + 18} -160 {x + 15} -214Z"/>'
    tusks = (f'<g id="{pid}-tusks">{_ol(tusk(372) + tusk(410), ln, 6)}<g fill="{c["tusk"]}">{tusk(372)}{tusk(410)}</g>'
             f'<path d="M370 -190 q2 60 12 110" stroke="#e8e0c8" stroke-width="5" fill="none"/></g>')
    head_sh = '<circle cx="320" cy="-300" r="118"/><ellipse cx="372" cy="-232" rx="62" ry="50"/><ellipse cx="420" cy="-238" rx="58" ry="48"/>'
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["shade"]}"/>' for x in (360, 384, 408, 432, 452) for y in (-250, -228))
    wh = f'<g id="{pid}-wh">{dots}' + "".join(f'<path d="M{x} -222 q{d * 6} 20 {d * 12} 40" stroke="{c["tusk"]}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, d in ((350, -1), (372, -1), (396, 0), (420, 1), (444, 1), (464, 1))) + '</g>'
    neck = (f'<g id="{pid}-neck">{tusks}' + _ol(head_sh, ln, 9) + f'<circle cx="320" cy="-300" r="118" fill="{c["fill"]}"/>'
            f'<ellipse cx="372" cy="-232" rx="62" ry="50" fill="{c["muz"]}"/><ellipse cx="420" cy="-238" rx="58" ry="48" fill="{c["muz"]}"/>{wh}'
            f'<g id="{pid}-jaw" opacity="0"><path d="M384 -190 q18 12 36 0 q-4 16 -18 16 q-14 0 -18 -16Z" fill="#c9667d" stroke="{ln}" stroke-width="5"/></g>'
            f'<ellipse cx="452" cy="-276" rx="12" ry="8" fill="{ln}"/><ellipse cx="420" cy="-282" rx="10" ry="7" fill="{ln}" opacity=".6"/>'
            + art2._mouth(pid, 400, -194, 26, ln, 5) + eye(f"{pid}-eye", 344, -346, 26, iris="#3a2418", lid=c["fill"])
            + art2._brow(pid, 344, -386, 40, ln, 7) + f'<ellipse cx="300" cy="-262" rx="16" ry="9" fill="#ff8fb1" opacity=".5"/></g>')
    sh = '<ellipse cx="-30" cy="4" rx="420" ry="18" fill="#000" opacity=".12"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}{body}{ff}{neck}</g></g>'


# ================================================================== Arctic fox (side view facing right, feet at 0, about 330 tall, 560 wide)
FOX_EAR = "M-34 0 C-40 -40 -24 -80 0 -92 C24 -80 38 -40 32 0Z"           # a short, round ear (Columbus Zoo / Nat Geo Kids pictures: small ears)


def _afox_ear(pid, name, x, y, c, far=False, rot=-10):
    col = c["far"] if far else c["fill"]
    return (f'<g id="{pid}-{name}"><g transform="translate({x} {y}) rotate({rot})">{_ol(f"<path d=\"{FOX_EAR}\"/>", c["line"], 7)}<path d="{FOX_EAR}" fill="{col}"/>'
            f'<path d="M-18 -8 C-22 -36 -12 -62 0 -72 C12 -62 20 -36 16 -8Z" fill="{c["ear"]}"/></g></g>')


def arctic_fox(pid, c=AFOX):
    """An Arctic fox, side view facing right, feet at y = 0. Short round ears, a big bushy tail, furry feet (Nat Geo Kids: "Their feet also have
    a layer of thick fur, like built-in snow boots"). Parts: -neck (head), -jaw, -eye, -brow, -smile / -frown, -tail, -ear, -ear2, -fl -bl -fl2 -bl2."""
    ln = c["line"]

    def leg(x, far, name):
        col = c["far"] if far else c["fill"]
        sh = f'<rect x="{x - 17}" y="-120" width="34" height="116" rx="15"/><ellipse cx="{x + 6}" cy="-8" rx="30" ry="16"/>'
        return (f'<g id="{pid}-{name}">{_ol(sh, ln, 6)}<rect x="{x - 17}" y="-120" width="34" height="116" rx="15" fill="{col}"/>'
                f'<ellipse cx="{x + 6}" cy="-8" rx="30" ry="16" fill="{c["fur"] if not far else c["far"]}"/>'
                f'<path d="M{x - 16} 2 l-6 8 M{x} 4 l0 9 M{x + 16} 4 l4 8 M{x + 28} 0 l7 7" stroke="{c["fur"] if not far else c["far"]}" stroke-width="7" stroke-linecap="round"/></g>')
    far_legs = leg(-110, True, "bl2") + leg(60, True, "fl2"); near_legs = leg(-84, False, "bl") + leg(86, False, "fl")
    body_sh = '<ellipse cx="-14" cy="-158" rx="136" ry="76"/>'
    body = _ol(body_sh, ln, 8) + f'<ellipse cx="-14" cy="-158" rx="136" ry="76" fill="{c["fill"]}"/><path d="M-136 -122 C-60 -88 40 -86 118 -118 C60 -98 -60 -98 -136 -122Z" fill="{c["shade"]}"/>'
    tail_d = "M-130 -190 C-230 -240 -330 -210 -350 -130 C-362 -70 -320 -40 -280 -60 C-250 -110 -200 -150 -130 -140Z"
    tail = (f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["fill"]}"/>'
            f'<path d="M-300 -180 q30 -10 60 0 M-320 -130 q30 -14 60 -6" stroke="{c["shade"]}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    head_sh = ('<circle cx="158" cy="-226" r="64"/><path d="M188 -254 C236 -240 262 -218 268 -202 C262 -188 230 -182 192 -188Z"/>'
               '<path d="M104 -200 C94 -178 114 -158 144 -164Z"/>')
    neck = (f'<g id="{pid}-neck">' + _afox_ear(pid, "ear2", 178, -276, c, True, 16) + _afox_ear(pid, "ear", 128, -272, c, False, -18)
            + _ol(head_sh, ln, 8) + f'<circle cx="158" cy="-226" r="64" fill="{c["fill"]}"/>'
            f'<path d="M188 -254 C236 -240 262 -218 268 -202 C262 -188 230 -182 192 -188Z" fill="{c["fill"]}"/>'
            f'<path d="M104 -200 C94 -178 114 -158 144 -164Z" fill="{c["light"]}"/>'
            f'<ellipse cx="266" cy="-208" rx="13" ry="10" fill="{c["tip"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M218 -186 q20 14 40 2 q-4 20 -20 20 q-16 0 -20 -22Z" fill="#c9667d" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>'
            + art2._mouth(pid, 232, -188, 32, ln, 5) + eye(f"{pid}-eye", 184, -236, 20, iris="#7a4a1e", lashes=0, lid=c["fill"]) + art2._brow(pid, 184, -266, 32, ln, 6)
            + f'<ellipse cx="204" cy="-208" rx="11" ry="7" fill="#ff8fb1" opacity=".6"/></g>')
    sh = '<ellipse cx="-10" cy="4" rx="190" ry="14" fill="#000" opacity=".13"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}<g>{far_legs}</g>{body}{near_legs}{neck}</g></g>'


# ================================================================== props
def ice_hole(pid):
    """A round breathing hole in the ice (dark blue water, a snowy rim) and a ringed seal's head that comes up through it (-head: drawn at its
    'up' place; a tween of y 300 puts it under the water, y 0 brings it up), ripples (-rip, hidden). ADF&G: "Ringed seals use their claws to
    maintain breathing holes". Anchored at the hole's middle, about 420 wide."""
    ln = SEAL["line"]
    head = (f'<g id="{pid}-head"><path d="M-80 30 C-96 -60 -70 -150 0 -158 C70 -150 96 -60 80 30Z" fill="{SEAL["fill"]}" stroke="{ln}" stroke-width="10"/>'
            f'<ellipse cx="0" cy="-60" rx="54" ry="40" fill="{SEAL["light"]}"/>'
            f'<ellipse cx="0" cy="-82" rx="18" ry="13" fill="#2a2a30"/><path d="M-20 -46 q20 16 40 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            + _whiskers(30, -64, 3, ln, 70, 1) + _whiskers(-30, -64, 3, ln, 70, -1)
            + eye(f"{pid}-e1", -36, -112, 20, iris="#2a2a30", lid=SEAL["fill"]) + eye(f"{pid}-e2", 36, -112, 20, iris="#2a2a30", lid=SEAL["fill"])
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="8" fill="none" stroke="{SEAL["ring"]}" stroke-width="5"/>' for x, y in ((-50, -10), (46, 0), (-10, 16))) + '</g>')
    clip = f'<clipPath id="{pid}cl"><rect x="-260" y="-700" width="520" height="700"/><ellipse cx="0" cy="0" rx="170" ry="52"/></clipPath>'
    rip = f'<g id="{pid}-rip" opacity="0"><ellipse cx="0" cy="0" rx="200" ry="62" fill="none" stroke="#bfe6ff" stroke-width="8"/><ellipse cx="0" cy="0" rx="236" ry="76" fill="none" stroke="#dff3ff" stroke-width="6"/></g>'
    return (f'<g id="{pid}">{clip}<ellipse cx="0" cy="6" rx="210" ry="70" fill="#dcefff"/><ellipse cx="0" cy="0" rx="170" ry="52" fill="{WATER_D}"/>'
            f'<ellipse cx="0" cy="8" rx="140" ry="34" fill="{WATER}" opacity=".6"/>{rip}<g clip-path="url(#{pid}cl)">{head}</g>'
            f'<path d="M-170 0 A170 52 0 0 0 170 0" stroke="{ICE}" stroke-width="16" fill="none"/></g>')


def flipper_claws(pid):
    """A picture board: a ringed seal half out of its breathing hole, its two front flippers on the ice rim, each with big dark claws (-claws);
    a tween of y on -fl scratches; scratch lines in the ice (-scr, hidden). ADF&G: "Ringed seals use their claws to maintain breathing holes".
    Anchored at the hole's middle, about 900 wide, 640 tall."""
    c, ln = SEAL, SEAL["line"]
    ice = f'<path d="M-460 -60 L460 -60 L460 200 L-460 200Z" fill="{ICE}" stroke="{ICE_LN}" stroke-width="10"/>'
    hole = f'<ellipse cx="0" cy="40" rx="300" ry="90" fill="{WATER_D}"/><ellipse cx="0" cy="54" rx="250" ry="60" fill="{WATER}" opacity=".6"/>'
    body = (f'<path d="M-170 70 C-190 -150 -150 -330 0 -340 C150 -330 190 -150 170 70Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="15" fill="none" stroke="{c["ring"]}" stroke-width="7"/>' for x, y in ((-80, -60), (70, -40), (-20, 0), (90, -140), (-100, -170)))
            + f'<ellipse cx="0" cy="-250" rx="66" ry="48" fill="{c["light"]}"/><ellipse cx="0" cy="-276" rx="22" ry="16" fill="#2a2a30"/>'
            + f'<path d="M-24 -232 q24 18 48 0" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + _whiskers(40, -256, 3, ln, 80, 1) + _whiskers(-40, -256, 3, ln, 80, -1)
            + eye(f"{pid}-e1", -50, -306, 24, iris="#2a2a30", lid=c["fill"]) + eye(f"{pid}-e2", 50, -306, 24, iris="#2a2a30", lid=c["fill"]))
    rim_front = f'<path d="M-300 40 A300 90 0 0 0 300 40" stroke="{ICE}" stroke-width="22" fill="none"/>'
    def flip(side):
        d = f'M{side * 120} -120 C{side * 240} -120 {side * 330} -60 {side * 340} 10 C{side * 300} 30 {side * 200} 20 {side * 130} -20Z'
        cl = "".join(f'<path d="M{side * x} {y} q{side * 14} 22 {side * 10} 52" stroke="#2a2a30" stroke-width="16" fill="none" stroke-linecap="round"/>' for x, y in ((250, -2), (282, 4), (312, 6), (338, 4), (360, -4)))
        return f'<path d="{d}" fill="{c["shade"]}" stroke="{ln}" stroke-width="10"/><g class="claw">{cl}</g>'
    fl = f'<g id="{pid}-fl">{flip(-1)}{flip(1)}</g>'
    claws = f'<g id="{pid}-claws"><circle cx="-310" cy="30" r="1" opacity="0"/></g>'
    scr = f'<g id="{pid}-scr" opacity="0">' + "".join(f'<path d="M{s * x} 80 l{s * 16} 50" stroke="{ICE_LN}" stroke-width="10" stroke-linecap="round"/>' for s in (-1, 1) for x in (260, 300, 340)) + '</g>'
    return f'<g id="{pid}">{ice}{hole}{scr}{body}{rim_front}{fl}{claws}</g>'


def tusk_climb(pid):
    """A walrus at the edge of an ice floe: its head and tusks (-w) are drawn at the TOP, head above the ice, the two tusks reaching down onto the
    ice's top surface; a tween of y 200 puts it down in the water first, y 0 pulls it up. WWF: tusks help them "haul themselves out of the water
    and onto sea ice". Anchored at the ice edge's top corner, about 1100 wide."""
    c, ln = WAL, WAL["line"]
    floe = f'<path d="M-20 0 L560 0 L560 330 L-20 330Z" fill="{ICE}" stroke="{ICE_LN}" stroke-width="12"/><path d="M-20 60 L560 60" stroke="#dcefff" stroke-width="10"/>'
    def tusk(x0, y0, x1, y1):
        return (f'<path d="M{x0 - 15} {y0} Q{(x0 + x1) / 2 - 10} {(y0 + y1) / 2 + 18} {x1} {y1} Q{(x0 + x1) / 2 + 18} {(y0 + y1) / 2 - 8} {x0 + 15} {y0 - 6}Z"'
                f' fill="{c["tusk"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>')
    w = (f'<g id="{pid}-w"><path d="M-540 460 C-560 160 -460 -60 -300 -110 C-190 -130 -110 -60 -80 60 L-70 460Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/>'
         f'<circle cx="-230" cy="-220" r="125" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/>'
         + tusk(-170, -120, 0, 10) + tusk(-118, -124, 56, 8)
         + f'<ellipse cx="-176" cy="-160" rx="60" ry="48" fill="{c["muz"]}" stroke="{ln}" stroke-width="8"/><ellipse cx="-118" cy="-166" rx="56" ry="46" fill="{c["muz"]}" stroke="{ln}" stroke-width="8"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["shade"]}"/>' for x in (-196, -172, -146, -120, -96) for y in (-174, -152))
         + f'<ellipse cx="-96" cy="-196" rx="11" ry="8" fill="{ln}"/>'
         + eye(f"{pid}-we", -236, -270, 26, iris="#3a2418", lid=c["fill"]) + '</g>')
    water = (f'<path d="M-680 200 Q-580 180 -480 200 T-280 200 T-20 200 L-20 470 L-680 470Z" fill="{WATER}" opacity=".95"/>'
             f'<path d="M-640 236 q40 -14 80 0 M-420 246 q40 -14 80 0" stroke="#bfe6ff" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}">{floe}{w}{water}</g>'

def walrus_face(pid):
    """A walrus face from the front, big: two round muzzle pads covered in long, stiff, pale whiskers (-wh: they pulse), two tusks, and close
    under it the sea floor with three clams (-clam). PBS: "Using their sensitive vibrissae (whiskers) to locate prey". Anchored at its middle,
    about 760 tall (head top -330, floor bottom 430)."""
    c, ln = WAL, WAL["line"]
    floor = (f'<path d="M-520 300 Q-260 280 0 300 T520 300 L520 430 L-520 430Z" fill="#e8d6a8" stroke="#b89a5e" stroke-width="10"/>'
             f'<g id="{pid}-clam">' + "".join(f'<g transform="translate({x} 330)"><path d="M-60 0 Q0 -74 60 0Z" fill="#f2efe6" stroke="#8a7a62" stroke-width="9"/>'
                                               f'<path d="M-34 -10 L-14 -44 M0 -14 L0 -54 M34 -10 L14 -44" stroke="#c9bda6" stroke-width="7"/></g>' for x in (-360, 360)) + '</g>')
    tusk = lambda x: f'<path d="M{x - 18} 70 C{x - 20} 150 {x - 8} 230 {x + 4} 290 C{x + 18} 230 {x + 20} 150 {x + 18} 70Z" fill="{c["tusk"]}" stroke="{ln}" stroke-width="8"/>'
    head = (f'<circle cx="0" cy="-110" r="220" fill="{c["fill"]}" stroke="{ln}" stroke-width="14"/>{tusk(-80)}{tusk(80)}'
            f'<ellipse cx="-90" cy="40" rx="112" ry="90" fill="{c["muz"]}" stroke="{ln}" stroke-width="10"/><ellipse cx="90" cy="40" rx="112" ry="90" fill="{c["muz"]}" stroke="{ln}" stroke-width="10"/>'
            f'<ellipse cx="-36" cy="-56" rx="16" ry="11" fill="{ln}"/><ellipse cx="36" cy="-56" rx="16" ry="11" fill="{ln}"/>'
            + eye(f"{pid}-e1", -96, -170, 30, iris="#3a2418", lid=c["fill"]) + eye(f"{pid}-e2", 96, -170, 30, iris="#3a2418", lid=c["fill"]))
    bristle = lambda x, y, dx: (f'<path d="M{x} {y} l{dx} 70" stroke="{ln}" stroke-width="14" stroke-linecap="round"/>'
                                f'<path d="M{x} {y} l{dx} 70" stroke="#fffbea" stroke-width="8" stroke-linecap="round"/>')
    wh = (f'<g id="{pid}-wh">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c["shade"]}"/>' for x in (-170, -135, -100, -65, -30, 30, 65, 100, 135, 170) for y in (10, 46))
          + "".join(bristle(x, 80, round(x / 9)) for x in (-180, -145, -110, -40, 40, 110, 145, 180)) + '</g>')
    return f'<g id="{pid}">{floor}{head}{wh}</g>'


def world_poles(pid):
    """The round world: a white cap at the top (the Arctic, with Poppy's face, -top) and a white cap at the bottom (the far south, with a little
    penguin, -bot), and a long dashed arrow between them along the side (-far, hidden): far, far apart. Nat Geo: "One of the most common mistakes
    is that penguins live in the Arctic." Aurora Expeditions: "Penguins live in Antarctica, not the Arctic." Anchored at the middle, radius 300."""
    land = ('<path d="M-200 -80 q50 -60 120 -40 q40 40 90 14 q60 -14 70 50 q-40 50 -120 40 q-80 26 -160 -64Z" fill="#7cc96a"/>'
            '<path d="M60 70 q70 -26 120 14 q14 66 -54 90 q-66 -14 -66 -104Z" fill="#7cc96a"/><path d="M-170 60 q40 -10 60 20 q-10 50 -50 40Z" fill="#7cc96a"/>')
    cap_top = '<path d="M-200 -222 A300 300 0 0 1 200 -222 Q0 -180 -200 -222Z" fill="#ffffff"/>'
    cap_bot = '<path d="M-200 222 A300 300 0 0 0 200 222 Q0 180 -200 222Z" fill="#ffffff"/>'
    bear_face = (f'<g id="{pid}-top"><g transform="translate(0 -360)"><circle cx="-56" cy="-60" r="30" fill="#fdfaf2" stroke="#6a5a4c" stroke-width="8"/>'
                 f'<circle cx="56" cy="-60" r="30" fill="#fdfaf2" stroke="#6a5a4c" stroke-width="8"/><circle cx="0" cy="0" r="86" fill="#fdfaf2" stroke="#6a5a4c" stroke-width="9"/>'
                 f'<ellipse cx="0" cy="30" rx="40" ry="30" fill="#ffffff" stroke="#e4dccd" stroke-width="5"/><ellipse cx="0" cy="18" rx="16" ry="11" fill="#2a2320"/>'
                 f'<circle cx="-32" cy="-16" r="11" fill="#1a1a2e"/><circle cx="32" cy="-16" r="11" fill="#1a1a2e"/><path d="M-14 46 q14 10 28 0" stroke="#6a5a4c" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')
    pen = (f'<g id="{pid}-bot"><g transform="translate(0 600) scale(.42)">{A14.penguin(pid + "-pg")}</g></g>')
    far = (f'<g id="{pid}-far" opacity="0"><path d="M360 -230 A430 430 0 0 1 360 230" stroke="{INK}" stroke-width="30" fill="none" stroke-dasharray="40 30" stroke-linecap="round"/>'
           f'<path d="M360 -230 A430 430 0 0 1 360 230" stroke="#ff8a3d" stroke-width="14" fill="none" stroke-dasharray="40 30" stroke-linecap="round"/>'
           f'<path d="M330 200 L366 268 L410 206Z" fill="#ff8a3d" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>')
    return (f'<g id="{pid}"><circle r="330" fill="#ffffff" opacity=".5"/><circle r="300" fill="#4aa8e8" stroke="{INK}" stroke-width="14"/>{land}{cap_top}{cap_bot}'
            f'<circle r="300" fill="none" stroke="{INK}" stroke-width="14"/>{bear_face}{pen}{far}</g>')


def no_penguin(pid):
    """An emperor penguin (zc_ep14's drawing) with a big red cross over its body, below its face (-x, hidden until its line). Feet at y 0, about 700 tall."""
    x = (f'<g id="{pid}-x" opacity="0"><path d="M-170 -400 L230 -40 M230 -400 L-170 -40" stroke="#fff" stroke-width="64" stroke-linecap="round"/>'
         f'<path d="M-170 -400 L230 -40 M230 -400 L-170 -40" stroke="#e63946" stroke-width="40" stroke-linecap="round"/></g>')
    return f'<g id="{pid}">{A14.penguin(pid + "-pg")}{x}</g>'


def snowflake(pid, col="#5fb0ff"):
    """A big snowflake (winter), centred, radius 110."""
    arms = "".join(f'<g transform="rotate({a})"><path d="M0 0 L0 -110 M0 -70 L-28 -96 M0 -70 L28 -96 M0 -36 L-22 -56 M0 -36 L22 -56" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
                   f'<path d="M0 0 L0 -110 M0 -70 L-28 -96 M0 -70 L28 -96 M0 -36 L-22 -56 M0 -36 L22 -56" stroke="{col}" stroke-width="12" stroke-linecap="round"/></g>' for a in range(0, 360, 60))
    return f'<g id="{pid}">{arms}</g>'


def sun_icon(pid):
    """A smiling summer sun, centred, radius about 130."""
    rays = "".join(f'<path d="M{math.cos(math.radians(a)) * 100:.0f} {math.sin(math.radians(a)) * 100:.0f} L{math.cos(math.radians(a)) * 140:.0f} {math.sin(math.radians(a)) * 140:.0f}" stroke="#ffb020" stroke-width="18" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return (f'<g id="{pid}">{rays}<circle r="84" fill="#ffd23f" stroke="{INK}" stroke-width="10"/><circle cx="-26" cy="-14" r="9" fill="{INK}"/><circle cx="26" cy="-14" r="9" fill="{INK}"/>'
            f'<path d="M-30 18 q30 26 60 0" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def fox_paw(pid):
    """Left: an Arctic fox's paw from the side, drawn big, its sole hidden in thick white fur (-fur, fluffy tufts underneath); middle: an equals sign;
    right: a red snow boot with a white fluffy cuff and sole (-boot). Nat Geo Kids: "Their feet also have a layer of thick fur, like built-in snow
    boots." Anchored at its middle, about 1100 wide, 520 tall."""
    ln = AFOX["line"]
    leg = f'<path d="M-70 -260 L-70 60 L70 60 L70 -260Z" fill="#fbfbf6" stroke="{ln}" stroke-width="12"/>'
    foot = f'<path d="M-90 40 C-110 120 -40 160 60 160 C160 160 200 120 190 70 C170 30 60 30 -90 40Z" fill="#fbfbf6" stroke="{ln}" stroke-width="12"/>'
    toes = "".join(f'<path d="M{x} 70 q10 40 0 80" stroke="#c9ced6" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (40, 90, 140))
    fur = (f'<g id="{pid}-fur">' + "".join(f'<ellipse cx="{x}" cy="{170 + (k % 2) * 8}" rx="34" ry="26" fill="#ffffff" stroke="#c9ced6" stroke-width="6"/>' for k, x in enumerate(range(-90, 200, 40)))
           + "".join(f'<path d="M{x} 186 l{d} 30" stroke="#c9ced6" stroke-width="6" stroke-linecap="round"/>' for x, d in ((-80, -10), (-20, 0), (40, 6), (100, 8), (160, 12))) + '</g>')
    paw = f'<g transform="translate(-360 0)">{leg}{foot}{toes}{fur}</g>'
    eq = f'<path d="M-60 -10 L60 -10 M-60 50 L60 50" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
    boot = (f'<g id="{pid}-boot" transform="translate(360 0)"><path d="M-90 -230 L-90 120 C-90 170 -60 180 0 180 L180 180 C220 180 230 120 180 100 L80 70 L80 -230Z" fill="#e2574c" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
            f'<rect x="-120" y="-280" width="230" height="80" rx="40" fill="#ffffff" stroke="#c9ced6" stroke-width="8"/>'
            f'<path d="M-100 170 L210 170" stroke="#ffffff" stroke-width="26" stroke-linecap="round"/><path d="M-50 -120 q60 -20 100 0" stroke="#ff9a8a" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{pid}">{paw}{eq}{boot}</g>'


def fox_curl(pid):
    """An Arctic fox asleep, curled up in a ball on the snow, its big bushy tail wrapped over its nose like a blanket (-tail: it pulses). Nat Geo
    Kids: "Their long, fluffy tails act like a blanket". Feet at y 0, about 620 wide."""
    c, ln = AFOX, AFOX["line"]
    body = f'<ellipse cx="0" cy="-130" rx="230" ry="130" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/><path d="M-200 -80 Q0 -30 200 -80" stroke="{c["shade"]}" stroke-width="12" fill="none"/>'
    head = (f'<circle cx="150" cy="-170" r="80" fill="{c["fill"]}" stroke="{ln}" stroke-width="10"/>'
            f'<path d="M110 -236 l-14 -50 l40 30Z M170 -246 l6 -50 l28 40Z" fill="{c["fill"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M140 -180 q16 10 32 0 M184 -186 q14 8 28 0" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    tail_d = "M-220 -150 C-300 -40 -100 30 120 -30 C220 -60 260 -120 230 -160 C180 -110 60 -80 -60 -90 C-150 -100 -200 -130 -220 -150Z"
    tail = f'<g id="{pid}-tail"><path d="{tail_d}" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/><path d="M-160 -80 q100 40 260 0" stroke="{c["shade"]}" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
    zz = '<path d="M250 -300 L290 -300 L250 -260 L290 -260" stroke="#5fb0ff" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    sh = '<ellipse cx="0" cy="4" rx="260" ry="18" fill="#000" opacity=".12"/>'
    return f'<g id="{pid}">{sh}{body}{head}{tail}{zz}</g>'


# ================================================================== rigs (what the engine may move)
art2.RIGS["seal"] = dict(build=lambda p: seal(p), neck="200 -120", tail="-262 -40", ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eye"], brows=["brow"])
art2.RIGS["walrus"] = dict(build=lambda p: walrus(p), neck="260 -240", tail="-380 -40", ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eye"], brows=["brow"])
for _k, _c in (("arcticfox", AFOX), ("arcticfox_summer", AFOX_S)):
    art2.RIGS[_k] = dict(build=(lambda c: (lambda p: arctic_fox(p, c)))(_c), neck="120 -200", tail="-140 -160", ear="128 -272",
                         legs={"fl": 86, "bl": -84, "fl2": 60, "bl2": -110}, hip=-120, jaw=("y", 6), eyes=["eye"], brows=["brow"])
kit.PT["seal"] = {"head": (270, -180), "eye": (268, -194), "body": (-20, -110), "top": (250, -270), "flipper": (150, -20), "tail": (-330, -40), "feet": (0, 0), "all": (0, -130)}
kit.BOX["seal"] = (-410, 400, -270)
kit.PT["walrus"] = {"head": (340, -300), "eye": (344, -346), "tusks": (390, -120), "body": (-40, -220), "top": (320, -420), "tail": (-480, -40), "feet": (0, 0), "all": (0, -220)}
kit.BOX["walrus"] = (-545, 470, -420)
for _k in ("arcticfox", "arcticfox_summer"):
    kit.PT[_k] = {"head": (180, -226), "eye": (184, -236), "ears": (160, -330), "body": (-14, -158), "top": (170, -370), "tail": (-280, -130), "legs": (0, -60), "feet": (0, 0), "all": (0, -190)}
    kit.BOX[_k] = (-360, 280, -370)
