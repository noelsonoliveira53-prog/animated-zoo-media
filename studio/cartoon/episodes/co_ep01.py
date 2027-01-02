"""co_ep01: the opening and the seven bridges of the FIRST 2D compilation of The Animated Zoo (90-day plan, step 3d of the daily run): eight ocean episodes that are
already public, one theme. This file renders only the new pieces (one shot each); `studio/compile2d.py co_ep01` cuts them apart and lays the episodes between them.
Milo and his friends stand in the place of the story that comes next. No facts are stated here: a bridge only names what the next story shows."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep10, art_za_ep12 as A12, art_za_ep13 as A13, art_za_ep24 as A24, art_za_ep35, art_za_ep50 as A50, art_zc_ep14, art_zc_ep29, art_za_ep43 as A43, art_za_ep34, art_za_ep42, art_za_ep58
from kit import Kit, S, prop

EP = {"id": "co_ep01", "kind": "bridges", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 0.4, "intro": False,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Lives in the Big Blue Sea? 8 Ocean Stories with Milo", "thumb_text": "", "series": "", "description": "", "tags": []}
ROCK = A13.ISLE_TOP; RT = A24.REEF_TOP; WL = A12.WL
MR = lambda x, y, s=.5: ("milo", "milo", x, y, s)
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)
T = lambda x, y=480, s=.48: ("tula", "turtle", x, y, s, False)
O = lambda x, y, s=.4: ("ollie", "octopus", x, y, s)
PB = lambda x, y, s=.6: ("poppy", "bear", x, y, s, False)
STAGES = {
    "rainbowreef": [MR(*RT), T(420, 560, .5), O(1000, 905)],
    "opensea": [T(560), MF(1060, 215, .55)],
    "tbeach": [MF(1100, 640, .75)],
    "seagrass": [T(620, 660, .55), MF(1250, 215, .5)],
    "shore": [MR(*ROCK), T(700, 640)],
    "iceedge": [PB(330, 858), MF(860, 560, .66)],
    "reef": [T(620, 600, .55)],
}
K = Kit(STAGES)
WIDE = (960, 540, 1920)
FLAP = lambda at, n=9, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
BOB = lambda at, who, n=7, dy=14: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
HAPPY = lambda *w: [("face", 0.02, x, "happy") for x in w]
SHOTS = [
    S("rainbowreef", WIDE, "Who lives in the big, blue sea? Eight stories, and lots of splashy friends! Come and see!", tag="opening", cam2=(960, 505, 1780),
      fx=HAPPY("tula") + [FLAP(0.1, 15), BOB(0.1, "tula", 11), ("hop", "w:stories,", "milo"), ("hop", "w:Come", "milo")],
      words=[("w:Eight", "8 SEA STORIES!", .62, .22, .75, "sun")]),
    S("opensea", (960, 440, 1700), "Next, somebody very, very big is swimming in the sea!", tag="bridge 2 whale", cam2=(900, 430, 1500),
      props=[prop("fs", A50.spout, 1560, WL + 6, .32)], fx=HAPPY("tula") + [FLAP(0.1), BOB(0.1, "tula"), ("hop", "w:very,", "milo")],
      words=[("w:big", "SO BIG!", .72, .3, .7, "sun")]),
    S("rainbowreef", WIDE, "And who can hide by turning a brand new colour?", tag="bridge 3 octopus", cam2=(960, 505, 1780), actors=[MR(*RT), T(300, 560, .45)],
      fx=HAPPY("tula") + [FLAP(0.1), BOB(0.1, "tula"), ("hop", "w:colour?", "milo")],
      words=[("w:colour?", "WHERE?", .52, .3, .75, "sun")]),
    S("tbeach", (1100, 560, 1700), "Now, off to the beach! Something tiny is wiggling in the sand!", tag="bridge 4 baby turtles", cam2=(1080, 580, 1480),
      fx=[BOB(0.1, "milo", 7, 18), ("hop", "w:tiny", "milo")], words=[("w:tiny", "SO TINY!", .74, .34, .7, "sun")]),
    S("seagrass", WIDE, "Who has a curly tail, and a very round tummy? Swim along with Tula!", tag="bridge 5 seahorse", cam2=(930, 505, 1780),
      fx=HAPPY("tula") + [FLAP(0.1, 11), BOB(0.1, "tula", 8), ("hop", "w:round", "milo")], words=[("w:curly", "CURLY!", .72, .5, .7, "sun")]),
    S("shore", WIDE, "Tula wants to show me something pretty, far across the sea!", tag="bridge 6 reef", cam2=(1080, 480, 1660),
      fx=HAPPY("tula") + [FLAP(0.1), BOB(0.1, "tula"), ("hop", "w:pretty,", "milo")], words=[("w:far", "LET'S GO!", .5, .36, .7, "sun")]),
    S("iceedge", (860, 560, 1720), "Look, the sea is icy cold up here! And somebody has two long tusks!", tag="bridge 7 walrus", cam2=(760, 560, 1500),
      fx=HAPPY("poppy") + [("nod", "w:cold!", "poppy"), ("hop", "w:two", "milo")], words=[("w:two", "TWO TUSKS!", .74, .24, .5, "sun")]),
    S("reef", WIDE, "One more story! Look, something wiggly is waving in the water!", tag="bridge 8 sea garden", cam2=(840, 560, 1660), who="tula",
      fx=HAPPY("tula") + [FLAP(0.1, 11), BOB(0.1, "tula", 8)], words=[("w:wiggly", "WIGGLY!", .72, .28, .7, "sun")]),
]
SHORTS = []
# the thumbnail: three of the friends on one reef, under the whale's own word
THUMBS = {
    "co_ep01": {"place": "rainbowreef", "cam": (800, 560, 1560),
                "actors": [("turtle", 430, 675, .95, False, ""), ("octopus", 1130, 960, .95, False, "")],
                "words": [("SPLASH PARTY!", 860, 150, 160, "sun", -4)]},
}
