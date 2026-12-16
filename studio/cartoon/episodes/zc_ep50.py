"""zc_ep50: "What Does a Pig Do With Its Snout?" - a cartoon fact lesson (2D, Farm week: Clover the lamb and Rosie the pig), told by FLOW
(docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz
of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its
three Shorts", and the 3D music-and-sync process ("beat").

The story: one morning on the farm, nose first. Cold open on the promise: a pink snout pushing into the ground, soil flying. Milo says his
name, the main intro. Part 1 (sunrise by the fence): Clover hears a snuffly sound; a pig walks along with her nose down by the grass: Rosie,
looking for breakfast; she is not even looking where she goes: pigs do not see very well, but they have a great sense of smell, no animal on
the farm smells better; her nostrils are right on the end of her snout; Clover tries and smells only flowers; Rosie smells something yummy
UNDER the ground, and she will get it out with her snout. Part 2 (the digging): the farm track is hard and dry (too hard to dig); behind the
barn the soil is soft: she digs with her snout: rooting; the snout's flat, round disc, strong and bendy; the snout is very good at feeling
things; a little soil lands on Clover's nose (she giggles); a worm pops up (not what she smelled); the smell is stronger under the apple
tree. Part 3 (under the apple tree): fallen leaves are in the way, her nose smells right through them; she pushes them aside and roots; out
comes a big, sweet root; pigs like to eat roots and vegetables; Clover: a nose for sniffing and a shovel for digging; callback: sniff,
snuffle, snort, like this morning. Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Rosie speaks with Penny the hen's voice setting (af_sarah, za_ep30), Clover with her own (za_ep45). Nobody is hurt, lost, scared or alone:
the soil on Clover's nose is a giggle, the worm is said hello to and wriggles back down.

FACTS, read at the source on Dec 16 2026, about 1:50 PM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters):
 [NGK]  National Geographic Kids, Pig: "The pig uses the snout to search, or root, for food."; "Pigs have poor eyesight, but a great sense of
        smell."; "The pig's nostrils are on its leathery snout, which is very sensitive to touch."; "In the wild, pigs eat everything from
        leaves, roots, and fruit to rodents and small reptiles."
 [ALM]  The Old Farmer's Almanac, The Perks of Pigs (Jun 13 2025): "No barnyard animal has a better sense of smell"; "The large round disk of
        cartilage at the tip of the snout"; "which gives it extra flexibility and strength for rooting in the ground."; "Pigs primarily like
        to dine on roots and vegetables".
 [FP]   FOUR PAWS UK, 10 facts about pigs (Apr 9 2019): "Pigs use their snout mainly to dig in the soil and search for food."; "The highest
        density of tactile receptors is found in the pig's snout."
 [CF]   Countryfile.com, woolly pigs (Oct 8 2025): "a combination of flexible cartilage and powerful muscle"; "the strength to turn over and
        root through the soil."; "it's unbeatable for foraging and digging for food."
 [FHO]  FarmHealthOnline, Pig Behaviour: "or the flat disc of cartilage at the end of the pig's snout"; "use rooting behaviour as a tool for
        finding food".
 [SWX]  swine.extension.org, Why do pigs root into their surroundings?: "Pigs will root in the soil, if given the opportunity."; "rut around
        in the soil looking for something to eat".
 [R4H]  Rutgers 4-H, Don't Root For That (Apr 30 2019): "use their snout to loosen up the dirt".
 Said as: pigs dig in the soil with their snouts to search for food, and this digging is called rooting [NGK, FP, SWX, FHO, R4H]; pigs do not
 see very well, but they have a great sense of smell [NGK]; no animal on the farm can smell better than a pig [ALM "No barnyard animal has a
 better sense of smell"]; a pig's nostrils are on its snout [NGK]; at the end of the snout is a flat, round disc, strong and bendy, just right
 for digging [ALM, FHO, CF]; a pig's snout is very good at feeling things [NGK "very sensitive to touch", FP]; pigs like to eat roots and
 vegetables [ALM; NGK "leaves, roots, and fruit"].
 Read but NOT said: "2000 times" a human's nose (FP: "for certain smells"; CF: "It's thought"), smelling "25 feet underground", truffles, iron
 in the soil, cooling down in the dug soil, tusks, worms and small animals as food.
 Not facts, said as what happens in THIS story: the hard, dry track, the soft soil behind the barn, the soil on Clover's nose, the worm that
 wriggles back down, the fallen leaves, the root that Rosie smelled (a story's root, not a claim about any one kind of root).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep16, art_za_ep18, art_za_ep20, art_za_ep30, art_za_ep55    # the lamb's kit points; "farm_dawn", "puddletrack", "nook" (read only)
import art_zc_ep50 as A                                                    # Rosie the pig (a rig), the snout board, soil, pile, hard ground, worm, root, leaves
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47/49's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the
    END camera and never above .3 of the 9:16 height, under the two-line title band)."""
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


EP = {"id": "zc_ep50", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "rosie": {"voice": "af_sarah", "speed": .86, "gain": .95}},
      "title": "What Does a Pig Do With Its Snout?", "thumb_text": "SNIFF!", "series": "Animal Facts with Milo",
      "description": ("What does a pig do with its snout? A pink nose pushes into the ground, and soil flies everywhere... what is it doing? "
                      "Spend one sunny morning on the farm with Milo the bluebird, Clover the lamb and Rosie the pig, nose first: a gentle "
                      "animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that pigs dig in the soil with their snouts to search for food, and that this digging is called rooting; "
                      "that pigs do not see very well, but have a great sense of smell; that a pig's nostrils are on its snout; that the end "
                      "of the snout is a flat, round disc, strong and bendy, just right for digging, and very good at feeling things; and "
                      "that pigs like to eat roots and vegetables.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (Pig); The Old Farmer's Almanac (The Perks of Pigs); FOUR PAWS UK "
                      "(10 facts about pigs); Countryfile.com (woolly pigs); FarmHealthOnline (Pig behaviour); Swine Extension (Why do pigs "
                      "root?); Rutgers 4-H Animal Science (Don't Root For That)."),
      "tags": ["what does a pig do with its snout", "pig snout", "pigs for kids", "pig facts for kids", "why do pigs dig", "pig rooting",
               "farm animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Clover the lamb",
               "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (every shot names its own: Rosie is "rosie" standing and
# "rosie_root" digging; her actor id is always "rosie" so her voice moves her mouth)
G = 945                       # feet on farm_dawn, farm, nook
GT = 940                      # puddletrack, meadow
RO = lambda x, y=G, s=.6, f=False, kind="rosie": ("rosie", kind, x, y, s, f)
RR = lambda x, y=G, s=.6, f=False: RO(x, y, s, f, "rosie_root")
CL = lambda x, y=G, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MI = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)
D_ALL = [CL(500), RO(1180), MI(880, 520)]                  # farm_dawn: by the fence at sunrise
F_ALL = [CL(420), RR(900), MI(1320, 500)]                  # farm: the hook
T_ALL = [CL(520, GT), RO(980, GT), MI(1380, 520)]          # puddletrack
T_DIG = [CL(520, GT), RR(980, GT), MI(1380, 520)]
N_ALL = [CL(440), RO(820), MI(1240, 560)]                  # nook: behind the barn
N_DIG = [CL(440), RR(820), MI(1240, 560)]
M_ALL = [RO(480, GT), CL(1120, GT, f=True), MI(800, 500)]  # meadow: under the apple tree
M_DIG = [RR(480, GT), CL(1120, GT, f=True), MI(800, 500)]
NOSE = lambda x, y, s=.6: (round(x + 262 * s), round(y - 30 * s))       # where rosie_root's snout meets the ground
STAGES = {
    "farm_dawn": D_ALL, "farm": F_ALL, "puddletrack": T_ALL, "nook": N_ALL, "meadow": M_ALL,
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
def SOIL(nm, x, y): return prop(nm, A.soil, x, y, .9)
def FLING(at, nm="so", h=170): return [("to", at, "#{p}%s-d%d" % (nm, k), {"keyframes": [{"opacity": 1, "y": -30, "duration": .08}, {"y": -h - 30 * (k % 3), "x": 40 * (k - 2), "duration": .34, "ease": "power2.out"},
                                                         {"y": -20, "duration": .34, "ease": "power2.in"}, {"opacity": 0, "duration": .08}], "delay": .07 * k}, "soil flies up" if k == 0 else "") for k in range(5)]
def DIG(at, n=4): return [("to", at, "#{p}rosie-neck", {"rotation": 5, "svgOrigin": "120 -190", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Rosie pushes with her snout")]
def SNIFFDOWN(at, deg=24, d=.5): return ("to", at, "#{p}rosie-neck", {"rotation": deg, "svgOrigin": "120 -190", "duration": d, "ease": "power2.inOut"}, "Rosie puts her nose down")
def NOSEUP(at): return ("to", at, "#{p}rosie-neck", {"rotation": 0, "svgOrigin": "120 -190", "duration": .4, "ease": "power2.inOut"}, "Rosie lifts her head")
def SNIFF(at, n=3): return ("to", at, "#{p}rosie-snout", {"scale": 1.12, "transformOrigin": "30% 50%", "duration": .14, "yoyo": True, "repeat": 2 * n - 1}, "sniff, sniff")
WHIFF = lambda nm, x, y, s=.8, hidden=True: prop(nm, A.whiff, x, y, s, hidden)
def WAFT(at, nm="wf", n=4): return ("to", at, "#{p}%s" % nm, {"y": -14, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the smell drifts")
SB = lambda: prop("sb", A.snoutboard, 960, 720, .7)
def FLARE(at, n=3): return ("to", at, "#{p}sb-nl,#{p}sb-nr", {"scaleX": 1.35, "transformOrigin": "50% 50%", "duration": .16, "yoyo": True, "repeat": 2 * n - 1}, "the nostrils sniff")
def BEND(at, n=2): return ("to", at, "#{p}sb-disc", {"scaleX": .9, "scaleY": 1.07, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the disc bends")
PILE = lambda x, y=G, s=.8, hidden=True: prop("pl", A.pile, x, y, s, hidden)
def HEAP(at, d=2.4): return ("fromto", at, "#{p}pl-heap", {"scaleY": .1, "transformOrigin": "50% 100%"}, {"scaleY": 1, "duration": d, "ease": "power1.out"}, "the heap of soil grows")
HARD = lambda x, y=GT: prop("hd", A.hard, x, y, .7)
WORM = lambda x, y: prop("wm", A.worm, x, y, .8, True)
def WIGGLE(at, n=6): return ("to", at, "#{p}wm-w", {"rotation": 8, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the worm wiggles")
ROOT = lambda x, y, s=.7, hidden=True: prop("rt", A.root, x, y, s, hidden)
LEAVES = lambda x, y=GT, s=.9: prop("lv", A.leaves, x, y, s)
def SCATTER(at): return [("to", at, "#{p}lv-l%d" % k, {"x": dx, "y": -90, "rotation": 120, "opacity": 0, "duration": .9, "delay": .08 * k, "ease": "power2.out"}, "the leaves are pushed aside" if k == 0 else "")
                         for k, dx in enumerate((-160, -90, 60, 140, 200, -40))]
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
RH = lambda place, st, w=760, dx=120, dy=40: C(place, "rosie", "head", w, dx, dy, stage=st)       # Rosie's face
RV = lambda place, st, h=1050, dy=40: V(place, "rosie", "head", h, -20, dy, stage=st)
CH = lambda place, st, w=760, dx=60, dy=40: C(place, "clover", "head", w, dx, dy, stage=st)      # Clover's face
CV = lambda place, st, h=1050, dy=40: V(place, "clover", "head", h, 0, dy, stage=st)
MIH = lambda place, st, w=700: C(place, "milo", "body", w, 0, 20, stage=st)
MIV = lambda place, st, h=1050: V(place, "milo", "body", h, 0, -60, stage=st)
NC = lambda place, st, w=820, dx=-60, dy=-60: C(place, "rosie", "nose", w, dx, dy, stage=st)     # Rosie's snout down at the ground
NV = lambda place, st, h=1000, dy=-120: V(place, "rosie", "nose", h, -110, dy, stage=st)
WIDE = (960, 640, 1900)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What does a pig dig with? Its snout, or its tail?", "right": "SNOUT", "wrong": ["TAIL"],
     "rev": ("nook", "Its snout! Rosie dug in the soft soil with her snout. That's rooting.", "SNOUT!")},
    {"q": "What works better on a pig? Its nose, or its eyes?", "right": "NOSE", "wrong": ["EYES"],
     "rev": ("farm_dawn", "Its nose! Pigs don't see very well, but they have a great sense of smell.", "NOSE!")},
    {"q": "What is at the end of a pig's snout? A flat, round disc, or a pointy beak?", "right": "ROUND DISC", "wrong": ["BEAK"],
     "rev": ("paper_blue", "A flat, round disc! Strong and bendy, just right for digging.", "ROUND DISC!")},
    {"q": "What did Rosie dig up under the apple tree? A root, or a shoe?", "right": "ROOT", "wrong": ["SHOE"],
     "rev": ("meadow", "A big, sweet root! Pigs like to eat roots and vegetables.", "A ROOT!")},
    {"q": "Where are a pig's nostrils? On its snout, or on its ears?", "right": "SNOUT", "wrong": ["EARS"],
     "rev": ("paper_blue", "On its snout! Two nostrils, right on the end, for sniffing.", "ON THE SNOUT!")},
]

_dn = NOSE(900, G); _tn = NOSE(980, GT); _nn = NOSE(820, G); _mn = NOSE(480, GT)
SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: a pink snout pushing into the ground
    S("farm", NC("farm", F_ALL, 760), "Sniff, snuffle, snort! A pink nose is pushing into the ground, and soil is flying! What does a pig do with its snout?", q=True, tag="hook: what does a pig do with its snout?",
      actors=F_ALL, hide=["clover", "milo"], pcam=NV("farm", F_ALL), cam2=NC("farm", F_ALL, 700), pcam2=NV("farm", F_ALL, 940),
      props=[PILE(_dn[0] + 30, G, hidden=False), SOIL("so", _dn[0] + 20, G)], fx=[*DIG(0.1, 3), *FLING("w:pushing", "so"), *DIG("w:flying!", 2), *FLING("w:flying!", "so", 200), ("face", 0.02, "rosie", "happy")],
      words=[("w:Sniff,", "SNIFF!", .76, .24, .9, "sun", (.5, .32), .8)]),
    S("farm", (900, 660, 1700), "I'm Milo the bluebird! This morning, Clover and I follow a pig, nose first, to see what her snout can do!", tag="hook: Milo and Clover",
      actors=F_ALL, pcam=WV("farm", ["clover", "rosie"], stage=F_ALL, pad=.1), cam2=(900, 680, 1600), pcam2=W(WV("farm", ["clover", "rosie"], stage=F_ALL, pad=.1), .95),
      props=[PILE(_dn[0] + 30, G, hidden=False), SOIL("so", _dn[0] + 20, G)], fx=[MFLAP("w:Milo", 5), ("face", 0.02, "clover", "happy"), ("hop", "w:Clover", "clover"), *DIG("w:nose", 3), *FLING("w:nose", "so")],
      words=[("w:first,", "NOSE FIRST!", .7, .3, .8, "sun", (.5, .32), .8)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: sunrise by the fence, a nose that knows the way
    S("farm_dawn", WIDE, "The sun is just coming up over the farm. Clover is still a little sleepy, when she hears a funny sound by the fence.", part=1, trans="iris", tag="sunrise: a funny sound",
      actors=[CL(240), RO(1500), MI(700, 480)], hide=["rosie"], pcam=(400, 660, 1300), cam2=(900, 660, 1760), pcam2=(420, 660, 1360),
      fx=[("walk", 0.2, "clover", 220, 4.0), ("face", 0.02, "clover", "sleepy"), ("fly", "w:Clover", "milo", 620, 560, 2.0), ("face", "w:funny", "clover", "wow")],
      words=[("w:sun", "GOOD MORNING!", .72, .22, .7, "sun", (.5, .32), .7)]),
    S("farm_dawn", CH("farm_dawn", [CL(460)]), "Snuffle, snort, sniff! Who's making that noise, Milo? It sounds like a tickly sneeze!", who="clover", part=1, tag="Clover: who's making that noise?",
      actors=[CL(460), RO(1500), MI(860, 500)], hide=["milo", "rosie"], pcam=CV("farm_dawn", [CL(460)]), cam2=CH("farm_dawn", [CL(460)], 700), pcam2=CV("farm_dawn", [CL(460)], 1000),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:Who's", "clover"), ("face", "w:tickly", "clover", "happy")],
      words=[("w:Snuffle,", "SNUFFLE!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("farm_dawn", (1000, 680, 1500), "So they tiptoe closer. There, by the fence, a pink pig is walking along, with her nose right down by the grass.", part=1, tag="a pig with her nose down",
      actors=[CL(460), RO(940), MI(860, 500)], pcam=(1100, 700, 1300), cam2=(1000, 690, 1350), pcam2=(1120, 700, 1240),
      fx=[("walk", 0.1, "clover", 90, 1.6), ("walk", "w:There,", "rosie", 240, 4.0), SNIFFDOWN("w:nose", 22), SNIFF("w:grass.", 3), ("face", 0.02, "rosie", "happy"), ("fly", "w:closer.", "milo", 880, 580, 1.4)],
      words=[("w:pig", "A PINK PIG!", .74, .3, .8, "sun", (.62, .44), .8)]),
    S("farm_dawn", RH("farm_dawn", D_ALL), "Oh! Good morning! I'm Rosie. I'm looking for my breakfast, and my snout always knows the way.", who="rosie", part=1, tag="Rosie: I'm Rosie",
      actors=D_ALL, hide=["clover", "milo"], pcam=RV("farm_dawn", D_ALL), cam2=RH("farm_dawn", D_ALL, 700), pcam2=RV("farm_dawn", D_ALL, 1000),
      fx=[("face", 0.02, "rosie", "wow"), NOSEUP(0.05), ("face", "w:morning!", "rosie", "happy"), SNIFF("w:snout", 2)],
      words=[("w:Rosie.", "ROSIE!", .76, .28, .9, "sun", (.5, .32), .8)]),
    S("farm_dawn", CH("farm_dawn", D_ALL), "Hello, Rosie! I'm Clover, and this is my friend Milo. What are you having for breakfast?", who="clover", part=1, tag="Clover: hello, Rosie",
      actors=D_ALL, hide=["milo", "rosie"], pcam=CV("farm_dawn", D_ALL), cam2=CH("farm_dawn", D_ALL, 700), pcam2=CV("farm_dawn", D_ALL, 1000),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Hello,", "clover"), ("face", "w:breakfast?", "clover", "wow")],
      words=[("w:Clover,", "HELLO!", .74, .3, .9, "sun", (.5, .32), .8)]),
    S("farm_dawn", CH("farm_dawn", D_ALL), "Your snout? But Rosie, you're not even looking where you're going!", who="clover", part=1, tag="Clover: you're not even looking",
      actors=D_ALL, hide=["milo", "rosie"], pcam=CV("farm_dawn", D_ALL), cam2=CH("farm_dawn", D_ALL, 700), pcam2=CV("farm_dawn", D_ALL, 1000),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:looking", "clover"), ("face", "w:going!", "clover", "happy")],
      words=[("w:looking", "NOT LOOKING?", .74, .7, .7, "sun", (.5, .32), .7)]),
    S("farm_dawn", RH("farm_dawn", D_ALL), "That's right. My eyes don't see very well. But my nose? My nose is wonderful!", who="rosie", part=1, tag="Rosie: my nose is wonderful",
      actors=D_ALL, hide=["clover", "milo"], pcam=RV("farm_dawn", D_ALL), cam2=RH("farm_dawn", D_ALL, 680), pcam2=RV("farm_dawn", D_ALL, 980),
      fx=[("face", 0.02, "rosie", "happy"), ("to", "w:eyes", "#{p}rosie-eye", {"scaleY": .2, "transformOrigin": "50% 50%", "duration": .2, "yoyo": True, "repeat": 1}, "Rosie blinks"), SNIFF("w:wonderful!", 3), ("hop", "w:wonderful!", "rosie")],
      words=[("w:wonderful!", "WONDERFUL NOSE!", .76, .28, .7, "sun", (.5, .32), .7)]),
    S("farm_dawn", (1180, 700, 1100), "Pigs don't see very well, but they have a great sense of smell. No animal on the farm can smell better than a pig!", part=1, tag="fact: a great sense of smell",
      actors=D_ALL, hide=["milo"], pcam=(1200, 720, 1250), cam2=(1200, 700, 1000), pcam2=(1220, 720, 1180),
      props=[WHIFF("wf", P("farm_dawn", "rosie", "nose", stage=D_ALL)[0] + 90, G - 20, .8)], fx=[("face", 0.02, "rosie", "happy"), ("show", "w:great", "wf"), WAFT("w:great", "wf", 6), SNIFF("w:smell.", 3), SNIFF("w:pig!", 2)],
      words=[("w:great", "GREAT SENSE OF SMELL", .5, .24, .6, "sun", (.5, .3), .6), ("w:better", "THE BEST NOSE!", .2, .5, .6, "pill", (.4, .42), .6)]),
    S("paper_blue", (960, 600, 1700), "Look at the end of her snout. Her two nostrils are right there, on the very tip, ready for sniffing!", part=1, tag="fact: the nostrils are on the snout",
      pcam=(960, 560, 1800), props=[SB()], fx=[FLARE("w:nostrils", 3), FLARE("w:sniffing!", 3)],
      words=[("w:nostrils", "TWO NOSTRILS", .5, .2, .7, "sun", (.5, .3), .7)]),
    S("farm_dawn", CH("farm_dawn", D_ALL), "Let me try! Sniff, sniff, sniff... Hee hee! I can only smell the pretty flowers, Rosie.", who="clover", part=1, tag="Clover tries to sniff",
      actors=D_ALL, hide=["milo", "rosie"], pcam=CV("farm_dawn", D_ALL), cam2=CH("farm_dawn", D_ALL, 700), pcam2=CV("farm_dawn", D_ALL, 1000),
      fx=[("face", 0.02, "clover", "happy"), ("to", "w:Sniff,", "#{p}clover-neck", {"rotation": 10, "svgOrigin": "150 -290", "duration": .3, "yoyo": True, "repeat": 3}, "Clover sniffs"), ("hop", "w:Hee", "clover")],
      words=[("w:flowers.", "JUST FLOWERS!", .74, .7, .7, "sun", (.5, .32), .7)]),
    S("farm_dawn", (1200, 720, 1000), "Sniff, sniff! I smell something yummy. And it's hiding under the ground!", who="rosie", part=1, tag="Rosie: something yummy under the ground",
      actors=D_ALL, hide=["milo", "clover"], pcam=(1220, 730, 1150), cam2=(1210, 730, 900), pcam2=(1220, 740, 1080),
      props=[WHIFF("wf", P("farm_dawn", "rosie", "nose", stage=D_ALL)[0] + 60, G - 10, .8)],
      fx=[("face", 0.02, "rosie", "happy"), SNIFFDOWN(0.1, 24), SNIFF(0.2, 4), ("show", "w:yummy.", "wf"), WAFT("w:yummy.", "wf", 4), ("face", "w:under", "rosie", "wow")],
      words=[("w:under", "UNDER THE GROUND!", .5, .24, .6, "sun", (.5, .3), .6)]),
    S("farm_dawn", MIH("farm_dawn", D_ALL), "Under the ground? But how will you ever get it out, Rosie?", part=1, tag="Milo: how will you get it out?",
      actors=D_ALL, hide=["clover", "rosie"], pcam=MIV("farm_dawn", D_ALL), cam2=MIH("farm_dawn", D_ALL, 640), pcam2=MIV("farm_dawn", D_ALL, 1000),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Under", 4), ("face", "w:Rosie?", "milo", "happy")],
      words=[("w:out,", "HOW?", .3, .62, .9, "sun", (.5, .32), .8)]),
    S("farm_dawn", (1000, 680, 1500), "With my snout, of course! It's the best digger on the farm. Follow me, friends, breakfast is this way!", who="rosie", part=1, tag="Rosie: follow me",
      actors=D_ALL, pcam=(1050, 700, 1350), cam2=(1040, 690, 1400), pcam2=(1330, 700, 1300),
      fx=[("face", 0.02, "rosie", "happy"), ("face", 0.02, "clover", "happy"), SNIFF("w:snout,", 2), ("hop", "w:Follow", "clover"), ("walk", "w:Breakfast", "rosie", 140, 1.4), MFLAP("w:friends.", 4)],
      words=[("w:Follow", "FOLLOW ME!", .5, .55, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: the digging: hard ground, soft soil, rooting, the disc
    S("puddletrack", (960, 640, 1800), "So Rosie trots down the farm track, nose first, and Clover hops along right behind her.", part=2, trans="iris", tag="down the farm track",
      actors=[CL(200, GT), RO(640, GT), MI(400, 480)], pcam=(820, 640, 1500), cam2=(1000, 660, 1650), pcam2=(760, 650, 1560),
      props=[HARD(_tn[0] + 150)], fx=[("walk", 0.1, "rosie", 340, 4.0), ("walk", 0.3, "clover", 320, 4.0), SNIFFDOWN("w:nose", 20), ("fly", "w:Clover", "milo", 1300, 480, 2.4), ("face", 0.02, "clover", "happy")],
      words=[("w:track,", "THE FARM TRACK", .35, .25, .7, "sun", (.5, .32), .7)]),
    S("puddletrack", NC("puddletrack", T_DIG, 760), "Rosie pushes her snout into the track. Push! But the ground here is hard and dry, and packed tight.", part=2, tag="the track is too hard",
      actors=T_DIG, hide=["clover", "milo"], pcam=NV("puddletrack", T_DIG), cam2=NC("puddletrack", T_DIG, 700), pcam2=NV("puddletrack", T_DIG, 940),
      props=[HARD(_tn[0] + 150)], fx=[*DIG("w:pushes", 2), *DIG("w:Push!", 2), ("face", "w:hard", "rosie", "wow")],
      words=[("w:hard", "TOO HARD!", .76, .24, .9, "sun", (.5, .32), .8)]),
    S("puddletrack", CH("puddletrack", T_DIG), "Can I help, Rosie? Tap, tap go my hooves! Oh. Nothing happens.", who="clover", part=2, tag="Clover: tap, tap",
      actors=T_DIG, hide=["milo", "rosie"], pcam=CV("puddletrack", T_DIG), cam2=CH("puddletrack", T_DIG, 700), pcam2=CV("puddletrack", T_DIG, 1000),
      props=[HARD(_tn[0] + 150)], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Tap,", "clover"), ("hop", "w:tap!", "clover"), ("face", "w:Nothing", "clover", "wow")],
      words=[("w:Tap,", "TAP, TAP!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("puddletrack", RH("puddletrack", T_ALL), "Oof! It's too hard to dig here. The soil is softer behind the barn. This way, friends!", who="rosie", part=2, tag="Rosie: softer behind the barn",
      actors=T_ALL, hide=["clover", "milo"], pcam=RV("puddletrack", T_ALL), cam2=RH("puddletrack", T_ALL, 700), pcam2=RV("puddletrack", T_ALL, 1000),
      fx=[("face", 0.02, "rosie", "wow"), ("face", "w:softer", "rosie", "happy"), SNIFF("w:barn.", 2), ("hop", "w:way,", "rosie")],
      words=[("w:softer", "SOFT SOIL!", .76, .28, .8, "sun", (.5, .32), .8)]),
    S("nook", (900, 640, 1800), "Behind the red barn, the soil is soft and dark. Rosie puts her snout right down, and starts to dig!", part=2, trans="iris", tag="the soft soil behind the barn",
      actors=[CL(240), RO(620), MI(1420, 560)], pcam=(700, 660, 1500), cam2=(860, 660, 1650), pcam2=(760, 670, 1650),
      fx=[("walk", 0.1, "rosie", 200, 2.2), ("walk", 0.2, "clover", 200, 2.4), SNIFFDOWN("w:snout", 34, .7), ("face", 0.02, "rosie", "happy"), ("face", "w:dig!", "clover", "wow")],
      words=[("w:soft", "SOFT AND DARK", .42, .24, .7, "sun", (.5, .32), .7)]),
    S("nook", NC("nook", N_DIG, 820), "Push, scoop, push! She digs in the soil with her snout, looking for food. This digging is called rooting.", part=2, tag="fact: digging with the snout is rooting",
      actors=N_DIG, hide=["clover", "milo"], pcam=NV("nook", N_DIG), cam2=NC("nook", N_DIG, 740), pcam2=NV("nook", N_DIG, 940),
      props=[PILE(_nn[0] + 30), SOIL("so", _nn[0] + 20, G)], fx=[("show", 0.05, "pl", None, False), HEAP(0.1, 4.0), *DIG(0.1, 4), *FLING("w:Push,", "so"), *FLING("w:push!", "so", 200), *DIG("w:food.", 2), ("face", "w:called", "rosie", "wow"), *DIG("w:rooting.", 3), *FLING("w:rooting.", "so")],
      words=[("w:rooting.", "ROOTING!", .76, .24, 1.0, "sun", (.5, .32), .9)]),
    S("nook", MIH("nook", N_DIG), "Look at all that soil fly, Clover! Rosie's snout pushes it out of the way, scoop after scoop.", part=2, tag="Milo: look at the soil fly",
      actors=N_DIG, hide=["clover", "rosie"], pcam=MIV("nook", N_DIG), cam2=MIH("nook", N_DIG, 640), pcam2=MIV("nook", N_DIG, 1000),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Look", 5), ("face", "w:pushes", "milo", "happy"), ("hop", "w:scoop", "milo")],
      words=[("w:fly,", "WHOOSH!", .3, .76, .9, "sun", (.5, .32), .8)]),
    S("paper_blue", (960, 600, 1700), "At the end of a pig's snout is a flat, round disc. It is strong, and it bends, just right for digging.", part=2, tag="fact: the flat, round disc",
      pcam=(960, 560, 1800), props=[SB()], fx=[BEND("w:flat,", 2), BEND("w:bends,", 3)],
      words=[("w:round", "FLAT AND ROUND", .5, .2, .7, "sun", (.5, .3), .7), ("w:strong,", "STRONG AND BENDY", .83, .7, .55, "pill", (.5, .72), .6)]),
    S("paper_blue", (960, 600, 1560), "And a pig's snout is very good at feeling things, too. So Rosie can feel her way through the soil.", part=2, tag="fact: the snout feels things",
      pcam=(960, 560, 1700), props=[SB()], fx=[BEND("w:feeling", 2), FLARE("w:soil.", 2)],
      words=[("w:feeling", "GOOD AT FEELING", .5, .2, .7, "sun", (.5, .3), .7)]),
    S("nook", CH("nook", N_DIG), "Hee hee! A little bit of soil landed right on my nose!", who="clover", part=2, tag="Clover: soil on my nose",
      actors=N_DIG, hide=["milo", "rosie"], pcam=CV("nook", N_DIG), cam2=CH("nook", N_DIG, 700), pcam2=CV("nook", N_DIG, 1000),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Hee", "clover"), ("face", "w:nose!", "clover", "wow")],
      words=[("w:soil", "OOPS!", .76, .3, .9, "sun", (.5, .32), .8)]),
    S("nook", NC("nook", N_DIG, 760), "Wiggle, wiggle! Up pops a little pink worm, right out of the soft soil.", part=2, tag="a worm pops up",
      actors=N_DIG, hide=["clover", "milo"], pcam=(935, 750, 1040), cam2=NC("nook", N_DIG, 700), pcam2=(935, 750, 1000),
      props=[PILE(_nn[0] + 30, hidden=False), WORM(_nn[0] + 145, G + 10)], fx=[("show", "w:Up", "wm"), WIGGLE("w:Up", 8), ("face", "w:worm,", "rosie", "wow")],
      words=[("w:worm,", "A WORM!", .76, .24, .9, "sun", (.5, .32), .8)]),
    S("nook", RH("nook", N_ALL, 760), "Hello, little worm! You're not the yummy thing I smelled. Back you go, nice and cosy.", who="rosie", part=2, tag="Rosie: hello, little worm",
      actors=N_ALL, hide=["clover", "milo"], pcam=RV("nook", N_ALL), cam2=RH("nook", N_ALL, 700), pcam2=RV("nook", N_ALL, 1000),
      props=[PILE(_nn[0] + 30, hidden=False)], fx=[("face", 0.02, "rosie", "happy"), SNIFF("w:smelled.", 2), ("hop", "w:Back", "rosie")],
      words=[("w:Hello,", "HELLO, WORM!", .76, .28, .7, "sun", (.5, .32), .7)]),
    S("nook", (900, 680, 1300), "Sniff, sniff. The smell is much stronger over there, under the big apple tree. Come on!", who="rosie", part=2, tag="Rosie: under the apple tree",
      actors=N_ALL, hide=["milo"], pcam=(700, 700, 1500), cam2=(880, 690, 1240), pcam2=(720, 710, 1480),
      props=[PILE(_nn[0] + 30, hidden=False), WHIFF("wf", 1060, G - 140, .8)], fx=[("face", 0.02, "rosie", "happy"), SNIFF(0.1, 3), ("show", "w:stronger", "wf"), WAFT("w:stronger", "wf", 4),
                                                                              ("face", 0.02, "clover", "happy"), ("hop", "w:Come", "clover")],
      words=[("w:apple", "THE APPLE TREE!", .3, .3, .7, "sun", (.5, .32), .7)]),
    # ---------------------------------------------------------------- PART 3: under the apple tree: leaves, the root, breakfast
    S("meadow", WIDE, "Under the apple tree, the grass is covered with crunchy, fallen leaves. And the yummy smell is right there!", part=3, trans="iris", tag="leaves under the apple tree",
      actors=[RO(220, GT), CL(1300, GT, f=True), MI(800, 500)], pcam=(700, 640, 1500), cam2=(900, 660, 1700), pcam2=(730, 650, 1620),
      props=[LEAVES(_mn[0] + 40)], fx=[("walk", 0.1, "rosie", 260, 3.0), ("walk", 0.4, "clover", -240, 3.0), SNIFFDOWN("w:smell", 22), SNIFF("w:there!", 3), ("face", 0.02, "clover", "happy")],
      words=[("w:leaves.", "CRUNCHY LEAVES", .75, .3, .7, "sun", (.5, .47), .7)]),
    S("meadow", CH("meadow", M_ALL, 760, -60), "Oh no, Rosie! All those crunchy leaves are in the way. How will you ever find it now?", who="clover", part=3, tag="Clover: the leaves are in the way",
      actors=M_ALL, hide=["milo", "rosie"], pcam=CV("meadow", M_ALL), cam2=CH("meadow", M_ALL, 700, -60), pcam2=CV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:leaves", "clover"), ("face", "w:find", "clover", "happy")],
      words=[("w:way.", "IN THE WAY!", .26, .7, .7, "sun", (.5, .32), .7)]),
    S("meadow", RH("meadow", M_ALL, 760), "That's easy! My nose can smell it, right through the leaves. Sniff, sniff! It's down here.", who="rosie", part=3, tag="Rosie: my nose smells through the leaves",
      actors=M_ALL, hide=["clover", "milo"], pcam=RV("meadow", M_ALL), cam2=RH("meadow", M_ALL, 700), pcam2=RV("meadow", M_ALL, 1000),
      props=[WHIFF("wf", _mn[0] + 40, GT - 100, .7)], fx=[("face", 0.02, "rosie", "happy"), ("show", "w:nose", "wf"), WAFT("w:nose", "wf", 5), SNIFF("w:Sniff,", 3)],
      words=[("w:through", "RIGHT THROUGH!", .76, .28, .7, "sun", (.5, .32), .7)]),
    S("meadow", (700, 700, 1300), "Rosie pushes the leaves aside with her snout, swish, swoosh. Then down she goes, and roots in the soil.", part=3, tag="the leaves are pushed aside",
      actors=M_DIG, hide=["milo"], pcam=(560, 720, 1300), cam2=(700, 710, 1150), pcam2=(570, 730, 1260),
      props=[LEAVES(_mn[0] + 40), PILE(_mn[0] + 30, GT), SOIL("so", _mn[0] + 20, GT)],
      fx=[*DIG(0.1, 2), *SCATTER("w:aside"), ("show", "w:down", "pl", None, False), HEAP("w:down", 2.4), *DIG("w:roots", 3), *FLING("w:roots", "so"), ("face", 0.02, "rosie", "happy")],
      words=[("w:swish,", "SWISH!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("meadow", NC("meadow", M_DIG, 780), "Deeper and deeper she digs, until... out comes a big, round, orange root!", part=3, tag="out comes a root",
      actors=M_DIG, hide=["clover", "milo"], pcam=NV("meadow", M_DIG), cam2=NC("meadow", M_DIG, 720), pcam2=NV("meadow", M_DIG, 940),
      props=[PILE(_mn[0] + 30, GT, hidden=False), SOIL("so", _mn[0] + 20, GT), ROOT(_mn[0] + 150, GT - 50)],
      fx=[*DIG(0.1, 4), *FLING("w:Deeper", "so"), *FLING("w:digs,", "so", 200), ("show", "w:out", "rt"), ("face", "w:root!", "rosie", "wow")],
      words=[("w:root!", "A ROOT!", .76, .24, .9, "sun", (.5, .32), .8)]),
    S("meadow", CH("meadow", M_ALL, 760, -60), "Wow! A root, hiding all the way down there? How did you know, Rosie?", who="clover", part=3, tag="Clover: how did you know?",
      actors=M_ALL, hide=["milo", "rosie"], pcam=CV("meadow", M_ALL), cam2=CH("meadow", M_ALL, 700, -60), pcam2=CV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:Wow!", "clover"), ("face", "w:know,", "clover", "happy")],
      words=[("w:Wow!", "WOW!", .26, .7, .9, "sun", (.5, .32), .8)]),
    S("meadow", RH("meadow", M_ALL, 760), "Here it is! A sweet, crunchy root. This is what my nose smelled, all the way from the fence!", who="rosie", part=3, tag="Rosie: what my nose smelled",
      actors=M_ALL, hide=["clover", "milo"], pcam=RV("meadow", M_ALL), cam2=RH("meadow", M_ALL, 700), pcam2=RV("meadow", M_ALL, 1000),
      props=[ROOT(_mn[0] + 120, GT - 50, .7, False)], fx=[("face", 0.02, "rosie", "happy"), ("hop", "w:Here", "rosie"), SNIFF("w:nose", 2)],
      words=[("w:sweet,", "SWEET AND CRUNCHY", .76, .28, .6, "sun", (.5, .32), .6)]),
    S("meadow", (720, 700, 1100), "Crunch, crunch! Pigs like to eat roots and vegetables. And a pig's great nose helps it find them.", part=3, tag="fact: pigs eat roots and vegetables",
      actors=M_ALL, hide=["milo"], pcam=(600, 720, 1220), cam2=(720, 700, 1000), pcam2=(600, 720, 1180),
      props=[ROOT(_mn[0] + 120, GT - 50, .7, False)], fx=[("face", 0.02, "rosie", "happy"), ("to", "w:Crunch,", "#{p}rt", {"scale": .8, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "crunch"),
                                                     ("to", "w:Crunch,", "#{p}rosie-jaw", {"opacity": 1, "duration": .15, "yoyo": True, "repeat": 5}, "Rosie munches"), SNIFF("w:nose", 2)],
      words=[("w:roots", "ROOTS AND VEGETABLES", .5, .24, .55, "sun", (.5, .3), .55)]),
    S("meadow", CH("meadow", M_ALL, 760, -60), "Rosie, your snout is a nose for sniffing, and a shovel for digging, all in one!", who="clover", part=3, tag="Clover: a nose and a shovel",
      actors=M_ALL, hide=["milo", "rosie"], pcam=CV("meadow", M_ALL), cam2=CH("meadow", M_ALL, 700, -60), pcam2=CV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:shovel", "clover"), ("face", "w:one!", "clover", "happy")],
      words=[("w:shovel", "A NOSE AND A SHOVEL!", .3, .7, .55, "sun", (.5, .32), .55)]),
    S("meadow", MIH("meadow", M_ALL), "And it found breakfast all by itself, under the leaves and the soil! What a clever snout, Rosie.", part=3, tag="Milo: what a clever snout",
      actors=M_ALL, hide=["clover", "rosie"], pcam=MIV("meadow", M_ALL), cam2=MIH("meadow", M_ALL, 640), pcam2=MIV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:breakfast,", 5), ("hop", "w:clever", "milo")],
      words=[("w:clever", "CLEVER SNOUT!", .3, .62, .8, "sun", (.5, .62), .8)]),
    S("meadow", RH("meadow", M_ALL, 760), "Thank you for following my nose with me, Clover. Will you sniff for lunch with me later?", who="rosie", part=3, tag="Rosie: thank you, Clover",
      actors=M_ALL, hide=["clover", "milo"], pcam=RV("meadow", M_ALL), cam2=RH("meadow", M_ALL, 700), pcam2=RV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "rosie", "happy"), ("hop", "w:Clover.", "rosie"), SNIFF("w:later?", 2)],
      words=[("w:Thank", "THANK YOU!", .76, .28, .8, "sun", (.5, .32), .8)]),
    S("meadow", CH("meadow", M_ALL, 760, -60), "Yes, please! But you do all the sniffing, Rosie, and I'll do all the hopping!", who="clover", part=3, tag="Clover: you sniff, I hop",
      actors=M_ALL, hide=["milo", "rosie"], pcam=CV("meadow", M_ALL), cam2=CH("meadow", M_ALL, 700, -60), pcam2=CV("meadow", M_ALL, 1000),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:hopping!", "clover", 2), ("face", "w:sniffing,", "clover", "wow"), ("face", "w:I'll", "clover", "happy")],
      words=[("w:hopping!", "HOP, HOP!", .26, .7, .9, "sun", (.5, .32), .8)]),
    S("meadow", (760, 680, 1500), "And just like this morning, Rosie's snout goes sniff, snuffle, snort, looking for the next yummy thing.", part=3, tag="callback: sniff, snuffle, snort",
      actors=M_ALL, pcam=WV("meadow", ["rosie", "clover"], stage=M_ALL, pad=.08), cam2=(740, 690, 1300), pcam2=W(WV("meadow", ["rosie", "clover"], stage=M_ALL, pad=.08), .96),
      props=[WHIFF("wf", 700, GT - 60, .7)], fx=[("face", 0.02, "rosie", "happy"), ("face", 0.02, "clover", "happy"), SNIFFDOWN("w:snout", 24), SNIFF("w:sniff,", 4), ("show", "w:next", "wf"), WAFT("w:next", "wf", 4),
                                                   ("hop", "w:snort,", "clover")],
      words=[("w:snort,", "SNORT!", .3, .3, .9, "sun", (.5, .45), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Rosie the pig?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:pig?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper_blue":
        qk = dict(cam=(960, 600, 1900), pcam=(960, 600, 1900), props=[SB()], fx=[])
        rk = dict(cam=(960, 620, 1660), pcam=(960, 580, 1800), props=[SB()], fx=[BEND(0.3, 2)] if right == "ROUND DISC" else [FLARE(0.3, 3)])
    elif place == "nook":
        qk = dict(cam=NC("nook", N_DIG, 1000, -60, -120), pcam=NV("nook", N_DIG, 1200), actors=N_DIG, props=[PILE(_nn[0] + 30, hidden=False)], hide=["clover", "milo"], fx=[])
        rk = dict(cam=NC("nook", N_DIG, 800), pcam=NV("nook", N_DIG), actors=N_DIG, props=[PILE(_nn[0] + 30, hidden=False), SOIL("so", _nn[0] + 20, G)], hide=["clover", "milo"],
                  fx=[*DIG(0.3, 3), *FLING(0.4, "so")])
    elif place == "farm_dawn":
        qk = dict(cam=(1180, 680, 1300), pcam=(1200, 700, 1400), actors=D_ALL, hide=["clover", "milo"], fx=[])
        rk = dict(cam=(1200, 700, 1000), pcam=(1220, 720, 1180), actors=D_ALL, hide=["clover", "milo"], props=[WHIFF("wf", P("farm_dawn", "rosie", "nose", stage=D_ALL)[0] + 90, G - 20, .8)],
                  fx=[("show", 0.3, "wf"), WAFT(0.3, "wf", 4), SNIFF(0.4, 3)])
    else:
        qk = dict(cam=(720, 680, 1300), pcam=(700, 700, 1400), actors=M_ALL, hide=["milo"], fx=[])
        rk = dict(cam=(720, 700, 1000), pcam=(700, 720, 1180), actors=M_ALL, hide=["milo"], props=[ROOT(_mn[0] + 120, GT - 50, .7, False)],
                  fx=[("to", 0.3, "#{p}rt", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the root")])
    QUIZ.append(S(place, qk.pop("cam"), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, **{k: v for k, v in qk.items() if k != "fx"},
                  fx=qk["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rk.pop("cam"), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", **{k: v for k, v in rk.items() if k != "fx"},
                  fx=rk["fx"], words=[(f"w:{line.split()[0]}", word, *((.5, .2) if place == "paper_blue" else (.3, .3)), .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("meadow", (840, 660, 1700), "Have a yummy morning, Rosie! And thank you, Clover, for sniffing along with us!", tag="goodbye friends",
      actors=[RO(480, GT), CL(1120, GT, f=True), MI(620, 470)], pcam=WV("meadow", ["rosie", "clover"], stage=M_ALL, pad=.1), cam2=(840, 670, 1600),
      fx=[("face", 0.02, "rosie", "happy"), ("face", 0.02, "clover", "happy"), ("hop", "w:Rosie!", "rosie"), ("hop", "w:Clover,", "clover"), MFLAP("w:sniffing", 4)],
      words=[("w:yummy", "YUMMY MORNING!", .76, .25, .8, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep50_short1", "title": "Why Does a Pig Sniff So Much?", "band": ("WHY SNIFF", "SO MUCH?"), "thumb_text": "BEST NOSE!", "part": 1,
     "extra_first": [S("farm_dawn", (1200, 720, 1000), "Why does this pig keep sniffing the grass? Look at her pink nose go!", part=1, q=True, tag="hook: why so much sniffing?",
                       actors=D_ALL, hide=["clover", "milo"], pcam=(1220, 730, 1150), cam2=(1210, 730, 900), pcam2=(1220, 740, 1080),
                       fx=[SNIFFDOWN(0.1, 24), SNIFF(0.3, 5), ("face", 0.02, "rosie", "happy")],
                       words=[("w:grass?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep50_short2", "title": "How Does a Pig Dig in the Soil?", "band": ("HOW DOES", "IT DIG?"), "thumb_text": "PUSH!", "part": 2,
     "extra_first": [S("nook", NC("nook", N_DIG, 760), "How does a pig dig in the soil? Watch this pink snout!", part=2, q=True, tag="hook: how does a pig dig?",
                       actors=N_DIG, hide=["clover", "milo"], pcam=NV("nook", N_DIG), cam2=NC("nook", N_DIG, 700), pcam2=NV("nook", N_DIG, 940),
                       props=[PILE(_nn[0] + 30, hidden=False), SOIL("so", _nn[0] + 20, G)], fx=[*DIG(0.1, 4), *FLING("w:dig", "so"), *FLING("w:snout!", "so", 200)],
                       words=[("w:soil?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep50_short3", "title": "What Did the Pig Find Under the Leaves?", "band": ("WHAT DID", "SHE FIND?"), "thumb_text": "CRUNCH!", "part": 3,
     "extra_first": [S("meadow", (700, 700, 1300), "What is this pig looking for, under all these leaves? Let's watch her nose!", part=3, q=True, tag="hook: what is under the leaves?",
                       actors=M_ALL, hide=["milo", "clover"], pcam=(640, 720, 1300), cam2=(700, 710, 1200), pcam2=(650, 730, 1240),
                       props=[LEAVES(_mn[0] + 40)], fx=[SNIFFDOWN(0.1, 22), SNIFF(0.4, 5), ("face", 0.02, "rosie", "happy")],
                       words=[("w:leaves?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep50": {"place": "nook", "cam": (1060, 700, 1200), "actors": [], "props": [(A.rosiethumb, 900, 900, .55)],
                "words": [("SNIFF!", 560, 260, 190, "sun", -5)]},
    "zc_ep50_short1": {"place": "farm_dawn", "cam": (1100, 760, 1000), "actors": [], "props": [(A.rosie, 1000, 945, 1.2), (A.whiff, 1380, 900, 1.4)],
                       "words": [("BEST NOSE!", 540, 1640, 170, "sun")]},
    "zc_ep50_short2": {"place": "paper_blue", "cam": (960, 600, 1500), "actors": [], "props": [(A.snoutboard, 960, 640, 1.0)],
                       "words": [("PUSH!", 540, 1640, 200, "sun")]},
    "zc_ep50_short3": {"place": "meadow", "cam": (900, 760, 900), "actors": [], "props": [(A.root, 900, 800, 1.6)],
                       "words": [("CRUNCH!", 540, 1640, 190, "sun")]},
}
