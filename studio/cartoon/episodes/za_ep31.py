"""za_ep31 - Milo's Zoo Adventures: "Can Tumble Move the Big Log?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant.
A hot day: Milo and Tumble walk to the water hole for a drink, but a big log has fallen right across the path. Tumble pushes it with his
head (it only wiggles), Milo pulls it with a vine in his beak (he is too little), they push a long stick under it and Milo hops on the end
(the stick bends, the log stays still). Low moment: Tumble sits down and feels a little sad ("maybe we can't get to the water"; never
crying; Milo stays with him). Then Tumble watches Milo hold the vine with his beak and has his own idea: Milo holds things with his beak,
he can hold things with his trunk. He wraps his trunk round the end of the log, lifts it and carries it off the path, step by step. They
walk on to the water hole and Tumble drinks with his trunk. Tumble SAYS the rhyme, the tune is played on instruments.
Nobody is hurt, lost, crying or trapped: the log lies still on the ground, nobody is under it, nothing falls; Milo says only an elephant's
trunk can lift a log like that (children push, pull and hop in the copy-me moments, they lift only their own arms).

FACTS, read at the source on Dec 4 2026, about 7:55 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZ] San Diego Zoo Wildlife Alliance, Animals and Plants: African and Asian elephant (animals.sandiegozoo.org/animals/elephant)
   "An elephant's trunk is so strong it can pick up large tree trunks and so agile that it can pick up a single piece of straw."
   "Elephants also use their trunk like we use our hands: to grab, hold, pick up, reach, touch, pull, push, and throw."
   "Elephants also use their trunks to drink, but the water doesn't go all the way up the nose like a straw;" "instead, the elephant sucks
   water only part way up the trunk, curls it toward its mouth, tilts its head up" (and lets the water pour into its mouth).
 [DW]  BBC Discover Wildlife, "Just how and why did the elephant get its remarkable trunk?" (discoverwildlife.com/animal-facts/mammals/how-the-elephant-got-its-trunk)
   "Containing tens of thousands of individual muscles" (the trunk); "it can lift logs weighing more than 300kg"
 [SW]  Scholastic Science World, "Tremendous Trunks" (scienceworld.scholastic.com/issues/2021-22/121321/tremendous-trunks.html; read in part)
   "An elephant's trunk, made up of approximately 40,000 muscles, is capable of lifting more than 700 pounds."
 Said as facts in the film (three fact boards, questions, recap): an elephant's trunk has lots and lots of muscles, tens of thousands [DW, SW];
 an elephant uses its trunk like we use our hands, to grab, to hold and to pick things up [SDZ]; an elephant's trunk is so strong it can pick
 up a big log, and so gentle it can pick up one little piece of straw [SDZ, DW]. Shown as the story (Tumble drinking): the water goes up the
 trunk, the trunk curls to the mouth and the water pours in [SDZ].
 NOT said as facts: an exact number of muscles (the sources differ: 40,000, "tens of thousands", 150,000 fascicles), how heavy a log a calf can
 lift (the log is the story's), anything about vines or sticks. National Geographic and Live Science were not read today (the fetch was
 refused), so they are not cited.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13         # think_bulb
import art_za_ep21 as A21         # waterhole place
import art_za_ep28 as A28         # bushland place, pool
import art_za_ep31 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep31", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Can Tumble Move the Big Log?", "thumb_text": "SO STRONG!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Tumble move the big log? Milo and Tumble the baby elephant are on their way to the water hole, but a big log has fallen right "
                      "across the path! Tumble pushes it with his head, Milo pulls it with a vine, and they try a long stick... but the log stays "
                      "still. Then Tumble has his very own idea. A gentle savanna adventure for ages 2-6 about trying again and finding your own "
                      "way, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that an elephant's trunk has lots and lots of muscles, that an elephant uses its trunk like we use our hands, and "
                      "that a trunk is strong enough to pick up a big log and gentle enough to pick up one little piece of straw.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (African and Asian elephant); BBC Discover Wildlife (how the "
                      "elephant got its trunk); Scholastic Science World (Tremendous Trunks)."),
      "tags": ["elephant for kids", "baby elephant", "elephant trunk", "elephant cartoon", "savanna animals for kids", "strong elephant",
               "animal stories for kids", "kids adventure cartoon", "nature for kids", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y=930, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
GND = 930
STAGES = {
    "savanna": [TU(360), MI(1000, 560)],
    "bushland": [TU(360), MI(1400, 460)],
    "acacia": [TU(480), MI(1100, 460)],
    "rocks": [TU(520, 960), MI(300, 430)],
    "waterhole": [TU(380, 925), MI(260, 600)],
    "zoo_eve": [TU(700, 940), MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo: low in the frame, under the signs

EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
WAG = lambda at, n=7: ("to", at, "#{p}tumble-tail", {"rotation": 22, "svgOrigin": "-268 -390", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble's tail wiggles")
TRUNK0 = lambda deg: ("to", 0, "#{p}tumble-trunk", {"rotation": deg, "svgOrigin": "392 -430", "duration": .01}, "")
TUG = lambda at, n=7: ("to", at, "#{p}milo", {"y": "-=18", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo tugs")

# the log lies across the path in the savanna: from x 706 to 1694 (scale 1.3, 208 tall); Tumble at x 420 reaches its left end with his trunk
LX, LS = 1200, 1.3
LOG = lambda x=LX, y=GND + 8, s=LS, hidden=False: prop("log", A.log, x, y, s, hidden)
WOBBLE = lambda at, n=5: ("to", at, "#{p}log-body", {"rotation": 1.2, "transformOrigin": "50% 100%", "duration": .12, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the log wiggles a little")
VINE = lambda hidden=False: prop("vine", lambda p: A.vine(p, 30, -205), 1600, GND - 200, 1.0, hidden)        # from the log's top right up to Milo's beak
STICK = lambda: prop("stick", lambda p: A.stick(p, True), 860, GND - 4, 1.0)                                # under the log's left end, rising to the left

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 E4:1 D5:1 B4:1 G4:1", "rest": 1},      # push, push, push, pull, pull, pull (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # wrap my trunk and lift it up (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 D5:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Push, push, push! Pull, pull, pull! The big log will not go. Then wrap my trunk, and lift it up, and move it, nice and slow!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: the big log across the path, Tumble looking at it
    S("savanna", (1000, 680, 1800), "Can Tumble move the big log? It is right in the middle of the path!", beat="hook", tag="hook: the big log",
      cam2=(1040, 700, 1600), actors=[TU(440), MI(1650, 600)], props=[LOG(1300)],
      fx=[("face", 0.02, "tumble", "wow"), ("face", 0.02, "milo", "wow"), ("fly", "w:right", "milo", 1450, 620, 1.6), ("lookat", "w:path!", "tumble", 6)],
      words=[("w:big", "THE BIG LOG!", .42, .16, .62, "sun")]),
    S("savanna", (1080, 700, 1560), "Is the log big, or little?", q=True, beat="hook", tag="question: big or little", pause=3.2,
      cam2=(1000, 720, 1900), actors=[TU(440), MI(1560, 724)], props=[LOG(1300)], fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:big,", ["BIG", "LITTLE"], 0, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: a hot day; to the water hole for a drink
    S("bushland", WIDE, "Hello, I'm Milo! And this is Tumble, the baby elephant. It is a hot day, and we are thirsty!", trans="iris", beat="goal", tag="a hot day, thirsty",
      cam2=(960, 560, 1800), fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Tumble,", "tumble"), FLAP("w:hot", 5)],
      words=[("w:Tumble,", "TUMBLE", .38, .5, .62, "pill"), ("w:hot", "A HOT DAY!", .62, .16, .62, "sun")]),
    S("bushland", TH("bushland"), "Let's walk to the water hole, for a big, cool drink!", who="tumble", beat="goal", tag="Tumble: to the water hole",
      hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:walk", "tumble", -60), ("trunk", "w:drink!", "tumble", 0), ("nod", "w:cool", "tumble")],
      words=[("w:water", "THE WATER HOLE!", .74, .2, .56, "sun"), ("w:drink!", "A COOL DRINK!", .74, .36, .56, "pill")]),
    S("bushland", (1000, 640, 1400), "Can you walk, like an elephant? Big steps! Stomp, stomp, stomp!", q=True, beat="goal", tag="copy me: stomp like an elephant", pause=3.0,
      cam2=(1000, 650, 1700), actors=[TU(300), MI(1300, 600)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:walk,", "tumble", 360, 3.6), ("fly", "w:Stomp,", "milo", 1400, 540, 1.6), ("hop", "wait:0.6", "milo"), ("fly", "wait:1.6", "milo", 1300, 620, 1.0)],
      words=[("w:Stomp,", "STOMP, STOMP!", .5, .14, .6, "sun"), ("wait:0.4", "YOUR TURN!", .5, .28, .66, "pill")]),
    S("savanna", WIDE, "But look! A big log has fallen, right across the path to the water!", trans="iris", beat="goal", tag="the log across the path",
      cam2=(1000, 560, 1760), actors=[TU(60), MI(400, 420)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 360, 3.0), ("face", "w:log", "tumble", "wow"), ("fly", "w:across", "milo", 1500, 600, 1.8)],
      words=[("w:log", "A BIG LOG!", .4, .16, .62, "sun"), ("w:across", "IN THE WAY!", .4, .3, .56, "pill")]),
    S("savanna", TH("savanna", stage=[TU(360)]), "Oh no! The log is in the way. We can't get past!", who="tumble", beat="goal", tag="Tumble: we can't get past",
      actors=[TU(360)], props=[LOG()], hide=["milo"], fx=[("face", 0.02, "tumble", "wow"), ("lookat", "w:log", "tumble", 6), ("nod", "w:past!", "tumble")],
      words=[("w:way.", "IN THE WAY!", .78, .2, .56, "pill")]),
    S("paper", (960, 520, 1560), "Tumble is an elephant. And an elephant's trunk has lots and lots of muscles. Tens of thousands!", beat="fact", tag="fact: tens of thousands of muscles",
      cam2=(960, 530, 1440), props=[prop("mb", A.muscleboard, 1010, 580, .9)],
      fx=[("fromto", "w:muscles.", "#{p}mb-lens", {"scale": .6, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": .6, "ease": "back.out"}, "the magnifier shows the muscles")],
      words=[("w:muscles.", "LOTS OF MUSCLES!", .46, .12, .55, "sun"), ("w:thousands!", "TENS OF THOUSANDS!", .46, .23, .5, "pill")]),
    S("paper", (960, 600, 1300), "What has lots and lots of muscles? An elephant's trunk, or its tail?", q=True, beat="fact", tag="question: trunk or tail", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("mb", A.muscleboard, 900, 700, .75)], fx=[("signs", "w:trunk,", ["TRUNK", "TAIL"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: push with his head: the log only wiggles
    S("savanna", (1000, 640, 1500), "Tumble has an idea. He pushes the log, with his head. Push, push, push!", trans="iris", beat="obstacle1", tag="Tumble pushes with his head",
      cam2=(1000, 650, 1400), actors=[TU(300)], props=[LOG()], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:pushes", "tumble", 150, 1.6), ("to", "w:Push,", "#{p}tumble", {"x": "+=16", "duration": .25, "yoyo": True, "repeat": 7}, "Tumble pushes"),
          WOBBLE("w:Push,", 7)],
      words=[("w:head.", "WITH HIS HEAD!", .66, .16, .6, "pill"), ("w:Push,", "PUSH, PUSH!", .66, .3, .6, "sun")]),
    S("savanna", (1200, 760, 1100), "The log wiggles a little. But it does not move!", beat="obstacle1", tag="the log only wiggles",
      cam2=(1200, 770, 1000), props=[LOG()], hide=["milo", "tumble"], fx=[WOBBLE("w:wiggles", 5), WOBBLE("w:move!", 3)],
      words=[("w:wiggles", "WIGGLE...", .3, .16, .7, "pill"), ("w:move!", "NOT MOVING!", .62, .16, .62, "sun")]),
    S("savanna", TH("savanna", stage=[TU(360)]), "Puff! The log is too heavy, to push!", who="tumble", beat="obstacle1", tag="Tumble: too heavy to push",
      actors=[TU(360)], props=[LOG()], hide=["milo"], fx=[("face", 0.02, "tumble", "wow"), FLAP("w:Puff!", 5), ("nod", "w:heavy,", "tumble")],
      words=[("w:heavy,", "TOO HEAVY!", .78, .2, .62, "sun")]),
    S("savanna", (1000, 660, 1400), "Did the log move? Yes, or no?", q=True, beat="obstacle1", tag="question: did it move", pause=3.2,
      cam2=(1000, 670, 1720), actors=[TU(360), MI(1250, 724)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("fly", "w:Yes,", "milo", 1450, 724, 1.6), WAG("wait:1.2", 3)]),
    S("bushland", (900, 640, 1400), "Can you push, like Tumble? Hands out, and push, push, push!", q=True, beat="obstacle1", tag="copy me: push", pause=3.0,
      cam2=(900, 650, 1720), actors=[TU(560), MI(1250, 640)],
      fx=[("face", 0.02, "tumble", "happy"), ("to", "w:push,", "#{p}tumble", {"x": "+=20", "duration": .25, "yoyo": True, "repeat": 9}, "Tumble pushes the air"),
          ("fly", "w:Hands", "milo", 1350, 560, 1.4), ("hop", "wait:0.6", "milo"), ("fly", "wait:1.6", "milo", 1250, 640, 1.0)],
      words=[("w:push,", "PUSH!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: Milo pulls with a vine: too little
    S("acacia", WIDE, "Milo flies to a tree, and finds a long, green vine. Maybe a vine can help!", trans="iris", beat="obstacle2", tag="Milo finds a vine",
      cam2=(980, 560, 1780), actors=[MI(300, 420)], hide=["tumble"], props=[prop("v2", lambda p: A.vine(p, 0, 320), 1310, 360, 1.0)],
      fx=[("face", 0.02, "milo", "happy"), ("fly", "w:flies", "milo", 1180, 560, 2.2), ("hop", "w:vine.", "milo")],
      words=[("w:vine.", "A LONG VINE!", .3, .16, .62, "sun")]),
    S("savanna", (1300, 640, 1300), "Milo ties the vine to the log, and pulls with his beak. Pull, pull, pull!", beat="obstacle2", tag="Milo pulls with the vine",
      cam2=(1300, 640, 1200), actors=[MI(1640, 620)], hide=["tumble"], props=[LOG(), VINE()],
      fx=[("face", 0.02, "milo", "happy"), TUG("w:Pull,", 11), WOBBLE("w:Pull,:3", 3)],
      words=[("w:beak.", "WITH HIS BEAK!", .28, .16, .6, "pill"), ("w:Pull,", "PULL, PULL!", .28, .3, .6, "sun")]),
    S("savanna", MB("savanna", stage=[MI(1610, 700)]), "Oh! I am too little, to pull a big log!", who="milo", beat="obstacle2", tag="Milo: too little to pull",
      actors=[MI(1610, 700)], hide=["tumble"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:little,", "milo"), ("hop", "w:log!", "milo")],
      words=[("w:little,", "TOO LITTLE!", .24, .2, .66, "sun")]),
    S("savanna", (1150, 680, 1400), "Who is bigger? Milo, or the big log?", q=True, beat="obstacle2", tag="question: Milo or the log", pause=3.2,
      cam2=(1150, 690, 1720), actors=[MI(560, 700)], hide=["tumble"], props=[LOG()],
      fx=[("face", 0.02, "milo", "happy"), ("signs", "w:Milo,", ["MILO", "LOG"], 1, "wait:1.8"), ("fly", "w:log?", "milo", 600, 760, 1.6)]),
    S("acacia", (760, 660, 1400), "Can you pull, like Milo? Hold the vine, and pull, pull, pull!", q=True, beat="obstacle2", tag="copy me: pull", pause=3.0,
      cam2=(760, 670, 1720), actors=[TU(460), MI(1150, 640)],
      fx=[("face", 0.02, "tumble", "happy"), ("to", "w:pull,", "#{p}tumble", {"x": "-=18", "duration": .25, "yoyo": True, "repeat": 9}, "Tumble pulls"),
          TUG("w:Hold", 9), ("fly", "wait:0.6", "milo", 1250, 560, 1.2), ("fly", "wait:1.8", "milo", 1150, 640, 1.0)],
      words=[("w:pull,", "PULL!", .26, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: a long stick: it bends, the log stays still
    S("rocks", WIDE, "Next, they find a long stick, by the rocks. Maybe a stick can help!", trans="iris", beat="obstacle3", tag="a long stick by the rocks",
      cam2=(980, 560, 1780), actors=[TU(120, 960), MI(300, 430)], props=[prop("st2", A.stick, 900, 966, 1.0)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 360, 3.0), ("fly", "w:stick,", "milo", 1260, 640, 1.8), ("hop", "w:help!", "milo")],
      words=[("w:stick,", "A LONG STICK!", .5, .14, .62, "sun")]),
    S("savanna", (800, 640, 1300), "They push the stick under the log. Milo hops on the end. One, two, three... boing!", beat="obstacle3", tag="Milo hops on the stick",
      cam2=(800, 650, 1200), actors=[MI(300, 520)], hide=["tumble"], props=[LOG(), STICK()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", "w:hops", "milo", 365, 785, 1.2),
          ("to", "w:boing!", "#{p}stick", {"rotation": -4, "transformOrigin": "100% 100%", "duration": .15, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the stick bends and wobbles"),
          ("hop", "w:boing!", "milo")],
      words=[("w:One,", "1", .44, .16, .8, "sun"), ("w:two,", "2", .56, .16, .8, "sun"), ("w:three...", "3", .68, .16, .8, "sun"), ("w:boing!", "BOING!", .56, .32, .8, "pill")]),
    S("savanna", (900, 760, 1100), "The stick bends, and wobbles. But the big log stays still.", beat="obstacle3", tag="the log stays still",
      cam2=(900, 770, 1000), props=[LOG(), STICK()], hide=["milo", "tumble"],
      fx=[("to", "w:bends,", "#{p}stick", {"rotation": -4, "transformOrigin": "100% 100%", "duration": .15, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the stick wobbles")],
      words=[("w:wobbles.", "WOBBLE!", .3, .16, .7, "pill"), ("w:still.", "STILL...", .62, .16, .7, "sun")]),
    S("savanna", (1100, 660, 1400), "Did the stick move the log? Yes, or no?", q=True, beat="obstacle3", tag="question: did the stick move it", pause=3.2,
      cam2=(1100, 670, 1720), actors=[MI(1250, 724)], hide=["tumble"], props=[LOG(), STICK()],
      fx=[("face", 0.02, "milo", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("hop", "w:Yes,", "milo")]),
    S("rocks", (700, 680, 1400), "Can you hop, like Milo? Hop, hop, and... boing!", q=True, beat="obstacle3", tag="copy me: hop", pause=3.0,
      cam2=(700, 690, 1720), actors=[TU(420, 960), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:hop,", "milo"), ("hop", "w:hop,:2", "milo"), ("hop", "w:boing!", "milo"), ("hop", "w:boing!", "tumble"),
          ("fly", "wait:0.6", "milo", 1200, 520, 1.2), ("fly", "wait:1.8", "milo", 1100, 600, 1.0)],
      words=[("w:hop,", "HOP!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .66, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: Tumble a little sad (gentle: nobody cries, Milo stays)
    S("savanna", (760, 660, 1400), "Tumble sits down, by the log. He pushed, and pulled, and tried a stick. Tumble feels a little sad.", trans="iris", beat="low", tag="Tumble sits, a little sad",
      cam2=(770, 670, 1320), actors=[TU(380), MI(1300, 560)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "sad"), ("to", 0.3, "#{p}tumble", {"y": "+=14", "duration": .8}, "Tumble sits down"), ("lookat", "w:pushed,", "tumble", -8),
          ("lookat", "w:sad.", "tumble", 10), ("fly", "w:stick.", "milo", 1300, 724, 1.6)],
      words=[("w:sad.", "A LITTLE SAD", .5, .14, .66, "pill")]),
    S("savanna", TH("savanna", w=1040, dy=120, stage=[TU(380, 944)]), "We tried, and tried. Maybe we can't get to the water.", who="tumble", beat="low", tag="Tumble: maybe we can't",
      actors=[TU(380, 944)], hide=["milo"], props=[LOG()], fx=[("face", 0.02, "tumble", "sad"), ("nod", "w:tried.", "tumble"), ("lookat", "w:Maybe", "tumble", 10)],
      words=[("w:tried.", "WE TRIED...", .76, .2, .66, "pill")]),
    S("savanna", (760, 640, 1300), "It's okay, Tumble. I am right here with you. Let's think, together.", who="milo", beat="low", tag="Milo: let's think together",
      cam2=(760, 650, 1240), actors=[TU(380, 944), MI(1350, 724)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1250, 724, 1.2), ("hop", "w:right", "milo"), ("face", "w:think,", "tumble", "happy"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .32, .14, .66, "sun"), ("w:think,", "LET'S THINK!", .32, .28, .6, "pill")]),
    S("savanna", (760, 680, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(760, 690, 1600), actors=[TU(380, 944), MI(1250, 724)], props=[LOG()], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("hop", "wait:1.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: hold it with his trunk, like a hand
    S("savanna", (1300, 600, 1300), "Milo picks up the vine, with his beak. Tumble watches him, and thinks.", beat="solution", tag="Tumble watches Milo's beak",
      cam2=(1240, 610, 1200), actors=[MI(1640, 620)], hide=["tumble"], props=[LOG(), VINE()],
      fx=[("face", 0.02, "milo", "happy"), TUG("w:picks", 3), ("hop", "w:thinks.", "milo")],
      words=[("w:beak.", "WITH HIS BEAK", .3, .16, .6, "pill"), ("w:thinks.", "HMM...", .3, .3, .7, "sun")]),
    S("savanna", TH("savanna", w=960, stage=[TU(360)]), "I know! Milo holds things with his beak. And I can hold things... with my trunk!", who="tumble", beat="solution", tag="Tumble's idea: my trunk",
      actors=[TU(360)], hide=["milo"], props=[LOG(), prop("bulb", A13.think_bulb, 820, 560, .55, True)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:hold", "tumble", "happy"), ("trunk", "w:trunk!", "tumble", -60), ("hop", "w:trunk!", "tumble")],
      words=[("w:trunk!", "MY TRUNK!", .84, .34, .6, "sun")]),
    S("paper_blue", (960, 520, 1560), "An elephant uses its trunk, like we use our hands: to grab, to hold, and to pick things up!", beat="fact", tag="fact: a trunk like a hand",
      cam2=(960, 530, 1440), props=[prop("hb", A.handboard, 960, 640, .8)],
      fx=[("to", "w:hold,", "#{p}hb-fruit", {"y": -30, "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "both fruits lift")],
      words=[("w:hands", "LIKE A HAND!", .5, .14, .6, "sun"), ("w:grab,", "GRAB", .2, .3, .6, "pill"), ("w:hold,", "HOLD", .5, .3, .6, "pill"), ("w:pick", "PICK UP", .8, .3, .6, "pill")]),
    S("paper_blue", (960, 600, 1300), "What does an elephant use, like a hand? Its trunk, or its ears?", q=True, beat="fact", tag="question: trunk or ears", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hb", A.handboard, 960, 700, .75)], fx=[("signs", "w:trunk,", ["TRUNK", "EARS"], 0, "wait:1.8")]),
    S("savanna", (760, 660, 1100), "Tumble wraps his trunk, around the end of the log. He holds on, tight.", trans="iris", beat="solution", tag="Tumble wraps his trunk round the log",
      cam2=(760, 680, 960), actors=[TU(360)], hide=["milo"], props=[LOG()],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:wraps", "tumble", -20, .6), ("trunk", "w:end", "tumble", 4, .6), ("nod", "w:tight.", "tumble")],
      words=[("w:wraps", "WRAP!", .74, .16, .8, "sun"), ("w:tight.", "HOLD ON TIGHT!", .7, .3, .55, "pill")]),
    S("savanna", (1000, 600, 1600), "Then he lifts... up, up, up! The big log comes off the ground!", beat="solution", tag="Tumble lifts the log",
      cam2=(1000, 600, 1500), actors=[TU(360), MI(1600, 420)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(4), ("trunk", "w:lifts...", "tumble", -12, 1.6),
          ("to", "w:lifts...", "#{p}log-body", {"rotation": 9, "transformOrigin": "100% 100%", "duration": 1.6, "ease": "power2.inOut"}, "the log's end comes up"),
          ("face", "w:big", "milo", "wow"), ("hop", "w:ground!", "milo")],
      words=[("w:up,", "UP, UP, UP!", .3, .16, .62, "sun")]),
    S("savanna", (1100, 600, 1700), "Step by step, Tumble carries the log, off the path. Stomp, stomp!", beat="solution", tag="Tumble carries the log off the path",
      cam2=(1150, 610, 1800), actors=[TU(360), MI(1500, 380)], props=[LOG()],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK0(-12), ("to", 0, "#{p}log-body", {"rotation": 9, "transformOrigin": "100% 100%", "duration": .01}, ""),
          ("walk", "w:Step", "tumble", 300, 3.2), ("to", "w:Step", "#{p}log", {"x": "+=300", "duration": 3.2, "ease": "none"}, "the log goes with him"),
          ("fly", "w:carries", "milo", 1700, 420, 2.0)],
      words=[("w:Step", "STEP BY STEP", .3, .16, .6, "pill"), ("w:Stomp,", "STOMP!", .3, .3, .8, "sun")]),
    S("savanna", WIDE, "Down goes the log, by the grass. Hooray! The path is clear!", beat="solution", tag="the path is clear",
      cam2=(980, 560, 1780), actors=[TU(900), MI(500, 560)], props=[LOG(1700, GND + 20, .9)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "milo", "happy"), ("hop", "w:Hooray!", "milo"), ("hop", "w:Hooray!", "tumble"), ("fly", "w:clear!", "milo", 420, 640, 1.4)],
      words=[("w:Hooray!", "HOORAY!", .5, .14, .8, "sun"), ("w:clear!", "THE PATH IS CLEAR!", .5, .28, .5, "pill")]),
    S("savanna", MB("savanna", stage=[MI(640, 700)]), "Tumble! Your trunk is so strong! Only an elephant can lift a log like that!", who="milo", beat="solution", tag="Milo: your trunk is so strong",
      actors=[MI(640, 700)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:strong!", "milo"), ("hop", "w:elephant", "milo")],
      words=[("w:strong!", "SO STRONG!", .78, .2, .66, "sun")]),
    S("paper_pink", (960, 520, 1560), "An elephant's trunk is so strong, it can pick up big logs. And so gentle, it can pick up one little piece of straw!", beat="fact", tag="fact: so strong, so gentle",
      cam2=(960, 530, 1440), props=[prop("sb", A.strongboard, 960, 800, .9)],
      fx=[("to", "w:strong,", "#{p}sb-big", {"y": -24, "duration": .5, "yoyo": True, "repeat": 3}, "the log lifts"),
          ("to", "w:gentle,", "#{p}sb-small", {"y": -16, "duration": .4, "yoyo": True, "repeat": 3}, "the straw lifts")],
      words=[("w:strong,", "SO STRONG!", .3, .14, .6, "sun"), ("w:gentle,", "SO GENTLE!", .72, .14, .6, "pill")]),
    S("paper_pink", (960, 600, 1300), "Can an elephant's trunk pick up a big log? Yes, or no?", q=True, beat="fact", tag="question: can a trunk lift a log", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.strongboard, 960, 940, .75)], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    S("savanna", (1000, 600, 1500), "Can you wrap your arm, like a trunk? Wrap it around, and lift up high!", q=True, beat="solution", tag="copy me: wrap and lift", pause=3.0,
      cam2=(1000, 610, 1800), actors=[TU(900), MI(500, 600)], props=[LOG(1700, GND + 20, .9)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:wrap", "tumble", 10, .5), ("trunk", "w:lift", "tumble", -100, .7), ("fly", "w:arm,", "milo", 420, 520, 1.4),
          ("hop", "wait:0.8", "milo"), ("fly", "wait:1.6", "milo", 520, 620, 1.0), ("trunk", "wait:1.8", "tumble", 0, .6)],
      words=[("w:wrap", "WRAP AND LIFT!", .5, .14, .6, "sun"), ("wait:0.4", "YOUR TURN!", .5, .28, .66, "pill")]),
    S("savanna", TH("savanna", w=960, stage=[TU(900)]), "We pushed, and pulled. But my strong trunk was the best way!", who="tumble", beat="solution", tag="Tumble: my trunk was the best way",
      actors=[TU(900)], hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), FLAP("w:pushed,", 5), ("trunk", "w:strong", "tumble", -60), ("trunk", "w:way!", "tumble", 0)],
      words=[("w:best", "THE BEST WAY!", .78, .2, .6, "sun")]),
    # ------------------------------------------------------------ the song moment: Tumble SAYS the rhyme, then the tune on instruments
    S("savanna", TH("savanna", w=1000, stage=[TU(900)]), RHYME, who="tumble", beat="solution", tag="the log rhyme",
      actors=[TU(900)], hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:Push,", "tumble"), ("nod", "w:Pull,", "tumble"), ("trunk", "w:wrap", "tumble", -60), ("trunk", "w:slow!", "tumble", 0)],
      words=[("w:Push,", "PUSH!", .78, .16, .62, "pill"), ("w:Pull,", "PULL!", .78, .3, .62, "pill"), ("w:wrap", "WRAP!", .78, .44, .62, "pill"), ("w:lift", "LIFT IT UP!", .5, .14, .6, "sun")]),
    S("savanna", (1100, 600, 1800), who="", sing=SING_PLAY, beat="song", tag="song: wrap and lift", cam2=(1100, 620, 1400),
      actors=[TU(900), MI(500, 560)], props=[LOG(1700, GND + 20, .9)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "milo", "happy"), FLAP(TB(1), 5), ("hop", TB(2), "milo"),
          ("fly", TB(4), "milo", 700, 460, 2.0), ("trunk", TB(6), "tumble", -60, .6), ("fly", TB(8), "milo", 520, 600, 2.0), ("trunk", TB(10), "tumble", 0, .6), ("fly", TB(12), "milo", 640, 520, 1.6),
          ("word", TB(0), "STOMP!", {"x": 1240, "y": 300, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "LIFT IT UP!", .5, .2, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the water hole; Tumble drinks with his trunk
    S("waterhole", WIDE, "Now Tumble and Milo walk on, to the water hole. A big drink, at last!", trans="iris", beat="ending", tag="at the water hole",
      cam2=(960, 560, 1800), actors=[TU(100, 925), MI(300, 420)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 360, 3.2), ("fly", "w:water", "milo", 1150, 560, 2.0), ("hop", "w:last!", "milo")],
      words=[("w:water", "THE WATER HOLE!", .5, .16, .6, "pill"), ("w:last!", "AT LAST!", .5, .3, .7, "sun")]),
    S("waterhole", (760, 720, 1200), "Tumble sucks the water up his trunk, curls his trunk to his mouth, and pours it in. Ahh!", beat="ending", tag="Tumble drinks with his trunk",
      cam2=(760, 730, 1080), actors=[TU(560, 1040)], hide=["milo"], props=[prop("pool", A28.pool, 900, 905, .8)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:sucks", "tumble", 14, .6), ("trunk", "w:curls", "tumble", 70, .9), ("lookat", "w:pours", "tumble", -10), ("trunk", "w:Ahh!", "tumble", 0, .6)],
      words=[("w:sucks", "SLURP!", .76, .16, .8, "sun"), ("w:Ahh!", "AHH!", .76, .32, .8, "pill")]),
    S("waterhole", MB("waterhole", stage=[MI(300, 700)]), "Tumble, you found your own way. That was your own idea!", who="milo", beat="ending", tag="Milo: your own idea",
      actors=[MI(300, 700)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:own", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .76, .2, .7, "sun")]),
    S("paper", (960, 600, 1300), "Do you remember? What has lots and lots of muscles? An elephant's trunk, or a bird's beak?", q=True, beat="ending", tag="question: trunk or beak", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("mb", A.muscleboard, 900, 700, .75)], fx=[("signs", "w:trunk,", ["TRUNK", "BEAK"], 0, "wait:1.8")]),
    S("paper_pink", (960, 600, 1300), "And what can a trunk pick up? A big log, or a big house?", q=True, beat="ending", tag="question: log or house", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.strongboard, 960, 940, .75)], fx=[("signs", "w:log,", ["LOG", "HOUSE"], 0, "wait:1.8")]),
    S("waterhole", (1000, 600, 1800), RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(1020, 610, 1600),
      actors=[TU(460, 925), MI(1150, 700)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Push,", "milo"), FLAP("w:Pull,", 5), ("fly", "w:log", "milo", 1050, 640, 1.6), ("trunk", "w:lift", "tumble", -60), ("trunk", "w:slow!", "tumble", 0)],
      words=[("w:Push,", "PUSH!", .78, .14, .5, "pill"), ("w:Pull,", "PULL!", .78, .24, .5, "pill"), ("w:wrap", "WRAP!", .78, .34, .5, "pill"), ("w:lift", "LIFT IT UP!", .5, .14, .6, "sun")]),
    S("waterhole", (900, 620, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(900, 630, 1800),
      actors=[TU(460, 925), MI(1300, 600)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", 0.4, "tumble", -100, .6), ("hop", 1.0, "milo"), ("fly", 1.6, "milo", 1150, 560, 1.4), FLAP(1.6, 5), ("trunk", 2.6, "tumble", 0, .6)],
      words=[(TB(3), "HOORAY!", .28, .16, .9, "sun")]),
    S("zoo_eve", (900, 640, 1500), "What a strong little elephant! See you on the next adventure, friends!", trans="iris", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1440), actors=[TU(700, 940), MI(1250, 640)], fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:strong", "milo"), ("trunk", "w:See", "tumble", -60)],
      words=[("w:strong", "SO STRONG!", .3, .15, .66, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out and he flies a little
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], hide=["tumble"], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: Tumble's trunk curled round the end of a big log; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep31": {"place": "savanna", "cam": (960, 640, 1300),
                "actors": [("tumble", 380, 930, .8, False, "")],
                "props": [(A.log, 1430, 938, 1.5)],
                "words": [("SO STRONG!", 1180, 260, 150, "sun", -4)]},
}
