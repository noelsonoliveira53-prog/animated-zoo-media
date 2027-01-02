"""za_ep78 - Milo's Zoo Adventures: "Who Has the Shaggiest Coat in the Snow?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub, Milo the bluebird, three musk oxen and a calf (new drawings, art_za_ep78, no voice: they swish, shake
the snow off, blink, huddle). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer
signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO",
"GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). Frame one shows the animal itself:
a big shaggy musk ox swishing her hair in the falling snow.

The story: on a chilly spring morning a small brown tuft of wool floats down onto Poppy's nose (achoo!). Somebody is losing a coat and will be
cold, so Poppy wants to find them and give it back (goal). SO she gathers the wool, BUT the wind blows it over the hill, faster than four
paws: obstacle 1 (too quick); Milo saves one tuft. SO they look for footprints, BUT the new snow is deep and has covered every one: obstacle 2
(no trail). SO they walk out to three big brown shapes on the tundra to ask, BUT the shapes stand still with snow on their tops and say
nothing, only rocks: obstacle 3 (nobody to ask). Low moment beside the biggest rock (a little sad, never crying). Milo notices: no wind here,
and the rock is warm. Poppy's own idea: stop looking with her eyes, use her nose (polar bears smell very well). Sniff, sniff: the rock! It
opens one eye, the snow slides off: a musk ox, three of them. Facts as they are shown: the long hair nearly to the ground, the longest fur of
any animal in North America; the soft wool under it; every spring the old wool is let go, so nobody is cold and Poppy may keep it; about eight
times warmer than sheep's wool; the wind comes back and they huddle; a calf stands under his mama's long hair.
Poppy says her rhyme, the tune on instruments. Evening: the oxen walk on, Poppy and Milo have a nest of wool, and one last tuft lands on
Poppy's nose: achoo (the callback). Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased.
(Musk oxen and bears: no page read today was asked about predators; the story neither shows nor says anything of the kind.)

FACTS, read at the source on Jan 1 2027, about 5:20-5:40 PM ET (pages found by a web search, read by the session's page reader, which quoted
them verbatim, each under 125 characters; * = the reader's summary of the end of a long page, not verbatim):
 [GAAR] National Park Service, Gates of the Arctic, Muskox: Designed for the Arctic: "The very long outer hair is the longest fur of any North
        American animal."; "is eight times warmer than sheep's wool"; "loose clumps hang from the coat and sometimes get caught on willow
        bushes."; "They live on open, unsheltered tundra."; "Muskoxen huddle together in the cold and snow." (photo caption)
 [BELA] National Park Service, Bering Land Bridge, Muskox: "distinct fur that hangs down nearly to the ground"; "During the spring, muskox shed
        their qiviut as the season warms up."; it "gets stuck on willow branches or grasses."
 [UAF]  University of Alaska Fairbanks, What is Qiviut?: "the soft, downy underwool produced by muskoxen."; "an outer coat of long, coarse
        guard hair protects the underwool from the wind and snow."; "Muskoxen shed their underwool every spring."
 [NG]   National Geographic, Musk ox: "The outer hairs, called guard hairs, cover a second, shorter undercoat that provides additional
        insulation in winter."; "This undercoat falls out when temperatures climb at winter's end."
 [ADW]  Animal Diversity Web, Ovibos moschatus: "Muskox calves follow their mothers and hide underneath the mother's skirt of guard hair.";
        "For warmth, calves often lie with their mother, or stand underneath her skirt next to her belly."; "eight times warmer than wool."
 [HWW]  Hinterland Who's Who, Muskox: "grows to be the longest hair of any mammal in North America."; "stronger than sheep's wool, eight times
        warmer, and finer than cashmere"; "it is more closely related to sheep and goats."
 [ADFG] Alaska Department of Fish and Game, Muskox (PDF): "the long guard hair that hangs nearly to the ground."; "Taxonomists now classify
        muskoxen with the sheep and goats."; "Both sexes have horns"
 [PBS]  PBS Nature, Musk ox fact sheet: "more closely related to the species in the Caprinae family, such as sheep and goats"
 [SEA]  SeaWorld, Polar bear senses: "A polar bear's sense of smell is acute"; [BURKE] Burke Museum: "Polar Bears have an extremely
        well-developed sense of smell."; [NGK] National Geographic Kids: "These magnificent mammals have an incredible sense of smell"
 NOT said on purpose: that they are cousins of sheep and goats (a shot of it was cut for length; the quotes stay above); the word qiviut (nobody can check how the voice says it); digging with the hooves (the pages do not agree); that
 standing still saves energy; the circle against wolves (danger); when exactly the wool is shed (HWW says midsummer, four pages say spring);
 how far a polar bear smells (the pages do not agree).
 The story's own, said by no page: that snow settles on musk oxen until they look like rocks, that they shelter a bear cub, the nest of wool.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep10, art_za_ep11    # "bear_belly": Poppy on her tummy; "hilltop", "arctic_eve" (read only)
import art_za_ep25                 # "hillmid_snow": the ledge in falling snow (read only)
import art_za_ep51 as A51          # bank, puffs, wind (read only)
import art_za_ep78 as A
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick

G = 930; OX, OS = 1300, 1.0


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep62's helper)."""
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
        out.append(tuple(w))
    if place.endswith("_snow"): kw["fx"] = [SNOWING, *kw.get("fx", ())]
    hold = kw.pop("hold", {})                      # {word text: seconds it stays}: two words on one spot never stack
    sh = _kit.S(place, cam, say, words=out, **kw)
    for fx in sh["fx"]:
        if fx[0] == "word" and fx[2] in hold: fx[3]["hold"] = hold[fx[2]]
    return sh


SNOWING = ("fromto", 0.02, "#{p}snow", {"y": 0}, {"y": 1100, "duration": 12, "repeat": 1, "ease": "none"}, "")

EP = {"id": "za_ep78", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Has the Shaggiest Coat in the Snow?", "thumb_text": "SO FLUFFY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has the shaggiest coat in the snow? A soft brown tuft of wool floats down and lands right on Poppy's nose. Achoo! "
                      "Somebody is losing a coat, and Poppy the polar bear cub wants to give it back before they get cold. But the wind blows "
                      "the wool away, the deep snow hides every footprint, and the three big brown shapes on the tundra won't say a word. "
                      "Then Poppy stops looking with her eyes, and follows her nose! A gentle Arctic story for ages 2-6 about kindness and "
                      "trying another way, with a little tune and a quiz at the end.\n"
                      "Kids see that a musk ox's long hair hangs nearly to the ground, that soft warm wool grows underneath it, that musk oxen "
                      "let their old wool go every spring, that the wool is about eight times warmer than a sheep's, that musk oxen huddle "
                      "together in the cold and the snow, and that a calf keeps warm under its mama's long hair.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Park Service (Muskox: Designed for the Arctic; Bering Land Bridge: Muskox); University of "
                      "Alaska Fairbanks (What is Qiviut?); National Geographic (Musk ox); Animal Diversity Web (Ovibos moschatus); Hinterland "
                      "Who's Who (Muskox); Alaska Department of Fish and Game (Muskox); PBS Nature (Musk ox fact sheet); SeaWorld, Burke Museum "
                      "and National Geographic Kids (polar bears' sense of smell)."),
      "tags": ["musk ox", "musk ox for kids", "muskox", "musk ox facts for kids", "baby musk ox", "arctic animals for kids", "tundra animals",
               "polar bear cub", "polar bear for kids", "snow animals for kids", "winter story for kids", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

PB = lambda x, f=False, y=G, s=.7: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=G + 50, s=.66: ("poppy", "bear_belly", x, y, s, False)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)                  # flying
MS = lambda x, y=G, s=.6: ("milo", "milo", x, y, s, False)                       # standing

MORN = [PB(520), MI(980, 420)]
OXY = [PB(420), MI(700, 400)]                  # Poppy and Milo in front of the musk ox
STAGES = {
    "arctic": MORN, "hilltop": [PB(620, y=880), MI(1000, 420)], "hillmid_snow": [PB(760, y=920), MI(1120, 420)],
    "tundra_snow": OXY, "tundra": OXY, "tundra_eve": OXY, "arctic_eve": [PL(620), MS(1180)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920); WIDE2 = (1000, 590, 1760)
PC = lambda place="arctic", w=860, dx=-180, dy=20, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)
MC = lambda place="arctic", w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)

# ---------------------------------------------------------------- the musk oxen and their wool
def M(x=OX, s=OS, pid="ox", rock=False, calf=False, flip=False, tufts=False, y=G):
    return prop(pid, lambda q: A.musk(q, rock, calf, flip, tufts), x, y, s)


CALF = lambda x, s=.9, pid="ca", flip=False, y=G: prop(pid, lambda q: A.calf(q, flip), x, y, s)
TU = lambda x, y, s=.7, pid="tu": prop(pid, A.tuft, x, y, s)
PUFF = lambda x, y, s=1.0, pid="pf": prop(pid, A51.puffs, x, y, s)
WIND = lambda x, y, s=1.0, pid="wi": prop(pid, A51.wind, x, y, s)


def SWISH(at=0.02, pid="ox", n=12, a=6, d=.62, what="her long hair swishes"):
    return [("fromto", at, "#{p}%s-sk" % pid, {"skewX": -a, "svgOrigin": "0 -250"}, {"skewX": a, "svgOrigin": "0 -250", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what),
            ("fromto", at, "#{p}%s-s2" % pid, {"skewX": -a * .5, "svgOrigin": "0 -350"}, {"skewX": a * .5, "svgOrigin": "0 -350", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]


BLINK = lambda at, pid="ox": ("to", at, "#{p}%s-lids" % pid, {"opacity": 1, "duration": .09, "yoyo": True, "repeat": 1, "repeatDelay": .18}, "she blinks")
NOD = lambda at, pid="ox", n=2: ("to", at, "#{p}%s-head" % pid, {"y": 26, "duration": .28, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "she nods her big head")
TILT = lambda at, pid="ox", a=7, n=1: ("to", at, "#{p}%s-head" % pid, {"rotation": a, "svgOrigin": "-250 -250", "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "she tilts her head")
CHEW = lambda at, pid="ox", n=6: ("to", at, "#{p}%s-mouth" % pid, {"x": 7, "y": 4, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")
BOB = lambda at, pid="ox", n=4, y=-10, d=.3: ("to", at, "#{p}%s-in" % pid, {"y": y, "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")
SHAKE = lambda at, pid="ox", n=5: ("to", at, "#{p}%s-in" % pid, {"rotation": 2.2, "svgOrigin": "0 0", "duration": .08, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "a big shake")
MOVE = lambda at, pid, dx, d, dy=0, ease="sine.inOut", what="", delay=0: ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "delay": delay, "ease": ease}, what)
SPIN = lambda at, pid, a=24, n=5, d=.6: ("fromto", at, "#{p}%s-in" % pid, {"rotation": -a, "svgOrigin": "0 0"}, {"rotation": a, "svgOrigin": "0 0", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
HIDE0 = lambda sel: ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
SHOW = lambda at, sel, what="", d=.3: ("to", at, sel, {"opacity": 1, "duration": d}, what)
HIDE = lambda at, sel, what="", d=.3: ("to", at, sel, {"opacity": 0, "duration": d}, what)


def WALKOX(at, dx, d, pid="ox", what="the musk ox walks"):
    n = int(d / .5) | 1; out = [MOVE(at, pid, dx, d, 0, "none", what)]
    for k, ph in enumerate((1, -1, -1, 1)):
        o = f"{A.LEGX[k]} {A.LEG_TOP}"
        out.append(("fromto", at, "#{p}%s-l%d" % (pid, k), {"rotation": -11 * ph, "svgOrigin": o}, {"rotation": 11 * ph, "svgOrigin": o, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""))
    return out


def REVEAL(at, pid="ox", what="the snow slides off: a musk ox!"):
    """the rock shakes, its snow slides off and the big face comes up"""
    return [SHAKE(at, pid, 4),
            ("to", at, "#{p}%s-cap" % pid, {"y": 230, "x": 60, "opacity": 0, "duration": .5, "delay": .3, "ease": "power2.in"}, what),
            ("to", at, "#{p}%s-hood" % pid, {"opacity": 0, "duration": .3, "delay": .4}, ""),
            ("to", at, "#{p}%s-drift" % pid, {"y": 90, "opacity": 0, "duration": .6, "delay": .45}, ""),
            HIDE(at, "#{p}%s-peek" % pid, "", .1),
            ("fromto", at, "#{p}%s-head" % pid, {"y": 70, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .5, "delay": .4, "ease": "back.out(1.6)"}, "")]


def BURST(at, pid="pf", d=.7):
    return [("fromto", at, "#{p}%s-%s" % (pid, c), {"opacity": 0, "x": 0, "y": 30, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "x": dx, "y": dy, "scale": 1.2, "duration": d, "ease": "power2.out"}, "") for c, dx, dy in (("a", -160, -60), ("b", -20, -150), ("c", 170, -50), ("d", -90, -130), ("e", 110, -140))] + \
           [("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .5, "delay": round(d * .7, 2)}, "")]


CURTAIN = lambda at, pid="ox", k=.56: [("to", at, "#{p}%s-cl" % pid, {"scaleX": k, "svgOrigin": "-240 -236", "duration": .6, "ease": "back.out(1.3)"}, "the long hair opens like a curtain: a calf!"),
                                       ("to", at, "#{p}%s-cr" % pid, {"scaleX": k + .06, "svgOrigin": "306 -236", "duration": .6, "ease": "back.out(1.3)"}, ""),
                                       ("fromto", at, "#{p}%s-ck" % pid, {"y": -60}, {"y": 0, "duration": .6, "ease": "back.out(1.5)"}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# Chord tones over C G F C: E G C G | D B D | C A F A | G E C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 D5:1", "rest": 1},
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)
RHYME = "Shaggy, shaggy, down to the ground, the softest coat for miles around! Swish to the left, and swish to the right, then huddle up close, and snuggle in tight!"

BANK = [
    {"q": "What tickled Poppy's nose this morning? Wool, or a feather?", "right": "WOOL", "wrong": ["FEATHER"],
     "rev": ("Wool! Soft, brown wool, floating on the wind.", "WOOL!")},
    {"q": "What were the three big rocks, really? Musk oxen, or boats?", "right": "MUSK OXEN", "wrong": ["BOATS"],
     "rev": ("Musk oxen! Standing very still, with snow on their backs.", "MUSK OXEN!")},
    {"q": "Where does a musk ox calf keep warm? Under his mama's hair, or up in a tree?", "right": "MAMA'S HAIR", "wrong": ["A TREE"],
     "rev": ("Under her long hair, right beside her warm belly.", "SO SNUG!")},
    {"q": "What did Poppy use to find the musk ox? Her nose, or her tail?", "right": "HER NOSE", "wrong": ["HER TAIL"],
     "rev": ("Her nose! Sniff, sniff, all the way to the rock.", "SNIFF!")},
    {"q": "What do musk oxen do when the cold wind blows? Huddle, or swim?", "right": "HUDDLE", "wrong": ["SWIM"],
     "rev": ("They huddle! Shoulder to shoulder, nice and close.", "HUDDLE!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

NOSEX = lambda x, s=.7: round(x + 346 * s); NOSEY = lambda y=G, s=.7: round(y - 306 * s)
R3 = lambda s=1.0: [M(1700, .74, "r3", rock=True, y=G - 60), M(1320, .86, "r2", rock=True, y=G - 30)]
BD = lambda fn, x=960, y=520, s=1.35: prop("bd", fn, x, y, s)

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the musk ox herself, her long hair swishing in the snow
    S("tundra_snow", (1130, 690, 1280), "Who has the shaggiest coat in the snow? So much hair! It swishes, and it sways, and it almost hides her feet.", q=True, beat="hook", tag="hook: the shaggy musk ox",
      cam2=(1150, 700, 1180), actors=[], props=[M(1300)],
      fx=[*SWISH(n=14, a=8), BLINK(1.0), TILT("w:shaggiest", n=1), BOB("w:swishes,", n=4), CHEW(0.1, n=12), BLINK("w:hides")],
      words=[("w:shaggiest", "SO SHAGGY!", .14, .34, .46, "sun"), ("w:swishes,", "SWISH!", .14, .5, .56, "pill")]),
    S("arctic", MC("arctic", 820, stage=MORN), "I'm Milo the bluebird, and I have never met anybody so fluffy. And we only found her because of a sneeze!", beat="hook", tag="hook: Milo",
      cam2=MC("arctic", 740, stage=MORN), actors=MORN, hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("flap", "w:never", "milo", 4), ("face", "w:sneeze!", "milo", "wow"), ("hop", "w:sneeze!", "milo")],
      words=[("w:Milo", "MILO!", .24, .3, .8, "sun"), ("w:sneeze!", "ACHOO?", .76, .3, .7, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
    # ------------------------------------------------------------ GOAL: wool floats down; somebody will be cold
    S("arctic", WIDE, "It was a chilly spring morning. Poppy the polar bear cub was out for a stroll, when something brown came floating down.", trans="iris", beat="goal", tag="a small brown something floats down",
      cam2=WIDE2, actors=[PB(160), MI(460, 400)], props=[TU(1180, 90, .55)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.1, "poppy", 360, 4.6), ("fly", 0.1, "milo", 560, 380, 4.4), SPIN(0.02, "tu", 30, 12), MOVE(0.1, "tu", -60, 3.5, 160, "sine.inOut"), ("nod", "w:stroll,", "poppy"),
          MOVE("w:when", "tu", NOSEX(520) - 1120, 3.2, NOSEY() - 250 - 20, "sine.inOut", "a brown tuft floats down to Poppy's nose"), LOOK("w:when", -12), ("face", "w:floating", "poppy", "wow")],
      words=[("w:morning.", "BRR, SPRING!", .68, .26, .56, "sun"), ("w:brown", "WHAT'S THAT?", .76, .44, .5, "pill")]),
    S("arctic", PC(stage=MORN, w=900), "Achoo! Ooh, it tickles! But it's so soft, and it's so warm. Milo, it's a tuft of wool!", who="poppy", beat="goal", tag="Poppy: it's wool!",
      cam2=PC(stage=MORN, w=800), actors=MORN, hide=["milo"], props=[TU(NOSEX(520), NOSEY() - 20, .55)],
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:Achoo!", "poppy"), MOVE("w:Achoo!", "tu", 60, .35, -130, "power2.out", "achoo! the tuft jumps"), MOVE("w:tickles!", "tu", -40, 1.2, 190, "sine.inOut"), SPIN(0.02, "tu", 18, 9, .5),
          ("face", "w:soft,", "poppy", "happy"), LOOK("w:soft,", 8), ("nod", "w:warm.", "poppy"), ("hop", "w:wool!", "poppy")],
      words=[("w:Achoo!", "ACHOO!", .3, .2, .7, "sun"), ("w:wool!", "IT'S WOOL!", .2, .36, .5, "pill")]),
    S("arctic", MC(w=900, stage=MORN), "Look up! Here comes another one. And another! Somebody's coat is coming off, bit by bit.", beat="goal", tag="Milo: somebody's coat is coming off",
      cam2=MC(w=820, stage=MORN), actors=MORN, hide=["poppy"], props=[TU(1220, 130, .5, "t1"), TU(585, 250, .45, "t2"), TU(1290, -40, .4, "t3")],
      fx=[("face", 0.02, "milo", "wow"), *[MOVE(0.05, t, dx, 6.5, dy, "none", "more tufts float by" if t == "t1" else "") for t, dx, dy in (("t1", -40, 420), ("t2", 5, 380), ("t3", -60, 440))], *[SPIN(0.02, t, 26, 10) for t in ("t1", "t2", "t3")],
          ("hop", "w:another", "milo"), ("hop", "w:another!", "milo"), ("flap", "w:coat", "milo", 3)],
      words=[("w:another", "ONE...", .2, .36, .56, "sun"), ("w:another:2", "AND ANOTHER!", .2, .5, .42, "pill")]),
    S("arctic", PC(stage=MORN), "Oh no. Then somebody is going to be chilly! I'm going to find them, and give it all back.", who="poppy", beat="goal", tag="Poppy: I'll give it all back",
      actors=MORN, hide=["milo"], props=[TU(700, G + 6, .6, "t1"), TU(770, G + 14, .55, "t2")], fx=[("face", 0.02, "poppy", "sad"), ("blinkslow", "w:somebody", "poppy", 1), ("face", "w:find", "poppy", "happy"), ("hop", "w:find", "poppy"), ("nod", "w:back.", "poppy")],
      words=[("w:chilly!", "BRR!", .3, .2, .7, "sun"), ("w:back.", "GIVE IT BACK!", .2, .35, .42, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: the wind is faster than four paws
    S("arctic", WIDE, "So she gathers the wool into a neat little pile. But whoosh! Here comes the wind, and away go the tufts, over the hill!", beat="obstacle1", hold={'A NEAT PILE': 1.2}, tag="whoosh: the wind takes the wool",
      cam2=WIDE2, actors=[PB(420), MI(620, 380)], props=[TU(780, G - 6, .6, "t1"), TU(870, G + 2, .6, "t2"), TU(824, G - 60, .6, "t3"), WIND(-420, 640, 1.2)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.1, "poppy", 90, .8), ("nod", "w:gathers", "poppy"), ("nod", "w:neat", "poppy"), MOVE("w:whoosh!", "wi", 2600, 2.6, -60, "power1.in", "whoosh: the wind blows through"),
          *[MOVE("w:wind,", t, 1300, 1.5, dy, "power1.in", "the tufts fly away" if t == "t1" else "", dl) for t, dy, dl in (("t3", -560, 0), ("t1", -380, .2), ("t2", -470, .35))], *[SPIN("w:wind,", t, 60, 6, .3) for t in ("t1", "t2", "t3")],
          ("face", "w:whoosh!", "poppy", "wow"), LOOK("w:away", -14), ("fly", "w:away", "milo", 900, 410, 1.4)],
      words=[("w:pile.", "A NEAT PILE", .72, .4, .5, "pill"), ("w:whoosh!", "WHOOSH!", .72, .24, .9, "sun")]),
    S("hilltop", WIDE, "She gallops after them, up and up, all the way to the top. But the wind is quicker than four furry paws.", trans="iris", beat="obstacle1", tag="the wind is quicker",
      cam2=(1000, 560, 1760), actors=[PB(60, y=880), MI(420, 420)], props=[TU(760, 560, .55, "t1"), TU(920, 460, .5, "t2"), TU(620, 480, .5, "t3")],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.05, "poppy", 720, 4.4), ("fly", "w:up:1", "milo", 980, 360, 3.4), *[MOVE(0.05, t, dx, 5.4, dy, "power1.in", "the wool sails off over the hill" if t == "t1" else "") for t, dx, dy in (("t1", 1500, -260), ("t2", 1400, -200), ("t3", 560, -60))], *[SPIN(0.02, t, 50, 14, .36) for t in ("t1", "t2", "t3")],
          ("face", "w:quicker", "poppy", "sad"), LOOK("w:quicker", -10)],
      words=[("w:top.", "TO THE TOP!", .3, .28, .5, "sun"), ("w:quicker", "TOO QUICK!", .28, .42, .46, "pill")]),
    S("hilltop", MC("hilltop", 800, dy=5, stage=[PB(780, y=880), MI(980, 360)]), "Got one! It's only one, but one is enough to start with.", beat="obstacle1", tag="Milo: got one!",
      actors=[PB(780, y=880), MI(980, 360)], hide=["poppy"], props=[TU(1330, 250, .55)],
      fx=[("face", 0.02, "milo", "wow"), SPIN(0.02, "tu", 20, 7), MOVE(0.05, "tu", -344, .8, 146, "power2.inOut", "Milo catches one tuft"), ("flap", "w:one!", "milo", 2), ("face", "w:only", "milo", "happy"), ("flap", "w:enough", "milo", 3)],
      words=[("w:one!", "GOT ONE!", .24, .34, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the new snow hides every footprint
    S("hilltop", PC("hilltop", 860, stage=[PB(780, y=880)]), "Whoever it is must have left footprints! We'll look for big ones, and little ones, and wiggly ones.", who="poppy", beat="obstacle2", tag="Poppy: footprints!",
      cam2=PC("hilltop", 780, stage=[PB(780, y=880)]), actors=[PB(780, y=880)], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:footprints!", "poppy"), LOOK("w:big", 12), LOOK("w:little", 22), LOOK("w:wiggly", -4), ("nod", "w:ones.", "poppy")],
      words=[("w:footprints!", "FOOTPRINTS!", .3, .2, .5, "sun"), ("w:wiggly", "WIGGLY ONES?", .2, .35, .42, "pill")]),
    S("hillmid_snow", WIDE, "But down on the other side, the snow is brand new, and very, very deep. Poppy sinks in, right up to her tummy.", trans="iris", beat="obstacle2", tag="deep new snow",
      cam2=(940, 600, 1660), actors=[PB(420, y=900), MI(620, 380)], props=[prop("bk", A.deep, 860, 838, 1.0), TU(620, 410, .42), PUFF(780, 880, .9)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.1, "poppy", 300, 3.4), ("fly", 0.1, "milo", 1000, 380, 3.4), MOVE(0.1, "tu", 380, 3.4, 0, "power2.inOut"), ("to", "w:sinks", "#{p}poppy_w", {"y": "+=70", "duration": .5, "ease": "bounce.out"}, "Poppy sinks into the snow"),
          HIDE0("#{p}pf_w"), SHOW("w:sinks", "#{p}pf_w", "", .05), *BURST("w:sinks"), ("face", "w:sinks", "poppy", "wow")],
      words=[("w:deep.", "SO DEEP!", .3, .26, .7, "sun"), ("w:sinks", "FLUMP!", .76, .34, .7, "pill")]),
    S("hillmid_snow", PC("hillmid_snow", 840, stage=[PB(760, y=960)]), "There isn't one single footprint here, Milo. The snow has covered them all up. And it's covering me up, too!", who="poppy", beat="obstacle2", tag="Poppy: not one footprint",
      cam2=PC("hillmid_snow", 740, stage=[PB(760, y=960)]), actors=[PB(760, y=960)], props=[prop("bk", A.deep, 860, 838, 1.0)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK(0.02, 14), LOOK("w:single", -6), LOOK("w:snow", 12), ("nod", "w:all", "poppy"), ("face", "w:me", "poppy", "wow"), ("hop", "w:too!", "poppy")],
      words=[("w:footprint", "NOT ONE!", .3, .2, .6, "sun"), ("w:me", "SNOWED UP!", .18, .36, .46, "pill")]),
    S("hillmid_snow", MC("hillmid_snow", 800, dy=5, stage=[MI(1100, 400)]), "Then let's ask somebody, Poppy. I can see three big, brown somebodies, way out there!", beat="obstacle2", tag="Milo: let's ask somebody",
      actors=[MI(1100, 400)], props=[TU(1100, 430, .42)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:ask", "milo"), ("face", "w:three", "milo", "wow"), ("flap", "w:way", "milo", 4)],
      words=[("w:three", "THREE?", .74, .32, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: nobody to ask: the brown shapes do not answer
    S("tundra_snow", WIDE, "So on they go, out to the wide open tundra. And there they are, one, two, three, big and round and brown.", trans="iris", beat="obstacle3", tag="three big brown shapes",
      cam2=(1040, 590, 1740), actors=[PB(60), MI(340, 400)], props=[M(1720, .5, "r3", rock=True, y=G - 90), M(1440, .56, "r2", rock=True, y=G - 60), M(1130, .62, "r1", rock=True, y=G - 20)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.1, "poppy", 380, 4.4), ("fly", 0.1, "milo", 660, 380, 4.2), ("nod", "w:tundra.", "poppy"), *[BOB(at, pid, 1, -14, .15) for at, pid in (("w:one,", "r1"), ("w:two,", "r2"), ("w:three,", "r3"))]],
      words=[("w:one,", "1", .6, .44, .9, "sun"), ("w:two,", "2", .745, .43, .9, "sun"), ("w:three,", "3", .89, .42, .9, "sun")]),
    S("tundra_snow", (820, 640, 1400), "Hello! Excuse me! Did one of you drop some wool?", who="poppy", beat="obstacle3", tag="Poppy: did you drop some wool?",
      actors=[PB(400)], props=[M(1300, 1.0, "r1", rock=True)],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Hello!", "poppy"), ("walk", "w:Excuse", "poppy", 60, .8), ("hop", "w:wool?", "poppy"), LOOK("w:wool?", -10)],
      words=[("w:Hello!", "HELLO!", .42, .22, .7, "sun")]),
    S("tundra_snow", (1240, 640, 1420), "Nobody answers. Nobody moves. There is snow piled up on their tops, and not one sound.", beat="obstacle3", tag="nobody answers",
      cam2=(1230, 650, 1300), actors=[], props=[*R3()[:1], M(1120, 1.0, "r1", rock=True)],
      fx=[("to", "w:snow", "#{p}r1-cap", {"y": -14, "duration": .2, "yoyo": True, "repeat": 1}, "snow on their tops"), ("to", "w:moves.", "#{p}snow", {"opacity": .95, "duration": .1}, "snow keeps falling"), ("to", "w:sound.", "#{p}r1-in", {"scaleY": 1.012, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 1}, "")],
      words=[("w:answers.", "HELLOOO?", .8, .2, .5, "sun"), ("w:sound.", "SHHHH...", .85, .3, .36, "pill")]),
    S("tundra_snow", MC("tundra_snow", 800, dy=5, stage=[MI(760, 420)]), "Oh, Poppy. I think they're only rocks.", beat="obstacle3", tag="Milo: only rocks",
      actors=[MI(760, 420)], props=[TU(760, 450, .42)], fx=[("face", 0.02, "milo", "sad"), ("hop", "w:Poppy.", "milo"), ("to", "w:rocks.", "#{p}milo", {"rotation": 5, "svgOrigin": "0 0", "duration": .4}, "Milo droops")],
      words=[("w:rocks.", "ROCKS.", .76, .32, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: beside the biggest rock (a little sad, nobody cries)
    S("tundra_snow", WIDE, "The snow falls thicker now. So Poppy flops down beside the biggest rock, with one small tuft between her paws.", trans="iris", beat="low", tag="Poppy flops down beside the rock",
      cam2=(940, 620, 1640), actors=[PL(520), MI(300, 420)], props=[M(1300, 1.0, "r1", rock=True), TU(800, G + 24, .5)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK("w:flops", 14), ("fly", "w:flops", "milo", 380, 520, 2.4), ("blinkslow", "w:small", "poppy", 1), SPIN("w:small", "tu", 8, 3)],
      words=[("w:thicker", "MORE SNOW...", .5, .22, .56, "pill"), ("w:small", "JUST ONE", .34, .48, .5, "sun")]),
    S("tundra_snow", C("tundra_snow", "poppy", "head", 860, -150, 20, stage=[PL(520)]), "I wanted to help so much. But the wind took the wool, and the snow took the footprints, and rocks can't talk.", who="poppy", beat="low", tag="Poppy: rocks can't talk",
      cam2=C("tundra_snow", "poppy", "head", 760, -130, 20, stage=[PL(520)]), actors=[PL(520)], props=[M(1300, 1.0, "r1", rock=True), TU(800, G + 24, .5)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK(0.02, 14), LOOK("w:wind", -4), LOOK("w:snow", 12), ("blinkslow", "w:footprints,", "poppy", 1), LOOK("w:talk.", 4)],
      words=[("w:wind", "WIND", .13, .32, .5, "pill"), ("w:snow", "SNOW", .13, .46, .5, "pill"), ("w:rocks", "ROCKS", .13, .6, .5, "pill")]),
    S("tundra_snow", (800, 700, 1200), "Milo tucks himself in beside her. That's funny, though. There's no wind here at all. And Poppy, this rock is warm!", beat="low", tag="Milo: this rock is warm",
      cam2=(770, 700, 1120), actors=[PL(420), MI(560, 380)], props=[M(1300, 1.0, "r1", rock=True)],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.1, "milo", 795, 940, 1.6), ("hop", "w:funny,", "milo"), ("face", "w:funny,", "milo", "wow"), LOOK("w:wind", -6), ("hop", "w:warm!", "milo"), ("face", "w:warm!", "poppy", "wow")],
      words=[("w:wind", "NO WIND?", .5, .22, .6, "pill"), ("w:warm!", "WARM!", .5, .38, .8, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: her nose
    S("tundra_snow", PC("tundra_snow", 860, stage=[PB(420)]), "Warm? Rocks aren't warm! Wait. I've been looking with my eyes, all day long. I should be looking with my nose!", who="poppy", beat="solution", tag="Poppy's idea: my nose",
      cam2=PC("tundra_snow", 760, stage=[PB(420)]), actors=[PB(420)], fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:aren't", "poppy"), LOOK("w:looking", -8), LOOK("w:day", 8), ("face", "w:should", "poppy", "happy"), ("hop", "w:nose!", "poppy"), ("nod", "w:nose!", "poppy")],
      words=[("w:eyes,", "NOT MY EYES...", .3, .2, .42, "pill"), ("w:nose!", "MY NOSE!", .2, .35, .56, "sun")]),
    S("tundra_snow", (680, 720, 1120), "A polar bear has a wonderful sense of smell. So first, she sniffs the little tuft. And then, she sniffs the air.", beat="fact", tag="fact: a polar bear's nose",
      cam2=(690, 710, 980), actors=[PB(420)], props=[TU(740, G - 10, .6), prop("sn", A.sniff, 690, 690, .8)],
      fx=[("face", 0.02, "poppy", "happy"), HIDE0("#{p}sn_w"), ("nod", "w:smell.", "poppy"), LOOK("w:first,", 24), SPIN("w:tuft.", "tu", 8, 3, .3), LOOK("w:then,", -14), SHOW("w:sniffs:2", "#{p}sn_w", "the smell floats to her nose"), MOVE("w:sniffs:2", "sn", 0, 1.6, -30), ("hop", "w:air.", "poppy")],
      words=[("w:wonderful", "SUPER NOSE!", .76, .24, .6, "sun"), ("w:sniffs:1", "SNIFF!", .78, .42, .6, "pill")]),
    S("tundra_snow", (900, 660, 1500), "Sniff, sniff. It's close. Sniff, sniff. It's very close. Sniff! It's the rock!", who="poppy", beat="solution", hold={'CLOSE...': 1.6}, tag="Poppy sniffs her way to the rock",
      cam2=(980, 680, 1240), actors=[PB(330)], props=[M(1340, 1.0, "r1", rock=True)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, 10), ("walk", "w:Sniff,:1", "poppy", 120, 1.2), ("nod", "w:Sniff,:1", "poppy"), ("walk", "w:Sniff,:3", "poppy", 120, 1.2), ("nod", "w:Sniff,:3", "poppy"), ("nod", "w:very", "poppy"), ("face", "w:rock!", "poppy", "wow"), LOOK("w:rock!", -8), ("hop", "w:rock!", "poppy")],
      words=[("w:close.", "CLOSE...", .4, .22, .6, "pill"), ("w:rock!", "THE ROCK?", .4, .22, .7, "sun")]),
    S("tundra_snow", (1030, 730, 860), "And then, very slowly, the rock opens one eye.", beat="solution", tag="the rock opens one eye",
      cam2=(1020, 725, 700), actors=[], props=[M(1300, 1.0, "r1", rock=True)],
      fx=[SHAKE("w:slowly,", "r1", 2), ("fromto", "w:opens", "#{p}r1-peek", {"opacity": 0, "scaleY": .05, "svgOrigin": "-286 -216"}, {"opacity": 1, "scaleY": 1, "svgOrigin": "-286 -216", "duration": .5, "ease": "back.out(1.6)"}, "one big eye opens"),
          ("to", "end", "#{p}r1-peek", {"scaleY": .05, "svgOrigin": "-286 -216", "duration": .1, "yoyo": True, "repeat": 1}, "blink")],
      words=[("w:eye.", "BLINK!", .14, .36, .6, "sun")]),
    S("tundra_snow", (1100, 690, 1320), "Flump! Off slides the snow, and up comes a great big friendly face, with horns that curl up at the ends.", beat="solution", tag="up comes a big friendly face",
      cam2=(1110, 690, 1180), actors=[], props=[M(1300, 1.0, "r1", rock=True), PUFF(1300, 640, 1.6)],
      fx=[*REVEAL("w:Flump!", "r1"), HIDE0("#{p}pf_w"), SHOW("w:Flump!", "#{p}pf_w", "", .05), *BURST("w:Flump!"), BLINK("w:big", "r1"), TILT("w:horns", "r1", 8, 2), *SWISH("w:slides", "r1", 8, 5)],
      words=[("w:Flump!", "FLUMP!", .14, .34, .6, "sun"), ("w:horns", "CURLY HORNS!", .155, .48, .38, "pill")]),
    S("tundra_snow", PC("tundra_snow", 860, stage=[PB(480)]), "You're not a rock! You're a... you're a... Milo, what is she?", who="poppy", beat="solution", tag="Poppy: what is she?",
      actors=[PB(480)], fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:rock!", "poppy"), LOOK("w:You're:2", -10), LOOK("w:you're:3", 4), LOOK("w:Milo,", -14)],
      words=[("w:rock!", "NOT A ROCK!", .3, .22, .56, "sun")]),
    S("tundra_snow", WIDE, "She's a musk ox! Three musk oxen, standing so still that the snow settled on their backs.", beat="fact", tag="three musk oxen",
      cam2=(960, 580, 1860), actors=[PB(190), MI(560, 420)], props=[M(880, .76, "r1", y=G - 40), M(1265, .76, "r2", rock=True, y=G - 20), M(1650, .76, "r3", rock=True)],
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:musk:1", "milo"), *SWISH(0.02, "r1", 10, 5), *REVEAL("w:Three", "r2", "another one shakes off the snow"), *REVEAL("w:oxen,", "r3", "and another"), BLINK("w:still", "r1"), ("face", "w:snow", "poppy", "happy"), NOD("w:backs.", "r1")],
      words=[("w:ox!", "MUSK OX!", .5, .2, .8, "sun")]),
    # ------------------------------------------------------------ the coat, and why the wool was flying
    S("tundra", (1110, 670, 1360), "Her long hair hangs down, nearly to the ground. No other animal in North America has fur this long!", trans="iris", beat="fact", tag="fact: the longest fur",
      cam2=(1110, 700, 1200), actors=[], props=[M(1300)],
      fx=[*SWISH(0.02, n=14, a=8), BLINK(0.6), ("to", "w:hangs", "#{p}ox-sk", {"scaleY": 1.05, "svgOrigin": "0 -236", "duration": .3, "yoyo": True, "repeat": 3}, "her hair reaches nearly to the ground"), TILT("w:animal", n=1), BLINK("w:long!:2")],
      words=[("w:ground.", "TO THE GROUND!", .16, .36, .36, "pill"), ("w:long!:2", "THE LONGEST!", .16, .5, .42, "sun")]),
    S("tundra", WIDE, "And underneath is a secret second coat. The long hair keeps out the wind and the snow, and the short, woolly one keeps her cosy.", beat="fact", tag="fact: two coats",
      cam2=(960, 530, 1760), actors=[], props=[BD(A.coatboard)],
      fx=[("fromto", 0.02, "#{p}bd-long", {"opacity": 0, "y": -60}, {"opacity": 1, "y": 0, "duration": .5}, "the long hair"), ("to", "w:second", "#{p}bd-soft", {"y": -12, "duration": .2, "yoyo": True, "repeat": 3}, "the soft wool under it"), ("to", 0.1, "#{p}bd-wind", {"x": 60, "duration": 1.2, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, ""),
          ("to", "w:hair", "#{p}bd-long", {"skewX": -5, "svgOrigin": "0 230", "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the long hair bends in the wind"), ("to", "w:short,", "#{p}bd-soft", {"scaleY": 1.1, "svgOrigin": "0 230", "duration": .3, "yoyo": True, "repeat": 5}, "the soft wool")],
      words=[("w:wind", "LONG HAIR", .72, .2, .56, "sun"), ("w:woolly", "SOFT WOOL", .5, .68, .6, "pill")]),
    S("tundra", (820, 650, 1420), "Soft and woolly? Then this must be yours! I brought it back, so you won't be cold.", who="poppy", beat="solution", tag="Poppy: this must be yours",
      cam2=(840, 660, 1300), actors=[PB(380)], props=[M(1290), TU(640, G - 20, .6)],
      fx=[("face", 0.02, "poppy", "wow"), *SWISH(0.02, n=10, a=4), ("nod", "w:this", "poppy"), MOVE("w:this", "tu", 110, .8, 10, "power2.out", "Poppy pushes the tuft to her"), ("face", "w:yours!", "poppy", "happy"), TILT("w:brought", n=1, a=-7), BLINK("w:cold."), ("nod", "w:cold.", "poppy")],
      words=[("w:yours!", "FOR YOU!", .4, .22, .7, "sun")]),
    S("tundra", (1180, 620, 1500), "But the musk ox gives a happy shake, and out float more and more tufts! Every spring, she lets her old winter wool go.", beat="fact", tag="fact: she lets her wool go in spring",
      cam2=(1160, 640, 1340), actors=[], props=[M(1300, tufts=True), *[TU(1300 + dx, G - 260 + dy, .55, f"f{k}") for k, (dx, dy) in enumerate(((-40, 0), (90, -30), (180, 20), (20, 40), (-120, 20)))], prop("tw", A.twig, 700, G - 10, .8)],
      fx=[*[HIDE0("#{p}f%d_w" % k) for k in range(5)], *SWISH(0.02, n=12, a=4), SHAKE("w:shake,", n=8), HIDE("w:shake,", "#{p}ox-tuft", "the loose wool comes off", .3), *[SHOW("w:shake,", "#{p}f%d_w" % k, "", .1) for k in range(5)],
          *[MOVE("w:shake,", f"f{k}", dx, 6.0, dy, "sine.out", "tufts float away" if k == 0 else "") for k, (dx, dy) in enumerate(((-150, -440), (40, -380), (330, -230), (-40, -470), (-610, -20)))], *[SPIN("w:shake,", f"f{k}", 30, 9) for k in range(5)], NOD("w:spring,"), BLINK("w:old")],
      words=[("w:shake,", "SHAKE, SHAKE!", .3, .2, .46, "sun"), ("w:spring,", "EVERY SPRING", .14, .36, .38, "pill")]),
    S("tundra", MC("tundra", 800, stage=[MI(700, 400)]), "She isn't losing her coat, Poppy. She's just finished with it!", beat="solution", tag="Milo: she's finished with it",
      actors=[MI(700, 400)], props=[TU(930, 150, .4, "t1"), TU(480, 90, .36, "t2")], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:losing", "milo"), *[MOVE(0.05, t, 30, 5, 260, "none") for t in ("t1", "t2")], SPIN(0.02, "t1", 24, 8), SPIN(0.02, "t2", 24, 8), ("flap", "w:finished", "milo", 3), ("hop", "w:it!", "milo")],
      words=[("w:finished", "ALL DONE!", .76, .34, .6, "sun")]),
    S("tundra", (820, 650, 1420), "So nobody is cold? And I can keep it? It's the softest present in the whole wide Arctic!", who="poppy", beat="solution", hold={'YES, KEEP IT!': 1.3}, tag="Poppy: the softest present",
      cam2=(820, 660, 1290), actors=[PB(380)], props=[M(1290), TU(700, G - 14, .7), TU(770, G + 8, .6, "t2")],
      fx=[("face", 0.02, "poppy", "wow"), *SWISH(0.02, n=11, a=4), NOD("w:keep"), ("face", "w:softest", "poppy", "happy"), ("hop", "w:softest", "poppy"), BLINK("w:present"), ("nod", "w:Arctic!", "poppy")],
      words=[("w:keep", "YES, KEEP IT!", .42, .22, .56, "pill"), ("w:softest", "SO SOFT!", .42, .22, .7, "sun")]),
    S("tundra", WIDE, "And it's so warm! Musk ox wool is about eight times warmer than the wool of a sheep.", beat="fact", tag="fact: eight times warmer",
      cam2=(960, 530, 1800), actors=[], props=[BD(A.warmboard)],
      fx=[HIDE0(",".join("#{p}bd-s%d" % k for k in range(1, 9)))] + [("fromto", "w:eight", "#{p}bd-s%d" % k, {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .25, "delay": (k - 1) * .13, "ease": "back.out(2)"}, "eight little suns" if k == 1 else "") for k in range(1, 9)],
      words=[("w:eight", "8 TIMES!", .69, .2, .6, "sun"), ("w:sheep.", "SHEEP", .31, .2, .5, "pill")]),
    # ------------------------------------------------------------ the wind comes back: they huddle, and the calf under his mama's hair
    S("tundra_snow", WIDE, "Then the wind comes puffing back. But this time, watch the musk oxen. They shuffle in, shoulder to shoulder, and huddle.", trans="iris", beat="fact", hold={'WHOOSH!': 2.4}, tag="fact: they huddle",
      cam2=(980, 590, 1760), actors=[PB(200), MI(560, 420)], props=[M(900, .8, "r1", y=G - 40), M(1330, .8, "r2", y=G - 20), M(1790, .8, "r3"), WIND(-500, 420, 1.2)],
      fx=[("face", 0.02, "poppy", "wow"), MOVE(0.3, "wi", 2900, 4.0, 40, "none", "the wind puffs past"), *[x for pid in ("r1", "r2", "r3") for x in SWISH(0.02, pid, 14, 7, what="")], *WALKOX("w:shuffle", -100, 1.8, "r2", "they shuffle in"), *WALKOX("w:shuffle", -230, 2.2, "r3", ""),
          BLINK("w:huddle.", "r1"), NOD("w:huddle.", "r2"), ("fly", "w:shuffle", "milo", 930, 530, 1.6), ("face", "w:huddle.", "poppy", "happy")],
      words=[("w:puffing", "WHOOSH!", .5, .22, .7, "pill"), ("w:huddle.", "HUDDLE!", .74, .22, .9, "sun")]),
    S("tundra_snow", (1380, 720, 1200), "Then the mama's long hair gives a wiggle. Somebody is in there! And out peeks a small, fuzzy face.", beat="fact", hold={"WIGGLE...": 2.0}, tag="a small face under mama's hair",
      cam2=(1370, 730, 1100), actors=[], props=[M(1300, calf=True)],
      fx=[("to", "w:wiggle.", "#{p}ox-sk", {"skewX": 6, "svgOrigin": "74 -236", "duration": .12, "yoyo": True, "repeat": 11}, "the hair wiggles"), *CURTAIN("w:out"), BLINK("w:small,", "oxk"), ("to", "w:fuzzy", "#{p}ox-ck", {"rotation": 6, "svgOrigin": "74 -128", "duration": .3, "yoyo": True, "repeat": 3}, "the calf tilts his head")],
      words=[("w:wiggle.", "WIGGLE...", .87, .34, .42, "pill"), ("w:out", "PEEKABOO!", .87, .34, .44, "sun")]),
    S("tundra_snow", (1370, 725, 1100), "A musk ox calf keeps warm right there, under his mama's long hair, next to her big, warm belly.", beat="fact", tag="fact: the calf keeps warm under her hair",
      cam2=(1370, 715, 1180), actors=[], props=[M(1300, calf=True)],
      fx=[*CURTAIN(0.02), *SWISH(0.3, n=10, a=3, what=""), BLINK("w:calf", "oxk"), TILT("w:mama's", a=-6, n=1), BLINK("w:mama's"), ("to", "w:belly.", "#{p}ox-ck", {"y": -8, "duration": .25, "yoyo": True, "repeat": 3}, "he snuggles up")],
      words=[("w:warm", "SO SNUG!", .88, .36, .48, "sun")]),
    S("tundra", (800, 680, 1300), "Hello, little one! You have a whole house made of hair!", who="poppy", beat="solution", tag="Poppy: a house made of hair",
      actors=[PB(360)], props=[CALF(960, 1.0)], fx=[("face", 0.02, "poppy", "wow"), ("nod", "w:Hello,", "poppy"), BOB("w:little", "ca", 2, -40, .2), ("face", "w:house", "poppy", "happy"), ("hop", "w:hair!", "poppy"), BLINK("w:whole", "ca"), BOB("w:hair!", "ca", 2, -40, .2)],
      words=[("w:little", "HELLO, FUZZY!", .5, .22, .56, "sun")]),
    # ------------------------------------------------------------ the rhyme (said), then the tune (instruments)
    S("tundra", (900, 640, 1560), RHYME, who="poppy", beat="solution", hold={'SHAGGY, SHAGGY!': 2.2, 'SWISH LEFT!': 1.0, 'SWISH RIGHT!': 1.1}, tag="Poppy's rhyme",
      cam2=(930, 660, 1440), actors=[PB(400)], props=[M(1290)],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Shaggy,", "poppy"), *SWISH(0.02, n=6, a=4, what=""), ("nod", "w:softest", "poppy"), ("to", "w:left,", "#{p}ox-sk", {"skewX": 14, "svgOrigin": "0 -250", "duration": .5, "ease": "back.out(1.5)"}, "swish to the left"), ("to", "w:right,", "#{p}ox-sk", {"skewX": -14, "svgOrigin": "0 -250", "duration": .5, "ease": "back.out(1.5)"}, "swish to the right"),
          ("to", "w:left,", "#{p}poppy", {"rotation": -5, "svgOrigin": "0 0", "duration": .4}, ""), ("to", "w:right,", "#{p}poppy", {"rotation": 5, "svgOrigin": "0 0", "duration": .4}, ""), ("to", "w:huddle", "#{p}poppy", {"rotation": 0, "svgOrigin": "0 0", "duration": .4}, ""), ("walk", "w:huddle", "poppy", 60, .8), ("to", "w:close,", "#{p}ox-sk", {"skewX": 0, "svgOrigin": "0 -250", "duration": .6}, ""), BLINK("w:snuggle")],
      words=[("w:Shaggy,", "SHAGGY, SHAGGY!", .4, .22, .5, "sun"), ("w:left,", "SWISH LEFT!", .4, .22, .5, "pill"), ("w:right,", "SWISH RIGHT!", .4, .22, .5, "pill"), ("w:snuggle", "SNUGGLE!", .4, .22, .6, "sun")]),
    S("tundra", WIDE, who="", sing=SING_PLAY, beat="song", hold={'SWISH!': 2.3, 'SHAGGY, SHAGGY!': 2.3}, tag="song: the shaggy swish tune", cam2=(960, 620, 1660),
      actors=[PB(330), MI(620, 430)], props=[M(1630, .8, "r2", y=G - 40), M(1130), CALF(800, .7, "ca", y=G + 50)],
      fx=[("face", 0.02, "poppy", "happy"), *SWISH(TB(0), "ox", 15, 12, 60 / 96, "the musk oxen swish to the tune"), *SWISH(TB(0), "r2", 15, 12, 60 / 96, ""), BOB(TB(0), "ca", 8, -46, 30 / 96), ("sway", TB(0), "poppy", 4, 16),
          *[("hop", TB(k), "milo") for k in (2, 6, 10, 14)], *[NOD(TB(k), "ox", 1) for k in (0, 4, 8, 12)], BLINK(TB(7)), BLINK(TB(11), "r2")],
      words=[(TB(0), "SWISH!", .56, .2, .8, "sun"), (TB(4), "SWISH!", .8, .22, .8, "pill"), (TB(8), "SHAGGY, SHAGGY!", .58, .2, .6, "sun"), (TB(12), "SNUGGLE!", .8, .22, .7, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the nest of wool, and one last tuft
    S("tundra_eve", WIDE, "When the sky turns pink, the wind goes to sleep. The musk oxen stroll on across the tundra, and the calf trots along beside them.", trans="iris", beat="ending", hold={'PINK SKY!': 2.4}, tag="evening: the musk oxen stroll on",
      cam2=(960, 575, 1860), actors=[PB(220), MI(480, 410)], props=[M(1290, .74, "r2", flip=True, y=G - 60), M(1000, .84, "r1", flip=True, y=G - 16), CALF(760, .66, "ca", True, y=G + 30)],
      fx=[("face", 0.02, "poppy", "happy"), *WALKOX("w:stroll", 420, 5.5, "r1", "the musk oxen walk on"), *WALKOX("w:stroll", 460, 5.5, "r2", ""), MOVE("w:stroll", "ca", 470, 5.5, 0, "none", "the calf trots along"), BOB("w:stroll", "ca", 9, -24, .28), *SWISH(0.02, "r1", 16, 7, what=""), *SWISH(0.02, "r2", 16, 7, what=""), ("nod", "w:sleep.", "poppy"), ("flap", "w:calf", "milo", 4)],
      words=[("w:pink,", "PINK SKY!", .5, .22, .6, "sun"), ("w:trots", "TROT, TROT!", .5, .22, .56, "pill")]),
    S("arctic_eve", WIDE, "And beside her snowy hill, Poppy makes the cosiest bed in the Arctic, all lined with soft, brown wool. There's even a little one for Milo.", trans="iris", beat="ending", tag="a bed of wool for two",
      cam2=(930, 640, 1560), actors=[PL(620, G + 20), MS(1240, G - 12)], props=[prop("ne", A.nest, 660, G + 66, 1.12), prop("n2", A.nest, 1240, G + 20, .5)],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:cosiest", "poppy"), ("to", "w:lined", "#{p}ne", {"y": -12, "duration": .2, "yoyo": True, "repeat": 3}, "the soft wool bed"), ("hop", "w:Milo.", "milo"), ("nod", "w:wool.", "poppy")],
      words=[("w:cosiest", "SO COSY!", .5, .24, .7, "sun"), ("w:Milo.", "ONE FOR ME!", .78, .3, .5, "pill")]),
    S("arctic_eve", MC("arctic_eve", 760, stage=[MS(1240, G - 12)], dy=-20), "My toes have never, ever been this warm.", beat="ending", tag="Milo: warm toes",
      actors=[MS(1240, G - 12)], props=[prop("n2", A.nest, 1240, G + 20, .5)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:toes", "milo"), ("flap", "w:warm.", "milo", 2)],
      words=[("w:warm.", "WARM TOES!", .76, .3, .6, "sun")]),
    S("arctic_eve", C("arctic_eve", "poppy", "head", 920, -60, 0, stage=[PL(620, G + 20)]), "And just then, one last little tuft comes floating down, and lands right on Poppy's nose. Achoo!", beat="ending", tag="callback: one last tuft",
      cam2=C("arctic_eve", "poppy", "head", 820, -50, 0, stage=[PL(620, G + 20)]), actors=[PL(620, G + 20)], props=[prop("ne", A.nest, 660, G + 66, 1.12), TU(1050, 440, .5)],
      fx=[("face", 0.02, "poppy", "happy"), SPIN(0.02, "tu", 26, 12), MOVE(0.3, "tu", 620 + 228 - 1050, 5.2, G + 20 - 168 - 440, "sine.inOut", "one last tuft floats down"), LOOK("w:last", -10), ("face", "w:lands", "poppy", "wow"), ("hop", "w:Achoo!", "poppy"), MOVE("w:Achoo!", "tu", 90, .4, -170, "power2.out", "achoo!")],
      words=[("w:Achoo!", "ACHOO!", .3, .26, .9, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our woolly day?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo")])]


def _mid(question):
    """the cue of the first word of the question's second sentence, with its number when the word is said twice (a "?" comes on there)"""
    ws = question.split(); k = next(i + 1 for i, w in enumerate(ws) if w.endswith("?"))
    key = lambda w: w.strip(".,!?").lower(); n = sum(1 for w in ws[:k + 1] if key(w) == key(ws[k]))
    return f"w:{ws[k]}:{n}" if n > 1 or sum(1 for w in ws if key(w) == key(ws[k])) > 1 else f"w:{ws[k]}"


for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]; r = options[correct]; w0 = f"w:{line.split()[0]}"; tag = f"quiz {n}: {r.lower()}"
    sg = ("signs", f"w:{last}" if sum(1 for w in question.split() if w.strip('?.,').lower() == last.strip('?.,').lower()) == 1 else f"w:{last}:2", options, correct, "wait:2.0")
    mark = [(_mid(question), "?", .07, .36, 1.3, "sun")]
    if r in ("WOOL", "HER NOSE"):
        qp = []
        QUIZ.append(S("tundra", (620, 660, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[PB(480)], props=qp,
                      fx=[("face", 0.02, "poppy", "happy"), ("nod", 0.4, "poppy"), LOOK(2.0, 10), ("nod", 4.2, "poppy"), sg], words=mark))
        QUIZ.append(S("tundra", (640, 700, 1060), line, beat="quiz", part=0, tag=tag, actors=[PB(480)], props=[TU(800, G - 16, .8)] + ([prop("sn", A.sniff, 750, 700, .7)] if r == "HER NOSE" else []),
                      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.3, 18), SPIN(0.1, "tu", 10, 8), ("hop", 1.6, "poppy")], words=[(w0, word, .76, .3, .8, "sun")]))
    elif r == "MAMA'S HAIR":
        QUIZ.append(S("tundra", (1260, 640, 1360), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[], props=[M(1300, calf=True)],
                      fx=[*SWISH(0.02, n=18, a=4), BLINK(1.0), BLINK(4.4), sg], words=mark))
        QUIZ.append(S("tundra", (1330, 740, 1080), line, beat="quiz", part=0, tag=tag, actors=[], props=[M(1300, calf=True)],
                      fx=[*CURTAIN(0.3), BLINK(1.6, "oxk"), TILT(1.2, a=-6, n=1), BLINK(3.0, "oxk")], words=[(w0, word, .74, .24, .8, "sun")]))
    elif r == "HUDDLE":
        QUIZ.append(S("tundra_snow", (1310, 600, 1620), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[], props=[M(1100, .9, "r1", y=G - 20), M(1740, .86, "r2")],
                      fx=[*SWISH(0.02, "r1", 18, 6), *SWISH(0.02, "r2", 18, 6, what=""), BLINK(1.4, "r1"), sg], words=mark))
        QUIZ.append(S("tundra_snow", (1280, 620, 1560), line, beat="quiz", part=0, tag=tag, actors=[], props=[M(1100, .9, "r1", y=G - 20), M(1740, .86, "r2")],
                      fx=[*SWISH(0.02, "r1", 12, 6), *SWISH(0.02, "r2", 12, 6, what=""), *WALKOX(0.2, -250, 1.6, "r2", "they huddle"), NOD(2.2, "r1")], words=[(w0, word, .7, .2, .8, "sun")]))
    else:                                    # MUSK OXEN: the snowy rock, then the musk ox
        QUIZ.append(S("tundra_snow", (1200, 620, 1460), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[], props=[M(1260, rock=True)],
                      fx=[SHAKE(1.5, n=2), SHAKE(4.5, n=2), sg], words=mark))
        QUIZ.append(S("tundra_snow", (1200, 680, 1260), line, beat="quiz", part=0, tag=tag, actors=[], props=[M(1260, rock=True), PUFF(1260, 640, 1.5)],
                      fx=[*REVEAL(0.15), HIDE0("#{p}pf_w"), SHOW(0.2, "#{p}pf_w", "", .05), *BURST(0.25), BLINK(1.8), NOD(2.6)], words=[(w0, word, .74, .22, .7, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("arctic_eve", WIDE, "What a soft and woolly day. Thank you, Poppy, for caring about somebody you hadn't even met yet. Sleep tight!", beat="ending", tag="goodbye friends",
      cam2=(930, 620, 1620), actors=[PL(620, G + 20), MS(1240, G - 12)], props=[prop("ne", A.nest, 660, G + 66, 1.12), prop("n2", A.nest, 1240, G + 20, .5)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:caring", "poppy"), ("hop", "w:met", "milo"), ("blinkslow", "w:Sleep", "poppy", 1), ("nod", "w:tight!", "poppy")],
      words=[("w:Thank", "THANK YOU, POPPY!", .5, .24, .56, "sun"), ("w:Sleep", "SLEEP TIGHT!", .5, .4, .5, "pill")]),
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
]

# thumbnail (thumb.py): one object: the big shaggy musk ox in the falling snow; none of the title's words
THUMBS = {
    "za_ep78": {"place": "tundra_snow", "cam": (1130, 655, 1230), "actors": [],
                "props": [(A.musk, 1350, 935, 1.04)],
                "words": [("SO", 310, 235, 210, "sun", -6), ("FLUFFY!", 325, 430, 150, "sun", -6)]},
}
