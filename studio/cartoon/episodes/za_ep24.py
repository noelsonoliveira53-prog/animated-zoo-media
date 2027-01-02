"""za_ep24 - Milo's Zoo Adventures: "Can Tula Show Milo the Rainbow Reef?" (theme title "Tula and the Rainbow Reef"; cartoon adventure, the 3D
music-and-sync process: "beat"). Ocean week: Tula the sea turtle.
Milo has never seen a coral reef, and Tula wants to show him the most colourful place in the sea. Milo is a little bird: he flies just above the
waves or stands on a rock top, never under the water (as in za_ep12/13/15). Obstacle 1: Tula swims fast, her flippers stir up the sand and the
water goes cloudy: Milo cannot see her (they wait, and the sand settles). Obstacle 2: a long sandbar comes up almost to the top of the water and it
is too shallow for Tula; Milo sees from the air that the water is deep at the end and shows her the way round (through the seagrass). Obstacle 3:
at the reef Tula is so happy that she zooms in, splashing, and every little fish hides in the coral; a clownfish hides in its sea anemone. Low
moment: the reef is quiet, "maybe you can't see them today" (Tula is a little sad, never crying; Milo stays with her). Tula finds the idea herself:
when she swam fast, the sand went cloudy and the fish hid, so she swims slowly and quietly; the water stays clear and the fish come out one by
one. She SAYS the rhyme, the tune is played on instruments, evening at the reef, thank-yous. Nobody is hurt, lost, crying or trapped: the fish
only hide and come back, Tula only goes round the sandbar.

FACTS, read at the source on Dec 1 2026, about 9:00 AM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [NOS]  NOAA Ocean Service, "Is coral a plant or an animal?" (oceanservice.noaa.gov/facts/coral.html)
   "Corals are animals, though, because they do not make their own food, as plants do."
   "... that we call "coral" are, in fact, made up of hundreds to thousands of tiny coral creatures called polyps."
 [NOE]  NOAA Ocean Exploration, "Are corals animals or plants?" (oceanexplorer.noaa.gov/facts/coral-animal.html)
   "Corals are animals."  "What we often call "a coral" is actually made up of hundreds or thousands of individual animals called polyps."
 [NMFS] NOAA Fisheries, "Shallow Coral Reef Habitat" (fisheries.noaa.gov/national/habitat-conservation/shallow-coral-reef-habitat; first 39,908
        of 56,830 characters read verbatim)
   "Coral reefs are underwater structures built by tiny sea animals."
   "They also provide an excellent home for thousands of marine creatures, including fish we love to eat."
   "Their beautiful shapes and colors are a magnet for divers."
 [NGK]  National Geographic Kids, "Clown anemonefish" (kids.nationalgeographic.com/animals/fish/clown-anemonefish/)
   "Anemones have tentacles that sting, but the clownfish isn't bothered by them." "In fact, it lives among the tentacles."
   "Living among the tentacles of the anemone, the clown anemonefish gains protection from predators"
   "The colorful clown anemonefish, also called a clownfish, is bright orange with three white stripes"
 [GA]   Georgia Aquarium, "Clown Anemonefish" (georgiaaquarium.org/animal/clown-anemonefish/)
   "The clownfish is "immune" to the stinging cells of the anemone and lives among the tentacles"
   "Association with anemones provides the clownfish with protection from predators"
 Said as facts in the film (three facts, questions, recap): coral is made of tiny animals called polyps [NOS, NOE, NMFS]; a clownfish lives in a
 sea anemone, among its wavy tentacles, and stays safe there [NGK, GA]; a coral reef is a home for thousands of sea animals [NMFS].
 NOT said as facts: that fish hide from a splashing swimmer (the story's), that sand makes water cloudy (the story's, shown, not taught), what sea
 turtles eat, how anemones sting (not for ages 2-6), any number of polyps or of reef animals beyond the page's "thousands". The other reef fish
 are story fish (no species named).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep12 as A12        # Tula's parts, the seagrass meadow and the coral garden ("reef")
import art_za_ep13 as A13        # the shore with Milo's little rock, think_bulb
import art_za_ep15 as N          # sea_front: the sheet of water in front of the swimmers
import art_za_ep24 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep24", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Can Tula Show Milo the Rainbow Reef?", "thumb_text": "SO COLOURFUL!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Tula show Milo the rainbow reef? Milo the bluebird has never seen a coral reef, and his friend Tula the sea turtle wants to show "
                      "him the most colourful place in the sea. But the water goes cloudy, a long sandbar is in the way, and when they get there, all the "
                      "little fish hide... Then Tula has her very own idea. A gentle ocean adventure for ages 2-6 about going slowly and gently, with "
                      "questions to answer, moves to copy, fish to count and a little tune.\n"
                      "Kids see that coral is made of tiny animals called polyps, that a clownfish lives in a sea anemone, among its wavy tentacles, "
                      "and stays safe there, and that a coral reef is a home for thousands of sea animals.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNOAA Ocean Service (is coral a plant or an animal?); NOAA Ocean Exploration (are corals animals or plants?); "
                      "NOAA Fisheries (shallow coral reef habitat); National Geographic Kids (clown anemonefish); Georgia Aquarium (clown anemonefish)."),
      "tags": ["coral reef for kids", "sea turtle for kids", "clownfish for kids", "sea anemone", "coral for kids", "ocean animals for kids", "under the sea",
               "ocean story for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

WL = A.WL
ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
RT = A.REEF_TOP                                    # (1640, 250): Milo's rock at the rainbow reef
MR = lambda x=ROCK[0], y=ROCK[1], s=.5: ("milo", "milo", x, y, s)                   # Milo standing on a rock top
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y, s=.48, f=False: ("tula", "turtle", x, y, s, f)
STAGES = {
    "shore": [MR(), T(760, 640)],
    "sandy_sea": [T(560, 660), MF(1180, 250)],
    "sandbar": [T(300, 720), MF(1000, 250)],
    "meadow": [T(760, 720, .52)],
    "rainbowreef": [MR(*RT), T(270, 520, .45)],
    "reef": [T(560, 600, .52)],
    "rainbowreef_eve": [MR(*RT), T(240, 480, .45)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TCL = lambda place, w=1000, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
MCL = (ROCK[0], 170, 800)                          # Milo on his little rock, close
MRC = (RT[0] - 40, 160, 820)                       # Milo on his reef rock, close
MRQ = (RT[0] - 80, 100, 960)                       # Milo low in the frame, under the answer signs

SF = lambda: prop("sf", N.sea_front, 960, WL)
SFE = lambda: prop("sf", N.sea_front_eve, 960, WL)
FISHX, FISHY = 920, 560                            # where the reef fish swim in the rainbow reef
FISH = lambda hidden=False: prop("rf", A.reeffish, FISHX, FISHY, 1.0, hidden)
ANEM = lambda x=1300, y=888, s=.8: prop("an", A.anemone, x, y, s)
MURK = lambda x, y, s=1.0: prop("mk", A.murk, x, y, s)
SPL = lambda x, y: prop("sp", A.splash, x, y, 1.0)
RIPS = lambda x, y: prop("rs", A.ripple_slow, x, y, 1.0)
FSEL = ",".join("#{p}rf-f%d" % k for k in range(6))

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
BOB = lambda at, who, n=5, dy=16: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
OFF = lambda sel: ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .1}, "")
MURK_IN = lambda at, d=1.2: ("fromto", at, "#{p}mk", {"opacity": 0}, {"opacity": 1, "duration": d}, "the water goes cloudy")
MURK_OUT = lambda at, d=4.0: ("to", at, "#{p}mk", {"opacity": 0, "duration": d, "ease": "sine.inOut"}, "the sand settles")
SPLASH = lambda at: ("fromto", at, "#{p}sp-0,#{p}sp-1,#{p}sp-2,#{p}sp-3", {"opacity": 0, "y": 20}, {"opacity": 1, "y": -20, "duration": .3, "stagger": .15, "yoyo": True, "repeat": 5}, "splash, splash")
HIDE = lambda at: ("to", at, FSEL, {"y": 150, "scale": .2, "opacity": 0, "transformOrigin": "50% 50%", "duration": .5, "stagger": .1, "ease": "power2.in"}, "the fish hide in the coral")
HIDDEN = lambda: ("fromto", 0.02, FSEL, {"opacity": 0}, {"opacity": 0, "duration": .1}, "")
COMEOUT = lambda at, each=.55: ("fromto", at, FSEL, {"y": 150, "scale": .2, "opacity": 0, "transformOrigin": "50% 50%"},
                                {"y": 0, "scale": 1, "opacity": 1, "duration": .6, "stagger": each, "ease": "back.out(1.6)"}, "the fish peek out one by one")
WIGGLE = lambda at, n=9: ("to", at, FSEL, {"x": "+=26", "duration": .9, "yoyo": True, "repeat": n, "stagger": .15, "ease": "sine.inOut"}, "the fish swim about")
CF_HIDE = lambda at: ("to", at, "#{p}an-cf", {"y": 70, "opacity": 0, "duration": .6, "ease": "power2.in"}, "the clownfish hides in the anemone")
CF_OFF = lambda: ("fromto", 0.02, "#{p}an-cf", {"y": 70, "opacity": 0}, {"y": 70, "opacity": 0, "duration": .1}, "")
CF_PEEK = lambda at: ("fromto", at, "#{p}an-cf", {"y": 70, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .8, "ease": "back.out(1.6)"}, "the clownfish peeks out")
SWAY = lambda at, n=11: ("to", at, "#{p}an-t", {"skewX": 6, "transformOrigin": "50% 100%", "duration": .8, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the tentacles sway")
RIPPLE = lambda at: ("fromto", at, "#{p}rs-0,#{p}rs-1,#{p}rs-2", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": .8, "scale": 1, "duration": 1.2, "stagger": .5, "repeat": 3}, "quiet ripples")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C4:1 E4:1 G4:1 E4:1 D4:1 G4:1 B4:1", "rest": 1},      # slowly, slowly, quiet and kind (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # a rainbow reef is what we find (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D4:1 G4:1 B4:1 D5:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Slowly, slowly, quiet and kind, a rainbow reef is what we find! Red and yellow, blue and green, the prettiest place I've ever seen!"


def fishword(k, cam=WIDE, dy=-.1):
    """(fx, fy) of reef fish k in a camera's view, a little above the fish."""
    x, y = FISHX + A.FISH_AT[k][0], FISHY + A.FISH_AT[k][1] - 40
    return round((x - cam[0]) / cam[2] + .5, 3), round((y - cam[1]) / (cam[2] * 9 / 16) + .5 + dy, 3)


CNT = (960, 600, 1500)
NUMS = ["One,", "two,", "three,", "four,", "five,", "six"]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first 5 seconds: the rainbow reef and its little fish
    S("rainbowreef", (760, 600, 1560), "Can Tula show Milo the rainbow reef? It is the most colourful place in the sea!", who="tula", beat="hook", tag="hook: the rainbow reef",
      cam2=(760, 610, 1460), actors=[T(240, 600, .45)], hide=["milo"], props=[FISH(), ANEM()],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 13), BOB(0.2, "tula", 11), SWIM(0.2, 60, 6.0), WIGGLE(0.1, 13), SWAY(0.1, 9)],
      words=[("w:rainbow", "RAINBOW REEF?", .58, .16, .8, "sun"), ("w:colourful", "SO MANY COLOURS!", .58, .3, .6, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Milo has never seen a coral reef; Tula will show him
    S("shore", WIDE, "Hello, I'm Milo! I'm on my little rock in the sea. And here comes my friend, Tula the sea turtle!", trans="iris", beat="goal", tag="Milo on his little rock",
      cam2=(1000, 520, 1800), actors=[MR(), T(380, 640)], props=[SF()],
      fx=[("hop", "w:Hello,", "milo"), FLAP(0.3, 13), SWIM(0.3, 420, 6.0), ("hop", "w:Tula", "milo")],
      words=[("w:Tula", "TULA!", .3, .2, .8, "sun")]),
    S("shore", TCL("shore", 1000, 40, -30), "Milo, have you ever seen a coral reef? It is full of colours, and full of little fish!", who="tula", beat="goal", tag="Tula: have you seen a reef?",
      props=[SF()], hide=["milo"], fx=[("face", 0.02, "tula", "happy"), ("nod", "w:reef?", "tula"), FLAP("w:colours,", 7)],
      words=[("w:reef?", "A CORAL REEF?", .5, .14, .7, "sun"), ("w:fish!", "LITTLE FISH!", .5, .28, .6, "pill")]),
    S("shore", MCL, "A coral reef? No, never! Can you show me, Tula?", beat="goal", tag="Milo: can you show me?",
      props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:never!", "milo"), ("hop", "w:Tula?", "milo")],
      words=[("w:show", "SHOW ME!", .5, .12, .8, "sun")]),
    S("shore", TCL("shore", 1040, 40, -30), "Yes! Fly just above the water, and follow me. Let's go to the rainbow reef!", who="tula", beat="goal", tag="Tula: follow me",
      props=[SF()], hide=["milo"], fx=[("face", 0.02, "tula", "happy"), BOB("w:Fly", "tula", 5), FLAP("w:follow", 7)],
      words=[("w:follow", "FOLLOW ME!", .5, .14, .8, "pill")]),
    S("paper_pink", (960, 520, 1560), "Here is a surprise! Coral is made of tiny animals, called polyps!", beat="fact", tag="fact: coral is tiny animals",
      cam2=(960, 530, 1480), props=[prop("pb", A.polypboard, 960, 560, .9)],
      fx=[("fromto", "w:tiny", "#{p}pb-zoom", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "ease": "back.out(1.6)"}, "the magnifier shows the polyps"),
          ("to", "w:polyps!", "#{p}pb-tent", {"y": -8, "duration": .4, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the polyps wave")],
      words=[("w:tiny", "TINY ANIMALS!", .72, .14, .6, "sun"), ("w:polyps!", "POLYPS", .3, .14, .7, "pill")]),
    S("paper_pink", (960, 600, 1560), "What is coral made of? Tiny animals, or tiny rocks?", q=True, beat="fact", tag="question: animals or rocks", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("pb", A.polypboard, 960, 700, .8)], fx=[("signs", "w:Tiny", ["ANIMALS", "ROCKS"], 0, "wait:1.8")]),
    S("shore", WIDE, "So off they go! Tula swims, and Milo flies, just above the waves.", beat="goal", tag="setting off",
      cam2=(940, 540, 1900), actors=[MF(1300, 250), T(860, 640, f=True)], props=[SF()],
      fx=[FLAP(0.1, 13), SWIM("w:swims,", -1300, 4.4, 0, "sine.in"), ("hop", "w:off", "milo"), ("fly", "w:flies,", "milo", 2300, 280, 2.4)],
      words=[("w:off", "OFF WE GO!", .4, .16, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1: Tula swims fast and the water goes cloudy
    S("sandy_sea", WIDE, "Tula swims fast. Paddle, paddle, paddle! But her flippers stir up the sand.", trans="iris", beat="obstacle1", tag="Tula swims fast",
      cam2=(960, 560, 1800), actors=[T(260, 660), MF(900, 250)], props=[SF(), MURK(820, 700), SPL(700, WL)],
      fx=[OFF("#{p}mk"), FLAP(0.1, 21, .22), SWIM(0.2, 520, 3.2, 0, "power1.in"), SPLASH("w:Paddle,"), MURK_IN("w:sand.", 1.4), ("fly", 0.3, "milo", 1180, 250, 2.6)],
      words=[("w:fast.", "FAST!", .26, .18, .9, "sun"), ("w:sand.", "SAND!", .6, .5, .8, "pill")]),
    S("sandy_sea", (1100, 380, 1100), "Oh! The water is all cloudy! Tula, I can't see you!", beat="obstacle1", tag="Milo: I can't see you",
      cam2=(1080, 400, 1200), props=[SF(), MURK(820, 700)], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:cloudy!", "milo"), ("face", "w:can't", "milo", "sad")],
      words=[("w:cloudy!", "ALL CLOUDY!", .3, .16, .62, "sun")]),
    S("sandy_sea", (960, 600, 1500), "Is the water clear, or cloudy?", q=True, beat="obstacle1", tag="question: clear or cloudy", pause=3.2,
      cam2=(960, 610, 1440), actors=[T(560, 660)], hide=["milo"], props=[SF(), MURK(820, 700)], fx=[("signs", "w:clear,", ["CLEAR", "CLOUDY"], 1, "wait:1.8")]),
    S("sandy_sea", WIDE, "So they wait, and wait. Little by little, the sand settles down, and the water is clear again.", beat="obstacle1", tag="the sand settles",
      cam2=(960, 560, 1800), actors=[T(780, 660), MF(1180, 250)], props=[SF(), MURK(820, 700)],
      fx=[MURK_OUT("w:Little", 5.0), ("hop", "w:clear", "milo"), ("face", "w:clear", "tula", "happy"), BOB(0.2, "tula", 13)],
      words=[("w:wait,", "WAIT...", .3, .16, .8, "pill"), ("w:clear", "CLEAR!", .7, .4, .8, "sun")]),
    S("sandy_sea", TCL("sandy_sea", 1000, 40, -40, stage=[T(780, 660)]), "There you are, Milo! Come on, the reef is this way!", who="tula", beat="obstacle1", tag="Tula: there you are",
      actors=[T(780, 660)], hide=["milo"], props=[SF()], fx=[("face", 0.02, "tula", "happy"), ("nod", "w:Milo!", "tula"), FLAP("w:Come", 7)],
      words=[("w:way!", "THIS WAY!", .5, .14, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: a sandbar comes up almost to the top of the water
    S("sandbar", WIDE, "Next, a long sandbar is in the way. The sand comes up, almost to the top of the water!", trans="iris", beat="obstacle2", tag="the sandbar",
      cam2=(960, 560, 1800), actors=[T(120, 720), MF(1400, 250)], props=[SF()], fx=[FLAP(0.1, 9), SWIM(0.2, 240, 3.0), ("fly", "w:sand", "milo", 1100, 250, 2.0), ("hop", "w:top", "milo")],
      words=[("w:sandbar", "A SANDBAR!", .32, .2, .8, "sun")]),
    S("sandbar", TCL("sandbar", 1000, 60, -60, stage=[T(360, 720)]), "Oh no. It's too shallow here. I can't swim over the sand!", who="tula", beat="obstacle2", tag="Tula: too shallow",
      actors=[T(360, 720)], hide=["milo"], props=[SF()], fx=[("face", 0.02, "tula", "wow"), ("face", "w:can't", "tula", "sad"), BOB("w:shallow", "tula", 3)],
      words=[("w:shallow", "TOO SHALLOW!", .5, .14, .7, "sun")]),
    S("sandbar", (1000, 330, 1100), "I can see from up here, Tula! The water is deep at the end. Swim round, this way!", beat="obstacle2", tag="Milo: swim round this way",
      cam2=(1040, 340, 1200), actors=[MF(1000, 250)], hide=["tula"], props=[SF()],
      fx=[("hop", "w:see", "milo"), ("fly", "w:end.", "milo", 1440, 260, 1.6), ("hop", "w:round,", "milo")],
      words=[("w:round,", "SWIM ROUND!", .5, .14, .7, "sun"), ("w:deep", "DEEP HERE", .78, .62, .6, "pill")]),
    S("sandbar", (900, 620, 1560), "Can Tula swim over the sandbar? Yes, or no?", q=True, beat="obstacle2", tag="question: over the sandbar", pause=3.2,
      cam2=(960, 630, 1500), actors=[T(360, 720)], hide=["milo"], props=[SF()], fx=[("face", 0.02, "tula", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    S("meadow", WIDE, "So Tula swims round the sandbar, through the green seagrass. Paddle, paddle!", trans="iris", beat="obstacle2", tag="round through the seagrass",
      cam2=(1000, 560, 1800), actors=[T(280, 700, .52)], props=[prop("sg", A12.seagrass_front, 1460, 1000, .8)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 15), SWIM(0.2, 780, 6.0), BOB(0.2, "tula", 11)],
      words=[("w:seagrass.", "SEAGRASS", .5, .16, .8, "pill")]),
    S("meadow", (860, 600, 1400), "Can you paddle, like Tula? Move your arms, like big flippers! Paddle, paddle!", q=True, beat="obstacle2", tag="copy me: paddle like Tula", pause=3.0,
      cam2=(860, 610, 1340), actors=[T(760, 720, .52)], fx=[("face", 0.02, "tula", "happy"), FLAP("w:paddle,", 9, .35), FLAP("wait:0.4", 7, .35), BOB("w:arms,", "tula", 7)],
      words=[("w:arms,", "PADDLE!", .24, .18, .8, "sun"), ("wait:0.4", "YOUR TURN!", .24, .34, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: at the reef, Tula zooms in and the fish hide
    S("rainbowreef", WIDE, "And there it is! The rainbow reef! Red, orange, yellow, green, blue, and purple coral!", trans="iris", beat="obstacle3", tag="the rainbow reef",
      cam2=(960, 540, 1900), props=[FISH(), ANEM()], fx=[("hop", "w:there", "milo"), FLAP(0.1, 13), BOB(0.1, "tula", 11), WIGGLE(0.1, 13), SWAY(0.1, 11), ("hop", "w:purple", "milo")],
      words=[("w:Red,", "RED", .1, .7, .5, "pill"), ("w:orange,", "ORANGE", .2, .74, .5, "pill"), ("w:yellow,", "YELLOW", .29, .66, .5, "pill"),
             ("w:green,", "GREEN", .38, .74, .5, "pill"), ("w:blue,", "BLUE", .47, .66, .5, "pill"), ("w:purple", "PURPLE", .56, .74, .5, "pill"),
             ("w:rainbow", "THE RAINBOW REEF!", .4, .14, .66, "sun")]),
    S("rainbowreef", (760, 600, 1560), "Tula is so happy, she zooms right in. Hello, fish! Splash, splash!", beat="obstacle3", tag="Tula zooms in, the fish hide",
      cam2=(760, 610, 1500), hide=["milo"], props=[FISH(), ANEM(), SPL(560, WL), MURK(760, 640, .7)],
      fx=[OFF("#{p}mk"), ("face", 0.02, "tula", "happy"), FLAP(0.1, 19, .22), SWIM("w:zooms", 360, 1.6, 30, "power2.in"), SPLASH("w:Splash,:1"), MURK_IN("w:Splash,:1", .8),
          WIGGLE(0.1, 3), HIDE("w:fish!"), CF_HIDE("w:fish!")],
      words=[("w:zooms", "ZOOM!", .24, .18, .9, "sun"), ("w:Splash,:1", "SPLASH!", .7, .18, .8, "pill")]),
    S("rainbowreef", MRC, "Oh! Where did the little fish go? They are all hiding!", beat="obstacle3", tag="Milo: where did the fish go?",
      props=[FISH(), ANEM()], fx=[HIDDEN(), CF_OFF(), ("face", 0.02, "milo", "wow"), ("hop", "w:fish", "milo"), ("face", "w:hiding!", "milo", "sad")],
      words=[("w:hiding!", "ALL HIDING!", .5, .12, .7, "sun")]),
    S("reef", (1240, 600, 1300), "Look! A little clownfish lives in a sea anemone. It hides among the wavy tentacles, and stays safe there!", beat="fact", tag="fact: the clownfish in the anemone",
      cam2=(1260, 620, 1200), hide=["tula"], props=[prop("an", A.anemone, 1300, 960, 1.1)],
      fx=[CF_OFF(), SWAY(0.1, 15), CF_PEEK("w:clownfish"), ("to", "w:hides", "#{p}an-cf", {"y": 30, "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "it tucks in")],
      words=[("w:clownfish", "CLOWNFISH", .22, .3, .6, "sun"), ("w:anemone.", "SEA ANEMONE", .78, .3, .55, "pill"), ("w:safe", "SAFE!", .22, .45, .7, "sun")]),
    S("reef", (1300, 680, 1300), "Where does the clownfish hide? In the sea anemone, or in the sand?", q=True, beat="fact", tag="question: anemone or sand", pause=3.2,
      cam2=(1300, 720, 1040), hide=["tula"], props=[prop("an", A.anemone, 1300, 1030, 1.2)], fx=[SWAY(0.1, 13), ("to", "w:clownfish", "#{p}an-cf", {"y": 34, "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the clownfish tucks in and out"), ("to", "wait:0.9", "#{p}an-cf", {"y": 34, "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the clownfish tucks in and out"), ("signs", "w:sea", ["ANEMONE", "SAND"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: the fish stay hidden (gentle: nobody cries, Milo stays)
    S("rainbowreef", WIDE, "But the fish stay hidden. The reef is very quiet, and Tula feels a little sad.", beat="low", tag="Tula a little sad",
      cam2=(960, 540, 1900), actors=[MR(*RT), T(700, 540, .45)], props=[FISH(), ANEM()], fx=[HIDDEN(), CF_OFF(), ("face", 0.02, "tula", "sad"), BOB(0.2, "tula", 11, 8)],
      words=[("w:sad.", "A LITTLE SAD", .36, .16, .62, "pill")]),
    S("reef", TCL("reef", 1000, 40, -40), "I wanted to show you the little fish, Milo. Maybe you can't see them today.", who="tula", beat="low", tag="Tula: maybe not today",
      fx=[("face", 0.02, "tula", "sad"), ("lookat", "w:Maybe", "tula", 8)],
      words=[("w:today.", "NOT TODAY?", .5, .14, .7, "pill")]),
    S("rainbowreef", MRC, "It's okay, Tula. I'm right here with you. Let's rest, and think, together.", beat="low", tag="Milo: I'm right here",
      props=[SF()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:right", "milo"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .5, .12, .66, "sun")]),
    S("rainbowreef", (760, 640, 1500), "How does Tula feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(760, 650, 1440), actors=[T(700, 600, .45)], hide=["milo"], props=[FISH(), ANEM()], fx=[HIDDEN(), CF_OFF(), ("face", 0.02, "tula", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Tula's own idea: swim slowly and quietly
    S("reef", TCL("reef", 1100, 120, -60), "Wait! When I swam fast, the sand went cloudy, and the fish hid. Fast is too splashy!", who="tula", beat="solution", tag="Tula's idea: fast is too splashy",
      props=[prop("bulb", A13.think_bulb, 860, 330, .5, True)],
      fx=[("face", 0.02, "tula", "wow"), ("show", "w:Wait!", "bulb"), ("nod", "w:cloudy,", "tula"), ("face", "w:splashy!", "tula", "happy")],
      words=[("w:fast,", "FAST...", .3, .14, .7, "pill"), ("w:splashy!", "TOO SPLASHY!", .3, .28, .66, "sun")]),
    S("reef", TCL("reef", 1000, 40, -40), "I know! I will swim slowly, and quietly. Gently, gently.", who="tula", beat="solution", tag="Tula: slowly and quietly",
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:know!", "tula"), FLAP("w:slowly,", 3, 1.0)],
      words=[("w:slowly,", "SLOWLY!", .5, .14, .8, "sun"), ("w:quietly.", "QUIETLY!", .5, .28, .7, "pill")]),
    S("rainbowreef", WIDE, "Tula paddles slowly. The water stays clear. And one by one, the little fish peek out!", beat="solution", tag="the fish peek out",
      cam2=(960, 540, 1900), actors=[MR(*RT), T(160, 500, .45)], props=[FISH(), ANEM(), RIPS(340, WL + 4)],
      fx=[CF_OFF(), ("face", 0.02, "tula", "happy"), FLAP(0.1, 7, 1.0), SWIM(0.2, 120, 7.0), RIPPLE(0.3), COMEOUT("w:one", .5), CF_PEEK("w:out!"), ("hop", "w:out!", "milo")],
      words=[("w:clear.", "CLEAR!", .3, .16, .7, "pill"), ("w:peek", "PEEK!", .5, .16, .8, "sun")]),
    S("rainbowreef", CNT, "Let's count the little fish! One, two, three, four, five, six little fish!", q=True, beat="solution", tag="count the fish", pause=1.0,
      cam2=(960, 600, 1460), hide=["milo", "tula"], props=[FISH(), ANEM()],
      fx=[WIGGLE(0.1, 11)],
      words=[("w:" + n, str(k + 1), *fishword(k, CNT), .8, "sun") for k, n in enumerate(NUMS)]),
    S("rainbowreef", MRC, "Wow! The rainbow reef! It is so colourful! Thank you, Tula!", beat="solution", tag="Milo: so colourful",
      props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Wow!", "milo"), ("hop", "w:colourful!", "milo"), ("face", "w:Thank", "milo", "happy")],
      words=[("w:colourful!", "SO COLOURFUL!", .5, .12, .7, "sun")]),
    S("rainbowreef", (900, 600, 1800), "How did Tula swim, so the fish came out? Fast, or slow?", q=True, beat="solution", tag="question: fast or slow", pause=3.2,
      cam2=(900, 610, 1760), actors=[T(300, 620, .45)], hide=["milo"], props=[FISH(), ANEM()], fx=[("face", 0.02, "tula", "happy"), WIGGLE(0.1, 9), ("signs", "w:Fast,", ["FAST", "SLOW"], 1, "wait:1.8")]),
    S("reef", (760, 560, 1300), "Can you be quiet, like Tula? Put a finger on your lips, and whisper, hello, fish.", q=True, beat="solution", tag="copy me: quiet like Tula", pause=3.0,
      cam2=(760, 570, 1240), actors=[T(560, 640, .52)], fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 5, 1.0), ("nod", "w:quiet,", "tula"), ("nod", "wait:0.6", "tula")],
      words=[("w:quiet,", "QUIET!", .76, .18, .8, "sun"), ("wait:0.4", "YOUR TURN!", .76, .34, .7, "pill")]),
    S("paper_blue", (960, 520, 1560), "A coral reef is a home for thousands of sea animals. So many friends, in one place!", beat="fact", tag="fact: a home for thousands",
      cam2=(960, 530, 1480), props=[prop("hb", A.homeboard, 960, 600, .9)],
      words=[("w:home", "A BIG HOME!", .26, .14, .6, "sun"), ("w:thousands", "THOUSANDS!", .74, .14, .6, "pill")]),
    S("paper_blue", (960, 600, 1560), "Who lives on a coral reef? Lots of sea animals, or just one?", q=True, beat="fact", tag="question: lots or one", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("hb", A.homeboard, 960, 740, .8)], fx=[("signs", "w:Lots", ["LOTS", "ONE"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the song moment: Tula SAYS the rhyme, then the tune on instruments
    S("reef", TCL("reef", 1060, 40, -40), RHYME, who="tula", beat="solution", tag="the reef rhyme",
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9, .8), ("nod", "w:kind,", "tula"), ("nod", "w:green,", "tula")],
      words=[("w:Slowly,:1", "SLOWLY, SLOWLY!", .5, .12, .55, "pill"), ("w:rainbow", "A RAINBOW REEF!", .5, .24, .55, "sun"), ("w:Red", "RED, YELLOW, BLUE, GREEN!", .5, .36, .5, "pill")]),
    S("rainbowreef", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: slowly, slowly", cam2=(920, 530, 1760),
      actors=[MR(*RT), T(240, 480, .45)], props=[FISH(), ANEM()],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 9, .8), BOB(TB(1), "tula", 9), WIGGLE(0.1, 11), SWAY(0.1, 9), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("word", TB(0), "SLOWLY, SLOWLY!", {"x": 900, "y": 180, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "RAINBOW REEF!", .52, .2, .66, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening at the reef, thank-yous
    S("rainbowreef_eve", WIDE, "The sun goes down. Tula and Milo watch the little fish, in the rainbow reef.", trans="iris", beat="ending", tag="evening at the reef",
      cam2=(960, 540, 1900), props=[FISH(), ANEM()], fx=[("face", 0.02, "tula", "happy"), WIGGLE(0.1, 11), SWAY(0.1, 11), BOB(0.2, "tula", 11, 8)],
      words=[("w:down.", "GOOD EVENING", .38, .16, .62, "sun")]),
    S("rainbowreef_eve", MRC, "Tula, you thought of it yourself. Slow and quiet, so the fish feel safe!", beat="ending", tag="Milo: your own idea",
      props=[SFE()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:yourself.", "milo"), ("hop", "w:safe!", "milo")],
      words=[("w:yourself.", "YOUR IDEA!", .5, .12, .7, "sun")]),
    S("rainbowreef_eve", TCL("rainbowreef_eve", 1000, 40, -40), "And you showed me the way round the sandbar, Milo. Thank you, friend!", who="tula", beat="ending", tag="Tula: thank you, friend",
      props=[SFE()], hide=["milo"], fx=[("face", 0.02, "tula", "happy"), ("nod", "w:Thank", "tula"), FLAP("w:friend!", 3)],
      words=[("w:Thank", "THANK YOU!", .5, .14, .8, "sun")]),
    S("paper_pink", (960, 600, 1560), "Do you remember? What is coral made of? Tiny animals, or tiny shells?", q=True, beat="ending", tag="question: animals or shells", pause=3.2,
      cam2=(960, 610, 1500), props=[prop("pb", A.polypboard, 960, 700, .8)], fx=[("signs", "w:Tiny", ["ANIMALS", "SHELLS"], 0, "wait:1.8")]),
    S("reef", (1300, 680, 1300), "And where does the clownfish stay safe? In a sea anemone, or on a rock?", q=True, beat="ending", tag="question: anemone or rock", pause=3.2,
      cam2=(1300, 720, 1040), hide=["tula"], props=[prop("an", A.anemone, 1300, 1030, 1.2)], fx=[SWAY(0.1, 13), ("to", "w:clownfish", "#{p}an-cf", {"y": 34, "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the clownfish tucks in and out"), ("to", "wait:0.9", "#{p}an-cf", {"y": 34, "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the clownfish tucks in and out"), ("signs", "w:sea", ["ANEMONE", "ROCK"], 0, "wait:1.8")]),
    S("rainbowreef_eve", WIDE, RHYME, beat="ending", tag="the closing rhyme", cam2=(960, 540, 1900),
      props=[FISH(), ANEM()], fx=[("face", 0.02, "tula", "happy"), WIGGLE(0.1, 11), ("hop", "w:kind,", "milo"), ("nod", "w:green,", "tula")],
      words=[("w:Slowly,:1", "SLOWLY, SLOWLY!", .5, .16, .45, "pill"), ("w:rainbow", "A RAINBOW REEF!", .5, .25, .45, "sun"), ("w:Red", "RED, YELLOW, BLUE, GREEN!", .5, .34, .42, "pill")]),
    S("rainbowreef_eve", (960, 540, 1900), who="", sing=SING_END, beat="song", tag="song: the prettiest place", cam2=WIDE,
      props=[FISH(), ANEM()], fx=[("face", 0.02, "tula", "happy"), WIGGLE(0.1, 9), ("hop", 0.6, "milo"), ("nod", 1.0, "tula"), ("hop", 1.6, "milo")],
      words=[(TB(3), "RAINBOW REEF!", .5, .18, .7, "sun")]),
    S("rainbowreef_eve", WIDE, "What a colourful day at the reef! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(960, 540, 1900), props=[FISH(), ANEM()], fx=[("face", 0.02, "tula", "happy"), ("hop", "w:colourful", "milo"), ("nod", "w:See", "tula"), WIGGLE(0.1, 7)],
      words=[("w:colourful", "WHAT A DAY!", .5, .16, .62, "sun"), ("w:See", "SEE YOU SOON!", .5, .3, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("rainbowreef_eve", MRC, SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", hide=["tula"], cam2=(RT[0] - 60, 200, 1150), props=[SFE()],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .26, .18, .7, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Tula over a bright rainbow reef with little fish; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep24": {"place": "rainbowreef", "cam": (760, 580, 1300),
                "actors": [("turtle", 360, 570, .66, False, "")],
                "props": [(A.reeffish, 870, 720, 1.15)],
                "words": [("SO COLOURFUL!", 1240, 170, 120, "sun", -4)]},
}
