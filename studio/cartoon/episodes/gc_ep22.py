"""gc_ep22: "How Do Fish Breathe Underwater?" - Gizmo Explains cartoon explainer (daily run, Dec 14 2026, session_014CFVfXUjKPE9tkEw62S4Sj).
Gizmo hosts in his lab, at his bench, in the park, at the park pond (new place) and in the meadow. Three parts, each cut whole into one Short:
1. water in, water out: every fish needs oxygen; oxygen from the air is mixed into the water, too small to see; there is less of it in water
than in air; the fish takes water in through its mouth, the water flows over its gills, right behind its head, and goes out through a flap on
each side of its head; 2. the gills: thin and red, full of blood; as the water flows past, oxygen goes from the water into the blood, and
carbon dioxide goes out into the water; the blood carries the oxygen through the fish's body; lots of tiny folds; a bony flap covers and keeps
the gills safe, it opens and closes; 3. other ways: most sharks have five gill slits, some up to seven; some sharks swim with their mouths open
so water flows over their gills, others like nurse sharks can rest and pump water; a dolphin is a mammal, not a fish: no gills, it breathes
air with its lungs through a blowhole on top of its head and comes up to the surface; the tarpon has gills and can also gulp air at the top.

FACTS, read at the source on Dec 14 2026 (nine pages read in this session by the page reader; quotes copied from the page text):
 [AM] American Museum of Natural History, "Life in Water: Vertebrates - Breathing" (amnh.org/learn-teach/resources-for-learning/hall-of-ocean-life/water-vertebrates-breathing):
   "Like humans, fish need oxygen to survive"   "oxygen from the air that is dissolved in the water"   "Gills contain many filaments, each with
   thousands of tiny folds called lamellae"   "Dissolved oxygen in seawater passes through thin membranes in the lamellae and enters the fish's blood"
   "and carbon dioxide is eliminated"   "Whales and other ocean mammals lack gills."   "they come to the surface to breathe oxygen-rich air with their lungs"
   "The tarpon supplements its gill-breathing by using its gas bladder like a lung."   "...periodically to gulp in air."
 [NP] National Park Service, "Blue in the Face: Breathing Underwater": "Water doesn't have very much oxygen available."   "Water flows in through a
   fish's mouth and out over its gills."   "Their gills are formed from paper-thin tissues that are full of blood."   "built-in water pump in a fish's head"
   "These are the fish that need to swim to breathe, because the forward movement is what pushes water through their gills."
 [IA] Iowa DNR, "How do fish breathe?": "Humans and fish both require oxygen to survive."   "Fish take water into their mouth, passing the gills just
   behind its head on each side."   "Dissolved oxygen is absorbed from—and carbon dioxide released to—the water"
 [OC] Ocean Conservancy, "How Do Gills Work?": "Like us, fish also need to take in oxygen and expel carbon dioxide"   "But instead of lungs, they use gills."
   "All bony fish also have a bony plate called an operculum, which opens and closes to protect the gills."
 [CK] The Conversation, "Curious kids: how do gills work?": "there is less oxygen available in water than air"   "Water goes in the mouth, across the
   gills and out through the opercula"   "letting oxygen pass across the thin walls and into the blood."
 [UC] UCSD Earthguide, "Close-up on Gills": "leaving one opening at the flap on each side of the fish's head"   "the attached gill filaments (red fringe)"
   "Although sharks can have more gill slits, most sharks have five."
 [SK] Sharks4Kids, "Gills & Respiration": "Sharks have between 5 and 7 gill slits"   "sharks swim forward with their mouth open" (ram ventilation:
   "White sharks, mako sharks and whale sharks")   "This allows the shark to breathe while at rest." (buccal pumping: "Nurse sharks, whitetip reef sharks")
 [NO] NOAA Ocean Service, "Are dolphins fish?": "dolphins are mammals, not fish."   "Unlike fish, who breathe through gills, dolphins breathe air using lungs."
   "Dolphins must make frequent trips to the surface of the water to catch a breath."   "The blowhole on top of a dolphin's head acts as a" nose
 [WO] Wonderopolis, "How do fish breathe underwater?": "Gills are feathery organs full of blood vessels."   "dissolved oxygen moves into the blood and
   travels to the fish's cells."
 Not said: how many gills a fish has (no page gives a count), lungfish or betta fish (not on the pages read), where the water's oxygen comes from
 besides the air (waves, water plants: not on the pages read), anything about a fish out of water. "Red, because they are full of blood" puts
 together NP ("full of blood") and UC ("red fringe"). Pictures that are ours, not facts: the faces, the cyan oxygen dots and grey carbon dioxide
 dots (too small to see in life), the counting dots, the arrows.
 Safe: the copy-me actions are a pretend fish mouth (open, close), hands by the cheeks opening and closing like gill flaps, a big slow breath of
 air in and out; nobody goes into water, holds their breath under water, touches or catches a fish.
 IMPROVE Dec 10-14 kept: board props start big; question props about 650 world units tall, centred near world y 645, top below about 290; words
 never top-left at fy .12 (the mark); long words at fx .27 or more when cam2 is under .92; 9:16 words at .3 and a prop's top below about 380;
 bench words longer than 8 letters at (.5, .3); a counting line's repeated words numbered.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep22 as A       # gpond and the fish props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: American Museum of Natural History (Life in Water: Vertebrates - Breathing), U.S. National Park Service "
       "(Blue in the Face: Breathing Underwater), Iowa Department of Natural Resources (How Do Fish Breathe?), Ocean Conservancy (How Do Gills Work?), "
       "The Conversation (Curious Kids: How Do Gills Work?), UC San Diego Earthguide (Close-up on Gills), Sharks4Kids (Gills and Respiration), "
       "NOAA Ocean Service (Are Dolphins Fish?), Wonderopolis (How Do Fish Breathe Underwater?).")
EP = {"id": "gc_ep22", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Fish Breathe Underwater? Gizmo Explains", "thumb_text": "GILLS!", "series": "Gizmo Explains",
      "description": ("How do fish breathe underwater? Gizmo the robot finds out how a fish takes oxygen from the water. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that every fish needs oxygen, just like people; that oxygen from the air is mixed into the water, but there is "
                      "less of it in water than in air; that a fish takes water in through its mouth, the water flows over its gills, and goes out "
                      "through a flap on each side of its head; that gills are thin, red and feathery; that oxygen goes from "
                      "the water into the fish's body through its gills, and carbon dioxide goes out into the water; that a bony flap opens and closes and keeps the "
                      "gills safe; that most sharks have five gill slits, and some sharks swim with their mouths open to breathe while nurse sharks "
                      "can breathe while they rest; that a dolphin is a mammal, not a fish, and breathes air with its lungs through a blowhole; and "
                      "that the tarpon can also gulp air at the top of the water.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do fish breathe underwater", "how do fish breathe", "fish gills for kids", "how do gills work", "fish for kids",
               "sharks for kids", "dolphins for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science",
               "ocean animals for kids"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gpond": [("gizmo", "gizmo", 520, 930, .6)],
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)
PONDCAM = (900, 760, 1500)          # the pond: Gizmo on the bank at the left, the water and its fish at the right
PPOND = (760, 800, 1500)            # 9:16: Gizmo and the near edge of the water


# ------------------------------------------------------------------ moves
def GULP(at, sel, n=3, what="the fish opens and closes its mouth"):
    return ("to", at, sel + "-m", {"scaleY": .25, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def FLAPGC(at, sel, n=3, what="the gill flap opens and closes"):
    return ("to", at, sel + "-gc", {"rotation": -16, "svgOrigin": "-120 -100", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def SWIM(at, sel, dx=-60, what="it swims forward"): return ("fromto", at, sel, {"x": 0}, {"x": dx, "duration": 2.0, "ease": "sine.inOut"}, what)
def RISE(at, sel, dy=-70, what="the dolphin comes up"): return ("fromto", at, sel, {"y": 60}, {"y": dy, "duration": 1.6, "ease": "power1.out"}, what)
def FADE(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .4}, what)


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_fish(q=False, arrows=0, gills=False):
    return prop("bf", lambda p: A.bigfish(p, arrows, gills), 960, *((650, .9) if q else (560, .82)), p=(960, 700, .74) if q else (960, 620, .64))
def b_tank(o2=0, q=False): return prop("tk", lambda p: A.tank(p, o2), 960, *((650, .92) if q else (570, .85)), p=(960, 700, .98) if q else (960, 610, .76))
def b_cmp(q=False): return prop("cm", A.compare, 960, *((650, .95) if q else (570, .82)), p=(960, 700, .76) if q else (960, 620, .66))
def b_zoom(q=False): return prop("gz", A.gillzoom, *((930, 650, .95) if q else (900, 580, .8)), p=(990, 700, .76) if q else (1000, 630, .8))
def b_shark(rest=False, q=False):
    return prop("sk", lambda p: A.shark(p, rest), 960, *((650, .88) if q else (560, .85)), p=(960, 700, .68) if q else (960, 620, .6))
def b_dol(q=False): return prop("dl", A.dolphin, 960, *((650, .9) if q else (560, .85)), p=(960, 700, .74) if q else (960, 620, .64))
def b_tar(q=False): return prop("tp", A.tarpon, 960, *((650, .9) if q else (560, .85)), p=(960, 700, .74) if q else (960, 620, .64))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: a fish under the water, its gill flap moving)
    S("paper_gz", BOARD, "How do fish breathe underwater? Look! This fish stays under the water all day long.", q=True, tag="hook: fish", pcam=PBOARD,
      props=[b_fish()], cam2=W(BOARD, .92), fx=[GULP(0.2, "#{p}bf-f", 4), FLAPGC(0.2, "#{p}bf-f", 4), SWIM("w:stays", "#{p}bf-f", -50, "the fish swims slowly")],
      words=[("w:Look!", "UNDERWATER?", .5, .14, .8, "sun", (.5, .32), .75)]),
    S("paper_gz", BOARD, "The secret is right here, behind its head! Let's find out!", tag="hook: secret", pcam=PBOARD, props=[b_fish()], cam2=W(BOARD, .9),
      fx=[ON("w:secret", "#{p}bf-g0", "a ring around the gills, behind the head"), FLAPGC("w:here,", "#{p}bf-f", 3), GULP("w:find", "#{p}bf-f", 2)],
      words=[("w:secret", "SECRET!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out how fish breathe!", tag="hook: Gizmo", pcam=GP("glab"),
      fx=[WAVE("w:Hi!"), *IDEA("w:breathe!")], words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    S("glab", WIDE, "Welcome to my lab, ocean explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "You breathe air with your lungs. Fish do it a different way. With gills!", tag="today", pcam=PBOARD, props=[b_cmp()], cam2=W(BOARD, .86),
      fx=[ON("w:lungs.", "#{p}cm-g0", "a ring around the lungs"), ON("w:lungs.", "#{p}cm-la", "air goes into the lungs"),
          ON("w:gills!", "#{p}cm-g1", "a ring around the gills"), ON("w:gills!", "#{p}cm-wa", "water goes over the gills")],
      words=[("w:gills!", "GILLS!", .76, .17, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: water in, water out
    S("paper_gz", BOARD, "Every fish needs oxygen to live, just like you and me.", part=1, trans="iris", tag="oxygen", pcam=PBOARD,
      props=[b_tank()], cam2=W(BOARD, .9), fx=[SWIM("w:fish", "#{p}tk-f", -80, "the fish swims across the tank"), PULSE("w:oxygen", "#{p}tk-a", 1, 1.08)],
      words=[("w:oxygen", "OXYGEN!", .78, .2, .9, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "But where is it? Oxygen from the air is mixed into the water. It is much too tiny to see!", part=1, tag="in the water", pcam=PBOARD,
      props=[b_tank()], cam2=W(BOARD, .88), fx=[ON("w:mixed", "#{p}tk-o", "tiny oxygen dots in the water"), ON("w:tiny", "#{p}tk-g0", "a ring around some dots")],
      words=[("w:water.", "IN THE WATER!", .5, .14, .7, "sun", (.5, .3), .7)]),
    S("paper_gz", QBIG, "Is there oxygen in water? Yes, or no?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_tank(1, q=True)], fx=[PULSE(0.4, "#{p}tk-o", 1, 1.04), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Yes! There is oxygen in water. But water has much less of it than the air.", part=1, tag="yes answer", pcam=GP("gpark"),
      fx=[HOP("w:Yes!"), *DOWN("w:less", 1.2)], words=[("w:Yes!", "YES!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "So how does a fish get it? First, it takes water in, through its mouth. Gulp!", part=1, tag="in the mouth", pcam=PBOARD,
      props=[b_fish()], cam2=W(BOARD, .9), fx=[ON("w:water", "#{p}bf-in", "water goes into the mouth"), ON("w:mouth.", "#{p}bf-g1", "a ring around the mouth"),
                                               GULP("w:Gulp!", "#{p}bf-f", 2)],
      words=[("w:Gulp!", "GULP!", .5, .14, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "The water flows over its gills, right behind its head.", part=1, tag="over the gills", pcam=PBOARD,
      props=[b_fish(arrows=0)], cam2=W(BOARD, .88), fx=[ON(0, "#{p}bf-in", ""), ON("w:flows", "#{p}bf-ov", "the water flows over the gills"),
                                                        ON("w:gills,", "#{p}bf-g0", "a ring around the gills")],
      words=[("w:gills,", "GILLS!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Then the water goes out, through a flap on each side of its head.", part=1, tag="out the flap", pcam=PBOARD,
      props=[b_fish(arrows=0)], cam2=W(BOARD, .9), fx=[ON(0, "#{p}bf-in", ""), ON(0, "#{p}bf-ov", ""), ON("w:out,", "#{p}bf-out", "the water goes out under the flap"),
                                                       FLAPGC("w:flap", "#{p}bf-f", 3)],
      words=[("w:out,", "OUT!", .78, .2, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where does the water go in? Through the mouth, or through the tail?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_fish(q=True)], fx=[GULP(0.4, "#{p}bf-f", 3), ("signs", "w:mouth,", ["MOUTH", "TAIL"], 0, "wait:2.0")]),
    S("gpond", PONDCAM, "Through the mouth! The fish in this pond do it all day long.", part=1, tag="mouth answer", pcam=GP("gpond"),
      fx=[HOP("w:mouth!"), *ARMS("w:pond", 30, -70, 1.4, "Gizmo points to the pond")], words=[("w:mouth!", "MOUTH!", .76, .2, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "And where does the water go out? By the gills, or by the eyes?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_fish(q=True, arrows=1)], fx=[FLAPGC(0.4, "#{p}bf-f", 3), ("signs", "w:gills,", ["EYES", "GILLS"], 1, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "By the gills! Out through the gill flaps.", part=1, tag="gills answer", pcam=GP("gmeadow"),
      fx=[HOP("w:gills!"), *WIDEARMS("w:flaps.", 1.2)], words=[("w:gills!", "GILLS!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (880, 600, 1550), "Let's try it. Pretend you are a fish. Open your mouth, and close it. Open, and close!", part=1, q=True, tag="fish mouth copy", pause=2.2, pcam=GPL("gbench"),
      fx=[*ARMS("w:Pretend", 60, -60, 1.2, "Gizmo pretends to be a fish"), HOP("w:Open,"), HOP("w:close!")],
      words=[("w:Open,", "OPEN, CLOSE!", .78, .62, .7, "sun", (.5, .3), .7)]),
    S("gbench", (880, 600, 1550), "Say it with me. In the mouth, out the gills! One more time. In the mouth, out the gills!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:mouth,:1"), HOP("w:gills!:1"), *IDEA("w:time."), HOP("w:gills!:2")], words=[("w:gills!:1", "IN AND OUT!", .78, .62, .75, "sun", (.5, .3), .7)]),
    S("paper_gz", BOARD, "Water in, water out. But what do the gills do with the water? Let's look closer!", part=1, tag="part 1 recap", pcam=PBOARD,
      props=[b_fish(arrows=1)], fx=[PULSE("w:in,", "#{p}bf-in", 1, 1.08), PULSE("w:out.", "#{p}bf-out", 1, 1.08), ON("w:gills", "#{p}bf-g0", "")],
      words=[("w:closer!", "LOOK CLOSER!", .5, .14, .7, "sun", (.5, .3), .7)]),
    # ---------------------------------------------------------------- PART 2: the gills
    S("paper_gz", BOARD, "Let's look under the flap. These are the gills! They look like soft, red feathers.", part=2, trans="iris", tag="the gills", pcam=PBOARD,
      props=[b_zoom()], cam2=W(BOARD, .9), fx=[ON("w:gills!", "#{p}gz-g0", "a ring around the close-up of the gills")],
      words=[("w:feathers.", "FEATHERS?", .25, .3, .65, "sun", (.5, .3), .75)]),
    S("paper_gz", BOARD, "Gills are red, because they are full of blood. And they are very thin.", part=2, tag="red and thin", pcam=PBOARD,
      props=[b_zoom()], cam2=W(BOARD, .88), fx=[PULSE("w:red,", "#{p}gz-ob", 0, 1.0), ON("w:blood.", "#{p}gz-g0", "")],
      words=[("w:red,", "RED!", .25, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What color are the gills? Red, or blue?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_zoom(q=True)], fx=[ON(0.4, "#{p}gz-g0", ""), ("signs", "w:Red,", ["RED", "BLUE"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Red! Like the blood inside them.", part=2, tag="red answer", pcam=GP("gpark"),
      fx=[HOP("w:Red!"), *UP("w:blood", 1.2)], words=[("w:Red!", "RED!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "As the water flows past, the oxygen goes from the water into the fish's blood!", part=2, tag="into the blood", pcam=PBOARD,
      props=[b_zoom()], cam2=W(BOARD, .9), fx=[ON("w:flows", "#{p}gz-arr", "the water flows past the gills"), FADE("w:goes", "#{p}gz-o", "the oxygen dots leave the water"),
                                               ON("w:goes", "#{p}gz-ob", "the oxygen dots go into the red gills")],
      words=[("w:blood!", "BLOOD!", .25, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "And something the fish does not need goes out, into the water. It is called carbon dioxide.", part=2, tag="carbon dioxide", pcam=PBOARD,
      props=[b_zoom()], cam2=W(BOARD, .88), fx=[ON(0, "#{p}gz-arr", ""), FADE(0, "#{p}gz-o"), ON(0, "#{p}gz-ob", ""), ON("w:out,", "#{p}gz-co", "grey dots go out into the water")],
      words=[("w:out,", "OUT!", .88, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where does the oxygen go? Into the fish's blood, or up into the air?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_zoom(q=True)], fx=[ON(0.3, "#{p}gz-arr", ""), ("signs", "w:blood,", ["BLOOD", "AIR"], 0, "wait:2.0")]),
    S("gpond", PONDCAM, "Into the blood! The blood carries it through the fish's body.", part=2, tag="blood answer", pcam=GP("gpond"),
      fx=[HOP("w:blood!:1"), *WIDEARMS("w:carries", 1.4)], words=[("w:blood!:1", "BLOOD!", .76, .2, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "Each gill has lots of tiny folds, so lots of water can touch them.", part=2, tag="tiny folds", pcam=PBOARD,
      props=[b_zoom()], cam2=W(BOARD, .9), fx=[PULSE("w:folds.", "#{p}gz-g0", 2, 1.04), ON("w:water", "#{p}gz-arr", "")],
      words=[("w:folds.", "FOLDS!", .25, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "A hard, bony flap covers the gills. It opens and closes, like a little door.", part=2, tag="the flap", pcam=PBOARD,
      props=[b_fish(gills=True)], cam2=W(BOARD, .88), fx=[ON("w:flap", "#{p}bf-g0", "a ring around the gill flap"), FLAPGC("w:opens", "#{p}bf-f", 3)],
      words=[("w:door.", "A DOOR!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What covers the gills? A little hat, or a bony flap?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_fish(q=True, gills=True)], fx=[FLAPGC(0.4, "#{p}bf-f", 3), ("signs", "w:flap?", ["HAT", "FLAP"], 1, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "A bony flap! It keeps the soft gills safe.", part=2, tag="flap answer", pcam=GP("gmeadow"),
      fx=[HOP("w:flap!"), CURL("w:safe.", 1.2)], words=[("w:safe.", "SAFE!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's make gill flaps! Put your hands by your cheeks. Open, close! Open, close!", part=2, q=True, tag="flap copy", pause=2.2, pcam=GP("glab"),
      fx=[*ARMS("w:hands", 70, -70, 1.4, "Gizmo puts his hands up by his face"), HOP("w:Open,:1"), HOP("w:Open,:2")],
      words=[("w:Open,:1", "FLAP, FLAP!", .78, .3, .85, "sun", (.5, .36), .75)]),
    S("gbench", (880, 600, 1550), "Say it with me. Gills! One more time. Gills!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:Gills!:1"), *IDEA("w:time."), HOP("w:Gills!:2")], words=[("w:Gills!:1", "GILLS!", .78, .62, 1.0, "sun", (.32, .37), .85)]),
    S("paper_gz", BOARD, "Gills take oxygen from the water. But do all sea animals breathe like this? Let's see!", part=2, tag="part 2 recap", pcam=PBOARD,
      props=[b_zoom()], fx=[ON("w:oxygen", "#{p}gz-ob", ""), FADE("w:oxygen", "#{p}gz-o"), PULSE("w:all", "#{p}gz-g0", 2, 1.04)],
      words=[("w:all", "ALL?", .25, .3, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: sharks, dolphins and a fish that gulps air
    S("paper_gz", BOARD, "Sharks are fish, and they have gills too! Look at the slits on the side of its head.", part=3, trans="iris", tag="shark", pcam=PBOARD,
      props=[b_shark()], cam2=W(BOARD, .9), fx=[SWIM("w:Sharks", "#{p}sk-sh", -50, "the shark swims"), ON("w:slits", "#{p}sk-g0", "a ring around the gill slits")],
      words=[("w:slits", "SLITS!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Most sharks have five gill slits. Let's count! One, two, three, four, five!", part=3, q=True, tag="count five", pcam=PBOARD,
      props=[b_shark()], cam2=W(BOARD, .9), fx=[ON("w:One,", "#{p}sk-n0", "one"), ON("w:two,", "#{p}sk-n1", "two"), ON("w:three,", "#{p}sk-n2", "three"),
                                                ON("w:four,", "#{p}sk-n3", "four"), ON("w:five!:2", "#{p}sk-n4", "five")],
      words=[("w:five:1", "5 SLITS!", .8, .8, .8, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "How many gill slits do most sharks have? Two, or five?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_shark(q=True)], fx=[PULSE(0.4, "#{p}sk-g0", 0, 1.0), ON(0.4, "#{p}sk-g0", ""), ("signs", "w:five?", ["TWO", "FIVE"], 1, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Five! And some sharks have even more, up to seven.", part=3, tag="five answer", pcam=GP("gpark"),
      fx=[HOP("w:Five!"), *UP("w:seven.", 1.2)], words=[("w:Five!", "FIVE!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Some sharks swim with their mouths open, so the water flows over their gills.", part=3, tag="ram", pcam=PBOARD,
      props=[b_shark()], cam2=W(BOARD, .88), fx=[SWIM("w:swim", "#{p}sk-sh", -70), ON("w:open,", "#{p}sk-in", "water flows into the open mouth"), ON("w:flows", "#{p}sk-out", "water goes out of the slits")],
      words=[("w:swim", "SWIM!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Other sharks, like nurse sharks, can rest on the sand and still pump water over their gills.", part=3, tag="nurse shark", pcam=PBOARD,
      props=[b_shark(rest=True)], cam2=W(BOARD, .9), fx=[ON("w:pump", "#{p}sk-in", "water goes into the resting shark's mouth"), ON("w:gills.", "#{p}sk-out", "")],
      words=[("w:rest", "REST!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Now look at this dolphin. Is it a fish? No! A dolphin is a mammal, just like you.", part=3, tag="dolphin", pcam=PBOARD,
      props=[b_dol()], cam2=W(BOARD, .9), fx=[RISE("w:look", "#{p}dl-d", -40)],
      words=[("w:mammal,", "A MAMMAL!", .75, .2, .8, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "It has no gills. It swims up to the top, and breathes air through a blowhole.", part=3, tag="blowhole", pcam=PBOARD,
      props=[b_dol()], cam2=W(BOARD, .88), fx=[RISE("w:swims", "#{p}dl-d", -60), ON("w:blowhole.", "#{p}dl-g0", "a ring around the blowhole"),
                                               ON("w:breathes", "#{p}dl-sp", "a puff of breath above the blowhole")],
      words=[("w:blowhole.", "BLOWHOLE!", .75, .2, .8, "sun", (.5, .3), .78)]),
    S("paper_gz", QBIG, "How does a dolphin breathe? With gills, or with lungs, through a blowhole?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_dol(q=True)], fx=[RISE(0.3, "#{p}dl-d", -60), ("signs", "w:lungs,", ["GILLS", "LUNGS"], 1, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "With its lungs! A dolphin breathes air, like you do.", part=3, tag="lungs answer", pcam=GP("gmeadow"),
      fx=[HOP("w:lungs!"), *WIDEARMS("w:air,", 1.2)], words=[("w:lungs!", "LUNGS!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "This fish is a tarpon. It has gills, and it can also gulp air at the top of the water!", part=3, tag="tarpon", pcam=PBOARD,
      props=[b_tar()], cam2=W(BOARD, .9), fx=[ON("w:gulp", "#{p}tp-bub", "a bubble of air at its mouth"), ON("w:gulp", "#{p}tp-g0", "a ring around the mouth")],
      words=[("w:gulp", "GULP!", .78, .22, 1.0, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1400), "Let's breathe like a dolphin. Take a big breath of air in. And breathe out. Whoosh!", part=3, q=True, tag="breath copy", pause=2.2, pcam=GP("glab"),
      fx=[*UP("w:breath", 1.6), HOP("w:Whoosh!")], words=[("w:Whoosh!", "WHOOSH!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (880, 600, 1550), "Say it with me. Fish have gills! One more time. Fish have gills!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"),
      fx=[HOP("w:gills!:1"), *IDEA("w:time."), HOP("w:gills!:2")], words=[("w:gills!:1", "FISH HAVE GILLS!", .78, .62, .62, "sun", (.5, .3), .6)]),
    S("paper_gz", BOARD, "That is how fish breathe underwater! Water in, oxygen into the blood, water out.", part=3, tag="part 3 recap", pcam=PBOARD,
      props=[b_fish(arrows=0)], fx=[ON("w:in,", "#{p}bf-in", ""), ON("w:blood,", "#{p}bf-ov", ""), ON("w:out.", "#{p}bf-out", ""), GULP("w:in,", "#{p}bf-f", 2)],
      words=[("w:That", "THAT'S HOW!", .5, .14, .8, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .74, .5, 1.0, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "Where do fish get their oxygen? From the water, or from a balloon?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_tank(1, q=True)], fx=[SWIM(0.3, "#{p}tk-f", -60), ("signs", "w:water,", ["WATER", "BALLOON"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "From the water! Oxygen is mixed into it.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_tank(1)], cam2=W(BOARD, .9),
      fx=[PULSE("w:mixed", "#{p}tk-o", 1, 1.04), ON("w:Oxygen", "#{p}tk-g0", "")], words=[("w:water!", "YES!", .78, .2, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Which part helps a fish breathe? Its fins, or its gills?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_fish(q=True)], fx=[FLAPGC(0.4, "#{p}bf-f", 3), ("signs", "w:gills?", ["FINS", "GILLS"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "Its gills! In the mouth, out the gills.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_fish(arrows=0)], cam2=W(BOARD, .9),
      fx=[ON("w:gills!", "#{p}bf-g0", ""), ON("w:mouth,", "#{p}bf-in", ""), ON("w:out", "#{p}bf-out", ""), FLAPGC("w:out", "#{p}bf-f", 2)],
      words=[("w:gills!", "YES!", .78, .2, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does a dolphin breathe? Air, or water?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_dol(q=True)], fx=[RISE(0.3, "#{p}dl-d", -60), ("signs", "w:Air,", ["AIR", "WATER"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Air! Through the blowhole on top of its head.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_dol()], cam2=W(BOARD, .9),
      fx=[RISE(0, "#{p}dl-d", -60), ON("w:blowhole", "#{p}dl-g0", ""), ON("w:Air!", "#{p}dl-sp", "")], words=[("w:Air!", "YES!", .8, .2, 1.1, "sun", (.5, .3), .9)]),
    S("gpond", PONDCAM, "Mouth, gills, oxygen! Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpond"),
      fx=[WAVE("w:Thanks", 5), HOP("w:me!")], words=[("w:Thanks", "BYE-BYE!", .76, .2, 1.0, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep22_short1", "title": "How Does Water Go Through a Fish? Gizmo Explains", "band": ("WATER IN,", "WATER OUT?"), "thumb_text": "GULP!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "How does water go through a fish? Let's find out!", part=1, q=True, tag="hook: through a fish", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_fish()], fx=[GULP(0.2, "#{p}bf-f", 3), FLAPGC(0.2, "#{p}bf-f", 3)],
                       words=[(0.4, "?", .8, .2, 1.8, "sun", (.75, .3), 1.2)])]},
    {"id": "gc_ep22_short2", "title": "Why Are Fish Gills Red? Gizmo Explains", "band": ("WHY ARE", "GILLS RED?"), "thumb_text": "FEATHERS?", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "Why are fish gills red? Let's find out!", part=2, q=True, tag="hook: red gills", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_zoom()], fx=[ON(0.3, "#{p}gz-g0", "")],
                       words=[(0.4, "?", .2, .17, 1.8, "sun", (.8, .3), 1.2)])]},
    {"id": "gc_ep22_short3", "title": "Do Sharks and Dolphins Have Gills? Gizmo Explains", "band": ("SHARKS AND", "DOLPHINS?"), "thumb_text": "BLOWHOLE!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Do sharks and dolphins have gills? Let's find out!", part=3, q=True, tag="hook: sharks and dolphins", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_shark()], fx=[SWIM(0.2, "#{p}sk-sh", -60)],
                       words=[(0.4, "?", .8, .2, 1.8, "sun", (.75, .3), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep22": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(lambda p: A.bigfish(p, 0, True).replace(f'id="{p}-g0" opacity="0"', f'id="{p}-g0" opacity="1"'), 960, 560, .8)],
                "words": [("GILLS!", 960, 170, 190, "sun")]},
    "gc_ep22_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.bigfish(p, 1), 960, 700, .52)],
                       "words": [("GULP!", 540, 1680, 230, "sun")]},
    "gc_ep22_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.gillzoom(p).replace(f'id="{p}-ob" opacity="0"', f'id="{p}-ob" opacity="1"'), 952, 640, .6)],
                       "words": [("FEATHERS?", 540, 1680, 190, "sun")]},
    "gc_ep22_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.dolphin(p).replace(f'id="{p}-sp" opacity="0"', f'id="{p}-sp" opacity="1"'), 960, 640, .52)],
                       "words": [("BLOWHOLE!", 540, 1680, 190, "sun")]},
}
