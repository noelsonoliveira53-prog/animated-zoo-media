"""za_ep75 - Milo's Zoo Adventures: "Who Is Doing a Headstand on the Dune?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo the bluebird and a Namib desert fog-basking beetle (a new drawing, no voice: it walks, zips,
blinks and stands on its head). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no
answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN
INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). Frame one shows the animal
itself, big, doing the odd thing (IMPROVE Dec 20 and 21): the black beetle in its headstand on the foggy dune top, a drop on its back.

The story: early in the morning, in the fog, a tiny black beetle climbs to the top of the big dune and stands on its head (the hook);
Sandy wants to find out why (goal). BUT the dune's front is too steep: she climbs, the sand slides, and down she goes, whee (obstacle 1:
too steep; she laughs, nobody is hurt). SO Milo flies up to look, BUT the fog is as thick as milk up there: he cannot see a thing
(obstacle 2: too foggy). SO they wait, the fog thins, and down comes the beetle, BUT it is tiny and fast: it zips past Sandy's feet and
round the back of the dune, gone (obstacle 3: too small and too fast). Low moment: the sun is up, the fog has gone, the dune top is empty
(a little sad, never crying). That night Sandy has her own idea: the beetle went round the BACK of the dune, so the back may be gentle;
tomorrow they go up that way before the fog, and wait quietly at the top. Next morning: up the gentle back, Sandy lies down on the top, the
fog rolls in, the beetle climbs up beside her and does its headstand. Facts as it shows them: it faces into the foggy wind, head down and
back end up; fog drops gather on its back and run down into its mouth: water from the fog; this is the Namib desert, where it hardly ever
rains; the beetle is black all over. Sandy tries a camel "headstand" (front knees down, back end up): fog drops on her eyelashes. Sandy SAYS
the rhyme, then the tune on instruments. Ending: the sun comes up, the fog melts, the beetle zips off down the dune (the callback to the
first morning's zip), and Sandy slides down the steep side on purpose, whee (the callback to obstacle 1). Quiz, goodbye, like-and-subscribe,
the main intro. Nobody is hurt, lost, crying, trapped or chased; Sandy's slide is a gentle, laughing slide on soft sand.

FACTS, read at the source on Dec 23 2026, about 9:15 AM ET (pages found by a web search and read by the session's page reader, which quoted
them verbatim, each under 125 characters; the Nature page showed only its abstract and is not used):
 [WP]  Wikipedia, Onymacris unguicularis (stored copy of Sep 4 2026): "native to the Namib Desert of southwestern Africa"; "angling their
       heads toward the ground and lifting their dorsal side towards the wind"; "fog water condenses on the surface of the beetle's elytra
       and runs down their body into their mouth"; "At night, during foggy weather, these beetles climb sand dunes"; "Positioning themselves
       against the wind"; "The Namib Desert annually receives less than 50 mm of rainfall overall"; "it is the primary source of water
       intake for Onymacris unguicularis"; "Onymacris unguicularis is a fully black beetle, with a fused elytra and no wings."
 [TK]  Wikipedia, Toktokkies (stored copy of Sep 4 2026): "The beetle performs a handstand by lowering its head and raising its posterior.";
       "When the fog rolls in at night or early in the morning, these beetles climb to the peak of the dunes"; "The fog condenses on its
       back and drips into the mouthparts."
 [PMC] Nørgaard and Dacke, Fog-basking behaviour and water collection efficiency in Namib Desert Darkling beetles, Frontiers in Zoology
       2010 (PMC2918599, stored copy): "By adopting a head standing posture facing into the wind"; "the fog water collects on their elytra
       and runs down to their mouth, to be imbibed by the beetles"; "In the Namib Desert fog represents an alternative water source."
 [SM]  Smithsonian Magazine, Move Over Dune Sandworms, These Desert Beetles Conjure Water from Thin Air (Apr 4 2024, stored copy of Dec
       22 2026): "take up a head-stand posture with the elytra or wing case facing the wind bringing in the fog"; "just 1/2 in. of rain falls
       there each year, sometimes none at all."; "These beetles are fast (the opposite of most tenebrionids)"; "Although the beetles have
       never been observed drinking the water, it is known that water is getting into their mouths".
 [TN]  The News (Pakistan), Toktokkie: how scientists are learning water harvesting tricks from a fog basking beetle (Dec 10 2026, live):
       "toktokkies climb to the crests of sand dunes, face directly into the wind"; "rolling down the waxy channels straight into the
       beetle's mouth".
 Said as facts: it lives in the Namib desert [WP, PMC, SM]; when the fog rolls in, early in the morning, it climbs to the top of the dune
 [TK, SM, TN, WP]; it faces into the wind, head down and back end up, like a headstand [WP, TK, PMC, SM, TN]; fog drops gather on its back
 and run down into its mouth: that is how it gets water from the fog [WP, TK, PMC, TN]; it hardly ever rains in the Namib desert [WP, SM];
 it is black all over [WP]; it is fast [SM].
 Careful: nobody has watched one swallow (SM), so the script says the drops run "into its mouth", never "it gulps" or "it drinks a big
 drink". NOT said: that it is a darkling beetle or toktokkie by name (kept simple), its size in numbers (no page gives it), that it has no
 wings, that it buries itself in the sand, the "slip face" (the pages differ), that the back of a dune is gentle (that is the story's own
 dune, not said as a fact), that people copy it for fog nets.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] (read only)
import art_zc_ep48 as K48         # "sandy_k": Sandy who can lie down; pose(), held()
import art_za_ep71 as A71         # the sand spray (read only)
import art_za_ep75 as A           # the beetle, its headstand, the fog, the places, the board
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

DES = {"fogdawn", "sundune", "dunecrest", "crestsun", "night"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9; za_ep65's helper)"""
    if place not in DES or "sandy" in (kw.get("hide") or ()): return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] == "sandy"]
    if not fys: return cam, kw
    fy = max(fys)

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep65's helper). Feet above the caption band first."""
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


EP = {"id": "za_ep75", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Is Doing a Headstand on the Dune?", "thumb_text": "FOG DRINK!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is doing a headstand on the dune? Early in the morning, in the fog, a tiny black beetle climbs to the top of the big "
                      "dune and stands on its head, and Sandy the baby camel wants to know why! But the dune is too steep to climb, the fog is too "
                      "thick to see through, and the little beetle is much too fast. Then Sandy remembers which way it ran. A gentle desert story "
                      "for ages 2-6 about watching closely and trying another way, with a little tune and a quiz at the end.\n"
                      "Kids see that this beetle lives in the Namib desert, where it hardly ever rains, that it climbs to the top of a dune when the "
                      "fog rolls in early in the morning, that it faces into the foggy wind with its head down and its back end up, and that the fog "
                      "drops gather on its back and run down into its mouth: water from the fog.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nWikipedia (Onymacris unguicularis; Toktokkies); Nørgaard and Dacke, Fog-basking behaviour and "
                      "water collection efficiency in Namib Desert Darkling beetles, Frontiers in Zoology (2010); Smithsonian Magazine (These Desert "
                      "Beetles Conjure Water from Thin Air, 2024); The News (Toktokkie, fog basking beetle, 2026)."),
      "tags": ["fog basking beetle", "namib desert beetle", "beetle headstand", "beetle drinks fog", "beetles for kids", "insects for kids",
               "desert animals for kids", "namib desert", "baby camel", "camel cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "sandy_k", x, y, s, f)
SL = lambda x, y=GND, s=.54: ("sandy", "sandy_k", x, y, s, True)          # Sandy facing left
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
ML = lambda x, y=GND, s=.5: ("milo", "milo", x, y, s)                    # Milo standing on the sand
STAGES = {
    "fogdawn": [SA(330), MI(640, 430)],
    "sundune": [SA(400), MI(720, 440)],
    "dunecrest": [SA(560), ML(1400)],
    "crestsun": [SA(560), ML(1400)],
    "night": [SA(400), ML(760)],
    "paper_blue": [],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
SCD = lambda place, w=860, dx=-30, dy=280, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy LYING, facing right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)
DOWN = lambda at, d=1.4: K48.pose(at, "sandy", "down", d, True)          # Sandy folds her legs and lies down
UP = lambda at, d=1.0: K48.pose(at, "sandy", "stand", d, True)           # and stands up again
FRONT = lambda at, d=1.0: K48.pose(at, "sandy", "front", d, True)        # front knees down, back end up: a camel's "headstand"
LYING = lambda: K48.held("sandy", "down", True)                          # already lying when the shot opens

# ---------------------------------------------------------------- the beetle and its things
BS = .5                                     # the beetle beside a baby camel (a cartoon size: big enough to see)
CREST = (1250, 330)                         # the top of the big dune in "fogdawn" / "sundune"
BT = lambda x, y=GND + 4, s=BS, pid="bt": prop(pid, A.beetle, x, y, s)              # walking, facing right
BTL = lambda x, y=GND + 4, s=BS, pid="bt": prop(pid, A.beetle_l, x, y, s)           # walking, facing left
HS = lambda x, y=GND + 4, s=BS, pid="hs": prop(pid, A.headstand, x, y, s)           # the headstand, facing right
VEIL = lambda y=430, op=.5, pid="fv": prop(pid, lambda q: A.fogveil(q, op), 960, y, 1.0)
SPR = lambda x, y=GND + 10, s=.6, pid="spr": prop(pid, A71.spray, x, y, s)
BOARD = lambda: prop("fb", A.fogboard, 960, 540, 1.0)
BC = (960, 596, 1700)                       # the board, its lower edge clear of the captions (IMPROVE Dec 21)


def HIDE(*pids): return [("fromto", 0.02, "#{p}%s_w" % q, {"opacity": 0}, {"opacity": 0, "duration": .02}, "") for q in pids]
def SHOW(at, pid, d=.05, what=""): return ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": d}, what)
def GONE(at, pid, d=.05): return ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": d}, "")
def BLINK(at, pid="hs", n=1): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .14}, "the beetle blinks")
def RUN(at, dx, d, pid="bt", what="the beetle walks"):
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-legs" % pid, {"y": -6, "duration": .1, "yoyo": True, "repeat": int(d / .1) | 1}, ""),
            ("to", at, "#{p}%s-legs2" % pid, {"y": -6, "duration": .1, "delay": .05, "yoyo": True, "repeat": int(d / .1) | 1}, "")]
def RUNXY(at, dx, dy, d, pid="bt", what="the beetle zips along"):
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-legs" % pid, {"y": -6, "duration": .08, "yoyo": True, "repeat": int(d / .08) | 1}, ""),
            ("to", at, "#{p}%s-legs2" % pid, {"y": -6, "duration": .08, "delay": .04, "yoyo": True, "repeat": int(d / .08) | 1}, "")]
def NODROPS(pid="hs"): return [("fromto", 0.02, "#{p}%s-d%d,#{p}%s-roll" % (pid, k, pid), {"scale": 0, "svgOrigin": "%s %s" % A.DROPS[k]}, {"scale": 0, "duration": .02}, "") for k in range(4)]
def DROP(at, k, pid="hs", what="a fog drop gathers on its back", d=.5):
    return ("to", at, "#{p}%s-d%d" % (pid, k), {"scale": 1, "svgOrigin": "%s %s" % A.DROPS[k], "duration": d, "ease": "back.out(1.8)"}, what)
def GROW(at, k, pid="hs", s=1.35): return ("to", at, "#{p}%s-d%d" % (pid, k), {"scale": s, "svgOrigin": "%s %s" % A.DROPS[k], "duration": .8}, "the drop grows")
def ROLLD(at, pid="hs", d=1.6, what="the drop rolls down its back, into its mouth"):
    (x1, y1), (x2, y2) = A.ROLL[1], A.ROLL[2]; r0 = "%s %s" % A._R0
    return [("fromto", 0.02, "#{p}%s-roll" % pid, {"scale": 0, "svgOrigin": r0}, {"scale": 0, "duration": .02}, ""),
            ("to", at, "#{p}%s-roll" % pid, {"scale": 1, "svgOrigin": r0, "duration": .3}, what),
            ("to", at + .3 if not isinstance(at, str) else at, "#{p}%s-roll" % pid, {"x": x1, "y": y1, "duration": d * .6, "delay": .3 if isinstance(at, str) else 0, "ease": "power1.in"}, ""),
            ("to", at + .3 + d * .6 if not isinstance(at, str) else at, "#{p}%s-roll" % pid, {"x": x2, "y": y2, "duration": d * .4, "delay": .3 + d * .6 if isinstance(at, str) else 0, "ease": "power1.in"}, ""),
            ("to", at + .3 + d if not isinstance(at, str) else at, "#{p}%s-roll" % pid, {"opacity": 0, "duration": .2, "delay": .3 + d if isinstance(at, str) else 0}, "")]
def SMILE(at, pid="hs"): return ("to", at, "#{p}%s-mouth" % pid, {"scaleY": 1.5, "svgOrigin": "200 -50", "duration": .2, "yoyo": True, "repeat": 1}, "the beetle smiles")
def FOGIN(at, d=3.0, to=.85): return ("to", at, "#{p}fog", {"opacity": to, "x": "+=60", "duration": d, "ease": "sine.inOut"}, "the fog rolls in")
def FOGOUT(at, d=3.0): return ("to", at, "#{p}fog", {"opacity": 0, "x": "+=120", "duration": d, "ease": "sine.inOut"}, "the fog melts away")
def DRIFT(at, d=6.0): return ("to", at, "#{p}fog", {"x": "+=90", "duration": d, "ease": "sine.inOut"}, "the fog drifts")
def VIN(at, pid="fv", d=2.0, to=1): return ("fromto", at, "#{p}%s-in" % pid, {"opacity": 0}, {"opacity": .5 * to, "duration": d}, "the fog thickens round Milo")
def VDRIFT(at, pid="fv", d=6.0): return ("to", at, "#{p}%s_w" % pid, {"x": "+=140", "duration": d, "ease": "sine.inOut"}, "")
def A71_POP(at, pid="spr", what="sand flies up"):
    return [("fromto", 0.02, "#{p}%s-in" % pid, {"scale": 0, "svgOrigin": "0 0"}, {"scale": 0, "duration": .02}, ""),
            ("to", at, "#{p}%s-in" % pid, {"scale": 1, "duration": .22, "ease": "back.out(2)"}, what),
            ("to", at, "#{p}%s-in" % pid, {"opacity": 0, "y": 30, "duration": .3, "delay": .3}, "")]
def BOB(at, n, who="sandy"): return ("to", at, "#{p}%s" % who, {"y": "-=8", "duration": 60 / 96, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Sandy bobs to the tune")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: C E G | B D G | A C F | E G C), checked by listen.py before the render.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 C5:1 E4:1 D5:1 B4:1 G4:1", "rest": 1},      # head down low and tail up high (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # drip, drop, down your back (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Head down low, and tail up high, catch the fog as it rolls by! Drip, drop, down your back, a tiny drink, and that is that!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Where does the beetle get its water? From the fog, or from a pond?", "right": "FOG", "wrong": ["POND"],
     "rev": ("From the fog! The drops gather on its back.", "THE FOG!")},
    {"q": "In the beetle's headstand, where is its head? Down low, or up high?", "right": "DOWN", "wrong": ["UP"],
     "rev": ("Down low, with its back end up high.", "HEAD DOWN!")},
    {"q": "Where do the fog drops roll? Into its mouth, or onto its toes?", "right": "MOUTH", "wrong": ["TOES"],
     "rev": ("Down its back, and into its mouth.", "MOUTH!")},
    {"q": "What colour is the beetle? Black, or pink?", "right": "BLACK", "wrong": ["PINK"],
     "rev": ("Black, black, black, all over.", "BLACK!")},
    {"q": "How did Sandy get to the top of the dune? Up the gentle side, or did she fly?", "right": "GENTLE", "wrong": ["FLY"],
     "rev": ("Up the gentle side, slowly and quietly.", "GENTLE!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

DAWN = [SA(330), MI(640, 430)]              # the first morning, at the foot of the big dune
CR = [SA(560), ML(1400)]                    # on the top, Sandy and Milo standing
CRL = [SA(560), ML(1400)]                   # on the top, Sandy lying (with LYING)
SUN = [SA(400), MI(720, 440)]
NIGHT = [SA(400), ML(760)]
HSX = 1080                                  # where the beetle does its headstand on the top, beside Sandy

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the beetle itself, big, in its headstand in the fog
    S("dunecrest", (1000, 760, 1000), "Who is doing a headstand on the dune? Look, Milo! Head down, back end up, way up high in the fog!", who="sandy", q=True, beat="hook", tag="hook: the beetle's headstand in the fog",
      cam2=(1010, 770, 920), actors=CR, hide=["sandy", "milo"], props=[HS(1000, s=1.4)],
      fx=[*NODROPS(), DRIFT(0.02, 8.0), DROP(0.6, 1), DROP(1.4, 2), BLINK("w:Look,"), DROP("w:Head", 0), DROP("w:back", 3), SMILE("w:high"), BLINK("w:fog!")],
      words=[("w:Head", "HEAD DOWN!", .86, .4, .56, "sun"), ("w:back", "BACK END UP!", .3, .24, .56, "pill")]),
    S("dunecrest", MB("dunecrest", 820, stage=CR), "I'm Milo the bluebird. I can fly upside down, but I have never seen a beetle stand on its head!", beat="hook", tag="hook: Milo",
      actors=CR, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("flap", "w:upside", "milo", 4), ("face", "w:never", "milo", "happy"), ("hop", "w:head!", "milo")],
      words=[("w:Milo", "MILO!", .22, .3, .8, "sun"), ("w:head!", "A HEADSTAND?", .22, .46, .5, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL
    S("fogdawn", WIDE, "Early in the morning, a soft grey fog rolls over the desert. And a tiny black beetle climbs to the very top of the big dune.", trans="iris", beat="goal", tag="the fog rolls in; the beetle climbs to the top",
      cam2=(1000, 540, 1780), actors=DAWN, props=[BT(1120, 456, .3)],
      fx=[("face", 0.02, "sandy", "happy"), FOGIN(0.1, 4.0, .75), LOOK("w:fog", 16), ("fly", "w:desert.", "milo", 700, 400, 2.0), *RUNXY("w:beetle", 110, -116, 3.2), LOOK("w:top", 24)],
      words=[("w:fog", "FOG!", .2, .3, .7, "pill"), ("w:top", "TO THE TOP!", .68, .24, .5, "sun")]),
    S("fogdawn", SC("fogdawn", stage=DAWN), "Up there, it's standing on its head! Why would anybody do that? I want to climb up and see for myself!", who="sandy", beat="goal", tag="Sandy: I want to find out why",
      actors=DAWN, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, 22), ("blinkslow", "w:head!", "sandy", 1), ("face", "w:Why", "sandy", "happy"), ("nod", "w:climb", "sandy"), LOOK("w:myself!", 26)],
      words=[("w:Why", "WHY?", .24, .3, .9, "sun"), ("w:climb", "CLIMB UP!", .24, .46, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: the front of the dune is too steep
    S("fogdawn", (820, 640, 1500), "So Sandy starts up the front of the dune. Step, step, step. But the sand slides, and slides, and down she goes, giggling all the way.", beat="obstacle1", tag="Sandy climbs; the sand slides; whee",
      cam2=(840, 660, 1380), actors=[SA(330), MI(900, 380)], hide=["milo"], props=[SPR(740, s=.9)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 260, 2.4), ("walk", "w:Step,:1", "sandy", 130, 2.2), ("to", "w:Step,:1", "#{p}sandy_w", {"y": "-=70", "duration": 2.2, "ease": "none"}, "she climbs up the slope"),
          ("face", "w:slides,:1", "sandy", "wow"), ("to", "w:slides,:1", "#{p}sandy_w", {"x": "-=150", "y": "+=70", "duration": 1.8, "ease": "power1.in"}, "the sand slides, and down she goes"),
          *A71_POP("w:giggling"), ("face", "w:giggling", "sandy", "happy"), ("hop", "w:way.", "sandy")],
      words=[("w:Step,:1", "STEP, STEP!", .3, .26, .5, "pill"), ("w:giggling", "WHEE!", .3, .4, .8, "sun")]),
    S("fogdawn", SC("fogdawn", stage=DAWN), "That was fun! But I'm right back at the bottom again. The front of this dune is much too steep for camel feet.", who="sandy", beat="obstacle1", tag="Sandy: too steep for camel feet",
      actors=DAWN, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:fun!", "sandy"), LOOK("w:bottom", 6), ("face", "w:steep", "sandy", "sad"), LOOK("w:steep", 26), ("blinkslow", "w:feet.", "sandy", 1)],
      words=[("w:fun!", "FUN!", .26, .3, .8, "sun"), ("w:steep", "TOO STEEP!", .26, .46, .6, "pill")]),
    S("fogdawn", MB("fogdawn", 820, stage=DAWN), "Then I'll fly up and take a look for you! A bird doesn't need any feet to get to the top of a dune.", beat="obstacle1", tag="Milo: I'll fly up",
      actors=DAWN, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:fly", "milo"), ("flap", "w:look", "milo", 4), ("lookat", "w:feet", "milo", 10), ("flap", "w:dune.", "milo", 3)],
      words=[("w:fly", "UP I GO!", .22, .3, .6, "sun"), ("w:feet", "NO FEET NEEDED", .22, .46, .46, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: up in the fog, nothing can be seen
    S("fogdawn", (1100, 480, 1500), "But up in the fog, everything is grey. Grey sky, grey sand, grey nothing at all. Milo can hardly see his own wings.", beat="obstacle2", tag="Milo in the thick fog",
      cam2=(1120, 470, 1380), actors=[SA(330), MI(760, 520)], hide=["sandy"], props=[VEIL(420, .9)],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", 1180, 380, 3.0), VIN(0.3, d=2.4, to=1.6), VDRIFT(0.3, d=9.0), ("face", "w:grey,:2", "milo", "wow"), ("flap", "w:nothing", "milo", 4),
          ("lookat", "w:sky,", "milo", -12), ("lookat", "w:sand,", "milo", 12), ("face", "w:wings.", "milo", "sad")],
      words=[("w:grey,:1", "GREY...", .26, .26, .5, "pill"), ("w:nothing", "GREY, GREY!", .74, .26, .5, "pill")]),
    S("fogdawn", SC("fogdawn", stage=DAWN), "Milo? Milo, where are you? I can only hear your wings going flap, flap, flap.", who="sandy", beat="obstacle2", tag="Sandy: where are you, Milo?",
      actors=DAWN, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, 24), LOOK("w:where", 30), ("blinkslow", "w:hear", "sandy", 1), LOOK("w:flap,:1", 18), LOOK("w:flap.", 28)],
      words=[("w:where", "MILO?", .26, .3, .8, "sun"), ("w:flap,:1", "FLAP, FLAP!", .26, .46, .56, "pill")]),
    S("fogdawn", (700, 600, 1500), "Milo flutters back down. The fog is as thick as milk up there, Sandy! I couldn't see any beetle at all.", beat="obstacle2", tag="Milo comes back: thick as milk",
      cam2=(720, 620, 1400), actors=[SA(330), MI(1100, 400)], props=[VEIL(330, .6)],
      fx=[("face", 0.02, "sandy", "happy"), ("fly", 0.1, "milo", 760, 610, 2.2), ("flap", "w:flutters", "milo", 4), ("face", "w:thick", "milo", "wow"), ("hop", "w:milk", "milo"), ("face", "w:couldn't", "milo", "sad"), LOOK("w:Sandy!", 12)],
      words=[("w:milk", "THICK AS MILK!", .3, .26, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: the beetle is tiny and fast
    S("fogdawn", WIDE, "So they wait, and slowly the fog gets thinner. Then, down the dune comes the little beetle, running on six thin legs. Zip, zip, zip!", trans="cut", beat="obstacle3", tag="the fog thins; the beetle zips down",
      cam2=(1000, 560, 1760), actors=DAWN, props=[BTL(1250, 334, .3)],
      fx=[("face", 0.02, "sandy", "happy"), FOGOUT(0.2, 5.0), LOOK("w:thinner.", 24), ("flap", "w:wait,", "milo", 3), *RUNXY("w:down", -330, 330, 3.0), BLINK("w:legs.", "bt"), LOOK("w:Zip,:1", 16), ("hop", "w:Zip,:2", "milo")],
      words=[("w:legs.", "SIX LEGS!", .64, .3, .5, "pill"), ("w:Zip,:1", "ZIP, ZIP!", .3, .26, .6, "sun")]),
    S("fogdawn", SC("fogdawn", stage=DAWN), "There you are! Wait, little beetle! Please wait! I only want to ask you something.", who="sandy", beat="obstacle3", tag="Sandy: wait, little beetle!",
      actors=DAWN, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, 14), ("nod", "w:There", "sandy"), ("face", "w:Wait,", "sandy", "happy"), LOOK("w:Please", 8), ("nod", "w:ask", "sandy")],
      words=[("w:Wait,", "WAIT!", .24, .3, .9, "sun")]),
    S("fogdawn", (760, 740, 1400), "But the beetle is tiny, and it is fast. It zips right past Sandy's feet and away round the back of the dune. Gone!", beat="obstacle3", tag="it zips past her feet, round the back, gone",
      cam2=(780, 750, 1300), actors=DAWN, hide=["milo"], props=[BT(880, s=.42)],
      fx=[("face", 0.02, "sandy", "happy"), *RUN(0.1, 80, 1.6), *RUN("w:zips", 1300, 2.6), ("to", "w:zips", "#{p}sandy-neck", {"rotation": 30, "svgOrigin": "190 -330", "duration": .8}, "Sandy bends her neck down"),
          ("face", "w:Gone!", "sandy", "wow"), ("to", "w:Gone!", "#{p}sandy-neck", {"rotation": 0, "svgOrigin": "190 -330", "duration": .6}, "and up again"), LOOK("w:back", 30)],
      words=[("w:fast.", "SO FAST!", .72, .26, .6, "sun"), ("w:Gone!", "GONE!", .72, .42, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("sundune", WIDE, "Then the sun climbs up into the sky, and the fog melts away. The top of the dune is empty now. Only sand, and more sand.", trans="iris", beat="low", tag="sun up: the top is empty",
      cam2=(1000, 540, 1780), actors=SUN, fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 24), ("fly", 0.2, "milo", 640, 480, 3.0), *DOWN("w:empty", 1.6), ("flap", "w:melts", "milo", 3), ("blinkslow", "w:sand.", "sandy", 1)],
      words=[("w:empty", "EMPTY...", .64, .24, .5, "pill")]),
    S("sundune", SCD("sundune", 880, stage=SUN), "Too steep to climb, too foggy to see, and too fast to catch. Now I'll never know why it stands on its head.", who="sandy", beat="low", tag="Sandy: I'll never know why",
      actors=SUN, hide=["milo"], fx=[*LYING(), ("face", 0.02, "sandy", "sad"), LOOK(0.02, 10), LOOK("w:see,", 18), LOOK("w:catch.", 6), ("blinkslow", "w:never", "sandy", 1)],
      words=[("w:climb,", "TOO STEEP", .26, .26, .46, "pill"), ("w:see,", "TOO FOGGY", .26, .38, .46, "pill"), ("w:catch.", "TOO FAST", .26, .5, .46, "pill")]),
    S("sundune", (640, 720, 1300), "Milo hops down beside her. You know, Sandy, the beetle only came out when the fog came. Maybe the fog is part of the secret.", beat="low", tag="Milo: the fog is part of the secret",
      cam2=(660, 730, 1200), actors=[SA(400), MI(760, 640)], fx=[*LYING(), ("face", 0.02, "sandy", "sad"), ("fly", 0.1, "milo", 800, GND, 1.4), ("hop", "w:know,", "milo"), ("face", "w:know,", "milo", "happy"), ("hop", "w:secret.", "milo"), LOOK("w:Sandy,", 14)],
      words=[("w:secret.", "THE FOG?", .3, .26, .6, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: go up the back of the dune, before the fog
    S("night", WIDE, "That night, by the camp, Sandy looks up at the big dark dune. And she thinks, and thinks, about which way the beetle ran.", trans="iris", beat="solution", tag="night: Sandy thinks",
      cam2=(900, 560, 1700), actors=NIGHT, fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 16), ("blinkslow", "w:thinks,:1", "sandy", 1), ("face", "w:ran.", "sandy", "wow"), ("hop", "w:ran.", "milo")],
      words=[("w:thinks,:1", "THINK, THINK...", .7, .26, .5, "pill")]),
    S("night", SC("night", stage=NIGHT), "Milo! The beetle ran round the back of the dune. Maybe the back isn't steep at all! Tomorrow, we'll go up that way, before the fog.", who="sandy", beat="solution", tag="Sandy's idea: up the back of the dune",
      actors=NIGHT, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, 10), ("nod", "w:back:1", "sandy"), ("face", "w:Maybe", "sandy", "happy"), ("nod", "w:Tomorrow,", "sandy"), LOOK("w:fog.", 20)],
      words=[("w:back:1", "ROUND THE BACK!", .26, .3, .5, "sun"), ("w:Tomorrow,", "TOMORROW!", .26, .46, .6, "pill")]),
    S("night", MB("night", 800, stage=NIGHT), "And this time we'll be quiet, and wait at the top. A little beetle might not like a big, bouncy camel.", beat="solution", tag="Milo: we'll be quiet and wait",
      actors=NIGHT, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quiet,", "milo"), ("flap", "w:wait", "milo", 2), ("lookat", "w:camel.", "milo", -10), ("hop", "w:bouncy", "milo")],
      words=[("w:quiet,", "SHH!", .22, .3, .9, "sun"), ("w:wait", "WAIT AT THE TOP", .22, .46, .44, "pill")]),
    S("sundune", (1560, 600, 1700), "Very early the next morning, they walk round to the back of the dune. And here, the sand goes up gently, like a long, soft hill.", trans="iris", beat="solution", tag="next morning: up the gentle back",
      cam2=(1600, 600, 1620), actors=[SA(1000), MI(1760, 560)], fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 300, 3.0), ("fly", 0.2, "milo", 2060, 560, 3.0),
                                                           ("walk", "w:gently,", "sandy", 340, 3.6), ("to", "w:gently,", "#{p}sandy_w", {"y": "-=20", "duration": 3.6, "ease": "none"}, "she walks up the gentle back"), LOOK("w:hill.", 10),
                                                           LOOK("w:morning,", 6), ("flap", "w:walk", "milo", 3), ("face", "w:back", "sandy", "wow"), ("face", "w:here,", "sandy", "happy"), ("flap", "w:sand", "milo", 3)],
      words=[("w:gently,", "GENTLY...", .3, .26, .6, "pill"), ("w:hill.", "UP, UP!", .86, .56, .6, "sun")]),
    S("dunecrest", WIDE, "At the very top, Sandy folds up her long legs and lies down. And the fog comes rolling in, cool and wet and soft.", trans="cut", beat="solution", tag="on top: Sandy lies down; the fog rolls in",
      cam2=(900, 560, 1760), actors=[SA(300), ML(1150)], fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.02, "sandy", 260, 2.4), *DOWN("w:folds", 1.6), ("fromto", 0.02, "#{p}fog", {"opacity": .1}, {"opacity": .1, "duration": .02}, ""),
                                                            FOGIN("w:fog", 4.0, .8), ("blinkslow", "w:soft.", "sandy", 1), LOOK("w:rolling", 10)],
      words=[("w:top,", "THE TOP!", .3, .26, .6, "sun"), ("w:wet", "COOL AND WET", .7, .26, .5, "pill")]),
    S("dunecrest", (900, 740, 1300), "Then, tip, tap, up climbs the little black beetle, right beside Sandy's nose. It turns to face the foggy wind, and up goes its back end!", beat="solution", tag="the beetle climbs up beside her and does its headstand",
      cam2=(920, 750, 1200), actors=[SA(560), ML(1000)], hide=["milo"], props=[BT(1300, s=BS), HS(HSX)],
      fx=[*LYING(), *HIDE("hs"), *NODROPS(), ("face", 0.02, "sandy", "happy"), *RUN(0.2, 0, .02), *RUN("w:tip,", -220, 2.6), BLINK("w:nose.", "bt"), LOOK("w:beetle,", 12),
          GONE("w:back", "bt"), SHOW("w:back", "hs", .05, "it tips into its headstand"), ("face", "w:end!", "sandy", "wow")],
      words=[("w:tip,", "TIP, TAP!", .72, .26, .56, "pill"), ("w:end!", "A HEADSTAND!", .72, .4, .5, "sun")]),
    # ------------------------------------------------------------ the facts, as the beetle shows them
    S("dunecrest", (1120, 790, 760), "Look! The beetle faces into the foggy wind, with its head down low, and its back end up high.", beat="fact", tag="fact: head down, back end up, into the wind",
      cam2=(1130, 795, 700), actors=CRL, hide=["sandy", "milo"], props=[HS(HSX, s=.7)],
      fx=[*NODROPS(), DRIFT(0.02, 8.0), BLINK(0.8), BLINK("w:down"), SMILE("w:high.")],
      words=[("w:wind,", "INTO THE WIND", .3, .26, .46, "pill"), ("w:down", "HEAD DOWN", .8, .46, .5, "sun"), ("w:high.", "BACK END UP", .3, .4, .46, "sun")]),
    S("dunecrest", (1120, 780, 700), "And on its back, tiny drops of water start to gather from the fog. One drop. Two drops. More and more!", beat="fact", tag="fact: fog drops gather on its back",
      cam2=(1130, 785, 640), actors=CRL, hide=["sandy", "milo"], props=[HS(HSX, s=.7)],
      fx=[*NODROPS(), DRIFT(0.02, 8.0), DROP("w:One", 1), DROP("w:Two", 2), DROP("w:More:1", 0), DROP("w:more!", 3), BLINK("w:gather")],
      words=[("w:drops:1", "FOG DROPS", .3, .26, .52, "pill"), ("w:One", "ONE!", .3, .4, .56, "sun"), ("w:Two", "TWO!", .5, .2, .56, "sun")]),
    S("paper_blue", BC, "The drops grow bigger and bigger, until they roll down the beetle's back, all the way down, right into its mouth.", trans="iris", beat="fact", tag="fact: the drops roll down into its mouth",
      props=[BOARD()], fx=[("to", 0.1, "#{p}fb-wind", {"x": 60, "duration": 3.0, "yoyo": True, "repeat": 2, "ease": "sine.inOut"}, "the foggy wind blows in"),
                           *NODROPS("fbb"), DROP(0.4, 0, "fbb", ""), DROP(0.8, 1, "fbb", ""), DROP(1.2, 2, "fbb", ""), DROP(1.6, 3, "fbb", ""),
                           GROW("w:bigger:1", 0, "fbb"), GROW("w:bigger:2", 1, "fbb"), *ROLLD("w:roll", "fbb", 2.4), SMILE("w:mouth.", "fbb")],
      words=[("w:bigger:1", "BIGGER!", .3, .26, .56, "pill"), ("w:mouth.", "INTO ITS MOUTH!", .66, .26, .46, "sun")]),
    S("dunecrest", SCD("dunecrest", stage=CRL), "Water! It's catching water from the fog! So that's why it stands on its head!", who="sandy", beat="solution", tag="Sandy: water from the fog!",
      actors=CRL, hide=["milo"], props=[HS(HSX, s=.45)], fx=[*LYING(), *NODROPS(), DROP(0.3, 1), DROP(0.6, 2), ("face", 0.02, "sandy", "wow"), LOOK(0.02, 12), ("nod", "w:Water!", "sandy"), ("face", "w:catching", "sandy", "happy"), ("nod", "w:head!", "sandy")],
      words=[("w:Water!", "WATER!", .26, .3, .8, "sun"), ("w:fog!", "FROM THE FOG!", .26, .46, .5, "pill")]),
    S("dunecrest", MB("dunecrest", 800, stage=CRL), "This is the Namib desert, and it hardly ever rains here. So the fog is where this little beetle gets its water.", beat="fact", tag="fact: the Namib desert, hardly any rain",
      actors=CRL, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Namib", "milo"), ("face", "w:rains", "milo", "wow"), ("flap", "w:fog", "milo", 3), ("hop", "w:water.", "milo")],
      words=[("w:Namib", "NAMIB DESERT", .22, .3, .5, "sun"), ("w:rains", "HARDLY ANY RAIN", .22, .46, .44, "pill")]),
    S("dunecrest", (1060, 760, 1100), "The beetle is black all over, from its feelers to its feet, and it stands as still as a pebble while the fog drifts by.", beat="fact", tag="fact: black all over",
      cam2=(1070, 770, 1000), actors=CRL, hide=["milo"], props=[HS(HSX, s=.55)],
      fx=[*LYING(), *NODROPS(), DRIFT(0.02, 9.0), ("face", 0.02, "sandy", "happy"), DROP(0.4, 0), DROP(0.8, 2), DROP(1.2, 3), BLINK("w:black"), LOOK("w:feet,", 12), BLINK("w:pebble")],
      words=[("w:black", "BLACK!", .3, .26, .7, "sun"), ("w:still", "SO STILL", .3, .4, .5, "pill")]),
    # ------------------------------------------------------------ Sandy tries it; the rhyme and the tune
    S("dunecrest", (760, 640, 1500), "Can I do it too? Front knees down, back end up! Look, Milo, a camel headstand!", who="sandy", beat="solution", tag="Sandy tries a camel headstand",
      cam2=(780, 650, 1400), actors=CR, props=[HS(HSX, s=.45)],
      fx=[*LYING(), *NODROPS(), ("face", 0.02, "sandy", "happy"), *UP("w:Can", .8), *FRONT("w:Front", 1.2), ("hop", "w:headstand!", "milo"), ("face", "w:Look,", "sandy", "wow"), BLINK("w:camel")],
      words=[("w:Front", "KNEES DOWN!", .3, .26, .56, "pill"), ("w:headstand!", "CAMEL HEADSTAND!", .3, .4, .44, "sun")]),
    S("dunecrest", MB("dunecrest", 800, stage=CR), "Ha! Sandy, there are tiny fog drops on your long eyelashes! They're sparkling like little stars.", beat="solution", tag="Milo: fog drops on your eyelashes",
      actors=CR, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Ha!", "milo"), ("flap", "w:tiny", "milo", 3), ("lookat", "w:eyelashes!", "milo", -12), ("hop", "w:stars.", "milo")],
      words=[("w:eyelashes!", "FOG DROPS!", .22, .3, .56, "sun")]),
    S("dunecrest", SC("dunecrest", stage=CR), "They tickle! But I think I'll get my water from the oasis, like a camel. The fog is the beetle's water!", who="sandy", beat="solution", tag="Sandy: the fog is the beetle's water",
      actors=CR, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("blinkslow", "w:tickle!", "sandy", 2), ("nod", "w:oasis,", "sandy"), LOOK("w:beetle's", 14), ("nod", "w:water!", "sandy")],
      words=[("w:tickle!", "TICKLE!", .26, .3, .8, "pill"), ("w:oasis,", "THE OASIS", .26, .46, .56, "sun")]),
    S("dunecrest", (900, 700, 1300), RHYME, who="sandy", beat="solution", tag="the fog beetle rhyme",
      cam2=(920, 710, 1200), actors=CRL, hide=["milo"], props=[HS(HSX, s=.5)],
      fx=[*LYING(), *NODROPS(), ("face", 0.02, "sandy", "happy"), ("nod", "w:Head", "sandy"), DROP("w:catch", 1), DROP("w:rolls", 2), *ROLLD("w:Drip,", d=1.8), LOOK("w:back,", 12), SMILE("w:drink,"), ("nod", "w:that!", "sandy")],
      words=[("w:Head", "HEAD DOWN LOW!", .26, .26, .46, "pill"), ("w:Drip,", "DRIP, DROP!", .26, .4, .56, "sun")]),
    S("dunecrest", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the fog beetle tune", cam2=(960, 560, 1760),
      actors=CRL, props=[HS(HSX, s=.5)],
      fx=[*LYING(), *NODROPS(), ("face", 0.02, "sandy", "happy"), DROP(TB(0), 0, what="a drop"), DROP(TB(2), 1, what="a drop"), DROP(TB(4), 2, what="a drop"), DROP(TB(6), 3, what="a drop"),
          *ROLLD(TB(8), d=2.0), DRIFT(TB(0), 9.0), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(10), "milo"), ("hop", TB(14), "milo"), BOB(TB(0), 15),
          ("word", TB(0), "DRIP, DROP!", {"x": 1300, "y": 260, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "HEAD DOWN!", .3, .2, .44, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the sun, the zip (callback), and a slide on purpose (callback)
    S("crestsun", WIDE, "Then the sun peeks over the desert, and the fog melts away. The beetle turns round, and zips off down the dune. Zip, zip, zip, and away it goes.", trans="iris", beat="ending", tag="sun up: the beetle zips off",
      cam2=(1000, 560, 1760), actors=CRL, props=[HS(HSX, s=.5), BT(HSX, s=.5)],
      fx=[*LYING(), *HIDE("bt"), *NODROPS(), ("face", 0.02, "sandy", "happy"), LOOK(0.02, 8), GONE("w:turns", "hs"), SHOW("w:turns", "bt", .05, "the beetle stands up again"), *RUN("w:zips", 1100, 2.4),
          LOOK("w:zips", 16), ("hop", "w:Zip,:1", "milo"), ("hop", "w:Zip,:3", "milo")],
      words=[("w:Zip,:1", "ZIP, ZIP!", .72, .26, .6, "sun")]),
    S("crestsun", SCD("crestsun", stage=CRL), "So long, little beetle! Yesterday I slid all the way down. Today I came up slowly, and found out your secret.", who="sandy", beat="ending", tag="Sandy: I found out your secret",
      actors=CRL, hide=["milo"], fx=[*LYING(), ("face", 0.02, "sandy", "happy"), LOOK(0.02, 14), ("nod", "w:beetle!", "sandy"), ("blinkslow", "w:Yesterday", "sandy", 1), ("nod", "w:secret.", "sandy")],
      words=[("w:secret.", "THE SECRET!", .26, .3, .6, "sun")]),
    S("crestsun", MB("crestsun", 780, stage=CR), "Head down, back end up, and water from the fog. That's the cleverest headstand in the whole desert!", beat="ending", tag="Milo: the cleverest headstand",
      actors=CR, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Head", "milo"), ("flap", "w:fog.", "milo", 4), ("hop", "w:cleverest", "milo"), ("hop", "w:desert!", "milo")],
      words=[("w:cleverest", "SO CLEVER!", .22, .3, .6, "sun")]),
    S("sundune", (900, 640, 1700), "And now, the best way down! Sandy slides down the front of the dune, on purpose this time, laughing all the way to the bottom.", beat="ending", tag="Sandy slides down on purpose: whee",
      cam2=(900, 660, 1600), actors=[SA(840, 790), MI(1320, 330)], props=[SPR(780, s=.9)],
      fx=[("face", 0.02, "sandy", "happy"), ("nod", "w:best", "sandy"), ("to", "w:slides", "#{p}sandy_w", {"x": "-=300", "y": "+=195", "duration": 2.4, "ease": "power1.in"}, "down the front of the dune she slides"),
          ("fly", "w:slides", "milo", 1100, 470, 2.6), *A71_POP("w:laughing"), ("hop", "w:bottom.", "sandy"), ("flap", "w:laughing", "milo", 4)],
      words=[("w:laughing", "WHEE!", .8, .5, .9, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our foggy morning on the dune?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:dune?", "milo")])]
def _mid(question):
    """the cue of the first word of the question's second sentence, with its number when the word is said twice (a "?" comes on there)"""
    ws = question.split(); k = next(i + 1 for i, w in enumerate(ws) if w.endswith("?"))
    key = lambda w: w.strip(".,!?").lower(); n = sum(1 for w in ws[:k + 1] if key(w) == key(ws[k]))
    return f"w:{ws[k]}:{n}" if n > 1 or sum(1 for w in ws if key(w) == key(ws[k])) > 1 else f"w:{ws[k]}"


for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("dunecrest", (1100, 760, 1000), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=CRL, hide=["sandy", "milo"],
                  props=[HS(1180, s=.6)], fx=[*NODROPS(), DRIFT(0.02, 9.0), BLINK(0.6), DROP(1.2, 1), BLINK(2.6), DROP(3.4, 2), BLINK(4.6), SMILE(5.6), ("signs", f"w:{last}", options, correct, "wait:2.0")],
                  words=[(_mid(question), "?", .2, .52, 1.4, "sun")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"
    if options[correct] in ("FOG", "MOUTH"):
        QUIZ.append(S("paper_blue", BC, line, beat="quiz", part=0, tag=tag, props=[BOARD()],
                      fx=[*NODROPS("fbb"), DROP(0.2, 0, "fbb", ""), DROP(0.4, 1, "fbb", ""), DROP(0.6, 2, "fbb", ""), *ROLLD(1.0, "fbb", 2.2)], words=[(w0, word, .3, .26, .6, "sun")]))
    elif options[correct] == "GENTLE":
        QUIZ.append(S("sundune", (1500, 640, 1500), line, beat="quiz", part=0, tag=tag, cam2=(1520, 640, 1400), actors=[SA(1000), MI(1200, 520)],
                      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 400, 3.6), ("to", 0.2, "#{p}sandy_w", {"y": "-=60", "duration": 3.6, "ease": "none"}, "up the gentle back"), ("fly", 0.2, "milo", 1500, 380, 3.0)],
                      words=[(w0, word, .3, .26, .7, "sun")]))
    else:                                    # DOWN, BLACK: the beetle close
        QUIZ.append(S("dunecrest", (1120, 790, 760), line, beat="quiz", part=0, tag=tag, cam2=(1130, 795, 700), actors=CRL, hide=["sandy", "milo"], props=[HS(HSX, s=.7)],
                      fx=[*NODROPS(), DRIFT(0.02, 6.0), BLINK(0.6), DROP(1.0, 1), SMILE(2.0)], words=[(w0, word, .3, .26, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("crestsun", WIDE, "What a foggy, sandy, upside-down morning. Thank you, Sandy, for finding another way up, and for showing us the beetle's secret.", beat="ending", tag="goodbye friends",
      cam2=(1000, 560, 1760), actors=CR, fx=[("face", 0.02, "sandy", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:secret.", "sandy"), ("nod", "w:another", "sandy")],
      words=[("w:Thank", "THANK YOU, SANDY!", .62, .22, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the beetle in its headstand on a foggy dune top, a drop on its back; 2 words, none of the title's words
THUMBS = {
    "za_ep75": {"place": "dunecrest", "cam": (960, 540, 1920), "actors": [],
                "props": [(A.thumb_hs, 1180, 900, 2.4)],
                "words": [("FOG", 360, 250, 210, "sun", -6), ("DRINK!", 420, 470, 210, "sun", -6)]},
}
