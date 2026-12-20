"""zc_ep56: "What Can a Tapir Do With Its Nose?" - a cartoon fact lesson (2D, Jungle week: Dot the baby tapir, her mama and Mango the spider
monkey), told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking
pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE", "A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day with Dot, nose first. Cold open on the promise: Dot's snout wiggling, reaching and grabbing a leaf. Milo says his name,
the main intro. Part 1 (the sunny hollow, morning): Mango looks for Dot and cannot see her: her stripes and spots look like the patches of
sunlight (a calf's coat hides it in the dappled light; at about six months it looks like a little grown-up); Dot wants to go to the big fruit
tree across the river (the goal); first breakfast: the leaves are too high, so Dot wraps her snout round the branch and pulls them down; the
snout is her nose and upper lip together, it bends every way, it grabs leaves like a hand. Part 2 (the river: a different kind of problem:
too hot, then too deep): tapirs go into the water to keep cool; Dot pulls up a water plant to munch; the river is deep, but tapirs are good
swimmers, even very young; Dot goes under with only the tip of her snout up: a snorkel; she comes out on the far bank. Part 3 (the fruit
tree: too high even for a snout): Mango hangs by her tail and drops fruit for everyone; tapirs eat leaves, fruit, grass and twigs; the seeds
travel with them and are dropped in new places, where new trees can grow: gardeners of the forest; at sunset Mango looks for Dot again
(callback to the first scene) and finds only a little nose poking out of the river: Dot swimming home with her snorkel.
Nobody is hurt, lost, scared or alone: Mama is with Dot the whole time, "where are you?" is a game of peekaboo, the deep river is a thing
Dot can do, the water is for cooling off (the pages' "when frightened" is not used).

FACTS, read at the source on Dec 20 2026, about 2:30 AM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all six loaded):
 [SDZ]  San Diego Zoo Animals and Plants, Tapir (animals.sandiegozoo.org/node/222): "The tapir's nose and upper lip combine into a flexible
        snout like an elephant's trunk."; "This prehensile mini-trunk (by elephant standards!) is used to grab branches and strip off the
        leaves"; "Using its incredible nose like a finger, the tapir can pluck leaves from tree branches"; "A tapir can move its prehensile
        snout in all directions."; "Tapirs like to spend a lot of time in the water, eating aquatic plants, cooling off, or washing away skin
        parasites."; "They can stay underwater for several minutes."; "Even youngsters are able to swim when just a few days old."; "all tapir
        calves look like brown- and beige-striped watermelons on legs."; "This color pattern is great camouflage for the youngsters in the
        dappled sunlight of the forest"; "when the youngster is about six months old, it looks like a miniature adult."; "They are masters at
        dispersing seeds"; "seeds passing through their digestive tract help reseed for a new generation of plants."
 [SDZWA] San Diego Zoo Wildlife Alliance, "Surprising Swimmers" (Aug 13 2024): "It's flexible and can even be used as a snorkel when
        swimming underwater."; "The strange snout you see on tapirs acts as a snorkel, allowing them to stay submerged for several minutes."
 [LAZ]  Los Angeles Zoo, Baird's Tapir: "Water is an important part of tapir life, and they spend hours each day in water to keep cool.";
        "Tapirs are herbivores, eating fruits, leaves, grasses, and twigs."; "a single calf is born with white stripes and spots, which make
        it look somewhat like a reddish-brown watermelon."
 [NG]   National Geographic, Baird's tapir: the snout's soft tissues make it "extremely flexible and allows it to be used to snatch leaves and
        stems that would otherwise be out of reach."; "tapirs play a critical role as seed dispersers"; "drop those seeds in new areas through
        their feces."; "This helps forests re-seed themselves"; "gardeners of the forest."
 [LS]   Live Science, Facts About Tapirs: "the tapir's trunk is actually its upper lip and nose."; "They use them to pluck leaves and fruit out
        of trees"; "The pattern is good for camouflage, but they lose the stripes as they get older."
 Said as: a tapir's snout is its nose and its upper lip joined together [SDZ, LS]; it bends and turns every way [SDZ, NG]; it grabs branches
 and pulls leaves close, like a hand / finger [SDZ, NG, LS]; a baby tapir is striped and spotted like a little watermelon [SDZ, LAZ]; in the
 spotty sunlight of the forest the pattern helps it hide [SDZ, LS]; at about six months old a young tapir looks like a little grown-up [SDZ];
 tapirs spend hours in the water every day to keep cool [LAZ], and eat water plants there [SDZ]; tapirs are good swimmers, even very young
 ones (Dot: "I could swim when I was just a few days old!") [SDZ, SDZWA]; the snout works like a snorkel, and a tapir can stay under the
 water for several minutes [SDZWA, SDZ]; tapirs eat leaves, fruit, grass and twigs [LAZ]; they carry the seeds of the fruit they eat and
 drop them in new places, where new trees can grow; they are called gardeners of the forest [NG, SDZ].
 Not facts, said as what happens in THIS story: the fruit tree across the river, Mango's help, Dot loving fruit best, peekaboo.
 Dot and her mama were met in za_ep05; the river and its places are za_ep66's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep05 as A05        # Dot ("tapir"), her mama ("tapir_mama"), the hollow, the bush
import art_zc_ep04               # Mango hanging with fruit ("monkey_hangfruit")
import art_za_ep66 as A66        # riverbend, shallows, reedbed, grassbank, river_eve; water in front (wfront), reeds, ripples
import art_zc_ep56 as A          # the low branch, the fruit tree, the fruit pile, the four boards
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


EP = {"id": "zc_ep56", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95},
               "dot": {"voice": "af_sky", "speed": .9, "pitch": 6, "formant": 1.25, "gain": .95},
               "tmama": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "What Can a Tapir Do With Its Nose?", "thumb_text": "WIGGLE!", "series": "Animal Facts with Milo",
      "description": ("What can a tapir do with its nose? Dot the baby tapir has a short, wiggly snout, and today she wants to get to the big fruit "
                      "tree on the other side of the jungle river. Spend one day with Dot, her mama, Mango the spider monkey and Milo the bluebird: "
                      "a gentle jungle animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a baby tapir's stripes and spots help it hide in the spotty sunlight of the forest; that a tapir's snout is its "
                      "nose and upper lip joined together, bends every way and grabs leaves like a hand; that tapirs spend hours in the water to keep "
                      "cool; that tapirs are good swimmers and the snout works like a snorkel; that tapirs eat leaves, fruit, grass and twigs; and "
                      "that tapirs carry seeds to new places, where new trees can grow.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo (Tapir); San Diego Zoo Wildlife Alliance (Surprising Swimmers); Los Angeles Zoo "
                      "(Baird's Tapir); National Geographic (Baird's tapir); Live Science (Facts About Tapirs)."),
      "tags": ["what can a tapir do with its nose", "tapir for kids", "tapir facts for kids", "baby tapir", "jungle animals for kids",
               "rainforest animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Dot the tapir",
               "Mango the monkey", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
G = 930                                   # where feet stand (hollow, river banks)
BRY = A66.BRY                             # the top of the branch over the river in "riverbend" / "river_eve" (430)
WL = {"riverbend": 960, "shallows": 960, "reedbed": 960, "river_eve": 890}       # the water line in each place (art_za_ep66)
X0 = {"riverbend": 660, "shallows": 1000, "reedbed": 560, "river_eve": 660}       # where the water starts
DOT = lambda x, y=G, s=.5, f=False: ("dot", "tapir", x, y, s, f)
MAMA = lambda x, y=G, s=.62, f=False: ("tmama", "tapir_mama", x, y, s, f)
MA = lambda x, y=G, s=.58, f=False: ("mango", "monkey", x, y, s, f)
MH = lambda x, y, s=.58: ("mango", "monkey_hangfruit", x, y, s)                # Mango hanging by her tail, a fruit in each hand
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
HOLLOW = [MAMA(720), DOT(1180), MA(480), MI(800, 500)]
BEND = [MAMA(160), DOT(470), MA(600, BRY + 2), MI(900, 420)]
SHAL = [MAMA(1250, G + 130), DOT(1640, G + 130, .5, True), MA(560), MI(820, 520)]
REED = [DOT(700, G + 120), MI(400, 520)]
BANK = [MAMA(260), DOT(700), MH(1180, 440), MI(500, 480)]
EVE = [MA(760, BRY + 5), MI(1040, 360), DOT(1400, WL["river_eve"] + 200), MAMA(1700, WL["river_eve"] + 170)]
STAGES = {
    "hollow": HOLLOW, "riverbend": BEND, "shallows": SHAL, "reedbed": REED, "grassbank": BANK, "river_eve": EVE,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
BUSH = lambda x=1250, y=980: prop("bu", A05.bush, x, y, 1.0)
PEEK = lambda x=1210, y=800: prop("pk", A05.bush_peek, x, y, .9)
LOWB = lambda x, y, s=.8: prop("lb", A.lowbranch, x, y, s)
TREE = lambda x=1520, y=G: prop("ft", A.fruittree, x, y, 1.0)
PILE = lambda x, y=G + 10, s=.8, hidden=False: prop("fp", A.fruitpile, x, y, s, hidden)
WF = lambda place, pid="wf": prop(pid, lambda q: A66.wfront(q, X0[place], WL[place]), 0, 0, 1.0)
RG = lambda x, y, pid="rg": prop(pid, A66.ring, x, y, .6)
REEDS = lambda x=1260, y=1000: prop("rd", lambda q: A66.reeds(q, 11, 3), x, y, 1.0)
SNOUT_B = lambda y=560, s=.76: prop("sb", A.snoutboard, 960, y, s)
SWIM_B = lambda y=560, s=.76: prop("wb", A.swimboard, 960, y, s)
COAT_B = lambda y=560, s=.76: prop("cb", A.coatboard, 960, y, s)
SEED_B = lambda y=560, s=.76: prop("db", A.seedboard, 960, y, s)


def WIG(at, who="dot", n=5, a=-16): return ("to", at, f"#{{p}}{who}-trunk", {"rotation": a, "svgOrigin": "296 -258", "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who}'s snout wiggles")
def REACH(at, a=-55, d=.5, who="dot", what="Dot's snout reaches up"): return ("to", at, f"#{{p}}{who}-trunk", {"rotation": a, "svgOrigin": "296 -258", "duration": d, "ease": "power2.inOut"}, what)
def NECK(at, a, d=.6, who="dot", what="Dot tips her head up"): return ("to", at, f"#{{p}}{who}-neck", {"rotation": a, "svgOrigin": "150 -240", "duration": d, "ease": "sine.inOut"}, what)
def MUNCH(at, n=5, who="dot"): return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "y": 8, "duration": .18, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} munches")
def SINK(at, dy, d=1.4, who="dot", what="Dot goes deeper into the water"): return ("to", at, f"#{{p}}{who}_w", {"y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, what)
def RISE(at, dy, d=1.2, who="dot", what="Dot comes up"): return ("to", at, f"#{{p}}{who}_w", {"y": f"-={dy}", "duration": d, "ease": "sine.out"}, what)
def GLIDE(at, dx, d, who="dot", what="Dot swims along"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, what)
def RINGS(at, pid="rg"): return ("fromto", at, f"#{{p}}{pid}-in", {"opacity": .9, "scale": .5, "transformOrigin": "50% 50%"}, {"opacity": 0, "scale": 1.6, "duration": 1.6, "repeat": 2, "ease": "sine.out"}, "ripples ring out")
NORING = lambda pid="rg": ("fromto", 0.02, f"#{{p}}{pid}-in", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def SHOW(at, sel, what=""): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def HIDE0(sel): return ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def TAILS(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def SWING(at, n=3): return ("to", at, "#{p}mango-swing", {"rotation": 6, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Mango swings from her tail")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def RUSTLE(at, n=5): return ("to", at, "#{p}bu-leaves", {"rotation": 1.5, "svgOrigin": "0 0", "duration": .12, "yoyo": True, "repeat": n}, "the bush rustles")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1920)
DC = lambda place, st=None, w=900, dx=-60, dy=-30: C(place, "dot", "head", w, dx, dy, stage=st)        # Dot whole-ish, her face right of middle, room for words left
DV = lambda place, st=None, h=1150, dx=-40, dy=60: V(place, "dot", "head", h, dx, dy, stage=st)
TC = lambda place, st=None, w=980, dx=-60, dy=-40: C(place, "tmama", "head", w, dx, dy, stage=st)      # Mama
TV = lambda place, st=None, h=1250, dx=-40, dy=60: V(place, "tmama", "head", h, dx, dy, stage=st)
MC = lambda place, st=None, w=820, dx=120, dy=30: C(place, "mango", "head", w, dx, dy, stage=st)       # Mango's face on the left, room for words right
MV = lambda place, st=None, h=1100, dx=0, dy=80: V(place, "mango", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=760: C(place, "milo", "body", w, -60, 30, stage=st)
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK_Q = [
    {"q": "What is a tapir's snout made of? Its nose and lip, or its ears?", "right": "NOSE AND LIP", "wrong": ["EARS"],
     "rev": ("snout", "Its nose and its lip, joined together! That's why it bends every way.", "NOSE + LIP!")},
    {"q": "What helped baby Dot hide in the sunny spots? Her stripes, or her tail?", "right": "HER STRIPES", "wrong": ["HER TAIL"],
     "rev": ("coat", "Her stripes and spots! They look just like the spotty sunlight.", "STRIPES!")},
    {"q": "Why do tapirs go into the water on a hot day? To keep cool, or to sleep?", "right": "KEEP COOL", "wrong": ["TO SLEEP"],
     "rev": ("swim", "To keep cool! Tapirs spend hours in the water, every day.", "SO COOL!")},
    {"q": "Under the water, Dot's snout poked up like what? A snorkel, or a hat?", "right": "A SNORKEL", "wrong": ["A HAT"],
     "rev": ("swim", "A snorkel! Just the tip pokes up into the air.", "SNORKEL!")},
    {"q": "What do tapirs carry to new places, so new trees can grow? Seeds, or shells?", "right": "SEEDS", "wrong": ["SHELLS"],
     "rev": ("seed", "Seeds! Tapirs are gardeners of the forest.", "SEEDS!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Dot's snout wiggling, reaching, grabbing
    S("hollow", (1240, 760, 1100), "What can a tapir do with its nose? Look! This little nose can wiggle, and reach, and grab!",
      q=True, tag="hook: the wiggly nose", actors=[DOT(1100)], props=[LOWB(1360, 640, .8)], cam2=(1250, 750, 980),
      pcam=(1200, 760, 1250), pcam2=(1200, 760, 1150),
      fx=[("face", 0.02, "dot", "happy"), WIG(0.02, "dot", 9), REACH("w:reach,", -50, .5), ("to", "w:grab!", "#{p}lb-bunch", {"rotation": -6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1}, "the branch bends"),
          ("to", "w:grab!", "#{p}lb-l4", {"y": 260, "opacity": 0, "duration": .8, "ease": "power1.in"}, "a leaf comes off")],
      words=[("w:nose?", "NOSE?", .3, .3, .8, "sun", (.4, .32), .8), ("w:wiggle,", "WIGGLE!", .76, .68, .7, "pill", (.6, .62), .7)]),
    S("hollow", BC("hollow", HOLLOW, 820), "I'm Milo the bluebird! Today, Mango and I spend a whole day with Dot the baby tapir, nose first.", tag="hook: Milo",
      pcam=BV("hollow", HOLLOW), cam2=BC("hollow", HOLLOW, 680), pcam2=BV("hollow", HOLLOW, 820), hide=["mango", "dot", "tmama"],
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Mango", "milo"), MFLAP("w:Dot", 5), ("hop", "w:first.", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .6, "sun", (.5, .32), .7), ("w:Dot", "DOT!", .3, .62, .7, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the hollow: hiding in the sunny spots, the goal, breakfast up high, the snout
    S("hollow", WIDE, "It's morning in the sunny hollow. Mango swings down from the trees, to look for her friend Dot.", part=1, trans="iris", tag="morning: Mango looks for Dot",
      actors=[MA(120), MI(-80, 420), DOT(1180), MAMA(720)], props=[BUSH(), PEEK()], pcam=(860, 640, 1800), cam2=(900, 580, 1760), pcam2=(860, 640, 1820), hide=["tmama"],
      fx=[("walk", 0.2, "mango", 360, 2.6), ("fly", 0.2, "milo", 800, 500, 3.6), MFLAP(0.2, 11), ("face", 0.02, "mango", "happy"), TAILS("w:look", 5)],
      words=[("w:morning", "GOOD MORNING!", .72, .22, .7, "sun", (.6, .3), .7)]),
    S("hollow", MC("hollow", HOLLOW), "Dot? Where are you? I can only see leaves, and spots of sunshine.", who="mango", part=1, tag="Mango: where are you?",
      pcam=MV("hollow", HOLLOW), cam2=MC("hollow", HOLLOW, 740), pcam2=MV("hollow", HOLLOW, 1020), hide=["milo", "dot", "tmama"], props=[BUSH(), PEEK()],
      fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:Where", "mango", -8), ("lookat", "w:leaves,", "mango", 8), ("face", "w:sunshine.", "mango", "happy")],
      words=[("w:Dot?", "DOT?", .72, .3, .8, "sun", (.5, .32), .8)]),
    S("hollow", (900, 720, 1100), "Peekaboo! Here I am, Mango! I was right here, the whole time.", who="dot", part=1, tag="Dot: peekaboo",
      actors=[DOT(1180, G, .5, True)], props=[BUSH(), PEEK()], pcam=(900, 740, 1300), cam2=(860, 720, 980), pcam2=(860, 740, 1220),
      fx=[RUSTLE(0.1, 5), HIDE0("#{p}pk"), ("walk", "w:Peekaboo!", "dot", -380, 1.3), ("face", 0.02, "dot", "happy"), WIG("w:Here", "dot", 5), ("hop", "w:time.", "dot")],
      words=[("w:Peekaboo!", "PEEKABOO!", .3, .3, .8, "sun", (.5, .3), .8)]),
    S("hollow", MC("hollow", [MA(700)]), "Dot! I looked right at you, and I didn't see you at all. What a good hider!", who="mango", part=1, tag="Mango: I didn't see you",
      actors=[MA(700)], pcam=MV("hollow", [MA(700)]), cam2=MC("hollow", [MA(700)], 740), pcam2=MV("hollow", [MA(700)], 1020),
      fx=[("face", 0.02, "mango", "wow"), ("hop", "w:Dot!", "mango"), ("face", "w:What", "mango", "happy"), TAILS("w:hider!", 5)],
      words=[("w:hider!", "GOOD HIDER!", .72, .3, .75, "sun", (.5, .32), .75)]),
    S("hollow", BC("hollow", HOLLOW, 760), "Dot, your stripes and spots looked just like the sunny spots on the ground!", part=1, tag="Milo: stripes like sunny spots",
      pcam=BV("hollow", HOLLOW), cam2=BC("hollow", HOLLOW, 680), pcam2=BV("hollow", HOLLOW, 820), hide=["mango", "dot", "tmama"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:stripes", 5), ("face", "w:sunny", "milo", "happy"), ("hop", "w:ground!", "milo")],
      words=[("w:stripes", "STRIPES!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("paper", **BOARD, say="A baby tapir is striped and spotted, like a little watermelon. In the spotty sunlight of the forest, the pattern helps it hide.", part=1, tag="fact: the coat hides a calf",
      props=[COAT_B()],
      fx=[HIDE0("#{p}cb-arrow"), WIG("w:watermelon.", "cbd", 3), ("to", "w:hide.", "#{p}cb-dot", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 1}, "")],
      words=[("w:watermelon.", "WATERMELON!", .5, .2, .55, "sun", (.5, .24), .42), ("w:hide.", "HIDE!", .3, .36, .6, "pill", (.3, .4), .5)]),
    S("paper", **BOARD, say="When a young tapir is about six months old, it looks like a little grown up, just like its mama.", who="tmama", part=1, tag="fact: six months, a little grown-up",
      props=[COAT_B()],
      fx=[SHOW("w:six", "#{p}cb-arrow", "the arrow"), WIG("w:mama.", "cbm", 3)],
      words=[("w:six", "6 MONTHS", .72, .22, .55, "sun", (.73, .3), .42)]),
    S("hollow", DC("hollow", [DOT(1000)], 900), "Mama, after breakfast, can we go to the big fruit tree, on the other side of the river?", who="dot", part=1, tag="Dot: the fruit tree (the goal)",
      actors=[DOT(1000)], pcam=DV("hollow", [DOT(1000)]), cam2=DC("hollow", [DOT(1000)], 820), pcam2=DV("hollow", [DOT(1000)], 1080),
      fx=[("face", 0.02, "dot", "happy"), WIG("w:breakfast,", "dot", 3), ("hop", "w:fruit", "dot"), ("lookat", "w:river?", "dot", -8)],
      words=[("w:fruit", "FRUIT TREE!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("hollow", TC("hollow", HOLLOW), "Yes, we can, Dot. We'll all go together. But first, a good breakfast!", who="tmama", part=1, tag="Mama: first, breakfast",
      pcam=TV("hollow", HOLLOW), cam2=TC("hollow", HOLLOW, 900), pcam2=TV("hollow", HOLLOW, 1180), hide=["mango", "milo", "dot"],
      fx=[("face", 0.02, "tmama", "happy"), ("nod", "w:Yes,", "tmama"), WIG("w:breakfast!", "tmama", 3)],
      words=[("w:breakfast!", "BREAKFAST!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("hollow", (1240, 760, 1200), "The juiciest leaves hang from a branch, way up above Dot's head. Too high to reach!", part=1, tag="the leaves are up high",
      actors=[DOT(1100)], props=[LOWB(1360, 640, .8)], pcam=(1240, 760, 1400), cam2=(1250, 750, 1080), pcam2=(1240, 760, 1320),
      fx=[("face", 0.02, "dot", "happy"), ("lookat", "w:branch,", "dot", -12), ("hop", "w:Too", "dot"), ("face", "w:high", "dot", "wow")],
      words=[("w:high", "TOO HIGH!", .3, .3, .75, "pill", (.4, .3), .7)]),
    S("hollow", MC("hollow", [MA(560)]), "Shall I climb up and get them for you, Dot? I'm good at climbing!", who="mango", part=1, tag="Mango: shall I climb?",
      actors=[MA(560)], pcam=MV("hollow", [MA(560)]), cam2=MC("hollow", [MA(560)], 740), pcam2=MV("hollow", [MA(560)], 1020),
      fx=[("face", 0.02, "mango", "happy"), TAILS("w:climb", 5), ("hop", "w:climbing!", "mango")],
      words=[("w:climb", "CLIMB?", .72, .3, .8, "sun", (.5, .32), .8)]),
    S("hollow", (1250, 740, 1000), "No, thank you! Watch my nose. Up, up, wrap around, and pull! Munch, munch!", who="dot", part=1, tag="Dot pulls the branch down",
      actors=[DOT(1100)], props=[LOWB(1360, 640, .8)], pcam=(1260, 760, 1200), cam2=(1250, 740, 900), pcam2=(1260, 760, 1120),
      fx=[("face", 0.02, "dot", "happy"), NECK("w:Up,", -14, .6), REACH("w:Up,", -60, .6), WIG("w:wrap", "dot", 3),
          ("to", "w:pull!", "#{p}lb_w", {"y": "+=120", "duration": .7, "ease": "power2.out"}, "the branch comes down"),
          ("to", "w:Munch,", "#{p}lb-l2,#{p}lb-l3", {"opacity": 0, "duration": .5, "stagger": .5}, "the leaves are eaten"), MUNCH("w:Munch,", 4)],
      words=[("w:pull!", "PULL!", .3, .3, .8, "sun", (.4, .32), .8), ("w:Munch,", "MUNCH!", .8, .7, .7, "pill", (.6, .62), .7)]),
    S("paper_blue", **BOARD, say="A tapir's snout is its nose and its upper lip, joined together. It can bend and turn every way, to grab leaves and pull them close.", part=1, tag="fact: nose and lip together",
      props=[SNOUT_B()],
      fx=[SHOW("w:nose", "#{p}sb-nose", "the nose part lights up"), SHOW("w:lip,", "#{p}sb-lip", "the lip part lights up"), SHOW("w:bend", "#{p}sb-arr", "arrows every way"),
          ("to", "w:turn", "#{p}sbt-trunk", {"rotation": -14, "svgOrigin": "296 -258", "duration": .25, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the snout bends")],
      words=[("w:nose", "NOSE", .72, .22, .55, "sun", (.7, .26), .45), ("w:lip,", "+ LIP", .72, .7, .55, "pill", (.7, .62), .45)]),
    S("hollow", MC("hollow", [MA(700)]), "A nose that grabs, just like a hand! Dot, your snout is amazing.", who="mango", part=1, tag="Mango: like a hand",
      actors=[MA(700)], pcam=MV("hollow", [MA(700)]), cam2=MC("hollow", [MA(700)], 740), pcam2=MV("hollow", [MA(700)], 1020),
      fx=[("face", 0.02, "mango", "wow"), ("hop", "w:grabs,", "mango"), ("face", "w:Dot,", "mango", "happy"), TAILS("w:amazing.", 5)],
      words=[("w:hand!", "LIKE A HAND!", .72, .3, .75, "sun", (.5, .32), .75)]),
    # ---------------------------------------------------------------- PART 2: the river: too hot, then too deep: into the water to keep cool, a water plant, the swim, the snorkel
    S("riverbend", WIDE, "So the friends set off for the fruit tree. But when they reach the river, the sun is hot, hot, hot!", part=2, trans="iris", tag="the river: so hot",
      actors=[MAMA(-200), DOT(-60), MA(600, BRY + 2), MI(300, 400)], pcam=(600, 700, 1900), cam2=(760, 580, 1720), pcam2=(600, 700, 1900),
      fx=[("walk", 0.2, "tmama", 440, 3.0), ("walk", 0.2, "dot", 600, 3.0), MFLAP(0.2, 15), ("fly", 0.2, "milo", 900, 420, 3.0), ("face", 0.02, "dot", "happy"), ("face", "w:hot,", "dot", "wow")],
      words=[("w:hot,", "SO HOT!", .7, .55, .8, "sun", (.55, .72), .8)]),
    S("riverbend", DC("riverbend", BEND, 860, -40, -30), "Phew! I'm so hot, Mama. My ears are hot, and even my nose is hot!", who="dot", part=2, tag="Dot: I'm so hot",
      pcam=DV("riverbend", BEND), cam2=DC("riverbend", BEND, 780, -40, -30), pcam2=DV("riverbend", BEND, 1080), hide=["mango", "milo", "tmama"],
      fx=[("face", 0.02, "dot", "wow"), WIG("w:nose", "dot", 5), ("hop", "w:hot!", "dot")],
      words=[("w:Phew!", "PHEW!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("shallows", (1300, 800, 1500), "Then let's do what tapirs love best. Into the water, to keep cool!", who="tmama", part=2, trans="iris", tag="Mama: into the water",
      actors=[MAMA(700), DOT(950)], props=[WF("shallows")], pcam=(1460, 740, 1600), cam2=(1320, 800, 1360), pcam2=(1460, 740, 1520),
      fx=[("face", 0.02, "tmama", "happy"), ("walk", "w:Into", "tmama", 550, 2.0), ("walk", "w:Into", "dot", 700, 2.2), SINK("w:water,", 130, 1.0, "tmama", "Mama wades in"), SINK("w:water,", 130, 1.0)],
      words=[("w:cool!", "SPLASH!", .7, .3, .8, "sun", (.6, .32), .8)]),
    S("shallows", (1450, 760, 1200), "Tapirs spend hours in the water, every day, to keep cool. Splish, splash!", part=2, tag="fact: hours in the water",
      actors=[MAMA(1250, G + 130), DOT(1640, G + 130, .5, True)], props=[WF("shallows"), RG(1600, 960)], pcam=(1450, 760, 1300), cam2=(1450, 740, 1080), pcam2=(1450, 760, 1220),
      fx=[NORING(), ("face", 0.02, "dot", "happy"), ("face", 0.02, "tmama", "happy"), RINGS("w:Splish,"), ("hop", "w:Splish,", "dot"), WIG("w:cool.", "dot", 3), WIG("w:hours", "tmama", 3)],
      words=[("w:hours", "HOURS!", .3, .3, .8, "sun", (.4, .32), .8), ("w:Splish,", "SPLISH!", .72, .25, .7, "pill", (.66, .42), .7)]),
    S("shallows", DC("shallows", SHAL, 860, 40, 0), "Ahh! The cool water feels so good on my ears, and on my tummy too.", who="dot", part=2, tag="Dot: the cool water",
      pcam=DV("shallows", SHAL), cam2=DC("shallows", SHAL, 780, 40, 0), pcam2=DV("shallows", SHAL, 1080), hide=["mango", "milo", "tmama"], props=[WF("shallows")],
      fx=[("face", 0.02, "dot", "happy"), WIG("w:ears,", "dot", 3), ("face", "w:tummy", "dot", "sleepy"), ("face", "w:too.", "dot", "happy")],
      words=[("w:Ahh!", "AHH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("reedbed", (900, 800, 1200), "Dot wiggles her snout down into the water, and pulls up a soft water plant to munch.", part=2, tag="a water plant",
      actors=[DOT(700, G + 120)], props=[WF("reedbed"), REEDS(1380, 1000)], pcam=(860, 800, 1300), cam2=(900, 800, 1060), pcam2=(860, 800, 1220),
      fx=[("face", 0.02, "dot", "happy"), REACH("w:down", 20, .5), REACH("w:pulls", -30, .5, what="up comes a water plant"), MUNCH("w:munch.", 3)],
      words=[("w:plant", "YUM!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("riverbend", MC("riverbend", BEND, 820, 120, 60), "The fruit tree is over there, Dot, on the other side! But the river is so deep here.", who="mango", part=2, tag="Mango: the river is deep",
      pcam=MV("riverbend", BEND), cam2=MC("riverbend", BEND, 740, 120, 60), pcam2=MV("riverbend", BEND, 1020), hide=["milo", "dot", "tmama"],
      fx=[("face", 0.02, "mango", "happy"), ("lookat", "w:over", "mango", -6), TAILS("w:side!", 3), ("face", "w:deep", "mango", "wow")],
      words=[("w:deep", "SO DEEP!", .72, .3, .8, "pill", (.5, .32), .8)]),
    S("riverbend", DC("riverbend", BEND, 860, -40, -30), "That's okay! Tapirs are good swimmers. I could swim when I was just a few days old!", who="dot", part=2, tag="Dot: tapirs swim",
      pcam=DV("riverbend", BEND), cam2=DC("riverbend", BEND, 780, -40, -30), pcam2=DV("riverbend", BEND, 1080), hide=["mango", "milo", "tmama"],
      fx=[("face", 0.02, "dot", "happy"), ("hop", "w:swimmers.", "dot"), WIG("w:days", "dot", 5)],
      words=[("w:swimmers.", "SWIMMERS!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("riverbend", TC("riverbend", BEND), "Off you go, Dot. I'm right here behind you, all the way.", who="tmama", part=2, tag="Mama: I'm right behind you",
      pcam=TV("riverbend", BEND), cam2=TC("riverbend", BEND, 900), pcam2=TV("riverbend", BEND, 1180), hide=["mango", "milo", "dot"],
      fx=[("face", 0.02, "tmama", "happy"), ("nod", "w:go,", "tmama"), WIG("w:way.", "tmama", 3)],
      words=[("w:behind", "TOGETHER!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("riverbend", (1100, 720, 1300), "Dot paddles out, deeper, and deeper. Then down she goes, under the water!", part=2, tag="Dot swims out and goes under",
      actors=[DOT(560), MAMA(200), MA(600, BRY + 2)], props=[WF("riverbend"), RG(1300, 960)], pcam=(1100, 760, 1500), cam2=(1300, 800, 1100), pcam2=(1300, 820, 1300), hide=["milo", "mango"],
      fx=[NORING(), ("face", 0.02, "dot", "happy"), ("walk", 0.2, "dot", 380, 2.0), SINK("w:deeper,", 120, 1.6), GLIDE("w:Then", 360, 2.6), NECK("w:down", -50, .8),
          SINK("w:down", 80, 1.2, what="under she goes"), RINGS("w:under")],
      words=[("w:under", "UNDER!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("riverbend", BC("riverbend", [MI(900, 420)], 760), "Where did Dot go? I can only see the tip of her nose, poking up out of the water!", part=2, tag="Milo: only a nose",
      actors=[MI(900, 420)], pcam=BV("riverbend", [MI(900, 420)]), cam2=BC("riverbend", [MI(900, 420)], 680), pcam2=BV("riverbend", [MI(900, 420)], 820),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Where", 5), ("hop", "w:nose,", "milo"), ("face", "w:water!", "milo", "happy")],
      words=[("w:nose,", "A NOSE!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="Under the water, a tapir's snout works like a snorkel. With just the tip up in the air, it can stay under for several minutes.", part=2, tag="fact: the snorkel",
      props=[SWIM_B()],
      fx=[("to", 0.2, "#{p}wb-sw", {"x": "+=40", "duration": 3.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Dot swims under the water"),
          ("fromto", "w:tip", "#{p}wb-air", {"opacity": 0, "y": 10}, {"opacity": 1, "y": -10, "duration": .6, "repeat": 3, "yoyo": True}, "air at the tip"),
          ("fromto", 0.3, "#{p}wb-b0,#{p}wb-b1,#{p}wb-b2", {"y": 40, "opacity": 0}, {"y": -30, "opacity": 1, "duration": 1.2, "stagger": .4, "repeat": 3}, "bubbles")],
      words=[("w:snorkel.", "SNORKEL!", .72, .24, .6, "sun", (.7, .26), .5)]),
    S("riverbend", MC("riverbend", BEND, 820, 120, 60), "A snorkel nose! I'll swing along the branches, and meet you over there.", who="mango", part=2, tag="Mango: a snorkel nose",
      pcam=MV("riverbend", BEND), cam2=MC("riverbend", BEND, 740, 120, 60), pcam2=MV("riverbend", BEND, 1020), hide=["milo", "dot", "tmama"],
      fx=[("face", 0.02, "mango", "wow"), ("hop", "w:snorkel", "mango"), ("face", "w:I'll", "mango", "happy"), TAILS("w:swing", 5)],
      words=[("w:snorkel", "SNORKEL NOSE!", .72, .3, .7, "sun", (.5, .32), .7)]),
    S("grassbank", (900, 660, 1500), "Up comes Dot, on the far bank, dripping wet and very proud. I swam all the way across!", who="dot", part=2, trans="iris", tag="Dot on the far bank",
      actors=[DOT(260), MI(1150, 450), MA(1200)], pcam=(900, 700, 1600), cam2=(940, 660, 1300), pcam2=(900, 700, 1520), hide=["tmama"],
      fx=[("walk", 0.2, "dot", 400, 2.0), ("face", 0.02, "dot", "happy"), ("hop", "w:proud.", "dot"), WIG("w:across!", "dot", 5), ("walk", 0.2, "mango", -200, 1.6)],
      words=[("w:across!", "I DID IT!", .3, .3, .8, "sun", (.45, .32), .8)]),
    S("grassbank", TC("grassbank", [MAMA(400)]), "Here I come too! Well done, Dot. What a strong little swimmer you are.", who="tmama", part=2, tag="Mama: well done",
      actors=[MAMA(400)], pcam=TV("grassbank", [MAMA(400)]), cam2=TC("grassbank", [MAMA(400)], 900), pcam2=TV("grassbank", [MAMA(400)], 1180),
      fx=[("walk", 0.1, "tmama", 120, 1.2), ("face", 0.02, "tmama", "happy"), ("nod", "w:Well", "tmama"), WIG("w:swimmer", "tmama", 3)],
      words=[("w:done,", "WELL DONE!", .3, .3, .75, "sun", (.5, .32), .75)]),
    # ---------------------------------------------------------------- PART 3: the fruit tree: too high even for a snout, Mango's help, what tapirs eat, seeds, home at sunset
    S("grassbank", WIDE, "And there is the big fruit tree! But the ripe, golden fruit hangs way up high, too high even for a snout.", part=3, tag="the fruit tree: too high",
      actors=[MAMA(260), DOT(700), MA(1100), MI(760, 330)], props=[TREE()], pcam=(1000, 640, 1800), cam2=(1000, 580, 1720), pcam2=(1000, 640, 1820),
      fx=[("face", 0.02, "dot", "happy"), ("lookat", "w:golden", "dot", -12), REACH("w:high,", -55, .5), REACH("w:snout.", 0, .5, what="the snout comes back down")],
      words=[("w:high,", "SO HIGH!", .56, .42, .8, "pill", (.5, .45), .8)]),
    S("grassbank", DC("grassbank", BANK, 860), "My snout can't reach that high. Mango, will you help me, please?", who="dot", part=3, tag="Dot asks Mango for help",
      pcam=DV("grassbank", BANK), cam2=DC("grassbank", BANK, 780), pcam2=DV("grassbank", BANK, 1080), hide=["mango", "milo", "tmama"],
      fx=[("face", 0.02, "dot", "sad"), WIG("w:high.", "dot", 3), ("face", "w:Mango,", "dot", "happy")],
      words=[("w:help", "HELP?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("grassbank", (1100, 700, 1400), "Of course! Up I go. Here, Dot! One for you, one for Mama, and one for Milo!", who="mango", part=3, tag="Mango drops the fruit",
      actors=[MH(1180, 440)], props=[TREE(), PILE(900, hidden=True)], pcam=(1100, 720, 1500), cam2=(1100, 700, 1240), pcam2=(1100, 720, 1420),
      fx=[("face", 0.02, "mango", "happy"), SWING(0.2, 4), ("fromto", "w:One", "#{p}fp-a", {"opacity": 1, "y": -500}, {"y": 0, "duration": .6, "ease": "bounce.out"}, "a fruit drops"),
          SHOW("w:One", "#{p}fp_w"), ("fromto", "w:Mama,", "#{p}fp-b", {"y": -500}, {"y": 0, "duration": .6, "ease": "bounce.out"}, ""),
          ("fromto", "w:Milo!", "#{p}fp-c", {"y": -500}, {"y": 0, "duration": .6, "ease": "bounce.out"}, ""), HIDE0("#{p}fp-a,#{p}fp-b,#{p}fp-c"),
          ("to", "w:One", "#{p}fp-a", {"opacity": 1, "duration": .05}, ""), ("to", "w:Mama,", "#{p}fp-b", {"opacity": 1, "duration": .05}, ""), ("to", "w:Milo!", "#{p}fp-c", {"opacity": 1, "duration": .05}, "")],
      words=[("w:One", "ONE!", .3, .3, .7, "sun", (.4, .3), .7)]),
    S("grassbank", DC("grassbank", BANK, 860), "Thank you, Mango! You're the best tree climber in the whole jungle.", who="dot", part=3, tag="Dot: thank you, Mango",
      pcam=DV("grassbank", BANK), cam2=DC("grassbank", BANK, 780), pcam2=DV("grassbank", BANK, 1080), hide=["mango", "milo", "tmama"],
      fx=[("face", 0.02, "dot", "happy"), ("hop", "w:Mango!", "dot"), WIG("w:climber", "dot", 5)],
      words=[("w:climber", "THE BEST!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("grassbank", (760, 720, 1400), "Tapirs eat leaves, fruit, grass, and twigs. But Dot loves fruit best of all. Munch, munch, munch!", part=3, tag="fact: what tapirs eat",
      actors=[DOT(800), MAMA(360)], props=[PILE(1150)], pcam=(700, 760, 1500), cam2=(780, 720, 1240), pcam2=(700, 760, 1420),
      fx=[("face", 0.02, "dot", "happy"), REACH("w:leaves,", 20, .5), MUNCH("w:Munch,", 5), ("to", "w:Munch,", "#{p}fp-a", {"opacity": 0, "duration": .8}, "a fruit is eaten"), WIG("w:twigs.", "tmama", 3)],
      words=[("w:leaves,", "LEAVES", .3, .22, .6, "sun", (.3, .3), .5), ("w:fruit,", "FRUIT", .52, .22, .6, "pill", (.5, .38), .5), ("w:grass,", "GRASS", .74, .22, .6, "sun", (.7, .3), .5)]),
    S("grassbank", BC("grassbank", BANK, 760), "Look, Dot! There are little seeds inside your fruit. What happens to them?", part=3, tag="Milo: seeds inside",
      pcam=BV("grassbank", BANK), cam2=BC("grassbank", BANK, 680), pcam2=BV("grassbank", BANK, 820), hide=["mango", "dot", "tmama"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Look,", 5), ("hop", "w:seeds", "milo"), ("face", "w:happens", "milo", "happy")],
      words=[("w:seeds", "SEEDS!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("grassbank", TC("grassbank", BANK), "When tapirs eat fruit, they carry the seeds along with them, and drop them far away, in new places.", who="tmama", part=3, tag="Mama: we carry the seeds",
      pcam=TV("grassbank", BANK), cam2=TC("grassbank", BANK, 900), pcam2=TV("grassbank", BANK, 1180), hide=["mango", "milo", "dot"],
      fx=[("face", 0.02, "tmama", "happy"), ("nod", "w:carry", "tmama"), WIG("w:far", "tmama", 3)],
      words=[("w:places.", "NEW PLACES!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("paper_pink", **BOARD, say="New trees can grow where the seeds land. That's why tapirs are called gardeners of the forest!", part=3, tag="fact: gardeners of the forest",
      props=[SEED_B()],
      fx=[HIDE0("#{p}db-s0,#{p}db-s1,#{p}db-s2"), ("to", 0.3, "#{p}db-s0,#{p}db-s1,#{p}db-s2", {"opacity": 1, "duration": .3, "stagger": .5}, "seeds drop behind the tapir"),
          ("fromto", "w:grow", "#{p}db-sprout", {"scale": 0, "transformOrigin": "50% 100%"}, {"scale": 1, "duration": 1.4, "ease": "back.out"}, "a new tree sprouts")],
      words=[("w:grow", "GROW!", .76, .2, .6, "sun", (.72, .26), .5), ("w:gardeners", "GARDENERS!", .42, .2, .6, "pill", (.4, .7), .5)]),
    S("grassbank", DC("grassbank", BANK, 860), "So my nose finds the fruit, and the fruit helps plant the jungle. I'm a little gardener!", who="dot", part=3, tag="Dot: I'm a gardener",
      pcam=DV("grassbank", BANK), cam2=DC("grassbank", BANK, 780), pcam2=DV("grassbank", BANK, 1080), hide=["mango", "milo", "tmama"],
      fx=[("face", 0.02, "dot", "happy"), WIG("w:nose", "dot", 3), ("hop", "w:jungle.", "dot"), ("hop", "w:gardener!", "dot")],
      words=[("w:gardener!", "GARDENER!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("river_eve", WIDE, "Then the sun goes down, and it's time to go home. Mango swings along the branches, and Milo flies beside her.", part=3, trans="iris", tag="sunset: home across the river",
      actors=[MA(560, BRY + 5), MI(1500, 360), DOT(2300, WL["river_eve"] + 200), MAMA(2400, WL["river_eve"] + 170)], props=[WF("river_eve")], pcam=(900, 640, 1800), cam2=(940, 580, 1720), pcam2=(900, 640, 1820),
      fx=[("walk", 0.2, "mango", 200, 3.0), ("fly", 0.2, "milo", 1040, 360, 3.6), MFLAP(0.2, 15), ("face", 0.02, "mango", "happy"), ("hop", "w:swings", "mango"), MFLAP("w:flies", 7)],
      words=[("w:home.", "HOME TIME!", .72, .66, .8, "sun", (.5, .62), .8), ("w:swings", "SWING!", .3, .45, .7, "pill", (.4, .5), .7)]),
    S("river_eve", MC("river_eve", EVE, 820, 120, 60), "Dot? Dot, where are you now? I can't see you anywhere!", who="mango", part=3, tag="Mango: Dot, where are you? (callback)",
      pcam=MV("river_eve", EVE), cam2=MC("river_eve", EVE, 740, 120, 60), pcam2=MV("river_eve", EVE, 1020), hide=["milo", "dot", "tmama"],
      fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:where", "mango", 8), ("lookat", "w:anywhere!", "mango", -8)],
      words=[("w:now?", "DOT?", .72, .3, .8, "sun", (.5, .32), .8)]),
    S("river_eve", (1400, 760, 1000), "There's a little nose, poking up out of the river! It's Dot, swimming home with her snorkel.", part=3, tag="a little nose in the river",
      actors=[DOT(1300, WL["river_eve"] + 200)], props=[WF("river_eve"), RG(1420, 890)], pcam=(1400, 780, 1150), cam2=(1420, 760, 860), pcam2=(1400, 780, 1080),
      fx=[NORING(), NECK(0.02, -50, .05), GLIDE(0.2, 200, 6.0), RINGS("w:nose,")],
      words=[("w:nose,", "A NOSE!", .3, .3, .8, "sun", (.45, .32), .8)]),
    S("river_eve", DC("river_eve", [DOT(1500, WL["river_eve"] + 120)], 820, -40, 0), "Peekaboo again, Mango! What a day for my nose. Goodnight, jungle!", who="dot", part=3, tag="Dot: peekaboo again",
      actors=[DOT(1500, WL["river_eve"] + 120)], props=[WF("river_eve")], pcam=DV("river_eve", [DOT(1500, WL["river_eve"] + 120)]), cam2=DC("river_eve", [DOT(1500, WL["river_eve"] + 120)], 740, -40, 0),
      pcam2=DV("river_eve", [DOT(1500, WL["river_eve"] + 120)], 1080),
      fx=[("face", 0.02, "dot", "happy"), WIG(0.1, "dot", 3), ("hop", "w:Peekaboo", "dot"), WIG("w:day", "dot", 5), ("face", "w:Goodnight,", "dot", "sleepy")],
      words=[("w:Peekaboo", "PEEKABOO!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("river_eve", (1500, 820, 1300), "Mama swims up beside her. Come along, my little gardener. Home, and off to bed.", who="tmama", part=3, tag="Mama: home to bed",
      actors=[DOT(1650, WL["river_eve"] + 120), MAMA(1000, WL["river_eve"] + 140)], props=[WF("river_eve")], pcam=(1550, 780, 1400), cam2=(1500, 820, 1120), pcam2=(1550, 780, 1320),
      fx=[GLIDE(0.1, 260, 2.0, "tmama", "Mama swims up"), ("face", 0.02, "tmama", "happy"), ("face", 0.02, "dot", "sleepy"), WIG("w:gardener.", "tmama", 3), GLIDE("w:Home,", 100, 3.0), GLIDE("w:Home,", 120, 3.0, "tmama", "")],
      words=[("w:bed.", "BEDTIME!", .3, .3, .8, "sun", (.45, .32), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK_Q by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Dot's day by the river?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:river?", "milo", 2)])]
QB = {"snout": ("paper_blue", lambda: SNOUT_B(690, .58), [("to", 0.3, "#{p}sbt-trunk", {"rotation": -14, "svgOrigin": "296 -258", "duration": .25, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the snout wiggles"),
                                                         ("to", 0.05, "#{p}sb-nose,#{p}sb-lip", {"opacity": 1, "duration": .2}, "")]),
      "coat": ("paper", lambda: COAT_B(690, .58), [("to", 0.3, "#{p}cbd-trunk", {"rotation": -14, "svgOrigin": "296 -258", "duration": .25, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "Dot's snout wiggles")]),
      "swim": ("paper", lambda: SWIM_B(690, .58), [("fromto", 0.3, "#{p}wb-b0,#{p}wb-b1,#{p}wb-b2", {"y": 40, "opacity": 0}, {"y": -30, "opacity": 1, "duration": 1.2, "stagger": .4, "repeat": 3}, "bubbles")]),
      "seed": ("paper_pink", lambda: SEED_B(690, .58), [("fromto", 0.3, "#{p}db-sprout", {"scale": .6, "transformOrigin": "50% 100%"}, {"scale": 1, "duration": 1.0, "yoyo": True, "repeat": 3}, "the sprout grows")])}
_bank = {b["q"]: b for b in BANK_Q}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK_Q), 1):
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
    S("grassbank", (900, 560, 1700), "Thank you, Dot and Mama, for a wonderful day by the river! Sleep well, little gardener!", tag="goodbye Dot and Mama",
      actors=[MAMA(420), DOT(860), MA(1300), MI(1100, 460)], pcam=(900, 620, 1800), cam2=(900, 560, 1560),
      fx=[("face", 0.02, "dot", "happy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), WIG("w:Dot", "dot", 5), ("hop", "w:gardener!", "milo")],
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
    {"id": "zc_ep56_short1", "title": "Why Is a Baby Tapir Striped?", "band": ("WHY THE", "STRIPES?"), "thumb_text": "SO SPOTTY!", "part": 1,
     "extra_first": [S("hollow", (1240, 700, 1000), "Why does a baby tapir have stripes and spots, like a little watermelon?", part=1, q=True, tag="hook: why stripes?",
                       actors=[DOT(1180)], props=[], pcam=(1240, 720, 1150), cam2=(1240, 700, 880), pcam2=(1240, 720, 1080),
                       fx=[("face", 0.02, "dot", "happy"), WIG(0.02, "dot", 9), ("walk", 0.3, "dot", 80, 1.2)],
                       words=[("w:watermelon?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep56_short2", "title": "How Does a Tapir Breathe Under Water?", "band": ("BREATHE UNDER", "WATER?"), "thumb_text": "SNORKEL!", "part": 2,
     "extra_first": [S("riverbend", (1300, 760, 1000), "How can a little tapir swim under the water, and still breathe?", part=2, q=True, tag="hook: breathe under water?",
                       actors=[DOT(1200, WL["riverbend"] + 200)], props=[WF("riverbend"), RG(1320, 960)], pcam=(1300, 780, 1150), cam2=(1320, 760, 880), pcam2=(1300, 780, 1080),
                       fx=[NORING(), NECK(0.02, -50, .05), GLIDE(0.2, 160, 5.0), RINGS(0.4)],
                       words=[("w:breathe?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep56_short3", "title": "How Do Tapirs Plant New Trees?", "band": ("PLANT NEW", "TREES?"), "thumb_text": "SEEDS!", "part": 3,
     "extra_first": [S("grassbank", (900, 640, 1100), "How can a little tapir help to plant a whole jungle?", part=3, q=True, tag="hook: plant a jungle?",
                       actors=[DOT(700)], props=[PILE(1030)], pcam=(820, 700, 1250), cam2=(900, 640, 960), pcam2=(820, 700, 1180),
                       fx=[("face", 0.02, "dot", "happy"), WIG(0.02, "dot", 7), MUNCH(1.0, 4)],
                       words=[("w:jungle?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep56": {"place": "hollow", "cam": (1260, 560, 820), "actors": [("tapir", 1100, 930, .5, False, "")],
                "props": [(A.lowbranch, 1380, 500, .8)],
                "words": [("WIGGLE!", 560, 200, 180, "sun", -5)]},
    "zc_ep56_short1": {"place": "hollow", "cam": (1200, 700, 760), "actors": [("tapir", 1120, 930, .5, False, "")], "props": [],
                       "words": [("SO SPOTTY!", 540, 1640, 140, "sun")]},
    "zc_ep56_short2": {"place": "paper", "cam": (960, 560, 1400), "actors": [], "props": [(A.swimboard, 960, 560, 1.0)],
                       "words": [("SNORKEL!", 540, 1640, 150, "sun")]},
    "zc_ep56_short3": {"place": "grassbank", "cam": (900, 700, 900), "actors": [("tapir", 760, 930, .5, False, "")], "props": [(A.fruitpile, 1060, 940, .9)],
                       "words": [("SEEDS!", 540, 1640, 170, "sun")]},
}
