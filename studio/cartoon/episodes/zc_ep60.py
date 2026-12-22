"""zc_ep60: "How Do Owls Fly Without a Sound?" - a cartoon fact lesson (2D, Night forest week: Hazel the hedgehog, her owl friend and Milo),
told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside
it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact
lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one night at the big old tree. Cold open on the promise: the owl glides past the moon and nothing is heard; Milo's own wings go
whoosh. Milo says his name, the main intro. Part 1 (the big old tree): Hazel wants to watch the owl fly AND hear her wings (the goal); Milo
flies in, whoosh, whoosh, Hazel hears him from far; the owl takes off: not one whoosh; most birds' flapping makes a sound, an owl flies almost
silently (board); her wings are big for her body, so she flies slowly and glides with few flaps (board); BUT how so quiet? a soft feather comes
floating down. Part 2 (the feather, a different kind of problem: something small to look at closely): the comb on its front edge (board), Milo's
own feather is smooth; the soft fringe on its back edge, the velvet; together they help quiet the air; Milo tries a quiet flight: still a whoosh;
he glides: a smaller whoosh; SO Hazel hears a tiny rustle by the old log. Part 3 (the glade: hearing something tiny): a little mouse in the
leaves; the owl glides above without a sound; quiet flight helps an owl hear the little sounds of her food below while she flies (board); Milo:
my whoosh would cover the rustle; the mouse goes home into its log; the owl lands right behind Hazel and Hazel never heard her (happy
surprise); Milo says the secret back; back at the tree Milo lands with only a tiny whoosh (callback to the hook). Quiz, goodbye, like and
subscribe, intro.
Nobody is hurt, lost, scared, trapped or alone; nothing hunts or chases on screen: the mouse finishes its seeds and goes home; the owl is
friendly; the owl has no voice and never talks (as in za_ep40 and zc_ep41), she is "she".

FACTS, read at the source on Dec 22 2026, about 2:25 AM ET (pages found by a web search and read by the session's page reader, which quoted these
verbatim, each under 125 characters; all six loaded; most were stored copies dated Dec 17-21 2026):
 [AUD]  Audubon, "The Silent Flight of Owls, Explained": "can fly virtually silently"; "to fly almost soundlessly through the trees"; "When most birds
        fly, the air turbulence created by wing flapping produces sound"; "Comb-like serrations on the leading edge of wing feathers break up the
        turbulent air"; "by a soft fringe on a wing's trailing edge"; "a velvety texture unique to owl feathers"; "These structures together
        streamline the air flow and absorb the sound produced."; "They have large wings relative to their body mass, which let them fly
        unusually slowly"; gliding "noiselessly with little flapping"; "silent flight aids owls in hearing and tracking prey".
 [ADFG] Alaska Department of Fish and Game, "Some Special Owl Features": "An owl's flight is silent not only to human ears"; "The wing feathers of
        an owl have a stiff leading edge and are softly fringed on the trailing edge."; "Owl wing feathers can also slide soundlessly over one
        another due to their velvet-like surfaces."; "These traits affect the way air flows over the wing, and prevent the whistling sounds made
        by other birds in flight."
 [HSW]  HowStuffWorks, "Owls' Feathers and Wing Structure": "The design of owls' wings allows them to fly in almost absolute silence."; "An owl's
        primary feathers are serrated like a comb."; "Owls' secondary feathers are made up of soft fringes that reduce turbulence behind their
        wings."; "When most birds fly, turbulence ... causes noise."; "help them to float through the air without flapping too much".
 [PBS]  PBS NewsHour / Knowable (2020), "Owls' silent flight inspires quieter technology": "a comb projecting forward from the wing's leading
        edge"; "a soft layer of velvety feathers"; "the comb, the velvet and the fringe combine in some way to reduce noise".
 [CAM]  University of Cambridge (2015), "The owl and the wind turbine": "Owls fly silently"; "so that they can hear their prey without it hearing
        them". (It says the comb may serve diving and take-off rather than silence: so the script says the three together HELP quiet the air.)
 [MIT]  The MIT Press Reader, "The Genius of the Barn Owl's Feathers": "Owls that hunt by hearing fly nearly silently"; "the velvety surface of the
        feathers"; "to both hear its prey moving as it flies towards it".
 Said as: an owl can fly almost silently [AUD, HSW, ADFG, CAM]; when most birds flap, the moving air makes a sound [AUD, HSW]; an owl's wings are
 big for its body, so it can fly slowly and glide with only a few flaps [AUD, HSW]; the front edge of an owl's wing feather has tiny stiff points,
 like a little comb [AUD, HSW, PBS, ADFG "stiff leading edge"]; the back edge is soft and fringy [AUD, ADFG, HSW]; the feather is soft like velvet
 [AUD, ADFG, PBS, MIT]; the comb, the fringe and the velvet together help quiet the air [AUD, ADFG, PBS]; quiet flight helps an owl hear the
 little sounds of her food below while she flies [MIT, CAM, AUD].
 Not facts, said as what happens in THIS story: the feather floating down (no claim about moulting), Milo's feather being smooth (his drawing),
 Milo's whoosh, the mouse and its seeds and its log. Read but NOT said: hunting, catching, prey not hearing the owl, the barn owl's hearing range.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep17 as A17         # kit.PT / BOX for "hedgehog", logglade
import art_za_ep29                # moonpond
import art_za_ep40 as A40         # the owl rig, the owlwood place
import art_zc_ep60 as A           # owl_fly, feather, whoosh, mouse, logdoor, the boards
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-55's helper)."""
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


EP = {"id": "zc_ep60", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "How Do Owls Fly Without a Sound?", "thumb_text": "SHHH!", "series": "Animal Facts with Milo",
      "description": ("How do owls fly without a sound? Hazel the hedgehog wants to watch her owl friend fly through the night wood, and to hear "
                      "her wings, too. Milo's wings go whoosh, whoosh, but when the owl lifts off her branch, Hazel hears nothing at all. Then a "
                      "soft feather comes floating down. A gentle night forest animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that an owl can fly almost silently while most birds' flapping makes a sound; that an owl's wings are big for "
                      "its body, so it can fly slowly and glide with only a few flaps; that the front edge of an owl's wing feather has tiny "
                      "stiff points like a little comb, the back edge is soft and fringy, and the feather is soft like velvet, and together "
                      "they help quiet the air; and that quiet flight helps an owl hear the little sounds below while it flies.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAudubon (The Silent Flight of Owls, Explained); Alaska Department of Fish and Game (Some "
                      "Special Owl Features); HowStuffWorks (Owls' Feathers and Wing Structure); PBS NewsHour (Owls' silent flight inspires "
                      "quieter technology); University of Cambridge (The owl and the wind turbine); The MIT Press Reader (The Genius of the "
                      "Barn Owl's Feathers)."),
      "tags": ["how do owls fly without a sound", "owls for kids", "owl facts for kids", "silent flight", "owl feathers", "owl cartoon",
               "nocturnal animals for kids", "night animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Hazel the hedgehog", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
G = 945                                   # owlwood, nightforest, logglade: where feet stand
GP = 948                                  # moonpond
BR = 600                                  # the top of the owl's branch in owlwood
HZ = lambda x, y=G, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
OW = lambda x=1080, y=BR, s=.62: ("owl", "owl", x, y, s, False)
OF = lambda x, y, s=.42, who="owlf": (who, "owl_fly", x, y, s, False)
TREE = [HZ(560), MI(300, 620), OW()]
FOREST = [HZ(760), MI(1120, 600)]
GLADE = [HZ(760), MI(1180, 600)]
STAGES = {
    "owlwood": TREE, "nightforest": FOREST, "logglade": GLADE,
    "moonpond": [HZ(760, GP), MI(1180, 560)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
FEATHER = lambda x, y, s=.5, n="fe": prop(n, A.feather, x, y, s)
BLUE = lambda x, y, s=.5: prop("bf", A.bluefeather, x, y, s)
WHOOSH = lambda x, y, s=.5, n="wh": prop(n, A.whoosh, x, y, s, True)
MOUSE = lambda x=1080, y=G + 6, s=.9: prop("ms", A.mouse, x, y, s)
LOG = lambda x=1500, y=G + 6, s=1.0: prop("lg", A.logdoor, x, y, s)
WH_B = lambda y=560, s=.76: prop("wb", A.whooshboard, 960, y, s)
FE_B = lambda y=560, s=.76: prop("fb", A.featherboard, 960, y, s)
BW_B = lambda y=560, s=.76: prop("bb", A.bigwingboard, 960, y, s)
HE_B = lambda y=560, s=.76: prop("hb", A.hearboard, 960, y, s)


def OFLAP(at, n=5, who="owlf", d=.3): return ("to", at, f"#{{p}}{who}-wl,#{{p}}{who}-wr", {"scaleY": .7, "transformOrigin": "50% 50%", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the owl's slow wingbeat")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def GUST(at, n="wh", times=3, what="whoosh: the air rushes"):
    """the three gust lines flash one after another, `times` times"""
    return [("fromto", at, f"#{{p}}{n}_w", {"opacity": 0}, {"opacity": 1, "duration": .1}, what),
            ("fromto", at, f"#{{p}}{n}-a,#{{p}}{n}-b,#{{p}}{n}-c", {"opacity": 0}, {"opacity": 1, "duration": .2, "stagger": {"each": .12, "repeat": 2 * times - 1, "yoyo": True}}, "")]
def RUSTLE(at, n=7): return [("to", at, "#{p}ms-leaves", {"rotation": 4, "svgOrigin": "150 -20", "duration": .14, "yoyo": True, "repeat": n}, "the leaves rustle"),
                             ("fromto", at, "#{p}ms-rs", {"opacity": 0}, {"opacity": 1, "duration": .14, "yoyo": True, "repeat": n}, "")]
def TAIL(at, n=7): return ("to", at, "#{p}ms-tail", {"rotation": 12, "svgOrigin": "-60 -16", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the mouse's tail curls")
def TROT(at, dx, d): return ("walk", at, "hazel", dx, d)
def HIDE0(who): return ("fromto", 0.02, f"#{{p}}{who}_w", {"opacity": 0}, {"opacity": 0, "duration": .1}, "")
def SWAP(at, a, b, what): return [("to", at, f"#{{p}}{a}_w", {"opacity": 0, "duration": .08}, what), ("to", at, f"#{{p}}{b}_w", {"opacity": 1, "duration": .08}, "")]
def DRIFT(at, n="fe", dy=420, d=5.0): return [("to", at, f"#{{p}}{n}_w", {"y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, "the feather floats down"),
                                              ("to", at, f"#{{p}}{n}_w", {"x": "+=60", "rotation": 14, "duration": d / 4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")]
def RING(at, board, name): return ("fromto", at, f"#{{p}}{board}-{name}", {"opacity": 0}, {"opacity": 1, "duration": .3}, f"the {name} is ringed")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1920)
HC = lambda place, st=None, w=980, dx=-20, dy=-80: C(place, "hazel", "head", w, dx, dy, stage=st)       # Hazel whole, her face in the middle
HV = lambda place, st=None, h=1150, dx=-90, dy=40: V(place, "hazel", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=760: C(place, "milo", "body", w, -60, 30, stage=st)
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What sound did Milo's wings make? Whoosh, or tweet?", "right": "WHOOSH", "wrong": ["TWEET"],
     "rev": ("whoosh", "Whoosh! When most birds flap, the moving air makes a sound.", "WHOOSH!")},
    {"q": "Is an owl's flight noisy, or quiet?", "right": "QUIET", "wrong": ["NOISY"],
     "rev": ("whoosh", "Quiet! An owl can fly almost without a sound.", "QUIET!")},
    {"q": "What is on the front edge of an owl's feather? A little comb, or a little bell?", "right": "A COMB", "wrong": ["A BELL"],
     "rev": ("feather", "A little comb! Tiny, stiff points, all along the edge.", "A COMB!")},
    {"q": "How does an owl's feather feel? Soft, or prickly?", "right": "SOFT", "wrong": ["PRICKLY"],
     "rev": ("feather", "Soft! As soft as velvet, with a fringy edge.", "SOFT!")},
    {"q": "What did the owl hear from up in the air? A mouse in the leaves, or a drum?", "right": "A MOUSE", "wrong": ["A DRUM"],
     "rev": ("hear", "A mouse in the leaves! Quiet wings help her hear tiny sounds.", "A MOUSE!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: the owl gliding past the moon, no sound
    S("owlwood", (760, 380, 1200), "How do owls fly without a sound? Look! The owl glides past the moon. And listen... nothing at all!",
      q=True, tag="hook: the owl past the moon", actors=[OF(180, 420, .45)], cam2=(760, 380, 1080), pcam=(640, 420, 1250), pcam2=(640, 420, 1180),
      fx=[("to", 0.02, "#{p}owlf_w", {"x": "+=780", "y": "-=100", "duration": 8.0, "ease": "sine.inOut"}, "the owl glides on"), OFLAP(0.6, 3)],
      words=[("w:Look!", "LOOK!", .35, .75, .7, "pill", (.5, .32), .7), ("w:nothing", "SHHH...", .75, .72, .8, "sun", (.5, .7), .8)]),
    S("owlwood", BC("owlwood", TREE, 820), "I'm Milo the bluebird! When I fly, my wings go whoosh, whoosh. Tonight, Hazel and I want to know the owl's secret.", tag="hook: Milo",
      pcam=BV("owlwood", TREE), cam2=BC("owlwood", TREE, 680), pcam2=BV("owlwood", TREE, 820), hide=["owl", "hazel"], props=[WHOOSH(400, 470, .45)],
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy")] + GUST("w:whoosh,", "wh", 3) + [("hop", "w:Hazel", "milo"), ("hop", "w:secret.", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .6, "sun", (.5, .32), .7), ("w:whoosh,", "WHOOSH!", .3, .62, .7, "pill", (.5, .7), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the big old tree: the goal, Milo's whoosh, the owl's silent take-off, big wings, a feather falls
    S("owlwood", WIDE, "In the night wood, Hazel trots to the big old tree. Up on the long branch, the owl opens her big round eyes.", part=1, trans="iris", tag="the big old tree",
      actors=[HZ(260), OW()], pcam=(860, 640, 1800), cam2=(940, 560, 1760), pcam2=(860, 640, 1820),
      fx=[("face", 0.02, "hazel", "happy"), TROT(0.2, 300, 3.0), ("lookat", "w:branch,", "hazel", -14), ("hop", "w:eyes.", "hazel")],
      words=[("w:tree.", "THE BIG OLD TREE", .3, .25, .6, "pill", (.5, .3), .6), ("w:eyes.", "AWAKE!", .62, .3, .8, "sun", (.6, .45), .7)]),
    S("owlwood", HC("owlwood", TREE), "Good evening, Owl! Tonight I want to watch you fly. And I want to hear your wings go, too!", who="hazel", part=1, tag="Hazel: I want to hear your wings (the goal)",
      pcam=HV("owlwood", TREE), cam2=HC("owlwood", TREE, 900), pcam2=HV("owlwood", TREE, 1080), hide=["milo", "owl"],
      fx=[("face", 0.02, "hazel", "happy"), ("lookat", 0.02, "hazel", -14), ("nod", "w:Owl!", "hazel"), ("hop", "w:wings", "hazel")],
      words=[("w:hear", "HEAR THE WINGS!", .72, .22, .65, "sun", (.5, .32), .7)]),
    S("owlwood", (740, 620, 1500), "Here comes Milo, flap, flap, flap. Whoosh, whoosh! Hazel can hear him from far away.", part=1, tag="Milo flies in: whoosh",
      actors=[HZ(560), MI(-100, 380)], props=[WHOOSH(-200, 330, .5)], pcam=(720, 640, 1500), cam2=(740, 620, 1360), pcam2=(720, 640, 1440),
      fx=[("fly", 0.2, "milo", 860, 560, 4.2), MFLAP(0.2, 25), ("to", 0.2, "#{p}wh_w", {"x": "+=960", "y": "+=180", "duration": 4.2, "ease": "sine.inOut"}, "")]
         + GUST("w:Whoosh,", "wh", 3) + [("face", 0.02, "hazel", "wow"), ("lookat", "w:Hazel", "hazel", 8), ("face", "w:far", "hazel", "happy")],
      words=[("w:Whoosh,", "WHOOSH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("owlwood", HC("owlwood", TREE), "Milo, I heard you coming all the way from the pond! Your wings are so noisy.", who="hazel", part=1, tag="Hazel: I heard you",
      pcam=HV("owlwood", TREE), cam2=HC("owlwood", TREE, 900), pcam2=HV("owlwood", TREE, 1080), hide=["milo", "owl"],
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:coming", "hazel"), ("hop", "w:noisy.", "hazel")],
      words=[("w:noisy.", "SO NOISY!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("owlwood", BC("owlwood", [MI(860, 560)], 760), "That's what wings do! Now watch the owl take off. Her wings must be noisy, too.", part=1, tag="Milo: watch her take off",
      actors=[MI(860, 560)], pcam=BV("owlwood", [MI(860, 560)]), cam2=BC("owlwood", [MI(860, 560)], 680), pcam2=BV("owlwood", [MI(860, 560)], 820),
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:wings", 5), ("hop", "w:watch", "milo"), ("face", "w:noisy,", "milo", "wow")],
      words=[("w:watch", "WATCH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("owlwood", (1100, 480, 1300), "The owl opens her wide wings, and lifts off the branch. Hazel listens, very hard. Not one whoosh!", part=1, tag="the owl lifts off: silent",
      actors=[OW(), OF(1080, 560, .42)], pcam=(980, 520, 1500), cam2=(1100, 460, 1200), pcam2=(980, 520, 1440),
      fx=[HIDE0("owlf"), *SWAP("w:opens", "owl", "owlf", "her wings open"), OFLAP("w:lifts", 3), ("to", "w:lifts", "#{p}owlf_w", {"x": "-=240", "y": "-=90", "duration": 4.5, "ease": "sine.inOut"}, "the owl glides away")],
      words=[("w:whoosh!", "NOT ONE WHOOSH!", .3, .7, .65, "sun", (.5, .7), .65)]),
    S("owlwood", HC("owlwood", TREE), "I didn't hear a thing! Did she really fly? Yes, there she goes, over the trees!", who="hazel", part=1, tag="Hazel: I didn't hear a thing",
      pcam=HV("owlwood", TREE), cam2=HC("owlwood", TREE, 900), pcam2=HV("owlwood", TREE, 1080), hide=["milo", "owl"],
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", "w:really", "hazel", -14), ("face", "w:Yes,", "hazel", "happy"), ("hop", "w:trees!", "hazel")],
      words=[("w:thing!", "NOT A THING!", .72, .22, .75, "sun", (.5, .32), .75)]),
    S("owlwood", BC("owlwood", [MI(860, 560)], 760), "She's like a soft shadow in the moonlight. No flapping noise at all!", part=1, tag="Milo: like a soft shadow",
      actors=[MI(860, 560)], pcam=BV("owlwood", [MI(860, 560)]), cam2=BC("owlwood", [MI(860, 560)], 680), pcam2=BV("owlwood", [MI(860, 560)], 820),
      fx=[("face", 0.02, "milo", "wow"), ("lookat", 0.02, "milo", -10), ("face", "w:No", "milo", "happy"), ("hop", "w:all!", "milo")],
      words=[("w:shadow", "LIKE A SHADOW", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", **BOARD, say="When most birds flap, the moving air makes a sound. But an owl can fly almost silently.", part=1, tag="fact: most birds whoosh, the owl is silent",
      props=[WH_B()],
      fx=[("fromto", 0.02, "#{p}wb-wa,#{p}wb-wb,#{p}wb-wc", {"opacity": 0}, {"opacity": 1, "duration": .2, "stagger": {"each": .12, "repeat": 7, "yoyo": True}}, "whoosh lines"),
          ("to", 0.02, "#{p}wb-bm-wl,#{p}wb-bm-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": 21, "ease": "sine.inOut"}, "the bird flaps"),
          ("to", "w:owl", "#{p}wb-glide", {"x": "+=40", "y": "-=20", "duration": 3.0, "ease": "sine.inOut"}, "the owl glides")],
      words=[("w:flap,", "WHOOSH!", .28, .22, .6, "sun", (.27, .3), .42), ("w:silently.", "SHHH...", .72, .22, .6, "pill", (.73, .3), .42)]),
    S("paper", **BOARD, say="Look how big her wings are, next to her little body! So she can fly slowly, and glide, with only a few flaps.", part=1, tag="fact: big wings, slow glide",
      props=[BW_B()],
      fx=[RING("w:wings", "bb", "span"), RING("w:body!", "bb", "body"), ("to", "w:glide,", "#{p}bb", {"y": "-=16", "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:big", "BIG WINGS", .3, .24, .55, "sun", (.3, .3), .45), ("w:slowly,", "SLOW GLIDE", .72, .24, .55, "pill", (.7, .3), .45)]),
    S("owlwood", BC("owlwood", [MI(860, 560)], 760), "Big wings, slow and gentle. But how can they be so very quiet?", part=1, tag="Milo: but how so quiet?",
      actors=[MI(860, 560)], pcam=BV("owlwood", [MI(860, 560)]), cam2=BC("owlwood", [MI(860, 560)], 680), pcam2=BV("owlwood", [MI(860, 560)], 820),
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:Big", 3), ("face", "w:But", "milo", "wow")],
      words=[("w:quiet?", "HOW?", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("owlwood", (760, 600, 1400), "Just then, something soft comes floating down from the branch. Round and round it goes.", part=1, tag="a feather floats down",
      actors=[HZ(560), MI(860, 560)], props=[FEATHER(830, 360, .32)], pcam=(700, 640, 1500), cam2=(760, 600, 1240), pcam2=(700, 640, 1440),
      fx=DRIFT(0.2, "fe", 575, 6.0) + [("lookat", 0.02, "hazel", -14), ("lookat", "w:Round", "hazel", 4), ("face", 0.02, "milo", "wow")],
      words=[("w:soft", "SOMETHING SOFT", .3, .25, .6, "pill", (.5, .3), .6)]),
    S("owlwood", HC("owlwood", [HZ(560)]), "A feather! It must be the owl's. I'll take it somewhere bright, to look at it up close.", who="hazel", part=1, tag="Hazel: a feather! (part 1 ends)",
      actors=[HZ(560)], props=[FEATHER(810, 935, .26)], pcam=HV("owlwood", [HZ(560)]), cam2=HC("owlwood", [HZ(560)], 900), pcam2=HV("owlwood", [HZ(560)], 1080),
      fx=[("face", 0.02, "hazel", "wow"), ("hop", "w:feather!", "hazel"), ("face", "w:It", "hazel", "happy"), ("nod", "w:close.", "hazel")],
      words=[("w:feather!", "A FEATHER!", .72, .22, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: the feather in the moonlight: comb, smooth blue feather, fringe, velvet, Milo's try, a rustle
    S("nightforest", WIDE, "Hazel carries the feather to a patch of moonlight. Milo swoops down beside her, with a whoosh, whoosh, whoosh!", part=2, trans="iris", tag="the feather in the moonlight",
      actors=[HZ(400), MI(1500, 300)], props=[FEATHER(650, 935, .32), WHOOSH(1300, 230, .4)], pcam=(860, 640, 1800), cam2=(900, 560, 1720), pcam2=(860, 640, 1820),
      fx=[TROT(0.2, 340, 3.0), ("to", 0.2, "#{p}fe_w", {"x": "+=340", "duration": 3.0, "ease": "sine.inOut"}, "the feather goes along"),
          ("fly", "w:Milo", "milo", 1120, 600, 2.4), MFLAP("w:Milo", 13)] + GUST("w:whoosh,", "wh", 2) + [("hop", "w:her,", "milo"), ("face", 0.02, "hazel", "happy")],
      words=[("w:moonlight.", "MOONLIGHT", .3, .25, .6, "pill", (.5, .3), .6), ("w:whoosh,", "WHOOSH!", .75, .62, .7, "sun", (.62, .5), .6)]),
    S("paper_blue", **BOARD, say="Look at the front edge of an owl's wing feather. It has tiny, stiff points, like a little comb.", part=2, tag="fact: the comb on the front edge",
      props=[FE_B()], fx=[RING("w:edge", "fb", "pcomb"), ("to", "w:comb.", "#{p}fb-f-comb", {"y": "-=8", "duration": .2, "yoyo": True, "repeat": 3}, "")],
      words=[("w:comb.", "A LITTLE COMB", .5, .78, .55, "sun", (.5, .3), .45)]),
    S("nightforest", HC("nightforest", FOREST), "A comb, on a feather! Milo, does your feather have a comb, too?", who="hazel", part=2, tag="Hazel: does yours have a comb?",
      pcam=HV("nightforest", FOREST), cam2=HC("nightforest", FOREST, 900), pcam2=HV("nightforest", FOREST, 1080), hide=["milo"], props=[FEATHER(1010, 935, .26)],
      fx=[("face", 0.02, "hazel", "wow"), ("hop", "w:comb,", "hazel"), ("face", "w:Milo,", "hazel", "happy"), ("nod", "w:too?", "hazel")],
      words=[("w:Milo,", "YOURS?", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("nightforest", (1100, 620, 1000), "Let me look. No, mine is smooth, all the way along. A nice, straight edge.", part=2, tag="Milo: mine is smooth",
      actors=[MI(1120, 600)], props=[BLUE(940, 740, .3), FEATHER(1260, 740, .3)], pcam=(1100, 640, 1150), cam2=(1100, 620, 900), pcam2=(1100, 640, 1080),
      fx=[("face", 0.02, "milo", "happy"), ("lookat", "w:look.", "milo", 8), ("hop", "w:smooth,", "milo"), ("nod", "w:edge.", "milo")],
      words=[("w:smooth,", "SMOOTH", .3, .3, .8, "sun", (.5, .68), .8)]),
    S("nightforest", HC("nightforest", FOREST), "Smooth for you, and a little comb for the owl! What else is special about her feather?", who="hazel", part=2, tag="Hazel: what else?",
      pcam=HV("nightforest", FOREST), cam2=HC("nightforest", FOREST, 900), pcam2=HV("nightforest", FOREST, 1080), hide=["milo"], props=[FEATHER(1010, 935, .26)],
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:you,", "hazel"), ("hop", "w:owl!", "hazel"), ("lookat", "w:feather?", "hazel", 6)],
      words=[("w:else", "WHAT ELSE?", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("paper_pink", **BOARD, say="Now the back edge. It is soft and fringy, like the end of a woolly scarf.", part=2, tag="fact: the soft fringe on the back edge",
      props=[FE_B()], fx=[RING("w:back", "fb", "pfringe"), ("to", "w:fringy,", "#{p}fb-f-fringe", {"x": "+=6", "duration": .25, "yoyo": True, "repeat": 5}, "the fringe sways")],
      words=[("w:fringy,", "SOFT FRINGE", .5, .2, .55, "pill", (.5, .3), .45)]),
    S("paper", **BOARD, say="And the whole feather is soft, like velvet. The comb, the fringe and the velvet help quiet the air, so the wing makes almost no sound.", part=2, tag="fact: velvet, together they quiet the air",
      props=[FE_B()], fx=[RING("w:velvet.", "fb", "psoft"), RING("w:comb,", "fb", "pcomb"), RING("w:fringe", "fb", "pfringe"),
                          ("to", "w:velvet.", "#{p}fb-f-soft", {"opacity": .3, "duration": .3, "yoyo": True, "repeat": 3}, "the velvet shines")],
      words=[("w:velvet.", "SOFT AS VELVET", .5, .2, .55, "sun", (.5, .3), .45), ("w:sound.", "SHHH...", .82, .78, .55, "pill", (.7, .72), .45)]),
    S("nightforest", HC("nightforest", FOREST), "Ooh, it's so soft! Like the fluffiest blanket in my nest.", who="hazel", part=2, tag="Hazel: so soft",
      pcam=HV("nightforest", FOREST), cam2=HC("nightforest", FOREST, 900), pcam2=HV("nightforest", FOREST, 1080), hide=["milo"], props=[FEATHER(1010, 935, .26)],
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:soft!", "hazel"), ("hop", "w:fluffiest", "hazel")],
      words=[("w:soft!", "SO SOFT!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("nightforest", BC("nightforest", FOREST, 760), "Then I want to try a quiet flight, too. Watch me, Hazel! Not one single peep.", part=2, tag="Milo: I'll try a quiet flight",
      pcam=BV("nightforest", FOREST), cam2=BC("nightforest", FOREST, 680), pcam2=BV("nightforest", FOREST, 820), hide=["hazel"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quiet", "milo"), MFLAP("w:Watch", 3), ("face", "w:peep.", "milo", "wow")],
      words=[("w:quiet", "QUIET FLIGHT", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("nightforest", WIDE, "Milo flaps softly, very softly, up into the air. But his wings still go whoosh, whoosh!", part=2, tag="Milo's try: still a whoosh",
      actors=[HZ(760), MI(1120, 600)], props=[FEATHER(1010, 935, .26), WHOOSH(1250, 330, .4)], pcam=(960, 560, 1800), cam2=(960, 560, 1720), pcam2=(960, 560, 1820),
      fx=[("fly", 0.3, "milo", 1180, 380, 3.0), MFLAP(0.3, 15), ("to", 0.3, "#{p}wh_w", {"y": "-=200", "duration": 3.0, "ease": "sine.inOut"}, "")] + GUST("w:whoosh,", "wh", 3)
         + [("face", 0.02, "hazel", "happy"), ("lookat", "w:up", "hazel", -10)],
      words=[("w:whoosh,", "WHOOSH!", .3, .3, .8, "sun", (.45, .32), .8)]),
    S("nightforest", HC("nightforest", FOREST), "Still a little whoosh, Milo! Try flapping less, and gliding slowly, just like the owl does.", who="hazel", part=2, tag="Hazel: glide like the owl",
      pcam=HV("nightforest", FOREST), cam2=HC("nightforest", FOREST, 900), pcam2=HV("nightforest", FOREST, 1080), hide=["milo"], props=[FEATHER(1010, 935, .26)],
      fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:whoosh,", "hazel"), ("lookat", "w:gliding,", "hazel", -10), ("nod", "w:owl.", "hazel")],
      words=[("w:gliding,", "GLIDE!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("nightforest", (1000, 600, 1600), "Milo spreads his wings wide, and glides. Just a tiny whoosh this time. Then Hazel's ears twitch.", part=2, tag="Milo glides: a tiny whoosh",
      actors=[HZ(760), MI(1300, 380)], props=[FEATHER(1010, 935, .26)], pcam=(900, 620, 1600), cam2=(1000, 620, 1480), pcam2=(900, 620, 1540),
      fx=[("fly", 0.3, "milo", 700, 480, 4.4), ("face", 0.02, "milo", "happy"), ("face", "w:Then", "hazel", "wow"), ("hop", "w:twitch.", "hazel")],
      words=[("w:tiny", "a tiny whoosh", .72, .25, .55, "pill", (.66, .3), .5)]),
    S("nightforest", HC("nightforest", FOREST), "Shh, Milo! Something tiny is rustling in the leaves, over by the old log.", who="hazel", part=2, tag="Hazel: something is rustling (part 2 ends)",
      pcam=HV("nightforest", FOREST), cam2=HC("nightforest", FOREST, 900), pcam2=HV("nightforest", FOREST, 1080), hide=["milo"], props=[FEATHER(1010, 935, .26)],
      fx=[("face", 0.02, "hazel", "wow"), ("nod", "w:Shh,", "hazel"), ("lookat", "w:rustling", "hazel", 6), ("face", "w:log.", "hazel", "happy")],
      words=[("w:rustling", "RUSTLE...", .72, .22, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: the glade: the mouse, the owl glides over and hears, the mouse goes home, the owl lands behind Hazel, the callback
    S("logglade", WIDE, "Hazel and Milo tiptoe to the old log. In a pile of leaves, a little mouse is nibbling seeds.", part=3, trans="iris", tag="the glade: a mouse",
      actors=[HZ(360), MI(160, 560)], props=[MOUSE(), LOG()], pcam=(900, 640, 1900), cam2=(1040, 560, 1720), pcam2=(900, 640, 1920),
      fx=[TROT(0.2, 300, 3.4), ("fly", 0.2, "milo", 520, 600, 3.4), ("face", 0.02, "hazel", "happy")] + RUSTLE("w:leaves,", 9) + [TAIL(0.2, 9)],
      words=[("w:mouse", "A LITTLE MOUSE", .7, .3, .6, "sun", (.6, .45), .6)]),
    S("logglade", HC("logglade", [HZ(660)]), "A tiny mouse! Its little feet go rustle, rustle, in the dry leaves.", who="hazel", part=3, tag="Hazel: a tiny mouse",
      actors=[HZ(660)], pcam=HV("logglade", [HZ(660)]), cam2=HC("logglade", [HZ(660)], 900), pcam2=HV("logglade", [HZ(660)], 1080),
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", 0.02, "hazel", 6), ("face", "w:Its", "hazel", "happy"), ("nod", "w:rustle,", "hazel")],
      words=[("w:rustle,", "RUSTLE, RUSTLE", .72, .22, .65, "sun", (.5, .32), .65)]),
    S("logglade", BC("logglade", [MI(520, 600)], 760), "Shh. We'll keep very still, so we don't bother it. It's busy with its supper.", part=3, tag="Milo: we keep still",
      actors=[MI(520, 600)], pcam=BV("logglade", [MI(520, 600)]), cam2=BC("logglade", [MI(520, 600)], 680), pcam2=BV("logglade", [MI(520, 600)], 820),
      fx=[("face", 0.02, "milo", "happy"), ("nod", "w:Shh.", "milo"), ("lookat", "w:busy", "milo", 8)],
      words=[("w:still,", "KEEP STILL", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("logglade", (980, 500, 1920), "High above, the owl glides over the glade. She hardly flaps, and makes no sound. And she hears every tiny rustle.", part=3, tag="the owl glides over and hears",
      actors=[OF(200, 260, .4), HZ(660), MI(520, 600)], props=[MOUSE(), LOG()], pcam=(860, 620, 1900), cam2=(980, 520, 1800), pcam2=(800, 660, 1780),
      fx=[("to", 0.02, "#{p}owlf_w", {"x": "+=1300", "duration": 8.5, "ease": "sine.inOut"}, "the owl glides over"), OFLAP("w:flaps,", 1)] + RUSTLE("w:hears", 7),
      words=[("w:sound.", "NO SOUND", .42, .45, .6, "pill", (.68, .33), .75), ("w:rustle.", "RUSTLE!", .82, .55, .6, "sun", (.72, .55), .8)]),
    S("paper_blue", **BOARD, say="Quiet flight helps an owl hear the little sounds of her food down below, even while she flies.", part=3, tag="fact: quiet flight helps her hear",
      props=[HE_B()],
      fx=[("fromto", "w:hear", "#{p}hb-snda,#{p}hb-sndb,#{p}hb-sndc", {"opacity": 0}, {"opacity": 1, "duration": .25, "stagger": {"each": .25, "repeat": 5, "yoyo": True}}, "the little sounds rise"),
          RING("w:owl", "hb", "ear"), ("to", 0.2, "#{p}hb-ho-wl,#{p}hb-ho-wr", {"scaleY": .8, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 3}, "")],
      words=[("w:little", "LITTLE SOUNDS", .72, .24, .5, "sun", (.7, .3), .42), ("w:flies.", "SHHH...", .28, .7, .5, "pill", (.3, .7), .42)]),
    S("logglade", BC("logglade", [MI(520, 600)], 760), "If I flew up there, my whoosh would cover up that tiny rustle!", part=3, tag="Milo: my whoosh would cover it",
      actors=[MI(520, 600)], pcam=BV("logglade", [MI(520, 600)]), cam2=BC("logglade", [MI(520, 600)], 680), pcam2=BV("logglade", [MI(520, 600)], 820),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:whoosh", 3), ("face", "w:rustle!", "milo", "happy"), ("hop", "w:rustle!", "milo")],
      words=[("w:whoosh", "WHOOSH?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("logglade", (1300, 780, 900), "The mouse finishes its seeds, and scurries home, into its snug little log. Good night, mouse!", part=3, tag="the mouse goes home",
      actors=[HZ(660)], props=[MOUSE(), LOG()], pcam=(1300, 760, 1100), cam2=(1300, 780, 820), pcam2=(1300, 760, 1040),
      fx=[TAIL(0.2, 3), ("to", "w:scurries", "#{p}ms_w", {"x": "+=250", "scale": .3, "opacity": 0, "duration": 1.2, "ease": "power1.in"}, "into the log")],
      words=[("w:home,", "HOME!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("logglade", (700, 600, 1300), "The owl glides round, and lands without a sound, right behind Hazel. Hazel turns around.", part=3, tag="the owl lands behind Hazel",
      actors=[HZ(660), OF(1200, 300, .4), ("owl2", "owl", 300, G, .55, False)], pcam=(700, 600, 1800), cam2=(680, 640, 1200), pcam2=(680, 640, 1700),
      fx=[HIDE0("owl2"), ("to", 0.2, "#{p}owlf_w", {"x": "-=900", "y": "+=440", "duration": 3.0, "ease": "sine.inOut"}, "the owl glides down"), *SWAP("w:lands", "owlf", "owl2", "she lands"),
          ("face", 0.02, "hazel", "happy"), ("lookat", "w:turns", "hazel", -4), ("face", "w:turns", "hazel", "wow")],
      words=[("w:sound,", "NOT A SOUND!", .3, .25, .65, "sun", (.5, .3), .65)]),
    S("logglade", (520, 720, 1000), "Oh! Hello, Owl! I didn't hear you land at all. Your wings are like a whisper!", who="hazel", part=3, tag="Hazel: I didn't hear you land",
      actors=[HZ(660), ("owl2", "owl", 300, G, .55, False)], pcam=(540, 700, 1250), cam2=(520, 720, 920), pcam2=(540, 700, 1200),
      fx=[("face", 0.02, "hazel", "wow"), ("hop", "w:Oh!", "hazel"), ("face", "w:Hello,", "hazel", "happy"), ("nod", "w:whisper!", "hazel")],
      words=[("w:whisper!", "A WHISPER!", .72, .22, .75, "sun", (.5, .32), .75)]),
    S("logglade", (300, 640, 900), "The owl blinks her big round eyes at Hazel, and fluffs up her soft feathers. Hello, friend.", part=3, tag="the owl blinks hello",
      actors=[("owl2", "owl", 300, G, .55, False)], pcam=(300, 700, 1000), cam2=(300, 640, 800), pcam2=(300, 700, 940),
      fx=[("to", "w:blinks", "#{p}owl2-eyeL,#{p}owl2-eyeR", {"scaleY": .1, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 1}, "owl2 blinks"), ("to", "w:fluffs", "#{p}owl2-body", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 1}, "she fluffs up"),
          ("to", "w:friend.", "#{p}owl2-eyeL,#{p}owl2-eyeR", {"scaleY": .1, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 1}, "owl2 blinks")],
      words=[("w:blinks", "BLINK, BLINK", .78, .3, .6, "sun", (.5, .3), .6)]),
    S("logglade", BC("logglade", [MI(1000, 600)], 760), "So that's how owls fly without a sound: big wings, slow glides, and soft feathers with a comb and a fringe.", part=3, tag="Milo: the secret",
      actors=[MI(1000, 600)], pcam=BV("logglade", [MI(1000, 600)], 1300), cam2=BC("logglade", [MI(1000, 600)], 680), pcam2=BV("logglade", [MI(1000, 600)], 1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:wings,", "milo"), MFLAP("w:glides,", 3), ("face", "w:soft", "milo", "wow"),
          ("face", "w:comb", "milo", "happy"), ("hop", "w:fringe.", "milo")],
      words=[("w:wings,", "BIG WINGS", .3, .25, .7, "sun", (.3, .3), .55), ("w:glides,", "SLOW GLIDES", .25, .48, .62, "pill", (.66, .37), .55),
             ("w:feathers", "SOFT FEATHERS", .3, .7, .7, "sun", (.38, .44), .52)]),
    S("logglade", HC("logglade", [HZ(660)]), "And thank you for your feather, Owl. I'll keep it in my leafy nest, as soft as can be.", who="hazel", part=3, tag="Hazel: I'll keep the feather",
      actors=[HZ(660)], props=[FEATHER(900, 935, .26)], pcam=HV("logglade", [HZ(660)]), cam2=HC("logglade", [HZ(660)], 900), pcam2=HV("logglade", [HZ(660)], 1080),
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:Owl.", "hazel"), ("hop", "w:nest,", "hazel")],
      words=[("w:nest,", "MY NEST!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("owlwood", WIDE, "The owl flies back to her branch. And this time, Milo glides in and lands beside her, with only a tiny whoosh.", part=3, trans="iris", tag="back at the tree (callback)",
      actors=[HZ(560), OF(300, 300, .42), OW(), MI(1700, 300)], pcam=(860, 600, 1900), cam2=(960, 560, 1720), pcam2=(860, 600, 1920),
      fx=[HIDE0("owl"), ("to", 0.2, "#{p}owlf_w", {"x": "+=780", "y": "+=260", "duration": 2.6, "ease": "sine.inOut"}, "the owl flies to her branch"),
          *SWAP("w:branch.", "owlf", "owl", "she lands on her branch"), ("fly", "w:Milo", "milo", 1260, 600, 3.0), ("face", 0.02, "hazel", "happy"), ("hop", "w:whoosh.", "hazel")],
      words=[("w:tiny", "a tiny whoosh", .3, .55, .55, "pill", (.5, .3), .55)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about the owl's quiet night flight?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:flight?", "milo", 2)])]
QB = {"whoosh": ("paper_blue", lambda: WH_B(690, .58), [("fromto", 0.3, "#{p}wb-wa,#{p}wb-wb,#{p}wb-wc", {"opacity": 0}, {"opacity": 1, "duration": .2, "stagger": {"each": .12, "repeat": 5, "yoyo": True}}, "whoosh lines")]),
      "feather": ("paper", lambda: FE_B(690, .58), [("to", 0.3, "#{p}fb-f-soft", {"opacity": .3, "duration": .3, "yoyo": True, "repeat": 3}, "the velvet shines")]),
      "hear": ("paper_pink", lambda: HE_B(690, .58), [("fromto", 0.3, "#{p}hb-snda,#{p}hb-sndb,#{p}hb-sndc", {"opacity": 0}, {"opacity": 1, "duration": .25, "stagger": {"each": .25, "repeat": 5, "yoyo": True}}, "the little sounds rise")])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("owlwood", (900, 560, 1700), "Thank you, Owl and Hazel, for a quiet night of flying! Sleep well when the sun comes up, little friends.", tag="goodbye Owl and Hazel",
      actors=[HZ(560), OW(), MI(1260, 600)], pcam=(900, 620, 1800), cam2=(900, 560, 1560),
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), ("hop", "w:quiet", "hazel"), ("nod", "w:Sleep", "hazel"), ("to", "w:sun", "#{p}owl-eyeL,#{p}owl-eyeR", {"scaleY": .1, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 1}, "owl blinks"), ("hop", "w:friends.", "milo")],
      words=[("w:Thank", "THANK YOU!", .3, .25, .8, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep60_short1", "title": "Why Can't You Hear an Owl Flying?", "band": ("WHY CAN'T YOU", "HEAR IT?"), "thumb_text": "NOT A PEEP!", "part": 1,
     "extra_first": [S("owlwood", (1000, 420, 1000), "Why can't you hear an owl, when she flies right over you?", part=1, q=True, tag="hook: why no sound?",
                       actors=[OF(700, 520, .42)], pcam=(1000, 480, 1150), cam2=(1000, 420, 900), pcam2=(1000, 480, 1100),
                       fx=[("to", 0.02, "#{p}owlf_w", {"x": "+=300", "y": "-=60", "duration": 5.0, "ease": "sine.inOut"}, "the owl glides"), OFLAP(0.5, 1)],
                       words=[("w:you?", "?", .3, .3, 1.4, "sun", (.3, .6), 1.5)])]},
    {"id": "zc_ep60_short2", "title": "What Is Special About an Owl Feather?", "band": ("WHAT'S ON THIS", "FEATHER?"), "thumb_text": "A COMB?!", "part": 2,
     "extra_first": [S("nightforest", (900, 760, 1000), "What is so special about one soft owl feather?", part=2, q=True, tag="hook: a special feather?",
                       actors=[HZ(760)], props=[FEATHER(1010, 935, .3)], pcam=(860, 740, 1250), cam2=(900, 760, 900), pcam2=(860, 740, 1200),
                       fx=[("to", 0.2, "#{p}fe_w", {"y": "-=12", "duration": 1.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the feather lifts in the air"), ("face", 0.02, "hazel", "wow")],
                       words=[("w:feather?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep60_short3", "title": "How Does an Owl Hear a Tiny Mouse?", "band": ("WHO HEARS", "THE MOUSE?"), "thumb_text": "RUSTLE!", "part": 3,
     "extra_first": [S("logglade", (1250, 780, 900), "Who can hear one tiny mouse, from way up high?", part=3, q=True, tag="hook: who hears the mouse?",
                       actors=[HZ(660)], props=[MOUSE(), LOG()], pcam=(1250, 760, 1400), cam2=(1250, 780, 800), pcam2=(1250, 760, 1340),
                       fx=RUSTLE(0.2, 13) + [TAIL(0.2, 7)],
                       words=[("w:high?", "?", .3, .3, 1.4, "sun", (.3, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep60": {"place": "owlwood", "cam": (560, 300, 1100), "actors": [], "props": [(A.owl_thumb, 520, 210, .9)],
                "words": [("SHHH!", 1380, 860, 190, "sun", -5)]},
    "zc_ep60_short1": {"place": "owlwood", "cam": (700, 420, 1000), "actors": [("owl_fly", 700, 600, .5, False, "")],
                       "words": [("NOT A PEEP!", 540, 1640, 140, "sun")]},
    "zc_ep60_short2": {"place": "nightforest", "cam": (900, 760, 1000), "actors": [], "props": [(A.feather, 900, 700, .85)],
                       "words": [("A COMB?!", 540, 1640, 160, "sun")]},
    "zc_ep60_short3": {"place": "logglade", "cam": (1300, 760, 900), "actors": [], "props": [(A.mouse, 1230, 900, 1.4), (A.logdoor, 1600, 900, .8)],
                       "words": [("RUSTLE!", 540, 1640, 170, "sun")]},
}
