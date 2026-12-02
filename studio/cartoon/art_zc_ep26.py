"""Pictures for zc_ep26 "Where Does a Baby Monkey Ride?" (Jungle week, Dec 2 2026). New rigs and props only: no character, place or older prop is
drawn differently (Mango is art2.monkey as she is; Coco is zc_ep06's monkey_c and her baby zc_ep06's monkey_b, as they are; the treetop places of
art_zc_ep06 and art2 as they are).

Rigs (registered into art2.RIGS, the same parts as art2.monkey, so every monkey move works on them):
  monkey_mbelly   Coco (monkey_c) with her tiny baby (monkey_b fur) clinging to her tummy, face out: the baby's head tucked under Coco's chin,
                  its little arms round her sides, its legs under it. Baby parts: -bb (the whole baby, for a bob), -beL / -beR (its eyes, they blink).
  monkey_mback    Coco with her bigger baby riding on her back: the baby's head peeks over her right shoulder (drawn behind her head),
                  its two hands hold on to her head and shoulder (in front), and its tail curls round Coco's tail (inside her -tail group, so it
                  moves with it). Baby parts: -bb (head, behind), -bh (hands, in front), -beL / -beR.
Props:
  tailbelt(p)     a board: Mama's long tail across the picture and the baby's tiny tail wrapped round it (-baby, hidden in the shot where it wraps).
  milk(p)         a small white drop with a shine (the baby's milk): anchored at its middle, about 90 x 120.
  comb(p)         four short pale strokes in a fan ("brush, brush" lines beside a hand): anchored at the fan's root, about 120 x 100.
  dash(p)         a curved yellow arrow from left to right (first the tummy, then the back): anchored at its middle, about 360 x 140.
"""
import art, art2
from art import INK, eye
import art_zc_ep06 as A6         # registers Coco (monkey_c) and the baby (monkey_b), and the treetop places

COCO = A6.FUR["monkey_c"]; BABY = A6.FUR["monkey_b"]


def _limb(d, w, c): return (f'<path d="{d}" stroke="{c["line"]}" stroke-width="{w + 14}" fill="none" stroke-linecap="round"/>'
                            f'<path d="{d}" stroke="{c["fur"]}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def _hand(x, y, r, c): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["dark"]}" stroke="{c["line"]}" stroke-width="6"/>'


def _baby_head(pid, x, y, r, c=BABY, look=(0, 0)):
    """The baby's face: the same face as art2.monkey, small (head r, two ears, a pale face, big eyes, a smile)."""
    k = r / 100; ln = c["line"]
    sh = f'<circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x - 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{36 * k:.0f}"/><circle cx="{x + 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{36 * k:.0f}"/>'
    return (art2._ol(sh, ln, 6) + f'<circle cx="{x - 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{36 * k:.0f}" fill="{c["fur"]}"/><circle cx="{x + 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{36 * k:.0f}" fill="{c["fur"]}"/>'
            f'<circle cx="{x - 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{20 * k:.0f}" fill="{c["face"]}"/><circle cx="{x + 102 * k:.0f}" cy="{y - 4 * k:.0f}" r="{20 * k:.0f}" fill="{c["face"]}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["fur"]}"/>'
            f'<circle cx="{x - 38 * k:.0f}" cy="{y - 16 * k:.0f}" r="{48 * k:.0f}" fill="{c["face"]}"/><circle cx="{x + 38 * k:.0f}" cy="{y - 16 * k:.0f}" r="{48 * k:.0f}" fill="{c["face"]}"/>'
            f'<ellipse cx="{x}" cy="{y + 40 * k:.0f}" rx="{66 * k:.0f}" ry="{48 * k:.0f}" fill="{c["face"]}"/>'
            f'<path d="M{x - 10 * k:.0f} {y - 96 * k:.0f} q-6 {-24 * k:.0f} 6 {-32 * k:.0f} M{x + 6 * k:.0f} {y - 98 * k:.0f} q2 {-26 * k:.0f} 14 {-32 * k:.0f}" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            + eye(f"{pid}-beL", round(x - 38 * k), round(y - 16 * k), round(33 * k), look=look, lid=c["face"])
            + eye(f"{pid}-beR", round(x + 38 * k), round(y - 16 * k), round(33 * k), look=look, lid=c["face"])
            + f'<ellipse cx="{x - 66 * k:.0f}" cy="{y + 34 * k:.0f}" rx="{15 * k:.0f}" ry="{10 * k:.0f}" fill="#ff8fb1" opacity=".75"/><ellipse cx="{x + 66 * k:.0f}" cy="{y + 34 * k:.0f}" rx="{15 * k:.0f}" ry="{10 * k:.0f}" fill="#ff8fb1" opacity=".75"/>'
            f'<path d="M{x - 22 * k:.0f} {y + 50 * k:.0f} q{22 * k:.0f} {22 * k:.0f} {44 * k:.0f} 0" stroke="{ln}" stroke-width="5" fill="none" stroke-linecap="round"/>')


def monkey_mbelly(pid):
    """Coco with her tiny baby on her tummy (Nat Geo Kids: "Young monkeys are carried on their mothers' stomachs until about 16 weeks old")."""
    s = art2.monkey(pid, c=COCO); c = BABY
    arms = (_limb("M-30 -128 C-62 -134 -78 -150 -74 -176", 16, c) + _limb("M30 -128 C62 -134 78 -150 74 -176", 16, c)
            + _hand(-74, -180, 14, c) + _hand(74, -180, 14, c))
    legs = _limb("M-20 -88 C-44 -84 -60 -96 -64 -112", 15, c) + _limb("M20 -88 C44 -84 60 -96 64 -112", 15, c) + _hand(-64, -114, 12, c) + _hand(64, -114, 12, c)
    body = art2._ol('<ellipse cx="0" cy="-112" rx="36" ry="40"/>', c["line"], 6) + f'<ellipse cx="0" cy="-112" rx="36" ry="40" fill="{c["fur"]}"/><ellipse cx="0" cy="-104" rx="22" ry="26" fill="{c["face"]}"/>'
    baby = f'<g id="{pid}-bb">{legs}{body}{arms}{_baby_head(pid, 0, -160, 36)}</g>'
    return s.replace(f'<g id="{pid}-al">', baby + f'<g id="{pid}-al">', 1)


def monkey_mback(pid):
    """Coco with her bigger baby riding on her back (Nat Geo Kids: "Then they are strong enough to ride on their mothers' backs"); the baby's tail
    holds on to Coco's tail (Toronto Zoo: "Infants use their prehensile tail to hold onto the mother's tail")."""
    s = art2.monkey(pid, c=COCO); c = BABY
    bod = art2._ol('<ellipse cx="200" cy="-344" rx="34" ry="42"/>', c["line"], 6) + f'<ellipse cx="200" cy="-344" rx="34" ry="42" fill="{c["fur"]}"/>'
    head = f'<g id="{pid}-bb">{bod}{_baby_head(pid, 168, -404, 46, look=(4, 0))}</g>'
    hands = (f'<g id="{pid}-bh">{_limb("M132 -358 C110 -372 90 -384 70 -388", 13, c)}{_hand(68, -388, 15, c)}'
             f'{_limb("M204 -360 C214 -346 214 -332 206 -322", 13, c)}{_hand(204, -320, 15, c)}</g>')
    wrap = (_limb("M206 -330 C226 -290 232 -250 214 -200", 9, c)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="10" transform="rotate({r} {x} {y})" fill="none" stroke="{c["line"]}" stroke-width="16"/>'
                      f'<ellipse cx="{x}" cy="{y}" rx="24" ry="10" transform="rotate({r} {x} {y})" fill="none" stroke="{c["fur"]}" stroke-width="7"/>'
                      for x, y, r in ((214, -206, 30), (210, -184, 30))))
    s = s.replace(f'<g id="{pid}-tail">', head + f'<g id="{pid}-tail">', 1)          # the baby's head behind Coco
    s = s.replace('</g><g id="' + pid + '-body">', wrap + '</g><g id="' + pid + '-body">', 1)   # its tail curls round hers (moves with it)
    return s[:-len("</g></g>")] + hands + "</g></g>"                                # its hands in front, on her head and shoulder


for _k, _f in (("monkey_mbelly", monkey_mbelly), ("monkey_mback", monkey_mback)):
    art2.RIGS[_k] = dict(build=_f, neck=None, tail="40 -80", ear=None, legs=None, hip=0, jaw=("y", 12), eyes=["eyeL", "eyeR", "beL", "beR"], brows=["browL", "browR"])


def tailbelt(pid):
    """Mama's long tail and her baby's tiny tail wrapped round it, like a seat belt (NEPrimate Conservancy: "wrapping it around his mother's tail
    like a seat belt")."""
    big = "M-560 -40 C-300 -150 -80 70 180 -10 C330 -56 450 -30 560 50"
    small = "M-330 250 C-260 190 -200 120 -150 40"
    loops = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="62" transform="rotate(18 {x} {y})" fill="none" stroke="{BABY["line"]}" stroke-width="36"/>'
                    f'<ellipse cx="{x}" cy="{y}" rx="34" ry="62" transform="rotate(18 {x} {y})" fill="none" stroke="{BABY["fur"]}" stroke-width="20"/>'
                    for x, y in ((-140, 2), (-70, 14), (0, 18)))
    return f'<g id="{pid}">{_limb(big, 60, COCO)}<g id="{pid}-baby">{_limb(small, 24, BABY)}{loops}</g></g>'


def milk(pid):
    return (f'<g id="{pid}"><path d="M0 -60 C30 -20 46 10 46 30 C46 58 24 74 0 74 C-24 74 -46 58 -46 30 C-46 10 -30 -20 0 -60Z" fill="#fff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<ellipse cx="-16" cy="28" rx="9" ry="16" fill="#cfe8ff"/></g>')


def comb(pid):
    return f'<g id="{pid}">' + "".join(f'<path d="M0 0 L{dx} {dy}" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M0 0 L{dx} {dy}" stroke="#fff6c8" stroke-width="10" stroke-linecap="round"/>'
                                       for dx, dy in ((-50, -70), (-16, -88), (20, -88), (54, -68))) + '</g>'


def dash(pid):
    d = "M-170 40 C-80 -70 80 -70 150 10"
    return (f'<g id="{pid}"><path d="{d}" stroke="{INK}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{art.SUN}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M110 -40 L176 30 L86 50Z" fill="{art.SUN}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/></g>')
