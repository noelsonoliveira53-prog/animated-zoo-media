"""za_ep20 - Milo's Zoo Adventures: "Can Clover Jump Over the Big Puddle?" (theme title "Clover's Big Jump Over the Puddle"; cartoon adventure, the 3D
music-and-sync process: "beat"). Farm week, adventure 3: the third story with Clover the lamb.
The rain has stopped and the sun is out. Clover is hungry for the sweet clover on the far side of the field, but a big puddle lies right in the way.
She tries to walk round it (it goes on and on, all along the fence), to tiptoe through it (splash! the water is cold and her hooves get muddy; she
steps straight back out onto the grass and shakes), and to wait for it to dry (the sun dries a puddle little by little: it takes so long).
Low moment: she lies down in the grass, hungry and a little sad (never crying; Milo stays with her). Then she sees her friends Pip and Dot leaping
and running in the meadow, and has her own idea: practise little hops. On the farm track she hops a tiny puddle, then a middle one, her friends
hopping with her; back at the big puddle she counts, runs and jumps it, lands on the grass, the rhyme is said, the tune is played on instruments,
and the three lambs share the sweet clover.
Nobody is hurt, lost, crying or trapped; nobody is in danger: the puddle is a shallow rain puddle in a grassy field, Clover only steps into its edge
and straight back out, and every jump lands on soft grass. No child is asked to jump into or over water: the copy-me moves are on the spot.

FACTS, read at the source on Nov 29 2026, about 9:05 AM ET by the session's clock (each page fetched by the session's page reader, which quoted these sentences verbatim):
 [AA]  Animals Australia, "The secret lives of sheep", animalsaustralia.org/issues/secret-lives-of-sheep (heading "4. Sheep are playful")
   "Lambs love leaping, head-butting and running around with friends."
   "They'll kick their back legs in the air as if to say "let's play!""
 [S101] Sheep 101, "Clover and grass", sheep101.info/eating.html
   "Mostly sheep eat grass, legumes, forbs, and other pasture plants."   (picture caption on the page: "Clover and grass")
 [BKS] Britannica Kids (Students), "sheep", kids.britannica.com/students/article/sheep/277023
   "They eat grasses and other plants."
 [ACS] American Chemical Society, Inquiry in Action, "Lesson K 1.2 - Why Do Puddles Dry Up?" (acs.org, kindergarten lesson PDF)
   "When a puddle dries up, tiny particles of water break away from the liquid in the puddle" / "and go into the air."
   "Real puddles can get heated from the warm ground below them and also from the sun above them."
   "Point out that when the water is warmed, tiny particles of water break away from the puddle and go into the air."
 Said as facts in the film (three fact boards, questions, recap): sheep eat grass and other plants, like clover [S101, BKS]; when the sun warms a
 puddle, tiny bits of water go up into the air, and little by little the puddle dries up [ACS]; lambs love to leap, and run around with their
 friends [AA].
 NOT said as facts: how long a puddle takes to dry, how far or how high a lamb can jump, head-butting, that clover is sweeter than grass (the
 "sweet clover" is Clover's own taste in this story). The rhyme, the tune, Pip and Dot are this story.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13
import art_za_ep16 as A16
import art_za_ep18 as A18
import art_za_ep19 as A19
import art_za_ep20 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep20", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Can Clover Jump Over the Big Puddle?", "thumb_text": "HOP, HOP!",
      "series": "Milo's Zoo Adventures",
      "description": ("Can Clover jump over the big puddle? The rain has stopped, and little Clover the lamb is hungry for the sweet clover on the other "
                      "side of the field. But a big puddle is right in the way! She tries to walk round it, to tiptoe through it, and to wait for it to dry... "
                      "Then she sees her friends leaping in the meadow, and has her very own idea. A gentle farm adventure for ages 2-6 about practising "
                      "and trying again, with questions to answer, a count-along, moves to copy and a little tune.\n"
                      "Kids see that sheep eat grass and other plants like clover, that the sun dries a puddle little by little as tiny bits of water go up "
                      "into the air, and that lambs love to leap and run around with their friends.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAnimals Australia (The secret lives of sheep); Sheep 101 (Clover and grass); Britannica Kids (sheep); "
                      "American Chemical Society, Inquiry in Action (Why Do Puddles Dry Up?)."),
      "tags": ["lamb for kids", "sheep for kids", "farm animals for kids", "farm story for kids", "puddle jumping", "why do puddles dry up",
               "rainy day story for kids", "animal stories for kids", "never give up", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y, s=.52, f=False: ("clover", "lamb", x, y, s, f)
PIP = lambda x, y, s=.48, f=False: ("pip", "lamb_pip", x, y, s, f)
DOT = lambda x, y, s=.48, f=False: ("dot", "lamb_dot", x, y, s, f)
MA = lambda x, y, s=.74, f=False: ("mama", "sheep_mama", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "farm": [CL(520, 935), MA(1200, 935, f=True), MI(300, 500)],
    "puddlefield": [CL(400, 940), MI(640, 470)],
    "hayyard": [CL(560, 900), MI(380, 520)],
    "bigtree": [CL(620, 945), MI(1000, 560)],
    "meadow": [PIP(820, 930), DOT(1260, 935, f=True), CL(300, 945), MI(380, 470)],
    "puddletrack": [CL(520, 940), PIP(240, 930), DOT(1600, 935, f=True), MI(960, 430)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=880, dx=120, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words in front of her
CHL = lambda place, w=880, dx=-120, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)     # Clover facing left: her face on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo: low in the frame, under the signs
SOLO = ["milo", "mama", "pip", "dot"]                                                                           # hidden in Clover's close-ups

# ---- the big puddle in the field: Clover starts on the left, the sweet clover patch begins at x 1380 on the right
PD = lambda s=.75, x=920: prop("pd", A.bigpuddle, x, 990, s)
JUMP = lambda at, who, dx, h=230, d=1.1: [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "%s jumps" % who),
                                          ("to", at, "#{p}%s" % who, {"y": "-=%d" % h, "duration": d / 2, "yoyo": True, "repeat": 1, "ease": "sine.out"})]
LEAP = lambda at, who, n=5, h=60: ("to", at, "#{p}%s" % who, {"y": "-=%d" % h, "duration": .24, "yoyo": True, "repeat": n, "ease": "sine.out"}, "%s leaps" % who)
KICK = lambda at, who, n=3: ("to", at, "#{p}%s-bl" % who, {"rotation": -28, "svgOrigin": "-80 -170", "duration": .18, "yoyo": True, "repeat": n}, "%s kicks a back leg" % who)
SHAKE = lambda at, who="clover", n=11: ("to", at, "#{p}%s" % who, {"rotation": 5, "transformOrigin": "50% 100%", "duration": .12, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s shakes" % who)
DOWN = lambda at, who, deg=50: ("lookat", at, who, deg)
UP = lambda at, who: ("lookat", at, who, 0)
MUNCH = lambda at, who, n=6: ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_HOP = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 G4:1 E4:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # little hops, and one big leap (C bar, G bar)
                                {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 A4:1 C5:1 E5:1 G4:1 C5:1", "rest": 1}])     # sweet, sweet clover for the sheep (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
CNT3 = 0.47                                      # seconds from "One" to "three" (set from the timing file)

FIELD_FAR = [CL(1520, 940, f=True), PIP(1840, 930, f=True), DOT(2120, 935, f=True), MI(1300, 470)]     # the far side, in the clover patch
MILO_E = MI(760, 430)
CLUMP = lambda n="cv", x=1640, y=960, s=.9: prop(n, A.clover, x, y, s)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise (first 5 seconds): a big puddle between Clover and the clover
    S("puddlefield", (900, 740, 1400), "Can Clover jump over the big puddle? The sweetest clover is on the other side!", beat="hook",
      tag="hook: Clover, the big puddle and the clover", cam2=(880, 750, 1360), actors=[CL(400, 940)], props=[PD()],
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:jump", "clover"), ("lookat", "w:clover", "clover", -6)],
      words=[("w:puddle?", "A BIG PUDDLE!", .5, .2, .8, "sun"), ("w:clover", "SWEET CLOVER", .82, .5, .58, "pill")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: the rain has stopped; Clover wants the sweet clover
    S("farm", WIDE, "Hello, I'm Milo! The rain has stopped, and the sun is out on the farm. Hello, Clover!", trans="iris", beat="goal", tag="the farm after the rain",
      cam2=(960, 570, 1800), fx=[("hop", "w:Hello,", "milo"), ("nod", "w:sun", "mama"), ("hop", "w:Clover!", "clover")],
      words=[("w:stopped,", "NO MORE RAIN!", .62, .12, .7, "sun"), ("w:Clover!", "CLOVER", .3, .57, .62, "pill")]),
    S("farm", CH("farm"), "Hi, Milo! I am so hungry. I want to eat the sweetest clover, in the big field!", who="clover", beat="goal", tag="Clover: I want the sweet clover",
      hide=SOLO, fx=[("face", 0.02, "clover", "happy"), ("nod", "w:hungry.", "clover"), ("hop", "w:sweetest", "clover")],
      words=[("w:hungry.", "SO HUNGRY!", .74, .22, .8, "pill"), ("w:sweetest", "SWEET CLOVER!", .72, .4, .66, "sun")]),
    S("puddlefield", WIDE, "But oh! After the rain, there is a big puddle, right in the way.", trans="iris", beat="goal", tag="the big puddle is in the way",
      cam2=(960, 570, 1800), actors=[CL(-120, 940), MI(640, 470)], props=[PD()],
      fx=[("walk", 0.2, "clover", 520, 2.6), ("face", "w:oh!", "clover", "wow"), ("hop", "w:puddle,", "milo")],
      words=[("w:puddle,", "A BIG PUDDLE!", .46, .14, .8, "sun")]),
    S("puddlefield", CH("puddlefield"), "The clover is over there. How can I get across?", who="clover", beat="goal", tag="Clover: how can I get across",
      hide=SOLO, props=[PD()], fx=[("face", 0.02, "clover", "wow"), ("lookat", "w:there.", "clover", -8), ("nod", "w:across?", "clover")],
      words=[("w:across?", "HOW?", .74, .26, 1.0, "sun")]),
    S("puddlefield", (900, 690, 1600), "Where is the sweet clover? Across the puddle, or in the barn?", q=True, beat="goal", tag="question: across or in the barn", pause=3.2,
      cam2=(910, 700, 1520), actors=[CL(400, 940), MI(1200, 720)], props=[PD()],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Across", ["ACROSS", "BARN"], 0, "wait:1.8")]),
    S("paper", (960, 520, 1560), "Sheep eat grass, and other plants too, like clover! Munch, munch, munch!", beat="fact", tag="fact: sheep eat grass and clover",
      cam2=(960, 530, 1480), actors=[CL(620, 820, .7)], props=[prop("g1", A16.tuft, 1060, 820, 1.2), CLUMP("cv", 1360, 820, 1.0)],
      fx=[DOWN("w:grass,", "clover"), MUNCH("w:Munch,", "clover", 8), ("show", "w:clover!", "cv")],
      words=[("w:grass,", "GRASS", .62, .14, .7, "sun"), ("w:clover!", "CLOVER!", .82, .3, .7, "pill")]),
    S("paper", (960, 560, 1560), "What do sheep eat? Grass, or cookies?", q=True, beat="fact", tag="question: grass or cookies", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("g1", A16.tuft, 640, 800, 1.1), prop("ck", A.cookie, 1280, 720, .9)],
      fx=[("signs", "w:Grass,", ["GRASS", "COOKIES"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 1: walk round it (it goes on and on, along the fence)
    S("hayyard", (960, 610, 1840), "First, Clover tries to walk round the puddle. Along, and along, and along...", trans="iris", beat="obstacle1", tag="walk round: along the fence",
      cam2=(990, 620, 1760), actors=[CL(140, 900), MI(380, 520)], props=[prop("lp", A.longpuddle, 960, 1012)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", 1100, 5.6), ("fly", "w:Along,", "milo", 1300, 480, 3.0)],
      words=[("w:round", "WALK ROUND!", .5, .12, .7, "sun"), ("w:along...", "ALONG...", .5, .28, .66, "pill")]),
    S("hayyard", CHL("hayyard", stage=[CL(1240, 900, f=True)]), "Oh no. This puddle goes on, and on, and on!", who="clover", beat="obstacle1", tag="Clover: it goes on and on",
      actors=[CL(1240, 900, f=True)], props=[prop("lp", A.longpuddle, 960, 1012)], fx=[("face", 0.02, "clover", "wow"), ("lookat", "w:on,", "clover", 8), ("nod", "w:on!", "clover")],
      words=[("w:on,", "ON AND ON!", .28, .24, .8, "pill")]),
    S("hayyard", (960, 690, 1400), "Can you walk, like Clover? Step, step, step!", q=True, beat="obstacle1", tag="copy me: walk on the spot", pause=3.0, cam2=(960, 700, 1320),
      actors=[CL(760, 900), MI(1220, 600)], props=[prop("lp", A.longpuddle, 960, 1012)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", "w:Step,", "clover", 0, 4.4), ("hop", "wait:0.6", "milo")],
      words=[("w:Step,", "STEP, STEP!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .7, "pill")]),
    S("hayyard", (900, 690, 1500), "Can Clover walk round this long puddle? Yes, or no?", q=True, beat="obstacle1", tag="question: can she walk round", pause=3.2, cam2=(910, 700, 1440),
      actors=[CL(760, 900)], props=[prop("lp", A.longpuddle, 960, 1012)], fx=[("face", 0.02, "clover", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    S("hayyard", CH("hayyard", stage=[CL(760, 900)]), "Hmm. Going round is too far. I need a new idea.", who="clover", beat="obstacle1", tag="Clover: I need a new idea",
      actors=[CL(760, 900)], fx=[("face", 0.02, "clover", "sad"), ("nod", "w:far.", "clover"), ("face", "w:new", "clover", "happy")],
      words=[("w:new", "A NEW IDEA", .74, .22, .8, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: tiptoe through it (splash! cold and muddy; straight back out)
    S("puddlefield", (700, 720, 1300), "Next, Clover tries to tiptoe through. Tip, tip, tip... splash!", trans="iris", beat="obstacle2", tag="tiptoe: splash",
      cam2=(700, 730, 1220), actors=[CL(400, 940), MI(1080, 660)], props=[PD(), prop("sp", A19.splash, 700, 985, .9, True)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", "w:Tip,", "clover", 230, 2.0), ("show", "w:splash!", "sp"), ("face", "w:splash!", "clover", "wow"), ("hop", "w:splash!", "milo")],
      words=[("w:tiptoe", "TIPTOE...", .3, .14, .75, "pill"), ("w:splash!", "SPLASH!", .44, .3, .9, "sun")]),
    S("puddlefield", CH("puddlefield", stage=[CL(630, 940)]), "Brr! The water is cold, and my hooves are all muddy. Back I go!", who="clover", beat="obstacle2", tag="Clover: cold and muddy, back I go",
      actors=[CL(630, 940)], props=[PD()], fx=[("face", 0.02, "clover", "wow"), SHAKE("w:Brr!", n=5), ("nod", "w:muddy.", "clover")],
      words=[("w:cold,", "COLD!", .74, .2, .9, "pill"), ("w:muddy.", "MUDDY!", .74, .38, .8, "sun")]),
    S("puddlefield", (600, 700, 1300), "Clover steps back, onto the soft grass. Shake, shake, shake!", beat="obstacle2", tag="back on the grass: shake",
      cam2=(610, 710, 1220), actors=[CL(630, 940), MI(1060, 660)], props=[PD(), prop("dr", A19.drops, 720, 590, .6, True), prop("mh", A.mudhoof, 400, 950, .5, True)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", -240, 1.6), ("show", "w:grass.", "mh"), ("show", "w:Shake,", "dr"), SHAKE("w:Shake,", n=13), ("hop", "w:grass.", "milo")],
      words=[("w:Shake,", "SHAKE, SHAKE!", .62, .14, .75, "sun")]),
    S("puddlefield", (600, 700, 1300), "Can you shake, like Clover? Shake, shake, shake!", q=True, beat="obstacle2", tag="copy me: shake", pause=3.0, cam2=(600, 710, 1200),
      actors=[CL(390, 940), MI(940, 600)], fx=[("face", 0.02, "clover", "happy"), SHAKE("w:Shake,", n=29), ("hop", "wait:0.6", "milo")],
      words=[("w:Shake,", "SHAKE, SHAKE!", .42, .14, .78, "sun"), ("wait:0.4", "YOUR TURN!", .42, .29, .7, "pill")]),
    S("puddlefield", (760, 700, 1500), "Was the puddle water warm, or cold?", q=True, beat="obstacle2", tag="question: warm or cold", pause=3.2, cam2=(770, 710, 1440),
      actors=[CL(390, 940)], props=[PD()], fx=[("face", 0.02, "clover", "wow"), ("signs", "w:warm,", ["WARM", "COLD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ OBSTACLE 3: wait for it to dry (the sun dries it little by little)
    S("bigtree", WIDE, "Then Clover sits under the big tree. She will wait, for the sun to dry the puddle.", trans="iris", beat="obstacle3", tag="wait under the big tree",
      cam2=(990, 560, 1800), actors=[CL(160, 945), MI(1000, 560)], props=[prop("pd", A.bigpuddle, 1480, 1000, .7)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", 0.2, "clover", 460, 2.6), ("to", "w:sits", "#{p}clover", {"y": "+=10", "duration": .6}, "Clover sits down")],
      words=[("w:wait,", "WAIT...", .3, .12, .8, "pill"), ("w:sun", "DRY, PUDDLE!", .76, .3, .62, "sun")]),
    S("paper_blue", (960, 520, 1560), "When the sun warms a puddle, tiny bits of water go up, into the air. Little by little, the puddle dries up.", beat="fact",
      tag="fact: the sun dries a puddle", cam2=(960, 530, 1480), props=[prop("sn", A.bigsun, 520, 420, .8), prop("ud", A.updrops, 1100, 830, 1.3)],
      fx=[("to", "w:warms", "#{p}sn", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the sun glows"),
          ("fromto", "w:up,", "#{p}ud", {"y": 0}, {"y": -20, "duration": .5, "yoyo": True, "repeat": 5}, "the drops rise"),
          ("word", "w:Little", "LITTLE BY LITTLE", {"x": 1100, "y": 330, "size": 60, "cls": "pill"})],
      words=[("w:air.", "INTO THE AIR!", .7, .12, .66, "sun")]),
    S("paper_blue", (960, 560, 1560), "Where does the puddle water go? Into the air, or into a cup?", q=True, beat="fact", tag="question: air or cup", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("ud", A.updrops, 960, 830, 1.1)], fx=[("signs", "w:air,", ["AIR", "CUP"], 0, "wait:1.8")]),
    S("bigtree", (900, 700, 1700), "Clover waits, and waits. Count with her! One, two, three!", q=True, beat="obstacle3", tag="count while she waits", pause=1.2,
      cam2=(910, 710, 1640), actors=[CL(620, 955), MI(1000, 560)], props=[prop("pd", A.bigpuddle, 1480, 1000, .7)],
      fx=[("face", 0.02, "clover", "happy"), ("count", "w:One,", 3, CNT3, {"x": 900, "y": 300}), ("nod", "w:One,", "clover"), ("nod", "w:three!", "clover"), ("hop", "w:Count", "milo")],
      words=[("w:waits.", "WAIT...", .2, .3, .8, "sun")]),
    S("bigtree", (1100, 720, 1400), "The puddle is a tiny bit smaller. But drying up takes so long!", beat="obstacle3", tag="a tiny bit smaller, so long",
      cam2=(1110, 728, 1340), actors=[CL(620, 955), MI(1000, 560)], props=[prop("pd", A.bigpuddle, 1480, 1000, .7)],
      fx=[("face", 0.02, "clover", "sad"), ("to", "w:smaller.", "#{p}pd", {"scale": .9, "transformOrigin": "50% 50%", "duration": 1.2}, "the puddle shrinks a little")],
      words=[("w:tiny", "A TINY BIT", .7, .14, .7, "pill"), ("w:long!", "SO LONG!", .25, .34, .8, "sun")]),
    S("bigtree", (960, 700, 1600), "Did the puddle dry up fast? Yes, or no?", q=True, beat="obstacle3", tag="question: did it dry fast", pause=3.2, cam2=(970, 710, 1540),
      actors=[CL(620, 955)], props=[prop("pd", A.bigpuddle, 1380, 1000, .63)], fx=[("face", 0.02, "clover", "sad"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ LOW MOMENT: hungry, and a little sad (gentle: nobody cries, Milo stays)
    S("bigtree", (700, 680, 1400), "Clover lies down in the grass. She is hungry, and she feels a little sad.", beat="low", tag="Clover lies down, a little sad",
      cam2=(710, 690, 1340), actors=[CL(620, 955), MI(1100, 640)], fx=[("face", 0.02, "clover", "sad"), ("to", 0.3, "#{p}clover", {"y": "+=14", "duration": .8}, "Clover lies down"), ("lookat", "w:sad.", "clover", 12)],
      words=[("w:sad.", "A LITTLE SAD", .5, .14, .66, "pill")]),
    S("bigtree", CH("bigtree", stage=[CL(620, 955)]), "I tried going round. I tried tiptoeing. I tried waiting. Maybe there is no way across.", who="clover", beat="low", tag="Clover: maybe there is no way",
      actors=[CL(620, 955)], fx=[("face", 0.02, "clover", "sad"), ("nod", "w:round.", "clover"), ("nod", "w:waiting.", "clover"), ("lookat", "w:Maybe", "clover", 10)],
      words=[("w:round.", "ROUND", .74, .16, .6, "pill"), ("w:tiptoeing.", "TIPTOE", .74, .3, .6, "pill"), ("w:waiting.", "WAIT", .74, .44, .6, "pill")]),
    S("bigtree", (700, 680, 1200), "It's okay, Clover. I am right here with you. Let's look around, together.", beat="low", tag="Milo: I am right here",
      cam2=(700, 690, 1140), actors=[CL(560, 955), MI(1000, 560)], fx=[("face", 0.02, "clover", "sad"), ("fly", 0.2, "milo", 900, 760, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "clover", "happy")],
      words=[("w:right", "RIGHT HERE", .66, .14, .8, "sun")]),
    S("bigtree", (680, 720, 1200), "How does Clover feel? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2, cam2=(680, 730, 1140),
      actors=[CL(560, 955), MI(900, 860)], fx=[("face", 0.02, "clover", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8")]),
    # ------------------------------------------------------------ SOLUTION: Pip and Dot leap and play; Clover's own idea; practice
    S("meadow", WIDE, "Then Clover hears a happy Baa, baa! Her friends Pip and Dot are playing in the meadow.", trans="iris", beat="solution", tag="Pip and Dot play in the meadow",
      cam2=(990, 560, 1800), actors=[PIP(640, 930), DOT(1440, 935, f=True), CL(260, 945), MI(420, 470)],
      fx=[("face", 0.02, "clover", "wow"), LEAP(0.2, "pip", 7), LEAP(0.5, "dot", 7), ("walk", "w:Pip", "pip", 120, 1.4), ("walk", "w:Dot", "dot", -120, 1.4), KICK("w:playing", "pip"), ("hop", "w:Baa,", "clover")],
      words=[("w:Baa,", "BAA, BAA!", .3, .14, .8, "pill"), ("w:playing", "PIP AND DOT", .54, .3, .66, "sun")]),
    S("paper_pink", (960, 520, 1560), "Lambs love to leap, and run around with their friends! Leap, leap, leap!", beat="fact", tag="fact: lambs love to leap with friends",
      cam2=(960, 530, 1480), actors=[PIP(620, 840, .62), DOT(1300, 840, .62, f=True)],
      fx=[LEAP("w:leap,", "pip", 9, 80), LEAP("w:run", "dot", 9, 80), KICK("w:friends!", "pip"), KICK("w:friends!", "dot")],
      words=[("w:leap,", "LEAP!", .5, .12, .9, "sun"), ("w:friends!", "WITH FRIENDS!", .5, .28, .66, "pill")]),
    S("paper_pink", (960, 560, 1560), "What do lambs love to do? Leap and play, or sleep all day?", q=True, beat="fact", tag="question: leap or sleep", pause=3.2,
      cam2=(960, 570, 1500), actors=[PIP(960, 860, .58)], fx=[LEAP(0.4, "pip", 3), ("signs", "w:Leap", ["LEAP", "SLEEP"], 0, "wait:1.8")]),
    S("meadow", C("meadow", "clover", "head", 900, 120, 10, stage=[CL(300, 945)]), "I know! I can leap too! If I practise little hops, I can jump the big puddle!", who="clover", beat="solution", tag="Clover's idea: practise little hops",
      actors=[CL(300, 945)], props=[prop("bulb", A13.think_bulb, 430, 640, .55, True)],
      fx=[("face", 0.02, "clover", "wow"), ("show", "w:know!", "bulb"), ("face", "w:leap", "clover", "happy"), ("hop", "w:hops,", "clover"), ("nod", "w:puddle!", "clover")],
      words=[("w:hops,", "LITTLE HOPS!", .74, .3, .66, "sun"), ("w:puddle!", "BIG JUMP!", .74, .46, .66, "pill")]),
    S("meadow", (780, 690, 1500), "Pip! Dot! Will you practise hopping with me?", who="clover", beat="solution", tag="Clover asks Pip and Dot",
      cam2=(790, 700, 1440), actors=[CL(400, 945), PIP(820, 930), DOT(1180, 935, f=True)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Pip!", "pip"), ("hop", "w:Dot!", "dot"), ("nod", "w:me?", "clover"), LEAP("w:me?", "pip", 3), LEAP("w:me?", "dot", 3)],
      words=[("w:practise", "LET'S PRACTISE!", .5, .12, .7, "sun")]),
    S("puddletrack", (960, 600, 1800), "On the farm track, there are little puddles. Hop one: a tiny puddle!", trans="iris", beat="solution", tag="practice 1: the tiny puddle",
      cam2=(980, 610, 1720), actors=[CL(480, 940), PIP(220, 905, .44), DOT(1700, 935, f=True), MI(1320, 470)], props=[prop("tp", A.tinypuddle, 800, 942)],
      fx=[("face", 0.02, "clover", "happy"), *JUMP("w:Hop", "clover", 600, 160, .9), ("hop", "w:tiny", "dot"), ("hop", "w:tiny", "pip")],
      words=[("w:Hop", "HOP ONE!", .5, .12, .8, "sun"), ("w:tiny", "TINY", .42, .62, .55, "pill")]),
    S("puddletrack", (960, 640, 1700), "Hop two: a middle puddle! Clover runs, and... hop! She did it!", beat="solution", tag="practice 2: the middle puddle",
      cam2=(970, 650, 1640), actors=[CL(360, 940), DOT(1650, 935, f=True), MI(1320, 470)], props=[prop("mp", A.midpuddle, 900, 962)],
      fx=[("face", 0.02, "clover", "happy"), ("walk", "w:runs,", "clover", 120, .8), *JUMP("w:hop!", "clover", 800, 200, 1.0), ("hop", "w:did", "milo"), ("hop", "w:did", "dot")],
      words=[("w:two", "HOP TWO!", .5, .12, .8, "sun"), ("w:did", "SHE DID IT!", .5, .28, .66, "pill")]),
    S("puddletrack", (900, 690, 1500), "Can you hop, like Clover and her friends? Hop, hop, hop!", q=True, beat="solution", tag="copy me: hop", pause=3.0, cam2=(900, 700, 1420),
      actors=[PIP(420, 930), CL(860, 940), DOT(1340, 935, f=True)],
      fx=[("face", 0.02, "clover", "happy"), LEAP("w:Hop,", "clover", 13, 70), LEAP("w:Hop,", "pip", 13, 60), LEAP("wait:0.2", "dot", 11, 60)],
      words=[("w:Hop,", "HOP, HOP, HOP!", .5, .12, .78, "sun"), ("wait:0.4", "YOUR TURN!", .5, .27, .7, "pill")]),
    S("puddletrack", (960, 690, 1600), "Is Clover getting better at hopping? Yes, or no?", q=True, beat="solution", tag="question: getting better", pause=3.2, cam2=(970, 700, 1540),
      actors=[CL(1180, 940, f=True), MI(500, 800)], props=[prop("mp", A.midpuddle, 820, 962)], fx=[("face", 0.02, "clover", "happy"), LEAP(0.4, "clover", 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ THE BIG JUMP
    S("puddlefield", (900, 600, 2180), "Now Clover is ready. Back to the big puddle! Pip and Dot come too.", trans="iris", beat="solution", tag="back to the big puddle",
      cam2=(860, 610, 2100), actors=[CL(-130, 940), PIP(-400, 930, .48), DOT(-660, 935, .48), MI(640, 470)], props=[PD()],
      fx=[("walk", 0.2, "clover", 600, 2.4), ("walk", 0.3, "pip", 600, 2.4), ("walk", 0.4, "dot", 600, 2.4), ("face", "w:ready.", "clover", "happy"), ("hop", "w:too.", "milo")],
      words=[("w:ready.", "READY!", .46, .14, .9, "sun")]),
    S("puddlefield", CH("puddlefield", stage=[CL(470, 940)]), "I practised, and practised. I can do it!", who="clover", beat="solution", tag="Clover: I can do it",
      actors=[CL(470, 940)], props=[PD()], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:practised,", "clover"), ("hop", "w:do", "clover")],
      words=[("w:do", "I CAN DO IT!", .74, .26, .7, "sun")]),
    S("puddlefield", (900, 640, 2180), "Count with Clover! One, two, three... jump!", q=True, beat="solution", tag="the big jump", pause=1.6,
      cam2=(870, 650, 2120), actors=[CL(470, 940), PIP(200, 930), DOT(-60, 935), MI(1200, 380)], props=[PD()],
      fx=[("face", 0.02, "clover", "happy"), ("count", "w:One,", 3, CNT3, {"x": 900, "y": 280}), *JUMP("w:jump!", "clover", 980, 260, 1.2),
          ("hop", "wait:0.4", "milo"), ("hop", "wait:0.4", "pip")],
      words=[("w:jump!", "JUMP!", .5, .14, 1.0, "sun")]),
    S("puddlefield", CHL("puddlefield", stage=[CL(1450, 940, f=True)]), "I did it! I jumped over the big puddle!", who="clover", beat="solution", tag="Clover: I did it",
      actors=[CL(1450, 940, f=True)], fx=[("face", 0.02, "clover", "wow"), ("face", "w:jumped", "clover", "happy"), LEAP("w:did", "clover", 5, 50)],
      words=[("w:did", "I DID IT!", .28, .22, .9, "sun")]),
    S("puddlefield", (1100, 690, 1600), "Did Clover jump over the big puddle? Yes, or no?", q=True, beat="solution", tag="question: did she jump it", pause=3.2,
      cam2=(1110, 700, 1540), actors=[CL(1450, 940, f=True)], props=[PD()], fx=[("face", 0.02, "clover", "happy"), LEAP(0.4, "clover", 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the song moment: Clover SAYS the rhyme, then the tune on instruments
    S("puddlefield", CHL("puddlefield", w=1000, stage=[CL(1450, 940, f=True)]), "Little hops, and one big leap! Sweet, sweet clover for the sheep!", who="clover", beat="solution",
      tag="the hopping rhyme", actors=[CL(1450, 940, f=True)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:hops,", "clover"), ("hop", "w:leap!", "clover"), ("nod", "w:Sweet,", "clover")],
      words=[("w:hops,", "LITTLE HOPS!", .28, .16, .62, "sun"), ("w:Sweet,", "SWEET CLOVER!", .28, .32, .62, "pill")]),
    S("puddlefield", (1150, 600, 1840), who="", sing=SING_HOP, beat="song", tag="song: little hops", cam2=(1560, 700, 1400),
      actors=[PIP(400, 925), DOT(-200, 928), CL(1450, 945, f=True), MI(1100, 560)], props=[PD()],
      fx=[("face", 0.02, "clover", "happy"), *JUMP(TB(1), "pip", 1300, 260, 1.4), ("walk", TB(2), "dot", 600, 1.6), *JUMP(TB(5), "dot", 1590, 280, 1.5), LEAP(TB(8), "clover", 7), ("hop", TB(4), "milo"), ("hop", TB(12), "milo"),
          ("word", TB(0), "LITTLE HOPS!", {"x": 1300, "y": 240, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "ONE BIG LEAP!", .82, .32, .66, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the three friends share the sweet clover
    S("puddlefield", (1700, 720, 1400), "Pip and Dot jump over too. And they all share the sweet clover. Munch, munch!", trans="iris", beat="ending", tag="they share the sweet clover",
      cam2=(1720, 730, 1340), actors=[CL(1380, 940), PIP(1880, 930, f=True), DOT(2220, 935, f=True)], props=[CLUMP("c1", 1630, 960, .8), CLUMP("c2", 2050, 960, .8)],
      fx=[DOWN("w:share", "clover"), MUNCH("w:Munch,", "clover", 6), DOWN("w:share", "pip", 46), MUNCH("w:Munch,", "pip", 6), DOWN("w:sweet", "dot", 44), MUNCH("w:Munch,", "dot", 6)],
      words=[("w:share", "SHARE!", .3, .14, .8, "sun"), ("w:Munch,", "MUNCH, MUNCH!", .62, .14, .66, "pill")]),
    S("puddlefield", CH("puddlefield", stage=[CL(1380, 940)]), "Thank you for practising with me, friends! Sharing makes it the sweetest.", who="clover", beat="ending", tag="Clover: thank you, friends",
      actors=[CL(1380, 940)], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Thank", "clover"), ("nod", "w:sweetest.", "clover")],
      words=[("w:Thank", "THANK YOU!", .74, .22, .8, "sun")]),
    S("puddlefield", MB("puddlefield", 820, 0, -40, stage=[MI(1200, 430)]), "You tried, and tried, and you found a way, Clover! Little hops made a big jump!", beat="ending", tag="the lesson: little hops made a big jump",
      actors=[MI(1200, 430)], fx=[("hop", "w:found", "milo"), ("hop", "w:jump!", "milo")],
      words=[("w:found", "YOU FOUND A WAY!", .5, .12, .66, "sun")]),
    S("puddlefield", (1600, 700, 1500), "Do you remember? What do sheep eat? Grass, or cookies?", q=True, beat="ending", tag="question: grass or cookies again", pause=3.2,
      cam2=(1610, 710, 1440), actors=[CL(1380, 940), PIP(1880, 930, f=True)], props=[CLUMP("c1", 1630, 960, .8)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:remember?", "clover"), ("signs", "w:Grass,", ["GRASS", "COOKIES"], 0, "wait:1.8")]),
    S("bigtree", (1300, 700, 1500), "And where does puddle water go, when the sun warms it? Into the air, or into a cup?", q=True, beat="ending", tag="question: air or cup again", pause=3.2,
      cam2=(1310, 710, 1440), actors=[MI(880, 820)], props=[prop("pd", A.bigpuddle, 1480, 1000, .55)],
      fx=[("to", "w:warms", "#{p}pd", {"scale": .85, "transformOrigin": "50% 50%", "duration": 2.0}, "the puddle shrinks"), ("signs", "w:air,", ["AIR", "CUP"], 0, "wait:1.8")]),
    S("puddlefield", (1500, 640, 1840), "Little hops, and one big leap! Sweet, sweet clover for the sheep!", beat="ending", tag="the closing rhyme", cam2=(1540, 660, 1700),
      actors=[CL(1380, 940), PIP(1880, 930, f=True), DOT(2220, 935, f=True), MI(1000, 450)], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:hops,", "milo"), LEAP("w:leap!", "pip", 3), ("hop", "w:sheep!", "clover")],
      words=[("w:hops,", "LITTLE HOPS!", .62, .12, .6, "sun"), ("w:Sweet,", "SWEET CLOVER!", .62, .24, .58, "pill")]),
    S("puddlefield", (1680, 660, 1400), who="", sing=SING_END, beat="song", tag="song: hooray", cam2=(1670, 650, 1500), actors=[CL(1380, 940), PIP(1880, 930, f=True), DOT(2220, 935, f=True), MI(1200, 560)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", 1.0, "milo"), LEAP(1.6, "clover", 3), LEAP(2.0, "dot", 3), LEAP(2.2, "pip", 3)], words=[(TB(3), "HOORAY!", .74, .2, .9, "sun")]),
    S("farm", MB("farm", 820, 0, -40, stage=[MILO_E]), "What a happy day on the farm! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      actors=[MILO_E], fx=[("hop", "w:happy", "milo")], words=[("w:happy", "A HAPPY DAY!", .5, .1, .62, "sun"), ("w:See", "SEE YOU SOON!", .5, .22, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("farm", MB("farm", w=760, stage=[MILO_E]), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", actors=[MILO_E], cam2=MB("farm", w=1150, stage=[MILO_E]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .74, .2, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# thumbnail (thumb.py): the promise: Clover in mid-jump over the shiny big puddle, the clover patch beyond; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep20": {"place": "puddlefield", "cam": (900, 700, 1300),
                "actors": [("lamb", 1000, 690, .62, False, "gsap.set('#P-neck',{rotation:-8,svgOrigin:'150 -290'});gsap.set('#P-fl',{rotation:-30,svgOrigin:'110 -170'});gsap.set('#P-bl',{rotation:30,svgOrigin:'-80 -170'});gsap.set('#P > ellipse',{opacity:0});")],
                "props": [(A.bigpuddle, 900, 1000, 1.0)],
                "words": [("HOP, HOP!", 520, 270, 150, "sun", -5)]},
}
