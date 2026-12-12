"""za_ep51 - Milo's Zoo Adventures: "Who Is Digging in the Snow?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub and an Arctic hare (new drawing, no voice: its ears pop up, it digs, hops, twitches its nose, munches).
Little puffs of snow fly up from behind a snow bank near Poppy, and every time Poppy and Milo come close there is only a fresh little hole in
the snow: nobody there. Guess 1 (Poppy's): the wind? The wind blows the snow along, flat, whoosh; it does not dig a round hole. Guess 2
(Milo's): a snowball? A snowball rolls down the hill and leaves a long line; it does not dig a hole. Guess 3: snowflakes? Snowflakes float
softly DOWN; this snow flies UP. Low moment: Poppy a little sad ("maybe I will never know"; never crying; Milo stays). Then Poppy's OWN idea:
every time they come close the digger stops, so she lies down far away, very still, and watches. Two long ears with black tips pop up over the
bank, then a white Arctic hare hops up on top, digs with its claws and finds a little green willow plant to eat. Three fact boards with
questions; in the evening the hare munches near Poppy; Poppy SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying
or trapped: the hare is never chased, touched or cornered (it comes out when Poppy is still and far away), and the copy-me moves are on the
spot (dig with your hands, keep still, hop on the spot).
Changed from the build plan's premise ("Who Has Big Furry Feet in the Snow?", big furry back feet that keep it on top of the snow): none of the
pages read today says the feet are furry or that they help on snow (Animal Diversity Web says only "large, heavily padded feet with strong
front and hind claws"), so the title and the story moved to what the pages DO say: it digs in the snow with its claws to find food, its winter
coat is white, it hops on its back legs. The footprints became snow puffs and holes.

FACTS, read at the source on Dec 12 2026, about 9:15-9:20 AM ET by the session's clock (pages fetched by the session's page reader, which
quoted these verbatim; it capped each quote at about 125 characters):
 [NG]   National Geographic, Arctic hare (nationalgeographic.com/animals/mammals/facts/arctic-hare; loaded live):
        "In winter, they sport a brilliant white coat that provides excellent camouflage in the land of ice and snow."
        "The arctic hare lives in the harsh environment of the North American tundra."
        "the hares survive by eating woody plants, mosses, and lichens" (the sentence goes on about digging through snow in winter)
        "These hares sometimes dig shelters in snow and huddle together to share warmth."
 [ADW]  Animal Diversity Web, Lepus arcticus (animaldiversity.org/accounts/Lepus_arcticus; loaded live):
        "Arctic hare have large, heavily padded feet with strong front and hind claws and are larger than other species of hare."
        "During the winter season, their coat is long, thick, soft and white and their ears are black-tipped."
        "They burrow underground and are able to dig through snow to find food."   "move around by hopping and jumping."
        "When threatened, they stand up on their hind legs"   "Willow constitutes 95% of their diet in every season."
 [NW]   NatureWorks (New Hampshire PBS), Arctic hare (natureworks.nhpbs.org/animals/arctic-hare; loaded live):
        "The Arctic hare has long claws, especially on its hind legs."   "It uses its claws to dig in packed snow."
        "Its fur is white in the winter"   "The Arctic hare can hop on its hind legs like a kangaroo at speeds of up to 30 miles per hour"
        "The Arctic hare eats mostly woody plants like willow twigs and roots"
 [WP]   Wikipedia, Arctic hare (the reader's stored copy of Sep 4 2026; not named in the description): "with arctic willow constituting 95%
        of their diet year-round."   "It usually digs holes in the ground or under the snow to keep warm and to sleep."
 Not used: sfzoo.org/arctic-hare (served the zoo's A-Z index, no hare page); canadianbiodiversity.mcgill.ca (account suspended page).
 Said as facts in the film (three fact boards, questions, recap): an Arctic hare digs in the snow with its strong claws, to find food under
 the snow [ADW, NW, NG]; in winter its coat is white, like the snow [NG, ADW, NW]; it can hop on its back legs [NW, ADW]. Shown and said
 by Milo: the food it digs up is a little willow plant [ADW, NW, WP]; a white coat is hard to see on white snow [NG "camouflage"].
 NOT said as facts: speed, feet size or fur, groups, shelters, summer colour, where exactly it lives. The black ear tips are drawn [ADW].
 That the hare stops digging when someone comes close and comes out when Poppy is still is the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10 as A10         # kit.PT["bear"], bear_belly, snowhill, arctic_eve
import art_za_ep13 as A13         # think_bulb
import art_za_ep42 as A42         # icewall, icicles
import art_za_ep51 as A           # the hare, the bank, puffs, holes, wind, snowball, flakes, sprig, boards
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

GA, IW, TY = 930, 858, A10.TOP_Y              # the snow line of "arctic" (and arctic_eve), the ice floor of "icewall", the flat top of "snowhill"
ICEP = {"arctic", "icewall", "snowhill", "arctic_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Poppy's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78%. Done BEFORE the words are placed (za_ep46, za_ep48, za_ep49)."""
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


EP = {"id": "za_ep51", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Is Digging in the Snow?", "thumb_text": "PUFF, PUFF!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is digging in the snow? Little puffs of snow fly up behind a snow bank near Poppy, and Poppy the polar bear cub wants "
                      "to know who is digging. Is it the wind? A snowball? Snowflakes? Every time Poppy and Milo come close, there is only a "
                      "little hole in the snow! Then Poppy has her very own idea. A gentle Arctic adventure for ages 2-6 about keeping still and "
                      "watching, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that an Arctic hare digs in the snow with its strong claws to find food, that its winter coat is white like the "
                      "snow, and that it hops on its back legs.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (arctic hare); Animal Diversity Web, University of Michigan (Lepus arcticus); "
                      "NatureWorks, New Hampshire PBS (Arctic hare)."),
      "tags": ["arctic hare", "arctic hare for kids", "hare cartoon", "snow animals for kids", "polar bear cub", "polar bear for kids",
               "arctic animals for kids", "winter animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

PB = lambda x, y=GA, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GA + 60, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping still
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "arctic": [PB(560), MI(820, 520)],
    "icewall": [PB(840, IW), MI(1240, 560)],
    "snowhill": [PB(420, TY, .5), MI(1000, 420)],
    "arctic_eve": [PL(360), MI(220, 600)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=840, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

BX = 1320                                  # the middle of the snow bank on "arctic"
BT = GA + 6 - A.BANK_H                     # the top of the bank (726)
BANK = lambda: prop("bk", A.bank, BX, GA + 6, 1.0)
HUP = lambda: prop("hup", A.harup, BX - 30, BT + 6, .62)                      # the hare behind the bank (drawn BEFORE the bank)
PUFF = lambda x=BX - 40, y=BT + 20, s=1.4: prop("pf", A.puffs, x, y, s, True)  # a burst of snow behind the bank (hidden until it puffs)
HOLE = lambda pid="ho", x=BX - 420, y=GA + 30, s=.8, h=False: prop(pid, A.hole, x, y, s, h)
HARE = lambda x=BX - 60, y=BT + 14, s=.62, look=0, pid="hr": prop(pid, lambda q: A.hare(q, look), x, y, s)          # the hare on the bank top
HAREG = lambda x=980, s=.62, look=0, pid="hr": prop(pid, lambda q: A.hare(q, look), x, GA + 6, s)                   # the hare on the snow
SPRIG = lambda x, y=GA + 8, s=.8, pid="sg", h=False: prop(pid, A.sprig, x, y, s, h)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
ICI = lambda x=590, y=372, s=1.0: prop("ici", A42.icicles, x, y, s)
WIND = lambda x=760, y=620, s=1.0: prop("wd", A.wind, x, y, s)
BALL = lambda x=560, y=TY, s=.8: prop("sb", A.snowball, x, y, s)
TRACK = lambda: prop("tk", lambda q: A.track(q, 1060, A10.SLOPE), 640, A10.hill_y(640) + 4, 1.0)
FLAKES = lambda x=960, y=380, s=1.0: prop("fl", A.flakes, x, y, s)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)


def PUFFS(at, n=2, what="snow puffs up behind the bank"):
    """a burst of snow: the hidden wrapper shows, each puff flies up and fades (the start state sits inside the hidden wrapper, CARTOON_RUN)"""
    return [("to", at, "#{p}pf_w", {"opacity": 1, "duration": .05}, ""),
            ("fromto", at, "#{p}pf-a,#{p}pf-b,#{p}pf-c,#{p}pf-d,#{p}pf-e", {"y": 20, "scale": .8, "opacity": 1, "transformOrigin": "50% 50%"},
             {"y": -180, "scale": 1.4, "opacity": 0, "duration": 1.1, "ease": "power2.in", "stagger": {"each": .08, "repeat": n - 1, "repeatDelay": .25}}, what)]
def HUP_AT(y): return [("fromto", 0.02, "#{p}hup-in", {"y": y}, {"y": y, "duration": .05}, "")]
def HUP_TO(at, y, d=1.2, what="two long ears pop up over the snow bank"): return [("to", at, "#{p}hup-in", {"y": y, "duration": d, "ease": "back.out(1.6)"}, what)]
def EARS(at, n=2, who="hup"): return [("to", at, "#{p}%s-ears" % who, {"rotation": 7, "transformOrigin": "50% 100%", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the long ears wiggle")]
def DIG(at, n=4, who="hr"): return [("to", at, "#{p}%s-paw" % who, {"rotation": -32, "svgOrigin": "-50 -150", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the hare digs with its front paws")]
def HHOP(at, n=1, who="hr", h=90): return [("to", at, "#{p}%s-in" % who, {"y": -h, "duration": .24, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, "the hare hops")]
def NOSE(at, n=3, who="hr"): return [("to", at, "#{p}%s-nose" % who, {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .14, "yoyo": True, "repeat": 2 * n - 1}, "the nose twitches")]
def HR_AT(o, who="hr"): return [("fromto", 0.02, "#{p}%s_w" % who, {"opacity": o}, {"opacity": o, "duration": .05}, "")]
def HOPOUT(at, dx=-120, dy=320):
    """the hare hops up out of the snow onto the bank top: the one behind the bank goes, the one on the bank comes up from behind it"""
    return [("to", at, "#{p}hup-in", {"y": -60, "duration": .3, "ease": "power1.out"}, "the hare springs up"),
            ("to", at, "#{p}hup_w", {"opacity": 0, "duration": .15, "delay": .3}, ""),
            ("fromto", at, "#{p}hr-in", {"x": dx, "y": dy}, {"x": 0, "y": 0, "duration": .7, "delay": .3, "ease": "back.out(1.4)"}, "and hops up on top of the bank"),
            ("to", at, "#{p}hr_w", {"opacity": 1, "duration": .15, "delay": .3}, "")]
def BLOW(at, d=3.0): return [("fromto", at, "#{p}wd-in", {"x": -900, "opacity": 0}, {"x": 700, "opacity": 1, "duration": d, "ease": "none"}, "the wind blows the snow along, flat")]
def ROLL(at, d=3.0, x1=1600):
    return [("to", at, "#{p}sb_w", {"x": f"+={x1 - 560}", "y": f"+={A10.hill_y(x1) - TY}", "duration": d, "ease": "power1.in"}, "the snowball rolls down the hill"),
            ("to", at, "#{p}sb", {"rotation": 720, "transformOrigin": "50% 50%", "duration": d, "ease": "power1.in"}, ""),
            ("fromto", at, "#{p}tk-in", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "duration": d, "ease": "power1.in"}, "it leaves a long line")]
def FALL(at, d=4.0): return [("fromto", at, "#{p}fl-%d" % k, {"y": -360, "rotation": 0}, {"y": 40 + 30 * k, "rotation": 120, "duration": d + .3 * k, "ease": "sine.out"}, "snowflakes float softly down" if k == 0 else "") for k in range(6)]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep49's (za_ep48's and za_ep33's, checked by listen.py there; score_za_ep51 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # dig, dig, dig in the snow so deep (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # hop, hop, hop on two big feet (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Dig, dig, dig in the snow so deep! A little plant to find and eat! Hop, hop, hop on two big feet! An Arctic hare is oh, so sweet!"

NEAR = [PB(560), MI(860, 600)]
CLOSE = [PB(860), MI(700, 560)]
SHORE = [PB(560), MI(900, 650)]
WALL = [PB(840, IW), MI(1240, 600)]
TOP = [PB(420, TY, .5), MI(1250, 540)]
WAIT = [PL(520), MI(300, 660)]
MEET = [PB(420), MI(220, 520)]
EVE = [PL(360), MI(220, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: snow puffs up behind a snow bank
    S("arctic", (1060, 640, 1300), "Who is digging in the snow? Look! Puff, puff! Little puffs of snow, flying up! Who is it?", beat="hook", tag="hook: snow puffs up",
      cam2=(1000, 640, 1560), actors=[PB(640), MI(820, 520)], hide=["milo"], props=[BANK(), HOLE("ho", BX - 40, BT + 40, .6), PUFF()],
      fx=[("face", 0.02, "poppy", "wow"), LOOK(0.3, 6), ("hop", "w:Look!", "poppy"), LOOK("w:Who:2", 4)] + PUFFS(0.02, 2) + PUFFS("w:Puff,:1", 2) + PUFFS("w:flying", 2),
      words=[("w:digging", "WHO?", .72, .22, .9, "sun"), ("w:Puff,:1", "PUFF, PUFF!", .72, .36, .5, "pill")]),
    S("arctic", (1200, 620, 1100), "Is the snow flying up, or falling down?", q=True, beat="hook", tag="question: up or down", pause=3.2,
      cam2=(1180, 640, 1400), actors=NEAR, hide=["milo", "poppy"], props=[BANK(), PUFF()],
      fx=[("signs", "w:up,", ["UP", "DOWN"], 0, "wait:1.8")] + PUFFS(0.2, 2) + PUFFS("wait:0.6", 3)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Poppy wants to know who is digging
    S("arctic", (1000, 600, 1800), "Hello, I'm Milo! This is Poppy, the polar bear cub. And somebody is digging, behind that snow bank.", trans="cut", beat="goal", tag="Poppy and the snow bank",
      cam2=(1000, 620, 1640), actors=NEAR, props=[BANK(), PUFF()],
      fx=[("hop", "w:Milo!", "milo"), ("nod", "w:Poppy,", "poppy"), ("fly", "w:This", "milo", 1000, 580, 1.8), LOOK("w:digging,", 6)] + PUFFS("w:somebody", 2) + PUFFS("w:bank.", 2),
      words=[("w:Poppy,", "POPPY", .3, .4, .6, "pill"), ("w:digging,", "DIGGING!", .72, .26, .56, "sun")]),
    S("arctic", PC("arctic", 860, stage=NEAR), "Who is digging? What is it doing? I want to find out!", who="poppy", beat="goal", tag="Poppy: I want to find out",
      actors=NEAR, hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), LOOK("w:doing?", 6), ("face", "w:want", "poppy", "happy"), ("hop", "w:find", "poppy")],
      words=[("w:digging?", "WHO?", .3, .22, .8, "sun"), ("w:find", "LET'S FIND OUT!", .3, .38, .5, "pill")]),
    S("arctic", (1100, 640, 1500), "Poppy and Milo tiptoe closer, and peek over the snow bank. But look! Only a little hole. Nobody is there!", beat="goal", tag="peek: only a hole",
      cam2=(1150, 650, 1400), actors=NEAR, props=[BANK(), HOLE("ho", BX + 40, BT + 52, .6)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", 260, 2.4), ("fly", 0.3, "milo", 1300, 650, 2.6), ("face", "w:Only", "poppy", "wow"), ("face", "w:Nobody", "milo", "wow")],
      words=[("w:closer,", "CLOSER...", .3, .24, .56, "pill"), ("w:hole.", "A HOLE!", .3, .36, .8, "sun")]),
    S("arctic", (760, 640, 1300), "Can you dig with your hands, like this? Dig, dig, dig, in the snow!", q=True, beat="goal", tag="copy me: dig", pause=3.0,
      cam2=(760, 650, 1500), actors=[PB(560), MI(1150, 700)], props=[HOLE("ho", 1000, GA + 30, .8)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:dig", "milo"), ("nod", "w:Dig,:1", "poppy"), ("hop", "w:Dig,:3", "poppy"), ("hop", "wait:0.6", "milo"), ("hop", "wait:1.6", "poppy")],
      words=[("w:Dig,:1", "DIG, DIG!", .52, .2, .7, "sun"), ("wait:0.4", "YOUR TURN!", .52, .32, .56, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1 (Poppy's guess): the wind? It blows the snow along, flat
    S("icewall", (1000, 560, 1800), "Maybe it is the wind! Poppy knows the wind. Whoosh! It blows the snow, all along the ice.", trans="cut", beat="obstacle1", tag="the wind?",
      cam2=(900, 560, 1560), actors=[PB(1180, IW), MI(1500, 640)], props=[ICI(), WIND(900, IW - 40, .6)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.3, "poppy", -330, 3.2), ("fly", 0.4, "milo", 1500, 600, 2.4), LOOK("w:Whoosh!", -6)] + BLOW("w:Whoosh!", 3.0),
      words=[("w:wind!", "THE WIND?", .6, .24, .66, "sun"), ("w:Whoosh!", "WHOOSH!", .6, .38, .56, "pill")]),
    S("icewall", (700, 650, 1100), "But the wind blows the snow flat. Swish, swish! It does not dig a round hole.", beat="obstacle1", tag="the wind blows it flat",
      cam2=(680, 640, 1000), actors=WALL, hide=["milo"], props=[ICI(), WIND(700, IW - 10, .5)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -8), ("nod", "w:flat.", "poppy")] + BLOW("w:wind", 2.6) + BLOW("w:Swish,:2", 2.4),
      words=[("w:flat.", "FLAT!", .72, .2, .66, "sun"), ("w:round", "NO HOLE!", .74, .32, .5, "pill")]),
    S("arctic", (1200, 620, 1200), "And look, by the snow bank! Puff, puff! Snow flies up again, and there is a new little hole.", beat="obstacle1", tag="puff again: a new hole",
      cam2=(1180, 630, 1080), actors=NEAR, hide=["milo", "poppy"], props=[BANK(), HOLE("ho", BX - 100, BT + 56, .6, True), PUFF()],
      fx=PUFFS("w:Puff,:1", 2) + PUFFS("w:again,", 2) + [("show", "w:new", "ho")],
      words=[("w:Puff,:1", "PUFF, PUFF!", .26, .26, .6, "sun"), ("w:hole.", "A NEW HOLE!", .26, .4, .5, "pill")]),
    S("icewall", (780, 560, 1300), "Does the wind dig a round hole? Yes, or no?", q=True, beat="obstacle1", tag="question: does the wind dig", pause=3.2,
      cam2=(780, 560, 1590), actors=WALL, hide=["milo"], props=[ICI(), WIND(760, IW - 30, .55)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, -8), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")] + BLOW("w:wind", 3.0)),
    # ------------------------------------------------------------ OBSTACLE 2 (Milo's guess): a snowball? It rolls down the hill and leaves a long line
    S("snowhill", WIDE, "Maybe it is a snowball! Look, Poppy pushes one, down the big snowy hill. Roll, roll, roll!", trans="cut", beat="obstacle2", tag="a snowball?",
      cam2=(1060, 600, 1700), actors=TOP, props=[TRACK(), BALL()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 1400, 580, 1.6), ("nod", "w:pushes", "poppy"), LOOK("w:Roll,:1", 14)] + ROLL("w:pushes", 3.4),
      words=[("w:snowball!", "A SNOWBALL?", .45, .26, .62, "sun"), ("w:Roll,:1", "ROLL, ROLL!", .45, .4, .52, "pill")]),
    S("snowhill", (1300, 760, 1100), "But a snowball rolls along. It leaves a long, long line in the snow. Not a round hole!", beat="obstacle2", tag="a long line",
      cam2=(1320, 750, 1000), actors=TOP, hide=["milo", "poppy"], props=[TRACK(), BALL(1600, A10.hill_y(1600))],
      fx=[("fromto", 0.02, "#{p}tk-in", {"scaleX": 1}, {"scaleX": 1, "duration": .05}, ""),
          ("to", "w:rolls", "#{p}sb", {"rotation": 40, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the snowball rocks"),
          ("to", "w:long,", "#{p}tk-in", {"opacity": .4, "duration": .3, "yoyo": True, "repeat": 3}, "the long line shines")],
      words=[("w:line", "A LONG LINE", .3, .3, .5, "pill"), ("w:round", "NOT A HOLE!", .3, .44, .5, "sun")]),
    S("arctic", (1060, 640, 1500), "Milo flies to the snow bank, to look. Puff! Snow flies up. But when he gets there, nobody is there.", beat="obstacle2", tag="Milo flies: nobody",
      cam2=(1080, 650, 1400), actors=[PB(660), MI(960, 580)], props=[BANK(), HOLE("ho", BX + 60, BT + 52, .6), PUFF()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 1100, 620, 2.4), ("fly", "w:gets", "milo", 1380, 650, 1.2), ("face", "w:nobody", "milo", "wow"), ("face", "w:nobody", "poppy", "wow")]
         + PUFFS("w:Puff!", 2),
      words=[("w:Puff!", "PUFF!", .3, .24, .7, "sun"), ("w:nobody", "NOBODY!", .3, .38, .52, "pill")]),
    S("snowhill", (1300, 760, 1000), "What does a snowball do? Roll along, or dig a hole?", q=True, beat="obstacle2", tag="question: roll or dig", pause=3.2,
      cam2=(1300, 760, 1300), actors=TOP, hide=["milo", "poppy"], props=[TRACK(), BALL(1600, A10.hill_y(1600))],
      fx=[("fromto", 0.02, "#{p}tk-in", {"scaleX": 1}, {"scaleX": 1, "duration": .05}, ""), ("signs", "w:Roll", ["ROLL", "DIG"], 0, "wait:1.8"),
          ("to", "w:snowball", "#{p}sb", {"rotation": 30, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 9}, "the snowball rocks")]),
    # ------------------------------------------------------------ OBSTACLE 3: snowflakes? They float softly DOWN; this snow flies UP
    S("arctic", (760, 520, 1500), "Then, snowflakes begin to fall. Maybe the puffs are snowflakes!", trans="cut", beat="obstacle3", tag="snowflakes?",
      cam2=(760, 540, 1400), actors=SHORE, props=[FLAKES(800, 380, .9)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:snowflakes", -14), ("face", "w:Maybe", "poppy", "wow"), ("fly", "w:Maybe", "milo", 1260, 660, 1.4)] + FALL(0.2, 3.6),
      words=[("w:snowflakes!", "SNOWFLAKES?", .5, .24, .62, "sun")]),
    S("arctic", (900, 480, 1100), "Snowflakes float softly, down, down, down. But the puffs fly up!", beat="obstacle3", tag="flakes float down",
      cam2=(920, 470, 1000), actors=SHORE, hide=["milo", "poppy"], props=[FLAKES(900, 380, .8)],
      fx=FALL(0.2, 4.0),
      words=[("w:down,:1", "DOWN, DOWN!", .3, .3, .6, "pill"), ("w:up!", "PUFFS FLY UP!", .66, .62, .5, "sun")]),
    S("arctic", (1100, 640, 1500), "Puff, puff, by the snow bank again! Poppy hurries closer. Pat, pat, pat! Only a hole again.", beat="obstacle3", tag="Poppy hurries: only a hole",
      cam2=(1150, 650, 1400), actors=NEAR, hide=["milo"], props=[BANK(), HOLE("ho", BX + 40, BT + 52, .6), PUFF()],
      fx=PUFFS("w:Puff,:1", 2) + [("face", 0.02, "poppy", "happy"), ("walk", "w:hurries", "poppy", 240, 1.6), ("face", "w:Only", "poppy", "wow")],
      words=[("w:Pat,:1", "PAT, PAT, PAT!", .3, .22, .5, "pill"), ("w:Only", "ONLY A HOLE!", .3, .34, .56, "sun")]),
    S("arctic", (900, 480, 1000), "Do snowflakes fly up, or float down?", q=True, beat="obstacle3", tag="question: up or down flakes", pause=3.2,
      cam2=(900, 480, 1300), actors=SHORE, hide=["milo", "poppy"], props=[FLAKES(900, 400, .9)],
      fx=[("signs", "w:up,", ["UP", "DOWN"], 1, "wait:1.8")] + FALL(0.2, 5.0)),
    # ------------------------------------------------------------ LOW MOMENT: Poppy a little sad (gentle: nobody cries, Milo stays)
    S("arctic_eve", (900, 620, 1500), "Not the wind. Not a snowball. Not snowflakes. And every time, only a little hole. Poppy feels a little sad.", trans="cut", beat="low", tag="Poppy a little sad",
      cam2=(860, 640, 1320), actors=[PB(620), MI(1000, 620)],
      fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Not:1", 6), LOOK("w:every", -2), ("fly", "w:every", "milo", 960, 620, 1.6), LOOK("w:sad.", 12)],
      words=[("w:wind.", "NOT THE WIND", .87, .2, .4, "pill"), ("w:snowball.", "NOT A SNOWBALL", .87, .3, .4, "pill"), ("w:snowflakes.", "NOT SNOWFLAKES", .87, .4, .4, "pill")]),
    S("arctic_eve", PC("arctic_eve", 800, stage=[PB(620), MI(1000, 620)]), "Maybe I will never know who is digging.", who="poppy", beat="low", tag="Poppy: maybe never",
      actors=[PB(620), MI(1000, 620)], hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:Maybe", 14)],
      words=[("w:never", "MAYBE NOT...", .14, .62, .36, "pill")]),
    S("arctic_eve", (840, 680, 1200), "It's okay, Poppy. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(840, 690, 1100), actors=[PB(620), MI(1040, 640)],
      fx=[("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 1040, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "poppy", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .87, .6, .44, "sun"), ("w:think,", "LET'S THINK!", .87, .7, .4, "pill")]),
    S("arctic_eve", (780, 700, 1200), "How does Poppy feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(780, 690, 1500), actors=[PB(620), MI(1000, 620)], hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), LOOK("wait:1.0", 10)]),
    # ------------------------------------------------------------ SOLUTION: Poppy's own idea: do not go close; lie far away, very still, and watch
    S("arctic", PC("arctic", 980, -200, 20, stage=SHORE), "I know! Every time we come close, the digging stops. So I will stay far away, very still, and watch!", who="poppy", beat="solution", tag="Poppy's idea: far away and still",
      actors=SHORE, hide=["milo"], props=[BULB(900, 640)],
      fx=[("face", 0.02, "poppy", "wow"), ("show", "w:know!", "bulb"), LOOK("w:close,", 6), ("face", "w:So", "poppy", "happy"), ("nod", "w:far", "poppy"), ("hop", "w:watch!", "poppy")],
      words=[("w:far", "FAR AWAY", .24, .2, .56, "pill"), ("w:still,", "VERY STILL!", .24, .34, .5, "sun")]),
    S("arctic", WIDE, "So Poppy lies down, far from the snow bank. She keeps very, very still. And she watches, and waits.", trans="cut", beat="solution", tag="Poppy lies still and watches",
      cam2=(900, 600, 1700), actors=WAIT, props=[BANK()],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 320, 680, 1.8), LOOK("w:watches,", 4), ("nod", "w:still.", "poppy")],
      words=[("w:still.", "VERY STILL...", .5, .22, .6, "pill"), ("w:watches,", "WATCH...", .5, .36, .7, "sun")]),
    S("arctic", (700, 680, 1200), "Can you keep still, and watch, like Poppy? Quiet as snow. Don't move!", q=True, beat="solution", tag="copy me: keep still and watch", pause=3.0,
      cam2=(720, 670, 1480), actors=[PL(520), MI(780, 700)],
      fx=[("face", 0.02, "poppy", "happy"), ("face", "w:Quiet", "milo", "wow"), ("nod", "w:Quiet", "poppy"), ("hop", "wait:2.0", "milo")],
      words=[("w:Quiet", "QUIET...", .86, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .86, .4, .6, "pill")]),
    S("arctic", (1300, 690, 1000), "And there! Two long ears pop up, over the snow bank. White ears, with little black tips!", beat="solution", tag="two long ears pop up",
      cam2=(1290, 670, 1200), actors=WAIT, hide=["milo", "poppy"], props=[HUP(), BANK()],
      fx=HUP_AT(A.UP_GONE) + HUP_TO("w:there!", 200, 1.0) + EARS("w:ears", 3) + EARS("w:tips!", 2),
      words=[("w:there!", "THERE!", .26, .26, .8, "sun"), ("w:ears", "LONG EARS!", .26, .4, .6, "pill")]),
    S("arctic", (1100, 560, 1700), "Up it hops, on top of the snow bank. Dig, dig, dig, with its claws! It is an Arctic hare!", beat="solution", tag="hop: an Arctic hare",
      cam2=(1060, 600, 1600), actors=WAIT, hide=["milo"], props=[HUP(), BANK(), HARE(), PUFF(BX - 200, BT + 10, .8)],
      fx=HUP_AT(200) + HR_AT(0) + [("face", 0.02, "poppy", "happy"), ("face", "w:Arctic", "poppy", "wow")] + HOPOUT("w:Up") + DIG("w:Dig,:1", 6) + PUFFS("w:Dig,:1", 2) + NOSE("w:hare!", 3),
      words=[("w:Dig,:1", "DIG, DIG!", .3, .24, .62, "sun"), ("w:hare!", "AN ARCTIC HARE!", .3, .38, .5, "pill")]),
    S("arctic", (900, 640, 1500), "Hello, Arctic hare! You were digging!", who="poppy", beat="solution", tag="Poppy: hello, hare",
      cam2=(910, 650, 1420), actors=MEET, hide=["milo"], props=[BANK(), HARE()],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hello,", "poppy"), LOOK("w:digging!", 4), ("hop", "w:digging!", "poppy")] + EARS("w:Hello,", 2, "hr") + NOSE("w:digging!", 3),
      words=[("w:Hello,", "HELLO!", .45, .2, .7, "sun"), ("w:digging!", "IT WAS YOU!", .45, .32, .56, "pill")]),
    S("arctic", (920, 620, 1420), "Who was digging in the snow? A hare, or a fish?", q=True, beat="solution", tag="question: hare or fish", pause=3.2,
      cam2=(920, 620, 1700), actors=MEET, hide=["milo"], props=[BANK(), HARE()],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:hare,", ["HARE", "FISH"], 0, "wait:1.8"), ("hop", "wait:1.4", "poppy")] + EARS("wait:0.6", 2, "hr") + NOSE(0.6, 2)),
    S("arctic", (1180, 640, 1100), "Look, Poppy! It found a little green plant, under the snow. Munch, munch!", beat="solution", tag="Milo: it found a plant",
      actors=[PB(420), MI(790, 800)], hide=["poppy"], props=[BANK(), HARE(), SPRIG(BX - 190, BT + 16, .6, h=True)],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:found", "milo"), ("face", "w:Munch,", "milo", "wow"), ("show", "w:plant,", "sg")] + DIG(0.3, 4) + NOSE("w:Munch,", 4),
      words=[("w:plant,", "A LITTLE PLANT!", .32, .2, .5, "pill"), ("w:Munch,", "MUNCH!", .32, .31, .66, "sun")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1700), "An Arctic hare digs in the snow, with its strong claws. It finds food, under the snow!", trans="cut", beat="fact", tag="fact: it digs for food",
      cam2=(960, 550, 1560), props=[prop("db", A.digboard, 960, 560, 1.15)],
      fx=[("to", "w:digs", "#{p}db-paw", {"rotation": -30, "svgOrigin": "-50 -150", "duration": .16, "yoyo": True, "repeat": 7}, "the hare digs"),
          ("fromto", "w:claws.", "#{p}db-puff", {"y": 0, "opacity": 1}, {"y": -40, "opacity": .3, "duration": .4, "yoyo": True, "repeat": 3}, "snow puffs up"),
          ("to", "w:food,", "#{p}db-plant", {"scale": 1.15, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the plant under the snow"),
          ("to", "w:under", "#{p}db-arrow", {"y": 24, "duration": .35, "yoyo": True, "repeat": 3}, "the arrow points down")],
      words=[("w:claws.", "CLAWS!", .5, .22, .7, "sun"), ("w:food,", "FOOD!", .74, .3, .6, "pill")]),
    S("paper_blue", (960, 600, 1500), "What does an Arctic hare dig with? Its claws, or its tail?", q=True, beat="fact", tag="question: claws or tail", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("db", A.digboard, 960, 660, .8)],
      fx=[("signs", "w:claws,", ["CLAWS", "TAIL"], 0, "wait:1.8"), ("to", "w:dig", "#{p}db-paw", {"rotation": -30, "svgOrigin": "-50 -150", "duration": .18, "yoyo": True, "repeat": 21}, "the hare digs")]),
    S("paper", (960, 540, 1700), "In winter, an Arctic hare's coat is white, like the snow. White on white! It is hard to see.", beat="fact", tag="fact: white winter coat",
      cam2=(960, 550, 1560), props=[prop("cb", A.coatboard, 960, 560, 1.15)],
      fx=[("fromto", "w:winter,", "#{p}cb-f", {"y": -60}, {"y": 40, "duration": 3.0, "ease": "sine.out"}, "snow falls"),
          ("to", "w:white,", "#{p}cb-hare", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the white hare"),
          ("to", "w:hard", "#{p}cb-hare", {"opacity": .55, "duration": .5, "yoyo": True, "repeat": 1}, "hard to see")],
      words=[("w:white,", "WHITE!", .3, .22, .7, "sun"), ("w:hard", "HARD TO SEE!", .7, .22, .5, "pill")]),
    S("paper", (960, 600, 1500), "What color is its winter coat? White, or brown?", q=True, beat="fact", tag="question: white or brown", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("cb", A.coatboard, 960, 650, .8)],
      fx=[("signs", "w:White,", ["WHITE", "BROWN"], 0, "wait:1.8"), ("fromto", "w:coat?", "#{p}cb-f", {"y": -60}, {"y": 40, "duration": 5.0, "ease": "sine.out"}, "snow falls")]),
    S("paper_pink", (960, 540, 1700), "And an Arctic hare can hop, on its back legs. Hop, hop, hop!", beat="fact", tag="fact: it hops",
      cam2=(960, 550, 1560), props=[prop("hb", A.hopboard, 960, 560, 1.15)],
      fx=[("fromto", "w:hop,:1", "#{p}hb-hare", {"x": -160, "y": 60}, {"x": 160, "y": 60, "duration": 1.6, "ease": "none"}, "the hare hops across"),
          ("to", "w:hop,:1", "#{p}hb-hare", {"y": "-=80", "duration": .4, "yoyo": True, "repeat": 3, "ease": "power1.out"}, ""),
          ("to", "w:legs.", "#{p}hb-prints", {"opacity": .4, "duration": .3, "yoyo": True, "repeat": 3}, "the prints in the snow")],
      words=[("w:legs.", "BACK LEGS", .3, .22, .56, "pill"), ("w:hop,:1", "HOP, HOP!", .7, .22, .66, "sun")]),
    S("paper_pink", (960, 560, 1300), "Can you hop, like an Arctic hare? Hop, hop, hop, on the spot!", q=True, beat="fact", tag="copy me: hop", pause=3.0,
      cam2=(960, 560, 1600), props=[prop("hb", A.hopboard, 960, 680, .75)],
      fx=[("to", "w:hop,:1", "#{p}hb-hare", {"y": "-=70", "duration": .3, "yoyo": True, "repeat": 15, "ease": "power1.out"}, "the hare hops")],
      words=[("w:hop,:1", "HOP!", .36, .22, .7, "sun"), ("wait:0.4", "YOUR TURN!", .66, .22, .6, "pill")]),
    S("paper_pink", (960, 600, 1500), "How does an Arctic hare move? Does it hop, or does it fly?", q=True, beat="fact", tag="question: hop or fly", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("hb", A.hopboard, 960, 660, .8)],
      fx=[("signs", "w:hop,", ["HOP", "FLY"], 0, "wait:1.8"), ("to", "w:move?", "#{p}hb-hare", {"y": "-=60", "duration": .3, "yoyo": True, "repeat": 19, "ease": "power1.out"}, "the hare hops")]),
    # ------------------------------------------------------------ WARM ENDING: the evening; a new friend; the rhyme and the tune
    S("arctic_eve", WIDE, "In the evening, the Arctic hare munches its plant, near Poppy. Poppy keeps still, and says hello. And the hare wiggles its ears!", trans="cut", beat="ending", tag="the evening: together",
      cam2=(900, 580, 1700), actors=EVE, props=[HAREG(820, .58), SPRIG(740, GA + 8, .5)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.3, "milo", 300, 640, 1.8), LOOK("w:hello.", 4), ("nod", "w:hello.", "poppy")] + NOSE("w:munches", 4) + EARS("w:wiggles", 3, "hr"),
      words=[("w:munches", "MUNCH, MUNCH", .76, .24, .56, "pill"), ("w:hello.", "HELLO!", .76, .36, .7, "sun")]),
    S("arctic_eve", PC("arctic_eve", 900, stage=MEET), "Hooray! I have a new friend! Keeping still was the best way!", who="poppy", beat="ending", tag="Poppy: a new friend",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray!", "poppy"), ("hop", "w:friend!", "poppy"), LOOK("w:best", 6)],
      words=[("w:Hooray!", "HOORAY!", .3, .22, .8, "sun"), ("w:best", "THE BEST WAY!", .3, .38, .56, "pill")]),
    S("arctic_eve", PC("arctic_eve", 1000, -200, 20, stage=MEET), RHYME, who="poppy", beat="ending", tag="the hare rhyme",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Dig,:1", "poppy"), LOOK("w:plant", 8), ("hop", "w:Hop,:1", "poppy"), ("nod", "w:feet!", "poppy"), ("hop", "w:sweet!", "poppy")],
      words=[("w:Dig,:1", "DIG, DIG, DIG!", .24, .22, .44, "pill"), ("w:Hop,:1", "HOP, HOP!", .24, .34, .5, "sun"), ("w:hare", "AN ARCTIC HARE!", .24, .46, .42, "pill")]),
    S("arctic_eve", (760, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the hare tune", cam2=(720, 600, 1600),
      actors=[PB(420), MI(700, 600)], props=[HAREG(900, .58)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", TB(1), "milo", 760, 560, 2.0), ("hop", TB(2), "poppy"), ("nod", TB(4), "poppy"), ("fly", TB(6), "milo", 700, 600, 2.0), LOOK(TB(6), 6),
          ("hop", TB(8), "poppy"), ("fly", TB(11), "milo", 760, 560, 2.0), ("hop", TB(14), "poppy")]
         + HHOP(TB(0), 1) + EARS(TB(3), 3, "hr") + HHOP(TB(7), 1) + NOSE(TB(10), 4) + HHOP(TB(13), 1)
         + [("word", TB(0), "DIG, DIG, DIG!", {"x": 1180, "y": 300, "size": 54, "cls": "sun", "hold": 4.4}),
            ("word", TB(8), "HOP, HOP!", {"x": 1180, "y": 300, "size": 60, "cls": "pill", "hold": 4.4})]),
    S("arctic_eve", MC("arctic_eve", 820, stage=[PB(420), MI(560, 520)]), "Poppy, you stayed far away, and you watched. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=[PB(420), MI(560, 520)], hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:watched.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .3, .7, "sun")]),
    S("arctic_eve", (740, 620, 1400), "Do you remember? Did Poppy keep still, or did she run?", q=True, beat="ending", tag="question: still or run", pause=3.2,
      cam2=(760, 620, 1700), actors=MEET, hide=["milo"], props=[HAREG(900, .58)],
      fx=[("face", 0.02, "poppy", "happy"), ("signs", "w:still,", ["STILL", "RUN"], 0, "wait:1.8"), ("hop", "wait:1.8", "poppy")] + EARS("wait:0.6", 2, "hr")),
    S("paper_blue", (960, 600, 1500), "And what did the hare dig up, to eat? A little plant, or a ball?", q=True, beat="ending", tag="question: plant or ball", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("db", A.digboard, 960, 650, .8)],
      fx=[("signs", "w:plant,", ["PLANT", "BALL"], 0, "wait:1.8"), ("to", "w:dig", "#{p}db-plant", {"scale": 1.12, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 15}, "the plant under the snow")]),
    S("arctic_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(840, 600, 1700),
      actors=[PB(420), MI(700, 600)], props=[HAREG(900, .58)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", "w:plant", "milo", 760, 560, 1.6), ("hop", "w:Hop,:1", "poppy"), ("fly", "w:hare", "milo", 700, 600, 1.6), ("hop", "w:sweet!", "poppy")]
         + EARS("w:Dig,:1", 2, "hr") + NOSE("w:eat!", 3) + HHOP("w:Hop,:2", 2) + EARS("w:sweet!", 2, "hr"),
      words=[("w:Dig,:1", "DIG, DIG, DIG!", .8, .2, .46, "pill"), ("w:Hop,:1", "HOP, HOP!", .8, .3, .52, "sun"), ("w:hare", "AN ARCTIC HARE!", .8, .4, .44, "pill")]),
    S("arctic_eve", (700, 600, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(720, 580, 1560),
      actors=[PB(420), MI(700, 600)], props=[HAREG(900, .58)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", 0.6, "poppy"), ("fly", 1.0, "milo", 740, 580, 1.8), ("hop", 3.2, "poppy")] + HHOP(0.3, 1) + EARS(1.6, 3, "hr"),
      words=[(TB(3), "FRIENDS!", .8, .22, .8, "sun")]),
    S("arctic_eve", (720, 600, 1560), "What a snowy, happy day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(740, 590, 1700), actors=[PB(420), MI(700, 620)], props=[HAREG(900, .58)],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:snowy,", "milo"), ("hop", "w:See", "poppy"), ("hop", "w:new", "milo")] + HHOP("w:happy", 1) + EARS("w:adventure,", 3, "hr"),
      words=[("w:friend!", "A NEW FRIEND!", .8, .2, .56, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .84, .18, .7, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep51:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s.get("hide")))[1]["cam2"]

# thumbnail (thumb.py): the promise: the white hare digging on the snow bank, snow flying up, Poppy peeking; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep51": {"place": "arctic", "cam": (1100, 600, 1500),
                "actors": [("bear", 520, 930, .9, False, "")],
                "props": [(A.hare_thumb, 1300, 936, .9)],
                "words": [("PUFF, PUFF!", 1150, 200, 150, "sun", -4)]},
}
