"""co_ep02: the opening and the seven bridges of the SECOND 2D compilation of The Animated Zoo (90-day plan, step 3d of the daily run; format approved by
Noelson Dec 21 2026): eight snow adventures that are already public, one theme. This file renders only the new pieces (one shot each);
`studio/compile2d.py co_ep02` cuts them apart and lays the episodes between them. Milo and his friends stand in the place of the story that comes next.
No facts are stated here: a bridge only points at what the next story shows, without naming its animal.
Order (studio/compilations/co_ep02.json): za_ep25 the snowflake, za_ep39 hiding in the white snow, zc_ep15 is a polar bear white, za_ep51 digging in the snow,
zc_ep18 who lives on the ice, za_ep34 the icy sea, zc_ep31 where cubs sleep, za_ep59 branches on its head (the episodes of Nov 21-28 are not on main)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_za_ep09, art_za_ep10 as A10, art_za_ep13, art_za_ep14, art_za_ep25, art_za_ep42, art_zc_ep13, art_zc_ep18, art_zc_ep27, art_za_ep34
from kit import Kit, S, prop

EP = {"id": "co_ep02", "kind": "bridges", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 0.4, "intro": False,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}},
      "title": "Who Plays in the Cold, White Snow? 8 Snow Stories with Milo", "thumb_text": "", "series": "", "description": "", "tags": []}
GA, IW, TY, GND = 930, 858, A10.TOP_Y, 858        # snow line of "arctic", ice floor of "icewall", flat top of "snowhill", ice shelf of "iceedge"
PB = lambda x, y=GA, s=.6, f=False: ("poppy", "bear", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
TU = lambda x, y, s=.55, f=False: ("tumble", "tumble", x, y, s, f)
STAGES = {
    "arctic": [TU(330, 900), PB(1120, 900, .6, True), MI(740, 540)],
    "snowhill": [PB(440, TY, .5), TU(1520, 935, .5, True), MI(1060, 540, .6)],
    "arctic_snow": [PB(1120, 900, .6, True), MI(700, 540, .6)],
    "snowbottom": [PB(1180, 935, .6, True), TU(1780, 935, .55, True), MI(960, 600)],
    "icewall": [PB(840, IW), MI(1240, 560, .66)],
    "iceedge": [PB(760, GND), MI(420, 520)],
    "hilltop": [TU(280, 880), PB(800, 880, .62), MI(1180, 620, .6)],
    "hilltop_night": [TU(280, 880), PB(800, 880, .62), MI(1180, 620, .6)],
}
K = Kit(STAGES)
WIDE = (960, 540, 1920)
BOB = lambda at, who, n=7, dy=14: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
HAPPY = lambda *w: [("face", 0.02, x, "happy") for x in w]
SHOTS = [
    S("arctic", WIDE, "Who plays in the cold, white snow? Eight snowy stories, with Poppy and all our friends! Come and see!", tag="opening", cam2=(960, 505, 1780),
      fx=HAPPY("poppy") + [BOB(0.1, "milo", 9, 16), ("hop", "w:stories,", "milo"), ("nod", "w:Poppy", "poppy"), ("hop", "w:Come", "milo")],
      words=[("w:Eight", "8 SNOW STORIES!", .5, .2, .75, "sun")]),
    S("snowbottom", WIDE, "Little footprints, all over the snow! But who made them?", tag="bridge 2 hiding in the snow", cam2=(1180, 560, 1600),
      fx=[BOB(0.1, "milo"), ("nod", "w:footprints,", "poppy"), ("hop", "w:who", "milo")], words=[("w:who", "WHO?", .3, .26, .8, "sun")]),
    S("arctic_snow", WIDE, "Poppy, is your fur really, really white? Let's take a very close look!", tag="bridge 3 white fur", cam2=(900, 520, 1700),
      fx=HAPPY("poppy") + [BOB(0.1, "milo"), ("nod", "w:white?", "poppy")], words=[("w:white?", "WHITE?", .3, .22, .75, "sun")]),
    S("icewall", WIDE, "Shh! The snow is popping up, here and there. Somebody is busy down there!", tag="bridge 4 digging", cam2=(1000, 520, 1700),
      fx=HAPPY("poppy") + [BOB(0.1, "milo"), ("nod", "w:popping", "poppy")], words=[("w:popping", "POP, POP!", .3, .24, .7, "sun")]),
    S("hilltop", WIDE, "Who else lives out here, on the ice and snow? Let's go and meet them!", tag="bridge 5 who lives on the ice", cam2=(760, 520, 1700),
      fx=HAPPY("poppy") + [BOB(0.1, "milo"), ("nod", "w:ice", "poppy"), ("hop", "w:meet", "milo")], words=[("w:else", "WHO LIVES HERE?", .6, .2, .62, "sun")]),
    S("iceedge", WIDE, "Now, off to the icy sea! Is it too chilly for a swim?", tag="bridge 6 icy sea", cam2=(700, 540, 1600),
      fx=HAPPY("poppy") + [BOB(0.1, "milo"), ("hop", "w:swim?", "milo")], words=[("w:chilly", "BRRR!", .58, .22, .75, "sun")]),
    S("hilltop_night", WIDE, "It's getting late, and the stars are out. Where does a little bear cub sleep?", tag="bridge 7 cubs sleep", cam2=(800, 520, 1700),
      fx=HAPPY("poppy") + [BOB(0.1, "milo", 9, 12), ("nod", "w:sleep?", "poppy")], words=[("w:late,", "YAWN!", .5, .2, .75, "sun")]),
    S("snowhill", WIDE, "Good morning! Wait, two big branches are walking across the snow! How can that be?", tag="bridge 8 branches", cam2=(960, 520, 1780),
      fx=[BOB(0.1, "milo"), ("nod", "w:branches", "poppy"), ("hop", "w:walking", "milo")], words=[("w:branches", "BRANCHES?", .72, .15, .7, "sun")]),
]
SHORTS = []
# the thumbnail: Poppy and Milo on the snowy hill, one word that is not in the title
THUMBS = {
    "co_ep02": {"place": "arctic", "cam": (900, 600, 1560),
                "actors": [("bear", 640, 930, 1.05, False, ""), ("milo", 1320, 935, 1.0, False, "")],
                "words": [("WINTER FUN!", 900, 170, 160, "sun", -4)]},
}
