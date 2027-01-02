"""zc_ep36 "Whose Nose Is This? Guess With Milo": new props only (no new character, place or rig; nothing existing is redrawn).
Tumble is art2's calf elephant ("tumble"), Sandy art's camel calf ("calf"), Poppy art2's "bear". The camel nose card is art.big_nose and the
polar bear muzzle card art_zc_ep27.nose, used as they are; the dune and snow bank that hide Sandy and Poppy are art_zc_ep12's.
  boulder    a big grey boulder that hides Tumble (drawn over the actors); (0, 0) the middle of its bottom, about 900 wide and 600 tall
  trunkpeek  the first clue: Tumble's own trunk (art2.elephant's trunk shape, colours and wrinkles), drawn 1.6 times bigger, coming out to the
             right from (0, 0) and curling up at the tip (no nostril dots: two dots on the tip read as a worm's eyes in stills r1); -cu curls
             (rotate about -40 0), -tip the light rim at the tip end (sniff)
  cnose      the second clue and its board card: the end of a camel's snout seen from the front, tapering up and back, with two long slit
             nostrils (-nl, -nr: scaleY .12 closes them) in a lighter rim (art.big_nose with its lip groove read as a smiling face in r1);
             about 560 wide and 640 tall, anchored at its middle
  sniff      three little curved air lines going IN to a nose (a sniff); (0, 0) where they end; -a -b -c each line
  smell      three soft wavy smell lines rising from (0, 0) (a smell in the air); -s0 -s1 -s2
  lipnose    a board card: a round "NOSE" picture (two nostrils) plus a round "LIP" picture (a smiling top lip), anchored at its middle
  eyecard    a round board card with a camel eye and its long lashes (art.big_eye inside a ring), anchored at its middle
"""
import art, art2
from art import INK

ELE = art2.ELE


def _ol(shapes, ln, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def boulder(pid, w=900, h=600):
    """A big grey boulder, (0, 0) the middle of its bottom."""
    a, b = w / 2, h
    d = (f"M{-a} 0 C{-a - 30:.0f} {-b * .45:.0f} {-a * .7:.0f} {-b * .92:.0f} {-a * .2:.0f} {-b:.0f} "
         f"C{a * .25:.0f} {-b * 1.05:.0f} {a * .8:.0f} {-b * .8:.0f} {a * .95:.0f} {-b * .4:.0f} C{a * 1.02:.0f} {-b * .15:.0f} {a} 0 {a * .96:.0f} 0Z")
    return (f'<g id="{pid}"><ellipse cx="0" cy="6" rx="{a + 20:.0f}" ry="30" fill="#000" opacity=".12"/>'
            f'<path d="{d}" fill="#a7a9b4" stroke="#55596a" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{-a * .6:.0f} {-b * .7:.0f} C{-a * .35:.0f} {-b * .9:.0f} {a * .05:.0f} {-b * .95:.0f} {a * .3:.0f} {-b * .88:.0f}" stroke="#d0d2da" stroke-width="30" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M{a * .2:.0f} {-b * .45:.0f} l{a * .16:.0f} {-b * .06:.0f} M{-a * .4:.0f} {-b * .3:.0f} l{a * .12:.0f} {b * .05:.0f} M{a * .55:.0f} {-b * .2:.0f} l{a * .1:.0f} {b * .04:.0f}" stroke="#7d8192" stroke-width="12" stroke-linecap="round"/></g>')


def trunkpeek(pid, c=ELE):
    """Tumble's trunk, big, out to the right from (0, 0), curling up at the tip (the calf's trunk drawn 1.6 times bigger)."""
    ln = c["line"]
    d = "M-40 0 C120 -6 250 10 300 -70 C336 -130 320 -210 268 -236"
    wr = "".join(f'<path d="M{x} {y} q{dx} {dy} {2 * dx} {-4}" stroke="{c["shade"]}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>'
                 for x, y, dx, dy in ((60, -40, 6, 34), (130, -34, 6, 36), (200, -30, 8, 34), (262, -64, 22, 22), (286, -130, 26, 6)))
    tip = (f'<g id="{pid}-tip"><path d="M236 -262 C252 -282 290 -270 296 -244" stroke="{c["light"]}" stroke-width="16" fill="none" stroke-linecap="round"/></g>')
    return (f'<g id="{pid}"><g id="{pid}-cu"><path d="{d}" stroke="{ln}" stroke-width="138" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{c["fill"]}" stroke-width="110" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30 30 C120 30 240 40 290 -20" stroke="{c["shade"]}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".55"/>{wr}{tip}</g></g>')


def sniff(pid, col="#ffffff", flip=False):
    """Three curved air lines going in to a nose that sits at (0, 0) on their right (flip=True: on their left, the air comes from the right)."""
    out = ""
    for k, (y, n) in enumerate(((-50, "a"), (0, "b"), (50, "c"))):
        dd = f"M-230 {y * 1.6:.0f} q60 {-20 if k != 1 else 0} 120 {-y * .3:.0f} q50 {-y * .2:.0f} 90 {-y * .9:.0f}"
        out += (f'<g id="{pid}-{n}"><path d="{dd}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".25"/>'
                f'<path d="{dd}" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{pid}">' + (f'<g transform="scale(-1 1)">{out}</g>' if flip else out) + '</g>'


def smell(pid, col="#ffd23f"):
    """Three soft wavy smell lines rising from (0, 0), about 160 wide and 220 tall."""
    out = "".join(f'<g id="{pid}-s{k}"><path d="M{x} 0 q24 -36 0 -72 q-24 -36 0 -72 q24 -36 0 -72" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".2"/>'
                  f'<path d="M{x} 0 q24 -36 0 -72 q-24 -36 0 -72 q24 -36 0 -72" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/></g>' for k, x in enumerate((-60, 0, 60)))
    return f'<g id="{pid}">{out}</g>'


def lipnose(pid, c=ELE):
    """Two round cards side by side, 340 apart: the left a nose (two nostrils on a grey trunk end), the right a top lip; (0, 0) between them."""
    ln = c["line"]
    def card(x, inner, nm):
        return (f'<g id="{pid}-{nm}"><circle cx="{x}" cy="0" r="150" fill="#ffffff" stroke="{INK}" stroke-width="12"/>{inner}</g>')
    nose = (f'<ellipse cx="-260" cy="0" rx="96" ry="70" fill="{c["fill"]}" stroke="{ln}" stroke-width="12"/>'
            f'<ellipse cx="-296" cy="4" rx="22" ry="17" fill="#3a2a30"/><ellipse cx="-224" cy="4" rx="22" ry="17" fill="#3a2a30"/>')
    lip = (f'<path d="M180 -10 C220 -60 300 -60 340 -10 C300 30 220 30 180 -10Z" fill="#e98fa4" stroke="#8a3a50" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M184 -10 C230 10 290 10 336 -10" stroke="#8a3a50" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return f'<g id="{pid}">{card(-260, nose, "n")}{card(260, lip, "l")}</g>'


def eyecard(pid):
    """A round card with the camel eye and long lashes (art.big_eye, shrunk to fit), radius 190."""
    return (f'<g id="{pid}"><circle cx="0" cy="0" r="190" fill="#fff6e0" stroke="{INK}" stroke-width="12"/>'
            f'<g transform="scale(.48)">{art.big_eye(pid + "e")}</g></g>')


def cnose(pid, c=art.CAMEL):
    """The end of a camel's snout, front view (see the docstring): a round muzzle, the snout going back above it, two slit nostrils, the split
    top lip as a small notch at the bottom."""
    ln = c["line"]
    back = f'<path d="M-170 -120 C-170 -260 -110 -330 0 -330 C110 -330 170 -260 170 -120Z" fill="{c["shade"]}" stroke="{ln}" stroke-width="14" stroke-linejoin="round"/>'
    fur = "".join(f'<path d="M{x} {y} q10 -26 24 -40" stroke="{c["hair"]}" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y in ((-70, -250), (-10, -270), (50, -250)))
    muz = f'<ellipse cx="0" cy="40" rx="280" ry="220" fill="{c["fill"]}" stroke="{ln}" stroke-width="14"/><ellipse cx="0" cy="-30" rx="170" ry="90" fill="{c["light"]}" opacity=".55"/>'
    def slit(x, rot, nm):
        return (f'<g transform="rotate({rot} {x} 10)"><g id="{pid}-{nm}"><ellipse cx="{x}" cy="10" rx="78" ry="34" fill="{c["light"]}" stroke="{c["shade"]}" stroke-width="8"/>'
                f'<ellipse cx="{x}" cy="10" rx="60" ry="15" fill="#4a2a14"/></g></g>')
    lip = f'<path d="M-40 262 L0 214 L40 262" stroke="{ln}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g id="{pid}">{back}{fur}{muz}{slit(-120, 30, "nl")}{slit(120, -30, "nr")}{lip}</g>'


def snowdome(pid, w=420, h=160):
    """A small round heap of snow, (0, 0) the middle of its bottom; no sides below the ground line (art_zc_ep12.snow_bank's 600 px skirt
    showed as a white box with outlined sides in the tall 9:16 view)."""
    d = f"M{-w / 2} 10 C{-w * .42:.0f} {-h:.0f} {w * .42:.0f} {-h:.0f} {w / 2} 10Z"
    return (f'<g id="{pid}"><ellipse cx="0" cy="10" rx="{w / 2 + 10:.0f}" ry="18" fill="#000" opacity=".06"/>'
            f'<path d="{d}" fill="#ffffff"/><path d="M{-w / 2} 10 C{-w * .42:.0f} {-h:.0f} {w * .42:.0f} {-h:.0f} {w / 2} 10" fill="none" stroke="#b9d3ea" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{-w * .22:.0f} {-h * .45:.0f} q{w * .12:.0f} -{h * .18:.0f} {w * .24:.0f} -{h * .06:.0f}" stroke="#dbeaf7" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
