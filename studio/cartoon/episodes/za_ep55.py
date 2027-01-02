"""za_ep55 - Milo's Zoo Adventures: "Who Wakes Up the Farm Every Morning?" (cartoon adventure, the 3D music-and-sync process: "beat").
Farm week: Clover the lamb and the rooster at sunrise.
At sunrise a loud call wakes the whole farm: "Cock-a-doodle-doo!" (said in speech; the rooster has no voice and no sound effect). Clover and
Milo want to find out who is calling. Every time they run to look, the call is over. Obstacle 1: the barn: is it the old alarm clock? No: it
only goes tick, tock. Obstacle 2: the duck pond: is it the ducks? No: they float very still, and ducks say quack. Obstacle 3: the meadow: is
it Mama Sheep? No: Mama says baa. Low moment: the farm is quiet; they ran and ran and the call was always over; Clover is a little sad
("maybe I will never find out"; never crying; Milo stays with her). Then Clover has her OWN idea: the call comes when the sun comes up, so
tomorrow she will get up very early, before the sun, and wait very quietly by the fence. Next morning she waits by the tall fence post; the
sun comes up; a rooster hops up onto the post and calls. Three fact boards with questions, Clover SAYS the rhyme, the tune is played on
instruments. Nobody is hurt, lost, crying or trapped; nobody chases or touches the rooster; the copy-me moves are on the spot (stretch and
yawn; flap your arms; sit very still).
Changed from the premise: "not the farmer's alarm clock" is the old alarm clock in the barn (no person is drawn); "not the cow" is Mama Sheep
(no cow drawing exists in the repo; the sheep are art_za_ep16's).

FACTS, read at the source on Dec 13 2026, about 7:40 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [ALM]  The Old Farmer's Almanac, "Why Do Roosters Crow? 10 Riveting Facts About Roosters!" (Catherine Boeckmann, Apr 17 2026, loaded fully):
   "Yes, a rooster or cock is the term for an adult male chicken."   "they do usually START crowing just before sunrise."
   "Roosters crow all the time—morning, afternoon, and evening!"   "No. Hens do not need a rooster to lay eggs."
   "Males have long tail feathers, a larger comb and wattles,"
 [RSPCA] RSPCA Australia Knowledgebase, "Do I need to keep a rooster with my backyard hens?" (updated Sep 19 2023, loaded fully):
   "They crow – loudly – every morning."   "This crowing usually starts before dawn, but also occurs when the rooster is eating, bathing, or feels threatened."
   "The truth is that hens will lay eggs with or without a rooster."
 [AZ]   A-Z Animals, "Roosters Do More Than Crow, Here Are 6 Ways They Earn Their Keep" (updated Jul 9 2026, loaded fully):
   "Of course, roosters can't have eggs."   "Roosters crow loudly in the early hours of the morning primarily driven by an internal circadian clock."
 [NG]   National Geographic, "How a Rooster Knows to Crow at Dawn" (Mar 19 2013, loaded fully): "the roosters would start to crow two hours before the onset of light"
 [SM]   Smithsonian, "How Do Roosters Know When to Crow?" (Mar 18 2013, loaded fully); [VOA] VOA News, "Roosters' Dawn Crowing Set by Internal Clock" (Mar 21 2013, loaded fully):
   "often occurs like clockwork as the rising sun lights up the eastern horizon at the start of a new day."
 Said as facts in the film (three fact boards, questions, recap): a rooster is a grown-up boy chicken (adult male chicken) [ALM]; he has a big
 red comb and long tail feathers [ALM]; roosters crow every morning, often starting before the sun comes up [RSPCA, ALM, NG, AZ]; hens lay eggs,
 roosters do not [AZ "roosters can't have eggs"; ALM, RSPCA: hens lay eggs].
 NOT said as facts: that roosters crow ONLY in the morning (ALM and RSPCA say they crow at other times too: in the story he calls again at the
 picnic), why roosters crow (the internal clock), anything about ducks, clocks or sheep sounds as facts ("quack", "baa", "tick, tock" and
 "cock-a-doodle-doo" are the story's words), the rooster's colours.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13         # think_bulb
import art_za_ep16 as A16         # the lamb's kit points, sheep_mama, meadow, barn
import art_za_ep18 as A18
import art_za_ep30 as A30         # hen, eggs, cross
import art_za_ep45 as A45         # duckpond, duck
import art_za_ep55 as A
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

G = 945                                                     # where feet stand on every farm place here
FARMS = {"farm_dawn", "barn", "duckpond", "meadow", "fencepost_early", "fencepost"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Clover's feet would be inside the frame but under 78% of its height, the
    camera's middle moves down until they end at 78%. Done BEFORE the words are placed (as in za_ep46-54)."""
    if place not in FARMS or "clover" in kw.get("hide", ()): return cam, kw
    cl = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "clover"]
    if not cl: return cam, kw
    fy = cl[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the
    caption band (IMPROVE Dec 6-7). As in za_ep38-za_ep54."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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


EP = {"id": "za_ep55", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Wakes Up the Farm Every Morning?", "thumb_text": "SO EARLY!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who wakes up the farm every morning? Every day at sunrise a loud call wakes Clover the lamb: cock-a-doodle-doo! Clover and Milo "
                      "want to find out who is calling. Is it the old alarm clock in the barn? The ducks on the pond? Mama Sheep? Every time they run "
                      "to look, the call is over... Then Clover has her very own idea. A gentle farm adventure for ages 2-6 about patience and "
                      "waiting quietly, with questions to answer, moves to copy and a little tune.\n"
                      "Kids see that a rooster is a grown-up boy chicken with a big red comb and long tail feathers, that roosters crow every "
                      "morning and often start before the sun comes up, and that hens lay eggs but roosters do not.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nThe Old Farmer's Almanac (Why Do Roosters Crow?); RSPCA Australia Knowledgebase (Do I need to keep "
                      "a rooster with my backyard hens?); A-Z Animals (Roosters Do More Than Crow); National Geographic (How a Rooster Knows to Crow "
                      "at Dawn); Smithsonian (How Do Roosters Know When to Crow?)."),
      "tags": ["rooster for kids", "rooster cartoon", "why do roosters crow", "cock a doodle doo", "chickens for kids", "farm animals for kids",
               "farm story for kids", "lamb cartoon", "morning song for kids", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y=G, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
MA = lambda x, y=935, s=.74, f=True: ("mama", "sheep_mama", x, y, s, f)
STAGES = {
    "farm_dawn": [CL(520), MI(980, 620)],
    "barn": [CL(700, 940), MI(1060, 600)],
    "duckpond": [CL(400), MI(720, 600)],
    "meadow": [CL(520, 940), MA(1240), MI(880, 560)],
    "fencepost_early": [CL(760), MI(500, 640)],
    "fencepost": [CL(760), MI(500, 640)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 643, 1920)
CH = lambda place, w=880, dx=130, dy=10, stage=None: C(place, "clover", "head", w, dx, dy, stage=stage)       # Clover's face on the left, room for words on the right
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

FP = A.FP                                                   # the top of the tall fence post: the rooster stands here
RS = lambda x=FP[0], y=FP[1], s=.8, hidden=False, pid="ro": prop(pid, A.rooster, x, y, s, hidden)
CW = lambda pid="cw", x=1600, y=420, s=1.0: prop(pid, A.crowlines, x, y, s, True)
CLOCK = lambda: prop("ck", A.clock, 220, 630, .9)
DUCKS = lambda: [prop("dk1", A45.duck, 1080, 888, .8), prop("dk2", A45.duck, 1360, 906, .9), prop("dk3", A45.duck, 1640, 890, .8)]
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)
UPLOOK = lambda at, deg=-14: ("lookat", at, "clover", deg)
TROT = lambda at, dx, d: ("walk", at, "clover", dx, d)


def CALL(at, pid="cw"):
    """the call's sound lines pop out and fade (the call is SAID in the line; no sound effect). The wrapper carries the opacity (a hidden prop)."""
    return [("to", at, "#{p}%s_w" % pid, {"keyframes": [{"opacity": 1, "duration": .05}, {"opacity": 1, "duration": 1.25}, {"opacity": 0, "duration": .35}]}, "the call's sound lines pop out"),
            ("to", at, "#{p}%s" % pid, {"keyframes": [{"scale": .6, "duration": .01}, {"scale": 1.1, "duration": .35, "ease": "back.out"}, {"scale": 1.0, "duration": .9}], "transformOrigin": "0% 50%"}, "")]


def CROW(at, pid="ro", hold=1.4):
    """the rooster stretches up his head, opens his beak and calls"""
    return [("to", at, "#{p}%s-neck" % pid, {"keyframes": [{"rotation": -26, "duration": .3, "ease": "power2.out"}, {"rotation": -24, "duration": hold}, {"rotation": 0, "duration": .35}], "svgOrigin": "60 -250"}, "the rooster stretches up and calls"),
            ("to", at, "#{p}%s-jaw" % pid, {"keyframes": [{"rotation": 24, "duration": .25}, {"rotation": 20, "duration": hold}, {"rotation": 0, "duration": .3}], "svgOrigin": "158 -318"}, ""),
            ("to", at, "#{p}%s-wing" % pid, {"keyframes": [{"rotation": -18, "duration": .15}, {"rotation": 0, "duration": .15}, {"rotation": -18, "duration": .15}, {"rotation": 0, "duration": .15}], "svgOrigin": "-20 -170"}, "")]


def RBLINK(at, pid="ro"): return [("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08, "delay": .1}]}, "the rooster blinks")]
def FLUFF(at, pid="ro", n=5): return [("to", at, "#{p}%s-tail" % pid, {"rotation": -6, "svgOrigin": "-90 -200", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the long tail feathers sway")]
def RHOP(at, pid="ro"): return [("to", at, "#{p}%s-r" % pid, {"keyframes": [{"y": -40, "duration": .18, "ease": "power2.out"}, {"y": 0, "duration": .2, "ease": "power2.in"}]}, "the rooster hops")]
def PECK(at, pid="ro", n=3): return [("to", at, "#{p}%s-neck" % pid, {"rotation": 22, "svgOrigin": "60 -250", "duration": .2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the rooster nods")]
def BOB(at, n=7): return [("to", at, "#{p}dk%d-b" % k, {"y": -7, "duration": .8 + .1 * k, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the ducks bob on the water" if k == 1 else "") for k in (1, 2, 3)]
def MFLAP(at, n=5): return [("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")]
def TICK(at, n=7): return [("to", at, "#{p}ck-c", {"rotation": 4, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the clock rocks: tick, tock")]
def UPRISE(at, pid="ro"):
    """the rooster flutters up onto the fence post (it starts hidden in the grass below the post)"""
    return [("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": .12}, "the rooster flutters up onto the post"),
            ("fromto", at, "#{p}%s-r" % pid, {"y": 300}, {"keyframes": [{"y": -30, "duration": .55, "ease": "power2.out"}, {"y": 0, "duration": .25, "ease": "power2.in"}]}, ""),
            ("to", at, "#{p}%s-wing" % pid, {"rotation": -30, "svgOrigin": "-20 -170", "duration": .12, "yoyo": True, "repeat": 5}, "")]


# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-54; score_za_ep55 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # cock-a-doodle, cock-a-doo, the sun is up, the sky is blue (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # the rooster calls, good morning, you, wake up, friends, the day is new (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Cock-a-doodle, cock-a-doo, the sun is up, the sky is blue! The rooster calls, good morning, you! Wake up, friends, the day is new!"

POST = [CL(760), MI(500, 640)]
MEET = [CL(860), MI(500, 620)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: a loud call at sunrise, from behind the barn
    S("farm_dawn", (1260, 640, 1500), "Who wakes up the farm every morning? Listen! Cock-a-doodle-doo! Somebody is calling, behind the barn!", beat="hook", tag="hook: a call at sunrise",
      cam2=(1240, 620, 1360), actors=[CL(900)], hide=["milo"], props=[CW("cw", 1720, 560)],
      fx=[("face", 0.02, "clover", "wow"), UPLOOK(0.1, -12)] + CALL(0.2) + CALL("w:Listen!") + CALL("w:calling,") + CALL("w:barn!")
         + [("hop", "w:Listen!", "clover"), ("lookat", "w:Somebody", "clover", -8)],
      words=[("w:wakes", "WHO?", .36, .22, .8, "sun"), ("w:Listen!", "COCK-A-DOODLE-DOO!", .5, .34, .44, "pill")]),
    S("farm_dawn", (1240, 640, 1440), "Is the sun coming up on the farm? Yes, or no?", q=True, beat="hook", tag="question: is the sun coming up", pause=3.2,
      cam2=(1000, 640, 1840), actors=[CL(900)], hide=["milo"], props=[CW("cw", 1720, 560)],
      fx=[("face", 0.02, "clover", "wow"), UPLOOK(0.1, -12), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + CALL("wait:0.6")),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Clover wants to find out who is calling
    S("farm_dawn", WIDE, "Hello, I'm Milo! This is Clover, the lamb. Every morning, a loud call wakes Clover up. Cock-a-doodle-doo!", trans="cut", beat="goal", tag="Milo and Clover at sunrise",
      cam2=(900, 640, 1700), actors=[CL(380), MI(980, 620)], props=[CW("cw", 1720, 560)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "clover", "happy"), TROT("w:Clover,", 140, 1.4), ("fly", "w:morning,", "milo", 1100, 600, 1.6), UPLOOK("w:call", -10),
          ("face", "w:wakes", "clover", "wow"), ("hop", "w:up.", "clover")] + CALL("w:up."),
      words=[("w:morning,", "EVERY MORNING", .34, .24, .5, "sun"), ("w:up.", "A LOUD CALL!", .34, .37, .56, "pill")]),
    S("farm_dawn", CH("farm_dawn"), "Who is calling, so early in the morning? I want to find out!", who="clover", beat="goal", tag="Clover: I want to find out",
      hide=["milo"], fx=[("face", 0.02, "clover", "wow"), UPLOOK("w:calling,", -10), ("lookat", "w:want", "clover", 0), ("face", "w:want", "clover", "happy"), ("nod", "w:find", "clover")],
      words=[("w:calling,", "WHO?", .74, .24, .9, "sun"), ("w:find", "LET'S FIND OUT!", .72, .4, .52, "pill")]),
    S("farm_dawn", (760, 700, 1300), "Good morning! Can you stretch up high, and give a big yawn, like this? Stretch, and yawn!", q=True, beat="goal", tag="copy me: stretch and yawn", pause=3.0,
      cam2=(760, 700, 1600), actors=[CL(520), MI(1000, 720)],
      fx=[("face", 0.02, "clover", "happy"), UPLOOK("w:stretch", -16)] + MFLAP("w:high,", 5) + [("lookat", "w:yawn,", "clover", 0)] + MFLAP("wait:0.4", 9) + [("hop", "wait:1.0", "clover"), ("hop", "wait:2.2", "milo")],
      words=[("w:stretch", "STRETCH UP!", .46, .22, .6, "sun"), ("wait:0.4", "YOUR TURN!", .46, .36, .62, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: the barn: is it the old alarm clock? No: it only goes tick, tock
    S("farm_dawn", (900, 660, 1600), "Cock-a-doodle-doo! There it is again! Maybe it comes from the barn. Come on, Clover!", beat="obstacle1", tag="the call again: the barn?",
      cam2=(1100, 640, 1500), actors=[CL(520), MI(980, 620)], props=[CW("cw", 1720, 560)],
      fx=[("face", 0.02, "clover", "wow")] + CALL(0.1) + [UPLOOK(0.2, -10), ("hop", "w:again!", "clover"), ("fly", "w:Maybe", "milo", 1260, 560, 1.6), TROT("w:Come", 360, 2.0)],
      words=[("w:again!", "AGAIN!", .3, .24, .7, "sun"), ("w:barn.", "THE BARN?", .3, .37, .6, "pill")]),
    S("barn", WIDE, "But when they get to the barn, the call is over. There is only the old alarm clock. Tick, tock. Tick, tock.", trans="cut", beat="obstacle1", tag="the barn: the alarm clock",
      cam2=(760, 600, 1500), actors=[CL(1000, 940), MI(1360, 600)], props=[CLOCK(), prop("tt", A.ticktock, 220, 500, .9, True)],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.2, -260, 2.2), ("fly", "w:only", "milo", 1300, 650, 1.4), ("face", "w:over.", "clover", "wow"), ("lookat", "w:clock.", "clover", 6)]
         + TICK("w:clock.", 9) + [("show", "w:Tick,:1", "tt", None, False)],
      words=[("w:over.", "THE CALL IS OVER", .5, .24, .48, "pill"), ("w:Tick,:1", "TICK, TOCK...", .5, .37, .56, "sun")]),
    S("barn", CH("barn", stage=[CL(740, 940)]), "The clock is not ringing. It only goes tick, tock. It's not the clock!", who="clover", beat="obstacle1", tag="Clover: not the clock",
      actors=[CL(740, 940)], hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("lookat", "w:clock", "clover", 10), ("nod", "w:tick,", "clover"), ("nod", "w:tock.", "clover"), ("lookat", "w:not:2", "clover", 0)],
      words=[("w:ringing.", "NOT RINGING", .72, .24, .54, "pill"), ("w:not:2", "NOT THE CLOCK", .72, .38, .5, "sun")]),
    S("barn", (560, 640, 1400), "What does the old clock say? Tick, tock, or cock-a-doodle-doo?", q=True, beat="obstacle1", tag="question: tick tock", pause=3.2,
      cam2=(700, 640, 1720), actors=[CL(740, 940)], hide=["milo"], props=[prop("ck", A.clock, 330, 940, .8)],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Tick,", ["TICK, TOCK", "COCK-A-DOO"], 0, "wait:1.8")] + TICK(0.1, 15)),
    # ------------------------------------------------------------ OBSTACLE 2: the duck pond: is it the ducks? No: very still, and ducks say quack
    S("duckpond", WIDE, "Cock-a-doodle-doo! Now it comes from the pond! Maybe the ducks are calling! Clover runs, run, run, run!", trans="cut", beat="obstacle2", tag="the duck pond",
      cam2=(1000, 660, 1700), actors=[CL(240), MI(720, 600)], props=DUCKS(),
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:pond!", "clover"), ("fly", "w:Maybe", "milo", 760, 640, 1.4), TROT("w:runs,", 260, 2.2)] + BOB(0.1, 11),
      words=[("w:pond!", "THE POND!", .62, .26, .56, "pill"), ("w:ducks", "THE DUCKS?", .62, .4, .62, "sun")]),
    S("duckpond", (1360, 780, 1200), "But the call is over again. The ducks float very, very still. And ducks say quack, quack!", beat="obstacle2", tag="the ducks float still",
      cam2=(1360, 770, 1060), actors=[], props=DUCKS(),
      fx=BOB(0.1, 13) + [("to", "w:quack,", "#{p}dk2_w", {"rotation": -4, "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "a duck nods")],
      words=[("w:still.", "VERY STILL", .5, .22, .6, "sun"), ("w:quack,", "QUACK, QUACK!", .5, .35, .52, "pill")]),
    S("duckpond", (1000, 720, 1400), "Can you flap your arms, like a duck's wings? Flap, flap, flap! Quack!", q=True, beat="obstacle2", tag="copy me: flap like a duck", pause=3.0,
      cam2=(1000, 720, 1700), actors=[CL(440), MI(760, 700)], props=DUCKS(),
      fx=[("face", 0.02, "clover", "happy")] + MFLAP("w:flap", 7) + MFLAP("w:Flap,", 9) + [("hop", "wait:0.6", "clover")] + MFLAP("wait:0.4", 11) + [("hop", "wait:2.0", "clover")] + BOB(0.1, 11),
      words=[("w:flap", "FLAP, FLAP!", .64, .22, .6, "sun"), ("wait:0.4", "YOUR TURN!", .64, .36, .62, "pill")]),
    S("duckpond", (1000, 720, 1400), "What do the ducks say? Quack, or cock-a-doodle-doo?", q=True, beat="obstacle2", tag="question: quack", pause=3.2,
      cam2=(1000, 720, 1720), actors=[CL(440)], hide=["milo"], props=DUCKS(),
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Quack,", ["QUACK", "COCK-A-DOO"], 0, "wait:1.8")] + BOB(0.1, 11)),
    # ------------------------------------------------------------ OBSTACLE 3: the meadow: is it Mama Sheep? No: Mama says baa
    S("meadow", WIDE, "Cock-a-doodle-doo! Up on the meadow! Maybe it is Mama Sheep! Clover runs up the hill.", trans="cut", beat="obstacle3", tag="the meadow: Mama Sheep?",
      cam2=(1000, 640, 1700), actors=[CL(260, 940), MA(1440), MI(560, 560)],
      fx=[("face", 0.02, "clover", "wow"), ("hop", "w:meadow!", "clover"), ("fly", "w:Maybe", "milo", 640, 500, 1.6), TROT("w:runs", 340, 2.2), ("nod", "w:Sheep!", "mama")],
      words=[("w:meadow!", "THE MEADOW!", .56, .22, .56, "pill"), ("w:Sheep!", "MAMA SHEEP?", .56, .34, .58, "sun")]),
    S("meadow", (1080, 700, 1300), "Mama, was it you? Mama Sheep smiles. Baa! Mama only says baa. And the call is over, again.", beat="obstacle3", tag="Mama says baa",
      cam2=(1080, 700, 1160), actors=[CL(760, 940), MA(1240)], hide=["milo"],
      fx=[("face", 0.02, "clover", "happy"), ("face", "w:smiles.", "mama", "happy"), ("nod", "w:Baa!", "mama"), ("nod", "w:baa.", "mama"), ("face", "w:over,", "clover", "wow"), ("lookat", "w:again.", "clover", 6)],
      words=[("w:Baa!", "BAA!", .76, .24, .8, "sun"), ("w:over,", "OVER AGAIN!", .36, .24, .54, "pill")]),
    S("meadow", (1000, 700, 1400), "What does Mama Sheep say? Baa, or cock-a-doodle-doo?", q=True, beat="obstacle3", tag="question: baa", pause=3.2,
      cam2=(1000, 700, 1720), actors=[CL(760, 940), MA(1240)], hide=["milo"],
      fx=[("face", 0.02, "clover", "happy"), ("signs", "w:Baa,", ["BAA", "COCK-A-DOO"], 0, "wait:1.8"), ("nod", "wait:0.8", "mama")]),
    # ------------------------------------------------------------ LOW MOMENT: the call is always over; Clover a little sad (gentle: nobody cries, Milo stays)
    S("meadow", (900, 700, 1500), "Then the farm is quiet. Not the clock. Not the ducks. Not Mama Sheep. Clover feels a little sad.", beat="low", tag="Clover a little sad",
      cam2=(900, 720, 1260), actors=[CL(760, 940), MI(1140, 640)],
      fx=[("face", 0.02, "clover", "happy"), ("face", "w:quiet.", "clover", "sad"), ("fly", "w:ducks.", "milo", 1120, 700, 1.4), ("lookat", "w:sad.", "clover", 10)],
      words=[("w:quiet.", "SO QUIET", .32, .24, .56, "pill"), ("w:sad.", "A LITTLE SAD", .32, .36, .56, "sun")]),
    S("meadow", CH("meadow", stage=[CL(760, 940)]), "Every time we run to look, the call is over. Maybe I will never find out.", who="clover", beat="low", tag="Clover: maybe never",
      actors=[CL(760, 940)], hide=["milo", "mama"], fx=[("face", 0.02, "clover", "sad"), ("lookat", "w:Maybe", "clover", 12)],
      words=[("w:never", "MAYBE NOT...", .72, .26, .62, "pill")]),
    S("meadow", (900, 720, 1200), "It's okay, Clover. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(900, 730, 1100), actors=[CL(760, 940), MI(1060, 700)], hide=["mama"],
      fx=[("face", 0.02, "clover", "sad"), ("fly", 0.2, "milo", 1040, 760, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "clover", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .3, .24, .56, "sun"), ("w:think,", "LET'S THINK!", .3, .35, .52, "pill")]),
    S("meadow", (900, 700, 1300), "How does Clover feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(900, 700, 1600), actors=[CL(760, 940)], hide=["milo", "mama"], fx=[("face", 0.02, "clover", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "clover", 10)]),
    # ------------------------------------------------------------ SOLUTION: Clover's own idea: the call comes at sunrise, so she will get up early and wait quietly
    S("meadow", CH("meadow", 900, 160, 0, stage=[CL(760, 940)]), "I know! The call comes when the sun comes up. Tomorrow, I will get up very early, and wait by the fence, very quietly!", who="clover", beat="solution", tag="Clover's idea: get up early and wait",
      actors=[CL(760, 940)], hide=["milo", "mama"], props=[BULB(1050, 690)],
      fx=[("face", 0.02, "clover", "wow"), ("show", "w:know!", "bulb"), UPLOOK("w:sun", -14), ("face", "w:Tomorrow,", "clover", "happy"), ("lookat", "w:early,", "clover", 0), ("nod", "w:wait", "clover"), ("hop", "w:quietly!", "clover")],
      words=[("w:sun", "THE SUN!", .74, .24, .6, "sun"), ("w:early,", "UP EARLY!", .74, .36, .6, "pill"), ("w:quietly!", "WAIT QUIETLY", .74, .48, .5, "sun")]),
    S("fencepost_early", WIDE, "The next morning, the sky is still pink. Clover tiptoes to the tall fence post, and waits.", trans="iris", beat="solution", tag="early: Clover waits by the fence post",
      cam2=(1000, 660, 1600), actors=[CL(300), MI(500, 640)], hide=["milo"],
      fx=[("face", 0.02, "clover", "happy"), TROT(0.4, 460, 4.4), UPLOOK("w:pink.", -12), ("lookat", "w:waits.", "clover", 0)],
      words=[("w:morning,", "THE NEXT MORNING", .5, .24, .48, "pill"), ("w:pink.", "STILL PINK!", .5, .36, .56, "sun")]),
    S("fencepost_early", (980, 700, 1300), "Can you sit very, very still, like Clover? Quiet as a mouse. Very still!", q=True, beat="solution", tag="copy me: sit very still", pause=3.0,
      cam2=(980, 700, 1600), actors=POST,
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:still,", "clover"), ("fly", "w:mouse.", "milo", 520, 700, 1.2), ("lookat", "wait:1.0", "clover", -8)],
      words=[("w:still,", "VERY STILL!", .62, .24, .6, "sun"), ("wait:0.4", "YOUR TURN!", .62, .37, .62, "pill")]),
    S("fencepost", WIDE, "Then the sun comes up, over the hill. And up hops somebody, onto the fence post!", trans="cut", beat="solution", tag="sunrise: somebody hops up",
      cam2=(1200, 600, 1800), actors=POST, hide=["milo"], props=[RS(hidden=True)],
      fx=[("face", 0.02, "clover", "happy"), UPLOOK("w:sun", -14), ("face", "w:hops", "clover", "wow")] + UPRISE("w:hops") + RBLINK("w:post!"),
      words=[("w:sun", "THE SUN!", .38, .24, .6, "sun"), ("w:hops", "WHO IS IT?", .38, .36, .56, "pill")]),
    S("fencepost", (1380, 440, 1000), "He stretches up tall, opens his beak, and... Cock-a-doodle-doo!", beat="solution", tag="the rooster calls",
      cam2=(1380, 450, 900), actors=[], props=[RS(), CW("cw", 1530, 320, .8)],
      fx=CROW("w:Cock-a-doodle-doo!", hold=1.6) + CALL("w:Cock-a-doodle-doo!") + FLUFF("w:stretches", 3) + RBLINK("w:opens"),
      words=[("w:Cock-a-doodle-doo!", "COCK-A-DOODLE-DOO!", .7, .74, .46, "sun")]),
    S("fencepost", (1300, 430, 1500), "Who wakes up the farm? A rooster, or a duck?", q=True, beat="solution", tag="question: rooster or duck", pause=3.2,
      cam2=(1300, 430, 1840), actors=[], props=[RS()],
      fx=[("face", 0.02, "clover", "wow"), ("signs", "w:rooster,", ["ROOSTER", "DUCK"], 0, "wait:1.8")] + RBLINK("wait:0.6") + FLUFF("wait:1.0", 3)),
    S("fencepost", CH("fencepost", stage=POST), "It's a rooster! Good morning, rooster! It was you, every morning!", who="clover", beat="solution", tag="Clover: good morning, rooster",
      actors=POST, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), UPLOOK("w:rooster!:1", -16), ("hop", "w:morning,", "clover"), ("nod", "w:you,", "clover")],
      words=[("w:rooster!:1", "A ROOSTER!", .72, .24, .62, "sun"), ("w:you,", "IT WAS YOU!", .72, .38, .58, "pill")]),
    S("fencepost", (1380, 460, 1000), "The rooster nods. He has a big, red comb, and long, shiny tail feathers. What a fine rooster!", beat="solution", tag="the rooster: comb and tail",
      cam2=(1380, 470, 900), actors=[], props=[RS()],
      fx=PECK("w:nods.", 1) + FLUFF("w:tail", 5) + RBLINK("w:fine") + RHOP("w:rooster!"),
      words=[("w:comb,", "A RED COMB!", .76, .66, .52, "sun"), ("w:tail", "LONG TAIL!", .3, .74, .52, "pill")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "A rooster is a grown-up boy chicken. He has a big, red comb, and long tail feathers!", beat="fact", tag="fact: a rooster is a boy chicken",
      cam2=(960, 550, 1440), props=[prop("rf", A.rooster, 900, 900, 1.15)],
      fx=FLUFF("w:rooster", "rf", 5) + RBLINK("w:chicken.", "rf") + PECK("w:comb,", "rf", 1) + FLUFF("w:tail", "rf", 3),
      words=[("w:boy", "A BOY CHICKEN", .74, .3, .44, "sun"), ("w:comb,", "RED COMB", .78, .44, .44, "pill"), ("w:tail", "LONG TAIL", .78, .58, .44, "pill")]),
    S("paper_blue", (960, 600, 1300), "Is a rooster a boy chicken, or a girl chicken?", q=True, beat="fact", tag="question: boy or girl", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("rf", A.rooster, 960, 900, .9)],
      fx=[("signs", "w:boy", ["BOY", "GIRL"], 0, "wait:1.8")] + RBLINK(0.6, "rf") + FLUFF("wait:1.0", "rf", 3)),
    S("paper", (960, 540, 1560), "Roosters crow every morning. And they often start crowing before the sun comes up!", beat="fact", tag="fact: roosters crow every morning",
      cam2=(960, 550, 1440), props=[prop("rc", A.rooster, 640, 900, 1.0), prop("sr", A.sunrise, 1380, 880, .9), prop("cl", A.crowlines, 860, 520, 1.0, True)],
      fx=CROW("w:crow", "rc", 1.4) + CALL("w:crow", "cl") + [("to", "w:before", "#{p}sr-rays", {"rotation": 12, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the sun's rays wiggle")]
         + CROW("w:up!", "rc", 1.0) + CALL("w:up!", "cl"),
      words=[("w:morning.", "EVERY MORNING", .7, .3, .44, "sun"), ("w:before", "BEFORE THE SUN!", .7, .44, .42, "pill")]),
    S("paper", (960, 600, 1300), "When do roosters crow? Every morning, or only at bedtime?", q=True, beat="fact", tag="question: morning or bedtime", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("sr", A.sunrise, 700, 860, .7), prop("mn", A.moonstar, 1260, 700, .8)],
      fx=[("signs", "w:morning,", ["MORNING", "BEDTIME"], 0, "wait:1.8"), ("to", 0.1, "#{p}sr-rays", {"rotation": 10, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the sun's rays wiggle")]),
    S("paper_pink", (960, 540, 1560), "Hens lay eggs. But roosters do not lay eggs!", beat="fact", tag="fact: hens lay eggs, roosters do not",
      cam2=(960, 550, 1440), props=[prop("hn", lambda q: A30.hen(q), 480, 800, .9), prop("eg", A30.eggs, 820, 800, .7), prop("rp", A.rooster, 1360, 900, .9), prop("x", A30.cross, 1360, 760, 1.0, True)],
      fx=[("to", "w:eggs.", "#{p}eg", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the eggs pulse"),
          ("to", "w:Hens", "#{p}hn-neck", {"rotation": 10, "svgOrigin": "70 -240", "duration": .25, "yoyo": True, "repeat": 3}, "the hen nods"),
          ("show", "w:not", "x")] + RBLINK("w:roosters", "rp"),
      words=[("w:eggs.", "HENS: EGGS!", .3, .3, .46, "sun"), ("w:not", "NO EGGS", .72, .3, .46, "pill")]),
    S("paper_pink", (960, 600, 1300), "Who lays eggs? A hen, or a rooster?", q=True, beat="fact", tag="question: hen or rooster", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("hn", lambda q: A30.hen(q), 600, 880, .75), prop("rp", A.rooster, 1320, 920, .75)],
      fx=[("signs", "w:hen,", ["HEN", "ROOSTER"], 0, "wait:1.8")] + RBLINK("wait:0.6", "rp") + FLUFF("wait:1.2", "rp", 3)),
    # ------------------------------------------------------------ WARM ENDING: friends at sunrise; the rhyme and the tune
    S("fencepost", WIDE, "Now Clover and the rooster are friends. Every morning, the rooster calls, and Clover hops!", trans="cut", beat="ending", tag="friends every morning",
      cam2=(1100, 600, 1700), actors=MEET, props=[RS()],
      fx=[("face", 0.02, "clover", "happy"), ("fly", 0.3, "milo", 520, 600, 1.6), ("hop", "w:friends.", "clover")] + CROW("w:calls,", hold=1.0) + [("hop", "w:hops!", "clover")],
      words=[("w:friends.", "FRIENDS!", .36, .24, .66, "sun"), ("w:calls,", "GOOD MORNING!", .36, .37, .54, "pill")]),
    S("fencepost", CH("fencepost", stage=MEET), "Hooray! Getting up early, and waiting quietly, was the best way!", who="clover", beat="ending", tag="Clover: the best way",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Hooray!", "clover"), ("nod", "w:early,", "clover"), ("hop", "w:best", "clover")],
      words=[("w:Hooray!", "HOORAY!", .72, .24, .8, "sun"), ("w:best", "THE BEST WAY!", .72, .4, .56, "pill")]),
    S("fencepost", CH("fencepost", 900, 160, 0, stage=MEET), RHYME, who="clover", beat="ending", tag="the rooster rhyme",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "clover", "happy"), ("nod", "w:Cock-a-doodle,", "clover"), ("hop", "w:blue!", "clover"), ("nod", "w:calls,", "clover"), ("nod", "w:you!", "clover"), ("hop", "w:new!", "clover")],
      words=[("w:sun", "THE SUN IS UP!", .74, .24, .5, "sun"), ("w:calls,", "GOOD MORNING!", .74, .38, .5, "pill"), ("w:new!", "WAKE UP!", .74, .52, .6, "sun")]),
    S("fencepost", (1000, 600, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the rooster tune", cam2=(1060, 620, 1560),
      actors=[CL(860), MI(500, 780)], props=[RS()],
      fx=[("face", 0.02, "clover", "happy"), ("fly", TB(1), "milo", 600, 760, 2.4), ("hop", TB(4), "clover"), ("fly", TB(7.5), "milo", 440, 790, 2.2),
          ("hop", TB(10), "clover"), ("fly", TB(11), "milo", 540, 770, 1.6), ("hop", TB(14), "clover")]
         + CROW(TB(0), hold=1.0) + FLUFF(TB(3), "ro", 5) + RHOP(TB(6)) + CROW(TB(8), hold=1.0) + RBLINK(TB(11)) + RHOP(TB(13))
         + [("word", TB(0), "COCK-A-DOODLE-DOO!", {"x": 740, "y": 400, "size": 50, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "GOOD MORNING!", {"x": 760, "y": 400, "size": 56, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "WAKE UP!", {"x": 760, "y": 400, "size": 60, "cls": "pill", "hold": 1.9})]),
    S("fencepost", MC("fencepost", 820, stage=MEET), "Clover, you got up early, and waited so quietly. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=MEET, hide=["clover"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:early,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .72, .3, .7, "sun")]),
    S("fencepost", (1240, 440, 1400), "Do you remember? How did Clover find the rooster? Waiting quietly, or running around?", q=True, beat="ending", tag="question: waiting or running", pause=3.2,
      cam2=(1240, 440, 1720), actors=[], props=[RS()],
      fx=[("signs", "w:Waiting", ["WAITING", "RUNNING"], 0, "wait:1.8")] + RHOP("wait:1.0") + RBLINK("wait:0.4") + FLUFF("wait:1.4", "ro", 3)),
    S("paper_blue", (960, 600, 1300), "And what is a rooster? A boy chicken, or a boy duck?", q=True, beat="ending", tag="question: chicken or duck", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("rf", A.rooster, 960, 900, .9)],
      fx=[("signs", "w:chicken,", ["CHICKEN", "DUCK"], 0, "wait:1.8")] + RBLINK(0.4, "rf") + FLUFF("wait:1.0", "rf", 3)),
    S("farm_dawn", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 640, 1700),
      actors=[CL(520), MI(900, 720)], props=[RS(1640, 900, .55, pid="rb")],
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:sun", "milo")] + CROW("w:calls,", "rb", 1.0) + [("nod", "w:you!", "clover")] + RHOP("w:Wake", "rb") + [("hop", "w:new!", "clover")],
      words=[("w:sun", "THE SUN IS UP!", .7, .2, .5, "sun"), ("w:calls,", "GOOD MORNING!", .7, .29, .46, "pill"), ("w:new!", "WAKE UP!", .7, .38, .54, "sun")]),
    S("farm_dawn", (1000, 660, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(940, 660, 1500),
      actors=[CL(520), MI(900, 720)], props=[RS(1640, 900, .55, pid="rb")],
      fx=[("face", 0.02, "clover", "happy"), ("hop", 0.6, "clover"), ("fly", 1.0, "milo", 760, 640, 1.8), ("hop", 3.2, "clover")] + CROW(0.3, "rb", 1.0) + RBLINK(2.4, "rb"),
      words=[(TB(3), "FRIENDS!", .7, .24, .8, "sun")]),
    S("farm_dawn", (1000, 660, 1600), "What a happy morning, with a new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 660, 1800), actors=[CL(520), MI(900, 720)], props=[RS(1640, 900, .55, pid="rb")],
      fx=[("face", 0.02, "clover", "happy"), ("face", "w:happy", "milo", "happy"), ("hop", "w:See", "clover"), ("face", "w:new", "milo", "wow")] + RBLINK("w:adventure,", "rb") + FLUFF("w:friend!", "rb", 3),
      words=[("w:friend!", "A NEW FRIEND!", .7, .22, .5, "sun"), ("w:See", "SEE YOU SOON!", .7, .32, .46, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MC("zoo_eve", w=760), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)], cam2=MC("zoo_eve", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep55:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s["hide"]))[1]["cam2"]      # the wider end keeps her feet above the band too

# thumbnail (thumb.py): the promise's answer picture: the rooster calling on his fence post with the sun rising behind; 2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep55": {"place": "fencepost", "cam": (1120, 470, 1100),
                "actors": [],
                "props": [(A.rooster, FP[0], FP[1], 1.0)],
                "words": [("SO EARLY!", 460, 230, 160, "sun", -4)]},      # first version: the words on the tail, Clover cut by the frame bottom
}
