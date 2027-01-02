"""zc_ep49: "How Does a Tree Frog Stick to Leaves?" - a cartoon fact lesson (2D, Jungle week: Mango the spider monkey and Fern the tree frog),
told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside
it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact
lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one rainy day and its night in the jungle. Cold open on the promise: a little frog hanging under a wet, wobbly leaf in the rain.
Milo says his name, the main intro. Part 1 (the rainy morning): Mango wants a dry spot; under a big flat leaf they find a tree frog asleep,
hanging under it with her eyes closed and her legs tucked in; many tree frogs sleep in the daytime and wake at night; a raindrop wobbles the
leaf, the frog stays on, wakes up: Fern; "it's all in my toes", come up my tree. Part 2 (the climb): the bark is wet and slippery; Fern climbs
straight up; Mango slides back down onto the soft leaves (giggles, nobody hurt); the toe-pad board: a round pad on every toe, sticky, a thin
wet layer that helps them stick to almost anything, even wet, slippery leaves; Fern hangs upside down under a branch; Mango finds her own way
up the dry side. Part 3 (the top, the evening, the night): the rain stops; Fern sleeps the day away on her leaf; the sun goes down, Fern wakes,
she is hungry for bugs; night; a moth flutters past; zip, her long sticky tongue catches it; callback: like this morning, Fern holds on under
a leaf, upside down, for her busy night. Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Fern speaks with Hazel's voice setting (af_sky, used in za_ep40 and later), Mango with her own (af_bella, za_ep54). Nobody is hurt, lost,
scared or alone: Mango's slide down the wet bark ends on soft leaves with a giggle.

FACTS, read at the source on Dec 16 2026, about 2:30-2:40 AM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters):
 [AMNH] American Museum of Natural History, Sticky Fingers: "The toe pads of most tree frogs are covered with tubular cells standing on
        end."; "Mucus on the tips of the bristles allows them to stick to almost anything."; "Most tree frogs can climb straight up trees,
        cling to the undersides of leaves".
 [SNE]  Science News Explores, Not Slippery When Wet: "it still must allow the frog to climb wet, slippery leaves"; "allowing the frog to
        cling more tightly or even hang upside down."
 [BIO]  University of Michigan BioKIDS, Hylidae: "At the end of each claw-shaped toe is a pad that helps them stick on branches."
 [SDZ]  San Diego Zoo Wildlife Alliance, Legendary Leapers: "Tree frogs, like the splendid ..., milk, and White's, have disc-shaped toe pads
        that are sticky, providing good traction for climbing."
 [SFZ]  San Francisco Zoo, Red-eyed tree frog: "with sticky toes that let them climb on smooth surfaces."; "This multi-colored nocturnal
        rainforest frog"; "They feed predominately on crickets, moths, flies and grasshoppers".
 [NZ]   Smithsonian's National Zoo, New at the Zoo: Red-Eyed Tree Frogs: "Because they are nocturnal, they sleep during the day and become
        active at night."; (photo caption) "Its limbs are tucked under its body making it appear flat"; "especially insects."
 [RA]   Rainforest Alliance, Red-Eyed Tree Frog: "have cup-like footpads that enable them to spend their days clinging to leaves";
        "Red-eyed tree frogs are carnivores, feeding mostly on insects."
 [NG]   National Geographic, Red-Eyed Tree Frog: "These iconic rain-forest amphibians sleep by day stuck to leaf-bottoms with their eyes
        closed and body markings covered."; "ambush crickets, flies, and moths with their long, sticky tongues."
 Said as: tree frogs have a round, sticky pad at the end of each toe that helps them climb [BIO, SDZ, SFZ, AMNH]; the pads are covered with a
 thin, wet layer that helps them stick to almost anything, even wet, slippery leaves [AMNH, SNE]; they can climb straight up a tree, hold on
 under a leaf and even hang upside down [AMNH, SNE]; many tree frogs sleep in the daytime and wake up at night [NZ, NG, SFZ, RA]; asleep
 on a leaf with the eyes closed and the legs tucked in close [NG, NZ]; they eat bugs: insects such as moths [SFZ, NZ, RA, NG]; a long,
 sticky tongue catches a moth [NG].
 Read but NOT said: the tubular cells, bristles and channels inside the pads, "suction cups", the red eyes that startle a predator, jumping,
 what kind of tree frog Fern is (she is art_zc_ep08's green tree frog as drawn), smaller frogs as food.
 Not facts, said as what happens in THIS story: the rainy morning, the big flat leaf as an umbrella, Mango's slide down the wet bark (a story
 moment about a wet trunk, not a claim about monkeys), Mango climbing the dry side, Fern's favourite leaf, Milo yawning.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep08, art_za_ep32, art_zc_ep06, art_za_ep03 as R3     # the frog drawing and "understory"; "mangotree"; "canopy_eve"; rain (read only)
import art_zc_ep49 as A                                              # Fern's kinds, the toe board, tongue, moth, "canopy_night"
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
    camera and never above .3 of the 9:16 height, under the two-line title band)."""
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


FERN_VOICE = {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}
EP = {"id": "zc_ep49", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95},
               "fern": FERN_VOICE},
      "title": "How Does a Tree Frog Stick to Leaves?", "thumb_text": "GRIP!", "series": "Animal Facts with Milo",
      "description": ("How does a tree frog stick to leaves? A little frog holds on under a wet, wobbly leaf in the pouring rain... how does she "
                      "do it? Spend one rainy day and night in the jungle with Milo the bluebird, Mango the spider monkey and Fern the tree "
                      "frog: a gentle animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a tree frog has a round, sticky pad at the end of each toe that helps it climb; that the pads are covered "
                      "with a thin, wet layer that helps them stick to almost anything, even wet, slippery leaves, so a tree frog can climb "
                      "straight up a tree and even hang upside down; that many tree frogs sleep in the daytime, stuck on a leaf with their eyes "
                      "closed, and wake up at night; and that they eat bugs, catching a moth with a long, sticky tongue.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAmerican Museum of Natural History (Sticky Fingers); Science News Explores (Not Slippery When "
                      "Wet); University of Michigan BioKIDS (Tree frogs, Hylidae); San Diego Zoo Wildlife Alliance (Legendary Leapers); San "
                      "Francisco Zoo (Red-eyed tree frog); Smithsonian's National Zoo (New at the Zoo: Red-Eyed Tree Frogs); Rainforest "
                      "Alliance (Red-eyed tree frog); National Geographic (Red-eyed tree frog)."),
      "tags": ["how does a tree frog stick to leaves", "tree frog for kids", "tree frog facts for kids", "sticky toe pads", "frogs for kids",
               "rainforest animals for kids", "jungle animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Mango the spider monkey", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (every shot names its own: Fern changes kind as she sits, sleeps,
# hangs and climbs; her actor id is always "fern" so her voice moves her mouth)
GU = 1040                     # the understory: Mango's feet (the near leaves cover the ground from about 1060)
GJ = 930                      # mangotree's ground
LEAF = (1060, 690)            # under the understory's big flat leaf (its top at y 640, x 820-1300): where Fern's toes hold on
BR = 418                      # canopy's branch top (art2.bg_canopy: y 400-410 in the middle)
FE = lambda kind, x, y, s=.45: ("fern", kind, x, y, s, False)
MA = lambda x, y=GU, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)
U_ALL = [MA(560), FE("fern_hang_sleep", *LEAF), MI(1480, 470)]
U_UNDER = [MA(800), FE("fern_hang_sleep", *LEAF), MI(1420, 470)]
U_AWAKE = [MA(800), FE("fern_hang", *LEAF), MI(1420, 470)]
T_ALL = [MA(1180, GJ), FE("fern", 1520, GJ), MI(720, 420)]
T_UP = [MA(1180, GJ), FE("fern_climb", 1530, 560), MI(720, 420)]
T_HANG = [MA(1180, GJ), FE("fern_hang", 1260, 258), MI(720, 420)]
C_ALL = [MA(640, BR, .55), FE("fern", 1060, BR), MI(1340, 260)]
C_SLEEP = [MA(640, BR, .55), FE("fern_sleep", 1060, BR), MI(1340, 260)]
N_ALL = [MA(640, BR, .55), FE("fern", 1060, BR), MI(1340, 260)]
N_HANG = [MA(640, BR, .55), FE("fern_hang", 1060, 468), MI(1340, 260)]
STAGES = {
    "understory": U_ALL, "mangotree": T_ALL, "canopy": C_ALL, "canopy_eve": C_SLEEP, "canopy_night": N_ALL,
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
RAIN = lambda: [prop("tn", R3.tint, 0, 0, 1.0), prop("rn", lambda q: R3.rain(q, 3400, 3000), -500, -1100, 1.0)]
RAINFX = ("to", 0, "#{p}rn_w", {"x": "-=60", "y": "+=220", "duration": .3, "repeat": 40, "ease": "none"}, "")
_leaf = ('<path d="M-240 -40 C-160 -90 120 -100 250 -50 C140 10 -140 22 -240 -40Z" fill="#6fd06a" stroke="#2a6a3c" stroke-width="9" stroke-linejoin="round"/>'
         '<path d="M-220 -40 C-80 -50 90 -56 230 -48" stroke="#2a6a3c" stroke-width="7" fill="none"/>')
LEAFP = lambda: prop("lf", lambda q: f'<g id="{q}">{_leaf}</g>', 1060, 690, 1.0)       # the big flat leaf again, in front of Fern's toes (it wobbles)
def WOBBLE(at, n=3): return [("to", at, "#{p}lf", {"y": 12, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the leaf wobbles"),
                             ("to", at, "#{p}fern", {"y": 12, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
DROPP = lambda x=1120, y=300: prop("dp", A.drop, x, y, .7, True)
def DROPFALL(at, to=330): return [("show", at, "dp"), ("to", at, "#{p}dp_w", {"y": f"+={to}", "duration": .45, "ease": "power2.in"}, "a raindrop falls"),
                                  ("to", at, "#{p}dp", {"opacity": 0, "delay": .45, "duration": .15}, "")]
def WAKE(at): return ("to", at, "#{p}fern-shut", {"opacity": 0, "duration": .35}, "Fern opens her eyes")
def SHUT(at): return ("to", at, "#{p}fern-shut", {"opacity": 1, "duration": .5}, "Fern closes her eyes")
def PADS(at, n=2): return [("to", at, "#{p}tb-pad%d" % k, {"scale": 1.18, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "delay": k * .12}, "a toe pad pulses" if k == 0 else "") for k in range(4)]
def WET(at): return ("to", at, "#{p}tb-wet", {"opacity": 1, "duration": .6}, "the wet layer shines")
TOEB = lambda shown_wet=False: prop("tb", A.toeboard, 960, 560, .9)
def REACH(at, d=3.0): return ("to", at, "#{p}fern-reach", {"y": -22, "duration": .25, "yoyo": True, "repeat": int(d / .25) | 1, "ease": "sine.inOut"}, "Fern reaches up")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
MOTHP = lambda x, y: prop("mo", A.moth, x, y, .9, True)
def MOTHFLY(at, x, y, d=2.4): return [("show", at, "mo"), ("to", at, "#{p}mo-wl,#{p}mo-wr", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .1, "yoyo": True, "repeat": 41}, "the moth flutters"),
                                     ("to", at, "#{p}mo_w", {"x": x, "y": y, "duration": d, "ease": "sine.inOut"}, "")]
TONGUEP = lambda x, y, s=.8: prop("tg", A.tongue, x, y, s, True)
def ZIP(at): return [("show", at, "tg", None, False), ("fromto", at, "#{p}tg-t", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "duration": .16, "yoyo": True, "repeat": 1, "ease": "power2.out"}, "the tongue zips out"),
                     ("to", at, "#{p}mo", {"opacity": 0, "delay": .2, "duration": .05}, "the moth is caught"), ("to", at, "#{p}tg", {"opacity": 0, "delay": .34, "duration": .05}, "")]

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WU = (980, 640, 1800)                          # the understory, wide
FH = (1060, 750, 640)                          # Fern under the leaf, close
FHV = (1060, 770, 900)
WT = (1080, 560, 1900)                         # the tall tree, wide
WC = (980, 300, 1700)                          # the treetops, wide (branch at 418)
FC = lambda st, w=620: (P("canopy", "fern", "body", stage=st)[0], P("canopy", "fern", "body", stage=st)[1] - 30, w)
FCV = lambda st, h=900: (P("canopy", "fern", "body", stage=st)[0], P("canopy", "fern", "body", stage=st)[1] - 40, h)
MH = lambda place, st, w=760, dx=0, dy=40: C(place, "mango", "head", w, dx, dy, stage=st)
MV = lambda place, st, h=1100, dy=40: V(place, "mango", "head", h, 0, dy, stage=st)
MIH = lambda place, st, w=700: C(place, "milo", "body", w, 0, 20, stage=st)
MIV = lambda place, st, h=1050: V(place, "milo", "body", h, 0, -60, stage=st)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What helps a tree frog stick to leaves? Sticky toe pads, or long feathers?", "right": "TOE PADS", "wrong": ["FEATHERS"],
     "rev": ("paper_blue", "Sticky toe pads! A round pad at the end of every toe.", "TOE PADS!")},
    {"q": "When do many tree frogs sleep? In the daytime, or at night?", "right": "DAYTIME", "wrong": ["NIGHT"],
     "rev": ("understory", "In the daytime! Fern slept under her leaf all morning, and woke up at night.", "DAYTIME!")},
    {"q": "Can a tree frog hang upside down? Yes, or no?", "right": "YES", "wrong": ["NO"],
     "rev": ("canopy_night", "Yes! Fern held on upside down, with her sticky toes.", "YES!")},
    {"q": "What did Fern catch with her long, sticky tongue? A moth, or a banana?", "right": "MOTH", "wrong": ["BANANA"],
     "rev": ("canopy_night", "A moth! Zip went her tongue, and the moth was gone.", "A MOTH!")},
    {"q": "What covers a tree frog's toe pads? A thin, wet layer, or tiny shoes?", "right": "WET LAYER", "wrong": ["SHOES"],
     "rev": ("paper_blue", "A thin, wet layer! It helps the pads hold on tight.", "WET LAYER!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: a frog under a wet, wobbly leaf
    S("understory", FH, "Look! A tiny frog is holding on under a wet, wobbly leaf, in the rain. How does a tree frog stick to leaves?", q=True, tag="hook: how does a tree frog stick?",
      actors=U_UNDER, hide=["mango", "milo"], pcam=FHV, cam2=(1060, 740, 600), pcam2=(1060, 760, 860),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, *WOBBLE("w:wobbly", 3), *WOBBLE("w:stick", 2)],
      words=[("w:holding", "HOLDING ON!", .72, .26, .8, "sun", (.5, .32), .8)]),
    S("understory", WU, "I'm Milo the bluebird! Today, Mango and I follow a little tree frog up her tree, to see how she does it!", tag="hook: Milo and Mango",
      actors=U_ALL, pcam=WV("understory", ["mango", "milo"], stage=U_ALL, pad=.1), cam2=(980, 660, 1700), pcam2=W(WV("understory", ["mango", "milo"], stage=U_ALL, pad=.1), .95),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, MFLAP("w:Milo", 5), ("face", 0.02, "mango", "happy"), ("hop", "w:Mango", "mango"), ("arm", "w:frog", "mango", "r", -60)],
      words=[("w:frog", "A TREE FROG!", .7, .3, .8, "sun", (.5, .32), .8)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the rainy morning, the frog asleep under the leaf
    S("understory", WU, "Drip, drop! It is a rainy morning in the green jungle, and Mango is hurrying along to find a dry spot.", part=1, trans="iris", tag="a rainy morning",
      actors=[MA(260), FE("fern_hang_sleep", *LEAF), MI(1480, 470)], pcam=(820, 640, 1500), cam2=(1000, 660, 1700), pcam2=(820, 650, 1450),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("walk", 0.2, "mango", 300, 5.0), ("fly", "w:Mango", "milo", 1300, 500, 2.0), ("face", 0.02, "mango", "wow")],
      words=[("w:rainy", "A RAINY MORNING", .42, .24, .7, "sun", (.5, .32), .7)]),
    S("understory", MH("understory", U_ALL), "Brr! The rain keeps dripping on my nose, Milo! My fur is getting all wet. Where can we stay dry?", who="mango", part=1, tag="Mango: where can we stay dry?",
      actors=U_ALL, hide=["milo", "fern"], pcam=MV("understory", U_ALL), cam2=MH("understory", U_ALL, 700), pcam2=MV("understory", U_ALL, 1040),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "sad"), ("hop", "w:Brr!", "mango"), ("face", "w:Where", "mango", "wow"), ("arm", "w:dry?", "mango", "l", 40)],
      words=[("w:Brr!", "BRR!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("understory", MIH("understory", U_ALL), "Look up, Mango! That big, flat leaf is like an umbrella. Let's go under it!", part=1, tag="Milo: the leaf is an umbrella",
      actors=U_ALL, hide=["mango", "fern"], pcam=MIV("understory", U_ALL), cam2=MIH("understory", U_ALL, 640), pcam2=MIV("understory", U_ALL, 1000),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "milo", "happy"), MFLAP("w:Look", 4), ("fly", "w:umbrella.", "milo", 1380, 440, 1.0), ("hop", "w:Let's", "milo")],
      words=[("w:umbrella.", "AN UMBRELLA!", .3, .62, .7, "sun", (.5, .62), .7)]),
    S("understory", WU, "So they hurry under the big leaf. But wait! Somebody is already there, hanging under it.", part=1, tag="somebody is under the leaf",
      actors=[MA(520), FE("fern_hang_sleep", *LEAF), MI(1380, 440)], pcam=(900, 700, 1450), cam2=(1000, 680, 1500), pcam2=(1000, 720, 1250),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("walk", 0.1, "mango", 280, 2.4), ("fly", "w:hurry", "milo", 1220, 560, 1.6), ("face", "w:wait!", "mango", "wow"), ("hop", "w:Somebody", "mango")],
      words=[("w:Somebody", "WHO IS THAT?", .3, .3, .75, "sun", (.4, .3), .75)]),
    S("understory", MIH("understory", U_UNDER, 640), "Milo peeks underneath. The little frog is upside down, but she does not slip at all!", part=1, tag="Milo peeks: upside down",
      actors=[MA(800), FE("fern_hang_sleep", *LEAF), MI(1260, 820)], hide=["mango"], pcam=(1150, 780, 1000), cam2=(1150, 760, 900), pcam2=(1150, 790, 940),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("fly", 0.2, "milo", 1220, 800, 1.2), ("face", "w:upside", "milo", "wow"), ("face", "w:slip", "milo", "happy")],
      words=[("w:upside", "UPSIDE DOWN!", .3, .3, .7, "sun", (.5, .3), .7)]),
    S("understory", FH, "It's a little green tree frog, fast asleep! Her eyes are closed, and her legs are tucked in close.", part=1, tag="fact: asleep, eyes closed, legs tucked",
      actors=U_UNDER, hide=["mango", "milo"], pcam=FHV, cam2=(1060, 760, 560), pcam2=(1060, 770, 820),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, *WOBBLE("w:asleep!", 1), ("to", "w:closed,", "#{p}fern-shut", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "her closed eyes"),
                                    ("to", "w:tucked", "#{p}fern-body", {"scaleX": .94, "svgOrigin": "0 -90", "duration": .3, "yoyo": True, "repeat": 1}, "her legs are tucked in")],
      words=[("w:asleep!", "FAST ASLEEP", .26, .7, .75, "sun", (.5, .32), .75), ("w:tucked", "LEGS TUCKED IN", .72, .7, .55, "pill", (.5, .7), .6)]),
    S("understory", MH("understory", U_UNDER, 760, 0, 40), "Shh, she's sleeping! But it's morning time. Why is a frog asleep in the morning?", who="mango", part=1, tag="Mango: why asleep in the morning?",
      actors=U_UNDER, hide=["milo", "fern"], pcam=MV("understory", U_UNDER), cam2=MH("understory", U_UNDER, 700), pcam2=MV("understory", U_UNDER, 1040),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "happy"), ("arm", "w:Shh,", "mango", "r", -120), ("arm", "w:why", "mango", "r", 0), ("face", "w:morning?", "mango", "wow")],
      words=[("w:Shh,", "SHH!", .7, .3, .9, "sun", (.5, .32), .8)]),
    S("understory", (1000, 700, 1300), "Many tree frogs sleep in the daytime, holding on to a leaf, and wake up at night.", part=1, tag="fact: they sleep by day, wake at night",
      actors=U_UNDER, hide=["milo"], pcam=(1000, 760, 1300), cam2=(1020, 710, 1200), pcam2=(1020, 760, 1220),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "happy"), ("hop", "w:night.", "mango")],
      words=[("w:daytime,", "SLEEPS BY DAY", .26, .3, .7, "sun", (.5, .3), .7), ("w:night.", "AWAKE AT NIGHT", .74, .74, .62, "pill", (.5, .7), .6)]),
    S("understory", (1080, 620, 820), "Plip! A fat raindrop lands on the leaf. It wobbles and bounces, but the frog stays on.", part=1, tag="the raindrop wobbles the leaf",
      actors=U_UNDER, hide=["mango", "milo"], pcam=(1070, 680, 1000), cam2=(1070, 680, 700), pcam2=(1070, 720, 900),
      props=[LEAFP(), DROPP(1120, 240), *RAIN()], fx=[RAINFX, *DROPFALL(0.15, 380), *WOBBLE("w:wobbles", 3), *WOBBLE("w:stays", 1)],
      words=[("w:Plip!", "PLIP!", .3, .3, 1.0, "sun", (.5, .32), .9), ("w:stays", "STILL ON!", .72, .74, .7, "pill", (.5, .74), .7)]),
    S("understory", FH, "Slowly, the little frog opens her big, round eyes.", part=1, tag="the frog wakes up",
      actors=U_UNDER, hide=["mango", "milo"], pcam=(1060, 760, 720), cam2=(1060, 760, 560), pcam2=(1060, 760, 640),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, WAKE("w:opens"), ("face", "w:eyes.", "fern", "wow")],
      words=[("w:opens", "HELLO!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("understory", FH, "Oh, hello! I'm Fern, the tree frog. That big raindrop woke me up, plip, right on my leaf!", who="fern", part=1, tag="Fern: I'm Fern",
      actors=U_AWAKE, hide=["mango", "milo"], pcam=(1120, 730, 1100), cam2=(1060, 750, 600), pcam2=(1100, 740, 1020),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), *WOBBLE("w:Fern.", 1), ("face", "w:raindrop", "fern", "wow")],
      words=[("w:Fern.", "FERN!", .72, .28, .9, "sun", (.5, .32), .8)]),
    S("understory", MH("understory", U_AWAKE, 760, 0, 40), "Hello, Fern! I'm Mango, and this is Milo. The leaf wobbled so much! How did you not fall off?", who="mango", part=1, tag="Mango: how did you not fall?",
      actors=U_AWAKE, hide=["milo", "fern"], pcam=MV("understory", U_AWAKE), cam2=MH("understory", U_AWAKE, 700), pcam2=MV("understory", U_AWAKE, 1040),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -110), ("arm", "w:wobbled", "mango", "r", 0), ("hop", "w:Milo.", "mango"), ("face", "w:fall", "mango", "wow")],
      words=[("w:fall", "NOT FALLING?", .76, .72, .8, "sun", (.5, .32), .8)]),
    S("understory", (1000, 700, 1300), "It's all in my toes! Come up my tree with me, and I'll show you how they work.", who="fern", part=1, tag="Fern: it's all in my toes",
      actors=U_AWAKE, pcam=(1000, 760, 1300), cam2=(1040, 720, 1150), pcam2=(990, 770, 1280),
      props=[LEAFP(), *RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), ("face", 0.02, "mango", "happy"), ("hop", "w:Come", "mango"), MFLAP("w:show", 4)],
      words=[("w:toes!", "MY TOES!", .26, .3, .9, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 2: the climb, the toe pads, upside down
    S("mangotree", WT, "So Fern hops off the leaf, and over to a tall, tall tree. Its bark is wet and slippery from the rain.", part=2, trans="iris", tag="the wet, slippery tree",
      actors=[MA(900, GJ), FE("fern", 1180, GJ), MI(560, 420)], pcam=(1300, 640, 1500), cam2=(1100, 580, 1760), pcam2=(1360, 640, 1450),
      props=[*RAIN()], fx=[RAINFX, ("hop", "w:hops", "fern", 2), ("walk", "w:hops", "fern", 340, 1.6), ("walk", "w:over", "mango", 280, 2.2), ("fly", "w:tree.", "milo", 800, 380, 1.6)],
      words=[("w:slippery", "WET AND SLIPPERY", .62, .25, .7, "sun", (.5, .32), .7)]),
    S("mangotree", (1460, 640, 1150), "Up goes Fern, straight up the wet trunk, one sticky step at a time!", part=2, tag="Fern climbs straight up",
      actors=[MA(1180, GJ), FE("fern_climb", 1530, GJ), MI(720, 420)], hide=["milo"], pcam=(1440, 660, 1400), cam2=(1480, 600, 1100), pcam2=(1450, 640, 1380),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), ("fly", "w:Up", "fern", 1530, 560, 3.4), REACH("w:Up", 3.4), ("face", "w:trunk,", "mango", "wow")],
      words=[("w:straight", "STRAIGHT UP!", .78, .3, .8, "sun", (.5, .32), .8)]),
    S("mangotree", MH("mangotree", T_UP, 780, 60, 40), "My turn! Ooh, the bark is so slippery. My hands keep sliding!", who="mango", part=2, tag="Mango: my hands keep sliding",
      actors=[MA(1380, GJ - 120), FE("fern_climb", 1530, 560), MI(720, 420)], hide=["milo", "fern"],
      pcam=V("mangotree", "mango", "head", 1150, 0, 80, stage=[MA(1380, GJ - 120)]), cam2=C("mangotree", "mango", "head", 760, 0, 90, stage=[MA(1380, GJ - 120)]),
      pcam2=V("mangotree", "mango", "head", 1150, 0, 120, stage=[MA(1380, GJ - 120)]),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "wow"), ("arm", 0.1, "mango", "l", 120), ("arm", 0.1, "mango", "r", -120), ("to", "w:sliding!", "#{p}mango_w", {"y": "+=40", "duration": .8, "ease": "power1.in"}, "Mango slides a little")],
      words=[("w:slippery.", "SO SLIPPERY!", .78, .7, .8, "sun", (.5, .32), .8)]),
    S("mangotree", WT, "Whoosh! Mango slides back down, onto the soft, wet leaves. She giggles. How does Fern do it?", part=2, tag="Mango slides down and giggles",
      actors=[MA(1380, GJ - 160), FE("fern_climb", 1530, 560), MI(720, 420)], pcam=(1400, 620, 1500), cam2=(1160, 600, 1700), pcam2=(1420, 640, 1460),
      props=[*RAIN()], fx=[RAINFX, ("to", 0.1, "#{p}mango_w", {"y": GJ, "duration": .9, "ease": "power2.in"}, "Mango slides down"), ("face", "w:giggles.", "mango", "happy"), ("hop", "w:giggles.", "mango"),
                         REACH("w:Fern", 1.2)], hide=["milo"],
      words=[("w:Whoosh!", "WHOOSH!", .3, .3, .9, "sun", (.3, .45), .8)]),
    S("mangotree", (1530, 520, 700), "Look at my toes, Mango! Can you see the round pads, right on the tips?", who="fern", part=2, tag="Fern: look at my toes",
      actors=T_UP, hide=["mango", "milo"], pcam=(1530, 520, 900), cam2=(1530, 500, 620), pcam2=(1530, 500, 820),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), REACH("w:toes,", 1.2), REACH("w:pads", 1.2)],
      words=[("w:pads", "ROUND PADS", .22, .74, .7, "sun", (.5, .66), .7)]),
    S("paper_blue", (960, 560, 1600), "At the end of each toe, a tree frog has a round pad. The pads are sticky, and help her to climb.", part=2, tag="fact: a sticky pad on every toe",
      pcam=(960, 560, 1700), props=[TOEB()], fx=[*PADS("w:pad.", 2), *PADS("w:sticky,", 1)],
      words=[("w:pad.", "TOE PADS", .84, .5, .8, "sun", (.5, .3), .7), ("w:sticky,", "STICKY!", .24, .72, .7, "pill", (.5, .66), .7)]),
    S("paper_blue", (960, 560, 1500), "The pads are covered with a thin, wet layer. It helps them stick to almost anything, even wet, slippery leaves!", part=2, tag="fact: a thin, wet layer",
      pcam=(960, 560, 1600), props=[TOEB()], fx=[WET("w:wet"), *PADS("w:anything,", 1)],
      words=[("w:wet", "THIN AND WET", .8, .44, .75, "sun", (.5, .3), .7), ("w:leaves!", "EVEN WET LEAVES", .5, .76, .6, "pill", (.5, .66), .6)]),
    S("mangotree", MH("mangotree", T_UP, 760, 0, 40), "Sticky toe pads! So that's how you climb up a wet tree, Fern. My hands don't have those!", who="mango", part=2, tag="Mango: sticky toe pads!",
      actors=T_UP, hide=["milo", "fern"], pcam=MV("mangotree", T_UP), cam2=MH("mangotree", T_UP, 700), pcam2=MV("mangotree", T_UP, 1040),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "wow"), ("hop", "w:Sticky", "mango"), ("face", "w:that's", "mango", "happy"), ("arm", "w:Fern!", "mango", "r", -100)],
      words=[("w:Sticky", "STICKY TOES!", .78, .72, .8, "sun", (.5, .32), .8)]),
    S("mangotree", (1530, 520, 700), "Yes! And now watch this, Mango. With my sticky toes, I can even hang upside down!", who="fern", part=2, tag="Fern: I can hang upside down",
      actors=T_UP, hide=["mango", "milo"], pcam=(1530, 520, 900), cam2=(1530, 510, 640), pcam2=(1530, 500, 840),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), REACH("w:watch", 1.6), ("face", "w:upside", "fern", "wow")],
      words=[("w:upside", "UPSIDE DOWN?", .76, .74, .75, "sun", (.5, .64), .7)]),
    S("mangotree", (1260, 380, 760), "Fern climbs under the branch, and holds on upside down, with just her sticky toes. She does not fall!", part=2, tag="fact: upside down under the branch",
      actors=T_HANG, hide=["mango", "milo"], pcam=(1260, 420, 1000), cam2=(1260, 360, 680), pcam2=(1260, 400, 900),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), ("to", "w:upside", "#{p}fern", {"rotation": 6, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Fern sways, upside down"),
                         ("face", "w:fall!", "fern", "happy")],
      words=[("w:upside", "UPSIDE DOWN!", .3, .7, .8, "sun", (.5, .64), .8)]),
    S("mangotree", MIH("mangotree", T_HANG), "Wow! Upside down, in the rain! Mango, let's find our own way up.", part=2, tag="Milo: our own way up",
      actors=T_HANG, hide=["mango", "fern"], pcam=MIV("mangotree", T_HANG), cam2=MIH("mangotree", T_HANG, 640), pcam2=MIV("mangotree", T_HANG, 1000),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "milo", "wow"), MFLAP("w:Wow!", 5), ("face", "w:Mango,", "milo", "happy"), ("hop", "w:way", "milo")],
      words=[("w:Wow!", "WOW!", .3, .62, .9, "sun", (.5, .62), .8)]),
    S("mangotree", WT, "So Mango climbs the dry side of the tree, slowly, hand over hand, and Milo flies beside her.", part=2, tag="Mango climbs the dry side",
      actors=[MA(1730, GJ, .58), FE("fern_hang", 1260, 258), MI(1500, 760)], pcam=(1600, 560, 1700), cam2=(1200, 540, 1800), pcam2=(1620, 500, 1700),
      props=[*RAIN()], fx=[RAINFX, ("to", 0.2, "#{p}mango_w", {"y": 420, "duration": 4.6, "ease": "sine.inOut"}, "Mango climbs up"), ("arm", "w:hand", "mango", "l", 130), ("arm", "w:over", "mango", "r", -130),
                         ("arm", "w:hand,:2", "mango", "l", 100), ("fly", "w:Milo", "milo", 1520, 360, 2.4), ("face", "w:slowly,", "mango", "happy")],
      words=[("w:slowly,", "SLOWLY!", .3, .3, .8, "sun", (.5, .7), .8)]),
    S("mangotree", MH("mangotree", [MA(1730, 420, .58)], 760, 0, 40), "We made it, all the way up! Where do we go now, Fern?", who="mango", part=2, tag="Mango: we made it",
      actors=[MA(1730, 420, .58), FE("fern_hang", 1260, 258), MI(1520, 360)], hide=["milo", "fern"], pcam=MV("mangotree", [MA(1730, 420, .58)]), cam2=MH("mangotree", [MA(1730, 420, .58)], 700),
      pcam2=MV("mangotree", [MA(1730, 420, .58)], 1040),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "mango", "happy"), ("hop", "w:made", "mango"), ("arm", "w:Fern?", "mango", "l", 60)],
      words=[("w:made", "WE MADE IT!", .76, .72, .8, "sun", (.5, .3), .8)]),
    S("mangotree", (1260, 380, 760), "To the very top of the tree! Follow me, friends, it's not far now.", who="fern", part=2, tag="Fern: to the very top",
      actors=T_HANG, hide=["mango", "milo"], pcam=(1260, 420, 1000), cam2=(1260, 370, 700), pcam2=(1260, 410, 920),
      props=[*RAIN()], fx=[RAINFX, ("face", 0.02, "fern", "happy"), ("to", "w:Follow", "#{p}fern", {"rotation": -6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Fern sways")],
      words=[("w:top", "TO THE TOP!", .3, .7, .8, "sun", (.5, .64), .8)]),
    # ---------------------------------------------------------------- PART 3: the top, the day goes by, the night, the moth
    S("canopy", WC, "High at the top of the tree, the rain stops, the clouds drift away, and the warm sun peeks out.", part=3, trans="iris", tag="the rain stops at the top",
      actors=C_ALL, pcam=WV("canopy", ["mango", "fern"], stage=C_ALL, pad=.12, floor=.64), cam2=(980, 320, 1600), pcam2=W(WV("canopy", ["mango", "fern"], stage=C_ALL, pad=.12, floor=.64), .95),
      fx=[("face", 0.02, "mango", "happy"), ("face", 0.02, "fern", "happy"), ("fly", "w:sun", "milo", 1300, 220, 1.6), ("hop", "w:stops,", "fern")],
      words=[("w:sun", "SUNSHINE!", .55, .78, .8, "sun", (.5, .3), .8)]),
    S("canopy", FC(C_ALL), "This is my favourite leaf, up in the sun. I'll sleep here all day long, and wake up when it gets dark.", who="fern", part=3, tag="Fern: I'll sleep here all day",
      actors=C_ALL, hide=["mango", "milo"], pcam=FCV(C_ALL), cam2=FC(C_ALL, 580), pcam2=FCV(C_ALL, 860),
      fx=[("face", 0.02, "fern", "happy"), ("hop", "w:favourite", "fern"), ("face", "w:dark.", "fern", "sleepy")],
      words=[("w:sleep", "SLEEP ALL DAY", .3, .3, .7, "sun", (.5, .3), .7)]),
    S("canopy", WC, "So Fern sleeps the sunny day away, while Mango and Milo play quietly nearby.", part=3, tag="Fern sleeps the day away",
      actors=C_SLEEP, pcam=WV("canopy", ["mango", "fern"], stage=C_SLEEP, pad=.12, floor=.64), cam2=(980, 320, 1600), pcam2=W(WV("canopy", ["mango", "fern"], stage=C_SLEEP, pad=.12, floor=.64), .95),
      fx=[("hop", "w:play", "mango"), ("fly", "w:Milo", "milo", 840, 240, 1.8), ("fly", "w:nearby.", "milo", 1150, 240, 1.4), ("face", 0.02, "mango", "happy")],
      words=[("w:quietly", "SO QUIET!", .55, .78, .8, "pill", (.5, .3), .8)]),
    S("canopy_eve", WC, "Slowly, the sun goes down, and the sky turns orange. And Fern opens her eyes!", part=3, trans="iris", tag="sunset: Fern wakes",
      actors=C_SLEEP, pcam=WV("canopy_eve", ["mango", "fern"], stage=C_SLEEP, pad=.12, floor=.64), cam2=(1000, 330, 1500), pcam2=W(WV("canopy_eve", ["mango", "fern"], stage=C_SLEEP, pad=.12, floor=.64), .95),
      fx=[WAKE("w:opens"), ("face", "w:eyes!", "fern", "wow"), ("face", 0.02, "mango", "happy"), ("hop", "w:eyes!", "fern")],
      words=[("w:orange.", "SUNSET", .55, .78, .9, "sun", (.5, .3), .8)]),
    S("canopy_eve", MH("canopy_eve", C_SLEEP, 760, 0, 40), "Good morning, Fern! Oh, wait. It's evening now! Is this your morning?", who="mango", part=3, tag="Mango: is this your morning?",
      actors=C_SLEEP, hide=["milo", "fern"], pcam=MV("canopy_eve", C_SLEEP), cam2=MH("canopy_eve", C_SLEEP, 700), pcam2=MV("canopy_eve", C_SLEEP, 1040),
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:morning,", "mango", "r", -110), ("face", "w:wait.", "mango", "wow"), ("arm", "w:evening", "mango", "r", 0), ("face", "w:your", "mango", "happy")],
      words=[("w:evening", "EVENING!", .78, .66, .8, "sun", (.5, .32), .8)]),
    S("canopy_eve", FC(C_SLEEP), "Yes! Now my day begins. And I'm hungry! Time to look for some bugs.", who="fern", part=3, tag="Fern: time for bugs",
      actors=[MA(640, BR, .55), FE("fern", 1060, BR), MI(1340, 260)], hide=["mango", "milo"], pcam=FCV(C_SLEEP), cam2=FC(C_SLEEP, 580), pcam2=FCV(C_SLEEP, 860),
      fx=[("face", 0.02, "fern", "happy"), ("hop", "w:begins.", "fern"), ("face", "w:hungry!", "fern", "wow"), ("face", "w:bugs!", "fern", "happy")],
      words=[("w:bugs!", "BUG TIME!", .3, .3, .8, "sun", (.5, .3), .8)]),
    S("canopy_night", WC, "Night comes to the jungle. The moon is up, the stars twinkle, and Fern sits very still on the branch, watching.", part=3, trans="iris", tag="night: Fern watches",
      actors=N_ALL, pcam=WV("canopy_night", ["mango", "fern"], stage=N_ALL, pad=.12, floor=.64), cam2=(1000, 330, 1500), pcam2=W(WV("canopy_night", ["mango", "fern"], stage=N_ALL, pad=.12, floor=.64), .95),
      fx=[("face", 0.02, "mango", "happy"), ("face", "w:still", "fern", "happy"), ("fly", "w:moon", "milo", 1260, 250, 1.6)],
      words=[("w:Night", "NIGHT TIME", .55, .78, .9, "sun", (.5, .3), .8)]),
    S("canopy_night", (1180, 340, 820), "A little moth flutters past, round and round. Fern waits, and waits...", part=3, tag="a moth flutters past",
      actors=N_ALL, hide=["mango", "milo"], pcam=(1150, 360, 1000), cam2=(1160, 340, 760), pcam2=(1150, 360, 940),
      props=[MOTHP(1560, 180)], fx=[*MOTHFLY("w:little", 1300, 300, 3.0), ("face", "w:waits,", "fern", "wow")],
      words=[("w:moth", "A MOTH!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("canopy_night", (1150, 340, 760), "Zip! Out comes her long, sticky tongue, and she catches the moth. Gulp!", part=3, tag="fact: the long, sticky tongue",
      actors=N_ALL, hide=["mango", "milo"], pcam=(1140, 360, 940), cam2=(1130, 350, 700), pcam2=(1130, 360, 900),
      props=[MOTHP(1300, 300), TONGUEP(1060, BR - 112 * .45, .8)],
      fx=[("show", 0.02, "mo", None, False), ("to", 0.02, "#{p}mo-wl,#{p}mo-wr", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .1, "yoyo": True, "repeat": 9}, ""),
          ("to", 0.02, "#{p}mo_w", {"x": 1290, "y": 362, "duration": 1.0}, ""), *ZIP("w:Zip!"), ("face", "w:Gulp!", "fern", "happy"), ("hop", "w:Gulp!", "fern")],
      words=[("w:Zip!", "ZIP!", .3, .3, 1.0, "sun", (.5, .3), .9), ("w:sticky", "STICKY TONGUE", .7, .74, .6, "pill", (.5, .62), .6)]),
    S("canopy_night", (1080, 360, 1100), "Tree frogs eat bugs, like moths and crickets. And now Fern has found her dinner.", part=3, tag="fact: tree frogs eat bugs",
      actors=N_ALL, hide=["mango", "milo"], pcam=(1080, 380, 1200), cam2=(1080, 360, 1000), pcam2=(1080, 380, 1140),
      fx=[("face", 0.02, "fern", "happy"), ("hop", "w:bugs,", "fern"), ("hop", "w:dinner.", "fern")],
      words=[("w:bugs,", "BUGS!", .3, .3, .9, "sun", (.5, .3), .8), ("w:crickets.", "MOTHS AND CRICKETS", .7, .74, .55, "pill", (.5, .64), .55)]),
    S("canopy_night", MH("canopy_night", N_ALL, 760, 0, 40), "Wow, Fern! Sticky toes, and a sticky tongue too!", who="mango", part=3, tag="Mango: a sticky tongue too",
      actors=N_ALL, hide=["milo", "fern"], pcam=MV("canopy_night", N_ALL), cam2=MH("canopy_night", N_ALL, 700), pcam2=MV("canopy_night", N_ALL, 1040),
      fx=[("face", 0.02, "mango", "wow"), ("hop", "w:Wow,", "mango"), ("face", "w:tongue", "mango", "happy"), ("arm", "w:too!", "mango", "r", -100)],
      words=[("w:tongue", "STICKY TONGUE!", .76, .72, .7, "sun", (.5, .32), .7)]),
    S("canopy_night", MIH("canopy_night", N_ALL), "Milo yawns a big yawn. It is very, very late, for a little bluebird!", part=3, tag="Milo yawns",
      actors=N_ALL, hide=["mango", "fern"], pcam=MIV("canopy_night", N_ALL), cam2=MIH("canopy_night", N_ALL, 640), pcam2=MIV("canopy_night", N_ALL, 1000),
      fx=[("face", 0.02, "milo", "sleepy"), MFLAP("w:late,", 3), ("face", "w:bluebird!", "milo", "happy")],
      words=[("w:yawns.", "YAWN!", .3, .62, .9, "sun", (.5, .62), .8)]),
    S("canopy_night", FC(N_ALL), "That's how a tree frog holds on! Thank you for climbing with me, Mango.", who="fern", part=3, tag="Fern: thank you for climbing",
      actors=N_ALL, hide=["mango", "milo"], pcam=FCV(N_ALL), cam2=FC(N_ALL, 580), pcam2=FCV(N_ALL, 860),
      fx=[("face", 0.02, "fern", "happy"), ("hop", "w:holds", "fern"), ("hop", "w:Mango.", "fern")],
      words=[("w:Thank", "THANK YOU!", .3, .3, .8, "sun", (.5, .3), .8)]),
    S("canopy_night", (1000, 400, 1200), "And just like this morning, Fern holds on under a leaf, upside down, all ready for her busy night in the jungle.", part=3, tag="callback: upside down again",
      actors=N_HANG, pcam=(850, 450, 1300), cam2=(1020, 400, 1100), pcam2=(850, 450, 1340),
      fx=[("face", 0.02, "fern", "happy"), ("face", 0.02, "mango", "happy"), ("to", "w:upside", "#{p}fern", {"rotation": 5, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Fern sways"),
          ("arm", "w:ready", "mango", "r", -110), ("arm", "w:night.", "mango", "r", 0)],
      words=[("w:upside", "HOLD ON TIGHT!", .25, .76, .7, "sun", (.5, .68), .7)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Fern the tree frog?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:frog?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper_blue":
        qk = dict(cam=(960, 600, 1700), pcam=(960, 600, 1800), props=[TOEB()], fx=[])
        rk = dict(cam=(960, 580, 1560), pcam=(960, 580, 1700), props=[TOEB()], fx=[*PADS(0.3, 2)] + ([WET(0.3)] if right == "WET LAYER" else []))
    elif place == "understory":
        qk = dict(cam=(1060, 700, 1100), pcam=(1060, 760, 1250), actors=U_UNDER, props=[LEAFP()], hide=["mango", "milo"], fx=[])
        rk = dict(cam=(1060, 740, 760), pcam=(1060, 770, 1000), actors=U_UNDER, props=[LEAFP()], hide=["mango", "milo"], fx=[*WOBBLE(0.4, 2)])
    elif right == "MOTH":
        qk = dict(cam=(1150, 360, 900), pcam=(1140, 380, 1100), actors=N_ALL, hide=["mango", "milo"], fx=[])
        rk = dict(cam=(1150, 340, 760), pcam=(1140, 360, 940), actors=N_ALL, hide=["mango", "milo"], props=[MOTHP(1300, 300), TONGUEP(1060, BR - 112 * .45, .8)],
                  fx=[("show", 0.02, "mo", None, False), *ZIP(0.6), ("face", 1.2, "fern", "happy")])
    else:
        qk = dict(cam=(1060, 440, 900), pcam=(1060, 460, 1100), actors=N_HANG, hide=["mango", "milo"], fx=[])
        rk = dict(cam=(1060, 460, 700), pcam=(1060, 470, 900), actors=N_HANG, hide=["mango", "milo"],
                  fx=[("to", 0.3, "#{p}fern", {"rotation": 6, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Fern sways")])
    QUIZ.append(S(place, qk.pop("cam"), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, **{k: v for k, v in qk.items() if k != "fx"},
                  fx=qk["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rk.pop("cam"), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", **{k: v for k, v in rk.items() if k != "fx"},
                  fx=rk["fx"], words=[(f"w:{line.split()[0]}", word, *((.8, .62) if place == "paper_blue" else (.3, .3)), .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("canopy_night", WC, "Have a happy night, Fern! And thank you, Mango, for climbing with us!", tag="goodbye friends",
      actors=N_ALL, pcam=WV("canopy_night", ["mango", "fern"], stage=N_ALL, pad=.12, floor=.64), cam2=(980, 320, 1600),
      fx=[("face", 0.02, "fern", "happy"), ("face", 0.02, "mango", "happy"), ("hop", "w:Fern!", "fern"), ("arm", "w:Mango,", "mango", "r", -110), MFLAP("w:climbing", 4)],
      words=[("w:happy", "GOOD NIGHT!", .55, .78, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep49_short1", "title": "Why Is This Frog Asleep in the Morning?", "band": ("ASLEEP IN", "THE DAY?"), "thumb_text": "SHH!", "part": 1,
     "extra_first": [S("understory", FH, "Why is this little frog asleep in the morning? Look at her, under the leaf!", part=1, q=True, tag="hook: asleep in the morning?",
                       actors=U_UNDER, hide=["mango", "milo"], pcam=FHV, cam2=(1060, 750, 600), pcam2=(1060, 770, 860), props=[LEAFP(), *RAIN()], fx=[RAINFX, *WOBBLE(0.8, 2)],
                       words=[("w:morning?", "?", .74, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep49_short2", "title": "What Is on a Tree Frog's Toes?", "band": ("WHAT'S ON", "ITS TOES?"), "thumb_text": "STICKY!", "part": 2,
     "extra_first": [S("paper_blue", (960, 560, 1500), "What is on the end of a tree frog's toes? Look at these round bumps!", part=2, q=True, tag="hook: what is on its toes?",
                       pcam=(960, 560, 1600), cam2=(960, 560, 1440), pcam2=(960, 560, 1540), props=[TOEB()], fx=[*PADS(0.6, 3)],
                       words=[("w:toes?", "?", .76, .28, 1.4, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep49_short3", "title": "What Does a Tree Frog Do at Night?", "band": ("WHAT HAPPENS", "AT NIGHT?"), "thumb_text": "ZIP!", "part": 3,
     "extra_first": [S("canopy_night", (1150, 350, 800), "What does a tree frog do at night? Watch this little frog!", part=3, q=True, tag="hook: what does it do at night?",
                       actors=N_ALL, hide=["mango", "milo"], pcam=(1140, 370, 1000), cam2=(1150, 350, 740), pcam2=(1140, 370, 940), fx=[("hop", "w:Watch", "fern"), ("face", "w:night?", "fern", "wow")],
                       words=[("w:night?", "?", .3, .3, 1.4, "sun", (.5, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep49": {"place": "understory", "cam": (1060, 640, 1200), "actors": [], "props": [(A.fernthumb, 1060, 560, 1.0)],
                "words": [("GRIP!", 560, 260, 190, "sun", -5)]},
    "zc_ep49_short1": {"place": "understory", "cam": (1060, 700, 1000), "actors": [], "props": [(lambda q: A.fern_sleep(q), 1060, 760, 1.4)],
                       "words": [("SHH!", 540, 1640, 200, "sun")]},
    "zc_ep49_short2": {"place": "paper_blue", "cam": (960, 600, 1500), "actors": [], "props": [(A.toeboard, 960, 560, 1.0)],
                       "words": [("STICKY!", 540, 1640, 180, "sun")]},
    "zc_ep49_short3": {"place": "canopy_night", "cam": (1160, 360, 800), "actors": [], "props": [(lambda q: A.fern(q), 1060, BR, .7), (A.moth, 1255, 330, 1.1), (A.tongue, 1060, BR - 112 * .7, .78)],
                       "words": [("ZIP!", 540, 1640, 200, "sun")]},
}
