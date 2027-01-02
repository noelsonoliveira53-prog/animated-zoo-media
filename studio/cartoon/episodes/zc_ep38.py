"""zc_ep38: "Why Do Toucans Have Such Big Beaks?" - a cartoon fact lesson (2D, Jungle week: Tiko the toucan and Mango the spider monkey;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise and the animal DOING the title's thing (IMPROVE Dec 7): Tiko the toucan reaches his
big beak far out to a thin twig and picks a red berry: "Why does a toucan have such a big, big beak? Look! He reaches way out, and picks a
berry!", answer signs inside the first 15 s. Milo says his name once after the hook; the main intro right after the hook and again as the last
four shots, both entering on a cut (IMPROVE Dec 7); no iris in the lesson's own shots (IMPROVE Dec 6); Milo's like-and-subscribe goodbye right
before the closing intro, the goodbye before it without "Bye-bye". Three parts, each cut whole into one Short:
1. big but light: a toucan's beak looks heavy but is light; inside it is full of tiny air pockets, like foam; it is made of the same stuff as
   your fingernails,
2. the long reach: toucans eat mostly fruit; the berries hang on twigs too thin to hold him, so he stays on the strong branch and reaches out
   with his long beak,
3. cooling down and bedtime: the big beak helps him cool down on a hot day; at bedtime he turns his head and lays his beak on his back,
   under a wing, and flips his tail up over it.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 9 2026, about 1:45-1:50 PM ET (pages read by the session's page reader after a web search returned the URLs, all
nine loaded fully; quoted verbatim, each under 125 characters):
 [PBS]  PBS Nature, Toucan fact sheet (pbs.org/wnet/nature/blog/toucan-fact-sheet; a stored copy of Nov 28): "their beaks are light and hollow,
   aside from a network of bony fibers";  "It is made of keratin, like human hair and fingernails.";  "They use their beak to reach food far out on
   branches or deep into tree cavities.";  "Toucans are primarily frugivores, meaning they feed mostly on raw fruits".
 [SDZ]  San Diego Zoo Wildlife Alliance, Toucan (animals.sandiegozoo.org/node/129): "is hollow except for a network of bony fibers";  "It is made of
   keratin, the same thing our hair and fingernails are made of.";  "allows the toucan to reach food way out at the ends of branches that are not
   strong enough to hold the bird itself";  "the toucan turns its head backward and settles its bill down upon its back, tucked under a wing.";
   "It then flips its tail straight up and over its head."
 [SDZL] SDZWA Library, Toco toucan fact sheet (ielc.libguides.com/sdzg/factsheets/toco-toucan): "Blood vessels in large bill help the Toco Toucan
   cool down".
 [BFZ]  Brookfield Zoo, Toco toucan (brookfieldzoo.org/tocotoucan): "The toco toucan's bill looks quite heavy, but it's actually quite light.";
   "The inside is filled with air pockets, like foam";  "The toucan also uses its long beak to reach food sources that birds with shorter beaks
   cannot.";  "acts like a radiator to control the toucan's body temperature."
 [NG]   National Geographic, Toco toucan (nationalgeographic.com/animals/birds/facts/toco-toucan): "It's a lightweight honeycomb of keratin";
   "The birds use them to reach fruit on branches that are too small to support their weight.";  "allowing the bird to use it as a way to
   distribute heat away from its body."
 [SW]   SeaWorld, Keel-billed toucan: "The toucan's beak appears quite heavy, but is actually light.";  "When toucans sleep, they turn their head so
   that their long bill rests on their back";  "their tail is folded over their head.";  "These birds feed primarily on fruit".
 [CZ]   Cincinnati Zoo, Keel-billed toucan: the same three sentences as SeaWorld (light; the bill rests on the back; the tail folded over the head).
 [SFZ]  San Francisco Zoo, Toco toucan: "The bill is lightweight and made up of keratin – the same material in human fingernails and hair.";
   "They feed primarily on fruit".
 Said as: the beak looks heavy but is light [BFZ, SW, CZ, NG, SFZ]; inside, it is full of tiny air pockets, like foam [BFZ; NG "honeycomb", PBS and
 SDZ "hollow"]; it is made of the same stuff as your fingernails [PBS, SDZ, SFZ]; toucans eat mostly fruit [PBS, SFZ, SW]; a twig too thin to hold
 him [SDZ, NG]; he reaches the berries far out with his long beak [PBS, SDZ, NG, BFZ]; the big beak helps him cool down, letting heat out of his
 body [SDZL, NG, BFZ]; at bedtime he turns his head and lays his beak on his back, tucked under his wing, then flips his tail up over it [SDZ, SW, CZ].
 Read but NOT said: that a toucan tosses its food up and catches it (the premise in build_plan.py: no page read today says it; the San Diego page
 says only that pairs toss fruit to each other in courtship, Woodland Park that toucans catch berries their keepers toss: line taken out), the
 word "keratin", bony fibers and thin rods of bone, what else toucans eat (insects, eggs, nestlings, lizards: not for this age), courtship and
 attracting mates, numbers. The toucan's body colours are art_za_ep37's rig as drawn (IMPROVE Dec 7: drawn from general knowledge, not read at a
 source); this lesson names no body colour, only "big" and "bright" for the beak (SDZ, NG: "large, colorful bills").
 Kid safety: nobody is hurt, lost, scared or stuck; the twig is "too thin to hold him", so he stays on the strong branch (nobody falls, nothing
 breaks). Copy-me moves on the spot: wiggle your fingers, reach out your arm, fan yourself, lay your head down. Tiko is a boy, Mango a girl.
 Spelling "color", "favorite" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_za_ep37 as A37     # the toucan (Tiko), read only
import art_zc_ep38 as A       # twig, billcut, nailhand, sleeper, zz, airdots
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep37: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in)."""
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


EP = {"id": "zc_ep38", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Toucans Have Such Big Beaks?", "thumb_text": "SO LIGHT?!",
      "description": ("Why do toucans have such big beaks? Look! Tiko the toucan reaches his big beak way out and picks a berry! Find out three "
                      "secrets of a toucan's big beak with Milo the bluebird and Mango the spider monkey: a gentle animal lesson for ages 2-6, "
                      "with answer signs, thinking time, moves to copy and a quiz at the end.\n"
                      "Kids learn that a toucan's beak looks heavy but is light, full of tiny air pockets like foam, and made of the same stuff as "
                      "our fingernails; that toucans eat mostly fruit and reach far out with their long beaks to berries on twigs too thin to "
                      "hold them; and that the big beak helps a toucan cool down on a hot day, and at bedtime a toucan lays its beak on its back, "
                      "tucked under a wing.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPBS Nature (Toucan fact sheet); San Diego Zoo Wildlife Alliance (Toucan; Library: Toco toucan "
                      "fact sheet); Brookfield Zoo (Toco toucan); National Geographic (Toco toucan); SeaWorld (Keel-billed toucan); Cincinnati Zoo "
                      "(Keel-billed toucan); San Francisco Zoo (Toco toucan)."),
      "tags": ["why do toucans have big beaks", "toucan for kids", "toucan facts for kids", "toucan beak", "rainforest birds", "jungle animals for kids",
               "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
BR = 420                                    # the strong branch of the canopy (monkey feet, toucan toes)
TX, TY, TS = 1250, 416, 1.3                 # Tiko on the branch, facing left: head about (1243, 169), bill tip about (915, 174)
TWX, TWY = 1020, 432                        # where the thin twig leaves the branch; its berries hang at about (742-790, 222-262)
MX = 470                                    # Mango sits on the branch at the left
STAGES = {
    "canopy": [("mango", "monkey", MX, BR, .62)],
    "jungle": [("mango", "monkey", 900, 930, .8)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 380, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)


def T(lx, ly, x=TX, y=TY, s=TS): return (round(x + lx * s), round(y + ly * s))       # a point of Tiko (his own units, facing left) in the place


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def TNOD(at, n=2, nm="tc"): return ("to", at, f"#{{p}}{nm}-bill", {"rotation": 10, "svgOrigin": "-40 -190", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tiko nods his beak")
def THOP(at, n=2, nm="tc"): return ("to", at, f"#{{p}}{nm}-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, "Tiko hops")
def TWING(at, n=3, nm="tc"): return ("to", at, f"#{{p}}{nm}-wing", {"rotation": -14, "svgOrigin": "20 -150", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tiko flaps his wing")
def TTAIL(at, n=3, nm="tc"): return ("to", at, f"#{{p}}{nm}-tail", {"rotation": 10, "svgOrigin": "30 -55", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tiko wags his tail")
def REACH(at, nm="tc", d=.45):              # Tiko leans out along the branch and dips his beak to the berries, then back
    return [("to", at, f"#{{p}}{nm}-bird", {"x": -110, "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Tiko reaches out with his long beak"),
            ("to", at, f"#{{p}}{nm}-bill", {"rotation": -12, "svgOrigin": "-40 -190", "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "")]
def PICK(at, k): return ("to", at, f"#{{p}}tw-b{k}", {"opacity": 0, "duration": .15, "delay": .4}, "he picks a berry")
def TSHAKE(at, n=4): return ("to", at, "#{p}tw-tw", {"rotation": 4, "svgOrigin": "0 0", "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, "the thin twig wobbles")
def MTAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def FLOAT(at, sel, d=2.4):      # sel is the prop's wrapper "#{p}<name>_w": show it, and float the drawing INSIDE it (a tween of y on the wrapper itself would move it to y 0)
    return [SHOW(at, sel, "heat rises from the beak"), ("fromto", at, sel[:-2], {"y": 0, "opacity": 1}, {"y": -50, "opacity": 0, "duration": d, "ease": "sine.out"}, "heat floats up and away")]


# ------------------------------------------------------------------ props
TC = lambda nm="tc", x=TX, y=TY, s=TS, hid=False, p=None: prop(nm, A37.toucan, x, y, s, hid, p=p or (x, y, s))
TWIG = lambda nm="tw": prop(nm, A.twig, TWX, TWY, 1.0, p=(TWX, TWY, 1.0))
TREE = lambda: [TWIG(), TC()]                                 # the twig first: Tiko is drawn in front of it
SUN = lambda nm="sn": prop(nm, art3.hot_sun, 1640, 190, .7, p=(1640, 190, .7))
HEAT = lambda: [prop("h1", art3.heat, T(-150, -222)[0], T(-150, -222)[1], .75, True, p=(T(-150, -222)[0], T(-150, -222)[1], .75)),
                prop("h2", art3.heat, T(-70, -230)[0], T(-70, -230)[1], .7, True, p=(T(-70, -230)[0], T(-70, -230)[1], .7))]
BC = (960, 560, 1.0); BCP = (960, 760, 1.0)                   # the cut-open beak alone on a board
BCL = (660, 520, .72); BCLP = (960, 520, .85)                  # the cut-open beak beside the hand
NH = (1380, 860, .9); NHP = (960, 1150, .62)                  # the hand
SL = (900, 800, 1.0); SLP = (960, 820, 1.15)                  # the sleeping toucan card
BILLCUT = lambda: prop("bc", A.billcut, *BC, p=BCP)

# cameras (16:9: (x, y, width); 9:16: (x, y, height))
HOOK = (1000, 250, 1000); HOOKP = (1010, 300, 1150)                              # the long beak and the berries on the thin twig
TA = (1160, 300, 1100); TAP = (1150, 330, 1150)                                  # Tiko whole on the branch
TT = (1020, 300, 1200); TTP = (1010, 320, 1350)                                  # Tiko and the twig
TH = (1110, 200, 800); THP = (1140, 250, 960)                                    # Tiko's head and beak
WV_ = (900, 330, 2300)
TAQ = (1150, 190, 1420); TTQ = (1010, 220, 1450); THQ = (1140, 180, 1050)          # 9:16 for questions: the head below the answer signs                                                           # 9:16: Mango and Tiko on the branch
BRD = (960, 600, 1800); BRDP = (960, 640, 1900)                                  # a picture board
JM = C("jungle", "mango", "body", 1100, 0, -60); JMP = WV("jungle", ["mango"], floor=.64, top=.36, pad=.12)   # Mango on the jungle floor


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Tiko reaches his big beak far out and picks a berry)
    S("canopy", HOOK, "Why does a toucan have such a big, big beak? Look! He reaches way out, and picks a berry!", q=True, tag="hook: the big beak",
      pcam=HOOKP, cam2=W(HOOK, .92), pcam2=W(HOOKP, .94), hide=["mango"], props=TREE(),
      fx=[TNOD(0.2, 2), TTAIL(0.2, 3), *REACH("w:reaches"), PICK("w:reaches", 0), TSHAKE("w:picks", 3)],
      words=[("w:beak?", "?", .14, .55, 1.6, "sun", (.3, .3), 1.3)]),
    S("canopy", Q20(HOOK), "Is his beak big, or small? What do you think?", q=True, tag="hook: big or small?", pause=3.2, pcam=W(HOOKP, 1.05), cam2=W(Q20(HOOK), 1.2), pcam2=W(HOOKP, 1.2),
      hide=["mango"], props=TREE(), fx=[TNOD(0.2, 3), TTAIL(0.4, 4), ("signs", "w:big,", ["BIG", "SMALL"], 0, "wait:2.0")]),
    S("zoo_eve", say="Big! I'm Milo the bluebird. Let's find out why!", q=True, tag="hook: Milo", fx=[("hop", "w:Big!", "milo"), ("hop", "w:why!", "milo")],
      words=[("w:why!", "WHY?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 7: both intros enter on a cut
    S("paper_blue", BRD, "Meet Tiko the toucan! His big beak has three big secrets. Let's find them!", q=True, tag="meet Tiko", pcam=BRDP,
      props=[TC("tb", 1060, 780, 1.8, p=(1080, 980, 1.35))], fx=[THOP("w:Meet", 2, "tb"), TNOD("w:secrets.", 2, "tb"), TWING("w:find", 3, "tb")],
      words=[("w:three", "1, 2, 3!", .32, .3, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: big but light
    S("canopy", TA, "Here is the first secret. Tiko's beak is very, very big. Look how big it is!", part=1, q=True, tag="secret 1: so big", pcam=TAP, cam2=W(TA, .94), pcam2=W(TAP, .96),
      hide=["mango"], props=[TC()], fx=[TNOD("w:big.", 2), PULSE("w:Look", "#{p}tc-bill", 1.12, 2, "100% 50%"), TTAIL("w:Here", 3)],
      words=[("w:big.", "BIG!", .34, .52, 1.0, "sun", (.3, .64), .9)]),
    S("canopy", Q20(TA), "Hmm. Is his big beak heavy, or light? What do you think?", part=1, q=True, tag="question 1a: heavy or light", pause=3.2, pcam=TAQ, cam2=W(Q20(TA), 1.15), pcam2=W(TAQ, 1.06),
      hide=["mango"], props=[TC()], fx=[TNOD(0.2, 3), TTAIL(0.6, 4), ("signs", "w:heavy,", ["HEAVY", "LIGHT"], 1, "wait:2.0")]),
    S("canopy", TH, "Light! It looks heavy, but it is light, light, light!", part=1, tag="it is light", pcam=THP, cam2=W(TH, .92), pcam2=W(THP, .94),
      hide=["mango"], props=[TC()], fx=[TNOD("w:Light!", 2), THOP("w:light,:1", 3), TWING("w:light,:2", 3)],
      words=[("w:light,:1", "LIGHT!", .34, .7, 1.0, "sun", (.5, .66), .9)]),
    S("paper_pink", BRD, "Let's look inside his beak. It is full of tiny air pockets, like foam!", part=1, q=True, tag="inside: air pockets", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("bc", A.billcut, *BC, p=BCP)], fx=[PULSE("w:inside", "#{p}bc", 1.04), PULSE("w:air", "#{p}bc-in", 1.08, 2)],
      words=[("w:air", "AIR!", .32, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", W(BRD, .9), "Let's count some air pockets. One, two, three!", part=1, q=True, tag="count air pockets", pcam=W(BRDP, .92), cam2=W(BRD, .86), pcam2=W(BRDP, .88),
      props=[prop("bc", A.billcut, 960, 470, 1.0, p=(960, 600, 1.0)), prop("ad", A.airdots, 960, 830, 1.0, True, p=(960, 990, 1.0))],
      fx=[SHOW("w:count", "#{p}ad_w", "three air pockets come out"), PULSE("w:One,", "#{p}ad", 1.15), PULSE("w:two,", "#{p}ad", 1.15), PULSE("w:three!", "#{p}ad", 1.15)],
      words=[("w:One,", "1", .457, .66, .8, "sun", (.429, .64), .7), ("w:two,", "2", .5, .66, .8, "sun", (.5, .64), .7), ("w:three!", "3", .543, .66, .8, "sun", (.571, .64), .7)]),
    S("paper", Q20(BRD), "Hmm. What is inside a toucan's beak? Rocks, or air?", part=1, q=True, tag="question 1b: rocks or air", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[BILLCUT()], fx=[PULSE("w:inside", "#{p}bc-in", 1.06), ("signs", "w:Rocks,", ["ROCKS", "AIR"], 1, "wait:2.0")]),
    S("paper", BRD, "Air! Tiny air pockets make his big beak light.", part=1, tag="air makes it light", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[BILLCUT()], fx=[PULSE("w:Air!", "#{p}bc-in", 1.1, 2), PULSE("w:light.", "#{p}bc", 1.06)],
      words=[("w:light.", "LIGHT!", .32, .3, 1.0, "sun", (.5, .3), .9)]),
    S("zoo", say="Hold up your hands, and wiggle your fingers. Wiggle, wiggle!", part=1, q=True, tag="wiggle your fingers", pause=2.8,
      fx=[("hop", "w:Hold", "milo"), ("to", "w:Wiggle,:1", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 7}, "Milo wiggles"), ("hop", "wait:1.2", "milo")],
      words=[("w:Wiggle,:1", "WIGGLE!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("jungle", JM, "Mango holds up her hands, and wiggles her fingers too. Wiggle, wiggle!", part=1, tag="Mango wiggles", pcam=JMP, cam2=W(JM, .94), pcam2=W(JMP, .96),
      fx=[("face", 0.05, "mango", "happy"), ("arm", "w:holds", "mango", "r", -120), ("arm", "w:holds", "mango", "l", -120), ("hop", "w:Wiggle,:1", "mango"), ("hop", "w:Wiggle,:2", "mango"), MTAIL("w:fingers", 5)],
      words=[("w:Wiggle,:1", "WIGGLE!", .8, .5, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", Q20(BRD), "Hmm. Is a toucan's beak made of the same stuff as your fingernails? Yes, or no?", part=1, q=True, tag="question 1x: like fingernails", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[prop("bc", A.billcut, *BCL, p=BCLP), prop("nh", A.nailhand, *NH, p=NHP)], fx=[PULSE("w:beak", "#{p}bc", 1.05), PULSE("w:fingernails?", "#{p}nh", 1.05), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Yes! Look at your fingernails. A toucan's beak is made of the same stuff as your fingernails!", part=1, tag="the same as your nails", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("bc", A.billcut, *BCL, p=BCLP), prop("nh", A.nailhand, *NH, p=NHP)],
      fx=[*[PULSE("w:fingernails.", f"#{{p}}nh-n{k}", 1.3) for k in range(5)], PULSE("w:beak", "#{p}bc", 1.05), PULSE("w:same", "#{p}nh", 1.05), PULSE("w:same", "#{p}bc", 1.05)],
      words=[("w:same", "SAME!", .72, .3, 1.1, "sun", (.75, .55), .8)]),
    S("canopy", WIDE, "Mango looks at Tiko's beak. Wow! So big, and so light!", part=1, tag="Mango looks", pcam=WV_, cam2=W(WIDE, .96), pcam2=W(WV_, .98),
      props=[TC()], fx=[("face", 0.05, "mango", "wow"), ("arm", "w:Wow!", "mango", "r", -100), ("arm", "w:light!", "mango", "r", 0), MTAIL("w:looks", 5), TNOD("w:Wow!", 2)],
      words=[("w:Wow!", "WOW!", .5, .7, 1.0, "sun", (.5, .64), .9)]),
    S("canopy", TA, "Say it with me. A big beak, but light!", part=1, q=True, tag="say it: big but light", pcam=TAP, cam2=W(TA, .96), pcam2=W(TAP, .97),
      hide=["mango"], props=[TC()], fx=[TNOD("w:big", 2), THOP("w:light!", 2)],
      words=[("w:Say", "SAY IT!", .34, .52, 1.1, "sun", (.3, .64), .9)]),
    S("paper", Q20(BRD), "Quick check! Is a toucan's big beak heavy, or light?", part=1, q=True, tag="question 1c", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[TC("tb", 1060, 860, 1.8, p=(1080, 980, 1.35))], fx=[TNOD(0.3, 3, "tb"), ("signs", "w:heavy,", ["HEAVY", "LIGHT"], 1, "wait:2.0")]),
    S("paper", BRD, "Light! Great job, friends!", part=1, tag="great job 1", pcam=BRDP, cam2=W(BRD, .94), pcam2=W(BRDP, .96),
      props=[TC("tb", 1060, 860, 1.8, p=(1080, 980, 1.35))], fx=[THOP("w:Light!", 2, "tb"), TWING("w:Great", 3, "tb")],
      words=[("w:Great", "GREAT!", .32, .2, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the long reach
    S("canopy", TT, "Here is the second secret. Tiko eats mostly fruit. Look at those red berries!", part=2, q=True, tag="secret 2: fruit", pcam=TTP, cam2=W(TT, .92), pcam2=W(TTP, .94),
      hide=["mango"], props=TREE(), fx=[TNOD("w:fruit.", 2), PULSE("w:berries!", "#{p}tw-fr", 1.25, 2)],
      words=[("w:fruit.", "FRUIT!", .18, .58, 1.0, "sun", (.5, .66), .9)]),
    S("canopy", Q20(TT), "Hmm. The berries are on a thin, thin twig. Can Tiko stand on that thin twig? Yes, or no?", part=2, q=True, tag="question 2a: stand on the twig", pause=3.2,
      pcam=TTQ, cam2=W(Q20(TT), 1.15), pcam2=W(TTQ, 1.06), hide=["mango"], props=TREE(), fx=[TSHAKE("w:thin,:1", 4), TNOD("w:stand", 2), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("canopy", W(TT, .94), "No! The twig is too thin to hold him. So Tiko stays on the big, strong branch.", part=2, tag="too thin to hold him", pcam=W(TTP, .96), cam2=W(TT, .88), pcam2=W(TTP, .92),
      hide=["mango"], props=TREE(), fx=[TSHAKE("w:thin", 5), THOP("w:stays", 2), TTAIL("w:strong", 3)],
      words=[("w:thin", "TOO THIN!", .16, .68, .9, "sun", (.5, .66), .8)]),
    S("canopy", HOOK, "Then he reaches out with his long beak, far, far out. Got one!", part=2, tag="he reaches far out", pcam=HOOKP, cam2=W(HOOK, .94), pcam2=W(HOOKP, .96),
      hide=["mango"], props=TREE(), fx=[*REACH("w:far,:1", d=.6), PICK("w:far,:1", 1), TSHAKE("w:Got", 2), TNOD("w:one!", 2)],
      words=[("w:far,:1", "FAR, FAR!", .15, .72, .9, "sun", (.5, .66), .8)]),
    S("canopy", WIDE, "Mango watches. Tiko can reach the berries at the very end of the twig!", part=2, tag="Mango watches the reach", pcam=WV_, cam2=W(WIDE, .96), pcam2=W(WV_, .98),
      props=TREE(), fx=[("face", 0.05, "mango", "wow"), MTAIL("w:watches.", 5), *REACH("w:reach", d=.5), PICK("w:reach", 2), ("hop", "w:end", "mango")],
      words=[("w:end", "THE END!", .5, .7, .9, "sun", (.5, .64), .8)]),
    S("zoo_eve", say="Reach out your arm, far, far away, like a long beak. Reach!", part=2, q=True, tag="reach out your arm", pause=2.8,
      fx=[("hop", "w:Reach:1", "milo"), ("to", "w:far,", "#{p}milo", {"x": "+=40", "duration": .5, "yoyo": True, "repeat": 3}, "Milo leans out"), ("hop", "wait:1.2", "milo")],
      words=[("w:Reach!", "REACH!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("canopy", W(TT, .94), "Let's count the berries he picks. One, two, three! Yum!", part=2, q=True, tag="count the berries", pcam=W(TTP, .96), cam2=W(TT, .88), pcam2=W(TTP, .92),
      hide=["mango"], props=TREE(), fx=[*REACH("w:One,", d=.35), PICK("w:One,", 0), *REACH("w:two,", d=.35), PICK("w:two,", 1), *REACH("w:three!", d=.35), PICK("w:three!", 2), THOP("w:Yum!", 2)],
      words=[("w:One,", "1", .1, .6, 1.0, "sun", (.3, .64), .9), ("w:two,", "2", .18, .6, 1.0, "sun", (.5, .66), .9), ("w:three!", "3", .26, .6, 1.0, "sun", (.7, .66), .9)]),
    S("canopy", Q20(TA), "Hmm. Is a long beak good for reaching far? Yes, or no?", part=2, q=True, tag="question 2b: reaching far", pause=3.2, pcam=TAQ, cam2=W(Q20(TA), 1.15), pcam2=W(TAQ, 1.06),
      hide=["mango"], props=[TC()], fx=[TNOD(0.2, 3), TTAIL(0.6, 4), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy", TT, "Yes! A long beak reaches far, far out, to the fruit.", part=2, tag="a long beak reaches far", pcam=TTP, cam2=W(TT, .94), pcam2=W(TTP, .96),
      hide=["mango"], props=TREE(), fx=[*REACH("w:reaches", d=.5), PICK("w:reaches", 0), PULSE("w:fruit.", "#{p}tw-fr", 1.2)],
      words=[("w:Yes!", "YES!", .18, .58, 1.1, "sun", (.5, .66), .9)]),
    S("paper_blue", Q20(BRD), "Hmm. What do toucans eat the most? Fruit, or leaves?", part=2, q=True, tag="question 2c: fruit or leaves", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[prop("fr", art2.fruit, 640, 640, 1.4, p=(740, 640, 1.1)), prop("lf", art3.leaf, 1280, 640, 1.4, p=(1060, 640, .95))],
      fx=[PULSE("w:Fruit,", "#{p}fr", 1.1), PULSE("w:leaves?", "#{p}lf", 1.1), ("signs", "w:Fruit,", ["FRUIT", "LEAVES"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Fruit! Toucans eat mostly fruit. Yummy!", part=2, tag="mostly fruit", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("fr", art2.fruit, 640, 640, 1.4, p=(740, 640, 1.1)), prop("lf", art3.leaf, 1280, 640, 1.4, p=(1060, 640, .95))],
      fx=[PULSE("w:Fruit!", "#{p}fr", 1.15, 2), HIDE("w:mostly", "#{p}lf_w", "the leaf goes")],
      words=[("w:Yummy!", "YUMMY!", .5, .26, 1.1, "sun", (.5, .3), .9)]),
    S("canopy", TT, "Say it with me. A long beak reaches the fruit!", part=2, q=True, tag="say it: long reach", pcam=TTP, cam2=W(TT, .96), pcam2=W(TTP, .97),
      hide=["mango"], props=TREE(), fx=[*REACH("w:reaches", d=.5), PICK("w:reaches", 1), TNOD("w:fruit!", 2)],
      words=[("w:Say", "SAY IT!", .18, .58, 1.1, "sun", (.5, .66), .9)]),
    S("canopy", Q20(TT), "Quick check! Where does Tiko stand to reach the berries? The big branch, or the thin twig?", part=2, q=True, tag="question 2d", pause=3.2,
      pcam=TTQ, cam2=W(Q20(TT), 1.15), pcam2=W(TTQ, 1.06), hide=["mango"], props=TREE(), fx=[TSHAKE("w:thin", 4), ("signs", "w:big", ["BRANCH", "TWIG"], 0, "wait:2.0")]),
    S("canopy", WIDE, "The big branch! Super, friends!", part=2, tag="super 2", pcam=WV_, cam2=W(WIDE, .94), pcam2=W(WV_, .9),
      props=TREE(), fx=[THOP("w:branch!", 2), ("hop", "w:Super,", "mango"), ("face", 0.05, "mango", "happy"), MTAIL("w:Super,", 4)],
      words=[("w:Super,", "SUPER!", .5, .7, 1.2, "sun", (.5, .64), .9)]),
    # ---------------------------------------------------------------- PART 3: cooling down and bedtime
    S("canopy", TA, "Here is the third secret. It is a hot, sunny day in the jungle. Phew!", part=3, q=True, tag="secret 3: a hot day", pcam=TAP, cam2=W(TA, .9), pcam2=W(TAP, .8),
      hide=["mango"], props=[SUN(), TC()], fx=[("to", 0.1, "#{p}sn-rays", {"rotation": 30, "svgOrigin": "0 0", "duration": 6, "ease": "none"}, "the sun's rays turn"), TWING("w:Phew!", 3)],
      words=[("w:hot,", "HOT!", .34, .52, 1.0, "sun", (.3, .64), .9)]),
    S("canopy", Q20(TA), "Hmm. Can his big beak help Tiko cool down? Yes, or no?", part=3, q=True, tag="question 3a: cool down", pause=3.2, pcam=TAQ, cam2=W(Q20(TA), 1.15), pcam2=W(TAQ, 1.06),
      hide=["mango"], props=[SUN(), TC()], fx=[TNOD(0.2, 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("canopy", TH, "Yes! His big beak lets heat out of his body, so he can cool down.", part=3, tag="the beak lets heat out", pcam=THP, cam2=W(TH, .92), pcam2=W(THP, .94),
      hide=["mango"], props=[TC(), *HEAT()], fx=[*FLOAT("w:heat", "#{p}h1_w"), *FLOAT("w:body,", "#{p}h2_w"), *FLOAT("w:cool", "#{p}h1_w"), TNOD("w:Yes!", 2)],
      words=[("w:cool", "COOL!", .34, .7, 1.0, "sun", (.5, .66), .9)]),
    S("zoo", say="Fan yourself, like this. Phew! Nice and cool!", part=3, q=True, tag="fan yourself", pause=2.8,
      fx=[("hop", "w:Fan", "milo"), ("to", "w:like", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .25, "yoyo": True, "repeat": 5}, "Milo fans himself"), ("hop", "wait:1.2", "milo")],
      words=[("w:Phew!", "PHEW!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("canopy", WIDE, "Mango fans herself too. Ahh, nice and cool!", part=3, tag="Mango fans herself", pcam=WV_, cam2=W(WIDE, .96), pcam2=W(WV_, .98),
      props=[SUN(), TC()], fx=[("face", 0.05, "mango", "happy"), ("arm", "w:fans", "mango", "r", -90), ("arm", "w:herself", "mango", "r", -30), ("arm", "w:too.", "mango", "r", -90),
                              ("arm", "w:Ahh,", "mango", "r", 0), TWING("w:cool!", 3)],
      words=[("w:Ahh,", "AHH!", .5, .7, 1.0, "sun", (.5, .64), .9)]),
    S("paper_pink", BRD, "And at bedtime, Tiko turns his head around, and lays his big beak on his back.", part=3, q=True, tag="bedtime: beak on his back", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("sl", A.sleeper, *SL, p=SLP)], fx=[PULSE("w:bedtime,", "#{p}sl", 1.04), PULSE("w:back.", "#{p}sl", 1.06)],
      words=[("w:bedtime,", "BEDTIME!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", Q20(BRD), "Hmm. Where does Tiko put his beak to sleep? On his back, or in the water?", part=3, q=True, tag="question 3b: where to sleep", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[prop("sl", A.sleeper, *SL, p=SLP)], fx=[PULSE("w:sleep?", "#{p}sl", 1.04), ("signs", "w:back,", ["BACK", "WATER"], 0, "wait:2.0")]),
    S("paper_pink", W(BRD, .94), "On his back, tucked under his wing! Then he flips his tail up over it. Night night!", part=3, tag="tucked in, tail over", pcam=W(BRDP, .96), cam2=W(BRD, .9), pcam2=W(BRDP, .92),
      props=[prop("sl", A.sleeper, *SL, p=SLP), prop("zz", A.zz, 1180, 520, 1.0, True, p=(1250, 420, 1.0))],
      fx=[PULSE("w:wing!", "#{p}sl", 1.05), PULSE("w:tail", "#{p}sl", 1.05), SHOW("w:Night:1", "#{p}zz_w", "sleepy z's")],
      words=[("w:Night:1", "NIGHT NIGHT!", .36, .24, .9, "sun", (.5, .3), .7)]),
    S("paper_pink", W(BRD, .9), "Let's count Tiko's sleepy z's. One, two, three!", part=3, q=True, tag="count the z's", pcam=W(BRDP, .92), cam2=W(BRD, .86), pcam2=W(BRDP, .88),
      props=[prop("sl", A.sleeper, *SL, p=SLP), prop("zz", A.zz, 1180, 520, 1.0, p=(1250, 420, 1.0))],
      fx=[PULSE("w:One,", "#{p}zz", 1.2), PULSE("w:two,", "#{p}zz", 1.2), PULSE("w:three!", "#{p}zz", 1.2)],
      words=[("w:One,", "1", .7, .43, .8, "sun", (.18, .36), .9), ("w:two,", "2", .733, .34, .8, "sun", (.18, .44), .9), ("w:three!", "3", .771, .26, .8, "sun", (.18, .52), .9)]),
    S("jungle", JM, "Mango is sleepy too. She yawns, and rests her head. Shh!", part=3, tag="Mango is sleepy", pcam=JMP, cam2=W(JM, .94), pcam2=W(JMP, .96),
      fx=[("face", 0.05, "mango", "sleepy"), MTAIL("w:yawns,", 3), ("to", "w:rests", "#{p}mango", {"rotation": 6, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 1}, "Mango rests her head")],
      words=[("w:Shh!", "SHH!", .7, .3, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say="Lay your head down, like Tiko. Shh. Night night!", part=3, q=True, tag="lay your head down", pause=2.8,
      fx=[("hop", "w:Lay", "milo"), ("to", "w:down,", "#{p}milo", {"rotation": 14, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 1}, "Milo lays his head down"), ("hop", "wait:1.2", "milo")],
      words=[("w:Shh.", "SHH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("canopy", TA, "Good morning, Tiko! Say it with me. A big beak helps me cool down!", part=3, q=True, tag="say it: cool down", pcam=TAP, cam2=W(TA, .96), pcam2=W(TAP, .97),
      hide=["mango"], props=[TC()], fx=[THOP("w:morning,", 2), TWING("w:Say", 3), TNOD("w:cool", 2)],
      words=[("w:Say", "SAY IT!", .34, .52, 1.1, "sun", (.3, .64), .9)]),
    S("canopy", Q20(TH), "Quick check! What helps Tiko cool down on a hot day? His big beak, or his feet?", part=3, q=True, tag="question 3c", pause=3.2, pcam=THQ, cam2=W(Q20(TH), 1.15), pcam2=W(THQ, 1.06),
      hide=["mango"], props=[TC(), SUN()], fx=[TNOD(0.2, 3), ("signs", "w:beak,", ["BEAK", "FEET"], 0, "wait:2.0")]),
    S("canopy", TH, "His big beak! You remembered! Hooray for Tiko!", part=3, tag="you remembered", pcam=THP, cam2=W(TH, .94), pcam2=W(THP, .95),
      hide=["mango"], props=[TC(), *HEAT()], fx=[*FLOAT("w:beak!", "#{p}h1_w"), *FLOAT("w:beak!", "#{p}h2_w"), THOP("w:Hooray", 2), TWING("w:Hooray", 3)],
      words=[("w:remembered!", "YES!", .34, .7, 1.3, "sun", (.5, .62), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "A light beak, a long reach, and a cool beak! Now it is quiz time!", part=4, tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", Q20(BRD), "Is a toucan's big beak heavy, or light?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15),
      props=[BILLCUT()], fx=[PULSE("w:beak", "#{p}bc", 1.04), ("signs", "w:heavy,", ["HEAVY", "LIGHT"], 1, "wait:2.0")]),
    S("paper", BRD, "Light! Full of tiny air pockets!", part=4, tag="quiz 1: light", pcam=BRDP, cam2=W(BRD, .96), props=[BILLCUT()],
      fx=[PULSE("w:air", "#{p}bc-in", 1.1, 2)], words=[("w:Light!", "LIGHT!", .7, .26, 1.0, "sun", (.5, .3), .9)]),
    S("canopy", Q20(TT), "How does Tiko reach the berries? With his long beak, or his tail?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=TTQ, cam2=W(Q20(TT), 1.15),
      hide=["mango"], props=TREE(), fx=[TNOD(0.2, 3), TTAIL(0.6, 4), ("signs", "w:beak,", ["BEAK", "TAIL"], 0, "wait:2.0")]),
    S("canopy", HOOK, "With his long beak! Got one!", part=4, tag="quiz 2: the beak", pcam=HOOKP, cam2=W(HOOK, .94), hide=["mango"], props=TREE(),
      fx=[*REACH("w:long", d=.5), PICK("w:long", 0), TNOD("w:Got", 2)], words=[("w:beak!", "BEAK!", .15, .72, 1.0, "sun", (.5, .66), .9)]),
    S("paper_pink", Q20(BRD), "Where does a toucan put its beak at bedtime? On its back, or on the ground?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15),
      props=[prop("sl", A.sleeper, *SL, p=SLP)], fx=[PULSE("w:bedtime?", "#{p}sl", 1.04), ("signs", "w:back,", ["BACK", "GROUND"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "On its back! Night night!", part=4, tag="quiz 3: on its back", pcam=BRDP, cam2=W(BRD, .96),
      props=[prop("sl", A.sleeper, *SL, p=SLP), prop("zz", A.zz, 1180, 520, 1.0, True, p=(1250, 420, 1.0))], fx=[PULSE("w:back!", "#{p}sl", 1.06), SHOW("w:Night", "#{p}zz_w", "sleepy z's")],
      words=[("w:back!", "BACK!", .36, .24, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "A light beak full of air, a long beak to reach the fruit, and a beak that helps him cool down. Now you know why!", part=4, tag="recap",
      pcam=(960, 700, 2500), cam2=(960, 620, 1700),
      props=[prop("r1", A.billcut, 520, 560, .5, True, p=(960, 160, .6)), prop("r2", A.twig, 1130, 760, 1.0, True, p=(1090, 840, 1.0)), prop("r3", art3.hot_sun, 1500, 520, .8, True, p=(960, 1260, .7))],
      fx=[SHOW("w:light", "#{p}r1_w", "the light beak comes in"), PULSE("w:air,", "#{p}r1", 1.1), SHOW("w:long", "#{p}r2_w", "the twig comes in"), PULSE("w:fruit,", "#{p}r2-fr", 1.25),
          SHOW("w:helps", "#{p}r3_w", "the sun comes in"), PULSE("w:cool", "#{p}r3", 1.1)],      # render 1 lost pace_check here (8.8 s: three small pulses on one board): the pictures come in one by one
      words=[("w:air,", "1", .27, .74, 1.0, "sun", (.18, .2), .9), ("w:fruit,", "2", .52, .74, 1.0, "sun", (.18, .5), .9), ("w:cool", "3", .78, .74, 1.0, "sun", (.18, .78), .9)]),
    S("canopy", WIDE, "Thank you, Tiko and Mango! See you next time in the jungle!", part=4, tag="goodbye friends", pcam=WV_, cam2=W(WIDE, .96),
      props=[TC()], fx=[THOP("w:Tiko", 2), ("arm", "w:Mango!", "mango", "r", -110), ("arm", "w:next", "mango", "r", 0), ("face", 0.02, "mango", "happy"), TWING("w:See", 3)],
      words=[("w:See", "SEE YOU!", .5, .7, 1.0, "sun", (.5, .64), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep38_short1", "title": "Is a Toucan's Big Beak Heavy?", "band": ("IS THE BEAK", "HEAVY?"), "thumb_text": "AIR INSIDE!", "part": 1,
     "extra_first": [S("canopy", (1060, 210, 760), "Is a toucan's big beak heavy? It looks heavy! Let's find out!", part=1, q=True, tag="hook: heavy?",
                       pcam=(1130, 260, 880), pcam2=(1130, 260, 840), cam2=(1060, 210, 700), hide=["mango"], props=[TC()],
                       fx=[TNOD(0.2, 3), PULSE("w:heavy!", "#{p}tc-bill", 1.1, 2, "100% 50%")],
                       words=[("w:heavy?", "?", .3, .62, 1.8, "sun", (.5, .62), 1.5)])]},
    {"id": "zc_ep38_short2", "title": "How Does a Toucan Reach the Berries?", "band": ("HOW DOES IT", "REACH?"), "thumb_text": "SO FAR!", "part": 2,
     "extra_first": [S("canopy", (880, 230, 700), "How does a toucan reach the berries on a thin, thin twig? Watch!", part=2, q=True, tag="hook: the far berries",
                       pcam=(900, 260, 800), pcam2=(900, 260, 760), cam2=(880, 230, 650), hide=["mango"], props=TREE(),
                       fx=[PULSE("w:berries", "#{p}tw-fr", 1.25, 2), TSHAKE("w:thin,", 4), *REACH("w:Watch!", d=.5), PICK("w:Watch!", 0)],
                       words=[("w:twig?", "?", .7, .3, 1.8, "sun", (.3, .62), 1.5)])]},
    {"id": "zc_ep38_short3", "title": "How Does a Toucan Cool Down?", "band": ("HOW DOES IT", "COOL DOWN?"), "thumb_text": "PHEW!", "part": 3,
     "extra_first": [S("canopy", (1060, 210, 760), "How does a toucan cool down on a hot, hot day? His big beak can help!", part=3, q=True, tag="hook: cool down",
                       pcam=(1130, 180, 1000), pcam2=(1130, 180, 960), cam2=(1060, 210, 700), hide=["mango"], props=[TC(), *HEAT()],
                       fx=[*FLOAT("w:cool", "#{p}h1_w"), *FLOAT("w:hot,:1", "#{p}h2_w"), *FLOAT("w:beak", "#{p}h1_w"), TNOD("w:help!", 2)],
                       words=[("w:day?", "?", .3, .62, 1.8, "sun", (.5, .62), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep38": {"place": "canopy", "cam": (1000, 240, 1000), "props": [(A.twig, TWX, TWY, 1.0), (A37.toucan, TX, TY, TS)],
                "words": [("SO LIGHT?!", 560, 960, 190, "sun")]},
    "zc_ep38_short1": {"place": "paper_pink", "cam": (960, 760, 1500), "props": [(A.billcut, 960, 700, 1.0)], "words": [("AIR INSIDE!", 540, 1640, 170, "sun")]},
    "zc_ep38_short2": {"place": "canopy", "cam": (1010, 260, 1150), "props": [(A.twig, TWX, TWY, 1.0), (A37.toucan, TX, TY, TS)], "words": [("SO FAR!", 540, 1640, 190, "sun")]},
    "zc_ep38_short3": {"place": "canopy", "cam": (1110, 230, 980), "props": [(art3.hot_sun, 1640, 190, .7), (A37.toucan, TX, TY, TS), (art3.heat, *T(-150, -230), .5)],
                       "words": [("PHEW!", 540, 1640, 190, "sun")]},
}
