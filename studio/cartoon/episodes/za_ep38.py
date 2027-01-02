"""za_ep38 - Milo's Zoo Adventures: "Who Carries a House Across the Desert?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel and a desert tortoise.
A round, bumpy rock near Sandy's camp has moved since yesterday, and Sandy wants to know how. Obstacle 1: Sandy and Milo watch it, very
closely: it does not move. Obstacle 2: they walk round it: it is just a bumpy rock, with no face. Obstacle 3: they look away and back: it
has moved again, so it only moves when nobody looks; Sandy calls hello: nothing. Low moment: Sandy is a little sad ("maybe it does not want
me to see"; never crying; Milo stays with her). Then Sandy has her own idea: when they come close and stare, it stays still; so she will keep
very, very still herself, and quiet, and watch from a little way off. Four legs come out, then a head: the rock is a desert tortoise. It
walks slowly to its burrow under a sand hill, in the hot sun. In the cool evening it peeks out of its burrow door and nibbles a flower:
friends. Sandy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped: the tortoise is never touched,
picked up or followed into its burrow, Mama camel is at the camp; the children's copy-me moves are on the spot (curl up small, stand still,
walk slowly, dig with both hands). The tortoise has no voice: it peeks, walks, nods and nibbles.

FACTS, read at the source on Dec 7 2026, about 9:00 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NPS]  National Park Service, Organ Pipe Cactus National Monument, Turtles and Tortoises (nps.gov/orpi/learn/nature/turtles-tortoises.htm)
   "Turtles and tortoises have the ability to pull their face and legs into their shell if they feel threatened."
   "Turtles and tortoises have evolved to carry a two-in-one home and a coat of armor with them."
   "The shell, or carapace is thick and strong, providing the slow-moving tortoise protection from hungry predators."
   "This slow-moving tortoise beats the heat by retreating into its burrow ..." (the Sonoran Desert tortoise)
   "... the front legs and claws are scoop shaped to aid in digging."
 [ASDM] Arizona-Sonora Desert Museum, The Sonoran Desert Tortoise (desertmuseum.org/programs/tap_tortnathistory.php; the reader's stored copy)
   "When confronted by a predator, tortoises typically withdraw their head, feet, and tail ..."
   "Burrows and dens are also used by the desert tortoise as an aid in regulating body temperature."   "They dig with the front legs ..."
   "Native and introduced grasses comprise the bulk of the desert tortoise diet." ("spring and summer annual wildflowers, forbs and cactus fruit")
 [SDZ]  San Diego Zoo Wildlife Alliance, Desert tortoise (animals.sandiegozoo.org/animals/desert-tortoise)
   "... before the tortoise has a chance to retreat into its shell"
   "going into estivation (decreased physiological activity) in a burrow during the extreme heat of the summer"
   "A desert tortoise spends 95 percent of its life in a burrow."
   "A tortoise's front limbs work like shovels, with long, sturdy nails that are good for digging."
   "Desert tortoises are herbivores, dining on grasses, flowers, fruit, and cactus."
 [NGK]  National Geographic Kids, Desert tortoise (kids.nationalgeographic.com/animals/reptiles/facts/deserttortoise)
   "use their strong forearms and tough claws to dig underground burrows that shade them from the sun"
   "Desert tortoises live in the deserts of the southwestern United States and northwestern Mexico."   "Desert tortoises eat grasses and flowers."
 [NCZ]  North Carolina Zoo, Desert tortoise (nczoo.org/wildlife/animals/desert-tortoise)
   "Their wild counterparts use tunnels and burrows to escape temperature extremes and danger"
 Said as facts in the film (three fact boards, questions, recap): a tortoise can pull its head and legs into its shell; its shell is like a
 house it carries with it [NPS, ASDM, SDZ]; a desert tortoise digs a burrow with its strong front legs, which work like shovels [SDZ, NGK,
 NPS, ASDM]; in the hot sun it rests in its burrow, in the shade, where it is cool [NGK, SDZ, NPS, NCZ, ASDM]. Shown, said by Milo: a
 tortoise walks slowly [NPS "slow-moving"]; it nibbles a flower [NGK, SDZ].
 NOT said as facts: that it hides "when nobody is looking" or moves only then (that is the story's mystery: the film says it pulls in when
 someone comes close and stares, and comes out when all is still and quiet, which is the "if they feel threatened" of [NPS]), "95 percent",
 estivation, ages and sizes, how deep a burrow is. The hill, the camp, the old spot and the waiting are the story's.
 Not read (nothing taken from it): kids.sandiegozoo.org/animals/desert-tortoise (redirected to another site, not followed); the Living
 Desert page (its tortoise text was past the part the reader could load).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23 as A23         # sandflat, rocky, flower
import art_za_ep27 as A27         # hotdunes, cactusspot, dusk, saguaro
import art_za_ep33 as A33         # sand hills, the hill with a door, sand puffs
import art_za_ep38 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in)."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    lo = min([w[3] for w in ws if not str(w[0]).startswith("~")] or [1]); up = max(0, .2 - lo)     # the shot's words move down together, keeping their spacing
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

EP = {"id": "za_ep38", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Carries a House Across the Desert?", "thumb_text": "IT MOVED!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who carries a house across the desert? A round, bumpy rock near Sandy's camp was over there yesterday, and now it is here! "
                      "Sandy the baby camel and Milo watch it very closely, walk all the way round it and look away and back... and every time, "
                      "the rock just sits there, or moves when nobody is looking! Then Sandy has her very own idea. A gentle desert adventure for "
                      "ages 2-6 about being still and patient, with questions to answer, moves to copy, tracks to count and a little tune.\n"
                      "Kids see that a tortoise can pull its head and legs into its shell, a house it carries with it, that a desert tortoise digs "
                      "a burrow with its strong front legs, which work like shovels, and that it rests in its burrow, in the shade, when the sun "
                      "is hot.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Park Service, Organ Pipe Cactus National Monument (turtles and tortoises); "
                      "Arizona-Sonora Desert Museum (Sonoran Desert tortoise); San Diego Zoo Wildlife Alliance (desert tortoise); "
                      "National Geographic Kids (desert tortoise); North Carolina Zoo (desert tortoise)."),
      "tags": ["desert tortoise", "tortoise for kids", "tortoise shell", "turtle for kids", "baby camel", "camel for kids", "desert animals for kids",
               "desert for kids", "animal homes for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

GND = 935
SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
R1, R2, R3 = 1320, 1460, 1240          # where the "rock" sits: at the camp, then after it moved, then by the hill with the burrow
BH = 1500                              # the sand hill with the burrow door (door on its right flank, x BH+196 .. BH+384)
STAGES = {
    "hotdunes": [SA(700), MI(980, 420), MA(260, 905, .8, False)],
    "sandflat": [SA(520), MI(900, 420)],
    "cactusspot": [SA(420), MI(760, 420)],
    "rocky": [SA(520), MI(900, 420)],
    "dusk": [SA(460), MI(800, GND)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=820, dx=-40, dy=30, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
ROCK = lambda rx, w=900: (rx + 40, GND - 120, w)    # a close view of the tortoise / rock

# the tortoise is a prop (drawn in front of the actors): "tt" faces right, "tl" faces left (art_za_ep38)
TT = lambda x, s=.7, y=GND + 8: prop("tt", A.tortoise, x, y, s)
TL = lambda x, s=.7, y=GND + 8: prop("tl", A.tortoise_l, x, y, s)
def IN0(t="tt"):        # from the first frame: head and legs in, the shell down on the sand: a round, bumpy "rock"
    return [("fromto", 0.02, f"#{{p}}{t}-head", {"x": -130}, {"x": -130, "duration": .05}, ""),
            ("fromto", 0.02, f"#{{p}}{t}-legs", {"y": -40}, {"y": -40, "duration": .05}, ""),
            ("fromto", 0.02, f"#{{p}}{t}-tail", {"x": 50}, {"x": 50, "duration": .05}, ""),
            ("fromto", 0.02, f"#{{p}}{t}-drop", {"y": 16}, {"y": 16, "duration": .05}, "")]
def OUT(at, t="tt", d=1.2, what="four legs come out, then the head"):
    return [("to", at, f"#{{p}}{t}-legs", {"y": 0, "duration": d * .6, "ease": "sine.out"}, what),
            ("to", at, f"#{{p}}{t}-drop", {"y": 0, "duration": d * .6, "ease": "sine.out"}, ""),
            ("to", at, f"#{{p}}{t}-tail", {"x": 0, "duration": d * .6, "ease": "sine.out"}, ""),
            ("to", at, f"#{{p}}{t}-head", {"x": 0, "duration": d, "ease": "power1.inOut"}, "")]
def IN(at, t="tt", what="head and legs pop into the shell"):
    return [("to", at, f"#{{p}}{t}-head", {"x": -130, "duration": .3, "ease": "power2.in"}, what),
            ("to", at, f"#{{p}}{t}-legs", {"y": -40, "duration": .3, "ease": "power2.in"}, ""),
            ("to", at, f"#{{p}}{t}-drop", {"y": 16, "duration": .3, "ease": "power2.in"}, ""),
            ("to", at, f"#{{p}}{t}-tail", {"x": 50, "duration": .3, "ease": "power2.in"}, "")]
def CRAWL(at, dx, d, t="tt", what="the tortoise walks, slowly"):
    n = max(1, int(d / .5))
    return [("to", at, f"#{{p}}{t}-walk", {"x": f"+={dx}", "duration": d, "ease": "none"}, what),
            ("to", at, f"#{{p}}{t}-legs", {"y": -7, "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, ""),
            ("to", at, f"#{{p}}{t}-head", {"x": 6, "duration": .5, "yoyo": True, "repeat": n - 1, "ease": "sine.inOut"}, "")]
def NOD(at, t="tt", n=2):
    return [("to", at, f"#{{p}}{t}-head", {"rotation": 12, "svgOrigin": "90 -70", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the tortoise nods")]
def BLINK(at, t="tt"):
    return [("to", at, f"#{{p}}{t}-eye-lid", {"scaleY": 1, "transformOrigin": "50% 0%", "duration": .12, "yoyo": True, "repeat": 1}, "the tortoise blinks")]
def DIGLEG(at, n=4, t="tt"):
    return [("to", at, f"#{{p}}{t}-fl", {"rotation": -32, "svgOrigin": "86 -48", "duration": .2, "yoyo": True, "repeat": 4 * n - 1}, "the front leg digs like a shovel")]
def NIBBLE(at, t="tl", n=3):
    return [("to", at, f"#{{p}}{t}-head", {"rotation": 14, "svgOrigin": "90 -70", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "the tortoise nibbles the flower")]
WOB = lambda at, t="tt": ("to", at, f"#{{p}}{t}-walk", {"x": "+=10", "duration": .12, "yoyo": True, "repeat": 3}, "the rock wobbles a tiny bit")
HILL = lambda hx, tone="day": prop("hill", lambda q: A33.hill(q, tone), hx, GND + 26, 1.0)
DEN = lambda hx=BH, tone="day": prop("den", lambda q: A33.denhill(q, tone), hx, GND + 26, 1.0)
SAG = lambda x=1720: prop("sag", A27.saguaro, x, GND, .7)
SPOT = lambda x: prop("spot", A.oldspot, x, GND + 30, 1.0)
FLOWER = lambda x, y=GND + 4, s=.9: prop("fl", A23.flower, x, y, s)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
PUFF = lambda x, y, s=.6: prop("puff", A33.sandpuff, x, y, s)
LOOK = lambda at, a: ("lookat", at, "sandy", a)
def PUFFS(at, n=4):
    return [("fromto", 0.02, "#{p}puff", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
            ("to", at, "#{p}puff", {"opacity": 1, "duration": .1}, ""),
            ("fromto", at, "#{p}puff-a,#{p}puff-b,#{p}puff-c", {"x": 40, "y": 60, "scale": .5}, {"x": -30, "y": -30, "scale": 1.1, "duration": .35, "stagger": .1, "repeat": 2 * n - 1, "yoyo": True, "transformOrigin": "50% 50%"}, "sand flies as the tortoise digs")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there; score_za_ep38 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # still, still, still as a stone (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # slow, slow, step by step (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Still, still, still as a stone. A tortoise carries a shell, for a home. Slow, slow, step by step. Into the burrow, time for a rest!"

CAMP_ROCK = [SA(640), MI(900, 420), MA(260, 905, .8, False)]
DUSK3 = [SA(460), MI(800, GND)]
DH, DT = 1420, 1700                     # the dusk hill with its door (1616-1804) and the tortoise at the door, facing left

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: a round "rock" that has moved
    S("hotdunes", (1000, 740, 1400), "Who carries a house across the desert? Look! This round, bumpy rock was over there. Now, it is here!", beat="hook", tag="hook: the rock that moved",
      cam2=(1060, 760, 1300), hide=["sandy", "mama"], actors=[MI(240, 420)], props=[SPOT(640), TT(R1)],
      fx=IN0() + [WOB("w:Look!"), ("to", "w:there.", "#{p}spot", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the old spot in the sand pulses"),
                  WOB("w:here!"), ("fly", 0.4, "milo", 1000, 360, 3.4), ("fly", "w:there.", "milo", 1800, 300, 2.0)],
      words=[("w:house", "A HOUSE?", .62, .24, .66, "sun"), ("w:there.", "WAS HERE...", .3, .58, .56, "pill"), ("w:here!", "NOW HERE!", .76, .38, .6, "pill")]),
    S("hotdunes", ROCK(R1, 860), "Can a rock walk, all by itself? Yes, or no?", q=True, beat="hook", tag="question: can a rock walk", pause=3.2,
      cam2=ROCK(R1, 1100), hide=["sandy", "mama", "milo"], props=[TT(R1)],
      fx=IN0() + [("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), WOB("wait:0.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Sandy wants to know how the rock moved
    S("hotdunes", WIDE, "Hello, I'm Milo! This is Sandy, the baby camel, and this is her camp, with Mama.", trans="cut", beat="goal", tag="Sandy's camp",
      cam2=(960, 560, 1800), actors=CAMP_ROCK, props=[SPOT(R1 - 680), TT(R1)],
      fx=IN0() + [("hop", "w:Milo!", "milo"), ("hop", "w:Sandy,", "sandy"), ("nod", "w:Mama.", "mama"), ("fly", "w:camp,", "milo", 1060, 330, 1.6)],
      words=[("w:Sandy,", "SANDY", .5, .5, .6, "pill"), ("w:Mama.", "MAMA", .14, .2, .6, "pill")]),
    S("hotdunes", SC("hotdunes", 860, stage=CAMP_ROCK), "That rock moved! But rocks can't walk. How did it move? I want to find out!", who="sandy", beat="goal", tag="Sandy: I want to find out",
      actors=CAMP_ROCK, hide=["milo", "mama"], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:rock", 8), ("face", "w:want", "sandy", "happy"), ("hop", "w:find", "sandy")],
      words=[("w:How", "HOW?", .24, .2, .8, "sun"), ("w:find", "LET'S FIND OUT!", .24, .36, .52, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: they watch it, very closely: it does not move
    S("hotdunes", (1080, 700, 1300), "Sandy and Milo come close, and they watch the rock, very closely. Watch, watch, watch.", beat="obstacle1", tag="watching the rock closely",
      cam2=(1100, 700, 1160), hide=["mama", "milo"], actors=[SA(560)], props=[TT(R1)],
      fx=IN0() + [("walk", 0.3, "sandy", 300, 3.2), LOOK("w:Watch,", 14), ("face", "w:closely.", "sandy", "wow")],
      words=[("w:closely.", "VERY CLOSE!", .74, .24, .6, "sun"), ("w:Watch,", "WATCH, WATCH...", .74, .38, .56, "pill")]),
    S("hotdunes", ROCK(R1, 900), "But the rock does not move. Not one little bit.", beat="obstacle1", tag="the rock does not move",
      cam2=ROCK(R1, 820), hide=["sandy", "milo", "mama"], props=[TT(R1)], fx=IN0(),
      words=[("w:not", "NOT ONE BIT!", .24, .2, .6, "pill")]),
    S("hotdunes", (1080, 760, 1300), "Look! Little tracks, in the sand, from the old spot to the rock. Let's count them! One, two, three, four, five, six!", q=True, beat="obstacle1", tag="count the tracks", pause=1.0,
      cam2=(1080, 760, 1500), hide=["sandy", "milo", "mama"], props=[SPOT(560), prop("tr", A.tracks, 700, GND + 30, 1.0), TT(R1)],
      fx=IN0() + [("fromto", 0.02, "#{p}tr-f0,#{p}tr-f1,#{p}tr-f2,#{p}tr-f3,#{p}tr-f4,#{p}tr-f5", {"opacity": .25}, {"opacity": .25, "duration": .1}, "")]
         + [("to", f"w:{w}", f"#{{p}}tr-f{k}", {"opacity": 1, "scale": 1.25, "transformOrigin": "50% 50%", "duration": .25}, "a track lights up" if k == 0 else "")
            for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))],
      words=[(f"w:{w}", str(k + 1), .1 + k * .1, .36, .8, "sun") for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))]),
    S("hotdunes", (1100, 720, 1300), "Is the rock moving now? Yes, or no?", q=True, beat="obstacle1", tag="question: moving now", pause=3.2,
      cam2=(1100, 720, 1600), hide=["mama"], actors=[SA(560), MI(1180, 680)], props=[TT(R1)],
      fx=IN0() + [("face", 0.02, "sandy", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ OBSTACLE 2: they walk all the way round it: just a bumpy rock, no face
    S("sandflat", WIDE, "The next morning, the rock is out on the sand! So Sandy and Milo walk all the way round it. Round, and round.", trans="cut", beat="obstacle2", tag="walking round the rock",
      cam2=(1040, 560, 1760), actors=[SA(200), MI(1000, 640)], props=[TT(R2)],
      fx=IN0() + [("walk", "w:Sandy", "sandy", 520, 4.0), ("fly", "w:walk", "milo", 1700, 700, 2.2), ("fly", "w:Round,", "milo", 1300, 660, 2.0), LOOK("w:rock", 10)],
      words=[("w:sand!", "IT MOVED AGAIN!", .36, .22, .56, "sun"), ("w:Round,", "ROUND AND ROUND", .36, .34, .5, "pill")]),
    S("sandflat", ROCK(R2, 900), "It is round, and bumpy, and brown. But there is no face. And no feet!", beat="obstacle2", tag="no face, no feet",
      cam2=ROCK(R2, 820), hide=["sandy", "milo"], props=[TT(R2)], fx=IN0(),
      words=[("w:bumpy,", "BUMPY!", .22, .16, .7, "sun"), ("w:face.", "NO FACE?", .22, .32, .62, "pill"), ("w:feet!", "NO FEET?", .78, .32, .62, "pill")]),
    S("sandflat", (760, 640, 1300), "Can you be round, like the rock? Curl up small, and hide your hands!", q=True, beat="obstacle2", tag="copy me: curl up small", pause=3.0,
      cam2=(760, 650, 1500), actors=[SA(560), MI(1060, 760)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:Curl", "#{p}milo-wl,#{p}milo-wr", {"y": 26, "duration": .4, "yoyo": True, "repeat": 5}, "Milo tucks his wings in"),
          ("nod", "w:hide", "sandy"), ("hop", "wait:0.6", "milo"), ("nod", "wait:1.6", "sandy")],
      words=[("w:small,", "CURL UP!", .24, .16, .7, "sun"), ("wait:0.4", "YOUR TURN!", .24, .32, .66, "pill")]),
    S("sandflat", ROCK(R2, 900), "Does this rock have a face? Yes, or no?", q=True, beat="obstacle2", tag="question: a face", pause=3.2,
      cam2=ROCK(R2, 1100), hide=["sandy", "milo"], props=[TT(R2)], fx=IN0() + [("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: they look away and back: it has moved again; Sandy calls hello: nothing
    S("cactusspot", WIDE, "Then, by the tall cactus, there is the rock again! Sandy and Milo look away, for a moment.", trans="cut", beat="obstacle3", tag="the rock by the cactus",
      cam2=(1000, 560, 1780), actors=[SA(420), MI(300, 430)], props=[SAG(), TT(1260)],
      fx=IN0() + [("walk", 0.3, "sandy", 160, 2.4), ("face", "w:rock", "sandy", "wow"), LOOK("w:away,", -14), ("fly", "w:away,", "milo", 330, 520, 1.4)],
      words=[("w:cactus,", "TALL CACTUS", .6, .22, .5, "pill"), ("w:away,", "LOOK AWAY...", .6, .36, .56, "sun")]),
    S("cactusspot", (1080, 680, 1300), "And when they look back, the rock has moved! It is closer to the cactus!", beat="obstacle3", tag="it moved when they looked away",
      cam2=(1100, 680, 1160), hide=["milo"], actors=[SA(580)], props=[SAG(), TT(1440)],
      fx=IN0() + [("face", 0.02, "sandy", "happy"), LOOK(0.02, -14), LOOK("w:back,", 10), ("face", "w:moved!", "sandy", "wow"), ("hop", "w:moved!", "sandy"), WOB("w:closer")],
      words=[("w:moved!", "IT MOVED!", .76, .16, .7, "sun"), ("w:closer", "CLOSER!", .76, .32, .6, "pill")]),
    S("cactusspot", SC("cactusspot", 820, stage=[SA(580)]), "Hello, rock! Are you somebody? Please say hello!", who="sandy", beat="obstacle3", tag="Sandy calls hello",
      actors=[SA(580)], hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hello,", "sandy"), LOOK("w:somebody?", 8), ("hop", "w:Please", "sandy")],
      words=[("w:Hello,", "HELLO!", .24, .2, .8, "sun"), ("w:somebody?", "ARE YOU SOMEBODY?", .24, .36, .44, "pill")]),
    S("cactusspot", ROCK(1440, 900), "But the rock is still, and quiet. Nobody says hello.", beat="obstacle3", tag="nobody says hello",
      cam2=ROCK(1440, 820), hide=["sandy", "milo"], props=[TT(1440)], fx=IN0(),
      words=[("w:quiet.", "QUIET...", .24, .2, .7, "pill")]),
    S("cactusspot", (1000, 640, 1400), "When does the rock move? When they look, or when they look away?", q=True, beat="obstacle3", tag="question: look or look away", pause=3.2,
      cam2=(1000, 650, 1700), actors=[SA(580), MI(1110, 660)], props=[SAG(), TT(1440)],
      fx=IN0() + [("face", 0.02, "sandy", "wow"), ("signs", "w:look,", ["LOOK", "LOOK AWAY"], 1, "wait:1.8"), LOOK("wait:1.0", -12), LOOK("wait:1.8", 8)]),
    # ------------------------------------------------------------ LOW MOMENT: Sandy a little sad (gentle: nobody cries, Milo stays)
    S("rocky", (800, 640, 1400), "Watching, walking round, and calling hello. Every time, the rock stays still. Sandy feels a little sad.", trans="cut", beat="low", tag="Sandy a little sad",
      cam2=(820, 650, 1280), actors=[SA(520), MI(1000, 640)], props=[TT(1300)],
      fx=IN0() + [("face", 0.02, "sandy", "sad"), LOOK("w:Watching,", 8), LOOK("w:hello.", -4), ("fly", "w:Every", "milo", 1010, 620, 1.6), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .36, .2, .62, "pill")]),
    S("rocky", SC("rocky", 800, stage=[SA(520)]), "Maybe the rock doesn't want me to see.", who="sandy", beat="low", tag="Sandy: maybe not",
      actors=[SA(520)], hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:see.", "MAYBE NOT...", .24, .2, .66, "pill")]),
    S("rocky", (860, 680, 1200), "It's okay, Sandy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 690, 1120), actors=[SA(520), MI(1040, 600)],
      fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1040, 840, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .74, .2, .62, "sun"), ("w:think,", "LET'S THINK!", .74, .31, .58, "pill")]),
    S("rocky", (740, 620, 1300), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 630, 1600), hide=["milo"], actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: keep very still and quiet, a little way off
    S("rocky", SC("rocky", 860, stage=[SA(520)]), "I know! When we come close and stare, the rock stays still. So I will stay back, and keep very, very still!", who="sandy", beat="solution", tag="Sandy's idea: keep still",
      actors=[SA(520)], hide=["milo"], props=[BULB(880, 500)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:still.", "sandy", "happy"), ("hop", "w:very,", "sandy")],
      words=[("w:back,", "STAY BACK", .24, .2, .66, "pill"), ("w:very,", "VERY STILL!", .24, .36, .62, "sun")]),
    S("rocky", WIDE, "So Sandy and Milo sit down, a little way off. They are as still as two rocks, and quiet.", beat="solution", tag="still as two rocks",
      cam2=(1000, 580, 1640), actors=[SA(420), MI(720, GND)], props=[DEN(), TT(R3)],
      fx=IN0() + [("face", 0.02, "sandy", "happy"), ("fly", 0.2, "milo", 720, GND, 1.4), LOOK("w:still", 6), ("nod", "w:quiet.", "sandy")],
      words=[("w:still", "STILL...", .3, .22, .7, "pill"), ("w:quiet.", "SHH!", .3, .36, .8, "sun")]),
    S("rocky", (740, 660, 1300), "Can you be still, like Sandy? Stand like a statue. Don't move!", q=True, beat="solution", tag="copy me: be still", pause=3.0,
      cam2=(740, 670, 1500), actors=[SA(520), MI(1000, GND)],
      fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:statue.", "sandy"), ("hop", "wait:1.8", "milo")],
      words=[("w:statue.", "LIKE A STATUE!", .76, .16, .56, "sun"), ("wait:0.4", "YOUR TURN!", .76, .32, .66, "pill")]),
    S("rocky", ROCK(R3, 820), "And then, out of the rock, come one, two, three, four little legs!", beat="solution", tag="four legs come out",
      cam2=ROCK(R3, 760), hide=["sandy", "milo"], props=[TT(R3)],
      fx=IN0() + [("to", "w:one,", "#{p}tt-legs", {"y": -26, "duration": .3}, "the legs come out a little"), ("to", "w:three,", "#{p}tt-legs", {"y": -12, "duration": .3}, ""),
                  ("to", "w:four", "#{p}tt-legs", {"y": 0, "duration": .4}, "four legs out"), ("to", "w:four", "#{p}tt-drop", {"y": 0, "duration": .4}, "the shell lifts up")],
      words=[("w:legs!", "LEGS!", .74, .2, .8, "sun"), ("w:one,", "1  2  3  4", .32, .2, .56, "pill")]),
    S("rocky", ROCK(R3, 820), "And a head, with two bright eyes! It's not a rock. It's a tortoise!", beat="solution", tag="the head comes out: a tortoise",
      cam2=ROCK(R3, 700), hide=["sandy", "milo"], props=[TT(R3)],
      fx=[("fromto", 0.02, "#{p}tt-head", {"x": -130}, {"x": -130, "duration": .05}, ""), ("to", "w:head,", "#{p}tt-head", {"x": 0, "duration": 1.4, "ease": "power1.inOut"}, "the head comes out of the shell")]
         + BLINK("w:eyes!") + NOD("w:tortoise!"),
      words=[("w:eyes!", "A HEAD!", .32, .2, .7, "pill"), ("w:tortoise!", "A TORTOISE!", .74, .2, .66, "sun")]),
    S("rocky", (1060, 660, 1300), "Was it a rock, or a tortoise?", q=True, beat="solution", tag="question: rock or tortoise", pause=3.2,
      cam2=(1060, 670, 1600), hide=["milo"], actors=[SA(560)], props=[TT(R3)],
      fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:rock,", ["ROCK", "TORTOISE"], 1, "wait:1.8"), ("hop", "wait:1.2", "sandy")] + NOD("wait:0.6")),
    S("rocky", SC("rocky", 860, stage=[SA(560)]), "Wow! The rock was a tortoise, in its shell! Hello, tortoise!", who="sandy", beat="solution", tag="Sandy: it was a tortoise",
      actors=[SA(560)], hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), ("hop", "w:Wow!", "sandy"), ("face", "w:Hello,", "sandy", "happy"), ("nod", "w:Hello,", "sandy")],
      words=[("w:shell!", "IN ITS SHELL!", .24, .2, .6, "sun")]),
    S("paper", (960, 480, 1500), "A tortoise can pull its head and legs into its shell. Its shell is like a house, that it carries with it!", beat="fact", tag="fact: head and legs into the shell",
      cam2=(960, 490, 1400), props=[TT(960, 1.5, 720)],
      fx=IN("w:pull") + OUT("w:shell.", d=1.0, what="head and legs come out again") + [("to", "w:carries", "#{p}tt-walk", {"x": "+=60", "duration": 1.6, "ease": "sine.inOut"}, "the tortoise walks with its shell")],
      words=[("w:pull", "PULL IN!", .2, .2, .62, "sun"), ("w:house,", "A HOUSE!", .8, .2, .62, "pill"), ("w:carries", "IT CARRIES IT!", .8, .36, .5, "sun")]),
    S("paper", (960, 520, 1300), "Where does a tortoise pull its head? Into its shell, or into a hat?", q=True, beat="fact", tag="question: shell or hat", pause=3.2,
      cam2=(960, 530, 1600), props=[TT(960, 1.1, 720)],
      fx=IN("w:head?") + [("signs", "w:shell,", ["SHELL", "HAT"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the tortoise walks slowly to its burrow, in the hot sun
    S("rocky", (1300, 660, 1400), "The sun is hot. The tortoise walks to the sand hill. Slowly, slowly. Step, and step.", beat="solution", tag="the tortoise walks slowly to the hill",
      cam2=(1380, 660, 1300), hide=["sandy", "milo"], props=[DEN(), TT(R3 - 160)],
      fx=CRAWL(0.3, 520, 7.0),
      words=[("w:hot.", "HOT SUN", .3, .24, .56, "pill"), ("w:Slowly,", "SLOWLY...", .3, .38, .62, "sun")]),
    S("rocky", (760, 640, 1300), "Can you walk slowly, like the tortoise? Step... and step... and step.", q=True, beat="solution", tag="copy me: walk slowly", pause=3.0,
      cam2=(760, 650, 1500), actors=[SA(500), MI(1020, GND)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", "w:Step...", "sandy", 120, 6.0), ("hop", "wait:1.6", "milo")],
      words=[("w:slowly,", "SLOWLY!", .76, .16, .7, "sun"), ("wait:0.4", "YOUR TURN!", .76, .32, .66, "pill")]),
    S("rocky", (1620, 740, 1200), "And there is a round door, in the sand hill. It is the tortoise's burrow! In it goes.", beat="solution", tag="into the burrow",
      cam2=(1660, 750, 1100), hide=["sandy", "milo"], props=[DEN(), TT(BH + 150, .6)],
      fx=CRAWL(0.3, 140, 4.0) + [("to", "w:goes.", "#{p}tt-walk", {"scale": .5, "y": -24, "transformOrigin": "50% 100%", "duration": .45, "ease": "power1.in"}, "the tortoise goes into the burrow"),
                                 ("to", "w:goes.", "#{p}tt_w", {"opacity": 0, "duration": .45, "ease": "power2.in"}, "")],
      words=[("w:door,", "A ROUND DOOR!", .36, .26, .56, "sun"), ("w:burrow!", "ITS BURROW!", .36, .4, .62, "pill")]),
    S("paper_blue", (960, 540, 1560), "A desert tortoise digs a burrow. Its strong front legs work like shovels. Dig, dig, dig!", beat="fact", tag="fact: front legs like shovels",
      cam2=(960, 550, 1460), props=[TT(820, 1.5, 760), PUFF(1090, 778, .6), prop("sh", A.shovel, 1440, 760, 1.0)],
      fx=PUFFS("w:Dig,", 4) + DIGLEG("w:Dig,", 5) + DIGLEG("w:front", 2) + [("to", "w:shovels.", "#{p}sh", {"rotation": -16, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the shovel scoops")],
      words=[("w:front", "FRONT LEGS", .34, .22, .56, "pill"), ("w:shovels.", "LIKE SHOVELS!", .74, .22, .56, "sun")]),
    S("paper_blue", (960, 560, 1300), "What does a tortoise dig with? Its front legs, or its tail?", q=True, beat="fact", tag="question: legs or tail", pause=3.2,
      cam2=(960, 570, 1600), props=[TT(960, 1.2, 760)],
      fx=DIGLEG("w:dig", 8) + [("signs", "w:front", ["LEGS", "TAIL"], 0, "wait:1.8")]),
    S("paper_pink", (960, 540, 1560), "When the sun is hot, the tortoise rests in its burrow, in the shade. Down there, it is cool!", beat="fact", tag="fact: rests in the burrow in the heat",
      cam2=(960, 550, 1460), props=[prop("bb", A.burrowboard, 960, 610, .72)],
      fx=[("fromto", 0.02, "#{p}bb-cool", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:hot,", "#{p}bb-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the hot sun pulses"),
          ("to", "w:cool!", "#{p}bb-cool", {"opacity": 1, "duration": .5}, "cool signs in the burrow")],
      words=[("w:hot,", "HOT SUN", .32, .2, .56, "pill"), ("w:shade.", "SHADE", .56, .2, .56, "sun"), ("w:cool!", "COOL!", .76, .2, .62, "sun")]),
    S("paper_pink", (960, 600, 1300), "Where does the tortoise go, when the sun is hot? Into its burrow, or up a tree?", q=True, beat="fact", tag="question: burrow or tree", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("bb", A.burrowboard, 960, 690, .56)],
      fx=[("signs", "w:burrow,", ["BURROW", "TREE"], 0, "wait:1.8"),
          ("to", "w:hot?", "#{p}bb-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 9}, "the hot sun pulses")]),
    # ------------------------------------------------------------ WARM ENDING: the cool evening; the tortoise peeks out and nibbles a flower; friends
    S("dusk", (1340, 690, 1100), "In the cool evening, out of the round door, peeks the tortoise. It nibbles a little pink flower.", trans="cut", beat="ending", tag="the tortoise peeks out and nibbles",
      cam2=(1370, 700, 1000), hide=["sandy", "milo"], props=[DEN(DH, "dusk"), FLOWER(1530, GND + 4, .8), TL(DT, .6)],
      fx=[("fromto", 0.02, "#{p}tl-head", {"x": -130}, {"x": -130, "duration": .05}, ""),
          ("to", "w:peeks", "#{p}tl-head", {"x": 0, "duration": 1.2}, "the tortoise's head comes out at the door")] + NIBBLE("w:nibbles", 4),
      words=[("w:evening,", "COOL EVENING", .34, .24, .56, "sun"), ("w:nibbles", "NIBBLE, NIBBLE!", .34, .38, .56, "pill")]),
    S("dusk", (820, 700, 1050), "Can you dig, like the tortoise? Two hands, and dig, dig, dig!", q=True, beat="ending", tag="copy me: dig", pause=3.0,
      cam2=(920, 640, 1760), actors=DUSK3, props=[prop("pile", lambda q: A33.hill(q, "dusk"), 990, GND + 6, .2, True), PUFF(1000, GND - 6, .7)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:dig,", "#{p}milo-wl,#{p}milo-wr", {"y": 24, "duration": .2, "yoyo": True, "repeat": 15}, "Milo digs with his wings"),
          ("show", "w:Two", "pile"), ("hop", "wait:1.8", "sandy")] + PUFFS("w:dig,", 6),
      words=[("w:dig,", "DIG!", .74, .24, .8, "sun"), ("wait:0.4", "YOUR TURN!", .74, .4, .66, "pill")]),
    S("dusk", (1120, 680, 1600), "The tortoise looks at Sandy, and nods. Hello, Sandy! Let's be friends.", beat="ending", tag="the tortoise nods: friends",
      cam2=(1140, 690, 1500), actors=[SA(460)], hide=["milo"], props=[DEN(DH, "dusk"), TL(DT, .6)],
      fx=[("face", 0.02, "sandy", "happy")] + NOD("w:nods.", 3) + BLINK("w:friends.", "tl") + [("hop", "w:friends.", "sandy")],
      words=[("w:friends.", "FRIENDS!", .56, .26, .8, "sun")]),
    S("dusk", SC("dusk", 860, stage=[SA(460)]), "Hooray! I have a new friend! Being still was the best way!", who="sandy", beat="ending", tag="Sandy: a new friend",
      actors=[SA(460)], hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hooray!", "sandy"), ("hop", "w:friend!", "sandy"), LOOK("w:best", 8)],
      words=[("w:Hooray!", "HOORAY!", .24, .2, .8, "sun"), ("w:best", "THE BEST WAY!", .24, .36, .56, "pill")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("dusk", SC("dusk", 900, stage=[SA(460)]), RHYME, who="sandy", beat="ending", tag="the still rhyme",
      actors=[SA(460)], hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:Still,", "sandy"), LOOK("w:tortoise", 10), LOOK("w:Slow,", 0), ("nod", "w:step.", "sandy"), ("hop", "w:rest!", "sandy")],
      words=[("w:Still,", "STILL AS A STONE!", .26, .22, .5, "pill"), ("w:home.", "A SHELL HOME!", .26, .35, .5, "pill"), ("w:Slow,", "SLOW, SLOW!", .26, .48, .56, "sun")]),
    S("dusk", (1060, 640, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the still tune", cam2=(780, 690, 1150),
      actors=DUSK3, props=[DEN(DH, "dusk"), TL(DT, .6)],
      fx=[("face", 0.02, "sandy", "happy"), ("fly", TB(1), "milo", 1150, 700, 2.4), ("nod", TB(4), "sandy"), ("fly", TB(7.5), "milo", 1180, 640, 1.8), ("lookat", TB(6), "sandy", 12)]
         + NOD(TB(8), "tl", 2) + [("fly", TB(10), "milo", 800, GND, 2.4), ("lookat", TB(11), "sandy", 0), ("hop", TB(12), "sandy"), ("hop", TB(14), "milo")] + BLINK(TB(14), "tl")
         + [("word", TB(0), "STILL, STILL, STILL AS A STONE!", {"x": 1000, "y": 360, "size": 58, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "SLOW, SLOW!", {"x": 800, "y": 450, "size": 70, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "STEP BY STEP!", {"x": 1110, "y": 500, "size": 58, "cls": "pill", "hold": 1.9})]),
    S("dusk", MB("dusk", 820, stage=DUSK3), "Sandy, you stayed back, and you kept still. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=DUSK3, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .22, .2, .7, "sun")]),
    S("dusk", (900, 640, 1400), "Do you remember? How did Sandy wait? Jumping, or very still?", q=True, beat="ending", tag="question: jumping or still", pause=3.2,
      cam2=(900, 650, 1700), actors=DUSK3, fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:Jumping,", ["JUMPING", "STILL"], 1, "wait:1.8"), ("hop", "wait:1.8", "milo")]),
    S("paper", (960, 520, 1300), "And what does a tortoise carry, like a house? A shell, or a bag?", q=True, beat="ending", tag="question: shell or bag", pause=3.2,
      cam2=(960, 530, 1600), props=[TT(960, 1.1, 720)],
      fx=CRAWL("w:carry,", 80, 4.0) + [("signs", "w:shell,", ["SHELL", "BAG"], 0, "wait:1.8")]),
    S("dusk", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 580, 1760),
      actors=DUSK3, props=[DEN(DH, "dusk"), TL(DT, .6)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Still,", "milo"), ("nod", "w:stone.", "sandy")] + NOD("w:tortoise", "tl", 2)
         + [("fly", "w:Slow,", "milo", 1000, 520, 1.6), ("fly", "w:burrow,", "milo", 800, GND, 1.6), ("hop", "w:rest!", "sandy")],
      words=[("w:Still,", "STILL AS A STONE!", .56, .22, .46, "pill"), ("w:home.", "A SHELL HOME!", .56, .32, .46, "pill"), ("w:Slow,", "SLOW, SLOW!", .56, .42, .5, "sun")]),
    S("dusk", (1060, 640, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1060, 650, 1800),
      actors=DUSK3, props=[DEN(DH, "dusk"), TL(DT, .6)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("fly", 1.2, "milo", 980, 600, 1.6), ("hop", 3.2, "sandy")] + NOD(1.0, "tl", 2),
      words=[(TB(3), "FRIENDS!", .72, .24, .8, "sun")]),
    S("dusk", (800, 660, 1250), "What a still, happy day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(840, 660, 1420), actors=DUSK3, props=[DEN(DH, "dusk"), TL(DT, .6)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:See", "sandy"), ("hop", "w:adventure,", "milo")],
      words=[("w:friend!", "A NEW FRIEND!", .68, .22, .6, "sun"), ("w:See", "SEE YOU SOON!", .68, .34, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him, a pull-out and two short flights
    S("zoo_eve", MB("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440)], cam2=MB("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep38:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: a big round tortoise shell on the sand with its head just peeking out, Milo looking; 2 words, none of the title's words, no watermark
def _thumb_tt(p):
    return A.tortoise(p).replace(f'<g id="{p}-head">', f'<g id="{p}-head" transform="translate(-58 0)">', 1)
THUMBS = {
    "za_ep38": {"place": "hotdunes", "cam": (960, 540, 1920),
                "actors": [("milo", 380, 620, .95, False, "")],
                "props": [(_thumb_tt, 1080, 990, 2.9)],
                "words": [("IT MOVED!", 1500, 210, 150, "sun", 5)]},
}
