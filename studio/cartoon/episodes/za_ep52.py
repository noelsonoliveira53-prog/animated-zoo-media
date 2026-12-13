"""za_ep52 - Milo's Zoo Adventures: "Who Is Racing Along the Desert Road?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo, and a greater roadrunner (a new drawing, no voice: it runs, stops, raises its crest, shows its foot).
Something races along the desert road past Sandy's camp in a cloud of dust, very quick, and Sandy wants to know who it is. Each time she and
Milo look, only little footprints are left on the road. Guess 1 (Milo's): a tumbleweed, rolling in the wind? A tumbleweed has no feet: it
cannot make footprints. Guess 2 (Sandy's): a lizard? The lizard is resting on its rock in the sun, it did not move, and it is very little
(the dust cloud was big). Guess 3: the wind? The wind blows sand, but the wind has no feet either. Low moment: every time they look, only
footprints are left; Sandy feels a little sad (never crying; Milo stays). Then Sandy's OWN idea: the footprints go along the road, so she
will wait by the little cactus beside the road, very quiet and still, and watch. The dust cloud comes, and stops right beside her: a
roadrunner! Three fact boards with questions; Sandy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or
trapped: the roadrunner is never chased or touched, Mama camel is at the camp, the lizard rests on its rock the whole time; the copy-me moves
are on the spot (run on the spot, roll your arms, keep still, make an X with your arms).
Changed from the premise: "beep-free" came out (no cartoon sound); "roadrunners live in the deserts of North America" came out of the film
(Sandy's desert is the story's own; camels and roadrunners do not share one desert, as za_ep48 did for meerkats).

FACTS, read at the source on Dec 12 2026, about 7:50-8:00 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim, each quote under 125 characters):
 [AUD]  Audubon Guide to North American Birds, Greater Roadrunner (audubon.org/field-guide/bird/greater-roadrunner; loaded live):
        "The Greater Roadrunner walks and runs on the ground, flying only when necessary."   "It can run 15 miles per hour"
        "known by its long tail and expressive crest."   "Its shaggy crest may be raised or lowered."   "Deserts, open country with scattered brush."
 [AAB]  Cornell Lab, All About Birds, Greater Roadrunner overview (allaboutbirds.org/guide/Greater_Roadrunner/overview; loaded live):
        "As they run, they hold their lean frames nearly parallel to the ground and rudder with their long tails."
        "The roadrunner's distinctive X-shaped footprint—with two toes pointing forward and two backward"   "with a bushy blue-black crest"
 [AABL] All About Birds, life history (blog.allaboutbirds.org/guide/Greater_Roadrunner/lifehistory; loaded live):
        "Although agile on the ground, roadrunners don't fly well."   "flying is limited to gliding from a nest or perch to the ground, or between perches."
        "they erect their crest and reveal a bright orange patch of skin behind the eye."
 [ASDM] Arizona-Sonora Desert Museum, Greater Roadrunner (desertmuseum.org/books/nhsd_roadrunner_new.php; loaded live):
        "It is capable of running very rapidly across the ground (15 mph) and rarely flies."   "It can fly, but usually doesn't."
        "(it has 2 toes pointing forward and 2 toes backward)"   "The adult uses its long tail as a rudder for maneuvering while running."
 [NWF]  National Wildlife Federation, Greater Roadrunner (nwf.org/Educational-Resources/Wildlife-Guide/Birds/Greater-Roadrunner; loaded live):
        "They are quick on the ground without losing their ability to fly, and will fly short distances to perch on branches, posts, and rocks."
        "The tail is long and sticks out to help the roadrunner balance when standing and running."   "a crest at the top of the head that can puff up"
 [NG]   National Geographic, Greater Roadrunner (nationalgeographic.com/animals/birds/facts/greater-roadrunner; loaded live):
        "Roadrunners aren't great flyers"   "Greater roadrunners have zygodactyl feet, with two toes in front and two in back."
        "Their resulting x-shaped footprints means you can't tell which way they went."   "Their long green and purple tail feathers serve as a rudder as they run."
        "a shaggy head crest that the animals can raise up and down to communicate with each other."
 [NPS]  National Park Service, White Sands, Roadrunner (nps.gov/whsa/learn/nature/roadrunner.htm; the reader's stored copy of Dec 11 2026, page last
        updated Aug 21 2020): "four toes—two pointing forward and two pointing backward."   "a rather distinctive X-shaped footprint."
        "They can fly for short distances but prefer to remain on the ground"
 [ADW]  Animal Diversity Web, Geococcyx californianus (the reader's stored copy of Dec 12 2026): "they prefer to walk or run and will fly only
        when absolutely necessary."   "The long tail is used for steering, braking, and balancing."
 Said as facts in the film (three fact boards, questions, recap): a roadrunner is a bird, and it runs very fast along the ground [AUD, AAB, ASDM,
 NWF]; a roadrunner can fly a little, but it would rather run [AUD, AABL, ASDM, NWF, NG; NPS, ADW stored]; its footprint looks like an X, with
 two toes in front and two toes in back [AAB, NG, ASDM; NPS stored]. Shown and said by Milo: its long tail helps it steer when it runs [AAB,
 ASDM, NG, NWF]; its crest goes up and down [AUD, NG, NWF]. Drawn: the dark crest [AAB], the orange patch behind the eye [AABL], the long tail.
 NOT said as facts: speed figures (the pages give 15, 17, 20 and 25 mph), what it eats (lizards, snakes, mice: not for this story; the lizard
 of guess 2 rests on its rock and the roadrunner never goes near it), where it lives, sunbathing, the cartoon's sound. That it "races along the
 road past Sandy's camp" and "stops beside her" is the story's ("races along roads, streambeds, and well-worn paths": AABL).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep13 as A13         # think_bulb
import art_za_ep23                # sandflat, rocky
import art_za_ep27                # hotdunes, cactusspot
import art_za_ep48 as A48         # the little cactus
import art_za_ep52 as A           # the roadrunner, the desert road, dust, footprints, tumbleweed, lizard, wind, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

DES = {"desertroad", "hotdunes", "sandflat", "cactusspot", "rocky"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Sandy's or the roadrunner's feet would be inside the frame but under 78% of its
    height, the camera's middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46)."""
    if place not in DES: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] in ("sandy", "rr")]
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


EP = {"id": "za_ep52", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Is Racing Along the Desert Road?", "thumb_text": "WHOOSH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is racing along the desert road? Something whooshes past Sandy's camp in a big cloud of dust, very quick, and Sandy "
                      "the baby camel wants to know who it is. Is it a tumbleweed? A lizard? The wind? Every time Sandy and Milo look, only "
                      "little footprints are left on the road. Then Sandy has her very own idea. A gentle desert adventure for ages 2-6 about "
                      "waiting quietly and watching, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a roadrunner is a bird that runs very fast along the ground, that it can fly a little but would rather "
                      "run, and that its footprint looks like an X, with two toes in front and two toes in back.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAudubon Guide to North American Birds (greater roadrunner); Cornell Lab of Ornithology, "
                      "All About Birds (greater roadrunner); Arizona-Sonora Desert Museum (greater roadrunner); National Wildlife Federation "
                      "(greater roadrunner); National Geographic (greater roadrunner)."),
      "tags": ["roadrunner", "roadrunner for kids", "roadrunner bird", "roadrunner cartoon", "desert birds for kids", "baby camel", "camel for kids",
               "desert animals for kids", "desert for kids", "bird footprints", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=False: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.68: ("milo", "milo", x, y, s, False, True)
RS = .42
RRA = lambda x, y=GND, s=RS, f=False: ("rr", "roadrunner", x, y, s, f)
STAGES = {
    "desertroad": [SA(420), MI(760, 460), RRA(1300)],
    "hotdunes": [SA(790), MI(960, 420), MA(290)],
    "sandflat": [SA(480), MI(900, 420)],
    "rocky": [SA(360), MI(800, 460)],
    "cactusspot": [SA(360), MI(700, 420)],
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
DUST = lambda x, y=GND + 20, s=.9, pid="dc": prop(pid, A.dust, x, y, s)
TRACK = lambda x, y=GND + 50, s=.7, pid="tr": prop(pid, A.xtrack, x, y, s)
XP = lambda x, y=GND + 40, s=1.0, pid="xp", h=False: prop(pid, A.xprint, x, y, s, h)
CAC = lambda x, s=.8: prop("cx", A48.cactus, x, GND + 10, s)
KS = ",".join("#{p}tr-k%d" % k for k in range(6))


def RACE(at, dx=2200, d=1.3, pid="dc"):
    """the dust cloud races across: it moves dx in d seconds and its puffs bubble"""
    return [("to", at, "#{p}%s_w" % pid, {"x": f"+={dx}", "duration": d, "ease": "power1.inOut"}, "the dust cloud races along the road"),
            ("to", at, "#{p}%s-a,#{p}%s-b,#{p}%s-c" % (pid, pid, pid), {"scale": 1.12, "transformOrigin": "50% 100%", "duration": .16, "yoyo": True, "repeat": 7, "stagger": .05}, "the puffs bubble")]


def PRINTS(at, gap=.12):
    """the footprints appear one by one behind the cloud"""
    return [("fromto", at, KS, {"opacity": 0}, {"opacity": 1, "duration": .12, "stagger": gap}, "little footprints appear on the road")]


HIDE_PRINTS = ("fromto", 0.02, KS, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
CREST = lambda at, n=2: ("to", at, "#{p}rr-crest", {"rotation": -26, "svgOrigin": "150 -440", "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "the crest goes up and down")
TAIL = lambda at, n=2: ("to", at, "#{p}rr-tail", {"rotation": 14, "svgOrigin": "-140 -250", "duration": .25, "yoyo": True, "repeat": 2 * n - 1}, "the long tail swings")
STAMP = lambda at: ("to", at, "#{p}rr-fl", {"rotation": -30, "svgOrigin": "30 -212", "duration": .3, "yoyo": True, "repeat": 1}, "the roadrunner lifts its foot")
ROLL = lambda at, pid="tw", n=4: ("to", at, "#{p}%s-in" % pid, {"rotation": "+=360", "transformOrigin": "50% 50%", "duration": .8, "repeat": n - 1, "ease": "none"}, "the tumbleweed turns")
TW = lambda x, s=.8: prop("tw", A.tumbleweed, x, GND + 10, s)
LIZ = lambda x, s=.8: prop("lz", A.lizard, x, GND + 10, s)
WIND = lambda x, y, s=.9: prop("wd", A.sandwind, x, y, s, True)
BLOW = lambda at, n=3: [("to", at, "#{p}wd", {"opacity": 1, "duration": .3}, "a gust of wind"),
                        ("fromto", at, "#{p}wd-in", {"x": -120}, {"x": 160, "duration": 1.4, "repeat": n - 1, "ease": "sine.inOut"}, "the wind blows along the ground")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep33's (checked by listen.py there and in za_ep48 / za_ep51; score_za_ep52 plays them under the hook): chord tones over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # zoom, zoom, along the road, quick as quick can be (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # two toes in front, and two in back (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Zoom, zoom, along the road, as quick as quick can be! Two toes in front, and two in back, an X for you and me!"

ROADX = 1340        # where the roadrunner stops on the road, beside Sandy and the little cactus
MEET = [SA(560), RRA(ROADX), MI(900, 520)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: a dust cloud races along the desert road
    S("desertroad", WIDE, "Who is racing along the desert road? Whoosh! Something very quick!", beat="hook", tag="hook: a dust cloud races along the road",
      cam2=(960, 600, 1700), actors=[], props=[TRACK(260), DUST(60)],
      fx=[HIDE_PRINTS] + RACE(0.1, 1900, 2.6) + PRINTS(0.5, .32),
      words=[("w:racing", "WHO IS IT?", .5, .24, .7, "sun"), ("w:Whoosh!", "WHOOSH!", .5, .38, .8, "pill")]),
    S("desertroad", (900, 830, 1100), "Was it slow, or fast? Look, it left little footprints!", q=True, beat="hook", tag="question: slow or fast", pause=3.2,
      cam2=(900, 820, 1340), actors=[], props=[TRACK(260)],
      fx=[("signs", "w:slow,", ["SLOW", "FAST"], 1, "wait:1.8"), ("to", "w:footprints!", KS, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3, "stagger": .1}, "the footprints pulse")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Sandy wants to know who it is
    S("hotdunes", WIDE, "Hello, I'm Milo! This is Sandy, the baby camel, and this is her camp, with Mama.", trans="cut", beat="goal", tag="Sandy's camp",
      cam2=(960, 560, 1800), actors=[SA(790), MI(1100, 420), MA(350)],
      fx=[("hop", "w:Milo!", "milo"), ("hop", "w:Sandy,", "sandy"), ("nod", "w:Mama.", "mama"), ("fly", "w:camp,", "milo", 1160, 440, 1.2)],
      words=[("w:Sandy,", "SANDY", .62, .52, .6, "pill")]),
    S("hotdunes", SC("hotdunes"), "Something raced past my camp, so fast! Who is it? I want to find out!", who="sandy", beat="goal", tag="Sandy: I want to find out",
      actors=[SA(790)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Who", -10), ("face", "w:want", "sandy", "happy"), ("hop", "w:find", "sandy")],
      words=[("w:Who", "WHO IS IT?", .24, .52, .62, "sun"), ("w:find", "LET'S FIND OUT!", .24, .66, .5, "pill")]),
    S("desertroad", (900, 640, 1500), "Sandy and Milo walk to the desert road. But there is nobody here. Only little footprints, in the sand.", trans="cut", beat="goal", tag="only footprints on the road",
      cam2=(960, 640, 1400), actors=[SA(160), MI(380, 520)], props=[TRACK(640)],
      fx=[("walk", 0.3, "sandy", 300, 3.0), ("fly", 0.3, "milo", 760, 560, 2.8), LOOK("w:nobody", -4), LOOK("w:footprints,", 18), ("face", "w:Only", "sandy", "wow")],
      words=[("w:nobody", "NOBODY?", .62, .22, .66, "pill"), ("w:footprints,", "FOOTPRINTS!", .62, .34, .62, "sun")]),
    S("desertroad", (840, 640, 1300), "Can you run, like the quick friend? Run on the spot! Run, run, run!", q=True, beat="goal", tag="copy me: run on the spot", pause=3.0,
      cam2=(840, 650, 1500), actors=[SA(640), MI(1100, 840)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", "w:spot!", "sandy", 0, 2.4), ("hop", "w:Run,:1", "milo"), ("hop", "w:run,", "milo"), ("hop", "w:run!", "milo"),
          ("hop", "wait:0.4", "sandy"), ("hop", "wait:1.2", "milo"), ("hop", "wait:2.0", "sandy")],
      words=[("w:spot!", "RUN, RUN, RUN!", .74, .2, .54, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Milo's guess): a tumbleweed rolling in the wind?
    S("sandflat", WIDE, "Maybe it was a tumbleweed, rolling in the wind! Look, here comes one. Roll, roll, roll!", trans="cut", beat="obstacle1", tag="Milo: a tumbleweed",
      cam2=(900, 600, 1600), actors=[SA(220), MI(600, 520)], props=[TW(1500)],
      fx=[("hop", "w:Look,", "milo"), ("to", "w:Look,", "#{p}tw_w", {"x": "-=520", "duration": 3.2, "ease": "sine.out"}, "the tumbleweed rolls in"), ROLL("w:Look,", "tw", 4), LOOK("w:Roll,:1", 6)],
      words=[("w:tumbleweed,", "A TUMBLEWEED?", .5, .22, .6, "pill"), ("w:Roll,:1", "ROLL, ROLL!", .5, .34, .56, "sun")]),
    S("sandflat", (980, 760, 1000), "But a tumbleweed has no feet. It cannot make footprints. And it is not so quick.", beat="obstacle1", tag="a tumbleweed has no feet",
      cam2=(980, 760, 900), actors=[MI(1240, 640)], props=[TW(980)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:feet.", "milo"), ROLL("w:tumbleweed", "tw", 2), ("fly", "w:cannot", "milo", 1260, 620, 1.0), ("hop", "w:quick.", "milo")],
      words=[("w:feet.", "NO FEET!", .26, .34, .62, "sun"), ("w:footprints.", "NO FOOTPRINTS", .26, .5, .48, "pill")]),
    S("sandflat", (700, 640, 1300), "Can you roll your arms, like a tumbleweed? Roll, roll, roll!", q=True, beat="obstacle1", tag="copy me: roll your arms", pause=3.0,
      cam2=(700, 650, 1500), actors=[SA(440), MI(1080, 860)],
      fx=[("face", 0.02, "sandy", "happy"), ("to", "w:roll:1", "#{p}milo_w", {"rotation": 20, "duration": .3, "yoyo": True, "repeat": 7, "transformOrigin": "50% 50%"}, "Milo rocks round"),
          ("hop", "w:Roll,", "sandy"), ("nod", "wait:0.6", "sandy"), ("hop", "wait:1.4", "milo"), ("hop", "wait:2.2", "sandy")],
      words=[("w:Roll,", "ROLL, ROLL!", .78, .2, .6, "sun")]),
    S("sandflat", (980, 800, 900), "Does a tumbleweed have feet? Yes, or no?", q=True, beat="obstacle1", tag="question: a tumbleweed with feet", pause=3.2,
      cam2=(980, 790, 1200), actors=[], props=[TW(980)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ROLL("w:tumbleweed", "tw", 5)]),
    # ------------------------------------------------------------ OBSTACLE 2 (Sandy's guess): a lizard?
    S("rocky", WIDE, "Next, they come to a rock. And on the rock, there is a little lizard, resting in the sun.", trans="cut", beat="obstacle2", tag="a lizard on a rock",
      cam2=(1000, 600, 1700), actors=[SA(160), MI(520, 520)], props=[LIZ(1160)],
      fx=[("walk", 0.3, "sandy", 260, 2.6), ("fly", 0.4, "milo", 760, 560, 2.0), ("face", "w:lizard,", "sandy", "wow"),
          ("to", "w:resting", "#{p}lz-lz", {"y": "-=6", "duration": .5, "yoyo": True, "repeat": 3}, "the lizard breathes in the sun")],
      words=[("w:lizard,", "A LIZARD", .5, .22, .56, "pill")]),
    S("rocky", SC("rocky", stage=[SA(420)]), "Maybe it was the lizard! Hello, little lizard. Were you racing on the road?", who="sandy", beat="obstacle2", tag="Sandy: the lizard?",
      actors=[SA(420)], fx=[("face", 0.02, "sandy", "wow"), LOOK("w:Hello,", 8), ("face", "w:Hello,", "sandy", "happy"), ("nod", "w:road?", "sandy")],
      words=[("w:lizard!", "THE LIZARD?", .26, .34, .62, "sun"), ("w:Hello,", "HELLO!", .26, .5, .62, "pill")]),
    S("rocky", (1160, 760, 900), "But the lizard did not move at all. It is resting, on its warm rock. And it is very little. The dust cloud was big!", beat="obstacle2", tag="the lizard did not move",
      cam2=(1160, 760, 820), actors=[], props=[LIZ(1160)],
      fx=[("to", "w:move", "#{p}lz-lz", {"y": "-=6", "duration": .5, "yoyo": True, "repeat": 5}, "the lizard breathes"),
          ("to", "w:little.", "#{p}lz-lz", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the lizard pulses")],
      words=[("w:move", "STILL", .22, .3, .62, "sun"), ("w:little.", "LITTLE", .22, .46, .62, "pill"), ("w:big!", "BIG!", .78, .3, .8, "sun")]),
    S("rocky", (1000, 760, 1000), "Is the lizard big, or little?", q=True, beat="obstacle2", tag="question: big or little", pause=3.2,
      cam2=(1100, 760, 1300), actors=[], props=[LIZ(1160)],
      fx=[("signs", "w:big,", ["BIG", "LITTLE"], 1, "wait:1.8"), ("to", "w:lizard", "#{p}lz-lz", {"y": "-=6", "duration": .5, "yoyo": True, "repeat": 7}, "the lizard breathes")]),
    # ------------------------------------------------------------ OBSTACLE 3: the wind? The wind has no feet
    S("cactusspot", WIDE, "Then, whoosh! The wind blows the sand. Maybe it was the wind!", trans="cut", beat="obstacle3", tag="the wind blows",
      cam2=(1000, 600, 1700), actors=[SA(300), MI(760, 480)], props=[WIND(1160, 820)],
      fx=BLOW("w:whoosh!", 3) + [("face", "w:wind!", "sandy", "wow"), LOOK("w:sand.", 10), ("hop", "w:Maybe", "milo")],
      words=[("w:wind", "WHOOSH!", .64, .24, .66, "sun"), ("w:Maybe", "THE WIND?", .64, .36, .6, "pill")]),
    S("cactusspot", (1100, 780, 1100), "But the wind has no feet, too. The wind cannot make footprints. And look, the footprints go on, along the road.", beat="obstacle3", tag="the wind has no feet",
      cam2=(1100, 780, 1000), actors=[], props=[WIND(1000, 820), TRACK(760, GND + 60)],
      fx=BLOW(0.1, 4) + [("to", "w:look,", KS, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3, "stagger": .1}, "the footprints pulse")],
      words=[("w:feet,", "NO FEET!", .3, .3, .62, "sun"), ("w:footprints", "FOOTPRINTS", .7, .3, .52, "pill")]),
    S("cactusspot", (1100, 800, 1000), "Can the wind make footprints? Yes, or no?", q=True, beat="obstacle3", tag="question: can the wind make footprints", pause=3.2,
      cam2=(1100, 790, 1300), actors=[], props=[WIND(1000, 820), TRACK(760, GND + 60)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")] + BLOW("w:wind", 4)),
    # ------------------------------------------------------------ LOW MOMENT: Sandy a little sad (gentle: nobody cries, Milo stays)
    S("cactusspot", (800, 620, 1400), "Not a tumbleweed. Not a lizard. Not the wind. Every time they look, only footprints are left. Sandy feels a little sad.", beat="low", tag="Sandy a little sad",
      cam2=(820, 630, 1280), actors=[SA(380), MI(800, 860)],
      fx=[("face", 0.02, "sandy", "sad"), LOOK("w:tumbleweed.", -8), LOOK("w:lizard.", 6), LOOK("w:wind.", -4), ("fly", "w:Every", "milo", 780, 890, 1.6), LOOK("w:only", 14), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .72, .22, .56, "pill")]),
    S("cactusspot", SC("cactusspot", 820, stage=[SA(520)]), "Maybe I will never see who it is.", who="sandy", beat="low", tag="Sandy: maybe never",
      actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .26, .4, .62, "pill")]),
    S("cactusspot", (860, 660, 1200), "It's okay, Sandy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 670, 1120), actors=[SA(520), MI(1040, 800)],
      fx=[("face", 0.02, "sandy", "sad"), ("fly", 0.2, "milo", 1060, 900, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "sandy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .76, .2, .56, "sun"), ("w:think,", "LET'S THINK!", .76, .3, .52, "pill")]),
    S("cactusspot", (740, 620, 1300), "How does Sandy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 630, 1600), actors=[SA(520)], fx=[("face", 0.02, "sandy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: wait by the road, quiet and still, and watch
    S("cactusspot", SC("cactusspot", 880, stage=[SA(520)]), "I know! The footprints go along the road. So I will wait by the road, next to the little cactus. Very quiet, and still. And I will watch!", who="sandy", beat="solution", tag="Sandy's idea: wait by the road",
      actors=[SA(520)], props=[BULB(300, 620)],
      fx=[("face", 0.02, "sandy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:road.", "sandy", "happy"), LOOK("w:wait", -8), ("nod", "w:quiet,", "sandy"), ("hop", "w:watch!", "sandy")],
      words=[("w:wait", "WAIT BY THE ROAD", .26, .34, .46, "pill"), ("w:quiet,", "QUIET AND STILL", .26, .48, .46, "sun")]),
    S("desertroad", WIDE, "So Sandy waits by the road, next to the little cactus. She is very still. Milo is very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="Sandy waits by the road",
      cam2=(880, 600, 1680), actors=[SA(300), MI(620, 470)], props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.3, "sandy", 260, 3.0), ("fly", 0.4, "milo", 980, 560, 2.6), LOOK("w:She", 0), ("face", "w:Quiet,", "milo", "happy")],
      words=[("w:cactus.", "BY THE CACTUS", .5, .22, .52, "pill"), ("w:still.", "STILL...", .5, .34, .62, "sun")]),
    S("desertroad", (620, 680, 1200), "Can you be very still, like Sandy? Still, still, still.", q=True, beat="solution", tag="copy me: be still", pause=3.0,
      cam2=(620, 690, 1460), actors=[SA(560), MI(980, 560)], props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), ("face", "w:Still,", "milo", "happy")],
      words=[("w:Still,", "STILL!", .2, .3, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .44, .6, "pill")]),
    S("desertroad", WIDE, "And then, here comes the dust cloud again! Whoosh! It races along the road, and it stops, right next to Sandy!", beat="solution", tag="the dust cloud stops by Sandy",
      cam2=(1100, 640, 1500), actors=[SA(560), MI(980, 560), RRA(ROADX)], props=[CAC(840), DUST(-500)],
      fx=[("fromto", 0.02, "#{p}rr", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("face", "w:Whoosh!", "sandy", "wow")]
         + RACE("w:here", 1900, 2.6) + [("to", "w:stops,", "#{p}rr", {"opacity": 1, "duration": .3}, "the cloud clears: a bird"),
                                        ("to", "w:stops,", "#{p}dc", {"opacity": 0, "duration": 1.0}, "the dust settles"), LOOK("w:right", 10)],
      words=[("w:Whoosh!", "WHOOSH!", .62, .22, .7, "sun"), ("w:stops,", "STOP!", .82, .34, .7, "pill")]),
    S("desertroad", (1300, 760, 900), "It is a bird, with long legs, and a long tail. It is a roadrunner!", beat="solution", tag="it is a roadrunner",
      cam2=(1320, 760, 800), actors=[RRA(ROADX)], props=[],
      fx=[CREST("w:bird,", 2), TAIL("w:tail.", 2), CREST("w:roadrunner!", 3), ("face", "w:roadrunner!", "rr", "happy")],
      words=[("w:bird,", "A BIRD!", .22, .3, .7, "sun"), ("w:roadrunner!", "A ROADRUNNER!", .5, .2, .5, "pill")]),
    S("desertroad", (1100, 640, 1500), "Who was racing along the road? A roadrunner, or a rabbit?", q=True, beat="solution", tag="question: roadrunner or rabbit", pause=3.2,
      cam2=(1000, 640, 1830), actors=MEET, props=[CAC(840)],
      fx=[("signs", "w:roadrunner,", ["ROADRUNNER", "RABBIT"], 0, "wait:1.8"), CREST("wait:0.4", 2), TAIL("wait:1.2", 2)]),
    S("desertroad", (1320, 760, 1000), "Look at its crest. Up, and down! And its long tail helps it steer, when it runs.", beat="solution", tag="the crest and the tail",
      cam2=(1300, 740, 1200), actors=[RRA(ROADX)], props=[],
      fx=[CREST("w:Up,", 1), CREST("w:down!", 1), TAIL("w:tail", 2), ("walk", "w:steer,", "rr", 120, 1.0)],
      words=[("w:Up,", "UP, DOWN!", .8, .26, .56, "sun"), ("w:steer,", "A LONG TAIL", .2, .3, .5, "pill")]),
    S("desertroad", (1380, 820, 800), "And look at its foot. Two toes in front, and two toes in back! So its footprint looks like an X.", beat="solution", tag="the X foot",
      cam2=(1400, 820, 720), actors=[RRA(ROADX + 120)], props=[XP(ROADX + 300, GND + 30, 1.0, "xp", True)],
      fx=[STAMP("w:foot."), ("to", "w:X.", "#{p}xp", {"opacity": 1, "duration": .3}, "an X footprint"), ("to", "w:X.", "#{p}xp", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3, "delay": .3}, "the X pulses")],
      words=[("w:front,", "TWO IN FRONT", .22, .26, .48, "sun"), ("w:back!", "TWO IN BACK", .22, .4, .48, "pill"), ("w:X.", "AN X!", .78, .26, .7, "sun")]),
    S("desertroad", SC("desertroad", 860, stage=[SA(560)]), "So that was you! The quick friend on the road is a roadrunner!", who="sandy", beat="solution", tag="Sandy: so that was you",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "wow"), ("hop", "w:you!", "sandy"), ("face", "w:quick", "sandy", "happy"), ("nod", "w:roadrunner!", "sandy")],
      words=[("w:you!", "IT WAS YOU!", .26, .3, .56, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 560, 1560), "A roadrunner is a bird. And it runs very fast, along the ground!", beat="fact", tag="fact: a bird that runs",
      cam2=(960, 560, 1440), props=[prop("rb", A.runboard, 960, 820, .9)],
      fx=[("to", "w:bird.", "#{p}rb-rr", {"y": -16, "duration": .22, "yoyo": True, "repeat": 3}, "the roadrunner bounces"),
          ("fromto", "w:runs", "#{p}rb-sl", {"x": 60, "opacity": .3}, {"x": -40, "opacity": 1, "duration": .3, "repeat": 7, "yoyo": True}, "speed lines"),
          ("to", "w:ground!", "#{p}rb-rr", {"y": -12, "duration": .18, "yoyo": True, "repeat": 5}, "it runs")],
      words=[("w:bird.", "A BIRD!", .5, .22, .62, "pill"), ("w:fast,", "SO FAST!", .5, .34, .7, "sun")]),
    S("paper", (960, 600, 1300), "Does a roadrunner run, or swim?", q=True, beat="fact", tag="question: run or swim", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("rb", A.runboard, 960, 860, .7)],
      fx=[("signs", "w:run,", ["RUN", "SWIM"], 0, "wait:1.8"), ("to", "w:roadrunner", "#{p}rb-rr", {"y": -12, "duration": .2, "yoyo": True, "repeat": 9}, "it runs")]),
    S("paper_blue", (960, 560, 1660), "A roadrunner can fly, a little. It can glide down, from a post. But it would rather run!", beat="fact", tag="fact: it can fly but would rather run",
      cam2=(960, 560, 1560), props=[prop("fb", A.flyboard, 960, 800, .82)],
      fx=[("fromto", "w:glide", "#{p}fb-fly", {"x": -40, "y": -40}, {"x": 20, "y": 30, "duration": 1.2, "ease": "sine.inOut"}, "it glides down"),
          ("to", "w:fly,", "#{p}fb-fly", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the gliding bird pulses"),
          ("to", "w:run!", "#{p}fb-run", {"y": -14, "duration": .2, "yoyo": True, "repeat": 5}, "the running bird bounces")],
      words=[("w:little.", "A LITTLE", .3, .22, .52, "pill"), ("w:run!", "RUN!", .72, .26, .8, "sun")]),
    S("paper_blue", (960, 600, 1400), "What does a roadrunner do the most? Fly, or run?", q=True, beat="fact", tag="question: fly or run", pause=3.2,
      cam2=(960, 610, 1700), props=[prop("fb", A.flyboard, 960, 860, .66)],
      fx=[("signs", "w:Fly,", ["FLY", "RUN"], 1, "wait:1.8"), ("to", "w:most?", "#{p}fb-run", {"y": -14, "duration": .2, "yoyo": True, "repeat": 9}, "the running bird bounces")]),
    S("paper_pink", (960, 560, 1560), "A roadrunner's footprint looks like an X. Two toes in front, and two toes in back!", beat="fact", tag="fact: the X footprint",
      cam2=(960, 560, 1440), props=[prop("tb", A.toeboard, 960, 600, .74)],
      fx=[("to", "w:X.", "#{p}tb-front,#{p}tb-back", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the X pulses"),
          ("to", "w:front,", "#{p}tb-front", {"scale": 1.15, "transformOrigin": "0% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the front toes"),
          ("to", "w:back!", "#{p}tb-back", {"scale": 1.15, "transformOrigin": "100% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the back toes")],
      words=[("w:X.", "AN X!", .78, .3, .7, "sun"), ("w:front,", "2 IN FRONT", .2, .3, .46, "pill"), ("w:back!", "2 IN BACK", .2, .44, .46, "sun")]),
    S("paper_pink", (960, 600, 1300), "How many toes are in front? One, or two?", q=True, beat="fact", tag="question: one or two toes", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("tb", A.toeboard, 960, 700, .54)],
      fx=[("signs", "w:One,", ["ONE", "TWO"], 1, "wait:1.8"), ("to", "w:front?", "#{p}tb-front", {"scale": 1.12, "transformOrigin": "0% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the front toes")]),
    S("desertroad", (700, 680, 1300), "Can you make an X, with your arms? Cross them, like this! An X!", q=True, beat="fact", tag="copy me: make an X", pause=3.0,
      cam2=(700, 690, 1560), actors=[SA(520), MI(980, 560)], props=[XP(820, GND + 40, 1.3)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:X,", "milo"), ("to", "w:this!", "#{p}xp", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the X pulses"),
          ("hop", "w:X!", "sandy"), ("hop", "wait:0.8", "milo"), ("nod", "wait:1.8", "sandy")],
      words=[("w:X,", "AN X!", .24, .3, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .44, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: friends on the road; the rhyme and the tune
    S("desertroad", (960, 620, 1700), "Now the roadrunner runs a little way, and stops, and waits for Sandy. Sandy walks along the road, with her new friend!", trans="cut", beat="ending", tag="Sandy and the roadrunner on the road",
      cam2=(1060, 620, 1600), actors=[SA(360), RRA(820), MI(560, 500)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", "w:runs", "rr", 420, 1.0), CREST("w:waits", 2), ("walk", "w:walks", "sandy", 360, 3.0), ("fly", "w:walks", "milo", 960, 520, 3.0), TAIL("w:friend!", 2)],
      words=[("w:waits", "IT WAITS!", .72, .22, .56, "pill"), ("w:friend!", "FRIENDS!", .72, .34, .62, "sun")]),
    S("desertroad", SC("desertroad", 860, stage=[SA(560)]), "Hooray! I met the roadrunner! Waiting quietly, by the road, was the best way!", who="sandy", beat="ending", tag="Sandy: I met the roadrunner",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hooray!", "sandy"), ("hop", "w:roadrunner!", "sandy"), LOOK("w:best", -8)],
      words=[("w:Hooray!", "HOORAY!", .26, .3, .7, "sun")]),
    S("desertroad", SC("desertroad", 900, stage=[SA(560)]), RHYME, who="sandy", beat="ending", tag="the roadrunner rhyme",
      actors=[SA(560)], fx=[("face", 0.02, "sandy", "happy"), LOOK("w:Zoom,:1", -12), LOOK("w:road,", 10), ("nod", "w:Two:1", "sandy"), LOOK("w:back,", -8), ("hop", "w:me!", "sandy")],
      words=[("w:Zoom,:1", "ZOOM, ZOOM!", .22, .26, .52, "sun"), ("w:Two:1", "TWO AND TWO!", .22, .4, .46, "pill"), ("w:X", "AN X!", .22, .56, .6, "sun")]),
    S("desertroad", (960, 620, 1840), who="", sing=SING_PLAY, beat="song", tag="song: the roadrunner tune", cam2=(1000, 620, 1740),
      actors=[SA(560), RRA(ROADX), MI(900, 520)], props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), ("fly", TB(1), "milo", 1060, 540, 1.8), CREST(TB(2), 2), ("hop", TB(4), "sandy"), TAIL(TB(5), 2), ("fly", TB(5), "milo", 900, 520, 1.8),
          ("walk", TB(7), "rr", 160, .8), CREST(TB(9), 2), ("hop", TB(10), "sandy"), ("fly", TB(11), "milo", 1060, 540, 1.8), ("walk", TB(12), "rr", -160, .8), ("hop", TB(13), "sandy")]
         + [("word", TB(0), "ZOOM, ZOOM!", {"x": 600, "y": 300, "size": 62, "cls": "sun", "hold": 4.0}),
            ("word", TB(8), "TWO AND TWO!", {"x": 600, "y": 300, "size": 56, "cls": "pill", "hold": 4.0})]),
    S("desertroad", MB("desertroad", 820, stage=[MI(900, 520)]), "Sandy, you waited quietly, by the road. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(900, 520)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quietly,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .26, .34, .66, "sun")]),
    S("desertroad", (900, 660, 1500), "Do you remember? How did Sandy meet the roadrunner? By waiting quietly, or by running after it?", q=True, beat="ending", tag="question: wait or run", pause=3.2,
      cam2=(960, 660, 1830), actors=MEET, props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), ("signs", "w:waiting", ["WAIT", "RUN"], 0, "wait:1.8"), CREST("wait:0.6", 2)]),
    S("paper_pink", (960, 600, 1300), "And what does a roadrunner footprint look like? An X, or an O?", q=True, beat="ending", tag="question: X or O", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("tb", A.toeboard, 960, 700, .54)],
      fx=[("signs", "w:X,", ["X", "O"], 0, "wait:1.8"), ("to", "w:footprint", "#{p}tb-front,#{p}tb-back", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 7}, "the X pulses")]),
    S("desertroad", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1720),
      actors=MEET, props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), CREST("w:Zoom,:1", 2), ("walk", "w:road,", "rr", 120, .8), ("hop", "w:quick:1", "milo"), TAIL("w:Two:1", 2), ("walk", "w:back,", "rr", -120, .8), ("hop", "w:me!", "sandy")],
      words=[("w:Zoom,:1", "ZOOM, ZOOM!", .5, .2, .5, "sun"), ("w:Two:1", "TWO AND TWO!", .5, .3, .46, "pill")]),
    S("desertroad", (960, 600, 1840), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(960, 600, 1760),
      actors=MEET, props=[CAC(840)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", 0.6, "sandy"), ("fly", 1.0, "milo", 1000, 540, 1.8), CREST(1.4, 2), TAIL(2.0, 2), ("hop", 3.2, "sandy")],
      words=[(TB(3), "FRIENDS!", .5, .22, .66, "sun")]),
    S("hotdunes", (940, 600, 1640), "What a sunny day, with a quick new friend! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(940, 600, 1840), actors=[SA(860), MI(1500, 780), MA(400)],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:sunny", "milo"), ("nod", "w:quick", "mama"), ("hop", "w:See", "sandy"), ("fly", "w:adventure,", "milo", 1560, 820, 1.2)],
      words=[("w:friend!", "A NEW FRIEND!", .78, .2, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep52:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"]))[1]["cam2"]      # the wider end keeps the feet above the band too

# thumbnail (thumb.py): the promise: the roadrunner racing along the road in its dust, Sandy watching; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep52": {"place": "desertroad", "cam": (960, 540, 1920),
                "actors": [("calf", 250, 1120, .95, False, "")],
                "props": [(A.roadrunner_thumb, 1180, 1000, 1.25)],
                "words": [("WHOOSH!", 1400, 300, 150, "sun", -5)]},
}
