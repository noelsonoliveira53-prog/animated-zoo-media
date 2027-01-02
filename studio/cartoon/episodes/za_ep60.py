"""za_ep60 - Milo's Zoo Adventures: "Who Flashes Blue Through the Jungle?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey, Milo the bluebird and a blue morpho butterfly (new drawing, no voice: it flies, flashes blue and brown,
lands, folds its wings, uncurls its mouthpart and sips). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story
without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL
PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).

The story: a bright blue flash zips past Mango's branch (the hook, on frame one), and Mango wants to see it up close (goal). SO she runs
after it along the path: obstacle 1 (too fast): it zigzags up, down and round the trees, dipping by the fallen fruit, much too quick for
Milo. BUT it lands by some brown leaves and the blue is gone: obstacle 2 (can't see it): only brown, and something with round spots like
eyes; when Milo comes close it opens, flashes blue and is away. SO Mango tries a big red flower: obstacle 3 (the wrong idea): the flash
zips over and round the flower and does not stop. Low moment at the picnic: "maybe it doesn't want to meet a monkey" (a little sad, never
crying; Milo lands close). Her lunch fruit is too old and squishy for her: Milo remembers the flash dipping by the fallen fruit; Mango's
idea: put the squishy fruit on her branch and sit very still. Down comes a blue morpho butterfly: blue on top, brown with eyespots
underneath, the brown hides it when its wings are closed, blue and brown flash when it flies; it sips the fruit juice through a long
mouthpart like a drinking straw and tastes with sensors on its legs. Mango SAYS the rhyme, the tune on instruments. Evening: callback to
the morning's blue flash. Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased in fear:
Mango and Milo follow the butterfly only to see it.

FACTS, read at the source on Dec 16 2026, about 9:20 AM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all six loaded, one as a stored copy of Oct 26 2026):
 [RA]   Rainforest Alliance, Blue morpho butterfly (rainforest-alliance.org/species/blue-butterfly; loaded live):
        "The underside of the morpho's wings, on the other hand, is a dull brown color with many eyespots"; "providing camouflage against
        predators such as birds and insects when its wings are closed"; "When the blue morpho flies, the contrasting bright blue and dull
        brown colors flash"; "Adults use a long, protruding mouthpart called a proboscis as a drinking straw to sip the juice of rotting
        fruit"; "Blue morphos taste fruit with sensors on their legs"; "Blue morphos live in the tropical forests of Latin America from
        Mexico to Colombia."; "The blue morpho is among the largest butterflies in the world, with wings spanning from five to eight inches."
 [FM]   Florida Museum of Natural History, Blue morpho butterflies in exhibit (floridamuseum.ufl.edu/exhibits/blog/blue-morpho-butterflies-in-exhibit):
        "The iridescent blue dorsal (top) sides of their wings are eye-catching."; "The ventral (bottom) sides of their wings are mostly
        brown, with a varying number of eyespots."; "Blue morphos feed on decaying fruit instead of flowers"; "are native to tropical
        Central and South America"; "With a wingspan of 5 to 8 inches across"
 [IFAS] University of Florida IFAS, Featured Creatures EENY631 Blue morpho (ask.ifas.ufl.edu/publication/IN1101; the reader's stored copy of
        Oct 26 2026): "the undersides of the wings are brown and have a cryptic coloration and pattern"; "Large eyespots are present on the
        ventral (bottom) side of the forewings and hindwings."; "making the butterfly somewhat camouflaged in the forest"; "often feed on
        decaying fruits."; "abundant in tropical environments in Central and South America"
 [SI]   Smithsonian National Museum of Natural History, Science How? butterfly adaptations, video transcript (naturalhistory.si.edu, PDF):
        "That exposes the dark, dull brown coloration, which is a good camouflage if you happen to be in a tree."; "when it's resting, it
        folds its wings up and you can see the pattern it uses to camouflage."
 [FM2]  Florida Museum, Blue in a sea of green (floridamuseum.ufl.edu/exhibits/blog/blue-in-a-sea-of-green): "the Blue Morpho is only blue on
        the top, or dorsal, side of its wings"
 Said as facts: blue on top [FM, FM2], brown with round spots like eyes underneath [RA, FM, IFAS]; with its wings closed the brown helps it
 hide in the forest [RA, IFAS, SI]; when it flies the blue and the brown flash [RA]; it is one of the biggest butterflies in the world [RA];
 it sips the juice of old, soft fruit through a long mouthpart like a drinking straw [RA; FM, IFAS "decaying fruit"]; it tastes the fruit
 with little tasters on its legs [RA "sensors on their legs"]; it eats fruit, not flowers [FM "instead of flowers"]; blue morphos live in
 warm rainforests in Central and South America [FM, IFAS; RA "tropical forests of Latin America"].
 NOT said as facts (the story's): that it comes back to the same branch, that it seems to vanish on purpose, that it "likes" Mango; the
 eyespots' purpose (no page read says what they are for); the blue coming from scales (read [RA, FM] but not said).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep07               # jungle_path
import art_za_ep26 as A26         # jungle_picnic
import art_za_ep32 as A32         # mangotree
import art_za_ep22 as A22         # jungle_eve
import art_za_ep54 as A54         # leafbranch
import art_za_ep60 as A           # the blue morpho, the zip, the old fruit, the brown leaves, the red flower
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

JUNGLE = {"leafbranch", "jungle_path", "jungle", "mangotree", "jungle_picnic", "jungle_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Mango's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep54's helper)."""
    if place not in JUNGLE or "mango" in (kw.get("hide") or ()): return cam, kw
    ma = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "mango"]
    if not ma: return cam, kw
    fy = ma[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep51/za_ep59's helper). Feet above the caption band first."""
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


EP = {"id": "za_ep60", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Flashes Blue Through the Jungle?", "thumb_text": "SO SHINY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who flashes blue through the jungle? A bright blue flash zips past Mango's branch, and Mango the spider monkey wants to "
                      "see it up close. But it is much too quick to follow, then the blue disappears by some brown leaves, and it flies right "
                      "past her lovely red flower! An old, squishy fruit gives Milo and Mango an idea. A gentle jungle story for ages 2-6 "
                      "about sitting still and watching closely, with a little tune and a quiz at the end.\n"
                      "Kids see that a blue morpho butterfly is bright blue on top and brown with round spots underneath, that the brown "
                      "helps it hide when its wings are closed, that it sips the juice of very ripe fruit through a long mouthpart like a "
                      "drinking straw and tastes with its legs, and that blue morphos live in the rainforests of Central and South America.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nRainforest Alliance (blue morpho butterfly); Florida Museum of Natural History (blue morpho "
                      "butterflies; Blue in a sea of green); University of Florida IFAS Featured Creatures (blue morpho); Smithsonian "
                      "National Museum of Natural History (Science How? butterfly adaptations)."),
      "tags": ["blue morpho butterfly", "blue morpho for kids", "butterfly for kids", "butterfly cartoon", "what do butterflies eat",
               "rainforest animals for kids", "jungle animals for kids", "insects for kids", "spider monkey", "monkey cartoon",
               "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930                                                     # where feet stand on the jungle places
BR = A54.BR                                                 # the top of the low branch in "leafbranch" (620)
MA = lambda x, y=G, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
MS = lambda x, y=G + 10, s=.5: ("milo", "milo", x, y, s)                  # Milo standing
STAGES = {
    "leafbranch": [MA(540, BR), MI(300, BR - 30)],
    "jungle_path": [MA(380), MI(620, 520)],
    "jungle": [MA(560), MI(820, 500)],
    "mangotree": [MA(820), MI(560, 520)],
    "jungle_picnic": [MA(760), MI(1180, 520)],
    "jungle_eve": [MA(760, 934), MI(1040, 520)],
    "zoo_eve": [MA(760, 940), MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920)
MC = lambda place, w=780, dx=140, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)       # Mango's face on the left, room for words on the right (r1: dx -120 put the words on her head)
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

# ---------------------------------------------------------------- the butterfly and its moves
BF = lambda x, y, s=.24, closed=False, pid="bf", h=False: prop(pid, A.morpho_c if closed else A.morpho, x, y, s, h)
ZIP = lambda x, y, s=.8, pid="zp": prop(pid, A.zip_, x, y, s, True)
FRUIT = lambda x, y=G + 6, s=.7, pid="fr": prop(pid, A.oldfruit, x, y, s)
LEAVES = lambda x=1340, y=600, s=.9, pid="lv": prop(pid, A.brownleaves, x, y, s)
FLOWER = lambda x=1120, y=G + 6, s=.55, pid="fw": prop(pid, A.flower, x, y, s)


def FLAP(at, d, who="bf", fast=True):
    n = max(1, int(d / (.12 if fast else .3)))
    return [("to", at, "#{p}%s-wl,#{p}%s-wr" % (who, who), {"scaleX": .25, "svgOrigin": "0 0", "duration": .12 if fast else .3, "yoyo": True, "repeat": n | 1, "ease": "sine.inOut"}, "the butterfly flaps its wings")]
def FLASH(at, d, who="bf"):
    """in flight the blue and the brown flash: the open view and the closed view swap, again and again (Rainforest Alliance)"""
    n = max(1, int(d / .2)) | 1
    return [("to", at, "#{p}%s-op" % who, {"opacity": 0, "duration": .1, "yoyo": True, "repeat": n, "repeatDelay": .1}, "blue, brown, blue"),
            ("to", at, "#{p}%s-cl" % who, {"opacity": 1, "duration": .1, "yoyo": True, "repeat": n, "repeatDelay": .1}, "")]
def GO(at, dx, dy, d, who="bf", ease="sine.inOut", what="the butterfly flies"):
    return [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)]
def ZIG(at, dx, d, amp=90, who="bf", what="it zigzags"):
    n = max(1, int(d / .4)) | 1
    return [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-in" % who, {"y": -amp, "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def CLOSE(at, who="bf", d=.5): return [("to", at, "#{p}%s-op" % who, {"opacity": 0, "duration": d}, "it folds its wings up"), ("to", at, "#{p}%s-cl" % who, {"opacity": 1, "duration": d}, "")]
def OPEN(at, who="bf", d=.4): return [("to", at, "#{p}%s-cl" % who, {"opacity": 0, "duration": d}, "it opens its wings: blue!"), ("to", at, "#{p}%s-op" % who, {"opacity": 1, "duration": d}, "")]
def QUIVER(at, n=3, who="bf"): return [("to", at, "#{p}%s-fold" % who, {"scaleX": .9, "svgOrigin": "40 -20", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "the folded wings quiver")]
def SIP(at, who="bf"): return [("to", at, "#{p}%s-pr" % who, {"opacity": 0, "duration": .4}, "the mouthpart uncurls"), ("to", at, "#{p}%s-pr2" % who, {"opacity": 1, "duration": .4}, "")]
def SIPPING(who="bf"): return [("fromto", 0.02, "#{p}%s-pr" % who, {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("fromto", 0.02, "#{p}%s-pr2" % who, {"opacity": 1}, {"opacity": 1, "duration": .05}, "")]
def ZAP(at, d=1.2, who="zp"): return [("show", at, who), ("fromto", at, "#{p}%s" % who, {"opacity": 1}, {"opacity": 0, "duration": d, "ease": "power1.in"}, "a blue zip"),
                                      ("fromto", at, ",".join("#{p}%s-%d" % (who, k) for k in range(4)), {"scale": .4, "transformOrigin": "50% 50%"}, {"scale": 1.3, "duration": .4, "yoyo": True, "repeat": 1, "stagger": .1}, "")]
def TAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def DROOP(at): return ("to", at, "#{p}mango-tail", {"rotation": 28, "svgOrigin": "40 -80", "duration": .8, "ease": "sine.out"}, "Mango's tail droops")
def DRIP(at, who="fr"): return [("to", at, "#{p}%s-drop" % who, {"y": 14, "scale": 1.15, "transformOrigin": "50% 0%", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "a drop of sweet juice")]
def WOBBLE(at, who="fw", n=3): return [("to", at, "#{p}%s" % who, {"rotation": 4, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the flower sways")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones or a whole step from them over C G F C (the pattern of za_ep54 / za_ep59, checked by listen.py there; checked again here).
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E5:1 C5:1 G4:1 E4:1 D5:1 B4:1 G4:1", "rest": 1},      # flutter, flutter, blue on top, brown underneath each time you stop (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # sip, sip, sip the fruit so sweet, blue friend, blue friend, what a treat (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Flutter, flutter, blue on top, brown underneath each time you stop! Sip, sip, sip the fruit so sweet. Blue friend, blue friend, what a treat!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What colour is the top of the butterfly's wings? Blue, or green?", "right": "BLUE", "wrong": ["GREEN"],
     "rev": ("Bright, shining blue, right on top!", "BLUE!")},
    {"q": "And what colour are its wings underneath? Brown, or pink?", "right": "BROWN", "wrong": ["PINK"],
     "rev": ("Brown, with round spots like eyes.", "BROWN!")},
    {"q": "What did the butterfly come down to eat? Squishy fruit, or a red flower?", "right": "FRUIT", "wrong": ["FLOWER"],
     "rev": ("The sweet juice of squishy fruit!", "FRUIT!")},
    {"q": "What does the butterfly sip with, like a drinking straw? Its mouthpart, or its wings?", "right": "MOUTHPART", "wrong": ["WINGS"],
     "rev": ("Its long, thin mouthpart. Sip, sip!", "SIP, SIP!")},
    {"q": "How did Mango meet the butterfly? By running after it, or by sitting still?", "right": "STILL", "wrong": ["RUNNING"],
     "rev": ("By sitting very, very still, with the fruit.", "STILL!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

ONBR = [MA(540, BR), MI(300, BR - 30)]       # Mango on her branch, Milo beside her
FRX = 960                                     # where the squishy fruit sits on the branch
WAIT = [MA(540, BR), MI(300, BR - 30)]       # waiting very still by the fruit
LAND = (FRX + 10, BR - 76)                    # where the butterfly stands on the fruit
PATH = [MA(300), MI(560, 480)]
PIC = [MA(760), MS(1040)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: a blue flash zips past Mango's branch
    S("leafbranch", (900, 460, 1500), "Who flashes blue through the jungle? Look, Mango! Something bright blue just zipped right past your branch!", q=True, beat="hook", tag="hook: the blue flash",
      cam2=(940, 470, 1400), actors=ONBR, hide=["milo"], props=[BF(400, 250, .26), ZIP(800, 270, .7)],
      fx=[*FLAP(0.02, 8.0), *FLASH(1.2, 6.0), *ZIG(0.02, 1300, 7.0, 70), *ZAP("w:zipped", 1.4), ("face", 0.02, "mango", "wow"), ("lookat", 0.3, "mango", -4), ("hop", "w:Look,", "mango")],
      words=[("w:blue", "BLUE!", .56, .52, .9, "sun"), ("w:zipped", "ZIP!", .8, .52, .8, "pill")]),
    S("leafbranch", MC("leafbranch", 820, 140, 30, stage=ONBR), "Blue like the sky, and so quick! I want to see it up close. Which way did it go?", who="mango", beat="hook", tag="Mango: I want to see it",
      actors=ONBR, hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", 0.02, "mango", 8), ("face", "w:want", "mango", "happy"), ("hop", "w:close.", "mango"), ("arm", "w:Which", "mango", "r", -100)],
      words=[("w:close.", "UP CLOSE!", .74, .26, .7, "sun")]),
    S("leafbranch", MB("leafbranch", 820, stage=ONBR), "I'm Milo the bluebird, and Mango the spider monkey is my friend. It went that way, Mango. Come on!", beat="hook", tag="hook: Milo",
      cam2=(MB("leafbranch", 820, stage=ONBR)[0], MB("leafbranch", 820, stage=ONBR)[1], 700), actors=ONBR, hide=["mango"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("hop", "w:Come", "milo")],
      words=[("w:Milo", "MILO!", .72, .26, .8, "sun"), ("w:way,", "THAT WAY!", .72, .42, .6, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: too fast: it zigzags ahead, much too quick to follow
    S("jungle_path", WIDE, "So Mango scrambles down from her branch, and runs along the jungle path. But the blue flash zigzags ahead. Zip, zip, zip!", trans="iris", beat="goal", tag="Mango runs after the flash",
      cam2=(1040, 560, 1760), actors=PATH, props=[BF(700, 420, .22), FRUIT(1500, G + 6, .5, "f1")],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 520, 6.0), ("fly", 0.4, "milo", 1000, 440, 5.0), *FLAP(0.02, 9.0), *FLASH(0.5, 8.0), *ZIG(0.2, 900, 8.0, 90), TAIL("w:runs", 5)],
      words=[("w:Zip,:1", "ZIP, ZIP!", .3, .3, .7, "pill")]),
    S("jungle_path", MB("jungle_path", 820, stage=[MA(820), MI(1000, 440)]), "I'm a fast flyer, Mango! I'll catch up with it.", beat="obstacle1", tag="Milo: I'm a fast flyer",
      actors=[MA(820), MI(1000, 440)], hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:fast", "milo"), ("hop", "w:catch", "milo")],
      words=[("w:fast", "FAST FLYER!", .3, .26, .7, "sun")]),
    S("jungle_path", WIDE, "Milo flaps as fast as he can. But the flash goes up, and down, and round the big tree, much too quick to follow.", beat="obstacle1", tag="too quick: up, down, round",
      cam2=(1000, 540, 1800), actors=[MA(820), MI(700, 460)], props=[BF(1100, 380, .22), FRUIT(1500, G + 6, .5, "f1")],
      fx=[("fly", 0.2, "milo", 1180, 420, 4.0), *FLAP(0.02, 9.0), *FLASH(0.3, 8.0), *GO("w:up,", 200, -220, 1.0), *GO("w:down,", 160, 380, 1.0), *GO("w:round", -600, -100, 2.0), ("face", "w:quick", "milo", "wow"), ("lookat", "w:round", "mango", -6)],
      words=[("w:up,", "UP!", .3, .2, .7, "sun"), ("w:down,", "DOWN!", .3, .31, .7, "sun"), ("w:round", "ROUND!", .3, .42, .7, "pill")]),
    S("jungle_path", MC("jungle_path", 800, 140, 30, stage=[MA(820), MI(1180, 420)]), "It even dipped down low, by the fallen fruit, and then shot up again! It flies in such a wiggly way.", who="mango", beat="obstacle1", tag="Mango: a wiggly way",
      actors=[MA(820), MI(1180, 420)], hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:fallen", "mango", 14), ("lookat", "w:up", "mango", -10), ("arm", "w:wiggly", "mango", "r", -110), TAIL("w:wiggly", 5)],
      words=[("w:fruit,", "BY THE FRUIT", .74, .26, .55, "pill"), ("w:wiggly", "WIGGLY!", .74, .4, .7, "sun")]),
    S("jungle_path", MB("jungle_path", 760, stage=[MA(820), MI(1180, 420)]), "Phew! It's much better at turning than I am. And now it's gone!", beat="obstacle1", tag="Milo: and now it's gone",
      actors=[MA(820), MI(1180, 420)], hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Phew!", "milo"), ("face", "w:gone!", "milo", "sad")],
      words=[("w:Phew!", "PHEW!", .3, .26, .8, "sun"), ("w:gone!", "GONE!", .3, .42, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: can't see it: it lands by brown leaves and the blue is gone
    S("jungle", WIDE, "But look, over there! The flash lands on a twig, beside some old brown leaves. And all the blue is gone!", trans="iris", beat="obstacle2", tag="it lands: the blue is gone",
      cam2=(1080, 560, 1700), actors=[MA(560), MI(820, 500)], hide=["milo"], props=[LEAVES(), BF(1700, 300, .24)],      # render 3: Milo cut at the frame top, under NO BLUE?
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.1, "mango", 120, 1.6), *FLAP(0.02, 3.6), *GO(0.1, -300, 284, 3.4, ease="power1.out"), *CLOSE("w:lands", d=.4), ("face", "w:gone!", "mango", "wow"), ("lookat", "w:twig,", "mango", 4)],
      words=[("w:gone!", "NO BLUE?", .3, .3, .7, "pill")]),
    S("jungle", MC("jungle", 780, 140, 30, stage=[MA(680), MI(820, 500)]), "It was blue a moment ago. Now I can only see brown, brown, brown. Which one is the flash?", who="mango", beat="obstacle2", tag="Mango: only brown",
      actors=[MA(680), MI(820, 500)], hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", 0.02, "mango", 6), ("face", "w:brown,:1", "mango", "sad"), ("arm", "w:Which", "mango", "r", -100)],
      words=[("w:brown,:1", "BROWN...", .74, .26, .6, "pill"), ("w:Which", "WHICH ONE?", .74, .4, .66, "sun")]),
    S("jungle", (1360, 560, 900), "Mango looks closely at the twig. Brown leaf, brown leaf, brown leaf, and something brown, with round spots like little eyes.", beat="obstacle2", tag="something with round spots",
      cam2=(1380, 560, 820), actors=[MA(680), MI(820, 500)], hide=["mango", "milo"], props=[LEAVES(), BF(1400, 584, .3, closed=True)],
      fx=[*QUIVER("w:something", 3), ("to", "w:spots", "#{p}bf-in", {"scale": 1.06, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the spots")],
      words=[("w:spots", "ROUND SPOTS!", .3, .3, .66, "sun")]),
    S("jungle", MB("jungle", 760, stage=[MA(680), MI(1000, 420)]), "Round spots, like eyes? I'll fly a little closer, and take a better look.", beat="obstacle2", tag="Milo: I'll fly closer",
      actors=[MA(680), MI(1000, 420)], hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:closer,", "milo"), ("face", "w:look.", "milo", "happy")],
      words=[("w:closer,", "CLOSER...", .3, .26, .7, "pill")]),
    S("jungle", (1160, 520, 1300), "But as Milo comes near, the brown thing opens up. Flash! Bright blue again, and off it flutters, high into the trees.", beat="obstacle2", tag="flash: away it goes",
      cam2=(1100, 480, 1500), actors=[MA(680), MI(1000, 420)], hide=["mango"], props=[LEAVES(), BF(1400, 584, .3, closed=True)],
      fx=[("fly", 0.1, "milo", 1220, 480, 2.4), *OPEN("w:opens"), *FLAP("w:opens", 5.0), *FLASH("w:off", 3.0), *GO("w:off", 500, -500, 3.0, ease="power1.in"), ("face", "w:Flash!", "milo", "wow")],
      words=[("w:Flash!", "FLASH!", .3, .26, .9, "sun"), ("w:Bright", "BLUE AGAIN!", .3, .42, .6, "pill")]),
    S("jungle", MC("jungle", 780, 140, 30, stage=[MA(680), MI(1220, 480)]), "Brown, then blue, then gone again! Now you see it, now you don't.", who="mango", beat="obstacle2", tag="Mango: now you see it",
      actors=[MA(680), MI(1220, 480)], hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", 0.2, "mango", -12), ("arm", "w:gone", "mango", "r", -120), ("arm", "w:don't.", "mango", "r", 0)],
      words=[("w:Brown,", "BROWN...", .74, .24, .55, "pill"), ("w:blue,", "BLUE...", .74, .36, .55, "sun"), ("w:gone", "GONE!", .74, .48, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: the wrong idea: a big red flower
    S("mangotree", WIDE, "So Mango has an idea. Beside her tree grows a big red flower. She sits by it, and waits.", trans="iris", beat="obstacle3", tag="Mango sits by a red flower",
      cam2=(1000, 600, 1700), actors=[MA(700), MI(460, 500)], props=[FLOWER(1000)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 120, 2.0), ("fly", 0.3, "milo", 520, 560, 3.0), *WOBBLE("w:flower.", "fw", 3), TAIL("w:waits.", 4)],
      words=[("w:red", "A RED FLOWER", .62, .26, .6, "sun")]),
    S("mangotree", MC("mangotree", 780, 140, 30, stage=[MA(820), MI(560, 520)]), "Lots of butterflies visit flowers. Come and see, blue friend! Here's a lovely red one, just for you.", who="mango", beat="obstacle3", tag="Mango: come and see",
      actors=[MA(820), MI(560, 520)], hide=["milo"], props=[FLOWER(1100)], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Come", "mango", "r", -110), ("arm", "w:lovely", "mango", "r", -40), ("nod", "w:you.", "mango"), *WOBBLE("w:red", "fw", 2)],
      words=[("w:Come", "COME AND SEE!", .3, .26, .6, "pill")]),
    S("mangotree", (1060, 520, 1500), "Here comes the blue flash, zipping by. It flies over the flower, round the flower, and right past it.", beat="obstacle3", tag="it flies right past the flower",
      cam2=(1080, 520, 1400), actors=[MA(820), MI(560, 520)], hide=["milo"], props=[FLOWER(1100), BF(200, 540, .24)],      # render 2: the butterfly flew above the frame (camera moved down for the feet);: Milo sat under the mark, cut at the frame top
      fx=[*FLAP(0.02, 9.0), *FLASH(0.3, 8.0), *GO(0.1, 840, 0, 2.0), *GO("w:over", 120, -100, 1.0), *GO("w:round", 180, 200, 1.2), *GO("w:past", 900, -300, 1.8, ease="power1.in"), ("face", "w:past", "mango", "wow"), ("lookat", "w:over", "mango", -6)],
      words=[("w:over", "OVER...", .82, .26, .55, "pill"), ("w:round", "ROUND...", .82, .38, .55, "pill"), ("w:past", "PAST!", .82, .5, .7, "sun")]),
    S("mangotree", MB("mangotree", 760, stage=[MA(820), MI(560, 520)]), "It didn't stop at all! That butterfly doesn't want the flower.", beat="obstacle3", tag="Milo: it didn't stop",
      actors=[MA(820), MI(560, 520)], hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:stop", "milo"), ("face", "w:flower.", "milo", "sad")],
      words=[("w:stop", "NO STOP!", .72, .26, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad at the picnic (nobody cries; Milo comes close)
    S("jungle_picnic", WIDE, "Mango walks to her picnic blanket, and sits down. Her long tail droops, down to the ground.", trans="cut", beat="low", tag="Mango sits at her picnic",
      cam2=(900, 620, 1600), actors=[MA(560), MI(1300, 500)], props=[FRUIT(1080, G + 6, .7)],
      fx=[("face", 0.02, "mango", "sad"), ("walk", 0.2, "mango", 200, 3.0), DROOP("w:droops,"), ("lookat", "w:ground.", "mango", 12)],
      words=[("w:droops,", "DROOP...", .4, .26, .7, "pill")]),
    S("jungle_picnic", MC("jungle_picnic", 800, 140, 30, stage=PIC), "Too quick to follow, too hard to see, and it flew right past my flower. Maybe it just doesn't want to meet a monkey.", who="mango", beat="low", tag="Mango: maybe not",
      actors=PIC, hide=["milo"], fx=[("face", 0.02, "mango", "sad"), ("lookat", 0.02, "mango", 10), ("lookat", "w:Maybe", "mango", 16), ("nod", "w:monkey.", "mango")],
      words=[("w:quick", "TOO QUICK", .74, .24, .5, "pill"), ("w:hard", "TOO HARD TO SEE", .74, .34, .5, "pill"), ("w:past", "NOT THE FLOWER", .74, .44, .5, "pill")]),
    S("jungle_picnic", (900, 700, 1200), "Milo flies down, and lands close beside her. I'm right here, Mango. And look, your lunch is waiting.", beat="low", tag="Milo comes close",
      cam2=(920, 720, 1100), actors=[MA(760), MI(1300, 500)], props=[FRUIT(1080, G + 6, .7)],
      fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 1040, G - 60, 2.6), ("face", "w:lunch", "mango", "happy"), ("lookat", "w:lunch", "mango", 14)],
      words=[("w:here,", "RIGHT HERE", .3, .26, .6, "sun")]),
    S("jungle_picnic", (1000, 760, 900), "This old fruit? It's much too soft and squishy for me. But oh, it smells so very sweet!", who="mango", beat="low", tag="Mango: the squishy fruit",
      cam2=(1020, 780, 820), actors=PIC, hide=["milo"], props=[FRUIT(1080, G + 6, .7)],
      fx=[("face", 0.02, "mango", "happy"), ("lookat", 0.02, "mango", 16), *DRIP("w:squishy"), ("face", "w:sweet!", "mango", "wow")],
      words=[("w:squishy", "SQUISHY!", .72, .26, .7, "pill"), ("w:sweet!", "SO SWEET!", .72, .4, .66, "sun")]),
    # ------------------------------------------------------------ SOLUTION: the flash dipped by the fallen fruit: put the fruit out, sit still
    S("jungle_picnic", MB("jungle_picnic", 760, stage=PIC), "Sweet and squishy! Mango, remember? The flash dipped down low, right by the fallen fruit!", beat="solution", tag="Milo: remember the fallen fruit",
      actors=PIC, hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:remember?", "milo"), ("hop", "w:fruit!", "milo")],
      words=[("w:remember?", "REMEMBER?", .3, .26, .7, "sun")]),
    S("jungle_picnic", MC("jungle_picnic", 800, 140, 30, stage=PIC), "Maybe the blue flash is hungry for squishy fruit! So I'll put this one on my branch, and sit very, very still.", who="mango", beat="solution", tag="Mango's idea: the fruit and sitting still",
      actors=PIC, hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("face", "w:hungry", "mango", "happy"), ("hop", "w:hungry", "mango"), ("arm", "w:branch,", "mango", "r", -110), ("arm", "w:still.", "mango", "r", 0), ("nod", "w:still.", "mango")],
      words=[("w:hungry", "HUNGRY?", .74, .26, .8, "sun"), ("w:still.", "SIT STILL", .74, .4, .66, "pill")]),
    S("leafbranch", WIDE, "So Mango puts the squishy fruit on her branch, and sits as still as a sleepy sloth. Milo sits still too.", trans="iris", beat="solution", tag="the fruit on the branch: sitting still",
      cam2=(900, 520, 1700), actors=WAIT, props=[FRUIT(FRX, BR + 6, .62)],
      fx=[("face", 0.02, "mango", "happy"), ("nod", "w:still", "mango"), ("hop", "w:Milo", "milo"), ("to", "w:sloth.", "#{p}mango", {"y": "+=5", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Mango breathes slowly"), *DRIP("w:puts")],
      words=[("w:still", "STILL AS A SLOTH", .5, .24, .55, "sun")]),
    S("leafbranch", (900, 470, 1560), "Flutter, flutter. Down comes the blue flash, and it lands right on top of the fruit!", beat="solution", tag="it lands on the fruit",
      cam2=(900, 490, 1420), actors=WAIT, props=[FRUIT(FRX, BR + 6, .62), BF(LAND[0] + 700, LAND[1] - 420, .3)],
      fx=[*FLAP(0.02, 5.6), *GO(0.1, -700, 420, 4.6, ease="power2.out"), *FLAP(4.8, 2.0, fast=False), ("face", "w:Down", "mango", "wow"), ("lookat", "w:lands", "mango", 6)],
      words=[("w:Flutter,:1", "FLUTTER!", .74, .26, .66, "pill"), ("w:lands", "LANDED!", .74, .42, .7, "sun")]),
    S("leafbranch", MC("leafbranch", 800, 140, 30, stage=WAIT), "It's a butterfly! A big, blue butterfly, eating my fruit!", who="mango", beat="solution", tag="Mango: a butterfly!",
      actors=WAIT, hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("face", "w:big,", "mango", "happy"), ("nod", "w:fruit!", "mango")],
      words=[("w:butterfly!", "A BUTTERFLY!", .74, .26, .66, "sun")]),
    S("leafbranch", (LAND[0], LAND[1] - 40, 760), "It's a blue morpho butterfly, one of the biggest butterflies in the whole world.", beat="fact", tag="fact: one of the biggest butterflies",
      cam2=(LAND[0], LAND[1] - 40, 700), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3)],
      fx=[*FLAP(0.2, 7.0, fast=False)],
      words=[("w:morpho", "BLUE MORPHO", .26, .3, .6, "sun"), ("w:biggest", "SO BIG!", .74, .3, .66, "pill")]),
    S("leafbranch", (LAND[0], LAND[1] - 40, 700), "Its wings are bright, shining blue, on top.", beat="fact", tag="fact: blue on top",
      cam2=(LAND[0], LAND[1] - 40, 640), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3)],
      fx=[*FLAP(0.2, 4.0, fast=False), ("to", "w:shining", "#{p}bf-in", {"scale": 1.05, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the blue shines")],
      words=[("w:top.", "BLUE ON TOP", .5, .22, .6, "sun")]),
    S("leafbranch", (LAND[0], LAND[1] - 40, 700), "Then it folds its wings up tight. Underneath, they are brown, with round spots like eyes.", beat="fact", tag="fact: brown underneath",
      cam2=(LAND[0] + 20, LAND[1] - 30, 640), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3)],
      fx=[*CLOSE("w:folds", d=.6), *QUIVER("w:Underneath,", 3)],
      words=[("w:Underneath,", "BROWN UNDERNEATH", .5, .22, .55, "pill")]),
    S("leafbranch", MB("leafbranch", 760, stage=WAIT), "So that's why we couldn't see it! With its wings closed, the brown helps it hide, in the forest.", beat="fact", tag="fact: the brown helps it hide",
      actors=WAIT, hide=["mango"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:why", "milo"), ("face", "w:hide,", "milo", "happy"), ("hop", "w:forest.", "milo")],
      words=[("w:hide,", "HIDING!", .72, .26, .8, "sun")]),
    S("leafbranch", (LAND[0], LAND[1] - 60, 820), "And when it flies, the blue and the brown flash. Blue, brown, blue, brown! Now you know how it seemed to disappear.", beat="fact", tag="fact: blue and brown flash",
      cam2=(LAND[0], LAND[1] - 60, 760), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=True)],
      fx=[*OPEN("w:flies,"), *FLAP("w:flies,", 6.0, fast=False), *FLASH("w:Blue,", 3.0), *CLOSE("w:disappear.", d=.4)],
      words=[("w:Blue,", "BLUE!", .26, .3, .6, "sun"), ("w:brown,:1", "BROWN!", .74, .3, .6, "pill")]),
    S("leafbranch", (LAND[0] - 40, LAND[1] + 20, 560), "Look very closely. It uncurls a long, thin mouthpart, like a drinking straw, and sips the sweet fruit juice.", beat="fact", tag="fact: a drinking straw",
      cam2=(LAND[0] - 50, LAND[1] + 30, 500), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=True)],
      fx=[*SIP("w:uncurls"), *QUIVER("w:sips", 4), *DRIP("w:juice.")],
      words=[("w:straw,", "A DRINKING STRAW", .3, .22, .42, "sun"), ("w:sips", "SIP, SIP...", .3, .36, .45, "pill")]),
    S("leafbranch", (LAND[0] - 20, LAND[1] + 20, 620), "And it tastes the fruit with little tasters, on its legs!", beat="fact", tag="fact: it tastes with its legs",
      cam2=(LAND[0] - 20, LAND[1] + 30, 560), actors=WAIT, hide=["mango", "milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=True)],
      fx=[*SIPPING(), ("to", "w:legs!", "#{p}bf-feet", {"y": -6, "duration": .2, "yoyo": True, "repeat": 5}, "its legs tap the fruit")],
      words=[("w:tasters,", "TASTY LEGS!", .28, .24, .55, "sun")]),
    S("leafbranch", MC("leafbranch", 800, 140, 30, stage=WAIT), "So it doesn't want flowers. It wants old, squishy fruit, just like the fruit I didn't want!", who="mango", beat="solution", tag="Mango: it wants squishy fruit",
      actors=WAIT, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("nod", "w:flowers.", "mango"), ("hop", "w:squishy", "mango"), TAIL("w:fruit!:2", 5)],
      words=[("w:squishy", "SQUISHY FRUIT!", .74, .26, .6, "sun")]),
    S("leafbranch", MB("leafbranch", 760, stage=WAIT), "Blue morphos live in warm rainforests, in Central and South America. A jungle, just like yours, Mango!", beat="fact", tag="fact: rainforests of Central and South America",
      actors=WAIT, hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:rainforests,", "milo"), ("hop", "w:yours,", "milo")],
      words=[("w:rainforests,", "THE RAINFOREST", .72, .26, .6, "sun")]),
    S("leafbranch", WIDE, "Hello, blue friend. Sip as long as you like. I'll stay right here, very still.", who="mango", beat="solution", tag="Mango says hello softly",
      cam2=(900, 500, 1600), actors=WAIT, props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=True)],
      fx=[*SIPPING(), *QUIVER("w:Sip", 3), ("face", 0.02, "mango", "happy"), ("nod", "w:Hello,", "mango"), ("nod", "w:still.", "mango")],
      words=[("w:Hello,", "HELLO...", .3, .26, .7, "pill")]),
    # ------------------------------------------------------------ the song moment: Mango SAYS the rhyme, then the tune on instruments
    S("leafbranch", (760, 470, 1300), RHYME, who="mango", beat="solution", tag="the butterfly rhyme",
      cam2=(780, 480, 1240), actors=WAIT, hide=["milo"], props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=True)],
      fx=[*SIPPING(), *QUIVER(0.4, 4), ("face", 0.02, "mango", "happy"), ("nod", "w:top,", "mango"), ("nod", "w:stop!", "mango"), TAIL("w:Sip,:1", 5), ("arm", "w:treat!", "mango", "r", -100)],
      words=[("w:Flutter,:1", "FLUTTER!", .74, .22, .5, "pill"), ("w:Sip,:1", "SIP, SIP!", .74, .34, .5, "sun")]),
    S("leafbranch", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the butterfly tune", cam2=(900, 520, 1700),
      actors=WAIT, props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3)],
      fx=[*FLAP(TB(0), 10.0, fast=False), ("face", 0.02, "mango", "happy"), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("to", TB(0), "#{p}mango", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Mango bobs to the tune"), TAIL(TB(4), 9),
          ("word", TB(0), "FLUTTER, FLUTTER!", {"x": 1300, "y": 200, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "WHAT A TREAT!", .7, .3, .62, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening; the callback to the morning's blue flash
    S("jungle_eve", WIDE, "Now the sky turns orange and gold. The butterfly opens its wings, and flutters away. Blue, brown, blue.", trans="iris", beat="ending", tag="evening: the butterfly flutters away",
      cam2=(1000, 540, 1760), actors=[MA(760, 934), MI(1040, 520)], props=[BF(900, 640, .26, closed=True)],      # render 3: the flight crossed Milo's face
      fx=[("face", 0.02, "mango", "happy"), *OPEN("w:opens"), *FLAP("w:opens", 6.0), *FLASH("w:flutters", 4.0), *GO("w:flutters", 1100, -60, 4.0), ("lookat", "w:away.", "mango", -8)],
      words=[("w:gold.", "ORANGE AND GOLD", .27, .26, .55, "sun")]),
    S("jungle_eve", MC("jungle_eve", 800, 140, 30, stage=[MA(760, 934), MI(1040, 520)]), "This morning, a blue flash zipped past my branch. Now I know it was a butterfly, hungry for fruit.", who="mango", beat="ending", tag="Mango: now I know",
      actors=[MA(760, 934), MI(1040, 520)], hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("hop", "w:know", "mango"), ("nod", "w:fruit.", "mango"), TAIL("w:butterfly,", 5)],
      words=[("w:know", "NOW I KNOW!", .74, .26, .7, "sun")]),
    S("jungle_eve", MB("jungle_eve", 760, stage=[MA(760, 934), MI(1040, 520)]), "And when we sat still, it came to us. Quiet friends see the most!", beat="ending", tag="Milo: quiet friends",
      actors=[MA(760, 934), MI(1040, 520)], hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:most!", "milo")],
      words=[("w:Quiet", "QUIET FRIENDS!", .3, .26, .66, "pill")]),
    S("jungle_eve", MC("jungle_eve", 800, 140, 30, stage=[MA(760, 934), MI(1040, 520)]), "Goodnight, blue friend! Next time, I'll save you my very squishiest fruit.", who="mango", beat="ending", tag="Mango: goodnight, butterfly",
      actors=[MA(760, 934), MI(1040, 520)], hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Goodnight,", "mango", "r", -120), ("arm", "w:Next", "mango", "r", 0), ("nod", "w:fruit.", "mango")],
      words=[("w:Goodnight,", "GOODNIGHT!", .74, .26, .7, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our fluttery day?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "mango")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("leafbranch", (LAND[0] - 60, LAND[1] - 60, 1100), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=WAIT, hide=["mango", "milo"],
                  props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed=n % 2 == 0)],
                  fx=[*(QUIVER(0.4, 4) if n % 2 == 0 else FLAP(0.2, 8.0, fast=False)), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("leafbranch", (LAND[0], LAND[1] - 40, 760), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=WAIT, hide=["mango", "milo"],
                  cam2=(LAND[0], LAND[1] - 40, 700), props=[FRUIT(FRX, BR + 6, .62), BF(*LAND, .3, closed="BROWN" in word or "SIP" in word or "STILL" in word)],
                  fx=[*(QUIVER(0.3, 3) if ("BROWN" in word or "SIP" in word or "STILL" in word) else FLAP(0.2, 5.0, fast=False)), *(SIPPING() if "SIP" in word else [])],
                  words=[(f"w:{line.split()[0]}", word, .26, .26, .7, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("jungle_eve", WIDE, "What a bright, fluttery day. Thank you, Mango, for sitting so still!", beat="ending", tag="goodbye friends",
      cam2=(900, 600, 1700), actors=[MA(760, 934), MI(1040, 520)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:still!", "mango"), TAIL("w:fluttery", 4)],
      words=[("w:Thank", "THANK YOU, MANGO!", .3, .26, .6, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1000), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 410, 1100), hide=["mango"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: a big open blue morpho on a green leaf, Mango peeking; 1-2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep60": {"place": "leafbranch", "cam": (1000, 470, 1100), "actors": [("monkey", 640, BR, .7, False)],
                "props": [(A.oldfruit, 1080, BR + 6, .8), (A.morpho, 1090, BR - 230, .62)],
                "words": [("SO SHINY!", 470, 150, 112, "sun", -4)]},
}
