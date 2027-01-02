"""gc_ep29: "Where Does Sand Come From?" - Gizmo Explains cartoon explainer (daily run Dec 22 2026, session_014CFVfWRd1a5jUKYEcEZ7hr).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, Gizmo and Pal talking, ONE quiz at the end, the goodbye, Gizmo's main intro.

The story: Pal is building a sandcastle and needs more sand; where does it all come from? Part 1 (what sand is): in the lab, a little pile of sand
looks smooth like brown sugar, but under the magnifier it is grains, each a tiny bit of rock, jagged or round, tan, smoky white and black; a grain is
about as thick as a penny; every grain was once part of a mountain, so up they fly. Part 2 (how rocks break): on the mountain a big rock has a crack;
hot days and cool nights make a rock swell and shrink a tiny bit until it cracks and pieces break off; water, ice and wind break rocks smaller and
smaller; it is too slow to watch (thousands, even millions of years); the stream and the river carry the bits down, bumping and rolling, worn smaller
and smoother; the round grains came a long way. Part 3 (the beach): waves and tides wear the bits into sand; some white sand comes from parrotfish that
grind up coral; black sand from old lava rock, pink sand from tiny shells; Pal's castle is made of bits of a mountain. Three kinds of problem:
something too small to see, something too slow to watch, something too far away. Nobody is in danger; what a child could copy is looking at sand
closely and building a sandcastle.

FACTS, read at the source on Dec 22 2026 about 10:20 PM ET by the page reader (every page answered; [WON] was a stored copy):
 [CV] The Conversation, "Curious Kids: Where does beach sand come from?" (David R. Montgomery, University of Washington): "you can see individual
      grains of sand, which are just bigger bits of rock."  "Different colors of sand come from different minerals, like khaki feldspar, smoky white
      quartz, green olivine or black basalt."  "These particles are between about half a millimeter and 2 millimeters in size - roughly as thick as a
      penny."  "As they flow down to the sea, all this sediment is ground up and worn down in nature's version of a rock tumbler."  "Angular grains of
      the same type of sand have not traveled as far as smooth round grains, which have been more worn down."  "pick up a handful of sand and look
      closely at it."
 [NO] NOAA Ocean Service, "How does sand form?": "Sand forms when rocks break down from weathering and eroding over thousands and even millions of
      years."  "rocks slowly travel down rivers and streams, constantly breaking down along the way."  "Once they make it to the ocean, they further
      erode from the constant action of waves and tides."  parrotfish "grind up the inedible calcium-carbonate reef material (made mostly of coral
      skeletons) in their guts"  "The famous white-sand beaches of Hawaii, for example, actually come from the poop of parrotfish."  "Black sand comes
      from eroded volcanic material such as lava, basalt rocks"  pink beaches "results from the perpetual decay of single-celled, shelled organisms
      called foraminifera."
 [OG] OneGeology Kids, "Sand": "Sand comes from rocks that have been broken up by weathering."  "Hot days and cool nights make rocks expand and
      contract."  "Large blocks are broken down into smaller and smaller pieces."
 [SB] Science Buddies, "Weathering: Where Does Sand Come From?": "Water, ice, wind, living organisms, and gravity break rocks, soils, and sediments
      into smaller particles"
 [MSU] Michigan State University Extension (Tracy D'Augustino): "Our beach sand started as part of a distant mountain weathered by wind and water."
 [WON*] Wonderopolis: "Waves and tides erode the rocks and particles further until they become sand."
 NOT said: which minerals by name (quartz, feldspar: not needed), the size in millimetres (the penny says it), Hawaii by name, desert sand, how a crack
 grows by freezing water (the pages say ice breaks rocks, not how). Story, not facts: the robots, the castle, the magnifier.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep03 as A3      # ghills, flow arrows
import art_gc_ep23 as A23     # Pal, gbeach, gmount
import art_gc_ep29 as A       # this story's props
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
SRC = ("Where the facts come from: The Conversation (Curious Kids: Where does beach sand come from?, David R. Montgomery, University of Washington), "
       "NOAA Ocean Service (How does sand form?), OneGeology Kids (Sand), Science Buddies (Weathering: Where Does Sand Come From?), Michigan State "
       "University Extension (Where does the sand on the beach come from?), Wonderopolis (Where Does the Sand on Beaches Come From?).")
EP = {"id": "gc_ep29", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "Where Does Sand Come From? Gizmo Explains", "thumb_text": "TINY ROCKS!", "series": "Gizmo Explains",
      "description": ("Where does sand come from? Pal, Gizmo's little helper robot, needs more sand for her sandcastle, so she and Gizmo follow "
                      "the sand all the way back to where it began. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that sand is made of grains, and each grain is a tiny bit of rock, jagged or smooth and round, in many colors; "
                      "that a grain is about as thick as a penny; that hot days and cool nights, water, ice and wind break big rocks into smaller "
                      "and smaller pieces over thousands, even millions of years; that streams and rivers carry the bits down to the sea, wearing "
                      "them smaller and smoother like a rock tumbler; that waves and tides wear them into sand; and that some white sand comes "
                      "from parrotfish that grind up coral, black sand from old lava rock and pink sand from tiny shells.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["where does sand come from", "what is sand made of", "sand for kids", "how is sand made", "beach sand for kids", "weathering for kids",
               "erosion for kids", "parrotfish sand", "rocks for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "earth science for kids"]}

# ------------------------------------------------------------------ stages
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gbeach": [GZ(480, 950), PL(800, 960)],
          "gbench": [GZ(380, 860), PL(700, 870)],
          "gmount": [GZ(420, 900, .58), PL(720, 905)],
          "ghills": [GZ(760, 300, .3), PL(940, 330, .22)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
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
    o = {"svgOrigin": org} if org else {"transformOrigin": "50% 50%"}      # a whole board or prop pulses about a fixed point (a bounding-box origin moved boards in the stills)
    return ("to", at, sel, dict({"scale": s, "duration": .22, "yoyo": True, "repeat": n}, **o), "it pulses")
def SET(sel, **v): return ("fromto", 0, sel, dict(v), dict(v, duration=.01), "")
def LEAN(at, degs, who): return ("to", at, "#{p}%s" % who, {"keyframes": [{"rotation": d, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"} for d in degs]}, f"{who} leans" if who == "pal" else "")
def SWELL(at, sel, n=4, s=1.05):
    return ("to", at, sel, {"keyframes": [{"scale": (s if k % 2 == 0 else 1.0), "svgOrigin": "0 -230", "duration": .55, "ease": "sine.inOut"} for k in range(n)]}, "the rock swells and shrinks a tiny bit")
def WASH(at, sel, n=3, d=1.3):
    return ("to", at, sel, {"keyframes": [{"y": (-46 if k % 2 == 0 else 20), "duration": d / 2, "ease": "sine.inOut"} for k in range(2 * n)] + [{"y": 0, "duration": .4}]}, "the wave rolls in and out")
def SWIM(at, sel, dx, d=2.4): return ("fromto", at, sel, {"x": dx}, {"x": 0, "duration": d, "ease": "sine.out"}, "the parrotfish swims in")
def NIBBLE(at, sel, n=4): return ("to", at, sel, {"x": -26, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the parrotfish nibbles the coral")
def DROP(at, sel, d=.7): return ("fromto", at, sel, {"y": -260, "opacity": 0}, {"y": 0, "opacity": 1, "duration": d, "ease": "bounce.out"}, "a piece of rock drops off")
def POUR(at, sel, d=1.6): return ("fromto", at, sel, {"scale": .15, "svgOrigin": "0 0"}, {"scale": 1, "svgOrigin": "0 0", "duration": d, "ease": "power1.out"}, "the pile of sand grows")
def B_(name, fn, y=830, k=.74, pk=.6, py=800): return prop(name, fn, 960, y, k, False, p=(960, py, pk))

# ------------------------------------------------------------------ cameras and props
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
SW = (1000, 640, 1800); PSW = (820, 660, 2500)                      # the beach, wide
HK = (1000, 780, 1300); PHK = (960, 790, 1800)                      # the beach: Pal and her castle
BW = (1040, 600, 1500); PBW = (960, 590, 1900)                     # the bench
PILE = (1020, 640, 1000); PPILE = (930, 650, 1500)                # the bench close: Pal and the pile
MW = WIDE; PMW = (900, 640, 2600)                                   # the mountain, wide
ROCKC = (1000, 700, 1400); PROCKC = (800, 720, 2100)                # the mountain: the robots and the cracked rock
MSTREAM = (1430, 600, 1100); PSTREAM = (1440, 640, 1500)
HILLS = (1000, 600, 1900); PHILLS = (1000, 560, 1500)
PILEP = lambda: prop("sp", A.sandpile, 1150, 748, .9, False, p=(1150, 748, .9))
LENS = lambda hidden=True: prop("mg", A.magnifier_s, 1150, 560, .8, hidden, p=(1150, 560, .8))
CASTLE = lambda: prop("cs", A.castle, 1060, 1000, .8, False, p=(1020, 1000, .75))
ROCK = lambda: prop("rk", A.bigrock, 1130, 905, .75, False, p=(1060, 905, .7))
FOAM = lambda: prop("fm", A.foam, 960, 800, 1.1, False, p=(960, 800, 1.1))
STREAM = prop("st", A.streamrocks, 1460, 700, 1.0, False, p=(1460, 700, 1.0))
FLOWH = prop("fh", lambda p: A3.flow(p, [(220, 440, 380, 620), (480, 680, 820, 740), (950, 800, 1350, 780), (1450, 740, 1640, 680)]), 0, 0, 1.0, False, p=(0, 0, 1.0))
b_grains = lambda: B_("bg", A.bd_grains, 850, .78, .62)
b_crack = lambda: B_("bc", A.bd_crack, 840, .74, .62)
b_tumble = lambda: B_("bt", A.bd_tumble, 840, .74, .62)
b_fish = lambda: B_("bf", A.bd_fish, 840, .74, .62)
b_colors = lambda: B_("bo", A.bd_colors, 850, .74, .6)

# ------------------------------------------------------------------ the end quiz (quiz.py)
BANK = [
    {"q": "What is a grain of sand? A tiny bit of rock, or a crumb?", "right": "ROCK", "wrong": ["A CRUMB"],
     "rev": "A tiny bit of rock! Some grains are jagged, and some are round.", "show": "grains", "word": "ROCK!"},
    {"q": "What makes a rock crack? Hot days and cool nights, or a song?", "right": "HOT AND COOL", "wrong": ["A SONG"],
     "rev": "Hot days and cool nights! The rock swells and shrinks, until it cracks.", "show": "crack", "word": "CRACK!"},
    {"q": "What carries the bits of rock down to the sea? A river, or a bird?", "right": "A RIVER", "wrong": ["A BIRD"],
     "rev": "A river! The bits bump and roll all the way down.", "show": "tumble", "word": "A RIVER!"},
    {"q": "Which fish helps make white sand? The parrotfish, or the goldfish?", "right": "PARROTFISH", "wrong": ["GOLDFISH"],
     "rev": "The parrotfish! It grinds up coral into fine white sand.", "show": "fish", "word": "PARROTFISH!"},
    {"q": "Black sand comes from old lava rock. True, or not true?", "right": "TRUE", "wrong": ["NOT TRUE"],
     "rev": "True! And pink sand comes from tiny shells.", "show": "colors", "word": "TRUE!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gbeach", HK, "Gizmo, where does sand come from? I need lots and lots more for my castle!", who="pal", q=True, tag="hook: where does sand come from?",
      cam2=W(HK, .94), pcam=PHK, pcam2=W(PHK, .95), props=[CASTLE()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *POINT("w:sand", "pal"), HOP("w:castle!", "pal", 2)],
      words=[("w:sand", "SAND?", .66, .3, .8, "sun", (.5, .3), .9)]),
    S("gbeach", PAIR("gbeach", 1150), "I'm Gizmo, and this is my little helper, Pal. Today, we follow the sand all the way back to where it began!", tag="hook: Gizmo and Pal",
      cam2=PAIR("gbeach", 1090), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:follow")],
      words=[("w:Gizmo,", "GIZMO", .3, .34, .7, "pill", (.3, .36), .8), ("w:began!", "WHERE FROM?", .66, .26, .6, "sun", (.5, .3), .7)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: what is sand?
    S("gbench", (880, 620, 1500), "Back in the lab, Pal pours a little pile of sand onto the bench. It looks soft, and smooth, just like brown sugar.", part=1, trans="iris", tag="the pile of sand",
      cam2=(900, 620, 1420), pcam=(780, 620, 2100), pcam2=(790, 620, 2040), props=[PILEP()], fx=[POUR("w:pours", "#{p}sp"), FACE("w:soft,", "pal", "happy"), HOP("w:sugar.", "pal")],
      words=[("w:sugar.", "SUGAR?", .7, .3, .7, "sun", (.5, .3), .8)]),
    S("gbench", PC("gbench", 700), "But what is sand, really? Is it some kind of dust? Or teeny cookie crumbs?", who="pal", part=1, tag="Pal: what is sand?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:dust?", "pal"), LEAN("w:crumbs?", [12, 12, 0], "pal")],
      words=[("w:crumbs?", "CRUMBS?", .8, .3, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Not dust, and not crumbs! Hold the magnifier over the pile, Pal, and take a really close peek.", part=1, tag="Gizmo: the magnifier",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:Not:1"), *IDEA("w:magnifier"), *POINT("w:peek.")],
      words=[("w:peek.", "PEEK!", .78, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", PILE, "Pal leans in, and peeks through the glass. Whoa! The sand is not smooth at all!", part=1, tag="Pal peeks through the magnifier",
      cam2=W(PILE, .95), pcam=PPILE, pcam2=W(PPILE, .96), props=[PILEP(), LENS()], hide=["gizmo"],
      fx=[("show", "w:leans", "mg"), ("fromto", "w:leans", "#{p}mg-m", {"y": -120}, {"y": 0, "duration": .8, "ease": "power2.out"}, "the magnifier comes over the pile"), LEAN("w:leans", [10, 10, 10, 0], "pal"), FACE("w:Whoa!", "pal", "wow"), HOP("w:all!", "pal")],
      words=[("w:Whoa!", "WHOA!", .74, .26, .8, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "Up close, the pile is made of tiny grains. And each grain is a little bit of rock. Some are jagged, and some are smooth and round.", part=1, tag="board: grains are bits of rock",
      pcam=(880, 560, 1500), pcam2=(875, 590, 1150), props=[b_grains()], cam2=W(BOARD, .93), fx=[PULSE("w:grains.", "#{p}bg", 2, 1.02, "0 -320"), PULSE("w:little", "#{p}bg", 2, 1.08, "0 -320"), ON("w:jagged,", "#{p}bg-j", "a ring around a jagged grain"), ON("w:round.", "#{p}bg-o", "a ring around a round grain")],
      words=[("w:rock.", "BITS OF ROCK", .62, .2, .6, "sun", (.5, .34), .7)]),
    S("paper_gz", BOARD, "And look at all the colors! Tan grains, smoky white grains, and little black ones, too. Different rocks make different colors.", part=1, tag="board: the colors",
      pcam=PBOARD, props=[b_grains()], cam2=W(BOARD, .93), fx=[PULSE("w:colors!", "#{p}bg", 3, 1.02, "0 -320"), PULSE("w:black", "#{p}bg", 2, 1.03, "0 -320")],
      words=[("w:colors!", "COLORS!", .66, .2, .7, "sun", (.5, .34), .8)]),
    S("gbench", PC("gbench", 700), "Ooh, I see a white one, and a black one, side by side! But how small is just one grain?", who="pal", part=1, tag="Pal: how small?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:side", "pal"), FACE("w:small", "pal", "wow")],
      words=[("w:small", "HOW SMALL?", .8, .28, .7, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Most grains of sand are only about as thick as a penny, or even thinner. Tiny, but you can still see them!", part=1, tag="board: as thick as a penny",
      pcam=PBOARD, props=[b_grains()], cam2=W(BOARD, .93), fx=[ON("w:penny,", "#{p}bg-pn", "a penny's edge beside three grains"), PULSE("w:Tiny,", "#{p}bg-pn", 2, 1.04, "560 -300")],
      words=[("w:penny,", "A PENNY", .3, .3, .6, "pill", (.3, .34), .7)]),
    S("gbench", PC("gbench", 700), "Bits of rock? But rocks are big, and hard, and heavy! How did they ever get so tiny?", who="pal", part=1, tag="Pal: how did rocks get so tiny?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *ARMS("w:heavy!", "pal", 45, -45, 1.0), HOP("w:tiny?", "pal")],
      words=[("w:tiny?", "SO TINY?", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Every grain started out as part of something much bigger, far away from here. A big, tall mountain, worn down by wind and water!", part=1, tag="Gizmo: a mountain",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*WIDEARMS("w:bigger,"), *IDEA("w:mountain!"), HOP("w:mountain!")],
      words=[("w:mountain!", "A MOUNTAIN!", .78, .26, .6, "sun", (.5, .32), .75)]),
    S("gbench", PAIR("gbench", 1150), "A mountain? Then that's where sand is made! Come on, Gizmo, let's fly up and see it!", who="pal", part=1, tag="Pal: up we fly",
      cam2=PAIR("gbench", 1250), pcam=TWO("gbench"), pcam2=W(TWO("gbench"), 1.05), fx=[FACE(0.02, "pal", "happy"), HOP("w:made!", "pal"), FLY("w:fly", "gizmo", 640, -260, 1.6), FLY("w:fly", "pal", 900, -240, 1.6)],
      words=[("w:made!", "UP WE GO!", .76, .22, .7, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: how does a big rock turn into sand?
    S("gmount", MW, "High on the mountain, the robots land by a big grey rock. A long crack runs right down its middle.", part=2, trans="iris", tag="the cracked rock",
      cam2=(980, 600, 1800), pcam=PMW, pcam2=W(PMW, .96), props=[ROCK()], move={"gizmo": (180, 700, .58), "pal": (420, 720, .42)},
      fx=[FLY(0.1, "gizmo", 420, 900, 2.6), FLY(0.3, "pal", 720, 905, 2.6), FACE("w:crack", "pal", "wow"), PULSE("w:crack", "#{p}rk", 2, 1.02, "0 -170")],
      words=[("w:crack", "A CRACK!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("gmount", PC("gmount", 720), "Who cracked this big rock? Did somebody bump into it?", who="pal", part=2, tag="Pal: who cracked it?",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *POINT("w:rock?", "pal"), HOP("w:bump", "pal")],
      words=[("w:bump", "BUMP?", .82, .28, .9, "sun", (.5, .32), .9)]),
    S("gmount", GC("gmount", 880), "Nobody bumped it, Pal. The weather did! Hot days and cool nights make a rock swell a tiny bit, and shrink again.", part=2, tag="Gizmo: the weather did",
      cam2=GC("gmount", 800), pcam=GP("gmount"), pcam2=W(GP("gmount"), .95), hide=["pal"], fx=[HOP("w:weather"), *WIDEARMS("w:swell"), *ARMS("w:shrink", "gizmo", 0, -80, .9, "Gizmo shows it shrinking")],
      words=[("w:weather", "THE WEATHER!", .78, .26, .6, "sun", (.5, .32), .75)]),
    S("paper_gz", BOARD, "Sunny day, a tiny bit bigger. Chilly night, a tiny bit smaller. Over and over, until cracks appear, and small pieces break off.", part=2, tag="board: hot and cool make cracks",
      pcam=(960, 600, 1650), pcam2=(960, 630, 1420), props=[b_crack()], cam2=W(BOARD, .93), fx=[SET("#{p}bc-moon", opacity=.2), PULSE("w:Sunny", "#{p}bc-sun", 2, 1.12, "-520 -440"), SWELL("w:bigger.", "#{p}bc-r", 2, 1.08),
                                                                     ("to", "w:Chilly", "#{p}bc-sun", {"opacity": .2, "duration": .4}, "the sun goes dim"), ("to", "w:Chilly", "#{p}bc-moon", {"opacity": 1, "duration": .4}, "the moon comes out"),
                                                                     PULSE("w:Chilly", "#{p}bc-moon", 2, 1.12, "520 -440"), ("to", "w:Over", "#{p}bc-sun", {"opacity": 1, "duration": .3}, ""), ("to", "w:over:2", "#{p}bc-moon", {"opacity": .2, "duration": .3}, ""),
                                                                     ("to", "w:until", "#{p}bc-sun", {"opacity": .2, "duration": .3}, ""), ("to", "w:until", "#{p}bc-moon", {"opacity": 1, "duration": .3}, ""),
                                                                     SWELL("w:Over", "#{p}bc-r", 4, 1.04), ON("w:cracks", "#{p}bc-c", "a crack appears"), ON("w:break", "#{p}bc-b", "small pieces break off")],
      words=[("w:cracks", "CRACK!", .5, .2, .8, "sun", (.5, .34), .8)]),
    S("gmount", ROCKC, "Water, ice and wind help, too. They break big rocks into smaller, and smaller, and smaller pieces.", part=2, tag="smaller and smaller pieces",
      cam2=W(ROCKC, .95), pcam=PROCKC, pcam2=W(PROCKC, .96), props=[ROCK()], fx=[DROP("w:break", "#{p}rk-p0"), DROP("w:smaller,:1", "#{p}rk-p1"), DROP("w:smaller,:2", "#{p}rk-p2"), FACE("w:break", "pal", "wow"), HOP("w:pieces.", "pal")],
      words=[("w:smaller,:1", "SMALLER", .7, .3, .6, "pill", (.5, .3), .7)]),
    S("gmount", PC("gmount", 720), "Then I'll watch it turn into sand, right now! Ready, rock? Go!", who="pal", part=2, tag="Pal: ready, rock? go!",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *POINT("w:Ready,", "pal"), HOP("w:Go!", "pal", 2)],
      words=[("w:Go!", "GO!", .82, .28, 1.0, "sun", (.5, .32), 1.0)]),
    S("gmount", GC("gmount", 880), "Ho ho! It's much too slow to watch, Pal. Making sand takes thousands, even millions of years.", part=2, tag="Gizmo: much too slow",
      cam2=GC("gmount", 800), pcam=GP("gmount"), pcam2=W(GP("gmount"), .95), hide=["pal"], fx=[HOP("w:Ho:1"), *POINT("w:slow"), *IDEA("w:millions")],
      words=[("w:millions", "MILLIONS OF YEARS", .76, .24, .5, "sun", (.5, .32), .65)]),
    S("gmount", PC("gmount", 720), "Millions of years! Then how do the bits get down to the beach?", who="pal", part=2, tag="Pal: how do the bits get down?",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:Millions", "pal"), FACE("w:beach?", "pal", "happy")],
      words=[("w:beach?", "HOW?", .82, .28, 1.0, "sun", (.5, .32), .9)]),
    S("gmount", MSTREAM, "See the little stream? It picks up bits of rock, and carries them down the mountain.", part=2, tag="the stream carries the bits",
      cam2=W(MSTREAM, .94), pcam=PSTREAM, pcam2=W(PSTREAM, .94), props=[STREAM], fx=[ON("w:picks", "#{p}st-b", "bits of rock in the stream"), ("fromto", "w:picks", "#{p}st-b", {"y": -50}, {"y": 70, "duration": 3.0, "ease": "none"}, "the bits ride down")],
      words=[("w:stream?", "A STREAM!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("ghills", HILLS, "The stream runs into a river, and the river flows all the way down to the sea, breaking the bits as it goes.", part=2, tag="down the river to the sea",
      cam2=W(HILLS, .95), pcam=PHILLS, pcam2=W(PHILLS, .96), props=[FLOWH], hide=["gizmo", "pal"],
      fx=[ON("w:runs", "#{p}fh-a0", ""), ON("w:river,", "#{p}fh-a1", ""), ON("w:way", "#{p}fh-a2", ""), ON("w:sea.", "#{p}fh-a3", "arrows down the river to the sea")],
      words=[("w:sea.", "TO THE SEA!", .84, .5, .8, "sun", (.5, .52), .8)]),
    S("paper_gz", BOARD, "Bump, roll, tumble! In the river, the bits get worn down, smaller and smoother, like stones in a rock tumbler.", part=2, tag="board: worn smaller and smoother",
      pcam=PBOARD, props=[b_tumble()], cam2=W(BOARD, .93), fx=[ON("w:Bump,", "#{p}bt-a", "an arrow down the river"), ON("w:worn", "#{p}bt-g1", "smaller bits"), ON("w:smoother,", "#{p}bt-g2", "round grains"), PULSE("w:tumbler.", "#{p}bt-g2", 3, 1.06, "510 -40")],
      words=[("w:smoother,", "SMOOTHER", .66, .2, .6, "sun", (.5, .34), .7)]),
    S("gmount", PC("gmount", 720), "So the smooth, round grains in my pile came a long, long way!", who="pal", part=2, tag="Pal: a long way",
      cam2=PC("gmount", 660), pcam=PP("gmount"), pcam2=W(PP("gmount"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:round", "pal"), HOP("w:way!", "pal")],
      words=[("w:way!", "A LONG WAY!", .8, .28, .7, "sun", (.5, .32), .8)]),
    S("gmount", PAIR("gmount", 1150), "That's right! The jagged ones haven't traveled as far. Now, we ride the river down to the beach!", part=2, tag="Gizmo: down to the beach",
      cam2=PAIR("gmount", 1250), pcam=TWO("gmount"), pcam2=W(TWO("gmount"), 1.05), fx=[HOP("w:right!"), *POINT("w:jagged"), FLY("w:ride", "gizmo", 760, -260, 1.8), FLY("w:ride", "pal", 1040, -240, 1.8)],
      words=[("w:jagged", "JAGGED", .76, .22, .7, "pill", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: the beach
    S("gbeach", SW, "At the beach, the river pours into the sea. Splash! Waves roll in, and roll out, again and again, all day long.", part=3, trans="iris", tag="the waves roll in and out",
      cam2=(1000, 600, 1760), pcam=PSW, pcam2=W(PSW, .97), props=[FOAM()], hide=["gizmo", "pal"],
      fx=[WASH(0.1, "#{p}fm-f", 2, 1.4), WASH("w:Splash!", "#{p}fm-f", 4, 1.4), PULSE("w:long.", "#{p}fm", 2, 1.02, "0 0")],
      words=[("w:Splash!", "SPLASH!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("gbeach", GC("gbeach", 900), "Waves and tides keep wearing the rocky bits down, until at last, they become grains of sand.", part=3, tag="Gizmo: waves and tides",
      cam2=GC("gbeach", 840), pcam=GP("gbeach"), pcam2=W(GP("gbeach"), .95), hide=["pal"], fx=[*POINT("w:Waves"), HOP("w:last,"), *IDEA("w:sand.")],
      words=[("w:sand.", "SAND!", .78, .28, .9, "sun", (.5, .32), .9)]),
    S("gbeach", (620, 760, 1200), "And the waves keep moving the sand around. Big waves pull it out to sea, and smaller waves push it along the shore.", part=3, tag="the waves move the sand",
      cam2=(620, 760, 1120), pcam=(620, 740, 1800), pcam2=(640, 790, 1350), props=[FOAM()], hide=["gizmo", "pal"], fx=[WASH(0.1, "#{p}fm-f", 2, 1.6), WASH("w:pull", "#{p}fm-f", 3, 1.4), PULSE("w:shore.", "#{p}fm", 2, 1.02, "0 0")],
      words=[("w:shore.", "IN AND OUT", .7, .26, .6, "sun", (.5, .3), .7)]),
    S("gbeach", PC("gbeach", 700), "So all of this sand came from mountains? Every single grain?", who="pal", part=3, tag="Pal: every grain?",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:all", "pal"), HOP("w:grain?", "pal")],
      words=[("w:grain?", "EVERY GRAIN?", .8, .28, .6, "sun", (.5, .32), .75)]),
    S("gbeach", GC("gbeach", 900), "Not every grain! On some warm, sunny beaches, the white sand comes from a fish. The colorful parrotfish!", part=3, tag="Gizmo: the parrotfish",
      cam2=GC("gbeach", 840), pcam=GP("gbeach"), pcam2=W(GP("gbeach"), .95), hide=["pal"], fx=[*ARMS("w:Not", "gizmo", 0, -80, .8, "Gizmo lifts a hand"), *IDEA("w:fish."), HOP("w:parrotfish!")],
      words=[("w:parrotfish!", "A FISH?", .78, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "A parrotfish nibbles on coral, and grinds up the hard bits inside its tummy. Then, out they come, as fine white sand!", part=3, tag="board: the parrotfish makes sand",
      pcam=PBOARD, props=[b_fish()], cam2=W(BOARD, .93), fx=[SWIM(0.1, "#{p}bf-f", 300, 2.2), NIBBLE("w:nibbles", "#{p}bf-f", 4), ON("w:out", "#{p}bf-s", "fine white sand floats down"),
                                                                     ("fromto", "w:out", "#{p}bf-s", {"y": -30}, {"y": 40, "duration": 2.4, "ease": "sine.out"}, "")],
      words=[("w:sand!", "WHITE SAND!", .66, .2, .6, "sun", (.5, .34), .75)]),
    S("gbeach", PC("gbeach", 700), "Sand made by a fish? Hee hee! That's the silliest sand I ever heard of!", who="pal", part=3, tag="Pal: the silliest sand",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:Hee:1", "pal", 2), LEAN("w:silliest", [-12, 12, 0], "pal")],
      words=[("w:silliest", "SILLY!", .8, .28, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Some beaches have black sand, from old lava rock. Some have pink sand, from the tiny shells of tiny sea creatures. And some are white, like the parrotfish's!", part=3, tag="board: three colors of sand",
      pcam=(960, 470, 1900), props=[b_colors()], cam2=W(BOARD, .93), fx=[ON("w:black", "#{p}bo-s1", "black sand"), ON("w:pink", "#{p}bo-s2", "pink sand"), ON("w:white,", "#{p}bo-s3", "white sand")],
      words=[("w:black", "BLACK", .26, .2, .6, "pill", (.5, .3), .6), ("w:pink", "PINK", .5, .2, .6, "pill", (.5, .37), .6), ("w:white,", "WHITE", .74, .2, .6, "pill", (.5, .44), .6)]),
    S("gbeach", PC("gbeach", 700), "Black, pink, and white! And my castle is the tan kind, with little bits of every color.", who="pal", part=3, tag="Pal: my castle's sand",
      cam2=PC("gbeach", 650), pcam=PP("gbeach"), pcam2=W(PP("gbeach"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *WIDEARMS("w:white!", "pal"), HOP("w:color.", "pal")],
      words=[("w:color.", "EVERY COLOR!", .8, .28, .6, "sun", (.5, .32), .75)]),
    S("gbeach", HK, "Pal scoops sand into her bucket, packs it down, and flips it over. Pat, pat, and up comes a tower!", part=3, tag="the tower goes up",
      cam2=W(HK, .95), pcam=PHK, pcam2=W(PHK, .96), props=[CASTLE()], hide=["gizmo"],
      fx=[FACE(0.02, "pal", "happy"), LEAN("w:scoops", [12, 12, 0], "pal"), LEAN("w:flips", [-10, 0], "pal"), PULSE("w:Pat,:1", "#{p}cs", 1, 1.03, "0 -100"),
          ("fromto", "w:up", "#{p}cs-t", {"opacity": 1, "scaleY": .2, "svgOrigin": "0 0"}, {"opacity": 1, "scaleY": 1, "svgOrigin": "0 0", "duration": .7, "ease": "back.out(2)"}, "the tower comes up"), HOP("w:tower!", "pal", 2)],
      words=[("w:tower!", "A TOWER!", .66, .28, .7, "sun", (.5, .3), .8)]),
    S("gbeach", PAIR("gbeach", 1150), "This morning, I thought sand was brown sugar. Now I know: my castle is made of tiny bits of a mountain!", who="pal", part=3, tag="Pal: bits of a mountain",
      cam2=PAIR("gbeach", 1090), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96), fx=[FACE(0.02, "pal", "happy"), *IDEA("w:Now", "pal"), WAVE("w:mountain!", "gizmo", 4), HOP("w:castle", "pal")],
      words=[("w:mountain!", "A MOUNTAIN!", .6, .24, .6, "sun", (.5, .3), .7)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! How much do you remember about sand?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
QP = {"grains": ("bg", A.bd_grains, lambda: [PULSE(1.0, "#{p}bg", 3, 1.02, "0 -320")], lambda: [ON(.2, "#{p}bg-j", "a jagged grain"), ON(.8, "#{p}bg-o", "a round grain")]),
      "crack": ("bc", A.bd_crack, lambda: [SWELL(1.0, "#{p}bc-r", 6, 1.04)], lambda: [ON(.2, "#{p}bc-c", "the crack"), ON(.8, "#{p}bc-b", "pieces break off")]),
      "tumble": ("bt", A.bd_tumble, lambda: [ON(1.0, "#{p}bt-g1", "smaller bits")], lambda: [SET("#{p}bt-g1", opacity=1), ON(.2, "#{p}bt-a", "the arrow down the river"), ON(.8, "#{p}bt-g2", "round grains")]),
      "fish": ("bf", A.bd_fish, lambda: [SWIM(.3, "#{p}bf-f", 300, 2.4)], lambda: [NIBBLE(.1, "#{p}bf-f", 3), ON(.8, "#{p}bf-s", "white sand")]),
      "colors": ("bo", A.bd_colors, lambda: [ON(1.0, "#{p}bo-s1", "black sand")], lambda: [SET("#{p}bo-s1", opacity=1), ON(.4, "#{p}bo-s2", "pink sand")])}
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
    S("gbeach", PAIR("gbeach", 1200), "Thanks for following the sand with us, friends! Next time you dig on a beach, say hi to a tiny bit of mountain!", tag="goodbye",
      cam2=PAIR("gbeach", 1140), pcam=TWO("gbeach"), pcam2=W(TWO("gbeach"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:hi", "pal")], words=[("w:hi", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep29_short1", "title": "What Is Sand Made Of? Gizmo Explains", "band": ("WHAT IS", "SAND?"), "thumb_text": "ROCK BITS!", "part": 1,
     "extra_first": [S("gbench", PILE, "What is sand made of? This little pile has a big surprise inside!", who="pal", part=1, q=True, tag="hook: what is sand made of?", cam2=W(PILE, .95),
                       pcam=PPILE, pcam2=W(PPILE, .96), props=[PILEP()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), PULSE("w:pile", "#{p}sp", 3, 1.05, "0 -60"), HOP("w:surprise", "pal")],
                       words=[("w:made", "?", .66, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep29_short2", "title": "How Do Big Rocks Turn Into Sand? Gizmo Explains", "band": ("WHO CRACKED", "THE ROCK?"), "thumb_text": "CRACK!", "part": 2,
     "extra_first": [S("gmount", ROCKC, "How does a big rock turn into sand? This one has a clue!", who="pal", part=2, q=True, tag="hook: rock into sand?", cam2=W(ROCKC, .95),
                       pcam=PROCKC, pcam2=W(PROCKC, .96), props=[ROCK()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), PULSE("w:one", "#{p}rk", 3, 1.02, "0 -170"), *POINT("w:clue!", "pal")],
                       words=[("w:sand?", "?", .72, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep29_short3", "title": "Which Fish Makes Sand? Gizmo Explains", "band": ("FISH MADE", "THIS SAND?"), "thumb_text": "CORAL!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Can a fish really make sand? On some beaches, it does!", who="pal", part=3, q=True, tag="hook: can a fish make sand?", cam2=W(BOARD, .93),
                       pcam=PBOARD, pcam2=W(PBOARD, 1.04), props=[b_fish()], fx=[SWIM(0.1, "#{p}bf-f", 300, 2.2), NIBBLE("w:beaches,", "#{p}bf-f", 3)],
                       words=[("w:sand?", "?", .78, .26, 1.4, "sun", (.5, .3), 1.4)])]},
]

THUMBS = {
    "gc_ep29": {"place": "gbeach", "cam": (980, 820, 1200),
                "actors": [("pal", 780, 960, .5, False, 'gsap.set("#P-ar",{rotation:-60,svgOrigin:"120 120"});')],
                "props": [(lambda p: A.castle(p).replace(f'id="{p}-t" opacity="0"', f'id="{p}-t"'), 1080, 1000, 1.0)],
                "words": [("TINY ROCKS!", 1080, 150, 165, "sun")]},
    "gc_ep29_short1": {"place": "paper_gz", "cam": (830, 640, 1350), "actors": [], "props": [(A.bd_grains, 960, 880, .95)],
                       "words": [("ROCK BITS!", 540, 1640, 175, "sun")]},
    "gc_ep29_short2": {"place": "gmount", "cam": (1060, 700, 1550), "actors": [], "props": [(A.bigrock, 1060, 905, 1.1)],
                       "words": [("CRACK!", 540, 1640, 200, "sun")]},
    "gc_ep29_short3": {"place": "paper_gz", "cam": (1000, 560, 1300), "actors": [], "props": [(A.bd_fish, 960, 880, .95)],
                       "words": [("CORAL!", 540, 1640, 200, "sun")]},
}
