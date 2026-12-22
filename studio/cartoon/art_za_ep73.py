"""Pictures for za_ep73 "Who Is Singing Under the Ice?" (Arctic week, Dec 22 2026). New props only: no character, place or older prop is drawn
differently (Poppy is art2 "bear" / "bear_belly", the snowy shore is art2 "arctic", the ice cut open from the side is art_zc_ep59's "underice",
the round hole's rim is art_zc_ep59's).

The beluga is drawn from what was read on Dec 22 2026 (quotes in episodes/za_ep73.py): adults white, the young grey; a rounded ("bulbous")
forehead called a melon; a blowhole on top of the head that breaks the surface when it breathes; a "smiling appearance" (Smithsonian Ocean).
No back fin is drawn: the pages read today do not agree ("There is no dorsal fin", Canadian Encyclopedia; "reduced to a low ridge", ADFG), so
the back is drawn smooth and the narration says nothing about it. Flippers, tail flukes, the eye, the short beak and the pink cheeks are
cartoon parts drawn from general knowledge of whales, not read today.

Props (props are drawn IN FRONT of the actors):
  belup(p, calf)    a beluga seen from the front, popping up through a round hole in the ice. Anchored at the middle of the hole (about 520
                    wide at scale 1). -up moves the whale (y 0 = up, y DEEP = under the water, clipped at the rim); -head turns and nods
                    (rotate round 0 0); -melon (the round forehead, scale it); -jaw (the open mouth, hidden); -smile; -rip (rings on the
                    water, hidden); -h (the breath: a puff above the blowhole, hidden); -bh the blowhole.
  beluga(p, calf, flip)   the whole beluga, side view, facing LEFT (flip: facing right), about 880 long; anchored at the middle of its body. -in (tilt it), -melon,
                    -flip (flipper), -jaw (open mouth, hidden).
  notes(p)          four music notes in a rising row (-n0..-n3), about 300 wide and 300 tall; anchored at the bottom middle.
  shadow(p)         a pale shape under the ice (a soft pale-blue blur, about 420 long); anchored at its middle.
  belu_thumb(p)     for the thumbnail: the beluga up in its hole, big, strong outlines, singing, with notes.
"""
import art
import art_zc_ep59 as A59

INKW = "#6d89a6"                                   # the beluga's outline (a soft blue-grey)
WHITE = {"fill": "#fbfdff", "shade": "#dfeaf4", "melon": "#ffffff"}
GREY = {"fill": "#b3c0ce", "shade": "#93a3b5", "melon": "#c3cfdb"}
DEEP = 460


def _front(p, c, lw=12):
    body = "M-150 110 C-176 -60 -156 -176 -116 -226 C-74 -276 74 -276 116 -226 C156 -176 176 -60 150 110Z"
    return (f'<path d="{body}" fill="{c["fill"]}" stroke="{INKW}" stroke-width="{lw}" stroke-linejoin="round"/>'
            f'<path d="M-146 96 C-120 30 -112 -20 -110 -60 C-60 -20 60 -20 110 -60 C112 -20 120 30 146 96Z" fill="{c["shade"]}" opacity=".7"/>'
            f'<g id="{p}-head">'
            f'<g id="{p}-melon"><ellipse cx="0" cy="-232" rx="92" ry="66" fill="{c["melon"]}" stroke="{INKW}" stroke-width="{lw - 2}"/>'
            f'<path d="M-52 -262 C-34 -282 10 -288 36 -276" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/></g>'
            f'<path id="{p}-bh" d="M-16 -296 q16 -12 32 0" stroke="{INKW}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M-84 -128 C-84 -78 84 -78 84 -128" fill="{c["fill"]}" stroke="{INKW}" stroke-width="{lw - 3}" stroke-linecap="round"/>'
            f'<g id="{p}-jaw" opacity="0"><ellipse cx="0" cy="-112" rx="36" ry="22" fill="#c9667d" stroke="{INKW}" stroke-width="7"/><ellipse cx="0" cy="-104" rx="20" ry="9" fill="#ff9db0"/></g>'
            f'<path id="{p}-smile" d="M-58 -124 Q0 -92 58 -124" stroke="{INKW}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}-eyeL"><circle cx="-104" cy="-172" r="17" fill="#22303f"/><circle cx="-109" cy="-178" r="6" fill="#fff"/></g>'
            f'<g id="{p}-eyeR"><circle cx="104" cy="-172" r="17" fill="#22303f"/><circle cx="99" cy="-178" r="6" fill="#fff"/></g>'
            '<ellipse cx="-118" cy="-132" rx="20" ry="12" fill="#ff9db0" opacity=".55"/><ellipse cx="118" cy="-132" rx="20" ry="12" fill="#ff9db0" opacity=".55"/>'
            '</g>')


def belup(p, calf=False, lw=12):
    c = GREY if calf else WHITE
    clip = f'<clipPath id="{p}cl"><rect x="-420" y="-900" width="840" height="900"/><ellipse cx="0" cy="0" rx="214" ry="64"/></clipPath>'
    rip = f'<g id="{p}-rip" opacity="0"><ellipse cx="0" cy="8" rx="150" ry="40" fill="none" stroke="#dff3ff" stroke-width="8"/><ellipse cx="0" cy="8" rx="192" ry="54" fill="none" stroke="#bfe6ff" stroke-width="7"/></g>'
    puff = (f'<g id="{p}-h" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#bcdcf2" stroke-width="6"/>' for x, y, r in ((0, -340, 22), (-30, -384, 30), (26, -396, 34), (0, -446, 28)))
            + '</g>')
    return (f'<g id="{p}">{A59._hole_back(p)}{rip}{clip}<g clip-path="url(#{p}cl)"><g id="{p}-up">{_front(p, c, lw)}</g></g>{A59._hole_front()}{puff}</g>')


def beluga(p, calf=False, flip=False, lw=10):
    c = GREY if calf else WHITE
    body = ("M-400 10 C-404 -70 -330 -130 -180 -140 C40 -150 230 -96 338 -30 C372 -66 420 -96 470 -92 C462 -50 448 -20 420 2 "
            "C448 26 462 60 468 98 C420 100 370 66 338 32 C230 84 60 112 -150 104 C-300 98 -396 80 -400 10Z")
    belly = "M-392 40 C-300 70 -150 84 0 76 C140 70 250 50 330 22 C230 84 60 112 -150 104 C-300 98 -384 84 -392 40Z"
    return (f'<g id="{p}"><g transform="scale({-1 if flip else 1} 1)"><g id="{p}-in">'
            f'<g id="{p}-melon"><ellipse cx="-310" cy="-96" rx="100" ry="78" fill="{c["melon"]}" stroke="{INKW}" stroke-width="{lw}"/></g>'
            f'<ellipse cx="-398" cy="16" rx="56" ry="36" fill="{c["fill"]}" stroke="{INKW}" stroke-width="{lw}"/>'
            f'<path d="{body}" fill="{c["fill"]}" stroke="{INKW}" stroke-width="{lw}" stroke-linejoin="round"/><path d="{belly}" fill="{c["shade"]}" opacity=".8"/>'
            f'<ellipse cx="-310" cy="-96" rx="92" ry="70" fill="{c["melon"]}"/>'
            f'<path d="M-362 -132 C-344 -152 -300 -158 -274 -146" stroke="#ffffff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".9"/>'
            f'<ellipse cx="-398" cy="16" rx="48" ry="29" fill="{c["fill"]}"/>'
            f'<g id="{p}-jaw" opacity="0"><ellipse cx="-420" cy="26" rx="20" ry="15" fill="#c9667d" stroke="{INKW}" stroke-width="6"/></g>'
            f'<path d="M-446 22 C-420 44 -380 48 -346 34" stroke="{INKW}" stroke-width="{lw - 2}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-286" cy="-8" r="16" fill="#22303f"/><circle cx="-291" cy="-14" r="6" fill="#fff"/>'
            '<ellipse cx="-262" cy="30" rx="24" ry="13" fill="#ff9db0" opacity=".55"/>'
            f'<path id="{p}-flip" d="M-196 70 C-190 120 -150 160 -96 168 C-104 130 -116 96 -130 74Z" fill="{c["fill"]}" stroke="{INKW}" stroke-width="{lw}" stroke-linejoin="round"/>'
            '</g></g></g>')


def _note(x, y, col, s=1.0, two=False):
    stem = f'<path d="M22 0 L22 -92" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
    head = f'<ellipse cx="0" cy="0" rx="26" ry="19" fill="{col}" transform="rotate(-20)"/>'
    flag = f'<path d="M22 -92 C52 -80 62 -56 50 -34" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    if two:
        flag = (f'<path d="M22 -92 L96 -108 L96 -20" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<ellipse cx="74" cy="-20" rx="26" ry="19" fill="{col}" transform="rotate(-20 74 -20)"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{head}{stem}{flag}</g>'


def notes(p):
    spec = ((-110, -30, "#ff8c2a", 1.0, False), (-20, -120, "#ff5f8f", 1.1, True), (70, -210, "#2f9be0", 1.0, False), (-60, -290, "#ffb300", 1.15, True))
    return f'<g id="{p}">' + "".join(f'<g id="{p}-n{k}">{_note(x, y, col, s, two)}</g>' for k, (x, y, col, s, two) in enumerate(spec)) + '</g>'


def shadow(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="0" rx="230" ry="46" fill="#8fc4e8" opacity=".35"/><ellipse cx="-20" cy="0" rx="180" ry="34" fill="#8fc4e8" opacity=".45"/>'
            '<ellipse cx="-60" cy="-2" rx="110" ry="24" fill="#8fc4e8" opacity=".55"/><path d="M190 0 L270 -34 L254 0 L270 34Z" fill="#8fc4e8" opacity=".4"/></g>')


def belu_thumb(p):
    c = WHITE
    sp = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.3:.0f}" fill="#ffffff" stroke="#7cc4ff" stroke-width="5"/>' for x, y, r in ((-250, -60, 14), (-290, -10, 10), (250, -50, 13), (296, -14, 9)))
    clip = f'<clipPath id="{p}cl"><rect x="-420" y="-900" width="840" height="900"/><ellipse cx="0" cy="0" rx="214" ry="64"/></clipPath>'
    f = _front(p, c, 15).replace(f'<g id="{p}-jaw" opacity="0">', f'<g id="{p}-jaw">').replace(f'<path id="{p}-smile"', f'<path opacity="0" id="{p}-smile"')
    return (f'<g id="{p}">{A59._hole_back(p)}{clip}<g clip-path="url(#{p}cl)"><g transform="translate(0 -20)">{f}</g></g>{A59._hole_front()}{sp}'
            f'<g transform="translate(330 -250) scale(1.25)">{_note(0, 0, "#ff8c2a", 1.0, True)}</g><g transform="translate(-340 -300) scale(1.15)">{_note(0, 0, "#ff5f8f")}</g></g>')
