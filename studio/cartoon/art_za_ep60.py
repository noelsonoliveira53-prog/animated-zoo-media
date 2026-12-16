"""Pictures for za_ep60 "Who Flashes Blue Through the Jungle?" (Jungle week, Dec 16 2026). New props only: no character, place or older prop
is drawn differently (Mango is art2 "monkey", the low branch art_za_ep54's "leafbranch", the jungle art2 "jungle", the path art_zc_ep07's
"jungle_path", the picnic art_za_ep26's "jungle_picnic", the evening art_za_ep22's "jungle_eve"; the red flower is art_gc_ep06.flower).

The blue morpho is drawn from what was read on Dec 16 2026 (quotes in episodes/za_ep60.py): the top of the wings bright, shining blue
(Florida Museum: "The iridescent blue dorsal (top) sides of their wings"), the underside "a dull brown color with many eyespots"
(Rainforest Alliance); a long mouthpart "as a drinking straw to sip the juice of rotting fruit" (Rainforest Alliance). The black wing edge
with white dots, the face and the colours of the eyespots are a cartoon of a morpho, not read today.

Props (props are drawn IN FRONT of the actors, in the order they are listed):
  morpho(p, closed)  the butterfly, about 620 wide with its wings open (seen from above, body upright on x 0, y -110..120) and about 300 wide
                  closed (seen from the side, facing LEFT, wings folded up over the body to y -330). Anchored at the middle of the body / where the
                  feet stand (y 0 of the closed view is the feet). Parts: -in (the whole butterfly: bob, tilt), -op (the open view) with -wl / -wr
                  (each side's wings: scaleX round x 0 to flap), -cl (the closed view: opacity 0 unless closed=True) with -fold (the folded wings:
                  a little quiver), -pr (the coiled mouthpart; -pr2 the straight one, opacity 0, for drinking), -feet.
  zip(p)          a blue zig-zag streak with sparkles (the flash as it flies by), about 900 wide, anchored at its middle; -0..-3 the sparkles.
  oldfruit(p)     a soft, very ripe orange fruit with brown spots and a split, a drop of juice, lying on its side; about 240 wide; anchored at
                  its bottom middle. -drop the juice drop.
  brownleaves(p)  three brown leaves on a twig (where the butterfly lands, closed, and is hard to pick out), about 600 wide, anchored at the
                  twig's middle.
  bf_thumb(p)     the thumbnail picture: one big open blue wing on a green leaf.
"""
import art_gc_ep06

INK = "#24324a"
BLUE, BLUE_L, BLUE_D = "#1f8cff", "#7fe0ff", "#1456b8"
EDGE = "#14243d"
BROWN, BROWN_L, BROWN_D = "#9a6a3c", "#c29262", "#6b4526"
EYE_Y, EYE_R = "#ffd25a", "#3a2416"
BODY = "#2a2a3a"


def _grad(p):
    return (f'<defs><linearGradient id="{p}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE_L}"/><stop offset=".45" stop-color="{BLUE}"/>'
            f'<stop offset="1" stop-color="{BLUE_D}"/></linearGradient>'
            f'<linearGradient id="{p}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN_L}"/><stop offset="1" stop-color="{BROWN}"/></linearGradient></defs>')


def _side(p):
    """the left side's wings, seen from above: forewing up and out, hindwing below; the body is on x 0"""
    fore = "M-6 -40 C-60 -150 -200 -230 -300 -210 C-330 -150 -320 -60 -250 -10 C-170 30 -70 10 -6 0Z"
    hind = "M-6 6 C-80 10 -230 40 -250 120 C-250 200 -170 240 -100 220 C-50 200 -14 120 -6 30Z"
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>' for x, y, r in
                   ((-276, -190, 9), (-300, -150, 8), (-300, -106, 8), (-282, -62, 7), (-236, 160, 8), (-210, 204, 7), (-160, 222, 7)))
    shine = '<path d="M-90 -60 C-140 -110 -200 -150 -250 -160" stroke="#d8f6ff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".7"/>'
    return (f'<path d="{fore}" fill="{EDGE}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="{hind}" fill="{EDGE}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-10 -36 C-60 -130 -180 -196 -262 -186 C-288 -136 -280 -70 -226 -30 C-160 10 -70 0 -10 -6Z" fill="url(#{p}g)"/>'
            f'<path d="M-10 12 C-80 18 -210 50 -222 116 C-222 172 -164 204 -108 190 C-60 172 -22 110 -10 36Z" fill="url(#{p}g)"/>'
            + shine + dots)


def _face(cx, cy, r):
    return (f'<circle cx="{cx - r * .36:.0f}" cy="{cy - r * .1:.0f}" r="{r * .26:.0f}" fill="#ffffff"/><circle cx="{cx + r * .36:.0f}" cy="{cy - r * .1:.0f}" r="{r * .26:.0f}" fill="#ffffff"/>'
            f'<circle cx="{cx - r * .32:.0f}" cy="{cy - r * .06:.0f}" r="{r * .13:.0f}" fill="#111"/><circle cx="{cx + r * .40:.0f}" cy="{cy - r * .06:.0f}" r="{r * .13:.0f}" fill="#111"/>'
            f'<path d="M{cx - r * .3:.0f} {cy + r * .36:.0f} Q{cx:.0f} {cy + r * .62:.0f} {cx + r * .3:.0f} {cy + r * .36:.0f}" stroke="#ffffff" stroke-width="{max(4, r * .1):.0f}" fill="none" stroke-linecap="round"/>')


def _open(p):
    body = (f'<ellipse cx="0" cy="30" rx="20" ry="96" fill="{BODY}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-86" r="40" fill="{BODY}" stroke="{INK}" stroke-width="6"/>' + _face(0, -86, 40)
            + f'<path d="M-12 -122 Q-40 -200 -88 -222 M12 -122 Q40 -200 88 -222" stroke="{BODY}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-88" cy="-222" r="12" fill="{BODY}"/><circle cx="88" cy="-222" r="12" fill="{BODY}"/>')
    return (f'<g id="{p}-op"><g id="{p}-wl"><g>{_side(p)}</g></g><g id="{p}-wr"><g transform="scale(-1 1)">{_side(p)}</g></g>{body}</g>')


def _eyespot(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{EYE_Y}" stroke="{BROWN_D}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r * .62:.0f}" fill="{EYE_R}"/>'
            f'<circle cx="{x - r * .2:.0f}" cy="{y - r * .22:.0f}" r="{r * .2:.0f}" fill="#ffffff"/>')


def _closed(p, shown):
    """seen from the side, facing left: the folded wings stand up over the body; the head on the left at (-120, -30)"""
    fold = ("M-60 -20 C-110 -140 -100 -300 0 -330 C110 -350 200 -250 190 -140 C230 -90 220 -10 150 -10 C80 -6 0 -10 -60 -20Z")
    veins = '<path d="M-40 -30 C-30 -150 0 -260 40 -310 M20 -26 C40 -120 90 -220 150 -250 M90 -20 C130 -80 170 -120 196 -130" stroke="#7a5230" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
    spots = _eyespot(10, -240, 34) + _eyespot(70, -140, 40) + _eyespot(150, -70, 28)
    fold_g = (f'<g id="{p}-fold"><path d="{fold}" fill="url(#{p}b)" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>{veins}{spots}'
              f'<path d="M-40 -60 C-60 -150 -50 -250 0 -300" stroke="#e0b88a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/></g>')
    body = (f'<ellipse cx="40" cy="-20" rx="120" ry="22" fill="{BODY}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-110" cy="-30" r="36" fill="{BODY}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-122" cy="-40" r="10" fill="#ffffff"/><circle cx="-124" cy="-38" r="5" fill="#111"/>'
            f'<path d="M-104 -60 Q-140 -150 -200 -170 M-96 -62 Q-110 -150 -150 -186" stroke="{BODY}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-200" cy="-170" r="10" fill="{BODY}"/><circle cx="-150" cy="-186" r="10" fill="{BODY}"/>')
    feet = (f'<g id="{p}-feet"><path d="M-30 -6 L-50 0 M20 -4 L10 0 M70 -6 L80 0" stroke="{BODY}" stroke-width="7" stroke-linecap="round"/></g>')
    pr = (f'<g id="{p}-pr"><path d="M-138 -12 C-150 6 -136 22 -122 14 C-110 6 -120 -6 -128 0" stroke="{BODY}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
          f'<g id="{p}-pr2" opacity="0"><path d="M-136 -10 C-160 10 -166 40 -160 76" stroke="{BODY}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}-cl" opacity="{1 if shown else 0}">{fold_g}{body}{pr}{feet}</g>'


def morpho(p, closed=False):
    op = _open(p)
    if closed: op = op.replace(f'<g id="{p}-op">', f'<g id="{p}-op" opacity="0">', 1)
    return f'<g id="{p}">{_grad(p)}<g id="{p}-in">{op}{_closed(p, closed)}</g></g>'


def morpho_c(p): return morpho(p, True)


def zip_(p):
    d = "M-450 40 L-300 -50 L-150 40 L0 -50 L150 40 L300 -50 L450 20"
    sp = "".join(f'<g id="{p}-{k}"><path d="M{x} {y - 30} L{x + 8} {y - 8} L{x + 30} {y} L{x + 8} {y + 8} L{x} {y + 30} L{x - 8} {y + 8} L{x - 30} {y} L{x - 8} {y - 8}Z" fill="#ffffff" stroke="{BLUE}" stroke-width="5"/></g>'
                 for k, (x, y) in enumerate(((-300, -100), (-60, 70), (160, -100), (380, 60))))
    return (f'<g id="{p}"><path d="{d}" stroke="{BLUE_L}" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'
            f'<path d="{d}" stroke="{BLUE}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{sp}</g>')


def oldfruit(p):
    return (f'<g id="{p}"><ellipse cx="0" cy="-4" rx="130" ry="18" fill="#000" opacity=".12"/>'
            f'<path d="M-110 -10 C-130 -80 -60 -130 10 -126 C90 -122 130 -70 118 -20 C110 4 -90 6 -110 -10Z" fill="#f2a23a" stroke="#8a5216" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-90 -30 C-70 -20 60 -16 104 -30 C110 -8 -80 0 -90 -30Z" fill="#d9822a" opacity=".7"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8a5a2c" opacity=".8"/>' for x, y, rx, ry in ((-60, -80, 18, 12), (20, -100, 14, 10), (60, -60, 22, 14), (-20, -50, 12, 9), (90, -90, 10, 8)))
            + f'<path d="M-10 -124 C0 -100 -4 -80 6 -60" stroke="#8a5216" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M-36 -110 C-50 -130 -24 -150 -6 -132" fill="#f8c060" stroke="#8a5216" stroke-width="6"/>'
            f'<path d="M108 -150 q-10 -28 10 -44" stroke="#6a4a26" stroke-width="9" fill="none" stroke-linecap="round" transform="translate(-110 20)"/>'
            f'<g id="{p}-drop"><path d="M40 -40 C56 -16 60 0 50 10 C40 18 26 12 28 -2 C30 -16 36 -26 40 -40Z" fill="#ffd060" stroke="#c08a20" stroke-width="5"/></g></g>')


def brownleaves(p):
    leaf = lambda x, y, r, c: (f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 C60 -70 160 -70 220 0 C160 70 60 70 0 0Z" fill="{c}" stroke="#5a3a1e" stroke-width="8"/>'
                               f'<path d="M6 0 L210 0" stroke="#6b4526" stroke-width="6"/></g>')
    return (f'<g id="{p}"><path d="M-320 0 C-160 -20 160 -10 320 10 C500 20 700 10 900 -10" stroke="#6a4a26" stroke-width="22" fill="none" stroke-linecap="round"/>'
            + leaf(-260, 0, 60, "#b07a46") + leaf(-40, -6, 70, "#a06a3a") + leaf(160, 6, 50, "#b98450") + '</g>')


def flower(p): return art_gc_ep06.flower(p, "#ff4d5e", "#c8283a")


def bf_thumb(p):
    return f'<g id="{p}">{morpho(p + "m")}</g>'
