"""za_ep26 - Milo's Zoo Adventures: "Can Mango Find the Sweetest Fruit?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week, adventure 5: Mango the spider monkey.
It is picnic day. Mango wants to bring the sweetest fruit in the jungle to share with Tumble and Milo. The first tree is full of fruit, but it is all
green: not ready yet. The second tree has only flowers: no fruit at all. On the third tree she finds one golden fruit, but it hangs at the end of a
long thin stem, far below the branch: her arms are too short, and the stem is too thin to climb down. Low moment: Mango sits on the branch and
feels a little sad, "maybe I can't get it" (never crying; Milo stays). Then she has her own idea: her tail can hold her whole body. She holds on
with her tail, hangs down, and both hands are free to pick the fruit. Back at the picnic she shares it in three pieces: one for Tumble, one for
Milo, one for Mango. She says the rhyme, the tune is played on instruments.
Nobody is hurt, lost, crying or trapped; nobody is in danger: Mango holds on with her tail the whole time, nobody falls. The copy-me moves are on
the spot (shake your head, sniff, stretch your arm, squeeze your hands, rub your tummy).

FACTS, read at the source on Dec 2 2026, about 9:20 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NGK] National Geographic Kids, Spider Monkey (kids.nationalgeographic.com/animals/mammals/spider-monkey/)
   "During the day, the spider monkey searches for fruit, which makes up the main part of its diet."
   "The brown-headed spider monkey has a prehensile tail, which means it can grasp and can be used like a fifth limb"
 [NG]  National Geographic, Spider monkeys (nationalgeographic.com/animals/mammals/facts/spider-monkeys)
   "This animal's diet consists mostly of fruits, plus leaves, nuts, seeds, and sometimes arachnids and insects."
   "It can support a spider monkey's full body weight and allows them to hang onto branches, freeing their hands so they can climb, forage, and eat." (of the tail)
 [LAZ] Los Angeles Zoo, Geoffroy's spider monkey (lazoo.org/explore-your-zoo/our-animals/mammals/geoffroys-spider-monkey/ and .../geoffroys-black-handed-spider-monkey/)
   "Their diet is 80 percent fruit with some young leaves and flowers."
   "Their keen color vision allows them to select the best fruit."
 [IFAW] IFAW, Spider monkeys (ifaw.org/international/animals/spider-monkeys)
   "In terms of food, spider monkeys primarily sustain themselves on a diet rich in fruits."
 Said as facts in the film (three fact boards, questions, recap): fruit is a spider monkey's main food [NGK, NG, LAZ, IFAW]; spider monkeys see
 colours very well, and that helps them pick the best fruit [LAZ]; a spider monkey's tail can hold its whole body, so both hands are free to pick
 and eat [NG].
 NOT said as facts: that golden means ripe for every fruit (the green fruit "not ready yet" and the golden fruit are THIS story's fruit, shown, not
 taught), what fruit tastes like to a monkey, "sweetest" (the story's word), sharing as monkey behaviour, how long a tail is. The flower tree,
 the stem and the picnic are story places. What elephants and birds eat is not said (the friends only share the picnic).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep06 as A6          # blossom (flower tree), green_fruit
import art_za_ep13 as A13         # think_bulb
import art_za_ep22 as A22         # thin (the twig drawing on the boards)
import art_za_ep26 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep26", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Can Mango Find the Sweetest Fruit?", "thumb_text": "YUM!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Mango find the sweetest fruit? It is picnic day in the jungle, and Mango the spider monkey wants to bring the best fruit to share "
                      "with her friends. But one tree's fruit is still green, one tree has only flowers, and the golden fruit hangs far below the branch... "
                      "Then Mango has her very own idea. A gentle jungle adventure for ages 2-6 about thinking it through and sharing, with questions to "
                      "answer, moves to copy, pieces to count and a little tune.\n"
                      "Kids see that fruit is a spider monkey's main food, that spider monkeys see colors very well and that helps them pick the best fruit, "
                      "and that a spider monkey's tail can hold its whole body, so both hands are free to pick and eat.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (spider monkey); National Geographic (spider monkeys); "
                      "Los Angeles Zoo (Geoffroy's spider monkey); IFAW (spider monkeys)."),
      "tags": ["spider monkey", "monkey for kids", "monkey tail", "jungle animals for kids", "rainforest for kids", "fruit for kids", "sharing story for kids",
               "baby elephant", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

MA = lambda x, y, s=.6, f=False: ("mango", "monkey", x, y, s, f)
MH = lambda x, y, s=.62, f=False: ("mango", "monkey_hang", x, y, s, f)
TU = lambda x, y, s=.6, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
FX, FY = 1250, 450           # where the golden fruit's stem leaves the branch on "canopy"
FRY = FY + A.STEM + 70       # about the middle of the hanging fruit
STAGES = {
    "jungle_picnic": [TU(380, 930), MA(1060, 934, .56), MI(720, 520)],
    "canopy_green": [MA(820, 420, .62), MI(1460, 290)],
    "blossom": [MA(1100, 432, .62), MI(420, 300)],
    "canopy": [MA(760, 420, .62), MI(1520, 290)],
    "canopy_hang": [MH(1400, 446), MI(1700, 290)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MC = lambda place, w=760, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)          # Mango's face
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)        # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

SWING = lambda at, n=7: ("to", at, "#{p}mango-swing", {"rotation": 10, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango swings gently")
TAIL = lambda at, n=5: ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
SHAKE = lambda at, n=5: ("to", at, "#{p}mango-body", {"rotation": 6, "svgOrigin": "0 -200", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango shakes her head")
DANGLE = lambda at, n=9: ("to", at, "#{p}hf", {"rotation": 5, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the fruit dangles")
HF = lambda hidden=False: prop("hf", A.hangfruit, FX, FY, 1.0, hidden)
GF = lambda name, x, y, s=.5, hidden=False: prop(name, A.goldfruit, x, y, s, hidden)
GR = lambda name, x, y, s=.5, hidden=False: prop(name, A.greenfruit, x, y, s, hidden)
HALVES = lambda hidden=False, x=1000, y=960, s=.8: prop("hv", A.halves, x, y, s, hidden)
BULB = prop("bulb", A13.think_bulb, 1010, 240, .5, True)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E5:1 C5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # not too green, golden and sweet (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # one for you and one for me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Not too green, so gold and sweet! Hold on tight, and pick a treat! One for you, and one for me. Sharing makes a picnic, yummy!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: one golden fruit dangling far below the branch, Mango looking
    S("canopy", (1000, 480, 1400), "Can Mango find the sweetest fruit in the jungle? Look, way down there!", beat="hook", tag="hook: the golden fruit dangling",
      cam2=(1010, 490, 1320), hide=["milo"], props=[HF()], fx=[("face", 0.02, "mango", "wow"), DANGLE(0.1, 7), ("arm", "w:Look,", "mango", "r", -60), ("hop", "w:sweetest", "mango")],
      words=[("w:sweetest", "THE SWEETEST?", .7, .22, .7, "sun"), ("w:down", "WAY DOWN!", .8, .64, .6, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: picnic day; Mango wants the sweetest fruit to share
    S("jungle_picnic", WIDE, "Hello, I'm Milo! It's picnic day in the green jungle. Hello, Mango! Hello, Tumble!", trans="iris", beat="goal", tag="picnic day in the jungle",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Mango!", "mango"), ("trunk", "w:Tumble!", "tumble", -60)],
      words=[("w:picnic", "PICNIC DAY!", .62, .17, .66, "sun")]),
    S("jungle_picnic", MC("jungle_picnic", 800), "Hi, Milo! I want to bring the sweetest fruit in the jungle, to share with my friends!", who="mango", beat="goal", tag="Mango: the sweetest fruit",
      hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:sweetest", "mango", "l", 105), ("arm", "w:sweetest", "mango", "r", -105),
                                   ("arm", "w:share", "mango", "l", 0), ("arm", "w:share", "mango", "r", 0), ("hop", "w:friends!", "mango")],
      words=[("w:sweetest", "SWEETEST FRUIT!", .74, .2, .62, "sun"), ("w:share", "TO SHARE!", .26, .3, .7, "pill")]),
    S("paper", (960, 540, 1560), "Spider monkeys love fruit. Fruit is a spider monkey's main food!", beat="fact", tag="fact: fruit is the main food",
      cam2=(960, 550, 1480), props=[prop("pile", A.fruitpile, 760, 600, .9)], actors=[MA(1380, 870, .5)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:love", "mango"), ("hop", "w:main", "mango")],
      words=[("w:fruit.", "FRUIT!", .3, .2, .7, "sun"), ("w:main", "MAIN FOOD!", .7, .2, .62, "pill")]),
    S("paper", (960, 560, 1560), "What does a spider monkey eat the most? Fruit, or rocks?", q=True, beat="fact", tag="question: fruit or rocks", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("pile", A.fruitpile, 960, 700, .7)], fx=[("signs", "w:Fruit,", ["FRUIT", "ROCKS"], 0, "wait:1.8")]),
    S("jungle_picnic", TH("jungle_picnic"), "I can't climb trees, Mango. I'll get the picnic ready, right here!", who="tumble", beat="goal", tag="Tumble: picnic ready",
      hide=["milo", "mango"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:picnic", "tumble", -70), ("nod", "w:here!", "tumble")],
      words=[("w:ready,", "I'LL WAIT HERE!", .74, .22, .62, "sun")]),
    S("jungle_picnic", (960, 560, 1800), "So Mango climbs up, up, up into the trees. And Milo flies up with her!", beat="goal", tag="Mango climbs up",
      cam2=(980, 520, 1660), actors=[TU(380, 930), MA(1500, 934, .56), MI(820, 460)],
      fx=[("to", "w:climbs", "#{p}mango_w", {"y": "-=440", "duration": 3.2, "ease": "sine.inOut"}, "Mango climbs"), ("fly", "w:Milo", "milo", 1240, 380, 1.6), TAIL("w:up,", 5),
          ("trunk", "w:Milo", "tumble", -40)],
      words=[("w:up,", "UP, UP, UP!", .4, .2, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1: a tree full of fruit, but it is all green: not ready yet
    S("canopy_green", WIDE, "Here is a tree, full of fruit! Lots and lots of fruit. But look. It is all green.", trans="iris", beat="obstacle1", tag="the green fruit tree",
      cam2=(980, 400, 1800), actors=[MA(1300, 420, .62), MI(1560, 340)], fx=[("walk", 0.3, "mango", -480, 2.4), ("hop", "w:full", "mango"), ("hop", "w:green.", "milo")],
      words=[("w:full", "LOTS OF FRUIT!", .62, .62, .66, "sun"), ("w:green.", "GREEN!", .3, .62, .7, "pill")]),
    S("canopy_green", (820, 280, 1000), "Mango picks one, and sniffs it. Sniff, sniff. Hmm. It's hard, and green.", beat="obstacle1", tag="Mango sniffs a green fruit",
      cam2=(820, 290, 1100), hide=["milo"], props=[GR("g1", 935, 140, .3, True)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:picks", "mango", "r", -120), ("show", "w:picks", "g1"), ("arm", "w:sniffs", "mango", "r", -150),
          ("to", "w:sniffs", "#{p}g1_w", {"y": "+=135", "duration": .8}, "the fruit comes to her nose"), ("face", "w:Hmm.", "mango", "sad")],
      words=[("w:Sniff,", "SNIFF, SNIFF!", .24, .3, .7, "sun"), ("w:hard,", "HARD!", .76, .3, .8, "pill")]),
    S("canopy_green", MC("canopy_green", 760), "This fruit is not ready yet. It's not sweet. No, no, not this one!", who="mango", beat="obstacle1", tag="Mango: not ready yet",
      hide=["milo"], fx=[("face", 0.02, "mango", "sad"), SHAKE("w:No,", 7)],
      words=[("w:ready", "NOT READY!", .76, .22, .7, "pill"), ("w:No,", "NO, NO!", .24, .3, .8, "sun")]),
    S("canopy_green", (820, 300, 1300), "Can you shake your head, like Mango? No, no, not ready!", q=True, beat="obstacle1", tag="copy me: shake your head", pause=3.0,
      cam2=(820, 310, 1220), actors=[MA(820, 420, .62), MI(1170, 320)], fx=[("face", 0.02, "mango", "happy"), SHAKE("w:shake", 13), ("hop", "wait:0.6", "milo")],
      words=[("w:shake", "SHAKE!", .24, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .24, .36, .7, "pill")]),
    S("paper_blue", (960, 540, 1560), "Spider monkeys see colours very well. Their eyes help them pick the best fruit!", beat="fact", tag="fact: colour vision picks the best fruit",
      cam2=(960, 550, 1480), props=[prop("cb", A.colourboard, 960, 560, .8)],
      words=[("w:colours", "COLOURS!", .5, .2, .7, "sun"), ("w:best", "THE BEST FRUIT!", .5, .72, .6, "pill")]),
    S("paper_blue", (960, 560, 1560), "Which fruit is ready to eat? The green one, or the golden one?", q=True, beat="fact", tag="question: green or golden", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("cb", A.colourboard, 960, 700, .66)], fx=[("signs", "w:green", ["GREEN", "GOLDEN"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: a tree in flower: no fruit at all
    S("blossom", WIDE, "Next, Mango swings to a tree full of pink flowers. So pretty! But where is the fruit?", trans="iris", beat="obstacle2", tag="the flower tree",
      cam2=(980, 400, 1800), actors=[MA(1600, 432, .62), MI(560, 340)], fx=[("walk", 0.3, "mango", -500, 2.6), ("hop", "w:pretty!", "milo"), ("face", "w:where", "mango", "wow")],
      words=[("w:flowers.", "FLOWERS!", .5, .14, .7, "sun"), ("w:fruit?", "FRUIT?", .74, .62, .8, "pill")]),
    S("blossom", (1100, 280, 1000), "Mango looks up, and down, and all around. Only flowers. No fruit at all!", beat="obstacle2", tag="Mango looks around: only flowers",
      cam2=(1100, 290, 1100), hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:up,", "mango", -10), ("lookat", "w:down,", "mango", 10), ("lookat", "w:around.", "mango", 0),
                                                 ("face", "w:No", "mango", "sad"), TAIL("w:around.", 3)],
      words=[("w:flowers.", "ONLY FLOWERS", .76, .26, .6, "pill"), ("w:No", "NO FRUIT!", .24, .3, .7, "sun")]),
    S("blossom", (1100, 300, 1300), "Can you sniff a flower, like Mango? Sniff, sniff, mmm!", q=True, beat="obstacle2", tag="copy me: sniff a flower", pause=3.0,
      cam2=(1100, 310, 1220), actors=[MA(1100, 432, .62), MI(720, 300)], props=[prop("fl", A6.flower, 1180, 230, .4)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:sniff", "mango", "r", -130), ("hop", "w:mmm!", "mango"), ("hop", "wait:0.6", "milo")],
      words=[("w:sniff", "SNIFF!", .8, .34, .8, "sun"), ("wait:0.4", "YOUR TURN!", .8, .48, .7, "pill")]),
    S("blossom", MC("blossom", 760), "Flowers are pretty, but there's no fruit for our picnic here.", who="mango", beat="obstacle2", tag="Mango: no fruit here",
      hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("face", "w:no", "mango", "sad"), SHAKE("w:no", 3)],
      words=[("w:no", "NO FRUIT HERE", .78, .22, .56, "pill")]),
    S("blossom", (1100, 200, 1500), "Is there fruit on this tree? Yes, or no?", q=True, beat="obstacle2", tag="question: fruit on the flower tree", pause=3.2,
      cam2=(1100, 210, 1440), actors=[MA(1100, 432, .62)], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: one golden fruit, far below the branch on a thin stem: arms too short, stem too thin
    S("canopy", WIDE, "Then Mango sees it. One golden fruit! But it hangs far below the branch, on a long, thin stem.", trans="iris", beat="obstacle3", tag="the golden fruit far below",
      cam2=(1000, 520, 1800), actors=[MA(300, 420, .62), MI(1560, 260)], props=[HF()],
      fx=[("walk", 0.3, "mango", 460, 2.4), ("face", "w:golden", "mango", "wow"), DANGLE("w:hangs", 5), ("hop", "w:golden", "milo")],
      words=[("w:golden", "GOLDEN!", .84, .5, .62, "sun"), ("w:thin", "THIN STEM", .42, .5, .56, "pill")]),
    S("canopy", (980, 480, 1400), "Mango reaches down, down, down. Stretch! But her arm is too short.", beat="obstacle3", tag="Mango reaches: too short",
      cam2=(990, 490, 1320), hide=["milo"], props=[HF()],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:reaches", "mango", "r", -160), ("to", "w:down,", "#{p}mango_w", {"x": "+=40", "duration": 1.0}, "Mango leans"),
          ("face", "w:short.", "mango", "sad"), DANGLE(0.2, 5)],
      words=[("w:Stretch!", "STRETCH!", .58, .2, .7, "sun"), ("w:short.", "TOO SHORT!", .84, .3, .6, "pill")]),
    S("canopy", (960, 480, 1500), "Can you stretch your arm, way down, like Mango? Stretch, stretch!", q=True, beat="obstacle3", tag="copy me: stretch down", pause=3.0,
      cam2=(970, 490, 1440), actors=[MA(760, 420, .62), MI(1320, 400)], props=[HF()],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:stretch", "mango", "r", -160), ("arm", "w:Stretch,", "mango", "r", -120), ("arm", "wait:0.4", "mango", "r", -160), ("hop", "wait:0.6", "milo"), DANGLE(0.2, 7)],
      words=[("w:stretch", "STRETCH!", .4, .66, .7, "sun"), ("wait:0.4", "YOUR TURN!", .4, .78, .62, "pill")]),
    S("canopy", MC("canopy", 760), "And the stem is too thin to climb down. It wiggles! Hmm. What can I do?", who="mango", beat="obstacle3", tag="Mango: the stem is too thin",
      hide=["milo"], props=[HF()], fx=[("face", 0.02, "mango", "wow"), ("face", "w:Hmm.", "mango", "sad"), ("arm", "w:do?", "mango", "l", 60)],
      words=[("w:thin", "TOO THIN!", .76, .22, .7, "pill"), ("w:wiggles!", "WIGGLE!", .24, .3, .7, "sun")]),
    S("canopy", (1250, 640, 1300), "Can Mango climb down the thin stem? Yes, or no?", q=True, beat="obstacle3", tag="question: climb the thin stem", pause=3.2,
      cam2=(1250, 650, 1240), hide=["mango", "milo"], props=[HF()], fx=[DANGLE(0.2, 7), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: on the branch, Mango feels a little sad (gentle: nobody cries, Milo stays)
    S("canopy", (900, 450, 1500), "Mango sits down on the branch. Green fruit, no fruit, and a fruit too far. Mango feels a little sad.", beat="low", tag="Mango a little sad",
      cam2=(900, 460, 1440), actors=[MA(760, 420, .62), MI(1520, 340)], props=[HF()],
      fx=[("face", 0.02, "mango", "sad"), ("fly", "w:fruit,", "milo", 1120, 360, 1.8), ("lookat", "w:far.", "mango", 10), DANGLE(0.2, 5)],
      words=[("w:sad.", "A LITTLE SAD", .5, .16, .62, "pill")]),
    S("canopy", MC("canopy", 800), "Too green. No fruit. Too far. Maybe I can't get the sweetest fruit.", who="mango", beat="low", tag="Mango: maybe I can't",
      hide=["milo"], props=[HF()], fx=[("face", 0.02, "mango", "sad"), ("arm", "w:green.", "mango", "l", 30), ("arm", "w:Maybe", "mango", "l", 0)],
      words=[("w:green.", "GREEN", .78, .16, .6, "pill"), ("w:fruit.", "NO FRUIT", .78, .3, .6, "pill"), ("w:far.", "TOO FAR", .78, .44, .6, "pill")]),
    S("canopy", (880, 420, 1300), "It's okay, Mango. I'm right here with you. Let's think, together. What can a spider monkey do?", beat="low", tag="Milo: let's think together",
      cam2=(880, 430, 1240), actors=[MA(760, 420, .62), MI(1320, 380)], props=[HF()],
      fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 1120, 380, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "mango", "happy"), ("hop", "w:do?", "milo")],
      words=[("w:right", "RIGHT HERE", .5, .64, .56, "sun"), ("w:together.", "TOGETHER!", .5, .76, .52, "pill")]),
    S("canopy", (880, 400, 1300), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(880, 410, 1240), actors=[MA(760, 420, .62)], props=[HF()], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: her tail can hold her whole body
    S("canopy", MC("canopy", 860), "I know! My tail is strong. It can hold me, so I can hang down, and use both hands!", who="mango", beat="solution", tag="Mango's idea: hang by her tail",
      hide=["milo"], props=[HF(), BULB], fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:tail", "mango", "happy"), TAIL("w:tail", 5),
                                            ("arm", "w:hands!", "mango", "l", 105), ("arm", "w:hands!", "mango", "r", -105)],
      words=[("w:tail", "MY TAIL!", .26, .2, .7, "sun"), ("w:hands!", "BOTH HANDS!", .26, .36, .62, "pill")]),
    S("paper_pink", (960, 540, 1560), "A spider monkey's tail can hold its whole body! Then both hands are free, to pick and eat.", beat="fact", tag="fact: the tail holds the whole body",
      cam2=(960, 550, 1480), actors=[MH(960, 250, .8)], props=[prop("bar", A22.thin, 960, 250, 1.4), GF("pf", 1150, 560, .45)],
      fx=[("face", 0.02, "mango", "happy"), SWING("w:hold", 5)],
      words=[("w:tail", "TAIL", .3, .28, .7, "pill"), ("w:free,", "HANDS FREE!", .7, .28, .62, "sun")]),
    S("paper_pink", (960, 600, 1560), "What can hold Mango's whole body? Her tail, or her ears?", q=True, beat="fact", tag="question: tail or ears", pause=3.2,
      cam2=(960, 610, 1500), actors=[MH(960, 470, .6)], props=[prop("bar", A22.thin, 960, 470, 1.2)], fx=[("signs", "w:tail,", ["TAIL", "EARS"], 0, "wait:1.8")]),
    S("canopy_hang", (1300, 560, 1300), "Mango wraps her tail around the branch, and hangs down, slowly. Both hands are free!", trans="iris", beat="solution", tag="Mango hangs by her tail",
      cam2=(1300, 590, 1250), actors=[MH(1400, 446)], hide=["milo"], props=[HF()],
      fx=[("face", 0.02, "mango", "happy"), SWING("w:hangs", 5), TAIL("w:wraps", 3), ("hop", "w:free!", "mango"), DANGLE(0.2, 5)],
      words=[("w:tail", "HOLD ON!", .36, .24, .7, "sun"), ("w:free!", "HANDS FREE!", .72, .18, .6, "pill")]),
    S("canopy_hang", (1300, 600, 1000), "She reaches out, and... she picks the golden fruit!", beat="solution", tag="Mango picks the fruit",
      cam2=(1300, 610, 1100), hide=["milo"], props=[HF(), GF("held", 1272, 700, .4, True)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:reaches", "mango", "r", -60), ("hide", "w:picks", "hf"), ("show", "w:picks", "held"), ("face", "w:golden", "mango", "wow")],
      words=[("w:picks", "GOT IT!", .76, .22, .8, "sun")]),
    S("canopy_hang", (1300, 600, 1350), "Can you hold on tight, like Mango's tail? Squeeze your hands, and hold on!", q=True, beat="solution", tag="copy me: hold on tight", pause=3.0,
      cam2=(1300, 610, 1300), actors=[MH(1400, 446)], hide=["milo"], props=[GF("held", 1272, 700, .4)], fx=[("arm", 0.02, "mango", "r", -60), ("face", 0.02, "mango", "happy"), TAIL("w:Squeeze", 7), ("face", "wait:0.6", "mango", "wow"), TAIL("wait:0.8", 5)],
      words=[("w:Squeeze", "SQUEEZE!", .26, .3, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .46, .7, "pill")]),
    S("canopy", MC("canopy", 800, stage=[MA(760, 420, .62)]), "Golden, and sweet! This is the one. I did it, with my tail!", who="mango", beat="solution", tag="Mango: I did it",
      actors=[MA(760, 420, .62)], props=[GF("held2", 836, 380, .4)], fx=[("face", 0.02, "mango", "happy"), TAIL("w:tail!", 5), ("hop", "w:did", "mango")],
      words=[("w:sweet!", "SO SWEET!", .76, .2, .7, "sun"), ("w:did", "I DID IT!", .24, .3, .7, "pill")]),
    # ------------------------------------------------------------ back at the picnic: three pieces to share
    S("jungle_picnic", WIDE, "Mango climbs down to the picnic. Look, Tumble! The sweetest fruit in the jungle!", trans="iris", beat="solution", tag="back at the picnic",
      cam2=(960, 560, 1800), actors=[TU(380, 930), MA(1060, 374, .56), MI(1500, 300)], props=[GF("held3", 1110, 340, .36)],
      fx=[("to", 0.3, "#{p}mango_w", {"y": "+=560", "duration": 2.6, "ease": "sine.inOut"}, "Mango climbs down"),
          ("to", 0.3, "#{p}held3_w", {"y": "+=560", "duration": 2.6, "ease": "sine.inOut"}, "the fruit comes down with her"),
          ("fly", "w:Look,", "milo", 760, 520, 1.6), ("trunk", "w:Tumble!", "tumble", -80)],
      words=[("w:sweetest", "THE SWEETEST!", .6, .16, .66, "sun")]),
    S("jungle_picnic", (800, 760, 1300), "Mango breaks the fruit into pieces. One for Tumble, one for Milo, and one for Mango!", beat="solution", tag="three pieces to share",
      cam2=(800, 770, 1240), actors=[TU(380, 930), MA(1060, 934, .56), MI(1300, 720)], props=[HALVES(False, 780, 990, 1.0)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "tumble", "happy"), ("arm", "w:One", "mango", "r", -60), ("trunk", "w:Tumble,", "tumble", -50), ("hop", "w:Milo,", "milo"),
          ("hop", "w:Mango!", "mango"), ("arm", "w:Mango!", "mango", "r", 0)],
      words=[("w:One", "1", .3, .16, .8, "sun"), ("w:Milo,", "2", .5, .16, .8, "sun"), ("w:Mango!", "3", .7, .16, .8, "sun")]),
    S("jungle_picnic", (800, 760, 1500), "How many pieces did Mango share? Two, or three?", q=True, beat="solution", tag="question: two or three pieces", pause=3.2,
      cam2=(800, 770, 1440), actors=[TU(380, 930), MA(1060, 934, .56)], props=[HALVES(False, 780, 990, 1.0)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Two,", ["TWO", "THREE"], 1, "wait:1.8")]),
    S("jungle_picnic", TH("jungle_picnic"), "Mmm! Thank you, Mango! It's the sweetest fruit ever!", who="tumble", beat="solution", tag="Tumble: thank you",
      hide=["milo", "mango"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Thank", "tumble", -90, .8), ("nod", "w:ever!", "tumble")],
      words=[("w:Mmm!", "MMM!", .74, .2, .9, "sun"), ("w:ever!", "THANK YOU!", .74, .36, .62, "pill")]),
    S("jungle_picnic", (900, 700, 1300), "Can you rub your tummy, and say yum? Yum, yum, yum!", q=True, beat="solution", tag="copy me: rub your tummy", pause=3.0,
      cam2=(900, 710, 1240), actors=[MA(1060, 934, .56), MI(1320, 760)], props=[HALVES(False, 780, 990, .8)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:rub", "mango", "l", 40), ("arm", "w:rub", "mango", "r", -40), ("hop", "w:Yum,", "mango"), ("hop", "wait:0.6", "milo"), TAIL("w:yum?", 5)],
      words=[("w:Yum,", "YUM, YUM!", .3, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .36, .7, "pill")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("jungle_picnic", MC("jungle_picnic", 860), RHYME, who="mango", beat="solution", tag="the picnic rhyme",
      hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:green,", "mango", "l", 40), ("arm", "w:tight,", "mango", "l", 0), TAIL("w:tight,", 5),
                                   ("arm", "w:you,", "mango", "r", -60), ("arm", "w:me.", "mango", "r", 0), ("hop", "w:yummy!", "mango")],
      words=[("w:green,", "NOT TOO GREEN!", .76, .16, .56, "pill"), ("w:tight,", "HOLD ON TIGHT!", .76, .3, .56, "pill"), ("w:yummy!", "YUMMY!", .24, .24, .7, "sun")]),
    S("jungle_picnic", (900, 640, 1700), who="", sing=SING_PLAY, beat="song", tag="song: sharing tune", cam2=(900, 680, 1360),
      actors=[TU(380, 930), MA(1060, 934, .56), MI(1420, 640)], props=[HALVES(False, 780, 990, 1.0)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "tumble", "happy"), ("fly", TB(1), "milo", 1300, 620, 2.0), ("fly", TB(6), "milo", 1400, 700, 2.0), TAIL(TB(2), 5),
          ("hop", TB(4), "mango"), ("trunk", TB(8), "tumble", -80), ("hop", TB(12), "mango"),
          ("word", TB(0), "NOT TOO GREEN!", {"x": 900, "y": 360, "size": 64, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "ONE FOR YOU!", .62, .3, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING
    S("jungle_picnic", MB("jungle_picnic", 820), "Mango, you found the sweetest fruit. And it was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(720, 520)], fx=[("hop", "w:sweetest", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .8, .2, .6, "sun")]),
    S("jungle_picnic", MC("jungle_picnic", 800), "And sharing with my friends makes it even sweeter!", who="mango", beat="ending", tag="Mango: sharing is sweeter",
      hide=["milo", "tumble"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:sharing", "mango", "l", 105), ("arm", "w:sharing", "mango", "r", -105),
                                   ("arm", "w:sweeter!", "mango", "l", 0), ("arm", "w:sweeter!", "mango", "r", 0), TAIL("w:friends", 5)],
      words=[("w:sweeter!", "EVEN SWEETER!", .74, .2, .6, "sun")]),
    S("paper_blue", (960, 560, 1560), "Do you remember? Which fruit did Mango choose? The green one, or the golden one?", q=True, beat="ending", tag="question: green or golden recap", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("cb", A.colourboard, 960, 700, .66)], fx=[("signs", "w:green", ["GREEN", "GOLDEN"], 1, "wait:1.8")]),
    S("canopy_hang", (1300, 520, 1500), "And what did Mango hang by? Her tail, or her nose?", q=True, beat="ending", tag="question: tail or nose", pause=3.2,
      cam2=(1300, 530, 1440), actors=[MH(1400, 446)], fx=[SWING(0.2, 9), ("signs", "w:tail,", ["TAIL", "NOSE"], 0, "wait:1.8")]),
    S("jungle_picnic", (900, 620, 1700), RHYME, beat="ending", tag="the closing rhyme", cam2=(900, 640, 1600),
      actors=[TU(380, 930), MA(1060, 934, .56), MI(1500, 680)], props=[HALVES(False, 780, 990, 1.0)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:green,", "milo"), TAIL("w:tight,", 5), ("fly", "w:you,", "milo", 1380, 740, 1.6), ("hop", "w:yummy!", "mango"), ("trunk", "w:me.", "tumble", -60)],
      words=[("w:green,", "NOT TOO GREEN!", .64, .16, .52, "pill"), ("w:tight,", "HOLD ON TIGHT!", .64, .28, .52, "pill"), ("w:yummy!", "YUMMY!", .4, .16, .62, "sun")]),
    S("jungle_picnic", (900, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(900, 660, 1850),
      actors=[TU(380, 930), MA(1060, 934, .56), MI(1300, 560)], props=[HALVES(False, 780, 990, 1.0)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", 0.4, "mango"), ("hop", 1.0, "milo"), ("trunk", 1.2, "tumble", -80), TAIL(1.6, 3)],
      words=[(TB(3), "YUM!", .5, .14, .8, "sun")]),
    S("jungle_picnic", (860, 640, 1500), "What a sweet picnic in the jungle! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(870, 650, 1440), actors=[TU(380, 930), MA(1060, 934, .56), MI(1360, 600)], fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "tumble", "happy"), ("hop", "w:sweet", "milo"), ("trunk", "w:See", "tumble", -60), ("arm", "w:friends!", "mango", "r", -105)],
      words=[("w:sweet", "SWEET PICNIC!", .5, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .5, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("jungle_picnic", MB("jungle_picnic", w=760, stage=[MI(1400, 520)]), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1400, 520)], cam2=MB("jungle_picnic", w=1150, stage=[MI(1400, 520)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:like", "milo", 1440, 480, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:See", "milo", 1380, 520, 1.0)],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Mango hanging by her tail holding one big golden fruit; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep26": {"place": "canopy", "cam": (1000, 610, 1100),
                "actors": [("monkey_hang", 1000, 446, .8, False, "gsap.set('#P-ar',{rotation:-60,svgOrigin:'58 -206'});")],
                "props": [(A.goldfruit, 835, 770, .7)],
                "words": [("YUM!", 1330, 440, 150, "sun", -5)]},
}
