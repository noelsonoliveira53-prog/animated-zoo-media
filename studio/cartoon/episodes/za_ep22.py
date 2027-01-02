"""za_ep22 - Milo's Zoo Adventures: "Can Mango Build a Bed in the Trees?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week, adventure 4: Mango the spider monkey.
The sun goes down and sleepy Mango wants a cosy bed high in the trees. A long thin branch is too bendy (boing, boing), a thick branch is too
bumpy (she wiggles, not comfy), and the very top of the tree is too windy (she holds on with her tail). Low moment: back on the ground in the
evening, Mango feels a little sad, "maybe there is no bed for me" (never crying; Milo and Tumble stay with her). Then she has her own idea: her
family sleeps in a tall tree, on a wide branch shaped like a Y. Tumble picks three soft leaves with his trunk, Milo carries them up, Mango finds
the Y-shaped branch and makes it cosy. She says the rhyme, the tune is played on instruments, she snuggles in under the moon. Good night.
Nobody is hurt, lost, crying or trapped; nobody is in danger: the bendy branch only bounces, the wind is a breeze that tickles, Mango holds on
with her tail the whole time. The copy-me moves are on the spot (bounce, wiggle, squeeze your hands, a pillow with your hands).

FACTS, read at the source on Nov 30 2026, about 9:15 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [HZ]  Honolulu Zoo, Black-handed spider monkey (honoluluzoo.org/services/black-handed-spider-monkey/)
   "Spider monkeys are diurnal and at night use sleeping trees which are usually tall enough so that the crown is free" (the sentence goes on
   "from the canopy beneath it having a broad open crown that has horizontally forked branches for prolonged resting postures.")
   "Sleeping high in a tree above the canopy also affords security from predators." (predators NOT said: not for ages 2-6)
   "This arboreal monkey has a prehensile tail that is muscular and tactile and is used as an extra hand."
   "When the animal is on the lookout, it stands or walks on two feet, using the tail to hold on to a support."
 [NG]  National Geographic, Spider monkeys (nationalgeographic.com/animals/mammals/facts/spider-monkeys)
   "It is generally longer than the animal's body and acts as a fifth limb" (of the tail); "It can support a spider monkey's full body weight
   and allows them to hang onto branches"
 [NGK] National Geographic Kids, Spider monkey (kids.nationalgeographic.com/animals/mammals/spider-monkey/)
   "They spend most of the daylight hours climbing and swinging through the high canopy of trees."
   "...has a prehensile tail, which means it can grasp and can be used like a fifth limb" (the sentence goes on "to grab trees.")
 [LAZ] Los Angeles Zoo, Geoffroy's spider monkey (lazoo.org/explore-your-zoo/our-animals/mammals/geoffroys-spider-monkey/)
   "They also have prehensile tails that can be used as a fifth limb for climbing and manipulating objects."
 Said as facts in the film (three fact boards, questions, recap): spider monkeys are awake in the daytime and sleep at night high up in tall
 trees [HZ, NGK]; a spider monkey's tail can hold on like an extra hand [HZ, NG, NGK, LAZ]; their sleeping trees have wide branches that split
 in two (forked), good for a long rest [HZ: "horizontally forked branches for prolonged resting postures"].
 NOT said as facts: that spider monkeys build nests or beds (no page read says so: the leaf pillow, the three leaves Tumble picks and "building"
 the bed are this story's; Milo never says monkeys do it), predators, group sleeping (no page read says they sleep together), how long a tail is.
 The bendy, bumpy and windy branches are story places.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep09                # zoo_night
import art_za_ep13 as A13         # think_bulb
import art_za_ep22 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep22", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Can Mango Build a Bed in the Trees?", "thumb_text": "NIGHT NIGHT!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Mango build a bed in the trees? The sun is going down in the jungle, and Mango the spider monkey is sleepy. But one branch is too "
                      "bendy, one is too bumpy, and the top of the tree is too windy... Then Mango has her very own idea, and her friends Tumble and Milo "
                      "help her make it cosy. A gentle bedtime adventure for ages 2-6 about not giving up, with questions to answer, moves to copy, "
                      "leaves to count and a little tune.\n"
                      "Kids see that spider monkeys are awake in the daytime and sleep at night high up in tall trees, that a spider monkey's tail can "
                      "hold on like an extra hand, and that their sleeping trees have wide branches that split in two, good for a long rest.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nHonolulu Zoo (black-handed spider monkey); National Geographic (spider monkeys); "
                      "National Geographic Kids (spider monkey); Los Angeles Zoo (Geoffroy's spider monkey)."),
      "tags": ["spider monkey", "monkey for kids", "bedtime story for kids", "jungle animals for kids", "rainforest for kids", "baby elephant",
               "animal stories for kids", "kids adventure cartoon", "good night story", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

MA = lambda x, y, s=.56, f=False: ("mango", "monkey", x, y, s, f)
MH = lambda x, y, s=.62, f=False: ("mango", "monkey_hang", x, y, s, f)
TU = lambda x, y, s=.6, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
TWX, TWY = 1700, 644          # the bendy twig grows out of the trunk at x 1700; its top line is at y 644 where Mango stands
STAGES = {
    "jungle_eve": [TU(380, 930), MA(1000, 934), MI(690, 520)],
    "jungle_dusk": [TU(380, 930), MA(1000, 934), MI(690, 520)],
    "twig_eve": [MA(1150, TWY, .62), MI(560, 330)],
    "bumpy_eve": [MA(920, 418, .62), MI(1460, 260)],
    "windy_eve": [MH(800, 446), MI(1400, 260)],
    "sleeptree": [MA(960, 578, .6), MI(1270, 330)],
    "zoo_night": [MA(900, 940), TU(360, 940), MI(1400, 520)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MC = lambda place, w=760, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)          # Mango's face
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)        # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

TP = "392 -430"
BEND = lambda at, n=5: ("to", at, "#{p}tw", {"rotation": -4, "svgOrigin": "0 0", "duration": .32, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the twig bends")
BOUNCE = lambda at, n=5: ("to", at, "#{p}mango_w", {"y": "+=44", "duration": .32, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango bounces")
WIGGLE = lambda at, n=5: ("to", at, "#{p}mango", {"rotation": 9, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango wiggles")
SWING = lambda at, n=7: ("to", at, "#{p}mango-swing", {"rotation": 12, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango swings in the wind")
TAIL = lambda at, n=5: ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
CLIMB = lambda at, dy, d: ("to", at, "#{p}mango_w", {"y": f"-={dy}", "duration": d, "ease": "sine.inOut"}, "Mango climbs")
BLOW = lambda at, name, dx=260, d=2.4: ("fromto", at, "#{p}%s_w" % name, {"x": 0, "opacity": 0}, {"x": dx, "opacity": 1, "duration": d, "ease": "sine.out"}, "the wind blows")
SHUT = lambda at: [("to", at, "#{p}mango-eyeL-lid", {"opacity": 1, "duration": .3}, ""), ("to", at, "#{p}mango-eyeR-lid", {"opacity": 1, "duration": .3}, "Mango closes her eyes")]
TW = lambda hidden=False: prop("tw", A.twig, TWX, TWY - 2, 1.0, hidden)
WD = lambda name, x, y, s=1.0: prop(name, A.wind, x, y, s, True)
LEAF = lambda name, x, y, s=1.0, hidden=True: prop(name, A.bigleaf, x, y, s, hidden)
BED = lambda hidden=True, s=.62: prop("bed", A.leafbed, 960, 610, s, hidden)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 G4:1 E4:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # not too bendy, not too bumpy (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # my cosy bed is just right (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 B4:1 G4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Not too bendy, not too bumpy, and the wind is soft and light. My cosy bed is just right. Good night!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: sleepy Mango, the sun going down, a bed up high?
    S("jungle_eve", (1000, 780, 1000), "Can Mango build a bed, high in the trees? The sun is going down!", beat="hook", tag="hook: sleepy Mango at sunset",
      cam2=(1000, 770, 940), hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "sleepy"), ("arm", "w:bed,", "mango", "l", 105), ("arm", "w:bed,", "mango", "r", -105),
                                                          ("arm", "w:sun", "mango", "l", 0), ("arm", "w:sun", "mango", "r", 0), ("hop", "w:high", "mango")],
      words=[("w:bed,", "A BED?", .26, .22, .8, "sun"), ("w:high", "UP HIGH?", .76, .3, .7, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Mango wants a cosy bed high in the trees
    S("jungle_eve", WIDE, "Hello, I'm Milo! The sun is going down in the green jungle. Hello, Mango! Hello, Tumble!", trans="iris", beat="goal", tag="sunset in the jungle",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Mango!", "mango"), ("trunk", "w:Tumble!", "tumble", -60)],
      words=[("w:sun", "SUNSET!", .62, .17, .66, "sun"), ("w:Mango!", "MANGO", .52, .56, .5, "pill")]),
    S("jungle_eve", MC("jungle_eve", 800), "Hi, Milo! Yawn... I'm so sleepy. I want a cosy bed, high up in the trees!", who="mango", beat="goal", tag="Mango: a cosy bed up high",
      hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "sleepy"), ("arm", "w:Yawn...", "mango", "l", 105), ("arm", "w:Yawn...", "mango", "r", -105),
                                   ("arm", "w:sleepy.", "mango", "l", 0), ("arm", "w:sleepy.", "mango", "r", 0), ("face", "w:cosy", "mango", "happy"), ("arm", "w:high", "mango", "r", -105)],
      words=[("w:sleepy.", "SO SLEEPY!", .76, .2, .8, "pill"), ("w:high", "UP HIGH!", .24, .3, .8, "sun")]),
    S("paper", (960, 540, 1560), "Spider monkeys are awake in the daytime. At night, they sleep, high up in tall trees!", beat="fact", tag="fact: awake in the day, asleep at night up high",
      cam2=(960, 550, 1480), props=[prop("sm", A.sunmoon, 960, 450, .78)], actors=[MA(1520, 940, .5)],
      fx=[("face", "w:night,", "mango", "sleepy"), ("hop", "w:awake", "mango")],
      words=[("w:awake", "DAY: AWAKE!", .33, .72, .55, "sun"), ("w:sleep,", "NIGHT: SLEEP!", .62, .72, .55, "pill")]),
    S("paper", (960, 560, 1560), "When does a spider monkey sleep? In the day, or at night?", q=True, beat="fact", tag="question: day or night", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("sm", A.sunmoon, 960, 640, .62)], fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8")]),
    S("jungle_eve", TH("jungle_eve"), "I can't climb trees, Mango. But I can help you look!", who="tumble", beat="goal", tag="Tumble: I can help",
      hide=["milo", "mango"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:help", "tumble", -70), ("nod", "w:look!", "tumble")],
      words=[("w:help", "I CAN HELP!", .74, .22, .7, "sun")]),
    S("jungle_eve", (700, 560, 1700), "So Mango climbs up, up, up the tall tree. And Milo flies up with her!", beat="goal", tag="Mango climbs the tree",
      cam2=(700, 520, 1700), actors=[MA(330, 934, .52), MI(560, 700)], fx=[CLIMB("w:climbs", 520, 3.4), ("fly", "w:Milo", "milo", 560, 420, 1.6), TAIL("w:up,", 5)],
      words=[("w:up,", "UP, UP, UP!", .7, .2, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1: a long thin branch, too bendy
    S("twig_eve", WIDE, "Here is a long, thin branch. It looks nice and leafy. Mango steps on it, and...", trans="iris", beat="obstacle1", tag="the long thin branch",
      cam2=(980, 560, 1800), actors=[MA(1560, TWY, .62), MI(500, 420)], props=[TW()], fx=[("walk", "w:steps", "mango", -410, 1.6), ("hop", "w:leafy.", "milo")],
      words=[("w:thin", "THIN BRANCH", .3, .75, .6, "pill")]),
    S("twig_eve", (1150, 520, 1100), "Boing! Boing! The branch bends, up and down!", beat="obstacle1", tag="boing: the branch bends",
      cam2=(1150, 540, 1200), hide=["milo"], props=[TW()], fx=[("face", 0.02, "mango", "wow"), BEND("w:Boing!", 9), BOUNCE("w:Boing!", 9)],
      words=[("w:Boing!", "BOING!", .3, .22, 1.0, "sun"), ("w:bends,", "BENDY!", .72, .24, .8, "pill")]),
    S("twig_eve", (1050, 560, 1400), "Can you bounce, like Mango on the bendy branch? Boing, boing, boing!", q=True, beat="obstacle1", tag="copy me: bounce", pause=3.0,
      cam2=(1060, 570, 1320), actors=[MA(1150, TWY, .62), MI(640, 520)], props=[TW()],
      fx=[("face", 0.02, "mango", "happy"), BEND("w:Boing,", 15), BOUNCE("w:Boing,", 15), ("hop", "wait:0.6", "milo")],
      words=[("w:Boing,", "BOING, BOING!", .84, .18, .55, "sun"), ("wait:0.4", "YOUR TURN!", .84, .34, .55, "pill")]),
    S("twig_eve", MC("twig_eve", 760), "Whoa! This branch is too bendy. I can't sleep here!", who="mango", beat="obstacle1", tag="Mango: too bendy",
      hide=["milo"], props=[TW()], fx=[("face", 0.02, "mango", "wow"), BEND(0.2, 3), BOUNCE(0.2, 3), ("face", "w:bendy.", "mango", "sad")],
      words=[("w:bendy.", "TOO BENDY!", .76, .24, .8, "pill")]),
    S("twig_eve", (1150, 420, 1500), "Is a bendy branch a good bed? Yes, or no?", q=True, beat="obstacle1", tag="question: bendy bed", pause=3.2,
      cam2=(1150, 430, 1440), actors=[MA(1150, TWY, .62)], props=[TW()], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: a thick branch, strong but too bumpy
    S("bumpy_eve", WIDE, "Next, Mango finds a thick branch. It is strong. But it has lots of bumps!", trans="iris", beat="obstacle2", tag="the bumpy branch",
      cam2=(980, 400, 1800), actors=[MA(1400, 418, .62), MI(1460, 220)], fx=[("walk", 0.3, "mango", -480, 2.6), ("hop", "w:bumps!", "milo")],
      words=[("w:bumps!", "BUMPS!", .62, .62, .8, "sun")]),
    S("bumpy_eve", (920, 300, 1000), "Mango sits down. Bump! She wiggles this way. Bump! She wiggles that way. Not comfy!", beat="obstacle2", tag="Mango wiggles: not comfy",
      cam2=(920, 310, 1100), hide=["milo"], fx=[("face", 0.02, "mango", "happy"), WIGGLE("w:wiggles", 3), ("face", "w:Bump!", "mango", "wow"), ("face", "w:Not", "mango", "sad")],
      words=[("w:Bump!", "BUMP!", .22, .3, .9, "sun"), ("w:comfy!", "NOT COMFY!", .76, .3, .7, "pill")]),
    S("bumpy_eve", (920, 300, 1300), "Can you wiggle, like Mango? Wiggle, wiggle, wiggle!", q=True, beat="obstacle2", tag="copy me: wiggle", pause=3.0,
      cam2=(920, 310, 1220), actors=[MA(920, 418, .62), MI(1300, 300)], fx=[("face", 0.02, "mango", "happy"), WIGGLE("w:Wiggle,", 13), ("hop", "wait:0.6", "milo")],
      words=[("w:Wiggle,", "WIGGLE!", .24, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .24, .36, .7, "pill")]),
    S("bumpy_eve", MC("bumpy_eve", 760), "Bumpy, bumpy! This branch is too bumpy for me.", who="mango", beat="obstacle2", tag="Mango: too bumpy",
      hide=["milo"], fx=[("face", 0.02, "mango", "sad"), WIGGLE(0.2, 3)],
      words=[("w:bumpy", "TOO BUMPY!", .79, .2, .66, "pill")]),
    S("bumpy_eve", (920, 200, 1400), "Which branch is comfy for sleeping? A bumpy one, or a smooth one?", q=True, beat="obstacle2", tag="question: bumpy or smooth", pause=3.2,
      cam2=(920, 210, 1340), actors=[MA(920, 418, .62)], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:bumpy", ["BUMPY", "SMOOTH"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: the very top of the tree, too windy (she holds on with her tail)
    S("windy_eve", WIDE, "So Mango climbs to the very top of the tree. Whoosh! The wind blows, and the leaves wiggle.", trans="iris", beat="obstacle3", tag="the windy treetop",
      cam2=(980, 520, 1800), props=[WD("wd1", 700, 160), WD("wd2", 1300, 560, .8)], fx=[SWING("w:Whoosh!", 9), BLOW("w:Whoosh!", "wd1"), BLOW("w:blows,", "wd2", 200)],
      words=[("w:Whoosh!", "WHOOSH!", .42, .18, .8, "sun")]),
    S("windy_eve", (800, 640, 1100), "Mango holds on tight, with her long tail. Swish, swish!", beat="obstacle3", tag="Mango holds on with her tail",
      cam2=(800, 650, 1200), hide=["milo"], props=[WD("wd1", 1000, 600, .8)], fx=[("face", 0.02, "mango", "wow"), SWING(0.2, 11), BLOW("w:holds", "wd1", 220), ("face", "w:Swish,", "mango", "happy")],
      words=[("w:tail.", "HOLD ON!", .74, .2, .8, "sun"), ("w:Swish,", "SWISH!", .26, .6, .8, "pill")]),
    S("paper_blue", (960, 560, 1560), "A spider monkey's tail can hold on, just like an extra hand!", beat="fact", tag="fact: the tail holds on like an extra hand",
      cam2=(960, 570, 1480), actors=[MH(960, 326, .62)], props=[prop("th", A.thin, 960, 318, 1.6)], fx=[("face", 0.02, "mango", "happy"), SWING("w:hold", 5)],
      words=[("w:tail", "TAIL", .7, .28, .7, "pill"), ("w:hand!", "EXTRA HAND!", .7, .66, .62, "sun")]),
    S("paper_blue", (960, 600, 1560), "What does Mango hold on with? Her tail, or her ears?", q=True, beat="fact", tag="question: tail or ears", pause=3.2,
      cam2=(960, 610, 1500), actors=[MH(960, 506, .5)], props=[prop("th", A.thin, 960, 500, 1.4)], fx=[("signs", "w:tail,", ["TAIL", "EARS"], 0, "wait:1.8")]),
    S("windy_eve", (800, 680, 1300), "Can you hold on tight, like Mango's tail? Squeeze your hands, and hold on!", q=True, beat="obstacle3", tag="copy me: hold on tight", pause=3.0,
      cam2=(800, 690, 1220), actors=[MH(800, 446), MI(420, 780)], fx=[SWING(0.2, 15), TAIL("w:Squeeze", 7), ("hop", "wait:0.6", "milo")],
      words=[("w:Squeeze", "SQUEEZE!", .76, .3, .8, "sun"), ("wait:0.4", "YOUR TURN!", .76, .46, .7, "pill")]),
    S("windy_eve", MC("windy_eve", 760, 0, 0), "Brrr! The wind tickles my nose. It's too windy to sleep up here!", who="mango", beat="obstacle3", tag="Mango: too windy",
      hide=["milo"], props=[WD("wd1", 560, 640, .7)], fx=[("face", 0.02, "mango", "wow"), SWING(0.2, 9), BLOW("w:wind", "wd1", 200, 2.0), ("face", "w:windy", "mango", "sad")],
      words=[("w:windy", "TOO WINDY!", .24, .3, .8, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: back on the ground, Mango feels a little sad (gentle: nobody cries, her friends stay)
    S("jungle_dusk", WIDE, "Mango climbs back down. The sun is gone, and she still has no bed. Mango feels a little sad.", trans="iris", beat="low", tag="Mango a little sad",
      cam2=(960, 560, 1800), actors=[TU(380, 930), MA(1000, 520), MI(690, 520)],
      fx=[("face", 0.02, "mango", "sad"), ("face", 0.02, "tumble", "sad"), ("to", 0.3, "#{p}mango_w", {"y": "+=414", "duration": 2.4, "ease": "sine.inOut"}, "Mango climbs down"),
          ("fly", "w:gone,", "milo", 760, 600, 1.6), ("lookat", "w:sad.", "tumble", 8)],
      words=[("w:sad.", "A LITTLE SAD", .52, .18, .62, "pill")]),
    S("jungle_dusk", MC("jungle_dusk", 800), "Too bendy. Too bumpy. Too windy. Maybe there is no bed for me.", who="mango", beat="low", tag="Mango: no bed for me",
      hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "sad"), ("arm", "w:bendy.", "mango", "l", 30), ("arm", "w:Maybe", "mango", "l", 0)],
      words=[("w:bendy.", "BENDY", .78, .16, .6, "pill"), ("w:bumpy.", "BUMPY", .78, .3, .6, "pill"), ("w:windy.", "WINDY", .78, .44, .6, "pill")]),
    S("jungle_dusk", (760, 680, 1400), "It's okay, Mango. Tumble and I are right here with you. Let's think, together.", beat="low", tag="Milo: we are right here",
      cam2=(760, 690, 1340), actors=[TU(380, 930), MA(1000, 934), MI(1240, 560)], fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 1180, 700, 1.2), ("hop", "w:right", "milo"),
                                                                                       ("trunk", "w:Tumble", "tumble", -40), ("face", "w:together.", "mango", "happy")],
      words=[("w:right", "RIGHT HERE", .5, .14, .7, "sun"), ("w:together.", "TOGETHER!", .5, .3, .6, "pill")]),
    S("jungle_dusk", (760, 700, 1400), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(760, 710, 1340), actors=[TU(380, 930), MA(1000, 934)], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: a tall tree with a wide branch shaped like a Y
    S("jungle_dusk", MC("jungle_dusk", 860), "I know! My family sleeps in a big, tall tree, on a wide branch, shaped like a Y!", who="mango", beat="solution", tag="Mango's idea: a Y branch",
      hide=["milo", "tumble"], props=[prop("bulb", A13.think_bulb, 1210, 640, .5, True)],
      fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:family", "mango", "happy"), ("arm", "w:Y!", "mango", "l", 105), ("arm", "w:Y!", "mango", "r", -105)],
      words=[("w:wide", "A WIDE BRANCH!", .26, .2, .6, "sun"), ("w:Y!", "LIKE A Y!", .26, .36, .7, "pill")]),
    S("paper_pink", (960, 540, 1560), "Spider monkeys sleep in tall trees, with wide branches that split in two, like a Y. Good for a long rest!", beat="fact", tag="fact: forked branches for a long rest",
      cam2=(960, 550, 1480), props=[prop("yf", A.yfork, 960, 600, .75)], actors=[MA(960, 600, .44)], fx=[("face", "w:rest!", "mango", "sleepy")],
      words=[("w:split", "SPLIT IN TWO", .24, .2, .5, "pill"), ("w:Y.", "LIKE A Y!", .76, .2, .62, "sun"), ("w:rest!", "LONG REST", .76, .72, .5, "pill")]),
    S("paper_pink", (960, 600, 1560), "Which branch is best for a long rest? A Y branch, or a thin twig?", q=True, beat="fact", tag="question: Y branch or thin twig", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("yf", A.yfork, 620, 760, .5), prop("th", A.thin, 1320, 650, .9)], fx=[("signs", "w:Y", ["Y BRANCH", "TWIG"], 0, "wait:1.8")]),
    S("jungle_dusk", TH("jungle_dusk"), "And I can help, too! I'll pick soft leaves, with my trunk!", who="tumble", beat="solution", tag="Tumble: soft leaves",
      hide=["milo", "mango"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:pick", "tumble", -60), ("hop", "w:trunk!", "tumble")],
      words=[("w:soft", "SOFT LEAVES!", .74, .22, .7, "sun")]),
    S("jungle_dusk", (760, 680, 1500), "Tumble picks one big leaf, two big leaves, three big leaves! Milo carries them up.", beat="solution", tag="Tumble picks three leaves",
      cam2=(770, 690, 1440), actors=[TU(380, 930), MA(1000, 934), MI(1300, 560)],
      props=[LEAF("l1", 700, 600, .8), LEAF("l2", 760, 520, .8), LEAF("l3", 820, 600, .8)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:one", "tumble", -50, .4), ("show", "w:one", "l1"), ("trunk", "w:two", "tumble", -20, .4), ("show", "w:two", "l2"),
          ("trunk", "w:three", "tumble", -60, .4), ("show", "w:three", "l3"), ("fly", "w:carries", "milo", 1300, 330, 1.4),
          ("to", "w:carries", "#{p}l1_w", {"x": "+=560", "y": "-=250", "duration": 1.4, "ease": "power2.inOut"}, "the leaves go up"),
          ("to", "w:carries", "#{p}l2_w", {"x": "+=500", "y": "-=170", "duration": 1.4, "ease": "power2.inOut"}, ""),
          ("to", "w:carries", "#{p}l3_w", {"x": "+=440", "y": "-=250", "duration": 1.4, "ease": "power2.inOut"}, ""),],
      words=[("w:one", "1", .2, .16, .8, "sun"), ("w:two", "2", .32, .16, .8, "sun"), ("w:three", "3", .44, .16, .8, "sun")]),
    S("jungle_dusk", (760, 700, 1500), "How many leaves did Tumble pick? Two, or three?", q=True, beat="solution", tag="question: two or three leaves", pause=3.2,
      cam2=(770, 710, 1440), actors=[TU(380, 930), MA(1000, 934)], props=[LEAF("l1", 700, 720, .7, False), LEAF("l2", 800, 690, .7, False), LEAF("l3", 900, 720, .7, False)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Two,", ["TWO", "THREE"], 1, "wait:1.8")]),
    S("sleeptree", WIDE, "High up, in the tallest tree, Mango finds a wide branch, shaped like a Y. Not bendy. Not bumpy. And the wind is soft.", trans="iris", beat="solution", tag="the Y branch in the tall tree",
      cam2=(960, 420, 1800), actors=[MA(960, 940, .6), MI(1600, 420)], fx=[CLIMB(0.3, 362, 3.0), ("face", "w:Y.", "mango", "happy"), ("hop", "w:soft.", "mango")],
      words=[("w:Y.", "A Y BRANCH!", .5, .14, .7, "sun"), ("w:soft.", "JUST RIGHT!", .78, .5, .6, "pill")]),
    S("sleeptree", (1060, 440, 1200), "Milo brings the soft leaves. Mango tucks them in, to make a cosy bed.", beat="solution", tag="Mango makes the bed",
      cam2=(1060, 450, 1300), actors=[MA(960, 578, .6), MI(1500, 300)], props=[LEAF("l1", 1440, 360, .7, False), BED()],
      fx=[("fly", 0.2, "milo", 1210, 360, 1.4), ("to", 0.2, "#{p}l1_w", {"x": "-=230", "duration": 1.4, "ease": "power2.inOut"}, "the leaves come"),
          ("hide", "w:tucks", "l1"), ("show", "w:tucks", "bed"), ("arm", "w:tucks", "mango", "l", 40), ("arm", "w:bed.", "mango", "l", 0), ("face", "w:cosy", "mango", "happy")],
      words=[("w:cosy", "COSY BED!", .26, .2, .7, "sun")]),
    S("sleeptree", MC("sleeptree", 760), "It's just right! I found my bed, and my friends helped me make it soft.", who="mango", beat="solution", tag="Mango: just right",
      hide=["milo"], props=[BED(False)], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:right!", "mango", "l", 105), ("arm", "w:right!", "mango", "r", -105),
                                            ("arm", "w:friends", "mango", "l", 0), ("arm", "w:friends", "mango", "r", 0), TAIL("w:soft.", 5)],
      words=[("w:right!", "JUST RIGHT!", .76, .2, .7, "sun")]),
    S("sleeptree", (1060, 470, 1300), "Can you make a pillow, with your hands? Put your head down, and close your eyes!", q=True, beat="solution", tag="copy me: a pillow with your hands", pause=3.0,
      cam2=(1060, 480, 1220), actors=[MA(960, 578, .6), MI(1330, 560)], props=[BED(False)],
      fx=[("face", 0.02, "mango", "sleepy"), ("arm", "w:pillow,", "mango", "l", 60), ("sleep", "w:close", "mango"), *SHUT("w:close"), ("hop", "wait:0.6", "milo")],
      words=[("w:pillow,", "A PILLOW!", .2, .2, .6, "sun"), ("wait:0.4", "YOUR TURN!", .2, .36, .6, "pill")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("sleeptree", MC("sleeptree", 860), RHYME, who="mango", beat="solution", tag="the bedtime rhyme",
      hide=["milo"], props=[BED(False)], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:bendy,", "mango", "l", 40), ("arm", "w:bumpy,", "mango", "l", 0), TAIL("w:soft", 5), ("face", "w:night!", "mango", "sleepy")],
      words=[("w:bendy,", "NOT BENDY!", .76, .16, .56, "pill"), ("w:bumpy,", "NOT BUMPY!", .76, .3, .56, "pill"), ("w:right.", "JUST RIGHT!", .24, .24, .6, "sun")]),
    S("sleeptree", (1000, 380, 1700), who="", sing=SING_PLAY, beat="song", tag="song: just right", cam2=(980, 420, 1300),
      actors=[MA(960, 578, .6), MI(1500, 300)], props=[BED(False)],
      fx=[("face", 0.02, "mango", "happy"), ("fly", TB(1), "milo", 1440, 430, 2.0), ("fly", TB(6), "milo", 1520, 310, 2.0), TAIL(TB(2), 5), ("hop", TB(4), "mango"), ("hop", TB(12), "mango"),
          ("word", TB(0), "NOT BENDY, NOT BUMPY!", {"x": 860, "y": 200, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "JUST RIGHT!", .5, .3, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: Mango snuggles in under the moon
    S("sleeptree", (1000, 420, 1500), "Mango snuggles into her soft bed, and wraps her tail around the branch. Good night, little monkey.", trans="iris", beat="ending", tag="Mango snuggles in",
      cam2=(990, 430, 1300), actors=[MA(960, 578, .6), MI(1420, 300)], props=[BED(False)],
      fx=[("face", 0.02, "mango", "sleepy"), TAIL("w:wraps", 3), ("sleep", "w:Good", "mango"), *SHUT("w:Good")],
      words=[("w:night,", "GOOD NIGHT!", .5, .14, .7, "sun")]),
    S("sleeptree", MB("sleeptree", 820), "Mango, you found the perfect bed. And it was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(1270, 330)], fx=[("hop", "w:perfect", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .5, .12, .7, "sun")]),
    S("jungle_dusk", TH("jungle_dusk", stage=[TU(380, 930)]), "Good night, Mango! Sleep tight, up in your tree!", who="tumble", beat="ending", tag="Tumble: good night",
      actors=[TU(380, 930)], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:night,", "tumble", -100, .8), ("nod", "w:tree!", "tumble")],
      words=[("w:tight,", "SLEEP TIGHT!", .74, .22, .7, "sun")]),
    S("windy_eve", (800, 520, 1500), "Do you remember? What helps a spider monkey hold on? Its tail, or its nose?", q=True, beat="ending", tag="question: tail or nose", pause=3.2,
      cam2=(800, 530, 1440), actors=[MH(800, 446)], fx=[SWING(0.2, 9), ("signs", "w:tail,", ["TAIL", "NOSE"], 0, "wait:1.8")]),
    S("sleeptree", (960, 330, 1300), "And what kind of branch did Mango choose? A bendy one, or one shaped like a Y?", q=True, beat="ending", tag="question: bendy or Y", pause=3.2,
      cam2=(960, 340, 1240), actors=[MA(960, 578, .6)], props=[BED(False)], fx=[("face", 0.02, "mango", "happy"), ("signs", "w:bendy", ["BENDY", "Y SHAPE"], 1, "wait:1.8")]),
    S("sleeptree", (1000, 400, 1700), RHYME, beat="ending", tag="the closing rhyme", cam2=(990, 410, 1600),
      actors=[MA(960, 578, .6), MI(1460, 300)], props=[BED(False)], fx=[("face", 0.02, "mango", "sleepy"), ("hop", "w:bendy,", "milo"), TAIL("w:soft", 5), ("hop", "w:right.", "milo")],
      words=[("w:bendy,", "NOT BENDY!", .3, .16, .56, "pill"), ("w:bumpy,", "NOT BUMPY!", .3, .28, .56, "pill"), ("w:right.", "JUST RIGHT!", .72, .5, .6, "sun")]),
    S("sleeptree", (1000, 420, 1600), who="", sing=SING_END, beat="song", tag="song: good night", cam2=(990, 430, 1900),
      actors=[MA(960, 578, .6), MI(1460, 300)], props=[BED(False)], fx=[("face", 0.02, "mango", "sleepy"), ("sleep", 0.4, "mango"), *SHUT(0.4), ("hop", 1.0, "milo"), TAIL(1.6, 3)],
      words=[(TB(3), "GOOD NIGHT!", .5, .14, .8, "sun")]),
    S("zoo_night", (860, 640, 1500), "What a cosy night in the jungle! See you on the next adventure, friends!", trans="iris", beat="ending", tag="goodbye: next adventure",
      cam2=(870, 650, 1440), fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "tumble", "happy"), ("hop", "w:cosy", "milo"), ("trunk", "w:See", "tumble", -60), ("arm", "w:friends!", "mango", "r", -105)],
      words=[("w:cosy", "COSY NIGHT!", .5, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .5, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("zoo_night", MB("zoo_night", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1400, 520)], cam2=MB("zoo_night", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Mango snuggled in her leafy bed in the Y branch under the moon; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep22": {"place": "sleeptree", "cam": (1000, 400, 1100),
                "actors": [("monkey", 960, 578, .78, False, "")],
                "props": [(A.leafbed, 960, 618, .82)],
                "words": [("NIGHT NIGHT!", 760, 200, 120, "sun", -5)]},
}
