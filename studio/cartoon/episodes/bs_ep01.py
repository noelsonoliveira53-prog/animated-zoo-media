"""bs_ep01 - Sing With Bloop: "What Color Am I? Mixing Colors Song | Sing With Bloop". The first 2D song of Bloop's Color Lab (Jan 1 2027).

Noelson, Jan 1 2027: one 2D cartoon song a day for each of the four kids channels (docs/KIDS_SONGS_RUN.md). The song is SUNG by the song engine on the
PC (songs/bs_ep01.song.json, take b of three: 25 of 25 lines heard as written); every song shot shows one sung line, the cuts sit on the song's beat.
Shape: Bloop asks the song's question with the channel's name card, the opening screen (intro_bloop.py), the song, a short goodbye with the like-and-subscribe line, the closing screen (owner, Jan 1 2027 8:23 and 8:26 PM).

Story: Bloop is clear jelly. His friends give him their paint (the heart is red, the star is yellow, the square is blue); it fills him, he swirls, and he
is a new colour. The last one is purple: his own colour, the one he started with.

FACTS, read at the source on Jan 1 2027, about 7:03 PM ET:
 [HIR] Smithsonian Hirshhorn, Mini art lesson "Red, Yellow, Blue" (hirshhorn.si.edu/explore/mini-art-lesson-red-yellow-blue): "For example, red and yellow
       make orange." "Mix yellow and blue to make green." "Mix red and blue to make purple."
 [RA]  Royal Academy of Arts, "Family how-to: make a colour wheel" (royalacademy.org.uk/article/family-how-to-make-a-colour-wheel-1; the page reader's stored copy
       of Jan 1 2027): "Red + yellow = orange", "Blue + yellow = green", "Red + blue = purple".
 Make-believe, not a fact: a jelly blob that changes colour. Only paint is mixed; nobody tastes anything."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from intro_bloop import BLOOP_INTRO_STAGES, BLOOP_SUBSCRIBE_LINE, bloop_intro_shots
import art_bloop as B
from art_bloop import TINT, PAINT, SWIRL, UNSWIRL, ARM, ARMS, SQUISH, SHAPE
import kit
from kit import Kit, prop, S

F = ["heart", "star", "square"]; Y = 935; BS = 1.15
def grp(col="purple"):
    """Everybody in a row; col: the colour Bloop has when the shot starts."""
    return [("bloop", "bloop" if col == "purple" else "bloop_" + col, 850, Y, BS), ("heart", "heart", 285, Y, .9), ("star", "star", 1365, Y, .9), ("square", "square", 1690, Y, .9)]
def mix(a, b, col="clear"):
    """Bloop in the middle, the two friends whose paints are mixed beside him."""
    return [("bloop", "bloop" if col == "purple" else "bloop_" + col, 960, Y, BS), (a, a, 405, Y, .95), (b, b, 1515, Y, .95)]
def trio(y=Y, s=1.1): return [("heart", "heart", 510, y, s), ("star", "star", 960, y, s), ("square", "square", 1410, y, s)]
def solo(col): return [("bloop", "bloop" if col == "purple" else "bloop_" + col, 960, Y, BS)]


STAGES = {"blab": grp(), "bmix": mix("heart", "star"), "borchard": grp("orange"), "bpond": mix("star", "square"), "bnight": mix("heart", "square")}
STAGES.update(BLOOP_INTRO_STAGES)
K = Kit(STAGES)
GW = (960, 690, 1860); MW = (960, 625, 1720); TR = (960, 690, 1560); CU = (960, 715, 1110)
TOP = Y - 408 * BS                        # the top of Bloop's knob
DANCE = lambda *who, amp=26, at="b:0": [("bounce", at, w, amp + 5 * (k % 2)) for k, w in enumerate(who)]
SWAY = lambda *who, deg=4, at="b:0": [("sway", at, w, deg) for w in who]
JUMP = lambda who, at, amp=80, n=1: ("to", at, "#{p}" + who, {"y": f"-={amp}", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, f"{who} jumps")


def FALL(pid, show, go, y0, d=.3):
    """A drop hangs at the dropper's tip from `show`, falls at `go` into the top of Bloop's head and is gone."""
    return [("show", show, pid, None, False), ("to", go, "#{p}%s_w" % pid, {"y": round(TOP + 20), "duration": d, "ease": "power2.in"}, "the drop falls"), ("to", go, "#{p}%s_w" % pid, {"opacity": 0, "duration": .05, "delay": d}, "")]


_n = [0]
def G(place, cam, line, who="bloop", also=(), words=(), fx=(), **kw):
    """One sung line. The camera breathes: one shot pulls out a little, the next pushes in, and neither ever shows less than `cam` (so no word or card is cut)."""
    s = S(place, cam, song=line, who=who, also=list(also), words=words, fx=[f for f in fx], **kw); _n[0] += 1; w = kit.W(cam, 1.045)
    s["cam"], s["cam2"] = (w, cam) if _n[0] % 2 else (cam, w)
    return s


ALL = ["bloop"] + F
POP = lambda who, at: [JUMP(who, at, 90)]
DR = lambda pid, col, x, y=330, s=.62: prop(pid, B.dropper(col), x, y, s)
DP = lambda pid, col, x, y=368, s=.46: prop(pid, B.drop(col), x, y, s, True)
NUM = lambda y=.16: [("w:one,", "1", .212, y, 1.5, "sun"), ("w:two:2", "2", .5, y, 1.5, "sun"), ("w:three,", "3", .788, y, 1.5, "sun")]
EQ = lambda a, b, c, x=960, y=268, s=.92: prop("eq", B.equation(a, b, c), x, y, s)
def EQON(a, b, c):
    """The card: each paint pops as it is sung, the answer last."""
    hid = lambda e: ("fromto", -.05, "#{p}eq-" + e, {"scale": .01, "transformOrigin": "50% 50%"}, {"scale": .01, "duration": .001}, "")
    return [hid("a"), hid("b"), hid("c")] + [("to", at, "#{p}eq-" + e, {"scale": 1, "duration": .3, "ease": "back.out(2.2)"}, f"the card shows {e}") for e, at in (("a", a), ("b", b), ("c", c))]


HOOK = "What color am I? Let's mix some paint, and sing with me!"
BYE = "Hooray, friends! What color can you find today?"
L1 = "What color, what color, what color am I?"; L2 = "Bloop can change color, wiggle and try!"; L3 = "Mix two paints, one, two, three,"; L4 = "What color now? Come and sing with me!"
_T = ("w:color,:1", "w:color,:2", "w:color:3")


def chorus(place, start, seq, wig, tag, hue, last=L4, big="SING!"):
    """The question chorus: everybody (Bloop changes colour on each "color", the friend of that paint jumps), Bloop wiggles, the three friends count, Bloop sings to the child."""
    owner = {c: k for k, (c, *_r) in SHAPE.items()}
    return [
        G(place, GW, L1, also=F, actors=grp(start), tag=tag + " 1", words=[("b:0", "WHAT COLOR?", .46, .13, 1.0, "sun")],
          fx=[TINT(t, c, .12) for t, c in zip(_T, seq)] + [f for t, c in zip(_T, seq) if c in owner for f in POP(owner[c], t)] + SWAY("bloop", deg=4)),
        G(place, CU, L2, actors=solo(seq[-1]), tag=tag + " 2", words=[("w:change", "CHANGE!", .165, .3, .82, "sun"), ("w:wiggle", "WIGGLE!", .835, .3, .82, "sun")],
          fx=[TINT("w:change", wig[0], .15), TINT("w:color,", wig[1], .15), *ARMS("w:wiggle", "bloop", deg=70), SQUISH("w:wiggle", n=4), ("sway", "w:wiggle", "bloop", 9)]),
        G(place, TR, L3, who="star", also=["heart", "square"], actors=trio(), tag=tag + " 3", words=NUM(),
          fx=[*DANCE(*F, amp=18), *ARMS("w:one,", "heart"), JUMP("heart", "w:one,", 70), *ARMS("w:two:2", "star"), JUMP("star", "w:two:2", 70), *ARMS("w:three,", "square"), JUMP("square", "w:three,", 70)]),
        G(place, CU, last, actors=solo(wig[1]), tag=tag + " 4", words=[("w:now?", "?", .16, .3, 2.0, "sun"), ("w:Come", big, .84, .3, 1.1, "pill")],
          fx=[TINT("w:color", hue[0], .15), TINT("w:Come", hue[1], .15), *ARM("w:Come", "bloop", "r", -100), *ARM("w:me!", "bloop", "l", 100), JUMP("bloop", "w:me!", 50), *SWAY("bloop", deg=4)]),
    ]


SONG_SHOTS = [
    *chorus("blab", "purple", ("red", "yellow", "blue"), ("green", "orange"), "chorus 1", ("purple", "clear")),
    # ---------------- verse 1: red and yellow, in the mixing room
    G("bmix", MW, "A drop of red goes into me,", who="bloop", also=["heart"], tag="red goes in", props=[DP("d", "red", 960), DR("g", "red", 960)], words=[("w:red", "RED!", .2, .33, 1.3, "sun")],
      fx=[*FALL("d", "w:drop", "w:red", 368), ("to", "w:red", "#{p}g-bulb", {"scaleX": .7, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 1}, ""), *PAINT("w:goes", "red", "yellow", (0, .5), (0, 0), .6), SQUISH("w:goes", k=.9),
          JUMP("heart", "w:red", 70), *ARMS("w:red", "heart")]),
    G("bmix", MW, "Add some yellow, what will it be?", also=["star"], tag="yellow goes in", props=[DP("d", "yellow", 960), DR("g", "yellow", 960)], words=[("w:yellow,", "YELLOW!", .79, .33, 1.1, "sun"), ("w:what", "?", .25, .33, 2.0, "sun")],
      fx=[*FALL("d", "w:Add", "w:some", 368), *PAINT("w:yellow,", "red", "yellow", (.5, .5), (.45, 1), .6), SQUISH("w:yellow,", k=.9), JUMP("star", "w:yellow,", 70), *ARMS("w:yellow,", "star")]),
    G("bmix", CU, "Swirl it, swirl it, round and round,", actors=solo("clear"), tag="swirl red and yellow", words=[("w:Swirl:1", "SWIRL!", .17, .28, 1.1, "sun"), ("w:swirl:2", "SWIRL!", .83, .28, 1.1, "sun")],
      fx=[*PAINT(0, "red", "yellow", (.5, .5), (1, 1)), *SWIRL("w:Swirl:1", "red", "yellow", 2, 4.4), ("sway", "b:0", "bloop", 8), *ARMS("w:Swirl:1", "bloop", deg=75)]),
    G("borchard", MW, "Red and yellow, orange we found!", also=["heart", "star"], actors=mix("heart", "star"), tag="orange!", props=[EQ("red", "yellow", "orange")],
      words=[("w:orange", "ORANGE!", .82, .35, 1.1, "sun")],
      fx=[*PAINT(0, "red", "yellow", (.5, .5), (1, 1)), *SWIRL(-.05, "red", "yellow", 2, 4.2, fade=.01), *EQON("w:Red", "w:yellow,", "w:orange"), TINT("w:orange", "orange", .15), *UNSWIRL("w:orange", .35), JUMP("heart", "w:Red", 60), JUMP("star", "w:yellow,", 60),
          JUMP("bloop", "w:orange", 70), *ARMS("w:orange", "bloop", "heart", "star", deg=100)]),
    # ---------------- chorus 2: the orange grove
    *chorus("borchard", "orange", ("yellow", "red", "orange"), ("blue", "purple"), "chorus 2", ("green", "clear")),
    # ---------------- verse 2: yellow and blue, at the pond
    G("bpond", MW, "A drop of yellow, sunny and bright,", also=["star"], tag="yellow goes in 2", props=[DP("d", "yellow", 960), DR("g", "yellow", 960)], words=[("w:yellow,", "YELLOW!", .21, .33, 1.1, "sun")],
      fx=[*FALL("d", "w:drop", "w:yellow,", 368), *PAINT("w:sunny", "yellow", "blue", (0, .5), (0, 0), .6), SQUISH("w:sunny", k=.9), JUMP("star", "w:yellow,", 70), *ARMS("w:yellow,", "star"), ("sway", "w:sunny", "star", 7)]),
    G("bpond", MW, "Add some blue and mix it right!", also=["square"], tag="blue goes in", props=[DP("d", "blue", 960), DR("g", "blue", 960)], words=[("w:blue", "BLUE!", .79, .33, 1.3, "sun")],
      fx=[*FALL("d", "w:Add", "w:some", 368), *PAINT("w:blue", "yellow", "blue", (.5, .5), (.45, 1), .6), SQUISH("w:blue", k=.9), JUMP("square", "w:blue", 70), *ARMS("w:blue", "square"), ("sway", "w:mix", "bloop", 7)]),
    G("bpond", CU, "Swirl it, swirl it, round and round,", actors=solo("clear"), tag="swirl yellow and blue", words=[("w:Swirl:1", "SWIRL!", .83, .28, 1.1, "sun"), ("w:swirl:2", "SWIRL!", .17, .28, 1.1, "sun")],
      fx=[*PAINT(0, "yellow", "blue", (.5, .5), (1, 1)), *SWIRL("w:Swirl:1", "yellow", "blue", 2, 4.4), ("sway", "b:0", "bloop", 8), *ARMS("w:Swirl:1", "bloop", deg=75)]),
    G("bpond", MW, "Yellow and blue, green we found!", also=["star", "square"], tag="green!", props=[EQ("yellow", "blue", "green")], words=[("w:green", "GREEN!", .82, .35, 1.15, "sun")],
      fx=[*PAINT(0, "yellow", "blue", (.5, .5), (1, 1)), *SWIRL(-.05, "yellow", "blue", 2, 4.2, fade=.01), *EQON("w:Yellow", "w:blue,", "w:green"), TINT("w:green", "green", .15), *UNSWIRL("w:green", .35), JUMP("star", "w:Yellow", 60), JUMP("square", "w:blue,", 60),
          JUMP("bloop", "w:green", 70), *ARMS("w:green", "bloop", "star", "square", deg=100)]),
    # ---------------- bridge: red and blue, the lab at sunset
    G("bnight", TR, "Red and blue! (Red and blue!)", who="heart", also=["square"], actors=[("heart", "heart", 620, Y, 1.25), ("square", "square", 1300, Y, 1.25)], tag="red and blue",
      words=[("w:Red:1", "RED!", .27, .15, 1.2, "sun"), ("w:blue!:1", "BLUE!", .73, .15, 1.2, "sun")],
      fx=[JUMP("heart", "w:Red:1", 70), *ARMS("w:Red:1", "heart"), JUMP("square", "w:blue!:1", 70), *ARMS("w:blue!:1", "square"), JUMP("heart", "w:red:2", 70), JUMP("square", "w:blue:2", 70)]),
    G("bnight", MW, "Mix them up! (Mix them up!)", also=["heart", "square"], tag="mix them up", props=[DP("d", "red", 905), DP("e", "blue", 1015), DR("g", "red", 905), DR("h", "blue", 1015)],
      words=[("w:mix:2", "MIX!", .2, .33, 1.3, "sun")],
      fx=[*FALL("d", 0, "w:Mix:1", 368, .2), *FALL("e", "w:them:1", "w:up!", 368), *PAINT("w:them:1", "red", "blue", (0, .5), (0, 1), .8), SQUISH("w:them:1", k=.9), SQUISH("w:mix:2", k=.88, n=3), *DANCE("heart", "square", amp=30)]),
    G("bnight", CU, "Swirl, swirl, swirl! (Swirl, swirl, swirl!)", actors=solo("clear"), tag="swirl red and blue", words=[("w:Swirl,:1", "SWIRL!", .17, .28, 1.1, "sun"), ("w:swirl:4", "SWIRL!", .83, .28, 1.1, "sun")],
      fx=[*PAINT(0, "red", "blue", (.5, .5), (1, 1)), *SWIRL(.05, "red", "blue", 3, 4.6), ("sway", "b:0", "bloop", 9), *ARMS("b:0", "bloop", deg=75)]),
    G("bnight", MW, "Purple, purple, look at you!", also=["heart", "square"], tag="purple!", props=[EQ("red", "blue", "purple")], words=[("w:purple,:2", "PURPLE!", .82, .35, 1.1, "sun")],
      fx=[*PAINT(0, "red", "blue", (.5, .5), (1, 1)), *SWIRL(-.05, "red", "blue", 2, 3.6, fade=.01), *EQON(.05, .2, "w:Purple,:1"), TINT("w:Purple,:1", "purple", .15), *UNSWIRL("w:Purple,:1", .35), JUMP("bloop", "w:purple,:2", 70), *ARMS("w:look", "bloop", "heart", "square", deg=100)]),
    # ---------------- the last chorus: your turn
    G("blab", GW, "What color, what color, what color are you?", also=F, tag="last chorus 1", words=[("w:you?", "YOU!", .46, .13, 1.3, "sun")],
      fx=[TINT(t, c, .12) for t, c in zip(_T, ("orange", "green", "purple"))] + [*SWAY("bloop", deg=4), *DANCE(*F), *ARM("w:you?", "bloop", "r", -60), JUMP("bloop", "w:you?", 40)]),
    G("blab", TR, "Find something red, or yellow, or blue!", who="star", also=["heart", "square"], actors=trio(), tag="find something",
      props=[prop("ap", B.apple, 510, 400, .95, True), prop("du", B.duck, 960, 400, .95, True), prop("ba", B.ball, 1410, 400, .95, True)],
      fx=[("show", "w:red,", "ap", None, False), *ARMS("w:red,", "heart", deg=140), ("show", "w:yellow,", "du", None, False), *ARMS("w:yellow,", "star", deg=140), ("show", "w:blue!", "ba", None, False), *ARMS("w:blue!", "square", deg=140), *DANCE(*F, amp=14)]),
    G("blab", GW, L3, also=F, tag="last chorus 3", words=[("w:one,", "1", .3, .13, 1.4, "sun"), ("w:two:2", "2", .46, .13, 1.4, "sun"), ("w:three,", "3", .62, .13, 1.4, "sun")],
      fx=[*DANCE(*F, amp=20), TINT("w:one,", "red", .2), TINT("w:two:2", "yellow", .2), TINT("w:three,", "blue", .2), SQUISH("w:one,"), SQUISH("w:two:2"), SQUISH("w:three,")]),
    G("blab", CU, "What color now? Come and show me!", actors=solo("blue"), tag="last chorus 4", words=[("w:now?", "?", .16, .3, 2.0, "sun"), ("w:Come", "SHOW ME!", .84, .3, .68, "pill")],
      fx=[TINT("w:color", "green", .15), TINT("w:Come", "purple", .15), *ARM("w:Come", "bloop", "r", -100), *ARM("w:me!", "bloop", "l", 100), JUMP("bloop", "w:me!", 50), *SWAY("bloop", deg=4)]),
    G("blab", GW, "Red, yellow, blue, and purple too!", also=F, tag="red yellow blue purple", words=[("w:purple", "HOORAY!", .46, .13, 1.2, "sun")],
      fx=[JUMP("heart", "w:Red,", 100), *ARMS("w:Red,", "heart"), JUMP("star", "w:yellow,", 100), *ARMS("w:yellow,", "star"), JUMP("square", "w:blue,", 100), *ARMS("w:blue,", "square"), JUMP("bloop", "w:purple", 90), *ARMS("w:purple", "bloop", deg=95)]),
    G("blab", CU, "~", actors=solo("purple"), tag="dance", words=[("b:0", "DANCE!", .83, .28, 1.1, "sun")], fx=[*ARMS("b:0", "bloop", deg=80), *DANCE("bloop", amp=34), SQUISH("b:1", n=3), TINT("b:2", "orange", .2), TINT("b:3", "green", .2), TINT("b:4", "purple", .2)]),
    G("blab", GW, "~", tag="the last hit", words=[("b:0", "YOU DID IT!", .46, .13, 1.1, "sun")], fx=[*DANCE("bloop", *F, amp=34), *ARMS("b:0", "bloop", *F, deg=95)]),
]
SHOTS = [
    S("blab", GW, HOOK, who="bloop", q=True, tag="hook", cam2=kit.W(GW, 1.03), props=[prop("nc", B.namecard, 890, 262, .92)],
      fx=[TINT("w:color", "red", .15), TINT("w:am", "yellow", .15), TINT("w:mix", "green", .15), TINT("w:sing", "purple", .15), *ARM("w:What", "bloop", "r", -60), JUMP("bloop", "w:sing", 50), *ARMS("w:sing", *F), JUMP("heart", "w:mix", 50), JUMP("star", "w:some", 50), JUMP("square", "w:paint,", 50)]),
    *bloop_intro_shots(),      # the opening screen
    *SONG_SHOTS,
    S("blab", (960, 715, 1240), BYE, who="bloop", actors=solo("purple"), tag="find a color", cam2=(960, 715, 1180), words=[("w:Hooray,", "HOORAY!", .8, .24, .85, "sun"), ("w:What", "?", .2, .32, 1.7, "sun")],
      fx=[*ARM("w:Hooray,", "bloop", "r", -115), ("to", "w:friends!", "#{p}bloop-ar", {"rotation": -80, "svgOrigin": "172 -128", "duration": .2, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "Bloop waves"), TINT("w:color", "orange", .15), TINT("w:find", "green", .12), TINT("w:today?", "purple", .15), JUMP("bloop", "w:today?", 40)]),
    S("blab", GW, BLOOP_SUBSCRIBE_LINE, who="bloop", tag="goodbye: like and subscribe", cam2=kit.W(GW, 1.04), words=[("w:Thank", "THANK YOU!", .46, .13, 1.0, "sun")],
      fx=[*ARMS("w:Thank", *F), JUMP("heart", "w:Thank", 50), JUMP("star", "w:you,", 50), JUMP("square", "w:friends!", 50), TINT("w:like:1", "red", .2), TINT("w:Color", "yellow", .2), TINT("w:Lab,", "blue", .2), JUMP("bloop", "w:like:2", 50), TINT("w:subscribe.", "purple", .2),
          JUMP("bloop", "w:subscribe.", 50), *ARM("w:See", "bloop", "r", -115), ("to", "w:next", "#{p}bloop-ar", {"rotation": -80, "svgOrigin": "172 -128", "duration": .2, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Bloop waves"), *ARMS("w:next", *F)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(bloop_intro_shots())],      # the closing screen
]
SHORTS = []
EP = {"id": "bs_ep01", "kind": "song", "wm": "brand/bloop", "nest": True, "beat": True, "voice": "bf_isabella", "speed": .9, "gap": .35, "lead_in": .3, "tail": 1.0,
      "cast": {"bloop": {"voice": "bf_isabella", "speed": .9}}, "song": {"audio": "songs/bs_ep01.mp3", "timing": "songs/bs_ep01_timing.json"},
      "title": "What Color Am I? Mixing Colors Song | Sing With Bloop", "thumb_text": "SWIRL IT!", "series": "Sing With Bloop"}
THUMBS = {"bs_ep01": {"place": "blab", "cam": (1010, 690, 1240),
                      "actors": [("bloop_clear", 1265, 1020, 1.55, False, "gsap.set('#P-swa',{fill:'#f6453f'});gsap.set('#P-swb',{stroke:'#ffd52e'});gsap.set('#P-sw',{opacity:1,rotation:40,svgOrigin:'0 -165'});gsap.set('#P-jaw',{opacity:1});gsap.set('#P-skin',{color:'#b95200',fill:'#ff8c1a'});gsap.set('#P-ar',{rotation:-70,svgOrigin:'172 -128'});")],
                      "props": [], "words": [("SWIRL", 490, 330, 290, "sun", -5), ("IT!", 450, 640, 310, "", -5)]}}
