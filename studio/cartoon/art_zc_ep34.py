"""Pictures for zc_ep34 "Why Do Elephants Take Mud Baths?" (Savanna week, Dec 7 2026). New props only: no character, rig or place is drawn
differently (Tumble is art2's "tumble" / "tumble_mud", Mama art2's "elephant" / "elephant_mud", the mud hole is art3's "mudhole", the savanna art2's;
the splash, mud spot, hot sun and mud front are art3's props, the sand puffs art_za_ep33's, the cookie art_za_ep20's, the jam jar art_zc_ep33's).

Props (drawn IN FRONT of the actors; every one anchored at its middle unless said):
  skin(p)        the board picture of elephant skin up close: a round lens card (radius 260), grey-blue, criss-crossed by deep wrinkles and little
                 cracks; #<p>-wet is the wet mud and water that sits in the wrinkles (hidden until shown: opacity 0).
  smooth(p)      a round card (radius 200) of smooth pink skin (the "smooth" picture next to the wrinkly one).
  sunscreen(p)   a sunscreen bottle (orange, a little sun on it): what mud works like. Anchored at its middle.
  mudbowl(p)     a wooden bowl full of shiny brown mud (the "mud" answer picture). Anchored at its middle.
  bugs(p)        three little flying bugs (#<p>-a, #<p>-b, #<p>-c, each its own group so it can fly off; wings #<p>-a-w ...), about 300 wide.
                 No faces: they are bugs, not friends, and nobody is bitten on screen.
  fly(p)         one little fly, bigger, for the board (wings #<p>-w).
  shield(p)      the "mud coat" sign: a brown mud splat shaped like a coat of armour with a check-shine, for the recap. Anchored at its middle.
"""
import art, art2, art3
from art import INK

ELE = art2.ELE
MUD = art2.MUD


def _lens(r, fill, inner="", p="L"):
    return (f'<circle r="{r + 18}" fill="#fff" stroke="{INK}" stroke-width="12"/><clipPath id="{p}-lc"><circle r="{r}"/></clipPath>'
            f'<circle r="{r}" fill="{fill}"/>{inner}<circle r="{r}" fill="none" stroke="{INK}" stroke-width="8"/>')


def skin(p):
    r = 260
    deep = ["M-300 -150 C-160 -120 -40 -180 90 -140 S260 -120 300 -150", "M-300 -10 C-170 20 -60 -40 80 0 S240 30 300 -10",
            "M-300 130 C-180 160 -60 100 70 140 S250 170 300 130"]
    small = ["M-170 -150 l-30 140", "M-20 -150 l20 150", "M140 -136 l-24 140", "M-110 0 l24 136", "M60 2 l-20 138", "M200 14 l18 120",
             "M-220 140 l20 110", "M0 140 l-16 110", "M170 150 l14 100", "M-60 -160 l-20 -100", "M110 -150 l16 -100"]
    crack = lambda d, w: f'<path d="{d}" stroke="{ELE["line"]}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    wet = (f'<g id="{p}-wet" opacity="0">' + "".join(f'<path d="{d}" stroke="{MUD[0]}" stroke-width="30" fill="none" stroke-linecap="round" opacity=".95"/>' for d in deep)
           + "".join(f'<path d="{d}" stroke="{MUD[0]}" stroke-width="18" fill="none" stroke-linecap="round"/>' for d in small)
           + "".join(f'<path d="{d}" stroke="#7fd0f5" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>' for d in deep)
           + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#bfe9ff" stroke="#3f9fd0" stroke-width="4"/>' for x, y in ((-140, -142), (40, -6), (180, 146), (-200, 138)))
           + '</g>')
    inner = (f'<g clip-path="url(#{p}-lc)"><circle r="{r}" fill="{ELE["fill"]}"/><ellipse cx="-80" cy="-180" rx="140" ry="40" fill="{ELE["light"]}" opacity=".5"/>'
             + "".join(crack(d, 16) for d in deep) + "".join(crack(d, 8) for d in small) + wet + '</g>')
    return f'<g id="{p}">{_lens(r, ELE["fill"], inner, p)}</g>'


def smooth(p):
    r = 200
    inner = f'<ellipse cx="-50" cy="-80" rx="90" ry="34" fill="#fff" opacity=".45"/>'
    return f'<g id="{p}">{_lens(r, "#f8c9b0", inner, p)}</g>'


def sunscreen(p):
    sun = "".join(f'<path d="M0 -58 v-18" stroke="#ff9f1a" stroke-width="9" stroke-linecap="round" transform="translate(0 -20) rotate({a})"/>' for a in range(0, 360, 45))
    return (f'<g id="{p}"><rect x="-44" y="-250" width="88" height="70" rx="14" fill="#fff" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M-120 -180 Q-130 -190 -110 -192 H110 Q130 -190 120 -180 L132 190 Q134 214 108 214 H-108 Q-134 214 -132 190Z" fill="#ffb347" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
            f'<rect x="-92" y="-110" width="184" height="190" rx="24" fill="#fff6dc" stroke="{INK}" stroke-width="7"/>{sun}'
            f'<circle cx="0" cy="-20" r="42" fill="#ffd23f" stroke="#ff9f1a" stroke-width="7"/>'
            f'<path d="M-80 -150 Q-86 60 -76 170" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".45"/></g>')


def mudbowl(p):
    return (f'<g id="{p}"><path d="M-230 -30 Q-220 170 0 180 Q220 170 230 -30Z" fill="#c98a4a" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M-200 60 Q0 100 200 60" stroke="#a96a30" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-30" rx="232" ry="56" fill="{MUD[1]}" stroke="{INK}" stroke-width="11"/>'
            f'<path d="M-190 -40 q40 -70 90 -40 q40 -60 100 -10 q50 -50 90 0 q30 0 80 20 Q0 10 -190 -40Z" fill="{MUD[0]}"/>'
            f'<ellipse cx="-70" cy="-50" rx="50" ry="12" fill="{MUD[2]}" opacity=".85"/><ellipse cx="80" cy="-36" rx="30" ry="8" fill="{MUD[2]}" opacity=".85"/></g>')


def _bug(nm, x, y, s=1.0):
    wings = (f'<g id="{nm}-w"><ellipse cx="-14" cy="-34" rx="22" ry="34" fill="#e8f6ff" stroke="{INK}" stroke-width="5" opacity=".9" transform="rotate(-24 -14 -34)"/>'
             f'<ellipse cx="16" cy="-34" rx="22" ry="34" fill="#e8f6ff" stroke="{INK}" stroke-width="5" opacity=".9" transform="rotate(24 16 -34)"/></g>')
    return (f'<g id="{nm}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="22" fill="#4a4f5c" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="30" cy="-2" r="15" fill="#4a4f5c" stroke="{INK}" stroke-width="6"/><circle cx="35" cy="-6" r="6" fill="#d0484f"/>{wings}</g>')


def bugs(p):
    return f'<g id="{p}">' + _bug(p + "-a", -120, 0) + _bug(p + "-b", 20, -70, .9) + _bug(p + "-c", 150, 10, .85) + '</g>'


def fly(p):
    return f'<g id="{p}">' + _bug(p + "-f", 0, 0, 3.0).replace(f'id="{p}-f-w"', f'id="{p}-w"') + '</g>'


def shield(p):
    return (f'<g id="{p}"><path d="M0 -190 C90 -150 150 -160 190 -150 C200 0 150 120 0 200 C-150 120 -200 0 -190 -150 C-150 -160 -90 -150 0 -190Z" fill="{MUD[0]}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M-120 -110 C-60 -120 -30 -130 0 -150" stroke="{MUD[2]}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/>'
            f'<circle cx="-50" cy="20" r="26" fill="{MUD[1]}"/><circle cx="60" cy="-30" r="18" fill="{MUD[1]}"/><circle cx="30" cy="90" r="14" fill="{MUD[1]}"/></g>')
