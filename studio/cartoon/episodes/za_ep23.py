"""za_ep23 - Milo's Zoo Adventures: "Can Sandy Find the Desert Flowers?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel.
It rained in the desert last night, and Sandy wants to find the little flowers that come up after the rain, as a surprise for Mama. With Milo
she looks in three places close to home: the first spot has only sand, the second only rocks, the third only prickly thorn bushes (and a big
cactus, fat with rain water). Low moment: the sun is high, no flowers, "maybe the flowers are not here" (Sandy is a little sad, never crying;
Milo stays with her). Then Sandy has her own idea: she looks closely at her feet, sees tiny green plants making a line across the sand and
follows the green, over a little hill, to a field of flowers. She SAYS the rhyme, the tune is played on instruments, and she brings Mama to the
flowers. Nobody is hurt, lost, crying or trapped: Sandy stays near home with Milo, the thorns are only looked at ("I must be careful").
Mama camel has no voice (no new voice in this film).

FACTS, read at the source on Nov 30 2026, about 7:50 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [UCR]  UC Riverside Palm Desert, CalNat blog, "When do wildflowers bloom" (palmdesert.ucr.edu/calnatblog/2022/12/13/when-do-wildflowers-bloom)
   "Annual desert wildflowers spend the bulk of their existence as seeds buried in desert soils."
   "Those seeds are referred to as the "seed bank" and they can wait there for decades, thirty or more years."
 [SNE1] Science News Explores, "Scientists Say: Superbloom" (snexplores.org/article/scientists-say-superbloom)
   "Those seeds can lie dormant in the soil for years or even decades, waiting for the right conditions to sprout."
   "They spring up after rainfalls and race through their life cycles in a few days or weeks"
 [SNE2] Science News Explores, "Desert plants: The ultimate survivors" (snexplores.org/article/desert-plants-ultimate-survivors)
   "In spring 2005, wildflowers bloom after rare heavy rains at Death Valley National Park." (photo caption)
 [NPS1] National Park Service, Saguaro National Park, "The Saguaro Cactus" (nps.gov/sagu/learn/nature/saguaro.htm)
   "To accomodate this potentially large influx of water, the pleats expand like an accordion."
   "Conversely, when the desert is dry, the saguaro uses its stored water and the pleats contract."
 [NPS2] National Park Service, Saguaro National Park, "Cacti and Desert Succulents" (home.nps.gov/sagu/learn/nature/cacti-and-desert-succulents.htm)
   "These pleats allow the plant to expand while it is absorbing rainwater and to shrink when it is using its stores of water."
   Table, Fishhook Pincushion: "Bloom after rains"
 [ASDM] Arizona-Sonora Desert Museum, "Cactaceae (cactus family)" (desertmuseum.org/books/nhsd_cactus_.php)
   "These pleats enable the stem to expand in girth during water uptake without stretching and bursting."
   "The deeper interior — most of the bulk of the plant — consists of water storage tissue (parenchyma)."
 Said as facts in the film (three fact boards, questions, recap): desert flower seeds wait in the ground for a long, long time, until the rain
 comes [UCR, SNE1]; after a desert rain, little plants spring up and flowers bloom [SNE1, SNE2, NPS2]; a cactus keeps water in its stem, and
 after the rain its folds stretch out and it gets fatter [NPS1, NPS2, ASDM].
 NOT said as facts: that the plants grow in a line (the green line is this story's), how many days the flowers take, what camels eat (no page
 read today says it), bees or butterflies on the flowers. The sandy, rocky and thorny spots are story places.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep23", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Can Sandy Find the Desert Flowers?", "thumb_text": "SURPRISE!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Sandy find the desert flowers? It rained in the desert last night, and Sandy the baby camel wants to find the little flowers "
                      "that come up after the rain, as a surprise for Mama. But the first spot has only sand, the second only rocks, and the third only "
                      "prickly thorns... Then Sandy has her very own idea, and Milo the bluebird helps her follow it. A gentle desert adventure for "
                      "ages 2-6 about looking closely and not giving up, with questions to answer, moves to copy, rocks to count and a little tune.\n"
                      "Kids see that desert flower seeds wait in the ground for a long, long time until the rain comes, that after a desert rain little "
                      "plants spring up and flowers bloom, and that a cactus keeps water in its stem and gets fatter after the rain.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nUC Riverside Palm Desert (desert wildflowers); Science News Explores (superbloom; desert plants); "
                      "National Park Service, Saguaro National Park (the saguaro cactus; cacti and desert succulents); Arizona-Sonora Desert Museum (cactus family)."),
      "tags": ["baby camel", "camel for kids", "desert for kids", "desert flowers", "cactus for kids", "rain for kids", "animal stories for kids",
               "kids adventure cartoon", "nature for kids", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=935, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "dunes_rain": [MA(1360), SA(640), MI(980, 360)],
    "sandflat": [SA(860), MI(1360, 420)],
    "rocky": [SA(860), MI(1360, 430)],
    "thorny": [SA(700), MI(1180, 400)],
    "greenway": [SA(420), MI(900, 380)],
    "bloom": [MA(1420), SA(720), MI(1080, 360)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=820, dx=-40, dy=30, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LOOK = lambda at, a: ("lookat", at, "sandy", a)
CAC = lambda: prop("cac", A.bigcactus, 1560, 905, 1.0)
FAT = lambda at: ("to", at, "#{p}cac-body", {"scaleX": 1.14, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the cactus puffs out")
HEARTS = lambda x, y: [prop("h1", lambda p: art2.heart(p), x, y, .7, True), prop("h2", lambda p: art2.heart(p, "#ff9ab8"), x + 80, y - 30, .5, True)]
UP = lambda at: ("to", at, "#{p}h1_w,#{p}h2_w", {"y": "-=60", "duration": 1.6, "ease": "sine.out"}, "")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # over the sand, over the rocks (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 E4:1 G4:1 C4:1", "rest": 1}])     # follow the green, flowers for me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Over the sand, and over the rocks, and past the prickly thorns. Follow the green, and what do you see? Flowers, for Mama and me!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: wet sand after the rain, where are the flowers?
    S("dunes_rain", SC("dunes_rain", 900), "Can Sandy find the desert flowers? It rained in the desert last night!", beat="hook", tag="hook: Sandy after the rain",
      cam2=SC("dunes_rain", 840), hide=["milo", "mama"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:flowers?", 14), LOOK("w:rained", -16), ("hop", "w:night!", "sandy")],
      words=[("w:flowers?", "FLOWERS?", .24, .22, .8, "sun"), ("w:rained", "RAIN!", .24, .4, .8, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: find the flowers that come after the rain, a surprise for Mama
    S("dunes_rain", WIDE, "Hello, I'm Milo! Good morning, Sandy the baby camel! Good morning, Mama camel!", trans="iris", beat="goal", tag="the dunes after the rain",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Sandy", "sandy"), ("nod", "w:Mama", "mama")],
      words=[("w:Sandy", "SANDY", .33, .5, .6, "pill"), ("w:Mama", "MAMA", .72, .3, .6, "pill")]),
    S("dunes_rain", SC("dunes_rain"), "Milo! After the rain, little flowers come up in the desert. Let's find some, for Mama!", who="sandy", beat="goal", tag="Sandy: let's find flowers",
      hide=["milo", "mama"], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:flowers", "sandy"), LOOK("w:Mama!", -10)],
      words=[("w:flowers", "LITTLE FLOWERS!", .26, .2, .6, "sun"), ("w:Mama!", "FOR MAMA!", .26, .36, .7, "pill")]),
    S("paper", (960, 520, 1560), "Desert flower seeds wait in the ground, for a long, long time, until the rain comes!", beat="fact", tag="fact: seeds wait for the rain",
      cam2=(960, 530, 1480), props=[prop("ss", A.seedsoil, 960, 560, .8)],
      fx=[("fromto", "w:seeds", "#{p}ss-sp", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("fromto", "w:rain", "#{p}ss-rain", {"opacity": 0}, {"opacity": 1, "duration": .5}, "the rain comes")],
      words=[("w:wait", "SEEDS WAIT", .2, .3, .55, "pill"), ("w:rain", "RAIN!", .8, .2, .7, "sun")]),
    S("paper", (960, 600, 1560), "Where do desert flower seeds wait? In the ground, or up in the sky?", q=True, beat="fact", tag="question: ground or sky", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("ss", A.seedsoil, 960, 700, .7)], fx=[("fromto", 0.02, "#{p}ss-rain", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                             ("fromto", 0.02, "#{p}ss-sp", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                             ("signs", "w:ground,", ["GROUND", "SKY"], 0, "wait:1.8")]),
    S("dunes_rain", (1000, 640, 1500), "Mama camel smiles. So Sandy and Milo set off, step, step, step, just over the dunes.", beat="goal", tag="setting off",
      cam2=(1020, 640, 1600), actors=[MA(1460), SA(860, f=True), MI(700, 420)], props=HEARTS(1130, 340),
      fx=[("show", "w:smiles.", "h1"), ("show", "w:smiles.", "h2"), UP("w:smiles."), ("walk", "w:set", "sandy", -300, 3.4), ("fly", "w:set", "milo", 620, 560, 3.0)]),
    # ------------------------------------------------------------ OBSTACLE 1: the first spot: only sand
    S("sandflat", WIDE, "Here is the first spot. Sandy looks, and looks. But there is only sand!", trans="iris", beat="obstacle1", tag="the sandy spot",
      cam2=(960, 560, 1800), actors=[SA(400), MI(1360, 420)], fx=[("walk", 0.3, "sandy", 460, 2.4), LOOK("w:looks,", -10), LOOK("w:looks.", 10), ("hop", "w:sand!", "milo")],
      words=[("w:sand!", "ONLY SAND", .5, .2, .7, "pill")]),
    S("sandflat", (900, 640, 1400), "Can you look, like Sandy? Put your hand over your eyes, and look this way, and that way!", q=True, beat="obstacle1", tag="copy me: look around", pause=3.0,
      cam2=(900, 650, 1320), actors=[SA(860), MI(1300, 570)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:this", -14), LOOK("w:that", 14), LOOK("wait:0.4", -14), LOOK("wait:1.4", 14), ("hop", "wait:0.6", "milo")],
      words=[("w:look,", "LOOK!", .2, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .2, .36, .7, "pill")]),
    S("sandflat", SC("sandflat"), "Hmm. Sand, sand, sand. No flowers here!", who="sandy", beat="obstacle1", tag="Sandy: no flowers here",
      hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Sand,", 12), ("face", "w:No", "sandy", "sad")],
      words=[("w:Sand,", "SAND, SAND!", .24, .2, .7, "sun"), ("w:No", "NO FLOWERS", .24, .36, .7, "pill")]),
    S("sandflat", (900, 560, 1500), "What is in the first spot? Sand, or flowers?", q=True, beat="obstacle1", tag="question: sand or flowers", pause=3.2,
      cam2=(900, 570, 1440), actors=[SA(860)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Sand,", ["SAND", "FLOWERS"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: the second spot: only rocks
    S("rocky", WIDE, "Next, they walk to a rocky spot. Rocks, big and small. But only rocks!", trans="iris", beat="obstacle2", tag="the rocky spot",
      cam2=(960, 560, 1800), actors=[SA(420), MI(1360, 430)], fx=[("walk", 0.3, "sandy", 440, 2.6), ("hop", "w:rocks!", "milo")],
      words=[("w:rocks!", "ONLY ROCKS", .5, .2, .7, "pill")]),
    S("rocky", (960, 640, 1900), "Let's count the big rocks! One, two, three big rocks!", q=True, beat="obstacle2", tag="count the rocks", pause=1.0,
      cam2=(960, 640, 1820), actors=[SA(590), MI(1360, 470)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:One,", "milo"), ("hop", "w:three", "sandy")],
      words=[("w:One,", "1", .16, .5, .9, "sun"), ("w:two,", "2", .51, .48, .9, "sun"), ("w:three", "3", .83, .5, .9, "sun")]),
    S("rocky", (900, 640, 1400), "Can you step over a rock, like Sandy? Lift your feet up high!", q=True, beat="obstacle2", tag="copy me: feet up high", pause=3.0,
      cam2=(900, 650, 1320), actors=[SA(860), MI(1300, 570)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Lift", "sandy"), ("hop", "w:high!", "sandy"), ("hop", "wait:0.6", "sandy"), ("hop", "wait:1.4", "sandy"), ("hop", "wait:0.6", "milo")],
      words=[("w:high!", "FEET UP HIGH!", .22, .2, .6, "sun"), ("wait:0.4", "YOUR TURN!", .22, .36, .66, "pill")]),
    S("rocky", SC("rocky"), "Rocks, rocks, rocks. No flowers here, either!", who="sandy", beat="obstacle2", tag="Sandy: no flowers here either",
      hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Rocks,", 10), ("face", "w:No", "sandy", "sad")],
      words=[("w:Rocks,", "ROCKS!", .24, .2, .8, "sun"), ("w:No", "NO FLOWERS", .24, .36, .7, "pill")]),
    S("rocky", (900, 560, 1500), "Did Sandy find flowers in the rocky spot? Yes, or no?", q=True, beat="obstacle2", tag="question: flowers in the rocks", pause=3.2,
      cam2=(900, 570, 1440), actors=[SA(860)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: the third spot: only prickly thorns (and a big cactus, fat with rain)
    S("thorny", WIDE, "Then they find bushes with prickly thorns, and a big, round cactus.", trans="iris", beat="obstacle3", tag="the thorny spot",
      cam2=(960, 560, 1800), actors=[SA(300), MI(1180, 400)], props=[CAC()], fx=[("walk", 0.3, "sandy", 400, 2.4), ("hop", "w:cactus.", "milo")],
      words=[("w:thorns,", "THORNS", .3, .2, .7, "pill"), ("w:cactus.", "CACTUS", .82, .34, .6, "sun")]),
    S("thorny", SC("thorny"), "Prickly, prickly! I must be careful. Only thorns, and no flowers.", who="sandy", beat="obstacle3", tag="Sandy: only thorns",
      hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:careful.", 8), ("face", "w:no", "sandy", "sad")],
      words=[("w:Prickly,", "PRICKLY!", .24, .2, .8, "sun"), ("w:no", "NO FLOWERS", .24, .36, .7, "pill")]),
    S("thorny", (1400, 620, 1200), "Look at the big cactus, Sandy! It is nice and fat, after the rain.", beat="obstacle3", tag="Milo: the fat cactus",
      cam2=(1400, 630, 1280), actors=[MI(1150, 640)], hide=["sandy"], props=[CAC()], fx=[("hop", "w:Look", "milo"), FAT("w:fat,")],
      words=[("w:fat,", "NICE AND FAT!", .66, .14, .6, "sun")]),
    S("paper_blue", (960, 540, 1560), "A cactus keeps water, in its thick stem. After the rain, its folds stretch out, and it gets fatter!", beat="fact", tag="fact: the cactus keeps water",
      cam2=(960, 550, 1480), props=[prop("cf", A.cactusfat, 960, 800, 1.0)],
      fx=[("fromto", 0.02, "#{p}cf-drops", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("fromto", "w:rain,", "#{p}cf-drops", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 40, "duration": 1.0}, "rain falls on the cactus"),
          ("to", "w:stretch", "#{p}cf-body", {"scaleX": 1.3, "svgOrigin": "0 0", "duration": 1.4, "ease": "sine.inOut"}, "the cactus gets fatter")],
      words=[("w:water,", "WATER INSIDE", .22, .22, .55, "pill"), ("w:fatter!", "FATTER!", .78, .3, .7, "sun")]),
    S("paper_blue", (960, 600, 1560), "Where does a cactus keep water? In its stem, or in its thorns?", q=True, beat="fact", tag="question: stem or thorns", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("cf", A.cactusfat, 960, 920, .8)], fx=[("fromto", 0.02, "#{p}cf-drops", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                              ("signs", "w:stem,", ["STEM", "THORNS"], 0, "wait:1.8")]),
    S("thorny", (1180, 640, 1500), "Can you puff out your cheeks, like a fat cactus? Puff, puff!", q=True, beat="obstacle3", tag="copy me: puff like a cactus", pause=3.0,
      cam2=(1180, 650, 1440), actors=[SA(640), MI(1060, 580)], props=[CAC()], fx=[("face", 0.02, "sandy", "happy"), FAT("w:Puff,"), FAT("wait:0.6"), ("hop", "wait:0.6", "milo")],
      words=[("w:Puff,", "PUFF!", .74, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .3, .66, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: the sun is high, no flowers yet (gentle: nobody cries, Milo stays)
    S("thorny", WIDE, "The sun is high now. Sand, rocks, and thorns, but no flowers. Sandy feels a little sad.", beat="low", tag="Sandy a little sad",
      cam2=(960, 560, 1800), actors=[SA(700), MI(1180, 400)], props=[CAC()], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:sad.", 12), ("fly", "w:thorns,", "milo", 1220, 520, 1.6)],
      words=[("w:sad.", "A LITTLE SAD", .5, .16, .62, "pill")]),
    S("thorny", SC("thorny", 800), "I wanted to bring Mama a surprise. Maybe the flowers are not here.", who="sandy", beat="low", tag="Sandy: maybe not here",
      hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:surprise.", "A SURPRISE", .24, .2, .66, "pill")]),
    S("thorny", (860, 640, 1400), "It's okay, Sandy. I'm right here with you. Let's look again, slowly, together.", beat="low", tag="Milo: I'm right here",
      cam2=(860, 650, 1340), actors=[SA(700), MI(1200, 560)], fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1150, 600, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy")],
      words=[("w:right", "RIGHT HERE", .3, .16, .66, "sun"), ("w:together.", "TOGETHER!", .3, .3, .6, "pill")]),
    S("thorny", (860, 600, 1500), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(860, 610, 1440), actors=[SA(700)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: look closely, and follow the green
    S("greenway", (620, 700, 1200), "Wait! Look, at my feet! Tiny green leaves! And more, and more. A green line!", who="sandy", beat="solution", tag="Sandy's idea: the green line",
      hide=["milo"], props=[prop("bulb", A13.think_bulb, 860, 470, .5, True)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:Wait!", "bulb"), LOOK("w:feet!", 18), ("face", "w:Tiny", "sandy", "happy"), LOOK("w:line!", -6)],
      words=[("w:Tiny", "TINY LEAVES!", .18, .2, .6, "sun"), ("w:line!", "A GREEN LINE!", .18, .36, .6, "pill")]),
    S("greenway", WIDE, "The tiny green plants make a line, across the sand. Sandy follows the green, step by step.", beat="solution", tag="Sandy follows the green",
      cam2=(1000, 560, 1800), actors=[SA(320), MI(760, 420)], fx=[("walk", "w:follows", "sandy", 760, 4.4), ("fly", "w:follows", "milo", 1400, 380, 4.0)],
      words=[("w:green,", "FOLLOW THE GREEN!", .5, .16, .6, "sun")]),
    S("greenway", (960, 560, 1600), "What does Sandy follow? The green, or the rocks?", q=True, beat="solution", tag="question: green or rocks", pause=3.2,
      cam2=(960, 570, 1540), actors=[SA(760), MI(1400, 380)], fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:green,", ["GREEN", "ROCKS"], 0, "wait:1.8")]),
    S("greenway", (1000, 640, 1500), "Can you walk on the spot, like Sandy? Step, step, step!", q=True, beat="solution", tag="copy me: walk on the spot", pause=3.0,
      cam2=(1000, 650, 1420), actors=[SA(860), MI(1400, 560)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Step,:1", "sandy"), ("hop", "w:step,:2", "sandy"), ("hop", "w:step!", "sandy"),
                                                                 ("hop", "wait:0.6", "sandy"), ("hop", "wait:1.4", "sandy"), ("hop", "wait:0.6", "milo")],
      words=[("w:Step,:1", "STEP, STEP!", .22, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .22, .36, .66, "pill")]),
    S("greenway", (1500, 600, 1300), "The green line goes up a little hill. What is on the other side? Let's peek!", beat="solution", tag="up the little hill",
      cam2=(1500, 590, 1200), actors=[SA(1080), MI(1450, 500)], fx=[("face", 0.02, "sandy", "wow"), ("walk", 0.3, "sandy", 260, 2.6), ("fly", "w:other", "milo", 1720, 500, 1.6), LOOK("w:peek!", -10)],
      words=[("w:side?", "WHAT IS THERE?", .4, .16, .6, "sun")]),
    S("bloom", WIDE, "And over the little hill... flowers! Pink, yellow, and purple flowers, everywhere!", trans="iris", beat="solution", tag="the flower field",
      cam2=(960, 560, 1800), actors=[SA(500), MI(1100, 380)], hide=["mama"], fx=[("face", 0.02, "sandy", "wow"), ("walk", 0.2, "sandy", 220, 1.6), ("hop", "w:flowers!", "sandy"), ("hop", "w:everywhere!", "milo")],
      words=[("w:flowers!", "FLOWERS!", .3, .16, .9, "sun")]),
    S("bloom", SC("bloom", 800, -40, 30, stage=[SA(720)]), "I found them! The rain woke up the seeds, and now, they are flowers!", who="sandy", beat="solution", tag="Sandy: I found them",
      actors=[SA(720)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:found", "sandy"), LOOK("w:seeds,", 12), LOOK("w:flowers!", 0)],
      words=[("w:found", "I FOUND THEM!", .26, .2, .6, "sun")]),
    S("paper_pink", (960, 540, 1560), "After a desert rain, the seeds wake up. Little plants spring up, and flowers bloom!", beat="fact", tag="fact: flowers bloom after rain",
      cam2=(960, 550, 1480), props=[prop("bb", A.bloomboard, 960, 640, 1.0)],
      words=[("w:seeds", "SEED", .2, .32, .55, "pill"), ("w:plants", "SPROUT", .5, .26, .55, "pill"), ("w:flowers", "FLOWER!", .8, .2, .55, "sun")]),
    S("paper_pink", (960, 600, 1560), "When do desert flowers bloom? After the rain, or in the snow?", q=True, beat="fact", tag="question: rain or snow", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("bb", A.bloomboard, 960, 780, .8)], fx=[("signs", "w:rain,", ["RAIN", "SNOW"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("bloom", SC("bloom", 860, -40, 30, stage=[SA(720)]), RHYME, who="sandy", beat="solution", tag="the flower rhyme",
      actors=[SA(720)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:sand,", 10), LOOK("w:rocks,", 0), LOOK("w:green,", 12), ("hop", "w:Flowers,", "sandy")],
      words=[("w:sand,", "OVER THE SAND!", .26, .16, .5, "pill"), ("w:rocks,", "OVER THE ROCKS!", .26, .3, .5, "pill"), ("w:green,", "FOLLOW THE GREEN!", .26, .44, .5, "sun")]),
    S("bloom", (960, 560, 1700), who="", sing=SING_PLAY, beat="song", tag="song: follow the green", cam2=(940, 620, 1300),
      actors=[SA(720), MI(1300, 460)], hide=["mama"],
      fx=[("face", 0.02, "sandy", "happy"), ("fly", TB(1), "milo", 1380, 440, 2.0), ("fly", TB(6), "milo", 1260, 480, 2.0), ("hop", TB(2), "sandy"), ("hop", TB(4), "sandy"),
          ("lookat", TB(6), "sandy", 12), ("lookat", TB(9), "sandy", 0), ("hop", TB(12), "sandy"),
          ("word", TB(0), "FOLLOW THE GREEN!", {"x": 560, "y": 260, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "FLOWERS!", .3, .34, .7, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: Mama comes to the flowers
    S("bloom", (1060, 620, 1600), "Sandy brings Mama camel to the flowers. Mama smiles. What a lovely surprise!", trans="iris", beat="ending", tag="Mama sees the flowers",
      cam2=(1060, 630, 1500), actors=[MA(1620), SA(700), MI(1680, 480)], props=HEARTS(1060, 360),
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "mama", -100, 2.0), ("nod", "w:smiles.", "mama"), ("show", "w:smiles.", "h1"), ("show", "w:smiles.", "h2"), UP("w:smiles."), ("hop", "w:surprise!", "sandy")],
      words=[("w:surprise!", "SURPRISE!", .3, .18, .8, "sun")]),
    S("bloom", (1060, 620, 1480), "Mama camel nuzzles Sandy. What a kind little camel, to share the flowers!", beat="ending", tag="Mama nuzzles Sandy",
      cam2=(1060, 630, 1420), actors=[MA(1480), SA(720)], hide=["milo"], props=HEARTS(1110, 300),
      fx=[("face", 0.02, "sandy", "happy"), ("lookat", "w:nuzzles", "mama", 18), ("show", "w:nuzzles", "h1"), ("show", "w:kind", "h2"), UP("w:kind"), ("lookat", "w:share", "mama", 0)],
      words=[("w:share", "SHARING!", .3, .18, .7, "sun")]),
    S("bloom", SC("bloom", 800, -40, 30), "Mama, look! I followed the green, and I found the flowers!", who="sandy", beat="ending", tag="Sandy: Mama, look!",
      hide=["milo", "mama"], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:look!", -8), ("hop", "w:found", "sandy")],
      words=[("w:green,", "THE GREEN!", .24, .2, .7, "sun")]),
    S("bloom", MB("bloom", 820), "Sandy, you looked closely, and you followed the green. That was your own idea!", beat="ending", tag="Milo: your own idea",
      hide=["sandy", "mama"], fx=[("hop", "w:closely,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .5, .12, .7, "sun")]),
    S("paper", (960, 600, 1560), "Do you remember? Where do the seeds wait for rain? In the ground, or in the trees?", q=True, beat="ending", tag="question: ground or trees", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("ss", A.seedsoil, 960, 700, .7)], fx=[("fromto", 0.02, "#{p}ss-rain", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                             ("fromto", 0.02, "#{p}ss-sp", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                             ("signs", "w:ground,", ["GROUND", "TREES"], 0, "wait:1.8")]),
    S("paper_blue", (960, 600, 1560), "And what gets fatter after the rain? A cactus, or a rock?", q=True, beat="ending", tag="question: cactus or rock", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("cf", A.cactusfat, 960, 920, .8)], fx=[("fromto", 0.02, "#{p}cf-drops", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
                                                                              ("signs", "w:cactus,", ["CACTUS", "ROCK"], 0, "wait:1.8")]),
    S("bloom", (1060, 600, 1700), RHYME, beat="ending", tag="the closing rhyme", cam2=(1060, 610, 1600),
      actors=[MA(1520), SA(720), MI(430, 700)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:sand,", "milo"), ("hop", "w:green,", "sandy"), ("nod", "w:Mama", "mama")],
      words=[("w:sand,", "OVER THE SAND!", .3, .14, .45, "pill"), ("w:rocks,", "OVER THE ROCKS!", .3, .23, .45, "pill"), ("w:green,", "FOLLOW THE GREEN!", .3, .32, .45, "sun")]),
    S("bloom", (1060, 600, 1600), who="", sing=SING_END, beat="song", tag="song: flowers for Mama", cam2=(1060, 610, 1900),
      actors=[MA(1520), SA(720), MI(440, 560)], fx=[("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("hop", 1.0, "milo"), ("nod", 1.6, "mama")],
      words=[(TB(3), "FLOWERS!", .5, .14, .8, "sun")]),
    S("bloom", (1060, 640, 1500), "What a happy day in the desert! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1060, 650, 1440), actors=[MA(1520), SA(720), MI(510, 560)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:happy", "milo"), ("hop", "w:See", "sandy"), ("nod", "w:friends!", "mama")],
      words=[("w:happy", "HAPPY DAY!", .38, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .38, .29, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("bloom", MB("bloom", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1080, 360)], hide=["sandy", "mama"], cam2=MB("bloom", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Sandy and a big pink desert flower on the wet sand; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep23": {"place": "dunes_rain", "cam": (960, 620, 1400),
                "actors": [("calf", 600, 960, .62, False, "")],
                "props": [(lambda p: A.flower(p, "#ff7ab8"), 1170, 1010, 3.0)],
                "words": [("SURPRISE!", 1150, 190, 140, "sun", -5)]},
}
