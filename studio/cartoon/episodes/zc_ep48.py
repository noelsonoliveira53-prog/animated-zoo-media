"""zc_ep48: "How Does a Camel Kneel Down?" - a cartoon fact lesson (2D, Desert week: Sandy the baby camel and Mama), told by FLOW
(docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz
of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its
three Shorts", and the 3D music-and-sync process ("beat").

The story: one hot day in the desert. Cold open on the promise: Mama camel going down onto her front knees. Milo says his name, the main
intro. Part 1 (the long walk): Sandy is tired and wants a rest, but the sand by the big dune is hot; Mama shows the tough pads on her knees and
her chest, that keep a camel safe from the hot sand when it kneels; Sandy wants to learn. Part 2 (the kneel): Mama bends her front legs first
(knees on the sand, the back end still up), then folds her back legs and rests on her chest; Sandy tries back legs first and ends up sitting
up like a puppy (a story mix-up, not a fact), laughs, tries again front legs first and kneels like Mama. Part 3 (getting up): resting with
the legs folded under, air still flows under a camel's body and helps keep it cool; time to go to the oasis; getting up is the other way
round, back legs first, then the front legs; Sandy does it, they walk to the oasis, callback: Sandy kneels by the water all by herself.
Quiz (drawn from BANK), goodbye, like-and-subscribe, intro. Sandy and Mama speak (Sandy's voice as in za_ep48-56; Mama the af_sarah mama voice
used before in the series). Nobody is hurt, lost, scared or alone; the hot sand never hurts anyone (the pads are shown before anyone kneels).

FACTS, read at the source on Dec 15 2026, about 1:50-2:05 PM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters):
 [NHM]  Natural History Museum, How do camels survive in deserts? (nhm.ac.uk): "camels have leathery, heat-resistant pads on their feet, knees,
        elbows and sternum"; "so they can lie down without getting burnt."; "when they are lying down, air can continue to circulate under
        their bodies"; (caption) "air can easily circulate under their bodies, which helps to keep them cool."
 [OAK]  Oakland Zoo, Dromedary Camel: "Their knees, and usually chest, are calloused in a way to protect them from the hot sand when bending down."
 [LOU]  Louisville Zoo, Dromedary Camel: "Have thick knee pads and a chest pad."
 [FOHN] fohn.net, Arabian camels: "They also have callous like pads on their chest, the back of their front leg joints, and the front of their
        back leg joints."; "These pads cushion the animal when it kneels down"; "To get up, a camel must first straighten its hind legs and then
        jerked up its front legs."
 [CU]   Cornell University (caps.cornell.edu), Wendy Chen: "A camel stands up with its hind legs first, then its front legs, while it sits down
        with its front legs, then its hind legs."
 [COL]  Collette, How to ride a camel: "the camel will sit down with its front legs first"; "Camels stand up with their hind legs first"
 [RG]   The Roving Gypsy, camel ride in Cairo: "they stand up by raising their hind quarters first."; "by going down onto their front legs first."
 Said as: camels have thick, tough pads of leathery skin on their knees and on their chest [NHM, OAK, LOU, FOHN]; the pads protect a camel from
 the hot sand when it kneels down [OAK, NHM, FOHN]; a camel kneels front legs first, then back legs [CU, COL, RG]; it gets up back legs first,
 then front legs [CU, COL, RG, FOHN]; when a camel lies down, air can still flow under its body, which helps keep it cool [NHM].
 Read but NOT said: elbow and foot pads (only the knees and chest are shown), "heat-resistant", "burnt" (the film says "protect"), whether a
 calf is born with the pads (no page read today says it: Sandy is drawn without them), riding and saddles (the travel pages), the stifle fold.
 Not facts, said as what happens in THIS story: Sandy's tired legs, the rest by the dune, Sandy sitting up like a puppy when she mixes up the
 order, the oasis visit.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07, art_za_ep23, art_za_ep27     # Mama camel's points, the desert places (read only)
import art_zc_ep48 as A                          # sandy_k, camel_k: camels that kneel; pose(), held(), posed()
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
    camera and never above .3 of the 9:16 height, under the two-line title band)."""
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
        pc, pc2 = kw.get("pcam"), kw.get("pcam2")
        if isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc:
            pf = w[6] if len(w) > 6 else (.5, .34); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pf = (pf[0], max(.3, pf[1]))
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep48", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88},
               "mama": {"voice": "af_sarah", "speed": .85, "gain": .95}},
      "title": "How Does a Camel Kneel Down?", "thumb_text": "SOFT LANDING!", "series": "Animal Facts with Milo",
      "description": ("How does a camel kneel down? Mama camel bends low on the hot sand... which legs go first? Spend one hot day in the desert with "
                      "Milo the bluebird and Sandy the baby camel: a gentle animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that camels have thick, tough pads of leathery skin on their knees and on their chest, which protect them from the "
                      "hot sand when they kneel down; that a camel kneels front legs first, then back legs, and gets up the other way round, back "
                      "legs first, then front legs; and that when a camel lies down, air can still flow under its body, which helps keep it cool.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNatural History Museum, London (How do camels survive in deserts?); Oakland Zoo (Dromedary "
                      "camel); Louisville Zoo (Dromedary camel); fohn.net (Arabian camels); Cornell University Career Services (Wendy Chen: Camel "
                      "rides); Collette (How to ride a camel); The Roving Gypsy (Take a camel ride in Cairo)."),
      "tags": ["how does a camel kneel down", "how do camels sit down", "camel knees", "baby camel", "camels for kids", "camel facts for kids",
               "desert animals for kids", "how do camels get up", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Sandy the baby camel", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
G = 935
SA = lambda x, y=G, s=.54, f=False: ("sandy", "sandy_k", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel_k", x, y, s, f)
MI = lambda x, y, s=.55, fly=True: ("milo", "milo", x, y, s, False, fly)
MS = lambda x, y=G, s=.62: ("milo", "milo", x, y, s)
STAGES = {
    "trail":    [MA(420, f=False), SA(1080), MI(800, 250)],
    "hotdunes": [SA(560), MA(1440), MI(1000, 420)],
    "dune_eve": [SA(560), MA(1440), MI(1000, 420)],
    "oasis":    [SA(560), MA(1500), MI(1000, 400)],
    "paper_pink": [("mama", "camel_k", 780, 1000, .92, False)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ moves
def KN(at, who, name, d=1.4, calf=None):
    return A.pose(at, who, name, d, (who == "sandy") if calf is None else calf)
def HOLD(who, name): return A.held(who, name, who == "sandy")
def PULSE(at, sel, k=1.12, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "it pulses")
def PADS(at, n=2): return [PULSE(at, "#{p}mama-fl-pad,#{p}mama-fl2-pad", 1.3, n)]
def CHEST(at, n=2): return PULSE(at, "#{p}mama-chest", 1.25, n)
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def WOB(at, who="sandy", n=3): return ("to", at, "#{p}%s" % who, {"rotation": 3, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s wobbles" % who)
HEAT = lambda x, y, s=1.0, pid="ht": prop(pid, art3.heat, x, y, s, True)
def SHIMMER(at, pid="ht"): return [("show", at, pid), ("to", at, "#{p}%s" % pid, {"y": -30, "opacity": .4, "duration": .8, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the hot air shimmers")]
AIRP = lambda x, y, s=1.0, pid="air": prop(pid, A.breeze, x, y, s, True)
def AIRFLOW(at, pid="air"): return [("show", at, pid), ("fromto", at, "#{p}%s" % pid, {"x": -120}, {"x": 120, "duration": 2.4, "repeat": 2, "ease": "none"}, "a cool breeze flows under her")]

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (1000, 560, 2050)
SH = lambda place, w=760, dx=60, dy=60: C(place, "sandy", "head", w, dx, dy)          # Sandy's face
SV = lambda place, h=1100, dy=60: V(place, "sandy", "head", h, 60, dy)
MH = lambda place, w=820, dx=-60, dy=80: C(place, "mama", "head", w, dx, dy)            # Mama's face
MV = lambda place, h=1150, dy=80: V(place, "mama", "head", h, -60, dy)
PAIR = lambda place, whos=("sandy", "mama"), **k: WV(place, list(whos), **{"pad": .14, **k})
DROP = 200                                    # how far a head comes down when the camel lies down (in the picture, about)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "When a camel kneels down, which legs bend first? The front legs, or the back legs?", "right": "FRONT", "wrong": ["BACK"],
     "rev": ("hotdunes", "The front legs! Down go Mama's knees first, and then her back legs fold.", "FRONT LEGS!", "front")},
    {"q": "And when a camel gets up, which legs go first? The back legs, or the front legs?", "right": "BACK", "wrong": ["FRONT"],
     "rev": ("dune_eve", "The back legs! Her back end goes up first, and then her front legs straighten.", "BACK LEGS!", "front")},
    {"q": "Where does Mama camel have tough pads? On her knees, or on her ears?", "right": "KNEES", "wrong": ["EARS"],
     "rev": ("paper_pink", "On her knees! Thick, tough pads, for kneeling on the hot sand.", "KNEES!", "stand")},
    {"q": "Where is Mama's other big, tough pad? On her chest, or on her tail?", "right": "CHEST", "wrong": ["TAIL"],
     "rev": ("paper_pink", "On her chest! She rests on it when she lies down.", "CHEST!", "down")},
    {"q": "What do the tough pads keep Mama safe from? The hot sand, or the rain?", "right": "HOT SAND", "wrong": ["RAIN"],
     "rev": ("hotdunes", "The hot sand! The pads protect her when she kneels down on it.", "HOT SAND!", "down")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Mama going down onto her knees
    S("hotdunes", (1360, 640, 1250), "Look! Mama camel is bending low, right down onto her knees. How does a tall camel kneel down?", q=True, tag="hook: how does a camel kneel?",
      pcam=V("hotdunes", "mama", "body", 1600, -140, 0), cam2=(1360, 680, 1150), pcam2=V("hotdunes", "mama", "body", 1380, 40, 40), hide=["sandy", "milo"],
      fx=[*KN("w:bending", "mama", "front", 2.0), ("lookat", "w:knees.", "mama", 10)],
      words=[("w:knees.", "KNEES DOWN!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "I'm Milo the bluebird! Today, Sandy and her mama will show us how camels kneel down, and how they get up again!", tag="hook: Milo and Sandy",
      pcam=PAIR("hotdunes", ("sandy", "milo")), cam2=(1000, 580, 1900), pcam2=W(PAIR("hotdunes", ("sandy", "milo")), .95),
      fx=[*HOLD("mama", "front"), ("face", 0.02, "sandy", "happy"), MFLAP("w:Milo", 5), ("hop", "w:Sandy", "sandy"), *KN("w:again!", "mama", "stand", 1.4)],
      words=[("w:kneel", "KNEEL!", .22, .3, .8, "sun", (.5, .32), .8)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the long walk, the hot sand, the tough pads
    S("trail", WIDE, "It is the middle of a hot, sunny day. Sandy and Mama have walked a long, long way across the desert, with Milo flying beside them.", part=1, trans="iris", tag="the long walk",
      pcam=W(PAIR("trail", ("mama", "sandy")), 1.0), cam2=(1060, 560, 1900), pcam2=(PAIR("trail", ("mama", "sandy"))[0] + 215, PAIR("trail", ("mama", "sandy"))[1], PAIR("trail", ("mama", "sandy"))[2]),
      fx=[("walk", 0.1, "mama", 230, 5.0), ("walk", 0.1, "sandy", 200, 5.0), ("fly", "w:Milo", "milo", 1180, 400, 2.4), MFLAP("w:beside", 5)],
      words=[("w:long,", "A LONG WAY!", .82, .25, .8, "sun", (.5, .32), .8)]),
    S("trail", SH("trail", 780), "Mama, my legs are so tired! Can we stop for a little rest?", who="sandy", part=1, tag="Sandy: can we rest?",
      pcam=SV("trail"), cam2=SH("trail", 720), pcam2=SV("trail", 1040), hide=["milo", "mama"], move={"sandy": (1280, G, .54)},
      fx=[("face", 0.02, "sandy", "sleepy"), WOB("w:tired!", n=3), ("lookat", "w:rest?", "sandy", 8)],
      words=[("w:tired!", "SO TIRED!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("trail", MH("trail", 860, 60, 80), "Of course, little one. We'll rest by the big sand dune.", who="mama", part=1, tag="Mama: we'll rest by the dune",
      pcam=V("trail", "mama", "head", 1150, 60, 80), cam2=MH("trail", 800, 60, 80), pcam2=V("trail", "mama", "head", 1090, 60, 80), hide=["milo", "sandy"], move={"mama": (650, 905, .8)},
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:course,", "mama"), ("lookat", "w:rest", "mama", -8), ("lookat", "w:dune.", "mama", 0)],
      words=[("w:rest", "REST TIME", .35, .25, .7, "pill", (.5, .32), .7)]),
    S("trail", C("trail", "milo", "body", 760, 0, 40), "Phew! Milo is tired, too. Flying all morning in the hot sun is hard work, for a little bird.", part=1, tag="Milo is tired too",
      pcam=V("trail", "milo", "body", 1100, 0, -60), cam2=C("trail", "milo", "body", 700, 0, 40), pcam2=V("trail", "milo", "body", 1040, 0, -60), hide=["sandy", "mama"],
      fx=[("face", 0.02, "milo", "sleepy"), MFLAP("w:Flying", 5), ("face", "w:work,", "milo", "happy"), ("hop", "w:bird.", "milo")],
      words=[("w:Phew!", "PHEW!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "So they walk over to the big dune. But here, the sand is very hot. Look how the air above it shimmers in the sun!", part=1, tag="the hot sand shimmers",
      pcam=W(PAIR("hotdunes"), 1.3), cam2=(1000, 600, 1880), pcam2=PAIR("hotdunes"), move={"sandy": (380, G, .54), "mama": (1640, 905, .8)},
      props=[HEAT(1000, 900, 1.2), HEAT(560, 960, .9, "ht2")],
      fx=[("walk", 0.1, "sandy", 180, 2.6), ("walk", 0.1, "mama", -200, 2.6), *SHIMMER("w:hot."), *SHIMMER("w:shimmers", "ht2"), MFLAP("w:air", 4)],
      words=[("w:hot.", "HOT SAND!", .22, .3, .9, "sun", (.5, .32), .8)]),
    S("hotdunes", C("hotdunes", "milo", "body", 760, 0, 40), "Milo looks around for a cool spot. But there is no shade here, only bright, hot sand.", part=1, tag="Milo looks for shade",
      pcam=V("hotdunes", "milo", "body", 1100, 0, -60), cam2=C("hotdunes", "milo", "body", 700, 0, 40), pcam2=V("hotdunes", "milo", "body", 1040, 0, -60), hide=["sandy", "mama"],
      props=[HEAT(1000, 760, .8)], fx=[*SHIMMER("w:shade"), ("fly", "w:looks", "milo", 1060, 400, 1.2), ("fly", "w:shade", "milo", 960, 430, 1.2), ("face", "w:hot", "milo", "wow")],
      words=[("w:shade", "NO SHADE!", .72, .72, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SH("hotdunes", 760), "Ooh, Mama! The sand is so hot. How can we lie down on it?", who="sandy", part=1, tag="Sandy: how can we lie down?",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 700), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"], props=[HEAT(760, 960, .9)],
      fx=[("face", 0.02, "sandy", "wow"), *SHIMMER(0.3), ("lookat", "w:sand", "sandy", 14), ("lookat", "w:lie", "sandy", 0)],
      words=[("w:lie", "LIE DOWN?", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", MH("hotdunes"), "Don't worry, Sandy. Camels have something special for hot sand. Look at my knees!", who="mama", part=1, tag="Mama: look at my knees",
      pcam=MV("hotdunes"), cam2=MH("hotdunes", 760), pcam2=MV("hotdunes", 1090), hide=["milo", "sandy"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:worry,", "mama"), ("lookat", "w:knees!", "mama", 16)],
      words=[("w:special", "SOMETHING SPECIAL", .3, .3, .65, "pill", (.5, .32), .65)]),
    S("paper_pink", (960, 600, 1700), "Mama has thick, tough pads on her knees, made of leathery skin. And there is one more big pad, right on her chest!", part=1, tag="fact: pads on the knees and chest",
      pcam=(860, 640, 1500), cam2=(960, 620, 1600), pcam2=(860, 640, 1440),
      fx=[*PADS("w:knees,", 2), CHEST("w:chest!", 2), ("lookat", "w:leathery", "mama", 12), ("lookat", "w:chest!", "mama", 0)],
      words=[("w:knees,", "KNEE PADS", .76, .4, .8, "sun", (.34, .3), .7), ("w:chest!", "CHEST PAD", .76, .56, .7, "pill", (.34, .39), .6)]),
    S("paper_pink", (960, 640, 1600), "These tough pads protect a camel from the hot sand, when it kneels down on it.", part=1, tag="fact: the pads protect from hot sand",
      pcam=(860, 680, 1500), cam2=(960, 660, 1500), pcam2=(860, 680, 1440),
      fx=[*KN("w:pads", "mama", "front", 1.4, False), *KN("w:kneels", "mama", "down", 1.4, False), *PADS("w:protect", 1), CHEST("w:down", 1)],
      words=[("w:protect", "SAFE ON HOT SAND", .74, .74, .7, "sun", (.5, .3), .7)]),
    S("hotdunes", SH("hotdunes", 760), "Ooh! Your knees look bumpy and tough, Mama, like little leather cushions!", who="sandy", part=1, tag="Sandy: like leather cushions",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 700), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "wow"), ("lookat", "w:knees", "sandy", 12), ("lookat", "w:cushions!", "sandy", 0), ("face", "w:cushions!", "sandy", "happy")],
      words=[("w:cushions!", "CUSHIONS!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SH("hotdunes", 760), "Tough pads! Mama, I want to kneel down just like you. Please show me how!", who="sandy", part=1, tag="Sandy: show me how",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 700), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:pads!", "sandy"), ("nod", "w:show", "sandy")],
      words=[("w:show", "SHOW ME!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", MH("hotdunes"), "Watch carefully, then. A camel kneels down in a special order.", who="mama", part=1, tag="Mama: a special order",
      pcam=MV("hotdunes"), cam2=MH("hotdunes", 760), pcam2=MV("hotdunes", 1090), hide=["milo", "sandy"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:carefully,", "mama"), ("lookat", "w:order.", "mama", 6)],
      words=[("w:order.", "1, 2!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "Milo flutters up high above them, so he can see everything. What will Mama do first?", part=1, tag="Milo watches: what first?",
      pcam=PAIR("hotdunes", ("milo", "mama")), cam2=(1040, 580, 1860), pcam2=W(PAIR("hotdunes", ("milo", "mama")), .95),
      fx=[("fly", "w:flutters", "milo", 965, 330, 1.4), MFLAP("w:everything.", 3), ("face", "w:first?", "sandy", "wow")],
      words=[("w:first?", "FIRST?", .22, .3, .9, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: front legs first, then back legs; Sandy's mix-up
    S("hotdunes", SH("hotdunes", 820), "Sandy watches very closely, with her big, curious eyes.", part=2, trans="iris", tag="Sandy watches closely",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 740), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "wow"), ("lookat", "w:closely,", "sandy", 6), ("lookat", "w:eyes.", "sandy", 0)],
      words=[("w:curious", "WATCH!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("hotdunes", (1300, 620, 1400), "First, Mama bends her front legs. Down go her front knees, softly, onto the sand!", part=2, tag="front legs first",
      pcam=V("hotdunes", "mama", "body", 1600, -140, 0), cam2=(1320, 660, 1300), pcam2=V("hotdunes", "mama", "body", 1540, -140, 0), hide=["sandy", "milo"],
      fx=[*KN("w:bends", "mama", "front", 2.2), *PADS("w:knees,", 2)],
      words=[("w:front", "FRONT LEGS", .75, .22, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "Her knees are down, but look, her back end is still up high!", part=2, tag="knees down, back end up",
      pcam=PAIR("hotdunes", ("sandy", "mama")), cam2=(1040, 600, 1860), pcam2=W(PAIR("hotdunes"), .95),
      fx=[*HOLD("mama", "front"), PULSE("w:back", "#{p}mama-hump", 1.06, 2, "50% 100%"), ("face", "w:high!", "sandy", "wow"), ("hop", "w:look,", "milo")],
      words=[("w:high!", "STILL UP HIGH!", .62, .26, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SH("hotdunes", 760), "Hee hee! Mama, you look like a big, sandy slide!", who="sandy", part=2, tag="Sandy: like a slide",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 700), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Hee", "sandy"), ("hop", "w:slide!", "sandy")],
      words=[("w:slide!", "WHEE!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("hotdunes", (1360, 660, 1350), "Next, I fold my back legs, and down I go.", who="mama", part=2, tag="Mama: next, the back legs",
      pcam=V("hotdunes", "mama", "body", 1600, -140, 0), cam2=(1360, 690, 1260), pcam2=V("hotdunes", "mama", "body", 1540, -140, 0), hide=["sandy", "milo"],
      fx=[*HOLD("mama", "front"), ("face", 0.02, "mama", "happy"), *KN("w:fold", "mama", "down", 2.0)],
      words=[("w:back", "BACK LEGS", .75, .22, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "Fold, fold, and flump! Mama rests on her big chest pad, with her legs tucked under her.", part=2, tag="Mama rests on her chest pad",
      pcam=PAIR("hotdunes"), cam2=(1040, 610, 1860), pcam2=W(PAIR("hotdunes"), .95),
      fx=[*HOLD("mama", "down"), CHEST("w:chest", 2), ("hop", "w:flump!", "milo"), ("face", "w:tucked", "sandy", "happy")],
      words=[("w:flump!", "FLUMP!", .22, .3, .9, "sun", (.5, .32), .9), ("w:chest", "CHEST PAD", .74, .5, .6, "pill", (.5, .62), .6)]),
    S("hotdunes", (1440, 760, 1100), "Milo hops over for a closer look. Mama's tough chest pad is resting right on the warm sand.", part=2, tag="Milo looks at the chest pad",
      pcam=V("hotdunes", "mama", "body", 1400, -160, 140), cam2=(1440, 770, 1020), pcam2=V("hotdunes", "mama", "body", 1340, -160, 150), hide=["sandy"], move={"milo": (1060, G, .5)},
      fx=[*HOLD("mama", "down"), ("hop", "w:hops", "milo"), CHEST("w:chest", 2), ("face", "w:look.", "milo", "wow")],
      words=[("w:chest", "CHEST PAD", .7, .25, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", MH("hotdunes", 820, -60, 80 + DROP), "Ahh. That's better. Now it's your turn, Sandy!", who="mama", part=2, tag="Mama: your turn",
      pcam=MV("hotdunes", 1150, 80 + DROP), cam2=MH("hotdunes", 760, -60, 80 + DROP), pcam2=MV("hotdunes", 1090, 80 + DROP), hide=["milo", "sandy"],
      fx=[*HOLD("mama", "down"), ("face", 0.02, "mama", "happy"), ("nod", "w:better.", "mama")],
      words=[("w:turn,", "YOUR TURN!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SH("hotdunes", 760), "My turn! I know! I'll fold my back legs first!", who="sandy", part=2, tag="Sandy: back legs first?",
      pcam=SV("hotdunes"), cam2=SH("hotdunes", 700), pcam2=SV("hotdunes", 1040), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:know!", "sandy"), ("nod", "w:back", "sandy")],
      words=[("w:back", "BACK FIRST?", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", (700, 640, 1300), "Oops! Sandy's back end goes down first, and now she is sitting up, like a puppy!", part=2, tag="oops: sitting like a puppy",
      pcam=PAIR("hotdunes", ("sandy",)), cam2=(700, 660, 1220), pcam2=W(PAIR("hotdunes", ("sandy",)), .95), hide=["mama", "milo"],
      fx=[*KN("w:back", "sandy", "sit", 1.4), ("face", "w:sitting", "sandy", "wow"), ("lookat", "w:puppy!", "sandy", -6)],
      words=[("w:Oops!", "OOPS!", .62, .26, .9, "sun", (.5, .32), .9)]),
    S("hotdunes", WIDE, "Front legs straight, back legs folded up. What a funny way to sit!", part=2, tag="a funny way to sit",
      pcam=PAIR("hotdunes"), cam2=(1000, 600, 1880), pcam2=W(PAIR("hotdunes"), .95),
      fx=[*HOLD("sandy", "sit"), *HOLD("mama", "down"), ("face", 0.02, "mama", "happy"), ("hop", "w:funny", "milo"), MFLAP("w:sit!", 4)],
      words=[("w:funny", "SO FUNNY!", .22, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SH("hotdunes", 820, 40, 120), "Hee hee! Mama, that's not how camels do it, is it?", who="sandy", part=2, tag="Sandy: that's not how",
      pcam=SV("hotdunes", 1150, 120), cam2=SH("hotdunes", 760, 40, 120), pcam2=SV("hotdunes", 1090, 120), hide=["milo", "mama"],
      fx=[*HOLD("sandy", "sit"), ("face", 0.02, "sandy", "happy"), ("hop", "w:Hee", "sandy"), ("lookat", "w:it?", "sandy", 6)],
      words=[("w:not", "SILLY ME!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", MH("hotdunes", 820, -60, 80 + DROP), "No, my funny little one. Try again. Front legs first, and then the back legs.", who="mama", part=2, tag="Mama: try again",
      pcam=MV("hotdunes", 1150, 80 + DROP), cam2=MH("hotdunes", 760, -60, 80 + DROP), pcam2=MV("hotdunes", 1090, 80 + DROP), hide=["milo", "sandy"],
      fx=[*HOLD("mama", "down"), ("face", 0.02, "mama", "happy"), ("nod", "w:again.", "mama"), ("lookat", "w:Front", "mama", 8), ("lookat", "w:back", "mama", 0)],
      words=[("w:Front", "FRONT, THEN BACK", .3, .6, .7, "pill", (.5, .32), .7)]),
    S("hotdunes", (720, 700, 1300), "Sandy stands up tall, and tries again. Front legs... then back legs... and down she goes!", part=2, tag="Sandy kneels the right way",
      pcam=PAIR("hotdunes", ("sandy",)), cam2=(720, 730, 1220), pcam2=W(PAIR("hotdunes", ("sandy",)), .95), hide=["mama", "milo"],
      fx=[*HOLD("sandy", "sit"), *KN(0.2, "sandy", "stand", 1.0), *KN("w:Front", "sandy", "front", 1.4), *KN("w:back", "sandy", "down", 1.4), ("face", "w:goes!", "sandy", "happy")],
      words=[("w:Front", "1", .3, .3, 1.2, "sun", (.4, .32), 1.0), ("w:back", "2", .7, .3, 1.2, "sun", (.6, .32), 1.0)]),
    S("hotdunes", MH("hotdunes", 820, -60, 80 + DROP), "Well done, my clever girl! You knelt down just the way a camel should.", who="mama", part=2, tag="Mama: well done",
      pcam=MV("hotdunes", 1150, 80 + DROP), cam2=MH("hotdunes", 760, -60, 80 + DROP), pcam2=MV("hotdunes", 1090, 80 + DROP), hide=["milo", "sandy"],
      fx=[*HOLD("mama", "down"), ("face", 0.02, "mama", "happy"), ("nod", "w:clever", "mama"), ("nod", "w:should.", "mama")],
      words=[("w:clever", "CLEVER GIRL!", .3, .62, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", WIDE, "Hooray! She did it! Two camels, kneeling side by side on the sand.", part=2, tag="hooray: two camels kneeling",
      pcam=PAIR("hotdunes"), cam2=(1000, 610, 1860), pcam2=W(PAIR("hotdunes"), .95),
      fx=[*HOLD("sandy", "down"), *HOLD("mama", "down"), ("hop", "w:Hooray!", "milo", 2), MFLAP("w:did", 5), ("face", 0.02, "sandy", "happy"), ("face", 0.02, "mama", "happy")],
      words=[("w:Hooray!", "HOORAY!", .22, .3, 1.0, "sun", (.5, .32), .9)]),
    S("hotdunes", SH("hotdunes", 820, 40, 120), "Look, Mama! I'm kneeling, just like a big camel!", who="sandy", part=2, tag="Sandy: like a big camel",
      pcam=SV("hotdunes", 1150, 120), cam2=SH("hotdunes", 760, 40, 120), pcam2=SV("hotdunes", 1090, 120), hide=["milo", "mama"],
      fx=[*HOLD("sandy", "down"), ("face", 0.02, "sandy", "happy"), ("nod", "w:kneeling,", "sandy"), ("lookat", "w:camel!", "sandy", -6)],
      words=[("w:big", "BIG CAMEL!", .7, .3, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: resting, the cool air, getting up back legs first, the oasis
    S("dune_eve", WIDE, "The two camels rest together, with their legs folded under them, as the sun goes lower in the sky.", part=3, trans="iris", tag="resting as the sun goes lower",
      pcam=PAIR("dune_eve"), cam2=(1000, 600, 1880), pcam2=W(PAIR("dune_eve"), .95),
      fx=[*HOLD("sandy", "down"), *HOLD("mama", "down"), ("fly", 0.3, "milo", 1000, 380, 2.0), ("face", "w:rest", "sandy", "happy"), ("nod", "w:sun", "mama")],
      words=[("w:folded", "LEGS FOLDED", .22, .3, .8, "sun", (.5, .32), .8)]),
    S("dune_eve", (1360, 700, 1300), "When a camel lies down like this, air can still flow under its body. And that helps to keep it cool!", part=3, tag="fact: air flows under the body",
      pcam=V("dune_eve", "mama", "body", 1450, -150, 120), cam2=(1360, 720, 1200), pcam2=V("dune_eve", "mama", "body", 1390, -150, 130), hide=["sandy", "milo"],
      props=[AIRP(1360, 900, 1.1)], fx=[*HOLD("mama", "down"), *AIRFLOW("w:air"), ("face", "w:cool!", "mama", "happy")],
      words=[("w:cool!", "COOL AIR", .75, .3, .8, "sun", (.5, .32), .8)]),
    S("dune_eve", (700, 640, 1300), "Milo flutters down and sits on Sandy's back, for a little rest of his own.", part=3, tag="Milo rests on Sandy",
      pcam=PAIR("dune_eve", ("sandy",)), cam2=(700, 660, 1220), pcam2=W(PAIR("dune_eve", ("sandy",)), .95), hide=["mama"], move={"milo": (900, 300, .5)},
      fx=[*HOLD("sandy", "down"), ("fly", "w:flutters", "milo", 560, 770, 2.0), ("face", "w:rest", "sandy", "happy"), MFLAP("w:own.", 3)],
      words=[("w:rest", "COSY!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("dune_eve", MH("dune_eve", 820, -60, 80 + DROP), "Mama closes her eyes for a moment. The whole desert is calm and quiet.", part=3, tag="Mama rests her eyes",
      pcam=MV("dune_eve", 1150, 80 + DROP), cam2=MH("dune_eve", 760, -60, 80 + DROP), pcam2=MV("dune_eve", 1090, 80 + DROP), hide=["milo", "sandy"],
      fx=[*HOLD("mama", "down"), ("sleep", "w:closes", "mama"), ("to", "w:quiet.", "#{p}mama-eye-lid", {"opacity": 0, "duration": .2}, "Mama opens her eyes")],
      words=[("w:calm", "SO CALM", .3, .62, .8, "pill", (.5, .32), .8)]),
    S("dune_eve", WIDE, "But soon it is time to go to the oasis, for a drink of cool water. So Mama gets ready to stand up.", part=3, tag="time to go to the oasis",
      pcam=PAIR("dune_eve"), cam2=(1000, 600, 1880), pcam2=W(PAIR("dune_eve"), .95), move={"milo": (560, 770, .5)},
      fx=[*HOLD("sandy", "down"), *HOLD("mama", "down"), ("fly", "w:time", "milo", 1000, 400, 1.6), ("lookat", "w:oasis,", "mama", -10), ("lookat", "w:ready", "mama", 0)],
      words=[("w:oasis,", "TO THE OASIS!", .22, .3, .8, "sun", (.5, .32), .8)]),
    S("dune_eve", SH("dune_eve", 820, 40, 120), "Mama, how do I get up again? Is it front legs first?", who="sandy", part=3, tag="Sandy: how do I get up?",
      pcam=SV("dune_eve", 1150, 120), cam2=SH("dune_eve", 760, 40, 120), pcam2=SV("dune_eve", 1090, 120), hide=["milo", "mama"],
      fx=[*HOLD("sandy", "down"), ("face", 0.02, "sandy", "wow"), ("lookat", "w:up", "sandy", -8), ("lookat", "w:first?", "sandy", 0)],
      words=[("w:up", "GET UP?", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("dune_eve", MH("dune_eve", 820, -60, 80 + DROP), "No, little one. Getting up is the other way round. Back legs first!", who="mama", part=3, tag="Mama: back legs first",
      pcam=MV("dune_eve", 1150, 80 + DROP), cam2=MH("dune_eve", 760, -60, 80 + DROP), pcam2=MV("dune_eve", 1090, 80 + DROP), hide=["milo", "sandy"],
      fx=[*HOLD("mama", "down"), ("face", 0.02, "mama", "happy"), ("nod", "w:round.", "mama")],
      words=[("w:round.", "THE OTHER WAY!", .3, .62, .7, "pill", (.5, .32), .7)]),
    S("dune_eve", (1320, 600, 1450), "Up goes Mama's back end, while her knees are still on the sand. Then she straightens her front legs, and she is standing!", part=3, tag="Mama gets up: back end first",
      pcam=V("dune_eve", "mama", "body", 1600, -120, 0), cam2=(1320, 580, 1400), pcam2=V("dune_eve", "mama", "body", 1540, -120, 0), hide=["sandy", "milo"],
      fx=[*HOLD("mama", "down"), *KN("w:Up", "mama", "front", 1.6), *KN("w:straightens", "mama", "stand", 1.6), ("face", "w:standing!", "mama", "happy")],
      words=[("w:back", "BACK LEGS", .3, .5, .8, "sun", (.64, .3), .6), ("w:front", "FRONT LEGS", .3, .64, .7, "pill", (.64, .37), .55)]),
    S("dune_eve", SH("dune_eve", 820, 40, 120), "Here I go! Back legs... and now, my front legs!", who="sandy", part=3, tag="Sandy gets up",
      pcam=SV("dune_eve", 1150, 120), cam2=SH("dune_eve", 900, 40, 40), pcam2=SV("dune_eve", 1250, 60), hide=["milo", "mama"],
      fx=[*HOLD("sandy", "down"), ("face", 0.02, "sandy", "happy"), *KN("w:Back", "sandy", "front", 1.2), *KN("w:front", "sandy", "stand", 1.2)],
      words=[("w:Back", "1", .7, .3, 1.1, "sun", (.6, .32), 1.0), ("w:front", "2", .7, .44, 1.1, "sun", (.6, .44), 1.0)]),
    S("dune_eve", WIDE, "Sandy wobbles a little, and then she stands up, tall and proud. Well done, Sandy!", part=3, tag="Sandy stands tall",
      pcam=PAIR("dune_eve"), cam2=(1000, 580, 1880), pcam2=W(PAIR("dune_eve"), .95),
      fx=[WOB(0.2, n=3), ("face", "w:proud.", "sandy", "happy"), ("hop", "w:Well", "milo"), MFLAP("w:done,", 5), ("nod", "w:Sandy!", "mama")],
      words=[("w:proud.", "TALL AND PROUD!", .22, .3, .8, "sun", (.5, .32), .8)]),
    S("oasis", WIDE, "Off they go to the oasis, where the water is cool and the palm trees give lots of shade.", part=3, trans="iris", tag="the oasis",
      pcam=W(PAIR("oasis"), 1.3), cam2=(1000, 580, 1880), pcam2=PAIR("oasis"), move={"sandy": (380, G, .54), "mama": (1700, 905, .8)},
      fx=[("walk", 0.1, "sandy", 180, 2.6), ("walk", 0.1, "mama", -200, 2.6), ("fly", "w:water", "milo", 1000, 360, 1.6), ("face", "w:cool", "sandy", "happy")],
      words=[("w:oasis,", "THE OASIS!", .22, .3, .8, "sun", (.5, .32), .8)]),
    S("oasis", (1500, 640, 1300), "Mama bends her long neck down to drink the cool water. Slurp, slurp!", part=3, tag="Mama drinks",
      pcam=V("oasis", "mama", "body", 1450, -60, 20), cam2=(1480, 660, 1220), pcam2=V("oasis", "mama", "body", 1400, -60, 20), hide=["sandy", "milo"],
      fx=[("drink", "w:bends", "mama", 3.2), ("face", "w:Slurp,", "mama", "happy")],
      words=[("w:Slurp,", "SLURP!", .75, .3, .9, "sun", (.72, .36), .8)]),
    S("oasis", (720, 640, 1300), "And by the water, Sandy kneels down all by herself. Front legs, then back legs, just as Mama showed her!", part=3, tag="callback: Sandy kneels by herself",
      pcam=PAIR("oasis", ("sandy",)), cam2=(720, 670, 1220), pcam2=W(PAIR("oasis", ("sandy",)), .95), hide=["mama", "milo"],
      fx=[*KN("w:kneels", "sandy", "front", 1.4), *KN("w:back", "sandy", "down", 1.4), ("face", "w:herself.", "sandy", "happy"), ("nod", "w:showed", "sandy")],
      words=[("w:herself.", "ALL BY HERSELF!", .7, .26, .7, "sun", (.5, .32), .7)]),
    S("oasis", SH("oasis", 820, 40, 120), "I can kneel down, and I can get up, all on my own. Thank you, Mama!", who="sandy", part=3, tag="Sandy: thank you, Mama",
      pcam=SV("oasis", 1150, 120), cam2=SH("oasis", 760, 40, 120), pcam2=SV("oasis", 1090, 120), hide=["milo", "mama"],
      fx=[*HOLD("sandy", "down"), ("face", 0.02, "sandy", "happy"), ("nod", "w:own.", "sandy"), ("lookat", "w:Mama!", "sandy", -6)],
      words=[("w:own.", "ALL ON MY OWN!", .7, .3, .7, "sun", (.5, .32), .7)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our hot day in the desert?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:desert?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word, pz = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper_pink":
        cam, rcam, pq, pr = (960, 640, 1700), (960, 660, 1500), (960, 700, 1700), (960, 720, 1560)
        qs = dict(fx=[*HOLD("mama", pz), ("lookat", 0.4, "mama", 6)]); rs = dict(fx=[*HOLD("mama", pz), *(PADS(0.4, 2) if right == "KNEES" else [CHEST(0.4, 2)])])
    else:
        cam = (1300, 520, 1700) if place == "hotdunes" else (1320, 520, 1700)
        rcam = W(cam, .9); pq = V(place, "mama", "body", 1500, 40, 20); pr = V(place, "mama", "body", 1540, -140, 0)
        qs = dict(hide=["sandy", "milo"], fx=[*HOLD("mama", "stand" if pz == "front" else pz)])
        if right == "FRONT": rf = [*KN(0.3, "mama", "front", 1.6), *PADS(2.0, 1)]
        elif right == "BACK": rf = [*HOLD("mama", "down"), *KN(0.3, "mama", "front", 1.6)]
        else: rf = [*HOLD("mama", "stand"), *KN(0.3, "mama", "front", 1.2), *KN(1.6, "mama", "down", 1.2)]
        rs = dict(hide=["sandy", "milo"], fx=rf)
    QUIZ.append(S(place, cam, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=pq,
                  **{k: v for k, v in qs.items() if k != "fx"}, fx=qs.get("fx", []) + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rcam, line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=pr, **{k: v for k, v in rs.items() if k != "fx"},
                  fx=rs.get("fx", []), words=[(f"w:{line.split()[0]}", word, .3 if place == "paper_pink" else .74, .3 if place == "paper_pink" else .24, .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("oasis", WIDE, "Rest well, Sandy! And thank you, Mama, for showing us how camels kneel!", tag="goodbye friends", pcam=PAIR("oasis"), cam2=(1000, 600, 1880),
      fx=[*HOLD("sandy", "down"), ("face", 0.02, "sandy", "happy"), ("face", 0.02, "mama", "happy"), ("nod", "w:Mama,", "mama"), ("hop", "w:Rest", "milo"), MFLAP("w:showing", 4)],
      words=[("w:Rest", "REST WELL!", .22, .3, .9, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep48_short1", "title": "Why Do Camels Have Tough Knees?", "band": ("TOUGH", "KNEES?"), "thumb_text": "PADS!", "part": 1,
     "extra_first": [S("paper_pink", (960, 640, 1500), "Why do camels have tough knees? Look closely!", part=1, q=True, tag="hook: tough knees?",
                       pcam=(840, 680, 1450), cam2=(960, 660, 1420), pcam2=(840, 680, 1500), fx=[*PADS(0.3, 3)],
                       words=[("w:knees?", "?", .74, .3, 1.4, "sun", (.3, .34), 1.5)])]},
    {"id": "zc_ep48_short2", "title": "Which Legs Does a Camel Bend First?", "band": ("WHICH LEGS", "GO DOWN?"), "thumb_text": "KNEES DOWN!", "part": 2,
     "extra_first": [S("hotdunes", (1360, 640, 1250), "Which legs does a camel bend first? Watch Mama!", part=2, q=True, tag="hook: which legs first?",
                       pcam=V("hotdunes", "mama", "body", 1600, -140, 0), cam2=(1360, 660, 1180), pcam2=V("hotdunes", "mama", "body", 1540, -140, 0), hide=["sandy", "milo"],
                       fx=[*KN(0.6, "mama", "front", 1.8)], words=[("w:first?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep48_short3", "title": "How Does a Camel Stand Up?", "band": ("HOW DO THEY", "GET UP?"), "thumb_text": "WOBBLE!", "part": 3,
     "extra_first": [S("dune_eve", (1320, 600, 1450), "How does a camel stand up again? Look at Mama!", part=3, q=True, tag="hook: how do they get up?",
                       pcam=V("dune_eve", "mama", "body", 1600, -120, 0), cam2=(1320, 590, 1380), pcam2=V("dune_eve", "mama", "body", 1540, -120, 0), hide=["sandy", "milo"],
                       fx=[*HOLD("mama", "down"), *KN(0.8, "mama", "front", 1.6)], words=[("w:again?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep48": {"place": "hotdunes", "cam": (1080, 640, 1300), "actors": [], "props": [(lambda q: A.posed(q, "front"), 1020, 905, .95)],
                "words": [("SOFT LANDING!", 560, 260, 150, "sun", -5)]},
    "zc_ep48_short1": {"place": "paper_pink", "cam": (1010, 720, 1500), "actors": [], "props": [(lambda q: A.posed(q, "down"), 880, 980, .9)],
                       "words": [("PADS!", 540, 1640, 190, "sun")]},
    "zc_ep48_short2": {"place": "hotdunes", "cam": (1180, 640, 1600), "actors": [], "props": [(lambda q: A.posed(q, "front"), 1080, 905, .92)],
                       "words": [("KNEES DOWN!", 540, 1640, 150, "sun")]},
    "zc_ep48_short3": {"place": "dune_eve", "cam": (740, 680, 1250), "actors": [], "props": [(lambda q: A.posed(q, "front", calf=True), 640, 935, .7)],
                       "words": [("WOBBLE!", 540, 1640, 170, "sun")]},
}
