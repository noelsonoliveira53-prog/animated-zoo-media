"""za_ep71 - Milo's Zoo Adventures: "Who Is Swimming Through the Sand?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo the bluebird and a sandfish (a new drawing, no voice: it pops up, dives in nose first, wiggles,
blinks, nods). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). Frame one shows the animal itself, big and moving
(IMPROVE Dec 20 and 21): the sandfish bursting up out of the sand and diving back in, nose first.

The story: something pops up out of the sand by Sandy's camp, and dives back in, and a little bump zips away under the ground (the hook);
Sandy wants to say hello to it (goal). BUT whenever she gets to the bump, it has gone flat: it is under the sand, where nobody can look,
not even Milo from up high: obstacle 1 (it cannot be seen). SO she wants to peek in, BUT now it is midday and the top of the sand is far too
hot for her nose: obstacle 2 (too hot). SO they rest in the shade of a tree, Sandy lying very still, and a little pointy nose pops up right
beside her; she jumps up to say hello, and it is gone. In the afternoon the bump comes back, she tiptoes after it, BUT every thump of her
big feet makes it slide away, deeper: obstacle 3 (too loud for it). Low moment at sunset (a little sad, never crying). Milo remembers the
one time it came close; Sandy's own idea: it came when she was still, SO she lies down, still as a stone, and waits. Out comes a sandfish.
Facts as it shows them: not a fish but a lizard, a skink, from the Sahara; smooth, shiny scales; a pointed nose like a wedge, and it dives
in nose first; under the sand it tucks its legs in and wiggles its body like a wave; it can feel the tiny steps of a beetle through the
sand (so Sandy's thumps were like a drum); it stays under the sand when the top is too hot. A pop-up game, Sandy SAYS the rhyme, the tune on
instruments. Sunset: the sandfish wiggles under the sand right beside her, and its little bump stays (the callback to the morning's bump).
Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased; the sandfish is shy, never frightened.

FACTS, read at the source on Dec 21 2026, about 7:50 PM ET (pages found by a web search and read by the session's page reader, which quoted
them verbatim, each under 125 characters; phys.org did not load and is not used):
 [WP]  Wikipedia, Scincus scincus (stored copy of Nov 30 2026): "is a species of skink notable for its burrowing or swimming behaviour in
       sand"; "the lizard swims within sand using an undulatory gait with its limbs tucked against its sides"; "covered with smooth, shiny
       scales"; "It does this to prevent its body from overheating and to escape potential predators"; "a long, wedge-shaped snout";
       "native to the Sahara Desert and the Arabian Peninsula"; "It can detect vibrations that nearby insects create while moving";
       "yellow-caramel with brown-black cross bands"; "long, flattened and fringed shovel-like feet"
 [ADW] Animal Diversity Web, Scincus scincus (live): "They able to "swim" through sand by using their trowel-shaped mouths and flat bodies.";
       "They burrow themselves below the sand in order to hide from predators or ambush prey, as well as to avoid overheating.";
       "They rely on vibrations from the surface of the sand to detect prey."
 [DW]  Discover Wildlife, sandfish (live, Mar 16 2026): "it swims through the sand."; "it pins its legs to its sides and zigzags like a snake";
       "the sandfish is more slippery than Teflon"; "To avoid predators and the relentless sun, the sandfish opts for subterranean travel";
       "The reptile's wedge-shaped snout makes a convenient cutting edge"; "plunging head-first into the ground"; "under the surface they
       listen for the vibrations insects make as they move around"
 [GT]  Georgia Tech news release, 2009 (stored copy): "sandfish -- small lizards with smooth scales"; "create a wave motion with their bodies
       to propel themselves through granular media"; "the animals place their limbs against their sides"; "covered with smooth shiny
       scales"; "This speed allows the animal to escape predators, the heat of the desert surface"; "inhabits the Sahara desert in Africa"
 [LS]  Live Science, Lizard Swims Like Snake Through Sand (stored copy): "a small lizard"; "by undulating its body in a series of wave-like
       motions"; "covered with smooth, shiny scales"; "long, wedge-shaped snout it uses to quickly burrow into the sand"; "native to the
       Sahara desert"
 [PW]  Physics World, Physicists spy on skink swimming through sand (stored copy): "a mild-mannered skink native to North Africa and the
       Middle East"; "the sandfish keeps its legs tucked against its body while swimming"
 Said as facts: a sandfish is not a fish, it is a lizard, a skink [WP, ADW, DW, PW, GT, LS]; it lives in the Sahara desert [WP, DW, GT, LS];
 its scales are smooth and shiny [WP, GT, LS] and very slippery [DW]; its nose is pointed like a wedge and it dives into the sand nose first
 [WP, DW, GT, LS]; under the sand it tucks its legs against its sides and wiggles its body like a wave: that is how it swims [WP, GT, LS, PW,
 DW]; it can feel the tiny wiggles that a little beetle makes walking on the sand [WP, ADW, DW]; it goes under the sand so it does not get too
 hot [WP, ADW, DW, GT].
 NOT said: what it eats (the beetle only walks by), how fast it swims (the pages compare speeds differently), that it hides from enemies,
 when it is out (day or night: no page read says it plainly), the Arabian Peninsula (one page only).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] (read only)
import art_za_ep23                # sandflat
import art_za_ep27                # hotdunes, cactusspot, dusk
import art_za_ep65 as A65         # the desert tree (read only)
import art_zc_ep48 as K48         # "sandy_k": Sandy who can lie down; pose(), held()
import art_za_ep71 as A           # the sandfish, the sand bump, the thump rings, the beetle, the swim board
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

DES = {"sandflat", "hotdunes", "cactusspot", "dusk"}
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


EP = {"id": "za_ep71", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Is Swimming Through the Sand?", "thumb_text": "POP!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is swimming through the sand? Something pops up by Sandy's camp, dives back in nose first, and a little bump zips "
                      "away under the ground. Sandy the baby camel wants to say hello! But it hides where nobody can look, the midday sand is "
                      "far too hot for her nose, and every thump of her big feet sends it sliding away. Then Sandy remembers the one time it "
                      "came close. A gentle desert story for ages 2-6 about being patient, with a little tune and a quiz at the end.\n"
                      "Kids see that a sandfish is not a fish but a lizard, a skink from the Sahara desert, that its scales are smooth and "
                      "shiny, that its pointed nose helps it dive in nose first, that it tucks in its legs and wiggles like a wave to swim "
                      "through the sand, that it can feel tiny steps through the sand, and that it goes under the sand so it does not get too hot.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nWikipedia (Scincus scincus); Animal Diversity Web, University of Michigan (Scincus scincus); "
                      "Discover Wildlife (sandfish); Georgia Tech (sandfish research news, 2009); Live Science (Lizard Swims Like Snake Through "
                      "Sand); Physics World (Physicists spy on skink swimming through sand)."),
      "tags": ["sandfish", "sandfish lizard", "sandfish skink", "lizard that swims in sand", "lizards for kids", "reptiles for kids",
               "desert animals for kids", "sahara desert animals", "baby camel", "camel cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "sandy_k", x, y, s, f)
SL = lambda x, y=GND, s=.54: ("sandy", "sandy_k", x, y, s, True)          # Sandy facing left
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
ML = lambda x, y=GND, s=.5: ("milo", "milo", x, y, s)                    # Milo standing on the sand
STAGES = {
    "sandflat": [SA(400), MI(760, 470)],
    "hotdunes": [SA(700), MI(1180, 440)],
    "cactusspot": [SA(700), MI(1040, 420)],
    "dusk": [SA(760), MI(1100, 470)],
    "paper_blue": [],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
SCD = lambda place, w=860, dx=-30, dy=280, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy LYING, facing right: her face, room for words on the left
SCL = lambda place, w=860, dx=60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy facing left: her face on the left, words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)
DOWN = lambda at, d=1.4: K48.pose(at, "sandy", "down", d, True)          # Sandy folds her legs and lies down
UP = lambda at, d=1.0: K48.pose(at, "sandy", "stand", d, True)           # and stands up again
LYING = lambda: K48.held("sandy", "down", True)                          # already lying when the shot opens

# ---------------------------------------------------------------- the sandfish and its things
COL = {"sandflat": "#e4aa64", "hotdunes": "#e4a456", "cactusspot": "#e1a661", "dusk": "#c97f55"}       # each place's ground, for the sand rim and the bump
FS = .55                                    # the sandfish beside a baby camel (a cartoon size: big enough to see)
UPF = lambda place, x, y=GND + 10, s=FS, pid="up": prop(pid, lambda q: A.insand(q, -40, COL[place]), x, y, s)     # coming up, nose first
DNF = lambda place, x, y=GND + 10, s=FS, pid="dn": prop(pid, lambda q: A.insand(q, 40, COL[place]), x, y, s)      # going down, nose first
DNFL = lambda place, x, y=GND + 10, s=FS, pid="dn": prop(pid, lambda q: A.insand(q, 40, COL[place], True), x, y, s)  # the same, facing left
BMP = lambda place, x, y=GND + 12, s=.6, pid="bm": prop(pid, lambda q: A.bump(q, COL[place]), x, y, s)
FISH = lambda x, y=GND + 6, s=FS, pid="sf": prop(pid, A.sandfish, x, y, s)                     # on the sand, facing right
FISHL = lambda x, y=GND + 6, s=FS, pid="sf": prop(pid, A.sandfish_l, x, y, s)                  # facing left
SPR = lambda x, y=GND + 10, s=.6, pid="spr": prop(pid, A.spray, x, y, s)
RINGS = lambda x, y=GND + 30, s=.8, pid="rg": prop(pid, A.rings, x, y, s)
BEETLE = lambda x, y=GND + 4, s=.8, pid="bt": prop(pid, A.beetle, x, y, s)
TREE = lambda x=1300: prop("tr", A65.tree, x, GND + 5, 1.0)
BOARD = lambda: prop("sb", A.swimboard, 960, 540, 1.0)
BC = (960, 596, 1700)                       # the board, its lower edge clear of the captions (IMPROVE Dec 21)


def HIDE(*pids): return [("fromto", 0.02, "#{p}%s_w" % q, {"opacity": 0}, {"opacity": 0, "duration": .02}, "") for q in pids]
def SHOW(at, pid, d=.05, what=""): return ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": d}, what)
def GONE(at, pid, d=.05): return ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": d}, "")
def RISE(at, pid="up", d=.5, what="out it pops, nose first"):          # an insand prop comes up (it starts all under)
    return [("fromto", 0.02, "#{p}%s-in" % pid, {"y": 300}, {"y": 300, "duration": .02}, ""), ("to", at, "#{p}%s-in" % pid, {"y": -60, "duration": d, "ease": "back.out(1.6)"}, what)]
def PEEK(at, pid="up", d=.6, what="a little pointy nose peeks up"):     # just the head out
    return [("fromto", 0.02, "#{p}%s-in" % pid, {"y": 300}, {"y": 300, "duration": .02}, ""), ("to", at, "#{p}%s-in" % pid, {"y": 60, "duration": d, "ease": "sine.out"}, what)]
def SINK(at, pid="up", d=.35, what="and down it goes"): return ("to", at, "#{p}%s-in" % pid, {"y": 300, "duration": d, "ease": "power2.in"}, what)
def DIVE(at, pid="dn", d=.6, what="nose first, it dives into the sand", sx=1):
    return [("fromto", 0.02, "#{p}%s-in" % pid, {"x": 0, "y": 0}, {"x": 0, "y": 0, "duration": .02}, ""), ("to", at, "#{p}%s-in" % pid, {"x": 360 * sx, "y": 300, "duration": d, "ease": "power1.in"}, what)]
def WIG(at, d, pid="up", n=None, what="it wiggles"):                     # the lizard's head and tail wiggle like a wave
    n = n or (int(d / .22) | 1); f = pid + "f" if pid in ("up", "dn", "u2", "u3", "th") else pid
    return [("to", at, "#{p}%s-hd" % f, {"rotation": 10, "svgOrigin": "150 -66", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what),
            ("to", at, "#{p}%s-tail" % f, {"rotation": -12, "svgOrigin": "-120 -60", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def FBLINK(at, pid="sf", n=1): return ("to", at, "#{p}%s-eye-lid" % pid, {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .14}, "the sandfish blinks")
def FNOD(at, pid="sf", n=1): return ("to", at, "#{p}%s-hd" % pid, {"rotation": -9, "svgOrigin": "150 -66", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the sandfish nods")
def SHINE(at, pid="sf", n=4): return ("to", at, "#{p}%s-shine" % pid, {"opacity": .2, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "its scales shine")
def ZIP(at, dx, d, pid="bm", what="the bump zips along under the sand"):
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "sine.inOut"}, what),
            ("to", at, "#{p}%s-in" % pid, {"scaleY": .7, "svgOrigin": "0 0", "duration": .18, "yoyo": True, "repeat": int(d / .18) | 1, "ease": "sine.inOut"}, "")]
def FLAT(at, pid="bm", d=.6, what="the bump goes flat"): return ("to", at, "#{p}%s-in" % pid, {"scaleY": 0, "scaleX": .6, "svgOrigin": "0 0", "duration": d, "ease": "power1.in"}, what)
def POP(at, pid="spr", what="sand flies up"): return [("fromto", 0.02, "#{p}%s-in" % pid, {"scale": 0, "svgOrigin": "0 0"}, {"scale": 0, "duration": .02}, ""),
                                                        ("to", at, "#{p}%s-in" % pid, {"scale": 1, "duration": .22, "ease": "back.out(2)"}, what),
                                                        ("to", at, "#{p}%s-in" % pid, {"opacity": 0, "y": 30, "duration": .3, "delay": .3}, "")]
def THUMP(at, pid="rg", what="thump: the sand shakes"):
    return [("fromto", 0.02, "#{p}%s-r0,#{p}%s-r1,#{p}%s-r2" % (pid, pid, pid), {"opacity": 0}, {"opacity": 0, "duration": .02}, ""),
            ("fromto", at, "#{p}%s-r0,#{p}%s-r1,#{p}%s-r2" % (pid, pid, pid), {"opacity": 1, "scale": .5, "svgOrigin": "0 0"},
             {"opacity": 0, "scale": 1.3, "duration": .7, "stagger": .12, "ease": "power1.out"}, what)]
def SWIMW(at, dur, d=.18):                  # the board's three wave shapes, one after another (at: seconds)
    out = []
    for k in range(int(dur / d)):
        t = round(at + k * d, 2)
        out.append(("to", t, "#{p}sb-w%d" % (k % 3), {"opacity": 1, "duration": .01}, "it wiggles like a wave" if k == 0 else ""))
        out.append(("to", t, "#{p}sb-w%d" % ((k + 2) % 3), {"opacity": 0, "duration": .01}, ""))
    return out
def BWALK(at, dx, d, pid="bt"): return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "a little beetle walks by"),
                                         ("to", at, "#{p}%s-legs" % pid, {"y": -4, "duration": .12, "yoyo": True, "repeat": int(d / .12) | 1}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: C E G | B D G | A C F | E G C), checked by listen.py before the render.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # wiggle like a wave, under the sand you go (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 E4:1 G4:1 C5:1", "rest": 1}])     # pop up here, and pop up there (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Wiggle like a wave, down under the sand you go! Smooth and shiny scales, from your tail to your nose! Pop up here, and pop up there, my sandy little friend is everywhere!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What is a sandfish, really? A fish, or a lizard?", "right": "LIZARD", "wrong": ["FISH"],
     "rev": ("A lizard! A little skink from the desert.", "A LIZARD!")},
    {"q": "How does a sandfish swim through the sand? Does it wiggle like a wave, or hop like a frog?", "right": "WIGGLE", "wrong": ["HOP"],
     "rev": ("Wiggle, wiggle, like a wave, with its legs tucked in.", "WIGGLE!")},
    {"q": "What are a sandfish's scales like? Smooth and shiny, or soft and fluffy?", "right": "SHINY", "wrong": ["FLUFFY"],
     "rev": ("Smooth and shiny, and so slippery!", "SHINY!")},
    {"q": "When did the sandfish come to say hello? When Sandy was still, or when she stomped?", "right": "STILL", "wrong": ["STOMPED"],
     "rev": ("When she was still, as still as a stone.", "STILL!")},
    {"q": "Where does a sandfish go when the top of the sand is hot? Under the sand, or up a tree?", "right": "UNDER", "wrong": ["TREE"],
     "rev": ("Down under the sand, where it isn't so hot.", "UNDER!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

CAMP = [SA(400), MI(760, 470)]              # morning, by the camp
HOT = [SA(700), MI(1180, 440)]
SHD = [SA(700), ML(1000)]                   # in the shade of the tree, Milo standing beside her
SHD_L = [SA(700), ML(1000)]
EVE = [SA(760), MI(1100, 470)]
EVE_L = [SA(760), ML(380)]                 # Sandy lying, Milo standing by her

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the sandfish itself bursts up out of the sand, big, and dives back in
    S("sandflat", (980, 760, 1000), "Who is swimming through the sand? Look, Milo! Pop, up it comes! And whoosh, back in it goes, nose first!", who="sandy", q=True, beat="hook", tag="hook: up it pops, and dives back in",
      cam2=(1000, 770, 940), actors=CAMP, hide=["sandy", "milo"], props=[SPR(860, s=1.6), UPF("sandflat", 860, s=1.5), DNF("sandflat", 940, s=1.5), BMP("sandflat", 1160, s=.9)],
      fx=[*HIDE("dn", "bm"), ("fromto", 0.02, "#{p}up-in", {"y": 20}, {"y": 20, "duration": .02}, ""), *WIG(0.02, 2.8), ("to", "w:Pop,", "#{p}up-in", {"y": -80, "duration": .35, "ease": "back.out(2)"}, "up it pops"), *POP("w:Pop,"),
          SINK("w:whoosh,", "up", .05, ""), SHOW("w:whoosh,", "dn", .02, "it turns nose down"), *DIVE("w:whoosh,", d=.7), SHOW("e:whoosh,", "bm", .1, "a bump zips away"), *ZIP("e:whoosh,", 280, 2.2)],
      words=[("w:Pop,", "POP!", .2, .3, .9, "sun"), ("w:whoosh,", "WHOOSH!", .76, .3, .7, "pill")]),
    S("sandflat", MB("sandflat", 820, stage=CAMP), "I'm Milo the bluebird. And I have never, ever seen anybody swim without any water!", beat="hook", tag="hook: Milo",
      actors=CAMP, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("flap", "w:never,", "milo", 4), ("face", "w:swim", "milo", "happy"), ("hop", "w:water!", "milo")],
      words=[("w:Milo", "MILO!", .22, .3, .8, "sun"), ("w:water!", "NO WATER?", .22, .46, .56, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL
    S("sandflat", WIDE, "All morning, a little bump has been zipping under the sand by Sandy's camp. Zip, it's over here. Zip, now it's over there.", trans="iris", beat="goal", tag="all morning the bump zips about",
      cam2=(1000, 560, 1760), actors=CAMP, props=[BMP("sandflat", 1700, s=.7)],
      fx=[("face", 0.02, "sandy", "happy"), *ZIP(0.1, -560, 2.6), LOOK("w:bump", 10), *ZIP("w:Zip,:1", 340, 1.2), LOOK("w:Zip,:1", 14), *ZIP("w:Zip,:2", -500, 1.4), LOOK("w:there.", 4),
          ("fly", "w:camp.", "milo", 900, 440, 2.0), ("flap", "w:Zip,:2", "milo", 4)],
      words=[("w:Zip,:1", "ZIP!", .5, .24, .7, "sun"), ("w:Zip,:2", "ZIP, ZIP!", .74, .36, .6, "pill")]),
    S("sandflat", SC("sandflat", stage=CAMP), "I want to say hello to it, Milo! Everybody likes a hello. Even somebody who lives under the sand.", who="sandy", beat="goal", tag="Sandy: I want to say hello",
      actors=CAMP, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, 8), ("nod", "w:hello", "sandy"), LOOK("w:Everybody", -4), ("face", "w:under", "sandy", "wow"), LOOK("w:sand.", 12)],
      words=[("w:hello", "HELLO!", .24, .3, .8, "sun"), ("w:under", "UNDER THE SAND?", .26, .46, .46, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: it is under the sand, where nobody can look
    S("sandflat", (1000, 620, 1500), "So Sandy walks over to the bump, step, step, step. But by the time she gets there, the bump has gone flat.", beat="obstacle1", tag="the bump goes flat",
      cam2=(1080, 640, 1360), actors=[SA(300), MI(560, 440)], hide=["milo"], props=[BMP("sandflat", 1320, s=.7)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 640, 5.0), ("to", 0.2, "#{p}bm-in", {"scaleY": .8, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 21}, "the bump waits and wiggles"),
          FLAT("w:flat."), ("face", "w:flat.", "sandy", "wow"), LOOK("w:flat.", 14)],
      words=[("w:step,:1", "STEP, STEP!", .2, .3, .5, "sun"), ("w:flat.", "GONE FLAT!", .76, .3, .6, "pill")]),
    S("sandflat", MB("sandflat", 800, stage=[SA(940), MI(1300, 400)]), "I'll look from up high! Sand, and more sand, and a little more sand. Nobody can see under the sand, not even a bird.", beat="obstacle1", tag="Milo: nobody can see under it",
      cam2=(1300, 200, 900), actors=[SA(940), MI(1300, 400)], hide=["sandy"],
      fx=[("face", 0.02, "milo", "happy"), ("fly", "w:up", "milo", 1300, 270, 1.4), ("flap", "w:Sand,", "milo", 4), ("lookat", "w:more", "milo", 10), ("lookat", "w:little", "milo", -10), ("face", "w:Nobody", "milo", "sad"), ("flap", "w:bird.", "milo", 2)],
      words=[("w:Sand,", "SAND...", .2, .3, .5, "pill"), ("w:little", "MORE SAND...", .8, .3, .5, "pill"), ("w:bird.", "CAN'T SEE!", .2, .46, .6, "sun")]),
    S("sandflat", SC("sandflat", stage=[SA(940), MI(1300, 300)]), "Under the sand, where nobody can look. Then I'll put my nose down, and take a little peek!", who="sandy", beat="obstacle1", tag="Sandy: I'll take a peek",
      actors=[SA(940), MI(1300, 300)], hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 14), ("blinkslow", "w:nobody", "sandy", 1), ("face", "w:Then", "sandy", "happy"), LOOK("w:nose", 18), ("nod", "w:peek!", "sandy")],
      words=[("w:peek!", "A LITTLE PEEK!", .26, .3, .5, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: midday: the top of the sand is far too hot
    S("hotdunes", WIDE, "But by now, the sun is at the very top of the sky. Sandy puts her nose down to the sand, and it's hot, hot, hot!", trans="iris", beat="obstacle2", tag="midday: hot, hot, hot",
      cam2=(900, 600, 1600), actors=HOT,
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 120, 2.0), ("fly", 0.3, "milo", 1100, 470, 3.0),
          ("to", "w:nose", "#{p}sandy-neck", {"rotation": 46, "svgOrigin": "190 -330", "duration": .9, "ease": "power1.inOut"}, "Sandy puts her nose down to the sand"),
          ("to", "w:hot,:1", "#{p}sandy-neck", {"rotation": -6, "svgOrigin": "190 -330", "duration": .25, "ease": "power2.out"}, "and lifts it up fast"), ("face", "w:hot,:1", "sandy", "wow"), ("hop", "w:hot!", "sandy")],
      words=[("w:sky.", "MIDDAY", .74, .26, .5, "pill"), ("w:hot,:1", "HOT, HOT, HOT!", .78, .4, .52, "sun")]),
    S("hotdunes", SC("hotdunes", stage=HOT), "Phew! The top of the sand is much too hot for my nose. How can anybody live down there?", who="sandy", beat="obstacle2", tag="Sandy: too hot for my nose",
      actors=HOT, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, -6), ("blinkslow", "w:Phew!", "sandy", 1), ("face", "w:hot", "sandy", "sad"), LOOK("w:How", 14), ("face", "w:anybody", "sandy", "happy")],
      words=[("w:hot", "TOO HOT!", .26, .3, .8, "pill"), ("w:How", "HOW?", .26, .46, .6, "sun")]),
    S("hotdunes", MB("hotdunes", 800, stage=HOT), "Maybe it doesn't stay on the hot top at all. Maybe it goes deeper down, where the sand isn't so hot.", beat="obstacle2", tag="Milo: maybe it goes deeper",
      actors=HOT, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Maybe:1", "milo"), ("flap", "w:hot", "milo", 3), ("lookat", "w:deeper", "milo", 14), ("hop", "w:isn't", "milo")],
      words=[("w:top", "HOT ON TOP", .22, .3, .5, "pill"), ("w:deeper", "DEEPER DOWN", .22, .46, .5, "sun")]),
    S("cactusspot", (1000, 600, 1700), "So they rest in the shade of a tree. Sandy folds up her long legs, and lies down, very, very still.", trans="iris", beat="obstacle2", tag="they rest in the shade",
      cam2=(1000, 620, 1560), actors=[SA(-150), ML(700)], hide=["milo"], props=[TREE(400)],
      fx=[("face", 0.02, "sandy", "happy"), ("walk", 0.02, "sandy", 850, 4.0), *DOWN("w:folds", 1.6), ("blinkslow", "w:still.", "sandy", 1), LOOK("w:still.", 6)],
      words=[("w:shade", "SHADE!", .24, .26, .6, "sun"), ("w:still.", "SO STILL...", .24, .4, .5, "pill")]),
    S("cactusspot", (840, 820, 900), "And right beside her, pop! Up comes a little pointy nose, with two bright eyes.", beat="obstacle2", tag="a pointy nose pops up beside her",
      cam2=(860, 830, 820), actors=[SA(760)], props=[TREE(400), UPF("cactusspot", 960), SPR(960, s=FS)],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), ("blinkslow", 0.4, "sandy", 1), *PEEK("w:pop!"), *POP("w:pop!"), FBLINK("w:eyes.", "upf"), ("to", "w:nose,", "#{p}upf-hd", {"rotation": 8, "svgOrigin": "150 -66", "duration": .3, "yoyo": True, "repeat": 3}, "the nose sniffs about")],
      words=[("w:pop!", "POP!", .78, .3, .8, "sun"), ("w:nose,", "A POINTY NOSE!", .78, .46, .46, "pill")]),
    S("cactusspot", (900, 680, 1300), "There you are! Hello, little... oh! Gone again.", who="sandy", beat="obstacle2", tag="Sandy jumps up, and it's gone",
      cam2=(900, 690, 1200), actors=[SA(760)], props=[TREE(400), UPF("cactusspot", 960)],
      fx=[*LYING(), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "wow"), *UP("w:There", .6), ("nod", "w:Hello,", "sandy"), SINK("w:little...", "up", .3, "plip, down it goes"), ("face", "w:Gone", "sandy", "sad"), LOOK("w:Gone", 16)],
      words=[("w:Hello,", "HELLO!", .2, .3, .7, "sun"), ("w:Gone", "GONE!", .78, .32, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: her big feet go thump, and it slides away
    S("sandflat", WIDE, "In the afternoon, the bump comes back. Sandy tiptoes after it, as softly as a camel can. Thump. Thump. Thump.", trans="iris", beat="obstacle3", tag="she tiptoes: thump, thump",
      cam2=(1000, 560, 1760), actors=[SA(200), MI(500, 420)], props=[BMP("sandflat", 1100, s=.7), RINGS(520), RINGS(700, pid="r2"), RINGS(880, pid="r3")],
      fx=[("face", 0.02, "sandy", "happy"), *ZIP(0.1, 300, 2.6), ("walk", "w:tiptoes", "sandy", 160, 1.6), ("fly", "w:tiptoes", "milo", 760, 420, 3.0),
          ("walk", "w:Thump.:1", "sandy", 180, .6), *THUMP("w:Thump.:1"), ("walk", "w:Thump.:2", "sandy", 180, .6), *THUMP("w:Thump.:2", "r2"), ("walk", "w:Thump.:3", "sandy", 180, .6), *THUMP("w:Thump.:3", "r3")],
      words=[("w:tiptoes", "TIPTOE...", .5, .24, .6, "pill"), ("w:Thump.:1", "THUMP!", .3, .62, .5, "sun"), ("w:Thump.:3", "THUMP!", .6, .62, .5, "sun")]),
    S("sandflat", (1150, 700, 1500), "But at every thump, the bump stops. Then it slides away, further and further, and deeper, and deeper.", beat="obstacle3", tag="the bump slides away, deeper",
      cam2=(1200, 710, 1400), actors=[SA(600), MI(1040, 420)], hide=["milo"], props=[BMP("sandflat", 1300, s=.8), RINGS(860, pid="r4")],
      fx=[*THUMP("w:thump,", "r4"), ("walk", "w:thump,", "sandy", 60, .5), ("to", "w:stops.", "#{p}bm-in", {"scaleY": .9, "svgOrigin": "0 0", "duration": .4}, "the bump stops"),
          *ZIP("w:slides", 360, 4.2), ("to", "w:deeper,", "#{p}bm-in", {"scaleY": .3, "scaleX": .6, "svgOrigin": "0 0", "duration": 2.4}, "it sinks deeper")],
      words=[("w:stops.", "STOP!", .72, .3, .7, "pill"), ("w:deeper,", "DEEPER...", .72, .46, .5, "sun")]),
    S("sandflat", SC("sandflat", stage=[SA(800), MI(1100, 420)]), "Even my tiptoes go thump! I'm much too big and thumpy for a little friend like that.", who="sandy", beat="obstacle3", tag="Sandy: too big and thumpy",
      actors=[SA(800), MI(1100, 420)], hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), LOOK(0.02, 14), ("nod", "w:thump!", "sandy"), ("face", "w:I'm", "sandy", "sad"), LOOK("w:big", 4), ("blinkslow", "w:friend", "sandy", 1)],
      words=[("w:thump!", "THUMP!", .26, .3, .8, "sun"), ("w:thumpy", "TOO THUMPY", .26, .46, .5, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("dusk", WIDE, "The sun sinks low, and the sand starts to cool. Sandy lies down, and for a long while, she doesn't say anything at all.", trans="iris", beat="low", tag="sunset: Sandy is quiet",
      cam2=(1000, 560, 1760), actors=EVE, fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 10), ("fly", 0.2, "milo", 380, 560, 3.0), *DOWN("w:lies", 1.6), ("flap", "w:long", "milo", 3), ("blinkslow", "w:anything", "sandy", 1)],
      words=[("w:cool.", "COOLER NOW", .66, .26, .5, "pill")]),
    S("dusk", SCD("dusk", 880, stage=EVE), "I walked, and it went away. I tiptoed, and it went away. Maybe it doesn't want a hello from a big camel like me.", who="sandy", beat="low", tag="Sandy: maybe it doesn't want a hello",
      actors=EVE, hide=["milo"], fx=[*LYING(), ("face", 0.02, "sandy", "sad"), LOOK(0.02, 10), LOOK("w:tiptoed,", 14), LOOK("w:Maybe", 18), ("blinkslow", "w:camel", "sandy", 1)],
      words=[("w:walked,", "WENT AWAY", .26, .3, .5, "pill"), ("w:tiptoed,", "WENT AWAY", .26, .44, .5, "pill")]),
    S("dusk", (820, 700, 1300), "Milo flutters down beside her. You know what, Sandy? There was one time it came right up close to you.", beat="low", tag="Milo: one time it came close",
      cam2=(820, 710, 1200), actors=[SA(760), MI(380, 560)], fx=[*LYING(), ("face", 0.02, "sandy", "sad"), ("fly", 0.1, "milo", 380, GND, 1.4), ("hop", "w:know", "milo"), ("face", "w:know", "milo", "happy"), ("hop", "w:close", "milo"), LOOK("w:Sandy?", -6)],
      words=[("w:close", "IT CAME CLOSE!", .3, .26, .5, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Sandy's own idea: be still and let it come
    S("dusk", SCD("dusk", stage=EVE_L), "Under the tree! I was lying down, still as a stone. That's it, Milo! I'll be still, and let it come to me.", who="sandy", beat="solution", tag="Sandy's idea: be still",
      actors=EVE_L, hide=["milo"], fx=[*LYING(), ("face", 0.02, "sandy", "wow"), LOOK(0.02, -4), ("nod", "w:tree!", "sandy"), ("blinkslow", "w:still", "sandy", 1), ("face", "w:That's", "sandy", "happy"), ("nod", "w:me.", "sandy")],
      words=[("w:stone.", "STILL AS A STONE", .26, .3, .46, "pill"), ("w:still,:2", "BE STILL!", .26, .46, .62, "sun")]),
    S("dusk", (900, 700, 1400), "So Sandy doesn't wiggle a toe. Milo doesn't flap a feather. They wait, and wait, while the sky turns pink.", beat="solution", tag="they wait, very still",
      cam2=(920, 710, 1300), actors=EVE_L, props=[BMP("dusk", 1500, s=.6)],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), ("blinkslow", "w:toe.", "sandy", 1), ("to", 0.2, "#{p}bm_w", {"x": 1180, "duration": 9.0, "ease": "sine.inOut"}, "the bump creeps closer"),
          ("to", 0.2, "#{p}bm-in", {"scaleY": .8, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 29}, ""), LOOK("w:wait,", 14)],
      words=[("w:toe.", "NOT A TOE", .26, .26, .5, "pill"), ("w:feather.", "NOT A FEATHER", .26, .4, .46, "pill")]),
    S("dusk", (1100, 790, 900), "Then wiggle, wiggle, pop! Out comes a little lizard, all the way, onto the sand beside her.", beat="solution", tag="out comes a little lizard",
      cam2=(1110, 800, 820), actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1180, s=FS), SPR(1180, s=.6)],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), ("to", 0.2, "#{p}up-in", {"y": 290, "duration": .2, "yoyo": True, "repeat": 5}, "the sand wiggles"), ("fromto", 0.02, "#{p}up-in", {"y": 300}, {"y": 300, "duration": .02}, ""),
          ("to", "w:pop!", "#{p}up-in", {"y": -40, "duration": .6, "ease": "back.out(1.4)"}, "out it comes, all the way"), *POP("w:pop!"), *WIG("w:lizard,", 2.0), FBLINK("w:beside", "upf")],
      words=[("w:pop!", "POP!", .2, .3, .9, "sun"), ("w:lizard,", "A LIZARD!", .2, .46, .6, "pill")]),
    S("dusk", (1180, 800, 760), "It's a sandfish! But a sandfish isn't a fish at all. It's a lizard, a kind called a skink, from the big Sahara desert.", beat="fact", tag="fact: a sandfish is a lizard",
      cam2=(1180, 805, 700), actors=EVE_L, hide=["sandy", "milo"], props=[FISHL(1240, s=.62)],
      fx=[FBLINK(0.6), FNOD("w:sandfish!"), *WIG("w:isn't", 1.4, "sf"), FBLINK("w:skink,"), FNOD("w:Sahara")],
      words=[("w:sandfish!", "SANDFISH!", .3, .26, .6, "sun"), ("w:fish", "NOT A FISH", .3, .4, .46, "pill"), ("w:skink,", "A SKINK!", .7, .26, .6, "sun")]),
    S("dusk", SCD("dusk", stage=EVE_L), "Hello, sandfish. I'm Sandy. I've been wanting to say that all day long!", who="sandy", beat="solution", tag="Sandy: hello, sandfish",
      actors=EVE_L, hide=["milo"], props=[FISHL(1130, s=.45)], fx=[*LYING(), ("face", 0.02, "sandy", "happy"), LOOK(0.02, 10), ("nod", "w:Hello,", "sandy"), FNOD("w:Sandy."), FBLINK("w:day")],
      words=[("w:Hello,", "HELLO!", .26, .3, .8, "sun")]),
    # ------------------------------------------------------------ the facts, as the sandfish shows them
    S("dusk", (1220, 790, 700), "Look how it shines! Its scales are smooth and shiny, and ever so slippery.", beat="fact", tag="fact: smooth, shiny scales",
      cam2=(1230, 795, 640), actors=EVE_L, hide=["sandy", "milo"], props=[FISHL(1240, s=.62)],
      fx=[SHINE(0.2, n=6), FBLINK("w:scales"), *WIG("w:slippery.", 1.2, "sf")],
      words=[("w:smooth", "SMOOTH", .3, .26, .56, "sun"), ("w:shiny,", "SHINY!", .3, .4, .56, "pill")]),
    S("dusk", (1180, 780, 800), "And look at its nose. It's pointed, like a little wedge. Watch! Nose first, it dives right into the sand.", beat="fact", tag="fact: a wedge nose; it dives in nose first",
      cam2=(1200, 790, 720), actors=EVE_L, hide=["sandy", "milo"], props=[FISHL(1240, s=.62), DNFL("dusk", 1240, s=.62)],
      fx=[*HIDE("dn"), FNOD("w:nose."), ("to", "w:pointed,", "#{p}sf-hd", {"rotation": 8, "svgOrigin": "150 -66", "duration": .3, "yoyo": True, "repeat": 3}, "the pointed nose"),
          GONE("w:Nose", "sf"), SHOW("w:Nose", "dn", .02, "it turns nose down"), *DIVE("w:dives", d=.7, sx=-1)],
      words=[("w:wedge.", "A WEDGE NOSE", .3, .26, .5, "sun"), ("w:dives", "NOSE FIRST!", .3, .4, .52, "pill")]),
    S("paper_blue", BC, "Under the sand, it tucks its legs in tight, against its sides. Then it wiggles its whole body, like a wave. That's how it swims!", trans="iris", beat="fact", tag="fact: legs tucked in, it wiggles like a wave",
      props=[BOARD()], fx=[*SWIMW(0.1, 11.0), ("to", 0.1, "#{p}sb-sf", {"x": 760, "duration": 11.0, "ease": "none"}, "the sandfish swims through the sand")],
      words=[("w:tucks", "LEGS TUCKED IN", .3, .26, .42, "pill"), ("w:wave.", "LIKE A WAVE!", .7, .26, .5, "sun")]),
    S("dusk", (1000, 760, 1100), "And then, pop! Back it comes, right up beside Sandy's knee.", trans="iris", beat="solution", tag="pop: back beside Sandy",
      cam2=(1000, 770, 1000), actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1180, s=FS), SPR(1180, s=.6)],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), *RISE("w:pop!"), *POP("w:pop!"), *WIG("w:Back", 1.6), LOOK("w:knee.", 12), FBLINK("w:knee.", "upf")],
      words=[("w:pop!", "POP!", .3, .3, .8, "sun")]),
    S("dusk", (1100, 780, 1100), "A sandfish can feel tiny wiggles in the sand. It can even feel a little beetle, walking by. Tip, tap, tip, tap.", beat="fact", tag="fact: it feels the beetle's tiny steps",
      cam2=(1100, 790, 1000), actors=EVE_L, hide=["sandy", "milo"], props=[UPF("dusk", 1300, s=FS), BEETLE(700), RINGS(760, s=.7, pid="rb")],
      fx=[("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), *BWALK("w:beetle,", 300, 4.5), *THUMP("w:Tip,:1", "rb", "tiny wiggles in the sand"), ("fromto", "w:tip,:2", "#{p}rb-r0,#{p}rb-r1,#{p}rb-r2", {"opacity": 1, "scale": .5, "svgOrigin": "0 0"}, {"opacity": 0, "scale": 1.3, "duration": .7, "stagger": .12}, "more tiny wiggles"),
          ("to", "w:Tip,:1", "#{p}upf-hd", {"rotation": -10, "svgOrigin": "150 -66", "duration": .3}, "the sandfish turns to the beetle"), FBLINK("w:tap.:2", "upf")],
      words=[("w:wiggles", "IT FEELS IT!", .7, .26, .5, "sun"), ("w:Tip,:1", "TIP, TAP!", .7, .4, .5, "pill")]),
    S("dusk", SCD("dusk", stage=EVE_L), "Then my thump, thump, thump must have felt like a big drum! I'm sorry, little one. From now on, I'll come quietly.", who="sandy", beat="solution", tag="Sandy: like a big drum",
      actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1180, s=FS)],
      fx=[*LYING(), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "wow"), LOOK(0.02, 12), ("nod", "w:drum!", "sandy"), ("face", "w:sorry,", "sandy", "happy"), FBLINK("w:sorry,", "upf"), ("nod", "w:quietly.", "sandy")],
      words=[("w:drum!", "BOOM, BOOM!", .26, .3, .56, "pill"), ("w:quietly.", "QUIETLY!", .26, .46, .6, "sun")]),
    S("dusk", MB("dusk", 780, stage=EVE_L), "And when the top of the sand is too hot, our friend swims down under it, where it isn't so hot. Just like I said!", beat="fact", tag="fact: under the sand, out of the heat",
      actors=EVE_L, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:hot,", "milo"), ("flap", "w:swims", "milo", 3), ("lookat", "w:under", "milo", 14), ("hop", "w:said!", "milo")],
      words=[("w:under", "UNDER THE SAND", .22, .3, .44, "sun"), ("w:said!", "COOLER!", .22, .46, .56, "pill")]),
    # ------------------------------------------------------------ a pop-up game, then the rhyme and the tune
    S("dusk", SCD("dusk", stage=EVE_L), "Now I have a game for us. You dive in, and I guess where you're going to pop up!", who="sandy", beat="solution", tag="Sandy: a pop-up game",
      actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1180, s=FS)],
      fx=[*LYING(), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "happy"), ("nod", "w:game", "sandy"), SINK("w:dive", "up", .4, "it dives"), LOOK("w:guess", 6), LOOK("w:up!", -6)],
      words=[("w:game", "A GAME!", .26, .3, .7, "sun"), ("w:pop", "WHERE?", .26, .46, .6, "pill")]),
    S("dusk", (1000, 680, 1500), "Pop! Way over there. Pop! Right by Milo's feet.", beat="solution", tag="pop, pop",
      cam2=(900, 700, 1300), actors=[SA(760), ML(380)], props=[UPF("dusk", 1340, s=.7), UPF("dusk", 520, s=.6, pid="u2"), SPR(1340, s=.7), SPR(520, s=.6, pid="sp2")],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), *PEEK("w:Pop!:1", "up", .3, "pop, way over there"), *POP("w:Pop!:1"), *WIG("w:there.", 1.0), SINK("w:Pop!:2", "up", .2, ""), LOOK("w:Way", -4),
          *PEEK("w:Pop!:2", "u2", .3, "pop by Milo's feet"), *POP("w:Pop!:2", "sp2"), ("hop", "w:feet.", "milo"), *WIG("w:feet.", 1.0, "u2"), LOOK("w:Right", 4)],
      words=[("w:Pop!:1", "POP!", .78, .3, .7, "sun"), ("w:Pop!:2", "POP!", .24, .3, .7, "sun")]),
    S("dusk", SCD("dusk", stage=EVE_L), "And pop! Right in front of Sandy's nose. Peekaboo!", beat="solution", tag="pop: right by Sandy's nose",
      actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1110, s=.7, pid="u3"), SPR(1110, s=.7, pid="sp3")],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), LOOK(0.02, 6), *PEEK("w:pop!", "u3", .3, "pop in front of Sandy's nose"), *POP("w:pop!", "sp3"), ("face", "w:pop!", "sandy", "wow"),
          LOOK("w:nose.", 12), *WIG("w:nose.", 1.2, "u3"), FBLINK("w:Peekaboo!", "u3f"), ("face", "w:Peekaboo!", "sandy", "happy"), ("nod", "w:Peekaboo!", "sandy")],
      words=[("w:pop!", "POP!", .26, .3, .8, "sun"), ("w:Peekaboo!", "PEEKABOO!", .26, .46, .56, "pill")]),
    S("dusk", (980, 690, 1300), RHYME, who="sandy", beat="solution", tag="the sandfish rhyme",
      cam2=(1000, 700, 1200), actors=EVE_L, hide=["milo"], props=[UPF("dusk", 1100, s=FS)],
      fx=[*LYING(), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "happy"), ("nod", "w:Wiggle", "sandy"), *WIG("w:Wiggle", 2.0),
          ("to", "w:Smooth", "#{p}up-in", {"y": 40, "duration": .5}, "it comes up a little more"), FBLINK("w:shiny", "upf"), ("nod", "w:nose!", "sandy"), LOOK("w:here,", -6), LOOK("w:there,", 10), *WIG("w:everywhere!", 1.4)],
      words=[("w:Wiggle", "WIGGLE, WIGGLE!", .2, .26, .44, "pill"), ("w:Pop", "POP UP HERE!", .2, .4, .48, "sun")]),
    S("dusk", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the sandfish tune", cam2=(960, 560, 1760),
      actors=[SA(760), ML(380)], props=[UPF("dusk", 1560, s=FS), UPF("dusk", 1120, s=FS, pid="u2"), UPF("dusk", 1340, s=FS, pid="u3")],
      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), *PEEK(TB(0), "up", .3, "pop"), SINK(TB(2), "up", .2, ""), *PEEK(TB(4), "u2", .3, "pop"), SINK(TB(6), "u2", .2, ""), *PEEK(TB(8), "u3", .3, "pop"), SINK(TB(10), "u3", .2, ""),
          ("to", TB(12), "#{p}up-in", {"y": 60, "duration": .3}, "pop again"), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(10), "milo"), ("hop", TB(14), "milo"),
          ("to", TB(0), "#{p}sandy", {"y": "-=8", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Sandy bobs to the tune"),
          ("word", TB(0), "WIGGLE, WIGGLE!", {"x": 1300, "y": 260, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "POP, POP!", .85, .2, .44, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the bump stays beside her (the callback to the morning)
    S("dusk", (1000, 680, 1500), "When the first stars come out, the sandfish wiggles down under the sand. And its little bump stays right next to Sandy.", trans="iris", beat="ending", tag="the bump stays beside Sandy",
      cam2=(1000, 690, 1400), actors=EVE_L, props=[UPF("dusk", 1200, s=FS), BMP("dusk", 1200, s=FS)],
      fx=[*LYING(), *HIDE("bm"), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "happy"), *WIG(0.3, 2.0),
          SINK("w:wiggles", "up", 1.2, "it wiggles down under the sand"), SHOW("w:bump", "bm", .4, "its bump stays"), ("to", "w:stays", "#{p}bm-in", {"scaleY": .85, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 5}, "the bump breathes softly"), LOOK("w:Sandy.", 14), ("hop", "w:stars", "milo")],
      words=[("w:stars", "FIRST STARS", .3, .24, .5, "pill"), ("w:stays", "A LITTLE BUMP", .7, .36, .46, "sun")]),
    S("dusk", SCD("dusk", stage=EVE_L), "This morning, a bump zipped away from me. Now I know whose bump it is. And it's staying right by my side.", who="sandy", beat="ending", tag="Sandy: now I know whose bump",
      actors=EVE_L, hide=["milo"], props=[BMP("dusk", 1200, s=FS)], fx=[*LYING(), ("face", 0.02, "sandy", "happy"), LOOK(0.02, 12), ("blinkslow", "w:morning,", "sandy", 1), ("nod", "w:know", "sandy"), ("nod", "w:side.", "sandy"),
                                                                     ("to", 0.3, "#{p}bm-in", {"scaleY": .85, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 11}, "the bump breathes softly")],
      words=[("w:whose", "THE SANDFISH!", .26, .3, .52, "sun")]),
    S("dusk", MB("dusk", 760, stage=EVE_L), "Swimming without water. I still think I'll stick to swimming in the sky!", beat="ending", tag="Milo: I'll swim in the sky",
      actors=EVE_L, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Swimming", "milo"), ("flap", "w:stick", "milo", 4), ("hop", "w:sky!", "milo")],
      words=[("w:sky!", "SKY SWIMMING!", .22, .3, .5, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our wiggly day in the desert?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:desert?", "milo")])]
def _mid(question):
    """the cue of the first word of the question's second sentence, with its number when the word is said twice (a "?" comes on there)"""
    ws = question.split(); k = next(i + 1 for i, w in enumerate(ws) if w.endswith("?"))
    key = lambda w: w.strip(".,!?").lower(); n = sum(1 for w in ws[:k + 1] if key(w) == key(ws[k]))
    return f"w:{ws[k]}:{n}" if n > 1 or sum(1 for w in ws if key(w) == key(ws[k])) > 1 else f"w:{ws[k]}"


for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("dusk", (1150, 700, 1100), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=EVE_L, hide=["sandy", "milo"],
                  props=[FISHL(1330, s=.72)], fx=[FBLINK(0.6), ("to", 0.3, "#{p}sf_w", {"x": "-=240", "duration": 2.2, "ease": "sine.inOut"}, "the sandfish creeps along"), *WIG(0.3, 2.2, "sf"), FNOD(2.8), FBLINK(4.2),
                                                   ("to", 4.6, "#{p}sf_w", {"x": "+=160", "duration": 1.8, "ease": "sine.inOut"}, "and back a little"), *WIG(4.6, 1.8, "sf"), FNOD(6.8), ("signs", f"w:{last}", options, correct, "wait:2.0")], words=[(_mid(question), "?", .2, .52, 1.4, "sun")]))
    tag = f"quiz {n}: {options[correct].lower()}"; w0 = f"w:{line.split()[0]}"
    if options[correct] == "WIGGLE":
        QUIZ.append(S("paper_blue", BC, line, beat="quiz", part=0, tag=tag, props=[BOARD()],
                      fx=[*SWIMW(0.1, 5.0), ("to", 0.1, "#{p}sb-sf", {"x": 500, "duration": 5.0, "ease": "none"}, "the sandfish swims through the sand")], words=[(w0, word, .3, .26, .6, "sun")]))
    elif options[correct] == "STILL":
        QUIZ.append(S("cactusspot", (840, 760, 1000), line, beat="quiz", part=0, tag=tag, cam2=(860, 780, 900), actors=[SA(760)], props=[TREE(400), UPF("cactusspot", 960)],
                      fx=[*LYING(), ("face", 0.02, "sandy", "happy"), *PEEK(0.4), ("blinkslow", 1.2, "sandy", 1), FBLINK(2.0, "upf")], words=[(w0, word, .76, .22, .7, "sun")]))
    elif options[correct] == "UNDER":
        QUIZ.append(S("hotdunes", (1000, 760, 1200), line, beat="quiz", part=0, tag=tag, cam2=(1000, 770, 1100), actors=HOT, hide=["sandy", "milo"], props=[DNF("hotdunes", 900, s=.6), BMP("hotdunes", 1200, s=.6)],
                      fx=[*HIDE("bm"), *DIVE(0.3), SHOW(1.0, "bm", .1, "a bump goes along"), *ZIP(1.0, 300, 2.5)], words=[(w0, word, .3, .3, .7, "sun")]))
    else:                                    # LIZARD, SHINY: the sandfish close
        QUIZ.append(S("dusk", (1220, 790, 700), line, beat="quiz", part=0, tag=tag, cam2=(1230, 795, 640), actors=EVE_L, hide=["sandy", "milo"], props=[FISHL(1240, s=.62)],
                      fx=[SHINE(0.2, n=4), FBLINK(1.0), FNOD(2.0)], words=[(w0, word, .3, .26, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("dusk", WIDE, "What a wiggly, popping, patient day. Thank you, Sandy, for being still enough to make a brand new friend.", beat="ending", tag="goodbye friends",
      cam2=(1000, 560, 1760), actors=EVE_L, props=[UPF("dusk", 1200, s=FS)],
      fx=[*LYING(), ("fromto", 0.02, "#{p}up-in", {"y": 60}, {"y": 60, "duration": .02}, ""), ("face", 0.02, "sandy", "happy"), *WIG(0.4, 3.0), ("hop", "w:Thank", "milo"), ("nod", "w:friend.", "sandy"), FBLINK("w:brand", "upf")],
      words=[("w:Thank", "THANK YOU, SANDY!", .62, .22, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the sandfish bursting nose up out of a golden dune, sand flying; 1 word, none of the title's words
THUMBS = {
    "za_ep71": {"place": "sandflat", "cam": (960, 540, 1920), "actors": [],
                "props": [(A.thumb_fish, 1200, 900, 1.6)],
                "words": [("POP!", 470, 330, 230, "sun", -6)]},
}
