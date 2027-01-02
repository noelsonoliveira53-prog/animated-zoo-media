"""za_ep19 - Milo's Zoo Adventures: "Where Does Hazel Sleep in the Day?" (theme title "Hazel and the Crunchy Leaf Bed"; cartoon adventure, the 3D
music-and-sync process: "beat"). Night forest week, adventure 2: the second story with Hazel the hedgehog.
The sky turns pink. Hazel and Milo walked far tonight, her old nest is far away, and hedgehogs sleep in the day: she needs a new bed, right here.
Obstacle 1: the top of a little hill: every leaf she puts down blows away (too windy). Obstacle 2: a soft spot by the brook: splash, squish, the ground
is all wet (too wet). Obstacle 3: the open meadow: the sun is up, big and bright, in her eyes (too bright). Low moment: "Too windy, too wet, too bright.
Maybe there is no bed for Hazel." (a little sad and very sleepy, never crying; they sit together in the grass). Then Hazel has her own idea: out of
the wind, dry and shady: under a big bush, and she can make her OWN bed. They gather dry leaves and long dry grass under the big oak, carry it to the
shady hollow under a big bush, and Hazel piles it into a round, cosy nest. She SAYS the rhyme, the tune is played on instruments, she curls up into a
round little ball inside, and Milo says "Good night" in the morning. Nobody is hurt, lost, crying or trapped: Hazel knows where her old nest is (it is
only far), the wind, the puddles and the sun are gentle, and nobody is in danger.

FACTS, read at the source on Nov 28 2026, about 7:45 PM ET by the session's clock (each page fetched by the session's page reader, which quoted these sentences verbatim):
 [LS] Live Science, "Hedgehog Facts", livescience.com/51221-hedgehog.html
   "They are also nocturnal, which means they sleep during the day."   "At night, hedgehogs search for food."
   "Hedgehog homes are usually burrows and nests they build themselves."   "nests are made from leaves, branches and other vegetation."
 [NG] National Geographic, "Hedgehog", nationalgeographic.com/animals/mammals/facts/hedgehog
   "They usually sleep in this position during the day and awaken to search for food at night."
   "If attacked they will curl into a prickly and unappetizing ball that deters most predators."
 [WO] Wildlife Online, "European Hedgehog Nests", wildlifeonline.me.uk/animals/article/european-hedgehog-nests
   "At dawn, a suitable resting site is found where a hedgehog may construct a daytime nest in which to sleep" (fragment)
   "Summer nests are generally loosely constructed balls of grass and leaves."
   "just over one-third of nests were built under bushes or against tree trunks" (fragment)   "In farmland, 75% of nests were built in hedges."
 [SDZ] San Diego Zoo Wildlife Alliance, "Hedgehog", animals.sandiegozoo.org/animals/hedgehog
   "Hedgehogs are active at night—but sleep all day, up to 18 hours!"   "Others prefer to make nests with dead leaves, grasses, and branches."
   "to tuck in its head, legs, and tail to curl into a complete ball, protecting its soft belly" (fragment)
 [WT] Woodland Trust, "Hedgehog": "They emerge in spring but will spend the day sleeping, becoming active after the sun has gone down."
 Said as facts in the film (three fact boards, questions, recap): hedgehogs sleep in the day, all day long, and wake up at night [LS, NG, SDZ, WT];
 hedgehogs make nests to sleep in, from dry leaves and grass, often under a bush or in a hedge [WO, SDZ, LS]; a hedgehog can curl up into a round
 ball, tucking in its head, its legs and its tail [SDZ, NG]. Hazel finding a new day nest at dawn follows [WO].
 NOT said as facts: why a spot is too windy, wet or bright for a hedgehog (that is THIS story: Hazel's own feelings), how a hedgehog carries leaves
 (Milo carries them in his beak; Hazel only pushes the grass along: story, not a fact), anything about danger or predators (the reason in the
 sources for curling up is left out: the film says only that she CAN curl up), hibernation, spines' number, milk or pets.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07 as A7
import art_za_ep13 as A13
import art_za_ep17 as A17
import art_za_ep19 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep19", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Where Does Hazel Sleep in the Day?", "thumb_text": "COSY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Where does Hazel sleep in the day? The sky is turning pink, and sleepy Hazel the hedgehog needs a new bed, right now! Milo helps "
                      "her look. The top of the hill is too windy, the spot by the brook is too wet, and the meadow is too bright... Then Hazel has her "
                      "very own idea. A gentle morning adventure for ages 2-6 about making something yourself, with questions to answer, a count-along, "
                      "moves to copy and a little tune.\n"
                      "Kids see that hedgehogs sleep in the day and wake up at night, that hedgehogs make nests of dry leaves and grass, often under a "
                      "bush or in a hedge, and that a hedgehog can curl up into a round ball.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nLive Science (Hedgehog Facts); National Geographic (Hedgehog); Wildlife Online (European Hedgehog Nests); "
                      "San Diego Zoo Wildlife Alliance (Hedgehog); Woodland Trust (Hedgehog)."),
      "tags": ["hedgehog for kids", "hedgehog cartoon", "hedgehog nest", "where do hedgehogs sleep", "nocturnal animals for kids", "forest animals for kids",
               "animal stories for kids", "bedtime story for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

HZ = lambda x, y, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
# boxes (rig units): hedgehog -250..310 wide, 285 tall; at .72 Hazel reaches 180 left and 223 right of her feet, 205 up
NEST = (760, 955)                         # the new nest under the big bush (a prop, in front of the actors): 760 +- 270 wide, top at about 725
STAGES = {
    "dawnfield": [HZ(620, 940), MI(1120, 600)],
    "windyhill": [HZ(640, 945), MI(1080, 620)],
    "brookside": [HZ(560, 950), MI(1020, 640)],
    "sunnymeadow": [HZ(620, 945), MI(1080, 620)],
    "oakpatch": [HZ(560, 945), MI(1000, 620)],
    "bramble": [HZ(420, 948), MI(1240, 620)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=760, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)        # Hazel's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)           # Milo: low in the frame, under the signs

SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)
YAWN = lambda at, who="hazel": (("to", at, "#{p}hazel-neck", {"rotation": -10, "svgOrigin": "90 -110", "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Hazel yawns")
                                if who == "hazel" else
                                ("to", at, "#{p}milo", {"scaleY": 1.06, "transformOrigin": "50% 100%", "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Milo yawns"))
GLOW = lambda at, pid, n=7: ("to", at, "#{p}%s_w" % pid, {"scale": 1.12, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": n}, "%s pulses" % pid)
GUST = lambda at, n=5: ("to", at, "#{p}gu-g", {"x": "+=60", "duration": .45, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the wind lines blow")
BLOW = lambda at, pid="lf", dx=900, dy=-260: ("to", at, "#{p}%s-l" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "rotation": 540, "duration": 1.6, "ease": "power1.in"}, "the leaf blows away")
TURN = lambda at, n=7: ("to", at, "#{p}gl-r", {"rotation": 30, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the bright rays turn")
SHAKE = lambda at, n=9: ("to", at, "#{p}milo", {"x": "+=14", "duration": .1, "yoyo": True, "repeat": n}, "Milo shakes")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_BED = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},     # leaves and grass, soft and deep (C bar, G bar)
                                {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])    # under a bush, a cosy sleep (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
CNT3 = 0.67                                      # seconds from "One" to "three" (checked against the timing file)

# the board pictures
DAYCARD = lambda x, y, s=1.0: prop("dc", lambda p: A17.skycard(p, False), x, y, s)
NIGHTCARD = lambda x, y, s=1.0: prop("nc", lambda p: A17.skycard(p, True), x, y, s)
NESTCARD = lambda x, y, s=1.0: prop("nk", A.nestcard, x, y, s)
NOGOOD = lambda y=720, s=1.0: [prop("i1", A.gust, 520, y - 60, s), prop("i2", A.drops, 960, y - 140, s * .8), prop("i3", A.glare, 1420, y - 60, s * .6)]
BALL = lambda x, y, s=.72, hidden=False: prop("ball", A.hogball, x, y, s, hidden)
NESTP = lambda s=1.0, hidden=False: prop("nest", A.nestbig, NEST[0], NEST[1], s, hidden)
BYNEST = [HZ(262, 948), MI(1280, 760)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise (first 5 seconds): the pink dawn sky, sleepy Hazel with nowhere to sleep
    S("dawnfield", (760, 700, 1300), "Where will Hazel sleep today? Look! The sky is turning pink. And Hazel is so sleepy!", beat="hook",
      tag="hook: sleepy Hazel at dawn", cam2=(780, 710, 1220), hide=["milo"],
      fx=[("face", 0.02, "hazel", "sleepy"), SCURRY("w:Look!", 60, .9), YAWN("w:sleepy!"), ("face", "w:sky", "hazel", "wow"), ("face", "w:Hazel:2", "hazel", "sleepy")],
      words=[("w:sleep", "SLEEP WHERE?", .56, .16, .7, "sun"), ("w:sleepy!", "SO SLEEPY!", .7, .34, .75, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: morning is coming: Hazel needs a new bed, right here
    S("dawnfield", WIDE, "Hello, I'm Milo! Hazel and I walked far, far tonight. Now the sun is coming up.", trans="iris", beat="goal", tag="dawn: Milo and Hazel far from home",
      cam2=(960, 570, 1800), actors=[HZ(330, 948, .72), MI(1120, 600)],
      fx=[("hop", "w:Hello,", "milo"), ("face", 0.02, "hazel", "happy"), SCURRY("w:Hazel", 280, 1.6), ("face", "w:sun", "hazel", "sleepy")],
      words=[("w:far,", "FAR, FAR!", .62, .14, .7, "pill"), ("w:sun", "GOOD MORNING!", .62, .3, .6, "sun")]),
    S("dawnfield", CH("dawnfield"), "Oh my! My old nest is far away. And hedgehogs sleep in the day! I need a new bed, right here.", who="hazel", beat="goal",
      tag="Hazel: I need a new bed", hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), ("face", "w:far", "hazel", "sleepy"), ("nod", "w:sleep", "hazel"), ("hop", "w:new", "hazel"), ("face", "w:new", "hazel", "happy")],
      words=[("w:far", "FAR AWAY", .74, .22, .75, "pill"), ("w:new", "A NEW BED!", .74, .4, .8, "sun")]),
    S("dawnfield", (800, 700, 1240), "Can you yawn, like Hazel? Yaaawn! Big and sleepy!", q=True, beat="goal", tag="copy me: yawn", pause=3.0,
      cam2=(810, 710, 1180), actors=[HZ(620, 940), MI(1000, 800)],
      fx=[("face", 0.02, "hazel", "sleepy"), YAWN("w:Yaaawn!"), YAWN("w:Yaaawn!", "milo"), YAWN("wait:0.6"), YAWN("wait:0.8", "milo")],
      words=[("w:Yaaawn!", "YAAAWN!", .5, .14, .9, "sun"), ("wait:0.4", "YOUR TURN!", .5, .3, .7, "pill")]),
    S("dawnfield", MB("dawnfield"), "Let's find a bed for Hazel! Can you help us look, friends? Look, look, look!", beat="goal", tag="Milo: let's find a bed",
      hide=["hazel"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:find", "milo"),
                          ("to", "w:Look,", "#{p}milo", {"x": "-=30", "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Milo looks left and right")],
      words=[("w:bed", "A BED!", .74, .2, .9, "sun"), ("w:Look,", "LOOK!", .26, .34, .8, "pill")]),
    S("dawnfield", (700, 640, 1560), "When do hedgehogs sleep? In the day, or at night?", q=True, beat="goal", tag="question: day or night", pause=3.2,
      cam2=(780, 700, 1320), actors=[HZ(620, 940), MI(1000, 800)], fx=[("face", 0.02, "hazel", "sleepy"), YAWN(0.4), ("signs", "w:day,", ["DAY", "NIGHT"], 0, "wait:1.8")]),
    S("paper", (960, 520, 1560), "Hedgehogs sleep in the day. They sleep, and sleep, all day long! At night, they wake up.", beat="fact", tag="fact: hedgehogs sleep all day",
      cam2=(960, 530, 1480), actors=[("hz1", "hedgehog", 600, 800, .62, False), ("hz2", "hedgehog", 1320, 800, .62, False)],
      props=[DAYCARD(560, 430, .9), NIGHTCARD(1340, 430, .9), prop("lid", A17.hog_lids, 600, 800, .62), prop("zz", A17.zzz, 760, 590, .7)],
      fx=[GLOW("w:day.", "dc", 3), ("to", "w:day.", "#{p}zz", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 7}, "the z's float"), GLOW("w:night,", "nc", 3),
          ("hop", "w:wake", "hz2")],
      words=[("w:sleep", "SLEEP ALL DAY", .3, .14, .5, "pill"), ("w:night,", "AWAKE AT NIGHT", .7, .14, .5, "sun")]),
    S("paper", (960, 560, 1560), "Does Hazel need a bed for the day, or for the night?", q=True, beat="fact", tag="question: a bed for the day", pause=3.2, cam2=(960, 570, 1500),
      actors=[("hz2", "hedgehog", 960, 850, .7, False)], props=[DAYCARD(960, 470, .9)],
      fx=[GLOW(0.3, "dc", 9), ("signs", "w:day,", ["NIGHT", "DAY"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: the top of the hill: too windy
    S("windyhill", WIDE, "First, they try the top of a little hill. Whoosh! The wind blows, and blows!", trans="iris", beat="obstacle1", tag="the windy hill",
      cam2=(990, 560, 1800), actors=[HZ(260, 945), MI(80, 600)], props=[prop("gu", A.gust, 1380, 600, 1.0), prop("lf", A.flyleaf, 1150, 760, 1.0)],
      fx=[SCURRY(0.1, 450, 3.0), ("fly", 0.2, "milo", 1000, 620, 3.0), GUST("w:Whoosh!", 9), BLOW("w:Whoosh!", "lf", 1200, -700), ("face", "w:wind", "hazel", "wow")],
      words=[("w:hill.", "THE HILL", .3, .14, .7, "sun"), ("w:Whoosh!", "WHOOSH!", .64, .3, .9, "pill")]),
    S("windyhill", CH("windyhill"), "Brr! Every leaf I put down blows away! It is too windy here.", who="hazel", beat="obstacle1", tag="Hazel: too windy",
      hide=["milo"], props=[prop("lf", A.flyleaf, 900, 935, .9)],
      fx=[("face", 0.02, "hazel", "wow"), BLOW("w:blows", "lf", 600, -380), ("face", "w:windy", "hazel", "sad")],
      words=[("w:Brr!", "BRR!", .74, .2, .9, "sun"), ("w:windy", "TOO WINDY!", .74, .4, .75, "pill")]),
    S("windyhill", (920, 720, 1300), actors=[HZ(640, 945), MI(1150, 870)], say="Can you blow like the wind? Whoosh! Whoosh!", q=True, beat="obstacle1", tag="copy me: blow like the wind",
      pause=3.0, cam2=(920, 730, 1220), props=[prop("gu", A.gust, 1350, 560, .5)],
      fx=[("face", 0.02, "milo", "happy"), GUST(0.2, 13), ("to", "w:Whoosh!", "#{p}milo", {"rotation": -10, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 7}, "Milo sways in the wind"),
          ("face", "w:wind?", "hazel", "happy")],
      words=[("w:Whoosh!", "WHOOSH!", .3, .14, .85, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .7, "pill")]),
    S("windyhill", (920, 700, 1360), actors=[HZ(640, 945), MI(1150, 870)], say="Is the windy hill a good bed for Hazel? Yes, or no?", q=True, beat="obstacle1", tag="question: is the hill a good bed",
      pause=3.2, cam2=(930, 710, 1300), props=[prop("gu", A.gust, 1380, 640, .5)],
      fx=[("face", 0.02, "hazel", "sad"), GUST(0.2, 13), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: by the brook: too wet
    S("brookside", WIDE, "Next, they find a soft, green spot, by a little brook.", trans="iris", beat="obstacle2", tag="by the brook",
      cam2=(990, 560, 1800), actors=[HZ(200, 950), MI(80, 620)],
      fx=[SCURRY(0.1, 380, 2.6), ("fly", 0.2, "milo", 760, 640, 2.8), ("face", 0.6, "hazel", "happy")],
      words=[("w:brook.", "THE BROOK", .66, .14, .75, "sun")]),
    S("brookside", (1000, 720, 1300), "Milo hops in. Splash! Squish, squish! The ground is all wet.", beat="obstacle2", tag="Milo hops: splash, squish",
      cam2=(1010, 730, 1240), actors=[HZ(640, 950), MI(1180, 1000)], props=[prop("sp", A.splash, 1300, 1040, .9, True), prop("dr", A.drops, 1470, 860, .7, True)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:hops", "milo"), ("walk", "w:hops", "milo", 110, .7), ("show", "w:Splash!", "sp", 1.6), ("show", "w:Splash!", "dr", 1.4),
          ("hop", "w:Squish,", "milo"), ("show", "w:wet.", "sp", 1.2), ("face", "w:wet.", "milo", "wow"), ("face", "w:Splash!", "hazel", "wow")],
      words=[("w:Splash!", "SPLASH!", .32, .16, .95, "sun"), ("w:wet.", "ALL WET!", .32, .34, .75, "pill")]),
    S("brookside", CH("brookside", stage=[HZ(560, 950)]), "Drip, drop! A wet bed is no fun. It is too wet here.", who="hazel", beat="obstacle2", tag="Hazel: too wet",
      actors=[HZ(560, 950)], props=[prop("dr", A.drops, 900, 760, .7)],
      fx=[("face", 0.02, "hazel", "wow"), ("to", "w:Drip,", "#{p}dr_w", {"y": "+=60", "duration": .5, "repeat": 3, "ease": "power1.in"}, "the drops fall"), ("face", "w:wet", "hazel", "sad")],
      words=[("w:Drip,", "DRIP, DROP!", .74, .2, .8, "sun"), ("w:wet:2", "TOO WET!", .74, .4, .85, "pill")]),
    S("brookside", (1000, 700, 1360), "Is the ground by the brook wet, or dry?", q=True, beat="obstacle2", tag="question: wet or dry", pause=3.2, cam2=(1010, 710, 1300),
      actors=[HZ(640, 950), MI(1180, 1000)], props=[prop("sp", A.splash, 1300, 1040, .9)],
      fx=[("to", 0.2, "#{p}sp_w", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 13}, "the splash pulses"), ("signs", "w:wet,", ["WET", "DRY"], 0, "wait:1.8")]),
    S("brookside", (1000, 720, 1300), "Can you shake off the water, like Milo? Shake, shake, shake!", q=True, beat="obstacle2", tag="copy me: shake", pause=3.0, cam2=(1010, 730, 1240),
      actors=[HZ(640, 950), MI(1180, 1000)], props=[prop("dr", A.drops, 1330, 820, .6, True)],
      fx=[("face", 0.02, "milo", "happy"), SHAKE("w:Shake,", 15), ("show", "w:Shake,", "dr", 1.4), SHAKE("wait:0.6", 15), ("hop", "wait:1.2", "hazel")],
      words=[("w:Shake,", "SHAKE, SHAKE!", .32, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .32, .3, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: the open meadow: too bright
    S("sunnymeadow", WIDE, "Then, they try the open meadow. Now the sun is up, big and bright!", trans="iris", beat="obstacle3", tag="the sunny meadow",
      cam2=(990, 560, 1800), actors=[HZ(200, 945), MI(80, 620)], props=[prop("gl", A.glare, 1500, 240, 1.2)],
      fx=[SCURRY(0.1, 420, 2.8), ("fly", 0.2, "milo", 900, 640, 2.8), TURN(0.2, 15), ("face", "w:bright!", "hazel", "sleepy")],
      words=[("w:meadow.", "THE MEADOW", .3, .14, .7, "pill"), ("w:sun", "BIG AND BRIGHT!", .4, .3, .66, "sun")]),
    S("sunnymeadow", CH("sunnymeadow"), "Oh! The sun is in my eyes. It is too bright to sleep here.", who="hazel", beat="obstacle3", tag="Hazel: too bright",
      hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), ("face", "w:eyes.", "hazel", "sleepy"), ("blinkslow", "w:eyes.", "hazel", 2), ("face", "w:bright", "hazel", "sad")],
      words=[("w:eyes.", "MY EYES!", .74, .2, .85, "sun"), ("w:bright", "TOO BRIGHT!", .74, .4, .75, "pill")]),
    S("sunnymeadow", (900, 640, 1500), "Is the meadow too bright, or too dark?", q=True, beat="obstacle3", tag="question: bright or dark", pause=3.2, cam2=(910, 650, 1440),
      actors=[HZ(620, 945), MI(1100, 860)], props=[prop("gl", A.glare, 1500, 240, 1.0)], fx=[("face", 0.02, "hazel", "sleepy"), TURN(0.2, 13), ("signs", "w:bright,", ["BRIGHT", "DARK"], 0, "wait:1.8")]),
    S("paper_blue", (960, 560, 1560), "Count the beds that did not work, with Milo! One, two, three!", q=True, beat="obstacle3", tag="count: windy, wet, bright", pause=1.2, cam2=(960, 570, 1500),
      props=NOGOOD(), fx=[("count", "w:One,", 3, CNT3, {"x": 960, "y": 300}), GLOW("w:One,", "i1", 1), GLOW("w:two,", "i2", 1), GLOW("w:three!", "i3", 1)],
      words=[("w:Count", "COUNT!", .2, .36, .8, "sun"), ("w:did", "WINDY, WET, BRIGHT", .5, .8, .6, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: no bed yet (gentle: nobody cries, they sit together)
    S("sunnymeadow", (760, 720, 1300), "Hazel sits down in the grass. She yawns a big yawn. She is so, so sleepy.", beat="low", tag="they sit together in the grass",
      cam2=(780, 730, 1240), actors=[HZ(560, 945), MI(900, 880)],
      fx=[("face", 0.02, "milo", "sad"), ("face", 0.02, "hazel", "sleepy"), ("walk", "w:sits", "milo", -60, .8), YAWN("w:yawns"), YAWN("w:sleepy.")],
      words=[("w:sleepy.", "SO SLEEPY", .62, .14, .66, "sun")]),
    S("sunnymeadow", MB("sunnymeadow", 760, 0, -40, stage=[MI(900, 880)]), "Too windy, too wet, too bright. Maybe there is no bed for Hazel.", beat="low", tag="Milo: maybe there is no bed",
      actors=[MI(900, 880)], fx=[("face", 0.02, "milo", "sad"), ("to", "w:Maybe", "#{p}milo", {"scaleY": .95, "transformOrigin": "50% 100%", "duration": .6}, "Milo droops")],
      words=[("w:windy,", "WINDY, WET, BRIGHT", .5, .14, .55, "pill"), ("w:bed", "NO BED?", .74, .32, .8, "sun")]),
    S("sunnymeadow", (720, 740, 1200), "How do Milo and Hazel feel now? Sad, or happy?", q=True, beat="low", tag="question: sad or happy", pause=3.2, cam2=(730, 750, 1140),
      actors=[HZ(560, 945), MI(840, 880)], fx=[("face", 0.02, "milo", "sad"), ("face", 0.02, "hazel", "sad"), ("signs", "w:Sad,", ["SAD", "HAPPY"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Hazel's own idea: a spot out of the wind, dry and shady, and her OWN bed
    S("sunnymeadow", CH("sunnymeadow", stage=[HZ(560, 945)]), "Wait! I know! No wind, not wet, and shady: under a big bush! And I can make my own bed!", who="hazel", beat="solution",
      tag="Hazel's idea: under a big bush, my own bed", actors=[HZ(560, 945)], props=[prop("bulb", A13.think_bulb, 730, 705, .4, True)],
      fx=[("face", 0.02, "hazel", "sad"), ("face", "w:Wait!", "hazel", "wow"), ("show", "w:Wait!", "bulb"), ("face", "w:bush!", "hazel", "happy"), ("nod", "w:bush!", "hazel"), ("hop", "w:own", "hazel")],
      words=[("w:bush!", "UNDER A BUSH!", .74, .2, .7, "sun"), ("w:own", "MY OWN BED!", .74, .38, .7, "pill")]),
    S("paper_pink", (960, 520, 1560), "Hedgehogs make nests to sleep in. They use dry leaves and grass, often under a bush, or in a hedge.", beat="fact",
      tag="fact: hedgehogs make nests of leaves and grass", cam2=(960, 530, 1480),
      props=[prop("lp", A17.leafpile, 470, 780, 1.0), prop("gr", A.grass, 960, 780, 1.4), NESTCARD(1430, 560, 1.0)],
      fx=[GLOW("w:nests", "nk", 3), GLOW("w:leaves", "lp", 3), GLOW("w:grass,", "gr", 3), GLOW("w:bush,", "nk", 3)],
      words=[("w:leaves", "LEAVES", .2, .2, .55, "pill"), ("w:grass,", "GRASS", .5, .2, .55, "sun"), ("w:bush,", "UNDER A BUSH", .78, .14, .5, "pill")]),
    S("paper_pink", (960, 560, 1560), "What do hedgehogs make their nests with? Rocks, or leaves?", q=True, beat="fact", tag="question: rocks or leaves", pause=3.2, cam2=(960, 570, 1500),
      props=[prop("lp", A17.leafpile, 960, 830, 1.6)], fx=[GLOW(0.3, "lp", 9), ("signs", "w:Rocks,", ["ROCKS", "LEAVES"], 1, "wait:1.8")]),
    S("oakpatch", WIDE, "So off they go, to the big old oak. Crunch, crunch! Lots of dry leaves, and long, dry grass.", trans="iris", beat="solution", tag="under the big oak: dry leaves",
      cam2=(990, 560, 1800), actors=[HZ(160, 945), MI(60, 620)],
      fx=[SCURRY(0.1, 420, 2.8), ("fly", 0.2, "milo", 960, 620, 2.8), ("face", "w:Crunch,", "hazel", "happy"), ("hop", "w:Lots", "hazel")],
      words=[("w:Crunch,", "CRUNCH, CRUNCH!", .36, .14, .66, "sun"), ("w:grass.", "DRY GRASS", .66, .3, .66, "pill")]),
    S("oakpatch", (840, 720, 1360), "Milo picks up leaves in his beak. And Hazel gathers the long grass. Lots and lots!", beat="solution", tag="they gather leaves and grass",
      cam2=(850, 730, 1300), actors=[HZ(520, 945), MI(1000, 880)], props=[prop("bd", A.bundle, 960, 815, .45, True), prop("gr", A.grass, 790, 950, .7)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:picks", "milo"), ("show", "w:beak.", "bd"), ("face", "w:Hazel", "hazel", "happy"),
          ("to", "w:gathers", "#{p}gr_w", {"x": "+=120", "duration": 1.2, "ease": "sine.inOut"}, "the grass moves along"), SCURRY("w:gathers", 120, 1.2), ("hop", "w:Lots", "milo")],
      words=[("w:leaves", "LEAVES!", .3, .14, .8, "sun"), ("w:grass.", "GRASS!", .66, .14, .8, "pill")]),
    S("oakpatch", (840, 720, 1300), "Can you pick up leaves, like Milo? Pick up! Pick up! Pick up!", q=True, beat="solution", tag="copy me: pick up leaves", pause=3.0, cam2=(850, 730, 1240),
      actors=[HZ(520, 945), MI(1000, 880)],
      fx=[("face", 0.02, "milo", "happy"),
          *[("to", f"w:{w}", "#{p}milo", {"rotation": 24, "transformOrigin": "50% 100%", "duration": .2, "yoyo": True, "repeat": 1}, "Milo bends down") for w in ("Pick", "Pick:2", "Pick:3")],
          ("to", "wait:0.3", "#{p}milo", {"rotation": 24, "transformOrigin": "50% 100%", "duration": .2, "yoyo": True, "repeat": 9, "repeatDelay": .2}, "Milo bends on"), ("hop", "wait:1.0", "hazel")],
      words=[("w:Pick", "PICK UP!", .3, .14, .85, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .7, "pill")]),
    S("bramble", WIDE, "Then they carry it all, to the shady spot under a big bush. No wind. Not wet. Not too bright!", trans="iris", beat="solution", tag="the shady spot under the big bush",
      cam2=(960, 570, 1800), actors=[HZ(1500, 948, .72, True), MI(1900, 600)], props=[prop("bd", A.bundle, 1950, 640, .7), prop("gr", A.grass, 1700, 950, .7)],
      fx=[SCURRY(0.1, -900, 3.4), ("fly", 0.2, "milo", 1100, 560, 3.2), ("to", 0.1, "#{p}gr_w", {"x": "-=900", "duration": 3.4, "ease": "none"}, "the grass comes along"),
          ("to", 0.2, "#{p}bd_w", {"x": "-=850", "y": "-=80", "duration": 3.2, "ease": "power2.inOut"}, "the leaves come along"), ("face", "w:wind.", "hazel", "happy")],
      words=[("w:wind.", "NO WIND", .26, .2, .55, "sun"), ("w:wet.", "NOT WET", .5, .2, .55, "pill"), ("w:bright!", "SHADY!", .74, .2, .6, "sun")]),
    S("bramble", (760, 700, 1500), "Hazel piles up the leaves, and the grass. Round and round she goes. Pat, pat, pat!", beat="solution", tag="Hazel piles up the nest",
      cam2=(760, 710, 1480), actors=BYNEST, props=[NESTP(1.0)],
      fx=[("face", 0.02, "hazel", "happy"), ("fromto", 0.1, "#{p}nest_w", {"scale": .35, "transformOrigin": "50% 100%"}, {"scale": .7, "duration": 1.6}, "the pile grows"),
          SCURRY("w:Round", 260, 1.2), ("to", "w:Round", "#{p}nest_w", {"scale": .9, "transformOrigin": "50% 100%", "duration": 1.4}, "the pile grows more"),
          SCURRY("w:goes.", -260, 1.2), ("to", "w:Pat,", "#{p}nest_w", {"scale": 1.0, "transformOrigin": "50% 100%", "duration": 1.0}, "the nest is round"),
          ("to", "w:Pat,", "#{p}nest_w", {"scaleY": .96, "transformOrigin": "50% 100%", "duration": .18, "yoyo": True, "repeat": 5}, "pat, pat, pat"), ("hop", "w:Pat,:3", "milo")],
      words=[("w:Round", "ROUND AND ROUND!", .5, .12, .62, "sun"), ("w:Pat,", "PAT, PAT!", .3, .3, .7, "pill")]),
    S("bramble", (760, 700, 1500), "Look! A round, cosy nest of leaves and grass. Hazel made her very own bed!", beat="solution", tag="the cosy nest is ready",
      cam2=(760, 710, 1480), actors=BYNEST, props=[NESTP(1.0)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", "w:Look!", "milo", "wow"), GLOW("w:cosy", "nest", 3), ("hop", "w:own", "hazel"), ("hop", "w:bed!", "milo")],
      words=[("w:cosy", "A COSY NEST!", .5, .12, .7, "sun"), ("w:own", "HER OWN BED!", .5, .27, .6, "pill")]),
    S("bramble", (760, 700, 1500), "Where did Hazel make her nest? In the brook, or under a bush?", q=True, beat="solution", tag="question: brook or bush", pause=3.2, cam2=(760, 710, 1480),
      actors=BYNEST, props=[NESTP(1.0)], fx=[("face", 0.02, "hazel", "happy"), ("hop", 0.4, "hazel"), GLOW(0.6, "nest", 9), ("signs", "w:brook,", ["BROOK", "BUSH"], 1, "wait:1.8")]),
    S("bramble", MB("bramble", 760, 0, -40, stage=[MI(1240, 880)]), "Hazel, you did it! You made your own bed!", beat="solution", tag="Milo: you did it",
      actors=[MI(1240, 880)], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:did", "milo"), ("face", "w:own", "milo", "happy"), ("hop", "w:bed!", "milo")],
      words=[("w:did", "YOU DID IT!", .26, .2, .8, "sun")]),
    # ------------------------------------------------------------ the song moment: Hazel SAYS the rhyme, then the tune on instruments
    S("bramble", (620, 750, 1240), "Leaves and grass, soft and deep. Under a bush, a cosy sleep!", who="hazel", beat="solution", tag="the leaf bed rhyme", cam2=(630, 755, 1200),
      actors=BYNEST, hide=["milo"], props=[NESTP(1.0)],
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:Leaves", "hazel"), ("nod", "w:Under", "hazel"), ("hop", "w:sleep!", "hazel")],
      words=[("w:Leaves", "LEAVES AND GRASS", .62, .14, .6, "sun"), ("w:Under", "A COSY SLEEP!", .62, .28, .6, "pill")]),
    S("bramble", (900, 600, 1840), who="", sing=SING_BED, beat="song", tag="song: leaves and grass", cam2=(760, 690, 1480),       # a real push in: render 1 failed the pace check here (8.2 s)
      actors=[HZ(300, 948), MI(1300, 700)], props=[NESTP(1.0)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), ("hop", TB(0), "hazel"), ("hop", TB(4), "milo"), ("hop", TB(8), "hazel"), ("hop", TB(12), "milo"),
          GLOW(TB(2), "nest", 3), GLOW(TB(10), "nest", 3), ("fly", TB(6), "milo", 1180, 600, 1.2),
          ("word", TB(0), "LEAVES AND GRASS!", {"x": 900, "y": 240, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "A COSY SLEEP!", .46, .3, .66, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: Hazel curls up into a ball in her nest; Milo says good night in the morning
    S("bramble", (760, 760, 1240), "Hazel steps inside. She turns around, and around. And she curls up, into a round little ball.", beat="ending", tag="Hazel curls up in the nest",
      cam2=(770, 770, 1180), actors=[HZ(262, 948), MI(1190, 780)], props=[NESTP(1.0), BALL(760, 958, .45, True)],
      fx=[("face", 0.02, "hazel", "sleepy"), SCURRY("w:steps", 300, 1.2), ("to", "w:around,", "#{p}hazel", {"opacity": 0, "duration": .3}, "Hazel goes inside"),
          ("show", "w:curls", "ball"), ("face", "w:ball.", "milo", "wow")],
      words=[("w:around,", "AROUND AND AROUND", .5, .12, .6, "sun"), ("w:ball.", "A ROUND BALL!", .3, .3, .66, "pill")]),
    S("paper", (960, 520, 1560), "A hedgehog can curl up, into a round ball. It tucks in its head, and its legs, and its tail.", beat="fact", tag="fact: a hedgehog can curl up into a ball",
      cam2=(960, 530, 1480), actors=[("hz1", "hedgehog", 560, 800, .8, False)], props=[BALL(1360, 800, .8)],
      fx=[("hop", "w:curl", "hz1"), GLOW("w:ball.", "ball", 3), ("to", "w:tucks", "#{p}hz1-neck", {"rotation": 20, "svgOrigin": "90 -110", "duration": .4, "yoyo": True, "repeat": 3}, "the head tucks in"),
          GLOW("w:tail.", "ball", 3)],
      words=[("w:curl", "CURL UP!", .3, .16, .6, "sun"), ("w:ball.", "A ROUND BALL!", .7, .16, .6, "pill")]),
    S("paper", (960, 560, 1560), "Can you curl up small, like Hazel? Tuck in, and curl up!", q=True, beat="fact", tag="copy me: curl up small", pause=3.0, cam2=(960, 570, 1500),
      actors=[("milo", "milo", 640, 860, .8, False, True)], props=[BALL(1300, 860, .8)],
      fx=[("face", 0.02, "milo", "happy"), ("to", "w:Tuck", "#{p}milo", {"scaleY": .78, "scaleX": 1.1, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 5, "repeatDelay": .3}, "Milo curls up small"),
          GLOW("w:curl", "ball", 9)],
      words=[("w:Tuck", "TUCK IN!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .7, "pill")]),
    S("paper", (960, 560, 1560), "Can a hedgehog curl up into a ball? Yes, or no?", q=True, beat="fact", tag="question: can a hedgehog curl up", pause=3.2, cam2=(960, 570, 1500),
      props=[BALL(960, 880, 1.1)], fx=[GLOW(0.3, "ball", 9), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    S("bramble", MB("bramble", 760, 0, -40, stage=[MI(1240, 880)]), "Good night, Hazel! Good night... in the morning! Hee hee!", beat="ending", tag="Milo: good night in the morning",
      actors=[MI(1240, 880)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:night,", "milo"), ("face", "w:morning!", "milo", "wow"), ("hop", "w:Hee", "milo")],
      words=[("w:night,", "GOOD NIGHT!", .26, .2, .8, "sun"), ("w:morning!", "IN THE MORNING!", .26, .36, .6, "pill")]),
    S("bramble", (760, 780, 1100), "Hazel sleeps, all day long, in her crunchy leaf bed. Sleep tight, Hazel!", beat="ending", tag="Hazel sleeps in her leaf bed",
      cam2=(770, 785, 1060), actors=BYNEST, hide=["hazel", "milo"], props=[NESTP(1.0), BALL(760, 958, .45), prop("zz", A17.zzz, 880, 760, .6)],
      fx=[("to", 0.3, "#{p}zz", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 9}, "the z's float"), GLOW("w:Sleep", "ball", 1)],
      words=[("w:bed.", "LEAF BED", .26, .14, .7, "pill"), ("w:Sleep", "SLEEP TIGHT!", .74, .14, .7, "sun")]),
    S("bramble", (960, 600, 1840), "Do you remember? Was the hill too windy, or too wet?", q=True, beat="ending", tag="question: windy or wet", pause=3.2,
      cam2=(800, 700, 1300), actors=[MI(1220, 720)], hide=["hazel"], props=[NESTP(1.0), BALL(760, 958, .45), prop("zz", A17.zzz, 880, 760, .6)],
      fx=[("to", 0.3, "#{p}zz", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 13}, "the z's float"),
          ("hop", "w:remember?", "milo"), ("signs", "w:windy,", ["WINDY", "WET"], 0, "wait:1.8")]),
    S("bramble", (760, 700, 1500), "And what did Hazel make her bed with? Sand, or leaves and grass?", q=True, beat="ending", tag="question: sand or leaves", pause=3.2,
      cam2=(770, 740, 1300), actors=[MI(1240, 640)], hide=["hazel"], props=[NESTP(1.0), BALL(760, 958, .45), prop("zz", A17.zzz, 880, 760, .6)],
      fx=[("to", 0.3, "#{p}zz", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 13}, "the z's float"),
          ("fly", 0.5, "milo", 1200, 820, 1.2), ("signs", "w:Sand,", ["SAND", "LEAVES"], 1, "wait:1.8")]),
    S("bramble", (900, 620, 1800), "Leaves and grass, soft and deep. Under a bush, a cosy sleep!", beat="ending", tag="the closing rhyme", cam2=(900, 640, 1720),
      actors=[MI(1400, 640)], hide=["hazel"], props=[NESTP(1.0), BALL(760, 958, .45), prop("zz", A17.zzz, 880, 760, .6)],
      fx=[("to", 0.3, "#{p}zz", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 9}, "the z's float"),
          ("hop", "w:Leaves", "milo"), ("fly", "w:Under", "milo", 1500, 600, 1.4), ("hop", "w:sleep!", "milo")],
      words=[("w:Leaves", "LEAVES AND GRASS", .4, .13, .58, "sun"), ("w:Under", "A COSY SLEEP!", .4, .25, .58, "pill")]),
    S("bramble", (1000, 680, 1400), who="", sing=SING_END, beat="song", tag="song: hooray", cam2=(1000, 670, 1500), actors=[MI(1300, 680)], hide=["hazel"],
      props=[NESTP(1.0), BALL(760, 958, .45), prop("zz", A17.zzz, 880, 760, .6)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", 1.0, "milo"), ("fly", 1.6, "milo", 1400, 640, 1.2), ("hop", 3.0, "milo")], words=[(TB(3), "HOORAY!", .44, .16, .9, "sun")]),
    S("bramble", MB("bramble", stage=[MI(1240, 620)]), "Sweet dreams, Hazel! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      actors=[MI(1240, 620)], fx=[("hop", "w:next", "milo")], words=[("w:Sweet", "SWEET DREAMS!", .5, .1, .62, "sun"), ("w:See", "SEE YOU SOON!", .5, .22, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("bramble", MB("bramble", w=760, stage=[MI(1240, 620)]), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1240, 620)],
      cam2=MB("bramble", w=1150, stage=[MI(1240, 620)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .74, .2, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Hazel curled up in a round nest of orange leaves; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep19": {"place": "bramble", "cam": (900, 640, 1340),
                "actors": [],
                "props": [(A.nestbig, 760, 960, 1.5), (A.hogball, 760, 965, .7)],
                "words": [("COSY!", 1260, 250, 200, "sun", -5)]},
}
