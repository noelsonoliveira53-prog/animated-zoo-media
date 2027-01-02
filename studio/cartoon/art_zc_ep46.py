"""Pictures for zc_ep46 "How Does a Hummingbird Hover?" (Jungle week fact lesson, Dec 14 2026). New props only: the hummingbird is
art_za_ep46's (hum / humr / _bird, drawn as it is), the flowers are art_za_ep46's trumpets; no character, place or older prop is drawn
differently.

  eightboard(p)   board: the hummingbird big (facing left) with its wing blur, and above it a sideways "8" (its wings' path when it hovers).
                  About 760 wide, 700 tall, anchored at the bird's middle. -eight (the 8, opacity 1), -dot (a dot that runs round the 8),
                  <p>b-wing (the bird's wing).
  tongueboard(p)  board: the hummingbird big (facing RIGHT), its long tongue out past the bill, split in two at the tip like a fork, a nectar
                  drop at the fork. About 1000 wide, anchored at the bird's middle. -tongue (the long tongue), -ring (a ring round the fork,
                  opacity 0), <p>b-wing.
  dirboard(p)     board: the hummingbird in the middle (facing left) and four fat arrows: up, down, forward (left, the way it faces) and
                  backward (right, orange). About 1000 wide, 760 tall, anchored at the bird. -up, -down, -fwd, -back, <p>b-wing.
  stillboard(p)   board: the hummingbird at a red flower's mouth with two dashed "stay" marks above and below it (it stays in one place).
                  About 900 wide. -bird, <p>b-wing, <p>b-tongue, -pin.
  humthumb(p)     thumbnail: one big hummingbird hovering at one big red flower, its wings a blur fan.
"""
import art_za_ep46 as H
from art import INK

ORANGE, ORANGE_D = "#ff8a1e", "#c8580a"


def _fan(k0=0.35):
    return "".join(f'<path d="M10 -18 C-30 -140 {20 + k * 30} -190 {80 + k * 30} -150 C80 -100 50 -50 26 -14Z" fill="{H.WINGC}" '
                   f'opacity="{k0 + k * .12}" transform="rotate({-30 + k * 20} 10 -18)"/>' for k in range(4))


def eightboard(p):
    eight = ("M0 0 C60 -90 200 -90 200 0 C200 90 60 90 0 0 C-60 -90 -200 -90 -200 0 C-200 90 -60 90 0 0Z")
    return (f'<g id="{p}"><g id="{p}-eight" transform="translate(50 -400) scale(1.45)">'
            f'<path d="{eight}" stroke="{ORANGE}" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="2 34"/>'
            f'<path d="{eight}" stroke="{ORANGE}" stroke-width="10" fill="none" opacity=".55"/>'
            f'<circle id="{p}-dot" cx="200" cy="0" r="22" fill="#ffd23f" stroke="{ORANGE_D}" stroke-width="7"/></g>'
            f'<g transform="scale(1.6)">{_fan()}{H._bird(p + "b")}</g></g>')


def tongueboard(p):
    # facing right: the bill tip at (175 * 1.6, -26 * 1.6) = (280, -42)
    tongue = (f'<g id="{p}-tongue"><path d="M276 -42 L470 -42" stroke="#ff7fa2" stroke-width="14" stroke-linecap="round"/>'
              f'<path d="M466 -42 L520 -74 M466 -42 L520 -10" stroke="#ff7fa2" stroke-width="12" stroke-linecap="round"/>'
              f'<ellipse cx="540" cy="-42" rx="16" ry="20" fill="#bfe8ff" stroke="#6aa8d8" stroke-width="5"/></g>')
    ring = f'<circle id="{p}-ring" cx="505" cy="-42" r="70" fill="none" stroke="{ORANGE}" stroke-width="12" opacity="0"/>'
    return (f'<g id="{p}"><g transform="translate(-200 0)"><g transform="scale(-1.6 1.6)">{_fan(.3)}{H._bird(p + "b")}</g>{tongue}{ring}</g></g>')


def _arrow(id_, rot, col=ORANGE, dk=ORANGE_D, d=250):
    return (f'<g id="{id_}" transform="rotate({rot})"><g transform="translate({d} 0)">'
            f'<path d="M-70 -22 L20 -22 L20 -54 L90 0 L20 54 L20 22 L-70 22Z" fill="{col}" stroke="{dk}" stroke-width="7" stroke-linejoin="round"/></g></g>')


def dirboard(p):
    blue, blue_d = "#5fb8ff", "#2f78c0"
    return (f'<g id="{p}">' + _arrow(p + "-up", -90, blue, blue_d, 260) + _arrow(p + "-down", 90, blue, blue_d, 240)
            + _arrow(p + "-fwd", 180, blue, blue_d, 330) + _arrow(p + "-back", 0, ORANGE, ORANGE_D, 300)
            + f'<g transform="scale(1.25)">{_fan(.3)}{H._bird(p + "b")}</g></g>')


def stillboard(p):
    """the flower's mouth at (130, 0); the bird faces it from the left with its bill tip in it."""
    pin = (f'<g id="{p}-pin" opacity=".9"><path d="M-160 -190 h160" stroke="{ORANGE}" stroke-width="12" stroke-dasharray="26 18" stroke-linecap="round"/>'
           f'<path d="M-160 130 h160" stroke="{ORANGE}" stroke-width="12" stroke-dasharray="26 18" stroke-linecap="round"/></g>')
    return (f'<g id="{p}"><g transform="translate(130 0)">{H._trumpet(p, 0, 0, 0, 1.4, True)}</g>{pin}'
            f'<g id="{p}-bird" transform="translate(-118 30) scale(1.4)"><g transform="scale(-1 1)">{_fan(.3)}{H._bird(p + "b")}</g></g></g>')


def humthumb(p):
    return (f'<g id="{p}"><g transform="translate(330 0)">{H._trumpet(p, 0, 0, -6, 2.4, True)}</g>'
            f'<g transform="translate(-90 70) scale(2.3)"><g transform="scale(-1 1)">{_fan(.4)}{H._bird(p + "b")}</g></g></g>')
