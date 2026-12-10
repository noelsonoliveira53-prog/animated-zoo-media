"""gc_ep17: "How Do Our Lungs Help Us Breathe?" - Gizmo Explains cartoon explainer (daily run, Dec 9 2026, session_014CFVfWkhUEajPad5m1aKLj).
Gizmo hosts in his lab, at his bench, in the park, on the bike path, in the flower meadow and in his garden. Gizmo is a robot: he does not breathe.
Three parts, each cut whole into one Short: 1. the way in: air comes in through the nose or the mouth; tiny hairs in the nose filter out dust; the
nose warms the air; the air goes down the windpipe; 2. the lungs fill: two lungs in the chest, one on each side of the heart, spongy; when you
breathe in, air goes into the lungs and they get bigger (a lung is like a balloon); the diaphragm, a muscle under the lungs, moves down; the ribs
move up and out and the chest gets bigger; when you breathe out the diaphragm moves up; we breathe thousands of times a day; 3. why: the air has oxygen and the body's cells need it;
tiny air sacs in the lungs, oxygen goes from them into the blood, the blood carries it around the body; breathing out gets rid of carbon dioxide,
a waste gas; you breathe more often when you run and play.

FACTS, read at the source on Dec 9 2026 (pages read in this session by the page reader; quotes copied from the page text, under 125 characters):
 [KH] KidsHealth (Nemours) for kids, "Your Lungs & Respiratory System" (kidshealth.org/NAPNAP/en/kids/lungs.html, and the same text at akronchildrens.org):
   "When we breathe in through the nose or mouth, we pull air into the throat and down the trachea."
   "Tiny hairs in the nose called cilia (SIL-ee-uh) filter out dust and other particles."   "In the nostrils, air gets warmed and moistened."
   "The trachea (windpipe) is the part of the airway that continues below the larynx"
   "When you breathe in (inhalation), the diaphragm moves down toward the abdomen"   "the rib muscles pull the ribs upward and outward."
   "This makes the chest cavity bigger and pulls air through the nose or mouth into the lungs."
   "the diaphragm moves up and the chest wall muscles relax"   "The cells in our bodies need fresh oxygen to stay alive."   "Oxygen comes from the air."
   "At the end of each bronchiole are tiny air sacs called alveoli."   "Oxygen gets into the blood through tiny blood vessels around the alveoli."
   "This is how the body gets rid of carbon dioxide."   "We take thousands of breaths a day, thanks to the respiratory system."
 [WSU] Ask Dr. Universe, Washington State University, "How do lungs work?" (2021): "little hairs in your nose help filter out particles like dust"
   "They help bring the oxygen into the blood, so the blood can transport it around the body."
   "they also help release carbon dioxide, which is a kind of leftover from the work some of your cells do."
 [NHLBI] NIH National Heart, Lung, and Blood Institute, "How the Lungs Work" pages: "Your lungs are the pair of spongy, pinkish-gray organs in your chest."
   "Your lungs are on each side of your heart, inside your chest cavity."   "Air first enters your body through your nose or mouth, which moistens and warms the air"
   "carbon dioxide, a waste gas, moves from your blood to the lungs and is exhaled (breathed out)."
   "you need to breathe more often when you do physical activity."   "Your breathing usually does not require any thought"
 [ALA] American Lung Association, "How Lungs Work": "Each lobe is like a balloon filled with sponge-like tissue."   "The air we breathe contains oxygen and other gases."
 [LC] Lung Health Foundation (lung.ca), "Breathing": "When the diaphragm contracts, it flattens downwards to increase the size of the chest cavity"
   "When the diaphragm relaxes, it curves upwards"   "When you breathe out, air with carbon dioxide leaves your lungs through your bronchial tubes"
 Not found on any page read today, so not said: that we breathe while asleep; numbers of breaths for children; seeing your breath on a cold day;
 that you can feel your chest rise (the copy-me action only asks to put hands on the chest and breathe in, nothing is claimed about feeling).
 Said as: air comes in through your nose or your mouth; tiny hairs in your nose help stop dust; the nose warms the air; the air goes down a tube
 called the windpipe; you have two lungs in your chest, one on each side of your heart; they are soft and spongy; when you breathe in, your lungs
 fill with air, a bit like balloons; the diaphragm, a strong muscle under your lungs, moves down; the ribs move up and out and the chest gets
 bigger; when you breathe out, the diaphragm moves back up and air goes out; air has oxygen, every part of the body needs it; deep in the lungs
 are tiny air sacs, oxygen goes from them into the blood; the blood carries it all around the body; breathing out lets out a waste gas called
 carbon dioxide; you breathe thousands of times every day; you breathe faster (more often) when you run and play.
 Not said (read, left out for length): that breathing usually needs no thought. Not said: the words trachea, alveoli, bronchioles, cilia, inhalation; any number; that the left and right lungs differ.
 Pictures that are ours, not facts: the see-through child, the air arrows and their colours, the balloons on a tube, the size of the air sacs,
 oxygen and used air drawn as dots. Gizmo is a robot and does not breathe: that is the story, not a fact about lungs.
 Safe: nothing a child could copy unsafely: the things to do are a slow breath in through the nose and out, hands on the chest while breathing in,
 slow breaths counted to three; no holding the breath, no blowing up balloons (the balloons are only a picture), nothing to put in the mouth or nose.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep13 as A13     # registers gtrack
import art_gc_ep04 as A4      # the two lungs with the heart between them
import art_gc_ep17 as A       # the lung props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: KidsHealth from Nemours (Your Lungs & Respiratory System), NIH National Heart, Lung, and Blood Institute "
       "(How the Lungs Work), Ask Dr. Universe, Washington State University (How do lungs work?), American Lung Association (How Lungs Work), "
       "Lung Health Foundation (Breathing).")
EP = {"id": "gc_ep17", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Our Lungs Help Us Breathe? Gizmo Explains", "thumb_text": "WHOOSH!", "series": "Gizmo Explains",
      "description": ("How do our lungs help us breathe? Gizmo the robot does not breathe, but you do! He follows the air in through the nose, down the "
                      "windpipe and into the lungs, and out again. A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that air comes in through the nose or the mouth, that tiny hairs in the nose help stop dust and the nose warms the air, that "
                      "the air goes down the windpipe, that we have two soft, spongy lungs in the chest, one on each side of the heart, that the lungs fill "
                      "with air a bit like balloons, that the diaphragm under the lungs moves down and the ribs move up and out when we breathe in, that the "
                      "air has oxygen and tiny air sacs pass it into the blood, which carries it around the body, that breathing out lets out a waste gas "
                      "called carbon dioxide, and that we breathe faster when we run and play.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do lungs work", "lungs for kids", "how we breathe", "breathing for kids", "human body for kids", "respiratory system for kids",
               "diaphragm for kids", "oxygen for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gtrack": [("gizmo", "gizmo", 430, 930, .6)],
          "ggarden": [("gizmo", "gizmo", 520, 900, .66)],
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
_KF = lambda prop_, v, d: {prop_: v, "transformOrigin": "50% 0%", "duration": d, "ease": "sine.inOut"}
def BREATHE(at, sel, n=2, what="the lungs fill with air and empty again"):
    """n slow breaths of the see-through child: lungs bigger from their top, diaphragm down, ribs out; then back"""
    return [("to", at, f"{sel}-lungs", {"keyframes": [_KF("scale", 1.13, 1.1), _KF("scale", 1, 1.1)] * n}, what),
            ("to", at, f"{sel}-dia", {"keyframes": [{"y": 42, "duration": 1.1, "ease": "sine.inOut"}, {"y": 0, "duration": 1.1, "ease": "sine.inOut"}] * n}, ""),
            ("to", at, f"{sel}-ribs", {"keyframes": [{"scaleX": 1.07, "transformOrigin": "50% 50%", "duration": 1.1, "ease": "sine.inOut"}, {"scaleX": 1, "transformOrigin": "50% 50%", "duration": 1.1, "ease": "sine.inOut"}] * n}, "")]
def INHALE(at, sel, what="the lungs fill with air"):
    return [("to", at, f"{sel}-lungs", _KF("scale", 1.13, 1.4), what), ("to", at, f"{sel}-dia", {"y": 42, "duration": 1.4, "ease": "sine.inOut"}, ""),
            ("to", at, f"{sel}-ribs", {"scaleX": 1.07, "transformOrigin": "50% 50%", "duration": 1.4, "ease": "sine.inOut"}, "")]
def EXHALE(at, sel, what="the lungs let the air out"):
    return [("fromto", at, f"{sel}-lungs", _KF("scale", 1.13, .01), _KF("scale", 1, 1.4), what), ("fromto", at, f"{sel}-dia", {"y": 42}, {"y": 0, "duration": 1.4, "ease": "sine.inOut"}, "")]
def FILL(at, sel, d=2.2, what="the balloons fill up"):
    return ("fromto", at, f"{sel}-bl,{sel}-br", {"scale": 1, "transformOrigin": "50% 100%"}, {"scale": 1.43, "transformOrigin": "50% 100%", "duration": d, "ease": "sine.out"}, what)
_DUSTTO = ((240, -150), (190, -225), (-240, -150), (-200, -235))
def DUST(at, sel, what="specks of dust float up and stop at the tiny hairs"):
    return [("to", at, f"{sel}-d{k}", {"x": dx, "y": dy, "duration": 1.4, "delay": .25 * k, "ease": "power1.out"}, what if k == 0 else "") for k, (dx, dy) in enumerate(_DUSTTO)]
def O2(at, sel, what="oxygen dots move from the air sacs into the blood"):
    return [("to", at, f"{sel}-o{k}", {"x": b[0] - a[0], "y": b[1] - a[1], "duration": 1.4, "delay": .3 * k, "ease": "power1.inOut"}, what if k == 0 else "") for k, (a, b) in enumerate(A._O2)]
def CO2(at, sel, what="used-air dots move from the blood into the air sacs"):
    return [("to", at, f"{sel}-c{k}", {"x": b[0] - a[0], "y": b[1] - a[1], "duration": 1.4, "delay": .3 * k, "ease": "power1.inOut"}, what if k == 0 else "") for k, (a, b) in enumerate(A._CO2)]
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def HANDS(at, hold=2.4): return ARMS(at, -60, 60, hold, "Gizmo puts his hands on his chest")


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_chest(name="ch", full=0, q=False): return prop(name, lambda p: A.chest(p, full), 960, *((620, .46) if q else (565, .5)), p=(960, 720, .45) if q else (960, 660, .5))
def b_nose(show=0, q=False): return prop("ns", lambda p: A.nose(p, show), 960, *((600, .55) if q else (530, .6)), p=(960, 690, .5) if q else (960, 570, .52))
def b_bal(full=0): return prop("bl", lambda p: A.balloons(p, full), 960, 590, .75, p=(960, 640, .72))
def b_lungs(): return prop("lg", A4.lungs, 960, 590, .75, p=(960, 700, .6))
def b_sacs(q=False): return prop("sc", A.sacs, 960, *((600, .55) if q else (530, .6)), p=(960, 690, .5) if q else (960, 570, .52))
def b_pair(show=0): return prop("pr", lambda p: A.pair(p, show), 960, 610, .78, p=(960, 680, .7))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: the see-through child breathing in and out)
    S("paper_gz", BOARD, "How do our lungs help us breathe? Breathe in. Breathe out. What happens inside?", q=True, tag="hook: breathing", pcam=PBOARD, props=[b_chest()],
      cam2=W(BOARD, .92), fx=[ON("w:in.", "#{p}ch-in", "air goes in at the nose"), *INHALE("w:in.", "#{p}ch"), ("to", "w:out.", "#{p}ch-in", {"opacity": 0, "duration": .3}, ""),
                              ON("w:out.", "#{p}ch-out", "air comes out"), *EXHALE("w:out.", "#{p}ch"), ON("w:inside?", "#{p}ch-g2", "a ring around the lungs")],
      words=[("w:in.", "IN!", .22, .3, 1.1, "sun", (.3, .34), .9), ("w:out.", "OUT!", .78, .3, 1.1, "sun", (.7, .34), .9)]),
    S("paper_gz", BOARD, "Look! These balloons fill up with air. Your lungs are a bit like balloons!", tag="hook: balloons", pcam=PBOARD, props=[b_bal()], cam2=W(BOARD, .9),
      fx=[ON("w:fill", "#{p}bl-air", "air goes up the tube"), FILL("w:fill", "#{p}bl")], words=[("w:balloons!", "BALLOONS!", .8, .14, .85, "sun", (.5, .3), .75)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. I'm a robot, so I don't breathe. But you do! Let's find out how!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:you"), *IDEA("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the intro enters on a cut (gc_ep15 frames: the iris left a blue disc on Gizmo's screen)
    S("glab", WIDE, "Welcome to my lab, little body explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we follow the air. In through your nose, down to your lungs, and out again!", tag="today", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .86),
      fx=[ON("w:nose,", "#{p}ch-g0", ""), ON("w:lungs,", "#{p}ch-g2", ""), ON("w:out", "#{p}ch-out", "")],
      words=[("w:follow", "LET'S GO!", .22, .3, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 1: the way in
    S("paper_gz", BOARD, "Air comes into your body through your nose, or through your mouth.", part=1, trans="iris", tag="nose and mouth", pcam=PBOARD, props=[b_nose()], cam2=W(BOARD, .9),
      fx=[ON("w:nose,", "#{p}ns-in", "air arrows go into the nose and the mouth"), PULSE("w:mouth.", "#{p}ns-in", 2, 1.03)],
      words=[("w:nose,", "NOSE!", .18, .42, .75, "sun", (.3, .3), .8), ("w:mouth.", "MOUTH!", .82, .42, .75, "sun", (.7, .3), .8)]),
    S("paper_gz", QBIG, "How does air come in? Through your nose and mouth, or through your ears?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_nose(1, q=True)], fx=[PULSE(0.5, "#{p}ns", 1, 1.03), ("signs", "w:nose", ["NOSE", "EARS"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Your nose and mouth! Look closer. Tiny hairs in your nose help stop dust.", part=1, tag="nose hairs", pcam=PBOARD, props=[b_nose(1)], cam2=W(BOARD, .9),
      fx=[PULSE("w:hairs", "#{p}ns-hairs", 2, 1.04), *DUST("w:stop", "#{p}ns")], words=[("w:hairs", "HAIRS!", .85, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What do the tiny hairs in your nose stop? Dust, or apples?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_nose(1, q=True)], fx=[PULSE(0.5, "#{p}ns-hairs", 2, 1.04), ("signs", "w:Dust,", ["DUST", "APPLES"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Dust! And inside your nose, the air gets warmer, too.", part=1, tag="dust answer", pcam=PBOARD, props=[b_nose(1)], cam2=W(BOARD, .9),
      fx=[*DUST(0.2, "#{p}ns"), ON("w:warmer,", "#{p}ns-warm", "the inside of the nose glows warm")], words=[("w:warmer,", "WARM!", .85, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What happens to the air inside your nose? It gets warmer, or colder?", part=1, q=True, tag="question 2b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_nose(1, q=True)], fx=[ON(0.4, "#{p}ns-warm", "the inside of the nose glows warm"), ("signs", "w:warmer,", ["WARMER", "COLDER"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "Warmer! Your nose warms up the air, before it goes inside.", part=1, tag="warm answer", pcam=GP("gtrack"),
      fx=[HOP("w:Warmer!"), *IDEA("w:warms")], words=[("w:Warmer!", "WARMER!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's try it. Breathe in slowly through your nose. Now breathe out. Ahh!", part=1, q=True, tag="sniff copy", pause=2.2, pcam=GP("glab"),
      fx=[*UP("w:Breathe:1", 1.6), *DOWN("w:out.", 1.0), HOP("w:Ahh!")], words=[("w:Breathe:1", "SLOWLY!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Then the air goes down a tube in your chest. It is called the windpipe.", part=1, tag="windpipe", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[ON("w:air", "#{p}ch-in", "air arrows go down the tube"), ON("w:windpipe.", "#{p}ch-g1", "a ring around the windpipe")],
      words=[("w:windpipe.", "WINDPIPE!", .8, .14, .85, "sun", (.5, .3), .75)]),
    S("paper_gz", QBIG, "What is the air tube called? A straw, or the windpipe?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_chest(q=True)], fx=[ON(0.4, "#{p}ch-g1", ""), ("signs", "w:straw,", ["STRAW", "WINDPIPE"], 1, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "The windpipe! It takes the air down, down, down to your lungs.", part=1, tag="windpipe answer", pcam=GP("gpark"),
      fx=[HOP("w:windpipe!"), *DOWN("w:down,:1", 1.6)], words=[("w:windpipe!", "DOWN!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Nose, windpipe, lungs! One more time. Nose, windpipe, lungs!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Nose,:1"), HOP("w:lungs!:1"), *IDEA("w:time."), HOP("w:lungs!:2")], words=[("w:lungs!:1", "LUNGS!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Air comes in through your nose or mouth, and goes down the windpipe. But what do your lungs do? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_chest()],
      fx=[ON("w:nose", "#{p}ch-g0", ""), ON("w:windpipe.", "#{p}ch-in", ""), ON("w:lungs", "#{p}ch-g2", ""), PULSE("w:lungs", "#{p}ch-lungs", 2, 1.05)],
      words=[("w:lungs", "LUNGS?", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 2: the lungs fill
    S("paper_gz", BOARD, "You have two lungs, in your chest. They are soft and spongy.", part=2, trans="iris", tag="two lungs", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[ON("w:lungs,", "#{p}ch-g2", "a ring around the two lungs"), PULSE("w:spongy.", "#{p}ch-lungs", 2, 1.04)], words=[("w:spongy.", "SPONGY!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "How many lungs do you have? One, or two?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_lungs()],
      fx=[PULSE(0.5, "#{p}lg", 1, 1.03), ("signs", "w:One,", ["ONE", "TWO"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "Two lungs! One on each side of your heart.", part=2, tag="two answer", pcam=PBOARD, props=[b_lungs()], cam2=W(BOARD, .9),
      fx=[PULSE("w:Two", "#{p}lg", 1, 1.04), PULSE("w:heart.", "#{p}lgh", 2, 1.15)], words=[("w:Two", "TWO!", .2, .3, 1.1, "sun", (.3, .3), .9), ("w:heart.", "HEART!", .8, .3, 1.0, "sun", (.7, .3), .85)]),
    S("paper_gz", BOARD, "When you breathe in, your lungs fill up with air, a bit like balloons!", part=2, tag="fill up", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[ON("w:breathe", "#{p}ch-in", ""), *INHALE("w:fill", "#{p}ch")], words=[("w:fill", "FILL UP!", .8, .14, .95, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "When you breathe in, what do your lungs do? Fill up, or shrink?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bal()],
      fx=[("signs", "w:Fill", ["FILL UP", "SHRINK"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "They fill up! Like two balloons, getting bigger and bigger.", part=2, tag="balloons answer", pcam=PBOARD, props=[b_bal()], cam2=W(BOARD, .86),
      fx=[ON("w:fill", "#{p}bl-air", ""), FILL("w:fill", "#{p}bl", 3.0)], words=[("w:bigger:1", "BIGGER!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "Under your lungs is a strong muscle, called the diaphragm. When you breathe in, it moves down.", part=2, tag="diaphragm", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[ON("w:muscle,", "#{p}ch-dglow", "the muscle under the lungs lights up"), *INHALE("w:down.", "#{p}ch", "the muscle moves down and the lungs fill")],
      words=[("w:diaphragm.", "DIAPHRAGM!", .78, .14, .8, "sun", (.5, .3), .7)]),
    S("paper_gz", QBIG, "When you breathe in, does that muscle move down, or up?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_chest(q=True)],
      fx=[SETON("#{p}ch-dglow"), ("signs", "w:down,", ["DOWN", "UP"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Down! And your ribs move up and out. Your chest gets bigger, and air rushes in.", part=2, tag="ribs", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[SETON("#{p}ch-dglow"), *INHALE("w:Down!", "#{p}ch", "the muscle moves down"), ("to", "w:ribs", "#{p}ch-ribs", {"opacity": 1, "duration": .3}, "the ribs show"),
          ON("w:air", "#{p}ch-in", "air arrows go in")], words=[("w:bigger,", "BIGGER!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("glab", (GX, 640, 1400), "Put your hands on your chest. Breathe in slowly, and let your chest get big!", part=2, q=True, tag="chest copy", pause=2.2, pcam=GP("glab"),
      fx=[*HANDS("w:hands", 2.4), *WIDEARMS("w:big!", 1.2)], words=[("w:Breathe", "BREATHE IN!", .78, .3, .85, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "When you breathe out, the diaphragm moves back up. And the air goes out!", part=2, tag="breathe out", pcam=PBOARD, props=[b_chest("ch", 1)], cam2=W(BOARD, .9),
      fx=[SETON("#{p}ch-dglow"), *EXHALE("w:out,", "#{p}ch", "the muscle moves back up and the lungs let the air out"), ON("w:air", "#{p}ch-out", "air arrows come out")],
      words=[("w:out!", "OUT!", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    S("gmeadow", GCAM("gmeadow", 1300), "In and out, in and out. You breathe thousands of times, every single day!", part=2, tag="meadow", pcam=GP("gmeadow"),
      fx=[*UP("w:In:1", 1.0), *DOWN("w:out,:1", 1.0), HOP("w:thousands")], words=[("w:In:1", "IN!", .72, .22, .95, "sun", (.3, .34), .7), ("w:out,:1", "OUT!", .72, .36, .95, "sun", (.7, .34), .7)]),
    S("gbench", (900, 560, 1500), "Say it with me. Breathe in, lungs fill! One more time. Breathe in, lungs fill!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:in,:1"), HOP("w:fill!:1"), *IDEA("w:time."), HOP("w:fill!:2")], words=[("w:fill!:1", "FILL!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Your lungs fill with air when you breathe in. But why does your body need that air? Let's find out!", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_chest()],
      fx=[*INHALE("w:fill", "#{p}ch"), ON("w:need", "#{p}ch-g2", ""), PULSE("w:need", "#{p}ch-lungs", 2, 1.04)], words=[("w:need", "WHY?", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: why we breathe
    S("paper_gz", BOARD, "Air has oxygen in it. Every part of your body needs oxygen.", part=3, trans="iris", tag="oxygen", pcam=PBOARD, props=[b_sacs()], cam2=W(BOARD, .9),
      fx=[PULSE("w:oxygen:1", "#{p}sc-o0", 2, 1.2), PULSE("w:oxygen:1", "#{p}sc-o1", 2, 1.2), PULSE("w:needs", "#{p}sc-o2", 2, 1.2), PULSE("w:needs", "#{p}sc-o3", 2, 1.2)],
      words=[("w:oxygen:1", "OXYGEN!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What is in the air that your body needs? Oxygen, or sand?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_sacs(q=True)],
      fx=[PULSE(0.5, "#{p}sc-o0", 2, 1.2), ("signs", "w:Oxygen,", ["OXYGEN", "SAND"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Oxygen! Every part of you needs it, from your head to your toes.", part=3, tag="oxygen answer", pcam=GP("gmeadow"),
      fx=[HOP("w:Oxygen!"), *UP("w:head", 1.0), *DOWN("w:toes.", 1.0)], words=[("w:Oxygen!", "YES!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Deep in your lungs are tiny air sacs. Oxygen goes from them into your blood.", part=3, tag="air sacs", pcam=PBOARD, props=[b_sacs()], cam2=W(BOARD, .9),
      fx=[ON("w:sacs.", "#{p}sc-glow", "a ring around the tiny air sacs"), *O2("w:Oxygen", "#{p}sc")], words=[("w:sacs.", "AIR SACS!", .8, .14, .9, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "Where does the oxygen go? Into your blood, or into your shoes?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_sacs(q=True)],
      fx=[ON(0.4, "#{p}sc-glow", ""), ("signs", "w:blood,", ["BLOOD", "SHOES"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Into your blood! Your blood carries the oxygen all around your body.", part=3, tag="blood answer", pcam=PBOARD, props=[b_sacs()], cam2=W(BOARD, .86),
      fx=[*O2("w:Into", "#{p}sc", "oxygen dots move into the blood")], words=[("w:blood!", "BLOOD!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "When you breathe out, you let out a gas your body does not need. It is called carbon dioxide.", part=3, tag="breathe out gas", pcam=PBOARD, props=[b_sacs()], cam2=W(BOARD, .9),
      fx=[*CO2("w:let", "#{p}sc")], words=[("w:need.", "USED AIR!", .8, .14, .9, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "What do you breathe out? Flowers, or used air?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_chest("ch", 1, q=True)],
      fx=[SETON("#{p}ch-out"), ("signs", "w:Flowers,", ["FLOWERS", "AIR"], 1, "wait:2.0")]),
    S("gbench", (900, 560, 1500), "Used air! Out it goes, with the carbon dioxide inside.", part=3, tag="used air answer", pcam=GPL("gbench"),
      fx=[HOP("w:Used"), *WIDEARMS("w:Out", 1.2)], words=[("w:Used", "BYE, AIR!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "When you run and play, you need more air. So you breathe faster!", part=3, tag="run and play", pcam=PBOARD, props=[b_pair()], cam2=W(BOARD, .9),
      fx=[ON("w:breathe", "#{p}pr-p0", "the calm child lets out one slow puff"), ON("w:run", "#{p}pr-lines", "the runner moves fast"), ON("w:faster!", "#{p}pr-p1", "the runner puffs quickly"),
          PULSE("w:faster!", "#{p}pr-p1", 3, 1.06)], words=[("w:faster!", "FASTER!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "When do you breathe faster? Running, or sitting still?", part=3, q=True, tag="question 10", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_pair(1)],
      fx=[("signs", "w:Running,", ["RUNNING", "SITTING"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "Running! When you run and play, you breathe more often. Puff, puff!", part=3, tag="running answer", pcam=GP("gtrack"),
      fx=[HOP("w:Running!"), HOP("w:Puff,"), HOP("w:puff!")], words=[("w:Puff,", "PUFF, PUFF!", .8, .4, .9, "sun", (.5, .34), .75)]),
    S("glab", (GX, 640, 1400), "Now some slow breaths. Breathe in, two, three. Breathe out, two, three.", part=3, q=True, tag="slow copy", pause=2.2, pcam=GP("glab"),
      fx=[*UP("w:in,", 1.6), *DOWN("w:out,", 1.6)], words=[("w:slow", "SLOW!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "In through your nose, down the windpipe, into your lungs, and out again. That is how lungs help us breathe!", part=3, tag="part 3 recap", pcam=PBOARD,
      props=[b_chest()], fx=[ON("w:nose,", "#{p}ch-g0", ""), ON("w:windpipe,", "#{p}ch-g1", ""), ON("w:windpipe,", "#{p}ch-in", ""), *INHALE("w:lungs,", "#{p}ch"),
          ("to", "w:again.", "#{p}ch-in", {"opacity": 0, "duration": .3}, ""), ON("w:again.", "#{p}ch-out", "air comes out"), *EXHALE("w:again.", "#{p}ch")],
      words=[("w:That", "THAT'S IT!", .2, .3, .95, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "Which tube takes air down to your lungs? The windpipe, or a garden hose?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_chest(q=True)],
      fx=[ON(0.4, "#{p}ch-g1", ""), ("signs", "w:hose?", ["HOSE", "WINDPIPE"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "The windpipe! It carries the air down to your lungs.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .9),
      fx=[ON("w:windpipe!", "#{p}ch-g1", ""), ON("w:carries", "#{p}ch-in", "air arrows go down the windpipe")], words=[("w:windpipe!", "YES!", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "When you breathe in, which way does your diaphragm move? Up, or down?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris",
      props=[b_chest(q=True)], fx=[SETON("#{p}ch-dglow"), ("signs", "w:Up,", ["UP", "DOWN"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Down! It moves down, and your lungs fill with air.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_chest()], cam2=W(BOARD, .86),
      fx=[SETON("#{p}ch-dglow"), *INHALE("w:Down!", "#{p}ch"), ON("w:fill", "#{p}ch-in", "")], words=[("w:Down!", "DOWN!", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What goes from your lungs into your blood? Oxygen, or sand?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_sacs(q=True)],
      fx=[ON(0.4, "#{p}sc-glow", ""), ("signs", "w:Oxygen,", ["OXYGEN", "SAND"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Oxygen! The blood carries it all around your body.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_sacs()], cam2=W(BOARD, .9),
      fx=[*O2("w:Oxygen!", "#{p}sc")], words=[("w:Oxygen!", "OXYGEN!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("gpark", GCAM("gpark", 1150), "Nose, windpipe, and lungs. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .4, 1.1, "pill", (.5, .34), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep17_short1", "title": "How Does Air Get Into Your Body? Gizmo Explains", "band": ("HOW DOES AIR", "GET IN?"), "thumb_text": "SNIFF!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "How does air get into your body? Let's find out!", part=1, q=True, tag="hook: air in", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_nose()], fx=[ON(0.3, "#{p}ns-in", "air arrows go into the nose and the mouth"), PULSE(1.0, "#{p}ns-in", 2, 1.03)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep17_short2", "title": "Why Do Your Lungs Get Bigger? Gizmo Explains", "band": ("WHY DO LUNGS", "GROW?"), "thumb_text": "BALLOONS!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "Why do your lungs get bigger? Let's find out!", part=2, q=True, tag="hook: bigger", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_bal()], fx=[ON(0.3, "#{p}bl-air", ""), FILL(0.4, "#{p}bl", 2.4)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep17_short3", "title": "Why Does Your Body Need Air? Gizmo Explains", "band": ("WHY DO WE", "NEED AIR?"), "thumb_text": "OXYGEN!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Why does your body need air? Let's find out!", part=3, q=True, tag="hook: need air", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_sacs()], fx=[ON(0.3, "#{p}sc-glow", ""), *O2(0.5, "#{p}sc")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep17": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(lambda p: A.chest(p, 1).replace(f'id="{p}-in" opacity="0"', f'id="{p}-in" opacity="1"'), 960, 560, .62)],
                "words": [("WHOOSH!", 1450, 260, 170, "sun")]},
    "gc_ep17_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.nose(p, 1), 960, 540, .75)],
                       "words": [("SNIFF!", 540, 1680, 240, "sun")]},
    "gc_ep17_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.balloons(p, 1), 960, 600, .9)],
                       "words": [("BALLOONS!", 540, 1680, 190, "sun")]},
    "gc_ep17_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.sacs(p), 960, 540, .75)],
                       "words": [("OXYGEN!", 540, 1680, 220, "sun")]},
}
