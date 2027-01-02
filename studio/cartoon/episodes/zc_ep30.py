"""zc_ep30: "Whose Tail Is This? Guess With Milo" - the fourth Guess With Milo episode (2D, docs/CARTOON_RUN.md "Guess With Milo", "VIRAL
PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), a cartoon fact lesson with the 3D music-and-sync process ("beat"). Cold open on the
promise: a striped tail swishing out from behind a bush, flies buzzing round it: "Look! A tail is swishing behind the bush! Whose tail is it?",
and the first answer-sign question inside the first 15 s. Milo says his name and "Guess With Milo" once, after the hook; the main intro right
after the hook and again as the last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts, each cut whole into one
Short, each opening on its own tail (the animal hidden) with two answer signs and thinking time BEFORE the animal is shown:
1. zebra: a zebra swishes its tail to brush away biting flies; zebras stand close together and a zebra's tail swishes the flies off its friend;
   zebras live on grassy plains in Africa and eat grass,
2. spider monkey (Mango): the tail can grab and hold on, like an extra hand; it is longer than her body; she can hang upside down by it, and her
   hands are free to pick fruit; hands and tail swing her through the treetops,
3. Arctic fox: the fox lives where it is cold and snowy, in the Arctic; the long fluffy tail is like a blanket: the fox wraps it round its body
   when it sleeps, and it keeps the fox warm.
Quiz with the three tails, recap of the three jobs (swish, grab, blanket), goodbye (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 5 2026, about 2:10-2:25 AM ET (pages read by the session's page reader, quoted verbatim; quotes capped at 125
characters):
 [SDZ-ZB] San Diego Zoo Wildlife Alliance Library, Plains zebra fact sheet, Behavior (ielc.libguides.com/sdzg/factsheets/plains_zebra/behavior):
   "Tails swish flies from partner" (under "Close standing and head resting");  "Flick tail to strike the body sides";  "Often to discourages
   biting insects" [sic].
 [TAR] Taronga Zoo, Plains zebra: "Grasslands, savannahs and woodlands";  "Eastern and Southern Africa";  "Zebras eat grasses, bark, roots, stems
   and other browse."
 [DUB] Dublin Zoo, Grant's zebra: "Zebras are grazers, and predominantly eat grass."
 [NGK-SM] National Geographic Kids, Spider monkey: "The brown-headed spider monkey has a prehensile tail, which means it can grasp";  "their
   hooklike hands and grasping tails allow them to swing freely through the treetops.";  "as they hang upside down from their tails with their
   arms and legs dangling.";  "fruit, which makes up the main part of its diet."
 [CFZ] Central Florida Zoo, Black-handed spider monkey: "They can use their prehensile tail, which is longer than their bodies, to swing and hang
   from";  "Their tail is used as a fifth limb for activities such as hanging, swinging, picking up fruit".
 [SDZ-M] San Diego Zoo Wildlife Alliance, Monkey: "Tails that can grab and hold are called prehensile.";  "Prehensile tails come in handy for
   holding on to tree branches while a monkey collects food".
 [NGK-AF] National Geographic Kids, Arctic fox: "An arctic fox's long, fluffy tail acts like a blanket, keeping the fox warm when it wraps the tail
   around its body to sleep.";  "Arctic foxes live on the land and sea ice within the Arctic Circle."
 [IFAW] IFAW, Arctic foxes: "An Arctic fox can also use its fluffy tail as a blanket while it sleeps to maximise warmth and comfort.";  "a
   long, fluffy tail."
 Said as: a zebra swishes its tail to brush away buzzy flies [SDZ-ZB]; zebras stand close together, and one zebra's tail swishes the flies off its
 friend [SDZ-ZB "Close standing ... Tails swish flies from partner"]; zebras live on the grassy plains of Africa [TAR]; zebras eat grass [DUB, TAR];
 a spider monkey's tail can grab and hold on, like an extra hand [NGK-SM, SDZ-M, CFZ "fifth limb"]; her tail is longer than her body [CFZ]; she can
 hang upside down by her tail [NGK-SM, CFZ], so her hands are free to pick fruit [SDZ-M]; hands and tail swing her from tree to tree [NGK-SM];
 the Arctic fox lives where it is cold and snowy, in the Arctic [NGK-AF]; its fluffy tail is like a blanket, the fox wraps it round its body to
 sleep, and it keeps the fox warm [NGK-AF, IFAW].
 Read but NOT said: zebra stripes and flies (the lesson is about tails; the stripe research is not about the tail), the zebra's arched tail as a
 threat display (SDZ-ZB), monkeys' other food, the fox's food (it hunts lemmings: not for ages 2-6), sea ice.
 The zebra rig's tail has a black tuft; the clue tail (art_zc_ep30.ztail) is drawn from it, bigger, with bands (zc_ep11's rump stripes).
 Kid safety: nobody hunts, is hurt, lost, scared or stuck; the flies only buzz and fly away; Mango hangs safely by her tail in her own tree (as in
 zc_ep04). Copy-me moves: swishing an arm like a tail, squeezing your hands, wrapping your arms round you. Mango is a girl (zc_ep04).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_zc_ep06 as A6      # treetop places (read only)
import art_zc_ep04 as A4      # monkey_hang / monkey_hangfruit rigs, branch (read only)
import art_zc_ep11 as A11     # zebra / zebra2 rigs (read only)
import art_zc_ep18 as A18     # arcticfox rig, fox_curl, snowflake (read only)
import art_zc_ep30 as A       # bigbush, ztail, mtail, ftail, drift, flies, qtail
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep30", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Whose Tail Is This? Guess With Milo", "thumb_text": "WHO?", "series": "Guess With Milo",
      "description": ("Whose tail is this? A tail is swishing behind the bush! Play Guess With Milo: look at three mystery tails, say your guess, and "
                      "meet the animal! A gentle guessing game for ages 2-6 with Milo the bluebird, with answer signs, thinking time, moves to copy "
                      "and a quiz at the end.\n"
                      "Kids learn that a zebra swishes its tail to brush away flies, even for a friend standing close; that a spider monkey's long "
                      "tail can grab and hold on like an extra hand, so she can hang upside down and pick fruit; and that an Arctic fox wraps its "
                      "fluffy tail around its body like a warm blanket when it sleeps.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Plains zebra fact sheet; Monkeys); Taronga Zoo (Plains zebra); "
                      "Dublin Zoo (Grant's zebra); National Geographic Kids (Spider monkey; Arctic fox); Central Florida Zoo (Black-handed spider "
                      "monkey); IFAW (Arctic foxes)."),
      "tags": ["whose tail is this", "guess with milo", "guess the animal", "animal tails for kids", "zebra tail", "spider monkey tail",
               "arctic fox tail", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
ZX, ZY, ZS = 1000, 930, .9             # the zebra on the savanna (behind the bush in the clue shots)
HX, HY, HS = 1000, 462, .62            # Mango hanging by her tail under the canopy branch (zc_ep04)
MX, MY, MS = 1100, 432, .62            # Mango sitting on the branch (zc_ep04)
FX, FY, FS = 1000, 930, 1.25           # the fox on the snow (zc_ep18)
STAGES = {
    "savanna": [("zeb", "zebra", ZX, ZY, ZS), ("milo", "milo", 300, 520, .72, False, True)],
    "canopy": [("mango", "monkey_hang", HX, HY, HS), ("milo", "milo", 420, 300, .62, False, True)],
    "arctic_eve": [("fox", "arcticfox", FX, FY, FS), ("milo", "milo", 300, 520, .72, False, True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .25}, what)
def NOD(at, who): return ("nod", at, who)
def SWISH(at, sel, n=3, deg=24, o="0 0"):        # a clue tail swishes about its own top
    return ("fromto", at, sel, {"rotation": -deg, "svgOrigin": o}, {"rotation": deg, "svgOrigin": o, "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the tail swishes")
def ZSWISH(at, who="zeb", n=3):                  # the zebra's own tail swishes hard
    return ("fromto", at, f"#{{p}}{who}-tail", {"rotation": -26, "svgOrigin": "-208 -390"}, {"rotation": 30, "svgOrigin": "-208 -390", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the zebra swishes its tail")
def BUZZ(at, sel, n=6):                          # the flies buzz about where they are
    return [("to", at, f"{sel}-f{k}", {"x": dx, "y": dy, "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the flies buzz" if k == 0 else "")
            for k, (dx, dy) in enumerate(((18, -12), (-16, 10), (12, 14)))]
def SHOO(at, sel):                               # the flies fly away up and out
    return [("to", at, f"{sel}-f{k}", {"x": dx, "y": -500, "opacity": 0, "duration": 1.0, "ease": "power1.in"}, "the flies fly away" if k == 0 else "")
            for k, dx in enumerate((-260, 120, 300))]
def RUSTLE(at, sel, n=2): return ("to", at, sel, {"rotation": 2, "transformOrigin": "50% 100%", "duration": .15, "yoyo": True, "repeat": 2 * n - 1}, "the leaves rustle")
def DROP(at=0, who="mango", y=HY):
    return ("fromto", at, f"#{{p}}{who}_w", {"y": y - 420}, {"y": y, "duration": .7, "ease": "back.out(1.4)"}, "Mango swings down on her tail")
def SQUEEZE(at, who="mango"): return ("to", at, f"#{{p}}{who}-tail", {"scale": 1.06, "transformOrigin": "50% 0%", "duration": .2, "yoyo": True, "repeat": 5}, "the tail squeezes the branch")
def DANGLE(at, who="mango", deg=160):
    return [("to", at, "#{p}" + who + "-ar", {"rotation": -deg, "svgOrigin": "58 -206", "duration": .5, "ease": "power2.out"}, "her arms dangle"),
            ("to", at, "#{p}" + who + "-al", {"rotation": deg, "svgOrigin": "-58 -206", "duration": .5, "ease": "power2.out"}, "")]
def FTSW(at, sel="#{p}fc-tail", n=2): return ("to", at, sel, {"scale": 1.05, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 2 * n - 1}, "the fluffy tail puffs up")


# ------------------------------------------------------------------ props
BUSH = lambda: prop("bu", A.bigbush, ZX + 90, ZY + 30, 1.05, p=(ZX + 90, ZY + 30, 1.05))
ZT = lambda: prop("zt", A.ztail, 700, 560, .8, p=(700, 560, .8))
FLY = lambda x=600, y=700, n="fl", s=1.0, hidden=False: prop(n, A.flies, x, y, s, hidden, p=(x, y, s))
JBUSH = lambda: prop("jb", lambda q: A.bigbush(q, "#1d5a2c", "#2f8f4a", "#47b064", "#7ad693"), HX, HY + 620, .82, p=(HX, HY + 620, .82))
MT = lambda: prop("mt", A.mtail, HX, HY, .7, p=(HX, HY, .7))
DRIFT = lambda: prop("dr", A.drift, FX, FY + 10, 1.2, p=(FX, FY + 10, 1.2))
FT = lambda: prop("ft", A.ftail, 560, 800, .95, p=(650, 850, .75))
CURL = lambda: prop("fc", A18.fox_curl, 960, 900, 1.3, p=(960, 900, 1.1))
SNOW = lambda: [prop(f"sf{k}", A18.snowflake, x, y, .45, p=(x, y + 40, .4)) for k, (x, y) in enumerate(((620, 400), (960, 330), (1300, 400)))]

# cameras (16:9: (x, y, width); 9:16: (x, y, height))
CLUE = (900, 640, 1500); CLUEP = (820, 640, 1500)            # the bush with the tail, wide enough for the flies
CLUEC = (720, 720, 1000); CLUECP = (720, 720, 1300)           # the clue tail, close
Q16 = lambda c: (c[0], c[1] - 30, round(c[2] * 1.2))          # a question: a wider view, room above for the signs
Q9 = lambda c: (c[0], c[1] - 150, round(c[2] * 1.2))
ZB = C("savanna", "zeb", "all", 1350, 0, -20); ZBP = WV("savanna", ["zeb"], floor=.74, top=.42, pad=.12)
ZT2 = (900, 620, 1350); ZT2P = (950, 600, 1850)    # the zebra's tail end, close
PAIR = (920, 640, 1650); PAIRP = (980, 560, 2300)          # two zebras close together
MH = (HX, 610, 1000); MHP = (HX, 600, 1150)                    # Mango hanging, whole
MHC = (HX, 700, 680); MHCP = (HX, 640, 820)                    # her face, close (upside down)
MTC = (HX, 470, 560); MTCP = (HX, 600, 900)                    # the tail round the branch, close
MSIT = (MX, 290, 1000); MSITP = (MX, 260, 1150)                # Mango sitting, whole
MCLUE = (HX, 620, 1200); MCLUEP = (HX, 540, 1300)              # the tail clue over the leaves
FB = C("arctic_eve", "fox", "all", 1300, 0, -60); FBP = WV("arctic_eve", ["fox"], floor=.72, top=.46, pad=.12)
FCLUE = (820, 720, 1500); FCLUEP = (760, 700, 1900)            # the drift with the fluffy tail
FCLUEC = (560, 780, 1000); FCLUECP = (560, 760, 1250)
CURLC = (960, 720, 1300); CURLCP = (960, 720, 1500)            # the fox asleep, curled up
BRD = (960, 560, 1700); BRDP = (960, 640, 2000)                # a picture board

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: a tail swishing behind a bush)
    S("savanna", CLUE, "Look! A tail is swishing behind the bush! Whose tail is it?", q=True, tag="hook: the tail", pcam=CLUEP, cam2=W(CLUE, 1.06), pcam2=W(CLUEP, 1.05),
      hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)],
      fx=[SWISH(0.2, "#{p}zt-sw", 6), *BUZZ(0.1, "#{p}fl", 10), RUSTLE("w:bush!", "#{p}bu-leaves")],
      words=[("e:it?", "?", .82, .16, 1.6, "sun", (.75, .3), 1.3)]),
    S("savanna", Q16(CLUE), "Is it a big animal, or a tiny one? What do you think?", q=True, tag="hook: big or tiny?", pause=3.2, pcam=Q9(CLUEP), cam2=W(Q16(CLUE), 1.04),
      hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)],
      fx=[SWISH(0.2, "#{p}zt-sw", 8), *BUZZ(0.1, "#{p}fl", 12), ("signs", "w:big", ["BIG", "TINY"], 0, "wait:2.0")]),
    S("zoo_eve", say="Big! I'm Milo the bluebird. Let's play Guess With Milo!", q=True, tag="hook: Milo", fx=[("hop", "w:Big!", "milo"), ("hop", "w:Guess", "milo")],
      words=[("w:Guess", "GUESS!", .8, .2, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *intro_shots(),
    S("paper_blue", BRD, "Three tails, and three mystery animals! Look closely, and say your guess.", q=True, tag="three tails", trans="iris", pcam=BRDP,
      props=[prop("q1", A.ztail, 420, 330, 1.05, p=(700, 300, .8)), prop("q2", A.mtail, 980, 430, .55, p=(960, 820, .5)), prop("q3", A.ftail, 1640, 560, .8, p=(1200, 1180, .62))],
      fx=[SWISH("w:Three", "#{p}q1-sw", 2), PULSE("w:mystery", "#{p}q2", 1.08), SWISH("w:closely,", "#{p}q3-sw", 2, 14)],
      words=[("w:guess.", "GUESS!", .5, .86, 1.0, "sun", (.5, .78), .9)]),
    # ---------------------------------------------------------------- PART 1: the zebra
    S("savanna", CLUE, "Here is the first tail. It has black stripes, and a black tuft at the end. Swish!", part=1, q=True, tag="tail 1", trans="iris", pcam=CLUEP, cam2=W(CLUE, 1.05), pcam2=W(CLUEP, 1.04),
      hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)],
      fx=[SWISH("w:Swish!", "#{p}zt-sw", 3), PULSE("w:tuft", "#{p}zt", 1.06), *BUZZ(0.1, "#{p}fl", 12)],
      words=[("w:stripes,", "STRIPES!", .3, .14, .9, "sun", (.5, .32), .8), ("w:tuft", "TUFT!", .66, .14, .9, "sun", (.5, .62), .8)]),
    S("savanna", CLUEC, "And look! Buzzy flies are flying all around it. Buzz, buzz!", part=1, tag="the flies", pcam=CLUECP, cam2=W(CLUEC, 1.06), pcam2=W(CLUECP, 1.04),
      hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)],
      fx=[*BUZZ(0.1, "#{p}fl", 14), SWISH("w:Buzz,:1", "#{p}zt-sw", 2)],
      words=[("w:Buzz,:1", "BUZZ!", .72, .16, 1.0, "sun", (.5, .32), .9)]),
    S("savanna", Q16(CLUE), "Is it the zebra? Or is it the elephant?", part=1, q=True, tag="question 1a", pause=3.2, pcam=Q9(CLUEP), cam2=W(Q16(CLUE), 1.04),
      hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)],
      fx=[SWISH(0.2, "#{p}zt-sw", 6), *BUZZ(0.1, "#{p}fl", 14), ("signs", "w:zebra?", ["ZEBRA", "ELEPHANT"], 0, "wait:2.0")]),
    S("savanna", ZB, "It is the zebra!", part=1, tag="the zebra", pause=1.2, pcam=ZBP, cam2=W(ZB, 1.04), pcam2=W(ZBP, 1.04),
      hide=["milo"], props=[BUSH()], fx=[HIDE("w:It", "#{p}bu", "the bush moves away: it is the zebra"), NOD("w:zebra!", "zeb"), ("face", 0.05, "zeb", "happy")],
      words=[("e:zebra!", "ZEBRA!", .3, .18, 1.2, "sun", (.5, .3), 1.0)]),
    S("savanna", ZT2, "Here is the fun fact. A zebra swishes its tail, to brush away buzzy flies. Swish!", part=1, tag="swish the flies", pcam=ZT2P, cam2=W(ZT2, 1.06), pcam2=W(ZT2P, 1.04),
      hide=["milo"], props=[FLY(ZX - 230, ZY - 300, "fl", .9)],
      fx=[*BUZZ(0.1, "#{p}fl", 8), ZSWISH("w:swishes", n=4), *SHOO("w:Swish!", "#{p}fl")],
      words=[("w:Swish!", "SWISH!", .2, .2, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", W(ZB, 1.05), "Let's count the flies. One, two, three! Swish, swish, swish!", part=1, q=True, tag="count the flies", pcam=W(ZBP, 1.03), cam2=W(ZB, 1.12), pcam2=W(ZBP, 1.08),
      hide=["milo"], props=[FLY(ZX - 230, ZY - 330, "fl", 1.0)],
      fx=[PULSE("w:One,", "#{p}fl-f0", 1.5), PULSE("w:two,", "#{p}fl-f1", 1.5), PULSE("w:three!", "#{p}fl-f2", 1.5), ZSWISH("w:Swish,:1", n=3), *SHOO("w:swish!", "#{p}fl")],
      words=[("w:One,", "1", .12, .2, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .26, .2, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .4, .2, 1.0, "sun", (.75, .3), .9)]),
    S("zoo_eve", say="Swish your arm, like a zebra's tail. Swish, swish!", part=1, q=True, tag="swish your arm", pause=2.8,
      fx=[("hop", "w:Swish:1", "milo"), ("hop", "w:Swish,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Swish,:2", "SWISH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("savanna", PAIR, "Zebras like to stand close together, with a friend. Hello, friend!", part=1, tag="two zebras", pcam=PAIRP, cam2=W(PAIR, 1.06), pcam2=W(PAIRP, 1.04),
      hide=["milo"], actors=[("zeb2", "zebra2", 640, 915, .8), ("zeb", "zebra", 1160, 935, .85)],
      fx=[NOD("w:close", "zeb"), NOD("w:friend.", "zeb2"), ("face", 0.05, "zeb", "happy"), ("face", 0.05, "zeb2", "happy")],
      words=[("w:friend.", "FRIENDS!", .5, .14, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", Q16(PAIR), "Hmm. Can a zebra swish the flies off its friend? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=Q9(PAIRP), cam2=W(Q16(PAIR), 1.04),
      hide=["milo"], actors=[("zeb2", "zebra2", 640, 915, .8), ("zeb", "zebra", 1160, 935, .85)], props=[FLY(930, 470, "fl", .9)],
      fx=[*BUZZ(0.1, "#{p}fl", 14), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", W(PAIR, .9), "Yes! Swish! The flies fly away from its friend. Thank you!", part=1, tag="swish for a friend", pcam=PAIRP, cam2=W(PAIR, .96),
      hide=["milo"], actors=[("zeb2", "zebra2", 640, 915, .8), ("zeb", "zebra", 1160, 935, .85)], props=[FLY(930, 470, "fl", .9)],
      fx=[*BUZZ(0.1, "#{p}fl", 2), ZSWISH("w:Swish!", n=3), *SHOO("w:fly", "#{p}fl"), NOD("w:Thank", "zeb2"), ("face", 0.05, "zeb2", "happy")],
      words=[("w:Yes!", "YES!", .3, .14, 1.1, "sun", (.5, .29), .8), ("w:Thank", "THANK YOU!", .66, .14, .9, "pill", (.5, .35), .7)]),
    S("savanna", (960, 600, 1920), "Zebras live on the big, grassy plains of Africa.", part=1, tag="grassy plains", pcam=(1100, 560, 2300), cam2=(960, 590, 1990), pcam2=(1100, 560, 2380),
      hide=["milo"], actors=[("zeb2", "zebra2", 1450, 905, .7, True), ("zeb", "zebra", 600, 935, .8)], fx=[("walk", "w:Zebras", "zeb", 160, 2.2), NOD("w:Africa.", "zeb2")],
      words=[("w:grassy", "GRASS!", .5, .14, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", ZB, "And they eat grass. Munch, munch, munch! Yummy, yummy grass!", part=1, tag="munch grass", pcam=ZBP, cam2=W(ZB, 1.06), pcam2=W(ZBP, 1.04),
      hide=["milo"], fx=[("to", "w:eat", "#{p}zeb-neck", {"rotation": 28, "svgOrigin": "160 -400", "duration": .6, "ease": "sine.inOut"}, "the zebra bends down to the grass"),
                         ("to", "w:Munch,:1", "#{p}zeb-jaw", {"y": 8, "duration": .16, "yoyo": True, "repeat": 9}, "the zebra munches")],
      words=[("w:Munch,:1", "MUNCH!", .7, .16, 1.0, "sun", (.5, .32), .9)]),
    S("savanna", W(ZT2, 1.1), "Say it with me. A zebra swishes the flies away!", part=1, q=True, tag="say it: swish the flies", pcam=W(ZT2P, 1.06), cam2=W(ZT2, 1.18), pcam2=W(ZT2P, 1.12),
      hide=["milo"], props=[FLY(ZX - 230, ZY - 300, "fl", .9)], fx=[*BUZZ(0.1, "#{p}fl", 6), ZSWISH("w:swishes", n=3), *SHOO("w:away!", "#{p}fl")],
      words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", Q16(ZB), "Quick check! What does a zebra's tail brush away? Flies, or leaves?", part=1, q=True, tag="question 1c", pause=3.2, pcam=Q9(ZBP), cam2=W(Q16(ZB), 1.04),
      hide=["milo"], props=[FLY(ZX - 230, ZY - 330, "fl", 1.0)], fx=[*BUZZ(0.1, "#{p}fl", 16), ("signs", "w:Flies,", ["FLIES", "LEAVES"], 0, "wait:2.0")]),
    S("savanna", (960, 600, 1920), "Flies! Great job, friends! Swish, swish!", part=1, tag="great job 1", pcam=(1100, 560, 2300), cam2=(960, 590, 1990),
      hide=["milo"], actors=[("zeb2", "zebra2", 1450, 905, .7, True), ("zeb", "zebra", 760, 935, .8)], fx=[ZSWISH(0.2, n=3), ZSWISH(0.2, "zeb2", 3), ("face", 0.02, "zeb", "happy")],
      words=[("w:Great", "GREAT!", .5, .16, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the spider monkey (Mango)
    S("canopy", MCLUE, "Here is the second tail. It is long and brown, and it curls around the branch! Whose tail is it?", part=2, q=True, tag="tail 2", trans="iris",
      pcam=MCLUEP, cam2=W(MCLUE, 1.05), pcam2=W(MCLUEP, 1.04), hide=["milo", "mango"], props=[JBUSH(), MT()],
      fx=[RUSTLE("w:second", "#{p}jb-leaves"), PULSE("w:curls", "#{p}mt-sq", 1.06, 2, "50% 0%")],
      words=[("w:long", "LONG!", .25, .16, .9, "sun", (.5, .3), .8), ("w:curls", "CURLY!", .75, .16, .9, "sun", (.5, .62), .8)]),
    S("canopy", Q16(MCLUE), "Is it the monkey? Or is it the giraffe?", part=2, q=True, tag="question 2a", pause=3.2, pcam=Q9(MCLUEP), cam2=W(Q16(MCLUE), 1.04),
      hide=["milo", "mango"], props=[JBUSH(), MT()], fx=[RUSTLE(0.4, "#{p}jb-leaves", 3), ("signs", "w:monkey?", ["MONKEY", "GIRAFFE"], 0, "wait:2.0")]),
    S("canopy", MH, "It is the spider monkey! Hello, Mango!", part=2, tag="it is Mango", pcam=MHP, cam2=W(MH, 1.04), pcam2=W(MHP, 1.04),
      hide=["milo"], fx=[DROP("w:It"), ("face", "w:Hello,", "mango", "happy")],
      words=[("w:monkey!", "MONKEY!", .25, .2, 1.1, "sun", (.3, .3), .7), ("w:Hello,", "HELLO!", .75, .2, 1.0, "pill", (.72, .3), .7)]),
    S("canopy", MTC, "Here is the fun fact. Mango's tail can grab, and hold on. Squeeze!", part=2, tag="grab and hold", pcam=MTCP, cam2=W(MTC, 1.08), pcam2=W(MTCP, 1.06),
      hide=["milo"], fx=[SQUEEZE("w:grab,"), SQUEEZE("w:Squeeze!")], words=[("w:Squeeze!", "SQUEEZE!", .25, .62, 1.0, "sun", (.5, .33), .85)]),
    S("paper_blue", BRD, "It holds on, just like an extra hand!", part=2, tag="board: extra hand", pcam=(960, 350, 2000),
      actors=[("m", "monkey_hang", 960, 300, .95)], props=[prop("br", A4.branch, 960, 300, 1.0, p=(960, 300, 1.0)), prop("hd", A4.hand_big, 1420, 640, .62, True, p=(1250, 700, .45))],
      fx=[SHOW("w:extra", "#{p}hd_w", "a big hand shows"), PULSE("w:hand!", "#{p}hd", 1.1)], words=[("w:extra", "EXTRA HAND!", .24, .62, 1.0, "sun", (.5, .33), .9)]),
    S("zoo", say="Squeeze your hands tight, like Mango's tail. Squeeze, squeeze!", part=2, q=True, tag="squeeze your hands", pause=2.8,
      fx=[("hop", "w:Squeeze:1", "milo"), ("hop", "w:Squeeze,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Squeeze,:2", "SQUEEZE!", .78, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("canopy", Q16(MSIT), "Hmm. Can Mango hang upside down, just by her tail? Yes, or no?", part=2, q=True, tag="question 2b", pause=3.2, pcam=Q9(MSITP), cam2=W(Q16(MSIT), 1.04),
      hide=["milo", "mango"], actors=[("ms", "monkey", MX, MY, MS)], fx=[NOD("w:Mango", "ms"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy", MH, "Yes! Upside down she goes. Look at her swing!", part=2, tag="upside down", pcam=MHP, cam2=W(MH, 1.06), pcam2=W(MHP, 1.04),
      hide=["milo"], fx=[DROP("w:Upside"), *DANGLE("w:swing!"), ("face", "w:swing!", "mango", "happy")],
      words=[("w:swing!", "WHEE!", .78, .3, 1.1, "sun", (.5, .33), .9)]),
    S("canopy", MHC, "Now her hands are free, to pick fruit. One fruit, two fruits! Yum!", part=2, q=True, tag="hands free for fruit", pcam=MHCP, cam2=W(MHC, 1.1), pcam2=W(MHCP, 1.08),
      hide=["milo", "mango"], actors=[("mf", "monkey_hangfruit", HX, HY, HS)], fx=[("face", 0.05, "mf", "happy"), PULSE("w:One", "#{p}mf-fl", 1.2), PULSE("w:two", "#{p}mf-fr", 1.2)],
      words=[("w:One", "1", .2, .3, 1.0, "sun", (.25, .3), .9), ("w:two", "2", .8, .3, 1.0, "sun", (.75, .3), .9)]),
    S("paper_pink", BRD, "And her tail is longer than her body! Look, so long!", part=2, tag="board: longer than her body", pcam=(960, 580, 2000),
      actors=[("m", "monkey", 760, 900, 1.0)], props=[prop("tu", A4.tail_up, 800, 760, 1.0, p=(800, 760, 1.0))],
      fx=[PULSE("w:tail", "#{p}tu", 1.05, 2, "0% 100%"), NOD("w:body!", "m")],
      words=[("w:longer", "LONGER!", .72, .2, 1.0, "sun", (.5, .33), .9)]),
    S("canopy", (960, 420, 1700), "With her hands and her tail, she swings from tree to tree. Swing!", part=2, tag="swing tree to tree", pcam=(1000, 420, 1700), cam2=(960, 420, 1780), pcam2=(1000, 420, 1780),
      hide=["milo"], fx=[("fromto", "w:swings", "#{p}mango_w", {"x": 700}, {"x": 1300, "duration": 2.4, "ease": "sine.inOut"}, "Mango swings along"),
                         ("to", "w:swings", "#{p}mango_w", {"y": "-=60", "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:Swing!", "SWING!", .5, .16, 1.1, "sun", (.5, .3), .9)]),
    S("canopy", Q16(MSIT), "Hmm. Is Mango's tail short, or long?", part=2, q=True, tag="question 2c", pause=3.2, pcam=Q9(MSITP), cam2=W(Q16(MSIT), 1.04),
      hide=["milo", "mango"], actors=[("ms", "monkey", MX, MY, MS)], fx=[NOD("w:short,", "ms"), ("signs", "w:short,", ["SHORT", "LONG"], 1, "wait:2.0")]),
    S("canopy", MH, "Long! A long, strong tail. Hold on, Mango!", part=2, tag="long and strong", pcam=MHP, cam2=W(MH, 1.08), pcam2=W(MHP, 1.06),
      hide=["milo"], fx=[SQUEEZE("w:strong"), ("face", 0.05, "mango", "happy")], words=[("w:Long!", "LONG!", .78, .3, 1.1, "sun", (.5, .33), .9)]),
    S("canopy", W(MH, 1.1), "Say it with me. A monkey's tail can grab and hold on!", part=2, q=True, tag="say it: grab and hold on", pcam=W(MHP, 1.06), cam2=W(MH, 1.16), pcam2=W(MHP, 1.12),
      hide=["milo"], fx=[SQUEEZE("w:grab")], words=[("w:Say", "SAY IT!", .78, .3, 1.1, "sun", (.5, .33), .9)]),
    S("paper_blue", Q16(BRD), "Quick check! What can Mango's tail do? Grab a branch, or brush flies?", part=2, q=True, tag="question 2d", pause=3.2, pcam=(960, 350, 2200), cam2=W(Q16(BRD), 1.04),
      actors=[("m", "monkey_hang", 960, 400, 1.15)], props=[prop("br", A4.branch, 960, 400, 1.0, p=(960, 400, 1.0))], fx=[("signs", "w:Grab", ["GRAB", "FLIES"], 0, "wait:2.0")]),
    S("canopy", MSIT, "Grab! Super, friends!", part=2, tag="super", pcam=MSITP, cam2=W(MSIT, 1.08), pcam2=W(MSITP, 1.06),
      hide=["milo", "mango"], actors=[("ms", "monkey", MX, MY, MS)], fx=[("face", 0.02, "ms", "happy"), NOD("w:Super,", "ms")],
      words=[("w:Super,", "SUPER!", .3, .2, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 3: the Arctic fox
    S("arctic_eve", FCLUE, "Here is the third tail. It is white, and big, and so fluffy! Whose tail is it?", part=3, q=True, tag="tail 3", trans="iris",
      pcam=FCLUEP, cam2=W(FCLUE, 1.05), pcam2=W(FCLUEP, 1.04), hide=["milo", "fox"], props=[DRIFT(), FT()],
      fx=[SWISH("w:third", "#{p}ft-sw", 3, 10), PULSE("w:fluffy!", "#{p}ft", 1.06, 2, "100% 50%")],
      words=[("w:white,", "WHITE!", .25, .16, .9, "sun", (.5, .3), .8), ("w:fluffy!", "FLUFFY!", .7, .16, .9, "sun", (.62, .37), .8)]),
    S("arctic_eve", Q16(FCLUE), "Is it the fox? Or is it the zebra?", part=3, q=True, tag="question 3a", pause=3.2, pcam=Q9(FCLUEP), cam2=W(Q16(FCLUE), 1.04),
      hide=["milo", "fox"], props=[DRIFT(), FT()], fx=[SWISH(0.3, "#{p}ft-sw", 5, 10), ("signs", "w:fox?", ["FOX", "ZEBRA"], 0, "wait:2.0")]),
    S("arctic_eve", FB, "It is the Arctic fox!", part=3, tag="the fox", pause=1.2, pcam=FBP, cam2=W(FB, 1.04), pcam2=W(FBP, 1.04),
      hide=["milo"], props=[DRIFT()], fx=[HIDE("w:It", "#{p}dr", "the snow drift goes: it is the fox"), NOD("w:fox!", "fox"), ("face", 0.05, "fox", "happy")],
      words=[("e:fox!", "FOX!", .3, .18, 1.3, "sun", (.5, .3), 1.0)]),
    S("arctic_eve", W(FB, 1.06), "Here is the fun fact. The Arctic fox lives where it is cold and snowy. Look at all the snow!", part=3, tag="cold and snowy", pcam=W(FBP, 1.03), cam2=W(FB, 1.12), pcam2=W(FBP, 1.08),
      hide=["milo"], props=SNOW(), fx=[PULSE("w:cold", "#{p}sf1", 1.2, 2), NOD("w:snowy.", "fox")],
      words=[("w:snowy.", "SNOWY!", .74, .3, 1.0, "sun", (.5, .3), .9)]),
    S("arctic_eve", CURLC, "Nap time! The fox curls up, and wraps its fluffy tail around its body.", part=3, tag="the fox curls up", pcam=CURLCP, cam2=W(CURLC, 1.06), pcam2=W(CURLCP, 1.04),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW("w:wraps", n=2), PULSE("w:curls", "#{p}fc", 1.04, 1, "50% 100%")],
      words=[("w:wraps", "WRAP!", .25, .2, 1.0, "sun", (.5, .3), .9)]),
    S("arctic_eve", Q16(CURLC), "Hmm. What is the fluffy tail like? A blanket, or a hat?", part=3, q=True, tag="question 3b", pause=3.2, pcam=Q9(CURLCP), cam2=W(Q16(CURLC), 1.04),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW(0.4, n=3), ("signs", "w:blanket,", ["BLANKET", "HAT"], 0, "wait:2.0")]),
    S("arctic_eve", W(CURLC, .86), "A blanket! The fluffy tail keeps the fox warm, when it sleeps. Cozy!", part=3, tag="a warm blanket", pcam=W(CURLCP, .9), cam2=W(CURLC, .92), pcam2=W(CURLCP, .94),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW("w:keeps", n=3)],
      words=[("w:blanket!", "BLANKET!", .3, .16, 1.0, "sun", (.5, .3), .9), ("w:Cozy!", "COZY!", .25, .32, 1.0, "pill", (.25, .37), .8)]),
    S("zoo_eve", say="Wrap your arms around you, like a cozy fox tail. Hug, hug!", part=3, q=True, tag="wrap your arms", pause=2.8,
      fx=[("hop", "w:Wrap", "milo"), ("hop", "w:Hug,:1", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Hug,:1", "HUG!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("arctic_eve", (960, 600, 1700), "Snow falls. Let's count the snowflakes. One, two, three!", part=3, q=True, tag="count the snowflakes", pcam=(960, 640, 2000), cam2=(960, 600, 1780), pcam2=(960, 640, 2080),
      hide=["milo", "fox"], props=[CURL(), *SNOW()], fx=[PULSE("w:One,", "#{p}sf0", 1.4), PULSE("w:two,", "#{p}sf1", 1.4), PULSE("w:three!", "#{p}sf2", 1.4)],
      words=[("w:One,", "1", .3, .44, .9, "sun", (.22, .44), .7), ("w:two,", "2", .5, .4, .9, "sun", (.5, .4), .7), ("w:three!", "3", .7, .44, .9, "sun", (.78, .44), .7)]),
    S("arctic_eve", Q16(CURLC), "Hmm. Does the tail keep the fox warm, or cold?", part=3, q=True, tag="question 3c", pause=3.2, pcam=Q9(CURLCP), cam2=W(Q16(CURLC), 1.04),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW(0.4, n=3), ("signs", "w:warm,", ["WARM", "COLD"], 0, "wait:2.0")]),
    S("arctic_eve", FB, "Warm! Good morning, fox! It wakes up, warm and happy.", part=3, tag="good morning fox", pcam=FBP, cam2=W(FB, 1.06), pcam2=W(FBP, 1.04),
      hide=["milo"], fx=[("face", "w:Good", "fox", "happy"), NOD("w:morning,", "fox"), NOD("w:happy.", "fox")],
      words=[("w:Warm!", "WARM!", .3, .18, 1.1, "sun", (.5, .3), .9), ("w:morning,", "GOOD MORNING!", .68, .18, .8, "pill", (.5, .37), .65)]),
    S("arctic_eve", W(FB, 1.1), "Say it with me. A fox's fluffy tail is a warm blanket!", part=3, q=True, tag="say it: a warm blanket", pcam=W(FBP, 1.06), cam2=W(FB, 1.16), pcam2=W(FBP, 1.12),
      hide=["milo"], fx=[("to", "w:fluffy", "#{p}fox-tail", {"rotation": -14, "svgOrigin": "-140 -160", "duration": .4, "yoyo": True, "repeat": 3}, "the fox swishes its tail"), NOD("w:blanket!", "fox")],
      words=[("w:Say", "SAY IT!", .3, .16, 1.1, "sun", (.5, .3), .9)]),
    S("arctic_eve", Q16(CURLC), "Quick check! When does the fox wrap up in its tail? When it sleeps, or when it eats?", part=3, q=True, tag="question 3d", pause=3.2, pcam=Q9(CURLCP), cam2=W(Q16(CURLC), 1.04),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW(0.4, n=3), ("signs", "w:sleeps,", ["SLEEPS", "EATS"], 0, "wait:2.0")]),
    S("arctic_eve", W(FB, 1.04), "When it sleeps! You remembered! Hooray!", part=3, tag="you remembered", pcam=W(FBP, 1.02), cam2=W(FB, 1.1), pcam2=W(FBP, 1.06),
      hide=["milo"], props=SNOW(), fx=[("face", 0.02, "fox", "happy"), NOD("w:remembered!", "fox")],
      words=[("w:remembered!", "YES!", .18, .18, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Swish, grab, and snuggle! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", (960, 560, 1500), "Whose tail swishes away the flies? The zebra, or the fox?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1560),
      props=[prop("q1", A.ztail, 960, 380, .9, p=(960, 560, .8)), FLY(800, 640, "fl", 1.4)], fx=[SWISH(0.2, "#{p}q1-sw", 8), *BUZZ(0.1, "#{p}fl", 14), ("signs", "w:zebra,", ["ZEBRA", "FOX"], 0, "wait:2.0"),
          ("to", "w:flies?", "#{p}fl", {"x": "+=260", "y": "-=60", "duration": 1.4, "ease": "sine.inOut"}, "the flies buzz across"), ("to", "w:fox?", "#{p}fl", {"x": "-=420", "y": "+=40", "duration": 1.8, "ease": "sine.inOut"}, "the flies buzz back")]),
    S("savanna", ZT2, "The zebra! Swish!", part=4, tag="quiz 1: the zebra", pcam=ZT2P, cam2=W(ZT2, 1.06),
      hide=["milo"], props=[FLY(ZX - 230, ZY - 300, "fl", .9)], fx=[ZSWISH(0.3, n=3), *SHOO("w:Swish!", "#{p}fl")], words=[("w:zebra!", "ZEBRA!", .2, .2, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper", (960, 560, 1500), "Whose tail holds on to the branch? The monkey, or the zebra?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1560),
      props=[prop("q2", A.mtail, 960, 420, .8, p=(960, 560, .75))], fx=[PULSE(0.4, "#{p}q2-sq", 1.05, 4, "50% 0%"), ("signs", "w:monkey,", ["MONKEY", "ZEBRA"], 0, "wait:2.0")]),
    S("canopy", MH, "The monkey! Hold on!", part=4, tag="quiz 2: the monkey", pcam=MHP, cam2=W(MH, 1.06),
      hide=["milo"], fx=[DROP(0.1), SQUEEZE("w:Hold"), ("face", 0.05, "mango", "happy")], words=[("w:monkey!", "MONKEY!", .78, .3, 1.1, "sun", (.5, .33), 1.0)]),
    S("paper", (960, 560, 1500), "Whose tail is a warm blanket? The fox, or the monkey?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1560),
      props=[prop("q3", A.ftail, 1220, 600, 1.0, p=(1180, 600, .8))], fx=[SWISH(0.3, "#{p}q3-sw", 6, 10), ("signs", "w:fox,", ["FOX", "MONKEY"], 0, "wait:2.0")]),
    S("arctic_eve", CURLC, "The fox! Cozy and warm!", part=4, tag="quiz 3: the fox", pcam=CURLCP, cam2=W(CURLC, 1.06),
      hide=["milo", "fox"], props=[CURL()], fx=[FTSW(0.3, n=3)], words=[("w:fox!", "FOX!", .25, .2, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "A tail to swish, a tail to grab, and a tail to keep warm. You guessed all three tails!", part=4, trans="iris", tag="recap",
      pcam=(960, 640, 2500), cam2=(960, 610, 1980),
      actors=[("rz", "zebra", 330, 930, .6), ("rm", "monkey", 960, 930, .95), ("rf", "arcticfox", 1560, 930, .85)],
      fx=[ZSWISH("w:swish,", "rz", 2), PULSE("w:grab,", "#{p}rm_w", 1.08), PULSE("w:warm.", "#{p}rf_w", 1.08), ("face", "w:guessed", "rz", "happy"), ("face", "w:guessed", "rm", "happy"), ("face", "w:guessed", "rf", "happy")],
      words=[("w:swish,", "1", .17, .14, 1.0, "sun", (.18, .2), .9), ("w:grab,", "2", .5, .14, 1.0, "sun", (.18, .5), .9), ("w:warm.", "3", .82, .14, 1.0, "sun", (.18, .78), .9)]),
    S("zoo_eve", say="Swish your arm, squeeze your hands, and hug yourself!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Swish", "milo"), ("hop", "w:squeeze", "milo"), ("hop", "w:hug", "milo")],
      words=[("w:hug", "HUG!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("savanna", (960, 600, 1920), "Thank you, zebra, Mango and fox! Next time, guess with me again!", part=4, tag="goodbye friends", pcam=(1100, 560, 2300), cam2=(960, 590, 1990),
      hide=["milo"], actors=[("zeb", "zebra", 620, 935, .7), ("mg", "monkey", 1120, 935, .8), ("fx", "arcticfox", 1560, 935, .75)],
      fx=[ZSWISH(0.2, n=3), NOD("w:Mango", "mg"), NOD("w:fox!", "fx"), ("face", 0.02, "zeb", "happy"), ("face", 0.02, "mg", "happy"), ("face", 0.02, "fx", "happy")],
      words=[("w:Next", "SEE YOU!", .5, .14, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .16, .66, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # every question and quiz shot pulls out 20% (9:16 15%) during its thinking time: sign motion alone read as no visual change (IMPROVE gc_ep11, zc_ep26; zc_ep30 render 1: 8.8 s at question 2b, 8.2 s at quiz 1)
    if _s.get("pause", 0) >= 3.0 and (_s["tag"].startswith("question") or _s["tag"] in ("quiz 1", "quiz 2", "quiz 3", "hook: big or tiny?")):
        _s["cam2"] = W(_s["cam"], 1.2)
        if _s["pcam"]: _s["pcam2"] = W(_s["pcam"], 1.06 if _s["place"] == "canopy" else 1.15)      # the canopy ends below the hill: a 15% wider 9:16 view showed a strip under it
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep30_short1", "title": "Whose Striped Tail Is Swishing? Guess With Milo", "band": ("WHOSE STRIPY", "TAIL?"), "thumb_text": "SWISH!", "part": 1,
     "extra_first": [S("savanna", CLUEC, "A tail is swishing behind the bush! Can you guess whose?", part=1, q=True, tag="hook: whose tail?", pcam=CLUECP, pcam2=W(CLUECP, 1.06), cam2=W(CLUEC, 1.08),
                       hide=["milo", "zeb"], props=[BUSH(), ZT(), FLY(560, 760)], fx=[SWISH(0.1, "#{p}zt-sw", 5), *BUZZ(0.1, "#{p}fl", 10)],
                       words=[("w:whose?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep30_short2", "title": "Whose Tail Curls Around the Branch? Guess With Milo", "band": ("WHOSE CURLY", "TAIL?"), "thumb_text": "HOLD ON!", "part": 2,
     "extra_first": [S("canopy", MCLUE, "A long tail is curled around the branch! Can you guess whose?", part=2, q=True, tag="hook: whose curly tail?", pcam=MCLUEP, pcam2=W(MCLUEP, 1.06), cam2=W(MCLUE, 1.08),
                       hide=["milo", "mango"], props=[JBUSH(), MT()], fx=[RUSTLE(0.2, "#{p}jb-leaves", 3), PULSE("w:curled", "#{p}mt-sq", 1.06, 2, "50% 0%")],
                       words=[("w:whose?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep30_short3", "title": "Whose Fluffy Tail Is in the Snow? Guess With Milo", "band": ("WHOSE FLUFFY", "TAIL?"), "thumb_text": "COZY!", "part": 3,
     "extra_first": [S("arctic_eve", FCLUE, "A fluffy white tail is poking out of the snow! Can you guess whose?", part=3, q=True, tag="hook: whose fluffy tail?", pcam=FCLUEP, pcam2=W(FCLUEP, 1.06), cam2=W(FCLUE, 1.08),
                       hide=["milo", "fox"], props=[DRIFT(), FT()], fx=[SWISH(0.2, "#{p}ft-sw", 4, 10)],
                       words=[("w:whose?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep30": {"place": "savanna", "cam": (900, 620, 1400), "props": [(A.bigbush, ZX + 90, ZY + 30, 1.05), (A.ztail, 700, 540, .9), (A.flies, 520, 760, 1.1)],
                "actors": [("milo", 1430, 600, .75, True, "")], "words": [("WHO?", 470, 200, 200, "sun")]},
    "zc_ep30_short1": {"place": "savanna", "cam": (740, 640, 1100), "props": [(A.bigbush, ZX + 90, ZY + 30, 1.05), (A.ztail, 700, 520, .9), (A.flies, 540, 700, 1.1)],
                       "words": [("SWISH!", 540, 330, 190, "sun")]},
    "zc_ep30_short2": {"place": "canopy", "cam": (1000, 560, 1000), "props": [(A.mtail, HX, HY, 1.0)], "words": [("HOLD ON!", 540, 1620, 170, "sun")]},
    "zc_ep30_short3": {"place": "arctic_eve", "cam": (960, 820, 1100), "props": [(A18.fox_curl, 960, 900, .9)], "words": [("COZY!", 540, 1620, 190, "sun")]},
}
