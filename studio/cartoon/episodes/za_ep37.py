"""za_ep37 - Milo's Zoo Adventures: "Who Has the Big Bright Beak in the Jungle?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey meets Tiko the toucan (no voice: he peeks, hides, hops, nods and eats a berry), Milo.
A big bright beak is peeking out of a hole in the tree right next to Mango's branch, and Mango wants to know whose it is. Guess 1: a banana?
Mango tiptoes closer along her branch: whoosh, the beak slips back into the hole (a banana can't hide by itself). Guess 2: a flower? Milo flies
close: whoosh, gone again (a flower can't hide in a hole either). Guess 3: a slice of fruit? Mango reaches out her long arm: whoosh, gone.
Low moment: "Every time we come close, it hides. Maybe it does not want to be friends." (a little sad, never crying; Milo stays). Then Mango's own
idea: they came close, fast and loud; so she leaves one berry on the branch, sits back with Milo and waits, very quietly. Out comes the beak,
and out hops a toucan, who takes the berry with the tip of his big bill: Tiko the toucan. Three facts on boards, Mango SAYS the rhyme, the tune
is played on instruments. Nobody is hurt, lost, crying or trapped; nobody falls (Mango walks along a thick branch, sits and holds on); the
toucan goes into his own home hole by himself and comes out by himself; the copy-me moves are on the spot (tiptoe, reach out, shh, wait).

FACTS, read at the source on Dec 6 2026, about 7:55 PM ET (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZ]  San Diego Zoo Wildlife Alliance, Toucan (animals.sandiegozoo.org/animals/toucan; loaded fully)
   "Show any child a photo of a bird with an extraordinarily large beak, and they will tell you that it's a toucan!"
   "Some say that the large and brightly colored bill is used to attract potential mates."
   "They are primarily frugivores and generally start their day with early morning visits to fruiting trees"
   "Home for the toucan is a nest in a hollowed-out tree cavity."
 [NG]   National Geographic, Toucan (nationalgeographic.com/animals/birds/facts/toco-toucan; loaded fully)
   "Both male and female toucans possess large, colorful bills."   "These toucans nest in tree cavities"
 [SFZ]  San Francisco Zoo, Toco toucan (sfzoo.org/toco-toucan/; loaded fully)
   "Known for their large, colorful bills"   "They feed primarily on fruit, but will also eat insects, eggs, and chicks of other species."
   "will nest in a tree cavity."
 [PBS]  PBS Nature, Toucan Fact Sheet (pbs.org/wnet/nature/blog/toucan-fact-sheet; loaded fully, a stored copy of Nov 28)
   "Toucans are best known for their large, colorful bills"   "Toucans are primarily frugivores, meaning they feed mostly on raw fruits"
   "They typically create their nests in hollowed-out tree cavities."
 [LZ]   Louisville Zoo, Toucan, Toco (louisvillezoo.org/animalsandplants/toucan-toco/; loaded fully)
   "known for their large, brightly colored beaks."
 Said as facts in the film (three boards, questions, recap): a toucan has a very big, colorful beak [SDZ, NG, SFZ, PBS, LZ]; toucans eat mostly
 fruit [SDZ, SFZ, PBS]; toucans make their nests in holes in trees [SDZ, NG, SFZ, PBS].
 NOT said as facts: that a toucan tosses fruit up and catches it (no page read today says it for feeding; the premise's toss was taken out:
 Tiko takes the berry with the tip of his bill and gulps it), how long the bill is, that it is light and hollow (read, but kept out to keep
 three facts), what else toucans eat (insects, eggs), that toucans are shy or hide from noise (the hiding is the story's).
 NOT READ: kids.sandiegozoo.org/stories/get-know-toucans redirected to another site and was not followed; nothing is taken from it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep07               # jungle_path
import art_za_ep26 as A26         # jungle_picnic, goldfruit
import art_za_ep13 as A13         # think_bulb
import art_za_ep28 as A28         # a bush
import art_za_ep37 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep37", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Has the Big Bright Beak in the Jungle?", "thumb_text": "PEEK!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has the big bright beak in the jungle? A beak is peeking out of a hole in the tree next to Mango's branch, and Mango the "
                      "spider monkey wants to know whose it is. Is it a banana? A flower? A slice of fruit? Every time Mango and Milo come close, "
                      "whoosh, it slips back into the hole! Then Mango has her very own idea. A gentle jungle adventure for ages 2-6 about being "
                      "patient and quiet, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a toucan has a very big, colorful beak, that toucans eat mostly fruit, and that toucans make their nests in "
                      "holes in trees.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Toucan); National Geographic (Toucan); San Francisco Zoo (Toco "
                      "toucan); PBS Nature (Toucan Fact Sheet); Louisville Zoo (Toco toucan)."),
      "tags": ["toucan for kids", "toucan cartoon", "toucan beak", "rainforest birds", "spider monkey", "monkey for kids", "jungle animals for kids",
               "rainforest for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

HX, HY, HIDE = A.HX, A.HY, A.HIDE
BR = 420                                   # Mango sits on the branch here (monkey feet)
M0, M1 = 640, 1000                         # Mango far along the branch, and close to the hole
TOX, TOY, TOS = 1200, 416, .9              # where Tiko stands on the branch when he is out
MA = lambda x, y=BR, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "beakhole": [MA(M0), MI(1000, 230)],
    "jungle_path": [MA(760, 930), MI(1100, 520)],
    "jungle_picnic": [MA(760, 930), MI(1180, 520)],
    "zoo_eve": [MA(760, 940), MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 480, 1920)
HC = (1230, 300, 1000)                                  # the hole and Mango close to it
MC = lambda place="beakhole", w=760, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)      # Mango's face
MB = lambda place="beakhole", w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)      # Milo

TRUNK = prop("trunk", A.trunk, HX, HY)
TIN = lambda: prop("tin", A.tin, HX, HY)
TOUT = lambda hidden=True, x=TOX, y=TOY: prop("tout", A.toucan, x, y, TOS, hidden)
TREE = lambda *more: [TRUNK, TIN(), *more]                 # the trunk, then the toucan in the hole (drawn after the trunk, clipped to the hole)
IN0 = ("to", 0, "#{p}tin-in", {"x": HIDE, "duration": .01}, "")
PEEK = lambda at, d=.5: ("fromto", at, "#{p}tin-in", {"x": HIDE}, {"x": 0, "duration": d, "ease": "back.out(1.4)"}, "the beak peeks out of the hole")
SLIP = lambda at: ("to", at, "#{p}tin-in", {"x": HIDE, "duration": .3, "ease": "power2.in"}, "whoosh: the beak slips back into the hole")
WIG = lambda at, n=5: ("to", at, "#{p}tin-bill", {"rotation": -7, "svgOrigin": "-40 -190", "duration": .25, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the beak wiggles")
INCH = lambda at, n=3: ("to", at, "#{p}tin-in", {"x": 40, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the beak moves a little in and out")
TNOD = lambda at, n=3: ("to", at, "#{p}tout-bill", {"rotation": 10, "svgOrigin": "-40 -190", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tiko nods his beak")
THOP = lambda at, n=3: ("to", at, "#{p}tout-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, "Tiko hops")
TAIL = lambda at, n=5: ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
TIPTOE = lambda at, n=5: ("to", at, "#{p}mango", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": n}, "Mango tiptoes")
BERRY = lambda x=TOX - 160, y=TOY - 22, hidden=False: prop("be", A.berry, x, y, 1.0, hidden)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .5, True)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # peek-a-boo, a beak so bright, hiding in the tree (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # quiet, quiet, wait and see, a toucan friend for me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Peek-a-boo, a beak so bright, hiding in the tree! Quiet, quiet, wait and see, a toucan friend for me!"

PIC = [MA(760, 930), ("milo", "milo", 1180, 600, .62, False, True)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: the big bright beak peeking out of the hole; the tune plays from frame one
    S("beakhole", HC, "Who has the big bright beak in the jungle? Look! A big, bright beak is peeking out of that hole!", beat="hook", tag="hook: the beak in the hole",
      cam2=(1260, 290, 900), actors=[MA(M1)], props=TREE(prop("tw", A.tw, HX - 240, HY - 70, .8)),
      fx=[("face", 0.02, "mango", "wow"), WIG(0.1, 9), ("to", 0.1, "#{p}tw", {"scale": 1.25, "rotation": 20, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 9}, "the beak shines"),
          ("arm", "w:Look!", "mango", "r", -100), TAIL("w:bright:2", 5), INCH("w:peeking", 3)],
      words=[("w:Who", "WHOSE BEAK?", .62, .12, .56, "sun"), ("w:bright:2", "BIG AND BRIGHT!", .62, .25, .5, "pill")]),
    S("beakhole", (1300, 300, 900), "Is the beak big, or small?", q=True, beat="hook", tag="question: big or small", pause=3.2,
      cam2=(1300, 300, 1100), actors=[], props=TREE(),
      fx=[WIG(0.1, 9), ("signs", "w:big,", ["BIG", "SMALL"], 0, "wait:1.8"), INCH("wait:0.6", 3)]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Mango wants to know whose beak it is
    S("beakhole", WIDE, "Hello, I'm Milo! And this is Mango, the spider monkey. This is Mango's branch, high up in the green jungle.", trans="cut", beat="goal", tag="Milo, Mango and her branch",
      cam2=(960, 470, 1700), actors=[MA(M0), MI(300, 200)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("fly", 0.3, "milo", 980, 220, 2.6), ("hop", "w:Mango,", "mango"), TAIL("w:spider", 5), ("hop", "w:branch,", "mango")],
      words=[("w:Mango,", "MANGO", .33, .64, .6, "pill"), ("w:high", "HIGH UP!", .55, .64, .6, "sun")]),
    S("beakhole", (1080, 300, 1400), "And look! Right next to her branch, there is a hole in the big tree. And something orange and yellow is poking out!", beat="goal", tag="the hole and the beak",
      cam2=(1100, 300, 1300), actors=[MA(M0), MI(980, 220)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "happy"), PEEK("w:something", .6), WIG("w:poking", 5), ("face", "w:something", "mango", "wow"), ("hop", "w:hole", "milo")],
      words=[("w:hole", "A HOLE!", .74, .74, .6, "pill"), ("w:orange", "ORANGE AND YELLOW!", .42, .74, .5, "sun")]),
    S("beakhole", MC(), "Ooh! Whose beak is that? I want to know who lives in there!", who="mango", beat="goal", tag="Mango: whose beak is that",
      actors=[MA(M0)], hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("arm", "w:beak", "mango", "r", -105), ("face", "w:know", "mango", "happy"), ("arm", "w:know", "mango", "r", 0), ("hop", "w:there!", "mango")],
      words=[("w:beak", "WHOSE BEAK?", .76, .2, .62, "sun"), ("w:know", "I WANT TO KNOW!", .76, .36, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: a banana? Mango tiptoes closer: whoosh
    S("beakhole", MC(stage=[MA(M0)], dx=60), "Is it a banana? Bananas are yellow, and long, and yummy!", who="mango", beat="obstacle1", tag="Mango: is it a banana",
      actors=[MA(M0)], hide=["milo"], props=[prop("tb", A.tbanana, M0 + 230, 120, .62, True)],
      fx=[("face", 0.02, "mango", "happy"), ("show", "w:banana?", "tb"), TAIL("w:yellow,", 5), ("hop", "w:yummy!", "mango")],
      words=[("w:banana?", "A BANANA?", .22, .6, .6, "pill")]),
    S("beakhole", (1060, 300, 1450), "Mango tiptoes along her branch, closer, and closer, and... whoosh! The beak slips back into the hole!", beat="obstacle1", tag="tiptoe closer: whoosh",
      cam2=(1150, 300, 1300), actors=[MA(M0)], props=TREE(),
      fx=[("face", 0.02, "mango", "happy"), ("walk", "w:tiptoes", "mango", M1 - M0, 4.0), TIPTOE("w:tiptoes", 11), WIG(0.2, 5), SLIP("w:whoosh!"), ("face", "w:whoosh!", "mango", "wow"), ("hop", "w:hole!", "mango")],
      words=[("w:closer,", "CLOSER...", .55, .76, .56, "pill"), ("w:whoosh!", "WHOOSH!", .62, .12, .8, "sun")]),
    S("beakhole", MC(stage=[MA(M1)]), "It hid! A banana can't hide all by itself. So, it is not a banana!", who="mango", beat="obstacle1", tag="Mango: not a banana",
      actors=[MA(M1)], hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("arm", "w:hid!", "mango", "l", 105), ("arm", "w:hid!", "mango", "r", -105), ("arm", "w:So,", "mango", "l", 0), ("arm", "w:So,", "mango", "r", 0), ("face", "w:So,", "mango", "happy")],
      words=[("w:hid!", "IT HID!", .22, .55, .7, "sun"), ("w:banana!", "NOT A BANANA!", .8, .55, .5, "pill")]),
    S("beakhole", (1150, 320, 1400), "Can a banana hide by itself? Yes, or no?", q=True, beat="obstacle1", tag="question: can a banana hide", pause=3.2,
      cam2=(1150, 330, 1710), actors=[MA(M1)], props=TREE(prop("tb", A.tbanana, M1 - 260, 160, .62)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), TAIL("wait:0.5", 5), ("to", "wait:1.2", "#{p}tb", {"y": -14, "duration": .4, "yoyo": True, "repeat": 3}, "the banana cloud bobs")]),
    S("jungle_path", (900, 660, 1300), "Can you tiptoe, like Mango? Tiptoe, tiptoe, tiptoe!", q=True, beat="obstacle1", tag="copy me: tiptoe", pause=3.0,
      cam2=(920, 650, 1600), actors=PIC,
      fx=[("face", 0.02, "mango", "happy"), TIPTOE("w:tiptoe,", 13), ("walk", "w:tiptoe,", "mango", 160, 2.6), ("fly", "wait:0.4", "milo", 1300, 560, 1.2), ("fly", "wait:1.8", "milo", 1220, 640, 1.0)],
      words=[("w:tiptoe,", "TIPTOE!", .3, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .38, .62, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: a flower? Milo flies close: whoosh
    S("beakhole", (1150, 290, 1300), "Peek! The bright beak pops out again. Maybe it is a flower! Flowers are bright, too.", trans="cut", beat="obstacle2", tag="peek again: a flower?",
      cam2=(1150, 290, 1250), actors=[MA(780), MI(1085, 390)], props=TREE(prop("tf", A.tflower, 1240, 60, .45, True)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), PEEK("w:Peek!", .5), WIG("w:again.", 5), ("face", "w:Peek!", "mango", "wow"), ("show", "w:flower!", "tf"), ("hop", "w:bright,", "milo")],
      words=[("w:Peek!", "PEEK!", .7, .74, .8, "sun"), ("w:flower!", "A FLOWER?", .42, .76, .56, "pill")]),
    S("beakhole", (1100, 260, 1200), "Milo flies close to look. Closer, closer... whoosh! It slips back in, again!", beat="obstacle2", tag="Milo flies close: whoosh",
      cam2=(1150, 270, 1100), actors=[MA(780), MI(1040, 330)], props=TREE(),
      fx=[("face", 0.02, "mango", "happy"), ("fly", "w:flies", "milo", 1080, 300, 2.4), ("fly", "w:Closer,", "milo", 1120, 290, 1.4), WIG(0.2, 7), SLIP("w:whoosh!"),
          ("fly", "w:whoosh!", "milo", 1030, 330, .8), ("face", "w:whoosh!", "mango", "wow")],
      words=[("w:Closer,", "CLOSER...", .35, .76, .56, "pill"), ("w:whoosh!", "WHOOSH!", .64, .14, .8, "sun")]),
    S("beakhole", MB(stage=[MI(940, 160)]), "Oh! A flower can't hide in a hole. It is not a flower, either!", beat="obstacle2", tag="Milo: not a flower",
      actors=[MI(940, 160)], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Oh!", "milo"), ("face", "w:not", "milo", "happy"), ("fly", "w:either!", "milo", 960, 140, .8)],
      words=[("w:hole.", "CAN'T HIDE!", .76, .3, .56, "pill"), ("w:flower,", "NOT A FLOWER!", .76, .44, .5, "sun")]),
    S("beakhole", (1150, 330, 1400), "Did the beak stay out, or did it hide again?", q=True, beat="obstacle2", tag="question: stay or hide", pause=3.2,
      cam2=(1150, 340, 1710), actors=[MA(780), MI(1060, 380)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "wow"), ("signs", "w:stay", ["STAY OUT", "HIDE"], 1, "wait:1.8"), ("fly", "wait:0.5", "milo", 1100, 360, 1.2), TAIL("wait:1.0", 5), INCH("wait:2.0", 1)]),
    # ------------------------------------------------------------ OBSTACLE 3: a slice of fruit? Mango reaches out: whoosh
    S("beakhole", MC(stage=[MA(M1)], dx=60), "Maybe it is a slice of fruit! Orange, and yellow, and juicy!", who="mango", beat="obstacle3", tag="Mango: a slice of fruit",
      actors=[MA(M1)], hide=["milo"], props=[prop("ts", A.tslice, M1 + 250, 190, .55, True)],
      fx=[("face", 0.02, "mango", "happy"), ("show", "w:slice", "ts"), TAIL("w:Orange,", 5), ("hop", "w:juicy!", "mango")],
      words=[("w:slice", "FRUIT?", .2, .55, .7, "pill")]),
    S("beakhole", (1150, 290, 1300), "The beak peeks out, just a little. Mango reaches out her long arm, and... whoosh! Gone again!", beat="obstacle3", tag="Mango reaches out: whoosh",
      cam2=(1180, 290, 1150), actors=[MA(M1)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("fromto", "w:peeks", "#{p}tin-in", {"x": HIDE}, {"x": 60, "duration": .6, "ease": "back.out(1.4)"}, "the beak peeks out a little"),
          ("arm", "w:reaches", "mango", "r", -80), TIPTOE("w:reaches", 3), SLIP("w:whoosh!"), ("face", "w:whoosh!", "mango", "wow"), ("arm", "w:Gone", "mango", "r", 0), ("hop", "w:again!", "mango")],
      words=[("w:reaches", "REACH...", .54, .76, .6, "pill"), ("w:whoosh!", "WHOOSH!", .64, .14, .8, "sun")]),
    S("jungle_path", (900, 660, 1300), "Can you reach out, like Mango? Reach, reach, reach!", q=True, beat="obstacle3", tag="copy me: reach out", pause=3.0,
      cam2=(920, 650, 1600), actors=PIC,
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Reach,", "mango", "r", -80), ("arm", "w:reach,", "mango", "l", 80), ("arm", "wait:0.6", "mango", "r", -120), ("arm", "wait:0.6", "mango", "l", 120),
          ("fly", "wait:0.4", "milo", 1300, 560, 1.2), ("fly", "wait:1.8", "milo", 1220, 640, 1.0), ("arm", "wait:2.2", "mango", "r", -80), ("arm", "wait:2.2", "mango", "l", 80)],
      words=[("w:Reach,", "REACH!", .3, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .38, .62, "pill")]),
    S("beakhole", (1150, 330, 1400), "Is it a slice of fruit? Yes, or no?", q=True, beat="obstacle3", tag="question: a slice of fruit", pause=3.2,
      cam2=(1150, 340, 1710), actors=[MA(M1)], props=TREE(prop("ts", A.tslice, M1 - 260, 160, .62)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), TAIL("wait:0.5", 5), ("to", "wait:1.2", "#{p}ts", {"y": -14, "duration": .4, "yoyo": True, "repeat": 3}, "the cloud bobs")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (gentle: nobody cries, Milo stays)
    S("beakhole", MC(stage=[MA(M1)]), "Every time we come close, it hides. Maybe it does not want to be friends.", who="mango", beat="low", tag="Mango: maybe it does not want to be friends",
      actors=[MA(M1)], hide=["milo"], fx=[("face", 0.02, "mango", "sad"), ("lookat", "w:hides.", "mango", 8), ("arm", "w:friends.", "mango", "l", 30)],
      words=[("w:hides.", "IT HIDES...", .2, .55, .62, "pill"), ("w:friends.", "MAYBE NOT...", .8, .55, .56, "pill")]),
    S("beakhole", (940, 300, 1100), "It's okay, Mango. I'm right here. Let's sit, and think, together.", beat="low", tag="Milo: let's think together",
      cam2=(940, 300, 1000), actors=[MA(M1), MI(640, 300)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 720, 330, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "mango", "happy"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .64, .16, .5, "sun"), ("w:think,", "LET'S THINK!", .82, .28, .5, "pill")]),
    S("beakhole", (1000, 330, 1300), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(1000, 340, 1590), actors=[MA(M1), MI(760, 390)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:0.5", "mango", 8), ("hop", "wait:2.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: leave a berry and wait quietly
    S("beakhole", WIDE, "Mango thinks. We came very close. We were quick, and we were loud...", beat="solution", tag="Mango thinks",
      cam2=(1000, 460, 1760), actors=[MA(M1), MI(760, 230)], props=TREE(),
      fx=[IN0, ("face", 0.02, "mango", "sad"), ("lookat", "w:close.", "mango", 8), ("fly", "w:quick,", "milo", 700, 160, 1.0), ("lookat", "w:loud...", "mango", -8), TAIL("w:loud...", 5)],
      words=[("w:close.", "SO CLOSE", .32, .64, .5, "pill"), ("w:quick,", "QUICK", .5, .64, .5, "pill"), ("w:loud...", "LOUD!", .64, .64, .5, "pill")]),
    S("beakhole", MC(stage=[MA(M1)], dx=60), "I know! Let's not go so close. I will leave a yummy berry on the branch, and we will wait, very quietly.", who="mango", beat="solution", tag="Mango's idea: a berry and quiet",
      actors=[MA(M1)], hide=["milo"], props=[BULB(M1 + 200, 150)],
      fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:Let's", "mango", "happy"), ("arm", "w:berry", "mango", "r", -105), ("arm", "w:quietly.", "mango", "r", 0), ("hop", "w:wait,", "mango")],
      words=[("w:berry", "A BERRY!", .2, .5, .66, "sun"), ("w:quietly.", "SHH...", .82, .6, .7, "pill")]),
    S("jungle_path", WIDE, "Mango hurries down the tree, to the berry bush, and picks a bunch of yummy berries.", trans="cut", beat="solution", tag="Mango picks berries",
      cam2=(1000, 560, 1700), actors=[MA(200, 930), MI(400, 480)], props=[prop("bush", A28.bush, 1180, 935, 1.0), prop("bn", A.bunch, 1180, 760, .9), prop("bn2", A.bunch, 965, 880, .55, True)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.3, "mango", 680, 3.4), ("fly", 0.4, "milo", 1400, 520, 3.0), ("arm", "w:picks", "mango", "r", -100), ("hide", "w:picks", "bn"), ("show", "w:picks", "bn2"), ("hop", "w:berries.", "mango")],
      words=[("w:berry", "BERRY BUSH", .5, .22, .6, "pill"), ("w:yummy", "YUMMY BERRIES!", .5, .34, .6, "sun")]),
    S("beakhole", (1050, 330, 1300), "Back on her branch, Mango puts one berry down, near the hole. Then she sits back, far away, with Milo.", trans="cut", beat="solution", tag="the berry on the branch",
      cam2=(900, 330, 1500), actors=[MA(TOX - 340), MI(1150, 260)], props=TREE(BERRY(hidden=True)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("show", "w:berry", "be"), ("walk", "w:sits", "mango", -(TOX - 340 - M0), 3.0), ("fly", "w:sits", "milo", 880, 260, 3.0), TAIL("w:Milo.", 5)],
      words=[("w:berry", "ONE BERRY", .6, .78, .56, "sun"), ("w:away,", "FAR AWAY", .32, .78, .56, "pill")]),
    S("beakhole", (900, 320, 1300), "Now Mango and Milo sit very still, and wait. Quiet, quiet...", beat="solution", tag="quiet: they wait",
      cam2=(960, 320, 1450), actors=[MA(M0), MI(880, 260)], props=TREE(BERRY()),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("arm", "w:still,", "mango", "r", -150), ("face", "w:still,", "milo", "happy"), ("arm", "w:Quiet,", "mango", "r", -150), INCH("w:Quiet,", 1)],
      words=[("w:still,", "SHH!", .36, .78, .8, "sun"), ("w:Quiet,", "QUIET...", .6, .78, .6, "pill")]),
    S("beakhole", (1000, 330, 1300), "Can you be very quiet, and wait? Quiet, quiet, quiet.", q=True, beat="solution", tag="copy me: be quiet", pause=3.0,
      cam2=(1050, 340, 1590), actors=[MA(M0), MI(880, 260)], props=TREE(BERRY()),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("arm", "w:quiet,", "mango", "r", -150), ("fly", "wait:0.6", "milo", 900, 290, 1.2), ("fromto", "wait:1.4", "#{p}tin-in", {"x": HIDE}, {"x": 200, "duration": .8, "ease": "sine.out"}, "the beak comes out a little")],
      words=[("w:quiet,", "SHH!", .36, .78, .8, "sun"), ("wait:0.4", "YOUR TURN!", .6, .78, .6, "pill")]),
    S("beakhole", (1060, 320, 1300), "Look! Out comes the beak... and out hops a bird! He picks up the berry, with the tip of his big beak. Gulp!", beat="solution", tag="out hops a bird: the berry",
      cam2=(1080, 330, 1250), actors=[MA(M0)], props=TREE(BERRY(), TOUT()),
      fx=[("face", 0.02, "mango", "happy"), PEEK("w:Out", .7), ("to", "w:hops", "#{p}tin-in", {"opacity": 0, "duration": .05}, ""),
          ("fromto", "w:hops", "#{p}tout_w", {"x": HX - 20, "y": HY + 180, "opacity": 1}, {"x": TOX, "y": TOY, "duration": .8, "ease": "back.out(1.6)"}, "the toucan hops out onto the branch"),
          ("face", "w:hops", "mango", "wow"), ("to", "w:tip", "#{p}tout-bill", {"rotation": -14, "svgOrigin": "-40 -190", "duration": .4, "yoyo": True, "repeat": 1}, "Tiko picks up the berry"),
          ("to", "w:Gulp!", "#{p}be_w", {"opacity": 0, "duration": .2}, "the berry is gone"), THOP("w:Gulp!", 2)],
      words=[("w:bird!", "A BIRD!", .44, .14, .7, "sun"), ("w:Gulp!", "GULP!", .5, .78, .7, "pill")]),
    S("beakhole", (1050, 320, 1200), "It's a toucan! Hello, Toucan! His name is Tiko, and that hole is his home.", beat="solution", tag="reveal: Tiko the toucan",
      cam2=(1080, 320, 1100), actors=[MA(M0), MI(880, 270)], props=TREE(TOUT(False)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("hop", "w:toucan!", "mango"), THOP("w:Hello,", 2), TNOD("w:Tiko,", 3), ("hop", "w:Tiko,", "milo")],
      words=[("w:toucan!", "A TOUCAN!", .5, .12, .66, "sun"), ("w:Tiko,", "TIKO", .62, .7, .56, "pill")]),
    S("beakhole", (1050, 340, 1400), "Who has the big bright beak? The toucan, or the monkey?", q=True, beat="solution", tag="question: toucan or monkey", pause=3.2,
      cam2=(1050, 350, 1710), actors=[MA(M0)], props=TREE(TOUT(False)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("signs", "w:toucan,", ["TOUCAN", "MONKEY"], 0, "wait:1.8"), TNOD("wait:0.5", 3), TAIL("wait:1.2", 5), THOP("wait:2.2", 1)]),
    # ------------------------------------------------------------ three facts on the boards
    S("paper", (960, 520, 1560), "A toucan has a very big beak, and it is so colorful! Orange, yellow, and black.", beat="fact", tag="fact: a big colorful beak",
      cam2=(960, 530, 1480), actors=[], props=[prop("tk", A.toucan, 1180, 770, 1.6), prop("tw", A.tw, 700, 400, 1.2, True)],
      fx=[("show", "w:big", "tw"), ("to", "w:colorful!", "#{p}tk-bill", {"rotation": 8, "svgOrigin": "-40 -190", "duration": .25, "yoyo": True, "repeat": 3}, "the beak nods"),
          ("to", "w:big", "#{p}tw", {"scale": 1.25, "rotation": 20, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 7}, "the beak shines")],
      words=[("w:big", "BIG BEAK!", .32, .62, .7, "sun"), ("w:colorful!", "SO COLORFUL!", .7, .14, .6, "pill")]),
    S("paper", (960, 560, 1300), "Is a toucan's beak colorful, or plain and gray?", q=True, beat="fact", tag="question: colorful or gray", pause=3.2,
      cam2=(960, 570, 1600), actors=[], props=[prop("tk", A.toucan, 1060, 850, 1.3)],
      fx=[("signs", "w:colorful,", ["COLORFUL", "GRAY"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}tk-bird", {"y": -24, "duration": .2, "yoyo": True, "repeat": 5}, "Tiko hops")]),
    S("paper_blue", (960, 520, 1560), "Toucans eat mostly fruit. Yum, yum!", beat="fact", tag="fact: toucans eat mostly fruit",
      cam2=(960, 530, 1480), actors=[], props=[prop("tk", A.toucan, 1380, 820, 1.2), prop("fr", A.fruitrow, 700, 820, 1.0, True)],
      fx=[("show", "w:fruit.", "fr"), ("to", "w:Yum,", "#{p}tk-bill", {"rotation": 10, "svgOrigin": "-40 -190", "duration": .2, "yoyo": True, "repeat": 5}, "Tiko nods"),
          ("to", "w:Yum,", "#{p}fr-a,#{p}fr-b,#{p}fr-c", {"y": "-=20", "duration": .3, "yoyo": True, "repeat": 3, "stagger": .2}, "the fruit hops")],
      words=[("w:fruit.", "MOSTLY FRUIT!", .4, .16, .62, "sun"), ("w:Yum,", "YUM, YUM!", .4, .3, .6, "pill")]),
    S("paper_blue", (960, 560, 1300), "What does a toucan eat most? Fruit, or rocks?", q=True, beat="fact", tag="question: fruit or rocks", pause=3.2,
      cam2=(960, 570, 1600), actors=[], props=[prop("tk", A.toucan, 1320, 830, 1.0), prop("fr", A.fruitrow, 760, 830, .9)],
      fx=[("signs", "w:Fruit,", ["FRUIT", "ROCKS"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}fr-a,#{p}fr-b,#{p}fr-c", {"y": "-=18", "duration": .3, "yoyo": True, "repeat": 5, "stagger": .25}, "the fruit hops")]),
    S("paper_pink", (960, 520, 1560), "And toucans make their nests in holes in trees. That's why Tiko lives in a tree hole!", beat="fact", tag="fact: nests in tree holes",
      cam2=(960, 530, 1480), actors=[("milo", "milo", 1420, 860, .6, False, True)], props=[prop("nb", A.nestboard, 760, 980, 1.0)],
      fx=[("to", "w:holes", "#{p}nb", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the tree hole board pops"), ("hop", "w:Tiko", "milo"), ("fly", "w:tree", "milo", 1380, 760, 1.0)],
      words=[("w:holes", "A TREE HOLE!", .72, .16, .62, "sun"), ("w:nests", "NEST", .55, .5, .62, "pill")]),
    S("paper_pink", (960, 560, 1300), "Where is a toucan's nest? In a tree hole, or in the water?", q=True, beat="fact", tag="question: tree hole or water", pause=3.2,
      cam2=(960, 570, 1600), actors=[], props=[prop("nb", A.nestboard, 960, 1080, .85)],
      fx=[("signs", "w:tree", ["TREE HOLE", "WATER"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}nb", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 5}, "the board pops")]),
    # ------------------------------------------------------------ WARM ENDING: berries shared, the rhyme and the tune
    S("beakhole", (960, 330, 1500), "Mango brings the rest of her berries. One for Tiko, and one for me! Now they are friends.", trans="cut", beat="ending", tag="berries for friends",
      cam2=(1000, 340, 1350), actors=[MA(M0), MI(600, 260)], props=TREE(TOUT(False), prop("bn", A.bunch, 720, 370, .6)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("walk", "w:brings", "mango", 220, 2.0), ("fromto", "w:brings", "#{p}bn_w", {"x": 720, "y": 370}, {"x": 940, "y": 370, "duration": 2.0, "ease": "none"}, "the berries come along"),
          TNOD("w:Tiko,", 3), ("hop", "w:me!", "mango"), THOP("w:friends.", 2), ("fly", "w:friends.", "milo", 610, 240, 1.0)],
      words=[("w:Tiko,", "FOR TIKO!", .42, .16, .56, "pill"), ("w:friends.", "FRIENDS!", .45, .76, .66, "sun")]),
    S("beakhole", MC(stage=[MA(M0 + 120)]), "We waited, nice and quiet, and a new friend came out to say hello!", who="mango", beat="ending", tag="Mango: a new friend",
      actors=[MA(M0 + 120)], hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:quiet,", "mango", "r", -150), ("arm", "w:friend", "mango", "r", -105), ("arm", "w:friend", "mango", "l", 105), ("hop", "w:hello!", "mango")],
      words=[("w:quiet,", "NICE AND QUIET", .2, .5, .45, "pill"), ("w:friend", "A NEW FRIEND!", .8, .55, .45, "sun")]),
    S("beakhole", (900, 300, 1200), "Mango, that was your own idea! You were patient, and you waited.", beat="ending", tag="Milo: your own idea",
      cam2=(920, 300, 1080), actors=[MA(M0 + 120), MI(530, 300)], props=TREE(TOUT(False)),
      fx=[IN0, ("face", 0.02, "mango", "happy"), ("hop", "w:idea!", "milo"), ("fly", "w:patient,", "milo", 560, 280, 1.0), TAIL("w:waited.", 5), ("hop", "w:waited.", "mango")],
      words=[("w:idea!", "YOUR IDEA!", .56, .12, .6, "sun"), ("w:patient,", "PATIENT!", .56, .25, .6, "pill")]),
    S("jungle_picnic", WIDE, "Later, the three friends have a berry picnic, down in the jungle.", trans="cut", beat="ending", tag="the berry picnic",
      cam2=(1000, 580, 1700), actors=[MA(560, 930), MI(300, 460)], props=[prop("tk", A.toucan, 1300, 940, .9), prop("bn", A.bunch, 1060, 990, .8)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.3, "mango", 200, 2.4), ("fly", 0.4, "milo", 1000, 600, 2.6), ("to", "w:berry", "#{p}tk-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 5}, "Tiko hops")],
      words=[("w:berry", "BERRY PICNIC!", .5, .24, .62, "sun")]),
    S("jungle_picnic", MC("jungle_picnic", 1000, stage=[MA(760, 930)]), RHYME, who="mango", beat="ending", tag="the beak rhyme",
      actors=[MA(760, 930)], fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Peek-a-boo,", "mango", "l", 130), ("arm", "w:Peek-a-boo,", "mango", "r", -130), ("arm", "w:tree!", "mango", "l", 0), ("arm", "w:tree!", "mango", "r", 0),
                                 ("arm", "w:Quiet,", "mango", "r", -150), ("arm", "w:friend", "mango", "r", 0), ("hop", "w:me!", "mango"), TAIL("w:see,", 5)],
      words=[("w:Peek-a-boo,", "PEEK-A-BOO!", .24, .2, .5, "sun"), ("w:Quiet,", "QUIET, QUIET...", .76, .2, .45, "pill"), ("w:friend", "A TOUCAN FRIEND!", .76, .34, .45, "sun")]),
    S("jungle_picnic", (980, 640, 1700), who="", sing=SING_PLAY, beat="song", tag="song: the beak tune", cam2=(1000, 650, 1500),
      actors=[MA(760, 930), MI(560, 560)], props=[prop("tk", A.toucan, 1240, 940, .9), prop("bn", A.bunch, 1000, 990, .7)],
      fx=[("face", 0.02, "mango", "happy"), ("fly", TB(0), "milo", 1000, 520, 2.4), ("hop", TB(2), "mango"),
          ("to", TB(3), "#{p}tk-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 3}, "Tiko hops"), ("arm", TB(4), "mango", "r", -130), ("arm", TB(6), "mango", "r", 0),
          ("fly", TB(7), "milo", 1500, 560, 2.4), ("to", TB(8), "#{p}tk-bill", {"rotation": 10, "svgOrigin": "-40 -190", "duration": .2, "yoyo": True, "repeat": 3}, "Tiko nods"),
          ("hop", TB(10), "mango"), ("fly", TB(12), "milo", 520, 560, 1.6), ("hop", TB(14), "mango"),
          ("word", TB(0), "PEEK!", {"x": 620, "y": 360, "size": 80, "cls": "pill", "hold": 2.3}), ("word", TB(4), "QUIET!", {"x": 980, "y": 360, "size": 80, "cls": "pill", "hold": 2.3}),
          ("word", TB(8), "WAIT!", {"x": 1340, "y": 360, "size": 80, "cls": "pill", "hold": 2.3})],
      words=[(TB(12), "HELLO, TIKO!", .6, .22, .6, "sun")]),
    S("paper_blue", (960, 560, 1300), "Do you remember? What does a toucan eat most? Fruit, or sand?", q=True, beat="ending", tag="question: fruit or sand", pause=3.2,
      cam2=(960, 570, 1600), actors=[], props=[prop("tk", A.toucan, 1320, 830, 1.0), prop("fr", A.fruitrow, 760, 830, .9)],
      fx=[("signs", "w:Fruit,", ["FRUIT", "SAND"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}tk-bird", {"y": -24, "duration": .2, "yoyo": True, "repeat": 5}, "Tiko hops")]),
    S("paper_pink", (960, 560, 1300), "And where is Tiko's home? In a hole in a tree, or under a rock?", q=True, beat="ending", tag="question: tree or rock", pause=3.2,
      cam2=(960, 570, 1600), actors=[], props=[prop("nb", A.nestboard, 960, 1080, .85)],
      fx=[("signs", "w:hole", ["TREE HOLE", "ROCK"], 0, "wait:1.8"), ("to", "wait:0.5", "#{p}nb", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 5}, "the board pops")]),
    S("jungle_picnic", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 580, 1700),
      actors=[MA(760, 930), MI(560, 560)], props=[prop("tk", A.toucan, 1240, 940, .9), prop("bn", A.bunch, 1000, 990, .7)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Peek-a-boo,", "mango", "l", 130), ("hop", "w:bright,", "milo"), ("arm", "w:tree!", "mango", "l", 0), ("fly", "w:Quiet,", "milo", 480, 560, 1.6),
          ("to", "w:wait", "#{p}tk-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 3}, "Tiko hops"), ("hop", "w:me!", "mango")],
      words=[("w:Peek-a-boo,", "PEEK-A-BOO!", .55, .22, .55, "sun"), ("w:Quiet,", "QUIET, QUIET...", .55, .34, .5, "pill")]),
    S("jungle_picnic", (1000, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1020, 650, 1840),
      actors=[MA(760, 930), MI(560, 560)], props=[prop("tk", A.toucan, 1240, 940, .9), prop("bn", A.bunch, 1000, 990, .7)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", 0.6, "mango"), ("to", 1.2, "#{p}tk-bird", {"y": -26, "duration": .2, "yoyo": True, "repeat": 3}, "Tiko hops"), ("hop", 2.0, "milo"), ("fly", 2.4, "milo", 500, 560, 1.0)],
      words=[(TB(3), "YUMMY!", .5, .16, .8, "sun")]),
    S("zoo_eve", (900, 640, 1500), "What a happy day in the jungle! See you on the next adventure, friends!", trans="cut", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1400), fx=[("face", 0.02, "mango", "happy"), ("hop", "w:happy", "milo"), ("arm", "w:See", "mango", "r", -130), ("hop", "w:friends!", "mango"), ("fly", "w:next", "milo", 1240, 480, 1.2)],
      words=[("w:happy", "A HAPPY DAY!", .34, .15, .6, "sun"), ("w:See", "SEE YOU SOON!", .34, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", C("zoo_eve", "milo", "body", 760, 0, -40), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[("milo", "milo", 1180, 440, .62, False, True)],
      cam2=C("zoo_eve", "milo", "body", 1150, 0, -40),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1160, 450, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]
_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep37:score"; SHOTS[0]["score_shots"] = 2      # the beak tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: one huge orange beak poking out of the tree hole; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep37": {"place": "beakhole", "cam": (1250, 290, 760),
                "actors": [],
                "props": [(A.trunk, HX, HY, 1.0), (A.tin, HX, HY, 1.0)],
                "words": [("PEEK!", 900, 760, 190, "sun", -6)]},
}
