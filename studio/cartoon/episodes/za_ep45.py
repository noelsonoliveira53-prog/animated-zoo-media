"""za_ep45 - Milo's Zoo Adventures: "Who Is Rolling in the Mud on the Farm?" (cartoon adventure, the 3D music-and-sync process: "beat").
Farm week: Clover the lamb and a pig in the mud.
On a hot day, happy splashing comes from behind the red barn, and mud flies up over the tall fence. Clover wants to find out who is having so
much fun. Obstacle 1: the duck pond: are the ducks splashing? No: the ducks float very still, having a nap. Obstacle 2: the farmyard: is it
rain, splashing in a puddle? No: the sky is blue, the sun is shining, not one drop. Obstacle 3: the water trough: is it the garden hose? No: the
hose is rolled up and dry. Low moment: behind the barn there is a tall fence and Clover is too little to see over it; she is a little sad
("maybe I will never find out"; never crying; Milo stays with her). Then Clover has her OWN idea: she cannot see over the fence, but she
can walk round it. She tiptoes all the way round, and finds a happy pink pig rolling in the cool, brown mud. The rhyme is SAID, the tune is
played on instruments. Nobody is hurt, lost, crying or trapped: the farm is calm and sunny, the pig is never chased or touched, nobody climbs
the fence, the children's copy-me moves are on the spot (fan your face; hold out your hands; tiptoe). The pig and the ducks have no voice.
Changed from the premise: "the farmer's hose" is "the garden hose" (no person is drawn); "every time they peek, they see only mud" became the
tall fence they cannot see over (mud flying above it), so the walk round the fence is Clover's own solution.

FACTS, read at the source on Dec 9 2026, about 3:25-3:30 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [MU1]  University of Missouri Extension, "Pigs can't sweat to cool off; give them help on hot days" (extension.missouri.edu/news, Apr 13 2018, loaded fully):
   "When pigs roll in the mud, it cools their skin and prevents sunburn."   "Pigs can't cool themselves through sweating"
   "Pigs have few working sweat glands to remove body heat."
 [MU2]  University of Missouri Extension, "Sweating like a pig?" (Jul 17 2020; the reader's stored copy of Dec 7 2026, loaded fully):
   "When pigs roll in mud, the mud cools and coats their skin to prevent sunburn."   "Pigs have few working sweat glands to remove body heat"
 [RSPCA] RSPCA Australia Knowledgebase, "Why is wallowing important for pig welfare?" (updated May 2 2019, loaded fully):
   "is used for thermoregulation as pigs have little hair and little ability to sweat."
   "Wallowing - and applying a protective coating of mud - also serves to protect pigs from sunburn"
 [WON]  Wonderopolis, "Why do pigs like mud?" (the reader's stored copy, loaded fully):
   "Rolling around in the mud helps to keep pigs from overheating when it gets too hot outside."
   "pigs have very few sweat glands, and the ones they do have don't work very well."
   "To help protect their skin from sunburn, pigs use mud as a form of sunscreen."   "their light pink skin can get sunburned very easily."
 [LS]   Live Science, "Do pigs sweat?" (rewritten Jun 13 2022; stored copy, loaded fully): "In hot weather, pigs wallow in water or mud"
   "Pigs have only a limited number of functioning sweat glands so they only sweat a small amount"
 [FS]   Farm Sanctuary, "No, Pigs Aren't Dirty" (Aug 29 2024; stored copy of Dec 9 2026, loaded fully): "pigs lounge in the mud to cool off."
   "The mud also coats their skin, protecting them from sunburns"
 [NADIS] NADIS Pigs Health Bulletin, "Sunburn and Heatstroke/Heatstress" (reviewed 2016, loaded fully): "Thick mud wallows can provide an effective screen to sunburn"
 Not read: the RSPCA Assured page "Mud: the perfect sun oinkment" (the reader got the blog's listing page instead); nothing is taken from it.
 Said as facts in the film (three fact boards, questions, recap): pigs roll in mud to keep cool; the mud cools a pig's skin on a hot day
 [MU1, MU2, WON, LS, FS]; a pig cannot sweat much to cool down ("few working sweat glands" MU1, MU2; "only sweat a small amount" LS; WON; RSPCA
 "little ability to sweat"); mud covers a pig's skin and keeps the sun off, like sunscreen [MU1, MU2, RSPCA, WON "a form of sunscreen", FS, NADIS].
 The pig is drawn pink [WON "light pink skin"].
 NOT said as facts: that mud cools longer than water, why pigs have few sweat glands, anything about ducks (they only float and nap in the
 story), pig sounds ("oink" and "sploosh" are the story's words, not read at a source), what pigs eat, how clean pigs are.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13         # think_bulb
import art_za_ep16 as A16         # the lamb's kit points; the farm helpers
import art_za_ep18 as A18         # hayyard, trough
import art_za_ep45 as A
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

EP = {"id": "za_ep45", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Is Rolling in the Mud on the Farm?", "thumb_text": "SPLOOSH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is rolling in the mud on the farm? It is a hot, hot day, and happy splashing comes from behind the red barn. Clover the lamb "
                      "wants to know who is having so much fun. Is it the ducks on the pond? Rain in a puddle? The garden hose? And the fence is far "
                      "too tall to see over... Then Clover has her very own idea. A gentle farm adventure for ages 2-6 about finding another way, "
                      "with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that pigs roll in mud to keep cool on a hot day, that a pig cannot sweat much to cool down, and that mud covers a "
                      "pig's skin and keeps the sun off, like sunscreen.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nUniversity of Missouri Extension (Pigs can't sweat to cool off; Sweating like a pig?); "
                      "RSPCA Australia Knowledgebase (Why is wallowing important for pig welfare?); Wonderopolis (Why do pigs like mud?); "
                      "Live Science (Do pigs sweat?); Farm Sanctuary (No, Pigs Aren't Dirty); NADIS (Sunburn and Heatstroke)."),
      "tags": ["pig for kids", "pig cartoon", "why do pigs roll in mud", "pigs in mud", "farm animals for kids", "farm story for kids", "lamb for kids",
               "lamb cartoon", "ducks for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird",
               "The Animated Zoo"]}

G = 945                                                     # where feet stand on every farm place here
FT = 600                                                    # the top of the tall plank fence (mudfence, wallow)
CL = lambda x, y=G, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "mudfence": [CL(840), MI(1180, 620)],
    "farm": [CL(520), MI(980, 620)],
    "duckpond": [CL(400), MI(720, 600)],
    "hayyard": [CL(1000), MI(1400, 620)],
    "trough": [CL(560), MI(300, 600)],
    "wallow": [CL(420), MI(720, 600)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 643, 1920)
CH = lambda place, w=880, dx=130, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

PIGXY = (1290, 930)                                # the pig's place in the mud pool (wallow)
PG = lambda x=PIGXY[0], y=PIGXY[1], s=.85, hidden=False: prop("pg", A.pig_roll, x, y, s, hidden)
FM = lambda pid, x, y=FT, s=1.0: prop(pid, A.flymud, x, y, s)
DUCKS = lambda: [prop("dk1", A.duck, 1080, 888, .8), prop("dk2", A.duck, 1360, 906, .9), prop("dk3", A.duck, 1640, 890, .8)]
HOSE = lambda x=1120, y=968, s=1.0: prop("hs", A.hose, x, y, s)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
UPLOOK = lambda at, deg=-14: ("lookat", at, "clover", deg)
TROT = lambda at, dx, d: ("walk", at, "clover", dx, d)


def MUD(at, pid="fm", h=230):
    """mud drops fly up from behind the fence (or beside the pig) and fall back"""
    return [("to", at, "#{p}%s-d%d" % (pid, k), {"keyframes": [{"opacity": 1, "y": -40, "duration": .08}, {"y": -h - 34 * (k % 3), "duration": .36, "ease": "power2.out"},
                                                          {"y": -30, "duration": .36, "ease": "power2.in"}, {"opacity": 0, "duration": .08}], "delay": .07 * k},
             "mud flies up" if k == 0 else "") for k in range(5)]


def ROCK(at, n=5, deg=11): return [("to", at, "#{p}pg-pig", {"rotation": deg, "svgOrigin": "0 -70", "duration": .55, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the pig rolls from side to side")]
def KICK(at, n=7): return [("to", at, "#{p}pg-legs", {"rotation": 7, "svgOrigin": "0 -196", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the pig kicks its legs")]
def CURL(at, pid="pg", o="-214 -130"): return [("to", at, "#{p}%s-tail" % pid, {"rotation": 16, "svgOrigin": o, "duration": .25, "yoyo": True, "repeat": 5}, "the curly tail wiggles")]
def BLINK(at, pid="pg"): return [("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08, "delay": .1}]}, "the pig blinks")]
def BOB(at, n=7): return [("to", at, "#{p}dk%d-b" % k, {"y": -7, "duration": .8 + .1 * k, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the ducks bob on the water" if k == 1 else "") for k in (1, 2, 3)]
def MFLAP(at, n=5): return [("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-44; score_za_ep45 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # sploosh, sploosh, on a hot, hot day, a happy pig rolls in the mud to play (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # cool, wet mud keeps the sun away, oink, oink, oink, hip, hip, hooray (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Sploosh, sploosh, on a hot, hot day, a happy pig rolls in the mud to play! Cool, wet mud keeps the sun away. Oink, oink, oink, hip, hip, hooray!"

FENCE = [CL(840), MI(1180, 620)]
MEET = [CL(420), MI(720, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: mud flies up from behind the tall fence
    S("mudfence", (1240, 720, 1560), "Who is rolling in the mud on the farm? Listen! Splish, splash, sploosh! Mud is flying up, behind the fence!", beat="hook", tag="hook: mud flies over the fence",
      cam2=(1280, 700, 1400), actors=[CL(880)], hide=["milo"], props=[FM("fm", 1420), FM("fm2", 1700)],
      fx=[("face", 0.02, "clover", "wow"), UPLOOK(0.1, -14)] + MUD(0.15) + MUD(1.2, "fm2") + MUD("w:Listen!") + MUD("w:splash,", "fm2") + MUD("w:sploosh!") + MUD("w:flying", "fm2") + MUD("w:fence!")
         + [("hop", "w:sploosh!", "clover")],
      words=[("w:rolling", "WHO?", .36, .22, .8, "sun"), ("w:sploosh!", "SPLOOSH!", .36, .36, .7, "pill")]),
    S("mudfence", (1240, 720, 1500), "Is mud flying up, over the fence? Yes, or no?", q=True, beat="hook", tag="question: is mud flying", pause=3.2,
      cam2=(1240, 700, 1840), actors=[CL(880)], hide=["milo"], props=[FM("fm", 1420), FM("fm2", 1700)],
      fx=[("face", 0.02, "clover", "wow"), UPLOOK(0.1, -14), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + MUD(0.2, "fm2") + MUD("w:flying") + MUD("w:fence?", "fm2") + MUD("wait:0.5") + MUD("wait:1.5", "fm2")),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Clover wants to find out who is having so much fun
    S("farm", WIDE, "Hello, I'm Milo! This is Clover, the lamb. It is a hot, hot day on the farm. And listen! Splish, splash, sploosh!", trans="cut", beat="goal", tag="Milo and Clover on the hot farm",
      cam2=(900, 680, 1700), actors=[CL(380), MI(980, 620)], props=[prop("ht", A18.heat, 1080, 560, .8, True)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "clover", "happy"), TROT("w:Clover,", 140, 1.4), ("show", "w:hot,", "ht"), ("fly", "w:day", "milo", 1100, 680, 1.6), UPLOOK("w:listen!", -10),
          ("face", "w:listen!", "clover", "wow"), ("hop", "w:sploosh!", "clover")],
      words=[("w:Clover,", "CLOVER", .3, .44, .6, "pill"), ("w:hot,", "A HOT DAY!", .5, .26, .6, "sun"), ("w:sploosh!", "SPLOOSH!", .5, .4, .6, "pill")]),
    S("farm", CH("farm"), "Somebody is having so much fun! Who is it? I want to find out!", who="clover", beat="goal", tag="Clover: I want to find out",
      hide=["milo"], fx=[("face", 0.02, "clover", "wow"), UPLOOK("w:Somebody", -10), ("lookat", "w:want", "clover", 0), ("face", "w:want", "clover", "happy"), ("nod", "w:find", "clover")],
      words=[("w:Who", "WHO?", .74, .24, .9, "sun"), ("w:find", "LET'S FIND OUT!", .72, .4, .52, "pill")]),
    S("farm", (760, 720, 1300), "Phew, it is hot! Can you fan your face with your hand, like this? Fan, fan, fan!", q=True, beat="goal", tag="copy me: fan your face", pause=3.0,
      cam2=(760, 720, 1600), actors=[CL(520), MI(1000, 720)],
      fx=[("face", 0.02, "clover", "happy")] + MFLAP("w:fan", 7) + MFLAP("w:Fan,", 9) + [("hop", "wait:1.0", "clover")] + MFLAP("wait:0.4", 11) + [("hop", "wait:2.2", "clover")],
      words=[("w:fan", "FAN YOUR FACE!", .46, .22, .56, "sun"), ("wait:0.4", "YOUR TURN!", .46, .36, .62, "pill")]),
    S("farm", (760, 700, 1400), "What kind of day is it on the farm? A hot day, or a snowy day?", q=True, beat="goal", tag="question: hot or snowy", pause=3.2,
      cam2=(760, 700, 1720), actors=[CL(520), MI(1000, 720)],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:hot", ["HOT", "SNOWY"], 0, "wait:1.8"), ("hop", "wait:0.8", "clover")]),
    # ------------------------------------------------------------ OBSTACLE 1: the duck pond: are the ducks splashing? No: they float very still, having a nap
    S("duckpond", WIDE, "First, Clover looks at the pond. Look, the ducks! Maybe the ducks are splashing!", trans="cut", beat="obstacle1", tag="the duck pond",
      cam2=(1000, 660, 1700), actors=[CL(240), MI(720, 600)], props=DUCKS(),
      fx=[("face", 0.02, "clover", "happy"), TROT(0.3, 200, 2.4), ("fly", "w:Maybe", "milo", 760, 640, 1.4), ("face", "w:Look,", "clover", "wow")] + BOB(0.1, 9),
      words=[("w:pond.", "THE POND", .62, .26, .56, "pill"), ("w:Maybe", "THE DUCKS?", .62, .4, .62, "sun")]),
    S("duckpond", (1360, 780, 1200), "But the ducks float very, very still. They are having a little nap. No splashing here!", beat="obstacle1", tag="the ducks nap",
      cam2=(1360, 770, 1060), actors=[], props=DUCKS(),
      fx=BOB(0.1, 11) + [("to", "w:nap.", "#{p}dk2_w", {"rotation": -4, "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "a duck nods in its sleep")],
      words=[("w:still.", "VERY STILL", .5, .26, .6, "pill"), ("w:nap.", "A LITTLE NAP", .5, .26, .6, "sun"), ("w:splashing", "NO SPLASHING!", .5, .4, .5, "pill")]),
    S("duckpond", (1000, 720, 1400), "What are the ducks doing? Having a nap, or splashing?", q=True, beat="obstacle1", tag="question: nap or splash", pause=3.2,
      cam2=(1000, 720, 1720), actors=[CL(440)], hide=["milo"], props=DUCKS(),
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:nap,", ["NAP", "SPLASH"], 0, "wait:1.8")] + BOB(0.1, 11)),
    S("duckpond", CH("duckpond", stage=[CL(440)]), "Listen, there it goes again! Sploosh! But it's not the ducks.", who="clover", beat="obstacle1", tag="Clover: not the ducks",
      actors=[CL(440)], hide=["milo"], fx=[("face", 0.02, "clover", "wow"), UPLOOK("w:there", -10), ("lookat", "w:not", "clover", 0), ("nod", "w:ducks.", "clover")],
      words=[("w:Sploosh!", "SPLOOSH!", .72, .24, .62, "sun"), ("w:not", "NOT THE DUCKS", .72, .4, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the farmyard: is it rain? No: blue sky, the sun is shining, not one drop
    S("hayyard", WIDE, "Next, Clover looks up at the sky. Maybe it is rain, splashing in a puddle!", trans="cut", beat="obstacle2", tag="is it rain?",
      cam2=(1060, 620, 1700), actors=[CL(880), MI(1400, 620)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.3, 140, 1.8), UPLOOK("w:sky.", -16), ("fly", "w:Maybe", "milo", 1440, 560, 1.6), ("face", "w:rain,", "clover", "wow")],
      words=[("w:sky.", "THE SKY", .5, .3, .6, "pill"), ("w:rain,", "RAIN?", .5, .44, .8, "sun")]),
    S("hayyard", (1100, 440, 1500), "But the sky is blue, and the sun is shining. Not one drop of rain!", beat="obstacle2", tag="blue sky, no rain",
      cam2=(1160, 400, 1340), actors=[], props=[prop("ht", A18.heat, 1240, 520, .9, True)],
      fx=[("show", "w:sun", "ht"), ("to", "w:sun", "#{p}ht_w", {"y": "-=30", "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the heat rises")],
      words=[("w:blue,", "BLUE SKY", .4, .5, .7, "pill"), ("w:shining.", "SUNNY!", .4, .64, .7, "sun"), ("w:drop", "NO RAIN!", .4, .78, .6, "pill")]),
    S("hayyard", (1100, 720, 1300), "Can you hold out your hands, and feel for rain? Any drops? No drops!", q=True, beat="obstacle2", tag="copy me: feel for rain", pause=3.0,
      cam2=(1100, 720, 1600), actors=[CL(1000), MI(1400, 720)],
      fx=[("face", 0.02, "clover", "happy"), UPLOOK("w:feel", -16)] + MFLAP("w:hands,", 3) + [("lookat", "w:No", "clover", 0), ("nod", "w:No", "clover"), ("hop", "wait:1.0", "milo"), ("hop", "wait:2.0", "clover")],
      words=[("w:hands,", "HANDS OUT!", .34, .24, .6, "sun"), ("wait:0.4", "YOUR TURN!", .34, .38, .62, "pill")]),
    S("hayyard", (1100, 700, 1400), "Is it raining on the farm? Yes, or no?", q=True, beat="obstacle2", tag="question: is it raining", pause=3.2,
      cam2=(1100, 700, 1720), actors=[CL(1000), MI(1400, 720)],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("hop", "wait:0.8", "milo")]),
    # ------------------------------------------------------------ OBSTACLE 3: the trough: is it the garden hose? No: rolled up and dry
    S("trough", WIDE, "Then Clover finds the garden hose. Maybe the hose is splashing! But the hose is rolled up. No water comes out.", trans="cut", beat="obstacle3", tag="the garden hose",
      cam2=(1000, 700, 1500), actors=[CL(400), MI(300, 600)], props=[HOSE()],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.3, 200, 2.2), ("fly", "w:Maybe", "milo", 360, 640, 1.4), ("face", "w:splashing!", "clover", "wow"),
          ("to", "w:rolled", "#{p}hs", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the rolled-up hose pulses"), ("lookat", "w:No", "clover", 8)],
      words=[("w:hose.", "THE HOSE?", .62, .3, .62, "sun"), ("w:rolled", "ROLLED UP", .62, .3, .6, "pill"), ("w:water", "NO WATER", .62, .44, .6, "pill")]),
    S("trough", CH("trough", stage=[CL(600)]), "It's not the hose. The hose is dry! But listen! Sploosh! It comes from behind the barn!", who="clover", beat="obstacle3", tag="Clover: not the hose",
      actors=[CL(600)], hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:hose.", "clover"), ("face", "w:listen!", "clover", "wow"), UPLOOK("w:listen!", -10), ("lookat", "w:behind", "clover", 0), ("hop", "w:barn!", "clover")],
      words=[("w:dry!", "DRY!", .74, .24, .8, "pill"), ("w:Sploosh!", "SPLOOSH!", .72, .24, .62, "sun"), ("w:behind", "BEHIND THE BARN!", .72, .4, .46, "pill")]),
    S("trough", (900, 720, 1400), "Is the hose wet, or dry?", q=True, beat="obstacle3", tag="question: wet or dry", pause=3.2,
      cam2=(900, 720, 1720), actors=[CL(600), MI(300, 640)], props=[HOSE()],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:wet,", ["WET", "DRY"], 1, "wait:1.8"), ("hop", "wait:0.8", "milo")]),
    # ------------------------------------------------------------ LOW MOMENT: the fence is too tall; Clover a little sad (gentle: nobody cries, Milo stays)
    S("mudfence", WIDE, "Clover trots behind the barn. Sploosh! But there is a tall, tall fence. Clover is too little to see over it.", trans="cut", beat="low", tag="the tall fence",
      cam2=(1100, 690, 1640), actors=[CL(560), MI(1180, 620)], props=[FM("fm", 1420), FM("fm2", 1700)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, 280, 2.2)] + MUD("w:Sploosh!") + MUD("w:tall,", "fm2") + [UPLOOK("w:tall,", -18), ("hop", "w:little", "clover"), ("hop", "w:see", "clover"), ("face", "w:too", "clover", "sad")]
         + MUD("w:over"),
      words=[("w:fence.", "A TALL FENCE!", .36, .24, .6, "sun"), ("w:little", "TOO LITTLE", .36, .38, .56, "pill")]),
    S("mudfence", (980, 740, 1400), "Not the ducks. Not the rain. Not the hose. And the fence is too tall. Clover feels a little sad.", beat="low", tag="Clover a little sad",
      cam2=(1000, 750, 1240), actors=FENCE,
      fx=[("face", 0.02, "clover", "sad"), ("fly", "w:rain.", "milo", 1140, 700, 1.4), ("lookat", "w:sad.", "clover", 10), UPLOOK("w:fence", -16)],
      words=[("w:sad.", "A LITTLE SAD", .64, .26, .6, "pill")]),
    S("mudfence", CH("mudfence", stage=FENCE), "The fence is too tall. Maybe I will never find out.", who="clover", beat="low", tag="Clover: maybe never",
      actors=FENCE, hide=["milo"], fx=[("face", 0.02, "clover", "sad"), UPLOOK("w:tall.", -14), ("lookat", "w:Maybe", "clover", 12)],
      words=[("w:never", "MAYBE NOT...", .72, .26, .62, "pill")]),
    S("mudfence", (1000, 760, 1200), "It's okay, Clover. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(1000, 770, 1100), actors=[CL(840), MI(1200, 740)],
      fx=[("face", 0.02, "clover", "sad"), ("fly", 0.2, "milo", 1180, 780, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "clover", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .5, .24, .62, "sun"), ("w:think,", "LET'S THINK!", .5, .36, .58, "pill")]),
    S("mudfence", (1000, 740, 1300), "How does Clover feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(1000, 740, 1600), actors=FENCE, hide=["milo"], fx=[("face", 0.02, "clover", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "clover", 10)]),
    # ------------------------------------------------------------ SOLUTION: Clover's own idea: she cannot see over the fence, but she can walk round it
    S("mudfence", CH("mudfence", 900, 160, 0, stage=FENCE), "I know! I cannot see over the fence. But I can walk round it! I will tiptoe, all the way round!", who="clover", beat="solution", tag="Clover's idea: walk round the fence",
      actors=FENCE, hide=["milo"], props=[BULB(1130, 700)],
      fx=[("face", 0.02, "clover", "wow"), ("show", "w:know!", "bulb"), UPLOOK("w:over", -14), ("face", "w:walk", "clover", "happy"), ("lookat", "w:walk", "clover", 0), ("nod", "w:round", "clover"), ("hop", "w:round!", "clover")],
      words=[("w:over", "NOT OVER...", .74, .24, .56, "pill"), ("w:round", "ROUND IT!", .74, .38, .7, "sun")]),
    S("mudfence", (1100, 700, 1700), "So Clover tiptoes along the tall fence. Tip, toe, tip, toe. All the way to the corner.", trans="cut", beat="solution", tag="Clover tiptoes along the fence",
      cam2=(1400, 700, 1500), actors=[CL(700), MI(1100, 620)], props=[FM("fm", 1420)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, 900, 6.5), ("fly", 0.3, "milo", 1900, 640, 6.0)] + MUD("w:Tip,") + MUD("w:corner."),
      words=[("w:Tip,", "TIP, TOE...", .5, .24, .6, "pill"), ("w:corner.", "TO THE CORNER!", .5, .24, .52, "sun")]),
    S("mudfence", (1100, 740, 1300), "Can you tiptoe, like Clover? Tip, toe, tip, toe! Very softly.", q=True, beat="solution", tag="copy me: tiptoe", pause=3.0,
      cam2=(1100, 740, 1600), actors=[CL(900), MI(1340, 740)],
      fx=[("face", 0.02, "clover", "happy"), TROT("w:Tip,", 120, 1.6), ("hop", "wait:0.6", "milo"), TROT("wait:0.8", -120, 1.6)],
      words=[("w:Tip,", "TIP, TOE!", .36, .24, .7, "sun"), ("wait:0.4", "YOUR TURN!", .36, .38, .62, "pill")]),
    S("wallow", (1060, 660, 1800), "And round the corner... Sploosh! Somebody pink is rolling in the cool, brown mud!", trans="cut", beat="solution", tag="round the corner: somebody pink in the mud",
      cam2=(1160, 680, 1500), actors=[CL(140), MI(720, 600)], hide=["milo"], props=[PG(), FM("fm", 960, 900, .9), FM("fm2", 1620, 900, .9)],
      fx=[("face", 0.02, "clover", "wow"), TROT(0.2, 240, 2.2)] + ROCK(0.1, 13) + MUD("w:Sploosh!", "fm", 200) + MUD("w:Sploosh!", "fm2", 200) + KICK("w:rolling", 9) + MUD("w:mud!", "fm2", 180),
      words=[("w:Sploosh!", "SPLOOSH!", .4, .22, .8, "sun"), ("w:pink", "SOMEBODY PINK!", .4, .36, .52, "pill")]),
    S("wallow", (1100, 680, 1500), "Who is it? A pig, or a duck?", q=True, beat="solution", tag="question: pig or duck", pause=3.2,
      cam2=(1100, 680, 1840), actors=[CL(420)], hide=["milo"], props=[PG()],
      fx=[("face", 0.02, "clover", "wow"), ("signs", "w:pig,", ["PIG", "DUCK"], 0, "wait:1.8")] + ROCK(0.1, 13) + BLINK("wait:0.6") + BLINK("wait:1.8")),
    S("wallow", (1300, 800, 1000), "It's a pig! A happy, pink pig, with a curly tail!", beat="solution", tag="it's a pig",
      cam2=(1300, 800, 860), actors=[], props=[PG()],
      fx=BLINK("w:pig!") + KICK("w:happy,", 5) + CURL("w:curly") + BLINK("w:tail!"),
      words=[("w:pig!", "A PIG!", .5, .22, .9, "sun"), ("w:curly", "CURLY TAIL!", .34, .36, .56, "pill")]),
    S("wallow", CH("wallow", stage=MEET), "Hello, pig! It was you! You are rolling in the mud!", who="clover", beat="solution", tag="Clover: hello, pig",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Hello,", "clover"), ("hop", "w:you!", "clover"), ("nod", "w:mud!", "clover")],
      words=[("w:Hello,", "HELLO!", .72, .24, .7, "sun"), ("w:you!", "IT WAS YOU!", .72, .4, .58, "pill")]),
    S("wallow", (1240, 720, 1400), "The pig rolls to the left. The pig rolls to the right. Oink, oink! The mud feels so cool, on a hot day.", beat="solution", tag="the pig rolls left and right",
      cam2=(1280, 730, 1240), actors=[], props=[PG(), FM("fm", 960, 900, .9), FM("fm2", 1620, 900, .9)],
      fx=[("to", "w:left.", "#{p}pg-pig", {"rotation": -14, "svgOrigin": "0 -70", "duration": .7, "ease": "sine.inOut"}, "the pig rolls to the left")] + MUD("w:left.", "fm", 180)
         + [("to", "w:right.", "#{p}pg-pig", {"rotation": 14, "svgOrigin": "0 -70", "duration": .9, "ease": "sine.inOut"}, "the pig rolls to the right")] + MUD("w:right.", "fm2", 180)
         + KICK("w:Oink,", 7) + [("to", "w:mud", "#{p}pg-pig", {"rotation": 0, "svgOrigin": "0 -70", "duration": .7, "ease": "sine.inOut"}, "")] + BLINK("w:cool,") + CURL("w:hot"),
      words=[("w:left.", "LEFT!", .3, .24, .7, "sun"), ("w:right.", "RIGHT!", .7, .24, .7, "sun"), ("w:cool,", "SO COOL!", .5, .24, .7, "pill")]),
    S("wallow", CH("wallow", stage=MEET), "Look, Milo! The pig is not hot at all. The mud keeps the pig cool!", who="clover", beat="solution", tag="Clover: the mud keeps the pig cool",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "wow"), ("nod", "w:not", "clover"), ("face", "w:mud", "clover", "happy"), ("hop", "w:cool!", "clover")],
      words=[("w:not", "NOT HOT!", .72, .24, .66, "sun"), ("w:cool!", "COOL MUD!", .72, .4, .6, "pill")]),
    S("wallow", (1060, 680, 1500), "Who was rolling in the mud on the farm? A pig, or a fish?", q=True, beat="solution", tag="question: pig or fish", pause=3.2,
      cam2=(1060, 680, 1840), actors=MEET, hide=["milo"], props=[PG()],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:pig,", ["PIG", "FISH"], 0, "wait:1.8")] + ROCK(0.1, 13) + BLINK("wait:0.8")),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "Pigs roll in mud to keep cool. The wet mud cools a pig's skin, on a hot day!", beat="fact", tag="fact: mud keeps a pig cool",
      cam2=(960, 550, 1440), props=[prop("pf", A.pig_roll, 760, 800, 1.0), prop("sn", art3.hot_sun, 1420, 380, .8), prop("cw", A.coolwaves, 760, 400, 1.0, True)],
      fx=[("to", "w:roll", "#{p}pf-pig", {"rotation": 11, "svgOrigin": "0 -70", "duration": .55, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the pig rolls in the mud"),
          ("show", "w:cools", "cw"), ("to", "w:cools", "#{p}cw_w", {"y": "-=24", "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "cool waves rise from the mud"),
          ("to", "w:hot", "#{p}sn-rays", {"rotation": 30, "svgOrigin": "0 0", "duration": 1.6, "ease": "none"}, "the hot sun's rays turn")],
      words=[("w:cool.", "KEEP COOL!", .72, .56, .56, "sun"), ("w:hot", "A HOT DAY", .72, .7, .46, "pill")]),
    S("paper_blue", (960, 600, 1300), "Why do pigs roll in mud? To keep cool, or to get warm?", q=True, beat="fact", tag="question: cool or warm", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pf", A.pig_roll, 960, 840, .8)],
      fx=[("signs", "w:cool,", ["COOL", "WARM"], 0, "wait:1.8"), ("to", 0.1, "#{p}pf-pig", {"rotation": 11, "svgOrigin": "0 -70", "duration": .55, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the pig rolls")]),
    S("paper", (960, 540, 1560), "A pig cannot sweat much to cool down. So on a hot day, a pig looks for cool, wet mud!", beat="fact", tag="fact: a pig cannot sweat much",
      cam2=(960, 550, 1440), props=[prop("ps", lambda q: A.pig(q, False), 680, 820, 1.0), prop("ns", A.nosweat, 1360, 400, 1.0), prop("sp", art3.splash, 1360, 800, .6, True)],
      fx=[("to", "w:sweat", "#{p}ns", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the no-sweat sign pulses"),
          ("show", "w:looks", "sp"), ("to", "w:hot", "#{p}ps-tail", {"rotation": 16, "svgOrigin": "-222 -200", "duration": .25, "yoyo": True, "repeat": 5}, "the tail wiggles")]
         + BLINK("w:cannot", "ps"),
      words=[("w:sweat", "NOT MUCH SWEAT", .7, .62, .42, "pill"), ("w:mud!", "COOL MUD!", .36, .24, .6, "sun")]),
    S("paper", (960, 600, 1300), "Can a pig sweat a lot? Yes, or no?", q=True, beat="fact", tag="question: sweat a lot", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("ps", lambda q: A.pig(q, False), 960, 860, .8)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8")] + BLINK("w:sweat", "ps") + BLINK("wait:1.0", "ps")),
    S("paper_pink", (960, 540, 1560), "Mud also covers a pig's skin, and keeps the sun off. It works like sunscreen!", beat="fact", tag="fact: mud keeps the sun off",
      cam2=(960, 550, 1440), props=[prop("pm", A.pig, 700, 830, 1.0), prop("sn", art3.hot_sun, 1500, 330, .7), prop("ry", A.rays, 690, 500, 1.0, True)],
      fx=[("to", "w:covers", "#{p}pm", {"scale": 1.05, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the muddy pig pulses"),
          ("show", "w:sun", "ry"), ("to", "w:sun", "#{p}ry_w", {"opacity": .4, "duration": .3, "yoyo": True, "repeat": 5}, "the rays stop at the mud")] + BLINK("w:works", "pm"),
      words=[("w:covers", "MUD COVER", .72, .62, .46, "pill"), ("w:sunscreen!", "LIKE SUNSCREEN!", .68, .76, .44, "sun")]),
    S("paper_pink", (960, 600, 1300), "What keeps the sun off a pig's skin? Mud, or a hat?", q=True, beat="fact", tag="question: mud or hat", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pm", A.pig, 960, 860, .8)],
      fx=[("signs", "w:Mud,", ["MUD", "HAT"], 0, "wait:1.8")] + BLINK("w:sun", "pm") + BLINK("wait:1.2", "pm")),
    # ------------------------------------------------------------ WARM ENDING: friends in the sun; the rhyme and the tune
    S("wallow", WIDE, "All afternoon, Clover and the pig are friends. The pig rolls, sploosh, and Clover hops!", trans="cut", beat="ending", tag="friends all afternoon",
      cam2=(1000, 660, 1700), actors=MEET, props=[PG(), FM("fm2", 1620, 900, .9)],
      fx=[("face", 0.02, "clover", "happy"), ("fly", 0.3, "milo", 740, 640, 1.6), ("hop", "w:friends.", "clover")] + ROCK("w:rolls,", 5) + MUD("w:sploosh,", "fm2", 190) + [("hop", "w:hops!", "clover"), ("hop", "w:Clover:2", "clover")],
      words=[("w:friends.", "FRIENDS!", .34, .24, .7, "sun"), ("w:sploosh,", "SPLOOSH!", .34, .38, .6, "pill")]),
    S("wallow", CH("wallow", stage=MEET), "Hooray! I found a new friend! Walking round the fence was the best way!", who="clover", beat="ending", tag="Clover: a new friend",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Hooray!", "clover"), ("nod", "w:friend!", "clover"), ("hop", "w:best", "clover")],
      words=[("w:Hooray!", "HOORAY!", .72, .24, .8, "sun"), ("w:best", "THE BEST WAY!", .72, .4, .56, "pill")]),
    S("wallow", CH("wallow", 900, 160, 0, stage=MEET), RHYME, who="clover", beat="ending", tag="the mud rhyme",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Sploosh,:1", "clover"), ("hop", "w:happy", "clover"), ("nod", "w:Cool,", "clover"), ("nod", "w:away.", "clover"), ("hop", "w:hooray!", "clover")],
      words=[("w:Sploosh,:1", "SPLOOSH!", .74, .24, .7, "sun"), ("w:Cool,", "COOL, WET MUD!", .74, .38, .46, "pill"), ("w:hooray!", "HOORAY!", .74, .52, .6, "sun")]),
    S("wallow", (960, 660, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the mud tune", cam2=(1040, 700, 1500),
      actors=MEET, props=[PG(), FM("fm", 960, 900, .9), FM("fm2", 1620, 900, .9)],
      fx=[("face", 0.02, "clover", "happy"), ("fly", TB(1), "milo", 1000, 560, 2.4), ("hop", TB(4), "clover"), ("fly", TB(7.5), "milo", 620, 620, 2.2),
          ("hop", TB(10), "clover"), ("fly", TB(11), "milo", 760, 580, 1.6), ("hop", TB(14), "clover")]
         + ROCK(TB(0), 7) + MUD(TB(3), "fm", 180) + KICK(TB(5), 7) + ROCK(TB(8), 7) + MUD(TB(11), "fm2", 180) + BLINK(TB(2)) + BLINK(TB(9)) + CURL(TB(13))
         + [("word", TB(0), "SPLOOSH!", {"x": 1240, "y": 440, "size": 70, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "COOL, WET MUD!", {"x": 1240, "y": 440, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "HOORAY!", {"x": 1240, "y": 440, "size": 60, "cls": "pill", "hold": 1.9})]),
    S("wallow", MC("wallow", 820, stage=MEET), "Clover, you walked all the way round the fence. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=MEET, hide=["clover"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:walked", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .72, .3, .7, "sun")]),
    S("wallow", (1000, 700, 1400), "Do you remember? How did Clover find the pig? Walking round the fence, or flying over it?", q=True, beat="ending", tag="question: round or over", pause=3.2,
      cam2=(1000, 700, 1720), actors=MEET, hide=["milo"], props=[PG()],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Walking", ["ROUND", "OVER"], 0, "wait:1.8"), ("hop", "wait:1.0", "clover")] + ROCK(0.1, 15)),
    S("paper_blue", (960, 600, 1300), "And why does a pig roll in mud? To keep cool, or to go to sleep?", q=True, beat="ending", tag="question: cool or sleep", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("pf", A.pig_roll, 960, 840, .8)],
      fx=[("signs", "w:cool,", ["COOL", "SLEEP"], 0, "wait:1.8"), ("to", 0.1, "#{p}pf-pig", {"rotation": 11, "svgOrigin": "0 -70", "duration": .55, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "the pig rolls")]),
    S("wallow", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 660, 1700),
      actors=[CL(420), MI(720, 760)], props=[PG(), FM("fm2", 1620, 900, .9)],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:hot,", "milo")] + ROCK("w:happy", 5) + [("nod", "w:Cool,", "clover")] + MUD("w:mud:2", "fm2", 180) + KICK("w:Oink,:1", 7) + [("hop", "w:hooray!", "clover")],
      words=[("w:Sploosh,:1", "SPLOOSH!", .5, .2, .5, "sun"), ("w:Cool,", "COOL, WET MUD!", .5, .2, .42, "pill"), ("w:hooray!", "HOORAY!", .5, .2, .5, "sun")]),
    S("wallow", (1000, 680, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1040, 700, 1400),
      actors=MEET, props=[PG()],
      fx=[("face", 0.02, "clover", "happy"), ("hop", 0.6, "clover"), ("fly", 1.0, "milo", 760, 640, 1.8), ("hop", 3.2, "clover")] + ROCK(0.2, 7) + BLINK(1.4),
      words=[(TB(3), "FRIENDS!", .5, .22, .8, "sun")]),
    S("wallow", (1000, 680, 1600), "What a hot, sunny day, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 680, 1800), actors=[CL(420), MI(720, 760)], props=[PG()],
      fx=[("face", 0.02, "clover", "happy"), ("face", "w:sunny", "milo", "happy"), ("hop", "w:See", "clover"), ("face", "w:new", "milo", "wow")] + BLINK("w:adventure,") + CURL("w:friend!"),
      words=[("w:friend!", "A NEW FRIEND!", .5, .22, .56, "sun"), ("w:See", "SEE YOU SOON!", .5, .22, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep45:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# feet above the caption band (IMPROVE Dec 9: a two-line caption never sits on legs or feet): on the farm places, wherever Clover is in the
# picture, each camera's middle is low enough that her feet end at 78% of the frame height or higher
FARMS = {"mudfence", "farm", "duckpond", "hayyard", "trough", "wallow"}
for _s in SHOTS:
    if _s["place"] not in FARMS or "clover" in _s["hide"]: continue
    _cl = [a for a in (_s["actors"] if _s["actors"] is not None else STAGES[_s["place"]]) if a[0] == "clover"]
    if not _cl: continue
    _fy = _cl[0][3]
    for _k in ("cam", "cam2"):
        _c = _s[_k]
        if isinstance(_c, tuple): _s[_k] = (_c[0], max(_c[1], round(_fy - .1575 * _c[2])), _c[2])

# thumbnail (thumb.py): the promise's answer picture: one happy muddy pig rolling in the brown mud; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep45": {"place": "wallow", "cam": (1290, 760, 1150),
                "actors": [],
                "props": [(A.pig_roll, 1290, 930, 1.15)],
                "words": [("SPLOOSH!", 1290, 520, 150, "sun", -4)]},
}
