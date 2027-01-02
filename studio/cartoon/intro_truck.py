"""Tiny Truck Town main intro (owner, Jan 1 2027 8:23 PM ET: "make sure the other YouTube channels videos follow the same standards of opening intro and
closing screens [as the] animated zoo").

Built like The Animated Zoo's (intro.py) and Gizmo's (intro_gizmo.py): the same four shots every time, about 15 s, one cut per bar line, the tune shots
only give the timing and the music is ONE score on recorded instruments (score_ttintro.py). Its own tune, its own picture, the town's sky blue, Bolt's red.
  1. BOLT ARRIVES (bar 1). The town square in the morning: Bolt rolls in, beeps three times, his two roof lights come on.
  2. THE TOWN (bar 2). His friends pop up along the road, one per half beat, each in a puff: Dot, Minty, the two children, Tess, Rosie; everybody
     bobs; a ring of yellow light grows out of Bolt's roof light and fills the picture.
  3. THE LOGO (bars 3-4). Out of the flash: turning rays, TINY TRUCK drops in letter by letter, TOWN slams in on its road sign, confetti, Dot and Minty
     roll in under the name, Bolt rolls in beside it, the letters do a wave.
  4. THE NAME. Bolt says "Tiny Truck Town!" and each word of the logo lights up as he says it (no caption: the logo is the caption); a last jump.
It goes right after the hook and as the last four shots (the closing screen):
    from intro_truck import TRUCK_INTRO_STAGES, truck_intro_shots
    STAGES = {..., **TRUCK_INTRO_STAGES}          # before Kit(STAGES)
    SHOTS = [<hook shots>, *truck_intro_shots(), <the rest>, *truck_intro_shots(close=True)]
Never in a Short, never on another channel. Change the intro HERE only.
"""
import math
import art
import art_truck as T
from kit import S, prop
from intro import sparkles, puff, rings, confetti, _puff_fx, _twinkle, _confetti, _plus, B, TB, BAND

NAVY = T.NAVY; RED = T.RED; YEL = T.HOOK; LIGHT = "#fff7d0"
KIND = {"bolt": "bolt", "dot": "dot", "minty": "minty", "rosie": "rosie", "kid_a": "kid_a", "kid_b": "kid_b", "tess": "tess"}
POP_ORDER = ["dot", "kid_a", "minty", "kid_b", "tess", "rosie"]
TOWN = [("kid_a", "kid_a", 560, 858, .68), ("kid_b", "kid_b", 1490, 858, .68), ("tess", "tess", 1335, 852, .74),
        ("dot", "dot", 395, 944, .60), ("minty", "minty", 750, 944, .60), ("bolt", "bolt", 1150, 952, .58), ("rosie", "rosie", 1700, 944, .46)]
LOGO_ST = [("dot", "dot", 420, 968, .52), ("minty", "minty", 830, 968, .52), ("bolt", "bolt", 1560, 974, .66)]
LOGO = (800, 360)
BX, BY, BS = 890, 946, .84            # Bolt alone in shot 1
LAMP = lambda x, y, s: (round(x + 112 * s), round(y - 486 * s))


# the one call to action of the channel (Noelson's card answer, Jan 1 2027 8:26 PM ET: "Yes, same as the Zoo"): Bolt's last shot before the closing screen; never in a title, description or thumbnail
TRUCK_SUBSCRIBE_LINE = "Thank you, friends! If you like Tiny Truck Town, don't forget to like and subscribe. See you next time!"


def bg_logo(p):
    """The logo card: the town's sky with slow turning rays, green hills, the road; the confetti is drawn here (behind the logo and the cars)."""
    far = (f'<defs><radialGradient id="{p}_g" cx="44%" cy="36%" r="70%"><stop offset="0" stop-color="#d9f5ff"/><stop offset=".55" stop-color="{T.SKY[0]}"/><stop offset="1" stop-color="#4fb6f2"/></radialGradient></defs>'
           f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}_g)"/>')
    wedges = "".join(f'<path d="M0 0 L{2600 * math.cos(math.radians(a)):.0f} {2600 * math.sin(math.radians(a)):.0f} '
                     f'L{2600 * math.cos(math.radians(a + 9)):.0f} {2600 * math.sin(math.radians(a + 9)):.0f}Z" fill="#ffffff" opacity=".22"/>' for a in range(0, 360, 18))
    far += f'<g transform="translate({LOGO[0]} {LOGO[1]})"><g id="{p}_burst">{wedges}</g></g>'
    near = T._hills(800, "#a5dd8c", 20) + T._hills(840, "#7ccb73") + T._road()
    near += f'<g id="{p}_cfw" transform="translate({LOGO[0]} 520)" opacity="0">{confetti(p + "_cf")}</g>'
    return far, "", near


art.BG["tt_intro"] = T.bg_town; art.PLACE["tt_intro"] = "the town square (Tiny Truck Town's main intro)"
art.BG["tt_logo"] = bg_logo; art.PLACE["tt_logo"] = "the logo (Tiny Truck Town's main intro)"
TRUCK_INTRO_STAGES = {"tt_intro": TOWN, "tt_logo": LOGO_ST}

_W = {"T": .556, "I": .305, "N": .679, "Y": .574, "R": .609, "U": .664, "C": .571, "K": .615, "O": .703, "W": .863}
COLS = [RED, YEL, "#37b26a", "#ff7fb0"]


def _word(q, name, text, size, y, cols, ls=.03, gap=.30, ink=NAVY):
    ws = [_W.get(c, gap) * size for c in text]; w = sum(ws) + ls * size * (len(text) - 1); x = -w / 2; out = ""; k = 0
    t = f'font-family="Baloo" font-weight="800" font-size="{size}" text-anchor="middle" stroke-linejoin="round" paint-order="stroke"'
    for c, cw in zip(text, ws):
        cx = x + cw / 2; x += cw + ls * size
        if c == " ": continue
        out += (f'<g id="{q}-{name}{k}" class="L{name}"><text x="{cx:.0f}" y="{y + size * .06:.0f}" {t} fill="{ink}" stroke="{ink}" stroke-width="{size * .2:.0f}" opacity=".3">{c}</text>'
                f'<text x="{cx:.0f}" y="{y:.0f}" {t} fill="#ffffff" stroke="#ffffff" stroke-width="{size * .24:.0f}">{c}</text>'
                f'<text x="{cx:.0f}" y="{y:.0f}" {t} fill="{cols[k % len(cols)]}" stroke="{ink}" stroke-width="{size * .11:.0f}">{c}</text>'
                f'<text id="{q}-{name}{k}h" class="L{name}h" x="{cx:.0f}" y="{y:.0f}" {t} fill="#ffffff" opacity="0">{c}</text></g>')
        k += 1
    return out


def logo(q):
    """TINY TRUCK over TOWN on a red road sign. Origin: between the two words. Classes: g1 = TINY (0-3), g2 = TRUCK (4-8), e = TOWN."""
    top = _word(q, "g", "TINY TRUCK", 214, -14, COLS)
    for k in range(9): top = top.replace(f'id="{q}-g{k}" class="Lg"', f'id="{q}-g{k}" class="Lg L{"a" if k < 4 else "b"}"').replace(f'id="{q}-g{k}h" class="Lgh"', f'id="{q}-g{k}h" class="Lgh L{"a" if k < 4 else "b"}h"')
    sign = (f'<g id="{q}-sign"><rect x="-370" y="34" width="740" height="226" rx="52" fill="{NAVY}" opacity=".28" transform="translate(0 12)"/><rect x="-370" y="34" width="740" height="226" rx="52" fill="#fff"/>'
            f'<rect x="-354" y="50" width="708" height="194" rx="40" fill="{RED}"/><rect x="-336" y="68" width="672" height="158" rx="28" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="26 18" opacity=".85"/>'
            + "".join(f'<circle cx="{x}" cy="147" r="15" fill="{NAVY}" stroke="#fff" stroke-width="6"/>' for x in (-296, 296)) + '</g>')
    return f'{sign}{_word(q, "e", "TOWN", 180, 206, ["#ffffff"], ink="#8a1a14").replace(chr(34) + "#ffffff" + chr(34) + " stroke=" + chr(34) + "#ffffff", chr(34) + "none" + chr(34) + " stroke=" + chr(34) + "none")}{top}'


def flash(q): return f'<rect id="{q}-r" x="-700" y="-700" width="3400" height="2600" fill="{LIGHT}"/>'
def ringwipe(q): return f'<g id="{q}-g"><circle r="100" fill="{LIGHT}"/></g>'


# ---------------------------------------------------------------- the tune: four bars in C, every note a chord tone (CLAUDE.md)
TUNE1 = dict(BAND, chords="C", lines=[{"text": "~ ~ ~ ~ ~ ~", "notes": "E5:.5 G5:.5 E5:.5 C5:.5 G5:1 C6:1", "rest": 0}])
TUNE2 = dict(BAND, chords="F", lines=[{"text": "~ ~ ~ ~ ~ ~", "notes": "F5:.5 A5:.5 F5:.5 C5:.5 A5:1 C6:1", "rest": 0}])
TUNE3 = dict(BAND, chords="G C", lines=[{"text": "~ ~ ~ ~ ~ ~ ~ ~ ~ ~", "notes": "D5:.5 G5:.5 B5:.5 G5:.5 B5:1 D6:1 C6:.5 G5:.5 E5:1 C6:1", "rest": 1}])


# ---------------------------------------------------------------- effects
def _bob(who, at, amp=34): return ("to", at, f"#{{p}}{who}-body", {"y": f"-={amp}", "duration": .16, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "")
def _hop(who, at, amp=46): return ("to", at, f"#{{p}}{who}", {"y": f"-={amp}", "duration": .18, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "")
def _horn(at): return ("to", at, "#{p}bolt-horn", {"keyframes": [{"opacity": 1, "scale": .6, "transformOrigin": "0% 50%", "duration": .01}, {"opacity": 0, "scale": 1.15, "duration": .28, "ease": "power1.in"}]}, "Bolt beeps")      # "to" with keyframes: a fromTo shows its start state from the first frame of the shot
def _mirrors(at, n=2): return [("to", at, f"#{{p}}bolt-m{k}", {"rotation": a, "transformOrigin": o, "duration": .15, "yoyo": True, "repeat": 2 * n - 1}, "") for k, a, o in (("l", 24, "100% 60%"), ("r", -24, "0% 60%"))]
def _lamps(at, hold): return [("to", at, f"#{{p}}bolt-glow{k}", {"keyframes": [{"opacity": 1, "duration": .12}, {"opacity": 1, "duration": hold}, {"opacity": 0, "duration": .25}]}, "his roof lights come on" if k == "L" else "") for k in "LR"]


def _roll(who, x0, x1, y, s, at, d, what=""):
    """From outside the picture to its place; the wheels turn as far as it rolls."""
    kind = KIND[who]; r = 72 if kind in ("bolt", "rosie") else 54; turn = round((x1 - x0) / (2 * math.pi * r * s) * 360)
    return [("fromto", at, f"#{{p}}{who}_w", {"x": x0, "y": y}, {"x": x1, "y": y, "duration": d, "ease": "power2.out"}, what)] + \
           [("fromto", at, f"#{{p}}{who}-w{k}", {"rotation": 0, "svgOrigin": T.WHEELS[kind][k]}, {"rotation": turn, "duration": d, "ease": "power2.out"}, "") for k in (0, 1)]


def _arms(at, who, hold):
    return [("to", at, f"#{{p}}{who}-a{k}", {"keyframes": [{"rotation": a, "svgOrigin": o, "duration": .22}, {"rotation": a, "svgOrigin": o, "duration": hold}, {"rotation": 0, "svgOrigin": o, "duration": .25}]}, "") for k, a, o in (("l", 112, "-44 -196"), ("r", -112, "44 -196"))]


def _rings(at, n=3):
    return [("to", _plus(at, .16 * k), f"#{{p}}rg-r{k}", {"keyframes": [{"scale": .3, "opacity": .9, "transformOrigin": "50% 50%", "duration": .01}, {"scale": 3.0, "opacity": 0, "duration": .9, "ease": "power1.out"}]},
             "light rings run out from his lights" if k == 0 else "") for k in range(n)]


def truck_intro_shots(close=False):
    """close=True: the same four shots as the closing screen (enters on a cut)."""
    LAND, POP = .18, .12      # a bounce reaches the ground ~0.18 s after it starts, a pop ~0.12 s: every picture hit lands on its note in the score
    # ---------------- 1. BOLT ARRIVES
    lx, ly = LAMP(BX, BY, BS)
    f1 = [*_twinkle(.05, 8, 2.6), *_roll("bolt", -420, BX, BY, BS, .02, round(TB(1) - .02, 3), "Bolt rolls into the town square"),
          _horn(TB(1)), _horn(TB(1.5)), _horn(TB(2)), _bob("bolt", TB(1), 20), _bob("bolt", TB(1.5), 20), _bob("bolt", TB(2), 20), *_mirrors(TB(2.4)),
          *_lamps(TB(3), .8), *_rings(TB(3)), *_puff_fx(TB(3), "pfb")]
    a = S("tt_intro", (960, 660, 1560), who="", sing=TUNE1, beat="song", tag="INTRO 1: Bolt arrives", trans="cut" if close else "iris", cam2=(960, 640, 1440), hide=[w for w in KIND if w != "bolt"],
          actors=[("bolt", "bolt", BX, BY, BS)], props=[prop("spk", sparkles, 110, 130), prop("rg", rings, lx, ly), prop("pfb", puff, lx, ly, hidden=True)], fx=f1)
    a["move"] = {"bolt": (-420, BY, BS)}
    # ---------------- 2. THE TOWN
    pos = {n: (x, y, s) for n, _, x, y, s in TOWN}; lx2, ly2 = LAMP(*pos["bolt"]); f2 = [*_twinkle(.05, 8, 2.6)]
    for k, w in enumerate(POP_ORDER):
        f2 += [("fromto", round(TB(k * .5) - POP, 3), f"#{{p}}{w}_w", {"x": pos[w][0], "y": pos[w][1] + 90}, {"x": pos[w][0], "y": pos[w][1], "duration": .34, "ease": "back.out(3)"}, "a friend pops up" if k == 0 else ""), ("fromto", round(TB(k * .5) - POP, 3), f"#{{p}}{w}_w", {"opacity": 0}, {"opacity": 1, "duration": .08}, ""), *_puff_fx(TB(k * .5), f"pf{k}")]
        f2 += [_bob(w, TB(b)) for b in (k * .5 + 1,) if b <= 3]
    f2 += [_bob("bolt", TB(b), 20) for b in range(4)] + [_hop(w, TB(3.5), 50) for w in POP_ORDER]
    for w in ("kid_a", "kid_b", "tess"): f2 += _arms(TB(2.5), w, .7)
    f2 += [*_lamps(TB(3), .9), *_rings(TB(3.5), 2), ("fromto", TB(4), "#{p}sw_w", {"opacity": 0}, {"opacity": 1, "duration": .01}, ""),
           ("fromto", TB(4), "#{p}sw-g", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 34, "duration": .31, "ease": "power2.in"}, "a ring of light grows out of his roof lights and fills the picture")]
    b = S("tt_intro", (960, 600, 1900), who="", sing=TUNE2, beat="song", tag="INTRO 2: the town", cam2=(960, 610, 1820),
          props=[prop("spk", sparkles, 110, 130), prop("rg", rings, lx2, ly2), *[prop(f"pf{k}", puff, pos[w][0], pos[w][1] - 150, hidden=True) for k, w in enumerate(POP_ORDER)], prop("sw", ringwipe, lx2, ly2, hidden=True)], fx=f2)
    # ---------------- 3. THE LOGO
    Z = TB(3); lp = {n: (x, y, s) for n, _, x, y, s in LOGO_ST}
    f3 = [("fromto", 0, "#{p}fx-r", {"opacity": 1}, {"opacity": 0, "duration": TB(0), "ease": "power2.in"}, "out of the flash"),
          ("fromto", 0, "#{p}burst", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 22, "duration": 5.6, "ease": "none"}, "the rays turn")]
    for k in range(9):
        t = TB(.5 + .25 * k)
        f3 += [("fromto", round(t - LAND, 3), f"#{{p}}logo-g{k}", {"y": -700, "rotation": -16 + 4 * k, "opacity": 0, "transformOrigin": "50% 100%"}, {"y": 0, "rotation": 0, "opacity": 1, "duration": .5, "ease": "bounce.out"}, "a letter drops in"),
               ("fromto", round(t, 3), f"#{{p}}logo-g{k}", {"scaleX": 1.2, "scaleY": .76}, {"scaleX": 1, "scaleY": 1, "duration": .32, "ease": "back.out(3)"}, "")]
    slam = ["#{p}logo-sign"] + [f"#{{p}}logo-e{k}" for k in range(4)]
    f3 += [("fromto", round(Z - .3, 3), q, {"scale": 2.4, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": .3, "ease": "power3.in"}, "TOWN slams in on its sign" if k == 0 else "") for k, q in enumerate(slam)]
    f3 += [("fromto", round(Z + .01, 3), q, {"scaleX": 1.12, "scaleY": .84}, {"scaleX": 1, "scaleY": 1, "duration": .35, "ease": "elastic.out(1, .4)"}, "") for q in slam]
    f3 += [*_puff_fx(TB(3.5), "pfe"), *_confetti(TB(3.5), "cf"),
           *_roll("bolt", 2480, lp["bolt"][0], lp["bolt"][1], lp["bolt"][2], TB(4), round(1.6 * B, 3), "Bolt rolls in beside the name"),
           *_roll("minty", -700, lp["minty"][0], lp["minty"][1], lp["minty"][2], TB(4), round(2 * B, 3), "Minty and Dot roll in"), *_roll("dot", -1110, lp["dot"][0], lp["dot"][1], lp["dot"][2], TB(4), round(2 * B, 3)),
           *_lamps(TB(5.6), 1.2), _horn(TB(6)), _horn(TB(6.5)), *_mirrors(TB(6)), _bob("dot", TB(6.5)), _bob("minty", TB(7)), _bob("bolt", TB(6), 20),
           *[("fromto", round(TB(4.5) + .05 * k, 3), f"#{{p}}logo-g{k}h", {"opacity": 0}, {"opacity": .85, "duration": .12, "yoyo": True, "repeat": 1}, "a shine runs along the letters" if k == 0 else "") for k in range(9)],
           ("to", TB(7), "#{p}logo_w .Lg", {"y": -30, "duration": .1, "ease": "power2.out", "stagger": {"each": .045, "repeat": 1, "yoyo": True}}, "the letters do a wave"),
           ("to", round(TB(7) + .4, 3), "#{p}logo_w .Le", {"y": -18, "duration": .1, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, ""), *_twinkle(TB(4), 6, 5.4)]
    c = S("tt_logo", (960, 540, 1920), who="", sing=TUNE3, beat="song", tag="INTRO 3: the logo", cam2=(960, 540, 1880),
          props=[prop("spk", sparkles, 0, 120), prop("logo", logo, *LOGO), prop("pfe", puff, LOGO[0], LOGO[1] + 150, hidden=True), prop("fx", flash, 0, 0)], fx=f3)
    c["move"] = {"bolt": (2480, lp["bolt"][1], lp["bolt"][2]), "minty": (-700, lp["minty"][1], lp["minty"][2]), "dot": (-1110, lp["dot"][1], lp["dot"][2])}
    # ---------------- 4. THE NAME
    lit = lambda cue, cls, what: [("to", cue, f"#{{p}}logo_w .L{cls}", {"y": -32, "duration": .11, "ease": "power2.out", "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, what),
                                  ("to", cue, f"#{{p}}logo_w .L{cls}h", {"opacity": .8, "duration": .11, "stagger": {"each": .05, "repeat": 1, "yoyo": True}}, "")]
    f4 = [("fromto", 0, "#{p}burst", {"rotation": 22, "svgOrigin": "0 0"}, {"rotation": 30, "duration": 3.0, "ease": "none"}, ""),
          *lit("w:Tiny", "a", "TINY lights up"), *lit("w:Truck", "b", "TRUCK lights up"), *lit("w:Town!", "e", "TOWN lights up"),
          *[_hop(w, "end", 50) for w in ("dot", "minty")], _hop("bolt", "end", 40), *[_hop(w, "end+0.45", 34) for w in ("dot", "minty")], *_lamps("end", .7), _horn("end"), _horn("end+0.32"),
          *_puff_fx("end", "pfb"), *_confetti("end", "cf"), ("to", "end+0.3", "#{p}logo_w .Lg", {"y": -28, "duration": .1, "ease": "power2.out", "stagger": {"each": .045, "repeat": 1, "yoyo": True}}, "the letters do a wave"), *_twinkle(.05, 6, 2.8)]
    d = S("tt_logo", (960, 540, 1880), "Tiny Truck Town!", who="bolt", tag="INTRO 4: Bolt says the name", cam2=(960, 540, 1850), pause=1.0,
          props=[prop("spk", sparkles, 0, 120), prop("logo", logo, *LOGO), prop("pfb", puff, *LAMP(*lp["bolt"]), hidden=True)], fx=f4)
    d["nocap"] = True      # the logo's own words light up in sync with the voice
    a["score"] = "score_ttintro:score"; a["score_shots"] = 4; a["score_gain"] = 0.75
    return [a, b, c, d]
