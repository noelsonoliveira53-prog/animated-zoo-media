"""gc_ep16: "How Do Plants Drink Water?" - Gizmo Explains cartoon explainer (daily run, Dec 8 2026, session_014CFVfZKH774sKQbcgS3ZFg).
Gizmo hosts in his lab, at his bench, at the sunny lab window, under the ground (cutaway), in his garden and in the flower meadow.
Three parts, each cut whole into one Short: 1. the roots: plants have no mouths; a plant takes in water from the soil through its roots; the water
moves from the soil into very fine hairs on the roots; the water carries nutrients (plant food) in with it; 2. up the stem: roots and stems have tiny
tubes running up the plant; they work like a straw, moving water from the roots to the leaves; celery standing in coloured water shows the colour
moving up the stem; 3. the leaves: plants use the sun's light to change water (and carbon dioxide) into sugar, their food; leaves have tiny holes
(stomata) and let water out into the air as water vapor (transpiration); the water leaving the leaves pulls more water up from the roots; water keeps
a plant from drying out and wilting.

FACTS, read at the source on Dec 8 2026 (pages read in this session by the page reader; quotes copied from the page text, under 125 characters):
 [USGSK] USGS Water Science School, "The Water Cycle for Kids: Plant Uptake" (water.usgs.gov/edu/gallery/watercyclekids/plant-uptake.html):
   "The roots of plants and the stems and branches contain tiny tubes running up the plant"
   "Water, which contains dissolved nutrients, gets inside the roots"
 [WSU] Ask Dr. Universe, Washington State University, "Why do plants need water?" (askdruniverse.wsu.edu, 2024):
   "But plants don't have paws or mouths, so how (and why) do they drink it?"   "it moves from the soil into very fine hairs on the roots."
   "It works like a straw to move water and nutrients from the roots to the leaves."   "Over time, the colored water will move up the celery stem."
   "Plants use the sun's light to change water and carbon dioxide into oxygen and sugar."   "They're called stomata."
 [SB] Science Buddies, "Water Transport in Plants" lesson plan: "The first step is taking up water from the soil through their roots"
   "through tiny tubes in their stem, to the leaves"   "The water leaving the plant creates a suction force that pulls more water upward."
   "prevents them from drying out and wilting."   "Water in a plant is also used to carry dissolved nutrients throughout the plant."
 [USGS] USGS, "Evapotranspiration and the Water Cycle": "Roots uptake water from the soil"   "Leaves release water vapor into the air through their stomata"
 [USGSC] USGS image "Celery draws up water from the roots into the top of the stalks."
 [AM] The Australian Museum, "D.I.WHY: Do plants have mouths?": "Plants don't have mouths."   "This process is known as transpiration."
   "This draws more water up from the roots to get to the leaves."
 [UCB] UC Berkeley Botanical Garden, "Water Transport": "water is essentially pulled up by the evaporating molecules."
 [WVU] WVU Extension, "How Plants Take Up Water": "move water and nutrients up from the roots"
 Not found on any page read today, so not said: that roots hold a plant in place; the word "minerals"; how tall the tubes go in trees.
 Said as: plants do not have mouths; a plant drinks with its roots, taking in water from the soil; the water moves into very fine hairs on the
 roots; the water carries tiny bits of plant food, called nutrients; the stem has tiny tubes inside, running up the plant; they work like a straw,
 moving water from the roots up to the leaves; celery in blue water: the blue moves up the stem; in the leaves the plant uses water and sunlight to
 make sugar, its food; leaves have tiny holes; some water goes out of the holes into the air as water vapor; as water leaves, more water is pulled
 up from the roots; water keeps a plant from drying out and drooping (wilting).
 Not said: the words xylem, stomata, transpiration, photosynthesis, carbon dioxide; numbers; that plants drink through leaves.
 Pictures that are ours, not facts: the water drawn blue inside the plant, the see-through pot, the size of the root hairs and holes, the colours.
 Safe: nothing a child could copy unsafely: the things to do are wiggling fingers like root hairs, standing tall like a straw and pretending to sip,
 stretching up and waving like leaves, looking at plants with a grown-up; no dye, nothing to eat, pick or climb.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep15 as A15     # the Sun shining on a leaf (sunleaf); registers gfall (not used)
import art_gc_ep16 as A       # the plant props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: USGS Water Science School (The Water Cycle for Kids: Plant Uptake; Evapotranspiration and the Water Cycle), "
       "Ask Dr. Universe, Washington State University (Why do plants need water?), Science Buddies (Water Transport in Plants), "
       "The Australian Museum (Do plants have mouths?), UC Berkeley Botanical Garden (Water Transport).")
EP = {"id": "gc_ep16", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Plants Drink Water? Gizmo Explains", "thumb_text": "SLURP!", "series": "Gizmo Explains",
      "description": ("How do plants drink water? Plants have no mouths! Gizmo the robot follows the water into the roots, up the stem and out to the leaves. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that a plant takes in water from the soil through its roots and their very fine root hairs, that the water carries "
                      "plant food called nutrients, that tiny tubes in the stem carry the water up like a straw (celery in blue water shows it), that "
                      "leaves use water and sunlight to make sugar, the plant's food, that some water leaves through tiny holes in the leaves as water "
                      "vapor and pulls more water up, and that water keeps a plant from drooping.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do plants drink water", "plants for kids", "how plants get water", "roots for kids", "plant science for kids", "parts of a plant",
               "celery experiment", "water in plants", "science for kids", "Gizmo Explains", "Gizmo the robot"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gwindow": [("gizmo", "gizmo", 560, 900, .66)],
          "gsoil": [("gizmo", "gizmo", 640, 380, .45)],
          "ggarden": [("gizmo", "gizmo", 520, 900, .66)],
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def RISE(at, sel, d=2.4, what="the water rises up the stem"): return [ON(at, sel, ""), GROW(at, sel, "50% 100%", d, what)]
def VAPOR(at, sel, what="water vapor floats up into the air"):
    return ("fromto", at, sel, {"opacity": 0, "y": 0}, {"keyframes": [{"opacity": 1, "y": -50, "duration": .6}, {"opacity": 1, "y": -150, "duration": 1.5}, {"opacity": 0, "y": -210, "duration": .6},
            {"opacity": 0, "y": 0, "duration": .01}, {"opacity": 1, "y": -50, "duration": .6}, {"opacity": 1, "y": -150, "duration": 1.5}, {"opacity": 0, "y": -210, "duration": .6}]}, what)
_SOAK = ((0, 204), (0, 279), (0, -215), (0, -157))
def SOAK(at, sel, what="drops of water move from the soil into the root hairs"):
    return [("to", at, f"{sel}-d{k}", {"keyframes": [{"x": dx, "y": dy, "duration": 1.2, "ease": "power1.in"}, {"opacity": 0, "duration": .3}], "delay": .35 * k}, what if k == 0 else "")
            for k, (dx, dy) in enumerate(_SOAK)]
def DROOP(at, sel, what="the plant droops"): return [("to", at, f"{sel}-up", {"opacity": 0, "duration": .8}, what), ("to", at, f"{sel}-dn", {"opacity": 1, "duration": .8}, "")]
def PERK(at, sel, what="the plant stands up tall"): return [("to", at, f"{sel}-dn", {"opacity": 0, "duration": .8}, what), ("to", at, f"{sel}-up", {"opacity": 1, "duration": .8}, "")]
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def FULL(sel): return [("fromto", 0, f"{sel}-rw,{sel}-lw", {"opacity": 1}, {"opacity": 1, "duration": .01}, "")]      # water already in the roots and leaves


# ------------------------------------------------------------------ cameras, props
# the window: a plant in a see-through pot on the sill (soil top at y 509, pot bottom on the sill at 740)
PX, PY, PS = 1180, 542, .6
def wplant(name="wp", wet=0): return prop(name, lambda p: A.plant(p, wet), PX, PY, PS, p=(PX, PY, PS))
WINC = (PX, 470, 1300); WINCP = (PX, 315, 1930)
WIN = (930, 500, 1700); WINP = (900, 520, 1600)
# under the ground: the same plant without a pot, its roots in the soil
RX, RY, RS = 1150, 380, .62
def splant(name="sp", wet=0): return prop(name, lambda p: A.plant(p, wet, pot=False), RX, RY, RS, p=(RX, RY, RS))
SOILC = (RX, 230, 1300); SOILCP = (RX, 200, 1700)
# the garden: a plant in the bed, roots under the ground
HX, HY, HS = 1260, 960, .72
def gplant(name="gp"): return prop(name, lambda p: A.plant(p, 1, pot=False, roots=False), HX, HY, HS, p=(HX, HY, HS))
GARD = (980, 600, 1700); GARDP = (877, 469, 1960)

# the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_plant(name="bp", wet=0): return prop(name, lambda p: A.plant(p, wet), 960, 610, .56, p=(960, 640, .56))
def b_root(): return prop("rz", A.rootzoom, 960, 560, .7, p=(960, 620, .7))
def b_straw(): return prop("ss", A.strawstem, 960, 620, .7, p=(960, 640, .62))
def b_celery(): return prop("ce", A.celery, 960, 720, .6, p=(960, 700, .7))
def b_sunleaf(): return prop("sl", A15.sunleaf, 960, 580, .85, p=(960, 660, .72))
def b_holes(): return prop("lh", A.leafholes, 960, 590, .58, p=(960, 620, .56))
def b_pair(): return prop("tp", A.tallpair, 960, 600, .95, p=(960, 680, .75))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: a plant in a see-through pot, the water going up)
    S("gwindow", WINC, "How do plants drink water? A plant has no mouth! So how does it drink?", q=True, tag="hook: the plant", pcam=WINCP, hide=["gizmo"], props=[wplant()],
      cam2=W(WINC, 1.06), fx=[ON("w:drink:1", "#{p}wp-rw", "water fills the roots"), *RISE("w:mouth!", "#{p}wp-rise", 2.4), ON("w:So", "#{p}wp-lw", "the water reaches the leaves")],
      words=[("w:mouth!", "NO MOUTH!", .2, .16, .95, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "Look! This celery is standing in blue water. The blue goes up, up, up!", tag="hook: celery", pcam=PBOARD, props=[b_celery()], cam2=W(BOARD, .9),
      fx=[*RISE("w:blue:2", "#{p}ce-cr", 3.0, "the blue rises up the celery"), ON("w:up!", "#{p}ce-ct", "the leaves turn a little blue")],
      words=[("w:up,:1", "UP!", .78, .14, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Today, let's find out how plants drink water!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the intro enters on a cut (gc_ep15 frames: the iris left a blue disc on Gizmo's screen)
    S("glab", WIDE, "Welcome to my lab, little plant explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we follow the water. Into the roots, up the stem, and out to the leaves!", tag="today", pcam=PBOARD, props=[b_plant("bp", 1)], cam2=W(BOARD, .86),
      fx=[ON("w:roots,", "#{p}bp-g0", ""), ON("w:stem,", "#{p}bp-g1", ""), ON("w:leaves!", "#{p}bp-g2", "")],
      words=[("w:follow", "LET'S GO!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 1: the roots
    S("paper_gz", BOARD, "Plants do not have mouths. A plant drinks with its roots, down in the soil.", part=1, trans="iris", tag="roots drink", pcam=PBOARD, props=[b_plant()], cam2=W(BOARD, .9),
      fx=[ON("w:roots,", "#{p}bp-g0", "a ring around the roots"), ON("w:soil.", "#{p}bp-rw", "water fills the roots")], words=[("w:roots,", "ROOTS!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What does a plant drink with? A mouth, or its roots?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[PULSE(0.5, "#{p}bp", 1, 1.03), ("signs", "w:mouth,", ["MOUTH", "ROOTS"], 1, "wait:2.0")]),
    S("gsoil", SOILC, "Its roots! The roots take in water from the soil.", part=1, tag="roots answer", pcam=SOILCP, hide=["gizmo"], props=[splant()], cam2=W(SOILC, 1.05),
      fx=[ON("w:water", "#{p}sp-rw", "water fills the roots"), PULSE("w:roots!", "#{p}sp-hairs", 2, 1.04)], words=[("w:roots!", "ROOTS!", .22, .18, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Where do roots find water? In the soil, or in the sky?", part=1, q=True, tag="question 1b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[ON(0.4, "#{p}bp-g0", "a ring around the roots"), ("signs", "w:soil,", ["SOIL", "SKY"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "In the soil! Look closer. Roots have very fine hairs. Water moves from the soil into the tiny hairs.", part=1, tag="root hairs", pcam=PBOARD, props=[b_root()], cam2=W(BOARD, .9),
      fx=[PULSE("w:hairs.", "#{p}rz-hairs", 2, 1.03), *SOAK("w:moves", "#{p}rz"), ON("w:tiny", "#{p}rz-in", "the root fills with water")],
      words=[("w:hairs.", "HAIRS!", .85, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What soaks up the water? Tiny root hairs, or tiny feet?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_root()],
      fx=[PULSE(0.5, "#{p}rz-hairs", 2, 1.03), ("signs", "w:hairs,", ["HAIRS", "FEET"], 0, "wait:2.0")]),
    S("gbench", (900, 560, 1500), "Root hairs! They take in water from the soil, sip by sip.", part=1, tag="hairs answer", pcam=GPL("gbench"),
      fx=[HOP("w:hairs!"), *IDEA("w:sip")], words=[("w:hairs!", "SIP, SIP!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("glab", (GX, 640, 1400), "Wiggle your fingers, like tiny root hairs. Wiggle, wiggle!", part=1, q=True, tag="wiggle copy", pause=2.2, pcam=GP("glab"),
      fx=[WAVE("w:Wiggle:1", 4), *DOWN("w:hairs.", 1.0), HOP("w:wiggle!")], words=[("w:Wiggle,", "WIGGLE!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "The water brings tiny bits of plant food from the soil, called nutrients.", part=1, tag="nutrients", pcam=PBOARD, props=[b_root()], cam2=W(BOARD, .9),
      fx=[*SOAK("w:brings", "#{p}rz", "drops of water carry plant food into the root"), ON("w:food", "#{p}rz-in", "")], words=[("w:food", "PLANT FOOD!", .76, .14, .8, "sun", (.5, .3), .75)]),
    S("paper_gz", QBIG, "What comes in with the water? Plant food, or toys?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_root()],
      fx=[ON(0.4, "#{p}rz-in", ""), ("signs", "w:Plant", ["FOOD", "TOYS"], 0, "wait:2.0")]),
    S("ggarden", GCAM("ggarden", 1200), "Plant food! The roots take in water and nutrients together.", part=1, tag="food answer", pcam=GP("ggarden"),
      fx=[HOP("w:food!"), *WIDEARMS("w:together.", 1.2)], words=[("w:food!", "YUM!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Plants drink with their roots! One more time. Plants drink with their roots!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:drink:1"), HOP("w:roots!:1"), *IDEA("w:time."), HOP("w:roots!:2")], words=[("w:roots!:1", "ROOTS!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Roots and their fine hairs take in water. But how does the water get up to the leaves? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_plant()],
      fx=[ON("w:Roots", "#{p}bp-rw", ""), ON("w:Roots", "#{p}bp-g0", ""), ON("w:leaves?", "#{p}bp-g2", ""), PULSE("w:leaves?", "#{p}bp-g2", 2, 1.05)],
      words=[("w:leaves?", "HOW?", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 2: up the stem
    S("paper_gz", BOARD, "Inside the stem, there are tiny tubes. They run all the way up the plant.", part=2, trans="iris", tag="tubes", pcam=PBOARD, props=[b_plant()], cam2=W(BOARD, .9),
      fx=[ON("w:tubes.", "#{p}bp-tube", "tiny tubes show inside the stem"), ON("w:tubes.", "#{p}bp-g1", "a ring around the stem")],
      words=[("w:tubes.", "TUBES!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "The tubes work like a straw! They move water up, from the roots to the leaves.", part=2, tag="like a straw", pcam=PBOARD, props=[b_straw()], cam2=W(BOARD, .9),
      fx=[ON("w:straw!", "#{p}ss-g0", "a ring around the straw"), *RISE("w:straw!", "#{p}ss-sr", 1.6, "water goes up the straw"), ON("w:move", "#{p}ss-g1", "a ring around the stem"),
          *RISE("w:move", "#{p}ss-t0", 2.0, "water goes up the stem's tubes"), *RISE("w:up,", "#{p}ss-t1", 2.0, ""), *RISE("w:roots", "#{p}ss-t2", 2.0, "")],
      words=[("w:straw!", "STRAW!", .5, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Which way does the water go in the stem? Up, or down?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[ON(0.3, "#{p}bp-tube", ""), ("signs", "w:Up,", ["UP", "DOWN"], 0, "wait:2.0")]),
    S("gwindow", WINC, "Up! Up the tiny tubes, all the way to the leaves.", part=2, tag="up answer", pcam=WINCP, hide=["gizmo"], props=[wplant()], cam2=W(WINC, 1.06),
      fx=[ON(0, "#{p}wp-rw", ""), *RISE("w:Up!:1", "#{p}wp-rise", 2.6), ON("w:leaves.", "#{p}wp-lw", "the water reaches the leaves")], words=[("w:Up!:1", "UP!", .2, .16, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Here is celery, standing in blue water. Watch the blue!", part=2, tag="celery", pcam=PBOARD, props=[b_celery()], cam2=W(BOARD, .9),
      fx=[PULSE("w:celery,", "#{p}ce", 1, 1.03), *RISE("w:Watch", "#{p}ce-cr", 2.6, "the blue starts to rise")], words=[("w:Watch", "WATCH!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What will the blue water do? Go up the celery, or stay in the glass?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_celery()],
      fx=[("signs", "w:up", ["UP", "STAY"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "It goes up! The blue climbs up the stalk, all the way to the leaves.", part=2, tag="celery answer", pcam=PBOARD, props=[b_celery()], cam2=W(BOARD, .86),
      fx=[*RISE("w:goes", "#{p}ce-cr", 3.0, "the blue climbs up the celery"), ON("w:leaves.", "#{p}ce-ct", "the leaves turn a little blue")], words=[("w:up!", "UP IT GOES!", .8, .14, .85, "sun", (.5, .3), .75)]),
    S("glab", (GX, 640, 1400), "Be a straw! Stand up tall and sip. Slurp, slurp!", part=2, q=True, tag="straw copy", pause=2.2, pcam=GP("glab"),
      fx=[*UP("w:Stand", 1.6), HOP("w:Slurp,"), HOP("w:slurp!")], words=[("w:Slurp,", "SLURP!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gmeadow", GCAM("gmeadow", 1300), "These flowers drink the same way. Water goes in the roots and up the stem.", part=2, tag="meadow", pcam=GP("gmeadow"),
      fx=[WIDEARMS("w:flowers", 1.2)[0], WIDEARMS("w:flowers", 1.2)[1], HOP("w:up")], words=[("w:roots", "ROOTS!", .72, .22, .95, "sun", (.28, .34), .7), ("w:stem.", "STEM!", .72, .36, .95, "sun", (.72, .34), .7)]),
    S("paper_gz", QBIG, "The tubes in a stem are like what? Straws, or spoons?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_straw()],
      fx=[("signs", "w:Straws,", ["STRAWS", "SPOONS"], 0, "wait:2.0")]),
    S("gwindow", WIN, "Straws! Tiny straws inside the stem carry water up.", part=2, tag="straws answer", pcam=WINCP, move={"gizmo": (400, 900, .66)}, props=[wplant()], cam2=W(WIN, 1.03),
      fx=[HOP("w:Straws!"), ON(0, "#{p}wp-rw", ""), *RISE("w:carry", "#{p}wp-rise", 2.0)], words=[("w:Straws!", "STRAWS!", .3, .2, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Where does the stem take the water? To the leaves, or back to the soil?", part=2, q=True, tag="question 6b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[ON(0.3, "#{p}bp-tube", ""), ("signs", "w:leaves,", ["LEAVES", "SOIL"], 0, "wait:2.0")]),
    S("gbench", (900, 560, 1500), "To the leaves! Say it with me. Up the stem! One more time. Up the stem!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:leaves!"), HOP("w:Up:1"), *IDEA("w:time."), HOP("w:Up:2")], words=[("w:stem!:1", "UP!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Roots take in water, and tiny tubes carry it up the stem. But what happens in the leaves?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_plant()],
      fx=[ON("w:Roots", "#{p}bp-rw", ""), ON("w:tubes", "#{p}bp-tube", ""), *RISE("w:carry", "#{p}bp-rise", 1.8), ON("w:leaves?", "#{p}bp-g2", "a ring around the leaves")],
      words=[("w:leaves?", "LEAVES?", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 3: the leaves
    S("paper_gz", BOARD, "In the leaves, the plant uses water and sunlight to make sugar. That is its food!", part=3, trans="iris", tag="sugar", pcam=PBOARD, props=[b_sunleaf()], cam2=W(BOARD, .9),
      fx=[ON("w:sunlight", "#{p}sl-rays", "sunbeams reach the leaf"), ON("w:sugar.", "#{p}sl-lf-sp", "sparkles of sugar in the leaf"), PULSE("w:food!", "#{p}sl-lf-sp", 2, 1.08)],
      words=[("w:sugar.", "SUGAR!", .78, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What does a leaf make with water and sunlight? Sugar, or snow?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_sunleaf()],
      fx=[ON(0.5, "#{p}sl-rays", "sunbeams reach the leaf"), ("signs", "w:Sugar,", ["SUGAR", "SNOW"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Sugar! Sweet food, so the plant can grow.", part=3, tag="sugar answer", pcam=GP("gmeadow"),
      fx=[HOP("w:Sugar!"), *UP("w:grow.", 1.4)], words=[("w:Sugar!", "SWEET!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Look closer at a leaf. It has tiny holes!", part=3, tag="holes", pcam=PBOARD, props=[b_holes()], cam2=W(BOARD, .9),
      fx=[ON("w:holes!", "#{p}lh-holes", "tiny holes show on the leaf"), PULSE("w:holes!", "#{p}lh-holes", 2, 1.02)], words=[("w:holes!", "HOLES!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "Some water goes out of the holes, into the air. It floats away as water vapor.", part=3, tag="vapor", pcam=(960, 620, 1350), pcam2=(960, 620, 1404), props=[prop("lh", A.leafholes, 960, 590, .58, p=(960, 700, .5))],      # its own 9:16 view: "holes" and "vapor" on one camera read as no change (pace_check, Short 3)
      cam2=W(BOARD, .9),
      fx=[SETON("#{p}lh-holes"), VAPOR("w:goes", "#{p}lh-vap")], words=[("w:vapor.", "VAPOR!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Where does that water go? Into the air, or into a rock?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_holes()],
      fx=[SETON("#{p}lh-holes"), ("signs", "w:air,", ["AIR", "ROCK"], 0, "wait:2.0")]),
    S("gwindow", WINC, "Into the air! And as water goes out the top, more water is pulled up from the roots.", part=3, tag="air answer", pcam=WINCP, hide=["gizmo"], props=[wplant("wp", 1)], cam2=W(WINC, 1.06),
      fx=[ON(0, "#{p}wp-rw", ""), VAPOR("w:air!", "#{p}wp-vap", "water vapor floats up from the leaves"), *RISE("w:pulled", "#{p}wp-rise", 2.2, "more water rises up the stem")],
      words=[("w:pulled", "PULL!", .2, .16, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1400), "Stretch up tall like a plant, and wave your leaves. Wave, wave!", part=3, q=True, tag="leaves copy", pause=2.2, pcam=GP("glab"),
      fx=[*UP("w:Stretch", 1.6), WAVE("w:Wave,", 4), HOP("w:wave!")], words=[("w:Wave,", "WAVE!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Water keeps a plant from drying out and drooping.", part=3, tag="droop", pcam=PBOARD, props=[b_plant("bp", 1)], cam2=W(BOARD, .9),
      fx=[*DROOP("w:drying", "#{p}bp"), *PERK("w:drooping.", "#{p}bp", "with water it stands tall again")], words=[("w:drooping.", "DROOPY!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Which plant needs a drink? The tall one, or the droopy one?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_pair()],
      fx=[("signs", "w:tall", ["TALL", "DROOPY"], 1, "wait:2.0")]),
    S("ggarden", GARD, "The droopy one! Plants need water, so they do not dry out.", part=3, tag="droopy answer", pcam=GARDP, props=[gplant()], cam2=W(GARD, 1.03),
      fx=[HOP("w:droopy"), *IDEA("w:water,")], words=[("w:droopy", "DRINK!", .5, .16, 1.0, "sun", (.5, .3), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Leaves let water out!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:Leaves"), HOP("w:out!"), *WIDEARMS("w:out!", 1.2)],
      words=[("w:out!", "OUT!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("glab", (GX, 640, 1400), "Next time you are outside with a grown-up, look at a plant. Think of the water going up inside!", part=3, q=True, tag="look around", pause=2.6, pcam=GP("glab"),
      fx=[("to", "w:look", "#{p}gizmo-body", {"keyframes": [{"rotation": r, "svgOrigin": "0 0", "duration": .5} for r in (-8, 8, -8, 0)]}, "Gizmo looks around"), *IDEA("w:water")],
      words=[("w:Think", "THINK!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Roots drink, the stem carries water up, and leaves use it and let some out. That is how plants drink water!", part=3, tag="part 3 recap", pcam=PBOARD,
      props=[b_plant()], fx=[ON("w:Roots", "#{p}bp-g0", ""), ON("w:Roots", "#{p}bp-rw", ""), ON("w:stem", "#{p}bp-g1", ""), *RISE("w:stem", "#{p}bp-rise", 1.6),
          ON("w:leaves", "#{p}bp-g2", ""), ON("w:leaves", "#{p}bp-lw", ""), VAPOR("w:out.", "#{p}bp-vap", "water vapor floats up")],
      words=[("w:That", "THAT'S IT!", .8, .14, .95, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What does a plant drink with? Its roots, or its leaves?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[("signs", "w:roots,", ["ROOTS", "LEAVES"], 0, "wait:2.0")]),
    S("gsoil", SOILC, "Its roots! Roots and root hairs take in water from the soil.", part=4, tag="quiz 1 answer", pcam=SOILCP, hide=["gizmo"], props=[splant()], cam2=W(SOILC, 1.05),
      fx=[ON("w:take", "#{p}sp-rw", "water fills the roots")], words=[("w:roots!", "ROOTS!", .22, .18, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What carries water up the stem? Tiny tubes, or tiny bugs?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris",
      props=[b_straw()], fx=[("signs", "w:tubes,", ["TUBES", "BUGS"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Tiny tubes! They work like straws.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_straw()], cam2=W(BOARD, .86),
      fx=[*RISE("w:Tiny", "#{p}ss-t0", 1.6, "water goes up the stem's tubes"), *RISE("w:Tiny", "#{p}ss-t1", 1.8, ""), *RISE("w:Tiny", "#{p}ss-t2", 2.0, ""), *RISE("w:straws.", "#{p}ss-sr", 1.4, "water goes up the straw")],
      words=[("w:Tiny", "TUBES!", .5, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "Where does some water go out? Tiny holes in the leaves, or the roots?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_holes()],
      fx=[SETON("#{p}lh-holes"), ("signs", "w:holes", ["HOLES", "ROOTS"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Tiny holes in the leaves! The water floats away as vapor.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_holes()], cam2=W(BOARD, .9),
      fx=[SETON("#{p}lh-holes"), VAPOR("w:floats", "#{p}lh-vap")], words=[("w:holes", "HOLES!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("ggarden", GARD, "Roots, stem, and leaves. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GARDP, props=[gplant()], cam2=W(GARD, 1.03),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .3, .16, 1.1, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gsoil", "ggarden", "gwindow", "gmeadow") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep16_short1", "title": "How Do Roots Drink Water? Gizmo Explains", "band": ("HOW DO ROOTS", "DRINK?"), "thumb_text": "SIP!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "How do roots drink water? Let's find out!", part=1, q=True, tag="hook: roots", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_root()], fx=[*SOAK(0.3, "#{p}rz")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep16_short2", "title": "How Does Water Get Up a Stem? Gizmo Explains", "band": ("WATER UP", "A STEM?"), "thumb_text": "CLIMB!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "How does water get up a stem? Let's find out!", part=2, q=True, tag="hook: stem", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_celery()], fx=[*RISE(0.4, "#{p}ce-cr", 2.4, "the blue rises up the celery")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep16_short3", "title": "What Do Leaves Do With Water? Gizmo Explains", "band": ("LEAVES AND", "WATER?"), "thumb_text": "PUFF!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "What do leaves do with water? Let's find out!", part=3, q=True, tag="hook: leaves", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_holes()], fx=[SETON("#{p}lh-holes"), VAPOR(0.3, "#{p}lh-vap")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep16": {"place": "gwindow", "cam": (PX, 430, 1300), "actors": [],
                "props": [(lambda p: A.plant(p, 1, rwet=1), PX, PY, PS)],
                "words": [("SLURP!", 380, 200, 180, "sun")]},
    "gc_ep16_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.rootzoom(p, 1), 960, 540, .75)],
                       "words": [("SIP!", 540, 1680, 240, "sun")]},
    "gc_ep16_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.celery(p), 960, 660, .95)],
                       "words": [("CLIMB!", 540, 1680, 220, "sun")]},
    "gc_ep16_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.leafholes(p, 1), 960, 560, .95)],
                       "words": [("PUFF!", 540, 1680, 240, "sun")]},
}
