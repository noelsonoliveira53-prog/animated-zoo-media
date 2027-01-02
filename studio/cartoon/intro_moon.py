"""Moonbeam Bedtime main intro (owner, Jan 1 2027 8:23 PM: "make sure the other YouTube channels videos follow the same standards of opening intro and
closing screens and animated zoo").

The Animated Zoo's four-shot shape (intro.py), about 15 s, its own lullaby (score_msintro.py), made for bedtime: everything fades, floats or glows.
No pops, no confetti, no flash, no drums, nothing fast (docs/KIDS_SONGS_RUN.md "moon").
  1. THE STARS (bar 1). The cloud land at night: the stars light up one after the other, Luna floats down with her lantern.
  2. THE FRIENDS (bar 2). Bibi and Bo rise softly out of the clouds beside her, the moon and the lantern glow brighter.
  3. THE NAME IN THE SKY (bars 3-4). Moonbeam fades in letter by letter, Bedtime under it; the three friends sit on the clouds below.
  4. Luna says "Moonbeam Bedtime." and each word glows as she says it (no caption: the logo is the caption).
closing=True (the end of a video): Bibi and Bo are asleep already, and Luna closes her eyes after the name.
Use, in every video of the channel:
    from intro_moon import MOON_INTRO_STAGES, moon_intro_shots, MOON_SUBSCRIBE_LINE
    STAGES = {..., **MOON_INTRO_STAGES}        # before Kit(STAGES)
    SHOTS = [<hook>, *moon_intro_shots(), <the song>, <Luna says MOON_SUBSCRIBE_LINE>, *moon_intro_shots(closing=True)]
Preview alone: `python3 toon.py msintro`. Change the intro HERE only.
"""
import art
import art_moon as M
from art_moon import CREAM, MOON, NIGHT0
from kit import S, prop
from intro import TB, BAND
from intro_bloop import word

MOON_SUBSCRIBE_LINE = "Thank you, friends. If you like Moonbeam Bedtime, don't forget to like and subscribe. Goodnight, little one. Sweet dreams."      # owner's choice, Jan 1 2027 8:26 PM: "Yes, same as the Zoo"
LOGO = (860, 360); LN = "#2a2160"
FR = ["bibi", "bo"]
POS = {"ms_sky": {"bibi": (560, 975, .9), "luna": (950, 975, 1.0), "bo": (1340, 975, .9)}, "ms_logo": {"bibi": (430, 1010, .72), "luna": (860, 1010, .8), "bo": (1290, 1010, .72)}}


def bg_logo(p):
    """The name card: a deep violet night, small stars at the edges, the sleeping moon at the right, clouds along the bottom. Nothing sits behind the letters."""
    far = (M.grad(p + "s", NIGHT0, "#332a80", "#5f4cb0", "#a183d2") + f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}s)"/>' + M.stars(p, ((110, 190, .9), (70, 470, .8), (270, 690, .9), (1480, 720, .8), (1840, 560, 1.0), (1560, 590, .9), (640, 90, .7), (1180, 80, .8)), 33, 46)
           + M.moon(p, 1720, 230, 112) + "".join(M.cloud(x, y, s, "#7a68c4", .7) for x, y, s in ((-60, 800, 1.5), (520, 830, 1.3), (1180, 820, 1.4), (1850, 800, 1.6))))
    mid = "".join(M.cloud(x, y, s, "#a58fdf") for x, y, s in ((-300, 930, 1.7), (260, 920, 1.6), (860, 935, 1.7), (1480, 920, 1.6), (2100, 930, 1.7))) + '<rect x="-600" y="930" width="3120" height="900" fill="#a58fdf"/>'
    near = "".join(M.cloud(x, y, s, "#e6dbfb") for x, y, s in ((-420, 1030, 2.0), (140, 1040, 1.8), (700, 1030, 2.0), (1280, 1040, 1.9), (1860, 1030, 2.0))) + '<rect x="-600" y="1025" width="3120" height="1100" fill="#e6dbfb"/>'
    return far, mid, near


art.BG["ms_sky"] = M.bg_mcloud; art.PLACE["ms_sky"] = "the cloud land (Moonbeam's main intro)"
art.BG["ms_logo"] = bg_logo; art.PLACE["ms_logo"] = "the name in the sky (Moonbeam's main intro)"
MOON_INTRO_STAGES = {pl: [(w, w, *POS[pl][w]) for w in ("bibi", "luna", "bo")] for pl in POS}


def logo(q):
    """Moonbeam in cream over Bedtime in moon yellow. Origin: between the two words."""
    return word(q, "m", list("Moonbeam"), 250, 0, [CREAM], LN) + word(q, "b", list("Bedtime"), 185, 190, [MOON], LN, ow=.14)


# ---------------------------------------------------------------- the lullaby: C | F | G C, half-time (score_msintro.py plays it)
TUNE1 = dict(BAND, chords="C", lines=[{"text": "~ ~ ~", "notes": "G4:1 C5:1 E5:2", "rest": 0}])
TUNE2 = dict(BAND, chords="F", lines=[{"text": "~ ~ ~", "notes": "F5:1 C5:1 A4:2", "rest": 0}])
TUNE3 = dict(BAND, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 G5:2 E5:2 C5:2", "rest": 1}])

_star = lambda k, at: ("fromto", at, "#{p}tw%d" % k, {"opacity": .1, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1.35, "duration": 1.1, "ease": "sine.out"}, "a star lights up")
_glow = lambda a, b, d=2.4: ("fromto", 0, "#{p}luna-glow", {"opacity": a}, {"opacity": b, "duration": d, "ease": "sine.inOut"}, "the lantern glows")
_cap = ("fromto", 0, "#{p}luna-cap", {"rotation": -3, "svgOrigin": "84 -404"}, {"rotation": 6, "duration": 1.67, "yoyo": True, "repeat": 5, "ease": "sine.inOut"})
_moon = lambda a, b, d=2.6: ("fromto", 0, "#{p}moon", {"scale": a, "transformOrigin": "50% 50%"}, {"scale": b, "duration": d, "ease": "sine.inOut"}, "the moon glows")
_rock = lambda who, deg=2.0: ("fromto", 0, "#{p}" + who, {"rotation": -deg, "svgOrigin": "0 0"}, {"rotation": deg, "duration": 1.25, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, f"{who} rocks")
_zz = [("fromto", .8 + .5 * k, "#{p}zz-z%d" % k, {"opacity": 0, "y": 24}, {"opacity": .95, "y": -8, "duration": 1.2, "ease": "sine.out"}, "a soft z") for k in range(3)]


def moon_intro_shots(closing=False):
    sleep = [("asleep", 0, w) for w in FR] if closing else []
    # ---------------- 1. THE STARS
    x, y, s = POS["ms_sky"]["luna"]
    fx = [*[_star(k, round(TB(.5 * n) - .1, 3)) for n, k in enumerate((0, 1, 2, 3, 5, 4))], ("fromto", 0, "#{p}luna_w", {"y": y - 760}, {"y": y, "duration": round(TB(3.5), 3), "ease": "sine.out"}, "Luna floats down"),
          *[("fromto", 0, "#{p}luna-w" + w, {"rotation": a * 4, "svgOrigin": f"{-a * 100} -185"}, {"rotation": a * 26, "duration": .5, "yoyo": True, "repeat": 4, "ease": "sine.inOut"}, "") for w, a in (("l", 1), ("r", -1))],
          _glow(.5, .9), _cap, _moon(.8, 1.0)]
    one = S("ms_sky", (980, 500, 1620), who="", sing=TUNE1, beat="song", tag="INTRO 1: the stars light up", trans="fade", cam2=(960, 560, 1720), hide=FR, fx=fx)
    one["move"] = {"luna": (x, y - 760, s)}
    # ---------------- 2. THE FRIENDS
    fx = [*[("fromto", round(TB(b) - .3, 3), "#{p}%s_w" % w, {"x": POS["ms_sky"][w][0], "y": POS["ms_sky"][w][1] + 560}, {"x": POS["ms_sky"][w][0], "y": POS["ms_sky"][w][1], "duration": 1.15, "ease": "sine.out"}, f"{w} rises out of the clouds") for w, b in (("bibi", 0), ("bo", 1))],
          _glow(.9, 1.0), _cap, _moon(1.0, 1.25), _rock("luna", 1.6), *sleep, *[_star(k, round(TB(b), 3)) for k, b in ((6, 1), (7, 2))]]
    two = S("ms_sky", (950, 560, 1720), who="", sing=TUNE2, beat="song", tag="INTRO 2: the friends", trans="fade", cam2=(950, 590, 1600), fx=fx)
    two["move"] = {w: (POS["ms_sky"][w][0], POS["ms_sky"][w][1] + 560, .9) for w in FR}
    # ---------------- 3. THE NAME IN THE SKY
    fx = [*[("fromto", round(TB(.45 * k) - .1, 3), "#{p}logo-m%d" % k, {"opacity": 0, "y": 26}, {"opacity": 1, "y": 0, "duration": .8, "ease": "sine.out"}, "a letter appears") for k in range(8)],
          *[("fromto", round(TB(4) - .1 + .07 * k, 3), "#{p}logo-b%d" % k, {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "duration": .8, "ease": "sine.out"}, "Bedtime appears" if k == 0 else "") for k in range(7)],
          *[_star(k, round(TB(b), 3)) for k, b in ((0, 1), (4, 2), (1, 3), (5, 5), (2, 6), (3, 7))], _glow(.8, 1.0), _cap, _moon(.95, 1.15, 5.0), _rock("luna", 1.4), *([] if closing else [_rock("bibi"), _rock("bo", -2.0)]), *sleep]
    three = S("ms_logo", (960, 540, 1900), who="", sing=TUNE3, beat="song", tag="INTRO 3: the name in the sky", trans="fade", cam2=(960, 540, 1850), props=[prop("logo", logo, *LOGO)], fx=fx)
    # ---------------- 4. LUNA SAYS IT
    light = lambda cue, n, w: [("to", cue, ",".join("#{p}logo-%s%dh" % (w, k) for k in range(n)), {"opacity": .75, "duration": .45, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the word glows"),
                               ("to", cue, ",".join("#{p}logo-%s%d" % (w, k) for k in range(n)), {"y": -10, "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "")]
    fx = [*light("w:Moonbeam", 8, "m"), *light("w:Bedtime.", 7, "b"), ("fromto", 0, "#{p}luna-glow", {"opacity": 1}, {"opacity": .6, "duration": 3.2, "ease": "sine.inOut"}, "the lantern dims a little"), _cap, _moon(1.15, 1.25, 3.0),
          *([("drowse", "end+0.2", "luna")] + _zz if closing else [_rock("bibi"), _rock("bo", -2.0), _star(4, .4), _star(1, 1.2)]), *sleep]
    four = S("ms_logo", (960, 540, 1850), "Moonbeam Bedtime.", who="luna", tag="INTRO 4: Luna says the name", trans="fade", cam2=(960, 540, 1820), pause=1.3, props=[prop("logo", logo, *LOGO)] + ([prop("zz", M.zzz, 1400, 640, .5)] if closing else []), fx=fx)
    four["nocap"] = True      # the logo is the caption
    one["score"] = "score_msintro:score"; one["score_shots"] = 4; one["score_gain"] = .75
    return [one, two, three, four]
