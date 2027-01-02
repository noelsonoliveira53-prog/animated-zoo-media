"""za_ep69 - Milo's Zoo Adventures: "Who Flutters Round the Lantern at Night?" (cartoon adventure, the 3D music-and-sync process: "beat").
Night forest week: Hazel the hedgehog, Milo the bluebird and a moth (new drawing, no voice). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner
Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick
at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by
instruments). IMPROVE Dec 20: the title's animal is big and moving in the very first frame.

The story: Hazel hangs a lantern by her log and somebody soft and brown whirls round and round it (the hook); Hazel wants to see its face (goal).
BUT it never sits: obstacle 1 (too quick): Hazel's head goes round until she wobbles, Milo flies beside it and sees a brown blur. It lands on the
big old tree, SO Hazel runs over, BUT nobody is there, only bark: obstacle 2 (it vanishes): one piece of bark has two feelers. Off it goes, back
to the lantern, round and round: obstacle 3 (the lantern itself muddles it up: it looks like the sky). SO Hazel, who wanted to see it, puts her
light out so that it can find its way, and it is gone. Low moment (a little sad, never crying; Milo sits close). BUT in the dark Hazel's nose
finds a sweet smell; they follow it to a clearing where pale flowers open at night; her own idea: sit still among the flowers and let the visitor
come. Down comes the moth, uncurls its tongue, drinks, and she sees its face at last. Hazel SAYS the rhyme, the tune on instruments. Back at the
log she leaves the lantern dark, and the moth sits on its handle (the callback to the first scene). Quiz, goodbye, like-and-subscribe, the intro.
Nobody is hurt, lost, crying, trapped or chased: the moth is only muddled, it is never caught or touched, nothing touches the lamp, no flame.

FACTS, read at the source on Dec 20 2026, about 7:45 PM ET (the session's page reader; quotes verbatim, under 125 characters):
 [LOC] Library of Congress, Everyday Mysteries, butterfly and moth (stored copy): "Moths are generally nocturnal, flying at night."; "A moth's
       antennae are feathery or saw-edged."
 [BK]  BioKIDS, University of Michigan, Lepidoptera: "Butterflies are active in the day, and most Moths fly at night."; "Adult Moths and
       Butterflies all have large wings that are covered with tiny scales."; "All Butterflies and nearly all Moth species have special sucking
       mouthparts that coil up into a little spiral."
 [MDC] Missouri Department of Conservation, Butterfly and Moth Facts (stored copy of Nov 27): "Moths usually fly at night and are often attracted
       to lights."; "Their antennae are feathery or threadlike"; "they generally have plump, furry bodies."
 [MDU] the same, Underwing Moths (stored copy of Dec 1): "They typically rest on tree trunks during the day, which explains their forewings'
       perfect tree-bark camouflage."; "wavy lines that mimic the random patterns of tree bark"
 [SI]  Smithsonian, BugInfo Moths (stored copy of Dec 19): "moths usually fly during the night to gather nectar at flowers."; "typically
       threadlike or feathery"; "their ability to coil up their feeding tube (the proboscis)."
 [AQ]  National Aquarium, Moths vs. Butterflies: "tiny overlapping scales, which are actually modified hairs"
 [FS]  US Forest Service, Moth Pollination (stored copy of Dec 12): "Nocturnal flowers with pale or white flowers heavy with fragrance and
       copious dilute nectar"; "Open late afternoon or night"; "some have tongues longer than their bodies."
 [NPS] National Park Service, Night Shift Pollinator (stored copy of Oct 28): "give me those pale or white flowers any night!"; "The pollen from
       the flower gets stuck on my legs, wings, and body"
 [FWS] US Fish and Wildlife Service, Nocturnal Pollinators: "are often attracted to white or pale flowers that reflect moonlight"; "a coiled
       tube-like structure called a proboscis"; "they spread pollen from plant-to-plant aiding pollination"; "primarily brown or gray coloring to
       blend in with trees"; advice: "dimming your outdoor lights"
 [IC]  Imperial College London, Feb 2 2024 (stored copy of Dec 20): "flying insects are not attracted to light, but become disorientated by it as
       they think it is the sky"
 Said as facts: a lamp can look like the sky to a flying insect and muddle it up [IC]; this moth's wings are brown with wavy lines like bark, so
 it is hard to see on a tree [MDU, FWS]; some flowers open at night, pale, with a sweet smell [FS, FWS, NPS]; moths sip nectar with a long tongue
 that curls up [FWS, FS, BK, SI]; most moths fly at night, butterflies in the day [BK, LOC, MDC]; wings covered in tiny overlapping scales [BK, AQ];
 lots of moths have feathery feelers [LOC, MDC, SI]; furry body [MDC]; pollen goes with it from flower to flower, which helps the flowers [FWS, NPS].
 NOT said: a species name (the moth is a cartoon mix), tongue lengths, that all moths drink, that moths are "attracted" to light (the 2024 study
 says otherwise), that moths rest on bark at night (the pages say by day; the story only shows this one landing), what hedgehogs smell or eat.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep17 as A17         # logglade, biglog, sniff, kit.PT["hedgehog"]
import art_za_ep40 as A40         # owlwood (the big old tree)
import art_za_ep69 as A           # the moth, the lantern, the night flowers, the board, moonglade
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep64's helper)."""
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
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep69", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Who Flutters Round the Lantern at Night?", "thumb_text": "SO SOFT!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who flutters round the lantern at night? Hazel the hedgehog hangs a little lantern by her log, and somebody soft and brown "
                      "whirls round and round it. It is much too quick to see, it disappears on the bark of the big old tree, and when Hazel kindly "
                      "puts her light out, it is gone! Then her nose finds a sweet smell in the dark. A gentle night forest story for ages 2-6 about "
                      "being kind and sitting still, with a little tune and a quiz at the end.\n"
                      "Kids see that most moths fly at night, that a bright lamp can muddle a flying moth because it looks like the sky, that brown "
                      "wavy wings look just like bark, that some pale, sweet-smelling flowers open at night, that a moth sips nectar with a long "
                      "tongue that curls up, that its wings are covered in tiny scales, and that lots of moths have feathery feelers.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nLibrary of Congress, Everyday Mysteries (Butterfly and moth); BioKIDS, University of Michigan "
                      "(Lepidoptera); Missouri Department of Conservation (Butterfly and Moth Facts; Underwing Moths); Smithsonian, BugInfo (Moths); "
                      "National Aquarium (Moths vs. Butterflies); US Forest Service (Moth Pollination); National Park Service (Night Shift "
                      "Pollinator); US Fish and Wildlife Service (Nocturnal Pollinators); Imperial College London (Flying insects and artificial "
                      "light, 2024)."),
      "tags": ["moth for kids", "moth cartoon", "moth facts for kids", "moths", "why do moths fly around lights", "night animals for kids",
               "nocturnal animals for kids", "hedgehog for kids", "hedgehog cartoon", "insects for kids", "bugs for kids", "forest animals for kids",
               "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GN = 945                                                     # where feet stand in all the night places
HZ = lambda x, y=GN, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)      # Milo flying
MS = lambda x, y=GN, s=.5: ("milo", "milo", x, y, s)                 # Milo standing
STAGES = {
    "logglade": [HZ(470), MI(760, 560)],
    "owlwood": [HZ(900), MI(560, 600)],
    "nightforest": [HZ(520), MI(980, 620)],
    "moonglade": [HZ(480), MS(190)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WD, WD2 = (960, 650, 1900), (960, 660, 1760)                # the wide view and its slow push-in: feet above the caption band
CH = lambda place, w=780, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)        # Hazel's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)
LOOK = lambda at, a: ("lookat", at, "hazel", a)
FACE = lambda at, f, who="hazel": ("face", at, who, f)
HOP = lambda at, who="hazel": ("hop", at, who)
NOD = lambda at: ("nod", at, "hazel")

# ---------------------------------------------------------------- the lantern, the log, the moth, the flowers
LX, LY = 1000, 952; LC = (LX + 120, LY - 330)                # the lantern's post, and the middle of its light
LAN = lambda lit=True: prop("la", (lambda q: A.lantern(q, lit)), LX, LY, 1.0)
LOG = lambda: prop("lg", A17.biglog, 1540, 952, .7)
DIM = lambda: prop("dm", A.dim, 0, 0, 1.0)
RX, RY = 235, 105
MT = lambda x=LC[0] - RX, y=LC[1], s=.55, pid="mt": prop(pid, A.moth_top, x, y, s)
MR = lambda x=1525, y=560, s=.8: prop("mr", A.moth_rest, x, y, s)
F1 = (1250, 960)                                             # the big flower; the moth's mouth at MOUTH when it drinks
MOUTH = (1200, 616)
MD = lambda x=MOUTH[0], y=MOUTH[1], s=.7, pid="ms": prop(pid, A.moth_side, x, y, s)
FL = lambda: [prop("f2", A.flower, 1580, 990, 1.05), prop("f3", A.flower, 990, 1030, .72), prop("f1", A.flower, *F1, 1.0)]


def FLUT(at, dur, pid="mt", d=.09):
    n = int(dur / d) | 1
    return [("to", at, "#{p}%s-wl,#{p}%s-wr" % (pid, pid), {"scaleX": .35, "svgOrigin": "0 0", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the wings flutter"),
            ("to", at, "#{p}%s" % pid, {"rotation": 12, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": int(dur / .4) | 1, "ease": "sine.inOut"}, "")]
def ORBIT(at, turns, T=2.0, rx=RX, ry=RY, pid="mt", what="round the lantern it goes"):
    """whole turns round the light, ending where it began (the left side)"""
    w = "#{p}%s_w" % pid; n = int(turns) * 2                 # n half turns; y: a quarter up, n - 1 halves, a quarter home
    return [("to", at, w, {"x": "+=%d" % (2 * rx), "duration": T / 2, "yoyo": True, "repeat": n - 1, "ease": "sine.inOut"}, what),
            ("to", at, w, {"y": "-=%d" % ry, "duration": T / 4, "ease": "sine.out"}, ""),
            ("to", at, w, {"y": "+=%d" % (2 * ry), "duration": T / 2, "delay": T / 4, "yoyo": True, "repeat": n - 2, "ease": "sine.inOut"}, ""),
            ("to", at, w, {"y": "-=%d" % ry, "duration": T / 4, "delay": T / 4 + (n - 1) * T / 2, "ease": "sine.in"}, "")]
def GO(at, pid, dx, dy, d, ease="sine.inOut", what="the moth flies"): return ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)
def GONE(pid): return ("fromto", 0.02, "#{p}%s_w" % pid, {"opacity": 0}, {"opacity": 0, "duration": .03}, "")
def VIS(at, pid, o=1, d=.12): return ("to", at, "#{p}%s_w" % pid, {"opacity": o, "duration": d}, "")
def SWING(at, n=4): return ("to", at, "#{p}la-sw", {"rotation": 5, "svgOrigin": "120 -480", "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the lantern swings a little")
def GLOW(at, n=5): return ("to", at, "#{p}la-glow", {"opacity": .6, "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the light glows")
def WING(at, dur, a=-20, d=.1, pid="ms", what="its wings flutter"): return ("to", at, "#{p}%s-wf" % pid, {"rotation": a, "svgOrigin": "-120 -56", "duration": d, "yoyo": True, "repeat": int(dur / d) | 1, "ease": "sine.inOut"}, what)
def SBOB(at, n=3, pid="ms", a=-8): return ("to", at, "#{p}%s-in" % pid, {"y": a, "duration": .45, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")
def FEEL(at, n=2, pid="ms", what="its feathery feelers wave"): return ("to", at, "#{p}%s-ant" % pid, {"rotation": 14, "svgOrigin": "-30 -66", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def BLINK(at, pid="ms"): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "the moth blinks")
def TONGUE(at, pid="ms", d=1.0): return [("to", at, "#{p}%s-coil" % pid, {"opacity": 0, "duration": .15}, "the curled tongue opens"), ("to", at, ".{p}%s-long" % pid, {"strokeDashoffset": 0, "duration": d, "ease": "power1.inOut"}, "the long tongue reaches into the flower")]
def CURL(at, pid="ms", d=.8): return [("to", at, ".{p}%s-long" % pid, {"strokeDashoffset": 171, "duration": d, "ease": "power1.inOut"}, "the tongue rolls up"), ("to", at, "#{p}%s-coil" % pid, {"opacity": 1, "duration": .2, "delay": d - .15}, "a little curl again")]
def SIP(at, n=3, pid="ms"): return ("to", at, "#{p}%s-in" % pid, {"rotation": 3, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "sip, sip")
def OPEN(at, pid, d=1.4, what="a pale flower opens"): return ("fromto", at, "#{p}%s-cup" % pid, {"scaleX": .26, "svgOrigin": "0 -190"}, {"scaleX": 1, "duration": d, "ease": "back.out(1.4)"}, what)
def SHUT(pid): return ("fromto", 0.02, "#{p}%s-cup" % pid, {"scaleX": .26, "svgOrigin": "0 -190"}, {"scaleX": .26, "duration": .03}, "")
def SWAYF(at, dur): return ("to", at, "#{p}f1,#{p}f2,#{p}f3", {"rotation": 2.5, "svgOrigin": "0 0", "duration": .9, "yoyo": True, "repeat": int(dur / .9) | 1, "ease": "sine.inOut", "stagger": .2}, "the flowers sway")
def GLF(at, n=3): return ("to", at, "#{p}f1-gl,#{p}f2-gl,#{p}f3-gl", {"opacity": .3, "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the pale flowers shine in the moonlight")
SNIFF = lambda x, y, s=.4: prop("sn", A17.sniff, x, y, s)
def SNF(at, n=2): return ("fromto", at, "#{p}sn-l1,#{p}sn-l2,#{p}sn-l3", {"opacity": 0, "y": 16}, {"opacity": 1, "y": -10, "duration": .45, "stagger": .12, "yoyo": True, "repeat": 2 * n - 1}, "a sweet smell drifts by")
def NOSE(at, n=4): return ("to", at, "#{p}hazel-neck", {"rotation": -5, "svgOrigin": "90 -110", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "sniff, sniff: Hazel's nose goes up")
DRANK = lambda: [("to", 0.02, "#{p}ms-coil", {"opacity": 0, "duration": .02}, ""), ("to", 0.02, ".{p}ms-long", {"strokeDashoffset": 0, "duration": .02}, "")]      # the tongue is already in the flower

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C G F C (bar by bar: C E G E | D G B | A F A C | G E C).
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C4:1 E4:1 G4:1 E4:1 D4:1 G4:1 B4:1", "rest": 1},
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 A4:1 C5:1 G4:1 E4:1 C4:1", "rest": 1}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Flutter by, flutter by, furry moth in the moonlit sky! Sip your supper, sweet and slow, then curl your tongue, and off you go!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "When do most moths fly? At night, or at breakfast?", "right": "NIGHT", "wrong": ["BREAKFAST"],
     "rev": ("At night, when the moon is up!", "AT NIGHT!")},
    {"q": "What did the moth sip from the flower? Sweet nectar, or warm milk?", "right": "NECTAR", "wrong": ["MILK"],
     "rev": ("Sweet nectar, with its long, long tongue!", "NECTAR!")},
    {"q": "What are a moth's wings covered in? Tiny scales, or tiny buttons?", "right": "SCALES", "wrong": ["BUTTONS"],
     "rev": ("Tiny scales, row after row!", "SCALES!")},
    {"q": "On the tree, what did the moth's wings look like? Bark, or bananas?", "right": "BARK", "wrong": ["BANANAS"],
     "rev": ("Bark! That's why Hazel couldn't see anybody.", "BARK!")},
    {"q": "What did our moth's feelers look like? Feathers, or spoons?", "right": "FEATHERS", "wrong": ["SPOONS"],
     "rev": ("Feathers! Two soft little feathers.", "FEATHERS!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

HL = [HZ(470)]
LG = [HZ(470), MI(760, 560)]
SAT = [HZ(470), MS(180)]                                     # Milo standing behind Hazel at the log
OW = [HZ(1130), MI(700, 560)]
GL = [HZ(480), MS(190)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the moth itself, big, whirling round the lantern
    S("logglade", (900, 730, 1500), "Who flutters round the lantern at night? Look, Milo! Round and round it goes, and it's much too quick for me to see!", who="hazel", q=True, beat="hook", tag="hook: round and round the lantern",
      cam2=(930, 730, 1380), actors=HL, props=[LAN(), LOG(), MT(s=.88)],
      fx=[FACE(0.02, "wow"), *FLUT(0.02, 9.5), *ORBIT(0.02, 5, 1.9), GLOW(0.1, 8), LOOK("w:lantern", -10), HOP("w:Look,"), LOOK("w:Round", -2), LOOK("w:goes,", -12), NOD("w:see!")],
      words=[("w:flutters", "WHO?", .22, .31, .8, "sun"), ("w:quick", "SO QUICK!", .22, .45, .5, "pill")]),
    S("logglade", MC("logglade", 820, stage=LG), "I'm Milo the bluebird, and I've never met anybody who loves flying in circles that much!", beat="hook", tag="hook: Milo",
      actors=LG, hide=["hazel"], fx=[FACE(0.02, "wow", "milo"), HOP("w:Milo", "milo"), ("fly", "w:never", "milo", 800, 530, 1.0), ("flap", "w:flying", "milo", 4), FACE("w:circles", "happy", "milo"), HOP("w:much!", "milo")],
      words=[("w:Milo", "MILO!", .28, .32, .8, "sun"), ("w:circles", "CIRCLES!", .78, .34, .6, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL: Hazel wants to see its face
    S("logglade", WD, "It's a warm, dark evening, and Hazel the hedgehog has just hung a new lantern beside her log. And already, she has a visitor.", trans="iris", beat="goal", tag="a new lantern, and a visitor",
      cam2=WD2, actors=[HZ(200), MI(500, 540)], props=[LAN(), LOG(), MT(2080, 420, .6)],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 270, 2.6), ("fly", 0.3, "milo", 700, 540, 2.4), GLOW(0.1, 9), SWING("w:lantern", 2), *FLUT(0.02, 10), GO("w:already,", "mt", -1195, 202, 2.0, what="somebody flutters in"), LOOK("w:already,", -10), FACE("w:visitor.", "wow")],
      words=[("w:Hazel", "HAZEL", .22, .46, .5, "pill"), ("w:visitor.", "A VISITOR!", .8, .27, .6, "sun")]),
    S("logglade", CH("logglade", stage=HL), "Hello, little visitor! Won't you sit down for a moment? I'd love to see your face.", who="hazel", beat="goal", tag="Hazel: I'd love to see your face",
      actors=HL, fx=[FACE(0.02, "happy"), HOP("w:Hello,"), LOOK("w:sit", 8), LOOK("w:love", -8), NOD("w:face.")],
      words=[("w:Hello,", "HELLO!", .74, .26, .7, "sun"), ("w:face.", "WHO ARE YOU?", .74, .42, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: too quick
    S("logglade", (1000, 680, 1580), "But the visitor doesn't sit. It whirls over the lantern, and under the lantern, and back to where it started.", beat="obstacle1", tag="it never sits down",
      cam2=(1010, 690, 1490), actors=HL, props=[LAN(), LOG(), MT(s=.7)],
      fx=[FACE(0.02, "wow"), *FLUT(0.02, 9), *ORBIT(0.02, 5, 1.7), GLOW(0.1, 7), SWING(0.5, 6), LOOK("w:whirls", -12), LOOK("w:under", 6), LOOK("w:back", -8)],
      words=[("w:over", "OVER!", .24, .32, .55, "sun"), ("w:under", "UNDER!", .24, .45, .5, "pill")]),
    S("logglade", (560, 790, 1000), "Hazel turns her head this way, and that way, and this way again, until she's as wobbly as a jelly.", beat="obstacle1", tag="Hazel gets wobbly",
      cam2=(560, 800, 900), actors=HL,
      fx=[FACE(0.02, "wow"), LOOK("w:this", -16), LOOK("w:that", 12), LOOK("w:this:2", -16), LOOK("w:until", 0), ("sway", "w:wobbly", "hazel", 5), FACE("w:wobbly", "sad")],
      words=[("w:this", "THIS WAY", .3, .26, .5, "pill"), ("w:that", "THAT WAY", .76, .26, .5, "pill"), ("w:wobbly", "WOBBLE!", .82, .42, .6, "sun")]),
    S("logglade", CH("logglade", stage=HL), "Oh my! Now the trees are going round as well.", who="hazel", beat="obstacle1", tag="Hazel: the trees are going round",
      actors=HL, fx=[FACE(0.02, "wow"), ("sway", 0.05, "hazel", 3), LOOK("w:trees", -8), LOOK("w:round", 8)],
      words=[("w:round", "SO DIZZY!", .74, .28, .6, "sun")]),
    S("logglade", WD, "So Milo flies up beside it, wing to wing, once round, and twice round.", beat="obstacle1", tag="Milo flies round with it",
      cam2=WD2, actors=[HZ(470), MI(600, 600)], props=[LAN(), LOG(), MT(s=.6)],
      fx=[FACE(0.02, "happy"), *FLUT(0.02, 7), *ORBIT(0.02, 4, 1.5), GLOW(0.1, 6), ("fly", 0.1, "milo", 640, 490, 1.0), ("fly", "w:wing:2", "milo", 1560, 480, 1.4), ("fly", "w:twice", "milo", 640, 500, 1.2), LOOK("w:once", -12)],
      words=[("w:once", "ONCE!", .18, .34, .5, "pill"), ("w:twice", "TWICE!", .18, .46, .5, "pill")]),
    S("logglade", (980, 560, 1240), "But all he sees is a soft, brown blur.", beat="obstacle1", tag="only a brown blur",       # render 1: one 8.8 s shot (pace check): now two cameras
      cam2=(990, 560, 1120), actors=[HZ(470), MI(640, 560)], hide=["hazel"], props=[LAN(), LOG(), MT(s=.6)],
      fx=[FACE(0.02, "wow", "milo"), *FLUT(0.02, 5), *ORBIT(0.02, 4, 1.1), GLOW(0.1, 4), ("sway", "w:soft,", "milo", 5), HOP("w:blur.", "milo")],
      words=[("w:blur.", "JUST A BLUR!", .8, .22, .55, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: it vanishes on the bark
    S("owlwood", (1000, 640, 1800), "Then, whoosh, away it goes, and down it comes on the big old tree. Quick, Hazel, it's sitting still at last!", trans="cut", beat="obstacle2", tag="it lands on the big old tree",
      cam2=(1040, 640, 1700), actors=[HZ(300), MI(330, 560)], props=[MR(), MT(740, 370, .6)],
      fx=[GONE("mr"), FACE(0.02, "happy"), *FLUT(0.02, 9), GO(0.05, "mt", 785, 190, 2.8, what="the visitor flies to the big old tree"), VIS("w:tree.", "mt", 0), VIS("w:tree.", "mr"), SCURRY("w:Quick,", 640, 3.0), ("fly", 0.4, "milo", 620, 540, 2.0), LOOK("w:sitting", -10)],
      words=[("w:whoosh,", "WHOOSH!", .5, .2, .6, "sun"), ("w:last!", "IT'S SITTING!", .52, .38, .5, "pill")]),
    S("owlwood", (1240, 700, 1400), "But when Hazel gets there, there's nobody on the tree. Only bark, brown and bumpy, all the way up.", beat="obstacle2", tag="nobody there: only bark",
      cam2=(1260, 690, 1300), actors=OW, hide=["milo"], props=[MR()],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 60, .9), LOOK("w:nobody", -14), FACE("w:nobody", "wow"), LOOK("w:bark,", 4), LOOK("w:up.", -20)],
      words=[("w:nobody", "NOBODY?", .3, .3, .65, "sun"), ("w:bark,", "ONLY BARK", .3, .46, .5, "pill")]),
    S("owlwood", CH("owlwood", stage=OW), "It landed right here, I saw it! How can somebody be gone, when they didn't even leave?", who="hazel", beat="obstacle2", tag="Hazel: gone, but they didn't leave",
      actors=OW, hide=["milo"], fx=[FACE(0.02, "wow"), LOOK(0.1, -10), NOD("w:saw"), LOOK("w:gone,", 10), FACE("w:leave?", "sad"), LOOK("w:leave?", -12)],
      words=[("w:here,", "RIGHT HERE!", .78, .3, .45, "pill")]),
    S("owlwood", (1500, 540, 760), "Wait. One little piece of bark has two feathery feelers. And now it's wiggling!", beat="obstacle2", tag="a piece of bark with feelers",
      cam2=(1510, 530, 620), actors=OW, hide=["hazel", "milo"], props=[MR()],
      fx=[("to", 0.3, "#{p}mr-in", {"x": 4, "duration": .12, "yoyo": True, "repeat": 5}, "a piece of bark moves"), ("to", "w:two", "#{p}mr-ant", {"opacity": 1, "duration": .5}, "two feelers lift up"),
          ("to", "w:wiggling!", "#{p}mr-in", {"rotation": 6, "svgOrigin": "0 0", "duration": .14, "yoyo": True, "repeat": 9}, "it wiggles")],
      words=[("w:two", "TWO FEELERS!", .17, .36, .42, "sun")]),
    S("owlwood", (1530, 560, 640), "Its wings are brown, with wavy lines, just like the tree. Sitting still, it looks like nothing but bark.", beat="fact", tag="fact: wings like bark",
      cam2=(1530, 570, 560), actors=OW, hide=["hazel", "milo"], props=[MR()],
      fx=[("to", 0.02, "#{p}mr-ant", {"opacity": 1, "duration": .02}, ""), ("to", "w:wings", "#{p}mr-ol", {"opacity": 1, "duration": .4}, "the wings light up at the edge"), ("to", "w:wavy", "#{p}mr-ol", {"opacity": .35, "duration": .3, "yoyo": True, "repeat": 3}, "the wavy lines"),
          ("to", "w:Sitting", "#{p}mr-ol,#{p}mr-ant", {"opacity": 0, "duration": .8}, "and it's bark again")],
      words=[("w:wavy", "WAVY LINES", .16, .34, .42, "pill"), ("w:nothing", "LIKE BARK!", .16, .47, .45, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: the lantern itself muddles it up
    S("logglade", WD, "Then up it flutters, straight back to the lantern. Round and round, over and over, as if it can't tell which way is up.", trans="cut", beat="obstacle3", tag="back to the lantern: round and round",
      cam2=WD2, actors=[HZ(120), MI(380, 540)], hide=["milo"], props=[LAN(), LOG(), MT(500, 420, .6)],
      fx=[FACE(0.02, "wow"), SCURRY(0.05, 350, 2.8), *FLUT(0.02, 10), GO(0.05, "mt", 385, 202, 1.7, what="back to the lantern"), *ORBIT(1.8, 5, 1.5), GLOW(0.1, 9), LOOK("w:Round", -10), FACE("w:can't", "sad")],
      words=[("w:back", "BACK AGAIN!", .24, .34, .5, "pill"), ("w:up.:2", "WHICH WAY IS UP?", .24, .46, .42, "sun")]),
    S("logglade", MC("logglade", 860, stage=LG), "I think I know why! Out here at night, the bright part is the sky. So a bright lantern looks like a bit of sky, and it muddles a little flier up.", beat="fact", tag="fact: the lantern looks like the sky",
      cam2=(MC("logglade", 860, stage=LG)[0], MC("logglade", 860, stage=LG)[1], 760), actors=LG, hide=["hazel"],
      fx=[FACE(0.02, "wow", "milo"), HOP("w:know", "milo"), ("fly", "w:bright", "milo", 760, 520, .8), ("flap", "w:sky.", "milo", 3), ("fly", "w:lantern", "milo", 800, 560, .8), HOP("w:muddles", "milo"), FACE("w:muddles", "sad", "milo")],
      words=[("w:sky.", "THE SKY IS BRIGHT", .8, .22, .4, "pill"), ("w:lantern", "LIKE THE SKY!", .22, .62, .45, "sun"), ("w:muddles", "ALL MUDDLED", .85, .7, .4, "pill")]),
    S("logglade", CH("logglade", stage=HL), "Oh! Then my lantern isn't helping you at all. I'll put it out, so you can find your way.", who="hazel", beat="obstacle3", tag="Hazel: I'll put it out",
      actors=HL, fx=[FACE(0.02, "wow"), LOOK("w:lantern", -8), FACE("w:helping", "sad"), NOD("w:out,"), FACE("w:find", "happy")],
      words=[("w:out,", "LIGHT OUT!", .74, .28, .6, "sun")]),
    S("logglade", WD, "Click! Out goes the light. The forest turns dark and quiet, and the visitor stops circling, and flies straight off into the night.", beat="obstacle3", tag="click: the light goes out",
      cam2=WD2, actors=[HZ(640), MI(700, 560)], hide=["milo"], props=[LAN(), LOG(), DIM(), MT(s=.6)],
      fx=[GONE("dm"), FACE(0.02, "happy"), LOOK(0.02, -12), *FLUT(0.02, 10), *ORBIT(0.02, 2, 1.5), ("to", "w:Click!", "#{p}la-on,#{p}la-glow", {"opacity": 0, "duration": .15}, "the light goes out"), VIS("w:Click!", "dm", 1, .5),
          GO("w:straight", "mt", 1300, -560, 2.4, "sine.in", "the visitor flies straight off"), LOOK("w:straight", -14), FACE("w:night.", "sad")],
      words=[("w:Click!", "CLICK!", .2, .32, .7, "sun"), ("w:quiet,", "SHHH...", .2, .46, .5, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo sits close)
    S("logglade", CH("logglade", 840, stage=HL), "It's gone. I never saw its face, and I don't even know its name.", who="hazel", beat="low", tag="Hazel: I never saw its face",
      actors=HL, props=[DIM()], fx=[FACE(0.02, "sad"), LOOK("w:never", 12), LOOK("w:name.", 16)],
      words=[("w:gone.", "GONE", .74, .28, .6, "pill")]),
    S("logglade", (400, 800, 1100), "But you helped it, Hazel, even though you wanted it to stay. That was a very kind thing to do.", beat="low", tag="Milo: that was kind",
      cam2=(400, 810, 1000), actors=SAT, props=[DIM()],
      fx=[FACE(0.02, "sad"), HOP("w:helped", "milo"), LOOK("w:stay.", 0), ("flap", "w:very", "milo", 3), FACE("w:kind", "happy"), HOP("w:do.", "milo")],
      words=[("w:kind", "SO KIND", .74, .28, .7, "sun")]),
    # ------------------------------------------------------------ SOLUTION: a sweet smell in the dark; Hazel's idea: sit among the flowers and let it come
    S("logglade", (560, 790, 1100), "They sit together in the dark. And then, very slowly, Hazel's nose begins to twitch. Sniff, sniff, sniff!", beat="solution", tag="Hazel's nose: sniff, sniff",
      cam2=(590, 800, 1020), actors=SAT, props=[DIM(), SNIFF(800, 905, .45)],
      fx=[FACE(0.02, "happy"), GONE("sn"), NOSE("w:nose", 3), VIS("w:Sniff,", "sn"), SNF("w:Sniff,", 3), NOSE("w:Sniff,", 6), HOP("w:sniff!", "milo")],
      words=[("w:nose", "TWITCH!", .76, .26, .5, "pill"), ("w:Sniff,", "SNIFF, SNIFF!", .76, .4, .5, "sun")]),
    S("logglade", CH("logglade", stage=HL), "Something smells sweet! I was so busy looking up at my lantern, I never noticed it before.", who="hazel", beat="solution", tag="Hazel: something smells sweet",
      actors=HL, props=[DIM()], fx=[FACE(0.02, "wow"), NOSE(0.1, 3), FACE("w:sweet!", "happy"), LOOK("w:lantern,", -12), HOP("w:before.")],
      words=[("w:sweet!", "SO SWEET!", .74, .28, .6, "sun")]),
    S("nightforest", WD, "So they follow Hazel's nose, past the pine trees and over the hill, and the sweet smell grows stronger with every step.", trans="iris", beat="solution", tag="following the sweet smell",
      cam2=WD2, actors=[HZ(180), MI(720, 540)], props=[SNIFF(1560, 800, .8)],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 760, 8.0), ("fly", 0.05, "milo", 960, 510, 3.4), ("fly", 4.0, "milo", 1240, 560, 3.6), SNF(0.4, 5), NOSE("w:sweet", 5)],
      words=[("w:nose,", "THIS WAY!", .17, .33, .5, "sun"), ("w:stronger", "STRONGER!", .17, .46, .45, "pill")]),
    S("moonglade", WD, "And there, under a big, round moon, tall white flowers are opening up. First one, and then another, and then another!", trans="iris", beat="solution", tag="the night flowers open",
      cam2=WD2, actors=[HZ(200), MI(420, 560)], props=FL(),
      fx=[SHUT("f1"), SHUT("f2"), SHUT("f3"), FACE(0.02, "wow"), SCURRY(0.05, 280, 2.4), ("fly", 0.05, "milo", 720, 500, 2.4), OPEN("w:First", "f1"), OPEN("w:another,", "f2"), OPEN("w:another!:2", "f3"), GLF("w:opening", 4), HOP("w:another!:2")],
      words=[("w:moon,", "A BIG MOON", .19, .33, .45, "pill"), ("w:opening", "THEY'RE OPENING!", .2, .46, .42, "sun")]),
    S("moonglade", (1290, 700, 1200), "Some flowers open at night. They're pale, so they show up in the moonlight, and they smell very, very sweet.", beat="fact", tag="fact: flowers that open at night",
      cam2=(1290, 705, 1080), actors=GL, hide=["hazel", "milo"], props=FL() + [SNIFF(1415, 660, .45)],
      fx=[GONE("sn"), SWAYF(0.02, 9), GLF("w:pale,", 4), VIS("w:smell", "sn"), SNF("w:smell", 3)],
      words=[("w:night.", "OPEN AT NIGHT", .34, .22, .5, "sun"), ("w:pale,", "PALE", .28, .36, .5, "pill")]),
    S("moonglade", CH("moonglade", stage=GL), "If I were flying about in the dark, I'd come straight here! Let's sit down by the flowers, and let our visitor find us.", who="hazel", beat="solution", tag="Hazel's idea: let it find us",
      actors=GL, hide=["milo"], fx=[FACE(0.02, "wow"), LOOK(0.1, -8), HOP("w:here!"), FACE("w:sit", "happy"), LOOK("w:sit", 8), NOD("w:us.")],
      words=[("w:here!", "RIGHT HERE!", .74, .26, .55, "sun"), ("w:sit", "SIT AND WAIT", .74, .42, .5, "pill")]),
    S("moonglade", WD, "So Hazel sits, as still as a stone. She doesn't chase, and she doesn't call. And out of the dark comes a soft little flutter.", beat="solution", tag="sitting still; a flutter in the dark",
      cam2=WD2, actors=GL, props=FL() + [MT(2050, 300, .6)],
      fx=[FACE(0.02, "happy"), SWAYF(0.02, 10), LOOK("w:chase,", 6), HOP("w:call.", "milo"), *FLUT(0.02, 12), GO("w:dark", "mt", -700, 160, 2.2, "sine.out", "out of the dark it comes"), FACE("w:flutter.", "wow"), LOOK("w:flutter.", -12)],
      words=[("w:still", "SO STILL...", .36, .28, .55, "pill"), ("w:flutter.", "FLUTTER!", .4, .42, .6, "sun")]),
    S("moonglade", (1180, 660, 1200), "Down it floats, lighter than a leaf, and settles on the very biggest flower. And at last, there's its little face!", beat="solution", tag="it lands: its face at last",
      cam2=(1160, 650, 1020), actors=GL, hide=["hazel", "milo"], props=FL() + [MD(MOUTH[0] - 40, MOUTH[1] - 400)],
      fx=[WING(0.02, 3.0), GO(0.02, "ms", 40, 400, 2.8, "sine.out", "down it floats onto the flower"), WING("w:flower.", 5, -10, .5, what="its wings open and close"), BLINK("w:face!"), FEEL("w:last,", 3), SBOB("w:settles", 2)],
      words=[("w:leaf,", "DOWN, DOWN...", .82, .24, .42, "pill"), ("w:face!", "HELLO!", .82, .38, .6, "sun")]),
    S("moonglade", (1190, 610, 800), "Out rolls a long, thin tongue! It was curled up small, and now it reaches deep into the flower, to sip the sweet nectar.", beat="fact", tag="fact: a long tongue that uncurls",
      cam2=(1180, 610, 700), actors=GL, hide=["hazel", "milo"], props=FL() + [MD()],
      fx=[*TONGUE("w:rolls", d=1.6), BLINK("w:curled"), WING(0.02, 9, -10, .5, what=""), SIP("w:sip", 4), ("to", "w:nectar.", "#{p}f1-gl", {"opacity": .3, "duration": .3, "yoyo": True, "repeat": 3}, "sweet nectar")],
      words=[("w:tongue!", "A LONG TONGUE!", .78, .24, .45, "sun"), ("w:nectar.", "NECTAR", .78, .38, .5, "pill")]),
    S("moonglade", CH("moonglade", stage=GL), "Now I can see you! You've got a soft, furry coat, and feelers like two little feathers!", who="hazel", beat="solution", tag="Hazel: now I can see you",
      actors=GL, hide=["milo"], fx=[FACE(0.02, "wow"), LOOK(0.1, -6), HOP("w:Now"), FACE("w:soft,", "happy"), NOD("w:feathers!")],
      words=[("w:furry", "FURRY!", .74, .26, .6, "pill"), ("w:feathers!", "FEATHERS!", .74, .42, .55, "sun")]),
    S("moonglade", (930, 700, 1760), "It's a moth! Butterflies like the daytime, but most moths fly at night. And this one was looking for its supper.", beat="fact", tag="fact: a moth: most moths fly at night",
      cam2=(920, 705, 1640), actors=GL, props=FL() + [MD()],
      fx=[*DRANK(), FACE(0.02, "happy"), FACE(0.02, "wow", "milo"), HOP("w:moth!", "milo"), SIP(0.5, 4), WING(0.02, 9, -10, .5, what=""), HOP("w:night.", "milo"), LOOK("w:supper.", -6), BLINK("w:supper.")],
      words=[("w:moth!", "A MOTH!", .34, .27, .7, "sun"), ("w:night.", "OUT AT NIGHT", .32, .43, .45, "pill")]),
    S("paper_blue", (960, 540, 1700), "Come very close. A moth's wings are covered in tiny scales, row after row after row, like the tiles on a roof.", trans="iris", beat="fact", tag="fact: tiny scales",
      cam2=(975, 540, 1620), props=[prop("sb", A.scaleboard, 960, 540, 1.0)],
      fx=[("to", 0.05, "#{p}sbm-wl,#{p}sbm-wr", {"scaleX": .86, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "the wings open and close")] +
         [("fromto", "w:covered", "#{p}sb-r%d" % k, {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "duration": .35, "delay": .42 * k, "ease": "power2.out"}, "a row of scales" if k == 0 else "") for k in range(7)] +
         [("to", "w:tiles", "#{p}sb-r1,#{p}sb-r3,#{p}sb-r5", {"x": 10, "duration": .2, "yoyo": True, "repeat": 3}, "row after row")],
      words=[("w:scales,", "TINY SCALES!", .3, .2, .45, "sun"), ("w:roof.", "LIKE A ROOF", .28, .78, .42, "pill")]),
    S("moonglade", (1130, 600, 820), "Lots of moths have feelers like feathers. And when supper is done, the long tongue rolls up again, into one neat little curl.", trans="iris", beat="fact", tag="fact: feathery feelers; the tongue rolls up",
      cam2=(1130, 600, 720), actors=GL, hide=["hazel", "milo"], props=FL() + [MD()],
      fx=[*DRANK(), FEEL("w:feelers", 5), WING(0.02, 9, -10, .5, what=""), BLINK("w:supper"), *CURL("w:rolls", d=1.2), SBOB("w:neat", 2)],
      words=[("w:feathers.", "LIKE FEATHERS", .83, .22, .4, "sun"), ("w:curl.", "ALL CURLED UP!", .82, .37, .4, "pill")]),
    S("moonglade", (1400, 660, 1200), "Off it goes, to the next flower, and a little yellow pollen goes along on its fur. That's a big help to the flowers.", beat="fact", tag="fact: pollen goes along",
      cam2=(1400, 665, 1100), actors=GL, hide=["hazel", "milo"], props=FL() + [MD()],
      fx=[("to", 0.1, "#{p}ms-pol", {"opacity": 1, "duration": .4}, "yellow pollen on its fur"), WING(0.3, 3.4), GO(0.4, "ms", 320, -10, 3.0, what="off to the next flower"), ("to", "w:pollen", "#{p}ms-pol", {"scale": 1.4, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 5}, "pollen"),
          *TONGUE("w:help", d=1.0), WING("w:fur.", 4, -10, .5, what=""), BLINK("w:big"), GLF("w:help", 2)],
      words=[("w:pollen", "POLLEN!", .3, .26, .6, "sun"), ("w:help", "THANK YOU!", .18, .4, .45, "pill")]),
    # ------------------------------------------------------------ the song moment: Hazel SAYS the rhyme, then the tune on instruments
    S("moonglade", (930, 700, 1760), RHYME, who="hazel", beat="solution", tag="the moth rhyme",
      cam2=(920, 705, 1640), actors=GL, props=FL() + [MD()],
      fx=[*DRANK(), FACE(0.02, "happy"), NOD("w:Flutter"), WING(0.02, 10, -14, .4), HOP("w:sky!", "milo"), SIP("w:Sip", 4), NOD("w:slow,"), *CURL("w:curl"), HOP("w:go!"), HOP("w:go!", "milo")],
      words=[("w:Flutter", "FLUTTER BY!", .42, .26, .55, "sun"), ("w:Sip", "SIP, SIP!", .42, .42, .5, "pill")]),
    S("moonglade", WD, who="", sing=SING_PLAY, beat="song", tag="song: the moth tune", cam2=WD2,
      actors=GL, props=FL() + [MD(760, 420, .55), MT(1500, 420, .45, "m2")],
      fx=[WING(TB(0), 9.6, -20, .15625), GO(TB(0), "ms", 420, 60, 2.5), GO(TB(4), "ms", -300, -40, 2.5), GO(TB(8), "ms", 380, 40, 2.5), GO(TB(12), "ms", -200, -30, 2.4),
          *FLUT(TB(0), 9.6, "m2", .15625), GO(TB(0), "m2", 200, 60, 2.5, what="another moth joins in"), GO(TB(4), "m2", -160, 60, 2.5), GO(TB(8), "m2", 220, -80, 2.5), GO(TB(12), "m2", -120, 40, 2.4),
          HOP(TB(2)), HOP(TB(6), "milo"), HOP(TB(10)), HOP(TB(14), "milo"), SWAYF(TB(0), 9.6), GLF(TB(0), 8),
          ("word", TB(0), "FLUTTER BY!", {"x": 370, "y": 490, "size": 70, "cls": "sun", "hold": 4.6})],
      words=[(TB(8), "OFF YOU GO!", .19, .33, .55, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the lantern stays dark; the moth sits on its handle (the callback)
    S("logglade", WD, "Back at the log, Hazel's lantern is still hanging there. But tonight, she leaves it dark, and lets the moon do the shining.", trans="iris", beat="ending", tag="home: the lantern stays dark",
      cam2=WD2, actors=[HZ(140), MI(380, 540)], props=[LAN(False), LOG()],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 330, 3.0), ("fly", 0.05, "milo", 720, 540, 3.0), SWING("w:lantern", 3), LOOK("w:dark,", -6), LOOK("w:moon", -14), HOP("w:shining.", "milo")],
      words=[("w:dark,", "NICE AND DARK", .8, .27, .45, "pill"), ("w:moon", "THANK YOU, MOON!", .83, .4, .4, "sun")]),
    S("logglade", (1020, 640, 1200), "And look who's here. Somebody soft comes fluttering by, and this time, it sits right down on top.", beat="ending", tag="the moth sits on the lantern",
      cam2=(1040, 620, 1060), actors=LG, hide=["hazel", "milo"], props=[LAN(False), LOG(), MD(LX + 480, 90, .5)],
      fx=[WING(0.02, 5.0), ("to", 0.02, "#{p}ms-in", {"rotation": 0, "duration": .02}, ""), GO("w:Somebody", "ms", -290, 420, 3.0, "sine.inOut", "the moth comes back"), WING("w:sits", 3, -10, .5, what=""), SWING("w:sits", 2), FEEL("w:top.", 2), BLINK("w:right")],
      words=[("w:here.", "LOOK WHO'S HERE!", .2, .36, .42, "sun")]),
    S("logglade", CH("logglade", stage=HL), "So it was you, whirling round my lantern! Goodnight, little moth. Come and sit with me any time.", who="hazel", beat="ending", tag="Hazel: goodnight, little moth",
      actors=HL, fx=[FACE(0.02, "happy"), HOP("w:you,"), LOOK("w:lantern!", -8), LOOK("w:Goodnight,", 6), NOD("w:time.")],
      words=[("w:you,", "IT WAS YOU!", .74, .26, .55, "sun"), ("w:Goodnight,", "GOODNIGHT!", .74, .42, .5, "pill")]),
    S("logglade", (400, 800, 1100), "I think I'll sit down, too. I flew round that lantern twice, and my tail is still going in circles!", beat="ending", tag="Milo: still going in circles",
      cam2=(380, 800, 940), actors=SAT, fx=[FACE(0.02, "happy"), HOP("w:sit", "milo"), ("sway", "w:tail", "milo", 7), LOOK("w:circles!", 0), HOP("w:circles!")],
      words=[("w:circles!", "ROUND AND ROUND!", .7, .26, .45, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our fluttery friend?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .25, 1.0, "sun")], fx=[HOP("w:Quiz", "milo"), HOP("w:remember", "milo"), HOP("w:friend?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("moonglade", (1130, 525, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=GL, hide=["hazel", "milo"],
                  props=FL() + [MD()], fx=[*TONGUE(0.3, d=1.0), WING(0.02, 11, -12, .5), BLINK(1.6), SIP(2.2, 3), FEEL(3.8, 2), BLINK(5.0), SIP(5.8, 3), FEEL(7.4, 2), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"
    if options[correct] == "BARK":            # the reveal shows the example itself: the moth on the bark, its edge lit up
        QUIZ.append(S("owlwood", (1530, 560, 760), line, beat="quiz", part=0, tag=tag, actors=OW, hide=["hazel", "milo"], cam2=(1530, 560, 660), props=[MR()],
                      fx=[("to", 0.02, "#{p}mr-ant", {"opacity": 1, "duration": .4}, "the feelers lift up"), ("to", 0.4, "#{p}mr-ol", {"opacity": 1, "duration": .4, "yoyo": True, "repeat": 6}, "the wings light up at the edge"),
                          ("to", 2.0, "#{p}mr-in", {"rotation": 5, "svgOrigin": "0 0", "duration": .14, "yoyo": True, "repeat": 7}, "it wiggles")], words=[(w0, word, .16, .36, .5, "sun")]))
    elif options[correct] == "SCALES":        # the scales board again
        QUIZ.append(S("paper_blue", (1290, 560, 860), line, beat="quiz", part=0, tag=tag, cam2=(1290, 560, 800), props=[prop("sb", A.scaleboard, 960, 540, 1.0)],
                      fx=[("to", 0.2, "#{p}sb-r1,#{p}sb-r3,#{p}sb-r5", {"x": 12, "duration": .3, "yoyo": True, "repeat": 7}, "row after row of scales")], words=[(w0, word, .5, .22, .6, "sun")]))
    else:
        QUIZ.append(S("moonglade", (1130, 600, 860), line, beat="quiz", part=0, tag=tag, actors=GL, hide=["hazel", "milo"], cam2=(1130, 600, 760), props=FL() + [MD()],
                      fx=[*DRANK(), FEEL(0.2, 3), WING(0.02, 5, -12, .5), BLINK(1.0), SIP(1.6, 3)], words=[(w0, word, .8, .24, .5, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("moonglade", WD, "What a soft and sweet-smelling night! Thank you, Hazel, for being so gentle.", beat="ending", tag="goodbye friends",
      cam2=WD2, actors=GL, props=FL() + [MD()],
      fx=[*DRANK(), FACE(0.02, "happy"), WING(0.02, 7, -12, .5), SWAYF(0.02, 7), HOP("w:Thank", "milo"), HOP("w:Hazel,"), FEEL("w:gentle.", 2)],
      words=[("w:Thank", "THANK YOU, HAZEL!", .34, .26, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[FACE(0.02, "happy", "milo"), HOP("w:Thank", "milo"), ("flap", "w:like", "milo", 4), HOP("w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the furry moth with feathery feelers, big, beside the glowing lantern; 2 words, none of the title's words
THUMBS = {
    "za_ep69": {"place": "logglade", "cam": (1000, 560, 1300), "actors": [],
                "props": [(A.lantern, 1240, 1010, 1.35), (A.thumb_moth, 1085, 650, 1.45)],
                "words": [("SO SOFT!", 500, 950, 190, "sun", -4)]},
}
