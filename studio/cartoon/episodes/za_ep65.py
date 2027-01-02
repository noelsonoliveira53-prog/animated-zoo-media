"""za_ep65 - Milo's Zoo Adventures: "Who Has Two Long Horns in the Desert?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo the bluebird and an Arabian oryx (a new drawing, no voice: she walks, lies in her hollow, scrapes
the sand, sniffs, nibbles). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer
signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO",
"GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).

The story: two long, straight "sticks" walk along the top of the big dune (the hook, on frame one), and Sandy wants to meet whoever is
under them (goal). SO she starts up the dune, BUT the soft sand slides under her feet: obstacle 1 (too slippery), and the sticks tip
away over the far side. SO they walk around the dune, and far off something white is walking, BUT the morning sun on the pale sand is
so bright that the white shape melts into it: obstacle 2 (too bright to see). They walk on, BUT the sun climbs and Sandy is too hot to
take another step: obstacle 3 (too hot). Low moment (a little sad, never crying; Milo lands close). Sandy's own idea: when she is hot
she wants shade, so the two-horn friend must want shade too. Milo spots one tree; in its shade, in a hollow in the sand, lies an oryx.
Facts as they happen: the two long straight horns (mamas and papas both), the hollow scraped with the front hooves down to cooler sand,
the white coat that sends the sunshine away. They rest together; in the cool evening the oryx lifts her nose (an oryx can smell rain far
away) and leads them to fresh green plants; she nibbles them (water from juicy plants). Sandy SAYS the rhyme, the tune on instruments.
At sunset the two horns walk along a dune top again: the callback to the morning, and now Sandy knows whose they are. Quiz, goodbye,
like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased (Sandy slides a few steps down soft sand and laughs).

FACTS, read at the source on Dec 18 2026, about 4:50 PM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all five pages loaded, two of them as the reader's stored copies):
 [SDZ]  San Diego Zoo Wildlife Explorers, Arabian oryx (sdzwildlifeexplorers.org/animals/arabian-oryx; live): "Both male and female Arabian
        oryx have long, straight or slightly curved horns on their heads."; "When it is hot, their white color reflects the desert heat and
        sunlight."; "oryx dig shallow ditches in the ground with their front hooves, so they can lie in cooler sand."; "They can go a long
        time without drinking water."; "The Arabian oryx can smell rain in the distance."; "the head female will lead her herd to find the
        fresh grasses that the rain will help to sprout."; "Arabian oryx are most active during early mornings and late in the evenings."
 [ADW]  Animal Diversity Web, Oryx leucoryx (animaldiversity.org/accounts/Oryx_leucoryx; stored copy of Dec 18 2026): "Both sexes have
        horns ranging from 600-1,500 mm in length."; "They are fairly straight and are directed backwards from the eyes."; "they dig
        shallow depressions in the soft ground under shrubs and trees for resting."; "they can obtain moisture from sources such as melons
        and succulent bulbs which is sufficient for lengthy periods of time."; "They are able to detect rainfall from a great distance and
        move in the direction of fresh plant growth."
 [AAZ]  Al Ain Zoo, Arabian oryx (alainzoo.com/en/discover/animals/arabian-oryx; live): "known for its long, straight horns and elegant
        white coat."; "it can survive without water for extended periods, obtaining moisture from vegetation."; "Native to desert and
        steppe areas of the Arabian Peninsula"
 [FR]   Fossil Rim Wildlife Center, Arabian oryx (fossilrim.org/animals/arabian-oryx; live): "long (2.5 - 3 feet) straight horns for both
        sexes"; "Their coat helps reflect the sun's intense heat in the summer and catch its warmth in the winter."; "a bright white coat";
        "striking black markings on its face and legs."; "can go for a long time without drinking water, and can instead stay hydrated by
        eating grasses, herbs, roots, bulbs and even melons."
 [WP]   Wikipedia, Arabian oryx (en.wikipedia.org/wiki/Arabian_oryx; stored copy of Dec 7 2026; used for the drawing and as a second
        voice only): "Both sexes have long, straight or slightly curved, ringed horns"; "the undersides and legs are brown, and black
        stripes occur where the head meets the neck, on the forehead, on the nose"; "it digs shallow depressions in the soft ground under
        shrubs or trees for resting."; "The Arabian oryx rests during the heat of the day."
 Said as facts: an oryx has two long, straight horns, mamas and papas both [SDZ, ADW, FR, AAZ]; with her front hooves she scrapes a
 shallow bed in the sand and lies on the cooler sand, in the shade of a tree, in the hot part of the day [SDZ, ADW, WP]; her white coat
 sends the hot sunshine bouncing away [SDZ, FR]; an oryx can smell rain from far away, and where rain has fallen fresh green plants come
 up [SDZ, ADW]; an oryx can go a long time without a drink and gets water from the juicy plants she eats, melons too [FR, AAZ, ADW, SDZ].
 NOT said as facts (the story's): that this oryx is a "she", that the white coat is why Sandy lost sight of her (Sandy's own remark),
 that the rain plants are close by, herd sizes and the wide hooves (read, left out: one source only), anything about camels.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] (read only)
import art_za_ep23                # sandflat, greenway
import art_za_ep27                # hotdunes, cactusspot, bigdune, dusk
import art_za_ep65 as A           # the oryx, the horn tops, the tree, the hollow, the plants, the rain cloud
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

DES = {"bigdune", "sandflat", "hotdunes", "cactusspot", "greenway", "dusk"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Sandy's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep56's helper)."""
    if place not in DES or "sandy" in (kw.get("hide") or ()): return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] == "sandy"]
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


EP = {"id": "za_ep65", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Has Two Long Horns in the Desert?", "thumb_text": "STICKS?",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has two long horns in the desert? Two long, straight sticks walk along the top of the big dune, and Sandy the baby "
                      "camel wants to meet whoever is under them. But the dune is too slippery, the morning sand is too bright to see across, "
                      "and by midday it is much too hot! Then Sandy thinks about where a hot friend would go. A gentle desert story for ages "
                      "2-6 about thinking it through, with a little tune and a quiz at the end.\n"
                      "Kids see that an oryx has two long, straight horns, mamas and papas both, that it scrapes a shallow bed in the sand "
                      "with its front hooves and rests on the cooler sand in the shade, that its white coat sends the hot sunshine away, "
                      "that it can smell rain from far away, and that it gets water from the juicy plants it eats.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Explorers (Arabian oryx); Animal Diversity Web, University of "
                      "Michigan (Oryx leucoryx); Al Ain Zoo (Arabian oryx); Fossil Rim Wildlife Center (Arabian oryx)."),
      "tags": ["oryx", "oryx for kids", "arabian oryx", "desert animals for kids", "animals with horns", "antelope for kids", "desert cartoon",
               "baby camel", "camel cartoon", "how animals stay cool", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
SL = lambda x, y=GND, s=.54: ("sandy", "calf", x, y, s, True)             # Sandy facing left
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
ML = lambda x, y=GND, s=.5: ("milo", "milo", x, y, s)                    # Milo standing on the sand
STAGES = {
    "bigdune": [SL(1250), MI(1540, 500)],
    "sandflat": [SA(300), MI(640, 480)],
    "hotdunes": [SA(700), MI(1180, 440)],
    "cactusspot": [SA(560), MI(620, 330)],
    "greenway": [SA(330), MI(620, 380)],
    "dusk": [SA(300), MI(660, 470)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
SCL = lambda place, w=860, dx=60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy facing left: her face on the left, words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)

# ---------------------------------------------------------------- the oryx and her things
OS = .62                                    # the oryx's size: a grown oryx beside a baby camel
CRX, CRY = 330, 366                         # the middle of the big dune's crest (art_za_ep27.bg_bigdune)
HT = lambda x=470, s=.9: prop("ht", A.horntops, x, CRY, s)                     # the horn tops on the crest, walking left
SUN = lambda: prop("sn", art_za_ep27.hotsun, 1500, 250, .7)
TX = 1300                                   # the tree's foot
TREE = lambda: prop("tr", A.tree, TX, GND + 5, 1.0)
HOL = lambda: prop("hw", A.hollow, TX + 30, GND + 27, .8)
LIP = lambda: prop("lp", A.lip, TX + 30, GND + 27, .8)
LIE = lambda: prop("ox", A.oryx_lie_l, TX + 30, GND + 27, OS)                  # the oryx lying in her hollow, facing left (towards Sandy)
STAND = lambda x=TX + 40, y=GND + 15: prop("ox", A.oryx_l, x, y, OS)           # standing by the tree, facing left
ORX = lambda x, y=GND, s=OS: prop("ox", A.oryx, x, y, s)                       # standing, facing right
SHADE_SET = lambda: [TREE(), HOL(), LIE(), LIP()]
STAND_SET = lambda: [TREE(), HOL(), LIP(), STAND()]
LHEAD = (TX + 30 - 177, GND + 27 - 180)     # the lying oryx's head (1153, 782)
SHEAD = (TX + 40 - 177, GND + 15 - 314)     # the standing oryx's head (1163, 636)
LIECAM = (1200, 700, 760)                   # the lying oryx, close: horns, head and body
STCAM = (1210, 640, 1000)                   # the standing oryx by the tree
PLX = 1200                                  # the juicy plants
PLANTS = lambda x=PLX: prop("pl", A.plants, x, GND + 22, 1.0)
CLOUD = lambda x=1700, y=470, s=.5: prop("rc", A.raincloud, x, y, s)

def HBOB(at, d, who="ht"):                  # the horns bob as their owner walks
    return ("to", at, "#{p}%s-in" % who, {"y": 10, "duration": .3, "yoyo": True, "repeat": max(1, int(d / .3)) | 1, "ease": "sine.inOut"}, "the two sticks bob along")
def HGO(at, dx, d, who="ht"): return ("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "the two sticks walk along the top")
def HSINK(at, d=1.8, who="ht"): return ("to", at, "#{p}%s-in" % who, {"y": 430, "duration": d, "ease": "power1.in"}, "the sticks tip down behind the dune")
def OBLINK(at, n=2): return ("to", at, "#{p}ox-eye-lid", {"opacity": 1, "duration": .08, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3}, "the oryx blinks")
def OHEAD(at, a, d=.5, lie=False, what="the oryx turns her head"):
    return ("to", at, "#{p}ox-head", {"rotation": a, "svgOrigin": "150 %d" % (-134 if lie else -350), "duration": d, "ease": "power2.inOut"}, what)
def ONOD(at, lie=False, n=1):
    return ("to", at, "#{p}ox-head", {"rotation": 8, "svgOrigin": "150 %d" % (-134 if lie else -350), "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the oryx nods")
def OEAR(at, lie=False): return ("to", at, "#{p}ox-ear", {"rotation": -16, "svgOrigin": "216 %d" % (-332 if lie else -548), "duration": .12, "yoyo": True, "repeat": 3}, "her ear flicks")
def OCHEW(at, d): return ("to", at, "#{p}ox-jaw", {"y": 9, "duration": .18, "yoyo": True, "repeat": max(1, int(d / .18)) | 1, "ease": "sine.inOut"}, "the oryx chews")
def OWALK(at, dx, d, what="the oryx walks"):
    n = max(1, int(d / .3)) | 1
    out = [("to", at, "#{p}ox_w", {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what)]
    for leg, ph, ox in (("fl", 1, 150), ("bl", -1, -112), ("fl2", -1, 112), ("bl2", 1, -150)):
        out.append(("fromto", at, "#{p}ox-%s" % leg, {"rotation": -12 * ph, "svgOrigin": "%d -262" % ox}, {"rotation": 12 * ph, "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""))
    return out
def PAW(at, n=3):                           # the front hoof scrapes the sand, and a puff comes up each time
    return [("to", at, "#{p}ox-fl", {"rotation": 26, "svgOrigin": "150 -262", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .08, "ease": "sine.inOut"}, "she scrapes the sand with a front hoof"),
            ("fromto", at, "#{p}pf-in", {"opacity": 0, "y": 0, "scale": .5, "transformOrigin": "50% 100%"}, {"opacity": .95, "y": -26, "scale": 1.1, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "power1.out"}, "")]
LIE2 = lambda: prop("o2", A.oryx_lie_l, TX + 30, GND + 27, OS)                # the lying oryx beside the standing one, for a shot where she gets up or lies down
SWAP_HIDE = [("fromto", 0.02, "#{p}o2_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")]          # start standing: the lying one is hidden
def LIE_DOWN(at): return [("to", at, "#{p}ox-in", {"y": 60, "duration": .35, "ease": "power1.in"}, "the oryx lies down in her hollow"), ("to", at, "#{p}ox_w", {"opacity": 0, "duration": .12, "delay": .3}, ""),
                          ("to", at, "#{p}o2_w", {"opacity": 1, "duration": .12, "delay": .3}, ""), ("fromto", at, "#{p}o2-in", {"y": -40}, {"y": 0, "duration": .4, "delay": .3, "ease": "power2.out"}, "")]
def STAND_UP(at): return [("fromto", 0.02, "#{p}ox_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("to", at, "#{p}o2-in", {"y": -40, "duration": .3, "ease": "power1.in"}, "the oryx stands up"),
                          ("to", at, "#{p}o2_w", {"opacity": 0, "duration": .12, "delay": .25}, ""), ("to", at, "#{p}ox_w", {"opacity": 1, "duration": .12, "delay": .25}, ""),
                          ("fromto", at, "#{p}ox-in", {"y": 60}, {"y": 0, "duration": .45, "delay": .25, "ease": "back.out(1.6)"}, "")]
PUFF = lambda x=TX + 40 - 100, y=GND + 22: prop("pf", A.puff, x, y, .8)
NOPUFF = ("fromto", 0.02, "#{p}pf-in", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: C E G | D B G | F A C | E G C), the pattern of za_ep56 / za_ep60 / za_ep61, checked again here by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 C5:1 E5:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # two long horns, so straight and tall, a bright white coat to beat them all (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # a cool sand bed when the sun is high, then follow the rain across the sky (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Two long horns, so straight and tall, and a bright white coat, the finest of all! A cool sand bed when the sun is high, then follow the rain, as the clouds roll by!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "How many long horns does an oryx have? Two, or ten?", "right": "TWO", "wrong": ["TEN"],
     "rev": ("Two long, straight horns! One, two.", "TWO HORNS!")},
    {"q": "What colour is the oryx's coat? White, or purple?", "right": "WHITE", "wrong": ["PURPLE"],
     "rev": ("Bright white, to send the sunshine away!", "WHITE!")},
    {"q": "Where did the oryx rest when it was hot? In the shade, or on top of the dune?", "right": "SHADE", "wrong": ["DUNE"],
     "rev": ("In the shade, in her cool sandy bed!", "SHADE!")},
    {"q": "What can an oryx smell from far away? Rain, or pancakes?", "right": "RAIN", "wrong": ["PANCAKES"],
     "rev": ("Rain! And rain makes green plants grow.", "RAIN!")},
    {"q": "Where does an oryx get water? From juicy plants, or from a cup?", "right": "PLANTS", "wrong": ["CUP"],
     "rev": ("From the juicy plants she munches!", "PLANTS!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

AT = [SL(1250), MI(1540, 500)]                # at the foot of the big dune, looking up at it
CLIMB = [SL(1060), MI(1380, 540)]             # Sandy starts up the slope
ROUND = [SA(300), MI(640, 480)]               # round the dune, on the flat sand
CAMP = [SA(700), MI(1180, 440)]               # midday
NAP = [SA(700), ML(1150)]                     # Milo standing on the sand beside her
SHD = [SA(560), MI(620, 330)]                 # by the tree
GRN = [SA(330), MI(620, 380)]                 # by the green plants
EVE = [SA(300), MI(660, 470)]                 # at sunset
HILL = lambda: prop("hl", A.hill, 1450, 560, 1.0)
EVOX = lambda x=900: prop("ox", A.oryx, x, 560 + 400, OS)          # the oryx behind the sunset dune: only her horns show over its top
SCLW = (1045 - 80, 562 + 10, 860)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: two long sticks walking along the top of the dune
    S("bigdune", (CRX + 40, CRY - 60, 940), "Who has two long horns in the desert? Look, Sandy! Two long, straight sticks, walking along the top of the dune!", q=True, beat="hook", tag="hook: two sticks on the dune",
      cam2=(CRX, CRY - 70, 800), actors=AT, hide=["sandy", "milo"], props=[HT(500)],
      fx=[HBOB(0.02, 9.0), HGO(0.02, -230, 8.0)],
      words=[("w:sticks,", "TWO STICKS?", .72, .3, .66, "sun"), ("w:top", "WALKING?", .72, .46, .6, "pill")]),
    S("bigdune", SCL("bigdune", stage=AT), "Sticks can't walk, Milo! Somebody is under them, and I want to meet whoever it is.", who="sandy", beat="hook", tag="Sandy: I want to meet them",
      actors=AT, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.3, -16), ("face", "w:Somebody", "sandy", "happy"), ("nod", "w:meet", "sandy")],
      words=[("w:walk,", "STICKS CAN'T WALK!", .7, .3, .5, "sun"), ("w:meet", "WHO IS IT?", .72, .46, .62, "pill")]),
    S("bigdune", MB("bigdune", 820, stage=AT), "I'm Milo the bluebird, and Sandy the baby camel is my friend. Up the dune we go, before those sticks walk off!", beat="hook", tag="hook: Milo",
      cam2=(MB("bigdune", 820, stage=AT)[0], MB("bigdune", 820, stage=AT)[1], 720), actors=AT, hide=["sandy"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("flap", "w:Up", "milo", 4), ("hop", "w:off!", "milo")],
      words=[("w:Milo", "MILO!", .22, .3, .8, "sun"), ("w:Up", "UP WE GO!", .2, .46, .56, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: too slippery: the soft sand slides under her feet
    S("bigdune", (760, 560, 1700), "So Sandy starts up the big dune. Step, step, step. But the sand is soft, and it slides away under her feet.", trans="iris", beat="goal", tag="Sandy climbs and slides",
      cam2=(740, 550, 1600), actors=CLIMB, props=[HT(330)],
      fx=[HBOB(0.02, 3.0), ("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", -230, 3.4), ("to", 0.2, "#{p}sandy_w", {"y": "-=215", "duration": 3.4, "ease": "none"}, "Sandy climbs the dune"),
          ("fly", 0.4, "milo", 1400, 500, 3.0), ("face", "w:slides", "sandy", "wow"),
          ("to", "w:slides", "#{p}sandy_w", {"x": "+=230", "y": "+=215", "duration": 1.3, "ease": "power1.in"}, "the sand slides and Sandy slides back down"),
          ("to", "w:slides", "#{p}sandy", {"rotation": 5, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:Step,:1", "STEP, STEP, STEP", .24, .62, .5, "sun"), ("w:slides", "SLIDE!", .24, .74, .62, "pill")]),
    S("bigdune", SCL("bigdune", stage=CLIMB), "Whee! Up three steps, and down I slide again. This dune is much too slippery for me!", who="sandy", beat="obstacle1", tag="Sandy: too slippery",
      actors=CLIMB, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:Whee!", "sandy"), LOOK("w:Up", -14), LOOK("w:down", 12), ("face", "w:much", "sandy", "sad"), LOOK("w:slippery", 0)],
      words=[("w:slippery", "TOO SLIPPERY!", .72, .3, .56, "pill")]),
    S("bigdune", (CRX + 20, CRY - 40, 900), "And up on top, the two long sticks tip down, and down, and they are gone, over the far side.", beat="obstacle1", tag="the sticks go over the far side",
      cam2=(CRX, CRY - 20, 800), actors=CLIMB, hide=["sandy", "milo"], props=[HT(300)],
      fx=[HBOB(0.02, 1.2), HGO(0.02, -40, 2.0), HSINK("w:tip", 3.2)],
      words=[("w:gone,", "GONE!", .72, .34, .8, "pill")]),
    S("bigdune", MB("bigdune", 780, stage=[SL(1060), MI(1400, 500)]), "They went down the other side, Sandy! Come on. We can walk around the bottom instead.", beat="obstacle1", tag="Milo: around the bottom",
      actors=[SL(1060), MI(1400, 500)], hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Sandy!", "milo"), ("face", "w:Come", "milo", "happy"), ("flap", "w:walk", "milo", 4), ("fly", "w:bottom", "milo", 1560, 440, 1.2)],
      words=[("w:around", "GO AROUND!", .3, .3, .62, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: too bright: something white melts into the shining sand
    S("sandflat", WIDE, "So around the dune they go. And far away, across the flat sand, something white is walking.", trans="iris", beat="obstacle2", tag="something white far away",
      cam2=(1040, 560, 1760), actors=[SA(60), MI(420, 460)], props=[prop("ox", A.oryx, 1380, 720, .2), prop("gl", A.glare, 1450, 660, 1.0)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 300, 4.0), ("fly", 0.3, "milo", 700, 440, 3.6), *OWALK(0.02, 160, 9.0, "something white walks far away"), LOOK("w:something", -6), ("face", "w:white", "sandy", "wow")],
      words=[("w:white", "SOMETHING WHITE!", .62, .3, .52, "sun")]),
    S("sandflat", (1460, 650, 900), "But the morning sun is strong. The pale sand shines, and shines, and the white shape melts right into it.", beat="obstacle2", tag="the white shape melts into the shine",
      cam2=(1480, 650, 820), actors=ROUND, hide=["sandy", "milo"], props=[prop("ox", A.oryx, 1420, 720, .2), prop("gl", A.glare, 1500, 660, 1.0)],
      fx=[*OWALK(0.02, 120, 9.0, "the white shape walks on"), ("to", "w:shines,:1", "#{p}gl-in", {"opacity": .6, "duration": 1.2}, "the sand shines"), ("to", "w:shines,:2", "#{p}gl-in", {"opacity": 1, "duration": 1.0}, "the sand shines brighter"),
          ("to", "w:melts", "#{p}ox_w", {"opacity": 0, "duration": 1.4}, "the white shape melts into the shine")],
      words=[("w:melts", "TOO BRIGHT!", .5, .3, .66, "pill")]),
    S("sandflat", SC("sandflat", stage=ROUND), "Oh! I can't see it any more. Was it there, or wasn't it? My eyes are full of shine.", who="sandy", beat="obstacle2", tag="Sandy: full of shine",
      actors=ROUND, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, -6), ("blinkslow", "w:can't", "sandy", 2), ("face", "w:Was", "sandy", "sad"), LOOK("w:Was", 6), ("blinkslow", "w:eyes", "sandy", 2)],
      words=[("w:shine.", "ALL SHINY!", .26, .3, .62, "sun")]),
    S("sandflat", MB("sandflat", 800, stage=[SA(300), MI(700, 440)]), "I'll look from up high! White sand, white sky, white everywhere. I can't tell which white is our friend.", beat="obstacle2", tag="Milo: white everywhere",
      cam2=(700, 170, 900), actors=[SA(300), MI(700, 440)], hide=["sandy"],
      fx=[("face", 0.02, "milo", "happy"), ("fly", "w:up", "milo", 700, 260, 1.4), ("flap", "w:White", "milo", 4), ("lookat", "w:sky,", "milo", 0), ("face", "w:can't", "milo", "sad"), ("flap", "w:friend.", "milo", 2)],
      words=[("w:White", "WHITE...", .2, .3, .5, "pill"), ("w:white:1", "WHITE...", .8, .3, .5, "pill"), ("w:everywhere.", "WHITE!", .2, .46, .6, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: too hot: the sun climbs to the top of the sky
    S("hotdunes", WIDE, "They walk on, and the sun climbs to the very top of the sky. Now the sand is hot, the air is hot, and Sandy's steps get slower, and slower.", trans="iris", beat="obstacle3", tag="the sun climbs: too hot",
      cam2=(900, 560, 1700), actors=[SA(200), MI(700, 460)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 330, 4.0), ("fly", 0.3, "milo", 1000, 470, 3.8), ("face", "w:hot,:1", "sandy", "sad"), ("walk", "w:Sandy's", "sandy", 170, 4.4), LOOK("w:slower,", 14), ("fly", "w:slower,", "milo", 1180, 440, 2.0)],
      words=[("w:hot,:1", "HOT SAND", .87, .22, .46, "sun"), ("w:hot,:2", "HOT AIR", .87, .34, .46, "sun"), ("w:slower.", "SO SLOW...", .87, .48, .44, "pill")]),
    S("hotdunes", SC("hotdunes", stage=CAMP), "Phew. I'm too hot to take one more step, Milo.", who="sandy", beat="obstacle3", tag="Sandy: too hot",
      trans="cut", actors=CAMP, hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 12), ("blinkslow", "w:hot", "sandy", 1), LOOK("w:Milo.", 4)],
      words=[("w:hot", "TOO HOT!", .26, .3, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("hotdunes", SC("hotdunes", 900, stage=CAMP), "The dune was too slippery. The sand was too bright. And now the day is too hot. Maybe I'll never meet the one with two long horns.", who="sandy", beat="low", tag="Sandy: maybe never",
      actors=CAMP, hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 10), LOOK("w:bright.", 4), LOOK("w:hot.", 12), LOOK("w:Maybe", 18), ("blinkslow", "w:never", "sandy", 1)],
      words=[("w:slippery.", "TOO SLIPPERY", .26, .26, .46, "pill"), ("w:bright.", "TOO BRIGHT", .26, .36, .46, "pill"), ("w:hot.", "TOO HOT", .26, .46, .46, "pill")]),
    S("hotdunes", (900, 640, 1300), "Milo flutters down, and lands right beside her. I'm here, Sandy. First we get you cool. Then we think.", beat="low", tag="Milo comes close",
      cam2=(920, 650, 1200), actors=CAMP,
      fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 16), ("fly", 0.2, "milo", 1150, GND, 2.4), ("face", "w:here,", "milo", "happy"), ("hop", "w:Sandy.", "milo"), LOOK("w:First", 4), ("hop", "w:cool.", "milo"), LOOK("w:think.", 0), ("face", "w:think.", "sandy", "happy")],
      words=[("w:cool.", "COOL FIRST", .72, .26, .58, "sun"), ("w:think.", "THEN THINK", .72, .38, .58, "pill")]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: a hot friend wants shade too
    S("hotdunes", SC("hotdunes", stage=NAP), "Cool. When I'm this hot, all I want is a patch of shade. Milo! If I am hot, the two-horn friend is hot too!", who="sandy", beat="solution", tag="Sandy's idea: it wants shade too",
      actors=NAP, hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 8), ("nod", "w:shade.", "sandy"), ("face", "w:Milo!", "sandy", "wow"), LOOK("w:Milo!", -6), ("face", "w:two-horn", "sandy", "happy"), ("nod", "w:too!", "sandy")],
      words=[("w:shade.", "SHADE!", .26, .3, .8, "pill"), ("w:too!", "HOT TOO!", .26, .48, .62, "sun")]),
    S("hotdunes", (1150, 800, 900), "Then it wants shade as well! And out here, shade is hard to come by. I'll fly up and look for some.", beat="solution", tag="Milo: I'll look for shade",
      cam2=(1150, 640, 900), actors=NAP, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:shade", "milo"), ("face", "w:And", "milo", "happy"), ("hop", "w:hard", "milo"), ("fly", "w:fly", "milo", 1150, 640, 1.6)],
      words=[("w:shade", "SHADE!", .24, .2, .7, "sun"), ("w:look", "LOOK FOR IT!", .24, .34, .55, "pill")]),
    S("cactusspot", (1080, 480, 1700), "From high above, Milo spots one tree, all by itself, with a round, dark pool of shade under it.", trans="iris", beat="solution", tag="one tree and its shade",
      cam2=(1100, 560, 1500), actors=[SA(-400), MI(360, 300)], hide=["sandy"], props=[TREE()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", 600, 420, 3.4), ("flap", "w:tree,", "milo", 4), ("hop", "w:shade", "milo")],
      words=[("w:tree,", "ONE TREE!", .3, .62, .62, "sun"), ("w:shade", "SHADE!", .3, .74, .6, "pill")]),
    S("cactusspot", (700, 560, 1500), "So Sandy walks to the tree, one slow step at a time. And there, in the shade, poking up from the sand, are two long, straight sticks!", beat="solution", tag="two sticks in the shade",
      cam2=(1050, 620, 1300), actors=[SA(160), MI(120, 520)], hide=["milo"], props=SHADE_SET(),
      fx=[("face", 0.02, "sandy", "sad"), ("walk", 0.2, "sandy", 400, 5.0), LOOK("w:one", 6), LOOK("w:there,", -4), ("face", "w:there,", "sandy", "wow"), OEAR("w:poking", True), ONOD("w:sticks!", True)],
      words=[("w:sticks!", "THE STICKS!", .84, .3, .5, "sun")]),
    S("cactusspot", LIECAM, "The sticks turn. And under them is a gentle white face, with big dark eyes. It is an oryx!", beat="solution", tag="it is an oryx",
      cam2=(1190, 700, 680), actors=SHD, hide=["sandy", "milo"], props=SHADE_SET(),
      fx=[("fromto", 0.02, "#{p}ox-head", {"rotation": 14, "svgOrigin": "150 -134"}, {"rotation": 14, "duration": .05}, ""), OHEAD("w:turn.", 0, .9, True, "the sticks turn: the oryx lifts her head"), OBLINK("w:eyes.", 2), OEAR("w:It", True), ONOD("w:oryx!", True)],
      words=[("w:face,", "A WHITE FACE!", .26, .3, .5, "pill"), ("w:oryx!", "AN ORYX!", .26, .46, .7, "sun")]),
    S("cactusspot", SC("cactusspot", stage=SHD), "An oryx! So the sticks were your horns, all along. Hello! My name is Sandy.", who="sandy", beat="solution", tag="Sandy: your horns all along",
      actors=SHD, hide=["milo"], props=SHADE_SET(), fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, -4), ("face", "w:So", "sandy", "happy"), ("nod", "w:horns,", "sandy"), ("nod", "w:Hello!", "sandy"), OBLINK("w:Hello!", 1)],
      words=[("w:horns,", "HORNS!", .26, .3, .8, "sun"), ("w:Hello!", "HELLO!", .26, .46, .66, "pill")]),
    # ------------------------------------------------------------ the facts, as the oryx shows them
    S("cactusspot", (1190, 745, 700), "An oryx has two long, straight horns. Mama oryx has them, and papa oryx has them too.", beat="fact", tag="fact: two long straight horns",
      cam2=(1195, 740, 660), actors=SHD, hide=["sandy", "milo"], props=SHADE_SET(),
      fx=[OBLINK(0.6, 1), ONOD("w:two", True), OEAR("w:Mama", True), ONOD("w:papa", True)],
      words=[("w:two", "TWO HORNS", .2, .22, .46, "sun"), ("w:Mama", "MAMAS", .18, .34, .42, "pill"), ("w:papa", "AND PAPAS", .18, .46, .42, "pill")]),
    S("cactusspot", STCAM, "Now watch. The oryx stands up, and scrapes at the sand with her front hooves. Scrape, scrape, scrape.", beat="fact", tag="fact: she scrapes with her front hooves",
      cam2=(1200, 700, 860), actors=SHD, hide=["sandy", "milo"], props=[*STAND_SET(), PUFF()],
      fx=[NOPUFF, ("fromto", 0.02, "#{p}ox-in", {"y": 26}, {"y": 0, "duration": .5, "ease": "back.out(2)"}, "the oryx is up on her feet"), OHEAD("w:scrapes", 16, .5, False, "she looks down at the sand"), *PAW("w:scrapes", 3), *PAW("w:Scrape,:1", 4)],
      words=[("w:hooves.", "FRONT HOOVES", .2, .3, .46, "sun"), ("w:Scrape,:1", "SCRAPE, SCRAPE!", .2, .44, .44, "pill")]),
    S("cactusspot", (1210, 680, 900), "Under the hot sand on top, the sand is cooler. So she digs a shallow bed, and lies down in it, out of the sun.", beat="fact", tag="fact: a shallow bed in cooler sand",
      cam2=(1200, 720, 780), actors=SHD, hide=["sandy", "milo"], props=[TREE(), HOL(), LIE2(), LIP(), STAND(), PUFF()],
      fx=[NOPUFF, *SWAP_HIDE, OHEAD(0.1, 16, .5, False, "she looks down at the cool sand"), *PAW("w:digs", 3), *LIE_DOWN("w:lies"), OBLINK("w:cooler.", 1), ("to", "w:sun.", "#{p}o2-head", {"rotation": 8, "svgOrigin": "150 -134", "duration": .25, "yoyo": True, "repeat": 1}, "the oryx nods")],
      words=[("w:cooler.", "COOLER SAND", .17, .24, .44, "sun"), ("w:bed,", "A COOL BED", .17, .38, .46, "pill")]),
    S("cactusspot", MB("cactusspot", 760, stage=SHD), "So that is where an oryx goes when the sun is high! She rests in her cool, sandy bed, under a tree.", beat="fact", tag="Milo: she rests under a tree",
      actors=SHD, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:goes", "milo"), ("face", "w:She", "milo", "happy"), ("flap", "w:rests", "milo", 4), ("hop", "w:tree.", "milo")],
      words=[("w:rests", "REST IN THE SHADE", .22, .3, .44, "sun")]),
    S("cactusspot", (1240, 660, 900), "And look at her bright white coat. White sends the hot sunshine bouncing away, so it helps her stay cool.", beat="fact", tag="fact: the white coat sends the sunshine away",
      cam2=(1260, 680, 800), actors=SHD, hide=["sandy", "milo"], props=[*SHADE_SET(), prop("ry", A.rays, 1380, 838, .5)],
      fx=[("fromto", 0.02, "#{p}ry-in", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), OBLINK(0.8, 1), ("to", "w:sends", "#{p}ry-in", {"opacity": 1, "duration": .3}, "sunshine arrows bounce off her white coat"),
          ("to", "w:bouncing", "#{p}ry-in", {"y": -22, "duration": .3, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the sunshine bounces away"), ONOD("w:cool.", True)],
      words=[("w:white", "WHITE COAT", .26, .3, .56, "sun"), ("w:cool.", "STAYS COOL", .26, .44, .52, "pill")]),
    S("cactusspot", (860, 640, 1400), "No wonder I lost you in all that bright sand, oryx! May I share your shade? Ahh. That is so much better.", who="sandy", beat="solution", tag="Sandy shares the shade",
      cam2=(900, 650, 1300), actors=SHD, hide=["milo"], props=SHADE_SET(),
      fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, -4), ("nod", "w:oryx!", "sandy"), ONOD("w:shade?", True), ("walk", "w:shade?", "sandy", 150, 1.6), ("blinkslow", "w:Ahh.", "sandy", 1), LOOK("w:Ahh.", 6), OBLINK("w:better.", 1)],
      words=[("w:shade?", "SHARE THE SHADE", .2, .2, .46, "pill"), ("w:Ahh.", "AHH...", .2, .32, .56, "sun")]),
    # ------------------------------------------------------------ the cool evening: the oryx smells rain and leads the way
    S("cactusspot", (1000, 560, 1760), "They rest together, until the air turns soft and cool. Then the oryx stands, lifts her nose, and sniffs. Sniff, sniff.", beat="fact", tag="the oryx sniffs the air",
      cam2=(1100, 600, 1500), actors=[SA(640), MI(560, 330)], hide=["milo"], props=[TREE(), HOL(), LIE2(), LIP(), STAND()],
      fx=[("face", 0.02, "sandy", "happy"), ("blinkslow", 0.6, "sandy", 1), *STAND_UP("w:stands,"),
          OHEAD("w:lifts", -16, .6, False, "she lifts her nose"), ("to", "w:Sniff,", "#{p}ox-head", {"rotation": -22, "svgOrigin": "150 -350", "duration": .2, "yoyo": True, "repeat": 3}, "sniff, sniff"), LOOK("w:sniffs.", -8)],
      words=[("w:Sniff,", "SNIFF, SNIFF!", .12, .2, .46, "pill")]),
    S("cactusspot", (900, 560, 1700), "An oryx can smell rain from far, far away. And where the rain has fallen, fresh green plants pop up.", beat="fact", tag="fact: an oryx can smell rain far away",
      cam2=(820, 560, 1560), actors=[SA(640), MI(560, 330)], hide=["sandy", "milo"], props=[CLOUD(420, 480, .6), *STAND_SET()],
      fx=[("fromto", 0.02, "#{p}ox-head", {"rotation": -16, "svgOrigin": "150 -350"}, {"rotation": -16, "duration": .05}, ""), ("to", 0.3, "#{p}rc-rain", {"y": 26, "duration": .4, "yoyo": True, "repeat": 21, "ease": "none"}, "rain falls far away"),
          ("to", "w:far,:1", "#{p}ox-head", {"rotation": -22, "svgOrigin": "150 -350", "duration": .2, "yoyo": True, "repeat": 3}, "she sniffs again"), OEAR("w:fresh"), OBLINK("w:plants", 1)],
      words=[("w:rain", "SMELLS RAIN!", .5, .36, .5, "sun"), ("w:far,:1", "FAR AWAY", .25, .2, .46, "pill")]),
    S("cactusspot", SC("cactusspot", stage=[SA(640), MI(560, 330)]), "Rain? I can't smell a thing! But I'll follow your nose, oryx. Lead the way!", who="sandy", beat="solution", tag="Sandy: lead the way",
      actors=[SA(640), MI(560, 330)], hide=["milo"], props=STAND_SET(), fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, -8), ("to", "w:smell", "#{p}sandy-neck", {"rotation": -14, "svgOrigin": "190 -330", "duration": .2, "yoyo": True, "repeat": 3}, "Sandy sniffs too"), ("face", "w:But", "sandy", "happy"), ("nod", "w:Lead", "sandy")],
      words=[("w:Rain?", "RAIN?", .26, .3, .8, "sun"), ("w:Lead", "LEAD THE WAY!", .26, .46, .52, "pill")]),
    S("greenway", WIDE, "So off they go, the oryx in front, Sandy and Milo behind, all the way to a patch of fresh green plants.", trans="iris", beat="solution", tag="off to the green plants",
      cam2=(1000, 560, 1760), actors=[SA(-60), MI(240, 380)], props=[PLANTS(), ORX(420)],
      fx=[("face", 0.02, "sandy", "happy"), *OWALK(0.1, 470, 5.6, "the oryx leads the way"), ("walk", 0.3, "sandy", 390, 5.6), ("fly", 0.4, "milo", 620, 380, 5.2), OEAR("w:front,"), ("flap", "w:Sandy", "milo", 4), LOOK("w:behind,", -6), OBLINK("w:all", 1), OEAR("w:fresh"), ("hop", "w:plants.", "milo")],
      words=[("w:green", "GREEN PLANTS!", .5, .24, .58, "sun")]),
    S("greenway", (1130, 700, 1000), "The oryx nibbles the juicy leaves, and crunches a little round melon. Munch, munch, munch.", beat="fact", tag="the oryx nibbles juicy plants",
      cam2=(1150, 720, 900), actors=GRN, hide=["sandy", "milo"], props=[PLANTS(), ORX(890)],
      fx=[OHEAD(0.1, 52, .7, False, "the oryx bends down to the plants"), OCHEW("w:nibbles", 2.4), ("to", "w:crunches", "#{p}pl", {"rotation": 3, "svgOrigin": "0 0", "duration": .15, "yoyo": True, "repeat": 5}, "the leaves shake"), OCHEW("w:crunches", 2.0), OCHEW("w:Munch,:1", 2.6), OBLINK("w:Munch,:2", 1)],
      words=[("w:juicy", "JUICY LEAVES", .76, .26, .46, "sun"), ("w:Munch,:1", "MUNCH, MUNCH!", .76, .4, .44, "pill")]),
    S("greenway", (1060, 660, 1100), "An oryx can go a long, long time without a drink of water. She gets her water from the juicy plants she eats.", beat="fact", tag="fact: water from juicy plants",
      cam2=(1100, 690, 960), actors=GRN, hide=["sandy", "milo"], props=[PLANTS(), ORX(890), prop("dr", art.water_drop, 1330, 700, .34)],
      fx=[("fromto", 0.02, "#{p}dr_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("fromto", 0.02, "#{p}ox-head", {"rotation": 52, "svgOrigin": "150 -350"}, {"rotation": 52, "duration": .05}, ""),
          OHEAD("w:long,:1", 0, .7, False, "the oryx lifts her head"), OCHEW("w:long,:1", 2.4), OBLINK("w:drink", 1), ("to", "w:water:2", "#{p}dr_w", {"opacity": 1, "duration": .3}, "a water drop over the juicy plants"),
          ("to", "w:water:2", "#{p}dr_w", {"y": "+=40", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the drop bobs over the plants"), OHEAD("w:plants", 40, .6, False, "she nibbles again"), OCHEW("w:eats.", 1.4)],
      words=[("w:without", "NO DRINK NEEDED", .84, .26, .36, "pill"), ("w:plants", "WATER FROM PLANTS", .84, .38, .34, "sun")]),
    S("greenway", MB("greenway", 760, stage=GRN), "Water you can munch! What a clever trick, for somebody who lives in the dry, dry desert.", beat="fact", tag="Milo: water you can munch",
      actors=GRN, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:munch!", "milo"), ("face", "w:What", "milo", "happy"), ("flap", "w:clever", "milo", 4), ("hop", "w:desert.", "milo")],
      words=[("w:munch!", "MUNCHY WATER!", .2, .3, .46, "sun")]),
    S("greenway", (700, 640, 1500), "Crunch! Mmm, juicy! Thank you for showing me your shade, and your supper, oryx.", who="sandy", beat="solution", tag="Sandy tries a leaf",
      cam2=(720, 650, 1400), actors=[SA(330), MI(620, 380)], hide=["milo"], props=[prop("p2", A.plants, 640, GND + 22, .7), PLANTS(), ORX(890)],
      fx=[("fromto", 0.02, "#{p}sandy-neck", {"rotation": 50, "svgOrigin": "190 -330"}, {"rotation": 50, "duration": .05}, ""), ("chew", 0.1, "sandy", 1.2), ("lookat", "w:Mmm,", "sandy", 0), ("face", "w:Mmm,", "sandy", "happy"), ("chew", "w:juicy!", "sandy", 1.0),
          ("nod", "w:Thank", "sandy"), OHEAD("w:shade,", 30, .6, False, "the oryx nibbles"), OCHEW("w:shade,", 1.6), OHEAD("w:oryx.", 0, .5), ONOD("w:oryx.", False)],
      words=[("w:Crunch!", "CRUNCH!", .16, .2, .5, "sun"), ("w:Thank", "THANK YOU!", .16, .32, .42, "pill")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("greenway", (760, 620, 1500), RHYME, who="sandy", beat="solution", tag="the oryx rhyme",
      cam2=(800, 620, 1400), actors=GRN, hide=["milo"], props=[PLANTS(), ORX(890)],
      fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:tall,", "sandy"), ONOD("w:tall,"), OBLINK("w:coat,", 1), ("nod", "w:all!", "sandy"), LOOK("w:sun", -10), OEAR("w:high,"), LOOK("w:follow", 0), OHEAD("w:rain,", -14, .5, False, "the oryx lifts her nose"), ("nod", "w:by!", "sandy")],
      words=[("w:tall,", "STRAIGHT AND TALL", .14, .2, .38, "pill"), ("w:rain,", "FOLLOW THE RAIN!", .84, .2, .38, "sun")]),
    S("greenway", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the oryx tune", cam2=(960, 560, 1760),
      actors=GRN, props=[PLANTS(1500), ORX(760)],
      fx=[("face", 0.02, "sandy", "happy"), *OWALK(TB(0), 360, 4.8, "the oryx trots to the tune"), ONOD(TB(8), False, 2), OEAR(TB(11)), ONOD(TB(12), False, 2),
          ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(10), "milo"), ("hop", TB(14), "milo"),
          ("to", TB(0), "#{p}sandy", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Sandy bobs to the tune"),
          ("word", TB(0), "TWO LONG HORNS!", {"x": 1300, "y": 200, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "FOLLOW THE RAIN!", .85, .2, .44, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the horns on a dune top again: the callback to the morning
    S("dusk", WIDE, "When the sun sinks low, the oryx walks away over a dune. And along the very top go two long, straight sticks.", trans="iris", beat="ending", tag="the horns on the dune at sunset",
      cam2=(1000, 540, 1760), actors=EVE, props=[EVOX(1200), HILL()],
      fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, -8), *OWALK(0.1, 280, 9.0, "the two horns walk along the top of the dune"), ("to", 0.1, "#{p}ox-in", {"y": 10, "duration": .3, "yoyo": True, "repeat": 29, "ease": "sine.inOut"}, ""),
          ("fly", "w:oryx", "milo", 760, 420, 1.6), LOOK("w:away", -12), ("flap", "w:And", "milo", 4), ("nod", "w:top", "sandy"), LOOK("w:two", -14), ("hop", "w:sticks.", "milo")],
      words=[("w:sticks.", "TWO STICKS!", .6, .2, .56, "sun")]),
    S("dusk", SC("dusk", stage=EVE), "This morning, I thought those were two walking sticks. Now I know they are horns, and I know whose!", who="sandy", beat="ending", tag="Sandy: now I know whose",
      actors=EVE, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, -8), ("blinkslow", "w:thought", "sandy", 1), ("nod", "w:horns,", "sandy"), ("face", "w:whose!", "sandy", "wow"), ("nod", "w:whose!", "sandy")],
      words=[("w:horns,", "HORNS!", .26, .3, .8, "sun"), ("w:whose!", "THE ORYX'S!", .26, .46, .58, "pill")]),
    S("dusk", MB("dusk", 760, stage=EVE), "And we found her, because you stopped and thought about where a hot friend would go.", beat="ending", tag="Milo: you stopped and thought",
      actors=EVE, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:found", "milo"), ("flap", "w:stopped", "milo", 4), ("hop", "w:go.", "milo")],
      words=[("w:thought", "GOOD THINKING!", .2, .3, .46, "sun")]),
    S("dusk", (900, 600, 1700), "Goodnight, oryx! I'll look for your two long horns on the dune tomorrow.", who="sandy", beat="ending", tag="Sandy: goodnight, oryx",
      cam2=(960, 590, 1600), actors=EVE, hide=["milo"], props=[EVOX(1280), HILL()],
      fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, -8), ("nod", "w:Goodnight,", "sandy"), ("to", 0.1, "#{p}ox-in", {"y": 10, "duration": .3, "yoyo": True, "repeat": 19, "ease": "sine.inOut"}, "the horns bob on the dune"), *OWALK("w:look", 120, 3.0, "the horns walk on"), ("nod", "w:tomorrow.", "sandy")],
      words=[("w:Goodnight,", "GOODNIGHT!", .5, .2, .6, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our hot day in the desert?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:desert?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("cactusspot", (1180, 600, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=SHD, hide=["sandy", "milo"],
                  props=SHADE_SET(), fx=[OBLINK(0.6, 1), OEAR(1.6, True), ONOD(2.6, True), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("cactusspot", LIECAM, line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=SHD, hide=["sandy", "milo"],
                  cam2=(1190, 700, 680), props=SHADE_SET(),
                  fx=[ONOD(0.2, True), OBLINK(0.9, 1), OEAR(1.6, True)],
                  words=[(f"w:{line.split()[0]}", word, .26, .3, .66, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("dusk", WIDE, "What a hot, bright, wonderful day. Thank you, Sandy, for your clever thinking!", beat="ending", tag="goodbye friends",
      cam2=(1000, 560, 1760), actors=EVE, props=[EVOX(1300), HILL()],
      fx=[("face", 0.02, "sandy", "happy"), ("to", 0.1, "#{p}ox-in", {"y": 10, "duration": .3, "yoyo": True, "repeat": 19, "ease": "sine.inOut"}, "the horns bob on the dune"), *OWALK(0.1, 200, 6.0, "the horns walk along the dune"), ("hop", "w:Thank", "milo"), ("nod", "w:thinking!", "sandy")],
      words=[("w:Thank", "THANK YOU, SANDY!", .62, .2, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: two long straight horns poking up behind a golden dune; 1 word, none of the title's words
THUMBS = {
    "za_ep65": {"place": "sandflat", "cam": (960, 540, 1920), "actors": [],
                "props": [(A.horn_thumb, 1240, 668, 1.0), (A.ridge, 1100, 700, 1.0)],
                "words": [("STICKS?", 500, 300, 190, "sun", -5)]},
}
