"""za_ep28 - Milo's Zoo Adventures: "Can Tumble Play Hide-and-Seek?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant.
Milo and Tumble play hide-and-seek on the savanna, and Tumble wants to hide. But a little bush is too small (his ears, trunk and tail stick
out), a big rock is not wide enough (his bottom and tail peek out) and a little tree is too thin and too short: Milo finds him at once, every
time. Low moment: Tumble sits down and feels a little sad ("maybe big elephants can't play hide-and-seek"; never crying; Milo stays with him).
Then Tumble has his own idea: the water hole is big. While Milo counts, Tumble wades into its deep middle until only the tip of his trunk
peeks out, like a snorkel. Milo looks everywhere and cannot find him, until Tumble pops up with a big fountain of water. Then it is Milo's
turn to hide, and they play all afternoon. Tumble SAYS the rhyme, the tune is played on instruments.
Nobody is hurt, lost, crying or trapped: Tumble is never lost (the children see his trunk tip all the time), the water hole is calm, Milo
says that only an elephant can hide like that, with a trunk.

FACTS, read at the source on Dec 3 2026, about 9:00 AM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [NG]  National Geographic, African elephant (nationalgeographic.com/animals/mammals/facts/african-elephant)
   "African elephants are the largest land animals on Earth."
   "Elephants are fond of water and enjoy showering by sucking water into their trunks and spraying it all over themselves."
 [LS]  Live Science, "Elephants: Facts about Earth's largest living land animals" (livescience.com/27320-elephants.html)
   "Elephants are the largest land animals on Earth"
   "Elephants can use their trunk like a snorkel in the water."
 [EV]  ElephantVoices, The Elephant Ethogram, "Snorkel" (elephantvoices.org/the-elephant-ethogram/snorkel)
   "When Swimming, Bathing or during social play in deep water, using the trunk as a snorkel to breathe."
 [RR]  Ranger Rick (National Wildlife Federation), "Elephant snorkels" (rangerrick.org/zoobooks/elephant-snorkels)
   "Elephants are wonderful swimmers and have built-in snorkels!"
 Said as facts in the film (three fact boards, questions, recap): African elephants are the biggest animals on land [NG, LS]; elephants are
 good swimmers, and an elephant can use its trunk like a snorkel, to breathe in the water [LS, EV, RR]; elephants suck water into their
 trunks and spray it all over themselves [NG].
 NOT said as facts: how heavy or tall an elephant is, how long it can stay in the water, anything about bushes, rocks or trees (story places),
 that elephants play hide-and-seek (the game is this story).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep03 as A3          # rocks place, squirt
import art_za_ep13 as A13         # think_bulb
import art_za_ep21 as A21         # waterhole place, shower
import art_za_ep28 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep28", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Can Tumble Play Hide-and-Seek?", "thumb_text": "WHERE?",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Tumble play hide-and-seek? Milo and Tumble the baby elephant play a game on the savanna, and Tumble wants to hide. But the "
                      "little bush is too small, the big rock is not wide enough, and the little tree is too thin: Milo finds him every time! Then "
                      "Tumble has his very own idea at the water hole... A gentle savanna adventure for ages 2-6 about being big and finding your own "
                      "way, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that African elephants are the biggest animals on land, that an elephant can use its trunk like a snorkel to breathe "
                      "in the water, and that elephants spray water all over themselves with their trunks.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (African elephant); Live Science (Elephants: facts about Earth's largest "
                      "living land animals); ElephantVoices (The Elephant Ethogram: snorkel); Ranger Rick, National Wildlife Federation (elephant snorkels)."),
      "tags": ["elephant for kids", "baby elephant", "hide and seek for kids", "hide and seek cartoon", "savanna animals for kids", "elephant trunk",
               "animal stories for kids", "kids adventure cartoon", "nature for kids", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y=930, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
GND = 930
STAGES = {
    "bushland": [TU(420), MI(1400, 460)],
    "rocks": [TU(520, 960), MI(300, 430)],
    "acacia": [TU(480), MI(1100, 460)],
    "savanna": [TU(620), MI(1040, 600)],
    "waterhole": [TU(380, 925), MI(260, 600)],
    "zoo_eve": [TU(700, 940), MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo: low in the frame, under the signs

TP = "392 -430"                                      # the pivot of Tumble's trunk
EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
WAG = lambda at, n=7: ("to", at, "#{p}tumble-tail", {"rotation": 22, "svgOrigin": "-268 -390", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble's tail wiggles")
TRUNK0 = lambda deg: ("to", 0, "#{p}tumble-trunk", {"rotation": deg, "svgOrigin": TP, "duration": .01}, "")       # the trunk already in a pose when the shot starts
EYES = lambda at, n=3: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -40, "duration": .4, "yoyo": True, "repeat": n}, "Milo covers his eyes")

# the hiding places, drawn in front of Tumble
BUSH = lambda x=900, y=GND + 6, s=1.0: prop("bush", A.bush, x, y, s)
ROCK = lambda x=760, y=966, s=1.25: prop("rock", A.bigrock, x, y, s)
TREE = lambda x=640, y=GND + 4, s=1.0: prop("tree", A.littletree, x, y, s)
POOL = lambda: prop("pool", A.pool, 1150, 900, .8)                     # the deep middle of the water hole (x 550-1750 from y 900 down)
TIP = lambda hidden=False: prop("tip", A.tip, 1180, 904, 1.3, hidden)  # only the tip of Tumble's trunk
RIPPLE = lambda at, n=7: ("to", at, ".{p}tip-r2", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .8, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "ripples round the trunk tip")
TW = lambda x: TU(x, 1060)                                              # Tumble standing in the deep middle: only his head, ears and back above the water
FOUNT = lambda x, hidden=True: prop("ft", A.fountain, x + 405, 1060 - 394, 1.0, hidden)   # the fountain from the tip of his trunk held straight up (-100)
SQ = lambda name, x0, y0, dx, dy, h=200, hidden=True: prop(name, lambda p: A3.squirt(p, dx, dy, h), x0, y0, 1.0, hidden)
SHW = lambda name, x, y, s=1.0, hidden=True: prop(name, A21.shower, x, y, s, hidden)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 G4:1 E4:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # too big for the bush, too wide for the rock (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # too tall for the tree, but the water hides me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Too big for the bush, too wide for the rock, too tall for the little tree. But the water hole is big, like me!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: a trunk tip in the water hole, Milo searching
    S("waterhole", (1050, 720, 1400), "Can Tumble play hide-and-seek? Where is Tumble hiding? Can you see him?", beat="hook", tag="hook: the trunk tip",
      cam2=(1080, 740, 1300), actors=[MI(520, 760)], hide=["tumble"], props=[POOL(), TIP()],
      fx=[("face", 0.02, "milo", "wow"), RIPPLE(0.1), ("fly", "w:Where", "milo", 640, 700, 2.0), ("lookat", "w:see", "milo", -10)],
      words=[("w:hide-and-seek?", "HIDE-AND-SEEK!", .36, .16, .62, "sun"), ("w:see", "WHERE?", .74, .3, .8, "pill")]),
    S("waterhole", (1150, 700, 1200), "Is Tumble hiding in the water, or up in a tree?", q=True, beat="hook", tag="question: water or tree", pause=3.2,
      cam2=(1150, 720, 1260), actors=[MI(700, 800)], hide=["tumble"], props=[POOL(), TIP()], fx=[RIPPLE(0.1, 11), ("signs", "w:water,", ["WATER", "TREE"], 0, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: hide-and-seek; Tumble wants to hide
    S("bushland", WIDE, "Hello, I'm Milo! Hello, Tumble the baby elephant! Today, we play hide-and-seek!", trans="iris", beat="goal", tag="hide-and-seek on the savanna",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Tumble", "tumble"), FLAP("w:play")],
      words=[("w:Tumble", "TUMBLE", .38, .5, .62, "pill"), ("w:hide-and-seek!", "HIDE-AND-SEEK!", .62, .16, .62, "sun")]),
    S("bushland", TH("bushland"), "Yay! I want to hide! I will find the best hiding place!", who="tumble", beat="goal", tag="Tumble: I want to hide",
      hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Yay!", "tumble", -60), ("trunk", "w:best", "tumble", 0), ("nod", "w:place!", "tumble")],
      words=[("w:hide!", "I WANT TO HIDE!", .74, .2, .56, "sun"), ("w:best", "THE BEST PLACE!", .74, .38, .56, "pill")]),
    S("bushland", MB("bushland", stage=[MI(1400, 700)]), "Okay! I cover my eyes, and count. One, two, three!", who="milo", beat="goal", tag="Milo: I count",
      actors=[MI(1400, 700)], fx=[("face", 0.02, "milo", "happy"), EYES("w:cover", 1), ("hop", "w:One,", "milo"), ("hop", "w:three!", "milo")],
      words=[("w:One,", "1", .24, .2, .9, "sun"), ("w:two,", "2", .5, .14, .9, "sun"), ("w:three!", "3", .76, .2, .9, "sun")]),
    S("bushland", (1000, 640, 1500), "Can you cover your eyes, like Milo? Cover your eyes, and count! One, two, three!", q=True, beat="goal", tag="copy me: cover your eyes and count", pause=3.0,
      cam2=(1000, 650, 1760), actors=[TU(560), MI(1300, 700)],
      fx=[("face", 0.02, "tumble", "happy"), EYES("w:Cover", 5), ("fly", "w:One,", "milo", 1400, 600, 1.6), ("hop", "wait:0.6", "tumble"), ("fly", "wait:1.4", "milo", 1300, 700, 1.2)],
      words=[("w:eyes,", "COVER YOUR EYES!", .5, .14, .6, "sun"), ("wait:0.4", "YOUR TURN!", .5, .28, .66, "pill")]),
    S("paper", (960, 540, 1560), "Tumble is an elephant. And African elephants are the biggest animals, on land!", beat="fact", tag="fact: the biggest on land",
      cam2=(960, 550, 1480), props=[prop("bb", A.bigboard, 960, 820, .9)],
      fx=[("to", "w:biggest", "#{p}bb-big", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .5, "yoyo": True, "repeat": 3}, "the big elephant grows a little")],
      words=[("w:biggest", "THE BIGGEST!", .66, .16, .62, "sun"), ("w:land!", "ON LAND", .3, .3, .6, "pill")]),
    S("paper", (960, 600, 1560), "Which animal is the biggest on land? The elephant, or the zebra?", q=True, beat="fact", tag="question: elephant or zebra", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("bb", A.bigboard, 960, 940, .75)], fx=[("signs", "w:elephant,", ["ELEPHANT", "ZEBRA"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: the little bush: too small
    S("bushland", WIDE, "Tumble runs to a little bush, and hides behind it. Ready or not, here comes Milo!", trans="iris", beat="obstacle1", tag="behind the little bush",
      cam2=(980, 560, 1800), actors=[TU(260), MI(1600, 420)], props=[BUSH()],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 560, 3.0), ("fly", "w:Ready", "milo", 1350, 460, 2.0)],
      words=[("w:little", "A LITTLE BUSH", .5, .16, .6, "pill"), ("w:Ready", "READY OR NOT!", .44, .3, .55, "sun")]),
    S("bushland", (1000, 700, 1100), "Peekaboo! Milo sees Tumble's ears, and his trunk, and his tail!", beat="obstacle1", tag="Milo sees ears, trunk, tail",
      cam2=(1000, 710, 1040), actors=[TU(820)], props=[BUSH()], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), FLAP("w:ears,", 5), ("trunk", "w:trunk,", "tumble", -50, .4), ("trunk", "w:tail!", "tumble", 0, .4), WAG("w:tail!", 5)],
      words=[("w:Peekaboo!", "I SEE YOU!", .3, .16, .7, "sun")]),
    S("bushland", TH("bushland", stage=[TU(820)]), "Oh! The bush is too little, and I am too big!", who="tumble", beat="obstacle1", tag="Tumble: the bush is too little",
      actors=[TU(820)], props=[BUSH()], hide=["milo"], fx=[("face", 0.02, "tumble", "wow"), ("nod", "w:big!", "tumble")],
      words=[("w:little,", "TOO LITTLE!", .2, .2, .62, "pill"), ("w:big!", "TOO BIG!", .2, .36, .7, "sun")]),
    S("bushland", (1000, 640, 1500), "Is the little bush big enough for Tumble? Yes, or no?", q=True, beat="obstacle1", tag="question: bush big enough", pause=3.2,
      cam2=(1000, 650, 1760), actors=[TU(820), MI(1500, 520)], props=[BUSH()],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("fly", "w:Yes,", "milo", 1520, 640, 1.6), WAG("wait:1.2", 3)]),
    S("bushland", (900, 640, 1400), "Can you curl up small, like a little ball? Curl up, small and round!", q=True, beat="obstacle1", tag="copy me: curl up small", pause=3.0,
      cam2=(900, 650, 1640), actors=[TU(560), MI(1250, 640)],
      fx=[("face", 0.02, "tumble", "happy"), ("to", "w:Curl", "#{p}tumble", {"scaleY": .9, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 5}, "Tumble curls up small"),
          ("fly", "w:small,", "milo", 1350, 560, 1.4), ("hop", "wait:0.6", "milo"), ("fly", "wait:1.6", "milo", 1250, 640, 1.0)],
      words=[("w:small,", "CURL UP SMALL!", .26, .14, .6, "sun"), ("wait:0.4", "YOUR TURN!", .26, .28, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the big rock: not wide enough
    S("rocks", WIDE, "Next, Tumble tiptoes behind a big rock. Tiptoe, tiptoe. He is very quiet.", trans="iris", beat="obstacle2", tag="behind the big rock",
      cam2=(980, 560, 1800), actors=[TU(120, 960), MI(300, 430)], props=[ROCK()],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 440, 4.0), ("fly", "w:quiet.", "milo", 360, 400, 1.6)],
      words=[("w:big", "A BIG ROCK", .5, .14, .6, "pill"), ("w:quiet.", "VERY QUIET!", .72, .3, .55, "sun")]),
    S("rocks", (640, 760, 1000), "But look! Tumble's bottom, and his little tail, peek out. Wiggle, wiggle!", beat="obstacle2", tag="his bottom and tail peek out",
      cam2=(660, 770, 940), actors=[TU(560, 960)], props=[ROCK()], hide=["milo"],
      fx=[WAG("w:tail,", 3), WAG("w:Wiggle,", 9), ("to", "w:Wiggle,", "#{p}tumble", {"x": "-=14", "duration": .2, "yoyo": True, "repeat": 7}, "Tumble's bottom wiggles")],
      words=[("w:bottom,", "PEEK!", .2, .2, .8, "sun"), ("w:Wiggle,", "WIGGLE, WIGGLE!", .5, .14, .6, "pill")]),
    S("rocks", MB("rocks", stage=[MI(300, 700)]), "Found you, Tumble! The rock is not wide enough!", who="milo", beat="obstacle2", tag="Milo: found you",
      actors=[MI(300, 700)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Found", "milo"), ("hop", "w:enough!", "milo")],
      words=[("w:Found", "FOUND YOU!", .76, .2, .7, "sun")]),
    S("rocks", (700, 680, 1400), "Can you wiggle, like Tumble's little tail? Wiggle, wiggle, wiggle!", q=True, beat="obstacle2", tag="copy me: wiggle", pause=3.0,
      cam2=(700, 690, 1640), actors=[TU(420, 960), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "happy"), WAG("w:wiggle,", 19), ("to", "w:wiggle,", "#{p}tumble", {"x": "-=14", "duration": .2, "yoyo": True, "repeat": 15}, ""),
          ("fly", "w:Wiggle,", "milo", 1200, 520, 1.4), ("hop", "wait:0.6", "milo"), ("fly", "wait:1.6", "milo", 1100, 600, 1.0)],
      words=[("w:wiggle,", "WIGGLE!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .66, "pill")]),
    S("rocks", (700, 700, 1300), "What peeks out from behind the rock? Tumble's tail, or a bird?", q=True, beat="obstacle2", tag="question: tail or bird", pause=3.2,
      cam2=(700, 710, 1540), actors=[TU(560, 960)], props=[ROCK()], hide=["milo"],
      fx=[WAG(0.3, 5), ("signs", "w:tail,", ["TAIL", "BIRD"], 0, "wait:1.8"), WAG("wait:1.0", 5)]),
    # ------------------------------------------------------------ OBSTACLE 3: the little tree: too thin and too short
    S("acacia", WIDE, "Then Tumble finds a little tree. He stands very still, behind it.", trans="iris", beat="obstacle3", tag="behind the little tree",
      cam2=(960, 560, 1800), actors=[TU(120), MI(1500, 560)], props=[TREE()],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 400, 3.0), ("trunk", "w:still,", "tumble", -40)],
      words=[("w:little", "A LITTLE TREE", .34, .14, .6, "pill"), ("w:still,", "VERY STILL!", .42, .3, .55, "sun")]),
    S("acacia", (640, 680, 1100), "But the little tree is thin, and short. Tumble is too tall! Milo can see him.", beat="obstacle3", tag="the tree is thin and short",
      cam2=(640, 690, 1040), actors=[TU(520)], props=[TREE()], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(-40), ("face", "w:tall!", "tumble", "wow"), FLAP("w:see", 5)],
      words=[("w:thin,", "TOO THIN!", .2, .16, .62, "pill"), ("w:tall!", "TOO TALL!", .2, .32, .7, "sun")]),
    S("acacia", MB("acacia", stage=[MI(1100, 700)]), "I see you again, Tumble! You are easy to find!", who="milo", beat="obstacle3", tag="Milo: I see you again",
      actors=[MI(1100, 700)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:see", "milo"), ("hop", "w:find!", "milo")],
      words=[("w:again,", "I SEE YOU!", .76, .2, .7, "sun")]),
    S("acacia", (760, 660, 1400), "Who is taller? Tumble, or the little tree?", q=True, beat="obstacle3", tag="question: Tumble or the tree", pause=3.2,
      cam2=(760, 670, 1640), actors=[TU(520), MI(1150, 520)], props=[TREE()],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Tumble,", ["TUMBLE", "TREE"], 0, "wait:1.8"), ("fly", "w:Tumble,", "milo", 1250, 660, 1.6)]),
    S("acacia", (760, 660, 1400), "Can you stand very still, like a tree? Arms up high, and freeze!", q=True, beat="obstacle3", tag="copy me: stand still like a tree", pause=3.0,
      cam2=(760, 670, 1640), actors=[TU(460), MI(1150, 640)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Arms", "tumble", -100, .6), ("to", "w:Arms", "#{p}milo-wl,#{p}milo-wr", {"y": -40, "duration": .4}, "Milo's wings up"),
          ("fly", "w:freeze!", "milo", 1250, 560, 1.4), ("hop", "wait:1.4", "tumble")],
      words=[("w:still,", "FREEZE!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: Tumble a little sad (gentle: nobody cries, Milo stays)
    S("savanna", (760, 660, 1400), "Tumble sits down. The bush, the rock, the little tree. He is too big, to hide. Tumble feels a little sad.", trans="iris", beat="low", tag="Tumble sits, a little sad",
      cam2=(770, 670, 1320), actors=[TU(560), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "sad"), ("to", 0.3, "#{p}tumble", {"y": "+=14", "duration": .8}, "Tumble sits down"), ("lookat", "w:bush,", "tumble", -8), ("lookat", "w:tree.", "tumble", 6),
          ("lookat", "w:sad.", "tumble", 10), ("fly", "w:big,", "milo", 1040, 720, 1.4)],
      words=[("w:sad.", "A LITTLE SAD", .5, .14, .66, "pill")]),
    S("savanna", TH("savanna", w=1040, dy=120, stage=[TU(560, 944)]), "I'm so big. Maybe big elephants can't play hide-and-seek.", who="tumble", beat="low", tag="Tumble: maybe big elephants can't",
      actors=[TU(560, 944)], hide=["milo"], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:big.", "tumble"), ("lookat", "w:Maybe", "tumble", 10)],
      words=[("w:big.", "SO BIG", .76, .2, .7, "pill")]),
    S("savanna", (760, 640, 1300), "It's okay, Tumble. I am right here with you. Big is wonderful! Let's think, together.", who="milo", beat="low", tag="Milo: big is wonderful",
      cam2=(760, 650, 1240), actors=[TU(560, 944), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1080, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:wonderful!", "tumble", "happy"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .72, .14, .66, "sun"), ("w:wonderful!", "BIG IS WONDERFUL!", .5, .3, .55, "pill")]),
    S("savanna", (760, 680, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(760, 690, 1540), actors=[TU(560, 944), MI(1180, 830)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("hop", "wait:1.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: the big water hole, his trunk like a snorkel
    S("savanna", WIDE, "Tumble looks across the savanna, and sees the water hole. It is big, and deep in the middle.", beat="solution", tag="Tumble sees the water hole",
      cam2=(960, 560, 1800), actors=[TU(560, 944), MI(1040, 720)], fx=[("face", 0.02, "tumble", "sad"), ("lookat", "w:looks", "tumble", -6), ("face", "w:big,", "tumble", "wow"), ("hop", "w:deep", "milo")],
      words=[("w:water", "THE WATER HOLE", .74, .16, .6, "pill"), ("w:big,", "BIG!", .74, .3, .8, "sun")]),
    S("savanna", TH("savanna", w=960, stage=[TU(560, 944)]), "I know! I can hide in the water! My trunk can be my snorkel!", who="tumble", beat="solution", tag="Tumble's idea: hide in the water",
      actors=[TU(560, 944)], hide=["milo"], props=[prop("bulb", A13.think_bulb, 820, 560, .55, True)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:hide", "tumble", "happy"), ("trunk", "w:trunk", "tumble", -100), ("hop", "w:snorkel!", "tumble")],
      words=[("w:water!", "IN THE WATER!", .8, .48, .56, "sun"), ("w:snorkel!", "A SNORKEL!", .8, .62, .62, "pill")]),
    S("paper_blue", (960, 520, 1560), "Elephants are good swimmers. An elephant can use its trunk like a snorkel, to breathe in the water!", beat="fact", tag="fact: the trunk like a snorkel",
      cam2=(960, 530, 1480), props=[prop("sb", A.snorkelboard, 960, 520, .9)],
      fx=[("fromto", "w:breathe", "#{p}sb-air", {"y": 20, "opacity": 0}, {"y": -30, "opacity": 1, "duration": .8, "repeat": 3}, "air bubbles at the trunk tip")],
      words=[("w:swimmers.", "GOOD SWIMMERS", .26, .16, .55, "pill"), ("w:snorkel,", "SNORKEL!", .74, .16, .7, "sun")]),
    S("paper_blue", (960, 600, 1560), "What can an elephant use, like a snorkel? Its trunk, or its tail?", q=True, beat="fact", tag="question: trunk or tail", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("sb", A.snorkelboard, 960, 640, .75)], fx=[("signs", "w:trunk,", ["TRUNK", "TAIL"], 0, "wait:1.8")]),
    S("waterhole", MB("waterhole", w=1100, dy=-20, stage=[MI(300, 700)]), "Milo covers his eyes, and counts to five. One, two, three, four, five!", who="milo", trans="iris", beat="solution", tag="Milo counts to five",
      actors=[MI(300, 700)], fx=[("face", 0.02, "milo", "happy"), EYES("w:covers", 9), ("hop", "w:five!:2", "milo")],
      words=[("w:One,", "1", .14, .14, .7, "sun"), ("w:two,", "2", .26, .12, .7, "sun"), ("w:three,", "3", .74, .12, .7, "sun"), ("w:four,", "4", .86, .14, .7, "sun"), ("w:five!:2", "5", .86, .34, .8, "pill")]),
    S("waterhole", (1000, 600, 1700), "Tumble walks into the water hole. Slowly, slowly, deeper and deeper, until only the tip of his trunk peeks out!", beat="solution", tag="Tumble hides in the water",
      cam2=(1040, 610, 1600), actors=[TU(360, 925)], props=[POOL(), TIP(True)],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(-100), ("walk", 0.3, "tumble", 620, 3.6), ("to", "w:deeper", "#{p}tumble", {"y": "+=480", "duration": 2.2, "ease": "sine.inOut"}, "Tumble goes down into the water"),
          ("to", "w:tip", "#{p}tumble", {"opacity": 0, "duration": .5}, "Tumble is all under the water"), ("show", "w:tip", "tip"), RIPPLE("w:tip", 5)],
      words=[("w:Slowly,", "SLOWLY...", .3, .14, .62, "pill"), ("w:tip", "PEEK!", .7, .3, .8, "sun")]),
    S("waterhole", MB("waterhole", stage=[MI(300, 700)]), "Ready or not, here I come! Where is Tumble?", who="milo", beat="solution", tag="Milo: where is Tumble?",
      actors=[MI(300, 700)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Ready", "milo"), ("lookat", "w:Where", "milo", -10)],
      words=[("w:Where", "WHERE IS TUMBLE?", .78, .14, .48, "sun")]),
    S("bushland", WIDE, "Is he behind the bush? No! Behind the rock? No! Behind the little tree? No!", beat="solution", tag="Milo looks everywhere",
      cam2=(960, 560, 1800), actors=[MI(300, 460)], hide=["tumble"], props=[BUSH(900)],
      fx=[("face", 0.02, "milo", "wow"), ("fly", "w:bush?", "milo", 860, 520, 1.6), ("fly", "w:rock?", "milo", 1300, 420, 1.6), ("fly", "w:tree?", "milo", 1500, 660, 1.6)],
      words=[("w:No!", "NO!", .3, .14, .8, "pill"), ("w:No!:2", "NO!", .5, .14, .8, "pill"), ("w:No!:3", "NO!", .7, .14, .8, "pill")]),
    S("waterhole", (1150, 760, 900), "Look, friends! What is that, in the water? Can you see it?", beat="solution", tag="what is that in the water?",
      cam2=(1150, 770, 840), hide=["tumble", "milo"], props=[POOL(), TIP()],
      fx=[RIPPLE(0.1, 9), ("to", "w:that,", "#{p}tip", {"y": -12, "duration": .3, "yoyo": True, "repeat": 3}, "the trunk tip bobs")],
      words=[("w:that,", "WHAT IS THAT?", .5, .16, .62, "sun")]),
    S("waterhole", (1000, 640, 1500), "Where is Tumble hiding? In the water, or behind the bush?", q=True, beat="solution", tag="question: water or bush", pause=3.2,
      cam2=(1020, 650, 1740), actors=[MI(560, 760)], hide=["tumble"], props=[POOL(), TIP()],
      fx=[RIPPLE(0.1, 11), ("signs", "w:water,", ["WATER", "BUSH"], 0, "wait:1.8"), ("fly", "w:water,", "milo", 700, 700, 1.6), ("lookat", "wait:1.0", "milo", 10)]),
    S("waterhole", (1050, 600, 1700), "Then... whoosh! Up comes a big fountain of water! There is Tumble!", beat="solution", tag="the fountain: there is Tumble",
      cam2=(1050, 600, 1640), actors=[TW(1000), MI(520, 760)], props=[POOL(), FOUNT(1000), TIP()],
      fx=[TRUNK0(-100), ("fromto", 0.02, "#{p}tumble", {"y": 420}, {"y": 420, "duration": .1}, ""), ("face", 0.02, "tumble", "happy"),
          ("to", "w:whoosh!", "#{p}tumble", {"y": 0, "duration": .6, "ease": "back.out"}, "Tumble pops up"), ("hide", "w:whoosh!", "tip"), ("show", "w:fountain", "ft"),
          ("face", "w:whoosh!", "milo", "wow"), ("hop", "w:There", "milo")],
      words=[("w:whoosh!", "WHOOSH!", .3, .16, .8, "sun"), ("w:There", "THERE IS TUMBLE!", .3, .3, .55, "pill")]),
    S("waterhole", MB("waterhole", stage=[MI(500, 700)]), "Tumble! You are the best hider! Only an elephant can hide like that, with a trunk!", who="milo", beat="solution", tag="Milo: the best hider",
      actors=[MI(500, 700)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:best", "milo"), ("hop", "w:trunk!", "milo")],
      words=[("w:best", "THE BEST HIDER!", .78, .2, .55, "sun")]),
    S("paper_pink", (960, 520, 1560), "Elephants love water! They suck water into their trunks, and spray it all over themselves!", beat="fact", tag="fact: elephants spray water",
      cam2=(960, 530, 1480), actors=[TU(700, 900, .7)], props=[SQ("sq", 700 + 653 * .7, 900 - 636 * .7, -440, 120, 200), SHW("sh", 640, 400, .9)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:suck", "tumble", 20, .5), ("trunk", "w:spray", "tumble", -100, .4), ("show", "w:spray", "sq"), ("show", "w:themselves!", "sh"), FLAP("w:all", 7)],
      words=[("w:suck", "SUCK UP!", .76, .16, .8, "pill"), ("w:spray", "SPRAY!", .76, .34, .9, "sun")]),
    S("paper_pink", (960, 560, 1560), "What does an elephant spray water with? Its trunk, or its ears?", q=True, beat="fact", tag="question: trunk or ears", pause=3.2,
      cam2=(960, 570, 1500), actors=[TU(800, 960, .56)], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:trunk,", ["TRUNK", "EARS"], 0, "wait:1.8"), FLAP("wait:1.0", 5)]),
    S("waterhole", (1000, 600, 1500), "Can you spray water, like Tumble? Lift your arm, like a trunk, and... whoosh!", q=True, beat="solution", tag="copy me: spray like a trunk", pause=3.0,
      cam2=(1000, 610, 1740), actors=[TW(1000), MI(520, 760)], props=[POOL(), FOUNT(1000)],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(-100), ("show", "w:whoosh!", "ft"), ("fly", "w:Lift", "milo", 620, 700, 1.4), ("hop", "wait:0.8", "milo"), ("fly", "wait:1.6", "milo", 520, 760, 1.0)],
      words=[("w:spray", "WHOOSH!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    S("waterhole", TH("waterhole", w=960, stage=[TW(1000)]), "Big is good! I just needed a big hiding place, for a big elephant!", who="tumble", beat="solution", tag="Tumble: a big hiding place",
      actors=[TW(1000)], hide=["milo"], props=[POOL()], fx=[("face", 0.02, "tumble", "happy"), FLAP("w:good!", 5), ("trunk", "w:big:2", "tumble", -60), ("trunk", "w:elephant!", "tumble", 0)],
      words=[("w:good!", "BIG IS GOOD!", .78, .2, .62, "sun"), ("w:hiding", "A BIG HIDING PLACE!", .76, .36, .48, "pill")]),
    # ------------------------------------------------------------ the song moment: Tumble SAYS the rhyme, then the tune on instruments
    S("waterhole", TH("waterhole", w=1000, stage=[TW(1000)]), RHYME, who="tumble", beat="solution", tag="the hiding rhyme",
      actors=[TW(1000)], hide=["milo"], props=[POOL()], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:bush,", "tumble"), ("nod", "w:rock,", "tumble"), ("trunk", "w:water", "tumble", -60), ("trunk", "w:me!", "tumble", 0)],
      words=[("w:bush,", "TOO BIG!", .78, .16, .56, "pill"), ("w:rock,", "TOO WIDE!", .78, .3, .56, "pill"), ("w:tree.", "TOO TALL!", .78, .44, .56, "pill"), ("w:me!", "BIG LIKE ME!", .5, .14, .6, "sun")]),
    S("waterhole", (1000, 600, 1800), who="", sing=SING_PLAY, beat="song", tag="song: big like me", cam2=(1040, 620, 1500),
      actors=[TW(1000), MI(500, 760)], props=[POOL(), FOUNT(1000, False)],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "milo", "happy"), FLAP(TB(1), 5), ("hop", TB(2), "milo"),
          ("fly", TB(4), "milo", 420, 640, 2.0), ("fly", TB(8), "milo", 560, 700, 2.0), FLAP(TB(9), 5), ("fly", TB(12), "milo", 500, 760, 1.6),
          ("word", TB(0), "WHOOSH!", {"x": 600, "y": 300, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "BIG LIKE ME!", .48, .22, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: Milo's turn to hide; they play all afternoon
    S("bushland", WIDE, "Now it is Milo's turn to hide! Tumble closes his eyes, and counts.", trans="iris", beat="ending", tag="Milo's turn to hide",
      cam2=(960, 560, 1800), actors=[TU(420), MI(1000, 460)], props=[BUSH(1500)],
      fx=[("face", 0.02, "tumble", "happy"), ("sleep", "w:closes", "tumble"), FLAP("w:counts.", 5), ("fly", "w:hide!", "milo", 1500, 820, 2.4)],
      words=[("w:Milo's", "MILO'S TURN!", .4, .16, .62, "sun")]),
    S("bushland", (1000, 600, 1600), "They play hide-and-seek all afternoon, big friend and little friend, together.", beat="ending", tag="all afternoon together",
      cam2=(1000, 610, 1500), actors=[TU(640), MI(1300, 520)], props=[BUSH(1500)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 300, 2.4), ("fly", "w:big", "milo", 1380, 500, 1.6), ("hop", "w:together.", "tumble")],
      words=[("w:big", "BIG FRIEND", .3, .16, .6, "sun"), ("w:little", "LITTLE FRIEND", .36, .3, .6, "pill")]),
    S("bushland", MB("bushland", stage=[MI(1400, 700)]), "Tumble, you found your own hiding place. That was your own idea!", who="milo", beat="ending", tag="Milo: your own idea",
      actors=[MI(1400, 700)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:own", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .24, .2, .7, "sun")]),
    S("paper", (960, 600, 1560), "Do you remember? Which animal is the biggest on land? The elephant, or the mouse?", q=True, beat="ending", tag="question: elephant or mouse", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("bb", A.bigboard, 960, 940, .75)], fx=[("signs", "w:elephant,", ["ELEPHANT", "MOUSE"], 0, "wait:1.8")]),
    S("paper_blue", (960, 600, 1560), "And what can an elephant use, like a snorkel? Its trunk, or its feet?", q=True, beat="ending", tag="question: trunk or feet", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("sb", A.snorkelboard, 960, 640, .75)], fx=[("signs", "w:trunk,", ["TRUNK", "FEET"], 0, "wait:1.8")]),
    S("waterhole", (1000, 600, 1800), RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(1020, 610, 1700),
      actors=[TW(1000), MI(1620, 760)], props=[POOL()],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(0), ("hop", "w:bush,", "milo"), FLAP("w:rock,", 5), ("fly", "w:tree.", "milo", 1560, 700, 1.6), ("trunk", "w:me!", "tumble", -60)],
      words=[("w:bush,", "TOO BIG!", .22, .14, .5, "pill"), ("w:rock,", "TOO WIDE!", .22, .24, .5, "pill"), ("w:tree.", "TOO TALL!", .22, .34, .5, "pill"), ("w:me!", "BIG LIKE ME!", .6, .14, .6, "sun")]),
    S("waterhole", (1060, 620, 1600), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1060, 630, 1700),
      actors=[TW(1000), MI(1660, 870)], props=[POOL(), FOUNT(1000)],
      fx=[TRUNK0(-100), ("face", 0.02, "tumble", "happy"), ("show", 0.5, "ft"), ("hop", 1.0, "milo"), FLAP(1.6, 5)],
      words=[(TB(3), "HOORAY!", .3, .16, .9, "sun")]),
    S("zoo_eve", (900, 640, 1500), "What a fun game on the savanna! See you on the next adventure, friends!", trans="iris", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1440), fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:fun", "milo"), ("trunk", "w:See", "tumble", -60)],
      words=[("w:fun", "A FUN GAME!", .3, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], hide=["tumble"], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: only a trunk tip sticking out of the blue water hole, Milo searching; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep28": {"place": "waterhole", "cam": (1050, 680, 1300),
                "actors": [("milo", 640, 600, .7, False, "")],
                "props": [(A.pool, 1050, 900, 1.25), (lambda p: A.tip(p), 1160, 910, 2.1)],
                "words": [("WHERE?", 1230, 230, 170, "sun", -5)]},
}
