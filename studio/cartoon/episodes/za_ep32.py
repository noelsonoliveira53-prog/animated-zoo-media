"""za_ep32 - Milo's Zoo Adventures: "Who Is Hiding in Mango's Tree?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey meets Sunny the sloth.
Something green and furry is hanging in Mango's favourite tree, and Mango wants to meet it and be friends. It is not a leaf (a leaf is not
furry) and not a coconut (a coconut is not green). Obstacle 1: Mango calls "Hello!": no answer, it does not move. Obstacle 2: Mango and Milo
wave, big and happy: it stays just where it is. Obstacle 3: Mango fetches a fruit, holds it up and waits, and waits: the green thing moves one
arm, a tiny bit, very slowly, but it does not come down. Low moment: Mango sits at the foot of the tree, a little sad ("maybe it doesn't want
to be my friend"; never crying; Milo stays with her). Then Mango has her own idea: it moves very, very slowly, so it can't hurry down to her:
she will go up to it, slowly and gently. She climbs up slowly, whispers hello, and the green thing opens its eyes: Sunny the sloth, who was
having a nap. Mango shares her fruit, Sunny takes a slow bite, and they are friends. Mango SAYS the rhyme, the tune is played on instruments.
Nobody is hurt, lost, crying or trapped; nobody falls: Mango climbs slowly and holds on, Sunny holds on with all four limbs; the children's
copy-me moves are on the spot (look up high, call, wave, move slowly, take a slow bite).

FACTS, read at the source on Dec 5 2026, about 9:30 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SNZ] Smithsonian's National Zoo, "Why are Sloths So Slow? And Other Sloth Facts" (nationalzoo.si.edu/animals/news/why-are-sloths-so-slow-and-other-sloth-facts)
   "And they're one of the slowest-moving animals on earth!"
   "where they spend most of their time curled up or hanging upside down from branches." "Sloths will sleep, eat, mate and even give birth upside down!"
   "Each strand of a sloth's coarse fur has grooves that run from top to bottom where two types of blue-green algae grow."
   "The green tint of the algae helps sloths blend in to their leafy surroundings"
   "True to their name, sloths sleep for about 15 hours a day."  "Sloths eat leaves, fruit and some select fresh green shoots"
 [NG]  National Geographic, Three-Toed Sloths (nationalgeographic.com/animals/mammals/facts/three-toed-sloths)
   "The sloth is the world's slowest mammal, so sedentary that algae grows on its furry coat."  "The plant gives it a greenish tint that is useful camouflage"
   "They spend nearly all of their time aloft, hanging from branches with a powerful grip aided by their long claws."
 [SDZ] San Diego Zoo Wildlife Alliance, Two-toed Sloth (animals.sandiegozoo.org/animals/two-toed-sloth)
   "In a nutshell, sloths are a slow-moving species that spend almost their entire life upside down in the trees."
   "Each strand of sloth fur has grooves that collect algae, giving sloths a greenish tint during the wet season."
 [NGK] National Geographic Kids, Sloth (kids.nationalgeographic.com/animals/mammals/facts/sloth)
   "The algae that grows on sloths' fur also helps them avoid predators by letting them blend in with green leaves."  "These drowsy tree-dwellers sleep up to 20 hours a day!"
 Said as facts in the film (three fact boards, questions, recap): a sloth is one of the slowest animals in the world, it moves very, very slowly
 [SNZ, NG, SDZ]; a sloth spends most of its time in the trees, hanging upside down, and it even sleeps upside down [SNZ, SDZ, NG]; tiny green
 plants called algae can grow on a sloth's fur, and the green helps it hide in the leaves [SNZ, NG, SDZ, NGK]. Said by Sunny: a sloth sleeps a
 lot [SNZ, NG, NGK]. Shown as story: Sunny eats a bite of fruit [SNZ: "Sloths eat leaves, fruit"].
 NOT said as facts: how many hours a sloth sleeps (the sources give 15, 15-18 and up to 20), how fast a sloth moves in numbers, why sloths are slow,
 anything about predators, the once-a-week trip to the ground, two-toed or three-toed (Sunny is drawn with three claws). "Sunny", the nap in
 Mango's tree, the waving and the fruit are the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep06               # figtree
import art_zc_ep07               # jungle_path
import art_za_ep13 as A13         # think_bulb
import art_za_ep26 as A26         # goldfruit, jungle_picnic
import art_za_ep32 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep32", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95},
               "sunny": {"voice": "bf_emma", "speed": .68, "gain": .8}},
      "title": "Who Is Hiding in Mango's Tree?", "thumb_text": "HELLO, SLOWPOKE!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is hiding in Mango's tree? Something green and furry is hanging way up high, and Mango the spider monkey wants to say hello. "
                      "She calls, she waves, she waits with a yummy fruit... but it does not come down! Then Mango has her very own idea. A gentle "
                      "jungle adventure for ages 2-6 about patience and making a new friend, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a sloth is one of the slowest animals in the world, that a sloth spends most of its time in the trees hanging "
                      "upside down, and that tiny green plants called algae can grow on a sloth's fur and help it hide in the leaves.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (why are sloths so slow); National Geographic (three-toed sloths); "
                      "San Diego Zoo Wildlife Alliance (two-toed sloth); National Geographic Kids (sloth)."),
      "tags": ["sloth for kids", "sloth cartoon", "slow animals", "spider monkey", "monkey for kids", "jungle animals for kids", "rainforest for kids",
               "making friends story", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

MA = lambda x, y, s=.56, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
SL = lambda x, y, s=.62, f=False: ("sunny", "sloth", x, y, s, f)
SX = 760                       # where Sunny hangs on the big branch in "mangotree"
SY = A.BR_TOP(SX) + 16
TX, TY = 1260, 432             # where Sunny hangs under the branch in "treetop"
STAGES = {
    "mangotree": [SL(SX, SY), MA(1240, 930), MI(1000, 560)],
    "jungle_path": [MA(760, 930), MI(1100, 520)],
    "figtree": [MA(820, 420, .62), MI(1460, 290)],
    "treetop": [MA(700, 420, .62), SL(TX, TY, .72), MI(1640, 300)],
    "zoo_eve": [MA(760, 940), MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MC = lambda place, w=760, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)          # Mango's face
SC = lambda place, w=760, dx=-60, dy=20, stage=None: C(place, "sunny", "head", w, dx, dy, stage=stage)         # Sunny's face (room on the left for words)
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

ASLEEP = ("to", 0, "#{p}sunny-shut, #{p}sunny-zz", {"opacity": 1, "duration": .01}, "")
ZZ = lambda at=0.2, n=7: ("fromto", at, "#{p}sunny-zz", {"y": 12}, {"y": -24, "duration": 1.25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the z's float")
WAKE = lambda at: ("to", at, "#{p}sunny-shut, #{p}sunny-zz", {"opacity": 0, "duration": .5}, "Sunny opens her eyes")
SLOWARM = lambda at, deg=34, d=2.6: ("to", at, "#{p}sunny-arm", {"rotation": deg, "svgOrigin": "120 104", "duration": d, "ease": "sine.inOut"}, "Sunny moves one arm, very slowly")
SWAVE = lambda at, n=3: ("to", at, "#{p}sunny-arm", {"rotation": 46, "svgOrigin": "120 104", "duration": 1.1, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Sunny waves, slowly")
TAIL = lambda at, n=5: ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
WAVE = lambda at, n=9: ("to", at, "#{p}mango-ar", {"rotation": -125, "svgOrigin": "58 -206", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango waves")
SWAY = lambda at, n=5: ("to", at, "#{p}lf", {"rotation": 4, "svgOrigin": "0 0", "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the leaves sway")
LEAVES = lambda x=SX + 150, y=SY - 10, s=.8: prop("lf", A.leafscreen, x, y, s)
FRUIT = lambda name, x, y, s=.3, hidden=False: prop(name, A26.goldfruit, x, y, s, hidden)
BULB = prop("bulb", A13.think_bulb, 1000, 230, .5, True)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E5:1 G4:1 C5:1 E5:1 D5:1 B4:1 G4:1", "rest": 1},      # slow and gentle, step by step (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # hello Sunny, hello friend (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Slow and gentle, step by step, up the tree I go! Hello, Sunny! Hello, friend! We take it nice and slow!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: something green and furry in Mango's tree
    S("mangotree", (820, 330, 1100), "Who is hiding in Mango's tree? Look! Something green and furry, way up high!", beat="hook", tag="hook: the green furry thing",
      cam2=(840, 340, 1000), actors=[SL(SX, SY), MA(1240, 930), MI(1500, 240)], props=[LEAVES()],
      fx=[ASLEEP, ZZ(0.2, 7), SWAY(0.1, 7), ("face", 0.02, "mango", "wow"), ("arm", "w:Look!", "mango", "l", 105), ("hop", "w:furry,", "mango"),
          ("fly", 0.3, "milo", 1180, 300, 3.0), ("word", 0.3, "?", {"x": 1250, "y": 480, "size": 150, "cls": "sun", "hold": 4.5})],
      words=[("w:Who", "WHO IS IT?", .3, .2, .62, "sun"), ("w:green", "GREEN AND FURRY!", .72, .64, .5, "pill")]),
    S("mangotree", (900, 420, 1500), "Is it a leaf, or an animal?", q=True, beat="hook", tag="question: leaf or animal", pause=3.2,
      cam2=(900, 460, 1830), hide=["milo", "mango"], props=[LEAVES()], fx=[ASLEEP, ZZ(0.2, 5), SWAY(0.1, 5), ("signs", "w:leaf,", ["LEAF", "ANIMAL"], 1, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Mango wants to meet it and be friends
    S("jungle_path", WIDE, "Hello, I'm Milo! And this is Mango, the spider monkey. We are going to Mango's favourite tree!", trans="iris", beat="goal", tag="Milo and Mango in the jungle",
      cam2=(960, 560, 1800), actors=[MA(260, 930), MI(560, 480)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.3, "mango", 520, 3.6), ("fly", "w:Mango,", "milo", 1100, 460, 2.0), ("hop", "w:favourite", "mango"), TAIL("w:spider", 5)],
      words=[("w:Mango,", "MANGO", .4, .5, .62, "pill"), ("w:favourite", "MY FAVOURITE TREE!", .5, .14, .55, "sun")]),
    S("mangotree", WIDE, "But today, there is someone new in Mango's tree. Way up on the big branch!", trans="iris", beat="goal", tag="someone new in the tree",
      cam2=(960, 520, 1800), actors=[SL(SX, SY), MA(1820, 930), MI(1900, 420)], props=[LEAVES()],
      fx=[ASLEEP, ZZ(0.2, 7), SWAY(0.1, 7), ("walk", 0.3, "mango", -560, 3.2), ("fly", "w:someone", "milo", 1100, 520, 2.0), ("face", "w:new", "mango", "wow")],
      words=[("w:new", "SOMEONE NEW!", .3, .14, .6, "sun"), ("w:branch!", "UP HIGH!", .66, .14, .6, "pill")]),
    S("mangotree", MC("mangotree", 820), "Someone green, and furry! I want to say hello, and be friends!", who="mango", beat="goal", tag="Mango: I want to be friends",
      hide=["milo", "sunny"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:hello,", "mango", "l", 105), ("arm", "w:hello,", "mango", "r", -105),
                                  ("arm", "w:friends!", "mango", "l", 0), ("arm", "w:friends!", "mango", "r", 0), ("hop", "w:friends!", "mango")],
      words=[("w:hello,", "HELLO!", .24, .2, .8, "sun"), ("w:friends!", "BE FRIENDS!", .76, .3, .66, "pill")]),
    S("mangotree", (820, 330, 1000), "Is it a big leaf? No! A leaf is not furry. Is it a coconut? No! A coconut is not green!", beat="goal", tag="not a leaf, not a coconut",
      cam2=(820, 340, 1100), hide=["milo", "mango"], props=[LEAVES()],
      fx=[ASLEEP, ZZ(0.2, 9), SWAY(0.1, 9)],
      words=[("w:furry.", "NOT A LEAF!", .28, .16, .62, "pill"), ("w:green!", "NOT A COCONUT!", .28, .3, .56, "sun")]),
    S("mangotree", (1240, 640, 1300), "Can you look up high, like Mango? Hands over your eyes, and look, look, look!", q=True, beat="goal", tag="copy me: look up high", pause=3.0,
      cam2=(1240, 650, 1600), hide=["sunny"], actors=[MA(1240, 930), MI(900, 600)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hands", "mango", "r", -105), ("arm", "w:look,", "mango", "l", 105), ("fly", "w:look,:2", "milo", 960, 480, 1.4), ("hop", "wait:0.6", "mango"), ("fly", "wait:1.6", "milo", 880, 620, 1.0)],
      words=[("w:look,", "LOOK UP!", .74, .16, .7, "sun"), ("wait:0.4", "YOUR TURN!", .74, .32, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: Mango calls hello: no answer
    S("mangotree", (1180, 660, 1300), "Mango calls up to it, nice and loud. Hello! Hello, up there!", trans="iris", beat="obstacle1", tag="Mango calls hello",
      cam2=(1180, 660, 1200), hide=["sunny"], actors=[MA(1240, 930), MI(1500, 560)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:calls", "mango", "l", 130), ("arm", "w:calls", "mango", "r", -130), ("hop", "w:Hello!", "mango"), ("hop", "w:there!", "mango"), ("fly", "w:loud.", "milo", 1520, 500, 1.2)],
      words=[("w:Hello!", "HELLO!", .3, .16, .8, "sun"), ("w:there!", "UP THERE!", .3, .32, .66, "pill")]),
    S("mangotree", (780, 320, 900), "But the green, furry thing does not answer. It does not move, at all.", beat="obstacle1", tag="no answer",
      cam2=(780, 330, 820), hide=["milo", "mango"], props=[LEAVES()], fx=[ASLEEP, ZZ(0.2, 7), SWAY(0.1, 7)],
      words=[("w:answer.", "NO ANSWER...", .28, .16, .66, "pill"), ("w:all.", "NOT MOVING!", .28, .3, .62, "sun")]),
    S("mangotree", (960, 500, 1500), "Did it answer Mango? Yes, or no?", q=True, beat="obstacle1", tag="question: did it answer", pause=3.2,
      cam2=(960, 520, 1830), actors=[SL(SX, SY), MA(1240, 930), MI(1500, 620)], props=[LEAVES()],
      fx=[ASLEEP, ZZ(0.2, 5), SWAY(0.1, 5), ("face", 0.02, "mango", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("fly", "w:Yes,", "milo", 1560, 700, 1.6), TAIL("wait:1.2", 3)]),
    S("jungle_path", (900, 660, 1300), "Can you call, like Mango? Hands around your mouth, and call: hello!", q=True, beat="obstacle1", tag="copy me: call hello", pause=3.0,
      cam2=(900, 670, 1600), actors=[MA(760, 930), MI(1150, 620)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hands", "mango", "l", 130), ("arm", "w:Hands", "mango", "r", -130), ("hop", "w:hello!", "mango"), ("fly", "wait:0.6", "milo", 1250, 520, 1.2), ("fly", "wait:1.8", "milo", 1150, 620, 1.0)],
      words=[("w:call,", "CALL!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: they wave: it stays where it is
    S("mangotree", (1200, 640, 1400), "Milo has an idea. Let's wave! Mango waves her long arm, and Milo flaps his wings.", trans="iris", beat="obstacle2", tag="they wave",
      cam2=(1200, 650, 1300), hide=["sunny"], actors=[MA(1240, 930), MI(900, 560)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:idea.", "milo"), WAVE("w:waves", 9), ("fly", "w:flaps", "milo", 980, 480, 1.0), ("fly", "w:wings.", "milo", 900, 560, 1.0)],
      words=[("w:wave!", "LET'S WAVE!", .74, .16, .62, "sun"), ("w:flaps", "FLAP, FLAP!", .74, .3, .62, "pill")]),
    S("mangotree", (800, 360, 1100), "Wave, wave, wave! But the green thing stays, just where it is.", beat="obstacle2", tag="it stays where it is",
      cam2=(800, 370, 1000), hide=["milo", "mango"], props=[LEAVES()], fx=[ASLEEP, ZZ(0.2, 7), SWAY(0.1, 7)],
      words=[("w:Wave,", "WAVE, WAVE!", .28, .16, .6, "pill"), ("w:stays,", "STILL THERE...", .28, .3, .6, "sun")]),
    S("mangotree", MC("mangotree", 760), "It isn't coming down. Maybe it can't see us?", who="mango", beat="obstacle2", tag="Mango: maybe it can't see us",
      hide=["milo", "sunny"], fx=[("face", 0.02, "mango", "wow"), ("arm", "w:see", "mango", "l", 60), ("arm", "w:us?", "mango", "l", 0)],
      words=[("w:down.", "NOT COMING DOWN", .76, .2, .56, "pill")]),
    S("jungle_path", (900, 640, 1300), "Can you wave, big and happy? Wave, wave, wave!", q=True, beat="obstacle2", tag="copy me: wave", pause=3.0,
      cam2=(900, 650, 1600), actors=[MA(760, 930), MI(1150, 600)],
      fx=[("face", 0.02, "mango", "happy"), WAVE("w:wave,", 13), ("fly", "w:happy?", "milo", 1250, 520, 1.2), ("hop", "wait:0.6", "mango"), ("fly", "wait:1.6", "milo", 1150, 620, 1.0)],
      words=[("w:wave,", "WAVE!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: a fruit, and waiting: one arm moves a tiny bit, very slowly
    S("figtree", (980, 380, 1920), "Next, Mango fetches a yummy fruit, from the fruit tree. Maybe the green thing is hungry!", trans="iris", beat="obstacle3", tag="Mango fetches a fruit",
      cam2=(980, 400, 1800), actors=[MA(1300, 420, .62), MI(1600, 360)], props=[FRUIT("hf", 902, 310, .3, True)],
      fx=[("walk", 0.3, "mango", -480, 2.4), ("arm", "w:yummy", "mango", "r", -105), ("show", "w:yummy", "hf"), ("hop", "w:hungry!", "mango"), ("fly", "w:fruit", "milo", 1300, 340, 1.6)],
      words=[("w:fruit,", "A YUMMY FRUIT!", .26, .14, .6, "sun")]),
    S("mangotree", (1200, 640, 1300), "Mango holds up the fruit, and waits. And waits. And waits.", beat="obstacle3", tag="Mango holds up the fruit and waits",
      cam2=(1200, 640, 1200), hide=["sunny"], actors=[MA(1240, 930), MI(1480, 600)], props=[FRUIT("held", 1342, 748, .3)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", 0.02, "mango", "r", -105), ("lookat", "w:waits.", "mango", -6), ("fly", "w:waits.:2", "milo", 1520, 520, 1.2), TAIL("w:waits.:3", 5)],
      words=[("w:waits.", "WAIT...", .3, .16, .7, "pill"), ("w:waits.:2", "WAIT...", .3, .3, .7, "pill"), ("w:waits.:3", "WAIT...", .3, .44, .7, "pill")]),
    S("mangotree", (800, 330, 900), "Look! The green thing moves one arm, just a tiny bit. So, so slowly.", beat="obstacle3", tag="one arm moves, very slowly",
      cam2=(800, 340, 1000), hide=["milo", "mango"], props=[LEAVES()], fx=[ASLEEP, ZZ(0.2, 7), SLOWARM("w:moves", 30, 3.4), SLOWARM("w:slowly.", 0, 2.0)],
      words=[("w:arm,", "A TINY BIT!", .28, .16, .62, "sun"), ("w:slowly.", "SO SLOW!", .28, .3, .66, "pill")]),
    S("mangotree", (960, 480, 1500), "Is it moving fast, or slow?", q=True, beat="obstacle3", tag="question: fast or slow", pause=3.2,
      cam2=(960, 500, 1830), actors=[SL(SX, SY), MA(1240, 930), MI(1500, 620)], props=[LEAVES(), FRUIT("held", 1342, 748, .3)],
      fx=[ASLEEP, ZZ(0.2, 5), ("arm", 0.02, "mango", "r", -105), SLOWARM(0.3, 30, 3.0), ("signs", "w:fast,", ["FAST", "SLOW"], 1, "wait:1.8"), ("fly", "w:slow?", "milo", 1560, 700, 1.6)]),
    S("mangotree", (1000, 540, 1600), "But it does not come down. Not one bit.", beat="obstacle3", tag="it does not come down",
      cam2=(1000, 540, 1500), actors=[SL(SX, SY), MA(1240, 930)], hide=["milo"], props=[LEAVES(), FRUIT("held", 1342, 748, .3)],
      fx=[ASLEEP, ZZ(0.2, 5), ("arm", 0.02, "mango", "r", -105), ("face", "w:not", "mango", "sad")],
      words=[("w:down.", "NOT COMING DOWN", .6, .44, .56, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: Mango a little sad (gentle: nobody cries, Milo stays)
    S("mangotree", (1180, 700, 1300), "Mango sits down, at the foot of the tree. She called, she waved, she waited. Mango feels a little sad.", trans="iris", beat="low", tag="Mango sits, a little sad",
      cam2=(1180, 710, 1220), hide=["sunny"], actors=[MA(1300, 930), MI(1680, 640)],
      fx=[("face", 0.02, "mango", "sad"), ("to", 0.3, "#{p}mango_w", {"y": "+=10", "duration": .8}, "Mango sits down"), ("lookat", "w:called,", "mango", -8),
          ("fly", "w:waited.", "milo", 1560, 700, 1.6), ("lookat", "w:sad.", "mango", 8)],
      words=[("w:sad.", "A LITTLE SAD", .3, .14, .66, "pill")]),
    S("mangotree", MC("mangotree", 800, stage=[MA(1300, 930)]), "Maybe it doesn't want to be my friend.", who="mango", beat="low", tag="Mango: maybe not my friend",
      actors=[MA(1300, 930)], hide=["milo", "sunny"], fx=[("face", 0.02, "mango", "sad"), ("arm", "w:friend.", "mango", "l", 30)],
      words=[("w:friend.", "MAYBE NOT...", .76, .2, .66, "pill")]),
    S("mangotree", (1360, 700, 1300), "It's okay, Mango. I'm right here with you. Let's think, together. What did we see?", beat="low", tag="Milo: let's think together",
      cam2=(1360, 710, 1240), hide=["sunny"], actors=[MA(1300, 930), MI(1700, 620)],
      fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 1560, 760, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "mango", "happy"), ("hop", "w:see?", "milo")],
      words=[("w:right", "RIGHT HERE", .3, .14, .62, "sun"), ("w:think,", "LET'S THINK!", .3, .28, .58, "pill")]),
    S("mangotree", (1300, 720, 1300), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(1300, 730, 1600), hide=["sunny"], actors=[MA(1300, 930), MI(1680, 760)], fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("hop", "wait:1.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: it is slow, so go up to it, slowly and gently
    S("mangotree", MC("mangotree", 860, stage=[MA(1300, 930)]), "I know! It moves very, very slowly. It can't hurry down to me. So I will go up to it, slowly, and gently!", who="mango", beat="solution", tag="Mango's idea: go up slowly",
      actors=[MA(1300, 930)], hide=["milo", "sunny"], props=[prop("bulb", A13.think_bulb, 1500, 660, .4, True)],
      fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:slowly.", "mango", "happy"), ("arm", "w:up", "mango", "l", 105), ("arm", "w:gently!", "mango", "l", 0), TAIL("w:gently!", 5)],
      words=[("w:slowly.", "SO SLOW!", .24, .2, .7, "pill"), ("w:up", "I'LL GO UP!", .76, .64, .62, "sun")]),
    S("mangotree", (1180, 480, 1800), "Mango climbs up the tree, slowly, and gently. Step, by step, by step.", beat="solution", tag="Mango climbs up slowly",
      cam2=(1180, 380, 1800), hide=["milo"], actors=[SL(SX, SY), MA(1590, 930)], props=[LEAVES()],
      fx=[ASLEEP, ZZ(0.2, 7), ("face", 0.02, "mango", "happy"), ("to", "w:climbs", "#{p}mango_w", {"y": "-=735", "duration": 4.6, "ease": "sine.inOut"}, "Mango climbs slowly"), TAIL("w:Step,", 5)],
      words=[("w:slowly,", "SLOW...", .46, .5, .7, "pill"), ("w:Step,", "STEP BY STEP", .46, .62, .56, "sun")]),
    S("jungle_path", (900, 640, 1300), "Can you move slowly, like a sloth? Slow arms, slow legs, nice and slow!", q=True, beat="solution", tag="copy me: move slowly", pause=3.0,
      cam2=(900, 650, 1600), actors=[MA(760, 930), MI(1150, 620)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:arms,", "mango", "l", 105), ("arm", "w:arms,", "mango", "r", -105),
          ("to", "w:legs,", "#{p}mango_w", {"x": "+=60", "duration": 2.4, "ease": "sine.inOut"}, "Mango steps slowly"), ("fly", "wait:0.6", "milo", 1250, 540, 1.6), ("fly", "wait:2.0", "milo", 1150, 620, 1.0)],
      words=[("w:slowly,", "SLOW MOTION!", .26, .14, .6, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    S("treetop", (980, 400, 1920), "Up on the big branch, Mango creeps closer, and whispers. Hello, friend! I'm Mango.", trans="iris", beat="solution", tag="Mango whispers hello",
      cam2=(980, 420, 1800), actors=[MA(300, 420, .62), SL(TX, TY, .72), MI(1700, 330)],
      fx=[ASLEEP, ZZ(0.2, 9), ("walk", 0.3, "mango", 460, 4.0), ("face", "w:whispers.", "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -60), ("fly", "w:Mango.", "milo", 1660, 300, 1.2)],
      words=[("w:whispers.", "WHISPER...", .6, .18, .6, "pill"), ("w:Hello,", "HELLO, FRIEND!", .6, .31, .56, "sun")]),
    S("treetop", SC("treetop", 820), "The green thing opens its eyes, and smiles. Then it says, so, so slowly:", beat="solution", tag="Sunny opens her eyes",
      hide=["milo", "mango"], fx=[ASLEEP, ZZ(0.2, 3), WAKE("w:opens"), ("face", "w:smiles.", "sunny", "happy"), ("nod", "w:says,", "sunny")],
      words=[("w:opens", "AWAKE!", .26, .66, .7, "sun"), ("w:smiles.", "A SMILE!", .26, .8, .62, "pill")]),
    S("treetop", SC("treetop", 820), "Hello... Mango. I'm Sunny... the sloth.", who="sunny", beat="solution", tag="Sunny: I'm Sunny the sloth",
      hide=["milo", "mango"], fx=[("face", 0.02, "sunny", "happy"), SWAVE("w:Hello...", 1), ("nod", "w:sloth.", "sunny")],
      words=[("w:Sunny...", "SUNNY", .26, .66, .7, "pill"), ("w:sloth.", "A SLOTH!", .26, .8, .7, "sun")]),
    S("treetop", (980, 340, 1500), "Who was hiding in Mango's tree? A sloth, or a bird?", q=True, beat="solution", tag="question: sloth or bird", pause=3.2,
      cam2=(980, 360, 1830), actors=[MA(760, 420, .62), SL(TX, TY, .72), MI(1640, 300)],
      fx=[("face", 0.02, "sunny", "happy"), ("face", 0.02, "mango", "happy"), ("signs", "w:sloth,", ["SLOTH", "BIRD"], 0, "wait:1.8"), TAIL("wait:1.0", 3), ("fly", "w:bird?", "milo", 1640, 760, 1.4)]),
    S("paper", (960, 540, 1560), "A sloth is one of the slowest animals in the world. It moves very, very slowly!", beat="fact", tag="fact: one of the slowest animals",
      cam2=(960, 550, 1460), props=[prop("sb", A.slowboard, 960, 640, .9)],
      fx=[("to", "w:moves", "#{p}sbs-arm", {"rotation": 30, "svgOrigin": "120 104", "duration": 3.0, "ease": "sine.inOut"}, "the board sloth reaches, slowly")],
      words=[("w:slowest", "SO SLOW!", .3, .14, .7, "sun"), ("w:moves", "VERY, VERY SLOWLY", .62, .26, .5, "pill")]),
    S("paper", (960, 600, 1300), "How does a sloth move? Very fast, or very slowly?", q=True, beat="fact", tag="question: fast or slowly", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.slowboard, 960, 760, .75)], fx=[("signs", "w:fast,", ["FAST", "SLOWLY"], 1, "wait:1.8")]),
    S("treetop", SC("treetop", 860), "I was... having... a nap. A sloth sleeps a lot!", who="sunny", beat="solution", tag="Sunny: I was having a nap",
      hide=["milo", "mango"], fx=[("face", 0.02, "sunny", "happy"), ("to", "w:nap.", "#{p}sunny-shut", {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 1, "repeatDelay": .6}, "Sunny shows a sleepy blink"), ("nod", "w:lot!", "sunny")],
      words=[("w:nap.", "A NAP!", .26, .66, .7, "pill"), ("w:lot!", "SLEEPS A LOT!", .26, .8, .6, "sun")]),
    S("paper_blue", (960, 540, 1560), "A sloth spends most of its time in the trees, hanging upside down. It even sleeps upside down!", beat="fact", tag="fact: upside down in the trees",
      cam2=(960, 550, 1460), props=[prop("ub", A.upsideboard, 960, 560, .9)],
      fx=[("fromto", "w:sleeps", "#{p}ubs-zz", {"y": 10}, {"y": -20, "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the z's float")],
      words=[("w:trees,", "IN THE TREES", .5, .14, .6, "sun"), ("w:upside", "UPSIDE DOWN!", .5, .82, .6, "pill")]),
    S("paper_blue", (960, 600, 1300), "Where does a sloth spend most of its time? In the trees, or in the water?", q=True, beat="fact", tag="question: trees or water", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ub", A.upsideboard, 960, 700, .75)], fx=[("signs", "w:trees,", ["TREES", "WATER"], 0, "wait:1.8")]),
    S("paper_pink", (960, 540, 1560), "And why is Sunny's fur green? Tiny green plants, called algae, can grow on a sloth's fur. The green helps it hide in the leaves!", beat="fact", tag="fact: algae on the fur",
      cam2=(960, 550, 1460), props=[prop("fb", A.furboard, 1000, 580, .9)],
      fx=[("fromto", "w:algae,", "#{p}fb-lens", {"scale": .6, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": .6, "ease": "back.out"}, "the magnifier shows the tiny plants")],
      words=[("w:green?", "GREEN FUR?", .26, .14, .6, "sun"), ("w:algae,", "TINY PLANTS!", .74, .14, .6, "pill")]),
    S("paper_pink", (960, 600, 1300), "What makes a sloth's fur green? Tiny plants, or green paint?", q=True, beat="fact", tag="question: plants or paint", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fb", A.furboard, 1000, 720, .72)], fx=[("signs", "w:plants,", ["PLANTS", "PAINT"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ WARM ENDING: Mango shares the fruit; friends
    S("treetop", (1000, 380, 1300), "Mango shares her yummy fruit. And Sunny takes a slow, slow bite. Yum!", beat="ending", tag="Mango shares the fruit, Sunny bites",
      cam2=(1000, 390, 1200), hide=["milo"], actors=[MA(820, 420, .62), SL(TX - 60, TY, .72)], props=[FRUIT("gift", 960, 300, .3)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("arm", 0.02, "mango", "r", -100),
          ("to", "w:shares", "#{p}gift_w", {"x": 1180, "y": 470, "duration": 2.0, "ease": "sine.inOut"}, "the fruit goes to Sunny"), ("nod", "w:bite.", "sunny"),
          ("to", "w:Yum!", "#{p}gift_w", {"scale": .8, "duration": .3, "transformOrigin": "50% 50%"}, "a bite")],
      words=[("w:shares", "SHARING!", .72, .14, .7, "sun"), ("w:bite.", "A SLOW BITE", .72, .28, .58, "pill")]),
    S("treetop", SC("treetop", 860, stage=[SL(TX - 60, TY, .72)]), "Thank you... Mango. Let's be... friends!", who="sunny", beat="ending", tag="Sunny: let's be friends",
      actors=[SL(TX - 60, TY, .72)], hide=["milo", "mango"], fx=[("face", 0.02, "sunny", "happy"), SWAVE("w:Thank", 1), ("nod", "w:friends!", "sunny")],
      words=[("w:Thank", "THANK YOU!", .26, .66, .66, "sun"), ("w:friends!", "FRIENDS!", .26, .8, .7, "pill")]),
    S("treetop", MC("treetop", 820, stage=[MA(820, 420, .62)]), "Hooray! I have a new friend! Slow and gentle was the best way!", who="mango", beat="ending", tag="Mango: a new friend",
      actors=[MA(820, 420, .62)], hide=["milo", "sunny"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hooray!", "mango", "l", 105), ("arm", "w:Hooray!", "mango", "r", -105), ("hop", "w:friend!", "mango"),
                                                               ("arm", "w:best", "mango", "l", 0), ("arm", "w:best", "mango", "r", 0)],
      words=[("w:Hooray!", "HOORAY!", .24, .2, .8, "sun"), ("w:best", "THE BEST WAY!", .76, .3, .6, "pill")]),
    S("treetop", (1000, 360, 1500), "Can you take a slow, slow bite, like Sunny? Yum, yummy!", q=True, beat="ending", tag="copy me: a slow bite", pause=3.0,
      cam2=(1000, 380, 1800), actors=[MA(820, 420, .62), SL(TX - 60, TY, .72), MI(1500, 760)], props=[FRUIT("gift", 1180, 470, .24)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("nod", "w:bite,", "sunny"), ("hop", "w:yummy!", "mango"), ("fly", "wait:0.6", "milo", 1400, 700, 1.2), ("fly", "wait:1.8", "milo", 1500, 760, 1.0), SWAVE("wait:0.8", 1)],
      words=[("w:slow,", "SLOW BITE!", .72, .14, .7, "sun"), ("wait:0.4", "YOUR TURN!", .72, .28, .66, "pill")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("treetop", MC("treetop", 860, stage=[MA(820, 420, .62)]), RHYME, who="mango", beat="ending", tag="the slow rhyme",
      actors=[MA(820, 420, .62)], hide=["milo", "sunny"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Slow", "mango", "l", 60), ("arm", "w:up", "mango", "l", 105), ("arm", "w:Hello,", "mango", "l", 0),
                                                               WAVE("w:Hello,", 5), TAIL("w:slow!", 5)],
      words=[("w:Slow", "SLOW AND GENTLE", .76, .16, .5, "pill"), ("w:up", "UP THE TREE!", .76, .3, .56, "pill"), ("w:Hello,", "HELLO, SUNNY!", .24, .2, .56, "sun")]),
    S("treetop", (1000, 360, 1800), who="", sing=SING_PLAY, beat="song", tag="song: slow and gentle tune", cam2=(1000, 380, 1400),
      actors=[MA(820, 420, .62), SL(TX - 60, TY, .72), MI(480, 300)], props=[FRUIT("gift", 1180, 470, .24)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), TAIL(TB(1), 5), ("fly", TB(2), "milo", 420, 240, 2.0), SWAVE(TB(4), 1),
          ("hop", TB(6), "mango"), ("fly", TB(8), "milo", 560, 300, 2.0), ("nod", TB(10), "sunny"), ("hop", TB(12), "mango"),
          ("word", TB(0), "SLOW AND GENTLE!", {"x": 1240, "y": 110, "size": 64, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "HELLO, FRIEND!", .34, .78, .56, "pill")]),
    S("treetop", MB("treetop", 820, stage=[MI(1640, 300)]), "Mango, you made a new friend. And slow and gentle was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(1640, 300)], hide=["mango", "sunny"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:friend.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .24, .2, .7, "sun")]),
    S("treetop", (1000, 350, 1500), "Do you remember? How did Mango climb up? Fast, or slow and gentle?", q=True, beat="ending", tag="question: fast or slow and gentle", pause=3.2,
      cam2=(1000, 370, 1830), actors=[MA(820, 420, .62), SL(TX - 60, TY, .72), MI(1500, 760)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Fast,", ["FAST", "SLOW"], 1, "wait:1.8"), TAIL("wait:1.0", 3), ("fly", "w:gentle?", "milo", 1600, 700, 1.4)]),
    S("paper_pink", (960, 600, 1300), "And what grows on a sloth's fur? Tiny green plants, or flowers?", q=True, beat="ending", tag="question: plants or flowers", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fb", A.furboard, 1000, 720, .72)], fx=[("signs", "w:plants,", ["PLANTS", "FLOWERS"], 0, "wait:1.8")]),
    S("mangotree", (1000, 330, 1800), RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(1000, 340, 1650),
      actors=[SL(SX, SY), MA(1020, A.BR_TOP(1020) - 6, .56), MI(1500, 620)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("hop", "w:Slow", "milo"), TAIL("w:step,", 5), ("fly", "w:up", "milo", 1400, 440, 1.6), SWAVE("w:Hello,", 1),
          ("hop", "w:friend!", "mango")],
      words=[("w:Slow", "SLOW AND GENTLE", .3, .78, .5, "pill"), ("w:up", "UP THE TREE!", .7, .78, .5, "pill"), ("w:Hello,", "HELLO, SUNNY!", .78, .12, .56, "sun")]),
    S("mangotree", (980, 330, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(980, 350, 1850),
      actors=[SL(SX, SY), MA(1020, A.BR_TOP(1020) - 6, .56), MI(1400, 560)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("hop", 0.4, "mango"), ("fly", 1.0, "milo", 1300, 420, 1.4), SWAVE(1.2, 1), TAIL(1.6, 3)],
      words=[(TB(3), "FRIENDS!", .5, .78, .8, "sun")]),
    S("mangotree", (1000, 300, 1500), "What a sleepy, slow, new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 300, 1560), actors=[SL(SX, SY), MA(1020, A.BR_TOP(1020) - 6, .56), MI(1330, 340)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("hop", "w:sleepy,", "milo"), SWAVE("w:See", 1), ("arm", "w:friends!", "mango", "r", -105)],
      words=[("w:sleepy,", "A NEW FRIEND!", .3, .76, .6, "sun"), ("w:See", "SEE YOU SOON!", .7, .76, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out and he flies (structure behind him: the zoo gate)
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, trans="iris", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], hide=["mango"], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: a sleepy sloth hanging in the tree, Mango peeking up; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep32": {"place": "mangotree", "cam": (900, 380, 1300),
                "actors": [("sloth", 740, SY, 1.15, False, ""), ("monkey", 1360, 930, .7, False, "gsap.set('#P-al',{rotation:150,svgOrigin:'-58 -206'});")],
                "props": [],
                "words": [("HELLO, SLOWPOKE!", 900, 140, 120, "sun", -4)]},
}
