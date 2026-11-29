"""gc_ep06: "How Do Bees Make Honey?" - Gizmo Explains cartoon explainer (daily run, Nov 28 2026, session_014CFVfVQAgNcv615ecFaKQm).
Gizmo hosts in his lab, at his bench, in the flower meadow, in his garden by a beehive, inside the hive and in the park ("beat" process).
Three parts, each cut whole into one Short: 1. a honey bee visits flowers for nectar, a sweet liquid made by flowers; she sips it and carries it in
her honey stomach; pollen rides on her back legs and goes from flower to flower; she can visit up to 2,000 flowers a day; 2. at the hive she passes
the nectar to other bees, who put it into the honeycomb: wax cells with six sides (hexagons); worker bees make the wax from their bodies;
3. the bees fan their wings over the cells for hours, the air takes away some of the water and the nectar gets thick: honey; they seal each cell
with a wax cap; honey is the bees' food in winter, when there are few flowers.

FACTS, read at the source on Nov 28 2026 (pages fetched in this session by the page reader; quotes copied from the page text, under 125 characters):
 [NHM] Natural History Museum (London), "What is honey?" (nhm.ac.uk/discover/what-is-honey.html):
   "Honeybees are also on the hunt for nectar - an enticing, sweet liquid made by flowers."
   "they sip up the nectar, collecting enough to sustain themselves, plus extra to bring back to their colony."
   "Honeybees have two 'stomachs'."   "a 'honey stomach' - a specialised crop for carrying nectar."
   "Forager honeybees deliver nectar to other bees in their colony, who store it in honeycomb."
   "they spend hours fanning their wings over the honey to evaporate some of the water"
   "Finally, they seal the honeycomb cell with a wax cap."
   "Honeybees are particularly reliant on their honey stores in winter"
   "honeybees also gather pollen in clumps in their corbicula, which are concave structures on their hind legs"
   "As they busily buzz about, they transfer pollen from flower to flower, allowing the plants to reproduce."
   "They can visit up to 2,000 flowers each day as they gather nectar, spreading the pollen necessary for plants to reproduce."
 [NCSU] NC State University News, "How Do Bees Make Honey?" (news.ncsu.edu/2013/06/how-do-bees-make-honey):
   "The foragers drink the nectar, and store it in their crop, which is also called the honey stomach."
   "regurgitates it into a hexagonal wax cell"
   "One of the ways they do this is by fanning their wings, which creates airflow around the honeycomb"
   "the processor bees 'cap' the cell with an airtight wax seal."
 [BRIT] Britannica, "How Is Honey Made?" (britannica.com/science/How-Is-Honey-Made):
   "the bees store the nectar in honeycomb cells made of beeswax"
   "bees fan their wings over the filled cells until the honey reaches the desired consistency."
   "The cells are then sealed with a wax cap to preserve the honey for future use by the colony."
   "Honey is a vital food source for the bees and their larvae, especially during the winter months when flowers are scarce."
 [CU] University of Colorado Museum of Natural History, Honey Bee FAQ (colorado.edu/cumuseum ... honeybeefaq.pdf):
   "female workers secrete wax from in between their abdominal segments"
   "They create honey to use as a food source through the winter, since adult honey bees remain active in the hive all winter."
 Said as: a honey bee looks for nectar, a sweet liquid made by flowers, and sips it up; honey bees have two stomachs, one is a honey stomach for
 carrying nectar; pollen in little balls on her back legs; she carries pollen from flower to flower, which helps the plants make more plants;
 up to two thousand flowers in one day; at the hive she passes the nectar to other bees, who store it in the honeycomb; cells made of wax with six
 sides (a hexagon); worker bees make the wax from their bodies (the workers are female: "she"); the bees fan their wings over the cells for hours,
 the air takes away some of the water and the nectar gets thick: honey; they seal each cell with a wax cap; the honey is kept for later; honey is
 the bees' food in the winter, when there are not many flowers.
 Taken out (not on the pages read today): the waggle dance, the bee's tongue, how much honey one bee makes, keeping warm in a cluster.
 Pictures that are ours, not facts: the bee's face, the see-through tummy showing the honey stomach, the white air lines, the snow on the hive.
 Safe: nobody touches a bee; the closing line says to watch bees from far away and let them work; no sting, nothing scary.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep06 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nNatural History Museum, London (What is honey?), NC State University (How Do Bees Make Honey?), "
       "Britannica (How Is Honey Made?), University of Colorado Museum of Natural History (Honey Bee FAQ).")
EP = {"id": "gc_ep06", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Bees Make Honey? Gizmo Explains", "thumb_text": "SO SWEET", "series": "Gizmo Explains",
      "description": ("How do bees make honey? Gizmo the robot follows a busy honey bee from a flower in the meadow to her hive, peeks inside at the "
                      "honeycomb and watches the bees turn runny nectar into thick, golden honey. A gentle science lesson for ages 4-8 with questions "
                      "to answer, things to try and a quiz at the end.\n"
                      "Kids learn that bees sip nectar, a sweet liquid made by flowers, and carry it in a honey stomach, that pollen rides on a bee's back "
                      "legs from flower to flower, that a bee can visit up to 2,000 flowers in a day, that the bees pass the nectar on and store it in wax "
                      "cells with six sides, that fanning wings dries the nectar into honey, that each cell gets a wax cap, and that honey is the bees' "
                      "food in winter.\n\n" + BOILER + "\n\n" + SRC),
      "tags": ["how do bees make honey", "bees for kids", "honey bee", "how is honey made", "science for kids", "nectar and pollen",
               "honeycomb", "beehive", "Gizmo Explains", "Gizmo the robot", "preschool science", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],       # on the grass, left of the path
          "ggarden": [("gizmo", "gizmo", 520, 900, .66)],    # left of the beehive
          "gmeadow": [("gizmo", "gizmo", 300, 900, .5)],     # never in the picture (hidden in every gmeadow shot)
          "ghive": [("gizmo", "gizmo", 300, 760, .5)], **GZ_INTRO_STAGES}     # never in the picture (hidden in every ghive shot)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def FLY(at, sel, dx, dy, d=1.6, what="the bee flies in"):
    return ("fromto", at, sel, {"x": dx, "y": dy}, {"x": 0, "y": 0, "duration": d, "ease": "power1.inOut"}, what)
def AWAY(at, sel, dx, dy, d=1.6, what="the bee flies away"):
    return ("to", at, sel, {"x": dx, "y": dy, "duration": d, "ease": "power1.in"}, what)
def BUZZ(sel, n=110, d=.06):       # the wings flutter and the bee bobs gently, the whole shot
    return [("to", 0, sel + "-wings", {"scaleY": .45, "transformOrigin": "50% 100%", "duration": d, "yoyo": True, "repeat": n, "ease": "none"}, ""),
            ("to", 0, sel + "-fly", {"y": -16, "duration": .45, "yoyo": True, "repeat": 17, "ease": "sine.inOut"}, "")]
def FAST(sel, at=0, n=160, what="the bee fans her wings fast"):
    return ("to", at, sel + "-wings", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .035, "yoyo": True, "repeat": n, "ease": "none"}, what)
def FLAP(at, n=4, what="Gizmo flaps his arms like wings"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .18} for _ in range(n) for r in (55, 15)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .18} for _ in range(n) for r in (55, 15)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def FADE(at, sel): return ("to", at, sel, {"opacity": 0, "duration": .4}, "")
def SHOWN(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def DRIFTX(at, sel, dx=60, d=3.0): return ("fromto", at, sel, {"x": -dx}, {"x": dx, "duration": d, "ease": "sine.inOut"}, "the air moves")
def COUNT(ats, sel):              # the six corner dots of a cell, one by one: the group shown, each dot hidden until its moment
    out = [SHOWN(f"{sel}-six"), ("fromto", 0, f"{sel}-six circle", {"opacity": 0}, {"opacity": 0, "duration": .01}, "")]
    return out + [("to", at, f"{sel}-six circle:nth-child({k + 1})", {"opacity": 1, "duration": .15}, "a corner lights up" if k == 0 else "") for k, at in enumerate(ats)]


# ------------------------------------------------------------------ places, cameras, props
FX_, FY_ = 1200, 1000                                       # the big flower in the meadow (its middle at (1200, 580))
MEAD = (960, 560, 1920); MEADP = (960, 600, 1700)
MEADC = (1150, 560, 1100); MEADCP = (1150, 580, 1100)
def flw(fn=A.flower, name="fl"): return prop(name, fn, FX_, FY_, 1.0, p=(FX_, FY_, 1.0))
BEEON = (1040, 560, .8)                                     # the bee sipping at the flower's middle
def mbee(fn=A.bee, name="b1"): return prop(name, fn, *BEEON, p=BEEON)

HX, HY, HS = 1350, 940, .62                                 # the beehive box in the garden; its door at (1350, 853)
GARD = (1000, 600, 1800); GARDP = (1200, 620, 1600); DOOR = (1300, 760, 1000); DOORP = (1330, 720, 1000)
def hbox(): return prop("hv", A.hive, HX, HY, HS, p=(HX, HY, HS))

HIVE = (960, 540, 1920); HIVEC = (960, 540, 1400); HIVEP = (960, 560, 1500)
def hcomb(): return prop("cb", A.comb_big, 960, 600, 1.3, p=(960, 660, .85))
def two_bees(t1=A.bee_t, t2=A.bee_l):
    return [prop("b1", t1, 640, 520, 1.0, p=(760, 480, .8)), prop("b2", t2, 1280, 520, 1.0, p=(1160, 480, .8))]
def fan_bees():                                             # three bees on top of the honeycomb, fanning
    return [prop("f1", A.bee, 700, 290, .7, p=(760, 330, .6)), prop("f2", A.bee_l, 1220, 290, .7, p=(1160, 330, .6)), prop("f3", A.bee, 960, 250, .6, p=(960, 260, .5))]
FANFX = [FAST("#{p}f1", 0, 200, "the bees fan their wings fast"), FAST("#{p}f2", 0, 200, ""), FAST("#{p}f3", 0, 200, "")]

BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
def b_flower(): return prop("bf", A.flower, 960, 800, .78, p=(960, 840, 1.0))
def b_bee(fn=A.bee_t): return prop("bb", fn, 960, 600, 1.4, p=(960, 600, 1.15))
def b_cell(): return prop("bc", A.cell, 960, 610, .8, p=(960, 600, .75))
def b_comb(): return prop("bk", A.comb, 960, 610, .72, p=(960, 600, .7))
def b_many(): return prop("bm", A.flowers_many, 960, 760, .9, p=(960, 720, .65))
def b_jar(): return prop("bj", A.jar, 960, 780, 1.0, p=(960, 760, .9))

BEN = (960, 540, 1800); BENP = (900, 560, 1500)
PARK = (960, 560, 1920); PARKG = GCAM("gpark", 1150)


SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gmeadow", MEADC, "How do bees make honey? It all starts with a flower!", q=True, tag="hook: the bee and the flower", pcam=MEADCP, hide=["gizmo"], props=[flw(), mbee()], cam2=W(MEADC, .95),
      fx=[FLY(0.1, "#{p}b1", -900, -260, 1.8)] + BUZZ("#{p}b1") + [ON("w:flower!", "#{p}fl-nectar", "a drop of nectar shines")],
      words=[("w:honey?", "?", .2, .3, 2.0, "sun", (.22, .6), 1.3)]),
    S("ghive", HIVEC, "Inside the hive, the cells fill up with sweet, golden honey!", tag="hook: the honeycomb", pcam=HIVEP, hide=["gizmo"], props=[hcomb()], cam2=W(HIVEC, .94),
      fx=[ON("w:fill", "#{p}cb-honey", "the cells fill with honey"), PULSE("w:golden", "#{p}cb-honey", 2, 1.03)],
      words=[("w:sweet,", "YUM!", .5, .12, 1.0, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out how bees make honey!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, science fans!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gbench", BEN, "Today, we follow a busy little bee, from a flower to her hive!", tag="bench wide", pcam=BENP, props=[prop("jr", A.jar, 1250, 760, .75, p=(1180, 760, .65))],
      fx=[PULSE("w:bee,", "#{p}jr", 3, 1.06)], words=[("w:busy", "BUSY BEE!", .5, .14, .9, "sun", (.5, .36), .8)]),
    # ---------------------------------------------------------------- PART 1: nectar, the honey stomach, pollen, many flowers
    S("gmeadow", MEAD, "Look! Here is a honey bee, flying over the flowers in the meadow.", part=1, tag="the bee flies", pcam=MEADP, hide=["gizmo"], props=[prop("b1", A.bee, 1300, 420, .8, p=(1100, 520, .8))], cam2=W(MEAD, .96),
      fx=[FLY(0.1, "#{p}b1", -1000, 120, 3.2)] + BUZZ("#{p}b1"), words=[("w:honey", "A HONEY BEE!", .3, .3, .9, "sun", (.5, .36), .75)]),
    S("gmeadow", MEADC, "She lands on a big pink flower. What is she looking for?", part=1, tag="she lands", pcam=MEADCP, hide=["gizmo"], props=[flw(), mbee()],
      fx=[FLY(0.1, "#{p}b1", -500, -300, 1.4)] + BUZZ("#{p}b1"), words=[("w:looking", "WHAT?", .22, .3, 1.1, "sun", (.3, .62), .9)]),
    S("paper_gz", BOARD, "What does the bee want from the flower? Nectar, or leaves?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_flower()],
      fx=[PULSE(0.3, "#{p}bf", 2, 1.04), ("signs", "w:Nectar,", ["NECTAR", "LEAVES"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Nectar! Nectar is a sweet liquid, made by flowers.", part=1, tag="nectar", pcam=PBOARD, props=[b_flower()],
      fx=[ON("w:Nectar!", "#{p}bf-nectar", "a drop of nectar shines"), PULSE("w:sweet", "#{p}bf-nectar", 3, 1.15)], words=[("w:Nectar!", "NECTAR!", .5, .14, 1.0, "sun", (.5, .38), .85)]),
    S("gmeadow", (1170, 540, 900), "The bee sips up the nectar. Sip, sip, sip!", part=1, tag="sip", pcam=(1160, 560, 950), hide=["gizmo"], props=[flw(), mbee()],
      fx=BUZZ("#{p}b1") + [SHOWN("#{p}fl-nectar"), ("to", "w:sips", "#{p}fl-nectar", {"scale": .2, "transformOrigin": "50% 100%", "duration": 2.4}, "the nectar drop gets smaller")],
      words=[("w:Sip,", "SIP SIP!", .24, .3, 1.0, "sun", (.3, .62), .85)]),
    S("gpark", PARKG, "But where does she keep it all? Let's think!", part=1, q=True, tag="think", pause=.6, pcam=GPL("gpark"),
      fx=[("face", "w:where", "gizmo", "wow")] + IDEA("w:think!"), words=[("w:all?", "WHERE?", .8, .3, .9, "sun", (.5, .67), .85)]),
    S("paper_gz", BOARD, "Honey bees have two stomachs! One is a honey stomach, just for carrying nectar.", part=1, tag="honey stomach", pcam=PBOARD, cam2=W(BOARD, .86), pcam2=W(PBOARD, .88), props=[prop("bb", A.bee, 1130, 600, 1.4, p=(960, 600, 1.15))],
      fx=BUZZ("#{p}bb") + [ON("w:honey", "#{p}bb-tummy", "the honey stomach shows inside the bee"), PULSE("w:carrying", "#{p}bb-tummy", 3, 1.12)],
      words=[("w:two", "TWO STOMACHS!", .3, .32, .7, "sun", (.5, .34), .7)]),
    S("paper_gz", (960, 560, 1300), "Where does the bee carry the nectar? In her honey stomach, or in a hat?", part=1, q=True, tag="question 2", pause=3.2, pcam=(960, 520, 1400), cam2=(960, 570, 1250), pcam2=(960, 540, 1300), props=[b_bee(A.bee)],      # its own framing: "honey stomach" before it is the same board (render 1: 11.5 s without change)
      fx=BUZZ("#{p}bb") + [("signs", "w:honey", ["STOMACH", "A HAT"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "In her honey stomach! She fills it up, and flies on to the next flower.", part=1, tag="fill up", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_bee()],
      fx=BUZZ("#{p}bb") + [PULSE("w:fills", "#{p}bb-tummy", 3, 1.15), ("to", "w:flies", "#{p}bb", {"x": 160, "duration": 1.6, "ease": "sine.inOut"}, "the bee flies on")], words=[("w:fills", "FILL UP!", .24, .3, 1.0, "sun", (.3, .36), .85)]),
    S("gmeadow", MEADC, "Look at her back legs. Little balls of pollen!", part=1, tag="pollen", pcam=MEADCP, hide=["gizmo"], props=[flw(A.flower_y), mbee(A.bee_p)], cam2=(1110, 600, 900),
      fx=BUZZ("#{p}b1") + [PULSE("w:pollen!", "#{p}b1-pollen", 3, 1.3)], words=[("w:pollen!", "POLLEN!", .24, .3, 1.1, "sun", (.3, .38), .9)]),
    S("gmeadow", MEAD, "She carries pollen from flower to flower. That helps the plants make more plants!", part=1, tag="flower to flower", pcam=MEADP, hide=["gizmo"],
      props=[prop("p1", A.flower_c, 500, 1060, .8, p=(700, 1060, .7)), prop("p2", A.flower, 1420, 1060, .8, p=(1220, 1060, .7)), prop("b1", A.bee_p, 1300, 640, .7, p=(1120, 660, .6))], cam2=W(MEAD, .95),
      fx=[FLY(0.1, "#{p}b1", -820, 0, 2.6, "the bee flies to the next flower")] + BUZZ("#{p}b1") + [PULSE("w:plants!", "#{p}p2", 2, 1.05)],
      words=[("w:flower", "FLOWER TO FLOWER!", .5, .12, .75, "sun", (.5, .34), .6)]),
    S("paper_gz", BOARD, "How many flowers can a bee visit in one day? Ten, or two thousand?", part=1, q=True, tag="question 3", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_many()],
      fx=[("signs", "w:Ten,", ["TEN", "2,000"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "Up to two thousand flowers, in one day! What a busy bee!", part=1, tag="two thousand", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_many()],
      fx=[("to", "w:two", "#{p}bm", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 5}, "the flowers bounce")], words=[("w:two", "2,000!", .5, .14, 1.2, "sun", (.5, .36), 1.0)]),
    S("glab", GCAM("glab"), "Flap your arms fast, like little bee wings!", part=1, q=True, tag="flap", pause=1.4, pcam=GPL("glab"), fx=FLAP("w:Flap", 5),
      words=[("w:Flap", "FLAP FLAP!", .8, .3, .7, "sun", (.5, .67), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me. Bees sip nectar from flowers!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:flowers!")],
      words=[("w:nectar", "NECTAR!", .55, .2, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Nectar from the flowers, in her honey stomach. Now, off to the hive!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_bee()],
      fx=BUZZ("#{p}bb") + [SHOWN("#{p}bb-tummy"), ("to", "w:off", "#{p}bb", {"x": 200, "y": -40, "duration": 1.6, "ease": "sine.inOut"}, "the bee flies toward the hive")], words=[("w:hive!", "TO THE HIVE!", .3, .3, .9, "sun", (.5, .36), .75)]),
    # ---------------------------------------------------------------- PART 2: the hive, passing the nectar, wax cells with six sides
    S("ggarden", GARD, "Here is the beehive, the bees' home.", part=2, trans="iris", tag="the beehive", pcam=GARDP, hide=["gizmo"], props=[hbox()], cam2=W(GARD, .95),
      fx=[PULSE("w:beehive,", "#{p}hv", 2, 1.03)], words=[("w:beehive,", "THE BEEHIVE!", .3, .3, .9, "sun", (.5, .36), .75)]),
    S("ggarden", DOOR, "The bee flies home, in through the little door.", part=2, tag="the door", pcam=DOORP, hide=["gizmo"], props=[hbox(), prop("b1", A.bee_t, 1340, 830, .5, p=(1340, 830, .5))],
      fx=[FLY(0.1, "#{p}b1", -600, -300, 2.0)] + BUZZ("#{p}b1") + [("to", "w:door.", "#{p}b1", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%", "duration": .5}, "the bee goes in")],
      words=[("w:home,", "HOME!", .25, .3, 1.1, "sun", (.3, .38), .9)]),
    S("ghive", HIVE, "Inside the hive, she meets another bee.", part=2, tag="inside", pcam=HIVEP, hide=["gizmo"], props=two_bees(), cam2=W(HIVE, .94),
      fx=BUZZ("#{p}b1") + BUZZ("#{p}b2") + [FLY(0.1, "#{p}b1", -500, 0, 1.6, "the bee walks in")], words=[("w:another", "A FRIEND!", .5, .12, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "What does she do with her nectar? Keep it all, or share it?", part=2, q=True, tag="question 4", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_bee()],
      fx=BUZZ("#{p}bb") + [("signs", "w:Keep", ["KEEP IT", "SHARE IT"], 1, "wait:2.0")]),
    S("ghive", HIVEC, "She shares it! She passes the nectar to a hive bee.", part=2, tag="pass it", pcam=HIVEP, hide=["gizmo"], props=two_bees() + [prop("nd", A.nectar_drop, 960, 540, .8, p=(960, 500, .7))],
      fx=BUZZ("#{p}b1") + BUZZ("#{p}b2") + [OFF("#{p}nd"), ON("w:passes", "#{p}nd", "a drop of nectar"), ("fromto", "w:passes", "#{p}nd", {"x": -200}, {"x": 200, "duration": 1.6, "ease": "sine.inOut"}, "the nectar goes from one bee to the other")],
      words=[("w:passes", "PASS IT!", .5, .12, 1.0, "sun", (.5, .34), .85)]),
    S("glab", GCAM("glab"), "Pass a pretend drop of nectar to a friend!", part=2, q=True, tag="pass a drop", pause=1.4, pcam=GPL("glab"), fx=ARMS("w:Pass", 0, -60, 2.0, "Gizmo holds out a hand"),
      words=[("w:Pass", "PASS IT ON!", .8, .3, .7, "sun", (.5, .67), .8)]),
    S("glab", GCAM("glab"), "Wow! The bees work together, like a team.", part=2, tag="team", pcam=GPL("glab"), fx=[("face", "w:Wow!", "gizmo", "wow")] + IDEA("w:together,"),
      words=[("w:together,", "TEAMWORK!", .8, .3, .7, "sun", (.5, .67), .85)]),
    S("ghive", HIVEC, "The hive bee takes the nectar up to the honeycomb, near the top of the hive.", part=2, tag="into the comb", pcam=HIVEP, hide=["gizmo"], props=[hcomb()], cam2=W(HIVEC, .94),
      fx=[ON("w:honeycomb,", "#{p}cb-nectar", "the cells get a little nectar")], words=[("w:honeycomb,", "HONEYCOMB!", .5, .12, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", BOARD, "Honeycomb is made of lots of little rooms, called cells.", part=2, tag="cells", pcam=PBOARD, props=[b_comb()],
      fx=[PULSE("w:cells.", "#{p}bk", 2, 1.05)], words=[("w:cells.", "CELLS!", .76, .3, 1.1, "sun", (.72, .38), .9)]),
    S("paper_gz", BOARD, "Let's count the sides of one cell. One, two, three, four, five, six!", part=2, q=True, tag="count", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_cell()],
      fx=COUNT(["w:One,", "w:two,", "w:three,", "w:four,", "w:five,", "w:six!"], "#{p}bc"), words=[("w:six!", "SIX!", .78, .3, 1.1, "sun", (.72, .38), .9)]),
    S("paper_gz", BOARD, "What shape is a cell? A circle, or a hexagon?", part=2, q=True, tag="question 5", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_cell()],
      fx=[SHOWN("#{p}bc-six"), ("signs", "w:circle,", ["CIRCLE", "HEXAGON"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "A hexagon! A hexagon is a shape with six sides.", part=2, tag="hexagon", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_cell()],
      fx=[SHOWN("#{p}bc-six"), PULSE("w:six", "#{p}bc-six", 3, 1.06)], words=[("w:hexagon!", "HEXAGON!", .5, .14, 1.0, "sun", (.5, .38), .85)]),
    S("paper_gz", BOARD, "The cells are made of wax. Where does the wax come from? From the bees, or from a store?", part=2, q=True, tag="question 6", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_comb()],
      fx=[("signs", "w:bees,", ["THE BEES", "A STORE"], 0, "wait:2.0")]),
    S("ghive", HIVE, "From the bees! Worker bees make the wax, right from their bodies.", part=2, tag="wax", pcam=HIVEP, hide=["gizmo"], props=[hcomb()] + fan_bees(), cam2=W(HIVE, .94),
      fx=BUZZ("#{p}f1") + BUZZ("#{p}f2") + BUZZ("#{p}f3") + [PULSE("w:wax,", "#{p}cb", 2, 1.03)], words=[("w:wax,", "WAX!", .2, .3, 1.1, "sun", (.5, .6), .9)]),
    S("glab", GCAM("glab"), "Draw a big hexagon in the air, with your finger!", part=2, q=True, tag="draw", pause=1.4, pcam=GPL("glab"), fx=ARMS("w:Draw", 40, 0, 2.4, "Gizmo draws in the air"),
      words=[("w:hexagon", "DRAW IT!", .8, .3, .7, "sun", (.5, .67), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Bees keep nectar in wax cells!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:cells!")],
      words=[("w:wax", "WAX CELLS!", .55, .2, .8, "sun", (.5, .36), .7)]),
    S("paper_gz", BOARD, "Nectar in the hive, in little wax cells. But it is not honey yet!", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_comb()],
      fx=[ON("w:Nectar", "#{p}bk-nectar", "the cells get nectar")], words=[("w:yet!", "NOT YET!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 3: fanning, thick honey, wax caps, food for winter
    S("glab", WIDE, "Nectar is thin and runny. How does it turn into thick honey?", part=3, trans="iris", tag="thin to thick", cam2=W(WIDE, 1.0), pcam=(GX + 60, 560, 1500), fx=IDEA("w:How"),
      words=[("w:thick", "THICK?", .74, .5, 1.1, "sun", (.5, .35), .9)]),
    S("ghive", HIVEC, "The bees fan their wings over the cells, for hours!", part=3, tag="fanning", pcam=HIVEP, hide=["gizmo"], props=[hcomb()] + fan_bees(), cam2=W(HIVEC, .94),
      fx=FANFX + [SHOWN("#{p}cb-nectar"), ON("w:fan", "#{p}cb-air", "air blows over the cells"), DRIFTX("w:fan", "#{p}cb-air", 60, 3.0)],
      words=[("w:hours!", "FOR HOURS!", .5, .55, .9, "sun", (.5, .62), .75)]),
    S("paper_gz", BOARD, "Why do the bees fan their wings? To dry the nectar, or to dance?", part=3, q=True, tag="question 7", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_cell()],
      fx=[SHOWN("#{p}bc-nectar"), ("signs", "w:dry", ["TO DRY IT", "TO DANCE"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "To dry it! The air takes away some of the water, and the nectar gets thick.", part=3, tag="it gets thick", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_cell()],
      fx=[SHOWN("#{p}bc-nectar"), ON("w:thick.", "#{p}bc-honey", "the cell fills with thick honey"), FADE("w:thick.", "#{p}bc-nectar")], words=[("w:thick.", "THICK!", .78, .3, 1.1, "sun", (.72, .38), .9)]),
    S("ghive", HIVEC, "Now it is honey! Sticky, golden honey.", part=3, tag="honey", pcam=HIVEP, hide=["gizmo"], props=[hcomb()], cam2=(960, 560, 1250),
      fx=[SHOWN("#{p}cb-nectar"), ON("w:honey!", "#{p}cb-honey", "the cells turn to golden honey"), PULSE("w:golden", "#{p}cb-honey", 2, 1.03)],
      words=[("w:honey!", "HONEY!", .5, .5, 1.1, "sun", (.5, .5), .9)]),
    S("glab", GCAM("glab"), "Fan your hands fast, like busy bee wings!", part=3, q=True, tag="fan hands", pause=1.4, pcam=GPL("glab"), fx=FLAP("w:Fan", 5, "Gizmo fans his hands"),
      words=[("w:Fan", "FAN FAN!", .8, .3, .7, "sun", (.5, .67), .85)]),
    S("paper_gz", BOARD, "What do the bees put on top of a full cell? A wax lid, or a leaf?", part=3, q=True, tag="question 8", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_cell()],
      fx=[SHOWN("#{p}bc-honey"), ("signs", "w:lid,", ["WAX LID", "A LEAF"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "A wax lid! The bees seal each cell with a wax cap.", part=3, tag="wax cap", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_cell()],
      fx=[SHOWN("#{p}bc-honey"), ON("w:seal", "#{p}bc-cap", "a wax cap closes the cell")], words=[("w:cap.", "WAX CAP!", .5, .14, 1.0, "sun", (.5, .38), .85)]),
    S("ghive", HIVEC, "The honey stays safe inside, for later.", part=3, tag="for later", pcam=HIVEP, hide=["gizmo"], props=[hcomb()], cam2=W(HIVEC, .94),
      fx=[SHOWN("#{p}cb-honey"), ON("w:safe", "#{p}cb-caps", "every cell gets a wax cap")], words=[("w:later.", "FOR LATER!", .5, .12, .95, "sun", (.5, .34), .8)]),
    S("ggarden", GARD, "Why do bees save their honey? It is their food, for the cold winter!", part=3, tag="winter", pcam=GARDP, hide=["gizmo"], props=[hbox()], cam2=W(GARD, .95),
      fx=[ON("w:winter!", "#{p}hv-snow", "snow on the hive's roof")], words=[("w:winter!", "WINTER!", .3, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Who eats the honey in the winter? The bees, or the flowers?", part=3, q=True, tag="question 9", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), props=[b_jar()],
      fx=[("signs", "w:bees,", ["THE BEES", "FLOWERS"], 0, "wait:2.0")]),
    S("ghive", HIVE, "The bees! In winter there are not many flowers, so the bees eat their honey.", part=3, tag="winter food", pcam=HIVEP, hide=["gizmo"], props=[hcomb()] + fan_bees(), cam2=W(HIVE, .94),
      fx=BUZZ("#{p}f1") + BUZZ("#{p}f2") + BUZZ("#{p}f3") + [SHOWN("#{p}cb-honey"), PULSE("w:eat", "#{p}cb-honey", 2, 1.03)], words=[("w:eat", "YUM!", .2, .3, 1.1, "sun", (.5, .6), .9)]),
    S("glab", GCAM("glab"), "Rub your tummy, like a bee with a full honey stomach!", part=3, q=True, tag="rub tummy", pause=1.4, pcam=GPL("glab"), fx=[CURL("w:Rub", 1.4), HOP("w:full")],
      words=[("w:Rub", "RUB RUB!", .8, .3, .7, "sun", (.5, .67), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Bees make honey from nectar!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:nectar!")],
      words=[("w:honey", "HONEY!", .55, .2, .9, "sun", (.5, .36), .75)]),
    S("gpark", PARK, "When you see a bee on a flower, watch from far away, and let her work!", part=3, tag="watch from far", pcam=(800, 600, 1700), cam2=W(PARK, 1.0),
      props=[prop("pf", A.flower_y, 1350, 980, .7, p=(1100, 980, .6)), prop("pb", A.bee, 1270, 690, .45, p=(1030, 720, .4))],
      fx=BUZZ("#{p}pb") + [IDEA("w:watch")[0]], words=[("w:far", "FROM FAR AWAY!", .66, .2, .8, "sun", (.5, .36), .65)]),
    S("paper_gz", BOARD, "Flowers, nectar, and lots of fanning. That is how bees make honey!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_jar()],
      fx=[PULSE("w:honey!", "#{p}bj", 3, 1.05)], words=[("w:fanning.", "SO SWEET!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .74, .5, 1.3, "sun", (.5, .36), 1.0)]),
    S("gmeadow", MEADC, "What does a bee sip from a flower? Nectar, or milk?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=MEADCP, hide=["gizmo"], props=[flw(), mbee()], cam2=(1150, 580, 1000),
      fx=BUZZ("#{p}b1") + [("signs", "w:Nectar,", ["NECTAR", "MILK"], 0, "wait:2.0")]),
    S("gmeadow", (1170, 540, 900), "Nectar! A sweet liquid, made by flowers.", part=4, tag="quiz 1 answer", pcam=(1160, 560, 950), hide=["gizmo"], props=[flw(), mbee()],
      fx=BUZZ("#{p}b1") + [ON("w:Nectar!", "#{p}fl-nectar", "the nectar shines")], words=[("w:Nectar!", "NECTAR!", .22, .18, 1.0, "sun", (.3, .38), .85)]),
    S("paper_gz", BOARD, "What shape is a honeycomb cell? A hexagon, or a square?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PBOARD, cam2=(960, 555, 1390), trans="iris", props=[b_cell()],
      fx=[("signs", "w:hexagon,", ["HEXAGON", "SQUARE"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "A hexagon, with six sides!", part=4, tag="quiz 2 answer", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_cell()],
      fx=COUNT([0.2, 0.45, 0.7, 0.95, 1.2, 1.45], "#{p}bc"), words=[("w:hexagon,", "SIX SIDES!", .5, .14, 1.0, "sun", (.5, .38), .85)]),
    S("ghive", HIVEC, "How do bees make the nectar thick? They fan their wings, or they sing?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=HIVEP, hide=["gizmo"], props=[hcomb()], trans="iris", cam2=(960, 560, 1250),
      fx=[SHOWN("#{p}cb-nectar"), PULSE(0.3, "#{p}cb-nectar", 3, 1.03), ("signs", "w:fan", ["FAN WINGS", "SING"], 0, "wait:2.0")]),
    S("ghive", HIVEC, "They fan their wings! And the nectar turns into honey.", part=4, tag="quiz 3 answer", pcam=HIVEP, hide=["gizmo"], props=[hcomb()] + fan_bees(),
      fx=FANFX + [SHOWN("#{p}cb-nectar"), ON("w:fan", "#{p}cb-air", "air blows over the cells"), ON("w:honey.", "#{p}cb-honey", "the cells turn to honey")],
      words=[("w:fan", "FAN!", .5, .55, 1.1, "sun", (.5, .62), .9)]),
    S("gpark", PARKG, "Flowers, nectar, and busy bees. That is honey! Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep06_short1", "title": "Where Does a Honey Bee Go First? Gizmo Explains", "band": ("WHERE DO BEES", "GO FIRST?"), "thumb_text": "SIP SIP!", "part": 1,
     "extra_first": [S("gmeadow", MEADC, "Where does a honey bee go first, to make honey?", part=1, q=True, tag="hook: where does she go", pcam=MEADCP, hide=["gizmo"], who="gizmo",
                       props=[flw(), mbee()], fx=[FLY(0.1, "#{p}b1", -700, -300, 1.8)] + BUZZ("#{p}b1"), pcam2=W(MEADCP, .94), words=[("w:first,", "?", .2, .3, 2.0, "sun", (.22, .6), 1.3)])]},
    {"id": "gc_ep06_short2", "title": "What Is Inside a Beehive? Gizmo Explains", "band": ("WHAT IS IN", "THE HIVE?"), "thumb_text": "SIX SIDES", "part": 2,
     "extra_first": [S("ghive", HIVEC, "What is inside a beehive? Let's peek in!", part=2, q=True, tag="hook: inside a beehive", pcam=HIVEP, hide=["gizmo"], who="gizmo", pcam2=W(HIVEP, .94),
                       cam2=W(HIVEC, .94), props=[hcomb()] + fan_bees(), fx=BUZZ("#{p}f1") + BUZZ("#{p}f2") + BUZZ("#{p}f3"),
                       words=[("w:beehive?", "?", .82, .3, 2.0, "sun", (.5, .6), 1.3)])]},
    {"id": "gc_ep06_short3", "title": "How Does Nectar Turn Into Honey? Gizmo Explains", "band": ("HOW DOES IT", "GET THICK?"), "thumb_text": "FAN FAN!", "part": 3,
     "extra_first": [S("ghive", HIVEC, "How does runny nectar turn into thick, golden honey?", part=3, q=True, tag="hook: nectar into honey", pcam=HIVEP, hide=["gizmo"], who="gizmo", pcam2=W(HIVEP, .94),
                       props=[hcomb()], fx=[SHOWN("#{p}cb-nectar"), ON("w:golden", "#{p}cb-honey", "the cells turn golden")], words=[("w:honey?", "?", .82, .3, 2.0, "sun", (.75, .4), 1.3)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


def _lit(fn, *parts):      # a prop drawn with some of its parts shown (for a thumbnail: no timeline there)
    def f(p):
        s = fn(p)
        for x in parts: s = s.replace(f'id="{p}-{x}" opacity="0"', f'id="{p}-{x}" opacity="1"')
        return s
    return f


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep06": {"place": "ghive", "cam": (960, 560, 1300), "actors": [],
                "props": [(_lit(A.comb_big, "honey"), 960, 640, 1.25), (A.bee, 1200, 400, .9)],
                "words": [("SO", 400, 330, 200, ""), ("SWEET", 400, 540, 190, "sun")]},
    "gc_ep06_short1": {"place": "gmeadow", "cam": (1150, 560, 950), "actors": [],
                       "props": [(_lit(A.flower, "nectar"), FX_, FY_, 1.0), (A.bee, 1010, 560, .9)],
                       "words": [("SIP SIP!", 540, 1600, 165, "sun")]},
    "gc_ep06_short2": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(_lit(A.cell, "six"), 960, 620, 1.1)],
                       "words": [("SIX", 540, 1500, 220, ""), ("SIDES", 540, 1730, 220, "sun")]},
    "gc_ep06_short3": {"place": "ghive", "cam": (960, 520, 1300), "actors": [],
                       "props": [(_lit(A.comb, "honey", "air"), 960, 640, 1.0), (A.bee, 960, 330, .9)],
                       "words": [("FAN", 540, 1500, 220, ""), ("FAN!", 540, 1730, 220, "sun")]},
}
