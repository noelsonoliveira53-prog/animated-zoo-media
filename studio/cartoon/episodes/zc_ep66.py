"""zc_ep66: "How Do Parrots Learn to Talk?" - a cartoon fact lesson (2D, Jungle week: Mango the spider monkey, Milo and a young green parrot), told by
FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of
2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three
Shorts", and the 3D music-and-sync process ("beat").

The story: one day in the treetops. Cold open on the promise: a green parrot, beak wide open, says hello. Part 1 (morning, the fruit tree; the problem:
a name nobody tells): Mango calls hello and somebody in the leaves says it back; a leaf blinks, it is a young parrot; she asks his name (the goal) and
he only copies her question; Milo: parrots listen, then copy (board); the voice box low in the chest and the tongue (board); he copies everything, but
not his name; his flock calls far away and he goes. Part 2 (the climb and breakfast; the problem: too high, then too noisy): he climbs beak, foot,
foot; the nut tree and the flock; the foot (board); he holds a nut in one foot and cracks it with his beak; the flock chatters, each call keeps track
of a friend; Mango squawks her question: everybody stares, nobody answers; her turn: she talked before she listened. Part 3 (the nest hole, then
sunset; the answer): Mama parrot calls one little call to one chick, the chick tries it (board); then Mama turns to the green friend and sings HIS
call: Kiki-roo! Mango listened first and then copied: now she can call him; at sunset she calls across the treetops and just one parrot of the whole
flock turns round. The answer: they listen, and copy those they live with; a parrot that lives with people copies people (board). Last line: Kiki-roo
says hello again (callback to the first frame).
Nobody is hurt, lost, scared, chased or alone; the silence after Mango's squawk is a joke, not a telling-off; nobody falls.

FACTS, read at the source on Jan 2 2027, about 2:20-2:40 AM ET (pages found by a web search and read by the session's page reader, which quoted these
verbatim, each under 125 characters):
 [AUD]  Audubon, Why Do Parrots Talk? (stored copy of Jan 2 2027): "Parrots are vocal learners, meaning they grasp sounds by hearing and then imitating
        them."   "In the wild, parrots use their vocal prowess to share important information and fit in with the flock"   "In the wild, parrots focus
        on other parrots for what they want to learn,"   "as though the people were its flock members,"
 [NPR]  NPR, A scientific survey takes a look at 'vocal mimicry' in parrots (stored copy): "Part of the reason these birds mimic human speech is because
        they want to feel like they belong to a flock"   "And when they are domesticated, that flock happens to be made up of humans."
 [BA]   Cornell Lab Bird Academy, How a parrot learns its name in the wild (live): "The answer is that parrots learn their names while they're in the
        nest."   "But just like a human baby learning to talk, they don't quite have it right yet."   "In the wild, they only make the sounds of their
        own species."   "begin calling themselves by names that sound similar, but not identical to those of their parents"
 [COR]  Cornell Chronicle, Parrots learn their 'names' from their parents (stored copy): "the parents gave the chicks their own call"   "which the chicks
        chirped back at the parents and would continue to use though with some tweaking." (green-rumped parrotlets in Venezuela)
 [SDZ]  San Diego Zoo Wildlife Alliance, Parrot (live): "Parrots are very social birds and live in large groups called flocks,"   "These calls are used to
        keep track of each other."   "they can be very noisy-especially early in the morning."   "Parrots have thick, strong beaks that are perfect for
        breaking open nuts and seeds with tough coverings."   "Zygodactyl feet are also very strong and helpful in holding slippery nuts and fruit."
 [SMI]  Smithsonian Magazine, 14 Fun Facts About Parrots (live): "Two point forward, and two point backward"   "as they can grab and hold food with their
        toes."
 [IU]   Indiana University newsroom, 2004 (stored copy), and A Moment of Science, Speaking With Tongues (live): "to produce sound, a parrot uses its
        syrinx, a voice box organ at the base of the trachea."   "That means that parrots use their tongue to shape sound"   "just like with human speech."
 [RAC]  Racine Zoo, Yellow-crowned Amazon (stored copy): the beak "is used not only for cracking nuts and seeds, but also for grasping, exploring and
        climbing."
 [DW]   Discover Wildlife, Do three-legged parrots exist? (live; lovebirds): "transformed their beaks into something that functions as an extra limb for
        climbing trees."
 [LAZ]  Los Angeles Zoo, Yellow-naped Amazon (live): "Nests are made in tree cavities."   "Green feathers provide excellent camouflage in their forest
        canopy habitat."
 [ABQ]  ABQ BioPark, Parrots (live): "Parrots are cavity nesting birds,"
 Said as: parrots listen to a sound, then copy it [AUD]; green feathers hide in the leaves [LAZ]; the voice box low down and the tongue that shapes the
 sound, a little like ours [IU]; the beak helps to climb like an extra foot [RAC, DW]; flocks [SDZ]; two toes forward, two back, holding on and holding
 food [SMI, SDZ]; the thick beak breaks hard shells [SDZ]; noisy in the morning [SDZ]; the calls keep track of each other [SDZ]; many nest in a tree hole
 [LAZ, ABQ]; small green parrots' chicks learn a call of their own from mom and dad in the nest [COR, BA], not quite right at first, like a baby
 learning to talk [BA]; in the wild they copy other parrots [AUD, BA]; a parrot that lives with people copies people, its flock [NPR, AUD].
 Not facts, the story's own: a wild parrot that copies a monkey (Milo says at the end that wild parrots copy other parrots), a parrot that shares his
 nut, Mango learning a call, the calls "Tikki-tee" and "Kiki-roo" as words. Read but NOT said: numbers (how many words, how many birds), that a chick
 changes its call a little, which foot they use, seeds as the favourite food, kinds of parrots by name.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep06               # figtree, canopy_eve (read only)
import art_zc_ep66 as A          # the parrots, the chicks, climbtree, nuttree, nesthole, the boards
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-65's helper), and hold={"WORD": seconds}."""
    ws = kw.pop("words", ()); hold = kw.pop("hold", {})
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
    sh = _kit.S(place, cam, say, words=out, **kw)
    for fx in sh["fx"]:
        if fx[0] == "word" and fx[2] in hold: fx[3]["hold"] = hold[fx[2]]
    return sh


EP = {"id": "zc_ep66", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95},
               "kiki": {"voice": "af_sky", "speed": .85, "pitch": 5, "formant": 1.24, "gain": .95}, "mama": {"voice": "af_sky", "speed": .8, "pitch": 1, "formant": 1.08, "gain": .95},
               "chick": {"voice": "af_sky", "speed": .8, "pitch": 7, "formant": 1.3, "gain": .9}},
      "title": "How Do Parrots Learn to Talk?", "thumb_text": "HELLO!", "series": "Animal Facts with Milo",
      "description": ("How do parrots learn to talk? High in the jungle trees, Mango the spider monkey calls hello, and somebody green says hello right "
                      "back! It is a young parrot who copies everything she says. But when Mango asks him his name, he only asks her the same thing... "
                      "A gentle, funny jungle animal story with Milo the bluebird for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that parrots learn a sound by listening and then copying it; that the sound comes from a voice box low in the chest and "
                      "is shaped by the tongue; that a parrot climbs with its beak and its feet, and holds its food in one foot; that parrots live in "
                      "noisy flocks and call to keep track of each other; that baby parrots can learn a little call of their own from mom and dad in the "
                      "nest; and why a parrot that lives with people copies people.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAudubon (Why Do Parrots Talk?); Cornell Lab of Ornithology Bird Academy and Cornell Chronicle (how parrots "
                      "learn their names); NPR (vocal mimicry in parrots); San Diego Zoo Wildlife Alliance (Parrot); Smithsonian Magazine (Fun Facts About "
                      "Parrots); Indiana University (Speaking With Tongues); Racine Zoo (Yellow-crowned Amazon); Discover Wildlife (parrots climbing); Los "
                      "Angeles Zoo (Yellow-naped Amazon); ABQ BioPark (Parrots)."),
      "tags": ["how do parrots learn to talk", "why do parrots talk", "parrot for kids", "parrot facts for kids", "parrot cartoon", "talking parrot",
               "jungle animals for kids", "rainforest animals for kids", "birds for kids", "animal facts for kids", "learning videos for toddlers",
               "preschool", "Mango the spider monkey", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (everyone on the branch at BR; Milo in the air)
BR = 418
MA = lambda x, y=BR, s=.55, f=False: ("mango", "monkey", x, y, s, f)
KI = lambda x, kind="kiki", y=BR, s=.55, f=True: ("kiki", kind, x, y, s, f)          # f True = he looks to the left (at Mango)
PA = lambda who, x, y=BR, s=.6, f=False, kind="parrot": (who, kind, x, y, s, f)
CH = lambda n, x, y=392, s=.62: (n, "chick", x, y, s, False)
MI = lambda x, y, s=.42: ("milo", "milo", x, y, s, False, True)
FIG = [MA(640), KI(960), MI(1230, 210)]
CAN = [MA(640), KI(960), MI(1230, 200)]
NUT = [MA(560), KI(860), MI(300, 230), PA("p1", 1180, f=True), PA("p2", 1450, f=True), PA("p3", 1720, f=True)]
HOLE = [MA(430), KI(650, f=False), MI(470, 110), PA("mama", 905), CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)]
EVE = [MA(640), KI(960), MI(1230, 190)]
STAGES = {
    "figtree": FIG, "canopy": CAN, "climbtree": [MA(560), KI(1118, "kiki_up", 300, .55, False)], "nuttree": NUT, "nesthole": HOLE, "canopy_eve": EVE,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 300, 1920)


def CU(st, who, w=720, up=150, ph=960, dx=0, k=.9, only=True):
    """one character close (the others hidden): 16:9 and 9:16"""
    a = next(x for x in st if x[0] == who); x, y = a[2] + dx, a[3]
    return dict(cam=(x, y - up, w), cam2=(x, y - up, round(w * k)), pcam=(x, y - up - 20, ph), pcam2=(x, y - up - 20, round(ph * .95)),
                actors=st, hide=[b[0] for b in st if b[0] != who] if only else [])


def PAIR(x, w=1000, y=300, ph=1180, k=.91): return dict(cam=(x, y, w), cam2=(x, y, round(w * k)), pcam=(x, 270, ph), pcam2=(x, 270, round(ph * .96)), hide=["milo"])
def B1(st, w=640):
    a = next(x for x in st if x[0] == "milo"); x, y = a[2], a[3]
    return dict(cam=(x, y - 60, w), cam2=(x, y - 60, round(w * .88)), pcam=(x, y - 60, 860), pcam2=(x, y - 60, 800), actors=st, hide=[b[0] for b in st if b[0] != "milo"])


KIC = lambda st, w=640, dx=0: CU(st, "kiki", w, 102, 900, dx)      # the parrot close
MAC = lambda st, w=600: CU(st, "mango", w, 120, 860)               # Mango close
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1700), pcam=(960, 560, 1900), pcam2=(960, 560, 2000))
BD = lambda n, f: (lambda y=560, s=1.0: prop(n, f, 960, y, s * 1.1, p=(960, y, s * .95)))
COPY_B, VOICE_B, FOOT_B, NAME_B, HOME_B = BD("cb", A.copyboard), BD("vb", A.voiceboard), BD("fb", A.footboard), BD("nb", A.nameboard), BD("hb", A.homeboard)
BUSH = lambda x=970, s=.8: prop("bu", A.bush, x, BR + 6, s)
RIM = lambda: prop("rim", A.rim, A.HX, A.HY, 1.0)

# ------------------------------------------------------------------ moves
PK = lambda at, who: ("to", at, "#{p}%s" % who, {"y": "-=26", "duration": .2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "a chick bobs up")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def FLAP(who, at=0.02, n=40): return ("to", at, "#{p}%s-wn,#{p}%s-wf" % (who, who), {"scaleY": -.45, "svgOrigin": "-6 -36", "duration": .17, "yoyo": True, "repeat": n | 1, "ease": "sine.inOut"}, "wings beat")
def WING(at, who="kiki", n=5): return ("to", at, "#{p}%s-wing" % who, {"rotation": 38, "svgOrigin": "-14 -206", "duration": .18, "yoyo": True, "repeat": n | 1, "ease": "sine.inOut"}, "a wing lifts")
def SHAKE(at, n=7): return [("to", at, "#{p}bu-l%d" % k, {"x": (9, -9)[k % 2], "y": -5, "duration": .11, "yoyo": True, "repeat": n | 1, "ease": "sine.inOut"}, "the leaves shake" if k == 0 else "") for k in range(16)]
def PART(at): return [("to", at, "#{p}bu-l%d" % k, {"x": (-1 if k in (0, 2, 4, 6, 9, 12, 14) else 1) * 210, "y": 30, "opacity": 0, "duration": .9, "ease": "power2.inOut"}, "the leaves move aside" if k == 0 else "") for k in range(16)]
def RING(at, board, name): return ("fromto", at, f"#{{p}}{board}-{name}", {"opacity": 0}, {"opacity": 1, "duration": .3}, f"the {name} is ringed")
def SND(at, board, name, dx=-60): return ("fromto", at, f"#{{p}}{board}-{name}", {"opacity": 0, "x": dx}, {"opacity": 1, "x": 0, "duration": .6, "ease": "power2.out"}, "a sound travels")
def WIG(at, board, name, n=5): return ("to", at, f"#{{p}}{board}-{name}", {"y": -12, "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the sound wiggles")
def TILT(at, a, who="kiki"): return ("lookat", at, who, a)
def CRACK(at): return [("to", at, "#{p}kiki-nut", {"opacity": 0, "duration": .05}, "the shell breaks"), ("to", at, "#{p}kiki-open", {"opacity": 1, "duration": .05}, "")]
def WAVES(at, board="vb"): return [("fromto", at, "#{p}%s-v%d" % (board, k), {"opacity": 0}, {"opacity": 1, "duration": .3, "delay": k * .22, "yoyo": True, "repeat": 7, "repeatDelay": .15}, "the sound comes out" if k == 0 else "") for k in range(3)]

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "How does a parrot learn a new sound? Does it listen, or does it dig?", "right": "LISTEN", "wrong": ["DIG"],
     "rev": ("copy", "It listens! And then it copies the sound.", "LISTEN!")},
    {"q": "What did the parrot hold his nut with? His foot, or his tail?", "right": "FOOT", "wrong": ["TAIL"],
     "rev": ("foot", "His foot! Two toes in front, and two toes behind.", "HIS FOOT!")},
    {"q": "Where was the parrots' nest? In a tree hole, or in a pond?", "right": "TREE HOLE", "wrong": ["POND"],
     "rev": ("name", "In a tree hole! Cosy, and high above the ground.", "TREE HOLE!")},
    {"q": "Who taught the chick its very own call? Its mama, or a frog?", "right": "MAMA", "wrong": ["FROG"],
     "rev": ("name", "Its mama! The chick listened to her in the nest.", "MAMA!")},
    {"q": "What does a parrot move to shape its words? Its tongue, or its toes?", "right": "TONGUE", "wrong": ["TOES"],
     "rev": ("voice", "Its tongue! It moves to shape the sound.", "TONGUE!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: a parrot, beak open, says hello
    S("figtree", **KIC(FIG, 560), say="Hello! Hello! Who's there?", who="kiki", q=True, tag="hook: a parrot says hello", fx=[WING("w:Hello!:2"), ("hop", "w:there?", "kiki")],
      words=[("w:Hello!", "HELLO!", .25, .32, .95, "sun", (.5, .3), .95)]),
    S("figtree", **CU(FIG, "kiki", 820, 120, 1000, -60), say="How do parrots learn to talk? This one just said hello, all by himself, way up in a jungle tree!", q=True,
      tag="hook: how do parrots learn to talk?", fx=[TILT("w:parrots", -10), TILT("w:hello,", 6), WING("w:himself,", n=3), ("hop", "w:jungle", "kiki")],
      words=[("w:talk?", "TALK?", .78, .3, .85, "sun", (.5, .3), .8), ("w:jungle", "IN A TREE!", .24, .66, .6, "pill", (.5, .7), .6)], hold={"TALK?": 2.6}),
    S("canopy", **B1(CAN, 680), say="I'm Milo the bluebird! Come along with Mango and me, and keep your ears wide open.",
      tag="hook: Milo", fx=[MFLAP("w:Milo", 7), ("face", 0.02, "milo", "happy"), ("hop", "w:Mango", "milo"), ("face", "w:ears", "milo", "wow")],
      words=[("w:Milo", "MILO!", .3, .3, .7, "sun", (.5, .32), .7), ("w:ears", "EARS OPEN!", .79, .76, .6, "pill", (.5, .7), .6)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: who said hello? the copying game, the voice box, no name
    S("figtree", WIDE, "It's early in the jungle. Mango skips along her branch to the fruit tree, and calls good morning to everybody.",
      part=1, trans="cut", tag="morning: Mango skips to the fruit tree", actors=[MA(180), KI(960)], hide=["kiki"], cam2=(900, 300, 1680), pcam=(560, 270, 1320), pcam2=(760, 270, 1320), props=[BUSH()],
      fx=[("walk", 0.1, "mango", 400, 4.0), ("face", 0.02, "mango", "happy"), ("arm", "w:calls", "mango", "l", 120), ("hop", "w:everybody.", "mango")],
      words=[("w:morning", "GOOD MORNING!", .68, .24, .6, "sun", (.5, .3), .55)]),
    S("figtree", **MAC(FIG), say="Hello, everyone! Who wants to have breakfast with me?", who="mango", part=1,
      tag="Mango: hello, everyone", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -110), ("arm", "w:breakfast", "mango", "r", 0), ("hop", "w:me?", "mango")],
      words=[("w:Hello,", "HELLO!", .25, .32, .8, "sun", (.5, .3), .8)]),
    S("figtree", **CU([MA(640), KI(960)], "kiki", 760, 130, 1000), say="Hello, everyone! Breakfast with me!", who="kiki", part=1,
      tag="the leaves answer", props=[BUSH()], fx=[*SHAKE("w:Hello,", 11)],
      words=[("w:Hello,", "HELLO?", .22, .3, .8, "sun", (.5, .3), .8)]),
    S("figtree", **MAC(FIG, 620), say="That's funny. Somebody in there sounds just like me! But I only see leaves, leaves, and more leaves.", who="mango", part=1,
      tag="Mango: only leaves", fx=[("face", 0.02, "mango", "wow"), ("arm", "w:just", "mango", "l", 70), ("arm", "w:leaves,", "mango", "l", 0), ("nod", "w:more", "mango") if False else ("hop", "w:more", "mango")],
      words=[("w:me!", "LIKE ME?", .25, .32, .7, "sun", (.5, .3), .7), ("w:more", "LEAVES...", .83, .34, .5, "pill", (.5, .3), .6)], hold={"LIKE ME?": 2.0}),
    S("figtree", **CU([MA(640), KI(960)], "kiki", 760, 130, 1000), say="Then one leaf blinks! It's a young parrot, with feathers as green as the treetops, so he's very hard to see.", part=1,
      tag="a leaf blinks: a green parrot", props=[BUSH()], fx=[*SHAKE(0.1, 5), *PART("w:blinks!"), WING("w:feathers", n=5), TILT("w:hard", -8), ("hop", "w:see.", "kiki")],
      words=[("w:parrot,", "A PARROT!", .22, .3, .7, "sun", (.5, .3), .7), ("w:green", "GREEN ON GREEN", .22, .72, .5, "pill", (.5, .33), .5)], hold={"A PARROT!": 2.0}),
    S("figtree", **PAIR(800), say="You hide so well! I'm Mango. What's your name?", who="mango", part=1,
      tag="Mango: what's your name? (the goal)", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Mango.", "mango", "l", 60), ("arm", "w:name?", "mango", "l", 0), TILT("w:What's", 8)],
      words=[("w:name?", "YOUR NAME?", .5, .2, .6, "sun", (.5, .3), .6)]),
    S("figtree", **KIC(FIG, 600), say="I'm Mango! What's your name? Your name?", who="kiki", part=1,
      tag="the parrot copies her", fx=[WING("w:Mango!", n=3), TILT("w:What's", -10), TILT("w:Your", 8)],
      words=[("w:Mango!", "I'M MANGO?", .74, .3, .6, "sun", (.5, .3), .6)]),
    S("figtree", **PAIR(800, 940), say="No, no, silly! I'm Mango. You must have a name of your own.", who="mango", part=1,
      tag="Mango giggles: a name of your own", fx=[("face", 0.02, "mango", "happy"), ("hop", "w:silly!", "mango"), ("arm", "w:own.", "mango", "l", 80), TILT("w:must", -8)],
      words=[("w:own.", "YOUR OWN!", .5, .2, .6, "sun", (.5, .3), .6)]),
    S("canopy", **B1(CAN, 680), say="He's copying you, Mango! Parrots listen to a sound, and then they copy it. That's how they learn.", part=1,
      tag="Milo: he's copying you", fx=[MFLAP(0.02, 11), ("face", 0.02, "milo", "happy"), ("hop", "w:copying", "milo"), ("face", "w:listen", "milo", "wow"), ("hop", "w:learn.", "milo")],
      words=[("w:copying", "COPYCAT!", .28, .3, .7, "sun", (.5, .32), .7), ("w:learn.", "LISTEN, COPY", .79, .76, .55, "pill", (.5, .7), .55)], hold={"COPYCAT!": 2.6}),
    S("paper", **BOARD, say="In goes a sound, through the parrot's ears. He listens, he tries it, and out comes the very same sound!", part=1,
      tag="fact: listen, then copy", props=[COPY_B()],
      fx=[SND("w:sound,", "cb", "in"), RING("w:ears.", "cb", "rear"), WIG("w:listens,", "cb", "in"), SND("w:out", "cb", "out"), WIG("w:same", "cb", "out")],
      words=[("w:listens,", "LISTEN", .36, .2, .55, "sun", (.3, .31), .5), ("w:out", "COPY!", .7, .2, .55, "pill", (.72, .31), .5)]),
    S("paper_blue", **dict(BOARD, cam2=(960, 560, 1480), pcam2=(960, 560, 1820)), say="His voice box sits low down, inside his chest. And he moves his tongue to shape the sound, a little like we do.", part=1,
      tag="fact: the voice box and the tongue", props=[VOICE_B()],
      fx=[RING("w:voice", "vb", "rbox"), RING("w:tongue", "vb", "rtongue"), *WAVES("w:shape")],
      words=[("w:voice", "VOICE BOX", .27, .48, .5, "sun", (.23, .49), .42), ("w:tongue", "TONGUE", .72, .24, .5, "pill", (.72, .31), .45)]),
    S("canopy", **MAC(CAN), say="Ooh, let me try him! Yum, yum, yum, bananas in my tummy!", who="mango", part=1,
      tag="Mango: bananas in my tummy", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Yum,", "mango", "r", 28), ("arm", "w:Yum,", "mango", "l", -28), ("hop", "w:bananas", "mango"), ("arm", "w:tummy!", "mango", "r", 0), ("arm", "w:tummy!", "mango", "l", 0)],
      words=[("w:Yum,", "YUM, YUM!", .82, .3, .55, "sun", (.5, .3), .65)]),
    S("canopy", **KIC(CAN, 640), say="Bananas in my tummy! Tummy, tummy! Tweet, tweet! Ha, ha, ha!", who="kiki", part=1,
      tag="he copies everything", fx=[WING("w:Bananas", n=3), TILT("w:Tummy,", 8), TILT("w:Tweet,", -10), ("hop", "w:Ha,", "kiki", 2)],
      words=[("w:Bananas", "BANANAS!", .24, .3, .62, "sun", (.36, .3), .6), ("w:Tweet,", "TWEET!", .78, .3, .62, "pill", (.66, .3), .6), ("w:Ha,", "HA, HA!", .24, .66, .7, "sun", (.5, .72), .6)], hold={"BANANAS!": 1.8}),
    S("figtree", **MAC(FIG), say="You can say all of my words. But I still don't know your name!", who="mango", part=1,
      tag="Mango: I still don't know your name", fx=[("face", 0.02, "mango", "happy"), ("face", "w:But", "mango", "wow"), ("arm", "w:still", "mango", "r", -60), ("arm", "w:name!", "mango", "r", 0)],
      words=[("w:name!", "NO NAME?", .82, .3, .6, "sun", (.5, .3), .7)]),
    S("figtree", **PAIR(800, 1050), say="Just then, other parrots call from far away. He tips his head, he listens, and off he goes!", part=1,
      tag="the flock calls, off he goes (part 1 ends)", actors=[MA(640), KI(960, f=False)], fx=[TILT("w:tips", -16), ("face", "w:far", "mango", "wow"), ("hop", "w:off", "kiki"), ("walk", "w:off", "kiki", 620, 1.5)],
      words=[("w:call", "SQUAWK!", .76, .22, .6, "note", (.66, .3), .55), ("w:off", "WAIT!", .2, .46, .6, "sun", (.34, .38), .55)], hold={"SQUAWK!": 2.0}),
    # ---------------------------------------------------------------- PART 2: the climb, the nut tree, the flock, the question nobody answers
    S("climbtree", (1000, 130, 1500), "But he doesn't fly to them. He climbs, all the way up the trunk!", part=2, trans="cut",
      tag="he climbs up the trunk", cam2=(1000, 60, 1380), pcam=(960, 150, 1180), pcam2=(960, 110, 1180),
      actors=[MA(820), KI(1116, "kiki_up", 330, .6, False)],
      fx=[TILT("w:climbs,", 22), ("to", "w:climbs,", "#{p}kiki_w", {"y": "-=230", "duration": 2.4, "ease": "sine.inOut"}, "up the trunk"), TILT("w:trunk!", 0), ("face", 0.02, "mango", "wow"), ("hop", "w:up", "mango")],
      words=[("w:climbs,", "UP, UP!", .24, .3, .6, "sun", (.3, .31), .6)]),
    S("climbtree", (985, 60, 800), "Beak, foot, foot. Beak, foot, foot. His strong beak helps him climb, just like an extra foot!", part=2,
      tag="fact: the beak is like an extra foot", actors=[KI(1116, "kiki_up", 190, .7, False)], cam2=(985, 0, 720), pcam=(985, 90, 1060), pcam2=(985, 50, 1010),
      fx=[TILT("w:Beak,", 26), ("to", "w:foot,", "#{p}kiki_w", {"y": "-=26", "duration": .3}, "a step"), ("to", "w:foot.", "#{p}kiki_w", {"y": "-=26", "duration": .3}, "a step"), TILT("w:Beak,:2", 2), TILT("w:strong", 26),
          ("to", "w:climb,", "#{p}kiki_w", {"y": "-=34", "duration": .4}, "a step")],
      words=[("w:Beak,", "BEAK", .2, .3, .7, "sun", (.3, .3), .7), ("w:extra", "EXTRA FOOT!", .24, .72, .55, "pill", (.3, .66), .5)], hold={"BEAK": 2.4}),
    S("climbtree", **CU([MA(560)], "mango", 700, 130, 900), say="I climb with my long tail, and you climb with your beak! Wait for me up there!", who="mango", part=2,
      tag="Mango: tail and beak", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:climb", "mango", "r", -130), ("arm", "w:beak!", "mango", "l", 130), ("hop", "w:Wait", "mango", 2)],
      words=[("w:tail,", "MY TAIL", .76, .34, .6, "sun", (.3, .3), .55), ("w:beak!", "YOUR BEAK", .24, .34, .6, "pill", (.66, .36), .55)]),
    S("nuttree", (1000, 300, 1900), "At the top, the tree is full of nuts. And look! A whole flock of green parrots, having breakfast.", part=2, trans="iris",
      tag="the nut tree and the flock", hide=["milo"], cam2=(1060, 300, 1720), pcam=(880, 250, 1500), pcam2=(1370, 250, 1500),
      actors=[MA(560), KI(860, f=False), PA("p1", 1130, f=True), PA("p2", 1370), PA("p3", 1610, f=True)],
      fx=[("face", 0.02, "mango", "wow"), ("nod", "w:nuts.", "p2"), WING("w:flock", "p1"), WING("w:parrots,", "p3"), TILT("w:breakfast.", 12, "p2"), ("hop", "w:look!", "kiki")],
      words=[("w:flock", "A FLOCK!", .5, .74, .7, "sun", (.5, .3), .6)]),
    S("paper_pink", **BOARD, say="A parrot's foot has two toes in front, and two toes behind. That's good for holding on tight.", part=2,
      tag="fact: two toes forward, two back", props=[FOOT_B()], fx=[RING("w:front,", "fb", "rf"), RING("w:behind.", "fb", "rb")],
      words=[("w:front,", "2 IN FRONT", .3, .27, .42, "sun", (.5, .29), .45), ("w:behind.", "2 BEHIND", .71, .71, .42, "pill", (.78, .62), .38)]),
    S("nuttree", **CU([KI(860, "kiki_nut", f=False)], "kiki", 680, 122, 900, 10), say="So he stands on one foot, and holds a nut in the other, right up to his beak. Clever!", part=2,
      tag="fact: he holds a nut in one foot", fx=[("to", "w:holds", "#{p}kiki-hold", {"y": -10, "duration": .3, "yoyo": True, "repeat": 3}, "he lifts the nut"), TILT("w:beak.", 6), WING("w:Clever!", n=3)],
      words=[("w:one", "ONE FOOT", .24, .32, .6, "sun", (.3, .3), .5), ("w:nut", "A NUT!", .78, .34, .65, "pill", (.72, .34), .6)]),
    S("nuttree", **CU([MA(560)], "mango", 640, 120, 880), say="Mine is as hard as a stone! I can't open it, even with both hands.", who="mango", part=2,
      tag="Mango: too hard", props=[prop("nt", A.nut, 560, 372, .62)], fx=[("face", 0.02, "mango", "wow"), ("to", "w:open", "#{p}nt_w", {"x": "+=7", "duration": .08, "yoyo": True, "repeat": 11}, "she squeezes the nut"), ("arm", "w:both", "mango", "l", -24), ("arm", "w:both", "mango", "r", 24)],
      words=[("w:hard", "TOO HARD!", .82, .3, .55, "sun", (.5, .3), .65)]),
    S("nuttree", **CU([KI(860, "kiki_nut", f=False)], "kiki", 600, 130, 860, 20), say="Crick, crack! His thick, curved beak breaks the shell wide open. There's a tasty seed inside.", part=2,
      tag="fact: the strong beak cracks the shell", fx=[("nod", "w:Crick,", "kiki"), *CRACK("w:crack!"), TILT("w:curved", -8), TILT("w:inside.", 6), ("hop", "w:tasty", "kiki")],
      words=[("w:crack!", "CRACK!", .24, .34, .8, "sun", (.34, .3), .8), ("w:seed", "A SEED!", .78, .68, .55, "pill", (.72, .7), .55)], hold={"CRACK!": 2.6}),
    S("nuttree", **PAIR(710, 900), say="Is that for me? Thank you, little parrot! Mmm, crunchy.", who="mango", part=2,
      tag="he shares the seed", actors=[MA(560), KI(860)], props=[prop("no", A.nut_open, 740, 380, .5)],
      fx=[("to", 0.2, "#{p}no_w", {"x": 640, "y": 372, "duration": 1.0, "ease": "power2.inOut"}, "the seed goes to Mango"), ("face", 0.02, "mango", "happy"), ("arm", "w:Thank", "mango", "r", -40), ("hop", "w:crunchy.", "mango"), ("nod", "w:little", "kiki")],
      words=[("w:crunchy.", "CRUNCH!", .5, .2, .7, "sun", (.5, .3), .7)]),
    S("nuttree", (1330, 290, 1200), "Now the whole flock begins to chatter. Squawk! Squeak! Screech! Parrots are very noisy in the morning.", part=2, also=["p1", "p2", "p3"],
      tag="the noisy flock", actors=[PA("p1", 1080, f=False), PA("p2", 1340, f=True), PA("p3", 1600, f=True)], cam2=(1330, 290, 1080), pcam=(1340, 260, 1560), pcam2=(1340, 260, 1500),
      fx=[WING("w:Squawk!", "p1", 7), WING("w:Squeak!", "p2", 7), WING("w:Screech!", "p3", 7), ("hop", "w:Squawk!", "p1"), ("hop", "w:Squeak!", "p2"), ("hop", "w:Screech!", "p3")],
      words=[("w:Squawk!", "SQUAWK!", .3, .24, .6, "note", (.3, .33), .5), ("w:Squeak!", "SQUEAK!", .52, .2, .6, "sun", (.66, .29), .5), ("w:Screech!", "SCREECH!", .76, .28, .6, "pill", (.62, .39), .5)]),
    S("nuttree", **B1(NUT, 680), say="Their calls help them keep track of each other, Mango!", part=2,
      tag="Milo: the calls keep track", fx=[MFLAP(0.02, 11), ("face", 0.02, "milo", "happy"), ("hop", "w:Mango!", "milo"), ("hop", "w:track", "milo")],
      words=[("w:calls", "I'M HERE!", .28, .3, .6, "note", (.34, .3), .6), ("w:track", "ME TOO!", .74, .68, .6, "sun", (.64, .7), .6)]),
    S("nuttree", **MAC(NUT), say="Then I'll ask them! Squawky, squawk, squawk! Who knows his name?", who="mango", part=2,
      tag="Mango squawks", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Squawky,", "mango", "l", 100), ("arm", "w:Squawky,", "mango", "r", -100), ("hop", "w:squawk,", "mango", 2), ("arm", "w:Who", "mango", "l", 0), ("arm", "w:Who", "mango", "r", 0)],
      words=[("w:Squawky,", "SQUAWK?!", .21, .32, .65, "sun", (.5, .3), .8)]),
    S("nuttree", (960, 300, 1400), "Every parrot stops. Every parrot stares. And nobody says anything at all.", part=2,
      tag="everybody stares", actors=[MA(560), KI(830), PA("p1", 1090, f=True), PA("p2", 1350, f=True)], cam2=(960, 300, 1260), pcam=(968, 260, 1860), pcam2=(968, 260, 1800),
      fx=[TILT("w:stops.", -6, "p1"), TILT("w:stares.", 8, "p2"), TILT("w:stares.", -8, "kiki"), ("face", "w:nobody", "mango", "sad"), ("blinkslow", "w:says", "p1") if False else TILT("w:all.", 4, "p1")],
      words=[("w:nobody", "...", .5, .52, .9, "sun", (.5, .3), 1.1)]),
    S("nuttree", **MAC(NUT, 640), say="Oh! I talked before I listened. What if I do it the parrot way, and listen first?", who="mango", part=2,
      tag="Mango: listen first (the turn)", fx=[("face", 0.02, "mango", "wow"), ("arm", "w:What", "mango", "l", 130), ("face", "w:parrot", "mango", "happy"), ("hop", "w:first?", "mango")],
      words=[("w:listen", "LISTEN FIRST!", .83, .34, .46, "sun", (.5, .3), .62)]),
    S("nuttree", **PAIR(710, 980), say="So Mango sits very still, and listens. From the next tree comes a tiny, tiny voice...", part=2,
      tag="a tiny voice (part 2 ends)", actors=[MA(560), KI(860, f=False)], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:listens.", "mango", "r", -128), TILT("w:next", -12), ("face", "w:voice...", "mango", "wow"), ("hop", "w:voice...", "kiki")],
      words=[("w:still,", "SHHH...", .5, .2, .6, "sun", (.5, .3), .6), ("w:tiny", "PEEP!", .82, .34, .5, "note", (.8, .4), .45)], hold={"SHHH...": 2.4}),
    # ---------------------------------------------------------------- PART 3: the nest hole, a call of its own, his name, sunset, the answer
    S("nesthole", (1180, 270, 1250), "High in an old tree, there's a round hole. Many parrots nest in a hole like this. And three fluffy chicks peek out!", part=3, trans="iris",
      tag="fact: the nest in the tree hole", props=[RIM()], actors=[PA("mama", 905), CH("c1", 1206, 640), CH("chick", 1310, 660), CH("c3", 1414, 640)], cam2=(1230, 270, 1060), pcam=(1345, 240, 1120), pcam2=(1345, 240, 1040),
      fx=[*[("fromto", 0.02, "#{p}%s_w" % n, {"opacity": 0}, {"opacity": 0, "duration": .03}, "") for n in ("c1", "chick", "c3")],
          *[x for k, n in enumerate(("c1", "c3", "chick")) for x in (("to", "w:three", "#{p}%s_w" % n, {"opacity": 1, "delay": k * .35, "duration": .05}, ""), ("fromto", "w:three", "#{p}%s_w" % n, {"y": 430}, {"y": 404 if n == "chick" else 392, "delay": k * .35, "duration": .5, "ease": "back.out(1.5)"}, "a chick pops up"))], TILT("w:peek", 10, "mama")],
      words=[("w:hole.", "A NEST HOLE", .3, .24, .55, "sun", (.5, .29), .55), ("w:peek", "PEEP! PEEP!", .5, .2, .55, "note", (.5, .29), .55)], hold={"A NEST HOLE": 2.6}),
    S("nesthole", (1110, 270, 900), "Mama parrot leans in close. She sings one little call, to just one chick.", part=3, props=[RIM()],
      actors=[PA("mama", 940), CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], tag="Mama sings one call to one chick", cam2=(1120, 270, 820), pcam=(1160, 250, 1260), pcam2=(1160, 250, 1200),
      fx=[TILT("w:leans", 12, "mama"), PK("w:one:2", "chick"), ("nod", "w:sings", "mama")],
      words=[("w:call,", "ONE CALL", .3, .24, .6, "sun", (.5, .3), .6)]),
    S("nesthole", **CU([PA("mama", 940), CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], "mama", 700, 130, 900, 60), say="Tikki-tee! Tikki-tee!", who="mama", part=3,
      tag="Mama: Tikki-tee", fx=[WING("w:Tikki-tee!", "mama", 3)], words=[("w:Tikki-tee!", "TIKKI-TEE!", .76, .32, .65, "note", (.5, .3), .65)]),
    S("nesthole", (1310, 270, 620), "Tikki? Tikki-too?", who="chick", part=3, props=[RIM()], actors=[CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], tag="the chick tries",
      cam2=(1310, 270, 560), pcam=(1310, 250, 940), pcam2=(1310, 250, 890), fx=[PK("w:Tikki-too?", "chick")], words=[("w:Tikki-too?", "TIKKI-TOO?", .5, .2, .6, "note", (.5, .29), .65)]),
    S("nesthole", **B1(HOLE, 680), say="She's teaching her chick a call of its very own! It's a bit like a name.", part=3,
      tag="Milo: a bit like a name", fx=[MFLAP(0.02, 11), ("face", 0.02, "milo", "wow"), ("hop", "w:own!", "milo"), ("face", "w:name.", "milo", "happy")],
      words=[("w:name.", "LIKE A NAME!", .29, .3, .6, "sun", (.5, .32), .6)]),
    S("paper", **BOARD, say="People who study little green parrots found this out. The chicks learn their calls from mom and dad, in the nest.", part=3,
      tag="fact: chicks learn their calls in the nest", props=[NAME_B()], fx=[SND("w:learn", "nb", "in"), WIG("w:calls", "nb", "in"), ("fromto", "w:learn", "#{p}nb-out", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("fromto", "w:nest.", "#{p}nb-out", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": .5}, "the chick sings it back")],
      words=[("w:calls", "MOM SINGS", .34, .22, .5, "sun", (.3, .31), .45), ("w:nest.", "CHICK COPIES", .5, .72, .42, "pill", (.42, .66), .4)]),
    S("nesthole", (1310, 270, 640), "At first it isn't quite right, just like a baby learning to talk. So the chick listens, and tries again.", part=3, props=[RIM()],
      actors=[CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], tag="fact: like a baby learning to talk", cam2=(1310, 262, 500), pcam=(1310, 250, 960), pcam2=(1310, 250, 840),
      fx=[("to", "w:first", "#{p}chick", {"rotation": -7, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the chick tips its head"), PK("w:baby", "c1"), PK("w:listens,", "c3"), PK("w:again.", "chick")],
      words=[("w:right,", "ALMOST!", .5, .2, .65, "sun", (.5, .29), .65), ("w:tries", "TRY AGAIN!", .5, .2, .6, "pill", (.5, .29), .6)], hold={"ALMOST!": 2.6}),
    S("nesthole", (1110, 270, 900), "Tikki-tee! Tikki-tee! Tee!", who="chick", part=3, props=[RIM()],
      actors=[PA("mama", 940), CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], tag="the chick has it", cam2=(1130, 270, 800), pcam=(1160, 250, 1260), pcam2=(1160, 250, 1180),
      fx=[PK("w:Tikki-tee!:2", "chick"), PK("w:Tee!", "chick"), WING("w:Tikki-tee!:2", "mama", 7)], words=[("w:Tikki-tee!", "TIKKI-TEE!", .62, .2, .6, "note", (.5, .3), .6)]),
    S("nesthole", **CU([MA(430)], "mango", 640, 120, 880), say="So he was a chick once, too! His mama must know what to call him. Shhh, I'm listening.", who="mango", part=3,
      tag="Mango: his mama must know", fx=[("face", 0.02, "mango", "wow"), ("hop", "w:once,", "mango"), ("arm", "w:Shhh,", "mango", "r", -128), ("face", "w:Shhh,", "mango", "happy")],
      words=[("w:mama", "MAMA KNOWS!", .83, .3, .46, "sun", (.5, .3), .6)]),
    S("nesthole", **PAIR(800, 900), say="Kiki-roo!", who="mama", part=3, tag="Mama calls him", actors=[KI(680, f=False), PA("mama", 930, f=True)],
      fx=[TILT(0.05, 8), ("hop", "w:Kiki-roo!", "kiki"), WING("w:Kiki-roo!", "mama", 3)], words=[("w:Kiki-roo!", "KIKI-ROO!", .5, .2, .75, "note", (.5, .3), .7)]),
    S("nesthole", **CU([KI(680, f=False)], "kiki", 600, 122, 880), say="Kiki-roo! Kiki-roo!", who="kiki", part=3, tag="that's his name",
      fx=[WING("w:Kiki-roo!", n=9), ("hop", "w:Kiki-roo!:2", "kiki", 2)], words=[("w:Kiki-roo!", "KIKI-ROO!", .84, .28, .5, "sun", (.5, .3), .75)]),
    S("nesthole", **MAC([MA(430)]), say="Kiki-roo! That's your name! I listened first, and then I copied. Just like a parrot!", who="mango", part=3,
      tag="Mango: I listened, then I copied", fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Kiki-roo!", "mango", "r", -110), ("arm", "w:Kiki-roo!", "mango", "l", 110), ("hop", "w:name!", "mango", 2), ("arm", "w:first,", "mango", "r", 0), ("arm", "w:first,", "mango", "l", 0), ("hop", "w:parrot!", "mango")],
      words=[("w:name!", "HIS NAME!", .25, .32, .65, "sun", (.5, .3), .65), ("w:copied.", "COPIED!", .83, .32, .5, "pill", (.5, .3), .6)], hold={"HIS NAME!": 2.2}),
    S("canopy_eve", WIDE, "When the sun goes down, the flock flies over the treetops. Mango calls out, as loud as she can.", part=3, trans="iris",
      tag="sunset: the flock flies over", actors=[MA(640), PA("p1", -200, 120, .5, False, "parrot_fly"), ("kiki", "kiki_fly", -420, 20, .5, False), PA("p2", -640, 130, .5, False, "parrot_fly"), PA("p3", -860, 10, .5, False, "parrot_fly")],
      cam2=(960, 290, 1760), pcam=(800, 240, 1400), pcam2=(860, 240, 1340),
      fx=[*[FLAP(w) for w in ("p1", "kiki", "p2", "p3")], *[("to", 0.05, "#{p}%s_w" % w, {"x": "+=2150", "duration": 6.6, "ease": "none"}, "the flock flies over") for w in ("p1", "kiki", "p2", "p3")], ("face", 0.02, "mango", "happy"), ("arm", "w:calls", "mango", "l", 120), ("hop", "w:loud", "mango", 2)],
      words=[("w:out,", "KIKI-ROO!", .53, .5, .6, "sun", (.5, .74), .62)]),
    S("canopy_eve", (900, 250, 1300), "And out of all those parrots, just one turns around, and comes flying right back to her.", part=3,
      tag="just one turns around", actors=[MA(640), ("kiki", "kiki_fly", 1480, 40, .55, True)], cam2=(830, 260, 1140), pcam=(880, 240, 1250), pcam2=(820, 250, 1150),
      fx=[FLAP("kiki"), ("fly", "w:just", "kiki", 920, 330, 3.0), ("face", 0.02, "mango", "wow"), ("face", "w:back", "mango", "happy"), ("arm", "w:back", "mango", "l", 110), ("hop", "w:her.", "mango")],
      words=[("w:one", "JUST ONE!", .34, .24, .6, "sun", (.34, .3), .55)]),
    S("canopy_eve", **B1(EVE, 680), say="So that's how parrots learn to talk. They listen, and copy the ones they live with.", part=3,
      tag="Milo: the answer", fx=[MFLAP(0.02, 11), ("face", 0.02, "milo", "happy"), ("hop", "w:listen,", "milo"), ("hop", "w:copy", "milo")],
      words=[("w:listen,", "LISTEN...", .28, .3, .6, "sun", (.5, .32), .6), ("w:copy", "...AND COPY", .8, .76, .55, "pill", (.5, .7), .55)]),
    S("canopy_eve", (1000, 290, 1250), "In the wild, that's other parrots.", part=3, also=["p1", "kiki", "p2"],
      tag="in the wild: other parrots", actors=[PA("p1", 740, f=False), KI(1010, f=True), PA("p2", 1270, f=True)], cam2=(1000, 290, 1120), pcam=(1005, 260, 1450), pcam2=(1005, 260, 1390),
      fx=[WING("w:wild,", "p1", 5), WING("w:other", "kiki", 5), ("hop", "w:parrots.", "p2"), ("hop", "w:parrots.", "kiki")],
      words=[("w:other", "PARROT TALK!", .5, .22, .6, "note", (.5, .3), .6)]),
    S("paper_pink", **BOARD, say="And a parrot who lives with people copies people. To him, they are his flock!", part=3,
      tag="fact: people are his flock", props=[HOME_B()], fx=[SND("w:people", "hb", "in"), SND("w:copies", "hb", "out", 60), WIG("w:flock!", "hb", "in"), WIG("w:flock!", "hb", "out")],
      words=[("w:people", "HELLO!", .3, .24, .5, "note", (.27, .32), .45), ("w:copies", "HELLO!", .55, .58, .45, "sun", (.74, .31), .45)]),
    S("canopy_eve", **PAIR(800, 900), say="Hello, Mango! Good night, Mango!", who="kiki", part=3, tag="hello again (part 3 ends)",
      fx=[WING("w:Hello,", n=3), ("face", 0.02, "mango", "happy"), ("arm", "w:night,", "mango", "r", -110), ("hop", "w:Mango!:2", "mango"), ("nod", "w:night,", "kiki")],
      words=[("w:Hello,", "HELLO!", .5, .2, .7, "sun", (.5, .3), .7), ("w:night,", "GOOD NIGHT!", .5, .2, .65, "pill", (.5, .3), .65)], hold={"HELLO!": 1.0}),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Kiki-roo, and his noisy, green family?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:family?", "milo", 2)])]
QB = {"copy": ("paper", COPY_B, [WIG(0.4, "cb", "in", 9), WIG(0.6, "cb", "out", 9)]), "foot": ("paper_pink", FOOT_B, [RING(0.4, "fb", "rf"), RING(0.6, "fb", "rb")]),
      "name": ("paper", NAME_B, [WIG(0.4, "nb", "in", 9), WIG(0.6, "nb", "out", 9)]), "voice": ("paper_blue", VOICE_B, [RING(0.4, "vb", "rtongue"), *WAVES(0.3)])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    bn = board()[0]; brd = lambda: board(680, .72)
    PULSE = lambda at: ("to", at, "#{p}%s_w" % bn, {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the picture pulses")
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), cam2=(960, 560, 1760), pcam2=(960, 560, 2150), props=[brd()],
                  fx=bfx + [PULSE(1.6), PULSE(3.6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[brd()], fx=bfx + [PULSE(0.1)], words=[(f"w:{line.split()[0]}" if line.split()[0] not in ("In",) else "w:tree", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("canopy_eve", (900, 290, 1300), "Thank you, Mango and Kiki-roo, for a day full of listening! Sleep tight, up in your trees.", tag="goodbye Mango and Kiki-roo",
      pcam=(880, 280, 1500), cam2=(900, 290, 1180), actors=[MA(640), KI(960), MI(1230, 260)],
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), ("arm", "w:Mango", "mango", "r", -110), ("hop", "w:Kiki-roo,", "kiki"), WING("w:listening!", n=5), ("hop", "w:Sleep", "milo")],
      words=[("w:Thank", "THANK YOU!", .3, .24, .6, "sun", (.5, .3), .7), ("w:tight,", "SLEEP TIGHT!", .5, .2, .55, "pill", (.5, .3), .6)], hold={"THANK YOU!": 2.6}),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer without a reason: it pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep66_short1", "title": "Can a Parrot Say Hello?", "band": ("CAN A PARROT", "SAY HELLO?"), "thumb_text": "COPYCAT!", "part": 1,
     "extra_first": [S("figtree", **KIC(FIG, 600), say="Hello! Hello! Can a parrot really say hello?", who="kiki", part=1, q=True, tag="hook: can a parrot say hello?",
                       fx=[WING("w:Hello!:2"), ("hop", "w:really", "kiki")], words=[("w:Hello!", "HELLO!", .25, .32, .9, "sun", (.5, .3), .9)])]},
    {"id": "zc_ep66_short2", "title": "How Does a Parrot Hold a Nut?", "band": ("HOW DOES A BIRD", "HOLD NUTS?"), "thumb_text": "CRACK!", "part": 2,
     "extra_first": [S("nuttree", **CU([KI(860, "kiki_nut", f=False)], "kiki", 640, 122, 900, 10), say="No hands, no fingers! So how does a parrot hold a nut?", part=2, q=True, tag="hook: how does it hold a nut?",
                       fx=[("to", "w:hold", "#{p}kiki-hold", {"y": -10, "duration": .3, "yoyo": True, "repeat": 3}, "he lifts the nut"), TILT("w:hands,", -8), TILT("w:how", 6)],
                       words=[("w:nut?", "?", .25, .32, 1.4, "sun", (.28, .33), 1.5)])]},
    {"id": "zc_ep66_short3", "title": "Do Baby Parrots Have Names?", "band": ("DO BABY PARROTS", "GET NAMES?"), "thumb_text": "PEEP! PEEP!", "part": 3,
     "extra_first": [S("nesthole", (1310, 270, 620), "Do baby parrots have names, just like you?", part=3, q=True, tag="hook: do they have names?", props=[RIM()],
                       actors=[CH("c1", 1206), CH("chick", 1310, 404), CH("c3", 1414)], cam2=(1310, 270, 560), pcam=(1310, 250, 940), pcam2=(1310, 250, 890),
                       fx=[PK("w:baby", "chick"), PK("w:names,", "c1"), PK("w:you?", "c3")],
                       words=[("w:names,", "?", .5, .2, 1.1, "sun", (.5, .29), 1.1)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep66": {"place": "canopy", "cam": (1010, 300, 560), "actors": [("kiki", 960, 440, .72, False, 'gsap.set("#P-jaw",{rotation:30,svgOrigin:"100 -240"});gsap.set("#P-wing",{rotation:46,svgOrigin:"-14 -206"});')],
                "words": [("HELLO!", 1545, 235, 180, "sun", -5)]},
    "zc_ep66_short1": {"place": "canopy", "cam": (960, 320, 560), "actors": [("kiki", 950, 440, .72, False, 'gsap.set("#P-jaw",{rotation:30,svgOrigin:"100 -240"});')],
                       "words": [("COPYCAT!", 540, 1640, 170, "sun")]},
    "zc_ep66_short2": {"place": "nuttree", "cam": (960, 320, 560), "actors": [("kiki_nut", 940, 440, .72, False, "")],
                       "words": [("CRACK!", 540, 1640, 190, "sun")]},
    "zc_ep66_short3": {"place": "nesthole", "cam": (1310, 262, 620), "actors": [("chick", 1206, 392, .62, False, ""), ("chick", 1310, 404, .62, False, ""), ("chick", 1414, 392, .62, False, "")],
                       "props": [(A.rim, 1310, 250, 1.0)], "words": [("PEEP! PEEP!", 540, 1640, 150, "sun")]},
}
