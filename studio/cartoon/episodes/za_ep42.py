"""za_ep42 - Milo's Zoo Adventures: "Who Has a Long Swirly Tooth in the Sea?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub and a narwhal.
A long, swirly spike pokes up out of the icy water near the edge of Poppy's sea ice, and Poppy and Milo want to know whose it is.
Obstacle 1: is it an icicle? Icicles hang down from the wall of ice and stay in one place; the spike points up and moves, and when they go
closer it slips under the water. Obstacle 2: is it a stick floating by? A stick floats flat; the spike stands up tall; Milo flies closer
and it slips under again. Obstacle 3: is it a fish? A little fish jumps and is gone; the spike is long and thin; Poppy hurries along the ice
and it is gone again. Low moment: Poppy is a little sad ("maybe I will never know whose it is"; never crying; Milo stays with her). Then
Poppy has her own idea: every time they come close it goes away, so she will keep very still at the edge of the ice and wait for it to come
to her. The spike comes closer, and up comes a round grey head and a spotted back: a narwhal. Milo tells her the long tusk is a tooth. In
the evening the narwhal comes up again to say hello. Poppy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying
or trapped: the narwhal is never chased, touched or cornered (it comes when Poppy is still), the tusk never points at anybody, and the
children's copy-me moves are on the spot (stand up tall with your arms up, keep still, draw a swirl in the air). The narwhal has no voice.

FACTS, read at the source on Dec 8 2026, about 3:25-3:30 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [WWF]  WWF, Unicorn of the Sea: Narwhal Facts (worldwildlife.org/stories/unicorn-of-the-sea-narwhal-facts; the reader's stored copy, retrieval date unknown):
   "The narwhal tusk—most commonly found on males—is actually an enlarged tooth with sensory capability and up to 10 million nerve endings inside."
   "The spiraled tusk juts from the head and can grow as long as 10 feet."
   "Unlike some whale species that migrate, narwhals spend their lives in the Arctic waters of Canada, Greenland, Norway, and Russia."
   "This unique-looking, toothed whale spends its life in Arctic waters."   "Cracks in the sea ice above allow them to pop up for air when they need it."
   "Newborns are blue-gray, juveniles are blue-black, and adults are a mottled gray. Old narwhals are nearly all white."
 [OC]   Ocean Conservancy, What Exactly IS a Narwhal Tusk? (oceanconservancy.org/blog/2019/03/08/exactly-narwhal-tusk/, loaded fully):
   "Firstly, the narwhal's tusk is actually an overgrown spiralized tooth and it's one of only two teeth they'll ever possess."
   "Narwhals are, arguably, one of the most enigmatic species of the Arctic Ocean."
 [NOAA] NOAA Ocean Explorer, ocean fact on the narwhal (oceanexplorer.noaa.gov/?p=1804, loaded fully):
   "A narwhal is a medium-sized, toothed whale that is only found in Arctic waters."
   "male narwhals have a single long, straight tooth (or tusk) that protrudes two to three meters out of the upper left jaw."
   "The tooth grows in a counterclockwise spiral."   "Narwhals have a black and white mottled skin pattern and are white underneath."
 [UAF]  University of Alaska Fairbanks Geophysical Institute, Alaska Science Forum, The Twists of the Narwhal's Horn (gi.alaska.edu/alaska-science-forum/twists-narwhals-horn, loaded fully; an article of 1988):
   "Modern zoologists know they are not horns but modified teeth, akin to walrus tusks"   "As it grows, it forms a continued solid spiral"
   "keeping to high Arctic waters where tourists seldom go."
 Said as facts in the film (three fact boards, questions, recap): a narwhal's long tusk is a tooth [WWF, OC, NOAA, UAF]; the tusk grows in a
 spiral [NOAA "grows in a counterclockwise spiral", UAF, WWF "spiraled", OC "spiralized"]; narwhals are whales and live in the cold Arctic
 sea [NOAA "toothed whale that is only found in Arctic waters", WWF, OC "Arctic Ocean", UAF].
 TAKEN OUT (the theme's line, no page read today says it): "a tooth that grows out through its lip". The film says only that the tusk is a
 tooth. NOT said as facts: which narwhals have a tusk (mostly males: the film's narwhal is "it" and "a narwhal"), how long the tusk gets,
 what the tusk is for, what narwhals eat, how they breathe. That the narwhal comes up beside Poppy and comes back in the evening is the
 story's. The narwhal's grey spotted back and white underside are drawn from [WWF] and [NOAA]; the rest of the drawing is in art_za_ep42.py.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"], bear_belly
import art_za_ep13 as A13         # think_bulb
import art_zc_ep13 as C13         # water_front, splash
import art_zc_ep18 as A18         # snowflake
import art_zc_ep27 as A27         # arctic_sea, sea_glass
import art_za_ep34 as A34         # iceedge, iceedge_eve
import art_za_ep42 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .3; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-41."""
    ws = kw.pop("words", ())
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

EP = {"id": "za_ep42", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Has a Long Swirly Tooth in the Sea?", "thumb_text": "UNICORN?!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has a long, swirly tooth in the sea? Something long and swirly pokes up out of the icy water, and Poppy the polar bear cub "
                      "wants to know whose it is. Is it an icicle? A stick floating by? A little fish? Every time Poppy and Milo come close, it "
                      "slips back under the water! Then Poppy has her very own idea. A gentle Arctic adventure for ages 2-6 about keeping still "
                      "and waiting, with questions to answer, moves to copy, swirls to count and a little tune.\n"
                      "Kids see that a narwhal's long tusk is a tooth, that the tusk grows in a spiral, and that narwhals are whales that live in "
                      "the cold Arctic sea.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNOAA Ocean Explorer (narwhal ocean fact); WWF (Unicorn of the Sea: Narwhal Facts); Ocean Conservancy "
                      "(What Exactly Is a Narwhal Tusk?); University of Alaska Fairbanks Geophysical Institute (The Twists of the Narwhal's Horn)."),
      "tags": ["narwhal", "narwhal for kids", "narwhal cartoon", "narwhal tusk", "unicorn of the sea", "polar bear cub", "polar bear for kids",
               "arctic animals for kids", "whales for kids", "sea animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GND, IS, SY, GA = 858, A34.ICE_SEA, A27.SEA_Y, 930          # the top of the ice shelf, its water line (905), the water line of "arctic_sea" (600), the snowy shore
NX = 1560                                                    # where the narwhal comes up beside the ice edge
PB = lambda x, y=GND, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GND + 60, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping still
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "iceedge": [PB(760), MI(420, 520)],
    "icewall": [PB(840), MI(1240, 560)],
    "arctic_sea": [MI(420, 330)],
    "arctic": [PB(620, GA), MI(1000, 520)],
    "iceedge_eve": [PL(700), MI(330, 560)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=840, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

WATER = lambda: prop("wf", C13.water_front, 2580, IS, 1.0)                    # the sea in front, from the shelf's edge to the right
NAR = lambda x=NX, y=IS, s=1.0: prop("nar", A.narup, x, y, s)                 # the narwhal coming up (cut off at the water line)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
ICI = lambda x=590, y=372, s=1.0: prop("ici", A.icicles, x, y, s)
STICK = lambda x=1300, y=IS + 4, s=.9: prop("stk", A.stick, x, y, s)
FISH = lambda x, y, s=.9: prop("fi", A.fish, x, y, s, True)
SPLASH = lambda x, y, s=.5: prop("sp", C13.splash, x, y, s, True)
GLASS = lambda: prop("gl", A27.sea_glass, 960, SY, 1.0)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)
TUSK, GONE = A.UP_TUSK, A.UP_GONE
def AT(y, rip=1): return [("fromto", 0.02, "#{p}nar-in", {"y": y}, {"y": y, "duration": .05}, ""), ("fromto", 0.02, "#{p}nar-rip", {"opacity": rip}, {"opacity": rip, "duration": .05}, "")]
def RISE(at, y=TUSK, d=1.2, what="the long, swirly spike comes up out of the water"):
    return [("to", at, "#{p}nar-rip", {"opacity": 1, "duration": .2}, ""), ("to", at, "#{p}nar-in", {"y": y, "duration": d, "ease": "sine.inOut"}, what)]
def SINK(at, d=.7): return [("to", at, "#{p}nar-in", {"y": GONE, "duration": d, "ease": "sine.in"}, "the spike slips under the water"), ("to", at, "#{p}nar-rip", {"opacity": 0, "duration": .5, "delay": d}, "")]
def BOB(at, n=3, a=-18): return [("to", at, "#{p}nar-bob", {"y": a, "duration": .45, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "it bobs in the water")]
def DRIFT(at, dx, d=2.0): return [("to", at, "#{p}nar_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, "it moves through the water")]
def SPL(at, n=2): return [("fromto", at, "#{p}sp_w", {"opacity": 0}, {"opacity": 1, "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "a little splash")]
def DRIP(at, n=3): return [("fromto", at, "#{p}ici-d", {"y": 0, "opacity": 1}, {"y": 330, "opacity": 0, "duration": .7, "ease": "power1.in", "repeat": n - 1, "repeatDelay": .25}, "a drop falls from the icicle")]
def JUMP(at, dx=300, h=-230, d=1.1):
    return [("fromto", at, "#{p}fi_w", {"opacity": 0}, {"opacity": 1, "duration": .1}, "a little fish jumps"), ("to", at, "#{p}fi", {"x": dx, "duration": d, "ease": "none"}, ""),
            ("to", at, "#{p}fi", {"y": h, "duration": d / 2, "yoyo": True, "repeat": 1, "ease": "sine.out"}, ""), ("fromto", at, "#{p}fi", {"rotation": -35}, {"rotation": 35, "duration": d, "ease": "none"}, ""),
            ("to", at, "#{p}fi_w", {"opacity": 0, "duration": .1, "delay": d}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there; score_za_ep42 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # swirly, swirly tooth, in the cold, blue sea (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # I keep very still, and I wait, and see (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Swirly, swirly tooth, in the cold, blue sea. Whose can it be? Whose can it be? I keep very still, and I wait, and see. A narwhal comes up, and says hello to me!"

HOOK = [PB(760), MI(1790, 640)]
EDGE = [PB(760), MI(420, 560)]
WALL = [PB(840), MI(1240, 600)]
SHORE = [PB(620, GA), MI(1000, 560)]
WAIT = [PL(700), MI(330, 600)]
MEET = [PB(740), MI(420, 520)]
EVE = [PL(700), MI(330, 600)]
EVE_UP = [PB(740), MI(420, 560)]
COUNT = ("One,", "two,", "three,", "four,", "five!")

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: a long, swirly spike out of the water
    S("iceedge", (1180, 660, 1500), "Who has a long, swirly tooth in the sea? Look! Something long, and swirly, in the water! Whose is it?", beat="hook", tag="hook: the swirly spike",
      cam2=(1240, 680, 1340), actors=HOOK, props=[WATER(), NAR()],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "wow"), LOOK(0.3, 4), ("fly", 0.4, "milo", 1740, 600, 2.4), LOOK("w:Look!", -4), ("hop", "w:Look!", "poppy"), ("fly", "w:Something", "milo", 1800, 660, 2.0), LOOK("w:Whose", 4)]
         + BOB(0.2, 4) + DRIFT("w:Look!", -60, 2.4) + BOB("w:water!", 3),
      words=[("w:long,", "WHO?", .36, .22, .9, "sun"), ("w:swirly,:2", "LONG AND SWIRLY!", .42, .36, .5, "pill"), ("w:Whose", "WHOSE IS IT?", .42, .22, .6, "sun")]),
    S("iceedge", (1330, 660, 1150), "Is it long, or short?", q=True, beat="hook", tag="question: long or short", pause=3.2,
      cam2=(1300, 660, 1500), actors=HOOK, hide=["milo"], props=[WATER(), NAR(NX - 60)],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "wow"), ("signs", "w:long,", ["LONG", "SHORT"], 0, "wait:1.8"), LOOK("wait:0.8", 4)] + BOB(0.2, 3) + BOB("wait:0.6", 3)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to know whose it is
    S("iceedge", (1000, 620, 1800), "Hello, I'm Milo! This is Poppy, the polar bear cub. And that is a long, swirly spike, in the icy sea.", trans="cut", beat="goal", tag="Poppy and the spike",
      cam2=(1060, 640, 1640), actors=EDGE, props=[WATER(), NAR()],
      fx=AT(TUSK) + [("hop", "w:Milo!", "milo"), ("nod", "w:Poppy,", "poppy"), ("fly", "w:that", "milo", 1060, 500, 1.8), LOOK("w:spike,", 4)] + BOB("w:that", 4),
      words=[("w:Poppy,", "POPPY", .4, .74, .6, "pill"), ("w:spike,", "A SWIRLY SPIKE!", .74, .26, .5, "sun")]),
    S("iceedge", PC("iceedge", 860, stage=EDGE), "What is that? Whose is it? I want to find out!", who="poppy", beat="goal", tag="Poppy: I want to find out",
      actors=EDGE, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Whose", 6), ("face", "w:want", "poppy", "happy"), ("hop", "w:find", "poppy")],
      words=[("w:Whose", "WHOSE?", .3, .22, .8, "sun"), ("w:find", "LET'S FIND OUT!", .3, .38, .5, "pill")]),
    S("paper_blue", (960, 540, 1500), "Look at all the swirls! Let's count them. One, two, three, four, five!", q=True, beat="goal", tag="count the swirls", pause=1.0,
      cam2=(960, 540, 1700), props=[prop("tb", A.tuskbig, 960, 600, 1.0)],
      fx=[("fromto", 0.02, ",".join(f"#{{p}}tb-g{k}" for k in range(5)), {"opacity": .35}, {"opacity": .35, "duration": .1}, "")]
         + [("to", f"w:{w}", f"#{{p}}tb-g{k}", {"opacity": 1, "stroke": "#ff8c2a", "strokeWidth": 26, "duration": .25}, "a swirl lights up" if k == 0 else "") for k, w in enumerate(COUNT)],
      words=[("w:swirls!", "SWIRLS!", .5, .24, .8, "sun")] + [(f"w:{w}", str(k + 1), .656 - k * .112, .72, .8, "sun") for k, w in enumerate(COUNT)]),
    # ------------------------------------------------------------ OBSTACLE 1: an icicle? Icicles hang down and stay; the spike points up and moves
    S("icewall", (1000, 560, 1800), "Maybe it is an icicle! Poppy knows icicles. They hang from the big wall of ice.", trans="cut", beat="obstacle1", tag="an icicle?",
      cam2=(900, 560, 1560), actors=[PB(1180), MI(1500, 640)], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", -330, 3.2), ("fly", 0.4, "milo", 1180, 420, 2.4), LOOK("w:They", -12)] + DRIP("w:hang", 2),
      words=[("w:icicle!", "AN ICICLE?", .66, .24, .6, "sun"), ("w:hang", "ICICLES!", .66, .38, .56, "pill")]),
    S("icewall", (700, 600, 1100), "An icicle hangs down. And it stays in one place. Drip, drip, drip!", beat="obstacle1", tag="icicles hang down",
      cam2=(680, 580, 980), actors=WALL, hide=["milo"], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -14), ("nod", "w:stays", "poppy"),
          ("to", "w:hangs", "#{p}ici", {"scaleY": 1.08, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 3}, "the icicles pulse")] + DRIP("w:Drip,", 3),
      words=[("w:down.", "DOWN!", .72, .3, .8, "sun"), ("w:Drip,", "DRIP, DRIP!", .72, .46, .6, "pill")]),
    S("iceedge", (1380, 640, 1300), "But the swirly spike points up. And it moves! It is not an icicle.", beat="obstacle1", tag="the spike points up and moves",
      cam2=(1320, 650, 1160), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), NAR(NX + 60)],
      fx=AT(TUSK) + BOB(0.2, 3) + DRIFT("w:moves!", -200, 2.2) + BOB("w:not", 2),
      words=[("w:up.", "UP!", .3, .34, .9, "sun"), ("w:moves!", "IT MOVES!", .32, .52, .6, "pill"), ("w:not", "NOT AN ICICLE!", .64, .24, .5, "pill")]),
    S("iceedge", (1180, 660, 1500), "Poppy and Milo go a little closer. And, splash! It slips under the water.", beat="obstacle1", tag="it slips under the water",
      cam2=(1240, 680, 1340), actors=[PB(600), MI(420, 600)], props=[WATER(), NAR(NX - 140), SPLASH(NX - 200, IS)],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 160, 2.2), ("fly", 0.3, "milo", 1100, 520, 2.4), ("face", "w:splash!", "poppy", "wow")] + SINK("w:splash!") + SPL("w:splash!"),
      words=[("w:closer.", "CLOSER...", .44, .24, .6, "pill"), ("w:slips", "GONE!", .72, .4, .8, "sun")]),
    S("icewall", (720, 600, 1150), "Does an icicle hang down, or point up?", q=True, beat="obstacle1", tag="question: down or up", pause=3.2,
      cam2=(760, 600, 1450), actors=WALL, hide=["milo"], props=[WATER(), ICI()],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -12), ("signs", "w:down,", ["DOWN", "UP"], 0, "wait:1.8")] + DRIP("wait:0.4", 2)),
    # ------------------------------------------------------------ OBSTACLE 2: a stick floating by? A stick floats flat; the spike stands up tall
    S("iceedge", WIDE, "Maybe it is a stick, floating by! Look, here comes a stick. And there is the spike again!", trans="cut", beat="obstacle2", tag="a stick?",
      cam2=(1060, 580, 1700), actors=[PB(700), MI(420, 520)], props=[WATER(), NAR(NX + 160), STICK(1900)],
      fx=AT(GONE, 0) + [("face", 0.02, "poppy", "happy"), ("to", 0.2, "#{p}stk_w", {"x": "-=640", "duration": 4.6, "ease": "sine.out"}, "a stick floats by"), LOOK("w:Look,", 6), ("fly", "w:Look,", "milo", 1040, 470, 2.0)]
         + RISE("w:there") + [("face", "w:spike", "poppy", "wow")],
      words=[("w:stick,", "A STICK?", .34, .24, .62, "sun"), ("w:spike", "THERE!", .86, .3, .7, "pill")]),
    S("iceedge", (1450, 700, 1150), "A stick floats flat, on top of the water. But the spike stands up tall! It is not a stick.", beat="obstacle2", tag="flat and tall",
      cam2=(1480, 690, 1020), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), NAR(NX + 160), STICK(1260)],
      fx=AT(TUSK) + [("to", "w:flat,", "#{p}stk", {"y": -10, "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the stick bobs flat on the water")] + BOB("w:stands", 4, -26),
      words=[("w:flat,", "FLAT", .3, .5, .8, "pill"), ("w:tall!", "TALL!", .5, .26, .9, "sun"), ("w:not", "NOT A STICK!", .46, .26, .56, "pill")]),
    S("iceedge", (1100, 620, 1300), "Can you stand up tall, like the spike? Arms up high! Stretch!", q=True, beat="obstacle2", tag="copy me: stand up tall", pause=3.0,
      cam2=(1100, 630, 1600), actors=[PB(760), MI(1160, 640)], props=[WATER(), NAR(NX + 100)],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "happy"), ("hop", "w:tall,", "milo"), ("fly", "w:Arms", "milo", 1160, 520, .8), ("hop", "w:Stretch!", "poppy"), ("fly", "wait:0.6", "milo", 1160, 480, .8), ("hop", "wait:1.6", "milo")]
         + BOB("w:Arms", 3, -30) + BOB("wait:0.4", 3, -30),
      words=[("w:Arms", "ARMS UP!", .34, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .34, .4, .6, "pill")]),
    S("iceedge", (1180, 640, 1560), "Milo flies closer, to look. And, splash! It slips under the water again.", beat="obstacle2", tag="Milo flies closer: gone again",
      cam2=(1260, 650, 1400), actors=[PB(760), MI(1040, 480)], props=[WATER(), NAR(NX + 100), SPLASH(NX + 40, IS)],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 1360, 500, 2.2), ("face", "w:splash!", "poppy", "wow"), ("face", "w:splash!", "milo", "wow"), ("fly", "w:again.", "milo", 1280, 460, 1.2)]
         + SINK("w:splash!") + SPL("w:splash!"),
      words=[("w:closer,", "CLOSER...", .34, .24, .6, "pill"), ("w:again.", "GONE AGAIN!", .74, .4, .6, "sun")]),
    S("iceedge", (1300, 660, 1250), "Where did the spike go? Under the water, or up in the sky?", q=True, beat="obstacle2", tag="question: water or sky", pause=3.2,
      cam2=(1260, 660, 1560), actors=[PB(760), MI(1280, 640)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), ("signs", "w:Under", ["WATER", "SKY"], 0, "wait:1.8"), LOOK("wait:0.6", 10), ("hop", "wait:1.2", "milo")]),
    # ------------------------------------------------------------ OBSTACLE 3: a fish? A little fish jumps and is gone; the spike is long and thin
    S("iceedge", (1240, 640, 1500), "Maybe it is a fish! Look, a little fish jumps. Hop! And it is gone.", trans="cut", beat="obstacle3", tag="a fish?",
      cam2=(1300, 650, 1360), actors=[PB(760), MI(420, 560)], hide=["milo"], props=[WATER(), FISH(1300, IS - 10), SPLASH(1600, IS)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:Look,", 4)] + JUMP("w:jumps.") + SPL("w:Hop!", 1) + [("face", "w:gone.", "poppy", "wow")],
      words=[("w:fish!", "A FISH?", .5, .24, .7, "sun"), ("w:Hop!", "HOP!", .56, .4, .8, "pill")]),
    S("iceedge", (1420, 660, 1200), "A fish is little, and round. But the spike is long, and thin. It is not a fish.", beat="obstacle3", tag="little and long",
      cam2=(1460, 660, 1080), actors=EDGE, hide=["milo", "poppy"], props=[WATER(), NAR(NX + 120), prop("fi2", A.fish, 1180, 760, 1.3)],
      fx=AT(GONE, 0) + [("to", "w:little,", "#{p}fi2", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the little fish pulses"), ("hide", "w:But", "fi2")]
         + RISE("w:But", TUSK, 1.0) + BOB("w:long,", 3, -24),
      words=[("w:little,", "LITTLE", .3, .5, .7, "pill"), ("w:long,", "LONG!", .34, .3, .9, "sun"), ("w:not", "NOT A FISH!", .36, .5, .56, "pill")]),
    S("iceedge", (1180, 660, 1500), "Poppy hurries along the ice, to see. Pat, pat, pat! And the spike is gone again.", beat="obstacle3", tag="Poppy hurries: gone again",
      cam2=(1240, 680, 1340), actors=[PB(480), MI(420, 560)], hide=["milo"], props=[WATER(), NAR(NX + 60), SPLASH(NX, IS)],
      fx=AT(TUSK) + [("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 280, 2.6), ("face", "w:gone", "poppy", "wow")] + SINK("w:Pat,:2") + SPL("w:Pat,:3"),
      words=[("w:Pat,", "PAT, PAT, PAT!", .4, .24, .56, "pill"), ("w:gone", "GONE AGAIN!", .74, .4, .6, "sun")]),
    S("iceedge", (1100, 640, 1250), "How many times did the spike slip away? One, two, three! Three times.", q=True, beat="obstacle3", tag="count: three times", pause=1.0,
      cam2=(1100, 640, 1530), actors=[PB(760)], hide=["milo"], props=[WATER()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:One,", 6), ("nod", "w:Three", "poppy")],
      words=[("w:One,", "1", .52, .3, 1.0, "sun"), ("w:two,", "2", .64, .3, 1.0, "sun"), ("w:three!", "3", .76, .3, 1.0, "sun"), ("w:Three", "THREE TIMES!", .64, .48, .56, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: Poppy a little sad (gentle: nobody cries, Milo stays)
    S("arctic", (900, 620, 1500), "Not an icicle. Not a stick. Not a fish. And every time, it slips away. Poppy feels a little sad.", trans="cut", beat="low", tag="Poppy a little sad",
      cam2=(860, 640, 1320), actors=[PB(620, GA), MI(1000, 620)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Not", 6), LOOK("w:every", -2), ("fly", "w:every", "milo", 1040, 700, 1.6), LOOK("w:sad.", 12)],
      words=[("w:icicle.", "NOT AN ICICLE", .7, .22, .44, "pill"), ("w:stick.", "NOT A STICK", .7, .32, .44, "pill"), ("w:fish.", "NOT A FISH", .7, .42, .44, "pill")]),
    S("arctic", PC("arctic", 800, stage=SHORE), "Maybe I will never know whose it is.", who="poppy", beat="low", tag="Poppy: maybe never",
      actors=SHORE, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .3, .24, .62, "pill")]),
    S("arctic", (840, 680, 1200), "It's okay, Poppy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(840, 690, 1100), actors=[PB(620, GA), MI(1040, 640)],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 1040, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "poppy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .34, .24, .6, "sun"), ("w:think,", "LET'S THINK!", .34, .38, .56, "pill")]),
    S("arctic", (780, 700, 1200), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(780, 690, 1500), actors=SHORE, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: keep very still and wait for it to come to her
    S("arctic", PC("arctic", 980, -200, 20, stage=SHORE), "I know! Every time we come close, it goes away. So I will keep very still, and wait. Maybe it will come to me!", who="poppy", beat="solution", tag="Poppy's idea: keep still and wait",
      actors=SHORE, hide=["milo"], props=[BULB(960, 640)],
      fx=[("face", 0.02, "poppy", "wow"), ("show", "w:know!", "bulb"), LOOK("w:close,", 6), ("face", "w:So", "poppy", "happy"), ("nod", "w:still,", "poppy"), ("hop", "w:come:2", "poppy")],
      words=[("w:close,", "TOO CLOSE!", .24, .22, .5, "pill"), ("w:still,", "STILL, AND WAIT!", .24, .34, .42, "sun")]),
    S("iceedge", WIDE, "So Poppy lies down, at the edge of the ice. She keeps very, very still. And she waits, and waits.", trans="cut", beat="solution", tag="Poppy keeps still and waits",
      cam2=(1000, 600, 1600), actors=WAIT, props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 350, GND - 20, 1.8), LOOK("w:waits,", 4), ("nod", "w:still.", "poppy")],
      words=[("w:still.", "VERY STILL...", .68, .26, .6, "pill"), ("w:waits,", "WAIT...", .68, .4, .7, "sun")]),
    S("iceedge", (760, 660, 1200), "Can you keep still, and wait, like Poppy? Quiet as snow. Don't move!", q=True, beat="solution", tag="copy me: keep still and wait", pause=3.0,
      cam2=(800, 650, 1480), actors=[PL(700), MI(1180, 700)], props=[WATER()],
      fx=[("face", 0.02, "poppy", "happy"), ("face", "w:Quiet", "milo", "wow"), ("nod", "w:Quiet", "poppy"), ("hop", "wait:2.0", "milo")],
      words=[("w:Quiet", "QUIET...", .34, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .34, .4, .6, "pill")]),
    S("iceedge", (1260, 680, 1400), "And there! The long, swirly spike comes up. It comes closer, and closer!", beat="solution", tag="the spike comes closer",
      cam2=(1200, 690, 1240), actors=WAIT, hide=["milo"], props=[WATER(), NAR(NX + 260)],
      fx=AT(GONE, 0) + [("face", 0.02, "poppy", "happy")] + RISE("w:there!", TUSK, 1.2) + DRIFT("w:closer,", -260, 2.6) + [("face", "w:closer!", "poppy", "wow")] + BOB("w:closer!", 2),
      words=[("w:there!", "THERE!", .7, .24, .8, "sun"), ("w:closer,", "CLOSER...", .4, .26, .6, "pill")]),
    S("arctic_sea", (960, 600, 1560), "Up, up, up! Up comes a round, grey head. And a big, spotted back!", trans="cut", beat="solution", tag="up comes the head",
      cam2=(940, 580, 1380), actors=[MI(420, 330)], hide=["milo"], props=[prop("nw", lambda q: A.narwhal(q, 28), 1040, SY + 470, .95), GLASS()],
      fx=[("to", "w:Up,", "#{p}nw", {"y": -330, "duration": 3.0, "ease": "sine.out"}, "the narwhal comes up to the top of the water, tusk first"),
          ("to", "w:back!", "#{p}nw", {"y": -350, "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "it bobs")],
      words=[("w:Up,", "UP, UP, UP!", .7, .22, .64, "sun"), ("w:head.", "A HEAD!", .28, .36, .6, "pill"), ("w:back!", "A SPOTTED BACK!", .7, .34, .46, "pill")]),
    S("iceedge", (1240, 620, 1450), "It's a narwhal! A whale, with one long, swirly tusk.", beat="solution", tag="it's a narwhal",
      cam2=(1280, 600, 1300), actors=MEET, hide=["milo"], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "wow"), ("hop", "w:narwhal!", "poppy"), ("face", "w:whale,", "poppy", "happy")] + BOB("w:narwhal!", 2) + BOB("w:tusk.", 2),
      words=[("w:narwhal!", "A NARWHAL!", .68, .76, .62, "sun"), ("w:tusk.", "A TUSK!", .34, .3, .64, "pill")]),
    S("iceedge", PC("iceedge", 900, stage=MEET), "Hello, narwhal! The long, swirly spike is yours!", who="poppy", beat="solution", tag="Poppy: hello, narwhal",
      actors=MEET, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hello,", "poppy"), LOOK("w:spike", -6), ("hop", "w:yours!", "poppy")],
      words=[("w:Hello,", "HELLO!", .3, .22, .8, "sun"), ("w:yours!", "IT'S YOURS!", .3, .38, .6, "pill")]),
    S("iceedge", (1200, 640, 1300), "Who has the long, swirly tusk? A narwhal, or a seal?", q=True, beat="solution", tag="question: narwhal or seal", pause=3.2,
      cam2=(1200, 600, 1640), actors=MEET, hide=["milo"], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("signs", "w:narwhal,", ["NARWHAL", "SEAL"], 0, "wait:1.8"), ("hop", "wait:1.4", "poppy")] + BOB("wait:0.6", 2)),
    S("iceedge", MC("iceedge", 860, stage=MEET), "And do you know what, Poppy? That long tusk is a tooth!", beat="solution", tag="Milo: it is a tooth",
      actors=MEET, hide=["poppy"], props=[WATER()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:know", "milo"), ("face", "w:tooth!", "milo", "wow"), ("hop", "w:tooth!", "milo")],
      words=[("w:tooth!", "A TOOTH!", .74, .3, .8, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1700), "A narwhal's long tusk is a tooth! A very, very long tooth.", trans="cut", beat="fact", tag="fact: the tusk is a tooth",
      cam2=(900, 540, 1560), props=[prop("nb", A.narwhal, 1240, 640, .95), prop("to", A.tooth, 420, 400, .8)],
      fx=[("to", "w:tusk", "#{p}nb-tusk", {"y": -14, "duration": .3, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the tusk bobs"),
          ("to", "w:tooth!", "#{p}to", {"scale": 1.18, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the tooth pulses"),
          ("to", "w:very,", "#{p}nb-tusk", {"y": -14, "duration": .3, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "")],
      words=[("w:tusk", "TUSK", .34, .74, .7, "pill"), ("w:tooth!", "A TOOTH!", .66, .24, .8, "sun")]),
    S("paper_blue", (960, 600, 1500), "What is the narwhal's long tusk? A tooth, or a stick?", q=True, beat="fact", tag="question: tooth or stick", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("nb", A.narwhal, 1160, 760, .8)],
      fx=[("signs", "w:tooth,", ["TOOTH", "STICK"], 0, "wait:1.8"), ("to", "w:tusk?", "#{p}nb-tusk", {"y": -12, "duration": .35, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the tusk bobs")]),
    S("paper", (960, 540, 1700), "The tusk grows in a spiral. Round, and round, like a swirl!", beat="fact", tag="fact: the tusk grows in a spiral",
      cam2=(960, 540, 1560), props=[prop("tb", A.tuskbig, 960, 660, 1.0), prop("sw", A.swirlarrow, 1400, 360, .8)],
      fx=[("to", "w:spiral.", "#{p}sw", {"rotation": 360, "transformOrigin": "50% 50%", "duration": 2.4, "ease": "none", "repeat": 1}, "the swirl arrow turns round and round")]
         + [("to", f"w:Round,+{k * .25:.2f}" if False else round(0.02 + k * .01, 2), f"#{{p}}tb-g{k}", {"opacity": 1, "duration": .05}, "") for k in range(5)]
         + [("to", "w:Round,", ",".join(f"#{{p}}tb-g{k}" for k in range(5)), {"stroke": "#ff8c2a", "strokeWidth": 26, "duration": .3, "stagger": .22}, "the swirls light up one by one")],
      words=[("w:spiral.", "A SPIRAL!", .36, .26, .74, "sun"), ("w:Round,", "ROUND AND ROUND!", .4, .82, .5, "pill")]),
    S("paper", (960, 560, 1300), "Can you draw a swirl in the air, with your finger? Round, and round, and round!", q=True, beat="fact", tag="copy me: draw a swirl", pause=3.0,
      cam2=(960, 560, 1600), props=[prop("sw", A.swirlarrow, 960, 620, 1.3)],
      fx=[("to", "w:Round,", "#{p}sw", {"rotation": 720, "transformOrigin": "50% 50%", "duration": 6.0, "ease": "none"}, "the swirl turns round and round")],
      words=[("w:swirl", "A SWIRL!", .3, .3, .7, "sun"), ("wait:0.4", "YOUR TURN!", .72, .3, .6, "pill")]),
    S("paper", (960, 600, 1500), "Is the tusk swirly, or fluffy?", q=True, beat="fact", tag="question: swirly or fluffy", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("tb", A.tuskbig, 960, 760, .9)],
      fx=[("signs", "w:swirly,", ["SWIRLY", "FLUFFY"], 0, "wait:1.8"),
          ("to", 0.3, ",".join(f"#{{p}}tb-g{k}" for k in range(5)), {"stroke": "#ff8c2a", "duration": .3, "stagger": .2, "yoyo": True, "repeat": 5}, "the swirls blink")]),
    S("paper_pink", (960, 540, 1700), "Narwhals are whales. They live in the cold, Arctic sea!", beat="fact", tag="fact: the cold Arctic sea",
      cam2=(960, 550, 1560), props=[prop("sc", A.seacard, 960, 560, 1.3), prop("nb", A.narwhal, 1060, 720, .5), prop("sf", A18.snowflake, 1600, 300, 1.0)],
      fx=[("to", "w:whales.", "#{p}nb", {"y": -16, "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the narwhal bobs"),
          ("to", "w:cold,", "#{p}sf", {"rotation": 90, "transformOrigin": "50% 50%", "duration": 2.0}, "the snowflake turns"),
          ("to", "w:Arctic", "#{p}sc", {"scale": 1.03, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the sea card pulses")],
      words=[("w:whales.", "WHALES!", .34, .2, .7, "sun"), ("w:cold,", "COLD SEA!", .66, .2, .6, "pill")]),
    S("paper_pink", (960, 600, 1500), "Where do narwhals live? In the cold sea, or in a tree?", q=True, beat="fact", tag="question: sea or tree", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("sc", A.seacard, 960, 720, .95), prop("nb", A.narwhal, 1040, 830, .4)],
      fx=[("signs", "w:cold", ["SEA", "TREE"], 0, "wait:1.8"), ("to", "w:live?", "#{p}nb", {"y": -14, "duration": .4, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "the narwhal bobs")]),
    # ------------------------------------------------------------ WARM ENDING: the evening; a new friend; the rhyme and the tune
    S("iceedge_eve", WIDE, "In the evening, Poppy lies at the edge of the ice, very still. And up comes her new friend, to say hello!", trans="cut", beat="ending", tag="the evening: up comes the friend",
      cam2=(1040, 600, 1640), actors=EVE, props=[WATER(), NAR()],
      fx=AT(GONE, 0) + [("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 350, GND - 20, 1.8), LOOK("w:still.", 4)] + RISE("w:up", 0, 1.8, "the narwhal comes up to say hello") + [("hop", "w:hello!", "milo")] + BOB("w:hello!", 2),
      words=[("w:still.", "VERY STILL...", .36, .24, .56, "pill"), ("w:hello!", "HELLO!", .52, .3, .8, "sun")]),
    S("iceedge_eve", PC("iceedge_eve", 900, stage=EVE_UP), "Hooray! I have a new friend! Keeping still was the best way!", who="poppy", beat="ending", tag="Poppy: a new friend",
      actors=EVE_UP, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray!", "poppy"), ("hop", "w:friend!", "poppy"), LOOK("w:best", 6)],
      words=[("w:Hooray!", "HOORAY!", .3, .22, .8, "sun"), ("w:best", "THE BEST WAY!", .3, .38, .56, "pill")]),
    S("iceedge_eve", PC("iceedge_eve", 1000, -200, 20, stage=EVE_UP), RHYME, who="poppy", beat="ending", tag="the swirly rhyme",
      actors=EVE_UP, hide=["milo"], props=[WATER()], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:tooth,", "poppy"), LOOK("w:Whose", 8), LOOK("w:still,", 0), ("nod", "w:wait,", "poppy"), ("hop", "w:hello", "poppy")],
      words=[("w:tooth,", "SWIRLY TOOTH!", .24, .22, .46, "pill"), ("w:still,", "VERY STILL!", .24, .34, .46, "pill"), ("w:narwhal", "A NARWHAL!", .24, .46, .5, "sun")]),
    S("iceedge_eve", (1060, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the swirly tune", cam2=(1160, 620, 1400),
      actors=[PB(740), MI(520, 620)], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("fly", TB(1), "milo", 1040, 520, 2.4), ("hop", TB(2), "poppy"), ("nod", TB(4), "poppy"), ("fly", TB(6), "milo", 1760, 620, 2.6), ("lookat", TB(6), "poppy", -6),
                   ("hop", TB(8), "poppy"), ("fly", TB(11), "milo", 1100, 500, 2.2), ("hop", TB(14), "poppy")]
         + BOB(TB(0), 4, -30) + DRIFT(TB(4), -70, 2.4) + BOB(TB(7), 4, -30) + DRIFT(TB(10), 70, 2.4) + BOB(TB(13), 2, -30)
         + [("word", TB(0), "SWIRLY, SWIRLY TOOTH!", {"x": 1160, "y": 1010, "size": 54, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "VERY STILL...", {"x": 1160, "y": 1010, "size": 54, "cls": "pill", "hold": 2.6}),
            ("word", TB(12.5), "HELLO!", {"x": 1160, "y": 1010, "size": 60, "cls": "sun", "hold": 2.2})]),
    S("iceedge_eve", MC("iceedge_eve", 820, stage=EVE_UP), "Poppy, you kept still, and you waited. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE_UP, hide=["poppy"], props=[WATER()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .3, .7, "sun")]),
    S("iceedge_eve", (1140, 640, 1400), "Do you remember? How did Poppy wait? Very still, or splashing?", q=True, beat="ending", tag="question: still or splashing", pause=3.2,
      cam2=(1140, 620, 1710), actors=EVE_UP, hide=["milo"], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("signs", "w:Very", ["STILL", "SPLASHING"], 0, "wait:1.8"), ("hop", "wait:1.8", "poppy")] + BOB("wait:0.6", 2)),
    S("paper_blue", (960, 600, 1500), "And what is a narwhal's long tusk? A tooth, or a tail?", q=True, beat="ending", tag="question: tooth or tail", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("nb", A.narwhal, 1160, 760, .8), prop("to", A.tooth, 330, 700, .5)],
      fx=[("signs", "w:tooth,", ["TOOTH", "TAIL"], 0, "wait:1.8"), ("to", "w:tusk?", "#{p}nb-tusk", {"y": -12, "duration": .35, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the tusk bobs")]),
    S("iceedge_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1040, 590, 1700),
      actors=[PB(740), MI(420, 560)], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("fly", "w:Whose", "milo", 500, 500, 1.6), ("nod", "w:still,", "poppy"), ("fly", "w:wait,", "milo", 420, 560, 1.6), ("hop", "w:hello", "poppy")]
         + BOB("w:tooth,", 3) + BOB("w:be?:2", 3) + BOB("w:narwhal", 4, -30),
      words=[("w:tooth,", "SWIRLY TOOTH!", .56, .76, .46, "pill"), ("w:still,", "VERY STILL!", .56, .76, .5, "pill"), ("w:narwhal", "A NARWHAL!", .56, .76, .54, "sun")]),
    S("iceedge_eve", (1100, 620, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1120, 620, 1450),
      actors=[PB(740), MI(420, 600)], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("hop", 0.6, "poppy"), ("fly", 1.0, "milo", 560, 560, 1.8), ("hop", 3.2, "poppy")] + BOB(0.3, 5, -30),
      words=[(TB(3), "FRIENDS!", .52, .76, .8, "sun")]),
    S("iceedge_eve", (1120, 640, 1400), "What a swirly, splashy day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1100, 620, 1640), actors=[PB(740), MI(500, 640)], props=[WATER(), NAR()],
      fx=AT(0) + [("face", 0.02, "poppy", "happy"), ("hop", "w:swirly,", "milo"), ("hop", "w:See", "poppy"), ("hop", "w:new", "milo")] + BOB("w:splashy", 3) + BOB("w:adventure,", 3, -30),
      words=[("w:friend!", "A NEW FRIEND!", .5, .76, .56, "sun"), ("w:See", "SEE YOU SOON!", .5, .76, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him, a pull-out and two short flights
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep42:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: one long spiral tusk poking up out of the blue icy water, Poppy peeking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep42": {"place": "iceedge", "cam": (1180, 600, 1500),
                "actors": [("bear", 720, 858, .9, False, "")],
                "props": [(C13.water_front, 2580, IS, 1.0), (A.tusk_thumb, 1500, IS, 1.5)],
                "words": [("UNICORN?!", 1330, 170, 170, "sun", -4)]},
}
