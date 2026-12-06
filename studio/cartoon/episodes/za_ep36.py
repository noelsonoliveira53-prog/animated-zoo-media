"""za_ep36 - Milo's Zoo Adventures: "Can Tumble Reach the Tall, Tall Leaves?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Gigi the giraffe (no voice: she munches, nods and bends her neck), Milo.
It is lunch time and Tumble wants the juiciest leaves, at the end of a high branch of the tall acacia. Obstacle 1: he stands on his tiptoes and
stretches his trunk: too high. Obstacle 2: he tries to jump: his feet stay on the ground (elephants can't jump). Obstacle 3: Milo brings the
leaves down one at a time: one little leaf is not a lunch for an elephant, and Milo's wings get tired. Gigi the giraffe eats from the very top
with her long tongue. Low moment: "Gigi is so tall, and I am so small. Maybe the leaves are just too high for me." (a little sad, never crying;
Milo stays). Then Tumble's own idea: "I can't go up to the leaves, but maybe the leaves can come down to me!" He wraps his trunk around a long
twig that hangs from the branch and pulls it gently down: the whole branch bends and the leaves are in front of his nose. He holds it down for
his friends too. Nobody is hurt, lost, crying or trapped; nothing breaks (the branch bends and is let go); the copy-me moves are on the spot
(stretch up, jump, pull down with both hands).

FACTS, read at the source on Dec 6 2026, about 4:10 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [LPZ]  Lincoln Park Zoo, Giraffe (lpzoo.org/animals/giraffe/; loaded fully)
   "Giraffes are the world's tallest mammals."
   "They use their dark-colored, prehensile, 21-inch-long tongues to grab and eat leaves" "from trees across Africa."
 [SDZG] San Diego Zoo Wildlife Alliance Library, Giraffe fact sheet, Diet (ielc.libguides.com/sdzg/factsheets/giraffes/diet; loaded fully)
   "Browsers: eat leaves and young shoots."   "Long, prehensile, sticky tongue enables a giraffe to feed on hard-to-reach leaves."
 [SDZ]  San Diego Zoo Wildlife Alliance, Elephant (animals.sandiegozoo.org/animals/elephant; loaded fully)
   "Elephants eat all types of vegetation, from grass and fruit to leaves, roots and bark"
   "Elephants also use their trunk like we use our hands" "to grab, hold, pick up, reach, touch, pull, push, and throw."
 [NGK]  National Geographic Kids, African elephant (kids.nationalgeographic.com/animals/african-elephant/; loaded fully, a stored copy of Dec 6)
   "Elephants can also use its trunk to grasp an entire tree branch and pull it down to its mouth"
 [SDZE] San Diego Zoo Wildlife Alliance Library, African elephant fact sheet, Diet (ielc.libguides.com/sdzg/factsheets/african_elephant/diet; loaded fully)
   "Can also wrap trunk around branches and grass tufts to eat larger amounts at one time"
 [NG]   National Geographic, African elephant (nationalgeographic.com/animals/mammals/facts/african-elephant; loaded fully, a stored copy of Dec 5)
   "But did you know elephants can't jump?" (the text beside the page's video "Elephants 101")   "Elephants eat roots, grasses, fruit, and bark."
 Said as facts in the film (boards, questions, recap): elephants eat plants: grass, fruit and leaves [SDZ]; elephants can't jump [NG];
 giraffes are the tallest mammals in the world [LPZ]; a giraffe grabs leaves from the trees with her long tongue [LPZ, SDZG];
 an elephant can hold a whole branch with its trunk and pull it down to its mouth [NGK, SDZE].
 NOT said as facts: how tall a giraffe is in feet, how long the tongue is, how many muscles a trunk has (the pages give three different
 numbers), that leaves at the top are juicier (Tumble's wish in the story), anything about acacia thorns.
 NOT READ: animals.sandiegozoo.org/animals/giraffe did not open for the page reader today; nothing is taken from it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep11            # registers the giraffe rig (kit points too) and the place "sandtrail"
import art_za_ep13 as A13     # think_bulb
import art_za_ep21 as A21     # the tall acacia, the water hole, the tongue, the grass
import art_za_ep28 as A28     # the bushy savanna, a bush
import art_za_ep36 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep36", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Can Tumble Reach the Tall, Tall Leaves?", "thumb_text": "TOO HIGH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Tumble reach the tall, tall leaves? It is lunch time on the savanna, and Tumble the baby elephant wants the juiciest leaves, "
                      "way up on a high branch. He stretches on his tiptoes, he tries to jump, and Milo brings him one little leaf at a time... but "
                      "the leaves are still too high. Then Tumble has his very own idea. A gentle savanna adventure for ages 2-6 about trying again "
                      "and finding your own way, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that giraffes are the tallest mammals in the world and grab leaves with a long tongue, that elephants eat plants "
                      "and can't jump, and that an elephant can hold a whole branch with its trunk and pull it down to its mouth.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nLincoln Park Zoo (Giraffe); San Diego Zoo Wildlife Alliance (Elephant) and its Library (Giraffe; "
                      "African Elephant); National Geographic Kids (African elephant); National Geographic (African elephant)."),
      "tags": ["elephant for kids", "baby elephant", "elephant trunk", "giraffe for kids", "tallest animal", "savanna animals for kids",
               "elephant cartoon", "animal stories for kids", "kids adventure cartoon", "problem solving for kids", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

GND = 930
TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
GI = lambda x=1640, y=GND, s=.62, f=True: ("gigi", "giraffe", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
TX = 430                                             # Tumble under the twig (the solution): his trunk straight up ends at about (835, 536)
T0 = 320                                             # Tumble where he tries before that: left of the bunch, the twig out of his reach
BX, BY = 1330, 370                                   # the root of the high branch; its bunch of leaves hangs at about (810, 330)
STAGES = {
    "savanna": [TU(620), MI(1200, 470)],
    "bushland": [TU(420), MI(1300, 470)],
    "sandtrail": [TU(420), MI(1100, 470)],
    "acacia": [TU(TX), GI(), MI(1100, 640)],
    "waterhole": [TU(420, 925), GI(1640, 920, .6), MI(900, 470)],
    "zoo_eve": [TU(700, 940), MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TC = (760, 590, 1500)                                # Tumble and the bunch of leaves above him
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo: low in the frame, under the signs

TP = "392 -430"; EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
WAG = lambda at, n=7: ("to", at, "#{p}tumble-tail", {"rotation": 22, "svgOrigin": "-268 -390", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble's tail wiggles")
TRUNK0 = lambda deg: ("to", 0, "#{p}tumble-trunk", {"rotation": deg, "svgOrigin": TP, "duration": .01}, "")       # the trunk already in a pose when the shot starts
TALL = lambda at, n=3, d=.5: ("to", at, "#{p}tumble", {"y": "-=24", "duration": d, "yoyo": True, "repeat": n}, "Tumble stands on his tiptoes")
SQUASH = lambda at, n=3: ("to", at, "#{p}tumble", {"scaleY": .9, "scaleX": 1.04, "svgOrigin": "0 0", "duration": .28, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.inOut"}, "Tumble bends his knees and pushes")
MUNCH = lambda at, who, n=6: ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)
BOUGH = lambda hidden=False: prop("bough", A.bough, BX, BY, 1.0, hidden)
BEND = lambda at, deg=-26, d=2.4: ("to", at, "#{p}bough", {"rotation": deg, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, "the branch bends down")
BENT0 = lambda deg=-26: ("to", 0, "#{p}bough", {"rotation": deg, "svgOrigin": "0 0", "duration": .01}, "")
SWAY = lambda at, n=5, deg=1.6: ("to", at, "#{p}bough", {"rotation": deg, "svgOrigin": "0 0", "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the branch sways")
TW = lambda x=810, y=300, s=1.0, hidden=False: prop("tw", A.twinkle, x, y, s, hidden)
SPARK = lambda at, n=5: ("to", at, "#{p}tw", {"scale": 1.25, "rotation": 20, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the leaves sparkle")
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .55, True)
LEAF1 = lambda x, y, hidden=False: prop("lf", A.oneleaf, x, y, 1.0, hidden)
CARRY = lambda at, x0, y0, x1, y1, d: ("fromto", at, "#{p}_lf_w".replace("{p}_", "{p}"), {"x": x0, "y": y0}, {"x": x1, "y": y1, "duration": d, "ease": "power2.inOut"}, "the leaf comes along")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 C5:1 E5:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # stretch up high, and jump, and try (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # wrap my trunk, and pull down slow (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Stretch up high, and jump, and try! The leaves are way up in the sky. Wrap my trunk, and pull down slow. Munch, munch, munch, and down they go!"

AC = [TU(T0), MI(1100, 640)]                        # under the tree, before Gigi comes
ACG = [TU(T0), GI(), MI(1100, 800)]                 # with Gigi eating at the top
WH = [TU(420, 925), GI(1640, 920, .6), MI(1230, 520)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: the juicy leaves high above Tumble's trunk; the tune plays from frame one
    S("acacia", TC, "Can Tumble reach the tall, tall leaves? Stretch, stretch! They are so high!", beat="hook", tag="hook: the leaves are so high",
      cam2=(760, 580, 1400), actors=[TU(T0), MI(1750, 560)], props=[BOUGH(), TW()],
      fx=[("face", 0.02, "tumble", "happy"), SPARK(0.1, 9), ("trunk", "w:reach", "tumble", -100, .8), TALL("w:Stretch,", 5), ("fly", "w:reach", "milo", 1200, 900, 2.4),
          SWAY(0.2, 7), ("face", "w:They", "tumble", "wow")],
      words=[("w:Stretch,", "STRETCH!", .8, .33, .7, "pill"), ("w:high!", "SO HIGH!", .8, .47, .8, "sun")]),
    S("acacia", (840, 440, 1750), "Are the leaves up high, or down low?", q=True, beat="hook", tag="question: up high or down low", pause=3.2,
      cam2=(840, 440, 2135), actors=[TU(T0), MI(1200, 900)], props=[BOUGH(), TW()],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "wow"), ("signs", "w:high,", ["UP HIGH", "DOWN LOW"], 0, "wait:1.8"), SPARK("wait:0.4", 7), TALL("wait:0.6", 3), SWAY(0.2, 5)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: lunch time; Tumble wants the juiciest leaves
    S("savanna", WIDE, "Hello, I'm Milo! And this is Tumble, the baby elephant. It is lunch time on the savanna!", trans="cut", beat="goal", tag="lunch time on the savanna",
      cam2=(960, 570, 1700), fx=[("hop", "w:Milo!", "milo"), ("hop", "w:Tumble,", "tumble"), FLAP("w:lunch", 5), ("fly", "w:lunch", "milo", 1300, 560, 1.4)],
      words=[("w:Tumble,", "TUMBLE", .36, .32, .62, "pill"), ("w:lunch", "LUNCH TIME!", .66, .16, .62, "sun")]),
    S("savanna", TH("savanna"), "I am so hungry, Milo! My tummy says rumble, rumble!", who="tumble", beat="goal", tag="Tumble: so hungry",
      hide=["milo"], 
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:hungry,", "tumble"), ("to", "w:rumble,", "#{p}tumble", {"x": 6, "duration": .1, "yoyo": True, "repeat": 11}, "the tummy rumbles"), WAG("w:rumble!", 5)],
      words=[("w:hungry,", "SO HUNGRY!", .74, .2, .7, "sun"), ("w:rumble,", "RUMBLE!", .74, .38, .8, "pill")]),
    S("paper", (960, 520, 1560), "Elephants eat plants. Grass, fruit, and lots of leaves!", beat="fact", tag="fact: elephants eat plants",
      cam2=(960, 530, 1480), actors=[TU(520, 900, .56)],
      props=[prop("gr", A21.grass, 1050, 760, 1.2, True), prop("fr", art2.fruit, 1310, 690, 1.2, True), prop("sp", A.sprig, 1570, 770, 1.3, True)],
      fx=[("face", 0.02, "tumble", "happy"), ("show", "w:Grass,", "gr"), ("show", "w:fruit,", "fr"), ("show", "w:leaves!", "sp"), ("trunk", "w:leaves!", "tumble", -40), MUNCH("w:lots", "tumble", 5)],
      words=[("w:plants.", "PLANTS!", .68, .14, .8, "sun"), ("w:Grass,", "GRASS", .56, .82, .5, "pill"), ("w:fruit,", "FRUIT", .725, .82, .5, "pill"), ("w:leaves!", "LEAVES", .89, .82, .5, "pill")]),
    S("paper", (960, 560, 1300), "What does an elephant eat? Plants, or pizza?", q=True, beat="fact", tag="question: plants or pizza", pause=3.2,
      cam2=(960, 570, 1600), actors=[TU(480, 940, .5)], props=[prop("gr", A21.grass, 1000, 800, 1.1), prop("fr", art2.fruit, 1230, 740, 1.0), prop("sp", A.sprig, 1440, 810, 1.1)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Plants,", ["PLANTS", "PIZZA"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}gr,#{p}fr,#{p}sp", {"y": -18, "duration": .3, "yoyo": True, "repeat": 5, "stagger": .25}, "the food hops")]),
    S("bushland", WIDE, "The little bushes here have little leaves. But Tumble wants the big, juicy ones!", trans="cut", beat="goal", tag="little bushes, little leaves",
      cam2=(1000, 580, 1650), actors=[TU(300), MI(1700, 500)], props=[prop("b1", A28.bush, 1060, GND + 10, .9), prop("b2", A28.bush, 1560, GND + 14, .7)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 260, 2.4), ("trunk", "w:little:2", "tumble", -20), ("trunk", "w:But", "tumble", 0), ("nod", "w:big,", "tumble"), ("fly", "w:But", "milo", 1640, 560, 1.4)],
      words=[("w:little:2", "LITTLE LEAVES", .52, .2, .56, "pill"), ("w:juicy", "BIG AND JUICY!", .52, .34, .6, "sun")]),
    S("sandtrail", (900, 620, 1700), "And Tumble knows where they grow: on the tall, tall tree! Off we go, along the sandy trail.", trans="cut", beat="goal", tag="off to the tall tree",
      cam2=(1000, 620, 1700), actors=[TU(260), MI(700, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 900, 6.4), ("fly", "w:Off", "milo", 1500, 520, 3.0), ("trunk", "w:tall,", "tumble", -70), ("trunk", "w:Off", "tumble", 0)],
      words=[("w:tall,", "THE TALL TREE!", .5, .16, .62, "sun"), ("w:Off", "OFF WE GO!", .5, .3, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: tiptoes and a stretched trunk: too high
    S("acacia", WIDE, "Here is the tall, tall tree. And there are the juicy leaves, way up high!", trans="cut", beat="obstacle1", tag="the tall tree and the juicy leaves",
      cam2=(900, 520, 1650), actors=[TU(-160), MI(1500, 640)], props=[BOUGH(), TW()],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", T0 + 160, 3.0), SPARK("w:juicy", 7), ("fly", "w:there", "milo", 1500, 760, 1.2), SWAY(0.2, 5), ("trunk", "w:way", "tumble", -80)],
      words=[("w:juicy", "JUICY LEAVES!", .56, .5, .6, "sun"), ("w:high!", "WAY UP HIGH!", .56, .64, .56, "pill")]),
    S("acacia", TC, "Tumble stands on his tiptoes, and stretches his trunk. Stretch, stretch... Oh! Too high.", beat="obstacle1", tag="Tumble stretches: too high",
      cam2=(760, 580, 1420), actors=[TU(T0), MI(1200, 900)], props=[BOUGH(), TW()],
      fx=[("face", 0.02, "tumble", "happy"), TALL("w:tiptoes,", 7), ("trunk", "w:stretches", "tumble", -100, .8), SWAY(0.2, 7), ("face", "w:Oh!", "tumble", "wow"), ("trunk", "w:high.", "tumble", 0, .6), ("hop", "w:Oh!", "milo")],
      words=[("w:Stretch,", "STRETCH!", .8, .33, .7, "sun"), ("w:high.", "TOO HIGH!", .8, .47, .7, "pill")]),
    S("acacia", (700, 640, 1400), "Can you stretch up high, like Tumble? Stretch, stretch, stretch!", q=True, beat="obstacle1", tag="copy me: stretch up high", pause=3.0,
      cam2=(760, 620, 1720), actors=[TU(T0), MI(1280, 890)], props=[BOUGH(), TW()],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Stretch,", "tumble", -100, .6), TALL("w:Stretch,", 9), ("hop", "wait:0.6", "milo", 2), SWAY(0.2, 7)],
      words=[("w:Stretch,", "STRETCH UP!", .8, .3, .62, "sun"), ("wait:0.4", "YOUR TURN!", .8, .43, .62, "pill")]),
    S("acacia", (840, 470, 1750), "Can Tumble reach the leaves? Yes, or no?", q=True, beat="obstacle1", tag="question: can he reach", pause=3.2,
      cam2=(840, 470, 2135), actors=[TU(T0)], props=[BOUGH(), TW()],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), TALL("wait:0.4", 3), SWAY(0.2, 5), ("trunk", "wait:2.0", "tumble", 0, .6)]),
    # ------------------------------------------------------------ OBSTACLE 2: a jump: elephants can't jump
    S("acacia", TH("acacia", stage=[TU(T0)]), "I know! I will jump! One, two, three... jump!", who="tumble", beat="obstacle2", tag="Tumble: I will jump",
      actors=[TU(T0)], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:jump!", "tumble"), SQUASH("w:One,", 3), FLAP("w:jump!:2", 5)],
      words=[("w:jump!", "I WILL JUMP!", .74, .22, .62, "sun"), ("w:One,", "1, 2, 3...", .74, .4, .7, "pill")]),
    S("acacia", (700, 700, 1400), "Tumble bends his knees, and pushes, and pushes... but his feet stay on the ground. Elephants can't jump!", beat="obstacle2", tag="fact: elephants can't jump",
      cam2=(700, 690, 1520), actors=[TU(T0)], props=[BOUGH()],
      fx=[("face", 0.02, "tumble", "happy"), SQUASH("w:bends", 5), ("face", "w:but", "tumble", "wow"), WAG("w:can't", 5), SWAY(0.2, 7)],
      words=[("w:feet", "FEET ON THE GROUND", .82, .32, .44, "pill"), ("w:can't", "CAN'T JUMP!", .82, .46, .62, "sun")]),
    S("acacia", (760, 660, 1300), "Can you jump? Jump, jump, jump!", q=True, beat="obstacle2", tag="copy me: jump", pause=3.0,
      cam2=(780, 640, 1600), actors=[TU(T0), MI(1100, 860)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Jump,", "milo", 3), SQUASH("w:Jump,", 4), ("hop", "wait:0.5", "milo", 3), ("fly", "wait:1.9", "milo", 1160, 820, .8)],
      words=[("w:Jump,", "JUMP!", .78, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .78, .36, .62, "pill")]),
    S("acacia", (700, 660, 1300), "Can an elephant jump? Yes, or no?", q=True, beat="obstacle2", tag="question: can an elephant jump", pause=3.2,
      cam2=(720, 640, 1600), actors=[TU(T0)], fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), SQUASH("wait:0.4", 3), WAG("wait:2.0", 5)]),
    # ------------------------------------------------------------ OBSTACLE 3: Milo brings one little leaf at a time
    S("acacia", MB("acacia", 820, 0, -40, stage=[MI(1100, 640)]), "I can fly, Tumble! I will bring you a leaf.", beat="obstacle3", tag="Milo: I will bring a leaf",
      actors=[MI(1100, 640)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:fly,", "milo"), ("fly", "w:bring", "milo", 1100, 560, .8)],
      words=[("w:fly,", "I CAN FLY!", .74, .3, .6, "sun")]),
    S("acacia", WIDE, "Milo flies up, picks one leaf, and brings it down. One little leaf!", beat="obstacle3", tag="Milo brings one leaf",
      cam2=(900, 540, 1700), actors=[TU(T0), MI(1100, 640)], props=[BOUGH(), LEAF1(900, 300, True)],
      fx=[("face", 0.02, "tumble", "happy"), ("fly", 0.2, "milo", 950, 250, 1.6), ("show", "w:picks", "lf"), ("fly", "w:brings", "milo", 1010, 720, 1.6),
          ("fromto", "w:brings", "#{p}lf_w", {"x": 900, "y": 300}, {"x": 950, "y": 612, "duration": 1.6, "ease": "power2.inOut"}, "the leaf comes down"), ("trunk", "w:brings", "tumble", -60), SWAY(0.2, 5)],
      words=[("w:One", "ONE LITTLE LEAF!", .74, .5, .5, "sun")]),
    S("acacia", TH("acacia", stage=[TU(T0)]), "Gulp! Thank you, Milo. But one leaf is so small, and my tummy is so big!", who="tumble", beat="obstacle3", tag="Tumble: one leaf is so small",
      actors=[TU(T0)], 
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:Thank", "tumble"), ("face", "w:But", "tumble", "sad"), ("to", "w:tummy", "#{p}tumble", {"x": 6, "duration": .1, "yoyo": True, "repeat": 11}, "the tummy rumbles"), WAG("w:tummy", 5)],
      words=[("w:small,", "SO SMALL!", .74, .2, .66, "pill"), ("w:big!", "SO BIG!", .74, .38, .8, "sun")]),
    S("acacia", (960, 520, 1800), "So Milo flies up, and down. Up, and down. Puff, puff! Milo's little wings are tired.", beat="obstacle3", tag="up and down: Milo is tired",
      cam2=(940, 540, 1600), actors=[TU(T0), MI(1010, 720)], props=[BOUGH()],
      fx=[("face", 0.02, "tumble", "happy"), ("fly", "w:up,", "milo", 950, 250, 1.0), ("fly", "w:down.", "milo", 1010, 720, 1.0), ("fly", "w:Up,", "milo", 950, 250, 1.0), ("fly", "w:down.:2", "milo", 1040, 820, 1.0),
          ("face", "w:Puff,", "milo", "sleepy"), ("face", "w:tired.", "tumble", "sad"), SWAY(0.2, 9)],
      words=[("w:Up,", "UP AND DOWN!", .76, .46, .5, "sun"), ("w:Puff,", "PUFF, PUFF!", .76, .6, .56, "pill")]),
    S("acacia", (800, 680, 1300), "Who is bigger? Tumble, or Milo?", q=True, beat="obstacle3", tag="question: who is bigger", pause=3.2,
      cam2=(820, 660, 1600), actors=[TU(T0), MI(1100, 880)], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Tumble,", ["TUMBLE", "MILO"], 0, "wait:1.8"), ("hop", "wait:0.5", "milo"), FLAP("wait:1.0", 7), ("hop", "wait:2.2", "milo")]),
    # ------------------------------------------------------------ Gigi the giraffe eats at the very top: two facts
    S("acacia", (1100, 540, 1800), "Look! Here comes Gigi the giraffe. She walks right up to the tree, and eats the leaves at the very top!", beat="fact", tag="Gigi eats at the very top",
      cam2=(1160, 520, 1640), actors=[TU(T0), GI(2400), MI(1060, 880)], props=[BOUGH()],
      fx=[("face", 0.02, "tumble", "wow"), ("walk", 0.2, "gigi", -760, 3.6), MUNCH("w:eats", "gigi", 8), ("hop", "w:Gigi", "milo"), SWAY(0.2, 7)],
      words=[("w:eats", "GIGI", .845, .43, .5, "pill"), ("w:top!", "THE VERY TOP!", .5, .44, .56, "sun")]),
    S("paper_blue", (960, 520, 1560), "Giraffes are the tallest mammals in the world. So, so tall!", beat="fact", tag="fact: giraffes are the tallest",
      cam2=(960, 530, 1480), actors=[("gigi", "giraffe", 760, 900, .62, False), TU(1260, 900, .5), ("milo", "milo", 1600, 900, .5)], fly=[],
      props=[prop("ms", A.measure, 500, 900, .92, True)],
      fx=[("show", "w:tallest", "ms"), ("fromto", "w:tallest", "#{p}ms", {"scaleY": .1, "svgOrigin": "0 0"}, {"scaleY": 1, "duration": 1.2, "ease": "power2.out"}, "the arrow grows as tall as Gigi"),
          ("nod", "w:So,", "gigi"), ("hop", "w:tall!", "milo"), ("face", "w:So,", "tumble", "wow")],
      words=[("w:tallest", "THE TALLEST!", .8, .14, .62, "sun"), ("w:tall!", "SO TALL!", .8, .28, .62, "pill")]),
    S("paper_blue", (960, 560, 1300), "Who is the tallest? The giraffe, or the elephant?", q=True, beat="fact", tag="question: who is the tallest", pause=3.2,
      cam2=(960, 570, 1600), actors=[("gigi", "giraffe", 740, 920, .46, False), TU(1240, 920, .46)],
      fx=[("signs", "w:giraffe,", ["GIRAFFE", "ELEPHANT"], 0, "wait:1.8"), ("nod", "wait:0.5", "gigi"), FLAP("wait:1.2", 5), ("hop", "wait:2.0", "gigi")]),
    S("paper_pink", (960, 520, 1560), "And a giraffe has a long, long tongue. She uses it, to grab leaves from the trees!", beat="fact", tag="fact: a long tongue grabs leaves",
      cam2=(960, 530, 1480), actors=[("gigi", "giraffe", 760, 1000, .6, False)], props=[prop("lv", A21.leaves, 980, 420, 1.0), prop("tg", A21.tongue, 1024, 430, 1.0, True)],
      fx=[("show", "w:tongue.", "tg"), MUNCH("w:grab", "gigi", 6), ("to", "w:grab", "#{p}lv", {"y": 8, "duration": .2, "yoyo": True, "repeat": 5}, "the leaves shake")],
      words=[("w:tongue.", "LONG TONGUE!", .74, .62, .62, "sun"), ("w:grab", "GRAB!", .78, .16, .8, "pill")]),
    S("paper_pink", (960, 560, 1300), "What does Gigi grab leaves with? Her tongue, or her tail?", q=True, beat="fact", tag="question: tongue or tail", pause=3.2,
      cam2=(960, 570, 1600), actors=[("gigi", "giraffe", 900, 1040, .48, False)], props=[prop("lv", A21.leaves, 1125, 572, .8), prop("tg", A21.tongue, 1160, 580, .8)],
      fx=[("signs", "w:tongue,", ["TONGUE", "TAIL"], 0, "wait:1.8"), MUNCH("wait:0.4", "gigi", 6), ("to", "wait:1.0", "#{p}lv", {"y": 8, "duration": .2, "yoyo": True, "repeat": 7}, "the leaves shake")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (gentle: nobody cries, Milo stays)
    S("acacia", TH("acacia", stage=[TU(T0)]), "Gigi is so tall. And I am so small. Maybe the leaves are just too high for me.", who="tumble", beat="low", tag="Tumble: maybe too high for me",
      actors=[TU(T0)], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:tall.", "tumble"), ("lookat", "w:Maybe", "tumble", 10)],
      words=[("w:tall.", "SO TALL", .74, .18, .62, "pill"), ("w:small.", "SO SMALL", .74, .32, .62, "pill"), ("w:too", "TOO HIGH...", .74, .46, .6, "pill")]),
    S("acacia", (760, 700, 1200), "It's okay, Tumble. I'm right here. Let's look, and think, together.", beat="low", tag="Milo: let's think together",
      cam2=(780, 690, 1300), actors=[TU(T0), MI(1150, 620)], fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1020, 800, 1.2), ("hop", "w:right", "milo"), ("face", "w:think,", "tumble", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .78, .2, .6, "sun"), ("w:think,", "LET'S THINK!", .78, .34, .56, "pill")]),
    S("acacia", (700, 680, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(720, 670, 1600), actors=[TU(T0), MI(1060, 880)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:0.5", "tumble", 10), ("hop", "wait:2.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: bring the leaves down
    S("acacia", (960, 540, 1800), "Tumble looks at Gigi's long neck. He looks at Milo's wings. Then, he looks at his own trunk.", beat="solution", tag="Tumble looks at his trunk",
      cam2=(960, 545, 1760), actors=ACG, props=[BOUGH()],
      fx=[("face", 0.02, "tumble", "sad"), MUNCH(0.3, "gigi", 6), ("hop", "w:Milo's", "milo"), ("trunk", "w:trunk.", "tumble", -50, .7), ("face", "w:trunk.", "tumble", "wow"), SWAY(0.2, 7)],
      words=[("w:neck.", "LONG NECK", .683, .43, .36, "pill"), ("w:wings.", "WINGS", .44, .66, .5, "pill"), ("w:trunk.", "MY TRUNK!", .27, .42, .56, "sun")]),
    S("acacia", TH("acacia", w=960, stage=[TU(TX)]), "I know! I can't go up to the leaves. But maybe, the leaves can come down to me!", who="tumble", beat="solution", tag="Tumble's idea: the leaves come down",
      actors=[TU(TX)], props=[BULB(TX + 280, 540)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:But", "tumble", "happy"), ("trunk", "w:up", "tumble", -90, .5), ("trunk", "w:down", "tumble", -10, .7), ("hop", "w:me!", "tumble")],
      words=[("w:up", "NOT UP...", .84, .36, .56, "pill"), ("w:down", "DOWN!", .84, .52, .8, "sun")]),
    S("acacia", TC, "Tumble finds a long twig, hanging from the branch. He wraps his trunk around it, and holds on.", beat="solution", tag="Tumble holds the twig",
      cam2=(780, 580, 1400), actors=[TU(TX), MI(1200, 900)], props=[BOUGH()],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:wraps", "tumble", -100, .9), TALL("w:wraps", 1, .9), SWAY(0.2, 3, 1.2), ("hop", "w:twig,", "milo")],
      words=[("w:twig,", "A LONG TWIG!", .8, .34, .56, "pill"), ("w:wraps", "WRAP!", .8, .48, .8, "sun")]),
    S("acacia", TC, "and he pulls, slowly, gently, down. The whole branch bends down, down, down!", beat="solution", tag="the branch bends down",
      cam2=(780, 590, 1400), actors=[TU(TX)], props=[BOUGH()],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "happy"), BEND("w:pulls,", -26, 4.6), ("trunk", "w:pulls,", "tumble", -29, 4.6), WAG("w:whole", 5)],
      words=[("w:pulls,", "PULL!", .82, .46, .8, "sun"), ("w:down,:2", "DOWN, DOWN!", .82, .6, .6, "pill")]),
    S("acacia", (740, 640, 1300), "Can you pull down, like Tumble? Reach up, hold on, and pull! Pull, pull!", q=True, beat="solution", tag="copy me: pull down", pause=3.0,
      cam2=(780, 620, 1600), actors=[TU(TX), MI(1240, 900)], props=[BOUGH()],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "happy"),
          ("to", "w:pull!", "#{p}bough", {"rotation": -26, "svgOrigin": "0 0", "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the branch goes down and up"),
          ("to", "w:pull!", "#{p}tumble-trunk", {"rotation": -29, "svgOrigin": TP, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Tumble pulls"), ("hop", "wait:0.6", "milo", 2)],
      words=[("w:Reach", "REACH UP!", .84, .3, .56, "pill"), ("w:pull!", "PULL!", .84, .43, .8, "sun")]),
    S("acacia", (760, 640, 1250), "Now the juicy leaves are right in front of his nose! Munch, munch, munch. Yummy!", beat="solution", tag="munch: the leaves came down",
      cam2=(760, 650, 1150), actors=[TU(TX)], props=[BOUGH()],
      fx=[BENT0(), TRUNK0(-29), ("face", 0.02, "tumble", "happy"), MUNCH("w:Munch,", "tumble", 9), ("to", "w:Munch,", "#{p}bough-bunch", {"scale": .82, "transformOrigin": "50% 50%", "duration": 2.4}, "the bunch gets smaller"),
          FLAP("w:Yummy!", 5), WAG("w:nose!", 5)],
      words=[("w:nose!", "RIGHT HERE!", .82, .46, .5, "pill"), ("w:Munch,", "MUNCH, MUNCH!", .82, .6, .5, "sun")]),
    S("paper", (960, 520, 1560), "An elephant can hold a whole branch with its trunk, and pull it down to its mouth!", beat="fact", tag="fact: the trunk pulls a branch down",
      cam2=(960, 530, 1480), actors=[TU(520, 960, .66)], props=[prop("bough", A.bough, 1500, 400, 1.0)],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "happy"), BEND("w:pull", -26, 2.0), ("trunk", "w:pull", "tumble", -29, 2.0), MUNCH("w:mouth!", "tumble", 4)],
      words=[("w:hold", "HOLD!", .8, .62, .8, "pill"), ("w:pull", "PULL IT DOWN!", .8, .76, .5, "sun")]),
    S("paper", (960, 560, 1300), "What does Tumble pull the branch with? His trunk, or his ear?", q=True, beat="fact", tag="question: trunk or ear", pause=3.2,
      cam2=(960, 570, 1600), actors=[TU(560, 980, .6)], props=[prop("bough", A.bough, 1450, 470, .9)],
      fx=[BENT0(-20), TRUNK0(-29), ("face", 0.02, "tumble", "happy"), ("signs", "w:trunk,", ["TRUNK", "EAR"], 0, "wait:1.8"), FLAP("wait:0.5", 5),
          ("to", "wait:1.0", "#{p}bough", {"rotation": -26, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3}, "the branch bobs")]),
    S("acacia", (1040, 540, 1800), "Tumble holds the branch down, for his friends. A leaf for Milo, and leaves for Gigi, too!", beat="solution", tag="Tumble shares the leaves",
      cam2=(1000, 580, 1560), actors=[TU(TX), GI(), MI(1100, 860)], props=[BOUGH()],
      fx=[BENT0(), TRUNK0(-29), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("fly", "w:Milo,", "milo", 1120, 840, 1.0), ("lookat", "w:Gigi,", "gigi", 24), MUNCH("w:Gigi,", "gigi", 6), ("hop", "w:friends.", "tumble")],
      words=[("w:friends.", "FOR MY FRIENDS!", .42, .17, .5, "sun"), ("w:too!", "LEAVES FOR ALL!", .42, .29, .5, "pill")]),
    S("acacia", TH("acacia", stage=[TU(TX)]), "I did it! I could not go up, so I brought the leaves down!", who="tumble", beat="solution", tag="Tumble: I did it",
      actors=[TU(TX)], fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:did", "tumble"), ("trunk", "w:up,", "tumble", -90, .5), ("trunk", "w:down!", "tumble", 0, .6), FLAP("w:down!", 7)],
      words=[("w:did", "I DID IT!", .74, .2, .8, "sun"), ("w:down!", "LEAVES DOWN!", .74, .38, .6, "pill")]),
    S("acacia", (800, 620, 1400), "Did Tumble reach the tall, tall leaves? Yes, or no?", q=True, beat="solution", tag="question: did he reach", pause=3.2,
      cam2=(860, 600, 1720), actors=[TU(TX), MI(1180, 840)], props=[BOUGH()],
      fx=[BENT0(), TRUNK0(-29), ("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), MUNCH("wait:0.4", "tumble", 6), ("hop", "wait:2.2", "milo")]),
    # ------------------------------------------------------------ WARM ENDING: a drink together, the rhyme and the tune
    S("waterhole", WIDE, "After lunch, the three friends walk to the water hole, for a long, cool drink.", trans="cut", beat="ending", tag="to the water hole together",
      cam2=(1000, 580, 1700), actors=[TU(60, 925), GI(2300, 920, .6), MI(500, 470)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 360, 3.2), ("walk", 0.2, "gigi", -640, 3.6), ("fly", "w:three", "milo", 1000, 640, 2.0), ("lookat", "w:drink.", "gigi", 26), ("trunk", "w:drink.", "tumble", 24)],
      words=[("w:three", "THREE FRIENDS", .5, .14, .6, "pill"), ("w:cool", "A COOL DRINK!", .5, .27, .62, "sun")]),
    S("waterhole", TH("waterhole", w=1000, stage=[TU(420, 925)]), RHYME, who="tumble", beat="ending", tag="the leaf rhyme",
      actors=[TU(420, 925)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Stretch", "tumble", -100, .5), SQUASH("w:jump,", 1), ("trunk", "w:sky.", "tumble", 0, .5), ("trunk", "w:Wrap", "tumble", -90, .5),
                                 ("trunk", "w:pull", "tumble", -20, .9), MUNCH("w:Munch,", "tumble", 5), ("hop", "w:go!", "tumble")],
      words=[("w:Stretch", "STRETCH AND JUMP!", .76, .16, .46, "pill"), ("w:Wrap", "WRAP AND PULL!", .76, .29, .5, "sun"), ("w:Munch,", "MUNCH!", .76, .42, .66, "pill")]),
    S("waterhole", (1060, 560, 1900), who="", sing=SING_PLAY, beat="song", tag="song: the leaf tune", cam2=(1040, 590, 1600),
      actors=WH, fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("trunk", TB(0), "tumble", -100, .5), ("fly", TB(1), "milo", 1180, 700, 2.2), ("hop", TB(2), "tumble"),
                     ("trunk", TB(4), "tumble", 0, .5), ("nod", TB(3), "gigi"), SQUASH(TB(5), 2), ("fly", TB(7), "milo", 1040, 720, 2.2), ("trunk", TB(8), "tumble", -90, .5),
                     ("trunk", TB(10), "tumble", -20, 1.0), ("nod", TB(11), "gigi"), ("fly", TB(12), "milo", 1180, 660, 1.6), ("hop", TB(14), "tumble"), ("hop", TB(14), "milo"),
                     ("word", TB(0), "STRETCH!", {"x": 520, "y": 330, "size": 70, "cls": "pill", "hold": 2.3}), ("word", TB(4), "JUMP!", {"x": 840, "y": 330, "size": 70, "cls": "pill", "hold": 2.3}),
                     ("word", TB(8), "PULL!", {"x": 1120, "y": 330, "size": 70, "cls": "pill", "hold": 2.3})],
      words=[(TB(12), "MUNCH, MUNCH!", .42, .22, .62, "sun")]),
    S("waterhole", (760, 640, 1300), "Tumble, you tried, and tried, and then you found your own way. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[TU(420, 925), MI(1000, 720)], cam2=(760, 630, 1450),
      fx=[("face", 0.02, "milo", "happy"), ("face", 0.02, "tumble", "happy"), ("hop", "w:tried,", "milo"), ("fly", "w:then", "milo", 1060, 780, 1.0), FLAP("w:found", 5), ("hop", "w:idea!", "milo"), ("hop", "w:idea!", "tumble")],
      words=[("w:tried,", "YOU TRIED!", .76, .12, .56, "pill"), ("w:idea!", "YOUR IDEA!", .76, .25, .62, "sun")]),
    S("paper_blue", (960, 560, 1300), "Do you remember? What does a giraffe grab leaves with? Her tongue, or her feet?", q=True, beat="ending", tag="question: tongue or feet", pause=3.2,
      cam2=(960, 570, 1600), actors=[("gigi", "giraffe", 900, 1040, .48, False)], props=[prop("lv", A21.leaves, 1125, 572, .8), prop("tg", A21.tongue, 1160, 580, .8)],
      fx=[("signs", "w:tongue,", ["TONGUE", "FEET"], 0, "wait:1.8"), MUNCH(0.4, "gigi", 8), ("nod", "wait:0.5", "gigi"), MUNCH("wait:1.0", "gigi", 6), ("to", "wait:1.0", "#{p}lv", {"y": 8, "duration": .2, "yoyo": True, "repeat": 7}, "the leaves shake")]),
    S("acacia", (780, 620, 1350), "And how did Tumble get his leaves? Did he pull the branch down, or did he jump?", q=True, beat="ending", tag="question: pull or jump", pause=3.2,
      cam2=(820, 600, 1680), actors=[TU(TX)], props=[BOUGH()],
      fx=[BENT0(), TRUNK0(-29), ("face", 0.02, "tumble", "happy"), ("signs", "w:pull", ["PULL", "JUMP"], 0, "wait:1.8"), MUNCH("wait:0.4", "tumble", 6), FLAP("wait:2.0", 5)]),
    S("waterhole", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 580, 1700),
      actors=WH, fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("trunk", "w:Stretch", "tumble", -100, .5), ("hop", "w:jump,", "milo"), ("trunk", "w:sky.", "tumble", 0, .5),
                     ("fly", "w:leaves", "milo", 1230, 650, 1.2), ("trunk", "w:Wrap", "tumble", -90, .5), ("trunk", "w:pull", "tumble", -20, .9), ("nod", "w:Munch,", "gigi"), ("hop", "w:go!", "tumble")],
      words=[("w:Stretch", "STRETCH AND JUMP!", .44, .2, .5, "pill"), ("w:Wrap", "WRAP AND PULL!", .44, .29, .5, "sun"), ("w:Munch,", "MUNCH!", .44, .38, .6, "pill")]),
    S("waterhole", (1000, 600, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1040, 590, 1840),
      actors=WH, fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("hop", 0.6, "tumble"), ("trunk", 0.4, "tumble", -100, .5), ("nod", 1.4, "gigi"), ("hop", 2.0, "milo"), ("fly", 2.4, "milo", 1160, 640, 1.0)],
      words=[(TB(3), "YUMMY!", .46, .14, .8, "sun")]),
    S("zoo_eve", (900, 640, 1500), "What a yummy day on the savanna! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1400), fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:yummy", "milo"), ("trunk", "w:See", "tumble", -60), ("hop", "w:friends!", "tumble"), ("fly", "w:next", "milo", 1240, 480, 1.2)],
      words=[("w:yummy", "A YUMMY DAY!", .34, .15, .6, "sun"), ("w:See", "SEE YOU SOON!", .34, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", C("zoo_eve", "milo", "body", 760, 0, -40), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[("milo", "milo", 1180, 440, .62, False, True)],
      cam2=C("zoo_eve", "milo", "body", 1150, 0, -40),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1160, 450, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]
_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc (za_ep35 render 1)
SHOTS[0]["score"] = "score_za_ep36:score"; SHOTS[0]["score_shots"] = 2      # the leaf tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: Tumble's trunk stretching up toward the bunch of juicy leaves; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep36": {"place": "acacia", "cam": (820, 480, 1500),
                "actors": [("tumble", 460, 960, .72, False, "gsap.set('#P-trunk',{rotation:-100,svgOrigin:'392 -430'});gsap.set('#P-brow',{y:-12});")],
                "props": [(A.bough_plain, 1520, 330, 1.25), (A.twinkle, 870, 242, 1.5)],
                "words": [("TOO HIGH!", 1500, 820, 150, "sun", -5)]},
}
