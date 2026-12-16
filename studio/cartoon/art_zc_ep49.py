"""Pictures for zc_ep49 "How Does a Tree Frog Stick to Leaves?" (Jungle week, Dec 16 2026). New kinds, one new place and new props only: no
character, place or older prop is drawn differently (the frog is art_zc_ep08's "frog" drawing as it is; Mango is art2's monkey; "understory" is
art_zc_ep08's, "mangotree" art_za_ep32's, "canopy" art2's, "canopy_eve" art_zc_ep06's, used as they are).

Fern the tree frog (kinds; (0, 0) is where her toes hold on):
  "fern"            art_zc_ep08.frog sitting, as drawn (feet on y = 0), plus -shut (two closed eyelids over her eyes, hidden: fade it in to
                    close her eyes, out to open them; the engine's blinks are under it).
  "fern_sleep"      the same with -shut shown (asleep, eyes closed).
  "fern_hang"       upside down under a leaf or a branch: her toes hold on at (0, 0), her body hangs BELOW it (to y = +225). -shut hidden.
  "fern_hang_sleep" the same, asleep (-shut shown).
  "fern_climb"      climbing straight up a trunk: the frog seen from behind-ish, i.e. the same drawing, her toes reaching up (four little reaching
                    arms drawn on top of her sides, -reach moves them). Feet on y = 0.
Props:
  toeboard(p)   board drawing: one frog foot, very big, pressed on a leaf: four toes, a round sticky pad at the tip of each (-pads, -pad0..3),
                and the thin wet layer on them (-wet: a pale blue shine and little drops, hidden: fade it in). About 1000 wide, anchored at its middle.
  tongue(p)     a long pink tongue with a round tip, pointing RIGHT from (0, 0) (the mouth); about 300 long. Grow it with scaleX from 0
                (transformOrigin "0% 50%").
  moth(p)       a small soft brown moth, about 130 wide, its middle at (0, 0); -wl -wr (wings: flap with scaleY).
  drop(p)       art_zc_ep08.drop (a raindrop), as drawn.
  fernthumb(p)  thumbnail: one big leaf seen from the side with Fern hanging under it by her round toes, the toe pads glowing. About 900 wide.
Place:
  "canopy_night" the treetops at night: canopy's branch (y = 430) and leaves in night colours, a dark blue sky with a moon and stars.
"""
import art, art2, kit
import art_zc_ep08 as F, art_zc_ep06            # the frog drawing and its colours; canopy_eve (read only)

FROG = F.FROG
_ol = art2._ol


def _shut(pid, shown):
    """Two closed eyelids over the frog's eyes (art_zc_ep08.frog: eyes at (-54, -178) and (54, -178), r 30)."""
    lid = lambda x: (f'<circle cx="{x}" cy="-178" r="33" fill="{FROG["skin"]}" stroke="{FROG["line"]}" stroke-width="5"/>'
                     f'<path d="M{x - 22} -172 Q{x} -156 {x + 22} -172" stroke="{FROG["line"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}-shut" opacity="{1 if shown else 0}">{lid(-54)}{lid(54)}</g>'


def _fern(pid, shut=False):
    body = F.frog(pid)          # '<g id=pid>...</g>': put the lids inside it, on top
    return body[:-4] + _shut(pid, shut) + '</g>'


def fern(pid): return _fern(pid)
def fern_sleep(pid): return _fern(pid, True)


def fern_hang(pid, shut=False):
    """Upside down: the toes at (0, 0), the body below. The whole frog turns about her feet."""
    g = _fern(pid, shut).replace(f'id="{pid}-smile"', "id=TMPSMILE").replace(f'id="{pid}-frown" opacity="0"', f'id="{pid}-smile"').replace("id=TMPSMILE", f'id="{pid}-frown" opacity="0"')
    return f'<g id="{pid}-hang" transform="rotate(180)">{g}</g>'      # turned over, the frown line reads as a smile: it carries the -smile id


def fern_climb(pid):
    """Climbing up: the frog as drawn with two arms reaching up over her head, the round toe pads at their tips (-reach, -armL, -armR)."""
    c = FROG; ln = c["line"]
    arm = lambda s: (f'<g id="{pid}-arm{"LR"[s > 0]}"><path d="M{s * 70} -120 C{s * 120} -190 {s * 120} -250 {s * 100} -300" stroke="{ln}" stroke-width="40" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{s * 70} -120 C{s * 120} -190 {s * 120} -250 {s * 100} -300" stroke="{c["dark"]}" stroke-width="26" fill="none" stroke-linecap="round"/>'
                     + "".join(f'<circle cx="{s * 100 + dx}" cy="{-306 + dy}" r="12" fill="{c["toe"]}" stroke="{ln}" stroke-width="4"/>' for dx, dy in ((-18, -8), (0, -18), (18, -8)))
                     + '</g>')
    return _fern(pid)[:-4] + f'<g id="{pid}-reach">{arm(-1)}{arm(1)}</g></g>'


_R = dict(art2.RIGS["frog"])
art2.RIGS.update({
    "fern": dict(_R, build=fern), "fern_sleep": dict(_R, build=fern_sleep),
    "fern_hang": dict(_R, build=lambda p: fern_hang(p)), "fern_hang_sleep": dict(_R, build=lambda p: fern_hang(p, True)),
    "fern_climb": dict(_R, build=fern_climb),
})
_up = kit.PT["frog"]
_down = {k: (-x, -y) for k, (x, y) in _up.items()}
kit.PT.update({"fern": _up, "fern_sleep": _up, "fern_climb": {**_up, "top": (0, -330)}, "fern_hang": _down, "fern_hang_sleep": _down})
kit.BOX.update({"fern": (-140, 140, -225), "fern_sleep": (-140, 140, -225), "fern_climb": (-140, 140, -330),
                "fern_hang": (-140, 140, -225), "fern_hang_sleep": (-140, 140, -225)})     # hanging: WV is not used on her (cameras written by hand)


# ================================================================== props
def toeboard(pid):
    """One frog foot, very big, pressed on a leaf: four toes, a round sticky pad at the tip of each, and the thin wet layer (-wet, hidden)."""
    c = FROG; ln = c["line"]
    import math
    leaf = ('<path d="M-560 260 C-380 40 380 -10 600 200 C380 360 -340 420 -560 260Z" fill="#6fd06a" stroke="#2a6a3c" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M-520 258 C-200 200 240 196 560 208" stroke="#2a6a3c" stroke-width="9" fill="none"/>')
    toes, pads, wet = "", "", ""
    for k, a in enumerate((-48, -16, 16, 48)):
        r = math.radians(a - 90); x, y = round(330 * math.cos(r)), round(140 + 330 * math.sin(r))
        d = f"M0 140 L{x} {y}"
        toes += f'<path d="{d}" stroke="{ln}" stroke-width="96" stroke-linecap="round"/><path d="{d}" stroke="{c["dark"]}" stroke-width="76" stroke-linecap="round"/>'
        pads += (f'<g id="{pid}-pad{k}"><circle cx="{x}" cy="{y}" r="74" fill="{c["toe"]}" stroke="{ln}" stroke-width="9"/>'
                 f'<circle cx="{x - 22}" cy="{y - 24}" r="18" fill="#fff" opacity=".55"/></g>')
        wet += (f'<circle cx="{x}" cy="{y}" r="80" fill="#bfe6fb" opacity=".45"/>'
                f'<circle cx="{x + 30}" cy="{y + 22}" r="11" fill="#e8f7ff" stroke="#58b9e8" stroke-width="4"/><circle cx="{x - 34}" cy="{y + 30}" r="8" fill="#e8f7ff" stroke="#58b9e8" stroke-width="4"/>'
                f'<path d="M{x - 44} {y - 6} q20 -30 52 -36" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>')
    palm = (f'<ellipse cx="0" cy="190" rx="170" ry="120" fill="{c["dark"]}" stroke="{ln}" stroke-width="10"/>'
            f'<ellipse cx="-40" cy="160" rx="60" ry="26" fill="#fff" opacity=".18"/>')
    return f'<g id="{pid}">{leaf}{toes}{palm}<g id="{pid}-pads">{pads}</g><g id="{pid}-wet" opacity="0">{wet}</g></g>'


def tongue(pid):
    return (f'<g id="{pid}"><g id="{pid}-t"><path d="M0 0 C80 -14 200 -10 280 -4" stroke="#8a2f3f" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 0 C80 -14 200 -10 280 -4" stroke="#ff7a9a" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<circle cx="290" cy="-4" r="24" fill="#ff7a9a" stroke="#8a2f3f" stroke-width="6"/></g></g>')


def moth(pid):
    wing = lambda s, w: (f'<g id="{pid}-w{w}"><path d="M0 0 C{s * 30} -70 {s * 80} -66 {s * 70} -10 C{s * 66} 30 {s * 30} 40 0 10Z" fill="#c9a77c" stroke="#5a4126" stroke-width="5" stroke-linejoin="round"/>'
                         f'<circle cx="{s * 44}" cy="-20" r="10" fill="#8a6a46"/></g>')
    return (f'<g id="{pid}">{wing(-1, "l")}{wing(1, "r")}<ellipse cx="0" cy="4" rx="12" ry="30" fill="#8a6a46" stroke="#5a4126" stroke-width="5"/>'
            f'<path d="M-4 -24 q-10 -24 -22 -30 M4 -24 q10 -24 22 -30" stroke="#5a4126" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def drop(pid): return F.drop(pid)


def fernthumb(pid):
    """The thumbnail: one big leaf from the side, Fern hanging under it by her round toes."""
    leaf = ('<path d="M-460 -20 C-300 -150 320 -170 470 -40 C320 60 -300 70 -460 -20Z" fill="#6fd06a" stroke="#2a6a3c" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M-430 -24 C-150 -60 200 -70 450 -42" stroke="#2a6a3c" stroke-width="9" fill="none"/>'
            '<path d="M470 -40 C540 -60 600 -120 640 -220" stroke="#3a7a3a" stroke-width="20" fill="none" stroke-linecap="round"/>')
    glow = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fff6a0" opacity=".55"/>' for x, y in ((-112, 28), (-40, 24), (40, 24), (112, 28)))
    return f'<g id="{pid}"><g transform="translate(0 20)">{glow}</g>{leaf}<g transform="translate(0 -10) scale(1.6)">{fern_hang(pid + "f")}</g></g>'


# ================================================================== place
def bg_canopy_night(p):
    """The treetops at night: canopy's branch and leaves in night colours, a dark sky, a moon and stars."""
    far, mid, near = art2.bg_canopy(p)
    sky = (f'<rect x="-500" y="-1900" width="2920" height="4000" fill="#1f2a5c"/>'
           f'<rect x="-500" y="500" width="2920" height="1600" fill="#2b3a72"/>'
           f'<circle cx="1560" cy="170" r="110" fill="#fff6c8" opacity=".25"/><circle cx="1560" cy="170" r="70" fill="#fff6c8"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in
                     ((160, 90, 4), (420, 220, 3), (700, 60, 5), (980, 180, 3), (1200, 40, 4), (1820, 320, 3), (1340, 280, 3), (560, 340, 3), (1900, 80, 4), (60, 300, 3)))
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2a4a5a"/>' for x, y, rx, ry in ((200, 1000, 420, 200), (980, 1060, 460, 210), (1760, 1010, 420, 200))))
    sw = {"#3f9e5c": "#24604a", "#4fb56c": "#2c6e52", "#2f8a4c": "#1f5440", "#57c078": "#33795a", "#8a6238": "#5e4636", "#735029": "#4a3628"}
    for a, b in sw.items(): mid = mid.replace(a, b); near = near.replace(a, b)
    return sky, mid, near


art.BG.update({"canopy_night": bg_canopy_night})
art.PLACE.update({"canopy_night": "the treetops at night"})
