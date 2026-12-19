"""zc_ep54: "How Does a Polar Bear Keep Its Fur Clean?" - a cartoon fact lesson (2D, Arctic week: Poppy the polar bear cub and her Mama),
told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside
it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact
lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one afternoon on the sea ice, from a messy lunch to a clean, dry, warm cub. Cold open on the promise: Poppy's messy nose and paws.
Milo says his name, the main intro. Part 1 (after lunch): Poppy wants to slide down the big snow hill with Milo (the goal), but she is messy;
Mama: first we get clean, because clean fur keeps a polar bear warm (messy, wet fur does not); Poppy licks her paws, her chest and her nose
clean; but the spot on her back is too far to reach, SO Mama takes her to the edge of the ice. Part 2 (a different kind of problem): Mama
slides into the calm sea; after a meal polar bears often wash by taking a swim; Poppy paddles and the spot washes off her back; she climbs out
dripping wet, and wet fur does not keep her warm; Mama shakes the water off, Poppy shakes too (and gives Milo a shower); still a little damp,
SO Mama takes her to "the best towel in the Arctic". Part 3: there is no towel, only snow; Mama rolls on her back in the snow, Poppy too:
polar bears dry off by rolling in the snow, like a towel, and it cleans their fur too; Poppy is dry and fluffy; Mama gives her ears a lick
(mother polar bears lick their cubs to keep them clean); at last the slide down the snow hill (the goal); evening, Poppy snuggles up to Mama,
clean, dry and warm (callback to the messy first scene). Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Nobody is hurt, lost, scared or alone: Mama is with Poppy the whole time, the sea is calm, Poppy is never cold or in danger ("wet fur doesn't
keep you warm" is said before she shakes and rolls dry), the shower for Milo is a laugh.

FACTS, read at the source on Dec 19 2026, about 2:20 AM ET (pages found by a web search and read by the session's page reader, which quoted these
verbatim, each under 125 characters; all five loaded):
 [PBI]  Polar Bears International, Polar bear behavior (polarbearsinternational.org/polar-bears/behavior): "In winter, polar bears clean themselves
        with snow (and with water, when available)."; "spend up to 15 minutes washing off, licking their paws, chests, and muzzles."; "Polar bears
        like to be clean and dry because matted, dirty, and wet fur is a poor insulator."; "They then dry themselves by shaking off excess water
        and rubbing their fur in the snow."; "Mother polar bears lick their cubs to keep them clean."
 [WWF]  World Wildlife Fund, "Why do polar bears have white fur? And 10 other polar bear facts": "After feeding, polar bears will usually wash
        themselves by taking a swim or rolling in the snow."; "Polar bears like to keep clean because it helps the insulating properties of their
        fur."; "cubs live with their mothers for about 28 months."
 [SDZ]  San Diego Zoo Wildlife Alliance, "21 Cool Polar Bear Facts": "4. Polar bears clean themselves by rolling in the snow."
 [PBS]  PBS Nature, "Snow Bears | How Polar Bears Dry Off": "Polar bears have their own special (and adorable) way of drying off after a swim -
        rolling around in the snow!"
 [BM]   Burke Museum, "The Last Polar Bear" (an archived site, 2018): "Polar bears use snow like a towel. First they shake off the water; then they
        roll in the snow to dry off."
 Said as: polar bears like to be clean and dry; messy, wet fur does not keep them warm, clean, dry fur does [PBI, WWF]; a polar bear washes by
 licking its paws, its chest and its muzzle [PBI]; after eating, polar bears often wash by taking a swim [WWF, PBI]; they shake off the water
 [PBI, BM]; they dry off by rolling in the snow, the snow is like a towel [BM, PBS, PBI], and rolling in the snow cleans their fur too [SDZ, WWF,
 PBI]; mother polar bears lick their cubs to keep them clean [PBI].
 Read but NOT said: the fur's hollow, clear hairs and black skin (told in zc_ep13), 15 minutes, rolling to cool off, the 28 months.
 Not facts, said as what happens in THIS story: the lunch (no food named), the slide, Milo's shower, the evening snuggle. Poppy learned to swim
 in za_ep34 (Dec 5) and slid down the snow hill in za_ep10 (Nov 20); this lesson tells how she keeps her fur clean.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep10 as A10         # snowhill, snowbottom, arctic_eve, bear_slide, spray, hill_y
import art_zc_ep13 as A13         # water_front, splash, drops
import art_zc_ep27 as A27         # bear_swim, arctic_sea
import art_za_ep34 as A34         # iceedge
import art_zc_ep54 as A           # the messy cub, the cub on its back, the boards, snow puffs, sparkles, shake drops
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-53's helper)."""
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


EP = {"id": "zc_ep54", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "mama": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "How Does a Polar Bear Keep Its Fur Clean?", "thumb_text": "ROLL!", "series": "Animal Facts with Milo",
      "description": ("How does a polar bear keep its fur clean? After a messy lunch on the sea ice, Poppy the polar bear cub wants to go sliding, "
                      "but Mama says: first, we get clean! Spend one afternoon with Poppy, Mama and Milo the bluebird: a gentle Arctic animal "
                      "story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that polar bears like to keep their fur clean and dry, because messy, wet fur does not keep them warm; that a "
                      "polar bear washes by licking its paws, its chest and its muzzle; that after eating, polar bears often wash by taking a "
                      "swim; that they shake the water off; that they dry off by rolling in the snow, which works like a towel and cleans their "
                      "fur too; and that mother polar bears lick their cubs to keep them clean.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPolar Bears International (Polar bear behavior); World Wildlife Fund (Polar bear facts); "
                      "San Diego Zoo Wildlife Alliance (21 Cool Polar Bear Facts); PBS Nature (How Polar Bears Dry Off); Burke Museum (The Last "
                      "Polar Bear)."),
      "tags": ["how does a polar bear keep its fur clean", "polar bear for kids", "polar bear facts for kids", "polar bear cub", "polar bear",
               "arctic animals for kids", "how animals keep clean", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Poppy the polar bear", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
GND = 930                                 # arctic, arctic_eve: the snow where the bears stand
EG = 858                                  # iceedge: the top of the ice shelf
IS = A34.ICE_SEA                          # iceedge: the water line (905)
SY = A27.SEA_Y                            # arctic_sea: the water line (600)
SB = 935                                  # snowbottom: the flat snow
HY = A10.hill_y
PB = lambda x, y=GND, s=.6, f=False, k="bear": ("poppy", k, x, y, s, f)               # Poppy standing (k: bear / bear_mess / bear_messback)
PS = lambda x, y=SY + 129, s=.6, k="bear_swim": ("poppy", k, x, y, s, False)         # Poppy swimming
PK = lambda x, y=SB, s=.6, f=False: ("poppy", "bear_back", x, y, s, f)               # Poppy on her back in the snow
MB = lambda x, y=GND, s=1.0, f=True: ("mama", "bear", x, y, s, f)                     # Mama standing (faces left)
MS = lambda x, y=SY + 215, s=1.0, f=False: ("mama", "bear_swim", x, y, s, f)          # Mama swimming
MK = lambda x, y=SB, s=.9, f=True: ("mama", "bear_back", x, y, s, f)                  # Mama on her back in the snow
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
SL = lambda x, s=.5: ("poppy", "bear_slide", x, HY(x), s)
LUNCH = [PB(620, GND, .6, False, "bear_mess"), MB(1360), MI(360, 520)]
EDGE = [PB(700, EG, .6, False, "bear_messback"), MS(1440, IS + 215, 1.0, True), MI(380, 560)]
SEA = [PS(640, SY + 129, .6, "bear_swim_mess"), MS(1120), MI(1000, 300)]
DRIP = [PB(760, EG), MB(360, EG, .9, False), MI(1180, 560)]
SNOW = [PB(1150, SB), MB(1640, SB, .9), MI(1420, 470)]
STAGES = {
    "arctic": LUNCH, "iceedge": EDGE, "arctic_sea": SEA, "snowbottom": SNOW,
    "snowhill": [SL(900), MI(1250, 420, .55)],
    "arctic_eve": [PB(800), MB(1460), MI(1120, 420)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
WATER = lambda: prop("wf", A13.water_front, 2580, IS, 1.0)
SPLASH = lambda x, y, s=.8: prop("sp", A13.splash, x, y, s, True)
DRIPS = lambda x, y, s=.5: prop("dr", A13.drops, x, y, s)
SHAKE = lambda x, y, s=.7: prop("sd", A.shakedrops, x, y, s, True)
PUFF = lambda x, y, s=.6, n="pf": prop(n, A.snowpuff, x, y, s, True)
SPARK = lambda x, y, s=.6, n="sk": prop(n, A.sparkle, x, y, s, True)
SPRAY = lambda x, y, s=.5: prop("sy", A10.spray, x, y, s, True)
CLEAN_B = lambda y=560, s=.76: prop("cb", A.cleanboard, 960, y, s)
LICK_B = lambda y=560, s=.76: prop("lb", A.lickboard, 960, y, s)
SWIM_B = lambda y=560, s=.76: prop("wb", A.swimboard, 960, y, s)
ROLL_B = lambda y=560, s=.76: prop("rb", A.rollboard, 960, y, s)

PAW_O = "140 -150"
def LICK(at, n=3, who="poppy"):            # the near front paw comes up to the mouth and down again, n times
    return [("to", at, f"#{{p}}{who}-fl", {"rotation": -118, "svgOrigin": PAW_O, "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .25, "ease": "sine.inOut"}, f"{who} licks her paw"),
            ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .1, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .55}, "")]
def GONE(at, part, what="it washes off", who="poppy", d=.9): return ("to", at, f"#{{p}}{who}-{part}", {"opacity": 0, "duration": d}, what)
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def POP(at, name, n=3, what="it pops"): return ("fromto", at, f"#{{p}}{name}_w", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1.12, "duration": .3, "yoyo": True, "repeat": 2 * n - 1}, what)
def WOBBLE(at, who="poppy", n=12, deg=7, o="0 -200"): return ("to", at, f"#{{p}}{who}", {"rotation": deg, "svgOrigin": o, "duration": .07, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} shakes")
def WRIGGLE(at, who="poppy", n=7, deg=9): return [("to", at, f"#{{p}}{who}", {"rotation": deg, "svgOrigin": "0 -40", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} wriggles on her back"),
                                                  ("to", at, f"#{{p}}{who}-fl,#{{p}}{who}-bl", {"rotation": 18, "svgOrigin": "0 -190", "duration": .2, "yoyo": True, "repeat": 2 * n + 1, "ease": "sine.inOut"}, "paws kick")]
def PADDLE(at, n=3, who="poppy"):          # zc_ep27 / za_ep34's stroke
    return [("to", at, f"#{{p}}{who}-fl", {"rotation": 62, "svgOrigin": "140 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who}'s front paw paddles"),
            ("to", at, f"#{{p}}{who}-fl2", {"rotation": 50, "svgOrigin": "96 -170", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut", "delay": .34}, "")]
def BOB(at, n=2, who="poppy", dy=16): return ("to", at, f"#{{p}}{who}", {"y": f"-={dy}", "duration": .42, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} bobs")
def GLIDE(at, dx=120, d=2.0, who="poppy"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} swims forward")
SLIDE = lambda at, x0, x1, d: ("to", at, "#{p}poppy_w", {"x": f"+={x1 - x0}", "y": f"+={HY(x1) - HY(x0)}", "duration": d, "ease": "sine.inOut"}, "Poppy slides down")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1920)
PC = lambda place, st=None, w=820, dx=-120, dy=30: C(place, "poppy", "head", w, dx, dy, stage=st)        # Poppy's face, room for words on the left
PV = lambda place, st=None, h=1150, dx=-40, dy=60: V(place, "poppy", "head", h, dx, dy, stage=st)
MC = lambda place, st=None, w=900, dx=120, dy=40: C(place, "mama", "head", w, dx, dy, stage=st)          # Mama (faces left), room on the right
MV = lambda place, st=None, h=1300, dx=40, dy=80: V(place, "mama", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=760: C(place, "milo", "body", w, -60, 30, stage=st)
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "How did Poppy clean her paws and her nose? Did she lick them, or brush them?", "right": "LICK", "wrong": ["BRUSH"],
     "rev": ("lick", "She licked them! Lick, lick, lick, all clean.", "LICK, LICK!")},
    {"q": "Where did Poppy wash the messy spot off her back? In the sea, or in a bath?", "right": "THE SEA", "wrong": ["A BATH"],
     "rev": ("swim", "In the sea! A swim washes a polar bear's fur clean.", "THE SEA!")},
    {"q": "What did Poppy use for a towel? Soft snow, or a big leaf?", "right": "SNOW", "wrong": ["A LEAF"],
     "rev": ("roll", "Soft snow! She rolled and rolled, and dried right off.", "SNOW!")},
    {"q": "What does clean, dry fur do for a polar bear? Keep it warm, or make it fly?", "right": "WARM", "wrong": ["FLY"],
     "rev": ("clean", "It keeps it warm! Clean, dry fur is a cozy coat.", "WARM!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Poppy's messy nose and paws
    S("arctic", PC("arctic", LUNCH, 760, -80, 40), "How does a polar bear keep its fur clean? Look at Poppy! Her nose is messy, and her paws are messy, too!",
      q=True, tag="hook: messy Poppy", hide=["mama", "milo"], cam2=PC("arctic", LUNCH, 680, -80, 40),
      pcam=PV("arctic", LUNCH, 1050, -40, 80), pcam2=PV("arctic", LUNCH, 980, -40, 80),
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:nose", 14), ("hop", "w:paws", "poppy"), LOOK("w:too!", 0), ("nod", "w:too!", "poppy")],
      words=[("w:clean?", "CLEAN?", .3, .3, .8, "sun", (.5, .32), .8), ("w:messy,", "MESSY!", .3, .62, .7, "pill", (.3, .62), .6)]),
    S("arctic", BC("arctic", LUNCH, 820), "I'm Milo the bluebird! Today, Poppy and I find out how a polar bear gets all clean, with a little help from Mama.", tag="hook: Milo",
      pcam=BV("arctic", LUNCH), cam2=BC("arctic", LUNCH, 680), pcam2=BV("arctic", LUNCH, 820),
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Poppy", "milo"), MFLAP("w:clean,", 5), ("hop", "w:Mama.", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .6, "sun", (.5, .32), .7), ("w:Mama.", "MAMA!", .3, .62, .7, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: after lunch: the goal, Mama's rule, licking clean, the back is too far
    S("arctic", WIDE, "Lunch is over, out on the sea ice. Poppy is full, and happy, and ready to play. Mama rests beside her, in the sunshine.", part=1, trans="iris", tag="after lunch on the ice",
      actors=[PB(620, GND, .6, False, "bear_mess"), MB(1360), MI(-60, 420)], pcam=(900, 640, 1800), cam2=(980, 580, 1760), pcam2=(900, 640, 1820),
      fx=[("fly", 0.2, "milo", 360, 520, 4.0), MFLAP(0.2, 11), ("face", 0.02, "poppy", "happy"), ("hop", "w:happy,", "poppy"), ("nod", "w:Mama", "mama"), ("hop", "w:play.", "poppy")],
      words=[("w:Lunch", "LUNCH IS OVER", .3, .25, .7, "pill", (.5, .32), .7), ("w:play.", "PLAY TIME!", .5, .25, .8, "sun", (.5, .32), .8)]),
    S("arctic", PC("arctic", LUNCH), "Milo! Let's go to the big snow hill, and slide down on our tummies. Come on, come on!", who="poppy", part=1, tag="Poppy: let's go sliding",
      pcam=PV("arctic", LUNCH), cam2=PC("arctic", LUNCH, 740), pcam2=PV("arctic", LUNCH, 1060), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Milo!", "poppy"), LOOK("w:hill,", -10), ("hop", "w:slide", "poppy"), LOOK("w:Come", 0), ("hop", "w:on!:2", "poppy")],
      words=[("w:slide", "LET'S SLIDE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", BC("arctic", [MI(360, 520)], 760), "Wait, Poppy! Look at your nose, and your paws. You've got lunch all over you!", part=1, tag="Milo: you're messy",
      actors=[PB(620, GND, .6, False, "bear_mess"), MI(360, 520)], pcam=BV("arctic", [MI(360, 520)]), cam2=BC("arctic", [MI(360, 520)], 680), pcam2=BV("arctic", [MI(360, 520)], 820), hide=["poppy", "mama"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Wait,", 7), ("hop", "w:nose,", "milo"), ("face", "w:lunch", "milo", "happy"), ("hop", "w:you!", "milo")],
      words=[("w:Wait,", "WAIT!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", PC("arctic", LUNCH, 760, -60, 60), "Oh! A messy nose, and messy paws. But I don't mind one bit. Let's go!", who="poppy", part=1, tag="Poppy: I don't mind",
      pcam=PV("arctic", LUNCH, 1100, -20, 100), cam2=PC("arctic", LUNCH, 680, -60, 60), pcam2=PV("arctic", LUNCH, 1020, -20, 100), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Oh!", 18), LOOK("w:paws.", 26), ("face", "w:But", "poppy", "happy"), LOOK("w:But", 0), ("hop", "w:go!", "poppy")],
      words=[("w:messy:2", "MESSY PAWS", .3, .3, .7, "pill", (.5, .32), .7)]),
    S("arctic", MC("arctic", LUNCH), "Not so fast, little one. First, we get clean. A polar bear keeps its fur nice and clean.", who="mama", part=1, tag="Mama: first we get clean",
      pcam=MV("arctic", LUNCH), cam2=MC("arctic", LUNCH, 820), pcam2=MV("arctic", LUNCH, 1200), hide=["poppy", "milo"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:fast,", "mama"), ("nod", "w:clean.", "mama"), ("nod", "w:clean.:2", "mama")],
      words=[("w:First,", "FIRST, GET CLEAN", .72, .3, .65, "sun", (.5, .32), .7)]),
    S("arctic", PC("arctic", LUNCH), "Why, Mama? It's only a little bit messy. The snow hill is waiting!", who="poppy", part=1, tag="Poppy: why, Mama?",
      pcam=PV("arctic", LUNCH), cam2=PC("arctic", LUNCH, 740), pcam2=PV("arctic", LUNCH, 1060), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Mama?", -6), ("face", "w:little", "poppy", "happy"), ("hop", "w:waiting!", "poppy")],
      words=[("w:Why,", "WHY?", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("arctic", (1180, 620, 1300), "Because clean fur keeps you warm. Messy, wet fur doesn't keep a polar bear warm at all.", who="mama", part=1, tag="Mama: clean fur keeps you warm",
      actors=LUNCH, pcam=(1000, 640, 1500), cam2=(1160, 620, 1180), pcam2=(1000, 640, 1440), hide=["milo"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:warm.", "mama"), ("face", 0.02, "poppy", "happy"), LOOK("w:Messy,", 8, "poppy"), ("nod", "w:all.", "mama")],
      words=[("w:warm.", "WARM!", .8, .25, .8, "sun", (.75, .3), .7)]),
    S("paper_blue", **BOARD, say="Polar bears like to be clean, and dry. Messy, wet fur does not keep them warm, but clean, dry fur does, like a cozy coat.", part=1, tag="fact: clean fur keeps warm",
      props=[CLEAN_B()],
      fx=[("fromto", 0.02, "#{p}cb-glow", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:Messy,", "#{p}cb-cold", {"x": "+=10", "duration": .1, "yoyo": True, "repeat": 9}, "the cold lines shiver"),
          ("to", "w:clean,:2", "#{p}cb-glow", {"opacity": 1, "duration": .8}, "a warm glow round the clean cub"),
          ("to", "w:coat.", "#{p}cb-clean", {"y": "-=12", "duration": .3, "yoyo": True, "repeat": 3}, "the clean cub hops")],
      words=[("w:Messy,", "MESSY, WET", .28, .22, .6, "pill", (.3, .3), .55), ("w:clean,:2", "CLEAN, DRY", .72, .22, .6, "sun", (.7, .3), .55)]),
    S("arctic", PC("arctic", LUNCH, 760, -60, 60), "Then I'll wash right now! Lick, lick, lick, my paw is clean!", who="poppy", part=1, tag="Poppy licks her paw",
      pcam=PV("arctic", LUNCH, 1100, -20, 100), cam2=PC("arctic", LUNCH, 680, -60, 60), pcam2=PV("arctic", LUNCH, 1020, -20, 100), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy")] + LICK("w:Lick,", 3) + [GONE("w:clean!", "mp", "the paw is clean")],
      words=[("w:Lick,", "LICK, LICK!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="A polar bear washes by licking. It licks its paws, its chest, and its muzzle, all over its nose and mouth.", part=1, tag="fact: licking paws, chest, muzzle",
      props=[LICK_B()],
      fx=[("fromto", 0.02, "#{p}lbbl-fl", {"rotation": -112, "svgOrigin": PAW_O}, {"rotation": -96, "svgOrigin": PAW_O, "duration": .45, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the cub licks its paw"),
          ("to", "w:chest,", "#{p}lb-spark", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "it shines"),
          ("to", "w:muzzle,", "#{p}lb-tongue", {"y": "-=8", "duration": .2, "yoyo": True, "repeat": 5}, "")],
      words=[("w:paws,", "PAWS", .74, .62, .55, "sun", (.72, .66), .5), ("w:chest,", "CHEST", .3, .25, .55, "pill", (.3, .3), .5), ("w:muzzle,", "MUZZLE", .74, .25, .55, "sun", (.72, .3), .5)]),
    S("arctic", (760, 700, 1000), "Poppy licks her chest, and her muzzle too. Lick, lick! The messy bits are gone.", part=1, tag="Poppy licks chest and muzzle",
      actors=[PB(620, GND, .6, False, "bear_mess"), MI(360, 520)], pcam=(720, 720, 1150), cam2=(760, 700, 920), pcam2=(720, 720, 1080), hide=["mama", "milo"],
      fx=[("fromto", 0.02, "#{p}poppy-mp", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""), ("face", 0.02, "poppy", "happy")] + LICK("w:chest,", 2)
         + [GONE("w:muzzle", "mc", "the chest is clean"), ("nod", "w:Lick,", "poppy"), GONE("w:gone.", "mm", "the nose is clean")],
      words=[("w:gone.", "ALL GONE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", PC("arctic", LUNCH, 760, -60, 60), "Look, Milo! My nose is shiny, and my paws are fluffy again!", who="poppy", part=1, tag="Poppy: my nose is shiny",
      actors=[PB(620, GND, .6, False, "bear_messback"), MI(360, 520)], pcam=PV("arctic", LUNCH, 1100, -20, 100), cam2=PC("arctic", LUNCH, 680, -60, 60), pcam2=PV("arctic", LUNCH, 1020, -20, 100), hide=["milo"],
      props=[SPARK(840, 700, .45)], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Milo!", "poppy"), POP("w:shiny,", "sk", 2, "the nose shines"), ("nod", "w:again!", "poppy")],
      words=[("w:shiny,", "SHINY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", BC("arctic", [MI(360, 520)], 760), "Clean paws, and a clean nose! But Poppy, there's one more messy spot, right on your back.", part=1, tag="Milo: a spot on your back",
      actors=[PB(620, GND, .6, False, "bear_messback"), MI(360, 520)], pcam=BV("arctic", [MI(360, 520)]), cam2=BC("arctic", [MI(360, 520)], 680), pcam2=BV("arctic", [MI(360, 520)], 820), hide=["poppy", "mama"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:Clean", 5), ("face", "w:But", "milo", "wow"), ("hop", "w:back.", "milo")],
      words=[("w:back.", "YOUR BACK!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", (700, 700, 1100), "My back? I can't reach my back! My tongue won't go that far, not even when I stretch.", who="poppy", part=1, tag="Poppy: I can't reach",
      actors=[PB(620, GND, .6, False, "bear_messback")], pcam=(690, 720, 1200), cam2=(700, 700, 1000), pcam2=(690, 720, 1120),
      fx=[("face", 0.02, "poppy", "wow"), ("to", "w:back?", "#{p}poppy-neck", {"rotation": -16, "svgOrigin": "120 -250", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Poppy tries to look back"),
          ("to", "w:reach", "#{p}poppy", {"rotation": -5, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Poppy twists"), ("face", "w:far.", "poppy", "happy")],
      words=[("w:reach", "TOO FAR!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic", (1060, 640, 1500), "Then come with me, to the edge of the ice. I know a better way to wash.", who="mama", part=1, tag="Mama: come to the edge",
      actors=[PB(620, GND, .6, False, "bear_messback"), MB(1360), MI(360, 520)], pcam=(1100, 660, 1650), cam2=(1080, 640, 1380), pcam2=(1100, 660, 1600),
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:me,", "mama"), ("face", 0.02, "poppy", "happy"), ("hop", "w:way", "poppy"),
          ("walk", "w:edge", "mama", 300, 3.2), ("walk", "w:way", "poppy", 300, 2.6), ("fly", "w:better", "milo", 760, 420, 2.4)],
      words=[("w:better", "A BETTER WAY!", .3, .3, .7, "sun", (.5, .32), .7)]),
    # ---------------------------------------------------------------- PART 2: the sea: a swim washes the spot off; dripping wet; shake it off
    S("iceedge", WIDE, "At the edge of the ice, the sea is calm, and blue. Mama slides into the water, with a gentle splash.", part=2, trans="iris", tag="the ice edge: Mama slides in",
      actors=[PB(500, EG, .6, False, "bear_messback"), MS(1440, IS + 215, 1.0, True), MI(300, 560)], hide=["milo"], pcam=(1000, 720, 1800), cam2=(1000, 600, 1760), pcam2=(1000, 720, 1820),
      props=[WATER(), SPLASH(1200, IS, .8)],
      fx=[("walk", 0.2, "poppy", 220, 3.0), ("fromto", 0.02, "#{p}mama_w", {"y": "-=160", "opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:slides", "#{p}mama_w", {"y": "+=160", "opacity": 1, "duration": 1.0, "ease": "sine.in"}, "Mama slides in"),
          POP("w:splash.", "sp", 2, "splash"), ("face", 0.02, "poppy", "happy"), BOB("w:water,", 2, "mama")],
      words=[("w:calm,", "CALM SEA", .3, .3, .7, "pill", (.5, .32), .7), ("w:splash.", "SPLASH!", .72, .3, .8, "sun", (.7, .4), .7)]),
    S("iceedge", MC("iceedge", EDGE, 900, 140, 80), "Come on in, Poppy! After a meal, a swim washes our fur nice and clean.", who="mama", part=2, tag="Mama: come on in",
      actors=EDGE, props=[WATER()], pcam=MV("iceedge", EDGE, 1250, 40, 140), cam2=MC("iceedge", EDGE, 820, 140, 80), pcam2=MV("iceedge", EDGE, 1180, 40, 140), hide=["poppy", "milo"],
      fx=[("face", 0.02, "mama", "happy"), BOB(0.3, 4, "mama"), ("nod", "w:Poppy!", "mama"), ("nod", "w:clean.", "mama")],
      words=[("w:swim", "A SWIM!", .78, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", (900, 720, 1300), "Here I come, Mama! Reach and push, just like you showed me. Splash!", who="poppy", part=2, tag="Poppy jumps in",
      actors=EDGE, props=[WATER(), SPLASH(1180, IS, .7)], pcam=(960, 760, 1400), cam2=(940, 720, 1200), pcam2=(960, 760, 1340), hide=["milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:come!", "poppy"), ("walk", "w:Reach", "poppy", 300, 1.6),
          ("to", "w:showed", "#{p}poppy_w", {"x": "+=160", "y": "+=150", "duration": .7, "ease": "sine.in"}, "Poppy hops into the sea"), POP("w:Splash!", "sp", 2, "splash")],
      words=[("w:Splash!", "SPLASH!", .3, .3, .9, "sun", (.5, .32), .9)]),

    S("arctic_sea", WIDE, "Poppy paddles with her big front paws, and the cool water swishes over her back. Swish, swish!", part=2, trans="iris", tag="Poppy swims, the spot washes off",
      actors=[PS(380, SY + 129, .6, "bear_swim_mess"), MS(1120), MI(900, 280)], hide=["milo"], pcam=(860, 700, 1800), cam2=(900, 620, 1700), pcam2=(860, 700, 1820),
      fx=PADDLE(0.2, 9) + [GLIDE(0.2, 360, 6.0), BOB(0.3, 4, "mama"), ("face", 0.02, "poppy", "happy"), GONE("w:Swish,", "mb", "the messy spot washes off", d=1.6)],
      words=[("w:paddles", "PADDLE!", .3, .3, .7, "pill", (.5, .32), .7), ("w:Swish,", "SWISH, SWISH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic_sea", MC("arctic_sea", [MS(1120)], 900, 40, 80), "That's it, Poppy! Big paws reach, and push. Let the cool water do the washing.", who="mama", part=2, tag="Mama: let the water wash",
      actors=[PS(740, SY + 129, .6, "bear_swim_mess"), MS(1120)], pcam=MV("arctic_sea", [MS(1120)], 1250, -40, 140), cam2=MC("arctic_sea", [MS(1120)], 820, 40, 80), pcam2=MV("arctic_sea", [MS(1120)], 1180, -40, 140), hide=["poppy", "milo"],
      fx=[("face", 0.02, "mama", "happy"), BOB(0.2, 5, "mama"), ("nod", "w:Poppy!", "mama"), ("nod", "w:washing.", "mama")] + PADDLE("w:reach,", 3, "mama"),
      words=[("w:washing.", "WASH, WASH!", .78, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", **BOARD, say="After eating, polar bears often wash, by taking a swim. The water washes the messy bits right off their fur.", part=2, tag="fact: a swim washes clean",
      props=[SWIM_B()],
      fx=[("fromto", 0.02, "#{p}wb-spark", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", 0.2, "#{p}wb-bear", {"y": "-=12", "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the cub bobs"),
          ("to", "w:washes", "#{p}wb-dirt", {"x": "-=60", "y": "+=40", "opacity": .2, "duration": 2.4}, "the messy bits float away"),
          ("to", "w:fur.", "#{p}wb-spark", {"opacity": 1, "duration": .4}, "it shines")],
      words=[("w:swim.", "A SWIM!", .3, .24, .7, "sun", (.3, .3), .6), ("w:fur.", "CLEAN FUR", .72, .24, .6, "pill", (.7, .3), .55)]),
    S("arctic_sea", BC("arctic_sea", [MI(1000, 300)], 760), "Poppy, look at your back! The messy spot is gone. You're all clean!", part=2, tag="Milo: the spot is gone",
      actors=[PS(740, SY + 129), MS(1120), MI(1000, 300)], pcam=BV("arctic_sea", [MI(1000, 300)]), cam2=BC("arctic_sea", [MI(1000, 300)], 680), pcam2=BV("arctic_sea", [MI(1000, 300)], 820), hide=["mama", "poppy"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:look", 7), ("hop", "w:gone.", "milo"), ("hop", "w:clean!", "milo")],
      words=[("w:gone.", "ALL GONE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic_sea", PC("arctic_sea", [PS(740)], 760, -60, 40), "All clean! Hooray! Thank you, sea! Now let's go to the snow hill!", who="poppy", part=2, tag="Poppy: all clean!",
      actors=[PS(740), MS(1300)], pcam=PV("arctic_sea", [PS(740)], 1100, -20, 120), cam2=PC("arctic_sea", [PS(740)], 680, -60, 40), pcam2=PV("arctic_sea", [PS(740)], 1040, -20, 120), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy"), BOB(0.2, 5), ("nod", "w:Hooray!", "poppy")] + PADDLE("w:snow", 2),
      words=[("w:Hooray!", "HOORAY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic_sea", WIDE, "Side by side, Mama and Poppy swim back to the ice. Paddle, paddle, paddle, all the way.", part=2, tag="swimming back side by side",
      actors=[PS(260), MS(-160), MI(600, 260)], pcam=(860, 700, 1800), cam2=(940, 620, 1700), pcam2=(860, 700, 1820),
      fx=PADDLE(0.2, 8) + PADDLE(0.2, 8, "mama") + [GLIDE(0.2, 700, 6.4), GLIDE(0.2, 760, 6.4, "mama"), ("fly", 0.2, "milo", 1500, 300, 6.4), MFLAP(0.2, 15), ("face", 0.02, "poppy", "happy"), ("face", "w:way.", "mama", "happy"), ("nod", "w:ice.", "mama")],
      words=[("w:Side", "SIDE BY SIDE", .3, .3, .7, "pill", (.5, .32), .7), ("w:Paddle,", "PADDLE, PADDLE!", .5, .3, .7, "sun", (.5, .32), .7)]),
    S("iceedge", (820, 640, 1200), "Poppy climbs out, onto the ice. But oh! Drip, drip, drip. Her fur is soaking wet.", part=2, trans="iris", tag="out of the sea: dripping wet",
      actors=[PB(760, EG), MI(1180, 560)], hide=["milo"], props=[WATER(), DRIPS(800, 760, .45)], pcam=(820, 700, 1300), cam2=(800, 640, 1080), pcam2=(820, 700, 1220),
      fx=[("fromto", 0.02, "#{p}poppy_w", {"x": "+=220", "y": "+=90"}, {"x": "-=220", "y": "-=90", "duration": 1.4, "ease": "sine.out"}, "Poppy climbs out"),
          ("face", "w:oh!", "poppy", "wow"), ("fromto", "w:Drip,", "#{p}dr", {"y": 0, "opacity": 1}, {"y": 90, "opacity": 0, "duration": .7, "repeat": 4, "ease": "sine.in"}, "drops drip off her fur")],
      words=[("w:Drip,", "DRIP, DRIP!", .3, .3, .8, "sun", (.5, .32), .8), ("w:wet.", "SO WET!", .72, .3, .7, "pill", (.5, .6), .6)]),
    S("iceedge", PC("iceedge", DRIP, 760, -60, 60), "Mama, my fur is all wet. It feels so heavy, and so very drippy!", who="poppy", part=2, tag="Poppy: my fur is wet",
      actors=DRIP, props=[WATER(), DRIPS(800, 760, .45)], pcam=PV("iceedge", DRIP, 1100, -20, 100), cam2=PC("iceedge", DRIP, 680, -60, 60), pcam2=PV("iceedge", DRIP, 1020, -20, 100), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:wet.", 16), LOOK("w:drippy!", 0), ("fromto", "w:heavy,", "#{p}dr", {"y": 0, "opacity": 1}, {"y": 90, "opacity": 0, "duration": .7, "repeat": 3, "ease": "sine.in"}, "drops drip")],
      words=[("w:heavy,", "HEAVY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", (560, 640, 1300), "Wet fur won't keep you warm, little one. So first, shake the water off, like this!", who="mama", part=2, tag="Mama: shake it off",
      actors=DRIP, props=[WATER(), SHAKE(400, 640, .75)], pcam=(560, 700, 1400), cam2=(560, 640, 1180), pcam2=(560, 700, 1320), hide=["milo"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:warm,", "mama"), WOBBLE("w:shake", "mama", 13, 6, "0 -220"), POP("w:shake", "sd", 3, "the water flies off")],
      words=[("w:shake", "SHAKE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", PC("iceedge", DRIP, 760, -60, 60), "My turn! From my nose, to my little tail, wiggle it all off!", who="poppy", part=2, tag="Poppy: my turn",
      actors=DRIP, props=[WATER()], pcam=PV("iceedge", DRIP, 1100, -20, 100), cam2=PC("iceedge", DRIP, 680, -60, 60), pcam2=PV("iceedge", DRIP, 1020, -20, 100), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:turn!", "poppy"), ("nod", "w:nose,", "poppy"), WOBBLE("w:wiggle", "poppy", 9, 5)],
      words=[("w:turn!", "MY TURN!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", (920, 640, 1300), "Shake, shake, shake! The drops fly everywhere! Oops! Sorry, Milo!", who="poppy", part=2, tag="Poppy shakes, Milo gets a shower",
      actors=[PB(760, EG), MI(1150, 520)], props=[WATER(), SHAKE(820, 760, .5)], pcam=(900, 700, 1400), cam2=(920, 640, 1180), pcam2=(900, 700, 1320),
      fx=[("face", 0.02, "poppy", "happy"), WOBBLE("w:Shake,", "poppy", 15, 7), POP("w:Shake,", "sd", 3, "drops fly"), ("face", "w:Oops!", "poppy", "wow"), ("face", 0.02, "milo", "wow"), MFLAP("w:Oops!", 7), ("face", "w:Milo!", "milo", "happy")],
      words=[("w:Shake,", "SHAKE, SHAKE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", BC("iceedge", [MI(1150, 520)], 760), "Ha, ha! A shower for me, too! But Poppy, your fur is still a little bit damp.", part=2, tag="Milo: a shower for me",
      actors=[PB(760, EG), MI(1150, 520)], props=[WATER(), DRIPS(1150, 380, .25)], pcam=BV("iceedge", [MI(1150, 520)]), cam2=BC("iceedge", [MI(1150, 520)], 680), pcam2=BV("iceedge", [MI(1150, 520)], 820), hide=["poppy"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Ha,", "milo"), MFLAP("w:shower", 7), ("fromto", "w:shower", "#{p}dr", {"y": 0, "opacity": 1}, {"y": 70, "opacity": 0, "duration": .6, "repeat": 2}, "drops drip off Milo"), ("face", "w:damp.", "milo", "wow")],
      words=[("w:shower", "A SHOWER!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("iceedge", (560, 640, 1400), "Then it's time for the best towel in the whole Arctic. Follow me!", who="mama", part=2, tag="Mama: the best towel",
      actors=DRIP, props=[WATER()], pcam=(600, 700, 1500), cam2=(560, 640, 1260), pcam2=(600, 700, 1420), hide=["milo"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:towel", "mama"), ("face", 0.02, "poppy", "wow"), ("walk", "w:Follow", "mama", -260, 2.4)],
      words=[("w:towel", "A TOWEL?", .3, .3, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: the snow towel: rolling, Mama's lick, the slide, the evening
    S("snowbottom", WIDE, "Poppy looks all around. There's no towel anywhere, only soft, fluffy snow, as far as she can see.", part=3, trans="iris", tag="the snow: no towel",
      actors=[PB(800, SB), MB(1640, SB, .9), MI(1420, 470)], pcam=(1300, 640, 1800), cam2=(1240, 600, 1700), pcam2=(1300, 640, 1820), hide=["milo"],
      fx=[("walk", 0.2, "poppy", 350, 3.0), ("face", 0.02, "poppy", "wow"), LOOK("w:around.", -10), LOOK("w:towel", 10), LOOK("w:snow,", 0)],
      words=[("w:snow,", "SOFT SNOW", .3, .3, .7, "pill", (.5, .32), .7)]),
    S("snowbottom", PC("snowbottom", SNOW, 800, -80, 40), "A towel? Mama, I can't see one anywhere!", who="poppy", part=3, tag="Poppy: where's the towel?",
      pcam=PV("snowbottom", SNOW, 1100, -30, 90), cam2=PC("snowbottom", SNOW, 720, -80, 40), pcam2=PV("snowbottom", SNOW, 1040, -30, 90), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:towel?", -8), LOOK("w:Mama,", 0), ("hop", "w:anywhere!", "poppy")],
      words=[("w:towel?", "WHERE?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("snowbottom", MC("snowbottom", SNOW, 900, 80, 60), "Look closer, little one. Our towel is right under your paws!", who="mama", part=3, tag="Mama: under your paws",
      actors=SNOW, pcam=MV("snowbottom", SNOW, 1300, 20, 100), cam2=MC("snowbottom", SNOW, 820, 80, 60), pcam2=MV("snowbottom", SNOW, 1220, 20, 100), hide=["poppy", "milo"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:closer,", "mama"), LOOK("w:paws!", 18, "mama"), LOOK("w:paws!", 0, "mama")],
      words=[("w:under", "LOOK DOWN!", .78, .3, .7, "sun", (.5, .32), .7)]),
    S("snowbottom", (1560, 700, 1100), "Right here! The snow is our towel. Watch me roll! Wiggle, wiggle!", who="mama", part=3, tag="Mama rolls in the snow",
      actors=[MK(1640)], props=[PUFF(1600, 880, .7)], pcam=(1600, 720, 1200), cam2=(1580, 700, 960), pcam2=(1600, 720, 1120),
      fx=[("face", 0.02, "mama", "happy")] + WRIGGLE("w:roll!", "mama", 9, 7) + [POP("w:Wiggle,", "pf", 3, "snow puffs")],
      words=[("w:towel.", "SNOW TOWEL!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_pink", **BOARD, say="Polar bears dry off by rolling in the snow. Snow is like a big, soft towel, and it helps to clean their fur, too.", part=3, tag="fact: rolling in the snow",
      props=[ROLL_B()],
      fx=[("to", 0.3, "#{p}rb-bear", {"rotation": 6, "svgOrigin": "-30 300", "duration": .35, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the cub rolls"),
          ("to", "w:towel,", "#{p}rb-puff", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 5}, "snow puffs"),
          ("to", "w:dry", "#{p}rb-drops", {"y": "-=40", "opacity": 0, "duration": 1.6}, "the water leaves the fur")],
      words=[("w:rolling", "ROLL, ROLL!", .3, .24, .7, "sun", (.3, .3), .6), ("w:towel,", "A SNOW TOWEL", .72, .24, .55, "pill", (.7, .3), .5)]),
    S("snowbottom", (1180, 720, 1000), "So Poppy flops down, and rolls on her back, too. Wiggle, wiggle, roll!", part=3, tag="Poppy rolls in the snow",
      actors=[PK(1150)], props=[PUFF(1110, 880, .6)], pcam=(1180, 740, 1150), cam2=(1170, 720, 880), pcam2=(1180, 740, 1080),
      fx=[("face", 0.02, "poppy", "happy")] + WRIGGLE("w:rolls", "poppy", 13, 9) + [POP("w:Wiggle,", "pf", 4, "snow puffs")],
      words=[("w:roll!", "ROLL!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("snowbottom", (1220, 700, 1200), "Hee, hee! The snow is cold, and tickly! I love my snow towel!", who="poppy", part=3, tag="Poppy: the snow tickles",
      actors=[PK(1150)], props=[PUFF(1180, 900, .5, "pf2")], pcam=(1200, 720, 1250), cam2=(1200, 700, 1080), pcam2=(1200, 720, 1180),
      fx=[("face", 0.02, "poppy", "happy")] + WRIGGLE(0.2, "poppy", 9, 7) + [POP("w:tickly!", "pf2", 3, "snow puffs")],
      words=[("w:tickly!", "TICKLY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("snowbottom", BC("snowbottom", SNOW, 760), "Poppy, look at you! Your fur is dry, and fluffy, and clean, and bright as the snow.", part=3, tag="Milo: dry and fluffy",
      actors=SNOW, pcam=BV("snowbottom", SNOW), cam2=BC("snowbottom", SNOW, 680), pcam2=BV("snowbottom", SNOW, 820), hide=["poppy", "mama"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:look", 7), ("face", "w:dry,", "milo", "happy"), ("hop", "w:fluffy,", "milo"), ("hop", "w:snow.", "milo")],
      words=[("w:fluffy,", "SO FLUFFY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("snowbottom", PC("snowbottom", SNOW, 800, -80, 40), "I'm not wet, and I'm not messy! The snow did both!", who="poppy", part=3, tag="Poppy: the snow did both",
      actors=SNOW, pcam=PV("snowbottom", SNOW, 1100, -30, 90), cam2=PC("snowbottom", SNOW, 720, -80, 40), pcam2=PV("snowbottom", SNOW, 1040, -30, 90), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:wet,", "poppy"), ("hop", "w:messy!", "poppy"), ("nod", "w:both!", "poppy")],
      words=[("w:both!", "DRY AND CLEAN!", .3, .3, .65, "sun", (.5, .32), .65)]),
    S("snowbottom", (1330, 700, 1000), "Then Mama gives Poppy's ears one last lick. Mama polar bears lick their cubs, to keep them clean.", part=3, tag="Mama licks Poppy's ears",
      actors=[PB(1150, SB), MB(1640, SB, .9)], props=[SPARK(1250, 620, .5)], pcam=(1330, 720, 1150), cam2=(1320, 700, 900), pcam2=(1330, 720, 1080),
      fx=[("face", 0.02, "poppy", "happy"), ("face", 0.02, "mama", "happy"), ("nod", "w:lick.", "mama"), ("nod", "w:lick.", "poppy"), ("nod", "w:cubs,", "mama"), POP("w:clean.", "sk", 2, "sparkles")],
      words=[("w:lick.", "A MAMA LICK", .3, .3, .65, "sun", (.5, .32), .65)]),
    S("snowbottom", PC("snowbottom", SNOW, 800, -80, 40), "Thank you, Mama! Now I'm clean, and dry, and warm. Can we go sliding now?", who="poppy", part=3, tag="Poppy: can we slide now?",
      pcam=PV("snowbottom", SNOW, 1100, -30, 90), cam2=PC("snowbottom", SNOW, 720, -80, 40), pcam2=PV("snowbottom", SNOW, 1040, -30, 90), hide=["mama", "milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Mama!", "poppy"), ("hop", "w:warm.", "poppy"), ("hop", "w:now?", "poppy")],
      words=[("w:warm.", "CLEAN AND WARM", .3, .3, .65, "sun", (.5, .32), .65)]),
    S("snowhill", (800, 520, 1100), "At the top of the snow hill, Poppy lies down on her tummy. Ready, Milo? One, two, three, go!", part=3, trans="iris", tag="the top of the hill: ready",
      actors=[SL(640), MI(560, 300, .55)], pcam=(720, 560, 1200), cam2=(780, 520, 1000), pcam2=(720, 560, 1140),
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 820, 330, 2.0), MFLAP(0.3, 7), ("hop", "w:Ready,", "milo"), ("nod", "w:go!", "poppy")],
      words=[("w:Ready,", "READY?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("snowhill", (1100, 600, 1500), "Down the big snow hill slides Poppy, on her tummy. Wheee! And Milo flies right beside her.", part=3, tag="the slide down the hill",
      actors=[SL(760), MI(900, 380, .55)], props=[SPRAY(1500, 880, .5)], pcam=(1150, 640, 1600), cam2=(1140, 620, 1420), pcam2=(1150, 640, 1560),
      fx=[SLIDE(0.3, 760, 1500, 5.0), ("fly", 0.3, "milo", 1600, 560, 5.0), MFLAP(0.3, 13), ("face", 0.02, "poppy", "happy"), POP("w:Wheee!", "sy", 2, "snow sprays")],
      words=[("w:Wheee!", "WHEEE!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("snowbottom", (1300, 700, 1300), "Poppy lands at the bottom in a puff of snow, laughing. Snowy? Yes! But messy? Not one bit.", part=3, tag="the bottom: snowy, not messy",
      actors=[("poppy", "bear_belly", 1200, SB, .6), MI(1500, 520)], props=[SPRAY(1060, 880, .7)], pcam=(1300, 720, 1400), cam2=(1300, 700, 1140), pcam2=(1300, 720, 1340),
      fx=[("fromto", 0.02, "#{p}poppy_w", {"x": "-=260"}, {"x": "+=260", "duration": 1.2, "ease": "power2.out"}, "Poppy slides in"), POP(0.4, "sy", 2, "snow puff"),
          ("face", 0.02, "poppy", "happy"), ("hop", "w:laughing.", "milo"), ("hop", "w:Yes!", "poppy"), ("face", "w:messy?", "milo", "happy")],
      words=[("w:Snowy?", "SNOWY!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("arctic_eve", (1100, 640, 1500), "When the sun goes low, Poppy snuggles up to Mama, clean, and dry, and warm, just the way a polar bear likes to be.", part=3, trans="iris", tag="evening: clean and cozy (callback)",
      actors=[PB(800), MB(1440), MI(1120, 420)], pcam=(1100, 660, 1600), cam2=(1100, 640, 1360), pcam2=(1100, 660, 1520), hide=["milo"],
      fx=[("walk", 0.2, "poppy", 120, 2.0), ("face", 0.02, "poppy", "happy"), ("face", 0.02, "mama", "happy"), ("nod", "w:Mama,", "mama"), ("nod", "w:warm,", "poppy"), ("face", "w:likes", "poppy", "sleepy")],
      words=[("w:snuggles", "SNUGGLE!", .3, .3, .8, "sun", (.5, .32), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Poppy's clean-up day?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo", 2)])]
QB = {"lick": ("paper", lambda: LICK_B(690, .58), [("fromto", 0.02, "#{p}lbbl-fl", {"rotation": -112, "svgOrigin": PAW_O}, {"rotation": -96, "svgOrigin": PAW_O, "duration": .45, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the cub licks its paw")]),
      "swim": ("paper_blue", lambda: SWIM_B(690, .58), [("to", 0.3, "#{p}wb-bear", {"y": "-=12", "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the cub bobs")]),
      "roll": ("paper_pink", lambda: ROLL_B(690, .58), [("to", 0.3, "#{p}rb-bear", {"rotation": 6, "svgOrigin": "-30 300", "duration": .35, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "the cub rolls")]),
      "clean": ("paper_blue", lambda: CLEAN_B(690, .58), [("to", 0.3, "#{p}cb-clean", {"y": "-=12", "duration": .3, "yoyo": True, "repeat": 9}, "the clean cub hops")])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 480, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("arctic_eve", (1100, 620, 1700), "Thank you, Poppy and Mama, for showing us how to get all clean! Good night, Poppy!", tag="goodbye Poppy and Mama",
      actors=[PB(800), MB(1440), MI(1120, 420)], hide=["milo"], pcam=(1100, 640, 1800), cam2=(1100, 620, 1560),
      fx=[("face", 0.02, "poppy", "happy"), ("face", 0.02, "mama", "happy"), ("hop", "w:Poppy", "poppy"), ("nod", "w:Mama,", "mama"), ("nod", "w:clean!", "poppy"), ("hop", "w:night,", "poppy")],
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
    {"id": "zc_ep54_short1", "title": "Why Does a Polar Bear Lick Its Paws?", "band": ("WHY LICK", "PAWS?"), "thumb_text": "SO MESSY!", "part": 1,
     "extra_first": [S("arctic", PC("arctic", LUNCH, 760, -80, 40), "Why does a polar bear cub lick, lick, lick its paws after lunch?", part=1, q=True, tag="hook: why lick?",
                       actors=[PB(620, GND, .6, False, "bear_mess")], pcam=PV("arctic", LUNCH, 1050, -40, 80), cam2=PC("arctic", LUNCH, 680, -80, 40), pcam2=PV("arctic", LUNCH, 980, -40, 80),
                       fx=[("face", 0.02, "poppy", "happy")] + LICK("w:lick,", 2),
                       words=[("w:paws", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep54_short2", "title": "Why Does a Polar Bear Cub Go for a Swim?", "band": ("WHY GO FOR", "A SWIM?"), "thumb_text": "SPLASH!", "part": 2,
     "extra_first": [S("arctic_sea", PC("arctic_sea", [PS(740)], 760, -60, 40), "Why does a little polar bear go for a swim, right after lunch?", part=2, q=True, tag="hook: why swim?",
                       actors=[PS(740, SY + 129, .6, "bear_swim_mess")], pcam=PV("arctic_sea", [PS(740)], 1100, -20, 120), cam2=PC("arctic_sea", [PS(740)], 680, -60, 40), pcam2=PV("arctic_sea", [PS(740)], 1040, -20, 120),
                       fx=[("face", 0.02, "poppy", "happy"), BOB(0.2, 4)] + PADDLE(0.3, 4),
                       words=[("w:swim,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep54_short3", "title": "How Does a Polar Bear Dry Off?", "band": ("HOW DOES IT", "DRY OFF?"), "thumb_text": "SNOW TOWEL!", "part": 3,
     "extra_first": [S("snowbottom", (1180, 720, 1000), "How does a polar bear dry off, with no towel anywhere?", part=3, q=True, tag="hook: how to dry off?",
                       actors=[PK(1150)], props=[PUFF(1110, 880, .6)], pcam=(1180, 740, 1150), cam2=(1170, 720, 880), pcam2=(1180, 740, 1080),
                       fx=[("face", 0.02, "poppy", "happy")] + WRIGGLE(0.3, "poppy", 11, 9) + [POP("w:towel", "pf", 2, "snow puffs")],
                       words=[("w:off,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep54": {"place": "snowbottom", "cam": (1180, 760, 760), "actors": [("bear_back", 1150, SB, .6, False, "")],
                "props": [(A.snowpuff, 1110, 880, .6)],
                "words": [("ROLL!", 560, 200, 190, "sun", -5)]},
    "zc_ep54_short1": {"place": "arctic", "cam": (760, 700, 700), "actors": [("bear_mess", 620, GND, .6, False, "")],
                       "words": [("SO MESSY!", 540, 1640, 150, "sun")]},
    "zc_ep54_short2": {"place": "paper", "cam": (960, 560, 1500), "actors": [], "props": [(A.swimboard, 960, 560, .76)],
                       "words": [("SPLASH!", 540, 1640, 160, "sun")]},
    "zc_ep54_short3": {"place": "paper", "cam": (960, 560, 1500), "actors": [], "props": [(A.rollboard, 960, 560, .76)],
                       "words": [("SNOW TOWEL!", 540, 1640, 140, "sun")]},
}
