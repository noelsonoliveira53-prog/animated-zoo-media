"""fs_ep01 - Fruity Friends, Sing With Pip and Kiko: "How Do You Brush Your Teeth?" The FIRST 2D song of the channel (owner, Jan 1 2027: "Create agents for
each one of those these should follow the same as animated zoo byut each should generate one song video a day in 2D carton and upload to their respective
channels"). How: docs/KIDS_SONGS_RUN.md. Cast and places: art_fruity.py; this song's props: art_fs_ep01.py.

FACTS, read at the source on Jan 1 2027, about 7:05 PM ET (the page reader's answers; where it gave no quote it is marked as its summary; for [AAP] and
[CDC] it said it returned its stored copies, of Jan 1 2027 and Dec 28 2026):
 [AAP] American Academy of Pediatrics, HealthyChildren.org, Toothbrushing Tips for Young Children (summary): brush twice a day, usually after breakfast and
       before bedtime; for 2 minutes; gentle circles; all sides of the teeth; spit out the toothpaste; a smear the size of a grain of rice under age 3, a
       pea-sized amount from 3 to 6; an adult puts the toothpaste on the brush; children need help until about 8.
 [NHS] NHS, Taking care of children's teeth: "Brush your child's teeth using small, circular movements."; "Brush teeth twice daily for about 2 minutes with
       fluoride toothpaste."; "gently brush their gums and behind their teeth"; "Spit out after brushing and don't rinse".
 [HS]  Head Start, Brushing Your Child's Teeth: "Gently brush your child's teeth using small circles."; "Brush all surfaces of the teeth, including the
       insides and outsides."; "For children ages 3 to 6, use a pea-sized amount of fluoride toothpaste."
 [CDC] CDC, Oral Health Tips for Children: "Make sure they use a pea-sized amount of toothpaste and always spit it out rather than swallow."
 Sung: little circles [NHS, HS, AAP]; after breakfast and at night, two times [AAP, NHS]; a grown-up puts on a tiny dot [AAP]; front and back, outside and
 inside [HS, AAP, NHS]; two minutes [AAP, NHS]; spit it out [NHS, CDC, AAP].
 NOT sung: what happens to teeth that are not brushed, cavities, the dentist (no fear, no health promises); the exact size (it differs by age: "tiny").
 Nobody rinses in the picture (NHS, AAP: do not rinse): the tap only runs in the sink."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_fruity as F, art_fs_ep01 as A
from art_fruity import ARM, WAVE, BRUSH, GRIN, LEAP, HOLD
import kit
from kit import prop, S
from intro_fruity import FRUITY_INTRO_STAGES, fruity_intro_shots, FRUITY_SUBSCRIBE_LINE

Y = 840
ROW = [("nana", "nana", 300, Y, .78), ("pip", "pip", 720, Y, .82), ("kiko", "kiko", 1140, Y, .78), ("grandma", "grandma", 1580, Y, .8)]
STAGES = {"f_market": ROW, "f_market_eve": ROW, "f_garden": ROW,
          "f_kitchen": [("pip", "pip", 740, Y + 20, .86), ("nana", "nana", 1170, Y + 20, .84)],
          "f_bath": [("grandma", "grandma", 620, Y, .84), ("pip", "pip", 1120, Y, .84)],
          "f_bath_eve": [("kiko", "kiko", 820, Y, .84)], "f_smile": [], **FRUITY_INTRO_STAGES}
GW = (960, 540, 1920); GL = (510, 643, 1250); GR = (1360, 643, 1250); DUO = (930, 655, 1170)
ALL = ["pip", "kiko", "nana", "grandma"]; LW = dict(who="pip", also=["kiko", "nana", "grandma"])
B = lambda at, amp=26, *who: [("bounce", at, w, amp + 4 * (k % 2)) for k, w in enumerate(who)]
SPIN = lambda at, name, d=4.2, deg=360: ("to", at, "#{p}" + name, {"rotation": deg, "svgOrigin": "0 0", "duration": d, "ease": "none"}, "")


def RUB(at, name, d=.25, n=24, ax=46, ay=26, dx=0):
    """A big brush goes round in small circles where it is."""
    return [("fromto", at, "#{p}" + name, {"x": -ax + dx}, {"x": ax + dx, "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the brush goes round"),
            ("fromto", at, "#{p}" + name + "b", {"y": -ay}, {"y": ay, "duration": d, "delay": d / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]


def G(place, cam, line, who="pip", also=(), words=(), fx=(), **kw): return S(place, cam, song=line, who=who, also=also, words=words, fx=list(fx), **kw)


def chorus(place, l3, tag, w4="BRUSH WITH US!", swap=False):
    """The chorus: everybody (wide), two friends brushing, two friends with the circle, Pip and Kiko."""
    a, b = (GR, ["nana", "pip"], ["kiko", "grandma"]), (GL, ["kiko", "grandma"], ["nana", "pip"])
    if not swap: a, b = b, a
    return [
        G(place, GW, "How do you brush your teeth? How do you brush your teeth?", **LW, tag=tag + " 1", cam2=kit.W(GW, 1.04), words=[("w:How:1", "HOW DO YOU BRUSH?", .52, .17, .85, "sun")],
          fx=B("b:0", 26, *ALL) + HOLD("w:How:2", "pip") + HOLD("w:How:2", "kiko")),
        G(place, a[0], "Top ones and the ones beneath, brush, brush, brush your teeth!", **LW, tag=tag + " 2", hide=a[1], cam2=kit.W(a[0], 1.03),
          words=[("w:brush,:1", "BRUSH!", .29, .09, .66, "sun"), ("w:brush,:2", "BRUSH!", .5, .07, .66, "sun"), ("w:brush:1", "BRUSH!", .71, .09, .66, "sun")], fx=[x for w in a[2] for x in BRUSH("b:0", w)] + B("b:0", 16, *a[2])),
        G(place, b[0], l3, **LW, tag=tag + " 3", hide=b[1], cam2=kit.W(b[0], 1.03), props=[prop("ring", A.ring, (500 if b[0] is GL else 1388), 420, .6, True)],
          fx=[("show", "b:0", "ring", None, False), SPIN("b:0", "ring", 4)] + [x for w in b[2] for x in BRUSH("b:0", w)] + B("b:0", 16, *b[2])),
        G(place, DUO, "Brush your teeth with Pip and Kiko!", who="pip", also=["kiko"], tag=tag + " 4", hide=["nana", "grandma"], cam2=kit.W(DUO, 1.05),
          words=[("w:Pip", "PIP!", .17, .13, .9, "sun"), ("w:Kiko!", "KIKO!", .87, .13, .85, "sun")], fx=B("b:0", 24, "pip", "kiko") + [LEAP("pip", "w:Pip", 60), LEAP("kiko", "w:Kiko!", 60), ARM("w:Pip", "pip", "l", 130), ARM("w:Kiko!", "kiko", "r", 130)]),
    ]


DESC = ("How do you brush your teeth? Sing along with Pip the strawberry and Kiko the broccoli! After breakfast Grandma Pear puts a tiny dot of toothpaste on the brush, and off "
        "they go: little circles on the front teeth and the back teeth, outside and inside, for two whole minutes, and then spit it out. At night, when the moon is up, they brush "
        "again. A happy toothbrushing song for ages 2-6 to sing at the sink, with a grown-up to help.\n\n"
        "Fruity Friends makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. Every fact is checked against trusted sources and "
        "every script is reviewed for kid safety before publishing.\n\nWHERE THE FACTS COME FROM\nAmerican Academy of Pediatrics, HealthyChildren.org (toothbrushing tips for young "
        "children); NHS (taking care of children's teeth); Head Start (brushing your child's teeth); CDC (oral health tips for children).")
EP = {"id": "fs_ep01", "kind": "song", "nest": True, "beat": True, "wm": "brand/fruity", "voice": "af_bella", "speed": .95, "gap": .3, "lead_in": .25, "tail": 0.0,
      "cast": {"pip": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08}, "kiko": {"voice": "am_puck", "speed": .95, "pitch": 4, "formant": 1.12}},
      "song": {"audio": "songs/fs_ep01.mp3", "timing": "songs/fs_ep01_timing.json"}, "title": "How Do You Brush Your Teeth? Sing With Pip and Kiko", "thumb_text": "SO SHINY!", "series": "Sing With Pip and Kiko",
      "description": DESC, "tags": ["brush your teeth song", "toothbrushing song for kids", "brushing teeth song", "two minute brushing", "healthy habits for kids", "kids songs", "sing along", "toddler songs",
                                    "preschool songs", "bath time routine", "Sing With Pip and Kiko", "Fruity Friends"]}

SONG_SHOTS = [
    *chorus("f_market", "Little circles, here we go,", "chorus 1"),
    # ---- verse 1: after breakfast
    G("f_kitchen", (955, 520, 1600), "Breakfast's done, the sun is bright,", also=["nana"], tag="breakfast is done", props=[prop("table", A.table, 955, 850, .92)], cam2=(955, 515, 1540),
      words=[("w:sun", "GOOD MORNING!", .185, .41, .44, "sun")], fx=B("b:0", 18, "pip", "nana") + [ARM("w:Breakfast's", "pip", "l", 120), ARM("w:sun", "nana", "r", 130)]),
    G("f_bath", (1120, 655, 1150), "Pip will brush to start it right!", tag="Pip has the brush", hide=["grandma"], cam2=(1120, 650, 1080), words=[("w:brush", "MY BRUSH!", .23, .33, .62, "pill")], fx=B("b:0", 22, "pip") + HOLD("w:brush", "pip")),
    G("f_bath", (880, 640, 1280), "Grandma puts a tiny dot,", who="grandma", tag="Grandma has the toothpaste", cam2=(880, 645, 1220), words=[("w:Grandma", "GRANDMA PEAR!", .68, .085, .55, "sun")],
      fx=[*HOLD(0, "pip"), ("to", 0, "#{p}grandma-tube", {"opacity": 1, "duration": .01}, ""), ("to", "w:puts", "#{p}grandma-body", {"rotation": 4, "svgOrigin": "0 0", "duration": .4}, "Grandma leans over"), *B("b:0", 12, "grandma")]),
    G("f_bath", (1000, 420, 1000), "Just a little, not a lot!", who="grandma", tag="a tiny dot", actors=[], cam2=(1000, 420, 950),
      props=[prop("bb", A.bigbrush(), 900, 520, 2.1), prop("dot", A.dot, 905, 448, 1.6, True), prop("tb", A.tubehand, 905, 330, 1.5)],
      words=[("w:not", "JUST A DOT!", .74, .4, .8, "pill")], fx=[("to", "b:0", "#{p}tb_w", {"y": "+=46", "duration": .35, "ease": "power2.out"}, "the tube comes down"), ("show", "w:little,", "dot", None, False), ("to", "w:not", "#{p}tb_w", {"y": "-=110", "duration": .4, "ease": "power2.inOut"}, "the tube goes up")]),
    *chorus("f_garden", "Little circles, here we go,", "chorus 2", swap=True),
    "BREAK1",
    # ---- verse 2: every tooth
    G("f_smile", (960, 540, 1700), "Brush the front ones, nice and slow,", tag="the front teeth", cam2=(960, 535, 1580), props=[prop("bb", A.bigbrush(), 900, 530, 2.0)], words=[("w:front", "FRONT!", .5, .13, 1.0, "sun")], fx=RUB("b:0", "bb", d=.33, n=16, ax=90)),
    G("f_smile", (1260, 540, 1300), "Brush the back ones in a row!", tag="the back teeth", cam2=(1290, 530, 1200), props=[prop("bb", A.bigbrush(), 1450, 500, 2.0)], words=[("w:back", "BACK!", .4, .12, 1.1, "sun")], fx=RUB("b:0", "bb", n=16, ax=50)),
    G("f_bath", (960, 470, 1500), "Outside, inside, everyone,", who="kiko", tag="outside and inside", cam2=(960, 470, 1430), actors=[],
      props=[prop("tooth", A.tooth, 960, 500, 1.15), prop("b1", A.bigbrush("#ff9f43", 90), 700, 330, 1.35, True), prop("b2", A.bigbrush(F.AQUA, 90, True), 1220, 330, 1.35, True)],
      words=[("w:Outside,", "OUTSIDE!", .17, .16, .72, "sun"), ("w:inside,", "INSIDE!", .84, .16, .72, "sun")],
      fx=[("show", "w:Outside,", "b1", None, False), *[("fromto", "w:Outside,", "#{p}b1", {"y": -40}, {"y": 50, "duration": .22, "yoyo": True, "repeat": 14, "ease": "sine.inOut"}, "the brush goes outside")],
          ("show", "w:inside,", "b2", None, False), *[("fromto", "w:inside,", "#{p}b2", {"y": -40}, {"y": 50, "duration": .22, "yoyo": True, "repeat": 10, "ease": "sine.inOut"}, "the brush goes inside")]]),
    G("f_bath", (960, 610, 1440), "Two whole minutes, then we're done!", also=["kiko"], tag="two minutes", cam2=(960, 605, 1370), actors=[("pip", "pip", 600, Y, .84), ("kiko", "kiko", 1290, Y, .8)], props=[prop("tm", A.timer, 960, 470, 1.0)],
      words=[("w:minutes,", "2 MINUTES!", .5, .11, .78, "sun")], fx=[*BRUSH("b:0", "pip"), *BRUSH("b:0", "kiko"), ("to", "b:0", "#{p}tm-sec", {"rotation": 720, "svgOrigin": "0 0", "duration": 2.4, "ease": "none"}, "the timer runs")]),
    "BREAK2",
    # ---- bridge
    G("f_kitchen", (1170, 640, 950), "Open wide! (Open wide!)", who="nana", tag="open wide", hide=["pip"], cam2=(1170, 645, 880), words=[("w:(Open", "OPEN WIDE!", .24, .17, .7, "sun")], fx=[GRIN("w:wide!", "nana"), ARM("w:(Open", "nana", "l", 120), ARM("w:(Open", "nana", "r", 120), *B("b:0", 14, "nana")]),
    G("f_garden", (1140, 620, 1100), "Round and round! (Round and round!)", who="kiko", tag="round and round", hide=["nana", "pip", "grandma"], cam2=(1140, 620, 1020), props=[prop("ring", A.ring, 850, 560, .85)],
      words=[("w:(Round", "ROUND!", .82, .2, .7, "sun")], fx=[*BRUSH("b:0", "kiko"), SPIN("b:0", "ring", 4, 540), *B("b:0", 14, "kiko")]),
    "BREAK3",
    G("f_bath", (1010, 660, 1200), "Spit it out! (Spit it out!)", tag="spit it out", cam2=(1010, 665, 1130), actors=[("pip", "pip", 880, Y, .84)], props=[prop("dr", A.drops, 1005, 640, 1.0, True), prop("sink", A.sink, 1080, 740, .95)],
      words=[("w:(Spit", "INTO THE SINK!", .76, .2, .62, "pill")],
      fx=[("to", "w:Spit", "#{p}pip-body", {"rotation": 11, "svgOrigin": "0 0", "duration": .3, "ease": "back.out(1.6)"}, "Pip leans over the sink"), ("to", "w:Spit", "#{p}sink-water", {"opacity": 1, "duration": .1}, ""),
          ("fromto", "w:out!", "#{p}dr_w", {"opacity": 1, "x": 990, "y": 650}, {"x": 1040, "y": 735, "opacity": 0, "duration": .45, "ease": "power1.in"}, "into the sink"), ("fromto", "w:out!)", "#{p}dr", {"x": 0}, {"x": 1, "duration": .1}, "")]),
    G("f_garden", (930, 590, 1700), "Show your smile, a great big smile!", **LW, tag="show your smile", cam2=kit.W((930, 590, 1620), 1.05), props=[prop("s1", A.sparkle, 560, 500, .8, True), prop("s2", A.sparkle, 1290, 490, .8, True)],
      words=[("w:great", "BIG SMILE!", .5, .13, .9, "sun")], fx=[GRIN("w:smile,", w) for w in ALL] + [("show", "w:great", "s1", None, False), ("show", "w:big", "s2", None, False)] + [ARM("w:great", w, s_, 130) for w in ALL for s_ in "lr"] + B("b:0", 22, *ALL)),
    # ---- verse 3: at night
    G("f_bath_eve", (850, 530, 1780), "Moon is up, the stars are too,", who="kiko", tag="the moon is up", cam2=(830, 525, 1700), words=[("w:stars", "NIGHTTIME!", .78, .17, .66, "sun")], fx=[*B("b:0", 14, "kiko"), ARM("w:Moon", "kiko", "l", 130)]),
    G("f_bath_eve", (820, 640, 1080), "Kiko brushes, so can you!", who="kiko", tag="Kiko brushes", cam2=(820, 640, 1010), words=[("w:you!", "YOU TOO!", .22, .28, .78, "pill")], fx=[*BRUSH("b:0", "kiko"), *B("b:0", 14, "kiko")]),
    G("f_bath_eve", (960, 590, 1600), "Day and night, we brush two times,", also=["kiko"], tag="two times a day", cam2=(960, 590, 1530), actors=[("pip", "pip", 640, Y, .84), ("kiko", "kiko", 1290, Y, .8)],
      props=[prop("day", A.badge(False), 810, 330, .9, True), prop("night", A.badge(True), 1040, 330, .9, True)], words=[("w:two", "2 TIMES!", .505, .58, .62, "pill")],
      fx=[("show", "w:Day", "day", None, False), ("show", "w:night,", "night", None, False), *HOLD("b:0", "pip"), *HOLD("b:0", "kiko"), *B("b:0", 20, "pip", "kiko")]),
    G("f_smile", (960, 540, 1700), "Look at how that big smile shines!", tag="the smile shines", cam2=(960, 540, 1560), props=[prop("s1", A.sparkle, 560, 440, 1.5, True), prop("s2", A.sparkle, 1330, 450, 1.5, True), prop("s3", A.sparkle, 1010, 690, 1.3, True)],
      words=[("w:shines!", "SO SHINY!", .5, .12, 1.0, "sun")], fx=[("show", "w:how", "s1", None, False), ("show", "w:big", "s2", None, False), ("show", "w:smile", "s3", None, False)]),
    "BREAK4",
    *chorus("f_market_eve", "You can do it, now you know,", "chorus 3"),
    "BREAK5",
    G("f_market_eve", GW, "Brush, brush, brush, hooray for you!", **LW, tag="hooray", cam2=kit.W(GW, 1.04), words=[("w:hooray", "HOORAY!", .5, .17, 1.2, "sun")],
      fx=[x for w in ALL for x in HOLD("b:0", w)] + [LEAP(w, "w:hooray", 70, 2) for w in ALL] + [GRIN("w:hooray", w) for w in ALL]),
    "BREAK6",
]
def dance(place, tag, word, n=1, view=GW):
    """A break with no singing: everybody dances, a second view when it is long."""
    out = [S(place, view, song="~", tag=tag + " 1", cam2=kit.W(view, 1.04), words=[("b:0", word, .52, .17, 1.1, "sun")],
             fx=B("b:0", 34, *ALL) + [("sway", "b:0", w, 5) for w in ALL] + [ARM(f"b:{k}", w, "l" if k % 2 else "r", 135) for k, w in enumerate(ALL)])]
    if n > 1:
        out.append(S(place, GL, song="~", tag=tag + " 2", hide=["kiko", "grandma"], cam2=kit.W(GL, 1.03), fx=B("b:0", 32, "nana", "pip") + [LEAP("nana", "b:2", 70), LEAP("pip", "b:3", 70), ARM("b:0", "pip", "l", 135), ARM("b:1", "nana", "r", 135)]))
        out.append(S(place, GR, song="~", tag=tag + " 3", hide=["nana", "pip"], cam2=kit.W(GR, 1.03), fx=B("b:0", 32, "kiko", "grandma") + [LEAP("kiko", "b:2", 70), LEAP("grandma", "b:3", 60), ARM("b:0", "kiko", "r", 135), ARM("b:1", "grandma", "l", 135)]))
    return out


BREAKS = {"BREAK6": dance("f_market_eve", "dance", "DANCE!", 3)}
SHOTS = [
    S("f_market", (930, 560, 1560), "How do you brush your teeth? Sing with Pip and Kiko!", who="pip", q=True, tag="hook", hide=["nana", "grandma"], cam2=(930, 560, 1480), props=[prop("card", A.namecard, 930, 255, .8)],
      fx=[*BRUSH(0, "kiko", n=30), *HOLD("w:brush", "pip"), ("hop", "w:Sing", "pip")]),
    *fruity_intro_shots(),
    *[x for s in SONG_SHOTS for x in (BREAKS.get(s, []) if isinstance(s, str) else [s])],
    S("f_bath_eve", (930, 610, 1400), "Two minutes in the morning. Two minutes at night.", who="pip", tag="two times two minutes", cam2=(930, 615, 1320), actors=[("pip", "pip", 640, Y, .84), ("kiko", "kiko", 1220, Y, .8)],
      props=[prop("day", A.badge(False), 775, 340, .8, True), prop("night", A.badge(True), 985, 340, .8, True)],
      fx=[("show", "w:morning.", "day"), ("show", "w:night.", "night"), GRIN("w:night.", "kiko"), ("hop", "w:night.", "kiko")]),
    S("f_market_eve", GW, FRUITY_SUBSCRIBE_LINE, who="pip", tag="goodbye", cam2=(945, 575, 1690), words=[("w:Thank", "THANK YOU!", .31, .22, .8, "sun"), ("w:See", "SEE YOU!", .63, .22, .7, "pill")],
      fx=[("hop", "w:friends!", "pip"), *WAVE("w:Thank", "kiko", "r", n=3), *WAVE("w:like", "nana", "l", n=4), LEAP("grandma", "w:Fruity", 50, 2), ARM("w:subscribe.", "grandma", "l", 130), ARM("w:subscribe.", "grandma", "r", 130),
          *WAVE("w:See", "pip", "l", n=5), LEAP("kiko", "w:next", 50, 2), LEAP("nana", "w:time!", 50, 2)]),
    *fruity_intro_shots(),
]
SHORTS = []
THUMBS = {"fs_ep01": {"place": "f_bath", "cam": (1010, 530, 1000), "actors": [("pip", 1190, 870, 1.32, False, 'gsap.set("#P-grin,#P-ab,#P-foam",{opacity:1});gsap.set("#P-ar",{opacity:0});')],
                      "props": [(A.sparkle, 1010, 470, .7)], "words": [("SO", 430, 480, 230, "sun", -5), ("SHINY!", 480, 720, 230, "", -5)]}}
