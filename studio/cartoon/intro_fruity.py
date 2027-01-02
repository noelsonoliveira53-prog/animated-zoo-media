"""Fruity Friends main intro (owner, Jan 1 2027, 8:23 PM ET: "make sure the other YouTube channels videos follow the same standards of opening intro and
closing screens [as the] animated zoo").

Built like The Animated Zoo's (intro.py) and Gizmo's (intro_gizmo.py): the same four shots every time, about 15 s, one cut per bar line; the tune shots only
give the timing and the music is ONE score on recorded instruments (score_frintro.py), with its own tune.
  1. THE BASKET (bar 1). Morning at the farmers' market, the sun's rays turn. An apple, an orange and a plum hop into a big basket, one per half beat; it
     wobbles, and on the bell Pip leaps up and stands on its rim.
  2. THE FRIENDS (bar 2). Kiko, Nana and Grandma Pear pop up beside Pip, then a carrot, a lemon, grapes and a pea pod over their heads; everybody hops and waves;
     an orange slice grows and fills the picture.
  3. THE LOGO (bars 3-4). Out of the flash: turning rays, FRUITY drops in letter by letter, FRIENDS slams in, a green line draws on under it, confetti (behind
     everything), Pip leaps in, the friends and the fruit pop up, a shine and a wave run along the letters.
  4. THE NAME. Pip says "Fruity Friends!" and each word lights up and jumps as he says it (no caption: the logo is the caption); on the last chord all jump.
Use (right after the hook AND as the last four shots):
    from intro_fruity import FRUITY_INTRO_STAGES, fruity_intro_shots
    STAGES = {..., **FRUITY_INTRO_STAGES}          # before Kit(STAGES)
    SHOTS = [<hook>, *fruity_intro_shots(), <the song>, <goodbye with FRUITY_SUBSCRIBE_LINE>, *fruity_intro_shots()]
Only on Fruity Friends, never in a Short. Preview alone: `python3 toon.py frintro`. Change the intro HERE only.
"""
import math
import art
import art_fruity as F
from art_fruity import ARM, WAVE, LEAP
from kit import S, prop
from intro import _star5, sparkles, puff, confetti, _puff_fx, _twinkle, _confetti, B, TB, BAND

# Pip says it in the shot right before the closing intro (owner, Jan 1 2027, 8:26 PM ET: "Yes, same as the Zoo"). The one call to action allowed; never in a title, description or thumbnail.
FRUITY_SUBSCRIBE_LINE = "Thank you, friends! If you like Fruity Friends, don't forget to like and subscribe. See you next time!"

INK = "#5a1f24"; SUN = "#ffd23f"; GREEN = "#3aa856"; CREAM = "#fff3c9"
LOGO = (960, 392)
ROW2 = {"nana": (430, 892, .70), "pip": (785, 892, .74), "kiko": (1140, 892, .70), "grandma": (1500, 892, .72)}
ROW3 = {"nana": (330, 1012, .46), "pip": (720, 1012, .50), "kiko": (1200, 1012, .46), "grandma": (1590, 1012, .47)}
BX, BY = 960, 925                 # the basket stands here; Pip hides in it
PIP1 = (BX, 905, .66); PIP_UP = 335      # how far he leaps out


# ---------------------------------------------------------------- places
def _wedges(r, op, step=20, w=10):
    return "".join(f'<path d="M0 0 L{r * math.cos(math.radians(a)):.0f} {r * math.sin(math.radians(a)):.0f} L{r * math.cos(math.radians(a + w)):.0f} {r * math.sin(math.radians(a + w)):.0f}Z" '
                   f'fill="#fff" opacity="{op}"/>' for a in range(0, 360, step))


def bg_market(p):
    """The market of the songs; the sun in it gets rays that turn (behind the stalls)."""
    far, mid, near = F._market(p)
    return far + f'<g transform="translate(1560 130)"><g id="{p}_rays">{_wedges(330, .38, 30, 12)}</g></g>', mid, near


def bg_logo(p):
    """The logo card: a warm morning glow with slow turning rays, a green hill; the confetti is drawn here, behind the friends and the letters."""
    far = (f'<defs><radialGradient id="{p}_g" cx="50%" cy="42%" r="64%"><stop offset="0" stop-color="#fff6d2"/><stop offset=".5" stop-color="#ffd27a"/><stop offset="1" stop-color="#ff9a68"/></radialGradient></defs>'
           f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}_g)"/><g transform="translate({LOGO[0]} {LOGO[1] + 40})"><g id="{p}_burst">{_wedges(2600, .28)}</g></g>')
    near = ('<path d="M-600 905 C200 850 800 880 1300 856 S2200 870 2520 900 L2520 2000 L-600 2000Z" fill="#8fd46a"/><path d="M-600 965 C300 915 900 950 1400 925 S2100 935 2520 965 L2520 2000 L-600 2000Z" fill="#79c257"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x + 16}" cy="{y + 6}" r="7" fill="#fff"/>' for x, y, c in ((90, 1020, "#ff7f6b"), (530, 1045, SUN), (960, 1030, "#ff9db4"), (1400, 1045, SUN), (1830, 1022, "#ff7f6b"))))
    near += f'<g id="{p}_cfw" transform="translate(960 560)" opacity="0">{confetti(p + "_cf")}</g>'
    return far, "", near


art.BG["fr_intro"] = bg_market; art.PLACE["fr_intro"] = "the farmers' market (main intro)"
art.BG["fr_logo"] = bg_logo; art.PLACE["fr_logo"] = "the logo (Fruity Friends' main intro)"
FRUITY_INTRO_STAGES = {"fr_intro": [(w, w, *q) for w, q in ROW2.items()], "fr_logo": [(w, w, *q) for w, q in ROW3.items()]}


# ---------------------------------------------------------------- drawings
_K = lambda c, w=8: f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
_hi = lambda x, y, r=11: f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.35:.0f}" fill="#fff" opacity=".55" transform="rotate(25 {x} {y})"/>'
_leaf = lambda x, y, a=0: f'<path d="M{x} {y} q24 -34 58 -22 q-14 34 -58 22Z" fill="{GREEN}" {_K("#1f6b33", 6)} transform="rotate({a} {x} {y})"/>'
def apple(q): return f'<g id="{q}-g"><path d="M0 -46 q2 -26 16 -36" fill="none" {_K("#7a4a22", 9)}/><path d="M0 -44 C-26 -62 -74 -50 -72 2 C-70 48 -34 76 0 62 C34 76 70 48 72 2 C74 -50 26 -62 0 -44Z" fill="#f2453f" {_K("#9c1f26")}/>{_leaf(8, -52)}{_hi(-40, -12)}</g>'
def orange(q): return f'<g id="{q}-g"><circle r="66" fill="#ffa02e" {_K("#c9621a")}/>{_leaf(0, -60)}{_hi(-34, -22)}</g>'
def plum(q): return f'<g id="{q}-g"><ellipse rx="58" ry="64" fill="#9b6bdf" {_K("#5b3299")}/><path d="M6 -60 Q-22 0 6 60" fill="none" {_K("#7a4cc0", 6)}/>{_leaf(0, -58)}{_hi(-34, -20)}</g>'
def carrot(q): return f'<g id="{q}-g"><g transform="rotate(28)"><path d="M0 -40 l-22 -44 M0 -40 v-56 M0 -40 l22 -44" fill="none" {_K("#1f6b33", 20)}/><path d="M0 -40 l-22 -44 M0 -40 v-56 M0 -40 l22 -44" fill="none" {_K("#4fb765", 10)}/><path d="M-34 -36 Q0 -58 34 -36 Q26 34 0 92 Q-26 34 -34 -36Z" fill="#ff8a2e" {_K("#c0561a")}/><path d="M-22 -8 h20 M4 20 h16" fill="none" {_K("#c0561a", 6)}/></g></g>'
def lemon(q): return f'<g id="{q}-g"><g transform="rotate(-18)"><path d="M-84 0 Q-66 -14 -56 -26 C-30 -64 30 -64 56 -26 Q66 -14 84 0 Q66 14 56 26 C30 64 -30 64 -56 26 Q-66 14 -84 0Z" fill="#ffe04a" {_K("#c99a12")}/>{_hi(-26, -20)}</g></g>'
def grapes(q): return f'<g id="{q}-g"><path d="M0 -58 v-30" fill="none" {_K("#7a4a22", 9)}/>{_leaf(4, -66)}' + "".join(f'<circle cx="{x}" cy="{y}" r="25" fill="#8e5fe0" {_K("#4f2b8f", 7)}/><circle cx="{x - 8}" cy="{y - 8}" r="5" fill="#fff" opacity=".7"/>' for x, y in ((-44, -36), (0, -40), (44, -36), (-23, 2), (23, 2), (0, 40))) + '</g>'
def peas(q): return f'<g id="{q}-g"><g transform="rotate(-20)"><path d="M-98 -6 Q0 -66 98 -6 Q0 74 -98 -6Z" fill="#4fb765" {_K("#1f6b33")}/><path d="M-72 -4 Q0 -36 72 -4 Q0 40 -72 -4Z" fill="#2f8a45"/>' + "".join(f'<circle cx="{x}" cy="0" r="{r}" fill="#b8ee7a" {_K("#4f9a35", 5)}/>' for x, r in ((-40, 17), (0, 21), (40, 17))) + '</g></g>'


def basket(q):
    """A wicker basket (drawn in front of Pip: he is inside). Origin: the middle of its foot."""
    d = "M-262 -330 L-206 0 Q0 26 206 0 L262 -330Z"; c, l = "#d9a05a", "#8a5526"
    weave = "".join(f'<path d="M{-250 + 16 * r + k * 74} {-286 + r * 66} q26 -22 52 0" fill="none" {_K("#b87c3a", 11)}/>' for r in range(4) for k in range(7 - (r > 1)))
    return (f'<g id="{q}-g"><ellipse cx="0" cy="8" rx="250" ry="22" fill="#5a2a10" opacity=".18"/><clipPath id="{q}-cp"><path d="{d}"/></clipPath><path d="{d}" fill="{c}" {_K(l, 11)}/><g clip-path="url(#{q}-cp)">{weave}</g>'
            f'<rect x="-284" y="-362" width="568" height="62" rx="31" fill="#e8b671" {_K(l, 11)}/>' + "".join(f'<path d="M{x} -352 l18 42" {_K("#b87c3a", 8)}/>' for x in range(-250, 251, 50))
            + f'<g transform="translate(0 -170)"><circle r="62" fill="#fff" {_K(l, 7)}/><path d="M0 40 C-62 -2 -34 -46 0 -18 C34 -46 62 -2 0 40Z" fill="#ff5b6e"/></g></g>')


_W = {"F": .55, "R": .64, "U": .66, "I": .31, "T": .58, "Y": .62, "E": .56, "N": .66, "D": .66, "S": .56}
COLS = ["#ff4d5e", "#ff8a1f", "#ffcf2e", "#4cc95a", "#2fa8f0", "#a566f0"]
def _word(q, name, text, size, y, cols, ls=.035):
    w = sum(_W[c] for c in text) * size + ls * size * (len(text) - 1); x = -w / 2; out = ""
    t = f'font-family="Baloo" font-weight="800" font-size="{size}" text-anchor="middle" stroke-linejoin="round" paint-order="stroke"'
    for k, c in enumerate(text):
        cx = x + _W[c] * size / 2; x += _W[c] * size + ls * size
        out += (f'<g id="{q}-{name}{k}" class="L{name}"><text x="{cx:.0f}" y="{y + size * .07:.0f}" {t} fill="{INK}" stroke="{INK}" stroke-width="{size * .17:.0f}" opacity=".3">{c}</text>'
                f'<text x="{cx:.0f}" y="{y:.0f}" {t} fill="{cols[k % len(cols)]}" stroke="{INK}" stroke-width="{size * .12:.0f}">{c}</text>'
                f'<text id="{q}-{name}{k}h" class="L{name}h" x="{cx:.0f}" y="{y:.0f}" {t} fill="#ffffff" opacity="0">{c}</text></g>')
    return out


LINE_W = 700
def logo(q):
    """FRUITY (six fruit colours) over FRIENDS (white), a green line under it that draws on."""
    sh = f'<g id="{q}-under" opacity="0"><path d="M{-LINE_W / 2:.0f} 252 H{LINE_W / 2:.0f}" stroke="{INK}" stroke-width="32" stroke-linecap="round"/></g>'
    ln = f'<path id="{q}-line" d="M{-LINE_W / 2:.0f} 250 H{LINE_W / 2:.0f}" stroke="{GREEN}" stroke-width="18" stroke-linecap="round" stroke-dasharray="{LINE_W}" stroke-dashoffset="{LINE_W}"/>'
    return f'{sh}{ln}{_word(q, "g", "FRUITY", 290, -20, COLS)}{_word(q, "e", "FRIENDS", 200, 188, ["#ffffff"])}'


def flash(q): return f'<rect id="{q}-r" x="-700" y="-700" width="3400" height="2600" fill="{CREAM}"/>'
def slice_(q):
    """An orange slice: grown 34 times, its cream middle fills the picture."""
    return f'<g id="{q}-g"><circle r="150" fill="#ff8a1f"/><circle r="134" fill="#fff"/>' + "".join(f'<path d="M0 0 L{124 * math.cos(math.radians(a + 4)):.0f} {124 * math.sin(math.radians(a + 4)):.0f} A124 124 0 0 1 {124 * math.cos(math.radians(a + 41)):.0f} {124 * math.sin(math.radians(a + 41)):.0f}Z" fill="#ffb347"/>' for a in range(0, 360, 45)) + f'<circle r="74" fill="{CREAM}"/></g>'


IN = [(apple, -1), (orange, 1), (plum, -1)]                                                  # they hop into the basket
SKY = [(carrot, 250, 330), (lemon, 610, 250), (grapes, 1320, 250), (peas, 1690, 330)]        # over the friends' heads, clear of the watermark (top left)
SIDE = [(apple, 190, 330), (orange, 1730, 330), (grapes, 175, 620), (lemon, 1745, 620)]      # beside the logo

# ---------------------------------------------------------------- the tune: four bars in C, every note a chord tone (CLAUDE.md)
T1, T2, T3 = "E5:.5 G5:.5 C6:1 G5:.5 E5:.5 G5:1", "F5:.5 A5:.5 C6:1 A5:.5 F5:.5 A5:1", "D6:.5 B5:.5 G5:1 B5:1 D6:1 E6:1 C6:.5 G5:.5 C6:1"
_tune = lambda ch, n, rest=0: dict(BAND, chords=ch, lines=[{"text": " ".join("~" * len(n.split())), "notes": n, "rest": rest}])


def _pop(sel, at, r=-40, what=""): return ("fromto", at, sel, {"scale": 0, "rotation": r, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "duration": .32, "ease": "back.out(2.2)"}, what)
def _up(who, at, q, d=.42): return ("fromto", at, f"#{{p}}{who}_w", {"x": q[0], "y": q[1] + 620}, {"x": q[0], "y": q[1], "duration": d, "ease": "back.out(1.6)"}, f"{who} pops up")
def _bob(sel, at, amp=26): return ("to", at, sel, {"y": f"-={amp}", "duration": .16, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "")


def fruity_intro_shots(cut=True):
    """The four shots, entering on a cut (the iris is a blue and yellow disc: The Animated Zoo's colours)."""
    POP, LAND = .12, .18      # a pop is there ~0.12 s after it starts, a bounce on the ground ~0.18 s: every picture hit lands on its note in the score
    # ---------------- 1. THE BASKET
    fx = [("fromto", 0, "#{p}rays", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 26, "duration": 3.44, "ease": "none"}, "the sun's rays turn"), *_twinkle(.05, 10, 2.6),
          ("fromto", 0, "#{p}bk-g", {"scaleY": 1, "svgOrigin": "0 0"}, {"scaleY": .97, "duration": B / 2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")]
    for k, (_, side) in enumerate(IN):
        t = round(TB(1 + .5 * k) - .46, 3); s = f"#{{p}}in{k}"
        fx += [("fromto", t, s + "_w", {"x": BX + side * 760, "opacity": 1}, {"x": BX + side * 60, "duration": .46, "ease": "none"}, "a fruit hops into the basket"),
               ("fromto", t, s + "-g", {"y": 40, "rotation": 0}, {"keyframes": [{"y": -235, "rotation": side * -120, "duration": .25, "ease": "power2.out"}, {"y": 60, "rotation": side * -220, "duration": .21, "ease": "power2.in"}]}, ""),
               ("to", t + .46, s + "_w", {"opacity": 0, "duration": .01}, ""),
               ("fromto", t + .46, "#{p}bk-g", {"rotation": 0, "svgOrigin": "0 0"}, {"keyframes": [{"rotation": side * -4, "duration": .08}, {"rotation": side * 3, "duration": .1}, {"rotation": 0, "duration": .08}]}, "")]
    j = TB(3)
    fx += [("to", round(j - .22, 3), "#{p}bk-g", {"keyframes": [{"scaleY": .86, "scaleX": 1.06, "duration": .2, "svgOrigin": "0 0"}, {"scaleY": 1.08, "scaleX": .97, "duration": .12}, {"scaleY": 1, "scaleX": 1, "duration": .2}]}, "the basket squeezes"),
           ("fromto", 0, "#{p}pip_w", {"x": BX, "y": PIP1[1]}, {"x": BX, "y": PIP1[1], "duration": .01}, ""),
           ("to", round(j - .06, 3), "#{p}pip_w", {"y": PIP1[1] - PIP_UP, "duration": .4, "ease": "back.out(2.2)"}, "Pip leaps up out of the basket"),
           ARM(round(j + .02, 3), "pip", "l", 112, .25), ARM(round(j + .02, 3), "pip", "r", 112, .25), *_puff_fx(j, "pfb")]
    one = S("fr_intro", (960, 590, 1380), who="", sing=_tune("C", T1), beat="song", tag="INTRO 1: the basket", trans="cut" if cut else "iris", cam2=(960, 545, 1800), hide=["kiko", "nana", "grandma"],
            props=[prop("spk", sparkles, 0, 330), *[prop(f"in{k}", fn, BX + sd * 760, 560, .9, True) for k, (fn, sd) in enumerate(IN)], prop("bk", basket, BX, BY), prop("pfb", puff, BX, 400, hidden=True)], fx=fx)
    one["move"] = {"pip": PIP1}
    # ---------------- 2. THE FRIENDS
    fx = [("fromto", 0, "#{p}rays", {"rotation": 26, "svgOrigin": "0 0"}, {"rotation": 50, "duration": 3.13, "ease": "none"}, ""), *_twinkle(.05, 10, 2.6), *WAVE(0, "pip", "l", bl=B, n=3)]
    for k, w in enumerate(("kiko", "nana", "grandma")):
        fx += [_up(w, round(TB(.5 * k) - .2, 3) if k else 0, ROW2[w]), *_puff_fx(TB(.5 * k), f"pf{k}")] + [LEAP(w, TB(b), 44) for b in (.5 * k + 1, .5 * k + 2) if b <= 3]
    for k, (_, x, y) in enumerate(SKY):
        t = TB(1.5 + .5 * k); fx += [_pop(f"#{{p}}ic{k}-g", round(t - POP, 3), what="fruit and veg pop up" if k == 0 else ""), *_puff_fx(t, f"pg{k}")]
    fx += [LEAP("pip", TB(1), 44), LEAP("pip", TB(2), 44), *[LEAP(w, TB(3.5), 64) for w in ROW2], *[_bob(f"#{{p}}ic{k}-g", TB(3.5), 40) for k in range(4)],
           *[ARM(TB(2.5), w, sd, 125, .25) for w in ("kiko", "nana", "grandma") for sd in "lr"],
           ("fromto", TB(4), "#{p}sw_w", {"opacity": 0}, {"opacity": 1, "duration": .01}, ""),
           ("fromto", TB(4), "#{p}sw-g", {"scale": 0, "rotation": -60, "transformOrigin": "50% 50%"}, {"scale": 34, "rotation": 30, "duration": .31, "ease": "power2.in"}, "an orange slice grows and fills the picture")]
    two = S("fr_intro", (960, 540, 1920), who="", sing=_tune("F", T2), beat="song", tag="INTRO 2: the friends", cam2=(960, 540, 1840),
            props=[prop("spk", sparkles, 0, 330), *[prop(f"ic{k}", fn, x, y, .95) for k, (fn, x, y) in enumerate(SKY)], *[prop(f"pf{k}", puff, ROW2[w][0], 620, hidden=True) for k, w in enumerate(("kiko", "nana", "grandma"))],
                   *[prop(f"pg{k}", puff, x, y, hidden=True) for k, (_, x, y) in enumerate(SKY)], prop("sw", slice_, 960, 520, hidden=True)], fx=fx)
    two["move"] = {w: (ROW2[w][0], ROW2[w][1] + 620, ROW2[w][2]) for w in ("kiko", "nana", "grandma")}
    # ---------------- 3. THE LOGO
    Z = TB(3)                 # FRIENDS lands on the brass + piano + cymbal; the bell, the line and the confetti half a beat later
    fx = [("fromto", 0, "#{p}fx-r", {"opacity": 1}, {"opacity": 0, "duration": TB(0), "ease": "power2.in"}, "out of the flash"),
          ("fromto", 0, "#{p}burst", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 22, "duration": 5.6, "ease": "none"}, "the rays turn"),
          *[("fromto", round(TB(.5 + .4 * k) - LAND, 3), f"#{{p}}logo-g{k}", {"y": -760, "rotation": -18 + 7 * k, "opacity": 0, "transformOrigin": "50% 100%"}, {"y": 0, "rotation": 0, "opacity": 1, "duration": .5, "ease": "bounce.out"}, "a letter drops in") for k in range(6)],
          *[("fromto", TB(.5 + .4 * k), f"#{{p}}logo-g{k}", {"scaleX": 1.2, "scaleY": .76}, {"scaleX": 1, "scaleY": 1, "duration": .32, "ease": "back.out(3)"}, "") for k in range(6)],
          *[("fromto", round(Z - .3 + .012 * k, 3), f"#{{p}}logo-e{k}", {"scale": 2.6, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": .3, "ease": "power3.in"}, "FRIENDS slams in" if k == 0 else "") for k in range(7)],
          *[("fromto", round(Z + .012 * k, 3), f"#{{p}}logo-e{k}", {"scaleX": 1.16, "scaleY": .8}, {"scaleX": 1, "scaleY": 1, "duration": .35, "ease": "elastic.out(1, .4)"}, "") for k in range(7)],
          ("to", TB(3.5), "#{p}logo-under", {"opacity": 1, "duration": .05}, ""), ("to", TB(3.5), "#{p}logo-line", {"strokeDashoffset": 0, "duration": .45, "ease": "power2.out"}, "the line draws on"),
          *_puff_fx(TB(3.5), "pfe"), *_confetti(TB(3.5), "cf"),
          ("fromto", TB(4), "#{p}pip_w", {"x": -260}, {"x": ROW3["pip"][0], "duration": round(TB(5.5) - TB(4), 3), "ease": "none"}, "Pip leaps in"),
          ("fromto", TB(4), "#{p}pip_w", {"y": ROW3["pip"][1]}, {"y": ROW3["pip"][1] - 130, "duration": round((TB(5.5) - TB(4)) / 4, 4), "yoyo": True, "repeat": 3, "ease": "power2.out"}, ""), *WAVE(TB(5.6), "pip", "l", bl=B, n=2)]
    for k, (w, b) in enumerate((("kiko", 4.5), ("grandma", 5), ("nana", 5.5))):
        fx += [_up(w, round(TB(b) - .2, 3), ROW3[w])] + [LEAP(w, TB(c), 36) for c in (b + 1, b + 2) if c <= 7.5]
    fx += [_pop(f"#{{p}}ic{k}-g", round(TB(b) - POP, 3), what="the fruit pops up" if k == 0 else "") for k, b in enumerate((6, 6.5, 7, 7))]
    fx += [*[("fromto", round(TB(4.5) + .06 * k, 3), f"#{{p}}logo-g{k}h", {"opacity": 0}, {"opacity": .85, "duration": .12, "yoyo": True, "repeat": 1}, "a shine runs along the letters" if k == 0 else "") for k in range(6)],
           *[("fromto", round(TB(4.5) + .36 + .06 * k, 3), f"#{{p}}logo-e{k}h", {"opacity": 0}, {"opacity": .5, "duration": .12, "yoyo": True, "repeat": 1}, "") for k in range(7)],
           ("to", TB(7), "#{p}logo_w .Lg", {"y": -30, "duration": .1, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, "the letters do a wave"),
           ("to", round(TB(7) + .3, 3), "#{p}logo_w .Le", {"y": -24, "duration": .1, "ease": "power2.out", "stagger": {"each": .04, "repeat": 1, "yoyo": True}}, ""), *_twinkle(TB(4), 6, 5.4)]
    three = S("fr_logo", (960, 540, 1920), who="", sing=_tune("G C", T3, 1), beat="song", tag="INTRO 3: the logo", cam2=(960, 540, 1880),
              props=[prop("spk", sparkles, 0, 300), prop("logo", logo, *LOGO), *[prop(f"ic{k}", fn, x, y) for k, (fn, x, y) in enumerate(SIDE)], prop("pfe", puff, LOGO[0], LOGO[1] + 200, hidden=True), prop("fx", flash, 0, 0)], fx=fx)
    three["move"] = {**{w: (ROW3[w][0], ROW3[w][1] + 620, ROW3[w][2]) for w in ("kiko", "nana", "grandma")}, "pip": (-260, ROW3["pip"][1], ROW3["pip"][2])}
    # ---------------- 4. THE NAME (the logo is the caption: each word lights up and jumps as Pip says it)
    lit = lambda cue, cls, v, st, what: [("to", cue, f"#{{p}}logo_w .L{cls}", {**v, "ease": "power2.out", "stagger": {"each": st, "repeat": 1, "yoyo": True}}, what),
                                         ("to", cue, f"#{{p}}logo_w .L{cls}h", {"opacity": .8 if cls == "g" else .4, "duration": v["duration"], "stagger": {"each": st, "repeat": 1, "yoyo": True}}, "")]
    fx = [("fromto", 0, "#{p}burst", {"rotation": 22, "svgOrigin": "0 0"}, {"rotation": 30, "duration": 3.0, "ease": "none"}, ""),
          ("fromto", 0, "#{p}logo-under", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), ("fromto", 0, "#{p}logo-line", {"strokeDashoffset": 0}, {"strokeDashoffset": 0, "duration": .01}, ""),
          *lit("w:Fruity", "g", {"y": -34, "duration": .11}, .06, "FRUITY lights up"), *lit("w:Friends!", "e", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .1}, .045, "FRIENDS lights up"),
          *[LEAP(w, "end", 70) for w in ROW3], *[LEAP(w, "end+0.45", 46) for w in ROW3], *[ARM("end", w, sd, 135, .2) for w in ROW3 for sd in "lr"],
          *[_bob(f"#{{p}}ic{k}-g", "end", 40) for k in range(4)], *_puff_fx("end", "pfb"), *_confetti("end", "cf"),
          ("to", "end+0.3", "#{p}logo_w .Lg", {"y": -30, "duration": .1, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, "the letters do a wave"),
          ("to", "end+0.6", "#{p}logo_w .Le", {"y": -24, "duration": .1, "ease": "power2.out", "stagger": {"each": .04, "repeat": 1, "yoyo": True}}, ""), *_twinkle(.05, 6, 2.8)]
    four = S("fr_logo", (960, 540, 1880), "Fruity Friends!", who="pip", tag="INTRO 4: Pip says the name", cam2=(960, 540, 1850), pause=1.0,      # pause: the finish plays out before the next shot
             props=[prop("spk", sparkles, 0, 300), prop("logo", logo, *LOGO), *[prop(f"ic{k}", fn, x, y) for k, (fn, x, y) in enumerate(SIDE)], prop("pfb", puff, LOGO[0], LOGO[1] + 200, hidden=True)], fx=fx)
    four["nocap"] = True
    one["score"] = "score_frintro:score"; one["score_shots"] = 4; one["score_gain"] = .75
    return [one, two, three, four]
