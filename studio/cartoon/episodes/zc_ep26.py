"""zc_ep26: "Where Does a Baby Monkey Ride?" - Jungle week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: Coco (Mango's
friend, the spider monkey mama of zc_ep04) on the treetop branch with something small holding on to her tummy: "Where does a baby monkey ride?",
and the first answer-sign question inside the first 15 s ("Who is holding on to Coco's tummy? A baby, or a ball?"). Milo says his name after the
hook; the main intro right after the hook and again as the last shots; Milo's like-and-subscribe goodbye right before the closing intro.
Three parts ("first the tummy, then the back, and always close to Mama"), each cut whole into one Short:
1. the tummy: a spider monkey mama has one baby at a time; it is born with fur and with its eyes open; at first it holds on to Mama's tummy
   and goes everywhere with her,
2. the back: when it is bigger and stronger, the baby rides on Mama's back (a piggyback ride); after its first few months; its tail wraps round
   Mama's tail, like a seat belt,
3. close to Mama: the baby drinks Mama's milk; Mama cleans her baby's fur; later it climbs off and explores on its own, but stays close to Mama.
Quiz, recap, goodbye to Coco, her baby and Mango (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 2 2026, about 1:40 PM ET (pages read by the session's page reader, which quoted these verbatim; each under 125 characters):
 [NGK] National Geographic Kids, "Spider Monkey" (kids.nationalgeographic.com/animals/mammals/spider-monkey):
   "Females usually give birth to only a single baby each year or two."   "Young monkeys are carried on their mothers' stomachs until about 16 weeks old."
   "Then they are strong enough to ride on their mothers' backs."
 [TZ] Toronto Zoo, "Black-handed spider monkey": "a single offspring is born."   "The young is carried on the mother's abdomen for about four months,
   and then carried on the back."   "Infants use their prehensile tail to hold onto the mother's tail."
 [HZ] Honolulu Zoo, "Black-handed spider monkey": "The baby is continuously carried by the mother, clinging to her ventrum"
   "at about 5 months of age it will begin riding on her back."   "It will be dependent on its mother's milk for 2 years."
   "most of their social grooming is mothers grooming their young."   "but they will still stay close to her."
 [NEPC] New England Primate Conservancy, "Guiana Spider Monkey": "wrapping it around his mother's tail like a seat belt while he rides on his mother's back."
   "After birth, babies spend the first 2 to 3 months clinging to their mother."   "At 6 to 9 months, they ride on their mother's back."
   "At around 10 months, they begin to explore their environment on their own,"   "remaining within about 16 feet (5 m) of their mother."
 [IFAW] IFAW, "Spider monkeys": "Baby spider monkeys are born fully furred and spend the first 16 weeks of their lives on their mothers' stomachs"
   "before transitioning to riding on their mothers' backs."   "often resulting in the juveniles remaining in close proximity to their mothers for several years"
 [BZ] Connecticut's Beardsley Zoo, "Spider monkey infant born" (Aug 24 2023): "Born fully furred with its eyes open,"
   "the baby will spend its first 16 weeks of life carried on its mother's stomach, until it's strong enough to be carried on her back."
 [CZ] Chester Zoo, "First glimpse of rare newborn spider monkey" (Feb 19 2024): "Olive will cling to mum's belly for a few months,"
 Not readable today (nothing taken from it): National Geographic "Spider Monkeys" (permission timeout).
 Said as: one baby at a time [NGK, TZ]; born with fur, and with its eyes open [BZ, IFAW]; at first it holds on to Mama's tummy and goes everywhere
 with her [NGK, TZ, IFAW, HZ "continuously carried", CZ]; for its first few months [CZ "a few months"; the pages give 16 weeks to 5 months, so no
 number is said]; when it is bigger and stronger it rides on Mama's back [NGK, BZ, IFAW, TZ]; its tail holds on to Mama's tail, like a seat belt
 [TZ, NEPC]; it drinks Mama's milk [HZ]; Mama cleans her baby's fur [HZ "mothers grooming their young"]; later it explores on its own but stays
 close to Mama [NEPC, HZ, IFAW].
 Read but NOT said: poachers and mothers killed (IFAW), distress calls, males attacking infants (NEPC white-bellied page): kid safety; every number
 (weeks, months, years, feet); "every year or two".
 Kid safety: the baby always holds on, nobody falls, nobody is lost (the little explorer stays close and comes back). Copy-me moves: hold up one
 finger, hug yourself, pat your back, wiggle an arm like a tail, pretend to brush your hair, three little steps and back.
 Coco is a girl (zc_ep04, zc_ep06); Mango is a girl (bible: "spider monkey, she").
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_zc_ep06 as A6          # the treetop places and Mango's friends (read only)
import art_zc_ep04 as A4          # badge (read only)
import art_zc_ep26 as A           # Coco with her baby (tummy / back), tailbelt, milk, comb, dash
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

for _k in A6.FUR: kit.PT[_k] = kit.PT["monkey"]; kit.BOX[_k] = kit.BOX["monkey"]
kit.PT["monkey_mbelly"] = dict(kit.PT["monkey"], baby=(0, -160)); kit.BOX["monkey_mbelly"] = kit.BOX["monkey"]
kit.PT["monkey_mback"] = dict(kit.PT["monkey"], baby=(168, -404)); kit.BOX["monkey_mback"] = (-170, 250, -480)

EP = {"id": "zc_ep26", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Where Does a Baby Monkey Ride?", "thumb_text": "PIGGYBACK!", "series": "Animal Facts with Milo",
      "description": ("Where does a baby monkey ride? Find out with Milo the bluebird, Mango the spider monkey and her friend Coco, a spider monkey mama "
                      "with her little baby! A gentle jungle animal lesson for ages 2-6 with questions to answer, things to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that a spider monkey mama has one baby at a time, born with fur and with its eyes open; that a tiny baby holds on to its "
                      "mama's tummy, and when it is bigger and stronger it rides on her back, with its tail wrapped around her tail like a seat belt; and that "
                      "the baby drinks its mama's milk, gets its fur cleaned, and explores on its own while staying close to its mama.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (Spider Monkey); Toronto Zoo (Black-handed spider monkey); Honolulu Zoo "
                      "(Black-handed spider monkey); New England Primate Conservancy (Guiana Spider Monkey); IFAW (Spider monkeys); Connecticut's Beardsley "
                      "Zoo (spider monkey infant); Chester Zoo (newborn spider monkey)."),
      "tags": ["baby monkey", "where does a baby monkey ride", "spider monkey", "baby spider monkey", "monkey piggyback", "monkeys for kids",
               "jungle animals for kids", "animal babies for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Milo the bluebird", "The Animated Zoo"]}

MY = 432                                                      # the treetop branch
MANGO = ("mango", "monkey", 520, MY, .62)
BELLY = [MANGO, ("coco", "monkey_mbelly", 1080, MY, .7)]       # Coco, her tiny baby on her tummy
BACK = [MANGO, ("coco", "monkey_mback", 1080, MY, .7)]         # Coco, her bigger baby on her back
APART = [MANGO, ("coco", "monkey_c", 1080, MY, .7), ("baby", "monkey_b", 1300, MY, .36)]     # the little explorer beside her
TREE = BELLY
STAGES = {"canopy": TREE, "figtree": TREE, "blossom": TREE, "canopy_eve": TREE,
          "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)], **INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras on the branch
TW = (800, 300, 1400); TWP = WV("canopy", ["mango", "coco"], stage=BELLY, floor=.66, top=.44, pad=.06)       # the branch, both monkeys
TWQ = (800, 250, 1560); TWPQ = WV("canopy", ["mango", "coco"], stage=BELLY, floor=.72, top=.5, pad=.06)
_R = lambda c, dx=30: (c[0] + dx, c[1], c[2])     # stills r2: the baby's head touched the right edge of the back two-shot in 9:16: wider, a little to the right
TWPK = _R(WV("canopy", ["mango", "coco"], stage=BACK, floor=.66, top=.44, pad=.15)); TWPKQ = _R(WV("canopy", ["mango", "coco"], stage=BACK, floor=.72, top=.5, pad=.15))
TWPKS = _R(WV("canopy", ["mango", "coco"], stage=[MANGO, ("coco", "monkey_mback", 1200, MY, .7)], floor=.66, top=.44, pad=.15))     # after Coco's three swings
AWPX = WV("canopy", ["coco", "baby"], stage=[MANGO, ("coco", "monkey_c", 1080, MY, .7), ("baby", "monkey_b", 1500, MY, .36)], floor=.68, top=.44, pad=.15)   # the explorer at the far end
CC = (1080, 300, 900); CCP = WV("canopy", ["coco"], stage=BELLY, floor=.68, top=.42, pad=.12)                   # Coco, whole
CQ = (1080, 250, 1250); CQP = WV("canopy", ["coco"], stage=BELLY, floor=.72, top=.52, pad=.12)                  # Coco, a question: her head low
BC = (1080, 300, 720); BCP = (1080, 250, 1100)                                                                 # her tummy and the tiny baby, close
KC = (1120, 290, 860); KCP = WV("canopy", ["coco"], stage=BACK, floor=.68, top=.42, pad=.1)                     # Coco with the baby on her back
KQ = (1110, 240, 1250); KQP = WV("canopy", ["coco"], stage=BACK, floor=.72, top=.52, pad=.1)
AW = (1200, 300, 1300); AWP = WV("canopy", ["coco", "baby"], stage=APART, floor=.68, top=.44, pad=.08)          # Coco and the little explorer
AQ = (1200, 250, 1450); AQP = WV("canopy", ["coco", "baby"], stage=APART, floor=.72, top=.52, pad=.08)
BBC = (1300, 340, 640); BBP = (1300, 360, 760)                                                                # the little explorer, close

# ------------------------------------------------------------------ boards (paper)
ONE_A = [("m", "monkey_mbelly", 900, 900, 1.15)]
ONEC = (960, 640, 1500); ONECP = (920, 560, 1700)
ONEB = lambda hidden=True: prop("n1", A4.badge(1), 1340, 520, 1.6, hidden, p=(1180, 560, 1.1))
TWO_A = [("m1", "monkey_mbelly", 640, 900, .95), ("m2", "monkey_mback", 1240, 900, .95)]
TWOC = (960, 600, 1700); TWOCP = (950, 720, 2050)
DASH = lambda hidden=False: prop("da", A.dash, 940, 520, 1.0, hidden, p=(940, 420, .8))
BELTC = (960, 600, 1500); BELTCP = (960, 820, 1500)
BELT = lambda baby_hidden=False: prop("tb", A.tailbelt, 960, 600, 1.0, p=(960, 860, .62))
HIDE_BABY_TAIL = ("to", 0, "#{p}tb-baby", {"opacity": 0, "duration": .01}, "")
MILK_A = [("m", "monkey_mbelly", 900, 900, 1.15)]
MILK = lambda hidden=True: prop("mk", A.milk, 1180, 560, 1.2, hidden, p=(1120, 560, .9))
MILKC = (960, 640, 1500); MILKCP = (940, 560, 1700)
Q16 = lambda c: (c[0], c[1] - 10, round(c[2] * 1.12))       # question views on a board: a little wider, room for the signs on top
Q9 = lambda c: (c[0], c[1] - 180, round(c[2] * 1.12))       # 9:16 question views on a board: the picture low, under the two stacked signs


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def BOB(at, who="coco", n=2): return ("to", at, f"#{{p}}{who}-bb", {"y": "-=12", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the baby wiggles")
def HUG(at, who="coco", n=2): return ("to", at, f"#{{p}}{who}-bb", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "the baby hugs tight")
def TAILW(at, who="coco", n=3): return ("to", at, f"#{{p}}{who}-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "the tail wiggles")
def SWING(at, who="coco", dx=160, d=1.6): return ("walk", at, who, dx, d)
def BRUSH(at, n=3): return ("to", at, "#{p}cb", {"x": "-=24", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "brush, brush")


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: something small holds on to Coco's tummy)
    S("canopy", (1080, 320, 980), "Where does a baby monkey ride? Look at Coco's tummy!", q=True, tag="hook: look at the tummy", pcam=CCP, cam2=(1080, 320, 820), pcam2=W(CCP, .94),
      fx=[BOB(0.4), BOB("w:tummy!"), ("face", 0.02, "coco", "happy")],
      words=[("e:ride?", "?", .78, .2, 1.8, "sun", (.75, .3), 1.2)]),
    S("canopy", CQ, "Who is holding on to Coco's tummy? A baby, or a ball?", q=True, tag="hook: baby or ball?", pause=3.2, pcam=CQP, pcam2=W(CQP, 1.03), cam2=W(CQ, .95),
      fx=[HUG("w:holding"), ("signs", "w:baby,", ["BABY", "BALL"], 0, "wait:2.0"), BOB("wait:2.1")]),
    S("zoo", say="A baby! I'm Milo the bluebird. Let's find out where a baby monkey rides!", q=True, tag="hook: Milo", fx=[("hop", "w:baby!", "milo")],
      words=[("w:baby!", "A BABY!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo", 900)),
    *intro_shots(),
    S("canopy", TW, "Hello, Mango! Mango's friend Coco is a spider monkey mama.", q=True, tag="Mango and Coco", trans="iris", pcam=TWP, cam2=W(TW, 1.05),
      fx=[("hop", "w:Mango!", "mango"), ("hop", "w:mama.", "coco")],
      words=[("w:Mango!", "MANGO", .2, .2, 1.0, "pill", (.3, .3), .8), ("w:mama.", "COCO", .7, .2, 1.0, "pill", (.7, .3), .8)]),
    # ---------------------------------------------------------------- PART 1: the tummy
    S("canopy", BC, "Riding place number one! The baby holds on to Mama's tummy.", part=1, q=True, tag="place 1", pcam=BCP, pcam2=W(BCP, 1.05), cam2=W(BC, 1.06),
      fx=[HUG("w:holds"), BOB("w:tummy.")],
      words=[("w:one!", "1", .18, .2, 1.4, "sun", (.25, .3), 1.2), ("w:tummy.", "TUMMY!", .8, .2, 1.0, "sun", (.7, .3), .85)]),
    S("canopy", CQ, "Hmm. How many babies does a spider monkey mama have at a time? One, or five?", part=1, q=True, tag="question 1a", pause=3.2, pcam=CQP, pcam2=W(CQP, .97), cam2=W(CQ, .95),
      fx=[("signs", "w:One,", ["1", "5"], 0, "wait:2.0")]),
    S("paper", ONEC, "Just one baby at a time! One baby, to hug and to hold.", part=1, tag="board: one baby", pcam=ONECP, cam2=W(ONEC, 1.04), actors=ONE_A,
      props=[ONEB()], fx=[SHOW("w:one", "#{p}n1_w", "a big 1"), PULSE("w:One:2", "#{p}n1", 1.15, 1), HUG("w:hug", "m")],
      words=[("w:one", "ONE BABY!", .5, .1, 1.0, "sun", (.5, .32), .85)]),
    S("zoo", say="Hold up one finger. Just one, like one little baby!", part=1, q=True, tag="one finger", pause=2.8, fx=[("hop", "w:Hold", "milo"), ("hop", "w:one,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:finger.", "1", .8, .3, 1.3, "sun", (.5, .33), 1.1), ("w:one,", "JUST ONE!", .8, .55, .9, "sun", (.5, .42), .8)], **MILO("zoo", 940)),
    S("canopy", W(CQ, .96), "Hmm. Is a new baby spider monkey born with fur? Yes, or no?", part=1, q=True, tag="question 1x", pause=3.2, pcam=W(CQP, .98), pcam2=W(CQP, 1.02), cam2=W(CQ, 1.0),
      fx=[BOB("w:fur?"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy", W(BC, .92), "A baby spider monkey is born with fur, and with its eyes open.", part=1, tag="fur and eyes open", pcam=BCP, pcam2=W(BCP, 1.04), cam2=W(BC, .86),
      fx=[BOB("w:fur,"), ("face", "w:eyes", "coco", "wow")],
      words=[("w:fur,", "FUR!", .2, .2, 1.1, "sun", (.3, .3), .95), ("w:open.", "EYES OPEN!", .78, .2, .9, "sun", (.7, .36), .8)]),
    S("canopy", W(BC, 1.1), "The baby peeks out at Milo. Peekaboo!", part=1, tag="peekaboo", pcam=W(BCP, 1.1), cam2=W(BC, 1.16),
      fx=[BOB("w:peeks"), HUG("w:Peekaboo!"), ("face", "w:Peekaboo!", "coco", "happy")], words=[("w:Peekaboo!", "PEEKABOO!", .78, .2, .9, "sun", (.5, .33), .8)]),
    S("canopy", W(CQ, 1.04), "Hmm. Does the baby hold on to Coco's tummy, or to her ear?", part=1, q=True, tag="question 1b", pause=3.2, pcam=W(CQP, 1.04), pcam2=W(CQP, 1.0), cam2=W(CQ, .98),
      fx=[("signs", "w:tummy,", ["TUMMY", "EAR"], 0, "wait:2.0")]),
    S("canopy", BC, "Her tummy! The tiny baby clings tight, and goes everywhere with Mama.", part=1, tag="clings tight", pcam=BCP, cam2=W(BC, 1.08),
      fx=[HUG("w:clings", n=3), ("face", "w:tummy!", "coco", "happy")], words=[("w:tight,", "HOLD TIGHT!", .78, .2, .95, "sun", (.5, .33), .85)]),
    S("figtree", TW, "Coco climbs along the branch, and the baby holds on. Hug, hug!", part=1, tag="climb and hold", trans="iris", pcam=TWP, cam2=W(TW, .94),
      fx=[SWING("w:climbs", "coco", -140, 2.0), HUG("w:Hug,:1", n=2), ("hop", "w:holds", "mango")],
      words=[("w:Hug,:1", "HUG, HUG!", .55, .2, 1.0, "sun", (.5, .32), .85)]),
    S("zoo_eve", say="Give yourself a big hug, like the baby. Hug, hug!", part=1, q=True, tag="hug yourself", pause=2.8, fx=[("hop", "w:Give", "milo"), ("hop", "w:Hug,:1", "milo")],
      words=[("w:hug,", "HUG!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("figtree", (1300, 300, 970), "Say it with me. First, the tummy!", part=1, q=True, tag="say it: tummy", move={"coco": (1300, MY, .7)}, pcam=WV("figtree", ["coco"], stage=[MANGO, ("coco", "monkey_mbelly", 1300, MY, .7)], floor=.68, top=.42, pad=.12),
      cam2=(1300, 300, 900), fx=[HUG("w:tummy!")], words=[("w:Say", "SAY IT!", .22, .22, 1.1, "sun", (.5, .35), .9)]),
    S("figtree", TWQ, "Quick check! Does a tiny baby monkey ride on Mama's tummy? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=TWPQ, pcam2=W(TWPQ, .98), cam2=W(TWQ, .96),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("figtree", BC, "Yes! On Mama's tummy. Great job, friends!", part=1, tag="great job 1", pcam=BCP, cam2=W(BC, 1.06),
      fx=[("face", 0.02, "coco", "happy"), ("hop", "w:Great", "coco")], words=[("w:Great", "GREAT!", .8, .2, 1.2, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the back
    S("blossom", W(TW, 1.02), "Riding place number two! The baby grows bigger, and stronger.", part=2, q=True, tag="place 2", trans="iris", actors=BACK, pcam=TWPK, cam2=W(TW, 1.08),
      fx=[BOB("w:bigger,"), ("hop", "w:stronger.", "coco")],
      words=[("w:two!", "2", .14, .2, 1.4, "sun", (.25, .3), 1.2), ("w:stronger.", "STRONGER!", .55, .2, .95, "sun", (.62, .39), .85)]),
    S("blossom", KQ, "Hmm. Where does a bigger baby ride? On Mama's back, or on a leaf?", part=2, q=True, tag="question 2a", pause=3.2, actors=BACK, pcam=KQP, pcam2=W(KQP, .97), cam2=W(KQ, .95),
      fx=[("signs", "w:back,", ["BACK", "LEAF"], 0, "wait:2.0")]),
    S("blossom", KC, "On her back! A piggyback ride!", part=2, tag="piggyback", actors=BACK, pcam=KCP, cam2=W(KC, .92),
      fx=[BOB("w:back!"), ("face", "w:piggyback", "coco", "happy")], words=[("w:piggyback", "PIGGYBACK!", .3, .2, .95, "sun", (.5, .32), .8)]),
    S("blossom", TWQ, "Hmm. Is the baby riding on Coco's back, or on Mango's back?", part=2, q=True, tag="question 2x", pause=3.2, actors=BACK, pcam=TWPKQ, pcam2=W(TWPKQ, 1.22), cam2=W(TWQ, 1.15),
      fx=[BOB("w:baby"), ("hop", "w:Coco's", "coco"), ("hop", "w:Mango's", "mango"), ("signs", "w:Coco's", ["COCO", "MANGO"], 0, "wait:2.0")]),     # render 1: 8.5 s without a change (pace_check; the Short 8.2 s): hops, and a slow pull-out in both pictures
    S("blossom", KC, "On Coco's back! Mama gives the piggyback ride.", part=2, tag="Coco's back", actors=BACK, pcam=W(KCP, 1.04), cam2=W(KC, .94),
      fx=[BOB("w:back!"), ("hop", "w:Mama", "coco")], words=[("w:Coco's", "COCO!", .22, .2, 1.1, "sun", (.5, .32), .9)]),
    S("paper_pink", TWOC, "First the tummy, then the back!", part=2, tag="board: first, then", pcam=TWOCP, cam2=W(TWOC, 1.04), actors=TWO_A,
      props=[DASH(True)], fx=[HUG("w:tummy,", "m1"), SHOW("w:then", "#{p}da_w", "an arrow"), BOB("w:back!", "m2")],
      words=[("w:First", "1", .18, .14, 1.2, "sun", (.25, .3), 1.1), ("w:back!", "2", .82, .14, 1.2, "sun", (.75, .3), 1.1)]),
    S("paper_pink", W(TWOC, .92), "After its first few months, the baby is strong enough to ride on Mama's back.", part=2, tag="board: strong enough", pcam=W(TWOCP, .97), cam2=W(TWOC, .9), actors=TWO_A,
      props=[DASH()], fx=[PULSE("w:strong", "#{p}da", 1.12, 2), BOB("w:ride", "m2", 3)],
      words=[("w:strong", "STRONG!", .5, .12, 1.0, "sun", (.5, .3), .85)]),
    S("zoo", say="Pat your back, where a baby would ride. Pat, pat, pat!", part=2, q=True, tag="pat your back", pause=3.0, fx=[("hop", "w:Pat:1", "milo"), ("hop", "w:pat:2", "milo"), ("hop", "w:pat:4", "milo")],
      words=[("w:pat:2", "PAT, PAT!", .8, .3, .95, "sun", (.5, .33), .8)], **MILO("zoo", 1300)),
    S("blossom", KC, "Look at the baby's little tail. Where does it go?", part=2, q=True, tag="the baby's tail", actors=BACK, pcam=KCP, pcam2=W(KCP, 1.05), cam2=W(KC, 1.06), pause=.6,
      fx=[TAILW("w:tail.")], words=[("w:tail.", "TAIL!", .2, .2, 1.1, "sun", (.3, .3), .95)]),
    S("paper_blue", Q16(BELTC), "Hmm. What does the baby's tail hold on to? Mama's tail, or a flower?", part=2, q=True, tag="question 2b", pause=3.2, pcam=Q9(BELTCP), pcam2=W(Q9(BELTCP), 1.04), cam2=W(Q16(BELTC), 1.04),
      props=[BELT()], fx=[HIDE_BABY_TAIL, ("signs", "w:tail,", ["TAIL", "FLOWER"], 0, "wait:2.0")]),
    S("paper_blue", BELTC, "Mama's tail! The baby's tail wraps around it, like a seat belt.", part=2, tag="board: seat belt", pcam=BELTCP, cam2=W(BELTC, 1.04),
      props=[BELT()], fx=[HIDE_BABY_TAIL, SHOW("w:wraps", "#{p}tb-baby", "the baby's tail wraps round Mama's tail"), PULSE("w:belt.", "#{p}tb-baby", 1.06, 2)],
      words=[("w:belt.", "SEAT BELT!", .5, .12, 1.0, "sun", (.5, .31), .85)]),
    S("paper_blue", W(BELTC, 1.1), "Click! Now the baby is safe and snug.", part=2, tag="board: click", pcam=W(BELTCP, 1.06), cam2=W(BELTC, 1.16),
      props=[BELT(), prop("h1", art2.heart, 1300, 380, 1.0, True, p=(1150, 640, .8))], fx=[PULSE("w:Click!", "#{p}tb-baby", 1.08, 1), SHOW("w:safe", "#{p}h1_w", "a heart"), PULSE("w:snug.", "#{p}h1", 1.2, 1)],
      words=[("w:Click!", "CLICK!", .25, .14, 1.1, "sun", (.4, .31), .9)]),
    S("zoo_eve", say="Wiggle your arm, like a long monkey tail. Wiggle, wiggle!", part=2, q=True, tag="wiggle like a tail", pause=2.8, fx=[("hop", "w:Wiggle:1", "milo"), ("hop", "w:wiggle:2", "milo")],
      words=[("w:wiggle:2", "WIGGLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 1300)),
    S("blossom", (860, 300, 1450), "Let's count Coco's swings! One, two, three!", part=2, q=True, tag="count the swings", actors=BACK, pcam=TWPKS, cam2=(860, 300, 1480),
      fx=[SWING("w:One,", "coco", 40, .5), SWING("w:two,", "coco", 40, .5), SWING("w:three!", "coco", 40, .5), BOB("w:three!")],
      words=[("w:One,", "1", .3, .14, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .14, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .7, .14, 1.0, "sun", (.75, .3), .9)]),
    S("blossom", W(KC, 1.12), "Say it with me. Then, the back!", part=2, q=True, tag="say it: back", actors=BACK, pcam=W(KCP, 1.12), cam2=W(KC, 1.2),
      fx=[BOB("w:back!")], words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .35), .9)]),
    S("canopy", TWQ, "Quick check! Does a bigger baby ride on Mama's back? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, actors=BACK, pcam=TWPKQ, pcam2=W(TWPKQ, .98), cam2=W(TWQ, .96),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy", KC, "Yes! A piggyback ride. Super!", part=2, tag="super", actors=BACK, pcam=KCP, cam2=W(KC, 1.06),
      fx=[("face", 0.02, "coco", "happy"), ("hop", "w:Super!", "coco")], words=[("w:Super!", "SUPER!", .2, .2, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 3: close to Mama
    S("canopy_eve", W(CC, 1.06), "And what else does Coco do for her baby? Let's see!", part=3, q=True, tag="place 3", trans="iris", pcam=CCP, cam2=W(CC, 1.12),
      fx=[BOB("w:baby?"), ("face", 0.02, "coco", "happy")], words=[("w:Let's", "3", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:baby?", "?", .8, .2, 1.6, "sun", (.7, .32), 1.2)]),
    S("canopy_eve", CQ, "Hmm. What does a baby monkey drink? Mama's milk, or juice?", part=3, q=True, tag="question 3a", pause=3.2, pcam=CQP, pcam2=W(CQP, .97), cam2=W(CQ, .95),
      fx=[("signs", "w:milk,", ["MILK", "JUICE"], 0, "wait:2.0")]),
    S("paper", MILKC, "Mama's milk! A baby spider monkey drinks its mama's milk.", part=3, tag="board: milk", pcam=MILKCP, cam2=W(MILKC, 1.04), actors=MILK_A,
      props=[MILK()], fx=[SHOW("w:milk!", "#{p}mk_w", "a drop of milk"), PULSE("w:drinks", "#{p}mk", 1.15, 2), HUG("w:mama's:2", "m")],
      words=[("w:milk!", "MILK!", .5, .1, 1.1, "sun", (.5, .31), .9)]),
    S("canopy_eve", AQ, "Hmm. Does Mama clean her baby's fur? Yes, or no?", part=3, q=True, tag="question 3x", pause=3.2, actors=APART, pcam=AQP, pcam2=W(AQP, .97), cam2=W(AQ, .95),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy_eve", AW, "Mama cleans her baby's fur, too. Brush, brush!", part=3, tag="cleaning fur", actors=APART, pcam=AWP, cam2=W(AW, .94),
      props=[prop("cb", A.comb, 1260, 250, .6, True, p=(1260, 250, .6))],
      fx=[("arm", "w:cleans", "coco", "r", -55), SHOW("w:fur,", "#{p}cb_w", "brush lines"), BRUSH("w:Brush,:1"), ("face", "w:Brush,:1", "baby", "happy")],
      words=[("w:Brush,:1", "BRUSH!", .78, .2, 1.0, "sun", (.5, .32), .85)]),
    S("zoo", say="Pretend to brush your hair. Brush, brush, brush!", part=3, q=True, tag="brush your hair", pause=3.0, fx=[("hop", "w:Pretend", "milo"), ("hop", "w:brush:1", "milo"), ("hop", "w:brush:3", "milo")],
      words=[("w:Brush,:1", "BRUSH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("canopy_eve", W(AW, 1.04), "When the baby is bigger, it climbs off, and explores on its own.", part=3, tag="explores", actors=APART, pcam=AWPX, cam2=W(AW, 1.1),
      fx=[("walk", "w:climbs", "baby", 200, 1.6), ("face", "w:explores", "baby", "wow")], words=[("w:explores", "EXPLORE!", .5, .2, 1.0, "sun", (.5, .32), .85)]),
    S("canopy_eve", AQ, "Hmm. Does the little explorer go far away, or stay close to Mama?", part=3, q=True, tag="question 3b", pause=3.2, actors=APART, pcam=AQP, pcam2=W(AQP, 1.22), cam2=W(AQ, 1.15),
      fx=[("hop", "w:Hmm.", "baby"), ("hop", "wait:1.0", "coco"), ("signs", "w:far", ["FAR", "CLOSE"], 1, "wait:2.0")]),
    S("canopy_eve", AW, "It stays close to Mama! Mama is always right there.", part=3, tag="stays close", actors=APART, pcam=AWP, cam2=W(AW, .94),
      props=[prop("h2", art2.heart, 1190, 230, .8, True, p=(1190, 220, .7))],
      fx=[("walk", "w:stays", "baby", -60, .8), SHOW("w:close", "#{p}h2_w", "a heart"), PULSE("w:Mama!", "#{p}h2", 1.2, 1), ("hop", "w:right", "coco"), ("face", 0.02, "baby", "happy")],
      words=[("w:close", "CLOSE!", .78, .2, 1.0, "sun", (.5, .33), .85)]),
    S("canopy_eve", W(AW, 1.08), "Then it hurries back to Mama, for a big hug!", part=3, tag="back for a hug", actors=APART, pcam=W(AWP, 1.08), cam2=W(AW, 1.14),
      props=[prop("h4", art2.heart, 1170, 240, .8, True, p=(1170, 230, .7))],
      fx=[("walk", "w:hurries", "baby", -120, 1.0), SHOW("w:hug!", "#{p}h4_w", "a heart"), ("hop", "w:hug!", "coco")], words=[("w:hug!", "HUG!", .78, .2, 1.1, "sun", (.5, .33), .9)]),
    S("canopy_eve", (1340, 330, 760), "Let's count the baby's little steps! One, two, three!", part=3, q=True, tag="count the steps", hide=["coco"], actors=APART, pcam=BBP, cam2=(1340, 330, 800),
      fx=[("walk", "w:One,", "baby", 40, .4), ("walk", "w:two,", "baby", 40, .4), ("walk", "w:three!", "baby", 40, .4)],
      words=[("w:One,", "1", .5, .2, 1.1, "sun", (.25, .3), 1.0), ("w:two,", "2", .68, .2, 1.1, "sun", (.5, .3), 1.0), ("w:three!", "3", .86, .2, 1.1, "sun", (.75, .3), 1.0)]),
    S("zoo_eve", say="Take three little steps, and come back. One, two, three!", part=3, q=True, tag="three steps", pause=2.8, fx=[("hop", "w:Take", "milo"), ("hop", "w:One,", "milo"), ("hop", "w:three:2", "milo")],
      words=[("w:back.", "COME BACK!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 1300)),
    S("canopy_eve", W(AW, .9), "Say it with me. Babies stay close to Mama!", part=3, q=True, tag="say it: close", actors=APART, pcam=W(AWP, .94), cam2=W(AW, .84),
      fx=[("hop", "w:close", "baby"), ("hop", "w:Mama!", "coco")], words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .35), .9)]),
    S("blossom", AQ, "Quick check! Does a young spider monkey stay close to its mama? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, actors=APART, pcam=AQP, pcam2=W(AQP, 1.22), cam2=W(AQ, 1.15),
      fx=[("hop", "w:Quick", "baby"), ("hop", "wait:1.0", "coco"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("blossom", AW, "Yes! Close to Mama, always. You remembered!", part=3, tag="you remembered", actors=APART, pcam=AWP, cam2=W(AW, 1.06),
      fx=[("face", 0.02, "baby", "happy"), ("hop", "w:Yes!", "baby"), ("hop", "w:remembered!", "coco")], words=[("w:Yes!", "YES!", .78, .2, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Tummy, back, and close to Mama! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("canopy", CQ, "Where does a tiny baby monkey ride first? On the tummy, or on the back?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=CQP, cam2=W(CQ, .95),
      fx=[("signs", "w:tummy,", ["TUMMY", "BACK"], 0, "wait:2.0")]),
    S("canopy", BC, "On the tummy!", part=4, tag="quiz 1: tummy", pcam=BCP, cam2=W(BC, 1.06), fx=[HUG("w:tummy!", n=2)],
      words=[("w:tummy!", "TUMMY!", .8, .2, 1.2, "sun", (.5, .32), 1.0)]),
    S("blossom", KQ, "Where does a bigger baby ride? On the back, or in a nest?", part=4, q=True, tag="quiz 2", pause=3.2, actors=BACK, pcam=KQP, cam2=W(KQ, .95),
      fx=[("signs", "w:back,", ["BACK", "NEST"], 0, "wait:2.0")]),
    S("blossom", KC, "On the back! A piggyback ride!", part=4, tag="quiz 2: back", actors=BACK, pcam=KCP, cam2=W(KC, 1.06), fx=[BOB("w:back!")],
      words=[("w:back!", "BACK!", .2, .2, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper_blue", Q16(BELTC), "What does the baby's tail hold? Mama's tail, or a banana?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=Q9(BELTCP), cam2=W(Q16(BELTC), 1.04),
      props=[BELT()], fx=[HIDE_BABY_TAIL, ("signs", "w:tail,", ["TAIL", "BANANA"], 0, "wait:2.0")]),
    S("paper_blue", BELTC, "Mama's tail! Like a seat belt.", part=4, tag="quiz 3: tail", pcam=BELTCP, cam2=W(BELTC, 1.04), props=[BELT()],
      fx=[PULSE("w:tail!", "#{p}tb-baby", 1.08, 2)], words=[("w:tail!", "TAIL!", .5, .12, 1.2, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper_pink", (960, 600, 1800), "First the tummy, then the back, and always close to Mama. You found where a baby monkey rides!", part=4, trans="iris", tag="recap",
      pcam=(950, 720, 2100), cam2=(960, 610, 1900), actors=TWO_A, props=[DASH(), prop("h3", art2.heart, 940, 300, 1.1, p=(940, 280, .9))],
      fx=[HUG("w:tummy,", "m1"), BOB("w:back,", "m2"), PULSE("w:close", "#{p}h3", 1.2, 1)],
      words=[("w:tummy,", "1", .18, .14, 1.1, "sun", (.25, .3), 1.0), ("w:back,", "2", .82, .14, 1.1, "sun", (.75, .3), 1.0), ("w:close", "3", .5, .07, 1.1, "sun", (.5, .25), 1.0)]),
    S("zoo_eve", say="Hug yourself. Pat your back. And wiggle like a tail!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Hug", "milo"), ("hop", "w:Pat", "milo"), ("hop", "w:wiggle", "milo")],
      words=[("w:wiggle", "WIGGLE!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("canopy_eve", W(TW, 1.04), "Thank you, Coco, little baby, and Mango! Have a happy day of climbing and swinging!", part=4, tag="goodbye Coco", actors=BACK, pcam=W(TWPK, 1.04), cam2=W(TW, 1.1),
      fx=[("hop", "w:Coco,", "coco"), BOB("w:baby,"), ("hop", "w:Mango!", "mango"), ("hop", "w:happy", "mango"), SWING("w:swinging!", "coco", 80, .8)],
      words=[("w:happy", "HAPPY DAY!", .5, .2, 1.0, "sun", (.5, .35), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .16, .66, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
MANGO_X = (520 - 110, 520 + 110, MY - 270)      # Mango's reach on the branch (x left, x right, head top)
def _whole(c, portrait=False):
    w = c[2] * 9 / 16 if portrait else c[2]; h = c[2] if portrait else c[2] * 9 / 16
    return c[0] - w / 2 < MANGO_X[0] and c[0] + w / 2 > MANGO_X[1] and c[1] - h / 2 < MANGO_X[2]
for _s in SHOTS:        # Mango only where she is whole in both pictures; otherwise she is not on the branch in that shot (stills r1: cut at the left edge)
    if _s["place"] in ("canopy", "figtree", "blossom", "canopy_eve") and not _s.get("say_only") and _s["cam"] and "mango" not in _s["hide"]:
        if not (_whole(_s["cam"]) and _whole(_s["cam2"] or _s["cam"]) and (_s["pcam"] is None or (_whole(_s["pcam"], True) and _whole(_s["pcam2"] or _s["pcam"], True)))): _s["hide"].append("mango")
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep26_short1", "title": "What Is on This Monkey's Tummy?", "band": ("WHAT IS ON", "HER TUMMY?"), "thumb_text": "HUG!", "part": 1,
     "extra_first": [S("canopy", W(BC, 1.06), "What is on this monkey's tummy?", part=1, q=True, tag="hook: on her tummy?", hide=["mango"], pcam=W(BCP, 1.08), pcam2=W(BCP, 1.14), cam2=W(BC, 1.12),
                       fx=[BOB(0.3), HUG("w:monkey's")], words=[("w:this", "?", .8, .2, 1.8, "sun", (.78, .36), 1.5)])]},
    {"id": "zc_ep26_short2", "title": "Why Does a Baby Monkey Ride Piggyback?", "band": ("PIGGYBACK", "RIDE?"), "thumb_text": "HOLD ON!", "part": 2,
     "extra_first": [S("blossom", W(KC, 1.06), "Why does a baby monkey ride piggyback?", part=2, q=True, tag="hook: piggyback?", hide=["mango"], actors=BACK, pcam=W(KCP, 1.06), pcam2=W(KCP, 1.12), cam2=W(KC, 1.12),
                       fx=[BOB(0.3), TAILW("w:baby")], words=[("w:baby", "?", .2, .2, 1.8, "sun", (.25, .36), 1.5)])]},
    {"id": "zc_ep26_short3", "title": "Does a Baby Monkey Stay Close to Mama?", "band": ("CLOSE TO", "MAMA?"), "thumb_text": "EXPLORE!", "part": 3,
     "extra_first": [S("canopy_eve", W(AW, 1.02), "Does a baby monkey stay close to Mama?", part=3, q=True, tag="hook: close to Mama?", hide=["mango"], actors=APART, pcam=W(AWP, 1.1), pcam2=W(AWP, 1.16), cam2=W(AW, 1.08),
                       fx=[("walk", 0.3, "baby", 120, 1.0), ("walk", "w:close", "baby", -120, 1.0)], words=[("w:stay", "?", .2, .2, 1.8, "sun", (.25, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep26": {"place": "canopy", "cam": (1120, 280, 900), "actors": [("monkey_mback", 1080, MY, .7, False, "")], "words": [("PIGGYBACK!", 520, 170, 150, "sun")]},
    "zc_ep26_short1": {"place": "canopy", "cam": (1080, 330, 760), "actors": [("monkey_mbelly", 1080, MY, .7, False, "")], "words": [("HUG!", 540, 1620, 220, "sun")]},
    "zc_ep26_short2": {"place": "blossom", "cam": (1150, 300, 640), "actors": [("monkey_mback", 1080, MY, .7, False, "")], "words": [("HOLD ON!", 540, 1620, 180, "sun")]},
    "zc_ep26_short3": {"place": "canopy_eve", "cam": (1300, 340, 640), "actors": [("monkey_b", 1300, MY, .36, False, "")], "words": [("EXPLORE!", 540, 1620, 170, "sun")]},
}
