"""za_ep49 - Milo's Zoo Adventures: "Who Climbs Out of the Sea with Long Tusks?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub and a walrus (new drawing, no voice: it hooks its tusks, comes up, pulls itself out, wiggles its whiskers).
Two long white tusks hook over the edge of the ice near Poppy, and Poppy and Milo want to know whose they are. Every time they come close,
the tusks slide back down into the water. Guess 1 (Poppy's): icicles? Icicles hang from the wall of ice and stay in one place; the tusks move.
Guess 2 (Milo's): two sticks floating by? Sticks are brown and float flat; the tusks are white and hooked. Guess 3: two white feathers? A
feather is soft and light and the wind blows it away; the tusks are hard and strong. Low moment: Poppy a little sad ("maybe I will never know";
never crying; Milo stays). Then Poppy's OWN idea: she will not go close; she lies down far from the edge, very still, and waits. The tusks
hook over the ice again, up comes a whiskery head, and, heave-ho, a walrus pulls itself out onto the ice with its tusks. Three fact boards
with questions; in the evening the walrus rests on the ice near Poppy; Poppy SAYS the rhyme, the tune is played on instruments. Nobody is hurt,
lost, crying or trapped: the walrus is never chased, touched or cornered (it comes up when Poppy is still and far away), the tusks never point
at anybody, and the copy-me moves are on the spot (hook your fingers and pull, wiggle your fingers like whiskers, keep still).
Changed from the premise: the third guess is two white feathers, not fish bones (a gentler picture for ages 2-6); the tusks "slide back down
behind the edge of the ice" into the water.

FACTS, read at the source on Dec 11 2026, about 9:20-9:25 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [PBS]  PBS Nature, Walrus Fact Sheet (pbs.org/wnet/nature/blog/walrus-fact-sheet; loaded live):
        "Walruses use their tusks for defense, dominance displays, and to help haul themselves out of the water."
        "walruses use their tusks to pull themselves up onto the sea ice"   "Using their sensitive vibrissae (whiskers) to locate prey"
        "Both males and females have tusks — elongated canine teeth that can grow up to 3 feet long."
        "Walruses live throughout the Arctic Ocean and sub-Arctic seas."   "wrinkled, pink-brown skin"
        "depend heavily on platforms of sea ice for resting"   "Walruses are highly social and spend much of their time in large herds"
 [NG]   National Geographic, Walrus (nationalgeographic.com/animals/mammals/facts/walrus; the reader's stored copy of Dec 11 2026):
        "They use them to haul their enormous bodies out of frigid waters, thus their "tooth-walking" label"
        "walruses use their extremely sensitive whiskers, called mustacial vibrissae, as detection devices."
        "Their tusks, which are found on both males and females, can extend to about three feet"   "wrinkled brown and pink hides ... long white tusks"
 [NGK]  National Geographic Kids, Walrus (kids.nationalgeographic.com/animals/mammals/walrus; the reader's stored copy of Dec 1 2026):
        "They use them to pull their enormous bodies out of frigid waters, and seem to walk on their tusks."
        "Their whiskers are very sensitive and help the walruses find their favorite meals"
        "Tusks are found on both males and females and keep growing throughout their lives."   "the cold Arctic water"
 [SW]   SeaWorld, Walrus facts (seaworld.org/animals/facts/mammals/walrus; loaded live): "aiding in hauling out on ice and rocky shores"
        "To locate food, walruses use their vibrissae (whiskers)."   "both males and females possess large tusks"
        "A walrus has about 400 to 700 vibrissae on its snout."
 [WWF]  WWF-Canada, Ten wildest facts about walrus (wwf.ca/stories/ten-facts-about-walrus; loaded live): "to help haul themselves out of the water and
        onto sea ice"   "search the bottom with their highly sensitive whiskers or vibrissae"   "They use the sea ice as a platform for resting."
 [OC]   Ocean Conservancy, 10 Things to Know About the Walrus (loaded live): "walruses sometimes use their tusks to haul themselves onto ice"
        "Walruses are able to locate buried food thanks to the 400-700 stiff bristles, or vibrissae, which grow on their muzzles."
 Said as facts in the film (three fact boards, questions, recap): a walrus uses its long tusks to pull itself out of the water, up onto the
 ice [PBS, NG, NGK, SW, WWF, OC]; a walrus finds its food with its whiskers [PBS, NG, NGK, SW, WWF, OC]; girl walruses and boy walruses both
 have tusks [PBS, NG, NGK, SW]. Shown and said by Milo: the walrus rests on the ice [PBS, WWF].
 NOT said as facts: what the food is (clams are drawn on the whisker board as shells on the sea floor: [NGK] "favorite meals" go on to clams,
 per the reader; the film says only "food"), how long tusks get, that tusks are teeth, defense or fighting, how many whiskers, herds, where
 exactly walruses live. That the tusks "slide back" when someone comes close and that the walrus comes up when Poppy is still is the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"], bear_belly
import art_za_ep13 as A13         # think_bulb
import art_zc_ep13 as C13         # water_front, splash
import art_za_ep34 as A34         # iceedge, iceedge_eve
import art_za_ep42 as A42         # icewall, icicles, stick
import art_za_ep49 as A           # the walrus, the ice lip, the hooked tusks, feather, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

GND, IS, GA = 858, A34.ICE_SEA, 930          # the top of the ice shelf, its water line (905), the snowy shore of "arctic"
ICEP = {"iceedge", "icewall", "arctic", "iceedge_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Poppy's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46, za_ep48)."""
    if place not in ICEP: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    hid = set(kw.get("hide") or ())
    fys = [a[3] for a in acts if a[0] == "poppy" and "poppy" not in hid]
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
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7). Feet above the caption band first (za_ep46)."""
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


EP = {"id": "za_ep49", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Climbs Out of the Sea with Long Tusks?", "thumb_text": "HEAVE-HO!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who climbs out of the sea with long tusks? Two long, white tusks hook over the edge of the ice near Poppy, and Poppy the polar "
                      "bear cub wants to know whose they are. Are they icicles? Two sticks? Two white feathers? Every time Poppy and Milo come "
                      "close, the tusks slide back down into the water! Then Poppy has her very own idea. A gentle Arctic adventure for ages 2-6 "
                      "about keeping still and waiting, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a walrus uses its long tusks to pull itself out of the water onto the ice, that a walrus finds its food "
                      "with its whiskers, and that girl walruses and boy walruses both have tusks.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPBS Nature (walrus fact sheet); National Geographic (walrus); National Geographic Kids (walrus); "
                      "SeaWorld (walrus facts); WWF-Canada (ten facts about walrus); Ocean Conservancy (10 things to know about the walrus)."),
      "tags": ["walrus", "walrus for kids", "walrus cartoon", "walrus tusks", "walrus whiskers", "polar bear cub", "polar bear for kids",
               "arctic animals for kids", "sea animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

PB = lambda x, y=GND, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GND + 60, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping still
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "iceedge": [PB(330), MI(560, 470)],
    "icewall": [PB(840), MI(1240, 560)],
    "arctic": [PB(620, GA), MI(1000, 520)],
    "iceedge_eve": [PL(260), MI(140, 560)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=840, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LX = 900                                   # the middle of the ice lip, at the edge of the shelf
LT = GND + 10 - A.LIP_H                    # the top of the lip (638)
LIP = lambda: prop("lip", A.icelip, LX, GND + 10, 1.0)
HOOK = lambda: prop("hk", A.hooks, LX, LT, 1.0)                         # the tusks hooked over the lip (drawn after the lip)
WUP = lambda: prop("wup", A.walup, LX - 40, LT, 1.0)                    # the walrus rising behind the lip (cut off at the lip top)
WAL = lambda x=700, s=.62, look=0: prop("wal", lambda q: A.walrus(q, look), x, GND + 6, s)     # the walrus out on the ice
WATER = lambda: prop("wf", C13.water_front, 2580, IS, 1.0)
SPLASH = lambda x=LX + 200, y=LT + 10, s=.5: prop("sp", C13.splash, x, y, s, True)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
ICI = lambda x=590, y=372, s=1.0: prop("ici", A42.icicles, x, y, s)
STK = lambda pid, x, y=IS + 4, s=.8: prop(pid, A42.stick, x, y, s)
FEA = lambda pid, x, y, s=.9: prop(pid, A.feather, x, y, s)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)

def HK_AT(y=0, o=1): return [("fromto", 0.02, "#{p}hk-in", {"y": y, "opacity": o}, {"y": y, "opacity": o, "duration": .05}, "")]
def HK_SLIP(at): return [("to", at, "#{p}hk-in", {"y": -60, "opacity": 0, "duration": .55, "ease": "sine.in"}, "the tusks slide back over the edge, down into the water")]
def HK_BACK(at, d=1.0): return [("to", at, "#{p}hk-in", {"y": 0, "opacity": 1, "duration": d, "ease": "sine.out"}, "the tusks hook over the edge of the ice")]
def HK_WIG(at, n=3): return [("to", at, "#{p}hk-in", {"y": -12, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the tusks wiggle on the ice")]
def SPL(at, n=2): return [("fromto", at, "#{p}sp_w", {"opacity": 0}, {"opacity": 1, "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "a little splash")]
def UP_AT(y): return [("fromto", 0.02, "#{p}wup-in", {"y": y}, {"y": y, "duration": .05}, "")]
def UP(at, y=0, d=2.4, what="up comes a whiskery head"): return [("to", at, "#{p}wup-in", {"y": y, "duration": d, "ease": "sine.out"}, what)]
def UBOB(at, n=2): return [("to", at, "#{p}wup-bob", {"y": -16, "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the head bobs")]
def WAL_AT(o): return [("fromto", 0.02, "#{p}wal_w", {"opacity": o}, {"opacity": o, "duration": .05}, "")]
def HEAVE(at, dx=220, dy=-300):
    """the walrus pulls itself over the lip and slides down onto the ice in front: the rising one goes, the one on the ice comes over the top"""
    return [("to", at, "#{p}wup-in", {"y": 70, "duration": .4, "ease": "power1.out"}, "the walrus pulls with its tusks, heave-ho!"),
            ("to", at, "#{p}wup_w", {"opacity": 0, "duration": .2, "delay": .4}, ""),
            ("fromto", at, "#{p}wal-in", {"x": dx, "y": dy}, {"x": 0, "y": 0, "duration": 1.1, "delay": .4, "ease": "power1.inOut"}, "and slides down onto the ice"),
            ("to", at, "#{p}wal_w", {"opacity": 1, "duration": .2, "delay": .4}, "")]
def WIG(at, n=3, who="wal"): return [("to", at, "#{p}%s-whisk" % who, {"y": -8, "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, "the whiskers wiggle")]
def NOD(at, n=1, who="wal"): return [("to", at, "#{p}%s-head" % who, {"rotation": 8, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 2 * n - 1}, "the walrus nods")]
def DRIP(at, n=3): return [("fromto", at, "#{p}ici-d", {"y": 0, "opacity": 1}, {"y": 330, "opacity": 0, "duration": .7, "ease": "power1.in", "repeat": n - 1, "repeatDelay": .25}, "a drop falls from the icicle")]
def BLOW(at, pid, dx=700, dy=-260, d=2.6):
    return [("to", at, "#{p}%s_w" % pid, {"x": f"+={dx}", "y": f"+={dy}", "rotation": 40, "duration": d, "ease": "sine.in"}, "the wind blows the feather away")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep48's (za_ep33's, checked by listen.py there; score_za_ep49 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # two long tusks, so white and strong (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # heave-ho, up on the ice (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Two long tusks, so white and so strong! Hook them on the ice, and pull along! Heave-ho, heave-ho, up on the ice! A walrus friend is oh, so nice!"

EDGE = [PB(330), MI(560, 470)]
NEAR = [PB(560), MI(380, 560)]
WALL = [PB(840), MI(1240, 600)]
SHORE = [PB(620, GA), MI(1000, 560)]
WAIT = [PL(260), MI(400, 560)]
MEET = [PB(250), MI(130, 500)]
EVE = [PL(240), MI(470, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: two long tusks hooked over the edge of the ice
    S("iceedge", (820, 640, 1200), "Who climbs out of the sea, with long tusks? Look! Two long, white tusks, hooked on the ice! Whose are they?", beat="hook", tag="hook: the hooked tusks",
      cam2=(760, 650, 1500), actors=[PB(420), MI(560, 470)], hide=["milo"], props=[WATER(), LIP(), HOOK()],
      fx=HK_AT() + [("face", 0.02, "poppy", "wow"), LOOK(0.3, 6), LOOK("w:Look!", -4), ("hop", "w:Look!", "poppy"), LOOK("w:Whose", 6)] + HK_WIG(0.4, 2) + HK_WIG("w:hooked", 3),
      words=[("w:long", "WHO?", .62, .22, .9, "sun"), ("w:hooked", "HOOKED ON THE ICE!", .62, .36, .46, "pill")]),
    S("iceedge", (900, 600, 1100), "Are the tusks long, or short?", q=True, beat="hook", tag="question: long or short", pause=3.2,
      cam2=(880, 620, 1400), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), LIP(), HOOK()],
      fx=HK_AT() + [("signs", "w:long,", ["LONG", "SHORT"], 0, "wait:1.8")] + HK_WIG(0.2, 2) + HK_WIG("wait:0.6", 3)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to know whose they are
    S("iceedge", (900, 600, 1800), "Hello, I'm Milo! This is Poppy, the polar bear cub. And those are two long tusks, hooked on the edge of the ice.", trans="cut", beat="goal", tag="Poppy and the tusks",
      cam2=(900, 620, 1640), actors=EDGE, props=[WATER(), LIP(), HOOK()],
      fx=HK_AT() + [("hop", "w:Milo!", "milo"), ("nod", "w:Poppy,", "poppy"), ("fly", "w:This", "milo", 1560, 600, 1.8), LOOK("w:tusks,", 6)] + HK_WIG("w:those", 3),
      words=[("w:Poppy,", "POPPY", .3, .4, .6, "pill"), ("w:tusks,", "TWO TUSKS!", .72, .26, .56, "sun")]),
    S("iceedge", PC("iceedge", 860, stage=EDGE), "What are they? Whose are they? I want to find out!", who="poppy", beat="goal", tag="Poppy: I want to find out",
      actors=EDGE, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Whose", 6), ("face", "w:want", "poppy", "happy"), ("hop", "w:find", "poppy")],
      words=[("w:Whose", "WHOSE?", .3, .22, .8, "sun"), ("w:find", "LET'S FIND OUT!", .3, .38, .5, "pill")]),
    S("iceedge", (820, 640, 1500), "Poppy and Milo tiptoe closer. But, splash! The tusks slide back, down into the water. Gone!", beat="goal", tag="splash: the tusks slide away",
      cam2=(860, 650, 1400), actors=EDGE, props=[WATER(), LIP(), HOOK(), SPLASH()],
      fx=HK_AT() + [("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 80, 2.0), ("fly", 0.3, "milo", 560, 520, 2.6), ("face", "w:splash!", "poppy", "wow")] + HK_SLIP("w:splash!") + SPL("w:splash!"),
      words=[("w:closer.", "CLOSER...", .74, .22, .56, "pill"), ("w:Gone!", "GONE!", .74, .34, .8, "sun")]),
    S("iceedge", (700, 640, 1300), "Can you hook your fingers, like two tusks? Heave-ho! Now pull, and pull!", q=True, beat="goal", tag="copy me: hook and pull", pause=3.0,
      cam2=(700, 650, 1500), actors=NEAR, props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:hook", "milo"), ("nod", "w:pull,", "poppy"), ("hop", "w:Heave-ho!", "poppy"), ("hop", "wait:0.6", "milo"), ("hop", "wait:1.6", "poppy")],
      words=[("w:pull,", "PULL!", .78, .24, .8, "sun"), ("wait:0.4", "YOUR TURN!", .78, .38, .56, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Poppy's guess): icicles? Icicles hang from the wall and stay in one place
    S("icewall", (1000, 560, 1800), "Maybe they are icicles! Poppy knows icicles. They hang from the big wall of ice, long, and white.", trans="cut", beat="obstacle1", tag="icicles?",
      cam2=(900, 560, 1560), actors=[PB(1180), MI(1500, 640)], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", -330, 3.2), ("fly", 0.4, "milo", 1500, 600, 2.4), LOOK("w:They", -12)] + DRIP("w:hang", 2),
      words=[("w:icicles!", "ICICLES?", .6, .24, .66, "sun"), ("w:white.", "LONG AND WHITE", .6, .38, .48, "pill")]),
    S("icewall", (700, 650, 1100), "But an icicle stays in one place. It never moves. Drip, drip, drip!", beat="obstacle1", tag="icicles stay in one place",
      cam2=(680, 640, 1000), actors=WALL, hide=["milo"], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -14), ("nod", "w:stays", "poppy"),
          ("to", "w:never", "#{p}ici", {"scaleY": 1.08, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the icicles pulse")] + DRIP("w:Drip,", 3),
      words=[("w:stays", "IT STAYS!", .72, .2, .66, "sun"), ("w:Drip,", "DRIP, DRIP!", .74, .32, .5, "pill")]),
    S("iceedge", (900, 620, 1200), "And the tusks? They move! There they are again. Wiggle, wiggle. They are not icicles.", beat="obstacle1", tag="the tusks move",
      cam2=(880, 630, 1080), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), LIP(), HOOK()],
      fx=HK_AT(-60, 0) + HK_BACK("w:move!") + HK_WIG("w:Wiggle,", 3),
      words=[("w:move!", "THEY MOVE!", .26, .26, .6, "sun"), ("w:not", "NOT ICICLES!", .26, .4, .5, "pill")]),
    S("icewall", (780, 560, 1300), "Does an icicle move, or stay in one place?", q=True, beat="obstacle1", tag="question: move or stay", pause=3.2,
      cam2=(780, 560, 1590), actors=WALL, hide=["milo"], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -12), ("signs", "w:move,", ["MOVE", "STAY"], 1, "wait:1.8")] + DRIP("wait:0.4", 2)),
    # ------------------------------------------------------------ OBSTACLE 2 (Milo's guess): two sticks floating by? Brown and flat
    S("iceedge", WIDE, "Maybe they are sticks, floating in the sea! Look, here come two sticks.", trans="cut", beat="obstacle2", tag="two sticks?",
      cam2=(1100, 600, 1700), actors=[PB(330), MI(560, 480)], props=[WATER(), LIP(), STK("s1", 2100), STK("s2", 2300, IS + 30)],
      fx=[("face", 0.02, "poppy", "happy"), ("to", 0.2, "#{p}s1_w", {"x": "-=640", "duration": 4.4, "ease": "sine.out"}, "two sticks float by"),
          ("to", 0.4, "#{p}s2_w", {"x": "-=620", "duration": 4.4, "ease": "sine.out"}, ""), LOOK("w:Look,", 8), ("fly", "w:Look,", "milo", 1400, 480, 2.0)],
      words=[("w:sticks,", "STICKS?", .36, .3, .7, "sun")]),
    S("iceedge", (1560, 760, 1100), "But a stick is brown. And it floats flat, on top of the water. The tusks are white!", beat="obstacle2", tag="brown and flat",
      cam2=(1580, 750, 1000), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), STK("s1", 1460), STK("s2", 1680, IS + 30)],
      fx=[("to", "w:brown.", "#{p}s1", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the stick pulses"),
          ("to", "w:flat,", "#{p}s1,#{p}s2", {"y": -10, "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the sticks bob flat on the water")],
      words=[("w:brown.", "BROWN", .3, .3, .7, "pill"), ("w:flat,", "FLAT", .3, .44, .7, "pill"), ("w:white!", "TUSKS ARE WHITE!", .62, .24, .46, "sun")]),
    S("iceedge", (820, 640, 1500), "Milo flies over the ice, to look at the tusks. But, splash! They slide down, into the water again.", beat="obstacle2", tag="Milo flies close: gone again",
      cam2=(860, 650, 1400), actors=[PB(330), MI(420, 560)], props=[WATER(), LIP(), HOOK(), SPLASH()],
      fx=HK_AT() + [("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 640, 480, 2.4), ("face", "w:splash!", "poppy", "wow"), ("face", "w:splash!", "milo", "wow"), ("fly", "w:again.", "milo", 520, 480, 1.2)]
         + HK_SLIP("w:splash!") + SPL("w:splash!"),
      words=[("w:splash!", "SPLASH!", .76, .24, .7, "sun"), ("w:again.", "GONE AGAIN!", .76, .38, .52, "pill")]),
    S("iceedge", (1560, 760, 1000), "What color is a stick? Brown, or white?", q=True, beat="obstacle2", tag="question: brown or white", pause=3.2,
      cam2=(1560, 760, 1300), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), STK("s1", 1560)],
      fx=[("signs", "w:Brown,", ["BROWN", "WHITE"], 0, "wait:1.8"), ("to", "w:stick?", "#{p}s1", {"y": -10, "duration": .4, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the stick bobs")]),
    # ------------------------------------------------------------ OBSTACLE 3: two white feathers? Soft and light; the wind blows them away
    S("iceedge", (760, 600, 1500), "Then, two white feathers come down on the ice. Maybe the tusks are feathers!", trans="cut", beat="obstacle3", tag="two feathers?",
      cam2=(760, 610, 1400), actors=EDGE, props=[WATER(), LIP(), FEA("f1", 800, LT - 8), FEA("f2", 990, LT - 4, .8)],
      fx=[("face", 0.02, "poppy", "happy"), ("fromto", 0.2, "#{p}f1", {"y": -420, "rotation": -30}, {"y": 0, "rotation": 0, "duration": 3.0, "ease": "sine.out"}, "a feather floats down"),
          ("fromto", 0.5, "#{p}f2", {"y": -460, "rotation": 30}, {"y": 0, "rotation": 0, "duration": 3.0, "ease": "sine.out"}, "and another"),
          LOOK("w:ice.", 10), ("face", "w:feathers!", "poppy", "wow"), ("fly", "w:Maybe", "milo", 1300, 520, 1.4)],
      words=[("w:feathers", "FEATHERS?", .66, .24, .66, "sun")]),
    S("iceedge", (900, 600, 1100), "A feather is soft, and light. Whoosh! The wind blows the feathers away. But the tusks are hard, and strong.", beat="obstacle3", tag="soft and light",
      cam2=(920, 590, 1000), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), LIP(), FEA("f1", 800, LT - 8), FEA("f2", 990, LT - 4, .8)],
      fx=[("to", "w:soft,", "#{p}f1", {"rotation": 8, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the feather wobbles")]
         + BLOW("w:Whoosh!", "f1", 700, -300) + BLOW("w:wind", "f2", 640, -340),
      words=[("w:light.", "SOFT AND LIGHT", .5, .24, .5, "pill"), ("w:Whoosh!", "WHOOSH!", .5, .36, .7, "sun"), ("w:strong.", "HARD AND STRONG!", .5, .48, .5, "pill")]),
    S("iceedge", (820, 640, 1500), "And the tusks hook on the ice again. Poppy hurries closer. Pat, pat, pat! Splash! Gone again.", beat="obstacle3", tag="Poppy hurries: gone again",
      cam2=(860, 650, 1400), actors=EDGE, hide=["milo"], props=[WATER(), LIP(), HOOK(), SPLASH()],
      fx=HK_AT(-60, 0) + HK_BACK("w:tusks", 1.0) + [("face", 0.02, "poppy", "happy"), ("walk", "w:hurries", "poppy", 80, 1.6), ("face", "w:Splash!", "poppy", "wow")] + HK_SLIP("w:Splash!") + SPL("w:Splash!"),
      words=[("w:Pat,", "PAT, PAT, PAT!", .74, .22, .5, "pill"), ("w:Gone", "GONE AGAIN!", .74, .34, .56, "sun")]),
    S("iceedge", (900, 560, 1000), "Is a feather hard, or soft?", q=True, beat="obstacle3", tag="question: hard or soft", pause=3.2,
      cam2=(900, 560, 1300), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), LIP(), FEA("f1", 900, LT - 70, 1.2)],
      fx=[("signs", "w:hard,", ["HARD", "SOFT"], 1, "wait:1.8"), ("to", "w:feather", "#{p}f1", {"rotation": 10, "transformOrigin": "50% 50%", "duration": .35, "yoyo": True, "repeat": 9}, "the feather rocks")]),
    # ------------------------------------------------------------ LOW MOMENT: Poppy a little sad (gentle: nobody cries, Milo stays)
    S("arctic", (900, 620, 1500), "Not icicles. Not sticks. Not feathers. And every time, the tusks slide away. Poppy feels a little sad.", trans="cut", beat="low", tag="Poppy a little sad",
      cam2=(860, 640, 1320), actors=[PB(620, GA), MI(1000, 620)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Not", 6), LOOK("w:every", -2), ("fly", "w:every", "milo", 960, 620, 1.6), LOOK("w:sad.", 12)],
      words=[("w:icicles.", "NOT ICICLES", .87, .2, .4, "pill"), ("w:sticks.", "NOT STICKS", .87, .3, .4, "pill"), ("w:feathers.", "NOT FEATHERS", .87, .4, .4, "pill")]),
    S("arctic", PC("arctic", 800, stage=SHORE), "Maybe I will never know whose they are.", who="poppy", beat="low", tag="Poppy: maybe never",
      actors=SHORE, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .14, .62, .36, "pill")]),
    S("arctic", (840, 680, 1200), "It's okay, Poppy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(840, 690, 1100), actors=[PB(620, GA), MI(1040, 640)],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 1040, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "poppy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .87, .6, .44, "sun"), ("w:think,", "LET'S THINK!", .87, .7, .4, "pill")]),
    S("arctic", (780, 700, 1200), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(780, 690, 1500), actors=SHORE, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: do not go close; lie far from the edge, very still, and wait
    S("arctic", PC("arctic", 980, -200, 20, stage=SHORE), "I know! Every time we come close, they slide away. So I will stay far from the edge, very still, and wait!", who="poppy", beat="solution", tag="Poppy's idea: far away and still",
      actors=SHORE, hide=["milo"], props=[BULB(960, 640)],
      fx=[("face", 0.02, "poppy", "wow"), ("show", "w:know!", "bulb"), LOOK("w:close,", 6), ("face", "w:So", "poppy", "happy"), ("nod", "w:far", "poppy"), ("hop", "w:wait!", "poppy")],
      words=[("w:far", "FAR AWAY", .24, .2, .56, "pill"), ("w:still,", "VERY STILL!", .24, .34, .5, "sun")]),
    S("iceedge", WIDE, "So Poppy lies down, far from the edge of the ice. She keeps very, very still. And she waits, and waits.", trans="cut", beat="solution", tag="Poppy lies still and waits",
      cam2=(900, 600, 1700), actors=WAIT, props=[WATER(), LIP()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 520, 640, 1.8), LOOK("w:waits,", 4), ("nod", "w:still.", "poppy")],
      words=[("w:still.", "VERY STILL...", .62, .22, .6, "pill"), ("w:waits,", "WAIT...", .62, .36, .7, "sun")]),
    S("iceedge", (520, 680, 1200), "Can you keep still, and wait, like Poppy? Quiet as snow. Don't move!", q=True, beat="solution", tag="copy me: keep still and wait", pause=3.0,
      cam2=(560, 670, 1480), actors=[PL(260), MI(420, 660)], props=[WATER(), LIP()],
      fx=[("face", 0.02, "poppy", "happy"), ("face", "w:Quiet", "milo", "wow"), ("nod", "w:Quiet", "poppy"), ("hop", "wait:2.0", "milo")],
      words=[("w:Quiet", "QUIET...", .78, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .78, .4, .6, "pill")]),
    S("iceedge", (880, 620, 1300), "And there! The two long tusks hook on the ice. Then, up comes a big, whiskery head!", beat="solution", tag="the tusks, then a whiskery head",
      cam2=(900, 560, 1400), actors=WAIT, hide=["milo", "poppy"], props=[WATER(), WUP(), LIP(), HOOK()],
      fx=HK_AT(-60, 0) + UP_AT(A.UP_GONE) + HK_BACK("w:there!", 1.0) + HK_WIG("w:hook", 2)
         + [("to", "w:up", "#{p}hk-in", {"opacity": 0, "duration": .4}, "")] + UP("w:up", 60, 2.4) + UBOB("w:head!", 2),
      words=[("w:there!", "THERE!", .26, .26, .8, "sun"), ("w:head!", "WHISKERS!", .26, .4, .6, "pill")]),
    S("iceedge", (800, 540, 1700), "It hooks its tusks on the ice, and pulls. Heave-ho! Up it climbs, out of the sea. It is a walrus!", beat="solution", tag="heave-ho: a walrus",
      cam2=(760, 620, 1600), actors=WAIT, hide=["milo"], props=[WATER(), WUP(), LIP(), WAL(880, .62)],
      fx=UP_AT(110) + WAL_AT(0) + [("face", 0.02, "poppy", "happy"), ("face", "w:walrus!", "poppy", "wow")] + UBOB("w:hooks", 1) + HEAVE("w:Heave-ho!") + NOD("w:walrus!", 2) + WIG("w:walrus!", 3),
      words=[("w:Heave-ho!", "HEAVE-HO!", .36, .24, .7, "sun"), ("w:walrus!", "A WALRUS!", .36, .38, .6, "pill")]),
    S("iceedge", (520, 640, 1300), "Hello, walrus! The long tusks are yours!", who="poppy", beat="solution", tag="Poppy: hello, walrus",
      cam2=(540, 650, 1200), actors=MEET, hide=["milo"], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hello,", "poppy"), LOOK("w:tusks", 6), ("hop", "w:yours!", "poppy")] + NOD("w:Hello,", 1) + WIG("w:yours!", 2),
      words=[("w:Hello,", "HELLO!", .3, .22, .7, "sun"), ("w:yours!", "YOURS!", .3, .36, .6, "pill")]),
    S("iceedge", (600, 640, 1300), "Who climbed out of the sea? A walrus, or a fish?", q=True, beat="solution", tag="question: walrus or fish", pause=3.2,
      cam2=(600, 640, 1600), actors=MEET, hide=["milo"], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:walrus,", ["WALRUS", "FISH"], 0, "wait:1.8"), ("hop", "wait:1.4", "poppy")] + NOD("wait:0.6", 2)),
    S("iceedge", MC("iceedge", 860, stage=[PB(250), MI(330, 520)]), "Now the walrus rests on the ice. And look, Poppy! It has lots and lots of whiskers!", beat="solution", tag="Milo: it rests, whiskers",
      actors=[PB(250), MI(330, 520)], hide=["poppy"], props=[WATER()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:rests", "milo"), ("face", "w:whiskers!", "milo", "wow"), ("hop", "w:whiskers!", "milo")],
      words=[("w:rests", "IT RESTS", .74, .26, .6, "pill"), ("w:whiskers!", "WHISKERS!", .74, .4, .66, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1700), "A walrus uses its long tusks to pull itself out of the water. Heave-ho! Up onto the ice!", trans="cut", beat="fact", tag="fact: tusks pull it out",
      cam2=(960, 550, 1560), props=[prop("pb", A.pullboard, 960, 560, 1.15)],
      fx=[("to", "w:tusks", "#{p}pb-wal", {"y": -14, "duration": .3, "yoyo": True, "repeat": 3}, "the walrus pulls"),
          ("to", "w:pull", "#{p}pb-arrow", {"y": -24, "duration": .35, "yoyo": True, "repeat": 3}, "the arrow points up"),
          ("to", "w:Heave-ho!", "#{p}pb-wal", {"x": 40, "y": -40, "duration": .6, "ease": "power1.out"}, "the walrus pulls itself up")],
      words=[("w:pull", "PULL!", .26, .22, .7, "sun"), ("w:Heave-ho!", "HEAVE-HO!", .66, .2, .56, "pill")]),
    S("paper_blue", (960, 600, 1500), "What does a walrus use, to pull itself out? Its tusks, or its tail?", q=True, beat="fact", tag="question: tusks or tail", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("pb", A.pullboard, 960, 660, .8)],
      fx=[("signs", "w:tusks,", ["TUSKS", "TAIL"], 0, "wait:1.8"), ("to", "w:pull", "#{p}pb-wal", {"y": -12, "duration": .35, "yoyo": True, "repeat": 11}, "the walrus pulls")]),
    S("paper", (960, 540, 1700), "A walrus finds its food with its whiskers. It feels on the sea floor. Wiggle, wiggle!", beat="fact", tag="fact: whiskers find food",
      cam2=(960, 550, 1560), props=[prop("wb", A.whiskboard, 960, 560, 1.15)],
      fx=[("to", "w:whiskers.", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 7}, "the whiskers wiggle"),
          ("to", "w:floor.", "#{p}wb-c0,#{p}wb-c1,#{p}wb-c2", {"y": -14, "duration": .25, "yoyo": True, "repeat": 1, "stagger": .2}, "the shells on the sea floor bounce"),
          ("to", "w:Wiggle,", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 9}, "")],
      words=[("w:whiskers.", "WHISKERS!", .3, .22, .66, "sun"), ("w:food", "FOOD!", .26, .76, .6, "pill")]),
    S("paper", (960, 560, 1300), "Can you wiggle your fingers, like whiskers? Wiggle, wiggle, wiggle!", q=True, beat="fact", tag="copy me: wiggle like whiskers", pause=3.0,
      cam2=(960, 560, 1600), props=[prop("wb", A.whiskboard, 960, 600, .9)],
      fx=[("to", "w:wiggle", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 23}, "the whiskers wiggle")],
      words=[("w:Wiggle,", "WIGGLE!", .3, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .72, .26, .6, "pill")]),
    S("paper", (960, 600, 1500), "How does a walrus find its food? With its whiskers, or with its ears?", q=True, beat="fact", tag="question: whiskers or ears", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("wb", A.whiskboard, 960, 650, .8)],
      fx=[("signs", "w:whiskers,", ["WHISKERS", "EARS"], 0, "wait:1.8"), ("to", "w:food?", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 21}, "the whiskers wiggle")]),
    S("paper_pink", (960, 540, 1700), "And girl walruses, and boy walruses? They both have tusks!", beat="fact", tag="fact: both have tusks",
      cam2=(960, 550, 1560), props=[prop("tw", A.twoboard, 960, 560, 1.15)],
      fx=[("to", "w:girl", "#{p}tw-b", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the smaller walrus bounces"),
          ("to", "w:boy", "#{p}tw-a", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the bigger walrus bounces"),
          ("to", "w:both", "#{p}tw-a,#{p}tw-b", {"y": -18, "duration": .22, "yoyo": True, "repeat": 5}, "they both bounce")],
      words=[("w:boy", "BOY", .35, .48, .5, "pill"), ("w:girl", "GIRL", .69, .5, .5, "pill"), ("w:both", "BOTH!", .5, .22, .8, "sun")]),
    S("paper_pink", (960, 600, 1500), "Do girl walruses have tusks, too? Yes, or no?", q=True, beat="fact", tag="question: girls have tusks", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("tw", A.twoboard, 960, 660, .8)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), ("to", "w:girl", "#{p}tw-b", {"y": -14, "duration": .25, "yoyo": True, "repeat": 11}, "the smaller walrus bounces")]),
    # ------------------------------------------------------------ WARM ENDING: the evening; a new friend; the rhyme and the tune
    S("iceedge_eve", WIDE, "In the evening, the walrus rests on the ice, near Poppy. Poppy keeps still, and says hello. And the walrus wiggles its whiskers!", trans="cut", beat="ending", tag="the evening: resting together",
      cam2=(900, 580, 1700), actors=EVE, props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 470, 640, 1.8), LOOK("w:hello.", 4), ("nod", "w:hello.", "poppy")] + NOD("w:rests", 1) + WIG("w:wiggles", 4),
      words=[("w:rests", "RESTING", .62, .24, .56, "pill"), ("w:hello.", "HELLO!", .62, .36, .7, "sun")]),
    S("iceedge_eve", PC("iceedge_eve", 900, stage=MEET), "Hooray! I have a new friend! Keeping still was the best way!", who="poppy", beat="ending", tag="Poppy: a new friend",
      actors=MEET, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray!", "poppy"), ("hop", "w:friend!", "poppy"), LOOK("w:best", 6)],
      words=[("w:Hooray!", "HOORAY!", .3, .22, .8, "sun"), ("w:best", "THE BEST WAY!", .3, .38, .56, "pill")]),
    S("iceedge_eve", PC("iceedge_eve", 1000, -200, 20, stage=MEET), RHYME, who="poppy", beat="ending", tag="the tusk rhyme",
      actors=MEET, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:tusks,", "poppy"), LOOK("w:Hook", 8), ("hop", "w:Heave-ho,:1", "poppy"), ("nod", "w:ice!", "poppy"), ("hop", "w:nice!", "poppy")],
      words=[("w:tusks,", "TWO LONG TUSKS!", .24, .22, .44, "pill"), ("w:Heave-ho,:1", "HEAVE-HO!", .24, .34, .5, "sun"), ("w:walrus", "A WALRUS FRIEND!", .24, .46, .42, "pill")]),
    S("iceedge_eve", (760, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the tusk tune", cam2=(720, 600, 1600),
      actors=[PB(250), MI(420, 500)], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", TB(1), "milo", 560, 470, 2.0), ("hop", TB(2), "poppy"), ("nod", TB(4), "poppy"), ("fly", TB(6), "milo", 420, 500, 2.0), LOOK(TB(6), 6),
          ("hop", TB(8), "poppy"), ("fly", TB(11), "milo", 560, 470, 2.0), ("hop", TB(14), "poppy")]
         + NOD(TB(0), 2) + WIG(TB(3), 4) + NOD(TB(7), 2) + WIG(TB(10), 4) + NOD(TB(13), 1)
         + [("word", TB(0), "TWO LONG TUSKS!", {"x": 900, "y": 300, "size": 54, "cls": "sun", "hold": 4.4}),
            ("word", TB(8), "HEAVE-HO!", {"x": 900, "y": 300, "size": 60, "cls": "pill", "hold": 4.4})]),
    S("iceedge_eve", MC("iceedge_eve", 820, stage=[PB(250), MI(330, 520)]), "Poppy, you stayed far away, and you waited. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[PB(250), MI(330, 520)], hide=["poppy"], props=[WATER()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:waited.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .3, .7, "sun")]),
    S("iceedge_eve", (560, 620, 1400), "Do you remember? Did Poppy keep still, or did she run?", q=True, beat="ending", tag="question: still or run", pause=3.2,
      cam2=(600, 620, 1700), actors=MEET, hide=["milo"], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:still,", ["STILL", "RUN"], 0, "wait:1.8"), ("hop", "wait:1.8", "poppy")] + NOD("wait:0.6", 2)),
    S("paper", (960, 600, 1500), "And what does a walrus find its food with? Its whiskers, or its tail?", q=True, beat="ending", tag="question: whiskers or tail", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("wb", A.whiskboard, 960, 650, .8)],
      fx=[("signs", "w:whiskers,", ["WHISKERS", "TAIL"], 0, "wait:1.8"), ("to", "w:food", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 21}, "the whiskers wiggle")]),
    S("iceedge_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(840, 600, 1700),
      actors=[PB(250), MI(420, 500)], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", "w:Hook", "milo", 560, 470, 1.6), ("hop", "w:Heave-ho,:1", "poppy"), ("fly", "w:walrus", "milo", 420, 500, 1.6), ("hop", "w:nice!", "poppy")]
         + NOD("w:tusks,", 2) + WIG("w:pull", 3) + NOD("w:Heave-ho,:2", 2) + WIG("w:friend", 3),
      words=[("w:tusks,", "TWO LONG TUSKS!", .62, .2, .46, "pill"), ("w:Heave-ho,:1", "HEAVE-HO!", .62, .3, .52, "sun"), ("w:walrus", "A WALRUS FRIEND!", .62, .4, .44, "pill")]),
    S("iceedge_eve", (700, 600, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(720, 580, 1560),
      actors=[PB(250), MI(420, 500)], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", 0.6, "poppy"), ("fly", 1.0, "milo", 440, 520, 1.8), ("hop", 3.2, "poppy")] + NOD(0.3, 2) + WIG(1.6, 4),
      words=[(TB(3), "FRIENDS!", .64, .22, .8, "sun")]),
    S("iceedge_eve", (620, 600, 1560), "What a splashy, happy day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(640, 590, 1700), actors=[PB(250), MI(450, 520)], props=[WATER(), LIP(), WAL(880, .62)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:splashy,", "milo"), ("hop", "w:See", "poppy"), ("hop", "w:new", "milo")] + NOD("w:happy", 2) + WIG("w:adventure,", 3),
      words=[("w:friend!", "A NEW FRIEND!", .64, .2, .56, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .84, .18, .7, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep49:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s.get("hide")))[1]["cam2"]

# thumbnail (thumb.py): the promise: two long white tusks hooked over the edge of the ice, Poppy peeking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep49": {"place": "iceedge", "cam": (900, 560, 1500),
                "actors": [("bear", 330, 858, .9, False, "")],
                "props": [(C13.water_front, 2580, IS, 1.0), (A.hooks_thumb, 1020, 868, 1.0)],
                "words": [("HEAVE-HO!", 1150, 200, 160, "sun", -4)]},
}
