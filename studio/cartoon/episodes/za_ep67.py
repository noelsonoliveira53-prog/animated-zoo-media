"""za_ep67 - Milo's Zoo Adventures: "Who Has Five Arms on the Sea Floor?" (cartoon adventure, the 3D music-and-sync process: "beat").
Ocean week: Tula the sea turtle, Milo the bluebird and a sea star (a new drawing, no voice: it creeps, curls its arms, blinks, climbs a
rock). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking
pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). The first frame shows the animal itself on the move
(IMPROVE Dec 17 and Dec 19): the sea star creeping across the sand, a trail of tiny dots behind it.

The story: Tula finds a little orange star on the sand at the bottom of her reef (the hook) and thinks it fell out of the sky: she wants
to find out where it lives and carry it home (goal). BUT the star says nothing, does not twinkle and lies still: obstacle 1 (it cannot
tell her). SO she swims up to fetch Milo, who knows the sky; BUT when they come back the star is not where she left it: obstacle 2 (it
is gone). SO she dashes into the seagrass to look, BUT her big flippers stir up the sand and the water turns cloudy: obstacle 3 (she
cannot see). Low moment (a little sad, never crying: "I never even said goodbye"; Milo: "let the sand settle"). She floats slow and
still, the water clears, and in the smooth sand there is a line of tiny dots: a trail. They follow it, slowly, to a big grey rock, and
the star is climbing it. Facts as they are shown: it is a sea star; most sea stars have five arms; under each arm are rows of tiny
tube feet, hundreds of them, that carry it along; the tip of every tube foot holds on like a little sucker, so it can walk up a rock;
a sea star is not a fish (no fins, no scales, no gills). The rock is Milo's own rock: the star was climbing up under his feet. Tula
SAYS the rhyme, the tune on instruments. At night the sky stars come out above and the sea star holds on below: the callback. Quiz,
goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased: the sea star only walked on, as it does.

FACTS, read at the source on Dec 19 2026, about 3:50 PM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all seven loaded, three of them as the reader's stored copies of Dec 18-19 2026):
 [NOAA] NOAA National Ocean Service, Are starfish really fish? (oceanservice.noaa.gov/facts/starfish.html; stored copy of Dec 19 2026):
        "Sea stars, commonly called, "starfish," are not fish."; "They do not have gills, scales, or fins."; "sea stars move by using
        tiny tube feet located on the underside of their bodies"; "Sea stars live only in saltwater."; "If one of these arms is lost, a
        sea star has the amazingly ability to regenerate it." (sic)
 [NGK]  National Geographic Kids, Sea star (kids.nationalgeographic.com/animals/invertebrates/facts/sea-star; stored copy of Dec 18 2026):
        "Most sea stars have five arms, although some can grow as many as 50 arms."; "But sea stars aren't really fish."; "The arms are
        covered with pincerlike organs and suckers that allow the animal to slowly creep along the ocean floor."
 [NG]   National Geographic, Starfish (nationalgeographic.com/animals/invertebrates/facts/starfish; live): "The five-arm varieties are the
        most common"; "the starfish is not a fish. It's an echinoderm, closely related to sea urchins and sand dollars."; "Using tiny,
        suction-cupped tube feet"
 [SI]   Smithsonian Ocean, Sea stars, urchins and relatives (ocean.si.edu/ocean-life/invertebrates/echinoderms; stored copy of Dec 19
        2026, its first four fifths read word for word): "Sea stars creep along the seafloor using hundreds of little tube feet."
 [AQ]   National Aquarium, Sea stars (aqua.org/explore/animals/sea-stars; live): "Most species have five arms, but some have many
        more"; "Sea stars have rows of tiny tube feet extending from the grooved surface on their underside."; "Though the sea star's
        skin is hard and bumpy"; "Sea stars live in salt water and are found in all of the world's oceans"
 [OC]   Ocean Conservancy, 7 facts about sea stars (oceanconservancy.org/blog/2019/01/03/7-facts-sea-stars-world; live): "Sea stars lack
        a number of fishy anatomical features, including gills, scales or fins."; "movements that 'walk' the sea star along"
 [AMNH] American Museum of Natural History, OLogy: Starfish (amnh.org/explore/ology/ology-cards/130-starfish; live): "typically have five
        arms, but may have more"; "But starfish aren't fish at all."; "using water pressure and its tube feet, tiny tubes lining the
        bottom of each arm"; "At the tip of each tube is a small disk or sucker that works like a suction cup"; "Starfish are certainly
        not the speediest creatures in the ocean"
 Said as facts: most sea stars have five arms [NGK, NG, AQ, AMNH]; under each arm a sea star has rows of tiny tube feet, hundreds of
 them, and they carry it along [AQ "rows of tiny tube feet", SI "hundreds of little tube feet", NOAA, AMNH, OC]; the tip of every tube
 foot holds on like a little sucker [AMNH, NG]; a sea star is not a fish, and has no fins, scales or gills [NOAA, OC, NGK, NG, AMNH];
 sea stars live in the salty sea [NOAA, AQ]; it moves slowly [NGK "slowly creep", AMNH].
 NOT said (read, left out): that a lost arm grows back (true on five pages, but a lost arm is no story for ages 2-6); the eyespots at
 the arm tips (the cartoon star has a face in its middle); the stomach and what sea stars eat; arm counts above five; speeds.
 The story's own, said by no page: that a sea star leaves a trail of dots in the sand, that it climbs Milo's rock, that it "holds on
 tight" at night. "So a sea star can walk right up a rock" is the story's use of the sucker fact (AMNH: the sucker "works like a
 suction cup"; no page read says "rock").
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts, the seagrass meadow
import art_za_ep15 as N          # sea_front: the sheet of water in front of the swimmers; twinkles
import art_za_ep24 as A24        # Milo's reef rock, murk (stirred-up sand)
import art_za_ep67 as A          # the sea star, the trail, the board, the fish, the places
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (za_ep50's helper)."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep67", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Has Five Arms on the Sea Floor?", "thumb_text": "A STAR?",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has five arms on the sea floor? Tula the sea turtle finds a little orange star on the sand at the bottom of her "
                      "reef, and she is sure it fell out of the sky. But the star will not say a word, and when Tula comes back with Milo, "
                      "it is not where she left it! Then the water clears, and a trail of tiny dots shows the way. A gentle ocean story "
                      "for ages 2-6 about slowing down and looking closely, with a little tune and a quiz at the end.\n"
                      "Kids see that most sea stars have five arms, that a sea star walks on rows of tiny tube feet under its arms, that "
                      "the tip of each tube foot holds on like a little sucker, and that a sea star is not a fish: it has no fins, no "
                      "scales and no gills.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNOAA National Ocean Service (Are starfish really fish?); National Geographic Kids (Sea "
                      "star); National Geographic (Starfish); Smithsonian Ocean (Sea stars, urchins and relatives); National Aquarium (Sea "
                      "stars); Ocean Conservancy (7 facts about sea stars); American Museum of Natural History (OLogy: Starfish)."),
      "tags": ["sea star", "starfish", "starfish for kids", "sea star for kids", "sea star facts for kids", "tube feet", "is a starfish a fish",
               "sea turtle for kids", "ocean animals for kids", "sea animals for kids", "under the sea", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

RT = A.REEF_TOP                                    # (1640, 250): Milo's rock at the reef
WL = A.WL                                          # 300: the water line of the split views
MR = lambda x=RT[0], y=RT[1], s=.5: ("milo", "milo", x, y, s)                       # Milo standing on his rock
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y, s=.5, f=False: ("tula", "turtle", x, y, s, f)

STAGES = {
    "starsand": [T(480, 900)],
    "starreef": [MR(), T(420, 620, .45)],
    "meadow": [T(520, 700, .52)],
    "starrock": [T(520, 800)],
    "starreef_eve": [MR(), T(900, 640, .45)],
    "zoo_eve": [("milo", "milo", 1180, 440, .62, False, True)],
    "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 590, 1920)                            # the split views: Milo whole at the top, the sand above the caption band
TCL = lambda place, w=1000, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
MRC = (RT[0] - 40, 170, 820)                       # Milo on his reef rock, close
MRC2 = (RT[0] - 60, 190, 900)

# ---------------------------------------------------------------- the sea star, its trail, the cloudy water, the fish
SX, SY = 1140, 930                                 # where Tula finds the star on the sand ("starsand")
RX, RY = 1000, 880                                 # the same spot in the split view ("starreef")
KX, KY = 1270, 720                                 # the star on the rock ("starrock")
EX, EY = 1640, 540                                 # the star on Milo's rock in the split views
CLOSE = [T(480, 900)]
STAR = lambda x=SX, y=SY, s=.9, pid="st": prop(pid, A.star, x, y, s)
STARW = lambda x=RX, y=RY, s=.5, pid="st": prop(pid, A.star, x, y, s)
STARUP = lambda x=KX, y=KY, s=.9, pid="st": prop(pid, A.star_up, x, y, s)
TR1 = A.trail(((0, 0), (170, -26), (340, 8), (560, -18)))                                         # from the star's spot off to the right
TR2 = A.trail(((0, 0), (300, 30), (620, -10), (900, -40), (1050, -70)))                           # across the sand to the foot of the rock
TRAIL1 = lambda: prop("tr", TR1, SX, SY + 8, 1.0)
TRAIL2 = lambda: prop("tr", TR2, 90, 930, 1.0)
DOTS = lambda fn, pid="tr": ",".join("#{p}%s-d%d" % (pid, k) for k in range(fn.n))
SF = lambda: prop("sf", N.sea_front, 960, WL)
SFE = lambda: prop("sf", lambda q: N.sea_front(q, "#3f6fb8", "#dfe8ff"), 960, WL)
GRASS = lambda: prop("sg", A12.seagrass_front, 900, 1010, .75)
MURK = lambda x=960, y=760, s=1.25: prop("mk", A24.murk, x, y, s)
FISH = lambda x, y, s=.8: prop("fi", A.fish, x, y, s)
BOARD = lambda: prop("ub", A.underboard, 960, 560, 1.0)
EYES = lambda pid="st": "#{p}%s-eye-lid,#{p}%s-eye2-lid" % (pid, pid)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
TBOB = lambda at, n=5, dy=12: ("to", at, "#{p}tula", {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
CREEP = lambda at, dx, d, dy=0, pid="st", what="the sea star creeps along": ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "none"}, what)
def ARMS(at, d, pid="st", k=7, what="its arms curl, one after another"):
    n = max(1, int(d / .5)) | 1
    return [("to", at, "#{p}%s-a0,#{p}%s-a2,#{p}%s-a4" % (pid, pid, pid), {"rotation": k, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": n, "stagger": .16, "ease": "sine.inOut"}, what),
            ("to", at, "#{p}%s-a1,#{p}%s-a3" % (pid, pid), {"rotation": -k, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": n, "stagger": .2, "ease": "sine.inOut"}, "")]
def ARM1(at, k, pid="st"): return ("to", at, "#{p}%s-a%d" % (pid, k), {"scale": 1.18, "svgOrigin": "0 0", "duration": .22, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "arm %d stretches" % (k + 1))
SBLINK = lambda at, pid="st": ("to", at, EYES(pid), {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .16}, "the sea star blinks")
SWIG = lambda at, n=3, pid="st": ("to", at, "#{p}%s-in" % pid, {"rotation": 5, "svgOrigin": "0 0", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the sea star wiggles")
NODOTS = lambda fn: ("fromto", 0.02, DOTS(fn), {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def SHOWDOTS(at, fn, d=3.0, what="tiny dots show in the sand, one by one"): return ("fromto", at, DOTS(fn), {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .25, "stagger": round(d / fn.n, 3)}, what)
THIN = lambda: ("fromto", 0.02, "#{p}mk", {"opacity": .55}, {"opacity": .55, "duration": .05}, "")
NOMURK = lambda: ("fromto", 0.02, "#{p}mk", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
PUFFS = lambda at, n=7: ("to", at, ",".join("#{p}mk-%d" % k for k in range(6)), {"x": "+=50", "y": "-=24", "duration": 1.1, "yoyo": True, "repeat": n, "stagger": .15, "ease": "sine.inOut"}, "")
GRASSWAY = lambda at, n=9: ("to", at, "#{p}sg", {"skewX": 4, "transformOrigin": "50% 100%", "duration": 1.0, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the seagrass sways")
FEETWAVE = lambda at, n=9: ("to", at, ",".join("#{p}ubu-f%d" % k for k in range(50)), {"scale": 1.5, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": n, "stagger": .04, "ease": "sine.inOut"}, "the tiny tube feet step, one after another")
def STEP(at, n=9): return [("to", at, "#{p}ub-t0,#{p}ub-t2,#{p}ub-t4", {"rotation": 12, "svgOrigin": "430 -70", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the tube feet step along the rock"),
                           ("to", at, "#{p}ub-t1,#{p}ub-t3,#{p}ub-t5", {"rotation": -12, "svgOrigin": "430 -70", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C G F C (bar by bar: G E C G | B G D | F A C A | G E C), checked by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 C5:1 G4:1 B4:1 G4:1 D5:1", "rest": 1},      # five little arms and tiny feet, creeping down the sandy street (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # step by step, so slow, slow, slow, that's the way the sea stars go (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Five little arms and tiny feet, creeping down the sandy street! Step by step, so slow, slow, slow, that's the way the sea stars go, hooray!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "How many arms do most sea stars have? Five, or two?", "right": "5", "wrong": ["2"],
     "rev": ("Five arms! One, two, three, four, five.", "FIVE!")},
    {"q": "What does a sea star walk on? Tiny tube feet, or roller skates?", "right": "TUBE FEET", "wrong": ["SKATES"],
     "rev": ("Tiny tube feet, in rows under its arms!", "TUBE FEET!")},
    {"q": "Is a sea star a fish? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": ("No! It has no fins, no scales, and no gills.", "NOT A FISH!")},
    {"q": "How does a sea star move along? Very slowly, or very fast?", "right": "SLOWLY", "wrong": ["FAST"],
     "rev": ("Slowly, step by tiny step.", "SLOWLY!")},
    {"q": "How did Tula find her star again? She followed a trail of dots, or she shouted?", "right": "TRAIL", "wrong": ["SHOUTED"],
     "rev": ("She followed the tiny trail, dot by dot.", "THE TRAIL!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

FCAM = (KX, 690, 900)                              # close on the star on the rock
def TIP(k, r=205, s=.9, cam=FCAM, x=KX, y=KY - 40):
    """where the number of arm k goes, as a fraction of the camera's view (the star has crept 40 up by then)"""
    import math
    X = x + r * s * math.sin(math.radians(72 * k)); Y = y - r * s * math.cos(math.radians(72 * k))
    return round(.5 + (X - cam[0]) / cam[2], 3), round(.5 + (Y - cam[1]) / (cam[2] * 9 / 16), 3)

ROCKST = [T(520, 800)]
TUNE = [MR(), T(900, 640, .45)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: on frame one the sea star itself creeps across the sand, a trail of tiny dots behind it; Tula swims in
    S("starsand", (1000, 820, 1200), "Who has five arms on the sea floor? Milo, come and look! I found a little orange star, right here on the sand!", who="tula", q=True, beat="hook", tag="hook: a star on the sand",
      cam2=(1020, 825, 1140), actors=[T(280, 900)], props=[prop("tr", A.trail(((0, 0), (110, 0))), SX - 200, SY + 10, 1.0), STAR(SX - 90)],
      fx=[CREEP(0.02, 90, 3.2), *ARMS(0.02, 3.2, k=10), ("fromto", 0.02, "#{p}tr-d0,#{p}tr-d1,#{p}tr-d2", {"opacity": 0}, {"opacity": 1, "duration": .3, "stagger": .9}, "a trail of tiny dots"),
          ("face", 0.02, "tula", "wow"), SWIM(0.1, 350, 2.6), FLAP(0.1, 7, .35), SBLINK("w:look!"), ("face", "w:found", "tula", "happy"), ("nod", "w:found", "tula"), SWIG("w:star,", 2), TBOB("w:right", 5)],
      words=[("w:five", "FIVE ARMS?", .6, .24, .7, "sun"), ("w:star,", "A STAR!", .6, .38, .7, "pill")]),
    S("starreef", MRC, "A star, under the sea? I'm Milo the bluebird, and the only stars I know twinkle high up in the night sky!", beat="hook", tag="hook: Milo on his rock",
      cam2=MRC2, hide=["tula"], props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("lookat", "w:twinkle", "milo", -10), ("face", "w:night", "milo", "happy"), ("hop", "w:sky!", "milo")],
      words=[("w:Milo", "MILO!", .3, .22, .8, "sun"), ("w:twinkle", "SKY STARS", .3, .36, .6, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL: where does the star live? Tula wants to carry it home
    S("starreef", WIDE, "Down at the bottom of her reef, Tula the sea turtle floats nose to nose with the little star.", trans="iris", beat="goal", tag="Tula and the star on the sand",
      cam2=(990, 585, 1840), actors=[MR(), T(300, 600, .45)], props=[STARW()],
      fx=[("face", 0.02, "tula", "happy"), SWIM(0.1, 330, 4.6, 250), FLAP(0.1, 9, .5), ("hop", "w:Tula", "milo"), SBLINK("w:nose:2"), TBOB("w:little", 3, 8)],
      words=[("w:bottom", "THE SEA FLOOR", .42, .38, .6, "pill")]),
    S("starsand", TCL("starsand", 1000, 300, 40, stage=CLOSE), "Hello, little star! Did you fall out of the sky last night? Tell me where you live, and I will carry you home.", who="tula", beat="goal", tag="Tula: I will carry you home",
      actors=CLOSE, props=[STAR()],
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:Hello,", "tula"), ("lookat", "w:sky", "tula", -8), SBLINK("w:fall"), FLAP("w:carry", 5, .5), ("nod", "w:home.", "tula"), SBLINK("w:home.")],
      words=[("w:sky", "FROM THE SKY?", .62, .22, .56, "pill"), ("w:home.", "TAKE IT HOME!", .62, .34, .56, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1: it cannot tell her: no answer, no twinkle
    S("starsand", (SX, 900, 860), "But the little star says nothing at all. It does not twinkle, and it does not wave. It lies on the sand, as still as a stone.", beat="obstacle1", tag="the star says nothing",
      cam2=(SX, 905, 780), hide=["tula"], props=[STAR()],
      fx=[SBLINK(0.8), SBLINK("w:twinkle,"), ("to", "w:wave.", "#{p}st-eye-pupil,#{p}st-eye2-pupil", {"x": -5, "duration": .3, "yoyo": True, "repeat": 1}, "its eyes look left, and back"), SBLINK("w:still")],
      words=[("w:nothing", "NOT A WORD", .24, .3, .5, "pill"), ("w:twinkle,", "NO TWINKLE", .76, .3, .5, "pill"), ("w:still", "SO STILL...", .24, .62, .5, "sun")]),
    S("starreef", MRC, "Sky stars twinkle, Tula, and they only come out at night. I know all about them!", beat="obstacle1", tag="Milo: sky stars twinkle",
      cam2=(RT[0] - 50, 180, 760), hide=["tula"], props=[SF()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:twinkle,", "milo"), ("flap", "w:night.", "milo", 4), ("hop", "w:them!", "milo")],
      words=[("w:night.", "ONLY AT NIGHT", .3, .24, .6, "pill")]),
    S("starsand", TCL("starsand", 1100, 300, 20, stage=CLOSE), "Then I will swim up and fetch you, Milo! Wait right here, little star. I will be back in two flaps!", who="tula", beat="obstacle1", tag="Tula: wait right here",
      actors=CLOSE, props=[STAR()],
      fx=[("face", 0.02, "tula", "happy"), ("lookat", 0.1, "tula", -10), FLAP("w:swim", 5, .4), ("lookat", "w:Wait", "tula", 6), ("nod", "w:here,", "tula"), SBLINK("w:star."), FLAP("w:flaps!", 3, .3), SWIM("w:flaps!", -40, .8, -60)],
      words=[("w:Wait", "WAIT HERE!", .62, .26, .6, "sun")]),
    S("starreef", WIDE, "Up swims Tula, all the way to Milo's rock. But while she is away, something on the sand begins to wiggle.", beat="obstacle1", tag="Tula swims up; the star wiggles",
      cam2=(990, 585, 1840), actors=[MR(), T(640, 850, .45)], props=[STARW()],
      fx=[("face", 0.02, "tula", "happy"), SWIM(0.1, 480, 4.4, -380), FLAP(0.1, 11, .4), ("hop", "w:rock.", "milo"), *ARMS("w:something", 4.0, k=12), CREEP("w:something", 110, 4.0, what="the star creeps away along the sand")],
      words=[("w:wiggle.", "WIGGLE, WIGGLE!", .52, .62, .56, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: it is gone: the star is not where Tula left it
    S("starreef", MRC, "A star on the sand? This I must see! Lead the way, Tula. I will fly right above you.", beat="obstacle2", tag="Milo: lead the way",
      cam2=MRC2, hide=["tula"], props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:see!", "milo"), ("face", "w:Lead", "milo", "happy"), ("flap", "w:fly", "milo", 4)],
      words=[("w:see!", "SHOW ME!", .3, .24, .7, "sun")]),
    S("starreef", WIDE, "So back they hurry, Tula under the waves and Milo over them. But down on the sand, there is only a pink shell.", beat="obstacle2", tag="back they hurry: only a shell",
      cam2=(950, 585, 1840), actors=[MF(1500, 260), T(1180, 470, .45, True)],
      fx=[("face", 0.02, "tula", "happy"), SWIM(0.1, -420, 4.4, 360), FLAP(0.1, 11, .4), ("fly", 0.2, "milo", 900, 260, 4.2), ("flap", "w:Milo", "milo", 4), ("nod", "w:waves", "tula"), ("face", "w:only", "tula", "wow"), ("lookat", "w:only", "milo", 14)],
      words=[("w:hurry,", "HURRY!", .5, .46, .6, "sun"), ("w:only", "NO STAR!", .56, .6, .7, "pill")]),
    S("starsand", TCL("starsand", 1000, 300, 40, stage=CLOSE), "It was right here, beside this pink shell! Milo, stars cannot walk away. Can they?", who="tula", beat="obstacle2", tag="Tula: it was right here",
      actors=CLOSE,
      fx=[("face", 0.02, "tula", "wow"), ("lookat", 0.1, "tula", 8), ("nod", "w:here,", "tula"), ("face", "w:Milo,", "tula", "sad"), ("lookat", "w:Milo,", "tula", -10), FLAP("w:walk", 3, .5), TBOB("w:Can", 3, 8)],
      words=[("w:here,", "RIGHT HERE!", .64, .3, .6, "pill"), ("w:walk", "WALK AWAY?", .64, .44, .6, "sun")]),
    S("starreef", (RT[0] - 300, 250, 1100), "Maybe the waves rolled it into the seagrass. Quick, Tula, look over there!", beat="obstacle2", tag="Milo: into the seagrass?",
      cam2=(RT[0] - 300, 250, 1000), actors=[MF(1230, 210)], hide=["tula"], props=[SF()],
      fx=[("face", 0.02, "milo", "wow"), ("flap", 0.1, "milo", 4), ("hop", "w:seagrass.", "milo"), ("face", "w:Quick,", "milo", "happy"), ("fly", "w:look", "milo", 1040, 190, 1.4)],
      words=[("w:seagrass.", "THE SEAGRASS?", .78, .26, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: she cannot see: her flippers stir up the sand
    S("meadow", (960, 580, 1920), "Tula dashes into the seagrass and paddles hard, this way, and that way. But her big flippers stir up the sand, and the water turns cloudy.", trans="iris", beat="obstacle3", tag="Tula stirs up the sand",
      cam2=(960, 600, 1760), actors=[T(240, 720)], props=[GRASS(), MURK()],
      fx=[NOMURK(), ("face", 0.02, "tula", "wow"), SWIM(0.1, 620, 2.4, 0, "power1.out"), FLAP(0.1, 31, .16), GRASSWAY(0.02, 11), SWIM("w:this", -260, 1.3, 30), SWIM("w:that", 300, 1.3, -20),
          ("to", "w:stir", "#{p}mk", {"opacity": 1, "duration": 2.2, "ease": "sine.in"}, "the sand rises in soft clouds"), PUFFS("w:stir", 5), ("face", "w:cloudy.", "tula", "sad")],
      words=[("w:paddles", "PADDLE, PADDLE!", .5, .24, .6, "sun"), ("w:cloudy.", "ALL CLOUDY!", .5, .38, .66, "pill")]),
    S("meadow", TCL("meadow", 1000, 60, -40, stage=[T(900, 730)]), "Oh, bother! Now I cannot see the sand at all. Not a shell, not a pebble, and not one little star.", who="tula", beat="obstacle3", tag="Tula: I cannot see",
      actors=[T(900, 730)], props=[GRASS(), MURK()],
      fx=[THIN(), ("face", 0.02, "tula", "sad"), PUFFS(0.02, 9), GRASSWAY(0.02, 9), ("lookat", "w:Not:1", "tula", 8), ("nod", "w:pebble,", "tula"), TBOB("w:star.", 3, 8)],
      words=[("w:cannot", "TOO CLOUDY!", .3, .22, .6, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo is close by)
    S("meadow", (860, 620, 1400), "I told it to wait, and then I rushed away. Maybe my star floated back up to the sky, and I never even said goodbye.", who="tula", beat="low", tag="Tula: I never said goodbye",
      cam2=(900, 630, 1240), actors=[T(900, 730)], props=[GRASS(), MURK()],
      fx=[THIN(), ("face", 0.02, "tula", "sad"), PUFFS(0.02, 9), GRASSWAY(0.02, 9), ("lookat", "w:Maybe", "tula", -12), ("nod", "w:goodbye.", "tula"), TBOB("w:rushed", 3, 6)],
      words=[("w:rushed", "TOO FAST...", .3, .24, .56, "pill"), ("w:goodbye.", "NO GOODBYE", .3, .36, .56, "pill")]),
    S("starreef", (RT[0] - 160, 240, 1000), "Don't be sad, Tula. You are the best slow swimmer I know! So stop paddling, and let the sand settle down.", beat="low", tag="Milo: let the sand settle",
      cam2=(RT[0] - 140, 230, 900), actors=[MF(1340, 190)], hide=["tula"], props=[SF()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", RT[0], RT[1], 1.6), ("hop", "w:best", "milo"), ("lookat", "w:stop", "milo", 10), ("hop", "w:settle", "milo")],
      words=[("w:slow", "SLOW IS GOOD!", .3, .3, .56, "sun")]),
    # ------------------------------------------------------------ SOLUTION: slow and still, the water clears: a trail of tiny dots
    S("starsand", (1000, 850, 1500), "So Tula floats, slow and still. Little by little, the cloudy water clears. And there, in the smooth sand, is a line of teeny, tiny dots!", trans="iris", beat="solution", tag="the water clears: a trail of dots",
      cam2=(1060, 860, 1400), actors=[T(520, 890)], props=[TRAIL1(), MURK(1100, 800, 1.2)],
      fx=[NODOTS(TR1), ("face", 0.02, "tula", "sad"), TBOB(0.2, 9, 6), ("to", "w:Little", "#{p}mk", {"opacity": 0, "duration": 3.2, "ease": "sine.inOut"}, "the cloudy water clears"), PUFFS(0.02, 5),
          SHOWDOTS("w:line", TR1, 2.4), ("face", "w:line", "tula", "wow")],
      words=[("w:still.", "SLOW AND STILL", .3, .24, .5, "pill"), ("w:dots!", "TINY DOTS!", .66, .4, .66, "sun")]),
    S("starsand", TCL("starsand", 1100, 330, 40, stage=[T(520, 890)]), "A trail! Somebody tiny walked this way, on tiny, tiny feet. Milo, let's follow it, as slowly as we can.", who="tula", beat="solution", tag="Tula: a trail, let's follow it",
      actors=[T(520, 890)], props=[TRAIL1()],
      fx=[("face", 0.02, "tula", "wow"), ("nod", "w:trail!", "tula"), ("lookat", "w:walked", "tula", 10), ("face", "w:Milo,", "tula", "happy"), FLAP("w:follow", 3, .9), SWIM("w:follow", 90, 2.6, 0, "none")],
      words=[("w:trail!", "A TRAIL!", .6, .24, .7, "sun"), ("w:slowly", "SLOWLY...", .6, .38, .56, "pill")]),
    S("starrock", (960, 640, 1920), "Dot by dot, they follow the trail across the sand, slowly, slowly, all the way to a big grey rock.", trans="iris", beat="solution", tag="following the trail to the rock",
      cam2=(1040, 650, 1760), actors=[T(80, 790)], props=[TRAIL2()],
      fx=[("face", 0.02, "tula", "happy"), SWIM(0.1, 520, 7.4, 0, "none"), FLAP(0.1, 7, .9), TBOB(0.2, 11, 6), ("nod", "w:sand,", "tula"), ("nod", "w:way", "tula"),
          ("to", 0.3, DOTS(TR2), {"scale": 1.5, "transformOrigin": "50% 50%", "duration": .2, "yoyo": True, "repeat": 1, "stagger": .22}, "the dots light up, one by one")],
      words=[("w:Dot", "DOT BY DOT", .3, .3, .56, "pill"), ("w:slowly,:1", "SLOWLY...", .3, .42, .5, "pill"), ("w:rock.", "A BIG ROCK!", .56, .22, .6, "sun")]),
    S("starrock", (1160, 640, 1300), "And look! Halfway up the rock, holding on tight, is the little orange star. It is climbing!", beat="solution", tag="the star is climbing the rock",
      cam2=(1220, 660, 1040), hide=["tula"], props=[TRAIL2(), STARUP(KX, KY + 60)],
      fx=[CREEP(0.02, 0, 7.0, -60, what="the star climbs the rock, very slowly"), *ARMS(0.02, 7.0, k=9), SBLINK("w:look!"), SBLINK("w:climbing!")],
      words=[("w:Halfway", "UP THE ROCK!", .24, .3, .5, "pill"), ("w:climbing!", "IT'S CLIMBING!", .24, .44, .56, "sun")]),
    S("starrock", (900, 700, 1400), "There you are! You did not fly away. You walked here, all by yourself! But you are not a star from the sky, are you?", who="tula", beat="solution", tag="Tula: there you are",
      cam2=(940, 700, 1300), actors=ROCKST, props=[TRAIL2(), STARUP()],
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:are!", "tula"), FLAP("w:walked", 3, .5), *ARMS(0.02, 8.0, k=6), CREEP(0.02, 0, 8.0, -20), SBLINK("w:yourself!"), ("face", "w:But", "tula", "wow"), ("lookat", "w:sky,", "tula", -8), SWIG("w:you?", 2)],
      words=[("w:are!", "THERE YOU ARE!", .3, .24, .56, "sun")]),
    # ------------------------------------------------------------ the facts, as the sea star shows them
    S("starrock", FCAM, "No, Tula. It is a sea star! And most sea stars have five arms. One, two, three, four, five!", beat="fact", tag="fact: five arms",
      cam2=(KX, 685, 860), hide=["tula"], props=[STARUP(KX, KY - 20)],
      fx=[CREEP(0.02, 0, 9.0, -20), SWIG("w:star!", 2), SBLINK("w:most"), ARM1("w:One,", 0), ARM1("w:two,", 1), ARM1("w:three,", 2), ARM1("w:four,", 3), ARM1("w:five!", 4)],
      words=[("w:star!", "A SEA STAR!", .22, .24, .5, "sun"), ("w:One,", "1", *TIP(0), .5, "pill"), ("w:two,", "2", *TIP(1), .5, "pill"), ("w:three,", "3", *TIP(2), .5, "pill"),
             ("w:four,", "4", *TIP(3), .5, "pill"), ("w:five!", "5", *TIP(4), .5, "pill")]),
    S("paper_blue", (960, 560, 1760), "Under each arm, a sea star has rows of tiny tube feet. Hundreds of them! Step, step, step, they carry it along.", trans="iris", beat="fact", tag="fact: rows of tiny tube feet",
      cam2=(960, 560, 1700), props=[BOARD()],
      fx=[FEETWAVE("w:rows", 7), ("to", "w:Step,:1", "#{p}ubu", {"x": "+=14", "duration": .3, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the sea star steps along"), *STEP("w:Step,:1", 9)],
      words=[("w:Under", "UNDERNEATH", .3, .2, .46, "pill"), ("w:tube", "TUBE FEET", .74, .2, .56, "sun"), ("w:Hundreds", "HUNDREDS!", .52, .79, .5, "sun")]),
    S("paper_blue", (1330, 560, 1000), "The tip of every tube foot holds on like a little sucker. So a sea star can walk right up a rock!", beat="fact", tag="fact: each tip holds on like a sucker",
      cam2=(1370, 570, 900), props=[BOARD()],
      fx=[*STEP(0.1, 17), ("to", "w:sucker.", "#{p}ub-t2", {"scaleY": .92, "svgOrigin": "430 -70", "duration": .2, "yoyo": True, "repeat": 3}, "a foot presses down and holds")],
      words=[("w:sucker.", "HOLDS ON!", .5, .2, .6, "sun")]),
    S("starreef", MRC, "It lives down in the salty sea, just like a fish. So is a sea star a kind of fish, Tula?", beat="solution", tag="Milo: is it a fish?",
      cam2=(RT[0] - 50, 180, 760), hide=["tula"], props=[SF()], fx=[("face", 0.02, "milo", "happy"), ("lookat", 0.1, "milo", 12), ("hop", "w:fish.", "milo"), ("face", "w:So", "milo", "wow"), ("hop", "w:Tula?", "milo")],
      words=[("w:kind", "A FISH?", .3, .24, .7, "pill")]),
    S("starrock", (1000, 620, 1500), "No, Milo! A fish has fins, and scales, and gills. A sea star has none of those. A sea star is not a fish!", who="tula", beat="fact", tag="fact: a sea star is not a fish",
      cam2=(1040, 630, 1400), actors=[T(480, 820)], props=[STARUP(KX, KY - 40), FISH(1700, 350)],
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:Milo!", "tula"), ("to", 0.02, "#{p}fi_w", {"x": "-=760", "y": "+=10", "duration": 9.5, "ease": "none"}, "a little blue fish swims by"),
          ("to", 0.02, "#{p}fi-tail", {"scaleX": .7, "svgOrigin": "118 0", "duration": .2, "yoyo": True, "repeat": 47, "ease": "sine.inOut"}, ""),
          ("to", "w:fins,", "#{p}fi-fin", {"rotation": 24, "svgOrigin": "-20 14", "duration": .2, "yoyo": True, "repeat": 3}, "the fish waves a fin"), *ARMS("w:none", 4.0, k=7), SBLINK("w:those."), SWIG("w:not", 2)],
      words=[("w:fins,", "FINS", .2, .26, .46, "pill"), ("w:scales,", "SCALES", .2, .38, .46, "pill"), ("w:gills.", "GILLS", .2, .5, .46, "pill"), ("w:not", "NOT A FISH!", .78, .76, .56, "sun")]),
    S("starreef", (1560, 400, 1400), "And do you know whose rock that is, Tula? It's mine! Your star was climbing up, right under my feet!", beat="solution", tag="Milo: it is my rock",
      cam2=(1570, 400, 1320), hide=["tula"], props=[SF(), STARUP(EX, EY + 20, .5)],
      fx=[("face", 0.02, "milo", "wow"), ("lookat", 0.1, "milo", 16), ("hop", "w:mine!", "milo"), ("face", "w:mine!", "milo", "happy"), *ARMS(0.02, 7.0, k=8), CREEP(0.02, 0, 7.0, -24), ("hop", "w:feet!", "milo")],
      words=[("w:mine!", "MILO'S ROCK!", .26, .5, .5, "sun")]),
    S("starrock", TCL("starrock", 1300, 380, -40, stage=ROCKST), "Slow and steady, just like me. Little sea star, I think you and I are going to be friends.", who="tula", beat="solution", tag="Tula: slow and steady, like me",
      actors=ROCKST, props=[STARUP(KX, KY - 60)],
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:steady,", "tula"), FLAP("w:me.", 3, .9), SBLINK("w:star,"), SWIG("w:friends.", 2), ("nod", "w:friends.", "tula")],
      words=[("w:steady,", "SLOW AND STEADY", .4, .2, .5, "sun")]),
    # ------------------------------------------------------------ the song moment: Tula SAYS the rhyme, then the tune on instruments
    S("starrock", (940, 680, 1500), RHYME, who="tula", beat="solution", tag="the sea star rhyme",
      cam2=(980, 680, 1400), actors=ROCKST, props=[STARUP(KX, KY - 60)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9, .8), ("nod", "w:feet,", "tula"), *ARMS(0.02, 12.0, k=8), CREEP("w:creeping", 0, 6.0, -30), ("nod", "w:slow,:1", "tula"), SBLINK("w:Step"), SWIG("w:hooray!", 2)],
      words=[("w:Five", "FIVE ARMS!", .3, .22, .5, "pill"), ("w:Step", "STEP BY STEP!", .3, .34, .5, "sun")]),
    S("starreef", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the sea star tune", cam2=(990, 585, 1840),
      actors=TUNE, props=[STARUP(EX, EY, .5)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 9, .8), TBOB(TB(1), 9), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(10), "milo"), ("hop", TB(14), "milo"),
          *ARMS(TB(0), 9.5, k=12), CREEP(TB(0), 0, 9.5, -40, what="the sea star climbs to the tune"), SWIM(TB(4), 120, 5.0, 0),
          ("word", TB(0), "FIVE LITTLE ARMS!", {"x": 760, "y": 200, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "STEP BY STEP!", .42, .3, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the sky stars above, the sea star below: the callback
    S("starreef_eve", WIDE, "That night, the sky stars come out, one by one, high above the reef. And down on Milo's rock, one little sea star holds on tight.", trans="iris", beat="ending", tag="night: stars above, a star below",
      cam2=(990, 585, 1840), actors=TUNE, props=[STARUP(EX, EY - 40, .5), prop("tw", N.twinkles, 1000, 170, 1.2)],
      fx=[("face", 0.02, "tula", "happy"), TBOB(0.2, 11, 6), ("fromto", 0.3, ",".join("#{p}tw-%d" % k for k in range(6)), {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "stagger": .5, "yoyo": True, "repeat": 5}, "the sky stars twinkle"),
          ("lookat", "w:sky", "milo", -12), ("lookat", "w:down", "milo", 14), *ARMS("w:down", 4.0, k=7), SBLINK("w:tight.")],
      words=[("w:sky", "SKY STARS", .4, .3, .56, "pill"), ("w:sea", "A SEA STAR!", .62, .6, .56, "sun")]),
    S("starreef_eve", MRC, "This morning we asked, who has five arms on the sea floor? Now we know! I have my stars up high.", beat="ending", tag="Milo: now we know",
      cam2=MRC2, hide=["tula"], props=[SFE()], fx=[("face", 0.02, "milo", "happy"), ("lookat", "w:floor?", "milo", 10), ("hop", "w:know!", "milo"), ("lookat", "w:high.", "milo", -12), ("flap", "w:stars", "milo", 2)],
      words=[("w:know!", "NOW WE KNOW!", .3, .24, .6, "sun")]),
    S("starreef_eve", (1280, 620, 1100), "And I have my star down low. Goodnight, little sea star! I will find you in the morning, wherever you walk.", who="tula", beat="ending", tag="Tula: goodnight, sea star",
      cam2=(1300, 620, 1000), actors=[T(1040, 700, .45)], hide=["milo"], props=[STARUP(EX, EY - 40, .5)],
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:low.", "tula"), ("nod", "w:Goodnight,", "tula"), SBLINK("w:Goodnight,"), SWIG("w:morning,", 2), FLAP("w:find", 3, .9), SBLINK("w:walk.")],
      words=[("w:Goodnight,", "GOODNIGHT!", .36, .26, .6, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our star of the sea floor?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:floor?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("starrock", (KX - 60, 600, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, hide=["tula"],
                  props=[STARUP(KX, KY - 20)], fx=[*ARMS(0.02, 14.0, k=8), SBLINK(0.8), SBLINK(2.6), SWIG(4.2, 2), SBLINK(6.0), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("starrock", (KX - 40, 690, 1000), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", hide=["tula"],
                  cam2=(KX - 30, 690, 920), props=[STARUP(KX, KY - 20)],
                  fx=[*ARMS(0.02, 6.0, k=8), SWIG(0.2, 2), SBLINK(1.2)],
                  words=[(f"w:{line.split()[0]}", word, .24, .3, .56, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("starreef_eve", WIDE, "What a slow and starry day. Thank you, Tula, for looking so closely!", beat="ending", tag="goodbye friends",
      cam2=(990, 585, 1840), actors=TUNE, props=[STARUP(EX, EY - 40, .5)],
      fx=[("face", 0.02, "tula", "happy"), TBOB(0.2, 7, 6), *ARMS(0.02, 6.0, k=8), ("hop", "w:Thank", "milo"), ("nod", "w:closely!", "tula")],
      words=[("w:Thank", "THANK YOU, TULA!", .42, .34, .6, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: a big orange sea star on the sand, Tula's nose beside it; 2 words, none of the title's words
THUMBS = {
    "za_ep67": {"place": "starsand", "cam": (1000, 800, 1300), "actors": [("turtle", 330, 1010, 1.0)],
                "props": [(A.star_thumb, 1180, 860, 1.9)],
                "words": [("A STAR?", 760, 360, 190, "sun", -5)]},
}
