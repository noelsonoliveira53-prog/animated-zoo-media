"""za_ep40 - Milo's Zoo Adventures: "Who Says Hoo-Hoo in the Night Forest?" (cartoon adventure, the 3D music-and-sync process: "beat").
Night forest week: Hazel the hedgehog and an owl.
A soft hoo-hoo comes from the dark trees, and Hazel wants to meet whoever says it. Obstacle 1: on the leafy path: is it the wind in the leaves?
No: the wind says whoosh. Obstacle 2: at the pond: is it the frog? No: the frog says ribbit. Obstacle 3: in the clearing Milo tries: hoo, hoo!
But Milo's hoo-hoo is little and squeaky; the one in the forest is soft and deep. (The children see more than Hazel does: two big round eyes
blink high up in a far tree each time.) Low moment: Hazel is a little sad ("maybe I will never meet my hoo-hoo friend"; never crying; Milo stays
with her). Then Hazel has her own idea: the hoo-hoo comes from up high, so she sits by the big old tree, very quietly, and looks up. Two big
round eyes look back from the tree hole, and an owl comes out onto her branch. It turns its head very far round to look at Hazel. All night they
are friends. Hazel SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped: the wood is calm and moonlit, the
owl is friendly and is never chased or touched, the children's copy-me moves are on the spot (a hand by your ear and listen; hop like the frog;
be quiet and look up). The owl and the frog have no voice: their sounds are SAID by the narrator in speech (no sound effect, no sung voice).

FACTS, read at the source on Dec 7 2026, about 7:40 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZ]  San Diego Zoo Wildlife Alliance, Owl (animals.sandiegozoo.org/animals/owl, loaded fully):
   "we know that most are nocturnal"   "owls can't move their eyes. Instead, owls move their entire head"
   "most owls turn their head no more than 270 degrees in either direction."
   "Wildlife that are active at night usually have large eyes that let them make use of any available light."
   "An owl has the best night vision of any animal"
 [MDC]  Missouri Department of Conservation, Owl Facts (mdc.mo.gov/wildlife/wildlife-facts/bird-facts/owl-facts, loaded fully):
   "owls' eyes are fixed and can't turn. To look at a new object, an owl must swivel its head."
   "Owls can rotate their heads to about 270 degrees"   "an owl's eyes and pupils are huge and let in lots of light, producing excellent night vision."
 [NWF]  National Wildlife Federation, Great Horned Owl (nwf.org, loaded fully):
   "the great horned owl is nocturnal, spending its nights awake in search of prey."   "Owls can move their heads up to 270 degrees (a three-quarter turn)."
 [NGK]  National Geographic Kids, Great Horned Owl (kids.nationalgeographic.com, loaded fully):
   "You are most likely to hear an owl hoot at night because they are nocturnal birds."   "their eyes don't move in their sockets, but the owls can swivel their heads"
   "the deep, soft, stuttering hoots of this owl"
 [SW]   SeaWorld, Great Horned Owl (seaworld.org, loaded fully): "move their head 270 degrees."   "It is a myth that owls can turn their head all the way around."
   "Owls' eyes look forward in a fixed position and cannot move from side to side"   the call written "who-who-who-who!"
 [AUD]  Audubon, 13 Fun Facts About Owls (loaded fully): "Owls can rotate their necks 270 degrees."   "Not all owls hoot!"
 Said as facts in the film (three fact boards, questions, recap): most owls are awake at night [SDZ "most are nocturnal", NGK, NWF] and rest in the
 day [the reader's Desert Museum stored copy: great horned owls "perch or roost during the day"; SW "mostly nocturnal"]; an owl has big eyes that
 help it see in the dark [MDC, SDZ]; an owl cannot move its eyes, so it turns its head very far round, but not all the way round [SDZ, MDC, NWF,
 NGK, SW]. The owl drawn has ear tufts and says hoo-hoo, soft and deep, like a great horned owl [NGK "deep, soft ... hoots", SW "who-who"];
 the film does not say every owl hoots (Audubon: "Not all owls hoot!").
 NOT said as facts: the 270 degrees number (said as "very far round, but not all the way round"); hunting, prey, silent flight, sizes, kinds
 of owls. "The wind says whoosh" and "the frog says ribbit" are the story's sound words, not facts. That the owl looks back and is Hazel's friend
 is the story's. Changed from the premise: "not Milo's echo" became Milo trying a hoo-hoo himself (little and squeaky): an echo is hard to show.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep13 as A13         # think_bulb
import art_za_ep17 as A17         # the night-wood places (leafwood, logglade), kit.PT["hedgehog"], skycard, zzz, bigmoon
import art_za_ep29 as A29         # moonpond
import art_zc_ep08                # the frog rig
import art_za_ep40 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38/za_ep39."""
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

EP = {"id": "za_ep40", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Who Says Hoo-Hoo in the Night Forest?", "thumb_text": "LOOK UP!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who says hoo-hoo in the night forest? A soft hoo-hoo comes from the dark trees, and Hazel the hedgehog wants to meet whoever "
                      "says it. Is it the wind in the leaves? The frog at the pond? Milo trying his very best hoo-hoo? Then Hazel has her very own "
                      "idea. A gentle night forest adventure for ages 2-6 about being quiet and listening, with questions to answer, moves to copy "
                      "and a little tune.\n"
                      "Kids see that most owls are awake at night and rest in the day, that an owl's big eyes help it see in the dark, and that an "
                      "owl cannot move its eyes, so it turns its head very far round, but not all the way round.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Owl); Missouri Department of Conservation (Owl Facts); "
                      "National Wildlife Federation (Great Horned Owl); National Geographic Kids (Great Horned Owl); SeaWorld (Great Horned Owl); "
                      "Audubon (Fun Facts About Owls)."),
      "tags": ["owl for kids", "owl cartoon", "owls at night", "night animals for kids", "hedgehog for kids", "hedgehog cartoon", "great horned owl",
               "nocturnal animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird",
               "The Animated Zoo"]}

GN, GL, GP, GG, GO = 945, 945, 948, 945, 945      # where feet stand: nightforest, leafwood, moonpond, logglade, owlwood
BR = 600                                          # the top of the owl's branch in owlwood
HZ = lambda x, y=945, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
OW = lambda x=1080, y=BR, s=.62: ("owl", "owl", x, y, s, False)
FR = lambda x=770, y=990, s=.62: ("frog", "frog", x, y, s, False)
STAGES = {
    "nightforest": [HZ(520), MI(980, 620)],
    "leafwood": [HZ(420, GL), MI(1000, 600)],
    "moonpond": [HZ(360, GP), MI(1100, 560), FR()],
    "logglade": [HZ(560, GG), MI(1060, 600)],
    "owlwood": [HZ(600, GO), MI(300, 620), OW()],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=780, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)        # Hazel's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

HOLE = (1520, 450)                                # the tree hole in owlwood
HEYES = lambda: prop("he", A.holeeyes, HOLE[0], HOLE[1], 1.0)
DEYES = lambda x, y, s=1.0: prop("de", A.darkeyes, x, y, s)
WIND = lambda x=1100, y=700, s=1.0: prop("wg", A.windgust, x, y, s, True)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
UPLOOK = lambda at, deg=-14: ("lookat", at, "hazel", deg)
SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)
def EYES_ON(at, pid="he"): return [("to", at, "#{p}%s-eyes" % pid, {"opacity": 1, "duration": .25}, "two big round eyes open in the dark")]
def EYES_SHOWN(pid="he"): return [("fromto", 0.02, "#{p}%s-eyes" % pid, {"opacity": 1}, {"opacity": 1, "duration": .05}, "")]
def BLINKS(at, pid="he", n=1, gap=.5): return [("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08}, {"opacity": 0, "duration": gap}] * n}, "the eyes blink")]      # quick blinks: the lids never stay shut
def PEEK(at, pid="de", hold=.8): return [("to", at, "#{p}%s-eyes" % pid, {"opacity": 1, "duration": .15, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "two big eyes blink, high up in a far tree")]
def HEADTURN(at, sel="owl", hold=1.2, deg=14): return [
    ("to", at, "#{p}%s-face" % sel, {"opacity": 0, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "the owl turns its head far round"),
    ("to", at, "#{p}%s-back" % sel, {"opacity": 1, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, ""),
    ("to", at, "#{p}%s-head" % sel, {"rotation": deg, "svgOrigin": "0 -230", "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "")]
def OWL_IN(at): return [("fromto", 0.02, "#{p}owl", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""),
                        ("to", at, "#{p}owl", {"opacity": 1, "duration": .4}, "the owl comes out onto her branch"),
                        ("to", at, "#{p}he-eyes", {"opacity": 0, "duration": .3}, "")]
def RIBBIT(at, n=2): return [("to", at, "#{p}frog-throat", {"opacity": 1, "scale": 1.15, "transformOrigin": "50% 50%", "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, "the frog's throat puffs")]
def GUST(at): return [("show", at, "wg"),
                      ("to", at, "#{p}wg-w1,#{p}wg-w2,#{p}wg-w3", {"x": 160, "duration": 2.0, "ease": "sine.inOut"}, "the wind blows"),
                      ("to", at, "#{p}wg-lv0,#{p}wg-lv2", {"x": 260, "y": -60, "rotation": 160, "transformOrigin": "50% 50%", "duration": 2.2, "ease": "sine.inOut"}, "leaves fly"),
                      ("to", at, "#{p}wg-lv1,#{p}wg-lv3", {"x": 220, "y": 50, "rotation": -140, "transformOrigin": "50% 50%", "duration": 2.4, "ease": "sine.inOut"}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38/39; score_za_ep40 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # hoo, hoo, who are you, up in the tall, tall tree (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # big round eyes, awake at night, an owl looking at me (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Hoo, hoo, who are you, up in the tall, tall tree? Big round eyes, awake at night. An owl, looking at me!"

HOOK = [HZ(560, GO)]
TREE = [HZ(600, GO), MI(300, 620)]
MEET = [HZ(600, GO), OW(), MI(300, 640)]
GLADE = [HZ(560, GG), MI(1060, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: the dark tree, the hoo-hoo, two eyes in the hole
    S("owlwood", (1060, 620, 1600), "Who says hoo-hoo in the night forest? Listen! Hoo, hoo! Hazel hears it. But who is it?", beat="hook", tag="hook: hoo-hoo and two eyes",
      cam2=(1120, 600, 1400), actors=HOOK, hide=["milo", "owl"], props=[HEYES()],
      fx=[("face", 0.02, "hazel", "wow"), SCURRY(0.1, 120, 1.4), UPLOOK("w:Listen!", -14), ("face", "w:hears", "hazel", "happy")] + EYES_ON("w:Hoo,:1") + BLINKS("w:is", n=1),
      words=[("w:hoo-hoo", "HOO-HOO?", .44, .24, .66, "sun"), ("w:Listen!", "LISTEN!", .36, .4, .6, "pill"), ("w:is", "WHO?", .56, .4, .8, "sun")]),
    S("owlwood", (1000, 540, 1500), "Is it day, or night, in the forest?", q=True, beat="hook", tag="question: day or night", pause=3.2,
      cam2=(1000, 540, 1840), actors=HOOK, hide=["milo", "owl"], props=[HEYES()],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -14), ("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8")] + EYES_SHOWN() + BLINKS("wait:0.8", n=2, gap=1.0)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Hazel wants to meet whoever says hoo-hoo
    S("nightforest", WIDE, "Hello, I'm Milo! This is Hazel, the hedgehog. Hazel is awake at night. And listen! Hoo, hoo!", trans="cut", beat="goal", tag="Milo and Hazel in the night forest",
      cam2=(960, 580, 1760), actors=[HZ(420, GN), MI(1000, 620)], props=[DEYES(1780, 560, .9)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "hazel", "happy"), SCURRY("w:Hazel,", 160, 1.4), ("fly", "w:awake", "milo", 1100, 600, 1.6), UPLOOK("w:Hoo,:1", -14)]
         + PEEK("w:Hoo,:1", "de", 1.0),
      words=[("w:Hazel,", "HAZEL", .3, .5, .6, "pill"), ("w:Hoo,:1", "HOO, HOO!", .56, .3, .62, "sun")]),
    S("nightforest", CH("nightforest", stage=[HZ(580, GN)]), "Somebody up in the trees says hoo-hoo! Who is it? I want to meet them!", who="hazel", beat="goal", tag="Hazel: I want to meet them",
      actors=[HZ(580, GN)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:up", -14), ("lookat", "w:want", "hazel", 0), ("face", "w:want", "hazel", "happy"), ("nod", "w:meet", "hazel")],
      words=[("w:Who", "WHO?", .74, .22, .9, "sun"), ("w:meet", "LET'S FIND OUT!", .72, .4, .52, "pill")]),
    S("nightforest", (760, 700, 1300), "Can you listen, like Hazel? Put a hand by your ear. Be very quiet, and listen!", q=True, beat="goal", tag="copy me: a hand by your ear", pause=3.0,
      cam2=(760, 700, 1600), actors=[HZ(580, GN), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK("w:ear.", -12), ("hop", "w:quiet,", "milo"), ("hop", "wait:1.0", "hazel"), ("hop", "wait:2.0", "milo")],
      words=[("w:ear.", "LISTEN!", .4, .22, .8, "sun"), ("wait:0.4", "YOUR TURN!", .4, .38, .62, "pill")]),
    S("nightforest", (760, 680, 1400), "Who wants to meet the hoo-hoo friend? Hazel, or the moon?", q=True, beat="goal", tag="question: Hazel or the moon", pause=3.2,
      cam2=(760, 680, 1720), actors=[HZ(580, GN), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Hazel,", ["HAZEL", "MOON"], 0, "wait:1.8"), ("hop", "wait:0.8", "hazel")]),
    # ------------------------------------------------------------ OBSTACLE 1: the leafy path: is it the wind in the leaves? No: the wind says whoosh
    S("leafwood", WIDE, "First, Hazel looks along the leafy path. Maybe the hoo-hoo is the wind, in the leaves!", trans="cut", beat="obstacle1", tag="the leafy path",
      cam2=(900, 600, 1700), actors=[HZ(260, GL), MI(1000, 600)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.3, 340, 3.0), ("fly", "w:Maybe", "milo", 1200, 620, 1.6), UPLOOK("w:wind,", -10)],
      words=[("w:path.", "THE LEAFY PATH", .44, .24, .52, "pill"), ("w:wind,", "THE WIND?", .44, .36, .62, "sun")]),
    S("leafwood", (1100, 640, 1500), "The wind blows, and the leaves fly! But the wind says whoosh, not hoo, hoo.", beat="obstacle1", tag="whoosh: the wind",
      cam2=(1140, 640, 1340), actors=[HZ(700, GL), MI(1200, 620)], hide=["milo"], props=[WIND(1200, 730), DEYES(1755, 700, .7)],
      fx=[("face", 0.02, "hazel", "wow")] + GUST(0.1) + [UPLOOK("w:leaves.", -6), ("face", "w:not", "hazel", "happy")] + PEEK("w:not", "de", .8),
      words=[("w:whoosh,", "WHOOSH!", .56, .2, .8, "sun"), ("w:not", "NOT HOO-HOO", .56, .32, .5, "pill")]),
    S("leafwood", (960, 640, 1400), "What does the wind say? Whoosh, or hoo-hoo?", q=True, beat="obstacle1", tag="question: whoosh or hoo-hoo", pause=3.2,
      cam2=(960, 640, 1720), actors=[HZ(600, GL)], hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Whoosh,", ["WHOOSH", "HOO-HOO"], 0, "wait:1.8"), UPLOOK("wait:0.6", -8)]),
    S("leafwood", CH("leafwood", stage=[HZ(600, GL)]), "Hoo, hoo! There it is again! But it's not the wind.", who="hazel", beat="obstacle1", tag="Hazel: not the wind",
      actors=[HZ(600, GL)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:Hoo,:1", -14), ("lookat", "w:not", "hazel", 0), ("nod", "w:wind.", "hazel")],
      words=[("w:Hoo,:1", "HOO, HOO!", .72, .22, .7, "sun"), ("w:not", "NOT THE WIND", .72, .38, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the pond: is it the frog? No: the frog says ribbit
    S("moonpond", WIDE, "Next, Hazel goes to the pond. A little frog sits on a stone. Maybe the hoo-hoo is the frog!", trans="cut", beat="obstacle2", tag="the frog at the pond",
      cam2=(760, 640, 1600), actors=[HZ(200, GP), MI(1100, 560), FR()],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.3, 160, 2.0), ("fly", "w:frog", "milo", 1180, 600, 1.6), ("face", "w:frog", "hazel", "wow"), ("hop", "w:frog!", "frog")],
      words=[("w:pond.", "THE POND", .44, .24, .6, "pill"), ("w:frog!", "THE FROG?", .44, .36, .62, "sun")]),
    S("moonpond", (700, 860, 1000), "Ribbit, ribbit! says the frog. The frog says ribbit, not hoo-hoo.", beat="obstacle2", tag="ribbit: the frog",
      cam2=(720, 850, 880), actors=[HZ(360, GP), FR()], hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy")] + RIBBIT("w:Ribbit,:1") + RIBBIT("w:ribbit,:3") + [("hop", "w:not", "frog"), ("nod", "w:not", "hazel")],
      words=[("w:Ribbit,:1", "RIBBIT!", .66, .2, .7, "sun"), ("w:not", "NOT HOO-HOO", .66, .32, .5, "pill")]),
    S("moonpond", (780, 720, 1300), "Can you hop, like the frog? Hop, hop, hop!", q=True, beat="obstacle2", tag="copy me: hop like the frog", pause=3.0,
      cam2=(780, 720, 1600), actors=[HZ(360, GP), FR(), MI(1180, 640)],
      fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:Hop,:1", "frog"), ("hop", "w:hop,:2", "frog"), ("hop", "w:hop!", "frog"), ("hop", "wait:0.6", "hazel"), ("hop", "wait:1.2", "frog"),
          ("hop", "wait:1.8", "milo"), ("hop", "wait:2.4", "frog")],
      words=[("w:Hop,:1", "HOP, HOP!", .52, .22, .8, "sun"), ("wait:0.4", "YOUR TURN!", .52, .38, .62, "pill")]),
    S("moonpond", (760, 640, 1500), "Did you see two big eyes, high up in a tree? Yes, or no?", q=True, beat="obstacle2", tag="question: did you see two eyes", pause=3.2,
      cam2=(760, 640, 1830), actors=[HZ(360, GP), FR()], hide=["milo"], props=[DEYES(240, 600, .8)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + PEEK("w:eyes,", "de", .7) + PEEK("wait:0.4", "de", .6)),
    # ------------------------------------------------------------ OBSTACLE 3: the clearing: Milo tries a hoo-hoo: little and squeaky
    S("logglade", (900, 600, 1600), "Then Milo has a try. Hoo, hoo! But Milo's hoo-hoo is little, and squeaky.", trans="cut", beat="obstacle3", tag="Milo tries a hoo-hoo",
      cam2=(940, 620, 1400), actors=GLADE,
      fx=[("face", 0.02, "hazel", "happy"), ("fly", "w:try.", "milo", 1060, 560, 1.0), ("hop", "w:Hoo,:1", "milo"), ("hop", "w:hoo!", "milo"), ("face", "w:squeaky.", "hazel", "wow"), UPLOOK("w:little,", -8)],
      words=[("w:Hoo,:1", "HOO, HOO!", .36, .24, .62, "sun"), ("w:squeaky.", "SQUEAKY!", .36, .38, .62, "pill")]),
    S("logglade", CH("logglade", stage=GLADE), "That's you, Milo! The hoo-hoo in the forest is soft, and deep.", who="hazel", beat="obstacle3", tag="Hazel: that's you, Milo",
      actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:Milo!", "hazel"), UPLOOK("w:forest", -12), ("lookat", "w:deep.", "hazel", 0)],
      words=[("w:Milo!", "THAT'S MILO!", .72, .22, .56, "pill"), ("w:soft,", "SOFT AND DEEP", .72, .38, .5, "sun")]),
    S("logglade", (900, 640, 1400), "Was the hoo-hoo Milo? Yes, or no?", q=True, beat="obstacle3", tag="question: was it Milo", pause=3.2,
      cam2=(900, 640, 1720), actors=[HZ(560, GG), MI(1060, 740)],
      fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("hop", "wait:0.8", "milo")]),
    # ------------------------------------------------------------ LOW MOMENT: Hazel a little sad (gentle: nobody cries, Milo stays)
    S("logglade", (800, 660, 1400), "Not the wind. Not the frog. Not Milo. Hazel feels a little sad.", beat="low", tag="Hazel a little sad",
      cam2=(820, 670, 1240), actors=GLADE,
      fx=[("face", 0.02, "hazel", "sad"), ("fly", "w:Milo.", "milo", 1000, 660, 1.4), ("lookat", "w:sad.", "hazel", 10)],
      words=[("w:sad.", "A LITTLE SAD", .36, .26, .6, "pill")]),
    S("logglade", CH("logglade", stage=GLADE), "Maybe I will never meet my hoo-hoo friend.", who="hazel", beat="low", tag="Hazel: maybe never",
      actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "sad"), ("lookat", "w:Maybe", "hazel", 12)],
      words=[("w:never", "MAYBE NOT...", .72, .24, .62, "pill")]),
    S("logglade", (860, 660, 1200), "It's okay, Hazel. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(860, 670, 1100), actors=[HZ(560, GG), MI(1000, 700)],
      fx=[("face", 0.02, "hazel", "sad"), ("fly", 0.2, "milo", 1000, 740, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "hazel", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .4, .22, .62, "sun"), ("w:think,", "LET'S THINK!", .4, .34, .58, "pill")]),
    S("logglade", (800, 660, 1300), "How does Hazel feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(800, 660, 1600), actors=GLADE, hide=["milo"], fx=[("face", 0.02, "hazel", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "hazel", 10)]),
    # ------------------------------------------------------------ SOLUTION: Hazel's own idea: the hoo-hoo comes from up high: be quiet and look up
    S("logglade", CH("logglade", 900, 160, 0, stage=GLADE), "I know! The hoo-hoo comes from up high. I will sit by a big tree, very quietly, and look up!", who="hazel", beat="solution", tag="Hazel's idea: be quiet and look up",
      actors=GLADE, hide=["milo"], props=[BULB(840, 720)],
      fx=[("face", 0.02, "hazel", "wow"), ("show", "w:know!", "bulb"), UPLOOK("w:high.", -14), ("face", "w:sit", "hazel", "happy"), ("lookat", "w:sit", "hazel", 0), ("nod", "w:quietly,", "hazel"), UPLOOK("w:up!", -14)],
      words=[("w:high.", "UP HIGH!", .74, .22, .6, "sun"), ("w:quietly,", "VERY QUIET", .74, .36, .52, "pill")]),
    S("owlwood", WIDE, "So Hazel sits by the big old tree. She is very, very quiet. And she looks up, up, up.", trans="cut", beat="solution", tag="Hazel by the big old tree",
      cam2=(1040, 560, 1640), actors=TREE, hide=["owl"], props=[HEYES()],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.2, 120, 1.6), ("fly", "w:quiet.", "milo", 360, 680, 1.6), UPLOOK("w:up,:1", -10), UPLOOK("w:up.", -16)],
      words=[("w:quiet.", "SHHH...", .36, .26, .7, "pill"), ("w:up,:1", "UP, UP, UP!", .62, .45, .56, "sun")]),
    S("owlwood", (760, 700, 1300), "Can you be quiet, like Hazel? Very, very quiet. Now look up, up, up!", q=True, beat="solution", tag="copy me: quiet and look up", pause=3.0,
      cam2=(760, 690, 1600), actors=[HZ(600, GO), MI(400, 730)], hide=["owl"],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK("w:up,:1", -14), ("face", "w:Very,", "milo", "wow"), ("hop", "wait:2.0", "milo")],
      words=[("w:Very,", "SHHH!", .58, .2, .8, "sun"), ("wait:0.4", "YOUR TURN!", .58, .3, .62, "pill")]),
    S("owlwood", (HOLE[0] - 80, HOLE[1] + 30, 1000), "Hoo, hoo! And there, in the tree, two big round eyes look back!", beat="solution", tag="two big eyes in the tree hole",
      cam2=(HOLE[0] - 40, HOLE[1] + 20, 760), actors=TREE, hide=["owl", "hazel", "milo"], props=[HEYES()],
      fx=EYES_ON("w:eyes") + BLINKS("w:back!", n=1),
      words=[("w:Hoo,:1", "HOO, HOO!", .3, .26, .7, "sun"), ("w:eyes", "BIG EYES!", .3, .42, .66, "pill")]),
    S("owlwood", (1100, 560, 1500), "What is up in the tree? Two big eyes, or two big ears?", q=True, beat="solution", tag="question: eyes or ears", pause=3.2,
      cam2=(1100, 560, 1840), actors=TREE, hide=["owl", "milo"], props=[HEYES()],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -16), ("signs", "w:eyes,", ["EYES", "EARS"], 0, "wait:1.8")] + EYES_SHOWN() + BLINKS("wait:0.6", n=2, gap=.9)),
    S("owlwood", (1200, 540, 1300), "Then out comes a bird, onto her branch. It's an owl!", beat="solution", tag="out comes the owl",
      cam2=(1160, 540, 1100), actors=MEET, hide=["milo", "hazel"], props=[HEYES()],
      fx=EYES_SHOWN() + OWL_IN("w:out") + [("hop", "w:owl!", "owl")],
      words=[("w:owl!", "AN OWL!", .32, .74, .7, "sun")]),
    S("owlwood", CH("owlwood", stage=MEET), "Hello, owl! You say hoo-hoo! I found you!", who="hazel", beat="solution", tag="Hazel: hello, owl",
      actors=MEET, hide=["milo", "owl"], fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("nod", "w:Hello,", "hazel"), ("hop", "w:found", "hazel")],
      words=[("w:Hello,", "HELLO, OWL!", .72, .22, .56, "sun"), ("w:found", "FOUND YOU!", .72, .38, .6, "pill")]),
    S("owlwood", CH("owlwood", stage=MEET), "Look, Milo! Big, round eyes! And she is awake at night, just like me!", who="hazel", beat="solution", tag="Hazel: big round eyes",
      actors=MEET, hide=["milo", "owl"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -16), ("face", "w:awake", "hazel", "happy"), ("nod", "w:me!", "hazel")],
      words=[("w:Big,", "BIG EYES!", .72, .22, .66, "sun"), ("w:awake", "AWAKE AT NIGHT", .72, .38, .48, "pill")]),
    S("owlwood", (1000, 440, 1300), "The owl turns her head, to look at the moon. Very far round! And back again, to Hazel.", beat="solution", tag="the owl turns her head",
      cam2=(1020, 440, 1150), actors=MEET, hide=["milo", "hazel"],
      fx=HEADTURN("w:turns", hold=2.0) + [("hop", "w:Hazel.", "owl")],
      words=[("w:far", "FAR ROUND!", .26, .36, .5, "sun"), ("w:back", "AND BACK!", .26, .5, .5, "pill")]),
    S("owlwood", (960, 560, 1500), "Who says hoo-hoo in the night forest? An owl, or a fish?", q=True, beat="solution", tag="question: owl or fish", pause=3.2,
      cam2=(960, 560, 1840), actors=MEET, hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("signs", "w:owl,", ["OWL", "FISH"], 0, "wait:1.8"), ("hop", "wait:0.8", "owl")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "Most owls are awake at night, just like Hazel! And in the day, they rest.", beat="fact", tag="fact: awake at night, rest in the day",
      cam2=(960, 550, 1440), props=[prop("ow", A.owl_prop, 560, 820, .9), prop("skn", lambda q: A17.skycard(q, True), 1420, 480, .85), prop("skd", lambda q: A17.skycard(q, False), 1420, 800, .55)],
      fx=[("to", "w:awake", "#{p}ow", {"scale": 1.05, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the owl pulses"),
          ("to", "w:night,", "#{p}skn", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the night card pulses"),
          ("to", "w:rest.", "#{p}skd", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the day card pulses"),
          ("to", "w:rest.", "#{p}ow-eyeL-lid,#{p}ow-eyeR-lid", {"opacity": 1, "duration": .2, "yoyo": True, "repeat": 1, "repeatDelay": 1.2}, "the owl shuts its eyes to rest")],
      words=[("w:night,", "AWAKE AT NIGHT", .5, .32, .44, "sun"), ("w:rest.", "REST IN THE DAY", .5, .66, .42, "pill")]),
    S("paper_blue", (960, 600, 1300), "When are most owls awake? In the day, or at night?", q=True, beat="fact", tag="question: day or night", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ow", A.owl_prop, 960, 830, .85)],
      fx=[("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:1.8"), ("to", "w:awake?", "#{p}ow-wl,#{p}ow-wr", {"rotation": 8, "svgOrigin": "0 -250", "duration": .3, "yoyo": True, "repeat": 7}, "the owl's wings wiggle")]),
    S("paper", (960, 540, 1560), "An owl has big eyes. Big eyes help the owl see in the dark!", beat="fact", tag="fact: big eyes see in the dark",
      cam2=(960, 550, 1440), props=[prop("ow", A.owl_prop, 620, 850, 1.2), prop("mn", lambda q: A17.skycard(q, True), 1400, 440, .85)],
      fx=[("to", "w:big", "#{p}ow-eyeL,#{p}ow-eyeR", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the owl's big eyes pulse"),
          ("to", "w:dark!", "#{p}mn", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the moon pulses")],
      words=[("w:big", "BIG EYES!", .7, .6, .6, "sun"), ("w:dark!", "SEE IN THE DARK", .7, .72, .44, "pill")]),
    S("paper", (960, 600, 1300), "Are an owl's eyes big, or little?", q=True, beat="fact", tag="question: big or little", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ow", A.owl_prop, 960, 840, .9)],
      fx=[("signs", "w:big,", ["BIG", "LITTLE"], 0, "wait:1.8"), ("to", "w:eyes", "#{p}ow-eyeL,#{p}ow-eyeR", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the owl's eyes pulse")]),
    S("paper_pink", (960, 540, 1560), "An owl cannot move its eyes. So it turns its head, very far round! But not all the way round.", beat="fact", tag="fact: it turns its head far round",
      cam2=(960, 550, 1440), props=[prop("ta", A.turnarrow, 760, 490, 1.0), prop("ow", A.owl_prop, 760, 800, 1.0)],
      fx=HEADTURN("w:turns", "ow", 1.6) + HEADTURN("w:not", "ow", 1.0) + [("to", "w:far", "#{p}ta", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the arrow pulses")],
      words=[("w:move", "EYES STAY STILL", .7, .3, .44, "pill"), ("w:far", "VERY FAR ROUND!", .7, .44, .44, "sun"), ("w:not", "NOT ALL THE WAY", .7, .58, .42, "pill")]),
    S("paper_pink", (960, 600, 1300), "What does an owl turn, to look around? Its head, or its tail?", q=True, beat="fact", tag="question: head or tail", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ow", A.owl_prop, 960, 840, .9)],
      fx=[("signs", "w:head,", ["HEAD", "TAIL"], 0, "wait:1.8")] + HEADTURN("w:turn,", "ow", 1.0) + HEADTURN("wait:0.6", "ow", 1.0)),
    # ------------------------------------------------------------ WARM ENDING: friends in the moonlight; the rhyme and the tune
    S("owlwood", WIDE, "All night long, Hazel and the owl are friends. Hazel says hoo-hoo, and the owl looks down and blinks!", trans="cut", beat="ending", tag="friends all night",
      cam2=(980, 580, 1700), actors=MEET,
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("fly", 0.3, "milo", 380, 660, 1.6), ("hop", "w:friends.", "hazel"), ("hop", "w:hoo-hoo,", "hazel"),
          ("to", "w:blinks!", "#{p}owl-eyeL-lid,#{p}owl-eyeR-lid", {"opacity": 1, "duration": .1, "yoyo": True, "repeat": 1, "repeatDelay": .3}, "the owl blinks")],
      words=[("w:friends.", "FRIENDS!", .36, .24, .7, "sun"), ("w:blinks!", "BLINK!", .36, .38, .6, "pill")]),
    S("owlwood", CH("owlwood", stage=MEET), "Hooray! I have a new friend! Looking up, very quietly, was the best way!", who="hazel", beat="ending", tag="Hazel: a new friend",
      actors=MEET, hide=["milo", "owl"], fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:Hooray!", "hazel"), UPLOOK("w:friend!", -16), ("hop", "w:best", "hazel")],
      words=[("w:Hooray!", "HOORAY!", .72, .22, .8, "sun"), ("w:best", "THE BEST WAY!", .72, .38, .56, "pill")]),
    S("owlwood", CH("owlwood", 900, 160, 0, stage=MEET), RHYME, who="hazel", beat="ending", tag="the owl rhyme",
      actors=MEET, hide=["milo", "owl"], fx=[("face", 0.02, "hazel", "happy"), UPLOOK("w:Hoo,:1", -14), ("nod", "w:who", "hazel"), ("lookat", "w:eyes,", "hazel", 0), ("nod", "w:night.", "hazel"), UPLOOK("w:owl,", -16)],
      words=[("w:Hoo,:1", "HOO, HOO!", .74, .22, .56, "sun"), ("w:eyes,", "BIG ROUND EYES!", .74, .34, .44, "pill"), ("w:owl,", "AN OWL!", .74, .46, .56, "sun")]),
    S("owlwood", (960, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the owl tune", cam2=(900, 640, 1500),
      actors=MEET,
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("fly", TB(1), "milo", 420, 600, 2.4), ("hop", TB(2), "owl"), ("nod", TB(4), "hazel"), ("hop", TB(6), "owl"), ("fly", TB(7.5), "milo", 520, 680, 2.2),
          ("nod", TB(8), "owl"), ("hop", TB(10), "hazel"), ("fly", TB(11), "milo", 400, 640, 1.6), ("hop", TB(12), "owl"), ("hop", TB(14), "hazel")]
         + HEADTURN(TB(9), hold=.8)
         + [("word", TB(0), "HOO, HOO!", {"x": 760, "y": 360, "size": 70, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "BIG ROUND EYES!", {"x": 760, "y": 360, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "AN OWL!", {"x": 760, "y": 360, "size": 64, "cls": "pill", "hold": 1.9})]),
    S("owlwood", MC("owlwood", 820, stage=MEET), "Hazel, you were quiet, and you looked up. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=MEET, hide=["hazel", "owl"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:quiet,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .7, .24, .7, "sun")]),
    S("owlwood", (900, 600, 1400), "Do you remember? How did Hazel find the owl? Quiet, or noisy?", q=True, beat="ending", tag="question: quiet or noisy", pause=3.2,
      cam2=(900, 600, 1720), actors=MEET, hide=["milo", "owl"], fx=[("face", 0.02, "hazel", "happy"), ("signs", "w:Quiet,", ["QUIET", "NOISY"], 0, "wait:1.8"), ("hop", "wait:1.0", "hazel")]),
    S("paper", (960, 600, 1300), "And what helps an owl see in the dark? Big eyes, or a big tail?", q=True, beat="ending", tag="question: big eyes or a big tail", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ow", A.owl_prop, 960, 840, .9)],
      fx=[("signs", "w:eyes,", ["EYES", "TAIL"], 0, "wait:1.8"), ("to", "w:dark?", "#{p}ow-eyeL,#{p}ow-eyeR", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 7}, "the owl's eyes pulse")]),
    S("owlwood", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(980, 560, 1700),
      actors=MEET,
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("hop", "w:Hoo,:1", "owl"), ("fly", "w:who", "milo", 380, 620, 1.6), ("nod", "w:eyes,", "hazel"), ("hop", "w:night.", "owl"), ("hop", "w:owl,", "hazel")],
      words=[("w:Hoo,:1", "HOO, HOO!", .36, .26, .5, "sun"), ("w:eyes,", "BIG ROUND EYES!", .36, .36, .42, "pill"), ("w:owl,", "AN OWL!", .36, .46, .5, "sun")]),
    S("owlwood", (980, 580, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(980, 580, 1400),
      actors=MEET,
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -16), ("hop", 0.6, "hazel"), ("fly", 1.0, "milo", 420, 640, 1.8), ("hop", 1.4, "owl"), ("nod", 2.4, "owl"), ("hop", 3.2, "hazel")],
      words=[(TB(3), "FRIENDS!", .3, .34, .8, "sun")]),
    S("owlwood", (900, 580, 1600), "What a quiet, starry night, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(920, 580, 1800), actors=[HZ(600, GO), OW(), MI(380, 640)],
      fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:starry", "milo"), ("hop", "w:See", "hazel"), ("nod", "w:adventure,", "owl"), ("hop", "w:new", "milo")],
      words=[("w:friend!", "A NEW FRIEND!", .38, .26, .56, "sun"), ("w:See", "SEE YOU SOON!", .38, .38, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep40:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: two big round owl eyes in a dark tree hole under the moon; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep40": {"place": "owlwood", "cam": (960, 540, 1920),
                "actors": [("hedgehog", 330, 1010, 1.0, False, "")],
                "props": [(A.owl_thumb, 1240, 500, 1.0)],
                "words": [("LOOK UP!", 1240, 950, 130, "sun", -4)]},
}
