"""za_ep39 - Milo's Zoo Adventures: "Who Is Hiding in the White, White Snow?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub and an Arctic fox.
Little footprints cross the snow near Poppy's hill, but Poppy and Milo cannot see who made them. Obstacle 1: they follow the footprints to a
big snowdrift and look behind it: only snow. Obstacle 2: they look beside a big block of ice: only ice and snow. Obstacle 3: they climb to
the top of the hill and look far away: everything is white; Poppy calls hello: nobody comes out. (The children see more than Poppy does: a
little bit of the snow blinks behind her each time.) Low moment: Poppy is a little sad ("maybe I will never find my footprint friend";
never crying; Milo stays with her). Then Poppy has her own idea: the snow never moves, but a friend can blink and wiggle, so she will lie
very still and watch for a wiggle. A little bit of snow wiggles and blinks, stands up and shakes: an Arctic fox in its white winter coat.
In the evening the two play hide and seek. Poppy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or
trapped: the fox is playing (it follows them and blinks), it is never chased, touched or cornered; the children's copy-me moves are on the
spot (a hand over your eyes and look, sit still and watch). The fox has no voice: it blinks, wiggles, shakes and nods.

FACTS, read at the source on Dec 7 2026, about 3:20-3:35 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [CZ]   Columbus Zoo, Arctic fox (columbuszoo.org/animals/arctic-fox, loaded fully):
   "The Arctic fox is known for its white winter coat, which helps it blend in with the snow."
   "its fur changes to a grayish-brown color with a lighter belly to match the rocks, soil, and plants around it."
 [BK]   Britannica Kids (Students), Arctic fox (kids.britannica.com/students/article/Arctic-fox/576761; the reader's stored copy of Oct 19 2026):
   "The Arctic fox is known for its thick, white winter coat that helps it to blend in with snow and ice."
   "Individuals of the white phase are grayish brown in summer and white in winter."
 [NG]   National Geographic, Arctic Fox (nationalgeographic.com/animals/mammals/facts/arctic-fox, loaded fully):
   "Arctic foxes have beautiful white (sometimes blue-gray) coats that act as very effective winter camouflage."
   "The natural hues allow the animal to blend into the tundra's ubiquitous snow and ice."
   "When the seasons change, the fox's coat turns as well, adopting a brown or gray appearance"
 [NGK]  National Geographic Kids, Arctic Fox (kids.nationalgeographic.com/animals/mammals/facts/arctic-fox, loaded fully):
   "Arctic foxes can be white, brown, or even blueish-gray. Its color depends on the time of year."
 [WWF]  WWF-UK, Top 10 facts about Arctic foxes (wwf.org.uk/node/44871; the reader's stored copy of today):
   "In the winter, their fur morphs into the iconic, thick white coating."
 [RPZ]  Ross Park Zoo, Arctic fox (rossparkzoo.org/animals/arctic-fox, loaded fully):
   "In the harsh winter months, their coat is thick and bright white to blend into the snow-covered tundra."
   "During the warmer summer months, they shed their white coat and instead have a gray/brown coat."
 [RZ]   Racine Zoo, Arctic Fox fact sheet (racinezoo.org/node/504; the reader's stored copy, date unknown):
   "In the winter, they sport fluffy white coats that blend into the snow"   "in the summer they shed these coats for brownish or grayish, shorter fur"
 [DW]   Discover Wildlife, Arctic fox (discoverwildlife.com/mammals/arctic-fox, loaded fully):
   "The majority of the world's Arctic foxes don white winter coats (which help it camouflage in the snow)"
 Said as facts in the film (three fact boards, questions, recap): an Arctic fox has a white coat in winter [CZ, BK, NG, WWF, RPZ, RZ, DW];
 the white coat helps it blend in with the snow, so it is hard to see [CZ, BK, NG, RPZ, RZ, DW]; in summer its coat turns brown or grey,
 like the rocks around it [NG "brown or gray", CZ "grayish-brown ... to match the rocks", BK, RPZ, RZ].
 NOT said as facts: the colour of the fox's nose and eyes (none of the eight pages read today names it: the theme's "watches for a black
 nose" became Poppy watching for a wiggle and a blink; the nose and eyes are drawn as the existing arcticfox rig draws them and the film
 only says "two eyes, and a little nose"); the blue-grey coat some Arctic foxes have; furry feet, the tail as a blanket (zc_ep18 teaches
 them); hunting, predators, sizes. That the fox follows Poppy and plays hide and seek is the story's.
 Not read (nothing taken from them): kids.sandiegozoo.org/animals/arctic-fox (redirected to another site, not followed); Zoo New England,
 Stone Zoo (the reader returned only a summary of the article text, not the text).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # snowbottom, hillmid, hilltop, arctic_eve, kit.PT["bear"], bear_belly
import art_za_ep13 as A13         # think_bulb
import art_zc_ep18 as A18         # the arcticfox rig, arctic_fox(), snowflake, sun_icon
import art_zc_ep30 as A30         # drift (the big snowdrift)
import art_za_ep39 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38."""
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

EP = {"id": "za_ep39", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Is Hiding in the White, White Snow?", "thumb_text": "FOUND YOU!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is hiding in the white, white snow? Little footprints cross the snow near Poppy's hill, but Poppy the polar bear cub "
                      "and Milo cannot see who made them. They look behind a snowdrift, beside a big block of ice and from the top of the hill: "
                      "everything is white! Then Poppy has her very own idea. A gentle Arctic adventure for ages 2-6 about being still and "
                      "watching closely, with questions to answer, moves to copy, footprints to count and a little tune.\n"
                      "Kids see that an Arctic fox has a white coat in winter, that the white coat helps it blend in with the snow, and that in "
                      "summer its coat turns brown or grey.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nColumbus Zoo (Arctic fox); National Geographic (Arctic fox); National Geographic Kids "
                      "(Arctic fox); Britannica Kids (Arctic fox); Ross Park Zoo (Arctic fox); WWF (Arctic foxes)."),
      "tags": ["arctic fox", "arctic fox for kids", "arctic fox cartoon", "polar bear cub", "polar bear for kids", "arctic animals for kids",
               "animal camouflage for kids", "snow animals", "hide and seek", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GB, GM, GT, GA, GE = 935, 920, 880, 930, 915          # where feet stand: snowbottom, hillmid, hilltop, arctic, arctic_eve
PB = lambda x, y=GB, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GA, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping still
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
FX = lambda x, y=GA, s=.5, f=True: ("fox", "arcticfox", x, y, s, f)          # the Arctic fox, standing (f=True: it faces left, to Poppy)
STAGES = {
    "snowbottom": [PB(560), MI(900, 430)],
    "hillmid": [PB(380, GM), MI(760, 430)],
    "hilltop": [PB(700, GT), MI(1060, 470)],
    "arctic": [PB(520, GA), MI(860, 430), FX(1240)],
    "arctic_eve": [PB(560, GE), MI(900, 430), FX(1200, GE)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=840, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LUMP = lambda x, y, s=.9: prop("lump", A.foxlump, x, y, s)
TRACKS = lambda x=900, y=GB + 40, s=1.0: prop("tr", A.ftracks, x, y, s)
DRIFT = lambda x=1560, y=GB + 30, s=.55: prop("dr", A30.drift, x, y, s)
ICE = lambda x=1020, y=GM + 30, s=1.0: prop("ice", A.iceblock, x, y, s)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)
def PEEK(at, hold=.7): return [("to", at, "#{p}lump-face", {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "two eyes blink in the snow")]
def FACE_ON(at): return [("to", at, "#{p}lump-face", {"opacity": 1, "duration": .2}, "two eyes and a nose show in the snow")]
def EARS_ON(at): return [("to", at, "#{p}lump-ears", {"opacity": 1, "duration": .2}, "two ears pop up")]
def WIG(at, n=3): return [("to", at, "#{p}lump-wig", {"x": 9, "duration": .12, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the little bit of snow wiggles")]
def SHAKE(at, n=4, who="fox"): return [("to", at, f"#{{p}}{who}", {"x": "+=10", "duration": .09, "yoyo": True, "repeat": 2 * n - 1}, "the fox shakes the snow off")]
def DIM_TRACKS(): return [("fromto", 0.02, ",".join(f"#{{p}}tr-f{k}" for k in range(6)), {"opacity": .35}, {"opacity": .35, "duration": .1}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there; score_za_ep39 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # white, white fox, in the white, white snow (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # a wiggle, a blink, and hello, hello (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "White, white fox, in the white, white snow. Where are you hiding? I don't know! I keep very still, and I watch the snow. A wiggle, a blink, and hello, hello!"

HOOK = [PB(700), MI(300, 700)]
SNOW1 = [PB(560), MI(900, 520)]
BY_DRIFT = [PB(1000), MI(1500, 480)]
MID = [PB(380, GM), MI(1380, 520)]
TOP = [PB(700, GT), MI(1060, 470)]
WATCH = [PL(680), MI(300, 600)]
MEET = [PB(600, GA), FX(1240), MI(900, 420)]
EVE = [PB(560, GE), FX(1200, GE), MI(880, 540)]
EVE_HIDE = [PL(680, GE), MI(300, 600)]
LX, LY = 1240, GA + 10          # where the fox lies hidden on the shore

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: footprints, and a bit of snow that blinks
    S("snowbottom", (1060, 780, 1400), "Who is hiding in the white, white snow? Look! Little footprints. But nobody is here!", beat="hook", tag="hook: footprints and a blink",
      cam2=(1120, 790, 1260), actors=HOOK, props=[TRACKS(), LUMP(1580, GB + 50)],
      fx=[("face", 0.02, "poppy", "wow"), LOOK(0.3, 10), ("fly", 0.4, "milo", 1340, 700, 3.2), ("fly", "w:footprints.", "milo", 1600, 720, 2.0), LOOK("w:nobody", 2)] + PEEK("w:Look!", .5) + PEEK("w:here!", .8) + WIG("w:here!"),
      words=[("w:hiding", "WHO?", .4, .22, .9, "sun"), ("w:footprints.", "FOOTPRINTS!", .5, .56, .6, "pill"), ("w:nobody", "NOBODY?", .56, .38, .6, "pill")]),
    S("snowbottom", (1150, 790, 1300), "What colour is the snow? White, or green?", q=True, beat="hook", tag="question: white or green", pause=3.2,
      cam2=(1150, 790, 1600), actors=HOOK, hide=["milo"], props=[TRACKS(), LUMP(1580, GB + 50)],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:White,", ["WHITE", "GREEN"], 0, "wait:1.8")] + PEEK("wait:0.8", .6)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to find out who made the footprints
    S("snowbottom", (1000, 640, 1700), "Hello, I'm Milo! This is Poppy, the polar bear cub. And these are little footprints, in the snow.", trans="cut", beat="goal", tag="Poppy and the footprints",
      cam2=(1040, 660, 1560), actors=SNOW1, props=[TRACKS()],
      fx=[("hop", "w:Milo!", "milo"), ("nod", "w:Poppy,", "poppy"), ("fly", "w:these", "milo", 1560, 700, 1.6), LOOK("w:footprints,", 12)],
      words=[("w:Poppy,", "POPPY", .3, .34, .6, "pill"), ("w:footprints,", "LITTLE FOOTPRINTS", .52, .74, .5, "sun")]),
    S("snowbottom", PC("snowbottom", 860, stage=SNOW1), "Somebody little walked here! Who made these footprints? I want to find out!", who="poppy", beat="goal", tag="Poppy: I want to find out",
      actors=SNOW1, hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), LOOK("w:walked", 10), ("face", "w:want", "poppy", "happy"), ("hop", "w:find", "poppy")],
      words=[("w:Who", "WHO?", .26, .2, .8, "sun"), ("w:find", "LET'S FIND OUT!", .26, .36, .52, "pill")]),
    S("snowbottom", (1150, 860, 1100), "Let's count the footprints! One, two, three, four, five, six!", q=True, beat="goal", tag="count the footprints", pause=1.0,
      cam2=(1150, 850, 1350), actors=SNOW1, hide=["milo", "poppy"], props=[TRACKS()],
      fx=DIM_TRACKS() + [("to", f"w:{w}", f"#{{p}}tr-f{k}", {"opacity": 1, "scale": 1.5, "transformOrigin": "50% 50%", "duration": .25}, "a footprint lights up" if k == 0 else "")
                         for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))],
      words=[(f"w:{w}", str(k + 1), .27 + k * .091, .46, .8, "sun") for k, w in enumerate(("One,", "two,", "three,", "four,", "five,", "six!"))]),
    # ------------------------------------------------------------ OBSTACLE 1: behind the big snowdrift: only snow
    S("snowbottom", (1200, 700, 1500), "The footprints go to a big snowdrift. So Poppy looks behind the snowdrift. Peek!", beat="obstacle1", tag="to the snowdrift",
      cam2=(1260, 700, 1340), actors=[PB(620), MI(1660, 600)], props=[TRACKS(700), DRIFT()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 380, 3.4), LOOK("w:looks", 6), ("fly", "w:looks", "milo", 1760, 640, 1.6), ("hop", "w:Peek!", "poppy")],
      words=[("w:snowdrift.", "A SNOWDRIFT!", .5, .2, .56, "sun"), ("w:Peek!", "PEEK!", .26, .36, .8, "pill")]),
    S("snowbottom", (1200, 760, 1200), "But behind the snowdrift, there is only snow. White, white snow.", beat="obstacle1", tag="only snow",
      cam2=(1130, 770, 1100), actors=BY_DRIFT, hide=["milo"], props=[DRIFT(), LUMP(800, GB + 70)],
      fx=[("face", 0.02, "poppy", "wow"), LOOK(0.02, 6), LOOK("w:White,", -4)] + PEEK("w:only", .9) + WIG("w:White,"),
      words=[("w:only", "ONLY SNOW!", .62, .2, .62, "pill")]),
    S("snowbottom", (1060, 780, 1250), "Did you see two eyes blink, behind Poppy? Yes, or no?", q=True, beat="obstacle1", tag="question: did you see eyes", pause=3.2,
      cam2=(1100, 780, 1560), actors=BY_DRIFT, hide=["milo"], props=[DRIFT(), LUMP(800, GB + 70)],
      fx=[("face", 0.02, "poppy", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + PEEK("w:blink,", .5) + PEEK("wait:0.5", .5)),
    S("snowbottom", PC("snowbottom", 840, stage=BY_DRIFT), "Nobody is here. Only snow! Where did they go?", who="poppy", beat="obstacle1", tag="Poppy: where did they go",
      actors=BY_DRIFT, hide=["milo"], props=[DRIFT()], fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Only", 8), LOOK("w:Where", -6)],
      words=[("w:Where", "WHERE?", .26, .24, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: beside the big block of ice: only ice and snow
    S("hillmid", WIDE, "Next, they look beside a big block of ice. Poppy looks on this side, and Milo looks on that side.", trans="cut", beat="obstacle2", tag="beside the ice block",
      cam2=(900, 600, 1700), actors=[PB(240, GM), MI(600, 430)], props=[ICE()],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 300, 3.0), ("fly", "w:Milo", "milo", 1420, 470, 2.0), LOOK("w:this", 6)],
      words=[("w:ice.", "A BLOCK OF ICE!", .56, .22, .52, "sun"), ("w:this", "THIS SIDE", .32, .36, .5, "pill"), ("w:that", "THAT SIDE", .8, .56, .5, "pill")]),
    S("hillmid", (780, 740, 1300), "But there is only ice, and snow. Everything is white!", beat="obstacle2", tag="only ice and snow",
      cam2=(740, 750, 1180), actors=[PB(540, GM), MI(1380, 520)], hide=["milo"], props=[ICE(), LUMP(310, GM + 70)],
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:Everything", 8)] + PEEK("w:ice,", .8) + WIG("w:white!") + PEEK("w:white!", .5),
      words=[("w:white!", "ALL WHITE!", .62, .2, .66, "sun")]),
    S("hillmid", (760, 660, 1200), "Can you look, like Poppy? Put a hand over your eyes. Look this way, and that way!", q=True, beat="obstacle2", tag="copy me: look", pause=3.0,
      cam2=(760, 670, 1480), actors=[PB(540, GM), MI(940, 500)], props=[ICE(1260)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:this", -10), LOOK("w:that", 10), ("fly", "w:this", "milo", 880, 520, .8), ("fly", "w:that", "milo", 1000, 500, .8),
          LOOK("wait:0.6", -10), LOOK("wait:1.6", 10), ("hop", "wait:1.0", "milo")],
      words=[("w:this", "LOOK!", .34, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .34, .34, .62, "pill")]),
    S("hillmid", (900, 700, 1200), "Is the block of ice big, or little?", q=True, beat="obstacle2", tag="question: big or little", pause=3.2,
      cam2=(900, 700, 1500), actors=[PB(480, GM)], hide=["milo"], props=[ICE(), LUMP(310, GM + 70)],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:big,", ["BIG", "LITTLE"], 0, "wait:1.8"), LOOK("wait:0.6", 6)] + PEEK("wait:1.0", .5)),
    # ------------------------------------------------------------ OBSTACLE 3: from the top of the hill: everything is white
    S("hilltop", WIDE, "So they climb to the top of the hill, to look far, far away. But everything is white. White hills, white snow, white ice.", trans="cut", beat="obstacle3", tag="the top of the hill",
      cam2=(1040, 560, 1700), actors=[PB(380, GT), MI(1150, 520)], props=[LUMP(160, GT + 80)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 320, 3.2), ("fly", "w:look", "milo", 1400, 500, 2.0), ("face", "w:everything", "poppy", "wow"), LOOK("w:hills,", -6), LOOK("w:ice.", 6)] + PEEK("w:snow,", .6),
      words=[("w:far,:1", "FAR AWAY", .4, .2, .56, "pill"), ("w:hills,", "WHITE, WHITE, WHITE!", .4, .32, .46, "sun")]),
    S("hilltop", PC("hilltop", 840, stage=TOP), "Hello! Is anybody there? Please come out!", who="poppy", beat="obstacle3", tag="Poppy calls hello",
      actors=TOP, hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hello!", "poppy"), LOOK("w:anybody", 8), ("hop", "w:Please", "poppy")],
      words=[("w:Hello!", "HELLO!", .26, .2, .8, "sun"), ("w:anybody", "ANYBODY THERE?", .26, .36, .48, "pill")]),
    S("hilltop", (760, 700, 1500), "But nobody comes out. The snow is still, and quiet.", beat="obstacle3", tag="nobody comes out",
      cam2=(700, 720, 1300), actors=TOP, props=[LUMP(260, GT + 80)],
      fx=[("face", 0.02, "poppy", "wow"), ("fly", 0.3, "milo", 1000, 560, 1.6), LOOK("w:still,", -4)] + PEEK("w:nobody", .7) + WIG("w:quiet."),
      words=[("w:quiet.", "QUIET...", .36, .24, .7, "pill")]),
    S("hilltop", (900, 620, 1300), "What does Poppy see, from the hill? White snow, or green grass?", q=True, beat="obstacle3", tag="question: snow or grass", pause=3.2,
      cam2=(900, 630, 1600), actors=TOP, hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), ("signs", "w:White", ["SNOW", "GRASS"], 0, "wait:1.8"), LOOK("wait:0.8", 8)]),
    # ------------------------------------------------------------ LOW MOMENT: Poppy a little sad (gentle: nobody cries, Milo stays)
    S("hilltop", (760, 660, 1400), "Behind the snowdrift, beside the ice, on top of the hill. Nobody! Poppy feels a little sad.", beat="low", tag="Poppy a little sad",
      cam2=(780, 670, 1260), actors=[PB(700, GT), MI(1060, 560)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Behind", 8), LOOK("w:beside", -4), ("fly", "w:Nobody!", "milo", 1060, 640, 1.6), LOOK("w:sad.", 12)],
      words=[("w:sad.", "A LITTLE SAD", .32, .22, .62, "pill")]),
    S("hilltop", PC("hilltop", 800, stage=TOP), "Maybe I will never find my footprint friend.", who="poppy", beat="low", tag="Poppy: maybe never",
      actors=TOP, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .26, .22, .66, "pill")]),
    S("hilltop", (880, 640, 1200), "It's okay, Poppy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(880, 650, 1100), actors=[PB(700, GT), MI(1080, 520)],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 1080, 640, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "poppy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .32, .22, .62, "sun"), ("w:think,", "LET'S THINK!", .32, .34, .58, "pill")]),
    S("hilltop", (820, 640, 1200), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(820, 650, 1500), actors=TOP, hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: keep very still and watch for a wiggle
    S("hilltop", PC("hilltop", 980, -200, 20, stage=TOP), "I know! The snow never moves. But a friend can blink, and wiggle! I will keep very still, and watch for a wiggle!", who="poppy", beat="solution", tag="Poppy's idea: watch for a wiggle",
      actors=TOP, hide=["milo"], props=[BULB(1040, 610)],
      fx=[("face", 0.02, "poppy", "wow"), ("show", "w:know!", "bulb"), ("face", "w:friend", "poppy", "happy"), ("hop", "w:wiggle!:1", "poppy"), ("nod", "w:still,", "poppy")],
      words=[("w:never", "SNOW IS STILL", .22, .2, .46, "pill"), ("w:blink,", "A FRIEND WIGGLES!", .22, .32, .4, "sun")]),
    S("arctic", WIDE, "So Poppy lies down in the snow. She keeps very, very still. And she watches, and watches.", trans="cut", beat="solution", tag="Poppy keeps still and watches",
      cam2=(900, 620, 1560), actors=WATCH, props=[LUMP(LX, LY)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 330, GA - 20, 1.6), LOOK("w:watches,", 4), ("nod", "w:still.", "poppy")],
      words=[("w:still.", "VERY STILL...", .56, .24, .62, "pill"), ("w:watches,", "WATCH...", .56, .38, .7, "sun")]),
    S("arctic", (620, 700, 1200), "Can you keep still, and watch, like Poppy? Eyes wide open. Don't move!", q=True, beat="solution", tag="copy me: keep still and watch", pause=3.0,
      cam2=(660, 690, 1480), actors=[PL(560), MI(1060, GA - 20)],
      fx=[("face", 0.02, "poppy", "happy"), ("face", "w:Eyes", "milo", "wow"), ("nod", "w:Eyes", "poppy"), ("hop", "wait:2.0", "milo")],
      words=[("w:Eyes", "EYES OPEN!", .68, .2, .62, "sun"), ("wait:0.4", "YOUR TURN!", .68, .36, .62, "pill")]),
    S("arctic", (LX - 40, LY - 110, 1000), "And there! A little bit of snow wiggles. And it blinks! Two eyes, and a little nose!", beat="solution", tag="the snow wiggles and blinks",
      cam2=(LX, LY - 100, 760), actors=WATCH, hide=["poppy", "milo"], props=[LUMP(LX, LY, 1.0)],
      fx=WIG("w:wiggles.", 5) + PEEK("w:blinks!", .5) + FACE_ON("w:Two") + WIG("w:nose!", 3),
      words=[("w:wiggles.", "A WIGGLE!", .3, .24, .7, "sun"), ("w:blinks!", "A BLINK!", .72, .24, .7, "pill")]),
    S("arctic", (920, 720, 1280), "What did the little bit of snow do? Did it blink, or did it sing?", q=True, beat="solution", tag="question: blink or sing", pause=3.2,
      cam2=(920, 700, 1600), actors=WATCH, hide=["milo"], props=[LUMP(LX, LY, 1.0)],
      fx=[("face", 0.02, "poppy", "wow"), ("fromto", 0.02, "#{p}lump-face", {"opacity": 1}, {"opacity": 1, "duration": .05}, ""), ("signs", "w:blink,", ["BLINK", "SING"], 0, "wait:1.8")] + WIG("wait:0.8", 3)),
    S("arctic", (LX - 40, GA - 150, 1100), "Then the little bit of snow stands up, and shakes. Shake, shake, shake! It's an Arctic fox!", beat="solution", tag="it stands up: an Arctic fox",
      cam2=(LX - 60, GA - 150, 900), actors=[FX(LX, GA, .62)], hide=["poppy", "milo"],
      fx=[("fromto", 0.02, "#{p}fox-all", {"scaleY": .5, "transformOrigin": "50% 100%"}, {"scaleY": .5, "duration": .05}, ""),
          ("to", "w:stands", "#{p}fox-all", {"scaleY": 1, "transformOrigin": "50% 100%", "duration": .5, "ease": "back.out(2)"}, "the fox stands up")]
         + SHAKE("w:Shake,", 9) + [("nod", "w:fox!", "fox")],
      words=[("w:Shake,", "SHAKE, SHAKE!", .7, .22, .6, "pill"), ("w:fox!", "AN ARCTIC FOX!", .7, .34, .56, "sun")]),
    S("arctic", PC("arctic", 900, stage=MEET), "Found you! You made the footprints! Hello, little fox!", who="poppy", beat="solution", tag="Poppy: found you",
      actors=MEET, hide=["milo", "fox"], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Found", "poppy"), LOOK("w:footprints!", 8), ("hop", "w:Hello,", "poppy")],
      words=[("w:Found", "FOUND YOU!", .26, .2, .7, "sun"), ("w:Hello,", "HELLO, FOX!", .26, .36, .6, "pill")]),
    S("arctic", (940, 700, 1300), "Who was hiding in the snow? A fox, or a fish?", q=True, beat="solution", tag="question: fox or fish", pause=3.2,
      cam2=(940, 690, 1600), actors=MEET, hide=["milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:fox,", ["FOX", "FISH"], 0, "wait:1.8"), ("nod", "wait:0.6", "fox"), ("hop", "wait:1.4", "poppy")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "An Arctic fox has a white coat in winter. White, like the snow!", beat="fact", tag="fact: a white coat in winter",
      cam2=(960, 550, 1440), props=[prop("fw", A18.arctic_fox, 860, 830, 1.2), prop("sf", A18.snowflake, 1460, 360, 1.1)],
      fx=[("to", "w:white", "#{p}fw", {"scale": 1.05, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the white fox pulses"),
          ("to", "w:winter.", "#{p}sf", {"rotation": 60, "transformOrigin": "50% 50%", "duration": 1.6}, "the snowflake turns"),
          ("to", "w:White,", "#{p}fw-tail", {"rotation": 10, "svgOrigin": "-140 -160", "duration": .3, "yoyo": True, "repeat": 5}, "the tail swishes")],
      words=[("w:white", "A WHITE COAT", .3, .22, .56, "sun"), ("w:winter.", "WINTER", .82, .58, .6, "pill")]),
    S("paper_blue", (960, 600, 1300), "What colour is its winter coat? White, or purple?", q=True, beat="fact", tag="question: white or purple", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fw", A18.arctic_fox, 960, 860, 1.2)],
      fx=[("signs", "w:White,", ["WHITE", "PURPLE"], 0, "wait:1.8"), ("to", "w:coat?", "#{p}fw-tail", {"rotation": 10, "svgOrigin": "-140 -160", "duration": .35, "yoyo": True, "repeat": 13}, "the tail swishes")]),
    S("paper", (960, 540, 1560), "The white coat helps the fox blend in with the snow. So it is very hard to see!", beat="fact", tag="fact: blends in with the snow",
      cam2=(960, 550, 1440), props=[prop("sp", A.snowpanel, 960, 560, 1.25), prop("fw", A18.arctic_fox, 1040, 800, 1.2)],
      fx=[("to", "w:blend", "#{p}fw_w", {"opacity": .45, "duration": .8, "yoyo": True, "repeat": 3}, "the white fox fades into the white snow and back"),
          ("to", "w:hard", "#{p}sp", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the snow card pulses")],
      words=[("w:blend", "BLENDS IN!", .36, .2, .58, "sun"), ("w:hard", "HARD TO SEE!", .36, .31, .5, "pill")]),
    S("paper", (960, 600, 1300), "In the snow, is a white fox easy to see, or hard to see?", q=True, beat="fact", tag="question: easy or hard to see", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sp", A.snowpanel, 960, 670, .9), prop("fw", A18.arctic_fox, 960, 830, .9)],
      fx=[("signs", "w:easy", ["EASY", "HARD"], 1, "wait:1.8"), ("to", "w:white", "#{p}fw_w", {"opacity": .45, "duration": .8, "yoyo": True, "repeat": 7}, "the fox fades into the snow and back")]),
    S("paper_pink", (960, 540, 1560), "And in summer, its coat turns brown, or grey, like the rocks around it!", beat="fact", tag="fact: brown or grey in summer",
      cam2=(960, 550, 1440), props=[prop("su", A.summerpanel, 960, 560, 1.25), prop("fs", lambda q: A18.arctic_fox(q, A18.AFOX_S), 1040, 800, 1.2), prop("sun", A18.sun_icon, 1560, 300, .8)],
      fx=[("to", "w:summer,", "#{p}sun", {"rotation": 45, "transformOrigin": "50% 50%", "duration": 1.6}, "the summer sun turns"),
          ("to", "w:brown,", "#{p}fs", {"scale": 1.05, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the brown fox pulses"),
          ("to", "w:rocks", "#{p}fs-tail", {"rotation": 10, "svgOrigin": "-140 -160", "duration": .3, "yoyo": True, "repeat": 5}, "the tail swishes")],
      words=[("w:summer,", "SUMMER", .34, .2, .6, "sun"), ("w:brown,", "BROWN OR GREY!", .36, .31, .5, "pill")]),
    S("paper_pink", (960, 600, 1300), "What colour is the coat in summer? White, or brown?", q=True, beat="fact", tag="question: white or brown", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("su", A.summerpanel, 960, 670, .9), prop("fs", lambda q: A18.arctic_fox(q, A18.AFOX_S), 960, 820, .9)],
      fx=[("signs", "w:White,", ["WHITE", "BROWN"], 1, "wait:1.8"), ("to", "w:summer?", "#{p}fs-tail", {"rotation": 10, "svgOrigin": "-140 -160", "duration": .35, "yoyo": True, "repeat": 13}, "the tail swishes")]),
    # ------------------------------------------------------------ WARM ENDING: hide and seek in the evening; friends; the rhyme and the tune
    S("arctic_eve", WIDE, "In the evening, Poppy and the little fox play hide and seek. The fox hides in the snow, and Poppy keeps very still.", trans="cut", beat="ending", tag="hide and seek in the evening",
      cam2=(900, 600, 1640), actors=EVE_HIDE, props=[LUMP(1200, GE + 10)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 330, GE - 20, 1.6), LOOK("w:still.", 4)] + WIG("w:hides", 3) + PEEK("w:Poppy", .6),
      words=[("w:hide", "HIDE AND SEEK!", .56, .22, .56, "sun"), ("w:still.", "VERY STILL...", .56, .36, .56, "pill")]),
    S("arctic_eve", (1160, 760, 1000), "A wiggle, and a blink!", beat="ending", tag="a wiggle and a blink",
      cam2=(1190, 780, 800), actors=EVE_HIDE, hide=["poppy", "milo"], props=[LUMP(1200, GE + 10, 1.0)],
      fx=WIG("w:wiggle,", 4) + FACE_ON("w:blink!") + EARS_ON("w:blink!"),
      words=[("w:blink!", "THERE!", .3, .26, .8, "sun")]),
    S("arctic_eve", (900, 680, 1400), "Found you, little fox! Out jumps the fox, and they are friends!", beat="ending", tag="found you: friends",
      cam2=(900, 680, 1250), actors=EVE, hide=["milo"],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Found", "poppy"), ("hop", "w:jumps", "fox"), ("hop", "w:fox,:2", "fox"), ("nod", "w:friends!", "fox"), ("hop", "w:friends!", "poppy")],
      words=[("w:Found", "FOUND YOU!", .5, .22, .7, "sun"), ("w:friends!", "FRIENDS!", .5, .36, .7, "pill")]),
    S("arctic_eve", PC("arctic_eve", 880, stage=EVE), "Hooray! I have a new friend! Keeping still was the best way!", who="poppy", beat="ending", tag="Poppy: a new friend",
      actors=EVE, hide=["milo", "fox"], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray!", "poppy"), ("hop", "w:friend!", "poppy"), LOOK("w:best", 8)],
      words=[("w:Hooray!", "HOORAY!", .26, .2, .8, "sun"), ("w:best", "THE BEST WAY!", .26, .36, .56, "pill")]),
    S("arctic_eve", PC("arctic_eve", 980, -200, 20, stage=EVE), RHYME, who="poppy", beat="ending", tag="the snow rhyme",
      actors=EVE, hide=["milo", "fox"], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:fox,", "poppy"), LOOK("w:hiding?", 10), LOOK("w:still,", 0), ("nod", "w:watch", "poppy"), ("hop", "w:hello,", "poppy")],
      words=[("w:fox,", "WHITE, WHITE FOX!", .22, .2, .42, "pill"), ("w:still,", "VERY STILL!", .22, .31, .46, "pill"), ("w:wiggle,", "A WIGGLE, A BLINK!", .22, .42, .4, "sun")]),
    S("arctic_eve", (900, 620, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the snow tune", cam2=(880, 690, 1250),
      actors=EVE,
      fx=[("face", 0.02, "poppy", "happy"), ("fly", TB(1), "milo", 520, 500, 2.4), ("hop", TB(2), "fox"), ("nod", TB(4), "poppy"), ("hop", TB(6), "fox"), ("fly", TB(7.5), "milo", 700, 540, 2.2),
          ("lookat", TB(6), "poppy", 8), ("nod", TB(8), "fox"), ("hop", TB(10), "poppy"), ("fly", TB(11), "milo", 830, 620, 1.6), ("hop", TB(12), "fox"), ("hop", TB(14), "poppy"),
          ("word", TB(0), "WHITE, WHITE FOX!", {"x": 1400, "y": 340, "size": 60, "cls": "sun", "hold": 4.4}),
          ("word", TB(7.5), "A WIGGLE, A BLINK!", {"x": 1240, "y": 470, "size": 50, "cls": "sun", "hold": 2.4}),
          ("word", TB(13), "HELLO, HELLO!", {"x": 1240, "y": 470, "size": 50, "cls": "pill", "hold": 1.9})]),
    S("arctic_eve", MC("arctic_eve", 820, stage=EVE), "Poppy, you kept still, and you watched. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE, hide=["poppy", "fox"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .24, .22, .7, "sun")]),
    S("arctic_eve", (880, 660, 1400), "Do you remember? How did Poppy watch? Running, or very still?", q=True, beat="ending", tag="question: running or still", pause=3.2,
      cam2=(880, 670, 1700), actors=EVE, hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:Running,", ["RUNNING", "STILL"], 1, "wait:1.8"), ("nod", "wait:0.8", "fox"), ("hop", "wait:1.8", "poppy")]),
    S("paper_blue", (960, 600, 1300), "And what colour is an Arctic fox, in winter? White, or orange?", q=True, beat="ending", tag="question: white or orange", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("fw", A18.arctic_fox, 960, 860, 1.2), prop("sf", A18.snowflake, 1420, 760, .7)],
      fx=[("signs", "w:White,", ["WHITE", "ORANGE"], 0, "wait:1.8"), ("to", "w:winter?", "#{p}sf", {"rotation": 120, "transformOrigin": "50% 50%", "duration": 4.0}, "the snowflake turns"),
          ("to", "w:colour", "#{p}fw-tail", {"rotation": 10, "svgOrigin": "-140 -160", "duration": .35, "yoyo": True, "repeat": 9}, "the tail swishes")]),
    S("arctic_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(920, 580, 1700),
      actors=EVE,
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:fox,", "fox"), ("fly", "w:Where", "milo", 1500, 480, 1.6), ("nod", "w:still,", "poppy"), ("fly", "w:watch", "milo", 1560, 540, 1.6), ("hop", "w:wiggle,", "fox"), ("hop", "w:hello,", "poppy")],
      words=[("w:fox,", "WHITE, WHITE FOX!", .5, .2, .46, "pill"), ("w:still,", "VERY STILL!", .5, .3, .5, "pill"), ("w:wiggle,", "A WIGGLE, A BLINK!", .5, .4, .46, "sun")]),
    S("arctic_eve", (900, 660, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(900, 670, 1400),
      actors=EVE,
      fx=[("face", 0.02, "poppy", "happy"), ("hop", 0.6, "poppy"), ("fly", 1.0, "milo", 1440, 560, 1.8), ("hop", 1.4, "fox"), ("nod", 2.4, "fox"), ("hop", 3.2, "poppy")],
      words=[(TB(3), "FRIENDS!", .5, .22, .8, "sun")]),
    S("arctic_eve", (880, 680, 1250), "What a white, snowy day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(900, 670, 1450), actors=[PB(560, GE), FX(1200, GE), MI(470, 660)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:snowy", "milo"), ("hop", "w:See", "poppy"), ("nod", "w:adventure,", "fox"), ("hop", "w:new", "milo")],
      words=[("w:friend!", "A NEW FRIEND!", .68, .2, .6, "sun"), ("w:See", "SEE YOU SOON!", .68, .32, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him, a pull-out and two short flights
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep39:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: the fox curled up in the snow, its eyes, nose and ears showing, Poppy looking; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep39": {"place": "arctic_eve", "cam": (960, 540, 1920),
                "actors": [("bear", 420, 1010, 1.15, False, "")],
                "props": [(A.foxlump_thumb, 1300, 960, 2.6)],
                "words": [("FOUND YOU!", 1280, 230, 160, "sun", -4)]},
}
