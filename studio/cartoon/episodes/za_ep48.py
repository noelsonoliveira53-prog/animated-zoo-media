"""za_ep48 - Milo's Zoo Adventures: "Who Is Standing Guard on the Sand Hill?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo, and a family of meerkats (new drawings, no voices: they stand, pop down, come out and dig).
A little furry friend stands up tall and straight on a sand hill near Sandy's camp, and Sandy wants to know who it is. Every time she and Milo
come close, it pops down a hole. Guess 1 (Milo's): a stick standing in the sand? A stick has no eyes and cannot pop down a hole. Guess 2
(Sandy's): a little cactus? A cactus is green and stays in one place (prickly: they look from where they are). Guess 3: a tall rock? A rock
cannot move. Low moment: every time Sandy comes close the friend pops away; she feels a little sad ("maybe I will never know who it is"; never
crying; Milo stays). Then Sandy's OWN idea: she will not go close; she stays far away, very still, and waits. Up from the hole comes a
meerkat; three more come out from behind the hill and dig in the sand for food, and the one on the hill stands guard and watches. Three fact
boards with questions; the guards take turns; Sandy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped:
the meerkats are at home at their hill the whole time, nobody chases or touches them, Mama camel is at the camp; the copy-me moves are on the
spot (stand up tall, bend your knees down and up, stand still).
Changed from the premise: Sandy stays far away and still (she does not only "wait quietly"); "meerkats dig burrows in the sand" came out (see
NOT said), the film says they live in burrows under the ground.

FACTS, read at the source on Dec 10 2026, about 3:50-4:00 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZ]  San Diego Zoo Wildlife Alliance, Meerkat (animals.sandiegozoo.org/animals/meerkat; loaded live):
        "in large groups of up to 40 individuals called a gang or a mob"   "The mob is made up of several family groups"
        "adults take turns acting as guard while the others can look for food without worries"   "stands upright on two legs"
        "Meerkats can dig very quickly to find insects (the biggest part of their diet)"   "southern Africa's Kalahari Desert"
        "Although they are excellent diggers, meerkats usually live in burrows dug by other wildlife, such as ground squirrels."
        "Dark patches around their eyes cut down on the sun's glare"
 [NGK]  National Geographic Kids, Meerkat (kids.nationalgeographic.com/animals/mammals/meerkat; loaded live):
        "live in groups as large as 40"   "everyone in the mob participates"   "one or more meerkats, called a sentry, will find a high point"
        "perch on their back legs, scanning the sky and desert for predators"   "While the rest of the mob forages for food"
        "Meerkats live together in burrows, which they dig with their long, sharp claws."
        "Living underground keeps mob members safe from predators and out of the harsh African heat."   "large eyes surrounded by dark patches"
 [NG]   National Geographic, Meerkat (nationalgeographic.com/animals/mammals/facts/meerkat; loaded live):
        "often seen in groups, and several families may live together in a large community"
        "A few will typically serve as lookouts, watching the skies for birds of prey"   "the rest busy themselves foraging for the foods that make up their varied diet"
        "Each burrow is an extensive tunnel-and-room system that remains cool even under the broiling African sun."
        "They often stand on their rear legs and gaze alertly over the southern African plains where they live."
 [PBS]  PBS Nature, Meerkat Fact Sheet (pbs.org/wnet/nature/blog/meerkat-fact-sheet; loaded live):
        "Meerkats are social animals that live in large groups of up to 40 individuals, called a gang or mob."   "Most meerkat mobs live underground in burrows."
        "They dig in the ground to find their prey of insects"   "Meerkats are known for their upright stance."
        "They have dark patches around their eyes to protect their eyes from the sun, as well as a dark tip on their tail."
 [LAZ]  Los Angeles Zoo, Meerkat (lazoo.org/explore-your-zoo/our-animals/mammals/meerkat; loaded live):
        "They live in matriarchal groups of up to 30 individuals called mobs or gangs."   "sentries who stand upright on rocks or termite mounds"
        "Meerkats live in complex systems of burrows with multiple levels and many entrances and exits."
 [LS]   Live Science, Meerkat facts (livescience.com/27406-meerkats.html; the reader's stored copy, date unknown):
        "One meerkat will watch the group of foragers and alert them if a predator approaches."   "This sentry is relieved and replaced each hour so that everyone can forage."
        "Meerkat coats can be gold, silver, orange or brown with dark patches of fur around the eyes."
 Said as facts in the film (three fact boards, questions, recap): meerkats live together in a big group, and a group of meerkats is called a mob
 [SDZ, NGK, PBS, LAZ]; one meerkat stands guard up high and watches while the others look for food, and they take turns [SDZ, NGK, NG, LS];
 meerkats live in burrows under the ground, where it is safe and cool [NGK, NG, PBS, LAZ]. Shown and said by Milo: a meerkat stands up tall on
 its back legs and looks at the sky and over the sand [NGK, NG, SDZ]; the meerkats dig in the sand to look for food [SDZ, PBS].
 NOT said as facts: that meerkats dig their own burrows ([NGK] says they do, [SDZ] says they usually live in burrows dug by other wildlife: the
 line came out), what the guard watches for (predators: not for this age), the alarm bark, group sizes, what they eat, the Kalahari or Africa
 (Sandy's desert is the story's; camels and meerkats do not live in the same desert, and the film does not say where it is), the dark eye
 patches' job. That the meerkat "pops down a hole" when someone comes close is the story's (the pages say meerkats run for a hole when the
 guard calls).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23                # sandflat, rocky
import art_za_ep27                # hotdunes, cactusspot
import art_za_ep33 as A33         # sand puffs
import art_za_ep48 as A           # the meerkat rigs, the hill with a hole, stick, cactus, rock, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

DES = {"hotdunes", "sandflat", "cactusspot", "rocky"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Sandy's or a walking meerkat's feet would be inside the frame but under 78% of its
    height, the camera's middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46)."""
    if place not in DES: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] in ("sandy", "m1", "m2", "m3")]
    if not fys: return cam, kw
    fy = max(fys)

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .3; words between fy .2 and .78,
    placed from the LAST camera of a push-in). Feet above the caption band first (za_ep46)."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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


EP = {"id": "za_ep48", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Is Standing Guard on the Sand Hill?", "thumb_text": "LOOK OUT!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is standing guard on the sand hill? A little furry friend stands up so tall and straight near Sandy's camp, and Sandy "
                      "the baby camel wants to know who it is. Is it a stick? A little cactus? A tall rock? Every time Sandy and Milo come "
                      "close, pop! It goes down a hole. Then Sandy has her very own idea. A gentle desert adventure for ages 2-6 about being "
                      "patient and giving a new friend room, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that meerkats live together in a big group called a mob, that one meerkat stands guard up high and watches "
                      "while the others look for food, and they take turns, and that meerkats live in burrows under the ground, where it is "
                      "safe and cool.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (meerkat); National Geographic Kids (meerkat); "
                      "National Geographic (meerkat); PBS Nature (meerkat fact sheet); Los Angeles Zoo (meerkat); Live Science (meerkat facts)."),
      "tags": ["meerkat", "meerkats for kids", "meerkat cartoon", "meerkat family", "meerkat standing guard", "baby camel", "camel for kids",
               "desert animals for kids", "desert for kids", "animal families for kids", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=False: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
H1, H2, H3, H4 = 1420, 1500, 1440, 1430          # the hills: camp, sand flat, by the cactus, the meerkats' hill
GY = GND + 26 - 300 + 16                         # the guard's feet: in the little hole on the top of a hill
DOWN = 250                                       # how far the guard drops to be gone behind the hill
GU = lambda hx, s=.5: ("guard", "meerkat_up", hx, GY, s, False)                 # the guard, up on the hill at hx
GHID = lambda hx, s=.5: ("guard", "meerkat_up", hx, GY + DOWN, s, False)        # down in the hole (hidden behind the hill)
G2HID = lambda hx, s=.5: ("guard2", "meerkat_up2", hx, GY + DOWN, s, False)     # the second guard, still down
MS = .4
M1 = lambda x, f=True: ("m1", "meerkat", x, GND - 12, MS, f)
M2 = lambda x, f=True: ("m2", "meerkat2", x, GND + 22, MS + .04, f)
M3 = lambda x, f=True: ("m3", "meerkat3", x, GND - 12, MS, f)
OUT = [M1(480), M2(690), M3(900)]          # the three who look for food, out on the sand between Sandy and the hill
STAGES = {
    "hotdunes": [SA(790), GU(H1), MI(960, 420), MA(290)],
    "sandflat": [SA(480), GU(H2), MI(900, 420)],
    "cactusspot": [SA(360), GU(H3), MI(700, 420)],
    "rocky": [SA(240), GU(H4), MI(560, 600)] + OUT,
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
TOP = lambda hx, w=820, dy=0: (hx, GY - 150 + dy, w)     # a close view of the top of a hill, with the guard on it

HILL = lambda hx: prop("hill", A.guardhill, hx, GND + 26, 1.0)
LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)
NOFLICK = ("face", 0.05, "guard", "happy")        # a "face" fx turns the engine's idle ear flick off
DROP = lambda at, who="guard": ("to", at, "#{p}%s_w" % who, {"y": f"+={DOWN}", "duration": .32, "ease": "power2.in"}, "the little friend pops down the hole")
RISE = lambda at, d=1.6, who="guard": ("to", at, "#{p}%s_w" % who, {"y": f"-={DOWN}", "duration": d, "ease": "sine.out"}, "up out of the hole")
BOB = lambda at, who="guard", n=3: ("to", at, "#{p}%s_w" % who, {"y": "-=14", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the little friend stretches up taller")
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
PUFF = lambda pid, x, y=GND - 4, s=.5: prop(pid, A33.sandpuff, x, y, s)
def DIG(at, who="m1", pid="puff", n=4):
    return [("fromto", 0.02, "#{p}%s" % pid, {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
            ("to", at, "#{p}%s" % pid, {"opacity": 1, "duration": .1}, ""),
            ("fromto", at, "#{p}%s-a,#{p}%s-b,#{p}%s-c" % (pid, pid, pid), {"x": 40, "y": 60, "scale": .5}, {"x": -30, "y": -30, "scale": 1.1, "duration": .35, "stagger": .1, "repeat": 2 * n - 1, "yoyo": True, "transformOrigin": "50% 50%"}, "sand flies as a meerkat digs"),
            ("to", at, "#{p}%s-fl" % who, {"rotation": 34, "svgOrigin": "96 -104", "duration": .18, "yoyo": True, "repeat": 4 * n - 1}, "little paws dig")]
NOSE = lambda at, who, deg=24: ("lookat", at, who, deg)      # nose down to the sand

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep33's (checked by listen.py there; score_za_ep48 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # stand up tall, on the sand hill high, look at the sand, and look at the sky (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # one keeps watch, while the others eat (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Stand up tall, on the sand hill high! Look at the sand, and look at the sky! One keeps watch, while the others eat. Meerkat friends are oh, so sweet!"

FAR = [SA(240), GHID(H4), MI(560, GND)]                           # Sandy waits far away from the hill
MEET = [SA(240), GU(H4), MI(600, 520)] + OUT                     # the family is out
MEET2 = [GU(H4), G2HID(H4)] + OUT         # ... and the second guard is still down in the hole
BEHIND = [SA(260), GU(H4), MI(660, 540), M1(1230), M2(1380), M3(1530)]      # the three still behind the hill

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: a little furry friend standing tall on the sand hill
    S("hotdunes", TOP(H1, 780), "Who is standing guard on the sand hill? Look! A little furry friend, standing up so tall!", beat="hook", tag="hook: standing guard on the hill",
      cam2=TOP(H1, 1040), actors=[GU(H1)], props=[HILL(H1)],
      fx=[NOFLICK, LOOK(0.5, -14, "guard"), LOOK("w:sand", 6, "guard"), LOOK("w:Look!", -10, "guard"), BOB("w:furry", "guard", 2), LOOK("w:standing:2", 0, "guard"), BOB("w:tall!", "guard", 3)],
      words=[("w:guard", "WHO IS IT?", .78, .24, .7, "sun"), ("w:tall!", "SO TALL!", .78, .42, .62, "pill")]),
    S("hotdunes", TOP(H1, 1040), "Is the little friend standing up, or lying down?", q=True, beat="hook", tag="question: up or down", pause=3.2,
      cam2=TOP(H1, 1280), actors=[GU(H1)], props=[HILL(H1)],
      fx=[NOFLICK, LOOK("w:standing", -12, "guard"), ("signs", "w:up,", ["UP", "DOWN"], 0, "wait:1.8"), LOOK("wait:0.6", 6, "guard"), BOB("wait:1.2", "guard", 2)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Sandy wants to know who it is
    S("hotdunes", WIDE, "Hello, I'm Milo! This is Sandy, the baby camel, and this is her camp, with Mama.", trans="cut", beat="goal", tag="Sandy's camp",
      cam2=(960, 560, 1800), actors=[SA(790), GU(H1), MI(1100, 420), MA(350)], props=[HILL(H1)],
      fx=[NOFLICK, ("hop", "w:Milo!", "milo"), ("hop", "w:Sandy,", "sandy"), ("nod", "w:Mama.", "mama"), ("fly", "w:camp,", "milo", 1160, 440, 1.2), LOOK("w:camp,", -12, "guard")],
      words=[("w:Sandy,", "SANDY", .62, .52, .6, "pill")]),
    S("hotdunes", SC("hotdunes"), "Somebody is standing on the sand hill! Who is it? I want to find out!", who="sandy", beat="goal", tag="Sandy: I want to find out",
      actors=[SA(790)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Who", -10), ("face", "w:want", "sandy", "happy"), ("hop", "w:find", "sandy")],
      words=[("w:Who", "WHO IS IT?", .24, .52, .62, "sun"), ("w:find", "LET'S FIND OUT!", .24, .66, .5, "pill")]),
    S("hotdunes", (1100, 600, 1560), "Sandy and Milo tiptoe to the sand hill. But, pop! The little friend goes down a hole. Gone!", beat="goal", tag="pop: down a hole",
      cam2=(1150, 600, 1460), actors=[SA(480), GU(H1), MI(1650, 540)], props=[HILL(H1)],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 240, 3.2), ("fly", 0.3, "milo", 1630, 580, 3.0), DROP("w:pop!"), ("face", "w:Gone!", "sandy", "wow")],
      words=[("w:pop!", "POP!", .6, .2, .8, "sun"), ("w:Gone!", "GONE!", .6, .33, .7, "pill")]),
    S("hotdunes", (840, 640, 1300), "Can you stand up tall, like the little friend? Arms down, and stand up tall!", q=True, beat="goal", tag="copy me: stand up tall", pause=3.0,
      cam2=(840, 650, 1500), actors=[SA(640), MI(1100, 840)],
      fx=[("face", 0.02, "sandy", "happy"), LOOK("w:Arms", -14), ("fly", "w:Arms", "milo", 1100, 870, .8), ("hop", "w:tall!", "milo"), LOOK("wait:0.4", 0), ("hop", "wait:0.8", "sandy"), LOOK("wait:1.4", -14), ("hop", "wait:2.0", "milo")],
      words=[("w:tall,", "STAND UP TALL!", .74, .2, .54, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Milo's guess): a stick standing in the sand?
    S("sandflat", WIDE, "Maybe it is a stick, standing in the sand! Look, here is a stick.", trans="cut", beat="obstacle1", tag="Milo: a stick",
      cam2=(900, 600, 1600), actors=[SA(160), GHID(H2), MI(560, 560)], props=[prop("st", A.stick, 960, GND, 1.0), HILL(H2)],
      fx=[("walk", 0.3, "sandy", 360, 3.0), ("fly", 0.3, "milo", 1180, 600, 2.6), ("hop", "w:Look,", "milo"), LOOK("w:stick.", 8)],
      words=[("w:stick,", "A STICK?", .5, .22, .7, "pill")]),
    S("sandflat", (960, 800, 900), "But a stick has no eyes, and no nose. And a stick cannot pop down a hole.", beat="obstacle1", tag="a stick has no eyes",
      cam2=(960, 790, 860), actors=[MI(1160, 900)], props=[prop("st", A.stick, 960, GND, 1.0)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:eyes,", "milo"), ("to", "w:nose.", "#{p}st", {"rotation": 4, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the stick wobbles a little"),
          ("fly", "w:And", "milo", 1180, 870, 1.0), ("hop", "w:hole.", "milo")],
      words=[("w:eyes,", "NO EYES!", .28, .34, .62, "sun"), ("w:cannot", "JUST A STICK", .28, .5, .5, "pill")]),
    S("sandflat", (1250, 600, 1500), "And there is the little friend, on the next hill! But, pop! Gone again.", beat="obstacle1", tag="gone again at the next hill",
      cam2=(1260, 600, 1420), actors=[SA(800), GU(H2)], props=[HILL(H2)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), LOOK("w:little", -12, "guard"), DROP("w:pop!"), ("face", "w:Gone", "sandy", "wow")],
      words=[("w:friend,", "THERE!", .56, .2, .6, "sun"), ("w:Gone", "GONE AGAIN!", .56, .31, .46, "pill")]),
    S("sandflat", (960, 760, 1000), "Does a stick have eyes? Yes, or no?", q=True, beat="obstacle1", tag="question: a stick with eyes", pause=3.2,
      cam2=(960, 760, 1300), actors=[], props=[prop("st", A.stick, 960, GND, 1.0)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("to", "w:eyes?", "#{p}st", {"rotation": 4, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 7}, "the stick wobbles a little")]),
    # ------------------------------------------------------------ OBSTACLE 2 (Sandy's guess): a little cactus? (prickly: they look from where they are)
    S("cactusspot", WIDE, "Next, they come to a little cactus, standing up tall, just like the little friend.", trans="cut", beat="obstacle2", tag="a little cactus",
      cam2=(1000, 600, 1700), actors=[SA(120), GHID(H3), MI(1300, 430)], props=[prop("cx", A.cactus, 860, GND, 1.0), HILL(H3)],
      fx=[("walk", 0.3, "sandy", 260, 2.6), ("fly", 0.4, "milo", 1500, 470, 2.0), ("face", "w:cactus,", "sandy", "wow")],
      words=[("w:cactus,", "A LITTLE CACTUS", .46, .22, .5, "pill")]),
    S("cactusspot", SC("cactusspot", stage=[SA(380)]), "Maybe it is a cactus! Careful, Milo. A cactus is prickly. Let's look from here.", who="sandy", beat="obstacle2", tag="Sandy: a cactus, look from here",
      actors=[SA(380)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:prickly.", -6), ("face", "w:Let's", "sandy", "happy"), ("nod", "w:here.", "sandy")],
      words=[("w:cactus!", "A CACTUS?", .26, .34, .62, "sun"), ("w:prickly.", "PRICKLY!", .26, .5, .62, "pill")]),
    S("cactusspot", (1180, 660, 1300), "But a cactus is green, and it stays in one place. The little friend is brown, and furry. And, pop! Down it goes.", beat="obstacle2", tag="green cactus, brown friend",
      cam2=(1240, 650, 1200), actors=[GU(H3)], props=[prop("cx", A.cactus, 860, GND, 1.0), HILL(H3)],
      fx=[NOFLICK, ("to", "w:green,", "#{p}cx", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the cactus pulses"),
          ("to", "w:stays", "#{p}cx", {"rotation": 3, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 3}, "the cactus wobbles and stays"), BOB("w:brown,", "guard", 2), LOOK("w:furry.", -10, "guard"), DROP("w:pop!")],
      words=[("w:green,", "GREEN", .36, .22, .62, "sun"), ("w:brown,", "BROWN AND FURRY", .7, .22, .44, "pill"), ("w:pop!", "POP!", .5, .36, .9, "sun")]),
    S("cactusspot", (700, 640, 1300), "Can you pop down, and pop up? Bend your knees, down! And up!", q=True, beat="obstacle2", tag="copy me: pop down and up", pause=3.0,
      cam2=(700, 650, 1500), actors=[SA(440), MI(1080, 880)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:down!", "#{p}milo_w", {"y": "+=60", "duration": .3}, "Milo pops down"), ("to", "w:up!", "#{p}milo_w", {"y": "-=60", "duration": .3}, "and up"),
          LOOK("w:down!", 14), LOOK("w:up!", -10), ("to", "wait:0.6", "#{p}milo_w", {"y": "+=60", "duration": .3, "yoyo": True, "repeat": 1, "repeatDelay": .4}, "Milo pops down and up"),
          LOOK("wait:0.6", 14), LOOK("wait:1.3", -10), ("hop", "wait:2.0", "sandy"), LOOK("wait:2.2", 0)],
      words=[("w:down!", "DOWN!", .66, .2, .7, "sun"), ("w:up!", "UP!", .84, .2, .8, "sun")]),
    S("cactusspot", (900, 720, 1100), "What color is the cactus? Green, or brown?", q=True, beat="obstacle2", tag="question: green or brown", pause=3.2,
      cam2=(900, 720, 1400), actors=[], props=[prop("cx", A.cactus, 900, GND, 1.0)],
      fx=[("signs", "w:Green,", ["GREEN", "BROWN"], 0, "wait:1.8"), ("to", "w:cactus?", "#{p}cx", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 7}, "the cactus pulses")]),
    # ------------------------------------------------------------ OBSTACLE 3: a tall rock? A rock cannot move
    S("rocky", WIDE, "Then, they find a tall rock, on the sand. And up on the hill stands the little friend! Is it a rock, too?", trans="cut", beat="obstacle3", tag="a tall rock",
      cam2=(1040, 600, 1700), actors=[SA(160), GU(H4), MI(1600, 480)], props=[prop("rk", A.tallrock, 760, GND, 1.0), HILL(H4)],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 240, 2.6), ("fly", 0.4, "milo", 1720, 540, 2.0), LOOK("w:hill", -12, "guard"), BOB("w:stands", "guard", 2), ("face", "w:rock,:2", "sandy", "wow")],
      words=[("w:rock,:1", "A TALL ROCK", .42, .2, .5, "pill"), ("w:rock,:2", "A ROCK, TOO?", .42, .3, .5, "sun")]),
    S("rocky", (1040, 600, 1560), "Hello, up there! Please, don't go!", who="sandy", beat="obstacle3", tag="Sandy calls hello",
      cam2=(1060, 600, 1480), actors=[SA(560), GU(H4)], props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", "w:Hello,", "sandy"), LOOK("w:up", -12), ("hop", "w:Please,", "sandy"), LOOK("w:Hello,", 8, "guard")],
      words=[("w:Hello,", "HELLO!", .55, .2, .66, "sun"), ("w:Please,", "DON'T GO!", .55, .32, .52, "pill")]),
    S("rocky", TOP(H4, 1000), "But, pop! Down the hole, again. A rock cannot move. And the little friend can!", beat="obstacle3", tag="pop: a rock cannot move",
      cam2=TOP(H4, 900), actors=[GU(H4), MI(1740, 500)], props=[HILL(H4)],
      fx=[NOFLICK, DROP("w:pop!"), ("fly", "w:rock", "milo", 1700, 540, 1.2), ("hop", "w:friend", "milo")],
      words=[("w:pop!", "POP!", .3, .34, .9, "sun"), ("w:cannot", "NOT A ROCK!", .3, .52, .56, "pill")]),
    S("rocky", (800, 720, 1100), "Can a rock pop down a hole? Yes, or no?", q=True, beat="obstacle3", tag="question: can a rock pop down", pause=3.2,
      cam2=(800, 720, 1400), actors=[], props=[prop("rk", A.tallrock, 800, GND, 1.0)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("to", "wait:0.4", "#{p}rk", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 5}, "the rock pulses")]),
    # ------------------------------------------------------------ LOW MOMENT: Sandy a little sad (gentle: nobody cries, Milo stays)
    S("rocky", (800, 620, 1400), "Not a stick. Not a cactus. Not a rock. Every time Sandy comes close, the little friend pops away. Sandy feels a little sad.", beat="low", tag="Sandy a little sad",
      cam2=(820, 630, 1280), actors=[SA(380), GHID(H4), MI(800, 860)], props=[HILL(H4)],
      fx=[("face", 0.02, "sandy", "sad"), LOOK("w:stick.", -8), LOOK("w:cactus.", 6), LOOK("w:rock.", -4), ("fly", "w:Every", "milo", 780, 890, 1.6), LOOK("w:pops", 4), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .72, .22, .56, "pill")]),
    S("rocky", SC("rocky", 820, stage=[SA(520)]), "Maybe I will never know who it is.", who="sandy", beat="low", tag="Sandy: maybe never",
      actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .26, .4, .62, "pill")]),
    S("rocky", (860, 660, 1200), "It's okay, Sandy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 670, 1120), actors=[SA(520), MI(1040, 800)],
      fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1060, 900, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .76, .2, .56, "sun"), ("w:think,", "LET'S THINK!", .76, .3, .52, "pill")]),
    S("rocky", (740, 620, 1300), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 630, 1600), actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: do not go close; stay far away, very still, and wait
    S("rocky", SC("rocky", 880, stage=[SA(520)]), "I know! Every time we come close, it pops down. So I will not go close. I will stay far away, very still, and wait!", who="sandy", beat="solution", tag="Sandy's idea: stay far away and wait",
      actors=[SA(520)], props=[BULB(300, 620)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:down.", "sandy", "happy"), LOOK("w:not", -8), ("nod", "w:far", "sandy"), ("hop", "w:wait!", "sandy")],
      words=[("w:far", "FAR AWAY", .26, .34, .6, "pill"), ("w:still,", "VERY STILL!", .26, .48, .56, "sun")]),
    S("rocky", WIDE, "So Sandy stays far away from the hill. She is very still. Milo is very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="Sandy waits far away",
      cam2=(880, 600, 1680), actors=[SA(440), GHID(H4), MI(850, 470)], props=[HILL(H4)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.3, "sandy", -200, 3.0), ("fly", 0.4, "milo", 560, GND, 2.6), LOOK("w:She", 0), ("face", "w:Quiet,", "milo", "happy")],
      words=[("w:far", "FAR AWAY", .5, .22, .6, "pill"), ("w:still.", "STILL...", .5, .36, .62, "sun")]),
    S("rocky", (500, 660, 1200), "Can you be very still, like Sandy? Still, still, still.", q=True, beat="solution", tag="copy me: be still", pause=3.0,
      cam2=(500, 670, 1460), actors=[SA(240), MI(560, GND)],
      fx=[("face", 0.02, "sandy", "happy"), ("face", "w:Still,", "milo", "happy")],
      words=[("w:Still,", "STILL!", .82, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .82, .36, .6, "pill")]),
    S("rocky", TOP(H4, 1000, 40), "And then, up from the hole, comes a little face. Up, up, up... It is a meerkat!", beat="solution", tag="up comes a meerkat",
      cam2=TOP(H4, 860, 10), actors=[GHID(H4)], props=[HILL(H4)],
      fx=[NOFLICK, RISE("w:up", 3.4), BOB("w:meerkat!", "guard", 2)],
      words=[("w:Up,", "UP, UP, UP!", .28, .34, .56, "pill"), ("w:meerkat!", "A MEERKAT!", .28, .5, .6, "sun")]),
    S("rocky", TOP(H4, 760), "The meerkat stands up tall. It looks up, at the sky. And it looks out, over the sand.", beat="solution", tag="the meerkat looks at the sky and the sand",
      cam2=TOP(H4, 900), actors=[GU(H4)], props=[HILL(H4)],
      fx=[NOFLICK, BOB("w:tall.", "guard", 2), LOOK("w:up,", -18, "guard"), BOB("w:sky.", "guard", 1), LOOK("w:out,", 8, "guard"), BOB("w:sand.", "guard", 1)],
      words=[("w:sky.", "THE SKY", .78, .34, .56, "pill"), ("w:sand.", "THE SAND", .78, .5, .56, "sun")]),
    S("rocky", (960, 620, 1860), "And look! Out from behind the hill come more meerkats. One, two, three!", beat="solution", tag="three more meerkats come out",
      cam2=(950, 620, 1780), actors=BEHIND, props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("walk", "w:Out", "m1", -750, 3.0), ("walk", "w:hill", "m2", -690, 3.0), ("walk", "w:more", "m3", -630, 3.0),
          ("face", "w:meerkats.", "sandy", "wow"), ("hop", "w:three!", "milo")],
      words=[("w:One,", "1, 2, 3!", .56, .2, .6, "pill"), ("w:three!", "MEERKATS!", .56, .32, .6, "sun")]),
    S("rocky", (1130, 620, 1540), "Who was standing on the sand hill? A meerkat, or a monkey?", q=True, beat="solution", tag="question: meerkat or monkey", pause=3.2,
      cam2=(1000, 620, 1830), actors=[GU(H4)] + OUT, props=[HILL(H4)],
      fx=[NOFLICK, ("signs", "w:meerkat,", ["MEERKAT", "MONKEY"], 0, "wait:1.8"), BOB("wait:0.4", "guard", 2), LOOK("wait:1.2", -10, "guard")]),
    S("rocky", (720, 800, 1000), "The meerkats dig in the sand, with their little paws. They are looking for food. Dig, dig, dig!", beat="solution", tag="the meerkats dig for food",
      cam2=(720, 810, 900), actors=OUT, props=[PUFF("puff", 420, GND - 16), PUFF("puf2", 840, GND - 16)],
      fx=[NOSE("w:dig", "m1"), NOSE("w:dig", "m3"), NOSE("w:looking", "m2", 20)] + DIG("w:dig", "m1", "puff", 4) + DIG("w:paws.", "m3", "puf2", 4) + DIG("w:Dig,", "m1", "puff", 4),
      words=[("w:food.", "FOOD?", .5, .34, .62, "pill"), ("w:Dig,", "DIG, DIG, DIG!", .5, .48, .56, "sun")]),
    S("rocky", TOP(H4, 820), "And the one on the hill? It stands guard! It watches, so the others can look for food.", beat="solution", tag="the guard watches",
      cam2=(1080, 620, 1560), actors=[GU(H4)] + OUT, props=[HILL(H4)],
      fx=[NOFLICK, BOB("w:guard!", "guard", 2), LOOK("w:watches,", -14, "guard"), LOOK("w:others", 8, "guard"), NOSE(0.3, "m1"), NOSE(0.3, "m3"), NOSE(0.3, "m2", 20)],
      words=[("w:guard!", "ON GUARD!", .8, .3, .66, "sun"), ("w:watches,", "IT WATCHES", .8, .46, .56, "pill")]),
    S("rocky", SC("rocky", 860, stage=[SA(240)]), "So that is why you stand so tall! You keep watch, for your family!", who="sandy", beat="solution", tag="Sandy: you keep watch",
      actors=[SA(240)], fx=[("face", 0.02, "sandy", "wow"), ("hop", "w:tall!", "sandy"), ("face", "w:keep", "sandy", "happy"), ("nod", "w:family!", "sandy")],
      words=[("w:keep", "KEEPING WATCH!", .81, .28, .42, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 540, 1560), "Meerkats live together, in a big group. A group of meerkats is called a mob!", beat="fact", tag="fact: a mob",
      cam2=(960, 550, 1440), props=[prop("mb", A.mobboard, 960, 800, .9)],
      fx=[("to", "w:together,", "#{p}mb-m0,#{p}mb-m1,#{p}mb-m2,#{p}mb-m3,#{p}mb-m4", {"y": -16, "duration": .22, "yoyo": True, "repeat": 1, "stagger": .18}, "the meerkats bounce one after another"),
          ("to", "w:mob!", "#{p}mb-m0,#{p}mb-m1,#{p}mb-m2,#{p}mb-m3,#{p}mb-m4", {"y": -18, "duration": .2, "yoyo": True, "repeat": 5}, "they all bounce")],
      words=[("w:together,", "TOGETHER", .5, .22, .5, "pill"), ("w:mob!", "A MOB!", .5, .36, .7, "sun")]),
    S("paper", (960, 600, 1300), "Do meerkats live alone, or together?", q=True, beat="fact", tag="question: alone or together", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("mb", A.mobboard, 960, 860, .7)],
      fx=[("signs", "w:alone,", ["ALONE", "TOGETHER"], 1, "wait:1.8"), ("to", "w:live", "#{p}mb-m0,#{p}mb-m1,#{p}mb-m2,#{p}mb-m3,#{p}mb-m4", {"y": -14, "duration": .22, "yoyo": True, "repeat": 3, "stagger": .2}, "the meerkats bounce")]),
    S("paper_blue", (960, 540, 1560), "One meerkat stands guard, up high, and watches. The others look for food. And they take turns!", beat="fact", tag="fact: one stands guard",
      cam2=(960, 550, 1440), props=[prop("gb", A.guardboard, 960, 820, .82)],
      fx=[("fromto", 0.02, "#{p}gb-eye", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:guard,", "#{p}gb-g", {"y": -14, "duration": .22, "yoyo": True, "repeat": 3}, "the guard bounces"),
          ("to", "w:watches.", "#{p}gb-eye", {"opacity": 1, "duration": .3}, "an eye sign over the guard"),
          ("to", "w:others", "#{p}gb-a,#{p}gb-b", {"y": -14, "duration": .22, "yoyo": True, "repeat": 3}, "the two below bounce"),
          ("to", "w:turns!", "#{p}gb-eye", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the eye sign pulses")],
      words=[("w:guard,", "ON GUARD!", .22, .36, .56, "sun"), ("w:food.", "FOOD", .82, .5, .5, "pill"), ("w:turns!", "TAKE TURNS!", .5, .2, .56, "pill")]),
    S("paper_blue", (960, 600, 1300), "What does the guard do? Watch, or sleep?", q=True, beat="fact", tag="question: watch or sleep", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("gb", A.guardboard, 960, 870, .62)],
      fx=[("signs", "w:Watch,", ["WATCH", "SLEEP"], 0, "wait:1.8"), ("to", "w:guard", "#{p}gb-g", {"y": -14, "duration": .22, "yoyo": True, "repeat": 7}, "the guard bounces")]),
    S("paper_pink", (960, 540, 1560), "Meerkats live in burrows, under the ground. Down there, it is safe, and cool.", beat="fact", tag="fact: burrows under the ground",
      cam2=(960, 550, 1440), props=[prop("bb", A.burrowboard, 960, 590, .74)],
      fx=[("fromto", 0.02, "#{p}bb-cool", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:burrows,", "#{p}bb-mk", {"y": -12, "duration": .25, "yoyo": True, "repeat": 3}, "the meerkats in the burrow bounce"),
          ("to", "w:Down", "#{p}bb-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the hot sun pulses"),
          ("to", "w:cool.", "#{p}bb-cool", {"opacity": 1, "duration": .5}, "cool signs in the burrow")],
      words=[("w:burrows,", "A BURROW!", .72, .31, .46, "sun")]),
    S("paper_pink", (960, 600, 1300), "Where do meerkats live? In a burrow, or in a tree?", q=True, beat="fact", tag="question: burrow or tree", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("bb", A.burrowboard, 960, 700, .54)],
      fx=[("signs", "w:burrow,", ["BURROW", "TREE"], 0, "wait:1.8"), ("to", "w:live?", "#{p}bb-mk", {"y": -12, "duration": .25, "yoyo": True, "repeat": 7}, "the meerkats bounce")]),
    # ------------------------------------------------------------ WARM ENDING: the guards take turns; friends; the rhyme and the tune
    S("rocky", (1130, 620, 1560), "Now it is time to take turns. The guard goes down, and a new guard pops up! All afternoon, Sandy watches her new friends.", trans="cut", beat="ending", tag="the guards take turns",
      cam2=(1120, 620, 1600), actors=MEET2, props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.05, "guard2", "happy"), DROP("w:goes"), RISE("w:new", .8, "guard2"), BOB("w:up!", "guard2", 2), LOOK("w:All", -12, "guard2"),
          NOSE("w:Sandy", "m1"), NOSE("w:watches", "m3"), BOB("w:friends.", "guard2", 2)],
      words=[("w:turns.", "TAKE TURNS!", .4, .2, .5, "pill"), ("w:new", "A NEW GUARD!", .4, .31, .5, "sun")]),
    S("rocky", SC("rocky", 860, stage=[SA(240)]), "Hooray! I met the meerkats! Staying far away, and still, was the best way!", who="sandy", beat="ending", tag="Sandy: I met the meerkats",
      actors=[SA(240)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hooray!", "sandy"), ("hop", "w:meerkats!", "sandy"), LOOK("w:best", -8)],
      words=[("w:Hooray!", "HOORAY!", .72, .64, .7, "sun")]),
    S("rocky", SC("rocky", 900, stage=[SA(240)]), RHYME, who="sandy", beat="ending", tag="the guard rhyme",
      actors=[SA(240)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:Stand", -12), LOOK("w:Look", 10), LOOK("w:sky!", -14), ("nod", "w:One", "sandy"), ("hop", "w:sweet!", "sandy")],
      words=[("w:Stand", "STAND UP TALL!", .81, .24, .4, "sun"), ("w:One", "ONE KEEPS WATCH!", .81, .36, .36, "pill"), ("w:sweet!", "SO SWEET!", .81, .66, .46, "sun")]),
    S("rocky", (960, 620, 1840), who="", sing=SING_PLAY, beat="song", tag="song: the guard tune", cam2=(930, 620, 1740),
      actors=[SA(240), GU(H4, .5), G2HID(H4), MI(600, 520)] + OUT, props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.05, "guard2", "happy"), ("face", 0.02, "sandy", "happy"), ("fly", TB(1), "milo", 780, 540, 1.8), BOB(TB(2), "guard", 2), ("hop", TB(4), "sandy"), LOOK(TB(5), -16, "guard"), ("fly", TB(5), "milo", 600, 520, 1.8),
          DROP(TB(7)), RISE(TB(8), .8, "guard2"), NOSE(TB(8), "m1"), NOSE(TB(9), "m2", 20), NOSE(TB(10), "m3"), BOB(TB(10), "guard2", 2), ("fly", TB(11), "milo", 780, 540, 1.8), ("hop", TB(12), "sandy"), LOOK(TB(13), -14, "guard2")]
         + [("word", TB(0), "STAND UP TALL!", {"x": 1130, "y": 290, "size": 62, "cls": "sun", "hold": 4.0}),
            ("word", TB(8), "ONE KEEPS WATCH!", {"x": 1130, "y": 290, "size": 52, "cls": "pill", "hold": 4.0})]),
    S("rocky", MB("rocky", 820, stage=[MI(560, 600)]), "Sandy, you stayed far away, and you waited. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(560, 600)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:waited.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .34, .66, "sun")]),
    S("rocky", (600, 660, 1500), "Do you remember? How did Sandy meet the meerkats? By waiting, far away, or by running close?", q=True, beat="ending", tag="question: wait or run", pause=3.2,
      cam2=(600, 660, 1830), actors=[SA(240)] + OUT, fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:waiting,", ["WAIT", "RUN"], 0, "wait:1.8"), NOSE("wait:0.6", "m1"), NOSE("wait:1.2", "m3")]),
    S("paper", (960, 600, 1300), "And what is a group of meerkats called? A mob, or a herd?", q=True, beat="ending", tag="question: mob or herd", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("mb", A.mobboard, 960, 860, .7)],
      fx=[("signs", "w:mob,", ["MOB", "HERD"], 0, "wait:1.8"), ("to", "w:called?", "#{p}mb-m0,#{p}mb-m1,#{p}mb-m2,#{p}mb-m3,#{p}mb-m4", {"y": -14, "duration": .22, "yoyo": True, "repeat": 3, "stagger": .2}, "the meerkats bounce")]),
    S("rocky", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1720),
      actors=MEET, props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), BOB("w:Stand", "guard", 2), LOOK("w:Look", 8, "guard"), LOOK("w:sky!", -16, "guard"), ("hop", "w:One", "milo"),
          NOSE("w:others", "m1"), NOSE("w:others", "m3"), ("hop", "w:sweet!", "sandy")],
      words=[("w:Stand", "STAND UP TALL!", .56, .2, .44, "sun"), ("w:One", "ONE KEEPS WATCH!", .56, .3, .4, "pill")]),
    S("rocky", (960, 600, 1840), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(960, 600, 1760),
      actors=MEET, props=[HILL(H4)],
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("fly", 1.0, "milo", 700, 540, 1.8), BOB(1.4, "guard", 2), NOSE(2.0, "m2", 20), ("hop", 3.2, "sandy")],
      words=[(TB(3), "FRIENDS!", .57, .22, .66, "sun")]),
    S("hotdunes", (940, 600, 1640), "What a sunny day, with a whole family of new friends! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(940, 600, 1840), actors=[SA(860), MI(1500, 780), MA(400)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:sunny", "milo"), ("nod", "w:family", "mama"), ("hop", "w:See", "sandy"), ("fly", "w:adventure,", "milo", 1560, 820, 1.2)],
      words=[("w:friends!:1", "NEW FRIENDS!", .78, .2, .5, "sun")]),      # SEE YOU SOON! came out: it touched Milo's crest in the stills (Dec 10, 7:23 PM build)
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep48:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# YOUR TURN! touched Milo's crest in the three copy-me shots: out of the stand-up and pop shots, moved right in the be-still shot (render-1 frames, Dec 10 7:23 PM build)
# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"]))[1]["cam2"]      # the wider end keeps the feet above the band too

# thumbnail (thumb.py): the promise: one meerkat standing tall on the sand hill, Sandy peeking; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep48": {"place": "hotdunes", "cam": (960, 540, 1920),
                "actors": [("meerkat_up", 1080, 560, 1.25, False, ""), ("calf", 250, 1120, .95, False, "")],
                "props": [(lambda q: A.guardhill(q), 1080, 1180, 2.0)],
                "words": [("LOOK OUT!", 1530, 400, 125, "sun", 5)]},      # lower and smaller: render-day look found it cut at the right edge and on the nose
}
