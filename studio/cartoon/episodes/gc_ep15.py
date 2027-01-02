"""gc_ep15: "Why Do Leaves Change Color?" - Gizmo Explains cartoon explainer (daily run, Dec 7 2026, session_014CFVfuCvUf5LxhnFKGuXY).
Gizmo hosts in his lab, at his bench, in the summer park, in the flower meadow, in the sunny yard and in the park in autumn (new place gfall).
Three parts, each cut whole into one Short: 1. why leaves are green: chlorophyll gives leaves their green colour; it uses sunlight to make food
(sugar) for the tree; leaves are green in spring and summer because they make lots of chlorophyll; 2. why leaves turn yellow and orange: in the
fall the days get shorter and there is less sunlight; that tells the leaf to stop making chlorophyll; the green fades and yellow and orange show;
the yellow and orange were in the leaf all along, hidden by the green; the orange in some leaves is the same colour stuff (carotene) that makes
a carrot orange; 3. red leaves and winter: sometimes sugar gets trapped in a leaf and makes a brand new red colour (red to purple) that was not
there in summer; a cool fall makes red maple leaves brighter; many trees drop their leaves to save energy for winter, and live on what they
stored in summer; pine trees (conifers) stay green all year.

FACTS, read at the source on Dec 7 2026 (pages read in this session by the page reader; quotes copied from the page text, under 125 characters):
 [NPS] National Park Service, "Why Do Leaves Change in the Fall?" (nps.gov/articles/why-do-leaves-change-in-the-fall.htm):
   "Chlorophyll is also what gives a plant its green color."   "It absorbs the sun's rays to turn sunlight into food and energy for the tree."
   "When the temperature drops and there is less daylight, the tree begins to conserve the energy"
   "A good example of this is carotene, the pigment responsible for orange leaves."   "It is the same pigment that makes a carrot orange!"
   "When there is a cool fall, the red maple leaves appear brighter as well."   "One way trees save energy for winter is by dropping their leaves."
 [NOAA] NOAA NESDIS, "Why Do Leaves Change Color?" (nesdis.noaa.gov, K-12 education):
   "Leaves are green in the spring and summer because that's when they are making lots of chlorophyll."
   "Chlorophyll is important because it helps plants make energy from sunlight—a process called photosynthesis."
   "As summer fades into fall, the days start getting shorter and there is less sunlight."
   "This is a signal for the leaf to prepare for winter and to stop making chlorophyll."
   "Once this happens, the green color starts to fade and the reds, oranges, and yellows become visible."
 [SM] Smithsonian Science Education Center, "Why Do Leaves Change Color in the Fall?" (smithsonianmag.com, 2017):
   "Chlorophyll is a chemical inside leaves and needles that makes them green."   "The leaves convert energy from sunlight into sugars the tree uses for food."
   "When the days get shorter, the chlorophyll in the leaves breaks down."   "But the yellow and orange pigments you see in autumn are actually always there."
   "They are just masked until other changes happen."   "Sometimes sugars get trapped in the leaves."   "These are called anthocyanins."
   "The sugars produce new pigments that were not part of the leaf during the growing season."
   "In winter, trees live off nutrients that have been stored during the summer months."
   "Trees that stay green all the time are coniferous."   "Conifer needles are adapted to stay green all year,"
 [KG] KidsGardening, "Why Leaves Change Colors": "Other pigments, such as the yellow and orange carotenoids, are masked in most plants"
   "Carotenoid pigments include the familiar carotene — which gives carrots their signature orange color"
   "resulting in a display of leaf colors that ranges from bright red to purple."
 [BR] Britannica, "Why do leaves change colour in the fall?": "Green leaves get their color from the photosynthetic pigment chlorophyll."
   "This can then reveal other leaf pigments that were masked by the green, such as yellow and orange carotenoids."
 Not read (page did not load as text): ASU Ask A Biologist; nothing is taken from it.
 Said as: leaves are green in spring and summer because they make lots of chlorophyll; chlorophyll gives leaves their green colour; it uses
 sunlight to make food, sugar, for the tree; in the fall the days get shorter and there is less sunlight; that tells the leaf to stop making
 chlorophyll; the green fades and yellow and orange show; the yellow and orange were in the leaf all along, hidden by the green; the orange in
 some leaves is the same colour stuff that makes a carrot orange; sometimes sugar gets stuck in a leaf and makes a brand new red colour, even
 purple; a cool fall makes red maple leaves look brighter; many trees drop their leaves to save energy for winter; in winter a tree lives on
 what it stored in summer; pine trees stay green all year, their needles stay green.
 Not said (not on a page read today, or not needed): the words carotenoid, anthocyanin, xanthophyll, photosynthesis; that every leaf turns red;
 how the leaf falls off (the cut-off layer); weather other than "cool"; which trees turn which colour, other than red maples.
 Pictures that are ours, not facts: the leaf's layers drawn as see-through sheets, the day bar, the sparkles of sugar, the colours chosen.
 Safe: nothing a child could copy unsafely: the things to do are holding the hands up like leaves, curling up small and popping up
 (peekaboo), swaying gently like a falling leaf, looking for coloured leaves outside with a grown-up; no climbing, nothing to eat or pick.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep09 as A9      # registers gyard
import art_gc_ep14 as A14     # the glowing Sun
import art_gc_ep15 as A       # registers gfall; the leaf props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: National Park Service (Why Do Leaves Change in the Fall?), NOAA NESDIS (Why Do Leaves Change Color?), "
       "Smithsonian Science Education Center (Why Do Leaves Change Color in the Fall?), KidsGardening (Why Leaves Change Colors), Britannica (Why do leaves change colour in the fall?).")
EP = {"id": "gc_ep15", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Why Do Leaves Change Color? Gizmo Explains", "thumb_text": "FALL!", "series": "Gizmo Explains",
      "description": ("Why do leaves change color? Gizmo the robot finds out why leaves are green in summer and turn yellow, orange and red in the fall. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that chlorophyll gives leaves their green color and uses sunlight to make food for the tree, that shorter fall days "
                      "tell the leaf to stop making chlorophyll, that the yellow and orange were hiding under the green all along (the same orange "
                      "that makes a carrot orange), that red is a brand new color made in the fall, that many trees drop their leaves to save energy "
                      "for winter, and that pine trees stay green all year.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why do leaves change color", "fall leaves for kids", "autumn leaves", "chlorophyll for kids", "why are leaves green", "leaf science for kids",
               "seasons for kids", "fall science", "trees for kids", "science for kids", "Gizmo Explains", "Gizmo the robot"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gfall": [("gizmo", "gizmo", 470, 960, .6)],
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)],
          "gyard": [("gizmo", "gizmo", 560, 900, .6)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def FADE(at, sel, d=2.0, to=0, what="the green fades away"): return ("to", at, sel, {"opacity": to, "duration": d, "ease": "sine.inOut"}, what)
def PEEK(at, sel, what="the green slides away and back: the yellow was under it all along"):
    return ("to", at, sel, {"keyframes": [{"opacity": 0, "duration": .8}, {"opacity": 0, "duration": .8}, {"opacity": 1, "duration": .8}, {"opacity": 1, "duration": .5}, {"opacity": 0, "duration": .8}]}, what)
def SHRINK(at, sel, to=.55, d=2.4, what="the bar of daylight gets shorter"):
    return ("fromto", at, sel + "-bar", {"scaleX": 1, "svgOrigin": "-356 0"}, {"scaleX": to, "svgOrigin": "-356 0", "duration": d, "ease": "power1.inOut"}, what)
def SHORTBAR(sel, to=.55): return ("fromto", 0, sel + "-bar", {"scaleX": to, "svgOrigin": "-356 0"}, {"scaleX": to, "svgOrigin": "-356 0", "duration": .01}, "")
def DROP(at, sel, k, dy=640, dx=60, d=3.2, what=""):
    """one leaf of a tree (-lk) appears and falls, swaying, to the ground"""
    return ("fromto", at, f"{sel}-l{k}", {"opacity": 1, "x": 0, "y": 0, "rotation": 0}, {"keyframes": [{"x": dx, "y": dy * .35, "rotation": 25, "duration": d * .35, "ease": "sine.inOut"},
            {"x": -dx * .4, "y": dy * .7, "rotation": -20, "duration": d * .35, "ease": "sine.inOut"}, {"x": dx * .5, "y": dy, "rotation": 10, "duration": d * .3, "ease": "sine.out"}]}, what)
def DROPS(at, sel, what="leaves fall from the tree"): return [DROP(at, sel, k, 560 + 40 * k, (70, -60, 50, -80)[k], 3.0 + .3 * k, what if k == 0 else "") for k in range(4)]
def DRIFT(at, sel, n=6, dy=420, what="leaves drift down, swaying"):
    return [("to", at, f"{sel}-d{k}", {"keyframes": [{"x": 50 * (-1) ** k, "y": dy * .4, "rotation": 20 * (-1) ** k, "duration": 1.4, "ease": "sine.inOut"},
             {"x": -40 * (-1) ** k, "y": dy * .8, "rotation": -15 * (-1) ** k, "duration": 1.4, "ease": "sine.inOut"}, {"x": 0, "y": dy, "rotation": 0, "duration": 1.0, "ease": "sine.out"}], "delay": .25 * k}, what if k == 0 else "")
            for k in range(n)]
def SWAY(at, n=3, what="Gizmo sways side to side, like a leaf floating down"):
    return ("to", at, "#{p}gizmo-body", {"keyframes": [{"rotation": r, "svgOrigin": "0 0", "duration": .5} for _ in range(n) for r in (-8, 8)] + [{"rotation": 0, "svgOrigin": "0 0", "duration": .4}]}, what)


# ------------------------------------------------------------------ cameras, props
# the park, in summer (gpark) and in autumn (gfall): Gizmo on the path at the left, a big tree as a prop on the right
TREE = (1250, 610, 1400); TREEP = (1250, 640, 1500)
def tree(green=1, red=0, name="bt", s=.85): return prop(name, lambda p: A.bigtree(p, green, red), 1250, 1000, s, p=(1250, 1000, .66))      # 9:16: smaller, so its crown sits under the word and the signs
TREEQ = (1250, 600, 1500); TREEQP = (1250, 560, 1600)
GTREE = (900, 600, 1800)                                     # Gizmo and the tree
def fdrift(): return prop("fd", A.fallers, 1150, 520, 1.0, p=(1150, 480, .62))
# the yard with the Sun low in the sky (fall: less daylight)
def ylow(): return prop("su", A14.glowsun, 1350, 520, .42, p=(1150, 560, .4))

# the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_leaf(name="lf", green=1, red=0, sp=0): return prop(name, lambda p: A.leaf(p, green, red, sp), 960, 540, 1.05, p=(960, 640, 1.25))
def b_sunleaf(): return prop("sl", A.sunleaf, 960, 580, .85, p=(960, 660, .72))
def b_day(): return prop("db", A.daybar, 960, 600, 1.0, p=(960, 660, .74))
def b_carrot(): return prop("cl", A.carrotleaf, 960, 560, .85, p=(960, 650, .75))
def b_pine(): return prop("pm", A.pinemaple, 960, 600, .62, p=(960, 660, .62))
def b_trio(): return prop("tr", A.leaftrio, 960, 580, .85, p=(960, 650, .72))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: a big green tree that turns orange)
    S("gfall", TREE, "Why do leaves change color? Look! This green tree is turning yellow and orange!", q=True, tag="hook: the tree", pcam=TREEP, hide=["gizmo"], props=[tree()],
      cam2=W(TREE, 1.08), fx=[FADE("w:turning", "#{p}bt-gr", 2.6, 0, "the green crown fades to yellow and orange"), *DROPS("w:orange!", "#{p}bt")],
      words=[("w:orange!", "WOW!", .2, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Green leaves can turn yellow, orange, and even red!", tag="hook: three leaves", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .9),
      fx=[ON("w:Green", "#{p}tr-g0", "a ring around the green leaf"), ON("w:orange,", "#{p}tr-g1", "a ring around the yellow leaf"), ON("w:red!", "#{p}tr-g2", "a ring around the red leaf")],
      words=[("w:red!", "COLORS!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Today, let's find out why leaves change color!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the intro enters on a cut: the iris left a blue disc on Gizmo's screen (gc_ep15 frames, za_ep35 rule)
    S("glab", WIDE, "Welcome to my lab, little leaf explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we find out why leaves are green, why they turn yellow and orange, and where red comes from!", tag="today", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .86),
      fx=[ON("w:green,", "#{p}tr-g0", ""), PULSE("w:green,", "#{p}tr-a", 1, 1.06), ON("w:yellow", "#{p}tr-g1", ""), PULSE("w:yellow", "#{p}tr-b", 1, 1.06),
          ON("w:red", "#{p}tr-g2", ""), PULSE("w:red", "#{p}tr-c", 1, 1.06)],
      words=[("w:comes", "LET'S GO!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 1: why leaves are green
    S("paper_gz", BOARD, "In spring and summer, leaves are green. The green comes from chlorophyll, inside the leaf.", part=1, trans="iris", tag="green leaf", pcam=PBOARD, props=[b_leaf()], cam2=W(BOARD, .88),
      fx=[PULSE("w:chlorophyll,", "#{p}lf-gr", 2, 1.04)], words=[("w:green.", "GREEN!", .78, .14, 1.0, "sun", (.5, .34), .85)]),
    S("gpark", TREEQ, "What color are most leaves in summer? Green, or blue?", part=1, q=True, tag="question 1", pause=3.2, pcam=TREEQP, cam2=W(TREEQ, 1.2), pcam2=W(TREEQP, 1.2), hide=["gizmo"], props=[tree()],
      fx=[("signs", "w:Green,", ["GREEN", "BLUE"], 0, "wait:2.0")]),
    S("gpark", GTREE, "Green! A leaf gets its green color from chlorophyll.", part=1, tag="green answer", pcam=GP("gpark"), cam2=W(GTREE, 1.05), props=[tree()],
      fx=[HOP("w:Green!:1"), *IDEA("w:chlorophyll.")], words=[("w:Green!:1", "GREEN!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Where is the chlorophyll? Inside the leaf, or inside a rock?", part=1, q=True, tag="question 1b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf()],
      fx=[PULSE(0.5, "#{p}lf", 2, 1.04), ("signs", "w:leaf,", ["LEAF", "ROCK"], 0, "wait:2.0")]),
    S("gpark", TREE, "Inside the leaf! Every green leaf on this tree is full of chlorophyll.", part=1, tag="leaf answer", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree()],
      fx=[PULSE("w:Every", "#{p}bt-gr", 2, 1.03), PULSE("w:full", "#{p}bt-gr", 1, 1.03)], words=[("w:leaf!", "IN THE LEAF!", .2, .16, .9, "sun", (.5, .34), .75)]),
    S("paper_gz", BOARD, "Chlorophyll uses sunlight to make food for the tree. Sweet sugar!", part=1, tag="food", pcam=PBOARD, props=[b_sunleaf()], cam2=W(BOARD, .9),
      fx=[ON("w:sunlight", "#{p}sl-rays", "sunbeams reach the leaf"), ON("w:food", "#{p}sl-lf-sp", "sparkles of sugar in the leaf"), PULSE("w:Sweet", "#{p}sl-lf-sp", 2, 1.08)],
      words=[("w:sugar!", "SUGAR!", .74, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What does a leaf use to make food? Sunlight, or moonlight?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_sunleaf()],
      fx=[ON(0.5, "#{p}sl-rays", "sunbeams reach the leaf"), ("signs", "w:Sunlight,", ["SUNLIGHT", "MOONLIGHT"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Sunlight! Leaves turn sunlight into sugar, the tree's food.", part=1, tag="sunlight answer", pcam=GP("gmeadow"),
      fx=[HOP("w:Sunlight!:1"), *UP("w:sugar,", 1.6)], words=[("w:Sunlight!:1", "SUNLIGHT!", .7, .2, .95, "sun", (.5, .34), .8)]),
    S("glab", (GX, 640, 1400), "Hold your hands up high, like leaves catching sunlight. Catch, catch!", part=1, q=True, tag="leaf copy", pause=2.2, pcam=GP("glab"),
      fx=UP("w:Hold", 2.2) + [HOP("w:Catch,:1"), HOP("w:catch!:2")], words=[("w:Catch,:1", "CATCH!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QBIG, "In summer, does a leaf make lots of chlorophyll, or none at all?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf()],
      fx=[PULSE(0.5, "#{p}lf-gr", 2, 1.04), ("signs", "w:lots", ["LOTS", "NONE"], 0, "wait:2.0")]),
    S("gpark", TREE, "Lots! That is why summer leaves look so green.", part=1, tag="lots", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree()],
      fx=[PULSE("w:Lots!", "#{p}bt-gr", 2, 1.03)], words=[("w:Lots!", "LOTS!", .2, .16, 1.1, "sun", (.5, .34), .9)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Chlorophyll makes leaves green! One more time. Chlorophyll makes leaves green!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Chlorophyll:1"), HOP("w:green!:1"), *IDEA("w:time."), HOP("w:green!:2")], words=[("w:green!:1", "GREEN!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Chlorophyll makes leaves green, and it makes food from sunlight. But why do leaves change in the fall? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_sunleaf()],
      fx=[PULSE("w:green,", "#{p}sl-lf", 1, 1.05), ON("w:food", "#{p}sl-rays", ""), ON("w:sunlight.", "#{p}sl-lf-sp", ""), PULSE("w:change", "#{p}sl-lf", 2, 1.05)], words=[("w:fall?", "WHY?", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    # ---------------------------------------------------------------- PART 2: the green fades, the hidden yellow and orange show
    S("paper_gz", BOARD, "In the fall, the days get shorter. There is less sunlight.", part=2, trans="iris", tag="shorter days", pcam=PBOARD, props=[b_day()], cam2=W(BOARD, .9),
      fx=[SHRINK("w:shorter.", "#{p}db", .5, 2.4)], words=[("w:shorter.", "SHORTER!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "In the fall, do the days get longer, or shorter?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_day()],
      fx=[SHRINK(0.4, "#{p}db", .5, 3.0), ("signs", "w:longer,", ["LONGER", "SHORTER"], 1, "wait:2.0")]),
    S("gyard", (900, 600, 1800), "Shorter! Shorter days tell the leaves to stop making chlorophyll.", part=2, tag="stop", pcam=GP("gyard"), cam2=(900, 600, 1900), props=[ylow()],
      fx=[HOP("w:Shorter!:1"), ("to", "w:stop", "#{p}gizmo-body", {"rotation": -6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1}, "Gizmo leans")],
      words=[("w:stop", "STOP!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gfall", GTREE, "Less sunlight is a signal. It tells the leaves to get ready for winter!", part=2, tag="signal", pcam=GP("gfall"), cam2=W(GTREE, 1.05), props=[tree()],
      fx=[*IDEA("w:signal."), HOP("w:winter!")], words=[("w:signal.", "GET READY!", .5, .16, .9, "sun", (.5, .34), .75)]),
    S("paper_gz", BOARD, "Then the green fades away. And look! Yellow and orange show up!", part=2, tag="green fades", pcam=PBOARD, props=[b_leaf()], cam2=W(BOARD, .88),
      fx=[FADE("w:fades", "#{p}lf-gr", 2.2)], words=[("w:Yellow", "YELLOW!", .78, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "When the green fades, what colors show? Yellow and orange, or blue?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf()],
      fx=[FADE(0.6, "#{p}lf-gr", 2.0, .45, "the green starts to fade"), ("signs", "w:Yellow", ["YELLOW", "BLUE"], 0, "wait:2.0")]),
    S("gfall", TREE, "Yellow and orange! The leaves turn bright and warm.", part=2, tag="yellow answer", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree()],
      fx=[FADE("w:Yellow", "#{p}bt-gr", 2.2, 0, "the green crown turns yellow and orange"), *DROPS("w:warm.", "#{p}bt")], words=[("w:Yellow", "ORANGE!", .2, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Here is a secret. The yellow and orange were in the leaf all along! The green was hiding them, like a blanket!", part=2, tag="secret", pcam=PBOARD, props=[b_leaf()], cam2=W(BOARD, .88),
      fx=[PEEK("w:yellow", "#{p}lf-gr")], words=[("w:hiding", "HIDING!", .78, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Was the yellow in the leaf all summer long? Yes, or no?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf()],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("gfall", GTREE, "Yes! It was hiding under the green, all summer long.", part=2, tag="yes", pcam=GP("gfall"), cam2=W(GTREE, 1.05), props=[tree(0)],
      fx=[HOP("w:Yes!"), *IDEA("w:hiding")], words=[("w:Yes!", "YES!", .5, .16, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "The orange in some leaves is the same color stuff that makes a carrot orange! Crunch!", part=2, tag="carrot", pcam=PBOARD, props=[b_carrot()], cam2=W(BOARD, .9),
      fx=[ON("w:leaves", "#{p}cl-g1", "a ring around the orange leaf"), ON("w:carrot", "#{p}cl-g0", "a ring around the carrot")],
      words=[("w:carrot", "CARROT!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Hide like the yellow! Curl up small, then pop up. Peekaboo!", part=2, q=True, tag="peekaboo copy", pause=2.2, pcam=GP("glab"),
      fx=[CURL("w:Curl", 1.4), HOP("w:pop"), HOP("w:Peekaboo!")] + IDEA("w:Peekaboo!"), words=[("w:Peekaboo!", "PEEKABOO!", .76, .3, .9, "sun", (.5, .36), .75)]),
    S("gfall", GCAM("gfall", 1300), "Say it with me. Yellow was hiding! One more time. Yellow was hiding!", part=2, q=True, tag="say it 2", pcam=GPL("gfall"),
      fx=[HOP("w:Yellow:1"), HOP("w:hiding!:1"), *IDEA("w:time."), HOP("w:hiding!:2")], words=[("w:hiding!:1", "HIDING!", .8, .55, .8, "sun", (.5, .67), .75)]),
    S("paper_gz", BOARD, "Shorter days, the green fades, and the yellow and orange show. But where does red come from?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_trio()],
      fx=[ON("w:green", "#{p}tr-g0", ""), ON("w:yellow", "#{p}tr-g1", ""), ON("w:red", "#{p}tr-g2", "")], words=[("w:red", "RED?", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    # ---------------------------------------------------------------- PART 3: red is made new; winter; pines stay green
    S("paper_gz", BOARD, "Some leaves turn red. In the fall, sugar can get stuck inside the leaf.", part=3, trans="iris", tag="sugar stuck", pcam=PBOARD, props=[b_leaf("lf", 0)], cam2=W(BOARD, .9),
      fx=[ON("w:sugar", "#{p}lf-sp", "sparkles of sugar in the leaf"), PULSE("w:stuck", "#{p}lf-sp", 2, 1.08)], words=[("w:sugar", "SUGAR!", .78, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "The sugar makes a brand new color. Red, and even purple!", part=3, tag="red new", pcam=PBOARD, props=[b_leaf("lf", 0, 0, 1)], cam2=W(BOARD, .9),
      fx=[FADE("w:brand", "#{p}lf-rd", 2.0, 1, "the leaf turns red"), FADE("w:Red,", "#{p}lf-sp", .6, 0, "")], words=[("w:Red,", "RED!", .78, .14, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "Was the red hiding all summer, or is it made new in the fall?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf("lf", 0, 1)],
      fx=[("signs", "w:hiding", ["HIDING", "NEW"], 1, "wait:2.0")]),
    S("gfall", TREE, "Made new! Red is a new color, made in the fall.", part=3, tag="new answer", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree(0)],
      fx=[FADE("w:Red", "#{p}bt-rd", 1.6, 1, "red patches appear on the tree")], words=[("w:new!", "NEW!", .2, .16, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Float like a falling leaf. Sway this way, sway that way, and land softly.", part=3, q=True, tag="sway copy", pause=2.2, pcam=GP("glab"),
      fx=[SWAY("w:Sway:1", 3), ("hop", "w:softly.", "gizmo", 1)], words=[("w:Sway:1", "SWAY!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gfall", TREE, "Then many trees drop their leaves. That saves energy for winter.", part=3, trans="iris", tag="drop", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree(0, 1)],
      fx=DROPS("w:drop", "#{p}bt"), words=[("w:winter.", "WINTER!", .2, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gfall", TREEQ, "Why do trees drop their leaves? To save energy, or to play a game?", part=3, q=True, tag="question 8", pause=3.2, pcam=TREEQP, cam2=W(TREEQ, 1.2), pcam2=W(TREEQP, 1.2), hide=["gizmo"],
      props=[tree(0, 1), fdrift()], fx=DRIFT(0.4, "#{p}fd") + [("signs", "w:save", ["ENERGY", "A GAME"], 0, "wait:2.0")]),
    S("gfall", GTREE, "To save energy! In winter, a tree lives on what it stored up in summer.", part=3, tag="energy", pcam=GP("gfall"), cam2=W(GTREE, 1.05), props=[tree(0, 1)],
      fx=[HOP("w:save"), *IDEA("w:stored")], words=[("w:energy!", "ENERGY!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "But some trees stay green all year, like this pine tree. Its needles stay green!", part=3, tag="pine", pcam=PBOARD, props=[b_pine()], cam2=W(BOARD, .9),
      fx=[ON("w:pine", "#{p}pm-g0", "a ring around the pine")], words=[("w:needles", "NEEDLES!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "Which tree stays green all winter? The pine, or the maple?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_pine()],
      fx=[("signs", "w:pine,", ["PINE", "MAPLE"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "The pine! Pine needles are made to stay green all year.", part=3, tag="pine answer", pcam=PBOARD, props=[b_pine()], cam2=W(BOARD, .84),
      fx=[ON("w:pine!:1", "#{p}pm-g0", ""), PULSE("w:green:1", "#{p}pm-pi", 2, 1.04)], words=[("w:pine!:1", "PINE!", .5, .14, 1.1, "sun", (.5, .34), .9)]),
    S("gbench", (900, 560, 1500), "Say it with me. Red is brand new!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:Red"), HOP("w:new!"), *WIDEARMS("w:new!", 1.2)],
      words=[("w:new!", "NEW!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("glab", (GX, 640, 1400), "Next time you are outside with a grown-up, look! What leaf colors can you find?", part=3, q=True, tag="look around", pause=2.6, pcam=GP("glab"),
      fx=[("to", "w:look", "#{p}gizmo-body", {"keyframes": [{"rotation": r, "svgOrigin": "0 0", "duration": .5} for r in (-8, 8, -8, 0)]}, "Gizmo looks around"), *IDEA("w:colors")],
      words=[("w:look", "LOOK!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Green comes from chlorophyll. When it fades, yellow and orange show, and red is made new. That is why leaves change color!", part=3, tag="part 3 recap", pcam=PBOARD,
      props=[b_trio()], fx=[ON("w:Green", "#{p}tr-g0", ""), PULSE("w:Green", "#{p}tr-a", 1, 1.06), ON("w:yellow", "#{p}tr-g1", ""), PULSE("w:yellow", "#{p}tr-b", 1, 1.06),
          ON("w:red", "#{p}tr-g2", ""), PULSE("w:red", "#{p}tr-c", 1, 1.06), PULSE("w:change", "#{p}tr", 1, 1.04)],
      words=[("w:That", "THAT'S IT!", .5, .14, .95, "sun", (.5, .34), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What color does chlorophyll make leaves? Green, or purple?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_leaf()],
      fx=[("signs", "w:Green,", ["GREEN", "PURPLE"], 0, "wait:2.0")]),
    S("gpark", TREE, "Green! Chlorophyll makes leaves green, and makes food from sunlight.", part=4, tag="quiz 1 answer", pcam=TREEP, cam2=W(TREE, 1.08), hide=["gizmo"], props=[tree()],
      fx=[PULSE("w:green,:2", "#{p}bt-gr", 2, 1.03)], words=[("w:Green!:1", "GREEN!", .2, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What tells leaves to stop making green? Loud music, or shorter days?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris",
      props=[b_day()], fx=[SHRINK(0.4, "#{p}db", .5, 3.0), ("signs", "w:music,", ["MUSIC", "SHORTER"], 1, "wait:2.0")]),
    S("gyard", (900, 600, 1800), "Shorter days! Less sunlight, so the green fades away.", part=4, tag="quiz 2 answer", pcam=GP("gyard"), cam2=(900, 600, 1900), props=[ylow()],
      fx=[HOP("w:Shorter"), *IDEA("w:fades")], words=[("w:Shorter", "SHORTER!", .5, .16, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "Which color was hiding under the green? Yellow, or red?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_leaf()],
      fx=[("signs", "w:Yellow,", ["YELLOW", "RED"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "Yellow! And red is a brand new color, made in the fall.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .84),
      fx=[ON("w:Yellow!", "#{p}tr-g1", "a ring around the yellow leaf"), ON("w:red", "#{p}tr-g2", "a ring around the red leaf")], words=[("w:Yellow!", "YELLOW!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("gfall", GTREE, "Green, yellow, orange, and red. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gfall"), cam2=W(GTREE, 1.05), props=[tree(0, 1)],
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring"), *DROPS(0.4, "#{p}bt")], words=[("w:Thanks", "BYE-BYE!", .3, .16, 1.1, "pill", (.5, .36), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gpark", "gfall", "gyard", "gmeadow") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep15_short1", "title": "Why Are Leaves Green? Gizmo Explains", "band": ("WHY ARE LEAVES", "GREEN?"), "thumb_text": "YUM!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Why are leaves green? Let's find out!", part=1, q=True, tag="hook: green", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_sunleaf()], fx=[ON(0.3, "#{p}sl-rays", "sunbeams reach the leaf")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep15_short2", "title": "Why Do Leaves Turn Yellow? Gizmo Explains", "band": ("LEAVES TURN", "YELLOW?"), "thumb_text": "PEEKABOO!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "Why do leaves turn yellow? Let's find out!", part=2, q=True, tag="hook: yellow", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_leaf()], fx=[FADE(0.4, "#{p}lf-gr", 2.0)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep15_short3", "title": "Why Do Some Leaves Turn Red? Gizmo Explains", "band": ("WHY DO LEAVES", "TURN RED?"), "thumb_text": "BRAND NEW!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Why do some leaves turn red? Let's find out!", part=3, q=True, tag="hook: red", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_leaf("lf", 0)], fx=[FADE(0.4, "#{p}lf-rd", 2.0, 1, "the leaf turns red")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep15": {"place": "gfall", "cam": (1250, 590, 1300), "actors": [],
                "props": [(lambda p: A.bigtree(p, 0, 1), 1250, 1000, .85)],
                "words": [("FALL!", 290, 190, 170, "sun")]},
    "gc_ep15_short1": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.leaf(p, 1, 0, 1), 960, 600, 2.0)],
                       "words": [("YUM!", 540, 1730, 220, "sun")]},
    "gc_ep15_short2": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.leaf(p, 0), 960, 600, 2.0)],
                       "words": [("PEEKABOO!", 540, 1730, 170, "sun")]},
    "gc_ep15_short3": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.leaf(p, 0, 1), 960, 600, 2.0)],
                       "words": [("BRAND NEW!", 540, 1730, 160, "sun")]},
}
