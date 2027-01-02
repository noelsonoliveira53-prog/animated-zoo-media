"""gc_ep31: "Why Do Stars Twinkle?" - Gizmo Explains cartoon explainer (daily run Jan 1 2027, session_014CFVfZK2xm5sEcFdqQQAFM).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, Gizmo and Pal talking, ONE quiz at the end, the goodbye, Gizmo's main intro.

The story: on the night hill Pal is making a star map, but the brightest star keeps flickering and her drawing comes out scribbly. Part 1 (the long
trip): stars are so far away we see them as tiny points of light; the light crosses space in a straight line, then passes through Earth's air; air
can bend light (a car far down a hot road looks wavy). Part 2 (how the air bends it): at the bench a finger in a glass of water looks as if it has
jumped to the side; the air has warmer and cooler parts, warm air bends light less and cool air more, so starlight takes a zig-zag path, the air
wobbles, some light reaches the eye and some is bent away, and the star seems to disappear for a moment: the twinkle; astronomers call it
scintillation. Part 3 (no air, more air, a planet): up in Gizmo's little rocket, above the air, the stars shine steadily (as astronauts see them);
back on the hill the stars low near the hills twinkle more (their light crosses more air); a planet shines steadily (closer to Earth, a tiny disk
whose zigs and zags cancel out). Three kinds of problem: a star that seems to blink, air you cannot see, a light that will not twinkle.
Nobody is in danger; what a child could copy is looking at the stars and dipping a finger in a glass of water.

FACTS, read at the source on Jan 1 2027 about 5:10 PM ET by the page reader:
 [C]  Space.com, "Why do stars twinkle?" (Colin Stuart, quoting Ryan French, UCL): "Because stars are so far away, we see them as tiny points of light in
      the night sky."  "On the way to our eyes, this light from distant stars encounters Earth's atmosphere"  "it passes through layers of wobbling air
      before reaching our eyes, causing it to twinkle,"  "Stars will twinkle more if their starlight travels through more air before reaching our eyes,"
      "stars near the horizon appear to twinkle more"  "In space, high above the atmosphere, stars don't twinkle at all."  "Unlike stars, planets are not
      point sources in the sky, but have width," "This is because they are far closer to us."
 [H]  Hong Kong Observatory, "Why do stars twinkle?" (LEE Boon-ying): "What distorts the light coming from a star is temperature variations in the air."
      "Warm air bends light less, while cool air bends more"  "When it is scattered away from us, the star seems to disappear for a moment."  "on a hot
      day, you may notice the shimmering waves (thermals) that come off a heated road and make a distant car appear wavy."  "no astronaut while
      traveling in space has reported seeing stars twinkling"
 [E]  EarthSky, "Why do stars twinkle, but planets don't?" (Deborah Byrd): "by the various temperature and density layers in Earth's atmosphere"
      "the light traveling a zig-zag path to our eyes"  "Planets shine more steadily because they're closer to Earth"  "appear not as pinpoints, but as
      tiny disks in our sky"  "The zigs and zags of light from a planetary disk cancel each other out"  "in the direction of any horizon, you're looking
      through more atmosphere"  "Astronomers use the term "scintillation" to describe the twinkling of stars."
 [S]  NASA StarChild, "Why do stars twinkle?": "causes the starlight to get slightly bent as it travels from the distant star through the atmosphere down
      to us on the ground."  "some of the light reaches us directly and some gets bent slightly away"  "To our eyes, this makes the star seem to twinkle."
      "there is a lot more atmosphere between you and a star near the horizon"  "Stars also do not blink their eyes (they don't have any!)"
 [D]  Washington State University, Ask Dr. Universe, "Why do stars blink?": "Out in space, astronauts don't see stars twinkle."  "To see refraction in
      action, dip your finger or paw in water. It will look like your finger is disconnected."
 NOT said (left out): what a star is made of, how far away a star is, star colours changing (only for some stars; left out for time), that the Sun is
 a star. Story, not facts: the robots, the star map, the rocket ride, the light drawn as a yellow line.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep02 as A2    # gspace, the small rocket
import art_gc_ep10          # gnight
import art_gc_ep23 as A23   # Pal
import art_gc_ep31 as A     # this story's props
from kit import Kit, prop, W
import kit as _kit
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (gc_ep23's helper, as in gc_ep29/30): fy kept between .2 and .78, never
    top-left (the mark), 9:16 words for the END camera and never above .3 of the 9:16 height."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        pc, pc2 = kw.get("pcam"), kw.get("pcam2")
        if isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc:
            pf = w[6] if len(w) > 6 else (.5, .32); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pf = (pf[0], max(.3, pf[1]))
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .32), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    kw.setdefault("who", "gizmo")
    return _kit.S(place, cam, say, words=out, **kw)


BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: NASA StarChild (Why do stars twinkle?), Space.com (Why do stars twinkle?), EarthSky (Why do stars twinkle, but planets "
       "don't?, Deborah Byrd), Hong Kong Observatory (Why do stars twinkle?), Washington State University's Ask Dr. Universe (Why do stars blink?).")
EP = {"id": "gc_ep31", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "Why Do Stars Twinkle? Gizmo Explains", "thumb_text": "WIGGLE!", "series": "Gizmo Explains",
      "description": ("Why do stars twinkle? Pal, Gizmo's little helper robot, is drawing a star map on the night hill, but the brightest star keeps "
                      "flickering. So Gizmo follows the starlight all the way to her eyes. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that stars are so far away we see them as tiny points of light; that the light passes through Earth's air, where warmer "
                      "and cooler air bends it a little this way and that, so it takes a zig-zag path and the star seems to flicker (astronomers call it "
                      "scintillation); that a finger dipped in water looks as if it has jumped to the side, because water bends light too; that stars "
                      "near the horizon twinkle more, because their light crosses more air; that high above the air, in space, stars do not twinkle at "
                      "all; and that planets shine more steadily, because they are closer and look like tiny disks, not pinpoints.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why do stars twinkle", "stars for kids", "twinkle twinkle little star science", "why stars twinkle for kids", "night sky for kids",
               "astronomy for kids", "space for kids", "planets for kids", "light bending for kids", "science for kids", "Gizmo Explains", "Gizmo the robot",
               "bedtime science"]}

# ------------------------------------------------------------------ stages
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gnight": [GZ(560, 880, .6), PL(900, 870, .44)],
          "gspace": [GZ(620, 620, .5), PL(930, 600, .38)],
          "gbench": [GZ(380, 860), PL(700, 870)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
PPS = lambda: (lambda c: (c[0] - 120, c[1], c[2]))(PP("gnight"))      # 9:16: Pal to the right (the cut to a centred Gizmo reads as a change)
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0: C(place, "gizmo", "all", round(w * 1.22), dx, dy)
PC = lambda place, w=700, dx=0, dy=0: C(place, "pal", "all", round(w * 1.3), dx, dy)
PAIR = lambda place, w=1100: (round((P(place, "gizmo", "all")[0] + P(place, "pal", "all")[0]) / 2), round((P(place, "gizmo", "all")[1] + P(place, "pal", "all")[1]) / 2) - 20, w)


# ------------------------------------------------------------------ moves (Gizmo's arms stay between -50 and -85 degrees)
def ARMS(at, who, l, r, hold=1.4, what=""):
    kl = [{"rotation": l, "svgOrigin": "-120 120", "duration": .3}, {"rotation": l, "svgOrigin": "-120 120", "duration": hold}, {"rotation": 0, "svgOrigin": "-120 120", "duration": .3}]
    kr = [{"rotation": r, "svgOrigin": "120 120", "duration": .3}, {"rotation": r, "svgOrigin": "120 120", "duration": hold}, {"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return [("to", at, "#{p}%s-al" % who, {"keyframes": kl}, what or f"{who} moves the arms"), ("to", at, "#{p}%s-ar" % who, {"keyframes": kr}, "")]
def WAVE(at, who="gizmo", n=3):
    k = [{"rotation": -70, "svgOrigin": "120 120", "duration": .25}] + [{"rotation": r, "svgOrigin": "120 120", "duration": .2} for _ in range(n) for r in (-50, -84)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return ("to", at, "#{p}%s-ar" % who, {"keyframes": k}, f"{who} waves")
def IDEA(at, who="gizmo"):
    k = [{"opacity": 1, "duration": .12}] + [{"opacity": o, "duration": .18} for o in (.55, 1, .55, 1, 0)]
    return [("to", at, "#{p}%s-glow" % who, {"keyframes": k}, f"{who}'s antenna lights up"),
            ("to", at, "#{p}%s-ar" % who, {"keyframes": [{"rotation": -82, "svgOrigin": "120 120", "duration": .25}, {"rotation": -82, "svgOrigin": "120 120", "duration": 1.1}, {"rotation": 0, "svgOrigin": "120 120", "duration": .3}]}, "")]
def POINT(at, who="gizmo", hold=1.4): return ARMS(at, who, 0, -60, hold, f"{who} points")
def WIDEARMS(at, who="gizmo", hold=1.4): return ARMS(at, who, 45, -45, hold, f"{who} opens the arms wide")
def HOP(at, who="gizmo", n=1): return ("hop", at, who, n)
def FACE(at, who, mood): return ("face", at, who, mood)
def FLY(at, who, x, y, d=1.2): return ("fly", at, who, x, y, d)
def ON(at, sel, what="it appears"): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def OFF(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PULSE(at, sel, n=3, s=1.1, org=None):
    o = {"svgOrigin": org} if org else {"transformOrigin": "50% 50%"}
    return ("to", at, sel, dict({"scale": s, "duration": .22, "yoyo": True, "repeat": n}, **o), "it pulses")
def SET(sel, **v): return ("fromto", 0, sel, dict(v), dict(v, duration=.01), "")
def LEAN(at, degs, who): return ("to", at, "#{p}%s" % who, {"keyframes": [{"rotation": d, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"} for d in degs]}, f"{who} leans" if who == "pal" else "")
def TWINKLE(at, sel, n=6, big=1.0, org="0 0", what="the star twinkles"):
    """a star flickers: bigger and brighter, then small and dim, at an uneven pace (the air's wobble)"""
    ks = []
    for k in range(n):
        ks += [{"scale": 1 + .3 * big * (1 if k % 3 else .6), "opacity": 1, "svgOrigin": org, "duration": .16 + .05 * (k % 3)},
               {"scale": 1 - .3 * big, "opacity": max(.25, 1 - .6 * big), "svgOrigin": org, "duration": .2 + .06 * ((k + 1) % 2)}]
    ks.append({"scale": 1, "opacity": 1, "svgOrigin": org, "duration": .2})
    return ("to", at, sel, {"keyframes": ks}, what)
def SWAY(at, sel, dx=60, n=3, d=.7, what="the air wobbles to and fro"):
    ks = [{"x": (dx if k % 2 == 0 else -dx), "duration": d, "ease": "sine.inOut"} for k in range(n * 2)] + [{"x": 0, "duration": d, "ease": "sine.inOut"}]
    return ("to", at, sel, {"keyframes": ks}, what)
def WOBBLE(at, sel, n=6, what="it looks wavy"):
    ks = [{"skewX": (8 if k % 2 == 0 else -8), "scaleY": (1.06 if k % 2 == 0 else .95), "svgOrigin": "0 -250", "duration": .25} for k in range(n)] + [{"skewX": 0, "scaleY": 1, "svgOrigin": "0 -250", "duration": .25}]
    return ("to", at, sel, {"keyframes": ks}, what)
def B_(name, fn, y=830, k=.74, pk=.6, py=800): return prop(name, fn, 960, y, k, False, p=(960, py, pk))

# ------------------------------------------------------------------ cameras and props
BOARD = (960, 540, 1500)
NW = (880, 560, 1700); PNW = (850, 520, 1750)                      # the night hill: both robots, the easel and the big star
NM = (1000, 600, 1300); PNM = (1030, 600, 1350)                    # the night hill: Pal, the easel and the big star
STR = lambda: prop("st", A.bigstar, 1080, 380, 1.0, False, p=(1020, 380, .9))
STR_M = lambda: prop("st", A.bigstar, 1080, 390, 1.0, False, p=(1270, 440, .7))
LOW = lambda: prop("lw", A.lowstars, 0, 0, 1.0, False, p=(0, 0, 1.0))
PLN = lambda: prop("pn", A.planet, 720, 420, 1.0, False, p=(800, 420, .9))
STR9 = lambda: prop("st", A.bigstar, 4000, 390, 1.0, False, p=(1270, 440, .7))      # 9:16 only (out of the 16:9 picture)
MAP9 = lambda: prop("mp", A.starmap, 4000, 870, .75, False, p=(1120, 900, .68))
MAP = lambda: prop("mp", A.starmap, 1200, 870, .75, False, p=(1120, 900, .68))
ROCK = lambda: prop("rk", A2.rocket_small, 1360, 860, .8, False, p=(1150, 860, .8))
CALM = lambda: prop("cs", A.calmstar, 1240, 310, 1.0, False, p=(780, 300, .8))
SROCK = lambda: prop("rs", A2.rocket_small, 1350, 760, .6, False, p=(1150, 820, .5))
GLASS = lambda: prop("gl", A.tumbler, 960, 740, .66, False, p=(870, 740, .75))
BW = (840, 600, 1500); PBW = (760, 600, 2100)
SPC = (900, 520, 1500); PSPC = (800, 520, 1600)
b_travel = lambda: B_("bt", A.bd_travel, 860, .78, .6)
b_road = lambda: B_("br", A.bd_road, 860, .78, .6)
b_finger = lambda: B_("bf", A.bd_finger, 900, .72, .58)
b_layers = lambda: B_("bl", A.bd_layers, 860, .76, .58)
b_horizon = lambda: B_("bh", A.bd_horizon, 860, .78, .6)
b_disk = lambda: B_("bd", A.bd_disk, 860, .78, .6)
ST = "#{p}st"

# ------------------------------------------------------------------ the end quiz (quiz.py)
BANK = [
    {"q": "What makes a star twinkle? The moving air, or the star blinking?", "right": "THE AIR", "wrong": ["BLINKING"],
     "rev": "The moving air! It bends the starlight this way and that.", "show": "layers", "word": "THE AIR!"},
    {"q": "Do stars twinkle out in space, high above the air? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": "No! With no air in the way, they shine calm and steady.", "show": "travel", "word": "NO!"},
    {"q": "Which one shines more steadily? A planet, or a star?", "right": "A PLANET", "wrong": ["A STAR"],
     "rev": "A planet! It is closer, and looks like a tiny disk.", "show": "disk", "word": "A PLANET!"},
    {"q": "Where do stars twinkle more? Low by the hills, or high overhead?", "right": "LOW", "wrong": ["OVERHEAD"],
     "rev": "Low by the hills! Their light crosses much more air.", "show": "horizon", "word": "LOW!"},
    {"q": "In the glass of water, what did Pal's finger seem to do? Jump to the side, or turn blue?", "right": "JUMP", "wrong": ["TURN BLUE"],
     "rev": "It seemed to jump to the side! The water bends the light.", "show": "finger", "word": "JUMP!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gnight", NM, "Gizmo, why do stars twinkle? This bright star keeps wiggling, and I just can't draw it!", who="pal", q=True, tag="hook: why do stars twinkle?",
      cam2=W(NM, .95), pcam=PNM, pcam2=W(PNM, .96), props=[STR_M(), MAP()], hide=["gizmo"],
      fx=[FACE(0.02, "pal", "wow"), TWINKLE(0.1, ST, 14), *POINT("w:star", "pal"), SET("#{p}mp-w", opacity=1), HOP("w:draw", "pal", 2)],
      words=[("w:twinkle?", "TWINKLE?", .3, .32, .8, "sun", (.35, .36), .8)]),
    S("gnight", NW, "I'm Gizmo, and this is my little helper, Pal. Tonight, we follow that starlight, all the way to her eyes!", tag="hook: Gizmo and Pal",
      cam2=W(NW, .96), pcam=PNW, pcam2=W(PNW, .97), props=[STR(), MAP()],
      fx=[SET("#{p}mp-w", opacity=1), TWINKLE(0.1, ST, 12, .7), WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:follow")],
      words=[("w:Gizmo,", "GIZMO", .3, .32, .7, "pill", (.3, .6), .8)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: a star that seems to blink; the long trip
    S("gnight", NW, "Tonight, Pal is making a star map. She draws the dots, and the lines.", part=1, trans="iris", tag="the star map",
      cam2=W(NW, .94), pcam=PNW, pcam2=W(PNW, .95), props=[STR(), MAP()],
      fx=[TWINKLE(0.1, ST, 4, .4), LEAN("w:draws", [8, -8, 8, 0], "pal"), PULSE("w:lines.", "#{p}mp", 2, 1.04, "0 -370")],
      words=[("w:map.", "STAR MAP", .85, .3, .7, "pill", (.3, .34), .7)]),
    S("gnight", NM, "But the brightest star won't keep still. Bright, then dim, then bright again!", part=1, tag="the star won't keep still",
      cam2=NM, pcam=PNM, pcam2=W(PNM, .96), props=[STR_M(), MAP()], hide=["gizmo"],
      fx=[TWINKLE("w:brightest", ST, 12), ON("w:still.", "#{p}mp-w", "a scribbly star on the map"), FACE("w:again!", "pal", "wow")],
      words=[("w:still.", "FLICKER!", .3, .32, .8, "sun", (.35, .36), .8)]),
    S("gnight", PC("gnight", 700), "My star came out all scribbly! Is it blinking on and off, like a flashlight? Or is it winking at me?", who="pal", part=1, tag="Pal: is it blinking?",
      cam2=PC("gnight", 700), pcam=PP("gnight", top=.4), pcam2=PP("gnight", top=.4), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), LEAN("w:flashlight?", [12, -12, 0], "pal"), HOP("w:winking", "pal"), ("word", "w:flashlight?", "FLASHLIGHT?", {"x": 650, "y": 640, "size": 37, "cls": "sun", "landscape_only": True})],
      words=[("w:blinking", "BLINKING?", .78, .28, .8, "sun", (.5, .35), 1.15)]),
    S("gnight", GC("gnight", 900), "Stars don't blink, Pal. They don't even have eyes!", part=1, tag="Gizmo: stars don't blink",
      cam2=GC("gnight", 860), pcam=GP("gnight", top=.38), pcam2=GP("gnight", top=.38), hide=["pal"], fx=[*ARMS("w:blink,", "gizmo", 45, -45, 1.0, "Gizmo shrugs")],
      words=[("w:eyes!", "NO EYES!", .78, .26, .7, "sun", (.5, .34), 1.2)]),
    S("gnight", NW, "Stars are so far away that we see them as tiny points of light.", part=1, tag="Gizmo: tiny points of light",
      cam2=W(NW, .95), pcam=PNW, pcam2=W(PNW, .97), props=[STR(), MAP()], fx=[SET("#{p}mp-w", opacity=1), TWINKLE(0.1, ST, 10, .8), *POINT("w:far"), PULSE("w:points", ST, 3, 1.2, "0 0"), FACE("w:light.", "pal", "wow")],
      words=[("w:points", "TINY POINTS", .3, .32, .6, "sun", (.3, .34), .6)]),
    S("gnight", NM, "And the light from that star has a very long trip to make, before it reaches Pal's eyes.", part=1, tag="the long trip", cam2=W(NM, .95), pcam=PNM, pcam2=W(PNM, .96),
      props=[STR_M(), MAP()], hide=["gizmo"], fx=[SET("#{p}mp-w", opacity=1), TWINKLE(0.1, ST, 8, .8), PULSE("w:trip", ST, 3, 1.15, "0 0"), FACE("w:eyes.", "pal", "happy")],
      words=[("w:trip", "A LONG TRIP", .3, .32, .6, "pill", (.35, .36), .6)]),
    S("paper_gz", BOARD, "First, it zooms across dark space, in a straight line. Then, just before it reaches us, it has to pass through Earth's air.", part=1, tag="board: through space, then the air",
      pcam=(960, 520, 1550), pcam2=(960, 550, 1350), props=[b_travel()], cam2=W(BOARD, .93),
      fx=[ON("w:zooms", "#{p}bt-l1", "the light crosses space"), PULSE("w:straight", "#{p}bt-l1", 2, 1.02, "-300 -380"), ON("w:pass", "#{p}bt-a", "the air's wavy lines"), ON("w:through", "#{p}bt-l2", "the light zig-zags through the air")],
      words=[("w:space,", "SPACE", .32, .24, .6, "pill", (.3, .34), .7), ("w:air.", "AIR", .72, .62, .7, "pill", (.6, .6), .8)]),
    S("gnight", PC("gnight", 700), "Through the air? But air is see-through! How can plain air make my star wiggle?", who="pal", part=1, tag="Pal: plain air?",
      cam2=PC("gnight", 650), pcam=PPS(), pcam2=W(PPS(), .97), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *ARMS("w:see-through!", "pal", 45, -45, 1.0, "Pal holds out her hands"), LEAN("w:wiggle?", [10, -10, 10, 0], "pal")],
      words=[("w:see-through!", "SEE-THROUGH?", .8, .28, .55, "sun", (.5, .32), .65)]),
    S("gnight", GC("gnight", 900), "Air can bend light, just a little. On a hot, sunny day, you can even watch it happen.", part=1, tag="Gizmo: air bends light",
      cam2=GC("gnight", 840), pcam=GP("gnight", top=.38), pcam2=W(GP("gnight", top=.38), .97), hide=["pal"], fx=[*IDEA("w:bend"), HOP("w:little."), *POINT("w:watch")],
      words=[("w:bend", "BEND!", .78, .26, .8, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Look far down a hot road. Shimmering waves rise off it, and a car far away looks all wavy. That's the air, bending the light.", part=1, tag="board: the wavy car",
      pcam=(960, 520, 1550), pcam2=(960, 550, 1350), props=[b_road()], cam2=W(BOARD, .93),
      fx=[PULSE("w:road.", "#{p}br", 2, 1.02, "0 -300"), ON("w:Shimmering", "#{p}br-w", "shimmering waves over the road"), WOBBLE("w:car", "#{p}br-c", 10), PULSE("w:bending", "#{p}br-w", 3, 1.06, "0 -330")],
      words=[("w:wavy.", "WAVY!", .72, .24, .7, "sun", (.5, .34), .8)]),
    S("gnight", GC("gnight", 900), "It's the same with starlight.", part=1, tag="Gizmo: the same with starlight",
      cam2=GC("gnight", 860), pcam=GP("gnight", top=.38), pcam2=W(GP("gnight", top=.38), .97), hide=["pal"], fx=[*POINT("w:same"), *IDEA("w:starlight.")],
      words=[("w:starlight.", "STARLIGHT", .78, .26, .55, "pill", (.5, .34), .6)]),
    S("gnight", NM, "On its way down to us, the light gets bent by the air, just a little, again and again.", part=1, tag="Gizmo: starlight gets bent",
      cam2=W(NM, .95), pcam=PNM, pcam2=W(PNM, .96), props=[STR_M(), MAP()], hide=["gizmo"],
      fx=[SET("#{p}mp-w", opacity=1), TWINKLE(0.1, ST, 18, .9), FACE("w:bent", "pal", "wow"), LEAN("w:little,", [10, -10, 0], "pal"), HOP("w:again:2", "pal")],
      words=[("w:bent", "BENT!", .3, .32, .8, "sun", (.35, .36), .8)]),
    S("gnight", PAIR("gnight", 1250), "So the air is like a wiggly window! But how does it bend the light? I want to see bending, up close.", who="pal", part=1, tag="Pal: a wiggly window",
      cam2=PAIR("gnight", 1330), pcam=PNW, pcam2=W(PNW, 1.03), props=[MAP()], fx=[SET("#{p}mp-w", opacity=1), FACE(0.02, "pal", "happy"), HOP("w:window!", "pal", 2), *POINT("w:bend", "pal"), FACE("w:close.", "pal", "wow")],
      words=[("w:window!", "WIGGLY WINDOW", .5, .22, .55, "sun", (.5, .3), .65)]),
    S("gnight", PAIR("gnight", 1250), "Then come to my work bench. A glass of plain water can show us how bending works.", part=1, tag="Gizmo: a glass of water",
      cam2=PAIR("gnight", 1330), pcam=PNW, pcam2=W(PNW, 1.03), props=[MAP()],
      fx=[SET("#{p}mp-w", opacity=1), *IDEA("w:bench."), HOP("w:water", "pal", 2), *POINT("w:bending", "gizmo"), LEAN("w:glass", [10, 10, 0], "pal")],
      words=[("w:glass", "A GLASS!", .6, .24, .8, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 2: how the air bends the light
    S("gbench", BW, "On the bench, Gizmo fills a clear glass with water. Pal dips one finger in, and peeks at it through the side of the glass.", part=2, trans="iris", tag="the glass of water",
      cam2=W(BW, .95), pcam=PBW, pcam2=W(PBW, .96), props=[GLASS()],
      fx=[("fromto", "w:fills", "#{p}gl", {"y": -160, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .8, "ease": "bounce.out"}, "the glass lands on the bench"),
          LEAN("w:dips", [14, 14, 14, 0], "pal"), FACE("w:peeks", "pal", "wow")],
      words=[("w:water.", "WATER", .72, .3, .7, "pill", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Under the water, her finger seems to jump to one side, as if it's not even joined on. The water is bending the light from her finger.", part=2, tag="board: the finger in water",
      pcam=(960, 500, 1600), pcam2=(960, 520, 1450), props=[b_finger()], cam2=W(BOARD, .93),
      fx=[PULSE("w:Under", "#{p}bf-u", 2, 1.03, "0 -280"), OFF("w:jump", "#{p}bf-u"), ON("w:jump", "#{p}bf-o", "the finger seems to jump to the side"), PULSE("w:joined", "#{p}bf-o", 3, 1.05, "70 -280"), PULSE("w:bending", "#{p}bf", 2, 1.02, "0 -400")],
      words=[("w:jump", "JUMP!", .72, .3, .8, "sun", (.5, .34), .9)]),
    S("gbench", PAIR("gbench", 1150), "Let me try that again. In, and out, and in! My finger jumps to the side every single time!", who="pal", part=2, tag="Pal: in and out",
      cam2=PAIR("gbench", 1250), pcam=W(TWO("gbench"), 1.3), pcam2=W(TWO("gbench"), 1.35), props=[GLASS()], fx=[FACE(0.02, "pal", "happy"), LEAN("w:In,", [14, 0, 14, 0], "pal"), PULSE("w:jumps", "#{p}gl", 3, 1.05, "0 -150"), HOP("w:time!", "pal", 2), FACE("w:jumps", "gizmo", "happy")],
      words=[("w:time!", "EVERY TIME!", .72, .22, .65, "sun", (.5, .32), .75)]),
    S("gbench", PC("gbench", 700), "It only looks moved! So water can bend light. Does the air all around us bend light, too?", who="pal", part=2, tag="Pal: does air bend light?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:moved!", "pal", 2), LEAN("w:air", [10, -10, 0], "pal")],
      words=[("w:moved!", "WHOA!", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "It does! Our air has warmer parts and cooler parts, all mixed up. Warm air bends light less, and cool air bends it more.", part=2, tag="Gizmo: warm and cool air",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:does!"), *ARMS("w:warmer", "gizmo", 45, 0, 1.0, "one arm"), *ARMS("w:cooler", "gizmo", 0, -45, 1.0, "the other arm"), HOP("w:mixed"), *POINT("w:less,"), HOP("w:cool"), *IDEA("w:more.")],
      words=[("w:warmer", "WARM", .78, .26, .7, "pill", (.28, .34), .7), ("w:cooler", "COOL", .78, .5, .7, "pill", (.72, .34), .7)]),
    S("paper_gz", BOARD, "So starlight coming down through them takes a zig-zag path to your eyes. And the air is always on the move, wobbling this way and that.", part=2, tag="board: the zig-zag path",
      pcam=(960, 500, 1650), pcam2=(960, 520, 1500), props=[b_layers()], cam2=W(BOARD, .93),
      fx=[ON("w:zig-zag", "#{p}bl-z", "the light zig-zags down"), SWAY("w:move,", "#{p}bl-L1", 50, 3, .6), SWAY("w:move,", "#{p}bl-L3", -50, 3, .6), SWAY("w:wobbling", "#{p}bl-L2", 40, 2, .6), SWAY("w:wobbling", "#{p}bl-L4", -40, 2, .6)],
      words=[("w:zig-zag", "ZIG-ZAG!", .76, .3, .6, "sun", (.5, .34), .7)]),
    S("gbench", PC("gbench", 700), "A zig-zag path? Like a marble rolling down a bumpy slide, bumping this way and that way!", who="pal", part=2, tag="Pal: a bumpy slide",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), LEAN("w:marble", [12, -12, 12, -12, 0], "pal"), HOP("w:bumping", "pal"), *WIDEARMS("w:that", "pal", 1.0)],
      words=[("w:slide,", "BUMPY!", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Some of the light reaches you. Some gets bent away, and for a moment the star seems to disappear. Bright, dim, bright. That's the twinkle!", part=2, tag="board: the twinkle",
      pcam=(960, 500, 1650), pcam2=(960, 520, 1500), props=[b_layers()], cam2=W(BOARD, .93),
      fx=[SET("#{p}bl-z", opacity=1), PULSE("w:reaches", "#{p}bl-e", 2, 1.1, "0 -20"), ON("w:bent", "#{p}bl-b", "light bent away to the side"), OFF("w:disappear.", "#{p}bl-z"), ON("w:bright.", "#{p}bl-z", ""), PULSE("w:away,", "#{p}bl-b", 3, 1.04, "0 -300"), PULSE("w:moment", "#{p}bl-e", 3, 1.12, "0 -20"), PULSE("w:twinkle!", "#{p}bl-z", 3, 1.03, "0 -300"),
          SWAY("w:Some:2", "#{p}bl-L2", 40, 2, .6), SWAY("w:Some:2", "#{p}bl-L3", -40, 2, .6)],
      words=[("w:twinkle!", "TWINKLE!", .72, .3, .7, "sun", (.5, .34), .8)]),
    S("gbench", PC("gbench", 700), "So my star isn't blinking at all. The wobbly air is jiggling its light around!", who="pal", part=2, tag="Pal: the air jiggles the light",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *WIDEARMS("w:all.", "pal"), LEAN("w:jiggling", [12, -12, 12, 0], "pal"), HOP("w:around!", "pal")],
      words=[("w:jiggling", "JIGGLE!", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Exactly. Astronomers even have a special name for twinkling. They call it scintillation.", part=2, tag="Gizmo: scintillation",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:Exactly."), *IDEA("w:name"), *POINT("w:scintillation.")],
      words=[("w:scintillation.", "SCINTILLATION", .7, .26, .45, "sun", (.5, .32), .5)]),
    S("gbench", PAIR("gbench", 1150), "Scin-til-la-tion! What a sparkly word. Now I want to see a star with no air in the way at all!", who="pal", part=2, tag="Pal: no air in the way",
      cam2=PAIR("gbench", 1250), pcam=W(TWO("gbench"), 1.3), pcam2=W(TWO("gbench"), 1.35), props=[GLASS()], fx=[FACE(0.02, "pal", "happy"), HOP("w:word.", "pal", 2), *IDEA("w:see", "gizmo"), FACE("w:all!", "pal", "wow")],
      words=[("w:word.", "SPARKLY!", .74, .22, .7, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: above the air, more air, a steady planet
    S("gnight", NW, "So Gizmo and Pal climb into Gizmo's little rocket. Whoosh! Up, up, up it goes, higher than all of the air.", part=3, trans="iris", tag="the rocket ride",
      cam2=W(NW, .95), pcam=PNW, pcam2=W(PNW, .96), props=[STR(), ROCK()], move={"gizmo": (1200, 880, .5), "pal": (1480, 870, .38)},
      fx=[TWINKLE(0.1, ST, 10, .8), ("fly", "w:climb", "gizmo", 1330, 760, .9), ("fly", "w:climb", "pal", 1400, 760, .9), OFF("w:rocket.", "#{p}gizmo_w"), OFF("w:rocket.", "#{p}pal_w"), ON("w:Whoosh!", "#{p}rk-g", "the rocket's puff"),
          ("to", "w:Up,:1", "#{p}rk", {"y": -1500, "duration": 2.6, "ease": "power1.in"}, "the rocket flies up")],
      words=[("w:Whoosh!", "WHOOSH!", .3, .3, .8, "sun", (.5, .3), .9)]),
    S("gspace", SPC, "Up in space, high above the air, the stars don't twinkle at all. They shine, calm and steady, like little lamps.", part=3, trans="iris", tag="space: steady stars",
      cam2=W(SPC, .95), pcam=PSPC, pcam2=W(PSPC, .96), props=[CALM(), SROCK()], fx=[FACE(0.02, "pal", "wow"), ("fly", 0.05, "gizmo", 620, 590, 2.4), ("fly", 0.05, "pal", 930, 560, 2.6), PULSE("w:high", "#{p}rs", 2, 1.05, "0 -200"), HOP("w:twinkle", "pal"), PULSE("w:calm", "#{p}cs", 2, 1.1, "0 0"), PULSE("w:lamps.", "#{p}cs", 2, 1.08, "0 0")],
      words=[("w:steady,", "STEADY!", .5, .78, .8, "sun", (.5, .62), .9)]),
    S("gspace", C("gspace", "pal", "all", 1300, 60), "It's holding perfectly still! Now I could draw it nice and neat, with no wiggles at all.", who="pal", part=3, tag="Pal: it's holding still",
      cam2=C("gspace", "pal", "all", 1240, 60), pcam=PP("gspace"), pcam2=W(PP("gspace"), .95), props=[CALM()], hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:still!", "pal", 2), *POINT("w:draw", "pal"), LEAN("w:wiggles.", [-10, 10, 0], "pal")],
      words=[("w:still!", "STILL!", .25, .62, .8, "sun", (.5, .32), .8)]),
    S("gspace", C("gspace", "gizmo", "all", 1100), "Astronauts see it this way, too. Out in space, with no air around, the stars never twinkle.", part=3, tag="Gizmo: what astronauts see",
      cam2=C("gspace", "gizmo", "all", 1040), pcam=GP("gspace"), pcam2=W(GP("gspace"), .95), props=[SROCK()], hide=["pal"], fx=[*POINT("w:Astronauts"), HOP("w:space,"), *IDEA("w:never")],
      words=[("w:Astronauts", "ASTRONAUTS", .76, .3, .5, "pill", (.5, .34), .6)]),
    S("gnight", (1230, 640, 860), "Back on the hill, Pal finishes her map.", part=3, trans="iris", tag="back on the hill: the map",
      cam2=(1230, 640, 820), pcam=(1200, 680, 1000), pcam2=(1200, 680, 960), props=[MAP()], hide=["gizmo", "pal"],
      fx=[SET("#{p}mp-w", opacity=1), OFF(.3, "#{p}mp-w"), ON("w:finishes", "#{p}mp-d", "a neat star on the map"), PULSE("w:map.", "#{p}mp-d", 3, 1.1, "10 -370")],
      words=[("w:map.", "DONE!", .8, .3, .8, "sun", (.35, .36), .8)]),
    S("gnight", NW, "Then she spots something new. Down low, near the hills, the stars twinkle even more!", part=3, tag="back on the hill: low stars",
      cam2=W(NW, .95), pcam=PNW, pcam2=W(PNW, .96), props=[STR(), MAP(), LOW()],
      fx=[SET("#{p}mp-d", opacity=1), TWINKLE(0.1, ST, 6, .5), LEAN("w:spots", [12, 12, 0], "pal"),
          TWINKLE("w:low,", "#{p}lw-a", 10, 1.3, "300 600"), TWINKLE("w:low,", "#{p}lw-b", 10, 1.3, "1440 606"), TWINKLE("w:hills,", "#{p}lw-c", 9, 1.3, "1600 590"), FACE("w:more!", "pal", "wow")],
      words=[("w:more!", "EVEN MORE!", .3, .32, .6, "sun", (.3, .34), .6)]),
    S("paper_gz", BOARD, "Look at the light's trip. From a star high overhead, it crosses a little air. From a star near the horizon, it crosses much more air, so it gets bent, and bent again.", part=3, tag="board: more air near the horizon",
      pcam=(960, 480, 1650), pcam2=(960, 500, 1500), props=[b_horizon()], cam2=W(BOARD, .93),
      fx=[ON("w:overhead,", "#{p}bh-u", "the short trip from overhead"), ON("w:horizon,", "#{p}bh-h", "the long trip from the horizon"), PULSE("w:much", "#{p}bh-h", 3, 1.03, "-340 -150"), PULSE("w:again.", "#{p}bh-h", 2, 1.03, "-340 -150")],
      words=[("w:horizon,", "MORE AIR", .3, .62, .6, "pill", (.3, .55), .5)]),
    S("gnight", NM, "And look, up there! That bright light isn't twinkling at all. Is it broken?", who="pal", part=3, tag="Pal: a light that won't twinkle",
      cam2=W(NM, .95), pcam=PNM, pcam2=W(PNM, .96), props=[STR_M(), MAP(), PLN()], hide=["gizmo"],
      fx=[SET("#{p}mp-d", opacity=1), FACE(0.02, "pal", "wow"), TWINKLE(0.1, ST, 8, .6), ("fromto", "w:look,", "#{p}pn", {"opacity": 0}, {"opacity": 1, "duration": .5}, "a steady light appears"), *POINT("w:there!", "pal"), LEAN("w:broken?", [10, -10, 0], "pal")],
      words=[("w:broken?", "BROKEN?", .85, .26, .7, "sun", (.48, .36), .6)]),
    S("gnight", GC("gnight", 900), "It's not broken, Pal. That's a planet!", part=3, tag="Gizmo: a planet",
      cam2=GC("gnight", 860), pcam=GP("gnight", top=.38), pcam2=W(GP("gnight", top=.38), .97), hide=["pal"], fx=[HOP("w:broken,"), *IDEA("w:planet!")],
      words=[("w:planet!", "A PLANET!", .76, .26, .7, "sun", (.5, .32), .8)]),
    S("gnight", NW, "Planets shine more steadily, because they're closer to Earth.", part=3, tag="Gizmo: planets are closer",
      cam2=W(NW, .95), pcam=PNW, pcam2=W(PNW, .97), props=[STR(), MAP(), PLN()],
      fx=[SET("#{p}mp-d", opacity=1), SET("#{p}pn", opacity=1), TWINKLE(0.1, ST, 10, .8), PULSE("w:steadily,", "#{p}pn", 3, 1.15, "0 0"), *POINT("w:closer", "gizmo"), FACE("w:Earth.", "pal", "happy")],
      words=[("w:closer", "CLOSER", .15, .45, .6, "pill", (.3, .34), .6)]),
    S("paper_gz", BOARD, "A star looks like a tiny pinpoint, so one wobbly line of light makes it flicker. A planet looks like a tiny disk. All its zigs and zags cancel each other out.", part=3, tag="board: pinpoint and disk",
      pcam=(960, 480, 1700), pcam2=(960, 500, 1550), props=[b_disk()], cam2=W(BOARD, .93),
      fx=[ON(0.2, "#{p}bd-s", "a tiny pinpoint star"), TWINKLE("w:flicker.", "#{p}bd-k", 7, 1.2, "-360 -540"), ON("w:planet", "#{p}bd-p", "a planet's tiny disk"), PULSE("w:cancel", "#{p}bd-p", 2, 1.03, "360 -300")],
      words=[("w:pinpoint,", "PINPOINT", .3, .62, .6, "pill", (.33, .56), .56), ("w:disk.", "DISK", .72, .62, .6, "pill", (.72, .6), .5)]),
    S("gnight", NW, "This evening, I thought my star was winking at me. Now I know: it's the wiggly air that makes it twinkle!", who="pal", part=3, tag="Pal: the wiggly air",
      cam2=W(NW, .96), pcam=PNW, pcam2=W(PNW, .97), props=[STR(), MAP(), PLN()],
      fx=[SET("#{p}mp-d", opacity=1), SET("#{p}pn", opacity=1), TWINKLE(0.1, ST, 10, .7), FACE(0.02, "pal", "happy"), *IDEA("w:Now", "pal"), WAVE("w:air", "gizmo", 4), HOP("w:twinkle!", "pal")],
      words=[("w:air", "WIGGLY AIR", .15, .45, .6, "sun", (.27, .34), .55)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! How much do you remember about twinkling stars?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
QP = {"layers": ("bl", A.bd_layers, lambda: [SWAY(1.0, "#{p}bl-L1", 50, 3, .6), SWAY(1.0, "#{p}bl-L3", -50, 3, .6)], lambda: [ON(.2, "#{p}bl-z", "the zig-zag light"), SWAY(.4, "#{p}bl-L2", 40, 3, .6)]),
      "travel": ("bt", A.bd_travel, lambda: [ON(1.0, "#{p}bt-l1", "the light crosses space")], lambda: [SET("#{p}bt-l1", opacity=1), PULSE(.4, "#{p}bt-l1", 3, 1.02, "-300 -380")]),
      "disk": ("bd", A.bd_disk, lambda: [ON(.6, "#{p}bd-s", "the star"), ON(1.4, "#{p}bd-p", "the planet")], lambda: [SET("#{p}bd-s", opacity=1), SET("#{p}bd-p", opacity=1), PULSE(.4, "#{p}bd-p", 3, 1.03, "360 -300")]),
      "horizon": ("bh", A.bd_horizon, lambda: [ON(.6, "#{p}bh-u", "overhead"), ON(1.4, "#{p}bh-h", "near the horizon")], lambda: [SET("#{p}bh-u", opacity=1), SET("#{p}bh-h", opacity=1), PULSE(.4, "#{p}bh-h", 3, 1.03, "-340 -150")]),
      "finger": ("bf", A.bd_finger, lambda: [PULSE(1.0, "#{p}bf-u", 3, 1.03, "0 -280")], lambda: [OFF(.2, "#{p}bf-u"), ON(.2, "#{p}bf-o", "the finger seems to jump"), PULSE(.6, "#{p}bf-o", 3, 1.05, "70 -280")])}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    nm, fn, qf, rf = QP[b["show"]]
    PR = (lambda nm=nm, fn=fn: [B_(nm, fn, 880, .72)])
    QUIZ.append(S("paper_gz", QCAM, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=PR(), cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=qf() + [PULSE(.4, "#{p}%s" % nm, 3, 1.03, "0 -310"), PULSE("w:" + last, "#{p}%s" % nm, 5, 1.03, "0 -310"), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    rc = (1000, 640, 1300)
    QUIZ.append(S("paper_gz", rc, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=PR(), cam2=W(rc, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=rf() + [PULSE(1.2, "#{p}%s" % nm, 3, 1.03, "0 -310")], words=[(f"w:{b['rev'].split()[0]}", b["word"], .5, .2, .7, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    S("gnight", NW, "Thanks for stargazing with us, friends! Next time a star twinkles at you, you'll know it's the air, doing a little dance!", tag="goodbye",
      cam2=W(NW, .96), pcam=PNW, pcam2=W(PNW, .97), props=[STR(), MAP()], trans="iris",
      fx=[SET("#{p}mp-d", opacity=1), TWINKLE(0.1, ST, 14, .7), WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:dance!", "pal")], words=[("w:twinkles", "BYE-BYE!", .3, .32, .8, "pill", (.3, .34), .8)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep31_short1", "title": "Is That Star Blinking at Us? Gizmo Explains", "band": ("IS THAT STAR", "BLINKING?"), "thumb_text": "WIGGLY!", "part": 1,
     "extra_first": [S("gnight", NM, "Is that star blinking at us? Watch it wiggle, bright and dim!", who="pal", part=1, q=True, tag="hook: is it blinking?", cam2=W(NM, .95),
                       pcam=PNM, pcam2=W(PNM, .96), props=[STR_M(), MAP()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), TWINKLE(0.1, ST, 12, 1.1), *POINT("w:Watch", "pal")],
                       words=[("w:us?", "?", .3, .6, 1.4, "sun", (.35, .4), 1.2)])]},
    {"id": "gc_ep31_short2", "title": "How Does Air Bend Starlight? Gizmo Explains", "band": ("AIR BENDS", "LIGHT?"), "thumb_text": "ZIG-ZAG!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "How does air bend starlight? It starts with a finger, in a glass of water!", who="pal", part=2, q=True, tag="hook: how does air bend light?", cam2=W(BOARD, .93),
                       pcam=(960, 500, 1600), pcam2=(960, 520, 1450), props=[b_finger()], fx=[PULSE("w:starlight?", "#{p}bf", 3, 1.03, "0 -400"), OFF("w:finger,", "#{p}bf-u"), ON("w:finger,", "#{p}bf-o", "the finger seems to jump")],
                       words=[("w:starlight?", "?", .72, .3, 1.4, "sun", (.5, .34), 1.4)])]},
    {"id": "gc_ep31_short3", "title": "Do Stars Twinkle in Space? Gizmo Explains", "band": ("STARS IN", "SPACE?"), "thumb_text": "STEADY!", "part": 3,
     "extra_first": [S("gspace", SPC, "Do stars twinkle in space? Pal and Gizmo are going up to see!", who="pal", part=3, q=True, tag="hook: twinkle in space?", cam2=W(SPC, .95),
                       pcam=PSPC, pcam2=W(PSPC, .96), props=[CALM(), SROCK()], fx=[FACE(0.02, "pal", "wow"), ("fly", 0.05, "gizmo", 620, 590, 2.4), ("fly", 0.05, "pal", 930, 560, 2.6), PULSE("w:space?", "#{p}cs", 3, 1.08, "0 0")],
                       words=[("w:space?", "?", .3, .62, 1.4, "sun", (.5, .66), 1.2)])]},
]

THUMBS = {
    "gc_ep31": {"place": "gnight", "cam": (1080, 420, 1000), "actors": [],
                "props": [(A.bigstar, 1080, 300, 1.6)], "words": [("WIGGLE!", 1380, 850, 210, "sun")]},
    "gc_ep31_short1": {"place": "gnight", "cam": (1080, 420, 1300), "actors": [], "props": [(A.bigstar, 1080, 360, 1.7)],
                       "words": [("WIGGLY!", 540, 1640, 200, "sun")]},
    "gc_ep31_short2": {"place": "paper_gz", "cam": (960, 520, 1350), "actors": [], "props": [(lambda p: A.bd_layers(p).replace(f'id="{p}-z" opacity="0"', f'id="{p}-z"'), 960, 900, .85)],
                       "words": [("ZIG-ZAG!", 540, 1640, 175, "sun")]},
    "gc_ep31_short3": {"place": "gspace", "cam": (1240, 380, 1100), "actors": [], "props": [(A.calmstar, 1240, 330, 1.6)],
                       "words": [("STEADY!", 540, 1640, 200, "sun")]},
}

# the first word of two long Gizmo close-ups leaves before the next one comes in the same 9:16 spot (pace fix after the draft render, Jan 1)
_HOLD = {}
for _s in SHOTS:
    _s["fx"] = [(f[0], f[1], f[2], dict(f[3], hold=_HOLD[f[2]])) if f[0] == "word" and f[2] in _HOLD else f for f in _s["fx"]]

