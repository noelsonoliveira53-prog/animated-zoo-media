"""za_ep44 - Milo's Zoo Adventures: "Who Is Gliding Between the Night Trees?" (cartoon adventure, the 3D music-and-sync process: "beat").
Night forest week: Hazel the hedgehog and a flying squirrel.
Something small sails from one tree to another in the moonlight, and Hazel wants to find out who it is. Obstacle 1: on the leafy path: is it a
leaf blowing in the wind? No: a leaf twirls and falls down to the ground; it does not sail to another tree. Obstacle 2: at the pond: is it Puff,
the little bat? No: Puff flaps her wings; the little shadow did not flap, it sailed. Obstacle 3: in the clearing: is it Milo? No: Milo is right
here, and Milo flaps his wings too. (The children see more than Hazel does: the little shadow sails between far trees each time.) Low moment:
Hazel is a little sad ("maybe I will never find out who it is"; never crying; Milo stays with her). Then Hazel has her own idea: every time, it
lands on a tree, so she waits under the big old tree, very quietly, and watches. Down glides a flying squirrel, arms and legs out wide, lifts its
tail to slow down and lands on the big tree's branch. It spreads its furry skin to show Hazel. All night they are friends. Hazel SAYS the rhyme,
the tune is played on instruments. Nobody is hurt, lost, crying or trapped: the wood is calm and moonlit, the squirrel is never chased or touched,
the children's copy-me moves are on the spot (arms out wide; flap like Puff; hands in your lap and wait quietly). The squirrel and Puff have no
voice. Changed from the premise: "not Milo's echo" became "not Milo" (Milo flaps): an echo is hard to show (as in za_ep40).

FACTS, read at the source on Dec 9 2026, about 8:55-9:00 AM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NG]   National Geographic, Flying squirrels (nationalgeographic.com/animals/mammals/facts/flying-squirrels; the reader's stored copy of Dec 9 2026,
        loaded fully; page modified May 3 2021):
   "they actually glide rather than fly."   "Flying squirrels don't have their own means of propulsion, like a bird or bat"
   "a furry membrane called the patagium that connects at their wrists down to their ankles."
   "Their eyes are large, helping these nocturnal mammals navigate the dark"   "Their long, fluffy tails stabilize their flight"
   "flipping those tails up helps them put on the brakes"   "sailing from tree to tree to avoid ground predators"
 [NWF]  National Wildlife Federation, Flying Squirrels (nwf.org Wildlife Guide, loaded fully, live):
   "they aren't capable of true powered flight that a bird or a bat can do."   "Flying squirrels glide."
   "They have a special membrane between their front and back legs that allows them to glide through the air between trees."
   "because they are nocturnal, few people ever see them."   "the tail acts as a brake upon reaching its destination."
   "Once a flying squirrel lands on a tree trunk following a flight, it promptly scurries to the other side of the trunk"
   "They are both gray-brown"; the southern's "belly fur is all white."
 [NPS]  National Park Service, Species Spotlight: Flying Squirrels (nps.gov; the reader's stored copy of Dec 6 2026, loaded fully; last updated
        Apr 10 2025): "Though technically not flying, the ability to glide"   "a loose flap of skin that spans the length of their body from
        wrists to ankles."   "They Only Come Out at Night"   "they are nocturnal by nature."   "Their large eyes have out-sized pupils ...
        gather available moon and starlight."   "after they land on a tree, they quickly scurry to the other side"
 [MDC]  Missouri Department of Conservation, Southern Flying Squirrel field guide (the reader's stored copy of Nov 27 2026, loaded fully):
   "Between its front and back legs is a loose flap of skin that the squirrel stretches out like a kite"
   "Being nocturnal, flying squirrels cover the same trees and areas at night"   "mostly gray on top and white on the bottom."
 [NC]   North Carolina Wildlife Resources Commission, Southern Flying Squirrel (the reader's stored copy of Dec 9 2026, loaded fully):
   "the cape of loose skin that stretches from its wrists to its ankles and forms the membrane on which it glides."
   "it is a nocturnal species"   "big saucer-like eyes"   "light brown and its belly is a creamy white."
 Not read: the Minnesota DNR page (the reader's fetch of its redirect was not allowed); nothing is taken from it.
 Said as facts in the film (three fact boards, questions, recap): a flying squirrel does not fly like a bird, it does not flap, it glides from
 tree to tree [NG, NWF, NPS]; to glide it spreads a furry skin that stretches from its front legs to its back legs, like a kite [NG, NWF, NPS,
 MDC, NC]; flying squirrels come out at night [NG, NWF, NPS, MDC, NC] and their big eyes help them see in the dark [NG, NPS]. In the story: it
 lifts its tail to slow down [NG "flipping those tails up ... brakes", NWF "the tail acts as a brake"] and lands on a tree [NWF, NPS]; Puff
 the bat flaps her wings [NG, NWF: a bird or bat has powered flight].
 NOT said as facts: how far it glides, what it eats, predators, kinds of flying squirrels, the climbing back up (only an MDC page description
 says it; the film shows the squirrel gliding again as the story's, without saying how it got up). "Wheee" and "flap, flap" are the story's words.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep06                # Puff the little bat (rig "bat")
import art_za_ep13 as A13         # think_bulb
import art_za_ep17 as A17         # the night-wood places (leafwood, logglade), kit.PT["hedgehog"], skycard
import art_za_ep29 as A29         # moonpond
import art_za_ep40 as A40         # owlwood (the big old tree with its branch), windgust
import art_za_ep44 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-za_ep43."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    lo = min([w[3] for w in ws if not str(w[0]).startswith("~")] or [1]); up = max(0, .2 - lo)
    for w in ws:
        w = list(w); fx, fy = w[2], w[3] + up
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep44", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Who Is Gliding Between the Night Trees?", "thumb_text": "WHEEE!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is gliding between the night trees? Something small sails from one tree to another in the moonlight, and Hazel the hedgehog "
                      "wants to find out who it is. Is it a leaf blowing in the wind? Puff the little bat? Milo? Every time Hazel looks up, it has "
                      "landed on another tree... Then Hazel has her very own idea. A gentle night forest adventure for ages 2-6 about waiting and "
                      "watching, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a flying squirrel does not fly like a bird but glides from tree to tree, that it spreads a furry skin between its "
                      "front and back legs to glide, like a kite, and that flying squirrels come out at night and have big eyes that help them see in "
                      "the dark.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Flying squirrels); National Wildlife Federation (Flying Squirrels); "
                      "National Park Service (Species Spotlight: Flying Squirrels); Missouri Department of Conservation (Southern Flying Squirrel); "
                      "North Carolina Wildlife Resources Commission (Southern Flying Squirrel)."),
      "tags": ["flying squirrel", "flying squirrel for kids", "flying squirrel cartoon", "how do flying squirrels glide", "night animals for kids",
               "nocturnal animals for kids", "hedgehog for kids", "hedgehog cartoon", "forest animals for kids", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GN, GL, GP, GG, GO, GW = 945, 945, 948, 945, 945, 945      # where feet stand: nightforest, leafwood, moonpond, logglade, owlwood, glidewood
BR = 600                                                   # the top of the big old tree's branch in owlwood
HZ = lambda x, y=945, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
PF = lambda x=1000, y=560, s=.4: ("puff", "bat", x, y, s, False)
STAGES = {
    "glidewood": [HZ(860, GW), MI(1160, 640)],
    "nightforest": [HZ(520), MI(980, 620)],
    "leafwood": [HZ(420, GL), MI(1000, 600)],
    "moonpond": [HZ(360, GP), MI(1100, 560), PF()],
    "logglade": [HZ(560, GG), MI(1060, 600)],
    "owlwood": [HZ(880, GO), MI(460, 620)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=780, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)        # Hazel's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

LAND = (1060, BR)                                  # where the squirrel sits on the big old tree's branch (owlwood)
SQ = lambda x=LAND[0], y=LAND[1], s=.7, hidden=False: prop("sq", A.squirrel, x, y, s, hidden)
GL_ = lambda pid, x, y, s=1.0, dark=False: prop(pid, (lambda q: A.glider(q, True)) if dark else A.glider, x, y, s, True)
WIND = lambda x=1100, y=700, s=1.0: prop("wg", A40.windgust, x, y, s, True)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
UPLOOK = lambda at, deg=-14: ("lookat", at, "hazel", deg)
SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)


def GLIDE(at, pid, dx, dy, d=2.2, fade=True):
    """a glider prop (placed hidden at its start) shows, sails dx, dy along a soft curve and, at a trunk, is gone round the other side of it"""
    out = [("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": .15}, "something small sails between the trees"),
           ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, ""),
           ("to", at, "#{p}%s_w" % pid, {"y": "+=%d" % dy, "duration": d, "ease": "sine.in"}, "")]
    if fade: out.append(("to", (at + d - .05) if isinstance(at, (int, float)) else at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .2, "delay": 0 if isinstance(at, (int, float)) else d - .05}, ""))
    return out


def FLAP(at, n=9): return [("to", at, "#{p}puff-wl,#{p}puff-wr", {"scaleY": .55, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Puff flaps her wings")]
def MFLAP(at, n=5): return [("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")]
def BLINK(at, pid="sq"): return [("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08}]}, "the squirrel blinks")]
def SKIN(at, pid="g", n=3): return [("to", at, "#{p}%s-skin" % pid, {"scaleX": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": n}, "the furry skin stretches out")]
def SQ_IN(at): return [("to", at, "#{p}sq_w", {"opacity": 1, "duration": .25}, "the flying squirrel sits on the branch")]
def LEAF(at): return [("show", at, "lf"), ("to", at, "#{p}lf-leaf", {"keyframes": [{"x": -60, "y": 80, "rotation": 40, "duration": .6}, {"x": 40, "y": 160, "rotation": -30, "duration": .6},
                                                                                  {"x": -40, "y": 250, "rotation": 30, "duration": .6}, {"x": 20, "y": 330, "rotation": 0, "duration": .5}],
                                                                    "transformOrigin": "50% 50%", "ease": "sine.inOut"}, "the leaf twirls and falls down")]
def GUST(at): return [("show", at, "wg"),
                      ("to", at, "#{p}wg-w1,#{p}wg-w2,#{p}wg-w3", {"x": 160, "duration": 2.0, "ease": "sine.inOut"}, "the wind blows"),
                      ("to", at, "#{p}wg-lv0,#{p}wg-lv2", {"x": 200, "y": 160, "rotation": 160, "transformOrigin": "50% 50%", "duration": 2.2, "ease": "sine.inOut"}, "leaves fall"),
                      ("to", at, "#{p}wg-lv1,#{p}wg-lv3", {"x": 160, "y": 200, "rotation": -140, "transformOrigin": "50% 50%", "duration": 2.4, "ease": "sine.inOut"}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-43; score_za_ep44 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # wheee, wheee, from tree to tree, a little squirrel sailing free (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # arms out wide, it glides at night, a flying squirrel, what a sight (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Wheee, wheee, from tree to tree, a little squirrel, sailing free! Arms out wide, it glides at night. A flying squirrel, what a sight!"

HOOK = [HZ(880, GW)]
TREE = [HZ(880, GO), MI(460, 620)]
MEET = [HZ(880, GO), MI(460, 640)]
GLADE = [HZ(560, GG), MI(1060, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: something small sails from one tree to another
    S("glidewood", (960, 700, 1560), "Who is gliding between the night trees? Look! Something small sails from one tree, all the way to another!", beat="hook", tag="hook: something sails between the trees",
      cam2=(980, 690, 1400), actors=HOOK, hide=["milo"], props=[GL_("g1", 600, 400, .7, True), GL_("g2", 600, 400, .7, True)],
      fx=[("face", 0.02, "hazel", "wow"), SCURRY(0.1, -60, 1.0), UPLOOK("w:Look!", -14), ("face", "w:another!", "hazel", "happy")] + GLIDE(0.2, "g1", 900, 150, 2.8) + GLIDE("w:sails", "g2", 900, 150, 2.8),
      words=[("w:gliding", "WHO?", .5, .5, .8, "sun"), ("w:another!", "TREE TO TREE!", .5, .62, .6, "pill")]),
    S("glidewood", (960, 700, 1500), "Did it sail from tree to tree? Yes, or no?", q=True, beat="hook", tag="question: tree to tree", pause=3.2,
      cam2=(960, 680, 1840), actors=HOOK, hide=["milo"], props=[GL_("g3", 1480, 520, .7, True)],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -14), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + GLIDE("w:sail", "g3", -860, 100, 2.6)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Hazel wants to find out who it is
    S("nightforest", WIDE, "Hello, I'm Milo! This is Hazel, the hedgehog. Hazel is awake at night. And look! Something sails by!", trans="cut", beat="goal", tag="Milo and Hazel in the night forest",
      cam2=(960, 580, 1760), actors=[HZ(420, GN), MI(1000, 620)], props=[GL_("g4", 300, 260, .5, True)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "hazel", "happy"), SCURRY("w:Hazel,", 160, 1.4), ("fly", "w:awake", "milo", 1100, 600, 1.6), UPLOOK("w:Something", -14)]
         + GLIDE("w:look!", "g4", 1400, 140, 2.6),
      words=[("w:Hazel,", "HAZEL", .3, .5, .6, "pill"), ("w:sails", "LOOK!", .34, .3, .7, "sun")]),
    S("nightforest", CH("nightforest", stage=[HZ(580, GN)]), "Something small sailed from tree to tree! Who is it? I want to find out!", who="hazel", beat="goal", tag="Hazel: I want to find out",
      actors=[HZ(580, GN)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:sailed", -14), ("lookat", "w:want", "hazel", 0), ("face", "w:want", "hazel", "happy"), ("nod", "w:find", "hazel")],
      words=[("w:Who", "WHO?", .74, .22, .9, "sun"), ("w:find", "LET'S FIND OUT!", .72, .4, .52, "pill")]),
    S("nightforest", (760, 700, 1300), "Can you sail, like the little shadow? Stretch your arms out wide, and say, wheee!", q=True, beat="goal", tag="copy me: arms out wide", pause=3.0,
      cam2=(760, 700, 1600), actors=[HZ(580, GN), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "happy"), ("to", "w:wide,", "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .4, "yoyo": True, "repeat": 3}, "Milo spreads his wings"),
          ("hop", "w:wheee!", "hazel"), ("hop", "wait:1.0", "milo"), ("hop", "wait:2.0", "hazel")],
      words=[("w:wide,", "ARMS OUT WIDE!", .42, .22, .56, "sun"), ("wait:0.4", "YOUR TURN!", .42, .36, .62, "pill")]),
    S("nightforest", (760, 680, 1400), "Where did the little shadow sail? Up in the trees, or in the pond?", q=True, beat="goal", tag="question: trees or pond", pause=3.2,
      cam2=(760, 680, 1720), actors=[HZ(580, GN), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:trees,", ["TREES", "POND"], 0, "wait:1.8"), ("hop", "wait:0.8", "hazel")]),
    # ------------------------------------------------------------ OBSTACLE 1: the leafy path: is it a leaf? No: a leaf twirls and falls down
    S("leafwood", WIDE, "First, Hazel looks along the leafy path. Maybe it was a leaf, blowing in the wind!", trans="cut", beat="obstacle1", tag="the leafy path",
      cam2=(900, 600, 1700), actors=[HZ(260, GL), MI(1000, 600)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.3, 340, 3.0), ("fly", "w:Maybe", "milo", 1200, 620, 1.6), UPLOOK("w:leaf,", -10)],
      words=[("w:path.", "THE LEAFY PATH", .44, .24, .52, "pill"), ("w:leaf,", "A LEAF?", .44, .36, .62, "sun")]),
    S("leafwood", (1100, 640, 1500), "The wind blows. A leaf twirls, and twirls, and falls down to the ground. It does not sail to a tree.", beat="obstacle1", tag="a leaf falls down",
      cam2=(1140, 640, 1340), actors=[HZ(700, GL), MI(1200, 620)], hide=["milo"], props=[WIND(1260, 560), prop("lf", A.leaffall, 1240, 420, 1.0, True), GL_("g5", 560, 290, .36, True)],
      fx=[("face", 0.02, "hazel", "wow")] + GUST(0.1) + LEAF("w:twirls,:1") + [UPLOOK("w:leaf", -10), ("lookat", "w:ground.", "hazel", 6), ("face", "w:not", "hazel", "happy")] + GLIDE("w:not", "g5", 1100, 100, 2.2),
      words=[("w:twirls,:1", "TWIRL!", .42, .24, .8, "sun"), ("w:down", "DOWN, DOWN", .42, .36, .5, "pill")]),
    S("leafwood", (960, 640, 1400), "What does a leaf do? Fall down, or sail to a tree?", q=True, beat="obstacle1", tag="question: fall or sail", pause=3.2,
      cam2=(960, 640, 1720), actors=[HZ(600, GL)], hide=["milo"], props=[prop("lf", A.leaffall, 1250, 470, .9)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Fall", ["FALL", "SAIL"], 0, "wait:1.8"), UPLOOK("wait:0.6", -8)] + LEAF("w:leaf")[1:]),
    S("leafwood", CH("leafwood", stage=[HZ(600, GL)]), "Look, there it goes again, up in the trees! But it's not a leaf.", who="hazel", beat="obstacle1", tag="Hazel: not a leaf",
      actors=[HZ(600, GL)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:there", -14), ("lookat", "w:not", "hazel", 0), ("nod", "w:leaf.", "hazel")],
      words=[("w:again,", "THERE IT GOES!", .72, .22, .56, "sun"), ("w:not", "NOT A LEAF", .72, .38, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the pond: is it Puff the little bat? No: Puff flaps her wings
    S("moonpond", WIDE, "Next, Hazel goes to the pond. Look! It's Puff, the little bat. Maybe it was Puff!", trans="cut", beat="obstacle2", tag="Puff at the pond",
      cam2=(760, 620, 1600), actors=[HZ(200, GP), MI(1100, 560), PF(760, 520)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.3, 160, 2.0), ("fly", "w:Puff,:1", "milo", 1180, 600, 1.6), ("face", "w:Puff,:1", "hazel", "wow"), ("fly", "w:Puff,:1", "puff", 820, 480, 1.4)]
         + FLAP("w:Puff,:1", 13),
      words=[("w:pond.", "THE POND", .34, .3, .6, "pill"), ("w:Puff!", "PUFF?", .34, .42, .7, "sun")]),
    S("moonpond", (700, 700, 1400), "Puff flaps her wings. Flap, flap, flap! But the little shadow did not flap. It sailed!", beat="obstacle2", tag="Puff flaps",
      cam2=(720, 700, 1250), actors=[HZ(420, GP), PF(820, 660)], hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy"), ("fly", 0.2, "puff", 900, 650, 2.0)] + FLAP("w:flaps", 15) + FLAP("w:flap!", 7) + [("nod", "w:not", "hazel"), UPLOOK("w:not", -12)],
      words=[("w:Flap,:1", "FLAP, FLAP!", .32, .3, .7, "sun"), ("w:not", "NO FLAPPING", .32, .42, .5, "pill")]),
    S("moonpond", (780, 780, 1300), "Can you flap, like Puff? Flap, flap, flap!", q=True, beat="obstacle2", tag="copy me: flap like Puff", pause=3.0,
      cam2=(780, 770, 1600), actors=[HZ(360, GP), PF(880, 640), MI(1240, 740)],
      fx=[("face", 0.02, "hazel", "happy")] + FLAP("w:flap,:1", 9) + MFLAP("w:Flap,:1") + FLAP("wait:0.4", 15) + [("hop", "wait:0.6", "hazel"), ("hop", "wait:1.8", "milo")],
      words=[("w:Flap,:1", "FLAP, FLAP!", .32, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .32, .38, .6, "pill")]),
    S("moonpond", (760, 640, 1500), "Did you see the little shadow, up in the trees? Yes, or no?", q=True, beat="obstacle2", tag="question: did you see it", pause=3.2,
      cam2=(760, 640, 1830), actors=[HZ(360, GP), PF(1000, 700)], props=[GL_("g6", 120, 380, .4, True)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + FLAP(0.2, 5) + GLIDE("w:shadow,", "g6", 1100, 90, 2.4)),
    # ------------------------------------------------------------ OBSTACLE 3: the clearing: is it Milo? No: Milo is right here, and Milo flaps too
    S("logglade", (900, 600, 1600), "Then Hazel looks at Milo. Maybe it was Milo! But Milo is right here. And Milo flaps his wings, too.", trans="cut", beat="obstacle3", tag="is it Milo?",
      cam2=(940, 620, 1400), actors=GLADE,
      fx=[("face", 0.02, "hazel", "happy"), ("fly", "w:Milo!", "milo", 1060, 640, 1.0), UPLOOK("w:Milo!", -8), ("hop", "w:here.", "milo")] + MFLAP("w:flaps", 7) + [("face", "w:too.", "hazel", "wow")],
      words=[("w:Milo!", "MILO?", .36, .24, .7, "sun"), ("w:flaps", "FLAP, FLAP!", .3, .38, .6, "pill")]),
    S("logglade", CH("logglade", stage=GLADE), "It's not you, Milo. You flap. The little shadow keeps its arms out wide, and sails!", who="hazel", beat="obstacle3", tag="Hazel: not you, Milo",
      actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:Milo.", "hazel"), UPLOOK("w:shadow", -12), ("lookat", "w:sails!", "hazel", 0)],
      words=[("w:Milo.", "NOT MILO!", .72, .22, .6, "pill"), ("w:wide,", "ARMS OUT WIDE", .72, .38, .5, "sun")]),
    S("logglade", (900, 640, 1400), "Was the little shadow Milo? Yes, or no?", q=True, beat="obstacle3", tag="question: was it Milo", pause=3.2,
      cam2=(900, 640, 1720), actors=[HZ(560, GG), MI(1060, 740)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("hop", "wait:0.8", "milo")]),
    # ------------------------------------------------------------ LOW MOMENT: Hazel a little sad (gentle: nobody cries, Milo stays)
    S("logglade", (800, 660, 1400), "Not a leaf. Not Puff. Not Milo. Hazel feels a little sad.", beat="low", tag="Hazel a little sad",
      cam2=(820, 670, 1240), actors=GLADE,
      fx=[("face", 0.02, "hazel", "sad"), ("fly", "w:Milo.", "milo", 1000, 660, 1.4), ("lookat", "w:sad.", "hazel", 10)],
      words=[("w:sad.", "A LITTLE SAD", .36, .26, .6, "pill")]),
    S("logglade", CH("logglade", stage=GLADE), "Maybe I will never find out who it is.", who="hazel", beat="low", tag="Hazel: maybe never",
      actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "sad"), ("lookat", "w:Maybe", "hazel", 12)],
      words=[("w:never", "MAYBE NOT...", .72, .24, .62, "pill")]),
    S("logglade", (860, 660, 1200), "It's okay, Hazel. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 670, 1100), actors=[HZ(560, GG), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "sad"), ("fly", 0.2, "milo", 1000, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "hazel", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .4, .22, .62, "sun"), ("w:think,", "LET'S THINK!", .4, .34, .58, "pill")]),
    S("logglade", (800, 660, 1300), "How does Hazel feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(800, 660, 1600), actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "hazel", 10)]),
    # ------------------------------------------------------------ SOLUTION: Hazel's own idea: it always lands on a tree: wait under the big tree and watch
    S("logglade", CH("logglade", 900, 160, 0, stage=GLADE), "I know! Every time, it lands on a tree. I will wait under the big tree, very quietly, and watch!", who="hazel", beat="solution", tag="Hazel's idea: wait and watch",
      actors=GLADE, hide=["milo"], props=[BULB(840, 720)],
      fx=[("face", 0.02, "hazel", "wow"), ("show", "w:know!", "bulb"), UPLOOK("w:lands", -14), ("face", "w:wait", "hazel", "happy"), ("lookat", "w:wait", "hazel", 0), ("nod", "w:quietly,", "hazel"), UPLOOK("w:watch!", -10)],
      words=[("w:lands", "IT LANDS!", .74, .22, .6, "sun"), ("w:quietly,", "WAIT AND WATCH", .74, .36, .48, "pill")]),
    S("owlwood", WIDE, "So Hazel waits under the big old tree. She is very, very quiet. She watches, and waits.", trans="cut", beat="solution", tag="Hazel under the big old tree",
      cam2=(1000, 560, 1640), actors=[HZ(780, GO), MI(460, 620)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.2, 100, 1.6), ("fly", "w:quiet.", "milo", 470, 680, 1.6), UPLOOK("w:watches,", -12), UPLOOK("w:waits.", -16)],
      words=[("w:quiet.", "VERY QUIET...", .46, .32, .6, "pill"), ("w:watches,", "WATCH...", .62, .45, .6, "sun")]),
    S("owlwood", (760, 700, 1300), "Can you wait quietly, like Hazel? Hands in your lap. Very, very quiet. Now watch the tree!", q=True, beat="solution", tag="copy me: wait quietly", pause=3.0,
      cam2=(760, 690, 1600), actors=[HZ(880, GO), MI(500, 730)],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK("w:watch", -14), ("face", "w:Very,", "milo", "wow"), ("hop", "wait:2.0", "milo")],
      words=[("w:lap.", "HANDS IN YOUR LAP", .58, .2, .48, "sun"), ("wait:0.4", "YOUR TURN!", .58, .32, .62, "pill")]),
    S("owlwood", (900, 600, 1800), "And down it comes! Wheee! It glides, with its arms out wide. It lifts its tail to slow down, and lands on the big tree!", beat="solution", tag="down it glides onto the branch",
      cam2=(960, 600, 1600), actors=TREE, hide=["milo"], props=[GL_("g", -250, 330, .62), SQ(hidden=True)],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:comes!", -16)] + GLIDE("w:comes!", "g", 1310, 230, 4.0, fade=False)
         + [("to", "w:tail", "#{p}g-tail", {"scaleY": .55, "rotation": 20, "svgOrigin": "0 90", "duration": .5}, "it lifts its tail to slow down"),
            ("to", "w:lands", "#{p}g_w", {"opacity": 0, "duration": .2}, "")] + SQ_IN("w:lands") + [("face", "w:lands", "hazel", "happy")],
      words=[("w:Wheee!", "WHEEE!", .3, .3, .8, "sun"), ("w:lands", "LANDS!", .3, .44, .7, "pill")]),
    S("owlwood", (1000, 600, 1500), "Where did it land? On the tree, or in the pond?", q=True, beat="solution", tag="question: tree or pond", pause=3.2,
      cam2=(1000, 600, 1840), actors=TREE, hide=["milo"], props=[SQ()],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -16), ("signs", "w:tree,", ["TREE", "POND"], 0, "wait:1.8")] + BLINK("wait:0.6") + BLINK("wait:1.6")),
    S("owlwood", (1060, 470, 900), "It's a flying squirrel! A little squirrel, with big, dark eyes.", beat="solution", tag="it's a flying squirrel",
      cam2=(1060, 480, 760), actors=TREE, hide=["milo", "hazel"], props=[SQ()],
      fx=BLINK("w:squirrel!") + BLINK("w:eyes.") + [("to", "w:little", "#{p}sq-tail", {"rotation": -8, "svgOrigin": "-40 -20", "duration": .3, "yoyo": True, "repeat": 3}, "its tail wiggles")],
      words=[("w:squirrel!", "A FLYING SQUIRREL!", .5, .22, .5, "sun"), ("w:eyes.", "BIG EYES!", .76, .5, .6, "pill")]),
    S("owlwood", CH("owlwood", stage=MEET), "Hello, flying squirrel! You sail from tree to tree! I found you!", who="hazel", beat="solution", tag="Hazel: hello, flying squirrel",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("nod", "w:Hello,", "hazel"), ("hop", "w:found", "hazel")],
      words=[("w:Hello,", "HELLO!", .72, .22, .7, "sun"), ("w:found", "FOUND YOU!", .72, .38, .6, "pill")]),
    S("owlwood", CH("owlwood", stage=MEET), "Look, Milo! Big, dark eyes! And it's awake at night, just like me!", who="hazel", beat="solution", tag="Hazel: big dark eyes",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -16), ("face", "w:awake", "hazel", "happy"), ("nod", "w:me!", "hazel")],
      words=[("w:Big,", "BIG EYES!", .72, .22, .66, "sun"), ("w:awake", "AWAKE AT NIGHT", .72, .38, .48, "pill")]),
    S("owlwood", (1060, 480, 1100), "The flying squirrel spreads its arms and legs. Look! A furry skin stretches out, like a kite!", beat="solution", tag="it spreads its furry skin",
      cam2=(1060, 470, 960), actors=TREE, hide=["milo", "hazel"], props=[SQ(), prop("g", A.glider, 1060, 525, .62, True)],
      fx=[("to", "w:spreads", "#{p}sq_w", {"opacity": 0, "duration": .25}, "the squirrel spreads out"), ("to", "w:spreads", "#{p}g_w", {"opacity": 1, "duration": .25}, "")] + SKIN("w:skin"),
      words=[("w:skin", "FURRY SKIN!", .26, .36, .5, "sun"), ("w:kite!", "LIKE A KITE!", .26, .5, .5, "pill")]),
    S("owlwood", (960, 560, 1500), "Who was gliding between the night trees? A flying squirrel, or a fish?", q=True, beat="solution", tag="question: squirrel or fish", pause=3.2,
      cam2=(960, 560, 1840), actors=MEET, hide=["milo"], props=[SQ()],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("signs", "w:squirrel,", ["SQUIRREL", "FISH"], 0, "wait:1.8")] + BLINK("wait:0.8")),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "A flying squirrel does not fly like a bird. It does not flap. It glides, from tree to tree!", beat="fact", tag="fact: it glides, it does not fly",
      cam2=(960, 550, 1440), props=[prop("gp", A.glidepath, 640, 640, .9), prop("gf", A.glider, 1420, 520, .9)],
      fx=[("to", "w:flap.", "#{p}gf_w", {"rotation": -4, "duration": .3, "yoyo": True, "repeat": 3}, "the glider tips"),
          ("to", "w:glides,", "#{p}gp-arc", {"strokeDashoffset": -88, "duration": 2.0, "ease": "none"}, "the dashed path runs from tree to tree"),
          ("to", "w:glides,", "#{p}gf_w", {"x": "+=40", "y": "+=24", "duration": 1.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "")],
      words=[("w:flap.", "NO FLAPPING", .74, .74, .42, "pill"), ("w:glides,", "IT GLIDES!", .34, .26, .6, "sun")]),
    S("paper_blue", (960, 600, 1300), "Does a flying squirrel flap, or glide?", q=True, beat="fact", tag="question: flap or glide", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("gf", A.glider, 960, 660, .8)],
      fx=[("signs", "w:flap,", ["FLAP", "GLIDE"], 1, "wait:1.8"), ("to", "w:squirrel", "#{p}gf_w", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "it glides gently")]),
    S("paper", (960, 540, 1560), "To glide, it spreads a furry skin. The skin stretches from its front legs, to its back legs, like a kite!", beat="fact", tag="fact: the furry skin",
      cam2=(960, 550, 1440), props=[prop("gf", A.glider, 700, 560, 1.3)],
      fx=SKIN("w:spreads", "gf") + [("to", "w:front", "#{p}gf-skin", {"opacity": .75, "duration": .25, "yoyo": True, "repeat": 3}, "the skin glows from front legs to back legs")],
      words=[("w:skin.", "FURRY SKIN!", .72, .3, .5, "sun"), ("w:front", "FRONT LEGS", .72, .44, .44, "pill"), ("w:back", "BACK LEGS", .72, .56, .44, "pill"), ("w:kite!", "LIKE A KITE!", .72, .7, .44, "sun")]),
    S("paper", (960, 600, 1300), "What helps a flying squirrel glide? Its furry skin, or its little nose?", q=True, beat="fact", tag="question: skin or nose", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("gf", A.glider, 960, 660, .8)],
      fx=[("signs", "w:skin,", ["SKIN", "NOSE"], 0, "wait:1.8")] + SKIN("w:glide?", "gf", 5)),
    S("paper_pink", (960, 540, 1560), "Flying squirrels come out at night. And their big eyes help them see in the dark!", beat="fact", tag="fact: out at night, big eyes",
      cam2=(960, 550, 1440), props=[prop("sf", A.squirrel, 620, 790, 1.4), prop("skn", lambda q: A17.skycard(q, True), 1400, 470, .85)],
      fx=[("to", "w:night.", "#{p}skn", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the night card pulses"),
          ("to", "w:eyes", "#{p}sf-eyeL,#{p}sf-eyeR", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "its big eyes pulse")],
      words=[("w:night.", "OUT AT NIGHT", .74, .7, .44, "sun"), ("w:eyes", "BIG EYES!", .36, .26, .6, "pill")]),
    S("paper_pink", (960, 600, 1300), "When do flying squirrels come out? In the day, or at night?", q=True, beat="fact", tag="question: day or night", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sf", A.squirrel, 960, 800, 1.1)],
      fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8")] + BLINK("w:come", "sf") + BLINK("wait:1.0", "sf")),
    # ------------------------------------------------------------ WARM ENDING: friends in the moonlight; the rhyme and the tune
    S("owlwood", WIDE, "All night long, Hazel and the flying squirrel are friends. It glides again, wheee, and lands on the big tree!", trans="cut", beat="ending", tag="friends all night",
      cam2=(980, 560, 1700), actors=MEET, props=[GL_("g7", -160, 160, .55), SQ(hidden=True)],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("fly", 0.3, "milo", 470, 660, 1.6), ("hop", "w:friends.", "hazel")]
         + GLIDE("w:glides", "g7", 1220, 400, 2.4, fade=False) + [("to", "w:lands", "#{p}g7_w", {"opacity": 0, "duration": .2}, "")] + SQ_IN("w:lands") + [("hop", "w:lands", "hazel")],
      words=[("w:friends.", "FRIENDS!", .36, .24, .7, "sun"), ("w:wheee,", "WHEEE!", .36, .38, .6, "pill")]),
    S("owlwood", CH("owlwood", stage=MEET), "Hooray! I have a new friend! Waiting quietly, and watching, was the best way!", who="hazel", beat="ending", tag="Hazel: a new friend",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:Hooray!", "hazel"), UPLOOK("w:friend!", -16), ("hop", "w:best", "hazel")],
      words=[("w:Hooray!", "HOORAY!", .72, .22, .8, "sun"), ("w:best", "THE BEST WAY!", .72, .38, .56, "pill")]),
    S("owlwood", CH("owlwood", 900, 160, 0, stage=MEET), RHYME, who="hazel", beat="ending", tag="the squirrel rhyme",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), UPLOOK("w:Wheee,:1", -14), ("nod", "w:tree,:2", "hazel"), ("lookat", "w:Arms", "hazel", 0), ("nod", "w:night.", "hazel"), UPLOOK("w:flying", -16)],
      words=[("w:Wheee,:1", "WHEEE!", .74, .22, .7, "sun"), ("w:Arms", "ARMS OUT WIDE!", .74, .34, .46, "pill"), ("w:sight!", "WHAT A SIGHT!", .74, .46, .48, "sun")]),
    S("owlwood", (960, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the squirrel tune", cam2=(900, 640, 1500),
      actors=MEET, props=[SQ()],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("fly", TB(1), "milo", 470, 600, 2.4), ("nod", TB(4), "hazel"), ("fly", TB(7.5), "milo", 520, 680, 2.2),
          ("hop", TB(10), "hazel"), ("fly", TB(11), "milo", 470, 640, 1.6), ("hop", TB(14), "hazel")]
         + BLINK(TB(2)) + BLINK(TB(9))
         + [("to", TB(6), "#{p}sq-tail", {"rotation": -8, "svgOrigin": "-40 -20", "duration": .3, "yoyo": True, "repeat": 3}, "its tail wiggles"),
            ("word", TB(0), "WHEEE!", {"x": 830, "y": 330, "size": 70, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "ARMS OUT WIDE!", {"x": 830, "y": 330, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "WHAT A SIGHT!", {"x": 780, "y": 350, "size": 50, "cls": "pill", "hold": 1.9})]),
    S("owlwood", MC("owlwood", 820, stage=MEET), "Hazel, you waited, and you watched. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=MEET, hide=["hazel"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:waited,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .7, .24, .7, "sun")]),
    S("owlwood", (900, 600, 1400), "Do you remember? How did Hazel find the flying squirrel? Waiting quietly, or running fast?", q=True, beat="ending", tag="question: quiet or fast", pause=3.2,
      cam2=(900, 600, 1720), actors=MEET, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Waiting", ["QUIET", "FAST"], 0, "wait:1.8"), ("hop", "wait:1.0", "hazel")]),
    S("paper", (960, 600, 1300), "And how does a flying squirrel go from tree to tree? It glides, or it swims?", q=True, beat="ending", tag="question: glides or swims", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("gf", A.glider, 960, 660, .8)],
      fx=[("signs", "w:glides,", ["GLIDES", "SWIMS"], 0, "wait:1.8"), ("to", "w:tree?", "#{p}gf_w", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "it glides gently")]),
    S("owlwood", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(980, 560, 1700),
      actors=[HZ(880, GO), MI(500, 780)], props=[SQ()],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("hop", "w:from", "milo"), ("nod", "w:Arms", "hazel"), ("hop", "w:flying", "hazel")] + BLINK("w:night."),
      words=[("w:Wheee,:1", "WHEEE!", .36, .26, .5, "sun"), ("w:Arms", "ARMS OUT WIDE!", .36, .36, .42, "pill"), ("w:sight!", "WHAT A SIGHT!", .36, .46, .44, "sun")]),
    S("owlwood", (980, 580, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(980, 580, 1400),
      actors=MEET, props=[SQ()],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("hop", 0.6, "hazel"), ("fly", 1.0, "milo", 470, 640, 1.8), ("hop", 3.2, "hazel")] + BLINK(1.4),
      words=[(TB(3), "FRIENDS!", .3, .34, .8, "sun")]),
    S("owlwood", (900, 580, 1600), "What a quiet, starry night, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(920, 580, 1800), actors=[HZ(880, GO), MI(500, 780)], props=[SQ()],
      fx=[("face", 0.02, "hazel", "happy"), ("face", "w:starry", "milo", "happy"), ("hop", "w:See", "hazel"), ("face", "w:new", "milo", "wow")] + BLINK("w:adventure,"),
      words=[("w:friend!", "A NEW FRIEND!", .38, .26, .56, "sun"), ("w:See", "SEE YOU SOON!", .38, .38, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep44:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# feet above the caption band (IMPROVE Dec 9: a two-line caption never sits on legs or feet): on the night places, wherever Hazel is in the
# picture, each camera's middle is low enough that her feet end at 78% of the frame height or higher
NIGHT = {"glidewood", "nightforest", "leafwood", "moonpond", "logglade", "owlwood"}
for _s in SHOTS:
    if _s["place"] not in NIGHT or "hazel" in _s["hide"]: continue
    _hz = [a for a in (_s["actors"] if _s["actors"] is not None else STAGES[_s["place"]]) if a[0] == "hazel"]
    if not _hz: continue
    _fy = _hz[0][3]
    for _k in ("cam", "cam2"):
        _c = _s[_k]
        if isinstance(_c, tuple): _s[_k] = (_c[0], max(_c[1], round(_fy - .1575 * _c[2])), _c[2])

# thumbnail (thumb.py): the promise: a small squirrel gliding with its skin spread wide under a big moon; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep44": {"place": "glidewood", "cam": (960, 420, 1300),
                "actors": [("hedgehog", 520, 925, .8, False, "")],
                "props": [(A.glider, 1040, 380, 1.2)],
                "words": [("WHEEE!", 1360, 860, 150, "sun", -4)]},
}
