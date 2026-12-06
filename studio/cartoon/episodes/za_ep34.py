"""za_ep34 - Milo's Zoo Adventures: "Can Poppy Swim in the Icy Sea?" (cartoon adventure, the 3D music-and-sync process: "beat"). Arctic week:
Poppy the polar bear cub.
Poppy's friends, two seals, are swimming between the ice floes, and Poppy wants to swim to the big ice floe too. Obstacle 1: she dips one paw in
the water: it feels so cold (then the fact: thick fur and a warm layer of fat keep a polar bear warm; "I have thick fur too!"). Obstacle 2: she
stretches out her paw from the edge to reach the floe: it is too far. Obstacle 3: she slips into the water right beside Mama, but her paws only
splash and splash and she stays in the same place. Low moment: back on the ice, a little sad ("maybe I can't swim like my friends"; never
crying; Milo stays with her). Then Poppy watches Mama swim: Mama does not splash, she reaches with her big front paws and pushes the water back,
and her back paws steer. Poppy's own idea: "I can do that too!" She tries again: reach and push, paddle, steer, and she swims to the big floe all
by herself, Mama swimming beside her. Evening on the ice, a hug, Poppy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost,
crying or trapped: Mama is beside Poppy in the water the whole time, the sea is calm, Poppy is never cold or in danger; the children's copy-me
moves are on the spot (point, stretch your arms, paddle your arms).

FACTS, read at the source on Dec 5 2026, about 8:05 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NGK] National Geographic Kids, "Polar Bear photos, facts, and map" (kids.nationalgeographic.com/animals/mammals/polar-bear/, loaded fully):
   "They are very strong swimmers, and their large front paws, which they use to paddle, are slightly webbed."
   "Polar bears use their large front paws to paddle through icy water,"
 [NG]  National Geographic, "Polar Bear" (nationalgeographic.com/animals/mammals/facts/polar-bear, loaded fully):
   "They are very strong swimmers, and their large front paws, which they use to paddle, are slightly webbed."
   "Polar bears live in one of the planet's coldest environments and ... depend on a thick coat of insulated fur, which covers a warming layer of fat."
 [AMNH] American Museum of Natural History, OLogy card 288 "polar bear" (amnh.org/explore/ology/ology-cards/288-polar-bear; the reader's stored copy):
   "They are powerful swimmers, using their large front paws as paddles and their back paws to steer."   "Their fur is waterproof."
   "Adaptations for the cold: Two layers of fur and thick layer of blubber"
 Not readable today (nothing taken from them): SeaWorld "All About Polar Bears - Adaptations" and San Diego Zoo Wildlife Alliance "Polar Bear"
 (the page reader's permission request was not answered in time).
 Said as facts in the film (three fact boards, questions, recap): polar bears are very strong swimmers [NGK, NG, AMNH]; they paddle with their big
 front paws [NGK, NG, AMNH], through the icy water [NGK]; they steer with their back paws [AMNH]; a polar bear has thick fur and a warm layer of
 fat that keep it warm in the cold Arctic [NG, AMNH].
 NOT said as facts: that cubs learn to swim from their mother (no page read today says it: Poppy watching Mama is the story), "like a rudder"
 (SeaWorld, not readable today), webbed paws (not drawn), swimming distances, hunting. The seals are Poppy's friends in the story only.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # arctic_eve, kit.PT["bear"]
import art_za_ep11 as A11         # warm_layers
import art_za_ep13 as A13B        # think_bulb
import art_zc_ep13 as A13         # water_front, splash
import art_zc_ep18                # the seal rig
import art_zc_ep27 as A27         # bear_swim, arctic_sea, sea_glass, swirl, turn_arrow, floe
import art_za_ep34 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

kit.PT["bear_swim"] = {"head": (240, -300), "eye": (246, -330), "body": (-10, -212), "top": (214, -440), "paw": (266, -60), "back": (-260, -150), "feet": (0, 0), "all": (40, -230)}
kit.BOX["bear_swim"] = (-350, 380, -450)

EP = {"id": "za_ep34", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Can Poppy Swim in the Icy Sea?", "thumb_text": "SPLASH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Poppy swim in the icy sea? Her seal friends are swimming to the big ice floe, and Poppy the polar bear cub wants to swim "
                      "there too. But the water feels so cold, the floe is too far to reach, and when she tries, her paws just splash and splash... "
                      "Then Poppy watches Mama swim and has her very own idea. A gentle Arctic adventure for ages 2-6 about watching, thinking and "
                      "trying again, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that polar bears are very strong swimmers that paddle with their big front paws and steer with their back paws, and "
                      "that thick fur and a warm layer of fat keep a polar bear warm in the cold Arctic.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (polar bear); National Geographic (polar bear); American Museum of "
                      "Natural History (OLogy: polar bear)."),
      "tags": ["polar bear", "polar bear cub", "polar bear swimming", "polar bears for kids", "arctic animals for kids", "can polar bears swim",
               "seals", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

IS = A.ICE_SEA                  # water line beside the ice shelf of "iceedge" (905)
SY = A27.SEA_Y                  # water line of "arctic_sea" (600)
GND = 858                       # top of the ice shelf where Poppy stands
PB = lambda x, y=GND, s=.6, f=False: ("poppy", "bear", x, y, s, f)                  # Poppy standing (f=True: she faces left)
PS = lambda x, y, s=.6: ("poppy", "bear_swim", x, y, s, False)                     # Poppy swimming (anchor = water line + 215 * s)
MS = lambda x, y, s=1.0: ("mama", "bear_swim", x, y, s, False)                     # Mama swimming
MB = lambda x, y, s=1.0, f=False: ("mama", "bear", x, y, s, f)                      # Mama standing
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)                     # Milo flying
SE = lambda who, x, y, s=.45, f=False: (who, "seal", x, y, s, f)                    # a seal friend
FLOE_X = 1640                   # the big floe of "iceedge"
STAGES = {
    "iceedge": [PB(760), MI(420, 520), SE("seal1", 1330, IS + 40), SE("seal2", FLOE_X - 30, IS - 44, .42, True)],
    "arctic": [PB(600, 930, .6), MB(1300, 930, 1.0, True), MI(420, 520)],
    "arctic_sea": [PS(640, SY + 129), MS(1060, SY + 215), MI(420, 300), SE("seal1", 1500, SY + 40)],
    "paper": [PB(500, 900, .9)],
    "paper_blue": [MS(820, 860, 1.15)],
    "paper_pink": [MS(820, 860, 1.15)],
    "iceedge_eve": [PB(320, GND, .6), MB(900, GND, .9, True), MI(1400, 600), SE("seal1", FLOE_X - 30, IS - 44, .42, True)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=820, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

WATER = lambda: prop("wf", A13.water_front, 2580, IS, 1.0)                    # the sea in front of swimmers by the ice shelf (starts at the shelf's edge)
FLOE = lambda x=FLOE_X, y=IS, s=.7: prop("fl", A.floe_big, x, y, s)
GLASS = lambda: prop("gl", A27.sea_glass, 960, SY, 1.0)
BIGFLOE = lambda x=1720, s=.8: prop("bf", A.floe_big, x, SY, s)
SPLASH = lambda x, y, s=.8, hidden=True: prop("sp", A13.splash, x, y, s, hidden)
SWIRL = lambda x, y, s=.8: prop("sw", A27.swirl, x, y, s, True)
COLD = lambda x, y: prop("cd", A.coldpuff, x, y, .8, True)
BULB = lambda x, y: prop("bulb", A13B.think_bulb, x, y, .4, True)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)


def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel): return ("to", at, sel, {"opacity": 0, "duration": .3}, "")
def PADDLE(at, n=3, who="poppy"):          # a dog-paddle stroke: the near front paw sweeps back, the far one follows half a stroke later (zc_ep27)
    return [("to", at, f"#{{p}}{who}-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who}'s front paw paddles"),
            ("to", at, f"#{{p}}{who}-fl2", {"rotation": 50, "svgOrigin": "96 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut", "delay": .34}, "")]
def FLAIL(at, n=6, who="poppy"):           # paws slapping up and down at the top of the water: lots of splash, no push
    return [("to", at, f"#{{p}}{who}-fl", {"rotation": -40, "svgOrigin": "140 -170", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the paws slap up and down"),
            ("to", at, f"#{{p}}{who}-fl2", {"rotation": -34, "svgOrigin": "96 -170", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut", "delay": .16}, "")]
def STEER(at, n=2, who="poppy"):
    return [("to", at, f"#{{p}}{who}-bl", {"rotation": -16, "svgOrigin": "-106 -170", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who}'s back paws steer"),
            ("to", at, f"#{{p}}{who}-bl2", {"rotation": -16, "svgOrigin": "-150 -170", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def BOB(at, n=2, who="poppy"): return ("to", at, f"#{{p}}{who}", {"y": "-=16", "duration": .42, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} bobs in the water")
def GLIDE(at, dx=120, d=2.0, who="poppy"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} swims forward")
def SPLASHES(at, n=4): return ("fromto", at, "#{p}sp_w", {"opacity": 0, "scale": .7, "transformOrigin": "50% 100%"}, {"opacity": 1, "scale": 1.1, "duration": .25, "yoyo": True, "repeat": 2 * n - 1}, "splash, splash")
def SEAL_SWIM(at, who="seal1", dx=-140, d=4.0): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, "a seal friend swims")
def SEAL_BOB(at, who="seal1", n=3): return ("to", at, f"#{{p}}{who}", {"y": "-=14", "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")
PAW_O = "140 -150"
def PAW_OUT(at, rot=-70, hold=3.0): return ("to", at, "#{p}poppy-fl", {"rotation": rot, "svgOrigin": PAW_O, "duration": .5, "yoyo": True, "repeat": 1, "repeatDelay": hold, "ease": "sine.inOut"}, "Poppy holds out her paw")
def PAW_DIP(at): return ("to", at, "#{p}poppy-fl", {"rotation": -30, "svgOrigin": PAW_O, "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": .6, "ease": "sine.inOut"}, "Poppy dips her paw")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # reach and push, paddle and glide (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # back paws steer, from side to side (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Reach and push, and paddle and glide. Back paws steer, from side to side. Big front paws, and off I go. Paddle, paddle, to the floe!"

# who is where in the shots of each place
EDGE_HOOK = [PB(760), SE("seal1", 1330, IS + 40), SE("seal2", FLOE_X - 30, IS - 44, .42, True)]
EDGE_MAMA = [MS(1380, IS + 215, 1.0), PB(760), MI(560, 700)]
SEA_SPLASH = [PS(560, SY + 129), MS(1240, SY + 215)]
SEA_MAMA = [PS(330, SY + 129), MS(980, SY + 215), SE("seal1", 1560, SY + 40)]
SEA_GO = [MS(420, SY + 215), PS(1140, SY + 129)]
ON_FLOE = [PB(1690, SY - 40, .6, True), MS(900, SY + 215), SE("seal1", 1880, SY - 36, .4, True), MI(1160, 300)]
EVE = [PB(320, GND, .6), MB(900, GND, .9, True), MI(1400, 600), SE("seal1", FLOE_X - 30, IS - 44, .42, True)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: Poppy at the edge of the ice, her friends swimming
    S("iceedge", (1220, 700, 1500), "Can Poppy swim in the icy sea? Look! Her seal friends are swimming. Splash, splash!", beat="hook", tag="hook: friends swimming",
      cam2=(1240, 700, 1400), hide=["milo"], actors=EDGE_HOOK, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK(0.3, 6), SEAL_SWIM(0.2, "seal1", 160, 4.4), SEAL_BOB(0.2, "seal1", 4), SEAL_BOB("w:Splash,:1", "seal2", 2), LOOK("w:friends", 10)],
      words=[("w:swim", "SWIM?", .44, .16, .9, "sun"), ("w:Splash,:1", "SPLASH!", .78, .2, .8, "pill")]),
    S("iceedge", (1100, 680, 1600), "Where is Poppy? In the water, or on the ice?", q=True, beat="hook", tag="question: water or ice", pause=3.2,
      cam2=(1100, 690, 1950), hide=["milo"], actors=EDGE_HOOK, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:water,", ["WATER", "ICE"], 1, "wait:1.8"), SEAL_BOB(0.3, "seal1", 5), LOOK("wait:0.8", 12)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to swim to the big ice floe
    S("arctic", WIDE, "Hello, I'm Milo! This is Poppy, the polar bear cub, and here is her Mama.", trans="iris", beat="goal", tag="Poppy and Mama",
      cam2=(960, 560, 1800), fx=[("hop", "w:Milo!", "milo"), ("nod", "w:Poppy,", "poppy"), ("nod", "w:Mama.", "mama"), ("fly", "w:cub,", "milo", 560, 480, 1.4)],
      words=[("w:Poppy,", "POPPY", .3, .5, .6, "pill"), ("w:Mama.", "MAMA", .72, .2, .6, "pill")]),
    S("iceedge", PC("iceedge", 820, stage=EDGE_HOOK), "My friends are swimming to the big ice floe. I want to swim there too!", who="poppy", beat="goal", tag="Poppy: I want to swim there",
      actors=EDGE_HOOK, hide=["seal1", "seal2"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), LOOK("w:floe.", 10), ("hop", "w:want", "poppy"), LOOK("w:too!", 0)],
      words=[("w:floe.", "THE ICE FLOE!", .28, .2, .6, "sun"), ("w:want", "I WANT TO SWIM!", .28, .36, .5, "pill")]),
    S("iceedge", (1300, 700, 1300), "There is the big ice floe, across the water. Can you point to it?", q=True, beat="goal", tag="copy me: point to the floe", pause=3.0,
      cam2=(1300, 700, 1600), hide=["milo", "seal1"], actors=[PB(760), SE("seal2", FLOE_X - 30, IS - 44, .42, True)], props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("to", "w:floe,", "#{p}fl", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the floe pulses"), LOOK("w:point", 8), SEAL_BOB("wait:0.6", "seal2", 2)],
      words=[("w:floe,", "BIG ICE FLOE", .7, .2, .56, "sun"), ("wait:0.4", "POINT!", .7, .34, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: the water feels so cold
    S("iceedge", (1000, 700, 1300), "Poppy dips one paw into the water. Ooh! It feels so cold!", beat="obstacle1", tag="the paw dip: so cold",
      cam2=(1000, 700, 1200), hide=["milo", "seal1", "seal2"], props=[WATER(), COLD(1180, 820)],
      fx=[("face", 0.02, "poppy", "happy"), PAW_DIP("w:dips"), SHOW("w:Ooh!", "#{p}cd_w", "brr lines"), ("face", "w:Ooh!", "poppy", "wow"),
          ("to", "w:cold!", "#{p}cd-c0,#{p}cd-c1,#{p}cd-c2", {"x": 12, "duration": .08, "yoyo": True, "repeat": 9}, "the brr lines shiver")],
      words=[("w:Ooh!", "OOH!", .78, .2, .8, "sun"), ("w:cold!", "SO COLD!", .78, .34, .66, "pill")]),
    S("iceedge", PC("iceedge", 800), "Brr! This water is too cold for me!", who="poppy", beat="obstacle1", tag="Poppy: too cold",
      hide=["milo", "seal1", "seal2"], props=[WATER()], fx=[("face", 0.02, "poppy", "wow"), ("to", "w:Brr!", "#{p}poppy", {"x": 6, "duration": .06, "yoyo": True, "repeat": 11}, "Poppy shivers"), LOOK("w:cold", -6)],
      words=[("w:Brr!", "BRRR!", .26, .2, .8, "sun"), ("w:cold", "TOO COLD!", .26, .36, .66, "pill")]),
    S("iceedge", (900, 700, 1100), "Is the icy water warm, or cold?", q=True, beat="obstacle1", tag="question: warm or cold", pause=3.2,
      cam2=(900, 700, 1400), hide=["milo", "seal1", "seal2"], props=[WATER(), COLD(1180, 820)],
      fx=[("face", 0.02, "poppy", "wow"), SHOW(0.1, "#{p}cd_w", ""), ("signs", "w:warm,", ["WARM", "COLD"], 1, "wait:1.8"),
          ("to", "wait:0.4", "#{p}cd-c0,#{p}cd-c1,#{p}cd-c2", {"x": 12, "duration": .08, "yoyo": True, "repeat": 15}, "")]),
    S("paper", (960, 520, 1560), "But look! A polar bear has thick fur, and a warm layer of fat. They keep it warm, in the cold Arctic.", beat="fact", tag="fact: thick fur and fat",
      cam2=(960, 530, 1480), props=[prop("wl", A11.warm_layers, 1260, 520, .9)],
      fx=[("nod", "w:look!", "poppy"), ("to", "w:fur,", "#{p}wl", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the coat slice pulses"),
          ("to", "w:fat.", "#{p}wl-fat", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the fat layer pulses")],
      words=[("w:fur,", "THICK FUR", .7, .14, .56, "sun"), ("w:fat.", "WARM FAT", .7, .8, .56, "pill"), ("w:warm,", "WARM!", .3, .14, .7, "sun")]),
    S("paper", (960, 600, 1300), "What keeps a polar bear warm? Thick fur, or a little hat?", q=True, beat="fact", tag="question: fur or hat", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("wl", A11.warm_layers, 1260, 640, .7)], fx=[("signs", "w:fur,", ["FUR", "HAT"], 0, "wait:1.8"), ("hop", "wait:0.8", "poppy")]),
    S("iceedge", PC("iceedge", 840), "Oh! I have thick fur too. I feel nice and warm!", who="poppy", beat="obstacle1", tag="Poppy: I have thick fur",
      hide=["milo", "seal1", "seal2"], props=[WATER()], fx=[("face", 0.02, "poppy", "wow"), ("face", "w:fur", "poppy", "happy"), ("hop", "w:warm!", "poppy")],
      words=[("w:fur", "THICK FUR!", .26, .2, .7, "sun"), ("w:warm!", "NICE AND WARM", .26, .36, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the floe is too far to reach
    S("iceedge", (1240, 700, 1400), "So Poppy stretches out her paw, to reach the ice floe. Stretch, stretch! But it is too far.", beat="obstacle2", tag="stretch: too far",
      cam2=(1240, 700, 1300), hide=["milo", "seal1"], actors=[PB(780), SE("seal2", FLOE_X - 30, IS - 44, .42, True)], props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), PAW_OUT("w:stretches", -70, 3.6), ("to", "w:Stretch,:1", "#{p}poppy", {"x": 14, "duration": .4, "yoyo": True, "repeat": 3}, "Poppy leans and stretches"),
          ("face", "w:far.", "poppy", "wow"), SEAL_BOB("w:far.", "seal2", 2)],
      words=[("w:Stretch,:1", "STRETCH!", .3, .2, .7, "sun"), ("w:far.", "TOO FAR!", .7, .2, .7, "pill")]),
    S("iceedge", MC("iceedge", 760, stage=[PB(780), MI(470, 520)]), "Hmm. The ice floe is too far to reach from the ice. Poppy has to swim there!", beat="obstacle2", tag="Milo: she has to swim",
      actors=[PB(780), MI(470, 520)], hide=["seal1", "seal2", "poppy"], props=[WATER()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:far", "milo"), ("fly", "w:swim", "milo", 540, 500, 1.2)],
      words=[("w:swim", "SWIM THERE!", .74, .2, .66, "sun")]),
    S("iceedge", (900, 680, 1300), "Can you stretch, like Poppy? Arms out, and stretch, stretch!", q=True, beat="obstacle2", tag="copy me: stretch", pause=3.0,
      cam2=(900, 680, 1500), hide=["seal1", "seal2"], actors=[PB(760), MI(600, 640)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), PAW_OUT("w:Arms", -70, 3.2), ("to", "w:Arms", "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .4, "yoyo": True, "repeat": 7}, "Milo stretches his wings"),
          ("hop", "wait:1.0", "milo")],
      words=[("w:stretch,:1", "STRETCH!", .74, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .74, .36, .62, "pill")]),
    S("iceedge", (1200, 700, 1500), "Is the ice floe near, or far?", q=True, beat="obstacle2", tag="question: near or far", pause=3.2,
      cam2=(1200, 700, 1850), hide=["milo", "seal1"], actors=[PB(780), SE("seal2", FLOE_X - 30, IS - 44, .42, True)], props=[WATER(), FLOE()],
      fx=[("signs", "w:near,", ["NEAR", "FAR"], 1, "wait:1.8"), LOOK(0.3, 8), SEAL_BOB("wait:0.6", "seal2", 2)]),
    # ------------------------------------------------------------ OBSTACLE 3: in the water beside Mama, the paws only splash
    S("iceedge", (1360, 700, 1500), "Mama is in the water now. So Poppy slips in gently, right next to Mama.", beat="obstacle3", tag="Poppy slips in by Mama",
      cam2=(1360, 700, 1400), hide=["seal1", "seal2"], actors=[MS(1660, IS + 215, 1.0), PS(1270, IS + 129), MI(900, 720)], props=[WATER(), SPLASH(1300, IS, .8, False)],
      fx=[("face", 0.02, "poppy", "happy"), BOB(0.2, 3, "mama"), BOB("w:slips", 3), ("hop", "w:Mama", "milo"),
          ("fromto", "w:gently,", "#{p}sp_w", {"opacity": 1, "scale": .7, "transformOrigin": "50% 100%"}, {"opacity": 0, "scale": 1.2, "duration": 1.2}, "a little splash")],
      words=[("w:Mama", "MAMA!", .8, .2, .7, "sun"), ("w:gently,", "IN SHE GOES", .4, .2, .56, "pill")]),
    S("arctic_sea", (960, 560, 1500), "Splash, splash, splash! Poppy's paws splash, and splash. But she stays in the same place!", beat="obstacle3", tag="splash: not moving",
      cam2=(960, 560, 1400), hide=["seal1"], actors=SEA_SPLASH, props=[GLASS(), SPLASH(680, SY)],
      fx=[("face", 0.02, "poppy", "wow"), *FLAIL(0.2, 14), SPLASHES(0.2, 7), BOB(0.3, 6, "mama")],
      words=[("w:Splash,:1", "SPLASH!", .5, .14, .8, "sun"), ("w:same", "SAME PLACE!", .5, .28, .6, "pill")]),
    S("arctic_sea", (900, 580, 1300), "Is Poppy moving forward? Yes, or no?", q=True, beat="obstacle3", tag="question: moving forward", pause=3.2,
      cam2=(900, 590, 1600), hide=["seal1"], actors=SEA_SPLASH, props=[GLASS(), SPLASH(680, SY)],
      fx=[("face", 0.02, "poppy", "wow"), *FLAIL(0.2, 10), SPLASHES(0.2, 5), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: back on the ice, a little sad (gentle: nobody cries, Milo stays)
    S("iceedge", (900, 700, 1300), "Poppy climbs back onto the ice. Too cold, too far, too splashy. Poppy feels a little sad.", beat="low", tag="Poppy a little sad",
      cam2=(900, 700, 1200), hide=["seal1", "seal2"], actors=EDGE_MAMA, props=[WATER()],
      fx=[("face", 0.02, "poppy", "sad"), BOB(0.2, 6, "mama"), LOOK("w:cold,", -6), LOOK("w:far,", 8), ("fly", "w:splashy.", "milo", 560, 680, 1.4), LOOK("w:sad.", -4)],
      words=[("w:sad.", "A LITTLE SAD", .74, .2, .6, "pill")]),
    S("iceedge", PC("iceedge", 800), "Maybe I can't swim, like my friends.", who="poppy", beat="low", tag="Poppy: maybe I can't",
      hide=["milo", "seal1", "seal2"], props=[WATER()], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Maybe", -10)],
      words=[("w:swim,", "MAYBE NOT...", .26, .2, .66, "pill")]),
    S("iceedge", (760, 680, 1200), "It's okay, Poppy. I'm right here with you. Let's look, and think, together.", beat="low", tag="Milo: let's think together",
      cam2=(760, 680, 1120), hide=["seal1", "seal2"], actors=[PB(760), MI(600, 640)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 520, 660, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "poppy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .74, .2, .6, "sun"), ("w:think,", "LET'S THINK!", .74, .34, .56, "pill")]),
    S("iceedge", (860, 700, 1100), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(860, 700, 1400), hide=["milo", "seal1", "seal2"], props=[WATER()], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 8)]),
    # ------------------------------------------------------------ SOLUTION: Poppy watches Mama and has her own idea
    S("arctic_sea", (960, 560, 1700), "Look! Mama is swimming. She does not splash at all. She glides through the water.", trans="iris", beat="solution", tag="Mama glides",
      cam2=(1000, 560, 1600), hide=["milo"], actors=[MS(700, SY + 215), SE("seal1", 1560, SY + 40)], props=[GLASS(), SWIRL(990, 780)],
      fx=[*PADDLE(0.2, 10, "mama"), GLIDE(0.3, 360, 7.0, "mama"), SHOW("w:glides", "#{p}sw_w", "the water swirls back"), SEAL_BOB(0.3, "seal1", 5)],
      words=[("w:splash", "NO SPLASH!", .5, .1, .66, "sun"), ("w:glides", "GLIDE!", .5, .22, .7, "pill")]),
    S("arctic_sea", (1180, 600, 1100), "Mama reaches forward with her big front paws, and pushes the water back. Reach, and push!", beat="solution", tag="Mama's front paws",
      cam2=(1180, 600, 1000), hide=["milo", "seal1", "poppy"], actors=[MS(960, SY + 215)], props=[GLASS(), SWIRL(1240, 790)],
      fx=[("to", "w:reaches", "#{p}mama-fl", {"rotation": -14, "svgOrigin": "140 -170", "duration": .4, "ease": "sine.out"}, "the paw reaches forward"),
          ("to", "w:pushes", "#{p}mama-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .45, "ease": "sine.in"}, "the paw pushes back"), SHOW("w:pushes", "#{p}sw_w", "the water swirls back"),
          ("to", "w:Reach,", "#{p}mama-fl", {"rotation": -14, "svgOrigin": "140 -170", "duration": .4, "ease": "sine.out"}, ""), ("to", "w:push!", "#{p}mama-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .45, "ease": "sine.in"}, "")],
      words=[("w:Reach,", "REACH!", .2, .2, .7, "sun"), ("w:push!", "PUSH!", .8, .2, .7, "pill")]),
    S("iceedge", PC("iceedge", 860), "I know! Mama reaches, and pushes, with her big front paws. I can do that too!", who="poppy", beat="solution", tag="Poppy's idea: reach and push",
      hide=["milo", "seal1", "seal2"], props=[WATER(), BULB(1000, 540)],
      fx=[("face", 0.02, "poppy", "wow"), SHOW("w:know!", "#{p}bulb_w", "an idea bulb"), ("face", "w:reaches,", "poppy", "happy"), ("hop", "w:too!", "poppy")],
      words=[("w:paws.", "BIG FRONT PAWS", .26, .2, .5, "sun"), ("w:too!", "I CAN DO IT!", .26, .36, .56, "pill")]),
    S("paper_blue", (960, 540, 1560), "Polar bears are very strong swimmers. They paddle with their big front paws, through the icy water.", beat="fact", tag="fact: strong swimmers paddle with front paws",
      cam2=(960, 550, 1480), props=[prop("pg", A27.sea_glass, 960, 860 - 215 * 1.15, 1.0), SWIRL(1180, 760, .9)],
      fx=[*PADDLE("w:strong", 8, "mama"), ("to", "w:front", "#{p}mama-fl", {"scale": 1.08, "transformOrigin": "50% 0%", "duration": .25, "yoyo": True, "repeat": 3}, "the front paw pulses"), SHOW("w:paddle", "#{p}sw_w", "")],
      words=[("w:strong", "STRONG SWIMMERS!", .5, .12, .6, "sun"), ("w:paddle", "PADDLE!", .82, .5, .7, "pill")]),
    S("paper_blue", (960, 600, 1300), "What do polar bears paddle with? Big front paws, or their ears?", q=True, beat="fact", tag="question: paws or ears", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pg", A27.sea_glass, 960, 860 - 215 * 1.15, 1.0)], fx=[*PADDLE(0.3, 10, "mama"), ("signs", "w:paws,", ["PAWS", "EARS"], 0, "wait:1.8")]),
    S("iceedge", (900, 680, 1300), "Can you paddle, like a polar bear? Reach, and push! Reach, and push!", q=True, beat="solution", tag="copy me: paddle", pause=3.0,
      cam2=(900, 680, 1500), hide=["seal1", "seal2"], actors=[PB(760), MI(600, 640)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), PAW_OUT("w:Reach,:1", -60, .1), PAW_OUT("w:Reach,:2", -60, .1), PAW_OUT("wait:0.6", -60, .1), PAW_OUT("wait:1.8", -60, .1),
          ("to", "w:paddle,", "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .3, "yoyo": True, "repeat": 11}, "Milo paddles his wings")],
      words=[("w:Reach,:1", "REACH!", .74, .2, .7, "sun"), ("w:push!:1", "PUSH!", .74, .34, .7, "pill")]),
    S("arctic_sea", (1000, 560, 1700), "Poppy tries again. Reach, and push! Reach, and push! She is moving forward!", trans="iris", beat="solution", tag="Poppy swims forward",
      cam2=(1000, 560, 1700), hide=["milo", "seal1"], actors=SEA_GO, props=[GLASS(), SWIRL(1380, 780, .6)],
      fx=[("face", 0.02, "poppy", "happy"), *PADDLE("w:Reach,:1", 10), GLIDE("w:Reach,:1", 300, 5.6), PADDLE("w:Reach,:1", 10, "mama")[0], GLIDE("w:Reach,:1", 300, 5.6, "mama"),
          SHOW("w:push!:1", "#{p}sw_w", ""), ("to", "w:push!:1", "#{p}sw_w", {"x": 300, "duration": 5.0, "ease": "sine.inOut"}, "")],
      words=[("w:Reach,:1", "REACH!", .3, .14, .7, "sun"), ("w:forward!", "FORWARD!", .6, .14, .7, "pill")]),
    S("arctic_sea", (760, 620, 1100), "Let's count Poppy's strokes! One, two, three, four!", q=True, beat="solution", tag="count the strokes", pause=1.0,
      cam2=(760, 620, 1000), hide=["milo", "seal1", "mama"], actors=[PS(760, SY + 129)], props=[GLASS()],
      fx=[("face", 0.02, "poppy", "happy"), BOB(0.2, 6)] + [("to", f"w:{w}", "#{p}poppy-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .3, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "a stroke" if k == 0 else "")
                                                             for k, w in enumerate(("One,", "two,", "three,", "four!"))],
      words=[(f"w:{w}", str(k + 1), .2 + k * .2, .16, .9, "sun") for k, w in enumerate(("One,", "two,", "three,", "four!"))]),
    S("arctic_sea", (760, 640, 1000), "And her back paws steer, this way, and that way.", beat="solution", tag="Poppy steers",
      cam2=(760, 640, 920), hide=["milo", "seal1", "mama"], actors=[PS(760, SY + 129)], props=[GLASS()],
      fx=[("face", 0.02, "poppy", "happy"), *STEER("w:steer,", 3), *PADDLE(0.2, 8), LOOK("w:this", -6), LOOK("w:that", 6)],
      words=[("w:back", "BACK PAWS STEER!", .34, .24, .48, "sun")]),
    S("paper_pink", (960, 540, 1560), "Polar bears steer with their back paws. This way, or that way!", beat="fact", tag="fact: back paws steer",
      cam2=(960, 550, 1480), props=[prop("pg", A27.sea_glass, 960, 860 - 215 * 1.15, 1.0), prop("ta", A27.turn_arrow, 420, 380, .7)],
      fx=[*STEER("w:steer", 4, "mama"), *PADDLE(0.2, 8, "mama"), ("to", "w:back", "#{p}mama-bl", {"scale": 1.1, "transformOrigin": "100% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the back paw pulses"),
          ("to", "w:This", "#{p}ta", {"rotation": -10, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the arrow turns")],
      words=[("w:steer", "STEER!", .5, .12, .7, "sun"), ("w:back", "BACK PAWS", .84, .3, .6, "pill")]),
    S("paper_pink", (960, 600, 1300), "What do the back paws do? Steer, or sing?", q=True, beat="fact", tag="question: steer or sing", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pg", A27.sea_glass, 960, 860 - 215 * 1.15, 1.0)], fx=[*STEER(0.3, 6, "mama"), ("signs", "w:Steer,", ["STEER", "SING"], 0, "wait:1.8")]),
    S("iceedge", (900, 680, 1300), "Can you steer, like Poppy? Wiggle your feet. This way, and that way!", q=True, beat="solution", tag="copy me: steer", pause=3.0,
      cam2=(900, 680, 1500), hide=["seal1", "seal2"], actors=[PB(760), MI(600, 640)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("to", "w:Wiggle", "#{p}poppy-bl,#{p}poppy-bl2", {"rotation": -14, "svgOrigin": "-106 -150", "duration": .3, "yoyo": True, "repeat": 9}, "Poppy wiggles her back paws"),
          LOOK("w:This", -8), LOOK("w:that", 8), ("hop", "wait:0.6", "milo"), ("hop", "wait:1.8", "milo")],
      words=[("w:Wiggle", "WIGGLE!", .74, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .74, .34, .62, "pill")]),
    S("arctic_sea", (1200, 560, 1500), "Paddle, paddle, steer. Poppy swims all the way to the big ice floe, all by herself!", beat="solution", tag="all the way to the floe",
      cam2=(1300, 560, 1500), hide=["milo"], actors=[MS(420, SY + 215), PS(820, SY + 129), SE("seal1", 1880, SY - 36, .4, True)], props=[GLASS(), BIGFLOE()],
      fx=[("face", 0.02, "poppy", "happy"), *PADDLE(0.2, 12), GLIDE(0.2, 480, 6.0), *STEER("w:steer.", 2), PADDLE(0.2, 12, "mama")[0], GLIDE(0.2, 300, 6.0, "mama"), SEAL_BOB("w:floe,", "seal1", 3)],
      words=[("w:floe,", "THE ICE FLOE!", .5, .14, .6, "sun"), ("w:herself!", "ALL BY HERSELF!", .5, .28, .56, "pill")]),
    S("arctic_sea", (1500, 480, 1200), "Poppy climbs up onto the floe. Hooray! She did it!", beat="solution", tag="Poppy on the floe",
      cam2=(1500, 480, 1100), actors=ON_FLOE, hide=["milo"], props=[GLASS(), BIGFLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray!", "poppy"), ("hop", "w:did", "poppy"), SEAL_BOB("w:did", "seal1", 2), BOB(0.3, 4, "mama")],
      words=[("w:Hooray!", "HOORAY!", .44, .12, .8, "sun"), ("w:did", "SHE DID IT!", .44, .26, .62, "pill")]),
    S("arctic_sea", PC("arctic_sea", 760, 140, 20, stage=ON_FLOE), "I can swim! I watched Mama, and I tried again!", who="poppy", beat="solution", tag="Poppy: I can swim",
      actors=ON_FLOE, hide=["milo", "seal1", "mama"], props=[GLASS(), BIGFLOE()], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:swim!", "poppy"), ("nod", "w:again!", "poppy")],
      words=[("w:swim!", "I CAN SWIM!", .76, .2, .66, "sun"), ("w:again!", "TRY AGAIN!", .76, .36, .62, "pill")]),
    S("arctic_sea", (1400, 480, 1500), "Who swam to the ice floe, all by herself? Poppy, or Milo?", q=True, beat="solution", tag="question: Poppy or Milo", pause=3.2,
      cam2=(1400, 490, 1850), actors=ON_FLOE, hide=["milo"], props=[GLASS(), BIGFLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:Poppy,", ["POPPY", "MILO"], 0, "wait:1.8"), ("hop", "wait:0.6", "poppy"), BOB(0.3, 6, "mama")]),
    # ------------------------------------------------------------ WARM ENDING: evening on the ice, a hug, the rhyme and the tune
    S("iceedge_eve", WIDE, "In the evening, everybody rests on the ice. Mama gives Poppy a big, warm hug.", trans="iris", beat="ending", tag="evening hug",
      cam2=(900, 600, 1700), actors=EVE, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", "w:Mama", "mama", -110, 1.2), ("to", "w:hug.", "#{p}poppy", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "a hug"),
          ("nod", "w:hug.", "mama"), SEAL_BOB("w:rests", "seal1", 2)],
      words=[("w:hug.", "A BIG HUG!", .5, .2, .66, "sun")]),
    S("iceedge_eve", (1300, 720, 1300), "And tomorrow, Poppy can swim with her seal friends, round and round the big ice floe!", beat="ending", tag="swim with friends tomorrow",
      cam2=(1300, 720, 1200), hide=["milo", "mama", "poppy"], actors=EVE + [SE("seal2", 1250, IS + 40)], props=[WATER(), FLOE()],
      fx=[SEAL_SWIM(0.2, "seal2", 220, 5.0), SEAL_BOB(0.2, "seal2", 5), SEAL_BOB("w:friends,", "seal1", 3)],
      words=[("w:friends,", "SEAL FRIENDS!", .3, .2, .6, "sun"), ("w:round", "ROUND AND ROUND", .3, .34, .5, "pill")]),
    S("iceedge_eve", PC("iceedge_eve", 900, stage=EVE), RHYME, who="poppy", beat="ending", tag="the swim rhyme",
      actors=EVE, hide=["milo", "mama", "seal1"], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Reach", "poppy"), PAW_OUT("w:push,", -60, .3), LOOK("w:steer,", 8), LOOK("w:side.", -6), ("hop", "w:go.", "poppy"), ("hop", "w:floe!", "poppy")],
      words=[("w:Reach", "REACH AND PUSH!", .36, .14, .5, "pill"), ("w:steer,", "BACK PAWS STEER!", .36, .25, .46, "pill"), ("w:floe!", "TO THE FLOE!", .36, .36, .56, "sun")]),
    S("iceedge_eve", (840, 680, 1600), who="", sing=SING_PLAY, beat="song", tag="song: the swim tune", cam2=(700, 690, 1300),
      actors=EVE, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", TB(2), "poppy"), ("hop", TB(4), "milo"), ("nod", TB(5), "mama"), SEAL_BOB(TB(6), "seal1", 2), ("hop", TB(8), "poppy"),
          ("fly", TB(6), "milo", 1200, 600, 1.6), ("nod", TB(10), "mama"), ("lookat", TB(11), "poppy", 8), ("hop", TB(12), "poppy"), ("hop", TB(14), "milo"),
          ("word", TB(0), "REACH AND PUSH!", {"x": 1060, "y": 400, "size": 64, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "BACK PAWS STEER!", .45, .17, .52, "pill")]),
    S("iceedge_eve", MC("iceedge_eve", 820, stage=EVE), "Poppy, you watched, you thought, and you tried again. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE, hide=["poppy", "mama", "seal1"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:watched,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .2, .7, "sun")]),
    S("iceedge_eve", (860, 680, 1400), "Do you remember? Are polar bears strong swimmers? Yes, or no?", q=True, beat="ending", tag="question: strong swimmers", pause=3.2,
      cam2=(860, 690, 1700), actors=EVE, hide=["seal1", "milo"], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), ("hop", "wait:0.8", "poppy"), ("hop", "wait:1.8", "milo")]),
    S("paper_blue", (960, 600, 1300), "And what do they paddle with? Big front paws, or a little tail?", q=True, beat="ending", tag="question: paws or tail", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pg", A27.sea_glass, 960, 860 - 215 * 1.15, 1.0)], fx=[*PADDLE(0.3, 10, "mama"), ("signs", "w:paws,", ["PAWS", "TAIL"], 0, "wait:1.8")]),
    S("iceedge_eve", WIDE, RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(960, 600, 1760),
      actors=EVE, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Reach", "milo"), ("nod", "w:steer,", "mama"), ("hop", "w:go.", "poppy"), SEAL_BOB("w:Paddle,:1", "seal1", 3), ("hop", "w:floe!", "poppy")],
      words=[("w:Reach", "REACH AND PUSH!", .5, .14, .5, "pill"), ("w:steer,", "BACK PAWS STEER!", .5, .23, .46, "pill"), ("w:floe!", "TO THE FLOE!", .5, .32, .5, "sun")]),
    S("iceedge_eve", (900, 680, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(900, 680, 1800),
      actors=EVE, props=[WATER(), FLOE()], fx=[("face", 0.02, "poppy", "happy"), ("hop", 0.6, "poppy"), ("nod", 1.0, "mama"), SEAL_BOB(1.4, "seal1", 2), ("hop", 2.0, "milo")],
      words=[(TB(3), "I CAN SWIM!", .58, .1, .7, "sun")]),
    S("iceedge_eve", (900, 680, 1600), "What a splashy day in the Arctic! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(900, 690, 1500), actors=EVE, props=[WATER(), FLOE()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:splashy", "milo"), ("hop", "w:See", "poppy"), ("nod", "w:adventure,", "mama"), SEAL_BOB("w:friends!", "seal1", 2)],
      words=[("w:splashy", "SPLASHY DAY!", .6, .12, .6, "sun"), ("w:See", "SEE YOU SOON!", .6, .25, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="iris", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: Poppy paddling in blue water, big front paws out; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep34": {"place": "arctic_sea", "cam": (1080, 560, 1150),
                "actors": [("bear_swim", 940, SY + 215, 1.0, False, "gsap.set('#P-fl',{rotation:-24,svgOrigin:'140 -170'});gsap.set('#P-fl2',{rotation:30,svgOrigin:'96 -170'});"),
                           ("milo", 1500, 420, .55, False, "")],
                "props": [(A27.sea_glass, 960, SY, 1.0), (A13.splash, 1470, SY + 10, .6)],
                "words": [("SPLASH!", 620, 170, 190, "sun", -6)]},
}
