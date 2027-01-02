"""za_ep53 - Milo's Zoo Adventures: "Who Is Zooming Across the Savanna?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Milo, and a cheetah (a new drawing, no voice: it runs, stops, rests in the shade, swishes its tail).
A yellow, spotty blur zooms past Tumble's water hole, very fast, and Tumble wants to know who it is. Each time he and Milo look, the blur is far
away. Guess 1 (Milo's): the wind, blowing the grass? The wind is not yellow and has no spots. Guess 2 (Tumble's): the giraffe by the big tree?
She is busy eating leaves, she did not zoom anywhere, and she is very tall (the blur was low, by the grass). Guess 3: the zebras at the water
hole? Zebras have stripes; the blur had spots. Low moment: every time they look, the blur is far away; Tumble feels a little sad (never crying;
Milo stays). Then Tumble's OWN idea: it is so sunny and hot, maybe the fast friend will want some shade too, so he waits under the big tree,
very quiet and still, and watches. The blur comes, and stops in the shade: a cheetah, come to rest. Three fact boards with questions; Tumble SAYS
the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped: the cheetah never chases or catches anything, nobody
chases or touches the cheetah (Tumble waits, the cheetah comes to the shade by itself and rests there), the giraffe and the zebras go on eating
and drinking; the copy-me moves are on the spot (run on the spot, sway like the grass, be very still, swish your arm like a tail and turn round).
Changed from the premise: the order of the guesses (wind, giraffe, zebras) is the premise's; "the fastest runner of all the land animals" is
said on the first fact board as "the fastest runner of all the animals on land".

FACTS, read at the source on Dec 13 2026, about 9:15-9:20 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim, each quote under 125 characters):
 [SNZ]  Smithsonian's National Zoo, Cheetah (nationalzoo.si.edu/animals/cheetah; loaded live):
        "Built for breathtaking speed, the cheetah is the world's fastest land mammal."   "A black tear mark runs from the inner corner of each eye down to the mouth."
        "The cheetah's tail acts as a rudder for quick turning, counteracting its body weight."
        "Adults have yellow or tan short, coarse fur with solid black round or oval spots"   "Full sprints last about 20 seconds."
        "chase down prey across the African savanna"
 [NGK]  National Geographic Kids, Cheetah (kids.nationalgeographic.com/animals/mammals/facts/cheetah; loaded live):
        "Fastest mammal on land, the cheetah can reach speeds of 60 or perhaps even 70 miles"   "over short distances"
        "Bold black stripes streak like tears from the inner corners of their eyes down to both sides of their mouths"
        "Cheetahs are famous for their tawny coats covered in black spots"   "After a chase, a cheetah needs half an hour to catch its breath before it can eat."
        "Although they typically prefer open grasslands, cheetahs live in a range of habitats across eastern and southern Africa."
 [SDZ]  San Diego Zoo Wildlife Alliance, Cheetah (animals.sandiegozoo.org/animals/cheetah; loaded live):
        "As the fastest land mammal, cheetahs have unique adaptations"   "A cheetah's long tail acts as a rudder to help maintain direction"
        "run very fast for short distances"   "but prefer to rest when temperatures rise"
        "It takes about 20 minutes for its breathing and temperature to return to normal"
 [SW]   SeaWorld, Cheetah characteristics (seaworld.org/animals/all-about/cheetah/characteristics; loaded live):
        "acts as a counterbalance during sharp turns"   "The flattened tip of the tail also acts like a rudder to guide direction."
        "Black spots are set close together on the pelage"
 [NG]   National Geographic, Cheetah (nationalgeographic.com/animals/mammals/facts/cheetah; the reader's stored copy of Dec 12 2026):
        "The cheetah is the world's fastest land mammal."   "Bold black stripes streak like tears from the inner corners of their eyes down to both sides of their mouths"
        "The cat's light tail acts like a rudder"
 [PBS]  PBS Nature, Cheetah fact sheet (pbs.org/wnet/nature/blog/cheetah-fact-sheet; the reader's stored copy of Dec 9 2026):
        "They have distinctive black "tear marks" running from the inside corner of each eye to the mouth"
        "Their long tail acts as a rudder and helps with balance and steering."   "prefer to live in grasslands and open plains"
 [LS]   Live Science, Cheetahs (livescience.com/27319-cheetahs.html; the reader's stored copy, date not given): "Known as the fastest land animals"
        "they prefer to sleep and rest in tall grasses, under trees or on rocky outposts"
 Said as facts in the film (three fact boards, questions, recap): a cheetah is the fastest runner of all the animals on land [SNZ, NGK, SDZ; NG,
 LS, PBS stored]; a cheetah has black lines on its face, from its eyes down to its mouth [SNZ, NGK; NG, PBS stored]; a cheetah's long tail helps
 it turn when it runs fast [SNZ, SDZ, SW; NG, PBS stored]. Said by Milo: it has lots of black spots [SNZ, SW, NGK]; after a fast run, a cheetah
 needs a long rest [SDZ "It takes about 20 minutes for its breathing and temperature to return to normal", NGK "After a chase ... half an hour to
 catch its breath"]. Recap question: spots, not stripes [SNZ].
 NOT said as facts: speed figures (the pages give 60, 65 and 70 mph), what the tear marks are for (the pages say "may", "thought to"), hunting or
 what it eats (not in this story; the cheetah chases nothing), that cheetahs cannot roar, where in Africa they live, that a cheetah rests in the
 shade on purpose (Tumble's idea in the story; LS "rest ... under trees" is a stored copy and is not said as a fact).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep11                # the giraffe and zebra rigs
import art_za_ep13 as A13         # think_bulb
import art_za_ep21                # acacia, waterhole
import art_za_ep47 as A47         # tallgrass, grasswall
import art_za_ep53 as A           # the cheetah, the blur, the grass wind, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

SAV = {"savanna", "tallgrass", "acacia", "waterhole"}
GND = 930


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Tumble's, the cheetah's, the giraffe's or a zebra's feet would be inside the frame but
    under 78% of its height, the camera's middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46)."""
    if place not in SAV: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] in ("tumble", "ch", "gigi", "zip", "zara")]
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


EP = {"id": "za_ep53", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Who Is Zooming Across the Savanna?", "thumb_text": "SO SPEEDY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is zooming across the savanna? A yellow, spotty blur zooms past Tumble's water hole, very fast, and Tumble the baby "
                      "elephant wants to know who it is. Is it the wind? The giraffe? The zebras? Every time Tumble and Milo look, the blur is far "
                      "away. Then Tumble has his very own idea. A gentle savanna adventure for ages 2-6 about waiting quietly and watching, with "
                      "questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a cheetah is the fastest runner of all the animals on land, that it has black lines on its face from its "
                      "eyes down to its mouth, and that its long tail helps it turn when it runs fast.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo and Conservation Biology Institute (cheetah); National Geographic Kids "
                      "(cheetah); San Diego Zoo Wildlife Alliance (cheetah); SeaWorld (cheetah characteristics)."),
      "tags": ["cheetah", "cheetah for kids", "cheetah cartoon", "fastest animal for kids", "fastest land animal", "baby elephant", "elephant cartoon",
               "savanna animals for kids", "safari animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
GI = lambda x=1640, y=GND, s=.62, f=True: ("gigi", "giraffe", x, y, s, f)
Z1 = lambda x, y=925, s=.42, f=True: ("zip", "zebra", x, y, s, f)
Z2 = lambda x, y=925, s=.42, f=True: ("zara", "zebra2", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
CS = .62
CHE = lambda x, y=GND, s=CS, f=True: ("ch", "cheetah", x, y, s, f)
WH = 925
SHADE = 1480          # where the cheetah rests in the shade of the big acacia (its trunk is at x 1660)
TW = 580              # where Tumble waits in the shade (left of the small far acacia, so its crown is not on his head)
MEET = [TU(TW), CHE(SHADE), MI(1100, 900)]
STAGES = {
    "savanna": [TU(620), MI(1200, 470)],
    "tallgrass": [TU(560), MI(1100, 480)],
    "acacia": [TU(430), GI(), MI(1100, 640)],
    "waterhole": [TU(540, WH), MI(900, 480), Z1(1250), Z2(1600)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

EAR = "250 -590"
FLAP = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
SWAY = lambda at, n=5: ("to", at, "#{p}tumble-all", {"rotation": 3, "svgOrigin": "0 0", "duration": .45, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble sways")
LOOK = lambda at, a, who="tumble": ("lookat", at, who, a)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .55, True)
BLUR = lambda x, y=GND + 10, s=.9, pid="bl": prop(pid, A.blur, x, y, s)
WIND = lambda x, y, s=.9: prop("wd", A.grasswind, x, y, s, True)
GRASS = lambda x, w=700: prop("gw", A47.grasswall, x, GND + 20, .8)
CTAIL = lambda at, n=2: ("to", at, "#{p}ch-tail", {"rotation": 16, "svgOrigin": "-236 -330", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the cheetah swishes its tail")
TEAR = lambda at: ("to", at, "#{p}ch-tear", {"scale": 1.25, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the tear line pulses")
REST = lambda at: ("to", at, "#{p}ch-all", {"y": 60, "duration": .8, "ease": "sine.inOut"}, "the cheetah settles down to rest")
BREATHE = lambda at, n=5: ("to", at, "#{p}ch-all", {"scaleY": 1.03, "transformOrigin": "50% 100%", "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the cheetah breathes slowly")
MUNCH = lambda at, who="gigi", n=6: ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)
ZTAIL = lambda at, who="zip", n=5: ("to", at, "#{p}%s-tail" % who, {"rotation": 18, "svgOrigin": "-208 -390", "duration": .25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s swishes its tail" % who)


def RACE(at, dx=2200, d=1.3, pid="bl"):
    """the blur zooms across: it moves dx in d seconds and its pieces stretch"""
    return [("to", at, "#{p}%s_w" % pid, {"x": (f"+={dx}" if dx >= 0 else f"-={-dx}"), "duration": d, "ease": "power1.out"}, "the yellow blur zooms across"),
            ("to", at, "#{p}%s-a,#{p}%s-b,#{p}%s-c" % (pid, pid, pid), {"scaleX": 1.12, "transformOrigin": "50% 50%", "duration": .16, "yoyo": True, "repeat": 7, "stagger": .05}, "the blur stretches")]


def BLOW(at, n=3):
    return [("show", at, "wd"), ("fromto", at, "#{p}wd-in", {"x": -120}, {"x": 160, "duration": 1.4, "repeat": n - 1, "ease": "sine.inOut"}, "the wind blows over the grass")]


# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep33's (checked by listen.py there and in za_ep48 / za_ep51 / za_ep52; score_za_ep53 plays them under the hook): chord tones over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # zoom, zoom, across the grass, as fast as fast can be (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # spots and lines, and a long, long tail (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Zoom, zoom, across the grass, as fast as fast can be! Spots and lines, and a long, long tail: the cheetah, fast and free!"

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: a yellow, spotty blur zooms across the savanna
    S("savanna", WIDE, "Who is zooming across the savanna? Zoom! Something very fast!", beat="hook", tag="hook: a yellow blur zooms across",
      cam2=(960, 600, 1700), actors=[], props=[BLUR(520)],
      fx=RACE(0.3, 1000, 4.0),
      words=[("w:zooming", "WHO IS IT?", .5, .24, .7, "sun"), ("w:Zoom!", "ZOOM!", .5, .38, .8, "pill")]),
    S("savanna", (1100, 760, 1200), "Was it slow, or fast? Look, it is far away already!", q=True, beat="hook", tag="question: slow or fast", pause=3.2,
      cam2=(1100, 750, 1460), actors=[], props=[BLUR(1500, GND - 40, .32, "bf")],
      fx=[("signs", "w:slow,", ["SLOW", "FAST"], 1, "wait:1.8"), ("to", "w:far", "#{p}bf_w", {"x": "+=160", "duration": 2.4, "ease": "sine.inOut"}, "the blur goes far away")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tumble wants to know who it is
    S("waterhole", WIDE, "Hello, I'm Milo! This is Tumble, the baby elephant, and this is his water hole.", trans="cut", beat="goal", tag="Tumble's water hole",
      cam2=(960, 560, 1800), actors=[TU(700, WH), MI(1180, 440)],
      fx=[("hop", "w:Milo!", "milo"), ("hop", "w:Tumble,", "tumble"), FLAP("w:elephant,", 5), ("fly", "w:water", "milo", 1240, 470, 1.2)],
      words=[("w:Tumble,", "TUMBLE", .34, .3, .6, "pill")]),
    S("waterhole", TH("waterhole", stage=[TU(700, WH)]), "Something zoomed past my water hole, so fast! It was yellow, with spots! Who is it? I want to find out!", who="tumble", beat="goal", tag="Tumble: I want to find out",
      actors=[TU(700, WH)], fx=[("face", 0.02, "tumble", "wow"), LOOK("w:yellow,", 10), ("face", "w:want", "tumble", "happy"), FLAP("w:find", 5)],
      words=[("w:spots!", "SPOTS!", .74, .3, .66, "sun"), ("w:find", "LET'S FIND OUT!", .74, .46, .5, "pill")]),
    S("savanna", (900, 640, 1500), "Tumble and Milo walk across the savanna. But the yellow blur is far, far away.", trans="cut", beat="goal", tag="the blur is far away",
      cam2=(960, 640, 1400), actors=[TU(260), MI(800, 600)], props=[BLUR(1420, GND - 60, .3, "bf")],
      fx=[("walk", 0.3, "tumble", 300, 3.0), ("fly", 0.3, "milo", 1100, 860, 2.8), LOOK("w:blur", 12), ("to", "w:far,:1", "#{p}bf_w", {"x": "+=80", "duration": 2.0}, "the blur zooms further away"),
          ("face", "w:far,:2", "tumble", "wow")],
      words=[("w:far,:1", "FAR AWAY!", .8, .22, .56, "pill")]),
    S("savanna", (840, 640, 1300), "Can you zoom, like the fast friend? Run on the spot! Zoom, zoom, zoom!", q=True, beat="goal", tag="copy me: run on the spot", pause=3.0,
      cam2=(840, 650, 1500), actors=[TU(560), MI(1150, 900)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", "w:spot!", "tumble", 0, 2.4), ("hop", "w:Zoom,:2", "milo"), ("hop", "w:zoom,", "milo"), ("hop", "w:zoom!", "milo"),
          ("hop", "wait:0.4", "tumble"), ("hop", "wait:1.2", "milo"), ("hop", "wait:2.0", "tumble")],
      words=[("w:spot!", "ZOOM, ZOOM!", .76, .22, .54, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Milo's guess): the wind, blowing the grass?
    S("tallgrass", WIDE, "Maybe it was the wind, blowing the grass! Look, whoosh! The grass bends.", trans="cut", beat="obstacle1", tag="Milo: the wind",
      cam2=(900, 600, 1600), actors=[TU(360), MI(760, 500)], props=[WIND(1300, 760)],
      fx=BLOW("w:Look,", 3) + [("hop", "w:Maybe", "milo"), LOOK("w:grass!", 8), ("face", "w:bends.", "tumble", "wow")],
      words=[("w:wind,", "THE WIND?", .74, .22, .6, "pill"), ("w:whoosh!", "WHOOSH!", .74, .34, .62, "sun")]),
    S("tallgrass", MB("tallgrass", 900, stage=[MI(1100, 480)]), "But the wind is not yellow. And the wind has no spots! We cannot even see the wind.", beat="obstacle1", tag="the wind has no spots",
      actors=[MI(1100, 480)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:spots!", "milo"), ("hop", "w:see", "milo")],
      words=[("w:yellow.", "NOT YELLOW", .26, .34, .5, "pill"), ("w:spots!", "NO SPOTS!", .26, .5, .6, "sun")]),
    S("tallgrass", (700, 640, 1300), "Can you sway, like the grass in the wind? Sway, sway, sway!", q=True, beat="obstacle1", tag="copy me: sway like the grass", pause=3.0,
      cam2=(700, 650, 1500), actors=[TU(560), MI(1100, 900)],
      fx=[("face", 0.02, "tumble", "happy"), SWAY("w:sway,", 9), ("to", "w:Sway,", "#{p}milo_w", {"rotation": 12, "duration": .45, "yoyo": True, "repeat": 7, "transformOrigin": "50% 100%"}, "Milo sways"),
          ("hop", "w:sway!", "milo"), ("hop", "wait:0.6", "tumble"), ("hop", "wait:1.4", "milo"), ("hop", "wait:2.2", "tumble")],
      words=[("w:Sway,", "SWAY, SWAY!", .78, .22, .6, "sun"), ("wait:0.4", "YOUR TURN!", .78, .34, .56, "pill")]),
    S("tallgrass", (1100, 700, 1200), "Does the wind have spots? Yes, or no?", q=True, beat="obstacle1", tag="question: the wind with spots", pause=3.2,
      cam2=(1100, 690, 1500), actors=[], props=[WIND(1100, 720)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")] + BLOW("w:wind", 5)),
    # ------------------------------------------------------------ OBSTACLE 2 (Tumble's guess): the giraffe by the big tree?
    S("acacia", WIDE, "Next, they come to a big tree. And there is a giraffe, eating leaves, way up high.", trans="cut", beat="obstacle2", tag="a giraffe at the big tree",
      cam2=(1000, 560, 1760), actors=[TU(160), GI(), MI(560, 600)],
      fx=[("walk", 0.3, "tumble", 260, 2.6), ("fly", 0.4, "milo", 820, 560, 2.0), ("face", "w:giraffe,", "tumble", "wow"), MUNCH("w:eating", "gigi", 6)],
      words=[("w:giraffe,", "A GIRAFFE", .62, .24, .56, "pill")]),
    S("acacia", TH("acacia", stage=[TU(430)]), "Maybe it was the giraffe! Hello, giraffe. Were you zooming across the savanna?", who="tumble", beat="obstacle2", tag="Tumble: the giraffe?",
      actors=[TU(430)], fx=[("face", 0.02, "tumble", "wow"), LOOK("w:Hello,", 14), ("face", "w:Hello,", "tumble", "happy"), FLAP("w:savanna?", 5)],
      words=[("w:giraffe!", "THE GIRAFFE?", .74, .3, .56, "sun"), ("w:Hello,", "HELLO!", .74, .46, .6, "pill")]),
    S("acacia", (1500, 650, 1720), "But the giraffe did not zoom anywhere. She is busy, eating leaves. And she is very, very tall! The blur was low, by the grass.", beat="obstacle2", tag="the giraffe is busy and tall",
      cam2=(1500, 640, 1820), actors=[GI()],
      fx=[MUNCH(0.2, "gigi", 8), ("face", "w:busy,", "gigi", "happy"), MUNCH("w:tall!", "gigi", 6)],
      words=[("w:busy,", "BUSY", .3, .32, .62, "sun"), ("w:tall!", "SO TALL!", .3, .46, .62, "pill"), ("w:low,", "LOW", .3, .6, .62, "sun")]),
    S("acacia", (1440, 640, 1500), "Is the giraffe short, or tall?", q=True, beat="obstacle2", tag="question: short or tall", pause=3.2,
      cam2=(1440, 640, 1830), actors=[GI()],
      fx=[("signs", "w:short,", ["SHORT", "TALL"], 1, "wait:1.8"), MUNCH("w:giraffe", "gigi", 8)]),
    # ------------------------------------------------------------ OBSTACLE 3: the zebras at the water hole? Zebras have stripes
    S("waterhole", WIDE, "Then, two zebras trot to the water hole, for a drink. Maybe it was the zebras!", trans="cut", beat="obstacle3", tag="the zebras at the water hole",
      cam2=(1000, 580, 1760), actors=[TU(400, WH), MI(780, 480), Z1(1450), Z2(1800)],
      fx=[("walk", "w:trot", "zip", -200, 2.0), ("walk", "w:trot", "zara", -200, 2.2), ("face", "w:zebras!", "tumble", "wow"), ZTAIL("w:drink.", "zip"), ("hop", "w:Maybe", "milo")],
      words=[("w:zebras!", "THE ZEBRAS?", .64, .24, .6, "pill")]),
    S("waterhole", (1420, 640, 1100), "But look. Zebras have stripes, black and white. And the blur had spots!", beat="obstacle3", tag="zebras have stripes",
      cam2=(1420, 640, 1000), actors=[Z1(1250), Z2(1600)],
      fx=[ZTAIL("w:stripes,", "zip"), ZTAIL("w:white.", "zara"), ("face", "w:look.", "zip", "happy")],
      words=[("w:stripes,", "STRIPES", .5, .22, .56, "sun"), ("w:spots!", "NOT SPOTS", .5, .34, .5, "pill")]),
    S("waterhole", (1400, 640, 1300), "Do zebras have stripes, or spots?", q=True, beat="obstacle3", tag="question: stripes or spots", pause=3.2,
      cam2=(1400, 640, 1600), actors=[Z1(1250), Z2(1600)],
      fx=[("signs", "w:stripes,", ["STRIPES", "SPOTS"], 0, "wait:1.8"), ZTAIL("wait:0.6", "zara")]),
    # ------------------------------------------------------------ LOW MOMENT: Tumble a little sad (gentle: nobody cries, Milo stays)
    S("savanna", (800, 640, 1400), "Not the wind. Not the giraffe. Not the zebras. Every time they look, the blur is far away. Tumble feels a little sad.", beat="low", tag="Tumble a little sad",
      cam2=(820, 650, 1280), actors=[TU(560), MI(1000, 560)], props=[BLUR(1700, GND - 60, .26, "bf")],
      fx=[("face", 0.02, "tumble", "sad"), LOOK("w:wind.", -8), LOOK("w:giraffe.", 6), LOOK("w:zebras.", -4), ("fly", "w:Every", "milo", 1060, 880, 1.6),
          ("to", "w:far", "#{p}bf_w", {"x": "+=160", "opacity": 0, "duration": 1.6}, "the blur zooms away"), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .3, .22, .56, "pill")]),
    S("savanna", TH("savanna", 860, stage=[TU(620)]), "Maybe I will never see who it is.", who="tumble", beat="low", tag="Tumble: maybe never",
      actors=[TU(620)], fx=[("face", 0.02, "tumble", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .74, .4, .62, "pill")]),
    S("savanna", (860, 640, 1300), "It's okay, Tumble. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 650, 1200), actors=[TU(560), MI(1020, 860)],
      fx=[("face", 0.02, "tumble", "sad"), ("fly", 0.2, "milo", 1080, 900, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "tumble", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .78, .24, .54, "sun"), ("w:think,", "LET'S THINK!", .78, .34, .52, "pill")]),
    S("savanna", (740, 640, 1300), "How does Tumble feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(740, 640, 1600), actors=[TU(560)], fx=[("face", 0.02, "tumble", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: wait in the shade, quiet and still, and watch
    S("savanna", TH("savanna", 900, stage=[TU(620)]), "I know! It is so sunny, and hot. Maybe the fast friend will want some shade, too! So I will wait under the big tree. Very quiet, and still. And I will watch!", who="tumble", beat="solution", tag="Tumble's idea: wait in the shade",
      actors=[TU(620)], props=[BULB(1180, 560)],
      fx=[("face", 0.02, "tumble", "wow"), ("show", "w:know!", "bulb"), ("face", "w:shade,", "tumble", "happy"), LOOK("w:wait", 8), FLAP("w:quiet,", 3), ("hop", "w:watch!", "tumble")],
      words=[("w:shade,", "SHADE!", .74, .5, .6, "sun"), ("w:wait", "WAIT UNDER THE TREE", .74, .64, .42, "pill")]),
    S("acacia", WIDE, "So Tumble waits in the shade, under the big tree. He is very still. Milo is very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="Tumble waits in the shade",
      cam2=(1100, 600, 1680), actors=[TU(260), MI(1300, 600)],
      fx=[("face", 0.02, "tumble", "happy"), ("walk", 0.3, "tumble", TW - 260, 3.0), ("fly", 0.4, "milo", 1100, 900, 2.6), ("face", "w:Quiet,", "milo", "happy")],
      words=[("w:shade,", "IN THE SHADE", .56, .26, .52, "pill"), ("w:still.", "STILL...", .56, .36, .62, "sun")]),
    S("acacia", (780, 680, 1200), "Can you be very still, like Tumble? Still, still, still.", q=True, beat="solution", tag="copy me: be still", pause=3.0,
      cam2=(780, 690, 1460), actors=[TU(TW), MI(1100, 900)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", "w:Still,", "milo", "happy")],
      words=[("w:Still,", "STILL!", .8, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .8, .28, .56, "pill")]),
    S("acacia", WIDE, "And then, here comes the yellow blur again! Zoom! It runs across the grass, and it stops, right in the shade!", beat="solution", tag="the blur stops in the shade",
      cam2=(1000, 640, 1600), actors=MEET, props=[prop("bl", A.blur_l, 2560, GND + 10, .9)],
      fx=[("fromto", 0.02, "#{p}ch", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("face", "w:Zoom!", "tumble", "wow")]
         + RACE("w:Zoom!", -1080, 3.0) + [("to", "w:stops,", "#{p}ch", {"opacity": 1, "duration": .3}, "the blur stops: a big cat"),
                                        ("to", "w:stops,", "#{p}bl", {"opacity": 0, "duration": .5}, "the blur is gone"), LOOK("w:shade!", 10)],
      words=[("w:Zoom!", "ZOOM!", .5, .2, .66, "sun"), ("w:stops,", "STOP!", .5, .29, .62, "pill")]),
    S("acacia", (1350, 700, 1100), "It is a big cat, with lots of black spots, and a long tail. It is a cheetah!", beat="solution", tag="it is a cheetah",
      cam2=(1370, 690, 1040), actors=[CHE(SHADE)],
      fx=[CTAIL("w:tail.", 2), ("face", "w:cheetah!", "ch", "happy"), CTAIL("w:cheetah!", 2)],
      words=[("w:spots,", "SPOTS!", .2, .34, .56, "sun"), ("w:cheetah!", "A CHEETAH!", .2, .48, .46, "pill")]),
    S("acacia", (1000, 640, 1600), "Who was zooming across the savanna? A cheetah, or a hippo?", q=True, beat="solution", tag="question: cheetah or hippo", pause=3.2,
      cam2=(1000, 640, 1960), actors=MEET,
      fx=[("signs", "w:cheetah,", ["CHEETAH", "HIPPO"], 0, "wait:1.8"), CTAIL("wait:0.4", 2), ("face", "wait:0.4", "tumble", "happy")]),
    S("acacia", (1340, 690, 1000), "Look at its face. It has black lines, from its eyes down to its mouth! And its long tail helps it turn, when it runs.", beat="solution", tag="the tear lines and the tail",
      cam2=(1300, 660, 640), actors=[CHE(SHADE)],
      fx=[TEAR("w:lines,"), ("face", "w:mouth!", "ch", "happy"), CTAIL("w:tail", 3)],
      words=[("w:lines,", "BLACK LINES", .17, .34, .42, "sun"), ("w:turn,", "A LONG TAIL", .17, .48, .42, "pill")]),
    S("acacia", MB("acacia", 820, stage=[MI(1040, 520)]), "After a fast run, a cheetah needs a long rest. So it came to rest, in the shade!", beat="solution", tag="Milo: a long rest",
      actors=[MI(1040, 520)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:rest.", "milo"), ("hop", "w:shade!", "milo")],
      words=[("w:rest.", "A LONG REST", .26, .34, .54, "sun")]),
    S("acacia", TH("acacia", 1100, stage=[TU(TW)]), "So that was you! The fast friend on the savanna is a cheetah!", who="tumble", beat="solution", tag="Tumble: so that was you",
      actors=[TU(TW)], fx=[("face", 0.02, "tumble", "wow"), ("hop", "w:you!", "tumble"), ("face", "w:fast", "tumble", "happy"), FLAP("w:cheetah!", 5)],
      words=[("w:you!", "IT WAS YOU!", .74, .3, .56, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper", (960, 560, 1560), "A cheetah is the fastest runner, of all the animals on land! Zoom!", beat="fact", tag="fact: the fastest runner on land",
      cam2=(960, 560, 1440), props=[prop("sb", A.speedboard, 960, 820, .82)],
      fx=[("to", "w:fastest", "#{p}sb-ch", {"y": -16, "duration": .2, "yoyo": True, "repeat": 5}, "the cheetah bounds"),
          ("fromto", "w:runner,", "#{p}sb-sl", {"x": 60, "opacity": .3}, {"x": -40, "opacity": 1, "duration": .3, "repeat": 7, "yoyo": True}, "speed lines"),
          ("to", "w:Zoom!", "#{p}sb-ch", {"y": -12, "duration": .18, "yoyo": True, "repeat": 5}, "it runs")],
      words=[("w:fastest", "THE FASTEST!", .5, .22, .6, "pill"), ("w:Zoom!", "ZOOM!", .5, .34, .7, "sun")]),
    S("paper", (960, 600, 1300), "Who runs the fastest on land? A cheetah, or a turtle?", q=True, beat="fact", tag="question: cheetah or turtle", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sb", A.speedboard, 960, 860, .64)],
      fx=[("signs", "w:cheetah,", ["CHEETAH", "TURTLE"], 0, "wait:1.8"), ("to", "w:fastest", "#{p}sb-ch", {"y": -12, "duration": .2, "yoyo": True, "repeat": 9}, "it runs")]),
    S("paper_blue", (960, 560, 1560), "A cheetah has black lines, on its face. They go from its eyes, down to its mouth!", beat="fact", tag="fact: the black lines on its face",
      cam2=(960, 560, 1440), props=[prop("fb", A.faceboard, 960, 600, .74)],
      fx=[("to", "w:lines,", "#{p}fb-tl,#{p}fb-tr", {"scale": 1.12, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the lines pulse"),
          ("to", "w:mouth!", "#{p}fb-tl,#{p}fb-tr", {"scale": 1.12, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the lines pulse again")],
      words=[("w:lines,", "BLACK LINES", .5, .2, .56, "sun"), ("w:eyes,", "EYES", .18, .46, .5, "pill"), ("w:mouth!", "MOUTH", .82, .7, .5, "pill")]),
    S("paper_blue", (960, 600, 1300), "Where are the cheetah's black lines? On its face, or on its feet?", q=True, beat="fact", tag="question: face or feet", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fb", A.faceboard, 960, 700, .54)],
      fx=[("signs", "w:face,", ["FACE", "FEET"], 0, "wait:1.8"), ("to", "w:lines?", "#{p}fb-tl,#{p}fb-tr", {"scale": 1.12, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 7}, "the lines pulse")]),
    S("paper_pink", (960, 560, 1560), "A cheetah's long tail helps it turn, when it runs fast. Swish, and turn!", beat="fact", tag="fact: the tail helps it turn",
      cam2=(960, 560, 1440), props=[prop("tn", A.turnboard, 960, 820, .82)],
      fx=[("fromto", "w:tail", "#{p}tn-tail", {"opacity": .2}, {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 5}, "the tail swishes"),
          ("fromto", "w:turn,", "#{p}tn-arr", {"opacity": .3}, {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 5}, "the curved arrow"),
          ("to", "w:Swish,", "#{p}tn-tail", {"x": -30, "duration": .25, "yoyo": True, "repeat": 3}, "swish")],
      words=[("w:tail", "A LONG TAIL", .3, .7, .5, "pill"), ("w:turn!", "TURN!", .78, .7, .7, "sun")]),
    S("paper_pink", (960, 600, 1300), "What helps the cheetah turn? Its tail, or its ears?", q=True, beat="fact", tag="question: tail or ears", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("tn", A.turnboard, 960, 860, .64)],
      fx=[("signs", "w:tail,", ["TAIL", "EARS"], 0, "wait:1.8"), ("fromto", "w:turn?", "#{p}tn-tail", {"opacity": .2}, {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 9}, "the tail swishes")]),
    S("acacia", (900, 680, 1300), "Can you swish your arm, like a long tail? Swish, swish, and turn around!", q=True, beat="fact", tag="copy me: swish and turn", pause=3.0,
      cam2=(900, 690, 1560), actors=[TU(TW), MI(1100, 900)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Swish,", "milo"), ("to", "w:around!", "#{p}milo_w", {"rotation": 360, "duration": 1.0, "transformOrigin": "50% 50%"}, "Milo turns round"),
          FLAP("w:swish,", 5), ("hop", "wait:0.8", "tumble"), ("hop", "wait:1.8", "milo")],
      words=[("w:Swish,", "SWISH!", .84, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .84, .38, .56, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: friends in the shade; the rhyme and the tune
    S("acacia", (1000, 620, 1700), "Now the cheetah rests in the shade, and Tumble rests, in the shade too. Two new friends, under the big tree!", trans="cut", beat="ending", tag="Tumble and the cheetah in the shade",
      cam2=(1040, 620, 1600), actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), REST("w:rests"), BREATHE("w:Tumble", 6), FLAP("w:friends,", 3), ("hop", "w:friends,", "milo"), CTAIL("w:tree!", 2)],
      words=[("w:rests", "REST...", .52, .22, .6, "pill"), ("w:friends,", "FRIENDS!", .52, .32, .62, "sun")]),
    S("acacia", TH("acacia", 1100, stage=[TU(TW)]), "Hooray! I met the cheetah! Waiting quietly, in the shade, was the best way!", who="tumble", beat="ending", tag="Tumble: I met the cheetah",
      actors=[TU(TW)], fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Hooray!", "tumble"), FLAP("w:cheetah!", 5), LOOK("w:best", 8)],
      words=[("w:Hooray!", "HOORAY!", .74, .3, .7, "sun")]),
    S("acacia", TH("acacia", 1100, stage=[TU(TW)]), RHYME, who="tumble", beat="ending", tag="the cheetah rhyme",
      actors=[TU(TW)], fx=[("face", 0.02, "tumble", "happy"), LOOK("w:Zoom,:1", 12), LOOK("w:grass,", -6), FLAP("w:Spots", 3), LOOK("w:tail", 10), ("hop", "w:free!", "tumble")],
      words=[("w:Zoom,:1", "ZOOM, ZOOM!", .74, .26, .52, "sun"), ("w:Spots", "SPOTS AND LINES!", .74, .4, .44, "pill"), ("w:free!", "FAST AND FREE!", .74, .56, .46, "sun")]),
    S("acacia", (1000, 620, 1840), who="", sing=SING_PLAY, beat="song", tag="song: the cheetah tune", cam2=(1020, 620, 1740),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("hop", TB(1), "milo"), CTAIL(TB(2), 2), FLAP(TB(4), 3), ("hop", TB(4), "tumble"), ("hop", TB(5), "milo"),
          CTAIL(TB(7), 2), ("hop", TB(10), "tumble"), ("hop", TB(11), "milo"), FLAP(TB(12), 3), ("hop", TB(13), "tumble")]
         + [("word", TB(0), "ZOOM, ZOOM!", {"x": 620, "y": 300, "size": 62, "cls": "sun", "hold": 4.0}),
            ("word", TB(8), "SPOTS AND LINES!", {"x": 620, "y": 300, "size": 54, "cls": "pill", "hold": 4.0})]),
    S("acacia", MB("acacia", 820, stage=[MI(1040, 520)]), "Tumble, you waited quietly, in the shade. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[MI(1040, 520)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quietly,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .26, .34, .66, "sun")]),
    S("acacia", (1000, 660, 1600), "Do you remember? How did Tumble meet the cheetah? By waiting quietly, or by running after it?", q=True, beat="ending", tag="question: wait or run", pause=3.2,
      cam2=(1000, 660, 1960), actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("signs", "w:waiting", ["WAIT", "RUN"], 0, "wait:1.8"), CTAIL("wait:0.6", 2)]),
    S("acacia", (1400, 700, 1000), "And what does a cheetah have, all over its coat? Spots, or stripes?", q=True, beat="ending", tag="question: spots or stripes", pause=3.2,
      cam2=(1400, 700, 1300), actors=[CHE(SHADE)],
      fx=[("signs", "w:Spots,", ["SPOTS", "STRIPES"], 0, "wait:1.8"), CTAIL("w:coat?", 2), ("face", "wait:0.4", "ch", "happy")]),
    S("acacia", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1720),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), CTAIL("w:Zoom,:1", 2), ("hop", "w:fast:1", "milo"), FLAP("w:Spots", 3), CTAIL("w:tail", 2), ("hop", "w:free!", "tumble")],
      words=[("w:Zoom,:1", "ZOOM, ZOOM!", .3, .24, .5, "sun"), ("w:Spots", "SPOTS AND LINES!", .3, .34, .44, "pill")]),
    S("acacia", (1000, 600, 1840), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1000, 600, 1760),
      actors=MEET,
      fx=[("face", 0.02, "tumble", "happy"), ("hop", 0.6, "tumble"), ("hop", 1.0, "milo"), CTAIL(1.4, 2), FLAP(2.0, 3), ("hop", 3.2, "tumble")],
      words=[(TB(3), "FRIENDS!", .3, .24, .62, "sun")]),
    S("waterhole", (940, 600, 1640), "What a sunny day, with a fast new friend! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(940, 600, 1840), actors=[TU(700, WH), MI(1250, 900)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:sunny", "milo"), FLAP("w:fast", 5), ("hop", "w:See", "tumble"), ("hop", "w:adventure,", "milo")],
      words=[("w:friend!", "A NEW FRIEND!", .76, .24, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep53:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"]))[1]["cam2"]      # the wider end keeps the feet above the band too

# thumbnail (thumb.py): the promise: the cheetah running flat out across the golden grass, Tumble watching; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep53": {"place": "savanna", "cam": (960, 540, 1920),
                "actors": [("tumble", 1680, 1010, .55, True, "")],
                "props": [(A.cheetah_thumb, 760, 960, 1.08)],
                "words": [("SO SPEEDY!", 640, 200, 140, "sun", -5)]},      # first version: the cheetah's front paw on Tumble's trunk, Tumble cut at the bottom
}
