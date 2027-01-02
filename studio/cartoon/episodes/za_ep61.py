"""za_ep61 - Milo's Zoo Adventures: "Who Lives in a Hole in the Big Cactus?" (cartoon adventure, the 3D music-and-sync process: "beat").
Desert week: Sandy the baby camel, Milo the bluebird and an elf owl (a new drawing, no voice: it blinks, peeks, hops out, flies after a moth and
comes back). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).

The story: two little yellow eyes blink out of a round hole high in the tall cactus by Sandy's camp (the hook, on frame one), and Sandy wants
to meet whoever lives there (goal). SO she stretches her long neck up: obstacle 1 (too high): the hole is far above her nose. SO Milo flies
up, BUT the eyes close: obstacle 2 (too dark): the hole is dark inside and he sees nothing. Then a beetle scurries by the roots: obstacle 3
(the wrong idea): it has tiny black eyes, not big yellow ones, and it is gone into the sand. Low moment in the midday heat: "maybe the yellow
eyes don't want a friend" (a little sad, never crying; Milo lands close). Sandy wants a nap in the heat; Milo remembers the eyes looked
sleepy too; Sandy's idea: come back when it is cool, and wait quietly. At sunset the eyes open, a round head peeks out and a tiny elf owl
hops out. Facts as it happens; at night it flies after a moth. Sandy SAYS the rhyme, the tune on instruments. The owl comes back to its hole;
callback to the morning's blinking eyes. Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased in
fear (the owl flies after a moth out of the picture; nothing is caught on screen).

FACTS, read at the source on Dec 16 2026, about 8:05 PM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; six of seven loaded, three as the reader's stored copies; the NPS Saguaro page on the UNT web
archive came back empty and was not used):
 [ASDM] Arizona-Sonora Desert Museum, Animal Fact Sheet: Elf Owl (desertmuseum.org/kids/oz/long-fact-sheets/elf owl.php; live):
        "Elf owls are about the size of a sparrow, 5 inches tall."; "Elf owls nest in natural tree cavities and abandoned woodpecker holes
        that can be found in giant cacti"; "They feed primarily on invertebrates such as moths, crickets, scorpions, centipedes and beetles.";
        "Elf Owls do not have "ear tufts" or feathers on the top of their rounded heads."; "Their eyes are pale yellow and are highlighted by
        thin white "eyebrows"."; "Their feathers are grayish brown in color."
 [AAB]  Cornell Lab, All About Birds, Elf Owl life history (allaboutbirds.org/guide/Elf_Owl/lifehistory; live): "Nests are set in old
        woodpecker holes in trees or giant cactus"; "Elf Owls roost quietly in cavities during the day and are active at night."
 [AUD]  Audubon Guide to North American Birds, Elf Owl (audubon.org/field-guide/bird/elf-owl; stored copy Dec 3 2026): "Elf Owl is the
        smallest owl in the world."; "this tiny owl, which is no bigger than a sparrow."; "Nest site is almost always in old woodpecker hole
        in tree or giant cactus"; "Hunts only at dusk and at night."; "In summer, feeds heavily on moths, beetles, and crickets"
 [BN]   Audubon / BirdNote, Meet the Tiniest Owl in the World (audubon.org/magazine/meet-tiniest-owl-world; stored copy Nov 28 2026): "the
        smallest species of owl in the world."; "In desert habitats, they often nest in woodpecker holes in tall saguaro cactus."; "Flying out
        from its tree cavity at dusk, the Elf Owl hunts beetles, crickets, and spiders"
 [ADW]  Animal Diversity Web, Micrathene whitneyi (animaldiversity.org/accounts/Micrathene_whitneyi; live): "Elf owls are the smallest owls in
        the world"; "Elf owls nest in old woodpecker holes in columnar cacti, such as the saguaro"; "Elf owls are nocturnal; most of their
        activity occurs at dusk and before dawn."; "Elf owls primarily eat insects — especially moths, beetles, and crickets"; "They can catch
        insects in flight, capturing them with their feet or beak."; "yellow irises, conspicuous white eyebrow marks"
 [TPWD] Texas Parks and Wildlife, Elf Owl (tpwd.texas.gov/huntwild/wild/species/elfowl; stored copy Oct 20 2026): "lack of ear tufts";
        "a vertically-striped, buff-colored breast" (the drawing).
 Said as facts: one of the smallest owls in the whole world [AUD, BN, ADW: "the smallest"; said as "one of the smallest" as the task asks];
 about as big as a sparrow [ASDM, AUD]; no feather tufts on top, a round head [ASDM, TPWD]; pale yellow eyes and white eyebrows [ASDM, ADW];
 its home is an old woodpecker hole in the tall cactus [AAB, AUD, BN, ADW, ASDM]; it rests quietly in the hole in the day and comes out in
 the evening [AAB, BN, ADW, AUD]; it eats bugs like moths, beetles and crickets [ADW, AUD, ASDM]; it can catch them as they fly [ADW].
 NOT said as facts (the story's): that the owl was shy or blinked at Sandy on purpose, that it comes back to the hole that same night, that the
 woodpecker made this hole "long ago" (said only as "an old woodpecker hole"), migration (read, left out), anything about the beetle.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep07                # registers kit.PT["camel"] (read only)
import art_za_ep23                # sandflat
import art_za_ep27                # hotdunes, cactusspot, dusk
import art_za_ep61 as A           # the elf owl, the saguaro with its hole, the beetle, the moth
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

DES = {"hotdunes", "sandflat", "cactusspot", "dusk", "night"}
GND = 935


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Sandy's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep56's helper)."""
    if place not in DES or "sandy" in (kw.get("hide") or ()): return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    fys = [a[3] for a in acts if a[0] == "sandy"]
    if not fys: return cam, kw
    fy = max(fys)

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep60's helper). Feet above the caption band first."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep61", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "sandy": {"voice": "af_sarah", "speed": .82, "pitch": 3, "formant": 1.1, "gain": .88}},
      "title": "Who Lives in a Hole in the Big Cactus?", "thumb_text": "PEEKABOO!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who lives in a hole in the big cactus? Two little yellow eyes blink out of a round hole high in the tall cactus by Sandy's "
                      "camp, and Sandy the baby camel wants to meet whoever lives there. But the hole is much too high, it turns dark when "
                      "Milo flies close, and the little beetle by the roots is not the one! A sleepy afternoon gives Sandy and Milo an idea. "
                      "A gentle desert story for ages 2-6 about waiting quietly, with a little tune and a quiz at the end.\n"
                      "Kids see that the elf owl is one of the smallest owls in the world, about as big as a sparrow, that it lives in an old "
                      "woodpecker hole in the tall saguaro cactus, that it rests quietly in the day and comes out in the evening, that it has "
                      "pale yellow eyes, white eyebrows and no feather tufts, and that it eats bugs like moths, beetles and crickets.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nArizona-Sonora Desert Museum (elf owl fact sheet); Cornell Lab of Ornithology, All About "
                      "Birds (elf owl); Audubon Guide to North American Birds (elf owl); Audubon and BirdNote (Meet the Tiniest Owl in the "
                      "World); Animal Diversity Web, University of Michigan (elf owl); Texas Parks and Wildlife (elf owl)."),
      "tags": ["elf owl", "elf owl for kids", "owl for kids", "owl cartoon", "smallest owl", "saguaro cactus", "desert animals for kids",
               "nocturnal animals for kids", "baby camel", "camel cartoon", "animal stories for kids", "kids adventure cartoon",
               "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

SA = lambda x, y=GND, s=.54, f=False: ("sandy", "calf", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
STAGES = {
    "cactusspot": [SA(700), MI(1000, 520)],
    "sandflat": [SA(300), MI(640, 520)],
    "hotdunes": [SA(600), MI(1100, 440)],
    "dusk": [SA(700), MI(1000, 540)],
    "night": [SA(700), MI(1000, 540)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
SC = lambda place, w=860, dx=-60, dy=10, stage=None: C(place, "sandy", "head", w, dx, dy, stage=stage)        # Sandy's face on the right, room for words on the left
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo
LOOK = lambda at, a, who="sandy": ("lookat", at, who, a)

# ---------------------------------------------------------------- the cactus with its hole, the owl, the beetle, the moth
CX = 1350                                   # the big cactus's foot
HX, HY = CX + A.HOLE[0], GND + A.HOLE[1]    # the hole (1350, 335)
CAC = lambda x=CX: prop("cg", A.saghole, x, GND, 1.0)
OWL = lambda x=HX, y=HY + 44, s=.42, sleepy=False, h=False: prop("ow", A.elfowl_sleepy if sleepy else A.elfowl, x, y, s, h)
BUG = lambda x=1560, y=GND - 6, s=.6: prop("bg", A.beetle, x, y, s)
MOTH = lambda x, y, s=.5: prop("mo", A.moth, x, y, s)
HOLECAM = (HX, HY + 10, 640)                # the hole, close
OWLCAM = (HX, HY - 40, 700)                 # the owl on the hole's lip, close

EYES_ON = lambda at=0.02: ("fromto", at, "#{p}cg-eyes", {"opacity": 0}, {"opacity": 1, "duration": .3}, "two little yellow eyes in the hole")
def BLINK(at, n=2, who="cg-lids"): return ("to", at, "#{p}%s" % who, {"opacity": 1, "duration": .08, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3}, "the eyes blink")
SHUT = lambda at: ("to", at, "#{p}cg-lids", {"opacity": 1, "duration": .25}, "the eyes close: the hole is dark")
PEEK = lambda at: [("to", at, "#{p}cg-peek", {"opacity": 1, "duration": .2}, ""), ("to", at, "#{p}cg-peek", {"y": -36, "duration": .9, "ease": "back.out(1.6)"}, "a little round head peeks out")]
NOEYES = ("fromto", 0.02, "#{p}cg-eyes", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def OBLINK(at, n=2): return BLINK(at, n, "ow-lids")
def OPEN_EYES(at): return ("to", at, "#{p}ow-lids", {"opacity": 0, "duration": .3}, "the owl opens its eyes")
def BOB(at, n=3): return ("to", at, "#{p}ow-in", {"y": -14, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the little owl bobs")
def TILT(at, a=12): return ("to", at, "#{p}ow-head", {"rotation": a, "svgOrigin": "0 -300", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": .6}, "the owl tilts its head")
def OFLAP(at, d, who="ow"):
    n = max(1, int(d / .16)) | 1
    return [("to", at, "#{p}%s-wl" % who, {"rotation": 70, "svgOrigin": "-70 -240", "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the owl flaps"),
            ("to", at, "#{p}%s-wr" % who, {"rotation": -70, "svgOrigin": "70 -240", "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def GO(at, dx, dy, d, who="ow", ease="sine.inOut", what="the owl flies"):
    return [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)]
def MFLAP(at, d, who="mo"):
    n = max(1, int(d / .12)) | 1
    return [("to", at, "#{p}%s-wl,#{p}%s-wr" % (who, who), {"scaleX": .3, "svgOrigin": "0 0", "duration": .12, "yoyo": True, "repeat": n}, "the moth flutters")]
def MZIG(at, dx, d, amp=50, who="mo"):
    n = max(1, int(d / .5)) | 1
    return [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "the moth flutters along"),
            ("to", at, "#{p}%s" % who, {"y": -amp, "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
SCURRY = lambda at, dx, d: [("to", at, "#{p}bg_w", {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "the beetle scurries"),
                            ("to", at, "#{p}bg-in", {"y": -6, "duration": .1, "yoyo": True, "repeat": int(d / .1) | 1}, "")]
DIG = lambda at: [("to", at, "#{p}bg-in", {"y": 30, "scaleY": .3, "transformOrigin": "50% 100%", "opacity": 0, "duration": .8, "ease": "power1.in"}, "the beetle digs into the sand")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: C E G | D B G | F A C | E G C), the pattern of za_ep56 / za_ep60, checked again here by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 C5:1 E5:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # little owl, so small and round, in a cactus high off the ground (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 F4:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # sleep all day, then out at night, yellow eyes so big and bright (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Little owl, so small and round, in a cactus, high above the ground! Sleep all day, then out at night, with yellow eyes so big and bright!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Where does the elf owl live? In a hole in the cactus, or under a rock?", "right": "CACTUS", "wrong": ["ROCK"],
     "rev": ("In an old woodpecker hole, high in the cactus!", "THE HOLE!")},
    {"q": "When does the elf owl come out? In the evening, or at lunch time?", "right": "EVENING", "wrong": ["LUNCH"],
     "rev": ("When the evening comes, and the sand is cool.", "EVENING!")},
    {"q": "What does the elf owl eat? Bugs, or leaves?", "right": "BUGS", "wrong": ["LEAVES"],
     "rev": ("Bugs, like moths, beetles and crickets!", "BUGS!")},
    {"q": "How big is an elf owl? As big as a sparrow, or as big as a camel?", "right": "SPARROW", "wrong": ["CAMEL"],
     "rev": ("As big as a sparrow. Teeny tiny!", "TINY!")},
    {"q": "What colour are the elf owl's eyes? Yellow, or blue?", "right": "YELLOW", "wrong": ["BLUE"],
     "rev": ("Pale yellow, with white eyebrows!", "YELLOW!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

AT = [SA(700), MI(1000, 520)]                 # by the cactus in the morning
UP = [SA(820), MI(1000, 520)]                 # Sandy right under the hole
HI = [SA(820), MI(1120, 430)]                 # Milo up by the hole
CAMP = [SA(700), MI(1180, 440)]
NAP = [SA(700), ("milo", "milo", 1150, GND, .5)]          # Milo standing on the sand beside her
EVE = [SA(640), MI(1060, 600)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: two yellow eyes blink in a hole high in the cactus
    S("cactusspot", (HX - 40, HY + 40, 900), "Who lives in a hole in the big cactus? Look, Sandy! Two little yellow eyes, blinking at us from way up high!", q=True, beat="hook", tag="hook: eyes in the cactus hole",
      cam2=(HX, HY + 20, 660), actors=AT, hide=["sandy", "milo"], props=[CAC()],
      fx=[EYES_ON(), BLINK("w:blinking", 2), BLINK("w:high!", 1)],
      words=[("w:yellow", "YELLOW EYES!", .3, .3, .66, "sun"), ("w:high!", "WAY UP HIGH", .3, .44, .6, "pill")]),
    S("cactusspot", SC("cactusspot", stage=AT), "Yellow eyes, in a cactus? Hello up there! I want to meet you, whoever you are.", who="sandy", beat="hook", tag="Sandy: I want to meet you",
      actors=AT, hide=["milo"], props=[CAC()], fx=[EYES_ON(), ("face", 0.02, "sandy", "wow"), LOOK(0.3, -18), ("face", "w:want", "sandy", "happy"), ("nod", "w:meet", "sandy")],
      words=[("w:Hello", "HELLO!", .26, .3, .8, "sun"), ("w:meet", "MEET YOU!", .26, .46, .66, "pill")]),
    S("cactusspot", MB("cactusspot", 820, stage=AT), "I'm Milo the bluebird, and Sandy the baby camel is my friend. Whoever lives up there has a home right in the cactus!", beat="hook", tag="hook: Milo",
      cam2=(MB("cactusspot", 820, stage=AT)[0], MB("cactusspot", 820, stage=AT)[1], 720), actors=AT, hide=["sandy"], props=[CAC()],
      fx=[EYES_ON(), ("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("hop", "w:home", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .8, "sun"), ("w:home", "A CACTUS HOME?", .3, .46, .55, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: too high: even a long neck does not reach
    S("cactusspot", WIDE, "So Sandy walks right up to the big cactus, and stretches her long neck up, and up, and up.", trans="iris", beat="goal", tag="Sandy stretches her neck",
      cam2=(1040, 540, 1760), actors=[SA(420), MI(1000, 520)], props=[CAC()],
      fx=[EYES_ON(), ("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 400, 3.2), ("fly", 0.4, "milo", 1000, 470, 3.0), LOOK("w:stretches", -16), LOOK("w:and:2", -26), LOOK("w:and:3", -32)],
      words=[("w:neck", "UP, UP, UP!", .3, .3, .66, "sun")]),
    S("cactusspot", (1180, 500, 1100), "But the hole is high above her nose. Even a camel's long neck cannot reach that far.", beat="obstacle1", tag="too high: the hole above her nose",
      cam2=(1190, 490, 1040), actors=UP, hide=["milo"], props=[CAC()],
      fx=[EYES_ON(), LOOK(0.02, -32), ("face", 0.02, "sandy", "wow"), BLINK("w:hole", 1), ("to", "w:cannot", "#{p}sandy", {"y": -16, "duration": .25, "yoyo": True, "repeat": 3}, "Sandy stands on tiptoe")],
      words=[("w:high", "TOO HIGH!", .3, .3, .7, "pill")]),
    S("cactusspot", SC("cactusspot", stage=UP), "It's much too high for me! Milo, you have wings. Please fly up and take a look.", who="sandy", beat="obstacle1", tag="Sandy: you have wings",
      actors=UP, hide=["milo"], props=[CAC()], fx=[EYES_ON(), LOOK(0.02, -12), ("face", 0.02, "sandy", "sad"), ("face", "w:Milo,", "sandy", "happy"), ("nod", "w:wings.", "sandy")],
      words=[("w:wings.", "WINGS!", .26, .3, .8, "sun")]),
    S("cactusspot", MB("cactusspot", 780, stage=UP), "Up I go! I'll say hello very nicely.", beat="obstacle1", tag="Milo: up I go",
      actors=UP, hide=["sandy"], props=[CAC()], fx=[EYES_ON(), ("face", 0.02, "milo", "happy"), ("hop", "w:Up", "milo"), ("fly", "w:nicely.", "milo", 1080, 420, 1.2)],
      words=[("w:Up", "UP I GO!", .3, .3, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: too dark: the eyes close and the hole is dark inside
    S("cactusspot", (HX - 120, HY + 80, 1000), "Milo flutters up to the round hole. But as he comes close, the yellow eyes close too.", beat="obstacle2", tag="the eyes close",
      cam2=(HX - 100, HY + 60, 860), actors=[SA(820), MI(1000, 600)], hide=["sandy"], props=[CAC()],
      fx=[EYES_ON(), ("fly", 0.1, "milo", 1120, 430, 3.0), ("face", 0.02, "milo", "happy"), SHUT("w:close:2"), ("face", "w:close:2", "milo", "wow")],
      words=[("w:close:2", "CLOSED!", .84, .62, .7, "pill")]),
    S("cactusspot", (HX - 130, HY + 10, 640), "Now the hole is dark, dark, dark. Milo peeks inside, and sees nothing at all.", beat="obstacle2", tag="dark inside",
      cam2=(HX - 120, HY + 10, 560), actors=HI, hide=["sandy"], props=[CAC()],
      fx=[NOEYES, ("to", "w:peeks", "#{p}milo", {"x": 30, "duration": .6, "yoyo": True, "repeat": 1, "repeatDelay": 1.0}, "Milo leans in to peek"), ("face", "w:nothing", "milo", "sad")],
      words=[("w:dark,:1", "DARK!", .78, .3, .55, "pill"), ("w:nothing", "NOTHING?", .78, .44, .5, "sun")]),
    S("cactusspot", MB("cactusspot", 760, stage=HI), "Hello? It's all dark in there. I can't see who it is!", beat="obstacle2", tag="Milo: all dark in there",
      actors=HI, hide=["sandy"], props=[CAC()], fx=[NOEYES, ("face", 0.02, "milo", "wow"), ("hop", "w:Hello?", "milo"), ("face", "w:can't", "milo", "sad")],
      words=[("w:dark", "ALL DARK", .3, .3, .66, "pill")]),
    S("cactusspot", SC("cactusspot", stage=UP), "The eyes closed when you came near. Maybe they belong to someone shy.", who="sandy", beat="obstacle2", tag="Sandy: someone shy",
      actors=UP, hide=["milo"], props=[CAC()], fx=[NOEYES, LOOK(0.02, -14), ("face", 0.02, "sandy", "wow"), LOOK("w:Maybe", -4)],
      words=[("w:shy.", "SHY?", .26, .3, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: the wrong idea: the beetle by the roots
    S("cactusspot", (1180, 790, 1100), "Then something moves, down by the cactus roots. A little beetle, scurrying over the sand!", beat="obstacle3", tag="a beetle by the roots",
      cam2=(1200, 800, 980), actors=UP, hide=["milo"], props=[CAC(), BUG(1620)],
      fx=[NOEYES, *SCURRY(0.3, -260, 3.6), LOOK("w:moves,", 10), ("face", "w:beetle,", "sandy", "wow")],
      words=[("w:beetle,", "A BEETLE!", .78, .3, .66, "sun")]),
    S("cactusspot", SC("cactusspot", 820, stage=UP), "Was it you, little beetle? Do you live way up in that hole?", who="sandy", beat="obstacle3", tag="Sandy: was it you?",
      actors=UP, hide=["milo"], props=[CAC(), BUG(1360)], fx=[NOEYES, LOOK(0.02, 18), ("face", 0.02, "sandy", "happy"), LOOK("w:way", -16), LOOK("w:hole?", 18)],
      words=[("w:you,", "IS IT YOU?", .26, .3, .62, "pill")]),
    S("cactusspot", (1360, 860, 640), "But the beetle has tiny black eyes, not big yellow ones. And off it goes, digging into the sand.", beat="obstacle3", tag="tiny black eyes: not the one",
      cam2=(1360, 866, 560), actors=UP, hide=["sandy", "milo"], props=[CAC(), BUG(1360)],
      fx=[NOEYES, ("to", "w:tiny", "#{p}bg-in", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the beetle's tiny eyes"), *SCURRY("w:off", 80, .8), *DIG("w:digging")],
      words=[("w:black", "TINY BLACK EYES", .5, .26, .5, "pill")]),
    S("cactusspot", MB("cactusspot", 760, stage=[SA(820), MI(960, 620)]), "That wasn't our friend. Our friend has big, round, yellow eyes.", beat="obstacle3", tag="Milo: not our friend",
      actors=[SA(820), MI(960, 620)], hide=["sandy"], props=[CAC()], fx=[NOEYES, ("face", 0.02, "milo", "sad"), ("hop", "w:big,", "milo")],
      words=[("w:yellow", "BIG YELLOW EYES", .3, .3, .55, "sun")]),
    # ------------------------------------------------------------ LOW MOMENT: the midday heat; a little sad (nobody cries; Milo comes close)
    S("sandflat", WIDE, "Now the sun is high and hot. Sandy walks slowly back across the sand, and her head hangs low.", trans="iris", beat="low", tag="Sandy walks back in the heat",
      cam2=(900, 560, 1700), actors=[SA(200), MI(700, 460)],
      fx=[("face", 0.02, "sandy", "sad"), ("walk", 0.2, "sandy", 520, 5.0), ("fly", 0.3, "milo", 1120, 480, 4.6), LOOK("w:low.", 16)],
      words=[("w:hot.", "SO HOT!", .3, .3, .7, "sun")]),
    S("hotdunes", SC("hotdunes", stage=CAMP), "Too high to reach, too dark to see, and not the beetle. Maybe the yellow eyes don't want a friend at all.", who="sandy", beat="low", tag="Sandy: maybe not",
      trans="cut", actors=CAMP, hide=["milo"], fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 12), LOOK("w:Maybe", 18)],
      words=[("w:high", "TOO HIGH", .26, .26, .5, "pill"), ("w:dark", "TOO DARK", .26, .36, .5, "pill"), ("w:beetle.", "NOT THE BEETLE", .26, .46, .5, "pill")]),
    S("hotdunes", (900, 640, 1300), "Milo flies down, and lands right beside her. I'm here, Sandy. We'll think of something together.", beat="low", tag="Milo comes close",
      cam2=(920, 650, 1200), actors=CAMP,
      fx=[("face", 0.02, "sandy", "sad"), LOOK(0.02, 16), ("fly", 0.2, "milo", 1150, GND, 2.4), ("face", "w:here,", "milo", "happy"), ("hop", "w:Sandy.", "milo"), LOOK("w:think", 4), ("hop", "w:something", "milo"), LOOK("w:together.", 0), ("face", "w:together.", "sandy", "happy")],
      words=[("w:together.", "TOGETHER", .72, .3, .66, "sun")]),
    S("hotdunes", SC("hotdunes", stage=NAP), "Thank you, Milo. It's so hot today. All I want is a nice long nap. Yawn!", who="sandy", beat="low", tag="Sandy: a nap",
      actors=NAP, hide=["milo"], fx=[("face", 0.02, "sandy", "happy"), ("face", "w:nap.", "sandy", "sleepy"), ("blinkslow", "w:Yawn!", "sandy", 2)],
      words=[("w:nap.", "NAP TIME?", .26, .3, .66, "pill")]),
    # ------------------------------------------------------------ SOLUTION: the eyes looked sleepy too: come back when it is cool, and wait quietly
    S("hotdunes", MB("hotdunes", 700, stage=NAP), "A nap! Sandy, the yellow eyes looked sleepy too. They blinked, and blinked, and then they closed.", beat="solution", tag="Milo: the eyes looked sleepy",
      actors=NAP, hide=["sandy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:nap!", "milo"), ("blinkslow", "w:blinked,", "milo", 2), ("hop", "w:closed.", "milo")],
      words=[("w:sleepy", "SLEEPY EYES!", .3, .3, .66, "sun")]),
    S("hotdunes", SC("hotdunes", stage=NAP), "Maybe they sleep in the hot day! So we'll go back when the sand is cool, and wait very, very quietly.", who="sandy", beat="solution", tag="Sandy's idea: come back when it is cool",
      actors=NAP, hide=["milo"], fx=[("face", 0.02, "sandy", "wow"), ("face", "w:sleep", "sandy", "happy"), ("nod", "w:cool,", "sandy"), ("nod", "w:quietly.", "sandy")],
      words=[("w:cool,", "WHEN IT'S COOL", .26, .3, .55, "sun"), ("w:quietly.", "SHHH...", .26, .44, .7, "pill")]),
    S("dusk", WIDE, "So when the sun sinks low, and the sand turns cool, Sandy and Milo tiptoe back to the big cactus.", trans="iris", beat="solution", tag="back at sunset",
      cam2=(1000, 540, 1760), actors=[SA(160), MI(500, 520)], props=[CAC()],
      fx=[NOEYES, ("face", 0.02, "sandy", "happy"), ("walk", 0.2, "sandy", 480, 5.2), ("fly", 0.3, "milo", 1000, 560, 4.8)],
      words=[("w:cool,", "COOL SAND", .3, .3, .62, "sun")]),
    S("dusk", (1020, 600, 1400), "They wait by the cactus, as quiet as the evening sand. Not one word. Not one stomp.", beat="solution", tag="waiting quietly",
      cam2=(1040, 590, 1300), actors=[SA(640), MI(1000, 690)], props=[CAC()],
      fx=[NOEYES, ("face", 0.02, "sandy", "happy"), LOOK(0.4, -14), ("to", "w:quiet", "#{p}sandy", {"y": "+=4", "duration": .9, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Sandy breathes slowly"), ("blinkslow", "w:stomp.", "sandy", 1)],
      words=[("w:quiet", "SO QUIET...", .68, .45, .62, "pill")]),
    S("dusk", HOLECAM, "Then, in the round hole, two yellow eyes open wide. And up pops a little round head!", beat="solution", tag="the eyes open: a head peeks out",
      cam2=(HX, HY + 10, 560), actors=EVE, hide=["sandy", "milo"], props=[CAC()],
      fx=[EYES_ON("w:yellow"), ("to", "w:pops", "#{p}cg-eyes", {"opacity": 0, "duration": .2}, ""), *PEEK("w:pops"), BLINK("w:head!", 1, "cg-pklids")],
      words=[("w:wide.", "WIDE AWAKE!", .26, .3, .55, "sun"), ("w:head!", "PEEKABOO!", .74, .3, .55, "pill")]),
    S("dusk", OWLCAM, "Out hops a tiny owl, no bigger than Milo! It is an elf owl.", beat="solution", tag="out hops an elf owl",
      cam2=(HX, HY - 30, 620), actors=EVE, hide=["sandy", "milo"], props=[CAC(), OWL(y=HY + 44)],
      fx=[("fromto", 0.02, "#{p}ow-in", {"y": 60, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .6, "ease": "back.out(1.6)"}, "the owl hops out onto the hole"), BOB("w:tiny", 2), TILT("w:elf")],
      words=[("w:elf", "ELF OWL!", .26, .3, .7, "sun")]),
    S("dusk", SC("dusk", stage=EVE), "An owl! A tiny, tiny owl, living in my cactus!", who="sandy", beat="solution", tag="Sandy: an owl!",
      actors=EVE, hide=["milo"], props=[CAC(), OWL()], fx=[LOOK(0.02, -22), ("face", 0.02, "sandy", "wow"), ("face", "w:tiny,:1", "sandy", "happy"), ("nod", "w:cactus!", "sandy")],
      words=[("w:owl!", "AN OWL!", .26, .3, .8, "sun")]),
    # ------------------------------------------------------------ the facts, as the owl sits on its hole
    S("dusk", OWLCAM, "The elf owl is one of the smallest owls in the whole world. It is only about as big as a sparrow.", beat="fact", tag="fact: one of the smallest owls",
      cam2=(HX, HY - 30, 620), actors=EVE, hide=["sandy", "milo"], props=[CAC(), OWL()],
      fx=[BOB(0.4, 2), OBLINK("w:world.", 1), BOB("w:sparrow.", 2)],
      words=[("w:smallest", "SO SMALL!", .26, .3, .66, "sun"), ("w:sparrow.", "SPARROW SIZE", .82, .3, .5, "pill")]),
    S("dusk", (HX, HY - 60, 520), "Look at its round head. No feather tufts on top. Just pale yellow eyes, and white eyebrows.", beat="fact", tag="fact: round head, yellow eyes, white eyebrows",
      cam2=(HX, HY - 66, 460), actors=EVE, hide=["sandy", "milo"], props=[CAC(), OWL()],
      fx=[TILT("w:round", -10), ("to", "w:eyebrows.", "#{p}ow-brows", {"y": -10, "duration": .2, "yoyo": True, "repeat": 3}, "the white eyebrows lift"), OBLINK("w:yellow", 1)],
      words=[("w:tufts", "NO TUFTS", .18, .45, .42, "pill"), ("w:yellow", "YELLOW EYES", .82, .45, .42, "sun")]),
    S("dusk", MB("dusk", 760, stage=[SA(640), MI(960, 560)]), "And its home is an old woodpecker hole. A woodpecker made it, and now the elf owl lives in it.", beat="fact", tag="fact: an old woodpecker hole",
      actors=[SA(640), MI(960, 560)], hide=["sandy"], props=[CAC(), OWL()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:woodpecker:1", "milo"), ("hop", "w:lives", "milo")],
      words=[("w:woodpecker:1", "WOODPECKER HOLE", .3, .3, .5, "sun")]),
    S("dusk", OWLCAM, "All through the hot day, it rests quietly inside. And when the evening comes, out it comes.", beat="fact", tag="fact: rests in the day, out in the evening",
      cam2=(HX, HY - 30, 620), actors=EVE, hide=["sandy", "milo"], props=[CAC(), OWL(sleepy=True)],
      fx=[OPEN_EYES("w:evening"), BOB("w:out", 2), TILT("w:comes.:2", 10)],
      words=[("w:rests", "REST BY DAY", .26, .26, .5, "pill"), ("w:evening", "OUT AT DUSK", .74, .26, .5, "sun")]),
    S("dusk", SC("dusk", stage=EVE), "So it wasn't shy at all. It was sleeping in the daytime, just like I wanted to!", who="sandy", beat="solution", tag="Sandy: it was sleeping",
      actors=EVE, hide=["milo"], props=[CAC(), OWL()], fx=[LOOK(0.02, -20), ("face", 0.02, "sandy", "happy"), ("nod", "w:sleeping", "sandy"), ("blinkslow", "w:wanted", "sandy", 1)],
      words=[("w:sleeping", "SLEEPING!", .26, .3, .7, "sun")]),
    # ------------------------------------------------------------ NIGHT: a moth flutters by and the owl flies after it
    S("night", WIDE, "Now the stars come out. A little moth flutters past the cactus, and the elf owl flies after it.", trans="iris", beat="fact", tag="night: the owl flies after a moth",
      cam2=(1000, 520, 1760), actors=EVE, props=[CAC(), OWL(), MOTH(1900, 300, .9)],
      fx=[("face", 0.02, "sandy", "happy"), LOOK(0.02, -16), *MFLAP(0.02, 9.0), *MZIG(0.2, -1500, 7.0), BOB(0.4, 2), *OFLAP("w:flies", 4.0), *GO("w:flies", -1000, -260, 4.0, what="the owl flies after the moth"), ("lookat", "w:flies", "milo", 0)],
      words=[("w:stars", "STARS!", .3, .3, .66, "sun")]),
    S("night", (900, 360, 1100), "Elf owls eat bugs, like moths, beetles and crickets. They can even catch them as they fly.", beat="fact", tag="fact: bugs: moths, beetles, crickets",
      cam2=(880, 360, 1000), actors=EVE, hide=["sandy", "milo"], props=[OWL(1500, 320), MOTH(1200, 240, 1.0)],      # render 2: the owl flew under the mark (3:45); it now stops at x 700
      fx=[*MFLAP(0.02, 9.0), *MZIG(0.1, -700, 6.0, 60), *OFLAP(0.3, 7.0), *GO(0.3, -800, 0, 6.4, what="the owl flies after the moth"), ("to", 0.02, "#{p}ow-in", {"rotation": -12, "svgOrigin": "0 -200", "duration": .3}, "")],
      words=[("w:moths,", "MOTHS", .3, .55, .5, "sun"), ("w:beetles", "BEETLES", .3, .65, .5, "pill"), ("w:crickets.", "CRICKETS", .3, .75, .5, "sun")]),
    S("night", MB("night", 760, stage=EVE), "That's why it comes out at night. It's dinner time, for the elf owl!", beat="fact", tag="Milo: dinner time",
      actors=EVE, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:night.", "milo"), ("hop", "w:dinner", "milo")],
      words=[("w:dinner", "DINNER TIME!", .3, .3, .66, "sun")]),
    # ------------------------------------------------------------ the song moment: Sandy SAYS the rhyme, then the tune on instruments
    S("night", (900, 600, 1400), RHYME, who="sandy", beat="solution", tag="the owl rhyme",
      cam2=(920, 600, 1300), actors=EVE, hide=["milo"], props=[CAC()],
      fx=[NOEYES, ("face", 0.02, "sandy", "happy"), ("nod", "w:round,", "sandy"), LOOK("w:high", -16), LOOK("w:Sleep", 0), ("nod", "w:bright!", "sandy")],
      words=[("w:round,", "SMALL AND ROUND", .68, .55, .5, "pill"), ("w:bright!", "BIG AND BRIGHT!", .68, .68, .5, "sun")]),
    S("night", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the owl tune", cam2=(960, 520, 1760),
      actors=EVE, props=[CAC(), OWL(400, 300)],
      fx=[NOEYES, *OFLAP(TB(0), 10.0), *GO(TB(0), 800, 60, 5.0, what="the owl flies a loop under the stars"), *GO(TB(8), -500, -40, 4.6), ("face", 0.02, "sandy", "happy"),
          ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("to", TB(0), "#{p}sandy", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Sandy bobs to the tune"),
          ("word", TB(0), "LITTLE OWL!", {"x": 480, "y": 480, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "OUT AT NIGHT!", .6, .62, .62, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the owl back at its hole; the callback to the morning's blinking eyes
    S("night", (HX - 100, HY + 60, 900), "The elf owl flutters back to its round hole, and blinks its yellow eyes, at Sandy.", beat="ending", tag="the owl comes back and blinks",
      cam2=(HX - 60, HY + 10, 760), actors=EVE, hide=["milo"], props=[CAC(), OWL(HX - 700, HY - 116)],
      fx=[NOEYES, *OFLAP(0.02, 3.2), *GO(0.1, 700, 160, 3.2, ease="power2.out", what="the owl lands on its hole"), OBLINK("w:blinks", 2), LOOK(0.02, -22)],
      words=[("w:blinks", "BLINK, BLINK!", .3, .3, .6, "sun")]),
    S("night", SC("night", stage=EVE), "This morning, two yellow eyes blinked at me from the cactus. Now I know who they belong to. My little owl neighbour!", who="sandy", beat="ending", tag="Sandy: now I know",
      actors=EVE, hide=["milo"], props=[CAC(), OWL()], fx=[LOOK(0.02, -20), ("face", 0.02, "sandy", "happy"), ("nod", "w:know", "sandy"), ("nod", "w:neighbour!", "sandy")],
      words=[("w:know", "NOW I KNOW!", .26, .3, .66, "sun")]),
    S("night", MB("night", 760, stage=EVE), "And we only met it because we waited, nice and quiet, for the cool evening.", beat="ending", tag="Milo: we waited",
      actors=EVE, hide=["sandy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:met", "milo"), ("hop", "w:quiet,", "milo")],
      words=[("w:waited,", "WE WAITED", .3, .3, .62, "pill")]),
    S("night", SC("night", stage=EVE), "Goodnight, little owl! Have a busy night. I'll come and see you at sunset tomorrow.", who="sandy", beat="ending", tag="Sandy: goodnight, owl",
      actors=EVE, hide=["milo"], props=[CAC(), OWL()], fx=[LOOK(0.02, -20), ("face", 0.02, "sandy", "happy"), ("nod", "w:Goodnight,", "sandy"), ("nod", "w:tomorrow.", "sandy")],
      words=[("w:Goodnight,", "GOODNIGHT!", .26, .3, .7, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our evening at the cactus?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:cactus?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("night", (HX, HY + 40, 1100), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=EVE, hide=["sandy", "milo"],
                  props=[CAC(), OWL()], fx=[NOEYES, BOB(0.4, 2), OBLINK(1.6, 1), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("night", OWLCAM, line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=EVE, hide=["sandy", "milo"],
                  cam2=(HX, HY - 30, 620), props=[CAC(), OWL()],
                  fx=[NOEYES, BOB(0.2, 2), TILT(0.8, 10)],
                  words=[(f"w:{line.split()[0]}", word, .26, .3, .7, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("night", WIDE, "What a cool, starry evening. Thank you, Sandy, for waiting so quietly!", beat="ending", tag="goodbye friends",
      cam2=(960, 560, 1760), actors=EVE, props=[CAC(), OWL()],
      fx=[NOEYES, ("face", 0.02, "sandy", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:quietly!", "sandy"), BOB("w:starry", 2)],
      words=[("w:Thank", "THANK YOU, SANDY!", .4, .22, .55, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),      # render 1: pace_check 8.8 s here: a real push-in and wing flaps
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the cactus hole with two big pale yellow eyes looking out, Sandy looking up; 1-2 words, none of the title's words
THUMBS = {
    "za_ep61": {"place": "cactusspot", "cam": (1000, 520, 1100), "actors": [("calf", 520, GND + 60, .62, False)],
                "props": [(A.owl_thumb, 1180, 420, .62)],
                "words": [("PEEKABOO!", 560, 170, 112, "sun", -4)]},
}
