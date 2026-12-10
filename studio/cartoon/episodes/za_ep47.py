"""za_ep47 - Milo's Zoo Adventures: "Whose Stripes Are in the Tall Grass?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Milo, and a herd of three zebras (no voice: they peek, trot, drink and swish their tails).
Black and white stripes are moving in the tall grass on the way to the water hole, and Tumble wants to know whose they are. Guess 1: a shadow?
Tumble looks at his own shadow on the sand: dark all over, no white stripes. Guess 2 (Milo's): a striped blanket? Tumble tiptoes closer, and the
stripes trot away: a blanket cannot trot. Guess 3: the reeds at the water hole? They are green and only sway. Low moment: every time Tumble comes
close, the stripes trot away; under the acacia he feels a little sad ("maybe I will never see who it is"; never crying; Milo stays). Then
Tumble's OWN idea: everyone comes to the water hole to drink, so he stands very still by the water and waits. Out of the grass come the stripes:
a herd of zebras comes to drink, and each one has its own stripes. Three fact boards with questions, Tumble SAYS the rhyme, the tune is played on
instruments. Nobody is hurt, lost, crying or trapped; nobody chases or touches the zebras (Tumble walks, the zebras trot off calmly, nobody
runs after them); the copy-me moves are on the spot (flap your ears, trot on the spot, stand still).
Changed from the premise: the shadow guess is Tumble's own shadow on the sand; the blanket guess is Milo's.

FACTS, read at the source on Dec 10 2026, about 9:30 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZC] San Diego Zoo Wildlife Alliance Library, Plains zebra fact sheet, Physical Characteristics (ielc.libguides.com/sdzg/factsheets/plains_zebra/characteristics;
        loaded fully): "All zebras have a unique arrangement of stripes which can be used to identify individuals."   "Unique pattern on each individual"
        "Disruptive coloration, obscures the body on open plains or within large herds"   "Minces grass into small pieces"
 [SDZB] SDZWA Library, Plains zebra, Behavior (ielc.libguides.com/sdzg/factsheets/plains_zebra/behavior; the reader's stored copy of Dec 10 2026):
        "Form large herds of several hundred individuals"   "Individuals congregate to sleep and graze"   "Visit waterholes, almost daily"
 [NGK]  National Geographic Kids, Zebra (kids.nationalgeographic.com/animals/mammals/facts/zebra; stored copy of Dec 10 2026):
        "Each zebra has its own unique pattern of distinctive stripes, just as humans have their own unique pattern of fingerprints."
        "No two sets of zebra stripes are alike."   "A group of zebras is called a herd or a zeal."   "Zebras stick together in herds."
        "Zebras are constantly on the move to find fresh grass and water."
 [NG]   National Geographic, Plains zebra (nationalgeographic.com/animals/mammals/facts/zebras; loaded fully):
        "Each animal's stripes are as unique as fingerprints—no two are exactly alike"   "Zebras are social animals that spend time in herds."
        "They graze together, primarily on grass, and even groom one another."
 [LS]   Live Science, Zebra facts (livescience.com/27443-zebras.html; stored copy): "Each zebra's stripes are unique."   "Zebras eat mostly grass"
 Said as facts in the film (three fact boards, questions, recap): every zebra has its very own stripes, no two zebras are the same [SDZC, NGK, NG, LS];
 zebras live together in a group called a herd [SDZB, NGK, NG]; zebras eat grass [NG, LS, SDZC, NGK].
 Story moments that show them: three zebras, each drawn with its own stripes (rig seeds 3, 11, 23); they come to the water hole together, as a
 herd, and drink [SDZB "Visit waterholes, almost daily" - shown, not said as a fact].
 NOT said as facts: why zebras have stripes (the pages give ideas, not one answer), how many zebras a herd has, fingerprints, "zeal", that zebras
 are shy, that a zebra could hide in the grass on purpose (the story's), how often they drink.
NOT READ: kids.sandiegozoo.org/animals/zebra redirected to another site and was not read; nothing is taken from it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep11            # the zebra rigs (zebra, zebra2) and the sandy path
import art_za_ep13 as A13     # think_bulb
import art_za_ep21 as A21     # the tall acacia, the water hole, the herd board
import art_za_ep47 as A       # tallgrass, grasswall, zebra3 / zebra4, thought clouds, boards
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). Feet above the caption band first (za_ep46)."""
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
    """feet above the caption band (IMPROVE Dec 9): on the savanna places, wherever Tumble's or a zebra's feet would be inside the frame but under
    78% of its height, the camera's middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46)."""
    if place not in SAV: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    hide = kw.get("hide", ())
    fys = [a[3] for a in acts if a[0] in ("tumble", "zip", "zara", "zed") and a[0] not in hide]
    if not fys: return cam, kw
    fy = max(fys)

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


SAV = {"tallgrass", "savanna", "sandtrail", "waterhole", "acacia"}

EP = {"id": "za_ep47", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Whose Stripes Are in the Tall Grass?", "thumb_text": "PEEK-A-BOO!",
      "series": "Milo's Zoo Adventures",
      "description": ("Whose stripes are in the tall grass? Black and white stripes are moving in the grass on the way to the water hole, and Tumble "
                      "the baby elephant wants to know whose they are. Is it a shadow? A striped blanket? The reeds by the water? Every time Tumble "
                      "comes close, the stripes trot away. Then Tumble has his very own idea. A gentle savanna adventure for ages 2-6 about being "
                      "patient and still, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that every zebra has its very own stripes and no two zebras are the same, that zebras live together in a group "
                      "called a herd, and that zebras eat grass.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance Library (Plains zebra: Physical Characteristics; Behavior); "
                      "National Geographic Kids (Zebra); National Geographic (Plains zebra); Live Science (Zebra facts)."),
      "tags": ["zebra for kids", "zebra cartoon", "zebra stripes", "why do zebras have stripes", "zebra herd", "savanna animals for kids",
               "baby elephant", "elephant cartoon", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

GND = 930
TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
Z1 = lambda x, y=GND, s=.42, f=True: ("zip", "zebra", x, y, s, f)
Z2 = lambda x, y=GND, s=.42, f=True: ("zara", "zebra2", x, y, s, f)
Z3 = lambda x, y=GND, s=.42, f=True: ("zed", "zebra3", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
GW = (1470, 950)                                # the tall grass clump on "tallgrass" (its foot middle)
ZG = lambda x=1420, f=False: ("zip", "zebra", x, 935, .62, f)       # the zebra behind the grass (only its stripes show over it)
WH = 925                                        # feet at the water hole
HERD = [Z1(1110, WH), Z2(1420, WH), Z3(1730, WH)]
STAGES = {
    "tallgrass": [TU(680), ZG(), MI(760, 520)],
    "savanna": [TU(620), MI(1200, 470)],
    "sandtrail": [TU(500), MI(1200, 500)],
    "waterhole": [TU(540, WH), MI(900, 480)] + HERD,
    "acacia": [TU(480), MI(1100, 600)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

TP = "392 -430"; EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
WAG = lambda at, n=7: ("to", at, "#{p}tumble-tail", {"rotation": 22, "svgOrigin": "-268 -390", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble's tail wiggles")
TIPTOE = lambda at, n=3, d=.4: ("to", at, "#{p}tumble", {"y": "-=18", "duration": d, "yoyo": True, "repeat": n}, "Tumble tiptoes")
ZTAIL = lambda at, who="zip", n=5: ("to", at, "#{p}%s-tail" % who, {"rotation": 18, "svgOrigin": "-208 -390", "duration": .25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s swishes its tail" % who)
SWAY = lambda at, pid="gw", n=9: ("to", at, "#{p}%s-sway" % pid, {"skewX": 4, "transformOrigin": "50% 100%", "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the tall grass sways")
GRAZE = lambda at, who="zip", deg=85: ("lookat", at, who, deg)
GRAZED = lambda who="zip", deg=85: ("fromto", 0.0, "#{p}%s-neck" % who, {"rotation": deg, "svgOrigin": "160 -400"}, {"rotation": deg, "svgOrigin": "160 -400", "duration": .05}, "")      # head already down in the grass at the first frame
UP = lambda at, who="zip": ("lookat", at, who, 0)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .55, True)
GRASS = lambda pid="gw", x=GW[0], y=GW[1], s=.58: prop(pid, lambda q: A.grasswall(q, 1150), x, y, s)
def DRINKALL(at): return [("lookat", at, z, 80) for z in ("zip", "zara", "zed")]      # heads down to the water, and they stay down

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-46; score_za_ep47 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # stripes, stripes, in the grass so tall, black and white, the best of all (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # stand so still, and you will see, a zebra herd for you and me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Stripes, stripes, in the grass so tall! Black and white, the best of all! Stand so still, and you will see, a zebra herd, for you and me!"

AT = [TU(720), ZG()]                              # at the tall grass
WAIT = [TU(540, WH), MI(250, 700)]                # waiting by the water hole
MEET = [TU(540, WH), MI(250, 700)] + HERD         # the herd has come to drink
ARRIVE = [TU(540, WH), MI(250, 700), Z1(2410, WH), Z2(2720, WH), Z3(3030, WH)]     # the herd, still off to the right, walks in

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: stripes peeking over the tall grass, Tumble looking
    S("tallgrass", (1100, 640, 1600), "Whose stripes are in the tall grass? Look! Black and white stripes, moving in the grass!", beat="hook", tag="hook: stripes in the tall grass",
      cam2=(1180, 650, 1400), actors=AT, hide=["milo"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "wow"), GRAZED(), SWAY(0.1, "gw", 13), ("walk", "w:moving", "zip", 40, 1.6), ZTAIL("w:Look!", "zip", 7), FLAP("w:Black", 5), ("trunk", "w:stripes,", "tumble", -60, .6)],
      words=[("w:stripes:1", "WHOSE?", .58, .2, .8, "sun"), ("w:Black", "STRIPES!", .58, .33, .62, "pill")]),
    S("tallgrass", (1160, 660, 1500), "Are the stripes black and white? Yes, or no?", q=True, beat="hook", tag="question: black and white", pause=3.2,
      cam2=(1160, 660, 1600), actors=[TU(680), ZG(1460)], hide=["milo"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "wow"), GRAZED(), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), SWAY(0.1, "gw", 13), ZTAIL("wait:0.4", "zip", 7)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tumble wants to know whose stripes they are
    S("savanna", WIDE, "Hello, I'm Milo! This is Tumble, the baby elephant. Every morning, Tumble walks to the water hole.", trans="cut", beat="goal", tag="Milo and Tumble on the savanna",
      cam2=(960, 580, 1760), actors=[TU(380), MI(1200, 470)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "tumble", "happy"), ("walk", "w:Tumble,", "tumble", 360, 3.4), ("fly", "w:morning,", "milo", 1640, 600, 1.6), WAG("w:walks", 7)],
      words=[("w:Tumble,", "TUMBLE", .36, .4, .6, "pill"), ("w:water", "TO THE WATER HOLE", .56, .26, .48, "sun")]),
    S("tallgrass", TH("tallgrass", stage=AT), "Look, Milo! Stripes, in the tall grass! Whose stripes are they? I want to find out!", who="tumble", beat="goal", tag="Tumble: I want to find out",
      actors=AT, hide=["milo", "zip"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "wow"), GRAZED(), FLAP("w:Look,", 5), ("trunk", "w:Stripes,", "tumble", -20, .5), ("face", "w:want", "tumble", "happy"), ("trunk", "w:find", "tumble", 0, .5), ("nod", "w:out!", "tumble")],
      words=[("w:Whose", "WHOSE STRIPES?", .78, .2, .5, "sun"), ("w:find", "LET'S FIND OUT!", .78, .31, .5, "pill")]),
    S("tallgrass", (760, 680, 1300), "Can you flap your ears, like Tumble? Hands by your ears, and flap, flap, flap!", q=True, beat="goal", tag="copy me: flap your ears", pause=3.0,
      cam2=(760, 680, 1600), actors=[TU(420), MI(1150, 920)], hide=["zip"],
      fx=[("face", 0.02, "tumble", "happy"), FLAP("w:flap", 13), ("hop", "w:Tumble?", "milo"), ("trunk", "w:Hands", "tumble", -40, .5), ("hop", "w:flap,:2", "milo"), ("trunk", "w:flap!", "tumble", 0, .4), ("fly", "wait:0.4", "milo", 1200, 920, 1.2), ("trunk", "wait:0.8", "tumble", -50, .5), FLAP("wait:0.6", 9), ("hop", "wait:1.8", "milo"), ("trunk", "wait:2.2", "tumble", 0, .5)],
      words=[("w:flap,:1", "FLAP, FLAP!", .66, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .66, .31, .6, "pill")]),
    S("tallgrass", (1160, 660, 1500), "Where are the stripes? In the tall grass, or up in the sky?", q=True, beat="goal", tag="question: grass or sky", pause=3.2,
      cam2=(1160, 660, 1600), actors=[TU(680), ZG(1440)], hide=["milo"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "happy"), GRAZED(), ("signs", "w:grass,", ["GRASS", "SKY"], 0, "wait:1.8"), SWAY(0.1, "gw", 13), ZTAIL("wait:0.6", "zip", 5)]),
    # ------------------------------------------------------------ OBSTACLE 1: a shadow? Tumble's own shadow is dark all over
    S("tallgrass", TH("tallgrass", stage=AT), "Maybe it is a shadow! Shadows can move, too.", who="tumble", beat="obstacle1", tag="Tumble: is it a shadow",
      actors=AT, hide=["milo", "zip"], props=[GRASS(), prop("ts", A.tshadow, 1150, 680, .5, True)],
      fx=[("face", 0.02, "tumble", "happy"), GRAZED(), ("show", "w:shadow!", "ts"), ("trunk", "w:move,", "tumble", -40, .5), ("nod", "w:too.", "tumble")],
      words=[("w:shadow!", "A SHADOW?", .74, .74, .56, "pill")]),
    S("sandtrail", WIDE, "Tumble walks out, onto the sand. He looks at his own shadow. It is dark, all over. No white stripes!", trans="cut", beat="obstacle1", tag="his own shadow: dark all over",
      cam2=(1000, 600, 1600), actors=[TU(300), MI(1300, 500)], props=[prop("es", A.eshadow, 300, 935, 1.0)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 360, 2.6), ("to", 0.2, "#{p}es", {"x": "+=360", "duration": 2.6, "ease": "none"}, "his shadow comes along"),
          ("lookat", "w:shadow.", "tumble", 20), ("face", "w:dark,", "tumble", "wow"), ("fly", "w:all", "milo", 1660, 560, 1.4), ("lookat", "w:stripes!", "tumble", 0)],
      words=[("w:dark,", "DARK!", .66, .26, .7, "sun"), ("w:stripes!", "NO STRIPES", .66, .4, .56, "pill")]),
    S("sandtrail", (900, 680, 1300), "Does a shadow have white stripes? Yes, or no?", q=True, beat="obstacle1", tag="question: a shadow with stripes", pause=3.2,
      cam2=(900, 680, 1600), actors=[TU(660)], hide=["milo"], props=[prop("es", A.eshadow, 660, 935, 1.0)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), WAG("wait:0.6", 5)]),
    # ------------------------------------------------------------ OBSTACLE 2: a striped blanket? Tumble tiptoes closer: the stripes trot away
    S("tallgrass", MB("tallgrass", 820, stage=[MI(760, 520)]), "Maybe it is a blanket! A black and white blanket, in the grass!", beat="obstacle2", tag="Milo: a striped blanket",
      actors=[MI(760, 520)], hide=["tumble", "zip"], props=[prop("tb", A.tblanket, 1000, 360, .5, True)],
      fx=[("face", 0.02, "milo", "wow"), ("show", "w:blanket!:1", "tb"), ("hop", "w:blanket,", "milo"), ("face", "w:grass!", "milo", "happy")],
      words=[("w:blanket!:1", "A BLANKET?", .18, .72, .56, "pill")]),
    S("tallgrass", (1000, 640, 1700), "Tumble tiptoes closer, and closer... But trot, trot! The stripes trot away, through the grass!", trans="cut", beat="obstacle2", tag="tiptoe closer: the stripes trot away",
      cam2=(1100, 650, 1500), actors=[TU(300), ZG(1440)], hide=["milo"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "happy"), GRAZED(), ("walk", 0.2, "tumble", 260, 3.0), TIPTOE("w:closer,", 5), SWAY("w:trot,:1", "gw", 9), ("face", "w:trot,:1", "tumble", "wow"),
          ("walk", "w:trot,:1", "zip", 900, 3.0), ZTAIL("w:trot,:1", "zip", 9)],
      words=[("w:closer,", "CLOSER...", .62, .2, .6, "pill"), ("w:trot,:1", "TROT, TROT!", .62, .32, .62, "sun")]),
    S("tallgrass", TH("tallgrass", stage=[TU(560)]), "A blanket cannot trot! It's not a blanket.", who="tumble", beat="obstacle2", tag="Tumble: a blanket cannot trot",
      actors=[TU(560)], hide=["milo", "zip"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "wow"), FLAP("w:cannot", 5), ("face", "w:not", "tumble", "happy"), ("nod", "w:blanket.", "tumble")],
      words=[("w:trot!", "NO BLANKET!", .74, .24, .5, "pill")]),
    S("tallgrass", (760, 680, 1300), "Can you trot on the spot, like the stripes? Trot, trot, trot!", q=True, beat="obstacle2", tag="copy me: trot on the spot", pause=3.0,
      cam2=(760, 680, 1600), actors=[TU(420), MI(1150, 920)], hide=["zip"],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Trot,:1", "tumble"), ("hop", "w:trot!", "milo"), ("hop", "wait:0.8", "tumble"), ("hop", "wait:1.6", "milo"), WAG("wait:1.0", 7)],
      words=[("w:Trot,:1", "TROT, TROT!", .66, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .66, .31, .6, "pill")]),
    S("tallgrass", (900, 660, 1400), "Can a blanket trot away? Yes, or no?", q=True, beat="obstacle2", tag="question: can a blanket trot", pause=3.2,
      cam2=(900, 660, 1720), actors=[TU(560)], hide=["milo", "zip"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), SWAY(0.1, "gw", 11)]),
    # ------------------------------------------------------------ OBSTACLE 3: the reeds at the water hole? Green, and they only sway
    S("waterhole", WIDE, "Next, Tumble and Milo go to the water hole. Look! Something sways by the water. Is it the reeds?", trans="cut", beat="obstacle3", tag="the reeds by the water",
      cam2=(1100, 580, 1600), actors=[TU(300, WH), MI(160, 500)], props=[prop("rd", A.reeds, 1500, 940, 1.1)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 260, 2.4), ("fly", 0.3, "milo", 620, 520, 2.0), SWAY("w:Look!", "rd", 11), ("face", "w:sways", "tumble", "wow"), ("trunk", "w:reeds?", "tumble", -50, .5)],
      words=[("w:sways", "SWAY, SWAY", .66, .26, .56, "pill"), ("w:reeds?", "THE REEDS?", .66, .4, .6, "sun")]),
    S("waterhole", (1460, 680, 1000), "But the reeds are green. They just sway, in the wind. Sway, sway. No black and white stripes!", beat="obstacle3", tag="green reeds, no stripes",
      cam2=(1480, 690, 860), actors=[TU(560, WH)], hide=["tumble", "milo"], props=[prop("rd", A.reeds, 1500, 940, 1.1)],
      fx=[SWAY(0.1, "rd", 15)],
      words=[("w:green.", "GREEN!", .3 + .06, .3, .66, "sun"), ("w:stripes!", "NO STRIPES", .36, .44, .56, "pill")]),
    S("waterhole", (1100, 660, 1400), "Are the reeds green, or striped?", q=True, beat="obstacle3", tag="question: green or striped", pause=3.2,
      cam2=(1100, 660, 1720), actors=[TU(560, WH)], hide=["milo"], props=[prop("rd", A.reeds, 1500, 940, 1.1)],
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:green,", ["GREEN", "STRIPED"], 0, "wait:1.8"), SWAY(0.1, "rd", 13)]),
    # ------------------------------------------------------------ LOW MOMENT: every time he comes close, the stripes trot away (gentle: nobody cries, Milo stays)
    S("acacia", (900, 640, 1500), "Not a shadow. Not a blanket. Not the reeds. Every time Tumble comes close, the stripes trot away. Tumble feels a little sad.", trans="cut", beat="low", tag="Tumble a little sad",
      cam2=(900, 650, 1300), actors=[TU(340), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "sad"), ("walk", 0.2, "tumble", 140, 2.4), ("fly", "w:reeds.", "milo", 1330, 600, 1.4), ("trunk", "w:close,", "tumble", 10, .8), ("lookat", "w:away.", "tumble", 12), ("trunk", "w:sad.", "tumble", 20, .8)],
      words=[("w:sad.", "A LITTLE SAD", .7, .66, .56, "pill")]),
    S("acacia", TH("acacia", stage=[TU(480)]), "I came close, and the stripes went away. Maybe I will never see who it is.", who="tumble", beat="low", tag="Tumble: maybe never",
      actors=[TU(480)], hide=["milo"], fx=[("face", 0.02, "tumble", "sad"), ("trunk", "w:Maybe", "tumble", 20, .8)],
      words=[("w:never", "MAYBE NOT...", .72, .26, .6, "pill")]),
    S("acacia", (840, 660, 1300), "It's okay, Tumble. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(840, 670, 1150), actors=[TU(480), MI(1100, 600)],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1150, 950, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "tumble", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .75, .2, .54, "sun"), ("w:think,", "LET'S THINK!", .75, .29, .54, "pill")]),
    S("acacia", (800, 660, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(800, 660, 1600), actors=[TU(480)], hide=["milo"], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("trunk", "wait:1.0", "tumble", 20, .8)]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: everyone comes to the water hole: stand very still and wait
    S("acacia", TH("acacia", 960, 100, 30, stage=[TU(480)]), "I know! Everyone comes to the water hole, to drink. I will stand very, very still, by the water, and wait.", who="tumble", beat="solution", tag="Tumble's idea: still at the water hole",
      actors=[TU(480)], hide=["milo"], props=[BULB(1190, 640)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:drink.", "tumble", "happy"), FLAP("w:Everyone", 5), ("nod", "w:still,", "tumble"), ("trunk", "w:wait.", "tumble", 20, .6)],
      words=[("w:drink.", "THE WATER HOLE!", .74, .5, .46, "sun"), ("w:still,", "STAND STILL", .74, .62, .5, "pill")]),
    S("waterhole", WIDE, "So Tumble stands by the water hole, as still as a rock. Milo sits very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="Tumble stands still",
      cam2=(900, 600, 1500), actors=[TU(380, WH), MI(160, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.2, "tumble", 180, 1.8), ("fly", 0.4, "milo", 250, 700, 1.8), ("face", "w:Quiet,", "milo", "happy")],
      words=[("w:rock.", "STILL...", .56, .24, .62, "pill"), ("w:Quiet,", "QUIET...", .56, .36, .62, "sun")]),
    S("waterhole", (700, 680, 1300), "Can you stand very still, like Tumble? Still, still, still.", q=True, beat="solution", tag="copy me: stand still", pause=3.0,
      cam2=(700, 680, 1600), actors=WAIT,
      fx=[("face", 0.02, "tumble", "happy"), ("face", "w:still,:1", "milo", "happy")],
      words=[("w:still,:1", "STILL!", .78, .22, .7, "sun"), ("wait:0.4", "YOUR TURN!", .78, .33, .6, "pill")]),
    S("waterhole", WIDE, "Look! Out of the tall grass come stripes. One, two, three... a herd of zebras!", beat="solution", tag="the herd walks in",
      cam2=(1000, 560, 1800), actors=ARRIVE,
      fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:Look!", "zip", -1300, 3.4), ("walk", "w:Look!", "zara", -1300, 3.4), ("walk", "w:Look!", "zed", -1300, 3.4),
          ("face", "w:stripes.", "tumble", "wow"), ("face", "w:stripes.", "milo", "wow"), FLAP("w:herd", 5)],
      words=[("w:One,", "1, 2, 3!", .56, .2, .62, "pill"), ("w:herd", "ZEBRAS!", .56, .32, .8, "sun")]),
    S("waterhole", (1200, 640, 1500), "Whose stripes were in the tall grass? Zebras, or lions?", q=True, beat="solution", tag="question: zebras or lions", pause=3.2,
      cam2=(1200, 640, 1840), actors=MEET, hide=["milo"],
      fx=[("face", 0.02, "tumble", "wow"), ("signs", "w:Zebras,", ["ZEBRAS", "LIONS"], 0, "wait:1.8"), ZTAIL("wait:0.4", "zara", 5), ZTAIL("wait:1.0", "zed", 5)]),
    S("waterhole", (1450, 660, 1400), "The zebras bend down, and drink the cool water. Slurp, slurp!", beat="solution", tag="the zebras drink",
      cam2=(1450, 680, 1250), actors=MEET, hide=["milo", "tumble"],
      fx=DRINKALL("w:bend") + [ZTAIL("w:Slurp,:1", "zip", 5), ZTAIL("w:Slurp,:2", "zed", 5)],
      words=[("w:drink", "A DRINK!", .5, .22, .62, "sun"), ("w:Slurp,:1", "SLURP!", .5, .34, .66, "pill")]),
    S("waterhole", TH("waterhole", stage=[TU(540, WH)]), "Hello, zebras! So it was you, in the tall grass!", who="tumble", beat="solution", tag="Tumble: hello, zebras",
      actors=MEET, hide=["milo", "zip", "zara", "zed"], fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:Hello,", "tumble", -25, .5), FLAP("w:you,", 5), ("trunk", "w:grass!", "tumble", 0, .5)],
      words=[("w:Hello,", "HELLO!", .74, .24, .7, "sun"), ("w:you,", "IT WAS YOU!", .74, .38, .5, "pill")]),
    S("waterhole", (1450, 620, 1300), "And look closely! Their stripes are not the same. Each zebra has its very own stripes!", beat="solution", tag="look closely: each its own stripes",
      cam2=(1450, 630, 1240), actors=MEET, hide=["milo", "tumble"],
      fx=[("nod", "w:closely!", "zip"), ("nod", "w:same.", "zara"), ("nod", "w:own", "zed"), ZTAIL("w:Each", "zara", 5)],
      words=[("w:same.", "NOT THE SAME!", .5, .2, .48, "pill"), ("w:own", "ITS OWN STRIPES", .5, .29, .44, "sun")]),
    S("waterhole", (1450, 640, 1300), "Do all the zebras have the same stripes? Yes, or no?", q=True, beat="solution", tag="question: the same stripes", pause=3.2,
      cam2=(1450, 640, 1600), actors=MEET, hide=["milo", "tumble"],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ZTAIL("wait:0.4", "zip", 5), ZTAIL("wait:1.2", "zed", 5)]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 540, 1560), "Every zebra has its very own pattern of stripes. No two zebras are the same!", beat="fact", tag="fact: every zebra its own stripes",
      cam2=(960, 550, 1440), props=[prop("sb", A.stripeboard, 960, 780, .78)],
      fx=[("to", "w:own", "#{p}sb-a", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the first zebra bounces"),
          ("to", "w:pattern", "#{p}sb-b", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "the second zebra bounces"),
          ("to", "w:same!", "#{p}sb-ne", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the not-the-same sign pulses")],
      words=[("w:own", "ITS OWN STRIPES", .5, .2, .4, "sun")]),
    S("paper", (960, 600, 1300), "Does every zebra have its own stripes? Yes, or no?", q=True, beat="fact", tag="question: its own stripes", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.stripeboard, 960, 860, .66)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), ("to", "w:stripes?", "#{p}sb-ne", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the sign pulses")]),
    S("paper_blue", (960, 540, 1560), "Zebras live together, in a big group. A group of zebras is called a herd!", beat="fact", tag="fact: a herd",
      cam2=(960, 550, 1440), props=[prop("hl", A21.herdline, 960, 720, 1.2)],
      fx=[("to", "w:together,", "#{p}hl", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the herd pulses"),
          ("to", "w:herd!", "#{p}hl", {"y": -10, "duration": .2, "yoyo": True, "repeat": 5}, "the zebras bounce")],
      words=[("w:together,", "TOGETHER", .5, .26, .5, "pill"), ("w:herd!", "A HERD!", .5, .4, .66, "sun")]),
    S("paper_blue", (960, 600, 1300), "What is a group of zebras called? A herd, or a nest?", q=True, beat="fact", tag="question: herd or nest", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hl", A21.herdline, 960, 760, .9)],
      fx=[("signs", "w:herd,", ["HERD", "NEST"], 0, "wait:1.8"), ("to", "w:called?", "#{p}hl", {"y": -10, "duration": .2, "yoyo": True, "repeat": 9}, "the zebras bounce")]),
    S("paper_pink", (960, 540, 1560), "And zebras eat grass. Munch, munch, munch!", beat="fact", tag="fact: zebras eat grass",
      cam2=(960, 550, 1440), props=[prop("gb", A.grazeboard, 840, 790, .8)],
      fx=[("to", "w:eat", "#{p}gbz-neck", {"rotation": 46, "svgOrigin": "160 -400", "duration": .6, "ease": "power2.inOut"}, "the zebra bends down to the grass"),
          ("to", "w:Munch,:1", "#{p}gbz-neck", {"rotation": 40, "svgOrigin": "160 -400", "duration": .2, "yoyo": True, "repeat": 5}, "the zebra munches"),
          ("to", "w:grass.", "#{p}gb-g", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the grass pulses")],
      words=[("w:grass.", "GRASS!", .76, .3, .7, "sun"), ("w:Munch,:1", "MUNCH, MUNCH!", .76, .41, .5, "pill")]),
    S("paper_pink", (960, 600, 1300), "What do zebras eat? Grass, or fish?", q=True, beat="fact", tag="question: grass or fish", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("gb", A.grazeboard, 900, 860, .7)],
      fx=[("signs", "w:Grass,", ["GRASS", "FISH"], 0, "wait:1.8"), ("to", 0.1, "#{p}gbz-neck", {"rotation": 46, "svgOrigin": "160 -400", "duration": .6, "ease": "power2.inOut"}, "the zebra bends down to the grass")]),
    # ------------------------------------------------------------ WARM ENDING: friends at the water hole; the rhyme and the tune
    S("waterhole", WIDE, "All afternoon, Tumble and the zebras are friends, by the water hole. Tumble waves his trunk, and the zebras swish their tails!", trans="cut", beat="ending", tag="friends all afternoon",
      cam2=(1060, 580, 1720), actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("fly", 0.3, "milo", 1700, 560, 2.4), ("trunk", "w:waves", "tumble", -30, .5), ("trunk", "w:trunk,", "tumble", -10, .4), ("trunk", "w:zebras:2", "tumble", 0, .4),
          ZTAIL("w:swish", "zip", 7), ZTAIL("w:swish", "zara", 7), ZTAIL("w:swish", "zed", 7)],
      words=[("w:friends,", "FRIENDS!", .64, .2, .66, "sun"), ("w:swish", "SWISH, SWISH!", .64, .32, .54, "pill")]),
    S("waterhole", TH("waterhole", stage=[TU(540, WH)]), "Hooray! I met the zebras! Standing still was the best way!", who="tumble", beat="ending", tag="Tumble: I met the zebras",
      actors=MEET, hide=["milo", "zip", "zara", "zed"], fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Hooray!", "tumble"), ("trunk", "w:met", "tumble", -25, .5), ("trunk", "w:best", "tumble", 0, .5), FLAP("w:best", 5)],
      words=[("w:Hooray!", "HOORAY!", .8, .2, .8, "sun"), ("w:best", "THE BEST WAY!", .8, .32, .5, "pill")]),
    S("tallgrass", TH("tallgrass", 960, 100, 30, stage=[TU(420)]), RHYME, who="tumble", trans="cut", beat="ending", tag="the stripes rhyme",
      actors=[TU(420)], hide=["milo", "zip"], props=[GRASS()],
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:Stripes,:1", "tumble"), ("nod", "w:Black", "tumble"), ("hop", "w:Stand", "tumble"), FLAP("w:see,", 5), ("nod", "w:herd,", "tumble")],
      words=[("w:Stripes,:1", "STRIPES, STRIPES!", .74, .24, .46, "sun"), ("w:Black", "BLACK AND WHITE!", .74, .36, .44, "pill"), ("w:Stand", "STAND SO STILL!", .74, .48, .46, "sun")]),
    S("waterhole", (1000, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the stripes tune", cam2=(1160, 620, 1560),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("fly", TB(1), "milo", 1600, 560, 2.4), ("trunk", TB(2), "tumble", -30, .5), FLAP(TB(4), 5), ("trunk", TB(6), "tumble", 0, .5), ("fly", TB(6), "milo", 1760, 580, 2.4),
          ("hop", TB(8), "tumble"), ZTAIL(TB(3), "zip", 7), ZTAIL(TB(7), "zara", 7), ZTAIL(TB(11), "zed", 7), ("nod", TB(9), "zip"), ("nod", TB(10), "zara"), ("nod", TB(11), "zed"),
          ("fly", TB(11), "milo", 1640, 560, 2.0), ("hop", TB(14), "tumble")]
         + [("word", TB(0), "STRIPES!", {"x": 1060, "y": 360, "size": 70, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "BLACK AND WHITE!", {"x": 1060, "y": 360, "size": 54, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "SO STILL!", {"x": 1060, "y": 360, "size": 62, "cls": "pill", "hold": 1.9})]),
    S("waterhole", MB("waterhole", 820, stage=[MI(560, 600)]), "Tumble, you stood so still. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[TU(540, WH), MI(560, 600)] + HERD, hide=["tumble", "zip", "zara", "zed"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .3, .7, "sun")]),
    S("waterhole", (800, 660, 1400), "Do you remember? How did Tumble meet the zebras? By standing still, or by running fast?", q=True, beat="ending", tag="question: still or run", pause=3.2,
      cam2=(800, 660, 1720), actors=WAIT, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:standing", ["STILL", "RUN"], 0, "wait:1.8"), FLAP("wait:1.0", 5)]),
    S("paper_blue", (960, 600, 1300), "And what is a group of zebras called? A herd, or a flock?", q=True, beat="ending", tag="question: herd or flock", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hl", A21.herdline, 960, 760, .9)],
      fx=[("signs", "w:herd,", ["HERD", "FLOCK"], 0, "wait:1.8"), ("to", "w:called?", "#{p}hl", {"y": -10, "duration": .2, "yoyo": True, "repeat": 9}, "the zebras bounce")]),
    S("waterhole", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1080, 600, 1700),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:Stripes,:1", "tumble"), ("fly", "w:Black", "milo", 1680, 560, 2.2), ("trunk", "w:Stand", "tumble", -30, .5), ("trunk", "w:me!", "tumble", 0, .5),
          ZTAIL("w:Black", "zip", 5), ZTAIL("w:Stand", "zara", 5), ZTAIL("w:herd,", "zed", 5)],
      words=[("w:Stripes,:1", "STRIPES, STRIPES!", .5, .2, .46, "sun"), ("w:Black", "BLACK AND WHITE!", .5, .29, .42, "pill"), ("w:Stand", "STAND SO STILL!", .5, .38, .44, "sun")]),
    S("waterhole", (1060, 600, 1840), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1060, 600, 1760),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("hop", 0.6, "tumble"), ("fly", 1.0, "milo", 1680, 560, 1.8), ("trunk", 1.4, "tumble", -30, .5), ("trunk", 2.6, "tumble", 0, .5), ("hop", 3.2, "tumble"),
          ZTAIL(0.4, "zip", 5), ZTAIL(1.2, "zara", 5), ZTAIL(2.0, "zed", 5)],
      words=[(TB(3), "FRIENDS!", .5, .22, .8, "sun")]),
    S("savanna", (900, 620, 1600), "What a happy day, with a whole herd of new friends! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(920, 620, 1800), actors=[TU(620), MI(1200, 520)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:happy", "milo"), ("trunk", "w:See", "tumble", -60, .5), ("hop", "w:adventure,", "tumble"), ("fly", "w:herd", "milo", 1140, 560, 1.2)],
      words=[("w:friends!:1", "NEW FRIENDS!", .3, .2, .56, "sun"), ("w:See", "SEE YOU SOON!", .3, .3, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep47:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s["hide"]))[1]["cam2"]      # the wider end keeps the feet above the band too

# thumbnail (thumb.py): the promise: black and white stripes peeking over tall golden grass, Milo looking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep47": {"place": "tallgrass", "cam": (1420, 650, 820),
                "actors": [("milo", 1150, 640, .5, False, ""),
                           ("zebra", 1440, 935, .62, False, 'gsap.set("#P-neck",{rotation:85,svgOrigin:"160 -400"});')],
                "props": [(lambda q: A.grasswall(q, 1150), GW[0], GW[1], .58)],
                "words": [("PEEK-A-BOO!", 1500, 470, 96, "sun", -4)]},
}
