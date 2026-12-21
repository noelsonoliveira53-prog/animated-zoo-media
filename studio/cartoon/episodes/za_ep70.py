"""za_ep70 - Milo's Zoo Adventures: "Who Is Running on Top of the Water?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey, Milo the bluebird and a green basilisk lizard (a new drawing, no voice). Told by FLOW (docs/CARTOON_RUN.md
"FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by
quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by
instruments). The title's animal is big and moving in the very first frame (IMPROVE Dec 20 and 21).

The story: somebody green runs right across the top of the jungle pool (the hook) and Mango wants to do it too (goal). BUT a pool is big, SO she
starts with a shallow puddle: her feet go straight to the bottom however fast she goes: obstacle 1 (she sinks). Milo has seen that the runner's feet
are long, SO Mango ties on two giant leaves, BUT the left shoe steps on the right one: obstacle 2 (the shoes trip her up; she sits down in the
puddle, laughing, a leaf for a hat). SO they go and ask the runner, BUT it is shy, slips under the water and stays there: obstacle 3 (nobody to ask).
Low moment (a little sad, never crying). Milo: try a very small hello. The whisper works: up comes a basilisk and shows its feet: long toes, flaps of
skin; slap, a pocket of air, foot out; two back legs, a long tail. Mango's feet are for holding on, and THAT is her own idea: the branch goes all the
way over the pool. The race: the basilisk below, Mango above. Rhyme SAID by Mango, tune on instruments. At sunset the basilisk climbs up to sleep on
Mango's branch, and Milo tries the water with one toe (the callback to his hook line). Quiz, goodbye, like-and-subscribe, the main intro.
Nobody is hurt, lost, crying, trapped or chased; Mango goes into nothing deeper than a puddle; the basilisk is shy, not frightened.

FACTS, read at the source on Dec 21 2026, about 9:00 AM ET (the session's page reader; quotes verbatim, under 125 characters):
 [NG]   National Geographic, Green Basilisk Lizard: "long toes on their rear feet with fringes of skin that unfurl in the water, increasing surface
        area."; "they slap their splayed feet hard against the water, creating a tiny air pocket that keeps them from sinking"; "sprint, upright";
        "Males have distinctive, high crests on their heads and backs"; "tropical rain forests of Central America"
 [SI]   Smithsonian's National Zoo, Green crested basilisk: "These lizards can sprint on their hind legs"; "Basilisks swim well and can remain
        submerged in excess of 10 minutes."; "the green crested basilisk is the only one that is bright green."; "will most often live near bodies of water."
 [SF]   San Francisco Zoo, Plumed basilisk (stored copy): "The toes on the back feet have extra flaps of skin that spread out and add surface area";
        "The tail is used to help with balance."; "at night they sleep up in trees."; "excellent swimmers"
 [AK]   Akron Zoo, Green crested basilisk: "They can also hold their breath for more than 10 minutes!"; "usually close to running water"
 [WO]   Wonderopolis (stored copy): "These long toes have fringes of skin like scales that spread out in the water"
 [HG]   Harvard Gazette, Leapin' lizards, Dec 2004 (stored copy of Dec 17): "slapping cavities into the surface, then pulling out before the water closes
        over them."; "with their long, thin tails in the water, which probably helps to keep them upright."
 [PNAS] Hsieh and Lauder 2004, PMC534722 (stored copy of Nov 13): "The foot was extracted from the water before the air pocket collapsed."
 [NGM]  National Geographic, Spider Monkeys (stored copy of Dec 21): the tail can "support a spider monkey's full body weight"; "acts as a fifth limb"
 [PIN]  Primate Info Net, Black spider monkey (stored copy of Dec 21): "the tail supports the entire weight of the monkey while both hands are free";
        "using a hand-over-hand motion"
 Said as facts: a basilisk is a bright green lizard of the rainforest that lives close to the water [NG, SI, AK]; it swims well and can stay under for
 more than ten minutes [SI, AK]; long toes on the back feet with flaps of skin that spread out in the water [NG, SF, WO]; the slap makes a little pocket
 of air and the foot is out before the water closes [NG, HG, PNAS]; it runs on its two back legs, the long tail helps it balance [NG, SI, SF, HG]; a
 spider monkey's tail can hold up her whole body [NGM, PIN]; basilisks sleep up in the trees at night [SF].
 NOT said: how far or how fast it runs (the pages disagree), why it runs (to get away), what it eats, that young ones run better (no page read says it).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep70 as A
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (za_ep64's helper)."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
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
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep70", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Is Running on Top of the Water?", "thumb_text": "SPLISH, SPLASH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is running on top of the water? Somebody small and green keeps zipping right across the jungle pool, pat, pat, pat, and Mango "
                      "the spider monkey wants to do it too! But in a puddle her feet go straight to the bottom, her giant leaf shoes trip each other "
                      "up, and when she asks the runner how it is done, it slips away under the water. Then Milo has an idea: a very small hello. A "
                      "funny jungle story for ages 2-6 about finding your own way, with a race, a little tune and a quiz at the end.\n"
                      "Kids see that the green basilisk is a rainforest lizard that lives close to the water, that its long back toes have flaps of skin "
                      "that spread out, that each slap makes a tiny pocket of air, that its long tail helps it balance, that it can stay under water for "
                      "more than ten minutes, and that a spider monkey's tail can hold up her whole body.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Green Basilisk Lizard; Spider Monkeys); Smithsonian's National Zoo (Green crested "
                      "basilisk); San Francisco Zoo (Plumed basilisk); Akron Zoo (Green crested basilisk); Wonderopolis (How does the basilisk lizard run "
                      "on water?); Harvard Gazette (Leapin' lizards, 2004); Hsieh and Lauder, PNAS 2004; Primate Info Net (Black spider monkey)."),
      "tags": ["basilisk lizard", "basilisk lizard for kids", "lizard that runs on water", "lizard cartoon", "lizards for kids", "reptiles for kids",
               "jungle animals for kids", "rainforest animals for kids", "spider monkey", "monkey cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930                                                       # where feet stand on the banks
WL, BR, LOG = A.WL, A.BR, A.LOG                               # what runs on the water; the under side of the long branch; the log's top
MA = lambda x, y=G, s=.62: ("mango", "monkey", x, y, s)
MU = lambda x, s=.5: ("mango", "monkey_up", x, round(BR - 6 + 486 * s), s)      # hanging by her hands from the long branch
MH = lambda x, s=.7: ("mango", "monkey_hang", x, BR - 12, s)                    # hanging by her tail from it
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)                 # Milo flying
MS = lambda x, y=G + 8, s=.5: ("milo", "milo", x, y, s)                         # Milo standing
STAGES = {
    "lilypool": [MA(330), MI(560, 560)],
    "puddlepath": [MA(420, 940), MI(700, 560)],
    "mosslog": [MA(430), MS(650)],
    "pool_eve": [MA(760, 100, .5), MI(420, 60)],
    "zoo_eve": [MI(1180, 440)],
    "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); C = K.C
WP, WP2 = (960, 590, 1880), (960, 588, 1780)                  # the whole pool with the branch at the top, and its slow push-in
WD, WD2 = (960, 640, 1700), (960, 660, 1560)
MC = lambda place, w=780, dx=140, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)      # Mango's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)
F = lambda at, f, who="mango": ("face", at, who, f)
HOP = lambda at, who="mango", n=1: ("hop", at, who, n)
ARM = lambda at, side, a: ("arm", at, "mango", side, a)
FLY = lambda at, x, y, d=1.0: ("fly", at, "milo", x, y, d)
FLAP = lambda at, n=4: ("flap", at, "milo", n)

# ---------------------------------------------------------------- the runner, the splashes, the shoes
RN = lambda x, s=.72, pid="rn", y=WL: prop(pid, A.runner, x, y, s)
RL = lambda x, s=.72, pid="rl", y=WL: prop(pid, A.runner_l, x, y, s)
SI = lambda x, y, s=.75, pid="si": prop(pid, A.sitter, x, y, s)
SL = lambda x=1150, y=LOG + 6, s=.75, pid="si": prop(pid, A.sitter_l, x, y, s)      # on the mossy log, facing Mango
SPL = lambda x, y, s=.8, pid="sp": prop(pid, A.splash, x, y, s)
SH = lambda x, y=940, s=.62: prop("sh", A.shoes, x, y, s)
LF = lambda x, y, s=1.0, pid="lf": prop(pid, A.leaf, x, y, s)
RG = lambda x, y, pid="rg", s=1.0: prop(pid, A.ring, x, y, s)
WF = lambda x0, x1, top, h=700, pid="wf": prop(pid, lambda q: A.wfront(q, x0, x1, top, h), 0, 0, 1.0)


def LEGS(at, dur, pid="rn", d=.12, what="slap, slap, slap go its feet"):
    n = int(dur / d) | 1; e = "sine.inOut"
    return [("fromto", at, "#{p}%s-lf" % pid, {"rotation": -46, "svgOrigin": "0 -190"}, {"rotation": 44, "duration": d, "yoyo": True, "repeat": n, "ease": e}, what),
            ("fromto", at, "#{p}%s-lb" % pid, {"rotation": 44, "svgOrigin": "0 -190"}, {"rotation": -46, "duration": d, "yoyo": True, "repeat": n, "ease": e}, ""),
            ("fromto", at, "#{p}%s-sp" % pid, {"scaleY": .5, "svgOrigin": "0 0"}, {"scaleY": 1.15, "duration": d, "yoyo": True, "repeat": n, "ease": e}, ""),
            ("to", at, "#{p}%s-in" % pid, {"y": -14, "duration": d, "yoyo": True, "repeat": n, "ease": e}, ""),
            ("to", at, "#{p}%s-af" % pid, {"rotation": 22, "svgOrigin": "128 -330", "duration": d * 2, "yoyo": True, "repeat": int(dur / d / 2) | 1, "ease": e}, ""),
            ("to", at, "#{p}%s-tail" % pid, {"rotation": 7, "svgOrigin": "-30 -190", "duration": d * 3, "yoyo": True, "repeat": int(dur / d / 3) | 1, "ease": e}, "")]
def GO(at, pid, dx, d, dy=0, ease="none", what="across the water it runs"): return ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)
def SPLASH(at, pid="sp", hold=.5, what="SPLOSH"): return [("fromto", at, "#{p}%s-in" % pid, {"scale": 0, "svgOrigin": "0 0"}, {"scale": 1, "duration": .22, "ease": "back.out(2)"}, what),
                                                         ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .3, "delay": .22 + hold}, "")]
def NODL(at, n=1, pid="si", a=12, what="the basilisk nods"): return ("to", at, "#{p}%s-hd" % pid, {"rotation": a, "svgOrigin": "0 0", "duration": .24, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def TILT(at, a, pid="si", what="it tilts its head"): return ("to", at, "#{p}%s-hd" % pid, {"rotation": a, "svgOrigin": "0 0", "duration": .5, "ease": "sine.inOut"}, what)
def BLK(at, pid="si"): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "it blinks")
def TAILL(at, dur, pid="si"): return ("to", at, "#{p}%s-tail" % pid, {"rotation": 9, "svgOrigin": "-130 -90", "duration": .5, "yoyo": True, "repeat": int(dur / .5) | 1, "ease": "sine.inOut"}, "its long tail waves")
def FOOT(at, n=2, pid="si"): return ("to", at, "#{p}%s-toe" % pid, {"rotation": -34, "svgOrigin": "-70 -86", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "it lifts a foot to show")
def RINGS(at, pid="rg", n=2): return [("fromto", 0.02, "#{p}%s_w" % pid, {"opacity": 0}, {"opacity": 0, "duration": .02}, ""), ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": .05}, ""),
                                      ("fromto", at, "#{p}%s-in" % pid, {"opacity": 1, "scale": .3, "svgOrigin": "0 0"}, {"opacity": .1, "scale": 1.7, "duration": 1.4, "repeat": n, "ease": "sine.inOut"}, "rings on the water")]
def MTAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 14, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def FLIPFLAP(at, dur): return [("to", at, "#{p}sh-l", {"rotation": 14, "svgOrigin": "-60 0", "duration": .2, "yoyo": True, "repeat": int(dur / .2) | 1, "ease": "sine.inOut"}, "flip, flap"),
                               ("to", at, "#{p}sh-r", {"rotation": -14, "svgOrigin": "60 0", "duration": .2, "delay": .2, "yoyo": True, "repeat": int(dur / .2 - 1) | 1, "ease": "sine.inOut"}, "")]
def SWINGALONG(at, dur, dx, d=.42):
    """hand over hand along the branch"""
    n = int(dur / d) | 1; e = "sine.inOut"
    return [("fromto", at, "#{p}mango-sw", {"rotation": -13, "svgOrigin": "0 -486"}, {"rotation": 13, "duration": d, "yoyo": True, "repeat": n, "ease": e}, "swing, swing, hand over hand"),
            ("fromto", at, "#{p}mango-al", {"rotation": -16, "svgOrigin": "-58 -206"}, {"rotation": 10, "duration": d, "yoyo": True, "repeat": n, "ease": e}, ""),
            ("fromto", at, "#{p}mango-ar", {"rotation": -10, "svgOrigin": "58 -206"}, {"rotation": 16, "duration": d, "yoyo": True, "repeat": n, "ease": e}, ""),
            *([("to", at, "#{p}mango_w", {"x": "+=%d" % dx, "duration": dur, "ease": "none"}, "")] if dx else [])]
def HANGSW(at, dur): return ("fromto", at, "#{p}mango-swing", {"rotation": -9, "svgOrigin": "0 0"}, {"rotation": 9, "duration": .625, "yoyo": True, "repeat": int(dur / .625) | 1, "ease": "sine.inOut"}, "she swings by her tail")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C F G C (bar by bar: G E C E | A F C | D G B D | C G E).
REFRAIN = {"bpm": 96, "chords": "C F G C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 C4:1 E4:1 A4:1 F4:1 C5:1", "rest": 1},
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "D4:1 G4:1 B4:1 D5:1 C5:1 G4:1 E4:1", "rest": 1}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Slap, slap, over the pool you go! Swing, swing, I'm up high, and you're below! You on your toes, and me on my tail, off we fly like a boat with a sail!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Who ran on top of the water? A basilisk, or a bicycle?", "right": "BASILISK", "wrong": ["BICYCLE"],
     "rev": ("A basilisk! A bright green lizard.", "BASILISK!")},
    {"q": "What do a basilisk's long toes have? Little flaps, or little bells?", "right": "FLAPS", "wrong": ["BELLS"],
     "rev": ("Little flaps of skin, and they spread out wide!", "FLAPS!")},
    {"q": "Which legs did the basilisk run on? Its two back legs, or its ears?", "right": "BACK LEGS", "wrong": ["EARS"],
     "rev": ("Its two back legs. Slap, slap, slap!", "BACK LEGS!")},
    {"q": "What can hold up a spider monkey? Her strong tail, or a balloon?", "right": "TAIL", "wrong": ["BALLOON"],
     "rev": ("Her strong, strong tail. Look, no hands!", "HER TAIL!")},
    {"q": "What did Mango make her water shoes from? Big leaves, or pancakes?", "right": "LEAVES", "wrong": ["PANCAKES"],
     "rev": ("Two giant leaves. Flip, flap, flop!", "LEAVES!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

LP = [MA(330), MI(560, 560)]
PP = [MA(420, 940), MI(700, 560)]
ML = [MA(430), MS(650)]
RB = [MA(1630), MI(1420, 560)]                                # the right bank
EVE = [MA(730, 104, .5), MI(510, 50, .5)]
PUD = (1180, 962)                                             # the middle of the puddle

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the runner itself, big, right across the top of the pool
    S("lilypool", (900, 680, 1480), "Who is running on top of the water? Look, Milo! It isn't swimming, and it isn't floating. It's running!", who="mango", q=True, beat="hook", tag="hook: across the water it runs",
      cam2=(900, 680, 1410), actors=LP, hide=["milo"], props=[RN(760, .8), RL(1950, .8)],
      fx=[*LEGS(0.02, 9.5), GO(0.02, "rn", 1500, 3.0), *LEGS(0.02, 9.5, "rl", what=""), GO(3.0, "rl", -1250, 3.9, what="and back again"), ("word", "w:running", "WHO?", {"x": 841, "y": 412, "size": 82, "cls": "sun", "hold": 3.0}), F(0.02, "wow"), HOP("w:Look,"), ARM("w:Milo!", "r", -95), ARM("w:floating.", "r", 0), HOP("w:running!")],
      words=[("w:running!:2", "IT'S RUNNING!", .77, .2, .52, "pill")]),
    S("lilypool", MB("lilypool", 820, stage=LP), "I'm Milo the bluebird, and every time I put a toe in the water, my toe gets wet!", beat="hook", tag="hook: Milo",
      actors=LP, hide=["mango"], fx=[F(0.02, "wow", "milo"), HOP("w:Milo", "milo"), FLAP("w:time", 3), FLY("w:water,", 580, 590, .8), HOP("w:wet!", "milo")],
      words=[("w:Milo", "MILO!", .26, .32, .8, "sun"), ("w:wet!", "SO WET!", .77, .34, .6, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL
    S("lilypool", WP, "All morning long, the little green runner has been zipping over the jungle pool. Pat, pat, pat, from one side to the other.", trans="iris", beat="goal", tag="all morning long it runs",
      cam2=WP2, actors=[MA(290), MI(420, 520)], props=[RL(2050, .55), RN(640, .55)],
      fx=[*LEGS(0.02, 11), *LEGS(0.02, 11, "rl", what=""), ("fromto", 0.02, "#{p}rn_w", {"opacity": 0}, {"opacity": 0, "duration": .02}, ""), GO(0.1, "rl", -1410, 4.9, what="over it zips"), ("to", 5.0, "#{p}rl_w", {"opacity": 0, "duration": .02}, ""), ("to", 5.0, "#{p}rn_w", {"opacity": 1, "duration": .02}, "it turns round"), GO(5.0, "rn", 1500, 4.4, what="and back it goes"), F(0.02, "wow"), MTAIL("w:zipping", 5), FLY("w:Pat,", 400, 470, 1.0), HOP("w:other.")],
      words=[("w:zipping", "ZIP!", .5, .24, .8, "sun"), ("w:Pat,", "PAT, PAT, PAT!", .5, .4, .5, "pill")]),
    S("lilypool", MC("lilypool", 780, stage=LP), "I want to do that! Imagine it, Milo. Me, dancing over the water, without even getting my tail wet!", who="mango", beat="goal", tag="Mango: I want to do that",
      actors=LP, hide=["milo"], fx=[F(0.02, "happy"), HOP("w:want"), ARM("w:Me,", "l", 95), ARM("w:Me,", "r", -95), ("sway", "w:dancing", "mango", 6, 4), MTAIL("w:tail", 5), ARM("w:wet!", "l", 0), ARM("w:wet!", "r", 0)],
      words=[("w:that!", "ME TOO!", .76, .28, .65, "sun"), ("w:tail", "A DRY TAIL!", .76, .44, .46, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: her feet go straight to the bottom
    S("puddlepath", WD, "But a whole pool is a lot of water. So Mango finds a nice, shallow puddle to practise in, and takes a big run-up.", trans="iris", beat="obstacle1", tag="a shallow puddle to practise in",
      cam2=WD2, actors=[MA(160, 940), MI(620, 520)], fx=[F(0.02, "happy"), ("walk", 0.1, "mango", 380, 2.8), FLY(0.2, 1000, 560, 2.6), HOP("w:shallow"), ("walk", "w:takes", "mango", -240, 1.6), F("w:run-up.", "wow")],
      words=[("w:shallow", "JUST A PUDDLE", .8, .28, .5, "pill"), ("w:big", "READY...", .3, .4, .65, "sun")]),
    S("puddlepath", (1010, 740, 1300), "Pitter, patter, pitter, patter, splosh! Her feet go straight down to the bottom.", beat="obstacle1", tag="splosh: straight to the bottom",
      cam2=(1080, 750, 1200), actors=[MA(470, 940), MI(1500, 560)], hide=["milo"], props=[prop("pf", A.pfront, 1180, 968, .8), SPL(1180, 975, .68)],
      fx=[F(0.02, "happy"), ("walk", 0.05, "mango", 710, 2.75), *SPLASH("w:splosh!", hold=.7), ("to", "w:splosh!", "#{p}mango_w", {"y": "+=24", "duration": .15}, "her feet hit the bottom"), F("w:splosh!", "wow"), HOP("w:bottom.")],
      words=[("w:Pitter,", "PITTER, PATTER!", .32, .24, .5, "pill"), ("w:splosh!", "SPLOSH!", .72, .2, .85, "sun")]),
    S("puddlepath", MC("puddlepath", 780, stage=[MA(1180, 962)]), "Well, my toes found some lovely mud down there. Maybe I just wasn't quick enough!", who="mango", beat="obstacle1", tag="Mango: maybe I wasn't quick enough",
      actors=[MA(1180, 962)], props=[prop("pf", A.pfront, 1180, 968, .8)], fx=[F(0.02, "happy"), ("sway", "w:toes", "mango", 4, 4), F("w:mud", "wow"), ARM("w:quick", "r", -100), ARM("w:enough!", "r", 0), HOP("w:enough!")],
      words=[("w:mud", "MUDDY TOES!", .76, .28, .5, "sun"), ("w:quick", "FASTER!", .76, .44, .55, "pill")]),
    S("puddlepath", WD, "So she tries it faster. Splosh! And faster still. Splosh! And now it isn't only Mango who's dripping.", beat="obstacle1", tag="faster, and faster still",
      cam2=WD2, actors=[MA(480, 940), MI(1500, 600)], props=[prop("pf", A.pfront, 1180, 968, .8), SPL(1180, 975, 1.0), SPL(1180, 975, 1.35, "s2"), prop("dr", A.drops, 1510, 560, .9)],
      fx=[F(0.02, "happy"), ("fromto", 0.02, "#{p}dr", {"opacity": 0}, {"opacity": 0, "duration": .02}, ""), ("walk", 0.05, "mango", 700, 1.9), *SPLASH("w:Splosh!", hold=.4), ("to", "w:Splosh!", "#{p}mango_w", {"y": "+=24", "duration": .15}, ""), ("walk", "e:Splosh!", "mango", -460, .7), ("walk", "w:still.", "mango", 460, .8), *SPLASH("w:Splosh!:2", "s2", .6, "SPLOSH again"),
          F("w:Splosh!:2", "wow", "milo"), F("w:Splosh!:2", "wow"), ("to", "w:now", "#{p}dr", {"opacity": 1, "duration": .1}, "Milo is dripping"), ("to", "w:now", "#{p}dr-d0,#{p}dr-d1,#{p}dr-d2,#{p}dr-d3,#{p}dr-d4", {"y": 90, "opacity": .2, "duration": .6, "stagger": .12, "repeat": 5}, "drip, drip"), ("sway", "w:only", "milo", 7, 4)],
      words=[("w:Splosh!", "SPLOSH!", .3, .24, .6, "pill"), ("w:Splosh!:2", "SPLOSH!", .6, .2, .8, "sun"), ("w:dripping.", "DRIP, DRIP!", .85, .56, .46, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: big leaf shoes that trip each other up
    S("puddlepath", MB("puddlepath", 820, stage=PP), "I had a good look at that runner's feet, Mango. They're ever so long! Perhaps yours are just too small.", beat="obstacle2", tag="Milo: its feet are long",
      actors=PP, hide=["mango"], fx=[F(0.02, "happy", "milo"), HOP("w:look", "milo"), FLAP("w:long!", 4), FLY("w:Perhaps", 720, 600, .8), HOP("w:small.", "milo")],
      words=[("w:long!", "LONG FEET", .27, .32, .55, "sun"), ("w:small.", "TOO SMALL?", .78, .34, .5, "pill")]),
    S("puddlepath", (560, 760, 1000), "Then I'll make them bigger! Two giant leaves, and a bit of twirly vine. Ta-da! Water shoes!", who="mango", beat="obstacle2", tag="Mango: water shoes",
      cam2=(560, 770, 900), actors=PP, hide=["milo"], props=[SH(420)],
      fx=[F(0.02, "happy"), HOP("w:bigger!"), ("fromto", "w:giant", "#{p}sh_w", {"opacity": 0}, {"opacity": 1, "duration": .3}, "two giant leaves"), ARM("w:Ta-da!", "l", 100), ARM("w:Ta-da!", "r", -100), *FLIPFLAP("w:Water", 1.4)],
      words=[("w:giant", "TWO LEAVES", .74, .28, .52, "pill"), ("w:Water", "WATER SHOES!", .74, .44, .52, "sun")]),
    S("puddlepath", WD, "Flip, flap, flip, flap, down the path she goes. But then the left shoe steps on the right shoe...", beat="obstacle2", tag="flip, flap: one shoe on the other",
      cam2=(1040, 700, 1400), actors=[MA(300, 940), MI(1040, 520)], props=[SH(300)],
      fx=[F(0.02, "happy"), *FLIPFLAP(0.05, 5.4), GO(0.05, "sh", 700, 5.2, what=""), ("walk", 0.05, "mango", 700, 5.2), FLY(0.05, 1330, 570, 5.0), F("w:steps", "wow"), ("sway", "w:steps", "mango", 12, 4), ("to", "w:steps", "#{p}sh-l", {"x": 60, "duration": .4}, "one shoe steps on the other"), ARM("w:right", "l", 80), ARM("w:right", "r", -80)],
      words=[("w:Flip,", "FLIP, FLAP!", .3, .26, .6, "sun"), ("w:steps", "OH, OH!", .55, .31, .6, "pill")]),
    S("puddlepath", (1150, 760, 1100), "...and down she sits, right in the middle of the puddle, with a big green leaf on her head.", beat="obstacle2", tag="down she sits in the puddle",
      cam2=(1160, 770, 960), actors=[MA(1180, 850)], props=[prop("pf", A.pfront, 1180, 976, 1.0), LF(1190, 756, .62), SPL(1180, 985, .85), LF(930, 975, .5, "l2")],
      fx=[F(0.02, "wow"), ("to", 0.05, "#{p}mango_w", {"y": "+=170", "duration": .35, "ease": "power2.in"}, "down she sits"), *SPLASH(0.36, hold=1.0), ("fromto", 0.02, "#{p}lf_w", {"opacity": 0, "y": 380}, {"y": 758 + 26, "opacity": 1, "duration": .9, "delay": 1.3, "ease": "bounce.out"}, "a leaf floats down on her head"),
          ("to", 0.4, "#{p}l2-in", {"rotation": 8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the other leaf floats"), F("w:puddle,", "happy"), ("sway", "w:leaf", "mango", 3, 4)],
      words=[("w:down", "PLOP!", .24, .26, .9, "sun")]),
    S("puddlepath", C("puddlepath", "mango", "head", 760, 150, 30, stage=[MA(1180, 1020)]), "Ha ha! It's a terrible shoe, Milo. But it's a wonderful hat!", who="mango", beat="obstacle2", tag="Mango: a wonderful hat",
      actors=[MA(1180, 1020)], props=[prop("pf", A.pfront, 1180, 976, 1.0), LF(1190, 784, .62)], fx=[F(0.02, "happy"), ("sway", "w:Ha", "mango", 3, 6), ("to", "w:Ha", "#{p}lf-in", {"y": -8, "rotation": 4, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 9}, "the leaf hat bounces"), ARM("w:hat!", "r", -100)],
      words=[("w:terrible", "BAD SHOE!", .77, .3, .5, "pill"), ("w:hat!", "NICE HAT!", .77, .46, .6, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: the runner is shy and slips under the water
    S("lilypool", WP, "So there's only one thing left to do, and that's to ask. Back they hurry to the pool, just in time to see it whizz by.", trans="iris", beat="obstacle3", tag="back to the pool to ask",
      cam2=WP2, actors=[MA(-140), MI(-60, 480)], props=[RL(2100, .6)],
      fx=[F(0.02, "happy"), ("walk", 0.05, "mango", 460, 3.6), FLY(0.05, 560, 500, 3.4), *LEGS(0.02, 10, "rl"), GO("w:hurry", "rl", -1150, 4.6, what="there it goes again"), F("w:see", "wow"), HOP("w:whizz")],
      words=[("w:ask.", "LET'S ASK!", .5, .24, .6, "sun"), ("w:whizz", "WHIZZ!", .7, .36, .6, "pill")]),
    S("lilypool", MC("lilypool", 780, stage=LP), "Excuse me! Hello! You, with the marvellous feet! How do you do that?", who="mango", beat="obstacle3", tag="Mango shouts hello",
      actors=LP, hide=["milo"], fx=[F(0.02, "wow"), HOP("w:me!"), ARM("w:Hello!", "r", -110), ARM("w:Hello!", "l", 110), HOP("w:marvellous"), ARM("w:that?", "r", 0), ARM("w:that?", "l", 0)],
      words=[("w:Hello!", "HELLO!", .76, .28, .9, "sun"), ("w:How", "HOW?", .76, .46, .6, "pill")]),
    S("lilypool", (1000, 740, 1200), "But the little runner is shy, and that was a very big hello. Plip! Under the water it goes, and only the rings are left.", beat="obstacle3", tag="plip: under the water it goes",
      cam2=(1000, 760, 1080), actors=LP, hide=["mango", "milo"], props=[RN(700, .6), WF(470, 1470, 872), RG(1020, 885)],
      fx=[*LEGS(0.02, 2.0), GO(0.02, "rn", 300, 2.1), ("to", 2.3, "#{p}rn-lf,#{p}rn-lb", {"rotation": 0, "duration": .25}, ""), ("to", 2.3, "#{p}rn-hd", {"rotation": -10, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3}, "it stops and looks"), ("to", "w:Plip!", "#{p}rn_w", {"y": "+=460", "duration": .8, "ease": "power2.in"}, "plip, under it slips"), *RINGS("w:Under", n=4)],
      words=[("w:shy,", "SHY", .2, .32, .7, "pill"), ("w:Plip!", "PLIP!", .4, .2, .9, "sun")]),
    S("paper_blue", (960, 596, 1700), "It's a very good swimmer, too. It can stay down there for more than ten minutes, as quiet as a pebble.", trans="iris", beat="fact", tag="fact: under water for ten minutes",
      cam2=(968, 602, 1650), props=[prop("db", A.diveboard, 960, 540, 1.0)],
      fx=[("fromto", 0.02 + .35 * k, "#{p}db-b%d" % k, {"y": 0, "opacity": 1}, {"y": -120 + 14 * k, "opacity": 0, "duration": 1.7, "repeat": 4, "ease": "sine.in"}, "bubbles" if k == 0 else "") for k in range(6)] +
         [("to", "w:stay", "#{p}db-hand", {"rotation": 60, "svgOrigin": "540 -210", "duration": 2.4, "ease": "none"}, "ten minutes go by on the clock"), BLK("w:quiet", "dbz"), ("to", 0.3, "#{p}dbz-tail", {"rotation": 8, "svgOrigin": "-130 -90", "duration": .8, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "")],
      words=[("w:swimmer,", "A GREAT SWIMMER", .29, .32, .4, "sun"), ("w:ten", "MORE THAN 10 MINUTES!", .28, .45, .36, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT
    S("mosslog", (900, 680, 1560), "So they sit down by a mossy log, and wait. A leaf floats past. And after a long, long while, another leaf.", trans="iris", beat="low", tag="waiting by the mossy log",
      cam2=(920, 690, 1460), actors=ML, props=[LF(1560, 900, .42), LF(1830, 930, .42, "l2")],
      fx=[F(0.02, "sad"), GO("w:leaf", "lf", 330, 5.0, what="a leaf floats past"), GO("w:after", "l2", -300, 3.2, what="another leaf"), ("sway", "w:wait.", "milo", 4, 4), MTAIL("w:long,", 3), HOP("w:another", "milo")],
      words=[("w:wait.", "WAITING...", .62, .26, .55, "pill")]),
    S("mosslog", MC("mosslog", 800, stage=ML), "I can't run on water. My shoes are only hats. And I shouted at the one who knows how it's done.", who="mango", beat="low", tag="Mango: I shouted",
      actors=ML, hide=["milo"], fx=[F(0.02, "sad"), ("to", "w:shoes", "#{p}mango", {"rotation": 3, "svgOrigin": "0 0", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Mango droops"), ("to", "w:shouted", "#{p}mango-tail", {"rotation": 26, "svgOrigin": "40 -80", "duration": .8}, "her tail droops")],
      words=[("w:shouted", "OH DEAR", .76, .3, .5, "pill")]),
    S("mosslog", MB("mosslog", 800, stage=ML), "Then let's try a very small hello. The kind you say with a whisper, and a smile.", beat="low", tag="Milo: a very small hello",
      actors=ML, hide=["mango"], fx=[F(0.02, "happy", "milo"), HOP("w:small", "milo"), ("sway", "w:whisper,", "milo", 5, 4), FLAP("w:smile.", 2)],
      words=[("w:small", "A SMALL HELLO", .25, .32, .42, "sun"), ("w:whisper,", "SHHH...", .78, .36, .5, "pill")]),
    # ------------------------------------------------------------ SOLUTION: the whisper works; the basilisk shows how
    S("mosslog", MC("mosslog", 760, stage=ML), "Hello, down there. I'm Mango. I think you're the best runner in the whole jungle.", who="mango", beat="solution", tag="Mango whispers",
      actors=ML, hide=["milo"], fx=[F(0.02, "happy"), ("to", 0.1, "#{p}mango", {"rotation": 5, "svgOrigin": "0 0", "duration": .6}, "she leans over the log"), ARM("w:Mango.", "r", -40), ARM("w:best", "r", 0), MTAIL("w:whole", 4)],
      words=[("w:Hello,", "hello...", .76, .3, .5, "pill"), ("w:best", "THE BEST!", .76, .46, .5, "sun")]),
    S("mosslog", (1640, 790, 940), "And up, just past the end of the log, come two bright eyes, and a fancy green crest.", beat="solution", tag="two bright eyes and a crest",
      cam2=(1650, 790, 860), actors=ML, hide=["mango", "milo"], props=[RG(1780, 905, s=.8), prop("si", A.peeker, 1780, 905, .75)],
      fx=[*RINGS(0.1), ("fromto", "w:up,", "#{p}si-up", {"y": 380}, {"y": 118, "duration": 2.2, "ease": "sine.out"}, "up come two eyes"), BLK("w:eyes,"), NODL("w:crest.", 2, what="the crest wiggles")],
      words=[("w:eyes,", "PEEK!", .22, .3, .7, "sun"), ("w:crest.", "A CREST!", .22, .47, .5, "pill")]),
    S("mosslog", (1180, 700, 1300), "Out it hops, onto the soft moss. It's a basilisk, a bright green lizard who lives in the rainforest, close to the water.", beat="fact", tag="fact: a basilisk",
      cam2=(1140, 700, 1160), actors=ML, hide=["mango", "milo"], props=[SL(1780, 1000, .75), SPL(1780, 905, .7)],
      fx=[*SPLASH(0.1, hold=.3), ("to", 0.1, "#{p}si_w", {"keyframes": [{"x": 1420, "y": 640, "duration": .35, "ease": "power1.out"}, {"x": 1150, "y": LOG + 6, "duration": .35, "ease": "power1.in"}]}, "out it hops onto the log"), BLK("w:basilisk,"), NODL("w:lizard", 1), TAILL("w:bright", 6), TILT("w:close", -8)],
      words=[("w:basilisk,", "A BASILISK!", .77, .22, .65, "sun"), ("w:lizard", "A GREEN LIZARD", .78, .37, .42, "pill")]),
    S("mosslog", (780, 720, 1500), "A basilisk! Would you show me your lovely long feet? Please?", who="mango", beat="solution", tag="Mango: would you show me your feet",
      cam2=(790, 730, 1400), actors=ML, hide=["milo"], props=[SL()], fx=[F(0.02, "happy"), HOP("w:basilisk!"), ARM("w:show", "r", -60), BLK("w:lovely"), NODL("w:Please?", 2), FOOT("w:feet?", 2), ARM("w:Please?", "r", 0), TAILL(0.2, 5)],
      words=[("w:Please?", "PLEASE?", .5, .26, .65, "sun")]),
    S("paper_blue", (960, 596, 1700), "What toes! And all along each one, there are little flaps of skin. In the water, whoosh, they spread out wide.", trans="iris", beat="fact", tag="fact: long toes with flaps of skin",
      cam2=(968, 602, 1650), props=[prop("tb", A.toeboard, 960, 540, 1.0)],
      fx=[("fromto", "w:whoosh,", "#{p}tb-f%d" % k, {"scaleY": .22, "svgOrigin": "0 0"}, {"scaleY": 1, "duration": .5, "delay": .08 * k, "ease": "back.out(2)"}, "the flaps spread out" if k == 0 else "") for k in range(5)] +
         [("to", 0.2, "#{p}tb-foot", {"rotation": 4, "svgOrigin": "-560 -40", "duration": .7, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "the foot waves")],
      words=[("w:toes!", "LONG TOES!", .26, .24, .5, "sun"), ("w:flaps", "FLAPS OF SKIN", .27, .72, .42, "pill")]),
    S("paper_blue", (960, 596, 1700), "Slap! The foot hits the water so hard, it makes a pocket of air. And up comes the foot, before the water closes again.", beat="fact", tag="fact: slap, a pocket of air",
      cam2=(960, 602, 1650), props=[prop("sb", A.slapboard, 960, 540, 1.0)],
      fx=[("fromto", "w:Slap!", "#{p}sb-foot", {"y": -90}, {"y": 200, "duration": .16, "ease": "power2.in"}, "slap"), ("fromto", "w:Slap!", "#{p}sb-cav", {"scale": 0, "svgOrigin": "0 -40"}, {"scale": 1, "duration": .4, "delay": .12, "ease": "back.out(1.4)"}, "a pocket of air"),
          ("to", "w:Slap!", "#{p}sb-dr", {"opacity": 1, "y": -50, "duration": .3, "delay": .12, "yoyo": True, "repeat": 1}, "drops fly up"), ("to", "w:pocket", "#{p}sb-cav", {"scale": 1.08, "svgOrigin": "0 -40", "duration": .25, "yoyo": True, "repeat": 3}, "the pocket of air"),
          ("to", "w:up", "#{p}sb-foot", {"y": -90, "duration": .5, "ease": "power2.out"}, "up comes the foot"), ("to", "w:closes", "#{p}sb-cav", {"scaleY": 0, "scaleX": .3, "svgOrigin": "0 -40", "duration": .45, "ease": "power2.in"}, "the water closes")],
      words=[("w:Slap!", "SLAP!", .77, .24, .8, "sun"), ("w:air.", "AIR!", .77, .42, .6, "pill"), ("w:up", "UP!", .23, .3, .7, "sun")]),
    S("lilypool", (900, 690, 1300), "Then off again, slap, slap, slap, slap, on its two back legs, with its long tail stretched out behind to help it balance.", trans="iris", beat="fact", tag="fact: two back legs and a long tail",
      cam2=(1080, 690, 1200), actors=LP, hide=["mango", "milo"], props=[RN(420, .78)], fx=[*LEGS(0.02, 11), GO(0.02, "rn", 900, 9.0)],
      words=[("w:two", "TWO BACK LEGS", .3, .2, .46, "sun"), ("w:tail", "A LONG TAIL", .24, .34, .42, "pill")]),
    # ------------------------------------------------------------ Mango's own idea
    S("lilypool", (380, 800, 900), "So that's how! But my toes don't have any flaps, Milo. My toes are made for holding on.", who="mango", beat="solution", tag="Mango: my toes are for holding on",
      cam2=(400, 790, 820), actors=[MA(330), MI(660, 640)], hide=["milo"], fx=[F(0.02, "wow"), F("w:don't", "sad"), ("to", "w:toes:2", "#{p}mango", {"y": -20, "duration": .2, "yoyo": True, "repeat": 3}, "she wiggles her toes"), F("w:holding", "wow"), ARM("w:on.", "r", -110)],
      words=[("w:flaps,", "NO FLAPS", .74, .3, .5, "pill"), ("w:holding", "HOLDING ON", .74, .46, .5, "sun")]),
    S("lilypool", MC("lilypool", 780, stage=LP), "Holding on! Oh, Milo, look up! That branch goes all the way across!", who="mango", beat="solution", tag="Mango's idea: the long branch",
      actors=LP, hide=["milo"], fx=[F(0.02, "wow"), HOP(0.2), ARM("w:up!", "r", -115), ARM("w:up!", "l", 115), F("w:branch", "happy"), MTAIL("w:all", 5), HOP("w:across!")],
      words=[("w:up!", "LOOK UP!", .76, .26, .65, "sun"), ("w:across!", "ALL THE WAY!", .76, .43, .5, "pill")]),
    S("lilypool", (960, 330, 1160), "Up the tree she goes, and out along the branch. A spider monkey's tail is so strong, it can hold up her whole body.", beat="fact", tag="fact: the tail holds her up",
      cam2=(960, 340, 1040), actors=[MH(960)], fx=[F(0.02, "happy"), HANGSW(0.02, 9), ARM("w:strong,", "l", 70), ARM("w:strong,", "r", -70), ARM("w:body.", "l", 30), ARM("w:body.", "r", -30), HOP("w:whole")],
      words=[("w:tail", "A STRONG TAIL!", .24, .34, .46, "sun"), ("w:hold", "NO HANDS!", .77, .34, .5, "pill")]),
    S("lilypool", MB("lilypool", 860, stage=[MI(760, 600)]), "Swinger, ready? Runner, ready? Three, two, one, go!", beat="solution", tag="Milo: ready, go",
      actors=[MI(760, 600)], fx=[F(0.02, "happy", "milo"), HOP("w:Swinger,", "milo"), HOP("w:Runner,", "milo"), FLAP("w:Three,", 5), FLY("w:go!", 760, 520, .5)],
      words=[("w:Three,", "3", .7, .27, .5, "pill"), ("w:two,", "2", .8, .27, .5, "pill"), ("w:one,", "1", .9, .27, .5, "pill"), ("w:go!", "GO!", .82, .5, 1.1, "sun")]),
    S("lilypool", WP, "Slap, slap, slap, goes the basilisk down below. Swing, swing, swing, goes Mango up above, hand over hand over hand!", beat="solution", tag="the race: below and above",
      cam2=WP2, actors=[MU(430)], props=[RN(480, .6)], fx=[F(0.02, "happy"), *LEGS(0.02, 11), GO(0.02, "rn", 520, 9.0), *SWINGALONG(0.02, 9.0, 520)],
      words=[("w:slap,:2", "SLAP, SLAP!", .77, .56, .5, "sun"), ("w:swing,:2", "SWING, SWING!", .77, .34, .5, "pill")]),
    S("lilypool", (1000, 598, 1820), "The basilisk is in front! No, it's Mango! No, it's the basilisk! Oh, they're side by side!", beat="solution", tag="the race: side by side",
      cam2=(1080, 594, 1740), actors=[MU(860)], props=[RN(860, .6)],
      fx=[F(0.02, "wow"), *LEGS(0.02, 9), *SWINGALONG(0.02, 8.0, 0), ("to", 0.02, "#{p}rn_w", {"x": 1080, "duration": 1.6}, "the basilisk is in front"), ("to", "w:Mango!", "#{p}mango_w", {"x": 1260, "duration": 1.2}, "Mango is in front"), ("to", "w:basilisk!:2", "#{p}rn_w", {"x": 1380, "duration": 1.2}, "the basilisk again"),
          ("to", "w:side", "#{p}mango_w", {"x": 1420, "duration": .9}, "side by side")],
      words=[("w:front!", "IN FRONT!", .22, .5, .5, "pill"), ("w:side", "SIDE BY SIDE!", .24, .64, .5, "sun")]),
    S("lilypool", (1640, 700, 1340), "And they reach the other side together! One with wet toes, and one with a perfectly dry tail.", beat="solution", tag="both on the other side",
      cam2=(1650, 710, 1250), actors=[MA(1630, 560), MI(1230, 640)], props=[SL(1960, 936, .62)],
      fx=[F(0.02, "happy"), ("to", 0.05, "#{p}mango_w", {"y": G, "duration": .5, "ease": "bounce.out"}, "Mango drops down onto the bank"), HOP("w:together!"), NODL("w:together!", 2), FOOT("w:wet", 2), MTAIL("w:dry", 7), FLAP("w:together!", 4), BLK("w:perfectly"), ARM("w:together!", "l", 100), ARM("w:together!", "r", -100), ARM("w:perfectly", "l", 0), ARM("w:perfectly", "r", 0)],
      words=[("w:together!", "TOGETHER!", .5, .18, .65, "sun"), ("w:dry", "A DRY TAIL!", .5, .34, .44, "pill")]),
    S("lilypool", MC("lilypool", 780, stage=RB), "We did it! You went your way, and I went mine, and we both got here!", who="mango", beat="solution", tag="Mango: your way and mine",
      actors=RB, hide=["milo"], fx=[F(0.02, "happy"), HOP("w:did"), ARM("w:your", "r", -90), ARM("w:mine,", "r", 0), ARM("w:mine,", "l", 90), HOP("w:here!"), MTAIL("w:both", 5)],
      words=[("w:your", "YOUR WAY", .77, .28, .5, "pill"), ("w:mine,", "MY WAY!", .77, .45, .6, "sun")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("lilypool", (1680, 705, 1300), RHYME, who="mango", beat="solution", tag="the slap and swing rhyme",
      cam2=(1690, 712, 1230), actors=RB, hide=["milo"], props=[SL(1960, 936, .62)],
      fx=[F(0.02, "happy"), ("sway", "w:Slap,", "mango", 5, 6), FOOT("w:Slap,", 2), ARM("w:Swing,", "r", -110), ARM("w:Swing,", "l", 110), NODL("w:below!", 1), ARM("w:toes,", "r", 0), ARM("w:toes,", "l", 0), FOOT("w:toes,", 2), MTAIL("w:tail,", 7), HOP("w:fly"), NODL("w:sail!", 2)],
      words=[("w:slap,", "SLAP, SLAP!", .27, .33, .42, "sun"), ("w:swing,", "SWING, SWING!", .73, .24, .42, "pill")]),
    S("lilypool", WP, who="", sing=SING_PLAY, beat="song", tag="song: the slap and swing tune", cam2=WP2,
      actors=[MU(430), MS(180, G + 6)], props=[RN(560, .6)],
      fx=[*LEGS(0.02, 10, d=.15625), GO(TB(0), "rn", 800, 9.6), *SWINGALONG(TB(0), 9.6, 980, .625), HOP(TB(2), "milo"), HOP(TB(6), "milo"), HOP(TB(10), "milo"), HOP(TB(14), "milo"),
          ("word", TB(0), "SLAP, SLAP!", {"x": 1430, "y": 560, "size": 80, "cls": "sun", "hold": 4.6})],
      words=[(TB(8), "SWING, SWING!", .27, .5, .55, "pill")]),
    # ------------------------------------------------------------ WARM ENDING
    S("pool_eve", (960, 130, 1300), "When the sky turns pink, the basilisk climbs up into the trees. That's where it sleeps at night. And guess whose branch it likes best?", trans="iris", beat="ending", tag="at night it sleeps in the trees",
      cam2=(960, 120, 1160), actors=EVE, props=[SL(1560, 102, .6)],
      fx=[F(0.02, "happy"), GO(0.05, "si", -470, 5.0, what="the basilisk climbs along the branch"), TAILL(0.05, 6), BLK("w:sleeps"), MTAIL("w:night.", 5), NODL("w:best?", 1), HOP("w:best?")],
      words=[("w:pink,", "A PINK SKY", .7, .72, .46, "pill"), ("w:sleeps", "SLEEPY TIME", .3, .72, .46, "sun")]),
    S("pool_eve", (900, 10, 1020), "Mine! There's plenty of room for you. And for your toes.", who="mango", beat="ending", tag="Mango: plenty of room",
      cam2=(915, 10, 950), actors=EVE, hide=["milo"], props=[SL(1090, 102, .6)], fx=[F(0.02, "happy"), HOP("w:Mine!"), ARM("w:room", "r", -80), ARM("w:toes.", "r", 0), BLK("w:room"), FOOT("w:toes.", 1), MTAIL("w:you.", 4)],
      words=[("w:Mine!", "MINE!", .47, .2, .6, "sun")]),
    S("pool_eve", (560, 790, 1000), "And I think I'll have one tiny little try. Just one toe... Brrr! Still wet! I'll stick to flying.", beat="ending", tag="Milo tries one toe",
      cam2=(560, 780, 900), actors=[MS(400, 926, .62)], props=[SPL(540, 912, .35), RG(540, 912, s=.6)],
      fx=[F(0.02, "happy", "milo"), HOP("w:try.", "milo"), FLY("w:Just", 500, 912, .9), *SPLASH("w:Brrr!", hold=.4), *RINGS("w:Brrr!"), F("w:Brrr!", "wow", "milo"), ("sway", "w:Brrr!", "milo", 8, 2), FLY("w:Still", 440, 780, .7), FLAP("w:Still", 8)],
      words=[("w:toe...", "ONE TOE...", .76, .3, .5, "pill"), ("w:Brrr!", "BRRR!", .76, .46, .75, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our splishy, splashy race?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .25, 1.0, "sun")], fx=[HOP("w:Quiz", "milo"), HOP("w:remember", "milo"), HOP("w:race?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("mosslog", (900, 640, 1440), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=ML, hide=["milo"], props=[SL()],
                  fx=[F(0.02, "happy"), BLK(0.8), TAILL(0.1, 9), NODL(2.0), MTAIL(2.8, 3), BLK(4.4), TILT(5.2, -8), HOP(6.2), BLK(7.4), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"
    if options[correct] == "LEAVES":
        QUIZ.append(S("puddlepath", (520, 760, 1000), line, beat="quiz", part=0, tag=tag, cam2=(520, 770, 900), actors=[MA(420, 940)], props=[SH(420)],
                      fx=[F(0.02, "happy"), *FLIPFLAP(0.1, 5), HOP(0.4), ARM(0.6, "l", 100), ARM(0.6, "r", -100), HOP(2.2)], words=[(w0, word, .76, .32, .65, "sun")]))
    elif options[correct] == "TAIL":
        QUIZ.append(S("lilypool", (960, 340, 1100), line, beat="quiz", part=0, tag=tag, cam2=(960, 345, 980), actors=[MH(960)],
                      fx=[F(0.02, "happy"), HANGSW(0.02, 6), ARM("w:Look,", "l", 70), ARM("w:Look,", "r", -70)], words=[(w0, word, .24, .34, .6, "sun")]))
    elif options[correct] == "FLAPS":
        QUIZ.append(S("paper_blue", (960, 596, 1700), line, beat="quiz", part=0, tag=tag, cam2=(968, 602, 1650), props=[prop("tb", A.toeboard, 960, 540, 1.0)],
                      fx=[("fromto", "w:spread", "#{p}tb-f%d" % k, {"scaleY": .22, "svgOrigin": "0 0"}, {"scaleY": 1, "duration": .5, "delay": .08 * k, "ease": "back.out(2)"}, "the flaps spread out" if k == 0 else "") for k in range(5)]
                         + [("to", 0.1, "#{p}tb-foot", {"rotation": 4, "svgOrigin": "-560 -40", "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the foot waves")], words=[(w0, word, .27, .26, .6, "sun")]))
    else:
        QUIZ.append(S("lilypool", (960, 690, 1300), line, beat="quiz", part=0, tag=tag, cam2=(960, 690, 1200), actors=LP, hide=["mango", "milo"], props=[RN(560, .78)],
                      fx=[*LEGS(0.02, 6), GO(0.02, "rn", 600, 5.0)], words=[(w0, word, .3, .2, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("mosslog", (900, 680, 1500), "What a splendid, splashy day by the pool! Thank you, Mango, for finding a way of your own.", beat="ending", tag="goodbye friends",
      cam2=(900, 690, 1400), actors=ML, props=[SL()], fx=[F(0.02, "happy"), HOP("w:splendid,", "milo"), TAILL(0.1, 7), HOP("w:Mango,"), NODL("w:Thank", 2), MTAIL("w:way", 5), BLK("w:own.")],
      words=[("w:Thank", "THANK YOU, MANGO!", .55, .22, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[F(0.02, "happy", "milo"), HOP("w:Thank", "milo"), FLAP("w:like", 4), HOP("w:subscribe,", "milo"), FLAP("w:supporting", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the green lizard running upright on the water, splashes at its feet; 2 words, none of the title's words
THUMBS = {
    "za_ep70": {"place": "lilypool", "cam": (960, 640, 1200), "actors": [],
                "props": [(A.thumb_runner, 1010, 905, .95)],
                "words": [("SPLISH,", 420, 210, 190, "sun", -5), ("SPLASH!", 470, 400, 190, "sun", -5)]},
}
