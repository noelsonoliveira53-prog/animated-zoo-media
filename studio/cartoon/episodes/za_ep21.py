"""za_ep21 - Milo's Zoo Adventures: "Can Tumble Find a Friend to Play With?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week, adventure 4: Tumble the baby elephant.
It is a sunny morning and Tumble wants to play, but everyone on the savanna is busy. Gigi the giraffe is eating leaves high up in the tall acacia
(Tumble stretches his trunk: too high). The zebras are grazing together, then they run off (Tumble runs after them: too fast). His bird friends
Pip, Kiki and Bo fly up into the sky (Tumble flaps his big ears: elephants cannot fly). Low moment: Tumble sits under a tree and feels a little
sad, "maybe I am too different to play" (never crying; Milo stays with him). Then the sun gets hot and Tumble has his own idea: at the water hole
he squirts cool water with his trunk, and his splash game is one everyone can play: Gigi bends down for a shower, the zebras run through the
water, the birds fly through the drops. The rhyme is said, the tune is played on instruments, everyone plays together.
Nobody is hurt, lost, crying or trapped; nobody is in danger: the water hole is shallow at its edge, everyone stands on the shore, the squirts are
gentle showers. The copy-me moves are on the spot (stretch up, run on the spot, flap your arms, squirt with an arm).

FACTS, read at the source on Nov 29 2026, about 7:40 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZG] San Diego Zoo Wildlife Alliance Library, Giraffe fact sheet, Diet (ielc.libguides.com/sdzg/factsheets/giraffes/diet)
   "Browsers: eat leaves and young shoots."
   "Able to feed at heights unreachable by all other browsers, except for the elephant"
   "Long, prehensile, sticky tongue enables a giraffe to feed on hard-to-reach leaves."
 [LPZ]  Lincoln Park Zoo, Giraffe (lpzoo.org/animals/giraffe/)
   "Leaves (mostly from acacia, mimosa, and wild apricot trees)"
   "They use their dark-colored, prehensile, 21-inch-long tongues to grab and eat leaves" (the sentence goes on "from trees across Africa")
   "Still, they may spend up to 20 hours a day browsing for leaves."
 [SDZZ] San Diego Zoo Wildlife Alliance Library, Plains Zebra fact sheet, Behavior (ielc.libguides.com/sdzg/factsheets/plains_zebra/behavior)
   "Form large herds of several hundred individuals"
   "Individuals congregate to sleep and graze"
 [WWF]  WWF UK, "Unforgettable elephant facts" (wwf.org.uk/gowild/amazing-facts/awesome-animals/unforgettable-elephant-facts)
   "they keep cool by squirting a trunkful of cool water over their bodies" (fragment of a longer sentence)
 [NGK]  National Geographic Kids, African elephant (kids.nationalgeographic.com/animals/african-elephant/)
   "First they squirt a trunkful of cool water over their bodies."
 Said as facts in the film (three fact boards, questions, recap): giraffes eat leaves high up in the trees, and grab them with a long tongue
 [SDZG, LPZ]; giraffes spend lots of the day eating leaves [LPZ]; zebras live together in big groups called herds, and eat and sleep together
 [SDZZ]; elephants keep cool by squirting cool water over their bodies with their trunks [WWF, NGK].
 NOT said as facts: how fast zebras run, how tall a giraffe is, how long the tongue is, that elephants cannot fly (said as a story line, plainly
 true), anything about these birds (they are story birds of no named kind, as in za_ep03). Gigi's name, the zebras and the splash game are this story.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep03 as A3
import art_zc_ep11            # registers the giraffe and zebra rigs (kit points too)
import art_za_ep13 as A13
import art_za_ep21 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
kit.PT.update(A3.BIRD_PT); kit.BOX.update(A3.BIRD_BOX)

EP = {"id": "za_ep21", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Can Tumble Find a Friend to Play With?", "thumb_text": "HELLO, GIRAFFE!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Tumble find a friend to play with? It is a sunny morning on the savanna, and Tumble the baby elephant wants to play. But Gigi the "
                      "giraffe is busy eating leaves high in the tree, the zebras run too fast, and his bird friends fly up into the sky... Then the sun gets "
                      "hot, and Tumble has his very own idea at the water hole. A gentle savanna adventure for ages 2-6 about being different and playing "
                      "together, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that giraffes eat leaves high up in the trees and grab them with a long tongue, that zebras live together in big groups "
                      "called herds, and that elephants keep cool by squirting cool water over their bodies with their trunks.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance Library (Giraffe; Plains Zebra); Lincoln Park Zoo (Giraffe); "
                      "WWF UK (Unforgettable elephant facts); National Geographic Kids (African elephant)."),
      "tags": ["elephant for kids", "baby elephant", "giraffe for kids", "zebra for kids", "savanna animals for kids", "making friends",
               "playing together", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
GI = lambda x, y, s=.62, f=False: ("gigi", "giraffe", x, y, s, f)
Z1 = lambda x, y, s=.5, f=True: ("zip", "zebra", x, y, s, f)
Z2 = lambda x, y, s=.5, f=True: ("zara", "zebra2", x, y, s, f)
Z3 = lambda x, y, s=.46, f=True: ("zed", "zebra", x, y, s, f)
PIP = lambda x, y, s=.5, f=False: ("pip", "bird_pip", x, y, s, f)
KIKI = lambda x, y, s=.5, f=False: ("kiki", "bird_kiki", x, y, s, f)
BO = lambda x, y, s=.5, f=False: ("bo", "bird_bo", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "savanna": [TU(620, 930), MI(380, 470)],
    "acacia": [TU(480, 930), GI(1270, 930), MI(260, 460)],
    "sandtrail": [TU(330, 930), Z1(1000, 930), Z2(1330, 935), Z3(1640, 930), MI(560, 450)],
    "rocks": [TU(520, 960), PIP(1180, 930), KIKI(1380, 940), BO(1600, 934), MI(300, 430)],
    "waterhole": [TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True), MI(760, 430)],
    "zoo_eve": [TU(700, 940), MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo: low in the frame, under the signs

TP = "392 -430"                                      # the pivot of Tumble's trunk
EAR = "250 -590"
BIRDS = ["pip", "kiki", "bo"]
ZEBRAS = ["zip", "zara", "zed"]
FLAP = lambda at, who="tumble", n=7: ("to", at, "#{p}" + who + "-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} flaps its ears")
WING = lambda at, who, n=9: ("to", at, "#{p}" + who + "-wing", {"rotation": -50, "svgOrigin": "20 -150", "duration": .12, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} flaps its wings")
MUNCH = lambda at, who, n=6: ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)
GRAZE = lambda at, who, deg=55: ("lookat", at, who, deg)
TRUNK0 = lambda deg: ("to", 0, "#{p}tumble-trunk", {"rotation": deg, "svgOrigin": TP, "duration": .01}, "")       # the trunk already in a pose when the shot starts
SUN_S = lambda x=1500, y=220, s=.8: prop("hs", art3.hot_sun, x, y, s)
SPIN = ("to", 0.05, "#{p}hs-rays", {"rotation": 60, "transformOrigin": "50% 50%", "duration": 6, "ease": "none"}, "")
SQ = lambda name, x0, y0, dx, dy, h=200, hidden=True: prop(name, lambda p: A3.squirt(p, dx, dy, h), x0, y0, 1.0, hidden)
SHW = lambda name, x, y, s=1.0, hidden=True: prop(name, A.shower, x, y, s, hidden)
RAIN = lambda at, who, d=1.6: ("fromto", at, "#{p}%s" % who, {"y": 0, "opacity": 1}, {"y": 120, "opacity": 0, "duration": d, "ease": "power1.in"}, "")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 G4:1 D5:1", "rest": 1},      # squirt and splash, run and fly (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 A4:1 F4:1 E4:1 G4:1 C5:1", "rest": 1}])     # we play together, you and I (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: Tumble wants a friend, everyone is busy
    S("acacia", (960, 590, 1780), "Can Tumble find a friend to play with? Everybody looks so busy!", beat="hook", tag="hook: Tumble and the busy giraffe",
      cam2=(960, 595, 1720), hide=["milo"], fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:play", "tumble", -60), MUNCH(0.3, "gigi", 10), ("hop", "w:friend", "tumble")],
      words=[("w:play", "PLAY WITH ME?", .3, .16, .7, "sun"), ("w:busy!", "SO BUSY!", .52, .4, .6, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tumble wants to play today
    S("savanna", WIDE, "Hello, I'm Milo! It's a sunny morning on the savanna. Hello, Tumble!", trans="iris", beat="goal", tag="sunny morning on the savanna",
      cam2=(960, 570, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Tumble!", "tumble")],
      words=[("w:sunny", "GOOD MORNING!", .62, .17, .66, "sun"), ("w:Tumble!", "TUMBLE", .42, .6, .62, "pill")]),
    S("savanna", TH("savanna"), "Hi, Milo! I want to play today. But who will play with me?", who="tumble", beat="goal", tag="Tumble: who will play with me",
      hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:play", "tumble"), ("trunk", "w:who", "tumble", -40), ("trunk", "w:me?", "tumble", 0)],
      words=[("w:play", "LET'S PLAY!", .74, .2, .8, "sun"), ("w:who", "WHO?", .74, .38, 1.0, "pill")]),
    S("savanna", (900, 640, 1600), "Let's find a friend! Come on, Tumble. Off we go, across the savanna!", beat="goal", tag="off they go",
      cam2=(900, 640, 1600), actors=[TU(420, 930), MI(260, 640)], fx=[("walk", 0.3, "tumble", 640, 4.4), ("fly", "w:Come", "milo", 1450, 560, 3.0), ("face", 0.02, "tumble", "happy")],
      words=[("w:friend!", "FIND A FRIEND!", .45, .12, .7, "sun")]),
    S("savanna", (960, 600, 1600), "What does Tumble want to do today? Play, or sleep?", q=True, beat="goal", tag="question: play or sleep", pause=3.2,
      cam2=(970, 610, 1540), actors=[TU(800, 930), MI(1320, 800)], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Play,", ["PLAY", "SLEEP"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: Gigi the giraffe is busy eating leaves high in the tree
    S("acacia", WIDE, "Look! There is Gigi the giraffe, by the tall tree. She is eating leaves, way up high!", trans="iris", beat="obstacle1", tag="Gigi eats leaves up high",
      cam2=(980, 560, 1800), actors=[TU(-100, 930), GI(1270, 930), MI(260, 460)], fx=[("walk", 0.2, "tumble", 560, 2.8), MUNCH(0.4, "gigi", 14), ("hop", "w:Gigi", "milo")],
      words=[("w:Gigi", "GIGI", .62, .5, .62, "pill"), ("w:high!", "WAY UP HIGH!", .46, .18, .7, "sun")]),
    S("acacia", TH("acacia", stage=[TU(460, 930)]), "Hello, Gigi! Will you play with me?", who="tumble", beat="obstacle1", tag="Tumble asks Gigi",
      actors=[TU(460, 930)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Gigi!", "tumble", -50), ("nod", "w:me?", "tumble")],
      words=[("w:play", "PLAY WITH ME?", .74, .24, .7, "sun")]),
    S("acacia", (1260, 470, 1100), "But Gigi is busy. Munch, munch! Giraffes spend lots of the day, eating leaves.", beat="obstacle1", tag="Gigi is busy eating",
      cam2=(1270, 470, 1040), actors=[GI(1270, 930)], fx=[MUNCH("w:Munch,", "gigi", 12), ("nod", "w:busy.", "gigi")],
      words=[("w:Munch,", "MUNCH, MUNCH!", .28, .2, .8, "sun"), ("w:leaves.", "LEAVES", .28, .38, .7, "pill")]),
    S("paper", (960, 520, 1560), "Giraffes eat leaves, high up in the trees. They grab them, with a long, long tongue!", beat="fact", tag="fact: giraffes eat leaves high up",
      cam2=(960, 530, 1480), actors=[GI(760, 1000, .6)], props=[prop("lv", A.leaves, 980, 420, 1.0), prop("tg", A.tongue, 1024, 430, 1.0, True)],
      fx=[MUNCH("w:leaves,", "gigi", 6), ("show", "w:tongue!", "tg")],
      words=[("w:high", "HIGH UP!", .78, .16, .7, "sun"), ("w:tongue!", "LONG TONGUE!", .74, .62, .62, "pill")]),
    S("paper", (960, 560, 1560), "Where does a giraffe find her leaves? High up, or down low?", q=True, beat="fact", tag="question: high up or down low", pause=3.2,
      cam2=(960, 570, 1500), actors=[GI(960, 1000, .48)], props=[prop("lv", A.leaves, 1185, 530, .8)], fx=[MUNCH(0.4, "gigi", 4), ("signs", "w:High", ["HIGH", "LOW"], 0, "wait:1.8")]),
    S("acacia", (870, 560, 1580), "Tumble tries to reach the leaves too. Stretch, stretch... Oh! They are too high.", beat="obstacle1", tag="Tumble stretches: too high",
      cam2=(875, 560, 1540), actors=[TU(560, 930), GI(1270, 930)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Stretch,", "tumble", -100, .8), ("to", "w:Stretch,", "#{p}tumble", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 3}, "Tumble stands tall"),
          ("face", "w:Oh!", "tumble", "wow"), ("trunk", "w:high.", "tumble", 0, .6), MUNCH(0.4, "gigi", 12)],
      words=[("w:Stretch,", "STRETCH!", .26, .14, .8, "sun"), ("w:high.", "TOO HIGH!", .62, .46, .7, "pill")]),
    S("acacia", (700, 640, 1400), "Can you stretch up high, like Tumble? Stretch, stretch, stretch!", q=True, beat="obstacle1", tag="copy me: stretch up high", pause=3.0,
      cam2=(700, 650, 1320), actors=[TU(560, 930), MI(1180, 800)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Stretch,", "tumble", -100, .6), ("to", "w:Stretch,", "#{p}tumble", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 7}, ""), ("hop", "wait:0.6", "milo")],
      words=[("w:Stretch,", "STRETCH UP!", .74, .14, .7, "sun"), ("wait:0.4", "YOUR TURN!", .74, .3, .7, "pill")]),
    S("acacia", (760, 640, 1500), "Can Tumble reach the high leaves? Yes, or no?", q=True, beat="obstacle1", tag="question: can he reach", pause=3.2,
      cam2=(770, 650, 1440), actors=[TU(560, 930)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    S("acacia", TH("acacia", stage=[TU(460, 930)]), "I can't reach. Gigi is too tall, and too busy. Let's ask somebody else!", who="tumble", beat="obstacle1", tag="Tumble: let's ask somebody else",
      actors=[TU(460, 930)], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:tall,", "tumble"), ("face", "w:Let's", "tumble", "happy")],
      words=[("w:tall,", "TOO TALL!", .74, .2, .8, "pill"), ("w:else!", "SOMEBODY ELSE!", .72, .42, .6, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the zebras graze together, then run too fast
    S("sandtrail", WIDE, "Next, Tumble finds the zebras. They are eating grass, all together.", trans="iris", beat="obstacle2", tag="the zebras graze together",
      cam2=(980, 560, 1800), actors=[TU(-120, 930), Z1(1000, 930), Z2(1330, 935), Z3(1640, 930), MI(560, 450)],
      fx=[("walk", 0.2, "tumble", 450, 2.6), GRAZE(0.3, "zip"), GRAZE(0.6, "zara"), GRAZE(0.9, "zed"), ("hop", "w:zebras.", "milo")],
      words=[("w:zebras.", "ZEBRAS!", .5, .18, .8, "sun"), ("w:together.", "ALL TOGETHER", .7, .34, .62, "pill")]),
    S("paper_blue", (960, 520, 1560), "Zebras live together, in big groups, called herds. They eat, and sleep, together!", beat="fact", tag="fact: zebras live in herds",
      cam2=(960, 530, 1480), actors=[Z1(560, 860, .42), Z2(960, 880, .46), Z3(1360, 860, .42)],
      fx=[GRAZE("w:eat,", "zip"), GRAZE("w:eat,", "zara"), GRAZE("w:eat,", "zed"), ("lookat", "w:sleep,", "zip", 0), ("lookat", "w:sleep,", "zara", 0), ("lookat", "w:sleep,", "zed", 0)],
      words=[("w:herds.", "A HERD!", .5, .14, .9, "sun"), ("w:sleep,", "EAT AND SLEEP", .5, .3, .6, "pill")]),
    S("paper_blue", (960, 560, 1560), "What do we call a big group of zebras? A herd, or a nest?", q=True, beat="fact", tag="question: herd or nest", pause=3.2,
      cam2=(960, 570, 1500), actors=[Z1(700, 900, .4), Z2(1000, 910, .42), Z3(1300, 900, .4)], fx=[("signs", "w:herd,", ["HERD", "NEST"], 0, "wait:1.8")]),
    S("sandtrail", TH("sandtrail", stage=[TU(330, 930)]), "Hello, zebras! Can I play too?", who="tumble", beat="obstacle2", tag="Tumble asks the zebras",
      actors=[TU(330, 930)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:zebras!", "tumble", -50), ("nod", "w:too?", "tumble")],
      words=[("w:play", "CAN I PLAY?", .74, .24, .7, "sun")]),
    S("sandtrail", (1000, 600, 1900), "But off they go! The zebras run, clip, clop, clip, clop! Tumble runs after them... puff, puff!", beat="obstacle2", tag="the zebras run too fast",
      cam2=(1000, 600, 1900), actors=[TU(330, 930), Z1(1000, 930, .5, False), Z2(1330, 935, .5, False), Z3(1640, 930, .46, False), MI(560, 450)],
      fx=[("walk", "w:off", "zip", 1500, 3.2), ("walk", "w:off", "zara", 1400, 3.0), ("walk", "w:off", "zed", 1300, 2.8), ("walk", "w:Tumble", "tumble", 360, 2.6),
          ("face", "w:puff,", "tumble", "sleepy"), ("fly", "w:Tumble", "milo", 1500, 540, 2.0)],
      words=[("w:clip,", "CLIP, CLOP!", .62, .14, .8, "sun"), ("w:puff,", "PUFF, PUFF!", .3, .3, .7, "pill")]),
    S("sandtrail", (700, 640, 1400), "Can you run on the spot, like the zebras? Clip, clop, clip, clop!", q=True, beat="obstacle2", tag="copy me: run on the spot", pause=3.0,
      cam2=(700, 650, 1320), actors=[TU(480, 930), MI(1180, 800)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:Clip,", "tumble", 0, 4.4), ("to", "w:Clip,", "#{p}tumble", {"y": "-=18", "duration": .2, "yoyo": True, "repeat": 19}, "Tumble runs on the spot"), ("hop", "wait:0.6", "milo")],
      words=[("w:Clip,", "CLIP, CLOP!", .74, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .3, .7, "pill")]),
    S("sandtrail", TH("sandtrail", stage=[TU(480, 930)]), "Oh! The zebras are too fast for me.", who="tumble", beat="obstacle2", tag="Tumble: too fast",
      actors=[TU(480, 930)], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:fast", "tumble")],
      words=[("w:fast", "TOO FAST!", .74, .26, .9, "pill")]),
    S("sandtrail", (1000, 620, 1800), "Who was faster? The zebras, or Tumble?", q=True, beat="obstacle2", tag="question: who was faster", pause=3.2,
      cam2=(1010, 630, 1740), actors=[TU(480, 930), Z1(1500, 930, .4, False), Z2(1720, 935, .4, False)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:zebras,", ["ZEBRAS", "TUMBLE"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: the birds fly up into the sky
    S("rocks", WIDE, "Then Tumble sees his bird friends, Pip, Kiki and Bo, hopping on the rocks.", trans="iris", beat="obstacle3", tag="the birds on the rocks",
      cam2=(980, 560, 1800), actors=[TU(-100, 960), PIP(1180, 930), KIKI(1380, 940), BO(1600, 934), MI(300, 430)],
      fx=[("walk", 0.2, "tumble", 620, 2.8), ("hop", "w:Pip,", "pip"), ("hop", "w:Kiki", "kiki"), ("hop", "w:Bo,", "bo")],
      words=[("w:Pip,", "PIP", .61, .5, .5, "pill"), ("w:Kiki", "KIKI", .72, .58, .5, "pill"), ("w:Bo,", "BO", .83, .5, .5, "pill")]),
    S("rocks", TH("rocks", stage=[TU(520, 960)]), "Pip! Kiki! Bo! Let's play together!", who="tumble", beat="obstacle3", tag="Tumble asks the birds",
      actors=[TU(520, 960)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:play", "tumble", -60), ("nod", "w:together!", "tumble")],
      words=[("w:play", "LET'S PLAY!", .74, .24, .8, "sun")]),
    S("rocks", (1000, 520, 1800), "Whoosh! The birds fly up, up, high into the sky. Tumble flaps his big ears... but elephants can't fly!", beat="obstacle3", tag="the birds fly up, Tumble flaps",
      cam2=(1000, 500, 1800), actors=[TU(520, 960), PIP(1180, 930), KIKI(1380, 940), BO(1600, 934), MI(300, 430)],
      fx=[WING("w:Whoosh!", "pip", 29), WING("w:Whoosh!", "kiki", 29), WING("w:Whoosh!", "bo", 29), ("fly", "w:Whoosh!", "pip", 1300, 360, 2.4), ("fly", "w:Whoosh!", "kiki", 1560, 280, 2.6), ("fly", "w:Whoosh!", "bo", 1800, 380, 2.8),
          FLAP("w:flaps", "tumble", 11), ("face", "w:can't", "tumble", "wow")],
      words=[("w:up,", "UP, UP!", .7, .12, .8, "sun"), ("w:flaps", "FLAP, FLAP!", .42, .34, .7, "pill")]),
    S("rocks", (700, 660, 1400), "Can you flap your arms, like wings? Flap, flap, flap!", q=True, beat="obstacle3", tag="copy me: flap like wings", pause=3.0,
      cam2=(700, 670, 1320), actors=[TU(420, 960), MI(1150, 860)], fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:Flap,", "tumble", 200, 1.8), FLAP("w:Flap,", "tumble", 23), ("hop", "wait:0.6", "milo", 2)],
      words=[("w:Flap,", "FLAP, FLAP!", .74, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .3, .7, "pill")]),
    S("rocks", (800, 660, 1500), "Can an elephant fly, like a bird? Yes, or no?", q=True, beat="obstacle3", tag="question: can an elephant fly", pause=3.2,
      cam2=(810, 670, 1440), actors=[TU(520, 960)], fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: Tumble feels a little sad (gentle: nobody cries, Milo stays)
    S("savanna", (700, 660, 1400), "Tumble sits down, under a little tree. Nobody can play with him. He feels a little sad.", trans="iris", beat="low", tag="Tumble sits, a little sad",
      cam2=(710, 670, 1340), actors=[TU(560, 930), MI(1040, 600)], fx=[("face", 0.02, "tumble", "sad"), ("to", 0.3, "#{p}tumble", {"y": "+=14", "duration": .8}, "Tumble sits down"), ("lookat", "w:sad.", "tumble", 10)],
      words=[("w:sad.", "A LITTLE SAD", .5, .14, .66, "pill")]),
    S("savanna", TH("savanna", stage=[TU(560, 944)]), "Gigi is too tall. The zebras are too fast. The birds can fly. Maybe I'm too different to play.", who="tumble", beat="low", tag="Tumble: too different",
      actors=[TU(560, 944)], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:tall.", "tumble"), ("nod", "w:fly.", "tumble"), ("lookat", "w:Maybe", "tumble", 10)],
      words=[("w:tall.", "TALL", .76, .16, .6, "pill"), ("w:fast.", "FAST", .76, .3, .6, "pill"), ("w:fly.", "FLY", .76, .44, .6, "pill")]),
    S("savanna", (700, 640, 1300), "It's okay, Tumble. I am right here with you. And being different can be a good thing!", beat="low", tag="Milo: different can be good",
      cam2=(700, 650, 1240), actors=[TU(560, 944), MI(1040, 560)], fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1080, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:good", "tumble", "happy")],
      words=[("w:right", "RIGHT HERE", .72, .14, .7, "sun"), ("w:different", "DIFFERENT IS GOOD!", .5, .3, .56, "pill")]),
    S("savanna", (700, 680, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2, cam2=(700, 690, 1240),
      actors=[TU(560, 944), MI(1160, 830)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: the sun gets hot; Tumble's own idea; the splash game at the water hole
    S("savanna", WIDE, "The sun gets hotter, and hotter. Phew! Everybody on the savanna is hot.", beat="solution", tag="the sun gets hot",
      cam2=(960, 560, 1800), actors=[TU(560, 944), MI(1040, 560)], props=[SUN_S()], fx=[SPIN, ("face", 0.02, "tumble", "sad"), FLAP("w:Phew!", "tumble", 9),
          ("to", "w:hotter,", "#{p}hs", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 3}, "the sun glows")],
      words=[("w:hotter,", "SO HOT!", .5, .18, .8, "sun")]),
    S("savanna", TH("savanna", w=960, stage=[TU(560, 944)]), "I know! I can do something special, with my trunk! Come to the water hole, everybody!", who="tumble", beat="solution", tag="Tumble's idea: the water hole",
      actors=[TU(560, 944)], props=[prop("bulb", A13.think_bulb, 820, 560, .55, True)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:special,", "tumble", "happy"), ("trunk", "w:trunk!", "tumble", -80), ("hop", "w:everybody!", "tumble")],
      words=[("w:trunk!", "MY TRUNK!", .8, .32, .66, "sun"), ("w:everybody!", "COME ON!", .8, .48, .66, "pill")]),
    S("waterhole", (760, 600, 1500), "At the water hole, Tumble fills his trunk with water, and... squirt! Ahh, so cool!", trans="iris", beat="solution", tag="Tumble squirts himself",
      cam2=(770, 600, 1440), actors=[TU(420, 925), MI(1260, 760)], props=[SQ("sq", 825, 531, -330, 120, 170)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:fills", "tumble", 30, .6), ("trunk", "w:squirt!", "tumble", -100, .4), ("show", "w:squirt!", "sq"), ("hide", "w:cool!", "sq"), ("face", "w:Ahh,", "tumble", "wow"), ("hop", "w:cool!", "milo")],
      words=[("w:squirt!", "SQUIRT!", .7, .14, .9, "sun"), ("w:cool!", "SO COOL!", .7, .32, .7, "pill")]),
    S("paper_pink", (960, 520, 1560), "Elephants keep cool, by squirting cool water over their bodies, with their trunks!", beat="fact", tag="fact: elephants squirt water to keep cool",
      cam2=(960, 530, 1480), actors=[TU(700, 900, .7)], props=[SQ("sq", 700 + 261 * .7 + 2, 900 - 636 * .7, -360, 140, 190), SHW("sh", 600, 400, .9)],
      fx=[TRUNK0(-100), ("show", "w:squirting", "sq"), ("show", "w:water", "sh"), ("face", "w:cool,", "tumble", "happy"), FLAP("w:bodies,", "tumble", 7)],
      words=[("w:squirting", "SQUIRT!", .76, .16, .9, "sun"), ("w:cool,", "COOL!", .76, .34, .9, "pill")]),
    S("paper_pink", (960, 560, 1560), "How does an elephant keep cool? Squirt water, or wear a hat?", q=True, beat="fact", tag="question: squirt or hat", pause=3.2,
      cam2=(960, 570, 1500), actors=[TU(800, 960, .56)], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Squirt", ["SQUIRT", "HAT"], 0, "wait:1.8")]),
    S("waterhole", (1200, 560, 1700), "Gigi bends down, and Tumble gives her a cool shower! Gigi loves it.", beat="solution", tag="Gigi gets a shower",
      cam2=(1210, 560, 1640), actors=[TU(420, 925), GI(1660, 920, .6, True)], props=[SQ("sq", 855, 734, 640, -150, 260), SHW("sh", 1500, 380, .9)],
      fx=[("face", 0.02, "tumble", "happy"), ("lookat", "w:bends", "gigi", 28), ("trunk", "w:gives", "tumble", -40, .4), ("show", "w:gives", "sq"), ("show", "w:shower!", "sh"), RAIN("w:shower!", "sh", 2.0)],
      words=[("w:shower!", "A COOL SHOWER!", .3, .14, .66, "sun")]),
    S("waterhole", (1000, 600, 1800), "The zebras run through the water drops. Clip, clop, splash!", beat="solution", tag="the zebras run through the drops",
      cam2=(1010, 600, 1740), actors=[TU(420, 925), Z1(2100, 925), Z2(2400, 930), MI(640, 330)], props=[SQ("sq", 855, 734, 520, -60, 260, False), SHW("sh", 1360, 640, 1.0, False)],
      fx=[TRUNK0(-40), ("face", 0.02, "tumble", "happy"), ("walk", 0.3, "zip", -1100, 4.0), ("walk", 0.5, "zara", -1000, 4.0), ("hop", "w:splash!", "milo")],
      words=[("w:splash!", "SPLASH!", .7, .14, .9, "sun")]),
    S("waterhole", (1000, 560, 1800), "And Pip, Kiki and Bo fly through the sparkly drops. Look at them go!", beat="solution", tag="the birds fly through the drops",
      cam2=(1010, 560, 1740), actors=[TU(420, 925), PIP(1900, 300, .45), KIKI(2100, 400, .45), BO(2300, 340, .45)], props=[SQ("sq", 855, 734, 520, -60, 260, False), SHW("sh", 1360, 640, 1.0, False)],
      fx=[TRUNK0(-40), ("face", 0.02, "tumble", "happy"), WING(0.1, "pip", 39), WING(0.1, "kiki", 39), WING(0.1, "bo", 39),
          ("fly", 0.3, "pip", 900, 360, 3.2), ("fly", 0.5, "kiki", 1100, 280, 3.2), ("fly", 0.7, "bo", 1300, 380, 3.2)],
      words=[("w:go!", "WHEEE!", .3, .2, .9, "sun")]),
    S("waterhole", (700, 640, 1400), "Can you squirt, like Tumble? Lift your arm like a trunk, and... squirt!", q=True, beat="solution", tag="copy me: squirt", pause=3.0,
      cam2=(700, 650, 1320), actors=[TU(420, 925)], props=[SQ("sq", 855, 734, 340, -40, 180)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Lift", "tumble", -40, .5), ("show", "w:squirt!:2", "sq"), FLAP("wait:0.6", "tumble", 7)],
      words=[("w:squirt!:2", "SQUIRT!", .74, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .36, .7, "pill")]),
    S("waterhole", TH("waterhole", stage=[TU(420, 925)]), "Look! Everyone can play my splash game! Tall, fast, or flying, we all play together!", who="tumble", beat="solution", tag="Tumble: we all play together",
      actors=[TU(420, 925)], fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Everyone", "tumble"), ("nod", "w:together!", "tumble")],
      words=[("w:splash", "SPLASH GAME!", .74, .2, .7, "sun"), ("w:together!", "ALL TOGETHER!", .74, .38, .66, "pill")]),
    S("waterhole", (1000, 600, 1800), "Did Tumble find friends to play with? Yes, or no?", q=True, beat="solution", tag="question: did he find friends", pause=3.2,
      cam2=(1010, 610, 1740), actors=[TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the song moment: Tumble SAYS the rhyme, then the tune on instruments
    S("waterhole", TH("waterhole", w=1000, stage=[TU(420, 925)]), "Squirt and splash, run and fly! We play together, you and I!", who="tumble", beat="solution", tag="the splash rhyme",
      actors=[TU(420, 925)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Squirt", "tumble", -60), ("nod", "w:fly!", "tumble"), ("hop", "w:I!", "tumble")],
      words=[("w:Squirt", "SQUIRT AND SPLASH!", .74, .18, .56, "sun"), ("w:together,", "PLAY TOGETHER!", .74, .34, .56, "pill")]),
    S("waterhole", (1060, 560, 1900), who="", sing=SING_PLAY, beat="song", tag="song: squirt and splash", cam2=(1040, 590, 1700),
      actors=[TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True), PIP(900, 470, .42), KIKI(1100, 450, .42), MI(720, 470)],
      props=[SQ("sq", 855, 734, 520, -60, 260, False)],
      fx=[TRUNK0(-40), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), WING(0.1, "pip", 49), WING(0.1, "kiki", 49),
          ("fly", TB(1), "pip", 1250, 400, 2.0), ("fly", TB(1), "kiki", 1050, 440, 2.0), ("fly", TB(6), "pip", 980, 520, 2.0), ("fly", TB(6), "kiki", 1180, 480, 2.0),
          ("hop", TB(2), "zip"), ("hop", TB(4), "zara"), ("nod", TB(3), "gigi"), ("hop", TB(8), "milo"), ("hop", TB(10), "zip"), ("hop", TB(12), "zara"), ("nod", TB(11), "gigi"),
          ("word", TB(0), "SQUIRT AND SPLASH!", {"x": 1180, "y": 200, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "PLAY TOGETHER!", .64, .2, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: everyone cool and happy, together
    S("waterhole", (1060, 600, 1900), "Now everybody is cool, and happy, playing together at the water hole.", trans="iris", beat="ending", tag="everybody cool and happy",
      cam2=(1080, 610, 1820), actors=[TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True), PIP(300, 400, .42), KIKI(440, 370, .42), BO(580, 400, .42)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), WING(0.1, "pip", 29), WING(0.1, "kiki", 29), WING(0.1, "bo", 29), ("hop", "w:happy,", "tumble"), ("nod", "w:together", "gigi")],
      words=[("w:happy,", "COOL AND HAPPY!", .44, .2, .66, "sun")]),
    S("waterhole", MB("waterhole", 820, 0, -40, stage=[MI(1200, 430)]), "Tumble, you did not need to be like your friends. You shared what you can do!", beat="ending", tag="Milo: you shared what you can do",
      actors=[MI(1200, 430)], fx=[("hop", "w:shared", "milo"), ("hop", "w:do!", "milo")],
      words=[("w:shared", "YOU SHARED!", .5, .12, .7, "sun")]),
    S("acacia", (1000, 600, 1700), "Do you remember? What does a giraffe eat? Leaves, or fish?", q=True, beat="ending", tag="question: leaves or fish", pause=3.2,
      cam2=(1010, 610, 1640), actors=[GI(1270, 930)], fx=[MUNCH(0.4, "gigi", 8), ("signs", "w:Leaves,", ["LEAVES", "FISH"], 0, "wait:1.8")]),
    S("sandtrail", (1100, 620, 1700), "And what is a big group of zebras called? A herd, or a nest?", q=True, beat="ending", tag="question: herd or nest again", pause=3.2,
      cam2=(1110, 630, 1640), actors=[Z1(1000, 930), Z2(1330, 935), Z3(1640, 930)], fx=[GRAZE(0.3, "zip"), GRAZE(0.5, "zara"), ("signs", "w:herd,", ["HERD", "NEST"], 0, "wait:1.8")]),
    S("waterhole", (1060, 580, 1900), "Squirt and splash, run and fly! We play together, you and I!", beat="ending", tag="the closing rhyme", cam2=(1080, 590, 1820),
      actors=[TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True), MI(330, 430)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("hop", "w:Squirt", "milo"), ("hop", "w:run", "zip"), ("hop", "w:together,", "tumble"), ("nod", "w:I!", "gigi")],
      words=[("w:Squirt", "SQUIRT AND SPLASH!", .44, .18, .6, "sun"), ("w:together,", "PLAY TOGETHER!", .44, .3, .58, "pill")]),
    S("waterhole", (1100, 600, 1700), who="", sing=SING_END, beat="song", tag="song: hooray", cam2=(1080, 600, 1820),
      actors=[TU(420, 925), Z1(1080, 925), Z2(1340, 930), GI(1660, 920, .6, True), MI(330, 450)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "gigi", "happy"), ("hop", 1.0, "milo"), ("hop", 1.6, "tumble"), ("hop", 2.0, "zip"), ("hop", 2.2, "zara"), ("nod", 1.4, "gigi")],
      words=[(TB(3), "HOORAY!", .5, .16, .9, "sun")]),
    S("zoo_eve", (900, 640, 1500), "What a fun day on the savanna! See you on the next adventure, friends!", trans="iris", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1440), fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:fun", "milo"), ("trunk", "w:See", "tumble", -60)],
      words=[("w:fun", "A FUN DAY!", .3, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Tumble waving his trunk up at tall Gigi, who is busy eating; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep21": {"place": "acacia", "cam": (960, 560, 1500),
                "actors": [("tumble", 560, 960, .78, False, "gsap.set('#P-trunk',{rotation:-115,svgOrigin:'392 -430'});"),
                           ("giraffe", 1330, 930, .62, False, "")],
                "props": [],
                "words": [("HELLO, GIRAFFE!", 640, 250, 120, "sun", -5)]},
}
