"""za_ep56 - Milo's Zoo Adventures: "Who Is Hopping Across the Desert at Night?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo, Mama camel, and a jerboa (a new drawing, no voice: it hops, stops, sits up, swings its tail).
Every morning there are little footprints on the sand near Sandy's camp, and Sandy wants to know who hops there in the night. Guess 1
(Milo's): a ball, bouncing in the night? A ball makes round marks, not footprints with little toes, and a ball cannot bounce all by itself.
Guess 2 (Sandy's): the grasshopper on the little bush? It hops, but it is very, very tiny: these footprints are bigger. Guess 3 (Milo's): a
bird, like Milo? But Milo sleeps in his nest at night, and the footprints come at night. Low moment: Sandy feels a little sad (never crying;
Milo stays). Then Sandy's OWN idea: the footprints come at night, so tonight she will stay up with Mama by the camp, very quiet and still,
and watch. The sun goes down, the moon comes up, and a jerboa hops out on its long back legs. Three fact boards with questions; Sandy SAYS
the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped: Mama is beside Sandy the whole night, the jerboa is
never chased or touched; the copy-me moves are on the spot (hop with both feet, curl up tiny, be still, stand on one foot).
Changed from the premise: "footprints in twos" is drawn (pairs of long little feet) but not said as a fact (no page read describes the
tracks); "not a little bird" became Milo's own guess (a story line: Milo sleeps at night; not said as a bird fact).

FACTS, read at the source on Dec 14 2026, about 9:00-9:10 AM ET by the session's clock (pages fetched by the session's page reader, which
quoted these verbatim, each quote under 125 characters):
 [ADW]  Animal Diversity Web, Jaculus jaculus, lesser Egyptian jerboa (animaldiversity.org/site/accounts/information/Jaculus_jaculus.html; loaded live):
        "Jerboas move by hopping along the terrain with their huge hind legs."   "moves around only at night when it is cooler in the desert."
        "lives in desert and semi-desert areas that can be sandy or stony."   "The tail is very long, 128 to 250 mm, with a clump of hairs at
        the tip which is used for balance."   "Jerboas are a lot like a tiny kangaroo in locomotion and posture."
 [AZ]   A-Z Animals, Jerboa (a-z-animals.com/animals/jerboa/; loaded live): "Very long hind legs and metatarsals for hopping on two legs"
        "Jerboas are mostly solitary, nocturnal, burrow rodents."   "lives in the deserts of Northern Africa and Asia"
        "The long tail is like a prop when standing and is used for balance springing up."
        "They make burrows in the desert sands and spend most of the hot daylight hours sleeping in these cooler spaces."
        "disproportionately long ears, and a long, powerful tail"   "They also have very short arms"
 [DUSA] DesertUSA, The Jerboa (desertusa.com/animals/jerboa.html; loaded live): "Hind legs, typically four times longer than forelegs, designed
        for prodigious leaps"   "Foraging primarily at night, the jerboa eats plants, seeds and insects"   "It often favors arid sandy habitats
        such as the Gobi Desert"   "used for support and balance when standing"   "ears, proportionally large to very large, depending on species"
 [HSW]  HowStuffWorks, jerboa (the reader's stored copy, date unknown): "Jerboas move very much like kangaroos, hopping around on their hind legs"
 [WP]   Wikipedia, Jerboa (the reader's stored copy of Dec 7 2026): "Jerboas use their tails to balance when hopping and as a prop when sitting upright."
        "During the heat of the day, they shelter in burrows."
 Said as facts in the film (three fact boards, questions, recap): a jerboa hops on its long back legs [ADW, AZ, DUSA; HSW stored]; jerboas come
 out at night, when the desert is cool, and in the hot day a jerboa sleeps in a burrow under the sand [ADW, AZ, DUSA; WP stored]; its long tail
 helps it balance [ADW, AZ, DUSA; WP stored]; it lives in the desert [ADW, AZ, DUSA]. Shown and said by Milo: big ears [AZ, DUSA], tiny arms [AZ].
 NOT said as facts: what it eats, how far it jumps (the pages give figures), where on the map it lives, the kangaroo comparison (a kangaroo is not
 in the story), its footprints. That it hops near Sandy's camp is the story's
 (camels and jerboas do share the Gobi in DesertUSA's line, but the film does not say so).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23                # sandflat, rocky
import art_za_ep27                # hotdunes, cactusspot, dusk
import art_za_ep48 as A48         # the little cactus
import art_za_ep56 as A           # the jerboa, footprints, ball, grasshopper bush, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

DES = {"hotdunes", "sandflat", "cactusspot", "rocky", "dusk", "night"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Sandy's or the jerboa's feet would be inside the frame but under 78% of its
    height, the camera's middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46)."""
    if place not in DES: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] in ("sandy", "jb")]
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
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7). Feet above the caption band first (za_ep46)."""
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


EP = {"id": "za_ep56", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Is Hopping Across the Desert at Night?", "thumb_text": "BOING!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is hopping across the desert at night? Every morning there are little footprints on the sand by Sandy's camp, and "
                      "Sandy the baby camel wants to know who made them. Is it a bouncing ball? The little grasshopper? A bird, like Milo? "
                      "Then Sandy has her very own idea: stay up with Mama when the moon comes up, and watch very quietly. A gentle desert "
                      "adventure for ages 2-6 about patience and waiting, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a jerboa hops on its long back legs, that jerboas come out at night when the desert is cool and sleep "
                      "in a burrow under the sand in the hot day, and that a jerboa's long tail helps it balance.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAnimal Diversity Web, University of Michigan (lesser Egyptian jerboa); A-Z Animals (jerboa); "
                      "DesertUSA (the jerboa)."),
      "tags": ["jerboa", "jerboa for kids", "jerboa cartoon", "desert animals for kids", "nocturnal animals for kids", "animals at night",
               "baby camel", "camel for kids", "desert for kids", "hopping animals", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=False: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
JS = .6
JA = lambda x, y=GND, s=JS, f=False: ("jb", "jerboa", x, y, s, f)
STAGES = {
    "sandflat": [SA(480), MI(900, 420)],
    "hotdunes": [SA(790), MI(960, 420), MA(290)],
    "cactusspot": [SA(360), MI(700, 420)],
    "rocky": [SA(360), MI(800, 460)],
    "dusk": [SA(800), MI(1080, 460), MA(420)],
    "night": [SA(740), MI(1060, 540), MA(420), JA(1220)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
TRACK = lambda x, y=GND + 50, s=.7, pid="tr": prop(pid, A.hoptrack, x, y, s)
CAC = lambda x, s=.8: prop("cx", A48.cactus, x, GND + 10, s)
BALL = lambda x, s=.8: prop("bl", A.ball, x, GND + 10, s)
DENT = lambda x, s=.8: prop("dn", A.balldent, x, GND + 40, s)
BUSH = lambda x, s=.9: prop("hb", A.hopper, x, GND + 10, s)
KS = ",".join("#{p}tr-k%d" % k for k in range(6))
DS = ",".join("#{p}dn-d%d" % k for k in range(3))
HIDE_PRINTS = ("fromto", 0.02, KS, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
HIDE_JB = ("fromto", 0.02, "#{p}jb", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")


def PRINTS(at, gap=.3):
    """the footprints appear one pair at a time"""
    return [("fromto", at, KS, {"opacity": 0}, {"opacity": 1, "duration": .12, "stagger": gap}, "little footprints appear on the sand")]


PULSE = lambda at: ("to", at, KS, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3, "stagger": .1}, "the footprints pulse")
EARS = lambda at, n=2: ("to", at, "#{p}jb-ear", {"rotation": -12, "svgOrigin": "40 -310", "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "the big ears twitch")
TAIL = lambda at, n=2: ("to", at, "#{p}jb-tail", {"rotation": 10, "svgOrigin": "-70 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1}, "the long tail swings")
BOUNCE = lambda at, n=4: ("to", at, "#{p}bl-in", {"y": -160, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "power1.out"}, "the ball bounces")
GHOP = lambda at, n=3: ("to", at, "#{p}hb-gh", {"y": -30, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "the grasshopper hops on its twig")


# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep33's (checked by listen.py there and in za_ep48 / za_ep51 / za_ep52; score_za_ep56 plays them under the hook): chord tones over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # hop, hop, across the sand, beneath the moon so bright (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # long back legs and a long, long tail (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Hop, hop, across the sand, beneath the moon so bright! Long back legs, and a long, long tail, a jerboa hops at night!"

JX = 1220        # where the jerboa sits up on the sand, beside Sandy
MEET = [MA(420), SA(740), JA(JX), MI(1400, 520)]
MEET3 = [SA(740), JA(JX), MI(1580, 760)]      # the questions: no Mama, so the answer signs never sit on her head

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: little footprints all over the sand
    S("sandflat", (960, 780, 1500), "Who is hopping across the desert at night? Look! Little footprints, all over the sand!", beat="hook", tag="hook: footprints on the sand",
      cam2=(960, 820, 1300), actors=[], props=[TRACK(420)],
      fx=[PULSE("w:Look!"), PULSE("w:footprints,")],
      words=[("w:hopping", "WHO HOPS HERE?", .5, .24, .66, "sun"), ("w:footprints,", "FOOTPRINTS!", .5, .38, .7, "pill")]),
    S("sandflat", (900, 830, 1100), "Did a big foot make them, or a little foot?", q=True, beat="hook", tag="question: big foot or little foot", pause=3.2,
      cam2=(900, 820, 1340), actors=[], props=[TRACK(420)],
      fx=[("signs", "w:big", ["BIG", "LITTLE"], 1, "wait:1.8"), PULSE("w:little")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Sandy wants to know who hops by her camp in the night
    S("hotdunes", WIDE, "Hello, I'm Milo! This is Sandy, the baby camel, and this is her camp, with Mama.", trans="cut", beat="goal", tag="Sandy's camp",
      cam2=(960, 560, 1800), actors=[SA(790), MI(1100, 420), MA(350)],
      fx=[("hop", "w:Milo!", "milo"), ("hop", "w:Sandy,", "sandy"), ("nod", "w:Mama.", "mama"), ("fly", "w:camp,", "milo", 1160, 440, 1.2)],
      words=[("w:Sandy,", "SANDY", .62, .52, .6, "pill")]),
    S("hotdunes", SC("hotdunes"), "Every morning, there are little footprints by my camp! Who hops here, in the night? I want to find out!", who="sandy", beat="goal", tag="Sandy: I want to find out",
      actors=[SA(790)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Who", -10), ("face", "w:want", "sandy", "happy"), ("hop", "w:find", "sandy")],
      words=[("w:Who", "WHO IS IT?", .24, .52, .62, "sun"), ("w:find", "LET'S FIND OUT!", .24, .66, .5, "pill")]),
    S("sandflat", (900, 640, 1500), "Sandy and Milo follow the footprints. Hop, hop, hop... But there is nobody here. Only footprints, in the sand.", trans="cut", beat="goal", tag="only footprints on the sand",
      cam2=(960, 640, 1400), actors=[SA(160), MI(640, 760)], props=[TRACK(640)],
      fx=[("walk", 0.3, "sandy", 300, 3.0), ("fly", 0.3, "milo", 1180, 870, 2.8), PULSE("w:Hop,"), LOOK("w:nobody", -4), LOOK("w:Only", 18), ("face", "w:Only", "sandy", "wow")],
      words=[("w:nobody", "NOBODY?", .8, .2, .58, "pill"), ("w:Only", "FOOTPRINTS!", .8, .29, .54, "sun")]),
    S("sandflat", (840, 640, 1300), "Can you hop, with both feet together? Hop! Hop! Hop!", q=True, beat="goal", tag="copy me: hop with both feet", pause=3.0,
      cam2=(840, 650, 1500), actors=[SA(640), MI(1100, 840)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hop!:1", "sandy"), ("hop", "w:Hop!:2", "milo"), ("hop", "w:Hop!:3", "sandy"),
          ("hop", "wait:0.4", "milo"), ("hop", "wait:1.2", "sandy"), ("hop", "wait:2.0", "milo")],
      words=[("w:Hop!:1", "HOP, HOP, HOP!", .74, .2, .54, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Milo's guess): a ball, bouncing in the night?
    S("sandflat", WIDE, "Maybe it was a ball, bouncing in the night! Look, here is Sandy's ball. Bounce, bounce, bounce!", trans="cut", beat="obstacle1", tag="Milo: a ball",
      cam2=(900, 600, 1600), actors=[SA(220), MI(600, 520)], props=[DENT(1040), BALL(1500)],
      fx=[("hop", "w:Look,", "milo"), ("to", "w:Look,", "#{p}bl_w", {"x": "-=420", "duration": 2.6, "ease": "sine.out"}, "the ball bounces along"), BOUNCE("w:Look,", 4), LOOK("w:Bounce,:1", 6)],
      words=[("w:ball,", "A BALL?", .72, .22, .6, "pill"), ("w:Bounce,:1", "BOUNCE!", .72, .34, .6, "sun")]),
    S("sandflat", (1100, 860, 1200), "But a ball makes round marks. These footprints have little toes! And a ball cannot bounce, all by itself.", beat="obstacle1", tag="a ball makes round marks",
      cam2=(1100, 860, 1080), actors=[], props=[DENT(560, .8), TRACK(1080, GND + 40, .5)],
      fx=[HIDE_PRINTS, ("to", "w:round", DS, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3, "stagger": .1}, "the round dents pulse"),
          ("fromto", "w:footprints", KS, {"opacity": 0}, {"opacity": 1, "duration": .15, "stagger": .1}, "the footprints show"), PULSE("w:toes!")],
      words=[("w:round", "ROUND", .26, .26, .62, "sun"), ("w:toes!", "LITTLE TOES!", .74, .26, .5, "pill")]),
    S("sandflat", (980, 800, 1000), "Can a ball bounce, all by itself? Yes, or no?", q=True, beat="obstacle1", tag="question: can a ball bounce by itself", pause=3.2,
      cam2=(980, 790, 1200), actors=[], props=[BALL(980)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 2 (Sandy's guess): the grasshopper on the little bush?
    S("cactusspot", WIDE, "Next, they come to a little bush. And on the bush, there is a little grasshopper. Hop!", trans="cut", beat="obstacle2", tag="a grasshopper on a bush",
      cam2=(1000, 600, 1700), actors=[SA(160), MI(520, 520)], props=[BUSH(1160)],
      fx=[("walk", 0.3, "sandy", 260, 2.6), ("fly", 0.4, "milo", 820, 500, 2.0), ("face", "w:grasshopper.", "sandy", "wow"), GHOP("w:Hop!", 2)],
      words=[("w:grasshopper.", "A GRASSHOPPER", .74, .26, .5, "pill")]),
    S("cactusspot", SC("cactusspot", stage=[SA(420)]), "Maybe it was the grasshopper! It hops, too! Hello, little grasshopper.", who="sandy", beat="obstacle2", tag="Sandy: the grasshopper?",
      actors=[SA(420)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Hello,", 8), ("face", "w:Hello,", "sandy", "happy"), ("nod", "w:hops,", "sandy")],
      words=[("w:grasshopper!", "THE GRASSHOPPER?", .26, .34, .5, "sun"), ("w:Hello,", "HELLO!", .26, .5, .62, "pill")]),
    S("cactusspot", (1180, 700, 760), "But the grasshopper is very, very tiny. Its feet are tiny, too. And the footprints are much bigger!", beat="obstacle2", tag="the grasshopper is tiny",
      cam2=(1190, 690, 680), actors=[], props=[BUSH(1160)],
      fx=[GHOP("w:tiny.", 2), ("to", "w:feet", "#{p}hb-gh", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the grasshopper pulses")],
      words=[("w:tiny.", "TINY", .24, .3, .66, "sun"), ("w:bigger!", "BIGGER!", .76, .3, .62, "pill")]),
    S("cactusspot", (1100, 760, 1000), "Is the grasshopper big, or tiny?", q=True, beat="obstacle2", tag="question: big or tiny", pause=3.2,
      cam2=(1140, 760, 1300), actors=[], props=[BUSH(1160)],
      fx=[("signs", "w:big,", ["BIG", "TINY"], 1, "wait:1.8"), GHOP("w:grasshopper", 3)]),
    S("cactusspot", (700, 640, 1300), "Can you curl up tiny, like a grasshopper? Tiny, tiny, tiny!", q=True, beat="obstacle2", tag="copy me: curl up tiny", pause=3.0,
      cam2=(700, 650, 1500), actors=[SA(440), MI(1080, 860)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:curl", "#{p}milo_w", {"scaleY": .8, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 3}, "Milo crouches small"),
          ("nod", "w:Tiny,:1", "sandy"), ("nod", "wait:0.6", "sandy"), ("hop", "wait:1.4", "milo"), ("hop", "wait:2.2", "sandy")],
      words=[("w:Tiny,:1", "TINY!", .78, .2, .62, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3 (Milo's guess): a bird, like Milo? But Milo sleeps at night
    S("rocky", WIDE, "Maybe it was a bird, like me! Birds can hop, hop, hop.", trans="cut", beat="obstacle3", tag="Milo: a bird",
      cam2=(1000, 600, 1700), actors=[SA(300), MI(760, 760)], props=[TRACK(900, GND + 50, .6)],
      fx=[("hop", "w:bird,", "milo"), ("hop", "w:hop,:1", "milo"), ("hop", "w:hop,:2", "milo"), ("hop", "w:hop.", "milo"), ("face", "w:me!", "sandy", "wow"), LOOK("w:Birds", 10)],
      words=[("w:bird,", "A BIRD?", .7, .24, .62, "sun")]),
    S("rocky", MB("rocky", 820, stage=[MI(800, 460)]), "But wait. At night, I am fast asleep, in my nest! And the footprints come at night.", beat="obstacle3", tag="Milo sleeps at night",
      actors=[MI(800, 460)], fx=[("face", 0.02, "milo", "wow"), ("face", "w:asleep,", "milo", "happy"), ("hop", "w:nest!", "milo"), ("nod", "w:night.", "milo")],
      words=[("w:asleep,", "ASLEEP!", .26, .3, .62, "sun"), ("w:night.", "AT NIGHT", .26, .46, .56, "pill")]),
    S("rocky", (840, 640, 1300), "When do the footprints come? In the day, or at night?", q=True, beat="obstacle3", tag="question: day or night", pause=3.2,
      cam2=(860, 640, 1600), actors=[SA(360), MI(1150, 860)],
      fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8"), LOOK("wait:0.6", 10)]),
    # ------------------------------------------------------------ LOW MOMENT: Sandy a little sad (gentle: nobody cries, Milo stays)
    S("rocky", (800, 620, 1400), "Not a ball. Not the grasshopper. Not a bird. Every morning, only footprints are left. Sandy feels a little sad.", beat="low", tag="Sandy a little sad",
      cam2=(820, 630, 1280), actors=[SA(380), MI(800, 860)],
      fx=[("face", 0.02, "sandy", "sad"), LOOK("w:ball.", -8), LOOK("w:grasshopper.", 6), LOOK("w:bird.", -4), ("fly", "w:Every", "milo", 780, 890, 1.6), LOOK("w:only", 14), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .72, .22, .56, "pill")]),
    S("rocky", SC("rocky", 820, stage=[SA(520)]), "Maybe I will never see who it is.", who="sandy", beat="low", tag="Sandy: maybe never",
      actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .26, .4, .62, "pill")]),
    S("rocky", (860, 660, 1200), "It's okay, Sandy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 670, 1120), actors=[SA(520), MI(1040, 800)],
      fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1080, 930, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .78, .2, .56, "sun"), ("w:think,", "LET'S THINK!", .78, .3, .52, "pill")]),
    S("rocky", (740, 620, 1300), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 630, 1600), actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: stay up with Mama tonight and watch
    S("rocky", SC("rocky", 880, stage=[SA(520)]), "I know! The footprints come at night. So tonight, I will stay up with Mama, by our camp. Very quiet, and still. And I will watch!", who="sandy", beat="solution", tag="Sandy's idea: stay up and watch",
      actors=[SA(520)], props=[BULB(300, 620)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:night.", "sandy", "happy"), LOOK("w:Mama,", -8), ("nod", "w:quiet,", "sandy"), ("hop", "w:watch!", "sandy")],
      words=[("w:tonight,", "STAY UP TONIGHT", .26, .34, .46, "pill"), ("w:quiet,", "QUIET AND STILL", .26, .48, .46, "sun")]),
    S("dusk", WIDE, "The sun goes down. The desert gets cool. Sandy and Mama wait, very still. Milo waits too. Quiet, quiet...", trans="cut", beat="solution", tag="waiting at sunset",
      cam2=(900, 600, 1680), actors=[MA(420), SA(800), MI(1080, 460)], props=[CAC(1380)],
      fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:Mama", "mama"), ("fly", "w:Milo", "milo", 1080, 760, 2.0), LOOK("w:cool.", 6), ("face", "w:Quiet,", "milo", "happy")],
      words=[("w:cool.", "COOL", .78, .2, .62, "pill"), ("w:still.", "STILL...", .78, .32, .62, "sun")]),
    S("dusk", (720, 680, 1200), "Can you be very still, like Sandy? Still, still, still.", q=True, beat="solution", tag="copy me: be still", pause=3.0,
      cam2=(720, 690, 1460), actors=[MA(420), SA(800), MI(1160, 760)], props=[CAC(1380)],
      fx=[("face", 0.02, "sandy", "happy"), ("face", "w:Still,", "milo", "happy")],
      words=[("w:Still,", "STILL!", .3, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .4, .6, "pill")]),
    S("night", WIDE, "Now the moon is up. And then... hop, hop, hop! Something small hops out, onto the sand, right next to Sandy!", trans="cut", beat="solution", tag="something hops out at night",
      cam2=(1060, 640, 1560), actors=[MA(420), SA(740), JA(1700)],
      fx=[HIDE_JB, ("face", "w:hop,:1", "sandy", "wow"), ("to", "w:hop,:1", "#{p}jb", {"opacity": 1, "duration": .3}, "a little friend hops in"),
          ("walk", "w:hop,:1", "jb", -480, 1.6), ("hop", "w:hop,:1", "jb"), ("hop", "w:hop,:2", "jb"), ("hop", "w:hop!", "jb"), LOOK("w:Something", 12), ("hop", "w:right", "jb")],
      words=[("w:moon", "THE MOON!", .78, .2, .56, "pill"), ("w:hop,:1", "HOP, HOP!", .78, .32, .62, "sun")]),
    S("night", (1180, 760, 900), "It has long back legs, a long tail, and big ears. It is a jerboa!", beat="solution", tag="it is a jerboa",
      cam2=(1160, 740, 860), actors=[JA(JX)], props=[],
      fx=[("hop", "w:legs,", "jb"), TAIL("w:tail,", 2), EARS("w:ears.", 2), ("face", "w:jerboa!", "jb", "happy"), ("hop", "w:jerboa!", "jb")],
      words=[("w:legs,", "LONG LEGS!", .78, .2, .56, "sun"), ("w:jerboa!", "A JERBOA!", .24, .42, .6, "pill")]),
    S("night", (1100, 640, 1500), "Who hops across the desert at night? A jerboa, or a fish?", q=True, beat="solution", tag="question: jerboa or fish", pause=3.2,
      cam2=(1000, 640, 1830), actors=MEET3,
      fx=[("signs", "w:jerboa,", ["JERBOA", "FISH"], 0, "wait:1.8"), EARS("wait:0.4", 2), ("hop", "wait:1.2", "jb")]),
    S("night", (1160, 760, 1000), "Look at its tiny arms. And look how it hops, on its long back legs. Boing! Boing!", beat="solution", tag="tiny arms and long legs",
      cam2=(1140, 740, 1200), actors=[JA(JX)], props=[],
      fx=[("to", "w:arms.", "#{p}jb-arm", {"rotation": -30, "svgOrigin": "70 -170", "duration": .25, "yoyo": True, "repeat": 3}, "the tiny arms wave"),
          ("hop", "w:Boing!:1", "jb"), ("hop", "w:Boing!:2", "jb"), ("walk", "w:Boing!:1", "jb", 120, 1.0)],
      words=[("w:arms.", "TINY ARMS", .22, .3, .5, "pill"), ("w:Boing!:1", "BOING!", .78, .26, .7, "sun")]),
    S("night", SC("night", 860, stage=[SA(560)]), "So that was you! The friend who hops at night is a jerboa!", who="sandy", beat="solution", tag="Sandy: so that was you",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "wow"), ("hop", "w:you!", "sandy"), ("face", "w:friend", "sandy", "happy"), ("nod", "w:jerboa!", "sandy")],
      words=[("w:you!", "IT WAS YOU!", .26, .3, .56, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 560, 1560), "A jerboa hops, on its long back legs. Boing! Its front legs are tiny, like little arms.", beat="fact", tag="fact: it hops on long back legs",
      cam2=(960, 560, 1440), props=[prop("hp", A.hopboard, 960, 820, .9)],
      fx=[("fromto", "w:hops,", "#{p}hp-jb", {"x": -560, "y": 0}, {"x": 0, "y": 0, "duration": 1.0, "ease": "sine.out"}, "the jerboa hops along the arc"),
          ("to", "w:Boing!", "#{p}hp-jb", {"y": -40, "duration": .2, "yoyo": True, "repeat": 3}, "it bounces"),
          ("to", "w:tiny,", "#{p}hp-jb", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the jerboa pulses")],
      words=[("w:legs.", "LONG BACK LEGS", .5, .22, .5, "pill"), ("w:Boing!", "BOING!", .3, .36, .62, "sun")]),
    S("paper", (960, 600, 1300), "How does a jerboa move? Does it hop, or crawl?", q=True, beat="fact", tag="question: hop or crawl", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hp", A.hopboard, 960, 860, .7)],
      fx=[("signs", "w:hop,", ["HOP", "CRAWL"], 0, "wait:1.8"), ("to", "w:move?", "#{p}hp-jb", {"y": -30, "duration": .2, "yoyo": True, "repeat": 9}, "it hops")]),
    S("paper_blue", (960, 560, 1660), "Jerboas come out at night, when the desert is cool. In the hot day, a jerboa sleeps, in a burrow under the sand!", beat="fact", tag="fact: out at night, asleep in the day",
      cam2=(960, 560, 1560), props=[prop("db", A.dayboard, 960, 560, .82)],
      fx=[("to", "w:night,", "#{p}db-night", {"scale": 1.05, "transformOrigin": "75% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the night picture pulses"),
          ("to", "w:hot", "#{p}db-day", {"scale": 1.05, "transformOrigin": "25% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the day picture pulses")],
      words=[("w:night,", "AT NIGHT", .76, .2, .5, "sun"), ("w:sleeps,", "ASLEEP!", .26, .2, .5, "pill")]),
    S("paper_blue", (960, 600, 1400), "When does a jerboa come out? In the hot day, or at night?", q=True, beat="fact", tag="question: day or night (fact)", pause=3.2,
      cam2=(960, 610, 1700), props=[prop("db", A.dayboard, 960, 640, .66)],
      fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8"), ("to", "w:out?", "#{p}db-night", {"scale": 1.04, "transformOrigin": "75% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the night picture pulses")]),
    S("paper_pink", (960, 560, 1560), "A jerboa has a long, long tail. Its tail helps it balance, so it does not fall over!", beat="fact", tag="fact: the tail helps it balance",
      cam2=(960, 560, 1440), props=[prop("tb", A.tailboard, 960, 600, .74)],
      fx=[("fromto", "w:tail.", "#{p}tb-tl", {"opacity": 0}, {"opacity": 1, "duration": .4}, "the arrow along the tail"),
          ("to", "w:balance,", "#{p}tb-bal", {"rotation": 8, "svgOrigin": "-320 -150", "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the balance rocks")],
      words=[("w:tail.", "LONG TAIL!", .5, .2, .6, "sun"), ("w:balance,", "BALANCE!", .3, .58, .5, "pill")]),
    S("paper_pink", (960, 600, 1300), "What helps a jerboa balance? Its tail, or its nose?", q=True, beat="fact", tag="question: tail or nose", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("tb", A.tailboard, 960, 700, .54)],
      fx=[("signs", "w:tail,", ["TAIL", "NOSE"], 0, "wait:1.8")]),
    S("night", (700, 680, 1300), "Can you balance, on one foot? Arms out, like a long tail! Balance!", q=True, beat="fact", tag="copy me: balance on one foot", pause=3.0,
      cam2=(700, 690, 1560), actors=[SA(520), MI(1000, 720)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:foot?", "#{p}milo_w", {"rotation": 12, "duration": .5, "yoyo": True, "repeat": 5, "transformOrigin": "50% 100%", "ease": "sine.inOut"}, "Milo wobbles and balances"),
          ("nod", "w:Balance!", "sandy"), ("hop", "wait:0.8", "milo"), ("nod", "wait:1.8", "sandy")],
      words=[("w:foot?", "ONE FOOT!", .24, .3, .6, "sun"), ("wait:0.4", "YOUR TURN!", .3, .44, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: friends under the moon; the rhyme and the tune
    S("night", (960, 620, 1700), "Now the jerboa hops a little way, and stops, and waits for Sandy. Sandy walks beside her new friend, under the moon!", trans="cut", beat="ending", tag="Sandy and the jerboa under the moon",
      cam2=(1060, 620, 1600), actors=[SA(560), JA(980), MI(900, 460)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", "w:hops", "jb", 260, 1.2), ("hop", "w:hops", "jb"), EARS("w:waits", 2), ("walk", "w:walks", "sandy", 360, 3.0), ("fly", "w:walks", "milo", 640, 520, 3.0), TAIL("w:moon!", 2)],
      words=[("w:waits", "IT WAITS!", .78, .22, .56, "pill"), ("w:friend,", "FRIENDS!", .78, .34, .62, "sun")]),
    S("night", SC("night", 860, stage=[SA(560)]), "Hooray! I met the jerboa! Waiting quietly, with Mama, was the best way!", who="sandy", beat="ending", tag="Sandy: I met the jerboa",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hooray!", "sandy"), ("hop", "w:jerboa!", "sandy"), LOOK("w:best", -8)],
      words=[("w:Hooray!", "HOORAY!", .26, .3, .7, "sun")]),
    S("night", SC("night", 900, stage=[SA(560)]), RHYME, who="sandy", beat="ending", tag="the jerboa rhyme",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:Hop,:1", -12), LOOK("w:moon", 10), ("nod", "w:legs,", "sandy"), LOOK("w:tail,", -8), ("hop", "w:night!", "sandy")],
      words=[("w:Hop,:1", "HOP, HOP!", .22, .26, .52, "sun"), ("w:legs,", "LONG LEGS!", .22, .4, .46, "pill"), ("w:jerboa", "A JERBOA!", .22, .56, .5, "sun")]),
    S("night", (960, 620, 1840), who="", sing=SING_PLAY, beat="song", tag="song: the jerboa tune", cam2=(1000, 620, 1740),
      actors=MEET,
      fx=[("face", 0.02, "sandy", "happy"), ("fly", TB(1), "milo", 1460, 500, 1.8), ("hop", TB(2), "jb"), ("hop", TB(4), "sandy"), TAIL(TB(5), 2), ("fly", TB(5), "milo", 1340, 540, 1.8),
          ("walk", TB(7), "jb", 160, .8), ("hop", TB(7), "jb"), EARS(TB(9), 2), ("hop", TB(10), "sandy"), ("fly", TB(11), "milo", 1460, 500, 1.8), ("walk", TB(12), "jb", -160, .8), ("hop", TB(12), "jb"), ("hop", TB(13), "sandy")]
         + [("word", TB(0), "HOP, HOP!", {"x": 900, "y": 270, "size": 62, "cls": "sun", "hold": 4.0}),
            ("word", TB(8), "LONG LEGS!", {"x": 900, "y": 270, "size": 56, "cls": "pill", "hold": 4.0})]),
    S("night", MB("night", 820, stage=[MI(900, 520)]), "Sandy, you waited quietly, at night. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(900, 520)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quietly,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .26, .34, .66, "sun")]),
    S("night", (1000, 660, 1500), "Do you remember? How did Sandy meet the jerboa? By waiting quietly, or by running after it?", q=True, beat="ending", tag="question: wait or run", pause=3.2,
      cam2=(960, 660, 1830), actors=MEET3,
      fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:waiting", ["WAIT", "RUN"], 0, "wait:1.8"), EARS("wait:0.6", 2)]),
    S("paper", (960, 600, 1300), "And which legs does a jerboa hop on? Its front legs, or its back legs?", q=True, beat="ending", tag="question: front or back legs", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hp", A.hopboard, 960, 860, .7)],
      fx=[("signs", "w:front", ["FRONT", "BACK"], 1, "wait:1.8"), ("to", "w:hop", "#{p}hp-jb", {"y": -30, "duration": .2, "yoyo": True, "repeat": 9}, "it hops")]),
    S("night", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1720),
      actors=MEET,
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hop,:1", "jb"), ("hop", "w:hop,", "jb"), ("hop", "w:sand,", "milo"), TAIL("w:legs,", 2), EARS("w:tail,", 2), ("hop", "w:night!", "sandy")],
      words=[("w:Hop,:1", "HOP, HOP!", .47, .2, .5, "sun")]),
    S("night", (960, 600, 1840), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(960, 600, 1760),
      actors=MEET,
      fx=[("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("fly", 1.0, "milo", 1460, 560, 1.8), ("hop", 1.4, "jb"), TAIL(2.0, 2), ("hop", 3.2, "sandy")],
      words=[(TB(3), "FRIENDS!", .3, .2, .62, "sun")]),
    S("night", (940, 600, 1640), "What a starry night, with a hoppy new friend! Now it is time to sleep. See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(940, 600, 1840), actors=[MA(480), SA(900), MI(1500, 780)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:starry", "milo"), ("nod", "w:sleep.", "mama"), ("hop", "w:See", "sandy"), ("fly", "w:adventure,", "milo", 1560, 820, 1.2)],
      words=[("w:friend!", "A NEW FRIEND!", .78, .2, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep56:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"]))[1]["cam2"]      # the wider end keeps the feet above the band too

# thumbnail (thumb.py): the promise: the jerboa mid-hop under the moon; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep56": {"place": "night", "cam": (960, 540, 1920),
                "actors": [],
                "props": [(A.jerboa_thumb, 1060, 860, 1.5)],
                "words": [("BOING!", 600, 260, 160, "sun", -5)]},
}
