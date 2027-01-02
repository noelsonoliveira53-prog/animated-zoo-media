"""ms_ep01 - Moonbeam Bedtime, Sing With Luna: "How Do Animals Sleep?" The first 2D song of the channel (owner, Jan 1 2027: "each should generate one
song video a day in 2D carton and upload to their respective channels"). Process: docs/KIDS_SONGS_RUN.md.
Shape: Luna asks the question (name card on screen), a question chorus, three verses (how a sea otter, a bat and a flamingo sleep), a breathing bridge,
a last chorus softer than the first, Luna's goodnight. Everybody is cosy and asleep at the end. Opening and closing screen: intro_moon.py (owner, Jan 1 2027 8:23 PM); Luna asks to like and subscribe (8:26 PM).

FACTS, read at the source on Jan 1 2027 about 7:05 PM ET (the page reader's stored copies of Dec 31 and Jan 1; quotes are what it returned):
 [NGK-O] National Geographic Kids, Sea otter (kids.nationalgeographic.com/animals/mammals/sea-otter): "While floating on their backs, sea otters not only nap, but also use rocks ...";
         "Sea otters often float at the water's surface in forests of kelp, or giant seaweed, and entangle themselves".
 [CM]    The Children's Museum of Indianapolis, Why do bats sleep upside down?: "While you and I are awake, bats are sleeping ... upside down!"; "To grab hold of the surface, the bat must let its body relax."
 [NG-B]  National Geographic, Bats: "They spend their daylight hours hiding in roosts"; "all bats roost upside down"; "They can hang from their hind feet and legs while resting"; common roosts are caves, tree hollows, old buildings.
 [SI-F]  Smithsonian (National Zoo), 10 things you didn't know about flamingos: "Flamingos can sleep standing on one leg."
 Sung as facts: the otter on her back, wrapped in seaweed [NGK-O]; the bat sleeps when morning comes, upside down, held by her feet [CM, NG-B]; the flamingo is pink, sleeps on one leg [SI-F].
 Not sung: why otters use kelp, otters holding hands, why flamingos stand on one leg (the scientists are not sure).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_moon as M
from intro_moon import MOON_INTRO_STAGES, MOON_SUBSCRIBE_LINE, moon_intro_shots
import art_ms_ep01 as A
import kit
from kit import Kit, prop, S

trio = lambda x0, x1, x2, y: [("bibi", "bibi", x0, y, .9), ("luna", "luna", x1, y, 1.0), ("bo", "bo", x2, y, .9)]
STAGES = {
    "mroom": trio(600, 960, 1330, 965), "mhill": trio(470, 820, 1170, 975), "mcloud": trio(560, 940, 1310, 985),
    "mbed": [("bibi", "bibi", 590, 850, .95), ("luna", "luna_bed", 960, 785, 1.0), ("bo", "bo", 1330, 850, .95)],
    "msea": [("oona", "m_otter", 960, 800, 1.1)],
    "mcave": [("dot", "m_bat", 1010, 204, 1.25), ("pim", "m_bat", 680, 196, .9), ("lil", "m_bat", 1330, 200, .85)],
    "mlagoon": [("rosa", "m_flam", 900, 935, .95)],
    **MOON_INTRO_STAGES,
}
K = Kit(STAGES); C = K.C; W = kit.W
ALL = ["luna", "bibi", "bo"]; B = 60 / 72

# ---- slow movement only
ROCK = lambda who, deg=2.4, at="b:0", beats=2, part="", o="0 0": ("fromto", at, "#{p}" + who + part, {"rotation": -deg, "svgOrigin": o}, {"rotation": deg, "duration": round(beats * B, 3), "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, f"{who} rocks")
DANCE = lambda *who, deg=2.2: [ROCK(w, deg * (1 if k % 2 else -1)) for k, w in enumerate(who)]
TW = lambda k, at: ("fromto", at, "#{p}tw%d" % k, {"opacity": .62, "scale": 1, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1.5, "duration": .9, "ease": "sine.out"}, "a star lights up")
LIGHT = lambda ks, at=0.6, step=1.3: [TW(k, at + step * n) for n, k in enumerate(ks)]
WAVES = lambda n=6: [("fromto", 0, "#{p}w%d" % k, {"x": -22 if k % 2 else 22}, {"x": 22 if k % 2 else -22, "duration": 2.2, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}) for k in range(n)]
FLY = lambda: [("fromto", 0, "#{p}ff%d" % k, {"y": 0, "opacity": .35}, {"y": -34 if k % 2 else 26, "opacity": 1, "duration": 1.7, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}) for k in range(5)]
DIM = lambda at, to=.25, d=2.5, w="lamp": ("to", at, "#{p}" + w, {"opacity": to, "duration": d, "ease": "sine.inOut"}, "the lamp dims")
LAMP = lambda who="luna": ("fromto", 0, "#{p}%s-glow" % who, {"opacity": .7}, {"opacity": 1, "duration": 1.6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"})
CAPS = lambda who="luna": ("fromto", 0, "#{p}%s-cap" % who, {"rotation": -3, "svgOrigin": "84 -404"}, {"rotation": 6, "duration": 1.67, "yoyo": True, "repeat": 9, "ease": "sine.inOut"})
ZZ = lambda x, y, s=.7: prop("zz", M.zzz, x, y, s)
ZF = [("fromto", .5 + .5 * k, "#{p}zz-z%d" % k, {"opacity": 0, "y": 24}, {"opacity": .95, "y": -8, "duration": 1.3, "ease": "sine.out"}, "a soft z") for k in range(3)]
Q = lambda: prop("quilt", M.quilt, 960, 690, 1.0)
SLEEP = lambda *who: [("asleep", 0, w) for w in who]
HOOK = "How do animals sleep? Let's sing it softly, you and me."
WIDE = (960, 585, 1760); HILL = (960, 560, 1800); BED = (960, 560, 1720)


def G(place, cam, line, who="luna", also=(), words=(), fx=(), **kw):
    """One sung line; every shot comes in on a soft cross-fade."""
    kw.setdefault("trans", "fade"); return S(place, cam, song=line, who=who, also=also, words=words, fx=list(fx), **kw)


EP = {"id": "ms_ep01", "kind": "song", "nest": True, "beat": True, "wm": "brand/moon", "soft": True, "voice": "af_bella", "speed": 0.78, "gap": 0.5, "music_gain": 0.5, "lead_in": 0.3, "tail": 2.0,
      "css": ".w{-webkit-text-stroke:11px #2a2160;letter-spacing:.02em}.w.sun{color:#ffe38a}.cap{font-size:56px;-webkit-text-stroke:10px #2a2160}#root{background:#1b1747}",
      "cast": {"luna": {"voice": "af_bella", "speed": .78, "gain": .85}},
      "song": {"audio": "songs/ms_ep01.mp3", "timing": "songs/ms_ep01_timing.json", "after": .9},
      "title": "How Do Animals Sleep? Calm Lullaby! Sing With Luna", "thumb_text": "UPSIDE DOWN!", "series": "Sing With Luna",
      "description": ("How do animals sleep? Cuddle up with Luna the sleepy owl for a slow, quiet lullaby. A sea otter floats on her back, wrapped in seaweed. When morning comes, a little bat "
                      "sleeps upside down. A pink flamingo sleeps standing on one leg. Then we breathe in slow, breathe out low, and everybody is cozy in bed with Luna, the bunny and the bear. "
                      "A calm bedtime song for ages 2-7.\n\n"
                      "Moonbeam Bedtime makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-7. Every fact is checked against trusted sources and every "
                      "script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (sea otter); The Children's Museum of Indianapolis and National Geographic (bats); Smithsonian's National Zoo (flamingos)."),
      "tags": ["lullaby for kids", "bedtime song", "how do animals sleep", "calm lullaby", "sleep song for toddlers", "animal lullaby", "sea otter", "bat", "flamingo", "wind down song",
               "Sing With Luna", "Luna the sleepy owl", "Moonbeam Bedtime"]}

SONG_SHOTS = [
    # ---------------- chorus 1: the bedroom, then the hill
    G("mroom", WIDE, "How do the animals go to sleep?", also=ALL, tag="chorus 1 a", cam2=(960, 600, 1640), fx=DANCE(*ALL) + [CAPS(), LAMP()] + LIGHT((0, 3), .8)),
    G("mroom", (610, 720, 900), "Soft and slow, not a peep.", also=ALL, tag="chorus 1 b", cam2=(620, 715, 840), hide=["luna", "bo"], words=[("w:Soft", "soft...", .76, .3, .8), ("w:slow,", "slow...", .8, .46, .8)], fx=DANCE("bibi")),
    G("mroom", C("mroom", "luna", "head", 960, 0, 10), "Close your eyes and you will see,", tag="chorus 1 c", cam2=C("mroom", "luna", "head", 860, 0, 10), hide=["bibi", "bo"], fx=DANCE("luna", deg=1.6) + [CAPS(), LAMP(), ("drowse", "w:eyes", "luna")]),
    G("mhill", HILL, "Sleepy friends, sleep with me.", also=ALL, tag="chorus 1 d", cam2=(970, 560, 1680), fx=DANCE(*ALL) + FLY() + [CAPS(), LAMP()] + LIGHT((2, 5, 1), .5, 1.1)),
    # ---------------- verse 1: the otter
    G("msea", (1000, 560, 1800), "The otter floats upon the sea,", tag="otter on the sea", cam2=(990, 590, 1640), words=[("w:otter", "sea otter", .3, .3, .85, "sun")], fx=[ROCK("oona"), *WAVES(), *LIGHT((3, 4), 1.2)]),
    G("msea", C("msea", "oona", "all", 1250, -10, -60), "On her back, as calm can be.", tag="on her back", cam2=C("msea", "oona", "all", 1180, -40, -50), words=[("w:back,", "on her back", .6, .2, .8)], fx=[ROCK("oona", 3), *WAVES()]),
    G("msea", (1080, 780, 860), "Wrapped in seaweed, snug and light,", tag="wrapped in seaweed", cam2=(1060, 770, 800), words=[("w:seaweed,", "seaweed", .72, .2, .8, "sun")],
      fx=[ROCK("oona", 2), *WAVES(), ("fromto", "w:seaweed,", "#{p}oona-kelp", {"y": 0}, {"y": -7, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the kelp moves")]),
    G("msea", (900, 640, 1400), "Rocking, rocking, sleep so tight.", tag="otter asleep", cam2=(920, 610, 1560), props=[ZZ(620, 590, .7)], fx=[ROCK("oona", 3.4), *WAVES(), ("drowse", "w:Rocking,:2", "oona"), *ZF]),
    # ---------------- verse 2: the bats, in the morning
    G("mcave", (1000, 520, 1800), "When morning comes, the little bat", tag="morning in the cave", cam2=(1000, 500, 1660), words=[("w:morning", "good morning", .53, .69, .8, "sun")], fx=[ROCK(w, 2.5, beats=2, part="-swing") for w in ("dot", "pim", "lil")]),
    G("mcave", C("mcave", "dot", "all", 1180, 0, 40), "Hangs upside down and sleeps like that.", tag="upside down", cam2=C("mcave", "dot", "all", 1090, 0, 45), hide=["pim", "lil"], words=[("w:upside", "upside down", .22, .52, .72, "sun")], fx=[ROCK("dot", 3, part="-swing"), ("drowse", "w:sleeps", "dot")]),
    G("mcave", (1010, 270, 620), "Holding on with tiny feet,", tag="tiny feet", cam2=(1010, 275, 560), hide=["pim", "lil"], words=[("w:tiny", "tiny feet", .5, .12, .8)], fx=SLEEP("dot") + [ROCK("dot", 1.6, part="-swing")]),
    G("mcave", (1000, 470, 1450), "Hush now, hush now, dream so sweet.", tag="bats asleep", cam2=(1000, 490, 1600), fx=SLEEP("dot", "pim", "lil") + [ROCK(w, 2.5, part="-swing") for w in ("dot", "pim", "lil")] + ZF, props=[ZZ(1130, 560, .6)]),
    # ---------------- chorus 2: the hill
    G("mhill", (880, 640, 1500), "How do the animals go to sleep?", also=ALL, tag="chorus 2 a", cam2=(890, 620, 1620), fx=DANCE(*ALL) + FLY() + [CAPS(), LAMP()] + LIGHT((0, 1, 5), .6, 1.4)),
    G("mhill", (1180, 740, 900), "Soft and slow, not a peep.", also=ALL, tag="chorus 2 b", cam2=(1180, 735, 830), hide=["luna", "bibi"], words=[("w:Soft", "soft...", .2, .36, .8), ("w:slow,", "slow...", .2, .52, .8)], fx=DANCE("bo") + FLY() + [("drowse", "b:5", "bo")] + LIGHT((5, 1), 3.4, 1.4)),
    # ---------------- verse 3: the flamingo
    G("mlagoon", (960, 560, 1800), "Pink flamingo, oh so pink,", tag="flamingo", cam2=(950, 570, 1660), words=[("w:flamingo,", "flamingo", .3, .3, .85, "sun")], fx=[ROCK("rosa", 1.6, part="-neck", o="70 -360"), *WAVES(5), *LIGHT((1, 3), 1.2)]),
    G("mlagoon", C("mlagoon", "rosa", "head", 800, 40, 60), "Shuts her eyes, a sleepy blink.", tag="a sleepy blink", cam2=C("mlagoon", "rosa", "head", 720, 30, 50), fx=[ROCK("rosa", 1.4, part="-neck", o="70 -360"), ("drowse", "w:sleepy", "rosa")]),
    G("mlagoon", (930, 760, 980), "On one leg she stands to sleep,", tag="one leg up", cam2=(930, 740, 1060), words=[("w:one", "one leg", .78, .5, .85, "sun")], props=[prop("rip", A.ripple, 900, 930, .8)],
      fx=SLEEP("rosa") + [("to", "w:one", "#{p}rosa-leg2", {"opacity": 0, "duration": .5}, "one leg goes up"), ("fromto", "w:one", "#{p}rosa-tuck", {"opacity": 0}, {"opacity": 1, "duration": .5}), *WAVES(5),
                          ("fromto", .2, "#{p}rip", {"scale": .7, "svgOrigin": "0 0", "opacity": .9}, {"scale": 1.5, "opacity": .1, "duration": 2.4, "repeat": 3, "ease": "sine.out"})]),
    G("mlagoon", (930, 600, 1500), "Quiet water, still and deep.", tag="flamingo asleep", cam2=(940, 580, 1640), actors=[("rosa", "m_flam_zz", 900, 935, .95)], props=[ZZ(1030, 430, .6)], fx=SLEEP("rosa") + WAVES(5) + ZF + LIGHT((4,), 1.5)),
    # ---------------- bridge: breathe
    G("mcloud", (950, 640, 1560), "Breathe in slow. (Breathe in slow.)", also=ALL, tag="breathe in", cam2=(950, 620, 1440), words=[("w:in", "in...", .5, .18, .95)],
      fx=[("to", "w:Breathe", "#{p}%s%s" % (w, q), {"scaleY": 1.07, "scaleX": 1.04, "svgOrigin": "0 0", "duration": 2.4, "ease": "sine.inOut"}, "everyone breathes in") for w, q in (("luna", "-body"), ("bibi", "_w > g"), ("bo", "_w > g"))] + [CAPS(), LAMP(), ("fromto", "w:Breathe", "#{p}moon", {"scale": .9, "transformOrigin": "50% 50%"}, {"scale": 1.25, "duration": 2.6, "ease": "sine.inOut"})]),
    G("mcloud", (950, 620, 1440), "Breathe out low. (Breathe out low.)", also=ALL, tag="breathe out", cam2=(950, 640, 1560), words=[("w:out", "out...", .68, .24, .95)],
      fx=[("fromto", 0, "#{p}luna-body", {"scaleY": 1.07, "scaleX": 1.04, "svgOrigin": "0 0"}, {"scaleY": .98, "scaleX": 1.0, "duration": 3.2, "ease": "sine.inOut"}, "everyone breathes out"), CAPS(), LAMP(), *LIGHT((0, 2, 3), .8, 1.1)]),
    G("mbed", C("mbed", "bibi", "head", 980, 60, 20), "Rest your head. (Rest your head.)", tag="rest your head", cam2=C("mbed", "bibi", "head", 900, 40, 20), props=[Q()], hide=["bo", "luna"], words=[("w:Rest", "rest your head", .76, .2, .62)], fx=[("to", "w:Rest", "#{p}bibi-neck", {"rotation": 7, "svgOrigin": "0 -190", "duration": 1.6, "ease": "sine.inOut"}, "Bibi rests her head")]),
    G("mbed", BED, "Cozy in your little bed.", also=ALL, tag="cozy bed", cam2=(960, 570, 1600), props=[Q()], fx=DANCE(*ALL, deg=1.2) + [CAPS()] + LIGHT((0, 1), .7)),
    # ---------------- the last chorus, softer: everybody falls asleep
    G("mbed", (1150, 600, 1180), "How do you go to sleep at night?", also=["bo"], tag="chorus 3 a", cam2=(1150, 600, 1100), props=[Q()], hide=["bibi"], fx=DANCE("luna", "bo", deg=1.2) + [CAPS(), ("to", "b:1", "#{p}bo-neck", {"rotation": -7, "svgOrigin": "0 -190", "duration": 1.8, "ease": "sine.inOut"}, "Bo rests his head")]),
    G("mbed", (960, 640, 1500), "Cuddled up and tucked in tight.", tag="chorus 3 b", cam2=(960, 650, 1400), props=[Q()], fx=[CAPS(), ("fromto", "w:tucked", "#{p}quilt", {"y": 0}, {"y": -16, "duration": 1.4, "ease": "sine.inOut"}, "the quilt comes up"), ("drowse", "w:tight.", "bo"), DIM(.5, .7)]),
    G("mbed", C("mbed", "luna", "head", 1000, 0, 20), "Close your eyes and you will see,", tag="chorus 3 c", cam2=C("mbed", "luna", "head", 900, 0, 20), props=[Q()], hide=["bibi", "bo"], fx=[CAPS(), ("drowse", "w:eyes", "luna")]),
    G("mhill", (760, 560, 1300), "Sleepy friends, sleep with me.", who="", tag="the little house", cam2=(640, 620, 1040), hide=ALL, fx=FLY() + LIGHT((0, 1, 4), .5, 1.1)),
    G("mbed", BED, "Goodnight, goodnight, sleep with me.", tag="all asleep", cam2=(960, 570, 1580), props=[Q(), ZZ(660, 420, .6)], fx=SLEEP("bibi", "bo") + [CAPS(), DIM(.4, .3, 4.0)] + LIGHT((0, 1, 2, 3), 2.6, 2.2) + ZF),
]
BREAKS = {}      # breaks with no singing of the chosen take: {index in SONG_SHOTS: shot put before it}

SHOTS = [
    S("mroom", (1060, 640, 1500), HOOK, who="luna", q=True, tag="hook", cam2=(1040, 650, 1400), hide=["bibi", "bo"], props=[prop("card", M.card, 1470, 440, .78)],
      fx=[CAPS(), LAMP(), ("to", "b:1", "#{p}luna", {"rotation": 3, "svgOrigin": "0 0", "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Luna leans"), TW(0, 1.2), TW(3, 2.6)]),
    *moon_intro_shots(),      # the opening screen
    *SONG_SHOTS,
    S("mbed", C("mbed", "luna", "head", 1000, 0, 0), MOON_SUBSCRIBE_LINE, who="luna", tag="goodnight", trans="fade", cam2=C("mbed", "luna", "head", 1180, 0, 10), pause=1.2, props=[Q()],
      fx=SLEEP("bibi", "bo") + [CAPS(), ("drowse", "end+0.5", "luna"), DIM(1.0, .2, 6.0), *LIGHT((0, 1, 2), 1.5, 2.2)]),
    *moon_intro_shots(closing=True),      # the closing screen: everybody asleep
]
SHORTS = []
THUMBS = {"ms_ep01": {"place": "mcave", "cam": (1010, 530, 1290), "actors": [("m_bat", 1240, 200, 1.72, False, 'document.querySelectorAll("#P-eyeL-lid,#P-eyeR-lid").forEach(e=>e.setAttribute("opacity",1));')],
                      "props": [(M.zzz, 1480, 760, .8)], "words": [("UPSIDE", 600, 540, 215, "sun", -4), ("DOWN!", 620, 755, 215, "", -4)]}}
