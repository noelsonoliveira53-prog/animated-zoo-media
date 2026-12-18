"""zc_ep52: "Why Do Sloths Move So Slowly?" - a cartoon fact lesson (2D, Jungle week: Sunny the three-toed sloth, Mango the spider monkey), told
by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it,
ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and
its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day with Sunny the sloth, from a chilly morning to bedtime. Cold open on the promise: Sunny reaching for ONE leaf, very, very
slowly. Milo says his name, the main intro. Part 1 (the morning): the night was chilly, so Sunny climbs up to a patch of sunshine at the top of
the trees to warm up; Mango swings in: a party at the big fig tree across the river, today; Sunny would love to come, but first breakfast:
leaves; leaves give a sloth only a little energy, and a tummy of leaves can take up to a month to go through; SO she moves slowly, to save
energy. Part 2 (the trip; three kinds of problem): too slow for Mango (Mango zooms ahead and has to come back: Sunny travels hanging upside
down, one claw at a time; Mango slows down to Sunny speed); too hidden (Milo cannot see Sunny though she is right in front of him: green
algae in her fur and slow moves make her very hard to spot); too wet (the river, and no branch across: "Leave it to me"). Part 3: Sunny lowers
herself into the river and swims across: sloths are strong swimmers; the party in the fig tree; sunset: one last leaf, slowly (callback to the
first shot); Sunny falls asleep in the tree. Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Nobody is hurt, lost, scared or alone: Mango only waits, Sunny is right there all along (Milo finds her at once when she speaks), the river is calm.

FACTS, read at the source on Dec 18 2026, about 2:45-2:55 AM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all loaded live; The Conversation's .edu.au address redirected to theconversation.com):
 [WWF]  WWF, Why are sloths slow? And 6 other sloth facts: "Sloths feast on low-calorie, nutrient-poor leaves, so they move slowly to conserve
        energy."; "it takes days for them to process what other animals can digest in a matter of hours."; "Surprisingly, sloths are strong
        swimmers."; "it's safer for sloths to remain motionless and camouflaged off the ground."
 [NZP]  Smithsonian's National Zoo, Why are Sloths So Slow? And Other Sloth Facts: "And they're one of the slowest-moving animals on earth!";
        "where they spend most of their time curled up or hanging upside down from branches."; "Believe it or not, sloths are strong
        swimmers."; "The green tint of the algae helps sloths blend in to their leafy surroundings"
 [SCF]  The Sloth Conservation Foundation, Why are sloths so slow?: "A diet of leaves doesn't provide much energy."
 [STRI] Smithsonian Tropical Research Institute, Life in slow motion: "leaves don't supply much energy."; "Food can take up to a month to pass
        through a sloth's digestive system."; "This color, and its very slow movements, make the sloth very hard to spot among the leaves.";
        "a sloth that needs to warm up after a chilly night must climb to a patch of sunlight in the upper canopy."; "Sloths spend mos[t] of
        their time upside-down, hanging from branches"
 [SDZ]  San Diego Zoo Wildlife Alliance, Two-toed sloth: "some food items can take an entire month to digest!"; "spend almost their entire life
        upside down in the trees."; "Yet sloths are great swimmers and can drop from a tree into a river to swim across it"
 [RA]   Rainforest Alliance, Sloth: "Sloths are among the slowest-moving animals on Earth"; "it can take up to a month for a sloth to digest a
        single meal."; "Their algae-covered fur helps camouflage the sloth in its forest environment."
 [TC]   The Conversation, Curious Kids: why do sloths go slow?: "Leaves are very low in nutrients, and contain very little energy."; "Sloths are
        good swimmers"
 Said as: a sloth is one of the slowest-moving animals on Earth [NZP, RA]; after a chilly night a sloth climbs up to a patch of sunshine to warm
 up [STRI]; sloths eat leaves [WWF, SCF, STRI, TC]; leaves give a sloth only a little bit of energy [WWF, SCF, STRI, TC]; a tummy full of leaves can
 take up to a month to go all the way through [STRI, RA, SDZ]; so a sloth moves slowly, to save its energy [WWF]; sloths spend most of their time
 hanging upside down from branches [NZP, STRI, SDZ]; tiny green plants (algae) grow in a sloth's fur, and the green and the slow moves make a
 sloth very hard to spot among the leaves [STRI, NZP, RA]; sloths are strong swimmers [WWF, NZP, SDZ, TC], and can go from a tree into a river to
 swim across it [SDZ].
 Read but NOT said: how many hours a sloth sleeps (the pages give 8-10, 15, 15-18), the metabolism numbers, the 41 yards a day, the body
 temperature numbers, "157 hours to 50 days".
 Not facts, said as what happens in THIS story: the party, the fig tree across the river, Mango racing ahead, Milo looking for Sunny.
 The sloth was met before in the adventure za_ep32 (Dec 5: algae, upside down, slow); this lesson tells WHY slow, as one day.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep32 as A32        # Sunny the sloth, mangotree, treetop, the leaf screen, the slow board, the fur board, the leaf pile
import art_za_ep04, art_za_ep26  # older jungle places' registrations (unused places are harmless)
import art_zc_ep06               # "figtree", "canopy_eve"
import art_zc_ep08               # "emergent"
import art_zc_ep49               # "canopy_night"
import art_zc_ep52 as A          # the jungle river, Sunny swimming, the river front, the splash, the sunbeam, the energy and month boards, figs
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-51's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for
    the END camera and never above .3 of the 9:16 height, under the two-line title band)."""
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


EP = {"id": "zc_ep52", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95},
               "sunny": {"voice": "bf_emma", "speed": .68, "gain": .8}},
      "title": "Why Do Sloths Move So Slowly?", "thumb_text": "SLOOOW!", "series": "Animal Facts with Milo",
      "description": ("Why do sloths move so slowly? High in the jungle, a sloth reaches for one green leaf... very, very slowly. Spend one whole day, "
                      "from a chilly morning to bedtime, with Milo the bluebird, Mango the spider monkey and Sunny the sloth, on the way to a "
                      "party across the river: a gentle jungle animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a sloth is one of the slowest-moving animals on Earth; that after a chilly night a sloth climbs up to a patch "
                      "of sunshine to warm up; that sloths eat leaves, which give them only a little energy, and that a tummy full of leaves can "
                      "take up to a month to go all the way through, so a sloth moves slowly to save its energy; that sloths spend most of their "
                      "time hanging upside down from branches; that tiny green plants in a sloth's fur and its slow moves make it very hard to "
                      "spot among the leaves; and that sloths are strong swimmers.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nWWF (Why are sloths slow?); Smithsonian's National Zoo (Why are sloths so slow?); The Sloth "
                      "Conservation Foundation (Why are sloths so slow?); Smithsonian Tropical Research Institute (Life in slow motion); San Diego "
                      "Zoo Wildlife Alliance (Two-toed sloth); Rainforest Alliance (Sloth); The Conversation (Curious Kids: why do sloths go slow?)."),
      "tags": ["why do sloths move so slowly", "why are sloths slow", "sloth for kids", "sloth facts for kids", "three-toed sloth", "sloth cartoon",
               "jungle animals for kids", "rainforest animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Sunny the sloth", "Mango the spider monkey", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
SL = lambda x, y, s=.72, f=False: ("sunny", "sloth", x, y, s, f)              # Sunny hanging under a branch (anchor: the branch line)
SW = lambda x, y=A.RIVER + 70, s=.62: ("sunny", "slothswim", x, y, s)          # Sunny swimming (anchor: her claws, under the water)
MA = lambda x, y=420, s=.6, f=False: ("mango", "monkey", x, y, s, f)          # Mango sitting on a branch (or standing on a bank)
MH = lambda x, y=432, s=.56: ("mango", "monkey_hang", x, y, s)                # Mango hanging by her tail under a branch
MI = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)               # Milo flying
TT = (1180, 432)                                   # Sunny under the branch in treetop / canopy / emergent / figtree / canopy_eve / canopy_night
SX = 760; SY = A32.BR_TOP(SX) + 16                 # Sunny under the big branch in mangotree
LX, LY = 700, A.LOW_TOP + 22                       # Sunny under the low branch over the river
T_ALL = [SL(*TT), MI(560, 260)]                    # treetop (hook) and canopy (the chilly morning)
E_ALL = [SL(*TT), MA(560, 420), MI(1560, 250)]     # emergent: in the sunshine
G_ALL = [SL(SX, SY), MH(1240, A32.BR_TOP(1240) + 6), MI(1500, 520)]        # mangotree
R_ALL = [SL(LX, LY, .62), MA(380, 900, .56), MI(1180, 380)]                 # jungleriver
F_ALL = [SL(*TT), MA(620, 420), MI(1440, 250)]     # figtree: the party
STAGES = {
    "treetop": T_ALL, "canopy": T_ALL, "emergent": E_ALL, "mangotree": G_ALL, "jungleriver": R_ALL, "figtree": F_ALL,
    "canopy_eve": [SL(*TT), MA(600, 420), MI(1580, 250)], "canopy_night": [SL(*TT), MA(600, 420)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
LEAVES = lambda x=SX + 150, y=SY - 10, s=.85: prop("lf", A32.leafscreen, x, y, s)
SNACK = lambda x=TT[0] + 230, y=TT[1] - 12, s=.9: prop("ls", A.oneleaf, x, y, s)          # the one leaf Sunny reaches for
BEAM = lambda: prop("bm", A.sunbeam, 160, -120, 1.3)
RF = lambda: prop("rf", A.riverfront, 960, A.RIVER, 1.0)
SPL = lambda x=760, hidden=True: prop("sp", A.splash, x, A.RIVER, .9, hidden)
FIGS = lambda x=960, y=470: prop("fg", A.figs, x, y, 1.0)
ENERGY = lambda: prop("en", A.energyboard, 960, 560, 1.15)
MONTH = lambda: prop("mo", A.monthboard, 960, 560, 1.1)
FUR = lambda: prop("fu", A32.furboard, 960, 560, 1.15)
SLOWB = lambda: prop("sb", A32.slowboard, 960, 600, 1.2)

ASLEEP = ("to", 0, "#{p}sunny-shut, #{p}sunny-zz", {"opacity": 1, "duration": .01}, "")
ZZ = lambda at=0.2, n=7: ("fromto", at, "#{p}sunny-zz", {"y": 12}, {"y": -24, "duration": 1.25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the z's float")
WAKE = lambda at: ("to", at, "#{p}sunny-shut, #{p}sunny-zz", {"opacity": 0, "duration": .6}, "Sunny opens her eyes")
DOZE = lambda at: ("to", at, "#{p}sunny-shut", {"opacity": 1, "duration": .8}, "Sunny closes her eyes")
REACH = lambda at, deg=34, d=2.6: ("to", at, "#{p}sunny-arm", {"rotation": deg, "svgOrigin": "120 104", "duration": d, "ease": "sine.inOut"}, "Sunny moves one arm, very slowly")
CLAW = lambda at, n=3, d=1.6: ("to", at, "#{p}sunny-arm", {"rotation": 26, "svgOrigin": "120 104", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "one claw, then the next")
INCH = lambda at, dx, d: ("to", at, "#{p}sunny_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, "Sunny moves along the branch, slowly")
SNOD = lambda at: ("to", at, "#{p}sunny-neck", {"rotation": 7, "svgOrigin": "150 160", "duration": 1.1, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Sunny nods, slowly")
SHIVER = lambda at, n=9: ("to", at, "#{p}sunny", {"x": "+=5", "duration": .08, "yoyo": True, "repeat": n}, "Sunny shivers")
PADDLE = lambda at, n=7: ("to", at, "#{p}sunny-arm", {"rotation": 40, "svgOrigin": "120 104", "duration": .7, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Sunny paddles")
SWIM = lambda at, dx, d: ("to", at, "#{p}sunny_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, "Sunny swims")
BOBS = lambda at, n=7: ("to", at, "#{p}sunny", {"y": "-=8", "duration": .7, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
TAIL = lambda at, n=5: ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
SWING = lambda at, dx, d=1.6: ("to", at, "#{p}mango_w", {"x": f"+={dx}", "duration": d, "ease": "power1.inOut"}, "Mango swings along")
SWAYM = lambda at, n=5: ("to", at, "#{p}mango", {"rotation": 10, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Mango swings")
SWAY = lambda at, n=5: ("to", at, "#{p}lf", {"rotation": 4, "svgOrigin": "0 0", "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the leaves sway")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
FILL = lambda at: ("fromto", at, "#{p}en-fill", {"scaleY": .2, "transformOrigin": "50% 100%"}, {"scaleY": 1, "duration": 1.2, "ease": "power2.out"}, "only a little energy")
BOLT = lambda at: ("to", at, "#{p}en-bolt", {"opacity": .8, "duration": .4, "yoyo": True, "repeat": 3}, "")
CAL = lambda at, d=4.0: ("to", at, "#{p}mo-leaf", {"keyframes": [{"x": "+=680", "duration": d * .2, "ease": "none"}, {"x": "-=680", "y": "+=96", "duration": .01},
                                                               {"x": "+=680", "duration": d * .2, "ease": "none"}, {"x": "-=680", "y": "+=96", "duration": .01},
                                                               {"x": "+=680", "duration": d * .2, "ease": "none"}, {"x": "-=680", "y": "+=96", "duration": .01},
                                                               {"x": "+=680", "duration": d * .2, "ease": "none"}, {"x": "-=680", "y": "+=96", "duration": .01},
                                                               {"x": "+=680", "duration": d * .2, "ease": "none"}]}, "the leaf goes along, day by day")
LENS = lambda at: ("fromto", at, "#{p}fu-lens", {"scale": .6, "transformOrigin": "50% 50%"}, {"scale": 1, "duration": .8, "ease": "back.out(1.6)"}, "the magnifying glass")
RINGS = lambda at: ("fromto", at, "#{p}sp", {"scale": .4, "transformOrigin": "50% 50%", "opacity": 1}, {"scale": 1.2, "opacity": 0, "duration": 1.4, "ease": "power1.out"}, "splash!")
RIPPLE = lambda at, n=7: ("to", at, "#{p}rf", {"x": "+=30", "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
BEAMIN = lambda at: ("fromto", at, "#{p}bm", {"opacity": .2}, {"opacity": 1, "duration": 1.4, "ease": "sine.out"}, "the sunshine")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1900)
SH = lambda place, st=None, w=900, dx=-120, dy=60: C(place, "sunny", "head", w, dx, dy, stage=st)        # Sunny's face (room on the left for words)
SV = lambda place, st=None, h=1150, dx=-60, dy=120: V(place, "sunny", "head", h, dx, dy, stage=st)
MC = lambda place, st=None, w=760, dx=0, dy=30: C(place, "mango", "head", w, dx, dy, stage=st)         # Mango's face
MV = lambda place, st=None, h=1000, dx=0, dy=60: V(place, "mango", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=720: C(place, "milo", "body", w, -60, 30, stage=st)                    # Milo
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What does a sloth eat, most of all? Leaves, or fish?", "right": "LEAVES", "wrong": ["FISH"],
     "rev": ("treetop", "Leaves! Green, crunchy leaves, all day long.", "LEAVES!")},
    {"q": "Do leaves give a sloth a lot of energy, or just a little?", "right": "A LITTLE", "wrong": ["A LOT"],
     "rev": ("paper", "Just a little! So a sloth moves slowly, to save it.", "A LITTLE!")},
    {"q": "Can a sloth swim? Yes, or no?", "right": "YES", "wrong": ["NO"],
     "rev": ("jungleriver", "Yes! Sloths are strong swimmers, just like Sunny.", "YES!")},
    {"q": "Where did Sunny go to get warm in the morning? Up to the sunshine, or into the river?", "right": "SUNSHINE", "wrong": ["RIVER"],
     "rev": ("emergent", "Up to the sunshine! Warm and cosy, at the very top of the trees.", "SUNSHINE!")},
    {"q": "Why was Sunny so hard to see in the leaves? Her green fur, or her red hat?", "right": "GREEN FUR", "wrong": ["RED HAT"],
     "rev": ("mangotree", "Her green fur! Tiny green plants grow in it, and she moves so slowly.", "GREEN FUR!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: one leaf, very, very slowly
    S("treetop", SH("treetop", T_ALL, 900, -60, 30), "Why do sloths move so slowly? Look! This sloth is reaching for one green leaf. Slowly, slowly, slowly.", q=True, tag="hook: why so slow?",
      pcam=SV("treetop", T_ALL), cam2=SH("treetop", T_ALL, 800, -40, 30), pcam2=SV("treetop", T_ALL, 1060), props=[SNACK()], hide=["milo"],
      fx=[REACH(0.3, 40, 6.0), SNOD("w:leaf."), ("face", "w:leaf.", "sunny", "happy")],
      words=[("w:sloth", "ONE LEAF...", .3, .72, .8, "sun", (.5, .32), .8), ("w:Slowly,:3", "S-L-O-W!", .62, .78, .8, "pill", (.5, .62), .8)]),
    S("treetop", BC("treetop", T_ALL, 820), "I'm Milo the bluebird! Today, Mango and I spend a whole day with Sunny the sloth, to find out why.", tag="hook: Milo",
      pcam=BV("treetop", T_ALL), cam2=BC("treetop", T_ALL, 660), pcam2=BV("treetop", T_ALL, 820),
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Mango", "milo"), MFLAP("w:whole", 5), ("hop", "w:why.", "milo")],
      words=[("w:Milo", "MILO!", .85, .26, .6, "sun", (.5, .32), .7), ("w:Sunny", "SUNNY!", .3, .62, .7, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the chilly morning, the sunshine, the party, breakfast, why slow
    S("canopy", WIDE, "Early in the morning, high in the jungle trees, Sunny opens her eyes. The night was chilly, and she feels a little cold.", part=1, trans="iris", tag="a chilly morning",
      actors=[SL(*TT), MI(200, 300)], pcam=(1180, 600, 1300), cam2=(1100, 540, 1500), pcam2=(1180, 600, 1220),
      fx=[ASLEEP, WAKE("w:opens"), ("fly", 0.3, "milo", 700, 380, 4.0), MFLAP(0.3, 9), SHIVER("w:chilly,", 11), ("face", "w:cold.", "sunny", "sleepy")],
      words=[("w:morning,", "GOOD MORNING!", .35, .62, .7, "sun", (.5, .32), .7), ("w:chilly,", "BRRR!", .76, .26, .9, "pill", (.5, .62), .8)]),
    S("canopy", SH("canopy", T_ALL), "Brrr. Good morning, Milo. Before I do anything else, I need some warm sunshine.", who="sunny", part=1, tag="Sunny: I need sunshine",
      pcam=SV("canopy", T_ALL), cam2=SH("canopy", T_ALL, 820), pcam2=SV("canopy", T_ALL, 1080),
      fx=[("face", 0.02, "sunny", "sleepy"), SHIVER(0.1, 7), ("face", "w:Milo.", "sunny", "happy"), SNOD("w:sunshine.")],
      words=[("w:sunshine.", "SUNSHINE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("emergent", WIDE, "So up she climbs, slowly, to a bright patch of sunlight at the very top of the trees. Ahh, nice and warm!", part=1, trans="iris", tag="up to the sunshine",
      actors=[SL(TT[0] - 320, TT[1]), MI(1400, 320)], hide=["mango"], pcam=(1060, 560, 1500), cam2=(1040, 520, 1500), pcam2=(1120, 560, 1450),
      props=[BEAM()], fx=[INCH(0.2, 320, 7.0), CLAW(0.2, 4, 1.6), BEAMIN("w:bright"), ("face", "w:Ahh,", "sunny", "happy"), MFLAP("w:warm!", 4)],
      words=[("w:sunlight", "SUNSHINE!", .3, .3, .8, "sun", (.5, .32), .8), ("w:warm!", "WARM!", .7, .7, .8, "pill", (.5, .62), .8)]),
    S("paper_blue", (960, 560, 1700), "After a chilly night, a sloth climbs up to a patch of sunshine, to warm up.", part=1, tag="fact: up to the sunshine to warm up",
      pcam=(960, 560, 2000), props=[prop("sb", A32.slowboard, 960, 640, 1.2), prop("bm", A.sunbeam, 420, 120, .9)],
      fx=[BEAMIN(0.3), ("to", "w:warm", "#{p}sb", {"y": "-=12", "duration": .5, "yoyo": True, "repeat": 3}, "")],
      words=[("w:chilly", "CHILLY NIGHT", .3, .24, .7, "pill", (.5, .3), .7), ("w:warm", "WARM UP!", .7, .24, .8, "sun", (.5, .74), .8)]),
    S("emergent", (1000, 460, 1500), "Whoosh! Mango swings in, branch by branch. Sunny! Milo! There's a party at the big fig tree today!", who="mango", part=1, tag="Mango swings in: a party!",
      actors=[SL(*TT), MA(-120, 420), MI(1560, 250)], pcam=(930, 500, 1800), cam2=(960, 470, 1400), pcam2=(930, 500, 1750),
      props=[BEAM()], fx=[("to", 0.1, "#{p}mango_w", {"x": 560, "duration": 1.6, "ease": "power2.out"}, "Mango swings in"), TAIL(0.1, 7), ("face", 0.02, "mango", "happy"), ("hop", "w:Sunny!", "mango"),
                          ("arm", "w:party", "mango", "l", 105), ("arm", "w:party", "mango", "r", -105), ("hop", "w:today!", "mango")],
      words=[("w:Whoosh!", "WHOOSH!", .55, .24, .8, "sun", (.5, .32), .8), ("w:party", "A PARTY!", .4, .62, .8, "pill", (.5, .62), .8)]),
    S("emergent", MC("emergent", E_ALL, 760), "It's across the river, and it starts before sunset. Will you come, Sunny? Please?", who="mango", part=1, tag="Mango: will you come?",
      pcam=MV("emergent", E_ALL), cam2=MC("emergent", E_ALL, 680), pcam2=MV("emergent", E_ALL, 920), props=[BEAM()],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:river,", "mango", "r", -60), ("arm", "w:come,", "mango", "r", 0), TAIL("w:Please?", 5)],
      words=[("w:sunset.", "BEFORE SUNSET", .27, .6, .6, "sun", (.5, .32), .6)]),
    S("emergent", SH("emergent", E_ALL, 880), "A party? I'd love to come! But first, breakfast. Mmm, leaves.", who="sunny", part=1, tag="Sunny: first, breakfast",
      pcam=SV("emergent", E_ALL), cam2=SH("emergent", E_ALL, 780), pcam2=SV("emergent", E_ALL, 1040), props=[BEAM(), SNACK()], hide=["milo"],
      fx=[("face", 0.02, "sunny", "happy"), SNOD("w:come!"), REACH("w:breakfast.", 34, 2.4), ("face", "w:Mmm,", "sunny", "happy")],
      words=[("w:breakfast.", "BREAKFAST!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("emergent", BC("emergent", E_ALL, 760), "Just leaves? Nothing else? Then why do you move so slowly, Sunny?", part=1, tag="Milo: why so slow?",
      pcam=BV("emergent", E_ALL), cam2=BC("emergent", E_ALL, 680), pcam2=BV("emergent", E_ALL, 860), props=[BEAM()], hide=["sunny", "mango"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:leaves?", 4), ("hop", "w:slowly,", "milo")],
      words=[("w:slowly,", "WHY SO SLOW?", .3, .62, .7, "sun", (.5, .32), .7)]),
    S("paper", (960, 560, 1700), "Leaves are easy to find in the trees. But leaves give a sloth only a little bit of energy, like a jar that is almost empty.", part=1, tag="fact: leaves give little energy",
      pcam=(960, 560, 2000), props=[ENERGY()], fx=[FILL("w:little"), BOLT("w:energy,")],
      words=[("w:leaves:2", "LEAVES", .33, .7, .7, "pill", (.3, .64), .7), ("w:little", "A LITTLE ENERGY", .62, .2, .7, "sun", (.5, .74), .7)]),
    S("paper", (960, 560, 1700), "And a tummy full of leaves takes a long, long time to go all the way through. Up to a whole month!", part=1, tag="fact: up to a month",
      pcam=(960, 560, 2000), props=[MONTH()], fx=[CAL("w:long,", 5.0)],
      words=[("w:month!", "A WHOLE MONTH!", .5, .2, .8, "sun", (.5, .74), .8)]),
    S("emergent", SH("emergent", E_ALL, 820), "So I move slowly, to save my energy. Slow and steady, I always get there.", who="sunny", part=1, tag="Sunny: I save my energy",
      pcam=SV("emergent", E_ALL), cam2=SH("emergent", E_ALL, 740), pcam2=SV("emergent", E_ALL, 1000), props=[BEAM()], hide=["milo"],
      fx=[("face", 0.02, "sunny", "happy"), SNOD("w:energy."), REACH("w:steady,", 20, 2.0)],
      words=[("w:save", "SAVE ENERGY", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("emergent", (1000, 480, 1500), "Then let's start right now, Sunny! The fig tree is far away!", who="mango", part=1, tag="Mango: let's start now",
      actors=E_ALL, pcam=(930, 500, 1800), cam2=(1000, 470, 1400), pcam2=(930, 500, 1750), props=[BEAM()],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:now,", "mango"), TAIL("w:far", 5), ("face", 0.02, "sunny", "happy"), SNOD("w:Sunny!"), MFLAP("w:away!", 4)],
      words=[("w:far", "FAR AWAY!", .35, .7, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: the trip: too slow for Mango, too hard to see, too wet
    S("mangotree", WIDE, "Mango swings ahead, branch to branch, whoosh, whoosh! But when she looks back, Sunny has only gone a tiny way.", part=2, trans="iris", tag="Mango zooms ahead",
      actors=[SL(SX - 260, SY), MH(300, A32.BR_TOP(300) + 6), MI(500, 520)], pcam=(900, 520, 1900), cam2=(1000, 520, 1700), pcam2=(900, 520, 1850),
      fx=[SWING(0.1, 1000, 3.4), SWAYM(0.1, 7), ("fly", 0.2, "milo", 900, 600, 3.0), INCH(0.2, 60, 6.0), CLAW(0.3, 3, 1.4), ("face", "w:back,", "mango", "wow")],
      words=[("w:whoosh,", "WHOOSH!", .75, .62, .8, "sun", (.5, .32), .8), ("w:tiny", "A TINY WAY", .3, .55, .7, "pill", (.5, .62), .7)]),
    S("mangotree", MC("mangotree", G_ALL, 600, 40, 20), "Sunny, you're still all the way back there! Can you hurry, just a little?", who="mango", part=2, tag="Mango: can you hurry?",
      pcam=MV("mangotree", G_ALL, 1000, 0, 60), cam2=MC("mangotree", G_ALL, 560, 40, 20), pcam2=MV("mangotree", G_ALL, 920, 0, 60),
      hide=["milo"], fx=[("face", 0.02, "mango", "wow"), SWAYM(0.1, 5), ("face", "w:hurry,", "mango", "happy")],
      words=[("w:hurry,", "HURRY?", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("mangotree", SH("mangotree", G_ALL, 900), "No hurrying for me! I hang upside down, and go one claw, then the next claw. That's the sloth way.", who="sunny", part=2, tag="Sunny: one claw, then the next",
      pcam=SV("mangotree", G_ALL), cam2=SH("mangotree", G_ALL, 800), pcam2=SV("mangotree", G_ALL, 1060),
      fx=[("face", 0.02, "sunny", "happy"), CLAW("w:upside", 3, 1.3), INCH("w:claw,", 40, 3.0), SNOD("w:way.")],
      words=[("w:upside", "UPSIDE DOWN", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", (960, 560, 1700), "Sloths spend most of their time hanging upside down from branches. They are one of the slowest animals on Earth.", part=2, tag="fact: upside down, very slow",
      pcam=(960, 560, 2000), props=[SLOWB()], fx=[("to", 0.3, "#{p}sbs", {"x": "+=60", "duration": 6.0, "ease": "sine.inOut"}, "the little sloth moves along, slowly")],
      words=[("w:upside", "UPSIDE DOWN", .3, .24, .7, "sun", (.5, .3), .7), ("w:slowest", "SO SLOW!", .7, .78, .8, "pill", (.5, .62), .8)]),
    S("mangotree", (1060, 300, 1300), "So Mango swings back, and slows right down, to Sunny speed. Side by side, they go along together.", part=2, tag="Mango slows down to Sunny speed",
      actors=[SL(SX, SY), MH(1520, A32.BR_TOP(1520) + 6), MI(1500, 520)], hide=["milo"], pcam=(960, 440, 1300), cam2=(1000, 300, 1200), pcam2=(940, 440, 1250),
      fx=[SWING(0.1, -280, 2.4), SWAYM(0.1, 3), ("face", 0.02, "mango", "happy"), INCH("w:slows", 120, 5.0), SWING("w:slows", 120, 5.0), CLAW("w:slows", 3, 1.4), ("face", "w:together.", "sunny", "happy")],
      words=[("w:speed.", "SUNNY SPEED", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("mangotree", MC("mangotree", [MH(1240, A32.BR_TOP(1240) + 6)], 760, 0, 20), "Ooh, going slowly is fun! I can see every flower and every bug on the way.", who="mango", part=2, tag="Mango: going slowly is fun",
      actors=[MH(1240, A32.BR_TOP(1240) + 6)], pcam=MV("mangotree", [MH(1240, A32.BR_TOP(1240) + 6)], 1000, 0, 60), cam2=MC("mangotree", [MH(1240, A32.BR_TOP(1240) + 6)], 680, 0, 20),
      pcam2=MV("mangotree", [MH(1240, A32.BR_TOP(1240) + 6)], 920, 0, 60), fx=[("face", 0.02, "mango", "happy"), SWAYM(0.1, 5), ("face", "w:flower", "mango", "wow"), ("face", "w:bug", "mango", "happy")],
      words=[("w:fun!", "SO FUN!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("mangotree", (900, 420, 1500), "Milo flies a little way ahead to look for the river. When he flies back... where is Sunny?", part=2, trans="iris", tag="Milo can't see Sunny",
      actors=[SL(SX, SY), MI(1600, 300)], hide=["mango"], props=[LEAVES()], pcam=(860, 460, 1300), cam2=(860, 400, 1300), pcam2=(860, 460, 1200),
      fx=[("fly", 0.2, "milo", 1900, 200, 2.0), ("fly", "w:back...", "milo", 1100, 320, 1.6), SWAY(0.1, 9), ("face", "w:where", "milo", "wow"), ("fly", "w:Sunny?", "milo", 980, 400, 1.0)],
      words=[("w:where", "WHERE?", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("mangotree", BC("mangotree", [MI(1250, 420)], 760), "Sunny? I'm looking right at the leaves, and I can't see you anywhere!", part=2, tag="Milo: I can't see you",
      actors=[SL(SX, SY), MI(1250, 420)], pcam=BV("mangotree", [MI(1250, 420)]), cam2=BC("mangotree", [MI(1250, 420)], 680), pcam2=BV("mangotree", [MI(1250, 420)], 860), props=[LEAVES()],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:looking", 5), ("hop", "w:anywhere!", "milo")],
      words=[("w:can't", "CAN'T SEE HER!", .3, .62, .7, "sun", (.5, .32), .7)]),
    S("mangotree", (820, 330, 900), "I'm right here, Milo. Right in front of your beak!", who="sunny", part=2, tag="Sunny: right here",
      actors=[SL(SX, SY)], pcam=(820, 380, 1000), cam2=(830, 330, 820), pcam2=(830, 380, 920), props=[LEAVES()],
      fx=[SWAY(0.1, 5), ("face", 0.02, "sunny", "happy"), REACH("w:here,", 40, 1.8), REACH("w:beak!", 0, 1.4)],
      words=[("w:here,", "HERE I AM!", .35, .72, .8, "pill", (.5, .62), .8)]),
    S("paper", (960, 560, 1700), "Tiny green plants grow in a sloth's fur. The green, and those slow, slow moves, make a sloth very hard to spot among the leaves.", part=2, tag="fact: green fur, hard to spot",
      pcam=(960, 560, 2000), props=[FUR(), prop("fl", A32.leafscreen, 560, 300, 1.1, True)],
      fx=[LENS("w:green"), ("to", "w:slow,", "#{p}fu-lens", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .35, "yoyo": True, "repeat": 3}, ""),
          ("to", "w:make", "#{p}fu-lens", {"rotation": 10, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 3}, "the magnifying glass wobbles"),
          ("show", "w:among", "fl"), ("to", "w:among", "#{p}fl", {"rotation": 6, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "leaves cover the fur")],
      words=[("w:green", "TINY GREEN PLANTS", .5, .2, .7, "sun", (.5, .3), .7), ("w:slow,", "SLOW, SLOW", .84, .24, .6, "pill", (.5, .62), .6), ("w:spot", "HARD TO SPOT!", .5, .78, .7, "pill", (.5, .74), .7)]),
    S("jungleriver", WIDE, "Then, at last, the river! The big fig tree is right there, on the other side. But there's no branch across the water.", part=2, trans="iris", tag="the river: no branch across",
      actors=[SL(LX - 300, LY, .62), MA(200, 900, .56), MI(700, 300)], pcam=(900, 640, 1500), cam2=(1000, 560, 1800), pcam2=(900, 640, 1450),
      props=[RF()], fx=[INCH(0.2, 300, 7.0), CLAW(0.2, 4, 1.4), ("walk", 0.2, "mango", 180, 2.4), ("fly", 0.3, "milo", 1180, 480, 2.4), ("face", "w:branch", "mango", "wow"), RIPPLE(0.1, 9)],
      words=[("w:river!", "THE RIVER!", .3, .3, .8, "sun", (.6, .48), .8), ("w:fig", "THE FIG TREE", .82, .3, .6, "pill", (.5, .62), .6)]),
    S("jungleriver", MC("jungleriver", R_ALL, 760, -150, -60), "Oh no! I can't jump that far. How will we ever get across?", who="mango", part=2, tag="Mango: how will we get across?",
      pcam=MV("jungleriver", R_ALL, 1000, -100, -40), cam2=MC("jungleriver", R_ALL, 680, -150, -60), pcam2=MV("jungleriver", R_ALL, 920, -100, -40),
      fx=[("face", 0.02, "mango", "wow"), ("arm", "w:far.", "mango", "r", -60), ("arm", "w:across?", "mango", "r", 0)],
      words=[("w:far.", "TOO FAR!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("jungleriver", SH("jungleriver", R_ALL, 880, 80), "Don't worry, Mango. This part, I'm very good at. Leave it to me!", who="sunny", part=2, tag="Sunny: leave it to me",
      pcam=SV("jungleriver", R_ALL, 1150, 40), cam2=SH("jungleriver", R_ALL, 780, 80), pcam2=SV("jungleriver", R_ALL, 1040, 40), props=[RF()], hide=["milo"],
      fx=[("face", 0.02, "sunny", "happy"), SNOD("w:good"), RIPPLE(0.1, 7)],
      words=[("w:me!", "LEAVE IT TO ME!", .72, .28, .6, "sun", (.5, .32), .6)]),
    # ---------------------------------------------------------------- PART 3: the swim, the party, the sunset, bedtime
    S("jungleriver", (900, 640, 1500), "Sunny lowers herself, slowly, from the low branch, right down into the river. Splash!", part=3, trans="iris", tag="Sunny goes into the river",
      actors=[SL(LX, LY, .62), MA(380, 900, .56)], pcam=(860, 680, 1400), cam2=(880, 680, 1400), pcam2=(860, 700, 1350),
      props=[RF(), SPL(LX + 40)], fx=[("to", "w:lowers", "#{p}sunny_w", {"y": A.RIVER + 40, "duration": 3.6, "ease": "sine.in"}, "Sunny lowers herself into the water"),
                                      ("to", "w:Splash!", "#{p}sunny_w", {"opacity": 0, "duration": .2}, ""), ("show", "w:Splash!", "sp"), RINGS("w:Splash!"), ("face", "w:Splash!", "mango", "wow"), RIPPLE(0.1, 9)],
      words=[("w:Splash!", "SPLASH!", .7, .3, 1.0, "sun", (.5, .32), .9)]),
    S("jungleriver", (940, 720, 1500), "And look! Sunny is swimming! Her long arms pull through the water, one stroke, then the next.", part=3, tag="Sunny swims",
      actors=[SW(620), MA(380, 900, .56), MI(1150, 580)], pcam=(900, 760, 1400), cam2=(980, 720, 1500), pcam2=(980, 760, 1400),
      props=[RF()], fx=[SWIM(0.1, 380, 9.0), PADDLE(0.1, 13), BOBS(0.1, 13), ("face", 0.02, "sunny", "happy"), ("face", 0.02, "mango", "wow"), ("hop", "w:swimming!", "mango"), MFLAP("w:stroke,", 5), RIPPLE(0.1, 11)],
      words=[("w:swimming!", "SWIMMING!", .3, .3, .9, "sun", (.45, .45), .8)]),
    S("jungleriver", BC("jungleriver", [MI(1180, 520)], 760), "Wow, Sunny! You're so slow up in the trees, but in the water, you're a great swimmer!", part=3, tag="Milo: you're a great swimmer!",
      actors=[MI(1180, 520)], pcam=BV("jungleriver", [MI(1180, 520)]), cam2=BC("jungleriver", [MI(1180, 520)], 680), pcam2=BV("jungleriver", [MI(1180, 520)], 860),
      props=[RF()], fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Wow,", 5), ("hop", "w:swimmer!", "milo"), SWIM(0.1, 60, 4.0), PADDLE(0.1, 9)],
      words=[("w:swimmer!", "GREAT SWIMMER!", .3, .62, .7, "sun", (.5, .32), .7)]),
    S("jungleriver", (1000, 440, 1700), "High above the water, Mango swings across on the long, hanging vines, and Milo flies along beside her.", part=3, tag="Mango swings across on the vines",
      actors=[MH(420, 160, .5), MI(560, 520)], pcam=(1000, 520, 1600), cam2=(1040, 420, 1600), pcam2=(1040, 500, 1500), props=[RF()],
      fx=[SWING(0.1, 1100, 6.0), SWAYM(0.1, 13), ("fly", 0.3, "milo", 1300, 600, 5.6), ("face", 0.02, "mango", "happy"), PADDLE(0.1, 9), RIPPLE(0.1, 9)],
      words=[("w:vines,", "WHEEE!", .3, .62, .8, "sun", (.5, .62), .8)]),
    S("paper_blue", (960, 560, 1700), "Sloths are strong swimmers. A sloth can go from a tree into a river, and swim all the way across.", part=3, tag="fact: strong swimmers",
      pcam=(960, 560, 1800), actors=[("sunny", "slothswim", 700, 760, .8)], props=[prop("rf", A.riverfront, 960, 640, 1.3)],
      fx=[SWIM(0.2, 460, 7.0), PADDLE(0.2, 11), BOBS(0.2, 11)],
      words=[("w:strong", "STRONG SWIMMERS!", .5, .22, .7, "sun", (.5, .3), .7), ("w:tree", "TREE...", .25, .5, .6, "pill", (.3, .5), .6), ("w:across.", "...ACROSS!", .8, .36, .6, "pill", (.7, .68), .6)]),
    S("jungleriver", (1300, 700, 1300), "Swish, swish! Sunny reaches the other side, and climbs out, dripping. Mango and Milo cheer!", part=3, tag="Sunny reaches the other side",
      actors=[SW(1100), MI(1520, 560)], pcam=(1300, 740, 1300), cam2=(1320, 680, 1200), pcam2=(1300, 740, 1250),
      props=[RF()], fx=[SWIM(0.1, 200, 3.4), PADDLE(0.1, 7), ("face", 0.02, "sunny", "happy"), MFLAP("w:cheer!", 6), ("hop", "w:cheer!", "milo"), RIPPLE(0.1, 7)],
      words=[("w:side,", "THE OTHER SIDE!", .3, .3, .7, "sun", (.38, .33), .6), ("w:cheer!", "HOORAY!", .3, .55, .8, "pill", (.65, .45), .8)]),
    S("figtree", WIDE, "Up in the big fig tree, the party begins! Mango shares sweet figs, and Sunny munches her favourite leaves.", part=3, trans="iris", tag="the party in the fig tree",
      actors=F_ALL, pcam=(1000, 560, 1900), cam2=(960, 520, 1700), pcam2=(1000, 560, 1850),
      props=[FIGS(860, 470)], fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("hop", "w:begins!", "mango"), TAIL("w:shares", 7), REACH("w:munches", 34, 2.2), MFLAP("w:party", 5)],
      words=[("w:party", "PARTY TIME!", .4, .72, .8, "sun", (.5, .62), .8)]),
    S("figtree", MC("figtree", F_ALL, 760), "You made it, Sunny! Slow and steady, all the way here.", who="mango", part=3, tag="Mango: you made it!",
      pcam=MV("figtree", F_ALL), cam2=MC("figtree", F_ALL, 680), pcam2=MV("figtree", F_ALL, 920),
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:Sunny!", "mango"), ("arm", "w:steady,", "mango", "l", 105), ("arm", "w:here.", "mango", "l", 0)],
      words=[("w:made", "YOU MADE IT!", .7, .26, .7, "sun", (.5, .32), .7)]),
    S("figtree", SH("figtree", F_ALL, 860), "Thank you for waiting for me, Mango. A slow friend loves a patient friend.", who="sunny", part=3, tag="Sunny: thank you for waiting",
      pcam=SV("figtree", F_ALL), cam2=SH("figtree", F_ALL, 780), pcam2=SV("figtree", F_ALL, 1040), hide=["milo"],
      fx=[("face", 0.02, "sunny", "happy"), SNOD("w:Mango."), REACH("w:patient", 30, 2.0)],
      words=[("w:patient", "PATIENT FRIEND", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("canopy_eve", (1060, 440, 1500), "Then the sun goes down, orange and gold. Sunny reaches for one last leaf, slowly, slowly, just like this morning.", part=3, trans="iris", tag="sunset: one last leaf (callback)",
      actors=[SL(*TT)], pcam=(1180, 560, 1300), cam2=(1160, 420, 1100), pcam2=(1200, 540, 1200),
      props=[SNACK()], fx=[REACH("w:reaches", 30, 5.0), ("face", 0.02, "sunny", "happy"), ("face", "w:sun", "mango", "happy"), SNOD("w:morning.")],
      words=[("w:last", "ONE LAST LEAF", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("canopy_eve", SH("canopy_eve", [SL(*TT)], 860), "Slow is just right for a sloth. Now, it's bedtime. Good night, my friends.", who="sunny", part=3, tag="Sunny: slow is just right",
      actors=[SL(*TT)], pcam=SV("canopy_eve", [SL(*TT)]), cam2=SH("canopy_eve", [SL(*TT)], 780), pcam2=SV("canopy_eve", [SL(*TT)], 1040),
      fx=[("face", 0.02, "sunny", "happy"), SNOD("w:right"), ("face", "w:bedtime.", "sunny", "sleepy"), DOZE("w:friends.")],
      words=[("w:right", "JUST RIGHT!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("canopy_night", (1100, 460, 1400), "Under the moon, Sunny falls asleep, hanging from her branch. Mango curls up close by, and the jungle is quiet.", part=3, tag="Sunny asleep under the moon",
      actors=[SL(*TT), MA(600, 420)], pcam=(1200, 560, 1300), cam2=(1100, 440, 1250), pcam2=(1200, 540, 1250),
      fx=[ASLEEP, ZZ(0.2, 9), ("face", 0.02, "mango", "sleepy"), ("to", "w:curls", "#{p}mango", {"y": "+=8", "duration": .9, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Mango breathes softly")],
      words=[("w:asleep,", "SHH...", .3, .3, .8, "sun", (.5, .32), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Sunny's day?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper":
        qk = dict(cam=(960, 560, 1900), pcam=(960, 560, 2000), props=[ENERGY()], fx=[])
        rk = dict(cam=(960, 560, 1700), pcam=(960, 560, 2000), props=[ENERGY()], fx=[FILL(0.3), BOLT(0.6)])
    elif place == "treetop":
        qk = dict(cam=(1100, 480, 1500), pcam=(1180, 560, 1300), actors=[SL(*TT)], props=[SNACK()], fx=[])
        rk = dict(cam=SH("treetop", T_ALL, 860), pcam=SV("treetop", T_ALL), actors=[SL(*TT)], props=[SNACK()], fx=[REACH(0.3, 34, 2.2), ("face", 0.02, "sunny", "happy")])
    elif place == "jungleriver":
        qk = dict(cam=(1000, 720, 1500), pcam=(1000, 760, 1400), actors=[SW(800)], props=[RF()], fx=[RIPPLE(0.1, 5)])
        rk = dict(cam=(1000, 720, 1300), pcam=(1000, 760, 1300), actors=[SW(800)], props=[RF()], fx=[SWIM(0.2, 160, 3.0), PADDLE(0.2, 7), BOBS(0.2, 7)])
    elif place == "emergent":
        qk = dict(cam=(1040, 520, 1500), pcam=(1100, 580, 1300), actors=[SL(*TT)], props=[BEAM()], fx=[])
        rk = dict(cam=(1100, 470, 1200), pcam=(1150, 560, 1200), actors=[SL(*TT)], props=[BEAM()], fx=[BEAMIN(0.2), ("face", 0.02, "sunny", "happy")])
    else:   # mangotree: Sunny behind the leaves
        qk = dict(cam=(860, 420, 1500), pcam=(860, 460, 1300), actors=[SL(SX, SY)], props=[LEAVES()], fx=[SWAY(0.1, 5)])
        rk = dict(cam=(830, 340, 1000), pcam=(830, 380, 1000), actors=[SL(SX, SY)], props=[LEAVES()], fx=[SWAY(0.1, 5), ("face", 0.02, "sunny", "happy")])
    QUIZ.append(S(place, qk.pop("cam"), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, **{k: v for k, v in qk.items() if k != "fx"},
                  fx=qk["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rk.pop("cam"), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", **{k: v for k, v in rk.items() if k != "fx"},
                  fx=rk["fx"], words=[(f"w:{line.split()[0]}", word, *((.5, .2) if place.startswith("paper") else (.3, .3)), .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("figtree", (1000, 460, 1500), "Thank you, Sunny and Mango, for a slow and happy day in the jungle! Sleep tight, Sunny!", tag="goodbye Sunny and Mango",
      actors=F_ALL, pcam=(940, 560, 1300), cam2=(1000, 450, 1400),
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "sunny", "happy"), ("hop", "w:Mango,", "mango"), SNOD("w:jungle!"), MFLAP("w:tight,", 4)],
      words=[("w:Thank", "THANK YOU!", .3, .62, .8, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep52_short1", "title": "What Does a Sloth Eat for Breakfast?", "band": ("SLOTH", "BREAKFAST?"), "thumb_text": "YUM, LEAVES!", "part": 1,
     "extra_first": [S("emergent", SH("emergent", E_ALL, 880), "What does a sloth eat for breakfast, way up high in the jungle trees?", part=1, q=True, tag="hook: a sloth's breakfast?",
                       actors=[SL(*TT)], pcam=SV("emergent", E_ALL), cam2=SH("emergent", E_ALL, 780), pcam2=SV("emergent", E_ALL, 1040), props=[BEAM(), SNACK()],
                       fx=[REACH(0.3, 34, 3.0), ("face", 0.02, "sunny", "happy")],
                       words=[("w:breakfast,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep52_short2", "title": "Where Is the Sloth Hiding?", "band": ("WHERE IS", "SHE?"), "thumb_text": "PEEKABOO!", "part": 2,
     "extra_first": [S("mangotree", (860, 420, 1500), "Where is the sloth hiding? She's right here, in these leaves... can you see her?", part=2, q=True, tag="hook: where is she?",
                       actors=[SL(SX, SY)], pcam=(860, 460, 1300), cam2=(850, 400, 1300), pcam2=(860, 450, 1200), props=[LEAVES()], fx=[SWAY(0.1, 7)],
                       words=[("w:hiding?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep52_short3", "title": "Can a Sloth Swim Across a River?", "band": ("CAN A SLOTH", "SWIM?"), "thumb_text": "SPLASH!", "part": 3,
     "extra_first": [S("jungleriver", (1000, 720, 1400), "Can a slow, sleepy sloth swim all the way across a river?", part=3, q=True, tag="hook: can a sloth swim?",
                       actors=[SW(700)], pcam=(900, 760, 1400), cam2=(1000, 720, 1300), pcam2=(920, 760, 1350), props=[RF()],
                       fx=[SWIM(0.1, 160, 4.0), PADDLE(0.1, 7), BOBS(0.1, 7)],
                       words=[("w:river?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep52": {"place": "treetop", "cam": (1250, 530, 660), "actors": [("sloth", TT[0], TT[1], .72, False, 'gsap.set("#P-arm",{rotation:40,svgOrigin:"120 104"});')],
                "props": [(A.oneleaf, TT[0] + 230, TT[1] - 12, .9)],
                "words": [("SLOOOW!", 600, 860, 230, "sun", -5)]},
    "zc_ep52_short1": {"place": "emergent", "cam": (1240, 600, 900), "actors": [("sloth", TT[0], TT[1], .72, False, 'gsap.set("#P-arm",{rotation:40,svgOrigin:"120 104"});')],
                       "props": [(A.brightleaf, TT[0] + 200, TT[1] - 12, 1.2)],
                       "words": [("YUM, LEAVES!", 540, 1640, 140, "sun")]},
    "zc_ep52_short2": {"place": "mangotree", "cam": (800, 380, 1000), "actors": [("sloth", SX, SY, .72)], "props": [(A32.leafscreen, SX + 150, SY - 10, .85)],
                       "words": [("PEEKABOO!", 540, 1640, 150, "sun")]},
    "zc_ep52_short3": {"place": "jungleriver", "cam": (860, 760, 1000), "actors": [("slothswim", 760, A.RIVER + 70, .62)], "props": [(A.riverfront, 960, A.RIVER, 1.0), (A.splash, 640, A.RIVER, .8)],
                       "words": [("SPLASH!", 540, 1640, 190, "sun")]},
}
