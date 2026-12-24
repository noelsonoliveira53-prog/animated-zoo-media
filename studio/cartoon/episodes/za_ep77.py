"""za_ep77 - Milo's Zoo Adventures: "Who Is Standing on Top of the Haystack?" (cartoon adventure, the 3D music-and-sync process: "beat").
Farm week: Clover the lamb, Milo the bluebird and a little goat, a kid (a new drawing, art_za_ep77.goat, no voice: it hops, nods, munches,
wags its tail). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE
AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). Frame one shows the animal itself, big, doing the
odd thing (IMPROVE Dec 20 and 21): the little goat standing on the very top of the haystack, Clover's red ball by its hoof.

The story: Clover is playing with her red ball; it bounces up and lands on the very top of the tall haystack, and she wants it back (goal).
Milo could fly up, but the ball is bigger than he is. SO Clover takes a run and jumps, BUT the haystack is far too tall: obstacle 1 (too
high). SO Milo finds the farmer's ladder, BUT its steps are thin and round and it wobbles: a lamb's hoof cannot hold on, and Clover decides
to stay on the ground: obstacle 2 (the wrong shape for hooves). SO she tries to climb up the side of the hay, BUT the hay is smooth and
slippery and she slides gently back down onto the soft grass: obstacle 3 (too slippery). Low moment by the big tree (a little sad, never
crying). Then clip, clop, hop: in the goats' corner a little goat hops up a big round rock and down and up again. Clover's own idea: goats are
great climbers; maybe a goat can climb her haystack. She asks; the goat nods. Facts as it shows them: each hoof is split in two; a hard edge
all round and a softer pad inside; the edge holds on to bumps, the pad grips, and the goat keeps its balance; goats are great climbers that
love to jump up onto rocks and logs; up the bales it hops to the top and nudges the ball down to Clover; it munches hay (goats eat hay); a
baby goat is called a kid. Clover SAYS the rhyme, then the tune on instruments. Ending at sunset: Clover bounces her ball again, low on the
grass this time, and the kid hops along beside her (the callback). Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost,
crying, trapped or chased: Clover never climbs the ladder (she decides it is not for hooves), and a slide down soft hay onto grass is all.

FACTS, read at the source on Dec 23 2026, about 9:45 PM ET (pages found by a web search and read by the session's page reader, which quoted
them verbatim, each under 125 characters; 11 of the 12 pages loaded; the Wikipedia "Cloven hoof" link redirected and was not read):
 [NZ]   Smithsonian's National Zoo, Goat (stored copy Dec 22 2026): "Goats can climb, run and crawl."; "At the Smithsonian's National Zoo,
        goats eat mixed grass and herbivore feed."; "Goats' eyes have rectangular pupils."
 [OGZ]  Oglebay Good Zoo, Domestic goats: "They enjoy a healthy diet of sweet feed, hay, and foraging throughout the day."; "explore climbing
        structures, and munch on browse like grape, sugar maple, and sweetgum leaves."
 [OAK]  Oakland Zoo, Domestic goat (explore.oaklandzoo.org, stored copy): "Goats can walk up and down steep hills because they are good
        climbers."; "Their hooves are cloven."; "Offspring are kids."; "Here at the Oakland Zoo our goats primarily eat grasshay and alfalfa
        with some grains."
 [OAK2] Oakland Zoo, Domestic Goat (Lamancha, Pygmy & Nigerian Mixes): "In human care they will eat a large diet of hay along with browse,
        or tree clippings."
 [KID]  Kiddle, Domestic goat (stored copy Dec 22 2026): "Domestic goats have split hooves, a long beard on their chin,"; "Young goats are
        called kids."; "They are also very agile and known for their ability to climb and balance in tricky places."
 [HOOF] Kiddle, Hoof: "Animals like sheep, goats, deer, cattle, bison, and pigs have cloven hooves."; "This means their hoof is split into
        two main parts."
 [AZ]   A-Z Animals, "Think Goats Are Clumsy? Watch One Clear a 6-Foot Wall": "they're among the most agile climbers in the animal kingdom.";
        "Goat hooves have a strong and hard outer rim and a soft, rubbery inner padding."; "The outer rim helps dig into cracks and edges
        with a sturdy hold,"; "They have powerful leg muscles, amazing balance, and good depth perception."
 [HH]   Happy Hollow Park & Zoo, Pygmy goat: "Goats are excellent climbers."; "Their specialized hooves help them to keep their balance and
        grip."; "Baby goats are called kids."; "At Happy Hollow, they eat grass hay, timothy hay pellets and grain."
 [BEL]  Belfast Zoo, African pygmy goat: "Pygmy goats are great climbers and love to jump on rocks and logs."; "babies are called kids."
 [EBS]  EBSCO Research Starters, Goats: "Their hoofs are divided in two (cloven)."; "The hoofs have a hard outer layer and a softer inner
        layer that wears away quickly"; "Their splayed hooves aid climbing hills."
 [NGM]  National Geographic, Mountain goat (wild, read for comparison only, nothing said from it).
 Said as facts: goats are great climbers [HH, BEL, OAK, AZ, KID]; a goat's hoof is split in two [OAK, KID, HOOF, EBS]; it has a hard edge
 all round and a softer pad inside [EBS, AZ]; the hard edge holds on to bumps and edges [AZ "dig into cracks and edges with a sturdy hold"];
 the hooves help it grip and keep its balance [HH, AZ, KID]; goats love to jump on rocks and logs [BEL]; goats eat hay [OGZ, OAK, OAK2, HH];
 a baby goat is called a kid [HH, OAK, KID, BEL].
 NOT said (read, left out): rectangular pupils (the pages disagree: Kiddle says "horizontal, slit-shaped"), dewclaws, mountain goats' jumps,
 beards, standing on back legs to reach branches, climbing trees.
 The story's own, said by no page: the ball on the haystack, the farmer's ladder, that the hay is too slippery for a lamb, that this goat
 climbs a haystack. A goat climbing a stack of hay bales is the cartoon's picture; "they love to jump onto rocks and logs" is the fact.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep16                # the lamb's kit points; "farm_gold"
import art_za_ep18                # "bigtree" (read only)
import art_za_ep77 as A           # the goat, the haystack, the ball, the ladder, the hoof board, "haystack", "haystack_gold", "goatyard"
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

G = 950
FARMS = {"haystack", "haystack_gold", "goatyard", "bigtree"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9; za_ep62's helper)"""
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
    band (za_ep62's helper). Feet above the caption band first."""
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


EP = {"id": "za_ep77", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Is Standing on Top of the Haystack?", "thumb_text": "UP HIGH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is standing on top of the haystack? Clover the lamb's red ball bounces up and lands on the very top of the tall "
                      "haystack, and she wants it back. But the haystack is too tall to jump, the farmer's ladder is no place for a lamb's "
                      "hooves, and the hay is too slippery to climb. Then Clover has an idea: who is the best climber on the farm? A gentle farm "
                      "story for ages 2-6 about asking a friend for help, with a little tune and a quiz at the end.\n"
                      "Kids see that goats are great climbers that love to jump up onto rocks and logs, that a goat's hoof is split in two, "
                      "with a hard edge all round and a softer pad inside that help it grip and keep its balance, that goats eat hay, and that "
                      "a baby goat is called a kid.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (Goat); Oglebay Good Zoo (Domestic goats); Oakland Zoo (Domestic "
                      "goat); Happy Hollow Park and Zoo (Pygmy goat); Belfast Zoo (African pygmy goat); EBSCO Research Starters (Goats); "
                      "Kiddle (Domestic goat; Hoof); A-Z Animals (goat climbing)."),
      "tags": ["goat for kids", "baby goat", "goat kid", "goats climbing", "goat hooves", "farm animals for kids", "farm story for kids",
               "lamb cartoon", "haystack", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird",
               "The Animated Zoo"]}

CL = lambda x, y=G, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)          # Milo flying
STAGES = {
    "haystack": [CL(380), MI(820, 470)],
    "haystack_gold": [CL(420), MI(900, 470)],
    "goatyard": [CL(420, 955), MI(760, 470)],
    "bigtree": [CL(620, 960), MI(1100, 470)],
    "paper_blue": [],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920)
CH = lambda place, w=880, dx=130, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words on the right
CHL = lambda place, w=880, stage=None: C(place, "clover", "head", w, -130, 10, stage=stage)                    # Clover facing left: room on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
LOOK = lambda at, a, who="clover": ("lookat", at, who, a)
TROT = lambda at, dx, d: ("walk", at, "clover", dx, d)

# ---------------------------------------------------------------- the haystack, the goat, the ball
TY = round(A.SY + A.TOP[1] * A.SS)                   # 422: the top of the haystack
R2 = round(A.SY + A.STEP2[1] * A.SS)                 # 598: the top of the middle row
R1 = round(A.SY + A.STEP1[1] * A.SS)                 # 774: the top of the bottom row
GS = .5                                              # the little goat, about Clover's size
BALLTOP = (1290, TY)                                 # the ball on the top bale
GTOP = (1130, TY)                                    # the goat on the top bale
HOPS = [(880, R1), (1040, R2), GTOP]                 # up the left side, bale by bale
TOPC = (1200, 370, 1100)                             # close on the top of the haystack
TOPC2 = (1200, 380, 1000)
GT = lambda x, y, s=GS, left=False, hay=False, pid="gt", hidden=False: prop(pid, A.goat(left, hay), x, y, s, hidden)
BL = lambda x, y, s=.6, pid="bl": prop(pid, A.ball, x, y, s)
LAD = lambda x=560, y=G, s=.9: prop("ld", A.ladder, x, y, s)
SLD = lambda x, y, s=1.0: prop("sl", A.slide, x, y, s)
BOARD = lambda: prop("hb", A.hoofboard, 960, 540, 1.0)
BC = (960, 596, 1700)                                # the board, its lower edge clear of the captions (IMPROVE Dec 21)
BX, BY = A.BOULDER_TOP


def HIDE(*ids): return [("fromto", 0.02, "#{p}%s" % q, {"opacity": 0}, {"opacity": 0, "duration": .02}, "") for q in ids]
def SHOW(at, q, d=.2, what=""): return ("to", at, "#{p}%s" % q, {"opacity": 1, "duration": d}, what)
def GONE(at, q, d=.2): return ("to", at, "#{p}%s" % q, {"opacity": 0, "duration": d}, "")
def GHOP(at, x, y, d=.55, pid="gt", what="the goat hops up"):
    return [("to", at, "#{p}%s_w" % pid, {"x": x, "y": y, "duration": d, "ease": "power1.inOut"}, what),
            ("to", at, "#{p}%s-in" % pid, {"y": -170, "duration": d / 2, "yoyo": True, "repeat": 1, "ease": "sine.out"}, "")]
def GWALK(at, x, d, pid="gt", what="the goat trots"):
    return [("to", at, "#{p}%s_w" % pid, {"x": x, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-legf,#{p}%s-legb2" % (pid, pid), {"rotation": 16, "transformOrigin": "50% 0%", "duration": .2, "yoyo": True, "repeat": int(d / .2) | 1, "ease": "sine.inOut"}, ""),
            ("to", at, "#{p}%s-legb,#{p}%s-legf2" % (pid, pid), {"rotation": -16, "transformOrigin": "50% 0%", "duration": .2, "yoyo": True, "repeat": int(d / .2) | 1, "ease": "sine.inOut"}, "")]
def GNOD(at, pid="gt", n=2, what="the goat nods"):
    return ("to", at, "#{p}%s-head" % pid, {"rotation": 12, "svgOrigin": "160 -330", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def GDOWN(at, pid="gt", a=26, d=.5, what="the goat lowers its head"):
    return ("to", at, "#{p}%s-head" % pid, {"rotation": a, "svgOrigin": "160 -330", "duration": d, "ease": "power2.inOut"}, what)
def GUP(at, pid="gt", d=.5): return ("to", at, "#{p}%s-head" % pid, {"rotation": 0, "svgOrigin": "160 -330", "duration": d, "ease": "power2.inOut"}, "")
def GWAG(at, pid="gt", n=6): return ("to", at, "#{p}%s-tail" % pid, {"rotation": 22, "svgOrigin": "-165 -310", "duration": .14, "yoyo": True, "repeat": 2 * n - 1}, "")
def GBLINK(at, pid="gt"): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "the goat blinks")
def GMUNCH(at, n=6, pid="gt"): return ("to", at, "#{p}%s-jaw" % pid, {"y": 8, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the goat munches")
def GBOB(at=0.02, n=7, pid="gt"): return ("to", at, "#{p}%s-in" % pid, {"y": -8, "duration": 60 / 96, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
def SPIN(at, d, pid="bl", r=360): return ("to", at, "#{p}%s-in" % pid, {"rotation": "+=%d" % r, "svgOrigin": "0 -90", "duration": d, "ease": "none"}, "")
def BOUNCE(at, n=3, pid="bl", h=110):
    return ("to", at, "#{p}%s-in" % pid, {"y": -h, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "power1.out"}, "the ball bounces")
def ARC(at, x, y, top, d=1.3, pid="bl", what="the ball flies up"):
    return [("to", at, "#{p}%s_w" % pid, {"x": x, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s_w" % pid, {"y": top, "duration": d * .55, "ease": "power2.out"}, ""),
            ("to", at, "#{p}%s_w" % pid, {"y": y, "duration": d * .45, "ease": "power2.in", "delay": round(d * .55, 2)}, ""), SPIN(at, d, pid, 540)]
def JUMP(at, h=170, d=.42, who="clover", what="Clover jumps"):
    return ("to", at, "#{p}%s" % who, {"y": "-=%d" % h, "duration": d, "yoyo": True, "repeat": 1, "ease": "power2.out"}, what)
def WOBBLE(at, n=5): return ("to", at, "#{p}ld-in", {"rotation": 5, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ladder wobbles")
def POP(at, pid="sl", what="swish"):
    return [("fromto", 0.02, "#{p}%s-in" % pid, {"scale": 0, "svgOrigin": "0 0"}, {"scale": 0, "duration": .02}, ""),
            ("to", at, "#{p}%s-in" % pid, {"scale": 1, "duration": .25, "ease": "back.out(2)"}, what),
            ("to", at, "#{p}%s-in" % pid, {"opacity": 0, "duration": .4, "delay": .6}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C G F C (bar by bar: C E G E | D G B | F A C A | E G C), checked by listen.py before the render.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E4:1 G4:1 E4:1 D5:1 G4:1 B4:1", "rest": 1},      # hop on the rock, and hop on the hay (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 E4:1 G4:1 C5:1", "rest": 1}])     # up to the top, so happy and bold (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Hop on the rock, and hop on the hay! Little goat, climbing up all day. Hard little hooves that grip and hold, up to the top, so happy and bold!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Who climbed all the way up the haystack? A goat, or a cow?", "right": "GOAT", "wrong": ["COW"],
     "rev": ("A goat! A great little climber.", "A GOAT!")},
    {"q": "What is a baby goat called? A kid, or a puppy?", "right": "KID", "wrong": ["PUPPY"],
     "rev": ("A kid! A baby goat is called a kid.", "A KID!")},
    {"q": "What helps a goat hold on when it climbs? Its hooves, or wheels?", "right": "HOOVES", "wrong": ["WHEELS"],
     "rev": ("Its hooves! A hard edge, and a soft pad that grips.", "HOOVES!")},
    {"q": "What did the little goat munch on the top? Hay, or ice cream?", "right": "HAY", "wrong": ["ICE CREAM"],
     "rev": ("Hay! Munch, munch. Goats eat hay.", "HAY!")},
    {"q": "What color was Clover's ball? Red, or blue?", "right": "RED", "wrong": ["BLUE"],
     "rev": ("Red! A bright red ball.", "RED!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

MORN = [CL(380), MI(820, 470)]
RIGHT = [CL(1720, f=True), MI(1560, 390)]            # Clover waiting at the right of the haystack while the goat climbs
YARD = [CL(420, 955), MI(760, 470)]
TREE = [CL(620, 960), MI(1100, 470)]
EVE = [CL(420), MI(900, 470)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the little goat on the very top of the haystack, the red ball by its hoof
    S("haystack", TOPC, "Who is standing on top of the haystack? Way up high, right next to my red ball? Hello, up there!", who="clover", q=True, beat="hook", tag="hook: the goat on top of the haystack",
      cam2=TOPC2, actors=MORN, hide=["clover", "milo"], props=[GT(*GTOP), BL(*BALLTOP)],
      fx=[GBOB(), GWAG(0.3, n=8), GBLINK("w:Way"), GNOD("w:ball?"), GBLINK("w:Hello,"), GWAG("w:there!", n=6)],
      words=[("w:top", "ON TOP!", .22, .55, .7, "sun"), ("w:ball?", "MY BALL!", .82, .3, .6, "pill")]),
    S("haystack", MB("haystack", 820, stage=MORN), "I'm Milo the bluebird. And this morning, that ball was not up there at all. It was down here, with Clover!", beat="hook", tag="hook: Milo",
      actors=MORN, hide=["clover"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("flap", "w:morning,", "milo", 4), ("face", "w:down", "milo", "happy"), ("hop", "w:Clover!", "milo")],
      words=[("w:Milo", "MILO!", .22, .3, .8, "sun"), ("w:down", "DOWN HERE!", .22, .46, .56, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL: the ball lands on the top
    S("haystack", WIDE, "It's a sunny morning on the farm, and Clover is playing with her red ball. Bounce, bounce, and boing! Up it flies, and lands on the very top of the haystack.", trans="iris", beat="goal", tag="the ball lands on the top",
      cam2=(1000, 560, 1800), actors=MORN, props=[BL(560, G)],
      fx=[("face", 0.02, "clover", "happy"), BOUNCE(0.2, 4), ("hop", "w:Bounce,", "clover"), ("hop", "w:bounce,:2", "clover"), ("nod", "w:boing!", "clover"),
          *ARC("w:boing!", BALLTOP[0], BALLTOP[1], 180, 1.5), ("face", "w:lands", "clover", "wow"), LOOK("w:lands", -16), ("fly", "w:very", "milo", 1000, 330, 1.6)],
      words=[("w:Bounce,", "BOUNCE!", .3, .34, .6, "pill"), ("w:boing!", "BOING!", .5, .24, .8, "sun"), ("w:top", "ON TOP!", .82, .5, .56, "pill")]),
    S("haystack", CH("haystack", stage=MORN), "Oh no, my ball! It's way up there, on the very top. I want my ball back, Milo!", who="clover", beat="goal", tag="Clover: I want my ball back",
      actors=MORN, hide=["milo"], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, -16), ("nod", "w:ball!", "clover"), ("face", "w:want", "clover", "happy"), ("hop", "w:Milo!", "clover")],
      words=[("w:up", "WAY UP THERE!", .7, .3, .5, "pill"), ("w:back,", "I WANT IT BACK!", .7, .46, .48, "sun")]),
    S("haystack", (1260, 380, 900), "I can fly up there, Clover. But look, your ball is much bigger than me! A little bird can't carry it down.", beat="goal", tag="Milo: the ball is bigger than me",
      cam2=(1280, 390, 820), actors=[CL(380), MI(1500, 300, .5)], hide=["clover"], props=[BL(*BALLTOP)],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", 1400, 380, 1.4), ("flap", 0.1, "milo", 4), ("face", "w:look,", "milo", "wow"), ("hop", "w:bigger", "milo"),
          ("to", "w:carry", "#{p}bl-in", {"x": -6, "duration": .1, "yoyo": True, "repeat": 3}, "Milo pushes; the ball does not move"), ("face", "w:down.", "milo", "sad")],
      words=[("w:bigger", "SO BIG!", .3, .3, .6, "sun"), ("w:can't", "TOO HEAVY!", .3, .46, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: too high to jump
    S("haystack", (760, 620, 1500), "So Clover takes a run, and jumps as high as she can. Boing! But the haystack is much too tall, and down she comes, onto the soft grass.", trans="iris", beat="obstacle1", tag="Clover jumps; too tall",
      cam2=(800, 640, 1380), actors=[CL(240), MI(820, 470)], hide=["milo"],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.1, 380, 2.2), ("face", "w:Boing!", "clover", "wow"), JUMP("w:Boing!", 190), ("face", "w:tall,", "clover", "sad"), LOOK("w:down", -10)],
      words=[("w:Boing!", "BOING!", .3, .3, .8, "sun"), ("w:tall,", "TOO TALL!", .76, .26, .6, "pill")]),
    S("haystack", CH("haystack", stage=[CL(620), MI(820, 470)]), "Boing, and down again! This haystack is taller than three lambs standing on top of each other. Nobody could jump that high.", who="clover", beat="obstacle1", tag="Clover: nobody could jump that high",
      actors=[CL(620), MI(820, 470)], hide=["milo"], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, -14), ("hop", "w:Boing,", "clover"), ("nod", "w:taller", "clover"), ("face", "w:Nobody", "clover", "sad"), LOOK("w:high.", -18)],
      words=[("w:three", "THREE LAMBS!", .7, .3, .5, "pill"), ("w:jump", "TOO HIGH!", .7, .46, .56, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the ladder: thin round steps, not for hooves
    S("haystack", MB("haystack", 800, stage=[CL(620), MI(420, 420)]), "Clover, look over by the fence! The farmer's ladder. Ladders are for climbing up high.", beat="obstacle2", tag="Milo: the farmer's ladder",
      actors=[CL(620), MI(420, 420)], hide=["clover"], props=[LAD(250, G, .9)],
      fx=[("face", 0.02, "milo", "wow"), ("hop", "w:look", "milo"), ("face", "w:ladder.", "milo", "happy"), ("flap", "w:climbing", "milo", 3), ("hop", "w:high.", "milo")],
      words=[("w:ladder.", "A LADDER!", .7, .3, .6, "sun")]),
    S("haystack", (520, 640, 1100), "So Clover trots to the ladder, and puts one hoof on the first step. But the step is thin and round, and the ladder wobbles. Wibble, wobble!", beat="obstacle2", tag="the ladder wobbles",
      cam2=(540, 650, 1000), actors=[CL(780, f=True), MI(820, 470)], hide=["milo"], props=[LAD(400, G, .9)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.1, -120, 1.4), ("to", "w:hoof", "#{p}clover-fl", {"rotation": -28, "transformOrigin": "50% 0%", "duration": .4, "yoyo": True, "repeat": 3, "repeatDelay": .4}, "Clover lifts one hoof onto the step"),
          ("face", "w:thin", "clover", "wow"), WOBBLE("w:wobbles.", 6), LOOK("w:Wibble,", 8)],
      words=[("w:thin", "THIN AND ROUND", .26, .26, .5, "pill"), ("w:Wibble,", "WIBBLE, WOBBLE!", .74, .26, .56, "sun")]),
    S("haystack", CHL("haystack", stage=[CL(660, f=True)]), "My hoof can't hold on to that skinny step. A ladder is for hands and feet, not for a lamb. I'll stay right here, on the ground.", who="clover", beat="obstacle2", tag="Clover: a ladder is not for a lamb",
      actors=[CL(660, f=True)], props=[LAD(400, G, .9)], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, 10), ("face", "w:hands", "clover", "sad"), ("nod", "w:lamb.", "clover"), TROT("w:stay", 60, .8), ("face", "w:ground.", "clover", "happy")],
      words=[("w:hold", "CAN'T HOLD ON!", .3, .3, .5, "pill"), ("w:ground.", "ON THE GROUND!", .3, .46, .5, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: the hay is too slippery
    S("haystack", (900, 640, 1300), "So Clover tries to climb up the side of the hay. But the hay is smooth and slippery. Her hooves slide, swish, and down she goes, onto the soft grass again.", trans="iris", beat="obstacle3", tag="the hay is too slippery",
      cam2=(920, 650, 1200), actors=[CL(620), MI(820, 470)], hide=["milo"], props=[SLD(760, G - 40, .9)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.1, 60, .8), ("to", "w:climb", "#{p}clover", {"y": "-=130", "rotation": -12, "svgOrigin": "0 0", "duration": .7, "ease": "power1.out"}, "Clover climbs onto the hay"),
          ("face", "w:slippery.", "clover", "wow"), ("to", "w:slide,", "#{p}clover", {"y": "+=130", "rotation": 0, "svgOrigin": "0 0", "duration": 1.4, "ease": "sine.in"}, "she slides gently down"), *POP("w:swish,"), ("face", "w:grass", "clover", "sad")],
      words=[("w:slippery.", "SLIPPERY!", .3, .26, .7, "pill"), ("w:swish,", "SWISH!", .74, .26, .8, "sun")]),
    S("haystack", CH("haystack", stage=[CL(650), MI(820, 470)]), "Swish, and down I slide! The hay is much too slippery for my hooves.", who="clover", beat="obstacle3", tag="Clover: too slippery for my hooves",
      actors=[CL(650), MI(820, 470)], hide=["milo"], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, -8), ("nod", "w:slide!", "clover"), ("face", "w:slippery", "clover", "sad"), LOOK("w:hooves.", 16)],
      words=[("w:slippery", "TOO SLIPPERY!", .7, .3, .5, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad by the big tree (nobody cries; Milo comes close)
    S("bigtree", WIDE, "So Clover walks over to the big tree, and sits down in the shade. From here, her ball is only a little red dot on top of the hay.", trans="iris", beat="low", tag="by the big tree",
      cam2=(880, 580, 1800), actors=[CL(240, 960), MI(2200, 300)], props=[prop("fs", A.stack, 1640, 880, .2), BL(1672, 748, .11)],
      fx=[("face", 0.02, "clover", "sad"), TROT(0.1, 380, 3.6), ("fly", "w:shade.", "milo", 1250, 420, 2.4), ("flap", "w:shade.", "milo", 4), LOOK("w:dot", -14), ("face", "w:dot", "milo", "sad")],
      words=[("w:tree,", "THE BIG TREE", .3, .3, .5, "pill"), ("w:shade.", "SHADY...", .5, .3, .5, "pill"), ("w:dot", "A LITTLE RED DOT", .74, .62, .44, "sun")]),
    S("bigtree", CH("bigtree", stage=TREE), "Too high to jump, the ladder too wobbly, and the hay too slippery. My ball will have to stay up there forever.", who="clover", beat="low", tag="Clover: it will stay up there forever",
      actors=TREE, hide=["milo"], fx=[("face", 0.02, "clover", "sad"), LOOK(0.02, 10), ("nod", "w:jump,", "clover"), LOOK("w:wobbly,", 4), ("nod", "w:slippery.", "clover"), ("face", "w:forever.", "clover", "sad")],
      words=[("w:jump,", "TOO HIGH", .7, .26, .44, "pill"), ("w:wobbly,", "TOO WOBBLY", .7, .38, .44, "pill"), ("w:slippery.", "TOO SLIPPERY", .7, .5, .44, "pill")]),
    S("bigtree", (820, 660, 1200), "Milo flutters down beside her. Don't give up yet, Clover. Listen! Clip, clop, hop! What's that, over by the fence?", beat="low", tag="Milo: listen, clip, clop, hop",
      cam2=(840, 660, 1100), actors=TREE, fx=[("face", 0.02, "clover", "sad"), ("fly", 0.1, "milo", 900, 700, 1.4), ("flap", 0.1, "milo", 3), ("face", "w:Listen!", "milo", "wow"), ("hop", "w:Clip,", "milo"),
                                              ("face", "w:Clip,", "clover", "wow"), LOOK("w:fence?", -6)],
      words=[("w:Clip,", "CLIP, CLOP, HOP!", .3, .26, .56, "sun")]),
    # ------------------------------------------------------------ SOLUTION: a little goat hops up a rock; Clover's own idea
    S("goatyard", WIDE, "Over in the goats' corner, a little goat hops up onto a big round rock. Then down, and up again, as easy as anything!", trans="iris", beat="solution", tag="a little goat hops up a rock",
      cam2=(1100, 600, 1700), actors=YARD, hide=["milo"], props=[GT(BX - 330, 955)],
      fx=[("face", 0.02, "clover", "wow"), GWAG(0.1, n=8), *GHOP("w:hops", BX, BY), ("face", "w:round", "clover", "happy"), GNOD("w:rock.", n=1),
          *GHOP("w:down,", BX + 320, 955, what="it hops down"), *GHOP("w:again,", BX, BY, what="and up again"), LOOK("w:anything!", -8)],
      words=[("w:hops", "HOP!", .36, .3, .7, "sun"), ("w:down,", "DOWN!", .36, .46, .6, "pill"), ("w:again,", "UP AGAIN!", .36, .62, .6, "sun")]),
    S("goatyard", CH("goatyard", stage=YARD), "A goat! Goats are great climbers. Milo, I've got an idea! Maybe a goat can climb my haystack!", who="clover", beat="solution", tag="Clover's idea: a goat can climb it",
      actors=YARD, hide=["milo"], props=[GT(BX, BY)], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, -6), ("face", "w:great", "clover", "happy"), ("nod", "w:climbers.", "clover"), ("hop", "w:idea!", "clover"), ("nod", "w:haystack!", "clover"), GWAG(0.4, n=10)],
      words=[("w:climbers.", "GREAT CLIMBERS!", .72, .3, .44, "sun"), ("w:idea!", "AN IDEA!", .72, .46, .56, "pill")]),
    S("goatyard", (980, 680, 1300), "Hello, little goat! My red ball is stuck on top of the haystack. Could you help me get it down, please?", who="clover", beat="solution", tag="Clover asks the goat",
      cam2=(1000, 680, 1200), actors=[CL(700, 955), MI(760, 470)], hide=["milo"], props=[GT(BX, BY, left=True)],
      fx=[("face", 0.02, "clover", "happy"), LOOK(0.02, -10), ("nod", "w:Hello,", "clover"), GBLINK("w:goat!"), ("lookat", "w:haystack.", "clover", -4), GWAG("w:help", n=6), GNOD("w:please?", n=2, what="the little goat nods yes"), ("hop", "w:please?", "clover")],
      words=[("w:Hello,", "HELLO!", .52, .26, .7, "sun"), ("w:please?", "PLEASE?", .52, .4, .6, "pill")]),
    # ------------------------------------------------------------ the facts, as the goat shows them
    S("goatyard", (BX - 40, 580, 820), "Look at its hooves, Clover. Each little hoof is split in two, like two little toes.", beat="fact", tag="fact: each hoof is split in two",
      cam2=(BX - 30, 585, 760), actors=YARD, hide=["clover", "milo"], props=[GT(BX, BY, s=.62)],
      fx=[GBOB(n=9), GBLINK(0.6), ("to", "w:hooves,", "#{p}gt-legf", {"rotation": -22, "transformOrigin": "50% 0%", "duration": .4, "yoyo": True, "repeat": 3, "repeatDelay": .3}, "the goat lifts a hoof"),
          GWAG("w:split", n=4), GBLINK("w:toes.")],
      words=[("w:hooves,", "HOOVES!", .24, .74, .7, "sun"), ("w:split", "SPLIT IN TWO!", .76, .74, .6, "pill")]),
    S("paper_blue", BC, "Each hoof has a hard edge all the way round, and a softer pad inside. The hard edge holds on to bumps, and the soft pad grips, so the goat keeps its balance.", trans="iris", beat="fact", tag="fact: a hard edge and a soft pad",
      cam2=(960, 592, 1540), props=[BOARD()],
      fx=[("to", "w:edge", "#{p}hb-rim", {"opacity": 1, "duration": .4, "yoyo": True, "repeat": 3}, "the hard edge lights up"), ("to", "w:pad", "#{p}hb-pad", {"opacity": 1, "duration": .4, "yoyo": True, "repeat": 3}, "the soft pad lights up"),
          ("to", "w:bumps,", "#{p}hb-rock", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": 3}, "the hoof on the bumpy rock"), ("to", "w:grips,", "#{p}hb-pad", {"opacity": 1, "duration": .3}, ""),
          ("to", "w:balance.", "#{p}hb-rim", {"opacity": 1, "duration": .3}, "")],
      words=[("w:edge", "HARD EDGE", .52, .3, .46, "sun"), ("w:pad", "SOFT PAD", .52, .62, .46, "pill"), ("w:grips,", "GRIP!", .8, .26, .6, "sun")]),
    S("haystack", WIDE, "So the little goat trots to the haystack, and up it goes! Hop, onto the first bale. Hop, onto the next one. And hop, all the way to the top!", trans="iris", beat="solution", tag="the goat hops up the bales",
      cam2=(1100, 560, 1800), actors=RIGHT, hide=["milo"], props=[BL(*BALLTOP), GT(300, G)],
      fx=[("face", 0.02, "clover", "happy"), *GWALK(0.1, 620, 2.2), GWAG(0.1, n=10), *GHOP("w:Hop,:1", *HOPS[0]), *GHOP("w:Hop,:2", *HOPS[1]), *GHOP("w:hop,", *HOPS[2], what="up to the top"),
          ("face", "w:top!", "clover", "wow"), LOOK("w:top!", 12)],
      words=[("w:Hop,:1", "HOP!", .12, .54, .6, "sun"), ("w:Hop,:2", "HOP!", .12, .42, .6, "sun"), ("w:hop,", "HOP!", .12, .3, .7, "sun")]),
    S("haystack", CHL("haystack", stage=RIGHT), "It isn't slipping at all! Its hooves hold on tight, every single hop.", who="clover", beat="solution", tag="Clover: it isn't slipping",
      actors=RIGHT, hide=["milo"], fx=[("face", 0.02, "clover", "wow"), LOOK(0.02, 12), ("face", "w:slipping", "clover", "happy"), ("hop", "w:tight,", "clover"), ("nod", "w:hop.", "clover")],
      words=[("w:slipping", "NO SLIPPING!", .3, .3, .5, "sun"), ("w:tight,", "HOLD ON TIGHT!", .3, .46, .46, "pill")]),
    S("haystack", (1320, 420, 1250), "Goats are great climbers, Clover. They love to jump up onto rocks and logs, and today, onto a haystack!", beat="fact", tag="fact: goats love to jump on rocks and logs",
      actors=RIGHT, hide=["clover"], props=[GT(*GTOP)], fx=[GWAG(0.2, n=10), GBLINK("w:rocks"), GNOD("w:haystack!", n=1), ("face", 0.02, "milo", "happy"), ("hop", "w:great", "milo"), ("flap", "w:logs,", "milo", 3), ("hop", "w:haystack!", "milo"), GWAG(0.2, n=10)],
      words=[("w:rocks", "ROCKS!", .14, .62, .6, "pill"), ("w:logs,", "LOGS!", .14, .76, .6, "pill"), ("w:haystack!", "A HAYSTACK!", .8, .66, .5, "sun")]),
    S("haystack", TOPC, "On the top, the little goat finds the red ball, and gives it a push with its nose. Down it rolls: bump, bump, bump!", beat="solution", tag="the goat pushes the ball down",
      cam2=(1320, 500, 1400), actors=RIGHT, hide=["milo", "clover"], props=[GT(*GTOP), BL(*BALLTOP)],
      fx=[GWAG(0.1, n=8), GBLINK("w:finds"), *GWALK("w:ball,", GTOP[0] + 40, .5), GDOWN("w:push", a=22, d=.3), GUP("w:nose.", d=.3),
          *ARC("w:Down", 1450, R2, R2 - 80, .6, what="the ball rolls down, bump"), *ARC("w:bump,:1", 1610, R1, R1 - 70, .6, what="bump"), *ARC("w:bump,:2", 1700, G, G - 80, .6, what="bump")],
      words=[("w:push", "PUSH!", .3, .28, .7, "sun"), ("w:bump,:1", "BUMP, BUMP!", .78, .46, .5, "pill")]),
    S("haystack", (1520, 700, 1100), "And it rolls right up to Clover's hooves. My ball! It's back! Thank you, little goat!", who="clover", beat="solution", tag="the ball comes back to Clover",
      cam2=(1540, 700, 1000), actors=RIGHT, hide=["milo"], props=[BL(1260, G)],
      fx=[("face", 0.02, "clover", "wow"), ("to", 0.1, "#{p}bl_w", {"x": 1560, "duration": 1.4, "ease": "power2.out"}, "the ball rolls to Clover"), SPIN(0.1, 1.4, r=-300),
          ("face", "w:ball!", "clover", "happy"), ("hop", "w:back!", "clover"), BOUNCE("w:Thank", 2, h=60), ("nod", "w:goat!", "clover")],
      words=[("w:ball!", "MY BALL!", .26, .3, .7, "sun"), ("w:Thank", "THANK YOU!", .26, .46, .6, "pill")]),
    S("haystack", TOPC, "Then the little goat takes a big mouthful of hay. Munch, munch, munch! Goats eat hay, and this lunch is right under its hooves.", beat="fact", tag="fact: goats eat hay",
      cam2=TOPC2, actors=RIGHT, hide=["milo", "clover"], props=[GT(GTOP[0] + 40, TY, hay=False)],
      fx=[GWAG(0.1, n=6), GDOWN("w:mouthful", a=30, d=.5), GUP("w:Munch,:1", d=.4), SHOW("w:Munch,:1", "gt-hay", .2, "a mouthful of hay"), GMUNCH("w:Munch,:1", 10), GBLINK("w:eat"), GWAG("w:lunch", n=6), GBLINK("w:hooves.")],
      words=[("w:Munch,:1", "MUNCH, MUNCH!", .22, .45, .6, "sun"), ("w:hay,", "HAY!", .78, .3, .7, "pill")]),
    S("haystack", (1350, 420, 1250), "And do you know what a baby goat is called, Clover? A kid! This little goat is a kid.", beat="fact", tag="fact: a baby goat is called a kid",
      actors=RIGHT, hide=["clover"], props=[GT(GTOP[0] + 40, TY, hay=True)], fx=[GMUNCH(0.1, 6), GWAG(0.3, n=8), GBLINK("w:kid!"), GNOD("w:kid.", n=1), ("face", 0.02, "milo", "happy"), ("face", "w:kid!", "milo", "wow"), ("hop", "w:kid!", "milo"), ("flap", "w:little", "milo", 3), ("hop", "w:kid.", "milo")],
      words=[("w:baby", "A BABY GOAT", .2, .62, .5, "pill"), ("w:kid!", "A KID!", .2, .76, .8, "sun")]),
    S("haystack", (1400, 690, 1400), "A kid! Thank you, little kid. You hopped up where no lamb could go!", who="clover", beat="solution", tag="Clover: thank you, little kid",
      cam2=(1420, 690, 1300), actors=RIGHT, hide=["milo"], props=[BL(1560, G), GT(*HOPS[0])],
      fx=[*GHOP(0.1, 1170, G, .5, what="the kid hops down"), ("face", 0.02, "clover", "happy"), ("hop", "w:kid!", "clover"), GNOD("w:Thank", n=1), GWAG(0.2, n=10), ("nod", "w:hopped", "clover"), *GHOP("w:hopped", 1250, G, .5, what="the kid hops"), GBLINK("w:go!")],
      words=[("w:kid!", "A KID!", .3, .26, .7, "sun")]),
    # ------------------------------------------------------------ the rhyme and the tune
    S("haystack", (1000, 560, 1920), RHYME, who="clover", beat="solution", tag="the goat rhyme",
      cam2=(1040, 560, 1880), actors=[CL(1560, f=True), MI(1560, 300)], hide=["milo"], props=[GT(*HOPS[0])],
      fx=[("face", 0.02, "clover", "happy"), GWAG(0.1, n=12), ("nod", "w:Hop", "clover"), *GHOP("w:hay!", *HOPS[1], what="the kid hops on the hay"), ("sway", "w:Little", "clover", 4, 4), GNOD("w:Hard", n=1),
          ("to", "w:grip", "#{p}gt-legf", {"rotation": -22, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 1}, ""), *GHOP("w:top,", *HOPS[2], what="up to the top"), ("hop", "w:bold!", "clover")],
      words=[("w:Hop", "HOP, HOP!", .3, .3, .6, "sun"), ("w:Hard", "HARD LITTLE HOOVES", .36, .76, .5, "pill"), ("w:top,", "TO THE TOP!", .74, .22, .56, "sun")]),
    S("haystack", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the goat tune", cam2=(1060, 560, 1880),
      actors=[CL(1600, f=True), MI(1500, 380)], props=[GT(*GTOP), BL(1440, G)],
      fx=[("face", 0.02, "clover", "happy"), *GHOP(TB(0), *HOPS[1], what="the kid hops down to the tune"), *GHOP(TB(2), *HOPS[0]), *GHOP(TB(4), *HOPS[1]), *GHOP(TB(6), *HOPS[2]),
          *GHOP(TB(8), *HOPS[1]), *GHOP(TB(10), *HOPS[0]), *GHOP(TB(12), *HOPS[1]), *GHOP(TB(14), *HOPS[2]),
          ("bounce", TB(0), "clover", 24, 16), ("hop", TB(4), "milo"), ("hop", TB(8), "milo"), ("hop", TB(12), "milo"), BOUNCE(TB(1), 7, h=40),
          ("word", TB(0), "HOP, HOP, HOP!", {"x": 560, "y": 300, "size": 80, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "UP TO THE TOP!", .3, .3, .8, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the ball again, low on the grass, and a new friend (the callback)
    S("haystack_gold", WIDE, "When the sun gets low, Clover bounces her ball again. But this time she keeps it low, on the grass. Bounce, bounce. And the little kid hops along beside her.", trans="iris", beat="ending", tag="sunset: bounce, bounce, low",
      cam2=(900, 580, 1800), actors=EVE, hide=["milo"], props=[BL(600, G), GT(160, G)],
      fx=[("face", 0.02, "clover", "happy"), BOUNCE(0.2, 3, h=60), TROT("w:low,:2", 260, 3.0), ("to", "w:low,:2", "#{p}bl_w", {"x": 860, "duration": 3.0, "ease": "none"}, "the ball rolls along the grass"),
          SPIN("w:low,:2", 3.0), BOUNCE("w:Bounce,", 2, h=50), *GWALK("w:kid", 420, 2.0), *GHOP("w:hops", 480, G, .5, what="the kid hops along"), GWAG("w:beside", n=6)],
      words=[("w:low,:2", "LOW THIS TIME", .3, .3, .5, "pill"), ("w:Bounce,", "BOUNCE, BOUNCE!", .74, .3, .5, "sun")]),
    S("haystack_gold", CH("haystack_gold", stage=[CL(680), MI(900, 470)]), "This morning, my ball went up the haystack all by itself. Tonight it stays down here, and I've got a new friend to play with.", who="clover", beat="ending", tag="Clover: a new friend to play with",
      actors=[CL(680), MI(900, 470)], hide=["milo"], fx=[("face", 0.02, "clover", "happy"), LOOK(0.02, -12), ("nod", "w:itself.", "clover"), LOOK("w:Tonight", 4), ("hop", "w:friend", "clover"), ("nod", "w:play", "clover")],
      words=[("w:haystack", "UP THE HAY", .7, .26, .5, "pill"), ("w:friend", "A NEW FRIEND!", .7, .44, .5, "sun")]),
    S("haystack_gold", MB("haystack_gold", 820, stage=EVE), "Split hooves, a hard edge, a soft pad, and one big hop after another. Now we know who was standing on top of the haystack!", beat="ending", tag="Milo: now we know",
      actors=EVE, hide=["clover"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Split", "milo"), ("flap", "w:hop", "milo", 3), ("hop", "w:know", "milo")],
      words=[("w:Split", "SPLIT HOOVES", .26, .26, .5, "pill"), ("w:pad,", "A SOFT PAD", .26, .4, .5, "pill"), ("w:know", "NOW WE KNOW!", .26, .56, .5, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our little friend who climbed so high?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:high?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("haystack", (1200, 300, 1400), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=RIGHT, hide=["clover", "milo"],
                  props=[GT(*GTOP), BL(*BALLTOP)], fx=[GBOB(n=13), GWAG(0.8, n=6), GBLINK(1.6), GNOD(3.0, n=1), GBLINK(4.4), GWAG(5.6, n=6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"
    right = options[correct]
    if right == "HOOVES":
        QUIZ.append(S("paper_blue", BC, line, beat="quiz", part=0, tag=tag, props=[BOARD()],
                      fx=[("to", 0.2, "#{p}hb-rim", {"opacity": 1, "duration": .4}, "the hard edge"), ("to", 1.4, "#{p}hb-pad", {"opacity": 1, "duration": .4}, "the soft pad")],
                      words=[(w0, word, .74, .26, .56, "sun")]))
    elif right == "HAY":
        QUIZ.append(S("haystack", TOPC, line, beat="quiz", part=0, tag=tag, cam2=TOPC2, actors=RIGHT, hide=["clover", "milo"], props=[GT(GTOP[0] + 40, TY, hay=True)],
                      fx=[GMUNCH(0.2, 8), GWAG(0.4, n=6), GBLINK(2.0)], words=[(w0, word, .3, .26, .7, "sun")]))
    elif right == "RED":
        QUIZ.append(S("haystack", CHL("haystack", stage=[CL(1720, f=True)]), line, beat="quiz", part=0, tag=tag, actors=[CL(1720, f=True)], props=[BL(1560, G)],
                      fx=[("face", 0.02, "clover", "happy"), BOUNCE(0.3, 3, h=60), ("hop", 1.2, "clover")], words=[(w0, word, .3, .3, .7, "sun")]))
    elif right == "KID":
        QUIZ.append(S("goatyard", (BX - 40, 600, 900), line, beat="quiz", part=0, tag=tag, cam2=(BX - 30, 610, 820), actors=YARD, hide=["clover", "milo"], props=[GT(BX, BY, s=.62)],
                      fx=[GBOB(n=7), GWAG(0.3, n=8), GNOD(1.4, n=1), GBLINK(2.6)], words=[(w0, word, .3, .26, .7, "sun")]))
    else:                                    # GOAT: the kid on the top of the haystack
        QUIZ.append(S("haystack", TOPC, line, beat="quiz", part=0, tag=tag, cam2=TOPC2, actors=RIGHT, hide=["clover", "milo"], props=[GT(*GTOP), BL(*BALLTOP)],
                      fx=[GBOB(n=7), GWAG(0.3, n=8), GNOD(1.2, n=1), GBLINK(2.4)], words=[(w0, word, .3, .26, .7, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("haystack_gold", WIDE, "What a hoppy, climby day on the farm. Thank you, little kid, for climbing so well!", beat="ending", tag="goodbye friends",
      cam2=(900, 580, 1800), actors=[CL(700), MI(1520, 430)], props=[BL(560, G), GT(*GTOP)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:hoppy,", "clover"), GWAG(0.2, n=10), GNOD("w:Thank", n=1), ("nod", "w:well!", "clover"), BOUNCE("w:climby", 2, h=40)],
      words=[("w:Thank", "THANK YOU, KID!", .3, .45, .56, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the little goat on the top of the haystack, the red ball by its hoof; 2 words, none of the title's words
THUMBS = {
    "za_ep77": {"place": "haystack", "cam": (1180, 500, 1200), "actors": [],
                "props": [(A.goat(), 1120, TY, .66), (A.ball, 1300, TY, .62)],
                "words": [("UP", 760, 230, 210, "sun", -6), ("HIGH!", 800, 440, 210, "sun", -6)]},
}
