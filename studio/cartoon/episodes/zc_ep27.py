"""zc_ep27: "How Do Polar Bears Swim?" - Arctic week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts", "VIRAL PACKAGING",
"MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: Poppy the polar bear cub at the
edge of the ice, looking at the water: "Can a polar bear swim?", and the first answer-sign question inside the first 15 s ("Can Poppy swim? Yes,
or no?"). Milo says his name after the hook; the main intro right after the hook and again as the last shots; Milo's like-and-subscribe goodbye
right before the closing intro. Three parts ("Poppy's three swim secrets"), each cut whole into one Short:
1. the front paws paddle: polar bears are very strong swimmers; they paddle with their big front paws, dog-paddle style; a paw can be about
   30 cm across (as wide as a school ruler),
2. the back legs steer: the back legs are held flat behind and steer, like a boat's rudder,
3. how long: polar bears can swim for hours at a time, far across the sea, without a rest; they can swim under the water too: the nose closes,
   they see well under the water, and they can stay under for more than a minute.
Quiz, recap, goodbye to Poppy (no "Bye-bye"), the like-and-subscribe line, the intro.
zc_ep13 (live) already taught that the fat keeps a polar bear warm in the water and helps it float, and that it cools off in the chilly water:
not repeated here.

FACTS, read at the source on Dec 3 2026, about 2:05-2:10 AM ET (pages read by the session's page reader, which quoted these verbatim):
 [SW] SeaWorld, "All About Polar Bears - Adaptations" (seaworld.org/animals/all-about/polar-bears/adaptations/):
   "Polar bears are strong swimmers; they swim across bays or wide leads without hesitation."
   "They can swim for several hours at a time over long distances."   "A polar bear's front paws propel them through the water dog-paddle style."
   "The hind feet and legs are held flat and are used as rudders."   "A polar bear's nostrils close when under water."
   "They can remain submerged for more than one minute."
 [SDZ] San Diego Zoo Wildlife Alliance, Animals and Plants, "Polar Bear" (animals.sandiegozoo.org/animals/polar-bear):
   "They have been known to swim more than 60 miles (about 100 kilometers) without rest in search of food,"
   "using their broad front feet for paddling and their back legs like rudders to steer."   "Polar bears can see well underwater,"
   "Small bumps on the pads of their large, wide paws may add traction"   "these strong swimmers"
 [NGK] National Geographic Kids, "Polar Bear": "They are very strong swimmers, and their large front paws, which they use to paddle, are slightly webbed."
   "Polar bears use their large front paws to paddle through icy water"
 [NG] National Geographic, "Polar Bear": the same two sentences as NGK about strong swimmers and large front paws that paddle.
 [AMNH] American Museum of Natural History, OLogy card 288 "polar bear": "They are powerful swimmers, using their large front paws as paddles and their
   back paws to steer."   "Underwater, their ears lay flat and their nostrils close."
 [SDZ-21] San Diego Zoo Wildlife Alliance, "21 Cool Polar Bear Facts": "Polar bears have been known to swim more than 60 miles (100 kilometers) without rest"
 [CZ] Wilder Institute's Calgary Zoo, "Polar Bears": "incredibly strong swimmers, able to swim for hours at a time."   "A polar bear's paws can be 30 centimetres across."
 Not readable today (nothing taken from it): Toronto Zoo "Polar bear" (the page reader's permission for its redirect timed out).
 Said as: polar bears are very strong swimmers [NGK, NG, SW, SDZ, AMNH, CZ]; they paddle with their big front paws [NGK, NG, SDZ, AMNH, SW];
 dog-paddle style [SW]; a polar bear's paw can be as wide as this ruler, 30 cm [CZ "30 centimetres across"; the ruler drawn is a 30 cm school
 ruler]; the back legs stay flat behind and steer, like a boat's rudder [SW, SDZ, AMNH]; they can swim for hours at a time [SW, CZ]; far across the
 sea without a rest [SDZ, SDZ-21, SW "over long distances"]; they can swim under the water [SW "remain submerged"]; the nose closes under the water
 [SW, AMNH]; they can see well under the water [SDZ]; they can stay under for more than a minute [SW].
 Read but NOT said: hunting seals and searching for food (kept out of a swimming lesson for ages 2-6), the loss of sea ice and longer, tiring swims
 (sad, and not this lesson's question), every number except the 30 cm of the ruler (60 miles, 6 mph, 3 minutes 10 seconds, depths), "slightly webbed"
 (not drawn), ears lying flat (not drawn).
 Kid safety: Poppy swims happily in calm water, nobody is in danger, nobody is cold or tired; the copy-me moves are paddling arms, spreading
 fingers, wiggling feet together, pinching the nose closed (no breath holding is asked for), and swimming in place.
 Poppy is a girl (zc_ep13, zc_ep15, zc_ep18).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep10, art_za_ep11 as A11, art_zc_ep12 as A12
import art_zc_ep13 as A13        # paw_sole, splash, water_front (read only)
import art_zc_ep27 as A          # Poppy swimming (bear_swim), the Arctic sea place, sea_glass, ruler, boat, turn_arrow, clock, nose, bubbles, swirl
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

kit.PT["bear_swim"] = {"head": (240, -300), "eye": (246, -330), "body": (-10, -212), "top": (214, -440), "paw": (266, -60), "back": (-260, -150), "feet": (0, 0), "all": (40, -230)}
kit.BOX["bear_swim"] = (-350, 380, -450)

EP = {"id": "zc_ep27", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Do Polar Bears Swim?", "thumb_text": "PADDLE!", "series": "Animal Facts with Milo",
      "description": ("How do polar bears swim? Find Poppy the polar bear cub's three swim secrets with Milo the bluebird! A gentle Arctic animal lesson "
                      "for ages 2-6 with questions to answer, strokes to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that polar bears are very strong swimmers that paddle with their big front paws, dog-paddle style, and a paw can be "
                      "about 30 cm across; that their back legs stay flat behind them and steer, like a boat's rudder; and that polar bears can swim for "
                      "hours at a time, far across the sea, and swim under the water too, where their nose closes and they can see well.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSeaWorld (All About Polar Bears: Adaptations); San Diego Zoo Wildlife Alliance (Polar Bear; 21 Cool Polar "
                      "Bear Facts); National Geographic Kids (Polar Bear); National Geographic (Polar Bear); American Museum of Natural History (OLogy: "
                      "polar bear); Wilder Institute's Calgary Zoo (Polar Bears)."),
      "tags": ["how do polar bears swim", "polar bear swimming", "polar bear facts for kids", "polar bear", "arctic animals for kids",
               "polar bear paws", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

SY = A.SEA_Y                                                   # the water line of "arctic_sea" (600)
POP = ("bear", "bear", 1100, 930, 1.0)
SWIMMER = ("bear", "bear_swim", 960, SY + 215, 1.0)            # Poppy swimming: her back and head above the water line, her legs under it
STAGES = {
    "arctic": [POP], "arctic_low": [POP], "arctic_eve": [POP], "snowbottom": [("bear", "bear", 1100, 935, 1.0)],
    "arctic_sea": [SWIMMER],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras: Poppy on the ice (16:9, 9:16)
BB = C("arctic", "bear", "all", 1400, 20, -70); BBP = WV("arctic", ["bear"], floor=.72, top=.44, pad=.1)
BQ = C("arctic", "bear", "all", 1650, 20, -110); BQP = WV("arctic", ["bear"], floor=.74, top=.5, pad=.12)
BH = C("arctic", "bear", "head", 800, -60, -30); BHP = V("arctic", "bear", "head", 1200, -60, -40)
# ------------------------------------------------------------------ cameras: Poppy in the sea (side view, legs under the water)
SV = (990, 600, 1500); SVP = (975, 455, 1800)        # Poppy swimming, whole (9:16: three sizes, 1450 / 1800 / 2200, so two shots in a row differ by 20% or more)
SQ = (990, 560, 1750); SQP = (975, 287, 2200)        # a question: room for the signs on top
PC = (1170, 600, 1250); PCP = (975, 496, 1450)       # her front paws, close (stills r1: 950 wide cut the paws and the head; 9:16 r1: a close 9:16 view cut her body at the edge, so 9:16 holds her whole at 1450)
BC = (760, 600, 1250); BCP = (975, 496, 1450)        # her back legs, close
DIVE = {"bear": (960, 1190, .9)}                                                                   # Poppy under the water
DV = (1000, 880, 1400); DVP = (1020, 900, 1650)
GLASS = lambda: prop("gl", A.sea_glass, 960, SY, 1.0, p=(960, SY, 1.0))
SWIRL = lambda x=1320, y=780: prop("sw", A.swirl, x, y, .9, True, p=(x, y, .8))
BUB = lambda x=1290, y=900: prop("bu", A.bubbles, x, y, .9, True, p=(x, y, .9))

# ------------------------------------------------------------------ boards (paper)
PAWB = lambda y=520, s=.72, p=(960, 620, .66): prop("pw", A13.paw_sole, 960, y, s, p=p)        # stills r1: at .9 the paw touched the top edge
RULER = lambda hidden=True, y=880, s=.7, p=(960, 940, .64): prop("ru", A.ruler, 960, y, s, hidden, p=p)
PAWC = (960, 640, 1500); PAWCP = (960, 700, 1750)
BOAT = lambda: prop("bt", A.boat, 960, 700, 1.25, p=(960, 820, .95))
TURN = lambda hidden=True: prop("ta", A.turn_arrow, 1340, 420, .8, hidden, p=(1150, 560, .6))     # stills r1: it lay on the flag
BOATC = (960, 560, 1500); BOATCP = (960, 640, 1750)
CLOCK = lambda: prop("ck", A.clock, 960, 560, 1.0, p=(960, 700, .82))
CLOCKC = (960, 600, 1500); CLOCKCP = (960, 660, 1750)
NOSE = lambda: prop("nz", A.nose, 960, 560, 1.15, p=(960, 720, .9))
NOSEC = (960, 600, 1500); NOSECP = (960, 680, 1750)
Q16 = lambda c: (c[0], c[1] - 20, round(c[2] * 1.12))       # question views on a board: a little wider, room for the signs on top
Q9 = lambda c: (c[0], c[1] - 160, round(c[2] * 1.12))       # 9:16 question views on a board: the picture low, under the two stacked signs


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def PADDLE(at, n=3, who="bear"):          # a dog-paddle stroke: the near front paw sweeps back, the far one follows half a stroke later
    return [("to", at, f"#{{p}}{who}-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the front paw paddles"),
            ("to", at, f"#{{p}}{who}-fl2", {"rotation": 50, "svgOrigin": "96 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut", "delay": .34}, "the other front paw paddles")]
def STEER(at, n=2, who="bear"):           # the flat back legs tilt like a rudder
    return [("to", at, f"#{{p}}{who}-bl", {"rotation": -16, "svgOrigin": "-106 -170", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the back legs steer"),
            ("to", at, f"#{{p}}{who}-bl2", {"rotation": -16, "svgOrigin": "-150 -170", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def BOB(at, n=2, who="bear"): return ("to", at, f"#{{p}}{who}", {"y": "-=18", "duration": .42, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} bobs in the water")
def GLIDE(at, dx=120, d=2.0, who="bear"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} swims forward")
def RUDDER(at, n=2): return ("to", at, "#{p}bt-rud", {"rotation": 28, "svgOrigin": "-250 -10", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the rudder turns")
def SPIN(at, turns=2, d=2.4): return [("to", at, "#{p}ck-long", {"rotation": 360 * turns, "svgOrigin": "0 0", "duration": d, "ease": "none"}, "the clock's long hand goes round"),
                                      ("to", at, "#{p}ck-short", {"rotation": 30 * turns, "svgOrigin": "0 0", "duration": d, "ease": "none"}, "")]
def RISE(at, d=2.4): return ("fromto", at, "#{p}bu-b0,#{p}bu-b1,#{p}bu-b2,#{p}bu-b3,#{p}bu-b4", {"y": 40}, {"y": -160, "duration": d, "ease": "none", "stagger": .12}, "bubbles rise")


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Poppy at the edge of the ice, looking at the water)
    S("arctic", (1000, 640, 1500), "Can a polar bear swim? Poppy is looking at the water!", q=True, tag="hook: can a polar bear swim?", pcam=BBP, cam2=(1040, 650, 1300), pcam2=W(BBP, .92),
      fx=[("lookat", 0.3, "bear", 10), ("lookat", "w:water!", "bear", 18), ("nod", "w:Poppy", "bear")],
      words=[("e:swim?", "SWIM?", .78, .2, 1.2, "sun", (.5, .33), 1.0)]),
    S("arctic", BQ, "Hmm. Can Poppy swim in the icy water? Yes, or no?", q=True, tag="hook: yes or no?", pause=3.2, pcam=BQP, pcam2=W(BQP, .9), cam2=W(BQ, .86),
      fx=[("lookat", "w:Poppy", "bear", 0), ("hop", "w:icy", "bear"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("zoo", say="Yes! I'm Milo the bluebird. Let's find out how polar bears swim!", q=True, tag="hook: Milo", fx=[("hop", "w:Yes!", "milo"), ("hop", "w:swim!", "milo")],
      words=[("w:Yes!", "YES!", .8, .2, 1.1, "sun", (.5, .33), .9)], **MILO("zoo", 900)),
    *intro_shots(),
    S("arctic_sea", SV, "Splash! Here is Poppy, in the water. Hello, Poppy!", q=True, tag="hello Poppy in the water", trans="iris", pcam=SVP, cam2=W(SV, 1.08), pcam2=W(SVP, 1.06),
      props=[GLASS(), prop("sp", A13.splash, 760, SY, 1.0, True, p=(760, SY, .9))],
      fx=[SHOW(0.1, "#{p}sp_w", "a splash"), ("to", 1.0, "#{p}sp_w", {"opacity": 0, "duration": .4}, ""), *PADDLE("w:Poppy,", 4), BOB("w:Hello,"), ("face", 0.05, "bear", "happy")],
      words=[("e:Splash!", "SPLASH!", .17, .24, 1.1, "sun", (.5, .33), .9), ("w:Hello,", "HELLO!", .5, .1, 1.0, "pill", (.5, .33), .9)]),
    # ---------------------------------------------------------------- PART 1: the front paws paddle
    S("arctic_sea", SQ, "Hmm. Is a polar bear a strong swimmer? Yes, or no?", part=1, q=True, tag="question 1x", trans="iris", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[*PADDLE("w:strong", 2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic_sea", W(SV, .94), "Yes! Polar bears are very strong swimmers. Paddle, paddle, paddle!", part=1, tag="strong swimmers", pcam=SVP, pcam2=W(SVP, 1.06), cam2=W(SV, 1.04),
      props=[GLASS()], fx=[*PADDLE("w:Yes!", 6), GLIDE("w:strong", 90, 2.4), BOB("w:Paddle,:1")], words=[("w:strong", "STRONG!", .32, .14, 1.0, "sun", (.5, .33), .9)]),
    S("arctic_sea", PC, "Swim secret number one! Look at Poppy's big front paws.", part=1, q=True, tag="secret 1", pcam=PCP, pcam2=W(PCP, 1.06), cam2=W(PC, 1.08),
      props=[GLASS()], fx=[PULSE("w:paws.", "#{p}bear-fl", 1.08, 2, "50% 0%"), BOB("w:Look", 1)],
      words=[("w:one!", "1", .2, .12, 1.4, "sun", (.25, .3), 1.2), ("w:paws.", "PAWS!", .82, .12, 1.0, "sun", (.72, .33), .9)]),
    S("arctic_sea", SQ, "Hmm. What does she do with her front paws? Paddle, or clap?", part=1, q=True, tag="question 1a", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[BOB("w:front"), ("signs", "w:Paddle,", ["PADDLE", "CLAP"], 0, "wait:2.0")]),
    S("arctic_sea", W(SV, .9), "She paddles! Her big front paws push the water. Stroke, stroke!", part=1, tag="paddles", pcam=SVP, pcam2=W(SVP, 1.06), cam2=W(SV, .82),
      props=[GLASS(), SWIRL()], fx=[*PADDLE("w:paddles!", 5), SHOW("w:push", "#{p}sw_w", "the water swirls back"), GLIDE("w:push", 100, 2.4), PULSE("w:Stroke,:1", "#{p}sw", 1.15, 2)],
      words=[("w:paddles!", "PADDLE!", .32, .14, 1.0, "sun", (.5, .33), .9)]),
    S("arctic_sea", W(PC, .92), "Reach forward, and push back. Reach, and push!", part=1, tag="reach and push", pcam=W(PCP, .96), pcam2=W(PCP, 1.06), cam2=W(PC, 1.04),
      props=[GLASS(), SWIRL(1330, 790)], fx=[("to", "w:Reach:1", "#{p}bear-fl", {"rotation": -14, "svgOrigin": "140 -170", "duration": .4, "ease": "sine.out"}, "the paw reaches forward"),
          ("to", "w:push:1", "#{p}bear-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .45, "ease": "sine.in"}, "the paw pushes back"), SHOW("w:push:1", "#{p}sw_w", "the water swirls back"),
          ("to", "w:Reach,:2", "#{p}bear-fl", {"rotation": -14, "svgOrigin": "140 -170", "duration": .4, "ease": "sine.out"}, ""), ("to", "w:push!:2", "#{p}bear-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .45, "ease": "sine.in"}, ""),
          PULSE("w:push!:2", "#{p}sw", 1.15, 1)],
      words=[("w:Reach:1", "REACH!", .22, .12, 1.0, "sun", (.3, .33), .9), ("w:push:1", "PUSH!", .82, .12, 1.0, "sun", (.72, .33), .9)]),
    S("arctic_sea", PC, "Polar bears swim like a dog paddling. A dog paddle!", part=1, tag="dog paddle", pcam=SVP, pcam2=W(SVP, .96), cam2=W(PC, 1.1),
      props=[GLASS()], fx=[*PADDLE("w:swim", 5), BOB("w:dog:2", 1)], words=[("w:dog:2", "DOG PADDLE!", .27, .12, .95, "sun", (.5, .33), .8)]),
    S("zoo", say="Paddle your arms, like a polar bear. Paddle, paddle!", part=1, q=True, tag="paddle your arms", pause=2.8, fx=[("hop", "w:Paddle:1", "milo"), ("hop", "w:Paddle,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Paddle,:2", "PADDLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper", Q16(PAWC), "Hmm. Are a polar bear's paws big, or tiny?", part=1, q=True, tag="question 1b", pause=3.2, pcam=Q9(PAWCP), pcam2=W(Q9(PAWCP), 1.04), cam2=W(Q16(PAWC), 1.04),
      props=[PAWB(560, .72, (960, 760, .62))], fx=[PULSE("w:paws", "#{p}pw", 1.05), ("signs", "w:big,", ["BIG", "TINY"], 0, "wait:2.0")]),
    S("paper", PAWC, "Big! A polar bear's paw can be as wide as this ruler.", part=1, tag="board: paw and ruler", pcam=PAWCP, cam2=W(PAWC, 1.04),
      props=[PAWB(), RULER()], fx=[PULSE("w:Big!", "#{p}pw", 1.06), SHOW("w:ruler.", "#{p}ru_w", "a ruler under the paw"), PULSE("w:wide", "#{p}pw", 1.05)],
      words=[("w:Big!", "BIG!", .84, .14, 1.2, "sun", (.5, .3), 1.0)]),
    S("paper", W(PAWC, .92), "Thirty centimeters across! A big paw pushes lots of water.", part=1, tag="board: thirty centimeters", pcam=W(PAWCP, .96), cam2=W(PAWC, .88),
      props=[PAWB(), RULER(False)], fx=[PULSE("w:Thirty", "#{p}ru", 1.1, 2), PULSE("w:pushes", "#{p}pw", 1.06, 2)],
      words=[("w:Thirty", "30 CM!", .84, .14, 1.1, "sun", (.5, .3), 1.0)]),
    S("arctic_sea", (1060, 600, 1600), "Let's count Poppy's strokes! One, two, three!", part=1, q=True, tag="count the strokes", pcam=SVP, pcam2=W(SVP, 1.1), cam2=(1110, 600, 1640),
      props=[GLASS()], fx=[*PADDLE("w:One,", 1), GLIDE("w:One,", 60, .6), *PADDLE("w:two,", 1), GLIDE("w:two,", 60, .6), *PADDLE("w:three!", 1), GLIDE("w:three!", 60, .6)],
      words=[("w:One,", "1", .3, .16, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .16, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .7, .16, 1.0, "sun", (.75, .3), .9)]),
    S("zoo_eve", say="Spread your fingers wide, like a big polar bear paw!", part=1, q=True, tag="spread your fingers", pause=2.8, fx=[("hop", "w:Spread", "milo"), ("hop", "w:wide,", "milo")],
      words=[("w:wide,", "WIDE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("arctic_sea", W(PC, 1.12), "Say it with me. Front paws paddle!", part=1, q=True, tag="say it: paddle", pcam=W(PCP, 1.1), pcam2=W(PCP, 1.18), cam2=W(PC, 1.22),
      props=[GLASS()], fx=[*PADDLE("w:Front", 3)], words=[("w:Say", "SAY IT!", .2, .12, 1.1, "sun", (.5, .35), .9)]),
    S("arctic_sea", SQ, "Quick check! Which paws paddle? Front paws, or back paws?", part=1, q=True, tag="question 1c", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[BOB("w:Which"), ("signs", "w:Front", ["FRONT", "BACK"], 0, "wait:2.0")]),
    S("arctic_sea", PC, "Front paws! Great job, friends!", part=1, tag="great job 1", pcam=PCP, cam2=W(PC, 1.08),
      props=[GLASS()], fx=[*PADDLE("w:Front", 3), ("face", 0.02, "bear", "happy")], words=[("w:Great", "GREAT!", .22, .12, 1.2, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the back legs steer
    S("arctic_sea", BC, "Swim secret number two! Look at Poppy's back legs.", part=2, q=True, tag="secret 2", trans="iris", pcam=SVP, pcam2=W(BCP, 1.06), cam2=W(BC, 1.08),
      props=[GLASS()], fx=[PULSE("w:legs.", "#{p}bear-bl", 1.08, 2), BOB("w:Look", 1)],
      words=[("w:two!", "2", .55, .12, 1.4, "sun", (.75, .37), 1.2), ("w:legs.", "LEGS!", .2, .12, 1.0, "sun", (.3, .37), .9)]),
    S("arctic_sea", SQ, "Hmm. Do her back legs paddle too? Or do they stay flat?", part=2, q=True, tag="question 2a", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[*PADDLE("w:Hmm.", 2), ("signs", "w:paddle", ["PADDLE", "FLAT"], 1, "wait:2.0")]),
    S("arctic_sea", W(BC, .92), "They stay flat, behind her. Her back legs steer!", part=2, tag="flat and steer", pcam=BCP, pcam2=W(BCP, 1.08), cam2=W(BC, 1.14),
      props=[GLASS()], fx=[PULSE("w:flat,", "#{p}bear-bl", 1.06, 1), *STEER("w:steer!", 2)],
      words=[("w:flat,", "FLAT!", .18, .12, 1.0, "sun", (.3, .33), .9), ("w:steer!", "STEER!", .5, .12, 1.0, "sun", (.7, .33), .9)]),
    S("paper_blue", Q16(BOATC), "Hmm. A boat steers with a rudder. Is the rudder at the front, or at the back?", part=2, q=True, tag="question 2r", pause=3.2, pcam=Q9(BOATCP), pcam2=W(Q9(BOATCP), 1.04), cam2=W(Q16(BOATC), 1.04),
      props=[prop("bt", A.boat, 960, 780, 1.25, p=(960, 900, .9))], fx=[RUDDER("w:rudder.", 1), ("signs", "w:front,", ["FRONT", "BACK"], 1, "wait:2.0")]),
    S("paper_blue", BOATC, "At the back! The rudder turns, and steers the boat.", part=2, tag="board: rudder", pcam=BOATCP, cam2=W(BOATC, 1.04),
      props=[BOAT(), prop("pt", A13.pointer, 520, 780, .7, True, p=(470, 910, .5))],
      fx=[SHOW("w:back!", "#{p}pt_w", "an arrow points at the rudder"), PULSE("w:back!", "#{p}bt-rud", 1.15, 2, "0% 0%"), RUDDER("w:steers", 2)],
      words=[("w:rudder", "RUDDER!", .5, .12, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", W(BOATC, .9), "Turn the rudder, and the boat turns. Whoosh!", part=2, tag="board: the boat turns", pcam=W(BOATCP, .96), cam2=W(BOATC, .86),
      props=[BOAT(), TURN()], fx=[RUDDER("w:Turn", 1), SHOW("w:turns.", "#{p}ta_w", "a turning arrow"), ("to", "w:turns.", "#{p}bt", {"rotation": -6, "transformOrigin": "50% 100%", "duration": .5, "yoyo": True, "repeat": 1}, "the boat leans into the turn")],
      words=[("e:Whoosh!", "WHOOSH!", .3, .18, 1.0, "sun", (.5, .28), .9)]),
    S("arctic_sea", BC, "Poppy's back legs work like a rudder. Steer, steer!", part=2, tag="legs like a rudder", pcam=BCP, pcam2=W(BCP, .94), cam2=W(BC, 1.06),
      props=[GLASS()], fx=[*STEER("w:rudder.", 2), *STEER("w:Steer,", 1)], words=[("w:rudder.", "LIKE A RUDDER!", .44, .14, .75, "sun", (.5, .33), .75)]),
    S("zoo", say="Put your feet together, and wiggle them, like a rudder. Wiggle, wiggle!", part=2, q=True, tag="wiggle your feet", pause=2.8,
      fx=[("hop", "w:Put", "milo"), ("hop", "w:Wiggle,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Wiggle,", "WIGGLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("arctic_sea", (820, 600, 1250), "Let's count Poppy's turns! One, two!", part=2, q=True, tag="count the turns", pcam=BCP, pcam2=W(BCP, 1.14), cam2=(860, 600, 1350),
      props=[GLASS()], fx=[*STEER("w:One,", 1), BOB("w:One,", 1), *STEER("w:two!", 1), BOB("w:two!", 1)],
      words=[("w:One,", "1", .35, .16, 1.0, "sun", (.3, .3), .9), ("w:two!", "2", .65, .16, 1.0, "sun", (.7, .3), .9)]),
    S("zoo_eve", say="Hold your hands out flat, like Poppy's back legs. Flat, flat!", part=2, q=True, tag="hands flat", pause=2.8, fx=[("hop", "w:Hold", "milo"), ("hop", "w:Flat,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Flat,", "FLAT!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("arctic_sea", SQ, "Hmm. Which part steers? Her back legs, or her ears?", part=2, q=True, tag="question 2b", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[("to", "w:ears?", "#{p}bear-ear", {"rotation": -10, "svgOrigin": "150 -402", "duration": .15, "yoyo": True, "repeat": 3}, "her ear wiggles"),
                           ("signs", "w:legs,", ["LEGS", "EARS"], 0, "wait:2.0")]),
    S("arctic_sea", W(SV, 1.04), "Her back legs! Front paws paddle, and back legs steer.", part=2, tag="paddle and steer", pcam=SVP, pcam2=W(SVP, 1.06), cam2=W(SV, .94),
      props=[GLASS()], fx=[*PADDLE("w:paddle,", 2), *STEER("w:steer.", 2), GLIDE("w:paddle,", 80, 2.0)],
      words=[("w:paddle,", "PADDLE!", .78, .2, .95, "sun", (.72, .33), .85), ("w:steer.", "STEER!", .22, .2, .95, "sun", (.28, .33), .85)]),
    S("arctic_sea", (1100, 600, 1650), "Let's swim with Poppy! Paddle, paddle, and steer!", part=2, q=True, tag="swim with Poppy", pcam=PCP, pcam2=W(SVP, 1.12), cam2=(1160, 600, 1700),
      props=[GLASS()], fx=[*PADDLE("w:Paddle,:1", 1), GLIDE("w:Paddle,:1", 70, .6), *PADDLE("w:paddle,:2", 1), GLIDE("w:paddle,:2", 70, .6), *STEER("w:steer!", 1)],
      words=[("w:Paddle,:1", "1", .3, .16, 1.0, "sun", (.25, .3), .9), ("w:paddle,:2", "2", .5, .16, 1.0, "sun", (.5, .3), .9), ("w:steer!", "STEER!", .72, .16, .9, "sun", (.75, .3), .8)]),
    S("arctic_sea", W(BC, 1.12), "Say it with me. Back legs steer!", part=2, q=True, tag="say it: steer", pcam=SVP, pcam2=W(BCP, 1.18), cam2=W(BC, 1.22),
      props=[GLASS()], fx=[*STEER("w:Back", 2)], words=[("w:Say", "SAY IT!", .3, .12, 1.1, "sun", (.5, .35), .9)]),
    S("arctic_sea", SQ, "Quick check! Do a polar bear's back legs steer? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[*STEER("w:steer?", 1), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic_sea", BC, "Yes! They steer. Super!", part=2, tag="super", pcam=BCP, cam2=W(BC, 1.08),
      props=[GLASS()], fx=[*STEER("w:steer.", 2), ("face", 0.02, "bear", "happy")], words=[("w:Super!", "SUPER!", .35, .12, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 3: how long, and under the water
    S("arctic_sea", W(SV, 1.06), "Swim secret number three! How long can a polar bear swim?", part=3, q=True, tag="secret 3", trans="iris", pcam=PCP, pcam2=W(SVP, 1.08), cam2=W(SV, 1.14),
      props=[GLASS()], fx=[*PADDLE("w:Swim", 3), BOB("w:long")],
      words=[("w:three!", "3", .2, .2, 1.4, "sun", (.25, .3), 1.2), ("e:swim?:2", "?", .8, .2, 1.8, "sun", (.75, .33), 1.3)]),
    S("arctic_sea", SQ, "Hmm. Just a little while, or for hours?", part=3, q=True, tag="question 3a", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[*PADDLE("w:Hmm.", 2), ("signs", "w:little", ["A LITTLE", "HOURS"], 1, "wait:2.0")]),
    S("paper", CLOCKC, "For hours! Polar bears can swim for hours at a time.", part=3, tag="board: hours", pcam=CLOCKCP, cam2=W(CLOCKC, 1.04),
      props=[CLOCK()], fx=[*SPIN("w:hours!:1", 2, 2.2), *SPIN("w:hours:2", 2, 2.2)], words=[("w:hours!:1", "HOURS!", .84, .14, 1.1, "sun", (.5, .3), 1.0)]),
    S("arctic_sea", (960, 600, 1920), "They can swim far, far across the sea, without a rest!", part=3, tag="far across the sea", move={"bear": (560, SY + 215, .7)}, pcam=(720, 600, 1500), pcam2=(1100, 600, 1500),
      cam2=(1040, 600, 1920), props=[GLASS()], fx=[*PADDLE(0.2, 8), GLIDE(0.2, 640, 4.8)], words=[("w:far,:1", "FAR, FAR!", .5, .2, 1.0, "sun", (.75, .33), .9)]),
    S("zoo_eve", say="Swim in place with Poppy. Paddle, paddle, paddle!", part=3, q=True, tag="swim in place", pause=2.8, fx=[("hop", "w:Swim", "milo"), ("hop", "w:paddle,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Paddle,", "PADDLE!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 1300)),
    S("arctic_sea", SQ, "Hmm. Can a polar bear swim under the water, too? Yes, or no?", part=3, q=True, tag="question 3b", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[BOB("w:under"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic_sea", W(SQ, .96), "Hmm. When Poppy dives, does her nose close, or stay open?", part=3, q=True, tag="question 3n", pause=3.2, pcam=SVP, pcam2=W(SQP, .88), cam2=W(SQ, .84),
      props=[GLASS()], fx=[BOB("w:dives,"), ("signs", "w:close,", ["CLOSE", "OPEN"], 0, "wait:2.0")]),
    S("arctic_sea", DV, "Yes! Poppy dives under. And her nose closes up tight!", part=3, tag="dive", move=DIVE, pcam=DVP, pcam2=W(DVP, 1.06), cam2=W(DV, .9),
      props=[GLASS(), BUB()], fx=[GLIDE(0.2, 90, 2.4), SHOW("w:dives", "#{p}bu_w", "bubbles"), RISE("w:dives", 2.6), *PADDLE("w:dives", 3)],
      words=[("w:nose", "NOSE!", .78, .2, 1.0, "sun", (.72, .33), .9)]),
    S("paper_pink", NOSEC, "On top, her nose is open. Under the water, it closes!", part=3, tag="board: nose closes", pcam=NOSECP, cam2=W(NOSEC, 1.04),
      props=[NOSE()], fx=[PULSE("w:open.", "#{p}nz-open", 1.12, 2), ("to", "w:closes!", "#{p}nz-open", {"opacity": 0, "duration": .2}, "the nostrils close"),
                          SHOW("w:closes!", "#{p}nz-shut", "two closed slits")],
      words=[("w:open.", "OPEN!", .2, .14, 1.0, "sun", (.5, .29), .8), ("w:closes!", "CLOSED!", .8, .14, 1.0, "sun", (.5, .37), .8)]),
    S("zoo", say="Pinch your nose closed, like a diving polar bear!", part=3, q=True, tag="pinch your nose", pause=2.8, fx=[("hop", "w:Pinch", "milo"), ("hop", "w:diving", "milo")],
      words=[("w:closed,", "PINCH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("arctic_sea", (1180, 860, 1150), "Let's count Poppy's bubbles! One, two, three!", part=3, q=True, tag="count the bubbles", move=DIVE, pcam=(1000, 880, 1500), pcam2=(1000, 870, 1650), cam2=(1180, 840, 1220),
      props=[GLASS(), BUB()], fx=[SHOW("w:count", "#{p}bu_w", "bubbles"), PULSE("w:One,", "#{p}bu-b0", 1.4), PULSE("w:two,", "#{p}bu-b1", 1.4), PULSE("w:three!", "#{p}bu-b2", 1.4), RISE("w:three!", 1.6)],
      words=[("w:One,", "1", .3, .16, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .16, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .7, .16, 1.0, "sun", (.75, .3), .9)]),
    S("arctic_sea", W(DV, .86), "Under the water, her eyes see well. And she can stay under for more than a minute!", part=3, tag="sees well, a minute", move=DIVE, pcam=W(DVP, .94), pcam2=W(DVP, 1.02), cam2=W(DV, .96),
      props=[GLASS(), BUB()], fx=[("face", "w:eyes", "bear", "wow"), *PADDLE("w:stay", 3), GLIDE("w:stay", 80, 2.0), SHOW("w:minute!", "#{p}bu_w", "bubbles"), RISE("w:minute!", 2.0)],
      words=[("w:see", "SEE!", .78, .2, 1.0, "sun", (.72, .33), .9), ("w:minute!", "1 MINUTE!", .3, .2, .95, "sun", (.3, .33), .8)]),
    S("arctic_sea", SV, "Then up she comes again. Splash!", part=3, tag="up again", pcam=SVP, pcam2=W(SVP, 1.08), cam2=W(SV, 1.1),
      props=[GLASS(), prop("sp", A13.splash, 1170, SY, 1.0, True, p=(1170, SY, .9))],
      fx=[("fromto", 0.05, "#{p}bear_w", {"y": SY + 520}, {"y": SY + 215, "duration": 1.0, "ease": "power2.out"}, "Poppy comes up"), SHOW("e:Splash!", "#{p}sp_w", "a splash"),
          PULSE("e:Splash!", "#{p}sp", 1.2, 1), ("face", 0.02, "bear", "happy")],
      words=[("e:Splash!", "SPLASH!", .3, .16, 1.1, "sun", (.5, .33), .9)]),
    S("arctic_sea", W(SV, .92), "Say it with me. Polar bears swim for hours!", part=3, q=True, tag="say it: hours", pcam=PCP, pcam2=W(SVP, 1.04), cam2=W(SV, .84),
      props=[GLASS()], fx=[*PADDLE("w:Polar", 4)], words=[("w:Say", "SAY IT!", .36, .16, 1.1, "sun", (.5, .35), .9)]),
    S("arctic_sea", SQ, "Quick check! Can a polar bear swim for a long, long time? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, pcam=SQP, pcam2=W(SQP, .9), cam2=W(SQ, .86),
      props=[GLASS()], fx=[*PADDLE("w:Quick", 2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper", W(CLOCKC, 1.08), "Yes! For hours. You remembered!", part=3, tag="you remembered", pcam=W(CLOCKCP, 1.04), cam2=W(CLOCKC, 1.14),
      props=[CLOCK()], fx=[*SPIN("w:Yes!", 1, 1.4)], words=[("w:Yes!", "YES!", .84, .14, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Paddle, steer, and swim for hours! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("arctic_sea", SQ, "Which paws paddle? The front paws, or the back paws?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=SQP, cam2=W(SQ, .86),
      props=[GLASS()], fx=[BOB("w:paddle?"), ("signs", "w:front", ["FRONT", "BACK"], 0, "wait:2.0")]),
    S("arctic_sea", PC, "The front paws! Paddle, paddle!", part=4, tag="quiz 1: front", pcam=PCP, cam2=W(PC, 1.08), props=[GLASS()],
      fx=[*PADDLE("w:front", 3)], words=[("w:front", "FRONT!", .22, .12, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper_blue", Q16(BOATC), "What do the back legs do? Steer, or sleep?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=Q9(BOATCP), cam2=W(Q16(BOATC), 1.04),
      props=[prop("bt", A.boat, 960, 780, 1.25, p=(960, 900, .9))], fx=[RUDDER("w:back", 1), ("signs", "w:Steer,", ["STEER", "SLEEP"], 0, "wait:2.0")]),
    S("arctic_sea", BC, "They steer! Like a rudder.", part=4, tag="quiz 2: steer", pcam=BCP, cam2=W(BC, 1.08), props=[GLASS()],
      fx=[*STEER("w:steer!", 2)], words=[("w:steer!", "STEER!", .35, .12, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper_pink", Q16(NOSEC), "Under the water, does her nose close, or stay open?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=Q9(NOSECP), cam2=W(Q16(NOSEC), 1.04),
      props=[prop("nz", A.nose, 960, 640, .95, p=(960, 860, .78))], fx=[PULSE("w:nose", "#{p}nz-open", 1.12, 1), ("signs", "w:close,", ["CLOSE", "OPEN"], 0, "wait:2.0")]),
    S("paper_pink", NOSEC, "It closes! Snug and tight.", part=4, tag="quiz 3: closes", pcam=NOSECP, cam2=W(NOSEC, 1.04), props=[NOSE()],
      fx=[("to", "w:closes!", "#{p}nz-open", {"opacity": 0, "duration": .2}, "the nostrils close"), SHOW("w:closes!", "#{p}nz-shut", "two closed slits"), PULSE("w:tight.", "#{p}nz-shut", 1.15, 1)],
      words=[("w:closes!", "CLOSED!", .5, .12, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper_blue", (960, 600, 1900), "Front paws paddle, back legs steer, and polar bears swim for hours. You found how polar bears swim!", part=4, trans="iris", tag="recap",
      pcam=(960, 640, 2500), cam2=(960, 610, 1980),
      props=[prop("pw", A13.paw_sole, 400, 560, .5, p=(1010, 260, .42)), prop("bt", A.boat, 960, 640, .6, p=(1010, 780, .55)), prop("ck", A.clock, 1530, 560, .6, p=(1010, 1240, .55))],
      fx=[PULSE("w:paddle,", "#{p}pw_w", 1.1), RUDDER("w:steer,", 1), PULSE("w:steer,", "#{p}bt_w", 1.08), *SPIN("w:hours.", 1, 1.4), PULSE("w:found", "#{p}ck_w", 1.06)],
      words=[("w:paddle,", "1", .2, .14, 1.0, "sun", (.18, .35), .9), ("w:steer,", "2", .5, .14, 1.0, "sun", (.18, .55), .9), ("w:hours.", "3", .8, .14, 1.0, "sun", (.18, .74), .9)]),
    S("zoo_eve", say="Paddle your arms, wiggle your feet, and pinch your nose!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Paddle", "milo"), ("hop", "w:wiggle", "milo"), ("hop", "w:pinch", "milo")],
      words=[("w:pinch", "PINCH!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("arctic_sea", W(SV, 1.04), "Thank you, Poppy! Have a happy day of swimming and splashing!", part=4, tag="goodbye Poppy", pcam=W(SVP, 1.04), cam2=W(SV, 1.1),
      props=[GLASS()], fx=[*PADDLE("w:Thank", 6), BOB("w:happy"), ("face", 0.02, "bear", "happy"), GLIDE("w:swimming", 80, 1.6)],
      words=[("w:happy", "HAPPY DAY!", .5, .2, 1.0, "sun", (.5, .35), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .16, .66, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep27_short1", "title": "Which Paws Does a Polar Bear Paddle With?", "band": ("WHICH PAWS", "PADDLE?"), "thumb_text": "STROKE!", "part": 1,
     "extra_first": [S("arctic_sea", W(PC, 1.06), "Which paws does a polar bear paddle with?", part=1, q=True, tag="hook: which paws?", pcam=W(PCP, 1.04), pcam2=W(PCP, 1.12), cam2=W(PC, 1.14),
                       props=[GLASS()], fx=[*PADDLE(0.2, 3)], words=[("w:paws", "?", .2, .2, 1.8, "sun", (.25, .36), 1.5)])]},
    {"id": "zc_ep27_short2", "title": "How Does a Polar Bear Steer?", "band": ("HOW DOES IT", "STEER?"), "thumb_text": "TURN!", "part": 2,
     "extra_first": [S("arctic_sea", W(BC, 1.06), "How does a polar bear steer in the water?", part=2, q=True, tag="hook: steer?", pcam=W(BCP, 1.04), pcam2=W(BCP, 1.12), cam2=W(BC, 1.14),
                       props=[GLASS()], fx=[*STEER(0.2, 2)], words=[("w:steer", "?", .8, .2, 1.8, "sun", (.75, .36), 1.5)])]},
    {"id": "zc_ep27_short3", "title": "How Long Can a Polar Bear Swim?", "band": ("HOW LONG CAN", "IT SWIM?"), "thumb_text": "TICK TOCK!", "part": 3,
     "extra_first": [S("arctic_sea", W(SV, 1.02), "How long can a polar bear swim?", part=3, q=True, tag="hook: how long?", pcam=W(SVP, 1.04), pcam2=W(SVP, 1.12), cam2=W(SV, 1.1),
                       props=[GLASS()], fx=[*PADDLE(0.2, 4), GLIDE(0.2, 80, 2.0)], words=[("w:long", "?", .8, .2, 1.8, "sun", (.75, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep27": {"place": "arctic_sea", "cam": (1150, 640, 1000), "actors": [("bear_swim", 960, SY + 215, 1.0, False, "")], "props": [(A.sea_glass, 960, SY, 1.0), (A.swirl, 1340, 780, .9)],
                "words": [("PADDLE!", 600, 975, 170, "sun")]},
    "zc_ep27_short1": {"place": "arctic_sea", "cam": (1200, 680, 900), "actors": [("bear_swim", 960, SY + 215, 1.0, False, "")], "props": [(A.sea_glass, 960, SY, 1.0), (A.swirl, 1330, 780, .8)],
                       "words": [("STROKE!", 540, 1620, 190, "sun")]},
    "zc_ep27_short2": {"place": "paper_blue", "cam": (960, 600, 1300), "props": [(A.boat, 960, 760, 1.15), (A.turn_arrow, 1000, 380, .8)], "words": [("TURN!", 540, 1620, 230, "sun")]},
    "zc_ep27_short3": {"place": "paper", "cam": (960, 600, 1200), "props": [(A.clock, 960, 560, 1.15)], "words": [("TICK", 540, 1440, 200, ""), ("TOCK!", 540, 1660, 230, "sun")]},
}
