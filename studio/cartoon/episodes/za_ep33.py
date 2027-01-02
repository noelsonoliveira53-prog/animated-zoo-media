"""za_ep33 - Milo's Zoo Adventures: "Who Has the Biggest Ears in the Desert?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel meets Finn the fennec fox.
Two tall ears are poking up behind a sand hill near Sandy's camp, and Sandy wants to know whose they are. Every time she and Milo come close,
the ears pop down and are gone. Obstacle 1: they follow little footprints over the sand: the footprints stop at a hill, the ears are gone.
Obstacle 2: the ears show by the tall cactus (prickly: they look from where they are, nobody goes close): nobody is there. Obstacle 3: a
little sand hill with a round door, the ears peek over the top; Sandy calls hello: the ears pop down again. Low moment: Sandy is a little sad
("maybe the ears don't want to meet me"; never crying; Milo stays with her). Then Sandy has her own idea: every time they come close the
ears hide, so she will sit still and wait, quiet as can be. The sun goes down, the evening is cool, and out of the round door comes Finn the
fennec fox, who was asleep in his den all the hot day. He shows how he digs; they are friends. Sandy SAYS the rhyme, the tune is played on
instruments. Nobody is hurt, lost, crying or trapped: the fox is at home in his den the whole time, Mama camel is at the camp and comes at
night; the children's copy-me moves are on the spot (hands up like ears, look left and right, finger on the lips, dig).

FACTS, read at the source on Dec 5 2026, about 3:35 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SNZ] Smithsonian's National Zoo, Fennec fox (nationalzoo.si.edu/animals/fennec-fox; the reader's stored copy of Nov 27 2026)
   "They have the largest ears relative to their body size of any member of the canid family"
   "... which they use to dispel heat and track down prey underneath the sand."
   "Nocturnal animals, fennec foxes will hide out in burrows during daylight to avoid the hottest portion of the day."
   "They create the burrows themselves, often digging out a series of tunnels ..."
   "Fennec foxes are the smallest of the canids and live in deserts and arid regions of Africa and Arabia."
 [SDZ] San Diego Zoo Wildlife Alliance, Fennec fox (animals.sandiegozoo.org/animals/fennec-fox)
   "The fennecs are most recognizable by their large ears, reaching 4 to 6 inches in length."
   "Those ears not only help them listen for prey underground, but also serve to dissipate excess heat of the desert."
   "They burrow into sand dunes during the day, to avoid the extreme heat."  "These cool dens can be up to 3 feet deep."
   "Fennec foxes are mostly nocturnal animals."  "They emerge from their dens at dusk to begin the search for food."
   "While it is the smallest fox in the world, the fennec fox possesses tons of cuteness and charm."
 [NG]  National Geographic, Fennec fox (nationalgeographic.com/animals/mammals/facts/fennec-fox; the reader's stored copy of Dec 5 2026)
   "Their distinctive, batlike ears radiate body heat and help keep the foxes cool."
   "The fox's feet are also effective shovels for frequent digging—fennec foxes live in underground dens."
   "The fennec fox is the smallest of all the world's foxes"
 [NGK] National Geographic Kids, Fennec fox (kids.nationalgeographic.com/animals/mammals/facts/fennec-fox)
   "Their batlike ears radiate body heat and help keep the foxes cool."  "They are nocturnal and avoid the daytime heat of the desert environment."
 Said as facts in the film (three fact boards, questions, recap): a fennec fox has very big ears, the ears let heat out and help the fox stay
 cool [SNZ, SDZ, NG, NGK]; a fennec fox digs a den in the sand and stays inside in the hot day, where it is cool [SNZ, SDZ, NG]; a fennec
 fox comes out at night, when the desert is cool [SDZ, SNZ, NGK]. Said by Milo: the fennec fox is the smallest fox in the world [SDZ, NG].
 NOT said as facts: that the fennec fox has the biggest ears in the desert (no page says it; the title is the story's question, and "the
 biggest ears I have ever seen" is Sandy's own word), ear sizes in numbers, hearing prey under the sand (it is in the ears lesson zc_ep12),
 what a fennec eats, furry feet, how deep a den is. "Finn", the hills, the footprints and the waiting are the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23                # sandflat, rocky
import art_za_ep27 as A27         # hotdunes, cactusspot, dusk, saguaro
import art_zc_ep12                # the fennec rig
import art_za_ep33 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep33", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88},
               "finn": {"voice": "af_sky", "speed": .9, "pitch": 6, "formant": 1.25, "gain": .95}},
      "title": "Who Has the Biggest Ears in the Desert?", "thumb_text": "PEEK!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has the biggest ears in the desert? Two tall ears are peeking over a sand hill, and Sandy the baby camel wants to know "
                      "whose they are. She follows little footprints, looks by the tall cactus and finds a sand hill with a round door... but every "
                      "time, the ears pop down and are gone! Then Sandy has her very own idea. A gentle desert adventure for ages 2-6 about being "
                      "quiet and patient, with questions to answer, moves to copy, footprints to count and a little tune.\n"
                      "Kids see that a fennec fox has very big ears that let heat out and help it stay cool, that a fennec fox digs a den in the "
                      "sand and stays inside in the hot day, and that it comes out at night, when the desert is cool.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (fennec fox); San Diego Zoo Wildlife Alliance (fennec fox); "
                      "National Geographic (fennec fox); National Geographic Kids (fennec fox)."),
      "tags": ["fennec fox", "fennec fox for kids", "desert fox", "big ears", "baby camel", "camel for kids", "desert animals for kids", "desert for kids",
               "night animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GND = 935
SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
FX = lambda x, y=GND, s=.5, f=False: ("finn", "fennec", x, y, s, f)
UP = 172                       # how far Finn stands up behind a hill so that his ears (and only his ears) show over the top
PEEK = lambda hx: FX(hx - 76, GND - UP)          # the ears over the middle of the hill at hx
HID = lambda hx: FX(hx - 76, GND)                # all of him behind the hill
H1, H2, H3, H4 = 1420, 1500, 1440, 1380          # the hills: camp, sand flat, by the cactus, the den
STAGES = {
    "hotdunes": [SA(790), PEEK(H1), MI(960, 420), MA(290, 905, .8, False)],
    "sandflat": [SA(480), PEEK(H2), MI(900, 420)],
    "cactusspot": [SA(360), PEEK(H3), MI(700, 420)],
    "rocky": [SA(520), PEEK(H4), MI(900, 420)],
    "dusk": [SA(500), HID(H4), MI(790, GND)],
    "night": [SA(380), FX(1060, GND, .62), MI(740, GND), MA(1640)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=820, dx=-40, dy=30, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face, room for words on the left
FC = lambda place, w=620, dx=-30, dy=-40, stage=None: C(place, "finn", "head", w, dx, dy, stage=stage)       # Finn's face and ears
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
EARS = lambda hx, w=820: (hx, GND - 330, w)       # a close view of the ears over a hill

HILL = lambda hx, tone="day": prop("hill", lambda q: A.hill(q, tone), hx, GND + 26, 1.0)
DEN = lambda hx=H4, tone="day": prop("den", lambda q: A.denhill(q, tone), hx, GND + 26, 1.0)
SAG = lambda x=960: prop("sag", A27.saguaro, x, GND, .7)
LOOK = lambda at, a: ("lookat", at, "sandy", a)
EAR_O = {"ear": "128 -256", "ear2": "176 -262"}
def WIGGLE(at, n=2): return [("to", at, f"#{{p}}finn-{w}", {"rotation": 10, "svgOrigin": EAR_O[w], "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ears twitch" if w == "ear" else "") for w in EAR_O]
NOFLICK = ("face", 0.05, "finn", "happy")        # a "face" fx turns the engine's idle ear flick off
DROP = lambda at: ("to", at, "#{p}finn_w", {"y": f"+={UP + 6}", "duration": .35, "ease": "power2.in"}, "the ears pop down behind the hill")
RISE = lambda at, d=1.6: ("to", at, "#{p}finn_w", {"y": f"-={UP + 24}", "duration": d, "ease": "sine.out"}, "the ears, then the face, come up over the hill")
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
PUFF = lambda x, y, s=.8: prop("puff", A.sandpuff, x, y, s)
def DIG(at, n=4):
    return [("fromto", 0.02, "#{p}puff", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
            ("to", at, "#{p}puff", {"opacity": 1, "duration": .1}, ""),
            ("fromto", at, "#{p}puff-a,#{p}puff-b,#{p}puff-c", {"x": 40, "y": 60, "scale": .5}, {"x": -30, "y": -30, "scale": 1.1, "duration": .35, "stagger": .1, "repeat": 2 * n - 1, "yoyo": True, "transformOrigin": "50% 50%"}, "sand flies as Finn digs"),
            ("to", at, "#{p}finn-fl", {"rotation": 38, "svgOrigin": "86 -120", "duration": .18, "yoyo": True, "repeat": 4 * n - 1}, "Finn's paws dig")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # hush, hush, quiet and still (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # hello Finn, now we have fun (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Hush, hush, quiet and still. Two tall ears, behind the hill. Wait, wait, till the day is done. Hello, Finn! Now we have fun!"

NIGHT_ALL = [SA(380), FX(1060, GND, .62), MI(740, GND), MA(1640)]
NIGHT3 = [SA(380), FX(1060, GND, .62), MI(740, GND)]
DUSK_OUT = [SA(520), FX(H4 + 490, GND), MI(860, GND)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: two tall ears over a sand hill
    S("hotdunes", EARS(H1, 760), "Who has the biggest ears in the desert? Look! Two tall ears, behind the sand hill!", beat="hook", tag="hook: two tall ears",
      cam2=EARS(H1, 1000), hide=["sandy", "mama", "milo"], actors=[FX(H1 - 130, GND - UP)], props=[HILL(H1)],
      fx=[NOFLICK] + WIGGLE(0.5, 3) + WIGGLE("w:Look!", 3) + WIGGLE("w:hill!", 2) + [("to", 0.3, "#{p}finn_w", {"x": "+=100", "duration": 3.6, "ease": "sine.inOut"}, "the two ears glide along behind the hill"),
          ("to", "w:Look!", "#{p}finn_w", {"y": "+=70", "duration": .25, "yoyo": True, "repeat": 1}, "the ears dip and come back")],
      words=[("w:biggest", "WHO IS IT?", .78, .2, .7, "sun"), ("w:tall", "TWO TALL EARS!", .78, .4, .56, "pill")]),
    S("hotdunes", EARS(H1, 1000), "How many ears can you see? One, or two?", q=True, beat="hook", tag="question: one or two", pause=3.2,
      cam2=EARS(H1, 1250), hide=["sandy", "mama", "milo"], props=[HILL(H1)], fx=[NOFLICK] + WIGGLE("w:ears", 2) + WIGGLE("wait:1.0", 2) + [("signs", "w:One,", ["ONE", "TWO"], 1, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Sandy wants to know whose ears they are
    S("hotdunes", WIDE, "Hello, I'm Milo! This is Sandy, the baby camel, and this is her camp, with Mama.", trans="iris", beat="goal", tag="Sandy's camp",
      cam2=(960, 560, 1800), actors=[SA(790), HID(H1), MI(1000, 420), MA(290, 905, .8, False)], props=[HILL(H1)],
      fx=[NOFLICK, ("hop", "w:Milo!", "milo"), ("hop", "w:Sandy,", "sandy"), ("nod", "w:Mama.", "mama"), ("fly", "w:camp,", "milo", 1240, 330, 1.6)],
      words=[("w:Sandy,", "SANDY", .66, .47, .6, "pill"), ("w:Mama.", "MAMA", .12, .2, .6, "pill")]),
    S("hotdunes", SC("hotdunes", 860), "Two tall ears! Whose ears are they? I want to find out!", who="sandy", beat="goal", tag="Sandy: I want to find out",
      hide=["milo", "mama", "finn"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Whose", -10), ("face", "w:want", "sandy", "happy"), ("hop", "w:find", "sandy")],
      words=[("w:Whose", "WHOSE EARS?", .24, .2, .66, "sun"), ("w:find", "LET'S FIND OUT!", .24, .36, .52, "pill")]),
    S("hotdunes", (1100, 640, 1560), "Sandy and Milo tiptoe to the sand hill. But, pop! The ears go down. They are gone!", beat="goal", tag="the ears pop down",
      cam2=(1150, 640, 1460), hide=["mama"], actors=[SA(440), PEEK(H1), MI(880, 470)], props=[HILL(H1)],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 240, 3.2), ("fly", 0.3, "milo", 1000, 520, 3.0), DROP("w:pop!"), ("face", "w:gone!", "sandy", "wow")] + WIGGLE(1.0, 2),
      words=[("w:pop!", "POP!", .7, .16, .9, "sun"), ("w:gone!", "GONE!", .7, .32, .8, "pill")]),
    S("hotdunes", (840, 640, 1300), "Can you make two tall ears, with your hands? Hands up, on your head!", q=True, beat="goal", tag="copy me: two tall ears", pause=3.0,
      cam2=(840, 650, 1500), hide=["mama", "finn"], actors=[SA(640), MI(1100, 600)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:Hands", "#{p}milo-wl,#{p}milo-wr", {"y": -40, "duration": .4, "yoyo": True, "repeat": 7}, "Milo's wings up like ears"),
          ("hop", "wait:0.6", "sandy"), ("hop", "wait:1.6", "milo")],
      words=[("w:ears,", "TALL EARS!", .24, .16, .7, "sun"), ("wait:0.4", "YOUR TURN!", .24, .32, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: little footprints over the sand; they stop, the ears are gone
    S("sandflat", WIDE, "Look! Little footprints, in the sand. Sandy and Milo follow them. Step, step, step.", trans="iris", beat="obstacle1", tag="little footprints",
      cam2=(1000, 560, 1780), actors=[SA(160), HID(H2), MI(620, 560)], props=[prop("fp", A.footprints, 640, GND - 26, 1.0), HILL(H2)],
      fx=[NOFLICK, ("walk", "w:follow", "sandy", 320, 3.6), ("fly", "w:follow", "milo", 860, 600, 3.2), LOOK("w:Look!", 14)],
      words=[("w:footprints,", "FOOTPRINTS!", .5, .1, .66, "sun"), ("w:Step,", "STEP, STEP, STEP", .5, .22, .5, "pill")]),
    S("sandflat", (700, 900, 1150), "Let's count the footprints! One, two, three, four, five, six!", q=True, beat="obstacle1", tag="count the footprints", pause=1.0,
      cam2=(720, 900, 1400), hide=["sandy", "milo", "finn"], props=[prop("fp", A.footprints, 330, GND + 40, 1.0)],
      fx=[("fromto", 0.02, "#{p}fp-f0,#{p}fp-f1,#{p}fp-f2,#{p}fp-f3,#{p}fp-f4,#{p}fp-f5", {"opacity": .25}, {"opacity": .25, "duration": .1}, "")]
         + [("to", f"w:{w}", f"#{{p}}fp-f{k}", {"opacity": 1, "scale": 1.25, "transformOrigin": "50% 50%", "duration": .25}, "a footprint lights up" if k == 0 else "")
            for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))],
      words=[(f"w:{w}", str(k + 1), .19 + k * .13, .3, .9, "sun") for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))]),
    S("sandflat", (1300, 620, 1400), "There are the ears, behind the next hill! But, pop! Gone again.", beat="obstacle1", tag="gone again at the next hill",
      cam2=(1320, 620, 1300), hide=["milo"], actors=[SA(800), PEEK(H2)], props=[HILL(H2)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), DROP("w:pop!"), ("face", "w:Gone", "sandy", "wow")] + WIGGLE(0.6, 3),
      words=[("w:ears,", "THERE!", .5, .14, .8, "sun"), ("w:Gone", "GONE AGAIN!", .5, .3, .6, "pill")]),
    S("sandflat", (760, 880, 1200), "Are the footprints big, or little?", q=True, beat="obstacle1", tag="question: big or little", pause=3.2,
      cam2=(780, 860, 1500), hide=["sandy", "finn", "milo"], props=[prop("fp", A.footprints, 330, GND + 40, 1.0)],
      fx=[("signs", "w:big,", ["BIG", "LITTLE"], 1, "wait:1.8"),
          ("to", "w:big,", "#{p}fp-f0,#{p}fp-f1,#{p}fp-f2,#{p}fp-f3,#{p}fp-f4,#{p}fp-f5", {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1, "stagger": .5}, "the footprints pulse one after another")]),
    # ------------------------------------------------------------ OBSTACLE 2: by the tall cactus: nobody there (prickly: they look from where they are)
    S("cactusspot", WIDE, "Next, they come to a tall cactus. And there are the two ears again!", trans="iris", beat="obstacle2", tag="ears by the cactus",
      cam2=(1000, 560, 1780), actors=[SA(120), PEEK(H3), MI(560, 430)], props=[SAG(), HILL(H3)],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 240, 2.6), ("fly", "w:there", "milo", 640, 400, 1.6), ("face", "w:ears", "sandy", "wow")] + WIGGLE("w:two", 3),
      words=[("w:cactus.", "TALL CACTUS", .58, .12, .56, "pill"), ("w:ears", "THE EARS!", .76, .3, .6, "sun")]),
    S("cactusspot", SC("cactusspot", 820), "Careful, Milo! The cactus is prickly. Let's look from here.", who="sandy", beat="obstacle2", tag="Sandy: prickly, look from here",
      hide=["milo", "finn"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:prickly.", -6), ("face", "w:Let's", "sandy", "happy")],
      words=[("w:prickly.", "PRICKLY!", .24, .2, .8, "sun"), ("w:look", "LOOK FROM HERE", .24, .36, .52, "pill")]),
    S("cactusspot", (1300, 620, 1300), "They look to the left, and they look to the right. But, pop! Nobody is there.", beat="obstacle2", tag="nobody there",
      cam2=(1300, 620, 1200), hide=["sandy"], actors=[PEEK(H3), MI(1720, 520)], props=[SAG(), HILL(H3)],
      fx=[NOFLICK, ("fly", "w:left,", "milo", 1270, 500, 1.2), ("fly", "w:right.", "milo", 1780, 600, 1.4), DROP("w:pop!"), ("hop", "w:Nobody", "milo")] + WIGGLE(0.4, 2),
      words=[("w:pop!", "POP!", .52, .14, .9, "sun"), ("w:Nobody", "NOBODY!", .52, .3, .7, "pill")]),
    S("cactusspot", (700, 640, 1300), "Can you look, like Sandy? Look to the left. Look to the right!", q=True, beat="obstacle2", tag="copy me: look left and right", pause=3.0,
      cam2=(700, 650, 1500), hide=["finn"], actors=[SA(520), MI(1080, 820)],
      fx=[("face", 0.02, "sandy", "happy"), LOOK("w:left.", -16), LOOK("w:right!", 14), LOOK("wait:0.8", -16), LOOK("wait:1.8", 14), ("fly", "w:left.", "milo", 1000, 800, 1.0), ("fly", "w:right!", "milo", 1160, 820, 1.0)],
      words=[("w:left.", "LEFT!", .22, .16, .8, "sun"), ("w:right!", "RIGHT!", .8, .16, .8, "sun"), ("wait:0.4", "YOUR TURN!", .5, .13, .56, "pill")]),
    S("cactusspot", (1240, 600, 1400), "Is anybody behind the hill now? Yes, or no?", q=True, beat="obstacle2", tag="question: anybody there", pause=3.2,
      cam2=(1240, 610, 1700), hide=["sandy", "milo"], actors=[HID(H3)], props=[SAG(), HILL(H3)],
      fx=[NOFLICK, ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("to", "wait:0.4", "#{p}hill_w", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": 5}, "the hill wobbles a little")]),
    # ------------------------------------------------------------ OBSTACLE 3: the little hill with a round door; Sandy calls hello: the ears pop down
    S("rocky", WIDE, "Then, they find a little sand hill, with a round door. And two ears peek over the top!", trans="iris", beat="obstacle3", tag="the hill with a round door",
      cam2=(1040, 560, 1760), actors=[SA(200), HID(H4), MI(700, 430)], props=[DEN()],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 300, 3.0), ("to", "w:two", "#{p}finn_w", {"y": f"-={UP}", "duration": .5, "ease": "back.out(2)"}, "two ears come up over the hill"), ("fly", "w:peek", "milo", 760, 400, 1.4)],
      words=[("w:round", "A ROUND DOOR!", .66, .12, .56, "sun"), ("w:peek", "PEEK!", .88, .3, .8, "pill")]),
    S("rocky", (1100, 640, 1440), "Hello! Is somebody home? Please come out!", who="sandy", beat="obstacle3", tag="Sandy calls hello",
      cam2=(1100, 640, 1340), hide=["milo"], actors=[SA(650), PEEK(H4)], props=[DEN()],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", "w:Hello!", "sandy"), LOOK("w:home?", -8), ("hop", "w:Please", "sandy")] + WIGGLE("w:home?", 2),
      words=[("w:Hello!", "HELLO!", .24, .14, .8, "sun"), ("w:home?", "ANYBODY HOME?", .24, .3, .5, "pill")]),
    S("rocky", EARS(H4, 1000), "But, pop! The ears go down, behind the little hill. Gone again!", beat="obstacle3", tag="the ears pop down again",
      cam2=EARS(H4, 900), hide=["sandy", "milo"], props=[DEN()], fx=[NOFLICK, DROP("w:pop!")] + WIGGLE(0.3, 2),
      words=[("w:pop!", "POP!", .24, .2, .9, "sun"), ("w:Gone", "GONE AGAIN!", .24, .4, .6, "pill")]),
    S("rocky", (1100, 600, 1400), "Where did the ears go? Up, or down?", q=True, beat="obstacle3", tag="question: up or down", pause=3.2,
      cam2=(1100, 610, 1700), hide=["milo"], actors=[SA(520), HID(H4)], props=[DEN()],
      fx=[NOFLICK, ("face", 0.02, "sandy", "wow"), ("signs", "w:Up,", ["UP", "DOWN"], 1, "wait:1.8"), ("hop", "wait:0.6", "sandy"), LOOK("wait:1.0", 10), LOOK("wait:1.8", -6)]),
    # ------------------------------------------------------------ LOW MOMENT: Sandy a little sad (gentle: nobody cries, Milo stays)
    S("rocky", (800, 640, 1400), "Footprints, a cactus, and a round door. Every time, the ears are gone. Sandy feels a little sad.", beat="low", tag="Sandy a little sad",
      cam2=(820, 650, 1280), hide=["finn"], actors=[SA(520), MI(1000, 640)], props=[DEN()],
      fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Footprints,", -8), LOOK("w:cactus,", 6), LOOK("w:gone.", -4), ("fly", "w:Every", "milo", 1010, 620, 1.6), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .36, .2, .62, "pill")]),
    S("rocky", SC("rocky", 800), "Maybe the ears don't want to meet me.", who="sandy", beat="low", tag="Sandy: maybe not",
      hide=["milo", "finn"], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:meet", "MAYBE NOT...", .24, .2, .66, "pill")]),
    S("rocky", (860, 680, 1200), "It's okay, Sandy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 690, 1120), hide=["finn"], actors=[SA(520), MI(1040, 600)],
      fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1040, 840, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .76, .1, .62, "sun"), ("w:think,", "LET'S THINK!", .76, .22, .58, "pill")]),
    S("rocky", (740, 620, 1300), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 630, 1600), hide=["finn", "milo"], actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: sit still and wait, quiet as can be
    S("rocky", SC("rocky", 860), "I know! Every time we come close, the ears hide. So I will sit still, and wait, quiet as can be!", who="sandy", beat="solution", tag="Sandy's idea: wait quietly",
      hide=["milo", "finn"], props=[BULB(880, 500)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:hide.", "sandy", "happy"), ("hop", "w:quiet", "sandy")],
      words=[("w:still,", "SIT STILL", .24, .2, .66, "pill"), ("w:quiet", "QUIET!", .24, .36, .7, "sun")]),
    S("dusk", WIDE, "So Sandy waits. The sun goes down, and the evening is nice and cool. Sandy is quiet, and still.", trans="iris", beat="solution", tag="Sandy waits in the cool evening",
      cam2=(1000, 580, 1640), actors=[SA(420), HID(H4), MI(800, GND)], props=[DEN(H4, "dusk")],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), LOOK("w:waits.", 6), ("hop", "w:cool.", "milo"), LOOK("w:quiet,", 0)],
      words=[("w:waits.", "WAIT...", .34, .22, .7, "pill"), ("w:cool.", "COOL EVENING", .34, .36, .56, "sun")]),
    S("dusk", (740, 660, 1300), "Can you be quiet, like Sandy? Finger on your lips. Hush, hush, hush!", q=True, beat="solution", tag="copy me: quiet", pause=3.0,
      cam2=(740, 670, 1500), hide=["finn"], actors=[SA(520), MI(1000, GND)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:Finger", "#{p}milo-wl", {"y": -30, "duration": .4}, "Milo lifts a wing to his beak"), ("nod", "w:Hush,", "sandy"), ("nod", "wait:0.8", "sandy"), ("hop", "wait:1.8", "milo")],
      words=[("w:quiet,", "QUIET...", .76, .16, .7, "sun"), ("wait:0.4", "YOUR TURN!", .76, .32, .66, "pill")]),
    S("dusk", (H4, 640, 1200), "And then, over the little hill, come two tall ears. And a little face!", beat="solution", tag="the ears and a face come up",
      cam2=(H4, 630, 1060), hide=["sandy", "milo"], actors=[HID(H4)], props=[DEN(H4, "dusk")],
      fx=[NOFLICK, RISE("w:come", 2.4)] + WIGGLE("w:face!", 2),
      words=[("w:ears.", "TWO TALL EARS!", .26, .22, .56, "sun"), ("w:face!", "A LITTLE FACE!", .26, .38, .56, "pill")]),
    S("dusk", (1500, 700, 1300), "Out of the round door, on four little feet, comes a little fox!", beat="solution", tag="the fox comes out of the door",
      cam2=(1560, 720, 1100), hide=["sandy", "milo"], actors=[FX(H4 + 60, GND)], props=[DEN(H4, "dusk")],
      fx=[NOFLICK, ("walk", 0.4, "finn", 370, 3.0), ("hop", "w:fox!", "finn")] + WIGGLE("w:fox!", 2),
      words=[("w:four", "FOUR LITTLE FEET", .3, .2, .5, "pill"), ("w:fox!", "A FOX!", .3, .36, .8, "sun")]),
    S("dusk", FC("dusk", 640, stage=DUSK_OUT), "Hello! I'm Finn, the fennec fox!", who="finn", beat="solution", tag="Finn: I'm Finn the fennec fox",
      actors=DUSK_OUT, hide=["sandy", "milo"], props=[DEN(H4, "dusk")], fx=[NOFLICK, ("hop", "w:Hello!", "finn"), ("nod", "w:fox!", "finn")] + WIGGLE("w:Finn,", 2),
      words=[("w:Finn,", "FINN", .26, .28, .8, "pill"), ("w:fennec", "A FENNEC FOX!", .26, .46, .5, "sun")]),
    S("dusk", (1320, 640, 1400), "Who was hiding behind the hill? A fox, or a frog?", q=True, beat="solution", tag="question: fox or frog", pause=3.2,
      cam2=(1300, 650, 1700), hide=["milo"], actors=[SA(800), FX(H4 + 490, GND)], props=[DEN(H4, "dusk")],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("signs", "w:fox,", ["FOX", "FROG"], 0, "wait:1.8"), ("hop", "wait:0.6", "finn"), ("hop", "wait:1.6", "sandy")] + WIGGLE("wait:1.0", 2),
      words=[]),
    S("dusk", SC("dusk", 860, stage=[SA(620)]), "Wow, Finn! You have the biggest ears I have ever seen!", who="sandy", beat="solution", tag="Sandy: the biggest ears",
      actors=[SA(620)], hide=["milo", "finn"], fx=[("face", 0.02, "sandy", "wow"), ("hop", "w:Wow,", "sandy"), ("face", "w:ever", "sandy", "happy")],
      words=[("w:biggest", "SO BIG!", .24, .2, .8, "sun")]),
    S("paper", (960, 400, 1560), "A fennec fox is the smallest fox in the world. But it has very big ears! The big ears let heat out, and help the fox stay cool.", beat="fact", tag="fact: big ears let heat out",
      cam2=(960, 410, 1460), props=[prop("eb", A.earsboard, 960, 640, .8)],
      fx=[("fromto", 0.02, "#{p}eb-heat", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:ears!", "#{p}ebff-eL,#{p}ebff-eR", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 3}, "the ears pulse"),
          ("fromto", "w:heat", "#{p}eb-heat", {"opacity": 0, "y": 50}, {"opacity": 1, "y": 0, "duration": .8}, "heat goes up out of the ears"),
          ("to", "w:cool.", "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:ears!", "BIG EARS!", .2, .5, .6, "sun"), ("w:heat", "HEAT OUT", .82, .2, .56, "pill"), ("w:cool.", "STAY COOL!", .82, .56, .56, "sun")]),
    S("paper", (960, 480, 1300), "What helps a fennec fox stay cool? Big ears, or big boots?", q=True, beat="fact", tag="question: ears or boots", pause=3.2,
      cam2=(960, 490, 1600), props=[prop("eb", A.earsboard, 960, 700, .56)],
      fx=[("signs", "w:ears,", ["EARS", "BOOTS"], 0, "wait:1.8"), ("to", "w:cool?", "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the heat lines rise")]),
    S("dusk", FC("dusk", 700, stage=DUSK_OUT), "I was asleep, in my den! The day is too hot for me. My den is nice and cool.", who="finn", beat="solution", tag="Finn: asleep in my den",
      actors=DUSK_OUT, hide=["sandy", "milo"], props=[DEN(H4, "dusk")], fx=[NOFLICK, ("nod", "w:den!", "finn"), ("hop", "w:cool.", "finn")] + WIGGLE("w:hot", 2),
      words=[("w:den!", "MY DEN!", .26, .28, .7, "pill"), ("w:cool.", "NICE AND COOL", .26, .46, .5, "sun")]),
    S("paper_blue", (960, 540, 1560), "A fennec fox digs a den, in the sand. It stays inside in the hot day. Down there, it is cool!", beat="fact", tag="fact: a den in the sand",
      cam2=(960, 550, 1460), props=[prop("db", A.denboard, 960, 570, .74)],
      fx=[("fromto", 0.02, "#{p}db-cool", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:hot", "#{p}db-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the hot sun pulses"),
          ("to", "w:cool!", "#{p}db-cool", {"opacity": 1, "duration": .5}, "cool signs in the den")],
      words=[("w:den,", "A DEN!", .36, .1, .62, "sun"), ("w:hot", "HOT DAY", .58, .1, .5, "pill"), ("w:cool!", "COOL!", .8, .1, .62, "sun")]),
    S("paper_blue", (960, 600, 1300), "Where does a fennec fox stay, in the hot day? In a den, or in a tree?", q=True, beat="fact", tag="question: den or tree", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("db", A.denboard, 960, 690, .56)], fx=[("signs", "w:den,", ["DEN", "TREE"], 0, "wait:1.8"),
                                                                                  ("to", "w:hot", "#{p}db-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 9}, "the hot sun pulses")]),
    # ------------------------------------------------------------ WARM ENDING: night; Finn digs; friends
    S("night", (960, 640, 1560), "Now it is night, and the desert is cool. Finn shows Sandy how he digs. Dig, dig, dig!", trans="iris", beat="ending", tag="Finn digs at night",
      cam2=(880, 680, 1400), actors=NIGHT3, props=[PUFF(1170, GND - 4, .7)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", "w:night,", "milo"), LOOK("w:shows", 10)] + DIG("w:Dig,", 5),
      words=[("w:night,", "NIGHT TIME!", .5, .22, .62, "sun"), ("w:Dig,", "DIG, DIG, DIG!", .72, .36, .56, "pill")]),
    S("night", (880, 700, 1340), "Can you dig, like Finn? Two hands, and dig, dig, dig!", q=True, beat="ending", tag="copy me: dig", pause=3.0,
      cam2=(900, 680, 1500), actors=NIGHT3, props=[PUFF(1170, GND - 4, .7)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy")] + DIG("w:dig,", 9) + [("hop", "wait:0.8", "milo"), ("hop", "wait:1.8", "sandy")],
      words=[("w:dig,", "DIG!", .7, .16, .8, "sun"), ("wait:0.4", "YOUR TURN!", .7, .32, .66, "pill")]),
    S("paper_pink", (960, 540, 1560), "A fennec fox comes out at night, when the desert is cool.", beat="fact", tag="fact: out at night",
      cam2=(960, 550, 1460), props=[prop("nb", A.nightboard, 960, 560, .76)],
      fx=[("to", "w:night,", "#{p}nb-moon", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the moon glows"),
          ("fromto", "w:comes", "#{p}nb-fox", {"x": 280}, {"x": 0, "duration": 1.6, "ease": "sine.out"}, "the little fox walks out of its den")],
      words=[("w:night,", "AT NIGHT!", .5, .1, .66, "sun")]),
    S("paper_pink", (960, 600, 1300), "When does a fennec fox come out? In the hot day, or at night?", q=True, beat="fact", tag="question: day or night", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("nb", A.nightboard, 960, 690, .56)], fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8"),
                                                                                    ("to", "w:come", "#{p}nb-moon", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 9}, "the moon glows")]),
    S("night", FC("night", 760, stage=NIGHT3), "Sandy, you waited so quietly! Let's be friends!", who="finn", beat="ending", tag="Finn: let's be friends",
      actors=NIGHT3, hide=["sandy", "milo"], fx=[NOFLICK, ("hop", "w:Sandy,", "finn"), ("nod", "w:friends!", "finn")] + WIGGLE("w:quietly!", 2),
      words=[("w:quietly!", "SO QUIET!", .24, .28, .66, "pill"), ("w:friends!", "FRIENDS!", .24, .46, .7, "sun")]),
    S("night", SC("night", 860, stage=NIGHT3), "Hooray! I have a new friend! Being quiet was the best way!", who="sandy", beat="ending", tag="Sandy: a new friend",
      actors=NIGHT3, hide=["milo", "finn"], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hooray!", "sandy"), ("hop", "w:friend!", "sandy"), LOOK("w:best", 8)],
      words=[("w:Hooray!", "HOORAY!", .24, .2, .8, "sun"), ("w:best", "THE BEST WAY!", .24, .36, .56, "pill")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("night", SC("night", 900, stage=NIGHT3), RHYME, who="sandy", beat="ending", tag="the quiet rhyme",
      actors=NIGHT3, hide=["milo", "finn"], fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:Hush,", "sandy"), LOOK("w:ears,", 10), LOOK("w:Wait,", 0), ("hop", "w:Hello,", "sandy"), ("hop", "w:fun!", "sandy")],
      words=[("w:Hush,", "HUSH, HUSH!", .26, .22, .56, "pill"), ("w:ears,", "TWO TALL EARS!", .26, .35, .5, "pill"), ("w:Hello,", "HELLO, FINN!", .26, .48, .56, "sun")]),
    S("night", (960, 620, 1700), who="", sing=SING_PLAY, beat="song", tag="song: the quiet tune", cam2=(860, 680, 1300),
      actors=NIGHT3,
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", TB(2), "finn"), ("hop", TB(4), "sandy"), ("hop", TB(5), "milo"), ("lookat", TB(6), "sandy", 12)]
         + WIGGLE(TB(8), 3) + [("hop", TB(9), "milo"), ("hop", TB(10), "finn"), ("lookat", TB(11), "sandy", 0), ("hop", TB(12), "sandy"), ("hop", TB(14), "finn"),
                               ("word", TB(0), "HUSH, HUSH, QUIET AND STILL!", {"x": 1000, "y": 390, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "HELLO, FINN!", .56, .3, .6, "pill")]),
    S("night", MB("night", 820, stage=NIGHT3), "Sandy, you sat still, and you waited. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=NIGHT3, hide=["sandy", "finn"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .22, .2, .7, "sun")]),
    S("night", (900, 640, 1400), "Do you remember? How did Sandy wait? Loud, or quiet?", q=True, beat="ending", tag="question: loud or quiet", pause=3.2,
      cam2=(900, 650, 1700), actors=NIGHT3, fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("signs", "w:Loud,", ["LOUD", "QUIET"], 1, "wait:1.8"), ("hop", "wait:0.8", "finn"), ("hop", "wait:1.8", "milo")]),
    S("paper", (960, 480, 1300), "And what lets the heat out? Big ears, or a big hat?", q=True, beat="ending", tag="question: ears or hat", pause=3.2,
      cam2=(960, 490, 1600), props=[prop("eb", A.earsboard, 960, 700, .56)],
      fx=[("signs", "w:ears,", ["EARS", "HAT"], 0, "wait:1.8"), ("to", "w:heat", "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the heat lines rise")]),
    S("night", WIDE, RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(1000, 580, 1760),
      actors=NIGHT_ALL, fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("walk", 0.3, "mama", -160, 2.6), ("hop", "w:Hush,", "milo"), ("nod", "w:still.", "sandy")] + WIGGLE("w:ears,", 3)
                           + [("nod", "w:Wait,", "mama"), ("hop", "w:Hello,", "finn"), ("hop", "w:fun!", "sandy")],
      words=[("w:Hush,", "HUSH, HUSH!", .44, .16, .5, "pill"), ("w:ears,", "TWO TALL EARS!", .44, .25, .46, "pill"), ("w:Hello,", "HELLO, FINN!", .44, .34, .5, "sun")]),
    S("night", (1000, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1000, 650, 1800),
      actors=[SA(380), FX(1060, GND, .62), MI(740, GND), MA(1480)], fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("hop", 1.0, "finn"), ("nod", 1.6, "mama"), ("hop", 2.0, "milo")],
      words=[(TB(3), "FRIENDS!", .4, .16, .8, "sun")]),
    S("night", (980, 640, 1640), "What a cool, quiet night, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(980, 650, 1560), actors=[SA(380), FX(1060, GND, .62), MI(740, GND), MA(1480)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", "w:cool,", "milo"), ("hop", "w:See", "sandy"), ("hop", "w:adventure,", "finn"), ("nod", "w:friends!", "mama")] + WIGGLE("w:friend!", 2),
      words=[("w:friend!", "A NEW FRIEND!", .3, .15, .6, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him, a pull-out and two short flights
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, trans="iris", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: two huge fox ears over a sand hill, Milo looking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep33": {"place": "hotdunes", "cam": (960, 540, 1920),
                "actors": [("milo", 400, 640, .95, False, "")],
                "props": [(lambda p: art_zc_ep12.fox_ears_peek(p), 1080, 610, 2.7), (lambda p: A.hill(p), 1060, 1170, 2.0)],
                "words": [("PEEK!", 1640, 210, 160, "sun", 5)]},
}
