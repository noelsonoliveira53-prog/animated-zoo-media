"""zc_ep35: "Why Do Camels Have Big, Wide Feet?" - Desert week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise AND the animal
doing the title's thing (IMPROVE Dec 7): on soft sand Milo's little feet sink in, Sandy walks past and does not sink, her big round footprints
appear behind her: "Why do camels have big, wide feet? Look! Milo's little feet sink in the soft sand. Sandy's big feet do not!", then the first
answer signs (TAIL / BIG FEET). Milo says his name after the hook; the main intro right after the hook and again as the last shots, both entering
on a cut (IMPROVE Dec 7, za_ep35); Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("three foot secrets"), each cut
whole into one Short:
1. sand: camels have big, wide feet, like snowshoes; big, round feet keep a camel from sinking in soft sand; two toes on each foot, each with a
   little toenail at the front; the two toes spread wide apart when the foot steps down,
2. hot ground: desert sand gets very hot in the sun; under each foot is a big, tough, leathery pad; the tough pads help a camel walk on hot sand,
   and on rocky, stony ground too; long legs keep a camel's body high above the hot ground,
3. rest and walk: camels have tough pads on their knees and on their chest too, so they can lie down on the hot sand; when a camel walks, the two
   legs on one side step together.
Quiz, recap, goodbye to Sandy (no "Bye-bye"), the like-and-subscribe line, the intro. No iris wipe anywhere in the lesson's own shots.
Live camel lessons not repeated: zc_ep01 (hump, drinking, eyelashes and nose; its part 3 has one board line on wide feet that spread), zc_ep09
(food), zc_ep10 (one hump or two). This lesson is about the feet: the snowshoe, the two toes and toenails, the leathery pad and hot sand, long
legs, the knee and chest pads, the pacing walk.

FACTS, read at the source on Dec 8 2026, about 2:20-2:30 AM ET (pages read by the session's page reader after a web search returned the URLs; it
quoted these verbatim, each quote under 125 characters, some are fragments of longer sentences):
 [NHM] Natural History Museum (London), "How do camels survive in deserts?" (nhm.ac.uk/discover/how-do-camels-survive-in-deserts.html, stored copy):
   "Desert sand can be scorching, so camels have leathery, heat-resistant pads on their feet, knees, elbows and sternum"
   (the sentence continues "so they can lie down without getting burnt.")
   "Rather than small hooves, camels are equipped with wide snowshoe-like feet with two toes."
   "The large size and round shape of their feet help camels to distribute their weight, preventing them from sinking."
 [SDZL] San Diego Zoo Wildlife Alliance Library, Fact sheet: Camels, Characteristics (ielc.libguides.com/sdzg/factsheets/extantcamels/characteristics):
   "Large, broad 'elastic' pad – hooves are 2 fingernail-like toenails on front of pad."
   "Long legs keep bodies further from the hot ground to reduce overheating."
 [OAK] Oakland Zoo, Camel (explore.oaklandzoo.org/animals/camel, stored copy):
   "their two toes on each foot are able to spread widely apart to prevent them from sinking into the sand"
   "Long legs keep their body high above the hot ground"   "Bottoms of feet padded to help them in rocky or stony regions."
   "Callouses are present on knees and other parts of the body that touch the hot sand when the animal sits down."
   "Camels run like a giraffe with both legs on one side of the body moving simultaneously."
 [FPZ] Zoo New England, Franklin Park Zoo, Bactrian camel: "Its wide padded feet act as snowshoes, preventing them from sinking in the sand."
   "Long legs keep its body far from the hot ground during the day"
   "They maintain a constant speed by pacing, which consists of two legs on the same side of the camels' body moving at once"
 [LZ] Lincoln Children's Zoo (lincolnzoo.org, Dromedary camel): "Have flat, round feet to keep them from sinking in the sand."
 [DZ] Detroit Zoo, Camel Spotlight: "large feet to keep them from sinking in the sand"
 Said as: camels have big, wide feet, like snowshoes [NHM, FPZ]; big, round feet help a camel walk on soft sand without sinking [NHM, LZ, DZ, FPZ];
 a camel has two toes on each foot [NHM, OAK], with a little toenail at the front [SDZL]; the two toes spread wide apart [OAK] (no sinking [OAK]);
 desert sand gets very hot in the sun [NHM]; under each foot is a big, tough, leathery pad [NHM, SDZL, FPZ]; the tough pads help a camel walk on the
 hot sand [NHM: heat-resistant pads] and on rocky, stony ground too [OAK]; long legs keep a camel's body high above the hot ground [OAK, SDZL, FPZ];
 camels have tough pads on their knees and on their chest too [NHM, OAK], so a camel can lie down on the hot sand [NHM, OAK]; when a camel walks,
 the two legs on one side step together [FPZ, OAK].
 Read but NOT said: "without getting burnt" (said as "can lie down on the hot sand"), elbows, the stifle fold and air under the body, weight and
 pressure, the wild Bactrian's narrow feet, speed, walking single file, how hot the sand gets in numbers. "Little bird feet sink in" is what the
 hook SHOWS (Milo is light and hops out at once), not a fact line.
 Kid safety: nobody is hurt, stuck, burned or scared; Milo's feet sink a little in soft sand and he hops out laughing; the sand is "very hot" only
 for camel feet, no child is told to walk on hot sand; copy-me moves: stamp your big, flat feet, spread your fingers wide, pat the bottom of your
 foot, stand up tall, kneel down slowly, sway side to side. Sandy is a girl (za_ep07, za_ep09, zc_ep01).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep09 as A09         # knee_pad, ring
import art_za_ep23 as A23         # places sandflat, rocky
import art_za_ep27 as A27         # places hotdunes, cactusspot
import art_zc_ep35 as A           # sandmound, cprints, bprints, snowshoe, bigprint, birdprint, sole, shoe, chestpad, legbar
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (as za_ep38; IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and
    .78, placed from the LAST camera of a push-in)."""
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


EP = {"id": "zc_ep35", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Camels Have Big, Wide Feet?", "thumb_text": "NO SINKING!", "series": "Animal Facts with Milo",
      "description": ("Why do camels have big, wide feet? Find Sandy the baby camel's three foot secrets with Milo the bluebird! A gentle desert animal "
                      "lesson for ages 2-6 with questions to answer, footprints and legs to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that a camel's big, round feet work like snowshoes, so it does not sink in soft sand, and that each foot has two toes "
                      "that spread wide apart; that under each foot is a big, tough, leathery pad for hot sand and rocky ground, and long legs keep a "
                      "camel's body high above the hot ground; and that camels have tough pads on their knees and chest so they can lie down on the hot "
                      "sand, and walk with the two legs on one side stepping together.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNatural History Museum, London (How do camels survive in deserts?); San Diego Zoo Wildlife Alliance "
                      "Library (Camels fact sheet); Oakland Zoo (Camel); Zoo New England, Franklin Park Zoo (Bactrian camel); Lincoln Children's Zoo "
                      "(Dromedary camel); Detroit Zoo (Camel spotlight)."),
      "tags": ["why do camels have big feet", "camel feet", "camels for kids", "baby camel", "camel facts for kids", "desert animals for kids",
               "how do camels walk on sand", "animal feet for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Milo the bluebird", "The Animated Zoo"]}

GND = 935
SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MS = lambda x, y=GND, s=.8: ("milo", "milo", x, y, s)                 # Milo standing on the sand
STAGES = {
    "sandflat": [SA(1000), MS(470)],
    "hotdunes": [SA(640), MA(1420)],
    "rocky": [SA(560)],
    "cactusspot": [SA(700)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)
QU = lambda c, dy=-40: (c[0], c[1] + dy, round(c[2] * 1.1))  # a question view: a little wider and higher, room for the two signs on top


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def PULSEO(at, sel, k=1.2, n=1, o="166 -130"): return ("to", at, sel, {"scale": k, "svgOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a pad pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def DRIFTX(at, sel, dx=80, d=8.0): return ("to", at, sel, {"x": f"+={dx}", "duration": d, "ease": "none"}, "the card drifts")
def SLIDE(sel, dx=160): return ("to", "end", sel, {"x": f"+={dx}", "opacity": .3, "duration": 2.4, "ease": "sine.inOut"}, "the wrong picture slides away")
LEGS = {"fl": 160, "bl": -138, "fl2": 118, "bl2": -178}
def PACE(at, dx, d, who="sandy"):
    """A camel paces (FPZ, OAK): the two legs on one side swing together, then the two on the other side, while she walks dx in d seconds."""
    n = int(d / .3) | 1; out = [("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "none"}, f"{who} paces along")]
    for leg, ph in (("fl", 1), ("bl", 1), ("fl2", -1), ("bl2", -1)):
        out += [("fromto", at, f"#{{p}}{who}-{leg}", {"rotation": -14 * ph, "svgOrigin": f"{LEGS[leg]} -262"}, {"rotation": 14 * ph, "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""),
                ("to", at, f"#{{p}}{who}-{leg}", {"rotation": 0, "duration": .15, "delay": d}, "")]
    return out
def KICK(at, leg, who="sandy"): return ("to", at, f"#{{p}}{who}-{leg}", {"rotation": 16, "svgOrigin": f"{LEGS[leg]} -262", "duration": .22, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, f"{who}'s leg lifts")
def NOD(at, who="sandy"): return ("nod", at, who)
def LOOK(at, a, who="sandy"): return ("lookat", at, who, a)
def SINK(at, who="milo", dy=34): return ("to", at, f"#{{p}}{who}", {"y": f"+={dy}", "duration": .45, "ease": "power2.in"}, f"{who}'s feet sink into the soft sand")
def HOPOUT(at, who="milo", dy=34): return ("to", at, f"#{{p}}{who}", {"y": f"-={dy}", "duration": .3, "ease": "back.out(2)"}, f"{who} hops out of the sand")
def GROW(at, sel, d=.45): return ("fromto", at, sel, {"scaleY": .05, "transformOrigin": "50% 100%"}, {"scaleY": 1, "duration": d, "ease": "power2.out"}, "the sand rises round his feet")
def PRINTS(at, nm, n, step):   # footprints appear one after another behind a walker (hidden from the first frame: a fromTo draws its start state)
    return [("fromto", at, f"#{{p}}{nm}-f{k}", {"opacity": 0}, {"opacity": 1, "duration": .2, "delay": k * step}, "a footprint appears" if k == 0 else "") for k in range(n)]
def HIDEPR(nm, n): return [("fromto", 0, f"#{{p}}{nm}-f{k}", {"opacity": 0}, {"opacity": 0, "duration": .01}, "") for k in range(n)]
def SPREAD(at, nm, n=2): return [("to", at, f"#{{p}}{nm}-tl", {"x": -30, "rotation": -5, "transformOrigin": "50% 100%", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3, "ease": "back.out(2)"}, "the two toes spread apart"),
                                 ("to", at, f"#{{p}}{nm}-tr", {"x": 30, "rotation": 5, "transformOrigin": "50% 100%", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3, "ease": "back.out(2)"}, "")]
def RAYS(nm, rot=60, d=9): return ("to", 0.1, f"#{{p}}{nm}-rays", {"rotation": rot, "svgOrigin": "0 0", "duration": d, "ease": "none"}, "the sun's rays turn")
def WAVE(at, sel, d=6.0): return ("to", at, sel, {"y": "-=24", "duration": .6, "yoyo": True, "repeat": int(d / .6) | 1, "ease": "sine.inOut"}, "the heat lines wave")


# ------------------------------------------------------------------ cameras
# sandflat: Sandy at 1000 (head about 1205, 562), Milo standing at 470
SFW = (900, 690, 1640); SFWP = (760, 640, 1900)
SFS = C("sandflat", "sandy", "all", 1050, 20, -40); SFSP = V("sandflat", "sandy", "all", 1450, -30, -10)
SFQ = QU(SFS, -60); SFQP = (SFSP[0], SFSP[1] - 120, round(SFSP[2] * 1.15))
SFM = C("sandflat", "milo", "body", 820, 60, -40); SFMP = V("sandflat", "milo", "body", 1200, 40, -60)
# hotdunes: Sandy at 640 (head about 845, 562), Mama at 1420 facing left
HDW = (1040, 640, 1800); HDWP = WV("hotdunes", ["sandy", "mama"], floor=.72, top=.46, pad=.05)
HDS = C("hotdunes", "sandy", "all", 1050, 20, -50); HDSP = V("hotdunes", "sandy", "all", 1450, -30, -10)
HDQ = QU(HDS, -60); HDQP = (HDSP[0], HDSP[1] - 120, round(HDSP[2] * 1.15))
HDC = C("hotdunes", "sandy", "head", 820, -80, 40); HDCP = V("hotdunes", "sandy", "head", 1300, -150, 120)
# rocky and cactusspot
RKS = C("rocky", "sandy", "all", 1150, 120, -40); RKSP = V("rocky", "sandy", "all", 1500, 40, -10)
CSS = C("cactusspot", "sandy", "all", 1100, 20, -40); CSSP = V("cactusspot", "sandy", "all", 1500, -30, -10)
CSQ = QU(CSS, -60); CSQP = (CSSP[0], CSSP[1] - 120, round(CSSP[2] * 1.15))
CSL = C("cactusspot", "sandy", "feet", 1400, 40, -200); CSLP = V("cactusspot", "sandy", "feet", 1300, 40, -260)     # her legs
# boards (paper)
BRD = (960, 600, 1800); BRDP = (960, 760, 1900)
BRDQ = (960, 560, 1900); BRDQP = (960, 640, 2050)

_SF = P("sandflat", "milo", "feet")
MOUND = lambda nm="mo", x=_SF[0], w=340, y=GND + 44: prop(nm, lambda q: A.sandmound(q, w, 92), x, y, 1.0, p=(x, y, 1.0))
CPR = lambda nm, x0, y=GND + 8, s=1.0: prop(nm, A.cprints, x0, y, s, p=(x0, y, s))
BIG = lambda x=960, y=620, s=1.0, nm="bp", p=(960, 860, .9): prop(nm, A.bigprint, x, y, s, p=p)
SOLE = lambda x=960, y=600, s=1.0, nm="so", p=(960, 880, .85): prop(nm, A.sole, x, y, s, p=p)
SUN = lambda x=1560, y=250, s=.6, nm="hs": prop(nm, art3.hot_sun, x, y, s, p=(x, y, s))
HEAT = lambda nm, x, y=GND - 10, s=1.0: prop(nm, art3.heat, x, y, s, p=(x, y, s))
MAMAB = lambda: [("e", "camel", 960, 960, .8)]                               # Mama on the board, facing right, feet at (960, 960)
KNEE = lambda nm="kp", hid=False: prop(nm, A09.knee_pad, 960, 960, .8, hid, p=(960, 960, .8))
CHEST = lambda nm="cp", hid=False: prop(nm, A.chestpad, 960, 960, .8, hid, p=(960, 960, .8))
RINGK = lambda nm="rk": prop(nm, A09.ring, 960 + round(166 * .8), 960 - round(130 * .8), .8, True, p=(960 + round(166 * .8), 960 - round(130 * .8), .8))
RINGC = lambda nm="rc": prop(nm, lambda q: A09.ring(q, 64), 960 + round(70 * .8), 960 - round(214 * .8), .8, True, p=(960 + round(70 * .8), 960 - round(214 * .8), .8))
MBRD = (1040, 640, 1500); MBRDP = (1080, 640, 1500); MBRDC = (1020, 720, 1150); MBRDCP = (1000, 640, 1700)      # close: knees and chest                         # Mama on the board: knees and chest in the middle
LIEY = 105                                                                   # Sandy lying down: she goes down this far behind a sand mound
_CS = P("cactusspot", "sandy", "feet")
LIEMOUND = lambda nm="lm": prop(nm, lambda q: A.sandmound(q, 780, 180, "#e1a661"), _CS[0] + 40, GND + 122, 1.0, p=(_CS[0] + 40, GND + 122, 1.0))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Milo sinks in soft sand, Sandy does not)
    S("sandflat", SFW, "Why do camels have big, wide feet? Look! Milo's little feet sink in the soft sand. Sandy's big feet do not!", q=True, tag="hook: sink or not",
      pcam=SFWP, cam2=W(SFW, 1.12), pcam2=W(SFWP, 1.08), move={"sandy": (780, GND, .54)},
      props=[MOUND(), CPR("ca", 705)], fx=[GROW("w:sink", "#{p}mo"), SINK("w:sink"), ("face", "w:sink", "milo", "wow"), ("walk", 0.1, "sandy", 540, 8.0), ("hop", "w:Look!", "milo")]
      + HIDEPR("ca", 6) + PRINTS(0.4, "ca", 4, 2.5) + [NOD("w:not!"), HOPOUT("w:do"), ("to", "w:do", "#{p}mo", {"opacity": 0, "duration": .3}, ""), ("face", "w:do", "milo", "happy"), ("hop", "w:not!", "milo")],
      words=[("w:sink", "SINK!", .3, .4, 1.0, "sun", (.3, .36), .9), ("w:not!", "NO SINKING!", .6, .22, .8, "pill", (.6, .3), .8)]),
    S("sandflat", SFQ, "Hmm. Why does Sandy not sink? A long tail, or big, wide feet?", q=True, tag="hook: tail or feet?", pause=3.2, hide=["milo"], pcam=SFQP, cam2=Q20(SFQ), pcam2=Q20(SFQP),
      move={"sandy": (1000, GND, .54)}, fx=[("signs", "w:tail,", ["TAIL", "BIG FEET"], 1, "wait:2.0"), KICK("w:feet?", "fl"), NOD("wait:1.0"),
                                          ("to", "w:Hmm.", "#{p}sandy-tail", {"rotation": 10, "svgOrigin": "-232 -340", "duration": .4, "yoyo": True, "repeat": 3}, "her tail swishes")]),
    S("zoo", say="Big, wide feet! It's Sandy the baby camel. I'm Milo the bluebird. Let's find out why camels have big, wide feet!", q=True, tag="hook: Milo",
      fx=[("hop", "w:Big,", "milo"), ("hop", "w:Milo", "milo"), ("hop", "w:feet!:2", "milo")],
      words=[("w:Big,", "BIG FEET!", .8, .2, .9, "sun", (.5, .33), .85)], **MILO("zoo", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 7: both intros enter on a cut
    S("hotdunes", HDW, "Here is Sandy the baby camel, in the desert with Mama. Hello, Sandy!", q=True, tag="hello Sandy", pcam=HDWP, cam2=W(HDW, 1.06), pcam2=W(HDWP, 1.05),
      fx=[("face", 0.05, "sandy", "happy"), ("face", 0.05, "mama", "happy"), NOD("w:Hello,"), ("nod", "w:Mama.", "mama"), KICK("w:Sandy!", "fl")],
      words=[("w:Hello,", "HELLO!", .36, .3, 1.0, "pill", (.5, .33), .9)]),
    # ---------------------------------------------------------------- PART 1: sand (snowshoe feet, no sinking, two toes that spread)
    S("sandflat", W(SFS, 1.05), "Foot secret number one! The sand here is soft and deep. Sandy walks along.", part=1, q=True, tag="secret 1", hide=["milo"],
      pcam=W(SFSP, 1.1), cam2=W(SFS, 1.12), pcam2=W(SFSP, 1.16), move={"sandy": (820, GND, .54)},
      props=[CPR("cb", 745)], fx=[("walk", "w:Sandy", "sandy", 340, 2.2)] + HIDEPR("cb", 6) + PRINTS("w:Sandy", "cb", 3, .9) + [LOOK("w:soft", 10), LOOK("w:deep.", 0)],
      words=[("w:one!", "1", .76, .24, 1.4, "sun", (.75, .3), 1.2), ("w:soft", "SOFT SAND!", .36, .28, .9, "sun", (.4, .36), .8)]),
    S("paper", BRDQ, "Hmm. Which feet sink in soft sand? Little bird feet, or big camel feet?", part=1, q=True, tag="question 1a", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[prop("bd", A.birdprint, 620, 680, .9, p=(700, 780, .62)), BIG(1320, 680, .9, "bq", (1220, 780, .62))],
      fx=[PULSE("w:bird", "#{p}bd", 1.15), PULSE("w:camel", "#{p}bq", 1.1), ("signs", "w:Little", ["LITTLE", "BIG"], 0, "wait:2.0"), DRIFTX(0.1, "#{p}bd_w", 60), SLIDE("#{p}bq_w")]),
    S("sandflat", SFM, "Little bird feet! Milo's thin feet sink right in. Hop, hop! Out he comes.", part=1, tag="Milo sinks and hops out", hide=["sandy"],
      pcam=SFMP, cam2=W(SFM, 1.1), pcam2=W(SFMP, 1.08), props=[MOUND()],
      fx=[GROW("w:sink", "#{p}mo"), SINK("w:sink"), ("face", "w:sink", "milo", "wow"), HOPOUT("w:Hop,:1"), ("to", "w:Hop,:1", "#{p}mo", {"opacity": 0, "duration": .3}, ""),
          ("hop", "w:hop!", "milo"), ("face", "w:Out", "milo", "happy")],
      words=[("w:Hop,:1", "HOP!", .72, .26, 1.0, "sun", (.5, .34), .9)]),
    S("paper_blue", BRD, "Camels have big, wide feet, like snowshoes!", part=1, tag="board: like snowshoes", pcam=BRDP, cam2=W(BRD, 1.05),
      props=[BIG(680, 700, .95, "bs", (960, 640, .55)), prop("sn", A.snowshoe, 1350, 700, 1.0, True, p=(960, 1030, .55))],
      fx=[PULSE("w:wide", "#{p}bs", 1.1), ("show", "w:snowshoes!", "sn")],
      words=[("w:snowshoes!", "SNOWSHOES!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("paper_blue", BRD, "Big, round feet help a camel walk on soft sand, without sinking.", part=1, tag="board: no sinking", pcam=(1000, 640, 1500), cam2=W(BRD, 1.08),
      actors=[("t", "calf", 760, 930, .62)], props=[prop("sm", lambda q: A.sandband(q, 1900, 200), 960, 932, 1.0, p=(960, 932, 1.0)), CPR("cc", 760 - 75, 948, 1.0)],
      fx=[("walk", "w:Big,", "t", 260, 2.2)] + HIDEPR("cc", 6) + PRINTS("w:Big,", "cc", 3, .9),
      words=[("w:without", "NO SINKING!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("zoo", say="Stamp your big, flat feet. Stamp, stamp, stamp!", part=1, q=True, tag="stamp your feet", pause=2.8,
      fx=[("hop", "w:Stamp", "milo"), ("hop", "w:Stamp,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Stamp,", "STAMP!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("paper", BRDQ, "Hmm. How many toes does a camel have on each foot? Two, or five?", part=1, q=True, tag="question 1b", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[BIG(960, 680, 1.15, "bt", (960, 860, .95))], fx=[PULSE("w:toes", "#{p}bt", 1.08), ("signs", "w:Two,", ["TWO", "FIVE"], 0, "wait:2.0"),
                                                         ("to", 0.1, "#{p}bt_w", {"rotation": 6, "transformOrigin": "50% 50%", "duration": 8, "ease": "none"}, "the footprint turns a little")]),
    S("paper_blue", BRD, "Two! A camel has two toes on each foot, with a little toenail at the front.", part=1, tag="board: two toes", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[BIG(960, 690, .95, "bu", (960, 900, 1.0))], fx=[PULSE("w:Two!", "#{p}bu-tl", 1.12), PULSE("w:two", "#{p}bu-tr", 1.12), PULSE("w:toenail", "#{p}bu", 1.06)],
      words=[("w:Two!", "TWO TOES!", .5, .2, 1.0, "sun", (.5, .31), .9)]),
    S("paper_pink", BRD, "When the foot steps down, the two toes spread wide apart. No sinking!", part=1, tag="board: toes spread", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[BIG(780, 690, .95, "bv", (960, 900, 1.0))], fx=SPREAD("w:steps", "bv", 2) + [PULSE("w:No", "#{p}bv", 1.08)],
      words=[("w:spread", "SPREAD!", .72, .3, 1.1, "sun", (.5, .31), 1.0)]),
    S("zoo_eve", say="Spread your fingers wide, like camel toes. Spread, spread!", part=1, q=True, tag="spread your fingers", pause=2.8,
      fx=[("hop", "w:Spread", "milo"), ("hop", "w:Spread,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Spread,", "SPREAD!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("sandflat", (1000, 760, 1500), "Let's count Sandy's footprints! One, two, three! Three big footprints!", part=1, q=True, tag="count footprints", hide=["milo"],
      pcam=(1170, 700, 1700), cam2=(1000, 760, 1560), pcam2=(1170, 700, 1760), move={"sandy": (1350, GND, .54)},
      props=[CPR("cd", 700)], fx=HIDEPR("cd", 6) + [SHOW(f"w:{n}", f"#{{p}}cd-f{k}", f"footprint {k + 1}") for k, n in enumerate(("One,", "two,", "three!"))]
      + [PULSE(f"w:{n}", f"#{{p}}cd-f{k}", 1.3) for k, n in enumerate(("One,", "two,", "three!"))] + [NOD("w:Let's"), LOOK("w:big", 8)],
      words=[(f"w:{n}", str(k + 1), fx_, .62, 1.0, "sun", (pfx, .55), .8) for k, (n, fx_, pfx) in enumerate((("One,", .3, .17), ("two,", .41, .35), ("three!", .52, .53)))]),
    S("hotdunes", HDC, "Say it with me. Big, wide feet do not sink!", part=1, q=True, tag="say it: no sinking", hide=["mama"], pcam=HDCP, cam2=W(HDC, 1.12), pcam2=W(HDCP, 1.08),
      fx=[NOD("w:Say"), ("face", 0.05, "sandy", "happy"), LOOK("w:sink!", 8)],
      words=[("w:Say", "SAY IT!", .3, .3, 1.1, "sun", (.5, .32), .9)]),
    S("sandflat", SFQ, "Quick check! Do big, wide feet sink in soft sand? Yes, or no?", part=1, q=True, tag="question 1d", pause=3.2, hide=["milo"], pcam=SFQP, cam2=Q20(SFQ), pcam2=Q20(SFQP),
      move={"sandy": (900, GND, .54)}, props=[CPR("ce", 825)], fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0"), ("walk", "w:Quick", "sandy", 200, 1.6)] + HIDEPR("ce", 6) + PRINTS("w:Quick", "ce", 2, .8)),
    S("hotdunes", HDW, "No! Big, wide feet do not sink. Great job, friends!", part=1, tag="great job 1", pcam=HDWP, cam2=W(HDW, 1.08), pcam2=W(HDWP, 1.06),
      fx=[("face", 0.02, "sandy", "happy"), ("face", 0.02, "mama", "happy"), ("nod", "w:Great", "mama"), NOD("w:friends!"), KICK("w:job,", "fl")],
      words=[("w:Great", "GREAT!", .36, .3, 1.2, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- PART 2: hot ground (tough leathery pads, rocky ground, long legs)
    S("hotdunes", W(HDS, 1.04), "Foot secret number two! The sun is hot, and the desert sand gets very hot too.", part=2, q=True, tag="secret 2", hide=["mama"],
      pcam=W(HDSP, 1.04), cam2=W(HDS, 1.12), pcam2=W(HDSP, 1.1), props=[SUN(1200, 300, .5), HEAT("ha", 380), HEAT("hb", 1020, s=.9)],
      fx=[RAYS("hs", 45, 6), WAVE(0.1, "#{p}ha"), WAVE(0.4, "#{p}hb"), LOOK("w:sun", -10), LOOK("w:sand", 8)],
      words=[("w:two!", "2", .76, .24, 1.4, "sun", (.75, .3), 1.2), ("w:hot", "HOT SAND!", .4, .3, 1.0, "sun", (.4, .36), .85)]),
    S("paper", BRDQ, "Hmm. What is on the bottom of a camel's foot? A shoe, or a tough pad?", part=2, q=True, tag="question 2a", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[prop("sh", A.shoe, 620, 700, 1.4, p=(780, 780, .8)), SOLE(1320, 680, .9, "sq", (1240, 780, .58))],
      fx=[PULSE("w:shoe,", "#{p}sh", 1.1), PULSE("w:pad?", "#{p}sq", 1.08), ("signs", "w:shoe,", ["SHOE", "TOUGH PAD"], 1, "wait:2.0"), DRIFTX(0.1, "#{p}sq_w", -60), SLIDE("#{p}sh_w", -160)]),
    S("paper_blue", BRD, "A tough pad! Under each foot is a big, tough, leathery pad.", part=2, tag="board: tough pad", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[SOLE(960, 660, .98, "sr", (960, 880, .9))], fx=[PULSE("w:pad!", "#{p}sr", 1.08), PULSE("w:leathery", "#{p}sr", 1.06)],
      words=[("w:tough,", "TOUGH PAD!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("paper_blue", BRD, "The tough pads help a camel walk on the hot sand.", part=2, tag="board: pads on hot sand", pcam=BRDP, cam2=W(BRD, 1.08),
      props=[SOLE(960, 660, .98, "ss", (960, 860, .9))], fx=[SHOW("w:hot", "#{p}ss-heat", "heat lines rise from the sand"), WAVE("w:hot", "#{p}ss-heat", 3.0), PULSE("w:walk", "#{p}ss", 1.06)],
      words=[("w:hot", "HOT SAND!", .5, .2, 1.0, "sun", (.5, .31), .9)]),
    S("hotdunes", W(HDS, 1.02), "Plod, plod, plod. Sandy walks on the hot sand, and her feet are just fine!", part=2, tag="walks on hot sand", hide=["mama"],
      pcam=(720, HDSP[1], 1600), cam2=W(HDS, 1.1), pcam2=(720, HDSP[1], 1680), move={"sandy": (460, GND, .54)}, props=[HEAT("hf", 1150, s=.9), HEAT("hg", 300, s=.8)],
      fx=[("walk", "w:Plod,:1", "sandy", 380, 3.2), WAVE(0.1, "#{p}hf", 7), WAVE(0.4, "#{p}hg", 7), ("face", "w:fine!", "sandy", "happy"), NOD("w:fine!")],
      words=[("w:Plod,:1", "PLOD!", .74, .26, 1.0, "sun", (.5, .34), .9)]),
    S("rocky", RKS, "Tough pads help on rocky, stony ground too. Step, step!", part=2, tag="rocky ground", pcam=RKSP, cam2=W(RKS, 1.08), pcam2=W(RKSP, 1.06),
      move={"sandy": (420, GND, .54)}, fx=[("walk", "w:Tough", "sandy", 360, 3.0), ("face", "w:Step,", "sandy", "happy"), NOD("w:step!")],
      words=[("w:rocky,", "ROCKY!", .74, .26, 1.0, "sun", (.5, .34), .9)]),
    S("zoo", say="Pat the bottom of your foot. Pat, pat, pat!", part=2, q=True, tag="pat your foot", pause=2.8,
      fx=[("hop", "w:Pat", "milo"), ("hop", "w:pat,:1", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Pat,", "PAT PAT!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("hotdunes", HDQ, "Hmm. Camels have long legs. Is her body near the hot sand, or high above it?", part=2, q=True, tag="question 2b", pause=3.2, hide=["mama"], pcam=HDQP, cam2=Q20(HDQ), pcam2=Q20(HDQP),
      props=[SUN(1300, 300, .45, "hq"), HEAT("hc", 980, s=.8)], fx=[("signs", "w:near", ["NEAR", "HIGH UP"], 1, "wait:2.0"), RAYS("hq"), WAVE(0.1, "#{p}hc", 9), KICK("w:legs.", "fl"), NOD("wait:0.8")]),
    S("hotdunes", HDS, "High above it! Long legs keep a camel's body high above the hot ground.", part=2, tag="long legs", hide=["mama"], pcam=(HDSP[0], HDSP[1] + 60, HDSP[2]), cam2=W(HDS, 1.08), pcam2=(HDSP[0], HDSP[1] + 60, round(HDSP[2] * 1.06)),
      props=[prop("lb", lambda q: A.legbar(q, 128), 638, GND - 4, 1.0, True, p=(638, GND - 4, 1.0)), HEAT("hd", 400, s=.8)],
      fx=[("show", "w:Long", "lb"), PULSE("w:body", "#{p}lb", 1.1), WAVE(0.1, "#{p}hd", 7), ("face", "w:High", "sandy", "happy")],
      words=[("w:High", "HIGH UP!", .74, .24, 1.0, "sun", (.3, .42), .8)]),
    S("hotdunes", W(HDS, .92), "Let's count Sandy's long legs! One, two, three, four! Four long legs!", part=2, q=True, tag="count legs", hide=["mama"], pcam=HDSP, cam2=W(HDS, .98), pcam2=W(HDSP, 1.04),
      fx=[KICK(f"w:{n}", leg) for n, leg in (("One,", "fl"), ("two,", "fl2"), ("three,", "bl"), ("four!:1", "bl2"))] + [NOD("w:Let's")],
      words=[(f"w:{n}", str(k + 1), fx_, .36, 1.0, "sun", (pfx, .3), .8) for k, (n, fx_, pfx) in enumerate((("One,", .16, .2), ("two,", .27, .4), ("three,", .38, .6), ("four!:1", .49, .8)))]),
    S("zoo_eve", say="Stand up tall on your long legs. Tall, tall, tall!", part=2, q=True, tag="stand up tall", pause=2.8,
      fx=[("hop", "w:Stand", "milo"), ("hop", "w:Tall,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Tall,", "TALL!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("hotdunes", HDC, "Say it with me. Tough pads for hot sand!", part=2, q=True, tag="say it: tough pads", hide=["mama"], pcam=HDCP, cam2=W(HDC, 1.12), pcam2=W(HDCP, 1.08),
      fx=[NOD("w:Say"), ("face", 0.05, "sandy", "happy"), LOOK("w:sand!", 8)],
      words=[("w:Say", "SAY IT!", .3, .3, 1.1, "sun", (.5, .32), .9)]),
    S("rocky", QU(RKS, -60), "Quick check! Where are the tough pads? On her feet, or on her ears?", part=2, q=True, tag="question 2d", pause=3.2, pcam=(RKSP[0], RKSP[1] - 120, round(RKSP[2] * 1.15)),
      cam2=Q20(QU(RKS, -60)), pcam2=Q20((RKSP[0], RKSP[1] - 120, round(RKSP[2] * 1.15))), move={"sandy": (480, GND, .54)},
      fx=[("signs", "w:feet,", ["FEET", "EARS"], 0, "wait:2.0"), ("walk", "w:Quick", "sandy", 240, 2.0), KICK("w:feet,", "fl"), ("to", "w:ears?", "#{p}sandy-ear", {"rotation": -16, "svgOrigin": "284 -640", "duration": .2, "yoyo": True, "repeat": 3}, "her ear twitches")]),
    S("hotdunes", HDW, "On her feet! Tough pads for hot sand. Super job, friends!", part=2, tag="super 2", pcam=HDWP, cam2=W(HDW, 1.1), pcam2=W(HDWP, 1.06),
      props=[HEAT("he", 1050, s=.8)], fx=[("face", 0.02, "sandy", "happy"), ("face", 0.02, "mama", "happy"), WAVE(0.1, "#{p}he", 6), NOD("w:Super"), ("nod", "w:friends!", "mama"), KICK("w:feet!", "fl")],
      words=[("w:Super", "SUPER!", .36, .3, 1.3, "sun", (.5, .34), 1.0)]),
    # ---------------------------------------------------------------- PART 3: rest and walk (knee and chest pads, lying on hot sand, pacing)
    S("cactusspot", W(CSS, 1.05), "Foot secret number three! Sandy walks all morning. Now she wants a rest.", part=3, q=True, tag="secret 3",
      pcam=W(CSSP, 1.05), cam2=W(CSS, 1.12), pcam2=W(CSSP, 1.1), move={"sandy": (440, GND, .54)},
      fx=[("walk", "w:Sandy", "sandy", 260, 2.4), ("face", "w:rest.", "sandy", "sleepy")],
      words=[("w:three!", "3", .76, .24, 1.4, "sun", (.75, .3), 1.2), ("w:rest.", "REST TIME!", .4, .3, .9, "sun", (.4, .36), .8)]),
    S("paper_pink", QU(MBRD, -40), "Hmm. Camels have tough pads on their feet. Where else? On their knees, or on their nose?", part=3, q=True, tag="question 3a", pause=3.2,
      pcam=(MBRDP[0], MBRDP[1] - 60, round(MBRDP[2] * 1.15)), cam2=Q20(QU(MBRD, -40)), pcam2=Q20((MBRDP[0], MBRDP[1] - 60, round(MBRDP[2] * 1.15))),
      actors=MAMAB(), fx=[("signs", "w:knees,", ["KNEES", "NOSE"], 0, "wait:2.0"), ("nod", "w:else?", "e"),
                          ("to", 0.1, "#{p}e_w", {"x": "+=40", "duration": 9, "ease": "none"}, "Mama drifts a little")]),
    S("paper_pink", MBRDC, "On their knees! Camels have tough pads on their knees, and on their chest too.", part=3, tag="board: knee and chest pads", pcam=MBRDCP, cam2=W(MBRDC, 1.08),
      actors=MAMAB(), props=[KNEE(), CHEST(), RINGK(), RINGC()], fx=[("show", "w:knees!", "rk"), PULSEO("w:knees,", "#{p}kp", 1.25, 2), ("show", "w:chest", "rc"), PULSE("w:chest", "#{p}cp", 1.2, 2)],
      words=[("w:knees!", "KNEES!", .3, .3, 1.0, "sun", (.25, .31), .8), ("w:chest", "CHEST!", .74, .3, 1.0, "sun", (.7, .31), .8)]),
    S("cactusspot", CSS, "So a camel can lie down on the hot sand. Down goes Sandy. Ahh!", part=3, tag="Sandy lies down", pcam=CSSP, cam2=W(CSS, 1.1), pcam2=W(CSSP, 1.08),
      props=[LIEMOUND()], fx=[("to", "w:Down", "#{p}sandy", {"y": LIEY, "duration": 1.0, "ease": "power2.inOut"}, "Sandy lies down on the sand"),
                              ("face", "w:Ahh!", "sandy", "happy"), LOOK("w:Ahh!", 6)],
      words=[("w:lie", "LIE DOWN!", .3, .3, 1.0, "sun", (.5, .34), .9)]),
    S("cactusspot", W(CSS, .9), "Her tough pads rest on the warm sand. So comfy!", part=3, tag="resting on the sand", pcam=W(CSSP, .95), cam2=W(CSS, .98), pcam2=W(CSSP, 1.02),
      props=[LIEMOUND()], fx=[("fromto", 0.02, "#{p}sandy", {"y": LIEY}, {"y": LIEY, "duration": .01}, ""), ("face", 0.05, "sandy", "happy"), LOOK("w:rest", 10), LOOK("w:comfy!", -4),
                              ("to", "w:So", "#{p}sandy-tail", {"rotation": 10, "svgOrigin": "-232 -340", "duration": .4, "yoyo": True, "repeat": 3}, "her tail swishes")],
      words=[("w:comfy!", "SO COMFY!", .72, .26, 1.0, "sun", (.5, .34), .9)]),
    S("zoo", say="Kneel down on the floor, slowly, like a camel. Down, down!", part=3, q=True, tag="kneel down", pause=2.8,
      fx=[("hop", "w:Kneel", "milo"), ("to", "w:Down,", "#{p}milo", {"y": "+=40", "duration": .5, "yoyo": True, "repeat": 3}, "Milo bobs down"), ("hop", "wait:1.2", "milo")],
      words=[("w:Down,", "DOWN!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("cactusspot", CSS, "Rest time is over. Up she gets! When a camel walks, the two legs on one side step together.", part=3, tag="up and pacing",
      pcam=(850, CSSP[1], 1500), cam2=W(CSS, 1.1), pcam2=(880, CSSP[1], 1600), props=[LIEMOUND()],
      fx=[("fromto", 0.02, "#{p}sandy", {"y": LIEY}, {"y": LIEY, "duration": .01}, ""), ("to", "w:Up", "#{p}sandy", {"y": 0, "duration": .7, "ease": "back.out(1.6)"}, "Sandy gets up"),
          ("to", "w:Up", "#{p}lm", {"opacity": 0, "duration": .4, "delay": .5}, "")] + PACE("w:two", 300, 2.4),
      words=[("w:together.", "TOGETHER!", .6, .26, 1.0, "sun", (.5, .34), .85)]),
    S("cactusspot", CSL, "This side, then that side. Step, step, step!", part=3, tag="pacing legs close", pcam=CSLP, cam2=W(CSL, 1.1), pcam2=W(CSLP, 1.08),
      move={"sandy": (560, GND, .54)}, fx=PACE("w:This", 320, 3.4) + [NOD("w:Step,:1")],
      words=[("w:This", "THIS SIDE!", .3, .2, .9, "sun", (.4, .33), .8), ("w:that", "THAT SIDE!", .3, .33, .9, "pill", (.4, .42), .8)]),
    S("cactusspot", CSQ, "Hmm. Which legs step together? The two in front, or the two on one side?", part=3, q=True, tag="question 3b", pause=3.2, pcam=CSQP, cam2=Q20(CSQ), pcam2=Q20(CSQP),
      move={"sandy": (420, GND, .54)}, fx=[("signs", "w:front,", ["FRONT", "ONE SIDE"], 1, "wait:2.0")] + PACE("w:Hmm.", 420, 3.6) + [NOD("wait:0.5")]),
    S("zoo_eve", say="Sway side to side, like a walking camel. Sway, sway!", part=3, q=True, tag="sway side to side", pause=2.8,
      fx=[("hop", "w:Sway", "milo"), ("to", "w:side", "#{p}milo", {"rotation": 10, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 5}, "Milo sways"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sway,", "SWAY!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("cactusspot", W(CSS, .95), "Let's count Sandy's steps! One, two, three, four!", part=3, q=True, tag="count steps", pcam=CSSP, cam2=W(CSS, 1.04), pcam2=W(CSSP, 1.06),
      move={"sandy": (460, GND, .54)}, fx=PACE("w:One,", 440, 3.2) + [NOD("w:Let's")],
      words=[(f"w:{n}", str(k + 1), fx_, .32, 1.0, "sun", (pfx, .3), .8) for k, (n, fx_, pfx) in enumerate((("One,", .1, .2), ("two,", .2, .4), ("three,", .3, .6), ("four!", .4, .8)))]),
    S("cactusspot", C("cactusspot", "sandy", "head", 820, -80, 40), "Say it with me. Camels have tough pads on their knees!", part=3, q=True, tag="say it: knee pads",
      pcam=V("cactusspot", "sandy", "head", 1300, -150, 120), cam2=W(C("cactusspot", "sandy", "head", 820, -80, 40), 1.12), pcam2=W(V("cactusspot", "sandy", "head", 1300, -150, 120), 1.08),
      fx=[NOD("w:Say"), ("face", 0.05, "sandy", "happy"), LOOK("w:knees!", 8)],
      words=[("w:Say", "SAY IT!", .3, .3, 1.1, "sun", (.5, .32), .9)]),
    S("cactusspot", CSQ, "Quick check! Can a camel lie down on the hot sand? Yes, or no?", part=3, q=True, tag="question 3d", pause=3.2, pcam=CSQP, cam2=Q20(CSQ), pcam2=Q20(CSQP),
      props=[LIEMOUND()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0"),
                              ("to", "w:lie", "#{p}sandy", {"y": LIEY, "duration": 1.0, "ease": "power2.inOut"}, "Sandy lies down"), LOOK("wait:0.6", 8)]),
    S("paper_pink", MBRDC, "Yes! Tough pads on her knees and chest. You remembered, friends!", part=3, tag="you remembered", pcam=MBRDCP, cam2=W(MBRDC, 1.06),
      actors=MAMAB(), props=[KNEE(), CHEST(), RINGK("rk2"), RINGC("rc2")], fx=[("show", "w:knees", "rk2"), ("show", "w:chest.", "rc2"), ("nod", "w:remembered,", "e")],
      words=[("w:remembered,", "YES!", .3, .3, 1.3, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Great job! Now it is quiz time!", part=4, tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("sandflat", SFQ, "What keeps a camel from sinking in soft sand? A long tail, or big, wide feet?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["milo"], pcam=SFQP, cam2=Q20(SFQ),
      move={"sandy": (900, GND, .54)}, props=[CPR("cq", 825)], fx=[("signs", "w:tail,", ["TAIL", "BIG FEET"], 1, "wait:2.0"), ("walk", "w:keeps", "sandy", 200, 1.6)] + HIDEPR("cq", 6) + PRINTS("w:keeps", "cq", 2, .8)),
    S("paper_blue", W(BRD, .96), "Big, wide feet! With two toes that spread apart.", part=4, tag="quiz 1: big feet", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[BIG(960, 690, .95, "bw", (960, 900, 1.0))], fx=SPREAD("w:spread", "bw", 2) + [PULSE("w:Big,", "#{p}bw", 1.1)],
      words=[("w:Big,", "BIG FEET!", .5, .2, 1.1, "sun", (.5, .31), 1.0)]),
    S("paper", BRDQ, "What helps camel feet on the hot sand? Shoes, or tough pads?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ),
      props=[prop("sh2", A.shoe, 620, 700, 1.4, p=(780, 780, .8)), SOLE(1320, 680, .9, "sq2", (1240, 780, .58))],
      fx=[("signs", "w:Shoes,", ["SHOES", "TOUGH PADS"], 1, "wait:2.0"), DRIFTX(0.1, "#{p}sq2_w", -60), SLIDE("#{p}sh2_w", -160)]),
    S("paper_blue", W(BRD, .96), "Tough pads! Big, leathery pads under each foot.", part=4, tag="quiz 2: tough pads", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[SOLE(960, 660, .98, "st", (960, 860, .9))], fx=[SHOW("w:Tough", "#{p}st-heat", "heat lines rise from the sand"), WAVE("w:Tough", "#{p}st-heat", 3.0), PULSE("w:leathery", "#{p}st", 1.08)],
      words=[("w:Tough", "TOUGH PADS!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("paper_pink", QU(MBRD, -40), "Where else does a camel have tough pads? On its knees, or on its tail?", part=4, q=True, tag="quiz 3", pause=3.2,
      pcam=(MBRDP[0], MBRDP[1] - 60, round(MBRDP[2] * 1.15)), cam2=Q20(QU(MBRD, -40)),
      actors=MAMAB(), fx=[("signs", "w:knees,", ["KNEES", "TAIL"], 0, "wait:2.0"), ("to", "w:tail?", "#{p}e-tail", {"rotation": 10, "svgOrigin": "-232 -340", "duration": .4, "yoyo": True, "repeat": 3}, "Mama's tail swishes"),
                          ("to", 0.1, "#{p}e_w", {"x": "-=40", "duration": 9, "ease": "none"}, "Mama drifts a little")]),
    S("cactusspot", CSS, "On its knees! So it can lie down on the hot sand.", part=4, tag="quiz 3: knees", pcam=CSSP, cam2=W(CSS, 1.08), pcam2=W(CSSP, 1.06),
      props=[LIEMOUND()], fx=[("to", "w:lie", "#{p}sandy", {"y": LIEY, "duration": 1.0, "ease": "power2.inOut"}, "Sandy lies down"), ("face", "w:sand.", "sandy", "happy")],
      words=[("w:knees!", "KNEES!", .3, .3, 1.1, "sun", (.5, .34), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Big, wide feet, tough pads, and pads on the knees. You found out why camels have big, wide feet!", part=4, tag="recap",
      pcam=(960, 760, 2000), cam2=(960, 610, 1980), actors=[("e", "camel", 1420, 860, .52)],
      props=[BIG(420, 640, .66, "r1", (960, 560, .5)), SOLE(900, 640, .66, "r2", (960, 900, .5)), prop("r3", A09.knee_pad, 1420, 860, .52, p=(1420, 860, .52)), prop("r4", A09.ring, 1420 + round(166 * .52), 860 - round(130 * .52), .52, True, p=(1420 + round(166 * .52), 860 - round(130 * .52), .52))],
      fx=[PULSE("w:feet,", "#{p}r1_w", 1.12), PULSE("w:pads,", "#{p}r2_w", 1.12), PULSEO("w:knees.", "#{p}r3", 1.4, 2), ("show", "w:knees.", "r4"), PULSE("w:found", "#{p}r1_w", 1.06)],
      words=[("w:feet,", "1", .22, .22, 1.0, "sun", (.22, .28), .8), ("w:pads,", "2", .45, .22, 1.0, "sun", (.22, .45), .8), ("w:knees.", "3", .78, .22, 1.0, "sun", (.22, .62), .8)]),
    S("hotdunes", HDW, "Thank you, Sandy! Have a happy, sandy day!", part=4, tag="goodbye Sandy", pcam=HDWP, cam2=W(HDW, 1.08),
      fx=[("face", 0.02, "sandy", "happy"), ("face", 0.02, "mama", "happy"), NOD("w:Thank"), ("nod", "w:Sandy!", "mama"), KICK("w:happy,", "fl")],
      words=[("w:sandy", "SANDY DAY!", .36, .3, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the mystery object itself, large, with the question band; a plain cut into the part
SHORTS = [
    {"id": "zc_ep35_short1", "title": "Why Don't Camels Sink in the Sand?", "band": ("WHY DON'T", "THEY SINK?"), "thumb_text": "TWO TOES!", "part": 1,
     "extra_first": [S("paper", (960, 620, 1100), "Why don't camels sink in the sand?", part=1, q=True, tag="hook: why no sinking?", pcam=(960, 860, 1150), pcam2=(960, 860, 1250), cam2=(960, 620, 1200),
                       props=[BIG(960, 620, 1.0, "bh", (960, 900, .85))], fx=SPREAD(0.5, "bh", 2),
                       words=[("w:sink", "?", .8, .24, 1.8, "sun", (.82, .36), 1.5)])]},
    {"id": "zc_ep35_short2", "title": "How Do Camels Walk on Hot Sand?", "band": ("HOW DO CAMELS", "HOT SAND?"), "thumb_text": "TOUGH PADS!", "part": 2,
     "extra_first": [S("paper", (960, 620, 1100), "How do camels walk on hot sand?", part=2, q=True, tag="hook: walk on hot sand?", pcam=(960, 860, 1150), pcam2=(960, 860, 1250), cam2=(960, 620, 1200),
                       props=[SOLE(960, 620, .95, "sh0", (960, 880, .8))], fx=[SHOW(0.4, "#{p}sh0-heat", "heat lines rise"), WAVE(0.4, "#{p}sh0-heat", 3.0), PULSE(1.4, "#{p}sh0", 1.06)],
                       words=[("w:hot", "?", .8, .24, 1.8, "sun", (.82, .36), 1.5)])]},
    {"id": "zc_ep35_short3", "title": "Why Do Camels Have Knee Pads?", "band": ("WHY DO CAMELS", "KNEE PADS?"), "thumb_text": "REST TIME!", "part": 3,
     "extra_first": [S("paper_pink", (1180, 820, 900), "Why do camels have knee pads?", part=3, q=True, tag="hook: why knee pads?", pcam=(1180, 760, 1000), pcam2=(1180, 760, 1100), cam2=(1180, 820, 1000),
                       actors=MAMAB(), props=[KNEE("kh"), RINGK("rh")], fx=[("show", 0.4, "rh"), PULSEO(0.8, "#{p}kh", 1.3, 2)],
                       words=[("w:knee", "?", .8, .3, 1.8, "sun", (.82, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep35": {"place": "sandflat", "cam": (960, 930, 1250), "props": [(lambda q: A.bigprint(q, False).replace("#a8783a", "#6e4526").replace("#c99a52", "#a8743e"), 760, 1030, .95), (lambda q: A.birdprint(q, False).replace("#a8783a", "#6e4526"), 1330, 1060, 1.3)],
                "words": [("NO SINKING!", 960, 170, 170, "sun")]},
    "zc_ep35_short1": {"place": "paper", "cam": (960, 660, 1000), "props": [(A.bigprint, 960, 660, .8)], "words": [("TWO TOES!", 540, 1640, 190, "sun")]},
    "zc_ep35_short2": {"place": "paper_blue", "cam": (960, 660, 1000), "props": [(lambda q: A.sole(q).replace(f'id="{q}-heat" opacity="0"', f'id="{q}-heat" opacity="1"'), 960, 660, .8)],
                       "words": [("TOUGH PADS!", 540, 1640, 160, "sun")]},
    "zc_ep35_short3": {"place": "paper_pink", "cam": (1120, 760, 1000), "actors": [("camel", 960, 960, .8, False, "")],
                       "props": [(A09.knee_pad, 960, 960, .8), (A09.ring, 960 + round(166 * .8), 960 - round(130 * .8), .8)], "words": [("REST TIME!", 540, 1640, 170, "sun")]},
}
