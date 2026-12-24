"""co_ep03: the opening and the seven bridges of the THIRD 2D compilation of The Animated Zoo (90-day plan, step 3d of the daily run; format approved by
Noelson Dec 21 2026): eight desert stories that are already public, one theme. This file renders only the new pieces (one shot each);
`studio/compile2d.py co_ep03` cuts them apart and lays the episodes between them. Sandy, Mama and Milo stand in the place of the story that comes next.
No facts are stated here: a bridge only points at what the next story shows, without naming its animal.
Order (studio/compilations/co_ep03.json): za_ep23 the desert flowers, za_ep33 the biggest ears, zc_ep35 a camel's wide feet, za_ep38 a house across the desert,
za_ep48 standing guard on the sand hill, za_ep52 racing along the road, za_ep61 the hole in the big cactus, za_ep56 hopping at night (built Dec 24 2026, daily run)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_za_ep07                # registers kit.PT["camel"] for Mama
import art_za_ep23                # sandflat, rocky
import art_za_ep27                # hotdunes, smallrock, cactusspot, bigdune, dusk
import art_za_ep48                # the little cactus (desertroad uses it)
import art_za_ep52                # desertroad
import art_za_ep61                # the big saguaro with its hole (za_ep61's own drawing)
from kit import Kit, S, prop

EP = {"id": "co_ep03", "kind": "bridges", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 0.4, "intro": False,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}},
      "title": "Who Lives in the Hot, Sandy Desert? 8 Desert Stories with Milo", "thumb_text": "", "series": "", "description": "", "tags": []}
GND = 935
SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MA = lambda x, y=905, s=.8, f=True: ("mama", "camel", x, y, s, f)
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "hotdunes": [MA(1420), SA(760), MI(430, 690)],
    "sandflat": [SA(700), MI(1160, 440)],
    "rocky": [SA(860), MI(1360, 440)],
    "smallrock": [SA(560), MI(1240, GND)],
    "bigdune": [SA(1300), MI(860, 520)],
    "desertroad": [SA(520), MI(980, 470)],
    "cactusspot": [SA(560), MI(960, 430)],
    "dusk": [MA(1460), SA(760), MI(1120, GND)],
}
K = Kit(STAGES)
WIDE = (960, 540, 1920)
BOB = lambda at, who, n=7, dy=14: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
HAPPY = lambda *w: [("face", 0.02, x, "happy") for x in w]
SHOTS = [
    S("hotdunes", WIDE, "Who lives in the hot, sandy desert? Eight desert stories, with Sandy and all our friends! Come and see!", tag="opening", cam2=(960, 505, 1780),
      fx=HAPPY("sandy") + [BOB(0.1, "milo", 9, 16), ("hop", "w:stories,", "milo"), ("nod", "w:Sandy", "sandy"), ("hop", "w:Come", "milo")],
      words=[("w:Eight", "8 DESERT STORIES!", .62, .18, .7, "sun")]),
    S("sandflat", WIDE, "Look, Sandy! Two tall, pointy things are peeking up over the sand. What can they be?", tag="bridge 2 the biggest ears", cam2=(940, 540, 1640),
      fx=HAPPY("sandy") + [BOB(0.1, "milo"), ("nod", "w:pointy", "sandy"), ("hop", "w:What", "milo")], words=[("w:pointy", "WHAT IS THAT?", .3, .22, .7, "sun")]),
    S("rocky", WIDE, "Sandy leaves big, round footprints in the sand. Step, step, step! Why are her feet so big?", tag="bridge 3 wide feet", cam2=(1000, 560, 1640),
      fx=HAPPY("sandy") + [BOB(0.1, "milo"), ("nod", "w:Step,", "sandy"), ("nod", "w:step!", "sandy")], words=[("w:Step,", "STEP, STEP!", .32, .22, .75, "sun")]),
    S("smallrock", WIDE, "Look! That round, bumpy rock was over there yesterday. Can a rock really move?", tag="bridge 4 a house across the desert", cam2=(880, 560, 1640),
      fx=[BOB(0.1, "milo", 5, 10), ("nod", "w:bumpy", "sandy"), ("hop", "w:move?", "milo")], words=[("w:move?", "IT MOVED?", .32, .22, .75, "sun")]),
    S("bigdune", WIDE, "Who is standing up so tall, way up on top of the sand hill? Let's go and look!", tag="bridge 5 standing guard", cam2=(1060, 520, 1700),
      fx=HAPPY("sandy") + [BOB(0.1, "milo"), ("nod", "w:tall,", "sandy"), ("hop", "w:look!", "milo")], words=[("w:tall,", "SO TALL!", .3, .2, .75, "sun")]),
    S("desertroad", WIDE, "Whoosh! Something just zoomed past, all the way down the long desert road!", tag="bridge 6 racing along the road", cam2=(820, 560, 1640),
      fx=HAPPY("sandy") + [BOB(0.1, "milo"), ("hop", "w:Whoosh!", "milo"), ("nod", "w:zoomed", "sandy")], words=[("w:Whoosh!", "WHOOSH!", .7, .22, .75, "sun")]),
    S("cactusspot", WIDE, "What a tall, tall cactus! And look, there is a little round hole in it. Who lives in there?", tag="bridge 7 the hole in the cactus", cam2=(980, 520, 1700), props=[prop("cg", art_za_ep61.saghole, 1400, GND, 1.0)],
      fx=HAPPY("sandy") + [BOB(0.1, "milo"), ("nod", "w:hole", "sandy"), ("hop", "w:Who", "milo")], words=[("w:hole", "A LITTLE HOLE!", .3, .2, .68, "sun")]),
    S("dusk", WIDE, "The sun is going down, and the sand is getting cool. Who comes out to hop when it is dark?", tag="bridge 8 hopping at night", cam2=(1100, 560, 1700),
      fx=HAPPY("sandy") + [BOB(0.1, "milo", 9, 12), ("nod", "w:cool.", "sandy"), ("hop", "w:hop", "milo")], words=[("w:hop", "HOP, HOP!", .3, .2, .75, "sun")]),
]
SHORTS = []
# the thumbnail: Sandy and Milo on the hot dunes, words that are not in the title
THUMBS = {
    "co_ep03": {"place": "hotdunes", "cam": (960, 600, 1500),
                "actors": [("calf", 700, 960, .7, False, ""), ("milo", 1200, 965, .6, False, "")],
                "words": [("CAMEL FUN!", 1470, 190, 140, "sun", -4)]},
}
