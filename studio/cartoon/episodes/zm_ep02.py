"""zm_ep02 - Sing With Milo (the 2D song series): "How Do You Say Hello? Animal Hello Song! Sing With Milo".
Built Dec 23 2026 by the daily song task (docs/SONG_RUN.md). The song is SUNG by the song engine on the PC (songs/zm_ep02.song.json); song_timing.py
measures its words and beats (Jan 1 2027: take a, seed 2101, 33 of 33 lines heard; one repeated 8.3 s phrase cut from the ending). Shape: Milo's spoken hook question, the main intro, the song (a question chorus, a new place for every friend, a
call-and-response bridge), the like-and-subscribe goodbye, the main intro. No Short is cut from a song (CLAUDE.md).

FACTS, read at the source on Dec 23 2026, about 3:45 AM ET, by the session's page reader (quotes are what it returned):
 [SDZ-E] San Diego Zoo, Elephant (animals.sandiegozoo.org/animals/elephant): "A trunk may be held out to an approaching elephant as a greeting."
 [SMI]   Smithsonian Magazine, How do elephants say hello?: they greet "by flapping their ears, making rumbling noises, waggling their tails and
         reaching out their trunks."
 [NGK]   National Geographic Kids, Spider monkey: "Spider monkeys hug each other and wrap their tails around each other."
 [HZ]    Hamilton Zoo, Spider monkey: "Different troops of these monkeys hug each other when they meet"
 [SDZ-C] San Diego Zoo, Camel: "A friendly way one camel may greet another is by blowing in its face."
 [PBI]   Polar Bears International, Behavior: "Nose-to-nose greetings: How a bear asks another bear for something, such as food."
 [FYM]   Frontiers for Young Minds 2022 (10.3389/frym.2022.703514): "The lambs chose the sound of their mothers much more often than the sounds of
         the unfamiliar ewes."
 [WLO]   Wildlife Online, European hedgehog senses: hedgehogs "have a keen sense of smell and sniff the air constantly"
 NOT sung: that hedgehogs greet by sniffing (no source says it: Hazel only sniffs the air); why the monkeys hug (to calm quarrels); what the bear asks for.
 The copy-me moves (wave, flap your ears, hug yourself, blow, touch nose and toes) are on the spot and safe.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"]
import art_za_ep12                # kit.PT["turtle"]
import art_za_ep16                # kit.PT["lamb"], sheep_mama, the meadow
import art_za_ep17                # kit.PT["hedgehog"]
import art_za_ep07                # kit.PT["camel"]
import art_zm_ep02 as AM
import kit
from kit import Kit, prop, S
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

FRIENDS = ["mango", "tumble", "poppy", "clover", "sandy", "tula", "hazel"]
ALL = FRIENDS + ["milo"]


def group(y=935, milo=(1640, 440, .6)):
    """Everybody in a row (the main intro's order), Hazel in front, Milo flying at the right."""
    return [("mango", "monkey", 188, y, .5), ("tumble", "tumble", 420, y, .5), ("poppy", "bear", 812, y - 5, .42), ("clover", "lamb", 1140, y, .42, True),
            ("sandy", "calf", 1385, y, .45), ("tula", "turtle", 1738, y + 8, .42, True), ("hazel", "hedgehog", 985, y + 42, .4),
            ("milo", "milo", milo[0], milo[1], milo[2], False, True)]


STAGES = {
    "zoo": group(), "meadow": group(), "zoo_eve": group(),
    "savanna": [("tumble", "tumble", 560, 935, .62), ("mama", "elephant", 1420, 935, .74, True)],
    "jungle": [("mango", "monkey", 865, 935, .95), ("mate", "monkey", 1115, 935, .95)],
    "dunes": [("sandy", "calf", 560, 935, .6), ("mum", "camel", 1480, 935, .82, True)],
    "arctic": [("poppy", "bear", 664, 935, .8), ("bo", "bear", 1266, 935, .8, True)],
    "farm": [("clover", "lamb", 560, 940, .62), ("ewe", "sheep_mama", 1420, 940, .84, True)],
    "nightforest": [("hazel", "hedgehog", 860, 940, .85), ("milo", "milo", 1480, 560, .5, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920); GW = (960, 690, 1840); GL = (500, 750, 1180); GR = (1380, 765, 1080); MC = (1640, 330, 760)      # feet at 78% of the height: above the caption
TP = art2.RIGS["tumble"]["trunk"]; EAR = art2.RIGS["tumble"]["ear"]; MTP = art2.RIGS["elephant"]["trunk"]; MEAR = art2.RIGS["elephant"]["ear"]

# ---- dance moves, all silent and on the song's beat
DANCE = lambda *who, amp=26, at="b:0": [("bounce", at, w, amp + 4 * (k % 2)) for k, w in enumerate(who) if w != "milo"]
SWAY = lambda *who, deg=4, at="b:0": [("sway", at, w, deg) for w in who]
JUMP = lambda who, at, amp=90, n=1: ("to", at, "#{p}" + who, {"y": f"-={amp}", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, f"{who} jumps")
TRUNK = lambda at, deg, who="tumble", d=.4: ("trunk", at, who, deg, d)
EARS = lambda at, who="tumble", n=5, d=.15: ("to", at, "#{p}%s-ear" % who, {"scaleX": .62, "svgOrigin": EAR if who == "tumble" else MEAR, "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} flaps an ear")
# Mango waves with the arm on the open side, a little longer: the other one hides behind his head and Tumble (stills, Jan 1 2027)
WO = {"svgOrigin": "-58 -206", "scaleY": 1.35}
WAVE = lambda at, n=5, who="mango": ("fromto", at, "#{p}%s-al" % who, {"rotation": 78, **WO}, {"rotation": 112, **WO, "duration": .26, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} waves")
HAND = lambda at, deg, who="mango": ("to", at, "#{p}%s-al" % who, {"rotation": deg, **WO, "duration": .3, "ease": "back.out(1.6)"}, f"{who}'s hand")
GLIDE = lambda at, who, dx, d, dy=0: ("to", at, "#{p}%s_w" % who, {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "power2.inOut"}, f"{who} moves")
PUFF = lambda x, y, s=1.0, n="puff": prop(n, AM.puff, x, y, s, True)
BLOW = lambda at, dx=160, d=.7, n="puff": [("show", at, n, None, False), ("to", at, "#{p}%s_w" % n, {"x": f"+={dx}", "duration": d, "ease": "power2.out"}, "a soft puff of breath")]
HOOK = "How do you say hello? Let's sing it, and see how my zoo friends do it!"
LW = dict(who="milo", also=ALL)


def G(place, cam, line, who="milo", also=(), words=(), fx=(), **kw):
    """One sung line."""
    return S(place, cam, song=line, who=who, also=also, words=words, fx=list(fx), **kw)


def chorus(place, last, w4, tag):
    """The chorus on a place: everybody in a row, the right friends, the left friends waving high and low, Milo."""
    return [
        G(place, GW, "How do you say hello? How do you say hello?", **LW, tag=tag + " 1", cam2=kit.W(GW, 1.04),
          words=[("w:hello?:1", "HELLO?", .3, .15, 1.2, "sun"), ("w:hello?:2", "HELLO?", .62, .15, 1.2, "sun")], fx=DANCE(*FRIENDS) + [WAVE("b:0", n=13)]),
        G(place, GR, "All my friends at the zoo, come and say hello!", **LW, tag=tag + " 2", hide=["mango", "tumble", "poppy", "hazel", "milo"],
          words=[("w:hello!", "HELLO!", .34, .2, 1.1, "sun")], fx=DANCE("clover", "sandy", "tula", amp=30) + [JUMP("clover", "w:hello!", 60, 1)]),
        G(place, GL, "Wave your hand, high and low,", **LW, tag=tag + " 3", hide=["tumble", "clover", "hazel", "sandy", "tula", "milo"],
          move={"mango": (400, 935, .86), "poppy": (840, 935, .52)},
          words=[("w:high", "HIGH!", .66, .17, 1.2, "sun"), ("w:low,", "LOW!", .15, .5, .85, "note")],
          fx=DANCE("poppy", amp=26) + [WAVE("b:0", n=3), HAND("w:high", 114), JUMP("poppy", "w:high", 60, 1), HAND("w:low,", 30)]),
        G(place, MC, last, who="milo", tag=tag + " 4", hide=FRIENDS, words=[w4]),
    ]


EP = {"id": "zm_ep02", "kind": "song", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.86, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .86}},
      "song": {"audio": "songs/zm_ep02.mp3", "timing": "songs/zm_ep02_timing.json"},
      "title": "How Do You Say Hello? Animal Hello Song! Sing With Milo", "thumb_text": "BOOP!",
      "series": "Sing With Milo",
      "description": ("How do you say hello? Sing along with Milo the bluebird and his zoo friends and copy them! Tumble the baby elephant holds out his "
                      "trunk and flaps his ears, Mango the spider monkey gives a great big hug, Sandy the camel blows a soft puff, Poppy the polar bear "
                      "cub goes nose to nose, Clover the lamb knows her mama's baa, and Hazel the hedgehog sniffs the air as friends go by. A sing-along "
                      "hello song for ages 2-6: wave high and low, flap your ears, hug yourself and touch your nose!\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. Every "
                      "fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\n"
                      "San Diego Zoo Wildlife Alliance (elephant; camel); Smithsonian Magazine (how elephants say hello); National Geographic Kids and "
                      "Hamilton Zoo (spider monkey); Polar Bears International (polar bear behavior); Frontiers for Young Minds (lambs and their mothers' "
                      "bleats); Wildlife Online (hedgehog senses)."),
      "tags": ["hello song for kids", "animal song for kids", "kids songs", "good morning song", "sing along", "how animals say hello", "greeting song",
               "preschool songs", "toddler songs", "Sing With Milo", "Milo the bluebird", "The Animated Zoo"]}

SONG_SHOTS = [
    *chorus("zoo", "How do you say hello? Come on, let's go!", ("w:let's", "LET'S GO!", .5, .76, 1.0, "pill"), "chorus 1"),
    # ---------------- verse 1: Tumble and Mama on the savanna, Mango and a friend in the jungle
    G("savanna", (980, 640, 1760), "Tumble holds his trunk out so,", tag="Tumble holds out his trunk", who="tumble", cam2=(980, 650, 1660),
      words=[("w:Tumble", "TUMBLE!", .36, .19, 1.1, "sun")], fx=[*DANCE("tumble", amp=14), TRUNK("w:trunk", -48), TRUNK("w:out", -44, "mama")]),
    G("savanna", C("savanna", "tumble", "head", 1150, 0, 60), "Flaps his ears to say hello!", tag="Tumble flaps his ears", who="tumble", hide=["mama"],
      words=[("w:hello!", "HELLO!", .77, .2, 1.0, "sun")], fx=[EARS("w:Flaps", n=9), TRUNK("w:hello!", -60)]),
    G("jungle", (990, 700, 1500), "Mango gives a great big hug,", tag="Mango hugs", who="mango",
      words=[("w:Mango", "MANGO!", .22, .2, 1.1, "sun")], fx=[*SWAY("mango", "mate", deg=3), ("arm", "w:great", "mango", "r", -48), ("arm", "w:great", "mate", "l", 48), ("arm", "w:big", "mango", "l", -62), ("arm", "w:big", "mate", "r", 62)]),
    G("jungle", (990, 725, 1160), "Warm and cozy, nice and snug!", tag="the hug", who="mango",
      words=[("w:snug!", "HUG!", .15, .3, .9, "pill")], fx=[("arm", 0, "mango", "r", -48), ("arm", 0, "mate", "l", 48), ("arm", 0, "mango", "l", -62), ("arm", 0, "mate", "r", 62), *SWAY("mango", "mate", deg=3)]),
    # ---------------- pre-chorus
    G("zoo", MC, "Who is here? Who is here?", who="milo", tag="who is here 1", hide=FRIENDS, words=[("w:Who:1", "WHO IS HERE?", .5, .76, 1.0, "pill")]),
    G("zoo", GW, "Wave to me, who is here?", **LW, tag="wave to me", cam2=kit.W(GW, 1.04),
      words=[("w:Wave", "WAVE!", .44, .15, 1.3, "sun")], fx=DANCE(*FRIENDS, amp=30) + [WAVE("b:0", n=11), TRUNK("w:Wave", -70)]),
    *chorus("meadow", "How do you say hello? Come on, let's go!", ("w:let's", "LET'S GO!", .5, .76, 1.0, "pill"), "chorus 2"),
    # ---------------- verse 2: Sandy and her mum on the sand, Poppy and a friend in the snow
    G("dunes", (980, 600, 1840), "Sandy the camel, soft and slow,", tag="Sandy walks up", who="sandy", move={"sandy": (430, 935, .6)},
      words=[("w:Sandy", "SANDY!", .5, .14, 1.1, "sun")], fx=[("walk", "b:0", "sandy", 130, 3.0)]),
    G("dunes", (1010, 640, 1660), "Blows a puff to say hello!", tag="Sandy blows a puff", who="sandy", move={"mum": (1540, 935, .82)}, props=[PUFF(925, 545, .55)],
      words=[("w:puff", "PUFF!", .45, .17, 1.0, "note")], fx=[*BLOW("w:Blows", 110), ("nod", "w:hello!", "mum")]),
    G("arctic", (965, 660, 1760), "Poppy the polar bear, white as snow,", tag="Poppy meets a friend", who="poppy", move={"poppy": (534, 935, .8), "bo": (1396, 935, .8)},
      words=[("w:Poppy", "POPPY!", .3, .16, 1.1, "sun")], fx=[("walk", "b:0", "poppy", 130, 3.0), ("walk", "b:0", "bo", -130, 3.0)]),
    G("arctic", (965, 720, 1180), "Nose to nose is her hello!", tag="nose to nose", who="poppy",
      words=[("w:Nose", "NOSE TO NOSE!", .5, .14, .9, "sun")], fx=[*SWAY("poppy", "bo", deg=1.5)]),
    # ---------------- bridge: do it with us
    G("savanna", C("savanna", "tumble", "head", 1250, 0, 70), "Flap your ears! (Flap, flap, flap!)", tag="flap your ears", who="tumble", hide=["mama"],
      words=[("w:(Flap,", "FLAP!", .14, .2, .9, "sun"), ("w:flap,", "FLAP!", .85, .2, .9, "sun"), ("w:flap!)", "FLAP!", .85, .42, .9, "sun")],
      fx=[EARS("w:(Flap,", n=1), EARS("w:flap,", n=1), EARS("w:flap!)", n=1), *DANCE("tumble", amp=14)]),
    G("jungle", (850, 700, 1150), "Hug yourself! (Hug, hug, hug!)", tag="hug yourself", who="mango", hide=["mate"],
      words=[("w:(Hug,", "HUG!", .17, .32, 1.1, "sun"), ("w:hug,", "HUG!", .84, .22, 1.1, "sun"), ("w:hug!)", "HUG!", .84, .46, 1.1, "sun")],
      fx=[("arm", "w:Hug:1", "mango", "l", -78), ("arm", "w:Hug:1", "mango", "r", 78), *SWAY("mango", deg=5)]),
    G("dunes", C("dunes", "sandy", "head", 1300, 160, 150), "Blow the air! (Puff, puff, puff!)", tag="blow the air", who="sandy", hide=["mum"],
      props=[PUFF(930, 520, .7, "p1"), PUFF(930, 520, .7, "p2"), PUFF(930, 520, .7, "p3")],
      words=[("w:(Puff,", "PUFF!", .16, .2, 1.0, "sun"), ("w:puff,", "PUFF!", .7, .16, 1.0, "sun"), ("w:puff!)", "PUFF!", .82, .72, 1.0, "sun")],
      fx=[*BLOW("w:(Puff,", 420, 1.6, "p1"), *BLOW("w:puff,", 300, 1.3, "p2"), *BLOW("w:puff!)", 170, 1.0, "p3")]),
    G("zoo", MC, "Touch your nose, then touch your toes!", who="milo", tag="nose and toes", hide=FRIENDS,
      words=[("w:nose,", "NOSE!", .2, .36, 1.3, "sun"), ("w:toes!", "TOES!", .8, .66, 1.3, "sun")], fx=[("hop", "w:nose,", "milo"), ("hop", "w:toes!", "milo")]),
    # ---------------- the dance break (7 s of music, nobody sings)
    G("meadow", GW, "~", tag="dance break 1", cam2=kit.W(GW, 1.04), words=[("b:0", "DANCE!", .44, .15, 1.3, "sun")],
      fx=DANCE(*FRIENDS, amp=36) + SWAY(*FRIENDS, deg=5) + [HAND("b:2", 108), TRUNK("b:4", -60)]),
    G("meadow", GR, "~", tag="dance break 2", cam2=kit.W(GR, 1.03), hide=["mango", "tumble", "poppy", "hazel", "milo"], words=[("b:0", "HOP, HOP!", .31, .17, .9, "sun")],
      fx=DANCE("clover", "sandy", "tula", amp=34) + [JUMP("clover", "b:2", 90, 1), JUMP("tula", "b:3", 60, 1), JUMP("sandy", "b:4", 70, 1)]),
    # ---------------- verse 3: Clover and her mama on the farm, Hazel in the night forest
    G("farm", (980, 660, 1760), "Clover hears her mama call,", tag="Clover hears mama", who="clover", props=[prop("calls", AM.calls, 1090, 560, 1.0, True)],
      words=[("w:mama", "BAA!", .52, .16, 1.3, "sun")], fx=[("show", "w:mama", "calls", None, False), ("face", "w:hears", "clover", "wow"), ("nod", "w:mama", "ewe"), *DANCE("clover", amp=14)]),
    G("farm", (980, 700, 1450), "Knows that baa the best of all!", tag="Clover knows that baa", who="clover", move={"clover": (560, 940, .62)},
      words=[("w:baa", "MY MAMA!", .28, .2, .9, "pill")], fx=[("walk", "b:0", "clover", 180, 2.4), ("face", 0, "clover", "happy"), ("nod", "w:best", "ewe")]),
    G("nightforest", C("nightforest", "hazel", "body", 1400, 100, -100), "Hazel the hedgehog, nose up high,", tag="Hazel's nose", who="hazel", hide=["milo"],
      words=[("w:Hazel", "HAZEL!", .3, .22, 1.2, "sun")], fx=[*DANCE("hazel", amp=14), ("to", "w:nose", "#{p}hazel", {"rotation": -9, "svgOrigin": "-100 0", "duration": .35, "ease": "back.out(1.6)"}, "her nose goes up")]),
    G("nightforest", C("nightforest", "hazel", "body", 1350, 160, -110), "Sniffs the air as friends go by!", tag="Hazel sniffs", who="hazel",
      words=[("w:Sniffs", "SNIFF, SNIFF!", .28, .25, .8, "note")], fx=[("fromto", "w:Sniffs", "#{p}hazel", {"rotation": -9, "svgOrigin": "-100 0"}, {"rotation": -4, "duration": .13, "yoyo": True, "repeat": 9}, "Hazel sniffs"),
                                                                          ("fly", "w:friends", "milo", 1180, 660, 1.6)]),
    # ---------------- pre-chorus 2: your turn
    G("zoo_eve", MC, "Who is here? Who is here?", who="milo", tag="who is here 2", hide=FRIENDS, words=[("w:Who:1", "WHO IS HERE?", .5, .76, 1.0, "pill")]),
    G("zoo_eve", (1640, 330, 640), "It is you! Yes, you are here!", who="milo", tag="it is you", cam2=(1640, 330, 620), hide=FRIENDS,
      words=[("w:you!", "YOU!", .8, .3, 1.5, "sun")], fx=[("hop", "w:you!", "milo")]),
    G("zoo_eve", GL, "~", tag="get ready", cam2=kit.W(GL, 1.05), hide=["clover", "hazel", "sandy", "tula", "milo"], words=[("b:0", "READY?", .42, .15, 1.1, "sun")],
      fx=DANCE("mango", "tumble", "poppy", amp=20) + [EARS("b:1", n=5), HAND("b:4", 112), TRUNK("b:5", -70)]),
    *chorus("zoo_eve", "How do you say hello? Come and sing with me!", ("w:Come", "SING WITH ME!", .5, .76, 1.0, "pill"), "chorus 3"),
    G("zoo_eve", GW, "Hello, hello, hello to you!", **LW, tag="hello to you", cam2=kit.W(GW, 1.05),
      words=[("w:Hello,", "HELLO!", .2, .17, .8, "sun"), ("w:hello,:2", "HELLO!", .43, .14, .8, "sun"), ("w:hello:3", "HELLO!", .66, .17, .8, "sun")],
      fx=[JUMP(w, "w:you!", 70, 2) for w in FRIENDS] + [WAVE("b:0", n=9)]),
    G("zoo_eve", GL, "~", tag="ending 1", cam2=kit.W(GL, 1.03), hide=["clover", "hazel", "sandy", "tula", "milo"], words=[("b:0", "HELLO!", .42, .15, 1.1, "sun")],
      fx=DANCE("tumble", "poppy", amp=32) + [WAVE("b:0", n=11), TRUNK("b:2", -70), EARS("b:4", n=5)]),
    G("zoo_eve", GR, "~", tag="ending 2", cam2=kit.W(GR, 1.03), hide=["mango", "tumble", "poppy", "hazel", "milo"], words=[("b:0", "HELLO!", .31, .15, 1.1, "sun")],
      fx=DANCE("clover", "sandy", "tula", amp=32) + [JUMP("clover", "b:2", 90, 1), JUMP("tula", "b:3", 60, 1), JUMP("sandy", "b:4", 70, 1)]),
    G("zoo_eve", GW, "~", tag="ending 3", cam2=kit.W(GW, 1.04), words=[("b:1", "HELLO TO YOU!", .44, .15, 1.0, "sun")],
      fx=[*[JUMP(w, "b:1", 80, 1) for w in FRIENDS], *SWAY(*FRIENDS, deg=4, at="b:3"), WAVE("b:3", n=7), TRUNK("b:3", -60)]),
]

SHOTS = [
    S("zoo", GW, HOOK, q=True, tag="hook", cam2=kit.W(GW, 1.03), words=[("w:hello?", "HELLO?", .44, .15, 1.3, "sun")],
      fx=[WAVE(0.05, n=17), ("hop", "w:sing", "milo"), TRUNK("w:friends", -60)]),
    *intro_shots(),
    *SONG_SHOTS,
    S("zoo_eve", C("zoo_eve", "milo", "body", 1080), SUBSCRIBE_LINE, tag="goodbye: like and subscribe", hide=FRIENDS, cam2=C("zoo_eve", "milo", "body", 890),
      fx=[("hop", "w:Thank", "milo"), ("hop", "w:like:2", "milo"), ("hop", "w:subscribe,", "milo"), ("hop", "w:See", "milo")], words=[("w:Thank", "THANK YOU!", .71, .25, .72, "sun"), ("w:like:2", "LIKE!", .25, .58, .9, "pill"), ("w:See", "SEE YOU!", .27, .34, .66, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # entering on a cut
]
SHORTS = []
THUMBS = {
    "zm_ep02": {"place": "arctic", "cam": (965, 660, 1180),
                "actors": [("bear", 664, 935, .8, False, ""), ("bear", 1266, 935, .8, True, "")],
                "props": [],
                "words": [("BOOP!", 960, 215, 290, "sun", -4)]},
}
