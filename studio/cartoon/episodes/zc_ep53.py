"""zc_ep53: "How Does a Fennec Fox Stay Cool?" - a cartoon fact lesson (2D, Desert week: Finn the fennec fox and Sandy the baby camel), told
by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it,
ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and
its three Shorts", and the 3D music-and-sync process ("beat").

The story: one hot desert day with Finn, from the hot noon to the cool night. Cold open on the promise: Finn on the hot sand, heat going up out
of his two tall ears. Milo says his name, the main intro. Part 1 (noon): Sandy wants to play chase with Finn (the goal); the sand is very hot,
but Finn trots over it: fur on the bottoms of his feet; Milo asks about the tall ears: they let body heat out; even so, noon is too hot for
running, SO Finn takes them to his cool place. Part 2 (the afternoon; a different kind of problem): Finn's den in the sand, which he digs with
his front paws; a fennec fox rests in a cool den under the sand in the hottest part of the day; the door is too little for Sandy (she laughs);
so Finn sleeps in his den and Sandy and Milo rest in the palm shade at the oasis with Mama; at sunset two tall ears come up over the den hill.
Part 3 (dusk and night): fennec foxes come out at dusk, when the desert gets cooler; the chase under the moon; the night gets chilly for
Sandy, but not for Finn: his thick sandy coat (it sends the sunshine back in the day and keeps him warm at night); Mama walks Sandy home; Finn's
tall ears under the moon, just like at noon (callback). Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Nobody is hurt, lost, scared or alone: the chase is a game, Sandy only laughs at the little door, Mama is at the oasis and walks her home.

FACTS, read at the source on Dec 18 2026, about 2:05-2:10 PM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all seven loaded live):
 [SNZ]  Smithsonian's National Zoo, Fennec fox (nationalzoo.si.edu/animals/fennec-fox): "which they use to dispel heat and track down prey underneath
        the sand"; "Nocturnal animals, fennec foxes will hide out in burrows during daylight to avoid the hottest portion of the day."; "They create
        the burrows themselves, often digging out a series of tunnels"; "Heavily furred paws provide traction when running in the sand";
        "offering protection from the extreme heat of the terrain."; "Their coats are long, soft, and thick"
 [SDZ]  San Diego Zoo Wildlife Alliance, Fennec fox (animals.sandiegozoo.org/animals/fennec-fox): "Those ears not only help them listen for prey
        underground, but also serve to dissipate excess heat of the desert."; "They burrow into sand dunes during the day, to avoid the extreme
        heat."; "These cool dens can be up to 3 feet deep."; "They even have fur on their feet that protects their footpads from the scorching
        ground."; "They emerge from their dens at dusk to begin the search for food."; "They have a thick, sandy-colored coat that keeps them
        warm at night and reflects the sunlight during the day."; "While it is the smallest fox in the world, ..."
 [NG]   National Geographic, Fennec fox: "Their distinctive, batlike ears radiate body heat and help keep the foxes cool."; "Even the fox's feet are
        hairy, which helps them perform like snowshoes and protects them from extremely hot sand."; "They also have long, thick hair that
        insulates them during cold nights and protects them from hot sun during the day."; "The fennec fox is the smallest of all the world's foxes"
 [SW]   SeaWorld (United Parks & Resorts), Fennec fox: "Their large ears, which are usually 4 to 6 inches long, help to dissipate excess body heat
        on hot days."; "Fennec foxes also have thick fur on the soles of their feet, which insulate against the hot sand of the desert.";
        "Their thick fur helps to insulate them from the cold desert nights."; "Their sandy coloration helps to reflect heat"
 [CZ]   Cincinnati Zoo & Botanical Garden, Fennec fox: "The soles of the fennec fox's feet are covered with fur, an adaptation for walking across
        hot sand."; "the huge ears also act as radiators"
 [SDZL] San Diego Zoo Wildlife Alliance Library fact sheet, Physical characteristics (a stored copy of Dec 16 2026): "Fur on bottom of feet covers
        pads"; "Enables walking on hot, loose sand"; "Coloration provides camouflage with sand and reflects sun's rays"
 [PBS]  PBS Nature, Fennec fox fact sheet: "Their ears help to dissipate excess body heat on hot days."; "They are nocturnal to avoid the desert heat."
 Said as: a fennec fox has fur on the bottoms of its feet, which keeps its paws safe from the hot sand [SDZ, NG, SW, CZ, SNZ, SDZL]; a fennec fox is
 the smallest fox in the world [SDZ, NG], but its ears are very big; the big ears let body heat out and help the fox stay cool [NG, SDZ, SW, PBS, SNZ];
 a fennec fox digs its den itself [SNZ], with its front paws (the feet as shovels: NG "effective shovels for frequent digging", read Dec 5 for za_ep33
 and not re-read today: said only as what Finn does in the story, "I dig with my front paws"); in the hottest part of the day a fennec fox rests
 in its den under the sand [SNZ, SDZ], and the den stays cool [SDZ "These cool dens"]; fennec foxes come out at dusk, when the desert gets cooler
 [SDZ, SNZ, PBS]; a fennec fox has a thick, sandy-colored coat that sends the sunshine back in the day and keeps it warm at night [SDZ, NG, SW, SDZL].
 Read but NOT said: hearing prey under the sand (told in zc_ep12), what a fennec eats, water from food, ear sizes and den depth in numbers.
 Not facts, said as what happens in THIS story: the chase game, the oasis afternoon, Mama walking Sandy home. The fennec fox was met before in
 za_ep33 (Dec 5: ears, den, night) and zc_ep12 (ears); this lesson tells how it stays cool through one whole day, with its feet and its coat.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # kit.PT["camel"] for Mama
import art_za_ep23                # sandflat
import art_za_ep27                # hotdunes, dusk
import art_zc_ep12 as A12         # the fennec rig, heat waves
import art_za_ep33 as A33         # den hill, sand puffs, the ears / den / night boards
import art_zc_ep53 as A           # the furry-feet board and the coat board
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-52's helper)."""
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


EP = {"id": "zc_ep53", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88},
               "finn": {"voice": "af_sky", "speed": .9, "pitch": 6, "formant": 1.25, "gain": .95}},
      "title": "How Does a Fennec Fox Stay Cool?", "thumb_text": "BIG EARS!", "series": "Animal Facts with Milo",
      "description": ("How does a fennec fox stay cool in the hot, hot desert? Spend one whole day with Finn the fennec fox, from the hot noon to the "
                      "cool night, with Milo the bluebird and Sandy the baby camel, who wants to play chase: a gentle desert animal story for ages "
                      "2-6, with a little quiz at the end.\n"
                      "Kids see that a fennec fox has fur on the bottoms of its feet, which keeps its paws safe from the hot sand; that the fennec "
                      "fox is the smallest fox in the world, but its big ears let body heat out and help it stay cool; that in the hottest part of "
                      "the day a fennec fox rests in a cool den under the sand, which it digs itself; that fennec foxes come out at dusk, when the "
                      "desert gets cooler; and that a fennec fox's thick, sandy-colored coat sends the sunshine back in the day and keeps it warm "
                      "at night.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (Fennec fox); San Diego Zoo Wildlife Alliance (Fennec fox, and its "
                      "Library fact sheet); National Geographic (Fennec fox); SeaWorld (Fennec fox facts); Cincinnati Zoo & Botanical Garden "
                      "(Fennec fox); PBS Nature (Fennec fox fact sheet)."),
      "tags": ["how does a fennec fox stay cool", "fennec fox for kids", "fennec fox facts for kids", "fennec fox", "desert fox", "big ears",
               "desert animals for kids", "how animals stay cool", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Finn the fennec fox", "Sandy the baby camel", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
GND = 935
SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
FX = lambda x, y=GND, s=.5, f=False: ("finn", "fennec", x, y, s, f)
UP = 172                                  # how far Finn rises behind a hill so his ears, then his face, show over it (za_ep33)
HD = 820                                  # the den hill on the sand flat (its round door on the right flank, x about 1016-1204)
H4 = 1380                                 # the den hill at dusk (za_ep33's place for it)
D_ALL = [SA(560), FX(1200), MI(880, 420)]                                   # hotdunes: noon
F_ALL = [SA(1640, GND, .54, True), FX(1380), MI(1500, 420)]                 # sandflat: the den
O_ALL = [SA(560, 915, .52), MA(1330, 880, .9, True), MI(820, 330)]          # oasis
K_ALL = [SA(500), FX(H4 - 76, GND), MI(860, 420)]                           # dusk: Finn behind the den hill
KO = [SA(500), FX(H4 + 490), MI(860, 420)]                                  # dusk: Finn out of his den
N_ALL = [SA(380), FX(1060, GND, .55), MI(740, 420), MA(1700)]               # night
STAGES = {
    "hotdunes": D_ALL, "sandflat": F_ALL, "oasis": O_ALL, "dusk": K_ALL, "night": N_ALL,
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
HEAT = lambda x, y, n: prop(n, lambda q: A12.heat_waves(q), x, y, .42)
DEN = lambda hx=HD, tone="day": prop("den", lambda q: A33.denhill(q, tone), hx, GND + 26, 1.0)
PUFF = lambda x, y, s=.7: prop("puff", A33.sandpuff, x, y, s)
EARS_B = lambda y=640, s=.8: prop("eb", A33.earsboard, 960, y, s)
DEN_B = lambda y=570, s=.74: prop("db", A33.denboard, 960, y, s)
NIGHT_B = lambda y=560, s=.76: prop("nb", A33.nightboard, 960, y, s)
FEET_B = lambda y=560, s=.76: prop("fb", A.feetboard, 960, y, s)
COAT_B = lambda y=560, s=.76: prop("cb", A.coatboard, 960, y, s)

EAR_O = {"ear": "128 -256", "ear2": "176 -262"}
def WIGGLE(at, n=2): return [("to", at, f"#{{p}}finn-{w}", {"rotation": 10, "svgOrigin": EAR_O[w], "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ears twitch" if w == "ear" else "") for w in EAR_O]
NOFLICK = ("face", 0.05, "finn", "happy")        # a "face" fx turns the engine's idle ear flick off
RISE = lambda at, d=1.6: ("to", at, "#{p}finn_w", {"y": f"-={UP + 24}", "duration": d, "ease": "sine.out"}, "the ears, then the face, come up over the hill")
LOOK = lambda at, a: ("lookat", at, "sandy", a)
WAVES = lambda at, n=9, *ids: [("to", at, f"#{{p}}{i}", {"y": "-=26", "opacity": .55, "duration": .7, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the heat rises" if k == 0 else "") for k, i in enumerate(ids)]
SHIVER = lambda at, n=9: ("to", at, "#{p}sandy", {"x": "+=5", "duration": .08, "yoyo": True, "repeat": n}, "Sandy shivers")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def DIG(at, n=4):
    return [("fromto", 0.02, "#{p}puff", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
            ("to", at, "#{p}puff", {"opacity": 1, "duration": .1}, ""),
            ("fromto", at, "#{p}puff-a,#{p}puff-b,#{p}puff-c", {"x": 40, "y": 60, "scale": .5}, {"x": -30, "y": -30, "scale": 1.1, "duration": .35, "stagger": .1, "repeat": 2 * n - 1, "yoyo": True, "transformOrigin": "50% 50%"}, "sand flies as Finn digs"),
            ("to", at, "#{p}finn-fl", {"rotation": 38, "svgOrigin": "86 -120", "duration": .18, "yoyo": True, "repeat": 4 * n - 1}, "Finn's paws dig")]
BOB = lambda at, who, n=5: ("to", at, f"#{{p}}{who}", {"y": "-=10", "duration": .35, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1920)
FC = lambda place, st=None, w=620, dx=-30, dy=-40: C(place, "finn", "head", w, dx, dy, stage=st)          # Finn's face and ears
FV = lambda place, st=None, h=900, dx=-10, dy=-20: V(place, "finn", "head", h, dx, dy, stage=st)
SC = lambda place, st=None, w=820, dx=-40, dy=30: C(place, "sandy", "head", w, dx, dy, stage=st)         # Sandy's face, room for words on the left
SV = lambda place, st=None, h=1150, dx=-40, dy=80: V(place, "sandy", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=760: C(place, "milo", "body", w, -60, 30, stage=st)                       # Milo
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What lets the heat out of a fennec fox? Its big ears, or its little nose?", "right": "BIG EARS", "wrong": ["LITTLE NOSE"],
     "rev": ("ears", "Its big ears! The heat goes out, and the fox stays cool.", "BIG EARS!")},
    {"q": "What is on the bottoms of a fennec fox's feet? Fur, or shoes?", "right": "FUR", "wrong": ["SHOES"],
     "rev": ("feet", "Fur! Soft fur keeps its paws safe from the hot sand.", "FUR!")},
    {"q": "Where did Finn rest in the hot afternoon? In his den, or up in a tree?", "right": "DEN", "wrong": ["TREE"],
     "rev": ("den", "In his den! Down under the sand, where it stays cool.", "THE DEN!")},
    {"q": "When did Finn come out to play? At noon, or at dusk?", "right": "DUSK", "wrong": ["NOON"],
     "rev": ("night", "At dusk! When the sun goes low, and the desert gets cooler.", "DUSK!")},
    {"q": "What keeps Finn warm on a chilly night? His thick fur, or a blanket?", "right": "THICK FUR", "wrong": ["A BLANKET"],
     "rev": ("coat", "His thick fur! It keeps a fennec fox warm all night.", "THICK FUR!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: heat going up out of two tall ears
    S("hotdunes", FC("hotdunes", D_ALL, 640, -20, -70), "How does a fennec fox stay cool, out in the hot, hot desert? This little fox has a secret, way up on top of his head!",
      q=True, tag="hook: how does he stay cool?", hide=["sandy", "milo"], cam2=FC("hotdunes", D_ALL, 560, -20, -70),
      pcam=FV("hotdunes", D_ALL, 900, -10, -60), pcam2=FV("hotdunes", D_ALL, 820, -10, -60),
      props=[HEAT(1205, 712, "h1"), HEAT(1298, 708, "h2")],
      fx=[NOFLICK] + WAVES(0.1, 13, "h1", "h2") + WIGGLE("w:desert?", 2) + [BOB("w:secret,", "finn", 3)] + WIGGLE("w:head!", 3),
      words=[("w:hot,", "SO HOT!", .3, .7, .8, "pill", (.5, .66), .8), ("w:secret,", "A SECRET!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", BC("hotdunes", D_ALL, 820), "I'm Milo the bluebird! Today, Sandy and I spend one whole day with Finn the fennec fox, from the hot noon to the cool night.", tag="hook: Milo",
      pcam=BV("hotdunes", D_ALL), cam2=BC("hotdunes", D_ALL, 680), pcam2=BV("hotdunes", D_ALL, 820),
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Sandy", "milo"), MFLAP("w:whole", 5), ("hop", "w:night.", "milo")],
      words=[("w:Milo", "MILO!", .85, .26, .6, "sun", (.5, .32), .7), ("w:Finn", "FINN!", .3, .62, .7, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: noon: Sandy wants to play; the hot sand and the furry feet; the big ears
    S("hotdunes", WIDE, "It's noon in the desert. The sun is high, and the sand is hot, hot, hot. Sandy trots over the dunes, to find her friend.", part=1, trans="iris", tag="noon: Sandy trots over",
      actors=[SA(80), FX(1200), MI(300, 300)], pcam=(1000, 600, 1900), cam2=(1000, 560, 1700), pcam2=(1040, 600, 1800),
      props=[HEAT(1205, 712, "h1"), HEAT(1298, 708, "h2")],
      fx=[NOFLICK, ("walk", 0.3, "sandy", 480, 6.5), ("fly", 0.3, "milo", 880, 420, 6.0), MFLAP(0.3, 13)] + WAVES(0.1, 13, "h1", "h2") + WIGGLE("w:friend.", 2),
      words=[("w:noon.", "NOON!", .3, .3, .9, "sun", (.5, .32), .8), ("w:hot,:2", "HOT, HOT, HOT!", .7, .3, .7, "pill", (.5, .62), .7)]),
    S("hotdunes", SC("hotdunes", D_ALL), "Finn! There you are! Do you want to play chase with me, right now?", who="sandy", part=1, tag="Sandy: let's play chase",
      pcam=SV("hotdunes", D_ALL), cam2=SC("hotdunes", D_ALL, 740), pcam2=SV("hotdunes", D_ALL, 1060), hide=["milo", "finn"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Finn!", "sandy"), LOOK("w:play", 6), ("hop", "w:chase", "sandy"), LOOK("w:now?", 0)],
      words=[("w:chase", "PLAY CHASE?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", FC("hotdunes", D_ALL), "Chase? I love chase! But at noon, the sand is so very hot. Lucky for me, I have special feet.", who="finn", part=1, tag="Finn: special feet",
      pcam=FV("hotdunes", D_ALL), cam2=FC("hotdunes", D_ALL, 560), pcam2=FV("hotdunes", D_ALL, 840), hide=["sandy", "milo"],
      fx=[NOFLICK, ("hop", "w:love", "finn"), ("face", "w:noon,", "finn", "wow"), ("face", "w:Lucky", "finn", "happy"), ("nod", "w:feet.", "finn")] + WIGGLE("w:hot.", 2),
      words=[("w:feet.", "SPECIAL FEET!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", (1000, 760, 1300), "Pat, pat, pat! Finn trots right over the hot sand, and his paws don't mind one bit.", part=1, tag="Finn trots over the hot sand",
      actors=[SA(300), FX(700), MI(560, 380)], hide=["milo"], pcam=(1060, 760, 1300), cam2=(1100, 760, 1200), pcam2=(1180, 760, 1250),
      fx=[NOFLICK, ("walk", 0.2, "finn", 620, 5.6), ("walk", "w:trots", "sandy", 160, 3.0)] + WIGGLE("w:paws", 2),
      words=[("w:Pat,", "PAT, PAT, PAT!", .5, .26, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", SC("hotdunes", [SA(460), FX(1320)], 820), "Wow, Finn! How can you walk on that hot sand? Don't your paws feel hot?", who="sandy", part=1, tag="Sandy: don't your paws feel hot?",
      actors=[SA(460), FX(1320)], pcam=SV("hotdunes", [SA(460)], 1100), cam2=SC("hotdunes", [SA(460)], 740), pcam2=SV("hotdunes", [SA(460)], 1020), hide=["milo", "finn"],
      fx=[("face", 0.02, "sandy", "wow"), LOOK("w:walk", 10), LOOK("w:sand?", 0), ("face", "w:paws", "sandy", "happy"), ("hop", "w:hot?", "sandy")],
      words=[("w:hot?", "HOT PAWS?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", FC("hotdunes", [FX(1320)], 640, -40, 40), "Not one bit! Look underneath. My feet are all furry, even on the bottoms!", who="finn", part=1, tag="Finn: my feet are furry",
      actors=[FX(1320)], pcam=FV("hotdunes", [FX(1320)], 960, -20, 60), cam2=FC("hotdunes", [FX(1320)], 560, -40, 60), pcam2=FV("hotdunes", [FX(1320)], 900, -20, 70),
      fx=[NOFLICK, ("hop", "w:bit!", "finn"), ("to", "w:underneath.", "#{p}finn-fl", {"rotation": -40, "svgOrigin": "86 -120", "duration": .5, "ease": "power2.out"}, "Finn lifts a front paw"),
          ("to", "w:bottoms!", "#{p}finn-fl", {"rotation": 0, "svgOrigin": "86 -120", "duration": .5, "ease": "power2.inOut"}, "and puts it down")] + WIGGLE("w:furry,", 2),
      words=[("w:furry,", "FURRY FEET!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="A fennec fox has fur on the bottoms of its feet. The soft fur keeps its paws safe from the hot sand, like cozy little slippers.", part=1, tag="fact: furry feet",
      props=[FEET_B()], fx=[("to", "w:fur", "#{p}fb-paw", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the furry paw pulses"),
                            ("to", "w:hot", "#{p}fb-heat", {"y": -24, "duration": .6, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the heat rises off the sand"),
                            ("to", "w:slippers.", "#{p}fb-fox", {"x": "+=160", "duration": 2.4, "ease": "sine.inOut"}, "the little fox trots")],
      words=[("w:fur", "FURRY FEET!", .5, .2, .7, "sun", (.5, .3), .7), ("w:safe", "SAFE PAWS", .3, .62, .6, "pill", (.5, .7), .6)]),
    S("hotdunes", BC("hotdunes", [MI(1500, 460)], 760), "Furry feet! And Finn, your ears stand up so tall, like two big leaves. What are they for?", part=1, tag="Milo: what are the ears for?",
      actors=[FX(1320), MI(1500, 460)], pcam=BV("hotdunes", [MI(1500, 460)]), cam2=BC("hotdunes", [MI(1500, 460)], 680), pcam2=BV("hotdunes", [MI(1500, 460)], 820), hide=["sandy"],
      fx=[NOFLICK, ("face", 0.02, "milo", "wow"), MFLAP("w:Furry", 5), ("hop", "w:tall.", "milo"), ("face", "w:for?", "milo", "happy")],
      words=[("w:tall.", "SO TALL!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", FC("hotdunes", [FX(1320)], 620), "My big ears help me stay cool, all day long. The heat goes out of them, up, up, and away!", who="finn", part=1, tag="Finn: my ears keep me cool",
      actors=[FX(1320)], pcam=FV("hotdunes", [FX(1320)]), cam2=FC("hotdunes", [FX(1320)], 540, -20, -70), pcam2=FV("hotdunes", [FX(1320)], 820),
      props=[HEAT(1325, 712, "h1"), HEAT(1418, 708, "h2")],
      fx=[NOFLICK, ("nod", "w:cool.", "finn")] + WAVES("w:heat", 9, "h1", "h2") + WIGGLE("w:up,", 3),
      words=[("w:cool.", "STAY COOL!", .3, .3, .8, "sun", (.5, .32), .8), ("w:away!", "UP AND AWAY!", .3, .62, .6, "pill", (.5, .62), .6)]),
    S("paper_blue", cam=(960, 420, 1560), cam2=(960, 420, 1640), pcam=(960, 420, 1900), pcam2=(960, 420, 1980),
      say="A fennec fox is the smallest fox in the world, but its ears are very big. The big ears let body heat out, and help the fox stay cool.", part=1, tag="fact: big ears let heat out",
      props=[EARS_B()],
      fx=[("fromto", 0.02, "#{p}eb-heat", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:smallest", "#{p}eb", {"scale": .94, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 1}, "the little fox"),
          ("to", "w:big.", "#{p}ebff-eL,#{p}ebff-eR", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 3}, "the ears pulse"),
          ("fromto", "w:heat", "#{p}eb-heat", {"opacity": 0, "y": 50}, {"opacity": 1, "y": 0, "duration": .8}, "heat goes up out of the ears"),
          ("to", "w:cool.", "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:smallest", "THE SMALLEST FOX", .3, .7, .55, "pill", (.5, .74), .55), ("w:heat", "HEAT OUT!", .8, .24, .6, "sun", (.5, .3), .6)]),
    S("hotdunes", SC("hotdunes", [SA(560)], 820), "Big ears, to let the heat out. What a clever trick, Finn! My ears are little.", who="sandy", part=1, tag="Sandy: a clever trick",
      actors=[SA(560)], pcam=SV("hotdunes", [SA(560)], 1100), cam2=SC("hotdunes", [SA(560)], 740), pcam2=SV("hotdunes", [SA(560)], 1020),
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:ears,", "sandy"), LOOK("w:heat", -8), ("hop", "w:trick,", "sandy"), LOOK("w:Finn!", 0)],
      words=[("w:trick,", "CLEVER!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("hotdunes", (1200, 640, 1500), "But even with my big ears, noon is too hot for running. So, no chase yet. Come and see my cool hiding place!", who="finn", part=1, tag="Finn: come see my cool place",
      actors=[SA(560), FX(1260), MI(880, 420)], pcam=(1100, 660, 1500), cam2=(1160, 640, 1400), pcam2=(1100, 660, 1450),
      fx=[NOFLICK, ("face", "w:noon", "finn", "wow"), ("face", "w:So,", "finn", "happy"), ("face", 0.02, "sandy", "happy"), LOOK("w:chase", 8),
          ("walk", "w:Come", "finn", 300, 2.6), ("walk", "w:place!", "sandy", 200, 2.4), ("fly", "w:see", "milo", 1100, 440, 2.4)] + WIGGLE("w:ears,", 2),
      words=[("w:hiding", "A COOL PLACE!", .3, .3, .7, "sun", (.5, .32), .7)]),
    # ---------------------------------------------------------------- PART 2: the afternoon: the den, too little a door, the oasis, the ears come up at sunset
    S("sandflat", WIDE, "Over the next dune, there's a little sand hill, with a round door. It's Finn's den, and he dug it all by himself!", part=2, trans="iris", tag="Finn's den",
      actors=[SA(1900, GND, .54, True), FX(1700), MI(1900, 360)], pcam=(1300, 620, 1800), cam2=(1100, 560, 1700), pcam2=(1260, 620, 1700), props=[DEN()],
      fx=[NOFLICK, ("walk", 0.2, "finn", -320, 3.6), ("walk", 0.5, "sandy", -260, 4.0), ("fly", 0.4, "milo", 1500, 420, 3.6), ("hop", "w:den,", "finn")] + WIGGLE("w:himself!", 2),
      words=[("w:round", "A ROUND DOOR!", .3, .3, .7, "sun", (.5, .32), .7), ("w:den,", "FINN'S DEN", .3, .55, .6, "pill", (.5, .62), .6)]),
    S("sandflat", FC("sandflat", F_ALL, 700, -60, -10), "I dig with my front paws. Dig, dig, dig! My tunnel goes down, deep under the sand.", who="finn", part=2, tag="Finn digs",
      pcam=FV("sandflat", F_ALL, 960, -20, 0), cam2=FC("sandflat", F_ALL, 620, -60, -10), pcam2=FV("sandflat", F_ALL, 900, -20, 0), hide=["sandy", "milo"],
      props=[DEN(), PUFF(1430, GND - 4, .7)], fx=[NOFLICK, ("nod", "w:paws.", "finn")] + DIG("w:Dig,", 5) + WIGGLE("w:deep", 2),
      words=[("w:Dig,", "DIG, DIG, DIG!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("sandflat", (1110, 840, 900), "Milo peeks in at the round door. Inside, it's dark, and quiet, and cool. What a nice place for a nap!", part=2, tag="Milo peeks into the den",
      actors=[MI(1360, 760, .5)], pcam=(1110, 840, 1000), cam2=(1110, 860, 760), pcam2=(1110, 860, 900), props=[DEN()],
      fx=[("fly", 0.2, "milo", 1260, 860, 2.0), MFLAP(0.2, 7), ("face", "w:dark,", "milo", "wow"), ("face", "w:nice", "milo", "happy"), ("hop", "w:nap!", "milo")],
      words=[("w:cool.", "SO COOL!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_blue", **BOARD, say="In the hottest part of the day, a fennec fox rests in its den, under the sand. Down there, the den stays cool.", part=2, tag="fact: a cool den",
      props=[DEN_B()],
      fx=[("fromto", 0.02, "#{p}db-cool", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:hottest", "#{p}db-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the hot sun pulses"),
          ("to", "w:rests", "#{p}db-fox", {"y": "+=8", "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the little fox breathes"),
          ("to", "w:cool.", "#{p}db-cool", {"opacity": 1, "duration": .5}, "cool signs in the den")],
      words=[("w:hottest", "THE HOT DAY", .3, .24, .6, "pill", (.5, .3), .6), ("w:cool.", "COOL!", .8, .24, .8, "sun", (.5, .7), .8)]),
    S("sandflat", SC("sandflat", F_ALL, 860, 40), "Can I come in, too? Oh! That door is little, and I'm a big camel. My head won't fit!", who="sandy", part=2, tag="Sandy: the door is too little",
      pcam=SV("sandflat", F_ALL, 1150, 40), cam2=SC("sandflat", F_ALL, 780, 40), pcam2=SV("sandflat", F_ALL, 1060, 40), hide=["milo", "finn"], props=[DEN()],
      fx=[("face", 0.02, "sandy", "happy"), LOOK("w:in,", 12), ("face", "w:Oh!", "sandy", "wow"), LOOK("w:camel.", 0), ("face", "w:fit!", "sandy", "happy"), ("hop", "w:fit!", "sandy")],
      words=[("w:fit!", "TOO BIG!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("sandflat", (1300, 640, 1300), "Ha, ha! Then you rest in the shade, and I'll rest in my den. When the sun goes down, we play!", who="finn", part=2, tag="Finn: rest now, play later",
      actors=F_ALL, pcam=(1380, 660, 1300), cam2=(1320, 640, 1200), pcam2=(1380, 660, 1250), hide=["milo"], props=[DEN()],
      fx=[NOFLICK, ("hop", "w:Ha,", "finn"), ("face", 0.02, "sandy", "happy"), ("hop", "w:shade,", "sandy"), ("nod", "w:den.", "finn"), ("hop", "w:play!", "finn")] + WIGGLE("w:down,", 2),
      words=[("w:play!", "PLAY LATER!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("sandflat", (1100, 640, 1400), "Finn trots round to his little door, and in he goes, ears last. Sleep well, Finn!", part=2, tag="Finn goes into his den",
      actors=[FX(1380, GND, .5, True), MI(1500, 420)], pcam=(1100, 660, 1400), cam2=(1100, 640, 1300), pcam2=(1100, 660, 1350), props=[DEN()],
      fx=[NOFLICK, ("walk", 0.2, "finn", -360, 4.4), ("fly", "w:Sleep", "milo", 1440, 400, 1.6), MFLAP("w:Sleep", 5)] + WIGGLE("w:ears", 2),
      words=[("w:Sleep", "SLEEP WELL!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("oasis", WIDE, "So Sandy and Milo go to the oasis, where Mama is resting, in the shade of the palm trees. Ahh, shade!", part=2, trans="iris", tag="the oasis: shade with Mama",
      actors=[SA(160, 915, .52), MA(1330, 880, .9, True), MI(-80, 330)], pcam=(820, 560, 1900), cam2=(900, 540, 1760), pcam2=(840, 560, 1800),
      fx=[("walk", 0.2, "sandy", 400, 4.8), ("fly", 0.2, "milo", 820, 330, 4.8), MFLAP(0.2, 11), ("face", 0.02, "sandy", "happy"), ("nod", "w:Mama", "mama"), ("hop", "w:Ahh,", "sandy")],
      words=[("w:oasis,", "THE OASIS", .3, .3, .7, "pill", (.5, .32), .7), ("w:Ahh,", "SHADE!", .6, .62, .8, "sun", (.5, .62), .8)]),
    S("oasis", SC("oasis", O_ALL, 820), "Mama, Finn sleeps all afternoon, so I'll rest too. Milo, wake me up when the sun goes down!", who="sandy", part=2, tag="Sandy: wake me at sunset",
      pcam=SV("oasis", O_ALL, 1100), cam2=SC("oasis", O_ALL, 740), pcam2=SV("oasis", O_ALL, 1020), hide=["milo", "mama"],
      fx=[("face", 0.02, "sandy", "happy"), LOOK("w:Mama,", 8), LOOK("w:Milo,", -6), ("face", "w:down!", "sandy", "sleepy")],
      words=[("w:wake", "WAKE ME UP!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("oasis", (700, 640, 1300), "The afternoon is long, and hot, and sleepy. Sandy yawns, and closes her eyes.", part=2, tag="a sleepy afternoon",
      actors=[SA(560, 915, .52), MI(820, 330)], pcam=(700, 660, 1300), cam2=(680, 640, 1200), pcam2=(700, 660, 1250),
      fx=[("fly", 0.2, "milo", 330, 400, 3.2), MFLAP(0.2, 9), ("face", "w:sleepy.", "sandy", "sleepy"), LOOK("w:yawns,", 10), ("face", "w:closes", "sandy", "sleepy")],
      words=[("w:sleepy.", "SLEEPY...", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("oasis", BC("oasis", [MI(700, 420)], 760), "Sandy, wake up! The sun is going down. It's time!", part=2, tag="Milo: wake up, it's time!",
      actors=[SA(560, 915, .52), MI(700, 420)], pcam=BV("oasis", [MI(700, 420)]), cam2=BC("oasis", [MI(700, 420)], 680), pcam2=BV("oasis", [MI(700, 420)], 820), hide=["sandy", "mama"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:wake", 7), ("hop", "w:down,", "milo"), ("hop", "w:time!", "milo")],
      words=[("w:wake", "WAKE UP!", .7, .3, .8, "sun", (.5, .32), .8)]),
    S("dusk", (H4, 640, 1300), "At last, the sun goes low, and the air gets cooler. Over the den hill come two tall ears, then a little face. Finn is awake!", part=2, trans="iris", tag="sunset: the ears come up",
      actors=[FX(H4 - 76, GND)], pcam=(H4, 660, 1300), cam2=(H4, 640, 1120), pcam2=(H4, 660, 1200), props=[DEN(H4, "dusk")],
      fx=[NOFLICK, RISE("w:ears,", 2.4), ("hop", "w:awake!", "finn")] + WIGGLE("w:face.", 2) + WIGGLE("w:awake!", 2),
      words=[("w:low,", "SUNSET!", .3, .3, .8, "sun", (.5, .32), .8), ("w:awake!", "FINN IS UP!", .3, .55, .6, "pill", (.5, .62), .6)]),
    # ---------------------------------------------------------------- PART 3: dusk and night: out at dusk, the chase, the chilly night, the warm coat, home
    S("dusk", WIDE, "Out of the round door he trots, as Sandy and Milo come over the dune. Good evening, Finn!", part=3, tag="Finn comes out at dusk",
      actors=[SA(80), FX(H4 + 60, GND), MI(200, 380)], pcam=(1100, 620, 1900), cam2=(1040, 580, 1760), pcam2=(1100, 620, 1800), props=[DEN(H4, "dusk")],
      fx=[NOFLICK, ("walk", 0.2, "finn", 400, 3.4), ("walk", 0.4, "sandy", 420, 4.4), ("fly", 0.3, "milo", 860, 420, 4.2), MFLAP(0.3, 9), ("hop", "w:evening,", "sandy")] + WIGGLE("w:Finn!", 2),
      words=[("w:evening,", "GOOD EVENING!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("dusk", FC("dusk", KO, 680), "Good evening! The sun is low, and the sand is cool now. It's my time to be up. Let's play chase!", who="finn", part=3, tag="Finn: let's play now",
      actors=KO, pcam=FV("dusk", KO), cam2=FC("dusk", KO, 600), pcam2=FV("dusk", KO, 840), hide=["sandy", "milo"], props=[DEN(H4, "dusk")],
      fx=[NOFLICK, ("nod", "w:evening!", "finn"), ("hop", "w:time", "finn"), ("hop", "w:chase!", "finn")] + WIGGLE("w:cool", 2),
      words=[("w:cool", "COOL SAND", .3, .3, .7, "pill", (.5, .32), .7), ("w:chase!", "LET'S PLAY!", .3, .55, .7, "sun", (.5, .62), .7)]),
    S("paper_pink", **BOARD, say="Fennec foxes rest in the hot day, and come out at dusk, when the sun goes low and the desert gets cooler.", part=3, tag="fact: out at dusk",
      props=[NIGHT_B()],
      fx=[("to", "w:dusk,", "#{p}nb-moon", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the moon glows"),
          ("fromto", "w:come", "#{p}nb-fox", {"x": 280}, {"x": 0, "duration": 1.6, "ease": "sine.out"}, "the little fox walks out of its den"),
          ("to", "w:cooler.", "#{p}nb-fox", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:dusk,", "AT DUSK!", .5, .2, .8, "sun", (.5, .3), .8), ("w:cooler.", "COOLER", .3, .55, .6, "pill", (.5, .74), .6)]),
    S("night", WIDE, "Round and round the cool dunes they go! Finn zooms, Sandy runs after him, and Milo flies along, under the big round moon.", part=3, trans="iris", tag="the chase under the moon",
      actors=[SA(-200), FX(300, GND, .55), MI(100, 360)], pcam=(960, 640, 1900), cam2=(1000, 600, 1800), pcam2=(1000, 640, 1850),
      fx=[NOFLICK, ("walk", 0.2, "finn", 1100, 6.0), ("walk", 0.6, "sandy", 900, 6.4), ("fly", 0.3, "milo", 1300, 380, 6.2), MFLAP(0.3, 15), ("face", 0.02, "sandy", "happy"), ("hop", "w:moon.", "finn")] + WIGGLE("w:zooms,", 2),
      words=[("w:Round", "CHASE!", .3, .3, .9, "sun", (.5, .32), .8), ("w:moon.", "WHEEE!", .7, .62, .8, "pill", (.5, .62), .8)]),
    S("night", BC("night", [MI(1200, 380)], 760), "Look how fast Finn runs on the soft sand! His furry feet help him run, too.", part=3, tag="Milo: furry feet help him run",
      actors=[MI(1200, 380)], pcam=BV("night", [MI(1200, 380)]), cam2=BC("night", [MI(1200, 380)], 680), pcam2=BV("night", [MI(1200, 380)], 820),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:fast", 7), ("hop", "w:run,", "milo"), ("face", "w:too.", "milo", "happy")],
      words=[("w:fast", "SO FAST!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("night", SC("night", [SA(700), FX(1400, GND, .55)], 820), "Got you, Finn! You're it! But wait, the night is getting so chilly!", who="sandy", part=3, tag="Sandy: got you! brrr",
      actors=[SA(700), FX(1400, GND, .55)], pcam=SV("night", [SA(700)], 1100), cam2=SC("night", [SA(700)], 740), pcam2=SV("night", [SA(700)], 1020), hide=["milo", "finn"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Got", "sandy"), ("hop", "w:it!", "sandy"), ("face", "w:wait,", "sandy", "wow"), SHIVER("w:wait,", 11), SHIVER("w:chilly!", 9)],
      words=[("w:Got", "GOT YOU!", .3, .3, .8, "sun", (.5, .32), .8), ("w:chilly!", "CHILLY!", .3, .55, .8, "pill", (.5, .62), .8)]),
    S("night", FC("night", [FX(1060, GND, .55)], 700), "Not for me! My thick, sandy fur keeps me warm and cozy, even on a cold desert night.", who="finn", part=3, tag="Finn: my fur keeps me warm",
      actors=[FX(1060, GND, .55)], pcam=FV("night", [FX(1060, GND, .55)], 960), cam2=FC("night", [FX(1060, GND, .55)], 620), pcam2=FV("night", [FX(1060, GND, .55)], 900),
      fx=[NOFLICK, ("hop", "w:me!", "finn"), ("nod", "w:warm", "finn"), BOB("w:cozy,", "finn", 3)] + WIGGLE("w:night.", 2),
      words=[("w:warm", "WARM AND COZY", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", **BOARD, say="A fennec fox has a thick, sandy-colored coat. In the day, it sends the sunshine back. At night, it keeps the fox warm.", part=3, tag="fact: the warm coat",
      props=[COAT_B()],
      fx=[("fromto", 0.02, "#{p}cb-glow", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:thick,", "#{p}cb", {"scale": 1.03, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 1}, "the coat board"),
          ("to", "w:day,", "#{p}cb-sun", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the sun shines"),
          ("fromto", "w:sunshine", "#{p}cb-rays", {"opacity": .2}, {"opacity": 1, "duration": .8}, "the sunshine bounces back"),
          ("to", "w:night,", "#{p}cb-moon", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 1}, "the moon"),
          ("to", "w:warm.", "#{p}cb-glow", {"opacity": 1, "duration": .8}, "a warm glow round the fox")],
      words=[("w:day,", "DAY", .3, .24, .7, "sun", (.3, .3), .7), ("w:night,", "NIGHT", .75, .24, .7, "pill", (.7, .3), .7), ("w:back.", "SUN BACK!", .3, .62, .55, "pill", (.3, .72), .55),
             ("w:warm.", "WARM!", .75, .62, .7, "sun", (.7, .72), .7)]),
    S("night", SC("night", [SA(700), FX(1060, GND, .55)], 820), "I wish I had a coat like yours, Finn! Then I'd never feel chilly.", who="sandy", part=3, tag="Sandy: I wish I had a coat",
      actors=[SA(700), FX(1060, GND, .55)], pcam=SV("night", [SA(700)], 1100), cam2=SC("night", [SA(700)], 740), pcam2=SV("night", [SA(700)], 1020), hide=["finn"],
      fx=[("face", 0.02, "sandy", "happy"), LOOK("w:coat", 8), SHIVER("w:chilly.", 7), LOOK("w:chilly.", 0)],
      words=[("w:coat", "A WARM COAT", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("night", (1100, 600, 1600), "Then Mama comes to walk Sandy home, and Sandy snuggles up close to her, warm and snug.", part=3, tag="Mama walks Sandy home",
      actors=[SA(620), FX(1060, GND, .55), MA(2100)], pcam=(1150, 620, 1700), cam2=(1100, 600, 1500), pcam2=(1150, 620, 1600),
      fx=[NOFLICK, ("walk", 0.2, "mama", -660, 4.4), ("walk", "w:snuggles", "sandy", 420, 2.6), ("face", 0.02, "sandy", "happy"), ("nod", "w:home,", "mama")] + WIGGLE("w:snug.", 2),
      words=[("w:Mama", "MAMA!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("night", SC("night", [SA(1040), MA(1440)], 820), "Thank you, Finn! Hot noon or chilly night, you always know just what to do.", who="sandy", part=3, tag="Sandy: thank you, Finn",
      actors=[SA(1040), MA(1440)], pcam=SV("night", [SA(1040)], 1100), cam2=SC("night", [SA(1040)], 740), pcam2=SV("night", [SA(1040)], 1020), hide=["mama"],
      fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Finn!", "sandy"), LOOK("w:noon", 8), LOOK("w:chilly", -4), ("nod", "w:do.", "sandy")],
      words=[("w:Thank", "THANK YOU!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("night", FC("night", [FX(800, GND, .55)], 720, -20, -90), "Finn's big ears stand tall under the moon, just like at noon. The desert is cool now, and his night is just beginning.", part=3, tag="Finn's ears under the moon (callback)",
      actors=[FX(800, GND, .55)], pcam=FV("night", [FX(800, GND, .55)], 980, -10, -60), cam2=FC("night", [FX(800, GND, .55)], 840, -20, -90), pcam2=FV("night", [FX(800, GND, .55)], 1060, -10, -60),
      fx=[NOFLICK, ("nod", "w:moon,", "finn"), ("hop", "w:beginning.", "finn")] + WIGGLE("w:tall", 2) + WIGGLE("w:cool", 2),
      words=[("w:tall", "TALL EARS", .3, .3, .7, "sun", (.5, .32), .7)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Finn's hot and cool day?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo", 2)])]
QB = {"ears": ("paper_blue", lambda: EARS_B(700, .56), [("fromto", 0.02, "#{p}eb-heat", {"opacity": 1}, {"opacity": 1, "duration": .1}, ""),
                                                          ("to", 0.3, "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the heat rises")]),
      "feet": ("paper", lambda: FEET_B(690, .58), [("to", 0.3, "#{p}fb-paw", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the furry paw")]),
      "den": ("paper_blue", lambda: DEN_B(690, .58), [("to", 0.3, "#{p}db-fox", {"y": "+=8", "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the fox rests")]),
      "night": ("paper_pink", lambda: NIGHT_B(690, .58), [("to", 0.3, "#{p}nb-moon", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the moon glows")]),
      "coat": ("paper_blue", lambda: COAT_B(690, .58), [("fromto", 0.02, "#{p}cb-glow", {"opacity": 1}, {"opacity": 1, "duration": .1}, ""),
                                                          ("to", 0.3, "#{p}cb-glow", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 3}, "the warm glow")])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 480, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()] if kind not in ("ears",) else [EARS_B()], fx=(bfx if kind != "ears" else [("to", 0.3, "#{p}eb-heat", {"y": -30, "duration": .6, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the heat rises")]),
                  words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("night", (960, 620, 1700), "Thank you, Finn and Sandy, for a hot and cool day in the desert! Good night, Finn!", tag="goodbye Finn and Sandy",
      actors=[SA(380), FX(1060, GND, .55), MI(740, 420), MA(1500)], pcam=(960, 640, 1800), cam2=(960, 620, 1560),
      fx=[NOFLICK, ("face", 0.02, "sandy", "happy"), ("hop", "w:Sandy,", "sandy"), ("hop", "w:Finn!", "finn"), MFLAP("w:desert!", 4), ("nod", "w:night,", "mama")] + WIGGLE("w:Good", 2),
      words=[("w:Thank", "THANK YOU!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep53_short1", "title": "Why Does a Fennec Fox Have Furry Feet?", "band": ("FURRY", "FEET?"), "thumb_text": "SOFT PAWS!", "part": 1,
     "extra_first": [S("hotdunes", FC("hotdunes", D_ALL, 640, -20, -70), "Why does a fennec fox have fur on its feet, out on the hot, hot sand?", part=1, q=True, tag="hook: furry feet?",
                       actors=[FX(1200)], pcam=FV("hotdunes", D_ALL, 900, -10, -60), cam2=FC("hotdunes", D_ALL, 560, -20, -70), pcam2=FV("hotdunes", D_ALL, 820, -10, -60),
                       props=[HEAT(1205, 712, "h1"), HEAT(1298, 708, "h2")], fx=[NOFLICK] + WAVES(0.1, 9, "h1", "h2") + WIGGLE("w:feet,", 2),
                       words=[("w:feet,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep53_short2", "title": "Where Does a Fennec Fox Sleep All Day?", "band": ("WHERE DOES", "IT SLEEP?"), "thumb_text": "COOL DEN!", "part": 2,
     "extra_first": [S("sandflat", (1060, 700, 1300), "Where does a fennec fox sleep, all through the hot, hot day?", part=2, q=True, tag="hook: where does it sleep?",
                       actors=[FX(1380, GND, .5, True)], pcam=(1100, 700, 1300), cam2=(1060, 700, 1200), pcam2=(1100, 700, 1250), props=[DEN()],
                       fx=[NOFLICK, ("walk", 0.2, "finn", -120, 2.0)] + WIGGLE("w:sleep,", 2),
                       words=[("w:sleep,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep53_short3", "title": "What Keeps a Fennec Fox Warm at Night?", "band": ("WARM AT", "NIGHT?"), "thumb_text": "COZY FUR!", "part": 3,
     "extra_first": [S("night", FC("night", [FX(800, GND, .55)], 720, -20, -90), "What keeps a little fennec fox warm, on a chilly desert night?", part=3, q=True, tag="hook: warm at night?",
                       actors=[FX(800, GND, .55)], pcam=FV("night", [FX(800, GND, .55)], 980, -10, -60), cam2=FC("night", [FX(800, GND, .55)], 640, -20, -90), pcam2=FV("night", [FX(800, GND, .55)], 920, -10, -60),
                       fx=[NOFLICK] + WIGGLE("w:warm,", 2) + WIGGLE("w:night?", 2),
                       words=[("w:warm,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep53": {"place": "hotdunes", "cam": (1240, 720, 700), "actors": [("fennec", 1200, GND, .5, False, "")],
                "props": [(lambda q: A12.heat_waves(q), 1205, 712, .42), (lambda q: A12.heat_waves(q + "b"), 1298, 708, .42)],
                "words": [("BIG EARS!", 640, 860, 200, "sun", -5)]},
    "zc_ep53_short1": {"place": "paper", "cam": (960, 560, 1500), "actors": [], "props": [(A.feetboard, 960, 560, .76)],
                       "words": [("SOFT PAWS!", 540, 1640, 150, "sun")]},
    "zc_ep53_short2": {"place": "sandflat", "cam": (1060, 720, 900), "actors": [("fennec", 1300, GND, .5, True, "")], "props": [(lambda q: A33.denhill(q, "day"), HD, GND + 26, 1.0)],
                       "words": [("COOL DEN!", 540, 1640, 160, "sun")]},
    "zc_ep53_short3": {"place": "night", "cam": (860, 760, 800), "actors": [("fennec", 800, GND, .55, False, "")],
                       "words": [("COZY FUR!", 540, 1640, 160, "sun")]},
}
