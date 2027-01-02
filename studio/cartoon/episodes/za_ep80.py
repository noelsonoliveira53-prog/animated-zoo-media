"""za_ep80 - Milo's Zoo Adventures: "Who Is Knocking on the Jungle Tree?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey, Milo the bluebird and a pair of woodpeckers (new drawings, no voice). Told by FLOW (docs/CARTOON_RUN.md "FLOW",
owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick
at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).
Strategy s179884284401: the two story shots after the opening intro stay at the knocking trunk, the red crest and the flying chips big on screen, while
Mango says what she wants; the background (her own old tree) is half a line of Milo's.

The story: knock, knock, knock: wood chips fly and something red jumps out from behind the trunk (the hook). Mango has never had a visitor who knocks and
wants to meet them (goal). BUT when she tiptoes round to one side the knocking moves to the other: obstacle 1 (it keeps moving; all she catches is her own
tail). SO she knocks back, BUT soft fingers only go pat, and the big nut jumps out of her hand and bounces down to the ground: obstacle 2 (her knock is too
quiet). There lies a heap of chips, and more rain down: the knocker is at the very top. SO up she climbs, BUT the top is bare and smooth, nothing to hold:
obstacle 3 (too high to reach); Milo finds only a dark round hole, and the knocking stops. Low moment: her visitor has gone home (a little sad, never
crying). She leans on the old tree, and feels a tiny tap in her fingers: it comes from INSIDE. Her own idea: nobody is knocking to come in, somebody
already lives here, so Mango is the visitor; she knocks softly and waits. Out of the round door pops a woodpecker. Facts as she shows them. "Nobody was
knocking at a door. They were making one!" Rhyme SAID by Mango, tune on instruments. At sunset Mango has a knock-knock joke of her own (callback).
Quiz, goodbye, like-and-subscribe, the main intro.

FACTS, read at the source on Jan 1 2027 about 10:10-10:20 PM ET through the session's page reader (quotes as it returned them):
 [MDC1] Missouri Department of Conservation, Xplor "Head Bangers": "They do so to find food, hammer out holes in which to raise families, and drum
        messages to fellow woodpeckers."; "Woodpeckers can peck 15 to 20 times a second"; "feathers covering their nose holes to keep out sawdust";
        "woodpeckers search for soft wood that is already dead or rotting"
 [MDC2] Missouri Department of Conservation, "Woodpecker Superpowers": "two toes pointing forward and two pointing backward to grip vertical spaces";
        "Their stiff tails will also act like a third leg."
 [TPWD] Texas Parks and Wildlife, Woodpeckers: "Stiff tail feathers act as a prop to brace and steady the bird as it works."; "two point to the front and
        two to the back"; "Bristly feathers around the nostrils help filter out the wood dust"; "eggs are laid on a bed of wood chips"
 [NWF]  National Wildlife Federation blog: "Two toes face forward, and two face backward."; "bristly feathers over their nostrils"; "stiff tail as a prop"
 [WON]  Wonderopolis: "Around 20 pecks per second."; "woodpeckers peck wood to build their homes."
 [BF]   Birdfact, Lineated woodpecker: "Both sexes dig the nest hole, in a dead tree"; "a pointed red crest and a white line running from the face down the
        side of the neck"; the male has a red moustache stripe, the female's moustache and forecrown are black
 [UWI]  University of the West Indies, Dryocopus lineatus (PDF): "the crest, crown and nape are scarlet"; "nest cavities, which have been excavated in
        dead trees"; "non-vocal sounds to communicate, such as drumming in a long roll"; range "from Mexico to Trinidad and other parts of South America"
 [EBS]  EBSCO Research Starters, Woodpeckers: eggs on wood chips at the bottom of the nesting cavity
 Said as facts: two toes point up, two point down, for a tight grip [MDC2, TPWD, NWF]; the stiff tail props her up like a third leg [MDC2, TPWD, NWF];
 up to twenty taps in one second [MDC1, WON]; bristly little feathers over the nose keep the dust out [MDC1, TPWD, NWF]; Mama and Papa both dig the home
 in an old dead tree [BF, UWI]; the eggs lie on a bed of wood chips [TPWD, EBS]; woodpeckers drum to send each other messages [MDC1, UWI].
 NOT said: that a woodpecker slips round the trunk to hide (no page read says it; in the story she only moves), how the head is protected, pecks a day,
 the long tongue, what they eat, the bird's own name ("lineated").
 The story's own: the nut, the tail round the trunk, feeling the taps through the wood, the three eggs in the picture (no number is said).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep80 as A
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", hold=None, **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (za_ep64's helper); hold={"WORD": seconds} ends a word early (za_ep78)."""
    ws = kw.pop("words", ()); c2 = kw.get("cam2"); ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.17, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    s = _kit.S(place, cam, say, words=out, **kw)
    for f in s["fx"]:
        if f[0] == "word" and hold and f[2] in hold: f[3]["hold"] = hold[f[2]]
    return s


EP = {"id": "za_ep80", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Is Knocking on the Jungle Tree?", "thumb_text": "TAP TAP!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is knocking on the jungle tree? Knock, knock, knock! Bits of wood fly, something red pops out from behind the trunk, and Mango the "
                      "spider monkey wants to meet her very first visitor who knocks. But each time she tiptoes round the tree, the knocking moves to the "
                      "other side. Her own fingers are too soft to knock back, and the top of the old tree is too high to reach. Then Mango leans on the "
                      "trunk, and feels a tiny tap from inside! A funny jungle story for ages 2-6 about listening and being a good neighbour, with a "
                      "knock-knock joke, a little tune and a quiz at the end.\n"
                      "Kids see that a woodpecker holds on with two toes up and two toes down, that her stiff tail props her up like a third leg, that she can tap "
                      "up to twenty times in one second, that bristly little feathers keep the dust out of her nose, that Mama and Papa dig their home in an old "
                      "tree, that the eggs lie on a bed of wood chips, and that woodpeckers drum to send each other messages.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nMissouri Department of Conservation (Head Bangers; Woodpecker Superpowers); Texas Parks and Wildlife "
                      "(Woodpeckers); National Wildlife Federation (Woodpecker adaptations); Wonderopolis (Why do woodpeckers peck wood?); Birdfact (Lineated "
                      "woodpecker); University of the West Indies (Dryocopus lineatus); EBSCO Research Starters (Woodpeckers)."),
      "tags": ["woodpecker", "woodpecker for kids", "woodpecker cartoon", "woodpecker facts for kids", "why do woodpeckers peck", "knock knock joke for kids",
               "birds for kids", "jungle animals for kids", "rainforest animals for kids", "spider monkey", "monkey cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930; TL, TR, HX, HY = A.TL, A.TR, A.HX, A.HY
MA = lambda x, y=G, s=.62: ("mango", "monkey", x, y, s)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)                 # Milo flying
MS = lambda x, y=G + 4, s=.5: ("milo", "milo", x, y, s)                         # Milo standing
STAGES = {
    "knocktree": [MA(540), MI(330, 640)],
    "treefoot": [MI(1180, 640)],
    "treetop": [MA(520), MI(250, 600)],
    "treetop_eve": [MA(540), MS(330)],
    "zoo_eve": [MI(1180, 440)],
    "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); C = K.C
MC = lambda place, w=780, dx=140, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)      # Mango's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)
F = lambda at, f, who="mango": ("face", at, who, f)
HOP = lambda at, who="mango", n=1: ("hop", at, who, n)
ARM = lambda at, side, a: ("arm", at, "mango", side, a)
FLY = lambda at, x, y, d=1.0: ("fly", at, "milo", x, y, d)
FLAP = lambda at, n=4: ("flap", at, "milo", n)

# ---------------------------------------------------------------- the woodpeckers, the chips, the nut
HI = lambda s=.95, y=560, pid="hd": prop(pid, A.hider, TR, y, s)                 # the red crest past the trunk's right edge
HL = lambda s=.95, y=560, pid="hl": prop(pid, A.hider_l, TL, y, s)               # past its left edge
CH = lambda x, y, s=1.0, pid="ch": prop(pid, A.chips, x, y, s)
PR = lambda y=690, s=.72, pid="wp": prop(pid, A.pecker_r, TL, y, s)              # Mama on the left edge of the trunk, facing right
PA = lambda y=560, s=.72, pid="pa": prop(pid, A.papa, TR, y, s)                  # Papa on its right edge, facing left
PE = lambda s=.85, pid="pe": prop(pid, A.peeper, HX, HY, s)
BOARD = lambda fn, pid: prop(pid, fn, 960, 540, 1.0)


def CHIPS(at, pid="ch", d=1, n=0, gap=.5, k0=1.0, what="chips of wood fly"):
    """a burst of chips from one point (d: 1 to the right, -1 to the left), n more bursts after it"""
    out = []
    for k in range(8):
        X = d * (70 + k * 42) * k0; up = -(50 + (k * 37) % 110) * k0; dn = (90 + (k * 53) % 200) * k0; r = (k % 2 * 2 - 1) * (160 + 40 * k)
        out.append(("to", at, "#{p}%s-c%d" % (pid, k), {"keyframes": [{"x": 0, "y": 0, "opacity": 1, "rotation": 0, "duration": .01}, {"x": round(X * .5), "y": round(up), "rotation": r * .5, "duration": .36, "ease": "power1.out"},
                                                                    {"x": round(X), "y": round(dn), "rotation": r, "duration": .5, "ease": "power1.in"}, {"opacity": 0, "duration": .12}], "repeat": n, "repeatDelay": gap}, what if k == 0 else ""))
    return out
def KNOCKS(t0, t1, pid="hd", cid="ch", d=1, x=46, every=1.5):
    """three knocks, a rest, three knocks ... from t0 to t1, the chips flying at each round"""
    n = max(0, int((t1 - t0) / every) - 1); out = []
    out.append(("to", t0, "#{p}%s-in" % pid, {"keyframes": [{"x": x, "duration": .11}, {"x": 0, "duration": .11}] * 3 + [{"x": 0, "duration": round(every - .66, 3)}], "repeat": n}, "knock, knock, knock: something red jumps out"))
    return out + (CHIPS(t0, cid, d, n, gap=round(every - .99, 3)) if cid else [])
def AWAY(at, pid="hd", d=.25, what="it is gone"): return ("to", at, "#{p}%s-in" % pid, {"x": -270, "duration": d, "ease": "power2.in"}, what)
def HIDDEN(pid): return ("fromto", 0.01, "#{p}%s_w" % pid, {"opacity": 0}, {"opacity": 0, "duration": .01}, "")
def SHOWN(at, pid, d=.05, what=""): return ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": d}, what)
def PECK(at, n=3, d=.11, pid="wp", x=-24, r=-12, what="tap, tap, tap"): return ("to", at, "#{p}%s-hd" % pid, {"x": x, "rotation": r, "svgOrigin": "96 -170", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def NODW(at, n=1, pid="wp", what="the woodpecker nods"): return ("to", at, "#{p}%s-hd" % pid, {"rotation": 9, "svgOrigin": "120 -170", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def BLK(at, pid="wp"): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "she blinks")
def HOPW(at, n=1, pid="wp", dy=-16): return ("to", at, "#{p}%s-in" % pid, {"y": dy, "duration": .15, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.out"}, "a hop on the trunk")
def POP(at, pid="pe"): return [("fromto", 0.01, "#{p}%s-up" % pid, {"x": 240}, {"x": 240, "duration": .01}, ""), ("to", at, "#{p}%s-up" % pid, {"x": 0, "duration": .45, "ease": "back.out(1.5)"}, "out of the round door pops a head")]
def MTAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 14, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def PAT(at, n=3, a0=-96, a1=-80, d=.2, what="pat, pat, pat"): return ("to", at, "#{p}mango-ar", {"keyframes": [{"rotation": a0, "duration": d}, {"rotation": a1, "duration": d}] * n}, what)
def BUZZ(at, pid="bz", n=5): return [HIDDEN(pid), SHOWN(at, pid, .1), ("fromto", at, "#{p}%s-in" % pid, {"scale": .6, "opacity": 1, "svgOrigin": "0 0"}, {"scale": 1.15, "opacity": .35, "duration": .3, "repeat": n, "ease": "sine.out"}, "a tiny tremble in the wood")]
def REACH(at, k, what="she stretches her long arms"): return [("to", at, "#{p}mango-al", {"scaleY": k, "svgOrigin": "-58 -206", "duration": .4, "ease": "sine.inOut"}, what), ("to", at, "#{p}mango-ar", {"scaleY": k, "svgOrigin": "58 -206", "duration": .4, "ease": "sine.inOut"}, "")]
def LEAN(at, a=6, d=.5, what="she leans on the old tree"): return ("to", at, "#{p}mango", {"rotation": a, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, what)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C F G C (bar by bar: C C C E | F A F | G B D B | C E C): three knocks at the start of it.
REFRAIN = {"bpm": 96, "chords": "C F G C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C4:1 C4:1 C4:1 E4:1 F4:1 A4:1 F4:1", "rest": 1},
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:1 G4:1 C4:1", "rest": 1}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Knock, knock, knock, on the old grey tree! Somebody's busy, and it isn't me! Chip, chip, chip, a door so round, and a bed of wood, soft as the ground!"

BANK = [
    {"q": "Who was knocking on the old tree? A woodpecker, or a teapot?", "right": "WOODPECKER", "wrong": ["TEAPOT"],
     "rev": ("A woodpecker, with a bright red crest!", "WOODPECKER!")},
    {"q": "What props her up while she works? Her stiff tail, or a ladder?", "right": "TAIL", "wrong": ["LADDER"],
     "rev": ("Her stiff, strong tail, like a third leg!", "HER TAIL!")},
    {"q": "What was she making inside the tree? A home, or a sandwich?", "right": "HOME", "wrong": ["SANDWICH"],
     "rev": ("A home! With a round front door.", "A HOME!")},
    {"q": "What is the woodpeckers' bed made of? Wood chips, or jelly?", "right": "CHIPS", "wrong": ["JELLY"],
     "rev": ("Wood chips! A whole heap of them.", "WOOD CHIPS!")},
    {"q": "What keeps the dust out of her nose? Little feathers, or a hat?", "right": "FEATHERS", "wrong": ["HAT"],
     "rev": ("Bristly little feathers. No sneezing!", "FEATHERS!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q); QS.append((_n, _q, _o, _c, _b["rev"]))

KT = [MA(540), MI(330, 640)]
RT = [MA(1460), MI(1680, 620)]                                # Mango on the right of the trunk
TT = [MA(520), MI(250, 600)]                                  # the top branch, left of the trunk
TH = [MA(630), MS(410)]                                       # close to the trunk
TW = [MA(390), MI(190, 590, .5)]                              # a little further off, room for the woodpecker between her and the trunk
EVE = [MA(540), MS(330)]
WD, WD2 = (960, 640, 1700), (960, 650, 1600)
BC, BC2 = (960, 596, 1700), (966, 600, 1640)                  # a picture board

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: knock, knock, knock: chips fly, something red jumps out from behind the trunk
    S("knocktree", (1040, 640, 1300), "Who is knocking on the jungle tree? Knock, knock, knock! Milo, somebody's at the door, and my tree hasn't even got a door!", who="mango", q=True, beat="hook", tag="hook: knock, knock, knock",
      cam2=(1050, 620, 1200), actors=[MA(600), MI(330, 640)], hide=["milo"], props=[HI(1.05, 690), CH(TR + 30, 665, 1.0)],
      fx=[*KNOCKS(0.02, 11.0), F(0.02, "wow"), HOP("w:tree?"), ARM("w:somebody's", "l", 80), ARM("w:hasn't", "l", 0), HOP("w:door!:2"), MTAIL("w:hasn't", 5)],
      words=[("w:knocking", "WHO?", .8, .17, .8, "sun"), ("w:Knock,:1", "KNOCK, KNOCK!", .8, .17, .52, "sun"), ("w:door!:2", "NO DOOR!", .8, .17, .6, "pill")], hold={"WHO?": 1.5, "KNOCK, KNOCK!": 3.2}),
    S("knocktree", MB("knocktree", 820, stage=KT), "I'm Milo the bluebird, and I promise it isn't me! My beak is far too little for such a great big knock.", beat="hook", tag="hook: Milo",
      cam2=MB("knocktree", 740, stage=KT), actors=KT, hide=["mango"], fx=[F(0.02, "wow", "milo"), HOP("w:Milo", "milo"), FLAP("w:promise", 3), ("sway", "w:beak", "milo", 5, 3), HOP("w:big", "milo")],
      words=[("w:Milo", "MILO!", .26, .32, .8, "sun"), ("w:me!", "NOT ME!", .78, .34, .6, "pill"), ("w:big", "A BIG KNOCK!", .78, .5, .46, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
    # ------------------------------------------------------------ GOAL: still at the knocking trunk, the red thing and the chips big on screen (strategy s179884284401)
    S("knocktree", (1060, 630, 1240), "There it goes again! Oh, I've never had a visitor who knocks. I want to meet them, Milo, and say come in!", who="mango", trans="iris", beat="goal", tag="Mango: I want to meet them",
      cam2=(1070, 620, 1140), actors=[MA(640), MI(330, 640)], hide=["milo"], props=[HI(1.05, 690), CH(TR + 30, 665, 1.0)],
      fx=[*KNOCKS(0.02, 9.5), F(0.02, "happy"), HOP("w:again!"), ARM("w:visitor", "l", 75), ARM("w:want", "l", 0), HOP("w:want"), MTAIL("w:meet", 5), ARM("w:come", "l", 95)],
      words=[("w:again!", "AGAIN!", .8, .17, .6, "sun"), ("w:visitor", "A VISITOR!", .8, .17, .52, "pill"), ("w:come", "COME IN!", .8, .17, .6, "sun")], hold={"AGAIN!": 1.7, "A VISITOR!": 2.4}),
    S("knocktree", (1370, 560, 900), "Look at all the bits of wood flying off your old tree! And there, behind the trunk, did you see it? Something red!", beat="goal", tag="Milo: something red",
      cam2=(1350, 555, 800), actors=[MA(600), MI(1620, 600)], hide=["mango"], props=[HI(1.1, 600), CH(TR + 30, 580, .9)],
      fx=[*KNOCKS(0.02, 9.5), F(0.02, "wow", "milo"), FLAP("w:flying", 4), HOP("w:there,", "milo"), FLY("w:trunk,", 1600, 620, .8), HOP("w:red!", "milo")],
      words=[("w:bits", "BITS OF WOOD", .78, .74, .46, "pill"), ("w:red!", "SOMETHING RED!", .78, .74, .46, "sun")], hold={"BITS OF WOOD": 2.6}),
    # ------------------------------------------------------------ OBSTACLE 1: it keeps moving to the other side
    S("knocktree", WD, "So Mango tiptoes round to the right, as quiet as a falling leaf. But now the knocking is on the left!", beat="obstacle1", tag="round to the right, and it is on the left",
      cam2=WD2, actors=[MA(480), MI(310, 560)], props=[HI(.95), CH(TR + 20, 540), HL(.95), CH(TL - 20, 540, pid="cl")],
      fx=[*KNOCKS(0.02, 2.4), HIDDEN("hl"), ("fromto", 0.01, "#{p}hl-in", {"x": -270}, {"x": -270, "duration": .01}, ""), F(0.02, "happy"), ("walk", 0.1, "mango", 980, 4.6), AWAY(3.0), SHOWN("w:But", "hl"),
          ("to", "w:But", "#{p}hl-in", {"x": 0, "duration": .2, "ease": "back.out(2)"}, "up it pops on the left"), ("to", "w:knocking", "#{p}hl-in", {"keyframes": [{"x": 46, "duration": .11}, {"x": 0, "duration": .11}] * 3, "repeat": 1, "repeatDelay": .3}, "knock, knock, knock on the left"),
          *CHIPS("w:knocking", "cl", -1, 1, .2), F("w:left!", "wow"), FLY("w:left!", 310, 500, .6)],
      words=[("w:quiet", "SHHH...", .8, .26, .6, "pill"), ("w:left!", "ON THE LEFT!", .3, .5, .5, "sun")], hold={"SHHH...": 2.2}),
    S("knocktree", WD, "Back she creeps the other way, and back goes the knocking. Left, right, left, right, round and round the tree!", beat="obstacle1", tag="left, right, round and round",
      cam2=WD2, actors=[MA(1460), MI(310, 500)], props=[HI(.95), CH(TR + 20, 540), HL(.95), CH(TL - 20, 540, pid="cl")],
      fx=[("fromto", 0.01, "#{p}hd-in", {"x": -270}, {"x": -270, "duration": .01}, ""), F(0.02, "wow"), ("walk", 0.05, "mango", -930, 3.0), AWAY(1.3, "hl", what="away it goes again"), ("to", "w:knocking.", "#{p}hd-in", {"x": 0, "duration": .2, "ease": "back.out(2)"}, "now it is on the right"), *CHIPS("w:knocking.", "ch", 1),
          AWAY("e:Left,", "hd"), ("walk", "w:Left,", "mango", 930, 1.5), ("to", "w:right,:1", "#{p}hl-in", {"x": 0, "duration": .2, "ease": "back.out(2)"}, "on the left"), *CHIPS("w:right,:1", "cl", -1),
          ("walk", "w:right,:2", "mango", -930, 1.5), AWAY("w:right,:2", "hl"), ("to", "w:round:1", "#{p}hd-in", {"x": 0, "duration": .2, "ease": "back.out(2)"}, "on the right"), *CHIPS("w:round:1", "ch", 1)],
      words=[("w:Left,:1", "LEFT!", .27, .5, .6, "sun"), ("w:right,:1", "RIGHT!", .8, .2, .6, "sun"), ("w:round:1", "ROUND AND ROUND!", .8, .48, .42, "pill")], hold={"LEFT!": 2.4, "RIGHT!": 1.6}),
    S("knocktree", (840, 700, 1060), "Got you! I've caught it, Milo! It's long, and it's furry, and it's... oh. It's my own tail.", who="mango", beat="obstacle1", tag="Mango catches her own tail",
      cam2=(820, 710, 940), actors=[MA(560), MI(330, 640)], hide=["milo"], props=[prop("bd", A.band, 0, 0, 1.0)],
      fx=[("fromto", 0.01, "#{p}mango-tail", {"opacity": 0}, {"opacity": 0, "duration": .01}, ""), F(0.02, "happy"), ARM(0.05, "r", -100), HOP("w:you!"), ("to", "w:long,", "#{p}bd-tip", {"rotation": -10, "svgOrigin": "718 690", "duration": .22, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the tip of the tail wiggles in her hand"), F("w:oh.", "wow"), ("sway", "w:own", "mango", 3, 3)],
      words=[("w:you!", "GOT YOU!", .74, .22, .6, "sun"), ("w:own", "MY TAIL?", .74, .22, .6, "pill")], hold={"GOT YOU!": 2.6}),
    # ------------------------------------------------------------ OBSTACLE 2: her own knock is too quiet
    S("knocktree", MC("knocktree", 800, stage=[MA(600)]), "All right. If I can't catch the knocker, then I'll knock back! That way they'll know I'm home.", who="mango", beat="obstacle2", tag="Mango: I'll knock back",
      actors=[MA(600)], fx=[F(0.02, "happy"), ("sway", "w:catch", "mango", 4, 3), HOP("w:knock:1"), ARM("w:back!", "r", -95), ARM("w:home.", "r", 0), HOP("w:home.")],
      words=[("w:back!", "KNOCK BACK!", .76, .24, .5, "sun")]),
    S("knocktree", (700, 740, 980), "But monkey fingers are soft. Pat, pat, pat. It sounds like a butterfly sitting down on a cushion.", beat="obstacle2", tag="pat, pat, pat: too soft",
      cam2=(700, 745, 880), actors=[MA(630), MI(330, 640)], hide=["milo"],
      fx=[F(0.02, "happy"), ARM(0.05, "r", -84), PAT("w:Pat,", 3, -98, -82, .24), F("w:sounds", "sad"), PAT("w:butterfly", 3, -98, -82, .2), ("sway", "w:cushion.", "mango", 3, 2)],
      words=[("w:Pat,", "PAT, PAT, PAT", .76, .24, .5, "pill"), ("w:butterfly", "TOO SOFT!", .76, .4, .5, "sun")]),
    S("knocktree", (700, 720, 1040), "So she tries a big round nut. Clonk! Much louder! But it hops right out of her hand...", beat="obstacle2", tag="clonk: the nut jumps out of her hand",
      cam2=(690, 740, 960), actors=[MA(600), MI(330, 640)], hide=["milo"], props=[prop("nt", A.nut, 688, 822, .46), CH(712, 800, .6)],
      fx=[F(0.02, "happy"), ARM(0.02, "r", -92), ("to", "w:nut.", "#{p}nt_w", {"x": "+=-10", "y": "+=26", "duration": .3}, "she swings the nut back"), ("to", "w:Clonk!", "#{p}nt_w", {"x": "+=10", "y": "+=-26", "duration": .1, "ease": "power2.in"}, "clonk"), F("w:Clonk!", "wow"), HOP("w:louder!"),
          ("to", "w:hops", "#{p}nt_w", {"keyframes": [{"x": 640, "y": 640, "duration": .35, "ease": "power1.out"}, {"x": 560, "y": 1320, "duration": .75, "ease": "power1.in"}]}, "the nut hops out of her hand and down"), ARM("w:right", "r", -50), ARM("w:right", "l", 60)],
      words=[("w:Clonk!", "CLONK!", .76, .24, .8, "sun"), ("w:hops", "OOPS!", .76, .42, .6, "pill")]),
    S("treefoot", (1240, 620, 1500), "...and boing, boing, boing, down it bounces, all the way to the ground, and straight into a heap of wood chips.", beat="obstacle2", tag="boing: down to the ground, into a heap of chips",
      cam2=(1300, 650, 1380), actors=[MI(1000, 560)], hide=["milo"], props=[prop("nt", A.nut, 1260, -260, .8), prop("hp", A.heap, 1620, 950, 1.0), CH(1620, 890, 1.0)],
      fx=[("to", 0.02, "#{p}nt_w", {"keyframes": [{"x": 1290, "y": 800, "duration": .75, "ease": "power2.in"}, {"x": 1350, "y": 520, "duration": .42, "ease": "power2.out"}, {"x": 1410, "y": 860, "duration": .45, "ease": "power2.in"}, {"x": 1455, "y": 680, "duration": .35, "ease": "power2.out"},
                                                        {"x": 1500, "y": 900, "duration": .35, "ease": "power2.in"}]}, "boing, boing, boing"), ("to", 0.02, "#{p}nt-in", {"rotation": 420, "duration": 2.4, "ease": "none"}, ""),
          ("to", "w:straight", "#{p}nt_w", {"keyframes": [{"x": 1530, "y": 760, "duration": .3, "ease": "power1.out"}, {"x": 1610, "y": 866, "duration": .35, "ease": "power1.in"}]}, "into the heap"), *CHIPS("w:heap", "ch", 1, 0, k0=.7)],
      words=[("w:boing,:1", "BOING!", .78, .24, .7, "sun"), ("w:heap", "WOOD CHIPS!", .76, .28, .5, "pill")], hold={"BOING!": 2.6}),
    S("treefoot", (1380, 620, 1300), "Mango, come and see! The chips are raining down from up there. The knocker must be at the very top!", beat="obstacle2", tag="Milo: it is raining chips",
      cam2=(1370, 590, 1240), actors=[MI(1180, 680)], props=[prop("hp", A.heap, 1620, 950, 1.0), prop("nt", A.nut, 1610, 866, .8), *[prop(f"r{k}", A.chip, 1500 + 46 * k + (k % 2) * 14, 120, .8) for k in range(6)]],
      fx=[F(0.02, "wow", "milo"), HOP("w:see!", "milo"), FLAP("w:raining", 4), FLY("w:top!", 1180, 560, .7),
          *[("fromto", .05 + .27 * k, "#{p}r%d_w" % k, {"y": 80}, {"y": 880, "duration": 1.5, "repeat": 4, "ease": "power1.in"}, "chips rain down" if k == 0 else "") for k in range(6)],
          *[("to", .05, "#{p}r%d-in" % k, {"rotation": 360 * (k % 2 * 2 - 1), "duration": 1.3, "repeat": 6, "ease": "none"}, "") for k in range(6)]],
      words=[("w:raining", "IT'S RAINING CHIPS!", .5, .2, .46, "sun"), ("w:top!", "UP THERE!", .68, .2, .6, "pill")], hold={"IT'S RAINING CHIPS!": 2.4}),
    # ------------------------------------------------------------ OBSTACLE 3: too high, and nothing to hold on to
    S("treetop", (760, 640, 1480), "Up, up, up she climbs, to the very last branch. But above it the old trunk is smooth and bare. There's nothing to hold on to.", trans="iris", beat="obstacle3", tag="up to the last branch: a bare trunk",
      cam2=(780, 560, 1360), actors=[MA(480, 1330), MI(120, 760)], props=[CH(1060, 300, .8)],
      fx=[F(0.02, "happy"), ("to", 0.05, "#{p}mango_w", {"y": G, "duration": 2.0, "ease": "sine.out"}, "up she climbs"), ARM(0.05, "r", -105), ARM(0.7, "l", 105), ARM(1.3, "r", 0), ARM(1.9, "l", 0), FLY(0.1, 250, 520, 2.4), F("w:But", "wow"), *CHIPS("w:above", "ch", 1, 1, .6, k0=.8, what="chips fly out of a round hole high up"), HOP("w:nothing")],
      words=[("w:Up,:1", "UP, UP, UP!", .32, .2, .5, "sun"), ("w:smooth", "TOO SMOOTH", .78, .5, .46, "pill")], hold={"UP, UP, UP!": 2.6}),
    S("treetop", (720, 640, 1200), "If I stretch my arms... and my toes... and even my tail... Nope! It's still too high.", who="mango", beat="obstacle3", tag="Mango stretches: too high",
      cam2=(740, 620, 1110), actors=[("mango", "monkey_up", 640, G, .62), MI(330, 560)], hide=["milo"],
      fx=[F(0.02, "happy"), *REACH("w:arms...", 1.14), ("to", "w:toes...", "#{p}mango", {"y": -26, "duration": .3}, "on the tips of her toes"), ("to", "w:tail...", "#{p}mango-tail", {"rotation": -50, "svgOrigin": "40 -80", "duration": .5}, "up goes her tail"), F("w:Nope!", "sad"), ("to", "w:Nope!", "#{p}mango", {"y": 0, "duration": .2}, "down she comes"), *REACH("w:Nope!", .8, "her arms sink"), ("to", "w:still", "#{p}mango-tail", {"rotation": 0, "svgOrigin": "40 -80", "duration": .4}, "")],
      words=[("w:arms...", "STRETCH!", .3, .24, .55, "sun"), ("w:Nope!", "TOO HIGH!", .3, .24, .55, "pill")], hold={"STRETCH!": 3.0}),
    S("treetop", (820, 440, 980), "Wait there, I'll fly up and look! It's a hole, Mango. A round one, and very, very dark. Hello? Anybody?", beat="obstacle3", tag="Milo looks: a round dark hole",
      cam2=(840, 430, 900), actors=[MA(520), MI(460, 660)], hide=["mango"],
      fx=[F(0.02, "happy", "milo"), FLY(0.1, 690, 500, 1.6), FLAP(0.1, 4), F("w:hole,", "wow", "milo"), HOP("w:round", "milo"), ("sway", "w:dark.", "milo", 5, 3), FLY("w:Hello?", 740, 480, .5), HOP("w:Anybody?", "milo")],
      words=[("w:hole,", "A ROUND HOLE", .67, .76, .46, "sun"), ("w:Hello?", "HELLO?", .67, .76, .6, "pill")], hold={"A ROUND HOLE": 3.0}),
    # ------------------------------------------------------------ LOW MOMENT
    S("treetop", (560, 720, 1280), "Nobody answers. And now the knocking has stopped, too. One last little chip floats down, and lands by Mango's feet.", beat="low", tag="quiet: one last chip floats down",
      cam2=(540, 740, 1160), actors=[MA(560), MS(330)], props=[prop("cp", A.chip, 700, 300, .8)],
      fx=[F(0.02, "sad"), F(0.02, "sad", "milo"), ("fromto", 0.02, "#{p}cp_w", {"opacity": 0}, {"opacity": 0, "duration": .01}, ""), SHOWN("w:One", "cp"), ("to", "w:One", "#{p}cp_w", {"keyframes": [{"x": 610, "y": 520, "duration": .8, "ease": "sine.inOut"}, {"x": 710, "y": 700, "duration": .8, "ease": "sine.inOut"}, {"x": 660, "y": 916, "duration": .9, "ease": "sine.inOut"}]}, "one chip floats down"),
          ("to", "w:One", "#{p}cp-in", {"rotation": 30, "duration": .8, "yoyo": True, "repeat": 2, "ease": "sine.inOut"}, ""), ("sway", "w:stopped,", "milo", 4, 3), LEAN("w:lands", 4, what="she looks down at it")],
      words=[("w:stopped,", "SO QUIET...", .72, .24, .5, "pill")]),
    S("treetop", MC("treetop", 800, stage=TH), "Oh, Milo. They knocked and they knocked, and I never found the door. So my visitor has gone home.", who="mango", beat="low", tag="Mango: my visitor has gone home",
      actors=TH, hide=["milo"], fx=[F(0.02, "sad"), ("sway", "w:knocked,", "mango", 3, 3), ("to", "w:never", "#{p}mango-tail", {"rotation": 26, "svgOrigin": "40 -80", "duration": .8}, "her tail droops"), LEAN("w:gone", 7, .7, "she leans on the tree")],
      words=[("w:visitor", "GONE HOME?", .76, .26, .5, "pill")]),
    S("treetop", (600, 760, 900), "You did try ever so hard. Mango gives the old tree a little hug, and puts her hand on the wood. And then...", beat="low", tag="a hug for the old tree",
      cam2=(630, 770, 760), actors=TH, props=[prop("bz", A.buzz, 742, 800, .5)],
      fx=[F(0.02, "sad"), F(0.02, "happy", "milo"), LEAN(0.02, 4, .2, ""), HOP("w:try", "milo"), ARM("w:hug,", "r", -92), LEAN("w:hug,", 9, .6), *BUZZ("w:then...", n=6), F("w:then...", "wow")],
      words=[("w:hug,", "A HUG", .3, .24, .5, "pill"), ("w:then...", "TAP... TAP...", .76, .24, .5, "sun")]),
    # ------------------------------------------------------------ SOLUTION: it comes from inside
    S("treetop", MC("treetop", 760, stage=TH), "I can feel it! Tap, tap, tap, right in my fingers! It isn't outside the tree, Milo. It's inside!", who="mango", beat="solution", tag="Mango: it's inside the tree",
      actors=TH, hide=["milo"], props=[prop("bz", A.buzz, 742, 800, .5)],
      fx=[F(0.02, "wow"), ARM(0.01, "r", -92), *BUZZ("w:feel", n=14), HOP("w:fingers!"), F("w:inside!", "happy"), HOP("w:inside!"), ARM("w:outside", "l", 80), ARM("w:inside!", "l", 0)],
      words=[("w:Tap,:1", "TAP, TAP, TAP", .76, .22, .46, "pill"), ("w:inside!", "INSIDE!", .76, .22, .65, "sun")], hold={"TAP, TAP, TAP": 2.6}),
    S("treetop", MC("treetop", 820, dx=-60, stage=TH), "So nobody wants to come in. Somebody already lives here! That means I'm the visitor. And what do good visitors do?", who="mango", beat="solution", tag="Mango: I am the visitor",
      cam2=MC("treetop", 740, dx=-50, stage=TH), actors=[MA(630), MI(330, 640)], hide=["milo"],
      fx=[F(0.02, "wow"), ("sway", "w:come", "mango", 3, 3), ARM("w:Somebody", "r", -95), F("w:lives", "happy"), ARM("w:I'm", "r", 0), HOP("w:visitor."), ARM("w:good", "l", 80), MTAIL("w:visitors", 5)],
      words=[("w:lives", "SOMEBODY LIVES HERE!", .3, .22, .35, "pill"), ("w:visitor.", "I'M THE VISITOR!", .27, .4, .44, "sun")], hold={"SOMEBODY LIVES HERE!": 2.0}),
    S("treetop", (720, 690, 1160), "They knock, ever so softly. Tick, tick, tick. And then they fold their hands, and wait.", beat="solution", tag="a soft knock, and wait",
      cam2=(740, 680, 1060), actors=[MA(610), MI(330, 640)], hide=["milo"], props=[prop("cp", A.chip, 704, 806, .7)],
      fx=[F(0.02, "happy"), ARM(0.01, "r", -90), PAT("w:Tick,", 3, -98, -86, .22, "tick, tick, tick, with a little chip"), ("to", "w:Tick,", "#{p}cp_w", {"keyframes": [{"x": "+=10", "duration": .22}, {"x": "+=-10", "duration": .22}] * 3}, ""), ("to", "w:fold", "#{p}cp_w", {"opacity": 0, "duration": .2}, ""), ARM("w:fold", "r", -20), ARM("w:fold", "l", 20), ("to", "w:wait.", "#{p}mango", {"y": -8, "duration": .3, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "she waits on her toes")],
      words=[("w:Tick,", "TICK, TICK, TICK", .3, .24, .46, "pill"), ("w:wait.", "AND WAIT...", .3, .24, .5, "sun")], hold={"TICK, TICK, TICK": 2.2}),
    S("treetop", (900, 400, 860), "And out of the round front door pops a bright red crest, and a long, strong beak. It's a woodpecker!", beat="solution", tag="out pops a woodpecker",
      cam2=(890, 400, 740), actors=TT, hide=["mango", "milo"], props=[PE(.9), CH(900, 440, .7)],
      fx=[*CHIPS(0.15, "ch", -1, 0, k0=.6), *POP("w:out"), BLK("w:bright", "pe"), NODW("w:beak.", 1, "pe"), NODW("w:woodpecker!", 2, "pe"), BLK("w:long,", "pe")],
      words=[("w:pops", "PEEKABOO!", .3, .2, .5, "pill"), ("w:woodpecker!", "A WOODPECKER!", .3, .2, .5, "sun")], hold={"PEEKABOO!": 2.6}),
    S("treetop", (740, 610, 1240), "Hello! I'm Mango, from the branch downstairs. Please, will you show me how you make such a splendid knock?", who="mango", beat="solution", tag="Mango: will you show me",
      cam2=(760, 600, 1140), actors=[MA(560), MI(330, 640)], hide=["milo"], props=[PE(.9)],
      fx=[F(0.02, "happy"), ARM("w:Hello!", "l", 110), HOP("w:Hello!"), ARM("w:branch", "l", 0), BLK("w:Mango,", "pe"), HOP("w:Please,"), ARM("w:show", "r", -70), NODW("w:show", 2, "pe"), ARM("w:knock?", "r", 0), BLK("w:knock?", "pe")],
      words=[("w:Hello!", "HELLO!", .3, .24, .65, "sun"), ("w:Please,", "PLEASE?", .3, .24, .6, "pill")], hold={"HELLO!": 2.8}),
    # ------------------------------------------------------------ FACTS, as she shows them
    S("treetop", (680, 560, 1240), "Out she hops, onto the side of the tree, and down she comes to say good morning. Her very first rule is, hold on tight!", beat="solution", tag="out she hops, onto the trunk",
      cam2=(640, 655, 1020), actors=TW, hide=["milo"], props=[PR(690, .72)],
      fx=[("fromto", 0.01, "#{p}wp_w", {"x": 900, "y": 440}, {"keyframes": [{"x": 760, "y": 380, "duration": .4, "ease": "power1.out"}, {"x": TL, "y": 500, "duration": .35, "ease": "power1.in"}]}, "out she hops"), ("to", "w:down", "#{p}wp_w", {"keyframes": [{"y": 560, "duration": .25}, {"y": 560, "duration": .2}, {"y": 625, "duration": .25}, {"y": 625, "duration": .2}, {"y": 690, "duration": .25}]}, "hop, hop, hop, down the trunk"),
          F(0.02, "wow"), F("w:good", "happy"), NODW("w:morning.", 2), HOP("w:morning."), BLK("w:rule"), HOPW("w:hold", 2)],
      words=[("w:hold", "HOLD ON TIGHT!", .78, .46, .44, "sun")]),
    S("paper_blue", BC, "Two of her toes point up, and two of them point down. That's how she grips the tree, like a clothes peg on a line.", trans="iris", beat="fact", tag="fact: two toes up, two toes down",
      cam2=BC2, props=[BOARD(A.toeboard, "tb")],
      fx=[*[("fromto", at, "#{p}tb-%s" % t, {"scale": .7, "svgOrigin": "0 0"}, {"scale": 1, "duration": .4, "delay": dl, "ease": "back.out(2)"}, w) for t, at, dl, w in (("u0", "w:up,", 0, "two toes stretch up"), ("u1", "w:up,", .12, ""), ("d0", "w:down.", 0, "two toes stretch down"), ("d1", "w:down.", .12, ""))],
          *[("to", "w:grips", "#{p}tb-%s" % t, {"scale": .9, "svgOrigin": "0 0", "duration": .25, "yoyo": True, "repeat": 3}, w) for t, w in (("u0", "the toes grip"), ("u1", ""), ("d0", ""), ("d1", ""))]],
      words=[("w:up,", "2 TOES UP", .26, .3, .46, "sun"), ("w:down.", "2 TOES DOWN", .26, .62, .46, "pill")]),
    S("treetop", (620, 640, 900), "Then she leans back on her tail. It's so stiff and so strong that it props her up, just like a third leg.", beat="fact", tag="fact: the tail props her up",
      cam2=(610, 640, 820), actors=TW, hide=["milo", "mango"], props=[PR(700, .78)],
      fx=[("to", "w:leans", "#{p}wp-in", {"rotation": 5, "svgOrigin": "0 210", "duration": .6, "ease": "sine.inOut"}, "she leans back on her tail"), ("to", "w:stiff", "#{p}wp-tail", {"scale": 1.12, "svgOrigin": "70 40", "duration": .25, "yoyo": True, "repeat": 3}, "the stiff tail"), BLK("w:strong"), NODW("w:third", 2)],
      words=[("w:tail.", "A STIFF TAIL", .2, .42, .46, "sun"), ("w:third", "A THIRD LEG!", .2, .6, .46, "pill")]),
    S("treetop", (620, 640, 900), "And then she taps! Woodpeckers can tap up to twenty times in one single second. That's faster than you can say, woodpecker!", beat="fact", tag="fact: twenty taps in one second",
      cam2=(610, 640, 820), actors=TW, hide=["milo", "mango"], props=[PR(700, .78), CH(730, 524, .6)],
      fx=[PECK("w:taps!", 8, .07, what="tap, tap, tap, tap"), *CHIPS("w:taps!", "ch", 1, 1, .3, k0=.8), PECK("w:twenty", 10, .07), *CHIPS("w:twenty", "ch", 1, 1, .2, k0=.8), BLK("w:faster"), PECK("w:say,", 6, .07), *CHIPS("w:say,", "ch", 1, 0, k0=.8)],
      words=[("w:twenty", "20 TAPS", .2, .4, .65, "sun"), ("w:second.", "IN 1 SECOND!", .2, .58, .46, "pill")]),
    S("treetop", MB("treetop", 800, stage=[MI(250, 600)]), "Ah... ah... achoo! What a lot of dust! Doesn't it tickle your nose?", beat="fact", tag="Milo: achoo, all that dust",
      actors=[MI(250, 600)], props=[CH(440, 520, .4)], fx=[F(0.02, "sad", "milo"), *CHIPS(0.05, "ch", -1, 1, .3, k0=.6), ("to", 0.1, "#{p}milo", {"rotation": -10, "svgOrigin": "0 0", "duration": .8}, "he leans back"), ("to", "w:achoo!", "#{p}milo", {"rotation": 12, "svgOrigin": "0 0", "duration": .12, "yoyo": True, "repeat": 1}, "achoo"), F("w:achoo!", "wow", "milo"), HOP("w:lot", "milo"), ("to", "w:lot", "#{p}milo", {"rotation": 0, "svgOrigin": "0 0", "duration": .3}, ""), FLAP("w:tickle", 3)],
      words=[("w:achoo!", "ACHOO!", .76, .28, .75, "sun")]),
    S("paper_blue", BC, "Not one bit! She has bristly little feathers right over her nose, and they keep the wood dust out.", trans="iris", beat="fact", tag="fact: feathers keep the dust out",
      cam2=BC2, props=[BOARD(A.noseboard, "nb")],
      fx=[BLK("w:bit!", "nb"), ("to", "w:bristly", "#{p}nb-br", {"scaleX": 1.25, "svgOrigin": "82 -246", "duration": .2, "yoyo": True, "repeat": 5}, "the bristly feathers"),
          *[("to", at, "#{p}nb-p%d" % k, {"keyframes": [{"x": -620 + 30 * k, "y": -210 + 50 * k, "opacity": 1, "duration": .01}, {"x": -150 - 12 * k, "y": -20 + 12 * k, "duration": .55, "ease": "none"}, {"x": -420 - 40 * (k % 3), "y": 190 + 40 * (k % 3), "duration": .6, "ease": "power1.in"}, {"opacity": 0, "duration": .15}], "repeat": 1}, "the dust bounces off" if k == 0 else "") for k, at in enumerate(("w:nose,", "e:nose,", "w:keep", "e:keep", "w:dust", "w:out."))]],
      words=[("w:bristly", "BRISTLY FEATHERS", .3, .3, .4, "sun"), ("w:out.", "NO DUST!", .27, .74, .5, "pill")]),
    S("treetop", (1180, 560, 1280), "Then, from the other side of the trunk, comes a long, rolling drum. It's Papa! Drumming is how woodpeckers send each other a message.", beat="fact", tag="fact: drumming is a message",
      cam2=(1190, 540, 1140), actors=TT, hide=["mango", "milo"], props=[PA(560, .8), PE(.85), CH(TR + 10, 400, .8)],
      fx=[("fromto", 0.01, "#{p}pa_w", {"x": 2000, "y": 200}, {"x": 2000, "y": 200, "duration": .01}, ""), ("to", 0.5, "#{p}pa_w", {"x": TR, "y": 560, "duration": .9, "ease": "power2.out"}, "Papa swoops in"), ("fromto", 0.01, "#{p}pe-up", {"x": 240}, {"x": 240, "duration": .01}, ""), PECK("w:rolling", 9, .07, "pa", what="a long rolling drum"), *CHIPS("w:rolling", "ch", -1, 0, k0=.6),
          ("to", "w:Papa!", "#{p}pe-up", {"x": 0, "duration": .4, "ease": "back.out(1.5)"}, "Mama looks out"), NODW("w:Papa!", 2, "pa"), PECK("w:message.", 7, .07, "pa", what="a message"), BLK("w:send", "pe"), NODW("w:message.", 2, "pe")],
      words=[("w:Papa!", "IT'S PAPA!", .8, .22, .5, "sun"), ("w:message.", "A MESSAGE!", .8, .22, .5, "pill")], hold={"IT'S PAPA!": 2.4}),
    S("paper_blue", BC, "And this is what all that knocking was for. Inside the old tree, Mama and Papa dig a deep, cosy room. And the wood chips make a bed for their eggs.", trans="iris", beat="fact", tag="fact: a home inside the old tree",
      cam2=BC2, props=[BOARD(A.homeboard, "hb")],
      fx=[("fromto", 0.01, "#{p}hb-eggs", {"opacity": 0}, {"opacity": 0, "duration": .01}, ""), PECK(0.3, 4, .1, "hbm", what="Mama digs"), PECK("w:Inside", 4, .1, "hbd", what="Papa digs"), PECK("w:dig", 5, .1, "hbm"), PECK("w:dig", 5, .1, "hbd", what=""), BLK("w:cosy", "hbm"), ("to", "w:chips", "#{p}hb-bed", {"y": -12, "duration": .22, "yoyo": True, "repeat": 3}, "the bed of chips"), ("to", "w:eggs.", "#{p}hb-eggs", {"opacity": 1, "duration": .3}, "three eggs in the bed")],
      words=[("w:knocking", "LOOK INSIDE!", .25, .3, .42, "sun"), ("w:Mama", "DIG, DIG, DIG!", .25, .62, .4, "pill"), ("w:room.", "A COSY ROOM", .25, .3, .42, "sun"), ("w:chips", "A BED OF CHIPS", .25, .62, .4, "pill")], hold={"LOOK INSIDE!": 3.4, "DIG, DIG, DIG!": 3.0}),
    S("treetop", (600, 660, 1120), "Oh! So nobody was ever knocking at a door. They were making one!", who="mango", beat="solution", tag="Mango: they were making a door",
      cam2=(610, 655, 1020), actors=TW, hide=["milo"], props=[PR(690, .72)], fx=[F(0.02, "wow"), HOP("w:Oh!"), ("sway", "w:ever", "mango", 4, 3), F("w:making", "happy"), ARM("w:making", "l", 100), HOP("w:one!"), NODW("w:one!", 2)],
      words=[("w:making", "A NEW DOOR!", .8, .46, .48, "sun")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("treetop", (640, 640, 1240), RHYME, who="mango", beat="solution", tag="the knock, knock rhyme",
      cam2=(630, 660, 1120), actors=TW, hide=["milo"], props=[PR(690, .72), CH(716, 540, .7)],
      fx=[F(0.02, "happy"), PECK("w:Knock,:1", 4, .16), ("sway", "w:Knock,:1", "mango", 5, 6), ARM("w:busy,", "r", -70), ARM("w:me!", "r", 0), HOP("w:me!"), PECK("w:Chip,:1", 4, .16), *CHIPS("w:Chip,:1", "ch", 1, 1, .2, k0=.7), ARM("w:round,", "l", 100), ARM("w:round,", "r", -100), NODW("w:bed", 2), ARM("w:soft", "l", 0), ARM("w:soft", "r", 0), HOP("w:ground!")],
      words=[("w:Knock,:1", "KNOCK, KNOCK!", .3, .22, .46, "sun"), ("w:Chip,:1", "CHIP, CHIP!", .3, .22, .46, "pill")], hold={"KNOCK, KNOCK!": 4.4}),
    S("treetop", (900, 600, 1620), who="", sing=SING_PLAY, beat="song", tag="song: the knock, knock tune", cam2=(900, 610, 1520),
      actors=[MA(430), MS(245)], props=[PR(690, .72), PA(560, .72), CH(716, 540, .8), CH(TR + 4, 410, .8, pid="c2")],
      fx=[F(0.02, "happy"), *[PECK(TB(b), 1, .14, w, what="a tap on the beat") for b in (0, 1, 2, 8, 9, 10) for w in ("wp",)], *[PECK(TB(b), 1, .14, "pa", what="Papa taps back") for b in (4, 5, 6, 12, 13, 14)], *CHIPS(TB(2), "ch", 1, 1, 4.0), *CHIPS(TB(6), "c2", -1, 1, 4.0),
          ("sway", TB(0), "mango", 6, 15), ARM(TB(4), "l", 95), ARM(TB(8), "r", -60), ARM(TB(12), "l", 0), ARM(TB(14), "r", 0), *[HOP(TB(b), "milo") for b in (3, 7, 11, 15)],
          ("word", TB(0), "KNOCK, KNOCK!", {"x": 520, "y": 335, "size": 76, "cls": "sun", "hold": 2.2}), ("word", TB(8), "KNOCK AGAIN!", {"x": 520, "y": 335, "size": 76, "cls": "sun", "hold": 2.2})],
      words=[(TB(4), "TAP, TAP!", .91, .44, .46, "pill"), (TB(12), "TAP BACK!", .895, .46, .41, "pill")], hold={"TAP, TAP!": 2.2}),
    # ------------------------------------------------------------ WARM ENDING: a knock-knock joke (callback to the first scene)
    S("treetop_eve", (820, 610, 1560), "When the sky turns gold, the new front door is finished, and the jungle is quiet again. Well... almost quiet.", trans="iris", beat="ending", tag="the sky turns gold",
      cam2=(800, 630, 1420), actors=EVE, props=[PE(.85), PA(620, .7)],
      fx=[F(0.02, "happy"), BLK("w:gold,", "pe"), NODW("w:finished,", 1, "pe"), BLK("w:jungle", "pa"), ("sway", "w:quiet:1", "milo", 4, 3), MTAIL("w:Well...", 5), HOP("w:almost")],
      words=[("w:gold,", "A GOLDEN SKY", .3, .22, .44, "sun"), ("w:almost", "ALMOST...", .3, .22, .5, "pill")], hold={"A GOLDEN SKY": 2.6}),
    S("treetop_eve", MC("treetop_eve", 780, stage=EVE), "Knock, knock, Milo!", who="mango", beat="ending", tag="Mango: knock, knock, Milo",
      actors=EVE, hide=["milo"], fx=[F(0.02, "happy"), ARM(0.1, "r", -95), PAT("w:Knock,", 2, -100, -84, .2, "she knocks on the tree"), HOP("w:Milo!")], words=[("w:Milo!", "KNOCK, KNOCK!", .76, .24, .44, "sun")]),
    S("treetop_eve", MB("treetop_eve", 740, stage=EVE), "Who's there?", beat="ending", tag="Milo: who's there", actors=EVE, hide=["mango"],
      fx=[F(0.02, "wow", "milo"), HOP("w:there?", "milo")], words=[("w:there?", "WHO'S THERE?", .76, .26, .44, "pill")]),
    S("treetop_eve", MC("treetop_eve", 740, stage=EVE), "Wood!", who="mango", beat="ending", tag="Mango: wood", actors=EVE, hide=["milo"],
      fx=[F(0.02, "happy"), HOP("w:Wood!"), MTAIL(0.2, 5)], words=[("w:Wood!", "WOOD!", .76, .26, .7, "sun")]),
    S("treetop_eve", MB("treetop_eve", 700, stage=EVE), "Wood who?", beat="ending", tag="Milo: wood who", actors=EVE, hide=["mango"],
      fx=[F(0.02, "happy", "milo"), ("sway", 0.1, "milo", 6, 3), HOP("w:who?", "milo")], words=[("w:who?", "WOOD WHO?", .76, .26, .5, "pill")]),
    S("treetop_eve", (740, 620, 1300), "Wood you like to be my neighbours, for ever and ever?", who="mango", beat="ending", tag="Mango: wood you like to be my neighbours",
      cam2=(790, 612, 1240), actors=EVE, props=[PE(.85), PA(620, .7), CH(TR + 4, 470, .6)],
      fx=[F(0.02, "happy"), ARM("w:like", "r", -95), HOP("w:neighbours,"), NODW("w:neighbours,", 3, "pe", "yes, yes, nods Mama"), PECK("w:ever", 6, .1, "pa", what="Papa drums yes"), *CHIPS("w:ever", "ch", -1, 0, k0=.6), HOP("w:ever", "milo")],
      words=[("w:neighbours,", "NEIGHBOURS!", .3, .2, .5, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our knocking neighbours?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .25, 1.0, "sun")], fx=[HOP("w:Quiz", "milo"), HOP("w:remember", "milo"), HOP("w:neighbours?", "milo")])]
QA = [MA(460)]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("knocktree", (700, 620, 1440), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=QA,
                  fx=[F(0.02, "happy"), MTAIL(0.6, 5), HOP(2.0), ("sway", 3.0, "mango", 4, 3), MTAIL(4.6, 5), HOP(6.2), MTAIL(7.4, 3), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"; o = options[correct]
    if o in ("HOME", "CHIPS"):
        QUIZ.append(S("paper_blue", BC, line, beat="quiz", part=0, tag=tag, cam2=BC2, props=[BOARD(A.homeboard, "hb")],
                      fx=[PECK(0.3, 4, .1, "hbm", what="Mama digs"), ("to", 1.0, "#{p}hb-bed", {"y": -12, "duration": .22, "yoyo": True, "repeat": 5}, "the bed of chips"), PECK(2.2, 5, .1, "hbd", what="Papa digs")], words=[(w0, word, .25, .3, .5, "sun")]))
    elif o == "FEATHERS":
        QUIZ.append(S("paper_blue", BC, line, beat="quiz", part=0, tag=tag, cam2=BC2, props=[BOARD(A.noseboard, "nb")],
                      fx=[("to", 0.3, "#{p}nb-br", {"scaleX": 1.25, "svgOrigin": "82 -246", "duration": .2, "yoyo": True, "repeat": 9}, "the bristly feathers"), BLK(1.5, "nb"), BLK(2.6, "nb")], words=[(w0, word, .3, .3, .55, "sun")]))
    elif o == "TAIL":
        QUIZ.append(S("treetop", (620, 640, 900), line, beat="quiz", part=0, tag=tag, cam2=(610, 640, 820), props=[PR(700, .78)], actors=[],
                      fx=[("to", 0.2, "#{p}wp-tail", {"scale": 1.12, "svgOrigin": "70 40", "duration": .25, "yoyo": True, "repeat": 7}, "the stiff tail"), BLK(1.2), NODW(2.0, 2)], words=[(w0, word, .2, .42, .6, "sun")]))
    else:
        QUIZ.append(S("treetop", (900, 400, 860), line, beat="quiz", part=0, tag=tag, cam2=(890, 400, 740), actors=[], props=[PE(.9)],
                      fx=[*POP(0.1), BLK(1.2, "pe"), NODW(1.8, 2, "pe"), BLK(3.0, "pe")], words=[(w0, word, .3, .2, .55, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("treetop", (720, 620, 1480), "What a fine, noisy day at the old tree! Thank you, Mango, for listening with your fingers.", beat="ending", tag="goodbye friends",
      cam2=(740, 610, 1360), actors=[MA(560), MS(350)], props=[PE(.85), PA(620, .7)], fx=[F(0.02, "happy"), HOP("w:fine,", "milo"), PECK("w:noisy", 5, .1, "pa", what="Papa taps"), HOP("w:Mango,"), NODW("w:Thank", 2, "pe"), ARM("w:fingers.", "r", -95), MTAIL("w:listening", 5), BLK("w:fingers.", "pe")],
      words=[("w:Thank", "THANK YOU, MANGO!", .32, .2, .42, "sun")]),
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[F(0.02, "happy", "milo"), HOP("w:Thank", "milo"), FLAP("w:like", 4), HOP("w:subscribe,", "milo"), FLAP("w:supporting", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun"), ("w:like:2", "LIKE!", .8, .2, .8, "sun")][:1]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
]

# thumbnail (thumb.py): one object: the woodpecker on the trunk, chips flying; 2 words, none of the title's words
THUMBS = {
    "za_ep80": {"place": "treetop", "cam": (1360, 420, 1000), "actors": [],
                "props": [(A.thumb_bird, TR, 645, 1.2)],
                "words": [("TAP", 1600, 330, 230, "sun", -5), ("TAP!", 1610, 560, 230, "sun", -5)]},
}
