"""za_ep25 - Milo's Zoo Adventures: "Can Poppy Catch a Snowflake?" (cartoon adventure, the 3D music-and-sync process: "beat"). Arctic week:
Poppy the polar bear cub.
The first snow of winter is falling, and Poppy wants to catch ONE snowflake and see its shape. Obstacle 1: she catches one on her tongue, and it
melts (her tongue is warm). Obstacle 2: one lands on her warm paw pad and turns into a little drop of water. Obstacle 3: Milo catches one on his
little wing at the top of the hill, and it melts too; and on the white snow a snowflake cannot be seen at all ("white on white"). Low moment:
"maybe I can never see a snowflake's shape" (Poppy is a little sad, never crying; Milo stays). Poppy finds the idea herself: warm things melt
them and white snow hides them, so she needs something COLD and DARK: a flat dark stone, left in the snow for a while so it gets cold. A
snowflake lands on it and stays, and they count its six arms. She SAYS the rhyme, the tune is played on instruments, evening, thank-yous. Nobody
is hurt, lost, crying or trapped; nobody is in danger.

FACTS, read at the source on Dec 1 2026, about 7:45 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [SJ]   NOAA SciJinks, "How Do Snowflakes Form?" (scijinks.gov/about/k-12-education/ice-snow/how-do-snowflakes-form; the same text on
        nesdis.noaa.gov/about/k-12-education/ice-snow/how-do-snowflakes-form)
   "This begins to form a slowly growing ice crystal--a snowflake!"   "The crystal structure of frozen ice is a six-sided shape."
   "Therefore an icy facet is six-sided as well."
 [UK]   UCAR Center for Science Education, "What Are Snowflakes?" (scied.ucar.edu/kids/snowstorms-blizzards/snowflakes)
   "Each snowflake is made of as many as 200 ice crystals."
   "They form a hexagonal (six-sided) shape because that is how water molecules organize themselves as they freeze."
   "Take the black paper and magnifying glass with you."   "Hold the black paper flat so that snowflakes fall on it."
   "Keep your hands at the edges of the paper to avoid melting snowflakes."
 [UA]   UCAR Center for Science Education, "Catching Snowflakes" (scied.ucar.edu/activity/catching-snowflakes)
   "Snowflakes are made from ice crystals which grow in symmetrical shapes in the atmosphere."
   "Head outside into the falling snow with black construction paper and magnifying glasses."
   "Keep your hands at the paper's edges so avoid melting or crushing the snowflakes."
 Said as facts in the film (three fact boards, questions, recap): a snowflake is made of ice, tiny ice crystals stuck together [SJ, UK, UA];
 a snowflake has six sides [SJ, UK]; people catch snowflakes on black paper to look at them, and hold the paper by its edges so warm hands do
 not melt them [UK, UA].
 NOT said as facts: that no two snowflakes are alike (UCAR: "they can look alike"), why black paper works (no page says), that a surface must
 be chilled first (no page says: the cold stone is THIS story, shown, not taught), anything about polar bears' bodies. Poppy's tongue and paw,
 Milo's wing, the stone, the rhyme and the tune are the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep10 as A10        # the snowy hill places (snowbottom, hilltop, hillmid) and arctic_eve
import art_za_ep13 as A13        # think_bulb
import art_za_ep25 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep25", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Can Poppy Catch a Snowflake?", "thumb_text": "SO PRETTY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Poppy catch a snowflake? The first snow of winter is falling, and Poppy the polar bear cub wants to catch just one snowflake "
                      "and see its shape. But it melts on her tongue, it melts on her paw, and on the white snow she cannot see it at all... Then Poppy "
                      "has her very own idea. A gentle Arctic adventure for ages 2-6 about thinking it through, with questions to answer, moves to copy, "
                      "a snowflake to count and a little tune.\n"
                      "Kids see that a snowflake is made of ice, tiny ice crystals stuck together, that a snowflake has six sides, and that people catch "
                      "snowflakes on black paper to look at them, holding the paper by its edges so warm hands do not melt them.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNOAA SciJinks (how do snowflakes form?); UCAR Center for Science Education (what are snowflakes?; "
                      "catching snowflakes)."),
      "tags": ["snowflakes for kids", "snowflake shape", "snow for kids", "polar bear cub", "polar bear for kids", "arctic animals for kids", "winter for kids",
               "first snow", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

MF = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)                     # Milo flying
PB = lambda x, y, s=.6, f=False: ("poppy", "bear", x, y, s, f)                       # Poppy (f=True: she faces left)
STONE = (1180, 940, .8)                                                             # the dark stone on the stones_snow shore
STAGES = {
    "arctic_snow": [PB(1120, 900, .6, True), MF(700, 540)],
    "field_snow": [PB(1300, 935, .6, True), MF(880, 560)],
    "hillmid_snow": [PB(640, 920, .6), MF(1200, 600)],
    "hilltop_snow": [PB(480, 880, .6), MF(1040, 560)],
    "stones_snow": [PB(640, 900, .6), MF(1500, 540)],
    "arctic_eve": [PB(640, 900, .6), MF(1500, 520)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PCL = lambda place, w=1000, dx=0, dy=-40, part="all", stage=None: C(place, "poppy", part, w, dx, dy, stage=stage)    # Poppy, close
MCL = lambda place, w=820, dx=0, dy=-60, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)               # Milo, close (low: room for words)

SNOWY = ("arctic_snow", "field_snow", "hillmid_snow", "hilltop_snow", "stones_snow")
SNOW_FALL = ("fromto", 0.0, "#{p}snow", {"y": 0}, {"y": 1100, "duration": 16, "ease": "none", "repeat": 4}, "")     # the falling snow (background)

FK = lambda x, y, s=.5, hidden=True, name="fk": prop(name, A.bigflake, x, y, s, hidden)
DROP = lambda x, y, s=.8: prop("dr", A.drop, x, y, s, True)
ST = lambda x=STONE[0], y=STONE[1], s=STONE[2]: prop("st", A.stone, x, y, s)
FROST = lambda x=STONE[0], y=STONE[1], s=STONE[2]: prop("fr", A.frost, x, y - 10, s, True)


def FALL(at, d=2.4, h=520, s=.5, name="fk", sway=60):
    """A snowflake drifts down onto its place: shown at `at`, from h px higher (and a little to the side), landing after d seconds."""
    return [("to", at, "#{p}%s_w" % name, {"opacity": 1, "duration": .25}, ""),
            ("fromto", at, "#{p}%s" % name, {"y": -h / s, "x": sway / s, "rotation": -40}, {"y": 0, "x": 0, "rotation": 0, "duration": d, "ease": "sine.out"}, "a snowflake drifts down")]


def MELT(at, name="fk"):
    return [("to", at, "#{p}%s" % name, {"scale": .1, "opacity": 0, "transformOrigin": "50% 50%", "duration": .7, "ease": "power2.in"}, "the snowflake melts"),
            ("fromto", at, "#{p}dr_w", {"opacity": 0}, {"opacity": 1, "duration": .5, "delay": .5}, "a little drop of water")]


TWINKLE = lambda at, name="fk", n=5: ("to", at, "#{p}%s-f" % name, {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .45, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the snowflake sparkles")
JAW = lambda at, hold=2.6: ("to", at, "#{p}poppy-jaw", {"opacity": 1, "duration": .25, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "Poppy opens her mouth")
PAW_UP = lambda at, hold=4.0: ("to", at, "#{p}poppy-fl", {"rotation": -80, "svgOrigin": "140 -150", "duration": .5, "yoyo": True, "repeat": 1, "repeatDelay": hold, "ease": "sine.inOut"}, "Poppy holds out her paw")
PAW_HOLD = lambda: ("fromto", 0.02, "#{p}poppy-fl", {"rotation": -80, "svgOrigin": "140 -150"}, {"rotation": -80, "svgOrigin": "140 -150", "duration": .1}, "")
FROSTY = lambda at: ("fromto", at, "#{p}fr-0,#{p}fr-1,#{p}fr-2,#{p}fr-3", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"},
                     {"opacity": 1, "scale": 1, "duration": .5, "stagger": .3, "yoyo": True, "repeat": 3}, "the stone gets cold")

# where things land (world x, y): Poppy's mouth (facing left in field_snow), her lifted paw (hillmid_snow), Milo's wing (hilltop_snow)
MOUTH = (1300 - 305 * .6, 935 - 236 * .6)
PAW = (640 + 290 * .6, 920 - 128 * .6)
WING = (940, 490)
TOP = (STONE[0], STONE[1] - 62 * STONE[2])          # the stone's top face
FLAKE_ON_STONE = lambda hidden=False: FK(TOP[0], TOP[1] - 40, .55, hidden)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # snowflake, snowflake, falling slow (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # six little arms on the stone below (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "B4:1 D5:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Snowflake, snowflake, falling slow, six little arms on the stone below! Cold and dark, so you can stay, the prettiest snowflake I've seen today!"

SCAM = (960, 740, 1200)                           # Poppy and the stone with its snowflake, both whole
CNT = (TOP[0], TOP[1] - 30, 820)                  # close on the snowflake on the stone
NUMS = ["One,", "two,", "three,", "four,", "five,", "six"]


def armword(k, cam=CNT, r=118):
    """(fx, fy) of the tip of arm k of the snowflake on the stone (arm 0 straight up, then clockwise), a little outside the tip."""
    import math
    a = math.radians(-90 + 60 * k); x = TOP[0] + r * math.cos(a); y = TOP[1] - 40 + r * math.sin(a)
    return round((x - cam[0]) / cam[2] + .5, 3), round((y - cam[1]) / (cam[2] * 9 / 16) + .5, 3)


SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: snow falling, one big snowflake by Poppy
    S("arctic_snow", (1000, 600, 1500), "Can Poppy catch a snowflake? The first snow of winter is falling!", beat="hook", tag="hook: Poppy and the first snowflake",
      cam2=(1020, 560, 1380), hide=["milo"], props=[FK(820, 560, .7)],
      fx=[("face", 0.02, "poppy", "wow"), ("lookat", 0.3, "poppy", -12), *FALL(0.1, 4.6, 520, .7, sway=-80), TWINKLE(2.0, n=7)],
      words=[("w:snowflake?", "A SNOWFLAKE?", .3, .16, .8, "sun"), ("w:snow", "FIRST SNOW!", .3, .3, .6, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to catch one snowflake and see its shape
    S("arctic_snow", WIDE, "Hello, I'm Milo! I'm visiting my friend Poppy, the polar bear cub, in the snowy Arctic.", trans="iris", beat="goal", tag="Milo and Poppy in the snow",
      cam2=(980, 560, 1820), fx=[("hop", "w:Hello,", "milo"), ("nod", "w:Poppy,", "poppy"), ("fly", "w:snowy", "milo", 780, 520, 1.4)],
      words=[("w:Poppy,", "POPPY", .58, .34, .7, "pill"), ("w:Arctic.", "THE ARCTIC", .5, .14, .7, "sun")]),
    S("arctic_snow", PCL("arctic_snow", 1000, -60, -40), "Hi, Milo! Look, it's snowing! I want to catch one snowflake, and see its shape.", who="poppy", beat="goal", tag="Poppy: I want to catch one",
      hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("lookat", "w:Look,", "poppy", -14), ("lookat", "w:want", "poppy", 0), ("nod", "w:shape.", "poppy")],
      words=[("w:one", "ONE SNOWFLAKE!", .38, .14, .7, "sun"), ("w:shape.", "ITS SHAPE?", .38, .28, .6, "pill")]),
    S("arctic_snow", MCL("arctic_snow"), "Its shape? Do snowflakes have a shape?", beat="goal", tag="Milo: do they have a shape?",
      hide=["poppy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:shape?:1", "milo"), ("hop", "w:shape?:2", "milo")],
      words=[("w:Do", "A SHAPE?", .5, .14, .8, "sun")]),
    S("arctic_snow", PCL("arctic_snow", 1040, -60, -40), "I think so! Let's catch one, and look very closely!", who="poppy", beat="goal", tag="Poppy: let's catch one",
      hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:think", "poppy"), ("hop", "w:catch", "poppy")],
      words=[("w:catch", "LET'S CATCH ONE!", .4, .14, .66, "sun")]),
    S("paper_blue", (960, 520, 1560), "Here is a surprise! A snowflake is made of ice. Tiny ice crystals, all stuck together!", beat="fact", tag="fact: a snowflake is ice",
      cam2=(960, 530, 1480), props=[prop("ib", A.iceboard, 960, 560, .9)],
      fx=[("fromto", "w:Tiny", "#{p}ib-zoom", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "ease": "back.out(1.6)"}, "the magnifier shows the ice crystals"),
          ("to", "w:together!", "#{p}ib-zoom", {"scale": 1.05, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:ice.", "ICE!", .28, .14, .8, "sun"), ("w:crystals,", "ICE CRYSTALS", .72, .14, .6, "pill")]),
    S("paper_blue", (960, 600, 1560), "What is a snowflake made of? Ice, or cotton?", q=True, beat="fact", tag="question: ice or cotton", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("ib", A.iceboard, 960, 700, .8)], fx=[("signs", "w:Ice,", ["ICE", "COTTON"], 0, "wait:1.8")]),
    S("arctic_snow", PCL("arctic_snow", 1060, -60, -40), "Can you catch snowflakes too? Hold out your hands, and look up!", q=True, who="poppy", beat="goal", tag="copy me: hands out, look up", pause=3.0,
      hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("lookat", "w:look", "poppy", -16), ("hop", "wait:0.4", "poppy")],
      words=[("w:hands,", "HANDS OUT!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .28, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: on her tongue, it melts
    S("field_snow", WIDE, "Poppy has an idea. She opens her mouth, and sticks out her tongue. Here comes a snowflake!", trans="iris", beat="obstacle1", tag="the tongue idea",
      cam2=(1060, 600, 1700), props=[FK(*MOUTH, .3)], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:idea.", "poppy"), JAW("w:opens", 5.0), *FALL("w:Here", 2.2, 420, .3)],
      words=[("w:tongue.", "TONGUE OUT!", .55, .2, .8, "sun")]),
    S("field_snow", PCL("field_snow", 760, 0, -60, "head"), "Got it! Oh... it's gone! It melted on my warm tongue.", who="poppy", beat="obstacle1", tag="Poppy: it melted",
      hide=["milo"], props=[FK(*MOUTH, .3, False), DROP(MOUTH[0] - 15, MOUTH[1] + 35, .5)],
      fx=[("face", 0.02, "poppy", "happy"), JAW(0.02, .9), *MELT("w:gone!"), ("face", "w:gone!", "poppy", "wow"), ("face", "w:melted", "poppy", "sad")],
      words=[("w:melted", "MELTED!", .7, .16, .8, "sun"), ("w:warm", "WARM!", .7, .3, .6, "pill")]),
    S("field_snow", MCL("field_snow"), "Your tongue is warm, Poppy. A snowflake is ice, and ice melts when it is warm.", beat="obstacle1", tag="Milo: ice melts when warm",
      hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:ice,", "milo"), ("hop", "w:melts", "milo")],
      words=[("w:melts", "ICE MELTS", .5, .14, .7, "sun")]),
    S("field_snow", (1100, 640, 1400), "Can Poppy see the snowflake on her tongue? Yes, or no?", q=True, beat="obstacle1", tag="question: can she see it", pause=3.2,
      cam2=(1100, 650, 1340), hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2: on her paw pad, it turns into a drop of water
    S("hillmid_snow", WIDE, "So Poppy climbs up to the snowy ledge. She holds out her paw, and a snowflake lands on her paw pad!", trans="iris", beat="obstacle2", tag="the paw idea",
      cam2=(900, 600, 1700), actors=[PB(220, 920), MF(1200, 600)], props=[FK(PAW[0] + 0, PAW[1] - 30, .3)],
      fx=[("walk", 0.2, "poppy", 420, 3.2), PAW_UP("w:paw,", 6.0), *FALL("w:lands", 1.6, 380, .3)],
      words=[("w:ledge.", "UP WE GO!", .5, .16, .8, "sun"), ("w:pad!", "PAW PAD!", .66, .3, .6, "pill")]),
    S("hillmid_snow", PCL("hillmid_snow", 820, 80, -20), "Oh! It turned into a little drop of water! My paw is warm too.", who="poppy", beat="obstacle2", tag="Poppy: a drop of water",
      hide=["milo"], props=[FK(PAW[0], PAW[1] - 30, .3, False), DROP(PAW[0], PAW[1] - 20, .5)],
      fx=[PAW_HOLD(), ("face", 0.02, "poppy", "wow"), *MELT("w:turned"), ("face", "w:warm", "poppy", "sad")],
      words=[("w:drop", "A DROP!", .78, .16, .8, "sun"), ("w:warm", "WARM PAW", .78, .3, .6, "pill")]),
    S("hillmid_snow", MCL("hillmid_snow"), "Oh, Poppy! Warm paws melt snowflakes, too.", beat="obstacle2", tag="Milo: warm paws melt them",
      hide=["poppy"], fx=[("face", 0.02, "milo", "sad"), ("hop", "w:Poppy!", "milo")],
      words=[("w:Warm", "WARM PAWS", .5, .14, .7, "sun")]),
    S("hillmid_snow", (760, 640, 1400), "What did the snowflake turn into? A drop of water, or a pebble?", q=True, beat="obstacle2", tag="question: drop or pebble", pause=3.2,
      cam2=(760, 650, 1340), hide=["milo"], props=[DROP(PAW[0], PAW[1] - 20, .5)], fx=[PAW_HOLD(), ("to", 0.02, "#{p}dr_w", {"opacity": 1, "duration": .2}, ""), ("signs", "w:drop", ["DROP", "PEBBLE"], 0, "wait:1.8")]),
    S("paper_pink", (960, 520, 1560), "Here is another surprise! A snowflake has six sides. Let's count its arms! One, two, three, four, five, six!", beat="fact", tag="fact: six sides",
      cam2=(960, 530, 1480), props=[prop("sx", A.sixboard, 960, 540, .62)],
      fx=[("fromto", 0.02, "#{p}sx-n0,#{p}sx-n1,#{p}sx-n2,#{p}sx-n3,#{p}sx-n4,#{p}sx-n5", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          *[("fromto", "w:" + (n if k < 5 else "six:2"), "#{p}sx-n%d" % k, {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .3, "ease": "back.out(2)"}, "number %d" % (k + 1)) for k, n in enumerate(NUMS)],
          ("to", "w:six:2", "#{p}sx-bf", {"rotation": 30, "transformOrigin": "50% 50%", "duration": 1.6, "ease": "sine.inOut"}, "")],
      words=[("w:sides.", "SIX SIDES!", .84, .16, .6, "sun")]),
    S("paper_pink", (960, 600, 1560), "How many sides does a snowflake have? Six, or two?", q=True, beat="fact", tag="question: six or two", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("sx", A.sixboard, 960, 640, .56)], fx=[("signs", "w:Six,", ["SIX", "TWO"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: on Milo's wing, it melts; and white on white
    S("hilltop_snow", WIDE, "Milo wants to help. He flies up to the top of the hill, and catches a snowflake on his little wing.", trans="iris", beat="obstacle3", tag="Milo's wing idea",
      cam2=(900, 560, 1700), actors=[PB(480, 880), MF(1500, 300)], props=[FK(*WING, .26)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", "w:flies", "milo", 1040, 560, 2.0), ("lookat", "w:flies", "poppy", -10), *FALL("w:catches", 1.8, 360, .26)],
      words=[("w:help.", "I CAN HELP!", .7, .16, .7, "sun")]),
    S("hilltop_snow", MCL("hilltop_snow", 820, 0, -40), "I've got one! Oh, no. It melted too! My wing is warm, as well.", beat="obstacle3", tag="Milo: it melted too",
      hide=["poppy"], props=[FK(*WING, .26, False), DROP(WING[0], WING[1] + 10, .4)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:got", "milo"), *MELT("w:no."), ("face", "w:melted", "milo", "sad")],
      words=[("w:melted", "MELTED TOO!", .5, .12, .7, "sun")]),
    S("hilltop_snow", PCL("hilltop_snow", 1060, 60, -40), "And on the white snow, I can't see them at all. White on white!", who="poppy", beat="obstacle3", tag="Poppy: white on white",
      hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("lookat", "w:snow,", "poppy", 18), ("lookat", "w:White", "poppy", 0)],
      words=[("w:White", "WHITE ON WHITE!", .74, .14, .62, "sun")]),
    S("hilltop_snow", (1000, 520, 1300), "Can you flap like Milo? Flap, flap, flap your little wings!", q=True, beat="obstacle3", tag="copy me: flap like Milo", pause=3.0,
      cam2=(1000, 530, 1240), hide=["poppy"], fx=[("hop", "w:Flap,:1", "milo"), ("hop", "w:wings!", "milo"), ("hop", "wait:0.4", "milo", 2)],
      words=[("w:Flap,:1", "FLAP, FLAP!", .26, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .26, .36, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: every snowflake melts or hides (gentle: nobody cries, Milo stays)
    S("hilltop_snow", WIDE, "Poppy sits down in the snow. Every snowflake melts, or hides in the white snow. She feels a little sad.", beat="low", tag="Poppy a little sad",
      cam2=(900, 560, 1800), actors=[PB(480, 880), MF(1000, 560)], fx=[("face", 0.02, "poppy", "sad"), ("lookat", "w:sits", "poppy", 14), ("fly", "w:Every", "milo", 820, 600, 1.8), ("lookat", "w:hides", "poppy", 4), ("lookat", "w:She", "poppy", 16)],
      words=[("w:melts,", "MELTS...", .66, .16, .6, "pill"), ("w:sad.", "A LITTLE SAD", .4, .16, .62, "pill")]),
    S("hilltop_snow", PCL("hilltop_snow", 1000, 60, -40), "Maybe I can never see a snowflake's shape.", who="poppy", beat="low", tag="Poppy: maybe never",
      hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("lookat", 0.1, "poppy", 14)],
      words=[("w:never", "NEVER?", .74, .14, .7, "pill")]),
    S("hilltop_snow", MCL("hilltop_snow", 820, 0, -40), "It's okay, Poppy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: I'm right here",
      hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:right", "milo"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .5, .12, .66, "sun")]),
    S("hilltop_snow", (560, 640, 1400), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(560, 650, 1340), hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("lookat", 0.1, "poppy", 14), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: something cold and dark
    S("stones_snow", PCL("stones_snow", 1100, 120, -60), "Wait! Warm things melt snowflakes. And white snow hides them. I need something cold, and dark!", who="poppy", beat="solution", tag="Poppy's idea: cold and dark",
      hide=["milo"], props=[prop("bulb", A13.think_bulb, 800, 520, .5, True)],
      fx=[("face", 0.02, "poppy", "wow"), ("show", "w:Wait!", "bulb"), ("nod", "w:hides", "poppy"), ("face", "w:cold,", "poppy", "happy")],
      words=[("w:cold,", "COLD!", .26, .2, .8, "sun"), ("w:dark!", "DARK!", .26, .36, .8, "pill")]),
    S("stones_snow", WIDE, "Poppy looks around. A flat, dark stone! She puts it down in the snow, and waits a little, so it gets cold.", beat="solution", tag="the dark stone",
      cam2=(1000, 600, 1700), actors=[PB(500, 900), MF(1500, 540)], props=[ST(), FROST()],
      fx=[("face", 0.02, "poppy", "happy"), ("lookat", 0.1, "poppy", 8), ("walk", "w:flat,", "poppy", 240, 2.0), ("to", "w:puts", "#{p}st_w", {"y": "-=40", "duration": .3, "yoyo": True, "repeat": 1}, "the stone goes down in the snow"),
          FROSTY("w:waits"), ("hop", "w:cold.", "milo")],
      words=[("w:stone!", "A DARK STONE!", .6, .16, .7, "sun"), ("w:cold.", "COLD!", .62, .56, .6, "pill")]),
    S("stones_snow", (1100, 700, 1400), "Which one is dark? The stone, or the snow?", q=True, beat="solution", tag="question: stone or snow", pause=3.2,
      cam2=(1100, 710, 1340), actors=[PB(740, 900)], hide=["milo"], props=[ST()], fx=[("signs", "w:stone,", ["STONE", "SNOW"], 0, "wait:1.8")]),
    S("stones_snow", (1120, 760, 1100), "Now, one snowflake falls, down, down, down... and lands on the cold, dark stone!", beat="solution", tag="the snowflake lands on the stone",
      cam2=(1150, 820, 900), hide=["milo", "poppy"], props=[ST(), FLAKE_ON_STONE(True)],
      fx=[*FALL("w:falls,", 4.2, 560, .55, sway=90)],
      words=[("w:down,:1", "DOWN, DOWN...", .6, .3, .7, "pill")]),
    S("stones_snow", SCAM, "It's not melting! And look, Milo! I can see its shape!", who="poppy", beat="solution", tag="Poppy: I can see its shape",
      hide=["milo"], actors=[PB(740, 900)], props=[ST(), FLAKE_ON_STONE()], fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:look,", "poppy"), ("face", "w:see", "poppy", "happy"), TWINKLE("w:shape!")],
      words=[("w:not", "NOT MELTING!", .5, .12, .66, "sun")]),
    S("stones_snow", CNT, "Let's count its arms! One, two, three, four, five, six!", q=True, beat="solution", tag="count the arms", pause=1.0,
      cam2=(CNT[0], CNT[1], 780), hide=["milo", "poppy"], props=[ST(), FLAKE_ON_STONE()],
      fx=[TWINKLE("w:arms!", n=9)],
      words=[("w:" + n, str(k + 1), *armword(k), .7, "sun") for k, n in enumerate(NUMS)]),
    S("stones_snow", MCL("stones_snow", 820, 0, -40), "Six little arms! Poppy, it's beautiful!", beat="solution", tag="Milo: it's beautiful",
      hide=["poppy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Six", "milo"), ("face", "w:beautiful!", "milo", "happy"), ("hop", "w:beautiful!", "milo")],
      words=[("w:beautiful!", "BEAUTIFUL!", .5, .12, .7, "sun")]),
    S("stones_snow", (1000, 640, 1600), "Why did the snowflake stay on the stone? It was cold and dark, or warm?", q=True, beat="solution", tag="question: cold or warm", pause=3.2,
      cam2=(1000, 650, 1540), actors=[PB(740, 900)], hide=["milo"], props=[ST(), FLAKE_ON_STONE()], fx=[("face", 0.02, "poppy", "happy"), TWINKLE(0.3, n=9), ("signs", "w:cold", ["COLD", "WARM"], 0, "wait:1.8")]),
    S("paper_blue", (960, 520, 1560), "People look at snowflakes like this, too! They catch them on black paper, and hold it by the edges, so warm hands don't melt them.", beat="fact", tag="fact: black paper",
      cam2=(960, 530, 1480), props=[prop("pp", A.paperboard, 960, 580, .9)],
      fx=[("to", "w:edges,", "#{p}pp-mag", {"x": "-=380", "y": "-=60", "duration": 1.6, "ease": "sine.inOut"}, "the magnifying glass moves over the snowflakes")],
      words=[("w:black", "BLACK PAPER", .36, .1, .6, "sun"), ("w:edges,", "THE EDGES!", .72, .1, .6, "pill")]),
    S("paper_blue", (960, 600, 1560), "Where can you see a white snowflake best? On black paper, or on white snow?", q=True, beat="fact", tag="question: black or white", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("pp", A.paperboard, 960, 720, .8)], fx=[("signs", "w:black", ["BLACK", "WHITE"], 0, "wait:1.8")]),
    S("stones_snow", SCAM, "Can you look closely, like Poppy? Make a circle with your fingers, and peek through!", q=True, who="poppy", beat="solution", tag="copy me: peek like Poppy", pause=3.0,
      hide=["milo"], actors=[PB(740, 900)], props=[ST(), FLAKE_ON_STONE()], fx=[("face", 0.02, "poppy", "happy"), ("lookat", "w:closely,", "poppy", 12), ("nod", "w:peek", "poppy"), ("nod", "wait:0.6", "poppy")],
      words=[("w:circle", "PEEK!", .74, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .28, .7, "pill")]),
    # ------------------------------------------------------------ the song moment: Poppy SAYS the rhyme, then the tune on instruments
    S("stones_snow", (960, 700, 1300), RHYME, who="poppy", beat="solution", tag="the snowflake rhyme",
      hide=["milo"], actors=[PB(740, 900)], props=[ST(), FLAKE_ON_STONE()], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:slow,", "poppy"), ("nod", "w:stay,", "poppy"), TWINKLE("w:prettiest")],
      words=[("w:Snowflake,:1", "SNOWFLAKE, SNOWFLAKE!", .54, .1, .45, "pill"), ("w:six", "SIX LITTLE ARMS!", .54, .2, .45, "sun"), ("w:Cold", "COLD AND DARK!", .54, .3, .45, "pill")]),
    S("stones_snow", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: snowflake, snowflake", cam2=(1060, 640, 1460),
      actors=[PB(740, 900), MF(1500, 540)], props=[ST(), FLAKE_ON_STONE()],
      fx=[("face", 0.02, "poppy", "happy"), TWINKLE(TB(0), n=11), ("hop", TB(2), "milo"), ("fly", TB(4), "milo", 1260, 600, 1.6), ("walk", TB(5), "poppy", 120, 2.0), ("nod", TB(8), "poppy"), ("fly", TB(10), "milo", 1460, 520, 1.6), ("hop", TB(13), "milo"),
          ("word", TB(0), "SNOWFLAKE, SNOWFLAKE!", {"x": 900, "y": 180, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "SIX LITTLE ARMS!", .56, .3, .62, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening, thank-yous
    S("arctic_eve", WIDE, "The snow stops, and the sun goes down. Poppy and Milo look at the snowflake, on the cold, dark stone.", trans="iris", beat="ending", tag="evening on the shore",
      cam2=(960, 560, 1860), props=[ST(1060, 960, .8), FK(1060, 960 - 62 * .8 - 40, .55, False)],
      fx=[("face", 0.02, "poppy", "happy"), ("lookat", 0.3, "poppy", 10), TWINKLE("w:snowflake,", n=7)],
      words=[("w:down.", "GOOD EVENING", .5, .16, .62, "sun")]),
    S("arctic_eve", MCL("arctic_eve"), "Poppy, you thought of it yourself. Something cold, and dark!", beat="ending", tag="Milo: your own idea",
      hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:yourself.", "milo"), ("hop", "w:dark!", "milo")],
      words=[("w:yourself.", "YOUR IDEA!", .5, .12, .7, "sun")]),
    S("arctic_eve", PCL("arctic_eve", 1000, 40, -40), "And you helped me try and try again, Milo. Thank you, friend!", who="poppy", beat="ending", tag="Poppy: thank you, friend",
      hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Thank", "poppy"), ("hop", "w:friend!", "poppy")],
      words=[("w:Thank", "THANK YOU!", .76, .14, .8, "sun")]),
    S("paper_blue", (960, 600, 1560), "Do you remember? What is a snowflake made of? Ice, or sugar?", q=True, beat="ending", tag="question: ice or sugar", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("ib", A.iceboard, 960, 700, .8)], fx=[("signs", "w:Ice,", ["ICE", "SUGAR"], 0, "wait:1.8")]),
    S("paper_pink", (960, 600, 1560), "And how many sides does a snowflake have? Six, or three?", q=True, beat="ending", tag="question: six or three", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("sx", A.sixboard, 960, 640, .56)], fx=[("to", 0.3, "#{p}sx-bf", {"rotation": 30, "transformOrigin": "50% 50%", "duration": 3, "ease": "sine.inOut"}, "the snowflake turns"), ("signs", "w:Six,", ["SIX", "THREE"], 0, "wait:1.8")]),
    S("arctic_eve", WIDE, RHYME, beat="ending", tag="the closing rhyme", cam2=(960, 560, 1860),
      props=[ST(1060, 960, .8), FK(1060, 960 - 62 * .8 - 40, .55, False)], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:slow,", "milo"), ("nod", "w:stay,", "poppy"), TWINKLE("w:prettiest")],
      words=[("w:Snowflake,:1", "SNOWFLAKE, SNOWFLAKE!", .5, .16, .45, "pill"), ("w:six", "SIX LITTLE ARMS!", .5, .25, .45, "sun"), ("w:Cold", "COLD AND DARK!", .5, .34, .45, "pill")]),
    S("arctic_eve", (960, 540, 1900), who="", sing=SING_END, beat="song", tag="song: the prettiest snowflake", cam2=WIDE,
      props=[ST(1060, 960, .8), FK(1060, 960 - 62 * .8 - 40, .55, False)], fx=[("face", 0.02, "poppy", "happy"), ("hop", 0.6, "milo"), ("nod", 1.0, "poppy"), ("hop", 1.6, "milo"), TWINKLE(0.2, n=7)],
      words=[(TB(3), "SNOWFLAKE!", .5, .18, .7, "sun")]),
    S("arctic_eve", WIDE, "What a snowy day in the Arctic! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(960, 560, 1860), props=[ST(1060, 960, .8), FK(1060, 960 - 62 * .8 - 40, .55, False)], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:snowy", "milo"), ("nod", "w:See", "poppy")],
      words=[("w:snowy", "WHAT A DAY!", .5, .16, .62, "sun"), ("w:See", "SEE YOU SOON!", .5, .3, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("arctic_eve", MCL("arctic_eve"), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", hide=["poppy"], cam2=MCL("arctic_eve", 1150, 0, -120),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:like:1", "milo", 1400, 480, 1.4), ("hop", "w:subscribe,", "milo"), ("fly", "w:See", "milo", 1500, 520, 1.2), ("hop", "w:time!", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .7, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

for _s in SHOTS:                      # the snow falls (in the background, behind the characters) in every snowy shot
    if _s["place"] in SNOWY: _s["fx"].insert(0, SNOW_FALL)

# thumbnail (thumb.py): the promise: one big six-armed snowflake on Poppy's nose; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep25": {"place": "arctic_snow", "cam": (1000, 620, 1300),
                "actors": [("bear", 760, 960, .95, False, "")],
                "props": [(A.bigflake, 1290, 560, 1.4)],                       # just in front of her nose (nose tip at about 1110, 680)
                "words": [("SO PRETTY!", 1150, 140, 130, "sun", -4)]},
}
