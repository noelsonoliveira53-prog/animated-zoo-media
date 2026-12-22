"""gc_ep28: "What Makes the Wind Blow?" - Gizmo Explains cartoon explainer (daily run Dec 21 2026, session_014CFVfXQfEtx811rDmHyb4T).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, Gizmo and Pal talking, ONE quiz at the end, the goodbye, Gizmo's main intro.

The story: Pal wants to fly her new kite on the hill, but the windsock hangs down and the kite lies flat. Part 1 (what is wind?): back in the yard
the leaves jump and tumble with nobody there; wind is air on the move; air is billions of tiny bits too small to see; Pal makes her own wind with
a paper fan and spins a pinwheel, but her wind is far too small for a kite: who makes the big wind? Part 2 (where it comes from): at the beach a
cool breeze blows in from the sea; the sun warms the ground, the ground warms the air, warm air is lighter and rises, cooler air rushes in: that
rush is the wind; by day the land warms faster than the water, so the cool sea air flows in: a sea breeze; it lifts the kite only a little.
Part 3 (light to strong): on the hill the windsock hangs down; breezes are light winds; leaves rustle, then twigs move and flags stretch out, then
small trees sway; the windsock flies straight out and the kite goes up; wind fills sails and turns wind turbines. Problems of three kinds:
something you cannot see, a wind too small, a wind too light. Nobody is in danger; what a child could copy is waving a paper fan and a pinwheel.

FACTS, read at the source on Dec 21 2026 about 10:15-10:40 PM ET by the page reader (all pages answered; * = a stored copy):
 [CV] The Conversation / Bureau of Meteorology, "Curious Kids: What causes windy weather?" (Andrew B. Watkins): "Wind is just moving air, and air is a
      collection of different gases."  "As you may know, warm air rises."  "You can feel this happening at the beach in summer, where the sun heats up
      the sand more than the water."
 [RD] University of Reading, "Curious Kids: what makes the wind?" (Dr Hannah Bloomfield): "Although we can't see it, the air is made up of billions and
      billions of tiny particles."  "The wind blows when these air particles move around in the Earth's atmosphere."  "Lighter winds are called
      'breezes'"  "when sailors used the wind to cross the sea in ships"  "as we make electricity from wind turbines."
 [UN] UNSW, "Curious Kids: where does wind actually come from?" (Prof. Steven Sherwood): "wind happens because the Sun heats some parts of the planet
      more than others."  when the ground is heated during the day "it heats the air above it by a process called heat conduction"
 [NE] NOAA NESDIS (SciJinks*, same text) "Why Does Wind Blow?": "Because warm air rises, it leaves behind an area of low pressure behind it"
      "That rush of air is the wind we experience."
 [ND*] NOAA NDBC "What are sea breezes and why do they occur?": "During the day, the land surface heats up faster than the water surface."
      "warmer air is lighter than cooler air."  "the cooler air over the ocean is flowing over the land surface to replace the rising warm air."
 [SB] Science Buddies "Create a Sea Breeze" (Svenja Lohner): "The air above the beach warms up because of the hot sand."
 [RM*] Royal Meteorological Society, The Beaufort Wind Scale: "Wind felt on face; leaves rustle"  "Leaves and small twigs in constant motion; light
      flags extended."  "Small trees in leaf begin to sway"
 [WS] Wikipedia "Windsock"*: "in low winds it droops; in high winds, it flies horizontally."  STEMIE (UNC FPG) "Wind sock": "People use windsocks to figure
      out which way the wind is blowing and how fast."
 NOT said: high and low pressure, a gust as a defined thing, how a kite is lifted (no page read today says it), the number of Beaufort levels, which way
 a windsock points (it points away from where the wind comes: not needed, not said). Story, not facts: the robots, the kite, the fan, the pinwheel.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep09 as A9      # gyard
import art_gc_ep23 as A23     # Pal, gbeach
import art_gc_ep28 as A       # this story's props
from kit import Kit, prop, W
import kit as _kit
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (gc_ep23's helper): fy kept between .2 and .78, never top-left (the mark),
    9:16 words for the END camera and never above .3 of the 9:16 height."""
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

SRC = ("Where the facts come from: The Conversation and the Australian Bureau of Meteorology (Curious Kids: What causes windy weather?), University of Reading "
       "(Curious Kids: what makes the wind?), UNSW Sydney (Curious Kids: where does wind actually come from?), NOAA (Why Does Wind Blow?; What are sea breezes "
       "and why do they occur?), Science Buddies (Create a Sea Breeze), Royal Meteorological Society (The Beaufort Wind Scale), STEMIE at UNC (Wind sock).")
EP = {"id": "gc_ep28", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "What Makes the Wind Blow? Gizmo Explains", "thumb_text": "WHOOSH!", "series": "Gizmo Explains",
      "description": ("What makes the wind blow? Pal, Gizmo's little helper robot, wants to fly her new kite, but the wind is nowhere to be found. So she and "
                      "Gizmo go looking for it! A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that wind is moving air; that air is made of tiny bits much too small to see; that the sun warms the ground, the ground warms "
                      "the air, warm air rises and cooler air rushes in to take its place; that at the beach in the daytime the land warms faster than the "
                      "water, so a cool sea breeze blows in; how to tell a light breeze from a stronger wind (leaves rustle, flags stretch out, small trees "
                      "sway, a windsock flies straight out); and that wind fills sails and turns wind turbines.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["what makes the wind blow", "what is wind for kids", "wind for kids", "sea breeze for kids", "warm air rises", "weather for kids",
               "windsock", "kite", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science", "preschool science"]}

# ------------------------------------------------------------------ stages
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gmeadow": [GZ(560, 960), PL(900, 965)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "gyard": [GZ(260, 960), PL(560, 965)],
          "gbench": [GZ(380, 860), PL(700, 870)],
          "gbeach": [GZ(480, 950), PL(800, 960)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0, stage=None: C(place, "gizmo", "all", round(w * 1.22), dx, dy, stage)
PC = lambda place, w=700, dx=0, dy=0, stage=None: C(place, "pal", "all", round(w * 1.3), dx, dy, stage)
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
def ON(at, sel, what="it appears"): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def OFF(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PULSE(at, sel, n=3, s=1.1): return ("to", at, sel, {"scale": s, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": n}, "it pulses")
def SET(sel, **v): return ("fromto", 0, sel, dict(v), dict(v, duration=.01), "")
def LEAN(at, degs, who): return ("to", at, "#{p}%s" % who, {"keyframes": [{"rotation": d, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"} for d in degs]}, f"{who} leans" if who == "pal" else "")
def SPIN(at, sel, turns=3, d=3.0, org="0 -330", what="it spins"): return ("to", at, sel, {"rotation": "+=%d" % (360 * turns), "svgOrigin": org, "duration": d, "ease": "power1.inOut"}, what)
def SWAY(at, sel, deg=8, n=5, org="0 0", d=.35, what="it sways"):
    return ("to", at, sel, {"keyframes": [{"rotation": (deg if k % 2 == 0 else -deg), "svgOrigin": org, "duration": d, "ease": "sine.inOut"} for k in range(n)] + [{"rotation": 0, "svgOrigin": org, "duration": d}]}, what)
def TUMBLE(at, k, dx, d=2.2):
    return ("to", at, "#{p}lv-l%d" % k, {"keyframes": [{"x": dx * .35, "y": -140 - 30 * k, "rotation": 160, "duration": d * .4, "ease": "sine.out"},
                                                        {"x": dx * .7, "y": -60, "rotation": 320, "duration": d * .3}, {"x": dx, "y": 0, "rotation": 400, "duration": d * .3, "ease": "sine.in"}]},
            "the leaves jump and tumble" if k == 0 else "")
def FANWAVE(at, n=6, what="Pal waves the fan"):
    return ("to", at, "#{p}fn-fn", {"keyframes": [{"rotation": (35 if k % 2 == 0 else -25), "svgOrigin": "0 0", "duration": .22} for k in range(n)] + [{"rotation": 0, "svgOrigin": "0 0", "duration": .2}]}, what)
def HOLD(who, r=-50): return SET("#{p}%s-ar" % who, rotation=r, svgOrigin="120 120")
def B_(name, fn, y=830, k=.74, pk=.6, py=800): return prop(name, fn, 960, y, k, False, p=(960, py, pk))

# ------------------------------------------------------------------ cameras and props
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
MW = (1080, 640, 1800); PMW = (1030, 640, 2500)                     # the meadow, wide: the robots, the windsock
YW = (1000, 700, 1800); PYW = (780, 720, 2600)                      # the yard, wide: the robots and the leaves
BW = (1040, 600, 1500); PBW = (960, 590, 1900)                     # the bench
SW = (1000, 640, 1800); PSW = (800, 660, 2500)                      # the beach
SKY = (1180, 560, 1800); PSKY = (1100, 560, 2400)                   # the meadow with the kite up high
HAND = lambda place, s=.42: (P(place, "pal", "feet")[0] + round(280 * s), P(place, "pal", "feet")[1] - round(277 * s))
SOCK = lambda: prop("ws", A.windsock, 1560, 1000, .9, False, p=(1380, 1000, .8))
LEAVES = lambda: prop("lv", A.leaves, 1250, 990, .9, False, p=(1050, 990, .75))
PINW = lambda: prop("pw", A.pinwheel, 1180, 748, .85, False, p=(1080, 748, .8))
KFLATB = lambda: prop("kb", A.kite_flat, 1500, 748, .7, False, p=(1290, 760, .6))
KFLAT = lambda place, x=1200, y=None, k=.8: prop("kf", A.kite_flat, x, y or P(place, "pal", "feet")[1], k, False, p=(x - 120, y or P(place, "pal", "feet")[1], .7 * k / .8))
FAN = lambda: prop("fn", A.fan, *HAND("gbench"), .55, False, p=(*HAND("gbench"), .55))
_hx, _hy = HAND("gmeadow"); KX, KY, KS = 1260, 320, .7
KFLY = lambda: prop("kt", lambda p: A.kite(p, (_hx - KX) / KS, (_hy - KY) / KS), KX, KY, KS, False, p=(KX - 80, KY + 40, KS))
_bx, _by = HAND("gbeach"); BKX, BKY, BKS = 1140, 640, .6
KBEACH = lambda: prop("kc", lambda p: A.kite(p, (_bx - BKX) / BKS, (_by - BKY) / BKS), BKX, BKY, BKS, False, p=(BKX - 60, BKY + 20, BKS))
TAIL = lambda at, pid: SWAY(at, "#{p}%s-tl" % pid, 9, 8, "0 190", .3, "the kite's tail dances")

# ------------------------------------------------------------------ the end quiz (quiz.py)
BANK = [
    {"q": "What is wind? Moving air, or falling rain?", "right": "MOVING AIR", "wrong": ["RAIN"],
     "rev": "Moving air! Billions of tiny bits of air, all going along together.", "show": "air", "word": "AIR!"},
    {"q": "When the sun warms the air, which way does the warm air go? Up, or down?", "right": "UP", "wrong": ["DOWN"],
     "rev": "Up! Warm air is lighter, so it rises, and cooler air rushes in.", "show": "rise", "word": "UP!"},
    {"q": "At the beach in the daytime, where does the cool breeze come from? The sea, or the sand?", "right": "THE SEA", "wrong": ["THE SAND"],
     "rev": "The sea! The land warms up faster, so cool air from the sea flows in.", "show": "beach", "word": "SEA BREEZE!"},
    {"q": "How does a windsock look when the wind is strong? Straight out, or hanging down?", "right": "STRAIGHT", "wrong": ["DOWN"],
     "rev": "Straight out! In a light wind, it just hangs down.", "show": "sock", "word": "STRAIGHT!"},
    {"q": "What can the wind spin to make electricity? A wind turbine, or a teapot?", "right": "A TURBINE", "wrong": ["A TEAPOT"],
     "rev": "A wind turbine! The wind turns its long blades around.", "show": "uses", "word": "SPIN!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gmeadow", MW, "Gizmo, what makes the wind blow? I want to fly my new kite, but the wind is nowhere!", who="pal", q=True, tag="hook: what makes the wind blow?",
      cam2=W(MW, .95), pcam=PMW, pcam2=W(PMW, .96), props=[SOCK(), KFLAT("gmeadow", 1180)], fx=[FACE(0.02, "pal", "sad"), *POINT("w:kite,", "pal"), SWAY("w:nowhere!", "#{p}ws-dr", 3, 3, "0 0", .5, "the windsock hangs still")],
      words=[("w:nowhere!", "NO WIND?", .3, .3, .7, "sun", (.5, .3), .8)]),
    S("gmeadow", PAIR("gmeadow", 1150), "I'm Gizmo, and this is my little helper, Pal. Today, we go looking for the wind, and what sets it blowing!", tag="hook: Gizmo and Pal",
      cam2=PAIR("gmeadow", 1090), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:looking")],
      words=[("w:Gizmo,", "GIZMO", .2, .34, .7, "pill", (.3, .36), .8), ("w:looking", "WHERE IS IT?", .62, .26, .6, "sun", (.5, .3), .7)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: what is wind?
    S("glab", PAIR("glab", 1300), "Back in the lab, Pal's kite is ready, with a long, bright tail. But in here, the air is still, and the kite just lies there.", part=1, trans="iris", tag="the kite lies still",
      cam2=PAIR("glab", 1240), pcam=TWO("glab", pad=.12), pcam2=W(TWO("glab", pad=.12), 1.03), props=[KFLAT("glab", 1060, None, .55)], fx=[FACE(0.02, "pal", "sad"), *POINT("w:kite", "pal"), LEAN("w:still,", [10, 10, 0], "pal"), HOP("w:lies", "pal")],
      words=[("w:still,", "STILL", .78, .3, .7, "pill", (.5, .3), .8)]),
    S("gyard", YW, "Then, out in the yard, the leaves jump up, and tumble across the grass! But there's nobody there.", part=1, trans="iris", tag="the leaves tumble",
      cam2=W(YW, .96), pcam=PYW, pcam2=W(PYW, .97), props=[LEAVES()], fx=[*[TUMBLE("w:jump", k, 90 + 25 * k) for k in range(5)], FACE("w:nobody", "pal", "wow"), HOP("w:nobody", "pal")],
      words=[("w:nobody", "WHO DID THAT?", .62, .3, .6, "sun", (.5, .3), .7)]),
    S("gyard", PC("gyard", 700), "Who is pushing the leaves? I can't see anyone at all!", who="pal", part=1, tag="Pal: who is pushing?",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:Who", "pal"), LEAN("w:see", [12, 12, -12, 0], "pal")],
      words=[("w:all!", "WHO?", .8, .3, .9, "sun", (.5, .32), .9)]),
    S("gyard", GC("gyard", 900), "Nobody you can see, Pal. That's the wind. And wind is air, on the move.", part=1, tag="Gizmo: wind is air on the move",
      cam2=GC("gyard", 840), pcam=GP("gyard"), pcam2=W(GP("gyard"), .95), hide=["pal"], fx=[HOP("w:wind."), *IDEA("w:air,"), *POINT("w:move.")],
      words=[("w:move.", "MOVING AIR!", .8, .24, .55, "sun", (.5, .32), .8)]),
    S("gyard", PC("gyard", 700), "Air? But air is nothing! I can't see it, and I can't grab it.", who="pal", part=1, tag="Pal: air is nothing",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *ARMS("w:grab", "pal", 45, -45, .9), HOP("w:nothing!", "pal")],
      words=[("w:grab", "GRAB IT?", .8, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Air is all around us. It's made of billions of tiny bits, much too small to see.", part=1, tag="board: tiny bits of air",
      pcam=PBOARD, props=[B_("ba", A.bd_air)], cam2=W(BOARD, .93), fx=[PULSE("w:tiny", "#{p}ba-d", 3, 1.04), PULSE("w:small", "#{p}ba-d", 3, 1.04)],
      words=[("w:tiny", "TINY BITS", .5, .2, .7, "sun", (.5, .34), .8)]),
    S("paper_gz", BOARD, "When all those bits move along together, from one place to another, that's wind!", part=1, tag="board: they move: wind",
      pcam=PBOARD, props=[B_("ba", A.bd_air)], cam2=W(BOARD, .93), fx=[("to", "w:move", "#{p}ba-d", {"x": -1280, "duration": 4.5, "ease": "power1.in"}, "the bits of air move along"),
                                                                        ("to", "w:move", "#{p}ba-d2", {"x": -1280, "duration": 4.5, "ease": "power1.in"}, ""), ON("w:wind!", "#{p}ba-w", "an arrow: wind")],
      words=[("w:wind!", "WIND!", .5, .2, .8, "sun", (.5, .34), .9)]),
    S("gyard", YW, "You can't see the wind itself. But you can see what it does, like the leaves, dancing by the fence.", part=1, tag="Gizmo: see what it does",
      cam2=W(YW, .96), pcam=PYW, pcam2=W(PYW, .97), props=[LEAVES()], fx=[*POINT("w:see:2"), *[TUMBLE("w:leaves,", k, -(120 + 30 * k), 2.0) for k in range(5)], FACE("w:dancing", "pal", "happy")],
      words=[("w:dancing", "LOOK!", .7, .3, .7, "sun", (.5, .3), .8)]),
    S("gyard", PC("gyard", 700), "Air on the move? Then I can make my own wind!", who="pal", part=1, tag="Pal: my own wind",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:make", "pal"), HOP("w:wind!", "pal", 2)],
      words=[("w:wind!", "MY OWN WIND!", .8, .24, .55, "sun", (.5, .32), .7)]),
    S("gbench", BW, "At the bench, Pal waves her paper fan at a pinwheel. Swish, swish! And round and round it spins.", part=1, trans="iris", tag="the fan spins the pinwheel",
      cam2=W(BW, .95), pcam=PBW, pcam2=W(PBW, .97), props=[PINW(), FAN()], hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), FANWAVE("w:waves", 10), SPIN("w:Swish,", "#{p}pw-bl", 5, 3.6)],
      words=[("w:Swish,", "SWISH!", .48, .26, .7, "sun", (.5, .3), .8)]),
    S("gbench", GC("gbench", 900), "You pushed the air with your fan, and the moving air pushed the pinwheel. That's a tiny wind!", part=1, tag="Gizmo: a tiny wind",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*POINT("w:pushed:1"), *IDEA("w:moving"), HOP("w:tiny")],
      words=[("w:tiny", "A TINY WIND!", .76, .28, .6, "sun", (.5, .32), .7)]),
    S("gbench", BW, "Pal fans her kite, too. Swish, swish, swish! Its tail wiggles a little. But the kite stays right on the bench.", part=1, tag="the kite stays down",
      cam2=W(BW, .95), pcam=PBW, pcam2=W(PBW, .97), props=[PINW(), FAN(), KFLATB()], hide=["gizmo"], fx=[FANWAVE("w:fans", 12), SWAY("w:wiggles", "#{p}kb", 2, 5, "0 0", .2, "the kite's tail wiggles"), FACE("w:stays", "pal", "sad")],
      words=[("w:stays", "TOO SMALL!", .7, .26, .6, "sun", (.5, .3), .7)]),
    S("gbench", PC("gbench", 700), "My wind is much too small for a whole kite. Who makes the big wind outside?", who="pal", part=1, tag="Pal: who makes the big wind?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *ARMS("w:big", "pal", 45, 0, 1.0), FACE("w:outside?", "pal", "wow")],
      words=[("w:big", "BIG WIND?", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Something very big, and very bright. Grab your kite, Pal. We're going to the beach!", part=1, tag="Gizmo: to the beach",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:bright."), *POINT("w:Grab"), HOP("w:beach!")],
      words=[("w:bright.", "BIG AND BRIGHT", .8, .24, .45, "sun", (.5, .32), .65)]),
    # ---------------------------------------------------------------- PART 2: where does the wind come from?
    S("gbeach", SW, "At the beach, the sun shines on the sand, and on the sea. And a cool breeze blows in, right off the water.", part=2, trans="iris", tag="the beach and the breeze",
      cam2=W(SW, .96), pcam=PSW, pcam2=W(PSW, .97), props=[KBEACH()], fx=[TAIL("w:shines", "kc"), SWAY("w:breeze", "#{p}kc-k", 6, 5, "0 0", .4, "the kite bobs in the breeze"), FACE("w:cool", "pal", "happy")],
      words=[("w:breeze", "A BREEZE!", .64, .3, .7, "sun", (.5, .3), .8)]),
    S("gbeach", PC("gbeach", 700), "Ooh, the sand is so warm! But this breeze feels cool. Where is it coming from?", who="pal", part=2, tag="Pal: warm sand, cool breeze",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:warm!", "pal"), LEAN("w:cool.", [-12, -12, 0], "pal"), FACE("w:Where", "pal", "wow")],
      words=[("w:warm!", "WARM", .78, .3, .8, "pill", (.3, .34), .8), ("w:cool.", "COOL", .78, .5, .8, "sun", (.7, .34), .8)]),
    S("gbeach", GC("gbeach", 900), "From the sea! And it's the sun that gets it going. Here's what sunshine does to the air.", part=2, tag="Gizmo: the sun gets it going",
      cam2=GC("gbeach", 840), pcam=GP("gbeach"), pcam2=W(GP("gbeach"), .95), hide=["pal"], fx=[*POINT("w:sea!"), *IDEA("w:sun"), HOP("w:air.")],
      words=[("w:sun", "THE SUN!", .74, .28, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "The sun shines down, and warms the ground. Then the warm ground warms up the air right above it.", part=2, tag="board: the sun warms the ground",
      pcam=PBOARD, props=[B_("br", A.bd_rise)], cam2=W(BOARD, .93), fx=[ON("w:ground.", "#{p}br-g", "the ground gets warm"), PULSE("w:air,", "#{p}br-g", 3, 1.05)],
      words=[("w:ground.", "WARM GROUND", .5, .2, .6, "sun", (.5, .34), .7)]),
    S("paper_gz", BOARD, "Warm air is lighter than cool air. So up, up, up it goes!", part=2, tag="board: warm air rises",
      pcam=PBOARD, props=[B_("br", A.bd_rise)], cam2=W(BOARD, .93), fx=[SET("#{p}br-g", opacity=1), *[ON("w:up,:%d" % (k + 1), "#{p}br-w%d" % k, "warm air rises" if k == 0 else "") for k in range(2)], ON("w:goes!", "#{p}br-w2", ""),
                                                                        PULSE("w:goes!", "#{p}br-w1", 3, 1.06)],
      words=[("w:lighter", "LIGHTER", .3, .3, .7, "pill", (.26, .5), .6), ("w:goes!", "UP IT GOES!", .7, .3, .6, "sun", (.66, .34), .6)]),
    S("paper_gz", BOARD, "Then cooler air rushes in, to take its place. That rush of air is the wind!", part=2, tag="board: cool air rushes in",
      pcam=PBOARD, props=[B_("br", A.bd_rise)], cam2=W(BOARD, .93), fx=[SET("#{p}br-g", opacity=1), *[SET("#{p}br-w%d" % k, opacity=1) for k in range(3)],
                                                                        ON("w:rushes", "#{p}br-c0", "cool air rushes in"), ON("w:rushes", "#{p}br-c1", ""), PULSE("w:wind!", "#{p}br-c0", 3, 1.08), PULSE("w:wind!", "#{p}br-c1", 3, 1.08)],
      words=[("w:wind!", "THAT'S WIND!", .5, .2, .7, "sun", (.5, .34), .8)]),
    S("gbeach", PC("gbeach", 700), "So the sun warms the ground, the warm air goes up, and the cool air rushes in. Whoosh!", who="pal", part=2, tag="Pal: whoosh",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:sun", "pal"), *WIDEARMS("w:Whoosh!", "pal"), HOP("w:Whoosh!", "pal")],
      words=[("w:Whoosh!", "WHOOSH!", .8, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "In the daytime, the land warms up faster than the water. So the warm air over the sand rises.", part=2, tag="board: the land warms faster",
      pcam=PBOARD, props=[B_("bb", A.bd_beach)], cam2=W(BOARD, .93), fx=[PULSE("w:land", "#{p}bb", 3, 1.02), ON("w:rises.", "#{p}bb-w", "warm air rises over the sand")],
      words=[("w:faster", "FASTER", .3, .3, .7, "pill", (.3, .36), .7)]),
    S("paper_gz", BOARD, "And cool air from the sea flows in, to take its place. That's called a sea breeze!", part=2, tag="board: a sea breeze",
      pcam=PBOARD, props=[B_("bb", A.bd_beach)], cam2=W(BOARD, .93), fx=[SET("#{p}bb-w", opacity=1), ON("w:flows", "#{p}bb-c", "cool sea air flows in"), PULSE("w:breeze!", "#{p}bb-c", 3, 1.06)],
      words=[("w:breeze!", "SEA BREEZE!", .58, .2, .7, "sun", (.5, .34), .8)]),
    S("gbeach", PC("gbeach", 700), "So the sand gets warm first, and the cool air from the sea comes to take its place. Come on, kite, fly!", who="pal", part=2, tag="Pal: up, kite",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *POINT("w:sand", "pal"), HOP("w:kite!", "pal", 2)],
      words=[("w:sea", "FROM THE SEA!", .78, .28, .55, "sun", (.5, .32), .65)]),
    S("gbeach", SW, "Pal lifts her kite into the sea breeze. It tugs, and wobbles, and then it bumps back down on the sand.", part=2, tag="the kite bumps down",
      cam2=W(SW, .96), pcam=PSW, pcam2=W(PSW, .97), props=[KBEACH()], hide=["gizmo"],
      fx=[TAIL("w:lifts", "kc"), SWAY("w:tugs,", "#{p}kc-k", 10, 5, "0 0", .3, "the kite wobbles"), ("to", "w:bumps", "#{p}kc", {"y": 200, "opacity": 0, "duration": .9, "ease": "power2.in"}, "the kite comes down"), FACE("w:bumps", "pal", "sad")],
      words=[("w:bumps", "BUMP!", .6, .4, .8, "sun", (.5, .34), .8)]),
    S("gbeach", PC("gbeach", 700), "The breeze is here, but it's not strong enough yet. How strong does the wind need to be?", who="pal", part=2, tag="Pal: how strong?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *ARMS("w:strong:1", "pal", 45, -45, 1.0), FACE("w:How", "pal", "wow")],
      words=[("w:strong:2", "HOW STRONG?", .78, .28, .6, "sun", (.5, .32), .7)]),
    S("gbeach", PAIR("gbeach", 1150), "Up on the hill, the wind blows freely. And there's a helper there that shows how strong it is!", part=2, tag="Gizmo: up on the hill",
      cam2=PAIR("gbeach", 1090), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[*POINT("w:hill,"), *IDEA("w:helper"), HOP("w:strong", "pal")],
      words=[("w:hill,", "THE HILL!", .74, .24, .6, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 3: from a light breeze to a strong wind
    S("gmeadow", MW, "On the hill, a red windsock hangs from its pole. It just droops down, and the flowers on the hill barely move at all.", part=3, trans="iris", tag="the windsock droops",
      cam2=W(MW, .95), pcam=PMW, pcam2=W(PMW, .96), props=[SOCK()], fx=[SWAY("w:hangs", "#{p}ws-dr", 4, 6, "0 0", .45, "the windsock hangs and sways a little"), FACE("w:droops", "pal", "wow")],
      words=[("w:droops", "DROOPY", .82, .48, .6, "pill", (.6, .3), .7)]),
    S("gmeadow", PC("gmeadow", 700), "What's that floppy red sock for? Is it a hat for a giant?", who="pal", part=3, tag="Pal: a hat for a giant?",
      cam2=PC("gmeadow", 650), pcam=PP("gmeadow"), pcam2=W(PP("gmeadow"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *POINT("w:sock", "pal"), HOP("w:giant?", "pal")],
      words=[("w:giant?", "A HAT?", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gmeadow", GC("gmeadow", 900), "It's a windsock! It hangs down when the wind is light, and it flies straight out when the wind is strong.", part=3, tag="Gizmo: a windsock",
      cam2=GC("gmeadow", 840), pcam=GP("gmeadow"), pcam2=W(GP("gmeadow"), .95), hide=["pal"], fx=[HOP("w:windsock!"), *ARMS("w:hangs", "gizmo", 0, -80, 1.0, "Gizmo shows it hanging"), *WIDEARMS("w:straight")],
      words=[("w:windsock!", "WINDSOCK", .76, .28, .7, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Light winds are called breezes. In a light breeze, you feel the wind on your face, and leaves rustle.", part=3, tag="board: a light breeze",
      pcam=(960, 470, 1900), props=[B_("bs", A.bd_scale)], cam2=W(BOARD, .93), fx=[ON("w:Light", "#{p}bs-s1", "a light breeze"), SWAY("w:rustle.", "#{p}bs-t1", 4, 6, "0 -380", .25, "the leaves rustle")],
      words=[("w:breezes.", "BREEZE", .26, .2, .6, "pill", (.3, .32), .6)]),
    S("paper_gz", BOARD, "A bit stronger, and leaves and small twigs keep moving. Light flags stretch out.", part=3, tag="board: a gentle breeze",
      pcam=(960, 470, 1900), props=[B_("bs", A.bd_scale)], cam2=W(BOARD, .93), fx=[SET("#{p}bs-s1", opacity=1), ON("w:stronger,", "#{p}bs-s2", "a stronger breeze"), SWAY("w:moving.", "#{p}bs-t1", 6, 8, "0 -380", .2, ""),
                                                                                       PULSE("w:flags", "#{p}bs-s2", 3, 1.04)],
      words=[("w:flags", "FLAGS OUT", .5, .2, .6, "sun", (.5, .32), .6)]),
    S("paper_gz", BOARD, "Stronger still, and small trees in leaf begin to sway, back and forth, back and forth.", part=3, tag="board: small trees sway",
      pcam=(960, 470, 1900), props=[B_("bs", A.bd_scale)], cam2=W(BOARD, .93), fx=[SET("#{p}bs-s1", opacity=1), SET("#{p}bs-s2", opacity=1), ON("w:Stronger", "#{p}bs-s3", "a stronger wind"),
                                                                                       SWAY("w:sway,", "#{p}bs-t3", 7, 6, "0 -40", .4, "the small tree sways")],
      words=[("w:sway,", "SWAY!", .74, .2, .7, "sun", (.7, .32), .7)]),
    S("gmeadow", MW, "Then the grass bends, the flowers nod, and whoosh! The windsock fills up, and flies straight out.", part=3, tag="the windsock flies out",
      cam2=W(MW, .95), pcam=PMW, pcam2=W(PMW, .96), props=[SOCK(), KFLAT("gmeadow", 1180)], fx=[OFF("w:whoosh!", "#{p}ws-dr"), ON("w:whoosh!", "#{p}ws-st", "the windsock flies straight out"),
                                                                                       SWAY("w:fills", "#{p}ws-st", 3, 8, "0 0", .2, ""), FACE("w:whoosh!", "pal", "wow"), HOP("w:straight", "pal")],
      words=[("w:straight", "STRAIGHT OUT!", .62, .26, .6, "sun", (.5, .3), .7)]),
    S("gmeadow", PC("gmeadow", 700), "It's standing straight out! The wind is strong now. Up you go, kite!", who="pal", part=3, tag="Pal: up you go",
      cam2=PC("gmeadow", 650), pcam=PP("gmeadow"), pcam2=W(PP("gmeadow"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:straight", "pal"), *POINT("w:Up", "pal")],
      words=[("w:Up", "UP YOU GO!", .8, .26, .7, "sun", (.5, .32), .8)]),
    S("gmeadow", SKY, "Pal holds the string tight, and up goes the kite! Higher, and higher, its bright tail dancing in the wind.", part=3, tag="the kite flies",
      cam2=W(SKY, .96), pcam=PSKY, pcam2=W(PSKY, .97), props=[SOCK(), KFLY()], hide=["gizmo"],
      fx=[SET("#{p}ws-dr", opacity=0), SET("#{p}ws-st", opacity=1), SET("#{p}kt", opacity=0), ON("w:up", "#{p}kt", "the kite goes up"), ("fromto", "w:up", "#{p}kt-k", {"y": 160, "scale": .7}, {"y": 0, "scale": 1, "duration": 1.6, "ease": "power2.out"}, ""),
          TAIL("w:Higher,", "kt"), SWAY("w:dancing", "#{p}kt-k", 5, 6, "0 0", .4, ""), FACE("w:up", "pal", "happy"), SWAY("w:tail", "#{p}ws-st", 3, 6, "0 0", .2, "")],
      words=[("w:Higher,", "HIGHER!", .3, .44, .7, "sun", (.5, .3), .8)]),
    S("gmeadow", PC("gmeadow", 700), "It's flying! The sun warmed the land, and the air came rushing over, all the way to my kite!", who="pal", part=3, tag="Pal: it's flying",
      cam2=PC("gmeadow", 650), pcam=PP("gmeadow"), pcam2=W(PP("gmeadow"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:flying!", "pal", 2), *IDEA("w:sun", "pal"), HOP("w:kite!", "pal")],
      words=[("w:flying!", "IT'S FLYING!", .8, .26, .6, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "Wind does big jobs, too. It fills sails, to carry boats across the sea. And it spins wind turbines, to make electricity.", part=3, tag="board: what wind can do",
      pcam=(960, 470, 1900), props=[B_("bu", A.bd_uses, 860, .8, .62)], cam2=W(BOARD, .93),
      fx=[("fromto", "w:fills", "#{p}bub-sl", {"scaleX": .6, "svgOrigin": "12 -230"}, {"scaleX": 1.1, "svgOrigin": "12 -230", "duration": .8}, "the sail fills"), ("to", "w:carry", "#{p}bub", {"x": 90, "duration": 2.2, "ease": "sine.inOut"}, "the boat sails"),
          SPIN("w:spins", "#{p}but-bl", 3, 4.0, "0 -560", "the turbine turns")],
      words=[("w:sails,", "SAILS", .26, .2, .7, "pill", (.3, .32), .7), ("w:turbines,", "TURBINES", .72, .2, .6, "sun", (.7, .32), .6)]),
    S("gmeadow", PAIR("gmeadow", 1150), "And this morning, the air in the lab was too still for a kite. Now look at it go! Thank you, sun!", who="pal", part=3, tag="Pal: thank you, sun",
      cam2=PAIR("gmeadow", 1090), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .96), fx=[FACE(0.02, "pal", "happy"), *POINT("w:look", "pal"), WAVE("w:sun!", "gizmo", 4), HOP("w:Thank", "pal", 2)],
      words=[("w:sun!", "THANK YOU, SUN!", .6, .24, .55, "sun", (.5, .3), .65)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about the wind?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
QP = {"air": ("ba", A.bd_air, lambda: [("to", 1.5, "#{p}ba-d", {"x": -640, "duration": 6, "ease": "none"}, "the bits of air drift"), ("to", 1.5, "#{p}ba-d2", {"x": -640, "duration": 6, "ease": "none"}, "")],
              lambda: [ON(.3, "#{p}ba-w", "the wind arrow"), ("to", .2, "#{p}ba-d", {"x": -900, "duration": 3.5}, "the bits move along"), ("to", .2, "#{p}ba-d2", {"x": -900, "duration": 3.5}, "")]),
      "rise": ("br", A.bd_rise, lambda: [ON(1.0, "#{p}br-g", "the ground glows warm")],
               lambda: [SET("#{p}br-g", opacity=1), *[ON(.2 + .3 * k, "#{p}br-w%d" % k, "warm air rises" if k == 0 else "") for k in range(3)], ON(2.0, "#{p}br-c0", "cool air in"), ON(2.0, "#{p}br-c1", "")]),
      "beach": ("bb", A.bd_beach, lambda: [PULSE(1.0, "#{p}bb", 3, 1.02)], lambda: [ON(.2, "#{p}bb-w", "warm air rises"), ON(1.0, "#{p}bb-c", "the sea breeze")]),
      "sock": ("bk", lambda p: f'<g id="{p}">' + A.at(0, -40, A.windsock(p + "w"), 1.0) + "</g>",
               lambda: [SWAY(1.0, "#{p}bkw-dr", 4, 10, "0 0", .4, "the windsock hangs")],
               lambda: [OFF(.2, "#{p}bkw-dr"), ON(.2, "#{p}bkw-st", "it flies straight out"), SWAY(.6, "#{p}bkw-st", 3, 6, "0 0", .2, "")]),
      "uses": ("bu", A.bd_uses, lambda: [SPIN(1.0, "#{p}but-bl", 2, 6.0, "0 -560", "the turbine turns slowly")], lambda: [SPIN(.1, "#{p}but-bl", 3, 3.5, "0 -560", "the turbine spins")])}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    nm, fn, qf, rf = QP[b["show"]]
    PR = (lambda nm=nm, fn=fn: [B_(nm, fn, 880, .72)])
    QUIZ.append(S("paper_gz", QCAM, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=PR(), cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=qf() + [PULSE(.4, "#{p}%s" % nm, 3, 1.03), PULSE("w:" + last, "#{p}%s" % nm, 5, 1.03), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    rc = (1000, 640, 1300)
    QUIZ.append(S("paper_gz", rc, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=PR(), cam2=W(rc, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=rf() + [PULSE(1.2, "#{p}%s" % nm, 3, 1.03)], words=[(f"w:{b['rev'].split()[0]}", b["word"], .5, .2, .7, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    S("gmeadow", PAIR("gmeadow", 1200), "Thanks for chasing the wind with us, friends! Wave hello to the next breeze you feel!", tag="goodbye", cam2=PAIR("gmeadow", 1140), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:breeze", "pal")], words=[("w:breeze", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep28_short1", "title": "What Is Wind Made Of? Gizmo Explains", "band": ("WHO MOVED THE", "LEAVES?"), "thumb_text": "SWISH!", "part": 1,
     "extra_first": [S("gyard", YW, "What is wind, really? Something is pushing these leaves around!", who="pal", part=1, q=True, tag="hook: what is wind?", cam2=W(YW, .95),
                       pcam=PYW, pcam2=W(PYW, .96), props=[LEAVES()], fx=[FACE(0.02, "pal", "wow"), *[TUMBLE("w:pushing", k, 80 + 25 * k, 1.8) for k in range(5)], HOP("w:around!", "pal")],
                       words=[("w:leaves", "?", .62, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep28_short2", "title": "Why Is There a Breeze at the Beach? Gizmo Explains", "band": ("WHERE IS IT", "FROM?"), "thumb_text": "COOL AIR!", "part": 2,
     "extra_first": [S("gbeach", SW, "Why does a cool breeze blow in at the beach? The sun has a lot to do with it!", who="pal", part=2, q=True, tag="hook: a breeze at the beach", cam2=W(SW, .95),
                       pcam=PSW, pcam2=W(PSW, .96), props=[KBEACH()], fx=[FACE(0.02, "pal", "wow"), TAIL("w:breeze", "kc"), SWAY("w:sun", "#{p}kc-k", 6, 5, "0 0", .4, "the kite bobs")],
                       words=[("w:breeze", "?", .64, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep28_short3", "title": "What Is a Windsock For? Gizmo Explains", "band": ("WHAT IS", "IT FOR?"), "thumb_text": "STRAIGHT!", "part": 3,
     "extra_first": [S("gmeadow", MW, "What is this floppy red windsock for? It's about to show us something!", who="pal", part=3, q=True, tag="hook: a windsock", cam2=W(MW, .95),
                       pcam=PMW, pcam2=W(PMW, .96), props=[SOCK()], fx=[FACE(0.02, "pal", "wow"), SWAY("w:floppy", "#{p}ws-dr", 4, 8, "0 0", .4, "the windsock flops"), HOP("w:show", "pal")],
                       words=[("w:windsock", "?", .82, .3, 1.4, "sun", (.6, .3), 1.4)])]},
]

THUMBS = {
    "gc_ep28": {"place": "gmeadow", "cam": (1200, 560, 1500),
                "actors": [("pal", 900, 965, .5, False, 'gsap.set("#P-ar",{rotation:-60,svgOrigin:"120 120"});')], "props": [(lambda p: A.kite(p, (1040 - 1350) / .95, (830 - 330) / .95), 1350, 330, .95)],
                "words": [("WHOOSH!", 1380, 860, 165, "sun")]},
    "gc_ep28_short1": {"place": "gyard", "cam": (1150, 760, 1300), "actors": [("pal", 1150, 1010, .62, False, 'gsap.set("#P-al",{rotation:45,svgOrigin:"-120 120"});gsap.set("#P-ar",{rotation:-45,svgOrigin:"120 120"});')], "props": [(A.leaves, 1150, 470, .85)],
                       "words": [("SWISH!", 540, 1640, 190, "sun")]},
    "gc_ep28_short2": {"place": "gbeach", "cam": (1000, 640, 1500), "actors": [("pal", 800, 960, .5, False, "")], "props": [(lambda p: A.kite(p, (_bx + 30 - 1140) / .75, (_by - 30 - 560) / .75), 1140, 560, .75)],
                       "words": [("COOL AIR!", 540, 1640, 165, "sun")]},
    "gc_ep28_short3": {"place": "gmeadow", "cam": (1560, 720, 1100), "actors": [], "props": [(lambda p: A.windsock(p).replace(f'id="{p}-st" opacity="0"', f'id="{p}-st"').replace(f'<g id="{p}-dr">', f'<g id="{p}-dr" opacity="0">'), 1480, 1000, 1.0)],
                       "words": [("STRAIGHT!", 540, 1640, 160, "sun")]},
}
