"""za_ep54 - Milo's Zoo Adventures: "Who Is Carrying Leaves Through the Jungle?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey meets the leafcutter ants (no voice: they march, bob their leaf pieces and carry them home), Milo.
A line of little green leaves is walking along the low branch by Mango's tree. Leaves have no feet: how do they do it? Mango wants to find out.
Guess 1: the wind? The big leaves on the trees hang very still: no wind. Guess 2: a long green caterpillar? Mango counts: lots of little
leaves with spaces in between, not one long caterpillar. Guess 3 (Milo's): the rain? Mango holds out her hand: no drops, the branch is dry.
Low moment: they have looked and guessed from far away and the leaves just keep marching on; Mango sits under her tree, a little sad
("maybe we will never know"; never crying; Milo stays). Then Mango's OWN idea: they looked from far away; she climbs onto the branch, keeps
very still and looks very, very closely. Under every leaf there are tiny legs: leafcutter ants. An ant holds a big piece of leaf on top of
its head; it cut the piece with its jaws; the ants carry the pieces down the tree into their nest in the ground. Three fact boards with
questions, Mango SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped; nobody touches or picks up the
ants; the copy-me moves are on the spot (march, wave your arms, wiggle, sit still).
Changed from the premise: "raindrops" is Milo's guess; Mango sits on the branch (the rig does not lie down); the build plan's second fact
("can carry a leaf piece bigger than itself") is NOT said: no page read today says it of one ant in those words (see NOT said).

FACTS, read at the source on Dec 13 2026, about 3:45-4:00 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [WE]   San Diego Zoo Wildlife Explorers, Leafcutter Ants (sdzwildlifeexplorers.org/animals/leafcutter-ants, read as node/437; loaded live, fully):
   "Then media worker ants use their powerful mandibles to cut pieces off the leaf and drop them to the ground."
   "More media ants pick up the pieces and carry them to the nest."   "Leafcutter ants use bits of leaves to grow the fungus they eat."
   "They grow the fungus in special sections of their underground nests."
   "Media ants have a groove on top of their head to help hold the leaf pieces they carry to the colony."   habitat: "rainforest"
 [SDZ]  San Diego Zoo Wildlife Alliance, Ant (animals.sandiegozoo.org/animals/ant; loaded live, fully):
   "leafcutter ants bring leaves into the nest"   "leaves are then used to grow a fungus that the ants eat."   "An ant's six legs are attached to its thorax."
 [STRI] Smithsonian Tropical Research Institute, How animals adapt (striresearch.si.edu/rainforest/how_animals_adapt/; loaded live, fully):
   "You can see ants carrying pieces of leaf down a tree in the rainforest."
   "Many carry pieces so large that it would be as if you were carrying a dinning room table down a tree."
   "The ants grow the fungus, feeding it pieces of leaves and flowers that they bring back"
 [LIB]  San Diego Zoo Wildlife Alliance Library, Leafcutter Ant Fact Sheet: Behavior and Ecology (ielc.libguides.com/sdzg/factsheets/leafcutter-ant/behavior; loaded live, fully):
   "Typically, an ant that cuts a leaf carries its fragment to the nest"   "Travel along well-maintained foraging trails"
   "Below ground, intricate network of tunnels and hundreds of fungal chambers"
 [PBS]  PBS, Deep Look: Where Are the Ants Carrying All Those Leaves? (pbs.org/video/deep-look-ants; the page's text, loaded live):
   "Ants don't eat leaves, they use them to grow white tufts of nutritious fungus to feed their offspring."
 [MCG]  McGill Office for Science and Society, Leafcutter Ants are Farmers Who Grow Fungi (loaded live): "a leafcutter ant highway, full of millions
        of bugs carrying cut sections of leaves"   (also: "Adult ants don't feed on the fungus, but rather get their nutrients from leaf sap.")
 [ZN]   San Diego Zoo, Zoonooz "Friends of the Forest" (the reader's STORED copy, date unknown; not named in the description):
   "they cut pieces out of leaves from living plants."   "Leafcutter ants don't eat leaves"   "back to the group's underground nest"
 [DW]   Discover Wildlife, leafcutter ant facts (STORED copy of Dec 13 2026; not named in the description): "these ants don't eat the leaves they harvest."
 Said as facts in the film (three fact boards, questions, recap): leafcutter ants cut pieces of leaves and carry them to their nest [WE, LIB, SDZ;
 ZN stored]; the ants walk along a trail to their nest under the ground [LIB trails and "Below ground", WE "underground nests"; ZN stored]; the
 ants do not eat the leaves, they use the leaves to grow their food in the nest [PBS "Ants don't eat leaves", WE, SDZ, STRI; ZN, DW stored].
 Story moments that show them: the ant holds a big piece of leaf on top of its head [WE groove on top of the head; STRI big pieces]; it cut the
 piece with its strong jaws [WE "powerful mandibles"]; the ants carry the pieces down the tree [STRI] into a hole in the ground, their nest [WE, LIB].
 Drawn from the sources: six legs [SDZ], antennae [SDZ], jaws [WE], the leaf piece held on the head [WE], pale tufts of food in the nest [PBS
 "white tufts"]. Cartoon choices, not read: the reddish-brown colour, the size (far bigger than life), the mound of earth round the nest hole.
 NOT said as facts: that one ant can carry a piece bigger than itself or a number of times its weight (only a stored copy gives a figure: DW
 "as much as eight times their body weight"; STRI's live page compares the load to a table, not to the ant), the word "fungus" (the film says
 "their food"; MCG says the adults themselves feed on leaf sap, so the film does not say who eats it), how many ants live in a nest, where in
 the world they live, anything about wind, caterpillars or rain (the story's guesses only), that the ants are friendly or know Mango.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep07               # jungle_path
import art_za_ep26 as A26         # jungle_picnic
import art_za_ep32 as A32         # mangotree
import art_za_ep13 as A13         # think_bulb
import art_za_ep46 as A46         # twind (the wind thought cloud)
import art_za_ep54 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-za_ep45."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    lo = min([w[3] for w in ws if not str(w[0]).startswith("~")] or [1]); up = max(0, .2 - lo)
    for w in ws:
        w = list(w); fx, fy = w[2], w[3] + up
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9: a two-line caption never sits on legs or feet): on the jungle places, wherever Mango's feet
    would be inside the frame but under 78% of its height, the camera's middle moves down until they end at 78%. Done BEFORE the words are
    placed (za_ep46 stills r1: moving the cameras afterwards pushed the words to the frame top)."""
    if place not in JUNGLE or "mango" in kw.get("hide", ()): return cam, kw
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



JUNGLE = {"leafbranch", "jungle_path", "jungle", "mangotree", "jungle_picnic"}

EP = {"id": "za_ep54", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Is Carrying Leaves Through the Jungle?", "thumb_text": "SO STRONG!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is carrying leaves through the jungle? A line of little green leaves is walking along a branch by Mango's tree, and "
                      "leaves have no feet! Mango the spider monkey wants to find out how they do it. Is it the wind? A caterpillar? The rain? "
                      "Then Mango has her very own idea. A gentle jungle adventure for ages 2-6 about looking closely, with questions to "
                      "answer, moves to copy and a little tune.\n"
                      "Kids see that leafcutter ants cut pieces of leaves and carry them to their nest, that the ants walk along a trail to "
                      "their nest under the ground, and that the ants do not eat the leaves: they use them to grow their food.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Explorers (Leafcutter Ants); San Diego Zoo Wildlife Alliance (Ant; "
                      "Leafcutter Ant Fact Sheet); Smithsonian Tropical Research Institute (How animals adapt); PBS Deep Look (Where Are the "
                      "Ants Carrying All Those Leaves?)."),
      "tags": ["leafcutter ants for kids", "leafcutter ants", "ants for kids", "ant cartoon", "why do ants carry leaves", "insects for kids",
               "rainforest animals for kids", "jungle animals for kids", "spider monkey", "monkey cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930                                                     # where feet stand on every jungle place here
BR = A.BR                                                   # the top of the low branch in "leafbranch"
MA = lambda x, y=G, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "leafbranch": [MA(470), MI(1100, 330)],
    "jungle_path": [MA(760), MI(1100, 520)],
    "jungle": [MA(760), MI(1100, 520)],
    "mangotree": [MA(1000), MI(760, 560)],
    "jungle_picnic": [MA(760), MI(1180, 520)],
    "zoo_eve": [MA(760, 940), MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920)
MC = lambda place="leafbranch", w=780, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)      # Mango's face
MB = lambda place="leafbranch", w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)      # Milo

# the line of leaves on the branch: six pieces, 112 apart (line scale .75), the first at x 920; from far away the ants are not drawn
LS, LX = .75, 920
LN = lambda x=LX, hidden=False: prop("ln", A.line6, x, BR, LS, hidden)            # leaves only (the ants are there, too small to see)
LNA = lambda x=LX, hidden=False: prop("ln", A.line6a, x, BR, LS, hidden)          # with the ants, after Mango has looked closely
L3 = lambda x, y=BR, s=1.0, ants=True, pid="l3": prop(pid, A.line3a if ants else A.line3, x, y, s)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .5, True)
IDS = lambda pid, n, part="i": ",".join("#{p}%s-%s%d" % (pid, part, k) for k in range(n))


def MARCH(at, pid="ln", dx=70, d=6.0): return [("to", at, "#{p}%s-march" % pid, {"x": dx, "duration": d, "ease": "none"}, "the leaves march along")]
def BOB(at, pid="ln", n=6, rep=15):
    ev = ",".join("#{p}%s-i%d" % (pid, k) for k in range(0, n, 2)); od = ",".join("#{p}%s-i%d" % (pid, k) for k in range(1, n, 2))
    return [("to", at, ev, {"y": -9, "duration": .3, "yoyo": True, "repeat": rep, "ease": "sine.inOut"}, "the leaves bob"),
            ("to", at, od, {"y": -9, "duration": .3, "delay": .3, "yoyo": True, "repeat": rep, "ease": "sine.inOut"}, "the leaves bob")]
def ANTS_IN(at, pid="l3", n=3):      # the pieces lift off the branch and the ants under them show
    return [("to", at, ",".join("#{p}%s-u%d" % (pid, k) for k in range(n)), {"y": 0, "duration": .8, "ease": "sine.inOut"}, "the leaf pieces lift a little"),
            ("to", at, ",".join("#{p}%s-n%d-ant" % (pid, k) for k in range(n)), {"opacity": 1, "duration": .8}, "the tiny ants show under the leaves")]
def WIG(at, pid="ln", n=6): return [("to", at, ",".join("#{p}%s-u%d" % (pid, k) for k in range(n)), {"rotation": 10, "svgOrigin": "30 -6", "duration": .2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the leaves wiggle")]
def WAG(at, pid, n=7): return [("to", at, "#{p}%s-leaf" % pid, {"rotation": 7, "svgOrigin": "30 -52", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the leaf piece sways")]
def TAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def MFLAP(at, n=5): return [("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-53; score_za_ep54 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # march, march, march, in a long, long line, little ants with leaves so fine (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # snip a leaf, and off they go, marching home, all in a row (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "March, march, march, in a long, long line, little ants with leaves so fine! Snip a leaf, and off they go, marching home, all in a row!"

GROUND = [MA(470)]                            # Mango on the ground by the branch's end
ONBR = [MA(540, BR), MI(300, BR)]             # on the branch, looking closely
M1 = (1000, 600, 1500)                        # Mango on the ground and the whole line on the branch
B1 = (860, 520, 1500)                         # Mango on the branch and the whole line
CLX = 1100                                    # the middle of the close view of the branch (three leaves at scale 1: 150 apart)
picnic_ants = lambda: L3(1200, 905, .7, pid="pa")

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: little green leaves walk along the branch
    S("leafbranch", (1220, 560, 1000), "Who is carrying leaves through the jungle? Look! Little green leaves are walking, along the branch! March, march, march!", beat="hook", tag="hook: the walking leaves",
      cam2=(1200, 590, 1300), actors=[], props=[LN()],      # the leaves alone: Mango comes with the question (a pull-out that reached her showed half of her at the frame edge on the way)
      fx=MARCH(0.05, d=9.0, dx=80) + BOB(0.05, rep=29) + WIG("w:Look!") + WIG("w:walking,") + WIG("w:March,:1"),
      words=[("w:carrying", "WHO?", .36, .2, .8, "sun"), ("w:March,:1", "MARCH, MARCH!", .66, .2, .56, "pill")]),
    S("leafbranch", (960, 620, 1400), "Are the little leaves moving? Yes, or no?", q=True, beat="hook", tag="question: are the leaves moving", pause=3.2,
      cam2=(960, 620, 1720), actors=GROUND, hide=["milo"], props=[LN(LX + 60)],
      fx=[("face", 0.02, "mango", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + MARCH(0.05, d=7.0, dx=60) + BOB(0.05, rep=23)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Mango wants to find out how leaves can walk
    S("jungle_path", WIDE, "Hello, I'm Milo! This is Mango, the spider monkey. Today, Mango saw something funny, by her tree. Little leaves, walking in a line!", trans="cut", beat="goal", tag="Milo and Mango in the jungle",
      cam2=(960, 600, 1700), actors=[MA(380), MI(200, 540)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "mango", "happy"), ("walk", "w:Mango,", "mango", 380, 2.6), ("fly", "w:spider", "milo", 1580, 680, 2.0), TAIL("w:funny,", 5),
          ("face", "w:Little", "mango", "wow"), ("hop", "w:line!", "mango")],
      words=[("w:Mango,", "MANGO", .56, .3, .6, "pill"), ("w:Little", "WALKING LEAVES?", .56, .44, .5, "sun")]),
    S("leafbranch", MC(), "Leaves can't walk! They have no feet! How do they do it? I want to find out!", who="mango", beat="goal", tag="Mango: I want to find out",
      actors=GROUND, hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:Leaves", "mango", 10), ("face", "w:want", "mango", "happy"), ("arm", "w:find", "mango", "r", -110), ("hop", "w:out!", "mango")],
      words=[("w:feet!", "NO FEET!", .8, .46, .62, "pill"), ("w:How", "HOW?", .8, .62, .9, "sun")]),
    S("jungle_path", (900, 660, 1300), "Can you march, like the little leaves? March, march, march!", q=True, beat="goal", tag="copy me: march", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(760), MI(1180, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:March,:1", "mango"), ("hop", "w:march,:2", "mango"), ("hop", "w:march!", "mango"), ("fly", "wait:0.4", "milo", 1240, 820, 1.2),
          ("hop", "wait:0.8", "mango"), ("hop", "wait:1.6", "mango"), ("hop", "wait:2.3", "milo")],
      words=[("w:March,:1", "MARCH!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    S("leafbranch", (960, 620, 1400), "What is walking along the branch? Leaves, or fruit?", q=True, beat="goal", tag="question: leaves or fruit", pause=3.2,
      cam2=(960, 620, 1720), actors=GROUND, hide=["milo"], props=[LN(LX + 20)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Leaves,", ["LEAVES", "FRUIT"], 0, "wait:1.8"), ("lookat", "w:Leaves,", "mango", 12)] + MARCH(0.05, d=7.5, dx=70) + BOB(0.05, rep=25)),
    # ------------------------------------------------------------ OBSTACLE 1: the wind? The big leaves hang very still
    S("leafbranch", MC(), "Is it the wind? Maybe the wind is blowing the leaves along!", who="mango", beat="obstacle1", tag="Mango: is it the wind",
      actors=GROUND, hide=["milo"], props=[prop("tw", A46.twind, 720, 700, .5, True)],
      fx=[("face", 0.02, "mango", "happy"), ("show", "w:wind?", "tw"), TAIL("w:Maybe", 5), ("nod", "w:along!", "mango")],
      words=[("w:wind?", "THE WIND?", .8, .7, .56, "pill")]),
    S("jungle", (960, 300, 1300), "But the big leaves on the trees hang very, very still. There is no wind at all!", trans="cut", beat="obstacle1", tag="still leaves, no wind",
      cam2=(960, 320, 1150), actors=[],
      fx=[],
      words=[("w:still.", "VERY STILL", .5, .4, .62, "sun"), ("w:wind", "NO WIND!", .5, .54, .62, "pill")]),
    S("jungle", (900, 660, 1300), "Can you wave your arms, like leaves in the wind? Swish, swish, swish!", q=True, beat="obstacle1", tag="copy me: wave your arms", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(700), MI(1160, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:wave", "mango", "l", 105), ("arm", "w:wave", "mango", "r", -105), ("arm", "w:Swish,:1", "mango", "l", 60), ("arm", "w:swish,:2", "mango", "l", 105),
          ("arm", "w:swish!", "mango", "r", -60), ("fly", "wait:0.4", "milo", 1220, 820, 1.2), ("arm", "wait:0.8", "mango", "r", -105), ("arm", "wait:1.5", "mango", "l", 60), ("arm", "wait:2.2", "mango", "l", 105)],
      words=[("w:Swish,:1", "SWISH!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    S("leafbranch", (960, 620, 1400), "Is the wind blowing the little leaves? Yes, or no?", q=True, beat="obstacle1", tag="question: is it the wind", pause=3.2,
      cam2=(960, 620, 1720), actors=GROUND, hide=["milo"], props=[LN()],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), TAIL("wait:0.6", 5)] + MARCH(0.05, d=8.0, dx=70) + BOB(0.05, rep=25)),
    # ------------------------------------------------------------ OBSTACLE 2: a caterpillar? Lots of little leaves with spaces in between
    S("leafbranch", MC(), "Is it a caterpillar? A long, green caterpillar, creeping along?", who="mango", beat="obstacle2", tag="Mango: is it a caterpillar",
      actors=GROUND, hide=["milo"], props=[prop("tc", A.tcat, 720, 700, .5, True)],
      fx=[("face", 0.02, "mango", "happy"), ("show", "w:caterpillar?", "tc"), TAIL("w:long,", 5), ("nod", "w:along?", "mango")],
      words=[("w:caterpillar?", "A CATERPILLAR?", .8, .7, .46, "pill")]),
    S("leafbranch", (1200, 470, 1000), "Mango counts. One leaf, two leaves, three leaves, four! Lots of little leaves, with spaces in between. Not one long caterpillar!", beat="obstacle2", tag="Mango counts the leaves",
      cam2=(1200, 470, 1100), actors=[], props=[LN()],
      fx=BOB(0.05, rep=39),
      words=[("w:One", "1", .25, .5, .8, "sun"), ("w:two", "2", .3625, .5, .8, "sun"), ("w:three", "3", .475, .5, .8, "sun"), ("w:four!", "4", .5875, .5, .8, "sun"),
             ("w:Lots", "LOTS OF LEAVES!", .45, .3, .5, "pill")]),
    S("jungle_path", (900, 660, 1300), "Can you wiggle, like a caterpillar? Wiggle, wiggle, wiggle!", q=True, beat="obstacle2", tag="copy me: wiggle", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(760), MI(1180, 860)],
      fx=[("face", 0.02, "mango", "happy"), TAIL("w:wiggle,:1", 13), ("hop", "w:Wiggle,", "mango"), ("hop", "w:wiggle!", "mango"), ("fly", "wait:0.4", "milo", 1240, 820, 1.2), ("hop", "wait:1.2", "mango"), ("hop", "wait:2.0", "milo")],
      words=[("w:Wiggle,", "WIGGLE!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    S("leafbranch", (960, 620, 1400), "Is it one long caterpillar, or lots of little leaves?", q=True, beat="obstacle2", tag="question: one or lots", pause=3.2,
      cam2=(960, 620, 1720), actors=GROUND, hide=["milo"], props=[LN(LX + 40)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:one", ["ONE", "LOTS"], 1, "wait:1.8"), ("lookat", "wait:0.6", "mango", 12)] + MARCH(0.05, d=8.0, dx=70) + BOB(0.05, rep=25)),
    # ------------------------------------------------------------ OBSTACLE 3: the rain? No drops: the branch is dry
    S("jungle_path", MB("jungle_path", 820, stage=[MI(1100, 520)]), "Maybe it is the rain! Maybe raindrops are washing the leaves along!", beat="obstacle3", tag="Milo: maybe the rain",
      actors=[MI(1100, 520)], hide=["mango"], props=[prop("tr", A.train, 1340, 380, .5, True)],
      fx=[("face", 0.02, "milo", "wow"), ("show", "w:rain!", "tr"), ("hop", "w:raindrops", "milo"), ("face", "w:along!", "milo", "happy")] + MFLAP("w:along!", 3),
      words=[("w:rain!", "THE RAIN?", .2, .66, .5, "pill")]),
    S("leafbranch", M1, "Mango holds out her hand. No drops! The sun is shining, and the branch is dry. And the leaves keep marching on!", beat="obstacle3", tag="no rain: the branch is dry",
      cam2=(990, 600, 1420), actors=GROUND, hide=["milo"], props=[LN()],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:holds", "mango", "r", -100), ("lookat", "w:holds", "mango", -12), ("face", "w:No", "mango", "wow"), ("arm", "w:branch", "mango", "r", 0),
          ("lookat", "w:leaves", "mango", 12)] + MARCH(0.05, d=9.0, dx=80) + BOB(0.05, rep=29),
      words=[("w:No", "NO DROPS!", .56, .58, .6, "pill"), ("w:dry.", "DRY!", .56, .71, .8, "sun")]),
    S("jungle_path", (920, 640, 1400), "Is it raining in the jungle today? Yes, or no?", q=True, beat="obstacle3", tag="question: is it raining", pause=3.2,
      cam2=(920, 640, 1720), actors=[MA(640), MI(1100, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("arm", "wait:0.5", "mango", "r", -100), ("arm", "wait:1.6", "mango", "r", 0)] + MFLAP("wait:0.4", 5)),
    # ------------------------------------------------------------ LOW MOMENT: the leaves just keep marching; a little sad (gentle: nobody cries, Milo stays)
    S("leafbranch", WIDE, "Mango and Milo look, and look, from far away. But the little leaves just keep marching on. How do they do it?", trans="cut", beat="low", tag="marching on",
      cam2=(1000, 600, 1700), actors=[MA(240), MI(210, 480)], props=[LN()],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 230, 2.4), ("fly", 0.3, "milo", 700, 490, 2.4), ("lookat", "w:look,:1", "mango", 12), ("face", "w:How", "mango", "sad")]
         + MARCH(0.05, d=9.0, dx=80) + BOB(0.05, rep=29),
      words=[("w:far", "FAR AWAY", .56, .58, .56, "pill"), ("w:How", "HOW?", .56, .72, .8, "sun")]),
    S("mangotree", (960, 640, 1400), "Mango sits under her tree. Not the wind. Not a caterpillar. Not the rain. Mango feels a little sad.", trans="cut", beat="low", tag="Mango a little sad",
      cam2=(980, 660, 1200), actors=[MA(1000), MI(700, 900)],
      fx=[("face", 0.02, "mango", "sad"), ("lookat", "w:sad.", "mango", 10), ("fly", "w:caterpillar.", "milo", 740, 920, 1.4)],
      words=[("w:sad.", "A LITTLE SAD", .3 + .06, .24, .56, "pill")]),
    S("mangotree", MC("mangotree", 820, -120, stage=[MA(1000)]), "We guessed, and guessed, and guessed. Maybe we will never know.", who="mango", beat="low", tag="Mango: maybe never",
      actors=[MA(1000)], hide=["milo"], fx=[("face", 0.02, "mango", "sad"), ("lookat", "w:Maybe", "mango", 12), ("arm", "w:never", "mango", "l", 30)],
      words=[("w:never", "MAYBE NOT...", .3, .26, .6, "pill")]),
    S("mangotree", (900, 700, 1200), "It's okay, Mango. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(900, 710, 1100), actors=[MA(1000), MI(760, 880)],
      fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 780, 900, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "mango", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .34, .2, .5, "sun"), ("w:think,", "LET'S THINK!", .34, .31, .48, "pill")]),
    S("mangotree", (960, 660, 1300), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(960, 660, 1600), actors=[MA(1000), MI(760, 740)],
      fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "mango", 10)]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: climb onto the branch, keep still, look very closely
    S("mangotree", MC("mangotree", 820, -120, stage=[MA(1000)]), "I know! We looked from far, far away. I will climb onto the branch, keep very, very still, and look very, very closely!", who="mango", beat="solution", tag="Mango's idea: look closely",
      actors=[MA(1000)], hide=["milo"], props=[BULB(1170, 700)],
      fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:climb", "mango", "happy"), ("arm", "w:branch,", "mango", "r", -100), ("arm", "w:closely!", "mango", "r", 0), ("nod", "w:closely!", "mango")],
      words=[("w:far,", "FAR AWAY...", .3, .24, .56, "pill"), ("w:closely!", "LOOK CLOSELY!", .3, .38, .5, "sun")]),
    S("leafbranch", B1, "So Mango climbs onto the branch, and sits as still as a stone. Milo sits very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="they sit still on the branch",
      cam2=(880, 520, 1580), actors=ONBR, props=[LN()],      # a slow pull-out: render 1's push-in cut the last leaf at the right edge
      fx=[("face", 0.02, "mango", "happy"), ("face", "w:Milo", "milo", "happy"), ("lookat", "w:still:1", "mango", 14)] + MARCH(0.05, d=9.0, dx=40) + BOB(0.05, rep=29),
      words=[("w:still:1", "STILL...", .6, .24, .6, "pill"), ("w:Quiet,", "QUIET...", .6, .36, .62, "sun")]),
    S("leafbranch", (870, 500, 1480), "Can you sit very still, like Mango? Still, still, still.", q=True, beat="solution", tag="copy me: sit still", pause=3.0,
      cam2=(880, 500, 1806), actors=ONBR, props=[LN()],
      fx=[("face", 0.02, "mango", "happy"), ("lookat", "w:still,:1", "mango", 14)] + BOB(0.05, rep=25),
      words=[("w:still,:1", "STILL!", .6, .22, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .34, .6, "pill")]),
    S("leafbranch", (CLX + 150, 520, 1000), "Mango looks very, very closely. Look! Under every leaf, there are tiny legs! Tiny, tiny feet!", beat="solution", tag="tiny legs under the leaves",
      cam2=(CLX + 150, 540, 760), actors=[], props=[L3(CLX, ants=False)],
      fx=BOB("w:legs!", "l3", 3, 11) + ANTS_IN("w:Look!"),
      words=[("w:Look!", "LOOK!", .24, .2, .6, "sun"), ("w:legs!", "TINY LEGS!", .76, .2, .5, "pill")]),
    S("leafbranch", (CLX + 150, 540, 760), "Who is under the leaf? A tiny ant, or a big bear?", q=True, beat="solution", tag="question: ant or bear", pause=3.2,
      cam2=(CLX + 150, 540, 930), actors=[], props=[L3(CLX)],
      fx=[("signs", "w:ant,", ["ANT", "BEAR"], 0, "wait:1.8")] + BOB(0.05, "l3", 3, 25)),
    S("leafbranch", (1130, 509, 900), "It's an ant! A leafcutter ant! Hello, little leafcutter ant!", beat="solution", tag="reveal: a leafcutter ant",
      cam2=(1130, 496, 1000), actors=[], props=[prop("ab", A.ant, 1180, BR, 1.9)],
      fx=WAG(0.2, "ab", 11) + [("to", "w:Hello,", "#{p}ab", {"y": "-=14", "duration": .25, "yoyo": True, "repeat": 3}, "the ant bobs hello")],
      words=[("w:ant!:1", "AN ANT!", .26, .34, .7, "sun"), ("w:leafcutter:1", "LEAFCUTTER ANT", .26, .5, .44, "pill")]),
    S("leafbranch", (1130, 496, 1000), "Look! The little ant holds a big piece of leaf, on top of its head. What a big piece, for such a tiny ant!", beat="solution", tag="a big piece on its head",
      cam2=(1130, 509, 900), actors=[], props=[prop("ab", A.ant, 1180, BR, 1.9)],
      fx=WAG("w:holds", "ab", 13) + [("to", "w:What", "#{p}ab-leaf", {"scale": 1.08, "svgOrigin": "30 -52", "duration": .35, "yoyo": True, "repeat": 3}, "the leaf piece pulses")],
      words=[("w:head.", "ON ITS HEAD!", .26, .34, .5, "pill"), ("w:big:2", "SO BIG!", .26, .5, .7, "sun")]),
    S("jungle", (960, 350, 1200), "How did the ant get its piece of leaf? It cut it, with its strong jaws! Snip, snip, snip!", trans="cut", beat="solution", tag="it cut the leaf with its jaws",
      cam2=(980, 350, 1060), actors=[], props=[prop("cl", A.cutleaf, 900, 470, .8)],
      fx=WAG("w:cut", "cla", 5) + [("to", "w:Snip,", "#{p}cl-ant", {"y": "-=10", "duration": .2, "yoyo": True, "repeat": 5}, "the ant snips")],
      words=[("w:jaws!", "STRONG JAWS!", .5, .74, .5, "pill"), ("w:Snip,", "SNIP, SNIP!", .82, .64, .5, "sun")]),
    S("leafbranch", (1300, 790, 900), "And where are the ants going? Down the tree, and into a little hole in the ground. That is their nest!", trans="cut", beat="solution", tag="the nest in the ground",
      cam2=(1320, 790, 800), actors=[], props=[L3(940, A.NEST[1] + 8, .75, pid="g3")],
      fx=MARCH(0.05, "g3", dx=100, d=9.0) + BOB(0.05, "g3", 3, 29),
      words=[("w:hole", "A LITTLE HOLE", .64, .42, .5, "pill"), ("w:nest!", "THE NEST!", .64, .78, .62, "sun")]),
    S("leafbranch", MC("leafbranch", 760, 0, 30, stage=ONBR), "Hello, little ants! It was you! You were carrying the leaves!", who="mango", beat="solution", tag="Mango: hello, little ants",
      actors=ONBR, hide=["milo"],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -120), ("hop", "w:you!", "mango"), ("arm", "w:leaves!", "mango", "r", 0)],
      words=[("w:Hello,", "HELLO!", .8, .3, .62, "sun"), ("w:you!", "IT WAS YOU!", .8, .46, .5, "pill")]),
    S("leafbranch", (850, 520, 1500), "Who was carrying leaves through the jungle? The ants, or the wind?", q=True, beat="solution", tag="question: ants or wind", pause=3.2,
      cam2=(880, 520, 1720), actors=ONBR, props=[LNA()],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:ants,", ["ANTS", "WIND"], 0, "wait:1.8")] + MARCH(0.05, d=8.0, dx=60) + BOB(0.05, rep=25)),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "Leafcutter ants cut pieces of leaves, and carry them to their nest. Snip, and march!", beat="fact", tag="fact: cut and carry",
      cam2=(960, 550, 1440), props=[prop("cb", A.cutleaf, 800, 640, 1.0)],
      fx=WAG("w:cut", "cba", 9) + [("to", "w:Snip,", "#{p}cb-ant", {"y": "-=10", "duration": .2, "yoyo": True, "repeat": 5}, "the ant snips")],
      words=[("w:cut", "SNIP!", .8, .3, .8, "sun"), ("w:carry", "CARRY!", .8, .46, .6, "pill")]),
    S("paper_blue", (960, 600, 1300), "What do leafcutter ants carry to their nest? Leaves, or stones?", q=True, beat="fact", tag="question: leaves or stones", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("cb", A.cutleaf, 940, 740, .8)],
      fx=[("signs", "w:Leaves,", ["LEAVES", "STONES"], 0, "wait:1.8")] + WAG(0.1, "cba", 21)),
    S("paper", (960, 540, 1560), "The ants walk along a trail, all the way to their nest, under the ground.", beat="fact", tag="fact: a trail to the nest under the ground",
      cam2=(960, 550, 1440), props=[prop("tb", A.trailboard, 960, 520, 1.0)],
      fx=[("to", 0.1, "#{p}tb-march", {"x": 110, "duration": 6.5, "ease": "none"}, "the ants walk along the trail"),
          ("to", "w:nest,", "#{p}tb", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 1}, "the board pulses")],
      words=[("w:trail,", "A TRAIL", .8, .2, .6, "pill"), ("w:under", "UNDER THE GROUND!", .32, .7, .4, "sun")]),
    S("paper", (960, 600, 1300), "Where is the ants' nest? Under the ground, or up in the sky?", q=True, beat="fact", tag="question: ground or sky", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("tb", A.trailboard, 960, 640, .8)],
      fx=[("signs", "w:Under", ["GROUND", "SKY"], 0, "wait:1.8"), ("to", 0.1, "#{p}tb-march", {"x": 110, "duration": 8.0, "ease": "none"}, "the ants walk along the trail")]),
    S("paper_pink", (960, 540, 1560), "The ants do not eat the leaves! They use the leaves to grow their food, in the nest.", beat="fact", tag="fact: the leaves grow their food",
      cam2=(960, 550, 1440), props=[prop("fb", A.foodboard, 960, 600, 1.0)],
      fx=[("to", "w:use", "#{p}fb-arrow", {"x": 16, "duration": .3, "yoyo": True, "repeat": 5}, "the arrow points from the leaves to the food"),
          ("to", "w:grow", "#{p}fb-food", {"scale": 1.1, "transformOrigin": "50% 60%", "duration": .5, "yoyo": True, "repeat": 3}, "the food grows")],
      words=[("w:not", "NOT TO EAT!", .28, .2, .5, "pill"), ("w:grow", "GROW FOOD!", .72, .2, .56, "sun")]),
    S("paper_pink", (960, 600, 1300), "Do the ants eat the leaves? Yes, or no?", q=True, beat="fact", tag="question: do they eat the leaves", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fb", A.foodboard, 960, 700, .8)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("to", 0.3, "#{p}fb-food", {"scale": 1.1, "transformOrigin": "50% 60%", "duration": .5, "yoyo": True, "repeat": 11}, "the food grows")]),
    # ------------------------------------------------------------ WARM ENDING: Mango watches her tiny new friends; the rhyme and the tune
    S("leafbranch", WIDE, "All afternoon, Mango watches her tiny new friends. The ants march, and march, and Mango keeps her tail out of their way!", trans="cut", beat="ending", tag="tiny new friends",
      cam2=(960, 560, 1700), actors=ONBR, props=[LNA()],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:friends.", "mango"), TAIL("w:tail", 7), ("hop", "w:way!", "milo")] + MARCH(0.05, d=9.5, dx=70) + BOB(0.05, rep=31),
      words=[("w:friends.", "NEW FRIENDS!", .58, .24, .6, "sun"), ("w:march,:1", "MARCH, MARCH!", .58, .36, .5, "pill")]),
    S("leafbranch", MC("leafbranch", 760, 0, 30, stage=ONBR), "Hooray! Now I know! Looking closely was the best way!", who="mango", beat="ending", tag="Mango: now I know",
      actors=ONBR, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("hop", "w:Hooray!", "mango"), ("arm", "w:know!", "mango", "r", -120), ("arm", "w:best", "mango", "r", 0), ("hop", "w:best", "mango")],
      words=[("w:Hooray!", "HOORAY!", .8, .3, .7, "sun"), ("w:best", "THE BEST WAY!", .8, .46, .46, "pill")]),
    S("leafbranch", MC("leafbranch", 800, 30, 30, stage=ONBR), RHYME, who="mango", beat="ending", tag="the marching rhyme",
      actors=ONBR, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("nod", "w:March,:1", "mango"), ("arm", "w:little", "mango", "r", -120), ("arm", "w:Snip", "mango", "r", 0), TAIL("w:Snip", 5), ("hop", "w:marching", "mango"), ("hop", "w:row!", "mango")],
      words=[("w:March,:1", "MARCH, MARCH!", .78, .3, .46, "sun"), ("w:Snip", "SNIP A LEAF!", .78, .44, .46, "pill"), ("w:marching", "ALL IN A ROW!", .78, .58, .46, "sun")]),
    S("leafbranch", (900, 520, 1800), who="", sing=SING_PLAY, beat="song", tag="song: the marching tune", cam2=(900, 520, 1560),
      actors=ONBR, props=[LNA()],
      fx=[("face", 0.02, "mango", "happy"), ("hop", TB(4), "mango"), ("hop", TB(7.5), "milo"), ("hop", TB(10), "mango"), ("hop", TB(14), "mango"), TAIL(TB(6), 7)]
         + MARCH(0.05, d=10.0, dx=80) + BOB(TB(0), rep=31)
         + [("word", TB(0), "MARCH, MARCH!", {"x": 1100, "y": 300, "size": 64, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "SNIP A LEAF!", {"x": 1100, "y": 300, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "ALL IN A ROW!", {"x": 1100, "y": 300, "size": 56, "cls": "pill", "hold": 1.9})]),
    S("leafbranch", MB("leafbranch", 760, stage=ONBR), "Mango, you looked so closely. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=ONBR, hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:closely.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .76, .4, .66, "sun")]),
    S("leafbranch", (850, 520, 1500), "Do you remember? How did Mango find the ants? By looking closely, or by looking from far away?", q=True, beat="ending", tag="question: close or far", pause=3.2,
      cam2=(880, 520, 1720), actors=ONBR, props=[LNA()],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:closely,", ["CLOSE", "FAR"], 0, "wait:1.8"), ("hop", "wait:1.0", "mango")] + MARCH(0.05, d=10.0, dx=70) + BOB(0.05, rep=33)),
    S("jungle_picnic", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1700),
      actors=[MA(760), MI(560, 560)], props=[picnic_ants()],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:line,", "milo"), ("arm", "w:little", "mango", "r", -120), TAIL("w:Snip", 5), ("arm", "w:marching", "mango", "r", 0),
          ("fly", "w:marching", "milo", 480, 560, 1.6), ("hop", "w:row!", "mango")] + MARCH(0.05, "pa", dx=110, d=11.0) + BOB(0.05, "pa", 3, 35),
      words=[("w:March,:1", "MARCH, MARCH!", .5, .22, .55, "sun"), ("w:Snip", "SNIP A LEAF!", .5, .34, .5, "pill")]),
    S("jungle_picnic", (1000, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1020, 650, 1840),
      actors=[MA(760), MI(560, 560)], props=[picnic_ants()],
      fx=[("face", 0.02, "mango", "happy"), ("hop", 0.6, "mango"), ("hop", 2.0, "milo"), ("fly", 2.4, "milo", 500, 560, 1.0)] + MARCH(0.05, "pa", dx=60, d=4.5) + BOB(0.05, "pa", 3, 13),
      words=[(TB(3), "FRIENDS!", .5, .2, .8, "sun")]),
    S("jungle_picnic", (1000, 640, 1600), "What a happy day, with tiny new friends! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 640, 1800), actors=[MA(760), MI(560, 560)], props=[picnic_ants()],
      fx=[("face", 0.02, "mango", "happy"), ("face", "w:happy", "milo", "happy"), ("arm", "w:See", "mango", "r", -130), ("hop", "w:friends!:2", "mango")] + MARCH(0.05, "pa", dx=80, d=7.0) + BOB(0.05, "pa", 3, 21),
      words=[("w:friends!:1", "NEW FRIENDS!", .5, .22, .56, "sun"), ("w:See", "SEE YOU SOON!", .5, .34, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep54:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s["hide"]))[1]["cam2"]      # the wider end keeps her feet above the band too

# thumbnail (thumb.py): the promise's answer picture: one ant holding up a big green piece of leaf on the branch, Mango peeking; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep54": {"place": "leafbranch", "cam": (1000, 420, 1000),
                "actors": [("monkey", 640, BR, .62, False, "")],
                "props": [(A.ant, 1120, BR, 2.5)],
                "words": [("SO STRONG!", 640, 190, 150, "sun", -4)]},      # first version: the leaf piece cut by the frame top, the words on it
}
