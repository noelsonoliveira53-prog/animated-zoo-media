"""za_ep18 - Milo's Zoo Adventures: "Why Do Sheep Get a Haircut?" (theme title "Clover and the Woolly Haircut"; cartoon adventure, the 3D
music-and-sync process: "beat"). Farm week, adventure 2: the second story with Clover the lamb.
It is a hot, sunny day and haircut day on the farm. Clover loves her soft, fluffy coat and wants to stay cool WITHOUT a haircut. She tucks in
by the hay bales (warm and stuffy), lies in a big tree's shade (the sun moves, the shade moves, she follows it round, still warm), drinks at
the water trough (cool water, but a drink can not take off a woolly coat). Low moment: she sits in the grass, hot and a little sad: "I want to
be cool, but I do not want to lose my soft wool" (never crying; Milo stays with her). Then Mama comes out of the barn after her own haircut,
cool, light and happy; it did not hurt and her wool grows back; her cut wool is a big soft pile that will become yarn. Clover has her own idea:
her wool grows back, so she can be cool now and fluffy later. She chooses a little haircut herself (off screen, Mama with her), comes out cool and
bouncy, the rhyme is said, the tune is played on instruments, and the yarn from her wool becomes a little scarf for Milo.
Nobody is hurt, lost, crying or trapped; nobody is in danger: the heat is only "warm and puffy", and the haircut is never shown (no tool on screen).

FACTS, read at the source on Nov 28 2026, about 3:35 PM ET by the session's clock (each page fetched by the session's page reader, which quoted these sentences verbatim):
 [AWC] American Wool Council (American Sheep Industry Association), "Why sheep don't shrink when it rains and answers to other questions about
       wool", sheepusa.org/wp-content/uploads/2022/06/Whysheepdontshrink-1.pdf
   "Domestic sheep with wool require annual harvesting called shearing."   "Shearing generally takes place in the spring when the temperature is warmer."
   "Wool is a continually growing fiber on the animal during its lifetime."
   "the sheep does not "feel" anything when the wool is sheared" ... "similar to when humans have their hair cut or a manicure."
   "And they have adequate wool growth to keep the animal cool and avoid sunburned sheep in the summer."
   "When spun into yarn, the wool fibers come in close contact with each other."
 [BKS] Britannica Kids (Students), "sheep", kids.britannica.com/students/article/sheep/277023
   "Sheep that are raised for their wool are usually shorn of their fleece each spring."   "They also give wool for cloth."
 [BKW] Britannica Kids (Students), "wool", kids.britannica.com/students/article/277788
   "Wool from live sheep is called fleece."   "after which two, three, or four strands are twisted into yarn"
   "Very soft lamb's wool is made into fine sweaters."
 Said as facts in the film (three fact boards, questions, recap): sheep with lots of wool get a haircut about once a year, in the spring, when
 it gets warm [AWC, BKS]; the haircut does not hurt, it is like when you get your hair cut, and the wool grows back [AWC]; the wool is twisted
 into yarn, and yarn can be made into warm sweaters [BKW, AWC].
 NOT said as facts: the tools, who cuts the wool, how long it takes, how old a lamb is at its first haircut (a lamb's haircut is THIS story),
 that the trough or the shade cools a sheep, that sheep get too hot without a haircut (the story says Clover "feels warm"; the heat-stroke
 sentence of [AWC] is not used for little children). The rhyme, the tune and the scarf are this story.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13
import art_za_ep16 as A16
import art_za_ep18 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep18", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "mama": {"voice": "af_sarah", "speed": .85, "gain": .95}},
      "title": "Why Do Sheep Get a Haircut?", "thumb_text": "SO FLUFFY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Why do sheep get a haircut? It is a hot, sunny day on the farm, and it is haircut day for the big sheep. But little Clover the lamb "
                      "loves her soft, fluffy coat! She tries the hay bales, the shade of a big tree and the cool water trough... and she is still so warm. "
                      "Then Mama comes out of the barn, and Clover has her very own idea. A gentle farm adventure for ages 2-6 about trying something "
                      "new, with questions to answer, a count-along, moves to copy and a little tune.\n"
                      "Kids see that sheep with lots of wool get a haircut about once a year, in the spring, that the haircut does not hurt and the wool "
                      "grows back, and that wool is twisted into yarn for warm sweaters.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAmerican Wool Council (American Sheep Industry Association), questions about wool; "
                      "Britannica Kids (sheep; wool)."),
      "tags": ["sheep for kids", "lamb for kids", "farm animals for kids", "farm story for kids", "sheep haircut", "where does wool come from",
               "wool for kids", "animal stories for kids", "trying something new", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y, s=.52, f=False: ("clover", "lamb", x, y, s, f)
CLS = lambda x, y, s=.52, f=False: ("clover", "lamb_shorn", x, y, s, f)       # Clover after her haircut
MA = lambda x, y, s=.74, f=False: ("mama", "sheep_mama", x, y, s, f)
MAS = lambda x, y, s=.74, f=False: ("mama", "sheep_mama_shorn", x, y, s, f)    # Mama after her haircut
WO = lambda x, y, s=.6, f=False: ("woolly", "sheep_woolly", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "farm": [CL(520, 935), MA(1200, 935, f=True), MI(300, 500)],
    "hayyard": [CL(860, 940), MI(1420, 560)],
    "bigtree": [CL(620, 945), MI(1400, 520)],
    "trough": [CL(760, 945), MI(380, 560)],
    "barn_day": [CL(560, 940), MAS(1180, 935, f=True), MI(860, 560)],
    "meadow": [CLS(640, 940), MAS(1160, 935, f=True), MI(380, 520)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=880, dx=120, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words in front of her
MH = lambda place, w=980, dx=-110, dy=20, stage=None: C(place, "mama", "head", w, dx, dy, stage=stage)        # Mama (she faces left): her face on the right, words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo: low in the frame, under the signs
SOLO = ["milo", "mama", "woolly"]                                                                               # hidden in Clover's close-ups

# ---- it is hot: three wavy lines over Clover's head (a lamb at scale .52 standing at x, y: the top of her head is at x + 115, y - 245)
HEAT = lambda x, y, hidden=False, n="ht": prop(n, A.heat, x + 110, y - 270, .62, hidden)
WAVE = lambda at, n="ht", r=11: ("to", at, "#{p}%s_w" % n, {"y": "-=14", "duration": .45, "yoyo": True, "repeat": r, "ease": "sine.inOut"}, "the heat lines wave")
PUFF = lambda at, who="clover", n=5: ("to", at, "#{p}%s" % who, {"scale": 1.05, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s puffs" % who)
BOUNCE = lambda at, who="clover", n=9: ("to", at, "#{p}%s" % who, {"y": "-=46", "duration": .26, "yoyo": True, "repeat": n, "ease": "sine.out"}, "%s bounces" % who)
DRINK = lambda at, who="clover": ("lookat", at, who, 38)
UP = lambda at, who: ("lookat", at, who, 0)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_CUT = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 G4:1 C5:1 B4:1 D5:1 G4:1", "rest": 1},      # snip, snip, cool and light (C bar, G bar)
                                {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # my wool grows back, soft and white (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
CNT3 = 0.54                                      # seconds from "One" to "three" (set from the timing file)

FARM_HOT = [CL(560, 935), MA(1180, 935, f=True)]
SHADE0, SHADE1 = (700, 955), (1260, 955)          # the tree's shade at first, and after the sun moved
BARN_IN = [CL(560, 940), MA(1180, 935, f=True), MI(860, 560)]     # before the haircut: Mama still fluffy
BARN_OUT = [CL(520, 940), MAS(1220, 935, f=True), MI(860, 560)]   # Mama after her haircut
MILO_E = MI(760, 430)                                            # Milo in the ending shots on the farm
SCARF = lambda hidden=False: prop("sc", A.scarf, P("farm", "milo", "body", stage=[MILO_E])[0] + 170, P("farm", "milo", "body", stage=[MILO_E])[1] + 60, .45, hidden)
WOOL = lambda x=1600, y=965, s=.85: prop("wp", A.woolpile, x, y, s)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise (first 5 seconds): a very fluffy lamb on a very hot day
    S("farm", (900, 640, 1500), "Why do sheep get a haircut? Look at Clover! Her wool is so fluffy, and the sun is so hot!", beat="hook",
      tag="hook: fluffy Clover on a hot day", cam2=(900, 650, 1400), actors=FARM_HOT, props=[HEAT(560, 935), prop("hm", A.heat, 1016, 570, .75)],
      fx=[("face", 0.02, "clover", "wow"), WAVE(0.0), WAVE(0.0, "hm"), ("hop", "w:Look", "clover"), PUFF("w:hot!"), ("nod", "w:fluffy,", "mama")],
      words=[("w:haircut?", "A HAIRCUT?", .42, .2, .85, "sun"), ("w:hot!", "SO HOT!", .77, .14, .8, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: haircut day; Clover wants to stay cool and keep her wool
    S("farm", WIDE, "Hello, I'm Milo! Today I am visiting Clover the lamb, on the sunny farm. Phew, it is warm!", trans="iris", beat="goal", tag="the farm: Milo, Clover, Mama",
      cam2=(960, 570, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Clover", "clover"), ("nod", "w:farm.", "mama"), ("face", "w:Phew,", "milo", "wow")],
      words=[("w:Clover", "CLOVER", .3, .57, .62, "pill"), ("w:warm!", "SO WARM!", .62, .12, .7, "sun")]),
    S("farm", MH("farm"), "It is haircut day, little one! The big sheep get their wool cut, in the barn.", who="mama", beat="goal", tag="Mama: it is haircut day",
      hide=["clover", "milo"], fx=[("face", 0.02, "mama", "happy"), ("nod", "w:haircut", "mama"), ("lookat", "w:barn.", "mama", -8)],
      words=[("w:haircut", "HAIRCUT DAY!", .3, .26, .66, "sun"), ("w:barn.", "IN THE BARN", .3, .42, .6, "pill")]),
    S("farm", CH("farm"), "A haircut? Not me! I love my soft, fluffy coat!", who="clover", beat="goal", tag="Clover: not me, I love my coat",
      hide=SOLO, fx=[("face", 0.02, "clover", "wow"), ("nod", "w:Not", "clover"), ("face", "w:love", "clover", "happy"), ("nod", "w:fluffy,", "clover")],
      words=[("w:Not", "NOT ME!", .74, .22, .85, "pill"), ("w:soft,", "SOFT AND FLUFFY", .72, .4, .6, "sun")]),
    S("farm", (860, 660, 1300), "I will find a cool place, all by myself. Then I can keep my wool!", who="clover", beat="goal", tag="Clover: I will find a cool place",
      cam2=(860, 670, 1240), hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:cool", "clover"), ("nod", "w:keep", "clover"), ("face", "w:wool!", "mama", "happy")],
      words=[("w:cool", "A COOL PLACE!", .5, .14, .8, "sun")]),
    S("farm", (800, 700, 1500), "What does Clover want to keep? Her wool, or her hat?", q=True, beat="goal", tag="question: wool or hat", pause=3.2,
      cam2=(800, 710, 1420), actors=[CL(520, 935), MI(1100, 800)], fx=[("face", 0.02, "clover", "happy"), ("hop", 0.5, "clover"), ("signs", "w:wool,", ["WOOL", "HAT"], 0, "wait:1.8")]),
    S("paper", (960, 520, 1560), "Sheep with lots of wool get a haircut, about once a year. In the spring, when it gets warm.", beat="fact", tag="fact: a haircut once a year, in spring",
      cam2=(960, 530, 1480), actors=[MA(560, 820, .7), MAS(1300, 820, .7, f=True)],
      fx=[("nod", "w:wool", "mama"), ("hop", "w:once", "mama"), ("word", "w:spring,", "SPRING", {"x": 960, "y": 330, "size": 70, "cls": "pill"})],
      words=[("w:once", "ONCE A YEAR", .5, .12, .7, "sun")]),
    S("paper", (960, 560, 1560), "How often do sheep get a haircut? Once a year, or every day?", q=True, beat="fact", tag="question: once a year or every day", pause=3.2,
      cam2=(960, 570, 1500), actors=[MA(960, 860, .62)], fx=[("nod", 0.4, "mama"), ("signs", "w:Once", ["ONCE A YEAR", "EVERY DAY"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: by the hay bales (warm and stuffy)
    S("hayyard", WIDE, "First, Clover squeezes in by the big hay bales. Shh! Nobody will see her here.", trans="iris", beat="obstacle1", tag="the hay bales: Clover tucks in",
      cam2=(990, 560, 1800), actors=[CL(1300, 940, f=True), MI(1420, 560)], fx=[("walk", 0.2, "clover", -440, 2.6), ("face", 0.02, "clover", "happy"), ("hop", "w:Shh!", "milo")],
      words=[("w:hay", "THE HAY BALES", .62, .12, .66, "sun"), ("w:Shh!", "SHH!", .46, .32, .8, "pill")]),
    S("hayyard", CH("hayyard", stage=[CL(860, 940, f=True)]), "Oh my. It is so warm and stuffy back here!", who="clover", beat="obstacle1", tag="Clover: warm and stuffy",
      actors=[CL(860, 940, f=True)], props=[HEAT(860 - 220, 940)], fx=[("face", 0.02, "clover", "wow"), WAVE(0.0), PUFF("w:stuffy")],
      words=[("w:stuffy", "STUFFY!", .26, .26, .85, "pill")]),
    S("hayyard", (900, 640, 1400), "The hay is warm, and Clover's wool is warm. Puff, puff, puff!", beat="obstacle1", tag="the hay is warm, the wool is warm",
      cam2=(900, 650, 1320), actors=[CL(860, 940, f=True), MI(1300, 600)], props=[HEAT(860 - 220, 940)],
      fx=[("face", 0.02, "clover", "wow"), WAVE(0.0), ("nod", "w:hay", "clover"), PUFF("w:Puff,", n=7)],
      words=[("w:warm,", "WARM!", .2, .3, .8, "sun"), ("w:Puff,", "PUFF, PUFF!", .5, .12, .75, "pill")]),
    S("hayyard", (860, 700, 1300), "Can you puff, like Clover? Puff, puff, puff!", q=True, beat="obstacle1", tag="copy me: puff", pause=3.0, cam2=(860, 710, 1220),
      actors=[CL(860, 940, f=True)], props=[HEAT(860 - 220, 940)], fx=[("face", 0.02, "clover", "wow"), WAVE(0.0, r=17), PUFF("w:Puff,", n=13)],
      words=[("w:Puff,", "PUFF, PUFF, PUFF!", .5, .12, .78, "sun"), ("wait:0.4", "YOUR TURN!", .5, .27, .7, "pill")]),
    S("hayyard", (900, 700, 1400), "Is Clover cool, by the hay? Yes, or no?", q=True, beat="obstacle1", tag="question: cool by the hay", pause=3.2, cam2=(900, 710, 1340),
      actors=[CL(860, 940, f=True)], props=[HEAT(860 - 220, 940)], fx=[("face", 0.02, "clover", "sad"), WAVE(0.0, r=17), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    S("hayyard", CH("hayyard", stage=[CL(860, 940, f=True)]), "This is not cool at all. I need a new idea.", who="clover", beat="obstacle1", tag="Clover: I need a new idea",
      actors=[CL(860, 940, f=True)], fx=[("face", 0.02, "clover", "sad"), ("nod", "w:not", "clover"), ("face", "w:new", "clover", "happy")],
      words=[("w:new", "A NEW IDEA", .72, .2, .8, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the big tree's shade (the sun moves, the shade moves)
    S("bigtree", WIDE, "Next, Clover finds a big tree. Under it, there is a cool shade.", trans="iris", beat="obstacle2", tag="the big tree and its shade",
      cam2=(990, 560, 1800), actors=[CL(160, 945), MI(1400, 520)], props=[prop("sd", A.shade, *SHADE0)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", 460, 2.8), ("hop", "w:shade.", "clover")],
      words=[("w:tree.", "A BIG TREE", .62, .12, .66, "sun"), ("w:shade.", "SHADE!", .3, .5, .8, "pill")]),
    S("bigtree", CH("bigtree"), "Ahh! Shade! This is much better.", who="clover", beat="obstacle2", tag="Clover: ahh, shade",
      hide=SOLO, props=[prop("sd", A.shade, *SHADE0)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Shade!", "clover"), ("nod", "w:better.", "clover")],
      words=[("w:better.", "MUCH BETTER!", .74, .26, .75, "sun")]),
    S("bigtree", (960, 620, 1840), "But the sun moves across the sky. And the shade moves too! Clover follows it, round the tree.", beat="obstacle2", tag="the shade moves, Clover follows",
      cam2=(980, 630, 1780), props=[prop("sd", A.shade, *SHADE0)],
      fx=[("face", 0.02, "clover", "wow"), ("to", "w:shade", "#{p}sd_w", {"x": SHADE1[0] - SHADE0[0], "duration": 3.4, "ease": "sine.inOut"}, "the shade slides"),
          ("walk", "w:follows", "clover", 560, 2.8), ("fly", "w:sun", "milo", 1560, 420, 1.6)],
      words=[("w:moves", "THE SHADE MOVES!", .4, .12, .66, "sun")]),
    S("bigtree", (1150, 660, 1500), "Count the steps with Clover! One, two, three!", q=True, beat="obstacle2", tag="count three steps", pause=1.2,
      cam2=(1150, 670, 1440), actors=[CL(1000, 945), MI(1600, 600)], props=[prop("sd", A.shade, *SHADE1)],
      fx=[("face", 0.02, "clover", "happy"), ("count", "w:One,", 3, CNT3, {"x": 1150, "y": 300}), ("walk", "w:One,", "clover", 80, .4), ("walk", "w:two,", "clover", 80, .4), ("walk", "w:three!", "clover", 80, .4)],
      words=[("w:Count", "COUNT!", .2, .3, .8, "sun")]),
    S("bigtree", CH("bigtree", stage=[CL(1240, 945)]), "Oh dear. My wool is still so warm, even in the shade.", who="clover", beat="obstacle2", tag="Clover: still so warm",
      actors=[CL(1240, 945)], props=[prop("sd", A.shade, *SHADE1), HEAT(1240, 945)], fx=[("face", 0.02, "clover", "sad"), WAVE(0.0), ("nod", "w:warm,", "clover")],
      words=[("w:warm,", "STILL WARM!", .74, .3, .8, "pill")]),
    S("bigtree", (1100, 680, 1600), "What moved away from Clover? The shade, or the tree?", q=True, beat="obstacle2", tag="question: shade or tree", pause=3.2,
      cam2=(1110, 690, 1540), actors=[CL(1240, 945), MI(700, 820)], props=[prop("sd", A.shade, *SHADE1)],
      fx=[("face", 0.02, "clover", "sad"), ("signs", "w:shade,", ["SHADE", "TREE"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: the water trough (cool water, but the coat stays on)
    S("trough", WIDE, "Then Clover trots to the water trough, for a big, cool drink.", trans="iris", beat="obstacle3", tag="the water trough",
      cam2=(990, 560, 1800), actors=[CL(200, 945), MI(380, 560)], fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", 560, 2.6), ("hop", "w:drink.", "milo")],
      words=[("w:trough,", "THE WATER TROUGH", .62, .12, .62, "sun"), ("w:cool", "A COOL DRINK!", .7, .28, .64, "pill")]),
    S("trough", (900, 700, 1300), "Slurp, slurp! The water is cool. But a drink can not take off a woolly coat.", beat="obstacle3", tag="slurp: the coat stays on",
      cam2=(900, 710, 1240), hide=["milo"], props=[HEAT(760, 945, True)],
      fx=[("face", 0.02, "clover", "happy"), DRINK(0.1), UP("w:But", "clover"), ("face", "w:But", "clover", "sad"), ("show", "w:woolly", "ht"), WAVE("w:woolly")],
      words=[("w:Slurp,", "SLURP, SLURP!", .3, .14, .75, "sun"), ("w:woolly", "STILL WOOLLY", .25, .3, .62, "pill")]),
    S("trough", (700, 700, 1300), "Can you take a big drink, like Clover? Slurp, slurp!", q=True, beat="obstacle3", tag="copy me: a big drink", pause=3.0, cam2=(700, 710, 1220),
      actors=[CL(760, 945), MI(420, 840)], props=[prop("cp", A.cup, 220, 990, .6)],
      fx=[("face", 0.02, "clover", "happy"), DRINK("w:Slurp,"), UP("wait:1.4", "clover"), DRINK("wait:2.0"), ("hop", "wait:0.6", "milo")],
      words=[("w:Slurp,", "SLURP, SLURP!", .6, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .6, .29, .7, "pill")]),
    S("trough", (900, 690, 1500), "Can a drink take off a woolly coat? Yes, or no?", q=True, beat="obstacle3", tag="question: can a drink take off a coat", pause=3.2,
      cam2=(910, 700, 1440), hide=["milo"], props=[HEAT(760, 945)], fx=[("face", 0.02, "clover", "sad"), WAVE(0.0, r=17), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: hot, and a little sad (gentle: nobody cries, Milo stays)
    S("trough", (700, 640, 1500), "Clover sits down in the grass. She is warm, and she feels a little sad.", beat="low", tag="Clover sits down, a little sad",
      cam2=(720, 650, 1440), actors=[CL(560, 945), MI(1150, 700)], props=[HEAT(560, 945)],
      fx=[("face", 0.02, "clover", "sad"), WAVE(0.0), ("to", 0.3, "#{p}clover", {"y": "+=10", "duration": .6}, "Clover sits down"), ("lookat", "w:sad.", "clover", 12)],
      words=[("w:sad.", "A LITTLE SAD", .5, .14, .66, "pill")]),
    S("trough", CH("trough", stage=[CL(560, 945)]), "I want to be cool. But I do not want to lose my soft wool.", who="clover", beat="low", tag="Clover: I want to be cool, but",
      actors=[CL(560, 945)], fx=[("face", 0.02, "clover", "sad"), ("nod", "w:cool.", "clover"), ("lookat", "w:soft", "clover", 10)],
      words=[("w:cool.", "COOL?", .74, .22, .8, "sun"), ("w:wool.", "OR WOOL?", .74, .4, .8, "pill")]),
    S("trough", (640, 680, 1200), "It's okay, Clover. I am right here with you. Let's think, together.", beat="low", tag="Milo: I am right here",
      cam2=(640, 690, 1140), actors=[CL(500, 945), MI(900, 560)], fx=[("face", 0.02, "clover", "sad"), ("fly", 0.2, "milo", 860, 760, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "clover", "happy")],
      words=[("w:right", "RIGHT HERE", .6, .14, .85, "sun")]),
    S("trough", (600, 720, 1200), "How does Clover feel? Hot, or cold?", q=True, beat="low", tag="question: hot or cold", pause=3.2, cam2=(600, 730, 1140),
      actors=[CL(500, 945), MI(880, 860)], props=[HEAT(500, 945)], fx=[("face", 0.02, "clover", "sad"), WAVE(0.0, r=15), ("signs", "w:Hot,", ["HOT", "COLD"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Mama after her haircut; Clover's own idea
    S("barn_day", WIDE, "Then Clover hears a happy Baa! Out of the barn comes Mama, after her haircut!", trans="iris", beat="solution", tag="Mama comes out after her haircut",
      cam2=(990, 560, 1800), actors=[CL(520, 940), MAS(1800, 935, f=True), MI(860, 560)], props=[WOOL(1560, 965, .7)],
      fx=[("face", 0.02, "clover", "wow"), ("walk", "w:Out", "mama", -560, 2.6), ("face", "w:haircut!", "mama", "happy"), ("hop", "w:haircut!", "clover")],
      words=[("w:Baa!", "BAA!", .7, .14, .8, "pill"), ("w:haircut!", "A HAIRCUT!", .44, .16, .75, "sun")]),
    S("barn_day", MH("barn_day", stage=BARN_OUT), "Ahh! I feel so cool, and so light! The haircut did not hurt, one bit.", who="mama", beat="solution", tag="Mama: so cool, it did not hurt",
      actors=BARN_OUT, hide=["clover", "milo"], fx=[("face", 0.02, "mama", "happy"), ("nod", "w:cool,", "mama"), ("hop", "w:light!", "mama"), ("nod", "w:hurt,", "mama")],
      words=[("w:cool,", "SO COOL!", .3, .24, .8, "sun"), ("w:hurt,", "NO HURT!", .3, .42, .7, "pill")]),
    S("paper_blue", (960, 520, 1560), "A haircut does not hurt a sheep. It is like when you get your hair cut. And the wool grows back!", beat="fact", tag="fact: it does not hurt, the wool grows back",
      cam2=(960, 530, 1480), actors=[MAS(560, 820, .7), MA(1300, 820, .7, f=True)],
      fx=[("nod", "w:hurt", "mama"), ("hop", "w:grows", "mama"), ("word", "w:back!", "GROWS BACK!", {"x": 960, "y": 330, "size": 66, "cls": "pill"})],
      words=[("w:hurt", "NO HURT!", .5, .12, .8, "sun")]),
    S("paper_blue", (960, 560, 1560), "Does a sheep's wool grow back? Yes, or no?", q=True, beat="fact", tag="question: does the wool grow back", pause=3.2, cam2=(960, 570, 1500),
      actors=[MAS(700, 860, .6), MA(1240, 860, .6, f=True)], fx=[("nod", 0.4, "mama"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    S("barn_day", (1230, 700, 1500), "Look at Mama's wool! It is a big, soft pile. What will it become?", beat="solution", tag="the big pile of wool",
      cam2=(1240, 710, 1440), actors=[CL(760, 940), MAS(1250, 935, f=True)], props=[WOOL(1690, 965, .78)], hide=["milo"],
      fx=[("face", 0.02, "clover", "wow"), ("to", "w:pile.", "#{p}wp_w", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the wool pile puffs")],
      words=[("w:soft", "SO SOFT!", .74, .16, .7, "sun")]),
    S("paper_pink", (960, 520, 1600), "Wool is twisted into yarn. And yarn can be made into warm, cosy sweaters.", beat="fact", tag="fact: wool becomes yarn, yarn becomes sweaters",
      cam2=(980, 530, 1540), props=[prop("wp", A.woolpile, 440, 780, .7), prop("ar", A16.arrow, 760, 660, .5), prop("yn", A.yarn, 1000, 780, .9, True),
                                    prop("ar2", A16.arrow, 1240, 660, .5, True), prop("sw", A.sweater, 1520, 660, .8, True)],
      fx=[("show", "w:yarn.", "yn"), ("show", "w:sweaters.", "ar2"), ("show", "w:sweaters.", "sw")],
      words=[("w:yarn.", "YARN!", .5, .12, .9, "sun"), ("w:sweaters.", "SWEATERS!", .8, .28, .6, "pill")]),
    S("paper_pink", (960, 560, 1600), "What can wool become? A sweater, or a burger?", q=True, beat="fact", tag="question: sweater or burger", pause=3.2, cam2=(960, 570, 1560),
      props=[prop("sw", A.sweater, 640, 720, .75), prop("sd", A.sandwich, 1300, 720, .9)], fx=[("signs", "w:sweater,", ["SWEATER", "BURGER"], 0, "wait:1.8")]),
    S("barn_day", (700, 778, 800), "I know! My wool grows back. So I can be cool now, and fluffy again later!", who="clover", beat="solution", tag="Clover's idea: cool now, fluffy later",
      actors=[CL(560, 940)], props=[prop("bulb", A13.think_bulb, 680, 655, .6, True)],
      fx=[("face", 0.02, "clover", "wow"), ("show", "w:know!", "bulb"), ("face", "w:grows", "clover", "happy"), ("nod", "w:now,", "clover"), ("hop", "w:later!", "clover")],
      words=[("w:now,", "COOL NOW!", .74, .32, .66, "sun"), ("w:later!", "FLUFFY LATER!", .74, .48, .62, "pill")]),
    S("barn_day", CH("barn_day", stage=[CL(560, 940)]), "Mama, I want to try a little haircut too!", who="clover", beat="solution", tag="Clover: I want to try a haircut too",
      actors=[CL(560, 940)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:try", "clover"), ("hop", "w:too!", "clover")],
      words=[("w:try", "I WANT TO TRY!", .74, .26, .66, "sun")]),
    S("barn_day", MH("barn_day", stage=BARN_OUT), "That is very brave, little one. I will stay right with you.", who="mama", beat="solution", tag="Mama: very brave, I will stay with you",
      actors=BARN_OUT, hide=["clover", "milo"], fx=[("face", 0.02, "mama", "happy"), ("nod", "w:brave,", "mama"), ("nod", "w:stay", "mama")],
      words=[("w:brave,", "SO BRAVE!", .3, .26, .8, "sun")]),
    S("barn_day", WIDE, "Into the barn they go. And a little later... here comes Clover!", beat="solution", tag="here comes Clover after her haircut",
      cam2=(990, 560, 1800), actors=[CLS(2100, 940, f=True), MAS(2400, 935, f=True), MI(860, 560)], props=[WOOL(1720, 965, .7)],
      fx=[("walk", 0.3, "clover", -1100, 2.6), ("walk", 0.3, "mama", -880, 2.8), ("hop", "w:Clover!", "milo"), ("face", "w:Clover!", "clover", "happy")],
      words=[("w:later...", "A LITTLE LATER", .5, .14, .66, "pill"), ("w:Clover!", "TA-DA!", .5, .3, .9, "sun")]),
    S("barn_day", CH("barn_day", stage=[CLS(860, 940)]), "Wow! I feel so cool! And so bouncy!", who="clover", beat="solution", tag="Clover: so cool, so bouncy",
      actors=[CLS(860, 940)], fx=[("face", 0.02, "clover", "wow"), ("face", "w:cool!", "clover", "happy"), BOUNCE("w:bouncy!", n=5)],
      words=[("w:cool!", "SO COOL!", .74, .22, .85, "sun"), ("w:bouncy!", "BOUNCY!", .74, .4, .8, "pill")]),
    S("barn_day", (860, 700, 1300), "Can you bounce, like Clover? Bounce, bounce, bounce!", q=True, beat="solution", tag="copy me: bounce", pause=3.0, cam2=(860, 710, 1220),
      actors=[CLS(860, 940), MI(1300, 640)], fx=[("face", 0.02, "clover", "happy"), BOUNCE("w:Bounce,", n=19), ("hop", "wait:0.6", "milo", 3)],
      words=[("w:Bounce,", "BOUNCE, BOUNCE!", .5, .12, .78, "sun"), ("wait:0.4", "YOUR TURN!", .5, .27, .7, "pill")]),
    # ------------------------------------------------------------ the song moment: Clover SAYS the rhyme, then the tune on instruments
    S("meadow", WIDE, "Clover and Mama skip out, to the breezy green meadow.", trans="iris", beat="solution", tag="the breezy meadow",
      cam2=(990, 560, 1800), actors=[CLS(140, 940), MAS(-260, 935), MI(380, 520)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", 560, 2.8), ("walk", 0.2, "mama", 560, 3.0), ("hop", "w:meadow.", "clover")],
      words=[("w:breezy", "THE BREEZY MEADOW", .62, .12, .62, "sun")]),
    S("meadow", (700, 725, 1100), "Snip, snip, cool and light! My wool grows back, soft and white!", who="clover", beat="solution", tag="the haircut rhyme", cam2=(710, 722, 1080),
      actors=[CLS(640, 940)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Snip,", "clover"), ("nod", "w:wool", "clover"), ("hop", "w:white!", "clover")],
      words=[("w:Snip,", "COOL AND LIGHT!", .66, .14, .62, "sun"), ("w:wool", "SOFT AND WHITE!", .66, .28, .62, "pill")]),
    S("meadow", (900, 600, 1840), who="", sing=SING_CUT, beat="song", tag="song: cool and light", cam2=(920, 610, 1780),
      actors=[CLS(640, 940), MAS(1160, 935, f=True), MI(380, 520)],
      fx=[("face", 0.02, "clover", "happy"), BOUNCE(TB(0), n=7), ("hop", TB(4), "milo"), ("hop", TB(8), "milo"), ("hop", TB(12), "milo"), ("nod", TB(8), "mama"),
          ("word", TB(0), "COOL AND LIGHT!", {"x": 900, "y": 240, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "SOFT AND WHITE!", .5, .16, .7, "pill")]),
    S("meadow", (800, 690, 1500), "How does Clover feel now? Cool, or hot?", q=True, beat="solution", tag="question: cool or hot", pause=3.2, cam2=(810, 700, 1440),
      actors=[CLS(640, 940), MI(1100, 820)], fx=[("face", 0.02, "clover", "happy"), BOUNCE(0.4, n=3), ("signs", "w:Cool,", ["COOL", "HOT"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ WARM ENDING: the wool becomes a scarf for Milo
    S("farm", WIDE, "Later, Clover's soft wool becomes yarn. And the yarn becomes... a little scarf, for Milo!", trans="iris", beat="ending", tag="the yarn becomes a scarf for Milo",
      cam2=(960, 570, 1800), actors=[CLS(520, 935), MAS(1200, 935, f=True), MILO_E], props=[prop("yn", A.yarn, 300, 975, .6), SCARF(True)],
      fx=[("face", 0.02, "clover", "happy"), ("show", "w:scarf,", "sc"), ("hop", "w:Milo!", "milo"), ("nod", "w:yarn.", "mama")],
      words=[("w:yarn.", "YARN!", .2, .5, .7, "pill"), ("w:scarf,", "A SCARF!", .5, .12, .8, "sun")]),
    S("farm", MB("farm", 820, 0, -40, stage=[MILO_E]), "Thank you, Clover! It is so soft. It will keep me cosy, on snowy days.", beat="ending", tag="Milo: thank you, so soft",
      actors=[MILO_E], props=[SCARF()], fx=[("hop", "w:Thank", "milo"), ("hop", "w:cosy,", "milo")],
      words=[("w:soft.", "SO SOFT!", .5, .12, .85, "sun")]),
    S("farm", CH("farm", stage=[CLS(520, 935)]), "Now I am cool, and you are cosy, Milo!", who="clover", beat="ending", tag="Clover: I am cool, you are cosy",
      actors=[CLS(520, 935)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:cool,", "clover"), BOUNCE("w:Milo!", n=3)],
      words=[("w:cool,", "COOL!", .74, .22, .85, "sun"), ("w:cosy,", "AND COSY!", .74, .4, .8, "pill")]),
    S("farm", MB("farm", 820, 0, -40, stage=[MILO_E]), "Trying something new can feel big, Clover. And you were brave!", beat="ending", tag="the lesson: you were brave",
      actors=[MILO_E], props=[SCARF()], fx=[("hop", "w:new", "milo"), ("hop", "w:brave!", "milo")],
      words=[("w:brave!", "SO BRAVE!", .5, .12, .9, "sun")]),
    S("farm", (960, 700, 1700), "Do you remember? How often do sheep get a haircut? Once a year, or every day?", q=True, beat="ending", tag="question: once a year again", pause=3.2,
      cam2=(960, 710, 1660), actors=[CLS(620, 935), MAS(1240, 935, f=True)], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:remember?", "clover"), ("signs", "w:Once", ["ONCE A YEAR", "EVERY DAY"], 0, "wait:1.8")]),
    S("farm", (900, 710, 1560), "And what is wool twisted into? Yarn, or juice?", q=True, beat="ending", tag="question: yarn or juice", pause=3.2,
      cam2=(905, 718, 1540), actors=[CLS(620, 935), MAS(1240, 935, f=True)], props=[prop("yn", A.yarn, 300, 975, .6)],
      fx=[("nod", "w:twisted", "mama"), ("signs", "w:Yarn,", ["YARN", "JUICE"], 0, "wait:1.8")]),
    S("farm", (960, 560, 1840), "Snip, snip, cool and light! My wool grows back, soft and white!", beat="ending", tag="the closing rhyme", cam2=(960, 590, 1700),
      actors=[CLS(520, 935), MAS(1200, 935, f=True), MILO_E], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Snip,", "milo"), ("nod", "w:wool", "mama"), ("hop", "w:white!", "clover")],
      words=[("w:Snip,", "COOL AND LIGHT!", .74, .14, .6, "sun"), ("w:wool", "SOFT AND WHITE!", .74, .26, .58, "pill")]),
    S("farm", (900, 660, 1400), who="", sing=SING_END, beat="song", tag="song: hooray", cam2=(900, 650, 1500), actors=[CLS(520, 935), MAS(1200, 935, f=True), MI(320, 600)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", 1.0, "milo"), BOUNCE(1.6, n=3), ("nod", 2.2, "mama")], words=[(TB(3), "HOORAY!", .78, .2, .9, "sun")]),
    S("farm", MB("farm", 820, 0, -40, stage=[MILO_E]), "Next time: Clover's Big Jump Over the Puddle! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      actors=[MILO_E], fx=[("hop", "w:next", "milo")], words=[("w:Next", "NEXT TIME!", .5, .1, .62, "sun"), ("w:See", "SEE YOU SOON!", .5, .22, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("farm", MB("farm", w=760, stage=[MILO_E]), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MILO_E], cam2=MB("farm", w=1150, stage=[MILO_E]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .74, .2, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: very fluffy Clover under a big hot sun, heat lines over her; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep18": {"place": "farm", "cam": (900, 600, 1300),
                "actors": [("lamb", 900, 935, .85, False, "gsap.set('#P-neck',{rotation:-8,svgOrigin:'150 -290'});")],
                "props": [(A.heat, 1125, 515, 1.0)],
                "words": [("SO FLUFFY!", 610, 250, 150, "sun", -5)]},
}
