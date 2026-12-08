"""za_ep41 - Milo's Zoo Adventures: "Who Built the Tall Mud Tower?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Milo, Gigi the giraffe (no voice) and the termites (no voice).
A tall, bumpy mud tower has popped up on the savanna on the way to the water hole, and Tumble wants to know who built it. Obstacle 1: is it a
bird's nest? Milo flies up to the top: no twigs, no eggs, only hard, dry mud. Obstacle 2: did tall Gigi build it? Gigi is tall like the tower,
but she is busy eating leaves; she shakes her head. Obstacle 3: is it a house for an elephant? Tumble knocks gently with his trunk, knock,
knock: nobody answers; the only doors are tiny holes, too small even for Milo's beak. (The children see more than Tumble does: a tiny termite
peeks out of a hole each time.) Low moment: Tumble a little sad ("maybe the builder will never come out"; never crying; Milo stays with him).
Then Tumble's own idea: the holes are tiny, so the builders must be tiny too: he sits very still by the tower and looks very closely, down low.
Out come tiny termites, one by one, each carrying a little bit of soil up the tower. Three facts on boards, Tumble SAYS the rhyme, the tune is
played on instruments. Nobody is hurt, lost, crying or trapped: the tower is never knocked down or broken (Tumble's knock is gentle and nothing
falls), nobody touches or chases the termites, the children's copy-me moves are on the spot (stretch up tall; stretch your neck like Gigi;
knock gently; be still and look closely).

FACTS, read at the source on Dec 8 2026, about 9:05-9:15 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NGK]  National Geographic Kids, Termite (kids.nationalgeographic.com/animals/invertebrates/facts/termite; loaded fully, a stored copy of Nov 28):
   "Termite colonies, which can include thousands of individuals, often live in large dirt mounds."
   "carrying up soil from underground to create the colony's mound."   "Some termite mounds can reach over 17 feet in height."
   "These insects may also double as construction workers"
 [NG]   National Geographic, termite mounds article (nationalgeographic.com/animals/article/140731-termites-mounds-insects-entomology-science; loaded fully):
   "A single termite can be barely bigger than the moon of a fingernail"
   "But in groups of a million or two, termites are formidable architects, building mounds that can reach 17 feet (5 meters) and higher."
   "Termites move a fourth of a metric ton of dirt to build mounds"   "the termites exit the mound through long foraging tunnels"
   "Contrary to common notions, termite mounds are not high-rise residence halls."
 [PBS]  PBS Nature, The Animal House: The Incredible Termite Mound (loaded fully, a stored copy of Dec 5):
   "The mound is constructed out of a mixture of soil, termite saliva and dung."
   "Termites do not live throughout the mound but spend most of their time in a nest located at or below ground level."
   "At the base of the mound are several openings that the termites use to enter and exit the nest."
   "As a colony, they are able to create worlds that far exceed their individual capabilities."
 [BRI]  Britannica, Termite: nests (britannica.com/animal/termite/Nests; loaded fully):
   "Dirt, particles of fine clay, or chewed wood glued together with saliva or excreta are used to build nests."
   "Mounds of some African Macrotermes species reach a height of 8 to 9 metres (26.2 to 29.5 feet)"
   "Workers are pale in colour, soft-bodied"   workers and soldiers "are wingless and usually lack eyes."
 [GWR]  Guinness World Records, Tallest animal-built structures (loaded fully): "made from soil, plant matter and the saliva and faeces of the termites"
   "Their lofty chimneys can reach 8 metres (26 feet) off the ground."
 Said as facts in the film (three boards, questions, recap): tiny termites build their mound out of soil [NGK, PBS, BRI, GWR, NG "dirt"];
 a termite mound can be taller than a grown-up [NGK "over 17 feet", NG "17 feet (5 meters) and higher", BRI 8-9 m: every one is far taller than a
 grown-up]; thousands of termites live together, in a big family called a colony [NGK "thousands of individuals", NG "a million or two"; the
 film says "thousands"]. The termites come out of little openings at the foot of the tower [PBS] carrying bits of soil [NGK "carrying up soil"].
 The termites are drawn pale and soft with no eyes [BRI]. Feelers and six legs are drawn from general knowledge of insects (not read today).
 NOT said as facts: saliva or dung (true [PBS], left out for ages 2-6), the heights in feet or metres, that termites live up inside the tower
 (they do not: NG, PBS; the film says they live together and built the tower, never that they live up in it), when termites come out, that the
 termites "help" each other in a human way. That Gigi shakes her head and that the tower was new that morning are the story's.
 NOT READ: sfzoo.org/termite-mound/ served the zoo's A-Z directory, not the termite page; nothing is taken from it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep11            # the giraffe rig (Gigi)
import art_za_ep13 as A13     # think_bulb
import art_za_ep21 as A21     # the tall acacia, the water hole
import art_za_ep28 as A28     # the bushy savanna
import art_za_ep41 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .3; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-40."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    lo = min([w[3] for w in ws if not str(w[0]).startswith("~")] or [1]); up = max(0, .2 - lo)
    for w in ws:
        w = list(w); fx, fy = w[2], w[3] + up
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep41", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Who Built the Tall Mud Tower?", "thumb_text": "SO BIG!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who built the tall mud tower? A big, bumpy tower has popped up on the savanna, and Tumble the baby elephant wants to know who "
                      "made it. Is it a bird's nest? Did tall Gigi the giraffe build it? Is it a house for an elephant? Tumble knocks and looks, "
                      "but nobody comes out. Then Tumble has his very own idea. A gentle savanna adventure for ages 2-6 about looking closely, "
                      "with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that tiny termites build their mound out of soil, that a termite mound can be taller than a grown-up, and that "
                      "thousands of termites live together in a big family called a colony.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (Termite); National Geographic (termite mounds); PBS Nature (The "
                      "Incredible Termite Mound); Britannica (Termite: nests); Guinness World Records (Tallest animal-built structures)."),
      "tags": ["termites for kids", "termite mound", "termite cartoon", "insects for kids", "baby elephant", "elephant cartoon", "savanna animals for kids",
               "giraffe for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GND = 930
TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
GI = lambda x=1640, y=GND, s=.62, f=True: ("gigi", "giraffe", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
T0 = 760                                   # Tumble in front of the tower, looking at it
T1 = 1000                                  # Tumble close to the tower (his trunk reaches it)
STAGES = {
    "moundplain": [TU(T0), MI(560, 520)],
    "savanna": [TU(620), MI(1200, 470)],
    "acacia": [TU(430), GI(), MI(1100, 640)],
    "bushland": [TU(560), MI(1100, 560)],
    "waterhole": [TU(560, 925), MI(1100, 520)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

TP = "392 -430"; EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
WAG = lambda at, n=7: ("to", at, "#{p}tumble-tail", {"rotation": 22, "svgOrigin": "-268 -390", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble's tail wiggles")
TALL = lambda at, n=3, d=.5: ("to", at, "#{p}tumble", {"y": "-=24", "duration": d, "yoyo": True, "repeat": n}, "Tumble stands on his tiptoes")
MUNCH = lambda at, who, n=6: ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)
SHAKE = lambda at, who="gigi", n=5: ("to", at, "#{p}%s" % who, {"rotation": 2.5, "svgOrigin": "0 -300", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s shakes her head" % who)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .55, True)
M1, M2, M3 = A.MOUTHS
PK = lambda k=1, pid="pk": prop(pid, A.tpeek, *A.MOUTHS[k], 1.0)                           # a tiny termite that can peek out of opening k
LINE = lambda: prop("ln", A.tline, M1[0], M1[1], 1.0)                                      # the line of termites up the tower
KNOCK = lambda x, y: prop("kn", A.knock, x, y, 1.0, True)
def PEEK(at, pid="pk", hold=.9): return [("to", at, "#{p}%s-t" % pid, {"opacity": 1, "duration": .15, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "a tiny termite peeks out of a hole")]
def PEEKED(pid="pk"): return [("fromto", 0.02, "#{p}%s-t" % pid, {"opacity": 1}, {"opacity": 1, "duration": .05}, "")]
def MARCH(at, n=7, gap=.45): return ([("to", at, "#{p}ln-t0", {"opacity": 1, "duration": .2}, "tiny termites come out, one by one")]
                                      + [("to", "%s" % (at if isinstance(at, str) else at), "#{p}ln-t%d" % k, {"opacity": 1, "duration": .2, "delay": k * gap}, "") for k in range(1, n)])
def LINED(): return [("fromto", 0.02, "#{p}ln-t%d" % k, {"opacity": 1}, {"opacity": 1, "duration": .05}, "") for k in range(7)]
def WALKUP(at, n=7): return [("to", at, "#{p}ln-all", {"x": -6, "y": -22, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the termites march up the tower")]
def TAPS(at, n=2): return [("trunk", at, "tumble", -30, .3), ("show", at, "kn"), ("to", at, "#{p}kn", {"opacity": 0, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .15}, "knock, knock")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-40; score_za_ep41 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # bump, bump, a tower so tall, who could build it after all (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # tiny termites, one by one, working together till it's done (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Bump, bump, a tower so tall! Who could build it, after all? Tiny termites, one by one, working together, till it's done!"

AT = [TU(T0), MI(560, 520)]                       # at the tower
CLOSE = (1400, 840, 640)                          # the openings at the foot of the tower, close

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: the tall tower, Tumble looking up at it; the tune plays from frame one
    S("moundplain", (1160, 600, 1500), "Who built the tall mud tower? Look! A big, bumpy tower, on the savanna! But who made it?", beat="hook", tag="hook: the tall mud tower",
      cam2=(1220, 590, 1300), actors=[TU(T0)], hide=["milo"], props=[PK(1)],
      fx=[("face", 0.02, "tumble", "wow"), ("walk", 0.1, "tumble", 60, 1.6), ("trunk", "w:Look!", "tumble", -60, .6), TALL("w:bumpy", 3), ("trunk", "w:But", "tumble", 0, .5), FLAP("w:made", 5)]
         + PEEK("w:who:2", "pk", .7),
      words=[("w:tower?", "WHO BUILT IT?", .36, .2, .56, "sun"), ("w:bumpy", "BIG AND BUMPY!", .36, .32, .5, "pill")]),
    S("moundplain", (1300, 600, 1300), "Is the tower tall, or short?", q=True, beat="hook", tag="question: tall or short", pause=3.2,
      cam2=(1300, 600, 1600), actors=[TU(T0 + 120)], hide=["milo"], props=[PK(2)],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:tall,", ["TALL", "SHORT"], 0, "wait:1.8"), FLAP("wait:0.6", 5)] + PEEK("wait:1.0", "pk", .6)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tumble wants to know who built the tower
    S("savanna", WIDE, "Hello, I'm Milo! This is Tumble, the baby elephant. Every morning, Tumble walks to the water hole.", trans="cut", beat="goal", tag="Milo and Tumble on the savanna",
      cam2=(960, 580, 1760), actors=[TU(380), MI(1200, 470)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "tumble", "happy"), ("walk", "w:Tumble,", "tumble", 360, 3.4), ("fly", "w:morning,", "milo", 1300, 520, 1.6), WAG("w:walks", 7)],
      words=[("w:Tumble,", "TUMBLE", .36, .4, .6, "pill"), ("w:water", "TO THE WATER HOLE", .56, .26, .48, "sun")]),
    S("moundplain", WIDE, "But today, look! Something new is in the way. A tall, bumpy tower of mud!", beat="goal", tag="the tower is in the way",
      cam2=(1100, 600, 1600), actors=[TU(380), MI(720, 440)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 380, 3.0), ("face", "w:look!", "tumble", "wow"), ("fly", "w:new", "milo", 440, 540, 1.6), ("trunk", "w:tower", "tumble", -60, .6)],
      words=[("w:look!", "LOOK!", .5, .22, .7, "sun"), ("w:tower", "A MUD TOWER!", .5, .34, .56, "pill")]),
    S("moundplain", TH("moundplain", stage=AT), "Wow! It was not here before! Who built it? I want to find out!", who="tumble", beat="goal", tag="Tumble: I want to find out",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "tumble", "wow"), FLAP("w:Wow!", 5), ("trunk", "w:built", "tumble", -60, .5), ("face", "w:want", "tumble", "happy"), ("trunk", "w:find", "tumble", 0, .5), ("nod", "w:out!", "tumble")],
      words=[("w:built", "WHO BUILT IT?", .72, .24, .56, "sun"), ("w:find", "LET'S FIND OUT!", .72, .4, .5, "pill")]),
    S("moundplain", (900, 680, 1300), "Can you stretch up tall, like the tower? Reach up high, high, high!", q=True, beat="goal", tag="copy me: stretch up tall", pause=3.0,
      cam2=(900, 680, 1600), actors=[TU(T0), MI(380, 720)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:stretch", "tumble", -100, .6), TALL("w:tall,", 7), ("hop", "w:high,:1", "milo"), ("hop", "wait:1.0", "milo"), ("trunk", "wait:2.2", "tumble", 0, .5)],
      words=[("w:tall,", "STRETCH!", .42, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .42, .32, .62, "pill")]),
    S("moundplain", (900, 660, 1400), "Who wants to find the builder? Tumble, or the sun?", q=True, beat="goal", tag="question: Tumble or the sun", pause=3.2,
      cam2=(900, 660, 1720), actors=[TU(T0), MI(380, 740)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Tumble,", ["TUMBLE", "SUN"], 0, "wait:1.8"), FLAP("wait:0.8", 5)]),
    # ------------------------------------------------------------ OBSTACLE 1: a bird's nest? Milo flies to the top: hard, dry mud
    S("moundplain", (1120, 560, 1700), "First, Milo flies up to the very top. Maybe the tower is a bird's nest!", trans="cut", beat="obstacle1", tag="Milo flies to the top",
      cam2=(1260, 520, 1400), actors=[TU(T0), MI(560, 600)], props=[PK(0)],
      fx=[("face", 0.02, "tumble", "happy"), ("fly", 0.3, "milo", 1300, 560, 2.4), ("trunk", "w:top.", "tumble", -80, .6), ("fly", "w:Maybe", "milo", 1430, 520, 1.4)] + PEEK("w:nest!", "pk", .8),
      words=[("w:top.", "TO THE TOP!", .3, .22, .56, "sun"), ("w:nest!", "A NEST?", .3, .34, .62, "pill")]),
    S("moundplain", (1420, 420, 900), "But there are no twigs, and no eggs. It's hard, dry mud. A tower is too big for a nest!", beat="obstacle1", tag="no twigs, no eggs",
      cam2=(1420, 440, 780), actors=[TU(T0), MI(1430, 520)], hide=["tumble"],
      fx=[("face", 0.02, "milo", "wow"), ("hop", "w:twigs,", "milo"), ("hop", "w:eggs.", "milo"), ("face", "w:mud.", "milo", "happy"), ("hop", "w:big", "milo")],
      words=[("w:eggs.", "NO EGGS!", .76, .3, .6, "sun"), ("w:mud.", "HARD MUD", .76, .44, .56, "pill")]),
    S("moundplain", (1160, 600, 1400), "Is the tower a bird's nest? Yes, or no?", q=True, beat="obstacle1", tag="question: is it a nest", pause=3.2,
      cam2=(1160, 600, 1720), actors=[TU(T0)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), FLAP("wait:1.6", 3)]),
    S("moundplain", TH("moundplain", stage=AT), "Not a nest. Then who built it? Somebody big, and tall?", who="tumble", beat="obstacle1", tag="Tumble: somebody big and tall",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:nest.", "tumble"), ("trunk", "w:who", "tumble", -50, .5), ("face", "w:big,", "tumble", "wow"), TALL("w:tall?", 3)],
      words=[("w:nest.", "NOT A NEST", .74, .2, .5, "pill"), ("w:big,", "BIG AND TALL?", .74, .32, .5, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: did tall Gigi build it? She is busy eating leaves; she shakes her head
    S("acacia", WIDE, "Next, Tumble visits Gigi, the giraffe. She is tall, like the tower. Maybe Gigi built it!", trans="cut", beat="obstacle2", tag="Tumble visits Gigi",
      cam2=(1100, 560, 1700), actors=[TU(300), GI(1640), MI(900, 600)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", 360, 3.0), ("fly", "w:Gigi,:1", "milo", 420, 600, 1.6), MUNCH("w:tall,", "gigi", 6), ("trunk", "w:Maybe", "tumble", -60, .6)],
      words=[("w:giraffe.", "GIGI", .6, .3, .6, "pill"), ("w:built", "GIGI?", .6, .42, .62, "sun")]),
    S("acacia", (1150, 560, 1500), "But Gigi is busy, eating leaves. Munch, munch. Gigi shakes her head. Giraffes eat leaves. They don't build towers!", beat="obstacle2", tag="Gigi shakes her head",
      cam2=(1180, 560, 1420), actors=[TU(760), GI(1640), MI(1000, 640)], hide=["milo"],
      fx=[("face", 0.02, "gigi", "happy"), MUNCH("w:eating", "gigi", 8), SHAKE("w:shakes", "gigi", 5), ("face", "w:don't", "tumble", "wow"), FLAP("w:towers!", 3)],
      words=[("w:Munch,:1", "MUNCH!", .5, .22, .7, "sun"), ("w:don't", "NOT GIGI", .5, .34, .56, "pill")]),
    S("acacia", (1000, 600, 1400), "Can you stretch your neck, like Gigi? Up, up, up!", q=True, beat="obstacle2", tag="copy me: stretch your neck", pause=3.0,
      cam2=(1000, 600, 1720), actors=[TU(660), GI(1640), MI(1260, 860)],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:neck,", "tumble", -100, .6), TALL("w:Up,:1", 5), ("hop", "wait:0.6", "milo"), MUNCH("wait:1.0", "gigi", 5), ("trunk", "wait:2.2", "tumble", 0, .5)],
      words=[("w:Up,:1", "UP, UP!", .3, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .62, "pill")]),
    S("acacia", (1000, 600, 1400), "Did Gigi build the tower? Yes, or no?", q=True, beat="obstacle2", tag="question: did Gigi build it", pause=3.2,
      cam2=(1000, 600, 1720), actors=[TU(660), GI(1640)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), SHAKE("wait:0.6", "gigi", 5)]),
    # ------------------------------------------------------------ OBSTACLE 3: a house for an elephant? Tumble knocks gently: the doors are tiny holes
    S("moundplain", (1200, 640, 1300), "Then Tumble has a try. Maybe it's a house! He knocks, very gently, with his trunk. Knock, knock!", trans="cut", beat="obstacle3", tag="Tumble knocks gently",
      cam2=(1240, 640, 1150), actors=[TU(T0), MI(700, 520)], hide=["milo"], props=[KNOCK(1270, 700), PK(0)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", T1 - T0, 2.0), ("face", "w:knocks,", "tumble", "wow")] + TAPS("w:Knock,", 2) + [("trunk", "w:knock!", "tumble", 0, .4)]
         + PEEK("w:gently,", "pk", .8),
      words=[("w:Knock,", "KNOCK, KNOCK!", .3, .2, .56, "sun"), ("w:house!", "A HOUSE?", .74, .22, .62, "pill")]),
    S("moundplain", CLOSE, "Nobody answers. And look! The doors are tiny holes. Too small for Tumble. Too small, even for Milo's beak!", beat="obstacle3", tag="the doors are tiny holes",
      cam2=(1420, 830, 560), actors=[TU(T1), MI(1700, 900, .4)], hide=["tumble"],
      fx=[("fly", 0.3, "milo", 1580, 880, 1.4), ("face", "w:tiny", "milo", "wow"), ("hop", "w:beak!", "milo")],
      words=[("w:tiny", "TINY HOLES!", .5, .26, .6, "sun"), ("w:small,", "TOO SMALL!", .5, .4, .6, "pill")]),
    S("moundplain", (1260, 680, 1300), "Is the tower a house for an elephant? Yes, or no?", q=True, beat="obstacle3", tag="question: an elephant house", pause=3.2,
      cam2=(1260, 680, 1600), actors=[TU(T1)], hide=["milo"], props=[PK(2)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), FLAP("wait:0.6", 5)] + PEEK("w:elephant?", "pk", .6)),
    S("moundplain", (1300, 760, 1100), "Did you see something tiny, peeking out of a hole? Yes, or no?", q=True, beat="obstacle3", tag="question: did you see something tiny", pause=3.2,
      cam2=(1300, 760, 1340), actors=[TU(T1)], hide=["milo", "tumble"], props=[PK(1)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + PEEK("w:tiny,", "pk", .8) + PEEK("wait:0.4", "pk", .7)),
    # ------------------------------------------------------------ LOW MOMENT: Tumble a little sad (gentle: nobody cries, Milo stays)
    S("bushland", (800, 660, 1400), "Not a nest. Not Gigi. Not a house. Tumble feels a little sad.", trans="cut", beat="low", tag="Tumble a little sad",
      cam2=(820, 670, 1240), actors=[TU(560), MI(1100, 560)],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", "w:Gigi.", "milo", 1060, 620, 1.4), ("trunk", "w:sad.", "tumble", 20, .8)],
      words=[("w:sad.", "A LITTLE SAD", .34, .2, .6, "pill")]),
    S("bushland", TH("bushland", stage=[TU(560), MI(1100, 560)]), "We knocked, and we looked. Nobody came out. Maybe the builder will never come out.", who="tumble", beat="low", tag="Tumble: maybe never",
      actors=[TU(560), MI(1100, 560)], hide=["milo"], fx=[("face", 0.02, "tumble", "sad"), ("trunk", "w:Maybe", "tumble", 20, .8)],
      words=[("w:never", "MAYBE NOT...", .72, .26, .62, "pill")]),
    S("bushland", (840, 660, 1300), "It's okay, Tumble. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(840, 670, 1150), actors=[TU(560), MI(1100, 560)],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1080, 780, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "tumble", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .36, .2, .62, "sun"), ("w:think,", "LET'S THINK!", .68, .2, .58, "pill")]),
    S("bushland", (800, 660, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(800, 660, 1600), actors=[TU(560)], hide=["milo"], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("trunk", "wait:1.0", "tumble", 20, .8)]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: tiny holes, tiny builders: be still and look closely
    S("bushland", TH("bushland", 960, 100, 30, stage=[TU(560)]), "I know! The holes are tiny. So the builders must be tiny too! I will sit very still, and look very closely.", who="tumble", beat="solution", tag="Tumble's idea: tiny builders",
      actors=[TU(560)], hide=["milo"], props=[BULB(860, 440)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:tiny.", "tumble", "happy"), FLAP("w:builders", 5), ("nod", "w:still,", "tumble"), ("trunk", "w:closely.", "tumble", 20, .6)],
      words=[("w:builders", "TINY BUILDERS!", .74, .26, .5, "sun"), ("w:closely.", "LOOK CLOSELY", .74, .4, .5, "pill")]),
    S("moundplain", WIDE, "So Tumble sits by the tower. He is very, very still. And he looks closely, down low, at the little holes.", trans="cut", beat="solution", tag="Tumble sits by the tower",
      cam2=(1180, 660, 1500), actors=[TU(700), MI(560, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 300, 2.4), ("fly", "w:still.", "milo", 600, 720, 1.6), ("trunk", "w:low,", "tumble", 20, .8)],
      words=[("w:still.", "VERY STILL", .74, .2, .56, "pill"), ("w:low,", "DOWN LOW", .74, .31, .6, "sun")]),
    S("moundplain", (900, 680, 1300), "Can you be still, like Tumble? Make your eyes look very closely!", q=True, beat="solution", tag="copy me: still and look closely", pause=3.0,
      cam2=(900, 680, 1600), actors=[TU(T0), MI(380, 740)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", "w:closely!", "milo", "wow"), ("hop", "wait:2.0", "milo")],
      words=[("w:still,", "SO STILL!", .44, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .44, .28, .62, "pill")]),
    S("moundplain", CLOSE, "And look! Out of the little holes come tiny termites! One, two, three... so many!", beat="solution", tag="out come the termites",
      cam2=(1360, 800, 560), actors=[TU(T1)], hide=["tumble", "milo"], props=[LINE()],
      fx=MARCH("w:Out", 7, .35) + WALKUP("w:One,", 9),
      words=[("w:termites!", "TERMITES!", .74, .3, .6, "sun"), ("w:many!", "SO MANY!", .74, .44, .6, "pill")]),
    S("moundplain", (1160, 640, 1500), "Who built the tall mud tower? Tiny termites, or a big hippo?", q=True, beat="solution", tag="question: termites or a hippo", pause=3.2,
      cam2=(1160, 640, 1840), actors=[TU(T0)], hide=["milo"], props=[LINE()],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:termites,", ["TERMITES", "HIPPO"], 0, "wait:1.8")] + LINED() + WALKUP(0.2, 13)),
    S("moundplain", TH("moundplain", stage=AT), "Hello, termites! You are so tiny, and your tower is so big!", who="tumble", beat="solution", tag="Tumble: hello, termites",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:Hello,", "tumble"), ("face", "w:tiny,", "tumble", "wow"), ("trunk", "w:big!", "tumble", -80, .6), FLAP("w:big!", 5)],
      words=[("w:Hello,", "HELLO!", .74, .2, .7, "sun"), ("w:big!", "SO BIG!", .74, .32, .66, "pill")]),
    S("moundplain", (1340, 640, 1000), "Look, Milo! Each termite carries a tiny bit of soil, up, up, up the tower.", beat="solution", tag="the termites carry soil up",
      cam2=(1340, 600, 860), actors=[TU(T1)], hide=["tumble", "milo"], props=[LINE()],
      fx=LINED() + WALKUP(0.1, 11),
      words=[("w:soil,", "BITS OF SOIL", .72, .34, .52, "sun"), ("w:up,:1", "UP, UP, UP!", .72, .48, .56, "pill")]),
    S("moundplain", TH("moundplain", stage=AT), "So many tiny friends, working together, made one big tower!", who="tumble", beat="solution", tag="Tumble: working together",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:many", "tumble"), ("trunk", "w:together,", "tumble", -60, .6), ("trunk", "w:big", "tumble", 0, .5), WAG("w:tower!", 5)],
      words=[("w:together,", "TOGETHER!", .72, .26, .62, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 540, 1560), "Tiny termites build their mound, out of soil. Bit, by bit, by bit!", beat="fact", tag="fact: built out of soil",
      cam2=(960, 550, 1440), props=[prop("te", A.termite, 600, 640, 1.0), prop("so", A.soilpile, 1340, 820, 1.4), prop("md", A.mound, 1340, 800, .5, True)],
      fx=[("to", "w:termites", "#{p}te-feel", {"rotation": -8, "svgOrigin": "120 -70", "duration": .25, "yoyo": True, "repeat": 5}, "the termite's feelers wiggle"),
          ("to", "w:soil.", "#{p}te-crumb", {"opacity": 1, "duration": .2}, "the termite holds a crumb of soil"),
          ("to", "w:soil.", "#{p}so", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the soil pile pulses"),
          ("show", "w:Bit,", "md"), ("to", "w:Bit,", "#{p}so", {"opacity": 0, "duration": .4}, "")],
      words=[("w:termites", "TINY TERMITES", .5, .26, .46, "pill"), ("w:soil.", "SOIL!", .7, .24, .7, "sun")]),
    S("paper", (960, 600, 1300), "What do termites build their mound with? Soil, or ice cream?", q=True, beat="fact", tag="question: soil or ice cream", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("te", A.termite, 960, 780, .8)],
      fx=[("signs", "w:Soil,", ["SOIL", "ICE CREAM"], 0, "wait:1.8"), ("to", "w:build", "#{p}te-feel", {"rotation": -8, "svgOrigin": "120 -70", "duration": .25, "yoyo": True, "repeat": 9}, "the termite's feelers wiggle")]),
    S("paper_blue", (960, 540, 1560), "A termite mound can be very, very tall. Taller than a grown-up!", beat="fact", tag="fact: taller than a grown-up",
      cam2=(960, 550, 1440), props=[prop("md", A.mound, 1120, 900, .85), prop("gu", A.grownup, 720, 900, .6)],
      fx=[("to", "w:tall.", "#{p}md", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the mound pulses"),
          ("to", "w:grown-up!", "#{p}gu", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the grown-up shape pulses")],
      words=[("w:tall.", "VERY TALL!", .3, .4, .5, "sun"), ("w:grown-up!", "TALLER THAN A GROWN-UP", .42, .2, .4, "pill")]),
    S("paper_blue", (960, 600, 1300), "Which is taller? The termite mound, or the grown-up?", q=True, beat="fact", tag="question: mound or grown-up", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("md", A.mound, 1120, 900, .75), prop("gu", A.grownup, 760, 900, .52)],
      fx=[("signs", "w:mound,", ["MOUND", "GROWN-UP"], 0, "wait:1.8"), ("to", "w:taller?", "#{p}md", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 7}, "the mound pulses")]),
    S("paper_pink", (960, 540, 1560), "Thousands of termites live together. A big, big family, called a colony!", beat="fact", tag="fact: a colony",
      cam2=(960, 550, 1440), props=[prop("cr", A.crowd, 960, 720, 1.2)],
      fx=[("to", "w:Thousands", "#{p}cr", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the colony pulses"),
          ("to", "w:colony!", "#{p}cr", {"y": -10, "duration": .2, "yoyo": True, "repeat": 5}, "the termites bounce")],
      words=[("w:together.", "LIVE TOGETHER", .5, .26, .46, "pill"), ("w:colony!", "A COLONY!", .5, .4, .6, "sun")]),
    S("paper_pink", (960, 600, 1300), "Do termites live all alone, or together?", q=True, beat="fact", tag="question: alone or together", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("cr", A.crowd, 960, 700, .9)],
      fx=[("signs", "w:alone,", ["ALONE", "TOGETHER"], 1, "wait:1.8"), ("to", "w:together?", "#{p}cr", {"y": -10, "duration": .2, "yoyo": True, "repeat": 9}, "the termites bounce")]),
    # ------------------------------------------------------------ WARM ENDING: at the water hole; the rhyme and the tune
    S("waterhole", WIDE, "Then Tumble goes on, to the water hole. He has a big drink, and waves his trunk at the tall mud tower!", trans="cut", beat="ending", tag="Tumble at the water hole",
      cam2=(980, 580, 1700), actors=[TU(360, 925), MI(1100, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 260, 2.4), ("trunk", "w:drink,", "tumble", 40, .6), ("trunk", "w:waves", "tumble", -90, .5), ("trunk", "w:tall", "tumble", -60, .3),
          ("trunk", "w:tower!", "tumble", -90, .3), ("fly", "w:big", "milo", 1420, 700, 1.4)],
      words=[("w:drink,", "A BIG DRINK!", .5, .26, .56, "sun"), ("w:waves", "BYE, TOWER!", .5, .4, .56, "pill")]),
    S("waterhole", TH("waterhole", stage=[TU(620, 925)]), "Hooray! I found the builders! Looking closely was the best way!", who="tumble", beat="ending", tag="Tumble: I found the builders",
      actors=[TU(620, 925)], hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), TALL("w:Hooray!", 3), ("trunk", "w:found", "tumble", -90, .5), ("trunk", "w:best", "tumble", 0, .5), FLAP("w:best", 5)],
      words=[("w:Hooray!", "HOORAY!", .72, .24, .8, "sun"), ("w:best", "THE BEST WAY!", .72, .4, .56, "pill")]),
    S("moundplain", TH("moundplain", 960, 100, 30, stage=AT), RHYME, who="tumble", trans="cut", beat="ending", tag="the tower rhyme",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), TALL("w:Bump,:1", 3), ("nod", "w:Who", "tumble"), ("trunk", "w:Tiny", "tumble", -60, .5), ("nod", "w:one,:2", "tumble"), ("trunk", "w:done!", "tumble", 0, .5)],
      words=[("w:Bump,:1", "BUMP, BUMP!", .74, .24, .56, "sun"), ("w:Tiny", "TINY TERMITES!", .74, .36, .46, "pill"), ("w:together,", "TOGETHER!", .74, .48, .56, "sun")]),
    S("moundplain", (1000, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the tower tune", cam2=(1180, 620, 1400),
      actors=[TU(T0), MI(500, 680)], props=[LINE()],
      fx=[("face", 0.02, "tumble", "happy"), ("fly", TB(1), "milo", 1160, 620, 2.4), ("trunk", TB(2), "tumble", -80, .5), FLAP(TB(4), 5), ("fly", TB(6), "milo", 1720, 700, 2.4), ("trunk", TB(6), "tumble", 0, .5),
          ("hop", TB(8), "tumble"), ("fly", TB(11), "milo", 1160, 620, 2.0), WAG(TB(12), 5), ("hop", TB(14), "tumble")]
         + LINED() + WALKUP(0.2, 17)
         + [("word", TB(0), "BUMP, BUMP!", {"x": 620, "y": 260, "size": 70, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "TINY TERMITES!", {"x": 620, "y": 260, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "TOGETHER!", {"x": 620, "y": 260, "size": 64, "cls": "pill", "hold": 1.9})]),
    S("moundplain", MB("moundplain", 820, stage=[TU(T0), MI(560, 600)]), "Tumble, you were still, and you looked closely. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[TU(T0), MI(560, 600)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .7, .26, .7, "sun")]),
    S("moundplain", (900, 660, 1400), "Do you remember? How did Tumble find the builders? Looking closely, or running fast?", q=True, beat="ending", tag="question: closely or fast", pause=3.2,
      cam2=(900, 660, 1720), actors=[TU(T0)], hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:closely,", ["LOOKING", "RUNNING"], 0, "wait:1.8"), FLAP("wait:1.0", 5)]),
    S("paper", (960, 600, 1300), "And who are the tiny builders? Termites, or giraffes?", q=True, beat="ending", tag="question: termites or giraffes", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("te", A.termite, 960, 780, .8)],
      fx=[("signs", "w:Termites,", ["TERMITES", "GIRAFFES"], 0, "wait:1.8"), ("to", "w:builders?", "#{p}te-feel", {"rotation": -8, "svgOrigin": "120 -70", "duration": .25, "yoyo": True, "repeat": 9}, "the termite's feelers wiggle")]),
    S("moundplain", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1080, 600, 1700),
      actors=[TU(T0), MI(380, 720)], props=[LINE()],
      fx=[("face", 0.02, "tumble", "happy")] + LINED() + WALKUP(0.2, 13) + [TALL("w:Bump,:1", 3), ("fly", "w:Who", "milo", 460, 640, 1.6), ("trunk", "w:Tiny", "tumble", -80, .5), ("trunk", "w:done!", "tumble", 0, .5), ("fly", "w:together,", "milo", 340, 720, 1.4)],
      words=[("w:Bump,:1", "BUMP, BUMP!", .44, .2, .5, "sun"), ("w:Tiny", "TINY TERMITES!", .44, .28, .42, "pill"), ("w:together,", "TOGETHER!", .44, .36, .5, "sun")]),
    S("moundplain", (1080, 600, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1080, 600, 1400),
      actors=[TU(T0), MI(380, 720)], props=[LINE()],
      fx=[("face", 0.02, "tumble", "happy")] + LINED() + WALKUP(0.1, 7) + [("hop", 0.6, "tumble"), ("fly", 1.0, "milo", 460, 660, 1.8), ("trunk", 1.4, "tumble", -90, .5), ("trunk", 2.6, "tumble", 0, .5), ("hop", 3.2, "tumble")],
      words=[(TB(3), "FRIENDS!", .5, .22, .8, "sun")]),
    S("savanna", (900, 620, 1600), "What a busy, sunny day, with so many tiny friends! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(920, 620, 1800), actors=[TU(620), MI(1200, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:sunny", "milo"), ("trunk", "w:See", "tumble", -60, .5), ("hop", "w:adventure,", "tumble"), ("fly", "w:tiny", "milo", 1140, 560, 1.2)],
      words=[("w:friends!:1", "TINY FRIENDS!", .3, .2, .56, "sun"), ("w:See", "SEE YOU SOON!", .3, .3, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep41:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: one tall red mud tower on the savanna, a tiny Milo looking up at it; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep41": {"place": "savanna", "cam": (1000, 560, 1500),
                "actors": [("milo", 640, 860, .55, False, "")],
                "props": [(A.mound_thumb, 1300, 960, 1.15)],
                "words": [("SO BIG!", 640, 400, 160, "sun", -5)]},
}
