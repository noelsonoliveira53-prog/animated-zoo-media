"""gc_ep21: "How Does a Caterpillar Become a Butterfly?" - Gizmo Explains cartoon explainer (daily run, Dec 13 2026, session_014CFVfXUjKPE9tkEw62S4Sj).
Gizmo hosts in his lab, at his bench, in the park, on the bike path and in the meadow. Three parts, each cut whole into one Short:
1. egg and caterpillar: four stages; a butterfly lays a tiny egg on a leaf; monarchs lay eggs only on milkweed; after about four days a tiny
caterpillar hatches and often eats its eggshell first; its job is to eat and grow; monarch caterpillars eat only milkweed; 2. skin and chrysalis:
it grows and sheds its skin, most caterpillars five times; it hangs upside down, sheds its skin one last time and is a chrysalis; a chrysalis
does not move or eat; inside, the body changes into a butterfly (wings, legs); 3. the butterfly: it comes out with damp, wrinkled wings, pumps
them until they are dry and strong, waits up to about two hours before flying; it drinks nectar from flowers with a long tube used like a straw
and curls it up when it flies on; it lays eggs and the cycle starts again; the change is called metamorphosis.

FACTS, read at the source on Dec 13 2026 (nine pages read in this session by the page reader, all loaded; quotes copied from the page text):
 [US] USDA Forest Service, "Monarch Butterfly Biology" (fs.usda.gov/wildflowers/pollinators/Monarch_Butterfly/biology):
   "The monarch has four distinct life stages: egg, larva (caterpillar), pupa (chrysalis), and adult."
   "The eggs hatch about four days after they are laid."   "In as few as five days, the monarch develops from a pupa to an adult."
 [BC] Butterfly Conservation, "Life Cycle of Butterflies and Moths": "Butterflies and moths go through four key stages of metamorphosis; egg,
   caterpillar, pupa, and adult."   "Butterflies and moths lay really small eggs."   "Eggs are usually laid on plants that the hatching caterpillar
   will like to eat"   "The job of the caterpillar is to eat and grow."   "Most caterpillars will shed their skin five times in total."
   "Inside, the body-parts of the caterpillar break down and reform to make the adult butterfly or moth."
   "When it first emerges it's wings look damp and wrinkled"   "it soon starts pumping fluid into its wings until they are dry and strong enough to fly"
 [AM] American Museum of Natural History, "Butterfly Metamorphosis": "First, a butterfly lays an egg on a plant."   "A caterpillar hatches out of it,
   and gets busy eating."   "For some species, a caterpillar's first meal is its own eggshell."   "As they grow, they shed their skin"
   "flips to hang from the underside of the branch"   "sheds its skin one last time to reveal its chrysalis"   "Pupa don't move or eat."
   "body tissue breaks down and reforms as wings, legs, and other adult parts."   "Metamorphosis. Noun: the process of transformation in distinct stages."
   "so it can start the butterfly life cycle all over again."
 [FM] Florida Museum, "Butterfly Life Cycle": "Its first meal is usually the eggshell"   "molting and occurs several times as the larva grows"
   "the butterfly/moth must remain suspended while waiting up to two hours for its wings to dry"   "Once the wings are stretched and dried, the
   adult flies off to feed, find a mate and begin the cycle again."   "most butterfly caterpillars form a chrysalis"
 [FW] U.S. Fish and Wildlife Service, "Spreading Milkweed, Not Myths": "Monarch butterflies lay their eggs on just one type of plant, and that's
   milkweed"   "Monarchs caterpillars only eat milkweed."
 [MS] Michigan State University, "Eastern monarch butterfly": "while adult butterflies drink nectar from a variety of flowers."
 [MD] Missouri Department of Conservation, Xplor "Nature's Exclamation Points": "Adult butterflies feed primarily on flower nectar."
   "Butterflies use a feeding tube, or proboscis, to slurp up nectar"   "They curl the proboscis up when they are on the go."
 [NW] National Wildlife Federation, "Monarchs" (kids PDF): "they each uncoil a long proboscis (pro-BAH-sis) and use it as a straw."
   "Inside the chrysalis, it changes into an adult."
 Not said: a number of eggs (the pages differ), a caterpillar's length of days (no page gives one for monarchs), "J" (no page calls the hanging
 shape a J), the word proboscis (said as "a long tube, like a straw"), tasting with feet (not found). "Many caterpillars eat their eggshell first"
 is said as the pages say it (usually / some species). Pictures that are ours, not facts: the faces, the counting dots, the sparkles, the window
 into the chrysalis, the water drops on the new wings.
 Safe: the copy-me actions are pretend munching, a wriggle in place, curling up small and staying still, opening the arms slowly and flapping
 them; nobody touches, catches or holds a caterpillar or a butterfly, nothing is eaten.
 IMPROVE Dec 10-12 kept: board props start big (about 60% of the board view's height); words on round props in a free quarter, never top-left at
 fy .12 (the mark); long words at fx .27 or more when cam2 is under .92; 9:16 question props low and clear of the thinking dots; a tall 9:16
 prop's top below about 280 world units, its bottom above about 930.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep13 as A13     # registers gtrack
import art_gc_ep21 as A       # the butterfly props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: USDA Forest Service (Monarch Butterfly Biology), Butterfly Conservation (Life Cycle of Butterflies and Moths), "
       "American Museum of Natural History (Butterfly Metamorphosis), Florida Museum of Natural History (Butterfly Life Cycle), "
       "U.S. Fish and Wildlife Service (Spreading Milkweed, Not Myths), Michigan State University (Eastern Monarch Butterfly), "
       "Missouri Department of Conservation (Nature's Exclamation Points), National Wildlife Federation (Monarchs).")
EP = {"id": "gc_ep21", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Does a Caterpillar Become a Butterfly? Gizmo Explains", "thumb_text": "CHANGE!", "series": "Gizmo Explains",
      "description": ("How does a caterpillar become a butterfly? Gizmo the robot follows one little caterpillar from a tiny egg to a butterfly. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that a butterfly's life has four stages: egg, caterpillar, chrysalis and butterfly; that a butterfly lays a tiny egg "
                      "on a leaf, and monarchs lay theirs only on milkweed; that a tiny caterpillar hatches and often eats its eggshell first; that a "
                      "caterpillar's job is to eat and grow; that it sheds its skin as it grows, most caterpillars five times; that it hangs upside down "
                      "and becomes a chrysalis, which does not move or eat; that inside, its body changes into a butterfly; that a new butterfly's wings "
                      "are damp and wrinkled until they dry; that butterflies drink nectar from flowers with a long tube, like a straw; and that the "
                      "butterfly lays eggs and it all starts again. This big change is called metamorphosis.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how does a caterpillar become a butterfly", "butterfly life cycle for kids", "caterpillar for kids", "chrysalis for kids",
               "metamorphosis for kids", "monarch butterfly for kids", "butterflies for kids", "science for kids", "Gizmo Explains",
               "Gizmo the robot", "kindergarten science", "life cycle for kids"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gtrack": [("gizmo", "gizmo", 430, 930, .6)],
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def FLAP(at, sel, n=3, what="the butterfly flaps its wings"):
    return [("to", at, sel + "-wl", {"scaleX": .35, "svgOrigin": "0 0", "duration": .28, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what),
            ("to", at, sel + "-wr", {"scaleX": .35, "svgOrigin": "0 0", "duration": .28, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def CRUMPLED(sel):           # the new wings start small and crumpled
    return [("fromto", 0, sel + "-wl", {"scale": .4, "rotation": 14, "svgOrigin": "0 0"}, {"scale": .4, "rotation": 14, "svgOrigin": "0 0", "duration": .01}, ""),
            ("fromto", 0, sel + "-wr", {"scale": .4, "rotation": -14, "svgOrigin": "0 0"}, {"scale": .4, "rotation": -14, "svgOrigin": "0 0", "duration": .01}, "")]
def OPEN(at, sel, d=2.2, what="the wings open out flat"):
    return [("to", at, sel + "-wl", {"scale": 1, "rotation": 0, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, what),
            ("to", at, sel + "-wr", {"scale": 1, "rotation": 0, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, "")]
def FADE(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .4}, what)
def GROWC(at, sel, k=1.25, d=2.0, what="the caterpillar grows bigger"):
    return ("to", at, sel + "-cat", {"scale": k, "svgOrigin": "-330 -40", "duration": d, "ease": "power1.inOut"}, what)
def MUNCH(at, sel, n=3, what="the caterpillar munches"): return ("to", at, sel, {"rotation": 8, "transformOrigin": "50% 80%", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, what)
def SLIDE(at, sel, dx=140, what="the caterpillar wriggles forward"): return ("fromto", at, sel, {"x": 0}, {"x": dx, "duration": 1.4, "ease": "sine.inOut"}, what)
def WRIGGLE(at, sel, n=3, what="it wriggles"): return ("to", at, sel, {"scaleX": .9, "transformOrigin": "0% 100%", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_pair(q=False): return prop("pr", A.pair, 960, *((600, 1.0) if q else (570, .8)), p=(960, 640, .56) if q else (960, 600, .54))
def b_cyc(q=False): return prop("cy", A.cycle, 960, *((610, .72) if q else (545, .6)), p=(960, 660, .8) if q else (960, 600, .62))
def b_egg(q=False, zoom=1): return prop("le", lambda p: A.leafegg(p, 0 if q else zoom), 960, *((680, 1.5) if q else (665, .8)), p=(960, 700, 1.0) if q else (960, 680, .78))
def b_munch(q=False): return prop("mu", A.munch, 960, *((736, 1.3) if q else (580, .9)), p=(980, 700, 1.0) if q else (980, 640, .78))
def b_molt(skins=0, q=False): return prop("mo", lambda p: A.molt(p, skins), 960, *((815, 1.35) if q else (660, .9)), p=(960, 760, 1.0) if q else (960, 680, .78))
def b_hang(stage=0, q=False): return prop("hg", lambda p: A.hang(p, stage), *((1060, 833, 1.45) if q else (960, 575, .78)), p=(960, 860, 1.2) if q else (960, 700, .86))
def b_emerge(q=False): return prop("em", A.emerge, *((1040, 740, 1.15) if q else (960, 555, .72)), p=(960, 780, .9) if q else (960, 690, .76))
def b_sip(straight=0, q=False): return prop("sp", lambda p: A.sip(p, straight), 960, *((560, .8) if q else (470, .62)), p=(960, 600, .85) if q else (960, 560, .64))
def b_lay(q=False): return prop("ly", A.lay, 960, *((560, .95) if q else (545, .75)), p=(960, 630, .78) if q else (960, 610, .76))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: the caterpillar and the butterfly it will become)
    S("paper_gz", BOARD, "How does a caterpillar become a butterfly? Look! This caterpillar will change. Into what?", q=True, tag="hook: pair", pcam=PBOARD,
      props=[b_pair()], cam2=W(BOARD, .92), fx=[ON("w:caterpillar:2", "#{p}pr-g0", "a ring around the caterpillar"), PULSE("w:change.", "#{p}pr-arr", 2, 1.1),
                                              ON("w:what?", "#{p}pr-g1", "a ring around the butterfly"), *FLAP("w:what?", "#{p}pr-bf", 3)],
      words=[("w:Look!", "CHANGE?", .5, .14, .95, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Egg, caterpillar, chrysalis, butterfly! Let's find out how!", tag="hook: cycle", pcam=PBOARD, props=[b_cyc()], cam2=W(BOARD, .9),
      fx=[ON("w:Egg,", "#{p}cy-g0", ""), ON("w:caterpillar,", "#{p}cy-g1", ""), ON("w:chrysalis,", "#{p}cy-g2", ""), ON("w:butterfly!", "#{p}cy-g3", "")],
      words=[("w:find", "HOW?", .84, .2, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's watch a caterpillar change!", tag="hook: Gizmo", pcam=GP("glab"),
      fx=[WAVE("w:Hi!"), *IDEA("w:watch")], words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    S("glab", WIDE, "Welcome to my lab, bug explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "A butterfly's life has four stages. Let's look at each one!", tag="today", pcam=PBOARD, props=[b_cyc()], cam2=W(BOARD, .86),
      fx=[PULSE("w:four", "#{p}cy-s0", 1, 1.06), PULSE("w:four", "#{p}cy-s1", 1, 1.06), PULSE("w:stages.", "#{p}cy-s2", 1, 1.06), PULSE("w:stages.", "#{p}cy-s3", 1, 1.06)],
      words=[("w:four", "4 STAGES!", .76, .17, .75, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 1: the egg and the caterpillar
    S("paper_gz", BOARD, "First, a butterfly lays a tiny egg on a leaf. Look how small it is!", part=1, trans="iris", tag="egg", pcam=PBOARD,
      props=[b_egg()], cam2=W(BOARD, .9), fx=[ON("w:egg", "#{p}le-g0", "a ring around the tiny egg"), PULSE("w:small", "#{p}le-zoom", 1, 1.05)],
      words=[("w:tiny", "TINY!", .8, .25, 1.0, "sun", (.75, .3), .9)]),
    S("paper_gz", QBIG, "Where does a butterfly lay its egg? On a leaf, or on a rock?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_egg(q=True)], fx=[ON(0.5, "#{p}le-g0", ""), ("signs", "w:leaf,", ["LEAF", "ROCK"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "On a leaf! Later, the leaf will be food for the baby caterpillar.", part=1, tag="leaf answer", pcam=GP("gpark"),
      fx=[HOP("w:leaf!"), *DOWN("w:food", 1.2)], words=[("w:leaf!", "LEAF!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Monarch butterflies lay their eggs on just one kind of plant. It is called milkweed!", part=1, tag="milkweed", pcam=PBOARD,
      props=[b_egg(zoom=0)], cam2=W(BOARD, .9), fx=[ON("w:one", "#{p}le-g0", ""), PULSE("w:milkweed!", "#{p}le", 1, 1.03)],
      words=[("w:milkweed!", "MILKWEED!", .5, .16, .85, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "After about four days, out comes a tiny caterpillar! Many caterpillars eat their eggshell first.", part=1, tag="hatch", pcam=PBOARD,
      props=[b_egg(zoom=0)], cam2=W(BOARD, .88), fx=[FADE("w:out", "#{p}le-egg", "the egg opens"), ON("w:out", "#{p}le-shell", "the empty shell"),
                                                     ON("w:tiny", "#{p}le-baby", "a tiny caterpillar comes out"), ON("w:eggshell", "#{p}le-g0", ""), FADE("w:first.", "#{p}le-shell", "the shell is eaten")],
      words=[("w:days,", "4 DAYS!", .5, .16, .9, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What comes out of the egg? A caterpillar, or a fish?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_egg(q=True, zoom=0)], fx=[ON(0.3, "#{p}le-baby", ""), FADE(0.3, "#{p}le-egg"), ("signs", "w:caterpillar,", ["CATERPILLAR", "FISH"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "A caterpillar! A tiny caterpillar, ready to eat leaves.", part=1, tag="caterpillar answer", pcam=GP("gmeadow"),
      fx=[HOP("w:caterpillar!"), *WIDEARMS("w:eat", 1.2)], words=[("w:caterpillar!", "HELLO!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "A caterpillar has one big job. Eat and grow! Munch, munch, munch.", part=1, tag="munch", pcam=PBOARD, props=[b_munch()], cam2=W(BOARD, .9),
      fx=[MUNCH("w:Munch,:1", "#{p}mu-c-h", 4), FADE("w:Munch,:1", "#{p}mu-l0", "a piece of leaf is eaten"), FADE("w:munch,:1", "#{p}mu-l1", ""),
          FADE("w:munch.", "#{p}mu-l2", ""), GROWC("w:grow!", "#{p}mu")],
      words=[("w:job.", "EAT!", .5, .16, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What is a caterpillar's big job? To eat and grow, or to sleep all day?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_munch(q=True)], fx=[MUNCH(0.5, "#{p}mu-c-h", 3), ("signs", "w:eat", ["EAT", "SLEEP"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "To eat and grow! Monarch caterpillars eat only milkweed leaves. Yum!", part=1, tag="eat answer", pcam=GP("gtrack"),
      fx=[HOP("w:eat"), *UP("w:grow!", 1.2)], words=[("w:eat", "GROW!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (880, 600, 1550), "Let's try it. Pretend you are a hungry caterpillar. Munch, munch, munch!", part=1, q=True, tag="munch copy", pause=2.2, pcam=GPL("gbench"),
      fx=[*ARMS("w:Pretend", 60, -60, 1.2, "Gizmo pretends to munch"), HOP("w:Munch,"), HOP("w:munch!")],
      words=[("w:Munch,", "MUNCH!", .78, .62, .95, "sun", (.32, .37), .8)]),
    S("gbench", (880, 600, 1550), "Say it with me. Eat and grow! One more time. Eat and grow!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Eat:1"), HOP("w:grow!:1"), *IDEA("w:time."), HOP("w:grow!:2")], words=[("w:grow!:1", "EAT AND GROW!", .78, .62, .75, "sun", (.5, .3), .68)]),
    S("paper_gz", BOARD, "First a tiny egg, then a hungry caterpillar. But what happens when it gets too big? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD,
      props=[b_cyc()], fx=[ON("w:egg,", "#{p}cy-g0", ""), ON("w:caterpillar.", "#{p}cy-g1", ""), PULSE("w:big?", "#{p}cy-s1", 2, 1.08)],
      words=[("w:big?", "TOO BIG?", .84, .2, .85, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 2: the skin and the chrysalis
    S("paper_gz", BOARD, "It grows so much, its skin gets too tight! So it wriggles out of its old skin!", part=2, trans="iris", tag="tight", pcam=PBOARD,
      props=[b_molt()], cam2=W(BOARD, .9), fx=[WRIGGLE("w:tight.", "#{p}mo-cat", 3), ON("w:wriggles", "#{p}mo-skin", "the old skin is left behind"),
                                               SLIDE("w:wriggles", "#{p}mo-cat", 140), ON("w:skin!", "#{p}mo-g0", "a ring around the old skin")],
      words=[("w:tight.", "TOO TIGHT!", .5, .16, .85, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "What does a growing caterpillar do? Shed its old skin, or put on a coat?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_molt(1, q=True)], fx=[WRIGGLE(0.5, "#{p}mo-cat", 2), ("signs", "w:Shed", ["SKIN", "COAT"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "It sheds its old skin, and keeps on growing!", part=2, tag="skin answer", pcam=GP("gpark"),
      fx=[HOP("w:sheds"), *UP("w:growing!", 1.2)], words=[("w:sheds", "SHED!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Most caterpillars shed their skin five times. Let's count! One, two, three, four, five!", part=2, q=True, tag="count five", pcam=PBOARD,
      props=[b_molt(1)], cam2=W(BOARD, .9), fx=[ON("w:One,", "#{p}mo-n0", "one"), ON("w:two,", "#{p}mo-n1", "two"), ON("w:three,", "#{p}mo-n2", "three"),
                                                ON("w:four,", "#{p}mo-n3", "four"), ON("w:five!:1", "#{p}mo-n4", "five"), WRIGGLE("w:count!", "#{p}mo-cat", 2)],
      words=[("w:five:1", "5 TIMES!", .84, .45, .7, "sun", (.5, .3), .8)]),
    S("glab", (GX, 640, 1400), "Let's wriggle out of our skin, like a caterpillar. Wiggle, wiggle, wiggle!", part=2, q=True, tag="wriggle copy", pause=2.2, pcam=GP("glab"),
      fx=[CURL("w:wriggle", 1.0), HOP("w:Wiggle,"), HOP("w:wiggle!")], words=[("w:Wiggle,", "WIGGLE!", .78, .3, .95, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "When it is big enough, the caterpillar hangs upside down from a twig.", part=2, tag="hang", pcam=PBOARD, props=[b_hang(0)], cam2=W(BOARD, .9),
      fx=[ON("w:hangs", "#{p}hg-g0", "a ring around the hanging caterpillar"), WRIGGLE("w:upside", "#{p}hg-j", 2)],
      words=[("w:upside", "UPSIDE DOWN!", .7, .74, .65, "sun", (.5, .3), .72)]),
    S("paper_gz", BOARD, "Then it sheds its skin one last time. Now, it is a chrysalis!", part=2, tag="chrysalis", pcam=PBOARD, props=[b_hang(0)], cam2=W(BOARD, .88),
      fx=[WRIGGLE("w:sheds", "#{p}hg-j", 2), FADE("w:last", "#{p}hg-j", "the caterpillar's skin comes off"), ON("w:last", "#{p}hg-chr", "the green chrysalis"),
          ON("w:chrysalis!", "#{p}hg-g0", "")],
      words=[("w:chrysalis!", "CHRYSALIS!", .73, .74, .7, "sun", (.5, .3), .72)]),
    S("paper_gz", QBIG, "What is this called? A chrysalis, or a nest?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_hang(1, q=True)], fx=[PULSE(0.5, "#{p}hg-chr", 1, 1.04), ("signs", "w:chrysalis,", ["CHRYSALIS", "NEST"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "A chrysalis! It stays still. It does not move or eat.", part=2, tag="chrysalis answer", pcam=GP("gmeadow"),
      fx=[HOP("w:chrysalis!"), CURL("w:still.", 1.4)], words=[("w:still.", "STILL!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Inside, something amazing happens. Its body changes into a butterfly!", part=2, tag="inside", pcam=PBOARD, props=[b_hang(1)],
      cam2=W(BOARD, .9), fx=[ON("w:Inside,", "#{p}hg-win", "a window shows the inside"), ON("w:amazing", "#{p}hg-sp", "sparkles"), PULSE("w:butterfly!", "#{p}hg-win", 2, 1.06)],
      words=[("w:Inside,", "INSIDE!", .8, .74, .95, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What is growing inside the chrysalis? A butterfly, or a flower?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_hang(1, q=True)], fx=[ON(0.4, "#{p}hg-win", ""), ("signs", "w:butterfly,", ["BUTTERFLY", "FLOWER"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "A butterfly! Its wings and legs are taking shape.", part=2, tag="butterfly answer", pcam=GP("gtrack"),
      fx=[HOP("w:butterfly!"), *WIDEARMS("w:wings", 1.4)], words=[("w:wings", "WINGS!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (880, 600, 1550), "Let's be a chrysalis. Curl up small, and stay very still. One, two, three!", part=2, q=True, tag="still copy", pause=2.2, pcam=GPL("gbench"),
      fx=[CURL("w:Curl", 2.4), HOP("w:three!")], words=[("w:still.", "SO STILL!", .78, .62, .85, "sun", (.32, .37), .75)]),
    S("gbench", (880, 600, 1550), "Say it with me. Chrysalis! One more time. Chrysalis!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:Chrysalis!:1"), *IDEA("w:time."), HOP("w:Chrysalis!:2")], words=[("w:Chrysalis!:1", "CHRYSALIS!", .78, .62, .8, "sun", (.5, .3), .72)]),
    S("paper_gz", BOARD, "Now it is a chrysalis. What comes out? Let's see!", part=2, tag="part 2 recap", pcam=PBOARD,
      props=[b_cyc()], fx=[ON("w:chrysalis.", "#{p}cy-g2", ""), PULSE("w:out?", "#{p}cy-s3", 2, 1.08)],
      words=[("w:out?", "WHAT NEXT?", .76, .17, .75, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- PART 3: the butterfly
    S("paper_gz", BOARD, "Out comes a butterfly! At first, its wings look wet and wrinkled.", part=3, trans="iris", tag="out comes", pcam=PBOARD,
      props=[b_emerge()], cam2=W(BOARD, .9), fx=[*CRUMPLED("#{p}em-bf"), ON("w:wings", "#{p}em-g0", "a ring around the crumpled wings"), PULSE("w:wet", "#{p}em-d", 1, 1.1)],
      words=[("w:wrinkled.", "WRINKLED!", .22, .74, .8, "sun", (.5, .3), .75)]),
    S("paper_gz", BOARD, "The butterfly pumps its wings full, until they are dry and strong.", part=3, tag="pump", pcam=PBOARD, props=[b_emerge()], cam2=W(BOARD, .88),
      fx=[*CRUMPLED("#{p}em-bf"), *OPEN("w:pumps", "#{p}em-bf"), FADE("w:dry", "#{p}em-d", "the drops dry up")],
      words=[("w:dry", "DRY!", .22, .74, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Does a new butterfly fly right away? Or does it wait for its wings to dry?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_emerge(q=True)], fx=[*CRUMPLED("#{p}em-bf"), ("signs", "w:fly", ["FLY NOW", "WAIT"], 1, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "It waits! Its wings can take up to two hours to dry.", part=3, tag="wait answer", pcam=GP("gpark"),
      fx=[HOP("w:waits!"), *ARMS("w:two", 40, -40, 1.4, "Gizmo opens his arms")], words=[("w:waits!", "WAIT!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's stretch our wings. Open your arms, slowly. Now, flap, flap, flap!", part=3, q=True, tag="flap copy", pause=2.2, pcam=GP("glab"),
      fx=[*WIDEARMS("w:Open", 1.4), WAVE("w:flap,:1", 3), HOP("w:flap!")], words=[("w:flap,:1", "FLAP!", .78, .3, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Now the butterfly is hungry. It drinks sweet nectar from flowers.", part=3, tag="nectar", pcam=PBOARD, props=[b_sip(0)], cam2=W(BOARD, .9),
      fx=[*FLAP("w:hungry.", "#{p}sp-bf", 2), PULSE("w:nectar", "#{p}sp-nec", 2, 1.2)], words=[("w:nectar", "NECTAR!", .8, .25, .9, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "It drinks with a long tube, like a straw! Then, it curls the tube back up.", part=3, tag="straw", pcam=PBOARD, props=[b_sip(0)], cam2=W(BOARD, .88),
      fx=[FADE("w:long", "#{p}sp-coil"), ON("w:long", "#{p}sp-tube", "the tube uncurls into the flower"), ON("w:straw!", "#{p}sp-g0", "a ring around the tube"),
          FADE("w:curls", "#{p}sp-tube"), ON("w:curls", "#{p}sp-coil", "the tube curls up again"), FADE("w:curls", "#{p}sp-g0")],
      words=[("w:straw!", "LIKE A STRAW!", .27, .3, .65, "sun", (.5, .3), .7)]),
    S("paper_gz", QBIG, "How does a butterfly drink? With a long tube, or with a cup?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_sip(1, q=True)], fx=[PULSE(0.5, "#{p}sp-nec", 2, 1.2), ("signs", "w:tube,", ["TUBE", "CUP"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "With a long tube, like a straw! Sip, sip!", part=3, tag="tube answer", pcam=GP("gmeadow"),
      fx=[HOP("w:tube,"), HOP("w:Sip,")], words=[("w:Sip,", "SIP, SIP!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Then the butterfly lays tiny eggs on a leaf, and it all starts again!", part=3, tag="lay", pcam=PBOARD, props=[b_lay()], cam2=W(BOARD, .9),
      fx=[ON("w:lays", "#{p}ly-e0", "an egg"), ON("w:tiny", "#{p}ly-e1", "an egg"), ON("w:eggs", "#{p}ly-e2", "an egg"), ON("w:starts", "#{p}ly-arr", "the loop arrow"),
          *FLAP("w:again!", "#{p}ly-bf", 2)],
      words=[("w:again!", "AGAIN!", .2, .25, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "This big change is called metamorphosis. Egg, caterpillar, chrysalis, butterfly!", part=3, tag="metamorphosis", pcam=PBOARD, props=[b_cyc()], cam2=W(BOARD, .9),
      fx=[ON("w:Egg,", "#{p}cy-g0", ""), ON("w:caterpillar,", "#{p}cy-g1", ""), ON("w:chrysalis,", "#{p}cy-g2", ""), ON("w:butterfly!", "#{p}cy-g3", "")],
      words=[("w:metamorphosis.", "BIG CHANGE!", .74, .17, .7, "sun", (.5, .3), .75)]),
    S("paper_gz", QBIG, "What comes after the chrysalis? A butterfly, or an egg?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_cyc(q=True)], fx=[ON(0.4, "#{p}cy-g2", ""), ("signs", "w:butterfly,", ["BUTTERFLY", "EGG"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "A butterfly! And then, eggs again.", part=3, tag="after answer", pcam=GP("gtrack"),
      fx=[HOP("w:butterfly!"), *IDEA("w:again.")], words=[("w:butterfly!", "YES!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("gbench", (880, 600, 1550), "Say it with me. Metamorphosis! One more time. Metamorphosis!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"),
      fx=[HOP("w:Metamorphosis!:1"), *IDEA("w:time."), HOP("w:Metamorphosis!:2")], words=[("w:Metamorphosis!:1", "BIG CHANGE!", .78, .62, .8, "sun", (.5, .3), .72)]),
    S("paper_gz", BOARD, "That is how a caterpillar becomes a butterfly!", part=3, tag="part 3 recap",
      pcam=PBOARD, props=[b_pair()], fx=[ON("w:That", "#{p}pr-g0", ""), PULSE("w:That", "#{p}pr-arr", 2, 1.1), ON("w:becomes", "#{p}pr-g1", ""), *FLAP("w:becomes", "#{p}pr-bf", 3)],
      words=[("w:That", "THAT'S HOW!", .5, .14, .8, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .74, .5, 1.0, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "Where does a butterfly lay its eggs? On a leaf, or in a shoe?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_egg(q=True)], fx=[ON(0.4, "#{p}le-g0", ""), ("signs", "w:leaf,", ["LEAF", "SHOE"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "On a leaf! The baby caterpillar eats leaves.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_munch()], cam2=W(BOARD, .9),
      fx=[MUNCH("w:eats", "#{p}mu-c-h", 3), FADE("w:eats", "#{p}mu-l0"), FADE("w:leaves.", "#{p}mu-l1")], words=[("w:leaf!", "YES!", .5, .16, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does a caterpillar turn into? A chrysalis, or a cloud?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_hang(1, q=True)], fx=[PULSE(0.4, "#{p}hg-chr", 1, 1.04), ("signs", "w:chrysalis,", ["CHRYSALIS", "CLOUD"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "A chrysalis! And inside, it changes.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_hang(1)], cam2=W(BOARD, .9),
      fx=[ON("w:inside,", "#{p}hg-win", ""), ON("w:changes.", "#{p}hg-sp", "")], words=[("w:chrysalis!", "YES!", .8, .74, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does a new butterfly do before it flies? Dry its wings, or take a bath?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_emerge(q=True)], fx=[*CRUMPLED("#{p}em-bf"), ("signs", "w:Dry", ["DRY", "BATH"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "It dries its wings! Then, off it flies.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_emerge()], cam2=W(BOARD, .9),
      fx=[*CRUMPLED("#{p}em-bf"), *OPEN("w:dries", "#{p}em-bf", 1.6), FADE("w:wings!", "#{p}em-d"), *FLAP("w:flies.", "#{p}em-bf", 2)],
      words=[("w:dries", "YES!", .22, .74, 1.1, "sun", (.5, .3), .9)]),
    S("gmeadow", GCAM("gmeadow", 1300), "Egg, caterpillar, chrysalis, butterfly. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gmeadow"),
      fx=[WAVE("w:Thanks", 5), HOP("w:me!")], words=[("w:Thanks", "BYE-BYE!", .72, .22, 1.0, "pill", (.5, .34), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep21_short1", "title": "Where Do Caterpillars Come From? Gizmo Explains", "band": ("WHERE DO THEY", "COME FROM?"), "thumb_text": "TINY EGG!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Where do caterpillars come from? Let's find out!", part=1, q=True, tag="hook: where from", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_pair()], fx=[ON(0.3, "#{p}pr-g0", ""), PULSE(1.0, "#{p}pr-cat", 2, 1.05)],
                       words=[(0.4, "?", .8, .2, 1.8, "sun", (.75, .3), 1.2)])]},
    {"id": "gc_ep21_short2", "title": "What Is a Chrysalis? Gizmo Explains", "band": ("WHAT IS A", "CHRYSALIS?"), "thumb_text": "INSIDE!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "What is a chrysalis? Let's find out!", part=2, q=True, tag="hook: chrysalis", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_hang(1)], fx=[ON(0.3, "#{p}hg-g0", ""), PULSE(0.8, "#{p}hg-chr", 2, 1.04)],
                       words=[(0.4, "?", .8, .25, 1.8, "sun", (.8, .32), 1.2)])]},
    {"id": "gc_ep21_short3", "title": "What Does a New Butterfly Do? Gizmo Explains", "band": ("WHAT DOES A NEW", "BUTTERFLY?"), "thumb_text": "WINGS!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "What does a new butterfly do? Let's find out!", part=3, q=True, tag="hook: new butterfly", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_emerge()], fx=[*CRUMPLED("#{p}em-bf"), *OPEN(0.6, "#{p}em-bf", 2.0)],
                       words=[(0.4, "?", .2, .25, 1.8, "sun", (.8, .3), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep21": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(A.pair, 860, 520, .7)],
                "words": [("CHANGE!", 960, 170, 190, "sun")]},
    "gc_ep21_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.leafegg(p, 1), 1000, 760, .78)],
                       "words": [("TINY EGG!", 540, 1680, 200, "sun")]},
    "gc_ep21_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.hang(p, 1).replace(f'id="{p}-win" opacity="0"', f'id="{p}-win" opacity="1"'), 960, 600, .95)],
                       "words": [("INSIDE!", 540, 1680, 230, "sun")]},
    "gc_ep21_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(A.emerge, 960, 560, .78)],
                       "words": [("WINGS!", 540, 1680, 230, "sun")]},
}
