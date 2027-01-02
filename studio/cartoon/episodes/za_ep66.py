"""za_ep66 - Milo's Zoo Adventures: "Who Is Swimming in the Jungle River?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey, Milo the bluebird and a capybara (a new drawing, no voice: she swims with only her eyes, ears and
nose above the water, rises out of the river, walks, nudges the mango with her nose, munches grass). Told by FLOW (docs/CARTOON_RUN.md
"FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3
questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme
is SAID, the tune is played by instruments). The first frame shows the animal itself on the move (IMPROVE Dec 19: the swimmer's eyes,
ears and nose gliding along the river), with Mango's mango floating beside it.

The story: Mango's ripest mango has dropped into the slow jungle river and floats away, and two eyes, two ears and a nose glide along
the water beside it (the hook). Mango wants her mango back (goal). SO she climbs out along her branch and hangs by her tail, BUT the mango
is too far out for her arms: obstacle 1 (too far). The river carries it down to the muddy edge, so they follow it along the bank; Mango
checks with a long stick before she steps in, BUT the water is much too deep to walk in: obstacle 2 (too deep; she stays on the bank).
The mango drifts in among the tall reeds, BUT they are too thick to see through, even from up high: obstacle 3 (too hidden). Low moment
(a little sad, never crying; Milo lands close: "let's sit and watch the water"). As they watch, the swimmer glides in and out of the
reeds, so Mango has her own idea: ask the swimmer for help. Up comes a capybara. Facts as they happen: the biggest rodent in the world;
eyes, ears and nose on top of her head, so she swims with almost all of her body under the water; partly webbed feet that paddle. She
brings the mango back with her nose. On the grassy bank Mango offers to share; the capybara munches grass and water plants instead.
Mango SAYS the rhyme, the tune on instruments. At sunset the eyes, ears and nose glide past Mango's branch again: the callback, and now
Mango knows whose they are. Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased; nobody
goes into the deep water except the capybara, who lives in it.

FACTS, read at the source on Dec 19 2026, about 9:25 AM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all six loaded, four of them as the reader's stored copies of Dec 8-19 2026):
 [SDZ]  San Diego Zoo Wildlife Alliance, Animals and Plants: Capybara (animals.sandiegozoo.org/animals/capybara; live): "No, it's a capybara,
        the largest rodent in the world!"; "its eyes, ears, and nostrils are all found near the top of the its head" (sic); "It uses those
        webbed feet (four toes on each front foot and three on each back one) to swim as well as walk."; "as they eat water plants and
        grasses"; "Capybara live in Central and South America."; "a capybara can stay underwater for up to five minutes at a time to hide
        from predators"
 [RA]   Rainforest Alliance, Capybara (rainforest-alliance.org/species/capybara; live): "Capybaras are the largest rodents on earth.";
        "the capybara's eyes, nose, and ears are located on the top of its head, allowing it to peek above the surface"; "Capybaras have
        partially webbed feet, which help to propel them through the water or swampy areas."; "They are herbivores and eat the vegetation
        that lines water sources and other aquatic plants."
 [NHM]  Natural History Museum, London, Things you might not know about capybaras (nhm.ac.uk; stored copy of Dec 19 2026): "They're the
        largest rodent in the world"; "Their eyes, ears and nostrils are positioned high on their heads, allowing them to remain mostly
        submerged"; "They have partially webbed feet"; "exceptionally strong swimmers"; "feeding on tough, fibrous vegetation such as grasses"
 [WWF]  World Wildlife Fund, Are capybaras rodents? And 5 other capybara facts (worldwildlife.org; stored copy of Dec 18 2026): "the
        largest rodent in the world!"; "their eyes, ears, and nostrils are on top of their head, which lets them stay mostly submerged for
        long periods of time."; "Capybaras have webbed feet like frogs and ducks, helping them swim fast."; "Capybaras' preferred meal
        consists of grasses and aquatic plants."
 [NG]   National Geographic, Capybara (nationalgeographic.com/animals/mammals/facts/capybara; stored copy of Dec 19 2026): "the biggest
        rodent on Earth"; "Small eyes, noses, and hairless ears are located high on their heads"; "Their toes are partially webbed for
        paddling around"; "Like beavers, capybaras are strong swimmers."
 [PBS]  PBS Nature, Capybara fact sheet (pbs.org/wnet/nature/blog/capybara-fact-sheet; stored copy of Dec 8 2026): "Capybaras are the
        largest rodent species."; "They use their slightly webbed feet to swim and dive away from threats."; "Capybaras are herbivores,
        grazing on grasses and water plants"
 Said as facts: the capybara is the biggest rodent in the whole world [SDZ, RA, NHM, WWF, NG, PBS]; her eyes, ears and nose are up on top
 of her head, so she can swim with almost all of her body under the water [SDZ, RA, NHM, WWF, NG]; her toes have skin between them (partly
 webbed), a bit like a duck's feet, and that helps her swim / paddle [SDZ, RA, NHM, WWF "like frogs and ducks", NG "for paddling", PBS];
 capybaras eat grasses and water plants [SDZ, RA, NHM, WWF, NG, PBS]; capybaras are strong swimmers [NHM, NG].
 NOT said as facts (the story's): that this capybara is a "she", that she likes grass "better than" mangoes (SDZ names melons in the dry
 season, so "she would rather have grass" is her choice in the story only), that capybaras help other animals; the five minutes under
 water (read, left out: on every page it is tied to hiding from predators); where capybaras live (no page says the jungle/rainforest
 itself: NG "bodies of water found in forests", RA "dense vegetation around rivers"; the river is the story's place).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep66 as A           # the river places, the capybara, the mango, the reeds, the boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

RIV = {"riverbend", "shallows", "reedbed", "grassbank", "river_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Mango's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep54's helper)."""
    if place not in RIV or "mango" in (kw.get("hide") or ()): return cam, kw
    ma = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "mango" and a[1] == "monkey"]
    if not ma: return cam, kw
    fy = ma[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep60's helper). Feet above the caption band first."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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


EP = {"id": "za_ep66", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Is Swimming in the Jungle River?", "thumb_text": "PEEK!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is swimming in the jungle river? Mango's ripest mango plops into the slow river and floats away, and two eyes, two "
                      "ears and a little nose keep gliding along the water beside it. But the mango is too far out to reach, the water is too "
                      "deep to walk in, and then the mango drifts into the tall reeds! Then Mango has an idea: ask the swimmer. A gentle jungle "
                      "story for ages 2-6 about asking a friend for help, with a little tune and a quiz at the end.\n"
                      "Kids see that the capybara is the biggest rodent in the world, that its eyes, ears and nose are on top of its head so it "
                      "can swim with almost all of its body under the water, that its toes are partly webbed to help it paddle, and that "
                      "capybaras eat grasses and water plants.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Capybara); Rainforest Alliance (Capybara); Natural History "
                      "Museum, London (Things you might not know about capybaras); World Wildlife Fund (Capybara facts); National Geographic "
                      "(Capybara); PBS Nature (Capybara fact sheet)."),
      "tags": ["capybara", "capybara for kids", "capybara cartoon", "capybara facts for kids", "biggest rodent", "jungle river", "river animals for kids",
               "jungle animals for kids", "spider monkey", "monkey cartoon", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930                                                     # where feet stand on the river banks
BRY = A.BRY                                                 # the top of the branch over the river in "riverbend" (430)
MA = lambda x, y=G, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MH = lambda x, y=BRY + 40, s=.62: ("mango", "monkey_hang", x, y, s)       # Mango hanging by her tail from the branch
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
MS = lambda x, y=G + 10, s=.5: ("milo", "milo", x, y, s)                  # Milo standing
STAGES = {
    "riverbend": [MA(420), MI(700, 520)],
    "shallows": [MA(560), MI(820, 520)],
    "reedbed": [MA(300), MI(560, 520)],
    "grassbank": [MA(560), MI(820, 520)],
    "river_eve": [MA(760, BRY + 5), MI(1040, 360)],
    "zoo_eve": [MI(1180, 440)],
    "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920)
MC = lambda place, w=780, dx=140, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)       # Mango's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo
LOOK = lambda at, a, who="mango": ("lookat", at, who, a)

# ---------------------------------------------------------------- the capybara, the water, the mango
CS = .8                                   # the capybara's size: much bigger than a spider monkey
TOP = 292                                 # only her eye, ear and nostril bumps reach above y -284 (art_za_ep66)
WL = {"riverbend": 960, "shallows": 960, "reedbed": 960, "river_eve": 890}       # the swim water line in each place
X0 = {"riverbend": 660, "shallows": 1000, "reedbed": 560, "river_eve": 660}       # where the water starts (left edge of the water in front)
SWIM = lambda place, x, pid="cp", left=False, s=CS, hidden=False: prop(pid, A.capy_l if left else A.capy, x, WL[place] + round(TOP * s), s, hidden)
STANDW = lambda place, x, pid="cp", left=True, s=CS: prop(pid, A.capy_l if left else A.capy, x, WL[place] + 70, s)    # standing in the water up to her legs
WF = lambda place, pid="wf": prop(pid, lambda q: A.wfront(q, X0[place], WL[place]), 0, 0, 1.0)
RG = lambda x, y, pid="rg": prop(pid, A.ring, x, y, .8)
MGO = lambda x, y, pid="mg", s=.8: prop(pid, A.mango, x, y, s)                   # Mango's mango (anchored at its bottom)
FLOATY = lambda place, x, pid="mg": MGO(x, WL[place] + 34, pid)                   # floating: its bottom under the water line
CAPY = lambda x, y=G, left=False, pid="cp", s=CS: prop(pid, A.capy_l if left else A.capy, x, y, s)     # on the bank
GRASS = lambda x, y=G + 20, pid="gr": prop(pid, A.grass, x, y, 1.0)
REEDS = lambda x=1260, y=1000, pid="rd", s=1.0: prop(pid, lambda q: A.reeds(q, 11, 3), x, y, s)


def GLIDE(at, dx, d, pid="cp", what="two eyes, two ears and a nose glide along the water"):
    n = max(1, int(d / .6)) | 1
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-b" % pid, {"y": -7, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def PADDLE(at, d, pid="cp"):
    n = max(1, int(d / .25)) | 1
    return [("to", at, "#{p}%s-fl,#{p}%s-br" % (pid, pid), {"rotation": 24, "svgOrigin": "110 -110", "duration": .25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""),
            ("to", at, "#{p}%s-bl,#{p}%s-fr" % (pid, pid), {"rotation": -24, "svgOrigin": "-190 -110", "duration": .25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def CWALK(at, dx, d, pid="cp", dy=0, what="the capybara walks"):
    n = max(1, int(d / .3)) | 1
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-fl,#{p}%s-br" % (pid, pid), {"rotation": 12, "svgOrigin": "110 -110", "duration": .3, "yoyo": True, "repeat": n}, ""),
            ("to", at, "#{p}%s-bl,#{p}%s-fr" % (pid, pid), {"rotation": -12, "svgOrigin": "-190 -110", "duration": .3, "yoyo": True, "repeat": n}, ""),
            ("to", at, "#{p}%s-b" % pid, {"y": -6, "duration": .3, "yoyo": True, "repeat": n}, "")]
def CEAR(at, pid="cp"): return ("to", at, "#{p}%s-ear" % pid, {"rotation": -18, "transformOrigin": "50% 100%", "duration": .12, "yoyo": True, "repeat": 3}, "the capybara wiggles an ear")
def CBLINK(at, pid="cp"): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "the capybara blinks")
def CNOD(at, pid="cp", n=1): return ("to", at, "#{p}%s-head" % pid, {"rotation": 6, "svgOrigin": "150 -170", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the capybara nods")
def CHEAD(at, a, d=.5, pid="cp", what="the capybara bends her head"): return ("to", at, "#{p}%s-head" % pid, {"rotation": a, "svgOrigin": "150 -170", "duration": d, "ease": "power2.inOut"}, what)
def MUNCH(at, n=6, pid="cp"): return ("to", at, "#{p}%s-jaw" % pid, {"opacity": 1, "y": 7, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the capybara munches")
def RISE(at, place, dy, d=1.4, pid="cp"): return ("to", at, "#{p}%s_w" % pid, {"y": "-=%d" % dy, "duration": d, "ease": "sine.out"}, "the capybara comes up out of the water")
def SINKC(at, dy, d=1.2, pid="cp"): return ("to", at, "#{p}%s_w" % pid, {"y": "+=%d" % dy, "duration": d, "ease": "sine.in"}, "she slips back under the water")
def BOB(at, d, pid="mg", what="the mango bobs on the water"):
    n = max(1, int(d / .5)) | 1
    return ("to", at, "#{p}%s-in" % pid, {"y": -8, "rotation": 4, "svgOrigin": "0 -60", "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
def DRIFT(at, dx, d, pid="mg", dy=0, what="the mango floats away"): return ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "sine.inOut"}, what)
def RINGS(at, pid="rg"): return [("fromto", at, "#{p}%s-in" % pid, {"opacity": .9, "scale": .5, "transformOrigin": "50% 50%"}, {"opacity": 0, "scale": 1.6, "duration": 1.6, "repeat": 2, "ease": "sine.out"}, "ripples ring out")]
NORING = lambda pid="rg": ("fromto", 0.02, "#{p}%s-in" % pid, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def TAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def DROOP(at): return ("to", at, "#{p}mango-tail", {"rotation": 28, "svgOrigin": "40 -80", "duration": .8, "ease": "sine.out"}, "Mango's tail droops")
def SWAY(at, n=3): return ("to", at, "#{p}mango-swing", {"rotation": 6, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Mango swings from her tail")
def WOB(at, pid="rd", n=3): return ("to", at, "#{p}%s-in" % pid, {"rotation": 2, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the reeds wobble")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: E G C G | D G B | C A F | E G C), checked by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 G4:1 B4:1", "rest": 1},      # eyes and ears and a little nose, gliding where the river goes (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 E4:1 G4:1 C5:1", "rest": 1}])     # paddle, paddle, toes so wide, a friend to swim right by my side (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Eyes and ears and a little nose, gliding where the river goes! Paddle, paddle, toes spread wide, a capybara swimming at my side, hooray!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Is the capybara the biggest rodent in the world, or the smallest?", "right": "BIGGEST", "wrong": ["SMALLEST"],
     "rev": ("The biggest rodent in the whole wide world!", "THE BIGGEST!")},
    {"q": "What peeked out of the water while the capybara swam? Her eyes, ears and nose, or her tail?", "right": "EYES", "wrong": ["TAIL"],
     "rev": ("Eyes, ears and nose, all up on top of her head!", "EYES, EARS, NOSE!")},
    {"q": "What helps a capybara paddle? Toes with skin between them, or a little boat?", "right": "TOES", "wrong": ["BOAT"],
     "rev": ("Toes with skin between them. Paddle, paddle!", "WEBBED TOES!")},
    {"q": "What did the capybara munch on the bank? Grass, or pebbles?", "right": "GRASS", "wrong": ["PEBBLES"],
     "rev": ("Grass and juicy water plants. Munch, munch!", "GRASS!")},
    {"q": "How did Mango get her mango back? She asked the capybara for help, or she flew?", "right": "ASKED", "wrong": ["FLEW"],
     "rev": ("She asked her new friend, ever so nicely.", "SHE ASKED!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

BANKST = [MA(420), MI(700, 520)]              # Mango on the near bank under her tree
ONBR = [MA(560, BRY + 2), MI(380, BRY - 90)]   # Mango out on her branch
HANG = [MH(900), MI(640, BRY - 80)]            # hanging by her tail over the river
SHL = [MA(760, 928), MI(560, 520)]             # at the muddy edge
RDB = [MA(300), MI(560, 520)]                  # on the bank by the reeds
SAD = [MA(300), MS(510, 942)]                  # Milo standing beside her
GBK = [MA(420), MI(260, 520)]                  # the grassy bank
EVE = [MA(560, BRY + 2), MI(780, BRY - 70)]    # back on the branch at sunset

SHOTS = [
    # ------------------------------------------------------------ HOOK: on frame one the swimmer's eyes, ears and nose glide along the river, Mango's mango floating beside them
    S("riverbend", (1080, 880, 860), "Who is swimming in the jungle river? Look, Mango! Two eyes, two ears and a nose, gliding along the water, right beside your mango!", q=True, beat="hook", tag="hook: the swimmer and the mango",
      cam2=(1260, 890, 800), actors=BANKST, hide=["mango", "milo"], props=[SWIM("riverbend", 860), FLOATY("riverbend", 1330), WF("riverbend"), RG(1000, 962)],
      fx=[*GLIDE(0.02, 330, 9.5), BOB(0.02, 9.5), DRIFT(0.02, 220, 9.5, what="the mango floats along"), NORING(), *RINGS("w:nose,"), CEAR("w:ears"), CBLINK("w:eyes,")],
      words=[("w:nose,", "WHO IS IT?", .3, .26, .62, "sun"), ("w:mango!:2", "THE MANGO!", .74, .26, .56, "pill")]),
    S("riverbend", MC("riverbend", 800, stage=BANKST), "My mango! It fell off my branch, plop, into the river. It's my ripest one. I want it back, Milo!", who="mango", beat="hook", tag="Mango: I want it back",
      actors=BANKST, hide=["milo"], fx=[("face", 0.02, "mango", "wow"), LOOK(0.2, 12), ("arm", "w:plop,", "mango", "r", -110), ("face", "w:ripest", "mango", "happy"), ("hop", "w:Milo!", "mango"), TAIL("w:want", 5)],
      words=[("w:plop,", "PLOP!", .74, .3, .8, "sun"), ("w:back,", "GET IT BACK!", .74, .46, .54, "pill")]),
    S("riverbend", MB("riverbend", 820, stage=BANKST), "I'm Milo the bluebird, and Mango the spider monkey is my friend. Hold on, mango, here we come!", beat="hook", tag="hook: Milo",
      cam2=(MB("riverbend", 820, stage=BANKST)[0], MB("riverbend", 820, stage=BANKST)[1], 720), actors=BANKST, hide=["mango"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("flap", "w:Hold", "milo", 4), ("hop", "w:come!", "milo")],
      words=[("w:Milo", "MILO!", .24, .3, .8, "sun"), ("w:come!", "HERE WE COME!", .24, .46, .5, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: too far: out along the branch, hanging by her tail, the mango out of reach
    S("riverbend", WIDE, "So Mango scrambles up her tree and out along the long branch, over the water. Below her, the mango bobs along.", trans="iris", beat="goal", tag="Mango runs out along the branch",
      cam2=(1000, 560, 1760), actors=ONBR, props=[FLOATY("riverbend", 1250), WF("riverbend")],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 340, 4.4), ("fly", 0.3, "milo", 1180, BRY - 160, 4.0), BOB(0.02, 9.0), DRIFT(0.02, 120, 9.0), TAIL("w:branch,", 5), LOOK("w:Below", 14)],
      words=[("w:branch,", "THE LONG BRANCH!", .72, .42, .56, "sun")]),
    S("riverbend", (1000, 640, 1100), "Mango holds on tight with her tail, hangs upside down, and stretches her long arms. Stretch, stretch, stretch!", beat="obstacle1", tag="Mango hangs and stretches",
      cam2=(1020, 660, 1040), actors=HANG, props=[FLOATY("riverbend", 1380), WF("riverbend")],
      fx=[("face", 0.02, "mango", "happy"), SWAY(0.1, 2), ("arm", "w:stretches", "mango", "l", 60), ("arm", "w:stretches", "mango", "r", -60), BOB(0.02, 9.0), DRIFT(0.02, 60, 9.0),
          ("arm", "w:Stretch,:2", "mango", "r", -80), ("arm", "w:stretch!", "mango", "r", -50), ("flap", "w:tail,", "milo", 4)],
      words=[("w:tail,", "HOLD ON TAIL!", .2, .26, .5, "pill"), ("w:Stretch,:1", "STRETCH!", .8, .3, .6, "sun")]),
    S("riverbend", (960, 760, 900), "It's no good, Milo! The mango is too far out. My arms are long, but not that long!", who="mango", beat="obstacle1", tag="Mango: too far",
      cam2=(960, 760, 820), actors=HANG, hide=["milo"], props=[FLOATY("riverbend", 1440), WF("riverbend")],
      fx=[("face", 0.02, "mango", "sad"), SWAY(0.1, 3), ("arm", 0.2, "mango", "r", -70), ("arm", "w:far", "mango", "r", -30), ("face", "w:long,", "mango", "happy"), BOB(0.02, 8.0)],
      words=[("w:far", "TOO FAR!", .24, .28, .62, "pill")]),
    S("riverbend", MB("riverbend", 800, stage=[MH(900), MI(1100, 560)]), "The river is carrying your mango away, Mango. Quick, down the tree! We can follow it along the bank.", beat="obstacle1", tag="Milo: follow it along the bank",
      actors=[MH(900), MI(1100, 560)], hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:away,", "milo"), ("face", "w:Quick,", "milo", "happy"), ("flap", "w:follow", "milo", 4), ("fly", "w:bank.", "milo", 1260, 520, 1.2)],
      words=[("w:follow", "FOLLOW IT!", .3, .3, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: too deep: at the muddy edge she checks with a long stick, and stays on the bank
    S("shallows", WIDE, "So along the bank they hurry, to where the river is slow and muddy at the edge. And the mango drifts in, close to the shore.", trans="iris", beat="obstacle2", tag="along the bank to the muddy edge",
      cam2=(1000, 560, 1760), actors=[MA(120, 920), MI(300, 500)], props=[FLOATY("shallows", 1500), WF("shallows")],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 620, 5.0), ("fly", 0.3, "milo", 860, 480, 5.0), BOB(0.02, 10.0), DRIFT(0.02, -260, 9.0, what="the mango drifts close to the shore"), TAIL("w:muddy", 5), LOOK("w:shore.", 12)],
      words=[("w:muddy", "MUDDY EDGE", .5, .2, .5, "pill"), ("w:shore.", "SO CLOSE!", .66, .34, .56, "sun")]),
    S("shallows", MC("shallows", 820, stage=SHL), "It's so close now! Maybe I can walk out and pick it up. But first, I'll check how deep the water is.", who="mango", beat="obstacle2", tag="Mango: first I'll check",
      actors=SHL, hide=["milo"], props=[FLOATY("shallows", 1240), WF("shallows")],
      fx=[("face", 0.02, "mango", "happy"), LOOK(0.02, 14), ("arm", "w:pick", "mango", "r", -100), ("arm", "w:first,", "mango", "r", 0), ("face", "w:check", "mango", "wow"), ("nod", "w:deep", "mango"), BOB(0.02, 8.0)],
      words=[("w:check", "CHECK FIRST!", .74, .3, .56, "sun")]),
    S("shallows", (1080, 760, 1100), "She pushes a long stick into the water. Down it goes, and down, and down, until only the very top sticks out.", beat="obstacle2", tag="the stick goes down and down",
      cam2=(1080, 760, 1000), actors=[MA(850, 930), MI(560, 520)], hide=["milo"], props=[prop("sk", A.stick, 1010, 640, 1.0), FLOATY("shallows", 1240), WF("shallows")],
      fx=[("face", 0.02, "mango", "happy"), ("arm", 0.1, "mango", "r", -80), ("to", "w:pushes", "#{p}sk_w", {"y": "+=90", "duration": 1.0, "ease": "sine.inOut"}, "the stick goes into the water"),
          ("to", "w:down,:1", "#{p}sk_w", {"y": "+=70", "duration": .9, "ease": "sine.inOut"}, "and down"), ("to", "w:down,:2", "#{p}sk_w", {"y": "+=70", "duration": .9, "ease": "sine.inOut"}, "and down"),
          ("face", "w:only", "mango", "wow"), BOB(0.02, 9.0), LOOK("w:top", 8)],
      words=[("w:down,:1", "DOWN...", .78, .26, .5, "pill"), ("w:down,:2", "AND DOWN!", .78, .4, .5, "pill")]),
    S("shallows", MC("shallows", 820, stage=SHL), "Ooh, much too deep for a little monkey! I'll stay right here, on the dry bank.", who="mango", beat="obstacle2", tag="Mango: too deep, I'll stay here",
      actors=SHL, hide=["milo"], props=[FLOATY("shallows", 1260), WF("shallows")],
      fx=[("face", 0.02, "mango", "wow"), LOOK(0.02, 10), ("face", "w:deep", "mango", "sad"), ("arm", "w:stay", "mango", "r", 0), ("nod", "w:dry", "mango"), BOB(0.02, 6.0), TAIL("w:bank.", 3)],
      words=[("w:deep", "TOO DEEP!", .74, .3, .66, "pill")]),
    S("shallows", MB("shallows", 800, stage=[MA(760, 928), MI(820, 520)]), "Good thinking, Mango! But look who doesn't mind deep water one bit!", beat="obstacle2", tag="Milo: good thinking",
      actors=[MA(760, 928), MI(820, 520)], hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:thinking,", "milo"), ("flap", "w:Deep", "milo", 4), ("face", "w:look", "milo", "wow"), ("hop", "w:bit!", "milo")],
      words=[("w:thinking,", "GOOD THINKING!", .3, .3, .5, "sun")]),
    S("shallows", (1500, 840, 1100), "The swimmer paddles out past the stones, and the river turns the mango round, and round, and off it floats again.", beat="obstacle2", tag="the swimmer paddles; the mango floats on",
      cam2=(1520, 850, 1000), actors=SHL, hide=["mango", "milo"], props=[SWIM("shallows", 1100), FLOATY("shallows", 1300), WF("shallows"), RG(1200, 962)],
      fx=[*GLIDE(0.02, 560, 9.0), NORING(), *RINGS("w:paddles"), ("to", "w:round,:1", "#{p}mg-in", {"rotation": 360, "svgOrigin": "0 -70", "duration": 2.4, "ease": "sine.inOut"}, "the mango turns round and round"),
          DRIFT("w:off", 420, 3.0), CBLINK("w:stones,"), CEAR("w:again.")],
      words=[("w:round,:1", "ROUND AND ROUND", .3, .26, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: too hidden: the mango slips in among the tall reeds
    S("reedbed", WIDE, "Round the bend, tall green reeds grow out of the water. And the mango slips right in among them.", trans="iris", beat="obstacle3", tag="the mango slips into the reeds",
      cam2=(1000, 560, 1760), actors=[MA(80), MI(300, 480)], props=[FLOATY("reedbed", 760), WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 220, 3.0), ("fly", 0.3, "milo", 560, 480, 3.6), BOB(0.02, 10.0), DRIFT(0.02, 560, 8.0, what="the mango floats into the reeds"),
          WOB("w:slips"), ("face", "w:slips", "mango", "wow"), LOOK("w:among", 10)],
      words=[("w:reeds", "TALL REEDS", .6, .2, .5, "sun")]),
    S("reedbed", (1200, 480, 1200), "I'll look from up high! Green, and green, and more green. I can't see your mango anywhere in there.", beat="obstacle3", tag="Milo looks from up high",
      cam2=(1200, 500, 1200), actors=[MA(300), MI(700, 520)], hide=["mango"], props=[WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.2, "milo", 1100, 330, 1.6), ("flap", "w:Green,", "milo", 4), ("fly", "w:more", "milo", 1400, 330, 1.8), ("face", "w:can't", "milo", "sad"), WOB("w:green.", "rd", 2), ("flap", "w:there.", "milo", 2)],
      words=[("w:Green,", "GREEN...", .3, .5, .5, "pill"), ("w:more", "MORE GREEN!", .3, .64, .5, "pill")]),
    S("reedbed", MC("reedbed", 800, stage=RDB), "The reeds are too thick to see through, and too wobbly to climb. My mango is hiding where nobody can see it at all.", who="mango", beat="obstacle3", tag="Mango: too thick to see through",
      actors=RDB, hide=["milo"], props=[WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "mango", "wow"), LOOK(0.02, 12), ("face", "w:wobbly", "mango", "sad"), LOOK("w:hiding", 16), DROOP("w:see")],
      words=[("w:thick", "TOO THICK!", .74, .3, .62, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("reedbed", MC("reedbed", 860, stage=SAD), "Too far from my branch. Too deep to walk in. And now it's hidden in the reeds. I think my mango is gone for good.", who="mango", beat="low", tag="Mango: gone for good",
      actors=SAD, hide=["milo"], props=[WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "mango", "sad"), LOOK(0.02, 10), LOOK("w:deep", 4), LOOK("w:hidden", 14), DROOP(0.1), ("blinkslow", "w:gone", "mango", 1)],
      words=[("w:branch.", "TOO FAR", .74, .26, .46, "pill"), ("w:in.", "TOO DEEP", .74, .36, .46, "pill"), ("w:reeds.", "TOO HIDDEN", .74, .46, .46, "pill")]),
    S("reedbed", (420, 760, 900), "Milo lands right beside her. Don't give up yet, Mango. Let's sit, and watch the water.", beat="low", tag="Milo lands close: watch the water",
      cam2=(430, 770, 860), actors=[MA(300), MI(560, 600)],
      fx=[("face", 0.02, "mango", "sad"), LOOK(0.02, 10), ("fly", 0.2, "milo", 510, 942, 2.4), ("face", "w:Don't", "milo", "happy"), ("hop", "w:Mango.", "milo"), LOOK("w:sit", 4), ("hop", "w:water.", "milo"), ("face", "w:water.", "mango", "happy")],
      words=[("w:watch", "WATCH THE WATER", .7, .26, .46, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: the swimmer goes in and out of the reeds
    S("reedbed", (1000, 820, 1300), "As they watch, two eyes, two ears and a nose glide out of the reeds, turn round, and slide back in.", beat="solution", tag="the swimmer glides out of the reeds",
      cam2=(1020, 830, 1200), actors=SAD, hide=["mango", "milo"], props=[SWIM("reedbed", 1200, left=True), WF("reedbed"), REEDS(), RG(1000, 962)],
      fx=[*GLIDE(0.02, -340, 3.6), NORING(), *RINGS("w:glide"), ("to", "w:turn", "#{p}cp", {"scaleX": -1, "svgOrigin": "0 0", "duration": .3}, "the swimmer turns round"), *GLIDE("w:slide", 420, 3.6, what="it slides back into the reeds"), WOB("w:slide"), CEAR("w:ears")],
      words=[("w:glide", "IN AND OUT", .3, .26, .5, "pill")]),
    S("reedbed", MC("reedbed", 800, stage=SAD), "Milo! The swimmer goes in and out of the reeds. It could find my mango! Hello, swimmer! Could you help us, please?", who="mango", beat="solution", tag="Mango's idea: ask the swimmer",
      actors=SAD, hide=["milo"], props=[WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "mango", "wow"), LOOK(0.02, 12), ("hop", "w:Milo!", "mango"), ("face", "w:find", "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -120), ("arm", "w:help", "mango", "r", -60), TAIL("w:please?", 5)],
      words=[("w:find", "ASK FOR HELP!", .74, .3, .54, "sun")]),
    S("reedbed", (1020, 720, 1300), "Up comes a big round head. Then a big brown back. And there, standing in the river, is a capybara!", beat="solution", tag="up comes a capybara",
      cam2=(1040, 700, 1200), actors=SAD, hide=["mango", "milo"], props=[SWIM("reedbed", 1060, left=True), WF("reedbed"), REEDS(1800), RG(1000, 962)],
      fx=[NORING(), *RINGS(0.2), RISE("w:Up", "reedbed", 90, 1.2), RISE("w:back.", "reedbed", 80, 1.2), CBLINK("w:standing"), CEAR("w:capybara!"), CNOD("w:capybara!")],
      words=[("w:capybara!", "A CAPYBARA!", .3, .26, .66, "sun")]),
    # ------------------------------------------------------------ the facts, as the capybara shows them
    S("reedbed", (1000, 790, 1000), "A capybara is the biggest rodent in the whole world. No other rodent anywhere is as big as she is!", beat="fact", tag="fact: the biggest rodent in the world",
      cam2=(1010, 790, 920), actors=SAD, hide=["mango", "milo"], props=[STANDW("reedbed", 1060), WF("reedbed"), REEDS(1800)],
      fx=[CBLINK(0.6), CEAR("w:biggest"), CNOD("w:world."), ("to", "w:big", "#{p}cp-b", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 1}, "she puffs up, proud"), CBLINK("w:she")],
      words=[("w:biggest", "THE BIGGEST", .24, .24, .5, "sun"), ("w:rodent:1", "RODENT", .24, .38, .56, "pill")]),
    S("reedbed", MC("reedbed", 800, stage=SAD), "Hello, capybara! I'm Mango. My mango is hiding in your reeds. Could you swim in, and find it for me?", who="mango", beat="solution", tag="Mango asks the capybara",
      actors=SAD, hide=["milo"], props=[WF("reedbed"), REEDS()],
      fx=[("face", 0.02, "mango", "happy"), LOOK(0.02, 12), ("arm", "w:hiding", "mango", "r", -100), ("arm", "w:swim", "mango", "r", -40), ("nod", "w:me?", "mango"), TAIL("w:find", 3)],
      words=[("w:find", "PLEASE?", .74, .3, .66, "pill")]),
    S("reedbed", (1000, 800, 1300), "The capybara nods, and slips back into the river. Now only her eyes, her ears and her nose are above the water.", beat="solution", tag="she slips back in and swims",
      cam2=(1040, 810, 1200), actors=SAD, hide=["mango", "milo"], props=[STANDW("reedbed", 900, left=False), WF("reedbed"), REEDS(1600), RG(940, 962)],
      fx=[CNOD("w:nods,"), NORING(), SINKC("w:slips", 154, 1.2), *RINGS("w:slips"), *GLIDE("w:Now", 300, 5.0), CEAR("w:ears"), CBLINK("w:eyes,")],
      words=[("w:eyes,", "EYES", .2, .3, .46, "sun"), ("w:ears", "EARS", .2, .42, .46, "sun"), ("w:nose", "NOSE", .2, .54, .46, "sun")]),
    S("paper_blue", (960, 560, 1700), "Her eyes, her ears and her nose are all up on top of her head. So she can swim with almost all of her body under the water, and still look and listen.", trans="iris", beat="fact", tag="fact: eyes, ears and nose on top",
      props=[prop("sb", A.swimboard, 960, 560, 1.0)],
      fx=[("to", 0.2, "#{p}sb-sw", {"x": "+=160", "duration": 9.0, "ease": "none"}, "the capybara swims along the board"),
          ("to", 0.2, "#{p}sbc-fl,#{p}sbc-br", {"rotation": 24, "svgOrigin": "110 -110", "duration": .25, "yoyo": True, "repeat": 35}, "her feet paddle under the water"),
          ("to", 0.2, "#{p}sbc-bl,#{p}sbc-fr", {"rotation": -24, "svgOrigin": "-190 -110", "duration": .25, "yoyo": True, "repeat": 35}, ""),
          ("to", "w:look,", "#{p}sbc-eye-lid", {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "she looks"),
          ("to", "w:listen", "#{p}sbc-ear", {"rotation": -18, "transformOrigin": "50% 100%", "duration": .12, "yoyo": True, "repeat": 3}, "she listens")],
      words=[("w:top", "ON TOP!", .72, .22, .56, "sun"), ("w:under", "UNDER THE WATER", .3, .76, .46, "pill")]),
    S("paper_blue", (960, 560, 1500), "And under the water, her feet paddle, paddle. Her toes have skin in between them, a bit like a duck's feet. That helps her swim.", beat="fact", tag="fact: partly webbed toes",
      props=[prop("fb", A.footboard, 960, 560, 1.1)],
      fx=[("to", 0.2, "#{p}fb-foot", {"rotation": 14, "svgOrigin": "0 -200", "duration": .5, "yoyo": True, "repeat": 17, "ease": "sine.inOut"}, "the webbed foot paddles"),
          ("fromto", "w:paddle,:1", "#{p}fb-drop0,#{p}fb-drop1,#{p}fb-drop2", {"opacity": 0, "y": 0}, {"opacity": 1, "y": -30, "duration": .5, "stagger": .2, "yoyo": True, "repeat": 3}, "water drops")],
      words=[("w:skin", "WEBBED TOES", .5, .2, .56, "sun"), ("w:duck's", "LIKE A DUCK!", .82, .7, .42, "pill")]),
    S("reedbed", (1300, 820, 1200), "Into the reeds she paddles, and the reeds wibble and wobble. Then out she comes again, pushing the mango along with her nose!", trans="iris", beat="solution", tag="out of the reeds with the mango",
      cam2=(1200, 830, 1100), actors=SAD, hide=["mango", "milo"], props=[SWIM("reedbed", 1100), FLOATY("reedbed", 1180), WF("reedbed"), REEDS(1500), RG(1300, 962)],
      fx=[*GLIDE(0.02, 360, 2.4, what="she paddles into the reeds"), WOB("w:wibble", "rd", 3), ("to", "w:out", "#{p}cp", {"scaleX": -1, "svgOrigin": "0 0", "duration": .3}, "she turns round"), 
          *GLIDE("w:comes", -300, 4.0, what="she pushes the mango out of the reeds"), DRIFT("w:comes", -300, 4.0, what="the mango comes along with her nose"), NORING(), *RINGS("w:pushing"), BOB(0.02, 9.0)],
      words=[("w:nose!", "THE MANGO!", .3, .26, .6, "sun")]),
    S("reedbed", (560, 760, 1100), "Nudge, nudge, all the way to the bank. Mango reaches down, and there it is, safe and sound in her hands.", beat="solution", tag="the mango is back in Mango's hands",
      cam2=(540, 750, 1000), actors=[MA(380)], hide=["milo"], props=[SWIM("reedbed", 1080, left=True), FLOATY("reedbed", 760), WF("reedbed"), REEDS(1600)],
      fx=[*GLIDE(0.02, -120, 3.0, what="nudge, nudge"), DRIFT(0.02, -80, 3.0, what="the mango comes to the bank"), ("face", 0.02, "mango", "wow"), ("arm", "w:reaches", "mango", "r", -40),
          ("to", "w:reaches", "#{p}mg_w", {"x": 462, "y": 900, "duration": .8, "ease": "back.out(1.6)"}, "Mango lifts the mango out of the water"), ("face", "w:safe", "mango", "happy"), ("hop", "w:hands.", "mango"), CBLINK("w:bank.")],
      words=[("w:Nudge,:1", "NUDGE, NUDGE!", .74, .26, .5, "pill")]),
    S("reedbed", MC("reedbed", 800, stage=[MA(380)]), "My mango! Thank you, capybara! You found it, when nobody else could.", who="mango", beat="solution", tag="Mango: thank you, capybara",
      actors=[MA(380)], hide=["milo"], props=[MGO(462, 900), WF("reedbed")],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:mango!", "mango"), ("nod", "w:Thank", "mango"), TAIL("w:found", 5), ("hop", "w:could.", "mango")],
      words=[("w:Thank", "THANK YOU!", .74, .3, .6, "sun")]),
    # ------------------------------------------------------------ the grassy bank: share, and the capybara munches grass
    S("grassbank", WIDE, "Up onto the soft, grassy bank they go, all three of them together, the capybara still dripping from her swim.", trans="iris", beat="solution", tag="up onto the grassy bank",
      cam2=(1000, 560, 1760), actors=[MA(120), MI(200, 460)], props=[CAPY(500), GRASS(1500)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 300, 5.0), ("fly", 0.3, "milo", 500, 440, 5.0), *CWALK(0.1, 700, 6.0), CEAR("w:together,"), CBLINK("w:dripping")],
      words=[("w:together,", "ALL TOGETHER!", .5, .2, .56, "sun")]),
    S("grassbank", MC("grassbank", 800, stage=GBK), "Would you like half of my mango? It's the sweetest, juiciest one on my whole tree.", who="mango", beat="solution", tag="Mango offers to share",
      actors=GBK, hide=["milo"], props=[MGO(500, 900, s=.7), GRASS(1500)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:half", "mango", "r", -60), ("nod", "w:sweetest,", "mango"), TAIL("w:tree.", 5)],
      words=[("w:half", "SHARE?", .74, .3, .7, "sun")]),
    S("grassbank", (1200, 700, 1100), "The capybara sniffs the mango, then bends down to the grass instead. Capybaras eat grasses, and water plants. Munch, munch, munch.", beat="fact", tag="fact: grasses and water plants",
      cam2=(1220, 700, 1000), actors=GBK, hide=["mango", "milo"], props=[CAPY(1200, left=True), GRASS(1500)],
      fx=[CHEAD("w:sniffs", -8, .4, what="she sniffs the mango"), CHEAD("w:bends", 26, .7, what="she bends down to the grass"), MUNCH("w:grasses,", 6), MUNCH("w:Munch,:1", 6), CBLINK("w:plants.")],
      words=[("w:grasses,", "GRASS", .26, .26, .56, "sun"), ("w:plants.", "WATER PLANTS", .26, .4, .5, "pill")]),
    S("grassbank", (860, 680, 1460), "Mmm! Sweet and sticky. What a lovely river picnic, with a brand new friend!", who="mango", beat="solution", tag="Mango eats her mango",
      cam2=(870, 690, 1400), actors=GBK, hide=["milo"], props=[MGO(500, 900, s=.7), CAPY(1200, left=True), GRASS(1500)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", 0.1, "mango", "r", -60), ("hop", "w:Mmm!", "mango"), CHEAD(0.1, 26, .5), MUNCH(0.4, 10), ("nod", "w:sticky,", "mango"), TAIL("w:picnic,", 5), CBLINK("w:friend!")],
      words=[("w:picnic,", "RIVER PICNIC!", .3, .26, .5, "sun")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("grassbank", (800, 640, 1500), RHYME, who="mango", beat="solution", tag="the capybara rhyme",
      cam2=(840, 650, 1400), actors=GBK, hide=["milo"], props=[CAPY(1200, left=True), GRASS(1500)],
      fx=[("face", 0.02, "mango", "happy"), ("nod", "w:nose,", "mango"), CEAR("w:ears"), CBLINK("w:nose,"), ("arm", "w:gliding", "mango", "r", -100), ("arm", "w:goes!", "mango", "r", 0),
          TAIL("w:Paddle,:1", 5), CNOD("w:wide,"), ("hop", "w:capybara", "mango"), CNOD("w:hooray!")],
      words=[("w:nose,", "EYES, EARS, NOSE", .3, .2, .4, "pill"), ("w:Paddle,:1", "PADDLE, PADDLE!", .3, .34, .42, "sun")]),
    S("grassbank", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the capybara tune", cam2=(960, 560, 1760),
      actors=GBK, props=[CAPY(1200, left=True), GRASS(1600)],
      fx=[("face", 0.02, "mango", "happy"), *CWALK(TB(0), -200, 4.8, what="the capybara trots to the tune"), CNOD(TB(8), "cp", 2), CEAR(TB(11)), CNOD(TB(12), "cp", 2),
          ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(10), "milo"), ("hop", TB(14), "milo"),
          ("to", TB(0), "#{p}mango", {"y": "-=12", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Mango bobs to the tune"), TAIL(TB(4), 7),
          ("word", TB(0), "PADDLE, PADDLE!", {"x": 1300, "y": 200, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "EYES, EARS, NOSE!", .5, .2, .44, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the eyes, ears and nose glide past the branch again: the callback to the morning
    S("river_eve", WIDE, "When the sun sinks low, Mango sits on her branch again. And down on the river, two eyes, two ears and a nose glide by.", trans="iris", beat="ending", tag="the swimmer glides by at sunset",
      cam2=(1000, 560, 1760), actors=EVE, props=[SWIM("river_eve", 820), WF("river_eve"), RG(920, 892)],
      fx=[("face", 0.02, "mango", "happy"), LOOK(0.02, 12), *GLIDE(0.1, 400, 9.5), NORING(), *RINGS("w:river,"), ("flap", "w:branch", "milo", 4), TAIL("w:again.", 5), CEAR("w:ears"), ("hop", "w:by.", "milo")],
      words=[("w:by.", "EYES, EARS, NOSE!", .62, .24, .5, "sun")]),
    S("river_eve", MC("river_eve", 800, stage=EVE), "This morning, I didn't know who was swimming in my river. Now I know. Goodnight, capybara!", who="mango", beat="ending", tag="Mango: now I know",
      actors=EVE, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), LOOK(0.02, 14), ("blinkslow", "w:know", "mango", 1), ("face", "w:Now", "mango", "wow"), ("arm", "w:Goodnight,", "mango", "r", -120), ("arm", "w:capybara!", "mango", "r", 0)],
      words=[("w:Now", "NOW I KNOW!", .74, .3, .56, "sun")]),
    S("river_eve", MB("river_eve", 760, stage=EVE), "And you got your mango back, because you stayed safe, and asked a friend for help.", beat="ending", tag="Milo: you asked a friend for help",
      actors=EVE, hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:back,", "milo"), ("flap", "w:safe,", "milo", 4), ("hop", "w:help.", "milo")],
      words=[("w:asked", "ASK A FRIEND!", .26, .3, .5, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our splashy day by the river?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:river?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("grassbank", (1160, 620, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=GBK, hide=["mango", "milo"],
                  props=[CAPY(1200, left=True), GRASS(1600)], fx=[CBLINK(0.6), CEAR(1.6), CNOD(2.6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("grassbank", (1220, 720, 1000), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=GBK, hide=["mango", "milo"],
                  cam2=(1230, 720, 920), props=[CAPY(1200, left=True), GRASS(1600)],
                  fx=[CNOD(0.2), CBLINK(0.9), CEAR(1.6)],
                  words=[(f"w:{line.split()[0]}", word, .26, .3, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("river_eve", WIDE, "What a splashy, happy day. Thank you, Mango, for asking so nicely!", beat="ending", tag="goodbye friends",
      cam2=(1000, 560, 1760), actors=EVE, props=[SWIM("river_eve", 1000), WF("river_eve")],
      fx=[("face", 0.02, "mango", "happy"), *GLIDE(0.1, 400, 6.0), ("hop", "w:Thank", "milo"), TAIL("w:nicely!", 5)],
      words=[("w:Thank", "THANK YOU, MANGO!", .62, .2, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: a capybara's eyes, ears and nose peeking out of green water; 1 word, none of the title's words
THUMBS = {
    "za_ep66": {"place": "grassbank", "cam": (960, 540, 1920), "actors": [],
                "props": [(A.peek_thumb, 960, 520, 1.0)],
                "words": [("PEEK!", 330, 190, 180, "sun", -5)]},
}
