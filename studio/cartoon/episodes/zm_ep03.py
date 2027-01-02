"""zm_ep03 - Sing With Milo (the 2D song series): "How Do You Get Clean? Animal Bath Song! Sing With Milo".
Built Jan 2 2027 by the daily song task (docs/SONG_RUN.md). The song is SUNG by the song engine on the PC (songs/zm_ep03.song.json, take c, seed 3303:
33 of 33 lines heard; two repeated bars, 4.1 s, cut from the ending). Shape: Milo's spoken hook question, the main intro, the song (a question chorus,
a new place for every friend, a call-and-response bridge), the like-and-subscribe goodbye, the main intro. No Short is cut from a song (CLAUDE.md).

FACTS, read at the source on Jan 2 2027, about 3:20 AM ET, by the session's page reader (quotes are what it returned):
 [NGK]   National Geographic Kids, African elephant: "First they squirt a trunkful of cool water over their bodies."
 [SDZ]   San Diego Zoo, Elephant: "Frequent bathing and showering, as well as powdering with dirt, is an important part of elephant skin care."
 [SD]    ScienceDaily, May 19 2015 (brown spider monkeys): "Social grooming, or helping others to stay clean and free of lice and other ecto-parasites";
         "The groomer is removing matted fur and debris from another monkey."
 [PEW]   Pew, What's Love Got to Do With Green Sea Turtles and Fish?: turtles "get their annoying algae and other pesky hitchhikers nibbled off";
         the fish "scrape the algae-covered flippers and shells clean."
 [PBI]   Polar Bears International, Behavior: "They then dry themselves by shaking off excess water and rubbing their fur in the snow."
 [PBS]   PBS Nature, How Polar Bears Dry Off: "drying off after a swim - rolling around in the snow!"
 [AUD]   Audubon, How Do Birds Keep Themselves Clean?: the bird flaps its wings, "splashing water up over its back."
 [STAN]  Stanford Birds, Bathing and Dusting (robins, thrushes ...): "Songbirds shake themselves to throw off water by vibrating wings and tail and ruffling feathers."
 [HS]    Hedgehog Street: a hedgehog scratching: "it's way of grooming itself".
 NOT sung: that camels roll in the sand to get clean (the sources say only that they like to); with which foot a hedgehog scratches; a mother sheep's licking.
 The copy-me moves (scrub your arms, wash your back, comb your hair, roll your hands, shake) are on the spot and safe.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10                # kit.PT["bear"]
import art_za_ep12                # kit.PT["turtle"], the little fish, the reef
import art_za_ep16                # kit.PT["lamb"], the meadow
import art_za_ep17                # kit.PT["hedgehog"]
import art_za_ep07                # kit.PT["camel"]
import art_za_ep21                # the water hole
import art_zc_ep54 as A54         # Poppy on her back in the snow
import art_zm_ep03 as A
art.BG["meadow"] = art_za_ep16.bg_meadow      # za_ep12 has a seagrass "meadow" too
A.register()
import kit
from kit import Kit, prop, S
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

FRIENDS = ["mango", "tumble", "poppy", "clover", "sandy", "tula", "hazel"]
ALL = FRIENDS + ["milo"]


def group(y=935, milo=(1640, 440, .6)):
    """Everybody in a row (the main intro's order), Hazel in front, Milo flying at the right. Mango holds a sponge."""
    return [("mango", "mango_wash", 188, y, .5), ("tumble", "tumble", 420, y, .5), ("poppy", "bear", 812, y - 5, .42), ("clover", "lamb", 1140, y, .42, True),
            ("sandy", "calf", 1385, y, .45), ("tula", "turtle", 1738, y + 8, .42, True), ("hazel", "hedgehog", 985, y + 42, .4),
            ("milo", "milo", milo[0], milo[1], milo[2], False, True)]


STAGES = {
    "bathzoo": group(), "bathmeadow": group(), "batheve": group(),
    "waterhole": [("tumble", "tumble", 760, 900, .8), ("milo", "milo", 1560, 560, .62, False, True)],
    "jungle": [("mango", "monkey", 865, 935, .95), ("mate", "monkey", 1115, 935, .95), ("comb", "mango_comb", 960, 935, .95)],
    "reef": [("tula", "turtle", 960, 850, 1.1), ("f1", "fish_zip", 706, 682, .34), ("f2", "fish_pearl", 1055, 546, .34, True), ("f3", "fish_zip", 836, 564, .3)],
    "arctic": [("poppy", "bear", 900, 935, .85), ("rolly", "bear_back", 930, 925, .95)],
    "birdbath": [("milo", "milo", 960, 668, .95)],
    "nightforest": [("hazel", "hazel_scr", 900, 940, 1.05)],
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
WO = {"svgOrigin": "-58 -206", "scaleY": 1.1}
WAVE = lambda at, n=5, who="mango": ("fromto", at, "#{p}%s-al" % who, {"rotation": 78, **WO}, {"rotation": 112, **WO, "duration": .26, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} waves")
HAND = lambda at, deg, who="mango": ("to", at, "#{p}%s-al" % who, {"rotation": deg, **WO, "duration": .3, "ease": "back.out(1.6)"}, f"{who}'s hand")
GLIDE = lambda at, who, dx, d, dy=0: ("to", at, "#{p}%s_w" % who, {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "power2.inOut"}, f"{who} moves")
# ---- washing
BT = 60 / 116
AL = {"svgOrigin": "-58 -206"}
SCRUB = lambda at, n=7, who="mango": ("fromto", at, "#{p}%s-al" % who, {"rotation": -72, **AL}, {"rotation": -104, **AL, "duration": BT / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} scrubs")
COMB = lambda at, n=3, who="comb": ("fromto", at, "#{p}%s-al" % who, {"rotation": 126, **AL}, {"rotation": 150, **AL, "duration": BT / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} combs")
PICK = lambda at, n, a, b: ("fromto", at, "#{p}mate-al", {"rotation": a, **AL}, {"rotation": b, **AL, "duration": BT / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "her friend picks")
SHAKE = lambda at, who, n=9, deg=7: ("fromto", at, "#{p}" + who, {"rotation": -deg, "svgOrigin": "0 0"}, {"rotation": deg, "duration": .075, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} shakes")
STILL = lambda at, who: ("to", at, "#{p}" + who, {"rotation": 0, "duration": .1}, "")
RISE = lambda d=-150, t=5: ("to", 0, "#{p}_bub", {"y": d, "duration": t, "ease": "none"}, "")
FADE = lambda at, sel, d=.3: ("to", at, "#{p}" + sel, {"opacity": 0, "duration": d}, "a tuft comes off")
SHOW = lambda at, n, hold=None: ("show", at, n, hold, False)
NIB = lambda at, who, dx, n=5: ("to", at, "#{p}%s_w" % who, {"x": f"+={dx}", "duration": BT / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} nibbles")
FLOW = lambda n="jet": ("to", 0, "#{p}%s path" % n, {"strokeDashoffset": -640, "duration": 5, "ease": "none"}, "")      # the water runs
LW = dict(who="milo", also=ALL)
JET = lambda n="jet", x=1172, y=412, s=1.25: prop(n, A.jet, x, y, s, True)
POOL = prop("pool", A.pool, 1330, 905, 1.0)
LEFTY = ["clover", "hazel", "sandy", "tula", "milo"]; RIGHTY = ["mango", "tumble", "poppy", "hazel", "milo"]
HOOK = "How do you get clean? Let's sing it, and see how my zoo friends wash!"


def G(place, cam, line, who="milo", also=(), words=(), fx=(), **kw):
    """One sung line."""
    fx = list(fx) + ([RISE()] if place.startswith("bath") else [])
    return S(place, cam, song=line, who=who, also=also, words=words, fx=fx, **kw)


def chorus(place, last, w4, tag):
    """The chorus on a place: everybody in a row, the right friends, Mango scrubs beside Poppy, Milo."""
    return [
        G(place, GW, "How do you get clean? How do you get clean?", **LW, tag=tag + " 1", cam2=kit.W(GW, 1.04),
          words=[("w:clean?:1", "CLEAN?", .3, .13, 1.2, "sun"), ("w:clean?:2", "CLEAN?", .62, .13, 1.2, "sun")], fx=DANCE(*FRIENDS) + [SCRUB("b:0", n=15)]),
        G(place, GR, "All my friends at the zoo, squeaky, squeaky clean!", **LW, tag=tag + " 2", hide=RIGHTY, props=[prop("sh", A.shine, 1745, 700, .8, True)],
          words=[("w:squeaky,", "SQUEAKY!", .3, .2, 1.0, "sun"), ("w:clean!", "CLEAN!", .865, .2, .8, "sun")], fx=DANCE("clover", "sandy", "tula", amp=30) + [SHOW("w:squeaky,", "sh"), JUMP("clover", "w:clean!", 60, 1)]),
        G(place, GL, "Scrub your arms, one, two, three,", **LW, tag=tag + " 3", hide=["tumble", *LEFTY],
          move={"mango": (400, 935, .86), "poppy": (840, 935, .52)}, props=[prop("su", A.suds, 470, 800, .8, True)],
          words=[("w:one,", "1", .6, .2, 1.5, "sun"), ("w:two,", "2", .74, .2, 1.5, "sun"), ("w:three,", "3", .88, .2, 1.5, "sun")],
          fx=DANCE("poppy", amp=26) + [SCRUB("b:0", n=13), SHOW("w:one,", "su")]),
        G(place, MC, last, who="milo", tag=tag + " 4", hide=FRIENDS, words=[w4], fx=[("hop", "w:Come", "milo")]),
    ]


EP = {"id": "zm_ep03", "kind": "song", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.86, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .86}},
      "song": {"audio": "songs/zm_ep03.mp3", "timing": "songs/zm_ep03_timing.json"},
      "title": "How Do You Get Clean? Animal Bath Song! Sing With Milo", "thumb_text": "SPLASH!",
      "series": "Sing With Milo",
      "description": ("How do you get clean? Sing along with Milo the bluebird and his zoo friends and wash with them! Tumble the baby elephant sprays water "
                      "over his back with his trunk, a friend picks Mango the spider monkey's fur clean, little fish nibble Tula the sea turtle's shell, Poppy the "
                      "polar bear cub rolls in the snow to dry off, Milo splashes in the bird bath, and Hazel the hedgehog scratches left and right. A sing-along "
                      "bath time song for ages 2-6: scrub your arms, wash your back, comb your hair, roll your hands and shake it dry!\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. Every "
                      "fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\n"
                      "National Geographic Kids and San Diego Zoo Wildlife Alliance (elephant); ScienceDaily (spider monkey grooming); The Pew Charitable Trusts "
                      "(green sea turtles and fish); Polar Bears International and PBS Nature (polar bear); Audubon and Stanford Birds (how birds bathe); "
                      "Hedgehog Street (hedgehog)."),
      "tags": ["bath song for kids", "bath time song", "animal song for kids", "kids songs", "how animals get clean", "sing along", "wash song",
               "preschool songs", "toddler songs", "Sing With Milo", "Milo the bluebird", "The Animated Zoo"]}

TW = (900, 640, 1640); TC = (860, 610, 1440)
SONG_SHOTS = [
    *chorus("bathzoo", "How do you get clean? Come and splash with me!", ("w:splash", "SPLASH!", .2, .36, .78, "sun"), "chorus 1"),
    # ---------------- verse 1: Tumble at the water hole, Mango and a friend in the jungle
    G("waterhole", TW, "Tumble lifts his trunk up high,", tag="Tumble lifts his trunk", who="tumble", hide=["milo"], cam2=(900, 625, 1560), props=[POOL],
      words=[("w:Tumble", "TUMBLE!", .24, .2, 1.1, "sun")], fx=[*DANCE("tumble", amp=12), TRUNK(0, 14, d=.1), TRUNK("w:lifts", -130)]),
    G("waterhole", TC, "Sprays his back, oh my, oh my!", tag="Tumble sprays his back", who="tumble", hide=["milo"], props=[POOL, JET()],
      words=[("w:Sprays", "SPRAY!", .2, .2, .8, "note")], fx=[TRUNK(0, -130, d=.05), SHOW("w:Sprays", "jet"), FLOW(), EARS("w:oh", n=5)]),
    G("jungle", (990, 700, 1400), "Mango's friend picks here and there,", tag="her friend picks", who="mango", hide=["comb"], props=[prop("fl", A.fluff, 955, 790, .8, True)],
      words=[("w:Mango's", "MANGO!", .2, .2, 1.05, "sun")], fx=[PICK("b:0", 7, 32, 50), SHOW("w:picks", "fl"), ("to", "w:here", "#{p}fl_w", {"y": "+=130", "x": "-=20", "duration": .9, "ease": "power1.in"}, "bits fall out of the fur")]),
    G("jungle", (985, 735, 1180), "Cleans her fur with love and care!", tag="clean fur", who="mango", hide=["comb"], props=[prop("sh", A.shine, 590, 660, .75, True)],
      words=[("w:care!", "ALL CLEAN!", .22, .2, .64, "pill")], fx=[PICK(0, 9, 112, 128), SHOW("w:love", "sh"), *SWAY("mango", deg=2)]),
    # ---------------- pre-chorus
    G("bathzoo", MC, "Who is clean? Who is clean?", who="milo", tag="who is clean 1", hide=FRIENDS, words=[("w:Who:1", "WHO?", .2, .36, 1.2, "sun"), ("w:Who:2", "WHO?", .8, .36, 1.2, "sun")]),
    G("bathzoo", GW, "Shake it off! Who is clean?", **LW, tag="shake it off", cam2=kit.W(GW, 1.04),
      words=[("w:Shake", "SHAKE!", .44, .13, 1.3, "sun")], fx=[SHAKE("w:Shake", w, 13, 5) for w in FRIENDS] + [STILL("w:Who", w) for w in FRIENDS] + [*DANCE(*FRIENDS, amp=30, at="w:Who"), EARS("w:Shake", n=7)]),
    *chorus("bathmeadow", "How do you get clean? Come and splash with me!", ("w:splash", "SPLASH!", .2, .36, .78, "sun"), "chorus 2"),
    # ---------------- verse 2: Tula and the little fish on the reef, Poppy in the snow
    G("reef", (960, 620, 1640), "Tula the turtle, in the sea so blue,", tag="Tula and the fish come", who="tula", move={"f1": (406, 742, .34), "f2": (1455, 446, .34, True), "f3": (436, 480, .3)},
      props=[prop("alg", A.algae, 960, 850, 1.1)], words=[("w:Tula", "TULA!", .76, .16, 1.1, "sun")],
      fx=[GLIDE("w:turtle,", "f1", 230, 2.6, -50), GLIDE("w:turtle,", "f2", -300, 2.6, 80), GLIDE("w:turtle,", "f3", 330, 2.6, 70)]),
    G("reef", (930, 660, 1280), "Little fish nibble her shell like new!", tag="the fish nibble her shell", who="tula", props=[prop("alg", A.algae, 960, 850, 1.1), prop("sh", A.shine, 1000, 640, .9, True)],
      words=[("w:nibble", "NIBBLE!", .8, .17, .95, "sun")],
      fx=[NIB("b:0", "f1", 16, 13), NIB("b:0", "f2", -16, 13), NIB("b:0", "f3", 16, 13), FADE("w:fish", "alg-a"), FADE("w:nibble", "alg-b"), FADE("w:her", "alg-c"), FADE("w:shell", "alg-d"), SHOW("w:like", "sh")]),
    G("arctic", (960, 660, 1680), "Poppy the polar bear, wet from the sea,", tag="Poppy is wet", who="poppy", hide=["rolly"], move={"poppy": (760, 935, .85)}, props=[prop("dr", A54.shakedrops, 965, 705, 1.25, True)],
      words=[("w:Poppy", "POPPY!", .76, .17, 1.1, "sun")], fx=[("walk", "b:0", "poppy", 160, 2.2), SHOW("w:wet", "dr"), SHAKE("w:wet", "poppy", 11, 4), STILL("w:sea,", "poppy")]),
    G("arctic", (980, 690, 1420), "Rolls in the snow, as dry as can be!", tag="Poppy rolls in the snow", who="rolly", hide=["poppy"],
      props=[prop("p1", A54.snowpuff, 690, 900, .8, True), prop("p2", A54.snowpuff, 1210, 905, .8, True), prop("sh", A.shine, 1000, 560, .9, True)],
      words=[("w:Rolls", "ROLL!", .24, .2, 1.1, "sun"), ("w:dry", "DRY!", .78, .2, 1.1, "sun")],
      fx=[*SWAY("rolly", deg=11), SHOW("w:Rolls", "p1", 1.2), SHOW("w:snow,", "p2", 1.2), SHOW("w:dry", "sh")]),
    # ---------------- bridge: do it with us
    G("waterhole", TC, "Wash your back! (Wash, wash, wash!)", tag="wash your back", who="tumble", hide=["milo"], props=[POOL, JET("j1"), JET("j2"), JET("j3")],
      words=[("w:wash:2", "WASH!", .15, .2, .78, "sun"), ("w:wash:3", "WASH!", .15, .36, .78, "sun"), ("w:wash:4", "WASH!", .15, .52, .78, "sun")],
      fx=[TRUNK(0, -130, d=.05), SHOW("w:wash:2", "j1", .22), SHOW("w:wash:3", "j2", .22), SHOW("w:wash:4", "j3"), FLOW("j1"), FLOW("j2"), FLOW("j3"), *DANCE("tumble", amp=14)]),
    G("jungle", (960, 740, 1180), "Comb your hair! (Comb, comb, comb!)", tag="comb your hair", who="comb", hide=["mango", "mate"],
      words=[("w:comb:2", "COMB!", .18, .3, .85, "sun"), ("w:comb:3", "COMB!", .82, .24, .85, "sun"), ("w:comb:4", "COMB!", .82, .44, .85, "sun")],
      fx=[COMB("b:0", n=9), *SWAY("comb", deg=3)]),
    G("arctic", (980, 690, 1420), "Roll your hands! (Roll, roll, roll!)", tag="roll your hands", who="rolly", hide=["poppy"],
      props=[prop("p1", A54.snowpuff, 690, 900, .8, True), prop("p2", A54.snowpuff, 1210, 905, .8, True)],
      words=[("w:roll:2", "ROLL!", .18, .2, 1.1, "sun"), ("w:roll:3", "ROLL!", .5, .14, 1.1, "sun"), ("w:roll:4", "ROLL!", .82, .2, 1.1, "sun")],
      fx=[*SWAY("rolly", deg=14), SHOW("w:roll:2", "p1", 1.0), SHOW("w:roll:3", "p2", 1.0)]),
    G("bathmeadow", MC, "Now shake it dry, from head to toe!", who="milo", tag="shake it dry", hide=FRIENDS, props=[prop("dr", A54.shakedrops, 1640, 350, .62, True)], cam2=(1640, 330, 700),
      words=[("w:shake", "SHAKE!", .22, .3, .8, "sun"), ("w:toe!", "ALL DRY!", .78, .3, .66, "pill")],
      fx=[SHAKE("w:shake", "milo-body", 17, 9), STILL("w:from", "milo-body"), ("show", "w:shake", "dr", .9, False), ("hop", "w:toe!", "milo")]),
    # ---------------- verse 3: Milo in the bird bath, Hazel in the night forest
    G("birdbath", (960, 600, 1240), "Milo splashes, flaps his wings,", tag="Milo splashes", who="milo", props=[prop("bf", A.bath_front, *A.BATH), prop("s1", A.splash, 960, 640, 1.1, True), prop("s2", A.splash, 960, 640, 1.3, True)],
      words=[("w:splashes,", "SPLASH!", .17, .2, .72, "sun")], fx=[("flap", "b:0", "milo"), SHOW("w:splashes,", "s1", .5), SHOW("w:flaps", "s2")]),
    G("birdbath", (960, 590, 1060), "Shakes the water off and sings!", tag="Milo shakes", who="milo", props=[prop("bf", A.bath_front, *A.BATH), prop("dr", A54.shakedrops, 960, 530, .8, True), prop("n1", lambda p: art.note(p), 1215, 470, .9, True)],
      words=[("w:sings!", "LA LA!", .18, .24, 1.0, "sun")], fx=[SHAKE("w:Shakes", "milo-body", 11, 9), STILL("w:off", "milo-body"), SHOW("w:Shakes", "dr", .8), SHOW("w:sings!", "n1"), ("flap", "w:off", "milo")]),
    G("nightforest", (940, 740, 1240), "Hazel scratches, left and right,", tag="Hazel scratches", who="hazel", words=[("w:Hazel", "HAZEL!", .24, .2, 1.1, "sun")],
      fx=[("fromto", "w:scratches,", "#{p}hazel-sf", {"rotation": 14, "svgOrigin": "-96 -30"}, {"rotation": -30, "duration": .085, "yoyo": True, "repeat": 21, "ease": "sine.inOut"}, "Hazel scratches"),
          ("to", "w:left", "#{p}hazel", {"rotation": -5, "svgOrigin": "0 0", "duration": .25}, "she leans left"), ("to", "w:right,", "#{p}hazel", {"rotation": 5, "svgOrigin": "0 0", "duration": .25}, "she leans right")]),
    G("nightforest", (980, 745, 1200), "Clean and ready for the night!", tag="Hazel is ready", who="hazel", props=[prop("sh", A.shine, 760, 620, .9, True)],
      words=[("w:night!", "READY!", .74, .2, 1.0, "note")], fx=[*DANCE("hazel", amp=22), SHOW("w:Clean", "sh")]),
    # ---------------- pre-chorus 2: your turn
    G("batheve", MC, "Who is clean? Who is clean?", who="milo", tag="who is clean 2", hide=FRIENDS, words=[("w:Who:1", "WHO?", .2, .36, 1.2, "sun"), ("w:Who:2", "WHO?", .8, .36, 1.2, "sun")]),
    G("batheve", (1640, 330, 640), "It is you! Yes, you are clean!", who="milo", tag="it is you", cam2=(1640, 330, 580), hide=FRIENDS,
      words=[("w:you!", "YOU!", .78, .3, 1.2, "sun"), ("w:clean!", "CLEAN!", .22, .38, .66, "pill")], fx=[("hop", "w:you!", "milo"), ("hop", "w:clean!", "milo")]),
    *chorus("batheve", "How do you get clean? Come and sing with me!", ("w:sing", "SING!", .2, .36, 1.1, "sun"), "chorus 3"),
    G("batheve", GW, "I am clean, and so are you!", **LW, tag="and so are you", cam2=kit.W(GW, 1.06),
      words=[("w:clean,", "CLEAN!", .28, .13, 1.1, "sun"), ("w:you!", "YOU TOO!", .6, .13, 1.1, "sun")],
      fx=[*DANCE(*FRIENDS, amp=26), *[JUMP(w, "w:you!", 60, 1) for w in FRIENDS], SCRUB("b:0", n=7), WAVE("w:so", n=13), TRUNK("w:you!", -70)]),
    G("batheve", GL, "~", tag="ending 1", cam2=kit.W(GL, 1.03), hide=LEFTY, words=[("b:0", "SPLISH!", .5, .15, 1.0, "sun")],
      fx=DANCE("mango", "tumble", "poppy", amp=30) + [SCRUB("b:0", n=9), TRUNK("b:2", -70)]),
    G("batheve", GR, "~", tag="ending 2", cam2=kit.W(GR, 1.03), hide=RIGHTY, words=[("b:0", "SPLASH!", .38, .17, 1.0, "sun")],
      fx=DANCE("clover", "sandy", "tula", amp=30) + [JUMP("clover", "b:2", 90, 1), JUMP("tula", "b:3", 60, 1), JUMP("sandy", "b:4", 70, 1)]),
    G("batheve", MC, "~", tag="ending 3", hide=FRIENDS, words=[("b:0", "SCRUB!", .2, .36, .8, "sun"), ("b:2", "SHAKE!", .8, .36, .8, "sun")], fx=[SHAKE("b:2", "milo-body", 11, 8), STILL("b:4", "milo-body")]),
    G("batheve", GW, "~", tag="ending 4", cam2=kit.W(GW, 1.04), words=[("b:0", "SQUEAKY CLEAN!", .44, .13, 1.0, "sun")],
      fx=[*[JUMP(w, "b:0", 80, 1) for w in FRIENDS], *SWAY(*FRIENDS, deg=4, at="b:2"), WAVE("b:1", n=9), TRUNK("b:1", -60)]),
]

SHOTS = [
    S("waterhole", (1040, 590, 1560), HOOK, q=True, tag="hook", cam2=(1040, 590, 1480), props=[POOL, JET()], words=[("w:clean?", "HOW?", .25, .2, 1.1, "sun")],
      fx=[TRUNK(0, -130, d=.05), SHOW(.1, "jet"), FLOW(), EARS(.3, n=21), ("hop", "w:sing", "milo")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # on a cut: the iris's disc stood on the picture (stills)
    *SONG_SHOTS,
    S("batheve", C("batheve", "milo", "body", 1080), SUBSCRIBE_LINE, tag="goodbye: like and subscribe", hide=FRIENDS, cam2=C("batheve", "milo", "body", 890),
      fx=[("hop", "w:Thank", "milo"), ("hop", "w:like:2", "milo"), ("hop", "w:subscribe,", "milo"), ("hop", "w:See", "milo")], words=[("w:Thank", "THANK YOU!", .71, .25, .72, "sun"), ("w:like:2", "LIKE!", .25, .58, .9, "pill"), ("w:See", "SEE YOU!", .27, .34, .66, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # entering on a cut
]
SHORTS = []
THUMBS = {
    "zm_ep03": {"place": "waterhole", "cam": (900, 590, 1300), "actors": [("tumble_up", 760, 900, .8, False, "")], "props": [(A.jet, 1172, 412, 1.25)],
                "words": [("SPLASH!", 1430, 830, 200, "sun", -4)]},
}
