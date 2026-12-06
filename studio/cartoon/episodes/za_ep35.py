"""za_ep35 - Milo's Zoo Adventures: "Who Can Change Colour Under the Sea?" (cartoon adventure, the 3D music-and-sync process: "beat"). Ocean week:
Tula the sea turtle and her new friend Ollie the octopus (new character, no voice: he waves, giggles on screen and changes colour).
Ollie wants to play hide and seek. Obstacle 1: he hides by the big grey rocks and turns grey: Tula swims right past him. Obstacle 2: he hides on the
soft sand and turns sandy yellow: Tula only sees sand. Obstacle 3: he hides in the rainbow reef and turns purple like the coral: Tula swims past him
again. Low moment: "Ollie hides too well. Maybe I can't find him." (a little sad, never crying; Milo stays). Then something blinks in the purple
coral: Tula's own idea: "Ollie can change his colour, but he can't hide his eyes. I will look for his eyes!" She finds him, and again by the
rocks and on the sand. Evening at the reef, they play the colour game together, Tula SAYS the rhyme, the tune is played on instruments. Nobody is
hurt, lost, crying or trapped: hide and seek is a game Ollie chose, he is always right there, and he giggles each time he is found.
Milo is a little bird: he stands on a rock top or flies above the waves, never under the water (as in za_ep12/13/24).

FACTS, read at the source on Dec 6 2026, about 9:10 AM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [NG]  National Geographic, "Octopuses 101" (nationalgeographic.com/animals/invertebrates/facts/octopus-facts; loaded fully, a stored copy of Dec 5):
   "They can match the colors and even textures of their surroundings, allowing them to hide in plain sight."
   "They have bulbous heads, large eyes, and eight very useful arms."   "The octopus's arms are lined with hundreds of suckers"
 [NGK] National Geographic Kids, "Octopus facts" (natgeokids.com/uk/discover/animals/sea-life/octopus-facts/; the article part read verbatim):
   "They can also hide and blend in with their surroundings, too, by changing colour to grey, brown, pink, blue or green."
   "Octopuses are sea animals famous for their rounded bodies, bulging eyes and eight long arms."
 [RR]  Ranger Rick, "8 Great Octopus Facts" (kids.rangerrick.org/articles/8-great-octopus-facts/; loaded fully):
   "And it can change color, too."   "An octopus gets its name from its eight long arms."   "The arms are lined with suckers"
 [NGA] National Geographic, "8 fascinating facts about octopuses" (loaded fully): "... change the octopus's color, pattern, and texture to blend
   into its surroundings"; "with their eight arms, which can have hundreds of suckers each".
 Said as facts in the film (three fact boards, questions, recap): an octopus can change its colour to match what is around it [NG, NGK, RR, NGA];
 an octopus has eight arms [NG, NGK, RR, NGA]; its arms are lined with suckers [NG, RR, NGA].
 NOT said as facts: that an octopus cannot hide its eyes (the story's idea: Tula spots his eyes; not taught as a fact), how the colour change
 works, purple as a colour octopuses make (the coral skin is the story's picture; the boards say "match what is around it"), numbers of suckers,
 texture (shown as bumps, not said), ink, hunting.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts (kit.PT["turtle"])
import art_za_ep13 as A13        # the shore with Milo's little rock, the big rocks, think_bulb
import art_za_ep24 as A24        # the sandy sea, the rainbow reef (Milo's reef rock)
import art_za_ep35 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep35", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Can Change Colour Under the Sea?", "thumb_text": "SPOT ME?",
      "series": "Milo's Zoo Adventures",
      "description": ("Who can change colour under the sea? Tula the sea turtle has a new friend, Ollie the octopus, and he wants to play hide and seek. "
                      "But Ollie turns grey by the rocks, sandy on the sand and purple in the coral reef, and Tula swims right past him every time... "
                      "Then Tula has her very own idea. A gentle ocean adventure for ages 2-6 about looking closely and thinking, with questions to "
                      "answer, arms to count, moves to copy and a little tune.\n"
                      "Kids see that an octopus can change its colour to match what is around it, that an octopus has eight arms, and that its arms "
                      "are lined with suckers.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Octopuses 101; 8 fascinating facts about octopuses); National Geographic Kids "
                      "(octopus facts); Ranger Rick (8 great octopus facts)."),
      "tags": ["octopus for kids", "octopus cartoon", "octopus changes colour", "camouflage for kids", "sea turtle for kids", "ocean animals for kids",
               "under the sea", "hide and seek", "ocean story for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
RT = A24.REEF_TOP                                  # (1640, 250): Milo's rock at the rainbow reef
MR = lambda x=ROCK[0], y=ROCK[1], s=.5: ("milo", "milo", x, y, s)                   # Milo standing on a rock top
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y, s=.48, f=False: ("tula", "turtle", x, y, s, f)
O = lambda x, y, s=.4: ("ollie", "octopus", x, y, s)

CORAL_X, REEF_Y = 1000, 905        # Ollie in front of the purple brain coral of the rainbow reef
ROCK_X, ROCKS_Y = 1330, 905        # Ollie in front of the small grey rock of "rocks"
SAND_X, SAND_Y = 1100, 925         # Ollie on the sand of "sandy_sea"
STAGES = {
    "rainbowreef": [MR(*RT), T(300, 560, .45), O(CORAL_X, REEF_Y)],
    "shore": [MR(), T(760, 640), O(1120, 880, .36)],
    "rocks": [T(420, 600), O(ROCK_X, ROCKS_Y)],
    "sandy_sea": [T(420, 640), MF(1500, 290), O(SAND_X, SAND_Y)],
    "paper": [],
    "paper_blue": [],
    "paper_pink": [],
    "rainbowreef_eve": [MR(*RT), T(560, 600, .45), O(CORAL_X, REEF_Y)],
    "zoo_eve": [("milo", "milo", 1180, 440, .62, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TCL = lambda place, w=900, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
OCL = lambda place, w=900, dx=0, dy=-40, stage=None: C(place, "ollie", "all", w, dx, dy, stage=stage)    # Ollie, close
MRC = (RT[0] - 60, 200, 900)                       # Milo on his reef rock, close
MSC = (ROCK[0] - 60, 210, 900)                     # Milo on his little shore rock, close

BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
CIRCLE = lambda x, y, s=1.0: prop("hc", A.hidecircle, x, y, s)
BUBB = lambda x, y, s=1.0: prop("bb", A.bubbles, x, y, s)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
BOB = lambda at, who, n=5, dy=16: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
SKINS = range(4)


def SKIN(at, k, d=.8, what=None):
    """Ollie's skin crossfades to k (0 own orange, 1 rock grey, 2 sand, 3 coral purple)."""
    out = [("to", at, "#{p}ollie .sk%d" % k, {"opacity": 1, "duration": d}, what if what is not None else ["Ollie turns orange", "Ollie turns grey", "Ollie turns sandy", "Ollie turns purple"][k])]
    out += [("to", at, "#{p}ollie .sk%d" % j, {"opacity": 0, "duration": d}, "") for j in SKINS if j != k]
    return out


def START(k): return SKIN(0.02, k, .05, "")         # the shot opens with Ollie already in skin k


def ARMS(at, n=3, deg=9, d=.4):
    """all eight arms wave, neighbours in turn."""
    return [("to", at, "#{p}ollie-a%d" % i, {"rotation": deg if i % 2 else -deg, "svgOrigin": "%d %d" % A.ARM_ROOT[i], "duration": d, "yoyo": True, "repeat": 2 * n - 1,
                                              "ease": "sine.inOut", "delay": .05 * i}, "Ollie waves his arms" if i == 0 else "") for i in range(8)]


def WAVE(at, n=3):      # one outer arm waves hello
    return ("to", at, "#{p}ollie-a7", {"rotation": -38, "svgOrigin": "%d %d" % A.ARM_ROOT[7], "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Ollie waves")


def BLINK(at, n=2): return ("fromto", at, "#{p}ollie-eyeL-lid,#{p}ollie-eyeR-lid", {"opacity": 0}, {"opacity": 1, "duration": .14, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .35}, "Ollie blinks")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def RING(at): return [("to", at, "#{p}hc", {"opacity": 1, "duration": .3}, "a circle round Ollie"), ("to", at, "#{p}hc", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 5, "delay": .3}, "")]
def RISE(at, n=3): return ("fromto", at, "#{p}bb", {"y": 30, "opacity": 0}, {"y": -80, "opacity": 1, "duration": 1.6, "repeat": n, "ease": "sine.out"}, "bubbles rise")


# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 G4:1 E4:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # grey on the rock, and sandy on the sand (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 A4:1 C5:1 E5:1 C5:1 G4:1", "rest": 1}])     # purple in the coral, isn't that grand (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Grey on the rock, and sandy on the sand. Purple in the coral, isn't that grand? Change your colour, hide away. Look for the eyes, and come and play!"
NUMS = ["One,", "two,", "three,", "four,", "five,", "six,", "seven,", "eight!"]

# who is where in the shots of each place
REEF = [MR(*RT), T(300, 560, .45), O(CORAL_X, REEF_Y)]
REEF_PASS = [MR(*RT), T(120, 600, .45), O(CORAL_X, REEF_Y)]
ROCKS_PASS = [T(150, 620), O(ROCK_X, ROCKS_Y)]
SAND_PASS = [T(150, 660), MF(1500, 290), O(SAND_X, SAND_Y)]
EVE = [MR(*RT), T(560, 600, .45), O(CORAL_X, REEF_Y)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: an orange octopus turns purple in the coral; the tune plays from frame one
    S("rainbowreef", (CORAL_X, 700, 1100), "Who can change colour under the sea? Look! This little octopus is orange. And now, he is purple!", beat="hook", tag="hook: orange to purple",
      cam2=(CORAL_X, 690, 1300), hide=["milo", "tula"], actors=REEF, props=[BUBB(830, 790)],
      fx=[("face", 0.02, "ollie", "happy"), WAVE(0.1, 3), RISE(0.2, 2), *SKIN("w:purple!", 3), ("face", "w:purple!", "ollie", "wow")],
      words=[("w:colour", "COLOUR?", .74, .16, .8, "sun"), ("w:orange.", "ORANGE!", .74, .3, .66, "pill"), ("w:purple!", "PURPLE!", .74, .3, .66, "pill")]),
    S("rainbowreef", (CORAL_X - 100, 690, 1400), "Can you still see him? Yes, or no?", q=True, beat="hook", tag="question: can you see him", pause=3.2,
      cam2=(CORAL_X - 100, 690, 1750), hide=["milo", "tula"], actors=REEF, props=[CIRCLE(CORAL_X, REEF_Y - 120, .9)],
      fx=[*START(3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), BLINK("wait:0.8", 2), *RING("wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Ollie wants to play hide and seek with Tula
    S("shore", WIDE, "Hello, I'm Milo! This is my friend Tula, the sea turtle. And this is Ollie, the octopus!", trans="cut", beat="goal", tag="Milo, Tula and Ollie",
      cam2=(960, 560, 1700), fx=[("hop", "w:Milo!", "milo"), ("nod", "w:Tula,", "tula"), FLAP("w:Tula,", 5), WAVE("w:Ollie,", 3), ("fly", "w:turtle.", "milo", 1400, 420, 1.2)],
      words=[("w:Tula,", "TULA", .4, .38, .6, "pill"), ("w:Ollie,", "OLLIE", .62, .62, .6, "sun")]),
    S("shore", OCL("shore", 860, 0, 20, stage=STAGES["shore"]), "Ollie is Tula's new friend. He wants to play hide and seek!", beat="goal", tag="Ollie wants hide and seek",
      hide=["milo", "tula"], fx=[("face", 0.02, "ollie", "happy"), *ARMS(0.2, 3), ("hop", "w:hide", "ollie")],
      words=[("w:friend.", "NEW FRIEND!", .74, .2, .6, "sun"), ("w:hide", "HIDE AND SEEK!", .74, .34, .5, "pill")]),
    S("shore", TCL("shore", 860, stage=STAGES["shore"]), "Yes, let's play, Ollie! You hide, and I will find you!", who="tula", beat="goal", tag="Tula: let's play",
      hide=["milo", "ollie"], fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 7), BOB(0.2, "tula", 5), ("nod", "w:find", "tula")],
      words=[("w:hide,", "YOU HIDE!", .76, .2, .66, "sun"), ("w:find", "I WILL FIND YOU!", .76, .34, .5, "pill")]),
    S("shore", (1000, 700, 1300), "Can you wave hello to Ollie? Wave, wave!", q=True, beat="goal", tag="copy me: wave to Ollie", pause=3.0,
      cam2=(1000, 700, 1600), hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), WAVE("w:wave", 6), FLAP("w:Wave,", 9), BOB(0.2, "tula", 7)],
      words=[("w:Wave,", "WAVE!", .78, .2, .7, "sun"), ("wait:0.4", "HELLO, OLLIE!", .78, .34, .5, "pill")]),
    # ------------------------------------------------------------ FACT: eight arms (a count)
    S("paper", (960, 520, 1560), "Look at Ollie's arms! An octopus has eight arms. Let's count them!", beat="fact", tag="fact: eight arms",
      cam2=(960, 530, 1480), props=[prop("ab", A.armsboard, 960, 520, 1.0)],
      fx=[("to", "w:arms!", "#{p}ab", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the board pulses"),
          ("to", "w:eight", "#{p}abo-a0,#{p}abo-a7", {"rotation": 0, "duration": .3}, "")] + [("to", "w:eight", "#{p}abo-a%d" % i, {"y": -14, "duration": .25, "yoyo": True, "repeat": 3, "delay": .06 * i}, "the arms wiggle" if i == 0 else "") for i in range(8)],
      words=[("w:eight", "EIGHT ARMS!", .5, .12, .66, "sun")]),
    S("paper", (960, 560, 1500), "One, two, three, four, five, six, seven, eight!", q=True, beat="fact", tag="count: eight arms", pause=1.0,
      cam2=(960, 560, 1400), props=[prop("ab", A.armsboard, 960, 520, 1.0)],
      fx=[SHOW(f"w:{w}", "#{p}ab-n%d" % k, "a number tag" if k == 0 else "") for k, w in enumerate(NUMS)]
         + [("to", f"w:{w}", "#{p}abo-a%d" % k, {"y": -16, "duration": .2, "yoyo": True, "repeat": 1}, "") for k, w in enumerate(NUMS)],
      words=[("w:eight!", "8!", .82, .16, 1.0, "sun")]),
    S("paper", (960, 560, 1300), "How many arms does an octopus have? Two, or eight?", q=True, beat="fact", tag="question: two or eight", pause=3.2,
      cam2=(960, 570, 1600), props=[prop("ab", A.armsboard, 960, 520, 1.0)], fx=[("signs", "w:Two,", ["2", "8"], 1, "wait:1.8"), *[("to", "wait:0.6", "#{p}abo-a%d" % i, {"rotation": 6 if i % 2 else -6, "svgOrigin": "%d %d" % A.ARM_ROOT[i], "duration": .4, "yoyo": True, "repeat": 5}, "the arms sway" if i == 0 else "") for i in range(8)]]),
    # ------------------------------------------------------------ OBSTACLE 1: grey by the rocks
    S("rocks", WIDE, "Ready or not! Ollie swims to the big grey rocks, and he turns grey, just like a rock!", trans="cut", beat="obstacle1", tag="Ollie turns grey by the rocks",
      cam2=(1100, 600, 1500), hide=["tula"], actors=[O(ROCK_X, ROCKS_Y)], props=[BUBB(ROCK_X + 160, 760)],
      fx=[("face", 0.02, "ollie", "happy"), ("fromto", 0.1, "#{p}ollie_w", {"x": ROCK_X - 500, "y": ROCKS_Y - 200}, {"x": ROCK_X, "y": ROCKS_Y, "duration": 2.2, "ease": "sine.inOut"}, "Ollie swims to the rocks"),
          *SKIN("w:grey,:2", 1), RISE("w:grey,:2", 2)],
      words=[("w:grey,:2", "GREY!", .66, .3, .8, "sun"), ("w:rock!", "LIKE A ROCK!", .66, .44, .6, "pill")]),
    S("rocks", (800, 640, 1350), "Tula looks, and looks. Rock, rock, rock. She swims right past him!", beat="obstacle1", tag="Tula swims past the rocks",
      cam2=(1180, 650, 1450), actors=ROCKS_PASS, fx=[*START(1), ("face", 0.02, "tula", "happy"), FLAP(0.2, 13), SWIM(0.3, 1500, 6.4), BLINK("w:past", 1)],
      words=[("w:Rock,:1", "ROCK?", .4, .2, .6, "pill"), ("w:Rock,:2", "ROCK?", .58, .2, .6, "pill"), ("w:past", "RIGHT PAST HIM!", .5, .34, .56, "sun")]),
    S("rocks", (1150, 680, 1300), "Where is Ollie hiding? By the rocks, or in the coral?", q=True, beat="obstacle1", tag="question: rocks or coral", pause=3.2,
      cam2=(1150, 690, 1600), hide=["tula"], actors=[O(ROCK_X, ROCKS_Y)], props=[CIRCLE(ROCK_X, ROCKS_Y - 110, .85)],
      fx=[*START(1), ("signs", "w:rocks,", ["ROCKS", "CORAL"], 0, "wait:1.8"), BLINK("wait:0.6", 1), *RING("wait:1.8")]),
    S("rocks", OCL("rocks", 820, stage=[O(ROCK_X, ROCKS_Y)]), "Peek-a-boo! Ollie turns orange again. Here I am!", beat="obstacle1", tag="peek-a-boo: orange again",
      hide=["tula"], actors=[O(ROCK_X, ROCKS_Y)], fx=[*START(1), *SKIN("w:Peek-a-boo!", 0), ("face", "w:Peek-a-boo!", "ollie", "happy"), ("hop", "w:Here", "ollie"), *ARMS("w:orange", 2)],
      words=[("w:Peek-a-boo!", "PEEK-A-BOO!", .3, .26, .66, "sun"), ("w:Here", "HEE HEE!", .3, .4, .66, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: sandy on the sand
    S("sandy_sea", WIDE, "Now Ollie hides on the soft sand. He turns sandy yellow, just like the sand!", trans="cut", beat="obstacle2", tag="Ollie turns sandy",
      cam2=(1050, 560, 1800), hide=["tula"], actors=[MF(1500, 300), O(SAND_X, SAND_Y)], props=[BUBB(SAND_X - 180, 820)],
      fx=[("face", 0.02, "ollie", "happy"), ("fromto", 0.1, "#{p}ollie_w", {"x": SAND_X + 520, "y": SAND_Y - 260}, {"x": SAND_X, "y": SAND_Y, "duration": 2.0, "ease": "sine.inOut"}, "Ollie swims to the sand"),
          *SKIN("w:sandy", 2), RISE("w:sand.", 2), ("fly", "w:soft", "milo", 1300, 290, 1.6)],
      words=[("w:sandy", "SANDY!", .5, .3, .8, "sun"), ("w:sand!:2", "LIKE THE SAND!", .5, .44, .56, "pill")]),
    S("sandy_sea", WIDE, "Tula swims over the sand. Sand, sand, sand. She cannot see him!", beat="obstacle2", tag="Tula swims over the sand",
      cam2=(1000, 560, 1800), actors=SAND_PASS, fx=[*START(2), ("face", 0.02, "tula", "happy"), FLAP(0.2, 13), SWIM(0.3, 1450, 6.0), ("fly", "w:cannot", "milo", 1700, 290, 1.4)],
      words=[("w:Sand,:1", "SAND?", .38, .32, .6, "pill"), ("w:Sand,:3", "SAND?", .62, .32, .6, "pill"), ("w:cannot", "WHERE IS HE?", .5, .46, .56, "sun")]),
    S("sandy_sea", TCL("sandy_sea", 860, stage=[T(700, 640)]), "Where are you, Ollie? I only see sand!", who="tula", beat="obstacle2", tag="Tula: I only see sand",
      actors=[T(700, 640), MF(1500, 290), O(SAND_X, SAND_Y)], hide=["milo", "ollie"], fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), BOB(0.2, "tula", 5), ("lookat", "w:only", "tula", 10)],
      words=[("w:Ollie?", "WHERE ARE YOU?", .76, .2, .5, "sun"), ("w:sand!", "ONLY SAND!", .76, .34, .6, "pill")]),
    S("sandy_sea", (1100, 760, 1100), "What colour is Ollie now? Orange, or sandy yellow?", q=True, beat="obstacle2", tag="question: orange or sandy", pause=3.2,
      cam2=(1100, 760, 1400), hide=["tula", "milo"], actors=[MF(1500, 290), O(SAND_X, SAND_Y)], props=[CIRCLE(SAND_X, SAND_Y - 110, .85)],
      fx=[*START(2), ("signs", "w:Orange,", ["ORANGE", "SANDY"], 1, "wait:1.8"), BLINK("wait:0.6", 1), *RING("wait:1.8")]),
    # ------------------------------------------------------------ FACT: an octopus changes colour to match what is around it
    S("paper_blue", (960, 520, 1560), "An octopus can change its colour, to match what is around it. Grey by a rock, sandy on the sand, purple by the coral!", beat="fact", tag="fact: colour to match",
      cam2=(960, 530, 1480), props=[prop("cb", A.colourboard, 960, 520, 1.0)],
      fx=[("to", "w:colour,", "#{p}cb", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the board pulses"),
          ("to", "w:rock,", "#{p}cbm1", {"y": -20, "duration": .25, "yoyo": True, "repeat": 3}, "the grey octopus hops"),
          ("to", "w:sand,", "#{p}cbm2", {"y": -20, "duration": .25, "yoyo": True, "repeat": 3}, "the sandy octopus hops"),
          ("to", "w:coral!", "#{p}cbm3", {"y": -20, "duration": .25, "yoyo": True, "repeat": 3}, "the purple octopus hops")],
      words=[("w:colour,", "CHANGE COLOUR!", .5, .1, .6, "sun"), ("w:match", "MATCH!", .5, .22, .66, "pill")]),
    S("paper_blue", (960, 600, 1300), "Can an octopus change its colour? Yes, or no?", q=True, beat="fact", tag="question: change colour yes or no", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("cb", A.colourboard, 960, 620, .85)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), ("to", "wait:0.6", "#{p}cbm1,#{p}cbm2,#{p}cbm3", {"y": -16, "duration": .3, "yoyo": True, "repeat": 5, "stagger": .3}, "the octopuses hop")]),
    # ------------------------------------------------------------ OBSTACLE 3: purple in the rainbow reef
    S("rainbowreef", WIDE, "Then Ollie hides in the rainbow reef. He turns purple, like the coral!", trans="cut", beat="obstacle3", tag="Ollie turns purple in the reef",
      cam2=(900, 600, 1600), hide=["tula", "milo"], props=[BUBB(CORAL_X + 170, 760)],
      fx=[("face", 0.02, "ollie", "happy"), ("fromto", 0.1, "#{p}ollie_w", {"x": CORAL_X - 600, "y": REEF_Y - 250}, {"x": CORAL_X, "y": REEF_Y, "duration": 2.0, "ease": "sine.inOut"}, "Ollie swims into the reef"),
          *SKIN("w:purple,", 3), RISE("w:coral!", 2)],
      words=[("w:purple,", "PURPLE!", .52, .3, .8, "sun"), ("w:coral!", "LIKE THE CORAL!", .52, .44, .56, "pill")]),
    S("rainbowreef", WIDE, "Tula looks at the red coral, the yellow coral, and the purple coral. She swims right past him again!", beat="obstacle3", tag="Tula swims past the coral",
      cam2=(900, 600, 1700), hide=["milo"], actors=REEF_PASS, fx=[*START(3), ("face", 0.02, "tula", "happy"), FLAP(0.2, 15), SWIM(0.3, 1150, 7.5), ("lookat", "w:red", "tula", 10), ("lookat", "w:purple", "tula", 4)],
      words=[("w:red", "RED?", .34, .28, .56, "pill"), ("w:yellow", "YELLOW?", .54, .28, .5, "pill"), ("w:again!", "PAST HIM AGAIN!", .44, .4, .56, "sun")]),
    S("rainbowreef", (CORAL_X - 140, 650, 1300), "Can you look closely, like Tula? Hands over your eyes, and peek!", q=True, beat="obstacle3", tag="copy me: peek", pause=3.0,
      cam2=(CORAL_X - 140, 650, 1600), hide=["milo"], actors=[T(560, 560, .45), O(CORAL_X, REEF_Y)],
      fx=[*START(3), ("face", 0.02, "tula", "happy"), FLAP(0.2, 9), BOB(0.2, "tula", 7), ("lookat", "w:peek!", "tula", 8)],
      words=[("w:closely,", "LOOK CLOSELY!", .72, .2, .5, "sun"), ("w:peek!", "PEEK!", .72, .34, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (gentle: nobody cries, Milo stays)
    S("rainbowreef", TCL("rainbowreef", 820, stage=[T(560, 560, .45)]), "Oh. Ollie hides too well. Maybe I can't find him.", who="tula", beat="low", tag="Tula: maybe I can't",
      actors=[MR(*RT), T(560, 560, .45), O(CORAL_X, REEF_Y)], hide=["milo", "ollie"], fx=[("face", 0.02, "tula", "sad"), FLAP(0.2, 3, .7), ("lookat", "w:Maybe", "tula", 10)],
      words=[("w:well.", "TOO WELL!", .74, .2, .66, "pill"), ("w:find", "MAYBE NOT...", .74, .34, .6, "pill")]),
    S("rainbowreef", MRC, "It's okay, Tula. I'm right here. Let's look, and think, together.", beat="low", tag="Milo: let's think together",
      actors=REEF, hide=["tula", "ollie"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:right", "milo"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .3 + .06, .3, .56, "sun"), ("w:think,", "LET'S THINK!", .36, .44, .56, "pill")]),
    S("rainbowreef", (760, 600, 1300), "How does Tula feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(760, 600, 1600), hide=["milo"], actors=[T(560, 560, .45), O(CORAL_X, REEF_Y)],
      fx=[*START(3), ("face", 0.02, "tula", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), FLAP("wait:0.6", 5, .6)]),
    # ------------------------------------------------------------ SOLUTION: Tula's own idea: look for his eyes
    S("rainbowreef", (CORAL_X, 780, 900), "But look! Something blinks in the purple coral. Blink, blink!", beat="solution", tag="something blinks",
      cam2=(CORAL_X, 790, 800), hide=["milo", "tula"], actors=REEF, fx=[*START(3), BLINK("w:blinks", 1), BLINK("w:Blink,", 1), BLINK("w:blink!", 1)],
      words=[("w:blinks", "BLINK!", .78, .2, .7, "sun"), ("w:blink!", "BLINK!", .78, .34, .7, "pill")]),
    S("rainbowreef", TCL("rainbowreef", 860, stage=[T(560, 560, .45)]), "I know! Ollie can change his colour, but he can't hide his eyes. I will look for his eyes!", who="tula", beat="solution", tag="Tula's idea: look for his eyes",
      actors=[MR(*RT), T(560, 560, .45), O(CORAL_X, REEF_Y)], hide=["milo", "ollie"], props=[BULB(700, 330)],
      fx=[("face", 0.02, "tula", "wow"), SHOW("w:know!", "#{p}bulb_w", "an idea bulb"), ("face", "w:colour,", "tula", "happy"), ("nod", "w:eyes!:2", "tula"), FLAP(0.2, 9)],
      words=[("w:eyes.", "HIS EYES!", .78, .2, .66, "sun"), ("w:look", "LOOK FOR THE EYES!", .78, .34, .44, "pill")]),
    S("rainbowreef", (CORAL_X - 100, 690, 1400), "Can you find Ollie's eyes? Point to them!", q=True, beat="solution", tag="copy me: point to the eyes", pause=3.0,
      cam2=(CORAL_X - 100, 690, 1750), hide=["milo", "tula"], actors=REEF, props=[CIRCLE(CORAL_X, REEF_Y - 276 * .4, .5)],
      fx=[*START(3), BLINK("w:eyes?", 1), *RING("wait:1.6"), BLINK("wait:1.0", 1)],
      words=[("w:Point", "POINT!", .76, .2, .7, "sun"), ("wait:0.4", "THE EYES!", .76, .34, .62, "pill")]),
    S("rainbowreef", (CORAL_X - 160, 660, 1300), "Tula swims to the purple coral. Found you, Ollie!", beat="solution", tag="found you in the coral",
      cam2=(CORAL_X - 100, 670, 1150), hide=["milo"], actors=[T(380, 620, .45), O(CORAL_X, REEF_Y)],
      fx=[*START(3), ("face", 0.02, "tula", "happy"), FLAP(0.2, 7), SWIM(0.2, 250, 2.4), *SKIN("w:Found", 0), ("face", "w:Found", "ollie", "happy"), ("hop", "w:Ollie!", "ollie"), *ARMS("w:Ollie!", 2)],
      words=[("w:Found", "FOUND YOU!", .72, .16, .7, "sun"), ("w:Ollie!", "HEE HEE!", .72, .3, .62, "pill")]),
    S("rocks", WIDE, "They play again. Ollie turns grey by the rocks, but Tula looks for his eyes. Found you!", trans="cut", beat="solution", tag="found you by the rocks",
      cam2=(1100, 600, 1500), actors=[T(380, 600), O(ROCK_X, ROCKS_Y)],
      fx=[*START(1), ("face", 0.02, "tula", "happy"), FLAP(0.2, 11), SWIM("w:looks", 520, 3.0), BLINK("w:eyes.", 1), *SKIN("w:Found", 0), ("hop", "w:you!", "ollie")],
      words=[("w:eyes.", "THE EYES!", .74, .24, .62, "sun"), ("w:Found", "FOUND YOU!", .74, .38, .58, "pill")]),
    S("sandy_sea", WIDE, "Ollie turns sandy on the sand, but there are his eyes! Found you again!", trans="cut", beat="solution", tag="found you on the sand",
      cam2=(1100, 620, 1500), hide=["milo"], actors=[T(380, 690), MF(1500, 290), O(SAND_X, SAND_Y)],
      fx=[*START(2), ("face", 0.02, "tula", "happy"), FLAP(0.2, 11), SWIM("w:sandy", 460, 3.0), BLINK("w:eyes!", 1), *SKIN("w:Found", 0), ("hop", "w:again!", "ollie")],
      words=[("w:eyes!", "THE EYES!", .46, .3, .66, "sun"), ("w:Found", "FOUND YOU AGAIN!", .46, .42, .5, "pill")]),
    S("sandy_sea", TCL("sandy_sea", 900, stage=[T(840, 640)]), "I found you every time! I looked for your eyes!", who="tula", beat="solution", tag="Tula: every time",
      actors=[T(840, 640), MF(1500, 290), O(SAND_X, SAND_Y)], hide=["milo", "ollie"], fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9), ("hop", "w:found", "tula"), ("nod", "w:eyes!", "tula")],
      words=[("w:time!", "EVERY TIME!", .24 + .1, .2, .62, "sun"), ("w:eyes!", "YOUR EYES!", .34, .34, .62, "pill")]),
    S("sandy_sea", (1000, 680, 1300), "What helps Tula find Ollie? His eyes, or his hat?", q=True, beat="solution", tag="question: eyes or hat", pause=3.2,
      cam2=(1000, 680, 1600), hide=["milo"], actors=[T(760, 700), MF(1500, 290), O(SAND_X, SAND_Y)],
      fx=[*START(0), ("face", 0.02, "ollie", "happy"), ("signs", "w:eyes,", ["EYES", "HAT"], 0, "wait:1.8"), BLINK("wait:0.6", 2), FLAP("wait:1.0", 5)]),
    # ------------------------------------------------------------ FACT: suckers
    S("paper_pink", (960, 520, 1560), "And look at Ollie's arms. They are lined with suckers, little round cups, all along each arm!", beat="fact", tag="fact: suckers",
      cam2=(960, 530, 1480), props=[prop("sb", A.suckerboard, 960, 520, 1.0)],
      fx=[("fromto", "w:suckers,", "#{p}sb-ring", {"x": -260}, {"x": 220, "duration": 3.6, "ease": "sine.inOut"}, "the ring slides along the suckers"),
          ("to", "w:arms.", "#{p}sb", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the board pulses")],
      words=[("w:suckers,", "SUCKERS!", .5, .12, .7, "sun"), ("w:cups,", "ROUND CUPS", .5, .24, .56, "pill")]),
    S("paper_pink", (960, 600, 1300), "What is on an octopus's arms? Suckers, or feathers?", q=True, beat="fact", tag="question: suckers or feathers", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.suckerboard, 960, 620, .85)],
      fx=[("signs", "w:Suckers,", ["SUCKERS", "FEATHERS"], 0, "wait:1.8"), ("fromto", "wait:0.4", "#{p}sb-ring", {"x": -260}, {"x": 220, "duration": 3.0, "ease": "sine.inOut"}, "the ring slides")]),
    S("shore", (1120, 760, 1100), "Can you wiggle, like Ollie's eight arms? Wiggle your fingers! Wiggle, wiggle!", q=True, beat="solution", tag="copy me: wiggle", pause=3.0,
      cam2=(1120, 760, 1400), hide=["milo", "tula"], fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:Wiggle", 8, 11, .3)],
      words=[("w:Wiggle", "WIGGLE!", .78, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .78, .34, .62, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening at the reef, the colour game, the rhyme and the tune
    S("rainbowreef_eve", WIDE, "In the evening, Tula and Ollie play the colour game together. Grey, sandy, purple, and orange!", trans="cut", beat="ending", tag="evening colour game",
      cam2=(900, 600, 1700), actors=EVE, hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), *SKIN("w:Grey,", 1, .5), *SKIN("w:sandy,", 2, .5), *SKIN("w:purple,", 3, .5), *SKIN("w:orange!", 0, .5),
                                              FLAP(0.2, 13), ("hop", "w:orange!", "ollie"), ("hop", "w:game", "tula")],
      words=[("w:game", "THE COLOUR GAME!", .5, .24, .56, "sun")]),
    S("rainbowreef_eve", OCL("rainbowreef_eve", 900, stage=EVE), "Ollie says thank you, with a big wave of all eight arms!", beat="ending", tag="Ollie says thank you",
      actors=EVE, hide=["milo", "tula"], fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:wave", 4, 12, .35), ("hop", "w:thank", "ollie")],
      words=[("w:thank", "THANK YOU, TULA!", .74, .2, .48, "sun"), ("w:eight", "EIGHT ARMS!", .74, .34, .56, "pill")]),
    S("rainbowreef_eve", TCL("rainbowreef_eve", 900, stage=EVE), RHYME, who="tula", beat="ending", tag="the colour rhyme",
      actors=EVE, hide=["milo", "ollie"], fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 15), ("nod", "w:Grey", "tula"), ("nod", "w:Purple", "tula"), ("hop", "w:eyes,", "tula"), ("hop", "w:play!", "tula")],
      words=[("w:Grey", "GREY! SANDY!", .78, .14, .46, "pill"), ("w:Purple", "PURPLE!", .78, .25, .5, "pill"), ("w:eyes,", "LOOK FOR THE EYES!", .78, .36, .4, "sun")]),
    S("rainbowreef_eve", (900, 600, 1600), who="", sing=SING_PLAY, beat="song", tag="song: the colour tune", cam2=(900, 610, 1300),
      actors=EVE, fx=[("face", 0.02, "ollie", "happy"), *SKIN(TB(0), 1, .4, "Ollie turns grey on the beat"), *SKIN(TB(4), 2, .4, ""), *SKIN(TB(8), 3, .4, ""), *SKIN(TB(12), 0, .4, ""),
                      ("hop", TB(2), "ollie"), ("hop", TB(6), "milo"), FLAP(TB(1), 13), SWIM(TB(4), 260, 4.0), ("hop", TB(10), "ollie"), ("hop", TB(14), "milo"),
                      ("word", TB(0), "GREY!", {"x": 560, "y": 330, "size": 70, "cls": "pill", "hold": 2.2}), ("word", TB(4), "SANDY!", {"x": 900, "y": 330, "size": 70, "cls": "pill", "hold": 2.2}),
                      ("word", TB(8), "PURPLE!", {"x": 1240, "y": 330, "size": 70, "cls": "pill", "hold": 2.2})],
      words=[(TB(12), "ORANGE!", .5, .22, .66, "sun")]),
    S("rainbowreef_eve", MRC, "Tula, you looked, you thought, and you found your own way. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE, hide=["tula", "ollie"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:looked,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .36, .3, .66, "sun")]),
    S("rainbowreef_eve", (900, 640, 1400), "Do you remember? How many arms does an octopus have? Six, or eight?", q=True, beat="ending", tag="question: six or eight", pause=3.2,
      cam2=(900, 650, 1700), actors=EVE, hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), ("signs", "w:Six,", ["6", "8"], 1, "wait:1.8"), *ARMS("wait:0.6", 3, 8)]),
    S("rocks", (1150, 680, 1300), "And what colour did Ollie turn, by the rocks? Grey, or pink?", q=True, beat="ending", tag="question: grey or pink", pause=3.2,
      cam2=(1150, 690, 1600), hide=["tula"], actors=[O(ROCK_X, ROCKS_Y)], fx=[*START(1), ("signs", "w:Grey,", ["GREY", "PINK"], 0, "wait:1.8"), BLINK("wait:0.6", 2)]),
    S("rainbowreef_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(960, 540, 1760),
      actors=EVE, hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), *SKIN("w:Grey", 1, .5), *SKIN("w:sandy", 2, .5), *SKIN("w:Purple", 3, .5), *SKIN("w:eyes,", 0, .5),
                      ("hop", "w:grand?", "tula"), FLAP(0.2, 15), ("hop", "w:play!", "ollie")],
      words=[("w:Grey", "GREY! SANDY!", .5, .14, .5, "pill"), ("w:Purple", "PURPLE!", .5, .23, .5, "pill"), ("w:eyes,", "LOOK FOR THE EYES!", .5, .32, .46, "sun")]),
    S("rainbowreef_eve", (900, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(900, 650, 1800),
      actors=EVE, hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), ("hop", 0.6, "ollie"), FLAP(0.4, 5), ("hop", 2.0, "ollie"), *ARMS(1.0, 2)],
      words=[(TB(3), "FOUND YOU!", .5, .14, .7, "sun")]),
    S("rainbowreef_eve", (900, 640, 1600), "What a colourful day under the sea! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(900, 650, 1500), actors=EVE, hide=["milo"], fx=[("face", 0.02, "ollie", "happy"), ("hop", "w:colourful", "tula"), WAVE("w:See", 4), FLAP("w:See", 7), ("hop", "w:friends!", "ollie")],
      words=[("w:colourful", "COLOURFUL DAY!", .5, .14, .56, "sun"), ("w:See", "SEE YOU SOON!", .5, .27, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", C("zoo_eve", "milo", "body", 760, 0, -40), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[("milo", "milo", 1180, 440, .62, False, True)],
      cam2=C("zoo_eve", "milo", "body", 1150, 0, -40),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1160, 450, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]
_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut too: no iris disc at 14 s (render 1 frames)
SHOTS[0]["score"] = "score_za_ep35:score"; SHOTS[0]["score_shots"] = 2      # the colour tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: Ollie half sandy, half orange on the sand, his eyes wide; 2 words, none of the title's words, no watermark
_HALF = ("(function(){var ns='http://www.w3.org/2000/svg';var r=document.querySelector('#P');var svg=r.ownerSVGElement;var d=document.createElementNS(ns,'defs');"
         "var c=document.createElementNS(ns,'clipPath');c.setAttribute('id','halfL');c.setAttribute('clipPathUnits','userSpaceOnUse');var q=document.createElementNS(ns,'rect');"
         "q.setAttribute('x','-2000');q.setAttribute('y','-2000');q.setAttribute('width','2000');q.setAttribute('height','4000');c.appendChild(q);d.appendChild(c);svg.appendChild(d);"
         "r.querySelectorAll('.sk2').forEach(function(e){e.setAttribute('opacity','1');e.setAttribute('clip-path','url(#halfL)');});})();")
THUMBS = {
    "za_ep35": {"place": "sandy_sea", "cam": (SAND_X, 760, 1000),
                "actors": [("octopus", SAND_X, SAND_Y, .95, False, _HALF + "gsap.set('#P-browL',{y:-12});gsap.set('#P-browR',{y:-12});")],
                "props": [],
                "words": [("SPOT ME?", 1580, 190, 130, "sun", -6)]},
}
