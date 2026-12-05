"""gc_ep12: "How Do Our Teeth Help Us?" - Gizmo Explains cartoon explainer (daily run, Dec 4 2026, session_014CFVfWs3E5FpSYmEtu5Pqq).
Gizmo (a robot with no teeth) hosts in his lab, at his bench, in the kitchen, in the music corner and in his bathroom ("beat" process).
Three parts, each cut whole into one Short: 1. biting and chewing: the front teeth (incisors) cut food like scissors, the pointy teeth (canines)
tear food, the big flat back teeth (molars) grind food, food is chewed into small pieces to get it ready to swallow; 2. talking and smiling:
with the lips and tongue, teeth help form words by controlling the air out of the mouth, we need teeth to talk and eat, teeth help us smile and
give the face its shape, enamel covers the tooth and is the hardest part of the body; 3. baby teeth and grown-up teeth: 20 baby teeth, they
start to come in at about 6 months, around 6 years they get wobbly and fall out to make way for grown-up teeth, 32 grown-up teeth by about 21,
brush twice a day for two minutes.

FACTS, read at the source on Dec 4 2026 (pages read in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [KH] KidsHealth (Nemours), "Mouth and Teeth" (kidshealth.org/CookChildrens/en/kids/teeth.html):
   "When we eat, our teeth tear, cut, and grind food in preparation for swallowing."   "You need teeth to talk and eat properly."
   "With the lips and tongue, teeth help form words by controlling airflow out of the mouth."
   "Incisors are the squarish, sharp-edged teeth in the front of the mouth that cut foods when we bite into them."
   "On either side of the incisors are the sharp canines."   "Behind the canines are the premolars, or bicuspids, which grind and mash foods."
   "The first set are 20 deciduous (pronounced: duh-SID-you-wus) teeth"   "They're replaced by a set of 32 permanent teeth, which are also called secondary or adult teeth."
   "They begin to develop before birth and begin to fall out when a child is around 6 years old."
   "Enamel, the hardest tissue in the body, covers the dentin and forms the outermost layer of the crown."
   "Brush your teeth twice a day for two minutes at a time."
 [ADA] American Dental Association, MouthHealthy "Eruption Charts" (mouthhealthy.org/all-topics-a-z/eruption-charts):
   "These differences enable teeth to work together to help you chew, speak and smile."   "They also help give your face its shape and form."
   "At birth people usually have 20 baby (primary) teeth, which start to come in (erupt) at about 6 months of age."
   "By age 21, all 32 of the permanent teeth have usually erupted."
 [BH] Better Health Channel (Victoria State Government), "Teeth development in children" (betterhealth.vic.gov.au/health/ConditionsAndTreatments/teeth-development-in-children):
   "The upper and lower incisors come together like a pair of scissors to cut the food."
   "Canines – the pointy teeth on both sides of the incisors in the upper and lower jaws; used to tear food."
   "Molars – these are larger than premolars towards the back of the mouth, with broad, flat surfaces that grind food."
   "From the age of about 6 years, deciduous teeth start to become 'wobbly' and fall out to make way for adult teeth."
 [COL] Colgate, "Why do kids lose their teeth" (colgate.com/en-us/oral-health/kids-oral-care/why-do-kids-lose-their-teeth):
   "A full set of primary teeth, or baby teeth, consists of 20 teeth"   "a full set of adult teeth, or permanent teeth, consists of 32 teeth"
 Said as: front teeth are called incisors, they cut food like scissors; the pointy teeth are canines, they tear food; the big flat teeth at the
 back are molars, they grind and mash food; teeth get food ready to swallow; with the lips and tongue, teeth help make words by controlling the
 air out of the mouth; we need teeth to talk and to eat; teeth help us smile and help give the face its shape; enamel covers the outside of a
 tooth; it is the hardest part of the whole body; kids have 20 baby teeth; they start to come in at about six months; at about six years old
 baby teeth get wobbly and fall out to make way for grown-up teeth; grown-ups have 32 teeth (by about 21); brush twice a day, two minutes each time.
 Not said: anything about cavities, sugar, toothpaste, fluoride or dentists' tools; that the grown-up tooth pushes the baby tooth out (no page
 read today says it); the premolars by name (said inside "the back teeth"); wisdom teeth; pulling a loose tooth.
 Pictures that are ours, not facts: the mouth seen from the front with ten teeth per row (a drawing, not a count), the grown-up tooth drawn in
 the gum under the baby tooth, the tooth cut open, the air puffs at the mouth's sides, the drawn child.
 Safe: nothing a child could copy unsafely: the things to do are smiling, pretending to chew, touching the top teeth with the tongue and saying
 "three", counting teeth with the tongue, pretending to brush. Nobody wiggles or pulls a tooth.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep07 as A7      # registers gkitchen
import art_gc_ep08 as A8      # registers gmusic
import art_gc_ep12 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: KidsHealth from Nemours (Mouth and Teeth), the American Dental Association's MouthHealthy (Eruption Charts), "
       "Better Health Channel (Teeth development in children), Colgate (Why do kids lose their teeth).")
EP = {"id": "gc_ep12", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Our Teeth Help Us? Gizmo Explains", "thumb_text": "CRUNCH!", "series": "Gizmo Explains",
      "description": ("How do our teeth help us? Gizmo the robot has no teeth, so he finds out what ours can do: the front teeth cut food like "
                      "scissors, the pointy teeth tear it and the big back teeth grind it, so food is ready to swallow. A gentle science lesson "
                      "for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that teeth help us talk and smile, that enamel is the hardest part of the body, that children have 20 baby "
                      "teeth that get wobbly and fall out at about six years old to make way for 32 grown-up teeth, and that we brush our "
                      "teeth twice a day for two minutes.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do teeth help us", "teeth for kids", "baby teeth", "grown up teeth", "why do baby teeth fall out", "types of teeth",
               "incisors canines molars", "brushing teeth for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
MX, MY, MS = 470, 930, .6        # the music corner: on the rug
SX, SY, SS = 470, 930, .6        # the bathroom: left of the sink
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gmusic": [("gizmo", "gizmo", MX, MY, MS)],
          "gsink": [("gizmo", "gizmo", SX, SY, SS)],
          "gkitchen": [("gizmo", "gizmo", 300, 900, .5)], **GZ_INTRO_STAGES}     # never in the picture (hidden in every gkitchen shot)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


_gq = WV("gmusic", ["gizmo"], floor=.72, top=.42); GQ = (_gq[0], _gq[1] - 160, _gq[2])      # question 5 in 9:16: Gizmo lower, under the signs


# ------------------------------------------------------------------ moves
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def FADE(at, a, b, d=.4, what="it changes"):
    return [("to", at, a, {"opacity": 0, "duration": d}, what), ("to", at, b, {"opacity": 1, "duration": d}, "")]
def CHEW(at, n=6, what="Gizmo pretends to chew"):
    return ("fromto", at, "#{p}gizmo-jaw", {"opacity": 0}, {"opacity": 1, "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "none"}, what)
def BRUSH(at, n=6, what="Gizmo pretends to brush his teeth"):
    kr = [{"rotation": r, "svgOrigin": "120 120", "duration": .18} for _ in range(n) for r in (-70, -55)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, what)
def WIGGLE(at, sel, n=4, what="the baby tooth wobbles"):
    return ("fromto", at, sel + "-baby", {"rotation": -7, "svgOrigin": "0 -40"}, {"rotation": 7, "svgOrigin": "0 -40", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def SPIN(at, sel, d=3.0, what="the timer's hand goes round"):
    return ("fromto", at, sel + "-hand", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 360, "svgOrigin": "0 0", "duration": d, "ease": "none"}, what)
def TEAR(at, sel, what="a piece of bread tears off"):
    return ("to", at, sel + "-piece", {"x": "+=150", "y": "-=60", "rotation": 14, "svgOrigin": "60 120", "duration": .6, "ease": "back.out(2)"}, what)
def BOB(at, name, dy=-40, d=1.2, what="it bobs up"):
    return ("to", at, "#{p}" + name + "_w", {"y": f"+={dy}" if dy > 0 else f"-={-dy}", "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, what)


# ------------------------------------------------------------------ cameras, props
# the kitchen counter (top at y 760): Gizmo is never in the picture
KIT = (960, 560, 1150); KITP = (960, 600, 1300)
def kapple(): return prop("ka", A.apple, 960, 560, .7, p=(960, 640, .62))
def kbread(): return prop("kb", A.bread, 900, 540, .75, p=(900, 640, .62))
def kchunks(): return prop("kc", A.chunks, 960, 640, .8, p=(960, 690, .7))

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 560, 1500)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_mouth(name="mo"): return prop(name, A.mouth, 960, 640, .62, p=(960, 720, .48))
def b_trio(): return prop("tr", A.trio, 960, 600, .8, p=(960, 700, .62))
def b_tooth(): return prop("tc", A.toothcut, 960, 620, .62, p=(960, 720, .5))
def b_rows20(): return prop("r20", A.rows20, 960, 600, .6, p=(960, 800, .62))
def b_rows32(): return prop("r32", A.rows32, 960, 580, .75, p=(960, 690, .6))
def b_wob(): return prop("wb", A.wobble, 960, 600, .75, p=(960, 690, .7))
def b_kid(name="kd"): return prop(name, A.kidsmile, 960, 860, .9, p=(960, 900, .85))
def b_timer(): return prop("tm", A.timer, 960, 620, .9, p=(960, 720, .8))
def b_brush(): return prop("bb", A.brush, 960, 640, .9, p=(960, 720, .75))
BCLOSE = (960, 650, 1150); BCLOSEP = (960, 690, 1300)       # close on a board picture

# the bathroom: a toothbrush in Gizmo's view by the sink
SINK = (960, 560, 1920); SINKP = (700, 600, 1700)
def sbrush(): return prop("sb", A.brush, 1080, 505, .4, p=(1000, 505, .36))      # lying on the sink rim

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gkitchen", KIT, "How do our teeth help us? Listen. Crunch! A big bite of apple!", q=True, tag="hook: the apple bite", pcam=KITP, hide=["gizmo"], props=[kapple()], cam2=W(KIT, .92),
      fx=[BOB(0.3, "ka", -30, .8), ON("w:Crunch!", "#{p}ka-bite", "a bite is taken out of the apple")], words=[("w:Crunch!", "CRUNCH!", .78, .22, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Teeth bite, they chew, and they even help us talk!", tag="hook: teeth", pcam=PBOARD, props=[b_mouth()], cam2=W(BOARD, .9),
      fx=[ON("w:bite,", "#{p}mo-inc", "the front teeth light up"), ON("w:chew,", "#{p}mo-mol", "the back teeth light up"), ON("w:talk!", "#{p}mo-air", "air puffs out")],
      words=[("w:Teeth", "TEETH!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. I'm a robot, so I have no teeth. Let's find out what yours can do!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, smile makers!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we find out how teeth bite and chew, how they help us talk, and how they grow!", tag="today", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .86),
      fx=[PULSE("w:bite", "#{p}tr-i", 1, 1.05), PULSE("w:chew,", "#{p}tr-m", 1, 1.05), PULSE("w:grow!", "#{p}tr-c", 1, 1.05)], words=[("w:grow!", "LET'S GO!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 1: biting and chewing
    S("paper_gz", BOARD, "Here is a mouth with lots of teeth. Each kind of tooth has its own job!", part=1, trans="iris", tag="mouth", pcam=PBOARD, props=[b_mouth()], cam2=W(BOARD, .9),
      fx=[PULSE("w:teeth.", "#{p}mo", 1, 1.03), ON("w:kind", "#{p}mo-inc", ""), ON("w:own", "#{p}mo-can", ""), ON("w:job!", "#{p}mo-mol", "every kind of tooth lights up")],
      words=[("w:job!", "JOBS!", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    S("gkitchen", (960, 560, 1500), "Which teeth take the first bite of an apple? Front teeth, or back teeth?", part=1, q=True, tag="question 1", pause=3.2, pcam=(960, 560, 1700),
      cam2=(960, 560, 1800), pcam2=(960, 560, 1980), hide=["gizmo"], props=[prop("ka", A.apple, 960, 620, .6, p=(960, 700, .55))],
      fx=[BOB(0.3, "ka", -30, 1.0), ("signs", "w:Front", ["FRONT", "BACK"], 0, "wait:2.0")]),
    S("paper_gz", BCLOSE, "Front teeth! They are called incisors. They cut food, like scissors.", part=1, tag="incisors", pcam=BCLOSEP, cam2=W(BCLOSE, .9), pcam2=W(BCLOSEP, .92), props=[b_mouth()],
      fx=[ON("w:Front", "#{p}mo-inc", "the front teeth light up"), PULSE("w:cut", "#{p}mo-inc", 2, 1.03)], words=[("w:scissors.", "SCISSORS!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("glab", (GX, 640, 1400), "Show me your front teeth, with a big smile! Cheese!", part=1, q=True, tag="smile", pause=2.2, pcam=GP("glab"),
      fx=[HOP("w:smile!"), ("to", "w:Cheese!", "#{p}gizmo-body", {"scale": 1.06, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 3}, "Gizmo grins")],
      words=[("w:Cheese!", "CHEESE!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, .94), "Next to them are pointy teeth. They are called canines.", part=1, trans="iris", tag="canines", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_trio()],
      fx=[ON("w:pointy", "#{p}tr-cg", "the pointy tooth glows"), PULSE("w:canines.", "#{p}tr-c", 2, 1.05)], words=[("w:pointy", "POINTY!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What do the pointy teeth do? Tear food, or blow bubbles?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_trio()],
      fx=[SETON("#{p}tr-cg"), ("signs", "w:Tear", ["TEAR", "BUBBLES"], 0, "wait:2.0")]),
    S("gkitchen", KIT, "Tear food! Canines help tear food, like a bite of bread.", part=1, tag="tear", pcam=KITP, hide=["gizmo"], props=[kbread()], cam2=W(KIT, .92),
      fx=[TEAR("w:bread.", "#{p}kb")], words=[("w:Tear", "TEAR!", .22, .22, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", W(BOARD, .94), "Way at the back are big, flat teeth. They are called molars.", part=1, trans="iris", tag="molars", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_trio()],
      fx=[ON("w:back", "#{p}tr-mg", "the back tooth glows"), PULSE("w:molars.", "#{p}tr-m", 2, 1.05)], words=[("w:flat", "FLAT!", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Do molars grind and mash food, or cut it like scissors?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_trio()],
      fx=[SETON("#{p}tr-mg"), ("signs", "w:grind", ["MASH", "CUT"], 0, "wait:2.0")]),
    S("gkitchen", KIT, "Grind and mash! Molars grind food, into tiny pieces.", part=1, tag="grind", pcam=KITP, hide=["gizmo"], props=[kchunks()], cam2=W(KIT, .92),
      fx=FADE("w:tiny", "#{p}kc-big", "#{p}kc-small", .5, "the big piece becomes tiny pieces"), words=[("w:Grind", "MASH!", .5, .2, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Pretend to chew, like this. Chew, chew, chew!", part=1, q=True, tag="chew", pause=2.2, pcam=GP("glab"),
      fx=[CHEW("w:chew,:1", 6), HOP("w:chew!")], words=[("w:chew,:1", "CHEW!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QBIG, "Why do we chew food into tiny pieces? To swallow it, or to make it fly?", part=1, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[prop("kc", A.chunks, 960, 700, .8, p=(960, 760, .7))], fx=[SETON("#{p}kc-small"), OFF("#{p}kc-big"), ("signs", "w:swallow", ["SWALLOW", "FLY"], 0, "wait:2.0")]),
    S("gkitchen", KIT, "To swallow it! Teeth get our food ready to swallow.", part=1, tag="swallow", pcam=KITP, hide=["gizmo"], props=[kapple()], cam2=W(KIT, .92),
      fx=[SETON("#{p}ka-bite"), BOB(0.3, "ka", -30, .9)], words=[("w:ready", "READY!", .78, .22, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Cut, tear, and grind!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:Cut,"), HOP("w:tear,"), HOP("w:grind!")],
      words=[("w:grind!", "GRIND!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Front teeth cut, and back teeth grind. But teeth can do more! Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_mouth()],
      fx=[ON("w:Front", "#{p}mo-inc", ""), ON("w:back", "#{p}mo-mol", "")], words=[("w:more!", "MORE?", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 2: talking, smiling, enamel
    S("gmusic", GCAM("gmusic", 1300), "Teeth help us talk, too! Together with your lips and tongue, they help make words.", part=2, trans="iris", tag="talk", pcam=GP("gmusic"),
      fx=[WAVE("w:talk,", 2), HOP("w:words.")], words=[("w:talk,", "TALK!", .8, .3, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Teeth help control the air that comes out of your mouth, to make sounds.", part=2, tag="air", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_mouth()],
      fx=[ON("w:air", "#{p}mo-air", "puffs of air come out"), PULSE("w:sounds.", "#{p}mo-air", 2, 1.05)], words=[("w:air", "AIR!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BCLOSE, "Try this. Touch your top teeth with your tongue, and say, three!", part=2, q=True, tag="say three", pause=2.0, pcam=BCLOSEP, cam2=W(BCLOSE, .92), pcam2=W(BCLOSEP, .94), props=[b_mouth()],
      fx=[ON("w:tongue,", "#{p}mo-tip", "the tongue touches the top teeth"), ON("w:three!", "#{p}mo-air", "")], words=[("w:three!", "THREE!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("gmusic", (900, 600, 1600), "Do teeth help us talk? Yes, or no?", part=2, q=True, tag="question 5", pause=3.2, pcam=GQ, cam2=(900, 600, 1900), pcam2=W(GQ, 1.15),
      fx=[HOP("w:talk?"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Yes! We need our teeth to talk, and to eat.", part=2, tag="need teeth", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_mouth()],
      fx=[SETON("#{p}mo-air"), ON("w:eat.", "#{p}mo-mol", "")], words=[("w:Yes!", "YES!", .5, .14, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Teeth help us smile, too. Look at this big smile!", part=2, trans="iris", tag="smile", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_kid()],
      fx=[ON("w:smile,", "#{p}kd-shine", "the smile sparkles"), BOB("w:Look", "kd", -30, .8)], words=[("w:smile,", "SMILE!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What else do teeth help give your face? Its shape, or a new color?", part=2, q=True, tag="question shape", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_kid("kq")],
      fx=[SETON("#{p}kq-shine"), BOB(0.4, "kq", -30, 1.0), ("signs", "w:shape,", ["SHAPE", "COLOR"], 0, "wait:2.0")]),
    S("gmusic", (900, 600, 1600), "Its shape! Teeth help give your face its shape.", part=2, tag="face shape", pcam=GP("gmusic"), cam2=W((900, 600, 1600), .9),
      fx=[HOP("w:shape!"), ("to", "w:face", "#{p}gizmo-body", {"scale": 1.06, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 3}, "Gizmo grins")],
      words=[("w:shape!", "SHAPE!", .8, .3, 1.1, "sun", (.5, .36), .9)]),
    S("gmusic", GCAM("gmusic", 1300), "Give me your biggest smile, friends!", part=2, q=True, tag="big smile", pause=2.0, pcam=GPL("gmusic"),
      fx=WIDEARMS("w:biggest", 1.6) + [HOP("w:friends!")], words=[("w:smile,", "BIG SMILE!", .78, .3, .95, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "Now, let's look inside one tooth. The outside is covered in enamel.", part=2, trans="iris", tag="enamel", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tooth()],
      fx=[PULSE("w:inside", "#{p}tc", 1, 1.03), ON("w:enamel.", "#{p}tc-eg", "the enamel glows")], words=[("w:enamel.", "ENAMEL!", .78, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Is enamel soft, like a pillow, or very, very hard?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_tooth()],
      fx=[SETON("#{p}tc-eg"), ("signs", "w:soft,", ["SOFT", "HARD"], 1, "wait:2.0")]),
    S("gbench", (900, 560, 1500), "Very hard! Enamel is the hardest part of your whole body!", part=2, tag="hardest", pcam=GPL("gbench"), props=[prop("tc", A.toothcut, 1350, 520, .42, p=(800, 640, .28))],
      fx=[SETON("#{p}tc-eg"), PULSE("w:hardest", "#{p}tc", 2, 1.05), HOP("w:body!")], words=[("w:hardest", "HARDEST!", .22, .2, 1.0, "sun", (.5, .36), .8)]),
    S("paper_gz", QBIG, "Which is harder? Your enamel, or your hair?", part=2, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_kid("kq")],
      fx=[BOB(0.4, "kq", -30, 1.0), ("signs", "w:enamel,", ["ENAMEL", "HAIR"], 0, "wait:2.0")]),
    S("glab", (GX, 640, 1400), "Enamel! It covers the outside of every tooth.", part=2, tag="enamel answer", pcam=GP("glab"), props=[prop("tc", A.toothcut, 1180, 560, .42, p=(930, 520, .22))],
      fx=[SETON("#{p}tc-eg"), PULSE("w:covers", "#{p}tc", 2, 1.05), HOP("w:Enamel!")], words=[("w:Enamel!", "ENAMEL!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Teeth help us talk, and smile!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:talk,"), HOP("w:smile!")],
      words=[("w:smile!", "SMILE!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Teeth chew, talk, and smile. But how do teeth grow? Let's find out!", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_kid()],
      fx=[ON("w:smile.", "#{p}kd-shine", "")], words=[("w:grow?", "GROW?", .82, .14, 1.1, "sun", (.5, .34), .9)]),
    # ---------------------------------------------------------------- PART 3: baby teeth and grown-up teeth, brushing
    S("paper_gz", BOARD, "When you are little, you have baby teeth. They start to come in when a baby is about six months old.", part=3, trans="iris", tag="baby teeth", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_rows20()],
      fx=[PULSE("w:baby", "#{p}r20", 1, 1.04)], words=[("w:baby:1", "BABY TEETH!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "How many baby teeth do children have? Ten, or twenty?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_rows20()],
      fx=[("signs", "w:Ten,", ["10", "20"], 1, "wait:2.0")]),
    S("paper_gz", (960, 600, 1300), "Twenty! A full set of baby teeth is twenty teeth.", part=3, tag="twenty", pcam=(960, 640, 1500), cam2=(960, 600, 1200), pcam2=(960, 640, 1420), props=[prop("r20", A.rows20, 960, 600, .6, p=(960, 880, .45))],
      fx=[("count", "w:full", 20, 2.0, {"x": 1480, "y": 600})], words=[("w:Twenty!", "20!", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "At about six years old, baby teeth start to get wobbly, and fall out.", part=3, trans="iris", tag="wobbly", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_kid()],
      fx=[BOB("w:six", "kd", -30, .8), ON("w:fall", "#{p}kd-gap", "a front tooth is gone: a gap")], words=[("w:wobbly,", "WOBBLY!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", W(BOARD, .94), "Look! They fall out to make way for the grown-up teeth!", part=3, tag="make way", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_wob()],
      fx=[WIGGLE(0.2, "#{p}wb", 4), ("to", "w:make", "#{p}wb-baby", {"opacity": 0, "y": "-=60", "duration": .5}, "the baby tooth comes out"),
          ("to", "w:grown-up", "#{p}wb-adult", {"y": "-=260", "duration": 1.4, "ease": "power1.out"}, "the grown-up tooth comes up")],
      words=[("w:grown-up", "GROWN-UP!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("gmusic", GCAM("gmusic", 1300), "Can you count your teeth with your tongue? One, two, three!", part=3, q=True, tag="count teeth", pause=2.0, pcam=GPL("gmusic"),
      fx=[HOP("w:One,"), HOP("w:two,"), HOP("w:three!")], words=[("w:count", "COUNT!", .8, .3, 1.0, "sun", (.5, .67), .85)]),
    S("paper_gz", QBIG, "Do grown-ups have more teeth than children, or fewer?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_rows20()],
      fx=[PULSE(0.4, "#{p}r20", 1, 1.04), ("signs", "w:more", ["MORE", "FEWER"], 0, "wait:2.0")]),
    S("gsink", SINK, "More! By about twenty one, grown-ups have thirty two teeth.", part=3, tag="thirty two", pcam=SINKP, cam2=W(SINK, .94), props=[prop("r32", A.rows32, 1180, 230, .36, p=(980, 300, .3))],
      fx=[HOP("w:More!"), ("count", "w:thirty", 32, 1.6, {"x": 1180, "y": 470})], words=[("w:More!", "32!", .2, .2, 1.1, "sun", (.74, .6), .9)]),
    S("gsink", GCAM("gsink", 1300), "Teeth work hard every day, so we take good care of them, with a toothbrush!", part=3, tag="care", pcam=GP("gsink"), props=[sbrush()],
      fx=[WAVE("w:Teeth", 2), BOB("w:care", "sb", -30, .8)], words=[("w:care", "CARE!", .8, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QBIG, "How many times a day do we brush our teeth? Two times, or one time?", part=3, q=True, tag="question 10", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_brush()],
      fx=[BOB(0.4, "bb", -30, 1.0), ("signs", "w:Two", ["TWO", "ONE"], 0, "wait:2.0")]),
    S("gsink", SINK, "Two times! Brush your teeth twice a day.", part=3, tag="twice", pcam=SINKP, cam2=W(SINK, .94), props=[sbrush()],
      fx=[ON("w:Brush", "#{p}sb-foam", "foam on the brush"), BRUSH("w:Brush", 5)], words=[("w:Two", "TWICE!", .2, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "And for how long? Two whole minutes, each time!", part=3, trans="iris", tag="two minutes", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_timer()],
      fx=[SPIN("w:how", "#{p}tm", 2.6)], words=[("w:minutes,", "2 MINUTES!", .5, .12, .95, "sun", (.5, .34), .8)]),
    S("glab", (GX, 640, 1400), "Pretend to brush your teeth. Brush, brush, brush!", part=3, q=True, tag="brush", pause=2.0, pcam=GP("glab"),
      fx=[BRUSH("w:Pretend", 8), HOP("w:brush!")], words=[("w:Brush,", "BRUSH!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Baby teeth, grown-up teeth!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:Baby"), HOP("w:grown-up")],
      words=[("w:grown-up", "GROWN-UP!", .78, .62, .85, "sun", (.5, .36), .7)]),
    S("paper_gz", BOARD, "Teeth bite and chew, help us talk, and come in two sets. That is how teeth help us!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_mouth()],
      fx=[ON("w:bite", "#{p}mo-inc", ""), ON("w:chew,", "#{p}mo-mol", ""), ON("w:talk,", "#{p}mo-air", "")], words=[("w:how", "THAT'S HOW!", .5, .14, .95, "sun", (.5, .34), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "Which teeth cut food, like scissors? Front teeth, or back teeth?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_mouth()],
      fx=[ON(0.5, "#{p}mo-inc", ""), ("signs", "w:Front", ["FRONT", "BACK"], 0, "wait:2.0")]),
    S("gkitchen", KIT, "Front teeth! The incisors cut, and take the first bite.", part=4, tag="quiz 1 answer", pcam=KITP, hide=["gizmo"], props=[kapple()], cam2=W(KIT, .92),
      fx=[ON("w:bite.", "#{p}ka-bite", "a bite comes out of the apple"), BOB(0.3, "ka", -30, .8)], words=[("w:Front", "FRONT!", .78, .22, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "What is the hardest part of your body? Enamel, or your nose?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_tooth()],
      fx=[("signs", "w:Enamel,", ["ENAMEL", "NOSE"], 0, "wait:2.0")]),
    S("gbench", (900, 560, 1500), "Enamel! It covers your teeth.", part=4, tag="quiz 2 answer", pcam=GPL("gbench"), props=[prop("tc", A.toothcut, 1350, 520, .42, p=(800, 640, .28))],
      fx=[ON("w:Enamel!", "#{p}tc-eg", "the enamel glows"), HOP("w:teeth.")], words=[("w:Enamel!", "ENAMEL!", .22, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QBIG, "How many baby teeth do children have? Twenty, or one hundred?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_rows20()],
      fx=[("signs", "w:Twenty,", ["20", "100"], 0, "wait:2.0")]),
    S("gsink", SINK, "Twenty! And later, thirty two grown-up teeth.", part=4, tag="quiz 3 answer", pcam=SINKP, cam2=W(SINK, .94), props=[prop("r20", A.rows20, 1180, 230, .4, p=(980, 300, .34))],
      fx=[HOP("w:Twenty!"), PULSE("w:later,", "#{p}r20", 2, 1.05)], words=[("w:Twenty!", "20!", .2, .2, 1.1, "sun", (.5, .62), .9)]),
    S("gsink", GCAM("gsink", 1300), "Bite, chew, talk, and smile. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gsink"), props=[sbrush()],
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .62), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gpark", "gsink", "gmusic") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out (Gizmo at the edge)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep12_short1", "title": "Which Teeth Bite and Which Chew? Gizmo Explains", "band": ("WHICH TEETH", "BITE?"), "thumb_text": "SCISSORS!", "part": 1,
     "extra_first": [S("gkitchen", KIT, "Which teeth bite, and which teeth chew? Let's find out!", part=1, q=True, tag="hook: bite and chew", pcam=KITP, who="gizmo", pcam2=W(KITP, 1.04),
                       cam2=W(KIT, .92), hide=["gizmo"], props=[kapple()], fx=[BOB(0.3, "ka", -30, .8), ON("w:bite,", "#{p}ka-bite", "a bite comes out of the apple")],
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep12_short2", "title": "How Do Teeth Help Us Talk? Gizmo Explains", "band": ("TEETH HELP", "US TALK?"), "thumb_text": "HARDEST!", "part": 2,
     "extra_first": [S("paper_gz", BCLOSE, "How do teeth help us talk? Listen to the air!", part=2, q=True, tag="hook: talk", pcam=BCLOSEP, who="gizmo", pcam2=W(BCLOSEP, .94),
                       cam2=W(BCLOSE, .92), props=[b_mouth()], fx=[ON(0.6, "#{p}mo-air", "puffs of air come out"), PULSE(1.2, "#{p}mo-air", 2, 1.05)],
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep12_short3", "title": "Why Do Baby Teeth Fall Out? Gizmo Explains", "band": ("WHY DO BABY", "TEETH GO?"), "thumb_text": "WOBBLY!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Why do baby teeth fall out? Let's find out!", part=3, q=True, tag="hook: baby teeth", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .96), props=[b_wob()], fx=[WIGGLE(0.3, "#{p}wb", 5)], words=[(0.4, "?", .2, .16, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
def _on(fn, part):
    return lambda p: fn(p).replace('id="' + p + '-' + part + '" opacity="0"', 'id="' + p + '-' + part + '" opacity="1"')
THUMBS = {
    "gc_ep12": {"place": "gkitchen", "cam": (960, 520, 1150), "actors": [],
                "props": [(_on(A.apple, "bite"), 820, 520, .95)],
                "words": [("CRUNCH!", 1400, 800, 170, "sun")]},
    "gc_ep12_short1": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(_on(A.trio, "ig"), 960, 640, .7)],
                       "words": [("SCISSORS!", 540, 1620, 170, "sun")]},
    "gc_ep12_short2": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(_on(A.toothcut, "eg"), 960, 680, .8)],
                       "words": [("HARDEST!", 540, 1620, 180, "sun")]},
    "gc_ep12_short3": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.wobble, 960, 600, .9)],
                       "words": [("WOBBLY!", 540, 1620, 200, "sun")]},
}
