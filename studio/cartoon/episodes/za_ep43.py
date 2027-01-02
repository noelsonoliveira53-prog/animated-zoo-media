"""za_ep43 - Milo's Zoo Adventures: "Who Is Carrying the Baby Seahorses?" (cartoon adventure, the 3D music-and-sync process: "beat").
Ocean week: Tula the sea turtle and a little seahorse (new drawing, no voice) in the seagrass meadow.
A little seahorse with a big, round tummy holds on to the seagrass with his curly tail, and Tula wants to know what is inside.
Obstacle 1: is it a ball? Milo finds a beach ball on the waves: a ball is round, but it floats up on top of the water; the round tummy stays down
by the seagrass. Obstacle 2: is it a big snack? When Tula has a snack she munches; the seahorse is not eating at all, he just holds on and waits.
Obstacle 3: is it a bubble? Bubbles come up from the sand, float up and pop; the round tummy does not float up and does not pop. Low moment:
Tula is a little sad ("maybe I will never know"; never crying; Milo stays with her). Then Tula has her own idea: the seahorse is waiting, so she
will wait too, quietly, right next to him, and watch. The round tummy wiggles, and out swim five tiny baby seahorses: the seahorse is a daddy,
and the daddy carried the babies in his pouch. In the evening the babies float together in a little group by the seagrass. Tula SAYS the
rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped: nobody touches, chases or feeds the seahorse, the babies stay
together by the seagrass, Tula only watches. Milo is a little bird: he stands on his rock or flies above the waves, never under the water (as in
za_ep12/13/24/35). The children's copy-me moves are on the spot (wait quietly, curl a finger and hold on, stand tall and bob like a seahorse).

FACTS, read at the source on Dec 8 2026, about 7:45 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim;
the reader kept quotes under 125 characters):
 [NG]   National Geographic, Seahorses (nationalgeographic.com/animals/fish/facts/seahorses; loaded fully; modified Aug 13 2024):
   "During mating a female uses a tube called an "ovipositor" to place her eggs into the male's frontal "brood pouch.""
   "He then incubates, nourishes, and carries the young to term"   "he'll give birth to fully developed fry"
   "prehensile tails—used to grip holdfasts on the seafloor to avoid drifting"   "The oddly shaped and upright-swimming seahorse seems an unlikely fish."
 [NGK]  National Geographic Kids, Seahorse (kids.nationalgeographic.com/animals/seahorse/; loaded fully; the reader's stored copy of Dec 6 2026):
   "A female seahorse lays dozens, sometimes hundreds, of eggs in a pouch on the male seahorse's abdomen."
   "The tail can grasp objects, helpful when seahorses want to anchor themselves to vegetation."
   "Seahorses are tiny fishes that are named for the shape of their head, which looks like the head of a tiny horse."
   "swimming upright among seaweed and other plants"   "Seahorses use their dorsal fins (back fins) to propel slowly forward."
   "the dad pumps water through the pouch, releasing hundreds of fry, or baby seahorses"
   "The baby seahorses, each about the size of a jelly bean, find other baby seahorses and float together in small groups,"
 [NGKUK] National Geographic Kids UK/IE, Seahorse facts (natgeokids.com/ie/discover/animals/sea-life/seahorse-facts/; the article read verbatim, the
   comments after it summarised): the same sentences as [NGK] on the pouch on the male's abdomen and the tail anchoring to vegetation;
   "Seahorses are tiny fish"; the eggs stay in the pouch "for up to 45 days".
 [IFAW] IFAW, Seahorses (ifaw.org/international/animals/seahorses; loaded fully, no date): "They use their prehensile tail to grip onto seagrasses
   and other plants to try and prevent this" (being swept away); "A seahorse is an unusual type of fish"; "They swim slowly, in an upright position."
   It puts the pouch "at the base of a male seahorse's tail ... on the front side of his body" (the others: frontal / abdomen).
 [EB]   EBSCO Research Starters, Seahorses (ebsco.com/research-starters/zoology/seahorses; loaded fully; 2023): "The male has a brood pouch on its abdomen
   in which the female deposits its eggs"; "Their tail permits them to anchor themselves by grasping vegetation or coral."; "they swim upright".
 Said as facts in the film (three fact boards, questions, recap): the daddy seahorse carries the eggs in a pouch on his tummy, and the babies come
 out of it [NG, NGK, NGKUK, EB]; a seahorse holds on to seagrass with its curly tail, so it does not drift away [IFAW, NG "to avoid drifting",
 NGK, EB]; a seahorse is a fish that swims standing up [NG, NGK, NGKUK, IFAW, EB]. The babies "float together, in a little group" [NGK].
 NOT said as facts: how many babies (the film shows five, a picture, never "a seahorse has five babies"), how long the eggs stay, how long the
 birth takes (the sources disagree), what seahorses eat, that the daddy looks after the babies afterwards (he does not: the film never says so;
 in the evening the babies float together near the seagrass and the daddy holds on to his own blade). The "snack" obstacle is Tula's guess:
 nothing is said about what seahorses or turtles eat. That the birth happens while Tula waits is the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts (kit.PT["turtle"])
import art_za_ep13 as A13        # the shore with Milo's little rock, think_bulb
import art_za_ep24 as A24        # the sandy sea, the rainbow reef, reef fish
import art_za_ep43 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .3; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-42."""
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

EP = {"id": "za_ep43", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Is Carrying the Baby Seahorses?", "thumb_text": "DADDY?!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is carrying the baby seahorses? A little seahorse with a big, round tummy is holding on to the seagrass, and Tula the sea "
                      "turtle wants to know what is inside. Is it a ball? A big snack? A bubble? Every guess is wrong... Then Tula has her very own "
                      "idea. A gentle ocean adventure for ages 2-6 about waiting and watching, with questions to answer, babies to count, moves to "
                      "copy and a little tune.\n"
                      "Kids see that a daddy seahorse carries the eggs in a pouch on his tummy, that a seahorse holds on to seagrass with its curly "
                      "tail, and that a seahorse is a fish that swims standing up.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Seahorses); National Geographic Kids (Seahorse; Seahorse facts); IFAW "
                      "(Seahorses); EBSCO Research Starters (Seahorses)."),
      "tags": ["seahorse", "seahorse for kids", "baby seahorses", "daddy seahorse", "seahorse cartoon", "sea turtle for kids", "ocean animals for kids",
               "sea animals for kids", "under the sea", "ocean story for kids", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GT = A.GRASS_TOP                                   # (1640, 250): Milo's rock in the seagrass meadow
ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
RT = A24.REEF_TOP                                  # (1640, 250): Milo's rock at the rainbow reef
WL = A12.WL
MR = lambda x=GT[0], y=GT[1], s=.5: ("milo", "milo", x, y, s)                       # Milo standing on a rock top
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y, s=.48, f=False: ("tula", "turtle", x, y, s, f)

DADX, SAND, DS = 1080, 905, .5                     # the daddy seahorse's seagrass blade: its foot on the sand, his scale
PX, PY = DADX + A.POUCH[0] * DS, SAND + A.POUCH[1] * DS          # the middle of his pouch in the picture (1068.5, 675.5)
STAGES = {
    "seagrass": [MR(), T(520, 660)],
    "shore": [MR(*ROCK), T(620, 640)],
    "rainbowreef": [MR(*RT), T(420, 600, .46)],
    "sandy_sea": [T(420, 660), MF(1500, 260)],
    "paper": [],
    "paper_blue": [],
    "paper_pink": [],
    "seagrass_eve": [MR(), T(620, 690)],
    "zoo_eve": [("milo", "milo", 1180, 440, .62, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TCL = lambda place, w=860, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
MC = lambda place, w=820, dx=-60, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)   # Milo on his rock
DCL = (DADX - 30, 690, 1000)                       # the daddy seahorse, close
DAD = lambda x=DADX, s=DS: prop("dad", A.seahorse, x, SAND, s)
BAB = lambda: prop("bab", A.babies, PX, PY, DS)
BALL = lambda x=720, s=.75: prop("ball", A.ball, x, WL, s)
BUB = lambda x, y=900, s=1.0: prop("bu", A.bubbles, x, y, s)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
FISHES = lambda x=700, y=520, s=.8: prop("rf", A24.reeffish, x, y, s)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
TBOB = lambda at, n=5, dy=16: ("to", at, "#{p}tula", {"y": "-=%d" % dy, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")


def SWAY(at, n=4): return ("to", at, "#{p}dad-sway", {"rotation": 3, "svgOrigin": "0 0", "duration": 1.1, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the seagrass sways, the seahorse holds on")
def HBOB(at, n=4): return ("to", at, "#{p}dad-hs", {"y": -12, "duration": .55, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the seahorse bobs")
def FIN(at, n=8): return ("to", at, "#{p}dad-fin", {"scaleX": .55, "transformOrigin": "0% 50%", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "his back fin flutters")
def BLINK(at, n=1): return ("fromto", at, "#{p}dad-lid", {"opacity": 0}, {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3}, "the seahorse blinks")
def WIGGLE(at, n=4): return ("to", at, "#{p}dad-pouch", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the round tummy wiggles")
def CALM(at=0.2): return [SWAY(at, 4), HBOB(at + .4, 4), FIN(at + 1.0, 6)]
def FLAT(at=0.02): return ("fromto", at, "#{p}dad-pouch", {"scale": .62, "transformOrigin": "50% 50%"}, {"scale": .62, "transformOrigin": "50% 50%", "duration": .05}, "")
def OUT(at, gap=.5, d=1.3):
    """the five babies swim out of the pouch, one after another, to BABY_AT; the pouch gets smaller."""
    out = [("to", at, "#{p}dad-pouch", {"scale": .62, "transformOrigin": "50% 50%", "duration": 2.0, "ease": "sine.inOut"}, "the pouch gets smaller")]
    for k, (dx, dy) in enumerate(A.BABY_AT):
        out.append(("fromto", f"{at}" if isinstance(at, str) else at, "#{p}bab-b%d" % k, {"x": 0, "y": 0, "opacity": 0, "scale": .3, "transformOrigin": "50% 50%"},
                    {"x": dx, "y": dy, "opacity": 1, "scale": 1, "duration": d, "delay": gap * k, "ease": "sine.out"}, "a baby seahorse swims out" if k == 0 else ""))
    return out
def BORN(at=0.02, dx=0, dy=0):
    """the babies already out, where OUT left them (+ dx, dy)."""
    return [("fromto", at, "#{p}bab-b%d" % k, {"x": x + dx, "y": y + dy, "opacity": 1}, {"x": x + dx, "y": y + dy, "opacity": 1, "duration": .05}, "") for k, (x, y) in enumerate(A.BABY_AT)]
def BBOB(at, n=4): return [("to", at, "#{p}bab-bb%d" % k, {"y": -16, "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "delay": .12 * k, "ease": "sine.inOut"}, "the babies bob" if k == 0 else "") for k in range(5)]
def BALLBOB(at, n=4): return ("to", at, "#{p}ball-in", {"y": -14, "rotation": 8, "transformOrigin": "50% 50%", "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ball bobs on the waves")
def RISE(at, n=2, h=520):
    return [("fromto", at, "#{p}bu-u%d" % k, {"y": 0, "opacity": 0}, {"y": -h - 40 * (k % 3), "opacity": 1, "duration": 2.4, "delay": .3 * k, "repeat": n - 1, "ease": "sine.in"}, "bubbles float up" if k == 0 else "") for k in range(5)]
def POP(at, y=-560): return [("fromto", at, "#{p}bu-pop", {"y": y, "opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1.2, "duration": .25, "yoyo": True, "repeat": 1}, "a bubble pops")]
def DART(at, n=2): return [("to", at, "#{p}rf-f%d" % k, {"x": (60 if k % 2 else -60), "y": (-20 if k % 3 else 20), "duration": .9, "yoyo": True, "repeat": 2 * n - 1, "delay": .1 * k, "ease": "sine.inOut"}, "little fish dart about" if k == 0 else "") for k in range(6)]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep42; score_za_ep43 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # curly tail, hold on tight, to the seagrass green (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # wait, and watch, quiet as can be (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Curly tail, hold on tight, to the seagrass green. A round, round tummy, what can it mean? Wait, and watch, quiet as can be. Baby seahorses, one, two, three!"
COUNT = ("One,", "two,", "three,", "four,", "five!")

GRASS = [MR(), T(520, 660)]
NEAR = [MR(), T(620, 690)]          # Tula waiting right next to the seahorse
EVE = [MR(), T(620, 690)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first frame: a seahorse with a big round tummy on the seagrass; the tune from frame one
    S("seagrass", (DADX - 20, 690, 1100), "Who is carrying the baby seahorses? Look! A little seahorse, with a big, round tummy! What is inside?", beat="hook", tag="hook: the round tummy",
      cam2=(DADX - 40, 690, 980), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [WIGGLE("w:round", 3), BLINK("w:inside?", 1)],
      words=[("w:carrying", "WHO?", .74, .24, .9, "sun"), ("w:round", "A ROUND TUMMY!", .3, .5, .5, "pill")]),
    S("seagrass", (DADX - 40, 690, 1000), "Is his tummy round, or flat?", q=True, beat="hook", tag="question: round or flat", pause=3.2,
      cam2=(DADX - 40, 690, 1250), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [("signs", "w:round,", ["ROUND", "FLAT"], 0, "wait:1.8"), WIGGLE("wait:0.8", 3)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tula wants to know what is inside
    S("seagrass", WIDE, "Hello, I'm Milo! This is my friend Tula, the sea turtle. And this is a little seahorse, holding on to the seagrass.", trans="cut", beat="goal", tag="Milo, Tula and the seahorse",
      cam2=(1000, 560, 1760), actors=GRASS, props=[DAD()],
      fx=CALM(0.2) + [("hop", "w:Milo!", "milo"), ("nod", "w:Tula,", "tula"), FLAP("w:Tula,", 5), TBOB("w:Tula,", 3), ("lookat", "w:seahorse,", "tula", 6)],
      words=[("w:Tula,", "TULA", .32, .36, .6, "pill"), ("w:holding", "HOLDING ON!", .6, .3, .56, "sun")]),
    S("seagrass", TCL("seagrass", 860, stage=GRASS), "His tummy is so round! What is in there? I want to find out!", who="tula", beat="goal", tag="Tula: I want to find out",
      actors=GRASS, hide=["milo"], fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), TBOB(0.2, 5), ("face", "w:want", "tula", "happy"), ("nod", "w:find", "tula")],
      words=[("w:there?", "WHAT IS IN THERE?", .74, .22, .46, "sun"), ("w:find", "LET'S FIND OUT!", .74, .36, .5, "pill")]),
    S("seagrass", DCL, "Look at his curly tail. It holds on to the seagrass, round, and round!", beat="goal", tag="the curly tail holds on",
      cam2=(DADX - 10, 760, 860), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [("to", "w:curly", "#{p}dad-tail", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the curly tail pulses")],
      words=[("w:curly", "CURLY TAIL!", .3, .5, .6, "sun"), ("w:round,", "ROUND AND ROUND!", .3, .64, .44, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: a ball? A ball floats up on top of the water; the round tummy stays down
    S("shore", WIDE, "Maybe there is a ball in his tummy! Look, Milo found a ball, floating on the waves.", trans="cut", beat="obstacle1", tag="a ball?",
      cam2=(900, 500, 1700), actors=[MR(*ROCK), T(520, 680)], props=[BALL(1000)],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 9), SWIM(0.3, 160, 3.0), ("hop", "w:Milo", "milo"), ("lookat", "w:ball,", "tula", -10), BALLBOB(0.1, 6)],
      words=[("w:ball", "A BALL?", .34, .34, .66, "sun"), ("w:floating", "BOB, BOB!", .52, .44, .5, "pill")]),
    S("shore", (1000, 380, 1200), "A ball is round. But a ball floats up, on top of the water. Bob, bob!", beat="obstacle1", tag="the ball floats on top",
      cam2=(1000, 400, 1060), actors=[MR(*ROCK), T(680, 680)], hide=["tula", "milo"], props=[BALL(1000)],
      fx=[BALLBOB(0.1, 7)],
      words=[("w:round.", "ROUND", .3, .34, .6, "pill"), ("w:top", "ON TOP!", .74, .3, .8, "sun")]),
    S("seagrass", DCL, "But his round tummy stays down here, by the seagrass. It is not a ball.", trans="cut", beat="obstacle1", tag="the tummy stays down: not a ball",
      cam2=(DADX - 30, 700, 900), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [WIGGLE("w:down", 2), BLINK("w:not", 1)],
      words=[("w:down", "DOWN HERE!", .3, .44, .6, "sun"), ("w:not", "NOT A BALL!", .3, .58, .56, "pill")]),
    S("shore", (1000, 360, 1200), "Where does the ball float? On top of the water, or at the bottom?", q=True, beat="obstacle1", tag="question: top or bottom", pause=3.2,
      cam2=(1000, 380, 1500), actors=[MR(*ROCK), T(520, 680)], hide=["tula", "milo"], props=[BALL(1000)],
      fx=[("signs", "w:On", ["TOP", "BOTTOM"], 0, "wait:1.8"), BALLBOB(0.1, 8)]),
    # ------------------------------------------------------------ OBSTACLE 2: a big snack? Tula munches when she has a snack; the seahorse is not eating, he just holds on and waits
    S("rainbowreef", WIDE, "Maybe he ate a big snack, and his tummy is full! Tula swims to the rainbow reef, to think.", trans="cut", beat="obstacle2", tag="a big snack?",
      cam2=(900, 580, 1700), actors=[MR(*RT), T(240, 600, .46)], props=[FISHES(980, 520, .8)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 13), SWIM(0.3, 360, 4.0), ("hop", "w:snack,", "milo")] + DART(0.4, 3),
      words=[("w:snack,", "A BIG SNACK?", .56, .24, .58, "sun"), ("w:full!", "FULL?", .56, .38, .7, "pill")]),
    S("rainbowreef", TCL("rainbowreef", 860, stage=[T(600, 600, .46)]), "When I have a snack, I munch! Munch, munch, munch!", who="tula", beat="obstacle2", tag="Tula: munch, munch",
      actors=[MR(*RT), T(600, 600, .46)], hide=["milo"], fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 7), ("nod", "w:Munch,:1", "tula"), ("nod", "w:Munch,:2", "tula"), ("nod", "w:munch!:2", "tula")],
      words=[("w:Munch,:1", "MUNCH,", .76, .22, .6, "sun"), ("w:Munch,:2", "MUNCH!", .76, .36, .6, "pill")]),
    S("seagrass", DCL, "But the seahorse is not munching at all. He just holds on, and waits. It is not a snack.", trans="cut", beat="obstacle2", tag="not munching: he waits",
      cam2=(DADX - 30, 700, 900), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [BLINK("w:munching", 1), BLINK("w:waits.", 1)],
      words=[("w:waits.", "HE WAITS...", .3, .44, .6, "sun"), ("w:not:2", "NOT A SNACK!", .3, .58, .52, "pill")]),
    S("seagrass", (DADX - 60, 690, 1100), "Is the seahorse eating, or waiting?", q=True, beat="obstacle2", tag="question: eating or waiting", pause=3.2,
      cam2=(DADX - 60, 690, 1350), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [("signs", "w:eating,", ["EATING", "WAITING"], 1, "wait:1.8"), BLINK("wait:1.0", 1)]),
    # ------------------------------------------------------------ OBSTACLE 3: a bubble? Bubbles float up and pop; the round tummy does not float up and does not pop
    S("sandy_sea", WIDE, "Maybe it is a big bubble! Look, little bubbles come up from the sand.", trans="cut", beat="obstacle3", tag="a bubble?",
      cam2=(1000, 560, 1700), actors=[T(380, 660), MF(1500, 260)], props=[BUB(1100, 900, 1.8)],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 9), SWIM(0.3, 220, 3.0), ("lookat", "w:bubbles", "tula", -6), ("fly", "w:bubble!", "milo", 1300, 280, 1.8)] + RISE("w:Look,", 2, 300),
      words=[("w:bubble!", "A BUBBLE?", .56, .24, .62, "sun"), ("w:sand.", "BUBBLES!", .78, .44, .56, "pill")]),
    S("sandy_sea", (1100, 560, 1300), "A bubble floats up, up, up, and goes, pop!", beat="obstacle3", tag="up, up, pop!",
      cam2=(1100, 520, 1200), actors=[T(600, 660), MF(1500, 260)], hide=["tula", "milo"], props=[BUB(1100, 900, 1.8)],
      fx=RISE(0.1, 1, 300) + POP("w:pop!", -330),
      words=[("w:up,:1", "UP, UP!", .74, .3, .66, "sun"), ("w:pop!", "POP!", .74, .46, .9, "pill")]),
    S("seagrass", DCL, "But his round tummy does not float up. And it does not pop. It is not a bubble.", trans="cut", beat="obstacle3", tag="no pop: not a bubble",
      cam2=(DADX - 30, 700, 900), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [WIGGLE("w:pop.", 2), BLINK("w:bubble.", 1)],
      words=[("w:pop.", "NO POP!", .3, .44, .7, "sun"), ("w:bubble.", "NOT A BUBBLE!", .3, .58, .5, "pill")]),
    S("sandy_sea", (1100, 600, 1250), "Which way does a bubble go? Up, or down?", q=True, beat="obstacle3", tag="question: up or down", pause=3.2,
      cam2=(1100, 600, 1530), actors=[T(420, 660), MF(1500, 260)], hide=["tula", "milo"], props=[BUB(1100, 900, 1.8)],
      fx=[("signs", "w:Up,", ["UP", "DOWN"], 0, "wait:1.8")] + RISE("wait:0.4", 2, 300)),
    # ------------------------------------------------------------ LOW MOMENT: Tula a little sad (gentle: nobody cries, Milo stays)
    S("seagrass", (700, 520, 1500), "Not a ball. Not a snack. Not a bubble. Tula feels a little sad.", trans="cut", beat="low", tag="Tula a little sad",
      cam2=(680, 540, 1340), actors=GRASS, props=[DAD()],
      fx=[("face", 0.02, "tula", "sad"), FLAP(0.2, 3, .7), ("lookat", "w:sad.", "tula", 10)] + CALM(0.2),
      words=[("w:ball.", "NOT A BALL", .4, .2, .44, "pill"), ("w:snack.", "NOT A SNACK", .4, .28, .44, "pill"), ("w:bubble.", "NOT A BUBBLE", .4, .36, .44, "pill")]),
    S("seagrass", TCL("seagrass", 820, stage=GRASS), "Maybe I will never know what is in there.", who="tula", beat="low", tag="Tula: maybe never",
      actors=GRASS, hide=["milo"], fx=[("face", 0.02, "tula", "sad"), FLAP(0.2, 3, .7), ("lookat", "w:Maybe", "tula", 10)],
      words=[("w:never", "MAYBE NOT...", .76, .24, .6, "pill")]),
    S("seagrass", MC("seagrass", stage=GRASS), "It's okay, Tula. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      actors=GRASS, hide=["tula"], props=[DAD()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:right", "milo"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .36, .3, .56, "sun"), ("w:think,", "LET'S THINK!", .36, .44, .56, "pill")]),
    S("seagrass", (700, 600, 1250), "How does Tula feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(700, 600, 1530), actors=GRASS, hide=["milo"],
      fx=[("face", 0.02, "tula", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), FLAP("wait:0.6", 5, .6)]),
    # ------------------------------------------------------------ SOLUTION: Tula's own idea: wait quietly next to him, and watch
    S("seagrass", TCL("seagrass", 900, stage=GRASS), "I know! The seahorse is waiting. So I will wait too, very quietly, right next to him. And I will watch!", who="tula", beat="solution", tag="Tula's idea: wait and watch",
      actors=GRASS, hide=["milo"], props=[BULB(680, 400)],
      fx=[("face", 0.02, "tula", "wow"), ("show", "w:know!", "bulb"), ("face", "w:waiting.", "tula", "happy"), ("nod", "w:quietly,", "tula"), ("nod", "w:watch!", "tula"), FLAP(0.2, 9)],
      words=[("w:waiting.", "HE WAITS!", .78, .2, .6, "sun"), ("w:watch!", "WAIT AND WATCH!", .78, .34, .44, "pill")]),
    S("seagrass", WIDE, "So Tula floats down, next to the seahorse. She keeps very quiet. And she waits, and watches.", trans="cut", beat="solution", tag="Tula waits next to him",
      cam2=(1000, 600, 1600), actors=GRASS, props=[DAD()],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9, .6), SWIM(0.3, 100, 4.2, 30), ("lookat", "w:watches.", "tula", 4)] + CALM(0.2),
      words=[("w:quiet.", "SHH...", .5, .2, .7, "pill"), ("w:waits,", "WAIT...", .5, .3, .7, "sun")]),
    S("seagrass", (880, 600, 1200), "Can you wait quietly, like Tula? Shh! Hands in your lap.", q=True, beat="solution", tag="copy me: wait quietly", pause=3.0,
      cam2=(880, 600, 1480), actors=NEAR, hide=["milo"], props=[DAD()],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 5, .7), BLINK("wait:1.0", 1)] + CALM(0.2),
      words=[("w:Shh!", "SHH!", .4, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .72, .2, .6, "pill")]),
    S("seagrass", DCL, "Then, the round tummy wiggles. Wiggle, wiggle!", beat="solution", tag="the tummy wiggles",
      cam2=(DADX - 30, 690, 860), hide=["milo", "tula"], props=[DAD()],
      fx=CALM(0.1) + [WIGGLE("w:wiggles.", 4), WIGGLE("w:Wiggle,", 4), FIN("w:Wiggle,", 8)],
      words=[("w:wiggles.", "WIGGLE!", .3, .44, .8, "sun"), ("w:wiggle!", "WIGGLE!", .3, .6, .7, "pill")]),
    S("seagrass", (DADX - 140, 640, 1150), "And out swim tiny baby seahorses! One, two, three, four, five!", q=True, beat="solution", tag="count: five babies", pause=1.0,
      cam2=(DADX - 140, 640, 1300), hide=["milo", "tula"], props=[DAD(), BAB()],
      fx=CALM(0.1) + OUT("w:out", .45) + BBOB("w:One,", 4),
      words=[("w:tiny", "BABIES!", .78, .24, .7, "sun")] + [(f"w:{w}", str(k + 1), .3 + k * .1, .78, .7, "sun") for k, w in enumerate(COUNT)]),
    S("seagrass", TCL("seagrass", 1100, dx=170, dy=-40, stage=NEAR), "Baby seahorses! They were in his tummy!", who="tula", beat="solution", tag="Tula: baby seahorses!",
      actors=NEAR, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "wow"), ("hop", "w:Baby", "tula"), ("face", "w:tummy!", "tula", "happy"), FLAP(0.2, 9)] + BBOB(0.2, 5) + CALM(0.2),
      words=[("w:Baby", "BABIES!", .3, .2, .7, "sun"), ("w:tummy!", "IN HIS TUMMY!", .3, .3, .5, "pill")]),
    S("seagrass", MC("seagrass", stage=NEAR), "Tula, he is a daddy! The daddy seahorse carried the babies, in his pouch!", beat="solution", tag="Milo: he is a daddy",
      actors=NEAR, hide=["tula"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "milo", "wow"), ("hop", "w:daddy!", "milo"), ("face", "w:carried", "milo", "happy"), ("hop", "w:pouch!", "milo")],
      words=[("w:daddy!", "A DADDY!", .36, .3, .66, "sun"), ("w:pouch!", "IN HIS POUCH!", .36, .44, .5, "pill")]),
    S("seagrass", (DADX - 140, 620, 1200), "Who carried the baby seahorses? The daddy, or a crab?", q=True, beat="solution", tag="question: daddy or crab", pause=3.2,
      cam2=(DADX - 140, 620, 1470), hide=["milo", "tula"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT()] + CALM(0.1) + BBOB(0.3, 7) + [("signs", "w:daddy,", ["DADDY", "CRAB"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1700), "A daddy seahorse has a pouch, on his tummy. The eggs stay in his pouch, and then, out come the babies!", trans="cut", beat="fact", tag="fact: the daddy's pouch",
      cam2=(900, 540, 1560), props=[prop("dad", A.seahorse, 1180, 960, .75), prop("bab", A.babies, 1180 + A.POUCH[0] * .75, 960 + A.POUCH[1] * .75, .75)],
      fx=[("to", "w:pouch,", "#{p}dad-pouch", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the pouch pulses"),
          FIN(0.3, 6)] + OUT("w:out", .3, 1.0),
      words=[("w:pouch,", "A POUCH!", .3, .3, .7, "sun"), ("w:babies!", "BABIES!", .3, .46, .6, "pill")]),
    S("paper_blue", (960, 600, 1500), "Where does the daddy keep the eggs? In his pouch, or in a shell?", q=True, beat="fact", tag="question: pouch or shell", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("dad", A.seahorse, 1000, 980, .6)],
      fx=[("signs", "w:pouch,", ["POUCH", "SHELL"], 0, "wait:1.8"), WIGGLE("w:keep", 6), FIN(0.4, 8)]),
    S("paper", (960, 540, 1700), "A seahorse holds on to seagrass, with its curly tail. Then it does not drift away!", beat="fact", tag="fact: the curly tail holds on",
      cam2=(960, 540, 1560), props=[prop("sb", A.seagrassboard, 1040, 560, 1.0)],
      fx=[("to", "w:curly", "#{p}sb-ring", {"opacity": 1, "duration": .3}, "a ring round the curly tail"),
          ("to", "w:curly", "#{p}sb-ring", {"rotation": 60, "transformOrigin": "50% 50%", "duration": 4.0, "ease": "none"}, ""),
          ("to", "w:away!", "#{p}sb", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the board pulses")],
      words=[("w:curly", "CURLY TAIL!", .7, .26, .66, "sun"), ("w:away!", "HOLD ON!", .7, .42, .66, "pill")]),
    S("paper", (960, 560, 1500), "What does a seahorse hold on with? Its tail, or its nose?", q=True, beat="fact", tag="question: tail or nose", pause=3.2,
      cam2=(960, 560, 1850), props=[prop("sb", A.seagrassboard, 1000, 700, .8)],
      fx=[("signs", "w:tail,", ["TAIL", "NOSE"], 0, "wait:1.8"), ("to", "wait:0.4", "#{p}sb", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 7}, "the board pulses")]),
    S("paper", (960, 560, 1300), "Can you curl your finger, like a curly tail? Hold on tight!", q=True, beat="fact", tag="copy me: curl and hold on", pause=3.0,
      cam2=(960, 560, 1600), props=[prop("sb", A.seagrassboard, 1060, 600, .9)],
      fx=[("to", "w:curl", "#{p}sb-ring", {"opacity": 1, "duration": .3}, "a ring round the tail"), ("to", "w:tight!", "#{p}sb", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the tail squeezes")],
      words=[("w:curl", "CURL!", .3, .3, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .46, .6, "pill")]),
    S("paper_pink", (960, 540, 1700), "A seahorse is a fish! A fish that swims standing up, tall.", beat="fact", tag="fact: a seahorse is a fish",
      cam2=(960, 550, 1560), props=[prop("fc", A.fishcard, 960, 520, 1.1)],
      fx=[("to", "w:fish!", "#{p}fc-sh", {"y": "-=20", "duration": .3, "yoyo": True, "repeat": 3}, "the seahorse hops"),
          ("to", "w:fish:2", "#{p}fc-fi", {"y": "-=20", "duration": .3, "yoyo": True, "repeat": 3}, "the fish hops"),
          ("to", "w:standing", "#{p}fc-sh", {"y": "-=30", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the seahorse bobs up tall")],
      words=[("w:fish!", "A FISH!", .5, .2, .7, "sun"), ("w:standing", "STANDING UP!", .5, .3, .5, "pill")]),
    S("paper_pink", (960, 560, 1500), "Is a seahorse a fish, or a bird?", q=True, beat="fact", tag="question: fish or bird", pause=3.2,
      cam2=(960, 560, 1850), props=[prop("fc", A.fishcard, 960, 560, .85)],
      fx=[("signs", "w:fish,", ["FISH", "BIRD"], 0, "wait:1.8"), ("to", "wait:0.4", "#{p}fc-sh", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the seahorse bobs")]),
    S("seagrass", (880, 600, 1300), "Can you stand up tall, and bob, like a seahorse? Bob, bob, bob!", q=True, beat="fact", tag="copy me: bob like a seahorse", pause=3.0,
      cam2=(880, 600, 1600), actors=NEAR, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), FLAP(0.2, 9), TBOB("w:bob,", 5)] + CALM(0.1) + BBOB("w:Bob,", 6),
      words=[("w:Bob,", "BOB, BOB!", .4, .2, .62, "sun"), ("wait:0.4", "YOUR TURN!", .74, .2, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the evening; the babies float together; the rhyme and the tune
    S("seagrass_eve", WIDE, "In the evening, the tiny babies float together, in a little group, by the seagrass.", trans="cut", beat="ending", tag="the evening: the babies together",
      cam2=(1000, 580, 1700), actors=EVE, props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), FLAP(0.2, 9, .6), ("hop", "w:together,", "milo")] + CALM(0.2) + BBOB(0.3, 6),
      words=[("w:together,", "TOGETHER!", .56, .26, .62, "sun"), ("w:group,", "A LITTLE GROUP", .56, .4, .5, "pill")]),
    S("seagrass_eve", TCL("seagrass_eve", 1100, dx=170, dy=-40, stage=EVE), "Hooray! Now I know what was in his tummy! Waiting, and watching, was the best way!", who="tula", beat="ending", tag="Tula: now I know",
      actors=EVE, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), ("hop", "w:Hooray!", "tula"), FLAP(0.2, 11), ("nod", "w:best", "tula")],
      words=[("w:Hooray!", "HOORAY!", .3, .2, .7, "sun"), ("w:best", "THE BEST WAY!", .3, .3, .52, "pill")]),
    S("seagrass_eve", TCL("seagrass_eve", 1200, dx=120, dy=-50, stage=EVE), RHYME, who="tula", beat="ending", tag="the seahorse rhyme",
      actors=EVE, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAP(0.2, 15), ("face", 0.02, "tula", "happy"), ("nod", "w:tight,", "tula"), ("nod", "w:mean?", "tula"), ("hop", "w:Wait,", "tula"), ("hop", "w:three!", "tula")] + BBOB("w:Baby", 3),
      words=[("w:tight,", "HOLD ON TIGHT!", .3, .2, .46, "pill"), ("w:Wait,", "WAIT AND WATCH!", .3, .28, .44, "pill"), ("w:Baby", "BABY SEAHORSES!", .3, .36, .44, "sun")]),
    S("seagrass_eve", (1000, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the seahorse tune", cam2=(1040, 440, 1500),
      actors=[MR(), T(620, 690)], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), ("fly", TB(1), "milo", 1300, 280, 2.0), FLAP(TB(1), 13), ("hop", TB(2), "tula"), ("fly", TB(6), "milo", 1640, 250, 2.0),
          ("nod", TB(8), "tula"), ("fly", TB(10), "milo", 1360, 280, 2.0), ("hop", TB(14), "tula")] + CALM(TB(0)) + BBOB(TB(0), 8)
         + [("word", TB(0), "HOLD ON TIGHT!", {"x": 860, "y": 380, "size": 52, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "WAIT AND WATCH...", {"x": 860, "y": 380, "size": 48, "cls": "pill", "hold": 2.6}),
            ("word", TB(12.5), "ONE, TWO, THREE!", {"x": 860, "y": 380, "size": 52, "cls": "sun", "hold": 2.2})]),
    S("seagrass_eve", MC("seagrass_eve", stage=EVE), "Tula, you waited, and you watched. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE, hide=["tula"], props=[DAD(), BAB()], fx=[*BORN(), FLAT(), ("face", 0.02, "milo", "happy"), ("hop", "w:waited,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .36, .3, .66, "sun")]),
    S("seagrass_eve", (860, 620, 1300), "Do you remember? Did Tula wait quietly, or did she shout?", q=True, beat="ending", tag="question: quiet or shout", pause=3.2,
      cam2=(860, 620, 1600), actors=EVE, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), ("signs", "w:quietly,", ["QUIET", "SHOUT"], 0, "wait:1.8"), FLAP("wait:0.6", 5)] + BBOB(0.3, 6)),
    S("paper", (960, 560, 1500), "And what does a seahorse hold on with? Its curly tail, or its ears?", q=True, beat="ending", tag="question: tail or ears", pause=3.2,
      cam2=(960, 560, 1850), props=[prop("sb", A.seagrassboard, 1000, 700, .8)],
      fx=[("signs", "w:curly", ["TAIL", "EARS"], 0, "wait:1.8"), ("to", "wait:0.4", "#{p}sb-ring", {"opacity": 1, "duration": .3}, "a ring round the tail")]),
    S("seagrass_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 580, 1700),
      actors=EVE, props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), FLAP(0.2, 15), ("hop", "w:mean?", "milo"), ("hop", "w:three!", "tula")] + CALM(0.2) + BBOB("w:Baby", 3),
      words=[("w:tight,", "HOLD ON TIGHT!", .32, .2, .46, "pill"), ("w:Wait,", "WAIT AND WATCH!", .32, .28, .44, "pill"), ("w:Baby", "BABY SEAHORSES!", .32, .36, .46, "sun")]),
    S("seagrass_eve", (1000, 620, 1600), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1020, 620, 1400),
      actors=EVE, hide=["milo"], props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), ("hop", 0.6, "tula"), FLAP(0.4, 5)] + CALM(0.1) + BBOB(0.3, 3),
      words=[(TB(3), "FIVE NEW FRIENDS!", .56, .22, .6, "sun")]),
    S("seagrass_eve", (1000, 460, 1500), "What a happy day in the seagrass, with five tiny new friends! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 470, 1700), actors=EVE, props=[DAD(), BAB()],
      fx=[*BORN(), FLAT(), ("face", 0.02, "tula", "happy"), ("hop", "w:happy", "tula"), ("hop", "w:See", "milo"), FLAP("w:See", 7)] + CALM(0.1) + BBOB(0.3, 6),
      words=[("w:friends!", "NEW FRIENDS!", .56, .22, .56, "sun"), ("w:See", "SEE YOU SOON!", .56, .34, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; a pull-out and two short flights
    S("zoo_eve", C("zoo_eve", "milo", "body", 760, 0, -40), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[("milo", "milo", 1180, 440, .62, False, True)],
      cam2=C("zoo_eve", "milo", "body", 1150, 0, -40),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep43:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: one seahorse with a big round tummy curled on green seagrass, Tula peeking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep43": {"place": "seagrass", "cam": (DADX - 60, 560, 1100),
                "actors": [("turtle", 620, 720, .5, False, "")],
                "props": [(A.seahorse, DADX + 60, SAND + 60, .78)],
                "words": [("DADDY?!", 560, 200, 170, "sun", -4)]},
}
