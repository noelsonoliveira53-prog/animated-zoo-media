"""zc_ep32: "What Do Hedgehogs Eat at Night?" - Night forest week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: Hazel's nose
sniffing in the night leaves, a beetle crossing in front of her: "What do hedgehogs eat at night?", and the first answer-sign question inside the
first 15 s ("What is under the leaves? A beetle, or a cookie?"). Milo says his name after the hook; the main intro right after the hook and again as
the last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("three snack secrets"), each cut whole into one Short:
1. night and nose: hedgehogs sleep in the day and come out at night to find food; her eyes are not very good, but her nose is super; she stops and
   sniffs the air; she pushes her nose into the leaves to find bugs; her good ears hear the bugs too,
2. crunchy bugs: under the log, a beetle: hedgehogs eat lots of beetles; on a leaf, a caterpillar: hedgehogs eat caterpillars too; earwigs are a
   yummy treat for a hedgehog,
3. worms and more: a worm comes up out of the ground: worms are an important food for hedgehogs; they eat millipedes too; Hazel snuffles and snorts
   as she looks for food; she walks a long way in one night to find her snacks.
Quiz, recap, goodbye to Hazel (no "Bye-bye"), the like-and-subscribe line, the intro.
za_ep17 (live adventure, "How Does Hazel Find Snacks at Night?") told a story about Hazel's snack hunt with her nose; this lesson is about WHAT she
eats (beetles, caterpillars, earwigs, worms, millipedes), with the nose as part 1. zc_ep20 (spines), zc_ep22 (hibernation), zc_ep28 (swim, climb, run)
are not repeated; zc_ep28's "up to 2 km in one night" comes back only as "a long, long way" with no number.

FACTS, read at the source on Dec 6 2026, about 2:25 AM ET (pages read by the session's page reader, which quoted these verbatim; quotes from
non-preapproved pages are capped at 125 characters, so long sentences are quoted as exact fragments):
 [WT] Woodland Trust, "What Do Hedgehogs Eat? How to Feed Them" (woodlandtrust.org.uk/blog/2024/03/what-hedgehogs-eat): "Nocturnal hedgehogs snuffle
   through the undergrowth in woodland, farmland, parks and gardens to hunt their prey"   "Insects and other invertebrates are the hedgehog's main natural
   food source."   list: "beetles", "earwigs", "caterpillars", "earthworms", "slugs", "millipedes", "fly larvae."   "Worms are an important food source for
   hedgehogs."   "use their keen sense of smell and hearing to catch anything they disturb"   "An individual can range over a mile in one evening"
 [BR] Britannica, "Hedgehog (subfamily Erinaceinae)": "Hedgehogs are primarily nocturnal"   "Hedgehogs shelter by day beneath vegetation"   "Hedgehogs use
   their acute sense of smell to locate food"   "as they root around in leaf litter and among plant roots."   "and stop frequently to sniff the air."
   "Although the eyes are large, vision is poor."   "They snuffle and snort while foraging"
 [PI] Pro Igel e.V., "Biology" (pro-igel.de/biology/?lang=en): "Hedgehogs are crepuscular and nocturnal hibernating insectivores."   "The hedgehogs' main diet
   consists of carabid beetles, earthworms and moth caterpillars."   "They consider earwigs to be a delicacy"   "They also eat snails, slugs, centipedes,
   millipedes, spiders and other invertebrates."   "Hedgehogs find their food and others of their kind with their excellent sense of smell."   "Their
   hearing is also very acute"   "Their eyesight, however, is not very good."
 [WO] Wildlife Online, "European Hedgehog Diet & Feeding Behaviour - Diet Composition" (stored copy of Dec 3 2026): "adult beetles, earwigs ... and
   earthworms" "seem to form the bulk of the diet by volume"   "hedgehogs seem to specialise in beetles"   "Caterpillars ... are often eaten"
   "Earthworms are important prey"   "millipedes are a common dietary component"
 [BC] Butterfly Conservation, "Hedgehogs need butterflies and moths": "caterpillars, beetles and earthworms are much more important."   "74% had beetles in
   their diet, 49% had moth and butterfly caterpillars in their diet and 34% had earthworms"
 Also read (Wildlife Online "Introduction"): insect-eating predators; nothing else taken from it.
 Said as: hedgehogs sleep in the day and come out at night to find food [BR, PI, WT]; her eyes are not very good [PI, BR "vision is poor"], her nose is
 super [WT keen, BR acute, PI excellent sense of smell]; she stops and sniffs the air [BR]; she pushes her nose into the leaves to find bugs [BR "root
 around in leaf litter"]; her good ears hear the bugs too [WT smell and hearing, PI hearing very acute]; hedgehogs eat lots of beetles [WO, PI, BC 74%];
 caterpillars too [WT, PI, WO, BC]; earwigs are a yummy treat [PI "a delicacy", WT, WO]; worms are an important food for hedgehogs [WT, WO, PI, BC]; they
 eat millipedes too [WT, PI, WO]; they snuffle and snort as they look for food [BR, WT "snuffle"]; they walk a long, long way in one night [WT "over a
 mile in one evening"].
 Read but NOT said: slugs and snails (a small part of the diet, BC), spiders and scorpions, bird eggs and nestlings, carrion, fallen fruit and berries
 (the sources disagree: WT/BR say fallen fruit, PI says "do not eat fruit or vegetables"), every percentage, "a mile", ultrasound, milk and water dishes.
 Kid safety: the food is drawn without faces; nobody is hurt, scared, lost or hungry; Hazel's snacks simply disappear on "munch"; no child is told to
 eat or touch a bug or to go out at night. Copy-me moves: wiggling the nose, cupping a hand by the ear, wiggling like a caterpillar, pretending to
 munch, wiggling the fingers like little legs, a snuffle sound.
 Hazel is a girl (za_ep17, zc_ep20, zc_ep22, zc_ep28).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep17 as A17     # Hazel's PT/BOX, the night places (leafwood, darkwood, logglade, dusk_wood), sniff, crunch, leafpile, biglog, skycard
import art_za_ep29            # the starhill place (read only)
import art_zc_ep28 as A28     # nightpath, PATH_PTS (read only)
import art_zc_ep32 as A       # the faceless snacks, wormhole, greenleaf, sensecard, snuffle
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep32", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "What Do Hedgehogs Eat at Night?", "thumb_text": "SNIFF SNIFF!", "series": "Animal Facts with Milo",
      "description": ("What do hedgehogs eat at night? Follow Hazel the hedgehog's nose on a night-time snack hunt with Milo the bluebird! A gentle animal "
                      "lesson for ages 2-6 with questions to answer, snacks to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that hedgehogs sleep in the day and come out at night to find food; that their eyes are not very good but their "
                      "noses are super, so they sniff the air and push their noses into the leaves, and their good ears hear the bugs too; that "
                      "hedgehogs eat lots of beetles, and caterpillars too, and earwigs are a yummy treat; and that worms are an important food for "
                      "hedgehogs, they eat millipedes too, they snuffle and snort as they look for food, and they walk a long way in one night.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nWoodland Trust (What Do Hedgehogs Eat?); Britannica (Hedgehog); Pro Igel (Hedgehog biology); "
                      "Wildlife Online (European Hedgehog Diet: Diet Composition); Butterfly Conservation (Hedgehogs need butterflies and moths)."),
      "tags": ["what do hedgehogs eat", "hedgehog food", "hedgehog facts for kids", "hedgehog", "nocturnal animals for kids", "forest animals for kids",
               "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

HZ = lambda x, y, s=1.0, f=False: ("hazel", "hedgehog", x, y, s, f)
STAGES = {
    "leafwood": [HZ(560, 950)],
    "dusk_wood": [HZ(760, 935)],
    "darkwood": [HZ(900, 945)],
    "logglade": [HZ(1500, 940, 1.0, True)],
    "starhill": [HZ(700, 945)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%, IMPROVE Dec 5)
QU = lambda c, dy=-40: (c[0], c[1] + dy, round(c[2] * 1.1))  # a question view: a little wider and higher, room for the two signs on top

# ------------------------------------------------------------------ cameras: the leafy path (Hazel at 560, nose at 848, 870; a snack at about 1000)
LW = (780, 790, 1300); LWP = (790, 640, 1700)
LN = (900, 830, 940); LNP = (880, 740, 1300)                # Hazel's face, her nose and the snack in front of it
LQ = QU(LW); LQP = (790, 520, 1900)
# ------------------------------------------------------------------ cameras: the edge of the wood at dusk (Hazel at 760, her nest at 330 in the backdrop)
DW = (760, 760, 1500); DWP = (700, 620, 1800)
# ------------------------------------------------------------------ cameras: under the tall trees (Hazel at 900)
DK = (980, 790, 1300); DKP = (980, 640, 1700)
DKN = (1100, 840, 900); DKNP = (1060, 740, 1300)
DKQ = QU(DK); DKQP = (960, 600, 1500)
# ------------------------------------------------------------------ cameras: the clearing with the big log (Hazel at 1500 facing left, the log at 700)
LOGX = 700
LG = (1120, 760, 1500); LGP = (1300, 620, 1800)
LGQ = QU(LG); LGQP = (1300, 500, 2000)
LGN = (1200, 800, 1200); LGNP = (1240, 720, 1400)
# ------------------------------------------------------------------ cameras: the starry hill (Hazel at 700, the worm hole at 1160)
HX = 1160
SH = (930, 770, 1400); SHP = (940, 640, 1760)
SHQ = QU(SH); SHQP = (940, 520, 1960)
SHN = (1060, 830, 950); SHNP = (1080, 740, 1300)
# ------------------------------------------------------------------ boards (paper)
BRD = (960, 600, 1800); BRDP = (960, 760, 1900)
BRDQ = (960, 560, 1900); BRDQP = (960, 640, 2050)


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def SNIFF(at, n=3, who="hazel"): return ("to", at, f"#{{p}}{who}-neck", {"rotation": -6, "svgOrigin": "90 -110", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the hedgehog sniffs")
def NOSEUP(at, d=1.6, who="hazel"): return ("to", at, f"#{{p}}{who}-neck", {"rotation": -14, "svgOrigin": "90 -110", "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": d, "ease": "sine.inOut"}, "she lifts her nose and sniffs the air")
def NOSEDOWN(at, n=2, who="hazel"): return ("to", at, f"#{{p}}{who}-neck", {"rotation": 10, "svgOrigin": "90 -110", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "she pushes her nose down")
def MUNCH(at, sel, who="hazel"):
    return [NOSEDOWN(at, 1, who), ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .1, "yoyo": True, "repeat": 3, "delay": .2}, "she munches"),
            ("to", at, sel, {"opacity": 0, "scale": .4, "transformOrigin": "50% 100%", "duration": .3, "delay": .35}, "the snack is gone")]
def STEP(at, dx, d=.8, who="hazel"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} trots along")
def BOUNCE(at, d=.8, who="hazel"): return ("to", at, f"#{{p}}{who}", {"y": "-=16", "duration": .14, "yoyo": True, "repeat": int(d / .14) | 1, "ease": "sine.inOut"}, "")
def SCUTTLE(at, sel, dx, d=2.0): return ("to", at, sel, {"x": f"+={dx}", "duration": d, "ease": "none"}, "the snack crawls along")
def WIGGLE(at, sel, n=4): return ("to", at, sel, {"scaleX": .86, "transformOrigin": "100% 100%", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the caterpillar wiggles")
def MK(at, x, y, d=.8): return ("to", at, "#{p}np-mk", {"x": x, "y": y, "duration": d, "ease": "sine.inOut"}, "the little hedgehog walks along the path")
def RISE(at, sel, d=.9): return ("fromto", at, sel, {"y": 220}, {"y": 0, "duration": d, "ease": "back.out(1.6)"}, "the worm comes up out of the ground")


# props
SNF = lambda x=890, y=880, s=.7, hidden=False: prop("sn", A17.sniff, x, y, s, hidden, p=(x, y, s))
PILE = lambda x=1060, s=.9: prop("lp", A17.leafpile, x, 965, s, p=(x, 965, s))
BTL = lambda x=1000, y=965, s=.7, hidden=False, nm="bt": prop(nm, A.food_beetle, x, y, s, hidden, p=(x, y, s))
CAT = lambda x=1030, y=962, s=.8, hidden=False: prop("ct", A.food_cat, x, y, s, hidden, p=(x, y, s))
LEAF = lambda x=1040, s=.8: prop("lf", A.greenleaf, x, 975, s, p=(x, 975, s))
EWG = lambda x=1020, y=965, s=.8, hidden=False: prop("ew", A.food_earwig, x, y, s, hidden, p=(x, y, s))
LOG = lambda: prop("lg", A17.biglog, LOGX, 952, .8, p=(LOGX, 952, .8))
HOLE = lambda hidden=False: prop("wh", A.wormhole, HX, 960, .9, hidden, p=(HX, 960, .9))
MIL = lambda x=1100, y=965, s=.7, hidden=False: prop("ml", A.food_milli, x, y, s, hidden, p=(x, y, s))
CRN = lambda x=1080, y=820: prop("cr", A17.crunch, x, y, .6, True, p=(x, y, .6))
SNUF = lambda x=860, y=860, s=1.0: prop("su", A.snuffle, x, y, s, True, p=(x, y, s))
SKY = lambda: [prop("sd", lambda q: A17.skycard(q, False), 620, 600, 1.2, p=(960, 700, .85)), prop("sn2", lambda q: A17.skycard(q, True), 1300, 600, 1.2, p=(960, 1010, .85))]
SENSE = lambda a="eye", b="nose": [prop("ca", lambda q: A.sensecard(q, a), 620, 600, 1.1, p=(960, 680, .78)), prop("cb", lambda q: A.sensecard(q, b), 1300, 600, 1.1, p=(960, 1000, .78))]
PATH = lambda: prop("np", A28.nightpath, 960, 600, .88, p=(960, 940, .6))
THREE = lambda fn, nm, hidden=True, y=760, s=1.5: [prop(f"{nm}{k}", fn, x, y, s, hidden, p=(960, py, s * .8)) for k, (x, py) in enumerate(((540, 720), (960, 950), (1380, 1180)))]
TRIO = lambda y=740, s=1.15: [prop("m1", A.food_beetle, 430, y, s, p=(960, 720, s * .8)), prop("m2", A.food_cat, 960, y, s, p=(940, 950, s * .75)),
                             prop("m3", A.food_worm, 1500, y, s, p=(960, 1180, s * .8))]

PSTART = A28.PATH_PTS[0]
def MKP(at, k, d=.8): return MK(at, A28.PATH_PTS[k][0] - PSTART[0], A28.PATH_PTS[k][1] - PSTART[1], d)


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Hazel's nose in the night leaves, a beetle crossing)
    S("leafwood", LN, "What do hedgehogs eat at night? Sniff, sniff! Hazel is looking for a snack!", q=True, tag="hook: what do hedgehogs eat?",
      pcam=LNP, cam2=W(LN, 1.12), pcam2=W(LNP, 1.08), props=[SNF(), PILE(1180), BTL(780, 975, .55, nm="bx")],
      fx=[SNIFF(0.2, 4), ("to", 0.1, "#{p}sn", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "smell lines rise"),
          SCUTTLE(0.3, "#{p}bx_w", 420, 4.4), SNIFF("w:Hazel", 3)],
      words=[("e:night?", "SNACK?", .78, .16, 1.1, "sun", (.5, .34), 1.0)]),
    S("leafwood", LQ, "Hmm. What is under the leaves? A beetle, or a cookie?", q=True, tag="hook: beetle or cookie?", pause=3.2, pcam=LQP, cam2=Q20(LQ), pcam2=Q20(LQP),
      props=[PILE(1060)], fx=[NOSEDOWN("w:under", 2), PULSE("w:leaves?", "#{p}lp", 1.08, 2, "50% 100%"), ("signs", "w:beetle,", ["BEETLE", "COOKIE"], 0, "wait:2.0")]),
    S("zoo", say="A beetle! I'm Milo the bluebird. Let's find out what hedgehogs eat at night!", q=True, tag="hook: Milo", fx=[("hop", "w:beetle!", "milo"), ("hop", "w:night!", "milo")],
      words=[("w:beetle!", "BEETLE!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo", 900)),
    *intro_shots(),
    S("dusk_wood", DW, "Look! The moon is up, and here is Hazel the hedgehog. Hello, Hazel!", q=True, tag="hello Hazel", trans="iris", pcam=DWP, cam2=W(DW, 1.08), pcam2=W(DWP, 1.06),
      move={"hazel": (520, 935, 1.0)}, fx=[("walk", "w:here", "hazel", 240, 1.4), ("face", 0.05, "hazel", "happy"), ("nod", "w:Hello,", "hazel")],
      words=[("w:moon", "MOON!", .8, .14, 1.0, "sun", (.72, .3), .9), ("w:Hello,", "HELLO!", .34, .24, 1.0, "pill", (.3, .33), .9)]),
    # ---------------------------------------------------------------- PART 1: night and nose
    S("dusk_wood", W(DW, .9), "Snack secret number one! When does Hazel go out to find her food?", part=1, q=True, tag="secret 1", trans="iris", pcam=W(DWP, .94), cam2=W(DW, .98), pcam2=W(DWP, 1.02),
      fx=[SNIFF("w:Snack", 3), NOSEUP("w:food?", .8)],
      words=[("w:one!", "1", .36, .2, 1.4, "sun", (.22, .3), 1.2), ("e:food?", "?", .82, .16, 1.6, "sun", (.75, .3), 1.3)]),
    S("paper_blue", BRDQ, "Hmm. In the day, or at night?", part=1, q=True, tag="question 1a", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=SKY(), fx=[PULSE("w:day,", "#{p}sd", 1.08), PULSE("w:night?", "#{p}sn2", 1.08), ("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:2.0"),
                       ("to", "end", "#{p}sd_w", {"x": "-=60", "duration": 2.4, "ease": "sine.inOut"}, "the day card slides aside"),
                       ("to", "end", "#{p}sn2_w", {"x": "+=60", "duration": 2.4, "ease": "sine.inOut"}, "the night card slides aside")]),
    S("dusk_wood", (720, 700, 1700), "At night! Hedgehogs sleep in the day, and come out to eat at night.", part=1, tag="night", pcam=(700, 600, 1900), cam2=(760, 720, 1800), pcam2=(720, 600, 1980),
      move={"hazel": (420, 935, 1.0)}, fx=[("walk", "w:come", "hazel", 420, 1.6), ("face", "w:eat", "hazel", "happy")],
      words=[("w:night!:1", "NIGHT!", .78, .14, 1.1, "sun", (.72, .3), 1.0)]),
    S("dusk_wood", (520, 760, 1300), "In the day, Hazel sleeps under the bush. Now she is wide awake!", part=1, tag="sleeps by day", pcam=(470, 640, 1700), cam2=(560, 760, 1400), pcam2=(500, 640, 1800),
      move={"hazel": (420, 935, 1.0)}, fx=[HIDE("w:Now", "#{p}hl_w", "her eyes open"), HIDE("w:Now", "#{p}zz_w", "no more z"), ("to", 0.1, "#{p}hazel", {"y": "+=6", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "she breathes, asleep"),
                                           ("face", "w:Now", "hazel", "happy"), STEP("w:awake!", 200, 1.0), BOUNCE("w:awake!", 1.0)],
      props=[prop("hl", A17.hog_lids, 420, 935, 1.0, p=(420, 935, 1.0)), prop("zz", A17.zzz, 640, 760, .7, False, p=(600, 760, .7))], words=[("w:awake!", "AWAKE!", .78, .16, 1.0, "sun", (.72, .3), .9)]),
    S("darkwood", DKQ, "Hmm. It is dark! Does Hazel find snacks with her eyes, or her nose?", part=1, q=True, tag="question 1b", pause=3.2, pcam=DKQP, cam2=Q20(DKQ), pcam2=Q20(DKQP),
      fx=[SNIFF("w:dark!", 2), ("signs", "w:eyes,", ["EYES", "NOSE"], 1, "wait:2.0")]),
    S("paper_blue", BRD, "Her nose! Her eyes are not very good, but her nose is super!", part=1, tag="board: eyes and nose", pcam=BRDP, cam2=W(BRD, 1.04),
      props=SENSE(), fx=[PULSE("w:nose!:1", "#{p}cb", 1.1, 2), PULSE("w:eyes", "#{p}ca", 1.06), ("to", "w:not", "#{p}ca_w", {"opacity": .45, "duration": .4}, "the eye card fades a little"),
                         PULSE("w:super!", "#{p}cb", 1.14, 2)],
      words=[("w:super!", "SUPER!", .78, .13, 1.1, "sun", (.5, .31), 1.0)]),
    S("darkwood", DKN, "She stops, and sniffs the air. Sniff, sniff!", part=1, tag="sniffs the air", pcam=DKNP, cam2=W(DKN, 1.12), pcam2=W(DKNP, 1.08),
      props=[SNF(1240, 800, .6, True)], fx=[NOSEUP("w:sniffs", 1.4), SHOW("w:air.", "#{p}sn_w", "smell lines rise"),
                                            ("to", "w:air.", "#{p}sn", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, ""), SNIFF("w:Sniff,", 2)],
      words=[("w:Sniff,", "SNIFF!", .36, .2, 1.0, "sun", (.3, .3), .9)]),
    S("leafwood", LW, "She pushes her nose into the leaves, to find bugs.", part=1, tag="nose in the leaves", pcam=LWP, cam2=W(LW, .92), pcam2=W(LWP, .94),
      move={"hazel": (420, 950, 1.0)}, props=[PILE(1000, .9), BTL(960, 975, .5, True)],
      fx=[STEP("w:pushes", 140, .8), NOSEDOWN("w:nose", 3), ("to", "w:leaves,", "#{p}lp", {"rotation": 4, "transformOrigin": "50% 100%", "duration": .15, "yoyo": True, "repeat": 5}, "the leaves rustle"),
          SHOW("w:find", "#{p}bt_w", "a beetle peeks out"), SCUTTLE("w:find", "#{p}bt_w", 120, 1.2)],
      words=[("w:bugs.", "BUGS!", .8, .16, 1.0, "sun", (.72, .3), .9)]),
    S("zoo", say="Wiggle your nose, like Hazel. Sniff, sniff, sniff!", part=1, q=True, tag="wiggle your nose", pause=2.8,
      fx=[("hop", "w:Wiggle", "milo"), ("hop", "w:Sniff,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sniff,:1", "SNIFF!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("leafwood", LN, "Let's count Hazel's sniffs! One, two, three!", part=1, q=True, tag="count the sniffs", pcam=LNP, cam2=W(LN, 1.1), pcam2=W(LNP, 1.08),
      props=[SNF(890, 880, .6, True)], fx=[SNIFF("w:One,", 1), SNIFF("w:two,", 1), SNIFF("w:three!", 1), SHOW("w:One,", "#{p}sn_w", "smell lines"),
                                           PULSE("w:two,", "#{p}sn", 1.15), PULSE("w:three!", "#{p}sn", 1.15)],
      words=[("w:One,", "1", .3, .14, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .14, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .7, .14, 1.0, "sun", (.75, .3), .9)]),
    S("darkwood", DKQ, "Hmm. Can Hazel hear little bugs, too? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=DKQP, cam2=Q20(DKQ), pcam2=Q20(DKQP),
      fx=[("to", "w:hear", "#{p}hazel-ear", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "her ear perks up"),
          ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Yes! Her good ears hear the bugs moving in the leaves.", part=1, tag="board: ears", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[prop("ce", lambda q: A.sensecard(q, "ear"), 620, 600, 1.1, p=(960, 700, .78)), prop("lp2", A17.leafpile, 1300, 780, 1.4, p=(960, 1150, 1.0)),
             prop("bt2", A.food_beetle, 1330, 700, .8, True, p=(980, 1090, .6))],
      fx=[PULSE("w:ears", "#{p}ce", 1.12, 2), SHOW("w:bugs", "#{p}bt2_w", "a beetle in the leaves"),
          ("to", "w:moving", "#{p}bt2", {"x": "+=40", "duration": .3, "yoyo": True, "repeat": 3}, "the beetle moves"),
          ("to", "w:leaves.", "#{p}lp2", {"rotation": 3, "transformOrigin": "50% 100%", "duration": .15, "yoyo": True, "repeat": 5}, "the leaves rustle")],
      words=[("w:ears", "EARS!", .5, .14, 1.1, "sun", (.5, .31), 1.0)]),
    S("zoo_eve", say="Cup your hand by your ear, and listen, listen!", part=1, q=True, tag="cup your ear", pause=2.8,
      fx=[("hop", "w:Cup", "milo"), ("hop", "w:listen,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:listen,", "LISTEN!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("leafwood", W(LN, 1.06), "Say it with me. Hedgehogs have a super nose!", part=1, q=True, tag="say it: super nose", pcam=W(LNP, 1.04), cam2=W(LN, 1.16), pcam2=W(LNP, 1.12),
      fx=[SNIFF("w:Say", 3), PULSE("w:nose!", "#{p}hazel-neck", 1.06, 1, "90% 80%")], words=[("w:Say", "SAY IT!", .36, .2, 1.1, "sun", (.5, .32), .9)]),
    S("darkwood", DKQ, "Quick check! What does Hazel use to find snacks? Her nose, or her tail?", part=1, q=True, tag="question 1d", pause=3.2, pcam=DKQP, cam2=Q20(DKQ), pcam2=Q20(DKQP),
      fx=[SNIFF("w:Quick", 2), ("signs", "w:nose,", ["NOSE", "TAIL"], 0, "wait:2.0")]),
    S("paper_blue", W(BRD, .96), "Her nose! Great job, friends!", part=1, tag="great job 1", pcam=BRDP, cam2=W(BRD, 1.02),
      props=[prop("cb", lambda q: A.sensecard(q, "nose"), 960, 600, 1.3, p=(960, 940, 1.0))], fx=[PULSE("w:nose!", "#{p}cb", 1.12, 2)],
      words=[("w:Great", "GREAT!", .78, .14, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- PART 2: crunchy bugs
    S("logglade", LG, "Snack secret number two! Hazel sniffs under the big log.", part=2, q=True, tag="secret 2", trans="iris", pcam=LGP, cam2=W(LG, .94), pcam2=W(LGP, .96),
      move={"hazel": (1700, 940, 1.0, True)}, props=[LOG()], fx=[STEP("w:Hazel", -200, 1.2), SNIFF("w:sniffs", 3)],
      words=[("w:two!", "2", .8, .16, 1.4, "sun", (.75, .3), 1.2), ("w:log.", "LOG!", .34, .22, 1.0, "sun", (.3, .3), .9)]),
    S("logglade", LGQ, "Hmm. What is under the log? A beetle, or a ball?", part=2, q=True, tag="question 2a", pause=3.2, pcam=LGQP, cam2=Q20(LGQ), pcam2=Q20(LGQP),
      props=[LOG()], fx=[NOSEDOWN("w:under", 2), ("signs", "w:beetle,", ["BEETLE", "BALL"], 0, "wait:2.0")]),
    S("logglade", LGN, "A beetle! Hedgehogs eat lots of beetles. Crunch, munch!", part=2, tag="beetle: crunch munch", pcam=LGNP, cam2=W(LGN, 1.1), pcam2=W(LGNP, 1.08),
      props=[LOG(), BTL(LOGX + 120, 965, .6), CRN(1150, 860)],
      fx=[SCUTTLE(0.1, "#{p}bt_w", 300, 1.6), SNIFF("w:Hedgehogs", 2), SHOW("w:Crunch,", "#{p}cr_w", "crunch marks"), *MUNCH("w:Crunch,", "#{p}bt_w"), ("face", "w:munch!", "hazel", "happy")],
      words=[("w:lots", "BEETLES!", .36, .2, 1.0, "sun", (.5, .3), .9), ("w:munch!", "MUNCH!", .7, .16, 1.0, "sun", (.5, .4), .9)]),
    S("paper", BRD, "Let's count the beetles! One, two, three!", part=2, q=True, tag="count the beetles", pcam=BRDP, cam2=W(BRD, 1.04),
      props=THREE(A.food_beetle, "b"), fx=[("show", f"w:{n}", f"b{k}") for k, n in enumerate(("One,", "two,", "three!"))],
      words=[(f"w:{n}", str(k + 1), fx_, .2, 1.0, "sun", (.22, pfy), .8) for k, (n, fx_, pfy) in enumerate((("One,", .28, .43), ("two,", .5, .55), ("three!", .72, .67)))]),
    S("leafwood", LQ, "Hmm. Who is on this leaf? A caterpillar, or a fish?", part=2, q=True, tag="question 2b", pause=3.2, pcam=LQP, cam2=Q20(LQ), pcam2=Q20(LQP),
      props=[LEAF(), CAT(1060, 945, .7)], fx=[WIGGLE("w:leaf?", "#{p}ct-b", 3), ("signs", "w:caterpillar,", ["CATERPILLAR", "FISH"], 0, "wait:2.0")]),
    S("leafwood", LN, "A caterpillar! Hedgehogs eat caterpillars, too. Munch, munch!", part=2, tag="caterpillar: munch", pcam=LNP, cam2=W(LN, 1.1), pcam2=W(LNP, 1.08),
      props=[LEAF(1010, .7), CAT(1000, 948, .6)], fx=[WIGGLE(0.1, "#{p}ct-b", 3), SNIFF("w:Hedgehogs", 2), *MUNCH("w:Munch,", "#{p}ct_w"), ("face", "w:munch!", "hazel", "happy")],
      words=[("w:caterpillars,", "YUM!", .36, .2, 1.0, "sun", (.5, .3), .9), ("w:munch!", "MUNCH!", .7, .16, 1.0, "sun", (.5, .4), .9)]),
    S("leafwood", LW, "Hazel trots on, to find her next snack. Trot, trot, sniff!", part=2, tag="trots on", pcam=LWP, cam2=W(LW, 1.08), pcam2=W(LWP, 1.06),
      move={"hazel": (300, 950, 1.0)}, props=[PILE(1240, .8)], fx=[STEP("w:trots", 260, 1.4), BOUNCE("w:trots", 1.4), STEP("w:Trot,:1", 120, .5), STEP("w:trot,:2", 120, .5), SNIFF("w:sniff!", 2)],
      words=[("w:Trot,:1", "TROT!", .7, .16, 1.0, "sun", (.72, .3), .9)]),
    S("paper_pink", BRD, "Look at the caterpillar wiggle along. Wiggle, wiggle!", part=2, tag="board: caterpillar wiggles", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[prop("lfb", A.greenleaf, 960, 780, 1.6, p=(960, 1100, 1.0)), prop("ctb", A.food_cat, 700, 760, 1.4, p=(860, 1090, .9))],
      fx=[WIGGLE(0.1, "#{p}ctb-b", 8), ("to", 0.1, "#{p}ctb_w", {"x": "+=420", "duration": 4.0, "ease": "none"}, "the caterpillar crawls along the leaf")],
      words=[("w:Wiggle,", "WIGGLE!", .5, .16, 1.1, "sun", (.5, .31), 1.0)]),
    S("zoo", say="Wiggle like a caterpillar! Wiggle, wiggle, wiggle!", part=2, q=True, tag="wiggle like a caterpillar", pause=2.8,
      fx=[("hop", "w:Wiggle:1", "milo"), ("hop", "w:wiggle,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Wiggle,:2", "WIGGLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("logglade", LGQ, "Hmm. An earwig! Does Hazel like earwigs? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, pcam=LGQP, cam2=Q20(LGQ), pcam2=Q20(LGQP),
      props=[LOG(), EWG(LOGX + 260, 965, .9)], fx=[SCUTTLE(0.1, "#{p}ew_w", 160, 2.4), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0"),
                                                   SCUTTLE("end", "#{p}ew_w", 120, 2.4)]),
    S("logglade", LGN, "Yes! Earwigs are a yummy treat for a hedgehog.", part=2, tag="earwig: a treat", pcam=LGNP, cam2=W(LGN, 1.1), pcam2=W(LGNP, 1.08),
      props=[LOG(), EWG(LOGX + 420, 965, .6)], fx=[SCUTTLE(0.1, "#{p}ew_w", 120, 1.2), SNIFF("w:Earwigs", 2), *MUNCH("w:treat", "#{p}ew_w"), ("face", "w:hedgehog.", "hazel", "happy")],
      words=[("w:yummy", "YUMMY!", .36, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper", BRD, "Beetles, caterpillars, and earwigs. Crunchy, munchy bugs!", part=2, tag="board: crunchy bugs", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[prop("m1", A.food_beetle, 430, 760, 1.15, True, p=(960, 720, 1.1)), prop("m2", A.food_cat, 960, 760, 1.15, True, p=(940, 950, 1.0)),
             prop("m3", A.food_earwig, 1500, 760, 1.15, True, p=(960, 1180, 1.0))],
      fx=[("show", "w:Beetles,", "m1"), ("show", "w:caterpillars,", "m2"), ("show", "w:earwigs.", "m3"),
          PULSE("w:Crunchy,", "#{p}m1", 1.12), PULSE("w:munchy", "#{p}m2", 1.12), PULSE("w:bugs!", "#{p}m3", 1.12)],
      words=[("w:Crunchy,", "CRUNCHY!", .5, .14, 1.0, "sun", (.5, .31), .9)]),
    S("zoo_eve", say="Pretend to munch, like Hazel. Munch, munch, munch!", part=2, q=True, tag="pretend to munch", pause=2.8,
      fx=[("hop", "w:Pretend", "milo"), ("hop", "w:Munch,:1", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Munch,:1", "MUNCH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("logglade", W(LG, 1.0), "Say it with me. Hedgehogs eat beetles and caterpillars!", part=2, q=True, tag="say it: beetles", pcam=LGP, cam2=W(LG, 1.1), pcam2=W(LGP, 1.08),
      props=[LOG(), BTL(LOGX + 260, 965, .55)], fx=[SCUTTLE(0.1, "#{p}bt_w", 200, 2.6), SNIFF("w:Say", 3)],
      words=[("w:Say", "SAY IT!", .36, .2, 1.1, "sun", (.5, .3), .9)]),
    S("paper", BRDQ, "Quick check! Does a hedgehog eat beetles? Yes, or no?", part=2, q=True, tag="question 2d", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[prop("qb", A.food_beetle, 760, 780, 1.4, p=(640, 1060, 1.3))],
      fx=[("to", 0.1, "#{p}qb_w", {"x": "+=420", "duration": 7.0, "ease": "none"}, "the beetle walks across the board"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("logglade", LGN, "Yes! Super!", part=2, tag="super 2", pcam=LGNP, cam2=W(LGN, 1.08),
      props=[LOG()], fx=[("face", 0.02, "hazel", "happy"), BOUNCE("w:Super!", .6)], words=[("w:Super!", "SUPER!", .5, .16, 1.3, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- PART 3: worms and more
    S("starhill", SH, "Snack secret number three! Something wiggles up, out of the ground.", part=3, q=True, tag="secret 3", trans="iris", pcam=SHP, cam2=W(SH, .94), pcam2=W(SHP, .96),
      props=[HOLE()], fx=[RISE("w:wiggles", "#{p}wh-w", 1.0), SNIFF("w:ground.", 2), ("lookat", "w:Something", "hazel", 4)],
      words=[("w:three!", "3", .36, .2, 1.4, "sun", (.25, .3), 1.2), ("w:up,", "UP!", .78, .16, 1.0, "sun", (.75, .3), .9)]),
    S("starhill", SHQ, "Hmm. What is it? A worm, or a sock?", part=3, q=True, tag="question 3a", pause=3.2, pcam=SHQP, cam2=Q20(SHQ), pcam2=Q20(SHQP),
      props=[HOLE()], fx=[("to", 0.1, "#{p}wh-w", {"rotation": 8, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the worm sways"),
                          ("signs", "w:worm,", ["WORM", "SOCK"], 0, "wait:2.0")]),
    S("starhill", SHN, "A worm! Worms are an important food for hedgehogs.", part=3, tag="worm: important food", pcam=SHNP, cam2=W(SHN, 1.1), pcam2=W(SHNP, 1.08),
      move={"hazel": (820, 945, 1.0)}, props=[HOLE()], fx=[SNIFF("w:Worms", 2), *MUNCH("w:hedgehogs.", "#{p}wh-w"), ("face", "w:food", "hazel", "happy")],
      words=[("w:worm!", "WORM!", .36, .2, 1.0, "sun", (.3, .3), .9), ("w:important", "YUM!", .75, .14, 1.0, "sun", (.72, .4), .9)]),
    S("paper_pink", BRD, "Let's count the worms! One, two, three!", part=3, q=True, tag="count the worms", pcam=BRDP, cam2=W(BRD, 1.04),
      props=THREE(A.food_worm, "w", s=1.05), fx=[("show", f"w:{n}", f"w{k}") for k, n in enumerate(("One,", "two,", "three!"))],
      words=[(f"w:{n}", str(k + 1), fx_, .2, 1.0, "sun", (.22, pfy), .8) for k, (n, fx_, pfy) in enumerate((("One,", .28, .43), ("two,", .5, .55), ("three!", .72, .67)))]),
    S("paper", BRDQ, "Hmm. A millipede has lots of legs. Does Hazel eat millipedes, too?", part=3, q=True, tag="question 3b", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[prop("mq", A.food_milli, 700, 780, 1.4, p=(600, 1060, 1.2))],
      fx=[("to", 0.1, "#{p}mq_w", {"x": "+=440", "duration": 8.0, "ease": "none"}, "the millipede walks across the board"),
          ("to", 0.1, "#{p}mq-legs", {"x": 6, "duration": .15, "yoyo": True, "repeat": 49}, "its little legs shuffle"), ("signs", "w:eat", ["YES", "NO"], 0, "wait:2.0")]),
    S("starhill", SH, "Yes! Hedgehogs eat millipedes, too. So many legs!", part=3, tag="millipede: yes", pcam=SHP, cam2=W(SH, 1.08), pcam2=W(SHP, 1.06),
      props=[MIL(1250, 965, .6)], fx=[SCUTTLE(0.1, "#{p}ml_w", -180, 2.6), ("to", 0.1, "#{p}ml-legs", {"x": 6, "duration": .15, "yoyo": True, "repeat": 17}, ""),
                                       SNIFF("w:Hedgehogs", 2), *MUNCH("w:legs!", "#{p}ml_w")],
      words=[("w:many", "SO MANY LEGS!", .5, .14, .9, "sun", (.5, .3), .8)]),
    S("zoo", say="Wiggle your fingers, like lots of little legs!", part=3, q=True, tag="wiggle your fingers", pause=2.8,
      fx=[("hop", "w:Wiggle", "milo"), ("hop", "w:legs!", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:legs!", "WIGGLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("starhill", SHN, "Snuffle, snort! Hazel makes funny noises as she looks for food.", part=3, tag="snuffle and snort", pcam=SHNP, cam2=W(SHN, 1.12), pcam2=W(SHNP, 1.08),
      move={"hazel": (760, 945, 1.0)}, props=[SNUF(1060, 860, .9)],
      fx=[SNIFF(0.1, 3), SHOW("w:Snuffle,", "#{p}su_w", "little puffs at her nose"), PULSE("w:snort!", "#{p}su", 1.2, 2), STEP("w:looks", 120, 1.2), BOUNCE("w:looks", 1.2)],
      words=[("w:Snuffle,", "SNUFFLE!", .36, .2, 1.0, "sun", (.3, .3), .9), ("w:snort!", "SNORT!", .72, .14, 1.0, "sun", (.72, .4), .9)]),
    S("paper_blue", BRDQ, "Hmm. How far does Hazel walk for her snacks? Just a little, or a long way?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP), props=[PATH()],
      fx=[MKP(0.4, 1, 1.4), PULSE("w:far", "#{p}np-dots", 1.04), ("signs", "w:little,", ["A LITTLE", "FAR"], 1, "wait:2.0"), MKP("end", 2, 2.4)]),
    S("paper_blue", BRD, "A long, long way! She walks and walks, to find lots of snacks.", part=3, tag="board: a long way", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[PATH()], fx=[MKP("w:long,:1", 3, .9), MKP("w:way!", 4, .9), MKP("w:walks:1", 5, 1.0), PULSE("w:lots", "#{p}np-dots", 1.04)],
      words=[("w:way!", "LONG WAY!", .5, .1, 1.0, "sun", (.5, .31), .9)]),
    S("zoo", say="Walk in place, a long, long way, like Hazel. Walk, walk!", part=3, q=True, tag="walk in place", pause=2.8,
      fx=[("hop", "w:Walk:1", "milo"), ("hop", "w:Walk,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Walk,:2", "WALK!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("zoo_eve", say="Snuffle like Hazel! Snuffle, snuffle!", part=3, q=True, tag="snuffle like Hazel", pause=2.8,
      fx=[("hop", "w:Snuffle:1", "milo"), ("hop", "w:Snuffle,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Snuffle,:2", "SNUFFLE!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 1000)),
    S("starhill", W(SH, 1.04), "Say it with me. Hedgehogs eat worms and millipedes!", part=3, q=True, tag="say it: worms", pcam=SHP, cam2=W(SH, 1.12), pcam2=W(SHP, 1.08),
      props=[HOLE()], fx=[RISE(0.2, "#{p}wh-w", 1.0), SNIFF("w:Say", 3)], words=[("w:Say", "SAY IT!", .36, .2, 1.1, "sun", (.5, .3), .9)]),
    S("starhill", SHQ, "Quick check! Is a worm a hedgehog snack? Yes, or no?", part=3, q=True, tag="question 3d", pause=3.2, pcam=SHQP, cam2=Q20(SHQ), pcam2=Q20(SHQP),
      props=[HOLE()], fx=[("to", 0.1, "#{p}wh-w", {"rotation": 8, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the worm sways"),
                          ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_pink", W(BRD, .96), "Yes! You remembered!", part=3, tag="you remembered", pcam=BRDP, cam2=W(BRD, 1.02),
      props=[prop("wb", A.food_worm, 960, 720, 1.6, p=(960, 1000, 1.1))], fx=[PULSE("w:Yes!", "#{p}wb", 1.12, 2), PULSE("w:remembered!", "#{p}wb", 1.08)],
      words=[("w:Yes!", "YES!", .5, .16, 1.3, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Beetles, caterpillars, and worms! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper_blue", BRDQ, "When does Hazel look for food? In the day, or at night?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ),
      props=SKY(), fx=[PULSE("w:day,", "#{p}sd", 1.06), ("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:2.0"),
                       ("to", "end", "#{p}sn2_w", {"x": "+=60", "duration": 2.4, "ease": "sine.inOut"}, "")]),
    S("dusk_wood", DW, "At night! When the moon is up.", part=4, tag="quiz 1: night", pcam=DWP, cam2=W(DW, 1.06),
      fx=[NOSEUP(0.2, 1.0), ("face", 0.05, "hazel", "happy")], words=[("w:night!", "NIGHT!", .78, .14, 1.2, "sun", (.72, .3), 1.0)]),
    S("darkwood", DKQ, "What helps Hazel find her snacks? Her nose, or her tail?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=DKQP, cam2=Q20(DKQ),
      fx=[SNIFF("w:helps", 2), ("signs", "w:nose,", ["NOSE", "TAIL"], 0, "wait:2.0")]),
    S("paper_blue", W(BRD, .96), "Her super nose! Sniff, sniff!", part=4, tag="quiz 2: nose", pcam=BRDP, cam2=W(BRD, 1.02),
      props=[prop("cb", lambda q: A.sensecard(q, "nose"), 960, 600, 1.3, p=(960, 940, 1.0))], fx=[PULSE("w:nose!", "#{p}cb", 1.12, 2), PULSE("w:Sniff,", "#{p}cb", 1.08)],
      words=[("w:nose!", "NOSE!", .78, .14, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper", BRDQ, "Which one is a hedgehog snack? A beetle, or a cupcake?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ),
      props=[prop("qb", A.food_beetle, 760, 780, 1.4, p=(640, 1060, 1.3))],
      fx=[("to", 0.1, "#{p}qb_w", {"x": "+=420", "duration": 7.0, "ease": "none"}, "the beetle walks across the board"), ("signs", "w:beetle,", ["BEETLE", "CUPCAKE"], 0, "wait:2.0")]),
    S("logglade", LGN, "A beetle! Crunch, munch!", part=4, tag="quiz 3: beetle", pcam=LGNP, cam2=W(LGN, 1.08),
      props=[LOG(), BTL(LOGX + 300, 965, .6)], fx=[SCUTTLE(0.1, "#{p}bt_w", 120, 1.0), *MUNCH("w:Crunch,", "#{p}bt_w"), ("face", "w:munch!", "hazel", "happy")],
      words=[("w:beetle!", "BEETLE!", .36, .2, 1.1, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "At night, Hazel sniffs out beetles, caterpillars, and worms. You found out what hedgehogs eat!", part=4, trans="iris", tag="recap",
      pcam=(960, 760, 2000), cam2=(960, 610, 1980), props=TRIO(),
      fx=[PULSE("w:beetles,", "#{p}m1_w", 1.12), PULSE("w:caterpillars,", "#{p}m2_w", 1.12), PULSE("w:worms.", "#{p}m3_w", 1.12), PULSE("w:found", "#{p}m2_w", 1.06)],
      words=[("w:beetles,", "1", .24, .2, 1.0, "sun", (.2, .43), .8), ("w:caterpillars,", "2", .51, .2, 1.0, "sun", (.2, .55), .8), ("w:worms.", "3", .78, .2, 1.0, "sun", (.2, .67), .8)]),
    S("zoo_eve", say="Wiggle your nose, wiggle like a caterpillar, and munch, munch!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Wiggle", "milo"), ("hop", "w:caterpillar,", "milo"), ("hop", "w:munch,", "milo")],
      words=[("w:munch,", "MUNCH!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("leafwood", LW, "Thank you, Hazel! Have a happy night of sniffing and snacking!", part=4, tag="goodbye Hazel", pcam=LWP, cam2=W(LW, 1.08),
      move={"hazel": (420, 950, 1.0)}, fx=[("nod", "w:Thank", "hazel"), ("face", 0.02, "hazel", "happy"), STEP("w:happy", 160, 1.4), BOUNCE("w:happy", 1.4), SNIFF("w:snacking!", 2)],
      words=[("w:happy", "HAPPY NIGHT!", .5, .16, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 5: no iris disc before the closing intro; the main intro again as the last shots (owner, Nov 20 4:50 PM)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the mystery object itself, large, with the question band (IMPROVE Dec 5)
SHORTS = [
    {"id": "zc_ep32_short1", "title": "How Does a Hedgehog Find Food at Night?", "band": ("HOW DOES IT", "FIND FOOD?"), "thumb_text": "SUPER NOSE!", "part": 1,
     "extra_first": [S("darkwood", W(DKN, .96), "How does a hedgehog find food at night?", part=1, q=True, tag="hook: how does it find food?", pcam=(1180, 760, 1000), pcam2=(1180, 760, 1100), cam2=W(DKN, 1.06),
                       props=[SNF(1240, 800, .6)], fx=[SNIFF(0.1, 3), ("to", 0.1, "#{p}sn", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "smell lines rise")],
                       words=[("w:food", "?", .2, .16, 1.8, "sun", (.25, .36), 1.5)])]},
    {"id": "zc_ep32_short2", "title": "Do Hedgehogs Eat Beetles and Caterpillars?", "band": ("WHICH BUGS DO", "THEY EAT?"), "thumb_text": "CRUNCH!", "part": 2,
     "extra_first": [S("paper", (960, 620, 1300), "Do hedgehogs eat beetles and caterpillars?", part=2, q=True, tag="hook: beetles and caterpillars?", pcam=(960, 900, 1300), pcam2=(960, 900, 1400), cam2=(960, 620, 1400),
                       props=[prop("hb", A.food_beetle, 760, 760, 1.5, p=(940, 830, 1.1)), prop("hc", A.food_cat, 1200, 760, 1.2, p=(940, 1090, .9))],
                       fx=[("to", 0.1, "#{p}hb_w", {"x": "+=60", "duration": 2.6, "ease": "none"}, "the beetle crawls"), WIGGLE(0.1, "#{p}hc-b", 4)],
                       words=[("w:beetles", "?", .5, .18, 1.8, "sun", (.86, .4), 1.5)])]},
    {"id": "zc_ep32_short3", "title": "Do Hedgehogs Eat Worms?", "band": ("DO THEY EAT", "WORMS?"), "thumb_text": "WIGGLY!", "part": 3,
     "extra_first": [S("starhill", (HX, 800, 800), "Do hedgehogs eat worms?", part=3, q=True, tag="hook: do they eat worms?", hide=["hazel"], pcam=(HX, 760, 1000), pcam2=(HX, 760, 1100), cam2=(HX, 800, 880),
                       props=[HOLE()], fx=[("to", 0.1, "#{p}wh-w", {"rotation": 8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the worm sways")],
                       words=[("w:worms?", "?", .78, .18, 1.8, "sun", (.75, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep32": {"place": "leafwood", "cam": (960, 830, 800), "actors": [("hedgehog", 600, 950, 1.0, False, "")], "props": [(A.food_beetle, 1010, 965, .7), (A17.sniff, 900, 880, .55)],
                "words": [("SNIFF SNIFF!", 960, 230, 120, "sun")]},
    "zc_ep32_short1": {"place": "darkwood", "cam": (1090, 790, 780), "actors": [("hedgehog", 900, 945, 1.0, False, "")], "props": [(A17.sniff, 1240, 800, .6)],
                       "words": [("SUPER NOSE!", 540, 1640, 170, "sun")]},
    "zc_ep32_short2": {"place": "paper", "cam": (960, 760, 1100), "props": [(A.food_beetle, 900, 760, 1.6)], "words": [("CRUNCH!", 540, 1640, 210, "sun")]},
    "zc_ep32_short3": {"place": "starhill", "cam": (HX, 820, 520), "props": [(A.wormhole, HX, 960, .9)], "words": [("WIGGLY!", 540, 1640, 210, "sun")]},
}
