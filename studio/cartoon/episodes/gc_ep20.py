"""gc_ep20: "Why Do We Have Bones?" - Gizmo Explains cartoon explainer (daily run, Dec 12 2026, session_014CFVfWkESXyE4PaXnim4Ut).
Gizmo hosts in his lab, at his bench, in the park, on the bike path and in the meadow. Three parts, each cut whole into one Short:
1. what bones do: they hold the body up and give it its shape; all of them together are the skeleton; the skull keeps the brain safe; the ribs make
a cage that keeps the heart and lungs safe; 2. how we bend: a joint is where two bones meet; knees and elbows open and close like a door on a hinge;
muscles pull on the bones and we move; 3. bones are alive and grow: they grow as you grow; babies have more bones than grown-ups, small bones join
together as they grow; most grown-ups have 206; the thigh bone is the biggest, longest and strongest, the smallest bones are in the ear;
running, jumping and playing help bones grow strong; milk, beans and leafy greens have calcium, and bones keep calcium.

FACTS, read at the source on Dec 12 2026 (four pages read in this session by the page reader, all loaded; quotes copied from the page text):
 [KH] KidsHealth from Nemours, "Bones, Muscles, and Joints" (kidshealth.org/NAPNAP/en/kids/bones.html):
   "Bones provide support for our bodies and help form our shape."   "The skull protects the brain and forms the shape of the face."
   "The ribs form a cage that shelters the heart and lungs"   "Joints are where two bones meet."
   "Some joints open and close like a hinge (such as knees and elbows)"   "Muscles pull on the joints, allowing us to move."
   "Bones store calcium and release some into the bloodstream when it's needed by other parts of the body."
 [CCS] Cleveland Clinic, "Skeletal System" (my.clevelandclinic.org/health/body/21048-skeletal-system):
   "The skeletal system gives your body its shape and holds your organs in place."   "A joint is any place two bones meet."
   "Tendons are cords that connect muscles to bone."
 [CCB] Cleveland Clinic, "Bones" (my.clevelandclinic.org/health/body/25176-bones): "Your bones are living tissue like any other part of your body."
   "they're constantly growing, changing and reshaping themselves."   "For example, your skull guards your brain."
   "your ribcage shields your heart, lungs and other organs near your chest."   "Your thigh bone is the longest, biggest bone in your body."
   "The femur is also the strongest bone."   "The three ossicle bones in your ear are the smallest bones in the body."
 [CCH] Cleveland Clinic Health Essentials, "How Many Bones Does a Baby Have?" (health.clevelandclinic.org/how-many-bones-does-a-baby-have):
   "A newborn has 275 to 300 bones, while most adults have 206."   "As a baby grows, their smaller bones join together to create larger bones."
   "When a child gets exercise, their bones respond by building more, stronger bones."
   "Many children naturally enjoy running, jumping and playing, and these activities are essential to bone development"
   "Dairy products, calcium-fortified plant-based milks, beans and leafy greens are all good sources of calcium."
 Not said: a newborn's number (the pages give 270, 275-300), "206 to 213" (said as "most grown-ups have 206", as CCH says), anything about broken
 bones or getting hurt, marrow, tendons by name, the stirrup's name. Pictures that are ours, not facts: the see-through child, the bike helmet
 ("like a helmet" is a picture for the skull), the door, the growth chart, the bone shapes.
 Safe: the copy-me actions are a gentle tap on the head and on the ribs, bending an elbow and a knee, three hops in place; nothing to climb,
 no jumping from anything, food named only as a picture card.
 IMPROVE Dec 10-12: board props start big (about 60% of the board view's height); words on round props in a free quarter, never top-left at fy .12
 (the mark), at least 15% from the edge when cam2 is under .92; 9:16 question props low and clear of the thinking dots, looked at in the shot's
 middle; 9:16 board props whose bottom stays above about 930 world units; a 9:16 pan over a card ends with the whole card in the frame.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep13 as A13     # registers gtrack
import art_gc_ep20 as A       # the bone props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: KidsHealth from Nemours (Bones, Muscles, and Joints), Cleveland Clinic (Skeletal System; Bones), "
       "Cleveland Clinic Health Essentials (How Many Bones Does a Baby Have?).")
EP = {"id": "gc_ep20", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Why Do We Have Bones? Gizmo Explains", "thumb_text": "SKELETON!", "series": "Gizmo Explains",
      "description": ("Why do we have bones? Gizmo the robot has no bones, but you do! He looks inside a see-through friend to find out what bones do. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that bones hold the body up and give it its shape, that all our bones together are called the skeleton, that the skull "
                      "keeps the brain safe and the ribs make a cage around the heart and lungs, that a joint is where two bones meet, that knees and "
                      "elbows open and close like a door on a hinge, that muscles pull on the bones so we can move, that bones are alive and grow as we grow, "
                      "that babies have more bones than grown-ups because small bones join together, that most grown-ups have 206 bones, that the thigh "
                      "bone is the biggest and the smallest bones are in the ear, and that running, jumping and playing help bones grow strong.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why do we have bones", "bones for kids", "skeleton for kids", "human body for kids", "joints for kids", "how do we move",
               "skull and ribs for kids", "how many bones", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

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
def BEND(at, sel, n=2, deg=-70, what="the lower arm bends up at the elbow and back"):
    kf = [{"rotation": deg, "svgOrigin": "0 0", "duration": .7, "ease": "sine.inOut"}, {"rotation": 0, "svgOrigin": "0 0", "duration": .7, "ease": "sine.inOut"}] * n
    return ("to", at, sel + "-fore", {"keyframes": kf}, what)
def BENT(at, sel, deg=-70, what="the lower arm bends up at the elbow"):
    return ("to", at, sel + "-fore", {"rotation": deg, "svgOrigin": "0 0", "duration": .8, "ease": "sine.inOut"}, what)
def BULGE(at, sel, n=2, what="the muscle bulges as it pulls"):
    return ("to", at, sel + "-mus", {"scaleY": 1.35, "scaleX": .92, "transformOrigin": "50% 100%", "duration": .7, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def KNEE(at, sel, n=2, what="the knee bends and straightens"):
    kf = [{"rotation": 65, "svgOrigin": "-300 0", "duration": .7, "ease": "sine.inOut"}, {"rotation": 0, "svgOrigin": "-300 0", "duration": .7, "ease": "sine.inOut"}] * n
    return ("to", at, sel + "-shin", {"keyframes": kf}, what)
def DOOR(at, sel, n=2, what="the door swings open and closed on its hinge"):
    return ("to", at, sel + "-door", {"scaleX": .3, "transformOrigin": "0% 50%", "duration": .7, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def GROWK(at, sel, d=2.4, what="the child grows taller"):
    return ("fromto", at, sel + "-kid", {"scale": .72, "transformOrigin": "50% 100%"}, {"scale": 1, "transformOrigin": "50% 100%", "duration": d, "ease": "power1.inOut"}, what)
def SMALLK(sel): return ("fromto", 0, sel + "-kid", {"scale": .72, "transformOrigin": "50% 100%"}, {"scale": .72, "transformOrigin": "50% 100%", "duration": .01}, "")
def JOIN(at, sel, what="the two small bones slide together into one"):
    return [("fromto", at, sel + "-j0", {"x": 0}, {"x": 120, "duration": 1.4, "ease": "power1.inOut"}, what),
            ("fromto", at, sel + "-j1", {"x": 0}, {"x": -120, "duration": 1.4, "ease": "power1.inOut"}, "")]
def TAP(at, n=2, what="Gizmo taps his head gently"):
    return ARMS(at, 75, -20, 1.2, what)
def HOPS(at, n=3): return ("hop", at, "gizmo", n)


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_skel(q=False): return prop("sk", A.skel, 960, *((520, .58) if q else (510, .43)), p=(960, 610, .45) if q else (960, 570, .42))
def b_skull(helmet=0, q=False): return prop("su", lambda p: A.skullz(p, helmet), 900 if helmet else 960, *((600, .95) if q else (525, .66)), p=(960, 690, .75) if q else ((830, 640, .62) if helmet else (960, 630, .7)))
def b_cage(q=False): return prop("cg", A.cage, 960, *((600, .95) if q else (525, .66)), p=(960, 690, .75) if q else (960, 630, .7))
def b_arm(bend=0, q=False): return prop("ar", lambda p: A.armp(p, bend), 1010, *((700, 1.1) if q else (660, .78)), p=(990, 760, .68) if q else (990, 700, .66))
def b_leg(q=False): return prop("lg", A.legdoor, 1000, *((610, .74) if q else (620, .6)), p=(980, 600, .66) if q else (980, 650, .74))
def b_grow(q=False): return prop("gw", A.growb, 960, *((530, .88) if q else (610, .62)), p=(960, 680, .8) if q else (960, 640, .68))
def b_join(): return prop("jn", A.join, 960, 600, .95, p=(960, 680, .85))
def b_bg(q=False): return prop("bb", A.babygrown, 960, *((630, .8) if q else (590, .62)), p=(960, 720, .64) if q else (960, 660, .62))
def b_bs(q=False): return prop("bs", A.bigsmall, 960, *((650, .75) if q else (590, .6)), p=(960, 700, .5) if q else (960, 640, .52))
def b_strong(show=1, q=False): return prop("sg", lambda p: A.strong(p, show), 960, *((620, 1.15) if q else (560, .95)), p=(960, 720, .7) if q else (960, 660, .66))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: the see-through friend with the skeleton)
    S("paper_gz", BOARD, "Why do we have bones? Look! Here are the bones inside a body. What do they do?", q=True, tag="hook: skeleton", pcam=PBOARD,
      props=[b_skel()], cam2=W(BOARD, .92), fx=[PULSE("w:bones", "#{p}sk-skull", 1, 1.06), PULSE("w:bones", "#{p}sk-ribs", 1, 1.05), ON("w:What", "#{p}sk-g1", "a ring around the ribs")],
      words=[("w:Look!", "BONES!", .76, .3, .95, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Bones hold you up, keep you safe, and help you bend!", tag="hook: bend", pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .9),
      fx=[BEND("w:bend!", "#{p}ar", 2), BULGE("w:bend!", "#{p}ar", 2)], words=[("w:safe,", "BEND!", .78, .2, 1.0, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out why we have bones!", tag="hook: Gizmo", pcam=GP("glab"),
      fx=[WAVE("w:Hi!"), *IDEA("w:find")], words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    S("glab", WIDE, "Welcome to my lab, body explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "I am a robot, so I have no bones. But you do! Let's look inside.", tag="today", pcam=PBOARD, props=[b_skel()], cam2=W(BOARD, .86),
      fx=[PULSE("w:you", "#{p}sk-spine", 2, 1.04)], words=[("w:inside.", "LET'S LOOK!", .8, .2, .8, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 1: bones hold us up and keep us safe
    S("paper_gz", BOARD, "Bones hold your body up. They give your body its shape!", part=1, trans="iris", tag="hold up", pcam=PBOARD,
      props=[b_skel()], cam2=W(BOARD, .9), fx=[PULSE("w:up.", "#{p}sk-legs", 1, 1.04), PULSE("w:shape!", "#{p}sk-spine", 2, 1.05)],
      words=[("w:up.", "HOLD UP!", .77, .25, .9, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What gives your body its shape? Bones, or bubbles?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_skel(q=True)], fx=[PULSE(0.5, "#{p}sk-spine", 1, 1.04), ("signs", "w:Bones,", ["BONES", "BUBBLES"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Bones! They hold you up, strong and tall.", part=1, tag="bones answer", pcam=GP("gpark"),
      fx=[HOP("w:Bones!"), *UP("w:tall.", 1.2)], words=[("w:Bones!", "STRONG!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "All your bones together are called your skeleton.", part=1, tag="skeleton", pcam=PBOARD, props=[b_skel()], cam2=W(BOARD, .88),
      fx=[PULSE("w:bones", "#{p}sk-arms", 1, 1.04), PULSE("w:skeleton.", "#{p}sk", 1, 1.03)], words=[("w:skeleton.", "SKELETON!", .8, .25, .8, "sun", (.5, .3), .8)]),
    S("gbench", (880, 600, 1550), "Let's find some bones. Point to your arm. Point to your leg. Now, point to your head!", part=1, q=True, tag="point copy", pause=2.2, pcam=GPL("gbench"),
      fx=[*ARMS("w:arm.", 60, -20, 1.0, "Gizmo points to his arm"), *DOWN("w:leg.", 1.0), *ARMS("w:head!", 75, -20, 1.2, "Gizmo points to his head")],
      words=[("w:Point:1", "POINT!", .78, .62, .9, "sun", (.32, .37), .8)]),
    S("paper_gz", BOARD, "Your skull is the bone around your head. It keeps your brain safe.", part=1, tag="skull", pcam=PBOARD, props=[b_skull()], cam2=W(BOARD, .9),
      fx=[ON("w:skull", "#{p}su-g0", "a ring around the skull"), PULSE("w:brain", "#{p}su-brain", 2, 1.05)],
      words=[("w:skull", "SKULL!", .8, .74, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does your skull keep safe? Your brain, or your toes?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_skull(q=True)], fx=[PULSE(0.5, "#{p}su-brain", 1, 1.04), ("signs", "w:brain,", ["BRAIN", "TOES"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Your brain! Your skull is a little bit like a helmet.", part=1, tag="brain answer", pcam=PBOARD, props=[b_skull(1)], cam2=W(BOARD, .86),
      fx=[ON("w:brain!", "#{p}su-g0", ""), PULSE("w:helmet.", "#{p}su-helmet", 2, 1.08)], words=[("w:brain!", "BRAIN!", .2, .74, 1.0, "sun", (.5, .3), .9)]),
    S("gpark", GCAM("gpark", 1150), "Knock, knock! My head is made of metal. But your head has a skull inside!", part=1, tag="metal head", pcam=GP("gpark"),
      fx=[*ARMS("w:Knock,:1", 75, -20, 1.2, "Gizmo knocks on his metal head"), HOP("w:skull")], words=[("w:skull", "SKULL!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Your ribs make a cage. It keeps your heart and lungs safe.", part=1, tag="ribs", pcam=PBOARD, props=[b_cage()], cam2=W(BOARD, .9),
      fx=[PULSE("w:ribs", "#{p}cg-ribs", 1, 1.03), ON("w:cage.", "#{p}cg-g0", "a ring around the rib cage"), PULSE("w:heart", "#{p}cg-heart", 3, 1.1)],
      words=[("w:cage.", "RIBS!", .8, .74, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What do your ribs keep safe? Your heart and lungs, or your hair?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_cage(q=True)], fx=[PULSE(0.5, "#{p}cg-heart", 2, 1.08), ("signs", "w:heart", ["HEART", "HAIR"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Your heart and lungs! Your ribs keep them safe.", part=1, tag="heart answer", pcam=GP("gmeadow"),
      fx=[HOP("w:heart"), *WIDEARMS("w:safe.", 1.2)], words=[("w:heart", "SAFE!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's try it. Gently tap your head. Now, gently tap your ribs. Tap, tap!", part=1, q=True, tag="tap copy", pause=2.2, pcam=GP("glab"),
      fx=[*TAP("w:head."), *ARMS("w:ribs.", 30, -30, 1.2, "Gizmo taps his middle"), HOP("w:Tap,")], words=[("w:Tap,", "TAP, TAP!", .78, .3, .9, "sun", (.5, .36), .8)]),
    S("gbench", (880, 600, 1550), "Say it with me. Bones hold me up! One more time. Bones hold me up!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Bones:1"), HOP("w:up!:1"), *IDEA("w:time."), HOP("w:up!:2")], words=[("w:up!:1", "HOLD UP!", .78, .62, .85, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Bones hold us up, and keep us safe. But how do we bend? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD,
      props=[b_skel()], fx=[ON("w:safe.", "#{p}sk-g0", ""), ON("w:bend?", "#{p}sk-g2", "")],
      words=[("w:bend?", "BEND?", .77, .25, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 2: joints and muscles
    S("paper_gz", BOARD, "A joint is where two bones meet. Joints let us bend and move!", part=2, trans="iris", tag="joint", pcam=PBOARD,
      props=[b_arm()], cam2=W(BOARD, .9), fx=[ON("w:joint", "#{p}ar-g0", "a ring around the elbow"), BEND("w:bend", "#{p}ar", 2)],
      words=[("w:joint", "JOINT!", .27, .25, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where do two bones meet? At a joint, or at a button?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_arm(q=True)], fx=[ON(0.4, "#{p}ar-g0", ""), ("signs", "w:joint,", ["JOINT", "BUTTON"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "At a joint! Your elbow is a joint, where two arm bones meet.", part=2, tag="joint answer", pcam=GP("gtrack"),
      fx=[HOP("w:joint!"), *ARMS("w:elbow", 60, -60, 1.4, "Gizmo bends his arms")], words=[("w:joint!", "ELBOW!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Your knees and elbows open and close, like a door on a hinge.", part=2, tag="hinge", pcam=PBOARD, props=[b_leg()], cam2=W(BOARD, .9),
      fx=[ON("w:knees", "#{p}lg-g0", "a ring around the knee"), KNEE("w:open", "#{p}lg", 2), ON("w:door", "#{p}lg-g1", "a ring around the hinge"), DOOR("w:hinge.", "#{p}lg", 1)],
      words=[("w:hinge.", "HINGE!", .22, .3, .95, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What lets your leg bend? Your knee, or your nose?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_leg(q=True)], fx=[KNEE(0.4, "#{p}lg", 1), ("signs", "w:knee,", ["KNEE", "NOSE"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Your knee! It is a joint too.", part=2, tag="knee answer", pcam=GP("gpark"),
      fx=[HOP("w:knee!"), CURL("w:joint")], words=[("w:knee!", "KNEE!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Muscles help too. Muscles pull on your bones, and you move!", part=2, tag="muscles", pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .88),
      fx=[PULSE("w:Muscles:1", "#{p}ar-mus", 1, 1.06), BULGE("w:pull", "#{p}ar", 2), BEND("w:pull", "#{p}ar", 2)],
      words=[("w:pull", "PULL!", .27, .25, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What pulls on your bones? Muscles, or magnets?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_arm(q=True)], fx=[PULSE(0.5, "#{p}ar-mus", 2, 1.06), ("signs", "w:Muscles,", ["MUSCLES", "MAGNETS"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Muscles! They pull, and your arm bends.", part=2, tag="muscles answer", pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .86),
      fx=[BULGE("w:pull,", "#{p}ar", 1), BENT("w:bends.", "#{p}ar")], words=[("w:Muscles!", "MUSCLES!", .28, .25, .9, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "Here is a funny thing. Muscles can only pull. They cannot push the bone back!", part=2, tag="only pull", pcam=PBOARD, props=[b_arm(1)], cam2=W(BOARD, .9),
      fx=[BULGE("w:pull.", "#{p}ar", 1), PULSE("w:push", "#{p}ar-fore", 1, 1.03)], words=[("w:pull.", "ONLY PULL!", .25, .2, .85, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "Can a muscle push a bone back? Yes, or no?", part=2, q=True, tag="question 6b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_arm(1, q=True)], fx=[PULSE(0.5, "#{p}ar-mus", 2, 1.06), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "No! Muscles can only pull.", part=2, tag="pull answer", pcam=GP("gtrack"),
      fx=[HOP("w:No!"), *ARMS("w:pull.", 60, -60, 1.2, "Gizmo pulls his arms in")], words=[("w:No!", "PULL!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Let's try it. Bend your elbow. Now, bend your knee. Bend, and straighten!", part=2, q=True, tag="bend copy", pause=2.2, pcam=GP("glab"),
      fx=[*ARMS("w:elbow.", 60, -60, 1.4, "Gizmo bends his arms"), CURL("w:knee.", 1.0), HOP("w:straighten!")], words=[("w:Bend,", "BEND!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (880, 600, 1550), "Say it with me. Joints help me bend! One more time. Joints help me bend!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:Joints:1"), HOP("w:bend!:1"), *IDEA("w:time."), HOP("w:bend!:2")], words=[("w:bend!:1", "JOINTS!", .78, .62, .9, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Joints help us bend, and muscles pull on our bones. But do our bones grow? Let's find out!", part=2, tag="part 2 recap",
      pcam=PBOARD, props=[b_arm()], fx=[ON("w:Joints", "#{p}ar-g0", ""), BULGE("w:muscles", "#{p}ar", 1)],
      words=[("w:grow?", "GROW?", .27, .25, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: bones are alive and grow
    S("paper_gz", BOARD, "Here is a surprise. Your bones are alive! They grow as you grow.", part=3, trans="iris", tag="alive", pcam=PBOARD,
      props=[b_grow()], cam2=W(BOARD, .9), fx=[SMALLK("#{p}gw"), GROWK("w:grow", "#{p}gw"), ON("w:grow:2", "#{p}gw-up", "an arrow points up")],
      words=[("w:alive!", "ALIVE!", .8, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Do your bones grow as you grow? Yes, or no?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_grow(q=True)], fx=[SMALLK("#{p}gw"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Yes! Your bones grow bigger, just like you.", part=3, tag="grow answer", pcam=GP("gmeadow"),
      fx=[HOP("w:Yes!"), *UP("w:bigger,", 1.4)], words=[("w:bigger,", "BIGGER!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Babies have more bones than grown-ups! As they grow, some small bones join together.", part=3, tag="join", pcam=PBOARD, props=[b_join()],
      cam2=W(BOARD, .9), fx=[PULSE("w:more", "#{p}jn-j0", 1, 1.08), PULSE("w:grown-ups!", "#{p}jn-j1", 1, 1.08), *JOIN("w:join", "#{p}jn"), ON("w:together.", "#{p}jn-g0", "a ring where they join")], words=[("w:join", "JOIN!", .8, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Who has more bones? A baby, or a grown-up?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_bg(q=True)], fx=[ON("w:baby,", "#{p}bb-g0", ""), ("signs", "w:baby,", ["BABY", "GROWN-UP"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "A baby! Most grown-ups have two hundred and six bones.", part=3, tag="baby answer", pcam=PBOARD, props=[b_bg()], cam2=W(BOARD, .86),
      fx=[ON("w:baby!", "#{p}bb-g0", ""), ON("w:grown-ups", "#{p}bb-g1", "")], words=[("w:hundred", "206", .2, .25, 1.1, "sun", (.5, .3), 1.0)]),
    S("paper_gz", BOARD, "Your biggest bone is in your thigh. The smallest bones are in your ear!", part=3, tag="big and small", pcam=PBOARD, props=[b_bs()], cam2=W(BOARD, .9),
      fx=[ON("w:biggest", "#{p}bs-g0", "a ring around the thigh bone"), ON("w:smallest", "#{p}bs-g1", "a ring around the ear"), PULSE("w:ear!", "#{p}bs-dot", 2, 1.2)],
      words=[("w:biggest", "BIGGEST!", .8, .17, .85, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "Where is your biggest bone? In your thigh, or in your finger?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_bs(q=True)], fx=[ON(0.4, "#{p}bs-g0", ""), ("signs", "w:thigh,", ["THIGH", "FINGER"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "In your thigh! It is the longest, strongest bone.", part=3, tag="thigh answer", pcam=GP("gtrack"),
      fx=[HOP("w:thigh!"), *WIDEARMS("w:strongest", 1.4)], words=[("w:thigh!", "THIGH!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (880, 600, 1550), "Let's try it. Touch your ear. Now, pat your thigh. The smallest bones, and the biggest!", part=3, q=True, tag="ear thigh copy", pause=2.2,
      pcam=GPL("gbench"), fx=[*ARMS("w:ear.", 70, -20, 1.0, "Gizmo touches his side"), *DOWN("w:thigh.", 1.2), HOP("w:biggest!")],
      words=[("w:pat", "PAT, PAT!", .78, .62, .85, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Running, jumping and playing help your bones grow strong. Milk, beans and leafy greens have calcium, and bones need it.", part=3,
      tag="grow strong", pcam=PBOARD, props=[b_strong(0)], cam2=W(BOARD, .9), fx=[ON("w:Running,", "#{p}sg-k0", "the ball card"), ON("w:Milk,", "#{p}sg-k1", "the milk card"),
                                                                       ON("w:beans", "#{p}sg-k2", "the beans and greens card")],
      words=[("w:strong.", "STRONG!", .5, .12, .9, "sun", (.5, .3), .85)]),
    S("glab", (GX, 640, 1400), "Let's practice. Hop in place, three times. Hop, hop, hop! Great hopping!", part=3, q=True, tag="hop copy", pause=2.2, pcam=GP("glab"),
      fx=[HOPS("w:Hop,:2", 3), *IDEA("w:Great")], words=[("w:Hop,:2", "HOP!", .78, .3, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Bones are alive, they grow, and they get stronger when you play. That is why we have bones!", part=3, tag="part 3 recap",
      pcam=PBOARD, props=[b_skel()], fx=[PULSE("w:alive,", "#{p}sk", 1, 1.03), ON("w:That", "#{p}sk-g0", ""), ON("w:That", "#{p}sk-g1", "")],
      words=[("w:That", "THAT'S WHY!", .8, .25, .8, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .74, .62, 1.0, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What keeps your brain safe? Your skull, or your sock?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_skull(q=True)], fx=[ON(0.4, "#{p}su-g0", ""), ("signs", "w:skull,", ["SKULL", "SOCK"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Your skull! It is the bone around your brain.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_skull()], cam2=W(BOARD, .9),
      fx=[ON("w:skull!", "#{p}su-g0", ""), PULSE("w:brain.", "#{p}su-brain", 2, 1.05)], words=[("w:skull!", "YES!", .8, .74, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where do two bones meet? At a joint, or at a zipper?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_arm(q=True)], fx=[ON(0.4, "#{p}ar-g0", ""), ("signs", "w:joint,", ["JOINT", "ZIPPER"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "At a joint! Joints help you bend.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .86),
      fx=[BEND("w:joint!", "#{p}ar", 2)], words=[("w:joint!", "JOINT!", .27, .25, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What do your bones do as you grow? Grow too, or shrink?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_grow(q=True)], fx=[SMALLK("#{p}gw"), ("signs", "w:Grow", ["GROW", "SHRINK"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "They grow! Your bones grow right along with you.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_grow()], cam2=W(BOARD, .9),
      fx=[SMALLK("#{p}gw"), GROWK("w:grow!", "#{p}gw", 2.0), ON("w:along", "#{p}gw-up", "")], words=[("w:grow!", "GROW!", .8, .2, 1.1, "sun", (.5, .3), .9)]),
    S("gmeadow", GCAM("gmeadow", 1300), "Skull, joints, and growing bones. Thanks for exploring with me! Keep playing!", part=4, tag="goodbye", pcam=GP("gmeadow"),
      fx=[WAVE("w:Thanks", 5), HOP("w:playing!")], words=[("w:Thanks", "BYE-BYE!", .72, .22, 1.0, "pill", (.5, .34), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep20_short1", "title": "What Do Our Bones Do? Gizmo Explains", "band": ("WHAT DO OUR", "BONES DO?"), "thumb_text": "SKULL!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "What do our bones do? Let's find out!", part=1, q=True, tag="hook: bones do", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_skel()], fx=[ON(0.3, "#{p}sk-g0", ""), ON(1.0, "#{p}sk-g1", "")],
                       words=[(0.4, "?", .8, .2, 1.8, "sun", (.25, .3), 1.2)])]},
    {"id": "gc_ep20_short2", "title": "How Do We Bend Our Arms? Gizmo Explains", "band": ("HOW DO WE", "BEND?"), "thumb_text": "ELBOW!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "How do we bend our arms? Let's find out!", part=2, q=True, tag="hook: arms", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_arm()], fx=[BEND(0.4, "#{p}ar", 1), BULGE(0.4, "#{p}ar", 1)],
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep20_short3", "title": "Do Our Bones Grow? Gizmo Explains", "band": ("DO OUR BONES", "GROW?"), "thumb_text": "TALLER!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Do our bones grow? Let's find out!", part=3, q=True, tag="hook: grow", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_grow()], fx=[SMALLK("#{p}gw"), GROWK(0.4, "#{p}gw", 2.0)],
                       words=[(0.4, "?", .8, .2, 1.8, "sun", (.3, .3), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep20": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(A.skel, 640, 455, .41)],
                "words": [("SKELETON!", 1350, 330, 190, "sun")]},
    "gc_ep20_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.skullz(p, 0), 960, 520, .8)],
                       "words": [("SKULL!", 540, 1680, 240, "sun")]},
    "gc_ep20_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.armp(p, 1), 1110, 640, .82)],
                       "words": [("ELBOW!", 540, 1680, 230, "sun")]},
    "gc_ep20_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(A.growb, 960, 520, .85)],
                       "words": [("TALLER!", 540, 1680, 220, "sun")]},
}
