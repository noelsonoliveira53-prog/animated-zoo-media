"""zc_ep63: "Why Do Walruses Have Long Tusks?" - a cartoon fact lesson (2D, Arctic week: Poppy the polar bear cub, Milo, a big walrus and a
little walrus), told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking
pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE",
"A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day at the edge of the Arctic sea ice. Cold open on the promise: two long white tusks hook over the edge of the ice and a whiskery
head comes up; Milo says his name, the main intro. Part 1 (the morning: who owns the tusks?): Poppy wants to meet whoever the tusks belong to; the
tusks hook on, a walrus pulls itself out with them, heave-ho (board); the tusks are long teeth that keep growing; the walrus rests on the ice;
then it wriggles back into the sea: where is it going? Part 2 (a problem of the dark): Poppy peeks into the deep, dark water: how can it find food
down there? With its whiskers (board); Poppy lies by the edge and waits; the walrus climbs out again beside her; and two SMALL tusks hook over the
edge. Part 3 (afternoon to evening: a problem of who): a little walrus climbs out too; is the big one a boy or a girl? Both have tusks (board);
walruses like to be together; more walruses climb out and rest close in a herd; Poppy lies down near them, very still (callback to the waiting in
part 2), the answer, good night. Quiz, goodbye, like and subscribe, intro.
Nobody is hurt, lost, scared, trapped or alone; the walruses are never chased, touched or cornered; the tusks never point at anybody; Poppy keeps
her distance and lies still. The walruses have no voice; Poppy speaks with her voice of za_ep49.

FACTS, read at the source on Dec 23 2026, about 2:15 PM ET (pages found by a web search and read by the session's page reader, which quoted these
verbatim, each under 125 characters):
 [PBS]  PBS Nature, Walrus Fact Sheet (pbs.org/wnet/nature/blog/walrus-fact-sheet, the reader's stored copy of Dec 18 2026): "walruses use their tusks
        to pull themselves up onto the sea ice."   "Both males and females have tusks — elongated canine teeth that can grow up to 3 feet long."
        "Using their sensitive vibrissae (whiskers) to locate prey"   "depend heavily on platforms of sea ice for resting"   "Walruses are highly
        social and spend much of their time in large herds"   "Walruses live throughout the Arctic Ocean and sub-Arctic seas."
 [NG]   National Geographic, Walrus (stored copy of Dec 21 2026): "They use them to haul their enormous bodies out of frigid waters"   "Their tusks,
        which are found on both males and females"   "and are, in fact, large canine teeth, which grow throughout their lives."   "walruses use their
        extremely sensitive whiskers, called mustacial vibrissae, as detection devices." ("found near the dark ocean floor")   "lying on the ice with
        hundreds of companions"   "These marine mammals are extremely sociable"   Group name: "Herd"
 [NGK]  National Geographic Kids, Walrus (stored copy of Dec 20 2026): "They use them to pull their enormous bodies out of frigid waters"
        "Tusks are found on both males and females and keep growing throughout their lives."   "These tusks are actually canine teeth"
        "Their whiskers are very sensitive and help the walruses find their favorite meals"   "way down in the deep, dark ocean floor."
 [SW]   SeaWorld, Walrus (seaworld.org/animals/facts/mammals/walrus, live): "aiding in hauling out on ice and rocky shores"   "both males and females
        possess large tusks"   "A walrus moves its snout through bottom sediment to find food."   "huge herds of walruses haul out ... on sea ice to rest"
 [WWF]  WWF-Canada, Ten wildest facts about walrus (live): "to help haul themselves out of the water and onto sea ice."   "search the bottom with their
        highly sensitive whiskers or vibrissae"   "Walrus tusks are in fact canine teeth that never stop growing."   "They use the sea ice as a
        platform for resting."   "Walrus are very social."
 [OC]   Ocean Conservancy, 10 Things to Know About the Walrus (live): "walruses sometimes use their tusks to haul themselves onto ice."   "Walruses find
        much of their food by poking around on the ocean floor."   "400-700 stiff bristles, or vibrissae"
 [DEF]  Defenders of Wildlife, A huddle of walrus facts (live): "to help pull themselves out of the water."   "use these highly sensitive whiskers to
        detect their food"   "Walrus are very social animals!"
 Said as: walruses use their long tusks to pull themselves out of the water, up onto the ice [PBS, NG, NGK, SW, WWF, OC, DEF]; the tusks are long
 teeth that keep growing all their lives [NG, NGK, WWF, PBS]; walruses rest on the sea ice [PBS, SW, WWF]; lots of stiff whiskers on the snout
 [OC]; the whiskers are very sensitive and feel on the dark sea floor to find food [PBS, NG, NGK, SW, WWF, OC, DEF]; girl and boy walruses both
 have tusks [PBS, NG, NGK, SW]; walruses like to be together, rest close together in big groups called herds [PBS, NG, NGK, SW, WWF, DEF]; the
 Arctic ice [PBS].
 Not facts, said as what happens in THIS story: Poppy seeing the tusks in the morning, the bubbles, the walrus coming back up beside her, the little
 walrus, how many walruses come. Read but NOT said: lengths (3 feet), defense and fighting, how many whiskers, what the food is, how long calves
 stay with their mothers (the pages do not agree: two years, five years).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"], bear_belly
import art_zc_ep13 as C13         # water_front, splash
import art_za_ep34 as A34         # iceedge, iceedge_eve
import art_za_ep49 as A           # the walrus, the ice lip, the hooked tusks, the boards
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick

GND, IS, GA = 858, A34.ICE_SEA, 930          # the top of the ice shelf, its water line (905)
ICEP = {"iceedge", "iceedge_eve", "arctic"}


def _feet(place, cam, kw):
    """Poppy's feet above the caption band (za_ep49's helper): the camera's middle moves down until her feet end at 78% of the frame."""
    if place not in ICEP or not isinstance(cam, tuple): return cam, kw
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
    """kit.S, with Poppy's feet above the caption band, a 9:16 camera on every shot (the 16:9 middle, about 0.95 of its width tall, unless one is
    given), and the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-62's helper)."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
    if isinstance(cam, tuple) and "pcam" not in kw:
        kw["pcam"] = (cam[0], cam[1], round(cam[2] * .95))
        kw.setdefault("pcam2", (cam[0], cam[1], round(cam[2] * .99)))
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


EP = {"id": "zc_ep63", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Why Do Walruses Have Long Tusks?", "thumb_text": "HOOK ON!", "series": "Animal Facts with Milo",
      "description": ("Why do walruses have long tusks? At the edge of the Arctic sea ice, Poppy the polar bear cub sees two long, white tusks "
                      "hook over the edge of the ice... and up comes a big, whiskery walrus! Heave-ho! A gentle Arctic animal story with Milo the "
                      "bluebird for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a walrus uses its long tusks to pull itself out of the water, up onto the ice; that the tusks are long teeth "
                      "that keep growing; that walruses rest on the sea ice; that their very sensitive whiskers feel on the dark sea floor to find "
                      "food; that girl walruses and boy walruses both have tusks; and that walruses like to rest close together in big groups "
                      "called herds.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPBS Nature (Walrus Fact Sheet); National Geographic (Walrus); National Geographic Kids (Walrus); "
                      "SeaWorld (Walrus); WWF-Canada (Ten wildest facts about walrus); Ocean Conservancy (10 Things to Know About the Walrus); "
                      "Defenders of Wildlife (A huddle of walrus facts)."),
      "tags": ["why do walruses have long tusks", "walrus for kids", "walrus facts for kids", "walrus cartoon", "walrus tusks", "walrus whiskers",
               "arctic animals for kids", "polar bear cub", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Poppy the polar bear", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (the ice shelf on the left, top at GND; its edge at x 1000; the sea on the right)
PB = lambda x, y=GND, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GND + 60, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping still
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
EDGE = [PB(330), MI(560, 470)]
WAIT = [PL(260), MI(420, 560)]
EVE = [PL(200), MI(380, 520)]
STAGES = {
    "iceedge": EDGE, "iceedge_eve": EVE, "arctic": [PB(620, GA), MI(1000, 520)],
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, st, w=840, dx=-120, dy=30: dict(cam=C(place, "poppy", "head", w, dx, dy, stage=st), pcam=V(place, "poppy", "head", 1100, 0, -60, stage=st),
                                                   actors=st, hide=["milo"], who="poppy")
MC = lambda place, st, w=820, dx=0, dy=-40: dict(cam=C(place, "milo", "body", w, dx, dy, stage=st), pcam=V(place, "milo", "body", 1000, 0, -60, stage=st),
                                                 actors=st, hide=["poppy"])
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

LX = 900                                   # the middle of the ice lip, at the edge of the shelf
LT = GND + 10 - A.LIP_H                    # the top of the lip (638)
LIP = lambda: prop("lip", A.icelip, LX, GND + 10, 1.0)
HOOK = lambda n="hk", x=LX, s=1.0: prop(n, A.hooks, x, LT, s)                      # tusks hooked over the lip (drawn after the lip)
WUP = lambda n="wup", x=LX - 40, s=1.0: prop(n, A.walup, x, LT, s)                 # a walrus rising behind the lip (cut off at the lip top)
WAL = lambda x=700, s=.62, n="wal", look=0: prop(n, lambda q: A.walrus(q, look), x, GND + 6, s)     # a walrus out on the ice
WATER = lambda: prop("wf", C13.water_front, 2580, IS, 1.0)
SPLASH = lambda x=LX + 200, y=LT + 10, s=.5: prop("sp", C13.splash, x, y, s, True)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))
PULL_B = lambda y=560, s=1.0: prop("pb", A.pullboard, 960, y, s * 1.1, p=(960, y, s * .95))
WHISK_B = lambda y=560, s=1.0: prop("wb", A.whiskboard, 960, y, s * 1.1, p=(960, y, s * .95))
TWO_B = lambda y=560, s=1.0: prop("tw", A.twoboard, 960, y, s * 1.1, p=(960, y, s * .95))

# ------------------------------------------------------------------ moves (za_ep49's, with the prop's name as a parameter)
def HK_AT(y=0, o=1, n="hk"): return [("fromto", 0.02, "#{p}%s-in" % n, {"y": y, "opacity": o}, {"y": y, "opacity": o, "duration": .05}, "")]
def HK_BACK(at, d=1.0, n="hk"): return [("to", at, "#{p}%s-in" % n, {"y": 0, "opacity": 1, "duration": d, "ease": "sine.out"}, "the tusks hook over the edge of the ice")]
def HK_WIG(at, k=3, n="hk"): return [("to", at, "#{p}%s-in" % n, {"y": -12, "duration": .3, "yoyo": True, "repeat": 2 * k - 1, "ease": "sine.inOut"}, "the tusks wiggle on the ice")]
def HK_OFF(at, n="hk"): return [("to", at, "#{p}%s-in" % n, {"opacity": 0, "duration": .4}, "")]
def SPL(at, k=2): return [("fromto", at, "#{p}sp_w", {"opacity": 0}, {"opacity": 1, "duration": .22, "yoyo": True, "repeat": 2 * k - 1}, "a little splash")]
def UP_AT(y, n="wup"): return [("fromto", 0.02, "#{p}%s-in" % n, {"y": y}, {"y": y, "duration": .05}, "")]
def UP(at, y=0, d=2.4, n="wup"): return [("to", at, "#{p}%s-in" % n, {"y": y, "duration": d, "ease": "sine.out"}, "up comes a whiskery head")]
def UBOB(at, k=2, n="wup"): return [("to", at, "#{p}%s-bob" % n, {"y": -16, "duration": .4, "yoyo": True, "repeat": 2 * k - 1, "ease": "sine.inOut"}, "the head bobs")]
def WAL_AT(o, n="wal"): return [("fromto", 0.02, "#{p}%s_w" % n, {"opacity": o}, {"opacity": o, "duration": .05}, "")]
def HEAVE(at, dx=220, dy=-300, up="wup", wal="wal"):
    """the walrus pulls itself over the lip and slides down onto the ice in front: the rising one goes, the one on the ice comes over the top"""
    return [("to", at, "#{p}%s-in" % up, {"y": 70, "duration": .4, "ease": "power1.out"}, "the walrus pulls with its tusks, heave-ho!"),
            ("to", at, "#{p}%s_w" % up, {"opacity": 0, "duration": .2, "delay": .4}, ""),
            ("fromto", at, "#{p}%s-in" % wal, {"x": dx, "y": dy}, {"x": 0, "y": 0, "duration": 1.1, "delay": .4, "ease": "power1.inOut"}, "and slides down onto the ice"),
            ("to", at, "#{p}%s_w" % wal, {"opacity": 1, "duration": .2, "delay": .4}, "")]
def BACKIN(at, wal="wal"):
    """the walrus wriggles back to the edge and slips into the sea"""
    return [("to", at, "#{p}%s-in" % wal, {"x": 260, "y": -60, "duration": 1.4, "ease": "power1.in"}, "it wriggles to the edge"),
            ("to", at, "#{p}%s_w" % wal, {"opacity": 0, "duration": .25, "delay": 1.3}, "and slips into the sea")]
def WIG(at, k=3, who="wal"): return [("to", at, "#{p}%s-whisk" % who, {"y": -8, "duration": .18, "yoyo": True, "repeat": 2 * k - 1}, "the whiskers wiggle")]
def NOD(at, k=1, who="wal"): return [("to", at, "#{p}%s-head" % who, {"rotation": 8, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 2 * k - 1}, "the walrus nods")]
def TUSKP(at, who="wal"): return [("to", at, "#{p}%s-tusks" % who, {"scale": 1.08, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the tusks shine")]
def SHUFFLE(at, dx=-300, who="wal"): return [("to", at, "#{p}%s_w" % who, {"x": f"+={dx}", "duration": 2.0, "ease": "sine.inOut"}, "the big walrus shuffles over")]
def SLIDEIN(at, dx=260, who="wl3"): return [("fromto", at, "#{p}%s-in" % who, {"x": dx, "y": -40, "opacity": 0}, {"x": 0, "y": 0, "opacity": 1, "duration": 1.4, "ease": "power1.out"}, "one more walrus climbs out")]
HERD = lambda: [WATER(), WAL(780, .5), WAL(980, .36, "wl2"), WAL(1130, .45, "wl3")]          # the big one, the little one, one more: snuggled in a row
SHUT = lambda at: ("face", at, "poppy", "sleepy")

ST1 = [PB(330), MI(560, 470)]                 # part 1: Poppy at the edge
ST2 = [PL(260), MI(420, 560)]                 # part 2: Poppy lying by the edge, waiting
ST3 = [PL(100), MI(260, 560)]                 # part 3: Poppy lying further back, the walruses in front of the edge

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What helps a walrus climb out of the sea? Its tusks, or its tail?", "right": "TUSKS", "wrong": ["TAIL"],
     "rev": ("pull", "Its tusks! Heave-ho, up onto the ice.", "TUSKS!")},
    {"q": "How does a walrus find food on the dark sea floor? With its whiskers, or its ears?", "right": "WHISKERS", "wrong": ["EARS"],
     "rev": ("whisk", "With its whiskers! They feel the way in the dark.", "WHISKERS!")},
    {"q": "Do girl walruses have tusks too? Yes, or no?", "right": "YES", "wrong": ["NO"],
     "rev": ("two", "Yes! Girl walruses and boy walruses both have tusks.", "YES!")},
    {"q": "What are a walrus's tusks? Long teeth, or long horns?", "right": "TEETH", "wrong": ["HORNS"],
     "rev": ("pull", "Long teeth! And they keep on growing.", "TEETH!")},
    {"q": "What is a big group of walruses called? A herd, or a nest?", "right": "HERD", "wrong": ["NEST"],
     "rev": ("two", "A herd! Walruses like to rest close together.", "A HERD!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: two long tusks hooked over the ice
    S("iceedge", (880, 560, 1400), "Why do walruses have long tusks? Look! Two long, white tusks hook onto the edge of the ice. Heave-ho, up it comes!",
      q=True, tag="hook: the tusks hook on the ice", cam2=(900, 540, 1500), pcam=(900, 560, 1300), pcam2=(900, 540, 1400), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), WUP(), LIP(), HOOK()],
      fx=HK_AT() + UP_AT(A.UP_GONE) + HK_WIG(0.4, 2) + HK_WIG("w:hook", 2) + HK_OFF("w:Heave-ho,") + UP("w:Heave-ho,", 60, 1.6) + UBOB("w:comes!", 2),
      words=[("w:tusks", "TUSKS!", .26, .26, .8, "sun", (.5, .3), .8), ("w:Heave-ho,", "HEAVE-HO!", .26, .42, .6, "pill", (.5, .7), .7)]),
    S("iceedge", **MC("iceedge", EDGE, 800), say="I'm Milo the bluebird! Today Poppy and I meet a big walrus, and find out what its tusks are for.",
      tag="hook: Milo", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:walrus,", "milo"), ("face", "w:tusks", "milo", "wow")],
      words=[("w:Milo", "MILO!", .74, .26, .7, "sun", (.5, .3), .7), ("w:walrus,", "A WALRUS!", .74, .4, .6, "pill", (.5, .7), .6)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the morning at the edge: whose tusks? the walrus climbs out, rests, goes back
    S("arctic", WIDE, "On a bright, cold morning, Poppy the polar bear cub pads across the Arctic snow. Her friend Milo flies along beside her.", part=1, trans="cut",
      tag="Poppy pads across the snow", actors=[PB(-60, GA), MI(300, 420)], cam2=(900, 560, 1760), pcam=(700, 600, 1500), pcam2=(700, 600, 1560),
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 760, 6.0), ("fly", 0.4, "milo", 980, 460, 5.4), LOOK("w:Milo", -6), ("hop", "w:flies", "milo")],
      words=[("w:Arctic", "THE ARCTIC", .34, .3, .6, "sun", (.5, .3), .6)]),
    S("iceedge", WIDE, "Out on the sea ice, they come all the way to the very edge, where the cold, blue sea begins.", part=1, trans="cut",
      tag="Poppy pads to the edge", actors=[PB(-80), MI(560, 470)], cam2=(900, 560, 1760), pcam=(560, 560, 1500), pcam2=(560, 560, 1560), props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 410, 4.0), ("fly", 0.6, "milo", 620, 450, 3.0), LOOK("w:edge,", 8)],
      words=[("w:sea", "THE SEA", .66, .24, .6, "sun", (.5, .3), .6)]),
    S("iceedge", **PC("iceedge", ST1, 860), say="Milo, I saw two long white tusks in the water this morning. I want to meet whoever they belong to!",
      part=1, tag="Poppy: I want to meet them (the goal)", props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:water", 8), ("face", "w:want", "poppy", "happy"), ("hop", "w:meet", "poppy")],
      words=[("w:tusks", "TWO TUSKS", .3, .24, .6, "pill", (.5, .3), .6), ("w:meet", "WHO?", .3, .4, .8, "sun", (.5, .4), .8)]),
    S("iceedge", (900, 560, 1400), "Bubble, bubble! The two long tusks hook over the edge of the ice. Then up comes a big, whiskery head.", part=1,
      tag="the tusks hook on, a whiskery head", cam2=(900, 540, 1500), pcam=(970, 540, 1400), pcam2=(970, 530, 1460), actors=ST1, hide=["milo", "poppy"], props=[WATER(), WUP(), LIP(), HOOK()],
      fx=HK_AT(-60, 0) + UP_AT(A.UP_GONE) + HK_BACK("w:tusks", 1.0) + HK_WIG("w:edge", 2) + HK_OFF("w:up") + UP("w:up", 60, 2.2) + UBOB("w:head.", 2),
      words=[("w:Bubble,", "BUBBLE!", .26, .26, .7, "pill", (.5, .3), .7), ("w:whiskery", "WHISKERS!", .26, .42, .6, "sun", (.5, .7), .6)]),
    S("iceedge", (800, 560, 1700), "The walrus digs its tusks into the ice, and pulls. Heave-ho! Its big body slides up, out of the sea.", part=1,
      tag="heave-ho: the walrus climbs out", cam2=(780, 600, 1580), actors=ST1, hide=["milo"], props=[WATER(), WUP(), LIP(), WAL(880, .62)],
      pcam=(760, 600, 2000), pcam2=(760, 600, 1940),
      fx=UP_AT(110) + WAL_AT(0) + [("face", 0.02, "poppy", "happy"), ("face", "w:Heave-ho!", "poppy", "wow")] + UBOB("w:digs", 1) + HEAVE("w:Heave-ho!") + NOD("w:sea.", 1),
      words=[("w:Heave-ho!", "HEAVE-HO!", .36, .24, .7, "sun", (.5, .3), .7)]),
    S("paper_blue", **BOARD, say="Walruses really do this! They hook their long tusks on the ice, and pull themselves out of the water.", part=1,
      tag="fact: the tusks pull it out", props=[PULL_B()],
      fx=[("to", "w:hook", "#{p}pb-wal", {"y": -14, "duration": .3, "yoyo": True, "repeat": 3}, "the walrus pulls"),
          ("to", "w:pull", "#{p}pb-arrow", {"y": -24, "duration": .35, "yoyo": True, "repeat": 3}, "the arrow points up"),
          ("to", "w:out", "#{p}pb-wal", {"x": 40, "y": -40, "duration": .6, "ease": "power1.out"}, "the walrus pulls itself up")],
      words=[("w:hook", "HOOK ON", .27, .24, .55, "sun", (.5, .26), .45), ("w:pull", "AND PULL!", .73, .24, .55, "pill", (.5, .69), .45)]),
    S("iceedge", **PC("iceedge", [PB(330), MI(560, 470)], 860), say="Your tusks are like two strong hooks, walrus! But what are they? Are they made of ice?",
      part=1, tag="Poppy: what are they made of?", props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:hooks,", "poppy"), ("face", "w:made", "poppy", "wow"), LOOK("w:ice?", 10)],
      words=[("w:hooks,", "STRONG HOOKS!", .3, .24, .55, "sun", (.5, .3), .6)]),
    S("iceedge", (700, 700, 900), "Milo flies close for a look. A walrus's tusks are really long teeth, and they keep on growing, all its life!", part=1,
      tag="the tusks are long teeth", cam2=(700, 710, 820), actors=[PB(330), MI(300, 840, .42)], hide=["poppy"], props=[WATER(), WAL(880, .62)],
      pcam=(720, 700, 900), pcam2=(720, 700, 860),
      fx=[("fly", 0.2, "milo", 400, 800, 2.2), ("face", "w:teeth,", "milo", "wow")] + TUSKP("w:teeth,") + NOD("w:growing,", 1) + WIG("w:life!", 2),
      words=[("w:teeth,", "LONG TEETH!", .66, .2, .7, "sun", (.5, .3), .7), ("w:growing,", "THEY GROW!", .68, .32, .55, "pill", (.5, .38), .6)]),
    S("iceedge", (820, 600, 1600), "Then the walrus flops down flat, and has a lovely rest in the sunshine. Walruses love to rest on the sea ice.", part=1,
      tag="the walrus rests on the ice", cam2=(820, 610, 1500), actors=ST1, props=[WATER(), LIP(), WAL(880, .62)], pcam=(640, 600, 2000), pcam2=(640, 600, 2060),
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 520, 500, 2.0), ("to", "w:flops", "#{p}wal-in", {"y": 10, "duration": .4, "ease": "power2.in"}, "it flops down"),
          LOOK("w:rest", 8)] + NOD("w:sunshine.", 1) + WIG("w:ice.", 2),
      words=[("w:rest", "A REST", .66, .24, .6, "pill", (.66, .3), .6), ("w:ice.", "ON THE ICE", .66, .38, .55, "sun", (.5, .7), .55)]),
    S("iceedge", **PC("iceedge", ST1, 860), say="Hello, walrus! I'm Poppy, and this is my friend Milo. Would you like to play with us today?", part=1,
      tag="Poppy: would you like to play?", props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hello,", "poppy"), ("nod", "w:Poppy.", "poppy"), LOOK("w:play", 8)],
      words=[("w:Hello,", "HELLO!", .3, .24, .8, "sun", (.5, .3), .8)]),
    S("iceedge", (820, 640, 1400), "But the walrus wiggles its whiskers, and turns back to the sea. Wriggle, wriggle, and splash! Down it goes.", part=1,
      tag="the walrus goes back into the sea", cam2=(860, 650, 1300), actors=ST1, hide=["milo"], props=[WATER(), LIP(), WAL(880, .62), SPLASH()],
      pcam=(960, 640, 1300), pcam2=(960, 640, 1360),
      fx=[("face", 0.02, "poppy", "happy"), ("face", "w:splash!", "poppy", "wow")] + WIG("w:wiggles", 3) + BACKIN("w:turns") + SPL("w:splash!"),
      words=[("w:Wriggle,", "WRIGGLE!", .3, .24, .6, "pill", (.5, .3), .6), ("w:splash!", "SPLASH!", .3, .38, .8, "sun", (.5, .7), .8)]),
    S("iceedge", **PC("iceedge", ST1, 840), say="Oh! Where are you going, walrus? Down into the deep, dark water?", part=1,
      tag="Poppy: where are you going? (part 1 ends)", props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:going,", 14), LOOK("w:water?", 18)],
      words=[("w:going,", "WHERE?", .3, .26, .8, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- PART 2: the dark water: how does it find food? whiskers; Poppy waits; it comes back; small tusks
    S("iceedge", (1000, 700, 1300), "Poppy peeks over the edge, into the cold, dark water. Far down below, the walrus swims to the sea floor.", part=2, trans="cut",
      tag="Poppy peeks into the dark water", cam2=(1040, 720, 1200), actors=[PB(700), MI(560, 520)], hide=["milo"], props=[WATER()], pcam=(860, 700, 1300), pcam2=(880, 700, 1360),
      fx=[("face", 0.02, "poppy", "wow"), ("walk", 0.2, "poppy", 120, 1.6), LOOK("w:peeks", 18), LOOK("w:below,", 24)],
      words=[("w:peeks", "PEEK!", .3, .26, .8, "sun", (.5, .3), .8), ("w:floor.", "SEA FLOOR", .7, .7, .55, "pill", (.5, .74), .55)]),
    S("iceedge", **PC("iceedge", [PB(820), MI(560, 520)], 860), say="It's so dark down there, Milo! I can't see a thing. How can a walrus find anything to eat?", part=2,
      tag="Poppy: how can it find food in the dark?", props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:dark", 16), LOOK("w:eat?", 4)],
      words=[("w:dark", "SO DARK!", .3, .24, .7, "pill", (.5, .3), .7), ("w:eat?", "FOOD?", .3, .4, .8, "sun", (.5, .4), .8)]),
    S("iceedge", **MC("iceedge", [PB(820), MI(560, 520)], 760), say="With its whiskers! A walrus has lots and lots of stiff whiskers, all over its snout.", part=2,
      tag="Milo: with its whiskers", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:whiskers!", "milo"), ("face", "w:stiff", "milo", "wow"), ("hop", "w:snout.", "milo")],
      words=[("w:whiskers!", "WHISKERS!", .74, .26, .7, "sun", (.5, .3), .7), ("w:stiff", "LOTS OF THEM", .74, .4, .55, "pill", (.5, .7), .55)]),
    S("paper", **BOARD, say="Walrus whiskers are very sensitive. On the dark sea floor, they feel all around, and find the walrus's food.", part=2,
      tag="fact: whiskers feel for food", props=[WHISK_B()],
      fx=[("to", "w:sensitive.", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 7}, "the whiskers wiggle"),
          ("to", "w:dark", "#{p}wb_w", {"scale": 1.07, "transformOrigin": "50% 50%", "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the picture pulses"),
          ("to", "w:feel", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 9}, ""),
          ("to", "w:food.", "#{p}wb-c0,#{p}wb-c1,#{p}wb-c2", {"y": -14, "duration": .25, "yoyo": True, "repeat": 1, "stagger": .2}, "the shells on the sea floor bounce")],
      words=[("w:sensitive.", "THEY FEEL!", .27, .24, .55, "sun", (.5, .26), .45), ("w:food.", "FOOD!", .27, .74, .55, "pill", (.5, .69), .45)]),
    S("iceedge", **PC("iceedge", [PB(820), MI(560, 520)], 860), say="So its whiskers feel the way, like fingers in the dark. What a clever walrus!", part=2,
      tag="Poppy: like fingers in the dark", props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:feel", "poppy"), ("hop", "w:clever", "poppy")],
      words=[("w:fingers", "LIKE FINGERS", .3, .24, .55, "pill", (.5, .3), .6), ("w:clever", "CLEVER!", .3, .4, .8, "sun", (.5, .4), .8)]),
    S("paper", (960, 480, 1200), "Down on the sea floor, the walrus pushes its snout along the bottom, feeling and feeling, until its whiskers find food.", part=2,
      tag="the snout along the sea floor", cam2=(960, 560, 1500), pcam=(960, 520, 1500), pcam2=(960, 560, 1800), props=[WHISK_B()],
      fx=[("to", 0.3, "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 11}, "the whiskers wiggle"),
          ("to", "w:snout", "#{p}wb-c0", {"y": -16, "duration": .25, "yoyo": True, "repeat": 1}, "a shell bounces"),
          ("to", "w:feeling,", "#{p}wb-c1", {"y": -16, "duration": .25, "yoyo": True, "repeat": 1}, ""),
          ("to", "w:find", "#{p}wb-c0,#{p}wb-c1,#{p}wb-c2", {"y": -18, "duration": .25, "yoyo": True, "repeat": 3, "stagger": .15}, "the food on the sea floor"),
          ("to", "w:until", "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 11}, "")],
      words=[("w:feeling,", "FEEL, FEEL...", .27, .26, .55, "pill", (.5, .26), .45), ("w:food.", "FOUND IT!", .73, .26, .6, "sun", (.5, .69), .5)]),
    S("iceedge", WIDE, "Poppy lies down on her tummy near the edge, to wait. She keeps very still, and watches the little bubbles pop up, one by one.", part=2,
      tag="Poppy lies still and waits", actors=ST2, cam2=(900, 600, 1760), pcam=(560, 600, 1500), pcam2=(560, 600, 1560), props=[WATER(), LIP()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 330, 540, 2.0), LOOK("w:still,", 6), LOOK("w:bubbles", 10), ("nod", "w:one.", "poppy")],
      words=[("w:still,", "VERY STILL", .62, .24, .6, "pill", (.5, .3), .6), ("w:bubbles", "BUBBLES!", .62, .38, .7, "sun", (.66, .44), .7)]),
    S("iceedge", (900, 560, 1400), "Then, clack! The long tusks hook over the ice again. And up comes the walrus, whiskers first, dripping wet.", part=2,
      tag="the tusks hook on again", cam2=(900, 540, 1500), pcam=(970, 540, 1400), pcam2=(970, 530, 1460), actors=ST2, hide=["milo", "poppy"], props=[WATER(), WUP(), LIP(), HOOK()],
      fx=HK_AT(-60, 0) + UP_AT(A.UP_GONE) + HK_BACK("w:clack!", .8) + HK_WIG("w:ice", 2) + HK_OFF("w:up") + UP("w:up", 60, 2.2) + UBOB("w:dripping", 2),
      words=[("w:clack!", "CLACK!", .26, .26, .8, "sun", (.5, .3), .8), ("w:dripping", "DRIP, DRIP!", .26, .42, .55, "pill", (.5, .7), .6)]),
    S("iceedge", (760, 600, 1700), "It pulls with its tusks, heave-ho, and slides up onto the ice, right beside Poppy. Hello again!", part=2,
      tag="heave-ho: back beside Poppy", cam2=(740, 620, 1600), actors=ST2, hide=["milo"], props=[WATER(), WUP(), LIP(), WAL(880, .62)],
      pcam=(620, 640, 2150), pcam2=(620, 640, 2090),
      fx=UP_AT(110) + WAL_AT(0) + [("face", 0.02, "poppy", "happy"), ("face", "w:Hello", "poppy", "wow")] + HEAVE("w:heave-ho,") + NOD("w:Hello", 1) + WIG("w:again!", 2),
      words=[("w:heave-ho,", "HEAVE-HO!", .36, .24, .7, "sun", (.5, .3), .7), ("w:Hello", "HELLO AGAIN!", .36, .4, .55, "pill", (.5, .7), .55)]),
    S("iceedge", **dict(MC("iceedge", [PL(260), MI(420, 560)], 760), cam2=C("iceedge", "milo", "body", 680, 0, -70, stage=[PL(260), MI(420, 560)])), say="Welcome back, walrus! Your whiskers are all dripping wet. Did they find you a good lunch, down on the sea floor?", part=2,
      tag="Milo: welcome back", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Welcome", "milo"), ("face", "w:whiskers", "milo", "wow"), ("hop", "w:dripping", "milo"), ("face", "w:Did", "milo", "happy"), ("hop", "w:lunch,", "milo"), ("hop", "w:floor?", "milo")],
      words=[("w:Welcome", "WELCOME BACK!", .74, .26, .55, "sun", (.5, .3), .6), ("w:dripping", "DRIP, DRIP!", .74, .4, .5, "pill", (.5, .7), .5), ("w:lunch,", "LUNCH?", .74, .54, .6, "sun", (.5, .39), .6)]),
    S("iceedge", (840, 620, 1200), "But wait! Two more tusks hook over the edge of the ice, beside the big walrus. Small ones, this time!", part=2,
      tag="two small tusks (part 2 ends)", cam2=(860, 630, 1120), actors=ST2, hide=["milo", "poppy"], props=[WATER(), LIP(), WAL(700, .62), HOOK("hk2", LX + 40, .65)],
      pcam=(780, 600, 1600), pcam2=(780, 600, 1540),
      fx=HK_AT(-60, 0, "hk2") + HK_BACK("w:tusks", 1.0, "hk2") + HK_WIG("w:Small", 3, "hk2") + NOD("w:wait!", 1),
      words=[("w:wait!", "WAIT!", .7, .26, .8, "sun", (.5, .3), .8), ("w:Small", "SMALL TUSKS!", .7, .42, .55, "pill", (.5, .7), .6)]),
    # ---------------------------------------------------------------- PART 3: a little walrus: boy or girl? both have tusks; a herd; Poppy rests near them; the answer
    S("iceedge", (800, 600, 1700), "The big walrus shuffles over, to make room. Heave-ho! A little walrus pulls itself up onto the ice, beside it.", part=3, trans="cut",
      tag="the little walrus climbs out", cam2=(780, 620, 1600), actors=ST3, hide=["milo", "poppy"], props=[WATER(), WUP("wu2", LX, .65), LIP(), WAL(880, .62), WAL(950, .42, "wl2")],
      pcam=(720, 620, 1750), pcam2=(720, 620, 1690),
      fx=UP_AT(110, "wu2") + WAL_AT(0, "wl2") + SHUFFLE("w:shuffles", -320) + HEAVE("w:Heave-ho!", 130, -220, "wu2", "wl2") + NOD("w:beside", 1, "wl2") + [],
      words=[("w:room.", "MAKE ROOM!", .3, .24, .55, "pill", (.5, .3), .6), ("w:little", "A LITTLE ONE!", .3, .38, .55, "sun", (.5, .7), .6)]),
    S("iceedge", **PC("iceedge", ST3, 800, -80), say="A little walrus, and it has tusks too! Milo, is the big walrus a boy, or a girl? I can't tell!", part=3,
      tag="Poppy: a boy or a girl?", props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:tusks", "poppy"), ("face", "w:boy,", "poppy", "happy"), LOOK("w:tell!", 8)],
      words=[("w:tusks", "TUSKS TOO!", .3, .24, .6, "sun", (.5, .3), .6), ("w:girl?", "BOY OR GIRL?", .3, .4, .55, "pill", (.5, .4), .55)]),
    S("paper_pink", **BOARD, say="We can't tell by the tusks! Girl walruses and boy walruses both have tusks. Every walrus can hook on and climb.", part=3,
      tag="fact: girls and boys both have tusks", props=[TWO_B()],
      fx=[("to", "w:Girl", "#{p}tw-b", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the smaller walrus bounces"),
          ("to", "w:boy", "#{p}tw-a", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the bigger walrus bounces"),
          ("to", "w:both", "#{p}tw-a,#{p}tw-b", {"y": -18, "duration": .22, "yoyo": True, "repeat": 5}, "they both bounce")],
      words=[("w:both", "BOTH!", .5, .22, .8, "sun", (.5, .26), .7), ("w:climb.", "HOOK AND CLIMB", .5, .76, .5, "pill", (.5, .69), .45)]),
    S("iceedge", (720, 720, 1000), "The little walrus wiggles its small whiskers, just like the big one. Wiggle, wiggle! Then it rests its chin on the ice.", part=3,
      tag="the little walrus copies the big one", cam2=(720, 730, 920), actors=ST3, hide=["milo", "poppy"], props=[WATER(), LIP(), WAL(560, .62), WAL(950, .42, "wl2")],
      pcam=(760, 700, 1800), pcam2=(760, 700, 1740),
      fx=[("to", 0.02, "#{p}wal_w", {"x": "+=0", "duration": .05}, "")] + WIG(0.3, 2) + WIG("w:wiggles", 4, "wl2") + WIG("w:Wiggle,", 4, "wl2") + NOD("w:big", 1) + NOD("w:rests", 1, "wl2"),
      words=[("w:Wiggle,", "WIGGLE!", .3, .26, .7, "sun", (.5, .3), .7), ("w:chin", "A LITTLE REST", .3, .42, .5, "pill", (.5, .74), .55)]),
    S("iceedge", **MC("iceedge", [PL(150), MI(300, 560)], 760), say="And look, Poppy! The little one stays close to the big one. Walruses like to be together.", part=3,
      tag="Milo: walruses like to be together", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:look,", "milo"), ("face", "w:together.", "milo", "wow"), ("hop", "w:together.", "milo")],
      words=[("w:together.", "TOGETHER!", .74, .26, .7, "sun", (.5, .3), .7)]),
    S("iceedge_eve", (640, 600, 1600), "As the sky turns pink, more walruses climb out of the sea. They rest close together on the ice, in a big, cosy group called a herd.", part=3, trans="cut",
      tag="evening: a herd rests together", actors=[PL(200), MI(380, 520)], hide=["milo"], cam2=(660, 600, 1520), pcam=(640, 620, 2350), pcam2=(640, 620, 2400),
      props=HERD(),
      fx=WAL_AT(0, "wl3") + [("to", "w:climb", "#{p}wl3_w", {"opacity": 1, "duration": .3}, "")] + SLIDEIN("w:climb", 260, "wl3") + NOD("w:together,", 1, "wl2") + WIG("w:herd.", 3) + [LOOK("w:herd.", 6)],
      words=[("w:pink,", "PINK SKY", .3, .24, .55, "pill", (.5, .3), .55), ("w:herd.", "A HERD!", .7, .24, .8, "sun", (.5, .7), .8)]),
    S("iceedge_eve", **PC("iceedge_eve", [PB(260), MI(420, 560)], 860), say="May I rest near you, walruses? I'll be very quiet, and keep very still, just like before.", part=3,
      tag="Poppy: may I rest near you?", props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:near", 8), ("nod", "w:quiet,", "poppy"), ("nod", "w:still,", "poppy")],
      words=[("w:quiet,", "SHHH...", .3, .24, .7, "pill", (.5, .3), .7)]),
    S("iceedge_eve", (700, 640, 1500), "Poppy lies down near the herd, very still. The big walrus wiggles its whiskers at her. Hello, new friend!", part=3,
      tag="Poppy lies near the herd", cam2=(700, 650, 1400), actors=[PL(200), MI(380, 520)], hide=["milo"], props=HERD(),
      pcam=(640, 650, 2350), pcam2=(640, 650, 2420),
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:still.", "poppy"), ("face", "w:friend!", "poppy", "wow")] + WIG("w:wiggles", 4) + NOD("w:Hello,", 1),
      words=[("w:friend!", "NEW FRIENDS!", .62, .24, .55, "sun", (.5, .3), .6)]),
    S("iceedge_eve", **MC("iceedge_eve", [PL(200), MI(380, 520)], 760), say="So that's why walruses have long tusks: to hook on, and pull themselves out of the sea, up onto the ice!",
      part=3, tag="Milo: the answer", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:hook", "milo"), ("hop", "w:pull", "milo"), ("hop", "w:ice!", "milo")],
      words=[("w:hook", "HOOK ON", .74, .26, .6, "sun", (.5, .3), .6), ("w:ice!", "UP ONTO THE ICE!", .74, .42, .45, "pill", (.5, .7), .5)]),
    S("iceedge_eve", **PC("iceedge_eve", [PL(200), MI(380, 520)], 900, -60), say="Heave-ho, walruses! Thank you for showing me what your long tusks can do.", part=3,
      tag="Poppy: thank you, walruses", props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Heave-ho,", "poppy"), LOOK("w:showing", 8), ("nod", "w:do.", "poppy")],
      words=[("w:Heave-ho,", "HEAVE-HO!", .3, .26, .7, "sun", (.5, .3), .7)]),
    S("iceedge_eve", (660, 660, 1400), "The walruses snuggle up close, and the little one gives a big yawn. Poppy closes her sleepy eyes too. Good night, walrus friends!", part=3,
      tag="good night, herd", cam2=(660, 670, 1300), actors=[PL(200), MI(380, 520)], hide=["milo"], props=HERD(),
      pcam=(640, 660, 2350), pcam2=(640, 660, 2420),
      fx=[("face", 0.02, "poppy", "happy"), SHUT("w:closes")] + NOD("w:snuggle", 1, "wl2") + NOD("w:night,", 1),
      words=[("w:night,", "GOOD NIGHT!", .5, .24, .7, "sun", (.5, .3), .7)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about the walruses, and their long tusks?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:tusks?", "milo", 2)])]
QB = {"pull": ("paper_blue", lambda: PULL_B(690, .58), [("to", 0.4, "#{p}pb-wal", {"y": -12, "duration": .35, "yoyo": True, "repeat": 7}, "the walrus pulls")]),
      "whisk": ("paper", lambda: WHISK_B(690, .58), [("to", 0.4, "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 15}, "the whiskers wiggle")]),
      "two": ("paper_pink", lambda: TWO_B(690, .58), [("to", 0.4, "#{p}tw-a,#{p}tw-b", {"y": -14, "duration": .25, "yoyo": True, "repeat": 7}, "they bounce")])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    bn = board()[0]
    PULSE = lambda at: ("to", at, "#{p}%s_w" % bn, {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the picture pulses")
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), cam2=(960, 560, 1760), pcam2=(960, 560, 2150), props=[board()],
                  fx=bfx + [PULSE(1.6), PULSE(3.6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx + [PULSE(0.1)], words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("iceedge_eve", (700, 620, 1600), "Thank you, Poppy, and thank you, walruses, for a splashy day on the Arctic ice! Sleep tight, friends.", tag="goodbye Poppy and the walruses",
      cam2=(700, 620, 1480), actors=[PL(200), MI(420, 500)], props=HERD(), pcam=(600, 620, 1500),
      fx=[("face", 0.02, "poppy", "sleepy"), ("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:splashy", "milo")] + WIG("w:walruses,", 2) + NOD("w:friends.", 1),
      words=[("w:Thank", "THANK YOU!", .7, .24, .6, "sun", (.5, .3), .7)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep63_short1", "title": "How Does a Walrus Climb Out of the Sea?", "band": ("HOW DOES IT", "CLIMB OUT?"), "thumb_text": "UP WE GO!", "part": 1,
     "extra_first": [S("iceedge", (900, 600, 1100), "How does a big, heavy walrus climb out of the sea, and up onto the ice?", part=1, q=True, tag="hook: how does it climb out?",
                       cam2=(900, 590, 1020), actors=ST1, hide=["milo", "poppy"], props=[WATER(), WUP(), LIP(), HOOK()],
                       fx=HK_AT() + UP_AT(A.UP_GONE) + HK_WIG(0.3, 2) + HK_WIG("w:climb", 3),
                       words=[("w:ice?", "?", .26, .3, 1.4, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep63_short2", "title": "How Does a Walrus Find Food in the Dark?", "band": ("HOW DOES IT", "FIND FOOD?"), "thumb_text": "WHISKERS!", "part": 2,
     "extra_first": [S("paper", **BOARD, say="Down on the deep, dark sea floor, how does a walrus find something to eat?", part=2, q=True, tag="hook: food in the dark?",
                       props=[WHISK_B()], fx=[("to", 0.4, "#{p}wb-whisk", {"y": -10, "duration": .18, "yoyo": True, "repeat": 13}, "the whiskers wiggle")],
                       words=[("w:eat?", "?", .27, .3, 1.4, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep63_short3", "title": "Do Girl Walruses Have Tusks?", "band": ("DO GIRLS HAVE", "TUSKS?"), "thumb_text": "BOTH!", "part": 3,
     "extra_first": [S("iceedge", (920, 620, 1100), "Two long tusks, and two small tusks. Who do they belong to, a boy or a girl?", part=3, q=True, tag="hook: boy or girl?",
                       cam2=(940, 630, 1020), actors=ST2, hide=["milo", "poppy"], props=[WATER(), LIP(), WAL(700, .62), HOOK("hk2", LX + 40, .65)],
                       pcam=(780, 600, 1600), pcam2=(780, 600, 1540),
                       fx=HK_AT(0, 1, "hk2") + HK_WIG("w:small", 3, "hk2") + NOD("w:long", 1),
                       words=[("w:girl?", "?", .7, .3, 1.4, "sun", (.5, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep63": {"place": "iceedge", "cam": (900, 560, 1500), "actors": [("bear", 260, 858, .9, False, "")],
                "props": [(C13.water_front, 2580, IS, 1.0), (lambda q: A.walrus(q, 0), 1200, 866, .92)],
                "words": [("HOOK ON!", 1220, 210, 160, "sun", -4)]},
    "zc_ep63_short1": {"place": "iceedge", "cam": (900, 640, 900), "actors": [],
                       "props": [(C13.water_front, 2580, IS, 1.0), (A.hooks_thumb, 900, 868, 1.0)],
                       "words": [("UP WE GO!", 540, 1640, 150, "sun")]},
    "zc_ep63_short2": {"place": "paper", "cam": (960, 560, 1100), "actors": [], "props": [(A.whiskboard, 960, 560, 1.0)],
                       "words": [("WHISKERS!", 540, 1640, 140, "sun")]},
    "zc_ep63_short3": {"place": "iceedge", "cam": (940, 680, 1120), "actors": [], "props": [(C13.water_front, 2580, IS, 1.0), (lambda q: A.walrus(q, 0), 880, 866, .5), (lambda q: A.walrus(q, 0), 1120, 866, .34)],
                       "words": [("BOTH!", 540, 1640, 170, "sun")]},
}
