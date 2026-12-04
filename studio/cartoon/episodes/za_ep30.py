"""za_ep30 - Milo's Zoo Adventures: "Can Clover Find the Hen's Eggs?" (cartoon adventure, the 3D music-and-sync process: "beat"). Farm week, adventure 4.
Penny the hen has made a new nest, laid her eggs in it and hidden it very well: a finding game for Clover the lamb, who wants to count the eggs.
Clover looks in the soft hay (only a white feather), in an old bucket by the water trough (only a stripy sock) and behind the big barn door (only
Coco the cat, having a nap; they let her sleep). Low moment: "I looked everywhere. Maybe the nest is too well hidden for me." (a little sad, never crying;
Milo stays with her). Then Clover has her OWN idea: her eyes did not find the nest, so she will use her ears. Everybody is quiet, she listens, hears a
soft cluck, cluck, follows it behind the red barn into the tall grass and finds Penny sitting on her nest, keeping the eggs warm. Penny hops off for a
little drink, Clover counts five eggs, Penny sits back on. The rhyme is SAID, the tunes are played on instruments.
Nobody is hurt, lost, crying or trapped; nobody is in danger: the nest is hidden on purpose (a game Penny starts), the cat only sleeps, nobody touches the eggs.

FACTS, read at the source on Dec 4 2026, about 3:30 PM ET by the session's clock (each page fetched by the session's page reader, which quoted these sentences verbatim):
 [PSU] Penn State Extension 4-H embryology, "How the chicken incubates eggs naturally",
       abe.psu.edu/programs/4-h/get-involved/teachers/embryology/teacher-resources/supporting-subject-matter/incubation/how-the-chicken-incubates-eggs-naturally
   "the female bird selects the nest site and lays a clutch of eggs (usually 8 to 13 eggs), one egg per day."
   "Once she has a clutch of eggs, she begins sitting on the egg full time, leaving only for food and water."
   "The hen's body temperature is 105°F to 106°F."   "When the hen sits on the eggs, she heats the eggs to 100°F to 101°F."
 [AITC] Oklahoma Ag in the Classroom, "Chickens and Eggs", Background, cdn.agclassroom.org/ok/lessons/chickens/background.pdf
   "Chicken producers place nests in their hen houses so the hens will lay their eggs in places that are safe and protected."
   "If the farmer didn't provide a nest, the hen would hide her own nest so carefully that the farmer might not be able to find it."   "Eggs hatch in 21 days."
 [BK] Britannica Kids (Students), "chicken", kids.britannica.com/students/article/chicken/603794:   "The chicks hatch after 21 days."
 [B] Britannica, "chicken", britannica.com/animal/chicken:   "Fertilized embryos develop quickly, and chicks hatch approximately 21 days later."
 [MSD] MSD Veterinary Manual, "Laying and Reproduction in Backyard Poultry":   "the incubation period for chickens is 21 days"
       "The term "broody" refers to a hen that stops laying eggs so that it can sit on eggs"
 [OM] Omlet, "How to naturally incubate chicken eggs": "The hen will then sit on the eggs for 21 days - only leaving the nest for short periods of time ... to get feed, drink"
 Said as facts in the film (three fact boards, questions, recap): a hen lays her eggs in a nest, and a hen can hide her nest so well that it is very hard
 to find [PSU, AITC]; when a hen sits on her eggs, her warm body heats them [PSU]; a hen sits on her eggs for twenty-one days, then the chicks hatch
 [OM, BK, AITC, B, MSD]. In the story: Penny hops off the nest only for a little drink [PSU: "leaving only for food and water"].
 NOT said as facts: how many eggs a hen lays (PSU: a clutch is usually 8 to 13; the five eggs are THIS story's count-along), that a hen clucks on her
 nest (no page read today says a soft cluck: the cluck is this story), that she turns the eggs, anything about roosters, cats or what hens eat.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13         # think_bulb
import art_za_ep16 as A16         # lamb points, hay, sock, arrow, farm_gold
import art_za_ep18 as A18         # hayyard, trough, barn_day
import art_za_ep30 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep30", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "penny": {"voice": "af_sarah", "speed": .86, "gain": .95}},
      "title": "Can Clover Find the Hen's Eggs?", "thumb_text": "PEEK-A-BOO!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Clover find the hen's eggs? Penny the hen has made a new nest, and she has hidden it very, very well. Clover the lamb looks in the "
                      "soft hay, in an old bucket and behind the big barn door... but she only finds a feather, a sock and a sleepy cat! Then Clover has "
                      "her very own idea. A gentle farm adventure for ages 2-6 about stopping to listen, with questions to answer, a count-along, moves "
                      "to copy and a little tune.\n"
                      "Kids see that a hen lays her eggs in a nest and can hide it very well, that a hen sits on her eggs and her warm body heats them, "
                      "and that the chicks hatch after twenty-one days.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPenn State Extension 4-H (How the chicken incubates eggs naturally); Oklahoma Ag in the Classroom "
                      "(Chickens and Eggs); Britannica Kids (chicken); Britannica (chicken); MSD Veterinary Manual (Laying and Reproduction in Backyard "
                      "Poultry); Omlet (How to naturally incubate chicken eggs)."),
      "tags": ["hen for kids", "chicken for kids", "eggs for kids", "lamb for kids", "farm animals for kids", "farm story for kids", "hen and eggs",
               "animal stories for kids", "counting for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y=945, s=.52, f=False: ("clover", "lamb", x, y, s, f)
HN = lambda x, y=940, s=.6, f=True: ("penny", "hen", x, y, s, f)
HS = lambda x=A.NEST[0], y=A.NEST[1], s=.62, f=True: ("penny", "hen_sit", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
NOOK = [CL(620), HS(), MI(250, 540)]
STAGES = {
    "farm": [CL(520, 935), HN(1180, 930), MI(300, 500)],
    "hayyard": [CL(1080, 940, f=True), MI(1500, 560)],
    "trough": [CL(1130), MI(420, 540)],
    "barn_day": [CL(1300, f=True), MI(1640, 600)],
    "nook": NOOK, "nook_gold": NOOK,
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=880, dx=120, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words in front of her
CHL = lambda place, w=900, dx=-150, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)     # Clover looking left: her face on the right
PH = lambda place, w=820, dx=-110, dy=20, stage=None: C(place, "penny", "head", w, dx, dy, stage=stage)       # Penny (she faces left): her face on the right, words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo: low in the frame, under the signs

# ---- the nest in the quiet corner (the crate's back is in the place's ground layer)
NX, NY = A.NEST
EGGS = lambda: prop("eg", A.eggs, NX, NY - 46, 1.0)
RIM = lambda: prop("rim", A.nest_front, NX, NY + 25, 1.0)
GRL = lambda x=NX - 130: prop("gl", A.tallgrass, x, NY + 40, 1.0)
GRR = lambda x=NX + 130: prop("gr", A.tallgrass, x, NY + 40, 1.0)
PART = lambda at: [("to", at, "#{p}gl_w", {"x": "-=250", "duration": .9, "ease": "power2.inOut"}, "the grass parts"), ("to", at, "#{p}gr_w", {"x": "+=250", "duration": .9, "ease": "power2.inOut"}, "")]
SWAY = lambda at, n=7: [("to", at, "#{p}%s" % g, {"rotation": r, "transformOrigin": "50% 100%", "duration": .7, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the grass sways" if g == "gl" else "") for g, r in (("gl", 3), ("gr", -3))]
EGGHOP = lambda at, k, n=1: ("to", at, "#{p}eg-e%d" % k, {"y": -34, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, "an egg hops")
def NESTFULL(p):      # the whole nest for the picture boards: the crate, five eggs, the straw rim
    return f'<g id="{p}">{A._crate_back(0, -25)}<g transform="translate(0 -71)">{A.eggs(p + "eg")}</g>{A.nest_front(p + "rim")}</g>'
WIG = lambda at, sel, deg=8, n=9, d=.4, what="": ("to", at, sel, {"rotation": deg, "transformOrigin": "50% 50%", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
PECK = lambda at, n=2: ("to", at, "#{p}penny-neck", {"rotation": 16, "svgOrigin": "70 -240", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Penny bobs her head")
FLAP = lambda at, n=5: ("to", at, "#{p}penny-wing", {"rotation": -22, "svgOrigin": "30 -170", "duration": .12, "yoyo": True, "repeat": 2 * n - 1}, "Penny flaps a wing")
EARS = lambda at: ("to", at, "#{p}clover-ear", {"rotation": -26, "svgOrigin": "170 -350", "duration": .4, "ease": "back.out(2)"}, "Clover's ears go up")
BREATHE = lambda at, who: ("to", at, "#{p}%s" % who, {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .9, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "%s breathes in and out" % who)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_CLUCK = dict(REFRAIN, chords="C G", lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 C5:1 G4:1 E4:1 D5:1 D5:1 B4:1", "rest": 1}])     # cluck, cluck, cluck (C bar, G bar)
SING_NEST = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 E4:1 G4:1 C5:1 D5:1 D5:1 B4:1", "rest": 1},       # cluck, cluck, cosy nest (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 A4:1 C5:1 F5:1 E5:1 C5:1 C5:1", "rest": 1}])      # warm eggs have a little rest (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
CNT5 = 1.19                                      # seconds from "One" to "five" (set from the timing file)
RHYME = "Cluck, cluck, cosy nest. Warm eggs have a little rest!"

HAY = lambda: prop("hy", A16.hay, 700, 952, 1.0)
BUCKET = lambda: prop("bk", A.bucket, 1660, 958, 1.0)
CAT = lambda: prop("ct", A.cat, 750, 936, .9)
ZZ = lambda at, n=9: ("to", at, "#{p}ct-zz", {"y": -26, "opacity": .4, "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the little z's float")
PURR = lambda at, n=9: ("to", at, "#{p}ct-body", {"scaleY": 1.05, "transformOrigin": "50% 100%", "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Coco breathes")

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: a secret nest of eggs, hidden in the tall grass
    S("nook", (1380, 800, 760), "Can Clover find the hen's eggs? Look! A secret nest, hidden in the tall grass!", beat="hook", tag="hook: the secret nest",
      cam2=(1330, 740, 1250), actors=[], props=[EGGS(), RIM(), GRL(), GRR()],
      fx=[*PART(0.15), EGGHOP("w:eggs?", 1), EGGHOP("w:eggs?", 3), EGGHOP("w:Look!", 0, 2), EGGHOP("w:Look!", 2, 2), EGGHOP("w:Look!", 4, 2), EGGHOP("w:hidden", 1), EGGHOP("w:hidden", 3)],
      words=[("w:eggs?", "THE HEN'S EGGS?", .5, .16, .62, "sun"), ("w:secret", "A SECRET NEST!", .5, .3, .7, "pill")]),
    S("farm", (760, 660, 1300), "But where is it? Clover does not know! Can you help her look?", beat="hook", tag="hook: where is the nest",
      cam2=(800, 640, 1560), actors=[CL(520, 935), MI(1060, 560)],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", "w:where", "clover", -12), ("lookat", "w:Clover", "clover", 8), ("hop", "w:help", "milo"), ("hop", "w:look?", "clover")],
      words=[("w:where", "WHERE IS IT?", .5, .14, .8, "sun"), ("w:help", "CAN YOU HELP?", .5, .3, .66, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Penny has hidden her nest; Clover wants to find it and count the eggs
    S("farm", WIDE, "Hello, I'm Milo! Today I am on the sunny farm, with Clover the lamb.", trans="iris", beat="goal", tag="the farm: Milo and Clover",
      cam2=(960, 570, 1800), hide=["penny"], fx=[("hop", "w:Hello,", "milo"), ("hop", "w:Clover", "clover")],
      words=[("w:sunny", "THE SUNNY FARM", .62, .12, .7, "sun"), ("w:Clover", "CLOVER", .3, .57, .62, "pill")]),
    S("farm", (900, 660, 1500), "And here comes Penny the hen. Cluck, cluck! Penny has a secret.", beat="goal", tag="Penny the hen comes",
      cam2=(920, 670, 1420), actors=[CL(520, 935), HN(1800, 930), MI(330, 650)],
      fx=[("walk", 0.1, "penny", -560, 3.0), FLAP("w:Cluck,"), ("hop", "w:Cluck,", "clover"), PECK("w:secret."), ("face", "w:secret.", "clover", "wow")],
      words=[("w:Penny", "PENNY THE HEN", .64, .16, .66, "sun"), ("w:secret.", "A SECRET!", .6, .32, .8, "pill")]),
    S("farm", PH("farm"), "I made a new nest, and I laid my eggs in it. But I hid it very, very well!", who="penny", beat="goal", tag="Penny: I hid my nest",
      hide=["clover", "milo"], fx=[PECK("w:nest,"), FLAP("w:eggs"), PECK("w:well!")],
      words=[("w:nest,", "A NEW NEST", .28, .24, .66, "pill"), ("w:hid", "HIDDEN!", .28, .42, .85, "sun")]),
    S("farm", CH("farm"), "A game! I will find your nest, Penny. And I will count your eggs!", who="clover", beat="goal", tag="Clover: I will find your nest",
      hide=["milo", "penny"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:game!", "clover"), ("nod", "w:find", "clover"), ("nod", "w:count", "clover")],
      words=[("w:find", "FIND THE NEST!", .72, .22, .66, "sun"), ("w:count", "COUNT THE EGGS!", .72, .4, .6, "pill")]),
    S("farm", (840, 700, 1500), "Who hid the nest? Penny, or Clover?", q=True, beat="goal", tag="question: Penny or Clover", pause=3.2,
      cam2=(840, 710, 1420), actors=[CL(480, 935), HN(1200, 930)], fx=[("face", 0.02, "clover", "happy"), ("hop", 0.5, "clover"), FLAP("w:Penny,"), ("signs", "w:Penny,", ["PENNY", "CLOVER"], 0, "wait:1.8")]),
    S("paper", (960, 520, 1560), "A hen lays her eggs in a nest. And a hen can hide her nest so well, that it is very hard to find!", beat="fact", tag="fact: a hen lays her eggs in a nest",
      cam2=(960, 530, 1480), actors=[("penny", "hen", 500, 800, .8)], props=[prop("nf", NESTFULL, 1180, 800, 1.1), prop("gl", A.tallgrass, 1040, 830, 1.2, True), prop("gr", A.tallgrass, 1320, 830, 1.2, True)],
      fx=[PECK("w:lays"), ("to", "w:eggs", "#{p}nf", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 3}, "the nest pulses"),
          ("show", "w:hide", "gl"), ("show", "w:hide", "gr"), FLAP("w:hard")],
      words=[("w:nest.", "A NEST!", .7, .2, .8, "sun"), ("w:hard", "HARD TO FIND!", .3, .22, .66, "pill")]),
    S("paper", (960, 560, 1560), "Where does a hen lay her eggs? In a nest, or in a sock?", q=True, beat="fact", tag="question: nest or sock", pause=3.2, cam2=(960, 570, 1500),
      props=[prop("nf", NESTFULL, 640, 860, 1.0), prop("sk", A16.sock, 1400, 700, .9)],
      fx=[WIG(0.4, "#{p}sk_w", 8, 13, .5, "the sock wiggles"), ("signs", "w:nest,", ["NEST", "SOCK"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: the soft hay (only a feather)
    S("hayyard", WIDE, "First, they look in the soft hay. Hay is a cosy place for a nest!", trans="iris", beat="obstacle1", tag="the hay yard",
      cam2=(900, 570, 1780), actors=[CL(1520, 940, f=True), MI(1750, 460)], props=[prop("ft", A.feather, 700, 770, .6), HAY()],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.1, "clover", -440, 3.2), ("fly", 0.2, "milo", 1500, 560, 2.8), ("hop", "w:cosy", "milo")],
      words=[("w:hay.", "THE SOFT HAY", .6, .12, .7, "sun"), ("w:cosy", "A COSY PLACE", .64, .27, .62, "pill")]),
    S("hayyard", CHL("hayyard"), "Sniff, sniff. I see something white in the hay! Is it an egg?", who="clover", beat="obstacle1", tag="Clover: something white in the hay",
      hide=["milo"], props=[prop("ft", A.feather, 700, 770, .6), HAY()],
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Sniff,", "clover"), ("face", "w:see", "clover", "wow"), WIG("w:white", "#{p}ft_w", 6, 9, .3, "something white wiggles")],
      words=[("w:white", "SOMETHING WHITE!", .36, .16, .6, "sun"), ("w:egg?", "AN EGG?", .36, .32, .8, "pill")]),
    S("hayyard", (800, 640, 1300), "Clover pulls it out. It is not an egg. It is a feather!", beat="obstacle1", tag="it is a feather",
      cam2=(800, 620, 1220), hide=["milo"], props=[prop("ft", A.feather, 700, 770, .6), HAY()],
      fx=[("face", 0.02, "clover", "wow"), ("to", "w:pulls", "#{p}ft_w", {"y": "-=250", "x": "+=60", "duration": 1.0, "ease": "power2.out"}, "the feather comes out"),
          WIG("w:not", "#{p}ft", 14, 11, .35, "the feather wiggles"), ("to", "w:feather!", "#{p}ft_w", {"scale": 1.5, "transformOrigin": "50% 50%", "duration": .3, "ease": "back.out(2)"}, "the feather grows")],
      words=[("w:not", "NOT AN EGG", .7, .16, .66, "pill"), ("w:feather!", "A FEATHER!", .7, .32, .8, "sun")]),
    S("hayyard", (820, 660, 1300), "What did Clover find? An egg, or a feather?", q=True, beat="obstacle1", tag="question: egg or feather", pause=3.2, cam2=(820, 670, 1240),
      hide=["milo"], props=[prop("ft", A.feather, 760, 600, .9), HAY()],
      fx=[("face", 0.02, "clover", "happy"), WIG(0.2, "#{p}ft", 12, 21, .4, "the feather wiggles"), ("signs", "w:egg,", ["EGG", "FEATHER"], 1, "wait:1.8")]),
    S("hayyard", (820, 620, 1300), "Can you blow the feather, like Clover? Puff, puff, puff!", q=True, beat="obstacle1", tag="copy me: blow the feather", pause=3.0, cam2=(800, 600, 1300),
      hide=["milo"], props=[prop("ft", A.feather, 760, 600, .9), HAY()],
      fx=[("face", 0.02, "clover", "happy"), WIG(0.2, "#{p}ft", 12, 25, .4, ""),
          ("to", "w:Puff,", "#{p}ft_w", {"x": "-=110", "y": "-=60", "duration": .5, "ease": "power2.out"}, "the feather floats"), ("to", "w:puff,", "#{p}ft_w", {"x": "-=110", "y": "+=40", "duration": .5, "ease": "power2.out"}, "the feather floats"),
          ("to", "w:puff!", "#{p}ft_w", {"x": "-=110", "y": "-=70", "duration": .5, "ease": "power2.out"}, "the feather floats"),
          ("to", "wait:0.5", "#{p}ft_w", {"x": "+=200", "y": "+=60", "duration": 1.0, "ease": "sine.inOut"}, "the feather floats back"), ("to", "wait:1.7", "#{p}ft_w", {"x": "-=200", "y": "-=80", "duration": 1.0, "ease": "sine.inOut"}, "the feather floats away"),
          ("nod", "w:Puff,", "clover"), ("hop", "wait:0.6", "clover")],
      words=[("w:Puff,", "PUFF, PUFF, PUFF!", .72, .14, .62, "sun"), ("wait:0.4", "YOUR TURN!", .78, .3, .66, "pill")]),
    S("hayyard", MB("hayyard"), "No nest here. But a feather is a clue! Penny was here.", beat="obstacle1", tag="Milo: a feather is a clue",
      hide=["clover"], fx=[("hop", "w:clue!", "milo"), ("hop", "w:here.:2", "milo")], words=[("w:clue!", "A CLUE!", .5, .2, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the old bucket by the water trough (only a sock)
    S("trough", WIDE, "Next, they look by the water trough. An old bucket is lying on its side.", trans="iris", beat="obstacle2", tag="the water trough and the bucket",
      cam2=(1000, 570, 1800), actors=[CL(560), MI(250, 460)], props=[BUCKET()],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.1, "clover", 440, 3.2), ("fly", 0.2, "milo", 420, 540, 2.8), WIG("w:bucket", "#{p}bk", 3, 5, .3, "the bucket rocks")],
      words=[("w:water", "THE WATER TROUGH", .56, .18, .6, "sun"), ("w:bucket", "AN OLD BUCKET", .66, .32, .62, "pill")]),
    S("trough", CH("trough", 900, 150, 20), "Maybe the nest is inside the bucket! Let me peek.", who="clover", beat="obstacle2", tag="Clover: let me peek in the bucket",
      hide=["milo"], props=[BUCKET()], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:inside", "clover"), ("lookat", "w:peek.", "clover", 14)],
      words=[("w:inside", "INSIDE?", .6, .16, .85, "sun")]),
    S("trough", (1400, 720, 1200), "Is it an egg? No! It is a stripy sock. How silly!", beat="obstacle2", tag="it is a sock",
      cam2=(1400, 700, 1120), hide=["milo"], props=[BUCKET(), prop("sk", A16.sock, 1440, 800, .62, True)],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.02, "clover", 12), ("show", "w:No!", "sk"), ("lookat", "w:No!", "clover", 0), WIG("w:stripy", "#{p}sk", 10, 9, .3, "the sock wiggles"),
          ("face", "w:silly!", "clover", "happy"), ("hop", "w:silly!", "clover")],
      words=[("w:sock.", "A STRIPY SOCK!", .4, .14, .7, "sun"), ("w:silly!", "HOW SILLY!", .36, .3, .7, "pill")]),
    S("trough", (1380, 720, 1300), "What was in the bucket? An egg, or a sock?", q=True, beat="obstacle2", tag="question: egg or sock", pause=3.2, cam2=(1380, 730, 1240),
      hide=["milo"], props=[BUCKET(), prop("sk", A16.sock, 1440, 800, .62)],
      fx=[("face", 0.02, "clover", "happy"), WIG(0.2, "#{p}sk", 10, 21, .4, "the sock wiggles"), ("signs", "w:egg,", ["EGG", "SOCK"], 1, "wait:1.8")]),
    S("trough", (1100, 700, 1300), "Can you peek, like Clover? Peek-a-boo!", q=True, beat="obstacle2", tag="copy me: peek-a-boo", pause=3.0, cam2=(1100, 710, 1240),
      actors=[CL(1000), MI(1620, 830)], hide=[],
      fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.3, "clover", 40), ("lookat", "w:Peek-a-boo!", "clover", -8), ("hop", "w:Peek-a-boo!", "clover"),
          ("lookat", "wait:0.3", "clover", 40), ("lookat", "wait:1.2", "clover", -8), ("hop", "wait:1.3", "clover"), ("hop", "wait:1.4", "milo"), ("lookat", "wait:2.1", "clover", 40), ("lookat", "wait:2.7", "clover", 0)],
      words=[("w:Peek-a-boo!", "PEEK-A-BOO!", .5, .12, .85, "sun"), ("wait:0.4", "YOUR TURN!", .5, .27, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: behind the big barn door (only Coco the cat, having a nap)
    S("barn_day", WIDE, "Then they tiptoe into the big barn. Look! Something is behind the barn door.", trans="iris", beat="obstacle3", tag="the barn: behind the door",
      cam2=(900, 570, 1780), actors=[CL(1760, f=True), MI(1840, 480)], props=[CAT(), prop("dr", A.door, 800, 942, 1.0)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.1, "clover", -460, 3.4), ("fly", 0.2, "milo", 1640, 600, 3.0), ("face", "w:Look!", "clover", "wow"), WIG("w:Something", "#{p}dr", 1.2, 7, .25, "the door moves a little")],
      words=[("w:barn.", "THE BIG BARN", .64, .12, .68, "sun"), ("w:behind", "BEHIND THE DOOR?", .68, .28, .58, "pill")]),
    S("barn_day", CHL("barn_day"), "I see something soft and round. Penny, is that you?", who="clover", beat="obstacle3", tag="Clover: Penny, is that you",
      hide=["milo"], props=[CAT(), prop("dr", A.door, 800, 942, 1.0)],
      fx=[("face", 0.02, "clover", "wow"), ("nod", "w:soft", "clover"), ("lookat", "w:Penny,", "clover", -8), WIG("w:Penny,", "#{p}dr", 1.2, 7, .25, "the door moves a little")],
      words=[("w:soft", "SOFT AND ROUND...", .66, .14, .56, "pill"), ("w:Penny,", "PENNY?", .82, .3, .7, "sun")]),
    S("barn_day", (880, 640, 1500), "The door slides open. It is Coco the cat, having a nap! Hush. Let her sleep.", beat="obstacle3", tag="it is Coco the cat",
      cam2=(840, 660, 1300), hide=["milo"], props=[CAT(), prop("dr", A.door, 800, 942, 1.0)],
      fx=[("face", 0.02, "clover", "wow"), ("to", "w:slides", "#{p}dr_w", {"x": "-=440", "duration": 1.1, "ease": "power2.inOut"}, "the door slides open"), ZZ(0.1, 11), PURR(0.1, 11),
          ("face", "w:Hush.", "clover", "happy"), ("lookat", "w:Hush.", "clover", 6)],
      words=[("w:Coco", "COCO THE CAT!", .56, .22, .6, "sun"), ("w:Hush.", "HUSH...", .6, .38, .7, "pill")]),
    S("barn_day", (900, 680, 1400), "Who is behind the door? A hen, or a cat?", q=True, beat="obstacle3", tag="question: hen or cat", pause=3.2, cam2=(900, 690, 1340),
      hide=["milo"], props=[CAT(), prop("dr", A.door, 360, 942, 1.0)], fx=[("face", 0.02, "clover", "happy"), ZZ(0.1, 9), PURR(0.1, 9), ("signs", "w:hen,", ["HEN", "CAT"], 1, "wait:1.8")]),
    S("barn_day", (1250, 700, 1300), "Can you tiptoe, like Clover? Tip, toe, tip, toe.", q=True, beat="obstacle3", tag="copy me: tiptoe", pause=3.0, cam2=(1300, 710, 1260),
      actors=[CL(980), MI(1560, 600)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", "w:Tip,", "clover", 300, 6.0), ("fly", "w:Tip,", "milo", 1750, 560, 5.0)],
      words=[("w:Tip,", "TIP, TOE, TIP, TOE", .4, .12, .7, "sun"), ("wait:0.4", "YOUR TURN!", .4, .27, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: three places, no nest (gentle: nobody cries, Milo stays)
    S("farm", (960, 560, 1840), "No nest in the hay. No nest in the bucket. No nest behind the door.", trans="iris", beat="low", tag="no nest in three places",
      cam2=(980, 570, 1780), hide=["penny"],
      props=[prop("cd", A.card, 1200, 330, .8), prop("i1", A16.hay, 880, 420, .5), prop("i2", A.bucket, 1200, 420, .6), prop("i3", A.door, 1510, 450, .36),
             prop("x1", A.cross, 880, 350, .9, True), prop("x2", A.cross, 1200, 350, .9, True), prop("x3", A.cross, 1510, 340, .9, True)],
      fx=[("face", 0.02, "clover", "sad"), ("show", "w:hay.", "x1"), ("show", "w:bucket.", "x2"), ("show", "w:door.", "x3"), ("lookat", "w:door.", "clover", 12)],
      words=[("w:door.", "NO NEST!", .64, .6, .8, "pill")]),
    S("farm", CH("farm"), "I looked everywhere. Maybe the nest is too well hidden for me.", who="clover", beat="low", tag="Clover: maybe I can not find it",
      hide=["milo", "penny"], fx=[("face", 0.02, "clover", "sad"), ("nod", "w:everywhere.", "clover"), ("lookat", "w:Maybe", "clover", 10)],
      words=[("w:Maybe", "MAYBE NOT?", .74, .26, .8, "pill")]),
    S("farm", (560, 690, 1200), "It's okay, Clover. Penny hid it very well. And I am right here with you.", beat="low", tag="Milo: I am right here",
      cam2=(560, 700, 1140), actors=[CL(360, 940), MI(790, 590)],
      fx=[("face", 0.02, "clover", "sad"), ("fly", 0.2, "milo", 730, 790, 1.2), ("hop", "w:right", "milo"), ("face", "w:here", "clover", "happy")],
      words=[("w:right", "RIGHT HERE", .6, .14, .85, "sun")]),
    S("farm", (520, 720, 1200), "How does Clover feel? A little sad, or sleepy?", q=True, beat="low", tag="question: sad or sleepy", pause=3.2, cam2=(520, 730, 1140),
      actors=[CL(360, 940), MI(770, 860)], fx=[("face", 0.02, "clover", "sad"), ("lookat", 0.4, "clover", 8), ("signs", "w:sad,", ["SAD", "SLEEPY"], 0, "wait:1.8")]),
    S("farm", (600, 700, 1300), "Take a big breath with Clover. In, and out.", q=True, beat="low", tag="copy me: a big breath", pause=3.0, cam2=(600, 710, 1220),
      actors=[CL(420, 945), MI(880, 790)], fx=[("face", 0.02, "clover", "happy"), BREATHE("w:In,", "clover"), BREATHE("w:In,", "milo")],
      words=[("w:In,", "IN...", .4, .14, .9, "sun"), ("w:out.", "AND OUT...", .68, .14, .9, "pill"), ("wait:0.6", "YOUR TURN!", .54, .3, .7, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Clover's own idea: her eyes did not find it, so she listens
    S("farm", (1095, 778, 800), "Wait! My eyes did not find the nest. So I will use my ears! Everybody, be very quiet.", who="clover", beat="solution", tag="Clover's idea: I will use my ears",
      actors=[CL(1300, 945, f=True)], props=[prop("bulb", A13.think_bulb, 1100, 655, .6, True)],
      fx=[("face", 0.02, "clover", "wow"), ("show", "w:Wait!", "bulb"), ("face", "w:So", "clover", "happy"), EARS("w:ears!"), ("nod", "w:quiet.", "clover")],
      words=[("w:ears!", "USE MY EARS!", .26, .32, .66, "sun"), ("w:quiet.", "VERY QUIET...", .26, .48, .62, "pill")]),
    S("farm", (900, 650, 1500), "Clover stands very still. Her ears go up. She listens, and listens.", beat="solution", tag="Clover listens",
      cam2=(800, 670, 1320), actors=[CL(520, 935), MI(1080, 800)],
      fx=[("face", 0.02, "clover", "wow"), EARS("w:ears"), ("lookat", "w:listens,", "clover", -8), ("to", "w:listens.", "#{p}milo", {"rotation": -8, "transformOrigin": "50% 100%", "duration": .5, "ease": "sine.inOut"}, "Milo leans in to listen")],
      words=[("w:still.", "VERY STILL", .5, .2, .66, "pill"), ("w:listens,", "LISTEN...", .52, .35, .8, "sun")]),
    S("farm", CH("farm", 900, 160, 0), "Listen! A soft little sound. Cluck, cluck, cluck!", beat="solution", tag="a soft cluck, cluck",
      hide=["milo", "penny"], props=[prop("nt", A.notes, 1150, 760, .5, True)],
      fx=[("face", 0.02, "clover", "wow"), EARS(0.02), ("show", "w:Cluck,", "nt"), WIG("w:Cluck,", "#{p}nt", 10, 7, .3, "the notes dance"), ("face", "w:cluck!", "clover", "happy")],
      words=[("w:soft", "A SOFT SOUND", .7, .2, .62, "pill"), ("w:Cluck,", "CLUCK, CLUCK!", .72, .78, .7, "sun")]),
    S("farm", (900, 600, 1700), who="", sing=SING_CLUCK, beat="song", tag="song: the cluck tune", cam2=(1040, 620, 1500), actors=[CL(520, 935), MI(300, 500)],
      props=[prop("nt", A.notes, 1500, 520, .7), prop("n2", A.notes, 1200, 640, .5, True)],
      fx=[("face", 0.02, "clover", "happy"), EARS(0.02), WIG(0.1, "#{p}nt", 10, 15, .3125, "the notes dance"), ("show", TB(4), "n2"), WIG(TB(4), "#{p}n2", -10, 9, .3125, ""),
          ("lookat", TB(2), "clover", -10), ("hop", TB(4), "clover"), ("fly", TB(4), "milo", 620, 520, 1.6), ("hop", TB(6), "clover"),
          ("word", TB(0), "CLUCK, CLUCK, CLUCK!", {"x": 900, "y": 250, "size": 70, "cls": "sun", "hold": 2.4})],
      words=[(TB(4), "FROM OVER THERE!", .62, .3, .6, "pill")]),
    S("farm", (800, 700, 1500), "What does Clover hear? Cluck, cluck, or moo, moo?", q=True, beat="solution", tag="question: cluck or moo", pause=3.2, cam2=(800, 710, 1440),
      actors=[CL(520, 935), MI(1150, 820)], props=[prop("nt", A.notes, 1380, 520, .6)],
      fx=[("face", 0.02, "clover", "happy"), EARS(0.02), WIG(0.1, "#{p}nt", 10, 21, .3125, "the notes dance"), ("signs", "w:Cluck,", ["CLUCK", "MOO"], 0, "wait:1.8")]),
    S("nook", WIDE, "Clover follows the sound, behind the red barn, into the tall grass. Step, step, step.", trans="iris", beat="solution", tag="behind the barn, into the tall grass",
      cam2=(1000, 570, 1780), actors=[CL(140), HS(), MI(120, 440)], props=[RIM(), GRL(), GRR()],
      fx=[("face", 0.02, "clover", "happy"), EARS(0.02), ("walk", 0.1, "clover", 480, 5.0), ("fly", 0.2, "milo", 250, 540, 3.0), *SWAY("w:tall")],
      words=[("w:behind", "BEHIND THE BARN", .4, .2, .62, "sun"), ("w:Step,", "STEP, STEP, STEP!", .4, .34, .6, "pill")]),
    S("nook", (1100, 720, 1400), "She peeks through the grass. And there is Penny, sitting on her nest!", beat="solution", tag="Penny on her nest",
      cam2=(1130, 720, 1340), hide=["milo"], props=[RIM(), GRL(), GRR()],
      fx=[("face", 0.02, "clover", "wow"), *SWAY(0.1, 3), *PART("w:there"), PECK("w:Penny,"), ("hop", "w:nest!", "clover")],
      words=[("w:peeks", "PEEK...", .2, .2, .7, "pill"), ("w:Penny,", "PENNY'S NEST!", .62, .16, .66, "sun")]),
    S("nook", CH("nook"), "I found you, Penny! My ears found you!", who="clover", beat="solution", tag="Clover: I found you",
      hide=["milo", "penny"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:found", "clover"), EARS("w:ears"), ("nod", "w:found:2", "clover")],
      words=[("w:found", "I FOUND YOU!", .72, .24, .75, "sun")]),
    S("nook", PH("nook"), "Well done, Clover! I am sitting on my eggs, to keep them warm.", who="penny", beat="solution", tag="Penny: I keep my eggs warm",
      hide=["clover", "milo"], props=[RIM(), prop("wm", A.warm, 1380, 700, .6, True)],
      fx=[PECK("w:done,"), FLAP("w:sitting"), ("show", "w:warm.", "wm"), ("to", "w:warm.", "#{p}wm", {"y": -14, "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "warmth rises")],
      words=[("w:done,", "WELL DONE!", .28, .2, .7, "sun"), ("w:warm.", "WARM EGGS", .28, .38, .7, "pill")]),
    S("paper_blue", (960, 520, 1560), "When a hen sits on her eggs, her warm body heats them. The eggs stay cosy and warm.", beat="fact", tag="fact: her warm body heats the eggs",
      cam2=(960, 530, 1480), actors=[("penny", "hen_sit", 960, 770, 1.0)],
      props=[prop("rim", A.nest_front, 960, 810, 1.25), prop("w1", A.warm, 560, 700, 1.0, True), prop("w2", A.warm, 1360, 700, 1.0, True)],
      fx=[PECK("w:sits"), ("show", "w:warm", "w1"), ("show", "w:warm", "w2"),
          ("to", "w:warm", "#{p}w1", {"y": -18, "duration": .5, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "warmth rises"), ("to", "w:warm", "#{p}w2", {"y": -18, "duration": .5, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, ""),
          FLAP("w:cosy")],
      words=[("w:warm", "A WARM BODY", .28, .2, .6, "pill"), ("w:cosy", "COSY AND WARM!", .74, .2, .6, "sun")]),
    S("paper_blue", (960, 560, 1560), "Why does a hen sit on her eggs? To keep them warm, or to keep them cold?", q=True, beat="fact", tag="question: warm or cold", pause=3.2, cam2=(960, 570, 1500),
      actors=[("penny", "hen_sit", 960, 880, 1.1)], props=[prop("rim", A.nest_front, 960, 924, 1.4)],
      fx=[PECK(0.4), FLAP("w:eggs?"), ("signs", "w:warm,", ["WARM", "COLD"], 0, "wait:1.8")]),
    S("nook", (1170, 700, 1500), "Now I will hop off, for a little drink of water. You may count my eggs, Clover!", who="penny", beat="solution", tag="Penny hops off for a drink",
      cam2=(1190, 710, 1440), hide=["milo"], actors=[CL(620), HN(1730, 945)], props=[EGGS(), RIM()],
      fx=[("face", 0.02, "clover", "happy"), FLAP(0.1), PECK("w:drink"), ("face", "w:count", "clover", "wow"), ("hop", "w:Clover!", "clover")],
      words=[("w:drink", "A LITTLE DRINK", .4, .2, .6, "pill"), ("w:count", "COUNT MY EGGS!", .42, .35, .62, "sun")]),
    S("nook", (1380, 790, 820), "Count the eggs with Clover! One, two, three, four, five!", q=True, beat="solution", tag="count five eggs", pause=1.2,
      cam2=(1380, 780, 900), actors=[], props=[EGGS(), RIM()],
      fx=[("count", "w:One,", 5, CNT5, {"x": 960, "y": 230}), EGGHOP("w:One,", 0), EGGHOP("w:two,", 1), EGGHOP("w:three,", 2), EGGHOP("w:four,", 3), EGGHOP("w:five!", 4)],
      words=[("w:Count", "COUNT!", .2, .3, .8, "sun")]),
    S("nook", CH("nook"), "Five eggs! I counted every one!", who="clover", beat="solution", tag="Clover: five eggs",
      hide=["milo", "penny"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Five", "clover"), ("nod", "w:every", "clover")],
      words=[("w:Five", "FIVE EGGS!", .72, .24, .85, "sun")]),
    S("paper_pink", (960, 520, 1560), "A hen sits on her eggs for twenty-one days. Then, the chicks hatch! Peep, peep!", beat="fact", tag="fact: the chicks hatch after 21 days",
      cam2=(960, 530, 1480), props=[prop("cal", A.calendar, 480, 600, 1.0), prop("ar", A16.arrow, 900, 600, .8), prop("eg1", A.egg, 1360, 600, 1.0), prop("ck", A.chick, 1360, 760, 1.5, True)],
      fx=[("to", "w:twenty-one", "#{p}cal", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the calendar pulses"),
          WIG("w:Then,", "#{p}eg1", 7, 5, .14, "the egg wobbles"), ("hide", "w:hatch!", "eg1"), ("show", "w:hatch!", "ck"),
          ("to", "w:Peep,", "#{p}ck-ch", {"y": -22, "duration": .18, "yoyo": True, "repeat": 5}, "the chick peeps")],
      words=[("w:twenty-one", "21 DAYS", .28, .2, .85, "sun"), ("w:Peep,", "PEEP, PEEP!", .72, .14, .8, "pill")]),
    S("paper_pink", (960, 560, 1560), "How many days until the chicks hatch? Twenty-one, or two?", q=True, beat="fact", tag="question: 21 or 2", pause=3.2, cam2=(960, 570, 1500),
      props=[prop("ck", A.chick, 960, 900, 1.9)],
      fx=[("to", 0.3, "#{p}ck-ch", {"y": -22, "duration": .25, "yoyo": True, "repeat": 25}, "the chick peeps"), ("signs", "w:Twenty-one,", ["21", "2"], 0, "wait:1.8")]),
    S("nook", PH("nook"), "Back on my nest I go. Thank you for finding me so gently, Clover.", who="penny", beat="solution", tag="Penny: back on my nest",
      hide=["clover", "milo"], props=[RIM()], fx=[FLAP(0.1), PECK("w:Thank"), PECK("w:Clover.")],
      words=[("w:Back", "BACK ON MY NEST", .28, .2, .6, "pill"), ("w:Thank", "THANK YOU!", .28, .38, .7, "sun")]),
    # ------------------------------------------------------------ the song moment: Clover SAYS the rhyme, then the tune on instruments
    S("nook", (940, 700, 1500), RHYME, who="clover", beat="solution", tag="the nest rhyme", cam2=(960, 690, 1560), actors=[CL(620), HS(), MI(330, 660)], props=[RIM()],
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Cluck,", "clover"), PECK("w:cosy"), ("nod", "w:Warm", "clover"), ("hop", "w:rest!", "milo")],
      words=[("w:Cluck,", "CLUCK, CLUCK, COSY NEST", .5, .13, .6, "sun"), ("w:Warm", "WARM EGGS REST!", .5, .27, .62, "pill")]),
    S("nook", (960, 580, 1880), who="", sing=SING_NEST, beat="song", tag="song: cosy nest", cam2=(1000, 610, 1700), actors=[CL(620), HS(), MI(340, 540)], props=[RIM(), prop("wm", A.warm, 1380, 690, .7, True)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", TB(2), "clover"), ("hop", TB(4), "milo"), PECK(TB(6)), ("fly", TB(8), "milo", 440, 470, 1.8), ("show", TB(8), "wm"),
          ("to", TB(8), "#{p}wm", {"y": -16, "duration": .625, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "warmth rises"), ("hop", TB(10), "clover"), FLAP(TB(12)), ("hop", TB(14), "clover"), ("hop", TB(14), "milo"),
          ("word", TB(0), "CLUCK, CLUCK, COSY NEST", {"x": 860, "y": 250, "size": 66, "cls": "sun", "hold": 4.6})],
      words=[(TB(8), "WARM EGGS REST!", .54, .27, .66, "pill")]),
    S("nook", (980, 700, 1500), "Who found the nest? Clover, or Coco the cat?", q=True, beat="solution", tag="question: who found the nest", pause=3.2, cam2=(980, 710, 1440),
      hide=["milo"], props=[RIM()], fx=[("face", 0.02, "clover", "happy"), ("hop", 0.5, "clover"), PECK("w:nest?"), ("signs", "w:Clover,", ["CLOVER", "COCO"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ WARM ENDING: the sun goes down, the eggs stay warm
    S("nook_gold", WIDE, "The sun goes down on the farm. Penny sits on her nest, and her eggs stay warm, all night long.", trans="iris", beat="ending", tag="sunset: the eggs stay warm",
      cam2=(1000, 570, 1780), props=[RIM(), prop("wm", A.warm, 1380, 690, .7, True)],
      fx=[("face", 0.02, "clover", "happy"), ("fly", 0.2, "milo", 380, 600, 2.4), PECK("w:Penny"), ("show", "w:warm,", "wm"),
          ("to", "w:warm,", "#{p}wm", {"y": -16, "duration": .5, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "warmth rises"), ("nod", "w:night", "clover")],
      words=[("w:sun", "THE SUN GOES DOWN", .44, .2, .6, "sun"), ("w:warm,", "WARM ALL NIGHT", .46, .34, .62, "pill")]),
    S("nook_gold", MB("nook_gold", w=900), "Clover, your eyes did not find the nest. So you stopped, and you listened. That was your own idea!", beat="ending", tag="Milo: your own idea",
      hide=["clover", "penny"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:stopped,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:listened.", "YOU LISTENED!", .74, .2, .62, "pill"), ("w:idea!", "YOUR IDEA!", .74, .36, .75, "sun")]),
    S("paper", (960, 560, 1560), "Do you remember? Where does a hen lay her eggs? In a nest, or in a sock?", q=True, beat="ending", tag="question: nest or sock again", pause=3.2, cam2=(960, 570, 1500),
      actors=[("penny", "hen", 520, 900, .95)], props=[prop("nf", NESTFULL, 1300, 900, 1.2)],
      fx=[PECK("w:remember?"), FLAP("w:eggs?"), ("signs", "w:nest,", ["NEST", "SOCK"], 0, "wait:1.8")]),
    S("paper_blue", (960, 560, 1560), "And why does a hen sit on her eggs? To keep them warm, or cold?", q=True, beat="ending", tag="question: warm or cold again", pause=3.2, cam2=(960, 570, 1500),
      actors=[("penny", "hen_sit", 960, 880, 1.1)], props=[prop("rim", A.nest_front, 960, 924, 1.4), prop("w1", A.warm, 540, 780, 1.0), prop("w2", A.warm, 1380, 780, 1.0)],
      fx=[PECK(0.4), ("to", 0.2, "#{p}w1", {"y": -18, "duration": .5, "yoyo": True, "repeat": 17, "ease": "sine.inOut"}, "warmth rises"), ("to", 0.2, "#{p}w2", {"y": -18, "duration": .5, "yoyo": True, "repeat": 17, "ease": "sine.inOut"}, ""),
          ("signs", "w:warm,", ["WARM", "COLD"], 0, "wait:1.8")]),
    S("nook_gold", (940, 620, 1700), RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(960, 600, 1800), props=[RIM()],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Cluck,", "milo"), PECK("w:cosy"), ("nod", "w:Warm", "clover"), ("hop", "w:rest!", "clover")],
      words=[("w:Cluck,", "CLUCK, CLUCK, COSY NEST", .5, .12, .56, "sun"), ("w:Warm", "WARM EGGS REST!", .5, .25, .58, "pill")]),
    S("nook_gold", (960, 660, 1500), who="", sing=SING_END, beat="song", tag="song: hooray", cam2=(960, 640, 1700), actors=[CL(620), HS(), MI(420, 540)], props=[RIM()],
      fx=[("face", 0.02, "clover", "happy"), ("hop", 0.6, "clover"), ("hop", 1.0, "milo"), FLAP(1.6), ("hop", 2.4, "clover")], words=[(TB(3), "HOORAY!", .5, .16, .9, "sun")]),
    S("nook_gold", (560, 680, 1300), "What a clever little lamb! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(580, 690, 1240), actors=[CL(620), MI(250, 620)], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:clever", "milo"), ("hop", "w:See", "clover")],
      words=[("w:clever", "A CLEVER LAMB!", .58, .14, .64, "sun"), ("w:See", "SEE YOU SOON!", .58, .28, .6, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    # (render 1: pace_check 10.8 s here, Milo alone on the flat sunset sky after the goodbye in the same sky: now he is in front of the red barn wall and flies a little)
    S("nook_gold", MB("nook_gold", w=760, stage=[MI(1330, 620)]), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MI(1330, 620)],
      cam2=MB("nook_gold", w=1150, stage=[MI(1330, 620)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1250, 650, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1380, 620, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .44, .15, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out (IMPROVE Dec 2: question shots with only sign motion failed pace_check at 8.2-9.2 s)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.16)))

# thumbnail (thumb.py): the promise: Clover peeking through the tall grass at a nest full of eggs; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep30": {"place": "nook", "cam": (1080, 760, 1150),
                "actors": [("lamb", 800, 955, .72, False, "")],
                "props": [(A.eggs, NX, NY - 46, 1.0), (A.nest_front, NX, NY + 25, 1.0), (A.tallgrass, 1700, 975, .9)],
                "words": [("PEEK-A-BOO!", 1260, 150, 150, "sun", -4)]},
}
