"""gc_ep23: "Why Is the Ocean Salty?" - Gizmo Explains cartoon explainer (daily run Dec 15 2026, session_014CFVfYeN2tKBdKztdrh3to).
The FIRST Gizmo explainer told by FLOW (docs/CARTOON_RUN.md "FLOW"; owner Dec 14 2026 9:55 PM: "Do the same for gizmo explains channel"): one
story without stopping, no answer signs and no thinking pauses inside it, Gizmo and his little helper robot Pal talking to each other, ONE quiz
of 2-3 questions drawn by quiz.pick at the end, then the goodbye and Gizmo's main intro.

The story: Pal finds white salt left on a rock at the beach and wants to know why the sea is salty; the two robots follow the salt back to where
it starts and then watch the sun's trick. Part 1 (the salty rock): a wave splashes the flat rock, the sun dries the little pool and white salt
is left; the salt was dissolved in the sea water all along, the same kind as table salt; rivers bring it, but river water has only a tiny bit;
where does the river get it? They fly up the river. Part 2 (the mountain): the stream begins between the rocks; a rain cloud comes; rain water
is a tiny bit acidic and dissolves tiny bits of salt out of the rocks; the water runs into the stream, the streams make a river, the river
carries the salt down to the sea; the world's rivers carry about four billion tons of salt to the sea every year; but river water is hardly
salty, so how does the sea get SO salty? Part 3 (the sun's trick): the sun heats the sea, the water turns into water vapor and rises, the salt
is left behind; the vapor makes clouds, rain falls on the land again and the rivers bring more salt; over a very long time the salt built up;
callback: Pal's dish of sea water on the lab's sunny window sill: the water has gone and the salt stayed, like on the rock. Problems of three
kinds: a mystery (where does it come from), too small to see (the zoom), too slow to see (the dish). Nobody is in danger; nobody drinks sea water.

FACTS, read at the source on Dec 15 2026 about 10:05 PM ET (six pages read in this session by the page reader; quotes copied from the page text,
each under 125 characters):
 [NO]  NOAA Ocean Service, "Why is the ocean salty?" (oceanservice.noaa.gov/facts/whysalty.html): "Rainwater that falls on land is slightly
       acidic, so it erodes rocks."   "Rocks on land are the major source of salts dissolved in seawater."   "This releases ions that are carried
       away to streams and rivers that eventually feed into the ocean."   "Two of the most prevalent ions in seawater are chloride and sodium."
       "Another source of salts in the ocean is hydrothermal fluids, which come from vents in the seafloor."
 [NR]  NOAA Ocean Service, "Why are rivers not salty?" (oceanservice.noaa.gov/facts/riversnotsalty.html): "Rain replenishes freshwater in rivers
       and streams, so they don't taste salty."   "Throughout the world, rivers carry an estimated four billion tons of dissolved salts to the
       ocean annually."
 [US]  USGS Water Science School, "Why is the ocean salty?": "The ions in the runoff are carried to the streams and rivers and then to the ocean."
       "The two ions that are present most often in seawater are chloride and sodium."
 [WH]  Woods Hole Oceanographic Institution, "What makes the ocean salty?": "When rain falls onto rock, the acid dissolves tiny bits of salts and
       minerals."   "When freshwater flows into the ocean, it carries salts and minerals with it."   "This is similar to dissolving table salt or
       sugar in water."   "Rain may add tiny amounts of salt, but it adds far more freshwater to streams, rivers, and lakes."   "Because they are
       left behind, levels of salt in the ocean have built up over time."   "Sodium and chloride, the main ingredients in table salt"
 [CO]  The Conversation, "Curious Kids: why is the sea salty?": "this weak acid can dissolve small amounts of mineral salts from the rocks"
       "they're only carrying very low levels of these salts"   "When the sun heats the water in the sea, it changes into a gas called" (water
       vapour) "rises into the air"   "the water vapour cools off and turns back into liquid water, forming clouds"   "Sodium chloride is the main
       salt in seawater, and the same one you might have on your table at home."   "The salts in the seas have built up over billions of years"
 [FR]  Frontiers for Young Minds, "Why is the ocean salty?" (kids.frontiersin.org, 2023): "When ocean water evaporates into the air, the salts are
       left behind."   "The evaporated water eventually falls as rain (or snow) over land."   "although river water does not taste salty, it actually
       does contain salt"
 Said as: sea water has salt dissolved in it, like salt or sugar stirred into water [WH]; it is mostly the same salt as table salt [CO, WH, NO, US];
 rivers bring salt to the sea [NO, US, WH, CO]; river water has only a tiny bit of salt, because rain keeps filling rivers with fresh water [NR,
 WH, CO, FR]; rain water is a tiny bit acidic and dissolves tiny bits of salt out of the rocks [NO, WH, CO]; the water runs into streams and
 rivers that carry the salt to the sea [NO, US]; the world's rivers carry about four billion tons of salt to the sea every year [NR]; the sun
 heats the sea water, it turns into a gas called water vapor and rises into the air [CO], and the salt is left behind [FR]; the vapor cools and
 makes clouds [CO], and the water falls as rain over the land again [FR]; the salt has built up over a very long time [WH, CO]; some salt also
 comes from vents in the sea floor [NO, WH].
 Read but NOT said: "parts per thousand" and percentages (too hard at 4-8), the salt-over-the-land comparison (only one page gives it, as "some
 estimates"), billions vs millions of years (the pages differ: the film says "a very, very long time"), the names sodium and chloride, volcanoes.
 Not facts, said as what happens in THIS story: the splash on the rock, the rock pool drying while they watch (sped up), Pal's giant salt shaker
 joke, the flight up the river, Gizmo's zoom screen, Pal's dish on the window sill (pictures that are ours: the white dots for salt too small to
 see, the dots for water vapor, the arrows).
 IMPROVE kept (Dec 10-15): board props at about 60% of the board view's height; words at fy .2-.3, never top-left (the mark) or below .8; long
 words at fx .27 or more when cam2 is under .92; 9:16 words at .3 or lower in the view and a prop's top below about 380; GP(place) for every
 Gizmo 9:16 camera; a cue on a repeated word carries its number; the hook's promise whole on frame one.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep03 as A3      # ghills, the water-cycle circle
import art_gc_ep11 as A11     # gsky (the open sky over a hilltop)
import art_gc_ep23 as A       # Pal, gbeach, gmount and this story's props
from kit import Kit, prop, W
import kit as _kit
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (zc_ep48's helper): fy kept between .2 and .78, never top-left (the mark),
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
SRC = ("Where the facts come from: NOAA Ocean Service (Why Is the Ocean Salty?; Why Are Rivers Not Salty?), U.S. Geological Survey Water Science "
       "School (Why Is the Ocean Salty?), Woods Hole Oceanographic Institution (What Makes the Ocean Salty?), The Conversation (Curious Kids: Why Is "
       "the Sea Salty?), Frontiers for Young Minds (Why Is the Ocean Salty?).")
EP = {"id": "gc_ep23", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "Why Is the Ocean Salty? Gizmo Explains", "thumb_text": "SPARKLES!", "series": "Gizmo Explains",
      "description": ("Why is the ocean salty? Gizmo the robot and his little helper Pal find white salt on a rock at the beach, and follow it all "
                      "the way back to where it starts. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that sea water has salt dissolved in it, mostly the same kind of salt as table salt; that rain water is a tiny bit "
                      "acidic and dissolves tiny bits of salt out of rocks; that streams and rivers carry the salt down to the sea, about four "
                      "billion tons of it every year, while river water itself has only a tiny bit of salt; that the sun heats the sea, the water "
                      "turns into water vapor and rises into the air, and the salt is left behind; and that the vapor makes clouds and falls as "
                      "rain again, so over a very long time the salt in the sea has built up.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why is the ocean salty", "why is the sea salty", "where does salt in the ocean come from", "ocean for kids", "salt water for kids",
               "evaporation for kids", "rivers for kids", "water cycle for kids", "science for kids", "Gizmo Explains", "Gizmo the robot",
               "kindergarten science", "earth science for kids"]}

# ------------------------------------------------------------------ stages (Gizmo and Pal; Pal is the smaller robot)
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gbeach": [GZ(480, 950), PL(800, 960)],
          "gmount": [GZ(420, 900, .58), PL(720, 905)],
          "ghills": [GZ(760, 300, .3), PL(940, 330, .22)],
          "gsky":   [GZ(430, 900), PL(720, 905)],
          "gwindow": [GZ(500, 900, .62), PL(1430, 905, .45)],
          "glab":   [GZ(640, 900, .66), PL(1060, 905, .46)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0: C(place, "gizmo", "all", round(w * 1.22), dx, dy)
PC = lambda place, w=700, dx=0, dy=0: C(place, "pal", "all", round(w * 1.3), dx, dy)
PAIR = lambda place, w=1100: (round((P(place, "gizmo", "all")[0] + P(place, "pal", "all")[0]) / 2), round((P(place, "gizmo", "all")[1] + P(place, "pal", "all")[1]) / 2) - 20, w)


# ------------------------------------------------------------------ moves (Gizmo's arms stay between -50 and -85 degrees: higher, a hand hides behind the head)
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
def POINTL(at, who="pal", hold=1.4): return ARMS(at, who, 60, 0, hold, f"{who} points")
def WIDEARMS(at, who="gizmo", hold=1.4): return ARMS(at, who, 45, -45, hold, f"{who} opens the arms wide")
def HOP(at, who="gizmo", n=1): return ("hop", at, who, n)
def FACE(at, who, mood): return ("face", at, who, mood)
def FLY(at, who, x, y, d=1.2): return ("fly", at, who, x, y, d)
def ON(at, sel, what="it appears"): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def OFF(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PULSE(at, sel, n=3, s=1.1): return ("to", at, sel, {"scale": s, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": n}, "it pulses")
def DRY(at, sel, d=2.6): return ("to", at, sel, {"scaleX": 0, "scaleY": 0, "transformOrigin": "50% 50%", "duration": d, "ease": "power1.in"}, "the water dries away")
def FALL(at, sel, d=2.4, n=2): return ("fromto", at, sel, {"y": -60, "opacity": 1}, {"y": 60, "duration": d / n, "repeat": n - 1, "ease": "none"}, "the rain falls")
def RISEV(at, sel, d=2.6): return ("fromto", at, sel, {"y": 40, "opacity": 0}, {"y": -90, "opacity": 1, "duration": d, "ease": "power1.out"}, "the water vapor rises")
def DRIFT(at, sel, dx, d=2.6): return ("fromto", at, sel, {"x": 0}, {"x": dx, "duration": d, "ease": "sine.inOut"}, "it drifts")
def SPLASH(at, sel="#{p}sp"): return [("show", at, "sp"), ("fromto", at, sel, {"y": 40, "scaleY": .4, "transformOrigin": "50% 100%"}, {"y": 0, "scaleY": 1, "duration": .4, "ease": "back.out(2)"}, "a wave splashes the rock"),
                                      ("to", at + .9 if not isinstance(at, str) else at, "#{p}sp_w", {"opacity": 0, "duration": .5, "delay": .9}, "")]

# ------------------------------------------------------------------ props
POOL = lambda water=True, salt=False: prop("pl", A.pool, 1470, 752, 1.0, False, p=(1470, 752, 1.0))
def pool_state(water=True, salt=False):
    f = []
    if not water: f.append(("fromto", 0, "#{p}pl-water", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 0, "duration": .01}, ""))
    if salt: f.append(("fromto", 0, "#{p}pl-salt", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""))
    return f
SPL = prop("sp", A.splash, 1470, 760, 1.0, True, p=(1470, 760, 1.0))
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
b_glass = lambda: prop("gl", A.glass, 960, 665, .95, p=(960, 720, 1.25))
b_shaker = lambda: prop("sk", A.shaker, 960, 650, .78, p=(960, 690, .8))
b_jars = lambda: prop("jr", A.jars, 960, 680, .9, p=(960, 720, 1.0))
b_rock = lambda: prop("rr", A.rockrain, 960, 640, .85, p=(960, 690, 1.1))
b_drop = lambda: prop("dz", A.dropzoom, 960, 560, .78, p=(960, 600, 1.15))
b_world = lambda: prop("wd", A.world, 960, 610, .68, p=(960, 640, 1.05))
b_seaup = lambda: prop("su", A.seaup, 880, 700, .72, p=(960, 790, .95))
b_cycle = lambda: prop("cy", A3.wcycle, 960, 600, .72, p=(960, 620, .95))
CLOUD = lambda x=1450, y=210, s=.9, hidden=False: prop("rc", A.raincloud, x, y, s, hidden, p=(x, y, s))
BITS = prop("sb", A.streambits, 1460, 700, 1.0, False, p=(1460, 700, 1.0))
WCLOUD = lambda x=1300, y=300, s=.9: prop("wc", A.whitecloud, x, y, s, False, p=(x, y + 170, s))
DISH = lambda: prop("ds", A.dish, 960, 740, .9, False, p=(960, 740, .9))
FLOWH = prop("fh", lambda p: A3.flow(p, [(220, 440, 380, 620), (480, 680, 820, 740), (950, 800, 1350, 780), (1450, 740, 1640, 680)]), 0, 0, 1.0, False, p=(0, 0, 1.0))

# camera helpers for the places
BR = (1300, 760, 1100); PBR = (1250, 780, 1500)       # the rock and its pool (Pal beside it in the hook)
POOLC = (1470, 740, 760); PPOOL = (1470, 740, 1100)   # the pool close
MW = WIDE; MSTREAM = (1430, 600, 1100); PSTREAM = (1440, 640, 1500)
HILLS = (1000, 600, 1900); PHILLS = (1000, 560, 1500)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "Where does the salt in the sea come from? From rocks, or from clouds?", "right": "ROCKS", "wrong": ["CLOUDS"],
     "rev": "From rocks! Rain washes tiny bits of salt out of the rocks.", "show": "rock", "word": "ROCKS!"},
    {"q": "What carries the salt down to the sea? Rivers, or the wind?", "right": "RIVERS", "wrong": ["WIND"],
     "rev": "Rivers! They carry the tiny bits of salt all the way down.", "show": "hills", "word": "RIVERS!"},
    {"q": "When the sun warms the sea, what goes up into the air? The water, or the salt?", "right": "WATER", "wrong": ["SALT"],
     "rev": "The water! It rises as water vapor, and the salt stays in the sea.", "show": "seaup", "word": "WATER!"},
    {"q": "What was left on the rock when the little pool dried? Salt, or sand?", "right": "SALT", "wrong": ["SAND"],
     "rev": "White salt! The water went away, and the salt stayed on the rock.", "show": "pool", "word": "SALT!"},
    {"q": "Does river water have lots of salt, or only a tiny bit?", "right": "A TINY BIT", "wrong": ["LOTS"],
     "rev": "Only a tiny bit! Rain keeps filling the rivers with fresh water.", "show": "jars", "word": "TINY BIT!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the white salt on the rock is on frame one
    S("gbeach", BR, "Why is the ocean salty, Gizmo? Look! The sea left white sparkles all over this rock!", who="pal", q=True, tag="hook: why is the ocean salty?",
      cam2=W(BR, .92), pcam=PBR, pcam2=W(PBR, .94), props=[POOL()], move={"pal": (1020, 960, .42)}, hide=["gizmo"],
      fx=[*pool_state(False, True), ("fromto", 0, "#{p}pl-gw", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), PULSE(0.3, "#{p}pl-salt", 3, 1.05), FACE(0.02, "pal", "wow"), *POINTL("w:Look!")],
      words=[("w:sparkles", "SALT?", .74, .26, .9, "sun", (.5, .32), .9)]),
    S("gbeach", PAIR("gbeach", 1150), "I'm Gizmo, and this is my little helper, Pal. Today, we follow the salt, all the way back to where it starts!", tag="hook: Gizmo and Pal",
      cam2=PAIR("gbeach", 1080), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:follow")],
      words=[("w:Gizmo,", "GIZMO", .3, .3, .9, "pill", (.5, .32), .9), ("w:Pal.", "PAL", .74, .4, .9, "pill", (.5, .3), .8)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: the salty rock
    S("gbeach", WIDE, "Splash! This morning, a big wave sprayed sea water onto the flat rock, and filled a little pool.", part=1, trans="iris", tag="the splash",
      cam2=(1000, 560, 1800), pcam=(1420, 700, 1500), pcam2=(1430, 700, 1440), props=[POOL(), SPL],
      fx=[*SPLASH("w:Splash!"), PULSE("w:pool.", "#{p}pl-water", 1, 1.08), FACE(0.02, "pal", "wow"), HOP("w:Splash!", "pal"), HOP("w:wave", "gizmo"), PULSE("w:rock,", "#{p}pl", 1, 1.04)],
      words=[("w:Splash!", "SPLASH!", .7, .3, 1.0, "sun", (.5, .32), .9)]),
    S("gbeach", POOLC, "Then the warm sun shone on the pool, all morning long. And little by little, the water went away.", part=1, tag="the pool dries",
      cam2=W(POOLC, .94), pcam=PPOOL, pcam2=W(PPOOL, .94), props=[POOL()], fx=[DRY("w:little:1", "#{p}pl-water", 3.6), ON("w:away.", "#{p}pl-salt", "white salt is left")],
      words=[("w:sun", "SUNSHINE", .7, .26, .8, "sun", (.5, .32), .8)]),
    S("gbeach", PC("gbeach", 700), "And now there's only this white stuff left. It's salt! Gizmo, was the salt hiding in the sea water?", who="pal", part=1, tag="Pal: salt was hiding?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:salt!", "pal"), *POINTL("w:hiding")],
      words=[("w:salt!", "SALT!", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbeach", GC("gbeach", 900), "It was! Sea water has salt mixed right into it, so well mixed in that you can't see it.", part=1, tag="Gizmo: mixed in",
      cam2=GC("gbeach", 840), pcam=GP("gbeach"), pcam2=W(GP("gbeach"), .95), hide=["pal"], fx=[HOP("w:was!"), *WIDEARMS("w:mixed:1"), HOP("w:see")],
      words=[("w:mixed:1", "MIXED IN!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "It dissolves, a bit like sugar stirred into a drink. It's still there, in tiny, tiny bits.", part=1, tag="board: dissolved",
      pcam=PBOARD, props=[b_glass()], cam2=W(BOARD, .9), fx=[PULSE("w:dissolves,", "#{p}gl", 1, 1.03), PULSE("w:sugar", "#{p}gl", 1, 1.03), ON("w:still", "#{p}gl-d", "the tiny bits of salt in the water"), ON("w:tiny,:2", "#{p}gl-g0", "")],
      words=[("w:dissolves,", "DISSOLVED!", .76, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "And most of the salt in the sea is the same kind as the salt on your table at home.", part=1, tag="board: table salt",
      pcam=PBOARD, props=[b_shaker()], cam2=W(BOARD, .9), fx=[PULSE("w:sea", "#{p}sk-b", 1, 1.04), PULSE("w:table", "#{p}sk-a", 1, 1.04)],
      words=[("w:same", "THE SAME!", .5, .2, .9, "sun", (.5, .3), .8)]),
    S("gbeach", PC("gbeach", 700), "So who put all that salt in the sea? Is there a giant salt shaker up in the sky?", who="pal", part=1, tag="Pal: a giant salt shaker?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *ARMS("w:giant", "pal", 45, -45, 1.2), HOP("w:sky?", "pal")],
      words=[("w:giant", "GIANT?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbeach", PAIR("gbeach", 1150), "Ha ha! No giant salt shaker. But here's a clue. Look where that river runs into the sea.", part=1, tag="Gizmo: a clue",
      cam2=PAIR("gbeach", 1060), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[HOP("w:Ha:1"), *IDEA("w:clue."), *POINT("w:look"), FACE("w:river", "pal", "wow")],
      words=[("w:clue.", "A CLUE!", .8, .24, .9, "sun", (.5, .32), .9)]),
    S("ghills", HILLS, "All over the world, rivers flow down into the sea. And every river brings some salt with it!", part=1, tag="rivers bring salt",
      cam2=W(HILLS, .95), pcam=PHILLS, pcam2=W(PHILLS, .96), props=[FLOWH],
      fx=[ON("w:rivers", "#{p}fh-a0", ""), ON("w:flow", "#{p}fh-a1", ""), ON("w:down", "#{p}fh-a2", ""), ON("w:sea.", "#{p}fh-a3", "arrows down the river to the sea")], hide=["gizmo", "pal"],
      words=[("w:salt", "SALT!", .82, .32, .9, "sun", (.5, .32), .9)]),
    S("gbeach", PC("gbeach", 700), "A river? But river water isn't salty, is it?", who="pal", part=1, tag="Pal: river water isn't salty",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:river?", "pal")],
      words=[("w:salty,", "NOT SALTY?", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Not very. River water has only a teeny bit of salt. Rain keeps filling the rivers with fresh water. The sea has lots!", part=1, tag="board: river jar and sea jar",
      pcam=PBOARD, props=[b_jars()], cam2=W(BOARD, .9), fx=[ON("w:teeny", "#{p}jr-r", "a ring around the river jar"), PULSE("w:Rain", "#{p}jr-r", 1, 1.04), OFF("w:lots!", "#{p}jr-r"), ON("w:lots!", "#{p}jr-s", "a ring around the sea jar")],
      words=[("w:teeny", "A TEENY BIT", .3, .3, .7, "sun", (.3, .32), .7), ("w:lots!", "LOTS!", .74, .3, .9, "sun", (.72, .32), .9)]),
    S("gbeach", PC("gbeach", 700), "Then where does the river get its teeny bit of salt from?", who="pal", part=1, tag="Pal: where does the river get it?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *POINTL("w:river")],
      words=[("w:where", "WHERE?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbeach", PAIR("gbeach", 1150), "From high up in the mountains, where the river begins. Hold on, Pal. Up the river we go!", part=1, tag="up the river we go",
      cam2=PAIR("gbeach", 1250), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), 1.05), fx=[*IDEA("w:mountains,"), HOP("w:Hold", "pal"), FLY("w:Up", "gizmo", 760, -260, 1.8), FLY("w:Up", "pal", 1020, -240, 1.8)],
      words=[("w:mountains,", "MOUNTAINS!", .3, .3, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: up the river to the rocks
    S("gmount", MW, "Up, up, up they fly, to the top of the mountain. The air is cool, and there are rocks everywhere.", part=2, trans="iris", tag="the mountain top",
      cam2=(980, 560, 1800), pcam=TWO("gmount"), pcam2=W(TWO("gmount"), .95), move={"gizmo": (180, 700, .58), "pal": (420, 720, .42)},
      fx=[FLY(0.1, "gizmo", 420, 900, 2.6), FLY(0.3, "pal", 720, 905, 2.6), FACE("w:rocks", "pal", "wow")],
      words=[("w:rocks", "ROCKS!", .74, .3, .9, "sun", (.5, .32), .9)]),
    S("gmount", MSTREAM, "Look, Gizmo! A little stream, trickling down between the rocks. This is where the river begins! But I can't see any salt.", who="pal", part=2, tag="Pal: the stream begins",
      cam2=W(MSTREAM, .94), pcam=PSTREAM, pcam2=W(PSTREAM, .94), fx=[PULSE("w:stream,", "#{p}sb", 1, 1.0), FACE("w:salt.", "pal", "sad")],
      words=[("w:stream,", "A STREAM!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("gmount", MW, "Wait and watch, Pal. A rain cloud is coming over the mountain.", part=2, tag="Gizmo: a rain cloud",
      cam2=(980, 560, 1800), pcam=TWO("gmount"), pcam2=W(TWO("gmount"), 1.04), props=[CLOUD(1500, 220, .8)], fx=[*POINT("w:cloud"), DRIFT(0.2, "#{p}rc", -160, 4.0), FACE("w:cloud", "pal", "wow")],
      words=[("w:cloud", "RAIN CLOUD", .45, .3, .8, "pill", (.5, .3), .7)]),
    S("gmount", MW, "Pitter, patter! The rain falls on the rocks, and runs down into the little stream.", part=2, tag="the rain falls",
      cam2=(980, 560, 1820), pcam=(1360, 560, 1700), pcam2=(1370, 560, 1600), props=[CLOUD(1300, 200, .95), BITS],
      fx=[ON(0.1, "#{p}rc-rain"), FALL(0.1, "#{p}rc-rain", 4.8, 4), ON("w:runs", "#{p}sb-b", "tiny bits ride down the stream"), ("fromto", "w:runs", "#{p}sb-b", {"y": -40}, {"y": 60, "duration": 2.4, "ease": "none"}, "")],
      words=[("w:Pitter,", "PITTER, PATTER!", .32, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "Rain water is a tiny bit acidic. So, little by little, it dissolves tiny bits of salt right out of the rocks!", part=2, tag="board: rain dissolves salt",
      pcam=PBOARD, props=[b_rock()], cam2=W(BOARD, .9), fx=[ON(0.1, "#{p}rr-rain"), FALL(0.1, "#{p}rr-rain", 5.6, 4), ON("w:dissolves", "#{p}rr-bits", "tiny bits of salt come out of the rock"), ON("w:rocks!", "#{p}rr-g0", "")],
      words=[("w:salt", "SALT FROM ROCKS", .5, .22, .7, "sun", (.5, .3), .7)]),
    S("gmount", PC("gmount", 720), "Out of the rocks? But they're so tiny! How can we see them?", who="pal", part=2, tag="Pal: so tiny",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:tiny!", "pal")],
      words=[("w:tiny!", "SO TINY!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gmount", GC("gmount", 880), "With my zoom screen! Beep, boop, zoom in on a raindrop...", part=2, tag="Gizmo: zoom screen",
      cam2=GC("gmount", 760), pcam=GP("gmount"), pcam2=W(GP("gmount"), .92), hide=["pal"], fx=[*IDEA("w:zoom:1"), HOP("w:Beep,")],
      words=[("w:zoom:1", "ZOOM!", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "There they are! Tiny bits of salt, taken from the rocks, floating in the rain water.", part=2, tag="board: the zoomed raindrop",
      pcam=PBOARD, props=[b_drop()], cam2=W(BOARD, .92), fx=[ON("w:There", "#{p}dz-bits", "the tiny bits of salt in the drop"), PULSE("w:floating", "#{p}dz-bits", 2, 1.06)],
      words=[("w:There", "THERE!", .78, .26, .9, "sun", (.5, .3), .9)]),
    S("gmount", PC("gmount", 720), "And the stream takes the salty bits along for a ride!", who="pal", part=2, tag="Pal: along for a ride",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *ARMS("w:ride!", "pal", 45, -45, 1.0), HOP("w:ride!", "pal")],
      words=[("w:ride!", "WHEE!", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("ghills", HILLS, "Down the mountain, little streams join together, and the river grows bigger and bigger, all the way down to the sea.", part=2, tag="down the river to the sea",
      cam2=W(HILLS, .95), pcam=PHILLS, pcam2=W(PHILLS, .96), props=[FLOWH],
      fx=[ON("w:Down", "#{p}fh-a0", ""), ON("w:join", "#{p}fh-a1", ""), ON("w:bigger:2", "#{p}fh-a2", ""), ON("w:sea.", "#{p}fh-a3", "arrows down the river to the sea"), FLY(0.2, "gizmo", 1100, 420, 5.0), FLY(0.4, "pal", 1300, 450, 5.0), HOP("w:bigger:1", "pal")],
      words=[("w:sea.", "TO THE SEA!", .84, .5, .8, "sun", (.5, .52), .8)]),
    S("paper_gz", BOARD, "And there are rivers all over the world. Every year, they carry about four billion tons of salt into the sea!", part=2, tag="board: four billion tons",
      pcam=PBOARD, props=[b_world()], cam2=W(BOARD, .9), fx=[ON("w:rivers", "#{p}wd-a0", ""), ON("w:world.", "#{p}wd-a1", ""), ON("w:carry", "#{p}wd-a2", ""), ON("w:tons", "#{p}wd-a3", "salt from every river into the sea")],
      words=[("w:billion", "4 BILLION TONS!", .5, .22, .7, "sun", (.5, .3), .7)]),
    S("gmount", PC("gmount", 720), "Four billion tons! That's so much salt! But wait. River water has only a teeny bit. So how does the sea get so salty?", who="pal", part=2, tag="Pal: how does the sea get so salty?",
      cam2=PC("gmount", 660), pcam=W(PP("gmount"), 1.1), pcam2=W(PP("gmount"), .72), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:tons!", "pal"), FACE("w:wait.", "pal", "sad"), *POINTL("w:salty?")],
      words=[("w:salty?", "SO SALTY?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gmount", PAIR("gmount", 1150), "That's the sun's secret trick. Back to the beach, Pal!", part=2, tag="Gizmo: the sun's secret trick",
      cam2=PAIR("gmount", 1250), pcam=TWO("gmount"), pcam2=W(TWO("gmount"), 1.05), fx=[*IDEA("w:secret"), FLY("w:Back", "gizmo", 760, -260, 1.8), FLY("w:Back", "pal", 1040, -240, 1.8), FACE("w:sun's", "pal", "happy")],
      words=[("w:secret", "A SECRET TRICK!", .3, .3, .7, "sun", (.5, .32), .7)]),
    # ---------------------------------------------------------------- PART 3: the sun's trick
    S("gbeach", WIDE, "Back at the beach, the sun is high and hot. It shines down and warms the top of the sea.", part=3, trans="iris", tag="back at the beach",
      cam2=(1000, 560, 1820), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .95), props=[POOL()], move={"gizmo": (180, 700, .6), "pal": (420, 720, .42)},
      fx=[*pool_state(False, True), FLY(0.1, "gizmo", 480, 950, 2.4), FLY(0.3, "pal", 800, 960, 2.4), FACE("w:warms", "pal", "happy")],
      words=[("w:hot.", "HOT SUN!", .74, .3, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "When the sun heats the sea, the water turns into a gas called water vapor, and up it rises, into the air!", part=3, tag="board: water vapor rises",
      pcam=PBOARD, props=[b_seaup()], cam2=W(BOARD, .9), fx=[ON("w:heats", "#{p}su-h", "warm lines"), RISEV("w:gas,", "#{p}su-v", 3.0)],
      words=[("w:vapor.", "WATER VAPOR", .78, .3, .7, "sun", (.5, .3), .7)]),
    S("gbeach", PC("gbeach", 700), "Up goes the water! But what about the salt? Does the salt fly up too?", who="pal", part=3, tag="Pal: does the salt fly up too?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *ARMS("w:Up", "pal", 60, -60, 1.0), HOP("w:too?", "pal")],
      words=[("w:salt?", "THE SALT?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "No! Only the water goes up. When the water rises into the air, the salt is left behind, in the sea.", part=3, tag="board: the salt stays",
      pcam=PBOARD, props=[b_seaup()], cam2=W(BOARD, .9), fx=[("fromto", 0, "#{p}su-v", {"opacity": 1, "y": -60}, {"opacity": 1, "y": -110, "duration": 4.0, "ease": "none"}, "the vapor keeps rising"),
                                                             ON("w:salt", "#{p}su-g0", "a ring around the salt left in the sea"), PULSE("w:behind,", "#{p}su-g0", 2, 1.03)],
      words=[("w:behind,", "THE SALT STAYS!", .78, .3, .6, "sun", (.5, .3), .7)]),
    S("gbeach", PAIR("gbeach", 1150), "So the water goes up, and the salt stays down! Just like on our rock!", who="pal", part=3, tag="Pal: water up, salt down",
      cam2=PAIR("gbeach", 1060), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[*ARMS("w:up,", "pal", 60, -60, .8), HOP("w:down!", "pal"), HOP("w:rock!", "gizmo")],
      words=[("w:up,", "UP!", .88, .3, 1.0, "sun", (.6, .3), .9), ("w:down!", "DOWN!", .88, .5, 1.0, "sun", (.6, .4), .9)]),
    S("gsky", WIDE, "High up in the sky, the water vapor cools off, and turns back into tiny drops of water. They make a cloud!", part=3, tag="the vapor makes a cloud",
      cam2=(1000, 520, 1800), pcam=(1360, 560, 1700), pcam2=(1320, 420, 1150), props=[WCLOUD(1300, 300, .9)],
      fx=[("fromto", 0.1, "#{p}wc", {"scale": .3, "opacity": .2, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": 3.4, "ease": "power1.out"}, "the cloud grows"), HOP("w:cools", "pal"), FACE("w:cloud!", "pal", "wow"), *POINT("w:cloud!")],
      words=[("w:cloud!", "A CLOUD!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("gsky", WIDE, "The wind blows the cloud over the land, and the rain falls again on the mountain rocks.", part=3, tag="rain over the land again",
      cam2=(1000, 540, 1800), pcam=(1260, 640, 1300), pcam2=(1310, 600, 1550), props=[WCLOUD(1300, 300, .9)],
      fx=[DRIFT(0.1, "#{p}wc", -250, 4.0), ON("w:rain", "#{p}wc-rain"), FALL("w:rain", "#{p}wc-rain", 3.6, 3), HOP("w:again", "pal")],
      words=[("w:rain", "RAIN AGAIN!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Rain takes more salt from the rocks, rivers carry it to the sea, and the sun lifts away only the water.", part=3, tag="board: round and round",
      pcam=PBOARD, props=[b_cycle()], cam2=W(BOARD, .92), fx=[PULSE("w:Rain", "#{p}cy-k3", 1, 1.06), PULSE("w:rivers", "#{p}cy-k0", 1, 1.06), PULSE("w:sun", "#{p}cy-k1", 1, 1.06), PULSE("w:water.", "#{p}cy-k2", 1, 1.06)],
      words=[("w:rivers", "ROUND AND ROUND", .5, .2, .6, "sun", (.5, .3), .7)]),
    S("gbeach", PC("gbeach", 700), "Round and round it goes! And every time, a little more salt stays in the sea.", who="pal", part=3, tag="Pal: a little more salt",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), ("sway", "w:Round:1", "pal", 6, 4), HOP("w:sea.", "pal")],
      words=[("w:more", "MORE SALT!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbeach", GC("gbeach", 900), "Yes! It has gone on for a very, very long time, so the salt built up and up. That's why the ocean is salty!", part=3, tag="Gizmo: that's why",
      cam2=GC("gbeach", 840), pcam=GP("gbeach"), pcam2=W(GP("gbeach"), .95), hide=["pal"], fx=[HOP("w:Yes!"), *WIDEARMS("w:built"), *IDEA("w:That's")],
      words=[("w:long", "A LONG, LONG TIME", .74, .2, .55, "sun", (.5, .32), .7)]),
    S("gwindow", WIDE, "Back in the lab, Pal checks the dish of sea water left by the sunny window.", part=3, trans="iris", tag="the dish by the window",
      cam2=(960, 560, 1800), pcam=(1120, 640, 1500), pcam2=(1130, 660, 1440), props=[DISH()], fx=[*pool_state(), FLY(0.2, "pal", 1270, 890, 2.0), FACE("w:dish", "pal", "wow")],
      words=[("w:dish", "THE DISH!", .5, .26, .9, "sun", (.5, .3), .9)]),
    S("gwindow", (960, 700, 900), "Look! The water has gone into the air, and the salt stayed in the dish, just like on the rock!", who="pal", part=3, tag="Pal: the salt stayed in the dish",
      cam2=(960, 710, 820), pcam=(960, 700, 1100), pcam2=(960, 710, 1040), props=[DISH()], hide=["gizmo"],
      fx=[DRY(0.2, "#{p}ds-water", 2.8), ON("w:salt", "#{p}ds-salt", "white salt left in the dish"), ON("w:dish,", "#{p}ds-g0", "")],
      words=[("w:salt", "SALT!", .5, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gwindow", PAIR("gwindow", 1500), "The sun takes the water, and the salt stays behind. Now I know why the ocean is salty!", who="pal", part=3, tag="Pal: now I know",
      cam2=PAIR("gwindow", 1420), pcam=(1180, 700, 1500), pcam2=(1180, 700, 1440), props=[DISH()], fx=[*pool_state(), ("fromto", 0, "#{p}ds-water", {"scale": 0}, {"scale": 0, "duration": .01}, ""),
                                                                                              ("fromto", 0, "#{p}ds-salt", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), HOP("w:know", "pal"), *IDEA("w:know")],
      words=[("w:know", "NOW I KNOW!", .5, .26, .8, "sun", (.5, .3), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about the salty sea?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .78, .24, .9, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    if b["show"] == "rock":
        q = dict(place="paper_gz", props=[b_rock()], fx=[ON(0.2, "#{p}rr-bits"), ON(0.2, "#{p}rr-rain"), FALL(0.2, "#{p}rr-rain", 6.0, 5)]); r = dict(place="paper_gz", props=[b_rock()], fx=[ON(0.2, "#{p}rr-rain"), FALL(0.2, "#{p}rr-rain", 4.0, 3), ON(0.2, "#{p}rr-bits"), ON(0.4, "#{p}rr-g0")])
    elif b["show"] == "hills":
        q = dict(place="ghills", props=[FLOWH], fx=[FLY(0.2, "gizmo", 700, 300, 5.0), FLY(0.2, "pal", 900, 330, 5.0)]); r = dict(place="ghills", props=[FLOWH], fx=[ON(0.2 + .4 * k, f"#{{p}}fh-a{k}") for k in range(4)])
    elif b["show"] == "seaup":
        q = dict(place="paper_gz", props=[b_seaup()], fx=[ON(0.2, "#{p}su-h"), RISEV(0.3, "#{p}su-v", 4.0)]); r = dict(place="paper_gz", props=[b_seaup()], fx=[RISEV(0.1, "#{p}su-v", 2.0), ON(0.6, "#{p}su-g0")])
    elif b["show"] == "pool":
        q = dict(place="gbeach", props=[POOL()], fx=[DRY(0.3, "#{p}pl-water", 4.0)]); r = dict(place="gbeach", props=[POOL()], fx=[*pool_state(False, True), ON(0.3, "#{p}pl-gw"), PULSE(0.6, "#{p}pl-salt", 2, 1.05)])
    else:
        q = dict(place="paper_gz", props=[b_jars()], fx=[]); r = dict(place="paper_gz", props=[b_jars()], fx=[ON(0.3, "#{p}jr-r")])
    def cams(pl):
        if pl == "paper_gz": return dict(cam=QCAM, cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04))
        if pl == "ghills": return dict(cam=HILLS, cam2=W(HILLS, .96), pcam=PHILLS, pcam2=W(PHILLS, .96))
        return dict(cam=(1350, 700, 1300), cam2=(1400, 720, 1100), pcam=PBR, pcam2=W(PBR, .9))
    cq = cams(q["place"]); cr = cams(r["place"])
    if r["place"] == "gbeach": cr = dict(cam=(1430, 740, 1000), cam2=(1460, 740, 900), pcam=PPOOL, pcam2=W(PPOOL, .94))
    QUIZ.append(S(q["place"], cq.pop("cam"), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=q["props"], hide=["pal"] if q["place"] == "gbeach" else (["gizmo", "pal"] if q["place"] == "ghills" else []),
                  fx=q["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")], **cq))
    QUIZ.append(S(r["place"], cr.pop("cam"), b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=r["props"], hide=["pal", "gizmo"] if r["place"] in ("gbeach", "ghills") else [],
                  fx=r["fx"], words=[(f"w:{b['rev'].split()[0]}", b["word"], .8, .3, .8, "sun", (.5, .3), .8)], **cr))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + Gizmo's main intro again (no like-and-subscribe on Gizmo)
    S("gbeach", PAIR("gbeach", 1200), "Thanks for following the salt with us, friends! See you soon!", tag="goodbye", cam2=PAIR("gbeach", 1140), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96),
      props=[POOL()], fx=[*pool_state(False, True), WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:soon!", "pal")],
      words=[("w:See", "BYE-BYE!", .8, .24, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("paper_gz", "ghills") and _s.get("who") == "pal": pass

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep23_short1", "title": "Where Does Beach Salt Come From? Gizmo Explains", "band": ("SALT ON", "THE ROCK?"), "thumb_text": "SPARKLES!", "part": 1,
     "extra_first": [S("gbeach", POOLC, "Why is there white salt on this rock? Watch!", who="pal", part=1, q=True, tag="hook: salt on the rock?", cam2=W(POOLC, .92),
                       pcam=PPOOL, pcam2=W(PPOOL, .92), props=[POOL()], fx=[*pool_state(False, True), PULSE(0.3, "#{p}pl-salt", 3, 1.05)],
                       words=[("w:salt", "?", .76, .28, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep23_short2", "title": "Can Rain Take Salt Out of Rocks? Gizmo Explains", "band": ("SALT FROM", "ROCKS?"), "thumb_text": "PITTER PATTER!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "Can rain take salt out of a rock? Look closely!", who="pal", part=2, q=True, tag="hook: salt from rocks?", cam2=W(BOARD, .92),
                       pcam=PBOARD, pcam2=W(PBOARD, 1.04), props=[b_rock()], fx=[ON(0.1, "#{p}rr-rain"), FALL(0.1, "#{p}rr-rain", 3.0, 2)],
                       words=[("w:rock?", "?", .76, .26, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep23_short3", "title": "Why Does Salt Stay in the Sea? Gizmo Explains", "band": ("WHY DOES", "SALT STAY?"), "thumb_text": "WATER UP!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "What happens when the sun warms the sea? Watch this!", part=3, q=True, tag="hook: the sun's trick?", cam2=W(BOARD, .92),
                       pcam=PBOARD, pcam2=W(PBOARD, 1.04), props=[b_seaup()], fx=[ON(0.1, "#{p}su-h"), RISEV(0.2, "#{p}su-v", 2.6)],
                       words=[("w:sea?", "?", .78, .26, 1.4, "sun", (.5, .3), 1.4)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep23": {"place": "gbeach", "cam": (1420, 740, 900), "actors": [],
                "props": [(lambda p: A.pool(p).replace(f'id="{p}-salt" opacity="0"', f'id="{p}-salt" opacity="1"').replace(f'<g id="{p}-water">', f'<g id="{p}-water" opacity="0">'), 1470, 752, 1.5)],
                "words": [("SPARKLES!", 960, 220, 170, "sun")]},
    "gc_ep23_short1": {"place": "gbeach", "cam": (1470, 760, 900), "actors": [],
                       "props": [(lambda p: A.pool(p).replace(f'id="{p}-salt" opacity="0"', f'id="{p}-salt" opacity="1"').replace(f'<g id="{p}-water">', f'<g id="{p}-water" opacity="0">'), 1470, 752, 1.2)],
                       "words": [("SPARKLES!", 540, 1640, 180, "sun")]},
    "gc_ep23_short2": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.rockrain(p).replace(f'id="{p}-rain" opacity="0"', f'id="{p}-rain" opacity="1"').replace(f'id="{p}-bits" opacity="0"', f'id="{p}-bits" opacity="1"'), 960, 720, .95)],
                       "words": [("PITTER PATTER!", 540, 1640, 140, "sun")]},
    "gc_ep23_short3": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.seaup(p).replace(f'id="{p}-v" opacity="0"', f'id="{p}-v" opacity="1"').replace(f'id="{p}-h" opacity="0"', f'id="{p}-h" opacity="1"'), 960, 820, .85)],
                       "words": [("WATER UP!", 540, 1640, 170, "sun")]},
}
