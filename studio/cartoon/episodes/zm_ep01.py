"""zm_ep01 - Sing With Milo (the 2D song series): "What Can You Do? Animal Friends Song! Sing With Milo".
The FIRST 2D sing-along (owner, Dec 11 2026 3:52 PM: "a new daily update series ... a sing daily video the same way we had the 3D but this is
2D produced and uploaded on the channel daily ... create the first one and show me a demo"). Dec 22 2026 11:46 AM: "create the new 2D carton
singing video for animated zoo and post it": posted from this day on (SONG_SERIES_APPROVED).

How it is made: the song is SUNG by the song engine on the PC (ACE-Step, the one that sang the 3D songs; lyrics and style in
songs/zm_ep01.song.json), not a speaking voice put on notes (that stays forbidden: owner, Nov 17). song_timing.py measures where every word
and beat is; every song shot here shows one sung line (`song=` is the line exactly as in the lyrics), the cut sits on the song's half beat,
the caption follows the sung words, the singers' mouths follow them, and everybody moves on the song's beat ("bounce", "sway", "flap").
Shape: the hook question spoken by Milo, the main intro, the song (a question chorus answered in every verse: each friend shows what it can
do, a new place for every friend), Milo's like-and-subscribe goodbye, the main intro. No Short is cut from a song (CLAUDE.md).

FACTS, read at the source on Dec 11 2026, about 7:50-7:55 PM ET by the session's clock (pages fetched by the session's page reader; its notes
say they are its stored copies of Dec 2 to Dec 11 2026; the quotes are what it returned):
 [SDZ-E] San Diego Zoo, Elephant (animals.sandiegozoo.org/animals/elephant): the reader's summary, not a quote: an elephant drinks by drawing
         water part of the way up its trunk, curling the trunk to its mouth and letting the water pour in.
 [NGK-S] National Geographic Kids, Spider monkey: the tail "can grasp and can be used like a fifth limb to grab trees"; the monkeys hang
         "upside down from their tails with their arms and legs dangling".
 [PBS-T] PBS Nature, Sea Turtle Fact Sheet: "Their limbs are flippers that are adapted for swimming".
 [NOAA]  NOAA, Sea turtles: sea turtles "have streamlined bodies with large flippers."
 [NGK-H] National Geographic Kids, Hedgehog: the reader's summary: a hedgehog curls into a tight ball and tucks in its head, tail and legs.
 [NGK-P] National Geographic Kids, Polar bear: "They are very strong swimmers, and their large front paws, which they use to paddle, are
         slightly webbed."
 [SDZ-C] San Diego Zoo, Camel: "large, broad feet"; the reader's summary: they spread out when the camel steps, which makes walking in sand easier.
 [SLU]   S. Augustsson, A survey of play behaviour in domestic lambs out on pasture (Swedish University of Agricultural Sciences, 2018), the
         abstract in a library record: ewe lambs performed more locomotor play, "particularly jumping and pivoting".
 Sung as facts: an elephant takes water up its trunk to drink [SDZ-E]; a spider monkey hangs by its tail [NGK-S]; a sea turtle swims with its
 flippers [PBS-T, NOAA]; a hedgehog curls up into a ball [NGK-H]; a polar bear swims and paddles with its paws [NGK-P]; a camel has big wide
 feet for walking on sand [SDZ-C]. Shown: a lamb jumps when it plays [SLU].
 NOT sung as facts: why a hedgehog curls up (no fear in a song for ages 2-6), how far or how long anybody swims, how much an elephant drinks.
 The copy-me moves (lift an arm like a trunk, flap your arms, curl up small, jump on the spot) are all on the spot and safe.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"]
import art_za_ep12                # kit.PT["turtle"]
import art_za_ep16                # kit.PT["lamb"]
import art_za_ep17                # kit.PT["hedgehog"]
import art_za_ep19 as A19         # hogball (Hazel curled up)
import art_zc_ep04                # kit.BOX["monkey_hang"]
import art_zc_ep27 as A27         # Poppy swimming (bear_swim), the Arctic sea, sea_glass
import kit
from kit import Kit, prop, S
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

SY = A27.SEA_Y
kit.PT["bear_swim"] = {"head": (240, -300), "eye": (246, -330), "body": (-10, -212), "top": (214, -440), "paw": (266, -60), "back": (-260, -150), "feet": (0, 0), "all": (40, -230)}
kit.BOX["bear_swim"] = (-350, 380, -450)
FRIENDS = ["mango", "tumble", "poppy", "clover", "sandy", "tula", "hazel"]
ALL = FRIENDS + ["milo"]


def group(y=935, milo=(1640, 440, .6)):
    """Everybody in a row (the main intro's order), Hazel in front, Milo flying above the middle."""
    return [("mango", "monkey", 175, y, .5), ("tumble", "tumble", 420, y, .5), ("poppy", "bear", 830, y - 5, .42), ("clover", "lamb", 1105, y, .42, True),
            ("sandy", "calf", 1345, y, .45), ("tula", "turtle", 1715, y + 8, .42, True), ("hazel", "hedgehog", 985, y + 42, .4),
            ("milo", "milo", milo[0], milo[1], milo[2], False, True)]


STAGES = {
    "zoo": group(), "savanna": group(), "zoo_eve": group(),
    "river": [("tumble", "tumble", 700, 935, .66), ("milo", "milo", 1420, 430, .6, False, True)],
    "canopy": [("mango", "monkey", 1100, 432, .62), ("milo", "milo", 600, 300, .56, False, True)],
    "ocean": [("tula", "turtle", 860, 700, .62)],
    "nightforest": [("hazel", "hedgehog", 860, 940, .8), ("milo", "milo", 1400, 600, .55, False, True)],
    "farm": [("clover", "lamb", 900, 940, .62), ("milo", "milo", 1330, 640, .52, False, True)],
    "arctic_sea": [("poppy", "bear_swim", 900, SY + 215, .9)],
    "dunes": [("sandy", "calf", 700, 935, .6), ("milo", "milo", 1420, 430, .58, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920); GW = (960, 690, 1840); GL = (500, 750, 1180); GR = (1380, 765, 1080); MC = (1640, 330, 760)      # feet at 78% of the height: above the caption
TP = "392 -430"                                        # the pivot of Tumble's trunk
GLASS = lambda: prop("gl", A27.sea_glass, 960, SY, 1.0)
BALL = lambda x, y, s=.8, hidden=True: prop("ball", A19.hogball, x, y, s, hidden)

# ---- dance moves, all silent and on the song's beat
DANCE = lambda *who, amp=26, at="b:0": [("bounce", at, w, amp + 4 * (k % 2)) for k, w in enumerate(who) if w != "milo"]
SWAY = lambda *who, deg=4, at="b:0": [("sway", at, w, deg) for w in who]
FLAPW = lambda at="b:0": []      # Milo flies in every shot here: his wings already beat (the "flap" move is for a Milo who stands)
JUMP = lambda who, at, amp=90, n=1: ("to", at, "#{p}" + who, {"y": f"-={amp}", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, f"{who} jumps")
TRUNK_UP = lambda at, deg=-78, d=.4: ("to", at, "#{p}tumble-trunk", {"rotation": deg, "svgOrigin": TP, "duration": d, "ease": "back.out(1.6)"}, "Tumble lifts his trunk")
TRUNK_DIP = lambda at, k=1.5, d=.5: ("to", at, "#{p}tumble-trunk", {"scaleY": k, "svgOrigin": TP, "duration": d, "ease": "power2.inOut"}, "Tumble's trunk reaches down")
TRUNK_SET = lambda deg=0, k=1: ("to", 0, "#{p}tumble-trunk", {"rotation": deg, "scaleY": k, "svgOrigin": TP, "duration": .01}, "")
FLIP = lambda at, n=7, d=.26, deg=26: ("to", at, "#{p}tula-ff", {"rotation": deg, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula flaps her flippers")
GLIDE = lambda at, who, dx, d: ("to", at, "#{p}%s_w" % who, {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} moves along")
PADDLE = lambda at, n=5, d=.26: ("fromto", at, "#{p}poppy-fl", {"rotation": -14, "svgOrigin": "140 -170"}, {"rotation": 56, "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Poppy paddles")
CURL = lambda at: [("to", at, "#{p}hazel_w", {"opacity": 0, "duration": .12}, "Hazel curls up"), ("show", at, "ball", None, False)]
HOOK = "What can you do? Sing with me, and see what my zoo friends can do!"
LW = dict(who="milo", also=ALL)


def G(place, cam, line, who="milo", also=(), words=(), fx=(), **kw):
    """One sung line."""
    return S(place, cam, song=line, who=who, also=also, words=words, fx=list(fx), **kw)


def chorus(place, last, w4, tag):
    """The chorus on a place: everybody in a row, a wide view, the left friends, the right friends counting, Milo."""
    return [
        G(place, GW, "What can you do? What can you do?", **LW, tag=tag + " 1", cam2=kit.W(GW, 1.04),
          words=[("b:0", "WHAT CAN YOU DO?", .44, .15, .95, "sun")], fx=DANCE(*FRIENDS) + FLAPW()),
        G(place, GL, "Every friend at the zoo, look what they can do!", **LW, tag=tag + " 2", hide=["clover", "hazel", "sandy", "tula", "milo"],
          fx=DANCE("mango", "tumble", "poppy", amp=30) + [("arm", "w:look", "mango", "r", -120), TRUNK_UP("w:look", -60)]),
        G(place, GR, last[0], **LW, tag=tag + " 3", hide=["mango", "tumble", "poppy", "milo"],
          words=[("w:one,", "1", .3, .12, 1.4, "sun"), ("w:two,", "2", .5, .12, 1.4, "sun"), ("w:three,", "3", .7, .12, 1.4, "sun")],
          fx=DANCE("clover", "sandy", "tula", "hazel", amp=30)),
        G(place, MC, last[1], who="milo", tag=tag + " 4", hide=FRIENDS, words=[("w:Come", w4, .5, .76, 1.0, "pill")], fx=FLAPW()),
    ]


EP = {"id": "zm_ep01", "kind": "song", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.86, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .86}},
      "song": {"audio": "songs/zm_ep01.mp3", "timing": "songs/zm_ep01_timing.json"},
      "title": "What Can You Do? Animal Friends Song! Sing With Milo", "thumb_text": "YOUR TURN!",
      "series": "Sing With Milo",
      "description": ("What can you do? Sing along with Milo the bluebird and his zoo friends and copy what each one can do! Tumble the baby elephant "
                      "takes water up his trunk for a drink, Mango the spider monkey hangs by her tail, Tula the sea turtle swims with her flippers, "
                      "Hazel the hedgehog curls up into a ball, Poppy the polar bear cub paddles with her paws, Sandy the camel walks on the sand on "
                      "her big wide feet, and Clover the lamb jumps. A sing-along action song for ages 2-6: lift your trunk, flap your flippers, curl "
                      "up small and jump up tall!\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. Every "
                      "fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\n"
                      "San Diego Zoo Wildlife Alliance (elephant; camel); National Geographic Kids (spider monkey; hedgehog; polar bear); PBS Nature "
                      "(sea turtle fact sheet); NOAA (sea turtles); Swedish University of Agricultural Sciences (play behaviour in lambs)."),
      "tags": ["animal song for kids", "kids songs", "action song for kids", "sing along", "what can you do song", "zoo animals song", "elephant song",
               "preschool songs", "toddler songs", "Sing With Milo", "Milo the bluebird", "The Animated Zoo"]}

SONG_SHOTS = [
    # ---------------- chorus 1: the zoo
    *chorus("zoo", ("Watch them go, one, two, three,", "What can you do? Come and show me!"), "SHOW ME!", "chorus 1"),
    # ---------------- verse 1: Tumble at the river, Mango in the treetop
    G("river", C("river", "tumble", "all", 1500, 120, -40), "Tumble's trunk goes in the pool,", tag="Tumble dips his trunk", who="tumble",
      words=[("w:trunk", "TUMBLE!", .3, .2, 1.2, "sun")], move={"milo": (1420, 560, .6)}, fx=[TRUNK_DIP("w:goes"), *DANCE("tumble", amp=16), *FLAPW()]),      # Milo lower here: his tuft left the picture (first render, Dec 22)
    G("river", C("river", "tumble", "head", 1050, 90, 40), "Water up, a drink so cool!", tag="Tumble drinks", who="tumble", hide=["milo"],
      words=[("w:drink", "GLUG, GLUG!", .77, .26, .65, "note")], fx=[TRUNK_SET(0, 1.5), ("to", "w:up,", "#{p}tumble-trunk", {"scaleY": 1, "rotation": 58, "svgOrigin": TP, "duration": .5, "ease": "power2.inOut"}, "the trunk curls to his mouth"),
                                                                    ("nod", "w:drink", "tumble")]),
    G("canopy", (1020, 400, 1400), "Mango swings up in the tree,", tag="Mango in the treetop", who="mango",
      words=[("w:swings", "MANGO!", .82, .13, 1.0, "sun")], fx=[*SWAY("mango", deg=6), ("arm", "w:swings", "mango", "l", -130), ("arm", "w:tree,", "mango", "r", -130), *FLAPW()]),
    G("canopy", (900, 600, 1150), "Hangs by her tail, look at me!", tag="Mango hangs by her tail", who="mango",
      actors=[("mango", "monkey_hang", 1100, 440, .62), ("milo", "milo", 520, 590, .45, False, True)],      # Milo whole inside this lower view and clear of the watermark (at 330 the top edge cut him; at 480 his crest touched the mark)
      words=[("w:tail,", "BY HER TAIL!", .3, .66, .8, "pill")], fx=[("fromto", "b:0", "#{p}mango-swing", {"rotation": -13, "svgOrigin": "0 0"}, {"rotation": 13, "duration": 60 / 116, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "Mango swings by her tail")]),
    # ---------------- pre-chorus
    G("zoo", MC, "Who is next? Who is next?", who="milo", tag="who is next 1", hide=FRIENDS, words=[("w:Who:1", "WHO IS NEXT?", .5, .76, 1.0, "pill")], fx=FLAPW()),
    G("zoo", GW, "Clap your hands, who is next?", **LW, tag="clap your hands", cam2=kit.W(GW, 1.04),
      words=[("w:Clap", "CLAP!", .3, .17, 1.3, "sun"), ("w:hands,", "CLAP!", .6, .17, 1.3, "sun")], fx=DANCE(*FRIENDS, amp=30) + FLAPW()),
    # ---------------- chorus 2: the savanna
    *chorus("savanna", ("Watch them go, one, two, three,", "What can you do? Come and show me!"), "SHOW ME!", "chorus 2"),
    # ---------------- verse 2: Tula in the sea, Hazel in the night forest
    G("ocean", C("ocean", "tula", "all", 1500), "Tula the turtle in the sea,", tag="Tula swims", who="tula",
      words=[("w:turtle", "TULA!", .28, .22, 1.2, "sun")], fx=[FLIP("b:0", 9), GLIDE("b:0", "tula", 140, 4)]),
    G("ocean", C("ocean", "tula", "all", 1100, 60), "Swims with her flippers, one, two, three!", tag="Tula's flippers", who="tula",
      words=[("w:one,", "1", .25, .22, 1.5, "sun"), ("w:two,", "2", .5, .2, 1.5, "sun"), ("w:three!", "3", .75, .22, 1.5, "sun")],
      fx=[FLIP("b:0", 3, .3), FLIP("w:one,", 1, .16, 34), FLIP("w:two,", 1, .16, 34), FLIP("w:three!", 1, .16, 34)]),
    G("nightforest", C("nightforest", "hazel", "body", 1400, 120, -100), "Hazel the hedgehog, oh so small,", tag="Hazel", who="hazel",
      words=[("w:hedgehog,", "HAZEL!", .3, .25, 1.2, "sun")], fx=[*DANCE("hazel", amp=18), *FLAPW()]),
    G("nightforest", C("nightforest", "hazel", "body", 1000, 40, -60), "Curls right up into a ball!", tag="Hazel curls up", who="hazel", props=[BALL(860, 945)], hide=["milo"],
      words=[("w:ball!", "A BALL!", .7, .24, 1.2, "pill")], fx=[*CURL("w:Curls"), ("to", "w:ball!", "#{p}ball_w", {"rotation": 360, "transformOrigin": "50% 50%", "duration": .7, "ease": "power1.inOut"}, "the ball rolls round")]),
    # ---------------- bridge: do it with us
    G("river", C("river", "tumble", "head", 1250, 60, -120), "Lift your trunk! (Up, up, up!)", tag="lift your trunk",
      words=[("w:(Up,", "UP!", .16, .2, 1.3, "sun"), ("w:up,", "UP!", .36, .15, 1.3, "sun"), ("w:up!)", "UP!", .56, .2, 1.3, "sun")],
      fx=[TRUNK_UP("w:Lift"), ("to", "w:(Up,", "#{p}tumble-trunk", {"rotation": -96, "svgOrigin": TP, "duration": .16, "yoyo": True, "repeat": 5}, "the trunk pumps up"), *FLAPW()]),
    G("ocean", C("ocean", "tula", "all", 1250, 40), "Flap your flippers! (Flap, flap, flap!)", tag="flap your flippers", who="tula",
      words=[("w:(Flap,", "FLAP!", .22, .2, 1.3, "sun"), ("w:flap,", "FLAP!", .5, .16, 1.3, "sun"), ("w:flap!)", "FLAP!", .76, .2, 1.3, "sun")],
      fx=[FLIP("b:0", 3, .3), FLIP("w:(Flap,", 1, .15, 36), FLIP("w:flap,", 1, .15, 36), FLIP("w:flap!)", 1, .15, 36)]),
    G("nightforest", C("nightforest", "hazel", "body", 1100, 60, -80), "Curl up small! (Small, small, small!)", tag="curl up small", who="hazel", props=[BALL(860, 945)], hide=["milo"],
      words=[("w:(Small,", "SMALL!", .7, .22, 1.2, "sun")], fx=[*CURL("w:Curl"), ("to", "w:(Small,", "#{p}ball_w", {"scale": .82, "transformOrigin": "50% 100%", "duration": .2, "yoyo": True, "repeat": 5}, "the ball gets small")]),
    G("farm", C("farm", "clover", "all", 1400, 0, -120), "Now jump like Clover, jump up tall!", tag="jump like Clover", who="clover", hide=["milo"],
      words=[("w:jump:1", "JUMP!", .25, .2, 1.3, "sun"), ("w:jump:2", "JUMP!", .75, .2, 1.3, "sun")],
      fx=[JUMP("clover", "w:jump:1", 110, 2), JUMP("clover", "w:jump:2", 130, 2)]),
    # ---------------- verse 3: Poppy in the Arctic sea, Sandy on the sand
    G("arctic_sea", (960, 620, 1700), "Poppy the polar bear loves to swim,", tag="Poppy swims", who="poppy", props=[GLASS()],
      words=[("w:polar", "POPPY!", .25, .2, 1.2, "sun")], fx=[PADDLE("b:0", 9), GLIDE("b:0", "poppy", 120, 4)]),
    G("arctic_sea", C("arctic_sea", "poppy", "paw", 1150, 0, -100), "Paddles her paws and jumps right in!", tag="Poppy paddles", who="poppy", props=[GLASS()],
      words=[("w:Paddles", "PADDLE!", .79, .2, 1.0, "note")], fx=[PADDLE("b:0", 11, .22), JUMP("poppy", "w:jumps", 60)]),
    G("dunes", C("dunes", "sandy", "all", 1600, 160, -60), "Sandy the camel walks on sand,", tag="Sandy walks", who="sandy",
      words=[("w:camel", "SANDY!", .3, .2, 1.2, "sun")], fx=[("walk", "b:0", "sandy", 260, 3.6), *FLAPW()]),
    G("dunes", (1040, 690, 1250), "Her big wide feet are oh so grand!", tag="Sandy's wide feet", who="sandy", move={"sandy": (900, 935, .6)}, hide=["milo"],
      words=[("w:wide", "BIG WIDE FEET!", .3, .2, .72, "pill")], fx=[("walk", "b:0", "sandy", 120, 3.6)]),
    # ---------------- pre-chorus 2: your turn
    G("zoo_eve", MC, "Who is next? Who is next?", who="milo", tag="who is next 2", hide=FRIENDS, words=[("w:Who:1", "WHO IS NEXT?", .5, .76, 1.0, "pill")], fx=FLAPW()),
    G("zoo_eve", (1640, 330, 640), "It is you! Yes, you are next!", who="milo", tag="it is you", cam2=(1640, 330, 620), hide=FRIENDS,
      words=[("w:you!", "YOU!", .8, .3, 1.5, "sun")], fx=[("hop", "w:you!", "milo"), *FLAPW()]),
    # ---------------- the dance break (8.5 s of music, nobody sings)
    G("zoo_eve", GW, "~", tag="dance break 1", cam2=kit.W(GW, 1.04), words=[("b:0", "DANCE!", .44, .15, 1.3, "sun")],
      fx=DANCE(*FRIENDS, amp=36) + SWAY(*FRIENDS, deg=5) + [("arm", "b:2", "mango", "r", -120), TRUNK_UP("b:4", -60)]),
    G("zoo_eve", GR, "~", tag="dance break 2", cam2=kit.W(GR, 1.03), hide=["mango", "tumble", "poppy", "milo"], words=[("b:0", "DANCE WITH US!", .31, .17, .72, "sun")],
      fx=DANCE("clover", "sandy", "tula", "hazel", amp=34) + [JUMP("clover", "b:4", 90, 1), JUMP("tula", "b:5", 60, 1), JUMP("sandy", "b:6", 70, 1)]),
    # ---------------- the last chorus: the zoo in the evening
    *chorus("zoo_eve", ("You can do it, one, two, three,", "What can you do? Come and sing with me!"), "SING WITH ME!", "chorus 3"),
    G("zoo_eve", GW, "What can you do? Hooray for you!", **LW, tag="hooray", cam2=kit.W(GW, 1.05),
      words=[("w:Hooray", "HOORAY!", .44, .15, 1.3, "sun")], fx=[JUMP(w, "w:Hooray", 70, 2) for w in FRIENDS] + FLAPW()),
    G("zoo_eve", GL, "~", tag="the last hits", cam2=kit.W(GL, 1.03), hide=["clover", "hazel", "sandy", "tula", "milo"], words=[("b:0", "YOU DID IT!", .5, .14, 1.0, "sun")],
      fx=[JUMP("mango", "b:7", 70), JUMP("tumble", "b:8", 60), JUMP("poppy", "b:9", 60), *[JUMP(w, "b:10", 90) for w in ("mango", "tumble", "poppy")],
          ("arm", "b:1", "mango", "r", -120), TRUNK_UP("b:2", -70)]),      # one friend jumps on each of the four last hits
]

SHOTS = [
    S("zoo", GW, HOOK, q=True, tag="hook", cam2=kit.W(GW, 1.03), words=[("w:What", "WHAT CAN YOU DO?", .44, .15, .95, "sun")],
      fx=[("hop", "w:Sing", "milo"), ("arm", "w:friends", "mango", "r", -120), TRUNK_UP("w:friends", -60)]),
    *intro_shots(),
    *SONG_SHOTS,
    S("zoo_eve", C("zoo_eve", "milo", "body", 1080), SUBSCRIBE_LINE, tag="goodbye: like and subscribe", hide=FRIENDS, cam2=C("zoo_eve", "milo", "body", 890),
      fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo"), ("hop", "w:See", "milo")], words=[("w:Thank", "THANK YOU!", .71, .25, .72, "sun"), ("w:See", "SEE YOU!", .27, .34, .66, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # entering on a cut: the iris opened on Milo's face (second render, Dec 22)
]
SHORTS = []
THUMBS = {
    "zm_ep01": {"place": "canopy", "cam": (1000, 600, 1100),
                "actors": [("monkey_hang", 1210, 440, .7, False, "")],
                "props": [],
                "words": [("YOUR", 640, 560, 190, "sun", -4), ("TURN!", 660, 760, 190, "", -4)]},
}
