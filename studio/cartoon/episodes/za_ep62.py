"""za_ep62 - Milo's Zoo Adventures: "Who Is Waddling Down to the Farm Pond?" (cartoon adventure, the 3D music-and-sync process: "beat").
Farm week: Clover the lamb, Milo the bluebird, Penny the hen (no voice) and Mama Duck with four ducklings (new drawings, no voice). Told by
FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it,
ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP
rule (the rhyme is SAID, the tune is played by instruments).

The story: little footprints in the mud lead from the barn door down the hill (the hook, on frame one, Clover already trotting to them), and
Clover wants to know who made them (goal). SO she puts her hoof beside one: obstacle 1 (the wrong feet): her hoof print has two round halves,
these have three long toes with skin between them; maybe Penny the hen? BUT Penny's toes are thin, with no skin between. SO they follow the
prints down the hill, BUT the grass grows tall: obstacle 2 (can't see): the prints are gone; Milo flies up and sees a wiggly line of bent
grass down to the pond. SO Clover runs down, thump, thump, thump: obstacle 3 (too loud, too late): splash, somebody slips into the water,
only ripples. Low moment on the bank (a little sad, never crying; Milo comes close). Clover's own idea: her running was too loud for someone
little: she sits very still by the reeds and waits. Mama Duck paddles out with four ducklings in a line. Facts as it happens. Clover SAYS
the rhyme, the tune on instruments. When the sun is low the duck family waddles up the muddy bank and leaves new footprints: the callback to
the morning's prints. Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased (nobody touches the
ducks; the splash is the ducks slipping into their pond).
Changed from the premise: "not the farmer's boots" is left out (no person is drawn); the prints are drawn as brown prints in the mud.

FACTS, read at the source on Dec 17 2026, about 9:20 AM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all eight loaded, four as the reader's stored copies):
 [UO]   University of Oregon Museum of Natural and Cultural History (domain m.natural-history.uoregon.edu), "Amazing Animals: Duck Detective"
        (PDF, live): "Ducks' webbed feet are an adaptation that helps them move through water."; "Ducks spread their webbed feet wide to
        push against the water when paddling."; "Ducks spread a waxy oil on their feathers from a special oil gland at the base of their
        tail."; "The waxy oil forms a waterproof coating to keep its feathers dry."
 [IA]   Iowa Department of Natural Resources, "9 Cool Things You Should Know About Ducks" (Sep 7 2016, live): "thanks to their funky webbed
        feet"; "the next morning the mother leads her ducklings on a walk to the nearest body of water"; "they distribute its oil through
        their feathers using their beak"; "This oil helps keep discourage parasites and keep feathers waterproof" (sic).
 [MDC]  Missouri Department of Conservation, "Water Off a Duck's Back" (Mar 28 2021; stored copy Dec 11 2026): "Ducks have a complex system of
        feathers that keep them warm and waterproof."; "A gland near their tail, known as the uropygial or preen gland, has a wax-like, oily
        substance."; "This makes water literally roll off their backs, keeping them dry, warm, and afloat."
 [KQED] KQED Deep Look, "What Actually Makes Water Roll Off a Duck's Back?" (Aug 18 2020, updated Feb 6 2025, live): "The oil from their preen
        gland coats the interlocking barbules of their feathers, rendering them waterproof."; "When preening, birds rub their beaks against
        their preen gland to collect oil and then rub it over their feathers."
 [DU]   Ducks Unlimited, "Waterfowl Feathers" (Dec 23 2010, live): "An oil gland at the base of the tail secretes a preening fluid that keeps
        feathers soft and pliable"; "which in turn prevents them from breaking, keeps them waterproof"
 [SITN] Harvard Medical School, Science in the News, "Getting all your ducklings in a row" (Rebecca Senft; stored copy): "they follow their
        mother dutifully"; "identify their own mother and siblings based on sight and won't follow other mothers or siblings."
 [SM]   Smithsonian magazine, "Defying Stereotypes, Ducklings Are as Clever as They Are Cute" (stored copy): "parading after them the same way
        they'd line up and follow Mrs. Mallard."
 [SA]   Scientific American, "'Imprinting' in Animals" (stored copy, summary only): "the first moving object they see is usually their mother";
        "They proceed to follow her."
 Said as facts: ducks have webbed feet, skin between the toes [UO, IA; the drawing]; they spread them wide to push the water when they paddle,
 and webbed feet help them swim [UO]; ducklings follow their mother [SITN, SM, SA, IA "the mother leads her ducklings"]; ducks have a special
 oil near their tail, they spread it on their feathers with their beak, and it keeps the feathers waterproof, so water rolls off their backs
 and they stay dry [UO, MDC, KQED, DU, IA].
 NOT said as facts (the story's): that the ducks made these prints this morning, that loud steps made them slip into the water, that ducks
 nap or hide in the reeds, anything about hens' feet (Penny's prints are the drawing's), how many ducklings a duck has, the ducks' colours.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep16 as A16         # the lamb's kit points, meadow helpers
import art_za_ep18 as A18         # hayyard
import art_za_ep30 as A30         # Penny the hen ("hen")
import art_za_ep45 as A45         # duckpond
import art_za_ep62 as A           # the duck family, the prints, the tall grass, the reeds, muddoor / tallgrass / pondside / pond_gold
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

G = 945
FARMS = {"muddoor", "hayyard", "tallgrass", "duckpond", "pondside", "pond_gold"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Clover's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep55's helper)."""
    if place not in FARMS or "clover" in (kw.get("hide") or ()): return cam, kw
    cl = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "clover"]
    if not cl: return cam, kw
    fy = cl[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep61's helper). Feet above the caption band first."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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


EP = {"id": "za_ep62", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.5, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Is Waddling Down to the Farm Pond?", "thumb_text": "SPLISH, SPLASH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is waddling down to the farm pond? Little footprints in the mud lead from the barn door all the way down the hill, and "
                      "Clover the lamb wants to know who made them. They are not her own hoof prints and not Penny the hen's, the tall grass hides "
                      "the trail, and when Clover runs down to the pond there is only a splash and ripples! Then Clover has her own quiet idea. "
                      "A gentle farm story for ages 2-6 about being still and patient, with a little tune and a quiz at the end.\n"
                      "Kids see that ducks have webbed feet with skin between the toes, that they spread them wide to push the water when they "
                      "paddle, that ducklings follow their mother, and that ducks spread a special oil from near their tail on their feathers with "
                      "their beak, so the water rolls off and they stay dry.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nUniversity of Oregon Museum of Natural and Cultural History (Amazing Animals: Duck Detective); "
                      "Iowa Department of Natural Resources (9 Cool Things You Should Know About Ducks); Missouri Department of Conservation (Water "
                      "Off a Duck's Back); KQED Deep Look (What Actually Makes Water Roll Off a Duck's Back?); Ducks Unlimited (Waterfowl Feathers); "
                      "Harvard Medical School, Science in the News (Getting All Your Ducklings in a Row); Smithsonian magazine (Ducklings Are as "
                      "Clever as They Are Cute); Scientific American (Imprinting in Animals)."),
      "tags": ["ducks for kids", "ducklings for kids", "duck cartoon", "baby ducks", "webbed feet", "farm pond", "farm animals for kids",
               "farm story for kids", "lamb cartoon", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y=G, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)          # Milo flying
HN = lambda x, y=940, s=.6, f=True: ("penny", "hen", x, y, s, f)
STAGES = {
    "muddoor": [CL(520), MI(900, 600)],
    "hayyard": [CL(560), HN(1260), MI(900, 560)],
    "tallgrass": [CL(560), MI(900, 560)],
    "duckpond": [CL(420), MI(760, 600)],
    "pondside": [CL(400), MI(700, 600)],
    "pond_gold": [CL(400), MI(700, 600)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 600, 1920)
CH = lambda place, w=880, dx=130, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
UPLOOK = lambda at, deg=-14: ("lookat", at, "clover", deg)
TROT = lambda at, dx, d: ("walk", at, "clover", dx, d)

# ---------------------------------------------------------------- the prints, the grass, the ducks
TRAIL = lambda x=430, y=975, n=14, dx=1900, dy=110, s=1.0, pid="tr": prop(pid, lambda q: A.trail(q, n, dx, dy, s), x, y, 1.0)
WEB = lambda x, y, s=1.6, hidden=False, pid="wp": prop(pid, A.webprint, x, y, s, hidden)
HOOF = lambda x, y, s=1.6, hidden=True: prop("hp", A.hoofprint, x, y, s, hidden)
HENP = lambda x, y, s=1.4, hidden=True, pid="hn": prop(pid, A.henprint, x, y, s, hidden)
GRASS = lambda path=False, y=985, k=.62: prop("gr", lambda q: A.tallgrass(q, path, k), 0, y, 1.0)
REEDS = lambda x=1480, y=960, s=1.0: prop("rd", A.reedclump, x, y, s)
RIP = lambda pid, x, y, s=1.0: prop(pid, A.ripples, x, y, s, True)
SPL = lambda x, y, s=1.0: prop("sp", A.splash, x, y, s, True)
FAM_X = (0, 150, 235, 320, 405)              # Mama first, then the four ducklings in a line behind her (they face LEFT, towards the bank)
FAM_IDS = ("mm", "k1", "k2", "k3", "k4")


def FAMILY(x, y, s=.62, walk=False, hidden=False):
    """Mama Duck and the four ducklings in a line, Mama at (x, y)"""
    out = []
    for k, (dx, pid) in enumerate(zip(FAM_X, FAM_IDS)):
        fn = (A.mamaduck_walk_l if walk else A.mamaduck_l) if k == 0 else (A.duckling_walk_l if walk else A.duckling_l)
        out.append(prop(pid, fn, round(x + dx * s / .62), y + (0 if k == 0 else 6), s if k == 0 else s * 1.5, hidden))
    return out


def SWIM(at, dx, d, ids=FAM_IDS, ease="sine.inOut"):
    """the family paddles along in its line (each a little after the one in front), bobbing"""
    out = []
    for k, pid in enumerate(ids):
        out.append(("to", at if isinstance(at, str) else round(at + .12 * k, 2), "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": ease}, "the ducks paddle along in a line" if k == 0 else ""))
    return out


def BOB(at, n=5, ids=FAM_IDS):
    return [("to", at, "#{p}%s-b" % pid, {"y": -6, "duration": .5 + .07 * k, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ducks bob on the water" if k == 0 else "")
            for k, pid in enumerate(ids)]


def WADDLE(at, dx, d, ids=FAM_IDS):
    """the family waddles along on land: each one rocks from foot to foot as it walks"""
    out = SWIM(at, dx, d, ids, "none")
    n = int(d / .22) | 1
    for k, pid in enumerate(ids):
        t = at if isinstance(at, str) else round(at + .12 * k, 2)
        out.append(("to", t, "#{p}%s-b" % pid, {"rotation": 6, "svgOrigin": "0 0", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the ducks waddle" if k == 0 else ""))
    return out


def DBLINK(at, pid="mm"): return ("to", at, "#{p}%s-lids" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .12}, "Mama Duck blinks")
def PREEN(at, pid="mm"): return ("to", at, "#{p}%s-head" % pid, {"rotation": -62, "svgOrigin": "60 -100", "duration": .5, "yoyo": True, "repeat": 3, "repeatDelay": .5, "ease": "sine.inOut"}, "Mama Duck runs her bill over her feathers")
def WFLAP(at, pid="mm", n=3): return ("to", at, "#{p}%s-wing" % pid, {"rotation": -24, "svgOrigin": "-84 -66", "duration": .14, "yoyo": True, "repeat": 2 * n - 1}, "a wing flaps")
def SHOW(at, pid): return ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": .25}, "")
def POP_IN(at, pid, n, step=.7):
    """the footprints appear one by one behind the waddling ducks (hidden from the first frame: a fromTo draws its start state at once)"""
    return [("fromto", round(at + step * k, 2), "#{p}%s-k%d" % (pid, k), {"opacity": 0}, {"opacity": 1, "duration": .15}, "a new footprint") for k in range(n)]  # k=0 is where the ducks start
def RIPPLE(at, pid="rp"):
    return [SHOW(at, pid)] + [("fromto", at, "#{p}%s-r%d" % (pid, k), {"scale": .3, "opacity": 1, "transformOrigin": "50% 50%"}, {"scale": 1.4, "opacity": 0, "duration": 2.2, "delay": .3 * k, "repeat": 1, "ease": "sine.out"}, "ripples spread over the water" if k == 1 else "") for k in (1, 2, 3)]
def SPLASH(at):
    return [SHOW(at, "sp")] + [("fromto", at, "#{p}sp-d%d" % k, {"y": 40, "opacity": 1}, {"y": -40 - 12 * k, "opacity": 0, "duration": .9, "ease": "power2.out"}, "splash!" if k == 0 else "") for k in range(5)]
def SWAY(at, n=5): return ("to", at, "#{p}rd", {"rotation": 3, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the reeds sway")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: E G C G | B D G | C A F A | E G C), checked by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # paddle, paddle, one, two, three, little ducklings, follow me (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 E4:1 G4:1 C5:1", "rest": 1}])     # webbed feet push, and feathers dry, Mama leads them, swimming by (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Paddle, paddle, one, two, three, little ducklings, follow me! Webbed feet push, and feathers dry, Mama leads us, swimming by!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What did the little footprints have between the toes? Skin, or fur?", "right": "SKIN", "wrong": ["FUR"],
     "rev": ("Skin! Ducks have webbed feet.", "WEBBED FEET!")},
    {"q": "Who do the ducklings follow? Their mama, or the hen?", "right": "MAMA", "wrong": ["HEN"],
     "rev": ("Their mama! The ducklings swim right behind her.", "MAMA DUCK!")},
    {"q": "What do webbed feet help a duck do? Swim, or climb trees?", "right": "SWIM", "wrong": ["CLIMB"],
     "rev": ("Swim! They push the water, like paddles.", "PADDLE!")},
    {"q": "What keeps a duck's feathers dry? A special oil, or a towel?", "right": "OIL", "wrong": ["TOWEL"],
     "rev": ("A special oil, from near the duck's tail.", "OIL!")},
    {"q": "How did Clover meet the ducks? By sitting still, or by running fast?", "right": "STILL", "wrong": ["RUNNING"],
     "rev": ("By sitting very still, by the reeds.", "SO STILL!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

DOOR = [CL(360), MI(820, 600)]
PRINTS = [CL(700), MI(1040, 600)]
YARD = [CL(520), HN(1160), MI(860, 560)]
INGRASS = [CL(760), MI(1060, 640)]
BANKS = [CL(380), MI(640, 760)]
SIT = [CL(380), MI(620, 800)]

PX, PY = 1020, 1010            # the print Clover looks at, by the barn
FX_, FY_ = 1420, 930           # Mama Duck on the pond (pondside)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: little webbed footprints in the mud, Clover already trotting to them
    S("muddoor", (980, 860, 1300), "Who is waddling down to the farm pond? Look, Clover! Little footprints in the mud, going all the way down the hill!", q=True, beat="hook", tag="hook: footprints in the mud",
      cam2=(1040, 880, 1140), actors=[CL(300), MI(700, 640)], hide=["milo"], props=[TRAIL()],
      fx=[("face", 0.02, "clover", "wow"), TROT(0.02, 420, 3.0), ("lookat", 0.4, "clover", 14), ("nod", "w:footprints", "clover"), ("lookat", "w:down", "clover", 6)],
      words=[("w:footprints", "FOOTPRINTS!", .72, .26, .7, "sun"), ("w:hill!", "DOWN THE HILL", .72, .4, .55, "pill")]),
    S("muddoor", CH("muddoor", stage=PRINTS), "Footprints! They are so little, and so funny. Who made them? I really want to know!", who="clover", beat="hook", tag="Clover: who made them?",
      actors=PRINTS, hide=["milo"], props=[TRAIL()],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.3, "clover", 14), ("face", "w:funny.", "clover", "happy"), ("lookat", "w:Who", "clover", 0), ("hop", "w:know!", "clover")],
      words=[("w:little,", "SO LITTLE!", .74, .26, .66, "sun"), ("w:Who", "WHO MADE THEM?", .74, .42, .5, "pill")]),
    S("muddoor", MC("muddoor", 820, stage=PRINTS), "I'm Milo the bluebird, and Clover the lamb is my friend. Somebody small walked right past the barn this morning!", beat="hook", tag="hook: Milo",
      cam2=(MC("muddoor", 820, stage=PRINTS)[0], MC("muddoor", 820, stage=PRINTS)[1], 720), actors=PRINTS, hide=["clover"], props=[TRAIL()],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("hop", "w:small", "milo"), ("flap", "w:barn", "milo", 4)],
      words=[("w:Milo", "MILO!", .3, .3, .8, "sun"), ("w:small", "SOMEBODY SMALL", .3, .46, .5, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: the wrong feet: not Clover's hoof, not Penny's thin toes
    S("muddoor", WIDE, "So Clover trots to the very first footprint, and puts her hoof right down beside it. Clip, clop!", trans="iris", beat="goal", tag="Clover puts her hoof beside a print",
      cam2=(1000, 620, 1760), actors=DOOR, props=[TRAIL(), HOOF(PX - 90, PY + 4, 1.0)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, 420, 3.0), ("fly", 0.4, "milo", 1060, 640, 2.8), ("lookat", "w:puts", "clover", 16), ("show", "w:Clip,", "hp"), ("nod", "w:clop!", "clover")],
      words=[("w:Clip,", "CLIP, CLOP!", .36, .26, .6, "sun")]),
    S("muddoor", (PX - 40, PY - 30, 640), "But Clover's hoof print has two round halves. These little prints have three long toes, with skin in between!", beat="obstacle1", tag="the wrong feet: two halves, three toes",
      cam2=(PX - 30, PY - 20, 560), actors=PRINTS, hide=["clover", "milo"], props=[TRAIL(), HOOF(PX - 90, PY + 4, 1.0, False), WEB(PX + 120, PY + 10, 2.0, pid="wb")],
      fx=[("to", "w:halves.", "#{p}hp", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "Clover's hoof print pulses"),
          ("to", "w:toes,", "#{p}wb", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the little print pulses"),
          ("to", "w:skin", "#{p}wb", {"rotation": 6, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:halves.", "TWO HALVES", .26, .3, .55, "pill"), ("w:toes,", "THREE TOES!", .74, .3, .55, "sun")]),
    S("muddoor", CH("muddoor", stage=PRINTS), "They are not my footprints at all. Maybe they belong to Penny the hen! She lives just round the corner.", who="clover", beat="obstacle1", tag="Clover: maybe Penny",
      actors=PRINTS, hide=["milo"], props=[TRAIL()],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.2, "clover", 14), ("lookat", "w:Maybe", "clover", 0), ("face", "w:Penny", "clover", "happy"), ("nod", "w:corner.", "clover")],
      words=[("w:not", "NOT MINE!", .74, .26, .66, "pill"), ("w:Penny", "PENNY?", .74, .42, .7, "sun")]),
    S("hayyard", WIDE, "So off they go to the hay yard. Penny the hen is pecking for seeds, and leaving little footprints of her own.", trans="cut", beat="obstacle1", tag="the hay yard: Penny's footprints",
      cam2=(1000, 620, 1760), actors=[CL(240), HN(1400), MI(600, 560)], props=[HENP(1480, 990, 1.2, pid="h1"), HENP(1330, 1000, 1.2, pid="h2"), HENP(1180, 990, 1.2, pid="h3")],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.1, 300, 2.6), ("fly", 0.3, "milo", 880, 560, 2.4), ("walk", "w:pecking", "penny", -300, 2.4),
          ("show", "w:footprints", "h1"), ("show", "w:own.", "h2"), ("show", "w:own.", "h3")],
      words=[("w:Penny", "PENNY THE HEN", .72, .3, .5, "sun")]),
    S("hayyard", (1180, 960, 640), "But Penny's toes are long and thin, with no skin in between. Her footprints are not the same at all!", beat="obstacle1", tag="Penny's thin toes: not the same",
      cam2=(1180, 970, 560), actors=[CL(240), HN(1440)], hide=["clover", "milo", "penny"], props=[HENP(1060, 990, 1.6, False, "h4"), WEB(1300, 994, 1.3, pid="wb")],
      fx=[("to", "w:thin,", "#{p}h4", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "Penny's print pulses"),
          ("to", "w:same", "#{p}wb", {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the little print pulses")],
      words=[("w:thin,", "THIN TOES", .26, .3, .55, "pill"), ("w:same", "NOT THE SAME!", .74, .3, .5, "sun")]),
    S("hayyard", MC("hayyard", 820, stage=YARD), "Thank you, Penny! Look, Clover, the little prints go on, past the hay, and down the hill. This way!", beat="obstacle1", tag="Milo: the prints go on",
      actors=YARD, hide=["clover"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Penny!", "milo"), ("flap", "w:on,", "milo", 4), ("fly", "w:way!", "milo", 1100, 520, 1.2)],
      words=[("w:hill.", "DOWN THE HILL", .3, .3, .55, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: can't see: the tall grass hides the trail; Milo flies up and sees the bent grass
    S("tallgrass", WIDE, "But on the hill, the grass grows tall and thick, all around Clover's legs. She walks in, and the footprints are gone.", trans="iris", beat="obstacle2", tag="the tall grass",
      cam2=(1000, 620, 1760), actors=[CL(300), MI(700, 560)], props=[GRASS()],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, 460, 4.0), ("fly", 0.4, "milo", 1100, 520, 3.6), ("face", "w:gone.", "clover", "wow"), ("lookat", "w:gone.", "clover", 10)],
      words=[("w:tall,", "SO TALL!", .3, .26, .66, "sun")]),
    S("tallgrass", CH("tallgrass", stage=INGRASS), "Where did they go? The grass is so tall, I can't see the ground. I can't see the footprints!", who="clover", beat="obstacle2", tag="Clover: I can't see",
      actors=INGRASS, hide=["milo"], props=[GRASS()],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.2, "clover", 14), ("lookat", "w:tall,", "clover", -6), ("face", "w:footprints!", "clover", "sad"), ("lookat", "w:footprints!", "clover", 12)],
      words=[("w:go?", "WHERE?", .74, .26, .8, "pill"), ("w:see:1", "CAN'T SEE!", .74, .42, .62, "sun")]),
    S("tallgrass", MC("tallgrass", 820, stage=INGRASS), "I have wings! I can fly up high, and look down. Wait right there, Clover.", beat="obstacle2", tag="Milo: I can fly up",
      cam2=(MC("tallgrass", 820, stage=INGRASS)[0], MC("tallgrass", 820, stage=INGRASS)[1] - 60, 900), actors=INGRASS, hide=["clover"], props=[GRASS()],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:wings!", "milo"), ("flap", "w:fly", "milo", 4), ("fly", "w:look", "milo", 1060, 520, 1.6)],
      words=[("w:wings!", "WINGS!", .3, .3, .8, "sun")]),
    S("tallgrass", (1100, 640, 1900), "From up in the sky, Milo sees a wiggly line, where the grass is bent down. It winds all the way to the pond!", beat="obstacle2", tag="from above: the bent grass",
      cam2=(1240, 660, 1700), actors=[CL(760), MI(900, 480)], props=[GRASS(True)],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", 1100, 460, 2.6), ("fromto", "w:wiggly", "#{p}gr-path", {"opacity": 0}, {"opacity": 1, "duration": .8}, "a wiggly line of bent grass shows"),
          ("to", "w:winds", "#{p}gr-path", {"opacity": .5, "duration": .3, "yoyo": True, "repeat": 3}, "the line glints"), ("fly", "w:pond!", "milo", 1480, 470, 1.6)],
      words=[("w:wiggly", "A WIGGLY LINE!", .3, .3, .55, "sun"), ("w:pond!", "THE POND!", .78, .44, .6, "pill")]),
    S("tallgrass", (1040, 700, 1500), "This way, Clover! Follow my voice, down, down, down the hill!", beat="obstacle2", tag="Milo calls: this way",
      cam2=(1200, 700, 1400), actors=[CL(760), MI(1300, 620)], props=[GRASS(True)],
      fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.2, "clover", -10), ("flap", "w:way,", "milo", 4), TROT("w:Follow", 520, 3.0), ("fly", "w:down,:2", "milo", 1420, 660, 1.8)],
      words=[("w:way,", "THIS WAY!", .3, .26, .66, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: too loud, too late: thump, thump, thump, splash! only ripples
    S("duckpond", WIDE, "So Clover runs down to the pond, as fast as her little legs can go. Thump, thump, thump!", trans="cut", beat="obstacle3", tag="Clover runs to the pond",
      cam2=(1000, 620, 1760), actors=[CL(120), MI(500, 600)], props=[],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.05, 560, 3.6), ("fly", 0.2, "milo", 900, 640, 3.0), ("hop", "w:Thump,:1", "clover"), ("hop", "w:Thump,:2", "clover"), ("hop", "w:thump!", "clover")],
      words=[("w:Thump,:1", "THUMP, THUMP!", .5, .26, .6, "pill")]),
    S("duckpond", (1300, 830, 1100), "But just as she gets there, splash! Somebody slips into the water. And then, there are only ripples.", beat="obstacle3", tag="splash: only ripples",
      cam2=(1300, 820, 980), actors=[CL(560)], hide=["milo"], props=[SPL(1420, 900, 1.0), RIP("rp", 1420, 905, 1.2), RIP("rq", 1180, 912, .9)],
      fx=[*SPLASH("w:splash!"), *RIPPLE("w:water.", "rp"), *RIPPLE("w:ripples.", "rq"), ("face", "w:splash!", "clover", "wow")],
      words=[("w:splash!", "SPLASH!", .3, .26, .8, "sun"), ("w:ripples.", "RIPPLES...", .7, .3, .6, "pill")]),
    S("duckpond", CH("duckpond", stage=[CL(560)]), "Oh! Who was that? Hello? I only wanted to say hello!", who="clover", beat="obstacle3", tag="Clover: who was that?",
      actors=[CL(560)], hide=["milo"], props=[RIP("rp", 1420, 905, 1.2)],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.2, "clover", 12), *RIPPLE(0.3, "rp"), ("hop", "w:Hello?", "clover"), ("face", "w:wanted", "clover", "sad")],
      words=[("w:that?", "WHO WAS THAT?", .74, .26, .5, "pill")]),
    S("duckpond", (1320, 860, 1300), "The ripples get smaller and smaller, until the pond is flat and quiet again. Nobody comes out.", beat="obstacle3", tag="the pond goes flat",
      cam2=(1320, 850, 1160), actors=[], hide=["milo", "clover"], props=[RIP("rp", 1400, 905, 1.0), RIP("rq", 1100, 912, .7)],
      fx=[*RIPPLE(0.2, "rp"), *RIPPLE(2.4, "rq"), ("to", "w:flat", "#{p}rp_w,#{p}rq_w", {"opacity": 0, "duration": 1.4}, "the water goes flat")],
      words=[("w:quiet", "SO QUIET", .5, .3, .6, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: on the bank, a little sad (nobody cries; Milo comes close)
    S("duckpond", (760, 760, 1300), "Clover stops on the bank, and her ears droop low. Milo flies down, and lands right beside her.", beat="low", tag="Clover on the bank, a little sad",
      cam2=(760, 770, 1200), actors=[CL(560), MI(1000, 700)],
      fx=[("face", 0.02, "clover", "sad"), ("lookat", 0.3, "clover", 14), ("fly", "w:flies", "milo", 900, G, 2.0), ("face", "w:lands", "milo", "happy"), ("hop", "w:beside", "milo")],
      words=[("w:droop", "A LITTLE SAD", .3, .26, .55, "pill")]),
    S("duckpond", CH("duckpond", stage=[CL(560), ("milo", "milo", 900, G, .5)]), "Not my hoof prints. Not Penny's. And now, only ripples. Maybe I will never meet them.", who="clover", beat="low", tag="Clover: maybe never",
      actors=[CL(560), ("milo", "milo", 900, G, .5)], hide=["milo"],
      fx=[("face", 0.02, "clover", "sad"), ("lookat", 0.02, "clover", 12), ("nod", "w:Penny's.", "clover"), ("lookat", "w:Maybe", "clover", 18)],
      words=[("w:hoof", "NOT MINE", .74, .24, .5, "pill"), ("w:Penny's.", "NOT PENNY'S", .74, .34, .5, "pill"), ("w:ripples.", "ONLY RIPPLES", .74, .44, .5, "pill")]),
    S("duckpond", (740, 780, 1000), "We came so close, Clover. I'm right here with you. Let's sit together, nice and quiet, for a moment.", beat="low", tag="Milo: right here with you",
      cam2=(740, 790, 900), actors=[CL(560), ("milo", "milo", 900, G, .5)],
      fx=[("face", 0.02, "clover", "sad"), ("face", 0.02, "milo", "happy"), ("hop", "w:here", "milo"), ("lookat", "w:together,", "clover", 4), ("face", "w:quiet,", "clover", "happy"), ("hop", "w:moment.", "milo")],
      words=[("w:here", "RIGHT HERE", .3, .26, .6, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Clover's idea: her thumping was too loud for someone little: sit still by the reeds and wait
    S("duckpond", CH("duckpond", stage=[CL(560), ("milo", "milo", 900, G, .5)]), "Milo! My feet went thump, thump, thump. Maybe that was much too loud, for someone little. This time, I will sit very still, by the reeds, and wait.", who="clover", beat="solution", tag="Clover's idea: sit still and wait",
      actors=[CL(560), ("milo", "milo", 900, G, .5)], hide=["milo"],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.02, "clover", 0), ("hop", "w:thump,:1", "clover"), ("face", "w:little.", "clover", "happy"), ("nod", "w:still,", "clover"), ("lookat", "w:reeds,", "clover", 10), ("nod", "w:wait.", "clover")],
      words=[("w:loud,", "TOO LOUD!", .74, .26, .6, "pill"), ("w:still,", "SIT STILL", .74, .4, .6, "sun")]),
    S("pondside", WIDE, "So Clover tiptoes to the reeds, and sits very still. Milo perches on a reed, as quiet as a feather.", trans="iris", beat="solution", tag="waiting by the reeds",
      cam2=(1000, 620, 1760), actors=[CL(120), MI(400, 600)], props=[REEDS()],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, 260, 3.6), ("fly", 0.4, "milo", 640, 760, 3.4), SWAY("w:sits", 3), ("nod", "w:feather.", "clover")],
      words=[("w:still.", "VERY STILL", .5, .26, .55, "pill"), ("w:feather.", "SHHH...", .5, .4, .7, "sun")]),
    S("pondside", (1320, 860, 1300), "Then the reeds wiggle. And out paddles Mama Duck! One, two, three, four little ducklings swim behind her, in a line!", beat="solution", tag="Mama Duck and the ducklings paddle out",
      cam2=(1280, 860, 1180), actors=[CL(380)], hide=["clover", "milo"], props=[*FAMILY(1400, 930, hidden=True), REEDS(1480, 960)],
      fx=[SWAY(0.1, 3), *[SHOW("w:paddles", i) for i in FAM_IDS], *SWIM("w:paddles", -420, 5.6), *BOB("w:paddles", 6), DBLINK("w:four"), WFLAP("w:line!")],
      words=[("w:Duck!", "MAMA DUCK!", .3, .26, .62, "sun"), ("w:ducklings", "DUCKLINGS!", .3, .4, .6, "pill")]),
    S("pondside", CH("pondside", stage=BANKS), "Ducklings! Little yellow ducklings! Was it you, walking down to the pond this morning?", who="clover", beat="solution", tag="Clover: was it you?",
      actors=BANKS, hide=["milo"], props=[*FAMILY(1160, 930)],
      fx=[("face", 0.02, "clover", "wow"), ("lookat", 0.2, "clover", 12), ("face", "w:yellow", "clover", "happy"), ("nod", "w:you,", "clover"), *BOB(0.1, 5)],
      words=[("w:Ducklings!", "DUCKLINGS!", .74, .26, .62, "sun")]),
    # ------------------------------------------------------------ the facts, as the family paddles about
    S("pondside", (1180, 860, 1100), "Ducklings follow their mother. Where Mama Duck swims, the little ones paddle right along behind her.", beat="fact", tag="fact: ducklings follow their mother",
      cam2=(1100, 860, 1000), actors=BANKS, hide=["clover", "milo"], props=[*FAMILY(1300, 930)],
      fx=[*SWIM(0.2, -200, 3.0), *BOB(0.1, 7), *SWIM("w:paddle", -200, 3.0), DBLINK("w:mother.")],
      words=[("w:follow", "FOLLOW MAMA!", .3, .26, .6, "sun")]),
    S("paper_blue", (960, 560, 1500), "Under the water, their feet push, push, push. Ducks have webbed feet.", beat="fact", tag="fact: webbed feet push the water",
      cam2=(900, 560, 1260), props=[prop("wf", A.webfoot, 700, 560, 1.4), RIP("rp", 1380, 640, 1.4)],
      fx=[("to", "w:push,:1", "#{p}wf-f", {"rotation": -24, "svgOrigin": "0 0", "duration": .45, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the webbed foot paddles"),
          *RIPPLE("w:push,:2", "rp"), ("to", "w:webbed", "#{p}wf", {"scale": 1.08, "transformOrigin": "30% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the foot pulses")],
      words=[("w:webbed", "WEBBED FEET!", .8, .2, .5, "sun")]),
    S("paper_blue", (1000, 560, 1240), "Skin between the toes, spread wide, to push the water like a paddle!", beat="fact", tag="fact: skin between the toes, like a paddle",
      cam2=(1040, 560, 1120), props=[prop("wf", A.webfoot, 700, 560, 1.4)],
      fx=[("to", "w:Skin", "#{p}wf", {"scale": 1.08, "transformOrigin": "30% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the skin between the toes"),
          ("to", "w:spread", "#{p}wf-f", {"scaleY": 1.18, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1}, "the toes spread wide"),
          ("to", "w:paddle!", "#{p}wf-f", {"rotation": -12, "svgOrigin": "0 0", "duration": .45, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the foot paddles")],
      words=[("w:Skin", "SKIN BETWEEN", .8, .22, .45, "pill"), ("w:paddle!", "LIKE A PADDLE", .8, .78, .45, "sun")]),
    S("pondside", MC("pondside", 820, stage=SIT), "Three long toes, with skin in between. Just like the little footprints by the barn!", beat="fact", tag="Milo: just like the footprints",
      actors=SIT, hide=["clover"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:toes,", "milo"), ("face", "w:Just", "milo", "happy"), ("hop", "w:barn!", "milo"), ("flap", "w:footprints", "milo", 4)],
      words=[("w:toes,", "THREE TOES!", .3, .3, .7, "sun")]),
    S("pondside", (FX_ - 40, FY_ - 90, 760), "Now Mama Duck dips her head under the water, and gives a big shake. And the water rolls right off her back!", beat="fact", tag="Mama shakes: the water rolls off",
      cam2=(FX_ - 30, FY_ - 90, 680), actors=BANKS, hide=["clover", "milo"], props=[prop("mm", A.mamaduck, FX_, FY_, .9), prop("dr", A.drops, FX_, FY_, .9, True)],
      fx=[("to", "w:dips", "#{p}mm-head", {"rotation": 50, "svgOrigin": "60 -100", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": .4}, "Mama Duck dips her head"),
          ("to", "w:shake.", "#{p}mm-b", {"rotation": 5, "svgOrigin": "0 -50", "duration": .08, "yoyo": True, "repeat": 9}, "Mama Duck shakes"), SHOW("w:shake.", "dr"),
          *[("to", "w:rolls", "#{p}dr-d%d" % k, {"x": -70 - 10 * k, "y": 110, "opacity": 0, "duration": 1.1, "delay": .15 * k, "ease": "power1.in"}, "the drops roll off" if k == 0 else "") for k in range(4)],
          ("to", 0.3, "#{p}mm-b", {"y": -5, "duration": .6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "")],
      words=[("w:shake.", "SHAKE, SHAKE!", .24, .3, .5, "pill"), ("w:rolls", "ROLLS OFF!", .24, .44, .5, "sun")]),
    S("pondside", (FX_ - 40, FY_ - 90, 760), "Ducks have a special oil, near their tail. They spread it on their feathers with their beak, and it keeps their feathers dry.", beat="fact", tag="fact: the oil keeps the feathers dry",
      cam2=(FX_ - 30, FY_ - 100, 660), actors=BANKS, hide=["clover", "milo"], props=[prop("mm", A.mamaduck, FX_, FY_, .9)],
      fx=[PREEN("w:spread"), ("to", 0.3, "#{p}mm-b", {"y": -5, "duration": .6, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, ""), DBLINK("w:tail."), WFLAP("w:dry.")],
      words=[("w:oil,", "SPECIAL OIL", .24, .3, .5, "sun"), ("w:dry.", "NICE AND DRY!", .24, .44, .5, "pill")]),
    S("pondside", CH("pondside", stage=BANKS), "In the water, but dry on the outside! What a clever coat of feathers.", who="clover", beat="solution", tag="Clover: dry feathers",
      actors=BANKS, hide=["milo"], props=[*FAMILY(1240, 930)],
      fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.2, "clover", 12), ("nod", "w:dry", "clover"), ("hop", "w:clever", "clover"), *BOB(0.1, 6), WFLAP("w:feathers.")],
      words=[("w:dry", "DRY!", .74, .26, .8, "sun")]),
    # ------------------------------------------------------------ the song moment: Clover SAYS the rhyme, then the tune on instruments
    S("pondside", (900, 760, 1500), RHYME, who="clover", beat="solution", tag="the duck rhyme",
      cam2=(920, 770, 1400), actors=SIT, props=[*FAMILY(1300, 940, .55)],
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:three,", "clover"), *SWIM("w:little", -260, 3.0), ("hop", "w:me!", "milo"), ("nod", "w:dry,", "clover"), *BOB(0.1, 9), ("nod", "w:by!", "clover")],
      words=[("w:three,", "ONE, TWO, THREE!", .74, .24, .5, "sun"), ("w:dry,", "PADDLE ALONG!", .74, .38, .5, "pill")]),
    S("pondside", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the duck tune", cam2=(1000, 620, 1760),
      actors=SIT, props=[*FAMILY(1500, 960, .55)],
      fx=[*SWIM(TB(0), -340, 4.6), *SWIM(TB(8), -340, 4.4), *BOB(0.1, 10), ("face", 0.02, "clover", "happy"),
          ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("to", TB(0), "#{p}clover", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Clover bobs to the tune"),
          ("word", TB(0), "PADDLE, PADDLE!", {"x": 1100, "y": 560, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "FOLLOW ME!", .6, .4, .62, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the family waddles up the bank and leaves new footprints: the callback to the morning
    S("pond_gold", WIDE, "When the sun gets low, Mama Duck waddles out of the water, up the muddy bank. And the ducklings follow her, one by one.", trans="iris", beat="ending", tag="the ducks waddle up the bank",
      cam2=(900, 640, 1700), actors=[CL(200), MI(380, 720)], props=[*FAMILY(780, 1000, .55, walk=True), TRAIL(760, 1045, 6, -300, 12, 1.0, "tn")],
      fx=[("face", 0.02, "clover", "happy"), *WADDLE(0.2, -270, 6.4), *POP_IN(1.0, "tn", 6, .9), ("lookat", 0.4, "clover", 12), ("hop", "w:bank.", "clover"), ("fly", "w:follow", "milo", 420, 680, 1.6), ("nod", "w:one:2", "clover")],
      words=[("w:low,", "SUNSET", .5, .24, .6, "sun")]),
    S("pond_gold", (620, 1030, 640), "And look what their feet leave behind. Little footprints, with three toes, and skin in between!", beat="ending", tag="new footprints in the mud",
      cam2=(620, 1030, 560), actors=[CL(200)], hide=["clover", "milo"], props=[TRAIL(760, 1045, 6, -300, 12, 1.0, "tn")],
      fx=[("to", "w:look", "#{p}tn", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the new prints pulse"),
          ("to", "w:toes,", "#{p}tn-k3", {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "one print pulses")],
      words=[("w:footprints,", "FOOTPRINTS!", .3, .3, .6, "sun")]),
    S("pond_gold", CH("pond_gold", stage=[CL(400), MI(700, 720)]), "This morning, I saw these footprints by the barn. Now I know who made them. Mama Duck, and her ducklings!", who="clover", beat="ending", tag="Clover: now I know",
      actors=[CL(400), MI(700, 720)], hide=["milo"],
      fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.2, "clover", 14), ("nod", "w:know", "clover"), ("hop", "w:ducklings!", "clover")],
      words=[("w:know", "NOW I KNOW!", .74, .26, .62, "sun")]),
    S("pond_gold", MC("pond_gold", 820, stage=[CL(400), MI(700, 720)]), "And you met them, because you sat so still, and so quiet, right by the reeds.", beat="ending", tag="Milo: you sat so still",
      actors=[CL(400), MI(700, 720)], hide=["clover"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:met", "milo"), ("flap", "w:still,", "milo", 4), ("hop", "w:reeds.", "milo")],
      words=[("w:still,", "SO STILL!", .3, .3, .66, "pill")]),
    S("pond_gold", CH("pond_gold", stage=[CL(400), MI(700, 720)]), "Goodnight, little ducklings! Tomorrow, I'll tiptoe down, and sit by the reeds again.", who="clover", beat="ending", tag="Clover: goodnight, ducklings",
      actors=[CL(400), MI(700, 720)], hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.2, "clover", 12), ("nod", "w:Goodnight,", "clover"), ("nod", "w:again.", "clover")],
      words=[("w:Goodnight,", "GOODNIGHT!", .74, .26, .66, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our day at the farm pond?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:pond?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("pondside", (1180, 800, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=BANKS, hide=["clover", "milo"],
                  props=[*FAMILY(1360, 930)], fx=[*BOB(0.2, 6), *SWIM(0.4, -200, 5.0), DBLINK(1.6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("pondside", (1180, 860, 1000), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=BANKS, hide=["clover", "milo"],
                  cam2=(1160, 860, 900), props=[*FAMILY(1100, 930)],
                  fx=[*BOB(0.1, 4), WFLAP(0.6)],
                  words=[(f"w:{line.split()[0]}", word, .26, .3, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("pond_gold", WIDE, "What a lovely, splashy day. Thank you, Clover, for sitting so still by the reeds!", beat="ending", tag="goodbye friends",
      cam2=(960, 620, 1760), actors=[CL(400), MI(700, 720)], props=[*FAMILY(1400, 960, .55), REEDS(1880, 960, .9)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:still", "clover"), *BOB(0.1, 6), *SWIM(0.4, -200, 4.0)],
      words=[("w:Thank", "THANK YOU, CLOVER!", .5, .22, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro (za_ep61's push-in and flaps)
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: a trail of webbed footprints in the mud leading to the pond with ripples, Clover looking; 2 words, none of the title's words
THUMBS = {
    "za_ep62": {"place": "muddoor", "cam": (1250, 760, 1300), "actors": [("lamb", 760, 905, .5, False)],
                "props": [(A.thumb_prints, 1300, 860, .9)],
                "words": [("SPLISH, SPLASH!", 980, 190, 150, "sun", -4)]},
}
