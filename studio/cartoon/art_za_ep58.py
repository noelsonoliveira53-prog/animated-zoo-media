"""Pictures for za_ep58 "Who Lives in the Wiggly Sea Garden?" (Dec 15 2026). New props only: no character, place or older prop is drawn
differently (Tula is art2.turtle with art_za_ep12's parts, Milo is art.py's, the places are art_za_ep12/13/24's).

Props:
  clownfish(pid, s, flip)  a clown anemonefish, side view, facing right: bright orange with THREE white bands, each outlined in a fine black
                           line (the pages read Dec 15 2026: "bright orange with three white stripes", "three white bands outlined in very fine black
                           lines"), orange fins with black edges. Parts: <pid>-tail (wags), <pid>-fin. Its middle is at (0, -120) before scaling.
  garden(p)                the "wiggly sea garden": a big pink sea anemone, about 760 wide and 470 tall at s 1, anchored at its foot. Back tentacles
                           (#p-tb) and front tentacles (#p-tf) sway; the clownfish (#p-cf, inner #p-cfw for a wiggle, #p-cff its tail) sits between
                           the two layers, so it hides by going DOWN behind the front tentacles (a y tween on #p-cf) and peeks by coming up.
  blur(p)                  an orange blur seen through the moving waves from above (soft ellipses #p-0..#p-2), anchored at its middle.
  wobble(p)                bright wavy lines across the top of the water (#p-0..#p-3): the waves that wiggle the view from above.
  heart(p)                 a small pink heart (#p) for the warm ending.
"""
import art2
from art import INK, eye
from art2 import _ol
import art_za_ep12 as A12

OR, ORD = "#ff7a12", "#e2600a"


def clownfish(pid, s=.3, flip=False):
    body_d = "M-150 -120 C-110 -236 90 -246 164 -130 C100 -6 -110 -6 -150 -120Z"
    tail_d = "M-136 -120 L-246 -200 Q-218 -120 -246 -40Z"
    dors_d = "M-90 -204 Q-40 -286 10 -232 Q50 -280 90 -214Z"
    fin_d = "M-6 -112 Q-78 -70 -40 -36 Q14 -52 12 -100Z"
    tail = '<g id="%s-tail">%s<path d="%s" fill="%s"/><path d="M-246 -200 Q-218 -120 -246 -40" stroke="#111" stroke-width="8" fill="none"/></g>' % (pid, _ol('<path d="%s"/>' % tail_d, "#111", 9), tail_d, OR)
    dors = _ol('<path d="%s"/>' % dors_d, "#111", 9) + '<path d="%s" fill="%s"/>' % (dors_d, OR)
    body = _ol('<path d="%s"/>' % body_d, "#111", 10) + '<path d="%s" fill="%s"/>' % (body_d, OR)
    clip = '<clipPath id="%s-clip"><path d="%s"/></clipPath>' % (pid, body_d)
    bands = ""
    for x, w in ((54, 40), (-34, 46), (-124, 30)):        # head band behind the eye, the middle band, the band by the tail
        bands += ('<path d="M%d -260 Q%d -120 %d 20" stroke="#111" stroke-width="%d" fill="none"/>'
                  '<path d="M%d -260 Q%d -120 %d 20" stroke="#ffffff" stroke-width="%d" fill="none"/>' % (x, x - 26, x, w + 12, x, x - 26, x, w))
    bands = '<g clip-path="url(#%s-clip)">%s</g>' % (pid, bands)
    shine = '<path d="M-60 -200 Q10 -228 80 -196" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".4"/>'
    fin = '<g id="%s-fin">%s<path d="%s" fill="%s"/></g>' % (pid, _ol('<path d="%s"/>' % fin_d, "#111", 8), fin_d, OR)
    face = (art2.eye(pid + "-eye", 96, -146, 26, lid=OR) if hasattr(art2, "eye") else "")
    if not face:
        from art import eye
        face = eye(pid + "-eye", 96, -146, 26, lid=OR)
    face += '<path d="M124 -102 q14 12 30 0" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="116" cy="-118" rx="12" ry="7" fill="#ff9ab0" opacity=".7"/>'
    inner = '<g id="%s">%s%s%s%s%s%s%s%s</g>' % (pid, clip, tail, dors, body, bands, shine, fin, face)
    return '<g transform="scale(%s %s)">%s</g>' % (-s if flip else s, s, inner)


def _tents(xs, base, cols, tip, h0, k0):
    out = ""
    for k, x in enumerate(xs):
        h = h0 + ((k * 37) % 5) * 26
        lean = (x / 380.0) * 120 + (-24 if k % 2 else 24)
        tx, ty = round(x + lean), round(base - h)
        out += ('<path d="M%d %d C%d %d %d %d %d %d" stroke="%s" stroke-width="30" fill="none" stroke-linecap="round"/>'
                '<circle cx="%d" cy="%d" r="19" fill="%s"/>' % (x, base, x - 40 + (k % 3) * 30, base - h * .4, tx + 40 - (k % 2) * 80, base - h * .7, tx, ty, cols[(k + k0) % len(cols)], tx, ty, tip))
    return out


def garden(p):
    col = ('<path d="M-200 0 C-214 -60 -214 -110 -186 -150 L186 -150 C214 -110 214 -60 200 0Z" fill="#c9549a" stroke="#86306a" stroke-width="10"/>'
           '<path d="M-150 -40 Q0 -20 150 -40" stroke="#e07ab8" stroke-width="10" fill="none" opacity=".7"/>')
    back = _tents(range(-330, 350, 44), -140, ("#ff8fc8", "#ff74b6", "#ffa6d4"), "#ffd6ea", 210, 0)
    front = _tents(range(-300, 320, 50), -120, ("#ff6fb0", "#ff86c0"), "#ffe0f0", 150, 1)
    fish = '<g id="%s-cf"><g id="%s-cfw"><g transform="translate(0 -250)">%s</g></g></g>' % (p, p, clownfish(p + "-cff", .5))
    return '<g id="%s"><g id="%s-tb">%s</g>%s%s<g id="%s-tf">%s</g></g>' % (p, p, back, col, fish, p, front)


def blur(p):
    rings = "".join('<ellipse cx="0" cy="0" rx="%d" ry="%d" fill="%s" opacity="%s"/>' % (rx, ry, OR, o) for rx, ry, o in ((150, 80, ".18"), (110, 58, ".28"), (74, 40, ".45")))
    return '<g id="%s"><g id="%s-0">%s</g><ellipse id="%s-1" cx="-30" cy="6" rx="40" ry="20" fill="#ffffff" opacity=".45"/><ellipse id="%s-2" cx="44" cy="-6" rx="30" ry="14" fill="#ffb070" opacity=".6"/></g>' % (p, p, rings, p, p)


def wobble(p):
    return '<g id="%s">%s</g>' % (p, "".join('<path id="%s-%d" d="M%d %d q60 -26 120 0 t120 0 t120 0" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".85"/>'
                                             % (p, k, x, y) for k, (x, y) in enumerate(((-340, -30), (-80, 30), (-260, 80), (40, -60)))))


def heart(p):
    return '<g id="%s"><path d="M0 40 C-90 -20 -60 -90 0 -50 C60 -90 90 -20 0 40Z" fill="#ff6f9f" stroke="%s" stroke-width="8"/></g>' % (p, INK)
