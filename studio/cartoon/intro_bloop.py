"""Bloop's Color Lab main intro (owner, Jan 1 2027 8:23 PM: "make sure the other YouTube channels videos follow the same standards of opening intro and
closing screens and animated zoo ... Like bloops lab").

Built like The Animated Zoo's (intro.py) and Gizmo's (intro_gizmo.py): the same four shots every time, about 15 s, its own tune on recorded instruments
(score_bsintro.py), the channel's own colours.
  1. THE COLOUR DROPS (bar 1). Bloop is clear jelly in the lab; a red, a yellow and a blue drop fall on him, one a beat, and he takes each colour; then he is purple.
  2. WHAT THE LAB IS ABOUT (bar 2). Heart, Star and Square pop up beside him, 1 2 3, A B C and a triangle pop up in an arc; a drop of paint fills the picture.
  3. THE LOGO (bars 3-4). BLOOP'S drops in letter by letter, COLOR LAB slams in, confetti (behind everybody), Bloop hops in, the friends pop up along the floor.
  4. THE NAME. Bloop says "Bloop's Color Lab!" and each word of the logo lights up and jumps as he says it (no caption: the logo is the caption).
Use, in every video of the channel (docs/KIDS_SONGS_RUN.md "Opening and closing"):
    from intro_bloop import BLOOP_INTRO_STAGES, bloop_intro_shots, BLOOP_SUBSCRIBE_LINE
    STAGES = {..., **BLOOP_INTRO_STAGES}        # before Kit(STAGES)
    SHOTS = [<hook>, *bloop_intro_shots(), <the song>, <Bloop says BLOOP_SUBSCRIBE_LINE>, *bloop_intro_shots()]
Preview alone: `python3 toon.py bsintro`. Change the intro HERE only.
"""
import math
import art
import art_bloop as B
from art_bloop import TINT, ARM, ARMS, SQUISH, COL, TXT, ACC
from kit import S, prop
from intro import sparkles, puff, confetti, _puff_fx, _twinkle, _confetti, TB, BAND

BLOOP_SUBSCRIBE_LINE = "Thank you, friends! If you like Bloop's Color Lab, don't forget to like and subscribe. See you next time!"      # owner's choice, Jan 1 2027 8:26 PM: "Yes, same as the Zoo"
LILAC = "#efe2ff"
LOGO = (850, 400)
FR = ["heart", "star", "square"]
FPOS = {"bs_intro": {"heart": (390, 950), "star": (1430, 950), "square": (1680, 950)}, "bs_logo": {"heart": (235, 1005), "star": (520, 1005), "square": (805, 1005)}}
BPOS = {"bs_intro": (960, 950, .95), "bs_logo": (1610, 985, .8)}
TOP = BPOS["bs_intro"][1] - 408 * BPOS["bs_intro"][2]

# advance widths of the title font (Baloo 2, 800), measured from the font file
W = {"A": .627, "B": .619, "C": .571, "L": .513, "O": .703, "P": .581, "'": .219, "S": .551, "R": .609, "M": .797, "o": .586, "n": .583, "b": .59, "e": .549, "a": .544, "m": .847, "d": .586, "t": .397, "i": .282, " ": .30}


def word(q, name, parts, size, y, cols, ink, ls=.03, ow=.12):
    """A logo word. parts: its pieces (a letter, or "'S" together). Each piece is #<q>-<name><k> (class L<name>), its white light #<q>-<name><k>h."""
    wd = [sum(W[c] for c in t) * size for t in parts]; x = -(sum(wd) + ls * size * (len(parts) - 1)) / 2; out = ""; j = 0
    f = f'font-family="Baloo" font-weight="800" font-size="{size}" text-anchor="middle" stroke-linejoin="round" paint-order="stroke"'
    for t, w in zip(parts, wd):
        cx = x + w / 2; x += w + ls * size
        if t == " ": continue
        out += (f'<g id="{q}-{name}{j}" class="L{name}"><text x="{cx:.0f}" y="{y + size * .06:.0f}" {f} fill="{ink}" stroke="{ink}" stroke-width="{size * (ow + .04):.0f}" opacity=".3">{t}</text>'
                f'<text x="{cx:.0f}" y="{y:.0f}" {f} fill="{cols[j % len(cols)]}" stroke="{ink}" stroke-width="{size * ow:.0f}">{t}</text>'
                f'<text id="{q}-{name}{j}h" class="L{name}h" x="{cx:.0f}" y="{y:.0f}" {f} fill="#ffffff" opacity="0">{t}</text></g>'); j += 1
    return out


def bg_logo(p):
    """The logo card: candy pink to lilac, slow turning rays, a white floor with the lab's coloured dots, the confetti drawn here (behind everybody)."""
    far = (f'<defs><radialGradient id="{p}_g" cx="45%" cy="40%" r="68%"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#ffd9ef"/><stop offset="1" stop-color="#c9a8ff"/></radialGradient></defs>'
           f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}_g)"/>')
    far += f'<g transform="translate({LOGO[0]} {LOGO[1]})"><g id="{p}_burst">' + "".join(
        f'<path d="M0 0 L{2600 * math.cos(math.radians(a)):.0f} {2600 * math.sin(math.radians(a)):.0f} L{2600 * math.cos(math.radians(a + 9)):.0f} {2600 * math.sin(math.radians(a + 9)):.0f}Z" fill="#ffffff" opacity=".42"/>' for a in range(0, 360, 18)) + '</g></g>'
    near = (f'<path d="M-600 850 C200 810 900 830 1400 815 S2200 820 2520 850 V2000 H-600Z" fill="#dccff5"/><path d="M-600 862 C200 822 900 842 1400 827 S2200 832 2520 862 V2000 H-600Z" fill="#fbf7ff"/>' + B._dots(850, 5, 3)
            + f'<g id="{p}_cfw" transform="translate({LOGO[0]} 560)" opacity="0">{confetti(p + "_cf")}</g>')
    return far, "", near


art.BG["bs_intro"] = B.bg_blab; art.PLACE["bs_intro"] = "the Color Lab (Bloop's main intro)"
art.BG["bs_logo"] = bg_logo; art.PLACE["bs_logo"] = "the logo (Bloop's main intro)"
_st = lambda pl, s, kind: [("bloop", kind, *BPOS[pl])] + [(w, w, *FPOS[pl][w], s) for w in FR]
BLOOP_INTRO_STAGES = {"bs_intro": _st("bs_intro", .8, "bloop"), "bs_logo": _st("bs_logo", .68, "bloop")}


def badge(t, col):
    """A round paint badge with a number, a letter or the triangle on it."""
    c, ln = COL[col]
    body = (f'<path d="M0 -42 L46 36 H-46Z" fill="#fff" stroke="{ln}" stroke-width="10" stroke-linejoin="round"/>' if t == "tri" else
            f'<text x="0" y="40" font-family="Baloo" font-weight="800" font-size="120" text-anchor="middle" fill="#fff" stroke="{ln}" stroke-width="16" paint-order="stroke" stroke-linejoin="round">{t}</text>')
    return lambda q: f'<g id="{q}-g"><circle r="84" fill="{c}" stroke="#fff" stroke-width="12"/><circle r="90" fill="none" stroke="{ln}" stroke-width="5"/><ellipse cx="-34" cy="-46" rx="20" ry="11" fill="#fff" opacity=".6" transform="rotate(-38 -34 -46)"/>{body}</g>'


ICONS = [badge("1", "red"), badge("2", "orange"), badge("3", "yellow"), badge("tri", "green"), badge("A", "blue"), badge("B", "purple"), badge("C", "pink")]
IPOS = [(290, 540), (455, 345), (690, 235), (960, 195), (1230, 235), (1465, 345), (1630, 540)]


def logo(q):
    """BLOOP'S in the lab's six paints over COLOR LAB in white. Origin: between the two words. Nothing is drawn behind the letters."""
    return word(q, "b", ["B", "L", "O", "O", "P", "'S"], 290, 0, [COL[k][0] for k in ("red", "orange", "yellow", "green", "blue", "pink")], TXT) + word(q, "c", list("COLOR LAB"), 185, 205, ["#ffffff"], TXT, ow=.15)


def flash(q): return f'<rect id="{q}-r" x="-700" y="-700" width="3400" height="2600" fill="{LILAC}"/>'
def blob(q): return f'<g id="{q}-g"><circle r="100" fill="{LILAC}"/></g>'


# ---------------------------------------------------------------- the tune: C | F | G C (score_bsintro.py plays it; these lines only give the timing)
TUNE1 = dict(BAND, chords="C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G5:1 E5:.5 G5:.5", "rest": 0}])
TUNE2 = dict(BAND, chords="F", lines=[{"text": "~ ~ ~ ~ ~ ~", "notes": "A5:.5 C6:.5 A5:.5 F5:.5 A5:1 C6:1", "rest": 0}])
TUNE3 = dict(BAND, chords="G C", lines=[{"text": "~ ~ ~ ~ ~ ~ ~ ~ ~", "notes": "D5:.5 G5:.5 B5:1 D6:1 B5:1 C6:1 G5:.5 E5:.5 C6:1", "rest": 1}])

_hop = lambda w, at, amp=40: ("to", at, "#{p}" + w, {"y": f"-={amp}", "duration": .16, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "")
_bob = lambda k, at, amp=24: ("to", at, "#{p}ic%d-g" % k, {"y": f"-={amp}", "duration": .16, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "")
def _rise(pl, w, at):
    x, y = FPOS[pl][w]; return ("fromto", at, "#{p}%s_w" % w, {"x": x, "y": y + 480}, {"x": x, "y": y, "duration": .42, "ease": "back.out(1.7)"}, f"{w} pops up")


def bloop_intro_shots():
    LAND, POP = .18, .12      # a bounce reaches the ground ~0.18 s after it starts, a pop ~0.12 s: every picture hit lands on its note in the score
    bx, by, bs = BPOS["bs_intro"]
    # ---------------- 1. THE COLOUR DROPS
    fx = [*_twinkle(.05, 6, 2.6)]
    for k, c in enumerate(("red", "yellow", "blue")):
        t = TB(1 + k)
        fx += [("fromto", 0, "#{p}d%d_w" % k, {"y": -240}, {"y": -240, "duration": .01}, ""), ("to", round(t - .42, 3), "#{p}d%d_w" % k, {"y": round(TOP), "duration": .42, "ease": "power2.in"}, f"a {c} drop falls"),
               ("to", t, "#{p}d%d_w" % k, {"opacity": 0, "duration": .05}, ""), TINT(t, c, .14), SQUISH(t, k=.84), *_puff_fx(t, "pf%d" % k)]
    fx += [TINT(TB(3.75), "purple", .2), *ARMS(TB(3.75), "bloop", deg=95)]
    one = S("bs_intro", (960, 640, 1300), who="", sing=TUNE1, beat="song", tag="INTRO 1: the color drops", trans="iris", cam2=(960, 580, 1700), hide=FR, actors=[("bloop", "bloop_clear", bx, by, bs)],
            props=[prop("spk", sparkles, 0, 330), *[prop("d%d" % k, B.drop(c), 960, -240, .8) for k, c in enumerate(("red", "yellow", "blue"))], *[prop("pf%d" % k, puff, 960, round(TOP), hidden=True) for k in range(3)]], fx=fx)
    one["hide"] = []      # only Bloop is on this shot's own stage
    # ---------------- 2. WHAT THE LAB IS ABOUT
    fx = [*_twinkle(.05, 6, 2.6)]
    for k in range(7):
        fx += [("fromto", round(TB(k * .5) - POP, 3), "#{p}ic%d-g" % k, {"scale": 0, "rotation": -40, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "duration": .32, "ease": "back.out(2.2)"}, "a number, a shape or a letter pops up"), *_puff_fx(TB(k * .5), "pf%d" % k)]
        fx += [_bob(k, TB(b)) for b in (k * .5 + 1, k * .5 + 2) if b <= 3]
    fx += [_rise("bs_intro", w, round(TB(.5 + k) - POP, 3)) for k, w in enumerate(FR)] + [_hop(w, TB(b)) for k, w in enumerate(FR) for b in (1.5 + k, 2.5 + k) if b <= 3] + [_hop(w, TB(3.5), 56) for w in FR]
    fx += [TINT(TB(b), c, .14) for b, c in ((0, "red"), (.5, "orange"), (1, "yellow"), (1.5, "green"), (2, "blue"), (2.5, "pink"), (3, "purple"))] + [SQUISH(TB(1)), SQUISH(TB(2)), SQUISH(TB(3)), *ARMS(TB(3), "bloop", *FR, deg=95)]
    fx += [_bob(k, TB(3.5), 36) for k in range(7)] + [("fromto", TB(4), "#{p}sw_w", {"opacity": 0}, {"opacity": 1, "duration": .01}, ""), ("fromto", TB(4), "#{p}sw-g", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 34, "duration": .31, "ease": "power2.in"}, "a drop of paint fills the picture")]
    two = S("bs_intro", (960, 560, 1860), who="", sing=TUNE2, beat="song", tag="INTRO 2: numbers, shapes, letters", cam2=(960, 560, 1800),
            props=[prop("spk", sparkles, 0, 330), *[prop("ic%d" % k, f, x, y) for k, (f, (x, y)) in enumerate(zip(ICONS, IPOS))], *[prop("pf%d" % k, puff, x, y, hidden=True) for k, (x, y) in enumerate(IPOS)], prop("sw", blob, 960, 700, hidden=True)], fx=fx)
    two["move"] = {w: (FPOS["bs_intro"][w][0], FPOS["bs_intro"][w][1] + 480, .8) for w in FR}
    # ---------------- 3. THE LOGO
    Z = TB(3); lx, ly, ls = BPOS["bs_logo"]; L0 = [.5 + .45 * k for k in range(6)]      # the beats BLOOP'S lands on (score_bsintro.LETTERS)
    fx = [("fromto", 0, "#{p}fx-r", {"opacity": 1}, {"opacity": 0, "duration": TB(0), "ease": "power2.in"}, "out of the paint"), ("fromto", 0, "#{p}burst", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 22, "duration": 5.6, "ease": "none"}, "the rays turn"),
          *[("fromto", round(TB(b) - LAND, 3), "#{p}logo-b%d" % k, {"y": -760, "rotation": -18 + 7 * k, "opacity": 0, "transformOrigin": "50% 100%"}, {"y": 0, "rotation": 0, "opacity": 1, "duration": .5, "ease": "bounce.out"}, "a letter drops in") for k, b in enumerate(L0)],
          *[("fromto", round(TB(b), 3), "#{p}logo-b%d" % k, {"scaleX": 1.25, "scaleY": .7}, {"scaleX": 1, "scaleY": 1, "duration": .36, "ease": "back.out(3)"}, "") for k, b in enumerate(L0)],
          *[("fromto", round(Z - .3 + .012 * k, 3), "#{p}logo-c%d" % k, {"scale": 2.6, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": .3, "ease": "power3.in"}, "COLOR LAB slams in" if k == 0 else "") for k in range(8)],
          *[("fromto", round(Z + .012 * k, 3), "#{p}logo-c%d" % k, {"scaleX": 1.16, "scaleY": .8}, {"scaleX": 1, "scaleY": 1, "duration": .35, "ease": "elastic.out(1, .4)"}, "") for k in range(8)],
          *_puff_fx(TB(3.5), "pfe"), *_confetti(TB(3.5), "cf"),
          ("fromto", TB(4), "#{p}bloop_w", {"x": 2260}, {"x": lx, "duration": round(TB(5.5) - TB(4), 3), "ease": "power1.out"}, "Bloop hops in"),
          *[("fromto", TB(4 + .5 * k), "#{p}bloop", {"y": 0}, {"y": -150 + 30 * k, "duration": .155, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "") for k in range(3)], *[SQUISH(TB(4.5 + .5 * k), k=.86) for k in range(3)],
          *ARM(TB(5.6), "bloop", "r", -105), ("to", TB(6.1), "#{p}bloop-ar", {"rotation": -75, "svgOrigin": "172 -128", "duration": .16, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Bloop waves"),
          *[_rise("bs_logo", w, round(TB(4.5 + .5 * k) - POP, 3)) for k, w in enumerate(FR)], *[_hop(w, TB(b)) for k, w in enumerate(FR) for b in (5.5 + .5 * k, 6.5 + .5 * k) if b <= 7.5],
          *[("fromto", round(TB(4.5) + .06 * k, 3), "#{p}logo-b%dh" % k, {"opacity": 0}, {"opacity": .85, "duration": .12, "yoyo": True, "repeat": 1}, "a shine runs along the letters" if k == 0 else "") for k in range(6)],
          *[("fromto", round(TB(4.5) + .36 + .06 * k, 3), "#{p}logo-c%dh" % k, {"opacity": 0}, {"opacity": .85, "duration": .12, "yoyo": True, "repeat": 1}, "") for k in range(8)],
          ("to", TB(7), "#{p}logo_w .Lb", {"y": -30, "duration": .1, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, "the letters do a wave"),
          ("to", round(TB(7) + .3, 3), "#{p}logo_w .Lc", {"y": -24, "duration": .1, "ease": "power2.out", "stagger": {"each": .04, "repeat": 1, "yoyo": True}}, ""), *_twinkle(TB(4), 6, 5.4)]
    three = S("bs_logo", (960, 540, 1920), who="", sing=TUNE3, beat="song", tag="INTRO 3: the logo", cam2=(960, 540, 1880),
              props=[prop("spk", sparkles, 0, 300), prop("logo", logo, *LOGO), prop("pfe", puff, LOGO[0], LOGO[1] + 170, hidden=True), prop("fx", flash, 0, 0)], fx=fx)
    three["move"] = {"bloop": (2260, ly, ls), **{w: (FPOS["bs_logo"][w][0], FPOS["bs_logo"][w][1] + 480, .68) for w in FR}}
    # ---------------- 4. THE NAME
    lit = lambda cue, sel, v, st, what: [("to", cue, sel, {**v, "ease": "power2.out", "stagger": {"each": st, "repeat": 1, "yoyo": True}}, what)]
    lh = lambda cue, ids: [("to", cue, ",".join("#{p}logo-%sh" % i for i in ids), {"opacity": .8, "duration": .12, "yoyo": True, "repeat": 1}, "")]
    col, lab = ["c%d" % k for k in range(5)], ["c%d" % k for k in range(5, 8)]; sel = lambda ids: ",".join("#{p}logo-" + i for i in ids)
    fx = [("fromto", 0, "#{p}burst", {"rotation": 22, "svgOrigin": "0 0"}, {"rotation": 30, "duration": 3.0, "ease": "none"}, ""),
          *lit("w:Bloop's", "#{p}logo_w .Lb", {"y": -34, "duration": .11}, .06, "BLOOP'S lights up"), *lh("w:Bloop's", ["b%d" % k for k in range(6)]),
          *lit("w:Color", sel(col), {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .1}, .045, "COLOR lights up"), *lh("w:Color", col),
          *lit("w:Lab!", sel(lab), {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .1}, .045, "LAB lights up"), *lh("w:Lab!", lab),
          TINT("w:Bloop's", "blue", .15), TINT("w:Color", "orange", .15), TINT("w:Lab!", "green", .15), TINT("end", "purple", .2),
          *[_hop(w, "end", 64) for w in ["bloop"] + FR], *[_hop(w, "end+0.45", 44) for w in FR], *ARMS("end", "bloop", *FR, deg=100), *_puff_fx("end", "pfb"), *_confetti("end", "cf"),
          ("to", "end+0.3", "#{p}logo_w .Lb", {"y": -30, "duration": .1, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, "the letters do a wave"), *_twinkle(.05, 6, 2.8)]
    four = S("bs_logo", (960, 540, 1880), "Bloop's Color Lab!", who="bloop", tag="INTRO 4: Bloop says the name", cam2=(960, 540, 1850), pause=1.0,
             props=[prop("spk", sparkles, 0, 300), prop("logo", logo, *LOGO), prop("pfb", puff, lx, round(ly - 408 * ls), hidden=True)], fx=fx)
    four["nocap"] = True      # the logo's own words light up in sync with the voice
    one["score"] = "score_bsintro:score"; one["score_shots"] = 4; one["score_gain"] = .75
    return [one, two, three, four]
