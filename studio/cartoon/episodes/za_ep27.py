"""za_ep27 - Milo's Zoo Adventures: "Can Sandy Find Some Shade?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel.
It is the middle of a hot desert day, and Milo is too warm: he needs a shady spot to rest his wings. Sandy helps him look: a little rock gives
too little shade (only his feet fit), a tall cactus has a long thin shade but it is prickly (they do not go close), and the big dune's cool
shade moves away as the sun moves across the sky. Low moment: Milo is tired and warm, Sandy is a little sad ("maybe there is no shade for him
today"; never crying; Milo stays with her). Then Sandy has her own idea: she is big, so she stands still beside Milo and makes the shade
herself; her thick coat keeps the heat out and her long legs keep her body up off the hot sand, so she is okay in the sun. They rest together
until the cool evening; Mama comes, and the night is cool and calm. She SAYS the rhyme, the tune is played on instruments.
Nobody is hurt, lost, crying or trapped: Milo is only warm and tired, nobody touches the cactus ("let's not go close"), Mama is near.
Mama camel has no voice (no new voice in this film).

FACTS, read at the source on Dec 2 2026, about 7:45 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [NHM]  Natural History Museum, London, "How do camels survive in deserts?" (nhm.ac.uk/discover/how-do-camels-survive-in-deserts.html)
   "their coats actually serve as insulation, protecting them from the heat"
   "In fact, shorn camels tend to sweat more."
 [LS]   Live Science, "Why do deserts get so cold at night?" (livescience.com/why-do-deserts-get-cold-at-night.html)
   "lots of insulation in the form of fat and thick fur" ... "which prevents them from gaining too much heat during the day"
   "temperatures in the Sahara can plummet once the sun sets"
   "from an average high of 100 degrees Fahrenheit (38 degrees Celsius) during the day"
   "to an average low of 25 degrees Fahrenheit (minus 4 degrees Celsius) during the night"
 [SDZ]  San Diego Zoo Wildlife Alliance Library, "Camels Fact Sheet: Physical Characteristics" (ielc.libguides.com/sdzg/factsheets/extantcamels/characteristics)
   "Long legs keep bodies further from the hot ground to reduce overheating."
 [PS]   Popular Science (The Conversation), "How hot does it get in the desert? A climate scientist explains its blazing heat."
   "a desert can go from roasting at noon to freezing at midnight"
 Said as facts in the film (three fact boards, questions, recap): a camel's thick coat keeps the heat out on hot desert days [NHM, LS];
 a camel's long legs keep its body up, away from the hot ground [SDZ]; desert nights are much cooler than desert days [LS, PS].
 NOT said as facts: that a camel's shade cools a bird, how shadows move with the sun (the dune's shade moving away is shown as the story's,
 not taught), how hot the sand is, camels and shade in general (no page read today says it). The rock, cactus and dune are story places.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep22 as A22         # sunmoon
import art_za_ep27 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep27", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Can Sandy Find Some Shade?", "thumb_text": "SO COOL!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Sandy find some shade? It is a hot day in the desert, and Milo the bluebird needs a cool, shady spot to rest his wings. "
                      "Sandy the baby camel helps him look. But the little rock's shade is too small, the tall cactus is too prickly, and the big "
                      "dune's shade moves away... Then Sandy has her very own idea. A gentle desert adventure for ages 2-6 about helping a friend, "
                      "with questions to answer, moves to copy, cactus arms to count and a little tune.\n"
                      "Kids see that a camel's thick coat keeps the heat out on hot desert days, that a camel's long legs keep its body up, away "
                      "from the hot ground, and that desert nights are much cooler than desert days.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNatural History Museum, London (how camels survive in deserts); San Diego Zoo Wildlife Alliance "
                      "Library (camel fact sheet); Live Science (why deserts get cold at night); Popular Science (how hot it gets in the desert)."),
      "tags": ["baby camel", "camel for kids", "desert for kids", "desert animals for kids", "shade for kids", "hot and cold for kids", "friendship story for kids",
               "animal stories for kids", "kids adventure cartoon", "nature for kids", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=935, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
GND = 935
STAGES = {
    "hotdunes": [MA(1420), SA(700), MI(420, 720)],
    "smallrock": [SA(560), MI(1240, GND)],
    "cactusspot": [SA(460), MI(860, 420)],
    "bigdune": [SA(1400), MI(1150, GND)],
    "dusk": [MA(1460), SA(760), MI(1120, GND)],
    "night": [MA(1440), SA(620), MI(380, 600)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=820, dx=-40, dy=30, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LOOK = lambda at, a: ("lookat", at, "sandy", a)
SUN = lambda x=560, y=300, s=.9: prop("sun", A.hotsun, x, y, s)
SPIN = lambda at, d=6: ("to", at, "#{p}sun-rays", {"rotation": "+=30", "svgOrigin": "0 0", "duration": d, "ease": "none"}, "")
HEAT = lambda at: ("to", at, "#{p}heat", {"y": "-=24", "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the heat shimmers")
SAG = lambda: prop("sag", A.saguaro, 1260, GND, .8)
HEARTS = lambda x, y: [prop("h1", lambda p: art2.heart(p), x, y, .7, True), prop("h2", lambda p: art2.heart(p, "#ff9ab8"), x + 80, y - 30, .5, True)]
UP = lambda at: ("to", at, "#{p}h1_w,#{p}h2_w", {"y": "-=60", "duration": 1.6, "ease": "sine.out"}, "")
SANDY_SHADE = lambda x: prop("ssh", A.shade, x + 40, GND + 8, 1.0)        # Sandy's shade on the sand, to her right (the sun is on the left)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 G4:1 C5:1 B4:1 D5:1 B4:1", "rest": 1},      # a rock too small, a cactus tall (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 A4:1 C5:1 G4:1 E4:1 C4:1", "rest": 1}])     # I'll make some shade, for my friend today (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 G4:1 B4:1 D5:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "A rock too small, a cactus tall, a shade that slipped away. So I stand still, and make some shade, for my friend today!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: the hot sun, Milo too warm, where is the shade?
    S("hotdunes", (900, 560, 1500), "Can Sandy find some shade? The desert sun is so hot today!", beat="hook", tag="hook: the hot sun",
      cam2=(880, 560, 1400), hide=["mama"], fx=[("face", 0.02, "sandy", "wow"), ("face", 0.02, "milo", "sleepy"), HEAT(0.1), LOOK("w:shade?", -14), ("hop", "w:hot", "milo")],
      words=[("w:shade?", "SHADE?", .74, .66, .8, "sun"), ("w:hot", "SO HOT!", .52, .2, .7, "pill")]),
    S("hotdunes", (1300, 700, 1200), "Where can Milo rest? In the hot sun, or in the cool shade?", q=True, beat="hook", tag="question: sun or shade", pause=3.2,
      cam2=(1300, 710, 1160), hide=["mama", "sandy"], actors=[MI(1300, GND)], fx=[("face", 0.02, "milo", "sleepy"), ("signs", "w:hot", ["SUN", "SHADE"], 1, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Milo needs a shady spot; Sandy helps him look
    S("hotdunes", WIDE, "Hello, I'm Milo! Hello, Sandy the baby camel! Hello, Mama camel!", trans="iris", beat="goal", tag="the hot dunes",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Sandy", "sandy"), ("nod", "w:Mama", "mama"), HEAT(0.2)],
      words=[("w:Sandy", "SANDY", .33, .42, .6, "pill"), ("w:Mama", "MAMA", .84, .3, .6, "pill")]),
    S("hotdunes", MB("hotdunes", 820), "Phew! I'm so warm, Sandy. I need a shady spot, to rest my wings.", who="milo", beat="goal", tag="Milo: I need shade",
      hide=["sandy", "mama"], fx=[("face", 0.02, "milo", "sleepy"), ("hop", "w:Phew!", "milo")],
      words=[("w:warm,", "SO WARM!", .2, .2, .7, "sun"), ("w:shady", "SHADE, PLEASE!", .2, .36, .55, "pill")]),
    S("hotdunes", SC("hotdunes"), "Let's find some shade, Milo! I'll help you look!", who="sandy", beat="goal", tag="Sandy: I'll help",
      hide=["milo", "mama"], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:find", "sandy"), LOOK("w:look!", -10)],
      words=[("w:shade,", "LET'S LOOK!", .26, .2, .7, "sun")]),
    S("paper", (960, 520, 1560), "A camel has a thick coat of fur. It keeps the heat out, on hot desert days!", beat="fact", tag="fact: the thick coat",
      cam2=(960, 530, 1480), props=[prop("cb", A.coatboard, 960, 800, .9)],
      fx=[("fromto", 0.02, "#{p}cb-heat", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("fromto", "w:heat", "#{p}cb-heat", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0, "duration": .8}, "the heat stops at the coat")],
      words=[("w:thick", "THICK COAT", .72, .16, .55, "pill"), ("w:heat", "HEAT", .2, .2, .55, "sun")]),
    S("paper", (960, 600, 1560), "What keeps the heat out? A thick coat, or a sun hat?", q=True, beat="fact", tag="question: coat or hat", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("cb", A.coatboard, 960, 900, .75)], fx=[("signs", "w:thick", ["COAT", "HAT"], 0, "wait:1.8")]),
    S("hotdunes", (1000, 640, 1500), "Mama camel nods. So Sandy and Milo set off, to look for shade, just over the dunes.", beat="goal", tag="setting off",
      cam2=(1020, 640, 1600), actors=[MA(1460), SA(860, f=True), MI(960, 470)],
      fx=[("nod", "w:nods.", "mama"), ("walk", "w:set", "sandy", -300, 3.4), ("fly", "w:set", "milo", 860, 480, 3.0)]),
    # ------------------------------------------------------------ OBSTACLE 1: the little rock: too little shade
    S("smallrock", WIDE, "Here is a little rock, with a little shade. Milo hops in!", trans="iris", beat="obstacle1", tag="the little rock",
      cam2=(960, 560, 1800), actors=[SA(300), MI(1000, 600)], fx=[("walk", 0.3, "sandy", 300, 2.4), ("fly", "w:hops", "milo", 1240, GND, 1.4)],
      words=[("w:little", "A LITTLE ROCK", .5, .2, .6, "pill")]),
    S("smallrock", (1200, 760, 900), "Oh! Only my feet fit, in this little shade!", who="milo", beat="obstacle1", tag="Milo: only my feet",
      cam2=(1200, 770, 840), actors=[MI(1240, GND)], hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:feet", "milo")],
      words=[("w:feet", "ONLY MY FEET!", .3, .16, .6, "sun")]),
    S("smallrock", (1000, 660, 1500), "Can you make yourself small, like Milo? Tuck in your arms, and squeeze!", q=True, beat="obstacle1", tag="copy me: make yourself small", pause=3.0,
      cam2=(1000, 670, 1420), actors=[SA(600), MI(1240, GND)], fx=[("face", 0.02, "sandy", "happy"), ("to", "w:squeeze!", "#{p}milo-body", {"scaleY": .9, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3}, "Milo squeezes small"),
                                                                ("hop", "wait:0.6", "milo"), ("hop", "wait:1.4", "sandy")],
      words=[("w:small,", "SMALL!", .66, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .66, .28, .66, "pill")]),
    S("smallrock", (1100, 680, 1300), "Is the rock's shade big, or small?", q=True, beat="obstacle1", tag="question: big or small", pause=3.2,
      cam2=(1100, 690, 1240), actors=[MI(1240, GND)], hide=["sandy"], fx=[("face", 0.02, "milo", "sleepy"), ("signs", "w:big,", ["BIG", "SMALL"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: the tall cactus: a long thin shade, but prickly
    S("cactusspot", WIDE, "Next, they find a tall cactus. It makes a long, thin shade.", trans="iris", beat="obstacle2", tag="the tall cactus",
      cam2=(960, 560, 1800), actors=[SA(260), MI(1000, 600)], props=[SUN(), SAG()], fx=[("walk", 0.3, "sandy", 240, 2.4), ("hop", "w:thin,", "milo")],
      words=[("w:tall", "TALL CACTUS", .7, .14, .6, "pill"), ("w:thin,", "THIN SHADE", .86, .72, .5, "sun")]),
    S("cactusspot", SC("cactusspot"), "Careful, Milo! The cactus is prickly. Let's not go close.", who="sandy", beat="obstacle2", tag="Sandy: prickly, not close",
      hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:prickly.", -6), ("face", "w:Let's", "sandy", "happy")],
      words=[("w:prickly.", "PRICKLY!", .24, .2, .8, "sun"), ("w:not", "NOT TOO CLOSE", .24, .36, .55, "pill")]),
    S("cactusspot", (1260, 600, 1400), "Let's count the cactus arms! One, two, three arms!", q=True, beat="obstacle2", tag="count the arms", pause=1.0,
      cam2=(1260, 600, 1340), hide=["sandy", "milo"], props=[SAG()],
      words=[("w:One,", "1", .36, .49, .9, "sun"), ("w:two,", "2", .66, .36, .9, "sun"), ("w:three", "3", .39, .2, .9, "sun")]),
    S("cactusspot", (760, 640, 1400), "Can you hold your arms up high, like a tall cactus? Arms up!", q=True, beat="obstacle2", tag="copy me: arms up like a cactus", pause=3.0,
      cam2=(760, 650, 1320), actors=[SA(460), MI(980, 560)], fx=[("face", 0.02, "sandy", "happy"), ("to", "w:Arms", "#{p}milo-wl,#{p}milo-wr", {"y": -40, "duration": .4, "yoyo": True, "repeat": 5}, "Milo's wings up"),
                                                             ("hop", "wait:0.6", "sandy"), ("hop", "wait:1.4", "milo")],
      words=[("w:high,", "ARMS UP!", .2, .19, .7, "sun"), ("wait:0.4", "YOUR TURN!", .2, .32, .6, "pill")]),
    S("cactusspot", (860, 600, 1500), "Can Milo rest, right next to the prickly cactus? Yes, or no?", q=True, beat="obstacle2", tag="question: rest by the cactus", pause=3.2,
      cam2=(860, 610, 1440), actors=[SA(460), MI(1150, 700)], fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"),
                                                          ("fly", "w:Yes,", "milo", 1260, 820, 1.2), LOOK("w:Yes,", 10), ("hop", "wait:1.0", "milo"), LOOK("wait:1.4", -6)]),
    # ------------------------------------------------------------ OBSTACLE 3: the big dune: a big cool shade, but it moves away
    S("bigdune", WIDE, "Then they find a big dune, with a big, cool shade beside it. Ahh! Milo rests.", trans="iris", beat="obstacle3", tag="the big dune's shade",
      cam2=(960, 560, 1800), actors=[SA(1560), MI(1300, 640)], props=[SUN(640, 170, .8), prop("ds", A.duneshade, 880, GND + 6, 1.0)],
      fx=[("fly", "w:Ahh!", "milo", 1150, GND, 1.4), ("face", "w:rests.", "milo", "happy")],
      words=[("w:cool", "COOL SHADE!", .6, .2, .6, "sun")]),
    S("bigdune", WIDE, "But the sun moves across the sky. And the dune's shade gets smaller, and smaller!", beat="obstacle3", tag="the shade moves away",
      cam2=(960, 560, 1800), actors=[SA(1560), MI(1150, GND)], props=[SUN(640, 170, .8), prop("ds", A.duneshade, 880, GND + 6, 1.0)],
      fx=[("to", "w:sun", "#{p}sun_w", {"x": "+=520", "duration": 3.0, "ease": "sine.inOut"}, "the sun moves across the sky"),
          ("to", "w:smaller,", "#{p}ds", {"scaleX": .12, "svgOrigin": "0 0", "duration": 2.6, "ease": "sine.inOut"}, "the shade shrinks"),
          ("face", "w:smaller!", "milo", "wow")],
      words=[("w:smaller,", "SMALLER!", .62, .3, .6, "pill")]),
    S("bigdune", MB("bigdune", 820), "Oh no! The shade went away. I'm in the sun again!", who="milo", beat="obstacle3", tag="Milo: in the sun again",
      hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:sun", "milo"), ("face", "w:again!", "milo", "sleepy")],
      words=[("w:away.", "NO SHADE!", .2, .2, .7, "sun")]),
    S("bigdune", (1150, 640, 1500), "What happened to the dune's shade? Did it get bigger, or smaller?", q=True, beat="obstacle3", tag="question: bigger or smaller", pause=3.2,
      cam2=(1150, 650, 1440), actors=[SA(1560), MI(1150, GND)], fx=[("face", 0.02, "milo", "sleepy"), ("signs", "w:bigger,", ["BIGGER", "SMALLER"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: Milo tired and warm, Sandy a little sad (gentle: nobody cries, they stay together)
    S("bigdune", WIDE, "A little rock, a prickly cactus, and a shade that moved away. Milo is tired, and Sandy feels a little sad.", beat="low", tag="a little sad",
      cam2=(1250, 640, 1300), actors=[SA(1500), MI(1150, GND)], fx=[("face", 0.02, "sandy", "sad"), ("face", 0.02, "milo", "sleepy"), LOOK("w:rock,", -8), LOOK("w:cactus,", 6),
                                                                    LOOK("w:away.", -4), ("hop", "w:tired,", "milo"), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .5, .16, .62, "pill")]),
    S("bigdune", SC("bigdune", 800), "I wanted to help Milo. Maybe there is no shade for him today.", who="sandy", beat="low", tag="Sandy: maybe no shade",
      hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:help", "I WANT TO HELP", .24, .2, .55, "pill")]),
    S("bigdune", (1300, 680, 1300), "It's okay, Sandy. You're a kind friend. Let's think, together.", who="milo", beat="low", tag="Milo: let's think together",
      cam2=(1300, 690, 1240), actors=[SA(1500), MI(1150, GND)], fx=[("face", 0.02, "sandy", "sad"), ("hop", "w:kind", "milo"), ("face", "w:together.", "sandy", "happy")],
      words=[("w:kind", "KIND FRIEND", .3, .16, .62, "sun"), ("w:together.", "TOGETHER!", .3, .3, .6, "pill")]),
    S("bigdune", (1400, 620, 1400), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(1400, 630, 1340), actors=[SA(1500)], hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: she is big, she makes the shade herself
    S("bigdune", SC("bigdune", 800, -40, 30), "Wait! I have an idea! I am big. I can make my own shade!", who="sandy", beat="solution", tag="Sandy's idea: my own shade",
      hide=["milo"], props=[prop("bulb", A13.think_bulb, 1460, 470, .5, True)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:Wait!", "bulb"), ("face", "w:big.", "sandy", "happy"), ("hop", "w:own", "sandy")],
      words=[("w:big.", "I AM BIG!", .2, .2, .7, "sun"), ("w:own", "MY OWN SHADE!", .2, .36, .55, "pill")]),
    S("bigdune", WIDE, "Sandy stands still, right beside Milo. Her big body makes a cool shade, just for Milo!", beat="solution", tag="Sandy makes the shade",
      cam2=(1000, 560, 1800), actors=[SA(400), MI(1330, GND)], props=[SANDY_SHADE(960)],
      fx=[("fromto", 0.02, "#{p}ssh_w", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("walk", 0.3, "sandy", 560, 3.0), ("face", "w:still,", "sandy", "happy"),
          ("to", "w:body", "#{p}ssh_w", {"opacity": 1, "duration": .8}, "Sandy's shade appears"), ("face", "w:cool", "milo", "happy")],
      words=[("w:cool", "COOL SHADE!", .62, .2, .6, "sun")]),
    S("bigdune", (1300, 700, 1100), "Ahh! Thank you, Sandy! It's so nice and cool, here in your shade.", who="milo", beat="solution", tag="Milo: nice and cool",
      cam2=(1300, 730, 1040), actors=[SA(960), MI(1330, GND)], props=[SANDY_SHADE(960)], fx=[("face", 0.02, "milo", "happy"), ("face", 0.02, "sandy", "happy"), ("hop", "w:Thank", "milo")],
      words=[("w:cool,", "NICE AND COOL!", .76, .2, .5, "sun")]),
    S("bigdune", (1100, 640, 1500), "Who makes the shade for Milo? Sandy, or the cactus?", q=True, beat="solution", tag="question: Sandy or cactus", pause=3.2,
      cam2=(1100, 650, 1440), actors=[SA(960), MI(1330, GND)], props=[SANDY_SHADE(960)], fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:Sandy,", ["SANDY", "CACTUS"], 0, "wait:1.8")]),
    S("bigdune", MB("bigdune", 820, stage=[MI(1330, GND)]), "But Sandy, are you too hot, out in the sun?", who="milo", beat="solution", tag="Milo: are you too hot?",
      actors=[SA(960), MI(1330, GND)], hide=["sandy"], props=[SANDY_SHADE(960)], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:hot,", "milo")],
      words=[("w:hot,", "TOO HOT?", .22, .2, .7, "pill")]),
    S("bigdune", SC("bigdune", 820, -40, 30, stage=[SA(960)]), "I'm okay! My thick coat keeps the heat out. And my long legs keep my body, up off the hot sand!", who="sandy", beat="solution", tag="Sandy: my coat and my legs",
      actors=[SA(960)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:okay!", "sandy"), LOOK("w:legs", 16), LOOK("w:sand!", 0)],
      words=[("w:coat", "THICK COAT", .24, .2, .6, "sun"), ("w:legs", "LONG LEGS", .24, .36, .6, "pill")]),
    S("paper_blue", (960, 520, 1560), "Camels have long legs. They keep a camel's body up, away from the hot ground!", beat="fact", tag="fact: long legs",
      cam2=(960, 530, 1480), props=[prop("lb", A.legsboard, 960, 680, .8)],
      fx=[("fromto", 0.02, "#{p}lb-gap", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("fromto", "w:up,", "#{p}lb-gap", {"opacity": 0}, {"opacity": 1, "duration": .6}, "the gap between tummy and sand")],
      words=[("w:long", "LONG LEGS", .22, .2, .55, "pill"), ("w:hot", "HOT GROUND", .8, .66, .5, "sun")]),
    S("paper_blue", (960, 600, 1560), "What keeps a camel's body up, off the hot ground? Long legs, or a long tail?", q=True, beat="fact", tag="question: legs or tail", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("lb", A.legsboard, 960, 820, .8)], fx=[("signs", "w:legs,", ["LEGS", "TAIL"], 0, "wait:1.8")]),
    S("bigdune", (1000, 660, 1500), "Can you stand tall, on long legs, like Sandy? Up on your tiptoes!", q=True, beat="solution", tag="copy me: tiptoes", pause=3.0,
      cam2=(1000, 670, 1420), actors=[SA(760), MI(1240, GND)], props=[SANDY_SHADE(760)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:tiptoes!", "#{p}sandy", {"y": "-=24", "duration": .4, "yoyo": True, "repeat": 5}, "Sandy stretches up"),
          ("fly", "wait:0.2", "milo", 1380, 760, 1.0), ("fly", "wait:1.6", "milo", 1300, GND, 1.0), LOOK("wait:0.6", -12)],
      words=[("w:tall,", "STAND TALL!", .22, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .22, .36, .66, "pill")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("bigdune", SC("bigdune", 860, -40, 30, stage=[SA(960)]), RHYME, who="sandy", beat="solution", tag="the shade rhyme",
      actors=[SA(960)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:small,", 10), LOOK("w:tall,", -12), LOOK("w:away.", 0), ("hop", "w:friend", "sandy")],
      words=[("w:small,", "A ROCK TOO SMALL!", .26, .16, .48, "pill"), ("w:tall,", "A CACTUS TALL!", .26, .3, .48, "pill"), ("w:shade,:2", "I MAKE SHADE!", .26, .44, .5, "sun")]),
    S("bigdune", (1100, 640, 1700), who="", sing=SING_PLAY, beat="song", tag="song: I make shade", cam2=(1150, 700, 1300),
      actors=[SA(960), MI(1330, GND)], props=[SANDY_SHADE(960)],
      fx=[("face", 0.02, "sandy", "happy"), ("face", 0.02, "milo", "happy"), ("hop", TB(2), "milo"), ("hop", TB(4), "sandy"), ("lookat", TB(6), "sandy", 14),
          ("fly", TB(8), "milo", 1460, 640, 2.0), ("fly", TB(11), "milo", 1330, GND, 2.0), ("lookat", TB(10), "sandy", 0), ("hop", TB(14), "sandy"),
          ("word", TB(0), "A COOL SHADE!", {"x": 740, "y": 430, "size": 64, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "FOR MY FRIEND!", .42, .28, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the cool evening, Mama, the cool night
    S("dusk", WIDE, "They rest together, until the sun goes down. Now the evening is nice and cool.", trans="iris", beat="ending", tag="the cool evening",
      cam2=(960, 560, 1800), actors=[SA(760), MI(1120, GND)], hide=["mama"], fx=[("face", 0.02, "sandy", "happy"), ("face", 0.02, "milo", "happy"), ("hop", "w:cool.", "milo")],
      words=[("w:cool.", "NICE AND COOL", .5, .16, .62, "sun")]),
    S("paper_pink", (960, 540, 1560), "Desert nights are much cooler, than desert days!", beat="fact", tag="fact: cool desert nights",
      cam2=(960, 550, 1480), props=[prop("sm", A22.sunmoon, 960, 560, 1.0)],
      words=[("w:nights", "COOL NIGHT", .7, .78, .55, "pill"), ("w:days!", "HOT DAY", .3, .78, .55, "sun")]),
    S("paper_pink", (960, 600, 1560), "When is the desert cooler? In the day, or at night?", q=True, beat="fact", tag="question: day or night", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("sm", A22.sunmoon, 960, 700, .85)], fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8")]),
    S("dusk", (1060, 640, 1600), "Mama camel comes, to find them. Sandy made shade for Milo, all afternoon! Mama nuzzles Sandy.", beat="ending", tag="Mama comes",
      cam2=(1060, 650, 1500), actors=[MA(1700), SA(760), MI(1120, GND)], props=HEARTS(1080, 430),
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "mama", -240, 2.6), ("lookat", "w:nuzzles", "mama", 18), ("show", "w:nuzzles", "h1"), ("show", "w:nuzzles", "h2"), UP("w:nuzzles"), ("hop", "w:Sandy.", "sandy")],
      words=[("w:shade", "ALL AFTERNOON!", .3, .16, .55, "sun")]),
    S("dusk", MB("dusk", 820), "Sandy, you made your own shade, for a friend. That was your own idea!", beat="ending", tag="Milo: your own idea",
      hide=["sandy", "mama"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:shade,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .2, .2, .7, "sun")]),
    S("paper", (960, 600, 1560), "Do you remember? What keeps a camel's heat out? A thick coat, or a thin leaf?", q=True, beat="ending", tag="question: coat or leaf", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("cb", A.coatboard, 960, 900, .75)], fx=[("signs", "w:thick", ["COAT", "LEAF"], 0, "wait:1.8")]),
    S("paper_blue", (960, 600, 1560), "And what keeps a camel up, off the hot sand? Long legs, or big ears?", q=True, beat="ending", tag="question: legs or ears", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("lb", A.legsboard, 960, 820, .8)], fx=[("signs", "w:legs,", ["LEGS", "EARS"], 0, "wait:1.8")]),
    S("night", WIDE, RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(980, 560, 1800),
      actors=[MA(1440), SA(620), MI(330, 600)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:small,", "milo"), ("hop", "w:still,", "sandy"), ("nod", "w:friend", "mama"),
                                                    ("fly", "w:shade,:2", "milo", 400, 680, 1.6)],
      words=[("w:small,", "A ROCK TOO SMALL!", .3, .14, .45, "pill"), ("w:tall,", "A CACTUS TALL!", .3, .23, .45, "pill"), ("w:shade,:2", "I MAKE SHADE!", .3, .32, .45, "sun")]),
    S("night", (1000, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1000, 650, 1800),
      actors=[MA(1440), SA(620), MI(380, 680)], fx=[("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("hop", 1.0, "milo"), ("nod", 1.6, "mama")],
      words=[(TB(3), "COOL NIGHT!", .5, .14, .8, "sun")]),
    S("night", (980, 640, 1560), "What a cool, calm night in the desert! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(980, 650, 1500), actors=[MA(1440), SA(620), MI(380, 680)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:cool,", "milo"), ("hop", "w:See", "sandy"), ("nod", "w:friends!", "mama")],
      words=[("w:cool,", "COOL NIGHT!", .3, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("night", MB("night", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(380, 600)], hide=["sandy", "mama"], cam2=MB("night", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): Milo resting in the shade of Sandy on the hot sand, the sun on the left; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep27": {"place": "hotdunes", "cam": (980, 600, 1500),
                "actors": [("calf", 620, 960, .64, False, ""), ("milo", 1080, 965, .56, False, "")],
                "props": [(lambda p: f'<ellipse id="{p}" cx="0" cy="0" rx="300" ry="34" fill="#7a4a2a" opacity=".38"/>', 1000, 975, 1.0)],
                "words": [("SO COOL!", 1420, 300, 140, "sun", -5)]},
}
